"""Esporta le illustrazioni delle schede come SVG da animare nell'app (storie/<categoria>/<nome>.svg, accanto ai .webp).
Le scene sono le stesse funzioni che Antigravity usa per i WebP (dati/storie_lib, dati/genera_storie_pilota.py):
qui si aggiungono lo sfondo sfumato e la cornice che nei WebP venivano dall'HTML, e gli id resi unici per ogni file
(nell'app più SVG stanno nella stessa pagina e due gradienti con lo stesso id si pesterebbero).
La grana (feTurbulence) resta solo nei WebP: animata sul telefono costa troppo.
Uso, dalla cartella senda:  python dati/esporta_svg.py"""
import json, re, sys
from pathlib import Path

QUI = Path(__file__).resolve().parent
RADICE = QUI.parent
sys.path.insert(0, str(QUI))
from storie_lib import BOOKS_SCENES  # noqa: E402
from storie_lib.base import derive_palette  # noqa: E402
import genera_storie_pilota as pilota  # noqa: E402

libri = {b['id']: b for b in json.loads((RADICE / 'libri-it.json').read_text(encoding='utf-8'))}


def completa(svg: str, bg_dark: str, bg_mid: str, cream: str, chiave: str) -> str:
    m = re.search(r'<svg\b[^>]*>', svg)
    assert m, 'scena senza <svg>'
    corpo = svg[m.end():svg.rindex('</svg>')]
    # id unici: id="x" -> id="k-x", url(#x) e href="#x" di conseguenza
    ids = set(re.findall(r'\bid="([^"]+)"', corpo))
    for i in sorted(ids, key=len, reverse=True):
        corpo = re.sub(rf'\bid="{re.escape(i)}"', f'id="{chiave}-{i}"', corpo)
        corpo = re.sub(rf'url\(#{re.escape(i)}\)', f'url(#{chiave}-{i})', corpo)
        corpo = re.sub(rf'href="#{re.escape(i)}"', f'href="#{chiave}-{i}"', corpo)
    g = f'{chiave}-sfondo'
    return (f'<svg class="scena" viewBox="0 0 800 450" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><radialGradient id="{g}" cx="50%" cy="38%" r="72%" fx="50%" fy="38%">'
            f'<stop offset="0" stop-color="{bg_mid}"/><stop offset="1" stop-color="{bg_dark}"/></radialGradient></defs>'
            f'<rect class="sfondo" width="800" height="450" fill="{bg_dark}"/><rect class="sfondo" width="800" height="450" fill="url(#{g})"/>'
            f'<g class="opera">{corpo}</g>'
            f'<rect class="sfondo" x="14" y="14" width="772" height="422" rx="10" fill="none" stroke="{cream}" stroke-opacity=".13"/></svg>')


fatti = 0
for bid, fns in BOOKS_SCENES.items():
    b = libri[bid]; c = b['colori']; pal = derive_palette(c['bg'], c['accent'], c['text'])
    for idx, (fn, sc) in enumerate(zip(fns, b['schede']), 1):
        webp = sc.get('immagine') or ''
        assert webp.endswith('.webp'), (bid, idx, webp)
        out = RADICE / webp.replace('.webp', '.svg')
        out.write_text(completa(fn(pal), pal['bg_dark'], pal['bg_mid'], pal['cream'], f's{bid}-{idx}'), encoding='utf-8')
        fatti += 1

for nome, fn in pilota.SCENES:
    out = pilota.OUT_DIR / nome.replace('.webp', '.svg')
    out.write_text(completa(fn(), pilota.BG_DARK, pilota.BG_MID, pilota.CREAM, 'p-' + nome.split('.')[0]), encoding='utf-8')
    fatti += 1

print(f'{fatti} SVG esportati')
