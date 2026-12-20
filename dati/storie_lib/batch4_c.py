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
# Book 84 — Il cigno nero (Nassim Nicholas Taleb) — 12 scenes
# ---------------------------------------------------------------------------

def _swan(cx: float, cy: float, scale: float, fill: str, stroke: str = "", flip: bool = False) -> str:
    sx = -scale if flip else scale
    st = f' stroke="{stroke}" stroke-width="2.2"' if stroke else ""
    return (
        f'<g transform="translate({cx},{cy}) scale({sx},{scale})">'
        f'<path d="M -38 8 C -34 -12 -14 -14 2 -4 C 12 -18 14 -38 22 -48 '
        f'C 28 -56 38 -52 38 -42 C 38 -36 30 -34 26 -30 C 20 -20 22 -2 22 10 '
        f'C 22 24 -28 26 -38 8 Z" fill="{fill}"{st}/>'
        f'<polygon points="37,-44 47,-40 37,-37" fill="{stroke if stroke else fill}"/>'
        f'</g>'
    )


def _s084_01(pal: dict) -> str:
    """Flock of white swans shattered by one dramatic black swan."""
    whites = "".join(
        _swan(x, y, s, pal["cream"], pal["muted"], flip=f)
        for x, y, s, f in [(126, 232, 0.72, False), (222, 206, 0.62, False),
                           (308, 224, 0.68, False), (664, 214, 0.64, True)]
    )
    return wrap_svg(f'''
      <rect x="0" y="256" width="800" height="194" fill="{pal["shadow"]}" opacity="0.58"/>
      <path d="M 0 256 Q 100 244 200 256 T 400 256 T 600 256 T 800 256" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.32"/>
      <path d="M 0 304 Q 120 294 240 304 T 480 304 T 720 304 T 800 304" fill="none" stroke="{pal["muted"]}" stroke-width="1.6" opacity="0.28"/>
      <circle cx="468" cy="240" r="158" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="5 9" opacity="0.18"/>
      {whites}
      {halo(468, 246, 118, pal["accent"], 0.52, 0.16)}
      {_swan(468, 268, 1.85, pal["shadow"], pal["accent"])}
      <ellipse cx="468" cy="316" rx="108" ry="12" fill="none" stroke="{pal["accent"]}" stroke-width="2.4" opacity="0.72"/>
      <ellipse cx="468" cy="316" rx="146" ry="18" fill="none" stroke="{pal["accent_soft"]}" stroke-width="1.6" opacity="0.45"/>
      {star4(548, 138, 14, pal["accent"])}
      {star4(388, 160, 9, pal["cream"])}
    ''')


def _s084_02(pal: dict) -> str:
    """The turkey: 1,000 rising days of certainty collapsing off a sharp cliff."""
    bars = []
    for i in range(11):
        bx = 96 + i * 44
        bh = 26 + i * 18
        col = pal["accent"] if i == 10 else pal["cream"]
        op = "0.95" if i == 10 else f"{0.32 + i * 0.05:.2f}"
        bars.append(f'<rect x="{bx}" y="{356 - bh}" width="26" height="{bh}" rx="4" fill="{col}" opacity="{op}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <line x1="80" y1="356" x2="720" y2="356" stroke="{pal["cream"]}" stroke-width="2" opacity="0.3"/>
      {"".join(bars)}
      <polyline points="109,322 153,304 197,286 241,268 285,250 329,232 373,214 417,196 461,178 505,160 549,142"
                fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      {halo(549, 142, 46, pal["accent"], 0.55, 0.2)}
      <circle cx="549" cy="142" r="10" fill="{pal["accent"]}"/>
      <!-- Sudden vertical cliff drop -->
      <line x1="576" y1="142" x2="576" y2="356" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.5"/>
      <path d="M 556 142 L 606 142 L 616 392" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="616,406 602,380 630,380" fill="{pal["accent"]}"/>
      <!-- Small stylized bird silhouette perched near the peak -->
      <g transform="translate(546, 98)">
        <circle cx="0" cy="0" r="16" fill="{pal["cream"]}"/>
        <circle cx="14" cy="-14" r="9" fill="{pal["cream"]}"/>
        <polygon points="22,-15 31,-12 22,-9" fill="{pal["accent"]}"/>
        <path d="M -14 4 C -28 -8 -24 -26 -8 -16" fill="{pal["accent_soft"]}"/>
      </g>
    ''')


def _s084_03(pal: dict) -> str:
    """Two worlds: Mediocristan (even average) vs Extremistan (one giant outlier)."""
    left_bars = "".join(
        f'<rect x="{88 + i * 32}" y="{346 - h}" width="20" height="{h}" rx="3" '
        f'fill="{pal["accent"] if i == 6 else pal["cream"]}" opacity="{0.85 if i == 6 else 0.45}"/>'
        for i, h in enumerate([64, 72, 68, 76, 70, 62, 118, 66, 74])
    )
    right_bars = "".join(
        f'<rect x="{448 + i * 32}" y="{346 - h}" width="20" height="{h}" rx="3" '
        f'fill="{pal["accent"] if i == 6 else pal["muted"]}" opacity="{1.0 if i == 6 else 0.42}"/>'
        for i, h in enumerate([16, 20, 14, 24, 18, 12, 276, 18, 15])
    )
    return wrap_svg(f'''
      {floor_band(pal, 346)}
      {split_divider(pal, 400, True)}
      <!-- Mediocristan horizontal average line -->
      <line x1="78" y1="274" x2="368" y2="274" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
      {left_bars}
      <circle cx="222" cy="126" r="32" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.7"/>
      <line x1="202" y1="126" x2="242" y2="126" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Extremistan giant monolith -->
      {halo(650, 108, 76, pal["accent"], 0.42, 0.16)}
      {right_bars}
      <line x1="438" y1="296" x2="726" y2="296" stroke="{pal["accent_soft"]}" stroke-width="2" stroke-dasharray="6 6"/>
      {star4(650, 56, 13, pal["accent"])}
    ''')


def _s084_04(pal: dict) -> str:
    """Narrative fallacy: noisy stock screen stitched afterward into a tidy story arc."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Retro TV frame -->
      <line x1="340" y1="84" x2="292" y2="44" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.65"/>
      <line x1="460" y1="84" x2="508" y2="44" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.65"/>
      <rect x="144" y="84" width="512" height="262" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="174" y="112" width="452" height="206" rx="12" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Subtle chart grid -->
      {"".join(f'<line x1="190" y1="{y}" x2="610" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" opacity="0.18"/>' for y in range(148, 300, 36))}
      <!-- Wild erratic market noise -->
      <polyline points="190,224 218,248 242,192 266,272 290,210 318,284 344,186 368,256 394,230 420,172 444,290 468,244 494,218 520,268 548,196 574,242 608,214"
                fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linejoin="round" opacity="0.62"/>
      <!-- Tidy artificial stitched story curve overlaid -->
      <path d="M 242 192 Q 344 122 420 172 T 608 214" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="10 8" stroke-linecap="round"/>
      <circle cx="242" cy="192" r="9" fill="{pal["accent"]}"/>
      <circle cx="420" cy="172" r="9" fill="{pal["accent"]}"/>
      <circle cx="608" cy="214" r="9" fill="{pal["accent"]}"/>
      <!-- Stand feet -->
      <rect x="236" y="346" width="52" height="24" rx="5" fill="{pal["muted"]}" opacity="0.7"/>
      <rect x="512" y="346" width="52" height="24" rx="5" fill="{pal["muted"]}" opacity="0.7"/>
      <!-- Broadcast glow dots -->
      <circle cx="606" cy="364" r="6" fill="{pal["accent"]}"/>
    ''')


def _s084_05(pal: dict) -> str:
    """Silent evidence: votive plaques above the temple vs drowned frames below waves."""
    top_frames = "".join(
        f'<rect x="{x}" y="138" width="66" height="82" rx="6" fill="{pal["cream"]}" opacity="0.9"/>'
        f'<rect x="{x + 12}" y="152" width="42" height="36" rx="4" fill="{pal["accent"]}" opacity="0.85"/>'
        f'<circle cx="{x + 33}" cy="202" r="7" fill="{pal["shadow"]}"/>'
        for x in (206, 314, 422, 530)
    )
    bottom_frames = "".join(
        f'<g transform="translate({x},{y}) rotate({rot})" opacity="{op}">'
        f'<rect x="-28" y="-34" width="56" height="68" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>'
        f'<circle cx="0" cy="-4" r="10" fill="{pal["muted"]}" opacity="0.5"/>'
        f'</g>'
        for x, y, rot, op in [(176, 318, -14, 0.55), (272, 344, 10, 0.42),
                              (384, 330, -8, 0.48), (496, 356, 16, 0.36), (602, 326, -12, 0.45)]
    )
    return wrap_svg(f'''
      <!-- Temple pediment -->
      <polygon points="146,112 400,46 654,112" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="158" y="112" width="484" height="16" rx="3" fill="{pal["cream"]}" opacity="0.82"/>
      {top_frames}
      <!-- Waterline separating visible survivors from silent drowned -->
      <rect x="0" y="252" width="800" height="198" fill="{pal["shadow"]}" opacity="0.72"/>
      <path d="M 0 252 Q 100 240 200 252 T 400 252 T 600 252 T 800 252" fill="none" stroke="{pal["accent"]}" stroke-width="3.2" opacity="0.75"/>
      {bottom_frames}
      {halo(400, 178, 128, pal["accent"], 0.25, 0.08)}
    ''')


def _s084_06(pal: dict) -> str:
    """Prepare instead of predict: low-cost shelter, liquid reserve, launching prototypes."""
    return wrap_svg(f'''
      {floor_band(pal, 358)}
      <!-- Compact shelter (low fixed costs) -->
      <polygon points="104,242 204,174 304,242" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="128" y="242" width="152" height="116" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="184" y="294" width="40" height="64" rx="4" fill="{pal["cream"]}" opacity="0.85"/>
      <rect x="148" y="262" width="24" height="22" rx="3" fill="{pal["accent"]}"/>
      <rect x="236" y="262" width="24" height="22" rx="3" fill="{pal["accent"]}"/>
      <!-- Reserve liquid jar glowing calmly -->
      {jar(360, 212, 108, 144, pal["cream"], pal["bg_mid"], glow=True)}
      <rect x="372" y="274" width="84" height="72" rx="12" fill="{pal["accent"]}" opacity="0.9"/>
      <circle cx="414" cy="296" r="8" fill="{pal["cream"]}" opacity="0.6"/>
      <circle cx="394" cy="318" r="6" fill="{pal["cream"]}" opacity="0.5"/>
      <!-- Paper prototypes soaring upward toward open opportunity -->
      <path d="M 488 268 Q 548 212 608 158" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.6"/>
      <path d="M 508 310 Q 594 270 676 218" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>
      <g transform="translate(626,142) rotate(-24)">
        <polygon points="-28,0 28,-16 8,18" fill="{pal["cream"]}"/>
        <polygon points="-28,0 8,18 4,0" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(688,208) rotate(-18) scale(0.8)">
        <polygon points="-28,0 28,-16 8,18" fill="{pal["accent"]}"/>
        <polygon points="-28,0 8,18 4,0" fill="{pal["cream"]}"/>
      </g>
      {star4(662, 92, 14, pal["accent"])}
    ''')


def _s084_07(pal: dict) -> str:
    """Barbell strategy: massive safe anchor left, thin bar, bold spark weight right."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Subtle dotted center line crossing out the fragile middle -->
      <circle cx="400" cy="224" r="36" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 7" opacity="0.45"/>
      <!-- Barbell shaft -->
      <rect x="116" y="216" width="568" height="16" rx="8" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Left massive safety plates -->
      {halo(198, 224, 134, pal["cream"], 0.25, 0.08)}
      <rect x="140" y="106" width="44" height="236" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="194" y="128" width="48" height="192" rx="12" fill="{pal["cream"]}" opacity="0.92"/>
      <rect x="252" y="156" width="28" height="136" rx="8" fill="{pal["soft"]}"/>
      <!-- Right small bold high-upside spark plate -->
      {halo(618, 224, 96, pal["accent"], 0.52, 0.18)}
      <rect x="598" y="168" width="38" height="112" rx="10" fill="{pal["accent"]}"/>
      <rect x="646" y="186" width="22" height="76" rx="7" fill="{pal["cream"]}"/>
      <!-- Upward radiant sparks from right weight -->
      {star4(618, 108, 18, pal["accent"])}
      {star4(680, 140, 11, pal["cream"])}
      {star4(564, 136, 10, pal["accent_soft"])}
    ''')


def _s084_08(pal: dict) -> str:
    """Ludic fallacy: surveillance dome scanning card table while tiger claws slash the frame."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Casino table felt ellipse -->
      <ellipse cx="388" cy="278" rx="236" ry="74" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <ellipse cx="388" cy="278" rx="188" ry="50" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.35"/>
      <!-- Die & cards neatly laid out -->
      <rect x="302" y="250" width="44" height="44" rx="8" fill="{pal["cream"]}"/>
      <circle cx="315" cy="263" r="4" fill="{pal["shadow"]}"/>
      <circle cx="333" cy="281" r="4" fill="{pal["shadow"]}"/>
      <circle cx="324" cy="272" r="4" fill="{pal["shadow"]}"/>
      <rect x="372" y="242" width="40" height="56" rx="5" fill="{pal["cream"]}" transform="rotate(-12 392 270)"/>
      <rect x="406" y="244" width="40" height="56" rx="5" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" transform="rotate(14 426 272)"/>
      <!-- Surveillance beam cone from top left -->
      <polygon points="154,66 196,66 476,306 236,306" fill="{pal["cream"]}" opacity="0.09"/>
      <circle cx="174" cy="68" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="174" cy="68" r="9" fill="{pal["accent"]}"/>
      <!-- Reality breaking in: bold diagonal claw slashes from upper right -->
      <path d="M 678 58 Q 596 146 534 250" fill="none" stroke="{pal["accent"]}" stroke-width="12" stroke-linecap="round"/>
      <path d="M 712 86 Q 630 174 568 278" fill="none" stroke="{pal["accent"]}" stroke-width="12" stroke-linecap="round"/>
      <path d="M 738 122 Q 664 202 606 298" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      {star4(610, 128, 13, pal["cream"])}
    ''')


def _s084_09(pal: dict) -> str:
    """Overconfidence: tight arrogant bracket missing the dot vs wide humble safety margin."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Horizontal axis 1 (tight overconfident bracket) -->
      <line x1="92" y1="158" x2="708" y2="158" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.45"/>
      <path d="M 326 116 L 326 194 M 446 116 L 446 194" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <rect x="326" y="138" width="120" height="40" rx="6" fill="{pal["muted"]}" opacity="0.28"/>
      <!-- Actual outcome dot far outside the tight bracket -->
      {halo(612, 158, 38, pal["accent"], 0.65, 0.22)}
      <circle cx="612" cy="158" r="14" fill="{pal["accent"]}"/>
      <!-- Horizontal axis 2 (wide humble interval catching the star) -->
      <line x1="92" y1="296" x2="708" y2="296" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
      <path d="M 164 252 L 164 334 M 656 252 L 656 334" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <rect x="164" y="272" width="492" height="48" rx="10" fill="{pal["accent_soft"]}" opacity="0.32" stroke="{pal["cream"]}" stroke-width="2"/>
      {halo(612, 296, 42, pal["accent"], 0.55, 0.2)}
      {checkmark(612, 296, 20, pal["accent"], pal["cream"])}
      <!-- Vertical connector showing same reality -->
      <line x1="612" y1="176" x2="612" y2="270" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="5 6" opacity="0.7"/>
    ''')


def _s084_10(pal: dict) -> str:
    """Positive black swans: Fleming's petri dish where serendipity mold blooms."""
    dots = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{pal["muted"]}" opacity="0.58"/>'
        for cx, cy, r in [(274, 186, 10), (262, 250, 8), (308, 296, 11), (364, 326, 9),
                          (474, 308, 10), (528, 266, 8), (522, 188, 12), (464, 126, 9)]
    )
    return wrap_svg(f'''
      <circle cx="400" cy="226" r="172" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="400" cy="226" r="154" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.5"/>
      <!-- Clear protective halo created by unexpected discovery mold -->
      {halo(392, 208, 114, pal["accent"], 0.55, 0.18)}
      <path d="M 392 152 C 424 146 446 172 442 204 C 454 226 428 256 396 250 C 362 262 336 238 344 206 C 334 176 364 150 392 152 Z"
            fill="{pal["accent"]}"/>
      <circle cx="384" cy="196" r="18" fill="{pal["cream"]}" opacity="0.88"/>
      <circle cx="412" cy="214" r="10" fill="{pal["cream"]}" opacity="0.65"/>
      {dots}
      <!-- Floating serendipity sparkles -->
      {star4(204, 112, 16, pal["accent"])}
      {star4(602, 118, 12, pal["cream"])}
      {star4(616, 336, 14, pal["accent_soft"])}
      {star4(182, 328, 10, pal["cream"])}
    ''')


def _s084_11(pal: dict) -> str:
    """Asymmetric payoff: capped small downside with giant upside vs tiny upside over abyss."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- LEFT: Positive asymmetry (tiny capped loss, tall soaring gain) -->
      <line x1="68" y1="296" x2="356" y2="296" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <rect x="92" y="296" width="54" height="30" rx="6" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="164" y="236" width="54" height="60" rx="6" fill="{pal["cream"]}" opacity="0.8"/>
      <rect x="236" y="160" width="54" height="136" rx="6" fill="{pal["accent_soft"]}"/>
      {halo(320, 104, 52, pal["accent"], 0.5, 0.16)}
      <rect x="296" y="88" width="48" height="208" rx="8" fill="{pal["accent"]}"/>
      {star4(320, 58, 12, pal["cream"])}
      <!-- RIGHT: Negative asymmetry (tiny reward perched over deep abyss) -->
      <line x1="444" y1="168" x2="732" y2="168" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <rect x="468" y="136" width="64" height="32" rx="6" fill="{pal["cream"]}" opacity="0.72"/>
      <rect x="548" y="168" width="64" height="92" rx="6" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="628" y="168" width="68" height="232" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="646" y1="204" x2="678" y2="236" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="678" y1="204" x2="646" y2="236" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s084_12(pal: dict) -> str:
    """Umberto Eco's antilibrary: towering shelves of unread volumes dwarfing one lit open book."""
    shelves = []
    for row, y in enumerate((56, 134, 212)):
        shelves.append(f'<rect x="76" y="{y + 62}" width="648" height="10" rx="3" fill="{pal["cream"]}" opacity="0.32"/>')
        x = 92
        idx = 0
        while x < 688:
            w = 18 + ((row * 7 + idx * 5) % 16)
            h = 44 + ((row * 3 + idx * 11) % 16)
            is_accent = ((row + idx) % 6 == 0)
            col = pal["accent"] if is_accent else (pal["muted"] if idx % 3 else pal["shadow"])
            shelves.append(
                f'<rect x="{x}" y="{y + 62 - h}" width="{w}" height="{h}" rx="2" '
                f'fill="{col}" opacity="{0.82 if is_accent else 0.56}" stroke="{pal["cream"]}" stroke-width="1" stroke-opacity="0.22"/>'
            )
            x += w + 5
            idx += 1
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {"".join(shelves)}
      <!-- Glowing pedestal holding one small open read book -->
      {halo(400, 318, 92, pal["accent"], 0.45, 0.16)}
      <rect x="366" y="344" width="68" height="32" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <path d="M 334 316 Q 368 302 400 322 Q 432 302 466 316 L 466 346 Q 432 334 400 352 Q 368 334 334 346 Z"
            fill="{pal["cream"]}"/>
      <line x1="400" y1="322" x2="400" y2="352" stroke="{pal["accent"]}" stroke-width="3"/>
      {star4(400, 294, 10, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# Book 132 — Etica Nicomachea (Aristotele) — 7 scenes
# ---------------------------------------------------------------------------

def _s132_01(pal: dict) -> str:
    """The highest good: pleasure, honor, and wealth converging toward one summit star."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Converging golden curves -->
      <path d="M 176 296 Q 220 198 378 134" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <path d="M 400 296 L 400 156" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.65"/>
      <path d="M 624 296 Q 580 198 422 134" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <!-- Left: goblet (pleasure) -->
      <g transform="translate(176, 316)">
        <path d="M -28 -36 L 28 -36 L 18 -6 L -18 -6 Z" fill="{pal["soft"]}"/>
        <rect x="-5" y="-6" width="10" height="28" fill="{pal["soft"]}"/>
        <rect x="-22" y="22" width="44" height="8" rx="4" fill="{pal["soft"]}"/>
      </g>
      <!-- Center: crown/laurel (honor) -->
      <g transform="translate(400, 316)">
        <polygon points="-32,18 -26,-20 -8,-4 0,-28 8,-4 26,-20 32,18" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="-34" y="18" width="68" height="10" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Right: coin stack (wealth) -->
      <g transform="translate(624, 316)">
        <ellipse cx="0" cy="20" rx="28" ry="9" fill="{pal["soft"]}"/>
        <ellipse cx="0" cy="6" rx="28" ry="9" fill="{pal["cream"]}" opacity="0.72"/>
        <ellipse cx="0" cy="-8" rx="28" ry="9" fill="{pal["soft"]}"/>
        <ellipse cx="0" cy="-22" rx="28" ry="9" fill="{pal["cream"]}" opacity="0.82"/>
      </g>
      <!-- Radiant highest good summit -->
      {halo(400, 114, 78, pal["accent"], 0.6, 0.22)}
      <circle cx="400" cy="114" r="34" fill="{pal["accent"]}"/>
      {star4(400, 114, 24, pal["cream"])}
    ''')


def _s132_02(pal: dict) -> str:
    """The golden mean: cowardice and recklessness at extremes, poised courage centered."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Grand balanced arc -->
      <path d="M 118 286 A 282 282 0 0 1 682 286" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.28"/>
      <!-- Left extreme: shrinking small shadow block (deficiency) -->
      <g transform="translate(152, 266)" opacity="0.62">
        <rect x="-26" y="-26" width="52" height="52" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="0" cy="0" r="10" fill="{pal["muted"]}"/>
      </g>
      <!-- Right extreme: sharp jagged starburst (excess) -->
      <g transform="translate(648, 266)" opacity="0.7">
        <polygon points="0,-52 12,-14 52,-18 20,6 42,42 0,20 -42,42 -20,6 -52,-18 -12,-14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      </g>
      <!-- Balance beam -->
      <rect x="132" y="294" width="536" height="10" rx="5" fill="{pal["cream"]}" opacity="0.65"/>
      <polygon points="400,304 374,372 426,372" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Center glowing golden mean shield -->
      {halo(400, 184, 96, pal["accent"], 0.55, 0.2)}
      <path d="M 400 118 L 456 140 L 450 202 C 446 232 424 252 400 264 C 376 252 354 232 350 202 L 344 140 Z"
            fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {star4(400, 186, 20, pal["cream"])}
    ''')


def _s132_03(pal: dict) -> str:
    """Becoming just by doing just acts: classical lyre and rising carved column blocks."""
    blocks = "".join(
        f'<rect x="{494}" y="{320 - i * 44}" width="132" height="36" rx="5" '
        f'fill="{pal["accent"] if i == 4 else pal["cream"]}" opacity="{0.95 if i == 4 else 0.48 + i * 0.1}"/>'
        for i in range(5)
    )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Left: classical lyre emitting concentric harmony waves -->
      {halo(250, 206, 118, pal["accent"], 0.3, 0.1)}
      <g transform="translate(250, 240)">
        <path d="M -54 -96 C -84 -32 -76 48 -42 74 L 42 74 C 76 48 84 -32 54 -96"
              fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <rect x="-66" y="-102" width="132" height="16" rx="6" fill="{pal["accent"]}"/>
        <rect x="-46" y="64" width="92" height="28" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="-24" y1="-86" x2="-24" y2="64" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="-8" y1="-86" x2="-8" y2="64" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <line x1="8" y1="-86" x2="8" y2="64" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="24" y1="-86" x2="24" y2="64" stroke="{pal["accent"]}" stroke-width="2.5"/>
      </g>
      <!-- Center rhythmic wave arc linking practice to character -->
      <path d="M 358 206 Q 406 168 456 206" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <!-- Right: column built block by block -->
      {blocks}
      <rect x="478" y="128" width="164" height="14" rx="4" fill="{pal["cream"]}"/>
    ''')


def _swallow(cx: float, cy: float, scale: float, col: str) -> str:
    return (
        f'<g transform="translate({cx},{cy}) scale({scale})">'
        f'<path d="M -26 6 Q -6 -22 14 -6 Q 32 -26 42 -12 Q 22 4 6 6 Q -8 18 -24 28 Q -18 12 -26 6 Z" fill="{col}"/>'
        f'</g>'
    )


def _s132_04(pal: dict) -> str:
    """One swallow does not make a spring: single bird vs full soaring flock across a life arc."""
    flock = "".join(
        _swallow(x, y, s, pal["accent"] if i % 2 == 0 else pal["cream"])
        for i, (x, y, s) in enumerate([
            (462, 168, 0.78), (528, 128, 0.92), (598, 152, 0.85),
            (652, 118, 0.72), (558, 202, 0.68), (642, 208, 0.82), (492, 224, 0.62)
        ])
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 360, True)}
      <!-- Left: single lone swallow above bare twig -->
      {_swallow(182, 184, 1.45, pal["cream"])}
      <path d="M 88 338 Q 168 292 272 282" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="168" y1="302" x2="206" y2="256" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Right: radiant blooming horizon arc + whole flock -->
      <circle cx="578" cy="372" r="144" fill="{pal["accent"]}" opacity="0.16"/>
      <path d="M 412 372 A 166 166 0 0 1 744 372" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.7"/>
      <path d="M 468 372 A 110 110 0 0 1 688 372" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
      {flock}
    ''')


def _s132_05(pal: dict) -> str:
    """Three kinds of friendship: utility (gear), pleasure (spark), goodness (halo heart)."""
    return wrap_svg(f'''
      <!-- Top Left: Utility friendship (interlocked gear) -->
      <g transform="translate(216, 134)">
        <circle cx="-36" cy="0" r="24" fill="{pal["muted"]}" opacity="0.6"/>
        <circle cx="36" cy="0" r="24" fill="{pal["muted"]}" opacity="0.6"/>
        {gear(0, 0, 26, 18, 8, pal["soft"], pal["bg_dark"])}
      </g>
      <!-- Top Right: Pleasure friendship (festive spark orbs) -->
      <g transform="translate(584, 134)">
        <circle cx="-36" cy="0" r="24" fill="{pal["cream"]}" opacity="0.58"/>
        <circle cx="36" cy="0" r="24" fill="{pal["cream"]}" opacity="0.58"/>
        {star4(0, 0, 24, pal["accent_soft"])}
      </g>
      <!-- Connecting soft lines down to central noble friendship -->
      <line x1="216" y1="186" x2="340" y2="262" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.4"/>
      <line x1="584" y1="186" x2="460" y2="262" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.4"/>
      <!-- Bottom Center: Friendship of the good (radiant shared halo & heart) -->
      {halo(400, 286, 128, pal["accent"], 0.52, 0.18)}
      <circle cx="348" cy="286" r="46" fill="{pal["cream"]}" opacity="0.94"/>
      <circle cx="452" cy="286" r="46" fill="{pal["cream"]}" opacity="0.94"/>
      <circle cx="400" cy="286" r="42" fill="{pal["accent"]}"/>
      <path d="M 400 308 C 378 292 374 272 388 268 C 394 266 398 271 400 276 C 402 271 406 266 412 268 C 426 272 422 292 400 308 Z"
            fill="{pal["cream"]}"/>
    ''')


def _s132_06(pal: dict) -> str:
    """Practical wisdom (phronesis): compass & balance measuring a unique living pulse."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle circular dial behind -->
      <circle cx="400" cy="212" r="148" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="5 9" opacity="0.22"/>
      <!-- Compass rose rays -->
      <line x1="400" y1="74" x2="400" y2="348" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.4"/>
      <line x1="256" y1="212" x2="544" y2="212" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.4"/>
      <!-- Central golden caliper/compass needle -->
      {halo(400, 212, 88, pal["accent"], 0.48, 0.16)}
      <polygon points="400,98 424,212 400,234 376,212" fill="{pal["accent"]}"/>
      <polygon points="400,324 418,212 400,234 382,212" fill="{pal["cream"]}" opacity="0.86"/>
      <circle cx="400" cy="212" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Unique living heartbeat wave entering from left and leaving right -->
      <polyline points="86,212 162,212 192,164 222,258 250,188 274,212" fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="526,212 560,212 590,178 618,242 644,212 714,212" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
      {star4(666, 134, 13, pal["accent"])}
    ''')


def _s132_07(pal: dict) -> str:
    """Akrasia (weakness of will): dimmed lantern of knowledge vs magnetic pull of a sweet."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Dimmed lantern of knowledge on upper left -->
      <g transform="translate(178, 128)" opacity="0.58">
        <circle cx="0" cy="0" r="38" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="0" cy="0" r="16" fill="{pal["muted"]}"/>
        <rect x="-14" y="42" width="28" height="12" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Center figure leaning toward the sweet pedestal -->
      {figure(346, 168, pal["cream"], 0.9)}
      <!-- Magnetic wave pulling figure right -->
      <path d="M 412 224 Q 464 202 512 224" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <path d="M 416 254 Q 464 274 510 254" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <!-- Glowing frosted sweet/cake on pedestal -->
      <rect x="524" y="286" width="144" height="82" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {halo(596, 224, 92, pal["accent"], 0.55, 0.2)}
      <path d="M 544 276 L 544 236 Q 596 208 648 236 L 648 276 Z" fill="{pal["cream"]}"/>
      <path d="M 540 242 Q 560 264 580 242 Q 600 264 620 242 Q 640 264 652 242 L 648 228 Q 596 198 544 228 Z" fill="{pal["accent"]}"/>
      <circle cx="596" cy="202" r="11" fill="{pal["accent"]}"/>
      {star4(662, 146, 12, pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# Book 142 — Armi, acciaio e malattie (Jared Diamond) — 7 scenes
# ---------------------------------------------------------------------------

def _s142_01(pal: dict) -> str:
    """Yali's question: two figures on a tropical beach gazing at a distant loaded cargo ship."""
    return wrap_svg(f'''
      <!-- Horizon & ocean -->
      <rect x="0" y="246" width="800" height="204" fill="{pal["shadow"]}" opacity="0.55"/>
      <line x1="0" y1="246" x2="800" y2="246" stroke="{pal["cream"]}" stroke-width="2" opacity="0.32"/>
      <!-- Radiant moon/sun halo above horizon -->
      {halo(576, 198, 108, pal["accent"], 0.35, 0.14)}
      <!-- Distant cargo ship silhouette -->
      <g transform="translate(566, 228)">
        <polygon points="-96,18 96,18 76,-4 -82,-4" fill="{pal["cream"]}" opacity="0.9"/>
        <rect x="-56" y="-26" width="38" height="22" rx="2" fill="{pal["accent"]}"/>
        <rect x="-12" y="-34" width="42" height="30" rx="2" fill="{pal["accent_soft"]}"/>
        <rect x="36" y="-24" width="26" height="20" rx="2" fill="{pal["cream"]}"/>
        <rect x="-46" y="-44" width="12" height="18" fill="{pal["cream"]}"/>
      </g>
      <!-- Curved sandy beach shoreline -->
      <path d="M 0 318 Q 220 296 420 356 Q 580 398 800 374 L 800 450 L 0 450 Z" fill="{pal["bg_mid"]}"/>
      <!-- Palm frond leaning in from left -->
      <path d="M 96 346 Q 112 224 148 124" fill="none" stroke="{pal["shadow"]}" stroke-width="14" stroke-linecap="round"/>
      <path d="M 148 124 Q 98 92 48 134" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 148 124 Q 186 78 242 94" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 148 124 Q 204 132 232 178" fill="none" stroke="{pal["accent_soft"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Two figures gazing toward horizon -->
      {figure(236, 206, pal["cream"], 0.86)}
      {figure(318, 212, pal["accent"], 0.84)}
    ''')


def _s142_02(pal: dict) -> str:
    """Cajamarca: elevated armored silhouette and gleaming blade facing dense grid of figures."""
    crowd = "".join(
        f'<circle cx="{462 + c * 32}" cy="{254 + r * 30}" r="7.5" fill="{pal["muted"]}" opacity="{0.42 + (r % 2) * 0.16}"/>'
        for r in range(4) for c in range(8)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Terraced Andean mountain silhouettes -->
      <polygon points="0,376 168,148 336,376" fill="{pal["shadow"]}" opacity="0.6"/>
      <polygon points="488,376 668,118 800,376" fill="{pal["shadow"]}" opacity="0.45"/>
      <!-- Left: high steel sword gleam & mounted banner -->
      {halo(222, 186, 108, pal["accent"], 0.45, 0.16)}
      <line x1="158" y1="366" x2="158" y2="92" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="162,96 254,124 162,154" fill="{pal["accent"]}"/>
      <!-- Diagonal gleaming steel blade dividing power -->
      <line x1="210" y1="278" x2="352" y2="122" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
      <line x1="202" y1="242" x2="254" y2="294" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="222" cy="276" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Right: dense geometric grid of Inca army dots -->
      {crowd}
    ''')


def _s142_03(pal: dict) -> str:
    """Zebras vs horses: 3 untamed silhouettes crossed out, 1 golden horseshoe medallion."""
    medallions = [
        (166, 224, "stripes"),
        (322, 224, "antlers"),
        (478, 224, "giant"),
        (634, 224, "horseshoe"),
    ]
    parts = []
    for cx, cy, kind in medallions:
        if kind == "horseshoe":
            parts.append(halo(cx, cy, 88, pal["accent"], 0.58, 0.2))
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="62" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4.5"/>')
            parts.append(
                f'<path d="M {cx - 26} {cy - 22} L {cx - 26} {cy + 4} A 26 26 0 0 0 {cx + 26} {cy + 4} L {cx + 26} {cy - 22}" '
                f'fill="none" stroke="{pal["accent"]}" stroke-width="12" stroke-linecap="round"/>'
            )
            parts.append(star4(cx, cy - 26, 10, pal["cream"]))
        else:
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="56" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" opacity="0.72"/>')
            if kind == "stripes":
                for dy in (-22, -6, 10, 26):
                    parts.append(f'<line x1="{cx - 28}" y1="{cy + dy}" x2="{cx + 28}" y2="{cy + dy - 8}" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>')
            elif kind == "antlers":
                parts.append(f'<path d="M {cx - 26} {cy - 22} L {cx - 10} {cy + 16} L {cx + 10} {cy + 16} L {cx + 26} {cy - 22}" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>')
                parts.append(f'<line x1="{cx - 18}" y1="{cy - 4}" x2="{cx - 32}" y2="{cy - 4}" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>')
                parts.append(f'<line x1="{cx + 18}" y1="{cy - 4}" x2="{cx + 32}" y2="{cy - 4}" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>')
            else:
                parts.append(f'<circle cx="{cx}" cy="{cy + 4}" r="26" fill="{pal["muted"]}" opacity="0.65"/>')
            parts.append(f'<line x1="{cx - 38}" y1="{cy - 38}" x2="{cx + 38}" y2="{cy + 38}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {"".join(parts)}
    ''')


def _s142_04(pal: dict) -> str:
    """Axis of the continents: East-West uniform latitude band vs North-South climate strata."""
    return wrap_svg(f'''
      {split_divider(pal, 410, False)}
      <!-- Top/Left wide horizontal Eurasia East-West axis -->
      <rect x="64" y="102" width="308" height="246" rx="18" fill="{pal["shadow"]}" opacity="0.45"/>
      <line x1="88" y1="162" x2="348" y2="162" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 6"/>
      <line x1="88" y1="224" x2="348" y2="224" stroke="{pal["accent"]}" stroke-width="4.5"/>
      <line x1="88" y1="286" x2="348" y2="286" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 6"/>
      <!-- Thriving uniform sprout nodes flowing East-West -->
      {"".join(f'<circle cx="{cx}" cy="224" r="14" fill="{pal["cream"]}"/>' for cx in (118, 218, 318))}
      <polygon points="354,224 334,210 334,238" fill="{pal["accent"]}"/>
      <polygon points="82,224 102,210 102,238" fill="{pal["accent"]}"/>
      <!-- Right tall Americas North-South axis crossed by climate bands -->
      <rect x="448" y="62" width="286" height="326" rx="18" fill="{pal["shadow"]}" opacity="0.45"/>
      <rect x="478" y="96" width="226" height="44" rx="8" fill="{pal["muted"]}" opacity="0.3"/>
      <rect x="478" y="156" width="226" height="44" rx="8" fill="{pal["accent_soft"]}" opacity="0.35"/>
      <rect x="478" y="216" width="226" height="44" rx="8" fill="{pal["cream"]}" opacity="0.22"/>
      <rect x="478" y="276" width="226" height="44" rx="8" fill="{pal["muted"]}" opacity="0.3"/>
      <line x1="591" y1="86" x2="591" y2="352" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 9"/>
      <circle cx="591" cy="118" r="10" fill="{pal["cream"]}"/>
      <circle cx="591" cy="238" r="10" fill="{pal["muted"]}"/>
      <circle cx="591" cy="336" r="10" fill="{pal["muted"]}"/>
    ''')


def _microbe(cx: float, cy: float, r: float, col: str) -> str:
    spikes = "".join(
        f'<line x1="{cx + r * math.cos(math.radians(a)):.1f}" y1="{cy + r * math.sin(math.radians(a)):.1f}" '
        f'x2="{cx + (r + 10) * math.cos(math.radians(a)):.1f}" y2="{cy + (r + 10) * math.sin(math.radians(a)):.1f}" '
        f'stroke="{col}" stroke-width="3.5" stroke-linecap="round"/>'
        for a in range(0, 360, 45)
    )
    return f'{spikes}<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'


def _s142_05(pal: dict) -> str:
    """Germs: microbes radiating over livestock fence across waves toward unshielded village."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Left fence & shielded dome -->
      <path d="M 88 366 L 88 264 A 118 118 0 0 1 324 264 L 324 366" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.5"/>
      <rect x="132" y="294" width="144" height="12" rx="4" fill="{pal["cream"]}"/>
      <rect x="148" y="266" width="14" height="100" rx="3" fill="{pal["cream"]}"/>
      <rect x="246" y="266" width="14" height="100" rx="3" fill="{pal["cream"]}"/>
      <!-- Drifting microbes arching over the ocean -->
      {halo(400, 148, 86, pal["accent"], 0.45, 0.14)}
      {_microbe(400, 148, 28, pal["accent"])}
      {_microbe(312, 186, 14, pal["accent_soft"])}
      {_microbe(496, 182, 18, pal["accent_soft"])}
      <path d="M 278 212 Q 400 84 552 214" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      <!-- Right simple hut silhouette without shield -->
      <polygon points="548,296 634,232 720,296" fill="{pal["muted"]}" opacity="0.72"/>
      <rect x="572" y="296" width="124" height="70" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
    ''')


def _stalk(cx: float, base_y: float, h: float, col: str) -> str:
    return (
        f'<line x1="{cx}" y1="{base_y}" x2="{cx}" y2="{base_y - h}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
        f'<ellipse cx="{cx - 10}" cy="{base_y - h + 16}" rx="9" ry="5" transform="rotate(-35 {cx - 10} {base_y - h + 16})" fill="{col}"/>'
        f'<ellipse cx="{cx + 10}" cy="{base_y - h + 16}" rx="9" ry="5" transform="rotate(35 {cx + 10} {base_y - h + 16})" fill="{col}"/>'
        f'<ellipse cx="{cx - 10}" cy="{base_y - h + 38}" rx="9" ry="5" transform="rotate(-35 {cx - 10} {base_y - h + 38})" fill="{col}"/>'
        f'<ellipse cx="{cx + 10}" cy="{base_y - h + 38}" rx="9" ry="5" transform="rotate(35 {cx + 10} {base_y - h + 38})" fill="{col}"/>'
    )


def _s142_06(pal: dict) -> str:
    """The Fertile Crescent: sweeping luminous crescent arc filled with golden wheat stalks."""
    stalks = "".join(
        _stalk(x, 342, h, pal["accent"] if i % 2 == 0 else pal["cream"])
        for i, (x, h) in enumerate([(234, 108), (294, 138), (354, 162), (414, 168), (474, 148), (534, 122), (588, 96)])
    )
    return wrap_svg(f'''
      {floor_band(pal, 342)}
      <!-- Luminous Fertile Crescent arch behind hills -->
      <path d="M 164 342 A 236 206 0 0 1 636 342" fill="none" stroke="{pal["accent"]}" stroke-width="44" opacity="0.22" stroke-linecap="round"/>
      <path d="M 164 342 A 236 206 0 0 1 636 342" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="9 8" opacity="0.8"/>
      <!-- Low river hills -->
      <path d="M 60 342 Q 220 278 400 342 T 740 342" fill="{pal["shadow"]}" opacity="0.72"/>
      {stalks}
      {star4(400, 102, 16, pal["accent"])}
    ''')


def _s142_07(pal: dict) -> str:
    """Food surplus: overflowing grain jar feeding specialized artisan, soldier, scribe, priest pillars."""
    roles = [
        (366, 174, pal["cream"], "circle"),
        (466, 142, pal["accent"], "shield"),
        (566, 164, pal["cream"], "scroll"),
        (666, 124, pal["accent"], "star"),
    ]
    pillars = []
    for cx, top_y, col, kind in roles:
        pillars.append(
            f'<rect x="{cx - 32}" y="{top_y}" width="64" height="{366 - top_y}" rx="8" '
            f'fill="{pal["shadow"]}" stroke="{col}" stroke-width="3"/>'
        )
        if kind == "circle":
            pillars.append(f'<circle cx="{cx}" cy="{top_y + 34}" r="14" fill="{col}"/>')
        elif kind == "shield":
            pillars.append(f'<path d="M {cx} {top_y + 18} L {cx + 16} {top_y + 24} L {cx + 12} {top_y + 44} L {cx} {top_y + 52} L {cx - 12} {top_y + 44} L {cx - 16} {top_y + 24} Z" fill="{col}"/>')
        elif kind == "scroll":
            pillars.append(f'<rect x="{cx - 14}" y="{top_y + 20}" width="28" height="32" rx="4" fill="{col}"/>')
        else:
            pillars.append(star4(cx, top_y + 36, 16, col))
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Overflowing granary jar on left -->
      {jar(108, 198, 134, 166, pal["cream"], pal["bg_mid"], glow=True)}
      <rect x="122" y="218" width="106" height="132" rx="14" fill="{pal["accent"]}"/>
      <!-- Flowing arcs from surplus into specialized society pillars -->
      <path d="M 244 206 Q 304 148 334 174" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <path d="M 244 206 Q 354 114 434 142" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.72"/>
      {"".join(pillars)}
    ''')


# ---------------------------------------------------------------------------
# Book 152 — Sette brevi lezioni di fisica (Carlo Rovelli) — 7 scenes
# ---------------------------------------------------------------------------

def _s152_01(pal: dict) -> str:
    """A year in Pavia: warm Italian archway framing hills, solitary book, and budding orbit rings."""
    return wrap_svg(f'''
      <!-- Warm arched window frame -->
      <rect x="0" y="0" width="800" height="450" fill="{pal["shadow"]}" opacity="0.32"/>
      <path d="M 212 412 L 212 204 A 188 188 0 0 1 588 204 L 588 412 Z"
            fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Orbit rings floating calmly in sky inside arch -->
      <ellipse cx="400" cy="158" rx="112" ry="34" transform="rotate(-14 400 158)" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.72"/>
      <ellipse cx="400" cy="158" rx="74" ry="22" transform="rotate(22 400 158)" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.5"/>
      {star4(400, 158, 18, pal["accent"])}
      <!-- Rolling hills inside arch -->
      <path d="M 214 334 Q 320 278 430 338 T 586 322 L 586 410 L 214 410 Z" fill="{pal["shadow"]}" opacity="0.8"/>
      <!-- Cypress silhouette -->
      <ellipse cx="508" cy="296" rx="14" ry="48" fill="{pal["accent_soft"]}"/>
      <!-- Small open book on windowsill -->
      <rect x="190" y="396" width="420" height="20" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <path d="M 294 378 Q 332 364 364 382 Q 396 364 434 378 L 434 396 Q 396 384 364 398 Q 332 384 294 396 Z" fill="{pal["cream"]}"/>
    ''')


def _s152_02(pal: dict) -> str:
    """Curved spacetime: elastic grid dipping beneath a heavy glowing star with orbiting planet."""
    curves = "".join(
        f'<path d="M 76 {y} Q 400 {y + dip} 724 {y}" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" opacity="{op}"/>'
        for y, dip, op in [(178, 36, 0.25), (212, 82, 0.38), (248, 128, 0.52), (286, 118, 0.42), (324, 72, 0.3)]
    )
    verts = "".join(
        f'<path d="M {x} 166 Q {x + (400 - x) * 0.28:.0f} 296 {x} 366" fill="none" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.34"/>'
        for x in range(120, 700, 64)
    )
    return wrap_svg(f'''
      {verts}
      {curves}
      <!-- Orbiting path curving around mass -->
      <ellipse cx="400" cy="196" rx="232" ry="52" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.72"/>
      <!-- Massive sun bending spacetime -->
      {halo(400, 196, 108, pal["accent"], 0.48, 0.2)}
      <circle cx="400" cy="196" r="56" fill="{pal["accent"]}"/>
      <circle cx="384" cy="180" r="14" fill="{pal["cream"]}" opacity="0.45"/>
      <!-- Small planet orbiting smoothly -->
      <circle cx="614" cy="212" r="18" fill="{pal["cream"]}"/>
      <circle cx="614" cy="212" r="26" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.4"/>
    ''')


def _s152_03(pal: dict) -> str:
    """Heisenberg at Helgoland: stark rocky sea island beneath fuzzy quantum probability cloud."""
    return wrap_svg(f'''
      <!-- Quantum probability rings dissolving in sky -->
      <circle cx="400" cy="158" r="126" fill="{pal["accent"]}" opacity="0.08"/>
      <circle cx="400" cy="158" r="96" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 9" opacity="0.5"/>
      <circle cx="400" cy="158" r="64" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="3 7" opacity="0.58"/>
      <circle cx="400" cy="158" r="32" fill="{pal["accent"]}" opacity="0.28"/>
      {"".join(f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>' for i, (cx, cy) in enumerate([(348, 128), (446, 118), (464, 178), (334, 192), (400, 96), (402, 224), (376, 152), (432, 158)]))}
      <!-- Stark Helgoland rock island -->
      <polygon points="242,326 298,256 382,246 474,262 558,326" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="298" y1="256" x2="474" y2="262" stroke="{pal["accent_soft"]}" stroke-width="4" opacity="0.7"/>
      <!-- North Sea waves -->
      <rect x="0" y="326" width="800" height="124" fill="{pal["shadow"]}" opacity="0.7"/>
      <path d="M 0 326 Q 100 314 200 326 T 400 326 T 600 326 T 800 326" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.48"/>
      <path d="M 0 368 Q 120 356 240 368 T 480 368 T 720 368 T 800 368" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.34"/>
    ''')


def _s152_04(pal: dict) -> str:
    """Architecture of the cosmos: flat horizon -> concentric spheres -> sun -> spiral galaxy."""
    return wrap_svg(f'''
      <!-- Progressive horizon arc -->
      <path d="M 88 224 L 712 224" stroke="{pal["muted"]}" stroke-width="1.5" stroke-dasharray="5 9" opacity="0.3"/>
      <!-- Stage 1: Flat earth line -->
      <line x1="94" y1="234" x2="188" y2="234" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 102 234 A 39 39 0 0 1 180 234" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Stage 2: Geocentric spheres -->
      <g transform="translate(278, 224)">
        <circle cx="0" cy="0" r="46" fill="none" stroke="{pal["muted"]}" stroke-width="2"/>
        <circle cx="0" cy="0" r="28" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.7"/>
        <circle cx="0" cy="0" r="11" fill="{pal["cream"]}"/>
      </g>
      <!-- Stage 3: Solar orbit system -->
      <g transform="translate(442, 224)">
        <circle cx="0" cy="0" r="62" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.6"/>
        <circle cx="0" cy="0" r="36" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2"/>
        <circle cx="0" cy="0" r="17" fill="{pal["accent"]}"/>
        <circle cx="62" cy="0" r="7" fill="{pal["cream"]}"/>
        <circle cx="-26" cy="-24" r="5" fill="{pal["cream"]}"/>
      </g>
      <!-- Stage 4: Vast glowing spiral galaxy -->
      <g transform="translate(648, 224)">
        {halo(0, 0, 92, pal["accent"], 0.45, 0.16)}
        <ellipse cx="0" cy="0" rx="76" ry="30" transform="rotate(-28)" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
        <ellipse cx="0" cy="0" rx="52" ry="18" transform="rotate(-28)" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.75"/>
        <circle cx="0" cy="0" r="16" fill="{pal["cream"]}"/>
        {star4(-44, -36, 9, pal["cream"])}
        {star4(48, 34, 11, pal["accent"])}
      </g>
    ''')


def _s152_05(pal: dict) -> str:
    """Standard model particles: mosaic of geometric quantum tiles connected by force arcs."""
    tiles = [
        (206, 146, pal["accent"], "quark"),
        (334, 146, pal["cream"], "electron"),
        (462, 146, pal["accent_soft"], "wave"),
        (590, 146, pal["cream"], "ring"),
        (270, 294, pal["cream"], "quark"),
        (398, 294, pal["accent"], "ring"),
        (526, 294, pal["accent_soft"], "wave"),
    ]
    edges = [(0, 1), (1, 2), (2, 3), (0, 4), (1, 4), (1, 5), (2, 5), (2, 6), (3, 6)]
    lines = "".join(
        f'<line x1="{tiles[a][0]}" y1="{tiles[a][1]}" x2="{tiles[b][0]}" y2="{tiles[b][1]}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>'
        for a, b in edges
    )
    items = []
    for cx, cy, col, kind in tiles:
        items.append(f'<rect x="{cx - 46}" y="{cy - 46}" width="92" height="92" rx="18" fill="{pal["shadow"]}" stroke="{col}" stroke-width="3.5"/>')
        if kind == "quark":
            items.append(f'<polygon points="{cx},{cy - 22} {cx + 22},{cy + 16} {cx - 22},{cy + 16}" fill="{col}"/>')
        elif kind == "electron":
            items.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{col}"/>')
        elif kind == "wave":
            items.append(f'<path d="M {cx - 24} {cy} Q {cx - 12} {cy - 20} {cx} {cy} T {cx + 24} {cy}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
        else:
            items.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="none" stroke="{col}" stroke-width="6"/>')
    return wrap_svg(f'''
      {lines}
      {"".join(items)}
    ''')


def _s152_06(pal: dict) -> str:
    """Heat and time: steaming hot coffee cup transferring energy to cool still cup along time arrow."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Left hot steaming cup -->
      {halo(222, 232, 102, pal["accent"], 0.45, 0.16)}
      <path d="M 164 216 L 280 216 L 266 312 Q 262 326 244 326 L 200 326 Q 182 326 178 312 Z" fill="{pal["cream"]}"/>
      <path d="M 278 232 Q 312 232 312 256 Q 312 280 274 280" fill="none" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
      <path d="M 196 184 Q 182 160 198 136" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 224 182 Q 210 156 226 130" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 252 184 Q 238 160 254 136" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Directional heat flow arrow -->
      <line x1="336" y1="256" x2="466" y2="256" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="9 7"/>
      <polygon points="482,256 454,240 454,272" fill="{pal["accent"]}"/>
      <!-- Right cool still cup -->
      <g opacity="0.64">
        <path d="M 520 216 L 636 216 L 622 312 Q 618 326 600 326 L 556 326 Q 538 326 534 312 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <path d="M 634 232 Q 668 232 668 256 Q 668 280 630 280" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      </g>
      <!-- Long unidirectional arrow of time below -->
      <line x1="120" y1="388" x2="664" y2="388" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="682,388 656,374 656,402" fill="{pal["cream"]}"/>
    ''')


def _s152_07(pal: dict) -> str:
    """We are nature: human silhouette nested inside tree canopy dissolving into atom rings & stars."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Atomic orbital rings uniting figure, tree, and cosmos -->
      <ellipse cx="400" cy="212" rx="188" ry="64" transform="rotate(-24 400 212)" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.58"/>
      <ellipse cx="400" cy="212" rx="188" ry="64" transform="rotate(24 400 212)" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      {halo(400, 198, 132, pal["accent"], 0.35, 0.12)}
      <!-- Stylized branching tree canopy surrounding figure -->
      <rect x="388" y="294" width="24" height="82" rx="6" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="332" cy="206" r="56" fill="{pal["shadow"]}" stroke="{pal["accent_soft"]}" stroke-width="3"/>
      <circle cx="468" cy="206" r="56" fill="{pal["shadow"]}" stroke="{pal["accent_soft"]}" stroke-width="3"/>
      <circle cx="400" cy="148" r="68" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Glowing figure emerging as part of nature -->
      {figure(400, 178, pal["accent"], 0.78)}
      <!-- Stars of the same atoms -->
      {star4(236, 128, 14, pal["cream"])}
      {star4(568, 132, 16, pal["accent"])}
      {star4(548, 286, 11, pal["cream"])}
      {star4(252, 290, 10, pal["accent_soft"])}
    ''')


# ---------------------------------------------------------------------------
# Book 162 — On Writing (Stephen King) — 7 scenes
# ---------------------------------------------------------------------------

def _s162_01(pal: dict) -> str:
    """Carrie in the trash can: discarded crumpled pages with one radiant sheet rescued upward."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Wire-mesh wastebasket -->
      <polygon points="318,226 482,226 458,376 342,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="358" y1="226" x2="368" y2="376" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <line x1="400" y1="226" x2="400" y2="376" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <line x1="442" y1="226" x2="432" y2="376" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <line x1="328" y1="286" x2="472" y2="286" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
      <line x1="336" y1="332" x2="464" y2="332" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
      <!-- Crumpled pages peeking out -->
      <circle cx="364" cy="218" r="24" fill="{pal["muted"]}" opacity="0.72"/>
      <circle cx="436" cy="222" r="22" fill="{pal["muted"]}" opacity="0.62"/>
      <!-- One glowing rescued manuscript page rising upward -->
      <path d="M 400 226 Q 400 176 400 132" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      {halo(400, 118, 92, pal["accent"], 0.52, 0.18)}
      <g transform="translate(400, 122) rotate(-8)">
        <rect x="-46" y="-58" width="92" height="116" rx="6" fill="{pal["cream"]}"/>
        <line x1="-28" y1="-32" x2="28" y2="-32" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-28" y1="-8" x2="22" y2="-8" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
        <line x1="-28" y1="14" x2="28" y2="14" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
        <line x1="-28" y1="36" x2="14" y2="36" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
      </g>
      {star4(302, 88, 12, pal["accent"])}
      {star4(504, 104, 14, pal["cream"])}
    ''')


def _s162_02(pal: dict) -> str:
    """The writer's toolbox: open sturdy chest stocked with pen nib, notebook, wrench, compass."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Handle arched above open toolbox -->
      <path d="M 326 154 L 326 118 Q 400 84 474 118 L 474 154" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Upper shelf tray (vocabulary, grammar, style tools) -->
      <rect x="204" y="156" width="392" height="72" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Lower main chest -->
      <rect x="172" y="228" width="456" height="144" rx="14" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="372" y="228" width="56" height="28" rx="4" fill="{pal["accent"]}"/>
      <!-- Glowing tools neatly arranged inside upper tray -->
      <g transform="translate(274, 188) rotate(-22)">
        <polygon points="0,-24 12,8 0,20 -12,8" fill="{pal["accent"]}"/>
        <circle cx="0" cy="2" r="3" fill="{pal["shadow"]}"/>
      </g>
      <rect x="336" y="174" width="124" height="30" rx="6" fill="{pal["cream"]}"/>
      <line x1="352" y1="189" x2="444" y2="189" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
      <g transform="translate(524, 188)">
        <circle cx="0" cy="0" r="18" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
        <circle cx="0" cy="0" r="6" fill="{pal["cream"]}"/>
      </g>
      <!-- Subtle stacked books inside lower chest -->
      <rect x="218" y="286" width="144" height="22" rx="4" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="218" y="316" width="176" height="24" rx="4" fill="{pal["accent_soft"]}"/>
      <rect x="444" y="288" width="136" height="52" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
    ''')


def _s162_03(pal: dict) -> str:
    """Adverbs: road lined with crossed-out adverb tags vs stark slamming door with impact lines."""
    tags = "".join(
        f'<g transform="translate({x},{y})" opacity="0.62">'
        f'<rect x="-24" y="-12" width="48" height="24" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>'
        f'<line x1="-18" y1="-10" x2="18" y2="10" stroke="{pal["accent"]}" stroke-width="2.8"/>'
        f'</g>'
        for x, y in [(152, 266), (254, 214), (218, 316), (318, 178)]
    )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Receding road lined with crossed-out adverb tags -->
      <polygon points="84,368 292,152 346,152 292,368" fill="{pal["shadow"]}" opacity="0.65"/>
      {tags}
      <!-- Right: crisp slamming door with bold impact rays (show, don't tell) -->
      {halo(562, 224, 118, pal["accent"], 0.45, 0.14)}
      <rect x="478" y="92" width="166" height="276" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="484,98 614,126 614,344 484,362" fill="{pal["cream"]}"/>
      <circle cx="592" cy="242" r="9" fill="{pal["accent"]}"/>
      <!-- Stark impact lines radiating from closed edge -->
      <line x1="654" y1="168" x2="704" y2="138" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="658" y1="224" x2="718" y2="224" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="654" y1="282" x2="704" y2="312" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
    ''')


def _s162_04(pal: dict) -> str:
    """Read a lot, write a lot: towering book stack balancing a pen tracing rhythmic daily waves."""
    books = "".join(
        f'<rect x="{126 + dx}" y="{342 - i * 32}" width="{w}" height="24" rx="5" '
        f'fill="{pal["accent"] if i in (2, 5) else pal["cream"]}" opacity="{0.92 if i % 2 == 0 else 0.7}"/>'
        for i, (dx, w) in enumerate([(0, 178), (16, 152), (6, 168), (22, 140), (10, 164), (26, 134), (14, 156)])
    )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- Left: tall cozy stack of books -->
      {books}
      <!-- Right: fountain pen drawing smooth daily rhythm lines -->
      {halo(592, 186, 112, pal["accent"], 0.38, 0.14)}
      <path d="M 454 316 Q 494 268 534 316 T 614 316 T 694 316" fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
      <path d="M 454 274 Q 494 226 534 274 T 614 274" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <!-- Minimalist angled fountain pen -->
      <g transform="translate(618, 266) rotate(-42)">
        <polygon points="0,0 32,-14 32,14" fill="{pal["cream"]}"/>
        <rect x="32" y="-14" width="128" height="28" rx="6" fill="{pal["accent"]}"/>
        <rect x="160" y="-14" width="22" height="28" rx="4" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s162_05(pal: dict) -> str:
    """Closed door (first draft alone) vs open door (second draft welcoming readers)."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Closed solid door in quiet focus -->
      <rect x="148" y="102" width="144" height="270" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="172" y="132" width="96" height="88" rx="4" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="172" y="242" width="96" height="94" rx="4" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="264" cy="232" r="8" fill="{pal["cream"]}"/>
      {halo(220, 74, 34, pal["muted"], 0.35, 0.14)}
      <!-- RIGHT: Open sunlit doorway pouring warm beams -->
      <polygon points="524,102 668,102 744,372 472,372" fill="{pal["accent"]}" opacity="0.16"/>
      <rect x="524" y="102" width="144" height="270" rx="8" fill="{pal["accent_soft"]}" opacity="0.32" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="524,102 586,128 586,348 524,372" fill="{pal["cream"]}"/>
      <circle cx="570" cy="234" r="6" fill="{pal["shadow"]}"/>
      {checkmark(626, 224, 24, pal["accent"], pal["cream"])}
      {star4(626, 152, 12, pal["cream"])}
    ''')


def _s162_06(pal: dict) -> str:
    """Minus ten percent: scissors snipping away excess vertical edge, tightening the page."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Crisp remaining 90% page -->
      <rect x="206" y="76" width="292" height="284" rx="10" fill="{pal["cream"]}"/>
      <line x1="242" y1="128" x2="462" y2="128" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="242" y1="168" x2="452" y2="168" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.5"/>
      <line x1="242" y1="202" x2="442" y2="202" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.5"/>
      <line x1="242" y1="236" x2="458" y2="236" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.5"/>
      <line x1="242" y1="270" x2="412" y2="270" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.5"/>
      <!-- Dashed vertical cut line -->
      <line x1="518" y1="54" x2="518" y2="386" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 7"/>
      <!-- Snipped 10% excess strip falling away tilted -->
      <g transform="translate(566, 232) rotate(12)" opacity="0.52">
        <rect x="-24" y="-138" width="48" height="276" rx="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Minimalist scissors at cut line -->
      <g transform="translate(518, 92)">
        <circle cx="-18" cy="-16" r="14" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
        <circle cx="18" cy="-16" r="14" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
        <line x1="-10" y1="-4" x2="10" y2="34" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="10" y1="-4" x2="-10" y2="34" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Forward speed arrow lines left -->
      <line x1="126" y1="186" x2="180" y2="186" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="146" y1="224" x2="180" y2="224" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s162_07(pal: dict) -> str:
    """Writing after the accident: quiet road behind, glowing open notebook sprouting healing life."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Distant calm horizon line -->
      <line x1="80" y1="242" x2="720" y2="242" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.3"/>
      <!-- Leaning simple cane/crutch silhouette on left -->
      <line x1="166" y1="344" x2="218" y2="146" stroke="{pal["muted"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 198 144 Q 218 124 238 144" fill="none" stroke="{pal["muted"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Radiant open notebook healing center -->
      {halo(448, 258, 128, pal["accent"], 0.48, 0.16)}
      <path d="M 326 278 Q 388 258 448 286 Q 508 258 570 278 L 570 342 Q 508 324 448 348 Q 388 324 326 342 Z"
            fill="{pal["cream"]}"/>
      <line x1="448" y1="286" x2="448" y2="348" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- Living sprout rising straight from the written lines -->
      <line x1="448" y1="286" x2="448" y2="152" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <ellipse cx="414" cy="212" rx="28" ry="14" transform="rotate(-30 414 212)" fill="{pal["accent"]}"/>
      <ellipse cx="482" cy="186" rx="28" ry="14" transform="rotate(30 482 186)" fill="{pal["accent"]}"/>
      <circle cx="448" cy="144" r="14" fill="{pal["cream"]}"/>
      {star4(548, 128, 12, pal["accent"])}
      {star4(348, 146, 10, pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# Book 172 — Autobiografia (Benjamin Franklin) — 7 scenes
# ---------------------------------------------------------------------------

def _s172_01(pal: dict) -> str:
    """The 13 virtues ledger: 13 rows x 7 columns showing black dots fading toward bright clean days."""
    rows = []
    for r in range(13):
        y = 74 + r * 24
        rows.append(f'<line x1="186" y1="{y}" x2="614" y2="{y}" stroke="{pal["shadow"]}" stroke-width="1.2" opacity="0.24"/>')
        for c in range(7):
            cx = 216 + c * 61
            if (r + c) % 4 == 0 and c < 4:
                rows.append(f'<circle cx="{cx}" cy="{y + 12}" r="4.2" fill="{pal["shadow"]}" opacity="0.72"/>')
            elif c == 6 and r in (0, 2, 5, 8, 11):
                rows.append(f'<circle cx="{cx}" cy="{y + 12}" r="4.5" fill="{pal["accent"]}"/>')
    cols = "".join(
        f'<line x1="{186 + c * 61}" y1="74" x2="{186 + c * 61}" y2="386" stroke="{pal["shadow"]}" stroke-width="1.2" opacity="0.22"/>'
        for c in range(8)
    )
    return wrap_svg(f'''
      {floor_band(pal, 398)}
      <!-- Open bound ledger book -->
      <rect x="164" y="54" width="472" height="352" rx="14" fill="{pal["cream"]}"/>
      <rect x="186" y="74" width="428" height="312" rx="6" fill="none" stroke="{pal["accent"]}" stroke-width="2.5"/>
      {cols}
      {"".join(rows)}
      <!-- Highlighted active week column -->
      <rect x="552" y="70" width="61" height="320" rx="4" fill="{pal["accent"]}" opacity="0.16"/>
      {halo(644, 116, 42, pal["accent"], 0.45, 0.14)}
      <circle cx="644" cy="116" r="14" fill="{pal["accent"]}"/>
    ''')


def _s172_02(pal: dict) -> str:
    """Two loaves under his arms: young Franklin walking past smiling doorway in Philadelphia."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Cobblestone hint ellipses -->
      <ellipse cx="224" cy="396" rx="34" ry="8" fill="{pal["muted"]}" opacity="0.28"/>
      <ellipse cx="378" cy="404" rx="42" ry="9" fill="{pal["muted"]}" opacity="0.28"/>
      <!-- Right colonial doorway with warm laughing silhouette -->
      <rect x="518" y="106" width="166" height="260" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 544 366 L 544 176 A 57 57 0 0 1 658 176 L 658 366 Z" fill="{pal["accent"]}" opacity="0.24"/>
      {figure(601, 198, pal["cream"], 0.72)}
      <!-- Young traveler walking left-to-center with big golden bread loaves -->
      {figure(298, 152, pal["cream"], 0.92)}
      {halo(248, 224, 38, pal["accent"], 0.45, 0.16)}
      <ellipse cx="242" cy="224" rx="34" ry="18" transform="rotate(-18 242 224)" fill="{pal["accent"]}"/>
      <ellipse cx="354" cy="224" rx="34" ry="18" transform="rotate(18 354 224)" fill="{pal["accent"]}"/>
      <ellipse cx="298" cy="186" rx="22" ry="11" fill="{pal["accent_soft"]}"/>
    ''')


def _s172_03(pal: dict) -> str:
    """Learning to write: original Spectator article -> notes loop -> fresh rewritten comparison."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Left: original printed Spectator sheet -->
      <g transform="translate(116, 108)">
        <rect x="0" y="0" width="176" height="228" rx="10" fill="{pal["cream"]}"/>
        <line x1="28" y1="42" x2="148" y2="42" stroke="{pal["shadow"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="28" y1="78" x2="140" y2="78" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
        <line x1="28" y1="106" x2="148" y2="106" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
        <line x1="28" y1="134" x2="132" y2="134" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
        <line x1="28" y1="162" x2="148" y2="162" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
      </g>
      <!-- Center looping revision arrows -->
      <path d="M 318 176 Q 400 112 482 176" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="7 6"/>
      <polygon points="494,186 472,184 484,166" fill="{pal["accent"]}"/>
      <path d="M 482 268 Q 400 332 318 268" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 7" opacity="0.65"/>
      <circle cx="400" cy="222" r="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {star4(400, 222, 12, pal["accent"])}
      <!-- Right: rewritten draft with glowing corrections -->
      <g transform="translate(508, 108)">
        <rect x="0" y="0" width="176" height="228" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <line x1="28" y1="42" x2="148" y2="42" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="28" y1="78" x2="140" y2="78" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
        <line x1="28" y1="106" x2="148" y2="106" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
        <line x1="28" y1="134" x2="128" y2="134" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
        {checkmark(136, 178, 18, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s172_04(pal: dict) -> str:
    """The Junto club: round table network radiating upward into civic library pediment."""
    pts = []
    for i in range(6):
        ang = math.radians(i * 60 - 90)
        pts.append((400 + 132 * math.cos(ang), 258 + 78 * math.sin(ang)))
    spokes = "".join(
        f'<line x1="400" y1="258" x2="{px:.1f}" y2="{py:.1f}" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.58"/>'
        for px, py in pts
    )
    seats = "".join(
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="18" fill="{pal["cream"]}"/>'
        for px, py in pts
    )
    return wrap_svg(f'''
      <!-- Distant civic library pediment emerging from the Junto -->
      <polygon points="274,114 400,52 526,114" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.72"/>
      <line x1="400" y1="114" x2="400" y2="198" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="5 7" opacity="0.55"/>
      <!-- Warm round wooden table -->
      <ellipse cx="400" cy="258" rx="164" ry="96" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      {halo(400, 258, 62, pal["accent"], 0.5, 0.2)}
      {spokes}
      {seats}
      <circle cx="400" cy="258" r="22" fill="{pal["accent"]}"/>
      {star4(400, 258, 12, pal["cream"])}
    ''')


def _s172_05(pal: dict) -> str:
    """The borrowed book: glowing rare volume bridging a rival into a warm friend."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Two figures connected by a graceful borrowing arc -->
      {figure(192, 158, pal["cream"], 0.9)}
      {figure(608, 158, pal["accent"], 0.9)}
      <!-- Graceful dotted bridge arc -->
      <path d="M 244 212 Q 400 112 556 212" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 7"/>
      <path d="M 556 286 Q 400 356 244 286" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.6"/>
      <!-- Glowing rare ribboned book at zenith -->
      {halo(400, 174, 82, pal["accent"], 0.5, 0.18)}
      <rect x="358" y="128" width="84" height="96" rx="8" fill="{pal["cream"]}"/>
      <rect x="358" y="128" width="18" height="96" rx="4" fill="{pal["accent"]}"/>
      <line x1="392" y1="158" x2="424" y2="158" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
      <line x1="392" y1="178" x2="418" y2="178" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
      <polygon points="416,224 416,252 426,244 436,252 436,224" fill="{pal["accent"]}"/>
    ''')


def _s172_06(pal: dict) -> str:
    """Less certain words: sharp harsh wedge bouncing off wall vs gentle waves welcomed in."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- Left: harsh angular megaphone shards deflected by wall -->
      <polygon points="94,196 184,158 184,268 94,232" fill="{pal["muted"]}" opacity="0.72"/>
      <polygon points="204,198 256,162 246,212 276,228 214,252" fill="{pal["muted"]}" opacity="0.45"/>
      <line x1="308" y1="112" x2="308" y2="332" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.7"/>
      <!-- Right: soft curved waves gliding smoothly into receptive glowing circles -->
      {halo(644, 214, 72, pal["accent"], 0.45, 0.16)}
      <path d="M 464 214 Q 492 178 520 214 T 576 214" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 464 252 Q 492 222 520 252 T 576 252" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>
      <circle cx="644" cy="214" r="38" fill="{pal["accent"]}"/>
      <circle cx="644" cy="214" r="18" fill="{pal["cream"]}"/>
    ''')


def _s172_07(pal: dict) -> str:
    """The fish and reason: large fish containing a smaller fish beside tilted reasoning scale."""
    return wrap_svg(f'''
      <!-- Rolling sea horizon -->
      <rect x="0" y="294" width="800" height="156" fill="{pal["shadow"]}" opacity="0.62"/>
      <path d="M 0 294 Q 100 282 200 294 T 400 294 T 600 294 T 800 294" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <!-- Left: giant translucent fish holding a smaller fish inside -->
      {halo(320, 188, 128, pal["accent"], 0.35, 0.12)}
      <g transform="translate(320, 188)">
        <path d="M 118 0 Q 34 -74 -68 0 Q 34 74 118 0 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <polygon points="-64,0 -118,-42 -118,42" fill="{pal["cream"]}" opacity="0.88"/>
        <circle cx="78" cy="-16" r="7" fill="{pal["cream"]}"/>
        <!-- Smaller fish nested inside -->
        <path d="M 38 4 Q 4 -22 -30 4 Q 4 30 38 4 Z" fill="{pal["accent"]}"/>
        <polygon points="-28,4 -50,-14 -50,22" fill="{pal["accent"]}"/>
        <circle cx="22" cy="-2" r="3.5" fill="{pal["shadow"]}"/>
      </g>
      <!-- Right: subtly tilted reasoning balance scale -->
      <g transform="translate(616, 294)">
        <rect x="-6" y="-138" width="12" height="138" fill="{pal["cream"]}" opacity="0.8"/>
        <rect x="-38" y="-6" width="76" height="12" rx="4" fill="{pal["cream"]}"/>
        <line x1="-68" y1="-102" x2="68" y2="-134" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="-68" cy="-84" r="14" fill="{pal["muted"]}"/>
        <circle cx="68" cy="-116" r="18" fill="{pal["accent"]}"/>
      </g>
    ''')


SCENES_BY_BOOK = {
    84: [
        _s084_01, _s084_02, _s084_03, _s084_04, _s084_05, _s084_06,
        _s084_07, _s084_08, _s084_09, _s084_10, _s084_11, _s084_12,
    ],
    132: [
        _s132_01, _s132_02, _s132_03, _s132_04, _s132_05, _s132_06, _s132_07,
    ],
    142: [
        _s142_01, _s142_02, _s142_03, _s142_04, _s142_05, _s142_06, _s142_07,
    ],
    152: [
        _s152_01, _s152_02, _s152_03, _s152_04, _s152_05, _s152_06, _s152_07,
    ],
    162: [
        _s162_01, _s162_02, _s162_03, _s162_04, _s162_05, _s162_06, _s162_07,
    ],
    172: [
        _s172_01, _s172_02, _s172_03, _s172_04, _s172_05, _s172_06, _s172_07,
    ],
}
