import math
from .base import (
    blend,
    checkmark,
    derive_palette,
    figure,
    floor_band,
    gear,
    halo,
    jar,
    split_divider,
    star4,
    wrap_svg,
)


# ---------------------------------------------------------------------------
# Helpers local to batch2_a
# ---------------------------------------------------------------------------

def _heart(cx: float, cy: float, s: float, col: str, stroke: str = "", sw: float = 0) -> str:
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke and sw else ""
    d = (
        f"M {cx:.1f} {cy + 0.42 * s:.1f} "
        f"C {cx - 0.62 * s:.1f} {cy - 0.02 * s:.1f} {cx - 0.68 * s:.1f} {cy - 0.56 * s:.1f} "
        f"{cx - 0.28 * s:.1f} {cy - 0.62 * s:.1f} "
        f"C {cx - 0.08 * s:.1f} {cy - 0.65 * s:.1f} {cx - 0.02 * s:.1f} {cy - 0.48 * s:.1f} "
        f"{cx:.1f} {cy - 0.36 * s:.1f} "
        f"C {cx + 0.02 * s:.1f} {cy - 0.48 * s:.1f} {cx + 0.08 * s:.1f} {cy - 0.65 * s:.1f} "
        f"{cx + 0.28 * s:.1f} {cy - 0.62 * s:.1f} "
        f"C {cx + 0.68 * s:.1f} {cy - 0.56 * s:.1f} {cx + 0.62 * s:.1f} {cy - 0.02 * s:.1f} "
        f"{cx:.1f} {cy + 0.42 * s:.1f} Z"
    )
    return f'<path d="{d}" fill="{col}"{st}/>'


def _pencil(x: float, y: float, angle: float, length: float, p: dict) -> str:
    return (
        f'<g transform="translate({x:.1f}, {y:.1f}) rotate({angle:.1f})">'
        f'<polygon points="0,0 24,-9 24,9" fill="{p["cream"]}"/>'
        f'<polygon points="0,0 8,-3 8,3" fill="{p["shadow"]}"/>'
        f'<rect x="24" y="-9" width="{length:.1f}" height="18" fill="{p["accent"]}"/>'
        f'<rect x="24" y="-9" width="{length:.1f}" height="5" fill="{p["cream"]}" opacity="0.22"/>'
        f'<rect x="{24 + length:.1f}" y="-9" width="12" height="18" fill="{p["soft"]}"/>'
        f'<rect x="{36 + length:.1f}" y="-9" width="16" height="18" rx="4" fill="{p["cream"]}" opacity="0.88"/>'
        f'</g>'
    )


def _open_book(cx: float, cy: float, w: float, h: float, p: dict, lines: bool = True) -> str:
    hw = w / 2
    hh = h / 2
    curve = h * 0.09
    bars = ""
    if lines:
        for side in (-1, 1):
            lx0 = cx + (side * hw * 0.16)
            lx1 = cx + (side * hw * 0.84)
            x_a, x_b = (lx0, lx1) if lx0 < lx1 else (lx1, lx0)
            for row in range(5):
                ry = cy - hh * 0.56 + row * (hh * 0.27)
                rw = (x_b - x_a) * (0.72 if row == 4 else 1.0)
                bars += (
                    f'<line x1="{x_a:.1f}" y1="{ry:.1f}" x2="{x_a + rw:.1f}" y2="{ry:.1f}" '
                    f'stroke="{p["shadow"]}" stroke-width="3.2" stroke-linecap="round" opacity="0.45"/>'
                )
    return (
        f'<g>'
        f'<path d="M {cx - hw - 12:.1f} {cy - hh + 8:.1f} L {cx - hw - 12:.1f} {cy + hh + 12:.1f} '
        f'Q {cx - hw * 0.5:.1f} {cy + hh + 4:.1f} {cx:.1f} {cy + hh + 18:.1f} '
        f'Q {cx + hw * 0.5:.1f} {cy + hh + 4:.1f} {cx + hw + 12:.1f} {cy + hh + 12:.1f} '
        f'L {cx + hw + 12:.1f} {cy - hh + 8:.1f} Z" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>'
        f'<path d="M {cx - hw:.1f} {cy - hh:.1f} Q {cx - hw * 0.45:.1f} {cy - hh - curve:.1f} {cx:.1f} {cy - hh + curve * 0.5:.1f} '
        f'L {cx:.1f} {cy + hh + curve * 0.5:.1f} Q {cx - hw * 0.45:.1f} {cy + hh - curve:.1f} {cx - hw:.1f} {cy + hh:.1f} Z" '
        f'fill="{p["cream"]}"/>'
        f'<path d="M {cx + hw:.1f} {cy - hh:.1f} Q {cx + hw * 0.45:.1f} {cy - hh - curve:.1f} {cx:.1f} {cy - hh + curve * 0.5:.1f} '
        f'L {cx:.1f} {cy + hh + curve * 0.5:.1f} Q {cx + hw * 0.45:.1f} {cy + hh - curve:.1f} {cx + hw:.1f} {cy + hh:.1f} Z" '
        f'fill="{p["cream"]}" opacity="0.93"/>'
        f'<line x1="{cx:.1f}" y1="{cy - hh + curve * 0.5:.1f}" x2="{cx:.1f}" y2="{cy + hh + curve * 0.5:.1f}" '
        f'stroke="{p["shadow"]}" stroke-width="3" opacity="0.45"/>'
        f'{bars}'
        f'</g>'
    )


def _wheat_stalk(x: float, y_base: float, h: float, lean: float, p: dict, col: str, scale: float = 1.0) -> str:
    x_top = x + lean
    y_top = y_base - h
    cx = x + lean * 0.35
    cy = y_base - h * 0.55
    grains = []
    for i in range(5):
        t = 0.48 + i * 0.11
        gx = (1 - t) ** 2 * x + 2 * (1 - t) * t * cx + t ** 2 * x_top
        gy = (1 - t) ** 2 * y_base + 2 * (1 - t) * t * cy + t ** 2 * y_top
        ang_l = -42 + lean * 0.18
        ang_r = 42 + lean * 0.18
        rx = 11 * scale * (1 - i * 0.08)
        ry = 5.5 * scale * (1 - i * 0.08)
        grains.append(
            f'<ellipse cx="{gx - 8 * scale:.1f}" cy="{gy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'transform="rotate({ang_l:.1f} {gx - 8 * scale:.1f} {gy:.1f})" fill="{col}"/>'
            f'<ellipse cx="{gx + 8 * scale:.1f}" cy="{gy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'transform="rotate({ang_r:.1f} {gx + 8 * scale:.1f} {gy:.1f})" fill="{col}" opacity="0.9"/>'
        )
    return (
        f'<path d="M {x:.1f} {y_base:.1f} Q {cx:.1f} {cy:.1f} {x_top:.1f} {y_top:.1f}" '
        f'fill="none" stroke="{col}" stroke-width="{3.4 * scale:.1f}" stroke-linecap="round"/>'
        f'<ellipse cx="{x_top:.1f}" cy="{y_top - 8 * scale:.1f}" rx="{5 * scale:.1f}" ry="{10 * scale:.1f}" fill="{col}"/>'
        f'{"".join(grains)}'
    )


def _node_dots(coords: list[tuple[float, float]], r: float, col: str, op: float = 0.85) -> str:
    return "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" opacity="{op}"/>' for x, y in coords)


# ===========================================================================
# BOOK 121: Outlive (Peter Attia, Bill Gifford)
# ===========================================================================

def _s121_01(pal: dict) -> str:
    """Il medico che non si sentiva malato: fit swimmer above waves, hidden metabolic signal below."""
    return wrap_svg(f'''
      <!-- Upper sky & diagnostic atmospheric ring -->
      <circle cx="400" cy="196" r="190" fill="{pal["bg_mid"]}" opacity="0.55"/>
      <circle cx="400" cy="196" r="158" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="5 8" opacity="0.18"/>
      <!-- Water basin lower half -->
      <rect x="0" y="206" width="800" height="244" fill="{pal["shadow"]}" opacity="0.68"/>
      <!-- Subtle depth contour lines underwater -->
      <path d="M 40 264 Q 220 250 400 264 T 760 264" fill="none" stroke="{pal["muted"]}" stroke-width="1.4" opacity="0.22"/>
      <path d="M 40 318 Q 220 332 400 318 T 760 318" fill="none" stroke="{pal["muted"]}" stroke-width="1.4" opacity="0.18"/>
      <path d="M 40 374 Q 220 360 400 374 T 760 374" fill="none" stroke="{pal["muted"]}" stroke-width="1.4" opacity="0.14"/>
      <!-- Dynamic open-water horizon wave -->
      <path d="M 0 206 Q 75 190 150 206 T 300 206 T 450 206 T 600 206 T 750 206 T 820 206"
            fill="none" stroke="{pal["cream"]}" stroke-width="3.2" opacity="0.78"/>
      <!-- Swimmer silhouette slicing cleanly across surface -->
      <g transform="translate(278, 178)">
        <!-- Streamlined torso & trailing legs -->
        <path d="M -148 16 Q -90 2 -10 14 L 118 22 Q 146 24 166 10 Q 152 -2 120 -4 L -8 -10 Q -84 -14 -148 4 Z"
              fill="{pal["cream"]}"/>
        <!-- Sweeping forward freestyle arm -->
        <path d="M 68 0 Q 112 -46 178 -48 L 194 -38 Q 134 -28 96 10 Z" fill="{pal["cream"]}"/>
        <!-- Head with swim cap -->
        <circle cx="152" cy="-2" r="21" fill="{pal["cream"]}"/>
        <path d="M 131 -5 A 21 21 0 0 1 173 -5 Z" fill="{pal["accent"]}" opacity="0.9"/>
        <!-- Wake splashes -->
        <path d="M -154 12 Q -180 2 -196 10" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.55"/>
        <circle cx="-164" cy="-4" r="4" fill="{pal["cream"]}" opacity="0.55"/>
        <circle cx="-132" cy="-16" r="3" fill="{pal["cream"]}" opacity="0.4"/>
        <circle cx="204" cy="-24" r="3.5" fill="{pal["cream"]}" opacity="0.6"/>
      </g>
      <!-- Dotted diagnostic scan beam descending from swimmer to hidden scan lens below -->
      <line x1="400" y1="208" x2="400" y2="256" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.7"/>
      <!-- Diagnostic cross-section lens revealing hidden metabolic imbalance -->
      {halo(400, 326, 86, pal["accent"], 0.45, 0.14)}
      <circle cx="400" cy="326" r="64" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Stylized liver/metabolic organ silhouette -->
      <path d="M 358 320 C 358 294 402 288 438 296 C 452 300 448 318 428 326 C 410 334 398 352 374 352 C 360 352 356 336 358 320 Z"
            fill="{pal["soft"]}" opacity="0.92"/>
      <!-- Subtle fatty/insulin warning droplets inside organ -->
      <circle cx="386" cy="316" r="7" fill="{pal["accent"]}"/>
      <circle cx="408" cy="312" r="5" fill="{pal["accent"]}" opacity="0.8"/>
      <circle cx="378" cy="336" r="4.5" fill="{pal["accent"]}" opacity="0.7"/>
      <!-- Sharp ECG/glucose spike cutting across lower lens -->
      <polyline points="342,334 366,334 374,322 384,344 394,310 404,334 456,334"
                fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.82"/>
      <!-- Scan reticle ticks -->
      <line x1="322" y1="326" x2="336" y2="326" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round"/>
      <line x1="464" y1="326" x2="478" y2="326" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round"/>
      <line x1="400" y1="248" x2="400" y2="262" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round"/>
      <line x1="400" y1="390" x2="400" y2="404" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round"/>
    ''')


def _s121_02(pal: dict) -> str:
    """Medicina 2.0 e 3.0: late reactive crisis wall vs early decade-long proactive curve."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True, 44, 396)}
      <!-- Subtle background grid on both sides -->
      {"".join(f'<line x1="58" y1="{y}" x2="372" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" opacity="0.16"/>' for y in range(118, 340, 52))}
      {"".join(f'<line x1="428" y1="{y}" x2="742" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" opacity="0.16"/>' for y in range(118, 340, 52))}
      <!-- LEFT: Reactive late intervention (flat then steep crash) -->
      <g>
        <!-- Flat blind timeline leading to cliff -->
        <path d="M 68 188 L 244 188 L 274 188 L 304 294 L 332 332"
              fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Crisis wall barrier -->
        <rect x="292" y="138" width="12" height="228" rx="4" fill="{pal["cream"]}" opacity="0.22"/>
        <!-- Late warning triangle -->
        <polygon points="300,98 334,158 266,158" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <line x1="300" y1="118" x2="300" y2="138" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
        <circle cx="300" cy="148" r="3" fill="{pal["cream"]}" opacity="0.72"/>
        <!-- Reactive medical cross arriving late -->
        <circle cx="332" cy="332" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="328" y="320" width="8" height="24" rx="2" fill="{pal["muted"]}"/>
        <rect x="320" y="328" width="24" height="8" rx="2" fill="{pal["muted"]}"/>
        <!-- Dim dashed missed early window -->
        <circle cx="136" cy="188" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 4" opacity="0.5"/>
        <circle cx="204" cy="188" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 4" opacity="0.5"/>
      </g>
      <!-- RIGHT: Proactive early precision curve -->
      <g>
        {halo(640, 152, 108, pal["accent"], 0.36, 0.14)}
        <!-- Dotted old cliff reference -->
        <path d="M 436 244 L 614 244 L 664 334" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 7" opacity="0.32"/>
        <!-- Radiant elevated lifelong healthspan curve -->
        <path d="M 436 244 C 492 242 522 172 604 152 C 664 138 706 140 738 148"
              fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <!-- Early radar calibration rings along the path -->
        <circle cx="484" cy="226" r="22" fill="none" stroke="{pal["accent"]}" stroke-width="1.8" opacity="0.45"/>
        <circle cx="484" cy="226" r="9" fill="{pal["cream"]}"/>
        <circle cx="556" cy="176" r="28" fill="none" stroke="{pal["accent"]}" stroke-width="1.8" opacity="0.45"/>
        <circle cx="556" cy="176" r="10" fill="{pal["accent"]}"/>
        <circle cx="640" cy="148" r="32" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.38"/>
        <circle cx="640" cy="148" r="12" fill="{pal["cream"]}"/>
        <!-- Shielded checkmark at the summit -->
        {checkmark(726, 146, 20, pal["accent"], pal["shadow"])}
        <!-- Fine vertical anchor stems connecting checkpoints to floor -->
        <line x1="484" y1="248" x2="484" y2="366" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="3 6" opacity="0.3"/>
        <line x1="556" y1="204" x2="556" y2="366" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="3 6" opacity="0.3"/>
        <line x1="640" y1="180" x2="640" y2="366" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="3 6" opacity="0.3"/>
      </g>
    ''')


def _s121_03(pal: dict) -> str:
    """I quattro cavalieri: central metabolic root gear connecting four outer disease emblems."""
    nodes = [(192, 118), (608, 118), (192, 332), (608, 332)]
    spokes = "".join(
        f'<line x1="400" y1="225" x2="{nx}" y2="{ny}" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.62"/>'
        for nx, ny in nodes
    )
    medallions = "".join(
        f'<circle cx="{nx}" cy="{ny}" r="66" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
        f'<circle cx="{nx}" cy="{ny}" r="54" fill="none" stroke="{pal["accent"]}" stroke-width="1.5" opacity="0.4"/>'
        for nx, ny in nodes
    )
    return wrap_svg(f'''
      <!-- Monumental orbital rings -->
      <circle cx="400" cy="225" r="186" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="4 9" opacity="0.2"/>
      <circle cx="400" cy="225" r="120" fill="{pal["bg_mid"]}" opacity="0.55"/>
      {spokes}
      <!-- Center hub: shared metabolic root -->
      {halo(400, 225, 92, pal["accent"], 0.5, 0.2)}
      {gear(400, 225, 62, 48, 12, pal["accent"], pal["shadow"], pal["cream"])}
      <circle cx="400" cy="225" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.8"/>
      {medallions}
      <!-- Top-left: Cardiovascular (heart) -->
      {_heart(192, 124, 52, pal["cream"])}
      <polyline points="164,120 180,120 186,106 196,134 204,116 218,120"
                fill="none" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Top-right: Cancer (aberrant dividing cluster) -->
      <circle cx="592" cy="114" r="18" fill="{pal["cream"]}"/>
      <circle cx="622" cy="108" r="14" fill="{pal["accent"]}"/>
      <circle cx="614" cy="134" r="16" fill="{pal["soft"]}"/>
      <circle cx="588" cy="138" r="10" fill="{pal["accent"]}" opacity="0.85"/>
      <!-- Bottom-left: Neurodegeneration (stylized brain hemispheres) -->
      <path d="M 192 296 C 170 296 158 312 160 330 C 156 346 168 364 188 362 L 188 296 Z" fill="{pal["cream"]}"/>
      <path d="M 196 296 C 218 296 230 312 228 330 C 232 346 220 364 200 362 L 200 296 Z" fill="{pal["cream"]}" opacity="0.72"/>
      <path d="M 174 316 Q 182 322 174 330 Q 182 338 172 346" fill="none" stroke="{pal["shadow"]}" stroke-width="2.5" stroke-linecap="round"/>
      <path d="M 212 316 Q 204 322 214 330 Q 204 338 214 346" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="3 4"/>
      <!-- Bottom-right: Metabolic / Type 2 Diabetes (droplet & gauge ring) -->
      <path d="M 608 292 C 608 292 580 326 580 342 C 580 358 592 368 608 368 C 624 368 636 358 636 342 C 636 326 608 292 608 292 Z"
            fill="{pal["cream"]}"/>
      <circle cx="608" cy="342" r="10" fill="{pal["accent"]}"/>
      <circle cx="608" cy="342" r="4" fill="{pal["shadow"]}"/>
      <!-- Subtle corner accents -->
      {star4(400, 74, 10, pal["accent"])}
      {star4(400, 376, 10, pal["cream"])}
    ''')


def _s121_04(pal: dict) -> str:
    """Il decathlon del centenario: working backward from 90-year-old goals to present reserve."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Descending reserve staircase bars (today high -> later steady) -->
      <rect x="92" y="216" width="110" height="158" rx="6" fill="{pal["accent"]}" opacity="0.22" stroke="{pal["accent"]}" stroke-width="2"/>
      <rect x="228" y="252" width="110" height="122" rx="6" fill="{pal["soft"]}" opacity="0.24" stroke="{pal["cream"]}" stroke-width="1.5"/>
      <rect x="364" y="286" width="110" height="88" rx="6" fill="{pal["soft"]}" opacity="0.18" stroke="{pal["cream"]}" stroke-width="1.5"/>
      <rect x="500" y="316" width="110" height="58" rx="6" fill="{pal["soft"]}" opacity="0.14" stroke="{pal["cream"]}" stroke-width="1.5"/>
      <!-- Reverse planning sweeping arrow from right goals back to left training base -->
      <path d="M 654 134 C 540 52 320 52 178 134" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="9 7" stroke-linecap="round"/>
      <polygon points="164,144 190,144 176,120" fill="{pal["accent"]}"/>
      <!-- Left: Strong present-day silhouette with barbell/capacity halo -->
      {halo(148, 174, 72, pal["accent"], 0.45, 0.16)}
      {figure(148, 134, pal["cream"], 0.72)}
      <!-- Overhead bar lifted showing high reserve -->
      <line x1="88" y1="100" x2="208" y2="100" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <rect x="82" y="84" width="14" height="32" rx="3" fill="{pal["cream"]}"/>
      <rect x="200" y="84" width="14" height="32" rx="3" fill="{pal["cream"]}"/>
      <!-- Right: Three future goal medallions stacked gracefully -->
      <!-- Goal 1: Grocery bags on stairs -->
      <g transform="translate(598, 114)">
        <circle cx="0" cy="0" r="40" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="-20" y="-6" width="18" height="24" rx="2" fill="{pal["accent"]}"/>
        <path d="M -16 -6 A 5 5 0 0 1 -6 -6" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="2" y="-12" width="18" height="30" rx="2" fill="{pal["cream"]}"/>
        <path d="M 6 -12 A 5 5 0 0 1 16 -12" fill="none" stroke="{pal["accent"]}" stroke-width="2.5"/>
      </g>
      <!-- Goal 2: Lifting a grandchild silhouette -->
      <g transform="translate(686, 186)">
        <circle cx="0" cy="0" r="42" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="-10" cy="-14" r="8" fill="{pal["cream"]}"/>
        <rect x="-18" y="-4" width="16" height="26" rx="4" fill="{pal["cream"]}"/>
        <circle cx="14" cy="-6" r="6" fill="{pal["accent"]}"/>
        <rect x="8" y="2" width="12" height="18" rx="3" fill="{pal["accent"]}"/>
        <line x1="-2" y1="2" x2="10" y2="0" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Goal 3: Rising from ground arrow -->
      <g transform="translate(658, 286)">
        <circle cx="0" cy="0" r="38" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="-18" y1="18" x2="18" y2="18" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="0" y1="12" x2="0" y2="-16" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <polyline points="-12,-4 0,-18 12,-4" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Subtle dotted stairs rising on left to connect reserve -->
      <polyline points="202,216 228,216 228,252 338,252 338,286 474,286 474,316 610,316"
                fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.4"/>
    ''')


def _s121_05(pal: dict) -> str:
    """La zona 2: steady cyclist riding inside an accented target corridor flanked by mitochondria."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Zone 2 horizontal sweet-spot corridor band -->
      <rect x="44" y="138" width="712" height="114" rx="14" fill="{pal["accent"]}" opacity="0.14"/>
      <line x1="44" y1="138" x2="756" y2="138" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="8 8" opacity="0.68"/>
      <line x1="44" y1="252" x2="756" y2="252" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="8 8" opacity="0.68"/>
      <!-- Steady rhythmic wave riding smoothly inside corridor -->
      <path d="M 52 198 Q 108 168 164 198 T 276 198 T 388 198 T 500 198 T 612 198 T 724 198"
            fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" opacity="0.88"/>
      <!-- Upper zone spike faint (too hard) -->
      <path d="M 88 94 L 122 68 L 152 104 L 182 62 L 214 96" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.34"/>
      <!-- Stylized road cyclist centered inside halo -->
      {halo(392, 232, 128, pal["cream"], 0.25, 0.08)}
      <g transform="translate(392, 294)">
        <!-- Wheels -->
        <circle cx="-84" cy="24" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="-84" cy="24" r="8" fill="{pal["accent"]}"/>
        <circle cx="84" cy="24" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="84" cy="24" r="8" fill="{pal["accent"]}"/>
        <!-- Frame -->
        <polyline points="-84,24 -12,-36 62,-32 84,24" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
        <polyline points="-84,24 6,24 -12,-36" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
        <line x1="62" y1="-32" x2="72" y2="-52" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-18" y1="-48" x2="-4" y2="-48" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Cyclist silhouette leaning smoothly forward -->
        <circle cx="28" cy="-106" r="18" fill="{pal["cream"]}"/>
        <path d="M -22 -48 Q -4 -92 24 -86 L 56 -56 L 44 -48 L 16 -70 L -8 -44 Z" fill="{pal["cream"]}"/>
        <path d="M -18 -46 L 4 -12 L -2 20" fill="none" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Floating mitochondria capsules burning fuel smoothly -->
      <g transform="translate(154, 194) rotate(-18)">
        <rect x="-46" y="-22" width="92" height="44" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -28 0 Q -20 -12 -12 0 T 4 0 T 20 0 T 30 0" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <g transform="translate(648, 190) rotate(14)">
        <rect x="-46" y="-22" width="92" height="44" rx="22" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <path d="M -28 0 Q -20 -12 -12 0 T 4 0 T 20 0 T 30 0" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Small steady fuel spark dots -->
      {star4(232, 162, 8, pal["cream"])}
      {star4(584, 152, 10, pal["accent"])}
      {star4(690, 232, 7, pal["cream"])}
    ''')


def _s121_06(pal: dict) -> str:
    """Il fiato e la forza: dual monumental icons — oxygen-rich lungs & grip strength dumbbell."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle vertical balance spine -->
      <line x1="400" y1="62" x2="400" y2="346" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="5 8" opacity="0.22"/>
      <!-- LEFT MONUMENT: Lungs & VO2max arc gauge -->
      <g transform="translate(226, 214)">
        {halo(0, 0, 128, pal["accent"], 0.42, 0.14)}
        <!-- High VO2max arc gauge framing top -->
        <path d="M -116 18 A 116 116 0 1 1 116 18" fill="none" stroke="{pal["muted"]}" stroke-width="8" opacity="0.28" stroke-linecap="round"/>
        <path d="M -116 18 A 116 116 0 0 1 92 -70" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <circle cx="92" cy="-70" r="8" fill="{pal["cream"]}"/>
        <!-- Trachea & bronchial tree -->
        <line x1="0" y1="-84" x2="0" y2="-16" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <path d="M 0 -22 L -34 10" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <path d="M 0 -22 L 34 10" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <!-- Left & right lung lobes -->
        <path d="M -14 -44 C -58 -40 -76 4 -72 52 C -68 78 -36 82 -14 66 Z" fill="{pal["cream"]}"/>
        <path d="M 14 -44 C 58 -40 76 4 72 52 C 68 78 36 82 14 66 Z" fill="{pal["cream"]}" opacity="0.9"/>
        <!-- Rising oxygen bubbles inside lungs -->
        <circle cx="-40" cy="24" r="9" fill="{pal["accent"]}"/>
        <circle cx="-48" cy="-4" r="6" fill="{pal["accent"]}" opacity="0.8"/>
        <circle cx="-28" cy="46" r="5" fill="{pal["accent"]}" opacity="0.65"/>
        <circle cx="42" cy="28" r="10" fill="{pal["accent"]}"/>
        <circle cx="34" cy="-2" r="6.5" fill="{pal["accent"]}" opacity="0.85"/>
        <circle cx="52" cy="50" r="5" fill="{pal["accent"]}" opacity="0.65"/>
      </g>
      <!-- RIGHT MONUMENT: Grip strength & heavy dumbbell -->
      <g transform="translate(574, 214)">
        {halo(0, 0, 128, pal["cream"], 0.32, 0.1)}
        <!-- Concentric strength pulse rings -->
        <circle cx="0" cy="0" r="94" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 7" opacity="0.45"/>
        <circle cx="0" cy="0" r="114" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" opacity="0.22"/>
        <!-- Vertical/tilted heavy barbell plates -->
        <g transform="rotate(-18)">
          <rect x="-106" y="-10" width="212" height="20" rx="6" fill="{pal["cream"]}"/>
          <rect x="-96" y="-56" width="24" height="112" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
          <rect x="-66" y="-42" width="18" height="84" rx="6" fill="{pal["accent"]}"/>
          <rect x="72" y="-56" width="24" height="112" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
          <rect x="48" y="-42" width="18" height="84" rx="6" fill="{pal["accent"]}"/>
          <!-- Firm stylized gripping hand fingers wrapped around bar -->
          <rect x="-26" y="-20" width="52" height="44" rx="14" fill="{pal["cream"]}"/>
          <line x1="-10" y1="-20" x2="-10" y2="24" stroke="{pal["shadow"]}" stroke-width="2.5" opacity="0.45"/>
          <line x1="6" y1="-20" x2="6" y2="24" stroke="{pal["shadow"]}" stroke-width="2.5" opacity="0.45"/>
          <rect x="-18" y="20" width="36" height="62" rx="10" fill="{pal["cream"]}" opacity="0.9"/>
        </g>
        <!-- Bottom baseline accent ticks -->
        <line x1="-54" y1="126" x2="54" y2="126" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def _s121_07(pal: dict) -> str:
    """La salute emotiva: jagged storm behind giving way to glowing sanctuary archway & calm breathing."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left receding storm tangle (past anger/turmoil) -->
      <g opacity="0.46">
        <path d="M 76 198 C 94 148 158 140 176 176 C 210 162 246 190 228 228 C 214 256 108 260 88 232 Z"
              fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="116,192 146,164 134,208 176,174 164,224 202,190"
                  fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
        <polyline points="104,274 138,292 114,316 156,332"
                  fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Gentle bridging stones leading toward sanctuary doorway -->
      <ellipse cx="268" cy="390" rx="28" ry="7" fill="{pal["soft"]}" opacity="0.45"/>
      <ellipse cx="348" cy="390" rx="34" ry="8" fill="{pal["soft"]}" opacity="0.62"/>
      <!-- Monumental glowing sanctuary arch centered-right -->
      {halo(512, 222, 168, pal["accent"], 0.35, 0.14)}
      <path d="M 378 372 L 378 202 A 134 134 0 0 1 646 202 L 646 372 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 402 372 L 402 206 A 110 110 0 0 1 622 206 L 622 372 Z"
            fill="{pal["bg_mid"]}"/>
      <!-- Concentric serene breathing waves inside doorway -->
      <circle cx="512" cy="238" r="96" fill="none" stroke="{pal["accent"]}" stroke-width="1.8" opacity="0.32"/>
      <circle cx="512" cy="238" r="70" fill="none" stroke="{pal["cream"]}" stroke-width="1.6" opacity="0.28"/>
      <!-- Peaceful seated meditative silhouette -->
      <circle cx="512" cy="212" r="22" fill="{pal["cream"]}"/>
      <path d="M 476 318 C 474 268 488 242 512 242 C 536 242 550 268 548 318 Z" fill="{pal["cream"]}"/>
      <ellipse cx="512" cy="322" rx="64" ry="18" fill="{pal["cream"]}"/>
      <!-- Warm glowing heart lantern centered gently over chest -->
      {_heart(512, 286, 26, pal["accent"])}
      <!-- Floating quiet warm sparkles -->
      {star4(446, 152, 9, pal["cream"])}
      {star4(582, 146, 11, pal["accent"])}
      {star4(668, 126, 7, pal["cream"])}
      <circle cx="436" cy="240" r="3.5" fill="{pal["accent"]}" opacity="0.7"/>
      <circle cx="588" cy="244" r="3.5" fill="{pal["cream"]}" opacity="0.7"/>
    ''')


# ===========================================================================
# BOOK 131: Manuale (Epitteto)
# ===========================================================================

def _s131_01(pal: dict) -> str:
    """Cosa dipende da noi: stormy outer circle vs calm glowing inner circle of control."""
    # Storm arrows pointing inward from outer perimeter
    arrows = []
    for deg in (25, 72, 128, 165, 212, 258, 305, 342):
        rad = math.radians(deg)
        x1 = 400 + 188 * math.cos(rad)
        y1 = 225 + 188 * math.sin(rad)
        x2 = 400 + 128 * math.cos(rad)
        y2 = 225 + 128 * math.sin(rad)
        arrows.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{pal["muted"]}" stroke-width="2.8" stroke-linecap="round" opacity="0.5"/>')
    return wrap_svg(f'''
      <!-- Outer chaotic world (outside our control) -->
      <circle cx="400" cy="225" r="196" fill="{pal["shadow"]}" opacity="0.58" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="10 9"/>
      <circle cx="400" cy="225" r="160" fill="none" stroke="{pal["muted"]}" stroke-width="1.2" stroke-dasharray="4 10" opacity="0.3"/>
      {"".join(arrows)}
      <!-- External uncontrollable icons: lightning, cloud, chain link, wind swirl -->
      <polygon points="212,118 232,118 220,144 238,144 206,184 216,152 200,152" fill="{pal["muted"]}" opacity="0.65"/>
      <path d="M 556 124 Q 584 96 616 122 Q 642 120 638 148 L 548 148 Q 536 130 556 124 Z" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="192" y="290" width="42" height="18" rx="9" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.55"/>
      <rect x="218" y="302" width="42" height="18" rx="9" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.55"/>
      <path d="M 552 316 Q 586 292 612 314 Q 630 328 606 340" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" opacity="0.55"/>
      <!-- Inner sanctuary (within our control) -->
      {halo(400, 225, 118, pal["accent"], 0.6, 0.18)}
      <circle cx="400" cy="225" r="88" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="225" r="70" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.65"/>
      <!-- Poised serene mind/compass figure inside -->
      <circle cx="400" cy="196" r="20" fill="{pal["cream"]}"/>
      <path d="M 368 272 C 368 238 380 222 400 222 C 420 222 432 238 432 272 Z" fill="{pal["cream"]}"/>
      <!-- Subtle radiating golden compass needle halo above head -->
      <polygon points="400,148 408,166 400,162 392,166" fill="{pal["accent"]}"/>
      {star4(344, 184, 8, pal["accent"])}
      {star4(456, 184, 8, pal["accent"])}
    ''')


def _s131_02(pal: dict) -> str:
    """I giudizi sulle cose: neutral silent message refracted through prism into turmoil vs calm."""
    return wrap_svg(f'''
      <!-- Quiet background frame arcs -->
      <circle cx="400" cy="225" r="190" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="5 9" opacity="0.16"/>
      <!-- LEFT: Silent message fact (neutral, plain) -->
      <g transform="translate(158, 225)">
        <rect x="-74" y="-44" width="148" height="84" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.2"/>
        <polygon points="-28,40 -6,40 -26,64" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.2" stroke-linejoin="round"/>
        <line x1="-30" y1="39" x2="-5" y2="39" stroke="{pal["shadow"]}" stroke-width="5"/>
        <!-- Three quiet waiting ellipsis dots -->
        <circle cx="-26" cy="-2" r="7" fill="{pal["cream"]}" opacity="0.72"/>
        <circle cx="0" cy="-2" r="7" fill="{pal["cream"]}" opacity="0.72"/>
        <circle cx="26" cy="-2" r="7" fill="{pal["cream"]}" opacity="0.72"/>
      </g>
      <!-- Neutral straight ray entering prism -->
      <line x1="234" y1="225" x2="344" y2="225" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round" opacity="0.78"/>
      <!-- CENTER: Glass judgment prism -->
      {halo(400, 225, 96, pal["accent"], 0.36, 0.14)}
      <polygon points="400,126 472,286 328,286" fill="{pal["bg_mid"]}" fill-opacity="0.75" stroke="{pal["cream"]}" stroke-width="3.8" stroke-linejoin="round"/>
      <polygon points="400,126 426,286 328,286" fill="{pal["cream"]}" opacity="0.08"/>
      <circle cx="400" cy="236" r="10" fill="{pal["accent"]}"/>
      <!-- Emerging UPPER ray: anxious jagged judgment (dim) -->
      <polyline points="444,204 494,168 518,184 548,144 576,162 612,126"
                fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.7"/>
      <g transform="translate(658, 122)" opacity="0.65">
        <path d="M -38 8 C -38 -18 -6 -26 6 -12 C 26 -24 50 -2 38 18 L -32 18 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polygon points="-2,18 10,18 2,34 12,34 -8,54 -2,36 -10,36" fill="{pal["muted"]}"/>
      </g>
      <!-- Emerging LOWER ray: serene straight horizontal wave (luminous) -->
      <path d="M 454 252 Q 508 252 556 296 T 646 296" fill="none" stroke="{pal["accent"]}" stroke-width="5.5" stroke-linecap="round"/>
      <g transform="translate(668, 296)">
        {halo(0, 0, 56, pal["accent"], 0.5, 0.16)}
        <circle cx="0" cy="0" r="34" fill="{pal["cream"]}"/>
        <path d="M -16 2 Q 0 18 16 2" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="-10" cy="-8" r="3.5" fill="{pal["shadow"]}"/>
        <circle cx="10" cy="-8" r="3.5" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s131_03(pal: dict) -> str:
    """La brocca: classical amphora pitcher partially whole and delicately fractured in acceptance."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Pedestal column -->
      <rect x="312" y="346" width="176" height="30" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="334" y="328" width="132" height="18" rx="3" fill="{pal["soft"]}" opacity="0.5"/>
      <!-- Warm halo embracing fragility -->
      {halo(400, 212, 138, pal["accent"], 0.38, 0.14)}
      <!-- Classical pitcher handles -->
      <path d="M 358 124 C 304 124 294 186 330 212" fill="none" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
      <path d="M 442 124 C 496 124 506 186 470 212" fill="none" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round" stroke-dasharray="10 7" opacity="0.65"/>
      <!-- Left solid intact body of pitcher -->
      <path d="M 358 98 L 406 98 L 406 138 L 392 178 L 414 214 L 386 266 L 410 328 L 352 328 C 314 292 310 210 348 168 C 358 156 364 132 358 98 Z"
            fill="{pal["cream"]}"/>
      <!-- Right dashed translucent half hinting impermanence -->
      <path d="M 406 98 L 442 98 C 436 132 442 156 452 168 C 490 210 486 292 448 328 L 410 328"
            fill="{pal["accent"]}" fill-opacity="0.2" stroke="{pal["cream"]}" stroke-width="3.2" stroke-dasharray="8 6"/>
      <!-- Delicate floating glowing ceramic shards drifting away peacefully -->
      <polygon points="434,196 472,186 462,216 426,214" fill="{pal["accent"]}" opacity="0.92" transform="rotate(14 450 202)"/>
      <polygon points="468,244 498,256 482,276 456,262" fill="{pal["cream"]}" opacity="0.82" transform="rotate(24 476 260)"/>
      <polygon points="444,290 468,286 460,308" fill="{pal["accent"]}" opacity="0.72" transform="rotate(-12 456 298)"/>
      <!-- Rim lip -->
      <rect x="344" y="84" width="112" height="16" rx="8" fill="{pal["cream"]}"/>
      <!-- Quiet glowing heart motif on the intact side -->
      {_heart(366, 232, 24, pal["accent"])}
      <!-- Soft hairline sparkles -->
      {star4(524, 152, 10, pal["accent"])}
      {star4(278, 170, 8, pal["cream"])}
    ''')


def _s131_04(pal: dict) -> str:
    """La parte nella commedia: theatrical spotlight stage with lone upright actor & unchosen role props."""
    return wrap_svg(f'''
      <!-- Stage floor -->
      <rect x="0" y="344" width="800" height="106" fill="{pal["shadow"]}" opacity="0.72"/>
      <ellipse cx="400" cy="348" rx="224" ry="28" fill="{pal["accent"]}" opacity="0.22"/>
      <line x1="0" y1="344" x2="800" y2="344" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28"/>
      <!-- Dramatic warm spotlight cone from top -->
      <polygon points="348,0 452,0 594,352 206,352" fill="{pal["cream"]}" opacity="0.09"/>
      <!-- Left & right theater velvet curtains -->
      <path d="M 0 0 L 182 0 Q 154 118 118 228 Q 92 312 132 450 L 0 450 Z" fill="{pal["shadow"]}"/>
      <path d="M 182 0 Q 154 118 118 228 Q 92 312 132 450" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.58"/>
      <path d="M 800 0 L 618 0 Q 646 118 682 228 Q 708 312 668 450 L 800 450 Z" fill="{pal["shadow"]}"/>
      <path d="M 618 0 Q 646 118 682 228 Q 708 312 668 450" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.58"/>
      <!-- Upper valance drape -->
      <path d="M 0 0 L 800 0 L 800 48 Q 660 88 530 48 Q 400 88 270 48 Q 140 88 0 48 Z" fill="{pal["bg_dark"]}" opacity="0.9"/>
      <!-- Subtle unchosen script/role props drifting quietly in side wings -->
      <!-- Crown (left wing) -->
      <g transform="translate(232, 166) rotate(-12)" opacity="0.45">
        <polygon points="-24,14 -28,-14 -10,0 0,-20 10,0 28,-14 24,14" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      </g>
      <!-- Cane / walking staff (right wing) -->
      <g transform="translate(572, 178) rotate(14)" opacity="0.45">
        <path d="M -8 -20 A 10 10 0 0 1 12 -20 L 12 36" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Scroll of the fixed script floating slightly above -->
      <g transform="translate(400, 96)">
        <rect x="-46" y="-12" width="92" height="24" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <circle cx="-46" cy="0" r="8" fill="{pal["accent"]}"/>
        <circle cx="46" cy="0" r="8" fill="{pal["accent"]}"/>
      </g>
      <!-- Center actor silhouette performing role with poise -->
      {halo(400, 224, 96, pal["accent"], 0.4, 0.14)}
      {figure(400, 178, pal["cream"], 0.94)}
      <!-- Subtle gleaming mask/star emblem on chest -->
      {star4(400, 246, 12, pal["accent"])}
    ''')


def _s131_05(pal: dict) -> str:
    """Il banchetto: overhead circular banquet table with drifting dish and poised moderate portion."""
    return wrap_svg(f'''
      <!-- Outer room atmospheric halo -->
      <circle cx="400" cy="225" r="204" fill="{pal["shadow"]}" opacity="0.32"/>
      <!-- Giant overhead circular banquet table -->
      <circle cx="400" cy="225" r="176" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="400" cy="225" r="144" fill="{pal["bg_mid"]}"/>
      <!-- Revolving dashed serving track -->
      <circle cx="400" cy="225" r="98" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="9 8" opacity="0.65"/>
      <!-- Direction chevrons on track -->
      <polyline points="488,166 502,172 492,184" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="312,284 298,278 308,266" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Centerpiece vessel -->
      <circle cx="400" cy="225" r="36" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      {star4(400, 225, 16, pal["accent"])}
      <!-- Departing platter top-right (left to pass peacefully) -->
      <g transform="translate(490, 146)" opacity="0.48">
        <ellipse cx="0" cy="0" rx="34" ry="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="-8" cy="-2" r="7" fill="{pal["muted"]}"/>
        <circle cx="9" cy="3" r="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Approaching platter top-left (wait patiently) -->
      <g transform="translate(308, 146)" opacity="0.48">
        <ellipse cx="0" cy="0" rx="34" ry="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="0" cy="0" r="9" fill="{pal["muted"]}"/>
      </g>
      <!-- Nearest glowing platter & modest calm plate right in front -->
      {halo(400, 326, 56, pal["accent"], 0.55, 0.2)}
      <circle cx="400" cy="326" r="36" fill="{pal["cream"]}"/>
      <circle cx="400" cy="326" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="2.2" opacity="0.6"/>
      <!-- Neat moderate portion centered on plate -->
      <circle cx="392" cy="324" r="9" fill="{pal["accent"]}"/>
      <circle cx="408" cy="330" r="7" fill="{pal["shadow"]}" opacity="0.7"/>
      <!-- Calm minimalist hands framing plate without grabbing -->
      <rect x="332" y="346" width="18" height="44" rx="9" fill="{pal["cream"]}" transform="rotate(-18 341 368)"/>
      <rect x="450" y="346" width="18" height="44" rx="9" fill="{pal["cream"]}" transform="rotate(18 459 368)"/>
      <!-- Faint outer guest seat rings -->
      <circle cx="176" cy="225" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.3"/>
      <circle cx="624" cy="225" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.3"/>
      <circle cx="400" cy="24" r="22" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.25"/>
    ''')


def _s131_06(pal: dict) -> str:
    """Gli altri difetti: deflected rumor darts glancing off serene shield above deeper hidden iceberg dots."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Subtle faint waterline separating visible criticism vs unseen flaws -->
      <line x1="398" y1="316" x2="732" y2="316" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.28"/>
      <!-- LEFT: Sharp rumor/criticism darts flying in -->
      <g>
        <line x1="88" y1="138" x2="296" y2="188" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="308,191 286,178 282,196" fill="{pal["muted"]}"/>
        <line x1="68" y1="216" x2="288" y2="216" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linecap="round"/>
        <polygon points="302,216 280,206 280,226" fill="{pal["muted"]}"/>
        <line x1="112" y1="288" x2="292" y2="246" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="304,243 280,239 286,257" fill="{pal["muted"]}"/>
        <!-- Small deflected arrows dropping harmlessly down -->
        <line x1="322" y1="262" x2="282" y2="326" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.5"/>
        <line x1="330" y1="282" x2="318" y2="342" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.4"/>
      </g>
      <!-- CENTER: Curved serene deflection shield -->
      <path d="M 358 106 Q 310 218 358 326" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 372 126 Q 332 218 372 306" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
      <!-- Spark at contact point -->
      {star4(328, 216, 12, pal["accent"])}
      <!-- RIGHT: Calm unbothered figure + subtle deeper iceberg triangle below -->
      {halo(526, 206, 108, pal["accent"], 0.36, 0.14)}
      {figure(526, 152, pal["cream"], 0.88)}
      <!-- Calm open horizontal palm balance line -->
      <line x1="468" y1="224" x2="584" y2="224" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="4 6" opacity="0.55"/>
      <!-- Unseen other flaws quietly acknowledged below the surface (dotted cluster) -->
      <g transform="translate(526, 366)" opacity="0.7">
        <circle cx="-48" cy="18" r="8" fill="{pal["soft"]}"/>
        <circle cx="-18" cy="34" r="11" fill="{pal["accent"]}" opacity="0.75"/>
        <circle cx="16" cy="24" r="9" fill="{pal["soft"]}"/>
        <circle cx="46" cy="36" r="10" fill="{pal["muted"]}"/>
        <circle cx="0" cy="10" r="6" fill="{pal["cream"]}" opacity="0.65"/>
      </g>
    ''')


def _s131_07(pal: dict) -> str:
    """Sembrare sciocchi: solitary resolute climber ascending luminous trail past dim mocking crowd."""
    return wrap_svg(f'''
      <!-- Layered mountain silhouette backdrop -->
      <polygon points="0,390 198,274 364,390" fill="{pal["shadow"]}" opacity="0.55"/>
      <polygon points="248,390 546,118 800,342 800,450 248,450" fill="{pal["shadow"]}" opacity="0.7"/>
      <polygon points="354,390 618,98 800,264 800,450 354,450" fill="{pal["bg_dark"]}" opacity="0.82"/>
      <!-- Luminous upward winding trail leading to crest -->
      <path d="M 164 388 Q 290 326 392 308 T 592 178" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 164 388 Q 290 326 392 308 T 592 178" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 9" opacity="0.7"/>
      <!-- Summit star halo -->
      {halo(618, 98, 72, pal["accent"], 0.45, 0.16)}
      {star4(618, 98, 22, pal["accent"])}
      {star4(618, 98, 9, pal["cream"])}
      <!-- Dim lower crowd watching / pointing from the flat valley -->
      <g opacity="0.52">
        {figure(108, 290, pal["muted"], 0.46)}
        {figure(154, 294, pal["muted"], 0.44)}
        {figure(202, 298, pal["muted"], 0.42)}
        <!-- Small chattering/mocking speech bubbles -->
        <rect x="86" y="236" width="52" height="28" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="100" y1="250" x2="124" y2="250" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <rect x="160" y="246" width="58" height="28" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <circle cx="178" cy="260" r="3" fill="{pal["muted"]}"/>
        <circle cx="190" cy="260" r="3" fill="{pal["muted"]}"/>
        <circle cx="202" cy="260" r="3" fill="{pal["muted"]}"/>
      </g>
      <!-- Solitary confident climber ascending high along the glowing ridge -->
      <g transform="translate(508, 174) scale(0.72)">
        <circle cx="0" cy="-12" r="22" fill="{pal["cream"]}"/>
        <path d="M -24 20 Q 0 6 24 20 L 20 82 L -20 82 Z" fill="{pal["cream"]}"/>
        <path d="M -16 80 L -36 140" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <path d="M 14 80 L 38 128" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <!-- Walking stick held firmly -->
        <line x1="36" y1="18" x2="66" y2="126" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Quiet floor band baseline -->
      <line x1="0" y1="390" x2="800" y2="390" stroke="{pal["cream"]}" stroke-width="1.4" opacity="0.22"/>
    ''')


# ===========================================================================
# BOOK 141: Sapiens. Da animali a dei (Yuval Noah Harari)
# ===========================================================================

def _s141_01(pal: dict) -> str:
    """Il leone della Peugeot: monumental geometric heraldic lion seal floating above fading physical pillars."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Subtle dotted legal threads anchoring seal to physical world below -->
      <line x1="400" y1="226" x2="178" y2="300" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.5"/>
      <line x1="400" y1="226" x2="400" y2="300" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.5"/>
      <line x1="400" y1="226" x2="622" y2="300" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.5"/>
      <!-- Bottom translucent interchangeable physical pillars -->
      <!-- Factory silhouette -->
      <g transform="translate(178, 340)" opacity="0.46">
        <polygon points="-58,38 -58,-18 -24,-2 -24,-18 10,-2 10,-18 42,-2 42,-42 58,-42 58,38"
                 fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 4"/>
      </g>
      <!-- Rotating worker silhouettes -->
      <g transform="translate(400, 340)" opacity="0.48">
        <circle cx="-30" cy="-16" r="10" fill="{pal["muted"]}"/>
        <rect x="-42" y="-2" width="24" height="36" rx="6" fill="{pal["muted"]}"/>
        <circle cx="0" cy="-20" r="11" fill="{pal["cream"]}" opacity="0.7"/>
        <rect x="-13" y="-5" width="26" height="40" rx="6" fill="{pal["cream"]}" opacity="0.7"/>
        <circle cx="30" cy="-16" r="10" fill="{pal["muted"]}"/>
        <rect x="18" y="-2" width="24" height="36" rx="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Car wheel outline -->
      <g transform="translate(622, 340)" opacity="0.46">
        <circle cx="0" cy="4" r="34" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="7 5"/>
        <circle cx="0" cy="4" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Monumental glowing heraldic crest emblem floating above -->
      {halo(400, 148, 128, pal["accent"], 0.45, 0.16)}
      <path d="M 400 54 L 486 84 L 474 176 Q 464 218 400 246 Q 336 218 326 176 L 314 84 Z"
            fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linejoin="round"/>
      <path d="M 400 72 L 468 96 L 458 170 Q 450 202 400 226 Q 350 202 342 170 L 332 96 Z"
            fill="none" stroke="{pal["cream"]}" stroke-width="1.6" opacity="0.45"/>
      <!-- Bold geometric rampant lion silhouette inside shield -->
      <g transform="translate(400, 152)">
        <path d="M -26 -42 C -14 -58 12 -58 18 -38 C 24 -24 14 -12 2 -8 L 28 -26 L 36 -14 L 10 12 L 26 42 L 10 48 L -6 18 L -18 46 L -34 40 L -16 6 L -34 -8 L -28 -22 L -14 -12 Z"
              fill="{pal["cream"]}"/>
        <!-- Sweeping heraldic tail -->
        <path d="M -14 14 Q -46 10 -44 -20 Q -42 -36 -28 -36" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="-28" cy="-36" r="6" fill="{pal["accent"]}"/>
      </g>
      <!-- Shared belief dots orbiting crest -->
      {star4(268, 134, 10, pal["cream"])}
      {star4(532, 134, 10, pal["cream"])}
    ''')


def _s141_02(pal: dict) -> str:
    """La rivoluzione cognitiva: campfire gathering blooming into a constellation of shared myths."""
    constellation_pts = [(196, 114), (288, 78), (400, 108), (520, 74), (618, 120), (476, 174), (326, 172)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (1, 6), (2, 6), (2, 5), (3, 5), (5, 6)]
    lines = "".join(
        f'<line x1="{constellation_pts[a][0]}" y1="{constellation_pts[a][1]}" '
        f'x2="{constellation_pts[b][0]}" y2="{constellation_pts[b][1]}" '
        f'stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 5" opacity="0.6"/>'
        for a, b in edges
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Night sky myth dome arc -->
      <path d="M 96 376 A 304 304 0 0 1 704 376" fill="{pal["bg_mid"]}" opacity="0.45"/>
      <!-- Shared imagined constellation above campfire -->
      {lines}
      {_node_dots(constellation_pts, 6, pal["cream"], 0.9)}
      <!-- Mythical imagined symbols glowing inside constellation nodes -->
      <!-- Crescent moon -->
      <path d="M 284 56 A 26 26 0 1 0 314 94 A 20 20 0 1 1 284 56 Z" fill="{pal["accent"]}"/>
      <!-- Radiant spirit star -->
      {halo(400, 108, 44, pal["accent"], 0.45, 0.16)}
      {star4(400, 108, 22, pal["cream"])}
      <!-- Geometric totem / winged silhouette -->
      <polygon points="520,56 544,82 520,94 496,82" fill="{pal["accent"]}" opacity="0.9"/>
      <polygon points="196,92 214,128 178,128" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Graceful rising smoke ribbons linking fire to myth sky -->
      <path d="M 400 288 Q 374 236 400 184 Q 422 146 400 128" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.34"/>
      <path d="M 382 296 Q 332 246 326 178" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.45"/>
      <path d="M 418 296 Q 468 246 476 178" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.45"/>
      <!-- Warm glowing campfire centered on ground -->
      {halo(400, 326, 86, pal["accent"], 0.42, 0.2)}
      <!-- Crossed firewood logs -->
      <rect x="358" y="356" width="84" height="12" rx="5" fill="{pal["shadow"]}" transform="rotate(-14 400 362)"/>
      <rect x="358" y="356" width="84" height="12" rx="5" fill="{pal["shadow"]}" transform="rotate(14 400 362)"/>
      <!-- Flame tongues -->
      <path d="M 400 272 C 424 302 436 330 416 356 L 384 356 C 364 330 376 302 400 272 Z" fill="{pal["accent"]}"/>
      <path d="M 400 302 C 414 318 418 338 408 354 L 392 354 C 382 338 386 318 400 302 Z" fill="{pal["cream"]}"/>
      <!-- Sapiens silhouettes gathered tightly around the fire listening -->
      <g transform="translate(274, 306) scale(0.56)">
        <circle cx="0" cy="0" r="24" fill="{pal["cream"]}"/>
        <path d="M -28 32 Q 0 18 28 32 L 26 118 L -26 118 Z" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(526, 306) scale(0.56)">
        <circle cx="0" cy="0" r="24" fill="{pal["cream"]}"/>
        <path d="M -28 32 Q 0 18 28 32 L 26 118 L -26 118 Z" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(198, 320) scale(0.46)" opacity="0.72">
        <circle cx="0" cy="0" r="24" fill="{pal["soft"]}"/>
        <path d="M -28 32 Q 0 18 28 32 L 26 118 L -26 118 Z" fill="{pal["soft"]}"/>
      </g>
      <g transform="translate(602, 320) scale(0.46)" opacity="0.72">
        <circle cx="0" cy="0" r="24" fill="{pal["soft"]}"/>
        <path d="M -28 32 Q 0 18 28 32 L 26 118 L -26 118 Z" fill="{pal["soft"]}"/>
      </g>
    ''')


def _s141_03(pal: dict) -> str:
    """Pettegolezzi e 150 persone: intimate gossip ring (<150) vs vast coordinated city under shared arch."""
    # Left gossip ring nodes
    ring = []
    for i in range(10):
        ang = math.radians(i * 36)
        ring.append((204 + 92 * math.cos(ang), 232 + 92 * math.sin(ang)))
    gossip_edges = [(0, 2), (2, 5), (5, 7), (7, 9), (9, 1), (1, 4), (4, 6), (6, 8), (8, 3), (3, 0)]
    gossip_lines = "".join(
        f'<line x1="{ring[a][0]:.1f}" y1="{ring[a][1]:.1f}" x2="{ring[b][0]:.1f}" y2="{ring[b][1]:.1f}" '
        f'stroke="{pal["cream"]}" stroke-width="1.6" opacity="0.4"/>'
        for a, b in gossip_edges
    )
    ring_dots = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{pal["cream"] if i % 2 == 0 else pal["accent"]}"/>'
        for i, (x, y) in enumerate(ring)
    )
    # Right vast crowd dots under shared dome
    crowd = []
    for r_idx, ry in enumerate(range(236, 368, 28)):
        for c_idx, rx in enumerate(range(448, 738, 26)):
            col = pal["accent"] if (r_idx + c_idx) % 5 == 0 else pal["cream"]
            op = 0.85 if r_idx < 3 else 0.65
            crowd.append(f'<circle cx="{rx}" cy="{ry}" r="7" fill="{col}" opacity="{op}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {split_divider(pal, 384, True, 48, 396)}
      <!-- LEFT: Intimate tight gossip band -->
      <circle cx="204" cy="232" r="126" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="4 7" opacity="0.22"/>
      {gossip_lines}
      {ring_dots}
      <!-- Subtle central speech bubble motif -->
      <rect x="176" y="210" width="56" height="36" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <circle cx="192" cy="228" r="3.5" fill="{pal["accent"]}"/>
      <circle cx="204" cy="228" r="3.5" fill="{pal["accent"]}"/>
      <circle cx="216" cy="228" r="3.5" fill="{pal["accent"]}"/>
      <!-- RIGHT: Vast coordinated society held together by shared overhead arch & crown -->
      {halo(592, 134, 86, pal["accent"], 0.45, 0.16)}
      <!-- Monumental unifying dome arch spanning entire crowd -->
      <path d="M 432 378 L 432 246 A 160 156 0 0 1 752 246 L 752 378" fill="none" stroke="{pal["accent"]}" stroke-width="4" opacity="0.82"/>
      <path d="M 454 378 L 454 252 A 138 134 0 0 1 730 252 L 730 378" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.35"/>
      <!-- Connecting luminous threads radiating from shared myth crest to crowd -->
      <line x1="592" y1="146" x2="478" y2="232" stroke="{pal["accent"]}" stroke-width="1.5" opacity="0.35"/>
      <line x1="592" y1="146" x2="546" y2="232" stroke="{pal["accent"]}" stroke-width="1.5" opacity="0.35"/>
      <line x1="592" y1="146" x2="638" y2="232" stroke="{pal["accent"]}" stroke-width="1.5" opacity="0.35"/>
      <line x1="592" y1="146" x2="706" y2="232" stroke="{pal["accent"]}" stroke-width="1.5" opacity="0.35"/>
      <!-- Shared crown emblem at apex -->
      <polygon points="562,146 558,116 578,132 592,108 606,132 626,116 622,146" fill="{pal["accent"]}"/>
      <circle cx="592" cy="100" r="5" fill="{pal["cream"]}"/>
      <!-- Orderly sea of cooperating individuals -->
      {"".join(crowd)}
    ''')


def _s141_04(pal: dict) -> str:
    """La grande truffa: towering golden wheat stalks arching over tiny bent farmers tending furrows."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Plowed soil furrows -->
      <path d="M 44 398 Q 400 376 756 398" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.28"/>
      <path d="M 44 418 Q 400 400 756 418" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.22"/>
      <!-- Monumental sun-halo behind wheat -->
      {halo(420, 178, 152, pal["accent"], 0.3, 0.14)}
      <!-- Towering dominating wheat stalks overarching the whole frame -->
      {_wheat_stalk(178, 370, 290, 56, pal, pal["soft"], 1.05)}
      {_wheat_stalk(296, 370, 326, 42, pal, pal["accent"], 1.25)}
      {_wheat_stalk(448, 370, 336, -34, pal, pal["accent"], 1.3)}
      {_wheat_stalk(594, 370, 298, -48, pal, pal["soft"], 1.1)}
      {_wheat_stalk(678, 370, 250, -32, pal, pal["muted"], 0.9)}
      <!-- Tiny stooped farmer silhouettes laboring beneath the giant crop -->
      <g transform="translate(238, 344)">
        <circle cx="-12" cy="-22" r="10" fill="{pal["cream"]}"/>
        <path d="M -10 -12 Q 8 -6 14 24 L -4 26 L -14 -2 Z" fill="{pal["cream"]}"/>
        <line x1="-18" y1="-4" x2="-38" y2="26" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <g transform="translate(382, 344)">
        <circle cx="10" cy="-20" r="10" fill="{pal["cream"]}"/>
        <path d="M 8 -10 Q -8 -4 -14 26 L 4 26 L 14 0 Z" fill="{pal["cream"]}"/>
        <line x1="14" y1="-2" x2="36" y2="24" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <g transform="translate(524, 344)">
        <circle cx="-10" cy="-22" r="10" fill="{pal["cream"]}"/>
        <path d="M -8 -12 Q 8 -6 12 24 L -6 26 L -14 -2 Z" fill="{pal["cream"]}"/>
        <!-- Heavy basket carried -->
        <path d="M -28 -8 L -8 -8 L -12 8 L -24 8 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Faint airy memory inset top-left: simple wild berry branch & light freedom -->
      <g transform="translate(106, 98)" opacity="0.72">
        <circle cx="0" cy="0" r="40" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 5"/>
        <path d="M -22 14 Q -2 -4 18 -14" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <circle cx="-4" cy="-4" r="6" fill="{pal["accent"]}"/>
        <circle cx="8" cy="-12" r="5" fill="{pal["accent"]}"/>
        <circle cx="-12" cy="8" r="5" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s141_05(pal: dict) -> str:
    """La fiducia nel denaro: shell -> coin -> banknote -> digital grid arched above two meeting trust hands."""
    return wrap_svg(f'''
      <!-- Connecting luminous trust arc across the four forms of money -->
      <path d="M 134 196 Q 400 72 666 196" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="8 8" opacity="0.72"/>
      <!-- 1. Seashell (cowrie) -->
      <g transform="translate(134, 196)">
        <circle cx="0" cy="0" r="54" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <ellipse cx="0" cy="0" rx="22" ry="30" fill="{pal["cream"]}"/>
        <path d="M 0 -24 Q 6 0 0 24" fill="none" stroke="{pal["shadow"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="-10" y1="-10" x2="10" y2="-10" stroke="{pal["accent"]}" stroke-width="2" stroke-linecap="round"/>
        <line x1="-12" y1="0" x2="12" y2="0" stroke="{pal["accent"]}" stroke-width="2" stroke-linecap="round"/>
        <line x1="-10" y1="10" x2="10" y2="10" stroke="{pal["accent"]}" stroke-width="2" stroke-linecap="round"/>
      </g>
      <!-- 2. Silver coin -->
      <g transform="translate(310, 144)">
        <circle cx="0" cy="0" r="54" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="0" cy="0" r="34" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="24" fill="none" stroke="{pal["shadow"]}" stroke-width="2.5" opacity="0.5"/>
        {star4(0, 0, 12, pal["accent"])}
      </g>
      <!-- 3. Paper banknote -->
      <g transform="translate(490, 144)">
        <circle cx="0" cy="0" r="54" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="-36" y="-22" width="72" height="44" rx="5" fill="{pal["accent"]}"/>
        <rect x="-28" y="-14" width="56" height="28" rx="3" fill="none" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.45"/>
        <circle cx="0" cy="0" r="10" fill="{pal["cream"]}"/>
      </g>
      <!-- 4. Digital screen / pixel grid -->
      <g transform="translate(666, 196)">
        <circle cx="0" cy="0" r="54" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <rect x="-30" y="-22" width="60" height="44" rx="6" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="-20" y="-10" width="12" height="20" rx="2" fill="{pal["accent"]}"/>
        <rect x="-4" y="-16" width="10" height="26" rx="2" fill="{pal["cream"]}"/>
        <rect x="10" y="-4" width="10" height="14" rx="2" fill="{pal["accent"]}" opacity="0.75"/>
      </g>
      <!-- Converging dotted pillars into central shared trust foundation -->
      <line x1="134" y1="250" x2="364" y2="332" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.32"/>
      <line x1="310" y1="198" x2="386" y2="322" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.32"/>
      <line x1="490" y1="198" x2="414" y2="322" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.32"/>
      <line x1="666" y1="250" x2="436" y2="332" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.32"/>
      <!-- Shared trust foundation: luminous halo & stylized meeting hands -->
      {halo(400, 344, 96, pal["accent"], 0.45, 0.2)}
      <path d="M 188 360 L 330 330 L 392 346 L 372 372 L 188 386 Z" fill="{pal["cream"]}"/>
      <path d="M 612 360 L 470 330 L 408 346 L 428 372 L 612 386 Z" fill="{pal["accent"]}"/>
      <circle cx="400" cy="348" r="24" fill="{pal["cream"]}"/>
      {checkmark(400, 348, 22, pal["accent"], pal["shadow"])}
    ''')


def _s141_06(pal: dict) -> str:
    """L'arrivo in Australia: arriving canoe with spear silhouettes facing vanishing giant megafauna echoes."""
    return wrap_svg(f'''
      <!-- Sky horizon warm glow -->
      <circle cx="568" cy="186" r="144" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Ocean on left -->
      <rect x="0" y="294" width="320" height="156" fill="{pal["shadow"]}" opacity="0.72"/>
      <path d="M 0 294 Q 60 282 120 294 T 240 294 T 320 294" fill="none" stroke="{pal["cream"]}" stroke-width="2.8" opacity="0.68"/>
      <!-- Australia landmass shoreline plateau on right -->
      <path d="M 284 450 L 304 294 Q 400 264 520 278 L 800 266 L 800 450 Z" fill="{pal["shadow"]}"/>
      <path d="M 304 294 Q 400 264 520 278 L 800 266" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
      <!-- Arriving wooden canoe with explorers & spears -->
      <g transform="translate(154, 286)">
        <path d="M -82 -4 L 78 -4 Q 60 24 0 26 Q -62 24 -82 -4 Z" fill="{pal["accent"]}"/>
        <!-- Standing silhouettes -->
        <circle cx="-32" cy="-42" r="11" fill="{pal["cream"]}"/>
        <rect x="-42" y="-30" width="20" height="28" rx="4" fill="{pal["cream"]}"/>
        <line x1="-18" y1="-58" x2="-10" y2="-4" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="16" cy="-46" r="12" fill="{pal["cream"]}"/>
        <rect x="5" y="-34" width="22" height="32" rx="4" fill="{pal["cream"]}"/>
        <line x1="34" y1="-70" x2="26" y2="-4" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Faint dotted ghost echo of giant marsupials fading behind -->
      <g transform="translate(652, 232)" opacity="0.34">
        <path d="M -52 38 C -56 -12 -14 -44 36 -30 C 66 -22 72 8 62 38 Z" fill="none" stroke="{pal["cream"]}" stroke-width="2.8" stroke-dasharray="6 6"/>
      </g>
      <!-- Giant Diprotodon silhouette (solid foreground) -->
      <g transform="translate(500, 224)">
        <ellipse cx="0" cy="0" rx="68" ry="44" fill="{pal["cream"]}" opacity="0.88"/>
        <ellipse cx="-66" cy="-10" rx="28" ry="22" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="-44" y="28" width="18" height="36" rx="5" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="26" y="28" width="18" height="36" rx="5" fill="{pal["cream"]}" opacity="0.88"/>
        <circle cx="-74" cy="-14" r="3.5" fill="{pal["shadow"]}"/>
      </g>
      <!-- Towering giant kangaroo silhouette -->
      <g transform="translate(646, 200)">
        <path d="M -18 76 L -28 24 C -28 -26 -8 -58 18 -64 L 30 -88 L 40 -76 L 34 -52 L 54 -44 L 46 -32 L 22 -30 C 26 2 22 44 10 76 Z"
              fill="{pal["accent"]}" opacity="0.88"/>
        <path d="M -14 58 Q -58 72 -88 86" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round" opacity="0.88"/>
        <ellipse cx="14" cy="76" rx="24" ry="8" fill="{pal["accent"]}" opacity="0.88"/>
      </g>
      <!-- Fading horizon stars -->
      <circle cx="520" cy="116" r="4" fill="{pal["cream"]}" opacity="0.45"/>
      <circle cx="634" cy="96" r="3.5" fill="{pal["accent"]}" opacity="0.6"/>
      <circle cx="716" cy="136" r="3" fill="{pal["cream"]}" opacity="0.35"/>
    ''')


def _s141_07(pal: dict) -> str:
    """Le mappe vuote: cluttered filled medieval map vs bold open uncharted blank map inviting discovery."""
    return wrap_svg(f'''
      <!-- Double-spread map backing -->
      <rect x="64" y="68" width="672" height="314" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="400" y1="68" x2="400" y2="382" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <!-- LEFT PAGE: Cluttered medieval map filled edge-to-edge with peaks, castles & sea serpent -->
      <g>
        <rect x="82" y="86" width="300" height="278" rx="6" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.85"/>
        <!-- Crowded wave lines -->
        {"".join(f'<path d="M 96 {y} Q 136 {y - 10} 176 {y} T 256 {y} T 336 {y} L 368 {y}" fill="none" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.38"/>' for y in range(114, 356, 32))}
        <!-- Packed mountain peaks -->
        <polygon points="104,164 134,114 164,164" fill="{pal["muted"]}" opacity="0.55"/>
        <polygon points="148,164 176,120 204,164" fill="{pal["muted"]}" opacity="0.45"/>
        <polygon points="274,158 304,112 334,158" fill="{pal["muted"]}" opacity="0.55"/>
        <!-- Coiled sea serpent silhouette filling middle -->
        <path d="M 114 252 Q 146 212 178 252 T 242 252 T 306 232" fill="none" stroke="{pal["soft"]}" stroke-width="11" stroke-linecap="round" opacity="0.68"/>
        <circle cx="310" cy="228" r="10" fill="{pal["soft"]}" opacity="0.8"/>
        <!-- Tiny medieval fort tower silhouettes -->
        <rect x="134" y="294" width="44" height="44" fill="{pal["muted"]}" opacity="0.55"/>
        <rect x="130" y="284" width="12" height="12" fill="{pal["muted"]}" opacity="0.55"/>
        <rect x="150" y="284" width="12" height="12" fill="{pal["muted"]}" opacity="0.55"/>
        <rect x="170" y="284" width="12" height="12" fill="{pal["muted"]}" opacity="0.55"/>
        <circle cx="294" cy="316" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="4 4" opacity="0.5"/>
      </g>
      <!-- RIGHT PAGE: Crisp Renaissance map celebrating bold open blank expanse -->
      <g>
        {halo(576, 224, 128, pal["accent"], 0.3, 0.14)}
        <rect x="418" y="86" width="300" height="278" rx="6" fill="{pal["cream"]}"/>
        <!-- Delicate minimal shoreline on left edge only -->
        <path d="M 418 118 Q 458 134 452 172 Q 444 214 476 244 Q 492 288 450 326 L 418 364 Z" fill="{pal["bg_mid"]}" opacity="0.28"/>
        <!-- Large pure luminous open uncharted rectangle center -->
        <rect x="502" y="136" width="166" height="156" rx="10" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="8 7"/>
        <!-- Minimal explorer dotted voyage heading into the blank unknown -->
        <path d="M 456 218 Q 520 198 584 214" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6" stroke-linecap="round"/>
        {star4(584, 214, 18, pal["accent"])}
        {star4(584, 214, 7, pal["shadow"])}
        <!-- Clean small compass rose bottom right -->
        <g transform="translate(672, 326)">
          <circle cx="0" cy="0" r="22" fill="none" stroke="{pal["shadow"]}" stroke-width="1.8" opacity="0.55"/>
          <polygon points="0,-24 5,-5 24,0 5,5 0,24 -5,5 -24,0 -5,-5" fill="{pal["shadow"]}"/>
          <polygon points="0,-24 5,-5 0,0" fill="{pal["accent"]}"/>
        </g>
      </g>
    ''')


# ===========================================================================
# BOOK 151: Breve storia di (quasi) tutto (Bill Bryson)
# ===========================================================================

def _s151_01(pal: dict) -> str:
    """Come fanno a saperlo?: cutaway Earth revealing layered core & curious child peering in."""
    return wrap_svg(f'''
      <!-- Deep cosmic orbit arcs -->
      <circle cx="468" cy="222" r="204" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="4 9" opacity="0.2"/>
      <circle cx="468" cy="222" r="168" fill="{pal["bg_mid"]}" opacity="0.32"/>
      <!-- Monumental cutaway Earth globe -->
      {halo(468, 222, 160, pal["accent"], 0.35, 0.14)}
      <!-- Full outer crust circle -->
      <circle cx="468" cy="222" r="144" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Subtle curved ocean/continent silhouettes on intact right side -->
      <path d="M 488 94 Q 542 126 528 176 Q 568 214 552 272 Q 528 318 486 346 L 468 222 Z" fill="{pal["accent"]}" opacity="0.28"/>
      <!-- Crisp front-left cutaway wedge exposing concentric Earth layers -->
      <path d="M 468 222 L 324 222 A 144 144 0 0 1 468 78 Z" fill="{pal["soft"]}"/>
      <path d="M 468 222 L 352 222 A 116 116 0 0 1 468 106 Z" fill="{pal["muted"]}"/>
      <path d="M 468 222 L 386 222 A 82 82 0 0 1 468 140 Z" fill="{pal["accent"]}"/>
      <path d="M 468 222 L 424 222 A 44 44 0 0 1 468 178 Z" fill="{pal["cream"]}"/>
      <!-- Crisp divider cuts -->
      <line x1="468" y1="222" x2="324" y2="222" stroke="{pal["shadow"]}" stroke-width="3.5"/>
      <line x1="468" y1="222" x2="468" y2="78" stroke="{pal["shadow"]}" stroke-width="3.5"/>
      <!-- Subtle seismic/inquiry wave rings projecting outward toward child -->
      <path d="M 278 242 A 120 120 0 0 1 344 140" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.55"/>
      <!-- Small curious child silhouette bottom-left peering upward -->
      <g transform="translate(154, 294)">
        <circle cx="0" cy="-16" r="24" fill="{pal["cream"]}"/>
        <path d="M -28 18 Q 0 6 28 18 L 26 96 L -26 96 Z" fill="{pal["cream"]}"/>
        <!-- Large inquisitive glowing question mark floating above head -->
        <path d="M -12 -88 A 24 24 0 1 1 20 -66 C 12 -58 6 -52 6 -42" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <circle cx="6" cy="-24" r="5" fill="{pal["accent"]}"/>
      </g>
      <!-- Dotted gaze line straight into the Earth's glowing core -->
      <line x1="184" y1="258" x2="438" y2="206" stroke="{pal["cream"]}" stroke-width="2.2" stroke-dasharray="5 7" opacity="0.55"/>
      <!-- Faint stars -->
      {star4(664, 108, 10, pal["cream"])}
      {star4(690, 296, 8, pal["accent"])}
      {star4(264, 84, 7, pal["cream"])}
    ''')


def _s151_02(pal: dict) -> str:
    """Il piombo di Clair Patterson: hazy contaminated jar vs pristine clean-room dome dating ancient rock."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True, 44, 396)}
      <!-- LEFT: Contaminated lab jar & airborne lead haze -->
      <g>
        <!-- Hazy drifting dots everywhere -->
        {_node_dots([(104, 128), (156, 98), (238, 118), (294, 142), (124, 184), (272, 206), (178, 152), (218, 224), (318, 192)], 4.5, pal["muted"], 0.55)}
        {jar(144, 212, 112, 152, pal["muted"], pal["shadow"], False)}
        <!-- Cloudy sample rock inside -->
        <polygon points="172,334 196,294 228,304 236,338 188,348" fill="{pal["muted"]}" opacity="0.72"/>
        <!-- Crossed contamination line inside -->
        <line x1="168" y1="242" x2="232" y2="286" stroke="{pal["muted"]}" stroke-width="3.5" opacity="0.55" stroke-linecap="round"/>
        <line x1="232" y1="242" x2="168" y2="286" stroke="{pal["muted"]}" stroke-width="3.5" opacity="0.55" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Spotless ultra-clean dome isolating ancient crystal/meteorite -->
      <g>
        {halo(600, 232, 134, pal["accent"], 0.45, 0.16)}
        <!-- Sealed clean-room bell dome -->
        <path d="M 488 346 L 488 228 A 112 112 0 0 1 712 228 L 712 346 Z"
              fill="{pal["bg_mid"]}" fill-opacity="0.7" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="468" y="346" width="264" height="26" rx="6" fill="{pal["cream"]}" opacity="0.9"/>
        <!-- Highlight reflection curve along glass dome -->
        <path d="M 516 218 A 86 86 0 0 1 564 148" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.45"/>
        <!-- Radiant ancient rock/crystal emitting concentric age rings -->
        <circle cx="600" cy="252" r="64" fill="none" stroke="{pal["accent"]}" stroke-width="1.8" stroke-dasharray="5 6" opacity="0.6"/>
        <circle cx="600" cy="252" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="1.4" opacity="0.42"/>
        <polygon points="600,206 632,238 622,282 578,282 568,238" fill="{pal["accent"]}"/>
        <polygon points="600,206 632,238 600,256 568,238" fill="{pal["cream"]}" opacity="0.48"/>
        <!-- Tiny sparkle crest atop dome -->
        {star4(600, 102, 14, pal["accent"])}
        {star4(524, 144, 7, pal["cream"])}
        {star4(680, 140, 8, pal["cream"])}
      </g>
    ''')


def _s151_03(pal: dict) -> str:
    """Pesare la Terra: Cavendish torsion balance hanging inside closed room, observed through doorway slit."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Closed dark lab room wall on left with narrow keyhole/door slit -->
      <rect x="0" y="0" width="206" height="450" fill="{pal["shadow"]}"/>
      <rect x="196" y="182" width="12" height="58" rx="4" fill="{pal["accent"]}"/>
      <!-- Shy scientist eye & brass telescope peering from outside left -->
      <g transform="translate(116, 212)">
        <circle cx="-38" cy="0" r="18" fill="{pal["cream"]}" opacity="0.88"/>
        <polygon points="-24,-10 78,-18 78,18 -24,10" fill="{pal["soft"]}"/>
        <rect x="74" y="-22" width="12" height="44" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Fine optical sightline crossing chamber to torsion mirror -->
      <line x1="208" y1="211" x2="496" y2="211" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="6 6" opacity="0.72"/>
      <!-- Torsion balance apparatus box outline -->
      <rect x="292" y="72" width="428" height="278" rx="12" fill="{pal["bg_mid"]}" fill-opacity="0.4" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.5"/>
      <!-- Vertical suspension filament from ceiling beam -->
      <line x1="506" y1="72" x2="506" y2="212" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="498" y="196" width="16" height="32" rx="3" fill="{pal["accent"]}"/>
      <!-- Horizontal torsion rod with small hanging lead spheres -->
      <line x1="362" y1="212" x2="650" y2="212" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="362" cy="212" r="16" fill="{pal["cream"]}"/>
      <circle cx="650" cy="212" r="16" fill="{pal["cream"]}"/>
      <!-- Massive stationary lead attracting spheres creating subtle gravity pull arcs -->
      {halo(398, 294, 58, pal["accent"], 0.35, 0.14)}
      <circle cx="398" cy="294" r="40" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      {halo(614, 132, 58, pal["accent"], 0.35, 0.14)}
      <circle cx="614" cy="132" r="40" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Subtle curved gravitational attraction arcs -->
      <path d="M 366 234 Q 368 262 378 272" fill="none" stroke="{pal["accent"]}" stroke-width="2.8" stroke-dasharray="4 4"/>
      <path d="M 646 190 Q 644 162 634 152" fill="none" stroke="{pal["accent"]}" stroke-width="2.8" stroke-dasharray="4 4"/>
      <!-- Tiny earth balance hint dot on center pedestal -->
      <circle cx="506" cy="376" r="16" fill="{pal["accent"]}" opacity="0.85"/>
    ''')


def _s151_04(pal: dict) -> str:
    """Mary Anning: layered coastal cliffs hiding gleaming ammonite & plesiosaur skeleton lit by lantern."""
    return wrap_svg(f'''
      <!-- Deep sea lower-left corner -->
      <rect x="0" y="328" width="440" height="122" fill="{pal["shadow"]}" opacity="0.72"/>
      <path d="M 0 328 Q 74 316 148 328 T 296 328 T 440 328" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.58"/>
      <!-- Towering stratified limestone cliff rising diagonally on right -->
      <polygon points="326,450 384,234 456,120 554,74 800,66 800,450" fill="{pal["shadow"]}"/>
      <!-- Geological rock strata stripes curving across cliff face -->
      <path d="M 416 184 Q 608 168 800 182" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.34"/>
      <path d="M 392 252 Q 596 236 800 250" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.34"/>
      <path d="M 362 322 Q 584 304 800 320" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.34"/>
      <path d="M 338 386 Q 574 374 800 388" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.28"/>
      <!-- Warm lantern illumination cone from Mary Anning onto fossil wall -->
      <polygon points="244,296 588,92 688,308" fill="{pal["accent"]}" opacity="0.16"/>
      <!-- Monumental embedded fossilized marine skeleton (curved neck, ribs, spine) -->
      <g transform="translate(566, 224)">
        <path d="M -112 42 Q -68 -24 18 -18 Q 72 -14 114 -72" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <!-- Sleek skull -->
        <polygon points="104,-68 134,-94 142,-78 118,-56" fill="{pal["cream"]}"/>
        <!-- Ribcage arcs -->
        <path d="M -42 -4 Q -32 34 -46 58" fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <path d="M -16 -12 Q -4 34 -20 62" fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <path d="M 10 -14 Q 24 30 6 58" fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <path d="M 36 -10 Q 48 22 32 46" fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <!-- Coiled spiral ammonite nestled beneath -->
        <path d="M -78 102 A 28 28 0 1 1 -50 130 A 18 18 0 1 1 -68 112 A 9 9 0 1 1 -59 121"
              fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Rocky coastal ledge foreground left & Mary Anning silhouette -->
      <path d="M 68 450 L 96 342 L 326 332 L 352 450 Z" fill="{pal["bg_dark"]}"/>
      <g transform="translate(216, 266)">
        <circle cx="0" cy="-18" r="18" fill="{pal["cream"]}"/>
        <path d="M -26 70 L -14 4 L 14 4 L 28 70 Z" fill="{pal["cream"]}"/>
        <!-- Raised lantern glowing bright -->
        <line x1="12" y1="18" x2="36" y2="2" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        {halo(42, 16, 30, pal["accent"], 0.65, 0.25)}
        <rect x="34" y="4" width="16" height="24" rx="4" fill="{pal["accent"]}"/>
        <!-- Small geologist hammer lowered in other hand -->
        <line x1="-18" y1="30" x2="-38" y2="54" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <rect x="-48" y="48" width="16" height="8" rx="2" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s151_05(pal: dict) -> str:
    """Thomas Midgley: split diptych of leaded fuel cloud vs CFCs tearing the protective ozone arc."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True, 44, 396)}
      <!-- LEFT: Leaded fuel nozzle dripping heavy shadow haze -->
      <g transform="translate(206, 224)">
        <!-- Murky exhaust haze cloud -->
        <path d="M -98 102 C -108 58 -54 34 -22 52 C 12 28 78 36 86 78 C 110 88 98 128 62 128 L -78 128 Z"
              fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.88"/>
        <!-- Minimalist fuel pump nozzle -->
        <path d="M -88 -54 L -8 -54 L 34 -12 L 22 2 L -14 -32 L -88 -32 Z" fill="{pal["cream"]}"/>
        <rect x="-92" y="-82" width="38" height="34" rx="6" fill="{pal["muted"]}"/>
        <rect x="-54" y="-32" width="30" height="44" rx="4" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Heavy droplets falling into murky cloud -->
        <path d="M 38 14 C 38 14 26 30 26 38 A 12 12 0 0 0 50 38 C 50 30 38 14 38 14 Z" fill="{pal["accent"]}"/>
        <path d="M 38 66 C 38 66 28 80 28 86 A 10 10 0 0 0 48 86 C 48 80 38 66 38 66 Z" fill="{pal["muted"]}"/>
        <circle cx="-12" cy="84" r="6" fill="{pal["accent"]}" opacity="0.7"/>
        <circle cx="8" cy="100" r="8" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
      <!-- RIGHT: Refrigerator unit emitting rising bubbles breaking curved ozone shield -->
      <g transform="translate(598, 232)">
        <!-- Curving planetary ozone shield arc split open in center -->
        <path d="M -134 -116 A 210 210 0 0 1 -26 -144" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <path d="M 26 -144 A 210 210 0 0 1 134 -116" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <!-- Gap fracture sparks -->
        <line x1="-10" y1="-132" x2="-22" y2="-160" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="10" y1="-132" x2="22" y2="-160" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <!-- Retro boxy refrigerator silhouette -->
        <rect x="-52" y="-12" width="104" height="156" rx="14" fill="{pal["cream"]}"/>
        <line x1="-52" y1="42" x2="52" y2="42" stroke="{pal["shadow"]}" stroke-width="3.5"/>
        <rect x="24" y="10" width="10" height="20" rx="4" fill="{pal["shadow"]}" opacity="0.65"/>
        <rect x="24" y="56" width="10" height="32" rx="4" fill="{pal["shadow"]}" opacity="0.65"/>
        <!-- Rising geometric aerosol/CFC bubble rings escaping straight through gap -->
        <circle cx="-12" cy="-38" r="10" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="16" cy="-64" r="13" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="-6" cy="-96" r="16" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="8" cy="-140" r="11" fill="{pal["accent"]}" opacity="0.72"/>
      </g>
    ''')


def _s151_06(pal: dict) -> str:
    """Gli abitanti invisibili: luminous microscope petri viewport teeming with harmonious geometric microbes."""
    return wrap_svg(f'''
      <!-- Dark atmospheric vignette framing microscope lens -->
      <circle cx="400" cy="225" r="240" fill="{pal["shadow"]}" opacity="0.45"/>
      <!-- Monumental circular lens viewport -->
      {halo(400, 225, 192, pal["accent"], 0.45, 0.14)}
      <circle cx="400" cy="225" r="164" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="400" cy="225" r="146" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="5 8" opacity="0.28"/>
      <!-- Faint concentric crosshair ticks -->
      <line x1="252" y1="225" x2="274" y2="225" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.3"/>
      <line x1="526" y1="225" x2="548" y2="225" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.3"/>
      <line x1="400" y1="77" x2="400" y2="99" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.3"/>
      <line x1="400" y1="351" x2="400" y2="373" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.3"/>
      <!-- Friendly glowing geometric microbes orbiting harmoniously -->
      <!-- Capsule bacterium 1 with tail flagellum -->
      <g transform="translate(334, 178) rotate(-28)">
        <rect x="-34" y="-14" width="68" height="28" rx="14" fill="{pal["cream"]}"/>
        <circle cx="-12" cy="0" r="5" fill="{pal["accent"]}"/>
        <circle cx="10" cy="0" r="4" fill="{pal["shadow"]}" opacity="0.45"/>
        <path d="M 34 0 Q 52 -12 68 2" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Capsule bacterium 2 -->
      <g transform="translate(466, 268) rotate(22)">
        <rect x="-32" y="-13" width="64" height="26" rx="13" fill="{pal["accent"]}"/>
        <circle cx="-8" cy="0" r="5" fill="{pal["cream"]}"/>
        <path d="M -32 0 Q -50 14 -68 -2" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Ring colony (cocci) -->
      <g transform="translate(466, 152)">
        <circle cx="0" cy="0" r="24" fill="none" stroke="{pal["soft"]}" stroke-width="1.5" stroke-dasharray="3 4"/>
        <circle cx="0" cy="-22" r="9" fill="{pal["accent"]}"/>
        <circle cx="20" cy="-7" r="9" fill="{pal["cream"]}"/>
        <circle cx="13" cy="18" r="9" fill="{pal["accent"]}"/>
        <circle cx="-13" cy="18" r="9" fill="{pal["cream"]}"/>
        <circle cx="-20" cy="-7" r="9" fill="{pal["soft"]}"/>
      </g>
      <!-- Spiral spirochete -->
      <path d="M 304 268 Q 318 242 332 268 T 360 268 T 388 268" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Center blooming radiolarian star microbe -->
      <circle cx="402" cy="222" r="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      {star4(402, 222, 16, pal["cream"])}
      <!-- Floating micro-dots filling ecosystem -->
      {_node_dots([(318, 224), (382, 132), (402, 316), (508, 212), (356, 326), (484, 318), (424, 156), (294, 198)], 5, pal["accent"], 0.65)}
      {_node_dots([(352, 128), (518, 246), (446, 328), (288, 240)], 3.5, pal["cream"], 0.72)}
    ''')


def _s151_07(pal: dict) -> str:
    """La catena degli antenati: unbroken luminous diagonal chain linking ancient sea life up to present."""
    # Chain link centers sweeping diagonally bottom-left -> top-right
    links = [
        (114, 326, -24), (192, 294, -22), (272, 266, -20),
        (354, 240, -18), (436, 214, -18), (518, 186, -20),
        (598, 154, -22), (676, 118, -24),
    ]
    chain = []
    for i, (cx, cy, ang) in enumerate(links):
        col = pal["accent"] if i == len(links) - 1 else (pal["cream"] if i % 2 == 0 else pal["soft"])
        chain.append(
            f'<g transform="translate({cx}, {cy}) rotate({ang})">'
            f'<rect x="-46" y="-16" width="92" height="32" rx="16" fill="{pal["bg_dark"]}" fill-opacity="0.45" stroke="{col}" stroke-width="6"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      <!-- Distant atmospheric timeline haze bands -->
      <path d="M 40 376 L 236 226 L 352 346 L 478 196 L 620 330 L 760 220 L 760 416 L 40 416 Z"
            fill="{pal["shadow"]}" opacity="0.52"/>
      <!-- Ancient deep water ripple bottom-left -->
      <path d="M 40 378 Q 108 366 176 378 T 312 378" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
      <!-- Storm hazard icons passed along the way (ice peak, lightning, predator eye) -->
      <polygon points="316,136 336,136 324,162 340,162 312,196 322,168 308,168" fill="{pal["muted"]}" opacity="0.55"/>
      <polygon points="448,308 486,258 524,308" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.45"/>
      <g transform="translate(216, 174)" opacity="0.5">
        <path d="M -24 0 Q 0 -18 24 0 Q 0 18 -24 0 Z" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="0" cy="0" r="5" fill="{pal["muted"]}"/>
      </g>
      <!-- Continuous glowing core line threading every link -->
      <line x1="92" y1="336" x2="682" y2="114" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.45"/>
      <!-- Unbroken interlocking chain links -->
      {"".join(chain)}
      <!-- Radiant final spark / present human figure emerging at summit link -->
      {halo(694, 108, 76, pal["accent"], 0.55, 0.22)}
      {star4(694, 108, 22, pal["cream"])}
      {star4(694, 108, 10, pal["accent"])}
      <!-- Subtle primitive spark swimming near first link -->
      <circle cx="114" cy="326" r="8" fill="{pal["accent"]}"/>
      <circle cx="72" cy="348" r="4" fill="{pal["cream"]}" opacity="0.5"/>
    ''')


# ===========================================================================
# BOOK 161: Come leggere un libro (Mortimer J. Adler, Charles Van Doren)
# ===========================================================================

def _s161_01(pal: dict) -> str:
    """La lettera d'amore: opened cream love letter emerging with wax heart seal & attentive wave rings."""
    return wrap_svg(f'''
      <!-- Warm intimate concentric reading attention waves -->
      <circle cx="400" cy="225" r="196" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="5 9" opacity="0.18"/>
      <circle cx="400" cy="225" r="154" fill="none" stroke="{pal["accent"]}" stroke-width="1.6" opacity="0.28"/>
      {halo(400, 212, 134, pal["accent"], 0.35, 0.14)}
      <!-- Tilted cream envelope & rising letter sheet -->
      <g transform="translate(400, 240) rotate(-6)">
        <!-- Back flap triangle open upward -->
        <polygon points="-148,-46 0,-152 148,-46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
        <!-- Letter sheet emerging generously upward -->
        <rect x="-118" y="-134" width="236" height="170" rx="8" fill="{pal["cream"]}"/>
        <line x1="-84" y1="-98" x2="84" y2="-98" stroke="{pal["shadow"]}" stroke-width="4.5" stroke-linecap="round" opacity="0.5"/>
        <line x1="-84" y1="-70" x2="66" y2="-70" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-84" y1="-42" x2="80" y2="-42" stroke="{pal["shadow"]}" stroke-width="4.5" stroke-linecap="round" opacity="0.45"/>
        <!-- Envelope pocket front -->
        <rect x="-148" y="-46" width="296" height="172" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <polygon points="-148,-46 0,56 148,-46" fill="{pal["shadow"]}" opacity="0.72"/>
        <!-- Wax seal holding the heart -->
        <circle cx="0" cy="48" r="30" fill="{pal["accent"]}"/>
        {_heart(0, 50, 26, pal["cream"])}
      </g>
      <!-- Close-up hovering magnifying glass signifying rereading every word -->
      <g transform="translate(534, 152)">
        <circle cx="0" cy="0" r="38" fill="{pal["bg_mid"]}" fill-opacity="0.35" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="-12" cy="-12" r="8" fill="{pal["cream"]}" opacity="0.35"/>
        <line x1="27" y1="27" x2="58" y2="58" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      </g>
      <!-- Gentle sparkles -->
      {star4(222, 132, 11, pal["accent"])}
      {star4(248, 92, 7, pal["cream"])}
      {star4(606, 268, 9, pal["cream"])}
    ''')


def _s161_02(pal: dict) -> str:
    """Quattro livelli di lettura: ascending 4-tier architectural book staircase crowning in syntopic stars."""
    tiers = [
        (78, 304, 148, 72, pal["muted"]),
        (244, 248, 148, 128, pal["soft"]),
        (410, 192, 148, 184, pal["cream"]),
        (576, 136, 148, 240, pal["accent"]),
    ]
    blocks = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{pal["shadow"]}" stroke="{col}" stroke-width="3"/>'
        f'<rect x="{x + 12}" y="{y + 12}" width="{w - 24}" height="10" rx="4" fill="{col}" opacity="0.88"/>'
        for x, y, w, h, col in tiers
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle upward ascending arc guide behind tiers -->
      <path d="M 152 248 Q 380 120 650 66" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
      {blocks}
      <!-- Tier 1 icon: elementary single flat sheet -->
      <g transform="translate(152, 268)">
        <rect x="-24" y="-18" width="48" height="36" rx="4" fill="{pal["cream"]}" opacity="0.85"/>
        <line x1="-14" y1="-6" x2="14" y2="-6" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="-14" y1="6" x2="8" y2="6" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Tier 2 icon: inspectional magnifying loupe -->
      <g transform="translate(318, 212)">
        <circle cx="-4" cy="-4" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="4.5"/>
        <line x1="9" y1="9" x2="22" y2="22" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Tier 3 icon: analytical gear inside page -->
      <g transform="translate(484, 154)">
        {gear(0, 0, 26, 20, 8, pal["cream"], pal["shadow"], pal["accent"])}
      </g>
      <!-- Tier 4 icon: syntopical convergence of three overlapping books under radiant star -->
      <g transform="translate(650, 92)">
        {halo(0, -10, 62, pal["accent"], 0.5, 0.2)}
        <rect x="-38" y="-10" width="26" height="34" rx="3" fill="{pal["cream"]}" opacity="0.7" transform="rotate(-18 -25 7)"/>
        <rect x="12" y="-10" width="26" height="34" rx="3" fill="{pal["cream"]}" opacity="0.7" transform="rotate(18 25 7)"/>
        <rect x="-14" y="-14" width="28" height="38" rx="3" fill="{pal["cream"]}"/>
        {star4(0, -34, 14, pal["accent"])}
      </g>
      <!-- Ascending subtle node dots inside pillars -->
      <circle cx="152" cy="348" r="5" fill="{pal["muted"]}"/>
      <circle cx="318" cy="306" r="5" fill="{pal["soft"]}"/>
      <circle cx="318" cy="336" r="5" fill="{pal["soft"]}"/>
      <circle cx="484" cy="264" r="5" fill="{pal["cream"]}"/>
      <circle cx="484" cy="296" r="5" fill="{pal["cream"]}"/>
      <circle cx="484" cy="328" r="5" fill="{pal["cream"]}"/>
      <circle cx="650" cy="216" r="6" fill="{pal["accent"]}"/>
      <circle cx="650" cy="248" r="6" fill="{pal["accent"]}"/>
      <circle cx="650" cy="280" r="6" fill="{pal["accent"]}"/>
      <circle cx="650" cy="312" r="6" fill="{pal["accent"]}"/>
    ''')


def _s161_03(pal: dict) -> str:
    """La lettura ispettiva: overhead open book framed by scan brackets & half-hour stopwatch sweep."""
    return wrap_svg(f'''
      <!-- Desk surface grid -->
      <circle cx="400" cy="225" r="208" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="4 9" opacity="0.16"/>
      <!-- Large overhead open hardcover book -->
      {_open_book(400, 240, 444, 246, pal, lines=False)}
      <!-- Left page: clean Table of Contents hierarchy bars highlighted -->
      <rect x="218" y="156" width="118" height="12" rx="4" fill="{pal["accent"]}"/>
      <rect x="218" y="186" width="96" height="8" rx="3" fill="{pal["shadow"]}" opacity="0.55"/>
      <rect x="234" y="206" width="110" height="7" rx="3" fill="{pal["shadow"]}" opacity="0.38"/>
      <rect x="218" y="232" width="104" height="8" rx="3" fill="{pal["shadow"]}" opacity="0.55"/>
      <rect x="234" y="252" width="94" height="7" rx="3" fill="{pal["shadow"]}" opacity="0.38"/>
      <rect x="218" y="278" width="118" height="8" rx="3" fill="{pal["accent"]}" opacity="0.72"/>
      <!-- Right page: quick scan highlighted snippets & ribbon bookmark -->
      <rect x="444" y="160" width="132" height="24" rx="5" fill="{pal["accent"]}" opacity="0.28"/>
      <line x1="456" y1="172" x2="560" y2="172" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
      <rect x="444" y="206" width="120" height="8" rx="3" fill="{pal["shadow"]}" opacity="0.28"/>
      <rect x="444" y="226" width="132" height="24" rx="5" fill="{pal["accent"]}" opacity="0.28"/>
      <line x1="456" y1="238" x2="554" y2="238" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
      <rect x="444" y="274" width="104" height="8" rx="3" fill="{pal["shadow"]}" opacity="0.28"/>
      <!-- Bookmark ribbon peeking down center spine -->
      <polygon points="392,126 408,126 408,390 400,376 392,390" fill="{pal["accent"]}"/>
      <!-- Crisp framing corner scan brackets -->
      <polyline points="148,144 148,96 196,96" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="604,96 652,96 652,144" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="148,334 148,382 196,382" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="604,382 652,382 652,334" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Top floating stopwatch showing crisp 30-min half-sweep -->
      <g transform="translate(400, 72)">
        {halo(0, 0, 46, pal["accent"], 0.45, 0.16)}
        <circle cx="0" cy="0" r="30" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M 0 0 L 0 -22 A 22 22 0 0 1 0 22 Z" fill="{pal["accent"]}" opacity="0.88"/>
        <line x1="0" y1="0" x2="0" y2="-18" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round"/>
        <rect x="-8" y="-38" width="16" height="6" rx="2" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s161_04(pal: dict) -> str:
    """Quattro domande: 2x2 compass lens quadrants orbiting a central closed diamond book."""
    tiles = [(216, 128), (584, 128), (216, 322), (584, 322)]
    connectors = "".join(
        f'<line x1="400" y1="225" x2="{tx}" y2="{ty}" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.55"/>'
        for tx, ty in tiles
    )
    boxes = "".join(
        f'<rect x="{tx - 82}" y="{ty - 62}" width="164" height="124" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
        for tx, ty in tiles
    )
    return wrap_svg(f'''
      <!-- Connecting orbital ring -->
      <circle cx="400" cy="225" r="186" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="4 9" opacity="0.2"/>
      {connectors}
      <!-- Central diamond book hub -->
      {halo(400, 225, 86, pal["accent"], 0.45, 0.18)}
      <polygon points="400,152 472,225 400,298 328,225" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <rect x="378" y="198" width="44" height="54" rx="5" fill="{pal["cream"]}"/>
      <line x1="400" y1="198" x2="400" y2="252" stroke="{pal["accent"]}" stroke-width="2.5"/>
      {boxes}
      <!-- Q1 Top-left: The whole (globe / holistic circle) -->
      <g transform="translate(216, 128)">
        <circle cx="0" cy="0" r="34" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <ellipse cx="0" cy="0" rx="16" ry="34" fill="none" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <line x1="-34" y1="0" x2="34" y2="0" stroke="{pal["accent"]}" stroke-width="2.5"/>
      </g>
      <!-- Q2 Top-right: Detail & structure (connected nodes) -->
      <g transform="translate(584, 128)">
        <line x1="-34" y1="18" x2="0" y2="-22" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="0" y1="-22" x2="34" y2="18" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="-34" y1="18" x2="34" y2="18" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="0" cy="-22" r="10" fill="{pal["accent"]}"/>
        <circle cx="-34" cy="18" r="10" fill="{pal["cream"]}"/>
        <circle cx="34" cy="18" r="10" fill="{pal["cream"]}"/>
      </g>
      <!-- Q3 Bottom-left: Is it true? (balanced scales) -->
      <g transform="translate(216, 322)">
        <line x1="0" y1="-26" x2="0" y2="26" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-38" y1="-16" x2="38" y2="-16" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M -38 -16 L -48 12 L -28 12 Z" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linejoin="round"/>
        <path d="M 38 -16 L 28 12 L 48 12 Z" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linejoin="round"/>
        <line x1="-22" y1="26" x2="22" y2="26" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Q4 Bottom-right: What does it matter to me? (heart-compass to figure) -->
      <g transform="translate(584, 322)">
        <circle cx="0" cy="0" r="32" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 4"/>
        <polygon points="0,-24 9,0 0,24 -9,0" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="5" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s161_05(pal: dict) -> str:
    """Il libro in una frase: sprawling open book distilling through golden funnel into one crisp luminous line."""
    rays = "".join(
        f'<line x1="256" y1="{y}" x2="378" y2="{206 + (y - 126) * 0.18:.1f}" '
        f'stroke="{pal["cream"]}" stroke-width="2" opacity="{0.22 + (idx % 3) * 0.14:.2f}"/>'
        for idx, y in enumerate(range(126, 330, 22))
    )
    return wrap_svg(f'''
      <!-- Background subtle depth band -->
      <circle cx="400" cy="225" r="200" fill="{pal["shadow"]}" opacity="0.28"/>
      <!-- LEFT: Sprawling open book full of dense lines -->
      <g transform="translate(-8, 0)">
        {_open_book(164, 225, 198, 226, pal, lines=True)}
      </g>
      <!-- Cascading fan of detail lines pouring into central distillation funnel -->
      {rays}
      <!-- CENTER: Sleek geometric golden distillation prism/funnel -->
      {halo(422, 225, 86, pal["accent"], 0.42, 0.16)}
      <polygon points="366,138 446,196 446,254 366,312" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
      <polygon points="384,164 434,204 434,246 384,286" fill="{pal["accent"]}" opacity="0.28"/>
      <!-- RIGHT: One crystal-clear luminous single sentence bar -->
      <g transform="translate(596, 225)">
        {halo(0, 0, 96, pal["cream"], 0.28, 0.08)}
        <rect x="-112" y="-32" width="224" height="64" rx="32" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Bold distilled single horizontal stroke -->
        <line x1="-82" y1="0" x2="72" y2="0" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
        <circle cx="88" cy="0" r="8" fill="{pal["cream"]}"/>
      </g>
      <!-- Direct connecting beam from funnel tip to sentence bar -->
      <line x1="446" y1="225" x2="484" y2="225" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      {star4(596, 134, 12, pal["accent"])}
      {star4(686, 168, 8, pal["cream"])}
    ''')


def _s161_06(pal: dict) -> str:
    """Prima capire, poi giudicare: sequential two-stage threshold — illuminate understanding before weighing judgment."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Sequential illuminated arrow bridging Step 1 -> Step 2 -->
      <line x1="344" y1="226" x2="444" y2="226" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      <polygon points="458,226 434,210 434,242" fill="{pal["accent"]}"/>
      <!-- STAGE 1 (LEFT): Understanding — calm figure studying open book under radiant lamp/bulb halo -->
      <g transform="translate(218, 226)">
        {halo(0, -14, 124, pal["accent"], 0.45, 0.16)}
        <circle cx="0" cy="-14" r="98" fill="{pal["bg_mid"]}" fill-opacity="0.6" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Radiant glowing eye/clarity bulb above book -->
        <circle cx="0" cy="-54" r="24" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-54" r="10" fill="{pal["accent"]}"/>
        <line x1="-10" y1="-26" x2="10" y2="-26" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Open book -->
        <path d="M -52 16 Q -26 4 0 18 Q 26 4 52 16 L 52 54 Q 26 42 0 56 Q -26 42 -52 54 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="18" x2="0" y2="56" stroke="{pal["shadow"]}" stroke-width="2.5"/>
        <!-- Confirmed checkmark badge -->
        {checkmark(64, -76, 22, pal["accent"], pal["shadow"])}
      </g>
      <!-- STAGE 2 (RIGHT): Judgment — balanced clean scales ready to weigh agreement or critique -->
      <g transform="translate(582, 226)">
        <circle cx="0" cy="-14" r="98" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="9 7"/>
        <!-- Precision balanced scale -->
        <line x1="0" y1="-64" x2="0" y2="56" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <rect x="-36" y="48" width="72" height="12" rx="5" fill="{pal["cream"]}"/>
        <line x1="-68" y1="-44" x2="68" y2="-44" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Left scale pan: agree checkmark dot -->
        <path d="M -68 -44 L -88 12 L -48 12 Z" fill="none" stroke="{pal["accent"]}" stroke-width="2.8" stroke-linejoin="round"/>
        <path d="M -90 12 A 22 14 0 0 0 -46 12 Z" fill="{pal["accent"]}"/>
        <!-- Right scale pan: disagree dot -->
        <path d="M 68 -44 L 48 12 L 88 12 Z" fill="none" stroke="{pal["cream"]}" stroke-width="2.8" stroke-linejoin="round"/>
        <path d="M 46 12 A 22 14 0 0 0 90 12 Z" fill="{pal["soft"]}"/>
        <circle cx="0" cy="-44" r="9" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s161_07(pal: dict) -> str:
    """Scrivere nei libri: intimate open book alive with margin underlines, brackets, stars & active pencil."""
    return wrap_svg(f'''
      <!-- Warm desk glow -->
      {halo(400, 225, 226, pal["accent"], 0.22, 0.08)}
      <!-- Monumental open book filling frame generously -->
      {_open_book(392, 228, 560, 294, pal, lines=False)}
      <!-- Left page: paragraphs with rich margin dialogue -->
      <line x1="168" y1="138" x2="342" y2="138" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.45"/>
      <line x1="168" y1="164" x2="334" y2="164" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.45"/>
      <!-- Bold accent underline sweeping key idea -->
      <line x1="166" y1="174" x2="336" y2="174" stroke="{pal["accent"]}" stroke-width="5.5" stroke-linecap="round"/>
      <!-- Vertical margin bracket beside important block -->
      <path d="M 152 198 L 144 198 L 144 268 L 152 268" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="168" y1="204" x2="346" y2="204" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.42"/>
      <line x1="168" y1="230" x2="322" y2="230" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.42"/>
      <line x1="168" y1="256" x2="338" y2="256" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.42"/>
      <!-- Margin scribbled star & dot -->
      {star4(134, 152, 11, pal["accent"])}
      <!-- Right page: circled concept, connecting arrow & active annotations -->
      <line x1="436" y1="138" x2="610" y2="138" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.42"/>
      <line x1="436" y1="166" x2="594" y2="166" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.42"/>
      <!-- Circled focal phrase -->
      <ellipse cx="520" cy="196" rx="88" ry="22" fill="none" stroke="{pal["accent"]}" stroke-width="4.5"/>
      <line x1="448" y1="196" x2="592" y2="196" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.62"/>
      <line x1="436" y1="238" x2="584" y2="238" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.42"/>
      <!-- Linking dialogue arc drawn across gutter from left bracket to right circled phrase -->
      <path d="M 348 256 Q 396 296 446 218" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 5" stroke-linecap="round"/>
      <!-- Marginalia exclamation / emphasis bar -->
      <rect x="626" y="138" width="12" height="58" rx="6" fill="{pal["accent"]}" opacity="0.88"/>
      <circle cx="632" cy="212" r="6" fill="{pal["accent"]}"/>
      <!-- Highlighted key takeaway row at bottom right -->
      <rect x="436" y="280" width="154" height="16" rx="6" fill="{pal["accent"]}" opacity="0.34"/>
      <line x1="444" y1="288" x2="578" y2="288" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>
      <!-- Angled wooden pencil actively drawing annotation line -->
      {_pencil(582, 286, -34, 126, pal)}
    ''')


# ---------------------------------------------------------------------------
# Export mapping
# ---------------------------------------------------------------------------

SCENES_BY_BOOK = {
    121: [
        _s121_01, _s121_02, _s121_03, _s121_04, _s121_05, _s121_06, _s121_07,
    ],
    131: [
        _s131_01, _s131_02, _s131_03, _s131_04, _s131_05, _s131_06, _s131_07,
    ],
    141: [
        _s141_01, _s141_02, _s141_03, _s141_04, _s141_05, _s141_06, _s141_07,
    ],
    151: [
        _s151_01, _s151_02, _s151_03, _s151_04, _s151_05, _s151_06, _s151_07,
    ],
    161: [
        _s161_01, _s161_02, _s161_03, _s161_04, _s161_05, _s161_06, _s161_07,
    ],
}
