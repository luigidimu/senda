from .base import wrap_svg, floor_band, split_divider, halo, figure, checkmark, star4


def s01_crowley(p: dict) -> str:
    """Two-Gun Crowley's jacket & glowing good heart under searchlight beams."""
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Searchlight beams from sides -->
      <polygon points="0,42 120,0 442,376 286,376" fill="{p["cream"]}" opacity="0.09"/>
      <polygon points="800,42 680,0 358,376 514,376" fill="{p["cream"]}" opacity="0.09"/>
      <!-- Coat silhouette -->
      <polygon points="316,120 358,100 400,136 442,100 484,120 518,292 468,302 456,204 452,366 348,366 344,204 332,302 282,292"
               fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <!-- Lapels -->
      <polygon points="358,100 400,136 374,204 344,162" fill="{p["muted"]}" opacity="0.5"/>
      <polygon points="442,100 400,136 426,204 456,162" fill="{p["muted"]}" opacity="0.5"/>
      <!-- Glowing heart inside -->
      {halo(400, 234, 58, p["accent"], 0.45, 0.2)}
      <path d="M 400 264 C 362 238 358 206 382 200 C 393 197 398 205 400 212 C 402 205 407 197 418 200 C 442 206 438 238 400 264 Z"
            fill="{p["accent"]}"/>
      <!-- Note envelope peeking from pocket -->
      <rect x="414" y="294" width="32" height="22" rx="2" fill="{p["cream"]}" transform="rotate(-12 430 305)"/>
      <line x1="420" y1="302" x2="438" y2="298" stroke="{p["shadow"]}" stroke-width="2"/>
    ''')


def s02_praise(p: dict) -> str:
    """Steel beam & glowing specific praise badge vs dim generic bubble."""
    return wrap_svg(f'''
      {floor_band(p, 370)}
      <!-- Structural steel I-beam horizontal -->
      <rect x="74" y="296" width="652" height="18" rx="3" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2"/>
      <rect x="74" y="346" width="652" height="18" rx="3" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2"/>
      <rect x="92" y="314" width="616" height="32" fill="{p["bg_mid"]}"/>
      <!-- Left: dim generic speech bubble -->
      <g opacity="0.45">
        <rect x="132" y="138" width="184" height="92" rx="24" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <polygon points="182,230 202,230 176,262" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="168" y1="184" x2="280" y2="184" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Right: radiant specific praise medal badge -->
      {halo(546, 174, 108, p["accent"], 0.45, 0.16)}
      <circle cx="546" cy="174" r="66" fill="{p["accent"]}"/>
      <circle cx="546" cy="174" r="50" fill="none" stroke="{p["cream"]}" stroke-width="3" opacity="0.7"/>
      {star4(546, 174, 34, p["cream"])}
      <path d="M 522 232 L 510 294 L 546 276 L 582 294 L 570 232" fill="{p["cream"]}" opacity="0.9"/>
      <!-- Spark accents -->
      {star4(442, 108, 12, p["cream"])}
      {star4(648, 118, 10, p["accent"])}
    ''')


def s03_coffee(p: dict) -> str:
    """Coffee machine monologue cloud vs attentive warm question & cup."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Monologue wall cloud -->
      <g transform="translate(88, 116)">
        <rect x="0" y="138" width="90" height="112" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="16" y="156" width="58" height="32" rx="4" fill="{p["bg_mid"]}"/>
        <rect x="30" y="218" width="30" height="24" rx="3" fill="{p["muted"]}" opacity="0.6"/>
        <!-- Giant overwhelming monologue bubble -->
        <rect x="108" y="12" width="174" height="112" rx="22" fill="{p["muted"]}" opacity="0.34" stroke="{p["muted"]}" stroke-width="2.5"/>
        <line x1="132" y1="42" x2="258" y2="42" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.35"/>
        <line x1="132" y1="68" x2="244" y2="68" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.35"/>
        <line x1="132" y1="94" x2="252" y2="94" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.35"/>
        <circle cx="152" cy="186" r="22" fill="{p["muted"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Warm attentive coffee cup + glowing question arc -->
      <g transform="translate(474, 96)">
        {halo(130, 128, 112, p["accent"], 0.4, 0.14)}
        <!-- Steaming cup -->
        <path d="M 74 176 L 186 176 L 172 258 Q 168 270 152 270 L 108 270 Q 92 270 88 258 Z" fill="{p["cream"]}"/>
        <path d="M 184 190 Q 218 190 218 214 Q 218 238 180 238" fill="none" stroke="{p["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <ellipse cx="130" cy="272" rx="74" ry="10" fill="{p["accent"]}" opacity="0.88"/>
        <!-- Graceful question mark in warm steam -->
        <path d="M 102 88 A 28 28 0 1 1 144 112 C 134 120 130 128 130 138" fill="none" stroke="{p["accent"]}" stroke-width="9" stroke-linecap="round"/>
        <circle cx="130" cy="156" r="6" fill="{p["accent"]}"/>
      </g>
    ''')


def s04_names(p: dict) -> str:
    """Connected glowing name-cards network creating immediate bonds."""
    cards = [(164, 134), (400, 96), (636, 146), (254, 286), (546, 282)]
    edges = [(0, 1), (1, 2), (0, 3), (1, 3), (1, 4), (2, 4), (3, 4)]
    lines = "".join(
        f'<line x1="{cards[a][0]}" y1="{cards[a][1]}" x2="{cards[b][0]}" y2="{cards[b][1]}" stroke="{p["accent"]}" stroke-width="2.5" opacity="0.58"/>'
        for a, b in edges
    )
    items = []
    for i, (cx, cy) in enumerate(cards):
        is_c = i == 1
        w, h = (156, 82) if is_c else (128, 66)
        col = p["accent"] if is_c else p["cream"]
        items.append(
            f'<g>'
            f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="12" fill="{p["shadow"]}" stroke="{col}" stroke-width="{"4" if is_c else "3"}"/>'
            f'<circle cx="{cx - w * 0.28}" cy="{cy}" r="{16 if is_c else 12}" fill="{col}"/>'
            f'<rect x="{cx - w * 0.08}" y="{cy - 11}" width="{w * 0.44}" height="8" rx="4" fill="{p["cream"]}"/>'
            f'<rect x="{cx - w * 0.08}" y="{cy + 4}" width="{w * 0.28}" height="6" rx="3" fill="{p["muted"]}"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      <circle cx="400" cy="212" r="196" fill="none" stroke="{p["cream"]}" stroke-width="1" stroke-dasharray="5 8" opacity="0.18"/>
      {halo(400, 96, 84, p["accent"], 0.35, 0.12)}
      {lines}
      {"".join(items)}
    ''')


def s05_botanist(p: dict) -> str:
    """Dinner table flourishing potted plant & attentive listener across table."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Dinner table top -->
      <rect x="134" y="256" width="532" height="16" rx="6" fill="{p["cream"]}" opacity="0.9"/>
      <rect x="184" y="272" width="16" height="84" fill="{p["shadow"]}"/>
      <rect x="600" y="272" width="16" height="84" fill="{p["shadow"]}"/>
      <!-- Left: Botanist speaking warmly -->
      {figure(208, 134, p["cream"], 0.9)}
      <!-- Right: Attentive listener leaning in -->
      {figure(592, 134, p["accent"], 0.9)}
      <!-- Centerpiece: Flourishing potted plant growing tall -->
      <g transform="translate(400, 256)">
        {halo(0, -108, 86, p["accent"], 0.35, 0.12)}
        <polygon points="-32,-52 32,-52 24,0 -24,0" fill="{p["accent"]}"/>
        <rect x="-38" y="-62" width="76" height="12" rx="4" fill="{p["cream"]}"/>
        <line x1="0" y1="-62" x2="0" y2="-168" stroke="{p["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <ellipse cx="-26" cy="-98" rx="22" ry="11" transform="rotate(-32 -26 -98)" fill="{p["cream"]}"/>
        <ellipse cx="26" cy="-98" rx="22" ry="11" transform="rotate(32 26 -98)" fill="{p["cream"]}"/>
        <ellipse cx="-24" cy="-136" rx="20" ry="10" transform="rotate(-28 -24 -136)" fill="{p["accent"]}"/>
        <ellipse cx="24" cy="-136" rx="20" ry="10" transform="rotate(28 24 -136)" fill="{p["accent"]}"/>
        <circle cx="0" cy="-174" r="14" fill="{p["accent"]}"/>
      </g>
      <!-- Gentle sound arcs moving from left to right -->
      <path d="M 278 138 Q 320 112 362 128" fill="none" stroke="{p["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.55"/>
      <path d="M 438 128 Q 480 112 522 138" fill="none" stroke="{p["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.65"/>
    ''')


def s06_dinner_kick(p: dict) -> str:
    """Dinner debate above vs calm friend warning tap under tablecloth."""
    return wrap_svg(f'''
      {floor_band(p, 386)}
      <!-- Above table: sharp clashing debate bubbles -->
      <rect x="214" y="64" width="128" height="62" rx="16" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
      <line x1="238" y1="95" x2="318" y2="95" stroke="{p["cream"]}" stroke-width="4" opacity="0.5"/>
      <rect x="458" y="64" width="128" height="62" rx="16" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="2.5"/>
      <line x1="482" y1="95" x2="562" y2="95" stroke="{p["accent"]}" stroke-width="4"/>
      <line x1="364" y1="74" x2="436" y2="116" stroke="{p["cream"]}" stroke-width="3" opacity="0.35"/>
      <line x1="436" y1="74" x2="364" y2="116" stroke="{p["cream"]}" stroke-width="3" opacity="0.35"/>
      <!-- Table & draping tablecloth -->
      <rect x="132" y="176" width="536" height="22" rx="6" fill="{p["cream"]}"/>
      <path d="M 156 198 L 644 198 L 644 268 Q 520 250 400 268 Q 280 250 156 268 Z" fill="{p["cream"]}" opacity="0.24"/>
      <!-- Underneath table: glowing subtle warning ripple between shoes/legs -->
      <rect x="268" y="256" width="20" height="122" rx="6" fill="{p["cream"]}" opacity="0.82"/>
      <rect x="512" y="256" width="20" height="122" rx="6" fill="{p["accent"]}"/>
      <line x1="296" y1="342" x2="500" y2="342" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      {halo(400, 342, 42, p["accent"], 0.65, 0.2)}
      <circle cx="400" cy="342" r="14" fill="{p["accent"]}"/>
      <circle cx="400" cy="342" r="5" fill="{p["cream"]}"/>
    ''')


def s07_fishing(p: dict) -> str:
    """Strawberries crossed out above water; golden worm bait attracting fish below."""
    return wrap_svg(f'''
      <!-- Waterline -->
      <rect x="0" y="218" width="800" height="232" fill="{p["shadow"]}" opacity="0.62"/>
      <path d="M 0 218 Q 100 206 200 218 T 400 218 T 600 218 T 800 218" fill="none" stroke="{p["cream"]}" stroke-width="3" opacity="0.6"/>
      <!-- Left above water: strawberry crossed out (what YOU like) -->
      <g transform="translate(216, 118)" opacity="0.68">
        <path d="M 0 42 C -32 10 -34 -22 0 -22 C 34 -22 32 10 0 42 Z" fill="{p["accent"]}"/>
        <polygon points="-16,-22 0,-36 16,-22" fill="{p["cream"]}"/>
        <circle cx="-10" cy="2" r="2.2" fill="{p["cream"]}"/>
        <circle cx="8" cy="6" r="2.2" fill="{p["cream"]}"/>
        <circle cx="0" cy="20" r="2.2" fill="{p["cream"]}"/>
        <circle cx="0" cy="6" r="56" fill="none" stroke="{p["cream"]}" stroke-width="3.5" opacity="0.72"/>
        <line x1="-40" y1="-34" x2="40" y2="46" stroke="{p["cream"]}" stroke-width="3.5" opacity="0.72"/>
      </g>
      <!-- Right: Fishing line descending to golden hook attracting fish -->
      <path d="M 520 26 L 520 296 Q 520 324 494 324 Q 474 324 474 306" fill="none" stroke="{p["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      {halo(494, 312, 46, p["accent"], 0.5, 0.18)}
      <circle cx="494" cy="306" r="11" fill="{p["accent"]}"/>
      <!-- Sleek fish swimming straight toward bait -->
      <g transform="translate(342, 314)">
        <path d="M 86 0 Q 34 -42 -28 0 Q 34 42 86 0 Z" fill="{p["cream"]}"/>
        <polygon points="-24,0 -62,-28 -62,28" fill="{p["cream"]}" opacity="0.88"/>
        <circle cx="56" cy="-8" r="5" fill="{p["shadow"]}"/>
      </g>
      <!-- Smaller second fish -->
      <g transform="translate(658, 336) scale(-0.7, 0.7)">
        <path d="M 86 0 Q 34 -42 -28 0 Q 34 42 86 0 Z" fill="{p["muted"]}"/>
        <polygon points="-24,0 -62,-28 -62,28" fill="{p["muted"]}"/>
      </g>
    ''')


def s08_smile(p: dict) -> str:
    """Cold dark monitor stare vs warm radiant welcoming smile glow."""
    return wrap_svg(f'''
      {floor_band(p, 370)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Cold flat monitor -->
      <g transform="translate(96, 128)" opacity="0.65">
        <rect x="0" y="0" width="208" height="142" rx="10" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4"/>
        <line x1="68" y1="74" x2="140" y2="74" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="78" cy="48" r="6" fill="{p["muted"]}"/>
        <circle cx="130" cy="48" r="6" fill="{p["muted"]}"/>
        <rect x="86" y="142" width="36" height="44" fill="{p["muted"]}"/>
        <rect x="52" y="186" width="104" height="12" rx="4" fill="{p["muted"]}"/>
      </g>
      <!-- RIGHT: Warm radiant smile orb -->
      <g transform="translate(600, 206)">
        {halo(0, 0, 142, p["accent"], 0.45, 0.16)}
        <circle cx="0" cy="0" r="88" fill="{p["cream"]}"/>
        <circle cx="-30" cy="-20" r="9" fill="{p["shadow"]}"/>
        <circle cx="30" cy="-20" r="9" fill="{p["shadow"]}"/>
        <path d="M -42 14 Q 0 58 42 14" fill="none" stroke="{p["accent"]}" stroke-width="10" stroke-linecap="round"/>
      </g>
    ''')


def s09_common_ground(p: dict) -> str:
    """Crossed-arms barrier replaced by shared golden bridge connecting two figures."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {figure(176, 152, p["cream"], 0.92)}
      {figure(624, 152, p["cream"], 0.92)}
      <!-- Shared luminous golden arch bridge connecting both -->
      <path d="M 218 320 A 182 182 0 0 1 582 320" fill="none" stroke="{p["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <path d="M 252 320 A 148 148 0 0 1 548 320" fill="none" stroke="{p["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.55"/>
      <!-- Shared center target star -->
      {halo(400, 138, 48, p["accent"], 0.5, 0.18)}
      <circle cx="400" cy="138" r="22" fill="{p["accent"]}"/>
      {checkmark(400, 138, 22, p["accent"], p["cream"])}
      <!-- Subtle faint crossed line low between feet (replaced) -->
      <line x1="358" y1="322" x2="442" y2="322" stroke="{p["muted"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.45"/>
    ''')


def s10_co_create(p: dict) -> str:
    """Open blueprint draft with pencil co-drawing the final glowing golden line."""
    return wrap_svg(f'''
      <!-- Drafting table sheet -->
      <rect x="132" y="76" width="536" height="298" rx="12" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <!-- Subtle grid lines -->
      {"".join(f'<line x1="168" y1="{y}" x2="632" y2="{y}" stroke="{p["muted"]}" stroke-width="1" opacity="0.22"/>' for y in range(126, 350, 44))}
      {"".join(f'<line x1="{x}" y1="100" x2="{x}" y2="350" stroke="{p["muted"]}" stroke-width="1" opacity="0.22"/>' for x in range(190, 620, 64))}
      <!-- Existing blueprint draft lines (cream) -->
      <polyline points="184,296 276,222 368,254 456,168" fill="none" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="184" cy="296" r="9" fill="{p["cream"]}"/>
      <circle cx="276" cy="222" r="9" fill="{p["cream"]}"/>
      <circle cx="368" cy="254" r="9" fill="{p["cream"]}"/>
      <!-- Final golden co-created line drawn now -->
      <line x1="456" y1="168" x2="588" y2="128" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round"/>
      {halo(456, 168, 30, p["accent"], 0.6, 0.2)}
      <circle cx="456" cy="168" r="10" fill="{p["accent"]}"/>
      <circle cx="588" cy="128" r="14" fill="{p["accent"]}"/>
      <!-- Minimalist angled pencil finishing the line -->
      <g transform="translate(592, 134) rotate(-38)">
        <polygon points="0,0 24,-10 24,10" fill="{p["cream"]}"/>
        <rect x="24" y="-10" width="112" height="20" fill="{p["accent"]}"/>
        <rect x="136" y="-10" width="18" height="20" rx="3" fill="{p["cream"]}" opacity="0.88"/>
      </g>
    ''')


def s11_reputation(p: dict) -> str:
    """Tangled draft transforming under golden crown halo into crisp aligned report."""
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- LEFT: Messy draft sheet -->
      <g transform="translate(116, 128)" opacity="0.65">
        <rect x="0" y="0" width="176" height="222" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="28" y1="44" x2="138" y2="54" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="34" y1="86" x2="152" y2="74" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="26" y1="126" x2="120" y2="138" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="38" y1="170" x2="146" y2="162" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Transform arrow -->
      <line x1="322" y1="238" x2="438" y2="238" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      <polygon points="452,238 426,222 426,254" fill="{p["accent"]}"/>
      <!-- RIGHT: Crisp polished report under golden crown -->
      <g transform="translate(476, 128)">
        {halo(94, 0, 74, p["accent"], 0.4, 0.14)}
        <!-- Minimalist crown above report -->
        <polygon points="48,-16 56,-52 78,-32 94,-58 110,-32 132,-52 140,-16" fill="{p["accent"]}"/>
        <rect x="0" y="0" width="188" height="228" rx="10" fill="{p["cream"]}"/>
        <rect x="28" y="34" width="96" height="12" rx="4" fill="{p["accent"]}"/>
        <rect x="28" y="68" width="132" height="8" rx="4" fill="{p["shadow"]}" opacity="0.55"/>
        <rect x="28" y="92" width="118" height="8" rx="4" fill="{p["shadow"]}" opacity="0.55"/>
        <rect x="28" y="116" width="132" height="8" rx="4" fill="{p["shadow"]}" opacity="0.55"/>
        <rect x="28" y="152" width="132" height="44" rx="6" fill="{p["accent"]}" opacity="0.22"/>
        {checkmark(140, 174, 18, p["accent"], p["cream"])}
      </g>
    ''')


SCENES = [
    s01_crowley, s02_praise, s03_coffee, s04_names, s05_botanist,
    s06_dinner_kick, s07_fishing, s08_smile, s09_common_ground,
    s10_co_create, s11_reputation,
]
