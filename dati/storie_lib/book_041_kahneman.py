import math
from .base import wrap_svg, floor_band, split_divider, halo, figure, checkmark, star4


def s01_bat_ball(p: dict) -> str:
    """Baseball bat & ball on precision balance scale (System 1 spark vs System 2 calm balance)."""
    return wrap_svg(f'''
      {floor_band(p, 368)}
      <!-- Balance scale fulcrum -->
      <polygon points="400,256 446,356 354,356" fill="{p["accent"]}"/>
      <line x1="162" y1="226" x2="638" y2="226" stroke="{p["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="400" cy="226" r="14" fill="{p["cream"]}"/>
      <!-- Left: sleek baseball bat angled -->
      <g transform="translate(228, 178) rotate(-26)">
        <rect x="-126" y="-8" width="160" height="16" rx="8" fill="{p["cream"]}"/>
        <ellipse cx="44" cy="0" rx="52" ry="18" fill="{p["cream"]}"/>
        <rect x="-126" y="-12" width="14" height="24" rx="4" fill="{p["accent"]}"/>
      </g>
      <!-- Right: tiny glowing 5c baseball -->
      {halo(576, 186, 48, p["accent"], 0.55, 0.2)}
      <circle cx="576" cy="186" r="24" fill="{p["accent"]}"/>
      <path d="M 562 170 Q 576 186 562 202" fill="none" stroke="{p["cream"]}" stroke-width="2.5"/>
      <path d="M 590 170 Q 576 186 590 202" fill="none" stroke="{p["cream"]}" stroke-width="2.5"/>
    ''')


def s02_wysiati(p: dict) -> str:
    """Two lit puzzle pieces inside spotlight while missing dark pieces hide in shadow."""
    return wrap_svg(f'''
      <!-- Spotlight cone -->
      <polygon points="300,0 400,0 500,360 120,360" fill="{p["cream"]}" opacity="0.08"/>
      <!-- 2x2 puzzle grid: left 2 bright, right 2 dark dashed missing -->
      <rect x="214" y="108" width="176" height="114" rx="12" fill="{p["cream"]}"/>
      <rect x="214" y="232" width="176" height="114" rx="12" fill="{p["accent"]}"/>
      <rect x="404" y="108" width="176" height="114" rx="12" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="9 8" opacity="0.55"/>
      <rect x="404" y="232" width="176" height="114" rx="12" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="9 8" opacity="0.55"/>
      <!-- Question dots inside hidden pieces -->
      <circle cx="492" cy="165" r="10" fill="{p["muted"]}" opacity="0.5"/>
      <circle cx="492" cy="289" r="10" fill="{p["muted"]}" opacity="0.5"/>
    ''')


def s03_anchor(p: dict) -> str:
    """Spinning fortune wheel tethered to two opposite anchor gauges."""
    segs = "".join(
        f'<path d="M 400 184 L {400 + 114 * math.cos(math.radians(k * 45)):.1f} {184 + 114 * math.sin(math.radians(k * 45)):.1f} '
        f'A 114 114 0 0 1 {400 + 114 * math.cos(math.radians((k + 1) * 45)):.1f} {184 + 114 * math.sin(math.radians((k + 1) * 45)):.1f} Z" '
        f'fill="{p["accent"] if k % 2 == 0 else p["cream"]}" opacity="{0.92 if k in (0, 4) else 0.35}"/>'
        for k in range(8)
    )
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {segs}
      <circle cx="400" cy="184" r="114" fill="none" stroke="{p["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="184" r="22" fill="{p["bg_dark"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <!-- Pointer triangle at top -->
      <polygon points="400,86 382,48 418,48" fill="{p["accent"]}"/>
      <!-- Left low anchor & Right high anchor gauges -->
      <rect x="116" y="302" width="128" height="16" rx="8" fill="{p["shadow"]}"/>
      <rect x="116" y="302" width="32" height="16" rx="8" fill="{p["cream"]}"/>
      <rect x="556" y="302" width="128" height="16" rx="8" fill="{p["shadow"]}"/>
      <rect x="556" y="302" width="104" height="16" rx="8" fill="{p["accent"]}"/>
      <line x1="286" y1="226" x2="180" y2="294" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.5"/>
      <line x1="514" y1="226" x2="620" y2="294" stroke="{p["accent"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.65"/>
    ''')


def s04_loss_aversion(p: dict) -> str:
    """Coin toss over asymmetric loss-heavy balance scale."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Tilted scale beam (loss side weighs much heavier) -->
      <polygon points="400,264 440,356 360,356" fill="{p["cream"]}"/>
      <g transform="rotate(-14 400 248)">
        <line x1="168" y1="248" x2="632" y2="248" stroke="{p["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <!-- Left: heavy loss block -->
        <rect x="174" y="164" width="84" height="84" rx="10" fill="{p["accent"]}"/>
        <!-- Right: lighter gain block (1.5x higher) -->
        <rect x="546" y="182" width="66" height="66" rx="10" fill="{p["cream"]}"/>
      </g>
      <!-- Spinning coin tossed overhead -->
      {halo(400, 96, 52, p["accent"], 0.45, 0.16)}
      <circle cx="400" cy="96" r="28" fill="{p["accent"]}"/>
      <circle cx="400" cy="96" r="18" fill="none" stroke="{p["bg_dark"]}" stroke-width="2.5"/>
    ''')


def s05_planning_fallacy(p: dict) -> str:
    """Short optimistic straight line vs winding 8-year mountain trail."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Background tall winding mountains -->
      <polygon points="154,356 336,162 496,356" fill="{p["shadow"]}"/>
      <polygon points="396,356 592,102 746,356" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2"/>
      <!-- Short straight optimistic dashed line (2 yrs) -->
      <line x1="88" y1="306" x2="292" y2="264" stroke="{p["cream"]}" stroke-width="4" stroke-dasharray="8 8" opacity="0.6"/>
      <circle cx="292" cy="264" r="9" fill="{p["cream"]}" opacity="0.6"/>
      <!-- Actual long winding journey to summit -->
      <path d="M 88 306 Q 214 342 308 214 T 478 268 T 592 108" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="88" cy="306" r="11" fill="{p["cream"]}"/>
      {star4(592, 92, 22, p["accent"])}
    ''')


def s06_remembering_self(p: dict) -> str:
    """Two pain curves framed by peak-and-end memory camera lens."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Sharp-ending curve (short but harsh end) -->
      <path d="M 94 316 Q 168 112 246 112 L 268 112" fill="none" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round" stroke-dasharray="6 6"/>
      <!-- Longer gentle-ending curve (remembered as better) -->
      <path d="M 94 316 Q 204 108 326 116 Q 456 124 662 292" fill="none" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Peak & End highlight rings -->
      {halo(326, 116, 42, p["cream"], 0.6, 0.16)}
      <circle cx="326" cy="116" r="12" fill="{p["cream"]}"/>
      {halo(662, 292, 42, p["accent"], 0.6, 0.16)}
      <circle cx="662" cy="292" r="12" fill="{p["accent"]}"/>
    ''')


def s07_availability(p: dict) -> str:
    """Two figures holding oversized chore bubbles summing far past 100% bar."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- 100% capacity bar below -->
      <rect x="160" y="302" width="480" height="22" rx="11" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="2"/>
      <!-- Two overlapping claimed bars summing past 100% -->
      <rect x="160" y="252" width="322" height="24" rx="12" fill="{p["cream"]}" opacity="0.88"/>
      <rect x="318" y="252" width="322" height="24" rx="12" fill="{p["accent"]}" opacity="0.88"/>
      <!-- Two figures holding glowing chore circles -->
      {figure(240, 116, p["cream"], 0.72)}
      {figure(560, 116, p["accent"], 0.72)}
      <circle cx="350" cy="134" r="56" fill="{p["cream"]}" opacity="0.22" stroke="{p["cream"]}" stroke-width="3"/>
      <circle cx="450" cy="134" r="56" fill="{p["accent"]}" opacity="0.25" stroke="{p["accent"]}" stroke-width="3"/>
    ''')


def s08_linda(p: dict) -> str:
    """Large probability circle containing smaller glowing overlap lens (Linda fallacy)."""
    return wrap_svg(f'''
      <circle cx="326" cy="224" r="134" fill="{p["cream"]}" fill-opacity="0.16" stroke="{p["cream"]}" stroke-width="4"/>
      <circle cx="484" cy="224" r="134" fill="{p["muted"]}" fill-opacity="0.18" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="7 6"/>
      <!-- Tiny highlighted overlap lens (strictly smaller than left circle!) -->
      {halo(405, 224, 62, p["accent"], 0.6, 0.22)}
      <path d="M 405 116 A 134 134 0 0 1 405 332 A 134 134 0 0 1 405 116 Z" fill="{p["accent"]}"/>
      <circle cx="405" cy="224" r="14" fill="{p["cream"]}"/>
    ''')


def s09_regression(p: dict) -> str:
    """Flight trajectories converging back toward central mean runway line."""
    return wrap_svg(f'''
      <!-- Central mean runway line -->
      <rect x="64" y="218" width="672" height="14" rx="7" fill="{p["shadow"]}"/>
      <line x1="64" y1="225" x2="736" y2="225" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="14 10"/>
      <!-- High outlier curving down to mean -->
      <path d="M 104 88 Q 272 98 400 225 T 692 225" fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="104" cy="88" r="14" fill="{p["cream"]}"/>
      <!-- Low outlier curving up to mean -->
      <path d="M 104 358 Q 272 346 400 225 T 692 225" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="104" cy="358" r="14" fill="{p["accent"]}"/>
      <!-- Equilibrium jet/arrow target on runway -->
      {halo(692, 225, 42, p["accent"], 0.55, 0.18)}
      <polygon points="718,225 676,204 676,246" fill="{p["accent"]}"/>
    ''')


def s10_halo(p: dict) -> str:
    """Exam stack tinted by page-1 halo vs clean independent row grading."""
    return wrap_svg(f'''
      {floor_band(p, 370)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Halo spilling across all 3 answers -->
      {halo(200, 128, 72, p["accent"], 0.55, 0.22)}
      <rect x="116" y="102" width="168" height="44" rx="8" fill="{p["accent"]}"/>
      <rect x="116" y="162" width="168" height="44" rx="8" fill="{p["accent"]}" opacity="0.55"/>
      <rect x="116" y="222" width="168" height="44" rx="8" fill="{p["accent"]}" opacity="0.32"/>
      <!-- RIGHT: Independent fair grading rows -->
      <rect x="516" y="102" width="168" height="44" rx="8" fill="{p["cream"]}"/>
      {checkmark(658, 124, 12, p["accent"], p["cream"])}
      <rect x="516" y="162" width="168" height="44" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
      <rect x="516" y="222" width="168" height="44" rx="8" fill="{p["cream"]}" opacity="0.88"/>
      {checkmark(658, 244, 12, p["accent"], p["cream"])}
    ''')


def s11_framing(p: dict) -> str:
    """Twin medical clipboards showing the exact same 90/10 split framed oppositely."""
    def dot_grid(x0, y0, bright_count, bright_col, dark_col):
        out = []
        for i in range(20):
            cx = x0 + (i % 5) * 26
            cy = y0 + (i // 5) * 26
            col = bright_col if i < bright_count else dark_col
            out.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{col}"/>')
        return "".join(out)

    return wrap_svg(f'''
      {floor_band(p, 370)}
      <!-- Left clipboard: 90% live (positive bright frame) -->
      <g transform="translate(148, 92)">
        <rect x="0" y="0" width="186" height="248" rx="14" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <rect x="58" y="-12" width="70" height="24" rx="6" fill="{p["cream"]}"/>
        {dot_grid(41, 74, 18, p["cream"], p["accent"])}
      </g>
      <!-- Equals sign -->
      <line x1="376" y1="204" x2="424" y2="204" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="376" y1="226" x2="424" y2="226" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Right clipboard: 10% die (alarm accent frame) -->
      <g transform="translate(466, 92)">
        <rect x="0" y="0" width="186" height="248" rx="14" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="4"/>
        <rect x="58" y="-12" width="70" height="24" rx="6" fill="{p["accent"]}"/>
        {dot_grid(41, 74, 2, p["accent"], p["muted"])}
      </g>
    ''')


def s12_broad_frame(p: dict) -> str:
    """Single risky coin/die on left vs smooth upward curve of 100 repeated plays on right."""
    bars = "".join(
        f'<rect x="{354 + i * 38}" y="{326 - (40 + i * 24)}" width="24" height="{40 + i * 24}" rx="4" fill="{p["accent"] if i >= 6 else p["cream"]}" opacity="{0.35 + i * 0.065:.2f}"/>'
        for i in range(10)
    )
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Left: single anxious die -->
      <rect x="120" y="198" width="96" height="96" rx="18" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
      <circle cx="148" cy="226" r="7" fill="{p["cream"]}"/>
      <circle cx="188" cy="266" r="7" fill="{p["accent"]}"/>
      <line x1="256" y1="108" x2="256" y2="334" stroke="{p["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.24"/>
      <!-- Right: rising repeated compounding certainty -->
      {bars}
      <path d="M 354 294 Q 540 232 710 74" fill="none" stroke="{p["accent"]}" stroke-width="5"/>
      <circle cx="710" cy="74" r="10" fill="{p["cream"]}"/>
    ''')


def s13_premortem(p: dict) -> str:
    """Boardroom crystal ball looking ahead revealing hidden cracks early."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Crystal ball pedestal -->
      <polygon points="338,366 462,366 436,306 364,306" fill="{p["cream"]}"/>
      <!-- Glowing sphere -->
      {halo(400, 198, 128, p["accent"], 0.45, 0.14)}
      <circle cx="400" cy="198" r="106" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
      <!-- Internal fault cracks spotted ahead of time -->
      <polyline points="354,142 396,192 372,248" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
      <polyline points="396,192 446,214 468,262" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
      <!-- Calm warning shield dots on sides -->
      <circle cx="210" cy="198" r="12" fill="{p["cream"]}" opacity="0.5"/>
      <circle cx="590" cy="198" r="12" fill="{p["accent"]}"/>
      <line x1="230" y1="198" x2="286" y2="198" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.4"/>
      <line x1="514" y1="198" x2="570" y2="198" stroke="{p["accent"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.65"/>
    ''')


def s14_firefighter(p: dict) -> str:
    """Firefighter sensing glowing heat waves beneath cracking floor beams."""
    return wrap_svg(f'''
      <!-- Intense hidden fire glow underneath floorboards -->
      <ellipse cx="400" cy="368" rx="220" ry="74" fill="{p["accent"]}" opacity="0.34"/>
      <!-- Floor beam splitting right beneath firefighter -->
      <rect x="86" y="294" width="298" height="22" fill="{p["cream"]}"/>
      <rect x="416" y="294" width="298" height="22" fill="{p["cream"]}"/>
      <!-- Rising heat wave chevrons -->
      <path d="M 326 392 Q 348 348 326 322" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 400 398 Q 422 346 400 318" fill="none" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 474 392 Q 452 348 474 322" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Firefighter silhouette stepping safely back to left -->
      {figure(226, 128, p["cream"], 0.9)}
      <!-- Helmet brim accent -->
      <path d="M 200 124 A 26 24 0 0 1 252 124 Z" fill="{p["accent"]}"/>
      <line x1="190" y1="124" x2="262" y2="124" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Alert spark above cracked gap -->
      {halo(400, 194, 42, p["accent"], 0.6, 0.2)}
      <line x1="400" y1="176" x2="400" y2="198" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="400" cy="212" r="4" fill="{p["cream"]}"/>
    ''')


SCENES = [
    s01_bat_ball, s02_wysiati, s03_anchor, s04_loss_aversion, s05_planning_fallacy,
    s06_remembering_self, s07_availability, s08_linda, s09_regression, s10_halo,
    s11_framing, s12_broad_frame, s13_premortem, s14_firefighter,
]
