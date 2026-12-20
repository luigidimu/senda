from .base import wrap_svg, floor_band, split_divider, halo, checkmark, star4


def s01_win_without_fight(p: dict) -> str:
    """Intact sunlit citadel gate opening peacefully vs rubble."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {halo(400, 198, 128, p["accent"], 0.4, 0.14)}
      <!-- Intact fortress gate walls -->
      <rect x="218" y="128" width="364" height="228" fill="{p["cream"]}"/>
      <rect x="218" y="102" width="52" height="26" fill="{p["cream"]}"/>
      <rect x="302" y="102" width="52" height="26" fill="{p["cream"]}"/>
      <rect x="386" y="102" width="52" height="26" fill="{p["accent"]}"/>
      <rect x="470" y="102" width="52" height="26" fill="{p["cream"]}"/>
      <rect x="530" y="102" width="52" height="26" fill="{p["cream"]}"/>
      <!-- Open welcoming golden archway -->
      <path d="M 332 356 L 332 232 A 68 68 0 0 1 468 232 L 468 356 Z" fill="{p["bg_dark"]}"/>
      <polygon points="348,356 452,356 420,232 380,232" fill="{p["accent"]}"/>
    ''')


def s02_know_both(p: dict) -> str:
    """Two-sided interview table revealing both scroll (self) and cost gears (other)."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <rect x="132" y="246" width="536" height="18" rx="6" fill="{p["cream"]}"/>
      <!-- Left: Your CV/scroll -->
      <rect x="184" y="114" width="128" height="132" rx="10" fill="{p["cream"]}"/>
      <line x1="210" y1="152" x2="286" y2="152" stroke="{p["bg_dark"]}" stroke-width="5"/>
      <line x1="210" y1="180" x2="268" y2="180" stroke="{p["bg_dark"]}" stroke-width="4" opacity="0.5"/>
      <line x1="210" y1="206" x2="280" y2="206" stroke="{p["bg_dark"]}" stroke-width="4" opacity="0.5"/>
      <!-- Right: Other side's real priority (hidden cost-cut gauge) -->
      {halo(552, 174, 86, p["accent"], 0.5, 0.16)}
      <circle cx="552" cy="174" r="54" fill="{p["accent"]}"/>
      <line x1="522" y1="196" x2="582" y2="152" stroke="{p["cream"]}" stroke-width="8" stroke-linecap="round"/>
    ''')


def s03_south_pole(p: dict) -> str:
    """Amundsen's neat supply depots & smooth route vs chaotic storm detour."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Mountain horizon -->
      <polygon points="88,366 264,174 440,366" fill="{p["shadow"]}"/>
      <polygon points="356,366 544,122 728,366" fill="{p["shadow"]}"/>
      <!-- Chaotic dashed storm track (Scott) -->
      <polyline points="88,342 184,296 226,338 308,266 376,312 436,246" fill="none" stroke="{p["muted"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <!-- Neat prepared golden route with supply flags (Amundsen) -->
      <polyline points="88,342 238,248 396,196 544,126" fill="none" stroke="{p["accent"]}" stroke-width="6"/>
      <circle cx="238" cy="248" r="10" fill="{p["cream"]}"/>
      <circle cx="396" cy="196" r="10" fill="{p["cream"]}"/>
      {star4(544, 114, 24, p["accent"])}
    ''')


def s04_bakery(p: dict) -> str:
    """Warm glowing artisan bakery loaf beside giant rigid gray megastore box."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Rigid huge gray megastore left -->
      <rect x="76" y="132" width="298" height="234" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      <rect x="114" y="178" width="222" height="22" fill="{p["muted"]}" opacity="0.35"/>
      <rect x="114" y="232" width="222" height="22" fill="{p["muted"]}" opacity="0.35"/>
      <!-- Warm artisan bakery arch & golden loaf right -->
      {halo(584, 232, 128, p["accent"], 0.45, 0.16)}
      <path d="M 484 366 L 484 214 A 100 100 0 0 1 684 214 L 684 366 Z" fill="{p["cream"]}"/>
      <ellipse cx="584" cy="272" rx="64" ry="38" fill="{p["accent"]}"/>
      <line x1="558" y1="254" x2="574" y2="274" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="588" y1="250" x2="604" y2="270" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def s05_terrain(p: dict) -> str:
    """Hurried hallway ambush bypassed in favor of calm prepared sunlit table."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Narrow cramped corridor -->
      <polygon points="88,88 164,148 164,316 88,366" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
      <polygon points="312,88 236,148 236,316 312,366" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
      <circle cx="200" cy="226" r="24" fill="{p["muted"]}" opacity="0.55"/>
      <!-- RIGHT: Wide open sunlit negotiation table -->
      {halo(600, 146, 82, p["accent"], 0.45, 0.16)}
      <rect x="478" y="252" width="244" height="18" rx="6" fill="{p["cream"]}"/>
      <rect x="518" y="214" width="64" height="38" rx="4" fill="{p["accent"]}"/>
      <rect x="618" y="214" width="64" height="38" rx="4" fill="{p["cream"]}" opacity="0.88"/>
    ''')


def s06_speed(p: dict) -> str:
    """Endless magnifying glass over tiny button while rival ship sails ahead."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Left: magnifying glass obsessing over tiny circle -->
      <circle cx="208" cy="206" r="76" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="8"/>
      <line x1="262" y1="260" x2="318" y2="316" stroke="{p["muted"]}" stroke-width="14" stroke-linecap="round"/>
      <circle cx="208" cy="206" r="14" fill="{p["cream"]}" opacity="0.6"/>
      <!-- Right: Fast sleek ship speeding forward across water -->
      <polygon points="452,306 692,306 654,352 486,352" fill="{p["cream"]}"/>
      <polygon points="562,102 562,288 672,288" fill="{p["accent"]}"/>
      <line x1="396" y1="264" x2="452" y2="264" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="376" y1="292" x2="442" y2="292" stroke="{p["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.5"/>
    ''')


def s07_shield_clock(p: dict) -> str:
    """Calm composed shield concealing inner urgency clock from outside eyes."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Outer serene composed shield -->
      <polygon points="400,72 544,132 522,286 400,362 278,286 256,132" fill="{p["cream"]}"/>
      <polygon points="400,104 514,154 496,270 400,330 304,270 286,154" fill="{p["bg_dark"]}"/>
      <!-- Hidden inner urgency clock -->
      <circle cx="400" cy="212" r="56" fill="{p["accent"]}" opacity="0.22" stroke="{p["accent"]}" stroke-width="4"/>
      <line x1="400" y1="212" x2="400" y2="174" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="400" y1="212" x2="432" y2="226" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
    ''')


def s08_boulder_momentum(p: dict) -> str:
    """Massive golden boulder poised on steep mountain slope ready to roll with momentum."""
    return wrap_svg(f'''
      <!-- Steep mountain slope descending right -->
      <polygon points="0,126 226,126 746,450 0,450" fill="{p["shadow"]}"/>
      <line x1="0" y1="126" x2="226" y2="126" stroke="{p["cream"]}" stroke-width="3"/>
      <line x1="226" y1="126" x2="746" y2="450" stroke="{p["cream"]}" stroke-width="3"/>
      <!-- Giant golden boulder poised right on the edge -->
      {halo(256, 78, 72, p["accent"], 0.45, 0.14)}
      <circle cx="256" cy="78" r="54" fill="{p["accent"]}"/>
      <!-- Kinetic momentum trajectory downslope -->
      <path d="M 326 112 L 626 298" stroke="{p["accent"]}" stroke-width="6" stroke-dasharray="10 10"/>
      <polygon points="646,310 612,306 628,282" fill="{p["accent"]}"/>
    ''')


SCENES = [
    s01_win_without_fight, s02_know_both, s03_south_pole, s04_bakery,
    s05_terrain, s06_speed, s07_shield_clock, s08_boulder_momentum,
]
