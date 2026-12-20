"""Bespoke editorial 16:9 SVG story scenes — Batch 5C.

Books:
- 68:  L'almanacco di Naval Ravikant (10 scenes)
- 97:  The Making of a Manager (7 scenes)
- 110: The Personal MBA (7 scenes)
- 129: Endure (7 scenes)
- 148: Chip War (7 scenes)
- 167: L'arte di ricordare tutto (7 scenes)
Total: 45 scenes.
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
# BOOK 68 — L'almanacco di Naval Ravikant (10 scenes)
# ---------------------------------------------------------------------------

def _s068_01(pal: dict) -> str:
    """Wealth vs income: clock-bound worker stopping vs asset earning under moon."""
    coins_r = "".join(
        f'<circle cx="{520 + i * 26}" cy="{254 - int(math.sin(i * 0.8) * 18)}" r="10" fill="{pal["accent"]}"/>'
        f'<circle cx="{520 + i * 26}" cy="{254 - int(math.sin(i * 0.8) * 18)}" r="5" fill="{pal["cream"]}" opacity="0.65"/>'
        for i in range(6)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Clock-bound income stops when paused -->
      <g opacity="0.72">
        <circle cx="196" cy="128" r="52" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="196" y1="128" x2="196" y2="94" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="196" y1="128" x2="222" y2="140" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Pause bars blocking flow -->
        <rect x="272" y="106" width="12" height="44" rx="3" fill="{pal["muted"]}"/>
        <rect x="292" y="106" width="12" height="44" rx="3" fill="{pal["muted"]}"/>
        {figure(168, 224, pal["muted"], 0.78)}
        <rect x="248" y="346" width="84" height="22" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      </g>
      <!-- RIGHT: Sleeping under moon while digital guide/laptop streams coins -->
      {halo(644, 108, 66, pal["accent"], 0.35, 0.14)}
      <path d="M 656 72 A 34 34 0 1 0 682 128 A 28 28 0 1 1 656 72 Z" fill="{pal["accent"]}"/>
      {star4(584, 88, 9, pal["cream"])}
      {star4(706, 152, 7, pal["cream"])}
      <!-- Bed & resting silhouette -->
      <rect x="444" y="318" width="144" height="18" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="444" y="294" width="14" height="78" rx="4" fill="{pal["soft"]}"/>
      <rect x="574" y="330" width="14" height="42" rx="4" fill="{pal["soft"]}"/>
      <circle cx="476" cy="298" r="16" fill="{pal["cream"]}"/>
      <path d="M 496 318 Q 528 292 568 318 Z" fill="{pal["accent_soft"]}"/>
      <!-- Autonomous laptop/guide card generating continuous stream -->
      <rect x="614" y="276" width="102" height="66" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="632" y1="298" x2="698" y2="298" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="632" y1="316" x2="682" y2="316" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <rect x="600" y="342" width="130" height="10" rx="5" fill="{pal["cream"]}"/>
      {coins_r}
      <path d="M 520 278 Q 585 190 662 268" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.65"/>
    ''')


def _s068_02(pal: dict) -> str:
    """Specific knowledge: identical stacked course blocks vs unique 3-orb gem."""
    blocks = ""
    for row in range(3):
        for col in range(3):
            x = 96 + col * 74
            y = 286 - row * 56
            blocks += (
                f'<rect x="{x}" y="{y}" width="62" height="46" rx="6" fill="{pal["shadow"]}" '
                f'stroke="{pal["muted"]}" stroke-width="2.5" opacity="{0.5 + row * 0.12:.2f}"/>'
                f'<line x1="{x + 14}" y1="{y + 23}" x2="{x + 48}" y2="{y + 23}" stroke="{pal["muted"]}" stroke-width="3" opacity="0.55"/>'
            )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 380, True)}
      <!-- LEFT: Identical interchangeable course blocks -->
      <rect x="86" y="338" width="234" height="14" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
      {blocks}
      <!-- RIGHT: Unique triad intersection forming radiant gem -->
      {halo(584, 214, 134, pal["accent"], 0.38, 0.12)}
      <circle cx="584" cy="148" r="76" fill="{pal["accent_soft"]}" fill-opacity="0.34" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="534" cy="242" r="76" fill="{pal["soft"]}" fill-opacity="0.34" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="634" cy="242" r="76" fill="{pal["accent"]}" fill-opacity="0.32" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <!-- Center unique jewel -->
      <polygon points="584,166 616,204 584,252 552,204" fill="{pal["accent"]}"/>
      <polygon points="584,178 602,204 584,236 566,204" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Mini symbolic icons in lobes: gear (tech), nib (writing), heart (empathy) -->
      {gear(584, 118, 17, 12, 8, pal["cream"], pal["bg_mid"])}
      <polygon points="496,246 510,276 482,276" fill="{pal["cream"]}"/>
      <circle cx="496" cy="260" r="3" fill="{pal["shadow"]}"/>
      <path d="M 672 272 C 652 256 650 238 663 236 C 668 235 671 239 672 243 C 673 239 676 235 681 236 C 694 238 692 256 672 272 Z" fill="{pal["cream"]}"/>
      {star4(584, 206, 11, pal["shadow"])}
    ''')


def _s068_03(pal: dict) -> str:
    """Leverage: small classroom of 3 desks vs recorded broadcast multiplying globally."""
    arcs = "".join(
        f'<path d="M {488 + r * 0.45:.1f} {166 - r * 0.65:.1f} A {r} {r} 0 0 1 {488 + r * 0.45:.1f} {264 + r * 0.65:.1f}" '
        f'fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="{max(0.18, 0.72 - i * 0.14):.2f}"/>'
        for i, r in enumerate([58, 98, 140, 184])
    )
    crowd = [
        (596, 118), (648, 96), (702, 134),
        (586, 188), (644, 168), (708, 208), (664, 238),
        (602, 266), (694, 286), (626, 322), (714, 336),
    ]
    nodes = "".join(
        f'<circle cx="{x}" cy="{y}" r="11" fill="{pal["cream"] if i % 2 == 0 else pal["accent"]}"/>'
        f'<path d="M {x - 14} {y + 26} A 14 14 0 0 1 {x + 14} {y + 26} Z" fill="{pal["cream"] if i % 2 == 0 else pal["accent"]}" opacity="0.82"/>'
        for i, (x, y) in enumerate(crowd)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 342, True)}
      <!-- LEFT: Small room, teacher + 3 tiny listeners -->
      <rect x="78" y="138" width="128" height="84" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="98" y1="168" x2="184" y2="168" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="98" y1="192" x2="164" y2="192" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      {figure(248, 164, pal["muted"], 0.72)}
      <circle cx="116" cy="300" r="14" fill="{pal["muted"]}" opacity="0.65"/>
      <circle cx="164" cy="300" r="14" fill="{pal["muted"]}" opacity="0.65"/>
      <circle cx="212" cy="300" r="14" fill="{pal["muted"]}" opacity="0.65"/>
      <!-- RIGHT: Recorded lesson screen emitting leveraged waves -->
      {halo(448, 214, 72, pal["accent"], 0.42, 0.16)}
      <rect x="386" y="164" width="124" height="88" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <polygon points="436,192 436,226 468,209" fill="{pal["accent"]}"/>
      <rect x="424" y="252" width="48" height="10" rx="4" fill="{pal["cream"]}"/>
      {arcs}
      {nodes}
    ''')


def _s068_04(pal: dict) -> str:
    """Long-term games: resetting jagged path vs compounding trusted arch curve."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle dim broken resets low on left -->
      <polyline points="72,334 148,292 162,334 238,292 252,334 328,292"
                fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6" opacity="0.58"/>
      <circle cx="162" cy="334" r="6" fill="{pal["muted"]}"/>
      <circle cx="252" cy="334" r="6" fill="{pal["muted"]}"/>
      <!-- Soaring compounding trust curve -->
      <path d="M 118 338 C 280 330 430 278 564 176 Q 638 122 708 76"
            fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 118 338 C 280 330 430 278 564 176 Q 638 122 708 76 L 708 376 L 118 376 Z"
            fill="{pal["accent"]}" opacity="0.1"/>
      <!-- Interconnected milestone nodes growing along curve -->
      <circle cx="242" cy="322" r="9" fill="{pal["cream"]}"/>
      <circle cx="386" cy="284" r="12" fill="{pal["cream"]}"/>
      <circle cx="518" cy="212" r="16" fill="{pal["accent"]}"/>
      {halo(708, 76, 46, pal["accent"], 0.48, 0.2)}
      {star4(708, 76, 20, pal["cream"])}
      <!-- Two long-term allies standing together on rising ground -->
      {figure(396, 178, pal["cream"], 0.72)}
      {figure(458, 178, pal["accent"], 0.72)}
      <line x1="418" y1="242" x2="436" y2="242" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
    ''')


def _s068_05(pal: dict) -> str:
    """Happiness as a skill: serene figure in sunlit quiet room with calm ripples."""
    ripples = "".join(
        f'<ellipse cx="400" cy="336" rx="{r}" ry="{r * 0.22:.1f}" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="{op}"/>'
        for r, op in [(94, 0.62), (146, 0.4), (202, 0.22)]
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall quiet arched window with warm slanted sunbeam -->
      <path d="M 308 336 L 308 134 A 92 92 0 0 1 492 134 L 492 336 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.9"/>
      <polygon points="316,376 484,376 588,128 212,128" fill="{pal["accent"]}" opacity="0.09"/>
      <!-- Crossed-out distant trophy outline (happiness isn't external prize) -->
      <g transform="translate(154, 170)" opacity="0.34">
        <path d="M -26 -24 L 26 -24 L 18 14 Q 0 28 -18 14 Z" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="0" y1="20" x2="0" y2="42" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-18" y1="42" x2="18" y2="42" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-34" y1="-34" x2="34" y2="50" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Center serene seated silhouette -->
      {halo(400, 210, 68, pal["accent"], 0.42, 0.16)}
      {ripples}
      <circle cx="400" cy="212" r="24" fill="{pal["cream"]}"/>
      <path d="M 358 318 Q 362 252 400 248 Q 438 252 442 318 Z" fill="{pal["cream"]}"/>
      <ellipse cx="400" cy="322" rx="54" ry="18" fill="{pal["accent"]}"/>
      <!-- Quiet potted leaf on right sill -->
      <g transform="translate(626, 376)">
        <polygon points="-24,-42 24,-42 18,0 -18,0" fill="{pal["accent_soft"]}"/>
        <path d="M 0 -42 Q -22 -86 -4 -116 Q 16 -86 0 -42 Z" fill="{pal["cream"]}" opacity="0.88"/>
        <path d="M 0 -42 Q 26 -72 34 -94 Q 14 -68 0 -42 Z" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s068_06(pal: dict) -> str:
    """Every desire is a contract: uncluttered free figure vs tethered shiny object."""
    chain = "".join(
        f'<ellipse cx="{492 + i * 24}" cy="{228 - i * 8}" rx="12" ry="7" '
        f'fill="none" stroke="{pal["accent"]}" stroke-width="3.5" transform="rotate(-18 {492 + i * 24} {228 - i * 8})"/>'
        for i in range(6)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 360, False)}
      <!-- LEFT: Unencumbered serene figure -->
      {halo(182, 204, 96, pal["cream"], 0.36, 0.1)}
      {figure(182, 162, pal["cream"], 0.92)}
      <!-- RIGHT: Figure tethered by desire contract to glittering pedestal item -->
      {figure(458, 174, pal["muted"], 0.86)}
      {chain}
      <!-- Pedestal showcase with glittering gem -->
      <rect x="614" y="252" width="96" height="120" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      {halo(662, 174, 72, pal["accent"], 0.55, 0.2)}
      <polygon points="662,126 700,168 662,216 624,168" fill="{pal["accent"]}"/>
      <polygon points="662,138 684,168 662,202 640,168" fill="{pal["cream"]}" opacity="0.68"/>
      {star4(714, 114, 11, pal["cream"])}
      {star4(610, 126, 8, pal["accent"])}
    ''')


def _s068_07(pal: dict) -> str:
    """Value your hour: traffic loop chasing tiny coin vs golden hourglass creating value."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Winding traffic loop for one tiny coin -->
      <path d="M 94 274 C 94 176 286 176 286 274 C 286 334 116 334 116 254"
            fill="none" stroke="{pal["muted"]}" stroke-width="10" stroke-linecap="round" stroke-dasharray="14 10" opacity="0.6"/>
      <rect x="148" y="246" width="54" height="24" rx="8" fill="{pal["muted"]}"/>
      <circle cx="162" cy="272" r="8" fill="{pal["shadow"]}"/>
      <circle cx="188" cy="272" r="8" fill="{pal["shadow"]}"/>
      <circle cx="294" cy="144" r="18" fill="{pal["accent_soft"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <circle cx="294" cy="144" r="8" fill="{pal["muted"]}"/>
      <!-- RIGHT: Radiant hourglass turning time into glowing ideas -->
      {halo(596, 206, 124, pal["accent"], 0.42, 0.14)}
      <rect x="528" y="92" width="136" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="528" y="302" width="136" height="16" rx="6" fill="{pal["cream"]}"/>
      <polygon points="544,108 648,108 596,204" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="544,302 648,302 596,206" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Golden sand flowing & piling up -->
      <polygon points="564,132 628,132 596,192" fill="{pal["accent"]}"/>
      <line x1="596" y1="192" x2="596" y2="278" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 5"/>
      <polygon points="558,300 634,300 596,256" fill="{pal["accent"]}"/>
      {star4(514, 152, 12, pal["accent"])}
      {star4(686, 162, 15, pal["cream"])}
      {star4(674, 260, 10, pal["accent"])}
    ''')


def _s068_08(pal: dict) -> str:
    """Judgment beats frenzy: tiny decisive helm adjustment guiding a straight golden course."""
    spokes = "".join(
        f'<line x1="286" y1="218" x2="{286 + 98 * math.cos(math.radians(a)):.1f}" y2="{218 + 98 * math.sin(math.radians(a)):.1f}" '
        f'stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>'
        for a in range(0, 360, 45)
    )
    return wrap_svg(f'''
      <!-- Calm horizon water -->
      <rect x="0" y="326" width="800" height="124" fill="{pal["shadow"]}" opacity="0.6"/>
      <path d="M 0 326 Q 100 314 200 326 T 400 326 T 600 326 T 800 326" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <!-- Wrong faint frantic course line -->
      <line x1="286" y1="218" x2="718" y2="288" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.45"/>
      <!-- Decisive golden corrected course beam to North Star -->
      <line x1="286" y1="218" x2="672" y2="108" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Subtle degree arc -->
      <path d="M 442 243 A 158 158 0 0 0 438 175" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.7"/>
      <!-- Guiding star destination -->
      {halo(672, 108, 56, pal["accent"], 0.45, 0.2)}
      {star4(672, 108, 24, pal["cream"])}
      <!-- Prominent ship helm wheel -->
      {halo(286, 218, 122, pal["accent"], 0.34, 0.12)}
      {spokes}
      <circle cx="286" cy="218" r="72" fill="none" stroke="{pal["accent"]}" stroke-width="12"/>
      <circle cx="286" cy="218" r="22" fill="{pal["cream"]}"/>
      <circle cx="286" cy="218" r="9" fill="{pal["shadow"]}"/>
    ''')


def _s068_09(pal: dict) -> str:
    """You can't envy one piece: glossy top tile attached to heavy hidden package underneath."""
    return wrap_svg(f'''
      {floor_band(pal, 392)}
      <!-- Waterline / curtain revealing full package -->
      <line x1="40" y1="212" x2="760" y2="212" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="7 7" opacity="0.38"/>
      <!-- LEFT: Envied glossy fragment floating above curtain -->
      <g transform="translate(216, 134)">
        {halo(0, 0, 74, pal["accent"], 0.48, 0.18)}
        <rect x="-74" y="-56" width="148" height="112" rx="14" fill="{pal["cream"]}"/>
        <polygon points="-28,-10 -20,-34 0,-18 20,-34 28,-10" fill="{pal["accent"]}"/>
        <rect x="-46" y="14" width="92" height="10" rx="5" fill="{pal["accent"]}"/>
        <rect x="-32" y="32" width="64" height="7" rx="3.5" fill="{pal["muted"]}" opacity="0.55"/>
      </g>
      <!-- Hidden heavy package chained beneath the envied tile -->
      <line x1="216" y1="192" x2="216" y2="232" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="5 5"/>
      <rect x="132" y="234" width="168" height="132" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <path d="M 164 268 Q 216 320 268 268" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.65"/>
      <circle cx="176" cy="322" r="14" fill="{pal["muted"]}" opacity="0.45"/>
      <circle cx="256" cy="316" r="18" fill="{pal["muted"]}" opacity="0.45"/>
      <!-- Equals / trade arrow crossed -->
      <line x1="354" y1="212" x2="446" y2="212" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.6"/>
      <line x1="382" y1="194" x2="418" y2="230" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="418" y1="194" x2="382" y2="230" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- RIGHT: Complete radiant balanced whole package -->
      <g transform="translate(584, 212)">
        {halo(0, 0, 128, pal["accent"], 0.4, 0.14)}
        <rect x="-86" y="-86" width="172" height="172" rx="22" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="0" cy="-24" r="24" fill="{pal["cream"]}"/>
        <path d="M -38 46 Q -34 8 0 8 Q 34 8 38 46 Z" fill="{pal["cream"]}"/>
        {checkmark(56, -56, 20, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s068_10(pal: dict) -> str:
    """Read what you love: heavy neglected brick-book vs open book releasing bright birds."""
    birds = [
        (560, 134, 1.0), (626, 98, 0.85), (684, 146, 0.72), (512, 92, 0.65),
    ]
    bird_svgs = "".join(
        f'<g transform="translate({x},{y}) scale({s})">'
        f'<path d="M -24 6 Q -10 -14 0 0 Q 10 -14 24 6" fill="none" stroke="{pal["accent"] if i % 2 == 0 else pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>'
        f'</g>'
        for i, (x, y, s) in enumerate(birds)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Heavy boring closed tome sitting stalled -->
      <g transform="translate(114, 186)" opacity="0.62">
        <rect x="0" y="0" width="144" height="186" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="18" y="0" width="16" height="186" fill="{pal["muted"]}" opacity="0.4"/>
        <rect x="56" y="42" width="60" height="14" rx="4" fill="{pal["muted"]}"/>
        <rect x="56" y="72" width="46" height="10" rx="4" fill="{pal["muted"]}" opacity="0.65"/>
        <rect x="56" y="132" width="60" height="8" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Open luminous book fluttering pages into flight -->
      <g transform="translate(568, 294)">
        {halo(0, -68, 136, pal["accent"], 0.36, 0.14)}
        <path d="M 0 36 L -142 12 L -116 -46 Q -56 -32 0 -10 Z" fill="{pal["cream"]}"/>
        <path d="M 0 36 L 142 12 L 116 -46 Q 56 -32 0 -10 Z" fill="{pal["cream"]}"/>
        <path d="M 0 -10 Q -50 -46 -108 -62 L -94 -26 Q -42 -16 0 10 Z" fill="{pal["accent"]}" opacity="0.88"/>
        <path d="M 0 -10 Q 50 -46 108 -62 L 94 -26 Q 42 -16 0 10 Z" fill="{pal["accent_soft"]}"/>
        <line x1="0" y1="-10" x2="0" y2="38" stroke="{pal["shadow"]}" stroke-width="4"/>
      </g>
      {bird_svgs}
      {star4(606, 178, 12, pal["cream"])}
      {star4(484, 166, 9, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 97 — The Making of a Manager (7 scenes)
# ---------------------------------------------------------------------------

def _s097_01(pal: dict) -> str:
    """What a manager does: conductor linking a team of people toward better outcomes."""
    members = [(174, 248), (274, 198), (526, 198), (626, 248)]
    lines = "".join(
        f'<line x1="400" y1="128" x2="{x}" y2="{y}" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.65"/>'
        for x, y in members
    )
    people = "".join(
        figure(x, y, pal["cream"] if i % 2 == 0 else pal["accent_soft"], 0.68)
        for i, (x, y) in enumerate(members)
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Subtle collaborative arc unifying the team -->
      <path d="M 118 336 A 282 282 0 0 1 682 336" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 9" opacity="0.24"/>
      {lines}
      <!-- Top outcome star above manager -->
      {halo(400, 108, 66, pal["accent"], 0.45, 0.16)}
      {star4(400, 108, 28, pal["accent"])}
      <!-- Central manager figure -->
      {figure(400, 178, pal["accent"], 0.86)}
      {people}
    ''')


def _s097_02(pal: dict) -> str:
    """1-on-1 meeting: two chairs, warm cups, and a glowing spotlight question between them."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Table -->
      <rect x="256" y="264" width="288" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="292" y="280" width="14" height="88" fill="{pal["shadow"]}"/>
      <rect x="494" y="280" width="14" height="88" fill="{pal["shadow"]}"/>
      <!-- Two warm cups -->
      <rect x="308" y="236" width="28" height="28" rx="5" fill="{pal["cream"]}"/>
      <rect x="464" y="236" width="28" height="28" rx="5" fill="{pal["accent"]}"/>
      <!-- Two seated figures facing across -->
      {figure(192, 168, pal["cream"], 0.82)}
      {figure(608, 168, pal["accent"], 0.82)}
      <!-- Central radiant question bubble opening real dialogue -->
      {halo(400, 128, 92, pal["accent"], 0.42, 0.15)}
      <rect x="322" y="64" width="156" height="114" rx="28" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <polygon points="384,178 416,178 400,204" fill="{pal["accent"]}"/>
      <path d="M 378 104 A 22 22 0 1 1 410 124 C 402 130 400 135 400 142" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="400" cy="156" r="5" fill="{pal["cream"]}"/>
    ''')


def _s097_03(pal: dict) -> str:
    """Concrete feedback: foggy generic bubble vs magnifying glass spotlighting exact detail."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 360, True)}
      <!-- LEFT: Vague foggy generic praise cloud -->
      <g opacity="0.52">
        <path d="M 108 214 Q 108 168 158 168 Q 178 134 226 146 Q 272 138 286 176 Q 318 188 296 226 Q 276 254 228 248 L 138 248 Q 108 244 108 214 Z"
              fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.65"/>
        <line x1="154" y1="202" x2="254" y2="202" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Presentation board with magnifying lens highlighting exact bar -->
      <rect x="424" y="102" width="268" height="196" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="456" y="218" width="38" height="52" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="514" y="182" width="38" height="88" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="572" y="138" width="38" height="132" rx="4" fill="{pal["accent"]}"/>
      <rect x="630" y="198" width="38" height="72" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
      <line x1="558" y1="298" x2="558" y2="372" stroke="{pal["cream"]}" stroke-width="6"/>
      <!-- Magnifying glass zeroing in on the winning bar -->
      {halo(591, 158, 56, pal["accent"], 0.65, 0.2)}
      <circle cx="591" cy="158" r="42" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
      <line x1="622" y1="189" x2="668" y2="236" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      {checkmark(591, 158, 18, pal["accent"], pal["cream"])}
    ''')


def _s097_04(pal: dict) -> str:
    """Expectations first: misaligned drifting targets vs crisp aligned bullseye from day one."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 390, True)}
      <!-- LEFT: Misaligned expectations (two offset faint targets) -->
      <g opacity="0.62">
        <circle cx="158" cy="176" r="68" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
        <circle cx="158" cy="176" r="36" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="248" cy="238" r="68" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.45"/>
        <circle cx="248" cy="238" r="36" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
        <line x1="158" y1="176" x2="248" y2="238" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      </g>
      <!-- RIGHT: Perfectly aligned shared bullseye -->
      {halo(594, 210, 128, pal["accent"], 0.42, 0.14)}
      <circle cx="594" cy="210" r="102" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="594" cy="210" r="68" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <circle cx="594" cy="210" r="32" fill="{pal["accent"]}"/>
      <!-- Crisp arrow hitting dead center -->
      <line x1="448" y1="118" x2="588" y2="206" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="594,210 568,206 580,188" fill="{pal["cream"]}"/>
      <polygon points="444,116 426,118 438,100" fill="{pal["accent"]}"/>
    ''')


def _s097_05(pal: dict) -> str:
    """Hiring well: jagged wrong-fit block rejected vs matching puzzle piece clicking in."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Team frame (4 interlocking blocks forming cohesive unit with 1 slot open) -->
      <rect x="292" y="128" width="96" height="96" rx="12" fill="{pal["cream"]}"/>
      <rect x="404" y="128" width="96" height="96" rx="12" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="292" y="240" width="96" height="96" rx="12" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Open highlighted slot -->
      <rect x="404" y="240" width="96" height="96" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 6"/>
      <!-- Left: flashy spiky wrong-shape candidate -->
      <g transform="translate(154, 240)" opacity="0.62">
        <polygon points="0,-54 46,-16 32,48 -32,48 -46,-16" fill="{pal["muted"]}"/>
        <line x1="-26" y1="-26" x2="26" y2="26" stroke="{pal["shadow"]}" stroke-width="5"/>
        <line x1="26" y1="-26" x2="-26" y2="26" stroke="{pal["shadow"]}" stroke-width="5"/>
      </g>
      <!-- Right: exact matching glowing candidate sliding smoothly into place -->
      {halo(646, 288, 72, pal["accent"], 0.48, 0.16)}
      <rect x="598" y="240" width="96" height="96" rx="12" fill="{pal["accent"]}"/>
      {checkmark(646, 288, 24, pal["cream"], pal["accent"])}
      <line x1="584" y1="288" x2="518" y2="288" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="508,288 532,274 532,302" fill="{pal["accent"]}"/>
    ''')


def _s097_06(pal: dict) -> str:
    """Delegate the outcome: micromanaging strings vs trusting ownership toward a goal flag."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 380, True)}
      <!-- LEFT: Micromanaging strings from rigid hand bar above -->
      <g opacity="0.65">
        <rect x="116" y="102" width="168" height="14" rx="5" fill="{pal["muted"]}"/>
        <line x1="142" y1="116" x2="142" y2="254" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 4"/>
        <line x1="200" y1="116" x2="200" y2="226" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 4"/>
        <line x1="258" y1="116" x2="258" y2="254" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 4"/>
        {figure(200, 224, pal["muted"], 0.72)}
      </g>
      <!-- RIGHT: Empowered owner carrying glowing outcome sphere toward peak flag -->
      <path d="M 442 362 L 694 186 L 732 186 L 732 376 L 442 376 Z" fill="{pal["shadow"]}" opacity="0.65"/>
      <line x1="696" y1="186" x2="696" y2="96" stroke="{pal["cream"]}" stroke-width="5"/>
      <polygon points="696,98 756,120 696,144" fill="{pal["accent"]}"/>
      {halo(566, 198, 52, pal["accent"], 0.5, 0.18)}
      <circle cx="566" cy="198" r="24" fill="{pal["accent"]}"/>
      {figure(506, 206, pal["cream"], 0.76)}
      <path d="M 526 226 Q 546 218 552 206" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
    ''')


def _s097_07(pal: dict) -> str:
    """Imposter syndrome: slipping mask surrounded by calm supportive mentor halos."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Warm expanding supportive rings -->
      <circle cx="400" cy="212" r="168" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 8" opacity="0.22"/>
      <!-- Center real figure with mask tilted gently aside -->
      {halo(400, 182, 74, pal["accent"], 0.44, 0.16)}
      {figure(400, 168, pal["cream"], 0.92)}
      <!-- Slipping mask off to the side -->
      <g transform="translate(476, 118) rotate(22)" opacity="0.72">
        <rect x="-24" y="-28" width="48" height="56" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-9" cy="-6" r="3.5" fill="{pal["muted"]}"/>
        <circle cx="9" cy="-6" r="3.5" fill="{pal["muted"]}"/>
        <line x1="-10" y1="12" x2="10" y2="12" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Two trusted allies/coaches flanking warmly -->
      {figure(184, 198, pal["accent"], 0.78)}
      {figure(616, 198, pal["accent"], 0.78)}
      <path d="M 224 238 Q 300 202 356 232" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.7"/>
      <path d="M 576 238 Q 500 202 444 232" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.7"/>
    ''')


# ---------------------------------------------------------------------------
# BOOK 110 — The Personal MBA (7 scenes)
# ---------------------------------------------------------------------------

def _s110_01(pal: dict) -> str:
    """Five parts of a business: classical temple held by exactly 5 sturdy pillars."""
    xs = [176, 288, 400, 512, 624]
    pillars = ""
    for i, x in enumerate(xs):
        col = pal["accent"] if i == 2 else pal["cream"]
        pillars += (
            f'<rect x="{x - 24}" y="178" width="48" height="170" rx="6" fill="{col}" opacity="{0.95 if i == 2 else 0.86}"/>'
            f'<rect x="{x - 32}" y="168" width="64" height="14" rx="4" fill="{pal["cream"]}"/>'
            f'<rect x="{x - 32}" y="344" width="64" height="14" rx="4" fill="{pal["cream"]}"/>'
            f'<circle cx="{x}" cy="264" r="14" fill="{pal["shadow"]}"/>'
            f'<circle cx="{x}" cy="264" r="6" fill="{pal["accent"] if i != 2 else pal["cream"]}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Base plinth -->
      <rect x="116" y="356" width="568" height="20" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {pillars}
      <!-- Temple roof pediment -->
      {halo(400, 108, 92, pal["accent"], 0.36, 0.14)}
      <polygon points="104,168 400,56 696,168" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
      {star4(400, 124, 18, pal["accent"])}
    ''')


def _s110_02(pal: dict) -> str:
    """Iron law of the market: brilliant bulb in empty desert vs crowd gathering around demand."""
    crowd = [(520, 266), (566, 250), (620, 254), (674, 268), (544, 306), (602, 294), (654, 308)]
    people = "".join(
        f'<circle cx="{x}" cy="{y}" r="11" fill="{pal["cream"]}"/>'
        f'<path d="M {x - 13} {y + 24} A 13 13 0 0 1 {x + 13} {y + 24} Z" fill="{pal["cream"]}" opacity="0.86"/>'
        for x, y in crowd
    )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 386, True)}
      <!-- LEFT: Brilliant invention in empty wasteland -->
      <g opacity="0.72">
        <circle cx="192" cy="186" r="56" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
        <circle cx="192" cy="182" r="28" fill="{pal["cream"]}" opacity="0.55"/>
        <rect x="178" y="208" width="28" height="22" rx="4" fill="{pal["muted"]}"/>
        <ellipse cx="192" cy="326" rx="112" ry="18" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8"/>
      </g>
      <!-- RIGHT: Crowd converging eagerly on real market need -->
      {halo(598, 152, 86, pal["accent"], 0.45, 0.16)}
      <rect x="556" y="122" width="84" height="60" rx="12" fill="{pal["accent"]}"/>
      <path d="M 544 122 L 598 84 L 652 122 Z" fill="{pal["cream"]}"/>
      <line x1="598" y1="184" x2="598" y2="232" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="5 5"/>
      {people}
    ''')


def _s110_03(pal: dict) -> str:
    """Forms of value: glowing central core radiating to 6 distinct packaging vessels."""
    angles = [-150, -90, -30, 30, 90, 150]
    nodes = []
    for i, deg in enumerate(angles):
        rad = math.radians(deg)
        nx = 400 + 168 * math.cos(rad)
        ny = 224 + 132 * math.sin(rad)
        col = pal["accent"] if i % 2 == 0 else pal["cream"]
        nodes.append(
            f'<line x1="400" y1="224" x2="{nx:.1f}" y2="{ny:.1f}" stroke="{col}" stroke-width="3" stroke-dasharray="5 5" opacity="0.65"/>'
            f'<rect x="{nx - 34:.1f}" y="{ny - 26:.1f}" width="68" height="52" rx="12" fill="{pal["shadow"]}" stroke="{col}" stroke-width="3.5"/>'
            f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="11" fill="{col}"/>'
        )
    return wrap_svg(f'''
      <ellipse cx="400" cy="224" rx="224" ry="164" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 8" opacity="0.2"/>
      {"".join(nodes)}
      {halo(400, 224, 68, pal["accent"], 0.48, 0.18)}
      <polygon points="400,174 446,224 400,274 354,224" fill="{pal["accent"]}"/>
      <polygon points="400,190 430,224 400,258 370,224" fill="{pal["cream"]}" opacity="0.72"/>
    ''')


def _s110_04(pal: dict) -> str:
    """Risk reversal: sturdy protective bridge & shield spanning buyer uncertainty chasm."""
    return wrap_svg(f'''
      <!-- Deep chasm walls -->
      <rect x="40" y="254" width="186" height="162" rx="8" fill="{pal["shadow"]}"/>
      <rect x="574" y="254" width="186" height="162" rx="8" fill="{pal["shadow"]}"/>
      <line x1="40" y1="254" x2="226" y2="254" stroke="{pal["cream"]}" stroke-width="3" opacity="0.75"/>
      <line x1="574" y1="254" x2="760" y2="254" stroke="{pal["cream"]}" stroke-width="3" opacity="0.75"/>
      <!-- Glowing protective safety bridge spanning chasm -->
      <path d="M 218 254 Q 400 176 582 254" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <path d="M 226 278 Q 400 206 574 278" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.55"/>
      <!-- Guarantee shield centered above bridge -->
      {halo(400, 146, 62, pal["accent"], 0.48, 0.18)}
      <path d="M 400 100 L 444 116 L 440 156 Q 432 184 400 198 Q 368 184 360 156 L 356 116 Z" fill="{pal["accent"]}"/>
      {checkmark(400, 148, 20, pal["cream"], pal["accent"])}
      <!-- Buyer walking securely toward glowing goal -->
      {figure(132, 134, pal["cream"], 0.72)}
      {star4(668, 198, 24, pal["accent"])}
      <circle cx="668" cy="198" r="36" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
    ''')


def _s110_05(pal: dict) -> str:
    """Four pricing methods: 4 ascending plinths peaking at outcome value."""
    heights = [110, 168, 226, 294]
    labels = [pal["muted"], pal["soft"], pal["accent_soft"], pal["accent"]]
    bars = ""
    for i, (h, col) in enumerate(zip(heights, labels)):
        x = 128 + i * 144
        y = 368 - h
        bars += (
            f'<rect x="{x}" y="{y}" width="108" height="{h}" rx="10" fill="{col}" stroke="{pal["cream"]}" stroke-width="{"3.5" if i == 3 else "2"}"/>'
            f'<circle cx="{x + 54}" cy="{y + 34}" r="14" fill="{pal["shadow"]}" opacity="0.35"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <path d="M 182 238 L 326 180 L 470 122 L 614 54" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.4"/>
      {bars}
      {halo(614, 74, 52, pal["accent"], 0.45, 0.2)}
      <polygon points="586,68 594,42 614,58 634,42 642,68" fill="{pal["accent"]}"/>
    ''')


def _s110_06(pal: dict) -> str:
    """Parkinson's law: same task stretched thin across wide frame vs sharp focused sprint."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- TOP ROW: Task stretched across full wide week -->
      <rect x="76" y="88" width="648" height="106" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="8 7"/>
      <rect x="114" y="126" width="572" height="30" rx="12" fill="{pal["muted"]}" opacity="0.52"/>
      <!-- Tick dividers -->
      {"".join(f'<line x1="{x}" y1="88" x2="{x}" y2="106" stroke="{pal["muted"]}" stroke-width="2"/>' for x in range(184, 700, 108))}
      <!-- Arrow downward showing compression -->
      <line x1="400" y1="208" x2="400" y2="244" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="400,256 386,236 414,236" fill="{pal["accent"]}"/>
      <!-- BOTTOM ROW: Same task compressed neatly into tight glowing window -->
      {halo(400, 314, 96, pal["accent"], 0.45, 0.14)}
      <rect x="278" y="264" width="244" height="100" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <rect x="308" y="299" width="144" height="30" rx="12" fill="{pal["accent"]}"/>
      {checkmark(482, 314, 22, pal["cream"], pal["accent"])}
    ''')


def _s110_07(pal: dict) -> str:
    """Remove friction steps: convoluted zigzag path vs sleek direct arc."""
    zigs = [(116, 134), (218, 92), (314, 174), (416, 98), (512, 168), (608, 106), (684, 134)]
    zig_dots = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>' for x, y in zigs[1:-1])
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- UPPER: Winding clunky multi-step friction chain -->
      <polyline points="{" ".join(f"{x},{y}" for x, y in zigs)}" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 5" opacity="0.68"/>
      <rect x="86" y="106" width="56" height="56" rx="10" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="656" y="106" width="56" height="56" rx="10" fill="{pal["muted"]}" opacity="0.5"/>
      {zig_dots}
      <!-- Divider -->
      <line x1="76" y1="226" x2="724" y2="226" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 8" opacity="0.22"/>
      <!-- LOWER: Crisp direct glowing conduit -->
      {halo(684, 304, 58, pal["accent"], 0.48, 0.18)}
      <line x1="142" y1="304" x2="646" y2="304" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="656,304 624,284 624,324" fill="{pal["accent"]}"/>
      <rect x="86" y="276" width="56" height="56" rx="10" fill="{pal["cream"]}"/>
      <circle cx="684" cy="304" r="28" fill="{pal["accent"]}"/>
      {checkmark(684, 304, 18, pal["cream"], pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 129 — Endure (7 scenes)
# ---------------------------------------------------------------------------

def _s129_01(pal: dict) -> str:
    """Central governor: brain housing a sleek dial regulating body power lines."""
    ticks = "".join(
        f'<line x1="{400 + 46 * math.cos(math.radians(a)):.1f}" y1="{162 + 46 * math.sin(math.radians(a)):.1f}" '
        f'x2="{400 + 58 * math.cos(math.radians(a)):.1f}" y2="{162 + 58 * math.sin(math.radians(a)):.1f}" '
        f'stroke="{pal["cream"]}" stroke-width="3"/>'
        for a in range(-180, 1, 30)
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Head/brain silhouette housing governor gauge -->
      {halo(400, 152, 112, pal["accent"], 0.4, 0.14)}
      <circle cx="400" cy="152" r="82" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 338 162 A 62 62 0 0 1 462 162" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 338 162 A 62 62 0 0 1 432 108" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      {ticks}
      <line x1="400" y1="162" x2="432" y2="112" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="400" cy="162" r="9" fill="{pal["accent"]}"/>
      <!-- Signal lines descending to active muscle bars -->
      <path d="M 368 234 Q 312 272 288 308" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <path d="M 432 234 Q 488 272 512 308" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <rect x="206" y="308" width="164" height="34" rx="12" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="430" y="308" width="164" height="34" rx="12" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="216" y="317" width="106" height="16" rx="6" fill="{pal["accent"]}"/>
      <rect x="440" y="317" width="106" height="16" rx="6" fill="{pal["accent"]}"/>
    ''')


def _s129_02(pal: dict) -> str:
    """Sub-2-hour marathon: V-formation pacers, sleek pace beam, and stopwatch crossing crest."""
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <!-- Pace car beam slicing horizontally -->
      <polygon points="88,214 584,126 584,302" fill="{pal["accent"]}" opacity="0.1"/>
      <line x1="88" y1="214" x2="546" y2="214" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 8" opacity="0.65"/>
      <!-- V-formation pacer dots shielding central glowing runner -->
      <circle cx="288" cy="158" r="14" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="288" cy="270" r="14" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="212" cy="186" r="14" fill="{pal["cream"]}" opacity="0.85"/>
      <circle cx="212" cy="242" r="14" fill="{pal["cream"]}" opacity="0.85"/>
      <circle cx="332" cy="214" r="19" fill="{pal["accent"]}"/>
      {halo(332, 214, 48, pal["accent"], 0.45, 0.16)}
      <!-- Stopwatch on right breaking past top crest -->
      <g transform="translate(592, 214)">
        {halo(0, 0, 118, pal["accent"], 0.42, 0.14)}
        <rect x="-18" y="-114" width="36" height="16" rx="4" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="92" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <path d="M -8 -74 A 74 74 0 1 1 0 -74" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="-12" y2="-68" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="8" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s129_03(pal: dict) -> str:
    """Mental fatigue: same legs, overloaded brain cloud stops early vs calm mind goes far."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Heavy tangled brain cloud draining endurance bar early -->
      <path d="M 134 148 Q 134 102 184 106 Q 214 78 252 108 Q 288 118 268 158 Q 248 184 198 178 Z"
            fill="{pal["muted"]}" opacity="0.65"/>
      <polyline points="154,142 178,122 198,154 226,118 248,144" fill="none" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Short progress bar -->
      <rect x="88" y="256" width="224" height="28" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="92" y="260" width="96" height="20" rx="8" fill="{pal["muted"]}"/>
      <!-- Same bicycle wheel silhouette -->
      <circle cx="164" cy="336" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      <circle cx="236" cy="336" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      <!-- RIGHT: Calm clear documentary frame fueling full bar -->
      <rect x="498" y="96" width="204" height="106" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="586,128 586,170 622,149" fill="{pal["accent"]}"/>
      <!-- Full radiant endurance bar -->
      {halo(600, 270, 92, pal["accent"], 0.36, 0.12)}
      <rect x="488" y="256" width="224" height="28" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="492" y="260" width="212" height="20" rx="8" fill="{pal["accent"]}"/>
      <circle cx="564" cy="336" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="636" cy="336" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
    ''')


def _s129_04(pal: dict) -> str:
    """Self-talk: cyclist ascending curved hill lifted by glowing rhythmic voice arcs."""
    waves = "".join(
        f'<path d="M {366 + i * 24} {172 - i * 16} A {40 + i * 26} {40 + i * 26} 0 0 1 {434 + i * 22} {212 - i * 8}" '
        f'fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="{0.88 - i * 0.2:.2f}"/>'
        for i in range(4)
    )
    return wrap_svg(f'''
      <!-- Steep ascending slope -->
      <polygon points="64,376 736,126 736,410 64,410" fill="{pal["shadow"]}" opacity="0.68"/>
      <line x1="64" y1="376" x2="736" y2="126" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Summit star -->
      {halo(704, 108, 48, pal["accent"], 0.45, 0.2)}
      {star4(704, 108, 20, pal["cream"])}
      <!-- Minimalist cyclist rising along slope -->
      <g transform="translate(328, 256) rotate(-20)">
        <circle cx="-48" cy="14" r="28" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="48" cy="14" r="28" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <polyline points="-48,14 -8,-24 38,-24 48,14" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linejoin="round"/>
        <circle cx="14" cy="-58" r="16" fill="{pal["cream"]}"/>
      </g>
      <!-- Uplifting rhythmic voice arcs radiating upward from head -->
      {waves}
    ''')


def _s129_05(pal: dict) -> str:
    """Sugar mouth rinse: tiny droplet triggers instant signal straight to sparkling brain."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Profile head & upper torso silhouette -->
      <circle cx="384" cy="184" r="96" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 332 276 L 332 378 L 436 378 L 436 276 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Dashed empty route down to stomach/muscles (nothing swallowed) -->
      <line x1="384" y1="242" x2="384" y2="352" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="5 7" opacity="0.5"/>
      <!-- Sweet glowing droplet at mouth -->
      {halo(248, 224, 48, pal["accent"], 0.45, 0.16)}
      <path d="M 248 190 Q 272 222 272 238 A 24 24 0 1 1 224 238 Q 224 222 248 190 Z" fill="{pal["accent"]}"/>
      <!-- Direct bright lightning signal shooting UP to brain -->
      <polyline points="292,220 342,204 358,158 388,128" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      {halo(398, 128, 48, pal["accent"], 0.55, 0.22)}
      {star4(398, 128, 20, pal["cream"])}
      <!-- Output boost bar on right -->
      <rect x="556" y="138" width="112" height="192" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="572" y="156" width="80" height="156" rx="8" fill="{pal["accent"]}"/>
      <polygon points="612,172 634,202 590,202" fill="{pal["cream"]}"/>
    ''')


def _s129_06(pal: dict) -> str:
    """Drink to thirst: overloaded bottle pile tilting down vs balanced single calm drop gauge."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Over-drinking stack weighing heavily down -->
      <g opacity="0.68" transform="translate(116, 134)">
        <rect x="0" y="72" width="52" height="148" rx="10" fill="{pal["muted"]}"/>
        <rect x="14" y="54" width="24" height="18" rx="4" fill="{pal["muted"]}"/>
        <rect x="64" y="42" width="52" height="178" rx="10" fill="{pal["muted"]}" opacity="0.8"/>
        <rect x="78" y="24" width="24" height="18" rx="4" fill="{pal["muted"]}" opacity="0.8"/>
        <rect x="128" y="88" width="52" height="132" rx="10" fill="{pal["muted"]}" opacity="0.65"/>
        <rect x="142" y="70" width="24" height="18" rx="4" fill="{pal["muted"]}" opacity="0.65"/>
      </g>
      <!-- RIGHT: Calm balanced droplet + centered sweet-spot gauge -->
      {halo(598, 178, 92, pal["accent"], 0.42, 0.16)}
      <path d="M 598 106 Q 644 170 644 202 A 46 46 0 1 1 552 202 Q 552 170 598 106 Z" fill="{pal["accent"]}"/>
      <path d="M 578 202 A 20 20 0 0 0 598 222" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
      <!-- Balance gauge centered below -->
      <rect x="498" y="294" width="200" height="24" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="568" y="298" width="60" height="16" rx="8" fill="{pal["accent"]}"/>
      <polygon points="598,280 588,294 608,294" fill="{pal["cream"]}"/>
    ''')


def _s129_07(pal: dict) -> str:
    """Train the mind: runner framed by larger glowing inner aura on mountain horizon."""
    return wrap_svg(f'''
      <!-- Layered twilight mountain range -->
      <polygon points="40,368 232,164 424,368" fill="{pal["shadow"]}" opacity="0.72"/>
      <polygon points="284,368 518,128 760,368" fill="{pal["shadow"]}" opacity="0.54"/>
      {floor_band(pal, 368)}
      <!-- Radiant expanded inner-potential aura behind runner -->
      {halo(400, 214, 134, pal["accent"], 0.42, 0.14)}
      <circle cx="400" cy="214" r="94" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
      <!-- Center runner figure in dynamic forward pose -->
      <circle cx="412" cy="176" r="22" fill="{pal["cream"]}"/>
      <line x1="406" y1="204" x2="386" y2="268" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
      <line x1="398" y1="222" x2="452" y2="210" stroke="{pal["accent"]}" stroke-width="12" stroke-linecap="round"/>
      <line x1="398" y1="222" x2="352" y2="246" stroke="{pal["accent"]}" stroke-width="12" stroke-linecap="round"/>
      <line x1="386" y1="268" x2="438" y2="338" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <line x1="386" y1="268" x2="336" y2="342" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      {star4(182, 108, 12, pal["cream"])}
      {star4(628, 92, 14, pal["accent"])}
      {star4(520, 148, 8, pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 148 — Chip War (7 scenes)
# ---------------------------------------------------------------------------

def _s148_01(pal: dict) -> str:
    """Traitorous Eight: one origin node branching into 8 glowing Silicon Valley seeds."""
    targets = [
        (368, 92), (464, 78), (558, 102), (642, 146),
        (686, 214), (656, 286), (576, 336), (476, 358),
    ]
    branches = ""
    for i, (tx, ty) in enumerate(targets):
        col = pal["accent"] if i % 2 == 0 else pal["cream"]
        branches += (
            f'<path d="M 192 224 Q 340 {224 + (ty - 224) * 0.35:.1f} {tx} {ty}" fill="none" stroke="{col}" stroke-width="3" opacity="0.72"/>'
            f'<rect x="{tx - 18}" y="{ty - 18}" width="36" height="36" rx="7" fill="{pal["shadow"]}" stroke="{col}" stroke-width="3"/>'
            f'<rect x="{tx - 7}" y="{ty - 7}" width="14" height="14" rx="2" fill="{col}"/>'
        )
    return wrap_svg(f'''
      {branches}
      <!-- Origin lab wafer node -->
      {halo(192, 224, 84, pal["accent"], 0.48, 0.16)}
      <circle cx="192" cy="224" r="52" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="166" y="198" width="52" height="52" rx="8" fill="{pal["accent"]}"/>
      <circle cx="192" cy="224" r="12" fill="{pal["cream"]}"/>
    ''')


def _s148_02(pal: dict) -> str:
    """Moore's Law: exponential curve soaring over chips of doubling transistor density."""
    chips = [
        (146, 306, 1), (288, 280, 2), (448, 228, 3), (624, 146, 4),
    ]
    chip_svgs = []
    for cx, cy, n in chips:
        size = 76
        x0, y0 = cx - size / 2, cy - size / 2
        dots = ""
        step = size / (n + 1)
        for r in range(n):
            for c in range(n):
                dots += f'<circle cx="{x0 + step * (c + 1):.1f}" cy="{y0 + step * (r + 1):.1f}" r="{max(2.6, 8 - n * 1.4):.1f}" fill="{pal["accent"]}"/>'
        chip_svgs.append(
            f'<rect x="{x0}" y="{y0}" width="{size}" height="{size}" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
            f'{dots}'
        )
    return wrap_svg(f'''
      <!-- Grid lines -->
      {"".join(f'<line x1="76" y1="{y}" x2="724" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" opacity="0.2"/>' for y in range(96, 396, 68))}
      {"".join(f'<line x1="{x}" y1="68" x2="{x}" y2="372" stroke="{pal["muted"]}" stroke-width="1" opacity="0.2"/>' for x in range(116, 720, 120))}
      {floor_band(pal, 372)}
      <!-- Exponential soaring curve -->
      <path d="M 96 356 C 248 352 442 308 666 66" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      {halo(666, 66, 38, pal["accent"], 0.45, 0.2)}
      {"".join(chip_svgs)}
    ''')


def _s148_03(pal: dict) -> str:
    """Thanh Hoa bridge: truss bridge spanning water under missed arcs vs precision laser beam."""
    truss = "".join(
        f'<polygon points="{x},288 {x + 48},224 {x + 96},288" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>'
        for x in range(160, 620, 96)
    )
    return wrap_svg(f'''
      <!-- Waterline -->
      <rect x="0" y="316" width="800" height="134" fill="{pal["shadow"]}" opacity="0.65"/>
      <line x1="0" y1="316" x2="800" y2="316" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <!-- Bridge deck & truss -->
      <rect x="116" y="288" width="568" height="16" rx="4" fill="{pal["cream"]}"/>
      <rect x="164" y="304" width="22" height="112" fill="{pal["muted"]}"/>
      <rect x="614" y="304" width="22" height="112" fill="{pal["muted"]}"/>
      {truss}
      <!-- Faint earlier missed parabolic arcs -->
      <path d="M 110 74 Q 214 148 258 312" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.48"/>
      <path d="M 142 66 Q 492 128 548 312" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.48"/>
      <!-- Crisp laser-guided precision beam hitting center node -->
      <line x1="654" y1="54" x2="400" y2="288" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      {halo(400, 288, 54, pal["accent"], 0.65, 0.22)}
      <circle cx="400" cy="288" r="14" fill="{pal["accent"]}"/>
      <circle cx="400" cy="288" r="6" fill="{pal["cream"]}"/>
      <!-- Minimalist chip-diamond icon at emitter source -->
      <polygon points="654,36 672,54 654,72 636,54" fill="{pal["cream"]}"/>
    ''')


def _s148_04(pal: dict) -> str:
    """Morris Chang & TSMC: pure-play foundry hub serving multiple global designers."""
    clients = [(648, 108), (674, 224), (648, 340)]
    out_lines = "".join(
        f'<line x1="464" y1="224" x2="{x}" y2="{y}" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>'
        f'<rect x="{x - 32}" y="{y - 26}" width="64" height="52" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
        f'<rect x="{x - 14}" y="{y - 10}" width="28" height="20" rx="4" fill="{pal["accent"]}"/>'
        for x, y in clients
    )
    return wrap_svg(f'''
      <!-- Left: blueprint design flowing across ocean -->
      <rect x="86" y="178" width="112" height="92" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="110" y1="208" x2="174" y2="208" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="110" y1="230" x2="158" y2="230" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 206 224 Q 268 184 328 224" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <!-- Center: Monumental foundry wafer cleanroom -->
      {halo(400, 224, 96, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="224" r="68" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      {"".join(f'<line x1="{400 + r}" y1="168" x2="{400 + r}" y2="280" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.26"/>' for r in range(-36, 40, 24))}
      {"".join(f'<line x1="344" y1="{224 + r}" x2="456" y2="{224 + r}" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.26"/>' for r in range(-36, 40, 24))}
      <circle cx="400" cy="224" r="16" fill="{pal["accent"]}"/>
      {out_lines}
    ''')


def _s148_05(pal: dict) -> str:
    """EUV lithography machine: precision mirror optical path beaming light onto wafer."""
    suppliers = [(118, 108), (118, 326), (682, 108), (682, 326)]
    sup_svgs = "".join(
        f'<line x1="{x}" y1="{y}" x2="400" y2="224" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>'
        f'<circle cx="{x}" cy="{y}" r="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
        f'<circle cx="{x}" cy="{y}" r="6" fill="{pal["accent"]}"/>'
        for x, y in suppliers
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {sup_svgs}
      <!-- EUV chassis frame -->
      <rect x="268" y="88" width="264" height="276" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Precision angled mirrors bouncing EUV beam -->
      <rect x="298" y="132" width="52" height="10" rx="4" fill="{pal["cream"]}" transform="rotate(-38 324 137)"/>
      <rect x="444" y="132" width="52" height="10" rx="4" fill="{pal["cream"]}" transform="rotate(38 470 137)"/>
      <rect x="364" y="218" width="72" height="12" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Bright EUV beam path -->
      {halo(400, 140, 48, pal["accent"], 0.45, 0.2)}
      <polyline points="324,137 470,137 400,224 400,322" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Silicon wafer target stage -->
      <ellipse cx="400" cy="330" rx="84" ry="16" fill="{pal["accent"]}" opacity="0.86"/>
      <ellipse cx="400" cy="326" rx="52" ry="9" fill="{pal["cream"]}"/>
    ''')


def _s148_06(pal: dict) -> str:
    """Soviet copying lag: reverse-engineering old chip behind while leader races ahead."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- UPPER TRACK: Fast frontier innovator racing far ahead -->
      <line x1="76" y1="148" x2="724" y2="148" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 7" opacity="0.35"/>
      <line x1="112" y1="148" x2="624" y2="148" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      {halo(644, 148, 56, pal["accent"], 0.48, 0.18)}
      <rect x="614" y="118" width="60" height="60" rx="10" fill="{pal["accent"]}"/>
      <rect x="630" y="134" width="28" height="28" rx="4" fill="{pal["cream"]}"/>
      <!-- Generation markers -->
      <line x1="296" y1="86" x2="296" y2="352" stroke="{pal["muted"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.32"/>
      <line x1="516" y1="86" x2="516" y2="352" stroke="{pal["muted"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.32"/>
      <!-- LOWER TRACK: Slow reverse-engineering copy lagging a full generation behind -->
      <line x1="76" y1="296" x2="724" y2="296" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 7" opacity="0.35"/>
      <rect x="196" y="266" width="60" height="60" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="212" y="282" width="28" height="28" rx="4" fill="{pal["muted"]}" opacity="0.6"/>
      <!-- Magnifying glass dissecting old chip -->
      <circle cx="294" cy="284" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.68"/>
      <line x1="312" y1="302" x2="334" y2="324" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.68"/>
    ''')


def _s148_07(pal: dict) -> str:
    """All on one island: glowing wafer island radiating fragile global supply lines."""
    destinations = [(134, 118), (122, 316), (668, 118), (678, 316)]
    spokes = "".join(
        f'<path d="M 400 224 Q {(400 + x) / 2:.1f} {(224 + y) / 2 - 22:.1f} {x} {y}" '
        f'fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.72"/>'
        f'<rect x="{x - 32}" y="{y - 26}" width="64" height="52" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
        f'<circle cx="{x}" cy="{y}" r="9" fill="{pal["accent"]}"/>'
        for x, y in destinations
    )
    return wrap_svg(f'''
      <!-- Concentric dark ocean rings -->
      <circle cx="400" cy="224" r="168" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.14"/>
      <circle cx="400" cy="224" r="118" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 8" opacity="0.24"/>
      {spokes}
      <!-- Stylized Taiwan island silhouette glowing bright -->
      {halo(400, 224, 92, pal["accent"], 0.5, 0.2)}
      <path d="M 404 128 Q 438 164 432 224 Q 426 278 394 316 Q 368 292 368 232 Q 368 172 404 128 Z"
            fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Glowing fab towers clustered inside island -->
      <rect x="384" y="188" width="16" height="44" rx="3" fill="{pal["accent"]}"/>
      <rect x="404" y="206" width="14" height="36" rx="3" fill="{pal["accent"]}"/>
      <circle cx="396" cy="258" r="8" fill="{pal["shadow"]}"/>
    ''')


# ---------------------------------------------------------------------------
# BOOK 167 — L'arte di ricordare tutto (7 scenes)
# ---------------------------------------------------------------------------

def _s167_01(pal: dict) -> str:
    """From journalist to champion: reporter notepad ascending via memory cards to trophy."""
    cards = [(296, 266), (368, 226), (442, 198)]
    card_svgs = "".join(
        f'<rect x="{x - 20}" y="{y - 28}" width="40" height="56" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" transform="rotate({-12 + i * 12} {x} {y})"/>'
        f'<circle cx="{x}" cy="{y}" r="6" fill="{pal["accent"]}"/>'
        for i, (x, y) in enumerate(cards)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: Journalist notepad & pencil -->
      <g transform="translate(114, 196)">
        <rect x="0" y="0" width="108" height="134" rx="8" fill="{pal["cream"]}"/>
        <line x1="20" y1="36" x2="88" y2="36" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="20" y1="62" x2="78" y2="62" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="20" y1="88" x2="84" y2="88" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Ascending memory cards bridge -->
      <path d="M 244 268 Q 372 178 498 188" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.65"/>
      {card_svgs}
      <!-- Right: Champion trophy on podium -->
      <rect x="546" y="294" width="144" height="78" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(618, 178, 86, pal["accent"], 0.45, 0.16)}
      <path d="M 564 142 L 672 142 L 656 218 Q 618 250 580 218 Z" fill="{pal["accent"]}"/>
      <rect x="606" y="240" width="24" height="36" fill="{pal["cream"]}"/>
      <rect x="578" y="276" width="80" height="18" rx="6" fill="{pal["cream"]}"/>
      {star4(618, 184, 16, pal["cream"])}
    ''')


def _s167_02(pal: dict) -> str:
    """Memory palace: classical hall with 4 glowing alcoves holding distinct memorable objects."""
    xs = [166, 322, 478, 634]
    arches = ""
    for i, x in enumerate(xs):
        col = pal["accent"] if i % 2 == 0 else pal["cream"]
        arches += (
            f'<path d="M {x - 52} 336 L {x - 52} 184 A 52 52 0 0 1 {x + 52} 184 L {x + 52} 336 Z" '
            f'fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
            f'<circle cx="{x}" cy="242" r="20" fill="{col}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Classical palace roof -->
      <polygon points="88,128 400,52 712,128" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
      <rect x="96" y="128" width="608" height="20" rx="4" fill="{pal["cream"]}"/>
      {arches}
      <!-- Dotted mental walking path linking every alcove -->
      <path d="M 166 242 Q 244 294 322 242 Q 400 190 478 242 Q 556 294 634 242"
            fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      {halo(166, 242, 34, pal["accent"], 0.4, 0.14)}
      {halo(478, 242, 34, pal["accent"], 0.4, 0.14)}
    ''')


def _s167_03(pal: dict) -> str:
    """Bizarre imagery: giant playful cheese wedge tumbling down diagonal stairs."""
    steps = "".join(
        f'<rect x="{120 + i * 92}" y="{148 + i * 44}" width="110" height="{270 - i * 44}" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
        for i in range(6)
    )
    return wrap_svg(f'''
      {steps}
      <!-- Bouncing motion arc trail -->
      <path d="M 166 108 Q 262 34 342 134 Q 422 72 496 184" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7" opacity="0.72"/>
      <!-- Giant surreal cheese wheel tumbling down -->
      <g transform="translate(468, 198) rotate(24)">
        {halo(0, 0, 96, pal["accent"], 0.45, 0.18)}
        <circle cx="0" cy="0" r="68" fill="{pal["accent"]}"/>
        <polygon points="0,0 68,-18 68,18" fill="{pal["bg_dark"]}"/>
        <circle cx="-26" cy="-22" r="11" fill="{pal["bg_mid"]}" opacity="0.7"/>
        <circle cx="-18" cy="24" r="14" fill="{pal["bg_mid"]}" opacity="0.7"/>
        <circle cx="16" cy="-34" r="8" fill="{pal["bg_mid"]}" opacity="0.7"/>
      </g>
      {star4(328, 114, 14, pal["cream"])}
      {star4(582, 128, 16, pal["cream"])}
      {star4(594, 242, 10, pal["accent"])}
    ''')


def _s167_04(pal: dict) -> str:
    """Baker vs baker: empty flat sound bar vs rich vivid baker hat & warm bread loaf."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Surname 'Baker' = flat fading soundwave bar -->
      <g opacity="0.58">
        <circle cx="198" cy="222" r="64" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <rect x="134" y="102" width="128" height="36" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="158" y1="120" x2="238" y2="120" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Profession 'baker' = vivid chef hat + warm steaming loaf -->
      {halo(600, 186, 126, pal["accent"], 0.44, 0.16)}
      <circle cx="600" cy="244" r="64" fill="{pal["cream"]}"/>
      <!-- Iconic puffy chef hat above -->
      <circle cx="566" cy="140" r="28" fill="{pal["cream"]}"/>
      <circle cx="600" cy="122" r="34" fill="{pal["cream"]}"/>
      <circle cx="634" cy="140" r="28" fill="{pal["cream"]}"/>
      <rect x="556" y="152" width="88" height="36" rx="6" fill="{pal["accent"]}"/>
      <!-- Rising golden aroma sparks -->
      <path d="M 552 84 Q 544 64 556 50" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 600 72 Q 592 50 604 38" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 648 84 Q 640 64 652 50" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
    ''')


def _s167_05(pal: dict) -> str:
    """OK plateau: learning curve flattening into shelf broken by deliberate ascending steps."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Subtle chart grid -->
      <line x1="88" y1="242" x2="720" y2="242" stroke="{pal["muted"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.3"/>
      <!-- Fast initial climb then flat OK plateau -->
      <path d="M 88 352 Q 154 242 252 242 L 468 242" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Deliberate practice stairs breaking right through plateau -->
      <polyline points="468,242 522,242 522,196 576,196 576,152 630,152 630,104 686,104"
                fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      {halo(686, 104, 48, pal["accent"], 0.48, 0.2)}
      {star4(686, 104, 22, pal["cream"])}
      <!-- Small figure leaping off the plateau edge -->
      {figure(494, 152, pal["cream"], 0.56)}
    ''')


def _s167_06(pal: dict) -> str:
    """Chicken sexing: row of subtle silhouettes where trained eye lens spots one distinct mark."""
    xs = [152, 276, 400, 524, 648]
    chicks = []
    for i, x in enumerate(xs):
        is_target = i == 2
        col = pal["cream"] if is_target else pal["muted"]
        chicks.append(
            f'<g transform="translate({x}, 272)" opacity="{"1.0" if is_target else "0.62"}">'
            f'<ellipse cx="0" cy="18" rx="34" ry="26" fill="{col}"/>'
            f'<circle cx="16" cy="-16" r="18" fill="{col}"/>'
            f'<polygon points="32,-20 46,-14 32,-8" fill="{pal["accent"] if is_target else pal["muted"]}"/>'
            f'<circle cx="22" cy="-19" r="3" fill="{pal["shadow"]}"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      {"".join(chicks)}
      <!-- Expert sorting lens spotlighting the subtle distinction -->
      {halo(400, 266, 98, pal["accent"], 0.55, 0.16)}
      <circle cx="400" cy="266" r="76" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
      <line x1="454" y1="320" x2="508" y2="374" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      {checkmark(400, 128, 24, pal["accent"], pal["cream"])}
    ''')


def _s167_07(pal: dict) -> str:
    """A life worth remembering: compressed identical tiles vs long vivid landmark timeline."""
    grey_tiles = "".join(
        f'<rect x="{128 + i * 44}" y="114" width="34" height="58" rx="6" fill="{pal["muted"]}" opacity="0.52"/>'
        for i in range(6)
    )
    landmarks = [
        (132, pal["accent"]), (238, pal["cream"]), (344, pal["accent"]),
        (450, pal["cream"]), (556, pal["accent"]), (662, pal["cream"]),
    ]
    lm_svgs = "".join(
        f'<line x1="{x}" y1="292" x2="{x}" y2="252" stroke="{col}" stroke-width="3"/>'
        f'<circle cx="{x}" cy="242" r="22" fill="{pal["shadow"]}" stroke="{col}" stroke-width="4"/>'
        f'{star4(x, 242, 10, col)}'
        for x, col in landmarks
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- UPPER: Compressed repeated identical days flying past quickly -->
      <line x1="92" y1="143" x2="432" y2="143" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.4"/>
      {grey_tiles}
      <!-- LOWER: Rich long stretched horizon ribbon filled with vivid new memories -->
      {halo(662, 242, 62, pal["accent"], 0.42, 0.16)}
      <line x1="78" y1="292" x2="722" y2="292" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      {lm_svgs}
    ''')


SCENES_BY_BOOK = {
    68: [
        _s068_01, _s068_02, _s068_03, _s068_04, _s068_05,
        _s068_06, _s068_07, _s068_08, _s068_09, _s068_10,
    ],
    97: [
        _s097_01, _s097_02, _s097_03, _s097_04, _s097_05, _s097_06, _s097_07,
    ],
    110: [
        _s110_01, _s110_02, _s110_03, _s110_04, _s110_05, _s110_06, _s110_07,
    ],
    129: [
        _s129_01, _s129_02, _s129_03, _s129_04, _s129_05, _s129_06, _s129_07,
    ],
    148: [
        _s148_01, _s148_02, _s148_03, _s148_04, _s148_05, _s148_06, _s148_07,
    ],
    167: [
        _s167_01, _s167_02, _s167_03, _s167_04, _s167_05, _s167_06, _s167_07,
    ],
}
