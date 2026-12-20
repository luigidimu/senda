"""Bespoke editorial 16:9 SVG story scenes for batch5_j (51 scenes across 7 books).

Books:
- 20:  L'arte di amare (Erich Fromm) — 7 scenes
- 69:  So Good They Can't Ignore You (Cal Newport) — 9 scenes
- 108: $100M Offers (Alex Hormozi) — 7 scenes
- 127: In difesa del cibo (Michael Pollan) — 7 scenes
- 146: Principi per affrontare il nuovo ordine mondiale (Ray Dalio) — 7 scenes
- 160: L'informazione (James Gleick) — 7 scenes
- 180: Greenlights (Matthew McConaughey) — 7 scenes
"""

import math

from .base import (
    derive_palette,
    wrap_svg,
    floor_band,
    split_divider,
    halo,
    figure,
    gear,
    jar,
    checkmark,
    star4,
)


def _heart_path(cx: float, cy: float, s: float = 1.0) -> str:
    return (
        f"M {cx:.1f} {cy + 26 * s:.1f} "
        f"C {cx - 38 * s:.1f} {cy:.1f} {cx - 40 * s:.1f} {cy - 30 * s:.1f} {cx - 16 * s:.1f} {cy - 34 * s:.1f} "
        f"C {cx - 5 * s:.1f} {cy - 36 * s:.1f} {cx - 1 * s:.1f} {cy - 26 * s:.1f} {cx:.1f} {cy - 20 * s:.1f} "
        f"C {cx + 1 * s:.1f} {cy - 26 * s:.1f} {cx + 5 * s:.1f} {cy - 36 * s:.1f} {cx + 16 * s:.1f} {cy - 34 * s:.1f} "
        f"C {cx + 40 * s:.1f} {cy - 30 * s:.1f} {cx + 38 * s:.1f} {cy:.1f} {cx:.1f} {cy + 26 * s:.1f} Z"
    )


def _leaf(cx: float, cy: float, rx: float, ry: float, rot: float, col: str, vein_col: str = "") -> str:
    v = (
        f'<line x1="{cx - rx * 0.7:.1f}" y1="{cy:.1f}" x2="{cx + rx * 0.7:.1f}" y2="{cy:.1f}" '
        f'stroke="{vein_col}" stroke-width="1.6" opacity="0.5"/>'
        if vein_col
        else ""
    )
    return (
        f'<g transform="rotate({rot} {cx:.1f} {cy:.1f})">'
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{col}"/>'
        f"{v}</g>"
    )


def _diamond(cx: float, cy: float, rx: float, ry: float, col: str) -> str:
    return (
        f'<polygon points="{cx:.1f},{cy - ry:.1f} {cx + rx:.1f},{cy:.1f} '
        f'{cx:.1f},{cy + ry:.1f} {cx - rx:.1f},{cy:.1f}" fill="{col}"/>'
    )


# ==============================================================================
# BOOK 20: L'arte di amare (Erich Fromm) — 7 scenes
# ==============================================================================


def _s020_01(pal: dict) -> str:
    """Piano keys & floating musical spark vs daily metronome practice."""
    white_keys = "".join(
        f'<rect x="{132 + i * 54}" y="220" width="48" height="128" rx="6" '
        f'fill="{pal["accent"] if i == 5 else pal["cream"]}" '
        f'stroke="{pal["shadow"]}" stroke-width="2.5"/>'
        for i in range(10)
    )
    black_positions = [0, 1, 3, 4, 5, 7, 8]
    black_keys = "".join(
        f'<rect x="{162 + i * 54}" y="220" width="32" height="78" rx="4" '
        f'fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>'
        for i in black_positions
    )
    notes = (
        f'<g fill="{pal["accent"]}">'
        f'<ellipse cx="290" cy="148" rx="11" ry="8" transform="rotate(-18 290 148)"/>'
        f'<rect x="299" y="100" width="4" height="48" rx="2"/>'
        f'<ellipse cx="352" cy="128" rx="11" ry="8" transform="rotate(-18 352 128)"/>'
        f'<rect x="361" y="80" width="4" height="48" rx="2"/>'
        f'<path d="M 299 102 L 365 82 L 365 94 L 299 114 Z"/>'
        f'</g>'
        f'<g fill="{pal["cream"]}" opacity="0.82">'
        f'<ellipse cx="478" cy="116" rx="10" ry="7" transform="rotate(-18 478 116)"/>'
        f'<rect x="486" y="72" width="3.5" height="44" rx="2"/>'
        f'<path d="M 488 72 Q 512 80 506 102 Q 500 88 488 84 Z"/>'
        f'</g>'
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 168, 128, pal["accent"], 0.34, 0.12)}
      <!-- Subtle curved staff lines -->
      <path d="M 88 128 Q 280 86 480 120 T 712 96" fill="none" stroke="{pal["muted"]}" stroke-width="1.6" opacity="0.35"/>
      <path d="M 88 144 Q 280 102 480 136 T 712 112" fill="none" stroke="{pal["muted"]}" stroke-width="1.6" opacity="0.28"/>
      <path d="M 88 160 Q 280 118 480 152 T 712 128" fill="none" stroke="{pal["muted"]}" stroke-width="1.6" opacity="0.22"/>
      {notes}
      <!-- Piano cabinet frame -->
      <rect x="116" y="198" width="568" height="28" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="122" y="216" width="556" height="142" rx="8" fill="{pal["shadow"]}"/>
      {white_keys}
      {black_keys}
      <!-- Metronome on right side of top -->
      <g transform="translate(612, 198)">
        <polygon points="-28,0 28,0 14,-86 -14,-86" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="0" y1="-10" x2="22" y2="-74" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="14" cy="-50" r="7" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-10" r="4" fill="{pal["cream"]}"/>
      </g>
      {star4(426, 206, 12, pal["accent"])}
      {star4(236, 114, 9, pal["cream"])}
    ''')


def _s020_02(pal: dict) -> str:
    """Polishing self-portrait frame (left) vs sitting close listening warmly (right)."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Mirror / portrait chasing applause -->
      <g transform="translate(114, 92)" opacity="0.72">
        <rect x="0" y="0" width="172" height="218" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="18" y="18" width="136" height="150" rx="8" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <circle cx="86" cy="76" r="24" fill="{pal["muted"]}" opacity="0.7"/>
        <path d="M 46 168 Q 46 116 86 116 Q 126 116 126 168 Z" fill="{pal["muted"]}" opacity="0.6"/>
        <!-- Shiny camera sparkles -->
        {star4(150, 26, 12, pal["soft"])}
        {star4(24, 188, 9, pal["soft"])}
        <!-- Small floating hearts fading away -->
        <path d="{_heart_path(86, 248, 0.45)}" fill="{pal["muted"]}" opacity="0.5"/>
        <path d="{_heart_path(132, 238, 0.32)}" fill="{pal["muted"]}" opacity="0.35"/>
      </g>
      <!-- RIGHT: Two figures seated close, phone face down, warm shared glow -->
      <g transform="translate(420, 0)">
        {halo(180, 198, 122, pal["accent"], 0.4, 0.16)}
        <!-- Sofa silhouette -->
        <rect x="44" y="246" width="272" height="84" rx="22" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
        <rect x="26" y="266" width="38" height="88" rx="14" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="296" y="266" width="38" height="88" rx="14" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <!-- Left figure leaning gently -->
        <g transform="translate(132, 168)">
          <circle cx="0" cy="0" r="22" fill="{pal["cream"]}"/>
          <path d="M -26 98 L -22 44 Q -20 26 4 28 Q 26 30 28 52 L 26 98 Z" fill="{pal["cream"]}"/>
        </g>
        <!-- Right figure attentive -->
        <g transform="translate(228, 168)">
          <circle cx="0" cy="0" r="22" fill="{pal["accent"]}"/>
          <path d="M -26 98 L -28 52 Q -26 30 -4 28 Q 20 26 22 44 L 26 98 Z" fill="{pal["accent"]}"/>
        </g>
        <!-- Warm heart between them -->
        <path d="{_heart_path(180, 134, 0.72)}" fill="{pal["accent"]}"/>
        <!-- Listening sound wave arcs -->
        <path d="M 158 148 Q 180 166 202 148" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>
        <!-- Phone placed face down on small side table -->
        <rect x="136" y="340" width="88" height="10" rx="5" fill="{pal["muted"]}" opacity="0.6"/>
        <rect x="162" y="330" width="36" height="8" rx="3" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="1.5"/>
      </g>
    ''')


def _s020_03(pal: dict) -> str:
    """Giving multiplies: candle lighting another candle, expanding rings of warmth."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Expanding radiant ripples -->
      <circle cx="400" cy="182" r="176" fill="none" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="6 9" opacity="0.28"/>
      <circle cx="400" cy="182" r="126" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.32"/>
      {halo(292, 168, 86, pal["accent"], 0.45, 0.16)}
      {halo(508, 168, 86, pal["accent"], 0.45, 0.16)}
      <!-- Left candle (tilted slightly, giving flame) -->
      <g transform="translate(292, 368) rotate(14 0 -140)">
        <rect x="-26" y="-178" width="52" height="178" rx="8" fill="{pal["cream"]}"/>
        <rect x="-26" y="-178" width="16" height="178" rx="6" fill="{pal["soft"]}" opacity="0.45"/>
        <rect x="-3" y="-194" width="6" height="18" rx="2" fill="{pal["shadow"]}"/>
        <path d="M 0 -248 C -22 -218 -18 -192 0 -192 C 18 -192 22 -218 0 -248 Z" fill="{pal["accent"]}"/>
        <path d="M 0 -228 C -10 -212 -8 -198 0 -198 C 8 -198 10 -212 0 -228 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Right candle (receiving flame, glowing equally bright) -->
      <g transform="translate(508, 368) rotate(-14 0 -140)">
        <rect x="-26" y="-178" width="52" height="178" rx="8" fill="{pal["cream"]}"/>
        <rect x="10" y="-178" width="16" height="178" rx="6" fill="{pal["soft"]}" opacity="0.45"/>
        <rect x="-3" y="-194" width="6" height="18" rx="2" fill="{pal["shadow"]}"/>
        <path d="M 0 -248 C -22 -218 -18 -192 0 -192 C 18 -192 22 -218 0 -248 Z" fill="{pal["accent"]}"/>
        <path d="M 0 -228 C -10 -212 -8 -198 0 -198 C 8 -198 10 -212 0 -228 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Shared bright flame bridge at center -->
      <path d="M 400 94 C 378 128 380 156 400 156 C 420 156 422 128 400 94 Z" fill="{pal["accent"]}"/>
      <circle cx="400" cy="134" r="10" fill="{pal["cream"]}"/>
      <!-- Small outward sparkle stars -->
      {star4(178, 128, 12, pal["cream"])}
      {star4(622, 128, 12, pal["cream"])}
      {star4(400, 62, 14, pal["accent"])}
      {star4(212, 232, 8, pal["accent_soft"])}
      {star4(588, 232, 8, pal["accent_soft"])}
    ''')


def _s020_04(pal: dict) -> str:
    """Four elements of love: watering can nourishing a distinct rose in its pot."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle quadrant backdrop circle -->
      {halo(400, 206, 152, pal["accent"], 0.25, 0.10)}
      <!-- Four orbiting dot pillars representing care, responsibility, knowledge, respect -->
      <circle cx="152" cy="158" r="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <circle cx="152" cy="158" r="8" fill="{pal["accent"]}"/>
      <circle cx="152" cy="272" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="152" cy="272" r="8" fill="{pal["cream"]}"/>
      <circle cx="648" cy="158" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="648" cy="158" r="8" fill="{pal["cream"]}"/>
      <circle cx="648" cy="272" r="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <circle cx="648" cy="272" r="8" fill="{pal["accent"]}"/>
      <line x1="176" y1="158" x2="296" y2="196" stroke="{pal["muted"]}" stroke-width="1.6" stroke-dasharray="4 6" opacity="0.5"/>
      <line x1="176" y1="272" x2="316" y2="296" stroke="{pal["muted"]}" stroke-width="1.6" stroke-dasharray="4 6" opacity="0.5"/>
      <line x1="624" y1="158" x2="504" y2="196" stroke="{pal["muted"]}" stroke-width="1.6" stroke-dasharray="4 6" opacity="0.5"/>
      <line x1="624" y1="272" x2="484" y2="296" stroke="{pal["muted"]}" stroke-width="1.6" stroke-dasharray="4 6" opacity="0.5"/>
      <!-- Terracotta-style pot -->
      <polygon points="338,292 462,292 444,372 356,372" fill="{pal["accent"]}" opacity="0.9"/>
      <rect x="328" y="276" width="144" height="22" rx="6" fill="{pal["cream"]}"/>
      <!-- Growing rose stem & leaves -->
      <path d="M 400 276 Q 396 218 400 162" fill="none" stroke="{pal["cream"]}" stroke-width="5.5" stroke-linecap="round"/>
      {_leaf(366, 232, 26, 12, -26, pal["soft"], pal["cream"])}
      {_leaf(434, 212, 26, 12, 24, pal["soft"], pal["cream"])}
      <!-- Layered rose blossom -->
      <circle cx="400" cy="144" r="36" fill="{pal["accent"]}"/>
      <path d="M 374 138 Q 400 106 426 138 Q 400 168 374 138 Z" fill="{pal["accent_soft"]}"/>
      <circle cx="400" cy="142" r="16" fill="{pal["cream"]}"/>
      <circle cx="400" cy="142" r="8" fill="{pal["accent"]}"/>
      <!-- Watering can tilting from upper left -->
      <g transform="translate(232, 86) rotate(22)">
        <rect x="-34" y="-24" width="68" height="48" rx="10" fill="{pal["cream"]}"/>
        <path d="M -34 -16 Q -62 -16 -62 6 Q -62 24 -34 20" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="34,0 74,-18 78,-4 34,14" fill="{pal["cream"]}"/>
        <ellipse cx="78" cy="-11" rx="6" ry="12" transform="rotate(-18 78 -11)" fill="{pal["accent"]}"/>
      </g>
      <!-- Water droplets -->
      <circle cx="322" cy="116" r="5" fill="{pal["accent"]}"/>
      <circle cx="342" cy="138" r="4.5" fill="{pal["accent_soft"]}"/>
      <circle cx="332" cy="158" r="4" fill="{pal["cream"]}" opacity="0.8"/>
      <circle cx="354" cy="176" r="3.5" fill="{pal["accent"]}" opacity="0.75"/>
    ''')


def _s020_05(pal: dict) -> str:
    """Two trees with distinct deep roots whose canopies gently overlap in freedom."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Underground roots (left tree) -->
      <g stroke="{pal["cream"]}" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="0.65">
        <path d="M 272 344 Q 246 376 202 396"/>
        <path d="M 272 344 Q 272 384 260 408"/>
        <path d="M 272 344 Q 300 374 334 398"/>
      </g>
      <!-- Underground roots (right tree) -->
      <g stroke="{pal["accent"]}" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="0.72">
        <path d="M 528 344 Q 500 374 466 398"/>
        <path d="M 528 344 Q 528 384 540 408"/>
        <path d="M 528 344 Q 554 376 598 396"/>
      </g>
      <!-- Left trunk & canopy -->
      <rect x="256" y="198" width="32" height="148" rx="6" fill="{pal["cream"]}" opacity="0.92"/>
      <circle cx="272" cy="166" r="88" fill="{pal["soft"]}" opacity="0.55"/>
      <circle cx="242" cy="158" r="64" fill="{pal["cream"]}" opacity="0.85"/>
      <!-- Right trunk & canopy -->
      <rect x="512" y="198" width="32" height="148" rx="6" fill="{pal["accent"]}" opacity="0.92"/>
      <circle cx="528" cy="166" r="88" fill="{pal["accent_soft"]}" opacity="0.55"/>
      <circle cx="558" cy="158" r="64" fill="{pal["accent"]}" opacity="0.85"/>
      <!-- Shared luminous overlap halo between canopies -->
      {halo(400, 162, 62, pal["cream"], 0.45, 0.22)}
      <path d="{_heart_path(400, 166, 0.8)}" fill="{pal["cream"]}"/>
      <!-- Subtle dotted vertical axis showing preserved individuality -->
      <line x1="272" y1="68" x2="272" y2="344" stroke="{pal["shadow"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.28"/>
      <line x1="528" y1="68" x2="528" y2="344" stroke="{pal["shadow"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.28"/>
    ''')


def _s020_06(pal: dict) -> str:
    """Self-care fills the pitcher so it can effortlessly pour into another cup."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {halo(286, 206, 128, pal["accent"], 0.35, 0.14)}
      <!-- Source pitcher (left), brimming full -->
      <g transform="translate(274, 232) rotate(26)">
        <path d="M -54 -84 L 54 -84 L 68 78 Q 68 102 44 102 L -44 102 Q -68 102 -68 78 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Liquid inside pitcher -->
        <path d="M -52 -40 L 52 -40 L 63 78 Q 63 96 42 96 L -42 96 Q -63 96 -63 78 Z"
              fill="{pal["accent"]}" opacity="0.88"/>
        <!-- Handle -->
        <path d="M -58 -54 Q -104 -54 -104 2 Q -104 54 -62 54" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <!-- Spout lip -->
        <polygon points="52,-84 82,-96 58,-54" fill="{pal["cream"]}"/>
      </g>
      <!-- Pouring graceful stream -->
      <path d="M 382 184 Q 454 188 478 276" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <path d="M 384 186 Q 452 190 474 276" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.7"/>
      <!-- Receiving cup (right) filling up -->
      <g transform="translate(492, 266)">
        <path d="M -52 0 L 52 0 L 42 94 Q 40 106 24 106 L -24 106 Q -40 106 -42 94 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <path d="M -45 34 L 45 34 L 38 92 Q 36 100 22 100 L -22 100 Q -36 100 -38 92 Z"
              fill="{pal["accent"]}" opacity="0.9"/>
        <path d="M 48 22 Q 82 22 82 48 Q 82 72 44 72" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <circle cx="-12" cy="14" r="5" fill="{pal["accent"]}"/>
        <circle cx="8" cy="22" r="4" fill="{pal["cream"]}" opacity="0.8"/>
      </g>
      <!-- Sparkles over brimming source -->
      {star4(236, 98, 12, pal["accent"])}
      {star4(328, 84, 9, pal["cream"])}
      {star4(582, 224, 10, pal["accent_soft"])}
    ''')


def _s020_07(pal: dict) -> str:
    """Two people distracted by glowing phones and TV vs quiet concentric focus."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Distracted couple scrolling screens under TV glow -->
      <g transform="translate(88, 72)" opacity="0.74">
        <!-- Dim TV screen above -->
        <rect x="46" y="0" width="132" height="72" rx="8" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="70" y1="24" x2="154" y2="24" stroke="{pal["muted"]}" stroke-width="4" opacity="0.6"/>
        <line x1="70" y1="44" x2="132" y2="44" stroke="{pal["muted"]}" stroke-width="4" opacity="0.45"/>
        <!-- Sofa -->
        <rect x="0" y="182" width="224" height="78" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Figure A facing left -->
        <circle cx="62" cy="142" r="19" fill="{pal["muted"]}"/>
        <rect x="42" y="168" width="40" height="58" rx="12" fill="{pal["muted"]}"/>
        <rect x="18" y="158" width="16" height="28" rx="3" fill="{pal["cream"]}" opacity="0.6"/>
        <!-- Figure B facing right -->
        <circle cx="162" cy="142" r="19" fill="{pal["muted"]}"/>
        <rect x="142" y="168" width="40" height="58" rx="12" fill="{pal["muted"]}"/>
        <rect x="190" y="158" width="16" height="28" rx="3" fill="{pal["cream"]}" opacity="0.6"/>
        <!-- Cold broken barrier line between them -->
        <line x1="112" y1="118" x2="112" y2="226" stroke="{pal["soft"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.6"/>
      </g>
      <!-- RIGHT: Quiet disciplined presence — stacked stones & glowing focus ring -->
      <g transform="translate(600, 214)">
        {halo(0, -18, 128, pal["accent"], 0.42, 0.14)}
        <circle cx="0" cy="-18" r="88" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="5 7" opacity="0.45"/>
        <!-- Balanced cairn of stones -->
        <ellipse cx="0" cy="116" rx="72" ry="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <ellipse cx="0" cy="76" rx="54" ry="18" fill="{pal["soft"]}"/>
        <ellipse cx="0" cy="40" rx="38" ry="15" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="8" rx="24" ry="12" fill="{pal["accent"]}"/>
        <!-- Glowing steady center sun/dot above stones -->
        <circle cx="0" cy="-42" r="20" fill="{pal["accent"]}"/>
        {star4(0, -42, 28, pal["cream"])}
      </g>
    ''')


# ==============================================================================
# BOOK 69: So Good They Can't Ignore You (Cal Newport) — 9 scenes
# ==============================================================================


def _s069_01(pal: dict) -> str:
    """Stalled staring at job boards vs climbing steps of mastery to spark passion."""
    steps = "".join(
        f'<rect x="{448 + i * 54}" y="{322 - i * 44}" width="54" height="{48 + i * 44}" rx="4" '
        f'fill="{pal["accent"] if i == 4 else pal["cream"]}" '
        f'opacity="{0.52 + i * 0.12:.2f}"/>'
        for i in range(5)
    )
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Stalled at wall of blank sticky cards -->
      <g transform="translate(80, 90)" opacity="0.72">
        <rect x="0" y="0" width="238" height="162" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="18" y="20" width="56" height="52" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="90" y="20" width="56" height="52" rx="4" fill="{pal["muted"]}" opacity="0.35"/>
        <rect x="162" y="20" width="56" height="52" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="18" y="88" width="56" height="52" rx="4" fill="{pal["muted"]}" opacity="0.35"/>
        <rect x="90" y="88" width="56" height="52" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="162" y="88" width="56" height="52" rx="4" fill="{pal["muted"]}" opacity="0.35"/>
        <!-- Small question glyph above board -->
        <path d="M 106 196 A 14 14 0 1 1 128 208 C 122 213 119 218 119 224" fill="none" stroke="{pal["soft"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="119" cy="236" r="3.5" fill="{pal["soft"]}"/>
      </g>
      <!-- RIGHT: Ascending mastery stairs leading to radiant spark -->
      {steps}
      {halo(692, 102, 58, pal["accent"], 0.45, 0.2)}
      {star4(692, 102, 34, pal["accent"])}
      <circle cx="692" cy="102" r="10" fill="{pal["cream"]}"/>
      <path d="M 466 300 Q 560 220 658 134" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.6"/>
    ''')


def _s069_02(pal: dict) -> str:
    """Craftsman workbench: focused chisel & polished violin/block shining brightly."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Workbench top -->
      <rect x="112" y="264" width="576" height="22" rx="6" fill="{pal["cream"]}"/>
      <rect x="158" y="286" width="24" height="86" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="618" y="286" width="24" height="86" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Hanging warm spotlight above masterpiece -->
      <line x1="400" y1="34" x2="400" y2="78" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="366,94 434,94 416,76 384,76" fill="{pal["accent"]}"/>
      <polygon points="366,94 434,94 560,264 240,264" fill="{pal["accent"]}" opacity="0.12"/>
      <!-- Crafted faceted gem / masterpiece on pedestal -->
      {halo(400, 198, 72, pal["accent"], 0.42, 0.16)}
      <polygon points="400,136 456,178 438,244 362,244 344,178" fill="{pal["accent"]}"/>
      <polygon points="400,136 426,184 400,244 374,184" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="342" y="244" width="116" height="20" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Left chisel / caliper tool -->
      <g transform="translate(212, 240) rotate(-14)">
        <rect x="-48" y="-10" width="66" height="20" rx="5" fill="{pal["cream"]}"/>
        <polygon points="18,-8 58,0 18,8" fill="{pal["accent_soft"]}"/>
      </g>
      <!-- Right mallet tool -->
      <g transform="translate(588, 232) rotate(18)">
        <rect x="-8" y="-44" width="16" height="72" rx="4" fill="{pal["cream"]}"/>
        <rect x="-26" y="-62" width="52" height="26" rx="6" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      </g>
      {star4(328, 148, 12, pal["cream"])}
      {star4(474, 152, 10, pal["accent"])}
    ''')


def _s069_03(pal: dict) -> str:
    """Career capital balance scale: rare gleaming gem outweighs stack of generic blocks."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Center fulcrum pillar -->
      <polygon points="400,192 430,376 370,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="192" r="14" fill="{pal["accent"]}"/>
      <!-- Tilted beam: right side heavier (lower) -->
      <g transform="translate(400, 192) rotate(11)">
        <rect x="-228" y="-8" width="456" height="16" rx="8" fill="{pal["cream"]}"/>
        <!-- Left pan (higher): interchangeable plain blocks -->
        <line x1="-196" y1="8" x2="-196" y2="66" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="-252" y="66" width="112" height="12" rx="5" fill="{pal["muted"]}"/>
        <rect x="-236" y="38" width="38" height="28" rx="4" fill="{pal["muted"]}" opacity="0.65"/>
        <rect x="-192" y="38" width="38" height="28" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="-214" y="10" width="38" height="28" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
        <!-- Right pan (lower): rare radiant diamond skill -->
        <line x1="196" y1="8" x2="196" y2="66" stroke="{pal["accent"]}" stroke-width="3"/>
        <rect x="140" y="66" width="112" height="12" rx="5" fill="{pal["accent"]}"/>
        <g transform="rotate(-11 196 22)">
          {halo(196, 18, 60, pal["accent"], 0.45, 0.2)}
          {_diamond(196, 18, 36, 46, pal["accent"])}
          {_diamond(196, 18, 16, 28, pal["cream"])}
        </g>
      </g>
      {star4(616, 134, 12, pal["cream"])}
    ''')


def _s069_04(pal: dict) -> str:
    """Flat repetitive treadmill loop vs steep deliberate-practice curve upward."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle chart grid -->
      <line x1="92" y1="336" x2="720" y2="336" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <line x1="92" y1="68" x2="92" y2="336" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      {"".join(f'<line x1="92" y1="{y}" x2="720" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 7" opacity="0.24"/>' for y in [120, 192, 264])}
      <!-- Flat comfort zone line (repetitive experience) -->
      <line x1="108" y1="268" x2="686" y2="268" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="10 8" stroke-linecap="round"/>
      <circle cx="686" cy="268" r="9" fill="{pal["muted"]}"/>
      <!-- Deliberate practice ascending zigzag curve -->
      <polyline points="108,268 206,282 302,226 398,236 496,158 588,166 686,88"
                fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="206" cy="282" r="8" fill="{pal["cream"]}"/>
      <circle cx="302" cy="226" r="8" fill="{pal["cream"]}"/>
      <circle cx="398" cy="236" r="8" fill="{pal["cream"]}"/>
      <circle cx="496" cy="158" r="8" fill="{pal["cream"]}"/>
      <circle cx="588" cy="166" r="8" fill="{pal["cream"]}"/>
      {halo(686, 88, 46, pal["accent"], 0.55, 0.22)}
      <circle cx="686" cy="88" r="14" fill="{pal["accent"]}"/>
      {checkmark(686, 88, 14, pal["accent"], pal["cream"])}
    ''')


def _s069_05(pal: dict) -> str:
    """Unlocked golden door & key earned by stacked foundation blocks."""
    blocks = "".join(
        f'<rect x="{120 + i * 74}" y="{322 - i * 32}" width="66" height="{48 + i * 32}" rx="6" '
        f'fill="{pal["soft"] if i < 2 else pal["cream"]}" opacity="{0.65 + i * 0.11:.2f}"/>'
        for i in range(4)
    )
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Foundation stairs of earned competence -->
      {blocks}
      <!-- Archway door on right elevated by earned capital -->
      <g transform="translate(514, 102)">
        {halo(88, 108, 128, pal["accent"], 0.36, 0.14)}
        <path d="M 16 268 L 16 86 A 72 72 0 0 1 160 86 L 160 268 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Open glowing door leaf swinging wide -->
        <path d="M 24 268 L 24 88 A 64 64 0 0 1 152 88 L 152 268 Z" fill="{pal["accent"]}" opacity="0.22"/>
        <polygon points="24,84 114,54 114,268 24,268" fill="{pal["accent"]}"/>
        <circle cx="96" cy="170" r="7" fill="{pal["cream"]}"/>
      </g>
      <!-- Key floating above stairs leading to doorway -->
      <g transform="translate(306, 134) rotate(-24)">
        <circle cx="0" cy="0" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="9"/>
        <rect x="20" y="-5" width="76" height="10" rx="4" fill="{pal["accent"]}"/>
        <rect x="68" y="5" width="9" height="18" rx="2" fill="{pal["accent"]}"/>
        <rect x="84" y="5" width="9" height="12" rx="2" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s069_06(pal: dict) -> str:
    """Reckless giant cliff leap vs series of small safe stepping stones lit up."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Faint huge risky arc overhead crossed out subtly -->
      <path d="M 122 256 Q 400 18 678 256" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 10" opacity="0.38"/>
      <!-- Left platform -->
      <rect x="64" y="256" width="118" height="120" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Right destination platform -->
      <rect x="618" y="206" width="118" height="170" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(676, 152, 52, pal["accent"], 0.45, 0.2)}
      {star4(676, 152, 26, pal["accent"])}
      <!-- Small illuminated stepping stones / experiments bridging the gap -->
      <ellipse cx="236" cy="276" rx="34" ry="14" fill="{pal["cream"]}"/>
      <ellipse cx="322" cy="248" rx="34" ry="14" fill="{pal["cream"]}"/>
      <ellipse cx="408" cy="264" rx="34" ry="14" fill="{pal["soft"]}"/>
      <ellipse cx="490" cy="228" rx="36" ry="15" fill="{pal["accent"]}"/>
      <ellipse cx="570" cy="212" rx="36" ry="15" fill="{pal["accent"]}"/>
      <!-- Small hops connecting stones -->
      <path d="M 176 256 Q 206 232 232 260" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 244 260 Q 280 218 318 232" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 332 234 Q 372 216 404 248" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 418 248 Q 452 204 486 212" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 500 212 Q 534 188 566 196" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s069_07(pal: dict) -> str:
    """Dead-end muted brick corridor with a clean turning arrow toward open light."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: cramped brick wall dead-end -->
      <g transform="translate(88, 96)">
        <rect x="0" y="0" width="234" height="276" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="0" y1="56" x2="234" y2="56" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="0" y1="112" x2="234" y2="112" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="0" y1="168" x2="234" y2="168" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="0" y1="224" x2="234" y2="224" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="117" y1="0" x2="117" y2="56" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="62" y1="56" x2="62" y2="112" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="176" y1="56" x2="176" y2="112" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="117" y1="112" x2="117" y2="168" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="62" y1="168" x2="62" y2="224" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="176" y1="168" x2="176" y2="224" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <!-- Stop bar icon -->
        <circle cx="117" cy="140" r="34" fill="{pal["bg_dark"]}" stroke="{pal["soft"]}" stroke-width="4"/>
        <line x1="94" y1="117" x2="140" y2="163" stroke="{pal["soft"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Curved bold turn-away arrow toward open horizon -->
      <path d="M 358 292 C 358 190 430 164 532 164" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <polygon points="562,164 516,136 516,192" fill="{pal["accent"]}"/>
      <!-- Open sunlit doorway horizon on right -->
      {halo(644, 184, 102, pal["accent"], 0.42, 0.16)}
      <circle cx="644" cy="184" r="46" fill="{pal["cream"]}"/>
      {star4(644, 184, 24, pal["accent"])}
    ''')


def _s069_08(pal: dict) -> str:
    """Empty applause bubbles (left) vs real coin dropping into jar (right)."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Hollow praise bubbles floating up & vanishing -->
      <g transform="translate(88, 108)" opacity="0.65">
        <rect x="20" y="96" width="112" height="58" rx="22" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 5"/>
        <rect x="116" y="20" width="96" height="48" rx="20" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 5"/>
        <circle cx="64" cy="186" r="16" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="152" cy="154" r="12" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="48" y1="125" x2="104" y2="125" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>
      </g>
      <!-- RIGHT: Real value jar catching solid glowing coins -->
      <g transform="translate(524, 198)">
        {halo(76, 86, 118, pal["accent"], 0.35, 0.14)}
        {jar(0, 0, 152, 168, pal["cream"], pal["shadow"], glow=True)}
        <!-- Stacked coins inside jar -->
        <ellipse cx="76" cy="142" rx="46" ry="12" fill="{pal["accent"]}"/>
        <ellipse cx="76" cy="122" rx="46" ry="12" fill="{pal["accent_soft"]}"/>
        <ellipse cx="76" cy="102" rx="46" ry="12" fill="{pal["accent"]}"/>
        <ellipse cx="76" cy="82" rx="46" ry="12" fill="{pal["cream"]}"/>
        <!-- Coin dropping from above into jar opening -->
        <circle cx="76" cy="-76" r="24" fill="{pal["accent"]}"/>
        <circle cx="76" cy="-76" r="16" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="76" y1="-44" x2="76" y2="-22" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="4 4"/>
        {checkmark(142, 14, 20, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s069_09(pal: dict) -> str:
    """Mountain peak above treeline revealing glowing horizon path invisible below."""
    return wrap_svg(f'''
      <!-- Distant dawn sun halo behind summit -->
      {halo(400, 118, 134, pal["accent"], 0.38, 0.16)}
      <circle cx="400" cy="118" r="56" fill="{pal["accent"]}"/>
      <!-- Back mountain ridges -->
      <polygon points="40,396 226,184 368,396" fill="{pal["shadow"]}"/>
      <polygon points="432,396 588,196 760,396" fill="{pal["shadow"]}"/>
      <!-- Main summit peak -->
      <polygon points="154,396 400,126 646,396" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Snow / illuminated cap -->
      <polygon points="400,126 346,186 376,180 400,202 424,180 454,186" fill="{pal["cream"]}"/>
      <!-- Dense treeline obscuring base -->
      <g fill="{pal["muted"]}" opacity="0.58">
        <polygon points="120,396 154,316 188,396"/>
        <polygon points="184,396 220,308 256,396"/>
        <polygon points="254,396 286,326 318,396"/>
        <polygon points="482,396 516,326 550,396"/>
        <polygon points="548,396 584,308 620,396"/>
        <polygon points="614,396 648,318 682,396"/>
      </g>
      <!-- Winding glowing trail from base to summit -->
      <path d="M 400 396 Q 348 344 422 298 T 384 218 L 400 162" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Small beacon flag at top -->
      <line x1="400" y1="126" x2="400" y2="76" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="400,76 444,92 400,108" fill="{pal["accent"]}"/>
    ''')


# ==============================================================================
# BOOK 108: $100M Offers (Alex Hormozi) — 7 scenes
# ==============================================================================


def _s108_01(pal: dict) -> str:
    """Visual value equation: glowing numerator rising above shrinking denominator."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 128, 126, pal["accent"], 0.36, 0.14)}
      <!-- Fraction bar -->
      <rect x="172" y="216" width="456" height="10" rx="5" fill="{pal["cream"]}"/>
      <!-- NUMERATOR LEFT: Big Dream Outcome star -->
      <g transform="translate(292, 134)">
        <circle cx="0" cy="0" r="56" fill="{pal["accent"]}"/>
        {star4(0, 0, 32, pal["cream"])}
        <!-- Up arrow -->
        <path d="M -78 24 L -78 -28" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="-78,-42 -90,-22 -66,-22" fill="{pal["cream"]}"/>
      </g>
      <!-- NUMERATOR RIGHT: High Likelihood checkmark -->
      <g transform="translate(508, 134)">
        {checkmark(0, 0, 52, pal["cream"], pal["shadow"])}
        <path d="M 78 24 L 78 -28" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="78,-42 66,-22 90,-22" fill="{pal["accent"]}"/>
      </g>
      <!-- DENOMINATOR LEFT: Shrinking hourglass (time delay) -->
      <g transform="translate(292, 298)" opacity="0.78">
        <polygon points="-24,-34 24,-34 0,0" fill="{pal["muted"]}"/>
        <polygon points="0,0 24,34 -24,34" fill="{pal["soft"]}"/>
        <rect x="-28" y="-38" width="56" height="8" rx="3" fill="{pal["cream"]}"/>
        <rect x="-28" y="30" width="56" height="8" rx="3" fill="{pal["cream"]}"/>
        <!-- Down arrow -->
        <path d="M -68 -24 L -68 24" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="-68,36 -78,18 -58,18" fill="{pal["soft"]}"/>
      </g>
      <!-- DENOMINATOR RIGHT: Shrinking heavy weight (effort) -->
      <g transform="translate(508, 298)" opacity="0.78">
        <circle cx="0" cy="-22" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <polygon points="-28,-8 28,-8 36,34 -36,34" fill="{pal["muted"]}"/>
        <path d="M 68 -24 L 68 24" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="68,36 58,18 78,18" fill="{pal["soft"]}"/>
      </g>
    ''')


def _s108_02(pal: dict) -> str:
    """Hungry crowd magnetized toward a single glowing beacon offer."""
    crowd = [
        (162, 168, 0.72), (126, 256, 0.8), (208, 290, 0.86),
        (258, 178, 0.75), (274, 258, 0.82), (318, 308, 0.88),
        (196, 118, 0.65),
    ]
    figs = "".join(figure(x, y - 56, pal["cream"] if i % 2 == 0 else pal["soft"], s, 0.92) for i, (x, y, s) in enumerate(crowd))
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Magnetic attraction arcs pulling toward beacon -->
      <path d="M 332 162 Q 452 132 548 188" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.65"/>
      <path d="M 332 238 Q 452 222 548 214" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 8" opacity="0.78"/>
      <path d="M 346 308 Q 458 292 548 240" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.65"/>
      {figs}
      <!-- Right: Glowing offer pedestal -->
      <g transform="translate(612, 214)">
        {halo(0, -18, 126, pal["accent"], 0.45, 0.18)}
        <rect x="-56" y="48" width="112" height="114" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-42" y="-56" width="84" height="96" rx="14" fill="{pal["accent"]}"/>
        {star4(0, -8, 28, pal["cream"])}
      </g>
    ''')


def _s108_03(pal: dict) -> str:
    """Row of identical dim gray boxes vs one elevated glowing bespoke package."""
    identical = "".join(
        f'<rect x="{84 + i * 112}" y="226" width="86" height="112" rx="10" '
        f'fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.65"/>'
        f'<line x1="{102 + i * 112}" y1="264" x2="{152 + i * 112}" y2="264" stroke="{pal["muted"]}" stroke-width="5" opacity="0.5"/>'
        f'<line x1="{102 + i * 112}" y1="286" x2="{142 + i * 112}" y2="286" stroke="{pal["muted"]}" stroke-width="5" opacity="0.35"/>'
        for i in range(4)
    )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {identical}
      <!-- Category of one: towering glowing bespoke offer box with crown star -->
      <g transform="translate(618, 210)">
        {halo(0, -18, 128, pal["accent"], 0.45, 0.18)}
        <rect x="-78" y="-82" width="156" height="236" rx="18" fill="{pal["accent"]}"/>
        <rect x="-60" y="-58" width="120" height="184" rx="10" fill="{pal["shadow"]}" opacity="0.24"/>
        <!-- Ribbon cross -->
        <rect x="-12" y="-82" width="24" height="236" fill="{pal["cream"]}" opacity="0.9"/>
        <rect x="-78" y="18" width="156" height="22" fill="{pal["cream"]}" opacity="0.9"/>
        <!-- Floating golden crest -->
        {star4(0, -118, 24, pal["cream"])}
        <circle cx="0" cy="-118" r="7" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s108_04(pal: dict) -> str:
    """Obstacle blocks along a path being solved and locked cleanly into a bundle."""
    obstacles = [
        (136, 134, pal["muted"]),
        (136, 224, pal["muted"]),
        (136, 314, pal["muted"]),
    ]
    rows = []
    for i, (cx, cy, c) in enumerate(obstacles):
        rows.append(
            f'<rect x="{cx - 42}" y="{cy - 26}" width="84" height="52" rx="8" fill="{pal["shadow"]}" stroke="{c}" stroke-width="3"/>'
            f'<line x1="{cx - 18}" y1="{cy - 12}" x2="{cx + 18}" y2="{cy + 12}" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="{cx + 18}" y1="{cy - 12}" x2="{cx - 18}" y2="{cy + 12}" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M {cx + 50} {cy} L 386 {cy}" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>'
            f'<polygon points="398,{cy} 380,{cy - 9} 380,{cy + 9}" fill="{pal["accent"]}"/>'
            f'<g transform="translate(454, {cy})">{checkmark(0, 0, 24, pal["accent"], pal["cream"])}</g>'
            f'<path d="M 488 {cy} Q 546 {cy} 584 224" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>'
        )
    return wrap_svg(f'''
      {"".join(rows)}
      <!-- Bundled complete offer box on right -->
      <g transform="translate(652, 224)">
        {halo(0, 0, 102, pal["accent"], 0.42, 0.16)}
        <rect x="-64" y="-82" width="128" height="164" rx="16" fill="{pal["cream"]}"/>
        <rect x="-46" y="-58" width="92" height="24" rx="6" fill="{pal["accent"]}"/>
        <rect x="-46" y="-18" width="92" height="24" rx="6" fill="{pal["accent"]}"/>
        <rect x="-46" y="22" width="92" height="24" rx="6" fill="{pal["accent"]}"/>
        {star4(0, -108, 16, pal["accent"])}
      </g>
    ''')


def _s108_05(pal: dict) -> str:
    """Large protective guarantee shield cradling a glowing coin & checkmark."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 214, 152, pal["accent"], 0.36, 0.14)}
      <!-- Outer shield silhouette -->
      <path d="M 400 68 L 538 118 L 522 254 C 512 318 462 356 400 384 C 338 356 288 318 278 254 L 262 118 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5" stroke-linejoin="round"/>
      <!-- Inner accented shield -->
      <path d="M 400 94 L 512 134 L 498 248 C 490 300 450 332 400 356 C 350 332 310 300 302 248 L 288 134 Z"
            fill="{pal["accent"]}" opacity="0.9"/>
      <!-- Center badge checkmark -->
      {checkmark(400, 214, 52, pal["cream"], pal["shadow"])}
      <!-- Orbiting sparkles -->
      {star4(212, 134, 14, pal["accent"])}
      {star4(588, 134, 14, pal["accent"])}
      {star4(236, 304, 9, pal["cream"])}
      {star4(564, 304, 9, pal["cream"])}
    ''')


def _s108_06(pal: dict) -> str:
    """Hourglass nearly run out + row of limited seats with last glowing open spot."""
    seats = "".join(
        f'<rect x="{456 + (i % 3) * 76}" y="{134 + (i // 3) * 86}" width="58" height="58" rx="10" '
        f'fill="{pal["accent"] if i == 5 else pal["shadow"]}" '
        f'stroke="{pal["cream"] if i == 5 else pal["muted"]}" stroke-width="3"/>'
        f'{star4(485 + (i % 3) * 76, 163 + (i // 3) * 86, 15, pal["cream"]) if i == 5 else ""}'
        for i in range(6)
    )
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Urgency hourglass with final glowing grains -->
      <g transform="translate(222, 214)">
        {halo(0, 0, 114, pal["accent"], 0.35, 0.14)}
        <rect x="-78" y="-114" width="156" height="16" rx="6" fill="{pal["cream"]}"/>
        <rect x="-78" y="98" width="156" height="16" rx="6" fill="{pal["cream"]}"/>
        <path d="M -62 -98 L 62 -98 L 10 0 L 62 98 L -62 98 L -10 0 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
        <!-- Tiny sand left top -->
        <polygon points="-24,-34 24,-34 0,-2" fill="{pal["accent"]}"/>
        <!-- Large sand mound bottom -->
        <polygon points="-48,94 48,94 0,18" fill="{pal["accent"]}"/>
        <line x1="0" y1="0" x2="0" y2="34" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="4 4"/>
      </g>
      <!-- RIGHT: 6 scarce slots — 5 taken/dim, 1 last glowing slot -->
      {halo(636, 249, 64, pal["accent"], 0.5, 0.2)}
      {seats}
    ''')


def _s108_07(pal: dict) -> str:
    """Plain gray tag vs vibrant spotlighted flagship gift-ribbon label."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Bland flat generic tag -->
      <g transform="translate(116, 178) rotate(-8)" opacity="0.62">
        <polygon points="0,38 38,0 176,0 176,76 38,76" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="28" cy="38" r="7" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="58" y1="38" x2="148" y2="38" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Magnetizing glowing precision badge tag -->
      <g transform="translate(476, 168) rotate(-5)">
        {halo(116, 48, 126, pal["accent"], 0.44, 0.16)}
        <polygon points="0,48 48,0 232,0 232,96 48,96" fill="{pal["accent"]}"/>
        <circle cx="34" cy="48" r="10" fill="{pal["shadow"]}"/>
        <rect x="68" y="24" width="128" height="14" rx="7" fill="{pal["cream"]}"/>
        <rect x="68" y="54" width="84" height="10" rx="5" fill="{pal["cream"]}" opacity="0.72"/>
        <!-- Hanging golden cord -->
        <path d="M 26 48 Q -18 22 4 -48" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        {star4(204, 16, 14, pal["cream"])}
        {star4(18, 118, 11, pal["accent_soft"])}
      </g>
    ''')


# ==============================================================================
# BOOK 127: In difesa del cibo (Michael Pollan) — 7 scenes
# ==============================================================================


def _s127_01(pal: dict) -> str:
    """Abundant whole plant food bowl vs distant dim ultra-processed cardboard box."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Subtle dim box in far background left -->
      <g transform="translate(96, 206)" opacity="0.38">
        <rect x="0" y="0" width="96" height="128" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="18" y="24" width="60" height="32" rx="4" fill="{pal["muted"]}"/>
        <line x1="18" y1="78" x2="78" y2="78" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="18" y1="98" x2="64" y2="98" stroke="{pal["muted"]}" stroke-width="5"/>
      </g>
      <!-- Hero whole-food ceramic bowl centered-right -->
      <g transform="translate(462, 232)">
        {halo(0, -18, 146, pal["accent"], 0.36, 0.14)}
        <!-- Crisp leaves & veggies rising out of bowl -->
        {_leaf(-66, -34, 48, 24, -36, pal["accent"], pal["cream"])}
        {_leaf(66, -32, 48, 24, 34, pal["accent"], pal["cream"])}
        {_leaf(0, -68, 36, 22, -88, pal["accent_soft"], pal["cream"])}
        <circle cx="-34" cy="-14" r="28" fill="{pal["cream"]}"/>
        <circle cx="32" cy="-10" r="26" fill="{pal["soft"]}"/>
        <circle cx="0" cy="-26" r="24" fill="{pal["accent"]}"/>
        <!-- Ceramic bowl -->
        <path d="M -134 0 L 134 0 A 134 114 0 0 1 -134 0 Z" fill="{pal["cream"]}"/>
        <path d="M -112 22 L 112 22" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="-54" y="108" width="108" height="16" rx="6" fill="{pal["soft"]}"/>
      </g>
    ''')


def _s127_02(pal: dict) -> str:
    """Whole apple cut into sterile laboratory bar-chart capsules / nutritionism."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Whole natural apple -->
      <g transform="translate(216, 228)">
        {halo(0, 0, 114, pal["accent"], 0.36, 0.14)}
        <path d="M 0 -54 Q 6 -82 20 -92" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        {_leaf(26, -78, 24, 10, -28, pal["accent"])}
        <path d="M 0 -46 C -48 -68 -86 -20 -72 34 C -60 76 -26 88 0 74 C 26 88 60 76 72 34 C 86 -20 48 -68 0 -46 Z"
              fill="{pal["accent"]}"/>
        <path d="M -42 -16 Q -52 10 -36 32" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>
      </g>
      <!-- RIGHT: Detached test tubes / pill bars reducing food to metrics -->
      <g transform="translate(474, 104)">
        <rect x="18" y="34" width="38" height="186" rx="19" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="24" y="156" width="26" height="58" rx="13" fill="{pal["muted"]}"/>
        <rect x="86" y="10" width="38" height="210" rx="19" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="92" y="92" width="26" height="122" rx="13" fill="{pal["cream"]}" opacity="0.7"/>
        <rect x="154" y="54" width="38" height="166" rx="19" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="160" y="114" width="26" height="100" rx="13" fill="{pal["soft"]}"/>
        <rect x="0" y="218" width="212" height="12" rx="5" fill="{pal["muted"]}"/>
      </g>
    ''')


def _s127_03(pal: dict) -> str:
    """Flashing seesaw of dietary fad: tub of margarine vs stick of butter."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tilting seesaw beam -->
      <polygon points="400,256 428,376 372,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <g transform="translate(400, 256) rotate(-9)">
        <rect x="-248" y="-9" width="496" height="18" rx="9" fill="{pal["cream"]}"/>
        <!-- Left: natural butter stick on plate -->
        <g transform="translate(-168, -9)">
          <rect x="-66" y="-8" width="132" height="10" rx="5" fill="{pal["soft"]}"/>
          <polygon points="-48,-46 34,-46 48,-8 -48,-8" fill="{pal["cream"]}"/>
          <polygon points="34,-46 48,-8 58,-20 44,-54" fill="{pal["accent_soft"]}"/>
          <path d="M -52 -46 L 44 -54" stroke="{pal["accent"]}" stroke-width="2" opacity="0.6"/>
        </g>
        <!-- Right: industrial margarine tub with hazard warning triangle -->
        <g transform="translate(168, -9)">
          <polygon points="-58,-58 58,-58 46,-2 -46,-2" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
          <rect x="-64" y="-68" width="128" height="12" rx="5" fill="{pal["muted"]}"/>
          <polygon points="0,-46 18,-18 -18,-18" fill="{pal["accent"]}"/>
          <circle cx="0" cy="-26" r="2.5" fill="{pal["shadow"]}"/>
          <line x1="0" y1="-39" x2="0" y2="-31" stroke="{pal["shadow"]}" stroke-width="2.5" stroke-linecap="round"/>
        </g>
      </g>
      <!-- Curved double arrow overhead indicating flipping advice -->
      <path d="M 278 134 Q 400 72 522 134" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <polygon points="532,138 510,118 506,142" fill="{pal["accent"]}"/>
      <polygon points="268,138 294,142 290,118" fill="{pal["accent"]}"/>
    ''')


def _s127_04(pal: dict) -> str:
    """Grandmother silhouette approving tomato/egg vs questioning neon squeeze tube."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Recognizable whole foods (egg & tomato) with checkmark -->
      <g transform="translate(208, 224)">
        {halo(0, -8, 118, pal["accent"], 0.35, 0.14)}
        <!-- Tomato -->
        <circle cx="-38" cy="14" r="46" fill="{pal["accent"]}"/>
        <polygon points="-52,-28 -38,-44 -24,-28 -16,-36 -28,-22 -38,-32 -48,-22 -60,-36" fill="{pal["cream"]}"/>
        <!-- Whole egg -->
        <ellipse cx="48" cy="18" rx="34" ry="44" fill="{pal["cream"]}"/>
        {checkmark(0, -96, 22, pal["accent"], pal["cream"])}
      </g>
      <!-- RIGHT: Mystery squeeze pouch with giant question mark -->
      <g transform="translate(592, 226)" opacity="0.78">
        <path d="M -52 -66 L 52 -66 L 40 88 Q 0 104 -40 88 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <rect x="-18" y="-88" width="36" height="22" rx="4" fill="{pal["muted"]}"/>
        <rect x="-28" y="-22" width="56" height="62" rx="10" fill="{pal["muted"]}" opacity="0.4"/>
        <!-- Question mark -->
        <path d="M -18 -96 A 18 18 0 1 1 8 -78" fill="none" stroke="{pal["soft"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="0" cy="-64" r="3" fill="{pal["soft"]}"/>
        <line x1="-68" y1="-88" x2="68" y2="88" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
      </g>
    ''')


def _s127_05(pal: dict) -> str:
    """Short 3-dot ingredient list with check vs towering cluttered scroll label."""
    long_lines = "".join(
        f'<rect x="488" y="{94 + i * 24}" width="{132 if i % 2 == 0 else 108}" height="8" rx="4" '
        f'fill="{pal["muted"]}" opacity="{0.65 - (i % 3) * 0.12:.2f}"/>'
        for i in range(10)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Short clean 3-item card -->
      <g transform="translate(124, 134)">
        {halo(96, 86, 114, pal["accent"], 0.35, 0.14)}
        <rect x="0" y="0" width="192" height="172" rx="16" fill="{pal["cream"]}"/>
        <circle cx="38" cy="48" r="10" fill="{pal["accent"]}"/>
        <rect x="64" y="42" width="96" height="12" rx="6" fill="{pal["shadow"]}" opacity="0.72"/>
        <circle cx="38" cy="86" r="10" fill="{pal["accent"]}"/>
        <rect x="64" y="80" width="84" height="12" rx="6" fill="{pal["shadow"]}" opacity="0.72"/>
        <circle cx="38" cy="124" r="10" fill="{pal["accent"]}"/>
        <rect x="64" y="118" width="104" height="12" rx="6" fill="{pal["shadow"]}" opacity="0.72"/>
        {checkmark(178, 12, 22, pal["accent"], pal["cream"])}
      </g>
      <!-- RIGHT: Overwhelming unreadable ingredient scroll -->
      <g transform="translate(0, 0)" opacity="0.72">
        <rect x="462" y="64" width="184" height="288" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {long_lines}
        <circle cx="626" cy="82" r="20" fill="{pal["soft"]}"/>
        <line x1="618" y1="74" x2="634" y2="90" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="634" y1="74" x2="618" y2="90" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
    ''')


def _s127_06(pal: dict) -> str:
    """Return to nature: bright campfire & wild greenery vs receding city towers."""
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <!-- Distant dimmed urban skyline left -->
      <g fill="{pal["shadow"]}" opacity="0.72">
        <rect x="64" y="196" width="46" height="160"/>
        <rect x="118" y="148" width="54" height="208"/>
        <rect x="180" y="218" width="42" height="138"/>
      </g>
      <!-- Wild forest hills & trees right -->
      <path d="M 284 356 Q 480 232 746 356 Z" fill="{pal["shadow"]}"/>
      <g>
        <rect x="628" y="226" width="16" height="130" rx="4" fill="{pal["muted"]}"/>
        <circle cx="636" cy="196" r="46" fill="{pal["soft"]}" opacity="0.75"/>
        <rect x="366" y="256" width="14" height="100" rx="4" fill="{pal["muted"]}"/>
        <circle cx="373" cy="232" r="36" fill="{pal["soft"]}" opacity="0.65"/>
      </g>
      <!-- Radiant warm campfire centerpiece -->
      <g transform="translate(506, 356)">
        {halo(0, -64, 96, pal["accent"], 0.42, 0.2)}
        <!-- Crossed logs -->
        <rect x="-48" y="-16" width="96" height="14" rx="6" fill="{pal["cream"]}" transform="rotate(-14 0 -9)"/>
        <rect x="-48" y="-16" width="96" height="14" rx="6" fill="{pal["soft"]}" transform="rotate(14 0 -9)"/>
        <!-- Layered flames -->
        <path d="M 0 -132 C -46 -78 -38 -18 0 -18 C 38 -18 46 -78 0 -132 Z" fill="{pal["accent"]}"/>
        <path d="M 0 -94 C -24 -60 -20 -22 0 -22 C 20 -22 24 -60 0 -94 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Winding path from city back to nature -->
      <path d="M 224 356 Q 344 338 432 348" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 8"/>
      {star4(584, 114, 10, pal["cream"])}
      {star4(446, 134, 8, pal["accent"])}
    ''')


def _s127_07(pal: dict) -> str:
    """Shared dining table from above: balanced small plates, clinking glasses, chairs."""
    return wrap_svg(f'''
      {halo(400, 224, 178, pal["accent"], 0.28, 0.12)}
      <!-- Top-down round table -->
      <circle cx="400" cy="224" r="144" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="224" r="126" fill="none" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.35"/>
      <!-- Four seated chairs around table -->
      <rect x="366" y="42" width="68" height="24" rx="10" fill="{pal["cream"]}"/>
      <rect x="366" y="382" width="68" height="24" rx="10" fill="{pal["cream"]}"/>
      <rect x="216" y="190" width="24" height="68" rx="10" fill="{pal["accent"]}"/>
      <rect x="560" y="190" width="24" height="68" rx="10" fill="{pal["accent"]}"/>
      <!-- Four modest harmonious plates -->
      <circle cx="400" cy="134" r="30" fill="{pal["cream"]}"/>
      <circle cx="400" cy="134" r="18" fill="{pal["accent"]}" opacity="0.65"/>
      <circle cx="400" cy="314" r="30" fill="{pal["cream"]}"/>
      <circle cx="400" cy="314" r="18" fill="{pal["accent"]}" opacity="0.65"/>
      <circle cx="310" cy="224" r="30" fill="{pal["cream"]}"/>
      <circle cx="310" cy="224" r="18" fill="{pal["soft"]}"/>
      <circle cx="490" cy="224" r="30" fill="{pal["cream"]}"/>
      <circle cx="490" cy="224" r="18" fill="{pal["soft"]}"/>
      <!-- Shared centerpiece dish -->
      <circle cx="400" cy="224" r="24" fill="{pal["accent"]}"/>
      <circle cx="400" cy="224" r="10" fill="{pal["cream"]}"/>
      <!-- Wine glasses -->
      <circle cx="348" cy="164" r="9" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <circle cx="452" cy="284" r="9" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <circle cx="452" cy="164" r="9" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <circle cx="348" cy="284" r="9" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
    ''')


# ==============================================================================
# BOOK 146: Principi per affrontare il nuovo ordine mondiale (Ray Dalio) — 7 scenes
# ==============================================================================


def _s146_01(pal: dict) -> str:
    """Overlapping rising and falling empire sine waves across 500 years."""
    wave1 = " ".join(f"{x},{240 - 118 * math.sin((x - 60) / 140):.1f}" for x in range(60, 742, 12))
    wave2 = " ".join(f"{x},{240 - 118 * math.sin((x - 240) / 140):.1f}" for x in range(60, 742, 12))
    wave3 = " ".join(f"{x},{240 - 102 * math.sin((x - 420) / 140):.1f}" for x in range(60, 742, 12))
    return wrap_svg(f'''
      <!-- Subtle historical horizon bands -->
      <line x1="60" y1="240" x2="740" y2="240" stroke="{pal["muted"]}" stroke-width="1.5" stroke-dasharray="5 8" opacity="0.45"/>
      <line x1="60" y1="122" x2="740" y2="122" stroke="{pal["muted"]}" stroke-width="1" opacity="0.24"/>
      <line x1="60" y1="358" x2="740" y2="358" stroke="{pal["muted"]}" stroke-width="1" opacity="0.24"/>
      <!-- Past empire wave -->
      <polyline points="{wave1}" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.65"/>
      <!-- Dominant empire wave -->
      <polyline points="{wave2}" fill="none" stroke="{pal["cream"]}" stroke-width="6.5" stroke-linecap="round" opacity="0.9"/>
      <!-- Rising challenger wave -->
      <polyline points="{wave3}" fill="none" stroke="{pal["accent"]}" stroke-width="7.5" stroke-linecap="round"/>
      <!-- Crossing inflection markers -->
      {halo(526, 200, 38, pal["accent"], 0.5, 0.2)}
      <circle cx="280" cy="122" r="9" fill="{pal["cream"]}"/>
      <circle cx="526" cy="200" r="10" fill="{pal["accent"]}"/>
      <circle cx="640" cy="138" r="9" fill="{pal["accent"]}"/>
    ''')


def _s146_02(pal: dict) -> str:
    """1971 decoupling: gold bars severed from rising floating currency bill."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Heavy gold bullion pyramid anchored -->
      <g transform="translate(216, 368)">
        <polygon points="-96,0 -82,-42 -22,-42 -8,0" fill="{pal["accent"]}"/>
        <polygon points="8,0 22,-42 82,-42 96,0" fill="{pal["accent"]}"/>
        <polygon points="-44,-48 -30,-90 30,-90 44,-48" fill="{pal["accent_soft"]}"/>
        <polygon points="-44,-48 -30,-90 30,-90 44,-48" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.5"/>
      </g>
      <!-- Broken link chain in center -->
      <g transform="translate(400, 232)">
        {halo(0, 0, 54, pal["cream"], 0.32, 0.12)}
        <rect x="-56" y="-12" width="44" height="24" rx="12" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <rect x="12" y="-12" width="44" height="24" rx="12" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
        <!-- Sharp break sparks -->
        <line x1="-4" y1="-26" x2="6" y2="-40" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="2" y1="26" x2="-8" y2="40" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Unpegged currency bill ascending upwards -->
      <g transform="translate(588, 168) rotate(-8)">
        <rect x="-78" y="-42" width="156" height="84" rx="8" fill="{pal["cream"]}"/>
        <rect x="-62" y="-26" width="124" height="52" rx="4" fill="none" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.6"/>
        <circle cx="0" cy="0" r="18" fill="{pal["accent"]}"/>
        <!-- Ascending chart arrow behind -->
      </g>
      <path d="M 526 276 L 642 104" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="650,92 630,104 648,118" fill="{pal["accent"]}"/>
    ''')


def _s146_03(pal: dict) -> str:
    """Money printer pouring bills down while coin purchasing power shrinks."""
    bills = "".join(
        f'<rect x="{208 + (i % 3) * 44}" y="{218 + i * 22}" width="64" height="32" rx="4" '
        f'fill="{pal["cream"]}" opacity="{0.92 - i * 0.14:.2f}" '
        f'transform="rotate({-12 + i * 9} {240 + (i % 3) * 44} {234 + i * 22})"/>'
        for i in range(5)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Printing press machine left -->
      <g transform="translate(152, 96)">
        <rect x="0" y="0" width="212" height="112" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="58" cy="56" r="24" fill="{pal["accent"]}"/>
        <circle cx="154" cy="56" r="24" fill="{pal["muted"]}"/>
        <rect x="28" y="96" width="156" height="16" rx="4" fill="{pal["bg_dark"]}"/>
      </g>
      {bills}
      <!-- Right: Shrinking purchasing power coins -->
      <g transform="translate(568, 268)">
        <circle cx="-78" cy="-42" r="52" fill="{pal["accent"]}"/>
        <circle cx="-78" cy="-42" r="36" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
        <circle cx="12" cy="-12" r="34" fill="{pal["accent"]}" opacity="0.72"/>
        <circle cx="72" cy="14" r="18" fill="{pal["accent"]}" opacity="0.5"/>
        <!-- Downward trend line -->
        <polyline points="-108,42 102,42" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
        <polyline points="-94,-96 82,-14" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 6"/>
        <polygon points="94,-8 72,-26 68,-6" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s146_04(pal: dict) -> str:
    """Eight-pillar radar / octagon measuring power across eight indicators."""
    cx, cy, r_max = 400, 224, 152
    angles = [math.radians(-90 + i * 45) for i in range(8)]
    rings = ""
    for frac in (0.35, 0.68, 1.0):
        pts = " ".join(f"{cx + r_max * frac * math.cos(a):.1f},{cy + r_max * frac * math.sin(a):.1f}" for a in angles)
        rings += f'<polygon points="{pts}" fill="none" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.38"/>'
    spokes = "".join(
        f'<line x1="{cx}" y1="{cy}" x2="{cx + r_max * math.cos(a):.1f}" y2="{cy + r_max * math.sin(a):.1f}" '
        f'stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.32"/>'
        for a in angles
    )
    vals_a = [0.9, 0.85, 0.72, 0.8, 0.78, 0.68, 0.84, 0.92]
    vals_b = [0.55, 0.62, 0.88, 0.92, 0.86, 0.6, 0.48, 0.42]
    poly_a = " ".join(f"{cx + r_max * v * math.cos(a):.1f},{cy + r_max * v * math.sin(a):.1f}" for v, a in zip(vals_a, angles))
    poly_b = " ".join(f"{cx + r_max * v * math.cos(a):.1f},{cy + r_max * v * math.sin(a):.1f}" for v, a in zip(vals_b, angles))
    dots = "".join(
        f'<circle cx="{cx + r_max * 1.08 * math.cos(a):.1f}" cy="{cy + r_max * 1.08 * math.sin(a):.1f}" r="9" '
        f'fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
        for i, a in enumerate(angles)
    )
    return wrap_svg(f'''
      {halo(cx, cy, 174, pal["accent"], 0.2, 0.08)}
      {rings}
      {spokes}
      <polygon points="{poly_a}" fill="{pal["cream"]}" fill-opacity="0.22" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <polygon points="{poly_b}" fill="{pal["accent"]}" fill-opacity="0.28" stroke="{pal["accent"]}" stroke-width="3.5"/>
      {dots}
      <circle cx="{cx}" cy="{cy}" r="7" fill="{pal["cream"]}"/>
    ''')


def _s146_05(pal: dict) -> str:
    """Crown coin precariously balanced on a crumbling pedestal as the last pillar."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Pedestal cracking at bottom -->
      <rect x="336" y="218" width="128" height="158" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Crack lines -->
      <polyline points="354,376 382,332 368,298 402,262 392,232" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <polyline points="444,376 418,322 436,288" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
      <!-- Reserve currency glowing coin still resting on top -->
      <g transform="translate(400, 166) rotate(7)">
        {halo(0, 0, 96, pal["accent"], 0.44, 0.16)}
        <circle cx="0" cy="0" r="64" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="48" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <polygon points="-24,14 -20,-18 -6,-4 0,-24 6,-4 20,-18 24,14" fill="{pal["cream"]}"/>
      </g>
      <!-- Crumbling fallen blocks around base -->
      <rect x="268" y="346" width="38" height="30" rx="4" fill="{pal["muted"]}" transform="rotate(-18 287 361)"/>
      <rect x="498" y="350" width="34" height="26" rx="4" fill="{pal["muted"]}" transform="rotate(14 515 363)"/>
      <rect x="218" y="358" width="24" height="18" rx="3" fill="{pal["muted"]}" opacity="0.6"/>
    ''')


def _s146_06(pal: dict) -> str:
    """Internal conflict: widening jagged canyon splitting opposing factions."""
    left_figs = figure(148, 174, pal["cream"], 0.78) + figure(228, 168, pal["soft"], 0.85)
    right_figs = figure(572, 168, pal["accent_soft"], 0.85) + figure(652, 174, pal["accent"], 0.78)
    return wrap_svg(f'''
      <!-- Deep widening fissure chasm -->
      <polygon points="318,284 482,284 432,424 368,424" fill="{pal["bg_dark"]}"/>
      <!-- Left plateau -->
      <polygon points="40,284 318,284 368,424 40,424" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Right plateau -->
      <polygon points="482,284 760,284 760,424 432,424" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      {left_figs}
      {right_figs}
      <!-- Opposing outward arrows -->
      <path d="M 382 142 L 322 142" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="308,142 330,128 330,156" fill="{pal["cream"]}"/>
      <path d="M 418 142 L 478 142" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="492,142 470,128 470,156" fill="{pal["accent"]}"/>
      <!-- Lightning bolt fracture down the center -->
      <polyline points="406,188 386,238 416,256 392,318" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
    ''')


def _s146_07(pal: dict) -> str:
    """Magnifying glass comparing stacked historical pattern cards across eras."""
    cards = [
        (114, 152, pal["muted"]),
        (254, 128, pal["cream"]),
        (394, 152, pal["soft"]),
        (534, 128, pal["accent"]),
    ]
    panels = []
    for i, (x, y, c) in enumerate(cards):
        panels.append(
            f'<rect x="{x}" y="{y}" width="118" height="176" rx="12" fill="{pal["shadow"]}" stroke="{c}" stroke-width="3"/>'
            f'<polyline points="{x + 18},{y + 128} {x + 48},{y + 72} {x + 78},{y + 92} {x + 100},{y + 44}" '
            f'fill="none" stroke="{c}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{x + 48}" cy="{y + 72}" r="5" fill="{c}"/>'
            f'<circle cx="{x + 100}" cy="{y + 44}" r="5" fill="{c}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {"".join(panels)}
      <!-- Magnifying lens revealing shared pattern -->
      <g transform="translate(362, 212)">
        {halo(0, 0, 96, pal["accent"], 0.45, 0.14)}
        <circle cx="0" cy="0" r="76" fill="{pal["bg_mid"]}" fill-opacity="0.32" stroke="{pal["cream"]}" stroke-width="8"/>
        <line x1="56" y1="56" x2="112" y2="112" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="56" y1="56" x2="112" y2="112" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
    ''')


# ==============================================================================
# BOOK 160: L'informazione (James Gleick) — 7 scenes
# ==============================================================================


def _s160_01(pal: dict) -> str:
    """African talking drum sending rhythmic acoustic ripples across hills."""
    ripples = "".join(
        f'<path d="M {312 + i * 52} {148 - i * 24} A {78 + i * 44} {78 + i * 44} 0 0 1 {312 + i * 52} {292 + i * 24}" '
        f'fill="none" stroke="{pal["accent"] if i % 2 == 0 else pal["cream"]}" '
        f'stroke-width="{6 - i * 0.8:.1f}" stroke-linecap="round" opacity="{0.88 - i * 0.14:.2f}"/>'
        for i in range(4)
    )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Distant village hill silhouette -->
      <path d="M 480 368 Q 620 278 760 368 Z" fill="{pal["shadow"]}"/>
      <!-- Small crescent moon echoed in sound -->
      <circle cx="662" cy="108" r="28" fill="{pal["cream"]}"/>
      <circle cx="674" cy="100" r="24" fill="{pal["bg_dark"]}"/>
      <!-- Talking drum hourglass body left -->
      <g transform="translate(216, 224) rotate(-8)">
        {halo(0, 0, 108, pal["accent"], 0.34, 0.12)}
        <path d="M -52 -96 L 52 -96 Q 22 0 52 96 L -52 96 Q -22 0 -52 -96 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Tension cords -->
        <line x1="-46" y1="-92" x2="-46" y2="92" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <line x1="-24" y1="-92" x2="-24" y2="92" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <line x1="0" y1="-92" x2="0" y2="92" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <line x1="24" y1="-92" x2="24" y2="92" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <line x1="46" y1="-92" x2="46" y2="92" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <ellipse cx="0" cy="-96" rx="52" ry="14" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="96" rx="52" ry="14" fill="{pal["muted"]}"/>
      </g>
      <!-- Curved stick mallet -->
      <path d="M 116 106 Q 152 132 184 128" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Sound wave arcs traveling toward village -->
      {ripples}
    ''')


def _s160_02(pal: dict) -> str:
    """Claude Shannon's bit stream: noisy jagged signal cleaned into pure square pulses."""
    # Noisy input wave left
    noise_pts = " ".join(
        f"{x},{224 + 28 * math.sin(x * 0.14) + 18 * math.cos(x * 0.37):.1f}"
        for x in range(64, 342, 8)
    )
    return wrap_svg(f'''
      <!-- Background horizontal bit lanes -->
      <line x1="64" y1="128" x2="736" y2="128" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 8" opacity="0.28"/>
      <line x1="64" y1="320" x2="736" y2="320" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 8" opacity="0.28"/>
      <!-- LEFT: Noisy analog waveform -->
      <polyline points="{noise_pts}" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Center Shannon encoder box -->
      <g transform="translate(400, 224)">
        {halo(0, 0, 88, pal["accent"], 0.44, 0.16)}
        <rect x="-56" y="-72" width="112" height="144" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="-24" r="18" fill="{pal["accent"]}"/>
        <rect x="-24" y="14" width="48" height="32" rx="6" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Pure crisp digital square-wave pulses (binary without text!) -->
      <polyline points="462,276 502,276 502,166 556,166 556,276 608,276 608,166 644,166 644,276 692,276 692,166 736,166"
                fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>
      <!-- Glowing bit nodes on pulse peaks -->
      <circle cx="529" cy="166" r="7" fill="{pal["cream"]}"/>
      <circle cx="626" cy="166" r="7" fill="{pal["cream"]}"/>
      <circle cx="714" cy="166" r="7" fill="{pal["cream"]}"/>
    ''')


def _s160_03(pal: dict) -> str:
    """Telegraph pole wire stretching across horizon carrying glowing Morse dots & dashes."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Subtle crescent glow on far horizon -->
      {halo(642, 168, 86, pal["accent"], 0.34, 0.14)}
      <!-- Left telegraph pole -->
      <rect x="136" y="102" width="18" height="242" rx="4" fill="{pal["cream"]}"/>
      <rect x="92" y="128" width="106" height="12" rx="4" fill="{pal["cream"]}"/>
      <circle cx="104" cy="122" r="6" fill="{pal["accent"]}"/>
      <circle cx="186" cy="122" r="6" fill="{pal["accent"]}"/>
      <!-- Right distant telegraph pole -->
      <rect x="646" y="138" width="16" height="206" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="608" y="160" width="92" height="10" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Graceful catenary wire -->
      <path d="M 154 134 Q 400 226 646 164" fill="none" stroke="{pal["soft"]}" stroke-width="3"/>
      <path d="M 104 122 Q 400 278 692 156" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.72"/>
      <!-- Glowing dot-dash Morse pulses traveling along upper wire -->
      <circle cx="232" cy="162" r="9" fill="{pal["accent"]}"/>
      <rect x="272" y="166" width="44" height="12" rx="6" fill="{pal["cream"]}"/>
      <circle cx="352" cy="182" r="9" fill="{pal["accent"]}"/>
      <circle cx="392" cy="184" r="9" fill="{pal["cream"]}"/>
      <rect x="434" y="176" width="44" height="12" rx="6" fill="{pal["accent"]}"/>
      <circle cx="516" cy="176" r="9" fill="{pal["cream"]}"/>
      <rect x="556" y="164" width="38" height="12" rx="6" fill="{pal["accent"]}"/>
    ''')


def _s160_04(pal: dict) -> str:
    """Interlocking Babbage precision gears beside flowing Lovelace musical ribbons."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Interlocking analytical engine gears -->
      <g transform="translate(0, 0)">
        {gear(248, 224, 96, 76, 12, pal["cream"], pal["shadow"], pal["accent"])}
        {gear(398, 162, 62, 48, 9, pal["accent"], pal["shadow"], pal["cream"])}
        {gear(386, 294, 52, 40, 8, pal["soft"], pal["shadow"], pal["accent"])}
      </g>
      <!-- Symbolic music & code ribbons blooming outward to the right -->
      <path d="M 468 162 Q 560 96 688 128" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 462 214 Q 582 224 714 196" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="8 8" stroke-linecap="round"/>
      <path d="M 442 294 Q 560 326 686 278" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4.5" stroke-linecap="round"/>
      <!-- Floating musical note & geometric spark symbols -->
      <g fill="{pal["cream"]}">
        <ellipse cx="614" cy="126" rx="11" ry="8" transform="rotate(-18 614 126)"/>
        <rect x="623" y="80" width="4" height="46" rx="2"/>
        <path d="M 623 80 Q 648 90 642 110 Q 636 96 623 92 Z"/>
      </g>
      {star4(664, 212, 18, pal["accent"])}
      {_diamond(572, 294, 16, 22, pal["cream"])}
    ''')


def _s160_05(pal: dict) -> str:
    """Scattered messy index cards turning into a crisp neatly ordered open book."""
    scattered = [
        (114, 134, -22), (178, 188, 16), (132, 256, -12),
        (232, 128, 28), (242, 274, -26),
    ]
    pile = "".join(
        f'<rect x="{x}" y="{y}" width="66" height="42" rx="5" fill="{pal["shadow"]}" '
        f'stroke="{pal["muted"]}" stroke-width="2.5" transform="rotate({rot} {x + 33} {y + 21})"/>'
        f'<line x1="{x + 12}" y1="{y + 21}" x2="{x + 54}" y2="{y + 21}" stroke="{pal["muted"]}" stroke-width="4" '
        f'transform="rotate({rot} {x + 33} {y + 21})"/>'
        for x, y, rot in scattered
    )
    left_rows = "".join(
        f'<rect x="466" y="{146 + i * 28}" width="18" height="12" rx="3" fill="{pal["accent"]}"/>'
        f'<rect x="494" y="{148 + i * 28}" width="64" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.58"/>'
        for i in range(5)
    )
    right_rows = "".join(
        f'<rect x="606" y="{146 + i * 28}" width="18" height="12" rx="3" fill="{pal["accent"]}"/>'
        f'<rect x="634" y="{148 + i * 28}" width="64" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.58"/>'
        for i in range(5)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {pile}
      <!-- Organizing arrow -->
      <path d="M 332 224 L 408 224" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="8 6"/>
      <polygon points="424,224 402,210 402,238" fill="{pal["accent"]}"/>
      <!-- Crisp ordered open dictionary -->
      <g transform="translate(0, 0)">
        {halo(582, 224, 152, pal["accent"], 0.3, 0.12)}
        <rect x="444" y="114" width="136" height="214" rx="10" fill="{pal["cream"]}"/>
        <rect x="584" y="114" width="136" height="214" rx="10" fill="{pal["cream"]}"/>
        <rect x="578" y="114" width="8" height="214" fill="{pal["shadow"]}" opacity="0.5"/>
        {left_rows}
        {right_rows}
      </g>
    ''')


def _s160_06(pal: dict) -> str:
    """Deluge of falling cards & noise rain vs glowing umbrella/funnel catching one gem."""
    drops = "".join(
        f'<rect x="{88 + (i * 53) % 624}" y="{48 + (i * 31) % 162}" width="{26 if i % 2 == 0 else 18}" '
        f'height="{32 if i % 2 == 0 else 22}" rx="4" fill="{pal["muted"]}" opacity="{0.26 + (i % 4) * 0.12:.2f}" '
        f'transform="rotate({-28 + (i * 17) % 56} {88 + (i * 53) % 624} {48 + (i * 31) % 162})"/>'
        for i in range(18)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {drops}
      <!-- Filtering funnel below catching the deluge -->
      <polygon points="244,186 556,186 436,304 364,304" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Single radiant signal gem emerging cleanly -->
      {halo(400, 344, 52, pal["accent"], 0.55, 0.22)}
      {_diamond(400, 344, 24, 30, pal["accent"])}
      {_diamond(400, 344, 10, 16, pal["cream"])}
      {star4(462, 336, 12, pal["cream"])}
      {star4(338, 336, 10, pal["cream"])}
    ''')


def _s160_07(pal: dict) -> str:
    """Maxwell's demon chamber: tiny gatekeeper separating hot fast vs cool slow dots."""
    left_dots = [
        (164, 148), (222, 198), (144, 254), (274, 286), (316, 152), (218, 308), (294, 224),
    ]
    right_dots = [
        (488, 154), (558, 198), (626, 142), (512, 266), (596, 294), (648, 228), (546, 244),
    ]
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Two-chamber sealed box -->
      <rect x="112" y="102" width="576" height="248" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Center partition wall with sliding gate -->
      <line x1="400" y1="102" x2="400" y2="188" stroke="{pal["cream"]}" stroke-width="6"/>
      <line x1="400" y1="262" x2="400" y2="350" stroke="{pal["cream"]}" stroke-width="6"/>
      <!-- Demon gatekeeper handle/node at center opening -->
      {halo(400, 224, 42, pal["accent"], 0.5, 0.2)}
      <circle cx="400" cy="224" r="18" fill="{pal["accent"]}"/>
      <circle cx="400" cy="224" r="6" fill="{pal["cream"]}"/>
      <!-- Left: calm slow muted molecules -->
      {"".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{pal["muted"]}" opacity="0.82"/>' for x, y in left_dots)}
      <!-- Right: energized bright accent molecules with motion trails -->
      {"".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{pal["accent"]}"/><line x1="{x - 24}" y1="{y}" x2="{x - 13}" y2="{y}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6" stroke-linecap="round"/>' for x, y in right_dots)}
    ''')


# ==============================================================================
# BOOK 180: Greenlights (Matthew McConaughey) — 7 scenes
# ==============================================================================


def _s180_01(pal: dict) -> str:
    """Tall stack of weathered journals in the desert beneath open sunlit dunes."""
    return wrap_svg(f'''
      <!-- Desert dunes background -->
      <path d="M 40 318 Q 220 242 418 318 T 760 286 L 760 416 L 40 416 Z" fill="{pal["shadow"]}"/>
      <path d="M 40 356 Q 312 296 588 362 T 760 336 L 760 416 L 40 416 Z" fill="{pal["bg_dark"]}"/>
      <!-- Desert sun halo -->
      {halo(618, 128, 92, pal["accent"], 0.36, 0.16)}
      <circle cx="618" cy="128" r="42" fill="{pal["accent"]}"/>
      <!-- Stacked diaries / journals spanning 35 years -->
      <g transform="translate(216, 368)">
        <rect x="-112" y="-36" width="224" height="36" rx="6" fill="{pal["cream"]}"/>
        <rect x="-100" y="-70" width="212" height="34" rx="6" fill="{pal["soft"]}"/>
        <rect x="-108" y="-104" width="204" height="34" rx="6" fill="{pal["accent"]}"/>
        <rect x="-94" y="-138" width="196" height="34" rx="6" fill="{pal["cream"]}"/>
        <rect x="-86" y="-172" width="184" height="34" rx="6" fill="{pal["accent_soft"]}"/>
        <!-- Open top journal fluttering -->
        <path d="M -88 -178 Q -42 -214 0 -186 Q 42 -214 88 -178 L 88 -172 L -88 -172 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Loose napkin notes gently swirling right -->
      <rect x="448" y="218" width="42" height="30" rx="3" fill="{pal["cream"]}" transform="rotate(-18 469 233)"/>
      <rect x="518" y="256" width="38" height="26" rx="3" fill="{pal["accent_soft"]}" transform="rotate(14 537 269)"/>
      <rect x="478" y="168" width="34" height="24" rx="3" fill="{pal["soft"]}" transform="rotate(22 495 180)"/>
    ''')


def _s180_02(pal: dict) -> str:
    """Highway traffic signal where top red/yellow turn into blazing radiant greenlight."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Perspective open highway fading toward horizon -->
      <polygon points="116,376 684,376 462,256 338,256" fill="{pal["shadow"]}"/>
      <line x1="400" y1="264" x2="400" y2="376" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="14 14"/>
      <!-- Signal pole -->
      <rect x="388" y="248" width="24" height="128" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Traffic light housing -->
      <rect x="336" y="48" width="128" height="252" rx="28" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Dim past red & amber lenses -->
      <circle cx="400" cy="108" r="28" fill="{pal["muted"]}" opacity="0.4"/>
      <circle cx="400" cy="174" r="28" fill="{pal["soft"]}" opacity="0.5"/>
      <!-- Blazing greenlight bottom lens -->
      {halo(400, 240, 82, pal["accent"], 0.62, 0.28)}
      <circle cx="400" cy="240" r="32" fill="{pal["accent"]}"/>
      <circle cx="400" cy="240" r="14" fill="{pal["cream"]}"/>
      <!-- Radiant speed streaks outward -->
      <line x1="258" y1="240" x2="306" y2="240" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="494" y1="240" x2="542" y2="240" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s180_03(pal: dict) -> str:
    """Surfboard expectation crossed out vs austere isolated house under Southern sky."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Expected beach surfboard & wave dimmed -->
      <g transform="translate(200, 214)" opacity="0.62">
        <path d="M 0 -98 Q 36 -18 24 88 L -24 88 Q -36 -18 0 -98 Z" fill="{pal["muted"]}"/>
        <line x1="0" y1="-96" x2="0" y2="86" stroke="{pal["shadow"]}" stroke-width="4"/>
        <circle cx="0" cy="-4" r="82" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.55"/>
        <line x1="-58" y1="-62" x2="58" y2="54" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.55"/>
      </g>
      <!-- RIGHT: Solitary strict outback house glowing warmly beneath bright star -->
      <g transform="translate(598, 366)">
        {halo(0, -182, 86, pal["accent"], 0.38, 0.14)}
        {star4(0, -214, 24, pal["accent"])}
        <!-- House body & pitched roof -->
        <rect x="-88" y="-114" width="176" height="114" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <polygon points="-108,-114 0,-178 108,-114" fill="{pal["cream"]}"/>
        <!-- Warm lone lit window -->
        <rect x="-26" y="-76" width="52" height="44" rx="4" fill="{pal["accent"]}"/>
        <line x1="0" y1="-76" x2="0" y2="-32" stroke="{pal["shadow"]}" stroke-width="3"/>
        <line x1="-26" y1="-54" x2="26" y2="-54" stroke="{pal["shadow"]}" stroke-width="3"/>
      </g>
    ''')


def _s180_04(pal: dict) -> str:
    """Movie clapperboard & filmstrip illuminating from one frame into three glowing scenes."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Filmstrip running horizontally across middle -->
      <rect x="78" y="182" width="644" height="126" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Sprocket holes top & bottom -->
      {"".join(f'<rect x="{98 + i * 44}" y="192" width="20" height="12" rx="3" fill="{pal["bg_dark"]}"/>' for i in range(14))}
      {"".join(f'<rect x="{98 + i * 44}" y="286" width="20" height="12" rx="3" fill="{pal["bg_dark"]}"/>' for i in range(14))}
      <!-- Three expanding glowing frames (one small spark -> expanded bright star) -->
      <rect x="116" y="216" width="166" height="60" rx="6" fill="{pal["accent"]}"/>
      <circle cx="199" cy="246" r="14" fill="{pal["cream"]}"/>
      <rect x="316" y="216" width="166" height="60" rx="6" fill="{pal["accent"]}"/>
      {star4(399, 246, 20, pal["cream"])}
      <rect x="516" y="216" width="166" height="60" rx="6" fill="{pal["accent"]}"/>
      <circle cx="599" cy="246" r="18" fill="{pal["cream"]}"/>
      {star4(599, 246, 24, pal["accent"])}
      <!-- Clapperboard hinged open above left -->
      <g transform="translate(268, 128) rotate(-14)">
        <rect x="-78" y="-22" width="156" height="22" rx="4" fill="{pal["cream"]}"/>
        <polygon points="-58,-22 -38,-22 -52,0 -72,0" fill="{pal["shadow"]}"/>
        <polygon points="-14,-22 6,-22 -8,0 -28,0" fill="{pal["shadow"]}"/>
        <polygon points="30,-22 50,-22 36,0 16,0" fill="{pal["shadow"]}"/>
      </g>
      {halo(599, 134, 52, pal["accent"], 0.42, 0.16)}
    ''')


def _s180_05(pal: dict) -> str:
    """Declined glossy hearts left vs towering golden trophy silhouette right."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Dim crossed-out glossy rom-com hearts -->
      <g transform="translate(200, 214)" opacity="0.65">
        <path d="{_heart_path(-38, -28, 0.9)}" fill="{pal["muted"]}"/>
        <path d="{_heart_path(42, 24, 0.72)}" fill="{pal["muted"]}"/>
        <circle cx="0" cy="-2" r="88" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.55"/>
        <line x1="-62" y1="-64" x2="62" y2="60" stroke="{pal["cream"]}" stroke-width="4" opacity="0.6"/>
      </g>
      <!-- RIGHT: Minimalist tall golden Oscar-like statuette pedestal -->
      <g transform="translate(600, 368)">
        {halo(0, -162, 122, pal["accent"], 0.48, 0.2)}
        <!-- Pedestal -->
        <rect x="-48" y="-36" width="96" height="36" rx="6" fill="{pal["cream"]}"/>
        <rect x="-34" y="-54" width="68" height="18" rx="4" fill="{pal["accent_soft"]}"/>
        <!-- Sleek statuette silhouette -->
        <circle cx="0" cy="-234" r="22" fill="{pal["accent"]}"/>
        <path d="M -28 -204 Q 0 -212 28 -204 L 22 -142 L 16 -54 L -16 -54 L -22 -142 Z" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-234" r="10" fill="{pal["cream"]}" opacity="0.72"/>
        {star4(-78, -228, 14, pal["cream"])}
        {star4(78, -196, 12, pal["accent"])}
      </g>
    ''')


def _s180_06(pal: dict) -> str:
    """Pair of glowing bongo drums radiating playful nocturnal music rings under crescent moon."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Playful midnight crescent moon upper right -->
      <circle cx="642" cy="98" r="34" fill="{pal["cream"]}"/>
      <circle cx="656" cy="88" r="30" fill="{pal["bg_dark"]}"/>
      <!-- Expanding rhythmic vibration arcs -->
      <circle cx="400" cy="236" r="168" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="8 10" opacity="0.32"/>
      <circle cx="400" cy="236" r="118" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.38"/>
      <!-- Pair of bongo drums connected by bridge -->
      <g transform="translate(400, 246)">
        {halo(-82, -26, 72, pal["accent"], 0.4, 0.16)}
        {halo(82, -20, 62, pal["accent"], 0.4, 0.16)}
        <rect x="-26" y="-8" width="52" height="28" rx="6" fill="{pal["cream"]}"/>
        <!-- Left larger drum -->
        <polygon points="-148,-46 -18,-46 -38,88 -128,88" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <ellipse cx="-83" cy="-46" rx="65" ry="18" fill="{pal["accent"]}"/>
        <ellipse cx="-83" cy="-46" rx="44" ry="11" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.7"/>
        <!-- Right smaller drum -->
        <polygon points="24,-34 134,-34 118,88 40,88" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <ellipse cx="79" cy="-34" rx="55" ry="15" fill="{pal["accent"]}"/>
        <ellipse cx="79" cy="-34" rx="36" ry="9" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.7"/>
      </g>
      {star4(236, 118, 12, pal["accent"])}
      {star4(528, 142, 10, pal["cream"])}
    ''')


def _s180_07(pal: dict) -> str:
    """Radiant green forward heartbeat pulse lifting a joyful group of silhouettes."""
    figs = (
        figure(216, 206, pal["soft"], 0.8)
        + figure(312, 192, pal["cream"], 0.9)
        + figure(400, 178, pal["accent"], 1.0)
        + figure(488, 192, pal["cream"], 0.9)
        + figure(584, 206, pal["soft"], 0.8)
    )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {halo(400, 186, 152, pal["accent"], 0.36, 0.14)}
      <!-- Continuous glowing forward pulse line rising across horizon -->
      <polyline points="68,142 224,142 262,142 292,76 328,176 358,108 386,142 548,142 732,142"
                fill="none" stroke="{pal["accent"]}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="746,142 722,126 722,158" fill="{pal["accent"]}"/>
      {figs}
      {star4(400, 88, 16, pal["cream"])}
    ''')


# ==============================================================================
# EXPORT DICTIONARY
# ==============================================================================

SCENES_BY_BOOK: dict[int, list] = {
    20: [
        _s020_01, _s020_02, _s020_03, _s020_04, _s020_05, _s020_06, _s020_07,
    ],
    69: [
        _s069_01, _s069_02, _s069_03, _s069_04, _s069_05, _s069_06, _s069_07,
        _s069_08, _s069_09,
    ],
    108: [
        _s108_01, _s108_02, _s108_03, _s108_04, _s108_05, _s108_06, _s108_07,
    ],
    127: [
        _s127_01, _s127_02, _s127_03, _s127_04, _s127_05, _s127_06, _s127_07,
    ],
    146: [
        _s146_01, _s146_02, _s146_03, _s146_04, _s146_05, _s146_06, _s146_07,
    ],
    160: [
        _s160_01, _s160_02, _s160_03, _s160_04, _s160_05, _s160_06, _s160_07,
    ],
    180: [
        _s180_01, _s180_02, _s180_03, _s180_04, _s180_05, _s180_06, _s180_07,
    ],
}
