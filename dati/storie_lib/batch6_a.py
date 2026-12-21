import math
from .base import (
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


# ---------------------------------------------------------------------------
# BOOK 181 — Carmine Gallo (Talk Like TED)
# ---------------------------------------------------------------------------

def _s181_01(pal: dict) -> str:
    """Rule of three: three distinct devices converging into one unified phone."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle radiating backdrop ring -->
      <circle cx="400" cy="250" r="168" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="5 8" opacity="0.18"/>
      <!-- Converging arcs from three icons to central phone -->
      <path d="M 196 146 Q 280 210 344 236" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 6" opacity="0.8"/>
      <path d="M 400 108 L 400 176" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 6" opacity="0.8"/>
      <path d="M 604 146 Q 520 210 456 236" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 6" opacity="0.8"/>
      <!-- Left: Music player (iPod wheel) -->
      <g transform="translate(152, 112)">
        <rect x="-32" y="-44" width="64" height="88" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-22" y="-32" width="44" height="28" rx="4" fill="{pal["soft"]}" opacity="0.55"/>
        <circle cx="0" cy="18" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="0" cy="18" r="6" fill="{pal["accent"]}"/>
      </g>
      <!-- Top center: Phone handset icon -->
      <g transform="translate(400, 74)">
        <circle cx="0" cy="0" r="36" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -14 -12 C -18 -4 -8 12 4 16 C 12 19 18 14 14 8 L 8 2 C 5 0 2 4 -2 2 C -6 0 -8 -4 -6 -8 L -10 -14 Z"
              fill="{pal["accent"]}"/>
      </g>
      <!-- Right: Internet globe icon -->
      <g transform="translate(648, 112)">
        <circle cx="0" cy="0" r="38" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <ellipse cx="0" cy="0" rx="18" ry="38" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.85"/>
        <line x1="-38" y1="0" x2="38" y2="0" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.85"/>
        <line x1="-31" y1="-19" x2="31" y2="-19" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.7"/>
        <line x1="-31" y1="19" x2="31" y2="19" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.7"/>
      </g>
      <!-- Central unified smartphone -->
      {halo(400, 266, 98, pal["accent"], 0.45, 0.16)}
      <rect x="348" y="182" width="104" height="172" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="360" y="200" width="80" height="122" rx="8" fill="{pal["accent_soft"]}" opacity="0.35"/>
      <!-- Three glowing pills inside unified screen -->
      <circle cx="380" cy="242" r="10" fill="{pal["cream"]}"/>
      <circle cx="420" cy="242" r="10" fill="{pal["accent"]}"/>
      <circle cx="400" cy="278" r="10" fill="{pal["cream"]}"/>
      <rect x="374" y="302" width="52" height="6" rx="3" fill="{pal["cream"]}" opacity="0.6"/>
      <circle cx="400" cy="338" r="7" fill="{pal["cream"]}" opacity="0.8"/>
      {star4(312, 224, 10, pal["accent"])}
      {star4(492, 214, 12, pal["cream"])}
    ''')


def _s181_02(pal: dict) -> str:
    """Stories move more than numbers: dim chart & phone vs vivid submerged pier."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 374, True)}
      <!-- LEFT: Cold temperature graph fading while audience glances down -->
      <g transform="translate(76, 86)" opacity="0.62">
        <rect x="0" y="0" width="234" height="156" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="28" y1="128" x2="210" y2="128" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="28" y1="24" x2="28" y2="128" stroke="{pal["muted"]}" stroke-width="2"/>
        <polyline points="36,110 72,94 108,102 144,74 176,66 206,38" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="72" cy="94" r="4" fill="{pal["muted"]}"/>
        <circle cx="144" cy="74" r="4" fill="{pal["muted"]}"/>
        <circle cx="206" cy="38" r="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Small distracted phone glowing below -->
      <g transform="translate(152, 276) rotate(-10)" opacity="0.65">
        <rect x="0" y="0" width="52" height="82" rx="9" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="8" y="12" width="36" height="52" rx="4" fill="{pal["soft"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Vivid story photo frame of fisherman on submerged pier -->
      {halo(566, 208, 152, pal["accent"], 0.38, 0.12)}
      <rect x="424" y="72" width="284" height="248" rx="14" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Sky sun disk inside photo -->
      <circle cx="628" cy="134" r="28" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Rising water covering pier -->
      <rect x="426" y="228" width="280" height="90" rx="0" fill="{pal["shadow"]}" opacity="0.72"/>
      <path d="M 426 228 Q 470 218 514 228 T 602 228 T 706 228" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.75"/>
      <!-- Wooden pier pilings partially submerged -->
      <rect x="462" y="206" width="12" height="72" rx="3" fill="{pal["cream"]}" opacity="0.7"/>
      <rect x="524" y="212" width="12" height="66" rx="3" fill="{pal["cream"]}" opacity="0.7"/>
      <rect x="586" y="218" width="12" height="60" rx="3" fill="{pal["cream"]}" opacity="0.7"/>
      <polygon points="454,210 612,226 612,238 454,222" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Fisherman silhouette standing at edge -->
      {figure(506, 158, pal["cream"], 0.44)}
      <!-- Captivated audience heads below photo -->
      <circle cx="484" cy="356" r="14" fill="{pal["cream"]}"/>
      <circle cx="536" cy="352" r="15" fill="{pal["accent"]}"/>
      <circle cx="590" cy="356" r="14" fill="{pal["cream"]}"/>
      <circle cx="644" cy="354" r="14" fill="{pal["soft"]}"/>
    ''')


def _s181_03(pal: dict) -> str:
    """Jaw-dropping moment: open glass jar releasing tiny mosquitoes under spotlight."""
    bugs = [(368, 126, -18), (432, 108, 22), (400, 74, -8), (336, 90, -32), (466, 134, 34), (404, 152, 12)]
    bug_svg = "".join(
        f'<g transform="translate({x},{y}) rotate({ang})">'
        f'<ellipse cx="-7" cy="-5" rx="9" ry="4" fill="{pal["cream"]}" opacity="0.68" transform="rotate(-24 -7 -5)"/>'
        f'<ellipse cx="7" cy="-5" rx="9" ry="4" fill="{pal["cream"]}" opacity="0.68" transform="rotate(24 7 -5)"/>'
        f'<ellipse cx="0" cy="1" rx="3" ry="8" fill="{pal["accent"]}"/>'
        f'</g>'
        for x, y, ang in bugs
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Dramatic overhead stage spotlight -->
      <polygon points="318,0 482,0 590,376 210,376" fill="{pal["cream"]}" opacity="0.08"/>
      {halo(400, 214, 130, pal["accent"], 0.35, 0.14)}
      <!-- Lid lifted above the open glass jar -->
      <rect x="448" y="152" width="84" height="16" rx="5" fill="{pal["accent"]}" transform="rotate(24 490 160)"/>
      <!-- Glass jar -->
      {jar(336, 198, 128, 146, pal["cream"], pal["shadow"], glow=True)}
      <!-- Remaining bugs inside jar -->
      <circle cx="378" cy="284" r="4" fill="{pal["accent"]}"/>
      <circle cx="420" cy="260" r="3.5" fill="{pal["cream"]}"/>
      <circle cx="404" cy="308" r="4" fill="{pal["accent"]}"/>
      <!-- Swirling dotted escape trails -->
      <path d="M 390 214 Q 360 164 368 126" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.65"/>
      <path d="M 412 214 Q 442 158 432 108" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.55"/>
      {bug_svg}
      <!-- Stunned audience silhouettes bottom row -->
      <circle cx="132" cy="356" r="16" fill="{pal["muted"]}" opacity="0.72"/>
      <circle cx="192" cy="350" r="18" fill="{pal["cream"]}" opacity="0.82"/>
      <circle cx="256" cy="358" r="15" fill="{pal["muted"]}" opacity="0.68"/>
      <circle cx="546" cy="358" r="15" fill="{pal["muted"]}" opacity="0.68"/>
      <circle cx="608" cy="350" r="18" fill="{pal["cream"]}" opacity="0.82"/>
      <circle cx="668" cy="356" r="16" fill="{pal["muted"]}" opacity="0.72"/>
      <!-- Surprise sparks around rim -->
      {star4(294, 152, 11, pal["accent"])}
      {star4(520, 96, 12, pal["cream"])}
    ''')


def _s181_04(pal: dict) -> str:
    """18-minute limit: bloated 2-hour scroll trimmed into crisp stopwatch & coffee cup."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 390, True)}
      <!-- LEFT: Heavy bloated 2-hour lecture stack crossed out -->
      <g transform="translate(88, 102)" opacity="0.58">
        <rect x="0" y="0" width="212" height="224" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="28" y1="36" x2="184" y2="36" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="28" y1="68" x2="168" y2="68" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="28" y1="100" x2="184" y2="100" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="28" y1="132" x2="152" y2="132" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="28" y1="164" x2="178" y2="164" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="28" y1="196" x2="138" y2="196" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <!-- Scissors cut line -->
        <line x1="-16" y1="112" x2="228" y2="112" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      </g>
      <!-- RIGHT: Crisp 18-minute stopwatch wedge beside warm coffee cup -->
      <g transform="translate(514, 198)">
        {halo(0, 0, 108, pal["accent"], 0.4, 0.14)}
        <rect x="-14" y="-102" width="28" height="16" rx="4" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="80" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4.5"/>
        <!-- 18/60 wedge (~108 degrees from 12 o'clock) -->
        <path d="M 0 0 L 0 -66 A 66 66 0 0 1 62.8 20.4 Z" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="7" fill="{pal["cream"]}"/>
        <!-- Minimal clock ticks -->
        <line x1="0" y1="-74" x2="0" y2="-64" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="74" y1="0" x2="64" y2="0" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="0" y1="74" x2="0" y2="64" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="-74" y1="0" x2="-64" y2="0" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Steaming coffee cup on right edge -->
      <g transform="translate(658, 250)">
        <path d="M -28 -26 L 28 -26 L 22 26 Q 20 34 10 34 L -10 34 Q -20 34 -22 26 Z" fill="{pal["cream"]}"/>
        <path d="M 26 -16 Q 44 -16 44 -2 Q 44 12 24 12" fill="none" stroke="{pal["cream"]}" stroke-width="5.5" stroke-linecap="round"/>
        <ellipse cx="0" cy="36" rx="34" ry="6" fill="{pal["accent"]}"/>
        <path d="M -10 -38 Q -16 -52 -6 -62" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <path d="M 10 -36 Q 4 -50 14 -60" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.7"/>
      </g>
    ''')


def _s181_05(pal: dict) -> str:
    """Conversational rhythm: rigid mirror script vs warm lively café chat."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Stiff statue figure reading a rigid vertical sheet -->
      <g opacity="0.68">
        {figure(164, 148, pal["muted"], 0.88)}
        <rect x="214" y="176" width="54" height="72" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="226" y1="194" x2="256" y2="194" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="226" y1="210" x2="256" y2="210" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="226" y1="226" x2="248" y2="226" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Cold vertical mirror frame -->
        <rect x="298" y="96" width="16" height="252" rx="6" fill="{pal["soft"]}" opacity="0.45"/>
      </g>
      <!-- RIGHT: Warm café table with animated speech waves -->
      {halo(592, 180, 128, pal["accent"], 0.36, 0.12)}
      <!-- Café round table -->
      <rect x="526" y="254" width="132" height="12" rx="5" fill="{pal["cream"]}"/>
      <rect x="586" y="266" width="12" height="100" fill="{pal["shadow"]}"/>
      <rect x="556" y="356" width="72" height="10" rx="5" fill="{pal["shadow"]}"/>
      <!-- Two cups on café table -->
      <rect x="550" y="232" width="22" height="22" rx="4" fill="{pal["accent"]}"/>
      <rect x="612" y="232" width="22" height="22" rx="4" fill="{pal["cream"]}"/>
      <!-- Two relaxed figures leaning in -->
      {figure(494, 152, pal["cream"], 0.85)}
      {figure(690, 152, pal["accent"], 0.85)}
      <!-- Flowing organic speech wave between them -->
      <path d="M 526 126 Q 558 92 592 126 T 658 126" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <path d="M 540 154 Q 566 134 592 154 T 644 154" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.72"/>
    ''')


def _s181_06(pal: dict) -> str:
    """Show something new and human: grandmother & child heart bond in front of courthouse."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Faint courthouse pillars receding into background -->
      <g opacity="0.22">
        <polygon points="150,116 400,48 650,116" fill="{pal["muted"]}"/>
        <rect x="176" y="124" width="28" height="248" fill="{pal["muted"]}"/>
        <rect x="274" y="124" width="28" height="248" fill="{pal["muted"]}"/>
        <rect x="498" y="124" width="28" height="248" fill="{pal["muted"]}"/>
        <rect x="596" y="124" width="28" height="248" fill="{pal["muted"]}"/>
      </g>
      <!-- Warm glowing central spotlight circle -->
      {halo(400, 224, 134, pal["accent"], 0.45, 0.16)}
      <!-- Elder figure (grandmother) -->
      {figure(358, 148, pal["cream"], 0.92)}
      <!-- Child figure standing close beside -->
      {figure(442, 206, pal["accent"], 0.64)}
      <!-- Gentle bridging spark/heart above them -->
      <path d="M 400 132 C 378 112 376 92 390 88 C 396 86 399 90 400 94 C 401 90 404 86 410 88 C 424 92 422 112 400 132 Z"
            fill="{pal["accent"]}"/>
      <!-- Subtle radiating hope stars -->
      {star4(322, 106, 12, pal["cream"])}
      {star4(484, 118, 14, pal["accent"])}
      {star4(400, 58, 9, pal["cream"])}
      <!-- Soft circular ground spotlight -->
      <ellipse cx="400" cy="372" rx="146" ry="14" fill="{pal["accent"]}" opacity="0.22"/>
    ''')


def _s181_07(pal: dict) -> str:
    """Few words on each slide: ultra-thin laptop pulled from a classic office envelope."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Large clean minimalist stage screen in back -->
      <rect x="96" y="54" width="608" height="222" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.88"/>
      <!-- Single clean horizontal glow line on slide (minimalism) -->
      <line x1="250" y1="164" x2="550" y2="164" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
      <!-- Spotlight halo centered on the reveal -->
      {halo(400, 266, 132, pal["accent"], 0.42, 0.16)}
      <!-- Classic vertical manila office envelope -->
      <g transform="translate(274, 214)">
        <rect x="0" y="34" width="252" height="148" rx="8" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Open flap flipped downward/back -->
        <polygon points="0,34 126,0 252,34" fill="{pal["muted"]}" opacity="0.6" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <!-- Envelope string tie clasp dots -->
        <circle cx="126" cy="112" r="8" fill="{pal["cream"]}"/>
        <circle cx="126" cy="144" r="8" fill="{pal["cream"]}"/>
        <line x1="126" y1="112" x2="126" y2="144" stroke="{pal["shadow"]}" stroke-width="3"/>
      </g>
      <!-- Ultra-thin sleek laptop emerging upward from envelope -->
      <g transform="translate(292, 168)">
        <rect x="0" y="0" width="216" height="82" rx="6" fill="{pal["cream"]}"/>
        <rect x="14" y="12" width="188" height="58" rx="4" fill="{pal["bg_dark"]}"/>
        <circle cx="108" cy="41" r="10" fill="{pal["accent"]}"/>
        <!-- Razor-thin base rim edge -->
        <rect x="-12" y="82" width="240" height="10" rx="4" fill="{pal["cream"]}"/>
      </g>
      {star4(236, 174, 12, pal["accent"])}
      {star4(564, 162, 14, pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 182 — Jay Sullivan (Simply Said)
# ---------------------------------------------------------------------------

def _s182_01(pal: dict) -> str:
    """Put listener first: 20 stacked slides behind vs single decision target front."""
    stack = "".join(
        f'<rect x="{92 + i * 6}" y="{134 + i * 10}" width="172" height="114" rx="8" '
        f'fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="{0.35 + i * 0.08:.2f}"/>'
        for i in range(6)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Heavy stack of back-office database slides -->
      <g opacity="0.72">
        {stack}
        <!-- Cylinder DB hint on front dimmed slide -->
        <ellipse cx="208" cy="216" rx="34" ry="10" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="174" y="216" width="68" height="44" fill="{pal["muted"]}" opacity="0.35"/>
        <ellipse cx="208" cy="260" rx="34" ry="10" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- Center arrow shifting spotlight to listener decision -->
      <line x1="322" y1="224" x2="404" y2="224" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <polygon points="418,224 394,210 394,238" fill="{pal["accent"]}"/>
      <!-- RIGHT: Listener figure centered facing glowing decision card -->
      {halo(562, 198, 128, pal["accent"], 0.42, 0.16)}
      <rect x="444" y="108" width="236" height="178" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Decision fork inside card -->
      <line x1="488" y1="196" x2="544" y2="196" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 544 196 Q 574 196 594 156 L 626 156" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 544 196 Q 574 196 594 236 L 626 236" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.55"/>
      {checkmark(634, 156, 20, pal["accent"], pal["cream"])}
      <circle cx="634" cy="236" r="14" fill="{pal["muted"]}" opacity="0.45"/>
      <!-- Listener badge/silhouette bottom right -->
      <circle cx="562" cy="336" r="22" fill="{pal["cream"]}"/>
    ''')


def _s182_02(pal: dict) -> str:
    """Start with conclusion: tangled detour loop vs straight direct arrow."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- TOP ROW: Tangled rambling path to small late flag -->
      <g opacity="0.62">
        <circle cx="106" cy="140" r="16" fill="{pal["muted"]}"/>
        <path d="M 122 140 C 166 64 230 206 278 122 C 326 42 368 206 430 128 C 472 78 518 176 588 140"
              fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Small detour icons: clock, envelope, dot -->
        <circle cx="278" cy="122" r="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="414" y="114" width="28" height="20" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="598" y="112" width="12" height="58" rx="3" fill="{pal["muted"]}"/>
        <polygon points="610,112 652,126 610,140" fill="{pal["muted"]}"/>
      </g>
      <line x1="72" y1="224" x2="728" y2="224" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="6 8" opacity="0.22"/>
      <!-- BOTTOM ROW: Lead with the conclusion — bold crisp straight arrow -->
      {halo(644, 304, 72, pal["accent"], 0.45, 0.18)}
      <circle cx="116" cy="304" r="26" fill="{pal["accent"]}"/>
      {checkmark(116, 304, 26, pal["accent"], pal["cream"])}
      <line x1="152" y1="304" x2="578" y2="304" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="604,304 566,282 566,326" fill="{pal["cream"]}"/>
      <!-- Flag/target destination -->
      <rect x="632" y="264" width="10" height="82" rx="4" fill="{pal["cream"]}"/>
      <polygon points="642,266 704,286 642,306" fill="{pal["accent"]}"/>
    ''')


def _s182_03(pal: dict) -> str:
    """Listen without preparing reply: pen resting flat, calm empathy waves across table."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Two figures across calm meeting table -->
      {figure(188, 136, pal["accent"], 0.9)}
      {figure(612, 136, pal["cream"], 0.9)}
      <!-- Wide calm table -->
      <rect x="116" y="262" width="568" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="166" y="278" width="16" height="90" fill="{pal["shadow"]}"/>
      <rect x="618" y="278" width="16" height="90" fill="{pal["shadow"]}"/>
      <!-- Pen resting flat down on open notepad (no interrupting) -->
      <g transform="translate(466, 228)">
        <rect x="0" y="16" width="104" height="18" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <rect x="12" y="4" width="76" height="10" rx="5" fill="{pal["accent"]}" transform="rotate(-3 50 9)"/>
        <polygon points="88,2 104,7 88,12" fill="{pal["cream"]}"/>
      </g>
      <!-- Calm concentric listening waves radiating from listener -->
      {halo(400, 148, 86, pal["accent"], 0.45, 0.14)}
      <path d="M 268 128 Q 318 86 368 128" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 284 158 Q 326 128 368 158" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" opacity="0.72"/>
      <path d="M 432 128 Q 482 86 532 128" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 432 158 Q 474 128 516 158" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.72"/>
      <!-- Soft center heart-dot representing trust -->
      <circle cx="400" cy="148" r="14" fill="{pal["accent"]}"/>
    ''')


def _s182_04(pal: dict) -> str:
    """Simple direct words: tangled jargon gears vs crisp clock & meeting room card."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Confusing jargon gears & tangled maze -->
      <g opacity="0.62">
        {gear(156, 174, 58, 44, 10, pal["muted"], pal["bg_dark"])}
        {gear(256, 232, 46, 34, 8, pal["soft"], pal["bg_dark"])}
        {gear(244, 118, 34, 24, 7, pal["muted"], pal["bg_dark"])}
        <path d="M 96 296 Q 160 250 200 310 T 316 286" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 5" opacity="0.5"/>
      </g>
      <!-- RIGHT: Simple crystal-clear meeting time & room card -->
      {halo(596, 206, 138, pal["accent"], 0.42, 0.14)}
      <rect x="466" y="106" width="260" height="200" rx="18" fill="{pal["cream"]}"/>
      <!-- Crisp minimal clock on left half of card -->
      <circle cx="546" cy="196" r="46" fill="{pal["shadow"]}"/>
      <line x1="546" y1="196" x2="546" y2="164" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="546" y1="196" x2="572" y2="206" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="546" cy="196" r="5" fill="{pal["accent"]}"/>
      <!-- Minimal door/room emblem on right half of card -->
      <rect x="626" y="152" width="60" height="88" rx="6" fill="{pal["accent"]}"/>
      <circle cx="672" cy="198" r="5" fill="{pal["cream"]}"/>
      <!-- Single checkmark bottom strip -->
      {checkmark(596, 272, 18, pal["accent"], pal["cream"])}
    ''')


def _s182_05(pal: dict) -> str:
    """Feedback on facts not labels: cracked stamp vs objective calendar & lightbulb."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Harsh judgment label bouncing off a wall -->
      <g opacity="0.65">
        <rect x="278" y="88" width="26" height="260" rx="4" fill="{pal["muted"]}"/>
        <g transform="translate(154, 198) rotate(-14)">
          <polygon points="-64,-28 42,-28 72,0 42,28 -64,28" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
          <circle cx="44" cy="0" r="6" fill="{pal["muted"]}"/>
          <line x1="-44" y1="0" x2="22" y2="0" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        </g>
        <!-- Rebound dashed lines -->
        <line x1="230" y1="158" x2="266" y2="140" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
        <line x1="236" y1="224" x2="268" y2="244" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      </g>
      <!-- RIGHT: Clean calendar with 2 objective late dots + solution spark -->
      <g transform="translate(468, 108)">
        <rect x="0" y="20" width="224" height="196" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="0" y="20" width="224" height="44" rx="14" fill="{pal["accent"]}"/>
        <rect x="44" y="4" width="14" height="32" rx="6" fill="{pal["cream"]}"/>
        <rect x="166" y="4" width="14" height="32" rx="6" fill="{pal["cream"]}"/>
        <!-- Day grid dots -->
        <circle cx="44" cy="104" r="10" fill="{pal["muted"]}" opacity="0.45"/>
        <circle cx="92" cy="104" r="10" fill="{pal["muted"]}" opacity="0.45"/>
        <circle cx="140" cy="104" r="10" fill="{pal["accent"]}"/>
        <circle cx="188" cy="104" r="10" fill="{pal["muted"]}" opacity="0.45"/>
        <circle cx="44" cy="154" r="10" fill="{pal["muted"]}" opacity="0.45"/>
        <circle cx="92" cy="154" r="10" fill="{pal["accent"]}"/>
        <circle cx="140" cy="154" r="10" fill="{pal["muted"]}" opacity="0.45"/>
        <circle cx="188" cy="154" r="10" fill="{pal["cream"]}"/>
        <!-- Bell / reminder spark rising from right -->
        {halo(222, 184, 42, pal["accent"], 0.45, 0.2)}
        {checkmark(222, 184, 22, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s182_06(pal: dict) -> str:
    """Let pauses speak: proposal sheet, three glowing pause dots, approving nod."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Proposal sheet standing on left -->
      <g transform="translate(118, 114)">
        <rect x="0" y="0" width="176" height="224" rx="12" fill="{pal["cream"]}"/>
        <rect x="28" y="34" width="96" height="12" rx="4" fill="{pal["shadow"]}" opacity="0.7"/>
        <rect x="28" y="66" width="120" height="8" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="28" y="88" width="108" height="8" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="28" y="138" width="120" height="44" rx="8" fill="{pal["accent"]}"/>
      </g>
      <!-- CENTER: Three serene golden pause dots floating in wide breathing space -->
      {halo(420, 220, 96, pal["accent"], 0.42, 0.14)}
      <circle cx="364" cy="220" r="16" fill="{pal["accent"]}"/>
      <circle cx="420" cy="220" r="16" fill="{pal["cream"]}"/>
      <circle cx="476" cy="220" r="16" fill="{pal["accent"]}"/>
      <!-- Quiet breathing arcs -->
      <path d="M 356 164 Q 420 132 484 164" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 7" opacity="0.45"/>
      <path d="M 356 276 Q 420 308 484 276" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 7" opacity="0.45"/>
      <!-- RIGHT: Accepting checkmark badge rising with clarity -->
      {halo(632, 220, 74, pal["accent"], 0.45, 0.18)}
      {checkmark(632, 220, 48, pal["accent"], pal["cream"])}
      {star4(688, 152, 12, pal["cream"])}
    ''')


def _s182_07(pal: dict) -> str:
    """Ask for the clear next step: drifting bubbles vs two people + date + arrow."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Two coffee cups with aimless clouds drifting apart -->
      <g opacity="0.6">
        <rect x="116" y="274" width="52" height="46" rx="8" fill="{pal["muted"]}"/>
        <rect x="232" y="274" width="52" height="46" rx="8" fill="{pal["muted"]}"/>
        <circle cx="142" cy="186" r="32" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
        <circle cx="258" cy="148" r="36" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
        <path d="M 142 150 L 96 96" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 6"/>
        <path d="M 258 108 L 314 78" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 6"/>
      </g>
      <!-- RIGHT: Concrete next-step blueprint card: 2 avatars + date + arrow -->
      {halo(598, 212, 138, pal["accent"], 0.4, 0.14)}
      <rect x="462" y="108" width="272" height="208" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Two assigned owner avatars -->
      <circle cx="526" cy="176" r="24" fill="{pal["cream"]}"/>
      <circle cx="586" cy="176" r="24" fill="{pal["accent"]}"/>
      <!-- Calendar date tile -->
      <rect x="634" y="150" width="62" height="54" rx="10" fill="{pal["cream"]}"/>
      <rect x="634" y="150" width="62" height="18" rx="6" fill="{pal["accent"]}"/>
      <circle cx="665" cy="186" r="7" fill="{pal["shadow"]}"/>
      <!-- Bold forward execution arrow to flag -->
      <line x1="504" y1="258" x2="650" y2="258" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="676,258 642,238 642,278" fill="{pal["accent"]}"/>
    ''')


# ---------------------------------------------------------------------------
# BOOK 183 — Thich Nhat Hanh (The Art of Communicating)
# ---------------------------------------------------------------------------

def _s183_01(pal: dict) -> str:
    """Nourishment of full presence: phones face-down at edges, warm shared meal glow."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Two figures dining warmly -->
      {figure(230, 138, pal["cream"], 0.88)}
      {figure(570, 138, pal["cream"], 0.88)}
      <!-- Dining table -->
      <rect x="92" y="266" width="616" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="136" y="284" width="16" height="82" fill="{pal["shadow"]}"/>
      <rect x="648" y="284" width="16" height="82" fill="{pal["shadow"]}"/>
      <!-- Two phones placed face-down at far table edges (muted) -->
      <rect x="114" y="256" width="46" height="10" rx="3" fill="{pal["muted"]}" opacity="0.65"/>
      <rect x="640" y="256" width="46" height="10" rx="3" fill="{pal["muted"]}" opacity="0.65"/>
      <!-- Warm glowing centerpiece candle & mutual gaze arc -->
      {halo(400, 200, 118, pal["accent"], 0.42, 0.16)}
      <rect x="392" y="220" width="16" height="46" rx="3" fill="{pal["cream"]}"/>
      <path d="M 400 184 C 386 202 388 218 400 220 C 412 218 414 202 400 184 Z" fill="{pal["accent"]}"/>
      <!-- Shared bowls -->
      <path d="M 278 266 Q 278 238 336 238 Q 336 266 307 266 Z" fill="{pal["accent_soft"]}"/>
      <path d="M 464 266 Q 464 238 522 238 Q 522 266 493 266 Z" fill="{pal["accent_soft"]}"/>
      <!-- Direct luminous eye-contact arc -->
      <path d="M 276 138 Q 400 100 524 138" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
    ''')


def _s183_02(pal: dict) -> str:
    """Deep listening eases suffering: heavy dark cloud exhaled and dissolving."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Heavy dark cloud lifting upward and breaking into soft rings -->
      <g opacity="0.58">
        <ellipse cx="250" cy="112" rx="68" ry="30" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="222" cy="96" r="24" fill="{pal["shadow"]}"/>
        <circle cx="268" cy="94" r="28" fill="{pal["shadow"]}"/>
      </g>
      <!-- Dissolving gentle air circles moving up-right -->
      <circle cx="348" cy="98" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.45"/>
      <circle cx="404" cy="82" r="10" fill="none" stroke="{pal["accent"]}" stroke-width="2.2" opacity="0.6"/>
      <circle cx="456" cy="68" r="6" fill="{pal["accent"]}" opacity="0.72"/>
      <!-- Left: Tired speaker exhaling softly -->
      {figure(252, 178, pal["cream"], 0.92)}
      <!-- Right: Calm deep listener inside glowing halo -->
      {halo(544, 212, 118, pal["accent"], 0.42, 0.14)}
      {figure(544, 168, pal["accent"], 0.94)}
      <!-- Soft receptive sound waves flowing left to right -->
      <path d="M 328 192 Q 378 164 428 192" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.68"/>
      <path d="M 342 222 Q 386 198 430 222" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Small sprouting leaf between them representing relief -->
      <path d="M 400 372 L 400 318" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <ellipse cx="384" cy="334" rx="16" ry="8" transform="rotate(-30 384 334)" fill="{pal["accent"]}"/>
      <ellipse cx="416" cy="326" rx="16" ry="8" transform="rotate(30 416 326)" fill="{pal["cream"]}"/>
    ''')


def _s183_03(pal: dict) -> str:
    """Kind and true words: jagged blade speech transforming through calm wave into lotus."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Sharp jagged spiky bubble -->
      <polygon points="100,192 128,144 156,164 188,118 214,162 252,142 238,196 268,236 222,238 206,282 174,242 126,268 134,218"
               fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-linejoin="round" opacity="0.8"/>
      <!-- CENTER: Calm concentric breath rings filtering anger -->
      {halo(400, 200, 74, pal["cream"], 0.4, 0.12)}
      <path d="M 314 200 Q 348 158 382 200 T 450 200 T 486 200" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- RIGHT: Smooth glowing lotus-petal bubble -->
      {halo(610, 204, 114, pal["accent"], 0.45, 0.16)}
      <g transform="translate(610, 212)">
        <ellipse cx="-38" cy="14" rx="22" ry="44" transform="rotate(-38 -38 14)" fill="{pal["accent_soft"]}"/>
        <ellipse cx="38" cy="14" rx="22" ry="44" transform="rotate(38 38 14)" fill="{pal["accent_soft"]}"/>
        <ellipse cx="-18" cy="0" rx="22" ry="50" transform="rotate(-18 -18 0)" fill="{pal["cream"]}" opacity="0.92"/>
        <ellipse cx="18" cy="0" rx="22" ry="50" transform="rotate(18 18 0)" fill="{pal["cream"]}" opacity="0.92"/>
        <ellipse cx="0" cy="-10" rx="20" ry="56" fill="{pal["accent"]}"/>
      </g>
      {star4(610, 108, 12, pal["cream"])}
    ''')


def _s183_04(pal: dict) -> str:
    """Tend anger before speaking: paused email draft vs open doorway to garden breath."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 386, True)}
      <!-- LEFT: Laptop with spiked draft email halted before send button -->
      <g transform="translate(76, 136)" opacity="0.72">
        <rect x="0" y="0" width="234" height="156" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <line x1="28" y1="42" x2="188" y2="42" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="28" y1="72" x2="206" y2="72" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="28" y1="102" x2="164" y2="102" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Paused send button -->
        <rect x="148" y="118" width="60" height="24" rx="12" fill="{pal["accent"]}" opacity="0.55"/>
        <!-- Laptop base -->
        <rect x="-18" y="156" width="270" height="14" rx="6" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Arched doorway opening to serene tree & swirling calm breath -->
      {halo(588, 198, 136, pal["accent"], 0.36, 0.14)}
      <path d="M 484 370 L 484 184 A 104 104 0 0 1 692 184 L 692 370 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Calm garden tree inside doorway -->
      <rect x="578" y="252" width="20" height="118" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
      <circle cx="588" cy="212" r="54" fill="{pal["accent"]}"/>
      <circle cx="556" cy="236" r="32" fill="{pal["accent_soft"]}"/>
      <circle cx="622" cy="232" r="30" fill="{pal["accent_soft"]}"/>
      <!-- Flowing breath curves in front of tree -->
      <path d="M 508 296 Q 558 272 608 296 T 668 296" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.72"/>
      <circle cx="534" cy="148" r="10" fill="{pal["cream"]}" opacity="0.8"/>
    ''')


def _s183_05(pal: dict) -> str:
    """Recognize other's presence: closed laptop lid turning to joyful child & ball."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Desk at left with laptop CLOSED shut -->
      <rect x="86" y="256" width="174" height="14" rx="5" fill="{pal["muted"]}"/>
      <rect x="116" y="270" width="12" height="98" fill="{pal["shadow"]}"/>
      <rect x="218" y="270" width="12" height="98" fill="{pal["shadow"]}"/>
      <!-- Closed flat laptop -->
      <rect x="122" y="242" width="102" height="14" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Warm halo uniting father & child -->
      {halo(494, 212, 134, pal["accent"], 0.42, 0.16)}
      <!-- Father turned fully toward child -->
      {figure(418, 138, pal["cream"], 0.94)}
      <!-- Joyful child holding glowing soccer ball -->
      {figure(558, 204, pal["accent"], 0.66)}
      <circle cx="614" cy="256" r="22" fill="{pal["cream"]}"/>
      <polygon points="614,244 624,251 620,263 608,263 604,251" fill="{pal["shadow"]}"/>
      <!-- Warm connection sparks above child -->
      {star4(558, 142, 14, pal["accent"])}
      {star4(492, 114, 10, pal["cream"])}
      {star4(626, 174, 10, pal["cream"])}
    ''')


def _s183_06(pal: dict) -> str:
    """Communicate with yourself: piled boxes & cracked plate vs inward mirror calm."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Heavy towering stack of yes-requests pressing down -->
      <g opacity="0.68">
        <rect x="118" y="242" width="164" height="44" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="130" y="190" width="140" height="44" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="112" y="138" width="176" height="44" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="140" y="86" width="120" height="44" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Cracked plate fragments on floor -->
        <path d="M 110 348 L 194 348 L 180 364 L 124 364 Z" fill="{pal["muted"]}"/>
        <line x1="152" y1="344" x2="146" y2="366" stroke="{pal["bg_dark"]}" stroke-width="3"/>
        <path d="M 218 352 L 266 346 L 258 364 Z" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Quiet inward reflection inside serene concentric circles -->
      {halo(596, 212, 134, pal["accent"], 0.44, 0.16)}
      <circle cx="596" cy="212" r="88" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>
      <circle cx="596" cy="212" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Minimal heart/core glowing inside center figure chest -->
      <circle cx="596" cy="184" r="18" fill="{pal["cream"]}"/>
      <path d="M 564 252 Q 596 208 628 252 Z" fill="{pal["cream"]}"/>
      <circle cx="596" cy="232" r="10" fill="{pal["accent"]}"/>
      {star4(596, 94, 12, pal["accent"])}
    ''')


def _s183_07(pal: dict) -> str:
    """Repair sincerely after rift: kintsugi vessel mended with glowing golden seam."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 224, 146, pal["accent"], 0.4, 0.14)}
      <!-- Classic ceramic bowl mended with glowing golden seam -->
      <g transform="translate(400, 232)">
        <path d="M -146 -40 C -146 68 -80 112 0 112 C 80 112 146 68 146 -40 Z"
              fill="{pal["cream"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Rim ellipse -->
        <ellipse cx="0" cy="-40" rx="146" ry="28" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Glowing kintsugi golden repair seams -->
        <path d="M -28 -14 L -8 24 L -36 56 L -10 108" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M -8 24 L 38 42 L 72 16" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M -36 56 L -78 68" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Soft luminous sparkle right on main seam -->
        {star4(-8, 24, 18, pal["cream"])}
      </g>
      <!-- Two small figure emblems moving together gently above rim -->
      <circle cx="348" cy="112" r="18" fill="{pal["cream"]}"/>
      <circle cx="452" cy="112" r="18" fill="{pal["accent"]}"/>
      <path d="M 372 112 Q 400 88 428 112" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      {star4(236, 174, 10, pal["accent"])}
      {star4(564, 166, 12, pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 184 — VandeHei, Allen, Schwartz (Smart Brevity)
# ---------------------------------------------------------------------------

def _s184_01(pal: dict) -> str:
    """Smart brevity is respect: bloated long scroll folded into one glowing crisp card."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: Towering overwhelming long email scroll -->
      <g transform="translate(94, 58)" opacity="0.62">
        <rect x="0" y="0" width="174" height="302" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<rect x="22" y="{y}" width="{128 if i % 3 else 104}" height="8" rx="4" fill="{pal["muted"]}"/>' for i, y in enumerate(range(28, 276, 22)))}
      </g>
      <!-- Crisp folding arrow -->
      <line x1="300" y1="210" x2="392" y2="210" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="416,210 384,192 384,228" fill="{pal["accent"]}"/>
      <!-- RIGHT: Compact radiant crisp brief card + 20s mini timer -->
      {halo(574, 212, 134, pal["accent"], 0.42, 0.16)}
      <rect x="444" y="128" width="260" height="168" rx="16" fill="{pal["cream"]}"/>
      <rect x="478" y="162" width="124" height="18" rx="6" fill="{pal["accent"]}"/>
      <rect x="478" y="198" width="192" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.65"/>
      <rect x="478" y="220" width="172" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.65"/>
      <rect x="478" y="242" width="144" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.65"/>
      <!-- Fast wedge clock resting top-right -->
      <circle cx="688" cy="126" r="30" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <path d="M 688 126 L 688 104 A 22 22 0 0 1 707 137 Z" fill="{pal["accent"]}"/>
    ''')


def _s184_02(pal: dict) -> str:
    """Stopping opening line: fluff lines pushed down, crisp fast shipping bar spotlighted."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Tall clean newsletter card centered -->
      <rect x="190" y="56" width="420" height="312" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Spotlighted top lead bar popping forward -->
      {halo(400, 126, 124, pal["accent"], 0.42, 0.16)}
      <rect x="160" y="88" width="480" height="84" rx="14" fill="{pal["cream"]}"/>
      <!-- Visual 5 dots -> 2 dots speed comparison inside hero bar -->
      <circle cx="212" cy="130" r="10" fill="{pal["muted"]}" opacity="0.5"/>
      <circle cx="240" cy="130" r="10" fill="{pal["muted"]}" opacity="0.5"/>
      <circle cx="268" cy="130" r="10" fill="{pal["muted"]}" opacity="0.5"/>
      <circle cx="296" cy="130" r="10" fill="{pal["muted"]}" opacity="0.5"/>
      <circle cx="324" cy="130" r="10" fill="{pal["muted"]}" opacity="0.5"/>
      <line x1="358" y1="130" x2="454" y2="130" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="476,130 448,114 448,146" fill="{pal["accent"]}"/>
      <circle cx="516" cy="130" r="14" fill="{pal["accent"]}"/>
      <circle cx="556" cy="130" r="14" fill="{pal["accent"]}"/>
      <!-- Dimmed unimportant fluff below -->
      <g opacity="0.34">
        <rect x="234" y="214" width="332" height="10" rx="5" fill="{pal["cream"]}"/>
        <rect x="234" y="242" width="290" height="10" rx="5" fill="{pal["cream"]}"/>
        <rect x="234" y="270" width="318" height="10" rx="5" fill="{pal["cream"]}"/>
        <rect x="234" y="298" width="240" height="10" rx="5" fill="{pal["cream"]}"/>
        <rect x="234" y="326" width="280" height="10" rx="5" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s184_03(pal: dict) -> str:
    """Say why it matters: dry error-code gears vs speed progress bar cut in half."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 386, True)}
      <!-- LEFT: Cluttered cryptic error gears -->
      <g opacity="0.62">
        {gear(148, 152, 46, 34, 8, pal["muted"], pal["bg_dark"])}
        {gear(244, 214, 52, 38, 9, pal["soft"], pal["bg_dark"])}
        <rect x="92" y="264" width="112" height="12" rx="4" fill="{pal["muted"]}"/>
        <rect x="92" y="288" width="84" height="12" rx="4" fill="{pal["muted"]}"/>
        <rect x="92" y="312" width="132" height="12" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Crystal-clear speed win card -->
      {halo(594, 206, 134, pal["accent"], 0.42, 0.14)}
      <rect x="444" y="114" width="300" height="190" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Old slow full bar -->
      <rect x="478" y="156" width="232" height="24" rx="12" fill="{pal["muted"]}" opacity="0.4"/>
      <!-- New fast half bar glowing -->
      <rect x="478" y="206" width="116" height="28" rx="14" fill="{pal["accent"]}"/>
      <!-- Lightning bolt accent icon -->
      <polygon points="646,192 622,226 642,226 632,262 670,218 648,218" fill="{pal["cream"]}"/>
      {checkmark(504, 266, 18, pal["accent"], pal["cream"])}
      <rect x="536" y="260" width="84" height="12" rx="6" fill="{pal["cream"]}" opacity="0.82"/>
    ''')


def _s184_04(pal: dict) -> str:
    """One idea per message: 4 tangled overlapping sheets vs single spotlighted request."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Four overlapping competing task sheets knotted -->
      <g opacity="0.68">
        <rect x="94" y="96" width="120" height="148" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(-12 154 170)"/>
        <rect x="148" y="118" width="120" height="148" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(8 208 192)"/>
        <rect x="116" y="148" width="120" height="148" rx="8" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="3" transform="rotate(-4 176 222)"/>
        <circle cx="196" cy="212" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      </g>
      <!-- RIGHT: Single clean spotlighted envelope with one crisp check star -->
      {halo(598, 212, 134, pal["accent"], 0.45, 0.16)}
      <rect x="478" y="138" width="240" height="156" rx="14" fill="{pal["cream"]}"/>
      <polyline points="484,146 598,228 712,146" fill="none" stroke="{pal["shadow"]}" stroke-width="4" stroke-linejoin="round" opacity="0.5"/>
      <circle cx="598" cy="216" r="32" fill="{pal["accent"]}"/>
      {checkmark(598, 216, 32, pal["accent"], pal["cream"])}
      {star4(598, 92, 14, pal["accent"])}
    ''')


def _s184_05(pal: dict) -> str:
    """Use bold & bullets: brick wall of text on phone vs scannable 3 bullet points."""
    wall = "".join(
        f'<rect x="150" y="{y}" width="112" height="7" rx="3" fill="{pal["muted"]}" opacity="0.65"/>'
        for y in range(114, 304, 15)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Phone screen packed with dense unreadable brick wall -->
      <g opacity="0.72">
        <rect x="130" y="76" width="152" height="270" rx="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        {wall}
      </g>
      <!-- RIGHT: Phone screen crystal clear with 3 bold bulleted points -->
      {halo(596, 212, 138, pal["accent"], 0.4, 0.14)}
      <rect x="520" y="76" width="152" height="270" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Point 1 -->
      <circle cx="548" cy="140" r="9" fill="{pal["accent"]}"/>
      <rect x="568" y="132" width="44" height="10" rx="4" fill="{pal["accent"]}"/>
      <rect x="568" y="148" width="80" height="7" rx="3" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Point 2 -->
      <circle cx="548" cy="208" r="9" fill="{pal["accent"]}"/>
      <rect x="568" y="200" width="52" height="10" rx="4" fill="{pal["accent"]}"/>
      <rect x="568" y="216" width="76" height="7" rx="3" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Point 3 -->
      <circle cx="548" cy="276" r="9" fill="{pal["accent"]}"/>
      <rect x="568" y="268" width="40" height="10" rx="4" fill="{pal["accent"]}"/>
      <rect x="568" y="284" width="82" height="7" rx="3" fill="{pal["cream"]}" opacity="0.82"/>
    ''')


def _s184_06(pal: dict) -> str:
    """Offer depth only on demand: crisp summary sheet front, thick appendix tucked back."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Thick appendix sheets neatly tucked behind in depth -->
      <rect x="292" y="76" width="290" height="256" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.5"/>
      <rect x="266" y="92" width="290" height="256" rx="14" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5" opacity="0.72"/>
      <!-- Small grid table hint peeking out on appendix -->
      <line x1="518" y1="128" x2="518" y2="306" stroke="{pal["muted"]}" stroke-width="2" opacity="0.55"/>
      <line x1="546" y1="128" x2="546" y2="306" stroke="{pal["muted"]}" stroke-width="2" opacity="0.55"/>
      <line x1="504" y1="168" x2="564" y2="168" stroke="{pal["muted"]}" stroke-width="2" opacity="0.55"/>
      <!-- Crisp front executive summary sheet with 3 KPI dots & check -->
      {halo(370, 232, 134, pal["accent"], 0.42, 0.16)}
      <rect x="218" y="114" width="302" height="242" rx="16" fill="{pal["cream"]}"/>
      <rect x="254" y="148" width="142" height="16" rx="6" fill="{pal["shadow"]}" opacity="0.75"/>
      <!-- Three crisp key KPI circles -->
      <circle cx="284" cy="216" r="26" fill="{pal["accent"]}"/>
      <circle cx="368" cy="216" r="26" fill="{pal["shadow"]}"/>
      <circle cx="452" cy="216" r="26" fill="{pal["accent_soft"]}"/>
      <!-- Approval bar bottom -->
      <rect x="254" y="276" width="176" height="42" rx="10" fill="{pal["accent"]}" opacity="0.24"/>
      {checkmark(454, 297, 20, pal["accent"], pal["cream"])}
    ''')


def _s184_07(pal: dict) -> str:
    """Subject line is the message: vague faded envelopes behind, crisp lit header front."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Faded blank ambiguous envelopes behind -->
      <rect x="130" y="74" width="320" height="84" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.45"/>
      <rect x="150" y="128" width="320" height="84" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.55"/>
      <rect x="170" y="182" width="320" height="84" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.65"/>
      <!-- Front crystal-clear envelope with bold luminous subject strip -->
      {halo(464, 260, 142, pal["accent"], 0.45, 0.16)}
      <rect x="254" y="206" width="420" height="142" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Bold lit subject bar at top -->
      <rect x="254" y="206" width="420" height="52" rx="12" fill="{pal["accent"]}"/>
      <rect x="284" y="224" width="188" height="16" rx="6" fill="{pal["cream"]}"/>
      <!-- Tiny calendar deadline icon embedded in subject -->
      <rect x="594" y="216" width="42" height="32" rx="6" fill="{pal["cream"]}"/>
      <circle cx="615" cy="232" r="6" fill="{pal["accent"]}"/>
      <!-- Crisp minimal body check -->
      {checkmark(616, 304, 22, pal["cream"], pal["shadow"])}
      <rect x="284" y="294" width="160" height="10" rx="5" fill="{pal["muted"]}" opacity="0.6"/>
      <rect x="284" y="316" width="112" height="10" rx="5" fill="{pal["muted"]}" opacity="0.6"/>
    ''')


# ---------------------------------------------------------------------------
# BOOK 185 — Gary Chapman (The 5 Love Languages)
# ---------------------------------------------------------------------------

def _s185_01(pal: dict) -> str:
    """Different love languages: mismatched wave frequencies (square vs smooth sine)."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Husband sending practical wrench square-wave signals -->
      {figure(148, 152, pal["cream"], 0.88)}
      <polyline points="208,162 232,162 232,126 266,126 266,162 300,162 300,126 334,126 334,162 362,162"
                fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linejoin="round"/>
      <!-- Minimal house/wrench badge above square wave -->
      <polygon points="266,76 296,98 286,98 286,114 246,114 246,98 236,98" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- RIGHT: Wife sending flowing heart sine-wave signals -->
      {figure(652, 152, pal["accent"], 0.88)}
      <path d="M 438 144 Q 466 106 494 144 T 550 144 T 594 144"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Floating heart badge above sine wave -->
      <path d="M 520 112 C 498 92 496 74 510 70 C 516 68 519 72 520 76 C 521 72 524 68 530 70 C 544 74 542 92 520 112 Z"
            fill="{pal["accent"]}"/>
      <!-- Tuning dial at bottom center hinting reconnection -->
      {halo(400, 316, 46, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="316" r="28" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="400" y1="316" x2="418" y2="298" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
    ''')


def _s185_02(pal: dict) -> str:
    """Words of affirmation: fridge sticky note with magnet radiating warm heart sparks."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Minimalist refrigerator front -->
      <rect x="242" y="54" width="236" height="322" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="242" y1="166" x2="478" y2="166" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      <!-- Handles -->
      <rect x="266" y="96" width="10" height="44" rx="5" fill="{pal["muted"]}"/>
      <rect x="266" y="198" width="10" height="72" rx="5" fill="{pal["muted"]}"/>
      <!-- Radiant sticky note pinned by magnet -->
      {halo(378, 246, 86, pal["accent"], 0.48, 0.18)}
      <g transform="translate(332, 200) rotate(-6)">
        <rect x="0" y="0" width="94" height="94" rx="6" fill="{pal["cream"]}"/>
        <circle cx="47" cy="14" r="9" fill="{pal["accent"]}"/>
        <path d="M 47 72 C 26 54 24 38 38 34 C 43 32 46 36 47 40 C 48 36 51 32 56 34 C 70 38 68 54 47 72 Z"
              fill="{pal["accent"]}"/>
      </g>
      <!-- Keepsake wallet tucked softly beside fridge on right -->
      <g transform="translate(550, 274)">
        <rect x="0" y="24" width="132" height="84" rx="12" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Corner of glowing note peeking out -->
        <rect x="24" y="-6" width="66" height="44" rx="4" fill="{pal["cream"]}" transform="rotate(-12 57 16)"/>
        <rect x="92" y="54" width="46" height="26" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="108" cy="67" r="5" fill="{pal["accent"]}"/>
      </g>
      {star4(524, 152, 12, pal["accent"])}
      {star4(194, 212, 10, pal["cream"])}
    ''')


def _s185_03(pal: dict) -> str:
    """Quality time: cold TV glow cones vs two steaming coffees facing each other."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Sofa bathed in cold TV triangle light -->
      <g opacity="0.62">
        <rect x="92" y="88" width="196" height="106" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <polygon points="104,194 276,194 316,286 64,286" fill="{pal["cream"]}" opacity="0.08"/>
        <!-- Sofa silhouette -->
        <rect x="96" y="268" width="188" height="46" rx="12" fill="{pal["muted"]}"/>
        <circle cx="144" cy="252" r="16" fill="{pal["soft"]}"/>
        <circle cx="236" cy="252" r="16" fill="{pal["soft"]}"/>
      </g>
      <!-- RIGHT: Warm shared coffee mugs under glowing halo -->
      {halo(598, 212, 134, pal["accent"], 0.45, 0.16)}
      <!-- Round tabletop -->
      <ellipse cx="598" cy="306" rx="124" ry="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Left mug -->
      <g transform="translate(534, 232)">
        <path d="M -26 -16 L 26 -16 L 20 52 Q 18 62 0 62 Q -18 62 -20 52 Z" fill="{pal["cream"]}"/>
        <path d="M -24 -4 Q -42 -4 -42 14 Q -42 32 -22 32" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Right mug -->
      <g transform="translate(662, 232)">
        <path d="M -26 -16 L 26 -16 L 20 52 Q 18 62 0 62 Q -18 62 -20 52 Z" fill="{pal["accent"]}"/>
        <path d="M 24 -4 Q 42 -4 42 14 Q 42 32 22 32" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Intertwining steam forming a gentle heart -->
      <path d="M 598 190 C 556 150 554 114 580 108 C 590 106 596 112 598 118 C 600 112 606 106 616 108 C 642 114 640 150 598 190 Z"
            fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      {star4(598, 148, 10, pal["accent"])}
    ''')


def _s185_04(pal: dict) -> str:
    """Acts of service: sparkling set dinner table & finished dishwasher with check."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Cozy kitchen counter & gleaming dishwasher on left -->
      <rect x="82" y="218" width="166" height="154" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="82" y="218" width="166" height="32" rx="8" fill="{pal["soft"]}" opacity="0.5"/>
      <line x1="116" y1="234" x2="214" y2="234" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      {checkmark(165, 308, 28, pal["accent"], pal["cream"])}
      <!-- Sparkling prepared dinner table right -->
      {halo(512, 206, 134, pal["accent"], 0.36, 0.14)}
      <rect x="312" y="256" width="400" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="352" y="274" width="16" height="98" fill="{pal["shadow"]}"/>
      <rect x="656" y="274" width="16" height="98" fill="{pal["shadow"]}"/>
      <!-- Two neat plates -->
      <ellipse cx="404" cy="248" rx="44" ry="10" fill="{pal["accent_soft"]}"/>
      <ellipse cx="620" cy="248" rx="44" ry="10" fill="{pal["accent_soft"]}"/>
      <!-- Glowing warm centerpiece candle -->
      <rect x="504" y="206" width="16" height="50" rx="3" fill="{pal["cream"]}"/>
      <path d="M 512 164 C 494 188 498 206 512 206 C 526 206 530 188 512 164 Z" fill="{pal["accent"]}"/>
      <!-- Clean sparkling stars -->
      {star4(388, 178, 12, pal["cream"])}
      {star4(642, 168, 14, pal["accent"])}
      {star4(182, 172, 11, pal["accent"])}
    ''')


def _s185_05(pal: dict) -> str:
    """Gifts as thought: simple paper market bag overflowing with warm ripe peaches."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 212, 152, pal["accent"], 0.42, 0.16)}
      <!-- Paper market bag handles -->
      <path d="M 352 178 C 352 114 448 114 448 178" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Peaches peeking warmly out of top of bag -->
      <circle cx="348" cy="176" r="36" fill="{pal["accent"]}"/>
      <ellipse cx="364" cy="144" rx="16" ry="7" transform="rotate(-24 364 144)" fill="{pal["cream"]}"/>
      <circle cx="446" cy="174" r="36" fill="{pal["accent_soft"]}"/>
      <ellipse cx="430" cy="142" rx="16" ry="7" transform="rotate(24 430 142)" fill="{pal["cream"]}"/>
      <circle cx="398" cy="156" r="38" fill="{pal["accent"]}"/>
      <ellipse cx="418" cy="120" rx="18" ry="8" transform="rotate(-18 418 120)" fill="{pal["cream"]}"/>
      <!-- Paper market bag body -->
      <polygon points="296,178 504,178 524,376 276,376" fill="{pal["cream"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <!-- Subtle folded flap triangle + small heart emblem -->
      <polygon points="296,178 504,178 492,202 308,202" fill="{pal["shadow"]}" opacity="0.22"/>
      <path d="M 400 302 C 374 280 372 258 388 254 C 394 252 398 257 400 262 C 402 257 406 252 412 254 C 428 258 426 280 400 302 Z"
            fill="{pal["accent"]}"/>
      {star4(260, 146, 12, pal["accent"])}
      {star4(546, 158, 14, pal["cream"])}
    ''')


def _s185_06(pal: dict) -> str:
    """Physical touch that reassures: supportive hand resting on shoulder melting tension."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Shared warm comforting halo enclosing both figures -->
      {halo(400, 212, 156, pal["accent"], 0.44, 0.16)}
      <!-- Park/room bench -->
      <rect x="200" y="294" width="400" height="16" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="236" y="310" width="16" height="60" fill="{pal["shadow"]}"/>
      <rect x="548" y="310" width="16" height="60" fill="{pal["shadow"]}"/>
      <!-- Left comforted friend -->
      <circle cx="348" cy="166" r="24" fill="{pal["cream"]}"/>
      <path d="M 314 294 L 314 234 A 34 34 0 0 1 382 234 L 382 294 Z" fill="{pal["cream"]}"/>
      <!-- Right comforting friend seated very close -->
      <circle cx="446" cy="162" r="24" fill="{pal["accent"]}"/>
      <path d="M 412 294 L 412 230 A 34 34 0 0 1 480 230 L 480 294 Z" fill="{pal["accent"]}"/>
      <!-- Gentle reassuring arm crossing onto shoulder -->
      <path d="M 438 228 Q 400 202 356 218" fill="none" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
      <circle cx="352" cy="218" r="11" fill="{pal["cream"]}"/>
      <!-- Soft glow radiating from comforting contact point -->
      <circle cx="352" cy="218" r="26" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.7"/>
      {star4(398, 120, 12, pal["cream"])}
    ''')


def _s185_07(pal: dict) -> str:
    """Fill the love tank: glowing heart-vessel filling from two pouring spouts."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      {halo(400, 232, 138, pal["accent"], 0.42, 0.16)}
      <!-- Two small streams pouring into the tank from left & right -->
      <path d="M 164 112 Q 290 112 346 186" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round" opacity="0.82"/>
      <path d="M 636 112 Q 510 112 454 186" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Droplets falling -->
      <circle cx="364" cy="198" r="6" fill="{pal["cream"]}"/>
      <circle cx="436" cy="196" r="6" fill="{pal["accent"]}"/>
      <!-- Central glass jar love tank -->
      {jar(320, 168, 160, 188, pal["cream"], pal["shadow"], glow=True)}
      <!-- Rising warm liquid filling ~75% -->
      <rect x="328" y="232" width="144" height="118" rx="14" fill="{pal["accent"]}" opacity="0.88"/>
      <ellipse cx="400" cy="232" rx="72" ry="10" fill="{pal["cream"]}" opacity="0.45"/>
      <!-- Glowing heart emblem inside liquid -->
      <path d="M 400 318 C 368 292 366 266 384 260 C 392 258 398 264 400 269 C 402 264 408 258 416 260 C 434 266 432 292 400 318 Z"
            fill="{pal["cream"]}"/>
      <!-- Side pouring faucet handles -->
      <rect x="114" y="96" width="54" height="28" rx="8" fill="{pal["cream"]}"/>
      <rect x="632" y="96" width="54" height="28" rx="8" fill="{pal["accent"]}"/>
      {star4(400, 114, 14, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 186 — Sue Johnson (Hold Me Tight)
# ---------------------------------------------------------------------------

def _s186_01(pal: dict) -> str:
    """Behind the fight is a plea for closeness: iceberg clash above, two hearts below."""
    return wrap_svg(f'''
      <!-- Waterline separating surface argument from deep longing -->
      <rect x="0" y="196" width="800" height="254" fill="{pal["shadow"]}" opacity="0.68"/>
      <path d="M 0 196 Q 100 186 200 196 T 400 196 T 600 196 T 800 196" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <!-- ABOVE WATER: Sharp clashing lightning bubbles -->
      <polygon points="274,104 336,104 316,136 350,136 290,182 308,144 274,144" fill="{pal["muted"]}" opacity="0.72"/>
      <polygon points="526,104 464,104 484,136 450,136 510,182 492,144 526,144" fill="{pal["accent"]}" opacity="0.82"/>
      <!-- Small silent phone icon between them -->
      <rect x="382" y="92" width="36" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- BELOW WATER: Deep glowing truth — two hearts reaching together -->
      {halo(400, 312, 128, pal["accent"], 0.45, 0.18)}
      <path d="M 332 344 C 296 312 294 282 316 276 C 325 274 330 280 332 286 C 334 280 339 274 348 276 C 370 282 368 312 332 344 Z"
            fill="{pal["cream"]}"/>
      <path d="M 468 344 C 432 312 430 282 452 276 C 461 274 466 280 468 286 C 470 280 475 274 484 276 C 506 282 504 312 468 344 Z"
            fill="{pal["accent"]}"/>
      <path d="M 368 308 Q 400 286 432 308" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="5 5"/>
    ''')


def _s186_02(pal: dict) -> str:
    """Protest-withdraw cycle: looping arrows trapping pursuer & retreating shell."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Endless cycle loop oval -->
      <ellipse cx="400" cy="216" rx="236" ry="126" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="10 8" opacity="0.72"/>
      <!-- Directional arrows on top and bottom of cycle -->
      <polygon points="418,90 388,76 388,104" fill="{pal["accent"]}"/>
      <polygon points="382,342 412,328 412,356" fill="{pal["cream"]}"/>
      <!-- LEFT: Pursuer sending urgent protest wave rings -->
      {figure(194, 152, pal["accent"], 0.88)}
      <path d="M 244 172 Q 268 152 268 192" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 262 162 Q 294 140 294 202" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" opacity="0.65"/>
      <!-- RIGHT: Withdrawer retreating inside closed dark box shell -->
      <rect x="526" y="138" width="136" height="162" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      {figure(594, 184, pal["muted"], 0.68)}
    ''')


def _s186_03(pal: dict) -> str:
    """Raw emotional spot: outer figure sheltering a glowing vulnerable inner child core."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Faint echoing sigh wave behind -->
      <path d="M 104 186 Q 178 122 252 186" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.5"/>
      <path d="M 548 186 Q 622 122 696 186" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.5"/>
      <!-- Large translucent protective silhouette -->
      <g opacity="0.88">
        <circle cx="400" cy="108" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <path d="M 304 372 L 304 234 A 96 96 0 0 1 496 234 L 496 372 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      </g>
      <!-- Glowing vulnerable inner child emblem inside chest -->
      {halo(400, 266, 78, pal["accent"], 0.5, 0.22)}
      <circle cx="400" cy="240" r="18" fill="{pal["accent"]}"/>
      <path d="M 372 316 L 372 288 A 28 28 0 0 1 428 288 L 428 316 Z" fill="{pal["accent"]}"/>
      {star4(400, 204, 10, pal["cream"])}
    ''')


def _s186_04(pal: dict) -> str:
    """Ask for comfort not blame: spiky accusing arrow vs open hand holding warm heart."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Accusing arrow bouncing sharply off defensive shield -->
      <g opacity="0.68">
        <line x1="92" y1="208" x2="226" y2="208" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
        <polygon points="244,208 214,186 214,230" fill="{pal["muted"]}"/>
        <!-- Defensive curved shield -->
        <path d="M 278 134 C 318 174 318 242 278 282" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Open gentle palms offering a glowing heart between two figures -->
      {halo(598, 198, 128, pal["accent"], 0.45, 0.16)}
      {figure(504, 166, pal["cream"], 0.8)}
      {figure(692, 166, pal["cream"], 0.8)}
      <!-- Shared luminous heart floating right between reaching hands -->
      <path d="M 598 228 C 562 196 560 164 582 158 C 591 156 596 162 598 168 C 600 162 605 156 614 158 C 636 164 634 196 598 228 Z"
            fill="{pal["accent"]}"/>
      <path d="M 544 252 Q 598 286 652 252" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
    ''')


def _s186_05(pal: dict) -> str:
    """Three pillars of secure bond: 3 glowing pillars supporting warm arch over couple."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Warm halo beneath protective arch -->
      {halo(400, 260, 146, pal["accent"], 0.36, 0.14)}
      <!-- Three sturdy glowing pillars (Accessibility, Responsiveness, Engagement) -->
      <rect x="208" y="168" width="44" height="208" rx="6" fill="{pal["cream"]}"/>
      <rect x="378" y="148" width="44" height="228" rx="6" fill="{pal["accent"]}"/>
      <rect x="548" y="168" width="44" height="208" rx="6" fill="{pal["cream"]}"/>
      <!-- Overhead luminous roof arch connecting all three pillars -->
      <path d="M 164 168 Q 400 42 636 168" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <line x1="176" y1="168" x2="624" y2="168" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Sheltered safe couple silhouettes tucked calmly inside -->
      {figure(312, 232, pal["cream"], 0.68)}
      {figure(488, 232, pal["cream"], 0.68)}
      {star4(400, 84, 14, pal["cream"])}
    ''')


def _s186_06(pal: dict) -> str:
    """Heal old wounds: faded hospital cross behind, knotted rope unraveling into heart."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Faint past memory hospital cross receding in upper-left shadow -->
      <g transform="translate(154, 108)" opacity="0.26">
        <circle cx="0" cy="0" r="46" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="-10" y="-26" width="20" height="52" rx="4" fill="{pal["muted"]}"/>
        <rect x="-26" y="-10" width="52" height="20" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Tight dark tangled knot on left unraveling cleanly into golden ribbon -->
      <g opacity="0.72">
        <path d="M 104 268 C 146 218 198 318 228 248 C 258 178 194 176 216 254 C 238 332 294 278 328 258"
              fill="none" stroke="{pal["muted"]}" stroke-width="9" stroke-linecap="round"/>
      </g>
      <!-- Smooth luminous ribbon flowing out into a radiant healed heart -->
      {halo(546, 236, 128, pal["accent"], 0.45, 0.16)}
      <path d="M 328 258 Q 394 218 446 244" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 546 292 C 492 248 488 198 522 188 C 536 184 544 194 546 204 C 548 194 556 184 570 188 C 604 198 600 248 546 292 Z"
            fill="{pal["accent"]}"/>
      {star4(546, 146, 14, pal["cream"])}
    ''')


def _s186_07(pal: dict) -> str:
    """Nurture bond daily: phones parked in entry tray, 10-minute reunion glow at doorway."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Glowing warm arched doorway home threshold -->
      {halo(400, 212, 152, pal["accent"], 0.42, 0.16)}
      <path d="M 256 370 L 256 188 A 144 144 0 0 1 544 188 L 544 370 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Couple meeting warmly inside doorway -->
      {figure(358, 178, pal["cream"], 0.88)}
      {figure(442, 178, pal["accent"], 0.88)}
      <!-- Parked silent phone & mail tray on small shelf to the left -->
      <rect x="86" y="254" width="112" height="12" rx="4" fill="{pal["muted"]}"/>
      <rect x="106" y="242" width="38" height="12" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="152" y="232" width="34" height="22" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Small 10-minute ritual clock badge on right -->
      <g transform="translate(646, 224)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <path d="M 0 0 L 0 -36 A 36 36 0 0 1 31 -18 Z" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="5" fill="{pal["cream"]}"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# BOOK 187 — Jack Schafer & Marvin Karlins (The Like Switch)
# ---------------------------------------------------------------------------

def _s187_01(pal: dict) -> str:
    """Friendship formula: calm morning café presence dissolving guarded wall."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Rising morning sun arc across top -->
      <path d="M 152 142 A 248 112 0 0 1 648 142" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.5"/>
      <circle cx="400" cy="72" r="22" fill="{pal["accent"]}"/>
      <!-- Left café table: Schafer calmly reading newspaper -->
      {figure(184, 158, pal["cream"], 0.86)}
      <rect x="134" y="276" width="102" height="12" rx="4" fill="{pal["cream"]}"/>
      <rect x="179" y="288" width="12" height="82" fill="{pal["shadow"]}"/>
      <rect x="218" y="218" width="54" height="44" rx="4" fill="{pal["cream"]}" transform="rotate(-12 245 240)"/>
      <line x1="226" y1="234" x2="262" y2="226" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="228" y1="246" x2="260" y2="238" stroke="{pal["shadow"]}" stroke-width="3"/>
      <!-- Dissolving dotted barrier in center -->
      <line x1="400" y1="158" x2="400" y2="338" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 14" opacity="0.55"/>
      <!-- Right café table: Informant relaxing & lowering guard -->
      {halo(608, 224, 96, pal["accent"], 0.35, 0.14)}
      {figure(608, 158, pal["accent"], 0.86)}
      <rect x="558" y="276" width="102" height="12" rx="4" fill="{pal["cream"]}"/>
      <rect x="603" y="288" width="12" height="82" fill="{pal["shadow"]}"/>
      <!-- Gentle daily repetition dots linking both tables -->
      <circle cx="328" cy="242" r="6" fill="{pal["accent"]}"/>
      <circle cx="364" cy="242" r="6" fill="{pal["cream"]}"/>
      <circle cx="436" cy="242" r="6" fill="{pal["cream"]}"/>
      <circle cx="472" cy="242" r="6" fill="{pal["accent"]}"/>
    ''')


def _s187_02(pal: dict) -> str:
    """3 nonverbal signals: eyebrow flash, gentle head tilt, genuine warm smile."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle circular framing behind both faces -->
      <circle cx="244" cy="212" r="118" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 8" opacity="0.35"/>
      {halo(536, 212, 134, pal["accent"], 0.45, 0.16)}
      <!-- LEFT: Closed tense flat face -->
      <g transform="translate(244, 212)" opacity="0.65">
        <circle cx="0" cy="0" r="80" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="-40" y1="-28" x2="-12" y2="-22" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="40" y1="-28" x2="12" y2="-22" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="-26" cy="-10" r="6" fill="{pal["muted"]}"/>
        <circle cx="26" cy="-10" r="6" fill="{pal["muted"]}"/>
        <line x1="-26" y1="30" x2="26" y2="30" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Warm tilted head + raised eyebrow flash + welcoming smile -->
      <g transform="translate(536, 212) rotate(10)">
        <circle cx="0" cy="0" r="86" fill="{pal["cream"]}"/>
        <!-- Eyebrow flash upward arcs -->
        <path d="M -46 -38 Q -28 -58 -10 -40" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M 10 -40 Q 28 -58 46 -38" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="-28" cy="-16" r="8" fill="{pal["shadow"]}"/>
        <circle cx="28" cy="-16" r="8" fill="{pal["shadow"]}"/>
        <!-- Genuine warm smile -->
        <path d="M -38 18 Q 0 58 38 18" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      </g>
      {star4(648, 128, 14, pal["accent"])}
      {star4(426, 134, 10, pal["cream"])}
    ''')


def _s187_03(pal: dict) -> str:
    """Make others feel smart: isolated self-talker vs warm radiant connector."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 344, True)}
      <!-- LEFT: Lone boaster surrounded by inward-pointing arrows -->
      <g opacity="0.68">
        {figure(172, 168, pal["muted"], 0.88)}
        <line x1="92" y1="158" x2="132" y2="168" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="140,170 124,158 122,174" fill="{pal["muted"]}"/>
        <line x1="252" y1="158" x2="212" y2="168" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="204,170 220,158 222,174" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Warm listener shining light onto others -->
      {halo(568, 212, 148, pal["accent"], 0.36, 0.14)}
      <!-- Central connector figure sending outward golden rays -->
      <line x1="568" y1="200" x2="454" y2="132" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 5"/>
      <line x1="568" y1="200" x2="682" y2="132" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 5"/>
      <line x1="568" y1="200" x2="568" y2="96" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 5"/>
      {figure(568, 178, pal["cream"], 0.9)}
      <!-- Sparkling ideas lit up above surrounding guests -->
      <circle cx="454" cy="132" r="24" fill="{pal["accent"]}"/>
      {star4(454, 132, 12, pal["cream"])}
      <circle cx="568" cy="96" r="24" fill="{pal["accent"]}"/>
      {star4(568, 96, 12, pal["cream"])}
      <circle cx="682" cy="132" r="24" fill="{pal["accent"]}"/>
      {star4(682, 132, 12, pal["cream"])}
    ''')


def _s187_04(pal: dict) -> str:
    """Indirect compliment: triangular relay where praise arrives amplified."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Three figures forming warm relay triangle -->
      {figure(168, 212, pal["cream"], 0.72)}
      {figure(400, 96, pal["soft"], 0.72)}
      {figure(632, 212, pal["accent"], 0.8)}
      <!-- Glowing relay arc 1: Director -> Colleague (small star) -->
      <path d="M 206 184 Q 272 112 356 108" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <polygon points="366,108 346,96 346,120" fill="{pal["cream"]}"/>
      {star4(278, 128, 12, pal["cream"])}
      <!-- Glowing relay arc 2: Colleague -> Elena (BIG radiant star!) -->
      <path d="M 444 108 Q 528 112 592 184" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="602,194 598,170 578,186" fill="{pal["accent"]}"/>
      {halo(632, 212, 86, pal["accent"], 0.5, 0.2)}
      {star4(528, 126, 20, pal["accent"])}
      <!-- Coffee cup emblem resting at bottom center -->
      <rect x="382" y="328" width="36" height="32" rx="6" fill="{pal["cream"]}"/>
      <ellipse cx="400" cy="364" rx="28" ry="6" fill="{pal["accent"]}"/>
    ''')


def _s187_05(pal: dict) -> str:
    """Empathic statements: jagged stress aura melting into smooth concentric calm."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Waiting room bench -->
      <rect x="128" y="294" width="544" height="16" rx="6" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="164" y="310" width="16" height="62" fill="{pal["shadow"]}"/>
      <rect x="620" y="310" width="16" height="62" fill="{pal["shadow"]}"/>
      <!-- LEFT: Client originally wrapped in jagged stress zigzags (fading) -->
      <polyline points="178,162 204,132 232,162 260,126 284,162" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linejoin="round" opacity="0.58"/>
      {figure(236, 178, pal["cream"], 0.8)}
      <!-- RIGHT: Calm consultant sending smooth warm empathy wave -->
      {halo(564, 198, 108, pal["accent"], 0.42, 0.14)}
      {figure(564, 178, pal["accent"], 0.8)}
      <path d="M 488 184 Q 420 132 352 184" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 476 218 Q 416 184 356 218" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.72"/>
      <!-- Soft spark of relief appearing over client -->
      {star4(324, 146, 12, pal["accent"])}
    ''')


def _s187_06(pal: dict) -> str:
    """Subtle mirroring: fast jagged waveform gracefully syncing into slow smooth wave."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Two opposing profile circles at left & right edges -->
      <circle cx="116" cy="216" r="46" fill="{pal["cream"]}"/>
      <circle cx="684" cy="216" r="46" fill="{pal["accent"]}"/>
      {halo(400, 216, 134, pal["accent"], 0.35, 0.12)}
      <!-- Fast choppy wave on left gradually slowing into smooth harmonious sine -->
      <path d="M 180 216 L 198 158 L 216 274 L 234 166 L 252 266 L 274 182 L 298 250 Q 328 170 364 216 T 448 216 T 540 216 T 624 216"
            fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Matching mirrored companion wave in accent color -->
      <path d="M 364 216 Q 406 272 448 216 T 540 216 T 624 216"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="448" cy="216" r="9" fill="{pal["accent"]}"/>
      <circle cx="540" cy="216" r="9" fill="{pal["cream"]}"/>
    ''')


def _s187_07(pal: dict) -> str:
    """Genuine curiosity beats hurry: scattered business cards vs sprouting partnership."""
    cards = [(108, 224, -18), (156, 268, 24), (218, 232, -32), (254, 304, 14), (174, 336, -10), (112, 318, 28)]
    card_svg = "".join(
        f'<rect x="{x}" y="{y}" width="38" height="22" rx="3" fill="{pal["muted"]}" transform="rotate({ang} {x + 19} {y + 11})" opacity="0.65"/>'
        for x, y, ang in cards
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 364, True)}
      <!-- LEFT: Hurried scatter of ignored business cards falling -->
      <g opacity="0.72">
        {figure(182, 134, pal["muted"], 0.78)}
        {card_svg}
      </g>
      <!-- RIGHT: Two calm seated figures conversing as partnership sprouts between them -->
      {halo(576, 184, 126, pal["accent"], 0.4, 0.14)}
      <rect x="462" y="274" width="228" height="14" rx="5" fill="{pal["cream"]}"/>
      <rect x="570" y="288" width="12" height="84" fill="{pal["shadow"]}"/>
      {figure(456, 178, pal["cream"], 0.78)}
      {figure(696, 178, pal["accent"], 0.78)}
      <!-- Sprouting glowing plant between them symbolizing lasting collaboration -->
      <line x1="576" y1="274" x2="576" y2="164" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <ellipse cx="550" cy="222" rx="22" ry="11" transform="rotate(-30 550 222)" fill="{pal["cream"]}"/>
      <ellipse cx="602" cy="212" rx="22" ry="11" transform="rotate(30 602 212)" fill="{pal["accent"]}"/>
      <ellipse cx="552" cy="184" rx="20" ry="10" transform="rotate(-26 552 184)" fill="{pal["accent"]}"/>
      <ellipse cx="600" cy="176" rx="20" ry="10" transform="rotate(26 600 176)" fill="{pal["cream"]}"/>
      <circle cx="576" cy="152" r="14" fill="{pal["accent"]}"/>
      {star4(576, 112, 12, pal["cream"])}
    ''')


SCENES_BY_BOOK = {
    181: [_s181_01, _s181_02, _s181_03, _s181_04, _s181_05, _s181_06, _s181_07],
    182: [_s182_01, _s182_02, _s182_03, _s182_04, _s182_05, _s182_06, _s182_07],
    183: [_s183_01, _s183_02, _s183_03, _s183_04, _s183_05, _s183_06, _s183_07],
    184: [_s184_01, _s184_02, _s184_03, _s184_04, _s184_05, _s184_06, _s184_07],
    185: [_s185_01, _s185_02, _s185_03, _s185_04, _s185_05, _s185_06, _s185_07],
    186: [_s186_01, _s186_02, _s186_03, _s186_04, _s186_05, _s186_06, _s186_07],
    187: [_s187_01, _s187_02, _s187_03, _s187_04, _s187_05, _s187_06, _s187_07],
}
