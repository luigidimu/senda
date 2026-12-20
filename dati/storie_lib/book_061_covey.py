import math
from .base import wrap_svg, floor_band, split_divider, halo, figure, jar, checkmark, star4


def s01_pause_space(p: dict) -> str:
    """Luminous pause space between stimulus arrow and chosen response beam."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Incoming stimulus arrow -->
      <line x1="68" y1="216" x2="262" y2="216" stroke="{p["muted"]}" stroke-width="10"/>
      <polygon points="282,216 248,194 248,238" fill="{p["muted"]}"/>
      <!-- Calm luminous pause gap / choice sanctuary -->
      {halo(400, 216, 104, p["accent"], 0.55, 0.16)}
      <circle cx="400" cy="216" r="64" fill="{p["bg_mid"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <rect x="380" y="188" width="14" height="56" rx="4" fill="{p["cream"]}"/>
      <rect x="406" y="188" width="14" height="56" rx="4" fill="{p["cream"]}"/>
      <!-- Chosen golden upward beam -->
      <line x1="484" y1="192" x2="684" y2="112" stroke="{p["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="712,102 670,96 688,136" fill="{p["accent"]}"/>
    ''')


def s02_circle_influence(p: dict) -> str:
    """Traffic jam: fuming horn cloud vs calm headphones & expanding circle of influence."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Stuck cars & angry spikes -->
      <rect x="86" y="272" width="106" height="44" rx="10" fill="{p["muted"]}"/>
      <rect x="218" y="272" width="106" height="44" rx="10" fill="{p["muted"]}"/>
      <polyline points="122,196 168,148 202,202 248,136 286,192" fill="none" stroke="{p["accent"]}" stroke-width="5"/>
      <!-- RIGHT: Expanding calm circle of influence & headphones -->
      <circle cx="600" cy="216" r="118" fill="none" stroke="{p["muted"]}" stroke-width="2" stroke-dasharray="6 7" opacity="0.45"/>
      {halo(600, 216, 86, p["accent"], 0.65, 0.2)}
      <path d="M 556 226 A 44 44 0 0 1 644 226" fill="none" stroke="{p["cream"]}" stroke-width="8"/>
      <rect x="544" y="216" width="20" height="46" rx="9" fill="{p["accent"]}"/>
      <rect x="636" y="216" width="20" height="46" rx="9" fill="{p["accent"]}"/>
    ''')


def s03_end_in_mind(p: dict) -> str:
    """Quiet distant horizon beacon refocusing a cluttered weekly calendar grid."""
    grid = "".join(
        f'<rect x="{104 + (i % 4) * 52}" y="{134 + (i // 4) * 46}" width="38" height="32" rx="4" fill="{p["muted"]}" opacity="0.32"/>'
        for i in range(12)
    )
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {grid}
      <!-- Crisp sightline beam toward golden north star beacon -->
      <line x1="200" y1="226" x2="604" y2="128" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <circle cx="200" cy="226" r="14" fill="{p["cream"]}"/>
      {halo(612, 126, 78, p["accent"], 0.55, 0.2)}
      {star4(612, 126, 40, p["accent"])}
      <circle cx="612" cy="126" r="12" fill="{p["cream"]}"/>
    ''')


def s04_big_rocks(p: dict) -> str:
    """Two jars: sand-first overflowing rocks vs big-rocks-first fitting everything cleanly."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- LEFT: Sand first (big rock stuck overflowing top) -->
      {jar(174, 152, 148, 212, p["muted"], p["shadow"], False)}
      <rect x="184" y="238" width="128" height="118" rx="8" fill="{p["muted"]}" opacity="0.55"/>
      <circle cx="248" cy="128" r="34" fill="{p["cream"]}" opacity="0.8"/>
      <!-- RIGHT: Big rocks first, neatly filled -->
      {jar(478, 152, 148, 212, p["accent"], p["shadow"], True)}
      <circle cx="526" cy="316" r="32" fill="{p["cream"]}"/>
      <circle cx="578" cy="316" r="32" fill="{p["cream"]}"/>
      <circle cx="552" cy="260" r="34" fill="{p["accent"]}"/>
      <circle cx="516" cy="212" r="12" fill="{p["muted"]}" opacity="0.7"/>
      <circle cx="586" cy="212" r="12" fill="{p["muted"]}" opacity="0.7"/>
      {checkmark(552, 118, 22, p["accent"], p["cream"])}
    ''')


def s05_glasses(p: dict) -> str:
    """Doctor offering his own eyeglasses to the wrong eyes vs clear shared lens."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Large minimalist eyeglasses -->
      <circle cx="276" cy="218" r="82" fill="{p["cream"]}" fill-opacity="0.14" stroke="{p["cream"]}" stroke-width="10"/>
      <circle cx="524" cy="218" r="82" fill="{p["accent"]}" fill-opacity="0.16" stroke="{p["accent"]}" stroke-width="10"/>
      <path d="M 358 206 Q 400 176 442 206" fill="none" stroke="{p["cream"]}" stroke-width="10"/>
      <line x1="194" y1="202" x2="108" y2="176" stroke="{p["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <line x1="606" y1="202" x2="692" y2="176" stroke="{p["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Crisp sharp eye vs blurred rings -->
      <circle cx="276" cy="218" r="24" fill="{p["cream"]}" opacity="0.45"/>
      <circle cx="524" cy="218" r="22" fill="{p["accent"]}"/>
      <circle cx="524" cy="218" r="8" fill="{p["cream"]}"/>
    ''')


def s06_sharpen_saw(p: dict) -> str:
    """Dulled midnight saw vs sharp golden saw beside pine tree, book & crescent moon."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Dulled jagged blade & drained bar -->
      <rect x="108" y="216" width="184" height="32" rx="4" fill="{p["muted"]}" opacity="0.5"/>
      <rect x="108" y="292" width="184" height="16" rx="8" fill="{p["shadow"]}"/>
      <rect x="108" y="292" width="42" height="16" rx="8" fill="{p["muted"]}"/>
      <!-- RIGHT: Renewal symbols (pine tree, moon, sharp blade) -->
      <polygon points="560,118 624,232 496,232" fill="{p["accent"]}"/>
      <polygon points="560,174 636,288 484,288" fill="{p["cream"]}" opacity="0.9"/>
      <rect x="546" y="288" width="28" height="78" fill="{p["shadow"]}"/>
      <circle cx="672" cy="126" r="34" fill="{p["cream"]}"/>
      <circle cx="688" cy="116" r="28" fill="{p["bg_dark"]}"/>
    ''')


def s07_subway_shift(p: dict) -> str:
    """Subway window transforming from harsh jagged lines into calm compassionate glow."""
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Subway window frame -->
      <rect x="148" y="88" width="504" height="254" rx="28" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="5"/>
      <!-- Left harsh noise -->
      <polyline points="184,216 218,164 252,262 288,152 326,246 362,216" fill="none" stroke="{p["muted"]}" stroke-width="5"/>
      <line x1="400" y1="112" x2="400" y2="318" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.4"/>
      <!-- Right warm compassionate heart halo -->
      {halo(526, 216, 86, p["accent"], 0.55, 0.2)}
      <path d="M 526 246 C 492 222 490 192 510 186 C 519 183 524 190 526 196 C 528 190 533 183 542 186 C 562 192 560 222 526 246 Z" fill="{p["accent"]}"/>
    ''')


def s08_roots(p: dict) -> str:
    """Deep hidden tree roots supporting healthy trunk & crown above soil."""
    return wrap_svg(f'''
      <rect x="0" y="232" width="800" height="218" fill="{p["shadow"]}" opacity="0.62"/>
      <line x1="48" y1="232" x2="752" y2="232" stroke="{p["cream"]}" stroke-width="2.5"/>
      <!-- Deep symmetrical golden roots underground -->
      <path d="M 400 232 Q 368 298 286 356" fill="none" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 400 232 Q 432 298 514 356" fill="none" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 400 232 Q 396 318 400 382" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Trunk & radiant canopy above -->
      <rect x="384" y="138" width="32" height="94" fill="{p["cream"]}"/>
      {halo(400, 118, 92, p["accent"], 0.38, 0.14)}
      <circle cx="400" cy="118" r="64" fill="{p["cream"]}"/>
      <circle cx="400" cy="118" r="24" fill="{p["accent"]}"/>
    ''')


def s09_golden_egg(p: dict) -> str:
    """Golden egg glowing intact above balanced nest vs shattered empty shell."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Intact golden egg protected in nest -->
      {halo(200, 206, 98, p["accent"], 0.5, 0.18)}
      <ellipse cx="200" cy="206" rx="48" ry="66" fill="{p["accent"]}"/>
      <path d="M 118 268 Q 200 336 282 268" fill="none" stroke="{p["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- RIGHT: Cracked empty shell -->
      <polygon points="546,278 564,218 584,252 600,206 616,252 636,218 654,278" fill="none" stroke="{p["muted"]}" stroke-width="5" stroke-linejoin="round"/>
      <line x1="518" y1="308" x2="682" y2="308" stroke="{p["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
    ''')


def s10_trust_jar(p: dict) -> str:
    """Full golden trust coin jar cushioning a small single crack."""
    coins = "".join(
        f'<rect x="338" y="{318 - i * 24}" width="124" height="16" rx="6" fill="{p["accent"] if i % 2 == 0 else p["cream"]}"/>'
        for i in range(6)
    )
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {jar(312, 126, 176, 238, p["cream"], p["shadow"], True)}
      {coins}
      <!-- Tiny harmless surface scratch above full balance -->
      <polyline points="424,148 442,168 428,184" fill="none" stroke="{p["cream"]}" stroke-width="3.5" opacity="0.7"/>
    ''')


def s11_win_win(p: dict) -> str:
    """Rising golden tide lifting three sleek geometric boats equally."""
    boats = "".join(
        f'<polygon points="{x - 52},228 {x + 52},228 {x + 36},262 {x - 36},262" fill="{p["cream"] if i != 1 else p["accent"]}"/>'
        f'<polygon points="{x},134 {x},218 {x + 38},218" fill="{p["accent"] if i != 1 else p["cream"]}"/>'
        for i, x in enumerate([196, 400, 604])
    )
    return wrap_svg(f'''
      <rect x="0" y="266" width="800" height="184" fill="{p["shadow"]}" opacity="0.65"/>
      <path d="M 0 266 Q 100 242 200 266 T 400 266 T 600 266 T 800 266" fill="none" stroke="{p["accent"]}" stroke-width="6"/>
      <path d="M 0 308 Q 100 288 200 308 T 400 308 T 600 308 T 800 308" fill="none" stroke="{p["cream"]}" stroke-width="2.5" opacity="0.45"/>
      {boats}
    ''')


def s12_third_alt(p: dict) -> str:
    """Lake waves & nearby house united by a luminous golden camp tent (third alternative)."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Left: blue-toned lake waves -->
      <path d="M 76 306 Q 138 282 200 306 T 318 306" fill="none" stroke="{p["cream"]}" stroke-width="5"/>
      <path d="M 76 336 Q 138 316 200 336 T 318 336" fill="none" stroke="{p["cream"]}" stroke-width="3" opacity="0.5"/>
      <!-- Right: cozy house -->
      <polygon points="552,276 626,204 700,276" fill="{p["muted"]}"/>
      <rect x="572" y="276" width="108" height="80" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <!-- Center glowing golden tent uniting both desires -->
      {halo(400, 264, 118, p["accent"], 0.45, 0.16)}
      <polygon points="296,356 400,192 504,356" fill="{p["accent"]}"/>
      <polygon points="374,356 400,278 426,356" fill="{p["bg_dark"]}"/>
      {star4(400, 126, 22, p["cream"])}
    ''')


SCENES = [
    s01_pause_space, s02_circle_influence, s03_end_in_mind, s04_big_rocks,
    s05_glasses, s06_sharpen_saw, s07_subway_shift, s08_roots,
    s09_golden_egg, s10_trust_jar, s11_win_win, s12_third_alt,
]
