from .base import (
    derive_palette,
    wrap_svg,
    floor_band,
    split_divider,
    halo,
    figure,
    gear,
    jar,
    checkmark,
    star4,
    blend,
)


# =============================================================================
# BOOK 78 — Ultralearning (10 scenes)
# =============================================================================

def _s078_01(pal: dict) -> str:
    """Imparare come progetto: self-directed MIT-style curriculum on a home desk in 12 months."""
    p = pal
    # 12 month ticks around an arc clock
    import math
    ticks = []
    for i in range(12):
        ang = math.radians(-90 + i * 30)
        x1 = 560 + 82 * math.cos(ang)
        y1 = 166 + 82 * math.sin(ang)
        x2 = 560 + 96 * math.cos(ang)
        y2 = 166 + 96 * math.sin(ang)
        col = p["accent"] if i < 12 else p["muted"]
        ticks.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
        )
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {halo(560, 166, 122, p["accent"], 0.35, 0.12)}
      <!-- Desk surface -->
      <rect x="86" y="332" width="628" height="18" rx="6" fill="{p["cream"]}" opacity="0.9"/>
      <rect x="132" y="350" width="18" height="62" fill="{p["shadow"]}"/>
      <rect x="650" y="350" width="18" height="62" fill="{p["shadow"]}"/>
      <!-- Open laptop with modular course blocks -->
      <rect x="122" y="180" width="250" height="142" rx="10" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3.5"/>
      <rect x="138" y="196" width="218" height="110" rx="4" fill="{p["bg_mid"]}"/>
      <rect x="152" y="210" width="58" height="24" rx="4" fill="{p["accent"]}"/>
      <rect x="218" y="210" width="58" height="24" rx="4" fill="{p["accent_soft"]}"/>
      <rect x="284" y="210" width="58" height="24" rx="4" fill="{p["soft"]}"/>
      <rect x="152" y="242" width="58" height="24" rx="4" fill="{p["cream"]}" opacity="0.8"/>
      <rect x="218" y="242" width="58" height="24" rx="4" fill="{p["accent"]}"/>
      <rect x="284" y="242" width="58" height="24" rx="4" fill="{p["accent_soft"]}"/>
      <rect x="152" y="274" width="124" height="18" rx="4" fill="{p["muted"]}" opacity="0.5"/>
      <rect x="284" y="274" width="58" height="18" rx="4" fill="{p["accent"]}"/>
      <polygon points="104,322 390,322 374,334 120,334" fill="{p["cream"]}"/>
      <!-- Stacked books beside laptop -->
      <rect x="394" y="294" width="120" height="22" rx="4" fill="{p["muted"]}"/>
      <rect x="404" y="272" width="108" height="22" rx="4" fill="{p["soft"]}"/>
      <rect x="412" y="250" width="96" height="22" rx="4" fill="{p["accent"]}"/>
      <!-- 12-month progress ring -->
      <circle cx="560" cy="166" r="82" fill="{p["shadow"]}" fill-opacity="0.72" stroke="{p["cream"]}" stroke-width="2" opacity="0.45"/>
      <circle cx="560" cy="166" r="64" fill="none" stroke="{p["accent"]}" stroke-width="9" stroke-linecap="round"/>
      {"".join(ticks)}
      {checkmark(560, 166, 30, p["accent"], p["cream"])}
      <!-- Connecting trajectory arrow from laptop to ring -->
      <path d="M 380 186 Q 430 132 466 146" fill="none" stroke="{p["accent"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <polygon points="472,149 456,154 461,138" fill="{p["accent"]}"/>
    ''')


def _s078_02(pal: dict) -> str:
    """Prima studia come imparare: metalearning map with highlighted core route bypassing detours."""
    p = pal
    return wrap_svg(f'''
      <!-- Unfolded map sheet -->
      <polygon points="84,88 300,64 500,92 716,66 716,358 500,386 300,358 84,382"
               fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <line x1="300" y1="64" x2="300" y2="358" stroke="{p["cream"]}" stroke-width="1.5" opacity="0.2"/>
      <line x1="500" y1="92" x2="500" y2="386" stroke="{p["cream"]}" stroke-width="1.5" opacity="0.2"/>
      <!-- Subtle contour rings -->
      <ellipse cx="590" cy="190" rx="88" ry="52" fill="none" stroke="{p["muted"]}" stroke-width="1.5" opacity="0.28"/>
      <ellipse cx="590" cy="190" rx="56" ry="32" fill="none" stroke="{p["muted"]}" stroke-width="1.5" opacity="0.28"/>
      <ellipse cx="212" cy="240" rx="64" ry="42" fill="none" stroke="{p["muted"]}" stroke-width="1.5" opacity="0.25"/>
      <!-- Dim wasted side-loops -->
      <path d="M 222 288 C 148 214 148 118 278 134 C 330 140 318 240 288 262"
            fill="none" stroke="{p["muted"]}" stroke-width="3.5" stroke-dasharray="6 8" opacity="0.45"/>
      <path d="M 380 264 C 420 342 528 348 548 282"
            fill="none" stroke="{p["muted"]}" stroke-width="3.5" stroke-dasharray="6 8" opacity="0.45"/>
      <!-- Direct glowing metalearning route -->
      <path d="M 164 316 Q 280 284 374 226 T 590 190"
            fill="none" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Waypoint nodes -->
      <circle cx="164" cy="316" r="14" fill="{p["cream"]}"/>
      <circle cx="164" cy="316" r="6" fill="{p["bg_dark"]}"/>
      <circle cx="374" cy="226" r="13" fill="{p["accent"]}" stroke="{p["cream"]}" stroke-width="3"/>
      {halo(590, 190, 52, p["accent"], 0.45, 0.16)}
      {star4(590, 190, 26, p["accent"])}
      <!-- Magnifying lens examining central crossroads -->
      <g transform="translate(374, 226)">
        <circle cx="0" cy="0" r="54" fill="{p["cream"]}" fill-opacity="0.08" stroke="{p["cream"]}" stroke-width="6"/>
        <line x1="38" y1="38" x2="88" y2="88" stroke="{p["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <path d="M -32 -22 A 40 40 0 0 1 -8 -36" fill="none" stroke="{p["cream"]}" stroke-width="3" opacity="0.5" stroke-linecap="round"/>
      </g>
      <!-- Minimalist compass rose bottom-left -->
      <g transform="translate(154, 146)">
        <circle cx="0" cy="0" r="28" fill="{p["bg_mid"]}" stroke="{p["cream"]}" stroke-width="2" opacity="0.8"/>
        <polygon points="0,-22 7,0 0,22 -7,0" fill="{p["cream"]}"/>
        <polygon points="0,-22 7,0 -7,0" fill="{p["accent"]}"/>
      </g>
    ''')


def _s078_03(pal: dict) -> str:
    """Impara facendo la cosa vera: flashcards alone vs real immersion conversation at a cafe."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 370, True)}
      <!-- LEFT: Dim stack of isolated flashcards -->
      <g opacity="0.58">
        <rect x="108" y="218" width="164" height="106" rx="10" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3" transform="rotate(-8 190 271)"/>
        <rect x="118" y="198" width="164" height="106" rx="10" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3" transform="rotate(4 200 251)"/>
        <rect x="114" y="168" width="164" height="106" rx="10" fill="{p["bg_mid"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="142" y1="208" x2="250" y2="208" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="162" y1="236" x2="230" y2="236" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.6"/>
        <circle cx="196" cy="118" r="24" fill="none" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
      </g>
      <!-- RIGHT: Real cafe table conversation + tiny globe arc -->
      {halo(576, 166, 134, p["accent"], 0.32, 0.12)}
      <!-- Overhead cafe awning silhouette -->
      <path d="M 412 88 L 740 88 L 740 116 Q 700 132 660 116 Q 620 132 580 116 Q 540 132 500 116 Q 460 132 412 116 Z"
            fill="{p["accent"]}" opacity="0.72"/>
      <!-- Cafe figures -->
      {figure(474, 176, p["cream"], 0.78)}
      {figure(678, 176, p["accent"], 0.78)}
      <!-- Small round cafe table & cups -->
      <rect x="524" y="276" width="104" height="12" rx="5" fill="{p["cream"]}"/>
      <rect x="570" y="288" width="12" height="78" fill="{p["cream"]}" opacity="0.8"/>
      <rect x="540" y="356" width="72" height="10" rx="4" fill="{p["cream"]}" opacity="0.8"/>
      <rect x="542" y="256" width="20" height="20" rx="3" fill="{p["cream"]}"/>
      <rect x="590" y="256" width="20" height="20" rx="3" fill="{p["accent"]}"/>
      <!-- Vibrant live speech exchange arcs -->
      <path d="M 514 166 Q 576 122 638 166" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 638 192 Q 576 232 514 192" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round" stroke-dasharray="6 6"/>
      <circle cx="576" cy="144" r="7" fill="{p["cream"]}"/>
      <circle cx="576" cy="212" r="7" fill="{p["accent"]}"/>
    ''')


def _s078_04(pal: dict) -> str:
    """Allena il punto debole: side-by-side manuscripts with drill lens sharpening one jagged line."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 386)}
      <!-- Left: Original master manuscript -->
      <rect x="96" y="74" width="256" height="288" rx="10" fill="{p["cream"]}"/>
      <rect x="128" y="106" width="136" height="12" rx="4" fill="{p["shadow"]}" opacity="0.7"/>
      <line x1="128" y1="146" x2="320" y2="146" stroke="{p["shadow"]}" stroke-width="7" stroke-linecap="round" opacity="0.5"/>
      <line x1="128" y1="178" x2="306" y2="178" stroke="{p["shadow"]}" stroke-width="7" stroke-linecap="round" opacity="0.5"/>
      <line x1="128" y1="210" x2="320" y2="210" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="128" y1="242" x2="294" y2="242" stroke="{p["shadow"]}" stroke-width="7" stroke-linecap="round" opacity="0.5"/>
      <line x1="128" y1="274" x2="316" y2="274" stroke="{p["shadow"]}" stroke-width="7" stroke-linecap="round" opacity="0.5"/>
      <line x1="128" y1="306" x2="268" y2="306" stroke="{p["shadow"]}" stroke-width="7" stroke-linecap="round" opacity="0.5"/>
      <!-- Right: Learner rewrite sheet -->
      <rect x="448" y="74" width="256" height="288" rx="10" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <rect x="480" y="106" width="136" height="12" rx="4" fill="{p["muted"]}" opacity="0.7"/>
      <line x1="480" y1="146" x2="672" y2="146" stroke="{p["cream"]}" stroke-width="7" stroke-linecap="round" opacity="0.72"/>
      <line x1="480" y1="178" x2="658" y2="178" stroke="{p["cream"]}" stroke-width="7" stroke-linecap="round" opacity="0.72"/>
      <!-- Isolated jagged weak spot line highlighted -->
      <polyline points="480,210 510,200 540,222 574,198 606,220 638,204 672,210"
                fill="none" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="480" y1="242" x2="646" y2="242" stroke="{p["cream"]}" stroke-width="7" stroke-linecap="round" opacity="0.72"/>
      <line x1="480" y1="274" x2="668" y2="274" stroke="{p["cream"]}" stroke-width="7" stroke-linecap="round" opacity="0.72"/>
      <line x1="480" y1="306" x2="620" y2="306" stroke="{p["cream"]}" stroke-width="7" stroke-linecap="round" opacity="0.72"/>
      <!-- Precision bridge comparing the exact weak line -->
      <line x1="330" y1="210" x2="470" y2="210" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      {halo(400, 210, 46, p["accent"], 0.6, 0.18)}
      <circle cx="400" cy="210" r="18" fill="{p["accent"]}"/>
      <circle cx="400" cy="210" r="8" fill="{p["cream"]}"/>
      <circle cx="400" cy="210" r="3" fill="{p["shadow"]}"/>
      <!-- Target reticle around weak spot -->
      <rect x="466" y="190" width="220" height="40" rx="8" fill="none" stroke="{p["accent"]}" stroke-width="3" stroke-dasharray="6 4"/>
    ''')


def _s078_05(pal: dict) -> str:
    """Interrogati invece di rileggere: passive rereading fades vs active recall stays tall."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 372)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Open book rereading -> fading downward curve -->
      <g transform="translate(88, 96)">
        <!-- Open book -->
        <path d="M 38 66 Q 92 50 132 70 L 132 134 Q 92 116 38 132 Z" fill="{p["muted"]}" opacity="0.72"/>
        <path d="M 226 66 Q 172 50 132 70 L 132 134 Q 172 116 226 132 Z" fill="{p["soft"]}" opacity="0.72"/>
        <!-- Baseline graph -->
        <line x1="28" y1="252" x2="256" y2="252" stroke="{p["muted"]}" stroke-width="2.5"/>
        <path d="M 40 162 Q 112 238 242 246" fill="none" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="40" cy="162" r="9" fill="{p["cream"]}" opacity="0.55"/>
        <circle cx="242" cy="246" r="7" fill="{p["muted"]}"/>
      </g>
      <!-- RIGHT: Closed book active recall -> strong high retention curve -->
      <g transform="translate(456, 96)">
        {halo(132, 92, 90, p["accent"], 0.38, 0.14)}
        <!-- Closed book with glowing question spark above -->
        <rect x="66" y="76" width="132" height="58" rx="8" fill="{p["cream"]}"/>
        <rect x="66" y="114" width="132" height="20" rx="4" fill="{p["accent"]}"/>
        <path d="M 116 36 A 18 18 0 1 1 142 52 C 136 56 132 60 132 66" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Baseline graph -->
        <line x1="28" y1="252" x2="256" y2="252" stroke="{p["cream"]}" stroke-width="2.5" opacity="0.7"/>
        <path d="M 40 176 Q 130 162 242 156" fill="none" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <path d="M 40 176 Q 130 162 242 156 L 242 252 L 40 252 Z" fill="{p["accent"]}" opacity="0.16"/>
        <circle cx="40" cy="176" r="9" fill="{p["cream"]}"/>
        <circle cx="242" cy="156" r="11" fill="{p["accent"]}" stroke="{p["cream"]}" stroke-width="3"/>
        {checkmark(242, 156, 15, p["accent"], p["cream"])}
      </g>
    ''')


def _s078_06(pal: dict) -> str:
    """Cerca il riscontro: vocal wave dipping flat caught & lifted back by mentor's crisp feedback ring."""
    p = pal
    return wrap_svg(f'''
      <!-- Musical staff lines -->
      {"".join(f'<line x1="68" y1="{y}" x2="732" y2="{y}" stroke="{p["cream"]}" stroke-width="1.6" opacity="0.2"/>' for y in range(134, 300, 34))}
      <!-- Smooth ideal target line -->
      <line x1="68" y1="202" x2="732" y2="202" stroke="{p["cream"]}" stroke-width="2.5" stroke-dasharray="7 8" opacity="0.4"/>
      <!-- Vocal wave: good -> dips flat -> corrected upward into crisp gold -->
      <path d="M 78 202 Q 140 144 202 202 T 318 202"
            fill="none" stroke="{p["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Flat dipping error section -->
      <path d="M 318 202 Q 368 294 420 282 Q 464 274 494 218"
            fill="none" stroke="{p["muted"]}" stroke-width="7" stroke-dasharray="8 6" stroke-linecap="round"/>
      <!-- Corrected resonant wave -->
      <path d="M 494 202 Q 554 142 614 202 T 722 202"
            fill="none" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Feedback ring catching the flat note & arrow lifting it up -->
      {halo(400, 282, 54, p["accent"], 0.65, 0.16)}
      <circle cx="400" cy="282" r="14" fill="{p["muted"]}" stroke="{p["accent"]}" stroke-width="4"/>
      <line x1="400" y1="264" x2="400" y2="178" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="400,158 384,186 416,186" fill="{p["accent"]}"/>
      <circle cx="400" cy="140" r="16" fill="{p["accent"]}"/>
      <!-- Tuning fork accent on right -->
      <g transform="translate(668, 72)" opacity="0.85">
        <path d="M -14 0 L -14 38 A 14 14 0 0 0 14 38 L 14 0" fill="none" stroke="{p["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <line x1="0" y1="52" x2="0" y2="74" stroke="{p["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
      </g>
    ''')


def _s078_07(pal: dict) -> str:
    """La regola dei cinque minuti per iniziare: tiny glowing 5-min wedge unlocks daunting wall."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Tall daunting dark wall with bright arched portal carved out -->
      <rect x="430" y="74" width="286" height="302" rx="14" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      <!-- Radiant doorway opening inside wall -->
      <path d="M 516 376 L 516 206 A 58 58 0 0 1 632 206 L 632 376 Z" fill="{p["accent"]}"/>
      <path d="M 534 376 L 534 212 A 40 40 0 0 1 614 212 L 614 376 Z" fill="{p["cream"]}" opacity="0.92"/>
      <!-- Radiant light cone spilling toward learner -->
      <polygon points="516,376 632,376 476,408 260,376" fill="{p["accent"]}" opacity="0.18"/>
      <!-- Prominent timer dial with small glowing 5-minute slice (30 degrees) -->
      <g transform="translate(212, 224)">
        {halo(0, 0, 118, p["accent"], 0.35, 0.1)}
        <circle cx="0" cy="0" r="88" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <!-- Small 5-minute wedge -->
        <path d="M 0 0 L 0 -82 A 82 82 0 0 1 41 -71 Z" fill="{p["accent"]}"/>
        <circle cx="0" cy="0" r="10" fill="{p["cream"]}"/>
        <rect x="-24" y="-108" width="48" height="16" rx="5" fill="{p["cream"]}"/>
        <rect x="-8" y="-94" width="16" height="10" fill="{p["cream"]}"/>
      </g>
      <!-- Tiny human stepping easily across threshold -->
      {figure(398, 250, p["cream"], 0.62)}
      <!-- Forward momentum arrow -->
      <line x1="316" y1="224" x2="408" y2="224" stroke="{p["accent"]}" stroke-width="6" stroke-dasharray="8 7"/>
      <polygon points="424,224 398,208 398,240" fill="{p["accent"]}"/>
    ''')


def _s078_08(pal: dict) -> str:
    """Ripassa a distanza di tempo: single crammed spike vs spaced reinforced retention peaks."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Horizontal time baseline -->
      <line x1="68" y1="356" x2="732" y2="356" stroke="{p["cream"]}" stroke-width="2.5" opacity="0.7"/>
      <!-- Faint crammed spike crashing down -->
      <path d="M 88 356 L 116 96 Q 134 298 308 346 L 716 352"
            fill="none" stroke="{p["muted"]}" stroke-width="4.5" stroke-dasharray="7 7" opacity="0.55"/>
      <!-- Spaced repetition escalating resilient curve -->
      <path d="M 88 356 L 116 122 Q 162 216 208 232 L 208 118 Q 282 184 364 198 L 364 114 Q 486 156 594 166 L 594 112 Q 668 128 724 134"
            fill="none" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Peak reinforcement nodes at expanding intervals -->
      {halo(116, 122, 26, p["accent"], 0.4, 0.14)}
      <circle cx="116" cy="122" r="10" fill="{p["cream"]}"/>
      {halo(208, 118, 28, p["accent"], 0.45, 0.15)}
      <circle cx="208" cy="118" r="11" fill="{p["cream"]}"/>
      {halo(364, 114, 30, p["accent"], 0.5, 0.16)}
      <circle cx="364" cy="114" r="12" fill="{p["accent"]}" stroke="{p["cream"]}" stroke-width="3"/>
      {halo(594, 112, 36, p["accent"], 0.55, 0.18)}
      <circle cx="594" cy="112" r="14" fill="{p["accent"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <!-- Expanding spacing bracket ticks below baseline -->
      <line x1="116" y1="370" x2="208" y2="370" stroke="{p["cream"]}" stroke-width="3" opacity="0.6"/>
      <line x1="208" y1="382" x2="364" y2="382" stroke="{p["accent_soft"]}" stroke-width="3.5"/>
      <line x1="364" y1="394" x2="594" y2="394" stroke="{p["accent"]}" stroke-width="4.5"/>
      <circle cx="116" cy="356" r="5" fill="{p["cream"]}"/>
      <circle cx="208" cy="356" r="5" fill="{p["cream"]}"/>
      <circle cx="364" cy="356" r="5" fill="{p["accent"]}"/>
      <circle cx="594" cy="356" r="5" fill="{p["accent"]}"/>
    ''')


def _s078_09(pal: dict) -> str:
    """Se non sai spiegarlo semplice, non lo sai: tangled cloud funneling into 3 clear blocks."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 384)}
      <!-- LEFT: Tangled jargon knot cloud -->
      <g transform="translate(186, 214)">
        <circle cx="0" cy="0" r="102" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <path d="M -56 -24 C -36 -84 52 -74 44 -14 C 36 42 -68 58 -48 2 C -32 -44 66 -12 52 38 C 38 82 -26 68 -18 10"
              fill="none" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M -38 42 C 12 -64 62 34 -18 -26" fill="none" stroke="{p["cream"]}" stroke-width="3" opacity="0.4"/>
      </g>
      <!-- CENTER: Simplifying funnel / prism lens -->
      <polygon points="326,112 456,184 456,244 326,316" fill="{p["accent"]}" fill-opacity="0.22" stroke="{p["accent"]}" stroke-width="4" stroke-linejoin="round"/>
      <line x1="392" y1="150" x2="392" y2="278" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.5"/>
      <!-- Beam arrow into simple shapes -->
      <line x1="456" y1="214" x2="508" y2="214" stroke="{p["accent"]}" stroke-width="6"/>
      <polygon points="522,214 500,200 500,228" fill="{p["accent"]}"/>
      <!-- RIGHT: Three crystal-clear simple building blocks -->
      <g transform="translate(616, 214)">
        {halo(0, 0, 114, p["accent"], 0.35, 0.12)}
        <rect x="-56" y="18" width="52" height="52" rx="8" fill="{p["cream"]}"/>
        <circle cx="32" cy="44" r="26" fill="{p["accent"]}"/>
        <polygon points="-12,-58 34,12 -58,12" fill="{p["soft"]}" stroke="{p["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      </g>
    ''')


def _s078_10(pal: dict) -> str:
    """Sperimenta stili diversi per padroneggiare: three distinct canvases culminating in radiant style."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 368)}
      <!-- Frame 1: dark monochrome study -->
      <g transform="translate(86, 126)">
        <rect x="0" y="0" width="152" height="196" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4"/>
        <circle cx="76" cy="96" r="42" fill="{p["muted"]}" opacity="0.45"/>
        <rect x="26" y="136" width="100" height="32" fill="{p["bg_dark"]}"/>
      </g>
      <!-- Frame 2: crisp minimalist wave/sun study -->
      <g transform="translate(262, 108)">
        <rect x="0" y="0" width="166" height="214" rx="8" fill="{p["soft"]}" fill-opacity="0.28" stroke="{p["cream"]}" stroke-width="4"/>
        <circle cx="114" cy="64" r="26" fill="{p["cream"]}"/>
        <path d="M 14 146 Q 58 98 102 146 T 152 146 L 152 200 L 14 200 Z" fill="{p["cream"]}" opacity="0.72"/>
      </g>
      <!-- Frame 3: vibrant radiant masterwork on easel -->
      <g transform="translate(464, 78)">
        {halo(116, 122, 126, p["accent"], 0.42, 0.14)}
        <!-- Easel legs -->
        <line x1="68" y1="246" x2="36" y2="310" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="164" y1="246" x2="196" y2="310" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <rect x="0" y="0" width="232" height="252" rx="10" fill="{p["bg_mid"]}" stroke="{p["accent"]}" stroke-width="5"/>
        <!-- Swirling golden stars -->
        <circle cx="116" cy="112" r="56" fill="none" stroke="{p["accent"]}" stroke-width="9" stroke-dasharray="18 10"/>
        <circle cx="116" cy="112" r="32" fill="{p["accent"]}"/>
        <path d="M 22 200 Q 82 148 136 196 T 212 184" fill="none" stroke="{p["cream"]}" stroke-width="8" stroke-linecap="round"/>
        {star4(58, 56, 14, p["cream"])}
        {star4(182, 54, 12, p["accent"])}
      </g>
      <!-- Linking curved arrows showing evolution -->
      <path d="M 226 112 Q 248 82 272 96" fill="none" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="5 5" opacity="0.65"/>
      <path d="M 418 96 Q 442 66 468 78" fill="none" stroke="{p["accent"]}" stroke-width="3.5" stroke-dasharray="5 5"/>
    ''')


# =============================================================================
# BOOK 99 — L'unica regola è che non ci sono regole (7 scenes)
# =============================================================================

def _s099_01(pal: dict) -> str:
    """Densità di talento: dense dim crowd vs compact high-energy constellation of bright stars."""
    p = pal
    dim_dots = "".join(
        f'<circle cx="{116 + c * 44}" cy="{134 + r * 44}" r="11" fill="{p["muted"]}" opacity="0.45"/>'
        for r in range(5) for c in range(5)
    )
    stars = [(578, 124), (664, 198), (578, 294), (492, 198), (578, 206)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)]
    lines = "".join(
        f'<line x1="{stars[a][0]}" y1="{stars[a][1]}" x2="{stars[b][0]}" y2="{stars[b][1]}" stroke="{p["accent"]}" stroke-width="3.5" opacity="0.72"/>'
        for a, b in edges
    )
    nodes = "".join(
        f'<circle cx="{x}" cy="{y}" r="{22 if i == 4 else 16}" fill="{p["accent"] if i == 4 else p["cream"]}"/>'
        + (star4(x, y, 11, p["cream"]) if i == 4 else "")
        for i, (x, y) in enumerate(stars)
    )
    return wrap_svg(f'''
      {floor_band(p, 376)}
      {split_divider(p, 386, True)}
      <!-- LEFT: Crowded low-density grid -->
      {dim_dots}
      <!-- RIGHT: Small radiant high-density talent diamond -->
      {halo(578, 206, 134, p["accent"], 0.4, 0.16)}
      {lines}
      {nodes}
    ''')


def _s099_02(pal: dict) -> str:
    """Franchezza: two figures facing openly with bidirectional feedback ring & 4 principle nodes."""
    p = pal
    ring_nodes = [(400, 106), (484, 190), (400, 274), (316, 190)]
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {halo(400, 190, 120, p["accent"], 0.35, 0.12)}
      <!-- Two open silhouettes facing each other -->
      {figure(176, 166, p["cream"], 0.92)}
      {figure(624, 166, p["cream"], 0.92)}
      <!-- Open reciprocal candor ring -->
      <circle cx="400" cy="190" r="84" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-dasharray="14 8"/>
      <!-- Arrows showing two-way flow -->
      <polygon points="444,116 420,104 426,128" fill="{p["accent"]}"/>
      <polygon points="356,264 380,276 374,252" fill="{p["accent"]}"/>
      <!-- Four rule diamonds on the ring -->
      {"".join(f'<rect x="{x - 13}" y="{y - 13}" width="26" height="26" rx="4" transform="rotate(45 {x} {y})" fill="{p["cream"]}" stroke="{p["accent"]}" stroke-width="4"/>' for x, y in ring_nodes)}
      <!-- Direct sightlines connecting figures to center -->
      <line x1="234" y1="190" x2="298" y2="190" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.55"/>
      <line x1="502" y1="190" x2="566" y2="190" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.55"/>
      <circle cx="400" cy="190" r="20" fill="{p["accent"]}"/>
      {checkmark(400, 190, 20, p["accent"], p["cream"])}
    ''')


def _s099_03(pal: dict) -> str:
    """Niente limiti alle ferie: crossed-out tally calendar replaced by open sunlit horizon led by example."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {split_divider(p, 356, True)}
      <!-- LEFT: Crossed-out vacation tally grid -->
      <g transform="translate(88, 128)" opacity="0.62">
        <rect x="0" y="0" width="204" height="178" rx="12" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="0" y="0" width="204" height="36" rx="8" fill="{p["muted"]}"/>
        {"".join(f'<rect x="{22 + c * 44}" y="{58 + r * 36}" width="28" height="24" rx="4" fill="{p["bg_mid"]}" stroke="{p["muted"]}" stroke-width="2"/>' for r in range(3) for c in range(4))}
        <line x1="16" y1="16" x2="188" y2="162" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Open horizon sun + beach umbrella + leader stepping out first -->
      {halo(646, 132, 72, p["accent"], 0.45, 0.2)}
      <circle cx="646" cy="132" r="40" fill="{p["accent"]}"/>
      <!-- Gentle ocean wave -->
      <path d="M 380 326 Q 470 302 560 326 T 760 326 L 760 356 L 380 356 Z" fill="{p["soft"]}" opacity="0.45"/>
      <!-- Minimalist beach umbrella -->
      <line x1="590" y1="196" x2="590" y2="344" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 508 214 A 82 54 0 0 1 672 214 Z" fill="{p["cream"]}"/>
      <path d="M 548 214 A 42 54 0 0 1 632 214 Z" fill="{p["accent"]}"/>
      <!-- Leader walking confidently ahead, teammate following -->
      {figure(506, 206, p["accent"], 0.78)}
      {figure(434, 224, p["cream"], 0.65, 0.85)}
    ''')


def _s099_04(pal: dict) -> str:
    """Agisci nell'interesse di Netflix: heavy rulebook cast aside in favor of bright guiding compass."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- LEFT: Heavy locked rulebook stack -->
      <g transform="translate(106, 136)" opacity="0.58">
        <rect x="0" y="130" width="166" height="96" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="10" y="64" width="152" height="72" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <rect x="6" y="0" width="158" height="70" rx="8" fill="{p["bg_mid"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <!-- Small padlock icon -->
        <rect x="68" y="18" width="34" height="28" rx="4" fill="{p["muted"]}"/>
        <path d="M 75 18 V 10 A 10 10 0 0 1 95 10 V 18" fill="none" stroke="{p["muted"]}" stroke-width="4"/>
      </g>
      <!-- Arrow transitioning from rules to judgment -->
      <line x1="296" y1="242" x2="380" y2="242" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="7 7"/>
      <polygon points="396,242 372,226 372,258" fill="{p["accent"]}"/>
      <!-- RIGHT: Radiant precision compass pointing to central star -->
      <g transform="translate(556, 212)">
        {halo(0, 0, 146, p["accent"], 0.4, 0.14)}
        <circle cx="0" cy="0" r="108" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="5"/>
        <circle cx="0" cy="0" r="88" fill="none" stroke="{p["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.6"/>
        <!-- Compass needle -->
        <g transform="rotate(34)">
          <polygon points="0,-78 20,0 0,78 -20,0" fill="{p["cream"]}"/>
          <polygon points="0,-78 20,0 -20,0" fill="{p["accent"]}"/>
        </g>
        <circle cx="0" cy="0" r="12" fill="{p["bg_dark"]}" stroke="{p["cream"]}" stroke-width="3"/>
        {star4(58, -68, 16, p["accent"])}
      </g>
    ''')


def _s099_05(pal: dict) -> str:
    """Contesto, non controllo: wide luminous spotlight revealing the full mountain landscape map."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Overhead lamp source casting wide clear beam -->
      <rect x="358" y="38" width="84" height="18" rx="6" fill="{p["cream"]}"/>
      <polygon points="370,56 430,56 716,376 84,376" fill="{p["accent"]}" opacity="0.16"/>
      <polygon points="384,56 416,56 618,376 182,376" fill="{p["cream"]}" opacity="0.08"/>
      <!-- Revealed landscape inside the beam: hills, path, goal flag, hazard marker -->
      <polygon points="164,376 296,214 422,376" fill="{p["muted"]}" opacity="0.45"/>
      <polygon points="350,376 502,166 664,376" fill="{p["soft"]}" opacity="0.45"/>
      <!-- Goal flag at peak -->
      <line x1="502" y1="166" x2="502" y2="108" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="502,110 554,126 502,144" fill="{p["accent"]}"/>
      <!-- Winding clear route visible to explorer -->
      <path d="M 196 364 Q 290 318 358 302 T 496 176" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-dasharray="8 6" stroke-linecap="round"/>
      <!-- Explorer seeing the entire picture -->
      {figure(178, 250, p["cream"], 0.72)}
      <!-- Subtle open eye/radar arc at peak context -->
      <circle cx="502" cy="166" r="10" fill="{p["cream"]}"/>
      <polygon points="336,288 320,316 352,316" fill="{p["accent"]}" opacity="0.88"/>
    ''')


def _s099_06(pal: dict) -> str:
    """Il test del collega da trattenere: golden shield ring holding top talent vs open respectful exit door."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      {split_divider(p, 400, False)}
      <!-- LEFT: Top performer held inside luminous protective shield -->
      <g transform="translate(216, 214)">
        {halo(0, 0, 128, p["accent"], 0.45, 0.16)}
        <path d="M 0 -106 L 86 -72 V 12 C 86 68 48 106 0 124 C -48 106 -86 68 -86 12 V -72 Z"
              fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="5"/>
        {figure(0, -34, p["cream"], 0.76)}
        {star4(0, -76, 16, p["accent"])}
      </g>
      <!-- RIGHT: Calm open doorway with soft light path -->
      <g transform="translate(584, 224)">
        <rect x="-78" y="-128" width="156" height="280" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4"/>
        <!-- Light beaming through open door -->
        <polygon points="-74,-124 74,-124 74,152 -74,152" fill="{p["soft"]}" opacity="0.18"/>
        <!-- Partially swung door leaf -->
        <polygon points="-74,-124 -8,-100 -8,132 -74,152" fill="{p["bg_mid"]}" stroke="{p["cream"]}" stroke-width="3"/>
        <circle cx="-22" cy="18" r="5" fill="{p["accent"]}"/>
        <!-- Figure stepping calmly outward with generous golden envelope -->
        {figure(28, -24, p["muted"], 0.68)}
        <rect x="44" y="28" width="38" height="24" rx="3" fill="{p["accent"]}"/>
      </g>
    ''')


def _s099_07(pal: dict) -> str:
    """Gli errori del fondatore: split disc plunging graph turning into unified dissenting roundtable."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 382)}
      <!-- LEFT: Cracked split disc (Qwikster mistake) + falling line -->
      <g transform="translate(198, 170)">
        <path d="M -68 -52 A 76 76 0 0 0 -68 78 Z" fill="{p["muted"]}" opacity="0.72" transform="rotate(-12 -40 12)"/>
        <path d="M 10 -62 A 76 76 0 0 1 10 68 Z" fill="{p["accent"]}" opacity="0.75" transform="rotate(14 40 2)"/>
        <polyline points="-74,98 -18,108 30,154 78,138" fill="none" stroke="{p["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Recovery bridge arrow -->
      <path d="M 294 214 Q 348 164 404 198" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="416,205 394,208 402,188" fill="{p["accent"]}"/>
      <!-- RIGHT: Open roundtable of diverse voices challenging decisions before launch -->
      <g transform="translate(564, 214)">
        {halo(0, 0, 128, p["accent"], 0.35, 0.12)}
        <!-- Round table top-down -->
        <circle cx="0" cy="0" r="68" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="24" fill="{p["accent"]}"/>
        {checkmark(0, 0, 24, p["accent"], p["cream"])}
        <!-- Surrounding chair/voice nodes pointing inward -->
        {"".join(f'<circle cx="{round(98 * __import__("math").cos(__import__("math").radians(a)), 1)}" cy="{round(98 * __import__("math").sin(__import__("math").radians(a)), 1)}" r="16" fill="{p["cream"] if i % 2 == 0 else p["accent_soft"]}" stroke="{p["shadow"]}" stroke-width="3"/>' for i, a in enumerate(range(0, 360, 60)))}
      </g>
    ''')


# =============================================================================
# BOOK 116 — Sei cappelli per pensare (7 scenes)
# =============================================================================

def _hat_silhouette(cx: float, cy: float, scale: float, fill: str, band: str, stroke: str = "") -> str:
    """Clean editorial bowler/fedora hat icon centered at (cx, cy)."""
    st = f'stroke="{stroke}" stroke-width="{3.5 * scale:.1f}"' if stroke else ""
    return (
        f'<g transform="translate({cx},{cy}) scale({scale})">'
        f'<ellipse cx="0" cy="36" rx="108" ry="20" fill="{fill}" {st}/>'
        f'<path d="M -68 34 L -58 -24 C -54 -56 54 -56 58 -24 L 68 34 Z" fill="{fill}" {st}/>'
        f'<rect x="-64" y="8" width="128" height="18" rx="4" fill="{band}"/>'
        f'</g>'
    )


def _s116_01(pal: dict) -> str:
    """Pensare in parallelo: chaotic clashing arrows vs aligned parallel thinking arrows."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 382)}
      {split_divider(p, 390, True)}
      <!-- LEFT: Tangled colliding arrows (usual debate) -->
      <g transform="translate(200, 210)" opacity="0.65">
        <line x1="-110" y1="-80" x2="96" y2="74" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="106,82 78,80 94,58" fill="{p["muted"]}"/>
        <line x1="100" y1="-78" x2="-88" y2="82" stroke="{p["soft"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="-98,90 -70,86 -86,64" fill="{p["soft"]}"/>
        <line x1="-12" y1="-112" x2="26" y2="104" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="-120" y1="8" x2="112" y2="-16" stroke="{p["accent_soft"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="24" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3" opacity="0.7"/>
      </g>
      <!-- RIGHT: Six parallel aligned arrows sweeping cleanly forward -->
      <g transform="translate(454, 96)">
        {halo(130, 120, 140, p["accent"], 0.35, 0.12)}
        {"".join(f'<g transform="translate(0,{i * 44})"><line x1="0" y1="14" x2="210" y2="14" stroke="{p["accent"] if i % 2 == 0 else p["cream"]}" stroke-width="9" stroke-linecap="round"/><polygon points="236,14 202,-2 202,30" fill="{p["accent"] if i % 2 == 0 else p["cream"]}"/></g>' for i in range(6))}
      </g>
    ''')


def _s116_02(pal: dict) -> str:
    """Il cappello bianco: neutral crisp hat crowned by objective data grid and bar columns."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 372)}
      <!-- Subtle crisp grid backdrop -->
      {"".join(f'<line x1="140" y1="{y}" x2="660" y2="{y}" stroke="{p["cream"]}" stroke-width="1" opacity="0.16"/>' for y in range(74, 340, 44))}
      {"".join(f'<line x1="{x}" y1="74" x2="{x}" y2="338" stroke="{p["cream"]}" stroke-width="1" opacity="0.16"/>' for x in range(140, 680, 65))}
      <!-- Clean bar chart columns behind hat -->
      <rect x="200" y="218" width="44" height="120" rx="6" fill="{p["soft"]}" opacity="0.45"/>
      <rect x="264" y="156" width="44" height="182" rx="6" fill="{p["cream"]}" opacity="0.5"/>
      <rect x="492" y="188" width="44" height="150" rx="6" fill="{p["soft"]}" opacity="0.45"/>
      <rect x="556" y="114" width="44" height="224" rx="6" fill="{p["cream"]}" opacity="0.55"/>
      <!-- Prominent bright white-cream hat centered -->
      {halo(400, 236, 134, p["cream"], 0.35, 0.12)}
      {_hat_silhouette(400, 250, 1.32, p["cream"], p["muted"], p["shadow"])}
      <!-- Floating geometric data squares -->
      <rect x="348" y="88" width="24" height="24" rx="4" fill="{p["cream"]}"/>
      <rect x="388" y="72" width="24" height="24" rx="4" fill="{p["soft"]}"/>
      <rect x="428" y="96" width="24" height="24" rx="4" fill="{p["cream"]}" opacity="0.8"/>
    ''')


def _s116_03(pal: dict) -> str:
    """Il cappello rosso: warm pulsing emotion rings & glowing heart emblem rising freely."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Concentric emotional pulse rings -->
      <circle cx="400" cy="212" r="184" fill="none" stroke="{p["accent"]}" stroke-width="2" opacity="0.22"/>
      <circle cx="400" cy="212" r="144" fill="none" stroke="{p["accent"]}" stroke-width="2.5" opacity="0.34"/>
      <circle cx="400" cy="212" r="108" fill="{p["accent"]}" opacity="0.14"/>
      <!-- Warm accent hat -->
      {_hat_silhouette(400, 272, 1.28, p["accent"], p["cream"], p["bg_dark"])}
      <!-- Radiant heart rising straight from intuition -->
      <path d="M 400 184 C 350 144 344 96 378 86 C 394 82 398 96 400 104 C 402 96 406 82 422 86 C 456 96 450 144 400 184 Z"
            fill="{p["cream"]}"/>
      {star4(306, 128, 12, p["accent"])}
      {star4(494, 134, 10, p["cream"])}
    ''')


def _s116_04(pal: dict) -> str:
    """Il cappello nero: shadow-toned hat casting caution beam over structural flaw & warning triangle."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 372)}
      <!-- Diagonal spotlight beam of critical scrutiny -->
      <polygon points="310,168 490,168 624,372 176,372" fill="{p["shadow"]}" opacity="0.62"/>
      <!-- Subtle blueprint slab with crack -->
      <rect x="208" y="316" width="384" height="56" rx="8" fill="{p["bg_mid"]}" stroke="{p["muted"]}" stroke-width="3"/>
      <polyline points="384,316 404,338 392,354 410,372" fill="none" stroke="{p["accent"]}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Dark hat silhouette sharply outlined -->
      {_hat_silhouette(400, 174, 1.26, p["shadow"], p["muted"], p["cream"])}
      <!-- Warning triangle emblem hovering inside beam -->
      <polygon points="400,224 446,302 354,302" fill="{p["accent"]}" stroke="{p["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <rect x="395" y="250" width="10" height="28" rx="4" fill="{p["shadow"]}"/>
      <circle cx="400" cy="290" r="5" fill="{p["shadow"]}"/>
    ''')


def _s116_05(pal: dict) -> str:
    """Il cappello giallo: sunlit hat lifted by concrete supporting pillars of logical optimism."""
    p = pal
    import math
    rays = "".join(
        f'<line x1="{400 + 114 * math.cos(math.radians(a)):.1f}" y1="{210 + 114 * math.sin(math.radians(a)):.1f}" '
        f'x2="{400 + 158 * math.cos(math.radians(a)):.1f}" y2="{210 + 158 * math.sin(math.radians(a)):.1f}" '
        f'stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round" opacity="0.72"/>'
        for a in range(-160, -10, 22)
    )
    return wrap_svg(f'''
      {floor_band(p, 372)}
      {halo(400, 210, 134, p["accent"], 0.4, 0.16)}
      {rays}
      <!-- Three sturdy supporting pillars beneath the hat -->
      <rect x="266" y="294" width="44" height="78" rx="6" fill="{p["cream"]}" opacity="0.88"/>
      <rect x="378" y="276" width="44" height="96" rx="6" fill="{p["accent"]}"/>
      <rect x="490" y="294" width="44" height="78" rx="6" fill="{p["cream"]}" opacity="0.88"/>
      <!-- Sunlit hat resting proudly atop pillars -->
      {_hat_silhouette(400, 224, 1.24, p["accent_soft"], p["accent"], p["cream"])}
      {star4(400, 108, 22, p["cream"])}
    ''')


def _s116_06(pal: dict) -> str:
    """Il cappello verde: creative hat bursting upward with branching shoots, leaves, and sparks."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 378)}
      {halo(400, 166, 136, p["accent"], 0.35, 0.12)}
      <!-- Branching creative shoots erupting upward -->
      <path d="M 400 248 Q 394 176 332 126" fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 400 248 Q 406 168 474 118" fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 400 248 L 400 88" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Stylized leaves & wild creative buds -->
      <ellipse cx="316" cy="116" rx="28" ry="14" transform="rotate(-34 316 116)" fill="{p["accent"]}"/>
      <ellipse cx="486" cy="108" rx="28" ry="14" transform="rotate(34 486 108)" fill="{p["cream"]}"/>
      <ellipse cx="348" cy="166" rx="22" ry="11" transform="rotate(-48 348 166)" fill="{p["soft"]}"/>
      <ellipse cx="454" cy="158" rx="22" ry="11" transform="rotate(42 454 158)" fill="{p["accent_soft"]}"/>
      <circle cx="400" cy="82" r="22" fill="{p["accent"]}"/>
      {star4(400, 82, 12, p["cream"])}
      <!-- Floating eccentric shapes connecting random ideas -->
      <polygon points="222,188 242,158 262,188" fill="{p["cream"]}" opacity="0.8"/>
      <rect x="538" y="162" width="28" height="28" rx="6" transform="rotate(24 552 176)" fill="{p["accent"]}"/>
      <line x1="258" y1="176" x2="316" y2="122" stroke="{p["muted"]}" stroke-width="2" stroke-dasharray="5 6"/>
      <line x1="534" y1="176" x2="486" y2="118" stroke="{p["muted"]}" stroke-width="2" stroke-dasharray="5 6"/>
      <!-- Hat base -->
      {_hat_silhouette(400, 294, 1.24, p["soft"], p["accent"], p["cream"])}
    ''')


def _s116_07(pal: dict) -> str:
    """Il cappello blu: master conductor hat orchestrating an orbital ring of the six hat tokens."""
    p = pal
    import math
    orbit = []
    for i in range(6):
        ang = math.radians(-90 + i * 60)
        x = 400 + 216 * math.cos(ang)
        y = 224 + 128 * math.sin(ang)
        col = [p["cream"], p["accent"], p["shadow"], p["accent_soft"], p["soft"], p["muted"]][i]
        orbit.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="24" fill="{col}" stroke="{p["cream"]}" stroke-width="2.5"/>'
        )
    return wrap_svg(f'''
      <!-- Orbital process ellipse -->
      <ellipse cx="400" cy="224" rx="216" ry="128" fill="none" stroke="{p["cream"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.45"/>
      {"".join(orbit)}
      <!-- Central conductor hat -->
      {halo(400, 224, 118, p["accent"], 0.45, 0.14)}
      {_hat_silhouette(400, 218, 1.18, p["bg_mid"], p["accent"], p["cream"])}
      <!-- Minimalist conductor baton & clock checkmark -->
      <line x1="454" y1="264" x2="518" y2="306" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="520" cy="308" r="7" fill="{p["accent"]}"/>
      {checkmark(400, 304, 18, p["accent"], p["cream"])}
    ''')


# =============================================================================
# BOOK 136 — Tao Te Ching (7 scenes)
# =============================================================================

def _s136_01(pal: dict) -> str:
    """Il vecchio sul bufalo: sage riding buffalo through a mountain pass leaving a glowing scroll."""
    p = pal
    return wrap_svg(f'''
      <!-- Layered misty mountains -->
      <polygon points="0,336 168,148 342,336" fill="{p["shadow"]}" opacity="0.65"/>
      <polygon points="448,336 628,118 800,336" fill="{p["shadow"]}" opacity="0.65"/>
      <polygon points="184,336 392,196 616,336" fill="{p["bg_mid"]}" opacity="0.8"/>
      {floor_band(p, 336)}
      <!-- Setting sun orb -->
      {halo(222, 112, 68, p["accent"], 0.35, 0.16)}
      <circle cx="222" cy="112" r="36" fill="{p["accent"]}"/>
      <!-- Mountain pass torii/arch gate on right -->
      <g transform="translate(612, 198)">
        <rect x="-48" y="0" width="14" height="138" fill="{p["cream"]}" opacity="0.85"/>
        <rect x="34" y="0" width="14" height="138" fill="{p["cream"]}" opacity="0.85"/>
        <rect x="-66" y="-12" width="132" height="18" rx="4" fill="{p["cream"]}"/>
        <rect x="-56" y="24" width="112" height="10" rx="3" fill="{p["accent"]}"/>
      </g>
      <!-- Water buffalo silhouette heading west -->
      <g transform="translate(362, 268)">
        <ellipse cx="0" cy="0" rx="74" ry="38" fill="{p["cream"]}"/>
        <circle cx="-72" cy="-12" r="24" fill="{p["cream"]}"/>
        <!-- Sweeping curved horns -->
        <path d="M -68 -32 Q -52 -66 -32 -48" fill="none" stroke="{p["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <rect x="-48" y="22" width="14" height="46" rx="5" fill="{p["cream"]}"/>
        <rect x="-18" y="24" width="14" height="44" rx="5" fill="{p["cream"]}"/>
        <rect x="26" y="24" width="14" height="44" rx="5" fill="{p["cream"]}"/>
        <rect x="52" y="22" width="14" height="46" rx="5" fill="{p["cream"]}"/>
        <!-- Elder sage seated calmly on back -->
        <circle cx="8" cy="-64" r="16" fill="{p["accent"]}"/>
        <path d="M -14 -26 Q 8 -50 30 -26 Z" fill="{p["accent"]}"/>
      </g>
      <!-- Luminous rolled bamboo scroll left at gate -->
      <g transform="translate(534, 294)">
        <rect x="0" y="0" width="44" height="22" rx="6" fill="{p["accent"]}"/>
        <circle cx="0" cy="11" r="11" fill="{p["cream"]}"/>
        <circle cx="44" cy="11" r="11" fill="{p["cream"]}"/>
      </g>
    ''')


def _s136_02(pal: dict) -> str:
    """L'acqua: soft flowing water gently wearing a smooth channel straight through hard rock."""
    p = pal
    return wrap_svg(f'''
      <!-- Huge angular dark boulder split smoothly by gentle water -->
      <polygon points="104,386 158,158 318,128 344,386" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      <polygon points="456,386 482,128 656,162 706,386" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      <!-- Soft flowing ribbon waterfall carving right down the center -->
      <path d="M 358 36 C 330 116 382 192 346 296 L 454 296 C 418 192 470 116 442 36 Z"
            fill="{p["cream"]}" opacity="0.86"/>
      <path d="M 382 36 C 362 124 402 194 378 296 L 422 296 C 398 194 438 124 418 36 Z"
            fill="{p["accent"]}" opacity="0.58"/>
      <!-- Quiet calm receiving pool below -->
      <ellipse cx="400" cy="364" rx="284" ry="42" fill="{p["accent_soft"]}" opacity="0.5"/>
      <ellipse cx="400" cy="364" rx="204" ry="26" fill="none" stroke="{p["cream"]}" stroke-width="2.5" opacity="0.65"/>
      <ellipse cx="400" cy="364" rx="116" ry="14" fill="none" stroke="{p["cream"]}" stroke-width="2.5" opacity="0.85"/>
    ''')


def _s136_03(pal: dict) -> str:
    """Agire senza forzare: graceful current sweeping a minimalist boat along vs broken rigid oar."""
    p = pal
    return wrap_svg(f'''
      <!-- Sweeping effortless wave currents (wu wei) -->
      <path d="M 40 162 Q 210 92 400 162 T 760 162" fill="none" stroke="{p["cream"]}" stroke-width="4" opacity="0.26"/>
      <path d="M 40 226 Q 210 156 400 226 T 760 226" fill="none" stroke="{p["accent"]}" stroke-width="6" opacity="0.68"/>
      <path d="M 40 290 Q 210 220 400 290 T 760 290" fill="none" stroke="{p["cream"]}" stroke-width="5" opacity="0.55"/>
      <path d="M 40 354 Q 210 284 400 354 T 760 354" fill="none" stroke="{p["muted"]}" stroke-width="4" opacity="0.38"/>
      <!-- Effortless crescent boat gliding smoothly with the curve -->
      <g transform="translate(468, 198) rotate(8)">
        {halo(0, -18, 72, p["accent"], 0.35, 0.14)}
        <path d="M -86 0 Q 0 46 86 0 Q 0 18 -86 0 Z" fill="{p["cream"]}"/>
        <circle cx="0" cy="-26" r="14" fill="{p["accent"]}"/>
        <path d="M -16 4 Q 0 -16 16 4 Z" fill="{p["accent"]}"/>
      </g>
      <!-- Broken rigid paddle left behind in lower eddy -->
      <g transform="translate(184, 326) rotate(-18)" opacity="0.58">
        <line x1="-58" y1="0" x2="-8" y2="0" stroke="{p["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="12" y1="6" x2="62" y2="-4" stroke="{p["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <ellipse cx="66" cy="-5" rx="22" ry="9" fill="{p["muted"]}"/>
      </g>
    ''')


def _s136_04(pal: dict) -> str:
    """La ruota e il vaso: triptych celebrating the useful empty space inside hub, vessel, and doorway."""
    p = pal
    import math
    spokes = "".join(
        f'<line x1="{172 + 28 * math.cos(math.radians(a)):.1f}" y1="{226 + 28 * math.sin(math.radians(a)):.1f}" '
        f'x2="{172 + 94 * math.cos(math.radians(a)):.1f}" y2="{226 + 94 * math.sin(math.radians(a)):.1f}" '
        f'stroke="{p["cream"]}" stroke-width="4"/>'
        for a in range(0, 360, 30)
    )
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- 1. Wheel with luminous empty hub -->
      <g>
        <circle cx="172" cy="226" r="94" fill="none" stroke="{p["cream"]}" stroke-width="8"/>
        {spokes}
        {halo(172, 226, 36, p["accent"], 0.6, 0.2)}
        <circle cx="172" cy="226" r="24" fill="{p["bg_dark"]}" stroke="{p["accent"]}" stroke-width="6"/>
      </g>
      <!-- 2. Ceramic vessel glowing from empty interior -->
      <g transform="translate(400, 228)">
        {halo(0, -14, 72, p["accent"], 0.45, 0.16)}
        <path d="M -38 -88 L 38 -88 L 28 -52 C 78 -32 82 54 44 106 L -44 106 C -82 54 -78 -32 -28 -52 Z"
              fill="{p["cream"]}" fill-opacity="0.9"/>
        <!-- Inner glowing void cutout -->
        <ellipse cx="0" cy="14" rx="40" ry="54" fill="{p["bg_dark"]}" stroke="{p["accent"]}" stroke-width="4"/>
      </g>
      <!-- 3. Arched doorway framing peaceful luminous void -->
      <g transform="translate(628, 228)">
        <rect x="-78" y="-108" width="156" height="236" rx="10" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <path d="M -46 128 L -46 -28 A 46 46 0 0 1 46 -28 L 46 128 Z" fill="{p["accent"]}" fill-opacity="0.88"/>
        <path d="M -28 128 L -28 -24 A 28 28 0 0 1 28 -24 L 28 128 Z" fill="{p["bg_dark"]}"/>
      </g>
    ''')


def _s136_05(pal: dict) -> str:
    """Il capo che non si vede: proud team holding triumph together while quiet leader fades behind."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Subtle translucent leader standing back behind mountain veil -->
      <g opacity="0.28">
        {figure(664, 152, p["cream"], 0.88)}
      </g>
      <path d="M 556 356 Q 624 220 756 266 L 756 356 Z" fill="{p["shadow"]}" opacity="0.52"/>
      <!-- Center radiant arch/trophy built together by the team -->
      {halo(328, 128, 88, p["accent"], 0.45, 0.16)}
      {star4(328, 124, 34, p["accent"])}
      <!-- Team silhouettes standing proudly united -->
      {figure(208, 198, p["cream"], 0.78)}
      {figure(328, 184, p["accent"], 0.84)}
      {figure(448, 198, p["cream"], 0.78)}
      <!-- Gentle curved bridge tying their shoulders -->
      <path d="M 184 226 Q 328 164 472 226" fill="none" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.55"/>
    ''')


def _s136_06(pal: dict) -> str:
    """Conoscere sé stessi: calm meditative figure reflecting as a luminous radiant inner sun in still water."""
    p = pal
    return wrap_svg(f'''
      <!-- Horizon waterline -->
      <rect x="0" y="256" width="800" height="194" fill="{p["shadow"]}" opacity="0.62"/>
      <line x1="60" y1="256" x2="740" y2="256" stroke="{p["cream"]}" stroke-width="2" opacity="0.45"/>
      <!-- Above: serene seated silhouette -->
      <g transform="translate(400, 178)">
        <circle cx="0" cy="-42" r="24" fill="{p["cream"]}"/>
        <path d="M -36 52 Q -26 -8 0 -8 Q 26 -8 36 52 Z" fill="{p["cream"]}"/>
        <ellipse cx="0" cy="60" rx="52" ry="18" fill="{p["cream"]}"/>
      </g>
      <!-- Below: radiant illuminated inner self reflection -->
      <g transform="translate(400, 338)">
        {halo(0, 0, 96, p["accent"], 0.55, 0.22)}
        <circle cx="0" cy="0" r="44" fill="{p["accent"]}"/>
        {star4(0, 0, 26, p["cream"])}
      </g>
      <!-- Concentric serene pond ripples -->
      <ellipse cx="400" cy="256" rx="110" ry="12" fill="none" stroke="{p["cream"]}" stroke-width="1.8" opacity="0.55"/>
      <ellipse cx="400" cy="256" rx="200" ry="20" fill="none" stroke="{p["accent"]}" stroke-width="1.8" opacity="0.45"/>
    ''')


def _s136_07(pal: dict) -> str:
    """Il primo passo: tiny sprout -> towering tree, earth mound -> pagoda, winding path -> first bright step."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Towering tree emerging from tiny sprout on left -->
      <g transform="translate(178, 366)">
        <rect x="-12" y="-176" width="24" height="176" rx="8" fill="{p["cream"]}" opacity="0.72"/>
        <circle cx="0" cy="-214" r="66" fill="{p["accent_soft"]}" opacity="0.65"/>
        <circle cx="-42" cy="-188" r="40" fill="{p["soft"]}" opacity="0.65"/>
        <circle cx="42" cy="-188" r="40" fill="{p["soft"]}" opacity="0.65"/>
        <!-- Tiny bright sprout at roots -->
        <line x1="28" y1="0" x2="28" y2="-32" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="18" cy="-26" rx="11" ry="6" transform="rotate(-32 18 -26)" fill="{p["accent"]}"/>
        <ellipse cx="38" cy="-26" rx="11" ry="6" transform="rotate(32 38 -26)" fill="{p["accent"]}"/>
      </g>
      <!-- Winding thousand-mile road starting with one radiant glowing first step -->
      <path d="M 380 366 C 380 282 548 268 486 196 C 452 156 544 126 576 92"
            fill="none" stroke="{p["cream"]}" stroke-width="6" stroke-dasharray="10 10" stroke-linecap="round" opacity="0.62"/>
      {halo(380, 344, 48, p["accent"], 0.65, 0.2)}
      <ellipse cx="380" cy="344" rx="22" ry="12" fill="{p["accent"]}"/>
      <!-- Stepped 9-tier-inspired minimal tower on right -->
      <g transform="translate(646, 366)">
        {"".join(f'<rect x="{-(62 - i * 6)}" y="{-(i + 1) * 28}" width="{(62 - i * 6) * 2}" height="24" rx="4" fill="{p["accent"] if i == 7 else p["cream"]}" opacity="{0.45 + i * 0.06:.2f}"/>' for i in range(8))}
        {star4(0, -248, 16, p["accent"])}
      </g>
    ''')


# =============================================================================
# BOOK 150 — Il secolo breve (7 scenes)
# =============================================================================

def _s150_01(pal: dict) -> str:
    """Il secolo breve: shorter highlighted era bracket nestled inside the wider ghosted century ruler."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Full outer ruler span (ghosted century) -->
      <line x1="78" y1="264" x2="722" y2="264" stroke="{p["muted"]}" stroke-width="5" stroke-dasharray="8 8" opacity="0.5"/>
      <line x1="78" y1="234" x2="78" y2="294" stroke="{p["muted"]}" stroke-width="4" opacity="0.5"/>
      <line x1="722" y1="234" x2="722" y2="294" stroke="{p["muted"]}" stroke-width="4" opacity="0.5"/>
      <!-- Highlighted shorter inner era bar -->
      <rect x="196" y="246" width="408" height="36" rx="8" fill="{p["accent"]}"/>
      <!-- Left pillar marker: war/broken arch -->
      <g transform="translate(196, 246)">
        <rect x="-14" y="-128" width="28" height="128" rx="4" fill="{p["cream"]}"/>
        <polygon points="-24,-128 0,-168 24,-128" fill="{p["accent"]}"/>
      </g>
      <!-- Right pillar marker: crumbling monolith blocks -->
      <g transform="translate(604, 246)">
        <rect x="-14" y="-92" width="28" height="92" rx="4" fill="{p["cream"]}"/>
        <rect x="-6" y="-124" width="22" height="22" rx="3" transform="rotate(18 5 -113)" fill="{p["accent"]}"/>
        <rect x="-26" y="-146" width="18" height="18" rx="3" transform="rotate(-14 -17 -137)" fill="{p["cream"]}" opacity="0.8"/>
      </g>
      <!-- Sweeping arch spanning the turbulent short century -->
      <path d="M 196 202 Q 400 72 604 202" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-dasharray="7 8" opacity="0.72"/>
      {star4(400, 128, 22, p["accent"])}
    ''')


def _s150_02(pal: dict) -> str:
    """Berlino 1933: young student walking past stark colonnades beneath streetlight holding bold newspaper."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Stark tall geometric colonnades receding -->
      {"".join(f'<rect x="{84 + i * 84}" y="72" width="38" height="284" fill="{p["shadow"]}" opacity="{0.78 - i * 0.08:.2f}"/>' for i in range(4))}
      <!-- Angled streetlamp casting sharp cone -->
      <rect x="614" y="64" width="12" height="292" fill="{p["cream"]}" opacity="0.85"/>
      <rect x="546" y="64" width="80" height="12" rx="4" fill="{p["cream"]}"/>
      <polygon points="560,76 598,76 668,356 320,356" fill="{p["accent"]}" opacity="0.16"/>
      <!-- Young witness figure holding folded newspaper -->
      {figure(456, 178, p["cream"], 0.88)}
      <g transform="translate(494, 248) rotate(-14)">
        <rect x="0" y="0" width="68" height="48" rx="4" fill="{p["cream"]}"/>
        <rect x="8" y="8" width="52" height="12" rx="2" fill="{p["accent"]}"/>
        <line x1="8" y1="28" x2="56" y2="28" stroke="{p["shadow"]}" stroke-width="3"/>
        <line x1="8" y1="36" x2="44" y2="36" stroke="{p["shadow"]}" stroke-width="3"/>
      </g>
    ''')


def _s150_03(pal: dict) -> str:
    """L'età della catastrofe: toppling classical columns and crashing zig-zag economic line."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Diagonal stark shadow beams -->
      <polygon points="0,0 180,0 440,376 180,376" fill="{p["shadow"]}" opacity="0.45"/>
      <!-- Standing then tilting then fallen classical pillars -->
      <rect x="122" y="138" width="56" height="238" rx="4" fill="{p["muted"]}"/>
      <rect x="268" y="156" width="56" height="228" rx="4" transform="rotate(24 296 368)" fill="{p["soft"]}"/>
      <rect x="404" y="294" width="212" height="52" rx="4" transform="rotate(8 510 320)" fill="{p["cream"]}" opacity="0.62"/>
      <!-- Sharp crashing zig-zag crisis line -->
      <polyline points="84,116 220,162 294,132 414,248 486,216 626,336 720,312"
                fill="none" stroke="{p["accent"]}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="734,308 704,296 710,328" fill="{p["accent"]}"/>
    ''')


def _s150_04(pal: dict) -> str:
    """L'età dell'oro: optimistic sunburst behind sleek mid-century car, home arch, and rising curve."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 344)}
      <!-- Radiant golden boom sunburst -->
      {halo(400, 224, 152, p["accent"], 0.42, 0.16)}
      <circle cx="400" cy="224" r="96" fill="{p["accent"]}"/>
      <!-- Mid-century modern flat-roof skyline silhouettes -->
      <rect x="116" y="198" width="118" height="146" rx="6" fill="{p["shadow"]}"/>
      <rect x="134" y="220" width="82" height="44" rx="4" fill="{p["cream"]}" opacity="0.72"/>
      <rect x="576" y="154" width="112" height="190" rx="6" fill="{p["shadow"]}"/>
      <rect x="598" y="178" width="28" height="32" rx="3" fill="{p["accent"]}"/>
      <rect x="640" y="178" width="28" height="32" rx="3" fill="{p["cream"]}"/>
      <!-- Sleek mid-century car silhouette driving forward -->
      <g transform="translate(400, 312)">
        <path d="M -112 22 L -96 -6 L -48 -12 L -16 -38 L 48 -38 L 78 -8 L 114 -4 L 118 22 Z" fill="{p["cream"]}"/>
        <circle cx="-64" cy="22" r="22" fill="{p["bg_dark"]}" stroke="{p["cream"]}" stroke-width="5"/>
        <circle cx="66" cy="22" r="22" fill="{p["bg_dark"]}" stroke="{p["cream"]}" stroke-width="5"/>
      </g>
      <!-- Rising prosperity curve arcing high -->
      <path d="M 104 294 Q 350 220 688 94" fill="none" stroke="{p["cream"]}" stroke-width="5" stroke-dasharray="9 8"/>
      <polygon points="704,88 674,84 684,110" fill="{p["cream"]}"/>
    ''')


def _s150_05(pal: dict) -> str:
    """La fine dei contadini: rural furrows & tiny field fading as silhouettes migrate into tall city."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {split_divider(p, 366, True)}
      <!-- LEFT: Empty plowed field furrows & lone wheat stalk -->
      <path d="M 48 356 Q 168 256 356 266" fill="none" stroke="{p["muted"]}" stroke-width="4"/>
      <path d="M 74 356 Q 198 286 356 298" fill="none" stroke="{p["muted"]}" stroke-width="4" opacity="0.72"/>
      <path d="M 118 356 Q 228 318 356 328" fill="none" stroke="{p["muted"]}" stroke-width="4" opacity="0.5"/>
      <!-- Small lone sun low over field -->
      <circle cx="152" cy="186" r="34" fill="{p["accent_soft"]}" opacity="0.72"/>
      <!-- Migration trail moving right into skyline -->
      <path d="M 276 262 Q 368 232 454 252" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="7 7"/>
      <polygon points="468,255 446,240 442,266" fill="{p["accent"]}"/>
      <!-- RIGHT: Dense rising city towers -->
      <rect x="444" y="168" width="68" height="188" fill="{p["shadow"]}"/>
      <rect x="520" y="96" width="84" height="260" fill="{p["cream"]}"/>
      <rect x="614" y="138" width="76" height="218" fill="{p["accent"]}"/>
      <rect x="698" y="198" width="54" height="158" fill="{p["muted"]}"/>
      <!-- Warm glowing windows -->
      {"".join(f'<rect x="538" y="{y}" width="18" height="18" rx="2" fill="{p["bg_dark"]}"/><rect x="568" y="{y}" width="18" height="18" rx="2" fill="{p["accent"]}"/>' for y in range(122, 310, 38))}
    ''')


def _s150_06(pal: dict) -> str:
    """La frana: shining plateau fracturing into falling landslide blocks alongside oil drop & gauge."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 386)}
      <!-- Solid high plateau breaking off at cliff edge -->
      <rect x="68" y="164" width="292" height="222" rx="8" fill="{p["cream"]}" opacity="0.88"/>
      <!-- Fractured sliding slabs tumbling downward -->
      <rect x="386" y="194" width="82" height="62" rx="6" transform="rotate(14 427 225)" fill="{p["soft"]}"/>
      <rect x="478" y="256" width="96" height="58" rx="6" transform="rotate(28 526 285)" fill="{p["muted"]}"/>
      <rect x="588" y="318" width="118" height="54" rx="6" transform="rotate(8 647 345)" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2"/>
      <!-- Large oil drop symbol accented in crisis -->
      <path d="M 556 84 C 556 84 606 146 606 178 A 50 50 0 0 1 506 178 C 506 146 556 84 556 84 Z"
            fill="{p["accent"]}"/>
      <path d="M 538 184 A 24 24 0 0 0 554 206" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
      <!-- Cracked fracture line across plateau edge -->
      <polyline points="354,164 334,218 362,272 342,334" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linejoin="round"/>
    ''')


def _s150_07(pal: dict) -> str:
    """La fine dell'Unione Sovietica: monumental monolith quietly dissolving into floating open-sky blocks."""
    p = pal
    floating = [
        (468, 92, 34, 24, 18), (528, 126, 28, 22, -22),
        (434, 148, 24, 20, 32), (596, 98, 20, 18, -12),
        (562, 168, 32, 24, 14), (642, 154, 18, 16, 40),
        (488, 198, 28, 20, -16), (618, 222, 22, 18, 24),
    ]
    blocks = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" transform="rotate({r} {x + w/2} {y + h/2})" '
        f'fill="{p["accent"] if i % 2 == 0 else p["cream"]}" opacity="{0.9 - i * 0.06:.2f}"/>'
        for i, (x, y, w, h, r) in enumerate(floating)
    )
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Calm open sky halo emerging where superpower once stood -->
      {halo(526, 178, 152, p["accent"], 0.32, 0.12)}
      <!-- Solid half of monumental wall remaining on left -->
      <rect x="136" y="132" width="218" height="224" rx="6" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <polygon points="354,132 426,192 388,246 436,296 354,356" fill="{p["muted"]}" opacity="0.72"/>
      <!-- Dissolving geometric blocks drifting freely upward -->
      {blocks}
    ''')


# =============================================================================
# BOOK 170 — La scienza dello storytelling (7 scenes)
# =============================================================================

def _s170_01(pal: dict) -> str:
    """Il cervello narratore: head profile containing a luminous miniature theater stage inside."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 386)}
      {halo(400, 212, 168, p["accent"], 0.35, 0.12)}
      <!-- Clean minimalist human profile silhouette -->
      <path d="M 276 386 L 276 286 C 244 268 232 230 232 192 C 232 108 308 58 400 58 C 488 58 538 112 538 186 L 568 228 L 538 242 L 536 282 C 534 310 508 326 474 326 L 444 386 Z"
            fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Miniature illuminated theater arch inside the mind -->
      <rect x="296" y="114" width="194" height="148" rx="16" fill="{p["bg_mid"]}" stroke="{p["accent"]}" stroke-width="4"/>
      <!-- Tiny hills, crescent moon, & winding story path inside -->
      <circle cx="446" cy="154" r="18" fill="{p["accent"]}"/>
      <path d="M 298 228 Q 348 176 410 218 T 488 214 L 488 260 L 298 260 Z" fill="{p["soft"]}" opacity="0.65"/>
      <path d="M 328 260 Q 388 228 432 198" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-dasharray="5 5"/>
      <circle cx="432" cy="198" r="7" fill="{p["cream"]}"/>
    ''')


def _s170_02(pal: dict) -> str:
    """Il cambiamento inatteso: uniform row of calm pillars interrupted by one bright opening door."""
    p = pal
    cols = []
    for i in range(6):
        x = 92 + i * 108
        if i == 3:
            cols.append(
                f'{halo(x + 34, 214, 96, p["accent"], 0.65, 0.2)}'
                f'<rect x="{x - 6}" y="96" width="80" height="260" rx="8" fill="{p["accent"]}" transform="rotate(-10 {x + 34} 226)"/>'
                f'{star4(x + 34, 152, 22, p["cream"])}'
            )
        else:
            cols.append(
                f'<rect x="{x}" y="138" width="64" height="218" rx="6" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5" opacity="0.72"/>'
            )
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {"".join(cols)}
      <!-- Attention ripple arcs pulsing out from the unexpected change -->
      <circle cx="450" cy="214" r="128" fill="none" stroke="{p["accent"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.5"/>
    ''')


def _s170_03(pal: dict) -> str:
    """Il difetto del protagonista: coin-ringed Scrooge figure opened by three spirit halos."""
    p = pal
    import math
    spirits = [(224, 118), (400, 78), (576, 118)]
    spirit_svg = "".join(
        f'{halo(x, y, 42, p["accent"], 0.55, 0.2)}<circle cx="{x}" cy="{y}" r="18" fill="{p["cream"]}"/>'
        + f'<line x1="{x}" y1="{y + 22}" x2="400" y2="232" stroke="{p["accent"]}" stroke-width="3" stroke-dasharray="5 7" opacity="0.6"/>'
        for x, y in spirits
    )
    coins = "".join(
        f'<circle cx="{400 + 132 * math.cos(math.radians(a)):.1f}" cy="{276 + 52 * math.sin(math.radians(a)):.1f}" '
        f'r="16" fill="{p["muted"]}" stroke="{p["cream"]}" stroke-width="2" opacity="0.7"/>'
        for a in range(15, 360, 45)
    )
    return wrap_svg(f'''
      {floor_band(p, 376)}
      {spirit_svg}
      <!-- Heavy ring of limiting coin conviction around protagonist -->
      {coins}
      {figure(400, 206, p["cream"], 0.84)}
      <!-- Inner bright crack/transformation spark at chest -->
      {star4(400, 266, 18, p["accent"])}
    ''')


def _s170_04(pal: dict) -> str:
    """Il vuoto da riempire: luminous puzzle wall with one suspended missing piece creating curiosity."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 378)}
      <!-- Solid frame of known story pieces -->
      <rect x="148" y="102" width="160" height="118" rx="12" fill="{p["soft"]}" stroke="{p["shadow"]}" stroke-width="6"/>
      <rect x="320" y="102" width="160" height="118" rx="12" fill="{p["cream"]}" opacity="0.86" stroke="{p["shadow"]}" stroke-width="6"/>
      <rect x="492" y="102" width="160" height="118" rx="12" fill="{p["soft"]}" stroke="{p["shadow"]}" stroke-width="6"/>
      <rect x="148" y="232" width="160" height="118" rx="12" fill="{p["cream"]}" opacity="0.86" stroke="{p["shadow"]}" stroke-width="6"/>
      <rect x="492" y="232" width="160" height="118" rx="12" fill="{p["cream"]}" opacity="0.86" stroke="{p["shadow"]}" stroke-width="6"/>
      <!-- Glowing empty information gap waiting to be filled -->
      <rect x="320" y="232" width="160" height="118" rx="12" fill="{p["bg_dark"]}" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <!-- Floating glowing answer piece drawn gently toward the gap -->
      <g transform="translate(400, 204)">
        {halo(0, 0, 56, p["accent"], 0.55, 0.2)}
        <rect x="-36" y="-26" width="72" height="52" rx="10" fill="{p["accent"]}"/>
        <circle cx="0" cy="-26" r="14" fill="{p["accent"]}"/>
        <circle cx="36" cy="0" r="14" fill="{p["accent"]}"/>
      </g>
      <!-- Downward magnetic trajectory arc -->
      <path d="M 400 248 L 400 296" stroke="{p["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="400,316 384,290 416,290" fill="{p["cream"]}"/>
    ''')


def _s170_05(pal: dict) -> str:
    """Giochi di status: tiered podium staircase showing rising & falling character status arcs."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 376)}
      <!-- Dramatic tiered status podiums -->
      <rect x="128" y="286" width="136" height="90" rx="8" fill="{p["muted"]}"/>
      <rect x="332" y="168" width="136" height="208" rx="8" fill="{p["cream"]}"/>
      <rect x="536" y="238" width="136" height="138" rx="8" fill="{p["soft"]}"/>
      <!-- Characters standing at differing status heights -->
      {figure(196, 198, p["cream"], 0.62, 0.78)}
      {figure(400, 82, p["accent"], 0.66)}
      {figure(604, 152, p["cream"], 0.62, 0.85)}
      <!-- Crown orb over top status peak -->
      {halo(400, 48, 36, p["accent"], 0.45, 0.16)}
      <polygon points="380,54 386,34 400,46 414,34 420,54" fill="{p["accent"]}"/>
      <!-- Dynamic status swap arcs -->
      <path d="M 224 180 Q 290 88 362 96" fill="none" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <path d="M 442 98 Q 524 88 574 148" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-dasharray="7 6" opacity="0.72"/>
    ''')


def _s170_06(pal: dict) -> str:
    """I dettagli specifici: vague empty box vs vivid parlor window with drooping curtains & stopped clock."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 372)}
      {split_divider(p, 386, True)}
      <!-- LEFT: Vague flat featureless rectangle -->
      <g transform="translate(88, 118)" opacity="0.5">
        <rect x="0" y="0" width="218" height="218" rx="14" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <line x1="48" y1="98" x2="170" y2="98" stroke="{p["muted"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="68" y1="128" x2="150" y2="128" stroke="{p["muted"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Specific concrete scene — window with parted drooping curtains + stopped clock -->
      <g transform="translate(454, 92)">
        {halo(138, 124, 134, p["accent"], 0.32, 0.12)}
        <!-- Tall window frame -->
        <rect x="26" y="18" width="156" height="214" rx="8" fill="{p["bg_mid"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <line x1="104" y1="18" x2="104" y2="232" stroke="{p["cream"]}" stroke-width="3"/>
        <line x1="26" y1="125" x2="182" y2="125" stroke="{p["cream"]}" stroke-width="3"/>
        <!-- Slanted warm afternoon sunbeam through window -->
        <polygon points="34,26 174,26 174,174 34,224" fill="{p["accent"]}" opacity="0.2"/>
        <!-- Heavy drooping curtains framing window -->
        <path d="M 22 14 L 78 14 Q 68 112 36 236 L 14 236 Z" fill="{p["accent"]}"/>
        <path d="M 186 14 L 130 14 Q 140 112 172 236 L 194 236 Z" fill="{p["accent"]}"/>
        <!-- Clock stopped precisely at 5 o'clock -->
        <circle cx="242" cy="134" r="46" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <line x1="242" y1="134" x2="242" y2="102" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="242" y1="134" x2="258" y2="162" stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="242" cy="134" r="5" fill="{p["cream"]}"/>
      </g>
    ''')


def _s170_07(pal: dict) -> str:
    """Leggere la mente degli altri: two facing profiles bridged by warm empathy revealing mirrored inner light."""
    p = pal
    return wrap_svg(f'''
      {floor_band(p, 386)}
      {halo(400, 198, 146, p["accent"], 0.35, 0.12)}
      <!-- Left human profile facing right -->
      <path d="M 96 386 L 96 290 C 82 260 80 220 92 184 C 110 124 166 96 226 106 C 276 114 304 156 306 206 L 328 242 L 302 256 L 298 292 C 294 316 268 326 242 326 L 222 386 Z"
            fill="{p["cream"]}"/>
      <!-- Right human profile facing left -->
      <path d="M 704 386 L 704 290 C 718 260 720 220 708 184 C 690 124 634 96 574 106 C 524 114 496 156 494 206 L 472 242 L 498 256 L 502 292 C 506 316 532 326 558 326 L 578 386 Z"
            fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Mirrored glowing inner heart/star visible in both minds -->
      <circle cx="204" cy="196" r="32" fill="{p["accent"]}"/>
      {star4(204, 196, 18, p["cream"])}
      <circle cx="596" cy="196" r="32" fill="{p["accent"]}"/>
      {star4(596, 196, 18, p["cream"])}
      <!-- Warm sightline & empathy arcs bridging between their gazes -->
      <path d="M 326 184 Q 400 132 474 184" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="8 7" stroke-linecap="round"/>
      <path d="M 474 226 Q 400 278 326 226" fill="none" stroke="{p["cream"]}" stroke-width="4" stroke-dasharray="8 7" stroke-linecap="round"/>
    ''')


SCENES_BY_BOOK = {
    78: [
        _s078_01, _s078_02, _s078_03, _s078_04, _s078_05,
        _s078_06, _s078_07, _s078_08, _s078_09, _s078_10,
    ],
    99: [
        _s099_01, _s099_02, _s099_03, _s099_04, _s099_05, _s099_06, _s099_07,
    ],
    116: [
        _s116_01, _s116_02, _s116_03, _s116_04, _s116_05, _s116_06, _s116_07,
    ],
    136: [
        _s136_01, _s136_02, _s136_03, _s136_04, _s136_05, _s136_06, _s136_07,
    ],
    150: [
        _s150_01, _s150_02, _s150_03, _s150_04, _s150_05, _s150_06, _s150_07,
    ],
    170: [
        _s170_01, _s170_02, _s170_03, _s170_04, _s170_05, _s170_06, _s170_07,
    ],
}
