import math


def _hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02x}{:02x}{:02x}".format(
        max(0, min(255, int(round(rgb[0])))),
        max(0, min(255, int(round(rgb[1])))),
        max(0, min(255, int(round(rgb[2])))),
    )


def blend(hex_a: str, hex_b: str, t: float) -> str:
    """Blend hex_a toward hex_b by factor t (0.0 = a, 1.0 = b)."""
    ra, ga, ba = _hex_to_rgb(hex_a)
    rb, gb, bb = _hex_to_rgb(hex_b)
    return _rgb_to_hex((
        ra + (rb - ra) * t,
        ga + (gb - ga) * t,
        ba + (bb - ba) * t,
    ))


def derive_palette(bg: str, accent: str, text: str) -> dict:
    """Derive cohesive dark editorial scene palette from Senda runtime colori."""
    return {
        "bg_dark": blend(bg, "#070b0e", 0.30),
        "bg_mid": bg,
        "shadow": blend(bg, "#070b0e", 0.58),
        "muted": blend(bg, text, 0.48),
        "soft": blend(bg, text, 0.24),
        "cream": text,
        "accent": accent,
        "accent_soft": blend(bg, accent, 0.55),
    }


def wrap_svg(inner: str) -> str:
    return f'<svg class="scene" viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'


def floor_band(pal: dict, y: int = 366) -> str:
    return (
        f'<rect x="0" y="{y}" width="800" height="{450 - y}" fill="{pal["shadow"]}" opacity="0.5"/>'
        f'<line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{pal["cream"]}" stroke-width="1.6" opacity="0.2"/>'
    )


def split_divider(pal: dict, x: int = 400, shade_left: bool = True, y0: int = 40, y1: int = 410) -> str:
    bg = f'<rect x="0" y="0" width="{x}" height="450" fill="{pal["shadow"]}" opacity="0.45"/>' if shade_left else ""
    return f'{bg}<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.26"/>'


def halo(cx: float, cy: float, r: float, col: str, ring_op: float = 0.42, fill_op: float = 0.14) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" opacity="{fill_op}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r * 0.72:.1f}" fill="none" stroke="{col}" stroke-width="1.8" opacity="{ring_op}"/>'
    )


def figure(cx: float, y_head: float, col: str, scale: float = 1.0, op: float = 1.0) -> str:
    """Minimalist flat editorial human silhouette centered at cx."""
    hr = 22 * scale
    bw = 30 * scale
    by = y_head + hr + 8 * scale
    bh = 74 * scale
    lh = 68 * scale
    lw = 18 * scale
    return (
        f'<g opacity="{op}">'
        f'<circle cx="{cx}" cy="{y_head}" r="{hr:.1f}" fill="{col}"/>'
        f'<path d="M {cx - bw:.1f} {by + bh:.1f} L {cx - bw:.1f} {by + bw:.1f} '
        f'A {bw:.1f} {bw:.1f} 0 0 1 {cx + bw:.1f} {by + bw:.1f} L {cx + bw:.1f} {by + bh:.1f} Z" fill="{col}"/>'
        f'<rect x="{cx - lw - 4 * scale:.1f}" y="{by + bh - 2:.1f}" width="{lw:.1f}" height="{lh:.1f}" rx="{5 * scale:.1f}" fill="{col}"/>'
        f'<rect x="{cx + 4 * scale:.1f}" y="{by + bh - 2:.1f}" width="{lw:.1f}" height="{lh:.1f}" rx="{5 * scale:.1f}" fill="{col}"/>'
        f'</g>'
    )


def gear(cx: float, cy: float, r_out: float, r_in: float, teeth: int, col: str, hole_col: str, dot_col: str = "") -> str:
    pts = []
    for i in range(teeth * 2):
        ang = math.radians(i * (180 / teeth))
        r = r_out if i % 2 == 0 else r_in
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    dot = f'<circle cx="{cx}" cy="{cy}" r="{r_in * 0.17:.1f}" fill="{dot_col}"/>' if dot_col else ""
    return (
        f'<polygon points="{" ".join(pts)}" fill="{col}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r_in * 0.44:.1f}" fill="{hole_col}"/>{dot}'
    )


def jar(x: float, y: float, w: float, h: float, stroke_col: str, fill_col: str, glow: bool = False) -> str:
    g = f'<rect x="{x - 10}" y="{y - 8}" width="{w + 20}" height="{h + 16}" rx="28" fill="{stroke_col}" opacity="0.12"/>' if glow else ""
    return (
        f'{g}'
        f'<rect x="{x + w * 0.18:.1f}" y="{y - 16}" width="{w * 0.64:.1f}" height="18" rx="6" fill="none" stroke="{stroke_col}" stroke-width="4"/>'
        f'<rect x="{x}" y="{y + 2}" width="{w}" height="{h}" rx="20" fill="{fill_col}" fill-opacity="0.58" stroke="{stroke_col}" stroke-width="4"/>'
        f'<line x1="{x + 16}" y1="{y + 26}" x2="{x + 16}" y2="{y + h - 22}" stroke="{stroke_col}" stroke-width="2.2" opacity="0.22" stroke-linecap="round"/>'
    )


def checkmark(cx: float, cy: float, r: float, bg_col: str, fg_col: str) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg_col}"/>'
        f'<polyline points="{cx - r * 0.48:.1f},{cy + r * 0.04:.1f} {cx - r * 0.12:.1f},{cy + r * 0.42:.1f} {cx + r * 0.52:.1f},{cy - r * 0.36:.1f}" '
        f'fill="none" stroke="{fg_col}" stroke-width="{max(2.5, r * 0.22):.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def star4(cx: float, cy: float, r: float, col: str) -> str:
    ri = r * 0.28
    return (
        f'<polygon points="{cx},{cy - r} {cx + ri},{cy - ri} {cx + r},{cy} {cx + ri},{cy + ri} '
        f'{cx},{cy + r} {cx - ri},{cy + ri} {cx - r},{cy} {cx - ri},{cy - ri}" fill="{col}"/>'
    )


def build_story_html(svg_inner: str, pal: dict) -> str:
    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 800px;
    height: 450px;
    overflow: hidden;
    background: {pal["bg_dark"]};
  }}
  .canvas {{
    position: relative;
    width: 800px;
    height: 450px;
    background-color: {pal["bg_dark"]};
    background-image: radial-gradient(ellipse 72% 88% at 50% 38%, {pal["bg_mid"]} 0%, {pal["bg_dark"]} 72%);
  }}
  .canvas svg.scene {{
    position: relative;
    z-index: 2;
    width: 800px;
    height: 450px;
    display: block;
  }}
  .grain {{
    position: absolute;
    inset: 0;
    width: 800px;
    height: 450px;
    pointer-events: none;
    opacity: 0.045;
    mix-blend-mode: overlay;
    z-index: 4;
  }}
  .frame {{
    position: absolute;
    inset: 14px;
    border: 1px solid {pal["cream"]};
    border-radius: 10px;
    opacity: 0.13;
    pointer-events: none;
    z-index: 5;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="frame"></div>
    <svg class="grain" viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <filter id="n"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
      <rect width="800" height="450" filter="url(#n)"/>
    </svg>
    {svg_inner}
  </div>
</body>
</html>'''
