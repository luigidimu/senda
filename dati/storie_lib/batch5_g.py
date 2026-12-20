"""Editorial 16:9 SVG story scenes — Batch 5G.

Books:
- 88:  Pensare per sistemi (10 scenes)
- 106: Il dilemma dell'innovatore (7 scenes)
- 118: Big Magic (7 scenes)
- 138: Walden, ovvero Vita nei boschi (7 scenes)
- 156: Vita 3.0 (7 scenes)
- 176: L'educazione (7 scenes)
"""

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
# Book 88 — Pensare per sistemi (Donella H. Meadows) — 10 scenes
# ---------------------------------------------------------------------------

def _s088_01(pal: dict) -> str:
    """Stock e flussi: bathtub with inflow faucet, rising water stock, narrow drain."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Faucet pipe inflow (upper left) -->
      <path d="M 96 92 L 244 92 Q 268 92 268 116 L 268 134" fill="none" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
      <rect x="248" y="130" width="40" height="10" rx="4" fill="{pal["cream"]}"/>
      <rect x="192" y="64" width="38" height="14" rx="5" fill="{pal["accent"]}"/>
      <line x1="211" y1="78" x2="211" y2="92" stroke="{pal["accent"]}" stroke-width="6"/>
      <!-- Thick inflow stream -->
      <path d="M 260 140 L 276 140 L 278 264 L 258 264 Z" fill="{pal["accent"]}" opacity="0.9"/>
      {halo(268, 250, 28, pal["accent"], 0.48, 0.16)}
      <!-- Bathtub body -->
      <path d="M 164 218 L 636 218 L 606 322 Q 596 346 566 346 L 234 346 Q 204 346 194 322 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Stock water filling inside -->
      <path d="M 176 244 Q 290 232 400 244 T 624 244 L 600 322 Q 592 338 566 338 L 234 338 Q 208 338 200 322 Z"
            fill="{pal["accent_soft"]}" opacity="0.82"/>
      <!-- Water surface waves & rising indicator arrows -->
      <path d="M 192 248 Q 296 236 400 248 T 608 248" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.72"/>
      <path d="M 380 286 L 396 266 L 412 286" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity="0.7"/>
      <path d="M 432 300 L 448 280 L 464 300" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity="0.45"/>
      <!-- Tub rim & feet -->
      <rect x="148" y="210" width="504" height="14" rx="7" fill="{pal["cream"]}"/>
      <rect x="234" y="346" width="24" height="26" rx="6" fill="{pal["muted"]}"/>
      <rect x="542" y="346" width="24" height="26" rx="6" fill="{pal["muted"]}"/>
      <!-- Overflow droplets on right rim -->
      <path d="M 642 222 Q 664 246 654 282" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="654" cy="300" r="6" fill="{pal["accent"]}"/>
      <!-- Narrow drain outflow -->
      <rect x="498" y="346" width="20" height="22" fill="{pal["cream"]}" opacity="0.65"/>
      <line x1="508" y1="368" x2="508" y2="404" stroke="{pal["soft"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="508" cy="414" r="4" fill="{pal["soft"]}"/>
    ''')


def _s088_02(pal: dict) -> str:
    """Circoli che rinforzano: microphone feeding speaker in amplifying spiral loop."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 206, 152, pal["accent"], 0.28, 0.10)}
      <!-- Amplifying circular feedback loop -->
      <path d="M 272 126 A 144 144 0 0 1 536 134" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="546,146 524,136 544,122" fill="{pal["accent"]}"/>
      <path d="M 526 286 A 144 144 0 0 1 264 278" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="10 8" opacity="0.72"/>
      <polygon points="254,266 276,276 256,290" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Expanding sound waves between mic and speaker -->
      <path d="M 304 166 Q 328 206 304 246" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
      <path d="M 332 146 Q 368 206 332 266" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4" opacity="0.6"/>
      <path d="M 366 124 Q 416 206 366 288" fill="none" stroke="{pal["accent"]}" stroke-width="6" opacity="0.82"/>
      <path d="M 408 106 Q 468 206 408 306" fill="none" stroke="{pal["accent"]}" stroke-width="8" opacity="0.95"/>
      <!-- Left: Microphone on stand -->
      <rect x="196" y="156" width="44" height="72" rx="22" fill="{pal["cream"]}"/>
      <line x1="204" y1="184" x2="232" y2="184" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="204" y1="196" x2="232" y2="196" stroke="{pal["shadow"]}" stroke-width="3"/>
      <path d="M 184 202 A 34 34 0 0 0 252 202" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="218" y1="236" x2="218" y2="366" stroke="{pal["muted"]}" stroke-width="6"/>
      <rect x="176" y="362" width="84" height="12" rx="6" fill="{pal["cream"]}" opacity="0.8"/>
      <!-- Right: Speaker cabinet -->
      <rect x="526" y="102" width="128" height="270" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="590" cy="170" r="34" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <circle cx="590" cy="170" r="12" fill="{pal["accent"]}"/>
      <circle cx="590" cy="278" r="46" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="590" cy="278" r="16" fill="{pal["cream"]}" opacity="0.85"/>
    ''')


def _s088_03(pal: dict) -> str:
    """Circoli che bilanciano: thermostat dial balancing boiler flame toward flat target."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Equilibrium target line across right -->
      <line x1="330" y1="172" x2="720" y2="172" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
      <!-- Damping oscillation wave settling onto equilibrium -->
      <path d="M 340 248 Q 378 86 416 172 T 492 172 T 568 172 T 644 172 L 714 172"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="714" cy="172" r="9" fill="{pal["accent"]}"/>
      <!-- Left: Wall thermostat dial -->
      {halo(206, 172, 108, pal["accent"], 0.36, 0.12)}
      <circle cx="206" cy="172" r="80" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="206" cy="172" r="64" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="8 6"/>
      <path d="M 156 140 A 60 60 0 0 1 256 140" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="206" y1="172" x2="206" y2="118" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="206" cy="172" r="10" fill="{pal["accent"]}"/>
      <!-- Connecting control loop arcs -->
      <path d="M 206 258 L 206 312 Q 206 334 228 334 L 392 334" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.6"/>
      <!-- Bottom boiler flame unit -->
      <rect x="404" y="294" width="128" height="78" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 468 352 C 446 346 446 322 468 304 C 490 322 490 346 468 352 Z" fill="{pal["accent"]}"/>
      <path d="M 468 350 C 458 346 458 332 468 322 C 478 332 478 346 468 350 Z" fill="{pal["cream"]}"/>
      <!-- Feedback arrow from boiler back up to wave -->
      <line x1="468" y1="286" x2="468" y2="214" stroke="{pal["accent_soft"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <polygon points="468,202 458,220 478,220" fill="{pal["accent_soft"]}"/>
    ''')


def _s088_04(pal: dict) -> str:
    """I ritardi ingannano: hotel shower dial, delay pipe, oscillating cold/hot stream."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Left: Manual shower knob with harsh swing arc -->
      <circle cx="152" cy="242" r="54" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 110 212 A 54 54 0 0 1 194 212" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="152" y1="242" x2="188" y2="206" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="152" cy="242" r="10" fill="{pal["cream"]}"/>
      <!-- Delay pipe looping upward with hourglass dot -->
      <path d="M 152 184 L 152 88 Q 152 64 176 64 L 542 64 Q 566 64 566 88 L 566 116"
            fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="358" cy="64" r="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="348,52 368,52 358,64" fill="{pal["accent"]}"/>
      <polygon points="348,76 368,76 358,64" fill="{pal["cream"]}" opacity="0.7"/>
      <!-- Shower head -->
      <path d="M 520 138 Q 566 100 612 138 Z" fill="{pal["cream"]}"/>
      <!-- Oscillating cold/hot water wave falling sharply -->
      <path d="M 540 150 Q 500 198 564 238 T 558 318 T 566 376" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 588 150 Q 626 198 574 246 T 594 328 T 582 376" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" opacity="0.82"/>
      <!-- Center wild oscillation chart band -->
      <rect x="242" y="182" width="218" height="122" rx="12" fill="{pal["shadow"]}" opacity="0.65" stroke="{pal["muted"]}" stroke-width="2"/>
      <line x1="258" y1="242" x2="444" y2="242" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.45"/>
      <polyline points="260,282 292,196 326,290 362,194 398,286 432,198"
                fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    ''')


def _s088_05(pal: dict) -> str:
    """I punti di leva: small rule shift at the fulcrum lifting retained clients high."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Dim ineffective side tinkering dots -->
      <g opacity="0.36">
        <circle cx="146" cy="242" r="10" fill="{pal["muted"]}"/>
        <circle cx="176" cy="256" r="7" fill="{pal["muted"]}"/>
        <circle cx="122" cy="264" r="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Fulcrum triangle (the single high-leverage rule) -->
      {halo(482, 314, 52, pal["accent"], 0.55, 0.2)}
      <polygon points="482,292 444,378 520,378" fill="{pal["accent"]}"/>
      <circle cx="482" cy="296" r="10" fill="{pal["cream"]}"/>
      <!-- Tilted lever plank -->
      <g transform="translate(482, 296) rotate(-18)">
        <rect x="-356" y="-10" width="560" height="20" rx="8" fill="{pal["cream"]}"/>
        <!-- Small golden key/rule weight pushing right end down -->
        <circle cx="172" cy="-34" r="24" fill="{pal["accent"]}"/>
        {star4(172, -34, 12, pal["cream"])}
      </g>
      <!-- Cluster of loyal client orbs lifted joyfully high on left -->
      <g transform="translate(184, 210)">
        {halo(0, -18, 72, pal["accent"], 0.36, 0.14)}
        <circle cx="-34" cy="0" r="20" fill="{pal["cream"]}"/>
        <circle cx="12" cy="-24" r="26" fill="{pal["accent"]}"/>
        <circle cx="44" cy="8" r="18" fill="{pal["cream"]}" opacity="0.9"/>
        {checkmark(12, -24, 16, pal["accent"], pal["cream"])}
      </g>
      <!-- Subtle arc indicating lift -->
      <path d="M 102 318 A 140 140 0 0 1 136 226" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <polygon points="140,214 124,230 146,236" fill="{pal["accent"]}"/>
    ''')


def _s088_06(pal: dict) -> str:
    """Le trappole tipiche: shared lake overcrowded by fishing boats over shrinking fish pool."""
    boats = [
        (178, 128, 32), (326, 94, 64), (504, 102, 118),
        (634, 174, 152), (618, 292, 206), (446, 336, 260),
        (256, 322, 302), (144, 238, 356),
    ]
    boat_svg = []
    for bx, by, ang in boats:
        boat_svg.append(
            f'<g transform="translate({bx},{by}) rotate({ang})">'
            f'<path d="M -26 -10 Q 10 -12 30 0 Q 10 12 -26 10 Z" fill="{pal["cream"]}" opacity="0.9"/>'
            f'<circle cx="-4" cy="0" r="4" fill="{pal["shadow"]}"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      <!-- Shared lake basin -->
      <ellipse cx="400" cy="225" rx="340" ry="178" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.92"/>
      <ellipse cx="400" cy="225" rx="250" ry="128" fill="{pal["bg_mid"]}" opacity="0.65"/>
      <!-- Tiny shrinking fish resource in center -->
      {halo(400, 225, 68, pal["accent"], 0.5, 0.16)}
      <circle cx="400" cy="225" r="56" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 6"/>
      <g transform="translate(384, 212)">
        <path d="M 18 0 Q 4 -10 -10 0 Q 4 10 18 0 Z" fill="{pal["accent"]}"/>
        <polygon points="-9,0 -18,-7 -18,7" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(418, 238) scale(-0.9, 0.9)">
        <path d="M 18 0 Q 4 -10 -10 0 Q 4 10 18 0 Z" fill="{pal["cream"]}"/>
        <polygon points="-9,0 -18,-7 -18,7" fill="{pal["cream"]}"/>
      </g>
      <!-- Converging boats crowding toward the center -->
      {"".join(boat_svg)}
    ''')


def _s088_07(pal: dict) -> str:
    """Il tutto supera le parti: scattered watch gears vs working interlocking clock."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Disassembled watch parts resting flat -->
      <g opacity="0.72">
        <rect x="82" y="294" width="236" height="14" rx="5" fill="{pal["muted"]}" opacity="0.45"/>
        {gear(134, 196, 36, 26, 10, pal["muted"], pal["bg_dark"])}
        {gear(234, 250, 28, 20, 8, pal["soft"], pal["bg_dark"])}
        {gear(268, 152, 22, 16, 8, pal["muted"], pal["bg_dark"])}
        <circle cx="152" cy="272" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
        <path d="M 192 168 A 20 20 0 1 1 214 196 A 12 12 0 1 1 196 184" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>
      </g>
      <!-- RIGHT: Interlocking assembled clock telling time -->
      <g transform="translate(600, 210)">
        {halo(0, 0, 144, pal["accent"], 0.42, 0.14)}
        <circle cx="0" cy="0" r="118" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="0" cy="0" r="102" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.6"/>
        <!-- Interlocking internal gears -->
        {gear(-30, 18, 42, 32, 10, pal["accent_soft"], pal["shadow"], pal["cream"])}
        {gear(34, -18, 34, 25, 8, pal["muted"], pal["shadow"], pal["accent"])}
        <!-- Crisp clock hands -->
        <line x1="0" y1="0" x2="0" y2="-70" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="48" y2="28" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="9" fill="{pal["cream"]}"/>
        <!-- Hour ticks -->
        <circle cx="0" cy="-94" r="4" fill="{pal["cream"]}"/>
        <circle cx="94" cy="0" r="4" fill="{pal["cream"]}"/>
        <circle cx="0" cy="94" r="4" fill="{pal["cream"]}"/>
        <circle cx="-94" cy="0" r="4" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s088_08(pal: dict) -> str:
    """Il fattore limitante: abundant fertilizer poured in dark room vs narrow sun/water bottleneck."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Dark enclosing room on left with unused fertilizer jar -->
      <rect x="64" y="64" width="388" height="308" rx="14" fill="{pal["shadow"]}" opacity="0.72" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Overflowing fertilizer jug (abundant resource) -->
      <g transform="translate(116, 134)">
        {jar(0, 0, 84, 118, pal["muted"], pal["bg_mid"], False)}
        <circle cx="42" cy="48" r="14" fill="{pal["muted"]}" opacity="0.65"/>
        <circle cx="30" cy="82" r="12" fill="{pal["muted"]}" opacity="0.65"/>
        <circle cx="54" cy="90" r="10" fill="{pal["muted"]}" opacity="0.65"/>
      </g>
      <!-- Narrow glowing aperture window on right letting in scarce sun & water -->
      <rect x="524" y="64" width="16" height="308" rx="4" fill="{pal["cream"]}" opacity="0.8"/>
      <polygon points="540,118 740,56 740,264 540,214" fill="{pal["accent"]}" opacity="0.22"/>
      <polygon points="524,132 326,276 326,372 524,210" fill="{pal["accent"]}" opacity="0.16"/>
      {halo(646, 126, 48, pal["accent"], 0.55, 0.2)}
      <circle cx="646" cy="126" r="24" fill="{pal["accent"]}"/>
      <!-- Small potted tomato plant waiting for the scarce sunbeam -->
      <g transform="translate(332, 372)">
        <polygon points="-44,-66 44,-66 32,0 -32,0" fill="{pal["accent_soft"]}"/>
        <rect x="-50" y="-76" width="100" height="14" rx="5" fill="{pal["cream"]}"/>
        <line x1="0" y1="-76" x2="0" y2="-156" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <ellipse cx="-26" cy="-114" rx="22" ry="10" transform="rotate(-24 -26 -114)" fill="{pal["muted"]}"/>
        <ellipse cx="26" cy="-126" rx="24" ry="11" transform="rotate(24 26 -126)" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-164" r="14" fill="{pal["accent"]}"/>
      </g>
      <!-- Single falling water droplet through gap -->
      <path d="M 480 184 Q 466 206 480 218 Q 494 206 480 184 Z" fill="{pal["cream"]}"/>
    ''')


def _s088_09(pal: dict) -> str:
    """La resilienza batte l'efficienza: tight brittle stack vs spacious buffered grid."""
    left_blocks = "".join(
        f'<rect x="{90 + i * 44}" y="{198 + (i * 12 if i >= 2 else 0)}" width="36" height="132" rx="4" '
        f'fill="{pal["muted"] if i < 2 else pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2" '
        f'transform="rotate({0 if i < 2 else (i - 1) * 14} {108 + i * 44} 330)"/>'
        for i in range(5)
    )
    right_slots = []
    for r in range(2):
        for c in range(3):
            rx = 468 + c * 92
            ry = 158 + r * 92
            is_buf = (r == 0 and c == 1) or (r == 1 and c == 2)
            col = pal["accent"] if is_buf else pal["cream"]
            fill = pal["bg_mid"] if is_buf else pal["shadow"]
            dash = 'stroke-dasharray="6 5"' if is_buf else ""
            right_slots.append(
                f'<rect x="{rx}" y="{ry}" width="66" height="66" rx="12" fill="{fill}" stroke="{col}" stroke-width="3" {dash}/>'
            )
            if is_buf:
                right_slots.append(f'<circle cx="{rx + 33}" cy="{ry + 33}" r="12" fill="{pal["accent"]}" opacity="0.85"/>')
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Fragile packed dominoes collapsing after one shock -->
      <path d="M 52 214 L 84 214" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="94,214 78,204 78,224" fill="{pal["accent"]}"/>
      {left_blocks}
      <!-- RIGHT: Resilient spaced grid with glowing buffer margins -->
      {halo(592, 232, 134, pal["accent"], 0.25, 0.08)}
      <path d="M 424 192 L 456 192" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="466,192 450,182 450,202" fill="{pal["accent"]}"/>
      {"".join(right_slots)}
      {checkmark(688, 108, 22, pal["accent"], pal["cream"])}
    ''')


def _s088_10(pal: dict) -> str:
    """Danzare con i sistemi: serene figure moving in rhythm along a curving river."""
    return wrap_svg(f'''
      <!-- Layered sweeping river across frame -->
      <path d="M 0 270 Q 160 198 340 272 T 680 264 L 800 242 L 800 374 Q 620 402 440 356 T 0 364 Z"
            fill="{pal["shadow"]}" opacity="0.8"/>
      <path d="M 0 296 Q 160 228 340 296 T 680 290 L 800 268" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5" opacity="0.85"/>
      <path d="M 0 326 Q 170 258 360 326 T 720 318 L 800 302" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
      <!-- Graceful rhythm arcs above the river -->
      <path d="M 160 146 Q 290 66 420 142 T 680 128" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 9" opacity="0.72"/>
      {halo(400, 178, 96, pal["accent"], 0.35, 0.12)}
      <!-- Center dancing balanced figure riding the rhythm -->
      {figure(400, 118, pal["cream"], 0.92)}
      <!-- Flowing ribbon scarf trailing with current -->
      <path d="M 374 166 Q 318 140 256 178 T 156 154" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 426 166 Q 486 126 552 162 T 658 134" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" opacity="0.75"/>
      <!-- Stepping ripples on water -->
      <ellipse cx="400" cy="306" rx="68" ry="12" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.55"/>
      <ellipse cx="400" cy="306" rx="108" ry="18" fill="none" stroke="{pal["accent"]}" stroke-width="1.8" opacity="0.4"/>
    ''')


# ---------------------------------------------------------------------------
# Book 106 — Il dilemma dell'innovatore (Clayton M. Christensen) — 7 scenes
# ---------------------------------------------------------------------------

def _s106_01(pal: dict) -> str:
    """I dischi rigidi: shrinking hard-drive platters 14 -> 8 -> 5.25 -> 3.5 rising."""
    drives = [
        (144, 242, 86, pal["muted"], 0.42),
        (338, 224, 62, pal["soft"], 0.6),
        (498, 206, 44, pal["cream"], 0.85),
        (634, 186, 30, pal["accent"], 1.0),
    ]
    items = []
    for cx, cy, r, col, op in drives:
        items.append(
            f'<g opacity="{op}">'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{pal["shadow"]}" stroke="{col}" stroke-width="5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.34:.1f}" fill="{col}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.12:.1f}" fill="{pal["bg_dark"]}"/>'
            f'<line x1="{cx + r * 0.82:.1f}" y1="{cy + r * 0.82:.1f}" x2="{cx + r * 0.28:.1f}" y2="{cy + r * 0.28:.1f}" '
            f'stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle rising progression arc -->
      <path d="M 144 336 Q 380 288 634 226" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="7 8" opacity="0.65"/>
      {halo(634, 186, 78, pal["accent"], 0.5, 0.18)}
      {"".join(items)}
      {star4(690, 124, 14, pal["accent"])}
    ''')


def _s106_02(pal: dict) -> str:
    """Innovazione che migliora e innovazione che rompe: classic Christensen crossing curves."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Axes -->
      <line x1="92" y1="68" x2="92" y2="374" stroke="{pal["cream"]}" stroke-width="3" opacity="0.7"/>
      <line x1="92" y1="374" x2="722" y2="374" stroke="{pal["cream"]}" stroke-width="3" opacity="0.7"/>
      <!-- Mainstream market demand band -->
      <rect x="94" y="164" width="618" height="72" fill="{pal["cream"]}" opacity="0.09"/>
      <line x1="94" y1="164" x2="712" y2="164" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.35"/>
      <line x1="94" y1="236" x2="712" y2="236" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.35"/>
      <!-- Sustaining curve (high & overshooting) -->
      <path d="M 124 202 Q 360 132 690 78" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="690" cy="78" r="9" fill="{pal["muted"]}"/>
      <!-- Disruptive curve (starts low, overtakes mainstream) -->
      <path d="M 124 342 Q 360 328 492 204 T 690 120" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="124" cy="342" r="9" fill="{pal["accent"]}"/>
      {halo(512, 192, 42, pal["accent"], 0.55, 0.2)}
      <circle cx="512" cy="192" r="10" fill="{pal["cream"]}"/>
      <circle cx="690" cy="120" r="12" fill="{pal["accent"]}"/>
    ''')


def _s106_03(pal: dict) -> str:
    """Le acciaierie piccole: mini-mill climbing staircase from rebar to high-end steel."""
    steps = [(240, 316, 108), (348, 256, 108), (456, 196, 108), (564, 136, 132)]
    stair_svg = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{376 - y}" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
        for x, y, w in steps
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Giant static old steel mill left -->
      <g opacity="0.52">
        <rect x="76" y="132" width="124" height="244" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="102" y="70" width="24" height="62" fill="{pal["muted"]}"/>
        <rect x="148" y="88" width="24" height="44" fill="{pal["muted"]}"/>
      </g>
      <!-- Ascending market staircase -->
      {stair_svg}
      <!-- Bottom step: small electric arc & rebar rods -->
      <rect x="266" y="294" width="56" height="8" rx="3" fill="{pal["accent_soft"]}"/>
      <rect x="266" y="282" width="56" height="8" rx="3" fill="{pal["accent_soft"]}"/>
      <!-- Rising arrow trajectory climbing steps -->
      <polyline points="294,274 402,218 510,158 626,102" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="640,94 614,92 628,116" fill="{pal["accent"]}"/>
      <!-- High-tier radiant steel I-beam crowning top -->
      {halo(630, 108, 52, pal["accent"], 0.45, 0.16)}
      <rect x="590" y="96" width="80" height="8" rx="2" fill="{pal["cream"]}"/>
      <rect x="590" y="116" width="80" height="8" rx="2" fill="{pal["cream"]}"/>
      <rect x="618" y="104" width="24" height="12" fill="{pal["accent"]}"/>
    ''')


def _s106_04(pal: dict) -> str:
    """I mercati piccoli non bastano: giant corporate blocks ignoring a tiny glowing seedling."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Sightline threshold dashed horizontally -->
      <line x1="60" y1="226" x2="740" y2="226" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="8 8" opacity="0.4"/>
      <!-- Massive revenue pillar dominating left -->
      <rect x="116" y="76" width="168" height="300" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="140" y="108" width="120" height="44" rx="5" fill="{pal["muted"]}" opacity="0.65"/>
      <rect x="140" y="168" width="120" height="44" rx="5" fill="{pal["muted"]}" opacity="0.65"/>
      <rect x="140" y="228" width="120" height="44" rx="5" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="140" y="288" width="120" height="44" rx="5" fill="{pal["muted"]}" opacity="0.35"/>
      <!-- Giant corporate gaze looking straight past small market -->
      <line x1="284" y1="128" x2="690" y2="128" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.36"/>
      <polygon points="704,128 682,116 682,140" fill="{pal["cream"]}" opacity="0.36"/>
      <!-- Tiny glowing emerging market sprout below the threshold -->
      <g transform="translate(556, 376)">
        {halo(0, -48, 64, pal["accent"], 0.55, 0.2)}
        <path d="M 0 0 L 0 -58" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <ellipse cx="-24" cy="-40" rx="22" ry="11" transform="rotate(-28 -24 -40)" fill="{pal["accent"]}"/>
        <ellipse cx="24" cy="-54" rx="22" ry="11" transform="rotate(28 24 -54)" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-70" r="9" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s106_05(pal: dict) -> str:
    """Un gruppo separato: rigid corporate HQ bridged to an agile glowing side pod."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: Heavy rigid corporate grid -->
      <rect x="86" y="106" width="246" height="266" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      {"".join(f'<rect x="{114 + c * 68}" y="{138 + r * 64}" width="46" height="42" rx="4" fill="{pal["muted"]}" opacity="0.35"/>' for r in range(3) for c in range(3))}
      <!-- Thin dashed autonomy bridge -->
      <line x1="332" y1="262" x2="452" y2="262" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <circle cx="392" cy="262" r="10" fill="{pal["accent"]}"/>
      <!-- Right: Separate protected agile glass pod -->
      {halo(576, 224, 134, pal["accent"], 0.42, 0.14)}
      <circle cx="576" cy="236" r="108" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <!-- Agile rocket/orb launching inside -->
      <path d="M 576 164 Q 608 210 600 264 L 552 264 Q 544 210 576 164 Z" fill="{pal["cream"]}"/>
      <circle cx="576" cy="216" r="11" fill="{pal["accent"]}"/>
      <polygon points="552,252 532,276 554,274" fill="{pal["accent"]}"/>
      <polygon points="600,252 620,276 598,274" fill="{pal["accent"]}"/>
      <path d="M 564 272 L 576 308 L 588 272 Z" fill="{pal["accent"]}"/>
    ''')


def _s106_06(pal: dict) -> str:
    """Più di quanto serve: towering excess desktop vs sleek simple device under need line."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- User need ceiling line -->
      <line x1="70" y1="204" x2="730" y2="204" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="10 8"/>
      <!-- Left: Bloated excess desktop tower towering above ceiling -->
      <g opacity="0.72">
        <rect x="148" y="68" width="136" height="308" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="172" y="96" width="88" height="24" rx="4" fill="{pal["muted"]}"/>
        <rect x="172" y="136" width="88" height="24" rx="4" fill="{pal["muted"]}"/>
        <rect x="172" y="176" width="88" height="24" rx="4" fill="{pal["muted"]}"/>
        <rect x="172" y="216" width="88" height="24" rx="4" fill="{pal["muted"]}"/>
        <rect x="172" y="256" width="88" height="82" rx="6" fill="{pal["bg_mid"]}"/>
      </g>
      <!-- Right: Sleek compact glowing device fitting right at the sweet spot -->
      {halo(562, 266, 112, pal["accent"], 0.4, 0.14)}
      <rect x="466" y="228" width="192" height="122" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <rect x="444" y="350" width="236" height="16" rx="8" fill="{pal["cream"]}"/>
      {checkmark(562, 289, 28, pal["accent"], pal["cream"])}
    ''')


def _s106_07(pal: dict) -> str:
    """Buona gestione, cattivo risultato: polished KPI podium above rising disruptive wave."""
    return wrap_svg(f'''
      {floor_band(pal, 316)}
      <!-- Above floor: textbook management pedestal & rising bars -->
      <rect x="180" y="224" width="66" height="92" rx="6" fill="{pal["muted"]}" opacity="0.65"/>
      <rect x="276" y="178" width="66" height="138" rx="6" fill="{pal["soft"]}"/>
      <rect x="372" y="132" width="66" height="184" rx="6" fill="{pal["cream"]}"/>
      <rect x="468" y="92" width="66" height="224" rx="6" fill="{pal["cream"]}"/>
      {halo(501, 74, 42, pal["accent"], 0.45, 0.16)}
      {star4(501, 74, 18, pal["accent"])}
      <!-- Below floorboards: unseen sweeping disruption wave overtaking from beneath -->
      <path d="M 60 398 Q 220 388 380 356 T 668 274 L 740 242" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="756,232 726,230 742,258" fill="{pal["accent"]}"/>
      <circle cx="228" cy="384" r="7" fill="{pal["accent"]}"/>
      <circle cx="468" cy="336" r="9" fill="{pal["accent"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 118 — Big Magic (Elizabeth Gilbert) — 7 scenes
# ---------------------------------------------------------------------------

def _s118_01(pal: dict) -> str:
    """Le idee cercano qualcuno: winged idea orb flying from paused desk to open hands."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Paused writer figure turned away -->
      {figure(176, 174, pal["muted"], 0.85, 0.65)}
      <!-- Right: Open receptive creator glowing -->
      {figure(624, 174, pal["cream"], 0.9)}
      <!-- Sweeping flight arc of the traveling idea -->
      <path d="M 196 146 Q 400 44 596 146" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 9"/>
      <!-- Glowing winged idea orb in center flight -->
      <g transform="translate(400, 118)">
        {halo(0, 0, 74, pal["accent"], 0.48, 0.18)}
        <path d="M -22 -4 Q -68 -48 -84 -4 Q -52 16 -22 8 Z" fill="{pal["cream"]}" opacity="0.9"/>
        <path d="M 22 -4 Q 68 -48 84 -4 Q 52 16 22 8 Z" fill="{pal["cream"]}" opacity="0.9"/>
        <circle cx="0" cy="0" r="24" fill="{pal["accent"]}"/>
        {star4(0, 0, 12, pal["cream"])}
      </g>
      <!-- Trail sparkles -->
      {star4(288, 108, 9, pal["cream"])}
      {star4(514, 112, 11, pal["accent"])}
    ''')


def _s118_02(pal: dict) -> str:
    """La paura in macchina: car driving smoothly with bold driver and quiet fear in backseat."""
    return wrap_svg(f'''
      <!-- Rolling night road hills -->
      <path d="M 0 318 Q 220 264 460 312 T 800 296 L 800 450 L 0 450 Z" fill="{pal["shadow"]}"/>
      <path d="M 0 356 Q 260 318 520 356 T 800 342" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="18 16" opacity="0.45"/>
      <!-- Minimalist car silhouette -->
      <g transform="translate(178, 146)">
        <!-- Headlight beam cone -->
        <polygon points="432,126 620,66 620,194 432,154" fill="{pal["accent"]}" opacity="0.18"/>
        <!-- Body -->
        <path d="M 24 106 L 82 26 Q 94 12 118 12 L 296 12 Q 320 12 336 30 L 380 86 L 424 100 Q 438 106 438 124 L 438 162 L 10 162 L 10 126 Q 10 110 24 106 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
        <!-- Window frame -->
        <path d="M 88 86 L 116 32 L 292 32 L 336 86 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <!-- Divider pillar -->
        <line x1="210" y1="32" x2="210" y2="86" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Backseat: small quiet muted Fear silhouette -->
        <circle cx="152" cy="60" r="14" fill="{pal["muted"]}" opacity="0.72"/>
        <path d="M 134 86 A 18 18 0 0 1 170 86 Z" fill="{pal["muted"]}" opacity="0.72"/>
        <!-- Driver seat: bold glowing driver holding wheel -->
        <circle cx="268" cy="58" r="16" fill="{pal["accent"]}"/>
        <path d="M 248 86 A 20 20 0 0 1 288 86 Z" fill="{pal["accent"]}"/>
        <line x1="306" y1="86" x2="322" y2="62" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Wheels -->
        <circle cx="106" cy="164" r="36" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="106" cy="164" r="14" fill="{pal["accent"]}"/>
        <circle cx="342" cy="164" r="36" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="342" cy="164" r="14" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s118_03(pal: dict) -> str:
    """Segui la curiosità: hummingbird hopping across a gentle trail of glowing flowers."""
    flowers = [(150, 316, pal["muted"]), (310, 272, pal["cream"]), (474, 212, pal["accent"]), (642, 168, pal["accent"])]
    f_svg = []
    for fx, fy, col in flowers:
        f_svg.append(
            f'<line x1="{fx}" y1="{fy}" x2="{fx}" y2="394" stroke="{pal["muted"]}" stroke-width="3"/>'
            f'<circle cx="{fx}" cy="{fy}" r="22" fill="{col}" opacity="0.88"/>'
            f'<circle cx="{fx}" cy="{fy}" r="8" fill="{pal["shadow"]}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 394)}
      <!-- Curved curiosity stepping trail -->
      <path d="M 150 284 Q 230 220 310 238 T 474 176 T 642 130" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8"/>
      {"".join(f_svg)}
      <!-- Radiant hummingbird hovering near the golden flower -->
      <g transform="translate(558, 126)">
        {halo(0, 0, 56, pal["accent"], 0.42, 0.14)}
        <path d="M -26 6 Q -8 -28 24 -12 L 56 -26 L 26 4 Q 0 24 -26 6 Z" fill="{pal["cream"]}"/>
        <path d="M -10 -4 Q -42 -58 -68 -24 Q -36 -4 -10 -4 Z" fill="{pal["accent"]}"/>
        <path d="M -24 8 L -58 34 L -40 4 Z" fill="{pal["cream"]}" opacity="0.8"/>
      </g>
    ''')


def _s118_04(pal: dict) -> str:
    """Non chiedere all'arte di pagarti: solid work-table foundation freeing a weightless golden book."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Lower solid steady foundation platform -->
      <rect x="128" y="294" width="218" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="158" y="312" width="16" height="66" fill="{pal["muted"]}"/>
      <rect x="300" y="312" width="16" height="66" fill="{pal["muted"]}"/>
      <!-- Coffee cup resting solidly on table -->
      <path d="M 192 238 L 258 238 L 250 292 L 200 292 Z" fill="{pal["soft"]}"/>
      <path d="M 256 248 Q 280 248 280 264 Q 280 280 252 280" fill="none" stroke="{pal["soft"]}" stroke-width="6"/>
      <!-- Right: Untethered glowing open book floating effortlessly -->
      <g transform="translate(534, 174)">
        {halo(0, 0, 126, pal["accent"], 0.42, 0.14)}
        <path d="M -108 -34 Q -54 -64 0 -30 L 0 64 Q -54 32 -108 60 Z" fill="{pal["cream"]}"/>
        <path d="M 108 -34 Q 54 -64 0 -30 L 0 64 Q 54 32 108 60 Z" fill="{pal["cream"]}" opacity="0.92"/>
        <line x1="0" y1="-30" x2="0" y2="64" stroke="{pal["accent"]}" stroke-width="5"/>
        {star4(-62, -96, 12, pal["accent"])}
        {star4(76, -86, 14, pal["cream"])}
      </g>
      <!-- Gentle dotted vertical support gap showing freedom from financial pressure -->
      <path d="M 358 292 Q 416 254 446 218" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.6"/>
    ''')


def _s118_05(pal: dict) -> str:
    """Il permesso: discarded stamp frame left dimly vs radiant open doorway welcoming figure."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Abandoned waiting diploma/stamp lying flat on floor -->
      <g transform="translate(116, 304) rotate(-8)" opacity="0.45">
        <rect x="0" y="0" width="128" height="62" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="96" cy="31" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="20" y1="22" x2="66" y2="22" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="20" y1="40" x2="54" y2="40" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- Center-Right: Radiant open arch doorway -->
      {halo(464, 214, 152, pal["accent"], 0.42, 0.14)}
      <path d="M 366 376 L 366 154 A 98 98 0 0 1 562 154 L 562 376 Z" fill="{pal["accent"]}" opacity="0.22" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Open door leaf swung wide -->
      <polygon points="562,154 636,192 636,392 562,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Light path spilling onto floor -->
      <polygon points="366,376 562,376 664,424 316,424" fill="{pal["accent"]}" opacity="0.18"/>
      <!-- Confident figure stepping freely through -->
      {figure(458, 178, pal["cream"], 0.94)}
    ''')


def _s118_06(pal: dict) -> str:
    """Fatto è meglio di perfetto: endless tangled edit loop vs finished checked book."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Endless tangled perfectionism spiral -->
      <g transform="translate(200, 206)" opacity="0.72">
        <rect x="-86" y="-102" width="172" height="204" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 0 0 A 14 14 0 1 1 20 12 A 28 28 0 1 1 -18 24 A 42 42 0 1 1 34 -32 A 58 58 0 1 1 -48 44"
              fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>
      </g>
      <!-- RIGHT: Completed finished book stamped with bright checkmark -->
      <g transform="translate(600, 206)">
        {halo(0, 0, 128, pal["accent"], 0.44, 0.14)}
        <rect x="-86" y="-108" width="172" height="216" rx="12" fill="{pal["cream"]}" transform="rotate(-3)"/>
        <rect x="-58" y="-66" width="116" height="14" rx="5" fill="{pal["shadow"]}" opacity="0.35" transform="rotate(-3)"/>
        <rect x="-58" y="-36" width="92" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.25" transform="rotate(-3)"/>
        <rect x="-58" y="-10" width="108" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.25" transform="rotate(-3)"/>
        {checkmark(0, 56, 36, pal["accent"], pal["cream"])}
        {star4(-94, -108, 12, pal["accent"])}
        {star4(98, -88, 14, pal["cream"])}
      </g>
    ''')


def _s118_07(pal: dict) -> str:
    """Con leggerezza: playful paper planes and buoyant balloon soaring over dark floor."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      {halo(420, 152, 138, pal["accent"], 0.34, 0.12)}
      <!-- Floating glowing balloon -->
      <circle cx="420" cy="146" r="64" fill="{pal["accent"]}"/>
      <polygon points="410,208 430,208 420,224" fill="{pal["accent"]}"/>
      <path d="M 420 224 Q 402 276 428 326 T 412 384" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="4 4" opacity="0.72"/>
      <!-- Paper plane 1 soaring left-up -->
      <g transform="translate(206, 174) rotate(-22)">
        <polygon points="0,0 108,-26 78,22 46,6" fill="{pal["cream"]}"/>
        <polygon points="0,0 78,22 46,6" fill="{pal["accent_soft"]}"/>
      </g>
      <path d="M 88 266 Q 146 244 198 198" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.5"/>
      <!-- Paper plane 2 gliding right-up -->
      <g transform="translate(560, 212) rotate(-14)">
        <polygon points="0,0 118,-28 84,26 52,8" fill="{pal["cream"]}"/>
        <polygon points="0,0 84,26 52,8" fill="{pal["muted"]}"/>
      </g>
      {star4(276, 98, 12, pal["accent"])}
      {star4(618, 108, 16, pal["cream"])}
      {star4(328, 248, 9, pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# Book 138 — Walden, ovvero Vita nei boschi (Henry David Thoreau) — 7 scenes
# ---------------------------------------------------------------------------

def _s138_01(pal: dict) -> str:
    """La capanna sul lago: minimalist cabin glowing by calm mirror lake & pine trees."""
    return wrap_svg(f'''
      <!-- Sky moon -->
      {halo(618, 96, 48, pal["cream"], 0.35, 0.14)}
      <circle cx="618" cy="96" r="26" fill="{pal["cream"]}"/>
      <!-- Pine silhouettes -->
      <polygon points="146,272 192,136 238,272" fill="{pal["shadow"]}"/>
      <polygon points="196,272 234,162 272,272" fill="{pal["bg_dark"]}"/>
      <polygon points="552,272 596,144 640,272" fill="{pal["shadow"]}"/>
      <polygon points="622,272 674,116 726,272" fill="{pal["shadow"]}"/>
      <!-- Walden shore -->
      <rect x="0" y="264" width="800" height="14" fill="{pal["cream"]}" opacity="0.28"/>
      <!-- Calm mirror lake -->
      <rect x="0" y="278" width="800" height="172" fill="{pal["shadow"]}"/>
      <!-- Iconic wooden cabin -->
      <rect x="312" y="184" width="176" height="84" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="292,188 400,118 508,188" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Chimney -->
      <rect x="444" y="122" width="18" height="36" fill="{pal["muted"]}"/>
      <!-- Warm glowing window & door -->
      <rect x="342" y="208" width="40" height="34" rx="3" fill="{pal["accent"]}"/>
      <rect x="418" y="208" width="34" height="60" rx="3" fill="{pal["accent_soft"]}"/>
      <!-- Lake reflection shimmer -->
      <rect x="342" y="302" width="40" height="12" rx="4" fill="{pal["accent"]}" opacity="0.45"/>
      <rect x="336" y="326" width="52" height="8" rx="4" fill="{pal["accent"]}" opacity="0.28"/>
      <rect x="348" y="346" width="28" height="6" rx="3" fill="{pal["accent"]}" opacity="0.18"/>
      <line x1="120" y1="306" x2="278" y2="306" stroke="{pal["cream"]}" stroke-width="2" opacity="0.22"/>
      <line x1="518" y1="336" x2="690" y2="336" stroke="{pal["cream"]}" stroke-width="2" opacity="0.22"/>
    ''')


def _s138_02(pal: dict) -> str:
    """Vivere con intenzione: focused circular lens clearing away noise onto sunrise horizon."""
    noise_dots = [
        (110, 108), (168, 72), (124, 214), (178, 340), (96, 312),
        (648, 86), (710, 148), (694, 274), (642, 356), (724, 346),
    ]
    noise_svg = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{pal["muted"]}" opacity="0.38"/>' for x, y in noise_dots)
    return wrap_svg(f'''
      {noise_svg}
      <!-- Focused circular clarity lens -->
      {halo(400, 224, 152, pal["accent"], 0.42, 0.14)}
      <circle cx="400" cy="224" r="132" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="6"/>
      <!-- Essential crisp horizon & rising sun inside -->
      <path d="M 278 242 L 522 242" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 338 242 A 62 62 0 0 1 462 242 Z" fill="{pal["accent"]}"/>
      <line x1="316" y1="276" x2="484" y2="276" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <line x1="348" y1="302" x2="452" y2="302" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
      <!-- Crosshair ticks -->
      <line x1="400" y1="74" x2="400" y2="108" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="400" y1="340" x2="400" y2="374" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="250" y1="224" x2="284" y2="224" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="516" y1="224" x2="550" y2="224" stroke="{pal["accent"]}" stroke-width="4"/>
    ''')


def _s138_03(pal: dict) -> str:
    """Il costo di una cosa: balance scale weighing grand mansion against draining hourglass."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Scale stand -->
      <rect x="388" y="106" width="24" height="272" rx="6" fill="{pal["cream"]}"/>
      <rect x="316" y="366" width="168" height="16" rx="8" fill="{pal["cream"]}"/>
      <!-- Balanced crossbeam -->
      <line x1="176" y1="128" x2="624" y2="128" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="400" cy="128" r="14" fill="{pal["accent"]}"/>
      <!-- Left pan: Grand mansion -->
      <line x1="176" y1="128" x2="176" y2="246" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 104 246 L 248 246 Q 214 274 176 274 Q 138 274 104 246 Z" fill="{pal["cream"]}"/>
      <rect x="130" y="176" width="92" height="70" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="118,178 176,138 234,178" fill="{pal["muted"]}"/>
      <rect x="162" y="210" width="28" height="36" fill="{pal["accent"]}"/>
      <!-- Right pan: Hourglass (life hours) -->
      <line x1="624" y1="128" x2="624" y2="246" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 552 246 L 696 246 Q 662 274 624 274 Q 586 274 552 246 Z" fill="{pal["cream"]}"/>
      {halo(624, 198, 48, pal["accent"], 0.45, 0.16)}
      <polygon points="592,150 656,150 624,198" fill="{pal["accent"]}"/>
      <polygon points="592,246 656,246 624,198" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="584" y="142" width="80" height="10" rx="4" fill="{pal["cream"]}"/>
      <rect x="584" y="236" width="80" height="10" rx="4" fill="{pal["cream"]}"/>
    ''')


def _s138_04(pal: dict) -> str:
    """Le tre pietre: clean open cabin window tossing three limestone stones outside."""
    return wrap_svg(f'''
      <!-- Cabin interior wall -->
      <rect x="44" y="40" width="712" height="370" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Open window frame revealing calm forest night outside -->
      <rect x="272" y="76" width="388" height="248" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <polygon points="340,324 388,186 436,324" fill="{pal["bg_dark"]}"/>
      <polygon points="522,324 584,158 646,324" fill="{pal["bg_dark"]}"/>
      <circle cx="486" cy="128" r="18" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Clean minimalist empty desk ledge inside -->
      <rect x="92" y="324" width="616" height="22" rx="6" fill="{pal["cream"]}"/>
      <!-- Three smooth limestone stones arcing cleanly out the window -->
      <path d="M 196 312 Q 348 164 562 246" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 8"/>
      <ellipse cx="422" cy="196" rx="22" ry="15" fill="{pal["cream"]}"/>
      <ellipse cx="496" cy="218" rx="18" ry="12" fill="{pal["accent"]}"/>
      <ellipse cx="566" cy="248" rx="16" ry="11" fill="{pal["soft"]}"/>
    ''')


def _s138_05(pal: dict) -> str:
    """La notte in prigione: moonlight through cell bars falling on calm figure reading."""
    bars = "".join(f'<rect x="{356 + i * 36}" y="78" width="10" height="128" rx="4" fill="{pal["shadow"]}"/>' for i in range(4))
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Cell stone wall window -->
      <rect x="336" y="78" width="166" height="128" rx="10" fill="{pal["cream"]}" opacity="0.88"/>
      {bars}
      <!-- Dramatic moonlight shafts angled down onto floor -->
      <polygon points="336,206 502,206 396,376 196,376" fill="{pal["accent"]}" opacity="0.22"/>
      <!-- Calm seated figure bathed in light holding open glowing book -->
      {halo(328, 286, 82, pal["accent"], 0.34, 0.14)}
      <circle cx="312" cy="250" r="24" fill="{pal["cream"]}"/>
      <path d="M 278 376 L 278 310 A 34 34 0 0 1 346 310 L 346 376 Z" fill="{pal["cream"]}"/>
      <!-- Glowing open book in hands -->
      <path d="M 332 308 Q 354 294 374 308 L 374 342 Q 354 328 332 342 Z" fill="{pal["accent"]}"/>
      <path d="M 374 308 Q 394 294 416 308 L 416 342 Q 394 328 374 342 Z" fill="{pal["accent_soft"]}"/>
    ''')


def _s138_06(pal: dict) -> str:
    """Le notizie: tall chaotic stack of repeated newspapers vs single quiet horizon star."""
    papers = "".join(
        f'<rect x="{104 + (i % 2) * 14}" y="{118 + i * 32}" width="176" height="24" rx="4" '
        f'fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>'
        for i in range(8)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Endless repetitive newspaper stack -->
      <g opacity="0.72">
        {papers}
        <line x1="126" y1="130" x2="210" y2="130" stroke="{pal["cream"]}" stroke-width="4" opacity="0.4"/>
        <line x1="140" y1="162" x2="246" y2="162" stroke="{pal["cream"]}" stroke-width="4" opacity="0.4"/>
        <line x1="126" y1="194" x2="220" y2="194" stroke="{pal["cream"]}" stroke-width="4" opacity="0.4"/>
      </g>
      <!-- RIGHT: Quiet wide horizon with one calm star -->
      {halo(600, 148, 86, pal["accent"], 0.42, 0.14)}
      {star4(600, 148, 30, pal["accent"])}
      <line x1="452" y1="292" x2="748" y2="292" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="504" y1="324" x2="696" y2="324" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <line x1="548" y1="350" x2="652" y2="350" stroke="{pal["accent_soft"]}" stroke-width="2.5" opacity="0.5"/>
    ''')


def _s138_07(pal: dict) -> str:
    """Lasciare il bosco: traveler leaving the glowing cabin down a winding path to new horizons."""
    return wrap_svg(f'''
      <!-- Distant sunlit horizon hills -->
      <path d="M 0 282 Q 200 202 420 264 T 800 220 L 800 450 L 0 450 Z" fill="{pal["shadow"]}"/>
      <!-- Rising sun over new paths ahead -->
      {halo(632, 166, 98, pal["accent"], 0.44, 0.16)}
      <circle cx="632" cy="166" r="46" fill="{pal["accent"]}"/>
      <!-- Winding path from small cabin left out toward horizon -->
      <path d="M 164 316 Q 286 352 408 326 T 644 268" fill="none" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round" opacity="0.32"/>
      <path d="M 164 316 Q 286 352 408 326 T 644 268" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 10"/>
      <!-- Small cabin left behind in woods -->
      <rect x="96" y="254" width="84" height="54" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <polygon points="84,256 138,216 192,256" fill="{pal["muted"]}"/>
      <rect x="128" y="274" width="20" height="22" fill="{pal["accent_soft"]}"/>
      <!-- Traveler stepping forward -->
      {figure(396, 224, pal["cream"], 0.78)}
    ''')


# ---------------------------------------------------------------------------
# Book 156 — Vita 3.0 (Max Tegmark) — 7 scenes
# ---------------------------------------------------------------------------

def _s156_01(pal: dict) -> str:
    """La squadra Omega: central AI vault radiating arcs to finance, film, and global nodes."""
    nodes = [(186, 126), (400, 74), (614, 126), (174, 316), (626, 316)]
    edges = "".join(
        f'<line x1="400" y1="226" x2="{nx}" y2="{ny}" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7"/>'
        for nx, ny in nodes
    )
    node_svgs = "".join(
        f'<circle cx="{nx}" cy="{ny}" r="30" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
        f'<circle cx="{nx}" cy="{ny}" r="11" fill="{pal["accent"]}"/>'
        for nx, ny in nodes
    )
    return wrap_svg(f'''
      <circle cx="400" cy="226" r="184" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 9" opacity="0.22"/>
      {edges}
      {node_svgs}
      <!-- Central Prometheus AI core -->
      {halo(400, 226, 94, pal["accent"], 0.5, 0.2)}
      <polygon points="400,152 464,190 464,262 400,300 336,262 336,190" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="226" r="28" fill="{pal["accent"]}"/>
      <circle cx="400" cy="226" r="11" fill="{pal["cream"]}"/>
    ''')


def _s156_02(pal: dict) -> str:
    """Vita 1.0, 2.0 e 3.0: three pedestals showing fixed bacterium, learning human, self-designing entity."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Pedestal 1: Life 1.0 (fixed biological cell) -->
      <rect x="108" y="302" width="144" height="74" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <circle cx="180" cy="226" r="46" fill="{pal["muted"]}" opacity="0.72"/>
      <circle cx="164" cy="212" r="10" fill="{pal["bg_dark"]}" opacity="0.5"/>
      <circle cx="198" cy="236" r="12" fill="{pal["bg_dark"]}" opacity="0.5"/>
      <!-- Pedestal 2: Life 2.0 (human + evolving software gear) -->
      <rect x="328" y="256" width="144" height="120" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {figure(400, 128, pal["cream"], 0.65)}
      <circle cx="400" cy="84" r="18" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 5"/>
      <!-- Pedestal 3: Life 3.0 (self-redesigning hardware + software core) -->
      {halo(620, 134, 92, pal["accent"], 0.45, 0.16)}
      <rect x="548" y="208" width="144" height="168" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="620,66 672,118 620,170 568,118" fill="{pal["cream"]}"/>
      <circle cx="620" cy="118" r="24" fill="{pal["accent"]}"/>
      <circle cx="620" cy="118" r="66" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="10 8"/>
    ''')


def _s156_03(pal: dict) -> str:
    """Competenza, non cattiveria: monumental dam wall towering over a tiny ignored anthill."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Reservoir water behind giant dam -->
      <rect x="44" y="138" width="380" height="238" fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Monumental concrete dam wall -->
      <polygon points="348,86 462,86 584,376 314,376" fill="{pal["cream"]}"/>
      <polygon points="462,86 584,376 528,376 416,86" fill="{pal["muted"]}" opacity="0.45"/>
      <!-- Massive flowing spillway arc -->
      <path d="M 412 138 Q 492 214 520 376" fill="none" stroke="{pal["accent_soft"]}" stroke-width="14" opacity="0.8"/>
      <!-- Tiny fragile anthill below shadow -->
      {halo(668, 356, 44, pal["accent"], 0.48, 0.16)}
      <path d="M 624 376 Q 668 318 712 376 Z" fill="{pal["accent"]}"/>
      <circle cx="668" cy="364" r="6" fill="{pal["shadow"]}"/>
    ''')


def _s156_04(pal: dict) -> str:
    """Re Mida: golden crown casting rays turning bread & goblet solid rigid accent gold."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Regal crown floating above -->
      {halo(400, 126, 84, pal["accent"], 0.48, 0.16)}
      <polygon points="326,158 318,86 364,122 400,66 436,122 482,86 474,158" fill="{pal["accent"]}"/>
      <rect x="326" y="158" width="148" height="16" rx="5" fill="{pal["cream"]}"/>
      <!-- Table -->
      <rect x="164" y="294" width="472" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="218" y="312" width="18" height="54" fill="{pal["muted"]}"/>
      <rect x="564" y="312" width="18" height="54" fill="{pal["muted"]}"/>
      <!-- Downward Midas transform beams -->
      <polygon points="348,174 282,294 352,294 388,174" fill="{pal["accent"]}" opacity="0.16"/>
      <polygon points="452,174 518,294 448,294 412,174" fill="{pal["accent"]}" opacity="0.16"/>
      <!-- Left: Goblet turned rigid block gold -->
      <path d="M 284 232 L 348 232 L 336 270 L 296 270 Z" fill="{pal["accent"]}"/>
      <rect x="310" y="270" width="12" height="24" fill="{pal["accent"]}"/>
      <rect x="292" y="286" width="48" height="8" rx="3" fill="{pal["accent"]}"/>
      <!-- Right: Apple turned solid geometric gold -->
      <circle cx="484" cy="264" r="30" fill="{pal["accent"]}"/>
      <polygon points="484,234 498,216 508,226" fill="{pal["cream"]}"/>
    ''')


def _s156_05(pal: dict) -> str:
    """Lavori per il futuro: three radiant human strengths rising above rigid machine grid."""
    grid = "".join(
        f'<rect x="{84 + c * 64}" y="330" width="46" height="44" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.6"/>'
        for c in range(10)
    )
    return wrap_svg(f'''
      {grid}
      <!-- Medallion 1: Creativity (radiant star) -->
      {halo(196, 178, 72, pal["accent"], 0.4, 0.14)}
      <circle cx="196" cy="178" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      {star4(196, 178, 30, pal["accent"])}
      <!-- Medallion 2: Human connection (linked warm orbs) -->
      {halo(400, 148, 76, pal["accent"], 0.42, 0.16)}
      <circle cx="400" cy="148" r="60" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <circle cx="380" cy="144" r="18" fill="{pal["cream"]}"/>
      <circle cx="420" cy="144" r="18" fill="{pal["accent"]}"/>
      <path d="M 366 178 Q 400 198 434 178" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Medallion 3: Navigating uncertainty (winding path + compass) -->
      {halo(604, 178, 72, pal["accent"], 0.4, 0.14)}
      <circle cx="604" cy="178" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 572 204 Q 588 152 604 178 T 636 150" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="636" cy="150" r="8" fill="{pal["cream"]}"/>
    ''')


def _s156_06(pal: dict) -> str:
    """La conferenza di Asilomar: circular roundtable ringed by 23 glowing principles dots."""
    dots = "".join(
        f'<circle cx="{400 + 168 * math.cos(math.radians(i * (360 / 23) - 90)):.1f}" '
        f'cy="{218 + 168 * math.sin(math.radians(i * (360 / 23) - 90)):.1f}" r="6.5" '
        f'fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
        for i in range(23)
    )
    seats = "".join(
        f'<circle cx="{400 + 124 * math.cos(math.radians(i * 45)):.1f}" '
        f'cy="{218 + 124 * math.sin(math.radians(i * 45)):.1f}" r="14" '
        f'fill="{pal["cream"]}" opacity="0.88"/>'
        for i in range(8)
    )
    return wrap_svg(f'''
      <!-- Distant calm ocean horizon stripes -->
      <line x1="56" y1="362" x2="744" y2="362" stroke="{pal["muted"]}" stroke-width="2" opacity="0.32"/>
      <line x1="112" y1="392" x2="688" y2="392" stroke="{pal["muted"]}" stroke-width="2" opacity="0.22"/>
      <!-- 23 principles protective perimeter ring -->
      <circle cx="400" cy="218" r="168" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.38"/>
      {dots}
      <!-- Roundtable -->
      {halo(400, 218, 86, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="218" r="88" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="218" r="32" fill="{pal["accent"]}"/>
      {checkmark(400, 218, 22, pal["accent"], pal["cream"])}
      {seats}
    ''')


def _s156_07(pal: dict) -> str:
    """La coscienza: cosmic starfield surrounding a glowing inner experience silhouette."""
    stars = [
        (114, 96, 7), (220, 148, 5), (154, 286, 8), (262, 342, 6),
        (566, 98, 9), (684, 152, 6), (636, 294, 7), (712, 346, 5),
    ]
    star_svg = "".join(f'<polygon points="{x},{y - r} {x + r * 0.3:.1f},{y - r * 0.3:.1f} {x + r},{y} {x + r * 0.3:.1f},{y + r * 0.3:.1f} {x},{y + r} {x - r * 0.3:.1f},{y + r * 0.3:.1f} {x - r},{y} {x - r * 0.3:.1f},{y - r * 0.3:.1f}" fill="{pal["muted"]}" opacity="0.65"/>' for x, y, r in stars)
    return wrap_svg(f'''
      {star_svg}
      <!-- Vast empty concentric orbits -->
      <circle cx="400" cy="226" r="190" fill="none" stroke="{pal["cream"]}" stroke-width="1" opacity="0.14"/>
      <circle cx="400" cy="226" r="144" fill="none" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.28"/>
      <!-- Glowing translucent head profile hosting warm inner consciousness -->
      {halo(400, 216, 118, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="196" r="78" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="366" y="268" width="68" height="72" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Warm glowing concentric awareness ripple inside -->
      <circle cx="400" cy="196" r="46" fill="none" stroke="{pal["accent"]}" stroke-width="4" opacity="0.7"/>
      <circle cx="400" cy="196" r="24" fill="{pal["accent"]}"/>
      <circle cx="400" cy="196" r="9" fill="{pal["cream"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 176 — L'educazione (Tara Westover) — 7 scenes
# ---------------------------------------------------------------------------

def _s176_01(pal: dict) -> str:
    """Le montagne dell'Idaho: jagged peaks under stars with isolated valley cabin & fence."""
    stars = [(134, 86), (224, 62), (382, 82), (518, 66), (664, 94), (602, 136)]
    star_svg = "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{pal["cream"]}" opacity="0.72"/>' for x, y in stars)
    return wrap_svg(f'''
      {star_svg}
      <!-- Layered Idaho mountain ridges -->
      <polygon points="40,376 196,124 368,376" fill="{pal["shadow"]}"/>
      <polygon points="228,376 426,96 632,376" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.9"/>
      <polygon points="468,376 628,148 760,376" fill="{pal["shadow"]}"/>
      <!-- Valley floor & isolating boundary fence -->
      {floor_band(pal, 376)}
      {"".join(f'<line x1="{120 + i * 74}" y1="348" x2="{120 + i * 74}" y2="376" stroke="{pal["muted"]}" stroke-width="4"/>' for i in range(9))}
      <line x1="120" y1="358" x2="712" y2="358" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Small isolated home cabin with tiny window light -->
      <rect x="358" y="318" width="84" height="58" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="344,320 400,278 456,320" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="390" y="336" width="20" height="22" fill="{pal["accent"]}"/>
    ''')


def _s176_02(pal: dict) -> str:
    """La discarica: sharp scrapyard crane & jagged metal pile vs medicinal herb jar."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Scrapyard crane & jagged metal heap -->
      <path d="M 96 376 L 146 218 L 214 294 L 254 202 L 326 376 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="112" y1="92" x2="318" y2="128" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="258" y1="118" x2="258" y2="188" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 244 198 A 14 14 0 1 0 272 198" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- RIGHT: Mother's herbal remedy jar -->
      <g transform="translate(528, 178)">
        {halo(72, 92, 108, pal["accent"], 0.4, 0.14)}
        {jar(0, 0, 144, 184, pal["cream"], pal["bg_mid"], True)}
        <line x1="72" y1="164" x2="72" y2="54" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="48" cy="116" rx="22" ry="10" transform="rotate(-32 48 116)" fill="{pal["accent"]}"/>
        <ellipse cx="96" cy="116" rx="22" ry="10" transform="rotate(32 96 116)" fill="{pal["accent"]}"/>
        <ellipse cx="50" cy="76" rx="20" ry="9" transform="rotate(-28 50 76)" fill="{pal["accent_soft"]}"/>
        <ellipse cx="94" cy="76" rx="20" ry="9" transform="rotate(28 94 76)" fill="{pal["accent_soft"]}"/>
        <circle cx="72" cy="48" r="10" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s176_03(pal: dict) -> str:
    """Studiare da sola: late-night desk lamp illuminating secondhand books & focused silhouette."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Desk surface -->
      <rect x="136" y="298" width="528" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="176" y="316" width="18" height="60" fill="{pal["muted"]}"/>
      <rect x="606" y="316" width="18" height="60" fill="{pal["muted"]}"/>
      <!-- Desk lamp & warm light beam -->
      <path d="M 554 298 L 554 152 Q 554 128 526 128 L 468 128" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="434,142 502,142 486,118 450,118" fill="{pal["accent"]}"/>
      <polygon points="434,142 502,142 584,298 292,298" fill="{pal["accent"]}" opacity="0.22"/>
      <!-- Stack of secondhand books -->
      <rect x="196" y="268" width="112" height="28" rx="4" fill="{pal["muted"]}"/>
      <rect x="206" y="240" width="96" height="26" rx="4" fill="{pal["accent_soft"]}"/>
      <rect x="218" y="214" width="84" height="24" rx="4" fill="{pal["cream"]}"/>
      <!-- Open notebook illuminated under cone -->
      <path d="M 346 286 L 478 286 L 496 298 L 328 298 Z" fill="{pal["cream"]}"/>
      {star4(424, 198, 12, pal["accent"])}
      {star4(372, 224, 8, pal["cream"])}
    ''')


def _s176_04(pal: dict) -> str:
    """La parola Olocausto: lecture hall figure bathed in quiet vertical light facing glowing board."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Lecture chalkboard frame -->
      <rect x="164" y="64" width="472" height="176" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      {halo(400, 152, 62, pal["accent"], 0.44, 0.14)}
      <circle cx="400" cy="152" r="28" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
      <line x1="400" y1="152" x2="400" y2="152" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Quiet vertical beam illuminating one student -->
      <polygon points="354,240 446,240 478,376 322,376" fill="{pal["cream"]}" opacity="0.14"/>
      <!-- Dark seated silhouettes left & right -->
      <circle cx="206" cy="316" r="18" fill="{pal["muted"]}" opacity="0.4"/>
      <path d="M 180 376 A 26 26 0 0 1 232 376 Z" fill="{pal["muted"]}" opacity="0.4"/>
      <circle cx="594" cy="316" r="18" fill="{pal["muted"]}" opacity="0.4"/>
      <path d="M 568 376 A 26 26 0 0 1 620 376 Z" fill="{pal["muted"]}" opacity="0.4"/>
      <!-- Center standing figure with hand raised seeking knowledge -->
      <circle cx="400" cy="284" r="22" fill="{pal["cream"]}"/>
      <path d="M 368 376 L 368 334 A 32 32 0 0 1 432 334 L 432 376 Z" fill="{pal["cream"]}"/>
      <line x1="432" y1="330" x2="454" y2="256" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
    ''')


def _s176_05(pal: dict) -> str:
    """Cambridge: soaring Gothic spire & arched gate rising across bridge from receding mountain."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Distant faded mountain left -->
      <polygon points="44,376 172,172 308,376" fill="{pal["muted"]}" opacity="0.34"/>
      <!-- Connecting arched stone bridge -->
      <path d="M 184 376 Q 318 288 452 376 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Soaring Cambridge spire & gate right -->
      {halo(562, 168, 128, pal["accent"], 0.4, 0.14)}
      <rect x="466" y="182" width="192" height="194" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="502,182 562,56 622,182" fill="{pal["cream"]}"/>
      <polygon points="466,182 486,126 506,182" fill="{pal["accent"]}"/>
      <polygon points="618,182 638,126 658,182" fill="{pal["accent"]}"/>
      <!-- Glowing arched doorway -->
      <path d="M 526 376 L 526 284 A 36 36 0 0 1 598 284 L 598 376 Z" fill="{pal["accent"]}"/>
      {star4(562, 134, 14, pal["shadow"])}
    ''')


def _s176_06(pal: dict) -> str:
    """Ricordi diversi: overlapping translucent glass panes showing divergent angles of one event."""
    return wrap_svg(f'''
      <!-- Central shared memory orb -->
      {halo(400, 224, 148, pal["accent"], 0.34, 0.1)}
      <circle cx="400" cy="224" r="36" fill="{pal["accent"]}"/>
      <!-- Pane 1 tilted left -->
      <g transform="translate(268, 218) rotate(-14)">
        <rect x="-78" y="-114" width="156" height="228" rx="12" fill="{pal["shadow"]}" fill-opacity="0.55" stroke="{pal["muted"]}" stroke-width="4"/>
        <circle cx="-12" cy="-6" r="24" fill="{pal["muted"]}" opacity="0.72"/>
      </g>
      <!-- Pane 2 upright center -->
      <g transform="translate(400, 224)">
        <rect x="-82" y="-120" width="164" height="240" rx="12" fill="{pal["bg_mid"]}" fill-opacity="0.38" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="26" fill="{pal["accent"]}"/>
      </g>
      <!-- Pane 3 tilted right -->
      <g transform="translate(532, 230) rotate(14)">
        <rect x="-78" y="-114" width="156" height="228" rx="12" fill="{pal["shadow"]}" fill-opacity="0.55" stroke="{pal["accent_soft"]}" stroke-width="4"/>
        <circle cx="14" cy="8" r="22" fill="{pal["cream"]}" opacity="0.78"/>
      </g>
    ''')


def _s176_07(pal: dict) -> str:
    """Scegliere sé stessi: figure standing on sunlit ridge beneath sweeping clear eye-horizon arc."""
    return wrap_svg(f'''
      <!-- Sweeping radiant eye / open horizon arcs -->
      <path d="M 104 204 Q 400 24 696 204" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 104 204 Q 400 384 696 204" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.45"/>
      {halo(400, 204, 118, pal["accent"], 0.44, 0.16)}
      <!-- Mountain ridge crest -->
      <path d="M 40 416 L 284 268 L 400 292 L 520 264 L 760 416 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Confident tall figure standing clear-eyed on the summit -->
      {figure(400, 146, pal["cream"], 0.94)}
      <!-- Small closed doorway far left behind -->
      <rect x="116" y="348" width="44" height="58" rx="4" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3" opacity="0.65"/>
      {star4(400, 82, 16, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# Export map
# ---------------------------------------------------------------------------

SCENES_BY_BOOK: dict[int, list] = {
    88: [
        _s088_01, _s088_02, _s088_03, _s088_04, _s088_05,
        _s088_06, _s088_07, _s088_08, _s088_09, _s088_10,
    ],
    106: [
        _s106_01, _s106_02, _s106_03, _s106_04, _s106_05,
        _s106_06, _s106_07,
    ],
    118: [
        _s118_01, _s118_02, _s118_03, _s118_04, _s118_05,
        _s118_06, _s118_07,
    ],
    138: [
        _s138_01, _s138_02, _s138_03, _s138_04, _s138_05,
        _s138_06, _s138_07,
    ],
    156: [
        _s156_01, _s156_02, _s156_03, _s156_04, _s156_05,
        _s156_06, _s156_07,
    ],
    176: [
        _s176_01, _s176_02, _s176_03, _s176_04, _s176_05,
        _s176_06, _s176_07,
    ],
}
