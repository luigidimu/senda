import math
from .base import (
    derive_palette,
    blend,
    wrap_svg,
    floor_band,
    split_divider,
    halo,
    figure,
    gear,
    jar,
    checkmark,
    star4,
)


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 188 — John Gottman & Nan Silver (The Seven Principles for Making Marriage Work)
# ─────────────────────────────────────────────────────────────────────────────

def _s188_01(pal: dict) -> str:
    """Love map acting as a glowing protective canopy/net over a couple in a storm."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Storm cloud & angled rain overhead -->
      <path d="M 164 118 Q 168 74 218 74 Q 248 44 306 54 Q 354 34 402 58 Q 452 38 504 60 Q 558 46 592 80 Q 636 86 632 126 Q 628 148 594 148 L 204 148 Q 164 146 164 118 Z"
            fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      {"".join(f'<line x1="{x}" y1="158" x2="{x - 16}" y2="196" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.55"/>' for x in range(196, 616, 44))}
      <!-- Protective arched folded love-map canopy -->
      {halo(400, 260, 152, pal["accent"], 0.34, 0.12)}
      <path d="M 192 252 Q 400 132 608 252 L 584 268 Q 400 164 216 268 Z"
            fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- Map fold creases & pins on canopy -->
      <line x1="296" y1="212" x2="296" y2="246" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.35"/>
      <line x1="400" y1="184" x2="400" y2="226" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.35"/>
      <line x1="504" y1="212" x2="504" y2="246" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.35"/>
      <polyline points="254,232 332,208 400,204 472,210 546,232"
                fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <circle cx="254" cy="232" r="7" fill="{pal["accent"]}"/>
      <circle cx="400" cy="204" r="9" fill="{pal["accent"]}"/>
      <circle cx="546" cy="232" r="7" fill="{pal["accent"]}"/>
      <!-- Safety net arc under canopy -->
      <path d="M 244 358 Q 400 398 556 358" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3" stroke-dasharray="7 6" opacity="0.75"/>
      <!-- Two calm figures sheltered together -->
      {figure(352, 244, pal["cream"], 0.78)}
      {figure(448, 244, pal["accent"], 0.78)}
    ''')


def _s188_02(pal: dict) -> str:
    """Couple turning toward a small bird perched outside the window, phone set aside."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Tall window frame centered-right -->
      <rect x="348" y="64" width="328" height="236" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <line x1="512" y1="64" x2="512" y2="300" stroke="{pal["cream"]}" stroke-width="3" opacity="0.6"/>
      <line x1="348" y1="184" x2="676" y2="184" stroke="{pal["cream"]}" stroke-width="3" opacity="0.6"/>
      <!-- Sky glow & moon inside window -->
      <circle cx="606" cy="116" r="24" fill="{pal["accent_soft"]}" opacity="0.55"/>
      <!-- Branch & perched luminous bird -->
      <path d="M 352 172 Q 440 162 548 148" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      {halo(464, 134, 48, pal["accent"], 0.55, 0.2)}
      <ellipse cx="464" cy="140" rx="22" ry="13" fill="{pal["accent"]}"/>
      <circle cx="484" cy="128" r="10" fill="{pal["accent"]}"/>
      <polygon points="494,126 508,131 494,134" fill="{pal["cream"]}"/>
      <polygon points="444,142 422,154 446,150" fill="{pal["accent_soft"]}"/>
      <circle cx="486" cy="126" r="2.5" fill="{pal["shadow"]}"/>
      <!-- Window sill -->
      <rect x="328" y="298" width="368" height="14" rx="5" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Side table with phone face-down (set aside) -->
      <rect x="86" y="274" width="118" height="12" rx="4" fill="{pal["muted"]}"/>
      <rect x="104" y="286" width="12" height="86" fill="{pal["shadow"]}"/>
      <rect x="176" y="286" width="12" height="86" fill="{pal["shadow"]}"/>
      <rect x="116" y="260" width="56" height="10" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Two figures turned warmly toward window -->
      {figure(244, 174, pal["cream"], 0.92)}
      {figure(322, 182, pal["accent"], 0.88)}
      <!-- Connection arc linking gaze to bird -->
      <path d="M 272 162 Q 368 118 446 132" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.8"/>
      <path d="M 342 174 Q 402 146 446 140" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.7"/>
      {star4(548, 108, 10, pal["cream"])}
    ''')


def _s188_03(pal: dict) -> str:
    """Protective luminous shield deflecting four sharp dark arrow/spear threats."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Four dark jagged bolts (the four horsemen) coming from left -->
      <g opacity="0.88">
        <polygon points="74,98 258,128 242,114 294,142 234,144 250,136 74,116" fill="{pal["muted"]}"/>
        <polygon points="64,174 242,190 226,178 278,198 220,206 234,196 64,190" fill="{pal["soft"]}"/>
        <polygon points="82,254 246,248 232,238 282,250 232,268 246,258 82,272" fill="{pal["muted"]}"/>
        <polygon points="104,328 264,300 248,292 298,296 254,320 266,308 104,344" fill="{pal["soft"]}"/>
      </g>
      <!-- Deflection spark ticks on shield edge -->
      {star4(328, 134, 12, pal["accent"])}
      {star4(312, 198, 10, pal["cream"])}
      {star4(314, 256, 12, pal["accent"])}
      {star4(334, 308, 9, pal["cream"])}
      <!-- Bold curved protective shield arc -->
      <path d="M 382 78 C 282 146 282 302 382 368" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <path d="M 398 96 C 314 156 314 290 398 350" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
      <!-- Calm glowing heart & bond protected on right -->
      {halo(536, 224, 126, pal["accent"], 0.4, 0.16)}
      <path d="M 536 288 C 446 230 442 156 496 146 C 520 142 532 162 536 176 C 540 162 552 142 576 146 C 630 156 626 230 536 288 Z"
            fill="{pal["accent"]}"/>
      <path d="M 536 266 C 474 226 472 178 506 172 C 522 169 532 182 536 192 C 540 182 550 169 566 172 C 600 178 598 226 536 266 Z"
            fill="{pal["cream"]}" opacity="0.28"/>
      {checkmark(536, 208, 22, pal["cream"], pal["shadow"])}
    ''')


def _s188_04(pal: dict) -> str:
    """Balance scale: five glowing positive smile/heart tokens outweighing one negative spark."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Pedestal base -->
      <polygon points="342,378 458,378 432,346 368,346" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="390" y="138" width="20" height="208" rx="6" fill="{pal["cream"]}"/>
      <circle cx="400" cy="126" r="18" fill="{pal["accent"]}"/>
      <!-- Gently tilted balance beam (heavier warm right side) -->
      <line x1="176" y1="128" x2="624" y2="168" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Left pan (1 small muted token) -->
      <line x1="176" y1="128" x2="128" y2="236" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="176" y1="128" x2="224" y2="236" stroke="{pal["muted"]}" stroke-width="3"/>
      <path d="M 110 236 Q 176 268 242 236 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <circle cx="176" cy="212" r="22" fill="{pal["muted"]}"/>
      <line x1="164" y1="220" x2="188" y2="220" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="168" cy="206" r="3" fill="{pal["shadow"]}"/>
      <circle cx="184" cy="206" r="3" fill="{pal["shadow"]}"/>
      <!-- Right pan (5 radiant glowing tokens) -->
      {halo(624, 240, 118, pal["accent"], 0.36, 0.14)}
      <line x1="624" y1="168" x2="548" y2="294" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="624" y1="168" x2="700" y2="294" stroke="{pal["accent"]}" stroke-width="3"/>
      <path d="M 526 294 Q 624 334 722 294 Z" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- 5 stacked smiling/positive orbs -->
      <circle cx="578" cy="274" r="22" fill="{pal["cream"]}"/>
      <circle cx="624" cy="274" r="22" fill="{pal["accent_soft"]}"/>
      <circle cx="670" cy="274" r="22" fill="{pal["cream"]}"/>
      <circle cx="601" cy="236" r="22" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="647" cy="236" r="22" fill="{pal["cream"]}"/>
      <path d="M 570 278 Q 578 286 586 278" fill="none" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 616 278 Q 624 286 632 278" fill="none" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 662 278 Q 670 286 678 278" fill="none" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 593 240 Q 601 248 609 240" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 639 240 Q 647 248 655 240" fill="none" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s188_05(pal: dict) -> str:
    """Harsh spiky accusation over kitchen sink vs soft rounded wave inviting collaboration."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Harsh startup - jagged speech spikes & closed posture -->
      <rect x="76" y="286" width="248" height="16" rx="4" fill="{pal["muted"]}"/>
      <rect x="132" y="264" width="64" height="22" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="104,132 146,110 156,134 198,98 206,134 252,116 232,158 268,184 218,184 212,216 176,184 128,196 140,162 96,158"
               fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-linejoin="round"/>
      {figure(292, 186, pal["muted"], 0.8)}
      <line x1="258" y1="196" x2="258" y2="278" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" opacity="0.7"/>
      <!-- RIGHT: Soft startup - gentle luminous bubble & two helping hands/figures -->
      {halo(600, 148, 86, pal["accent"], 0.4, 0.14)}
      <rect x="476" y="286" width="248" height="16" rx="4" fill="{pal["cream"]}"/>
      <!-- Clean stacked plates -->
      <ellipse cx="600" cy="280" rx="34" ry="8" fill="{pal["cream"]}"/>
      <ellipse cx="600" cy="272" rx="34" ry="8" fill="{pal["accent_soft"]}"/>
      <ellipse cx="600" cy="264" rx="34" ry="8" fill="{pal["cream"]}"/>
      <!-- Soft rounded speech cloud -->
      <rect x="520" y="96" width="160" height="72" rx="34" fill="{pal["accent"]}"/>
      <circle cx="566" cy="132" r="7" fill="{pal["cream"]}"/>
      <circle cx="600" cy="132" r="7" fill="{pal["cream"]}"/>
      <circle cx="634" cy="132" r="7" fill="{pal["cream"]}"/>
      {figure(506, 188, pal["cream"], 0.8)}
      {figure(694, 188, pal["accent"], 0.8)}
    ''')


def _s188_06(pal: dict) -> str:
    """Two different vacation wishes (sea waves + art-city domes) united in a balanced split circle."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Large balanced yin-yang style split circle backdrop -->
      <circle cx="400" cy="210" r="144" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="400" y1="66" x2="400" y2="354" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Left half: calm sea waves & warm sun -->
      <circle cx="332" cy="146" r="28" fill="{pal["accent"]}"/>
      <path d="M 272 222 Q 308 196 344 222 T 396 222" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 278 262 Q 314 238 350 262 T 396 262" fill="none" stroke="{pal["accent_soft"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Right half: classic art-city domes & arched tower -->
      <path d="M 426 276 L 426 196 A 34 34 0 0 1 494 196 L 494 276 Z" fill="{pal["cream"]}"/>
      <rect x="454" y="138" width="12" height="24" rx="4" fill="{pal["accent"]}"/>
      <circle cx="460" cy="134" r="6" fill="{pal["accent"]}"/>
      <rect x="488" y="218" width="38" height="58" rx="4" fill="{pal["accent_soft"]}"/>
      <path d="M 446 276 L 446 238 A 14 14 0 0 1 474 238 L 474 276 Z" fill="{pal["shadow"]}"/>
      <!-- Shared suitcase balanced dead center underneath -->
      {halo(400, 342, 46, pal["accent"], 0.45, 0.16)}
      <rect x="348" y="314" width="104" height="62" rx="10" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 380 314 L 380 298 Q 380 290 390 290 L 410 290 Q 420 290 420 298 L 420 314"
            fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="376" y1="314" x2="376" y2="376" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.45"/>
      <line x1="424" y1="314" x2="424" y2="376" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.45"/>
      <!-- Two figures on outer sides nodding inward -->
      {figure(148, 198, pal["cream"], 0.88)}
      {figure(652, 198, pal["accent"], 0.88)}
      <path d="M 192 184 Q 230 162 256 178" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.65"/>
      <path d="M 608 184 Q 570 162 544 178" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.75"/>
    ''')


def _s188_07(pal: dict) -> str:
    """Pause emblem calming a frantic heartbeat line into a serene smooth wave above a park walk."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Frantic jagged heartbeat entering from left -->
      <polyline points="58,186 108,186 128,128 152,252 178,96 204,268 228,142 254,218 278,186 318,186"
                fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Center glowing PAUSE disc -->
      {halo(400, 186, 108, pal["accent"], 0.5, 0.18)}
      <circle cx="400" cy="186" r="68" fill="{pal["accent"]}"/>
      <rect x="372" y="150" width="18" height="72" rx="6" fill="{pal["cream"]}"/>
      <rect x="410" y="150" width="18" height="72" rx="6" fill="{pal["cream"]}"/>
      <!-- Calm smooth sine wave exiting right -->
      <path d="M 482 186 Q 532 142 582 186 T 682 186 T 742 186"
            fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Small serene park trees & calm walking path below -->
      <circle cx="242" cy="316" r="24" fill="{pal["accent_soft"]}" opacity="0.7"/>
      <rect x="239" y="338" width="6" height="28" fill="{pal["muted"]}"/>
      <circle cx="556" cy="312" r="28" fill="{pal["accent_soft"]}" opacity="0.7"/>
      <rect x="553" y="338" width="6" height="28" fill="{pal["muted"]}"/>
      <path d="M 180 398 Q 400 356 620 398" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="7 8" opacity="0.4"/>
      {figure(400, 304, pal["cream"], 0.42)}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 189 — Robert Cialdini (Pre-Suasion)
# ─────────────────────────────────────────────────────────────────────────────

def _s189_01(pal: dict) -> str:
    """Cold price list sheet vs warming memory vignette unlocking a glowing insurance shield."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Cold contract/clause list rejected -->
      <g opacity="0.58">
        <rect x="114" y="106" width="172" height="224" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="142" y="136" width="116" height="10" rx="4" fill="{pal["muted"]}"/>
        <rect x="142" y="168" width="96" height="8" rx="4" fill="{pal["muted"]}" opacity="0.7"/>
        <rect x="142" y="194" width="116" height="8" rx="4" fill="{pal["muted"]}" opacity="0.7"/>
        <rect x="142" y="220" width="84" height="8" rx="4" fill="{pal["muted"]}" opacity="0.7"/>
        <rect x="142" y="264" width="116" height="32" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="256" y1="88" x2="296" y2="128" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="296" y1="88" x2="256" y2="128" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Warm house memory droplet unlocking golden policy shield -->
      {halo(598, 210, 126, pal["accent"], 0.4, 0.14)}
      <!-- Thought bubble showing small house with leak/spark -->
      <ellipse cx="526" cy="144" rx="74" ry="52" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="494,146 526,118 558,146" fill="{pal["cream"]}"/>
      <rect x="504" y="146" width="44" height="28" fill="{pal["cream"]}"/>
      <path d="M 526 154 C 520 162 520 170 526 170 C 532 170 532 162 526 154 Z" fill="{pal["accent"]}"/>
      <!-- Golden arrow into protective shield -->
      <path d="M 564 196 Q 594 212 604 240" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="622,228 686,254 686,308 C 686,342 652,366 622,374 C 592,366 558,342 558,308 L 558,254 Z"
               fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {checkmark(622, 302, 22, pal["cream"], pal["shadow"])}
    ''')


def _s189_02(pal: dict) -> str:
    """Single spotlight beam illuminating warehouse boxes while other departments fade in shadow."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Overhead projector lamp -->
      <rect x="358" y="42" width="84" height="28" rx="8" fill="{pal["cream"]}"/>
      <polygon points="376,70 424,70 518,366 282,366" fill="{pal["accent"]}" opacity="0.24"/>
      <polygon points="384,70 416,70 486,366 314,366" fill="{pal["cream"]}" opacity="0.1"/>
      <!-- Left dim department (orders gear) -->
      <g opacity="0.28">
        {gear(162, 294, 48, 38, 8, pal["muted"], pal["bg_dark"])}
        <rect x="108" y="346" width="108" height="20" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Right dim department (truck wheel / transport) -->
      <g opacity="0.28">
        <rect x="572" y="274" width="128" height="62" rx="8" fill="{pal["muted"]}"/>
        <circle cx="604" cy="348" r="18" fill="{pal["muted"]}"/>
        <circle cx="670" cy="348" r="18" fill="{pal["muted"]}"/>
      </g>
      <!-- Center illuminated warehouse boxes (focal = causal) -->
      {halo(400, 282, 86, pal["accent"], 0.45, 0.16)}
      <rect x="342" y="294" width="60" height="72" rx="5" fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
      <rect x="406" y="294" width="56" height="72" rx="5" fill="{pal["accent_soft"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
      <rect x="366" y="226" width="68" height="68" rx="5" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="366" y1="252" x2="434" y2="252" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>
    ''')


def _s189_03(pal: dict) -> str:
    """Compass & mountain path question priming a traveler toward a glowing mystery gift box."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Thought-horizon arch framing mountain trail -->
      <path d="M 106 320 A 154 154 0 0 1 398 320" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.88"/>
      <polygon points="146,320 226,184 294,320" fill="{pal["muted"]}" opacity="0.55"/>
      <polygon points="222,320 296,214 366,320" fill="{pal["accent_soft"]}" opacity="0.72"/>
      <!-- Winding trail up mountain -->
      <path d="M 192 320 Q 252 276 232 238 T 296 214" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <!-- Compass rose above -->
      {halo(252, 118, 42, pal["accent"], 0.45, 0.16)}
      <circle cx="252" cy="118" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <polygon points="252,96 258,118 252,140 246,118" fill="{pal["accent"]}"/>
      <!-- Flowing priming bridge arrow -->
      <path d="M 398 228 Q 456 176 516 220" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="532,228 504,204 498,236" fill="{pal["accent"]}"/>
      <!-- Glowing new product gift box waiting right -->
      {halo(618, 268, 108, pal["accent"], 0.45, 0.16)}
      <rect x="546" y="218" width="144" height="122" rx="14" fill="{pal["cream"]}"/>
      <rect x="536" y="198" width="164" height="28" rx="8" fill="{pal["accent"]}"/>
      <rect x="606" y="198" width="24" height="142" fill="{pal["accent"]}"/>
      <path d="M 618 198 C 584 152 552 178 584 198" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 618 198 C 652 152 684 178 652 198" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      {star4(702, 168, 14, pal["cream"])}
    ''')


def _s189_04(pal: dict) -> str:
    """Two identical wine bottles backed by soft clouds (comfort) vs glittering coins (price)."""
    def _bottle(cx: float, col: str) -> str:
        return (
            f'<rect x="{cx - 10}" y="142" width="20" height="58" rx="4" fill="{col}"/>'
            f'<path d="M {cx - 10} 196 Q {cx - 32} 214 {cx - 32} 244 L {cx - 32} 336 Q {cx - 32} 348 {cx - 20} 348 '
            f'L {cx + 20} 348 Q {cx + 32} 348 {cx + 32} 336 L {cx + 32} 244 Q {cx + 32} 214 {cx + 10} 196 Z" fill="{col}"/>'
            f'<rect x="{cx - 24}" y="254" width="48" height="46" rx="4" fill="{pal["cream"]}" opacity="0.88"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Left framed backdrop: soft floating clouds -->
      <rect x="88" y="64" width="268" height="296" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 118 168 Q 124 134 162 134 Q 186 112 222 126 Q 252 114 274 142 Q 302 146 296 172 Z" fill="{pal["cream"]}" opacity="0.22"/>
      <path d="M 176 236 Q 182 208 214 208 Q 238 190 266 204 Q 294 196 312 222 Q 332 226 326 246 Z" fill="{pal["cream"]}" opacity="0.22"/>
      {_bottle(222, pal["accent_soft"])}
      <!-- Right framed backdrop: gleaming stacked coins -->
      <rect x="444" y="64" width="268" height="296" rx="18" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {"".join(f'<circle cx="{cx}" cy="{cy}" r="18" fill="{pal["accent"]}" opacity="0.34" stroke="{pal["accent"]}" stroke-width="2"/>' for cx, cy in [(492,130),(536,118),(662,132),(628,176),(498,216),(668,242)])}
      {_bottle(578, pal["accent_soft"])}
      <!-- Center equals mark showing identical bottles -->
      <rect x="382" y="204" width="36" height="8" rx="4" fill="{pal["cream"]}"/>
      <rect x="382" y="222" width="36" height="8" rx="4" fill="{pal["cream"]}"/>
    ''')


def _s189_05(pal: dict) -> str:
    """Envelopes only during sharp market drops vs steady calm regular envelope rhythm."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Steep drop line with alarming red/muted mail icons only at bottoms -->
      <polyline points="68,144 134,148 176,278 232,208 288,318 346,246"
                fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <rect x="150" y="294" width="52" height="36" rx="5" fill="{pal["muted"]}"/>
      <polyline points="150,294 176,314 202,294" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
      <rect x="262" y="330" width="52" height="36" rx="5" fill="{pal["muted"]}"/>
      <polyline points="262,330 288,350 314,330" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
      <!-- RIGHT: Steady gentle upward wave with consistent warm envelopes -->
      <path d="M 454 252 Q 528 228 602 224 T 742 192"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      {"".join(
          f'<circle cx="{cx}" cy="{cy}" r="7" fill="{pal["cream"]}"/>'
          f'<rect x="{cx - 22}" y="{cy - 68}" width="44" height="30" rx="4" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>'
          f'<polyline points="{cx - 22},{cy - 68} {cx},{cy - 50} {cx + 22},{cy - 68}" fill="none" stroke="{pal["accent"]}" stroke-width="2.5"/>'
          for cx, cy in [(482, 246), (562, 232), (642, 218), (722, 198)]
      )}
      {checkmark(600, 316, 22, pal["accent"], pal["cream"])}
    ''')


def _s189_06(pal: dict) -> str:
    """Overlapping house/bookshop roofs showing shared identity inside a warm bookshelf scene."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Cozy vertical bookshop shelves on left and right edges -->
      <rect x="64" y="96" width="24" height="272" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
      <rect x="94" y="132" width="20" height="236" rx="4" fill="{pal["accent_soft"]}" opacity="0.5"/>
      <rect x="686" y="124" width="20" height="244" rx="4" fill="{pal["accent_soft"]}" opacity="0.5"/>
      <rect x="712" y="88" width="24" height="280" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
      <!-- Center overlapping Venn-circle house emblems -->
      {halo(400, 212, 134, pal["accent"], 0.35, 0.12)}
      <circle cx="332" cy="216" r="102" fill="{pal["cream"]}" fill-opacity="0.2" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="468" cy="216" r="102" fill="{pal["accent"]}" fill-opacity="0.24" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Small house roof drawn inside the shared intersection -->
      <polygon points="354,218 400,174 446,218" fill="{pal["cream"]}"/>
      <rect x="366" y="218" width="68" height="48" rx="4" fill="{pal["cream"]}"/>
      <rect x="388" y="236" width="24" height="30" rx="3" fill="{pal["accent"]}"/>
      {checkmark(400, 128, 22, pal["accent"], pal["cream"])}
    ''')


def _s189_07(pal: dict) -> str:
    """Round tasting table with glowing dish cloches sending happy recommendations outward."""
    orbit = [(210, 114), (590, 114), (174, 286), (626, 286)]
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Connecting radiating recommendation lines -->
      {"".join(f'<line x1="400" y1="214" x2="{ox}" y2="{oy}" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.72"/>' for ox, oy in orbit)}
      <!-- Central round tasting table -->
      {halo(400, 214, 114, pal["accent"], 0.42, 0.16)}
      <circle cx="400" cy="214" r="82" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Dish cloche dome inside center -->
      <path d="M 352 232 A 48 48 0 0 1 448 232 Z" fill="{pal["cream"]}"/>
      <rect x="342" y="232" width="116" height="10" rx="5" fill="{pal["accent"]}"/>
      <circle cx="400" cy="176" r="10" fill="{pal["accent"]}"/>
      <!-- Orbiting loyal guests nodding with tiny hearts/sparks -->
      {"".join(
          f'<circle cx="{ox}" cy="{oy}" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
          f'<circle cx="{ox}" cy="{oy - 7}" r="10" fill="{pal["accent"]}"/>'
          f'<path d="M {ox - 16} {oy + 18} A 16 14 0 0 1 {ox + 16} {oy + 18}" fill="{pal["cream"]}"/>'
          f'{star4(ox + 28, oy - 24, 9, pal["accent"])}'
          for ox, oy in orbit
      )}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 190 — Eugene M. Schwartz (Breakthrough Advertising)
# ─────────────────────────────────────────────────────────────────────────────

def _s190_01(pal: dict) -> str:
    """Flowing desire river cleanly guided by angled gates into a single glowing channel."""
    return wrap_svg(f'''
      <!-- Broad river waves flowing in from left -->
      <path d="M 48 112 Q 164 112 248 164 T 412 204" fill="none" stroke="{pal["accent_soft"]}" stroke-width="18" stroke-linecap="round" opacity="0.6"/>
      <path d="M 48 224 Q 178 224 274 224 T 412 224" fill="none" stroke="{pal["cream"]}" stroke-width="20" stroke-linecap="round" opacity="0.85"/>
      <path d="M 48 336 Q 164 336 248 284 T 412 244" fill="none" stroke="{pal["accent_soft"]}" stroke-width="18" stroke-linecap="round" opacity="0.6"/>
      <!-- Angled channel gates focusing stream -->
      <polygon points="274,78 308,78 446,184 412,184" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="274,372 308,372 446,266 412,266" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Concentrated luminous output jet -->
      {halo(640, 224, 96, pal["accent"], 0.45, 0.16)}
      <line x1="422" y1="224" x2="626" y2="224" stroke="{pal["accent"]}" stroke-width="32" stroke-linecap="round"/>
      <polygon points="698,224 612,174 612,274" fill="{pal["accent"]}"/>
      <!-- Small wellness/spine ease spark inside arrow head -->
      {star4(640, 224, 22, pal["cream"])}
    ''')


def _s190_02(pal: dict) -> str:
    """Five ascending awareness steps climbing from shadow toward a sunlit solar beacon."""
    steps = [
        (82, 316, 112, 64, pal["shadow"], pal["muted"], 0.45),
        (206, 266, 112, 114, pal["shadow"], pal["muted"], 0.65),
        (330, 216, 112, 164, pal["soft"], pal["cream"], 0.8),
        (454, 166, 112, 214, pal["accent_soft"], pal["cream"], 0.92),
        (578, 116, 134, 264, pal["accent"], pal["cream"], 1.0),
    ]
    blocks = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fc}" fill-opacity="{op}" stroke="{sc}" stroke-width="3"/>'
        for x, y, w, h, fc, sc, op in steps
    )
    return wrap_svg(f'''
      {floor_band(pal, 380)}
      {blocks}
      <!-- Subtle solar rays & sun above top fifth step -->
      {halo(645, 76, 54, pal["accent"], 0.5, 0.18)}
      <circle cx="645" cy="76" r="24" fill="{pal["cream"]}"/>
      <!-- Rising stepping dots connecting each stage -->
      <polyline points="138,292 262,242 386,192 510,142 645,76" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <circle cx="138" cy="292" r="8" fill="{pal["muted"]}"/>
      <circle cx="262" cy="242" r="9" fill="{pal["soft"]}"/>
      <circle cx="386" cy="192" r="10" fill="{pal["cream"]}"/>
      <circle cx="510" cy="142" r="11" fill="{pal["cream"]}"/>
    ''')


def _s190_03(pal: dict) -> str:
    """Crowded dim generic cream jars vs one hero jar revealing its active glowing droplet mechanism."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Crowd of identical dim shouting jars on left -->
      <g opacity="0.48">
        {jar(74, 212, 82, 150, pal["muted"], pal["shadow"])}
        {jar(172, 212, 82, 150, pal["muted"], pal["shadow"])}
        {jar(270, 212, 82, 150, pal["muted"], pal["shadow"])}
        <path d="M 96 176 L 114 146 L 136 176" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 194 176 L 212 146 L 234 176" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 292 176 L 310 146 L 332 176" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Hero luminous jar on right with magnifier lens showing unique droplet mechanism -->
      {halo(562, 240, 126, pal["accent"], 0.44, 0.16)}
      {jar(494, 178, 136, 184, pal["accent"], pal["shadow"], glow=True)}
      <circle cx="562" cy="268" r="46" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <path d="M 562 238 C 544 264 544 286 562 286 C 580 286 580 264 562 238 Z" fill="{pal["accent"]}"/>
      <line x1="596" y1="302" x2="656" y2="358" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      {star4(664, 148, 14, pal["accent"])}
    ''')


def _s190_04(pal: dict) -> str:
    """Compact bedroom wardrobe effortlessly gaining extra glowing closet width without breaking wall."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Solid room outer wall frame -->
      <rect x="132" y="76" width="536" height="300" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Existing fixed closet section (left) -->
      <rect x="156" y="102" width="214" height="250" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="176" y1="158" x2="350" y2="158" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <rect x="192" y="168" width="28" height="122" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="234" y="168" width="28" height="106" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="276" y="168" width="28" height="134" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
      <!-- Glowing gained extra meter compartment (right) -->
      {halo(526, 228, 118, pal["accent"], 0.4, 0.14)}
      <rect x="386" y="102" width="256" height="250" rx="8" fill="{pal["accent"]}" fill-opacity="0.22" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="406" y1="158" x2="622" y2="158" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <rect x="426" y="168" width="32" height="126" rx="5" fill="{pal["cream"]}"/>
      <rect x="478" y="168" width="32" height="114" rx="5" fill="{pal["accent"]}"/>
      <rect x="530" y="168" width="32" height="136" rx="5" fill="{pal["cream"]}"/>
      <!-- Double-headed horizontal expansion measurement arrow -->
      <line x1="398" y1="322" x2="630" y2="322" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="392,322 414,310 414,334" fill="{pal["cream"]}"/>
      <polygon points="636,322 614,310 614,334" fill="{pal["cream"]}"/>
    ''')


def _s190_05(pal: dict) -> str:
    """Quiet dawn window radiating warm sunbeams onto a steaming espresso cup with rich foam arcs."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Calm morning sun rising behind horizon -->
      {halo(400, 174, 152, pal["accent"], 0.36, 0.14)}
      <path d="M 272 222 A 128 128 0 0 1 528 222 Z" fill="{pal["accent"]}" opacity="0.32"/>
      <!-- Steaming rich aroma ribbons curving upward -->
      <path d="M 358 216 Q 332 162 368 118 T 356 64" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.72"/>
      <path d="M 400 206 Q 428 152 394 108 T 412 56" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 442 216 Q 468 164 434 122 T 448 68" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.72"/>
      <!-- Tactile oversized porcelain cup with thick crema foam rim -->
      <path d="M 306 238 L 494 238 L 474 338 Q 468 356 446 356 L 354 356 Q 332 356 326 338 Z" fill="{pal["cream"]}"/>
      <path d="M 490 256 Q 536 256 536 286 Q 536 318 482 318" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <ellipse cx="400" cy="238" rx="94" ry="18" fill="{pal["accent"]}"/>
      <ellipse cx="400" cy="238" rx="76" ry="11" fill="{pal["shadow"]}" opacity="0.4"/>
      <ellipse cx="400" cy="360" rx="124" ry="12" fill="{pal["accent_soft"]}"/>
    ''')


def _s190_06(pal: dict) -> str:
    """Dry spec list bars vs inviting open writer's notebook free from silenced phone alerts."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Cold technical specification checklist -->
      <g opacity="0.52">
        <rect x="114" y="108" width="172" height="224" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="142" y="142" width="116" height="14" rx="4" fill="{pal["muted"]}"/>
        <rect x="142" y="176" width="94" height="14" rx="4" fill="{pal["muted"]}"/>
        <rect x="142" y="210" width="116" height="14" rx="4" fill="{pal["muted"]}"/>
        <rect x="142" y="244" width="84" height="14" rx="4" fill="{pal["muted"]}"/>
        <rect x="142" y="278" width="116" height="14" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Open serene notebook + fountain pen + silenced phone badge -->
      {halo(598, 224, 122, pal["accent"], 0.4, 0.14)}
      <path d="M 476 164 Q 536 146 598 168 L 598 326 Q 536 304 476 322 Z" fill="{pal["cream"]}"/>
      <path d="M 720 164 Q 660 146 598 168 L 598 326 Q 660 304 720 322 Z" fill="{pal["cream"]}"/>
      <line x1="598" y1="168" x2="598" y2="326" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.45"/>
      <line x1="504" y1="204" x2="574" y2="200" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="504" y1="232" x2="574" y2="228" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="622" y1="200" x2="692" y2="204" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Angled fountain pen -->
      <g transform="translate(626, 256) rotate(-36)">
        <polygon points="0,0 24,-9 24,9" fill="{pal["shadow"]}"/>
        <rect x="24" y="-9" width="96" height="18" rx="4" fill="{pal["accent"]}"/>
      </g>
      <!-- Muted crossed notification bell floating above -->
      <circle cx="598" cy="100" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="582" y1="84" x2="614" y2="116" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
    ''')


def _s190_07(pal: dict) -> str:
    """Thick translated manual backed by an hourglass and glowing verified ribbon seal."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Heavy technical manual book on pedestal -->
      <rect x="176" y="138" width="212" height="238" rx="12" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <rect x="176" y="138" width="28" height="238" rx="6" fill="{pal["shadow"]}"/>
      <rect x="232" y="176" width="128" height="12" rx="4" fill="{pal["accent"]}"/>
      <rect x="232" y="208" width="112" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
      <rect x="232" y="232" width="124" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
      <rect x="232" y="256" width="96" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
      <!-- Glowing verified seal rosette attached bottom right of manual -->
      {halo(376, 304, 62, pal["accent"], 0.45, 0.16)}
      <path d="M 358 332 L 348 390 L 376 374 L 404 390 L 394 332" fill="{pal["accent"]}"/>
      {checkmark(376, 304, 34, pal["accent"], pal["cream"])}
      <!-- Minimalist hourglass representing fast 48h turnaround -->
      <rect x="524" y="154" width="120" height="14" rx="5" fill="{pal["cream"]}"/>
      <rect x="524" y="348" width="120" height="14" rx="5" fill="{pal["cream"]}"/>
      <polygon points="538,168 630,168 584,258" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="538,348 630,348 584,258" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="558,204 610,204 584,252" fill="{pal["accent"]}"/>
      <polygon points="548,346 620,346 584,306" fill="{pal["accent"]}"/>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 191 — Jonah Berger (Contagious)
# ─────────────────────────────────────────────────────────────────────────────

def _s191_01(pal: dict) -> str:
    """Retro phone booth with door ajar revealing a secret glowing speakeasy entrance."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Subtle radiating light spilling out onto floor -->
      <polygon points="366,118 456,118 612,378 366,378" fill="{pal["accent"]}" opacity="0.22"/>
      <!-- Retro phone booth body -->
      <rect x="274" y="88" width="164" height="290" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="292" y="106" width="128" height="22" rx="4" fill="{pal["accent"]}"/>
      <!-- Glowing interior door ajar -->
      <rect x="296" y="142" width="120" height="220" rx="6" fill="{pal["accent"]}" opacity="0.88"/>
      <polygon points="296,142 362,158 362,378 296,362" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="312" y="176" width="34" height="58" rx="3" fill="{pal["cream"]}" opacity="0.2"/>
      <rect x="312" y="248" width="34" height="58" rx="3" fill="{pal["cream"]}" opacity="0.2"/>
      <circle cx="348" cy="272" r="5" fill="{pal["accent"]}"/>
      <!-- Twinkling secret stars floating inside doorway -->
      {star4(388, 198, 12, pal["cream"])}
      {star4(398, 258, 9, pal["cream"])}
      <!-- Two intrigued silhouettes stepping toward the secret glow -->
      {figure(526, 224, pal["cream"], 0.78)}
      {figure(604, 232, pal["accent_soft"], 0.74)}
    ''')


def _s191_02(pal: dict) -> str:
    """Repeating weekly calendar trigger bar pulsing tall on every fifth day column."""
    bars = []
    heights = [36, 42, 38, 48, 192, 46, 36, 40, 44, 192, 48, 38]
    for i, h in enumerate(heights):
        x = 84 + i * 54
        is_peak = i in (4, 9)
        col = pal["accent"] if is_peak else pal["muted"]
        op = "1.0" if is_peak else "0.42"
        bars.append(f'<rect x="{x}" y="{344 - h}" width="38" height="{h}" rx="8" fill="{col}" opacity="{op}"/>')
        if is_peak:
            bars.append(halo(x + 19, 344 - h - 18, 36, pal["accent"], 0.45, 0.16))
            bars.append(f'<circle cx="{x + 19}" cy="{344 - h - 18}" r="11" fill="{pal["cream"]}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 362)}
      <!-- Repeating rhythmic trigger arcs linking peaks -->
      <path d="M 319 134 Q 454 58 589 134" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="7 7"/>
      <path d="M 589 134 Q 680 78 746 112" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.5"/>
      {"".join(bars)}
      <line x1="72" y1="348" x2="730" y2="348" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
    ''')


def _s191_03(pal: dict) -> str:
    """Sinking heavy rain cloud vs soaring energetic paper airplane bursting outward from article."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Low-arousal sadness/resignation cloud sinking down -->
      <g opacity="0.56">
        <path d="M 118 176 Q 124 134 166 134 Q 194 110 232 128 Q 272 120 286 154 Q 308 164 294 188 L 136 188 Z"
              fill="{pal["muted"]}"/>
        <line x1="158" y1="208" x2="150" y2="254" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="204" y1="216" x2="196" y2="262" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="250" y1="208" x2="242" y2="254" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <rect x="148" y="294" width="112" height="58" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: High-arousal awe/action paper airplane soaring upward with spark burst -->
      {halo(608, 174, 126, pal["accent"], 0.42, 0.14)}
      <path d="M 468 328 Q 528 286 562 232" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 8"/>
      <polygon points="694,104 494,196 588,218 608,298" fill="{pal["cream"]}"/>
      <polygon points="694,104 588,218 608,298" fill="{pal["accent"]}" opacity="0.88"/>
      {star4(664, 212, 16, pal["accent"])}
      {star4(524, 122, 13, pal["cream"])}
      {star4(716, 176, 10, pal["cream"])}
    ''')


def _s191_04(pal: dict) -> str:
    """Open laptop at café table radiating its outward-facing emblem toward the opposite guest."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Café table top -->
      <rect x="164" y="292" width="472" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="388" y="308" width="24" height="68" fill="{pal["shadow"]}"/>
      <!-- Laptop side/back tilted toward viewer across table -->
      <rect x="266" y="274" width="196" height="18" rx="6" fill="{pal["muted"]}"/>
      <polygon points="274,274 238,144 432,144 460,274" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Bright outward-facing lid emblem radiating beam -->
      <polygon points="366,204 612,138 612,262" fill="{pal["accent"]}" opacity="0.22"/>
      {halo(350, 208, 42, pal["accent"], 0.55, 0.2)}
      <circle cx="350" cy="208" r="19" fill="{pal["cream"]}"/>
      <!-- Opposite seated figure noticing the visible choice -->
      {figure(626, 174, pal["accent"], 0.88)}
      <!-- Minimalist iconic white earbuds floating above right -->
      <circle cx="516" cy="110" r="12" fill="{pal["cream"]}"/>
      <rect x="513" y="118" width="6" height="32" rx="3" fill="{pal["cream"]}"/>
      <circle cx="546" cy="122" r="12" fill="{pal["cream"]}"/>
      <rect x="543" y="130" width="6" height="32" rx="3" fill="{pal["cream"]}"/>
    ''')


def _s191_05(pal: dict) -> str:
    """Cleanly peeled golden corn cob radiating shared helpful chat nodes outward."""
    nodes = [(564, 126), (664, 212), (576, 312)]
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Branching share links -->
      <line x1="364" y1="224" x2="564" y2="126" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <line x1="364" y1="224" x2="664" y2="212" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <line x1="364" y1="224" x2="576" y2="312" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <!-- Cleanly peeled corn cob hero left -->
      {halo(256, 224, 118, pal["accent"], 0.36, 0.14)}
      <ellipse cx="256" cy="212" rx="52" ry="98" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Kernel texture grid -->
      {"".join(f'<line x1="214" y1="{y}" x2="298" y2="{y}" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.28"/>' for y in range(154, 286, 24))}
      <line x1="238" y1="122" x2="238" y2="298" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.24"/>
      <line x1="274" y1="122" x2="274" y2="298" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.24"/>
      <!-- Fanning peeled husks -->
      <path d="M 224 274 Q 152 296 156 356 Q 214 334 256 308 Z" fill="{pal["cream"]}" opacity="0.88"/>
      <path d="M 288 274 Q 360 296 356 356 Q 298 334 256 308 Z" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Helpful share chat bubbles -->
      {"".join(
          f'<rect x="{nx - 42}" y="{ny - 26}" width="84" height="52" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>'
          f'{checkmark(nx, ny, 14, pal["accent"], pal["cream"])}'
          for nx, ny in nodes
      )}
    ''')


def _s191_06(pal: dict) -> str:
    """Stylized wooden Trojan horse rolling forward carrying a glowing core message inside."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Platform & rolling wheels -->
      <rect x="208" y="314" width="384" height="18" rx="6" fill="{pal["cream"]}"/>
      <circle cx="276" cy="348" r="28" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="276" cy="348" r="8" fill="{pal["accent"]}"/>
      <circle cx="524" cy="348" r="28" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="524" cy="348" r="8" fill="{pal["accent"]}"/>
      <!-- Stylized geometric Trojan horse body -->
      <rect x="248" y="164" width="246" height="114" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Horse legs -->
      <rect x="268" y="274" width="32" height="40" rx="4" fill="{pal["cream"]}"/>
      <rect x="442" y="274" width="32" height="40" rx="4" fill="{pal["cream"]}"/>
      <!-- Neck & stylized geometric head -->
      <polygon points="448,186 508,82 558,96 492,226" fill="{pal["cream"]}"/>
      <polygon points="508,82 608,128 584,164 508,136" fill="{pal["cream"]}"/>
      <polygon points="528,88 542,58 556,94" fill="{pal["accent"]}"/>
      <!-- Tail -->
      <polygon points="248,184 198,224 218,246 248,218" fill="{pal["muted"]}"/>
      <!-- Glowing cutaway window revealing the core message inside -->
      {halo(372, 222, 54, pal["accent"], 0.45, 0.2)}
      <rect x="308" y="188" width="128" height="66" rx="18" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {star4(372, 221, 20, pal["cream"])}
    ''')


def _s191_07(pal: dict) -> str:
    """Huge ignored roadside billboard vs warm dining table fanning out polaroid friend photos."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Giant cold roadside billboard with empty dashed road -->
      <g opacity="0.5">
        <rect x="92" y="88" width="216" height="114" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="190" y="202" width="20" height="112" fill="{pal["muted"]}"/>
        <line x1="124" y1="132" x2="276" y2="132" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="146" y1="162" x2="254" y2="162" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="62,376 154,314 246,314 338,376" fill="{pal["shadow"]}" opacity="0.6"/>
        <line x1="200" y1="322" x2="200" y2="368" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 8"/>
      </g>
      <!-- RIGHT: Warm fanning polaroid photos of friends sharing a great dinner -->
      {halo(600, 214, 128, pal["accent"], 0.4, 0.14)}
      <g transform="translate(546, 226) rotate(-14)">
        <rect x="-52" y="-68" width="104" height="136" rx="6" fill="{pal["cream"]}"/>
        <rect x="-42" y="-56" width="84" height="82" rx="3" fill="{pal["shadow"]}"/>
        <circle cx="0" cy="-16" r="18" fill="{pal["accent_soft"]}"/>
      </g>
      <g transform="translate(654, 226) rotate(14)">
        <rect x="-52" y="-68" width="104" height="136" rx="6" fill="{pal["cream"]}"/>
        <rect x="-42" y="-56" width="84" height="82" rx="3" fill="{pal["shadow"]}"/>
        <circle cx="0" cy="-16" r="18" fill="{pal["accent_soft"]}"/>
      </g>
      <g transform="translate(600, 206)">
        <rect x="-58" y="-74" width="116" height="148" rx="8" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <rect x="-46" y="-60" width="92" height="88" rx="4" fill="{pal["accent"]}"/>
        <circle cx="-18" cy="-18" r="14" fill="{pal["cream"]}"/>
        <circle cx="18" cy="-18" r="14" fill="{pal["cream"]}"/>
        {star4(0, 50, 11, pal["accent"])}
      </g>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 192 — Robert W. Bly (The Copywriter's Handbook)
# ─────────────────────────────────────────────────────────────────────────────

def _s192_01(pal: dict) -> str:
    """Four interlocking U-pillar badges converging on one radiant glowing envelope."""
    pillars = [(214, 134), (586, 134), (214, 306), (586, 306)]
    return wrap_svg(f'''
      <!-- Connecting convergence rays -->
      {"".join(f'<line x1="{px}" y1="{py}" x2="400" y2="220" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7" opacity="0.72"/>' for px, py in pillars)}
      <!-- Four rounded diamond / pillar emblems -->
      {"".join(
          f'<circle cx="{px}" cy="{py}" r="48" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
          f'<circle cx="{px}" cy="{py}" r="18" fill="{pal["accent"]}"/>'
          for px, py in pillars
      )}
      <!-- Central glowing envelope opened upward -->
      {halo(400, 220, 108, pal["accent"], 0.45, 0.16)}
      <rect x="316" y="168" width="168" height="114" rx="12" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <polyline points="316,172 400,236 484,172" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
      {star4(400, 128, 16, pal["accent"])}
    ''')


def _s192_02(pal: dict) -> str:
    """Bulky cold hard-drive/chip gear block vs sleek pocket music player with soaring notes."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Technical specs / heavy microchip block -->
      <g opacity="0.55">
        <rect x="114" y="142" width="172" height="162" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        {gear(200, 222, 48, 38, 8, pal["muted"], pal["bg_dark"])}
        {"".join(f'<line x1="{x}" y1="118" x2="{x}" y2="142" stroke="{pal["muted"]}" stroke-width="6"/>' for x in range(138, 276, 26))}
        {"".join(f'<line x1="{x}" y1="304" x2="{x}" y2="328" stroke="{pal["muted"]}" stroke-width="6"/>' for x in range(138, 276, 26))}
      </g>
      <!-- RIGHT: Sleek pocket music player lifting soundwaves & notes -->
      {halo(600, 220, 124, pal["accent"], 0.42, 0.15)}
      <!-- Pocket silhouette -->
      <path d="M 526 248 L 674 248 L 674 328 L 600 366 L 526 328 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Sleek player rising out of pocket -->
      <rect x="556" y="142" width="88" height="156" rx="14" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <rect x="568" y="156" width="64" height="58" rx="6" fill="{pal["accent"]}"/>
      <circle cx="600" cy="252" r="24" fill="none" stroke="{pal["shadow"]}" stroke-width="6"/>
      <circle cx="600" cy="252" r="8" fill="{pal["shadow"]}"/>
      <!-- Musical note symbols floating up -->
      <circle cx="526" cy="116" r="8" fill="{pal["accent"]}"/>
      <line x1="533" y1="116" x2="533" y2="76" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="533" y1="76" x2="554" y2="86" stroke="{pal["accent"]}" stroke-width="4"/>
      <circle cx="672" cy="108" r="8" fill="{pal["cream"]}"/>
      <line x1="679" y1="108" x2="679" y2="68" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="679" y1="68" x2="700" y2="78" stroke="{pal["cream"]}" stroke-width="4"/>
    ''')


def _s192_03(pal: dict) -> str:
    """Dim factory longevity connected via arrow into a plush mattress topped by a 10-year shield."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Left dim factory silhouette -->
      <g opacity="0.45">
        <rect x="82" y="216" width="164" height="152" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="82,216 136,164 136,216 190,164 190,216 246,164 246,216" fill="{pal["muted"]}"/>
        <rect x="104" y="96" width="24" height="72" fill="{pal["muted"]}"/>
      </g>
      <!-- Bridge arrow answering "so what?" -->
      <line x1="268" y1="268" x2="364" y2="268" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      <polygon points="380,268 354,252 354,284" fill="{pal["accent"]}"/>
      <!-- Right: plush layered mattress + glowing protective shield -->
      {halo(562, 232, 126, pal["accent"], 0.4, 0.14)}
      <rect x="406" y="274" width="312" height="58" rx="18" fill="{pal["cream"]}"/>
      <rect x="406" y="332" width="312" height="34" rx="8" fill="{pal["accent_soft"]}"/>
      <!-- Soft pillow -->
      <rect x="424" y="246" width="92" height="32" rx="14" fill="{pal["accent"]}"/>
      <!-- Tall protective guarantee shield rising above mattress -->
      <polygon points="592,98 656,124 656,184 C 656,222 622,248 592,258 C 562,248 528,222 528,184 L 528,124 Z"
               fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {checkmark(592, 174, 24, pal["cream"], pal["shadow"])}
    ''')


def _s192_04(pal: dict) -> str:
    """Cluttered grid stuffing four competing icons vs one crisp spotlighted hero star."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Crowded 2x2 clutter diluting attention -->
      <rect x="92" y="106" width="216" height="216" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" opacity="0.65"/>
      <g opacity="0.58">
        <rect x="114" y="128" width="76" height="76" rx="10" fill="{pal["muted"]}"/>
        <rect x="210" y="128" width="76" height="76" rx="10" fill="{pal["soft"]}"/>
        <rect x="114" y="224" width="76" height="76" rx="10" fill="{pal["soft"]}"/>
        <rect x="210" y="224" width="76" height="76" rx="10" fill="{pal["muted"]}"/>
        <circle cx="152" cy="166" r="14" fill="{pal["shadow"]}"/>
        <polygon points="248,148 268,184 228,184" fill="{pal["shadow"]}"/>
        <rect x="134" y="244" width="36" height="36" rx="4" fill="{pal["shadow"]}"/>
        <circle cx="248" cy="262" r="14" fill="{pal["shadow"]}"/>
      </g>
      <!-- RIGHT: One crisp bold radiant idea centered -->
      <rect x="492" y="106" width="216" height="216" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      {halo(600, 214, 96, pal["accent"], 0.45, 0.16)}
      <circle cx="600" cy="214" r="58" fill="{pal["accent"]}"/>
      {star4(600, 214, 34, pal["cream"])}
    ''')


def _s192_05(pal: dict) -> str:
    """Tall stiff stack of formal scrolls faded left vs one warm letter arcing between two figures."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall intimidating formal scroll stack left -->
      <g opacity="0.46">
        <rect x="86" y="116" width="112" height="260" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<line x1="106" y1="{y}" x2="178" y2="{y}" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>' for y in range(152, 348, 28))}
      </g>
      <!-- Warm direct human-to-human note flying across right -->
      {figure(308, 198, pal["cream"], 0.86)}
      {figure(668, 198, pal["accent"], 0.86)}
      <path d="M 358 184 Q 488 94 618 184" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 8"/>
      {halo(488, 140, 62, pal["accent"], 0.42, 0.16)}
      <rect x="436" y="104" width="104" height="68" rx="8" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <polyline points="436,108 488,144 540,108" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
      <polygon points="626,192 600,164 594,192" fill="{pal["accent"]}"/>
    ''')


def _s192_06(pal: dict) -> str:
    """Precision circular timer dial wedge beside a clean sparkling shield/tooth emblem."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Crisp circular stopwatch/timer on left -->
      {halo(276, 224, 122, pal["accent"], 0.36, 0.14)}
      <rect x="256" y="78" width="40" height="18" rx="5" fill="{pal["cream"]}"/>
      <circle cx="276" cy="224" r="108" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Precision highlighted wedge slice (exact 35 min) -->
      <path d="M 276 224 L 276 130 A 94 94 0 0 1 364 256 Z" fill="{pal["accent"]}" opacity="0.86"/>
      <!-- Tick marks -->
      {"".join(
          f'<line x1="{276 + 88 * math.cos(math.radians(a)):.1f}" y1="{224 + 88 * math.sin(math.radians(a)):.1f}" '
          f'x2="{276 + 100 * math.cos(math.radians(a)):.1f}" y2="{224 + 100 * math.sin(math.radians(a)):.1f}" '
          f'stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>'
          for a in range(0, 360, 30)
      )}
      <circle cx="276" cy="224" r="10" fill="{pal["cream"]}"/>
      <!-- Right: clean gleaming tooth/check silhouette -->
      <path d="M 526 144 C 492 144 484 184 494 226 C 502 262 508 328 532 328 C 548 328 548 272 566 272 C 584 272 584 328 600 328 C 624 328 630 262 638 226 C 648 184 640 144 606 144 C 586 144 576 156 566 156 C 556 156 546 144 526 144 Z"
            fill="{pal["cream"]}"/>
      {star4(658, 148, 18, pal["accent"])}
      {star4(474, 178, 12, pal["accent"])}
      {checkmark(566, 206, 20, pal["accent"], pal["cream"])}
    ''')


def _s192_07(pal: dict) -> str:
    """Clear stepping-stone path leading to one highlighted calendar date and glowing open door."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Dashed stepping path curving from bottom-left to open doorway -->
      <circle cx="118" cy="316" r="16" fill="{pal["muted"]}" opacity="0.65"/>
      <circle cx="194" cy="288" r="18" fill="{pal["soft"]}"/>
      <circle cx="278" cy="264" r="20" fill="{pal["cream"]}"/>
      <line x1="308" y1="256" x2="424" y2="234" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="9 8"/>
      <polygon points="442,230 412,216 416,248" fill="{pal["accent"]}"/>
      <!-- Highlighted single target calendar square -->
      <rect x="464" y="138" width="128" height="128" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <rect x="464" y="138" width="128" height="32" rx="10" fill="{pal["accent"]}"/>
      {checkmark(528, 218, 28, pal["cream"], pal["shadow"])}
      <!-- Glowing open doorway right behind -->
      {halo(662, 224, 96, pal["accent"], 0.42, 0.14)}
      <rect x="622" y="102" width="96" height="274" rx="10" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="622,102 686,128 686,356 622,376" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 193 — Hal Elrod (The Miracle Morning)
# ─────────────────────────────────────────────────────────────────────────────

def _s193_01(pal: dict) -> str:
    """Frantic bed & buzzing phone left vs peaceful sunrise horizon with calm mug & clock right."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Bed pillow + buzzing harsh phone rays -->
      <g opacity="0.62">
        <rect x="86" y="256" width="228" height="68" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="98" y="226" width="84" height="32" rx="12" fill="{pal["muted"]}"/>
        <rect x="208" y="128" width="56" height="96" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <line x1="184" y1="138" x2="162" y2="118" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="288" y1="138" x2="310" y2="118" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="292" y1="176" x2="320" y2="176" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Calm golden sunrise & clean alarm clock + coffee cup -->
      {halo(600, 178, 128, pal["accent"], 0.42, 0.16)}
      <path d="M 488 264 A 112 112 0 0 1 712 264 Z" fill="{pal["accent"]}" opacity="0.86"/>
      <line x1="466" y1="264" x2="734" y2="264" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Minimalist calm clock -->
      <circle cx="536" cy="316" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="536" y1="316" x2="536" y2="296" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="536" y1="316" x2="550" y2="324" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Warm morning mug -->
      <rect x="634" y="294" width="48" height="46" rx="8" fill="{pal["cream"]}"/>
      <path d="M 682 304 Q 702 304 702 318 Q 702 332 682 332" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
    ''')


def _s193_02(pal: dict) -> str:
    """Peaceful sofa silhouette nested inside wide concentric quiet silence rings & herbal tea."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Wide serene concentric quiet halos -->
      <circle cx="400" cy="214" r="184" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.16"/>
      <circle cx="400" cy="214" r="138" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.28"/>
      <circle cx="400" cy="214" r="94" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Minimalist curved sofa -->
      <rect x="242" y="266" width="316" height="58" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="220" y="238" width="44" height="106" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="536" y="238" width="44" height="106" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Calm seated figure head & shoulders -->
      <circle cx="400" cy="184" r="28" fill="{pal["cream"]}"/>
      <path d="M 346 266 A 54 44 0 0 1 454 266 Z" fill="{pal["cream"]}"/>
      <!-- Steaming herbal tea mug resting beside -->
      <rect x="466" y="242" width="34" height="32" rx="6" fill="{pal["accent"]}"/>
      <path d="M 483 232 Q 475 212 486 194" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
      {star4(328, 128, 11, pal["accent"])}
      {star4(492, 116, 9, pal["cream"])}
    ''')


def _s193_03(pal: dict) -> str:
    """Calm profile projecting a stepping-stone mental filmstrip toward a poised presentation."""
    frames = [(348, 198), (474, 198), (600, 198)]
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Calm closed-eye head silhouette on left -->
      <circle cx="176" cy="212" r="76" fill="{pal["cream"]}"/>
      <path d="M 186 208 Q 204 220 222 208" fill="none" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 124 376 L 138 286 Q 176 300 214 286 L 228 376 Z" fill="{pal["cream"]}"/>
      <!-- Soft projection beam fanning rightward -->
      <polygon points="248,196 312,126 672,126 672,272 312,272" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Three calm process filmstrip frames -->
      {"".join(
          f'<rect x="{fx - 52}" y="{fy - 58}" width="104" height="116" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"] if i == 2 else pal["cream"]}" stroke-width="3.5"/>'
          for i, (fx, fy) in enumerate(frames)
      )}
      <!-- Frame 1: laptop calm open -->
      <rect x="318" y="176" width="60" height="36" rx="4" fill="{pal["cream"]}"/>
      <rect x="310" y="212" width="76" height="8" rx="3" fill="{pal["accent_soft"]}"/>
      <!-- Frame 2: calm soundwave answer -->
      <path d="M 442 198 Q 458 172 474 198 T 506 198" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Frame 3: poised checkmark clock -->
      {checkmark(600, 198, 28, pal["accent"], pal["cream"])}
      <!-- Subtle dotted linking arrows between frames -->
      <line x1="402" y1="198" x2="420" y2="198" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="528" y1="198" x2="546" y2="198" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s193_04(pal: dict) -> str:
    """Morning Italian moka stovetop coffee pot steaming right beside an open glowing book."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Classic geometric Moka pot on left -->
      <polygon points="184,366 316,366 296,262 204,262" fill="{pal["cream"]}"/>
      <rect x="200" y="246" width="100" height="16" rx="4" fill="{pal["accent"]}"/>
      <polygon points="204,246 296,246 314,148 186,148" fill="{pal["cream"]}"/>
      <polygon points="186,148 314,148 250,118" fill="{pal["accent_soft"]}"/>
      <circle cx="250" cy="110" r="11" fill="{pal["accent"]}"/>
      <path d="M 298 164 Q 344 164 344 218 Q 344 244 304 244" fill="none" stroke="{pal["shadow"]}" stroke-width="12" stroke-linecap="round"/>
      <path d="M 250 96 Q 232 68 256 48" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
      <!-- Open daily 10-pages book resting warmly beside -->
      {halo(528, 258, 124, pal["accent"], 0.4, 0.14)}
      <path d="M 392 224 Q 460 206 528 228 L 528 354 Q 460 332 392 350 Z" fill="{pal["cream"]}"/>
      <path d="M 664 224 Q 596 206 528 228 L 528 354 Q 596 332 664 350 Z" fill="{pal["cream"]}"/>
      <line x1="528" y1="228" x2="528" y2="354" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.45"/>
      <!-- Glowing bookmark ribbon arching upward -->
      <path d="M 564 220 L 564 294 L 578 278 L 592 294 L 592 220" fill="{pal["accent"]}"/>
      {"".join(f'<line x1="418" y1="{y}" x2="504" y2="{y - 4}" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.65"/>' for y in range(254, 326, 22))}
    ''')


def _s193_05(pal: dict) -> str:
    """Dynamic stretching figure on a mat dispersing dull morning fog clouds with bright spark arcs."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Exercise mat -->
      <rect x="208" y="346" width="384" height="20" rx="8" fill="{pal["accent"]}"/>
      <!-- Dull fog clouds pushed cleanly off sides -->
      <path d="M 74 176 Q 112 138 164 156 Q 186 184 152 204 L 84 204 Z" fill="{pal["muted"]}" opacity="0.34"/>
      <path d="M 636 168 Q 674 132 724 148 Q 748 176 716 198 L 644 198 Z" fill="{pal["muted"]}" opacity="0.34"/>
      <!-- Bright energy arcs radiating from stretching posture -->
      <circle cx="400" cy="212" r="144" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="10 10" opacity="0.58"/>
      {halo(400, 144, 68, pal["accent"], 0.45, 0.16)}
      <!-- Stylized joyful stretching human figure (arms up in V) -->
      <circle cx="400" cy="146" r="24" fill="{pal["cream"]}"/>
      <path d="M 372 268 L 372 198 Q 400 184 428 198 L 428 268 Z" fill="{pal["cream"]}"/>
      <line x1="376" y1="196" x2="316" y2="118" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
      <line x1="424" y1="196" x2="484" y2="118" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
      <rect x="372" y="266" width="22" height="80" rx="8" fill="{pal["cream"]}"/>
      <rect x="406" y="266" width="22" height="80" rx="8" fill="{pal["cream"]}"/>
      {star4(312, 96, 12, pal["accent"])}
      {star4(488, 96, 12, pal["accent"])}
    ''')


def _s193_06(pal: dict) -> str:
    """Tangled chaotic thought knot entering left untangled into 3 crisp aligned notebook rows."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Chaotic tangled scribble cloud on left -->
      <path d="M 104 206 C 68 134 196 108 176 184 C 156 260 258 148 228 232 C 198 316 96 292 146 218 C 196 144 264 218 206 278"
            fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" opacity="0.72"/>
      <!-- Straightening transformation arrow -->
      <line x1="274" y1="224" x2="348" y2="224" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="366,224 338,208 338,240" fill="{pal["accent"]}"/>
      <!-- Crisp lined notebook sheet with exactly 3 aligned priority lines -->
      {halo(526, 224, 134, pal["accent"], 0.36, 0.12)}
      <rect x="394" y="96" width="264" height="278" rx="14" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      {"".join(
          f'<circle cx="446" cy="{y}" r="18" fill="{pal["accent"] if i == 2 else pal["accent_soft"]}"/>'
          f'<rect x="484" y="{y - 8}" width="{134 - i * 12}" height="16" rx="8" fill="{pal["shadow"]}" opacity="{0.65 if i < 2 else 0.92}"/>'
          for i, y in enumerate([168, 232, 296])
      )}
      {checkmark(446, 296, 18, pal["accent"], pal["cream"])}
      <!-- Minimalist angled pencil finishing line -->
      <g transform="translate(622, 296) rotate(-32)">
        <polygon points="0,0 24,-9 24,9" fill="{pal["shadow"]}"/>
        <rect x="24" y="-9" width="84" height="18" rx="4" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s193_07(pal: dict) -> str:
    """Compact 6-minute routine wheel divided into six equal glowing segments around one calm center."""
    cx, cy, r_out = 400, 224, 138
    wedges = []
    cols = [pal["accent"], pal["cream"], pal["accent_soft"], pal["cream"], pal["accent_soft"], pal["accent"]]
    for i in range(6):
        a0 = math.radians(i * 60 - 90)
        a1 = math.radians((i + 1) * 60 - 96)
        x0, y0 = cx + r_out * math.cos(a0), cy + r_out * math.sin(a0)
        x1, y1 = cx + r_out * math.cos(a1), cy + r_out * math.sin(a1)
        wedges.append(
            f'<path d="M {cx} {cy} L {x0:.1f} {y0:.1f} A {r_out} {r_out} 0 0 1 {x1:.1f} {y1:.1f} Z" '
            f'fill="{cols[i]}" opacity="0.88" stroke="{pal["bg_dark"]}" stroke-width="5"/>'
        )
        am = (a0 + a1) / 2
        ix, iy = cx + 92 * math.cos(am), cy + 92 * math.sin(am)
        wedges.append(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="12" fill="{pal["shadow"]}"/>')
    return wrap_svg(f'''
      {halo(cx, cy, 174, pal["accent"], 0.34, 0.12)}
      {"".join(wedges)}
      <circle cx="{cx}" cy="{cy}" r="48" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      {star4(cx, cy, 24, pal["accent"])}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 194 — Stephen Guise (Mini Habits)
# ─────────────────────────────────────────────────────────────────────────────

def _s194_01(pal: dict) -> str:
    """Tiny glowing starting domino toppling a smoothly escalating chain beneath a giant dim barbell."""
    dominoes = [
        (146, 326, 20, 48, pal["accent"]),
        (212, 304, 24, 70, pal["accent_soft"]),
        (288, 274, 28, 100, pal["cream"]),
        (374, 234, 32, 140, pal["accent_soft"]),
        (472, 184, 38, 190, pal["accent"]),
        (586, 122, 46, 252, pal["cream"]),
    ]
    rects = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}"/>'
        for x, y, w, h, c in dominoes
    )
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Subtle dim oversized heavy weight hovering high-left (discarded ambitious goal) -->
      <g opacity="0.24">
        <rect x="92" y="114" width="168" height="12" rx="4" fill="{pal["muted"]}"/>
        <rect x="104" y="84" width="22" height="72" rx="6" fill="{pal["muted"]}"/>
        <rect x="226" y="84" width="22" height="72" rx="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Tiny glowing spark halo on the first ridiculously small domino -->
      {halo(156, 342, 48, pal["accent"], 0.55, 0.22)}
      {rects}
      <!-- Motion curve over ascending domino chain -->
      <path d="M 156 302 Q 368 184 612 96" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 8"/>
      {star4(612, 92, 16, pal["accent"])}
    ''')


def _s194_02(pal: dict) -> str:
    """Rocket spike crashing into rain vs steady wheel rolling consistently through spring leaves."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Steep motivation spike crashing sharply down -->
      <polyline points="68,318 148,108 212,188 264,332 344,332"
                fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="148" cy="108" r="10" fill="{pal["muted"]}"/>
      <path d="M 222 146 Q 252 114 294 128 Q 318 142 308 168 L 228 168 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- RIGHT: Steady sustainable mini-habit wheel track -->
      {halo(600, 224, 114, pal["accent"], 0.36, 0.12)}
      <line x1="448" y1="294" x2="742" y2="294" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Stylized bicycle wheel rolling steadily -->
      <circle cx="546" cy="242" r="46" fill="none" stroke="{pal["accent"]}" stroke-width="7"/>
      <circle cx="546" cy="242" r="10" fill="{pal["cream"]}"/>
      <circle cx="654" cy="242" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="7"/>
      <circle cx="654" cy="242" r="10" fill="{pal["accent"]}"/>
      <polyline points="546,242 596,178 654,242" fill="none" stroke="{pal["accent_soft"]}" stroke-width="6" stroke-linejoin="round"/>
      <!-- Spring leaves sprouting onward -->
      <ellipse cx="708" cy="146" rx="18" ry="10" transform="rotate(-30 708 146)" fill="{pal["accent"]}"/>
      <ellipse cx="728" cy="168" rx="16" ry="9" transform="rotate(24 728 168)" fill="{pal["cream"]}"/>
    ''')


def _s194_03(pal: dict) -> str:
    """Drained willpower jar under giant heavy blocks vs full preserved glowing jar powering a pen."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Nearly drained jar under oversized boulder goal -->
      {jar(136, 198, 128, 166, pal["muted"], pal["shadow"])}
      <rect x="148" y="330" width="104" height="24" rx="8" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="122" y="88" width="156" height="62" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <!-- RIGHT: Full radiant willpower jar gently fueling a crisp pen nib -->
      {jar(496, 174, 128, 190, pal["accent"], pal["shadow"], glow=True)}
      <rect x="508" y="204" width="104" height="148" rx="12" fill="{pal["accent"]}" opacity="0.88"/>
      <rect x="508" y="204" width="104" height="24" rx="8" fill="{pal["cream"]}" opacity="0.34"/>
      <!-- Small feather/pen gracefully gliding right -->
      <g transform="translate(668, 224) rotate(-32)">
        <polygon points="0,0 24,-9 24,9" fill="{pal["cream"]}"/>
        <rect x="24" y="-9" width="84" height="18" rx="4" fill="{pal["accent"]}"/>
      </g>
      {star4(560, 126, 14, pal["accent"])}
    ''')


def _s194_04(pal: dict) -> str:
    """Shadowed cozy couch behind vs bright sneakers stepped right outside open doorway to park trees."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: dim cozy couch temptation -->
      <g opacity="0.48">
        <rect x="74" y="268" width="168" height="72" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="64" y="242" width="32" height="106" rx="12" fill="{pal["muted"]}"/>
        <rect x="220" y="242" width="32" height="106" rx="12" fill="{pal["muted"]}"/>
      </g>
      <!-- Open doorway threshold centered -->
      {halo(424, 224, 128, pal["accent"], 0.4, 0.14)}
      <rect x="338" y="88" width="152" height="288" rx="12" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="338,88 432,118 432,356 338,376" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Crisp bright running shoe right across the threshold -->
      <path d="M 382 356 L 478 356 Q 488 356 488 344 Q 488 326 458 322 L 434 294 L 386 306 Z"
            fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="416" y1="306" x2="438" y2="318" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Outdoor park trees & breeze path leading rightward -->
      <path d="M 498 344 Q 584 306 704 334" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="7 8"/>
      <circle cx="628" cy="242" r="42" fill="{pal["accent_soft"]}" opacity="0.82"/>
      <rect x="622" y="284" width="12" height="82" rx="4" fill="{pal["muted"]}"/>
      <circle cx="702" cy="264" r="32" fill="{pal["accent"]}" opacity="0.72"/>
      <rect x="698" y="294" width="8" height="72" rx="4" fill="{pal["muted"]}"/>
    ''')


def _s194_05(pal: dict) -> str:
    """Low easy floor threshold line easily cleared with radiant bonus waves arching high above."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Comfortable low baseline bar ("minimum = success") -->
      <line x1="94" y1="308" x2="706" y2="308" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="10 8"/>
      <!-- Easily cleared small base headphone/audio bar -->
      <rect x="136" y="256" width="118" height="48" rx="14" fill="{pal["accent"]}"/>
      {checkmark(195, 280, 18, pal["cream"], pal["shadow"])}
      <!-- Bonus radiating bars & arcs soaring gracefully above baseline -->
      {halo(526, 206, 134, pal["accent"], 0.4, 0.14)}
      <rect x="316" y="224" width="76" height="80" rx="14" fill="{pal["accent_soft"]}"/>
      <rect x="424" y="176" width="76" height="128" rx="14" fill="{pal["cream"]}"/>
      <rect x="532" y="124" width="76" height="180" rx="14" fill="{pal["accent"]}"/>
      <rect x="638" y="88" width="52" height="216" rx="14" fill="{pal["cream"]}" opacity="0.88"/>
      {star4(570, 88, 16, pal["cream"])}
      {star4(462, 138, 12, pal["accent"])}
    ''')


def _s194_06(pal: dict) -> str:
    """Intimidating steep mountain silhouette transforming into gentle framed tile steps to launch."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Steep overwhelming jagged mountain left (perfectionism) -->
      <polygon points="68,376 184,96 294,376" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5" opacity="0.65"/>
      <!-- Gentle modular stepping tile staircase right (one image a day) -->
      <rect x="318" y="316" width="66" height="60" rx="8" fill="{pal["accent_soft"]}"/>
      <rect x="394" y="268" width="66" height="108" rx="8" fill="{pal["cream"]}"/>
      <rect x="470" y="218" width="66" height="158" rx="8" fill="{pal["accent"]}"/>
      <!-- Final launched clean portfolio browser window on top -->
      {halo(632, 178, 96, pal["accent"], 0.42, 0.14)}
      <rect x="556" y="114" width="152" height="126" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="556" y="114" width="152" height="26" rx="8" fill="{pal["accent"]}"/>
      <rect x="576" y="156" width="52" height="34" rx="5" fill="{pal["cream"]}"/>
      <rect x="640" y="156" width="48" height="34" rx="5" fill="{pal["accent_soft"]}"/>
      <rect x="576" y="200" width="112" height="22" rx="5" fill="{pal["cream"]}" opacity="0.5"/>
      {checkmark(688, 127, 14, pal["cream"], pal["shadow"])}
    ''')


def _s194_07(pal: dict) -> str:
    """Wide sturdy masonry foundation stones supporting an open book before one gentle upward step."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Wide solid foundation bricks stacked securely -->
      <rect x="148" y="324" width="164" height="52" rx="8" fill="{pal["accent_soft"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
      <rect x="318" y="324" width="164" height="52" rx="8" fill="{pal["accent_soft"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
      <rect x="488" y="324" width="164" height="52" rx="8" fill="{pal["accent_soft"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
      <rect x="206" y="272" width="188" height="52" rx="8" fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
      <rect x="406" y="272" width="188" height="52" rx="8" fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
      <!-- Open calm daily habit book resting solidly on terrace -->
      <path d="M 310 198 Q 355 184 400 202 L 400 264 Q 355 246 310 260 Z" fill="{pal["accent"]}"/>
      <path d="M 490 198 Q 445 184 400 202 L 400 264 Q 445 246 490 260 Z" fill="{pal["accent"]}"/>
      <line x1="400" y1="202" x2="400" y2="264" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Subtle single next step rising slowly above solid roots -->
      {halo(400, 118, 62, pal["accent"], 0.42, 0.14)}
      <line x1="400" y1="184" x2="400" y2="128" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="400,96 382,126 418,126" fill="{pal["cream"]}"/>
      <circle cx="400" cy="118" r="7" fill="{pal["accent"]}"/>
      <!-- Subtle roots extending cleanly below ground line -->
      <path d="M 248 376 Q 232 402 198 410" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.55"/>
      <path d="M 400 376 L 400 412" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.55"/>
      <path d="M 552 376 Q 568 402 602 410" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.55"/>
    ''')


SCENES_BY_BOOK = {
    188: [_s188_01, _s188_02, _s188_03, _s188_04, _s188_05, _s188_06, _s188_07],
    189: [_s189_01, _s189_02, _s189_03, _s189_04, _s189_05, _s189_06, _s189_07],
    190: [_s190_01, _s190_02, _s190_03, _s190_04, _s190_05, _s190_06, _s190_07],
    191: [_s191_01, _s191_02, _s191_03, _s191_04, _s191_05, _s191_06, _s191_07],
    192: [_s192_01, _s192_02, _s192_03, _s192_04, _s192_05, _s192_06, _s192_07],
    193: [_s193_01, _s193_02, _s193_03, _s193_04, _s193_05, _s193_06, _s193_07],
    194: [_s194_01, _s194_02, _s194_03, _s194_04, _s194_05, _s194_06, _s194_07],
}
