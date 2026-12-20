import math
from .base import derive_palette, wrap_svg, floor_band, split_divider, halo, figure, gear, jar, checkmark, star4


# ==============================================================================
# BOOK 49 — Il paradosso della scelta (Barry Schwartz) — 9 scenes
# ==============================================================================

def _s049_01(pal: dict) -> str:
    """24 overwhelming jam jars on the left vs 6 clear chosen jars on the right."""
    left_jars = []
    for r in range(4):
        for c in range(6):
            x = 64 + c * 46
            y = 112 + r * 62
            op = 0.42 if (r + c) % 2 == 0 else 0.56
            left_jars.append(
                f'<g opacity="{op}">'
                f'<rect x="{x + 7}" y="{y}" width="20" height="7" rx="2" fill="{pal["muted"]}"/>'
                f'<rect x="{x}" y="{y + 7}" width="34" height="40" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>'
                f'<rect x="{x + 7}" y="{y + 20}" width="20" height="12" rx="3" fill="{pal["soft"]}" opacity="0.45"/>'
                f'</g>'
            )
    right_jars = []
    positions = [(476, 152), (566, 152), (656, 152), (476, 258), (566, 258), (656, 258)]
    for i, (x, y) in enumerate(positions):
        is_sel = i == 1
        stroke = pal["accent"] if is_sel else pal["cream"]
        fill = pal["accent_soft"] if is_sel else pal["shadow"]
        g = halo(x + 28, y + 36, 56, pal["accent"], 0.45, 0.16) if is_sel else ""
        chk = checkmark(x + 54, y + 6, 13, pal["accent"], pal["cream"]) if is_sel else ""
        right_jars.append(
            f'{g}{jar(x, y + 10, 56, 62, stroke, fill, glow=is_sel)}'
            f'<rect x="{x + 12}" y="{y + 30}" width="32" height="18" rx="4" fill="{pal["cream"]}" opacity="{"0.9" if is_sel else "0.28"}"/>'
            f'{chk}'
        )
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <line x1="56" y1="162" x2="348" y2="162" stroke="{pal["muted"]}" stroke-width="2" opacity="0.3"/>
      <line x1="56" y1="224" x2="348" y2="224" stroke="{pal["muted"]}" stroke-width="2" opacity="0.3"/>
      <line x1="56" y1="286" x2="348" y2="286" stroke="{pal["muted"]}" stroke-width="2" opacity="0.3"/>
      <line x1="56" y1="348" x2="348" y2="348" stroke="{pal["muted"]}" stroke-width="2" opacity="0.3"/>
      {"".join(left_jars)}
      <circle cx="202" cy="78" r="20" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 5" opacity="0.5"/>
      <line x1="454" y1="228" x2="734" y2="228" stroke="{pal["cream"]}" stroke-width="3" opacity="0.35"/>
      <line x1="454" y1="334" x2="734" y2="334" stroke="{pal["cream"]}" stroke-width="3" opacity="0.35"/>
      {"".join(right_jars)}
    ''')


def _s049_02(pal: dict) -> str:
    """Satisficer picking one coat and relaxing with coffee vs maximizer overwhelmed by many."""
    def coat(cx, y, col, stroke_col, scale=1.0, op=1.0):
        return (
            f'<g transform="translate({cx},{y}) scale({scale})" opacity="{op}">'
            f'<path d="M 0 -18 Q 8 -26 0 -30" fill="none" stroke="{stroke_col}" stroke-width="2.5" stroke-linecap="round"/>'
            f'<polygon points="-24,0 -8,-14 0,-6 8,-14 24,0 32,60 18,64 14,24 14,88 -14,88 -14,24 -18,64 -32,60" '
            f'fill="{col}" stroke="{stroke_col}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'</g>'
        )

    many = []
    coords = [(468, 128), (534, 128), (600, 128), (666, 128), (732, 128),
              (496, 232), (568, 232), (640, 232), (710, 232)]
    for i, (cx, cy) in enumerate(coords):
        many.append(coat(cx, cy, pal["shadow"], pal["muted"], 0.62, 0.55 if i % 2 else 0.72))

    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Satisficer — 3 coats, chosen one, serene coffee cup -->
      <line x1="74" y1="112" x2="294" y2="112" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      {coat(108, 134, pal["shadow"], pal["muted"], 0.78, 0.65)}
      {halo(184, 168, 66, pal["accent"], 0.42, 0.16)}
      {coat(184, 134, pal["shadow"], pal["accent"], 0.88, 1.0)}
      {checkmark(212, 128, 14, pal["accent"], pal["cream"])}
      {coat(260, 134, pal["shadow"], pal["muted"], 0.78, 0.65)}
      <!-- Steaming coffee cup of peace -->
      <g transform="translate(184, 294)">
        <path d="M -28 0 L 28 0 L 22 44 Q 20 52 10 52 L -10 52 Q -20 52 -22 44 Z" fill="{pal["cream"]}"/>
        <path d="M 26 8 Q 44 8 44 20 Q 44 32 24 32" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <ellipse cx="0" cy="54" rx="38" ry="6" fill="{pal["accent"]}" opacity="0.88"/>
        <path d="M -10 -12 Q -14 -24 -8 -34" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" opacity="0.8"/>
        <path d="M 8 -14 Q 14 -26 6 -36" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" opacity="0.8"/>
      </g>
      <!-- RIGHT: Maximizer — 9 coats, swirling doubt, magnifying glass & crescent moon -->
      <line x1="436" y1="106" x2="764" y2="106" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.4"/>
      <line x1="464" y1="212" x2="742" y2="212" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.4"/>
      {"".join(many)}
      <!-- Restless crescent moon above -->
      <path d="M 604 54 A 22 22 0 1 0 628 84 A 17 17 0 1 1 604 54 Z" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Magnifying glass scanning endlessly -->
      <g transform="translate(598, 326)">
        <circle cx="0" cy="0" r="24" fill="{pal["bg_dark"]}" fill-opacity="0.7" stroke="{pal["accent"]}" stroke-width="5"/>
        <line x1="18" y1="18" x2="40" y2="40" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <path d="M -42 -12 A 48 48 0 0 1 42 -12" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 5" opacity="0.5"/>
      </g>
    ''')


def _s049_03(pal: dict) -> str:
    """Peaceful mountain forest in sun interrupted by floating phone showing beach."""
    return wrap_svg(f'''
      <!-- Warm sunlit mountain sky -->
      {halo(248, 126, 94, pal["accent"], 0.32, 0.14)}
      <circle cx="248" cy="126" r="42" fill="{pal["accent"]}" opacity="0.92"/>
      <!-- Layered mountains -->
      <polygon points="40,368 186,162 340,368" fill="{pal["soft"]}" opacity="0.48"/>
      <polygon points="154,368 318,138 492,368" fill="{pal["muted"]}" opacity="0.58"/>
      <polygon points="274,368 318,138 358,204 334,204 322,226 300,204" fill="{pal["cream"]}" opacity="0.35"/>
      <polygon points="40,368 118,248 214,368" fill="{pal["shadow"]}"/>
      <!-- Pine trees -->
      <polygon points="94,368 122,272 150,368" fill="{pal["shadow"]}"/>
      <polygon points="152,368 176,288 200,368" fill="{pal["shadow"]}"/>
      <polygon points="222,368 250,256 278,368" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.9"/>
      <polygon points="330,368 362,276 394,368" fill="{pal["shadow"]}"/>
      {floor_band(pal, 368)}
      <!-- Winding serene trail -->
      <path d="M 192 448 Q 222 406 274 396 Q 312 388 308 368" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.42"/>
      <!-- Regret dashed rays stealing attention to floating phone -->
      <line x1="316" y1="186" x2="508" y2="176" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.72"/>
      <line x1="316" y1="238" x2="508" y2="254" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.52"/>
      <!-- Floating glowing phone displaying beach & umbrella -->
      <g transform="translate(514, 88) rotate(5)">
        <rect x="-12" y="-12" width="184" height="292" rx="28" fill="{pal["accent"]}" opacity="0.14"/>
        <rect x="0" y="0" width="160" height="268" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="54" y="10" width="52" height="6" rx="3" fill="{pal["muted"]}"/>
        <!-- Screen interior: bright sea waves & beach umbrella -->
        <rect x="14" y="28" width="132" height="214" rx="10" fill="{pal["bg_mid"]}"/>
        <circle cx="108" cy="76" r="22" fill="{pal["accent"]}"/>
        <path d="M 14 156 Q 48 144 80 156 T 146 156 L 146 196 L 14 196 Z" fill="{pal["soft"]}" opacity="0.7"/>
        <path d="M 14 192 Q 80 178 146 192 L 146 242 L 14 242 Z" fill="{pal["cream"]}" opacity="0.82"/>
        <!-- Umbrella -->
        <line x1="62" y1="142" x2="52" y2="208" stroke="{pal["shadow"]}" stroke-width="4"/>
        <path d="M 32 146 Q 62 114 92 146 Z" fill="{pal["accent"]}"/>
        <circle cx="80" cy="255" r="5" fill="{pal["muted"]}"/>
      </g>
    ''')


def _s049_04(pal: dict) -> str:
    """One classic folded pair of jeans vs towering wall of options raising expectation bar."""
    def folded_jeans(x, y, w, h, col, stroke_col):
        return (
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{col}" stroke="{stroke_col}" stroke-width="2.2"/>'
            f'<line x1="{x + 10}" y1="{y + h / 2}" x2="{x + w - 10}" y2="{y + h / 2}" stroke="{stroke_col}" stroke-width="1.5" stroke-dasharray="4 4" opacity="0.6"/>'
        )

    stacks = []
    for col_i in range(4):
        bx = 446 + col_i * 78
        cnt = [4, 5, 6, 5][col_i]
        for row_i in range(cnt):
            by = 340 - row_i * 26
            stacks.append(folded_jeans(bx, by, 64, 22, pal["shadow"], pal["muted"] if row_i < cnt - 1 else pal["cream"]))

    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 380, True)}
      <!-- LEFT: Single classic pair of jeans & low comfortable bar -->
      <line x1="90" y1="216" x2="310" y2="216" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.6"/>
      {halo(200, 294, 86, pal["accent"], 0.38, 0.14)}
      {folded_jeans(116, 314, 168, 44, pal["shadow"], pal["cream"])}
      {folded_jeans(126, 272, 148, 40, pal["accent_soft"], pal["accent"])}
      {checkmark(200, 216, 20, pal["accent"], pal["cream"])}
      <!-- RIGHT: Towers of choices pushing expectation bar far above reach -->
      {"".join(stacks)}
      <!-- Rising expectation curve pushing bar out of reach -->
      <path d="M 436 226 Q 588 182 728 74" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="738,66 710,70 726,90" fill="{pal["accent"]}"/>
      <!-- Unreachable dashed high bar -->
      <line x1="432" y1="98" x2="746" y2="98" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.58"/>
      {star4(706, 134, 14, pal["accent"])}
      {star4(584, 152, 10, pal["cream"])}
    ''')


def _s049_05(pal: dict) -> str:
    """Open return tag & swinging door arrow vs closed final seal with serene glow."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Sweater with dangling open return tag + looping return arrow -->
      <g transform="translate(200, 206)">
        <path d="M -58 -68 L -24 -84 Q 0 -64 24 -84 L 58 -68 L 94 -16 L 64 2 L 48 -28 L 48 92 L -48 92 L -48 -28 L -64 2 L -94 -16 Z"
              fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <!-- Dangling return tag -->
        <path d="M 48 -46 Q 92 -42 98 -10" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.72"/>
        <polygon points="88,-10 120,-10 128,44 80,44" fill="{pal["cream"]}"/>
        <circle cx="104" cy="0" r="4" fill="{pal["shadow"]}"/>
        <!-- Open return loop arrow around garment -->
        <path d="M -112 -20 A 118 118 0 1 1 88 94" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="8 8" opacity="0.75"/>
        <polygon points="-124,-10 -106,-28 -96,-6" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Closed serene garment inside solid golden arched seal -->
      <g transform="translate(600, 206)">
        {halo(0, 0, 134, pal["accent"], 0.45, 0.16)}
        <circle cx="0" cy="0" r="108" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
        <path d="M -58 -68 L -24 -84 Q 0 -64 24 -84 L 58 -68 L 94 -16 L 64 2 L 48 -28 L 48 92 L -48 92 L -48 -28 L -64 2 L -94 -16 Z"
              fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
        {checkmark(0, 14, 30, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s049_06(pal: dict) -> str:
    """Tiny morning micro-decisions draining battery vs saved energy aimed at big decision."""
    def battery(x, y, fill_frac, col):
        segs = []
        for i in range(5):
            sy = y + 18 + (4 - i) * 34
            is_on = (i + 1) / 5.0 <= fill_frac + 0.01
            segs.append(f'<rect x="{x + 12}" y="{sy}" width="56" height="24" rx="4" fill="{col if is_on else pal["shadow"]}" opacity="{"0.95" if is_on else "0.45"}"/>')
        return (
            f'<rect x="{x + 24}" y="{y - 12}" width="32" height="12" rx="3" fill="{pal["cream"]}"/>'
            f'<rect x="{x}" y="{y}" width="80" height="194" rx="10" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
            + "".join(segs)
        )

    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Drained battery surrounded by cluttering tiny routine bubbles -->
      {battery(160, 142, 0.2, pal["muted"])}
      <!-- Floating micro-choice bubbles -->
      <circle cx="96" cy="118" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="86" y="110" width="20" height="16" rx="2" fill="{pal["muted"]}"/>
      <circle cx="298" cy="108" r="26" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="298" cy="108" r="10" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6"/>
      <line x1="298" y1="108" x2="298" y2="100" stroke="{pal["cream"]}" stroke-width="2" opacity="0.6"/>
      <circle cx="88" cy="244" r="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="78" y1="244" x2="98" y2="244" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="308" cy="236" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="300,224 318,224 314,248 304,248" fill="{pal["muted"]}"/>
      <circle cx="292" cy="316" r="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- RIGHT: Full radiant battery powering one big golden decision dial -->
      {battery(460, 142, 1.0, pal["accent"])}
      <line x1="556" y1="238" x2="610" y2="238" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="622,238 602,226 602,250" fill="{pal["accent"]}"/>
      {halo(682, 238, 72, pal["accent"], 0.45, 0.16)}
      {gear(682, 238, 52, 38, 8, pal["cream"], pal["shadow"], pal["accent"])}
      <!-- Tidy locked small bars below left of battery (automated routines) -->
      <rect x="460" y="346" width="80" height="8" rx="4" fill="{pal["soft"]}" opacity="0.65"/>
      <rect x="460" y="358" width="58" height="6" rx="3" fill="{pal["muted"]}" opacity="0.45"/>
    ''')


def _s049_07(pal: dict) -> str:
    """Two simple doors vs seven fanning doors focusing a heavy downward blame spotlight."""
    doors_r = []
    for i in range(7):
        ang = -72 + i * 24
        rad = math.radians(ang)
        tx = 590 + 148 * math.sin(rad)
        ty = 310 - 148 * math.cos(rad)
        col = pal["cream"] if i == 3 else pal["muted"]
        op = 0.9 if i == 3 else 0.55
        doors_r.append(
            f'<g opacity="{op}">'
            f'<line x1="590" y1="286" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{col}" stroke-width="2" stroke-dasharray="4 5"/>'
            f'<rect x="{tx - 16:.1f}" y="{ty - 24:.1f}" width="32" height="46" rx="14" fill="{pal["shadow"]}" stroke="{col}" stroke-width="2.5"/>'
            f'</g>'
        )

    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 346, True)}
      <!-- LEFT: Only 2 doors under passing cloud -->
      <rect x="86" y="218" width="76" height="154" rx="38" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <circle cx="144" cy="306" r="5" fill="{pal["muted"]}"/>
      <rect x="206" y="218" width="76" height="154" rx="38" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="264" cy="306" r="5" fill="{pal["cream"]}"/>
      <!-- Small neutral cloud above -->
      <path d="M 134 152 Q 134 128 162 128 Q 174 108 198 118 Q 222 108 232 130 Q 254 132 250 152 Z" fill="{pal["soft"]}" opacity="0.55"/>
      <!-- RIGHT: Fan of 7 choices + downward blame arrow & spotlight onto figure -->
      {"".join(doors_r)}
      <!-- Heavy blame beam pointing straight at central figure -->
      <polygon points="560,72 620,72 642,372 538,372" fill="{pal["accent"]}" opacity="0.16"/>
      <line x1="590" y1="68" x2="590" y2="178" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="590,198 570,166 610,166" fill="{pal["accent"]}"/>
      {figure(590, 224, pal["cream"], 0.88)}
      <circle cx="590" cy="224" r="34" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5" opacity="0.65"/>
    ''')


def _s049_08(pal: dict) -> str:
    """Warm grounded home window vs towering glossy comparison feed casting shadow."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Shadow cast left across the quiet house from towering feed -->
      <polygon points="484,372 484,78 242,372" fill="{pal["shadow"]}" opacity="0.45"/>
      <!-- LEFT: Cozy grounded home with warm golden window -->
      <g transform="translate(116, 174)">
        {halo(96, 108, 102, pal["accent"], 0.35, 0.14)}
        <polygon points="-14,72 96,-12 206,72" fill="{pal["cream"]}" opacity="0.92"/>
        <rect x="8" y="72" width="176" height="126" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="70" y="122" width="52" height="76" rx="4" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="26" y="106" width="28" height="32" rx="4" fill="{pal["accent"]}"/>
        <rect x="138" y="106" width="28" height="32" rx="4" fill="{pal["accent"]}"/>
        <!-- Tiny warm heart chimney puff -->
        <circle cx="152" cy="18" r="10" fill="{pal["accent"]}" opacity="0.6"/>
        <circle cx="164" cy="-2" r="7" fill="{pal["accent"]}" opacity="0.4"/>
      </g>
      <!-- RIGHT: Towering glossy endless scroll feed cards -->
      <g transform="translate(494, 54)">
        <rect x="0" y="0" width="206" height="332" rx="26" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Glossy card 1: Villa & pool -->
        <rect x="18" y="24" width="170" height="84" rx="12" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="2"/>
        <polygon points="38,76 74,48 110,76" fill="{pal["cream"]}" opacity="0.8"/>
        <rect x="46" y="76" width="56" height="22" fill="{pal["soft"]}"/>
        <circle cx="148" cy="54" r="12" fill="{pal["accent"]}"/>
        <!-- Glossy card 2: Tropical palm island -->
        <rect x="18" y="124" width="170" height="84" rx="12" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <path d="M 38 192 Q 104 166 168 192 Z" fill="{pal["accent_soft"]}"/>
        <path d="M 102 182 Q 112 152 104 140" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="90" cy="144" rx="18" ry="6" transform="rotate(-24 90 144)" fill="{pal["accent"]}"/>
        <ellipse cx="118" cy="144" rx="18" ry="6" transform="rotate(24 118 144)" fill="{pal["accent"]}"/>
        <!-- Glossy card 3: Rising trophy tower -->
        <rect x="18" y="224" width="170" height="84" rx="12" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="44" y="268" width="22" height="28" rx="3" fill="{pal["muted"]}"/>
        <rect x="78" y="254" width="22" height="42" rx="3" fill="{pal["soft"]}"/>
        <rect x="112" y="238" width="22" height="58" rx="3" fill="{pal["accent"]}"/>
        {star4(156, 260, 12, pal["accent"])}
      </g>
    ''')


def _s049_09(pal: dict) -> str:
    """Calm desk illuminated by warm lamp with locked side doors and dark silenced phone."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Flanking calmly closed doors (voluntary boundaries) -->
      <rect x="74" y="138" width="94" height="234" rx="47" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" opacity="0.62"/>
      <rect x="110" y="246" width="22" height="18" rx="4" fill="{pal["muted"]}" opacity="0.7"/>
      <path d="M 114 246 L 114 238 A 7 7 0 0 1 128 238 L 128 246" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.7"/>
      <rect x="632" y="138" width="94" height="234" rx="47" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" opacity="0.62"/>
      <rect x="668" y="246" width="22" height="18" rx="4" fill="{pal["muted"]}" opacity="0.7"/>
      <path d="M 672 246 L 672 238 A 7 7 0 0 1 686 238 L 686 246" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.7"/>
      <!-- Warm desk cone light -->
      <polygon points="400,98 202,306 598,306" fill="{pal["accent"]}" opacity="0.16"/>
      {halo(400, 212, 134, pal["accent"], 0.3, 0.1)}
      <!-- Desk surface -->
      <rect x="208" y="302" width="384" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="234" y="318" width="16" height="54" fill="{pal["shadow"]}"/>
      <rect x="550" y="318" width="16" height="54" fill="{pal["shadow"]}"/>
      <!-- Minimalist pendant lamp -->
      <line x1="400" y1="34" x2="400" y2="92" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 358 108 Q 400 72 442 108 Z" fill="{pal["accent"]}"/>
      <circle cx="400" cy="112" r="10" fill="{pal["cream"]}"/>
      <!-- Open focused notebook & fountain pen -->
      <path d="M 316 266 Q 358 258 400 268 Q 442 258 484 266 L 484 302 Q 442 294 400 302 Q 358 294 316 302 Z" fill="{pal["cream"]}"/>
      <line x1="400" y1="268" x2="400" y2="302" stroke="{pal["muted"]}" stroke-width="2"/>
      <line x1="332" y1="280" x2="386" y2="280" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.5"/>
      <line x1="414" y1="280" x2="468" y2="280" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <!-- Minimalist clock on left of desk -->
      <circle cx="268" cy="272" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="268" y1="272" x2="268" y2="256" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="268" y1="272" x2="280" y2="278" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round"/>
      <!-- Turned-off dark phone face down on right -->
      <rect x="514" y="290" width="46" height="12" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
    ''')


# ==============================================================================
# BOOK 86 — Superforecasting (Philip E. Tetlock & Dan Gardner) — 10 scenes
# ==============================================================================

def _s086_01(pal: dict) -> str:
    """Locked dossier off-target vs three diverse ordinary figures aligned on bullseye."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 368, True)}
      <!-- LEFT: Heavy locked confidential dossier slightly missing target -->
      <g transform="translate(184, 210)">
        <circle cx="0" cy="0" r="88" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.5"/>
        <rect x="-70" y="-48" width="140" height="106" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <path d="M -70 -26 L -18 -26 L -6 -48 L -70 -48 Z" fill="{pal["muted"]}" opacity="0.4"/>
        <!-- Padlock -->
        <rect x="-18" y="-2" width="36" height="30" rx="5" fill="{pal["muted"]}"/>
        <path d="M -10 -2 L -10 -12 A 10 10 0 0 1 10 -12 L 10 -2" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Off-target pin far corner -->
        <circle cx="72" cy="-64" r="10" fill="{pal["cream"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Crisp concentric bullseye with ordinary curious figures hitting center -->
      <g transform="translate(584, 178)">
        {halo(0, 0, 134, pal["accent"], 0.35, 0.12)}
        <circle cx="0" cy="0" r="106" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.42"/>
        <circle cx="0" cy="0" r="72" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
        <circle cx="0" cy="0" r="38" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="14" fill="{pal["cream"]}"/>
        <!-- Three dart dots tightly clustered at center -->
        <circle cx="-12" cy="8" r="5" fill="{pal["shadow"]}"/>
        <circle cx="14" cy="-6" r="5" fill="{pal["shadow"]}"/>
        <circle cx="3" cy="-14" r="5" fill="{pal["shadow"]}"/>
      </g>
      <!-- Three diverse silhouettes standing together below -->
      {figure(498, 258, pal["cream"], 0.62)}
      {figure(584, 248, pal["accent"], 0.68)}
      {figure(670, 258, pal["soft"], 0.62)}
    ''')


def _s086_02(pal: dict) -> str:
    """Geometric hedgehog guarding one huge rigid sphere vs fox observing constellation."""
    # Spikes for hedgehog
    spikes = []
    for i in range(11):
        ang = math.radians(190 + i * 16)
        x1 = 192 + 54 * math.cos(ang)
        y1 = 278 + 54 * math.sin(ang)
        x2 = 192 + 88 * math.cos(ang)
        y2 = 278 + 88 * math.sin(ang)
        spikes.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>')

    nodes = [(492, 134), (568, 92), (656, 126), (722, 174), (602, 178), (528, 198)]
    edges = [(0, 1), (1, 2), (2, 3), (0, 5), (1, 4), (4, 2), (5, 4), (4, 3)]
    net_lines = "".join(
        f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.65"/>'
        for a, b in edges
    )
    net_dots = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{11 if i in (1, 4) else 8}" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
        for i, (cx, cy) in enumerate(nodes)
    )

    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Hedgehog guarding one giant rigid monolith sphere -->
      <circle cx="192" cy="144" r="68" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <circle cx="192" cy="144" r="32" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      {"".join(spikes)}
      <path d="M 134 294 A 58 58 0 0 1 250 294 L 278 308 L 246 318 L 134 318 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="242" cy="296" r="4" fill="{pal["cream"]}"/>
      <!-- RIGHT: Alert geometric fox looking across glowing multi-clue constellation -->
      {halo(598, 142, 118, pal["accent"], 0.3, 0.1)}
      {net_lines}
      {net_dots}
      <!-- Geometric sleek fox silhouette -->
      <g transform="translate(596, 304)">
        <polygon points="-44,68 -26,-8 44,4 32,68" fill="{pal["cream"]}"/>
        <polygon points="-32,-4 -44,-52 -8,-22" fill="{pal["accent"]}"/>
        <polygon points="4,-12 24,-58 34,-8" fill="{pal["accent"]}"/>
        <polygon points="-28,-8 12,-24 44,4 0,24" fill="{pal["cream"]}"/>
        <circle cx="44" cy="4" r="5" fill="{pal["shadow"]}"/>
        <circle cx="12" cy="-2" r="4" fill="{pal["shadow"]}"/>
        <path d="M -42 52 Q -96 48 -116 12 Q -84 22 -42 36 Z" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s086_03(pal: dict) -> str:
    """Optimistic short renovation bar grounded against 5 realistic past project timelines."""
    bars = [
        (264, 152, False),
        (338, 186, False),
        (392, 220, False),
        (316, 254, False),
        (370, 288, False),
    ]
    bar_svg = []
    for length, y, _ in bars:
        bar_svg.append(
            f'<rect x="176" y="{y}" width="{length}" height="20" rx="10" fill="{pal["soft"]}" opacity="0.52"/>'
            f'<circle cx="{176 + length}" cy="{y + 10}" r="6" fill="{pal["cream"]}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- House icon pinned at left origin -->
      <g transform="translate(86, 178)">
        <polygon points="0,34 32,4 64,34" fill="{pal["cream"]}"/>
        <rect x="8" y="34" width="48" height="44" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="24" y="50" width="16" height="28" fill="{pal["accent"]}"/>
      </g>
      <!-- Origin vertical axis -->
      <line x1="176" y1="84" x2="176" y2="358" stroke="{pal["cream"]}" stroke-width="3" opacity="0.72"/>
      <!-- Optimistic initial estimate bar (short) -->
      <rect x="176" y="102" width="144" height="24" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <circle cx="320" cy="114" r="7" fill="{pal["muted"]}"/>
      <!-- Past 5 similar project timelines -->
      {"".join(bar_svg)}
      <!-- Base-rate vertical average marker line glowing -->
      <line x1="512" y1="74" x2="512" y2="358" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 6"/>
      {halo(512, 334, 42, pal["accent"], 0.55, 0.2)}
      <circle cx="512" cy="334" r="14" fill="{pal["accent"]}"/>
      <!-- Right side expanding arrow from naive bar to base rate -->
      <path d="M 332 114 Q 422 92 500 112" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <polygon points="510,114 492,100 492,124" fill="{pal["accent"]}"/>
      <!-- Subtle dotted vertical grid -->
      <line x1="320" y1="128" x2="320" y2="358" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="3 6" opacity="0.35"/>
      <line x1="654" y1="84" x2="654" y2="358" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="3 6" opacity="0.25"/>
    ''')


def _s086_04(pal: dict) -> str:
    """Fermi decomposition: giant mystery cube splitting into 4 crisp estimable tiles."""
    tiles = [
        (366, 98, "city"),
        (366, 180, "piano"),
        (366, 262, "cal"),
        (366, 344, "clock"),
    ]
    tile_svg = []
    for cx, cy, kind in tiles:
        if kind == "city":
            icon = f'<rect x="{cx - 18}" y="{cy - 4}" width="10" height="18" fill="{pal["cream"]}"/><rect x="{cx - 4}" y="{cy - 14}" width="10" height="28" fill="{pal["accent"]}"/><rect x="{cx + 10}" y="{cy - 8}" width="10" height="22" fill="{pal["cream"]}"/>'
        elif kind == "piano":
            icon = f'<rect x="{cx - 20}" y="{cy - 12}" width="40" height="24" rx="3" fill="{pal["cream"]}"/><rect x="{cx - 12}" y="{cy - 12}" width="6" height="14" fill="{pal["shadow"]}"/><rect x="{cx - 2}" y="{cy - 12}" width="6" height="14" fill="{pal["shadow"]}"/><rect x="{cx + 8}" y="{cy - 12}" width="6" height="14" fill="{pal["shadow"]}"/>'
        elif kind == "cal":
            icon = f'<rect x="{cx - 18}" y="{cy - 14}" width="36" height="28" rx="4" fill="none" stroke="{pal["cream"]}" stroke-width="3"/><line x1="{cx - 18}" y1="{cy - 4}" x2="{cx + 18}" y2="{cy - 4}" stroke="{pal["accent"]}" stroke-width="4"/><circle cx="{cx}" cy="{cy + 6}" r="4" fill="{pal["accent"]}"/>'
        else:
            icon = f'<circle cx="{cx}" cy="{cy}" r="15" fill="none" stroke="{pal["cream"]}" stroke-width="3"/><line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 9}" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/><line x1="{cx}" y1="{cy}" x2="{cx + 7}" y2="{cy + 4}" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round"/>'
        tile_svg.append(
            f'<line x1="256" y1="224" x2="{cx - 60}" y2="{cy}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.48"/>'
            f'<line x1="{cx + 60}" y1="{cy}" x2="564" y2="224" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.65"/>'
            f'<rect x="{cx - 56}" y="{cy - 28}" width="112" height="56" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
            f'{icon}'
        )

    return wrap_svg(f'''
      <!-- Left: giant mysterious dark block -->
      <g transform="translate(154, 224)">
        <rect x="-78" y="-78" width="156" height="156" rx="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <path d="M -20 -18 A 22 22 0 1 1 14 4 C 4 12 0 20 0 28" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <circle cx="0" cy="46" r="6" fill="{pal["cream"]}"/>
      </g>
      <!-- Four decomposed sub-problem tiles -->
      {"".join(tile_svg)}
      <!-- Right: crisp converged estimate node -->
      {halo(646, 224, 96, pal["accent"], 0.48, 0.16)}
      <circle cx="646" cy="224" r="56" fill="{pal["accent"]}"/>
      {checkmark(646, 224, 34, pal["accent"], pal["cream"])}
    ''')


def _s086_05(pal: dict) -> str:
    """Three slider dials: frozen, panicked slam, and calm incremental Bayesian nudge."""
    def slider(cx, knob_y, prev_y, col, stroke_col, calm=False):
        ticks = "".join(f'<line x1="{cx - 32}" y1="{y}" x2="{cx - 18}" y2="{y}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.55"/>' for y in range(114, 346, 28))
        trail = ""
        if abs(prev_y - knob_y) > 4:
            trail = f'<line x1="{cx}" y1="{prev_y}" x2="{cx}" y2="{knob_y}" stroke="{col}" stroke-width="8" stroke-linecap="round" opacity="0.45"/><circle cx="{cx}" cy="{prev_y}" r="9" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="3 3" opacity="0.7"/>'
        g = halo(cx, knob_y, 50, pal["accent"], 0.55, 0.18) if calm else ""
        return (
            f'<rect x="{cx - 8}" y="96" width="16" height="260" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>'
            f'{ticks}{trail}{g}'
            f'<circle cx="{cx}" cy="{knob_y}" r="24" fill="{col}" stroke="{stroke_col}" stroke-width="4"/>'
        )

    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Signal dot pulsing across top -->
      <circle cx="400" cy="60" r="10" fill="{pal["accent"]}"/>
      <path d="M 358 60 A 42 42 0 0 1 442 60" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.5"/>
      <!-- Left: Frozen stuck dial (ignores news) -->
      <g opacity="0.68">{slider(176, 134, 134, pal["shadow"], pal["muted"], False)}</g>
      <!-- Center: Balanced calm incremental step down -->
      {slider(400, 178, 134, pal["accent"], pal["cream"], True)}
      <!-- Right: Extreme panic slam straight to bottom -->
      <g opacity="0.78">{slider(624, 336, 134, pal["shadow"], pal["cream"], False)}</g>
    ''')


def _s086_06(pal: dict) -> str:
    """Selective rosy memory cloud hiding 10 misses vs honest calibrated ledger notebook."""
    misses = [(84, 240), (126, 266), (170, 238), (218, 272), (262, 242),
              (102, 306), (150, 314), (202, 306), (254, 312), (298, 286)]
    miss_svg = "".join(
        f'<g opacity="0.38"><circle cx="{cx}" cy="{cy}" r="11" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>'
        f'<line x1="{cx - 4}" y1="{cy - 4}" x2="{cx + 4}" y2="{cy + 4}" stroke="{pal["muted"]}" stroke-width="2"/>'
        f'<line x1="{cx + 4}" y1="{cy - 4}" x2="{cx - 4}" y2="{cy + 4}" stroke="{pal["muted"]}" stroke-width="2"/></g>'
        for cx, cy in misses
    )
    rows = []
    outcomes = [True, False, True, True, False, True]
    for i, hit in enumerate(outcomes):
        y = 148 + i * 32
        bar_w = [120, 44, 96, 132, 68, 108][i]
        rows.append(
            f'<rect x="468" y="{y}" width="{bar_w}" height="10" rx="5" fill="{pal["accent"] if hit else pal["muted"]}" opacity="{"0.9" if hit else "0.45"}"/>'
            f'<circle cx="650" cy="{y + 5}" r="8" fill="{pal["accent"] if hit else "none"}" stroke="{pal["accent"] if hit else pal["muted"]}" stroke-width="2.5"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 372, True)}
      <!-- LEFT: Glowing lone star remembered while 10 misses fade below -->
      {halo(186, 142, 66, pal["cream"], 0.3, 0.12)}
      {star4(186, 142, 36, pal["cream"])}
      {miss_svg}
      <!-- RIGHT: Crisp ruled calibration ledger notebook -->
      <rect x="432" y="96" width="268" height="252" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="432" y="96" width="268" height="32" rx="10" fill="{pal["accent_soft"]}"/>
      <line x1="624" y1="128" x2="624" y2="348" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.4"/>
      {"".join(rows)}
      <!-- Pencil recording honestly -->
      <g transform="translate(674, 290) rotate(-32)">
        <polygon points="0,0 18,-8 18,8" fill="{pal["cream"]}"/>
        <rect x="18" y="-8" width="76" height="16" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s086_07(pal: dict) -> str:
    """Wide outer distribution curve lens framing the crisp inner project lens."""
    return wrap_svg(f'''
      <!-- Outer wide reference distribution curve (outside view) -->
      <path d="M 62 350 C 160 350 220 96 400 96 C 580 96 640 350 738 350" fill="{pal["accent"]}" opacity="0.14"/>
      <path d="M 62 350 C 160 350 220 96 400 96 C 580 96 640 350 738 350" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
      <line x1="56" y1="350" x2="744" y2="350" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6"/>
      <!-- Reference dots scattered across outside view -->
      <circle cx="242" cy="286" r="6" fill="{pal["cream"]}" opacity="0.55"/>
      <circle cx="288" cy="216" r="6" fill="{pal["cream"]}" opacity="0.55"/>
      <circle cx="512" cy="216" r="6" fill="{pal["cream"]}" opacity="0.55"/>
      <circle cx="558" cy="286" r="6" fill="{pal["cream"]}" opacity="0.55"/>
      <!-- Inner crisp focus ring (inside view) -->
      {halo(400, 240, 108, pal["cream"], 0.42, 0.08)}
      <circle cx="400" cy="240" r="76" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Small storefront / project inside lens -->
      <polygon points="354,236 400,202 446,236" fill="{pal["accent"]}"/>
      <rect x="364" y="236" width="72" height="44" rx="4" fill="{pal["cream"]}"/>
      <rect x="388" y="252" width="24" height="28" rx="3" fill="{pal["shadow"]}"/>
      <!-- Subtle vertical reference crosshair -->
      <line x1="400" y1="74" x2="400" y2="152" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.65"/>
    ''')


def _s086_08(pal: dict) -> str:
    """Perpetual beta: ascending stepped overlapping versions refining toward a spark."""
    plates = [
        (134, 246, 132, 126, 0.35, pal["muted"]),
        (256, 206, 146, 138, 0.56, pal["soft"]),
        (392, 160, 160, 150, 0.80, pal["cream"]),
        (542, 108, 174, 164, 1.0, pal["accent"]),
    ]
    svgs = []
    for i, (x, y, w, h, op, col) in enumerate(plates):
        inner_bar = f'<rect x="{x + 22}" y="{y + 28}" width="{w - 44}" height="12" rx="6" fill="{col}" opacity="0.85"/>'
        if i == 3:
            inner_bar += f'<circle cx="{x + w / 2}" cy="{y + h / 2 + 12}" r="28" fill="{pal["accent"]}"/>' + star4(x + w / 2, y + h / 2 + 12, 18, pal["cream"])
        else:
            inner_bar += f'<rect x="{x + 22}" y="{y + 58}" width="{w - 72}" height="8" rx="4" fill="{pal["muted"]}" opacity="0.5"/>'
        svgs.append(
            f'<g opacity="{op}">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{pal["shadow"]}" stroke="{col}" stroke-width="{4 if i == 3 else 2.5}"/>'
            f'{inner_bar}</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(629, 190, 118, pal["accent"], 0.35, 0.14)}
      <!-- Upward refinement curve behind plates -->
      <path d="M 176 230 Q 340 130 584 88" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6" opacity="0.72"/>
      <polygon points="596,86 574,76 578,98" fill="{pal["accent"]}"/>
      {"".join(svgs)}
    ''')


def _s086_09(pal: dict) -> str:
    """Top-down team round table converging diverse angles through center prism."""
    seats = [(400, 90, pal["accent"]), (568, 224, pal["cream"]), (400, 358, pal["soft"]), (232, 224, pal["muted"])]
    beams = "".join(
        f'<line x1="{cx}" y1="{cy}" x2="400" y2="224" stroke="{col}" stroke-width="3" stroke-dasharray="6 6" opacity="0.75"/>'
        for cx, cy, col in seats
    )
    heads = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="30" fill="{pal["shadow"]}" stroke="{col}" stroke-width="5"/>'
        f'<circle cx="{cx}" cy="{cy}" r="12" fill="{col}"/>'
        for cx, cy, col in seats
    )
    return wrap_svg(f'''
      <!-- Ambient radar rings -->
      <circle cx="400" cy="224" r="186" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="5 9" opacity="0.18"/>
      <circle cx="400" cy="224" r="134" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      {beams}
      <!-- Center illuminating prism diamond eliminating blind spots -->
      {halo(400, 224, 68, pal["accent"], 0.48, 0.2)}
      <polygon points="400,174 446,224 400,274 354,224" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="224" r="12" fill="{pal["cream"]}"/>
      {heads}
    ''')


def _s086_10(pal: dict) -> str:
    """Fuzzy vague speech clouds pulling opposite ways vs crisp calibrated probability dial."""
    ticks = []
    for i in range(9):
        ang = math.radians(180 + i * 22.5)
        x1 = 594 + 92 * math.cos(ang)
        y1 = 286 + 92 * math.sin(ang)
        x2 = 594 + 112 * math.cos(ang)
        y2 = 286 + 112 * math.sin(ang)
        col = pal["accent"] if i in (5, 6) else pal["cream"]
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{4 if i in (5, 6) else 2.5}" stroke-linecap="round"/>')
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 396, True)}
      <!-- LEFT: Blurry overlapping clouds pointing in contradictory directions -->
      <g opacity="0.72">
        <ellipse cx="196" cy="186" rx="116" ry="62" fill="{pal["muted"]}" opacity="0.22"/>
        <ellipse cx="174" cy="196" rx="84" ry="44" fill="{pal["soft"]}" opacity="0.28"/>
        <ellipse cx="222" cy="172" rx="76" ry="40" fill="{pal["cream"]}" opacity="0.16"/>
        <line x1="196" y1="252" x2="108" y2="306" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="96,314 118,314 106,294" fill="{pal["muted"]}"/>
        <line x1="196" y1="252" x2="294" y2="296" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.6"/>
        <polygon points="306,302 284,306 292,284" fill="{pal["cream"]}" opacity="0.6"/>
      </g>
      <!-- RIGHT: Crisp calibrated semicircular dial with aligned dots -->
      {halo(594, 240, 126, pal["accent"], 0.3, 0.1)}
      <path d="M 484 286 A 110 110 0 0 1 704 286" fill="none" stroke="{pal["muted"]}" stroke-width="14" stroke-linecap="round" opacity="0.45"/>
      <path d="M 632 182 A 110 110 0 0 1 678 220" fill="none" stroke="{pal["accent"]}" stroke-width="16" stroke-linecap="round"/>
      {"".join(ticks)}
      <!-- Needle pointing precisely into calibrated band -->
      <line x1="594" y1="286" x2="652" y2="206" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="594" cy="286" r="14" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
    ''')


# ==============================================================================
# BOOK 10 — Idee che restano (Chip Heath & Dan Heath) — 10 scenes
# ==============================================================================

def _s010_01(pal: dict) -> str:
    """Curse of knowledge: tapper hears rich music notes vs listener hears 3 dry taps."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Tapper surrounded by glowing musical wave & notes -->
      {halo(200, 134, 88, pal["accent"], 0.42, 0.16)}
      {figure(200, 196, pal["cream"], 0.85)}
      <!-- Musical notes floating above tapper -->
      <circle cx="152" cy="116" r="9" fill="{pal["accent"]}"/>
      <line x1="160" y1="116" x2="160" y2="74" stroke="{pal["accent"]}" stroke-width="4"/>
      <circle cx="236" cy="96" r="9" fill="{pal["accent"]}"/>
      <line x1="244" y1="96" x2="244" y2="56" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="244" y1="56" x2="268" y2="66" stroke="{pal["accent"]}" stroke-width="5"/>
      <path d="M 104 146 Q 198 112 296 146" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.6"/>
      <!-- Tabletop hand tapping -->
      <rect x="64" y="318" width="272" height="16" rx="6" fill="{pal["cream"]}" opacity="0.78"/>
      <!-- RIGHT: Listener receiving only 3 tiny stark taps -->
      {figure(600, 196, pal["muted"], 0.85)}
      <rect x="464" y="318" width="272" height="16" rx="6" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="534" cy="298" r="6" fill="{pal["cream"]}" opacity="0.65"/>
      <circle cx="566" cy="298" r="6" fill="{pal["cream"]}" opacity="0.65"/>
      <circle cx="598" cy="298" r="6" fill="{pal["cream"]}" opacity="0.65"/>
      <line x1="510" y1="146" x2="690" y2="146" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 8" opacity="0.45"/>
      <!-- Gap pulse between minds -->
      <circle cx="600" cy="112" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 4" opacity="0.5"/>
    ''')


def _s010_02(pal: dict) -> str:
    """Southwest Airlines core principle: sleek plane flying clean over rejected salad clutter."""
    return wrap_svg(f'''
      <!-- Flight path arc -->
      <path d="M 68 258 Q 370 112 732 162" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <!-- Sleek minimalist airplane silhouette -->
      <g transform="translate(524, 152) rotate(-10)">
        {halo(0, 0, 84, pal["accent"], 0.35, 0.14)}
        <path d="M -72 0 L -22 -10 L 18 -46 L 34 -46 L 12 -10 L 62 -10 Q 82 -4 62 6 L 12 10 L 28 38 L 14 38 L -22 10 L -72 8 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Left rejected clutter bowl (Caesar salad) crossed out -->
      <g transform="translate(198, 286)" opacity="0.58">
        <path d="M -52 0 Q 0 58 52 0 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-18" cy="-8" r="14" fill="{pal["muted"]}"/>
        <circle cx="14" cy="-14" r="16" fill="{pal["soft"]}"/>
        <circle cx="2" cy="-2" r="12" fill="{pal["muted"]}"/>
        <circle cx="0" cy="4" r="64" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.68"/>
        <line x1="-46" y1="-42" x2="46" y2="48" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.68"/>
      </g>
      <!-- Right single razor-sharp glowing core diamond/compass -->
      <g transform="translate(534, 304)">
        {halo(0, 0, 58, pal["accent"], 0.45, 0.18)}
        <circle cx="0" cy="0" r="38" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <polygon points="0,-24 10,0 0,24 -10,0" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="5" fill="{pal["cream"]}"/>
      </g>
      {floor_band(pal, 384)}
    ''')


def _s010_03(pal: dict) -> str:
    """Curiosity gap: distracted audience heads tilt up toward glowing difference void."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Two identical silhouettes standing on twin bars creating huge gap -->
      <rect x="206" y="218" width="96" height="158" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="498" y="88" width="96" height="288" rx="10" fill="{pal["accent_soft"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Glowing curiosity gap bracket spanning the difference -->
      <rect x="336" y="88" width="128" height="130" rx="14" fill="{pal["accent"]}" opacity="0.16" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 6"/>
      {halo(400, 154, 48, pal["accent"], 0.55, 0.2)}
      <!-- Question mark inside the open gap -->
      <path d="M 382 138 A 20 20 0 1 1 410 156 C 402 162 400 168 400 174" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="400" cy="188" r="4.5" fill="{pal["cream"]}"/>
      <!-- Row of audience heads looking up intently at the gap -->
      <circle cx="118" cy="348" r="18" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="348" cy="348" r="18" fill="{pal["cream"]}" opacity="0.9"/>
      <circle cx="400" cy="348" r="18" fill="{pal["accent"]}"/>
      <circle cx="452" cy="348" r="18" fill="{pal["cream"]}" opacity="0.9"/>
      <circle cx="682" cy="348" r="18" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Sightline rays converging upward -->
      <line x1="348" y1="324" x2="386" y2="232" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 5" opacity="0.45"/>
      <line x1="400" y1="324" x2="400" y2="232" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.65"/>
      <line x1="452" y1="324" x2="414" y2="232" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 5" opacity="0.45"/>
    ''')


def _s010_04(pal: dict) -> str:
    """Visual equivalence scale: cinema popcorn tub balanced against burger, egg & steak."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Balance scale pillar & crossbar -->
      <rect x="392" y="138" width="16" height="240" rx="6" fill="{pal["cream"]}"/>
      <rect x="336" y="362" width="128" height="16" rx="6" fill="{pal["cream"]}"/>
      <line x1="176" y1="224" x2="624" y2="224" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="400" cy="224" r="14" fill="{pal["accent"]}"/>
      <!-- Chains -->
      <line x1="176" y1="224" x2="176" y2="288" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="624" y1="224" x2="624" y2="288" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Left pan: striped cinema popcorn bucket -->
      <path d="M 96 288 Q 176 312 256 288 Z" fill="{pal["cream"]}"/>
      <g transform="translate(176, 224)">
        {halo(0, -18, 78, pal["accent"], 0.35, 0.14)}
        <polygon points="-44,-4 44,-4 34,64 -34,64" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="-18" y1="-4" x2="-14" y2="64" stroke="{pal["accent"]}" stroke-width="8"/>
        <line x1="18" y1="-4" x2="14" y2="64" stroke="{pal["accent"]}" stroke-width="8"/>
        <circle cx="-20" cy="-14" r="14" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-24" r="16" fill="{pal["cream"]}"/>
        <circle cx="20" cy="-14" r="14" fill="{pal["accent"]}"/>
      </g>
      <!-- Right pan: vivid stack (burger + egg + steak) -->
      <path d="M 544 288 Q 624 312 704 288 Z" fill="{pal["cream"]}"/>
      <g transform="translate(624, 240)">
        <!-- Burger -->
        <path d="M -52 14 Q -52 -16 0 -16 Q 52 -16 52 14 Z" fill="{pal["accent"]}"/>
        <rect x="-56" y="18" width="112" height="14" rx="5" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <rect x="-52" y="34" width="104" height="14" rx="5" fill="{pal["cream"]}"/>
        <!-- Egg floating beside -->
        <ellipse cx="-38" cy="-42" rx="22" ry="14" fill="{pal["cream"]}"/>
        <circle cx="-36" cy="-42" r="7" fill="{pal["accent"]}"/>
        <!-- Steak slice beside -->
        <ellipse cx="32" cy="-44" rx="26" ry="15" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      </g>
    ''')


def _s010_05(pal: dict) -> str:
    """Dry flat statistics slide vs spotlighted student holding glowing bus pass card."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 386, True)}
      <!-- LEFT: Cold greyed slide with flat bars & empty coin dish -->
      <g transform="translate(86, 118)" opacity="0.52">
        <rect x="0" y="0" width="218" height="138" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="34" y="88" width="26" height="32" fill="{pal["muted"]}"/>
        <rect x="78" y="64" width="26" height="56" fill="{pal["muted"]}"/>
        <rect x="122" y="76" width="26" height="44" fill="{pal["muted"]}"/>
        <rect x="166" y="48" width="26" height="72" fill="{pal["muted"]}"/>
        <ellipse cx="109" cy="212" rx="58" ry="12" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
      </g>
      <!-- RIGHT: Warm spotlight on single student + glowing bus pass -->
      <polygon points="592,40 468,372 716,372" fill="{pal["accent"]}" opacity="0.14"/>
      {figure(536, 166, pal["cream"], 0.9)}
      <!-- Backpack strap hint -->
      <rect x="502" y="216" width="16" height="48" rx="6" fill="{pal["accent"]}"/>
      <!-- Glowing transit bus pass card -->
      <g transform="translate(596, 184)">
        {halo(64, 42, 68, pal["accent"], 0.45, 0.18)}
        <rect x="0" y="0" width="128" height="84" rx="12" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Minimalist bus icon -->
        <rect x="20" y="18" width="44" height="34" rx="6" fill="{pal["cream"]}"/>
        <rect x="26" y="24" width="32" height="16" rx="2" fill="{pal["shadow"]}"/>
        <circle cx="30" cy="54" r="4" fill="{pal["shadow"]}"/>
        <circle cx="54" cy="54" r="4" fill="{pal["shadow"]}"/>
        <line x1="78" y1="30" x2="108" y2="30" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="78" y1="46" x2="100" y2="46" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>
      </g>
      <!-- Warm heart coins floating in -->
      <circle cx="678" cy="126" r="11" fill="{pal["accent"]}"/>
      <circle cx="716" cy="148" r="8" fill="{pal["cream"]}"/>
    ''')


def _s010_06(pal: dict) -> str:
    """Two coffee-break technicians sharing repair stories forming flight-simulator path."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Boxy retro office copier silhouette left-center -->
      <g transform="translate(86, 202)">
        <rect x="0" y="34" width="118" height="136" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="16" y="54" width="86" height="20" rx="4" fill="{pal["bg_mid"]}"/>
        <rect x="22" y="12" width="74" height="22" rx="4" fill="{pal["cream"]}" opacity="0.8"/>
      </g>
      <!-- Two figures talking warmly with coffee -->
      {figure(294, 198, pal["cream"], 0.8)}
      {figure(434, 198, pal["accent"], 0.8)}
      <!-- Luminous story comic-frame arc soaring above -->
      <path d="M 304 166 Q 434 62 598 118" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <!-- Story frames inside arc -->
      <rect x="336" y="64" width="66" height="50" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <polygon points="366,76 356,92 372,92 362,106" fill="{pal["accent"]}"/>
      <rect x="434" y="48" width="66" height="50" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <circle cx="467" cy="73" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      {gear(467, 73, 14, 10, 6, pal["accent"], pal["shadow"])}
      <rect x="532" y="70" width="66" height="50" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {checkmark(565, 95, 14, pal["accent"], pal["cream"])}
      <!-- Newcomer figure absorbing lesson smoothly -->
      {halo(646, 206, 62, pal["accent"], 0.35, 0.14)}
      {figure(646, 198, pal["cream"], 0.8)}
    ''')


def _s010_07(pal: dict) -> str:
    """Analogy: sleek rocket ship in starry orbit intersected by bold shark fin."""
    stars = [(118, 92), (242, 68), (586, 84), (694, 128), (154, 198), (648, 224), (314, 118)]
    star_svg = "".join(f'<circle cx="{x}" cy="{y}" r="{3 if i % 2 else 4.5}" fill="{pal["cream"]}" opacity="0.65"/>' for i, (x, y) in enumerate(stars))
    return wrap_svg(f'''
      {star_svg}
      <!-- Orbital wave ring slicing the frame -->
      <path d="M 40 318 Q 220 264 400 318 T 760 318" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <path d="M 40 342 Q 220 296 400 342 T 760 342 L 760 450 L 40 450 Z" fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Sleek horizontal spaceship hull above -->
      <g transform="translate(402, 166) rotate(-6)">
        {halo(0, 0, 128, pal["accent"], 0.28, 0.1)}
        <path d="M -146 0 Q -92 -42 92 -30 L 154 0 L 92 30 Q -92 42 -146 0 Z" fill="{pal["cream"]}"/>
        <circle cx="52" cy="0" r="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="8" cy="0" r="10" fill="{pal["shadow"]}"/>
        <polygon points="-132,-18 -174,-48 -148,-4" fill="{pal["accent"]}"/>
        <polygon points="-132,18 -174,48 -148,4" fill="{pal["accent"]}"/>
      </g>
      <!-- Bold dramatic shark fin rising through the orbital wave -->
      <path d="M 304 338 Q 372 302 384 218 Q 436 258 468 338 Z" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
    ''')


def _s010_08(pal: dict) -> str:
    """Tangled charts wall dimmed left vs clean self-verifiable mirror & calendar right."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Cluttered wall of conflicting jagged charts -->
      <g transform="translate(76, 108)" opacity="0.52">
        <rect x="0" y="0" width="248" height="202" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="24,158 64,92 104,132 148,54 192,118 224,72" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        <polyline points="24,112 72,152 126,82 176,144 224,96" fill="none" stroke="{pal["soft"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <line x1="24" y1="176" x2="224" y2="176" stroke="{pal["muted"]}" stroke-width="2"/>
      </g>
      <!-- RIGHT: Direct self-verifiable paired calendars (4 years apart) + checkmark -->
      <g transform="translate(466, 140)">
        <rect x="0" y="0" width="106" height="122" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="0" y="0" width="106" height="28" rx="10" fill="{pal["muted"]}" opacity="0.55"/>
        <circle cx="53" cy="76" r="22" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- Bold comparison bridge -->
      <line x1="580" y1="201" x2="622" y2="201" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="632,201 614,189 614,213" fill="{pal["accent"]}"/>
      <g transform="translate(636, 140)">
        {halo(53, 61, 86, pal["accent"], 0.42, 0.16)}
        <rect x="0" y="0" width="106" height="122" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <rect x="0" y="0" width="106" height="28" rx="10" fill="{pal["accent"]}"/>
        {checkmark(53, 76, 22, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s010_09(pal: dict) -> str:
    """Highway identity: crossed-out fine sign vs proud lone-star emblem over clean hills."""
    return wrap_svg(f'''
      <!-- Wide warm horizon sun -->
      {halo(534, 174, 118, pal["accent"], 0.36, 0.14)}
      <!-- Desert hills & highway perspective -->
      <path d="M 40 278 Q 220 212 418 268 Q 618 212 760 272 L 760 450 L 40 450 Z" fill="{pal["shadow"]}"/>
      <polygon points="348,268 452,268 624,450 176,450" fill="{pal["bg_mid"]}"/>
      <line x1="400" y1="278" x2="400" y2="438" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="14 14" opacity="0.55"/>
      <!-- Left: Cold crossed-out ticket/warning sign -->
      <g transform="translate(178, 172)" opacity="0.6">
        <line x1="0" y1="42" x2="0" y2="128" stroke="{pal["muted"]}" stroke-width="6"/>
        <rect x="-42" y="-38" width="84" height="84" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="0" cy="4" r="22" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="-16" y1="-12" x2="16" y2="20" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Right: Proud lone-star emblem rising over clean road -->
      <g transform="translate(534, 174)">
        <circle cx="0" cy="0" r="66" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="52" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.8"/>
        {star4(0, 0, 38, pal["cream"])}
      </g>
    ''')


def _s010_10(pal: dict) -> str:
    """Triptych of the three enduring story plots: Challenge, Connection, Creativity."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Portal 1: Challenge (mountain peak & glowing flag) -->
      <g transform="translate(152, 224)">
        <rect x="-86" y="-128" width="172" height="256" rx="86" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <polygon points="-58,86 0,-26 58,86" fill="{pal["cream"]}"/>
        <line x1="0" y1="-26" x2="0" y2="-68" stroke="{pal["accent"]}" stroke-width="4"/>
        <polygon points="0,-68 32,-56 0,-44" fill="{pal["accent"]}"/>
      </g>
      <!-- Portal 2: Connection (interlocking glowing bridge rings) -->
      <g transform="translate(400, 224)">
        {halo(0, -10, 108, pal["accent"], 0.32, 0.12)}
        <rect x="-86" y="-128" width="172" height="256" rx="86" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="-24" cy="4" r="34" fill="none" stroke="{pal["cream"]}" stroke-width="8"/>
        <circle cx="24" cy="4" r="34" fill="none" stroke="{pal["accent"]}" stroke-width="8"/>
      </g>
      <!-- Portal 3: Creativity (glowing lightbulb spark) -->
      <g transform="translate(648, 224)">
        <rect x="-86" y="-128" width="172" height="256" rx="86" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <circle cx="0" cy="-16" r="36" fill="{pal["accent"]}"/>
        <rect x="-16" y="22" width="32" height="22" rx="4" fill="{pal["cream"]}"/>
        <line x1="0" y1="-72" x2="0" y2="-88" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-50" y1="-44" x2="-62" y2="-54" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="50" y1="-44" x2="62" y2="-54" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
    ''')


# ==============================================================================
# BOOK 83 — Factfulness (Hans Rosling) — 11 scenes
# ==============================================================================

def _s083_01(pal: dict) -> str:
    """Scattered guesses missing target vs updated glowing globe rising steadily."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 372, True)}
      <!-- LEFT: Outdated scattered pins missing center -->
      <g transform="translate(186, 214)">
        <circle cx="0" cy="0" r="88" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.5"/>
        <circle cx="0" cy="0" r="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-62" cy="-58" r="8" fill="{pal["muted"]}"/>
        <circle cx="68" cy="-42" r="8" fill="{pal["muted"]}"/>
        <circle cx="-48" cy="68" r="8" fill="{pal["muted"]}"/>
        <circle cx="56" cy="62" r="8" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Updated radiant globe with upward progress pulse -->
      <g transform="translate(588, 214)">
        {halo(0, 0, 128, pal["accent"], 0.42, 0.16)}
        <circle cx="0" cy="0" r="84" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <ellipse cx="0" cy="0" rx="40" ry="84" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
        <line x1="-84" y1="0" x2="84" y2="0" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
        <!-- Upward trend curve across globe -->
        <polyline points="-54,32 -18,16 14,-8 48,-36" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <polygon points="56,-44 34,-42 48,-24" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s083_02(pal: dict) -> str:
    """Gap instinct debunked: Dollar Street bell-shaped continuum of middle homes."""
    homes = [
        (108, 326, 26, 24, pal["muted"], 0.65),
        (228, 310, 38, 40, pal["soft"], 0.78),
        (308, 286, 48, 64, pal["cream"], 0.9),
        (376, 256, 56, 94, pal["accent"], 1.0),
        (444, 282, 48, 68, pal["cream"], 0.9),
        (518, 304, 40, 46, pal["soft"], 0.78),
        (648, 212, 44, 138, pal["muted"], 0.65),
    ]
    svgs = []
    for x, y, w, h, col, op in homes:
        svgs.append(
            f'<g opacity="{op}">'
            f'<polygon points="{x - 6},{y} {x + w / 2},{y - 22} {x + w + 6},{y}" fill="{col}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{pal["shadow"]}" stroke="{col}" stroke-width="2.5"/>'
            f'<rect x="{x + w * 0.35:.1f}" y="{y + h * 0.32:.1f}" width="{w * 0.3:.1f}" height="{min(24, h * 0.35):.1f}" rx="2" fill="{col}"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 350)}
      <!-- Bell-curve silhouette highlighting the large middle majority -->
      <path d="M 62 350 C 180 350 284 114 404 114 C 524 114 628 350 738 350" fill="{pal["accent"]}" opacity="0.14"/>
      <path d="M 62 350 C 180 350 284 114 404 114 C 524 114 628 350 738 350" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      {halo(404, 250, 128, pal["accent"], 0.25, 0.08)}
      {"".join(svgs)}
    ''')


def _s083_03(pal: dict) -> str:
    """Loud dramatic fire newspaper headline vs quiet steadily rising schoolhouse row."""
    schools = []
    for i in range(4):
        sx = 456 + i * 74
        sy = 294 - i * 28
        schools.append(
            f'<g>'
            f'<polygon points="{sx - 6},{sy} {sx + 24},{sy - 20} {sx + 54},{sy}" fill="{pal["accent"]}"/>'
            f'<rect x="{sx}" y="{sy}" width="48" height="{372 - sy}" rx="3" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
            f'<rect x="{sx + 16}" y="{sy + 14}" width="16" height="16" rx="2" fill="{pal["accent"]}"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 392, True)}
      <!-- LEFT: Loud newspaper front page with jagged alarm spikes & flame -->
      <g transform="translate(196, 224)">
        <polygon points="0,-138 24,-96 68,-118 64,-70 112,-76 82,-36 124,-10 78,12 96,56 48,46 38,94 0,60 -38,94 -48,46 -96,56 -78,12 -124,-10 -82,-36 -112,-76 -64,-70 -68,-118 -24,-96" fill="{pal["muted"]}" opacity="0.22"/>
        <rect x="-74" y="-88" width="148" height="176" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-54" y="-66" width="108" height="22" rx="4" fill="{pal["muted"]}"/>
        <path d="M 0 38 C -26 14 -24 -18 0 -32 C 24 -18 26 14 0 38 Z" fill="{pal["accent"]}"/>
        <path d="M 0 28 C -10 16 -8 0 0 -10 C 8 0 10 16 0 28 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Quiet ascending schoolhouses steadily growing -->
      {halo(606, 178, 128, pal["accent"], 0.3, 0.1)}
      <path d="M 454 256 L 702 152" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.55"/>
      {"".join(schools)}
    ''')


def _s083_04(pal: dict) -> str:
    """Straight-line extrapolation shooting off frame vs realistic flattening S-curve."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Axes -->
      <line x1="94" y1="372" x2="720" y2="372" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="94" y1="64" x2="94" y2="372" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Subtle horizontal grid -->
      <line x1="94" y1="158" x2="720" y2="158" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 6" opacity="0.35"/>
      <line x1="94" y1="264" x2="720" y2="264" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 6" opacity="0.35"/>
      <!-- Naive straight dashed line shooting absurdly straight up off chart -->
      <line x1="94" y1="342" x2="424" y2="54" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="9 8"/>
      <polygon points="434,46 410,50 426,68" fill="{pal["muted"]}"/>
      <!-- Real smooth flattening S-curve -->
      <path d="M 94 342 C 218 338 258 176 414 166 C 516 158 614 158 708 158" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      {halo(694, 158, 36, pal["accent"], 0.55, 0.2)}
      <circle cx="694" cy="158" r="12" fill="{pal["accent"]}"/>
      <!-- Shared starting growth point -->
      <circle cx="204" cy="246" r="9" fill="{pal["cream"]}"/>
    ''')


def _s083_05(pal: dict) -> str:
    """Lonely imposing giant number sphere vs same sphere inside full proportional grid."""
    grid = []
    for r in range(5):
        for c in range(6):
            cx = 472 + c * 42
            cy = 128 + r * 44
            is_one = (r == 2 and c == 3)
            col = pal["accent"] if is_one else pal["muted"]
            op = 1.0 if is_one else 0.36
            grid.append(f'<circle cx="{cx}" cy="{cy}" r="{15 if is_one else 11}" fill="{col}" opacity="{op}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 376, True)}
      <!-- LEFT: Isolated intimidating dark sphere casting shadow -->
      <ellipse cx="188" cy="336" rx="84" ry="12" fill="{pal["shadow"]}" opacity="0.72"/>
      <circle cx="188" cy="214" r="94" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="188" cy="214" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
      <!-- RIGHT: Full proportional matrix giving honest perspective -->
      {"".join(grid)}
      <!-- Downward comparison bar underneath -->
      <rect x="466" y="346" width="194" height="12" rx="6" fill="{pal["muted"]}" opacity="0.45"/>
      <rect x="466" y="346" width="76" height="12" rx="6" fill="{pal["accent"]}"/>
    ''')


def _s083_06(pal: dict) -> str:
    """Urgency instinct: trembling alarm clock & tight hourglass vs calm open straight path."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Rushed ringing alarm clock & tight crooked arrow -->
      <g transform="translate(198, 198)">
        <circle cx="-54" cy="-68" r="22" fill="{pal["muted"]}"/>
        <circle cx="54" cy="-68" r="22" fill="{pal["muted"]}"/>
        <circle cx="0" cy="0" r="76" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="0" y1="0" x2="0" y2="-44" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="34" y2="18" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Motion jitter arcs -->
        <path d="M -98 -34 A 104 104 0 0 0 -98 34" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.65"/>
        <path d="M 98 -34 A 104 104 0 0 1 98 34" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.65"/>
      </g>
      <!-- RIGHT: Calm breathing pause gate opening onto clear straight path -->
      {halo(602, 206, 114, pal["accent"], 0.35, 0.14)}
      <!-- Pause double vertical bars -->
      <rect x="526" y="138" width="22" height="114" rx="8" fill="{pal["cream"]}"/>
      <rect x="562" y="138" width="22" height="114" rx="8" fill="{pal["cream"]}"/>
      <!-- Straight luminous arrow exiting calm pause -->
      <line x1="602" y1="195" x2="712" y2="195" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="728,195 696,174 696,216" fill="{pal["accent"]}"/>
    ''')


def _s083_07(pal: dict) -> str:
    """Fear instinct: oversized spotlighted shark fin vs real frequent road traffic risk."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Giant dramatic spotlighted shark fin over tiny exposure dot -->
      <polygon points="198,42 84,322 312,322" fill="{pal["cream"]}" opacity="0.08"/>
      <path d="M 114 274 Q 186 244 214 134 Q 258 192 278 274 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 64 274 Q 130 256 198 274 T 332 274" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      <!-- Tiny exposure dot -->
      <circle cx="198" cy="330" r="8" fill="{pal["muted"]}"/>
      <!-- RIGHT: Real everyday road risk with car & glowing phone distraction halo -->
      {halo(600, 224, 114, pal["accent"], 0.42, 0.14)}
      <!-- Two clean car silhouettes -->
      <g transform="translate(534, 248)">
        <rect x="-46" y="-8" width="92" height="28" rx="8" fill="{pal["cream"]}"/>
        <path d="M -28 -8 L -14 -32 L 16 -32 L 30 -8 Z" fill="{pal["cream"]}"/>
        <circle cx="-26" cy="22" r="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="26" cy="22" r="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      </g>
      <g transform="translate(672, 248)">
        <rect x="-46" y="-8" width="92" height="28" rx="8" fill="{pal["soft"]}"/>
        <path d="M -28 -8 L -14 -32 L 16 -32 L 30 -8 Z" fill="{pal["soft"]}"/>
        <circle cx="-26" cy="22" r="10" fill="{pal["shadow"]}"/>
        <circle cx="26" cy="22" r="10" fill="{pal["shadow"]}"/>
      </g>
      <!-- Glowing distraction smartphone floating above -->
      <rect x="578" y="106" width="44" height="72" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <rect x="586" y="118" width="28" height="44" rx="4" fill="{pal["accent"]}" opacity="0.72"/>
    ''')


def _s083_08(pal: dict) -> str:
    """Generalization instinct: matching horizontal income level homes across distinct labels."""
    def home_box(cx, cy, stroke_col):
        return (
            f'<rect x="{cx - 72}" y="{cy - 54}" width="144" height="108" rx="14" fill="{pal["shadow"]}" stroke="{stroke_col}" stroke-width="3.5"/>'
            f'<rect x="{cx - 46}" y="{cy - 18}" width="36" height="48" rx="4" fill="{pal["cream"]}"/>'
            f'<circle cx="{cx - 28}" cy="{cy - 2}" r="6" fill="{pal["accent"]}"/>'
            f'<rect x="{cx + 8}" y="{cy}" width="40" height="30" rx="4" fill="{pal["soft"]}"/>'
            f'<rect x="{cx + 8}" y="{cy - 26}" width="26" height="10" rx="3" fill="{pal["accent"]}"/>'
        )

    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle vertical divider representing outdated geographic labels -->
      <line x1="400" y1="74" x2="400" y2="358" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
      <!-- Glowing horizontal band uniting both equal-income homes -->
      <rect x="84" y="168" width="632" height="114" rx="20" fill="{pal["accent"]}" opacity="0.14"/>
      <line x1="286" y1="224" x2="514" y2="224" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 6"/>
      {home_box(208, 224, pal["accent"])}
      {home_box(592, 224, pal["accent"])}
      <!-- Different faint label pins above -->
      <circle cx="208" cy="116" r="14" fill="{pal["cream"]}" opacity="0.5"/>
      <polygon points="592,98 608,128 576,128" fill="{pal["soft"]}" opacity="0.5"/>
      <!-- Identical heart checkmark centered on uniting line -->
      {checkmark(400, 224, 22, pal["accent"], pal["cream"])}
    ''')


def _s083_09(pal: dict) -> str:
    """Destiny instinct: layered rock strata transforming slowly into green hills & schools."""
    return wrap_svg(f'''
      <!-- Layered slow rock strata on left morphing smoothly into vibrant hills on right -->
      <path d="M 40 248 Q 186 244 334 252 Q 524 268 760 202 L 760 450 L 40 450 Z" fill="{pal["muted"]}" opacity="0.35"/>
      <path d="M 40 294 Q 204 292 384 298 Q 574 282 760 246 L 760 450 L 40 450 Z" fill="{pal["soft"]}" opacity="0.45"/>
      <path d="M 40 342 Q 248 342 448 338 Q 624 318 760 292 L 760 450 L 40 450 Z" fill="{pal["shadow"]}"/>
      <!-- Slow continuous upward arc spanning generations -->
      <path d="M 88 228 Q 388 222 694 114" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 8"/>
      <polygon points="708,110 682,104 690,126" fill="{pal["accent"]}"/>
      <!-- Left: Still weathered rock -->
      <polygon points="94,250 132,196 178,208 214,250" fill="{pal["muted"]}"/>
      <!-- Center: Sprouting young tree -->
      <line x1="400" y1="258" x2="400" y2="196" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="384" cy="196" r="16" fill="{pal["accent_soft"]}"/>
      <circle cx="416" cy="196" r="16" fill="{pal["accent_soft"]}"/>
      <circle cx="400" cy="178" r="18" fill="{pal["accent"]}"/>
      <!-- Right: Thriving sunlit tree & schoolhouse -->
      <g transform="translate(598, 224)">
        {halo(0, -16, 68, pal["accent"], 0.35, 0.14)}
        <polygon points="-38,0 0,-28 38,0" fill="{pal["accent"]}"/>
        <rect x="-30" y="0" width="60" height="44" rx="4" fill="{pal["cream"]}"/>
        <rect x="-10" y="16" width="20" height="28" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s083_10(pal: dict) -> str:
    """Single-perspective hammer treating every item as a nail vs multi-tool wheel."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 396, True)}
      <!-- LEFT: Giant hammer above varied objects treated identically -->
      <g transform="translate(198, 178) rotate(-28)">
        <rect x="-12" y="-12" width="24" height="128" rx="8" fill="{pal["cream"]}"/>
        <rect x="-54" y="-44" width="108" height="42" rx="8" fill="{pal["muted"]}"/>
      </g>
      <!-- Row of varied objects underneath -->
      <circle cx="108" cy="336" r="18" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      <rect x="172" y="318" width="44" height="36" rx="6" fill="{pal["muted"]}" opacity="0.7"/>
      <polygon points="274,316 296,354 252,354" fill="{pal["soft"]}"/>
      <!-- RIGHT: Multi-tool radial lens viewing a central sphere from 4 angles -->
      {halo(598, 224, 118, pal["accent"], 0.38, 0.14)}
      <circle cx="598" cy="224" r="46" fill="{pal["cream"]}"/>
      <circle cx="598" cy="224" r="22" fill="{pal["accent"]}"/>
      <!-- Four distinct tool nodes radiating evenly -->
      <line x1="598" y1="112" x2="598" y2="174" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="598" cy="96" r="22" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="598" y1="274" x2="598" y2="334" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="578" y="330" width="40" height="30" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="488" y1="224" x2="548" y2="224" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="468,224 494,206 494,242" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="648" y1="224" x2="708" y2="224" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="718,204 736,224 718,244 700,224" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
    ''')


def _s083_11(pal: dict) -> str:
    """Blame spotlight pointing at one figure vs transparent interlocking gear system."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 358, True)}
      <!-- LEFT: Harsh pointing finger/arrow hammering one lone figure -->
      <polygon points="178,64 114,376 242,376" fill="{pal["muted"]}" opacity="0.16"/>
      <line x1="178" y1="78" x2="178" y2="176" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
      <polygon points="178,200 156,166 200,166" fill="{pal["cream"]}"/>
      {figure(178, 224, pal["muted"], 0.88)}
      <!-- RIGHT: Interlocking system gears inspected with glowing maintenance node -->
      {halo(576, 224, 134, pal["accent"], 0.3, 0.1)}
      {gear(496, 198, 68, 52, 10, pal["cream"], pal["shadow"], pal["muted"])}
      {gear(614, 174, 52, 38, 8, pal["soft"], pal["shadow"], pal["muted"])}
      {gear(582, 294, 58, 44, 8, pal["accent"], pal["shadow"], pal["cream"])}
      <!-- Magnifying check repairing root system gear -->
      {checkmark(582, 294, 22, pal["accent"], pal["cream"])}
    ''')


SCENES_BY_BOOK = {
    49: [
        _s049_01, _s049_02, _s049_03, _s049_04, _s049_05,
        _s049_06, _s049_07, _s049_08, _s049_09,
    ],
    86: [
        _s086_01, _s086_02, _s086_03, _s086_04, _s086_05,
        _s086_06, _s086_07, _s086_08, _s086_09, _s086_10,
    ],
    10: [
        _s010_01, _s010_02, _s010_03, _s010_04, _s010_05,
        _s010_06, _s010_07, _s010_08, _s010_09, _s010_10,
    ],
    83: [
        _s083_01, _s083_02, _s083_03, _s083_04, _s083_05,
        _s083_06, _s083_07, _s083_08, _s083_09, _s083_10,
        _s083_11,
    ],
}
