import math
from .base import wrap_svg, floor_band, split_divider, halo, figure, jar, checkmark, star4


def s01_turquoise(p: dict) -> str:
    """Arizona turquoise jewelry stand with doubled price tag and glowing empty sold-out pedestals."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Display pedestals -->
      <rect x="132" y="254" width="128" height="102" rx="6" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
      <rect x="336" y="210" width="128" height="146" rx="6" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="3"/>
      <rect x="540" y="254" width="128" height="102" rx="6" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
      <!-- Glowing necklace/gem on central pedestal -->
      {halo(400, 148, 72, p["accent"], 0.5, 0.16)}
      <path d="M 358 120 Q 400 202 442 120" fill="none" stroke="{p["cream"]}" stroke-width="4"/>
      <polygon points="400,152 422,174 400,196 378,174" fill="{p["accent"]}"/>
      <!-- Side gems -->
      <circle cx="196" cy="222" r="20" fill="{p["cream"]}" opacity="0.82"/>
      <circle cx="604" cy="222" r="20" fill="{p["cream"]}" opacity="0.82"/>
      <!-- Floating doubled price tag x2 -->
      <g transform="translate(524, 96) rotate(10)">
        <rect x="0" y="0" width="118" height="62" rx="8" fill="{p["accent"]}"/>
        <circle cx="20" cy="31" r="7" fill="{p["bg_dark"]}"/>
        <line x1="44" y1="22" x2="96" y2="22" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="44" y1="40" x2="82" y2="40" stroke="{p["bg_dark"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def s02_reciprocity(p: dict) -> str:
    """Airport Hare Krishna flower gift flowing into donation coin box."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Connecting arc from flower to donation box -->
      <path d="M 272 184 Q 400 84 528 184" fill="none" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <polygon points="538,192 518,186 530,172" fill="{p["accent"]}"/>
      <!-- Left: Gifted geometric flower -->
      <g transform="translate(216, 224)">
        {halo(0, -48, 68, p["cream"], 0.25, 0.1)}
        <line x1="0" y1="-22" x2="0" y2="112" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <ellipse cx="-26" cy="48" rx="26" ry="12" transform="rotate(-28 -26 48)" fill="{p["muted"]}"/>
        <ellipse cx="26" cy="48" rx="26" ry="12" transform="rotate(28 26 48)" fill="{p["muted"]}"/>
        {"".join(f'<ellipse cx="0" cy="-76" rx="16" ry="30" fill="{p["cream"] if k % 2 == 0 else p["accent"]}" transform="rotate({k * 60} 0 -42)"/>' for k in range(6))}
        <circle cx="0" cy="-42" r="18" fill="{p["accent"]}"/>
      </g>
      <!-- Right: Donation coin box receiving golden coin -->
      <g transform="translate(502, 228)">
        <circle cx="80" cy="-48" r="22" fill="{p["accent"]}"/>
        <circle cx="80" cy="-48" r="12" fill="none" stroke="{p["bg_dark"]}" stroke-width="2.5"/>
        <rect x="0" y="0" width="160" height="136" rx="14" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <rect x="44" y="18" width="72" height="10" rx="5" fill="{p["bg_dark"]}" stroke="{p["accent"]}" stroke-width="2"/>
        <circle cx="80" cy="84" r="24" fill="{p["accent"]}" opacity="0.28"/>
        <circle cx="80" cy="84" r="10" fill="{p["accent"]}"/>
      </g>
    ''')


def s03_commitment(p: dict) -> str:
    """Small window sticker on house escalating into giant front-yard billboard."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 392, True)}
      <!-- LEFT: Small house with tiny golden window sticker -->
      <g transform="translate(96, 152)">
        <polygon points="0,84 102,0 204,84" fill="{p["muted"]}"/>
        <rect x="20" y="84" width="164" height="130" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
        <rect x="82" y="142" width="40" height="72" fill="{p["bg_mid"]}"/>
        <rect x="38" y="106" width="42" height="42" fill="{p["bg_mid"]}" stroke="{p["cream"]}" stroke-width="2"/>
        <!-- Tiny golden sticker -->
        <rect x="48" y="116" width="22" height="22" rx="3" fill="{p["accent"]}"/>
      </g>
      <!-- Escalation arrow -->
      <line x1="334" y1="240" x2="438" y2="240" stroke="{p["accent"]}" stroke-width="5"/>
      <polygon points="452,240 426,224 426,256" fill="{p["accent"]}"/>
      <!-- RIGHT: Giant billboard towering over yard -->
      <g transform="translate(466, 78)">
        <rect x="46" y="182" width="18" height="106" fill="{p["cream"]}" opacity="0.8"/>
        <rect x="192" y="182" width="18" height="106" fill="{p["cream"]}" opacity="0.8"/>
        <rect x="0" y="0" width="256" height="184" rx="10" fill="{p["accent"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <line x1="34" y1="62" x2="222" y2="62" stroke="{p["cream"]}" stroke-width="12" stroke-linecap="round"/>
        <line x1="34" y1="100" x2="196" y2="100" stroke="{p["cream"]}" stroke-width="10" stroke-linecap="round" opacity="0.85"/>
        <line x1="34" y1="136" x2="162" y2="136" stroke="{p["bg_dark"]}" stroke-width="8" stroke-linecap="round" opacity="0.5"/>
      </g>
    ''')


def s04_tip_jar(p: dict) -> str:
    """Bar counter tip jar already seeded with glowing bills attracting falling coins."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {jar(320, 146, 160, 208, p["cream"], p["shadow"], glow=True)}
      <!-- Seeded golden bills inside jar -->
      <rect x="348" y="256" width="46" height="78" rx="4" fill="{p["accent"]}" transform="rotate(-14 371 295)"/>
      <rect x="394" y="248" width="46" height="82" rx="4" fill="{p["cream"]}" opacity="0.88" transform="rotate(10 417 289)"/>
      <rect x="372" y="270" width="44" height="66" rx="4" fill="{p["accent"]}" opacity="0.9"/>
      <!-- Falling coins drawn magnetically into jar -->
      <circle cx="316" cy="76" r="14" fill="{p["accent"]}"/>
      <circle cx="400" cy="64" r="18" fill="{p["cream"]}"/>
      <circle cx="484" cy="84" r="14" fill="{p["accent"]}"/>
      <circle cx="358" cy="112" r="12" fill="{p["cream"]}"/>
      <circle cx="446" cy="116" r="12" fill="{p["accent"]}"/>
      <path d="M 316 92 Q 338 118 364 136" fill="none" stroke="{p["accent"]}" stroke-width="2" stroke-dasharray="4 4"/>
      <path d="M 484 100 Q 460 120 436 136" fill="none" stroke="{p["accent"]}" stroke-width="2" stroke-dasharray="4 4"/>
    ''')


def s05_crosswalk(p: dict) -> str:
    """Red crosswalk light: suited figure leads a crowd while casual figure walks alone."""
    return wrap_svg(f'''
      {floor_band(p, 354)}
      <!-- Crosswalk stripes -->
      {"".join(f'<rect x="{x}" y="354" width="66" height="18" fill="{p["cream"]}" opacity="0.22"/>' for x in range(60, 740, 108))}
      <!-- Red traffic light pillar center -->
      <rect x="384" y="138" width="32" height="216" fill="{p["shadow"]}"/>
      <rect x="366" y="64" width="68" height="114" rx="14" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      {halo(400, 102, 34, p["accent"], 0.65, 0.25)}
      <circle cx="400" cy="102" r="20" fill="{p["accent"]}"/>
      <circle cx="400" cy="146" r="18" fill="{p["muted"]}" opacity="0.24"/>
      <!-- LEFT: Lone casual figure ignored -->
      {figure(176, 178, p["muted"], 0.85, 0.65)}
      <!-- RIGHT: Suited leader with tie leading 3 followers -->
      {figure(504, 166, p["cream"], 0.95)}
      <polygon points="504,198 496,214 504,244 512,214" fill="{p["accent"]}"/>
      {figure(592, 186, p["cream"], 0.78, 0.7)}
      {figure(664, 192, p["cream"], 0.72, 0.55)}
      {figure(724, 198, p["cream"], 0.66, 0.4)}
    ''')


def s06_cookies(p: dict) -> str:
    """Two cookie jars: left packed full, right scarce with only 2 glowing cookies."""
    full_cookies = [
        (216, 306), (254, 308), (290, 304),
        (222, 272), (258, 270), (288, 272),
        (218, 238), (254, 234), (290, 238),
        (228, 204), (266, 202), (248, 174),
    ]
    f_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="16" fill="{p["muted"]}" opacity="0.72"/>'
        f'<circle cx="{x - 4}" cy="{y - 4}" r="3" fill="{p["shadow"]}"/>'
        for x, y in full_cookies
    )
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Left: Full abundant jar -->
      {jar(182, 134, 146, 220, p["muted"], p["shadow"], glow=False)}
      {f_svg}
      <!-- Right: Scarce jar with 2 glowing desirable cookies -->
      {jar(472, 134, 146, 220, p["accent"], p["shadow"], glow=True)}
      {halo(545, 314, 68, p["accent"], 0.5, 0.16)}
      <circle cx="520" cy="316" r="22" fill="{p["accent"]}"/>
      <circle cx="514" cy="310" r="3.5" fill="{p["bg_dark"]}"/>
      <circle cx="528" cy="322" r="3" fill="{p["bg_dark"]}"/>
      <circle cx="568" cy="316" r="22" fill="{p["cream"]}"/>
      <circle cx="562" cy="310" r="3.5" fill="{p["shadow"]}"/>
      <circle cx="576" cy="322" r="3" fill="{p["shadow"]}"/>
    ''')


def s07_contrast(p: dict) -> str:
    """Large expensive suit jacket on hanger making adjacent tie & belt look tiny."""
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <line x1="92" y1="92" x2="708" y2="92" stroke="{p["cream"]}" stroke-width="5"/>
      <!-- Giant Suit Jacket on left -->
      <g transform="translate(154, 114)">
        <line x1="126" y1="-22" x2="126" y2="18" stroke="{p["accent"]}" stroke-width="4"/>
        <polygon points="16,44 96,12 126,56 156,12 236,44 252,226 196,226 192,124 186,232 66,232 60,124 56,226 0,226"
                 fill="{p["cream"]}"/>
        <polygon points="96,12 126,56 104,132 76,68" fill="{p["shadow"]}" opacity="0.24"/>
        <polygon points="156,12 126,56 148,132 176,68" fill="{p["shadow"]}" opacity="0.24"/>
      </g>
      <!-- Tiny Tie beside it -->
      <g transform="translate(506, 134)">
        <line x1="22" y1="-42" x2="22" y2="0" stroke="{p["accent"]}" stroke-width="4"/>
        <polygon points="12,0 32,0 26,18 38,106 22,126 6,106 18,18" fill="{p["accent"]}"/>
        <circle cx="22" cy="184" r="24" fill="none" stroke="{p["accent"]}" stroke-width="2" stroke-dasharray="4 4"/>
      </g>
      <!-- Tiny Belt -->
      <g transform="translate(612, 146)">
        <line x1="20" y1="-54" x2="20" y2="0" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="8" y="0" width="24" height="106" rx="4" fill="{p["muted"]}"/>
        <rect x="4" y="96" width="32" height="22" rx="4" fill="none" stroke="{p["cream"]}" stroke-width="4"/>
      </g>
    ''')


def s08_photocopier(p: dict) -> str:
    """Photocopier line parting before a glowing 'because' speech wave."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Photocopier machine on left -->
      <g transform="translate(86, 152)">
        <rect x="0" y="64" width="152" height="140" rx="10" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
        <rect x="14" y="28" width="124" height="36" rx="6" fill="{p["cream"]}"/>
        <rect x="20" y="102" width="112" height="12" rx="3" fill="{p["accent"]}"/>
        <rect x="24" y="146" width="104" height="36" rx="4" fill="{p["bg_mid"]}"/>
        <rect x="-24" y="66" width="24" height="10" fill="{p["cream"]}" opacity="0.8"/>
      </g>
      <!-- Queue stepping back -->
      {figure(476, 182, p["muted"], 0.78, 0.5)}
      {figure(556, 182, p["muted"], 0.78, 0.5)}
      {figure(636, 182, p["muted"], 0.78, 0.5)}
      <!-- Speaker stepping straight to front with golden reason wave -->
      {halo(338, 134, 52, p["accent"], 0.55, 0.18)}
      {figure(338, 168, p["cream"], 0.92)}
      <path d="M 304 128 Q 272 114 252 138" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="338" cy="116" r="14" fill="{p["accent"]}"/>
    ''')


def s09_door_in_face(p: dict) -> str:
    """Huge slammed door vs small sunny zoo gate opening effortlessly."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Massive slammed door with X -->
      <g transform="translate(106, 76)">
        <rect x="0" y="0" width="192" height="290" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4"/>
        <rect x="26" y="28" width="140" height="106" fill="none" stroke="{p["muted"]}" stroke-width="2" opacity="0.4"/>
        <rect x="26" y="158" width="140" height="106" fill="none" stroke="{p["muted"]}" stroke-width="2" opacity="0.4"/>
        <circle cx="158" cy="148" r="9" fill="{p["muted"]}"/>
        <line x1="68" y1="116" x2="124" y2="172" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="124" y1="116" x2="68" y2="172" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Small arched sunny zoo gate open -->
      <g transform="translate(494, 168)">
        {halo(106, 86, 128, p["accent"], 0.4, 0.16)}
        <path d="M 18 198 L 18 96 A 88 88 0 0 1 194 96 L 194 198" fill="{p["bg_mid"]}" stroke="{p["cream"]}" stroke-width="6"/>
        <circle cx="106" cy="96" r="34" fill="{p["accent"]}"/>
        {checkmark(106, 152, 22, p["cream"], p["bg_dark"])}
      </g>
    ''')


def s10_lowball(p: dict) -> str:
    """Shiny car holding firm on pedestal even as discount support block slides away."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Car silhouette -->
      <g transform="translate(216, 140)">
        <path d="M 48 86 L 94 26 L 264 26 L 314 86 L 368 96 L 368 142 L 10 142 L 10 96 Z" fill="{p["cream"]}"/>
        <path d="M 102 38 L 176 38 L 176 82 L 68 82 Z" fill="{p["shadow"]}"/>
        <path d="M 192 38 L 256 38 L 296 82 L 192 82 Z" fill="{p["shadow"]}"/>
        <circle cx="94" cy="142" r="32" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="6"/>
        <circle cx="284" cy="142" r="32" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="6"/>
      </g>
      <!-- Remaining contract foundation -->
      <rect x="220" y="314" width="234" height="52" rx="6" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <!-- Discount block being pulled away cleanly to right -->
      <rect x="524" y="314" width="126" height="52" rx="6" fill="{p["accent"]}" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="6 5"/>
      <line x1="476" y1="340" x2="516" y2="340" stroke="{p["accent"]}" stroke-width="4"/>
      <polygon points="676,340 656,326 656,354" fill="{p["accent"]}"/>
    ''')


def s11_bystander(p: dict) -> str:
    """Passive crowd ring pierced by one direct golden spotlight beam & cross."""
    dots = []
    for k in range(10):
        ang = math.radians(k * 36)
        x = 400 + 148 * math.cos(ang)
        y = 228 + 112 * math.sin(ang)
        is_hi = (k == 1)
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{"24" if is_hi else "18"}" fill="{p["accent"] if is_hi else p["muted"]}" opacity="{"1" if is_hi else "0.45"}"/>')
    return wrap_svg(f'''
      <ellipse cx="400" cy="228" rx="148" ry="112" fill="none" stroke="{p["muted"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.35"/>
      {"".join(dots)}
      <!-- Direct pointing golden beam from center to chosen person -->
      <line x1="400" y1="228" x2="516" y2="290" stroke="{p["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <!-- Center medical cross badge -->
      {halo(400, 228, 54, p["cream"], 0.4, 0.14)}
      <circle cx="400" cy="228" r="32" fill="{p["cream"]}"/>
      <rect x="394" y="210" width="12" height="36" rx="2" fill="{p["bg_mid"]}"/>
      <rect x="382" y="222" width="36" height="12" rx="2" fill="{p["bg_mid"]}"/>
    ''')


def s12_weather(p: dict) -> str:
    """TV weather screen showing raincloud struck by misplaced blame arrows."""
    return wrap_svg(f'''
      {floor_band(p, 370)}
      <!-- Retro TV frame -->
      <rect x="234" y="96" width="332" height="224" rx="20" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="5"/>
      <rect x="256" y="118" width="288" height="180" rx="10" fill="{p["bg_mid"]}"/>
      <!-- Raincloud inside TV -->
      <path d="M 332 214 A 34 34 0 0 1 372 162 A 44 44 0 0 1 446 174 A 28 28 0 0 1 466 214 Z" fill="{p["cream"]}"/>
      <line x1="358" y1="230" x2="348" y2="262" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="398" y1="230" x2="388" y2="262" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="438" y1="230" x2="428" y2="262" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- TV stand -->
      <rect x="364" y="320" width="72" height="28" fill="{p["cream"]}"/>
      <rect x="316" y="346" width="168" height="14" rx="5" fill="{p["cream"]}"/>
      <!-- Blame arrows pointing at screen from left & right -->
      <line x1="94" y1="164" x2="210" y2="188" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="224,192 198,174 194,198" fill="{p["accent"]}"/>
      <line x1="706" y1="164" x2="590" y2="188" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="576,192 602,174 606,198" fill="{p["accent"]}"/>
    ''')


SCENES = [
    s01_turquoise, s02_reciprocity, s03_commitment, s04_tip_jar,
    s05_crosswalk, s06_cookies, s07_contrast, s08_photocopier,
    s09_door_in_face, s10_lowball, s11_bystander, s12_weather,
]
