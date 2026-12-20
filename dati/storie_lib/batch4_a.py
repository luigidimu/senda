import math
from .base import derive_palette, wrap_svg, floor_band, split_divider, halo, figure, gear, jar, checkmark, star4


# ---------------------------------------------------------------------------
# BOOK 4: TED Talks (Chris Anderson) — 9 scenes
# ---------------------------------------------------------------------------

def _s004_01(pal: dict) -> str:
    """Richard Turere's blinking lion lights protecting the cattle enclosure."""
    p = pal
    bulbs = []
    for i, bx in enumerate([210, 275, 340, 405, 470]):
        by = 248 + (i % 2) * 8
        bulbs.append(
            f'<line x1="{bx}" y1="366" x2="{bx}" y2="{by}" stroke="{p["cream"]}" stroke-width="4" opacity="0.72"/>'
            f'{halo(bx, by, 26 + (i % 2) * 8, p["accent"], 0.45, 0.2)}'
            f'<circle cx="{bx}" cy="{by}" r="7" fill="{p["cream"]}"/>'
        )
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Subtle stage spotlight arc from above -->
      <polygon points="340,34 460,34 620,366 180,366" fill="{p["cream"]}" opacity="0.06"/>
      <!-- Night stars -->
      {star4(130, 82, 8, p["cream"])}
      {star4(662, 74, 10, p["accent"])}
      {star4(520, 108, 6, p["cream"])}
      {star4(260, 120, 6, p["soft"])}
      <!-- Fence rails -->
      <line x1="170" y1="292" x2="500" y2="292" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="170" y1="330" x2="500" y2="330" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Safe minimalist cow silhouette inside fence -->
      <g transform="translate(275, 314)" opacity="0.92">
        <rect x="0" y="0" width="66" height="32" rx="12" fill="{p["cream"]}"/>
        <rect x="52" y="-12" width="24" height="20" rx="7" fill="{p["cream"]}"/>
        <rect x="8" y="28" width="9" height="24" rx="3" fill="{p["cream"]}"/>
        <rect x="22" y="28" width="9" height="24" rx="3" fill="{p["cream"]}"/>
        <rect x="40" y="28" width="9" height="24" rx="3" fill="{p["cream"]}"/>
        <rect x="54" y="28" width="9" height="24" rx="3" fill="{p["cream"]}"/>
        <path d="M 0 6 Q -14 14 -10 28" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Blinking lion-light posts -->
      {"".join(bulbs)}
      <!-- Retreating lion silhouette in shadow on right -->
      <g transform="translate(595, 298)" opacity="0.72">
        <circle cx="0" cy="0" r="24" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
        <circle cx="-4" cy="-2" r="14" fill="{p["bg_dark"]}"/>
        <ellipse cx="44" cy="18" rx="38" ry="18" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
        <rect x="16" y="30" width="10" height="36" rx="4" fill="{p["shadow"]}"/>
        <rect x="34" y="32" width="10" height="34" rx="4" fill="{p["shadow"]}"/>
        <rect x="58" y="30" width="10" height="36" rx="4" fill="{p["shadow"]}"/>
        <path d="M 80 18 Q 108 6 116 28" fill="none" stroke="{p["muted"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Dotted retreat arrows -->
      <line x1="654" y1="242" x2="720" y2="242" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <polygon points="732,242 712,232 712,252" fill="{p["muted"]}"/>
    ''')


def _s004_02(pal: dict) -> str:
    """Chaotic deck of slides distilled by one golden throughline into a bike card."""
    p = pal
    clutter = []
    coords = [(88, 128, -14), (144, 96, 8), (118, 212, 11), (186, 174, -9), (96, 286, -6), (168, 266, 14), (218, 126, 6), (222, 232, -12)]
    for cx, cy, rot in coords:
        clutter.append(
            f'<g transform="translate({cx},{cy}) rotate({rot})" opacity="0.62">'
            f'<rect x="-42" y="-26" width="84" height="52" rx="6" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2"/>'
            f'<line x1="-26" y1="-8" x2="26" y2="-8" stroke="{p["muted"]}" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="-26" y1="8" x2="10" y2="8" stroke="{p["muted"]}" stroke-width="3" stroke-linecap="round"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(p, 382)}
      <!-- Scattered deck on left -->
      {"".join(clutter)}
      <!-- Single luminous golden throughline thread weaving through needle eye -->
      <path d="M 60 225 C 190 340 270 110 388 225 C 450 284 495 225 536 225" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Minimalist needle ring -->
      {halo(388, 225, 48, p["accent"], 0.55, 0.16)}
      <ellipse cx="388" cy="225" rx="14" ry="38" fill="none" stroke="{p["cream"]}" stroke-width="5"/>
      <!-- Crisp single winning card on right with minimalist bicycle -->
      <g transform="translate(534, 128)">
        {halo(96, 98, 118, p["accent"], 0.4, 0.14)}
        <rect x="0" y="0" width="192" height="196" rx="16" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <!-- Minimalist bicycle icon -->
        <circle cx="58" cy="116" r="24" fill="none" stroke="{p["accent"]}" stroke-width="5"/>
        <circle cx="134" cy="116" r="24" fill="none" stroke="{p["accent"]}" stroke-width="5"/>
        <polyline points="58,116 88,78 122,78 134,116" fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
        <line x1="88" y1="78" x2="96" y2="116" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="58" y1="116" x2="96" y2="116" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="78" y1="72" x2="96" y2="72" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Clean summary bar below bike -->
        <rect x="44" y="158" width="104" height="10" rx="5" fill="{p["cream"]}" opacity="0.85"/>
        {checkmark(168, 26, 18, p["accent"], p["cream"])}
      </g>
    ''')


def _s004_03(pal: dict) -> str:
    """Technical jargon cloud vs familiar waiter carrying domed plate from kitchen."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 368)}
      {split_divider(p, 354, True)}
      <!-- LEFT: Tangled server/API jargon boxes -->
      <g transform="translate(64, 102)" opacity="0.72">
        <rect x="16" y="20" width="90" height="58" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="148" y="26" width="90" height="58" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="78" y="138" width="98" height="58" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <path d="M 106 49 C 130 10 130 90 148 55" fill="none" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <path d="M 60 78 C 40 128 70 156 78 166" fill="none" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <path d="M 192 84 C 210 130 184 156 176 166" fill="none" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <!-- Crossed-out fog lines -->
        <line x1="34" y1="42" x2="86" y2="42" stroke="{p["cream"]}" stroke-width="4" opacity="0.3"/>
        <line x1="34" y1="56" x2="72" y2="56" stroke="{p["cream"]}" stroke-width="4" opacity="0.3"/>
        <line x1="166" y1="48" x2="216" y2="48" stroke="{p["cream"]}" stroke-width="4" opacity="0.3"/>
        <line x1="98" y1="166" x2="154" y2="166" stroke="{p["cream"]}" stroke-width="4" opacity="0.3"/>
      </g>
      <!-- RIGHT: Familiar waiter carrying domed cloche between diner & kitchen -->
      <g transform="translate(382, 86)">
        <!-- Kitchen pass window on far right -->
        <rect x="276" y="74" width="84" height="106" rx="10" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="3"/>
        <rect x="268" y="176" width="100" height="14" rx="4" fill="{p["cream"]}" opacity="0.88"/>
        <!-- Seated diner table on left -->
        <rect x="16" y="198" width="96" height="12" rx="4" fill="{p["cream"]}" opacity="0.88"/>
        <rect x="58" y="210" width="12" height="72" fill="{p["shadow"]}"/>
        <circle cx="48" cy="146" r="18" fill="{p["cream"]}"/>
        <path d="M 28 198 Q 48 168 68 198 Z" fill="{p["cream"]}"/>
        <!-- Center waiter silhouette holding glowing cloche tray -->
        {halo(196, 132, 88, p["accent"], 0.42, 0.14)}
        {figure(196, 98, p["cream"], 0.86)}
        <!-- Elevated silver tray & domed cloche -->
        <rect x="148" y="142" width="96" height="8" rx="4" fill="{p["accent"]}"/>
        <path d="M 156 142 A 40 40 0 0 1 236 142 Z" fill="{p["accent"]}"/>
        <circle cx="196" cy="96" r="6" fill="{p["cream"]}"/>
        <!-- Smooth back-and-forth flow arcs -->
        <path d="M 88 122 Q 196 34 294 94" fill="none" stroke="{p["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
        <path d="M 294 206 Q 196 266 106 218" fill="none" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.65"/>
      </g>
    ''')


def _s004_04(pal: dict) -> str:
    """Bryan Stevenson: grandmother holding his hand warmly before talking justice."""
    p = pal
    return wrap_svg(f'''
      <!-- Faint classical courthouse pillars in far backdrop -->
      <g opacity="0.16">
        <polygon points="150,118 400,52 650,118" fill="{p["cream"]}"/>
        <rect x="180" y="128" width="32" height="236" fill="{p["cream"]}"/>
        <rect x="274" y="128" width="32" height="236" fill="{p["cream"]}"/>
        <rect x="494" y="128" width="32" height="236" fill="{p["cream"]}"/>
        <rect x="588" y="128" width="32" height="236" fill="{p["cream"]}"/>
      </g>
      {floor_band(p, 366)}
      <!-- Warm central human vignette circle -->
      {halo(400, 224, 152, p["accent"], 0.45, 0.14)}
      <circle cx="400" cy="224" r="118" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="3"/>
      <!-- Large protective hand curving gently around smaller hand -->
      <path d="M 304 268 C 304 202 350 172 396 184 C 424 191 446 214 452 246 L 446 310 L 320 310 Z"
            fill="{p["cream"]}" opacity="0.92"/>
      <path d="M 358 296 C 358 242 384 218 418 222 C 452 226 472 252 466 296 Z"
            fill="{p["accent"]}"/>
      <!-- Gentle glowing heart above the linked hands -->
      <path d="M 400 170 C 374 150 370 124 390 120 C 398 118 400 124 400 130 C 400 124 402 118 410 120 C 430 124 426 150 400 170 Z"
            fill="{p["accent"]}"/>
      <!-- Floating warm sparks -->
      {star4(328, 126, 10, p["cream"])}
      {star4(474, 134, 9, p["accent"])}
      {star4(400, 86, 12, p["cream"])}
    ''')


def _s004_05(pal: dict) -> str:
    """No selling on stage: ignored pitch slides vs honest mistakes drawing a queue."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Sales pitch podium with price tags & audience checking phones -->
      <g transform="translate(86, 84)" opacity="0.72">
        <rect x="64" y="138" width="96" height="142" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <circle cx="112" cy="84" r="22" fill="{p["muted"]}"/>
        <!-- Floating megaphone/tag icon -->
        <polygon points="154,68 202,48 202,102 154,82" fill="{p["muted"]}"/>
        <rect x="208" y="64" width="38" height="22" rx="4" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
        <!-- Audience members staring down at tiny glowing phone screens -->
        <circle cx="48" cy="242" r="14" fill="{p["muted"]}"/>
        <rect x="38" y="256" width="20" height="24" rx="4" fill="{p["cream"]}" opacity="0.45"/>
        <circle cx="196" cy="242" r="14" fill="{p["muted"]}"/>
        <rect x="186" y="256" width="20" height="24" rx="4" fill="{p["cream"]}" opacity="0.45"/>
      </g>
      <!-- RIGHT: Honest speaker sharing 3 flawed blocks + admiring queue -->
      <g transform="translate(446, 82)">
        {halo(102, 108, 92, p["accent"], 0.42, 0.14)}
        {figure(102, 92, p["cream"], 0.88)}
        <!-- Three honest cracked/puzzle blocks floating beside speaker -->
        <rect x="172" y="68" width="38" height="38" rx="7" fill="{p["accent"]}" transform="rotate(-8 191 87)"/>
        <rect x="220" y="96" width="38" height="38" rx="7" fill="{p["cream"]}" transform="rotate(10 239 115)"/>
        <rect x="182" y="132" width="38" height="38" rx="7" fill="{p["accent_soft"]}" stroke="{p["cream"]}" stroke-width="2.5"/>
        <!-- Magnetized queue of people walking eagerly toward speaker -->
        {figure(230, 198, p["cream"], 0.56)}
        {figure(276, 198, p["accent"], 0.56)}
        {figure(316, 198, p["cream"], 0.48, 0.78)}
      </g>
    ''')


def _s004_06(pal: dict) -> str:
    """Rehearse out loud: silent tangled train reading vs 3 rhythmic spoken waves."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Top-left: quiet train window silhouette & overloaded timer -->
      <g transform="translate(76, 82)" opacity="0.68">
        <rect x="0" y="0" width="218" height="148" rx="16" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="24" y="24" width="170" height="72" rx="10" fill="{p["bg_dark"]}"/>
        <!-- Jagged tangled silent inner line -->
        <polyline points="36,78 58,42 74,84 96,38 112,82 136,46 156,78 182,40"
                  fill="none" stroke="{p["muted"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <circle cx="110" cy="126" r="10" fill="none" stroke="{p["muted"]}" stroke-width="2.5"/>
        <line x1="110" y1="126" x2="110" y2="119" stroke="{p["muted"]}" stroke-width="2.5"/>
      </g>
      <!-- Arrow transitioning to spoken rehearsal -->
      <line x1="316" y1="156" x2="368" y2="156" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="380,156 360,145 360,167" fill="{p["accent"]}"/>
      <!-- Right: speaker projecting three crisp harmonic sound waves to listener -->
      {halo(576, 212, 134, p["accent"], 0.35, 0.12)}
      {figure(434, 152, p["cream"], 0.92)}
      {figure(700, 152, p["accent"], 0.88)}
      <!-- Three smooth rhythmic rehearsal wave arcs -->
      <path d="M 488 158 Q 512 126 512 158 Q 512 190 488 158" fill="none" stroke="{p["accent"]}" stroke-width="0"/>
      <path d="M 498 116 A 56 56 0 0 1 498 200" fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 532 96 A 84 84 0 0 1 532 220" fill="none" stroke="{p["accent"]}" stroke-width="5.5" stroke-linecap="round"/>
      <path d="M 566 76 A 112 112 0 0 1 566 240" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
      <!-- Bottom 3 rehearsal rhythm pills with checkmarks -->
      {checkmark(224, 318, 22, p["accent"], p["cream"])}
      {checkmark(324, 318, 22, p["accent"], p["cream"])}
      {checkmark(424, 318, 22, p["accent"], p["cream"])}
      <line x1="252" y1="318" x2="296" y2="318" stroke="{p["cream"]}" stroke-width="3" opacity="0.4"/>
      <line x1="352" y1="318" x2="396" y2="318" stroke="{p["cream"]}" stroke-width="3" opacity="0.4"/>
    ''')


def _s004_07(pal: dict) -> str:
    """Slides as backdrop, not script: cramped gray wall vs one crisp luminous image."""
    p = pal
    bars = "".join(
        f'<line x1="78" y1="{y}" x2="{296 - (y % 3) * 24}" y2="{y}" stroke="{p["muted"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>'
        for y in range(106, 266, 18)
    )
    return wrap_svg(f'''
      {floor_band(p, 372)}
      {split_divider(p, 378, True)}
      <!-- LEFT: Wall of dense tiny lines, speaker turned away -->
      <rect x="58" y="82" width="268" height="202" rx="10" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      {bars}
      <!-- Speaker facing backward toward wall -->
      <circle cx="192" cy="306" r="20" fill="{p["muted"]}"/>
      <path d="M 164 372 L 164 342 A 28 28 0 0 1 220 342 L 220 372 Z" fill="{p["muted"]}"/>
      <!-- RIGHT: Single clean stunning mountain/sun slide frame -->
      <g transform="translate(426, 78)">
        {halo(156, 102, 134, p["accent"], 0.36, 0.12)}
        <rect x="0" y="0" width="312" height="204" rx="12" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <circle cx="222" cy="70" r="34" fill="{p["accent"]}"/>
        <polygon points="18,200 112,86 196,200" fill="{p["cream"]}" opacity="0.9"/>
        <polygon points="124,200 206,108 294,200" fill="{p["accent_soft"]}" opacity="0.88"/>
      </g>
      <!-- Speaker facing forward toward audience, lit warmly -->
      <circle cx="582" cy="306" r="20" fill="{p["cream"]}"/>
      <path d="M 554 372 L 554 342 A 28 28 0 0 1 610 342 L 610 372 Z" fill="{p["cream"]}"/>
      <!-- Glowing dot eyes representing captivated audience -->
      <circle cx="486" cy="348" r="7" fill="{p["accent"]}"/>
      <circle cx="520" cy="356" r="7" fill="{p["cream"]}" opacity="0.8"/>
      <circle cx="644" cy="356" r="7" fill="{p["cream"]}" opacity="0.8"/>
      <circle cx="678" cy="348" r="7" fill="{p["accent"]}"/>
    ''')


def _s004_08(pal: dict) -> str:
    """Talk like to a friend in front row: warm spotlight coffee conversation beam."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 368)}
      <!-- Dim stiff lectern abandoned on far left edge -->
      <g transform="translate(88, 224)" opacity="0.34">
        <rect x="0" y="0" width="56" height="144" rx="4" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
        <polygon points="-14,0 70,0 56,22 0,22" fill="{p["muted"]}"/>
      </g>
      <!-- Warm focused spotlight beam connecting speaker directly to front-row friend -->
      <polygon points="210,120 350,34 646,368 416,368" fill="{p["accent"]}" opacity="0.11"/>
      <polygon points="236,154 584,196 584,316 236,274" fill="{p["cream"]}" opacity="0.08"/>
      <!-- Speaker warm and relaxed -->
      {figure(272, 134, p["cream"], 0.94)}
      <!-- Glowing intimate bridge arc between speaker and single front-row friend -->
      <path d="M 314 148 Q 430 98 544 166" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="7 7"/>
      {halo(432, 232, 62, p["accent"], 0.48, 0.18)}
      <!-- Steaming coffee cup floating warmly as metaphor -->
      <path d="M 404 218 L 460 218 L 453 258 Q 450 266 440 266 L 424 266 Q 414 266 411 258 Z" fill="{p["cream"]}"/>
      <path d="M 458 226 Q 478 226 478 239 Q 478 252 456 252" fill="none" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 424 202 Q 418 188 426 176" fill="none" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 442 204 Q 436 190 444 178" fill="none" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Front-row friend silhouette glowing warmly -->
      {figure(582, 156, p["accent"], 0.92)}
      <!-- Subtle dimmed crowd behind friend -->
      <circle cx="672" cy="192" r="18" fill="{p["muted"]}" opacity="0.28"/>
      <circle cx="716" cy="214" r="16" fill="{p["muted"]}" opacity="0.2"/>
    ''')


def _s004_09(pal: dict) -> str:
    """Close with a finale that launches the idea upward into an enduring glow."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 378)}
      <!-- Left: dim drooping trail (weak fizzled ending) -->
      <g opacity="0.45">
        <path d="M 96 292 Q 164 292 184 352" fill="none" stroke="{p["muted"]}" stroke-width="4" stroke-dasharray="6 7"/>
        <circle cx="192" cy="364" r="7" fill="{p["muted"]}"/>
      </g>
      <!-- Center stage circle -->
      <ellipse cx="320" cy="378" rx="92" ry="14" fill="{p["accent"]}" opacity="0.4"/>
      <ellipse cx="320" cy="378" rx="54" ry="8" fill="{p["cream"]}" opacity="0.72"/>
      <!-- Bold sweeping launch arc carrying paper plane / spark into the sky -->
      <path d="M 320 364 C 330 238 424 186 588 118" fill="none" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Secondary trailing echo arc -->
      <path d="M 342 368 C 362 262 456 218 608 164" fill="none" stroke="{p["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.48"/>
      <!-- Giant luminous echoing sun/halo destination -->
      {halo(612, 114, 96, p["accent"], 0.45, 0.16)}
      <!-- Sleek soaring paper plane right at apex -->
      <g transform="translate(604, 114) rotate(-24)">
        <polygon points="44,0 -32,-26 -14,0 -32,26" fill="{p["cream"]}"/>
        <line x1="-14" y1="0" x2="44" y2="0" stroke="{p["accent"]}" stroke-width="3"/>
      </g>
      <!-- Celebratory star sparks along launch -->
      {star4(420, 212, 11, p["cream"])}
      {star4(514, 128, 9, p["accent"])}
      {star4(686, 178, 13, p["cream"])}
      {star4(278, 198, 8, p["accent"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 13: L'arte del negoziato (Fisher, Ury, Patton) — 8 scenes
# ---------------------------------------------------------------------------

def _s013_01(pal: dict) -> str:
    """Separate the people from the problem: warm bond ribbon vs isolated problem knot."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 370)}
      <!-- Two people facing each other peacefully on the left/center-left -->
      {figure(176, 152, p["cream"], 0.92)}
      {figure(366, 152, p["cream"], 0.92)}
      <!-- Warm calm curved bond ribbon linking the two people -->
      <path d="M 218 148 Q 271 94 324 148" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      {halo(271, 118, 28, p["accent"], 0.48, 0.16)}
      <circle cx="271" cy="118" r="9" fill="{p["accent"]}"/>
      <!-- Vertical separation guideline -->
      <line x1="448" y1="54" x2="448" y2="352" stroke="{p["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.28"/>
      <!-- Isolated problem tangled knot sitting calmly on a drafting pedestal to the right -->
      <rect x="498" y="294" width="222" height="16" rx="5" fill="{p["cream"]}" opacity="0.86"/>
      <rect x="526" y="310" width="14" height="60" fill="{p["shadow"]}"/>
      <rect x="678" y="310" width="14" height="60" fill="{p["shadow"]}"/>
      <g transform="translate(609, 204)">
        {halo(0, 0, 86, p["accent"], 0.32, 0.1)}
        <circle cx="0" cy="0" r="64" fill="none" stroke="{p["cream"]}" stroke-width="3" opacity="0.72"/>
        <path d="M -32 -14 C -40 -42 26 -42 12 -6 C -4 30 40 24 22 -2 C 6 -28 -28 24 -12 34 C 6 44 38 6 24 -18"
              fill="none" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <!-- Magnifying handle -->
        <line x1="46" y1="46" x2="78" y2="78" stroke="{p["cream"]}" stroke-width="8" stroke-linecap="round"/>
      </g>
    ''')


def _s013_02(pal: dict) -> str:
    """Camp David Sinai peninsula: sovereignty flag + security shield bridged."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Subtle coastal horizon water below -->
      <path d="M 0 326 Q 100 314 200 326 T 400 326 T 600 326 T 800 326 L 800 376 L 0 376 Z" fill="{p["shadow"]}" opacity="0.6"/>
      <!-- Centered triangular Sinai peninsula silhouette -->
      <polygon points="274,104 526,104 400,328" fill="{p["accent_soft"]}" stroke="{p["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- Inner calm demilitarized dotted grid -->
      <line x1="330" y1="184" x2="470" y2="184" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.5"/>
      <line x1="362" y1="242" x2="438" y2="242" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.5"/>
      <!-- Left interest: Sovereignty flag -->
      <g transform="translate(134, 134)">
        {halo(32, 66, 74, p["accent"], 0.4, 0.14)}
        <line x1="16" y1="24" x2="16" y2="178" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M 18 28 L 96 42 L 82 78 L 18 68 Z" fill="{p["accent"]}"/>
        <circle cx="52" cy="54" r="9" fill="{p["cream"]}"/>
      </g>
      <!-- Right interest: Security shield -->
      <g transform="translate(574, 138)">
        {halo(56, 70, 74, p["cream"], 0.35, 0.1)}
        <path d="M 56 18 L 106 38 L 98 104 Q 84 140 56 156 Q 28 140 14 104 L 6 38 Z"
              fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4" stroke-linejoin="round"/>
        {checkmark(56, 84, 24, p["accent"], p["cream"])}
      </g>
      <!-- Shared bridge arch above peninsula -->
      <path d="M 224 118 Q 400 32 576 118" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      {star4(400, 74, 12, p["cream"])}
    ''')


def _s013_03(pal: dict) -> str:
    """Harvard orange parable: sliced waste vs whole peel + whole juice segments."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      {split_divider(p, 356, True)}
      <!-- LEFT: Single orange crudely halved down the middle -->
      <g transform="translate(178, 214)">
        <circle cx="-46" cy="0" r="56" fill="{p["accent"]}" opacity="0.65"/>
        <circle cx="-46" cy="0" r="42" fill="{p["cream"]}" opacity="0.3"/>
        <circle cx="46" cy="0" r="56" fill="{p["accent"]}" opacity="0.65"/>
        <circle cx="46" cy="0" r="42" fill="{p["cream"]}" opacity="0.3"/>
        <!-- Sharp blade line cutting vertically -->
        <line x1="0" y1="-116" x2="0" y2="112" stroke="{p["cream"]}" stroke-width="4" stroke-dasharray="7 6"/>
      </g>
      <!-- RIGHT: Creative win-win — full spiral peel for cake + full juicy segments -->
      <g transform="translate(466, 174)">
        {halo(122, 24, 124, p["accent"], 0.34, 0.12)}
        <!-- Top: coiled golden orange peel ribbon for pastry -->
        <path d="M 24 0 C 24 -52 102 -52 102 0 C 102 36 52 36 52 0 C 52 -18 76 -18 76 0"
              fill="none" stroke="{p["accent"]}" stroke-width="14" stroke-linecap="round"/>
        {checkmark(118, -32, 16, p["accent"], p["cream"])}
        <!-- Bottom: neat fan of whole juicy pulp segments -->
        <g transform="translate(176, 86)">
          <path d="M 0 0 L -54 -22 A 58 58 0 0 1 54 -22 Z" fill="{p["accent"]}"/>
          <path d="M -50 -20 L 0 0 L -18 -54" fill="none" stroke="{p["cream"]}" stroke-width="3"/>
          <path d="M 18 -54 L 0 0 L 50 -20" fill="none" stroke="{p["cream"]}" stroke-width="3"/>
          <rect x="-72" y="10" width="144" height="12" rx="6" fill="{p["cream"]}"/>
          {checkmark(64, -36, 16, p["accent"], p["cream"])}
        </g>
      </g>
    ''')


def _s013_04(pal: dict) -> str:
    """Objective criteria: used car above open neutral pricing book & balanced scale."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Subtle balanced scale beam behind -->
      <line x1="220" y1="98" x2="580" y2="98" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
      <polygon points="400,66 382,98 418,98" fill="{p["accent"]}"/>
      <circle cx="220" cy="98" r="10" fill="{p["cream"]}" opacity="0.72"/>
      <circle cx="580" cy="98" r="10" fill="{p["cream"]}" opacity="0.72"/>
      <!-- Minimalist car silhouette centered -->
      <g transform="translate(274, 128)">
        <path d="M 38 44 L 78 6 L 178 6 L 216 44 L 250 48 Q 262 50 262 66 L 262 84 L 0 84 L 0 60 Q 0 46 18 44 Z"
              fill="{p["cream"]}"/>
        <polygon points="84,16 122,16 122,42 54,42" fill="{p["bg_dark"]}"/>
        <polygon points="132,16 172,16 202,42 132,42" fill="{p["bg_dark"]}"/>
        <circle cx="58" cy="84" r="24" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="5"/>
        <circle cx="204" cy="84" r="24" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="5"/>
      </g>
      <!-- Open neutral reference ledger below -->
      <g transform="translate(292, 248)">
        {halo(108, 62, 96, p["accent"], 0.35, 0.14)}
        <rect x="0" y="0" width="106" height="114" rx="8" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <rect x="110" y="0" width="106" height="114" rx="8" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <line x1="20" y1="30" x2="86" y2="30" stroke="{p["cream"]}" stroke-width="4" opacity="0.7"/>
        <line x1="20" y1="54" x2="86" y2="54" stroke="{p["muted"]}" stroke-width="4"/>
        <line x1="20" y1="78" x2="72" y2="78" stroke="{p["muted"]}" stroke-width="4"/>
        <line x1="130" y1="30" x2="196" y2="30" stroke="{p["accent"]}" stroke-width="5"/>
        <line x1="130" y1="54" x2="196" y2="54" stroke="{p["muted"]}" stroke-width="4"/>
        {checkmark(163, 84, 15, p["accent"], p["cream"])}
      </g>
      <!-- Two calm silhouettes checking the same book together -->
      {figure(154, 200, p["cream"], 0.78)}
      {figure(646, 200, p["accent"], 0.78)}
    ''')


def _s013_05(pal: dict) -> str:
    """Know your BATNA: trapped candidate vs calm candidate with open backup door."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 370)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Trapped figure pinned beneath a heavy hanging weight -->
      <g transform="translate(120, 82)" opacity="0.72">
        <line x1="82" y1="-48" x2="82" y2="48" stroke="{p["muted"]}" stroke-width="4"/>
        <rect x="44" y="48" width="76" height="44" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        {figure(82, 134, p["muted"], 0.8)}
      </g>
      <!-- RIGHT: Serene candidate with glowing open doorway & golden offer card -->
      <g transform="translate(476, 82)">
        <!-- Open glowing doorway behind -->
        <rect x="136" y="40" width="128" height="248" rx="8" fill="{p["accent"]}" opacity="0.24" stroke="{p["accent"]}" stroke-width="3.5"/>
        <polygon points="136,40 218,62 218,288 136,288" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="2.5"/>
        <circle cx="204" cy="176" r="6" fill="{p["accent"]}"/>
        <!-- Calm confident figure holding golden backup card -->
        {figure(76, 130, p["cream"], 0.86)}
        {halo(152, 168, 42, p["accent"], 0.5, 0.2)}
        <rect x="122" y="144" width="62" height="44" rx="8" fill="{p["accent"]}"/>
        <line x1="134" y1="160" x2="172" y2="160" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="134" y1="172" x2="158" y2="172" stroke="{p["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
    ''')


def _s013_06(pal: dict) -> str:
    """Stop bargaining over positions: tug-of-war replaced by phased milestones."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 378)}
      <!-- TOP: Rigid tug-of-war markers pulling opposite ways -->
      <g opacity="0.64">
        <line x1="160" y1="112" x2="640" y2="112" stroke="{p["muted"]}" stroke-width="6" stroke-dasharray="10 6"/>
        <polygon points="132,112 168,94 168,130" fill="{p["muted"]}"/>
        <polygon points="668,112 632,94 632,130" fill="{p["muted"]}"/>
        <circle cx="322" cy="112" r="18" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4"/>
        <circle cx="478" cy="112" r="18" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4"/>
      </g>
      <!-- Divider between approaches -->
      <line x1="120" y1="176" x2="680" y2="176" stroke="{p["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.22"/>
      <!-- BOTTOM: Phased milestone ascending steps delivering smoothly -->
      {halo(400, 286, 152, p["accent"], 0.25, 0.08)}
      <rect x="134" y="302" width="150" height="76" rx="10" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <rect x="325" y="256" width="150" height="122" rx="10" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="3.5"/>
      <rect x="516" y="208" width="150" height="170" rx="10" fill="{p["accent"]}"/>
      <!-- Flowing delivery arc across steps -->
      <path d="M 209 282 Q 300 220 398 238 Q 492 178 591 190" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
      {checkmark(209, 340, 18, p["accent"], p["cream"])}
      {checkmark(400, 314, 18, p["accent"], p["cream"])}
      {checkmark(591, 286, 20, p["cream"], p["accent"])}
    ''')


def _s013_07(pal: dict) -> str:
    """Negotiation jujitsu: sharp aggressive force smoothly deflected by graceful curve."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Sharp rigid fist/arrow thrusting in from left -->
      <path d="M 78 214 L 284 214" stroke="{p["muted"]}" stroke-width="14" stroke-linecap="round"/>
      <polygon points="322,214 268,184 268,244" fill="{p["muted"]}"/>
      <!-- Graceful circular jujitsu arc absorbing & redirecting energy upward -->
      {halo(420, 214, 128, p["accent"], 0.4, 0.14)}
      <path d="M 300 226 C 362 296 488 296 520 202 C 544 132 482 78 424 102"
            fill="none" stroke="{p["accent"]}" stroke-width="12" stroke-linecap="round"/>
      <path d="M 318 202 C 378 258 468 258 492 184"
            fill="none" stroke="{p["cream"]}" stroke-width="3.5" stroke-dasharray="6 7" opacity="0.72"/>
      <!-- Calm open glowing question/curiosity badge where force resolves -->
      <circle cx="628" cy="176" r="66" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
      <path d="M 604 162 A 24 24 0 1 1 642 182 C 632 190 628 196 628 204" fill="none" stroke="{p["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <circle cx="628" cy="220" r="6" fill="{p["accent"]}"/>
      <!-- Small guiding spark -->
      {star4(520, 106, 12, p["cream"])}
    ''')


def _s013_08(pal: dict) -> str:
    """Spot dirty tricks: hidden sneaking rule card caught squarely in overhead spotlight."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Polished agreement table in foreground -->
      <rect x="116" y="246" width="568" height="22" rx="6" fill="{p["cream"]}"/>
      <rect x="166" y="268" width="18" height="108" fill="{p["shadow"]}"/>
      <rect x="616" y="268" width="18" height="108" fill="{p["shadow"]}"/>
      <!-- Agreed contract resting cleanly on left -->
      <rect x="184" y="182" width="124" height="62" rx="6" fill="{p["cream"]}"/>
      {checkmark(284, 212, 16, p["accent"], p["cream"])}
      <line x1="204" y1="204" x2="254" y2="204" stroke="{p["shadow"]}" stroke-width="4" opacity="0.6"/>
      <line x1="204" y1="222" x2="244" y2="222" stroke="{p["shadow"]}" stroke-width="4" opacity="0.4"/>
      <!-- Dramatic overhead spotlight revealing the sneaky extra card -->
      <polygon points="484,34 556,34 656,282 406,282" fill="{p["accent"]}" opacity="0.16"/>
      <circle cx="520" cy="40" r="16" fill="{p["accent"]}"/>
      <!-- Sneaky extra rule card sliding out from shadowy corner -->
      <g transform="translate(534, 198) rotate(-14)">
        <rect x="-56" y="-34" width="112" height="68" rx="8" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="4"/>
        <line x1="-34" y1="-10" x2="34" y2="-10" stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-34" y1="10" x2="12" y2="10" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>
      </g>
      <!-- Clear lens inspection ring around the dirty trick -->
      <circle cx="534" cy="198" r="78" fill="none" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="9 7"/>
      <line x1="590" y1="254" x2="634" y2="298" stroke="{p["cream"]}" stroke-width="7" stroke-linecap="round"/>
    ''')


# ---------------------------------------------------------------------------
# BOOK 24: L'arte di avere ragione (Schopenhauer) — 7 scenes
# ---------------------------------------------------------------------------

def _s024_01(pal: dict) -> str:
    """Being right != winning: neat data pillars vs sharp witty burst stealing the eyes."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Dinner table line -->
      <rect x="116" y="290" width="568" height="16" rx="5" fill="{p["cream"]}" opacity="0.88"/>
      <!-- LEFT: Calm logical data bars -->
      <g transform="translate(154, 134)">
        <rect x="0" y="96" width="32" height="60" rx="4" fill="{p["cream"]}" opacity="0.75"/>
        <rect x="44" y="64" width="32" height="92" rx="4" fill="{p["cream"]}" opacity="0.85"/>
        <rect x="88" y="26" width="32" height="130" rx="4" fill="{p["cream"]}"/>
        <line x1="-10" y1="156" x2="132" y2="156" stroke="{p["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: Flashy witty burst capturing all attention dots -->
      <g transform="translate(546, 174)">
        {halo(0, 0, 118, p["accent"], 0.48, 0.18)}
        <polygon points="0,-78 20,-24 76,-34 32,6 62,56 8,28 -24,74 -20,18 -76,-6 -22,-22" fill="{p["accent"]}"/>
        {star4(0, 0, 26, p["cream"])}
      </g>
      <!-- Crowd attention dots curving sharply away from facts toward the burst -->
      <path d="M 224 334 Q 400 356 546 266" fill="none" stroke="{p["accent"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <circle cx="242" cy="340" r="9" fill="{p["muted"]}"/>
      <circle cx="322" cy="346" r="9" fill="{p["cream"]}" opacity="0.5"/>
      <circle cx="484" cy="338" r="10" fill="{p["accent"]}"/>
      <circle cx="536" cy="332" r="10" fill="{p["cream"]}"/>
      <circle cx="588" cy="338" r="10" fill="{p["accent"]}"/>
    ''')


def _s024_02(pal: dict) -> str:
    """Extension/exaggeration: small night phone warped by giant lens into monster globe."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- LEFT: Small reasonable phone beside crescent moon -->
      <g transform="translate(128, 174)">
        <rect x="0" y="0" width="66" height="114" rx="12" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <circle cx="33" cy="96" r="5" fill="{p["cream"]}"/>
        <path d="M 24 44 A 16 16 0 1 0 42 62 A 12 12 0 1 1 24 44 Z" fill="{p["accent"]}"/>
      </g>
      <!-- Distortion magnifying cone rays -->
      <polygon points="204,174 476,78 476,348 204,288" fill="{p["accent"]}" opacity="0.1"/>
      <line x1="204" y1="174" x2="476" y2="78" stroke="{p["accent"]}" stroke-width="2.5" stroke-dasharray="7 6"/>
      <line x1="204" y1="288" x2="476" y2="348" stroke="{p["accent"]}" stroke-width="2.5" stroke-dasharray="7 6"/>
      <!-- Center warping lens -->
      <ellipse cx="326" cy="216" rx="18" ry="102" fill="{p["cream"]}" opacity="0.18" stroke="{p["cream"]}" stroke-width="3.5"/>
      <!-- RIGHT: Grotesquely exaggerated giant globe behind thick cage bars -->
      <g transform="translate(578, 212)">
        {halo(0, 0, 128, p["accent"], 0.35, 0.14)}
        <circle cx="0" cy="0" r="102" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="5"/>
        <!-- Cage bars over globe -->
        <line x1="-54" y1="-86" x2="-54" y2="86" stroke="{p["cream"]}" stroke-width="5" opacity="0.72"/>
        <line x1="0" y1="-102" x2="0" y2="102" stroke="{p["cream"]}" stroke-width="5" opacity="0.72"/>
        <line x1="54" y1="-86" x2="54" y2="86" stroke="{p["cream"]}" stroke-width="5" opacity="0.72"/>
        <line x1="-98" y1="0" x2="98" y2="0" stroke="{p["accent"]}" stroke-width="4" opacity="0.6"/>
      </g>
    ''')


def _s024_03(pal: dict) -> str:
    """Scattered admissions: three innocent stepping stones leading straight into a trap."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Curved guiding dotted path through 3 innocent check circles -->
      <path d="M 134 252 Q 252 142 356 232 Q 456 304 590 232" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-dasharray="8 8" opacity="0.55"/>
      <!-- Three innocent little stepping-stone checkmarks -->
      {checkmark(142, 248, 28, p["cream"], p["shadow"])}
      {checkmark(276, 178, 28, p["cream"], p["shadow"])}
      {checkmark(410, 250, 28, p["cream"], p["shadow"])}
      <!-- Heavy snapping brass trap closing around final contract on right -->
      <g transform="translate(612, 224)">
        {halo(0, 0, 108, p["accent"], 0.45, 0.16)}
        <!-- Upper jagged jaw -->
        <path d="M -86 -8 A 88 88 0 0 1 86 -8 L 62 -8 L 44 -28 L 22 -8 L 0 -28 L -22 -8 L -44 -28 L -62 -8 Z"
              fill="{p["accent"]}"/>
        <!-- Lower jagged jaw -->
        <path d="M -86 14 A 88 88 0 0 0 86 14 L 62 14 L 44 34 L 22 14 L 0 34 L -22 14 L -44 34 L -62 14 Z"
              fill="{p["accent"]}"/>
        <!-- Rolled contract trapped inside center -->
        <rect x="-32" y="-12" width="64" height="24" rx="10" fill="{p["cream"]}"/>
      </g>
    ''')


def _s024_04(pal: dict) -> str:
    """Make opponent angry: tiny dart triggers exploding steam kettle scattering data cards."""
    p = pal
    cards = [
        (442, 106, -24), (568, 78, 18), (674, 128, 32), (696, 226, -18),
    ]
    floating = "".join(
        f'<g transform="translate({cx},{cy}) rotate({rot})" opacity="0.82">'
        f'<rect x="-28" y="-18" width="56" height="36" rx="5" fill="{p["cream"]}"/>'
        f'<line x1="-16" y1="-4" x2="16" y2="-4" stroke="{p["shadow"]}" stroke-width="4"/>'
        f'<line x1="-16" y1="8" x2="4" y2="8" stroke="{p["shadow"]}" stroke-width="3"/>'
        f'</g>'
        for cx, cy, rot in cards
    )
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Calm provocateur on left flicking a tiny dart -->
      {figure(142, 162, p["cream"], 0.88)}
      <line x1="208" y1="206" x2="366" y2="206" stroke="{p["accent"]}" stroke-width="3" stroke-dasharray="7 6"/>
      <polygon points="392,206 364,196 372,206 364,216" fill="{p["accent"]}"/>
      <!-- Boiling furious kettle/orb on right erupting steam -->
      <g transform="translate(556, 268)">
        {halo(0, -18, 118, p["accent"], 0.42, 0.16)}
        <path d="M -86 106 C -96 4 -48 -56 0 -56 C 48 -56 96 4 86 106 Z" fill="{p["accent"]}"/>
        <circle cx="0" cy="-64" r="16" fill="{p["cream"]}"/>
        <!-- Explosive jagged anger steam bolts above -->
        <polyline points="-14,-84 -32,-124 -8,-118 -26,-162" fill="none" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <polyline points="16,-84 38,-122 14,-116 32,-160" fill="none" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Scattered logical data cards flying out of control -->
      {floating}
    ''')


def _s024_05(pal: dict) -> str:
    """Ad hominem attack: arrow bends sharply off the fair schedule table to hit the person."""
    p = pal
    grid = "".join(
        f'<line x1="158" y1="{y}" x2="438" y2="{y}" stroke="{p["cream"]}" stroke-width="2" opacity="0.45"/>'
        for y in range(124, 240, 28)
    ) + "".join(
        f'<line x1="{x}" y1="100" x2="{x}" y2="236" stroke="{p["cream"]}" stroke-width="2" opacity="0.45"/>'
        for x in range(198, 430, 56)
    )
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Fair schedule table glowing calmly untouched in upper center-left -->
      <rect x="150" y="92" width="296" height="152" rx="12" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      {grid}
      {checkmark(428, 108, 18, p["accent"], p["cream"])}
      <!-- Sharp deflected arrow veering right away from the table to aim at personal frame -->
      <path d="M 116 176 L 146 176 C 210 176 238 302 356 302 L 496 302" fill="none" stroke="{p["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="528,302 486,278 486,326" fill="{p["accent"]}"/>
      <!-- Personal target portrait frame on right -->
      <g transform="translate(612, 232)">
        {halo(0, 0, 96, p["accent"], 0.4, 0.14)}
        <rect x="-72" y="-92" width="144" height="184" rx="12" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="4"/>
        <circle cx="0" cy="-24" r="30" fill="{p["cream"]}"/>
        <path d="M -46 68 A 46 46 0 0 1 46 68 Z" fill="{p["cream"]}"/>
      </g>
    ''')


def _s024_06(pal: dict) -> str:
    """Discuss only with those who listen: warm café curves vs bouncing brick wall."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 368)}
      {split_divider(p, 400, False)}
      <!-- LEFT: Warm café table with interlocking gentle wave ribbons -->
      <g transform="translate(76, 106)">
        {halo(124, 108, 118, p["accent"], 0.36, 0.12)}
        {figure(34, 104, p["cream"], 0.72)}
        {figure(214, 104, p["accent"], 0.72)}
        <!-- Interlocking harmonic curves (dialogue) -->
        <path d="M 70 86 Q 124 30 178 86" fill="none" stroke="{p["accent"]}" stroke-width="5.5" stroke-linecap="round"/>
        <path d="M 178 118 Q 124 174 70 118" fill="none" stroke="{p["cream"]}" stroke-width="5.5" stroke-linecap="round"/>
        <!-- Tiny steaming café cups on table -->
        <rect x="64" y="198" width="120" height="12" rx="4" fill="{p["cream"]}"/>
        <rect x="86" y="178" width="22" height="20" rx="3" fill="{p["cream"]}"/>
        <rect x="140" y="178" width="22" height="20" rx="3" fill="{p["accent"]}"/>
      </g>
      <!-- RIGHT: Heavy brick wall bouncing loud jagged shouts backward -->
      <g transform="translate(464, 106)" opacity="0.82">
        <!-- Solid brick wall -->
        <rect x="184" y="18" width="84" height="244" rx="6" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="184" y1="68" x2="268" y2="68" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="184" y1="118" x2="268" y2="118" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="184" y1="168" x2="268" y2="168" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="184" y1="218" x2="268" y2="218" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="226" y1="18" x2="226" y2="68" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="226" y1="118" x2="226" y2="168" stroke="{p["muted"]}" stroke-width="3"/>
        <!-- Megaphone / bouncing jagged waves -->
        <polygon points="18,128 74,98 74,174 18,144" fill="{p["muted"]}"/>
        <polyline points="86,120 132,96 174,132 132,162 94,148" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-linejoin="round"/>
      </g>
    ''')


def _s024_07(pal: dict) -> str:
    """Appeal to authority: practical lightbulb eclipsed by huge marble pillar & closed tome."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Cast diagonal shadow from the towering pillar onto the tiny bulb -->
      <polygon points="416,84 596,84 188,376 68,376" fill="{p["shadow"]}" opacity="0.62"/>
      <!-- Giant classical marble authority column -->
      <g transform="translate(468, 128)">
        <rect x="-14" y="0" width="168" height="22" rx="4" fill="{p["cream"]}"/>
        <rect x="6" y="22" width="128" height="206" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <line x1="38" y1="22" x2="38" y2="228" stroke="{p["muted"]}" stroke-width="3" opacity="0.6"/>
        <line x1="70" y1="22" x2="70" y2="228" stroke="{p["muted"]}" stroke-width="3" opacity="0.6"/>
        <line x1="102" y1="22" x2="102" y2="228" stroke="{p["muted"]}" stroke-width="3" opacity="0.6"/>
        <rect x="-18" y="228" width="176" height="20" rx="4" fill="{p["cream"]}"/>
        <!-- Giant heavy closed ancient tome perched atop -->
        {halo(70, -48, 86, p["accent"], 0.35, 0.14)}
        <rect x="2" y="-64" width="136" height="64" rx="8" fill="{p["accent"]}"/>
        <rect x="14" y="-52" width="112" height="40" rx="4" fill="{p["shadow"]}" opacity="0.35"/>
        {star4(70, -32, 16, p["cream"])}
      </g>
      <!-- Tiny humble practical lightbulb silenced on far left -->
      <g transform="translate(182, 286)">
        <circle cx="0" cy="0" r="34" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3" opacity="0.72"/>
        <path d="M -12 30 L 12 30 L 10 52 L -10 52 Z" fill="{p["muted"]}"/>
        <path d="M -8 6 Q 0 -18 8 6" fill="none" stroke="{p["cream"]}" stroke-width="3" opacity="0.65"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# BOOK 34: Good Habits, Bad Habits (Wendy Wood) — 9 scenes
# ---------------------------------------------------------------------------

def _s034_01(pal: dict) -> str:
    """Autopilot day: head's thoughts wandering to clouds while gears steer the body."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Thought cloud drifting upward with stars & dreamy squiggle -->
      <path d="M 380 124 Q 350 96 310 92 Q 260 44 202 74 Q 158 76 164 114 Q 186 142 260 132 Q 332 140 380 124 Z"
            fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="2.5" opacity="0.75"/>
      {star4(224, 96, 10, p["cream"])}
      {star4(278, 86, 8, p["accent"])}
      <!-- Floating small device ping icon (Wood's experience-sampling pager) -->
      <rect x="616" y="76" width="52" height="72" rx="10" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="3"/>
      <circle cx="642" cy="112" r="10" fill="{p["accent"]}"/>
      <path d="M 596 92 A 30 30 0 0 0 596 132" fill="none" stroke="{p["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 688 92 A 30 30 0 0 1 688 132" fill="none" stroke="{p["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Central silhouette running smoothly on glowing interlocking autopilot gears -->
      {halo(420, 256, 114, p["accent"], 0.35, 0.12)}
      {gear(348, 304, 52, 40, 10, p["cream"], p["bg_dark"], p["accent"])}
      {gear(446, 316, 38, 29, 8, p["accent"], p["bg_dark"], p["cream"])}
      {gear(514, 286, 30, 22, 8, p["muted"], p["bg_dark"], p["cream"])}
      <!-- Stylized forward-striding upper silhouette -->
      <circle cx="430" cy="164" r="24" fill="{p["cream"]}"/>
      <path d="M 382 252 Q 424 198 464 252 Z" fill="{p["cream"]}"/>
    ''')


def _s034_02(pal: dict) -> str:
    """Willpower is overrated: straining shield vs serene distraction-free room."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 368)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Straining figure shielding against flying donuts & phone pings -->
      <g transform="translate(86, 86)" opacity="0.78">
        {figure(86, 134, p["muted"], 0.85)}
        <!-- Small shield held up against storm -->
        <path d="M 136 122 L 172 132 L 166 190 Q 154 214 136 226 Q 118 214 106 190 L 100 132 Z"
              fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
        <!-- Temptation donuts & ping rectangles raining down -->
        <circle cx="196" cy="54" r="22" fill="none" stroke="{p["accent"]}" stroke-width="11"/>
        <circle cx="242" cy="116" r="18" fill="none" stroke="{p["cream"]}" stroke-width="8" opacity="0.6"/>
        <rect x="196" y="168" width="28" height="44" rx="5" fill="{p["accent"]}"/>
        <circle cx="144" cy="48" r="16" fill="none" stroke="{p["muted"]}" stroke-width="8"/>
      </g>
      <!-- RIGHT: Serene uncluttered desk & open window with sunlight -->
      <g transform="translate(466, 76)">
        {halo(144, 118, 128, p["accent"], 0.36, 0.14)}
        <rect x="64" y="22" width="160" height="148" rx="12" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <line x1="144" y1="22" x2="144" y2="170" stroke="{p["cream"]}" stroke-width="2" opacity="0.35"/>
        <line x1="64" y1="96" x2="224" y2="96" stroke="{p["cream"]}" stroke-width="2" opacity="0.35"/>
        <circle cx="182" cy="60" r="22" fill="{p["accent"]}"/>
        <!-- Minimal tidy desk with single notebook -->
        <rect x="26" y="226" width="236" height="14" rx="4" fill="{p["cream"]}"/>
        <rect x="52" y="240" width="14" height="52" fill="{p["shadow"]}"/>
        <rect x="222" y="240" width="14" height="52" fill="{p["shadow"]}"/>
        <rect x="96" y="206" width="96" height="20" rx="4" fill="{p["accent"]}"/>
        {checkmark(144, 184, 18, p["accent"], p["cream"])}
      </g>
    ''')


def _s034_03(pal: dict) -> str:
    """Friction decides: running shoes aligned directly by open sunrise door."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Cozy minimalist bed silhouette on left -->
      <g transform="translate(76, 266)" opacity="0.72">
        <rect x="0" y="0" width="194" height="100" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="14" y="18" width="54" height="28" rx="10" fill="{p["cream"]}" opacity="0.8"/>
        <rect x="78" y="34" width="102" height="46" rx="8" fill="{p["muted"]}" opacity="0.5"/>
      </g>
      <!-- Smooth golden low-friction runner mat leading straight to open door -->
      <rect x="292" y="350" width="286" height="16" rx="6" fill="{p["accent"]}"/>
      <!-- Pair of crisp ready running shoes sitting right beside the door -->
      <g transform="translate(362, 312)">
        <path d="M 0 38 L 0 12 Q 20 8 34 22 L 74 28 Q 84 30 82 38 Z" fill="{p["cream"]}"/>
        <line x1="22" y1="18" x2="40" y2="22" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <g transform="translate(422, 300)">
        <path d="M 0 38 L 0 12 Q 20 8 34 22 L 74 28 Q 84 30 82 38 Z" fill="{p["accent"]}"/>
        <line x1="22" y1="18" x2="40" y2="22" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Open glowing doorway revealing bright sunrise path -->
      <g transform="translate(556, 78)">
        {halo(88, 138, 118, p["accent"], 0.4, 0.16)}
        <rect x="0" y="0" width="166" height="288" rx="10" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <circle cx="94" cy="148" r="46" fill="{p["accent"]}"/>
        <polygon points="0,288 78,200 166,288" fill="{p["cream"]}" opacity="0.22"/>
      </g>
      <!-- Gentle guiding motion chevron from shoes to sunrise -->
      <polyline points="488,240 520,224 488,208" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    ''')


def _s034_04(pal: dict) -> str:
    """Context triggers habit: dark cinema popcorn eaten vs conference room untouched."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 370)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Dark cinema screen + glowing projector cone + empty eaten popcorn bucket -->
      <g transform="translate(64, 68)">
        <rect x="18" y="0" width="244" height="118" rx="8" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="3"/>
        <polygon points="18,118 262,118 286,256 -6,256" fill="{p["cream"]}" opacity="0.06"/>
        <!-- Striped popcorn bucket overflowing -->
        <g transform="translate(96, 178)">
          <circle cx="18" cy="-4" r="14" fill="{p["cream"]}"/>
          <circle cx="44" cy="-12" r="16" fill="{p["accent"]}"/>
          <circle cx="70" cy="-2" r="14" fill="{p["cream"]}"/>
          <polygon points="0,0 88,0 74,104 14,104" fill="{p["accent"]}"/>
          <line x1="22" y1="0" x2="28" y2="104" stroke="{p["cream"]}" stroke-width="6"/>
          <line x1="44" y1="0" x2="44" y2="104" stroke="{p["cream"]}" stroke-width="6"/>
          <line x1="66" y1="0" x2="60" y2="104" stroke="{p["cream"]}" stroke-width="6"/>
        </g>
        <!-- Circular autopilot trigger arrow around bucket -->
        <path d="M 78 212 A 76 76 0 0 1 206 212" fill="none" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      </g>
      <!-- RIGHT: Bright meeting room table with exact same popcorn bucket untouched -->
      <g transform="translate(458, 68)">
        <!-- Hanging clean office lamp -->
        <line x1="144" y1="-34" x2="144" y2="34" stroke="{p["cream"]}" stroke-width="3"/>
        <path d="M 102 34 L 186 34 L 172 64 L 116 64 Z" fill="{p["cream"]}"/>
        <polygon points="116,64 172,64 254,234 34,234" fill="{p["cream"]}" opacity="0.08"/>
        <!-- Meeting table -->
        <rect x="20" y="234" width="248" height="14" rx="4" fill="{p["cream"]}"/>
        <!-- Untouched striped bucket with pause / stop ring -->
        <g transform="translate(100, 146)" opacity="0.72">
          <polygon points="0,0 88,0 74,88 14,88" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
          <line x1="24" y1="0" x2="30" y2="88" stroke="{p["muted"]}" stroke-width="5"/>
          <line x1="64" y1="0" x2="58" y2="88" stroke="{p["muted"]}" stroke-width="5"/>
        </g>
        {checkmark(224, 152, 22, p["accent"], p["cream"])}
      </g>
    ''')


def _s034_05(pal: dict) -> str:
    """Repeat the same way: erratic scattered path vs steady armchair + tea + book ritual."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 370)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Irregular erratic dots and closed single book -->
      <g transform="translate(76, 100)" opacity="0.65">
        <path d="M 24 188 L 78 66 L 146 154 L 194 42 L 246 174" fill="none" stroke="{p["muted"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
        <circle cx="24" cy="188" r="10" fill="{p["muted"]}"/>
        <circle cx="78" cy="66" r="10" fill="{p["muted"]}"/>
        <circle cx="146" cy="154" r="10" fill="{p["muted"]}"/>
        <circle cx="194" cy="42" r="10" fill="{p["muted"]}"/>
        <!-- Small closed book -->
        <rect x="206" y="186" width="52" height="66" rx="4" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: Consistent cozy armchair + warm tea + open book inside aligned cycle ring -->
      <g transform="translate(466, 86)">
        {halo(134, 134, 128, p["accent"], 0.42, 0.14)}
        <circle cx="134" cy="134" r="104" fill="none" stroke="{p["cream"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.48"/>
        <!-- Minimalist cozy armchair -->
        <rect x="64" y="148" width="140" height="72" rx="14" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <rect x="50" y="176" width="26" height="60" rx="8" fill="{p["accent"]}"/>
        <rect x="192" y="176" width="26" height="60" rx="8" fill="{p["accent"]}"/>
        <rect x="76" y="212" width="116" height="24" rx="6" fill="{p["cream"]}"/>
        <!-- Open book glowing above lap -->
        <path d="M 88 128 Q 111 114 134 128 L 134 166 Q 111 152 88 166 Z" fill="{p["cream"]}"/>
        <path d="M 180 128 Q 157 114 134 128 L 134 166 Q 157 152 180 166 Z" fill="{p["cream"]}"/>
        <!-- Warm tea mug -->
        <rect x="118" y="64" width="32" height="36" rx="5" fill="{p["accent"]}"/>
        <path d="M 128 52 Q 134 40 128 30" fill="none" stroke="{p["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
    ''')


def _s034_06(pal: dict) -> str:
    """Immediate reward: joyful rainy walk powered by headphones & warm golden notes."""
    p = pal
    rain = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 16}" y2="{y + 38}" stroke="{p["muted"]}" stroke-width="2" opacity="0.42" stroke-linecap="round"/>'
        for x, y in [(96, 56), (168, 120), (240, 48), (324, 108), (470, 52), (566, 98), (648, 44), (712, 134), (124, 212), (682, 240)]
    )
    return wrap_svg(f'''
      {floor_band(p, 370)}
      {rain}
      <!-- Subtle golden path glow ahead -->
      <path d="M 380 370 Q 520 342 740 318" fill="none" stroke="{p["accent"]}" stroke-width="10" stroke-linecap="round" opacity="0.72"/>
      <!-- Joyful striding figure wearing glowing oversized headphones -->
      {halo(370, 152, 92, p["accent"], 0.4, 0.14)}
      {figure(370, 152, p["cream"], 0.96)}
      <!-- Headphones arc & glowing earcup -->
      <path d="M 344 154 A 26 26 0 0 1 396 154" fill="none" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <rect x="336" y="146" width="14" height="24" rx="6" fill="{p["accent"]}"/>
      <rect x="390" y="146" width="14" height="24" rx="6" fill="{p["accent"]}"/>
      <!-- Floating warm music notes / sparks drifting brightly ahead -->
      <g transform="translate(492, 138)">
        <circle cx="0" cy="34" r="11" fill="{p["accent"]}"/>
        <circle cx="38" cy="24" r="11" fill="{p["accent"]}"/>
        <line x1="9" y1="34" x2="9" y2="-8" stroke="{p["cream"]}" stroke-width="5"/>
        <line x1="47" y1="24" x2="47" y2="-18" stroke="{p["cream"]}" stroke-width="5"/>
        <line x1="9" y1="-8" x2="47" y2="-18" stroke="{p["cream"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
      {star4(594, 154, 12, p["cream"])}
      {star4(462, 108, 10, p["accent"])}
      {star4(652, 206, 9, p["cream"])}
    ''')


def _s034_07(pal: dict) -> str:
    """The 21-day myth: peeled calendar revealing two very different habit growth curves."""
    p = pal
    dots = "".join(
        f'<rect x="{108 + (i % 7) * 24}" y="{142 + (i // 7) * 24}" width="16" height="16" rx="3" fill="{p["muted"]}" opacity="0.52"/>'
        for i in range(21)
    )
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- LEFT: Mythical 21-square calendar peeling away -->
      <g transform="translate(0, 0)" opacity="0.72">
        <rect x="92" y="102" width="196" height="132" rx="12" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="92" y="102" width="196" height="28" rx="8" fill="{p["muted"]}"/>
        {dots}
        <!-- Diagonal myth strikethrough -->
        <line x1="98" y1="234" x2="282" y2="108" stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Real comparison graph — fast curve (water glass) vs long steady curve (dumbbell) -->
      <g transform="translate(362, 76)">
        <line x1="0" y1="260" x2="366" y2="260" stroke="{p["cream"]}" stroke-width="3" opacity="0.6"/>
        <line x1="0" y1="20" x2="0" y2="260" stroke="{p["cream"]}" stroke-width="3" opacity="0.6"/>
        <!-- Fast habit curve (glass of water) -->
        <path d="M 0 260 C 32 134 62 96 184 92 L 350 92" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Slow deep habit curve (gym) -->
        <path d="M 0 260 C 120 250 184 188 268 128 L 350 96" fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-dasharray="9 7" stroke-linecap="round"/>
        <!-- Water glass icon near fast peak -->
        <polygon points="104,34 134,34 128,72 110,72" fill="{p["accent"]}"/>
        <!-- Minimalist dumbbell icon near long curve -->
        <rect x="292" y="172" width="44" height="8" rx="3" fill="{p["cream"]}"/>
        <rect x="284" y="160" width="12" height="32" rx="4" fill="{p["cream"]}"/>
        <rect x="332" y="160" width="12" height="32" rx="4" fill="{p["cream"]}"/>
        {star4(350, 92, 10, p["accent"])}
      </g>
    ''')


def _s034_08(pal: dict) -> str:
    """Break autopilot by changing one detail: opposite-hand arc interrupting popcorn loop."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Central striped popcorn bucket -->
      <g transform="translate(348, 174)">
        <circle cx="22" cy="-6" r="18" fill="{p["cream"]}"/>
        <circle cx="54" cy="-16" r="20" fill="{p["accent"]}"/>
        <circle cx="84" cy="-4" r="18" fill="{p["cream"]}"/>
        <polygon points="0,0 104,0 88,128 16,128" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <line x1="28" y1="0" x2="36" y2="128" stroke="{p["accent"]}" stroke-width="7"/>
        <line x1="52" y1="0" x2="52" y2="128" stroke="{p["accent"]}" stroke-width="7"/>
        <line x1="76" y1="0" x2="68" y2="128" stroke="{p["accent"]}" stroke-width="7"/>
      </g>
      <!-- Left: Faded habitual straight-hand loop -->
      <path d="M 148 232 Q 240 232 326 206" fill="none" stroke="{p["muted"]}" stroke-width="5" stroke-dasharray="6 8" opacity="0.5"/>
      <circle cx="148" cy="232" r="20" fill="{p["muted"]}" opacity="0.45"/>
      <!-- Right: Bright conscious non-dominant arc snapping attention awake -->
      {halo(576, 166, 68, p["accent"], 0.48, 0.16)}
      <path d="M 656 264 Q 634 114 454 148" fill="none" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="656" cy="264" r="22" fill="{p["accent"]}"/>
      <!-- Crisp glowing pause symbol right above bucket -->
      <circle cx="400" cy="96" r="32" fill="{p["cream"]}"/>
      <rect x="387" y="80" width="9" height="32" rx="3" fill="{p["shadow"]}"/>
      <rect x="404" y="80" width="9" height="32" rx="3" fill="{p["shadow"]}"/>
    ''')


def _s034_09(pal: dict) -> str:
    """Under stress habits take over: storm above vs steady glowing conveyor below."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Stress storm cloud with lightning bolts overhead -->
      <g transform="translate(274, 58)" opacity="0.82">
        <path d="M 46 82 C 12 82 10 34 46 30 C 56 -6 116 -12 138 22 C 178 10 218 38 206 82 Z"
              fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <polyline points="86,86 72,126 96,126 78,168" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
        <polyline points="164,86 150,126 174,126 156,168" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
      </g>
      <!-- Calm armored automated track/conveyor gliding straight forward below -->
      <rect x="92" y="294" width="616" height="54" rx="27" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
      <circle cx="130" cy="321" r="14" fill="{p["accent"]}"/>
      <circle cx="400" cy="321" r="14" fill="{p["accent"]}"/>
      <circle cx="670" cy="321" r="14" fill="{p["accent"]}"/>
      <!-- Healthy habit icons riding safely forward on autopilot track -->
      <g transform="translate(206, 246)">
        <path d="M 0 38 L 0 12 Q 20 8 34 22 L 74 28 Q 84 30 82 38 Z" fill="{p["cream"]}"/>
        <line x1="22" y1="18" x2="40" y2="22" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <g transform="translate(508, 232)">
        <circle cx="24" cy="32" r="24" fill="{p["accent"]}"/>
        <path d="M 24 8 Q 30 -6 42 -2" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="34" cy="4" rx="10" ry="5" transform="rotate(-24 34 4)" fill="{p["cream"]}"/>
      </g>
      <!-- Smooth forward momentum chevrons -->
      <polyline points="354,262 374,248 354,234" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="384,262 404,248 384,234" fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    ''')


# ---------------------------------------------------------------------------
# BOOK 44: Flow (Mihaly Csikszentmihalyi) — 10 scenes
# ---------------------------------------------------------------------------

def _s044_01(pal: dict) -> str:
    """Climber fully absorbed gripping a single glowing golden rock hold."""
    p = pal
    return wrap_svg(f'''
      <!-- Dramatic steep diagonal cliff face -->
      <polygon points="0,450 0,148 274,64 410,220 356,348 456,450" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5"/>
      <!-- Glowing golden handhold high on rock wall -->
      {halo(312, 148, 66, p["accent"], 0.48, 0.2)}
      <circle cx="312" cy="148" r="14" fill="{p["accent"]}"/>
      <!-- Climber silhouette reaching cleanly toward the golden hold -->
      <g transform="translate(362, 174)">
        <circle cx="-18" cy="10" r="18" fill="{p["cream"]}"/>
        <path d="M -32 32 L 16 74 L 4 94 L -40 52 Z" fill="{p["cream"]}"/>
        <!-- Reaching arm -->
        <line x1="-22" y1="36" x2="-48" y2="-22" stroke="{p["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <!-- Bent leg braced on rock -->
        <polyline points="6,82 -26,124 8,162" fill="none" stroke="{p["cream"]}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Tiny faded distractions (clock, house, coin) dissolving far below in mist -->
      <g opacity="0.28">
        <circle cx="628" cy="348" r="24" fill="none" stroke="{p["cream"]}" stroke-width="3"/>
        <line x1="628" y1="348" x2="628" y2="334" stroke="{p["cream"]}" stroke-width="3"/>
        <polygon points="528,376 558,350 588,376" fill="{p["cream"]}"/>
        <rect x="536" y="376" width="44" height="32" fill="{p["cream"]}"/>
        <circle cx="696" cy="378" r="16" fill="{p["muted"]}"/>
      </g>
      {star4(584, 96, 12, p["cream"])}
      {star4(668, 148, 8, p["accent"])}
    ''')


def _s044_02(pal: dict) -> str:
    """Flow channel chart: tennis rally right inside the diagonal challenge-skill corridor."""
    p = pal
    return wrap_svg(f'''
      <!-- Axes -->
      <line x1="128" y1="382" x2="696" y2="382" stroke="{p["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="128" y1="382" x2="128" y2="54" stroke="{p["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Upper-left muted anxiety zone -->
      <polygon points="128,54 446,54 128,274" fill="{p["shadow"]}" opacity="0.58"/>
      <polyline points="178,124 206,96 226,138 256,88 282,126" fill="none" stroke="{p["muted"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- Lower-right muted boredom zone -->
      <polygon points="366,382 696,382 696,170" fill="{p["shadow"]}" opacity="0.48"/>
      <path d="M 488 334 Q 532 320 576 334 T 658 334" fill="none" stroke="{p["muted"]}" stroke-width="3.5"/>
      <!-- Radiant diagonal flow channel -->
      <polygon points="128,382 128,284 522,54 696,54 696,154 274,382" fill="{p["accent"]}" opacity="0.22"/>
      <line x1="128" y1="382" x2="696" y2="54" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="10 8"/>
      <!-- Tennis ball arcing right along the sweet-spot diagonal -->
      {halo(422, 212, 54, p["accent"], 0.45, 0.2)}
      <circle cx="422" cy="212" r="24" fill="{p["cream"]}"/>
      <path d="M 404 196 Q 424 214 406 232" fill="none" stroke="{p["accent"]}" stroke-width="3.5"/>
      <path d="M 440 194 Q 420 212 438 230" fill="none" stroke="{p["accent"]}" stroke-width="3.5"/>
    ''')


def _s044_03(pal: dict) -> str:
    """Clear goals & immediate feedback: foggy inbox distraction vs crisp chessboard move."""
    p = pal
    squares = []
    for r in range(4):
        for c in range(4):
            col = p["cream"] if (r + c) % 2 == 0 else p["shadow"]
            squares.append(f'<rect x="{462 + c * 52}" y="{112 + r * 52}" width="52" height="52" fill="{col}" opacity="0.86"/>')
    return wrap_svg(f'''
      {floor_band(p, 370)}
      {split_divider(p, 384, True)}
      <!-- LEFT: Vague foggy list + distracting mail envelope -->
      <g transform="translate(86, 108)" opacity="0.65">
        <rect x="0" y="0" width="184" height="196" rx="10" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <circle cx="48" cy="64" r="8" fill="{p["muted"]}"/>
        <circle cx="104" cy="96" r="12" fill="{p["muted"]}"/>
        <circle cx="62" cy="144" r="7" fill="{p["muted"]}"/>
        <!-- Distracting email popup -->
        <rect x="116" y="138" width="96" height="62" rx="8" fill="{p["muted"]}"/>
        <polyline points="116,144 164,174 212,144" fill="none" stroke="{p["shadow"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Crisp 4x4 chessboard with immediate glowing golden next move -->
      {halo(566, 216, 134, p["accent"], 0.35, 0.12)}
      <rect x="454" y="104" width="224" height="224" rx="8" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="4"/>
      {"".join(squares)}
      <!-- Chess piece gliding cleanly along bright arc -->
      <circle cx="488" cy="242" r="14" fill="{p["accent"]}" opacity="0.45"/>
      <path d="M 488 242 Q 538 148 592 190" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="592" cy="190" r="16" fill="{p["accent"]}" stroke="{p["cream"]}" stroke-width="3"/>
    ''')


def _s044_04(pal: dict) -> str:
    """Paradox of work: sagging low-energy couch vs vibrant lit focused desk."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 370)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Slumped sofa & dim low-battery flatline -->
      <g transform="translate(82, 178)" opacity="0.68">
        <rect x="0" y="54" width="236" height="86" rx="16" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="0" y="96" width="236" height="44" rx="10" fill="{p["muted"]}" opacity="0.5"/>
        <!-- Low battery bar -->
        <rect x="68" y="-36" width="96" height="42" rx="6" fill="none" stroke="{p["muted"]}" stroke-width="4"/>
        <rect x="164" y="-22" width="10" height="14" rx="2" fill="{p["muted"]}"/>
        <rect x="78" y="-26" width="18" height="22" rx="2" fill="{p["muted"]}"/>
      </g>
      <!-- RIGHT: Focused desk beneath glowing pendant lamp + soaring energy pulse -->
      <g transform="translate(464, 72)">
        <line x1="142" y1="-38" x2="142" y2="34" stroke="{p["cream"]}" stroke-width="3"/>
        <path d="M 96 34 L 188 34 L 172 68 L 112 68 Z" fill="{p["accent"]}"/>
        <polygon points="112,68 172,68 272,248 12,248" fill="{p["accent"]}" opacity="0.14"/>
        <!-- Vibrant rising heartbeat/energy pulse line -->
        <polyline points="42,164 88,164 112,112 138,196 168,84 198,164 246,164"
                  fill="none" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Clean desk -->
        <rect x="24" y="246" width="236" height="14" rx="4" fill="{p["cream"]}"/>
        <rect x="52" y="260" width="14" height="38" fill="{p["shadow"]}"/>
        <rect x="218" y="260" width="14" height="38" fill="{p["shadow"]}"/>
      </g>
    ''')


def _s044_05(pal: dict) -> str:
    """Autotelic craft (Rico Medellín): identical assembly units glowing with personal mastery."""
    p = pal
    units = []
    for i, ux in enumerate([164, 344, 524]):
        is_c = i == 1
        units.append(
            f'<g transform="translate({ux}, 206)">'
            f'{halo(56, 38, 66 if is_c else 48, p["accent"], 0.45 if is_c else 0.28, 0.16 if is_c else 0.08)}'
            f'<rect x="0" y="0" width="112" height="76" rx="12" fill="{p["shadow"]}" stroke="{p["accent"] if is_c else p["cream"]}" stroke-width="{4 if is_c else 3}"/>'
            f'<circle cx="56" cy="38" r="20" fill="{p["accent"] if is_c else p["cream"]}"/>'
            f'{star4(56, 38, 12, p["cream"] if is_c else p["shadow"])}'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Precision rhythmic beat guide arcs hovering overhead -->
      <path d="M 220 144 Q 310 68 400 144 Q 490 68 580 144" fill="none" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="8 7"/>
      {star4(310, 96, 12, p["cream"])}
      {star4(490, 96, 12, p["cream"])}
      <!-- Crisp assembly conveyor belt -->
      <rect x="86" y="294" width="628" height="44" rx="22" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      <circle cx="136" cy="316" r="10" fill="{p["cream"]}" opacity="0.65"/>
      <circle cx="268" cy="316" r="10" fill="{p["accent"]}"/>
      <circle cx="400" cy="316" r="10" fill="{p["cream"]}" opacity="0.65"/>
      <circle cx="532" cy="316" r="10" fill="{p["accent"]}"/>
      <circle cx="664" cy="316" r="10" fill="{p["cream"]}" opacity="0.65"/>
      {"".join(units)}
    ''')


def _s044_06(pal: dict) -> str:
    """Ordering the mind: chaotic worry scribble funneling into calm timer & neat bookshelf."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- LEFT: Chaotic worry tangle -->
      <g transform="translate(184, 212)" opacity="0.78">
        <path d="M -88 -54 C -10 -120 40 -10 -60 10 C -110 22 40 94 20 18 C 0 -58 92 -90 64 26 C 46 92 -38 78 -72 58"
              fill="none" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Calming funnel cone transforming noise into structure -->
      <polygon points="322,128 322,296 426,232 426,192" fill="{p["accent"]}" opacity="0.22"/>
      <line x1="336" y1="212" x2="412" y2="212" stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- RIGHT: Neat calm bookshelf + focused circular timer -->
      <g transform="translate(468, 92)">
        {halo(126, 128, 124, p["accent"], 0.36, 0.12)}
        <!-- Minimalist tidy bookshelf -->
        <rect x="0" y="0" width="234" height="252" rx="12" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <line x1="12" y1="84" x2="222" y2="84" stroke="{p["cream"]}" stroke-width="3"/>
        <line x1="12" y1="168" x2="222" y2="168" stroke="{p["cream"]}" stroke-width="3"/>
        <!-- Neatly aligned book spines -->
        <rect x="28" y="26" width="22" height="58" rx="3" fill="{p["accent"]}"/>
        <rect x="56" y="34" width="18" height="50" rx="3" fill="{p["cream"]}"/>
        <rect x="80" y="22" width="24" height="62" rx="3" fill="{p["accent_soft"]}"/>
        <rect x="110" y="30" width="20" height="54" rx="3" fill="{p["cream"]}" opacity="0.7"/>
        <!-- Round calm timer centered on middle shelf -->
        <circle cx="117" cy="126" r="28" fill="{p["accent"]}"/>
        <line x1="117" y1="126" x2="117" y2="108" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="117" y1="126" x2="132" y2="126" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Warm round bread loaf on bottom shelf -->
        <path d="M 62 246 A 56 38 0 0 1 174 246 Z" fill="{p["cream"]}"/>
      </g>
    ''')


def _s044_07(pal: dict) -> str:
    """Time transforms: expanding ripple clock surrounding a skater's suspended leap."""
    p = pal
    return wrap_svg(f'''
      <!-- Concentric dilated time ripple rings -->
      <circle cx="400" cy="225" r="184" fill="none" stroke="{p["cream"]}" stroke-width="1.5" stroke-dasharray="6 9" opacity="0.22"/>
      <circle cx="400" cy="225" r="142" fill="none" stroke="{p["accent"]}" stroke-width="2.5" opacity="0.38"/>
      {halo(400, 225, 108, p["accent"], 0.45, 0.14)}
      <!-- Subtle clock tick marks around giant ring -->
      <line x1="400" y1="42" x2="400" y2="62" stroke="{p["cream"]}" stroke-width="4"/>
      <line x1="400" y1="388" x2="400" y2="408" stroke="{p["cream"]}" stroke-width="4"/>
      <line x1="217" y1="225" x2="237" y2="225" stroke="{p["cream"]}" stroke-width="4"/>
      <line x1="563" y1="225" x2="583" y2="225" stroke="{p["cream"]}" stroke-width="4"/>
      <!-- Graceful parabolic leap arc showing dilated micro-moments -->
      <path d="M 164 316 Q 400 32 636 316" fill="none" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="7 8"/>
      <!-- Step-by-step ghost spheres soaring over the arc -->
      <circle cx="222" cy="252" r="10" fill="{p["cream"]}" opacity="0.25"/>
      <circle cx="298" cy="186" r="14" fill="{p["cream"]}" opacity="0.45"/>
      <circle cx="400" cy="154" r="24" fill="{p["cream"]}"/>
      <circle cx="502" cy="186" r="14" fill="{p["accent"]}" opacity="0.58"/>
      <circle cx="578" cy="252" r="10" fill="{p["accent"]}" opacity="0.3"/>
      <!-- Sparkling apex crown -->
      {star4(400, 96, 14, p["accent"])}
    ''')


def _s044_08(pal: dict) -> str:
    """Conversation as flow: phones set aside, glowing infinity ribbon linking two friends."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 368)}
      <!-- Two warm figures facing each other across small café table -->
      {figure(184, 152, p["cream"], 0.92)}
      {figure(616, 152, p["cream"], 0.92)}
      <!-- Continuous luminous golden infinity loop linking both minds -->
      {halo(400, 178, 124, p["accent"], 0.34, 0.12)}
      <path d="M 400 178 C 350 112 248 112 248 178 C 248 244 350 244 400 178 C 450 112 552 112 552 178 C 552 244 450 244 400 178 Z"
            fill="none" stroke="{p["accent"]}" stroke-width="11" stroke-linejoin="round"/>
      <!-- Small café table with two steaming cups & face-down silenced phone -->
      <rect x="292" y="294" width="216" height="14" rx="5" fill="{p["cream"]}"/>
      <rect x="332" y="268" width="26" height="26" rx="4" fill="{p["cream"]}"/>
      <rect x="442" y="268" width="26" height="26" rx="4" fill="{p["accent"]}"/>
      <!-- Silenced flat face-down phone lying untouched off to edge -->
      <rect x="380" y="286" width="40" height="8" rx="3" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2"/>
    ''')


def _s044_09(pal: dict) -> str:
    """Trapping flow: glittering slot-machine cage pulling figure in while life outside dims."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Seductive hypnotic concentric funnel cage around central slot machine -->
      <g transform="translate(342, 198)">
        <circle cx="0" cy="0" r="142" fill="none" stroke="{p["accent"]}" stroke-width="2.5" stroke-dasharray="10 8" opacity="0.45"/>
        <circle cx="0" cy="0" r="108" fill="none" stroke="{p["accent"]}" stroke-width="3" opacity="0.55"/>
        <!-- Minimalist slot machine body -->
        <rect x="-78" y="-82" width="156" height="168" rx="16" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="4"/>
        <!-- Three spinning reel windows -->
        <rect x="-56" y="-44" width="32" height="54" rx="5" fill="{p["cream"]}" opacity="0.82"/>
        <rect x="-16" y="-44" width="32" height="54" rx="5" fill="{p["accent"]}"/>
        <rect x="24" y="-44" width="32" height="54" rx="5" fill="{p["cream"]}" opacity="0.82"/>
        <!-- Pulling lever arm -->
        <line x1="78" y1="24" x2="112" y2="-22" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="116" cy="-28" r="12" fill="{p["accent"]}"/>
      </g>
      <!-- Vertical cage bars closing around outside edge -->
      <line x1="564" y1="62" x2="564" y2="376" stroke="{p["muted"]}" stroke-width="4" opacity="0.5"/>
      <!-- Dim wilted plant neglected outside the glass cage -->
      <g transform="translate(658, 376)" opacity="0.45">
        <polygon points="-24,-46 24,-46 18,0 -18,0" fill="{p["muted"]}"/>
        <path d="M 0 -46 Q 4 -98 34 -106" fill="none" stroke="{p["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="32" cy="-94" rx="14" ry="7" transform="rotate(36 32 -94)" fill="{p["muted"]}"/>
      </g>
    ''')


def _s044_10(pal: dict) -> str:
    """Unified autotelic life: scattered conflicting arrows uniting into one bold golden ray."""
    p = pal
    return wrap_svg(f'''
      <!-- Scattered conflicting small arrows pulling apart on left -->
      <g opacity="0.58">
        <line x1="158" y1="224" x2="94" y2="112" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="84,96 106,110 86,120" fill="{p["muted"]}"/>
        <line x1="158" y1="224" x2="88" y2="278" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="74,288 86,266 98,284" fill="{p["muted"]}"/>
        <line x1="158" y1="224" x2="218" y2="322" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="228,338 206,322 226,312" fill="{p["muted"]}"/>
      </g>
      <!-- Converging focal prism -->
      {halo(324, 224, 72, p["accent"], 0.45, 0.16)}
      <polygon points="282,164 366,224 282,284" fill="{p["cream"]}"/>
      <!-- Single powerful unified golden axis piercing straight through 3 life realms -->
      <line x1="366" y1="224" x2="684" y2="224" stroke="{p["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <polygon points="722,224 670,192 670,256" fill="{p["accent"]}"/>
      <!-- Realm 1: Craft/gear -->
      {gear(446, 224, 34, 25, 8, p["cream"], p["bg_dark"], p["accent"])}
      <!-- Realm 2: Heart/relationships -->
      <circle cx="538" cy="224" r="30" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <path d="M 538 238 C 520 226 518 210 530 208 C 535 207 538 212 538 215 C 538 212 541 207 546 208 C 558 210 556 226 538 238 Z" fill="{p["accent"]}"/>
      <!-- Realm 3: Curiosity star -->
      <circle cx="628" cy="224" r="30" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      {star4(628, 224, 18, p["cream"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 112: Ruba come un artista (Austin Kleon) — 7 scenes
# ---------------------------------------------------------------------------

def _s112_01(pal: dict) -> str:
    """Nothing is original: two overlapping vinyl records remixing a dazzling new golden disc."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Two overlapping source vinyl records -->
      <g transform="translate(292, 224)">
        <circle cx="0" cy="0" r="122" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
        <circle cx="0" cy="0" r="96" fill="none" stroke="{p["muted"]}" stroke-width="1.5" opacity="0.5"/>
        <circle cx="0" cy="0" r="70" fill="none" stroke="{p["muted"]}" stroke-width="1.5" opacity="0.5"/>
        <circle cx="0" cy="0" r="32" fill="{p["cream"]}" opacity="0.85"/>
        <circle cx="0" cy="0" r="8" fill="{p["shadow"]}"/>
      </g>
      <g transform="translate(508, 224)">
        <circle cx="0" cy="0" r="122" fill="{p["shadow"]}" stroke="{p["accent_soft"]}" stroke-width="3"/>
        <circle cx="0" cy="0" r="96" fill="none" stroke="{p["muted"]}" stroke-width="1.5" opacity="0.5"/>
        <circle cx="0" cy="0" r="70" fill="none" stroke="{p["muted"]}" stroke-width="1.5" opacity="0.5"/>
        <circle cx="0" cy="0" r="32" fill="{p["accent_soft"]}"/>
        <circle cx="0" cy="0" r="8" fill="{p["shadow"]}"/>
      </g>
      <!-- Brilliant golden remix star blossoming right out of the intersection -->
      {halo(400, 224, 92, p["accent"], 0.55, 0.24)}
      {star4(400, 224, 48, p["accent"])}
      {star4(400, 224, 22, p["cream"])}
      <!-- Playful minimalist tonearm needle hovering down from top right -->
      <line x1="636" y1="68" x2="454" y2="196" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="636" cy="68" r="14" fill="{p["accent"]}"/>
    ''')


def _s112_02(pal: dict) -> str:
    """Influence genealogy tree rising gracefully from deep roots to glowing star canopy."""
    p = pal
    # Branch coordinates
    root = (400, 366)
    mid = [(274, 248), (526, 248)]
    top = [(174, 134), (324, 108), (476, 108), (626, 134)]
    lines = []
    for mx, my in mid:
        lines.append(f'<line x1="{root[0]}" y1="{root[1]}" x2="{mx}" y2="{my}" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>')
    for i, (tx, ty) in enumerate(top):
        mx, my = mid[0] if i < 2 else mid[1]
        lines.append(f'<line x1="{mx}" y1="{my}" x2="{tx}" y2="{ty}" stroke="{p["accent"]}" stroke-width="3.5" stroke-linecap="round"/>')
    nodes = [
        f'<circle cx="{root[0]}" cy="{root[1]}" r="26" fill="{p["accent"]}" stroke="{p["cream"]}" stroke-width="4"/>'
    ]
    for mx, my in mid:
        nodes.append(f'<circle cx="{mx}" cy="{my}" r="22" fill="{p["cream"]}"/>')
    for tx, ty in top:
        nodes.append(f'{halo(tx, ty, 34, p["accent"], 0.42, 0.16)}<circle cx="{tx}" cy="{ty}" r="16" fill="{p["accent"]}"/>{star4(tx, ty, 9, p["cream"])}')
    return wrap_svg(f'''
      {floor_band(p, 386)}
      {"".join(lines)}
      {"".join(nodes)}
      <!-- Tiny decorative canopy stars -->
      {star4(248, 72, 8, p["cream"])}
      {star4(400, 62, 11, p["cream"])}
      {star4(552, 72, 8, p["cream"])}
    ''')


def _s112_03(pal: dict) -> str:
    """Write the book you want to read: open blank book projecting a glowing hero silhouette."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Soft upward projection beam from open book -->
      <polygon points="246,284 554,284 634,64 166,64" fill="{p["accent"]}" opacity="0.12"/>
      <!-- Glowing floating constellation/hero silhouette rising from the pages -->
      {halo(400, 146, 98, p["accent"], 0.44, 0.16)}
      {star4(400, 134, 46, p["cream"])}
      {star4(400, 134, 22, p["accent"])}
      {star4(328, 108, 10, p["accent"])}
      {star4(472, 112, 10, p["accent"])}
      <!-- Radiant open hardcover book resting calmly on lectern -->
      <g transform="translate(232, 276)">
        <path d="M 0 0 Q 84 -32 168 0 L 168 88 Q 84 56 0 88 Z" fill="{p["cream"]}"/>
        <path d="M 336 0 Q 252 -32 168 0 L 168 88 Q 252 56 336 88 Z" fill="{p["cream"]}"/>
        <line x1="168" y1="0" x2="168" y2="88" stroke="{p["accent"]}" stroke-width="5"/>
        <!-- Subtle blank page margin accents -->
        <line x1="36" y1="30" x2="132" y2="30" stroke="{p["shadow"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.28"/>
        <line x1="204" y1="30" x2="300" y2="30" stroke="{p["shadow"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.28"/>
      </g>
    ''')


def _s112_04(pal: dict) -> str:
    """Two desks: tactile analog desk with scissors & paper feeding clean digital laptop desk."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      {split_divider(p, 400, False)}
      <!-- LEFT: Analog messy tactile desk (paper sheets, pen, scissors sparks) -->
      <g transform="translate(76, 102)">
        {halo(130, 128, 124, p["accent"], 0.34, 0.1)}
        <rect x="24" y="34" width="128" height="162" rx="6" fill="{p["cream"]}" transform="rotate(-10 88 115)"/>
        <rect x="92" y="64" width="122" height="148" rx="6" fill="{p["accent_soft"]}" transform="rotate(8 153 138)"/>
        <!-- Organic expressive doodle squiggle on paper -->
        <path d="M 48 112 C 84 62 126 144 166 96" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Minimalist angled scissors -->
        <circle cx="174" cy="202" r="14" fill="none" stroke="{p["shadow"]}" stroke-width="5"/>
        <circle cx="204" cy="216" r="14" fill="none" stroke="{p["shadow"]}" stroke-width="5"/>
        <line x1="184" y1="192" x2="232" y2="144" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Transfer flow arrow connecting analog birth to digital polish -->
      <line x1="362" y1="214" x2="432" y2="214" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="444,214 422,200 422,228" fill="{p["accent"]}"/>
      <!-- RIGHT: Crisp clean digital laptop refining final geometry -->
      <g transform="translate(466, 122)">
        <rect x="18" y="0" width="224" height="146" rx="12" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <rect x="0" y="146" width="260" height="16" rx="6" fill="{p["cream"]}"/>
        <!-- Neat vector grid inside screen -->
        <rect x="44" y="30" width="76" height="44" rx="4" fill="{p["accent"]}"/>
        <rect x="132" y="30" width="84" height="44" rx="4" fill="{p["cream"]}" opacity="0.25"/>
        <rect x="44" y="86" width="172" height="32" rx="4" fill="{p["cream"]}" opacity="0.88"/>
        {checkmark(202, 102, 12, p["accent"], p["cream"])}
      </g>
    ''')


def _s112_05(pal: dict) -> str:
    """Side projects: central blueprint canvas orbited by playful creative mini-satellites."""
    p = pal
    return wrap_svg(f'''
      <!-- Dashed playful orbital rings -->
      <ellipse cx="400" cy="225" rx="236" ry="126" fill="none" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="7 8" opacity="0.32" transform="rotate(-10 400 225)"/>
      <ellipse cx="400" cy="225" rx="188" ry="96" fill="none" stroke="{p["accent"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.45" transform="rotate(14 400 225)"/>
      <!-- Main central canvas board -->
      {halo(400, 225, 114, p["accent"], 0.36, 0.14)}
      <rect x="312" y="152" width="176" height="146" rx="14" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
      <line x1="342" y1="196" x2="458" y2="196" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="342" y1="226" x2="424" y2="226" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <rect x="342" y="248" width="84" height="24" rx="6" fill="{p["accent"]}"/>
      <!-- Satellite 1 (top left): Playful camera/lens hobby -->
      <g transform="translate(178, 134)">
        <circle cx="0" cy="0" r="38" fill="{p["accent"]}"/>
        <circle cx="0" cy="0" r="18" fill="{p["shadow"]}"/>
        <circle cx="0" cy="0" r="7" fill="{p["cream"]}"/>
      </g>
      <!-- Satellite 2 (bottom right): Music note hobby -->
      <g transform="translate(612, 294)">
        <circle cx="0" cy="0" r="38" fill="{p["cream"]}"/>
        <circle cx="-8" cy="10" r="8" fill="{p["shadow"]}"/>
        <line x1="-1" y1="10" x2="-1" y2="-16" stroke="{p["shadow"]}" stroke-width="5"/>
        <line x1="-1" y1="-16" x2="14" y2="-10" stroke="{p["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Satellite 3 (top right): Origami/paper-plane hobby -->
      <g transform="translate(592, 108)">
        <circle cx="0" cy="0" r="32" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="3.5"/>
        <polygon points="16,-4 -14,-14 -6,0 -14,14" fill="{p["accent"]}"/>
      </g>
      <!-- Sparking dots jumping back into center -->
      {star4(258, 168, 10, p["cream"])}
      {star4(524, 266, 10, p["accent"])}
    ''')


def _s112_06(pal: dict) -> str:
    """Be boring in life so you can be wild in your work: tidy plinth supporting bold explosion."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 382)}
      <!-- Bottom: Calm orderly predictable routine foundation blocks -->
      <g transform="translate(154, 272)">
        <rect x="0" y="0" width="492" height="110" rx="10" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
        <line x1="164" y1="0" x2="164" y2="110" stroke="{p["cream"]}" stroke-width="2" opacity="0.35"/>
        <line x1="328" y1="0" x2="328" y2="110" stroke="{p["cream"]}" stroke-width="2" opacity="0.35"/>
        <!-- Routine block 1: Clock -->
        <circle cx="82" cy="55" r="28" fill="none" stroke="{p["cream"]}" stroke-width="4"/>
        <line x1="82" y1="55" x2="82" y2="38" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="82" y1="55" x2="96" y2="55" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Routine block 2: Coffee mug -->
        <rect x="230" y="34" width="32" height="42" rx="6" fill="{p["cream"]}"/>
        <path d="M 262 44 Q 278 44 278 55 Q 278 66 262 66" fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Routine block 3: Ordered ledger / bills -->
        <rect x="382" y="28" width="56" height="54" rx="5" fill="{p["cream"]}" opacity="0.86"/>
        {checkmark(410, 55, 13, p["accent"], p["cream"])}
      </g>
      <!-- Top: Wild dazzling asymmetrical burst of creative genius erupting upward -->
      {halo(400, 152, 128, p["accent"], 0.42, 0.16)}
      <path d="M 244 268 Q 312 86 400 176 Q 488 52 554 268" fill="none" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="400,48 424,116 496,92 442,148 518,196 428,194 400,248 372,194 282,196 358,148 304,92 376,116"
               fill="{p["accent"]}"/>
      {star4(400, 154, 34, p["cream"])}
      {star4(264, 118, 13, p["cream"])}
      {star4(542, 108, 14, p["cream"])}
    ''')


def _s112_07(pal: dict) -> str:
    """Limits help: tight architectural constraint box launching a whimsical striped top-hat."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 378)}
      <!-- Strong tight constraint box framing the creative core -->
      <rect x="268" y="196" width="264" height="182" rx="12" fill="none" stroke="{p["cream"]}" stroke-width="6"/>
      <!-- Inward squeezing arrows highlighting healthy creative constraint -->
      <line x1="168" y1="286" x2="236" y2="286" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="256,286 226,268 226,304" fill="{p["accent"]}"/>
      <line x1="632" y1="286" x2="564" y2="286" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="544,286 574,268 574,304" fill="{p["accent"]}"/>
      <!-- Whimsical tall striped magician hat bursting gloriously upward out of the frame -->
      {halo(400, 156, 118, p["accent"], 0.4, 0.14)}
      <g transform="translate(400, 356)">
        <!-- Hat brim -->
        <ellipse cx="0" cy="0" rx="108" ry="18" fill="{p["cream"]}"/>
        <!-- Tall slightly tilted striped crown -->
        <polygon points="-64,-6 -48,-244 68,-236 62,-6" fill="{p["cream"]}"/>
        <polygon points="-60,-46 -56,-92 64,-84 62,-38" fill="{p["accent"]}"/>
        <polygon points="-54,-128 -50,-174 66,-166 64,-120" fill="{p["accent"]}"/>
        <polygon points="-48,-208 -46,-244 68,-236 67,-200" fill="{p["accent"]}"/>
      </g>
      <!-- Joyful creative stars spilling upward from the constraint -->
      {star4(288, 92, 16, p["accent"])}
      {star4(524, 78, 18, p["cream"])}
      {star4(400, 48, 12, p["accent"])}
      {star4(236, 152, 10, p["cream"])}
      {star4(564, 146, 10, p["accent"])}
    ''')


SCENES_BY_BOOK = {
    4: [
        _s004_01, _s004_02, _s004_03, _s004_04, _s004_05,
        _s004_06, _s004_07, _s004_08, _s004_09,
    ],
    13: [
        _s013_01, _s013_02, _s013_03, _s013_04,
        _s013_05, _s013_06, _s013_07, _s013_08,
    ],
    24: [
        _s024_01, _s024_02, _s024_03, _s024_04,
        _s024_05, _s024_06, _s024_07,
    ],
    34: [
        _s034_01, _s034_02, _s034_03, _s034_04, _s034_05,
        _s034_06, _s034_07, _s034_08, _s034_09,
    ],
    44: [
        _s044_01, _s044_02, _s044_03, _s044_04, _s044_05,
        _s044_06, _s044_07, _s044_08, _s044_09, _s044_10,
    ],
    112: [
        _s112_01, _s112_02, _s112_03, _s112_04,
        _s112_05, _s112_06, _s112_07,
    ],
}
