"""Bespoke editorial 16:9 SVG story scenes for batch 4F (7 books, 52 scenes)."""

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
# Book 123: Spark (John Ratey) — 7 scenes
# ---------------------------------------------------------------------------

def _s123_01(pal: dict) -> str:
    """Naperville morning PE: heart-rate pulse lifting open book to top star."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Curved running track lanes -->
      <path d="M 48 376 Q 210 296 420 330 T 752 292" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.35"/>
      <path d="M 48 394 Q 220 318 430 350 T 752 316" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.25"/>
      <!-- Rising dawn halo behind summit -->
      {halo(576, 152, 118, pal["accent"], 0.38, 0.14)}
      <!-- Running figure on left -->
      <g transform="translate(154, 174)">
        <circle cx="24" cy="18" r="18" fill="{pal["cream"]}"/>
        <path d="M 10 42 L 42 56 L 26 112 L -2 98 Z" fill="{pal["cream"]}"/>
        <line x1="26" y1="54" x2="66" y2="38" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <line x1="12" y1="56" x2="-22" y2="82" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <line x1="22" y1="108" x2="62" y2="152" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
        <line x1="6" y1="106" x2="-30" y2="158" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
      </g>
      <!-- Dynamic heart-rate pulse transforming upward -->
      <polyline points="236,216 278,216 296,176 318,256 340,148 362,226 384,196 438,196"
                fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Open book pedestal on right -->
      <g transform="translate(466, 206)">
        <path d="M 0 18 Q 56 0 110 22 Q 164 0 220 18 L 220 108 Q 164 90 110 112 Q 56 90 0 108 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="110" y1="22" x2="110" y2="112" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.7"/>
        <line x1="26" y1="42" x2="88" y2="38" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="26" y1="62" x2="88" y2="58" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="132" y1="38" x2="194" y2="42" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="132" y1="58" x2="194" y2="62" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Summit star above book -->
      {star4(576, 134, 34, pal["accent"])}
      {star4(514, 108, 12, pal["cream"])}
      {star4(640, 114, 10, pal["cream"])}
    ''')


def _s123_02(pal: dict) -> str:
    """BDNF as brain fertilizer: droplets watering growing neural tree in brain."""
    nodes = [
        (332, 162, 12), (400, 126, 15), (468, 158, 12),
        (296, 224, 10), (366, 206, 13), (434, 208, 13), (506, 222, 10),
        (400, 268, 16),
    ]
    edges = [(7, 4), (7, 5), (4, 0), (4, 1), (5, 1), (5, 2), (4, 3), (5, 6), (0, 1), (1, 2)]
    links = "".join(
        f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" '
        f'stroke="{pal["accent"]}" stroke-width="3.2" opacity="0.82"/>'
        for a, b in edges
    )
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pal["accent"] if i in (1, 7) else pal["cream"]}"/>'
        f'<circle cx="{x}" cy="{y}" r="{r * 0.42:.1f}" fill="{pal["bg_dark"]}"/>'
        for i, (x, y, r) in enumerate(nodes)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 214, 148, pal["accent"], 0.34, 0.12)}
      <!-- Stylized brain silhouette container -->
      <path d="M 224 238 C 204 176 248 112 318 106 C 344 74 422 68 468 100 C 542 104 590 164 574 232 C 562 284 510 314 452 310 C 426 332 374 334 344 312 C 282 322 238 286 224 238 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.2"/>
      <!-- Inner hippocampus glow chamber -->
      <path d="M 326 276 Q 400 228 474 276 Q 400 302 326 276 Z" fill="{pal["accent_soft"]}" opacity="0.45"/>
      <!-- Neural growth network -->
      {links}
      {dots}
      <!-- Fertilizing BDNF droplets descending into brain -->
      <path d="M 318 52 C 306 72 318 82 318 82 C 318 82 330 72 318 52 Z" fill="{pal["accent"]}"/>
      <path d="M 400 38 C 386 62 400 74 400 74 C 400 74 414 62 400 38 Z" fill="{pal["cream"]}"/>
      <path d="M 484 54 C 472 74 484 84 484 84 C 484 84 496 74 484 54 Z" fill="{pal["accent"]}"/>
      <!-- Subtle sprouting leaves at crown -->
      <ellipse cx="378" cy="106" rx="18" ry="8" transform="rotate(-32 378 106)" fill="{pal["accent"]}"/>
      <ellipse cx="422" cy="106" rx="18" ry="8" transform="rotate(32 422 106)" fill="{pal["accent"]}"/>
    ''')


def _s123_03(pal: dict) -> str:
    """Duke depression study: 3 matched columns, moving path avoids relapse."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 466, False, 52, 368)}
      <!-- LEFT: Three equal rising bars (medicine, exercise, both) -->
      <!-- Bar 1: Capsule -->
      <rect x="108" y="188" width="76" height="180" rx="8" fill="{pal["muted"]}" opacity="0.55"/>
      <g transform="translate(146, 134) rotate(-32)">
        <rect x="-26" y="-12" width="52" height="24" rx="12" fill="{pal["cream"]}"/>
        <rect x="0" y="-12" width="26" height="24" rx="12" fill="{pal["muted"]}"/>
      </g>
      <!-- Bar 2: Running shoe / stride arc -->
      <rect x="224" y="188" width="76" height="180" rx="8" fill="{pal["accent"]}"/>
      {halo(262, 136, 42, pal["accent"], 0.45, 0.16)}
      <path d="M 234 148 Q 262 114 292 146" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="292" cy="146" r="6" fill="{pal["accent"]}"/>
      <!-- Bar 3: Combined -->
      <rect x="340" y="188" width="76" height="180" rx="8" fill="{pal["soft"]}" opacity="0.8"/>
      <circle cx="378" cy="136" r="20" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="368" y1="136" x2="388" y2="136" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="378" y1="126" x2="378" y2="146" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Equal horizontal baseline comparison line -->
      <line x1="88" y1="188" x2="438" y2="188" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.6"/>
      <!-- RIGHT: Follow-up curves — steady motion stays elevated -->
      <path d="M 488 188 Q 558 214 624 274 T 736 298" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="7 6" opacity="0.65"/>
      <path d="M 488 188 Q 560 182 630 156 T 736 134" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      {halo(736, 134, 34, pal["accent"], 0.55, 0.22)}
      <circle cx="736" cy="134" r="10" fill="{pal["cream"]}"/>
      <circle cx="736" cy="298" r="7" fill="{pal["muted"]}"/>
    ''')


def _s123_04(pal: dict) -> str:
    """Anxiety relief: jagged alarm spikes vs trained smooth rhythmic wave."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Uncontrolled anxious spikes in tight box -->
      <rect x="80" y="106" width="248" height="196" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <polyline points="98,214 118,214 134,132 152,276 168,144 186,262 204,126 222,278 242,162 260,248 282,190 310,214"
                fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Tight inward pressure chevrons -->
      <polyline points="62,188 78,204 62,220" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.6"/>
      <polyline points="346,188 330,204 346,220" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.6"/>
      <!-- RIGHT: Trained steady calm heart-lung rhythm -->
      {halo(600, 204, 128, pal["accent"], 0.4, 0.14)}
      <circle cx="600" cy="204" r="96" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
      <path d="M 456 204 C 492 146 528 146 564 204 C 600 262 636 262 672 204 C 698 164 720 164 744 204"
            fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="600" cy="204" r="14" fill="{pal["cream"]}"/>
      <circle cx="600" cy="204" r="6" fill="{pal["accent"]}"/>
    ''')


def _s123_05(pal: dict) -> str:
    """Focus after a run: scattered dots converging into sharp target beam."""
    scatter = [(126, 128), (168, 286), (112, 232), (204, 146), (222, 302), (176, 198)]
    scattered_dots = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{pal["muted"]}" opacity="0.72"/>' for x, y in scatter)
    rays = "".join(
        f'<line x1="{x}" y1="{y}" x2="386" y2="218" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="5 6" opacity="0.55"/>'
        for x, y in scatter
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {rays}
      {scattered_dots}
      <!-- Magnifying lens / focus prism at center -->
      <circle cx="394" cy="218" r="62" fill="{pal["bg_mid"]}" fill-opacity="0.72" stroke="{pal["cream"]}" stroke-width="6"/>
      <line x1="438" y1="262" x2="486" y2="314" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
      <!-- Focused golden laser beam emerging right -->
      <polygon points="452,202 652,158 652,278 452,234" fill="{pal["accent"]}" opacity="0.18"/>
      <line x1="454" y1="218" x2="648" y2="218" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Concentric bullseye target -->
      <g transform="translate(656, 218)">
        <circle cx="0" cy="0" r="78" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.75"/>
        <circle cx="0" cy="0" r="50" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
        <circle cx="0" cy="0" r="22" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="7" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s123_06(pal: dict) -> str:
    """Aging brain: regular walking trail feeding expanding concentric canopy."""
    steps = [(134, 344), (176, 326), (222, 314), (272, 304), (324, 294), (382, 286)]
    footprints = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="12" ry="6" transform="rotate(-12 {x} {y})" fill="{pal["accent"]}" opacity="{0.38 + i * 0.1:.2f}"/>'
        for i, (x, y) in enumerate(steps)
    )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Rolling horizon path -->
      <path d="M 48 368 Q 250 282 470 296 T 752 320" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.28"/>
      {footprints}
      <!-- Blooming brain-tree expanding with concentric rings -->
      <g transform="translate(556, 214)">
        {halo(0, -18, 152, pal["accent"], 0.36, 0.12)}
        <circle cx="0" cy="-18" r="118" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="6 8" opacity="0.34"/>
        <!-- Trunk -->
        <rect x="-18" y="34" width="36" height="122" rx="10" fill="{pal["cream"]}" opacity="0.88"/>
        <!-- Layered expanding canopy lobes -->
        <circle cx="-48" cy="-8" r="46" fill="{pal["accent_soft"]}"/>
        <circle cx="48" cy="-8" r="46" fill="{pal["accent_soft"]}"/>
        <circle cx="0" cy="-42" r="56" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-42" r="32" fill="{pal["cream"]}" opacity="0.9"/>
        <circle cx="0" cy="-42" r="14" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s123_07(pal: dict) -> str:
    """Movement + skill: interlocking figure-eight orbits around star core."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      {halo(400, 214, 134, pal["accent"], 0.36, 0.12)}
      <!-- Two interlocking skill-and-cardio orbits (figure eight) -->
      <ellipse cx="290" cy="214" rx="154" ry="86" transform="rotate(-14 290 214)"
               fill="none" stroke="{pal["cream"]}" stroke-width="6" opacity="0.85"/>
      <ellipse cx="510" cy="214" rx="154" ry="86" transform="rotate(14 510 214)"
               fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <!-- Satellite beads representing climbing, dance, tennis, martial rhythm -->
      <circle cx="146" cy="214" r="16" fill="{pal["cream"]}"/>
      <circle cx="242" cy="134" r="12" fill="{pal["accent"]}"/>
      <circle cx="566" cy="134" r="12" fill="{pal["cream"]}"/>
      <circle cx="654" cy="214" r="16" fill="{pal["accent"]}"/>
      <circle cx="272" cy="298" r="10" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="528" cy="298" r="10" fill="{pal["accent"]}" opacity="0.72"/>
      <!-- Radiant dual-work core -->
      <circle cx="400" cy="214" r="46" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      {star4(400, 214, 28, pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# Book 133: Saggi (Michel de Montaigne) — 7 scenes
# ---------------------------------------------------------------------------

def _s133_01(pal: dict) -> str:
    """Montaigne's tower library with warm glowing study window and ceiling beams."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Distant rolling Bordeaux hills -->
      <path d="M 40 376 Q 190 288 360 332 T 760 318 L 760 376 Z" fill="{pal["shadow"]}" opacity="0.62"/>
      <!-- Quiet crescent moon above tower -->
      <circle cx="196" cy="108" r="30" fill="{pal["cream"]}" opacity="0.86"/>
      <circle cx="210" cy="100" r="26" fill="{pal["bg_dark"]}"/>
      <!-- Tall circular castle tower -->
      <rect x="336" y="128" width="128" height="248" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Conical roof -->
      <polygon points="312,130 400,48 488,130" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Glowing top library window cutaway -->
      {halo(400, 198, 92, pal["accent"], 0.45, 0.18)}
      <path d="M 358 242 L 358 178 A 42 42 0 0 1 442 178 L 442 242 Z" fill="{pal["accent"]}"/>
      <!-- Engraved ceiling beam lines inside arched window -->
      <line x1="366" y1="168" x2="434" y2="168" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="360" y1="186" x2="440" y2="186" stroke="{pal["shadow"]}" stroke-width="3"/>
      <!-- Small desk & quill silhouette -->
      <rect x="374" y="218" width="52" height="24" rx="2" fill="{pal["shadow"]}"/>
      <line x1="416" y1="218" x2="430" y2="196" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Lower narrow stone slits -->
      <rect x="394" y="286" width="12" height="32" rx="6" fill="{pal["bg_dark"]}"/>
      <rect x="394" y="336" width="12" height="40" rx="6" fill="{pal["bg_dark"]}"/>
    ''')


def _s133_02(pal: dict) -> str:
    """Balanced skepticism medallion: hanging scales in equilibrium of doubt."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      {halo(400, 212, 166, pal["accent"], 0.36, 0.12)}
      <!-- Engraved medallion frame -->
      <circle cx="400" cy="212" r="142" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="212" r="126" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.72"/>
      <!-- Scale stand -->
      <line x1="400" y1="112" x2="400" y2="306" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <rect x="352" y="296" width="96" height="14" rx="6" fill="{pal["cream"]}"/>
      <!-- Balanced beam -->
      <line x1="296" y1="146" x2="504" y2="146" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="400" cy="146" r="12" fill="{pal["accent"]}"/>
      <!-- Left pan -->
      <line x1="296" y1="146" x2="264" y2="232" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="296" y1="146" x2="328" y2="232" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <path d="M 254 232 Q 296 266 338 232 Z" fill="{pal["cream"]}"/>
      <!-- Right pan -->
      <line x1="504" y1="146" x2="472" y2="232" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="504" y1="146" x2="536" y2="232" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <path d="M 462 232 Q 504 266 546 232 Z" fill="{pal["accent"]}"/>
      {star4(400, 96, 14, pal["accent"])}
    ''')


def _s133_03(pal: dict) -> str:
    """Fall from horse: serene weightless figure floating among peaceful rings."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Soft peaceful concentric rings around falling calm figure -->
      {halo(512, 186, 134, pal["accent"], 0.36, 0.14)}
      <circle cx="512" cy="186" r="88" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="5 7" opacity="0.45"/>
      <!-- Minimalist horse silhouette rearing left -->
      <g transform="translate(154, 152)" opacity="0.82">
        <path d="M 48 168 L 56 112 L 26 98 L 34 78 L 88 76 L 136 42 L 166 12 L 182 32 L 162 56 L 154 114 L 186 154 L 172 168 L 132 132 L 92 134 L 74 168 Z"
              fill="{pal["cream"]}"/>
        <line x1="52" y1="168" x2="42" y2="218" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
        <line x1="168" y1="166" x2="188" y2="214" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
      </g>
      <!-- Motion arc from saddle to peaceful float -->
      <path d="M 284 180 Q 388 86 490 156" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.65"/>
      <!-- Serene floating figure -->
      <g transform="translate(512, 186) rotate(-24)">
        <circle cx="-46" cy="-14" r="18" fill="{pal["cream"]}"/>
        <rect x="-24" y="-22" width="68" height="24" rx="12" fill="{pal["accent"]}"/>
        <line x1="40" y1="-10" x2="88" y2="4" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <line x1="-10" y1="-16" x2="12" y2="-44" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
      </g>
      <!-- Gentle drifting cloud bars -->
      <rect x="438" y="294" width="142" height="14" rx="7" fill="{pal["soft"]}" opacity="0.45"/>
      <rect x="478" y="320" width="96" height="12" rx="6" fill="{pal["soft"]}" opacity="0.32"/>
    ''')


def _s133_04(pal: dict) -> str:
    """Friendship with La Boétie: two glowing circles overlapping in quiet unity."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      {halo(400, 212, 174, pal["accent"], 0.28, 0.08)}
      <!-- Two overlapping translucent friendship orbs -->
      <circle cx="328" cy="212" r="118" fill="{pal["cream"]}" fill-opacity="0.22" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="472" cy="212" r="118" fill="{pal["accent"]}" fill-opacity="0.26" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Shared luminous almond intersection core -->
      <path d="M 400 119 A 118 118 0 0 1 400 305 A 118 118 0 0 1 400 119 Z" fill="{pal["accent"]}" opacity="0.82"/>
      <!-- Two serene facing profile silhouettes -->
      {figure(292, 176, pal["cream"], 0.72, 0.92)}
      {figure(508, 176, pal["cream"], 0.72, 0.92)}
      {star4(400, 212, 22, pal["cream"])}
      {star4(400, 74, 12, pal["accent"])}
    ''')


def _s133_05(pal: dict) -> str:
    """Playing with my cat: mirrored mutual curiosity across warm ribbon loop."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, False, 64, 366)}
      <!-- LEFT: Seated human figure tilting forward curiously -->
      {figure(214, 152, pal["cream"], 0.92)}
      <!-- Gentle ribbon arc bridging both -->
      <path d="M 272 224 Q 400 154 528 248" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="400" cy="196" r="12" fill="{pal["accent"]}"/>
      <!-- RIGHT: Perched playful cat silhouette gazing back -->
      {halo(578, 232, 92, pal["accent"], 0.34, 0.12)}
      <g transform="translate(534, 198)">
        <!-- Body -->
        <ellipse cx="48" cy="108" rx="42" ry="58" fill="{pal["cream"]}"/>
        <!-- Head & pointed ears -->
        <circle cx="48" cy="36" r="32" fill="{pal["cream"]}"/>
        <polygon points="20,22 24,-10 42,10" fill="{pal["cream"]}"/>
        <polygon points="76,22 72,-10 54,10" fill="{pal["cream"]}"/>
        <!-- Curious glowing eyes -->
        <circle cx="36" cy="34" r="5" fill="{pal["shadow"]}"/>
        <circle cx="60" cy="34" r="5" fill="{pal["shadow"]}"/>
        <!-- Curled tail -->
        <path d="M 88 138 Q 134 128 124 86" fill="none" stroke="{pal["accent"]}" stroke-width="12" stroke-linecap="round"/>
      </g>
    ''')


def _s133_06(pal: dict) -> str:
    """Of Cannibals: stark gilded palace vs empty bowl viewed from calm outside."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: towering opulent gilded palace columns -->
      <rect x="92" y="106" width="186" height="266" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="74,106 185,54 296,106" fill="{pal["accent"]}"/>
      <rect x="116" y="134" width="24" height="238" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="173" y="134" width="24" height="238" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="230" y="134" width="24" height="238" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Right on steps: stark empty begging bowl -->
      <rect x="308" y="336" width="134" height="36" fill="{pal["muted"]}" opacity="0.45"/>
      <path d="M 338 336 A 38 32 0 0 0 412 336 Z" fill="{pal["accent"]}"/>
      <line x1="332" y1="336" x2="418" y2="336" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Far right: calm observant silhouette standing back in reflection -->
      {halo(612, 186, 86, pal["accent"], 0.32, 0.1)}
      {figure(612, 152, pal["cream"], 0.94)}
      <!-- Sightline dashes bridging observer to contrast -->
      <line x1="566" y1="154" x2="310" y2="154" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.6"/>
      <line x1="566" y1="168" x2="404" y2="306" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.6"/>
    ''')


def _s133_07(pal: dict) -> str:
    """On the highest throne: tall ornate chair sharing exact seat level with stool."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Shared level seat height line -->
      <line x1="92" y1="268" x2="708" y2="268" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 7"/>
      <!-- LEFT: Towering grand ornate throne -->
      <g transform="translate(154, 72)">
        <rect x="24" y="0" width="128" height="196" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="44" y="24" width="88" height="148" rx="10" fill="{pal["accent_soft"]}" opacity="0.35"/>
        <!-- Seat cushion at y=196 (global 268) -->
        <rect x="8" y="196" width="160" height="24" rx="8" fill="{pal["accent"]}"/>
        <rect x="22" y="220" width="18" height="84" fill="{pal["cream"]}"/>
        <rect x="136" y="220" width="18" height="84" fill="{pal["cream"]}"/>
        <!-- Floating minimalist crown -->
        <polygon points="50,-14 58,-44 76,-28 88,-48 100,-28 118,-44 126,-14" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: Humble simple wooden stool at EXACT same seat height -->
      <g transform="translate(502, 268)">
        <rect x="0" y="0" width="124" height="22" rx="8" fill="{pal["cream"]}"/>
        <line x1="20" y1="22" x2="10" y2="108" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="104" y1="22" x2="114" y2="108" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="18" y1="74" x2="106" y2="74" stroke="{pal["muted"]}" stroke-width="6"/>
      </g>
      <!-- Playful warm smile arc underneath the shared line -->
      <path d="M 358 312 Q 400 342 442 312" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
    ''')


# ---------------------------------------------------------------------------
# Book 143: Le 10 mappe che spiegano il mondo (Tim Marshall) — 7 scenes
# ---------------------------------------------------------------------------

def _s143_01(pal: dict) -> str:
    """Russian plain: flat invasion corridor pushing toward Moscow backed by Urals."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Expansive flat northern plain horizon -->
      <rect x="44" y="242" width="596" height="134" fill="{pal["shadow"]}" opacity="0.58"/>
      <line x1="44" y1="242" x2="640" y2="242" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.65"/>
      <!-- Ural mountain ridge wall on far right -->
      <polygon points="602,376 648,144 686,238 718,128 764,376" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Sweeping directional invasion arrows moving east -->
      <path d="M 74 282 L 386 282" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <polygon points="416,282 378,262 378,302" fill="{pal["accent"]}"/>
      <path d="M 74 328 L 324 328" stroke="{pal["soft"]}" stroke-width="6" stroke-dasharray="10 8" stroke-linecap="round"/>
      <!-- Fortified Moscow hub ring -->
      {halo(482, 242, 74, pal["accent"], 0.45, 0.16)}
      <circle cx="482" cy="242" r="28" fill="{pal["cream"]}"/>
      <circle cx="482" cy="242" r="12" fill="{pal["accent"]}"/>
      <!-- Defensive expanding shield arcs -->
      <path d="M 432 184 A 78 78 0 0 0 432 300" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.65"/>
      <path d="M 404 164 A 112 112 0 0 0 404 320" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.4"/>
    ''')


def _s143_02(pal: dict) -> str:
    """Warm water port: frozen jagged northern harbor vs open Crimean channel."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True, 44, 406)}
      <!-- LEFT: Frozen northern locked bay with jagged icebergs -->
      <path d="M 44 196 L 142 196 L 174 238 L 116 318 L 44 318 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <polygon points="164,194 196,128 228,194" fill="{pal["cream"]}" opacity="0.72"/>
      <polygon points="212,248 258,158 304,248" fill="{pal["soft"]}"/>
      <polygon points="274,306 316,226 356,306" fill="{pal["cream"]}" opacity="0.58"/>
      <!-- Ice lock bars across channel -->
      <line x1="158" y1="336" x2="366" y2="336" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="12 8"/>
      <!-- RIGHT: Warm open Crimean bay with ship gliding out -->
      {halo(608, 256, 128, pal["accent"], 0.36, 0.14)}
      <path d="M 446 112 Q 554 102 640 168 L 574 196 L 446 196 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 464 268 Q 574 240 688 268 T 764 268" fill="none" stroke="{pal["accent"]}" stroke-width="4" opacity="0.8"/>
      <path d="M 464 312 Q 574 284 688 312 T 764 312" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <!-- Minimalist ship silhouette sailing freely south -->
      <g transform="translate(568, 214)">
        <polygon points="0,34 114,34 94,58 18,58" fill="{pal["cream"]}"/>
        <rect x="42" y="8" width="24" height="26" fill="{pal["accent"]}"/>
        <line x1="60" y1="8" x2="60" y2="-16" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- Open arrow exiting toward Mediterranean -->
      <line x1="628" y1="354" x2="722" y2="354" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="742,354 714,338 714,370" fill="{pal["accent"]}"/>
    ''')


def _s143_03(pal: dict) -> str:
    """China and Tibet: high plateau fortress feeding great Asian rivers eastward."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Elevated Tibetan plateau -->
      <polygon points="94,376 154,164 398,164 468,266 756,266 756,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Himalayan snow-capped jagged barrier wall on west/south -->
      <polygon points="84,376 138,108 192,188 232,96 286,192" fill="{pal["cream"]}" opacity="0.88"/>
      <polygon points="210,136 232,96 254,136" fill="{pal["accent"]}"/>
      <!-- Two sinuous mighty rivers born on plateau flowing east -->
      {halo(324, 178, 44, pal["accent"], 0.45, 0.2)}
      <path d="M 324 178 C 424 188 456 276 544 292 C 624 306 672 282 746 314"
            fill="none" stroke="{pal["accent"]}" stroke-width="11" stroke-linecap="round"/>
      <path d="M 358 194 C 428 228 452 324 548 342 C 632 356 678 334 746 356"
            fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round" opacity="0.85"/>
    ''')


def _s143_04(pal: dict) -> str:
    """America's lucky geography: shielded by two oceans, rich branching rivers."""
    return wrap_svg(f'''
      <!-- Protective ocean wave bands flanking left & right -->
      <path d="M 68 86 Q 92 146 68 206 T 68 326 T 68 394" fill="none" stroke="{pal["accent"]}" stroke-width="5" opacity="0.55"/>
      <path d="M 102 86 Q 126 146 102 206 T 102 326 T 102 394" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.35"/>
      <path d="M 732 86 Q 708 146 732 206 T 732 326 T 732 394" fill="none" stroke="{pal["accent"]}" stroke-width="5" opacity="0.55"/>
      <path d="M 698 86 Q 674 146 698 206 T 698 326 T 698 394" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.35"/>
      <!-- Broad central landmass shield -->
      <path d="M 156 122 L 644 122 L 614 278 L 496 322 L 400 374 L 304 322 L 186 278 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Branching Mississippi-like navigable river network -->
      {halo(400, 266, 94, pal["accent"], 0.3, 0.1)}
      <path d="M 400 138 L 400 344" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 276 176 Q 344 218 400 228" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 524 184 Q 456 226 400 238" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 304 268 Q 354 278 400 296" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Neat floating cargo barges -->
      <rect x="386" y="182" width="28" height="12" rx="4" fill="{pal["cream"]}"/>
      <rect x="386" y="256" width="28" height="12" rx="4" fill="{pal["cream"]}"/>
      <rect x="386" y="314" width="28" height="12" rx="4" fill="{pal["cream"]}"/>
    ''')


def _s143_05(pal: dict) -> str:
    """Africa's rivers: stepped plateau dropping via cascades that block boats."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- Elevated interior stepped plateau -->
      <polygon points="48,136 332,136 332,218 486,218 486,302 642,302 642,386 48,386"
               fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- River flowing smoothly then dropping sharply over waterfalls -->
      <path d="M 68 128 L 332 128 L 332 210 L 486 210 L 486 294 L 642 294 L 642 362 L 754 362"
            fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linejoin="round"/>
      <!-- Dramatic foaming cascade vertical streaks -->
      <line x1="344" y1="142" x2="344" y2="206" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <line x1="498" y1="224" x2="498" y2="288" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <line x1="654" y1="308" x2="654" y2="358" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <!-- Stranded boat silhouettes blocked by drops -->
      <g transform="translate(174, 96)">
        <polygon points="0,20 74,20 60,34 14,34" fill="{pal["cream"]}"/>
        <rect x="28" y="4" width="16" height="16" fill="{pal["accent"]}"/>
      </g>
      <circle cx="332" cy="128" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="322" y1="118" x2="342" y2="138" stroke="{pal["cream"]}" stroke-width="3"/>
    ''')


def _s143_06(pal: dict) -> str:
    """Sykes-Picot straight lines: ruler slicing ruthlessly across organic clusters."""
    clusters = [
        (246, 176, 46), (344, 214, 54), (476, 168, 42),
        (298, 294, 48), (446, 286, 56), (558, 254, 44),
    ]
    blobs = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pal["accent_soft"]}" opacity="0.46" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 5"/>'
        for x, y, r in clusters
    )
    return wrap_svg(f'''
      <!-- Overhead map sheet -->
      <rect x="116" y="64" width="568" height="322" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Organic cultural / ethnic circles underneath -->
      {blobs}
      <!-- Harsh straight colonial partition lines cutting right through -->
      <line x1="146" y1="154" x2="656" y2="288" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 6"/>
      <line x1="398" y1="78" x2="346" y2="372" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="10 6"/>
      <!-- Rigid straightedge ruler lying across map -->
      <g transform="translate(402, 224) rotate(15)">
        <rect x="-224" y="-22" width="448" height="44" rx="4" fill="{pal["cream"]}" opacity="0.92"/>
        {"".join(f'<line x1="{x}" y1="-22" x2="{x}" y2="-8" stroke="{pal["shadow"]}" stroke-width="2.5"/>' for x in range(-200, 210, 24))}
      </g>
    ''')


def _s143_07(pal: dict) -> str:
    """The Arctic: polar top-down ice ring opening sea routes & 5 beacon pins."""
    angles = [22, 92, 168, 242, 314]
    pins = []
    for ang in angles:
        rad = math.radians(ang)
        px = 400 + 148 * math.cos(rad)
        py = 224 + 148 * math.sin(rad)
        pins.append(
            f'<line x1="400" y1="224" x2="{px:.1f}" y2="{py:.1f}" stroke="{pal["muted"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.45"/>'
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="14" fill="{pal["accent"]}"/>'
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="{pal["cream"]}"/>'
        )
    return wrap_svg(f'''
      <!-- Polar globe grid -->
      <circle cx="400" cy="224" r="176" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.88"/>
      <circle cx="400" cy="224" r="126" fill="none" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.45"/>
      <circle cx="400" cy="224" r="76" fill="none" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.45"/>
      <!-- Opening luminous shipping route arc -->
      <path d="M 272 172 A 142 142 0 0 1 534 188" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Receding inner polar ice cap -->
      {halo(400, 224, 64, pal["cream"], 0.45, 0.16)}
      <polygon points="368,214 394,182 432,198 440,238 408,262 366,244" fill="{pal["cream"]}" opacity="0.85"/>
      <circle cx="400" cy="224" r="12" fill="{pal["accent"]}"/>
      <!-- Five surrounding nation beacon pins -->
      {"".join(pins)}
    ''')


# ---------------------------------------------------------------------------
# Book 153: Il gene egoista (Richard Dawkins) — 7 scenes
# ---------------------------------------------------------------------------

def _s153_01(pal: dict) -> str:
    """Survival machines: geometric exoskeleton housing glowing DNA helix core."""
    helix_pts = []
    for i in range(9):
        y = 144 + i * 20
        dx = math.sin(i * 0.9) * 24
        helix_pts.append(
            f'<line x1="{400 - dx:.1f}" y1="{y}" x2="{400 + dx:.1f}" y2="{y}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.72"/>'
            f'<circle cx="{400 - dx:.1f}" cy="{y}" r="5" fill="{pal["accent"]}"/>'
            f'<circle cx="{400 + dx:.1f}" cy="{y}" r="5" fill="{pal["cream"]}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Outer robotic survival machine silhouette -->
      <g transform="translate(226, 92)">
        <path d="M 48 164 L 84 64 L 174 36 L 264 64 L 300 164 L 264 252 L 84 252 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
        <!-- Articulated legs -->
        <rect x="86" y="252" width="24" height="32" rx="6" fill="{pal["muted"]}"/>
        <rect x="238" y="252" width="24" height="32" rx="6" fill="{pal["muted"]}"/>
        <!-- Glowing core glass chamber -->
        <rect x="116" y="42" width="116" height="196" rx="58" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      </g>
      {halo(400, 224, 96, pal["accent"], 0.38, 0.16)}
      {"".join(helix_pts)}
    ''')


def _s153_02(pal: dict) -> str:
    """Haldane's equation: balance scale holding 2 brothers (1/2) vs 8 cousins (1/8)."""
    eight_dots = "".join(
        f'<circle cx="{492 + (i % 4) * 38}" cy="{208 - (i // 4) * 38}" r="13" fill="{pal["accent"]}"/>'
        for i in range(8)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Central fulcrum triangle -->
      <polygon points="400,268 352,376 448,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Perfectly level horizontal balance beam -->
      <line x1="158" y1="268" x2="642" y2="268" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="400" cy="268" r="14" fill="{pal["accent"]}"/>
      <!-- Left tray: 2 large brother circles (half filled each) -->
      <rect x="158" y="254" width="144" height="14" rx="4" fill="{pal["cream"]}"/>
      <circle cx="198" cy="196" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 198 162 A 34 34 0 0 1 198 230 Z" fill="{pal["accent"]}"/>
      <circle cx="262" cy="196" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 262 162 A 34 34 0 0 1 262 230 Z" fill="{pal["accent"]}"/>
      <!-- Right tray: 8 small cousin circles -->
      <rect x="470" y="254" width="164" height="14" rx="4" fill="{pal["cream"]}"/>
      {eight_dots}
      {halo(400, 126, 48, pal["accent"], 0.4, 0.14)}
      {star4(400, 126, 18, pal["cream"])}
    ''')


def _s153_03(pal: dict) -> str:
    """Worker bees: hexagonal honeycomb cells radiating support to queen core."""
    def hex_pts(cx: float, cy: float, r: float) -> str:
        return " ".join(
            f"{cx + r * math.cos(math.radians(a)):.1f},{cy + r * math.sin(math.radians(a)):.1f}"
            for a in range(30, 390, 60)
        )

    centers = [
        (400, 224, True),
        (316, 224, False), (484, 224, False),
        (358, 152, False), (442, 152, False),
        (358, 296, False), (442, 296, False),
    ]
    cells = "".join(
        f'<polygon points="{hex_pts(cx, cy, 42)}" fill="{pal["accent"] if q else pal["shadow"]}" '
        f'stroke="{pal["cream"]}" stroke-width="3.5"/>'
        for cx, cy, q in centers
    )
    return wrap_svg(f'''
      {halo(400, 224, 158, pal["accent"], 0.34, 0.1)}
      {cells}
      <!-- Queen crown inside center cell -->
      <polygon points="378,236 382,212 392,224 400,206 408,224 418,212 422,236" fill="{pal["cream"]}"/>
      <!-- Stylized orbiting worker bees converging -->
      <g transform="translate(204, 156)">
        <ellipse cx="0" cy="0" rx="22" ry="12" fill="{pal["cream"]}"/>
        <line x1="-6" y1="-11" x2="-6" y2="11" stroke="{pal["shadow"]}" stroke-width="4"/>
        <line x1="6" y1="-11" x2="6" y2="11" stroke="{pal["shadow"]}" stroke-width="4"/>
        <line x1="26" y1="0" x2="72" y2="32" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      </g>
      <g transform="translate(596, 156) scale(-1, 1)">
        <ellipse cx="0" cy="0" rx="22" ry="12" fill="{pal["cream"]}"/>
        <line x1="-6" y1="-11" x2="-6" y2="11" stroke="{pal["shadow"]}" stroke-width="4"/>
        <line x1="6" y1="-11" x2="6" y2="11" stroke="{pal["shadow"]}" stroke-width="4"/>
        <line x1="26" y1="0" x2="72" y2="32" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      </g>
      <g transform="translate(232, 316)">
        <ellipse cx="0" cy="0" rx="20" ry="11" fill="{pal["cream"]}"/>
        <line x1="24" y1="-12" x2="64" y2="-36" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      </g>
    ''')


def _s153_04(pal: dict) -> str:
    """Axelrod tournament: reciprocal Tit-for-Tat harmony rising above defeated noise."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Bottom row: defeated jagged conflicting strategies -->
      <polyline points="116,336 164,316 212,344 260,318 308,342" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.5"/>
      <polyline points="492,342 540,318 588,344 636,316 684,336" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.5"/>
      <!-- Rising podium center -->
      <rect x="268" y="254" width="264" height="122" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- Two cooperative nodes exchanging symmetric mirror arcs -->
      {halo(400, 174, 128, pal["accent"], 0.38, 0.14)}
      <circle cx="294" cy="174" r="36" fill="{pal["cream"]}"/>
      <circle cx="506" cy="174" r="36" fill="{pal["accent"]}"/>
      <!-- Reciprocal mirror loop -->
      <path d="M 332 148 Q 400 102 468 148" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 468 200 Q 400 246 332 200" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      {star4(400, 174, 18, pal["cream"])}
    ''')


def _s153_05(pal: dict) -> str:
    """Memes: glowing cultural symbols leaping cleanly across three mind silhouettes."""
    heads = [184, 400, 616]
    silhouettes = "".join(
        f'<circle cx="{x}" cy="242" r="54" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
        f'<rect x="{x - 36}" y="294" width="72" height="82" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
        for x in heads
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {silhouettes}
      <!-- Hopping meme arc 1 -> 2 -> 3 -->
      <path d="M 184 176 Q 292 78 400 176" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <path d="M 400 176 Q 508 78 616 176" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <!-- Glowing idea orbs replicating inside each mind -->
      {halo(184, 242, 34, pal["accent"], 0.45, 0.2)}
      {star4(184, 242, 18, pal["accent"])}
      {halo(400, 242, 34, pal["accent"], 0.45, 0.2)}
      {star4(400, 242, 18, pal["cream"])}
      {halo(616, 242, 34, pal["accent"], 0.45, 0.2)}
      {star4(616, 242, 18, pal["accent"])}
      <!-- Leaping symbols floating mid-arc -->
      <circle cx="292" cy="126" r="14" fill="{pal["cream"]}"/>
      <circle cx="508" cy="126" r="14" fill="{pal["accent"]}"/>
    ''')


def _s153_06(pal: dict) -> str:
    """Hawks and doves: oscillating equilibrium wave between sharp hawk & calm dove."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Damped equilibrium wave curve -->
      <path d="M 96 296 Q 178 136 264 256 T 400 222 T 536 226 T 704 224"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Horizontal equilibrium dashed line -->
      <line x1="88" y1="224" x2="712" y2="224" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 7" opacity="0.45"/>
      <!-- Sharp angular hawk silhouette (left) -->
      <g transform="translate(174, 118)">
        <polygon points="0,42 54,0 38,38 92,28 42,64 24,104 16,62" fill="{pal["cream"]}"/>
      </g>
      <!-- Soft rounded dove silhouette (right) -->
      <g transform="translate(534, 118)">
        <path d="M 8 56 Q 36 18 78 30 Q 108 16 122 38 Q 88 54 78 78 Q 42 84 8 56 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Equilibrium center badge -->
      {halo(400, 224, 48, pal["accent"], 0.45, 0.2)}
      <circle cx="400" cy="224" r="18" fill="{pal["cream"]}"/>
      <circle cx="400" cy="224" r="8" fill="{pal["accent"]}"/>
    ''')


def _s153_07(pal: dict) -> str:
    """The cuckoo: giant chick demanding food in nest as small eggs roll out."""
    return wrap_svg(f'''
      <!-- Tree branch -->
      <path d="M 64 316 Q 380 286 736 332" fill="none" stroke="{pal["muted"]}" stroke-width="18" stroke-linecap="round"/>
      <!-- Falling tiny original eggs pushed out -->
      <ellipse cx="222" cy="348" rx="14" ry="18" transform="rotate(-28 222 348)" fill="{pal["cream"]}" opacity="0.65"/>
      <ellipse cx="258" cy="390" rx="14" ry="18" transform="rotate(18 258 390)" fill="{pal["cream"]}" opacity="0.45"/>
      <!-- Woven nest bowl -->
      <path d="M 276 266 Q 400 356 524 266 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Giant cuckoo chick silhouette inside nest -->
      <circle cx="404" cy="236" r="56" fill="{pal["muted"]}"/>
      <circle cx="416" cy="176" r="42" fill="{pal["muted"]}"/>
      <!-- Giant open glowing beak -->
      {halo(456, 166, 48, pal["accent"], 0.5, 0.22)}
      <polygon points="434,158 506,128 486,174 506,204 434,186" fill="{pal["accent"]}"/>
      <!-- Small foster parent hovering offering tiny berry -->
      <g transform="translate(566, 128)">
        <path d="M 48 34 Q 18 8 -6 28 Q 22 52 54 44 Z" fill="{pal["cream"]}"/>
        <circle cx="-12" cy="34" r="6" fill="{pal["accent"]}"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 164: L'eroe dai mille volti (Joseph Campbell) — 7 scenes
# ---------------------------------------------------------------------------

def _s164_01(pal: dict) -> str:
    """The hero's journey: circular monomyth crossing between light & shadow worlds."""
    return wrap_svg(f'''
      <!-- Lower unknown world horizon tint -->
      <rect x="0" y="226" width="800" height="224" fill="{pal["shadow"]}" opacity="0.54"/>
      <line x1="68" y1="226" x2="732" y2="226" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.48"/>
      <!-- Grand circular monomyth track -->
      <circle cx="400" cy="226" r="144" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.32"/>
      <path d="M 256 226 A 144 144 0 0 1 544 226" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
      <path d="M 544 226 A 144 144 0 0 1 256 226" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <!-- Key journey milestone orbs -->
      <circle cx="400" cy="82" r="16" fill="{pal["cream"]}"/>
      <circle cx="544" cy="226" r="14" fill="{pal["accent"]}"/>
      <circle cx="400" cy="370" r="22" fill="{pal["accent"]}"/>
      {halo(400, 370, 42, pal["accent"], 0.45, 0.2)}
      <circle cx="256" cy="226" r="14" fill="{pal["cream"]}"/>
      <!-- Returning gift star at crown -->
      {star4(400, 82, 26, pal["accent"])}
      <!-- Tiny heroic traveler silhouette inside ring -->
      {figure(400, 174, pal["cream"], 0.78)}
    ''')


def _s164_02(pal: dict) -> str:
    """The call to adventure: glowing scroll arriving at hesitant cottage doorway."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Distant beckoning mountain path -->
      <polygon points="446,368 576,164 646,246 706,154 764,368" fill="{pal["shadow"]}" opacity="0.65"/>
      <path d="M 332 368 Q 486 306 608 264" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.62"/>
      <!-- Warm cottage door frame on left -->
      <rect x="116" y="136" width="174" height="232" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="138" y="156" width="76" height="212" fill="{pal["muted"]}" opacity="0.45"/>
      <!-- Hesitant hero pausing at doorway -->
      {figure(242, 186, pal["cream"], 0.88)}
      <!-- Luminous floating call scroll / message -->
      {halo(422, 168, 72, pal["accent"], 0.48, 0.2)}
      <rect x="386" y="142" width="72" height="52" rx="8" fill="{pal["cream"]}" transform="rotate(-10 422 168)"/>
      <circle cx="422" cy="168" r="10" fill="{pal["accent"]}"/>
      {star4(514, 114, 14, pal["accent"])}
    ''')


def _s164_03(pal: dict) -> str:
    """The mentor: wise cloaked elder offering glowing lantern staff to apprentice."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Protective gnarled background canopy arch -->
      <path d="M 136 368 Q 168 122 396 86 Q 596 98 632 368" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.28"/>
      <!-- Mentor cloaked silhouette on left -->
      <g transform="translate(268, 126)">
        <polygon points="0,242 22,52 68,52 94,242" fill="{pal["cream"]}" opacity="0.92"/>
        <circle cx="46" cy="24" r="24" fill="{pal["cream"]}"/>
        <!-- Tall staff extending right holding radiant lantern -->
        <line x1="88" y1="242" x2="128" y2="28" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
      <!-- Radiant gifted lantern orb -->
      {halo(398, 148, 78, pal["accent"], 0.5, 0.22)}
      <circle cx="398" cy="148" r="20" fill="{pal["accent"]}"/>
      <circle cx="398" cy="148" r="8" fill="{pal["cream"]}"/>
      <!-- Smaller apprentice receiving light on right -->
      {figure(532, 188, pal["soft"], 0.88)}
    ''')


def _s164_04(pal: dict) -> str:
    """Crossing the threshold: stone archway into swirling sea & whale belly ember."""
    return wrap_svg(f'''
      <!-- Deep unknown sea below horizon -->
      <rect x="0" y="232" width="800" height="218" fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Monumental stone threshold archway -->
      <rect x="242" y="74" width="38" height="292" fill="{pal["cream"]}" opacity="0.86"/>
      <rect x="520" y="74" width="38" height="292" fill="{pal["cream"]}" opacity="0.86"/>
      <path d="M 224 88 A 176 112 0 0 1 576 88" fill="none" stroke="{pal["cream"]}" stroke-width="26"/>
      <!-- Protective whale curve enclosing tiny bright ember beneath waves -->
      <path d="M 294 316 Q 400 224 506 316 Q 400 398 294 316 Z" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <polygon points="502,316 544,288 544,344" fill="{pal["accent"]}"/>
      {halo(400, 316, 48, pal["accent"], 0.5, 0.22)}
      <circle cx="400" cy="316" r="14" fill="{pal["cream"]}"/>
      <!-- Rolling sea waves -->
      <path d="M 48 232 Q 140 214 232 232 T 416 232 T 600 232 T 752 232" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
    ''')


def _s164_05(pal: dict) -> str:
    """The trials: ascending jagged ridge through trial gates to face shadowed peak."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Steep jagged trial peaks -->
      <polygon points="64,376 196,264 318,318 456,174 584,228 672,96 764,376"
               fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Three glowing trial checkpoints -->
      <circle cx="196" cy="264" r="12" fill="{pal["soft"]}"/>
      <circle cx="456" cy="174" r="14" fill="{pal["accent_soft"]}"/>
      {halo(672, 96, 68, pal["accent"], 0.48, 0.2)}
      <circle cx="672" cy="96" r="22" fill="{pal["accent"]}"/>
      <!-- Climbing golden path linking trials -->
      <polyline points="108,354 196,264 318,318 456,174 584,228 648,128"
                fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <!-- Brave tiny hero silhouette with bright shield -->
      {figure(418, 178, pal["cream"], 0.72)}
      <circle cx="442" cy="212" r="12" fill="{pal["accent"]}"/>
    ''')


def _s164_06(pal: dict) -> str:
    """Return with the elixir: hero raising radiant flame over sleeping village."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Radiant elixir light spilling over quiet village -->
      {halo(256, 134, 174, pal["accent"], 0.42, 0.14)}
      <!-- Returning hero silhouette on left hilltop -->
      {figure(256, 198, pal["cream"], 0.94)}
      <!-- Raised luminous flame / gift orb -->
      <path d="M 256 154 C 232 126 242 94 256 76 C 270 94 280 126 256 154 Z" fill="{pal["accent"]}"/>
      <circle cx="256" cy="128" r="9" fill="{pal["cream"]}"/>
      <!-- Quiet sleeping village roofs on right valley -->
      <rect x="444" y="294" width="68" height="74" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="434,294 478,256 522,294" fill="{pal["muted"]}"/>
      <rect x="526" y="308" width="58" height="60" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="518,308 555,274 592,308" fill="{pal["muted"]}"/>
      <rect x="598" y="286" width="76" height="82" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="588,286 636,244 684,286" fill="{pal["muted"]}"/>
      <!-- Lit windows reflecting the gift -->
      <rect x="468" y="318" width="18" height="18" rx="2" fill="{pal["accent"]}" opacity="0.72"/>
      <rect x="626" y="314" width="18" height="18" rx="2" fill="{pal["accent"]}" opacity="0.72"/>
    ''')


def _s164_07(pal: dict) -> str:
    """Star Wars: twin suns over desert dome farm with starship arc ascending."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Twin glowing desert suns -->
      {halo(524, 178, 86, pal["accent"], 0.42, 0.18)}
      <circle cx="524" cy="178" r="46" fill="{pal["accent"]}"/>
      <circle cx="432" cy="242" r="28" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Rolling dunes & dome farm huts -->
      <path d="M 40 344 Q 240 296 420 332 T 760 318 L 760 344 Z" fill="{pal["shadow"]}"/>
      <path d="M 142 344 A 46 42 0 0 1 234 344 Z" fill="{pal["cream"]}" opacity="0.86"/>
      <path d="M 248 344 A 30 28 0 0 1 308 344 Z" fill="{pal["muted"]}"/>
      <!-- Small sweeping starship launch arc climbing into starfield -->
      <path d="M 218 278 Q 368 128 624 88" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.65"/>
      <g transform="translate(626, 86) rotate(-14)">
        <polygon points="28,0 -18,-12 -10,0 -18,12" fill="{pal["cream"]}"/>
      </g>
      {star4(186, 108, 12, pal["cream"])}
      {star4(324, 82, 10, pal["accent"])}
      {star4(668, 178, 10, pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# Book 173: Steve Jobs (Walter Isaacson) — 7 scenes
# ---------------------------------------------------------------------------

def _s173_01(pal: dict) -> str:
    """Back of the fence: immaculate front panel paired with exquisite hidden circuit."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Polished wooden fence / cabinet front -->
      <g transform="translate(106, 118)">
        {"".join(f'<rect x="{i * 42}" y="0" width="32" height="222" rx="4" fill="{pal["cream"]}" opacity="0.88"/>' for i in range(5))}
        <rect x="-8" y="42" width="216" height="14" rx="4" fill="{pal["muted"]}"/>
        <rect x="-8" y="166" width="216" height="14" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Hidden back side — pristine symmetrical glowing circuit board -->
      <g transform="translate(474, 118)">
        {halo(112, 112, 116, pal["accent"], 0.38, 0.14)}
        <rect x="0" y="0" width="224" height="224" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Perfectly aligned geometric circuit traces -->
        <rect x="34" y="34" width="64" height="64" rx="8" fill="{pal["accent"]}"/>
        <rect x="126" y="34" width="64" height="64" rx="8" fill="{pal["cream"]}" opacity="0.9"/>
        <rect x="34" y="126" width="64" height="64" rx="8" fill="{pal["cream"]}" opacity="0.9"/>
        <rect x="126" y="126" width="64" height="64" rx="8" fill="{pal["accent"]}"/>
        <line x1="98" y1="66" x2="126" y2="66" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="98" y1="158" x2="126" y2="158" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="66" y1="98" x2="66" y2="126" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="158" y1="98" x2="158" y2="126" stroke="{pal["cream"]}" stroke-width="5"/>
      </g>
    ''')


def _s173_02(pal: dict) -> str:
    """Calligraphy class: fountain nib flourish morphing into crisp pixel/screen arc."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Sweeping thick-to-thin calligraphic ribbon stroke -->
      <path d="M 118 286 C 188 124 316 118 396 224 C 464 312 562 296 636 176"
            fill="none" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
      <!-- Subtle bezier control tangent guides -->
      <line x1="188" y1="124" x2="316" y2="118" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.5"/>
      <circle cx="188" cy="124" r="6" fill="{pal["cream"]}"/>
      <circle cx="316" cy="118" r="6" fill="{pal["cream"]}"/>
      <!-- Minimalist angled calligraphy pen nib on left -->
      <g transform="translate(116, 286) rotate(-52)">
        <polygon points="0,0 26,-16 84,-14 84,14 26,16" fill="{pal["cream"]}"/>
        <line x1="0" y1="0" x2="48" y2="0" stroke="{pal["shadow"]}" stroke-width="3"/>
        <circle cx="52" cy="0" r="6" fill="{pal["shadow"]}"/>
      </g>
      <!-- Right crisp framed screen displaying harmonious proportional bars -->
      {halo(640, 176, 76, pal["accent"], 0.38, 0.14)}
      <rect x="582" y="122" width="116" height="108" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="604" y="146" width="72" height="10" rx="5" fill="{pal["accent"]}"/>
      <rect x="604" y="170" width="52" height="8" rx="4" fill="{pal["cream"]}"/>
      <rect x="604" y="192" width="64" height="8" rx="4" fill="{pal["muted"]}"/>
    ''')


def _s173_03(pal: dict) -> str:
    """Reality distortion field: warping magnetic ellipses pulling rigid lines inward."""
    return wrap_svg(f'''
      {halo(400, 224, 168, pal["accent"], 0.36, 0.12)}
      <!-- Warped concentric gravitational rings -->
      <ellipse cx="400" cy="224" rx="188" ry="118" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <ellipse cx="400" cy="224" rx="142" ry="86" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.72"/>
      <ellipse cx="400" cy="224" rx="94" ry="54" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.82"/>
      <!-- Horizontal grid lines bending dramatically toward center -->
      <path d="M 52 132 Q 400 202 748 132" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.58"/>
      <path d="M 52 316 Q 400 246 748 316" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.58"/>
      <!-- Small pulled blocks rushing closer -->
      <rect x="148" y="206" width="32" height="32" rx="6" fill="{pal["cream"]}" transform="rotate(-14 164 222)"/>
      <rect x="620" y="206" width="32" height="32" rx="6" fill="{pal["accent"]}" transform="rotate(14 636 222)"/>
      <!-- Intense magnetic central silhouette core -->
      {figure(400, 178, pal["cream"], 0.88)}
    ''')


def _s173_04(pal: dict) -> str:
    """Fired from Apple: dark receding door launching bright cube & creative lamp arc."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: dark closed corporate door receding behind -->
      <rect x="108" y="138" width="128" height="238" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" opacity="0.72"/>
      <circle cx="212" cy="262" r="7" fill="{pal["muted"]}"/>
      <!-- Launching arc of freedom toward bright new chapters -->
      <path d="M 244 264 Q 396 86 586 154" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      <!-- NeXT-style sharp black/accent glowing cube -->
      {halo(448, 176, 62, pal["accent"], 0.42, 0.16)}
      <rect x="406" y="134" width="84" height="84" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" transform="rotate(-12 448 176)"/>
      <rect x="424" y="152" width="48" height="48" rx="6" fill="{pal["accent"]}" opacity="0.88" transform="rotate(-12 448 176)"/>
      <!-- Pixar-inspired playful glowing desk lamp silhouette on right -->
      <g transform="translate(572, 236)">
        <rect x="12" y="122" width="76" height="18" rx="6" fill="{pal["cream"]}"/>
        <line x1="50" y1="122" x2="26" y2="54" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="26" y1="54" x2="66" y2="12" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <polygon points="56,-6 106,6 76,42" fill="{pal["accent"]}"/>
        <circle cx="92" cy="28" r="9" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s173_05(pal: dict) -> str:
    """Four products 2x2 grid replacing cluttered pile of dozens of tiny boxes."""
    clutter = [
        (86, 336), (118, 322), (148, 344), (176, 330),
        (606, 342), (636, 322), (668, 336), (696, 348),
    ]
    noise_boxes = "".join(
        f'<rect x="{x}" y="{y}" width="26" height="22" rx="3" fill="{pal["muted"]}" opacity="0.34"/>'
        for x, y in clutter
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {noise_boxes}
      <!-- Crisp luminous 2x2 whiteboard matrix -->
      {halo(400, 208, 164, pal["accent"], 0.34, 0.1)}
      <rect x="228" y="68" width="344" height="278" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="400" y1="88" x2="400" y2="326" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="248" y1="208" x2="552" y2="208" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Top-left: Desktop cube -->
      <rect x="282" y="106" width="66" height="66" rx="10" fill="{pal["cream"]}"/>
      <rect x="294" y="118" width="42" height="32" rx="4" fill="{pal["shadow"]}"/>
      <!-- Top-right: Pro Tower -->
      <rect x="462" y="96" width="48" height="86" rx="8" fill="{pal["accent"]}"/>
      <!-- Bottom-left: Consumer Laptop -->
      <rect x="276" y="244" width="76" height="48" rx="6" fill="{pal["accent"]}"/>
      <rect x="266" y="294" width="96" height="10" rx="4" fill="{pal["cream"]}"/>
      <!-- Bottom-right: Pro Portable -->
      <rect x="448" y="244" width="76" height="48" rx="6" fill="{pal["cream"]}"/>
      <rect x="438" y="294" width="96" height="10" rx="4" fill="{pal["accent"]}"/>
    ''')


def _s173_06(pal: dict) -> str:
    """iPhone glass screen: sharp scratch tool deflecting off gleaming pristine sheen."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      {halo(400, 218, 152, pal["accent"], 0.36, 0.14)}
      <!-- Sleek minimalist smartphone frame -->
      <g transform="translate(316, 62)">
        <rect x="0" y="0" width="168" height="316" rx="28" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <!-- Inner pristine glass pane -->
        <rect x="14" y="34" width="140" height="236" rx="8" fill="{pal["bg_mid"]}"/>
        <!-- Diagonal glass light sheen -->
        <polygon points="14,132 154,34 154,78 14,176" fill="{pal["cream"]}" opacity="0.18"/>
        <polygon points="14,196 154,98 154,116 14,214" fill="{pal["cream"]}" opacity="0.12"/>
        <!-- Minimal home button circle -->
        <circle cx="84" cy="292" r="12" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
      <!-- Sharp metallic key / stylus bouncing off harmlessly with sparks -->
      <g transform="translate(492, 178) rotate(-32)">
        <rect x="0" y="-8" width="98" height="16" rx="4" fill="{pal["muted"]}"/>
        <circle cx="116" cy="0" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="10"/>
      </g>
      <!-- Deflection spark stars -->
      {star4(472, 186, 22, pal["accent"])}
      {star4(498, 148, 12, pal["cream"])}
      {star4(456, 224, 10, pal["cream"])}
    ''')


def _s173_07(pal: dict) -> str:
    """The wrong choice: hourglass slipping away beside dimmed uncrossed bridge arc."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Quiet poetic hourglass silhouette centered left -->
      <g transform="translate(264, 92)">
        <rect x="0" y="0" width="136" height="16" rx="5" fill="{pal["cream"]}"/>
        <rect x="0" y="268" width="136" height="16" rx="5" fill="{pal["cream"]}"/>
        <path d="M 18 16 L 118 16 L 68 142 L 18 16 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <path d="M 18 268 L 118 268 L 68 142 L 18 268 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Falling warm grains -->
        <polygon points="44,44 92,44 68,128" fill="{pal["accent"]}" opacity="0.48"/>
        <line x1="68" y1="142" x2="68" y2="254" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="4 6"/>
        <polygon points="34,264 102,264 68,218" fill="{pal["accent"]}"/>
      </g>
      <!-- Right: clean uncrossed dimmed medical bridge arc -->
      <path d="M 488 264 A 96 96 0 0 1 680 264" fill="none" stroke="{pal["muted"]}" stroke-width="10" stroke-dasharray="10 8" opacity="0.58"/>
      <line x1="584" y1="168" x2="584" y2="226" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.48"/>
      <line x1="556" y1="196" x2="612" y2="196" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.48"/>
    ''')


# ---------------------------------------------------------------------------
# Book 9: On Writing Well (William Zinsser) — 10 scenes
# ---------------------------------------------------------------------------

def _s09_01(pal: dict) -> str:
    """Cut clutter: bold square brackets clamping around fading superfluous bars."""
    return wrap_svg(f'''
      <!-- Clean manuscript page -->
      <rect x="136" y="64" width="528" height="322" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Clear crisp kept lines -->
      <rect x="184" y="114" width="248" height="16" rx="5" fill="{pal["cream"]}"/>
      <rect x="184" y="294" width="388" height="16" rx="5" fill="{pal["cream"]}"/>
      <!-- Cluttered section dimmed inside glowing square brackets -->
      {halo(400, 212, 148, pal["accent"], 0.34, 0.12)}
      <rect x="234" y="176" width="332" height="14" rx="5" fill="{pal["muted"]}" opacity="0.38"/>
      <rect x="234" y="206" width="296" height="14" rx="5" fill="{pal["muted"]}" opacity="0.38"/>
      <rect x="234" y="236" width="318" height="14" rx="5" fill="{pal["muted"]}" opacity="0.38"/>
      <!-- Bold square brackets [ ... ] -->
      <polyline points="222,158 188,158 188,266 222,266" fill="none" stroke="{pal["accent"]}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="578,158 612,158 612,266 578,266" fill="none" stroke="{pal["accent"]}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
    ''')


def _s09_02(pal: dict) -> str:
    """Clear writing is clear thinking: tangled fog passing through prism into arrow."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: Tangled foggy thought knot -->
      <g opacity="0.72">
        <path d="M 114 218 C 94 142 186 116 206 186 C 232 134 294 176 244 234 C 288 268 186 308 158 256 C 122 296 98 254 114 218 Z"
              fill="none" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <circle cx="174" cy="212" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.35"/>
      </g>
      <!-- CENTER: Clarifying glass prism triangle -->
      {halo(394, 212, 92, pal["accent"], 0.42, 0.14)}
      <polygon points="394,116 476,288 312,288" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- RIGHT: One crisp luminous straight arrow -->
      <line x1="484" y1="212" x2="664" y2="212" stroke="{pal["accent"]}" stroke-width="12" stroke-linecap="round"/>
      <polygon points="706,212 652,182 652,242" fill="{pal["accent"]}"/>
    ''')


def _s09_03(pal: dict) -> str:
    """Active verbs: heavy drooping passive block vs agile launched arrow."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Bulky heavy passive stone slab -->
      <g opacity="0.72">
        <rect x="92" y="218" width="216" height="106" rx="10" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="128" y1="258" x2="272" y2="258" stroke="{pal["shadow"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="128" y1="286" x2="232" y2="286" stroke="{pal["shadow"]}" stroke-width="8" stroke-linecap="round"/>
        <!-- Downward dragging arrows -->
        <line x1="146" y1="334" x2="146" y2="358" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="254" y1="334" x2="254" y2="358" stroke="{pal["muted"]}" stroke-width="5"/>
      </g>
      <!-- RIGHT: Living vibrant subject sphere launching bold forward arrow -->
      {halo(586, 212, 114, pal["accent"], 0.42, 0.16)}
      <circle cx="496" cy="212" r="36" fill="{pal["cream"]}"/>
      <line x1="538" y1="212" x2="684" y2="212" stroke="{pal["accent"]}" stroke-width="12" stroke-linecap="round"/>
      <polygon points="722,212 674,182 674,242" fill="{pal["accent"]}"/>
    ''')


def _s09_04(pal: dict) -> str:
    """Rewriting is writing: rough raw block sculpted cleanly into gleaming gem."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: rough jagged raw stone block -->
      <polygon points="108,324 98,218 148,164 242,172 268,248 252,324" fill="{pal["muted"]}" opacity="0.62" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Center: transformation chisel & curled shavings -->
      <line x1="312" y1="242" x2="436" y2="242" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="8 7"/>
      <polygon points="452,242 424,226 424,258" fill="{pal["accent"]}"/>
      <!-- Right: crisp faceted diamond gem glowing on pedestal -->
      {halo(588, 224, 112, pal["accent"], 0.45, 0.16)}
      <polygon points="588,124 662,198 588,312 514,198" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="588,124 624,198 588,312 552,198" fill="{pal["cream"]}" opacity="0.45"/>
      {star4(588, 92, 16, pal["cream"])}
    ''')


def _s09_05(pal: dict) -> str:
    """Write like speaking to one person: cold wall vs warm conversation arc."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Cold impersonal brick wall -->
      <g opacity="0.68">
        <rect x="88" y="138" width="224" height="238" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<line x1="88" y1="{y}" x2="312" y2="{y}" stroke="{pal["muted"]}" stroke-width="3"/>' for y in range(186, 360, 48))}
        <rect x="136" y="88" width="128" height="36" rx="6" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Two warm leaning figures connected by curved speech arcs -->
      {halo(600, 198, 126, pal["accent"], 0.34, 0.12)}
      {figure(508, 166, pal["cream"], 0.86)}
      {figure(692, 166, pal["accent"], 0.86)}
      <path d="M 548 158 Q 600 122 652 158" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 652 186 Q 600 222 548 186" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s09_06(pal: dict) -> str:
    """Strong lead & crisp ending: hook dives past warm-up lines, sharp diamond stop."""
    return wrap_svg(f'''
      <!-- Manuscript frame -->
      <rect x="164" y="64" width="472" height="322" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Faded unnecessary throat-clearing lines skipped -->
      <line x1="214" y1="104" x2="544" y2="104" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="8 8" opacity="0.34"/>
      <line x1="214" y1="132" x2="494" y2="132" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="8 8" opacity="0.34"/>
      <!-- Strong glowing hook grabbing directly at the live opening -->
      <path d="M 104 42 L 104 166 Q 104 198 140 198 Q 166 198 166 174" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="166" cy="174" r="9" fill="{pal["accent"]}"/>
      <!-- Vibrant live opening & body bars -->
      <rect x="214" y="172" width="368" height="16" rx="5" fill="{pal["accent"]}"/>
      <rect x="214" y="212" width="344" height="12" rx="5" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="214" y="244" width="368" height="12" rx="5" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="214" y="276" width="298" height="12" rx="5" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Crisp diamond stop mark closing the piece decisively -->
      {halo(548, 326, 38, pal["accent"], 0.45, 0.2)}
      <polygon points="548,302 572,326 548,350 524,326" fill="{pal["accent"]}"/>
      <line x1="214" y1="326" x2="508" y2="326" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
    ''')


def _s09_07(pal: dict) -> str:
    """Be yourself: removing stiff uniform mask to reveal authentic radiant voice."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Row of stiff identical masked silhouettes -->
      <g opacity="0.52">
        {figure(126, 176, pal["muted"], 0.72)}
        {figure(208, 176, pal["muted"], 0.72)}
        {figure(290, 176, pal["muted"], 0.72)}
      </g>
      <!-- RIGHT: Authentic voice figure surrounded by unique glowing halo rings -->
      {halo(600, 206, 128, pal["accent"], 0.42, 0.14)}
      <circle cx="600" cy="206" r="88" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
      {figure(600, 154, pal["cream"], 0.94)}
      <!-- Discarded stiff mask resting low at feet -->
      <rect x="466" y="332" width="46" height="30" rx="10" fill="{pal["muted"]}" opacity="0.62" transform="rotate(-14 489 347)"/>
    ''')


def _s09_08(pal: dict) -> str:
    """Unity of tone, person & tense: chaotic zig-zag replaced by harmonious thread."""
    return wrap_svg(f'''
      <!-- TOP: Fragmented chaotic jumps -->
      <g opacity="0.62">
        <rect x="116" y="88" width="128" height="44" rx="8" fill="{pal["muted"]}"/>
        <rect x="336" y="138" width="128" height="44" rx="8" fill="{pal["soft"]}"/>
        <rect x="556" y="74" width="128" height="44" rx="8" fill="{pal["muted"]}"/>
        <polyline points="244,110 336,160 464,160 556,96" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="7 6"/>
      </g>
      <!-- Dividing baseline -->
      <line x1="74" y1="226" x2="726" y2="226" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 8" opacity="0.28"/>
      <!-- BOTTOM: Continuous luminous straight line threading 3 aligned rings -->
      {halo(400, 314, 148, pal["accent"], 0.28, 0.08)}
      <line x1="94" y1="314" x2="706" y2="314" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="196" cy="314" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="400" cy="314" r="34" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <circle cx="604" cy="314" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="196" cy="314" r="10" fill="{pal["cream"]}"/>
      <circle cx="400" cy="314" r="10" fill="{pal["accent"]}"/>
      <circle cx="604" cy="314" r="10" fill="{pal["cream"]}"/>
    ''')


def _s09_09(pal: dict) -> str:
    """Beware inflated adjectives: puffy bloated balloon vs pure sharp diamond core."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Over-inflated puffy bloated balloon hiding tiny dot -->
      <g opacity="0.7">
        <circle cx="204" cy="204" r="104" fill="{pal["muted"]}" fill-opacity="0.34" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="8 6"/>
        <circle cx="204" cy="204" r="72" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="204" cy="204" r="12" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Stripped precise diamond standing sharp and radiant -->
      {halo(600, 204, 118, pal["accent"], 0.48, 0.18)}
      <polygon points="600,112 686,204 600,296 514,204" fill="{pal["accent"]}"/>
      <polygon points="600,112 642,204 600,296 558,204" fill="{pal["cream"]}" opacity="0.48"/>
      {star4(600, 204, 24, pal["cream"])}
    ''')


def _s09_10(pal: dict) -> str:
    """Read aloud for rhythm: monotone equal blocks vs musical varied waveform."""
    return wrap_svg(f'''
      <!-- TOP: Four monotone rigid equal-length bars -->
      <g opacity="0.48">
        <rect x="116" y="102" width="124" height="36" rx="6" fill="{pal["muted"]}"/>
        <rect x="262" y="102" width="124" height="36" rx="6" fill="{pal["muted"]}"/>
        <rect x="408" y="102" width="124" height="36" rx="6" fill="{pal["muted"]}"/>
        <rect x="554" y="102" width="124" height="36" rx="6" fill="{pal["muted"]}"/>
      </g>
      <line x1="88" y1="186" x2="712" y2="186" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.28"/>
      <!-- BOTTOM: Dynamic varied musical rhythm cadence radiating from speaker -->
      {halo(174, 294, 62, pal["accent"], 0.4, 0.14)}
      <circle cx="152" cy="294" r="34" fill="{pal["cream"]}"/>
      <!-- Flowing varied wave & rhythmic varied sentence bars -->
      <path d="M 214 294 Q 254 242 294 294 T 384 294 T 474 294 T 614 294 T 706 294"
            fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <rect x="224" y="348" width="52" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="296" y="348" width="154" height="16" rx="6" fill="{pal["accent"]}"/>
      <rect x="470" y="348" width="42" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="532" y="348" width="186" height="16" rx="6" fill="{pal["accent"]}"/>
    ''')


SCENES_BY_BOOK = {
    123: [_s123_01, _s123_02, _s123_03, _s123_04, _s123_05, _s123_06, _s123_07],
    133: [_s133_01, _s133_02, _s133_03, _s133_04, _s133_05, _s133_06, _s133_07],
    143: [_s143_01, _s143_02, _s143_03, _s143_04, _s143_05, _s143_06, _s143_07],
    153: [_s153_01, _s153_02, _s153_03, _s153_04, _s153_05, _s153_06, _s153_07],
    164: [_s164_01, _s164_02, _s164_03, _s164_04, _s164_05, _s164_06, _s164_07],
    173: [_s173_01, _s173_02, _s173_03, _s173_04, _s173_05, _s173_06, _s173_07],
    9: [
        _s09_01, _s09_02, _s09_03, _s09_04, _s09_05,
        _s09_06, _s09_07, _s09_08, _s09_09, _s09_10,
    ],
}
