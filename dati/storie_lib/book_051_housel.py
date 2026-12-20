from .base import wrap_svg, floor_band, split_divider, halo, figure, star4


def s01_era_lenses(p: dict) -> str:
    """Two cafe figures viewing the same coin through opposite era lenses."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {figure(184, 156, p["cream"], 0.88)}
      {figure(616, 156, p["accent"], 0.88)}
      <!-- Two different angled lens circles framing one shared coin -->
      <circle cx="352" cy="186" r="82" fill="{p["cream"]}" fill-opacity="0.14" stroke="{p["cream"]}" stroke-width="3.5"/>
      <circle cx="448" cy="186" r="82" fill="{p["accent"]}" fill-opacity="0.16" stroke="{p["accent"]}" stroke-width="3.5"/>
      <!-- Shared coin in overlap -->
      <circle cx="400" cy="186" r="32" fill="{p["accent"]}"/>
      <circle cx="400" cy="186" r="20" fill="none" stroke="{p["bg_dark"]}" stroke-width="2.5"/>
      <!-- Cafe table below -->
      <rect x="312" y="294" width="176" height="12" rx="4" fill="{p["cream"]}" opacity="0.8"/>
      <line x1="400" y1="306" x2="400" y2="356" stroke="{p["cream"]}" stroke-width="5"/>
    ''')


def s02_luck_risk(p: dict) -> str:
    """Lakeside computer terminal branching into rising golden path vs lightning-struck mountain."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Vintage CRT terminal at origin -->
      <g transform="translate(332, 232)">
        <rect x="0" y="0" width="136" height="96" rx="10" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <rect x="16" y="16" width="104" height="62" rx="4" fill="{p["bg_mid"]}"/>
        <line x1="28" y1="40" x2="86" y2="40" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <rect x="36" y="96" width="64" height="18" fill="{p["cream"]}"/>
      </g>
      <!-- Left rising golden path (Bill Gates) -->
      <path d="M 332 252 Q 214 214 146 98" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      {star4(146, 94, 22, p["accent"])}
      <!-- Right mountain + lightning bolt (Kent Evans) -->
      <polygon points="520,366 646,162 746,366" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      <polyline points="668,78 634,138 666,138 628,198" fill="none" stroke="{p["cream"]}" stroke-width="6" stroke-linejoin="miter"/>
      <path d="M 468 252 Q 558 240 622 214" fill="none" stroke="{p["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
    ''')


def s03_enough(p: dict) -> str:
    """Towering golden palace tipping off cliff edge reaching for one extra coin."""
    return wrap_svg(f'''
      <!-- Cliff edge -->
      <polygon points="0,316 476,316 534,450 0,450" fill="{p["shadow"]}"/>
      <line x1="0" y1="316" x2="476" y2="316" stroke="{p["cream"]}" stroke-width="3"/>
      <!-- Stacked palace tipping over the brink -->
      <g transform="translate(326, 208) rotate(12)">
        <rect x="-56" y="44" width="144" height="62" fill="{p["cream"]}"/>
        <rect x="-38" y="-12" width="108" height="56" fill="{p["accent"]}"/>
        <rect x="-20" y="-64" width="72" height="52" fill="{p["cream"]}"/>
        <polygon points="-26,-64 16,-104 58,-64" fill="{p["accent"]}"/>
      </g>
      <!-- Tiny extra coin dangling beyond the cliff -->
      <path d="M 426 176 Q 536 144 612 204" fill="none" stroke="{p["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      {halo(618, 212, 42, p["accent"], 0.65, 0.2)}
      <circle cx="618" cy="212" r="18" fill="{p["accent"]}"/>
    ''')


def s04_compounding(p: dict) -> str:
    """Short sprint vs giant multi-decade rolling snowball growing across timeline."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <line x1="68" y1="356" x2="732" y2="356" stroke="{p["cream"]}" stroke-width="2.5"/>
      <!-- Short steep dashed sprint line -->
      <line x1="88" y1="318" x2="184" y2="178" stroke="{p["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <circle cx="184" cy="178" r="14" fill="{p["muted"]}"/>
      <!-- Growing compounding snowballs along long calendar horizon -->
      <circle cx="112" cy="340" r="16" fill="{p["cream"]}" opacity="0.5"/>
      <circle cx="222" cy="328" r="28" fill="{p["cream"]}" opacity="0.65"/>
      <circle cx="372" cy="306" r="50" fill="{p["cream"]}" opacity="0.82"/>
      {halo(592, 238, 128, p["accent"], 0.4, 0.14)}
      <circle cx="592" cy="238" r="118" fill="{p["accent"]}"/>
      <circle cx="592" cy="238" r="76" fill="none" stroke="{p["bg_dark"]}" stroke-width="3" opacity="0.24"/>
    ''')


def s05_wealth_unseen(p: dict) -> str:
    """Flashy sports car above draining coins vs quiet glowing underground vault."""
    return wrap_svg(f'''
      <!-- Ground dividing visible luxury vs invisible wealth -->
      <rect x="0" y="218" width="800" height="232" fill="{p["shadow"]}" opacity="0.65"/>
      <line x1="48" y1="218" x2="752" y2="218" stroke="{p["cream"]}" stroke-width="3"/>
      <!-- Above: sleek sports car draining coins -->
      <g transform="translate(116, 134)">
        <path d="M 10 66 L 76 42 L 176 34 L 242 58 L 284 66 L 284 82 L 10 82 Z" fill="{p["cream"]}"/>
        <circle cx="72" cy="82" r="20" fill="{p["bg_dark"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <circle cx="226" cy="82" r="20" fill="{p["bg_dark"]}" stroke="{p["cream"]}" stroke-width="4"/>
      </g>
      <!-- Below: quiet luminous hidden vault -->
      <g transform="translate(466, 250)">
        {halo(110, 82, 114, p["accent"], 0.45, 0.18)}
        <rect x="0" y="0" width="220" height="148" rx="14" fill="{p["bg_mid"]}" stroke="{p["accent"]}" stroke-width="5"/>
        <circle cx="110" cy="74" r="42" fill="none" stroke="{p["accent"]}" stroke-width="6"/>
        <line x1="110" y1="32" x2="110" y2="116" stroke="{p["cream"]}" stroke-width="4"/>
        <line x1="68" y1="74" x2="152" y2="74" stroke="{p["cream"]}" stroke-width="4"/>
        <circle cx="110" cy="74" r="14" fill="{p["accent"]}"/>
      </g>
    ''')


def s06_save_margin(p: dict) -> str:
    """Storm cloud over empty jar vs calm unlabeled savings cushion & hourglass."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Empty cracked jar under storm cloud -->
      <path d="M 142 126 A 28 28 0 0 1 178 86 A 36 36 0 0 1 242 96 A 24 24 0 0 1 262 126 Z" fill="{p["muted"]}" opacity="0.55"/>
      <rect x="148" y="218" width="108" height="148" rx="14" fill="none" stroke="{p["muted"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <!-- RIGHT: Calm full golden cushion jar + open road -->
      {halo(600, 260, 128, p["accent"], 0.45, 0.16)}
      <rect x="526" y="196" width="148" height="170" rx="18" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
      <rect x="538" y="246" width="124" height="108" rx="10" fill="{p["accent"]}"/>
      <circle cx="600" cy="118" r="34" fill="{p["cream"]}"/>
    ''')


def s07_rollercoaster(p: dict) -> str:
    """Amusement park ticket stub opening onto a dramatic roller-coaster dip & peak."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Roller-coaster track with thrilling dip -->
      <path d="M 224 294 Q 312 86 416 266 T 602 288 T 746 108" fill="none" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <line x1="322" y1="186" x2="322" y2="366" stroke="{p["muted"]}" stroke-width="3" opacity="0.4"/>
      <line x1="504" y1="224" x2="504" y2="366" stroke="{p["muted"]}" stroke-width="3" opacity="0.4"/>
      <line x1="652" y1="184" x2="652" y2="366" stroke="{p["muted"]}" stroke-width="3" opacity="0.4"/>
      <!-- Ticket stub at entry -->
      <g transform="translate(64, 212)">
        <rect x="0" y="0" width="138" height="82" rx="10" fill="{p["cream"]}"/>
        <circle cx="0" cy="41" r="12" fill="{p["bg_dark"]}"/>
        <circle cx="138" cy="41" r="12" fill="{p["bg_dark"]}"/>
        <line x1="42" y1="0" x2="42" y2="82" stroke="{p["bg_dark"]}" stroke-width="2" stroke-dasharray="5 5"/>
        <circle cx="90" cy="41" r="18" fill="{p["accent"]}"/>
      </g>
      <circle cx="746" cy="108" r="12" fill="{p["cream"]}"/>
    ''')


def s08_time_dividend(p: dict) -> str:
    """Chained clock vs wide open luminous clock/sun dial granting freedom."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Clock trapped inside tight grid box -->
      <rect x="116" y="114" width="168" height="168" fill="none" stroke="{p["muted"]}" stroke-width="4"/>
      <line x1="172" y1="114" x2="172" y2="282" stroke="{p["muted"]}" stroke-width="2" opacity="0.5"/>
      <line x1="228" y1="114" x2="228" y2="282" stroke="{p["muted"]}" stroke-width="2" opacity="0.5"/>
      <circle cx="200" cy="198" r="46" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4"/>
      <!-- RIGHT: Open sunlit free dial -->
      {halo(600, 198, 128, p["accent"], 0.45, 0.16)}
      <circle cx="600" cy="198" r="88" fill="none" stroke="{p["cream"]}" stroke-width="5"/>
      <line x1="600" y1="198" x2="600" y2="132" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="600" y1="198" x2="648" y2="224" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="600" cy="198" r="11" fill="{p["accent"]}"/>
    ''')


def s09_staying_wealthy(p: dict) -> str:
    """Crown soaring on 1929 peak vs unshielded cracked plummeting tower."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Dramatic peak then sheer collapse -->
      <polyline points="72,306 208,214 334,92 436,282 544,218 672,344"
                fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-linejoin="miter"/>
      <polyline points="334,92 436,282 544,218 672,344"
                fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linejoin="miter"/>
      <!-- Golden crown poised precariously at peak -->
      <polygon points="300,72 308,38 326,56 334,30 342,56 360,38 368,72" fill="{p["accent"]}"/>
      <circle cx="672" cy="344" r="12" fill="{p["accent"]}"/>
      <!-- Shield icon missing/dashed on descent -->
      <polygon points="562,120 606,138 598,196 562,218 526,196 518,138" fill="none" stroke="{p["cream"]}" stroke-width="2.5" stroke-dasharray="6 5" opacity="0.5"/>
    ''')


def s10_margin_safety(p: dict) -> str:
    """Solid 12-pillar cash reserve vault weathering stormy waves outside."""
    pillars = "".join(
        f'<rect x="{226 + i * 32}" y="264" width="18" height="84" rx="2" fill="{p["accent"] if i % 3 == 0 else p["cream"]}"/>'
        for i in range(11)
    )
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Storm arcs left & right -->
      <path d="M 64 134 Q 112 96 164 134" fill="none" stroke="{p["muted"]}" stroke-width="4" opacity="0.5"/>
      <path d="M 636 134 Q 688 96 736 134" fill="none" stroke="{p["muted"]}" stroke-width="4" opacity="0.5"/>
      <!-- Solid fortified roof & foundation -->
      <polygon points="200,248 400,104 600,248" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="192" r="24" fill="{p["accent"]}"/>
      <rect x="206" y="248" width="388" height="16" fill="{p["cream"]}"/>
      {pillars}
      <rect x="196" y="348" width="408" height="14" fill="{p["cream"]}"/>
    ''')


def s11_markowitz_50_50(p: dict) -> str:
    """Complex chalkboard equations left aside for serene golden 50/50 split circle."""
    return wrap_svg(f'''
      {floor_band(p, 370)}
      <!-- Left: faint complex grid/curves -->
      <g opacity="0.38">
        <rect x="92" y="108" width="246" height="202" rx="10" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
        <path d="M 118 264 Q 178 134 224 224 T 312 144" fill="none" stroke="{p["cream"]}" stroke-width="3"/>
        <line x1="118" y1="286" x2="294" y2="286" stroke="{p["muted"]}" stroke-width="3"/>
      </g>
      <!-- Simple arrow -->
      <line x1="366" y1="208" x2="434" y2="208" stroke="{p["accent"]}" stroke-width="5"/>
      <polygon points="446,208 424,194 424,222" fill="{p["accent"]}"/>
      <!-- Right: Serene clean 50/50 circle -->
      {halo(576, 208, 128, p["accent"], 0.4, 0.14)}
      <path d="M 576 106 A 102 102 0 0 0 576 310 Z" fill="{p["cream"]}"/>
      <path d="M 576 106 A 102 102 0 0 1 576 310 Z" fill="{p["accent"]}"/>
      <line x1="576" y1="90" x2="576" y2="326" stroke="{p["bg_dark"]}" stroke-width="6"/>
    ''')


SCENES = [
    s01_era_lenses, s02_luck_risk, s03_enough, s04_compounding, s05_wealth_unseen,
    s06_save_margin, s07_rollercoaster, s08_time_dividend, s09_staying_wealthy,
    s10_margin_safety, s11_markowitz_50_50,
]
