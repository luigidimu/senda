from .base import (
    blend,
    checkmark,
    derive_palette,
    figure,
    floor_band,
    gear,
    halo,
    jar,
    split_divider,
    star4,
    wrap_svg,
)


# ---------------------------------------------------------------------------
# Book 5 — Non siamo più capaci di ascoltare (Kate Murphy) — 9 scenes
# ---------------------------------------------------------------------------

def _s005_01(pal: dict) -> str:
    """Interview desk: passive nodding listener misses a glowing hesitation pulse."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Desk -->
      <rect x="240" y="264" width="320" height="14" rx="5" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="268" y="278" width="14" height="94" fill="{pal["shadow"]}"/>
      <rect x="518" y="278" width="14" height="94" fill="{pal["shadow"]}"/>
      <!-- Left: Candidate speaking -->
      {figure(180, 148, pal["cream"], 0.92)}
      <!-- Right: Passive interviewer -->
      {figure(620, 148, pal["muted"], 0.92, 0.72)}
      <!-- Sound wave from candidate -->
      <path d="M 248 164 Q 282 140 316 164 T 384 164" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
      <!-- Missed hesitation pulse drifting past passive listener -->
      {halo(420, 134, 48, pal["accent"], 0.55, 0.18)}
      <polyline points="384,164 404,104 420,176 436,120 452,164" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Drift-away arrow bypassing ear -->
      <path d="M 466 154 Q 528 92 612 72" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.72"/>
      <polygon points="622,68 602,64 607,81" fill="{pal["accent"]}" opacity="0.8"/>
      <!-- Closed ear arc on passive listener -->
      <path d="M 594 134 A 24 24 0 0 1 594 170" fill="none" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.75"/>
      <!-- Small notepad resting flat on desk -->
      <rect x="448" y="248" width="66" height="16" rx="3" fill="{pal["soft"]}"/>
    ''')


def _s005_02(pal: dict) -> str:
    """Shift response bouncing back to self vs support response reaching toward the other."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Deflection / shift response bouncing back -->
      <g transform="translate(88, 108)">
        <rect x="12" y="26" width="112" height="66" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="52" cy="59" r="10" fill="{pal["muted"]}" opacity="0.7"/>
        <line x1="72" y1="59" x2="104" y2="59" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Rebound arrow curving selfishly back right -->
        <path d="M 134 59 Q 190 59 196 112 Q 200 154 150 156" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="7 6"/>
        <polygon points="140,156 158,146 158,166" fill="{pal["muted"]}"/>
        <!-- Giant ego bubble taking over -->
        <rect x="122" y="128" width="128" height="84" rx="22" fill="{pal["muted"]}" opacity="0.34" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="186" cy="170" r="22" fill="{pal["shadow"]}" opacity="0.75"/>
      </g>
      <!-- RIGHT: Support response staying with the other's worry -->
      <g transform="translate(466, 98)">
        {halo(138, 134, 114, pal["accent"], 0.42, 0.14)}
        <!-- Warm cradling speech arch -->
        <rect x="26" y="42" width="224" height="148" rx="34" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <polygon points="94,190 124,190 88,228" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
        <!-- Gentle heart held inside -->
        <path d="M 138 152 C 102 126 98 92 122 86 C 132 83 136 92 138 99 C 140 92 144 83 154 86 C 178 92 174 126 138 152 Z"
              fill="{pal["accent"]}"/>
        <!-- Soft concentric listening arcs -->
        <path d="M 68 88 A 82 82 0 0 0 68 144" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.7"/>
        <path d="M 208 88 A 82 82 0 0 1 208 144" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.7"/>
        {star4(236, 48, 12, pal["cream"])}
      </g>
    ''')


def _s005_03(pal: dict) -> str:
    """Interrogation arrows hitting closed door vs open curiosity arch inviting dialogue."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Closed door blocked by sharp interrogative arrows -->
      <g transform="translate(86, 86)">
        <rect x="148" y="34" width="110" height="248" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="168" cy="162" r="6" fill="{pal["muted"]}"/>
        <!-- Three sharp spears/arrows bouncing off -->
        <line x1="16" y1="88" x2="128" y2="112" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="136,114 116,101 120,121" fill="{pal["muted"]}"/>
        <line x1="10" y1="158" x2="124" y2="158" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="134,158 115,148 115,168" fill="{pal["muted"]}"/>
        <line x1="18" y1="224" x2="128" y2="198" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="136,196 116,190 121,210" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Open glowing doorway & two calm figures with ball on floor -->
      <g transform="translate(466, 86)">
        {halo(138, 152, 118, pal["accent"], 0.35, 0.14)}
        <!-- Open doorway frame -->
        <path d="M 76 282 L 76 62 Q 76 34 104 34 L 172 34 Q 200 34 200 62 L 200 282 Z"
              fill="{pal["accent_soft"]}" fill-opacity="0.35" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Light spilling forward -->
        <polygon points="76,282 200,282 260,318 16,318" fill="{pal["accent"]}" opacity="0.16"/>
        <!-- Open curious question arc -->
        <path d="M 116 110 A 24 24 0 1 1 152 132 C 142 140 138 148 138 160" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <circle cx="138" cy="178" r="5" fill="{pal["accent"]}"/>
        <!-- Soccer/training ball resting calmly -->
        <circle cx="138" cy="256" r="22" fill="{pal["cream"]}"/>
        <polygon points="138,242 148,249 144,261 132,261 128,249" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s005_04(pal: dict) -> str:
    """Four-second quiet pause hourglass loosening a tangled knot into the real core."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Calm pause rings radiating behind hourglass -->
      {halo(260, 212, 112, pal["cream"], 0.24, 0.08)}
      <!-- Minimalist hourglass on left -->
      <g transform="translate(260, 212)">
        <rect x="-66" y="-116" width="132" height="12" rx="4" fill="{pal["cream"]}"/>
        <rect x="-66" y="104" width="132" height="12" rx="4" fill="{pal["cream"]}"/>
        <path d="M -52 -104 L 52 -104 C 52 -42 14 -24 6 0 C 14 24 52 42 52 104 L -52 104 C -52 42 -14 24 -6 0 C -14 -24 -52 -42 -52 -104 Z"
              fill="{pal["shadow"]}" fill-opacity="0.65" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Remaining sand top -->
        <polygon points="-34,-54 34,-54 6,-12 -6,-12" fill="{pal["accent"]}" opacity="0.88"/>
        <!-- Four falling golden pause beads -->
        <circle cx="0" cy="8" r="4" fill="{pal["accent"]}"/>
        <circle cx="0" cy="26" r="4" fill="{pal["accent"]}"/>
        <circle cx="0" cy="44" r="4" fill="{pal["accent"]}"/>
        <circle cx="0" cy="62" r="4" fill="{pal["accent"]}"/>
        <!-- Settled sand bottom -->
        <path d="M -38 100 Q 0 64 38 100 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Dotted pause bridge -->
      <line x1="354" y1="212" x2="454" y2="212" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8"/>
      <polygon points="462,212 444,202 444,222" fill="{pal["accent"]}"/>
      <!-- Right: Tangled knot loosening into luminous revealed diamond -->
      <g transform="translate(576, 212)">
        {halo(0, 0, 96, pal["accent"], 0.45, 0.16)}
        <path d="M -78 -34 C -40 -82 38 -82 78 -26 C 98 4 64 78 0 68 C -64 78 -98 14 -78 -34 Z"
              fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 6" opacity="0.65"/>
        <path d="M -52 24 Q 0 -64 52 24 T -52 24" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
        <!-- Clear core revealed -->
        <polygon points="0,-42 36,0 0,42 -36,0" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="10" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s005_05(pal: dict) -> str:
    """Dinner spotlight performer left alone vs warm quiet listener surrounded by glowing threads."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Loud performer under harsh spotlight cone, dots drifting away -->
      <polygon points="150,36 226,36 290,376 86,376" fill="{pal["muted"]}" opacity="0.14"/>
      {figure(188, 178, pal["muted"], 0.9, 0.72)}
      <!-- Megaphone cone radiating noise -->
      <polygon points="222,168 272,144 272,192" fill="{pal["muted"]}" opacity="0.7"/>
      <line x1="286" y1="150" x2="318" y2="136" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="290" y1="168" x2="328" y2="168" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="286" y1="186" x2="318" y2="200" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- RIGHT: Quiet warm listener orb at center of connected guests -->
      {halo(600, 212, 118, pal["accent"], 0.42, 0.16)}
      <line x1="600" y1="212" x2="508" y2="118" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.75"/>
      <line x1="600" y1="212" x2="692" y2="118" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.75"/>
      <line x1="600" y1="212" x2="496" y2="262" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.75"/>
      <line x1="600" y1="212" x2="704" y2="262" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.75"/>
      <line x1="600" y1="212" x2="600" y2="326" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.75"/>
      <!-- Orbiting guest dots -->
      <circle cx="508" cy="118" r="20" fill="{pal["cream"]}"/>
      <circle cx="692" cy="118" r="20" fill="{pal["cream"]}"/>
      <circle cx="496" cy="262" r="20" fill="{pal["cream"]}"/>
      <circle cx="704" cy="262" r="20" fill="{pal["cream"]}"/>
      <circle cx="600" cy="326" r="18" fill="{pal["cream"]}"/>
      <!-- Center glowing listener -->
      <circle cx="600" cy="212" r="36" fill="{pal["accent"]}"/>
      <circle cx="600" cy="212" r="14" fill="{pal["cream"]}"/>
    ''')


def _s005_06(pal: dict) -> str:
    """Understanding the angry uncle: lens reveals a delivery van stuck in traffic behind storm cloud."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Storm cloud dissolving on the left -->
      <g transform="translate(216, 128)" opacity="0.65">
        <path d="M -72 22 A 30 30 0 0 1 -36 -26 A 40 40 0 0 1 36 -24 A 30 30 0 0 1 72 22 Z" fill="{pal["muted"]}"/>
        <polyline points="-18,22 -30,52 -6,52 -18,86" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity="0.5"/>
      </g>
      <!-- Calm wavy bridge transforming lightning into dialogue -->
      <path d="M 308 148 Q 350 112 392 148" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="402,154 382,154 394,136" fill="{pal["accent"]}"/>
      <!-- Glowing magnifying lens revealing the stuck delivery van -->
      <g transform="translate(528, 224)">
        {halo(0, 0, 122, pal["accent"], 0.45, 0.14)}
        <circle cx="0" cy="0" r="96" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="8"/>
        <line x1="68" y1="68" x2="128" y2="128" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <!-- Road bar inside lens -->
        <line x1="-74" y1="32" x2="74" y2="32" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Small delivery van -->
        <rect x="-56" y="-14" width="64" height="38" rx="4" fill="{pal["cream"]}"/>
        <polygon points="8,-14 34,-14 44,6 44,24 8,24" fill="{pal["cream"]}" opacity="0.88"/>
        <circle cx="-36" cy="26" r="9" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="24" cy="26" r="9" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <!-- Three traffic bollards blocking van -->
        <rect x="52" y="2" width="12" height="30" rx="3" fill="{pal["accent"]}"/>
        <rect x="66" y="10" width="8" height="22" rx="2" fill="{pal["accent"]}" opacity="0.7"/>
      </g>
    ''')


def _s005_07(pal: dict) -> str:
    """Familiar couple finishing sentences automatically while missing an unseen crossroads."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Interlocking automatic assumption domes over couple -->
      <path d="M 156 170 A 104 104 0 0 1 356 170" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6" opacity="0.65"/>
      <path d="M 444 170 A 104 104 0 0 1 644 170" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6" opacity="0.65"/>
      <!-- Left figure (she) with hidden golden crossroads behind her -->
      <g transform="translate(220, 128)">
        {halo(-116, -24, 58, pal["accent"], 0.45, 0.16)}
        <!-- Signpost / crossroads she's actually thinking about -->
        <line x1="-116" y1="36" x2="-116" y2="-64" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="-116,-54 -76,-42 -116,-30" fill="{pal["accent"]}"/>
        <polygon points="-116,-22 -156,-10 -116,2" fill="{pal["cream"]}"/>
      </g>
      {figure(276, 174, pal["cream"], 0.92)}
      {figure(524, 174, pal["muted"], 0.92, 0.78)}
      <!-- Overlapping identical bubble stamp cancelling her sentence -->
      <rect x="336" y="138" width="128" height="62" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="362" y1="169" x2="438" y2="169" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Subtle barrier line between them -->
      <line x1="400" y1="224" x2="400" y2="352" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.5"/>
    ''')


def _s005_08(pal: dict) -> str:
    """Face-down phone on table stealing attention vs phone tucked away in bag."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Table with face-down phone pulling gaze away -->
      <g transform="translate(52, 92)">
        <rect x="20" y="198" width="276" height="14" rx="4" fill="{pal["cream"]}" opacity="0.72"/>
        <!-- Wine glasses -->
        <path d="M 62 128 L 94 128 L 86 164 Q 78 172 70 164 Z" fill="{pal["muted"]}" opacity="0.65"/>
        <line x1="78" y1="168" x2="78" y2="198" stroke="{pal["muted"]}" stroke-width="4"/>
        <path d="M 222 128 L 254 128 L 246 164 Q 238 172 230 164 Z" fill="{pal["muted"]}" opacity="0.65"/>
        <line x1="238" y1="168" x2="238" y2="198" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Face-down phone in center glowing softly -->
        <rect x="122" y="182" width="72" height="16" rx="4" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="158" cy="182" r="46" fill="{pal["accent"]}" opacity="0.1"/>
        <!-- Dashed gaze threads stolen down toward phone -->
        <line x1="78" y1="74" x2="152" y2="176" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
        <line x1="238" y1="74" x2="164" y2="176" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
        <circle cx="78" cy="60" r="18" fill="{pal["muted"]}" opacity="0.7"/>
        <circle cx="238" cy="60" r="18" fill="{pal["muted"]}" opacity="0.7"/>
      </g>
      <!-- RIGHT: Clean table with glowing direct connection + phone tucked in bag below -->
      <g transform="translate(446, 92)">
        <rect x="20" y="198" width="276" height="14" rx="4" fill="{pal["cream"]}"/>
        <path d="M 62 128 L 94 128 L 86 164 Q 78 172 70 164 Z" fill="{pal["cream"]}"/>
        <line x1="78" y1="168" x2="78" y2="198" stroke="{pal["cream"]}" stroke-width="4"/>
        <path d="M 222 128 L 254 128 L 246 164 Q 238 172 230 164 Z" fill="{pal["cream"]}"/>
        <line x1="238" y1="168" x2="238" y2="198" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Luminous direct bridge between the two people -->
        {halo(158, 60, 74, pal["accent"], 0.42, 0.14)}
        <line x1="100" y1="60" x2="216" y2="60" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="78" cy="60" r="20" fill="{pal["cream"]}"/>
        <circle cx="238" cy="60" r="20" fill="{pal["accent"]}"/>
        <!-- Closed bag under table holding phone safely -->
        <rect x="122" y="232" width="72" height="46" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 140 232 A 18 18 0 0 1 176 232" fill="none" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="158" cy="255" r="5" fill="{pal["cream"]}" opacity="0.6"/>
      </g>
    ''')


def _s005_09(pal: dict) -> str:
    """Depleted listening battery gauge beside a calm horizon showing tomorrow's sunrise."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: Honest depleted listening gauge -->
      <g transform="translate(158, 126)">
        <rect x="0" y="0" width="136" height="206" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="42" y="-18" width="52" height="18" rx="5" fill="{pal["cream"]}"/>
        <!-- Empty upper bars -->
        <rect x="20" y="26" width="96" height="32" rx="6" fill="{pal["muted"]}" opacity="0.22"/>
        <rect x="20" y="70" width="96" height="32" rx="6" fill="{pal["muted"]}" opacity="0.22"/>
        <rect x="20" y="114" width="96" height="32" rx="6" fill="{pal["muted"]}" opacity="0.22"/>
        <!-- Last thin warm reserve bar -->
        <rect x="20" y="158" width="96" height="26" rx="6" fill="{pal["accent"]}"/>
      </g>
      <!-- Gentle pause arrow toward tomorrow -->
      <line x1="334" y1="226" x2="424" y2="226" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.65"/>
      <polygon points="432,226 414,216 414,236" fill="{pal["cream"]}" opacity="0.8"/>
      <!-- RIGHT: Rising fresh sun over calm horizon -->
      <g transform="translate(572, 242)">
        {halo(0, -14, 118, pal["accent"], 0.42, 0.16)}
        <!-- Half sun rising -->
        <path d="M -78 24 A 78 78 0 0 1 78 24 Z" fill="{pal["accent"]}"/>
        <!-- Rays -->
        <line x1="0" y1="-98" x2="0" y2="-76" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-70" y1="-68" x2="-54" y2="-52" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="70" y1="-68" x2="54" y2="-52" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-98" y1="-8" x2="-78" y2="-8" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>
        <line x1="98" y1="-8" x2="78" y2="-8" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>
        <!-- Horizon bar -->
        <line x1="-112" y1="24" x2="112" y2="24" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        {checkmark(0, 62, 18, pal["cream"], pal["shadow"])}
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 16 — Set Boundaries, Find Peace (Nedra Glover Tawwab) — 9 scenes
# ---------------------------------------------------------------------------

def _s016_01(pal: dict) -> str:
    """Weekend sofa disturbed by work envelopes until a spoken boundary pillar rises."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- LEFT: Work envelopes drifting in across an unstated line -->
      <g transform="translate(86, 118)">
        <rect x="0" y="18" width="66" height="44" rx="4" fill="{pal["muted"]}" opacity="0.7"/>
        <polyline points="0,18 33,44 66,18" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
        <rect x="44" y="96" width="66" height="44" rx="4" fill="{pal["muted"]}" opacity="0.82"/>
        <polyline points="44,96 77,122 110,96" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
        <line x1="126" y1="118" x2="226" y2="118" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
        <polygon points="236,118 218,108 218,128" fill="{pal["accent"]}"/>
      </g>
      <!-- Center: Firm golden spoken boundary pillar rising -->
      {halo(370, 210, 88, pal["accent"], 0.45, 0.14)}
      <rect x="356" y="74" width="28" height="296" rx="10" fill="{pal["accent"]}"/>
      <circle cx="370" cy="74" r="14" fill="{pal["cream"]}"/>
      <!-- Right: Calm weekend window & resting sofa -->
      <g transform="translate(466, 126)">
        <rect x="0" y="0" width="224" height="122" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="176" cy="40" r="22" fill="{pal["cream"]}" opacity="0.9"/>
        <!-- Minimalist sofa -->
        <rect x="24" y="184" width="176" height="46" rx="10" fill="{pal["cream"]}"/>
        <rect x="12" y="170" width="24" height="60" rx="8" fill="{pal["accent_soft"]}"/>
        <rect x="188" y="170" width="24" height="60" rx="8" fill="{pal["accent_soft"]}"/>
        <rect x="42" y="156" width="140" height="32" rx="8" fill="{pal["cream"]}" opacity="0.72"/>
      </g>
    ''')


def _s016_02(pal: dict) -> str:
    """Three-column triptych: weak sagging fence, healthy balanced gate, rigid brick wall."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- LEFT: Weak sagging porous boundary -->
      <g transform="translate(70, 124)">
        <rect x="0" y="138" width="16" height="106" rx="4" fill="{pal["muted"]}" opacity="0.55" transform="rotate(-14 8 244)"/>
        <rect x="148" y="138" width="16" height="106" rx="4" fill="{pal["muted"]}" opacity="0.55" transform="rotate(14 156 244)"/>
        <path d="M 10 156 Q 82 222 154 156" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 8"/>
        <!-- Arrow slipping effortlessly over sagging gap -->
        <path d="M 82 32 L 82 146" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
        <polygon points="82,158 68,136 96,136" fill="{pal["muted"]}"/>
      </g>
      <!-- CENTER: Healthy luminous balanced gate -->
      <g transform="translate(306, 86)">
        {halo(94, 150, 112, pal["accent"], 0.45, 0.16)}
        <rect x="0" y="72" width="22" height="210" rx="6" fill="{pal["cream"]}"/>
        <rect x="166" y="72" width="22" height="210" rx="6" fill="{pal["cream"]}"/>
        <rect x="28" y="114" width="132" height="168" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Vertical clean gate slats -->
        <line x1="62" y1="114" x2="62" y2="282" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="94" y1="114" x2="94" y2="282" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="126" y1="114" x2="126" y2="282" stroke="{pal["accent"]}" stroke-width="3"/>
        <!-- Warm glowing latch -->
        <circle cx="94" cy="198" r="16" fill="{pal["accent"]}"/>
        {checkmark(94, 198, 16, pal["accent"], pal["cream"])}
      </g>
      <!-- RIGHT: Rigid sealed fortress wall -->
      <g transform="translate(556, 86)">
        <rect x="0" y="34" width="174" height="248" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Dense brick courses -->
        {"".join(f'<line x1="0" y1="{y}" x2="174" y2="{y}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>' for y in range(74, 282, 40))}
        <!-- Locked crossbar X -->
        <line x1="58" y1="132" x2="116" y2="190" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="116" y1="132" x2="58" y2="190" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
    ''')


def _s016_03(pal: dict) -> str:
    """Muted phone at dusk with shrinking guilt cloud inside an expanding calm growth halo."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Calm concentric growth halos -->
      <circle cx="400" cy="212" r="168" fill="none" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.35"/>
      {halo(400, 212, 128, pal["accent"], 0.45, 0.14)}
      <!-- Crescent moon upper right -->
      <path d="M 622 76 A 34 34 0 1 0 658 122 A 28 28 0 1 1 622 76 Z" fill="{pal["cream"]}" opacity="0.88"/>
      {star4(584, 96, 8, pal["cream"])}
      {star4(668, 146, 6, pal["accent"])}
      <!-- Silent phone resting on nightstand -->
      <rect x="336" y="138" width="128" height="206" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="352" y="162" width="96" height="148" rx="10" fill="{pal["bg_mid"]}"/>
      <!-- Slashed bell (notifications off) -->
      <path d="M 380 250 L 420 250 L 414 238 L 414 222 A 14 14 0 0 0 386 222 L 386 238 Z" fill="{pal["muted"]}"/>
      <circle cx="400" cy="256" r="5" fill="{pal["muted"]}"/>
      <line x1="376" y1="262" x2="424" y2="210" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Small fading cloud ring above phone -->
      <path d="M 366 102 A 16 16 0 0 1 388 80 A 20 20 0 0 1 422 86 A 14 14 0 0 1 434 102 Z" fill="{pal["muted"]}" opacity="0.48"/>
      <!-- Small sprout growing beside phone -->
      <line x1="518" y1="368" x2="518" y2="296" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="498" cy="316" rx="18" ry="9" transform="rotate(-30 498 316)" fill="{pal["accent"]}"/>
      <ellipse cx="538" cy="306" rx="18" ry="9" transform="rotate(30 538 306)" fill="{pal["accent"]}"/>
    ''')


def _s016_04(pal: dict) -> str:
    """Tangled excuse ribbons pierced by an arrow vs a clean solid sealed shield-circle."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Sprawling excuse ribbons with arrow sneaking right through -->
      <g transform="translate(68, 96)">
        <rect x="0" y="18" width="112" height="50" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="138" y="42" width="118" height="46" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="34" y="116" width="136" height="52" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="148" y="184" width="108" height="44" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Piercing arrow threading straight through the gaps -->
        <path d="M -8 214 Q 108 112 248 16" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="258,10 236,12 247,29" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: One crisp solid clean boundary seal stopping arrow gently -->
      <g transform="translate(600, 206)">
        {halo(0, 0, 126, pal["accent"], 0.45, 0.16)}
        <circle cx="0" cy="0" r="84" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="62" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
        <line x1="-26" y1="0" x2="26" y2="0" stroke="{pal["shadow"]}" stroke-width="10" stroke-linecap="round"/>
        <!-- Arrow halted cleanly outside -->
        <line x1="-150" y1="0" x2="-96" y2="0" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="-88,0 -106,-10 -106,10" fill="{pal["muted"]}"/>
      </g>
    ''')


def _s016_05(pal: dict) -> str:
    """Consistent repeating golden pillars keeping phones off the dinner table."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Dinner table line running cleanly across -->
      <rect x="92" y="270" width="616" height="18" rx="6" fill="{pal["cream"]}"/>
      <!-- Row of 5 steady pillars representing consistent days -->
      {"".join(
          f'<g transform="translate({148 + i * 126}, 270)">'
          f'<rect x="-24" y="-128" width="48" height="128" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"] if i != 2 else pal["muted"]}" stroke-width="3.5"/>'
          f'<circle cx="0" cy="-148" r="14" fill="{pal["accent"] if i != 2 else pal["muted"]}"/>'
          f'<line x1="-12" y1="-92" x2="12" y2="-92" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>'
          f'<line x1="-12" y1="-64" x2="12" y2="-64" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>'
          f'</g>'
          for i in range(5)
      )}
      <!-- Warm overhead dining pendant lamp -->
      <line x1="400" y1="34" x2="400" y2="82" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 340 104 A 60 32 0 0 1 460 104 Z" fill="{pal["accent"]}"/>
      <!-- Steady golden beam joining pillar tops -->
      <line x1="148" y1="122" x2="652" y2="122" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 8" opacity="0.72"/>
      <!-- Tiny phone safely parked away far right below floor line -->
      <rect x="676" y="310" width="38" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
    ''')


def _s016_06(pal: dict) -> str:
    """Three protective domain medallions around calm center figure: financial, physical, emotional."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Center calm protected figure -->
      {halo(400, 224, 118, pal["accent"], 0.35, 0.12)}
      {figure(400, 168, pal["cream"], 0.94)}
      <!-- Dashed orbit connecting three shields -->
      <circle cx="400" cy="212" r="176" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 9" opacity="0.22"/>
      <!-- LEFT: Financial boundary (coin inside shield) -->
      <g transform="translate(174, 212)">
        <circle cx="0" cy="0" r="62" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="30" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- TOP: Physical boundary (outer aura ring) -->
      <g transform="translate(400, 82)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <circle cx="0" cy="0" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <circle cx="0" cy="0" r="9" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Emotional boundary (heart beneath calm umbrella arc) -->
      <g transform="translate(626, 212)">
        <circle cx="0" cy="0" r="62" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <path d="M -32 -4 A 32 28 0 0 1 32 -4 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="-4" x2="0" y2="26" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="0" cy="18" r="10" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s016_07(pal: dict) -> str:
    """Overloaded tilted balance scale with rising glowing ember beneath revealing missing boundary."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Central fulcrum -->
      <polygon points="400,224 366,376 434,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Tilted beam -->
      <g transform="rotate(-14 400 224)">
        <rect x="148" y="216" width="504" height="16" rx="6" fill="{pal["cream"]}"/>
        <!-- Heavy overflowing grocery load on left -->
        <rect x="166" y="122" width="112" height="94" rx="8" fill="{pal["accent"]}"/>
        <rect x="182" y="92" width="38" height="30" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="226" y="102" width="34" height="20" rx="4" fill="{pal["cream"]}" opacity="0.65"/>
        <!-- Tiny empty side on right -->
        <circle cx="596" cy="200" r="16" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- Rising resentment ember gauge beneath overloaded left pan -->
      {halo(204, 308, 62, pal["accent"], 0.45, 0.22)}
      <path d="M 204 268 C 228 294 232 326 204 344 C 176 326 180 294 204 268 Z" fill="{pal["accent"]}"/>
      <path d="M 204 294 C 216 308 218 324 204 334 C 190 324 192 308 204 294 Z" fill="{pal["cream"]}"/>
    ''')


def _s016_08(pal: dict) -> str:
    """Ringing pressure waves rebounding off a firm calm vertical boundary wall."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Firm luminous boundary wall -->
      <rect x="404" y="64" width="26" height="306" rx="10" fill="{pal["cream"]}"/>
      <rect x="392" y="64" width="50" height="306" rx="16" fill="{pal["accent"]}" opacity="0.16"/>
      <!-- LEFT: Expanding pushback pressure rings bouncing softly off wall -->
      <g transform="translate(178, 212)">
        <circle cx="0" cy="0" r="32" fill="{pal["muted"]}" opacity="0.6"/>
        <path d="M 48 -46 A 64 64 0 0 1 48 46" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 88 -74 A 104 104 0 0 1 88 74" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" opacity="0.82"/>
        <path d="M 128 -98 A 140 140 0 0 1 128 98" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" opacity="0.5"/>
        <!-- Rebound chevron -->
        <polyline points="178,-26 154,0 178,26" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- RIGHT: Serene protected side with thriving potted plant -->
      <g transform="translate(596, 370)">
        {halo(0, -138, 86, pal["accent"], 0.35, 0.14)}
        <polygon points="-36,-62 36,-62 28,0 -28,0" fill="{pal["accent"]}"/>
        <rect x="-42" y="-74" width="84" height="14" rx="4" fill="{pal["cream"]}"/>
        <line x1="0" y1="-74" x2="0" y2="-190" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <ellipse cx="-28" cy="-120" rx="24" ry="12" transform="rotate(-32 -28 -120)" fill="{pal["cream"]}"/>
        <ellipse cx="28" cy="-120" rx="24" ry="12" transform="rotate(32 28 -120)" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-198" r="14" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s016_09(pal: dict) -> str:
    """Late-night phone glare switched off inside a calm golden self-boundary dome."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Night arch window -->
      <path d="M 124 370 L 124 188 A 136 136 0 0 1 396 188 L 396 370 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <path d="M 218 148 A 34 34 0 1 0 256 196 A 28 28 0 1 1 218 148 Z" fill="{pal["cream"]}" opacity="0.88"/>
      {star4(300, 146, 9, pal["accent"])}
      {star4(174, 212, 7, pal["cream"])}
      <!-- Right: Self-care glowing dome enclosing calm figure -->
      <g transform="translate(556, 224)">
        {halo(0, 16, 134, pal["accent"], 0.45, 0.16)}
        <path d="M -116 146 A 116 116 0 0 1 116 146 Z" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4.5"/>
        {figure(0, -18, pal["cream"], 0.88)}
        <!-- Small golden padlock key crest at apex -->
        <circle cx="0" cy="-116" r="22" fill="{pal["accent"]}"/>
        <rect x="-10" y="-114" width="20" height="16" rx="3" fill="{pal["cream"]}"/>
        <path d="M -6 -114 A 6 6 0 0 1 6 -114" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 25 — Thank You for Arguing (Jay Heinrichs) — 10 scenes
# ---------------------------------------------------------------------------

def _s025_01(pal: dict) -> str:
    """Classical persuasion triad: character pillar, emotion heart, logic bars lifting beam."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Supporting golden horizontal beam -->
      <rect x="136" y="128" width="528" height="16" rx="6" fill="{pal["accent"]}"/>
      <polygon points="400,66 120,128 680,128" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <!-- Left pillar: Ethos (laurel/shield badge) -->
      <g transform="translate(216, 144)">
        <rect x="-46" y="0" width="92" height="230" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="0" cy="108" r="28" fill="{pal["cream"]}"/>
        {star4(0, 108, 16, pal["accent"])}
      </g>
      <!-- Center pillar: Pathos (glowing heart flame) -->
      <g transform="translate(400, 144)">
        {halo(0, 108, 56, pal["accent"], 0.45, 0.18)}
        <rect x="-46" y="0" width="92" height="230" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <path d="M 0 132 C -30 110 -30 82 -12 78 C -4 76 0 83 0 89 C 0 83 4 76 12 78 C 30 82 30 110 0 132 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Right pillar: Logos (three crisp ascending bars) -->
      <g transform="translate(584, 144)">
        <rect x="-46" y="0" width="92" height="230" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-26" y="114" width="12" height="24" rx="2" fill="{pal["muted"]}"/>
        <rect x="-6" y="96" width="12" height="42" rx="2" fill="{pal["cream"]}"/>
        <rect x="14" y="76" width="12" height="62" rx="2" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s025_02(pal: dict) -> str:
    """Clashing stalemate horns left vs two people facing forward toward shared decision flag."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Stalemate horns colliding with sparks -->
      <g transform="translate(200, 224)">
        <line x1="-112" y1="0" x2="-18" y2="0" stroke="{pal["muted"]}" stroke-width="12" stroke-linecap="round"/>
        <polygon points="-8,0 -34,-18 -34,18" fill="{pal["muted"]}"/>
        <line x1="112" y1="0" x2="18" y2="0" stroke="{pal["muted"]}" stroke-width="12" stroke-linecap="round"/>
        <polygon points="8,0 34,-18 34,18" fill="{pal["muted"]}"/>
        <line x1="-18" y1="-44" x2="18" y2="44" stroke="{pal["accent"]}" stroke-width="4" opacity="0.65"/>
        <line x1="18" y1="-44" x2="-18" y2="44" stroke="{pal["accent"]}" stroke-width="4" opacity="0.65"/>
      </g>
      <!-- RIGHT: Two figures looking together toward glowing decision flag -->
      <g transform="translate(600, 200)">
        {halo(64, -44, 68, pal["accent"], 0.45, 0.16)}
        <!-- Decision flag -->
        <line x1="64" y1="168" x2="64" y2="-82" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="64,-82 132,-56 64,-30" fill="{pal["accent"]}"/>
        <!-- Two converging arrows toward goal -->
        <path d="M -116 96 Q -44 12 46 -28" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M -84 134 Q -24 52 46 -8" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="-116" cy="96" r="16" fill="{pal["cream"]}"/>
        <circle cx="-84" cy="134" r="16" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s025_03(pal: dict) -> str:
    """Blame arrows pointing backwards into the past vs forward clock launching upward plan."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Timeline track -->
      <line x1="86" y1="224" x2="714" y2="224" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.28"/>
      <!-- LEFT: Backward blame loops in shadow -->
      <g transform="translate(200, 224)" opacity="0.55">
        <path d="M 44 -48 A 56 56 0 1 0 44 48" fill="none" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <polygon points="44,-48 16,-56 32,-26" fill="{pal["muted"]}"/>
        <circle cx="-14" cy="0" r="14" fill="{pal["muted"]}"/>
      </g>
      <!-- CENTER: Crisp forward-shifting clock -->
      <g transform="translate(400, 224)">
        {halo(0, 0, 88, pal["accent"], 0.45, 0.16)}
        <circle cx="0" cy="0" r="64" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="0" y1="0" x2="0" y2="-38" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="36" y2="-10" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: Ascending clean future trajectory -->
      <polyline points="484,224 556,192 616,144 688,92" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="704,80 670,84 688,108" fill="{pal["accent"]}"/>
      <circle cx="556" cy="192" r="9" fill="{pal["cream"]}"/>
      <circle cx="616" cy="144" r="9" fill="{pal["cream"]}"/>
    ''')


def _s025_04(pal: dict) -> str:
    """Conceding a heavier price tag gently while raising a protective umbrella of extra value."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Left: Acknowledged higher block with calm checkmark -->
      <g transform="translate(216, 260)">
        <rect x="-56" y="-42" width="112" height="152" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="0" cy="-64" r="22" fill="{pal["cream"]}"/>
        {checkmark(0, -64, 22, pal["cream"], pal["shadow"])}
      </g>
      <!-- Graceful concession arc rising toward the luminous shield/umbrella -->
      <path d="M 294 218 Q 386 112 468 182" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 7"/>
      <polygon points="480,192 464,170 452,188" fill="{pal["accent"]}"/>
      <!-- Right: Golden umbrella sheltering service value -->
      <g transform="translate(566, 212)">
        {halo(0, -24, 118, pal["accent"], 0.45, 0.16)}
        <path d="M -104 6 A 104 92 0 0 1 104 6 Z" fill="{pal["accent"]}"/>
        <path d="M -68 6 A 68 88 0 0 1 68 6 Z" fill="{pal["cream"]}" opacity="0.22"/>
        <line x1="0" y1="6" x2="0" y2="128" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <path d="M 0 128 Q 0 152 -24 152 Q -40 152 -40 136" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        {star4(0, -108, 12, pal["cream"])}
      </g>
    ''')


def _s025_05(pal: dict) -> str:
    """Classical bank archway closed to casual posture vs lit doorway welcoming composed attire."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Grand classical bank arch frame centered right -->
      <g transform="translate(466, 68)">
        {halo(102, 168, 126, pal["accent"], 0.4, 0.15)}
        <!-- Columns -->
        <rect x="0" y="64" width="28" height="240" fill="{pal["cream"]}" opacity="0.9"/>
        <rect x="176" y="64" width="28" height="240" fill="{pal["cream"]}" opacity="0.9"/>
        <polygon points="-24,64 102,12 228,64" fill="{pal["cream"]}"/>
        <!-- Lit open golden interior -->
        <rect x="34" y="64" width="136" height="240" fill="{pal["accent"]}" opacity="0.26"/>
        <rect x="66" y="106" width="72" height="198" rx="36" fill="{pal["accent"]}"/>
        <!-- Poised tailored figure entering -->
        {figure(102, 168, pal["shadow"], 0.68)}
      </g>
      <!-- Left: Mismatched casual figure standing outside -->
      <g transform="translate(208, 164)" opacity="0.58">
        {figure(0, 0, pal["muted"], 0.88)}
        <rect x="-18" y="-44" width="36" height="18" rx="6" fill="{pal["muted"]}" transform="rotate(-18 0 -35)"/>
      </g>
      <!-- Subtle dotted bridge showing transition -->
      <line x1="274" y1="224" x2="404" y2="224" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.45"/>
      <polygon points="414,224 396,214 396,234" fill="{pal["cream"]}" opacity="0.65"/>
    ''')


def _s025_06(pal: dict) -> str:
    """Same stack of bars framed as downward cut (cost) vs upward growing sprout (investment)."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Same bar stack framed under descending red/muted scissors frame -->
      <g transform="translate(136, 138)" opacity="0.68">
        <rect x="0" y="0" width="136" height="168" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="28" y="88" width="80" height="22" rx="4" fill="{pal["muted"]}"/>
        <rect x="28" y="118" width="80" height="22" rx="4" fill="{pal["muted"]}"/>
        <line x1="28" y1="24" x2="108" y2="68" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="116,72 94,72 106,52" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: Exact same bar stack framed inside glowing golden investment frame -->
      <g transform="translate(528, 138)">
        {halo(68, 84, 108, pal["accent"], 0.45, 0.16)}
        <rect x="0" y="0" width="136" height="168" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <rect x="28" y="88" width="80" height="22" rx="4" fill="{pal["cream"]}"/>
        <rect x="28" y="118" width="80" height="22" rx="4" fill="{pal["cream"]}"/>
        <!-- Ascending golden sprout emerging from same stack -->
        <line x1="68" y1="88" x2="68" y2="28" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <ellipse cx="48" cy="54" rx="16" ry="8" transform="rotate(-32 48 54)" fill="{pal["accent"]}"/>
        <ellipse cx="88" cy="46" rx="16" ry="8" transform="rotate(32 88 46)" fill="{pal["accent"]}"/>
        <circle cx="68" cy="24" r="9" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s025_07(pal: dict) -> str:
    """Locked door during storm peak vs identical golden key opening sunlit calm arch."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Bad timing — falling storm bars + locked keyhole -->
      <g transform="translate(116, 100)" opacity="0.62">
        <polyline points="0,34 64,68 122,42 178,104" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="38" y="128" width="102" height="144" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="89" cy="188" r="14" fill="{pal["muted"]}"/>
        <polygon points="82,196 96,196 102,226 76,226" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Kairos — golden rising arc + radiant open door + key -->
      <g transform="translate(502, 100)">
        {halo(94, 152, 118, pal["accent"], 0.45, 0.16)}
        <polyline points="0,84 62,48 126,64 188,16" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M 42 272 L 42 146 A 52 52 0 0 1 146 146 L 146 272 Z" fill="{pal["accent"]}"/>
        <circle cx="94" cy="196" r="16" fill="{pal["cream"]}"/>
        <rect x="86" y="210" width="16" height="44" rx="4" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s025_08(pal: dict) -> str:
    """Two different rooftops resting together on one wide shared glowing foundation arch."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Two separate upper structures (opposing opinions) -->
      <g transform="translate(174, 108)">
        <polygon points="0,48 76,0 152,48" fill="{pal["muted"]}"/>
        <rect x="18" y="48" width="116" height="86" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <g transform="translate(474, 108)">
        <polygon points="0,48 76,0 152,48" fill="{pal["cream"]}" opacity="0.82"/>
        <rect x="18" y="48" width="116" height="86" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Single wide shared glowing foundation arch connecting both -->
      {halo(400, 294, 106, pal["accent"], 0.4, 0.14)}
      <path d="M 146 376 L 146 264 Q 146 242 168 242 L 632 242 Q 654 242 654 264 L 654 376 Z"
            fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <!-- Warm shared hearth flame inside center arch -->
      <path d="M 400 264 C 430 296 436 336 400 358 C 364 336 370 296 400 264 Z" fill="{pal["accent"]}"/>
      <path d="M 400 298 C 414 316 416 336 400 346 C 384 336 386 316 400 298 Z" fill="{pal["cream"]}"/>
    ''')


def _s025_09(pal: dict) -> str:
    """Advisor pushing aside a shiny commission gem to cut a heavy debt chain for the client."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Tempting shiny commission gem pushed aside -->
      <g transform="translate(182, 224)" opacity="0.52">
        <polygon points="0,-54 44,-14 26,44 -26,44 -44,-14" fill="{pal["muted"]}"/>
        <line x1="-58" y1="-58" x2="58" y2="58" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Center hand/shield divider -->
      <line x1="316" y1="92" x2="316" y2="352" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 8" opacity="0.3"/>
      <!-- RIGHT: Heavy chained card/weight sliced open by golden scissors/key -->
      <g transform="translate(534, 212)">
        {halo(0, 0, 124, pal["accent"], 0.45, 0.16)}
        <!-- Credit card / weight block -->
        <rect x="-104" y="-56" width="208" height="122" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="-104" y="-26" width="208" height="24" fill="{pal["muted"]}" opacity="0.72"/>
        <!-- Broken chain link snapping cleanly apart -->
        <path d="M -18 -56 L -18 -116 Q 0 -138 18 -116 L 18 -86" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
        <line x1="-42" y1="-72" x2="42" y2="-102" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        {checkmark(0, 26, 26, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s025_10(pal: dict) -> str:
    """Three-quarter golden circle with the final luminous arc clicking shut on its own."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Outer soft halo -->
      {halo(400, 206, 152, pal["accent"], 0.3, 0.1)}
      <!-- Main three-quarter golden ring -->
      <path d="M 400 72 A 134 134 0 1 1 266 206" fill="none" stroke="{pal["cream"]}" stroke-width="24" stroke-linecap="round"/>
      <!-- Missing final quarter arc gliding smoothly into place -->
      <path d="M 278 164 A 134 134 0 0 1 356 80" fill="none" stroke="{pal["accent"]}" stroke-width="24" stroke-linecap="round" stroke-dasharray="14 14"/>
      <circle cx="310" cy="116" r="14" fill="{pal["accent"]}"/>
      <!-- Subtle open notebook motif inside lower ring -->
      <rect x="336" y="182" width="60" height="72" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="404" y="182" width="60" height="72" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="350" y1="204" x2="384" y2="204" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="350" y1="222" x2="384" y2="222" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="418" y1="204" x2="452" y2="204" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="418" y1="222" x2="444" y2="222" stroke="{pal["accent"]}" stroke-width="3"/>
      {star4(400, 146, 12, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# Book 35 — L'effetto composto (Darren Hardy) — 7 scenes
# ---------------------------------------------------------------------------

def _s035_01(pal: dict) -> str:
    """Three friends starting from one origin dot diverging sharply over time."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Subtle chart grid -->
      {"".join(f'<line x1="120" y1="{y}" x2="700" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" opacity="0.2"/>' for y in (108, 178, 248, 318))}
      <!-- Path 3: Slow downward drift -->
      <path d="M 128 248 C 288 248 480 264 676 344" fill="none" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round" opacity="0.6"/>
      <circle cx="676" cy="344" r="14" fill="{pal["muted"]}" opacity="0.7"/>
      <!-- Path 2: Unchanged flat middle line -->
      <line x1="128" y1="248" x2="676" y2="248" stroke="{pal["cream"]}" stroke-width="6" stroke-dasharray="10 10" opacity="0.55"/>
      <circle cx="676" cy="248" r="14" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Path 1: Small daily wins compounding steeply upward -->
      {halo(676, 98, 54, pal["accent"], 0.45, 0.2)}
      <path d="M 128 248 C 312 248 492 224 676 98" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="676" cy="98" r="18" fill="{pal["accent"]}"/>
      {star4(676, 98, 9, pal["cream"])}
      <!-- Shared origin dot (identical start) -->
      <circle cx="128" cy="248" r="22" fill="{pal["cream"]}"/>
      <circle cx="128" cy="248" r="9" fill="{pal["shadow"]}"/>
    ''')


def _s035_02(pal: dict) -> str:
    """Tiny doubling penny skyrocketing past a flat cash stack on the final stretch."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Flat immediate cash block -->
      <rect x="92" y="182" width="166" height="44" rx="8" fill="{pal["muted"]}" opacity="0.52"/>
      <rect x="92" y="196" width="166" height="14" fill="{pal["shadow"]}" opacity="0.4"/>
      <line x1="92" y1="182" x2="706" y2="182" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
      <!-- Doubling penny curve sweeping exponentially upward -->
      {halo(682, 74, 58, pal["accent"], 0.5, 0.2)}
      <path d="M 104 358 Q 416 356 544 268 Q 624 214 682 74" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Doubling coin milestones along curve -->
      <circle cx="104" cy="358" r="8" fill="{pal["cream"]}"/>
      <circle cx="248" cy="356" r="10" fill="{pal["cream"]}"/>
      <circle cx="384" cy="346" r="12" fill="{pal["cream"]}"/>
      <circle cx="504" cy="300" r="15" fill="{pal["accent"]}"/>
      <circle cx="600" cy="212" r="19" fill="{pal["accent"]}"/>
      <circle cx="682" cy="74" r="24" fill="{pal["accent"]}"/>
      <circle cx="682" cy="74" r="10" fill="{pal["cream"]}"/>
    ''')


def _s035_03(pal: dict) -> str:
    """Open pocket notebook and pen casting an awareness halo that pauses impulse urges."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Pocket notebook centered left -->
      <g transform="translate(216, 98)">
        {halo(112, 128, 124, pal["accent"], 0.35, 0.12)}
        <rect x="0" y="0" width="224" height="256" rx="16" fill="{pal["cream"]}"/>
        <!-- Spiral binding rings -->
        {"".join(f'<circle cx="18" cy="{34 + i * 38}" r="7" fill="{pal["shadow"]}"/>' for i in range(6))}
        <!-- Checkmarked tracked rows -->
        {"".join(
            f'<line x1="56" y1="{48 + i * 44}" x2="178" y2="{48 + i * 44}" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round" opacity="0.5"/>'
            f'{checkmark(192, 48 + i * 44, 12, pal["accent"], pal["cream"])}'
            for i in range(5)
        )}
      </g>
      <!-- Angled fountain pen beside notebook -->
      <g transform="translate(496, 178) rotate(28)">
        <polygon points="0,126 -14,96 14,96" fill="{pal["cream"]}"/>
        <rect x="-14" y="-76" width="28" height="172" rx="6" fill="{pal["accent"]}"/>
        <rect x="-14" y="-76" width="28" height="28" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      </g>
      <!-- Paused impulse coin fading right -->
      <circle cx="628" cy="284" r="34" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="6 6" opacity="0.6"/>
      <circle cx="628" cy="284" r="16" fill="{pal["muted"]}" opacity="0.45"/>
    ''')


def _s035_04(pal: dict) -> str:
    """Classic hand water-pump gaining momentum into a brimming luminous basin."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Pump pedestal column -->
      <rect x="268" y="138" width="52" height="232" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="252" y="124" width="84" height="20" rx="6" fill="{pal["cream"]}"/>
      <!-- Angled handle lever -->
      <line x1="274" y1="184" x2="146" y2="112" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <circle cx="146" cy="112" r="14" fill="{pal["cream"]}"/>
      <!-- Spout extending right -->
      <path d="M 320 198 L 414 198 Q 436 198 436 220" fill="none" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
      <!-- Gushing steady luminous water stream -->
      {halo(482, 294, 92, pal["accent"], 0.42, 0.16)}
      <path d="M 436 220 Q 438 288 478 326" fill="none" stroke="{pal["accent"]}" stroke-width="20" stroke-linecap="round"/>
      <!-- Full brimming basin with concentric ripple arcs -->
      <path d="M 396 322 L 622 322 L 598 370 L 420 370 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <ellipse cx="509" cy="322" rx="112" ry="12" fill="{pal["accent"]}"/>
      <ellipse cx="509" cy="322" rx="62" ry="6" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.8"/>
    ''')


def _s035_05(pal: dict) -> str:
    """Two parallel roads: toxic noise swirl vs smooth uplifting light stream."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Vehicle entering jagged gray static clouds -->
      <g transform="translate(92, 134)" opacity="0.68">
        <!-- Jagged noise bolts overhead -->
        <polyline points="20,42 54,14 80,54 118,18 148,58 192,24" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="34" y="138" width="144" height="58" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <rect x="64" y="110" width="84" height="32" rx="10" fill="{pal["muted"]}" opacity="0.65"/>
        <circle cx="66" cy="200" r="18" fill="{pal["muted"]}"/>
        <circle cx="146" cy="200" r="18" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Vehicle cruising under smooth golden signal waves -->
      <g transform="translate(492, 134)">
        {halo(106, 86, 114, pal["accent"], 0.4, 0.14)}
        <!-- Smooth uplifting waves -->
        <path d="M 10 44 Q 58 8 106 44 T 202 44" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M 28 74 Q 72 44 116 74 T 192 74" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.8"/>
        <rect x="34" y="138" width="144" height="58" rx="16" fill="{pal["cream"]}"/>
        <rect x="64" y="110" width="84" height="32" rx="10" fill="{pal["accent"]}"/>
        <circle cx="66" cy="200" r="18" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="146" cy="200" r="18" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      </g>
    ''')


def _s035_06(pal: dict) -> str:
    """Two golden bookends (sunrise morning & crescent night) holding chaotic daytime blocks upright."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- LEFT BOOKEND: Morning sunrise holding day straight -->
      <g transform="translate(132, 152)">
        <rect x="0" y="0" width="66" height="218" rx="12" fill="{pal["accent"]}"/>
        <path d="M 12 108 A 22 22 0 0 1 54 108 Z" fill="{pal["cream"]}"/>
        <line x1="8" y1="108" x2="58" y2="108" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Daytime chaotic middle blocks neatly supported between bookends -->
      <rect x="220" y="210" width="44" height="160" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(-3 242 370)"/>
      <rect x="282" y="176" width="52" height="194" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" transform="rotate(2 308 370)"/>
      <rect x="352" y="196" width="48" height="174" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(-4 376 370)"/>
      <rect x="418" y="168" width="56" height="202" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" transform="rotate(3 446 370)"/>
      <rect x="492" y="208" width="44" height="162" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(-2 514 370)"/>
      <rect x="550" y="188" width="38" height="182" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- RIGHT BOOKEND: Evening crescent moon holding day straight -->
      <g transform="translate(604, 152)">
        <rect x="0" y="0" width="66" height="218" rx="12" fill="{pal["accent"]}"/>
        <path d="M 38 80 A 20 20 0 1 0 38 122 A 16 16 0 1 1 38 80 Z" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s035_07(pal: dict) -> str:
    """Heavy barbell & glowing burst pushing right through the vertical fatigue wall."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Tall fatigue wall cracking right through the middle -->
      <rect x="452" y="64" width="46" height="308" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <polyline points="452,190 478,208 462,226 498,242" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Luminous breakthrough burst right side of wall -->
      {halo(562, 212, 114, pal["accent"], 0.5, 0.2)}
      <line x1="506" y1="212" x2="646" y2="212" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="668,212 634,190 634,234" fill="{pal["accent"]}"/>
      {star4(616, 132, 16, pal["cream"])}
      {star4(654, 286, 12, pal["cream"])}
      <!-- Heavy barbell on left charging toward wall -->
      <g transform="translate(232, 212)">
        <line x1="-132" y1="0" x2="132" y2="0" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
        <rect x="-118" y="-76" width="28" height="152" rx="8" fill="{pal["accent"]}"/>
        <rect x="-82" y="-54" width="22" height="108" rx="6" fill="{pal["cream"]}"/>
        <rect x="60" y="-54" width="22" height="108" rx="6" fill="{pal["cream"]}"/>
        <rect x="90" y="-76" width="28" height="152" rx="8" fill="{pal["accent"]}"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 45 — Prevedibilmente irrazionale (Dan Ariely) — 10 scenes
# ---------------------------------------------------------------------------

def _s045_01(pal: dict) -> str:
    """Three Economist-style subscription cards where the middle decoy inflates the right card."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Card 1: Digital only (slim small option) -->
      <g transform="translate(94, 158)">
        <rect x="0" y="0" width="164" height="186" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="34" y="34" width="96" height="68" rx="8" fill="{pal["cream"]}" opacity="0.22"/>
        <rect x="34" y="128" width="64" height="14" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Card 2: Decoy print-only (faded, crossed out) -->
      <g transform="translate(318, 128)" opacity="0.45">
        <rect x="0" y="0" width="164" height="216" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
        <rect x="34" y="34" width="96" height="96" rx="6" fill="{pal["muted"]}" opacity="0.35"/>
        <rect x="34" y="156" width="96" height="14" rx="4" fill="{pal["muted"]}"/>
        <line x1="20" y1="20" x2="144" y2="196" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- Arrow pushing eye straight from decoy to bundle -->
      <line x1="488" y1="212" x2="528" y2="212" stroke="{pal["accent"]}" stroke-width="5"/>
      <polygon points="536,212 520,202 520,222" fill="{pal["accent"]}"/>
      <!-- Card 3: Print + Digital bundle brightly haloed -->
      <g transform="translate(542, 102)">
        {halo(82, 122, 126, pal["accent"], 0.48, 0.16)}
        <rect x="0" y="0" width="164" height="242" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
        <rect x="28" y="34" width="66" height="84" rx="6" fill="{pal["cream"]}"/>
        <rect x="74" y="54" width="64" height="84" rx="6" fill="{pal["accent"]}"/>
        <rect x="28" y="164" width="108" height="14" rx="4" fill="{pal["cream"]}"/>
        {checkmark(82, 206, 18, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s045_02(pal: dict) -> str:
    """Ornate Lindt truffle overshadowed by a tiny candy wrapped in an oversized FREE sunburst."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- LEFT: Rich premium truffle under tiny subtle tag -->
      <g transform="translate(216, 232)">
        <rect x="-74" y="64" width="148" height="72" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="0" cy="14" r="52" fill="{pal["cream"]}"/>
        <path d="M -48 14 A 48 48 0 0 1 48 14" fill="none" stroke="{pal["accent_soft"]}" stroke-width="10"/>
        <circle cx="0" cy="-64" r="14" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Tiny candy with dazzling oversized golden sunburst drawing arrows -->
      <g transform="translate(556, 214)">
        {halo(0, -14, 134, pal["accent"], 0.55, 0.22)}
        <!-- Sunburst rays -->
        {"".join(
            f'<line x1="{round(74 * __import__("math").cos(__import__("math").radians(a)),1)}" y1="{round(-14 + 74 * __import__("math").sin(__import__("math").radians(a)),1)}" '
            f'x2="{round(114 * __import__("math").cos(__import__("math").radians(a)),1)}" y2="{round(-14 + 114 * __import__("math").sin(__import__("math").radians(a)),1)}" '
            f'stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>'
            for a in range(0, 360, 30)
        )}
        <rect x="-74" y="82" width="148" height="72" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Tiny wrapped candy -->
        <polygon points="-24,-14 -48,-32 -48,4" fill="{pal["cream"]}"/>
        <polygon points="24,-14 48,-32 48,4" fill="{pal["cream"]}"/>
        <rect x="-24" y="-32" width="48" height="36" rx="12" fill="{pal["accent"]}"/>
      </g>
      <!-- Arrows pulled across toward the sunburst -->
      <path d="M 304 164 Q 368 122 414 146" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="424,152 406,154 416,136" fill="{pal["accent"]}"/>
    ''')


def _s045_03(pal: dict) -> str:
    """Daycare warm heart-bond replaced by coin slot meter, pushing clock hands past closing."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Social norm — warm intact heart bond -->
      <g transform="translate(200, 212)">
        {halo(0, 0, 108, pal["cream"], 0.3, 0.1)}
        <path d="M 0 58 C -72 8 -78 -56 -32 -66 C -10 -70 -2 -52 0 -40 C 2 -52 10 -70 32 -66 C 78 -56 72 8 0 58 Z"
              fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Market norm — coin slot + overdue spinning clock -->
      <g transform="translate(600, 212)">
        <!-- Clock overdue -->
        <circle cx="0" cy="-24" r="76" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
        <line x1="0" y1="-24" x2="0" y2="-70" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="0" y1="-24" x2="48" y2="10" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Overdue coin dropping in below -->
        <rect x="-46" y="72" width="92" height="32" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="0" cy="88" r="14" fill="{pal["accent"]}"/>
        <circle cx="0" cy="88" r="7" fill="none" stroke="{pal["cream"]}" stroke-width="2"/>
      </g>
    ''')


def _s045_04(pal: dict) -> str:
    """Wine bottle anchored by a heavy arbitrary chain block pulling the bidding scale differently."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Two identical wine bottles side by side -->
      <!-- Left: tethered to small anchor weight -->
      <g transform="translate(226, 200)">
        <rect x="-12" y="-114" width="24" height="58" rx="4" fill="{pal["cream"]}"/>
        <path d="M -12 -56 Q -38 -42 -38 -12 L -38 88 L 38 88 L 38 -12 Q 38 -42 12 -56 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="88" x2="0" y2="128" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <rect x="-24" y="128" width="48" height="32" rx="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Right: tethered to massive heavy golden anchor weight -->
      <g transform="translate(566, 200)">
        {halo(0, 128, 86, pal["accent"], 0.45, 0.16)}
        <rect x="-12" y="-114" width="24" height="58" rx="4" fill="{pal["cream"]}"/>
        <path d="M -12 -56 Q -38 -42 -38 -12 L -38 88 L 38 88 L 38 -12 Q 38 -42 12 -56 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="88" x2="0" y2="112" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="6 5"/>
        <polygon points="-58,176 -42,112 42,112 58,176" fill="{pal["accent"]}"/>
      </g>
      <!-- Ascending dashed comparison line connecting the two anchor weights -->
      <line x1="258" y1="336" x2="504" y2="336" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.35"/>
    ''')


def _s045_05(pal: dict) -> str:
    """Two identical game tickets: owner demanding giant coin bar vs buyer offering small bar."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Seller on high pedestal demanding huge golden price bar -->
      <g transform="translate(216, 212)">
        <!-- Giant stacked coin bar -->
        <rect x="-46" y="-128" width="92" height="288" rx="10" fill="{pal["accent"]}"/>
        {"".join(f'<line x1="-32" y1="{-96 + i * 32}" x2="32" y2="{-96 + i * 32}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>' for i in range(8))}
        <!-- Ticket stub badge on top -->
        <rect x="-42" y="-176" width="84" height="36" rx="6" fill="{pal["cream"]}"/>
        <circle cx="-42" cy="-158" r="7" fill="{pal["bg_mid"]}"/>
        <circle cx="42" cy="-158" r="7" fill="{pal["bg_mid"]}"/>
      </g>
      <!-- Gap arrows highlighting massive endowment chasm -->
      <line x1="312" y1="148" x2="488" y2="148" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.5"/>
      <polygon points="304,148 322,138 322,158" fill="{pal["cream"]}" opacity="0.7"/>
      <polygon points="496,148 478,138 478,158" fill="{pal["cream"]}" opacity="0.7"/>
      <!-- RIGHT: Buyer with identical ticket value but tiny muted offer bar -->
      <g transform="translate(584, 212)">
        <rect x="-46" y="74" width="92" height="86" rx="10" fill="{pal["muted"]}" opacity="0.65"/>
        <rect x="-42" y="26" width="84" height="36" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
        <circle cx="-42" cy="44" r="7" fill="{pal["bg_mid"]}"/>
        <circle cx="42" cy="44" r="7" fill="{pal["bg_mid"]}"/>
      </g>
    ''')


def _s045_06(pal: dict) -> str:
    """Three essay tracks: wild last-minute spike vs three steady paced golden deadline gates."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Row 1: No deadlines — flat until panicked spike at the end -->
      <g transform="translate(106, 118)" opacity="0.62">
        <line x1="0" y1="24" x2="588" y2="24" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="0,24 468,24 516,-48 564,24" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Row 2: Self-imposed uneven markers -->
      <g transform="translate(106, 218)" opacity="0.82">
        <line x1="0" y1="24" x2="588" y2="24" stroke="{pal["cream"]}" stroke-width="3"/>
        <polyline points="0,24 196,24 222,-18 248,24 446,24 486,-28 526,24" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Row 3: Evenly spaced golden deadline gates with trophy checkmark -->
      <g transform="translate(106, 318)">
        <line x1="0" y1="24" x2="588" y2="24" stroke="{pal["accent"]}" stroke-width="4"/>
        <rect x="164" y="-22" width="16" height="46" rx="4" fill="{pal["accent"]}"/>
        <rect x="360" y="-22" width="16" height="46" rx="4" fill="{pal["accent"]}"/>
        <rect x="556" y="-22" width="16" height="46" rx="4" fill="{pal["accent"]}"/>
        <circle cx="172" cy="-34" r="14" fill="{pal["cream"]}"/>
        <circle cx="368" cy="-34" r="14" fill="{pal["cream"]}"/>
        {checkmark(564, -34, 20, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s045_07(pal: dict) -> str:
    """Cold calm mind compass pointing straight vs hot emotional wave flipping it opposite."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Cold calm flat dial pointing upward -->
      <g transform="translate(200, 212)">
        <circle cx="0" cy="0" r="98" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="0" y1="0" x2="0" y2="-70" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="12" fill="{pal["cream"]}"/>
        <!-- Flat horizon wave below -->
        <line x1="-116" y1="128" x2="116" y2="128" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Hot emotional surge flipping needle straight downward/opposite -->
      <g transform="translate(600, 212)">
        {halo(0, 0, 128, pal["accent"], 0.45, 0.18)}
        <circle cx="0" cy="0" r="98" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="6"/>
        <line x1="0" y1="0" x2="0" y2="70" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <polygon points="0,84 -14,56 14,56" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="12" fill="{pal["accent"]}"/>
        <!-- Turbulent wave surging below -->
        <path d="M -116 128 Q -78 96 -40 128 T 36 128 T 116 128" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def _s045_08(pal: dict) -> str:
    """Identical glass left glowing warmly vs glass overshadowed by an expectation cloud & dropper."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Blind taste — clean glowing glass -->
      <g transform="translate(200, 224)">
        {halo(0, 0, 108, pal["accent"], 0.4, 0.14)}
        <path d="M -52 -66 L 52 -66 L 40 122 Q 38 136 22 136 L -22 136 Q -38 136 -40 122 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="-42" y="-12" width="84" height="134" rx="8" fill="{pal["accent"]}" opacity="0.88"/>
        <rect x="-44" y="-32" width="88" height="24" rx="8" fill="{pal["cream"]}"/>
        {checkmark(0, 56, 22, pal["cream"], pal["shadow"])}
      </g>
      <!-- RIGHT: Knowing beforehand — dark expectation cloud + tiny dropper -->
      <g transform="translate(600, 224)">
        <!-- Overshadowing cloud hovering above glass -->
        <path d="M -68 -114 A 28 28 0 0 1 -30 -150 A 38 38 0 0 1 38 -144 A 26 26 0 0 1 68 -114 Z" fill="{pal["muted"]}" opacity="0.65"/>
        <!-- Tiny vinegar droplet -->
        <path d="M 0 -106 C 12 -86 12 -74 0 -74 C -12 -74 -12 -86 0 -106 Z" fill="{pal["accent"]}"/>
        <path d="M -52 -66 L 52 -66 L 40 122 Q 38 136 22 136 L -22 136 Q -38 136 -40 122 Z"
              fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="-42" y="-12" width="84" height="134" rx="8" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="-44" y="-32" width="88" height="24" rx="8" fill="{pal["muted"]}" opacity="0.7"/>
      </g>
    ''')


def _s045_09(pal: dict) -> str:
    """Three digital doors: giant lucrative golden door ignored while jumping to two shrinking doors."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Tall lucrative golden door (best option) -->
      <g transform="translate(118, 86)">
        {halo(82, 142, 118, pal["accent"], 0.45, 0.14)}
        <rect x="0" y="0" width="164" height="284" rx="16" fill="{pal["accent"]}"/>
        <circle cx="132" cy="148" r="10" fill="{pal["cream"]}"/>
        {star4(82, 86, 20, pal["cream"])}
      </g>
      <!-- Two distracting smaller shrinking doors -->
      <g transform="translate(394, 174)" opacity="0.72">
        <rect x="0" y="0" width="96" height="196" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="72" cy="100" r="7" fill="{pal["muted"]}"/>
      </g>
      <g transform="translate(576, 224)" opacity="0.52">
        <rect x="0" y="0" width="76" height="146" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="58" cy="76" r="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Wasted bouncing jump arcs chasing shrinking doors -->
      <path d="M 294 212 Q 368 120 434 166" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <path d="M 498 186 Q 556 142 606 212" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <circle cx="434" cy="166" r="9" fill="{pal["cream"]}"/>
      <circle cx="606" cy="212" r="9" fill="{pal["cream"]}"/>
    ''')


def _s045_10(pal: dict) -> str:
    """Six vanished soda can outlines in fridge vs six intact crisp bills sitting on saucer."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Six ghost outlines of vanished soda cans -->
      <g transform="translate(88, 128)">
        {"".join(
            f'<rect x="{(i % 3) * 80}" y="{(i // 3) * 116}" width="54" height="86" rx="10" '
            f'fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.65"/>'
            for i in range(6)
        )}
      </g>
      <!-- RIGHT: Ceramic saucer holding six intact bills -->
      <g transform="translate(600, 244)">
        {halo(0, -18, 118, pal["accent"], 0.42, 0.14)}
        <!-- Saucer -->
        <ellipse cx="0" cy="48" rx="128" ry="26" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="42" rx="92" ry="14" fill="{pal["shadow"]}" opacity="0.18"/>
        <!-- Six neat intact stacked bills -->
        {"".join(
            f'<rect x="-74" y="{14 - i * 16}" width="148" height="22" rx="4" fill="{pal["accent"] if i == 5 else pal["cream"]}" '
            f'stroke="{pal["shadow"]}" stroke-width="2.5"/>'
            for i in range(6)
        )}
        {checkmark(0, -56, 20, pal["accent"], pal["cream"])}
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 56 — The Simple Path to Wealth (JL Collins) — 9 scenes
# ---------------------------------------------------------------------------

def _s056_01(pal: dict) -> str:
    """Stack of personal letters distilling cleanly into one crisp card with three golden rules."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Stack of letters/envelopes -->
      <g transform="translate(106, 134)">
        <rect x="0" y="34" width="168" height="114" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(-8 84 91)"/>
        <rect x="14" y="18" width="168" height="114" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" transform="rotate(4 98 75)"/>
        <rect x="26" y="0" width="168" height="114" rx="8" fill="{pal["cream"]}"/>
        <polyline points="26,0 110,64 194,0" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
      </g>
      <!-- Distilling arrow -->
      <line x1="336" y1="212" x2="432" y2="212" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 8"/>
      <polygon points="444,212 422,198 422,226" fill="{pal["accent"]}"/>
      <!-- Right: Clean pocket card with 3 luminous golden rule bars -->
      <g transform="translate(476, 98)">
        {halo(104, 114, 118, pal["accent"], 0.45, 0.16)}
        <rect x="0" y="0" width="208" height="228" rx="18" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
        <!-- 3 clear bars -->
        <circle cx="48" cy="64" r="14" fill="{pal["accent"]}"/>
        <rect x="78" y="54" width="96" height="20" rx="6" fill="{pal["cream"]}"/>
        <circle cx="48" cy="116" r="14" fill="{pal["accent"]}"/>
        <rect x="78" y="106" width="84" height="20" rx="6" fill="{pal["cream"]}"/>
        <circle cx="48" cy="168" r="14" fill="{pal["accent"]}"/>
        <rect x="78" y="158" width="96" height="20" rx="6" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s056_02(pal: dict) -> str:
    """Paycheck-tethered slumped figure vs calm free figure standing beside reserve vault & open door."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Tethered by thin fragile chain to single envelope -->
      <g transform="translate(200, 148)" opacity="0.68">
        {figure(0, 0, pal["muted"], 0.92)}
        <line x1="-22" y1="112" x2="-92" y2="176" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="6 5"/>
        <rect x="-126" y="164" width="54" height="36" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: Calm upright figure beside solid golden reserve pedestal + open doorway -->
      <g transform="translate(566, 128)">
        {halo(32, 86, 122, pal["accent"], 0.42, 0.14)}
        <!-- Open doorway behind -->
        <path d="M 46 244 L 46 58 Q 46 38 66 38 L 122 38 Q 142 38 142 58 L 142 244 Z" fill="{pal["accent"]}" opacity="0.22" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Calm upright figure -->
        {figure(-14, 20, pal["cream"], 0.92)}
        <!-- Solid golden reserve blocks beside -->
        <rect x="-112" y="146" width="58" height="98" rx="8" fill="{pal["accent"]}"/>
        <line x1="-100" y1="176" x2="-66" y2="176" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
        <line x1="-100" y1="204" x2="-66" y2="204" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      </g>
    ''')


def _s056_03(pal: dict) -> str:
    """Cluttered tangled 15-box portfolio vs clean serene shelf holding 2-3 solid golden blocks."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Chaotic tangled cluster of tiny boxes & alarms -->
      <g transform="translate(76, 106)" opacity="0.65">
        {"".join(
            f'<rect x="{(i % 4) * 62 + ((i * 7) % 10)}" y="{(i // 4) * 62 + ((i * 5) % 12)}" width="44" height="44" rx="6" '
            f'fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" transform="rotate({(i * 11) % 24 - 12} {(i % 4) * 62 + 22} {(i // 4) * 62 + 22})"/>'
            for i in range(12)
        )}
        <circle cx="196" cy="24" r="10" fill="{pal["accent"]}"/>
        <circle cx="48" cy="148" r="10" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: Calm minimal pyramid of 3 sturdy luminous blocks -->
      <g transform="translate(600, 232)">
        {halo(0, -18, 126, pal["accent"], 0.42, 0.14)}
        <rect x="-112" y="18" width="104" height="122" rx="14" fill="{pal["cream"]}"/>
        <rect x="8" y="18" width="104" height="122" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="-56" y="-114" width="112" height="116" rx="14" fill="{pal["accent"]}"/>
        {checkmark(0, -56, 24, pal["cream"], pal["shadow"])}
      </g>
    ''')


def _s056_04(pal: dict) -> str:
    """Sailboat riding towering dark storm waves along a long upward-trending crossing."""
    return wrap_svg(f'''
      <!-- Long-term rising diagonal trend beam in background -->
      <line x1="68" y1="336" x2="732" y2="96" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 10" opacity="0.5"/>
      <!-- Glowing lighthouse beacon top right -->
      {halo(704, 86, 62, pal["accent"], 0.45, 0.2)}
      <circle cx="704" cy="86" r="16" fill="{pal["accent"]}"/>
      <!-- Towering ocean waves -->
      <path d="M 0 296 Q 110 212 220 296 T 440 296 T 660 278 T 800 250 L 800 450 L 0 450 Z" fill="{pal["shadow"]}"/>
      <path d="M 0 330 Q 120 264 240 330 T 480 322 T 720 302 T 800 286" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <!-- Steady sailboat tilted on wave crest -->
      <g transform="translate(364, 246) rotate(-11)">
        <path d="M -78 18 L 78 18 L 52 54 L -52 54 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="18" x2="0" y2="-134" stroke="{pal["cream"]}" stroke-width="6"/>
        <polygon points="4,-128 84,-10 4,6" fill="{pal["accent"]}"/>
        <polygon points="-6,-106 -68,-6 -6,6" fill="{pal["cream"]}" opacity="0.88"/>
      </g>
    ''')


def _s056_05(pal: dict) -> str:
    """Market plunge and sudden rebound: panic bail-out dot at trough vs steady anchor to peak."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Market crash & rapid V-shaped recovery path -->
      <path d="M 76 196 L 198 168 L 348 332 L 504 148 L 716 92" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Panic exit falling out at the bottom trough -->
      <g transform="translate(348, 332)">
        <circle cx="0" cy="0" r="14" fill="{pal["muted"]}"/>
        <line x1="0" y1="16" x2="0" y2="54" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="5 5"/>
      </g>
      <!-- Tiny dim X showing missed recovery -->
      <line x1="396" y1="316" x2="432" y2="352" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="432" y1="316" x2="396" y2="352" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Patient investor glowing at the upper rebound peak -->
      {halo(716, 92, 62, pal["accent"], 0.5, 0.2)}
      <circle cx="716" cy="92" r="20" fill="{pal["accent"]}"/>
      {star4(716, 92, 10, pal["cream"])}
    ''')


def _s056_06(pal: dict) -> str:
    """Tall golden reservoir tank feeding a steady tiny 4% stream to a cozy house below."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Main reservoir tank (portfolio) -->
      <g transform="translate(178, 86)">
        {jar(0, 0, 184, 286, pal["cream"], pal["shadow"], False)}
        <rect x="14" y="56" width="156" height="218" rx="12" fill="{pal["accent"]}" opacity="0.88"/>
        <!-- Thin glowing 4% top slice ring -->
        <rect x="14" y="56" width="156" height="20" rx="6" fill="{pal["cream"]}"/>
      </g>
      <!-- Steady narrow golden faucet stream -->
      <path d="M 362 152 L 504 152 Q 528 152 528 176 L 528 242" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Cozy house silhouette comfortably supported below -->
      <g transform="translate(528, 306)">
        {halo(0, 0, 88, pal["accent"], 0.35, 0.14)}
        <polygon points="-78,0 0,-64 78,0" fill="{pal["cream"]}"/>
        <rect x="-56" y="0" width="112" height="70" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="-18" y="26" width="36" height="44" rx="4" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s056_07(pal: dict) -> str:
    """Pouring hard-earned drops into a bucket while high-interest debt drains fast out the bottom."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Pitcher pouring golden coins in from upper left -->
      <g transform="translate(226, 108) rotate(32)">
        <rect x="-44" y="-34" width="76" height="68" rx="12" fill="{pal["cream"]}"/>
        <polygon points="32,-18 64,-8 32,8" fill="{pal["cream"]}"/>
      </g>
      <circle cx="338" cy="158" r="10" fill="{pal["accent"]}"/>
      <circle cx="364" cy="192" r="10" fill="{pal["accent"]}"/>
      <!-- Wooden bucket with jagged hole on bottom -->
      <g transform="translate(400, 266)">
        <polygon points="-86,-54 86,-54 68,68 -68,68" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="-74" y="16" width="148" height="44" rx="6" fill="{pal["accent"]}" opacity="0.55"/>
        <!-- Jagged drain crack hole -->
        <polygon points="-24,68 0,48 24,68" fill="{pal["bg_dark"]}"/>
        <!-- Heavy leaked coin drops spilling down fast -->
        <circle cx="-12" cy="86" r="10" fill="{pal["muted"]}"/>
        <circle cx="14" cy="108" r="12" fill="{pal["muted"]}"/>
        <circle cx="-2" cy="134" r="11" fill="{pal["muted"]}"/>
      </g>
    ''')


def _s056_08(pal: dict) -> str:
    """Mountain ascent (accumulation drive) transitioning into calm balanced ridge crest (preservation)."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Asymmetric mountain silhouette with flat calm high crest -->
      <polygon points="56,376 346,134 656,134 744,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <!-- Left: Steep ascending golden push arrow -->
      <line x1="112" y1="312" x2="312" y2="144" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <polygon points="326,132 292,138 312,162" fill="{pal["accent"]}"/>
      <!-- Right: Calm balanced preservation scale on the high ridge -->
      <g transform="translate(502, 134)">
        {halo(0, -48, 86, pal["accent"], 0.42, 0.16)}
        <line x1="0" y1="0" x2="0" y2="-88" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-88" y1="-64" x2="88" y2="-64" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="-74" cy="-38" r="18" fill="{pal["cream"]}"/>
        <circle cx="74" cy="-38" r="18" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-88" r="10" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s056_09(pal: dict) -> str:
    """Opaque leaking thick binder maze vs one clean unfolded golden direct map."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Heavy opaque ring-binder leaking coins from tangled maze -->
      <g transform="translate(106, 98)" opacity="0.65">
        <rect x="0" y="0" width="184" height="236" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Thick spine rings -->
        {"".join(f'<rect x="-12" y="{36 + i * 44}" width="26" height="10" rx="5" fill="{pal["muted"]}"/>' for i in range(4))}
        <!-- Confusing maze knot inside -->
        <polyline points="42,58 148,58 148,118 68,118 68,176 154,176" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Leaked commission dots falling out bottom -->
        <circle cx="64" cy="256" r="8" fill="{pal["muted"]}"/>
        <circle cx="96" cy="270" r="8" fill="{pal["muted"]}"/>
        <circle cx="128" cy="256" r="8" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Crisp unfolded simple map showing one direct golden route -->
      <g transform="translate(486, 108)">
        {halo(114, 110, 122, pal["accent"], 0.42, 0.14)}
        <polygon points="0,14 76,0 152,14 228,0 228,214 152,228 76,214 0,228" fill="{pal["cream"]}"/>
        <line x1="76" y1="0" x2="76" y2="214" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.22"/>
        <line x1="152" y1="14" x2="152" y2="228" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.22"/>
        <!-- Clear straight golden path from start dot to beacon -->
        <line x1="36" y1="176" x2="188" y2="64" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
        <circle cx="36" cy="176" r="14" fill="{pal["shadow"]}"/>
        <circle cx="188" cy="64" r="18" fill="{pal["accent"]}"/>
        {star4(188, 64, 9, pal["cream"])}
      </g>
    ''')


SCENES_BY_BOOK: dict[int, list] = {
    5: [
        _s005_01, _s005_02, _s005_03, _s005_04, _s005_05,
        _s005_06, _s005_07, _s005_08, _s005_09,
    ],
    16: [
        _s016_01, _s016_02, _s016_03, _s016_04, _s016_05,
        _s016_06, _s016_07, _s016_08, _s016_09,
    ],
    25: [
        _s025_01, _s025_02, _s025_03, _s025_04, _s025_05,
        _s025_06, _s025_07, _s025_08, _s025_09, _s025_10,
    ],
    35: [
        _s035_01, _s035_02, _s035_03, _s035_04, _s035_05,
        _s035_06, _s035_07,
    ],
    45: [
        _s045_01, _s045_02, _s045_03, _s045_04, _s045_05,
        _s045_06, _s045_07, _s045_08, _s045_09, _s045_10,
    ],
    56: [
        _s056_01, _s056_02, _s056_03, _s056_04, _s056_05,
        _s056_06, _s056_07, _s056_08, _s056_09,
    ],
}
