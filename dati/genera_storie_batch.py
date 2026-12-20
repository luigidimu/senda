import glob
import json
import queue
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from PIL import Image

SENDA_DIR = Path(r"C:\claude\senda")
DATI_DIR = SENDA_DIR / "dati"
IT_DIR = DATI_DIR / "it"
LIBRI_JSON = SENDA_DIR / "libri-it.json"
SW_JS = SENDA_DIR / "sw.js"
SCRATCH_DIR = Path(r"C:\Users\Utente\.gemini\antigravity\brain\3530aac3-3ca6-49ac-ba46-f73854084705\scratch")
EDGE_EXE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

sys.path.insert(0, str(DATI_DIR))
from storie_lib import BOOKS_SCENES, TOTAL_SCENES  # noqa: E402
from storie_lib.base import build_story_html, derive_palette  # noqa: E402


def render_one(task: dict, pool: queue.Queue, html_dir: Path, png_dir: Path) -> str:
    tmp_html = html_dir / f"story_{task['id']}_{task['idx']:02d}.html"
    tmp_png = png_dir / f"story_{task['id']}_{task['idx']:02d}.png"
    out_webp: Path = task["out_webp"]
    out_webp.parent.mkdir(parents=True, exist_ok=True)

    pal = task["pal"]
    svg_inner = task["fn"](pal)
    tmp_html.write_text(build_story_html(svg_inner, pal), encoding="utf-8")

    profile_dir = pool.get()
    try:
        cmd = [
            str(EDGE_EXE),
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--no-first-run",
            "--no-default-browser-check",
            f"--user-data-dir={profile_dir}",
            "--window-size=800,450",
            "--force-device-scale-factor=2",
            "--virtual-time-budget=1000",
            f"--screenshot={tmp_png}",
            tmp_html.resolve().as_uri(),
        ]
        last_err = None
        for _ in range(2):
            try:
                subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=45)
                with Image.open(tmp_png) as im:
                    resized = im.convert("RGB").resize((800, 450), Image.Resampling.LANCZOS)
                    resized.save(out_webp, format="WEBP", quality=86, method=6)
                if out_webp.exists() and out_webp.stat().st_size > 1500:
                    return f"OK [{task['id']:3d}-{task['idx']:02d}] {out_webp.name} ({out_webp.stat().st_size / 1024:.1f} KB)"
                last_err = "Output missing or too small"
            except Exception as e:
                last_err = str(e)
            time.sleep(0.4)
        raise RuntimeError(f"Failed [{task['id']}-{task['idx']:02d}]: {last_err}")
    finally:
        pool.put(profile_dir)


def main() -> None:
    force = "--force" in sys.argv
    libri = json.loads(LIBRI_JSON.read_text(encoding="utf-8"))
    by_id = {b["id"]: b for b in libri}

    # Build render tasks & mapping of book_id -> [rel_webp_paths]
    all_tasks = []
    img_map: dict[int, list[str]] = {}
    for bid, fns in BOOKS_SCENES.items():
        b = by_id[bid]
        assert len(b["schede"]) == len(fns), f"Book {bid}: JSON schede={len(b['schede'])} != fns={len(fns)}"
        cat = b["cat"]
        slug = Path(b["copertina"]).stem
        c = b["colori"]
        pal = derive_palette(c["bg"], c["accent"], c["text"])
        rels = []
        for idx, fn in enumerate(fns, 1):
            rel = f"storie/{cat}/{slug}-{idx:02d}.webp"
            rels.append(rel)
            all_tasks.append({
                "id": bid,
                "idx": idx,
                "pal": pal,
                "fn": fn,
                "out_webp": SENDA_DIR / rel,
                "rel": rel,
            })
        img_map[bid] = rels

    assert len(all_tasks) == TOTAL_SCENES

    tasks = [
        t for t in all_tasks
        if force or not (t["out_webp"].exists() and t["out_webp"].stat().st_size > 1500)
    ]
    skipped = len(all_tasks) - len(tasks)

    html_dir = SCRATCH_DIR / "batch_story_html"
    png_dir = SCRATCH_DIR / "batch_story_png"
    html_dir.mkdir(parents=True, exist_ok=True)
    png_dir.mkdir(parents=True, exist_ok=True)

    n_workers = 6
    pool: queue.Queue = queue.Queue()
    for i in range(n_workers):
        p = SCRATCH_DIR / f"edge-batch-prof-{i}"
        p.mkdir(parents=True, exist_ok=True)
        pool.put(p)

    t0 = time.time()
    print(f"Rendering {len(tasks)} story illustrations across {n_workers} workers (skipping {skipped} existing)...")
    done = 0
    if tasks:
        with ThreadPoolExecutor(max_workers=n_workers) as ex:
            futs = [ex.submit(render_one, t, pool, html_dir, png_dir) for t in tasks]
            for fut in as_completed(futs):
                msg = fut.result()
                done += 1
                if done % 40 == 0 or done == len(tasks):
                    print(f"  [{done}/{len(tasks)}] {msg}")

    # Verify all generated WebPs across all registered batch books
    total_kb = 0.0
    rendered_kb = 0.0
    rendered_set = {t["rel"] for t in tasks}
    for t in all_tasks:
        p = t["out_webp"]
        assert p.exists() and p.stat().st_size > 1500, f"Bad file: {p}"
        with Image.open(p) as im:
            assert im.size == (800, 450), f"Wrong size {im.size}: {p}"
        kb = p.stat().st_size / 1024
        total_kb += kb
        if t["rel"] in rendered_set:
            rendered_kb += kb
    print(
        f"Render complete in {time.time() - t0:.1f}s: {len(all_tasks)} batch WebPs verified "
        f"(new: {len(tasks)}, {rendered_kb:.1f} KB; total batch: {total_kb:.1f} KB)."
    )

    # Wire image paths into source JSON files under dati/it/*.json
    updated_files = 0
    updated_books = 0
    for path_str in sorted(glob.glob(str(IT_DIR / "*.json"))):
        p = Path(path_str)
        content = json.loads(p.read_text(encoding="utf-8"))
        changed = False
        for book_obj in content:
            bid = book_obj.get("idLibreria")
            if bid in img_map:
                rels = img_map[bid]
                assert len(book_obj["schede"]) == len(rels)
                for s, rel in zip(book_obj["schede"], rels):
                    s["immagine"] = rel
                changed = True
                updated_books += 1
        if changed:
            p.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            updated_files += 1
    print(f"Updated {updated_books} books across {updated_files} source JSON files.")

    # Rebuild libri-it.json via unisci.py
    subprocess.run([sys.executable, str(DATI_DIR / "unisci.py")], cwd=str(SENDA_DIR), check=True)

    # Verify libri-it.json totals
    rebuilt = json.loads(LIBRI_JSON.read_text(encoding="utf-8"))
    illustrated_books = [b for b in rebuilt if any(s.get("immagine") for s in b["schede"])]
    all_imgs = [s["immagine"] for b in rebuilt for s in b["schede"] if s.get("immagine")]
    missing = [rel for rel in all_imgs if not (SENDA_DIR / rel).exists()]
    assert len(illustrated_books) == 180, f"Expected 180 illustrated books, got {len(illustrated_books)}"
    assert len(all_imgs) == 1493, f"Expected 1493 illustrated schede, got {len(all_imgs)}"
    assert not missing, f"Missing files: {missing[:5]}"
    print(f"Verified libri-it.json: {len(illustrated_books)} books, {len(all_imgs)} illustrated schede, 0 missing files.")

    # Bump Service Worker cache version to senda-v22
    sw_text = SW_JS.read_text(encoding="utf-8")
    new_sw = re.sub(r"const CACHE = 'senda-v\d+';", "const CACHE = 'senda-v22';", sw_text)
    if new_sw != sw_text:
        SW_JS.write_text(new_sw, encoding="utf-8")
        print("Bumped sw.js cache to senda-v22.")


if __name__ == "__main__":
    main()
