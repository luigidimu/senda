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


# ==============================================================================
# Book 195 — Jeff Olson (The Slight Edge)
# ==============================================================================


def _s195_01(pal: dict) -> str:
    """Easy to do vs easy not to do: water bottle & steps vs ignored snack."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, shade_left=False, y0=46, y1=404)}
      <!-- LEFT: Positive small daily choices (water bottle + rising footprints) -->
      {halo(198, 178, 96, pal["accent"], 0.42, 0.14)}
      <g transform="translate(136, 128)">
        <rect x="18" y="0" width="32" height="16" rx="4" fill="{pal["accent"]}"/>
        <rect x="8" y="18" width="52" height="128" rx="14" fill="{pal["cream"]}" opacity="0.92"/>
        <rect x="14" y="64" width="40" height="72" rx="8" fill="{pal["accent_soft"]}" opacity="0.85"/>
        <line x1="20" y1="34" x2="20" y2="122" stroke="{pal["bg_dark"]}" stroke-width="2.5" opacity="0.22" stroke-linecap="round"/>
      </g>
      <!-- Rising gentle steps -->
      <path d="M 228 296 Q 278 266 322 196" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <ellipse cx="242" cy="288" rx="11" ry="6" transform="rotate(-32 242 288)" fill="{pal["accent"]}"/>
      <ellipse cx="272" cy="256" rx="11" ry="6" transform="rotate(-44 272 256)" fill="{pal["accent"]}"/>
      <ellipse cx="302" cy="218" rx="11" ry="6" transform="rotate(-52 302 218)" fill="{pal["accent"]}"/>
      {star4(328, 176, 14, pal["accent"])}
      <!-- Subtle upward arrow on floor -->
      <path d="M 88 338 L 340 318" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.35"/>

      <!-- RIGHT: Quiet drift (discarded snack wrapper + downward slope) -->
      <g opacity="0.62">
        <rect x="526" y="198" width="96" height="58" rx="10" transform="rotate(14 574 227)" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="514,194 532,208 518,224" fill="{pal["muted"]}"/>
        <polygon points="632,226 616,242 628,256" fill="{pal["muted"]}"/>
        <circle cx="562" cy="222" r="8" fill="{pal["muted"]}" opacity="0.5"/>
        <circle cx="588" cy="230" r="6" fill="{pal["muted"]}" opacity="0.4"/>
      </g>
      <path d="M 464 156 Q 558 188 692 316" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <polygon points="704,328 680,320 694,302" fill="{pal["muted"]}"/>
      <circle cx="464" cy="156" r="8" fill="{pal["soft"]}"/>
    ''')


def _s195_02(pal: dict) -> str:
    """Deceptive time curve: two lives identical at first, worlds apart later."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle vertical time bands -->
      <rect x="190" y="64" width="120" height="312" fill="{pal["soft"]}" opacity="0.08"/>
      <line x1="310" y1="64" x2="310" y2="376" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="4 7" opacity="0.28"/>
      <line x1="90" y1="240" x2="720" y2="240" stroke="{pal["cream"]}" stroke-width="1.2" opacity="0.16"/>
      <!-- Lower muted curve drooping -->
      <path d="M 100 240 Q 260 244 370 256 T 680 340" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="680" cy="340" r="10" fill="{pal["muted"]}"/>
      <!-- Upper golden compounding curve -->
      <path d="M 100 240 Q 260 236 370 218 T 652 104" fill="none" stroke="{pal["accent"]}" stroke-width="6.5" stroke-linecap="round"/>
      <!-- Origin dot -->
      <circle cx="100" cy="240" r="11" fill="{pal["cream"]}"/>
      <!-- Close identical zone highlight dots -->
      <circle cx="240" cy="237" r="5" fill="{pal["accent"]}"/>
      <circle cx="240" cy="243" r="5" fill="{pal["muted"]}"/>
      <!-- Upper reward cluster: coin stack + open book -->
      {halo(652, 104, 72, pal["accent"], 0.45, 0.16)}
      <g transform="translate(612, 68)">
        <path d="M 8 28 Q 24 20 40 28 Q 56 20 72 28 L 72 58 Q 56 50 40 58 Q 24 50 8 58 Z" fill="{pal["cream"]}"/>
        <line x1="40" y1="28" x2="40" y2="58" stroke="{pal["shadow"]}" stroke-width="2.5"/>
        <ellipse cx="40" cy="76" rx="18" ry="6" fill="{pal["accent"]}"/>
        <ellipse cx="40" cy="68" rx="18" ry="6" fill="{pal["accent_soft"]}"/>
        <ellipse cx="40" cy="60" rx="18" ry="6" fill="{pal["accent"]}"/>
      </g>
      {star4(584, 86, 11, pal["cream"])}
      {star4(716, 134, 9, pal["accent"])}
    ''')


def _s195_03(pal: dict) -> str:
    """Doubling penny vs immediate lump sum bag."""
    bars = [6, 8, 12, 18, 28, 44, 70, 112, 178, 272]
    bar_svg = []
    x0 = 338
    for i, h in enumerate(bars):
        bx = x0 + i * 38
        by = 362 - h
        is_peak = i >= 8
        col = pal["accent"] if is_peak else pal["accent_soft"] if i >= 6 else pal["soft"]
        bar_svg.append(f'<rect x="{bx}" y="{by}" width="26" height="{h}" rx="5" fill="{col}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 362)}
      <!-- LEFT: Tempting lump sum bag/block -->
      <g transform="translate(86, 172)">
        <rect x="0" y="34" width="166" height="156" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <ellipse cx="83" cy="34" rx="54" ry="18" fill="{pal["muted"]}" opacity="0.55"/>
        <rect x="26" y="76" width="114" height="72" rx="10" fill="{pal["muted"]}" opacity="0.28"/>
        <circle cx="83" cy="112" r="22" fill="{pal["soft"]}" opacity="0.72"/>
      </g>
      <!-- Horizontal reference line from lump sum height -->
      <line x1="252" y1="206" x2="736" y2="206" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.28"/>
      <!-- Tiny initial coin -->
      <circle cx="312" cy="350" r="10" fill="{pal["accent"]}"/>
      <!-- Exponential doubling bars -->
      {"".join(bar_svg)}
      <!-- Peak halo above last towering bar -->
      {halo(693, 90, 56, pal["accent"], 0.48, 0.18)}
      <circle cx="693" cy="90" r="14" fill="{pal["accent"]}"/>
      {star4(646, 62, 11, pal["cream"])}
      {star4(734, 114, 10, pal["accent"])}
    ''')


def _s195_04(pal: dict) -> str:
    """No overnight leaps: glossy peak above, steady row of tiles hidden below."""
    tiles = []
    for row in range(2):
        for col in range(9):
            tx = 114 + col * 64
            ty = 278 + row * 40
            accent = (col == 8 and row == 0) or (col % 3 == 0)
            fill = pal["accent"] if accent else pal["soft"]
            op = "0.9" if accent else "0.55"
            tiles.append(f'<rect x="{tx}" y="{ty}" width="52" height="28" rx="6" fill="{fill}" opacity="{op}"/>')
    return wrap_svg(f'''
      <!-- Horizon cutaway separating visible stage from foundation -->
      <rect x="0" y="232" width="800" height="218" fill="{pal["shadow"]}" opacity="0.58"/>
      <line x1="56" y1="232" x2="744" y2="232" stroke="{pal["cream"]}" stroke-width="2" opacity="0.5"/>
      <!-- Above horizon: single radiant trophy/spotlight peak -->
      <polygon points="274,232 346,66 454,66 526,232" fill="{pal["accent"]}" opacity="0.1"/>
      {halo(400, 128, 86, pal["accent"], 0.44, 0.15)}
      <path d="M 358 106 L 442 106 L 426 164 Q 400 184 374 164 Z" fill="{pal["accent"]}"/>
      <path d="M 358 118 Q 332 118 338 144 Q 344 158 368 156" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 442 118 Q 468 118 462 144 Q 456 158 432 156" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <rect x="392" y="176" width="16" height="34" fill="{pal["cream"]}"/>
      <rect x="364" y="210" width="72" height="22" rx="4" fill="{pal["cream"]}"/>
      <!-- Foundation tiles underneath (consistent posts) -->
      {"".join(tiles)}
      <!-- Magnifying arc linking base tiles upward -->
      <path d="M 140 264 Q 400 246 660 264" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.65"/>
      {star4(328, 82, 11, pal["cream"])}
      {star4(474, 88, 9, pal["accent"])}
    ''')


def _s195_05(pal: dict) -> str:
    """Two daily tracks: railway switch leading down or up."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- Entry shared rail from left -->
      <line x1="58" y1="228" x2="296" y2="228" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Diverging switch lever node -->
      {halo(296, 228, 42, pal["accent"], 0.55, 0.2)}
      <circle cx="296" cy="228" r="14" fill="{pal["accent"]}"/>
      <circle cx="296" cy="228" r="5" fill="{pal["cream"]}"/>
      <!-- Upper golden ascending track -->
      <path d="M 296 228 Q 420 228 504 148 T 710 104" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Sleepers on upper track -->
      <line x1="364" y1="202" x2="378" y2="222" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <line x1="434" y1="168" x2="448" y2="188" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <line x1="520" y1="126" x2="528" y2="148" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <!-- Glowing rising sun & stairs at upper end -->
      <g transform="translate(658, 92)">
        <circle cx="24" cy="0" r="32" fill="{pal["accent"]}" opacity="0.22"/>
        <circle cx="24" cy="0" r="18" fill="{pal["accent"]}"/>
        <path d="M -28 54 L -8 54 L -8 40 L 12 40 L 12 26 L 32 26" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Lower muted descending track -->
      <path d="M 296 228 Q 420 228 504 300 T 706 340" fill="none" stroke="{pal["muted"]}" stroke-width="6.5" stroke-linecap="round" opacity="0.72"/>
      <!-- Sweet cup & couch icon at lower end -->
      <g transform="translate(636, 294)" opacity="0.72">
        <rect x="0" y="18" width="66" height="32" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="10" y="6" width="46" height="16" rx="5" fill="{pal["muted"]}" opacity="0.55"/>
        <rect x="-12" y="24" width="16" height="26" rx="4" fill="{pal["muted"]}"/>
        <rect x="62" y="24" width="16" height="26" rx="4" fill="{pal["muted"]}"/>
      </g>
    ''')


def _s195_06(pal: dict) -> str:
    """Philosophy drives attitudes: shared 30-min clock wedge, two opposing uses."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Center minimalist clock with glowing half-hour wedge -->
      <circle cx="400" cy="212" r="96" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <path d="M 400 212 L 400 124 A 88 88 0 0 1 400 300 Z" fill="{pal["accent"]}" opacity="0.82"/>
      <circle cx="400" cy="212" r="8" fill="{pal["cream"]}"/>
      <!-- Left branch: passive phone scroll -->
      <line x1="292" y1="212" x2="218" y2="212" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <g transform="translate(96, 134)" opacity="0.65">
        <rect x="0" y="0" width="96" height="156" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <line x1="20" y1="36" x2="76" y2="36" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="20" y1="62" x2="64" y2="62" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="20" y1="88" x2="72" y2="88" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="20" y1="114" x2="54" y2="114" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Right branch: open draft notebook + glowing pen -->
      <line x1="508" y1="212" x2="564" y2="212" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <polygon points="576,212 558,202 558,222" fill="{pal["accent"]}"/>
      <g transform="translate(588, 128)">
        {halo(64, 84, 88, pal["accent"], 0.38, 0.14)}
        <rect x="0" y="0" width="128" height="168" rx="10" fill="{pal["cream"]}"/>
        <rect x="20" y="28" width="88" height="12" rx="4" fill="{pal["accent"]}"/>
        <rect x="20" y="54" width="88" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
        <rect x="20" y="74" width="76" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
        <rect x="20" y="94" width="88" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
        <rect x="20" y="114" width="64" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
        <!-- Angled pen writing -->
        <g transform="translate(88, 126) rotate(-42)">
          <polygon points="0,0 16,-7 16,7" fill="{pal["shadow"]}"/>
          <rect x="16" y="-7" width="68" height="14" rx="3" fill="{pal["accent"]}"/>
        </g>
      </g>
    ''')


def _s195_07(pal: dict) -> str:
    """Ally with time: parent & teen clearing evening table beneath warm lamp bridge."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Hanging warm kitchen lamp cone -->
      <line x1="400" y1="34" x2="400" y2="86" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6"/>
      <path d="M 358 112 Q 400 72 442 112 Z" fill="{pal["accent"]}"/>
      <polygon points="358,112 442,112 586,296 214,296" fill="{pal["accent"]}" opacity="0.09"/>
      <!-- Shared dining table -->
      <rect x="164" y="294" width="472" height="16" rx="6" fill="{pal["cream"]}" opacity="0.9"/>
      <rect x="204" y="310" width="16" height="58" fill="{pal["shadow"]}"/>
      <rect x="580" y="310" width="16" height="58" fill="{pal["shadow"]}"/>
      <!-- Stacked plates being cleared at center -->
      <ellipse cx="400" cy="288" rx="44" ry="8" fill="{pal["cream"]}"/>
      <ellipse cx="400" cy="278" rx="42" ry="8" fill="{pal["accent_soft"]}"/>
      <ellipse cx="400" cy="268" rx="38" ry="8" fill="{pal["cream"]}"/>
      <!-- Parent and teen silhouettes -->
      {figure(226, 152, pal["cream"], 0.88)}
      {figure(574, 168, pal["accent"], 0.78)}
      <!-- Golden connection bridge arch above table -->
      <path d="M 256 156 Q 400 84 544 170" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 8"/>
      {halo(400, 134, 34, pal["accent"], 0.5, 0.2)}
      <circle cx="400" cy="134" r="9" fill="{pal["accent"]}"/>
    ''')


# ==============================================================================
# Book 196 — Stephen Guise (Elastic Habits)
# ==============================================================================


def _s196_01(pal: dict) -> str:
    """Three levels every day: mini, plus, elite connected by elastic ribbon."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Elastic flowing wave connecting the three tiers -->
      <path d="M 104 316 Q 210 282 280 264 T 460 198 T 650 118" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Tier 1: Mini (short block + calm dot) -->
      <rect x="116" y="294" width="132" height="78" rx="12" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="3"/>
      <circle cx="182" cy="260" r="16" fill="{pal["soft"]}"/>
      <!-- Tier 2: Plus (medium block + bright dot) -->
      <rect x="334" y="226" width="132" height="146" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="400" cy="192" r="20" fill="{pal["cream"]}"/>
      <!-- Tier 3: Elite (tallest block + glowing star) -->
      {halo(618, 114, 72, pal["accent"], 0.45, 0.16)}
      <rect x="552" y="150" width="132" height="222" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      {star4(618, 114, 28, pal["accent"])}
      <!-- Checkmarks on all three tiers confirming each counts -->
      {checkmark(182, 332, 16, pal["accent"], pal["cream"])}
      {checkmark(400, 296, 18, pal["accent"], pal["cream"])}
      {checkmark(618, 256, 20, pal["accent"], pal["cream"])}
    ''')


def _s196_02(pal: dict) -> str:
    """Elasticity beats rigidity: rigid snapped bar vs flexible arch over travel."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, shade_left=True, y0=46, y1=404)}
      <!-- LEFT: Rigid glass rod snapping in half under suitcase weight -->
      <g transform="translate(88, 112)">
        <!-- Suitcase pressing down -->
        <rect x="64" y="24" width="96" height="66" rx="10" fill="{pal["muted"]}" opacity="0.72"/>
        <path d="M 94 24 L 94 12 Q 94 4 104 4 L 120 4 Q 130 4 130 12 L 130 24" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
        <!-- Snapped bar halves -->
        <polygon points="8,148 104,174 96,192 2,166" fill="{pal["soft"]}" opacity="0.75"/>
        <polygon points="122,174 218,148 224,166 130,192" fill="{pal["soft"]}" opacity="0.75"/>
        <!-- Fracture sparks -->
        <line x1="112" y1="126" x2="112" y2="152" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
        <line x1="94" y1="138" x2="104" y2="152" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
        <line x1="130" y1="138" x2="120" y2="152" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
      </g>
      <!-- RIGHT: Flexible golden arch bending gracefully over hotel icons -->
      {halo(600, 198, 118, pal["accent"], 0.36, 0.12)}
      <path d="M 468 292 Q 600 106 732 292" fill="none" stroke="{pal["accent"]}" stroke-width="11" stroke-linecap="round"/>
      <!-- Small elastic habit icons nestled calmly underneath arch -->
      <circle cx="534" cy="296" r="22" fill="{pal["cream"]}"/>
      <ellipse cx="534" cy="296" rx="14" ry="8" fill="{pal["accent"]}"/>
      <rect x="582" y="274" width="38" height="48" rx="6" fill="{pal["cream"]}"/>
      <line x1="590" y1="290" x2="612" y2="290" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="590" y1="302" x2="606" y2="302" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.5"/>
      <circle cx="668" cy="296" r="18" fill="{pal["accent_soft"]}"/>
      {checkmark(600, 146, 20, pal["accent"], pal["cream"])}
    ''')


def _s196_03(pal: dict) -> str:
    """Pick the level by energy: vertical battery dial linked to piano keyboard tiers."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Left vertical energy battery gauge -->
      <g transform="translate(106, 98)">
        <rect x="28" y="-14" width="44" height="16" rx="4" fill="{pal["cream"]}"/>
        <rect x="0" y="2" width="100" height="252" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- 3 energy bars -->
        <rect x="16" y="182" width="68" height="54" rx="8" fill="{pal["soft"]}"/>
        <rect x="16" y="114" width="68" height="54" rx="8" fill="{pal["accent_soft"]}"/>
        <rect x="16" y="26" width="68" height="72" rx="8" fill="{pal["accent"]}"/>
      </g>
      <!-- Dotted linkage lines to 3 piano tiers -->
      <line x1="216" y1="158" x2="298" y2="128" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      <line x1="216" y1="238" x2="298" y2="226" stroke="{pal["accent_soft"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      <line x1="216" y1="306" x2="298" y2="322" stroke="{pal["soft"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      <!-- Top elite full piano keyboard -->
      <g transform="translate(310, 88)">
        <rect x="0" y="0" width="388" height="74" rx="8" fill="{pal["cream"]}"/>
        {"".join(f'<rect x="{30 + i * 44}" y="0" width="22" height="44" rx="3" fill="{pal["shadow"]}"/>' for i in range(8))}
        <rect x="-8" y="-6" width="404" height="86" rx="12" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
      </g>
      <!-- Middle plus keyboard -->
      <g transform="translate(310, 190)">
        <rect x="0" y="0" width="256" height="68" rx="8" fill="{pal["cream"]}" opacity="0.9"/>
        {"".join(f'<rect x="{28 + i * 44}" y="0" width="20" height="40" rx="3" fill="{pal["shadow"]}"/>' for i in range(5))}
      </g>
      <!-- Bottom mini scale slice -->
      <g transform="translate(310, 286)">
        <rect x="0" y="0" width="136" height="62" rx="8" fill="{pal["soft"]}"/>
        <rect x="26" y="0" width="18" height="36" rx="3" fill="{pal["shadow"]}"/>
        <rect x="74" y="0" width="18" height="36" rx="3" fill="{pal["shadow"]}"/>
        {checkmark(176, 31, 18, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s196_04(pal: dict) -> str:
    """Lateral backup plan: rain outside window, detour to living room mat."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- LEFT: Rainy outdoor window -->
      <rect x="92" y="84" width="252" height="224" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <line x1="218" y1="84" x2="218" y2="308" stroke="{pal["muted"]}" stroke-width="3" opacity="0.45"/>
      <line x1="92" y1="196" x2="344" y2="196" stroke="{pal["muted"]}" stroke-width="3" opacity="0.45"/>
      <!-- Storm cloud -->
      <path d="M 156 154 Q 146 122 178 122 Q 194 98 228 106 Q 260 100 270 128 Q 294 132 284 156 Z" fill="{pal["muted"]}"/>
      <!-- Diagonal rain streaks -->
      {"".join(f'<line x1="{148 + i * 28}" y1="176" x2="{132 + i * 28}" y2="216" stroke="{pal["soft"]}" stroke-width="3" stroke-linecap="round" opacity="0.72"/>' for i in range(5))}
      {"".join(f'<line x1="{162 + i * 28}" y1="234" x2="{146 + i * 28}" y2="274" stroke="{pal["soft"]}" stroke-width="3" stroke-linecap="round" opacity="0.58"/>' for i in range(4))}
      <!-- Detour golden lateral arrow -->
      <path d="M 358 214 L 442 214" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="458,214 432,196 432,232" fill="{pal["accent"]}"/>
      <!-- RIGHT: Indoor warm exercise mat & dumbbell spark -->
      {halo(592, 232, 108, pal["accent"], 0.36, 0.12)}
      <polygon points="484,328 548,274 712,274 662,328" fill="{pal["accent"]}"/>
      <polygon points="498,322 554,280 698,280 656,322" fill="{pal["cream"]}" opacity="0.2"/>
      <!-- Minimalist kettlebell / dumbbell resting -->
      <circle cx="598" cy="238" r="24" fill="{pal["cream"]}"/>
      <path d="M 580 220 A 20 20 0 0 1 616 220" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      {star4(658, 174, 14, pal["accent"])}
      {checkmark(598, 134, 22, pal["accent"], pal["cream"])}
    ''')


def _s196_05(pal: dict) -> str:
    """Celebrate even the mini level: calendar grid glowing on night of one page."""
    cells = []
    for r in range(3):
        for c in range(5):
            cx = 166 + c * 64
            cy = 138 + r * 58
            is_today = (r == 2 and c == 3)
            if is_today:
                cells.append(f'<rect x="{cx - 22}" y="{cy - 20}" width="44" height="40" rx="8" fill="{pal["accent"]}"/>')
                cells.append(checkmark(cx, cy, 13, pal["accent"], pal["cream"]))
            elif r * 5 + c < 13:
                cells.append(f'<rect x="{cx - 22}" y="{cy - 20}" width="44" height="40" rx="8" fill="{pal["accent_soft"]}" opacity="0.72"/>')
                cells.append(checkmark(cx, cy, 11, pal["accent_soft"], pal["cream"]))
            else:
                cells.append(f'<rect x="{cx - 22}" y="{cy - 20}" width="44" height="40" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Fridge door card hosting streak sheet -->
      <rect x="116" y="72" width="388" height="268" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Sheet header bar -->
      <rect x="148" y="92" width="144" height="12" rx="6" fill="{pal["accent"]}"/>
      {"".join(cells)}
      <!-- Right side: crescent moon + single open page glowing warmly -->
      <g transform="translate(612, 134)">
        <path d="M 18 -34 A 34 34 0 1 0 54 12 A 26 26 0 1 1 18 -34 Z" fill="{pal["cream"]}"/>
      </g>
      {halo(618, 266, 78, pal["accent"], 0.44, 0.16)}
      <g transform="translate(566, 214)">
        <rect x="0" y="0" width="104" height="106" rx="10" fill="{pal["cream"]}"/>
        <line x1="20" y1="30" x2="84" y2="30" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="20" y1="54" x2="72" y2="54" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.4" stroke-linecap="round"/>
        <line x1="20" y1="74" x2="80" y2="74" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.4" stroke-linecap="round"/>
      </g>
      {star4(548, 178, 11, pal["accent"])}
    ''')


def _s196_06(pal: dict) -> str:
    """Defuse all-or-nothing: daunting sheer wall crossed out vs easy stepping stones."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Impossible sheer cliff wall -->
      <g transform="translate(96, 108)" opacity="0.62">
        <rect x="0" y="0" width="128" height="264" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="20" y1="42" x2="108" y2="42" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
        <line x1="20" y1="92" x2="108" y2="92" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
        <line x1="20" y1="142" x2="108" y2="142" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
        <!-- Crossed-out symbol on wall -->
        <circle cx="64" cy="186" r="34" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="40" y1="162" x2="88" y2="210" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Inviting gentle golden staircase rising easily to glowing book -->
      <rect x="336" y="318" width="96" height="54" rx="8" fill="{pal["soft"]}"/>
      <rect x="444" y="264" width="96" height="108" rx="8" fill="{pal["accent_soft"]}"/>
      <rect x="552" y="206" width="118" height="166" rx="8" fill="{pal["accent"]}"/>
      <!-- Ascending arc across steps -->
      <path d="M 384 300 Q 446 238 492 246 Q 558 182 611 182" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <!-- Open book crowning top step -->
      {halo(611, 134, 62, pal["accent"], 0.48, 0.18)}
      <path d="M 564 138 Q 588 122 611 138 Q 634 122 658 138 L 658 176 Q 634 162 611 176 Q 588 162 564 176 Z" fill="{pal["cream"]}"/>
      <line x1="611" y1="138" x2="611" y2="176" stroke="{pal["shadow"]}" stroke-width="3"/>
      {star4(532, 114, 12, pal["cream"])}
    ''')


def _s196_07(pal: dict) -> str:
    """Unbroken yearly streak: vast sketchbook grid of completed glowing day tiles."""
    tiles = []
    for r in range(6):
        for c in range(12):
            tx = 128 + c * 46
            ty = 112 + r * 36
            idx = r * 12 + c
            if idx == 70:
                fill = pal["accent"]
                op = "1"
            elif idx > 70:
                fill = pal["bg_mid"]
                op = "0.6"
            elif (r + c * 3) % 5 == 0:
                fill = pal["accent"]
                op = "0.95"
            elif (r * 2 + c) % 3 == 0:
                fill = pal["accent_soft"]
                op = "0.86"
            else:
                fill = pal["cream"]
                op = "0.65"
            tiles.append(f'<rect x="{tx}" y="{ty}" width="36" height="26" rx="5" fill="{fill}" opacity="{op}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Sketchbook outer spread -->
      <rect x="96" y="76" width="608" height="280" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Center subtle fold line -->
      <line x1="400" y1="76" x2="400" y2="356" stroke="{pal["bg_dark"]}" stroke-width="4" opacity="0.5"/>
      {"".join(tiles)}
      <!-- Active glowing pencil adding the newest tile -->
      {halo(646, 305, 42, pal["accent"], 0.55, 0.22)}
      <g transform="translate(656, 314) rotate(-36)">
        <polygon points="0,0 18,-8 18,8" fill="{pal["cream"]}"/>
        <rect x="18" y="-8" width="82" height="16" fill="{pal["accent"]}"/>
        <rect x="100" y="-8" width="14" height="16" rx="3" fill="{pal["cream"]}"/>
      </g>
    ''')


# ==============================================================================
# Book 197 — Daniel Goleman (Social Intelligence)
# ==============================================================================


def _s197_01(pal: dict) -> str:
    """Silent emotional contagion inside an elevator box."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Elevator frame doors -->
      <rect x="196" y="64" width="408" height="314" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="400" y1="64" x2="400" y2="378" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.18"/>
      <!-- Top floor arrow indicator -->
      <rect x="366" y="84" width="68" height="22" rx="6" fill="{pal["bg_mid"]}"/>
      <polygon points="400,90 390,101 410,101" fill="{pal["accent"]}"/>
      <!-- Left: Tense colleague with muted downward storm aura -->
      {halo(296, 178, 56, pal["accent"], 0.28, 0.14)}
      {figure(296, 166, pal["muted"], 0.92)}
      <!-- Right: Previously bright colleague catching the invisible wave -->
      {figure(504, 166, pal["cream"], 0.92)}
      <!-- Invisible contagion waves bridging head-to-head -->
      <path d="M 332 162 Q 400 138 468 162" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <path d="M 336 184 Q 400 166 464 184" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2.5" stroke-dasharray="5 8" opacity="0.8"/>
      <path d="M 340 206 Q 400 194 460 206" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 8" opacity="0.65"/>
    ''')


def _s197_02(pal: dict) -> str:
    """Low road runs faster than reason: jagged lightning shortcut vs calm high arch."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Left trigger speaker dot -->
      {halo(132, 240, 48, pal["accent"], 0.45, 0.16)}
      <circle cx="132" cy="240" r="18" fill="{pal["accent"]}"/>
      <!-- Right heart/reaction center -->
      <circle cx="648" cy="240" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <path d="M 648 268 C 614 244 612 214 634 208 C 642 206 646 214 648 219 C 650 214 654 206 662 208 C 684 214 682 244 648 268 Z" fill="{pal["accent"]}"/>
      <!-- HIGH ROAD: Calm slow arched dashed path -->
      <path d="M 160 212 Q 400 44 622 192" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="9 9" opacity="0.65"/>
      <circle cx="400" cy="128" r="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="128" r="7" fill="{pal["cream"]}"/>
      <!-- LOW ROAD: Fast jagged lightning bolt straight underneath -->
      <polyline points="168,252 268,284 316,232 424,296 476,228 574,250"
                fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="588,252 562,236 560,266" fill="{pal["accent"]}"/>
    ''')


def _s197_03(pal: dict) -> str:
    """Attunement beats quick fixes: distracted phone checklist vs calm presence rings."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, shade_left=True, y0=46, y1=404)}
      <!-- LEFT: Checklist bars & glowing phone distraction -->
      <g transform="translate(96, 128)" opacity="0.72">
        <rect x="0" y="0" width="94" height="162" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="47" cy="138" r="7" fill="{pal["muted"]}"/>
        <rect x="116" y="16" width="112" height="16" rx="6" fill="{pal["muted"]}"/>
        <rect x="116" y="54" width="92" height="16" rx="6" fill="{pal["muted"]}" opacity="0.7"/>
        <rect x="116" y="92" width="106" height="16" rx="6" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="116" y="130" width="76" height="16" rx="6" fill="{pal["muted"]}" opacity="0.35"/>
      </g>
      <!-- RIGHT: Phone face-down on table + radiant attunement rings -->
      {halo(600, 198, 122, pal["accent"], 0.44, 0.14)}
      <circle cx="600" cy="198" r="68" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.38"/>
      <circle cx="600" cy="198" r="38" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Phone resting flat face-down below -->
      <rect x="546" y="314" width="108" height="16" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Two leaning silhouettes in quiet unison -->
      <circle cx="520" cy="212" r="20" fill="{pal["cream"]}"/>
      <circle cx="680" cy="212" r="20" fill="{pal["cream"]}"/>
      <path d="M 544 218 Q 600 186 656 218" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.6"/>
    ''')


def _s197_04(pal: dict) -> str:
    """Toxic relationships weigh on body vs calm sleep returning after change."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, shade_left=True, y0=46, y1=404)}
      <!-- LEFT: Jagged unpredictable pressure bolts striking down over restless bed -->
      <polyline points="168,84 196,128 164,142 204,198" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="262,92 242,138 272,150 234,200" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Bed silhouette with restless waves -->
      <rect x="92" y="294" width="224" height="22" rx="6" fill="{pal["muted"]}" opacity="0.6"/>
      <rect x="92" y="256" width="16" height="60" rx="4" fill="{pal["muted"]}"/>
      <path d="M 122 284 Q 168 258 214 284 T 302 284" fill="none" stroke="{pal["soft"]}" stroke-width="4" opacity="0.72"/>
      <!-- RIGHT: Calm glowing crescent moon & serene horizontal sleep waves -->
      {halo(600, 168, 92, pal["accent"], 0.36, 0.14)}
      <path d="M 596 112 A 48 48 0 1 0 648 182 A 38 38 0 1 1 596 112 Z" fill="{pal["cream"]}"/>
      <rect x="492" y="294" width="224" height="22" rx="6" fill="{pal["accent_soft"]}"/>
      <rect x="492" y="256" width="16" height="60" rx="4" fill="{pal["cream"]}"/>
      <path d="M 520 278 Q 604 252 688 278" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      {star4(524, 128, 11, pal["accent"])}
      {star4(686, 146, 9, pal["cream"])}
    ''')


def _s197_05(pal: dict) -> str:
    """Synchrony at two café tables: out-of-sync vs mirrored coffee cups."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, shade_left=True, y0=46, y1=404)}
      <!-- LEFT: Misaligned table & diverging gaze arrows -->
      <rect x="112" y="258" width="176" height="14" rx="6" fill="{pal["muted"]}" opacity="0.72"/>
      <rect x="192" y="272" width="16" height="100" fill="{pal["shadow"]}"/>
      {figure(124, 164, pal["muted"], 0.65)}
      {figure(276, 184, pal["soft"], 0.65)}
      <!-- Diverging arrows -->
      <line x1="120" y1="126" x2="78" y2="96" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="280" y1="126" x2="322" y2="96" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- RIGHT: Mirrored warm cups rising in rhythm -->
      {halo(600, 184, 116, pal["accent"], 0.4, 0.14)}
      <rect x="512" y="268" width="176" height="14" rx="6" fill="{pal["cream"]}"/>
      <rect x="592" y="282" width="16" height="90" fill="{pal["shadow"]}"/>
      <!-- Two mirrored cups lifted together -->
      <g transform="translate(534, 174) rotate(-14)">
        <rect x="0" y="0" width="44" height="50" rx="10" fill="{pal["cream"]}"/>
        <path d="M 44 10 Q 58 10 58 24 Q 58 38 44 38" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
      </g>
      <g transform="translate(624, 162) rotate(14)">
        <rect x="0" y="0" width="44" height="50" rx="10" fill="{pal["accent"]}"/>
        <path d="M 0 10 Q -14 10 -14 24 Q -14 38 0 38" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      </g>
      <!-- Synchronized harmonic wave linking both -->
      <path d="M 552 126 Q 600 94 648 126" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      {star4(600, 96, 12, pal["cream"])}
    ''')


def _s197_06(pal: dict) -> str:
    """Emotional climate flows from the leader outward radially."""
    satellites = [(216, 128), (584, 128), (168, 258), (632, 258), (288, 344), (512, 344)]
    lines = "".join(
        f'<line x1="400" y1="224" x2="{sx}" y2="{sy}" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="5 7" opacity="0.58"/>'
        for sx, sy in satellites
    )
    dots = "".join(
        f'<circle cx="{sx}" cy="{sy}" r="22" fill="{pal["cream"]}" opacity="0.92"/>'
        f'<circle cx="{sx}" cy="{sy}" r="9" fill="{pal["accent"]}"/>'
        for sx, sy in satellites
    )
    return wrap_svg(f'''
      <!-- Calm concentric broadcast waves radiating from leader -->
      <circle cx="400" cy="224" r="184" fill="none" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.28"/>
      <circle cx="400" cy="224" r="134" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.38"/>
      <circle cx="400" cy="224" r="88" fill="{pal["accent"]}" opacity="0.16"/>
      {lines}
      <!-- Satellite team members aligned -->
      {dots}
      <!-- Central leader orb/halo -->
      <circle cx="400" cy="224" r="46" fill="{pal["accent"]}"/>
      <circle cx="400" cy="224" r="20" fill="{pal["cream"]}"/>
    ''')


def _s197_07(pal: dict) -> str:
    """Healthy empathy turns into care: picking up spilled oranges on sidewalk."""
    return wrap_svg(f'''
      {floor_band(pal, 358)}
      <!-- Curb line -->
      <rect x="0" y="346" width="800" height="12" fill="{pal["soft"]}" opacity="0.35"/>
      <!-- Dim passerby walking away on far left -->
      {figure(124, 152, pal["muted"], 0.78, 0.55)}
      <!-- Spilled grocery bag tipped open -->
      <polygon points="316,282 406,258 424,334 334,352" fill="{pal["cream"]}" opacity="0.9"/>
      <path d="M 332 278 Q 368 242 396 262" fill="none" stroke="{pal["shadow"]}" stroke-width="4"/>
      <!-- Bright round oranges rolling across sidewalk -->
      <circle cx="456" cy="336" r="16" fill="{pal["accent"]}"/>
      <circle cx="498" cy="342" r="14" fill="{pal["accent_soft"]}"/>
      <circle cx="536" cy="328" r="17" fill="{pal["accent"]}"/>
      <circle cx="430" cy="306" r="15" fill="{pal["accent"]}"/>
      <!-- Radiant helper halo & gentle arc scooping orange back toward bag -->
      {halo(576, 224, 86, pal["accent"], 0.42, 0.14)}
      <circle cx="596" cy="186" r="22" fill="{pal["cream"]}"/>
      <path d="M 556 262 Q 586 218 624 236 L 636 334 L 584 334 Z" fill="{pal["cream"]}"/>
      <!-- Helping curved dotted arrow lifting orange to bag -->
      <path d="M 536 306 Q 484 226 424 274" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <polygon points="416,282 436,280 426,262" fill="{pal["accent"]}"/>
      {star4(492, 212, 11, pal["cream"])}
    ''')


# ==============================================================================
# Book 198 — Philip Zimbardo (The Lucifer Effect)
# ==============================================================================


def _s198_01(pal: dict) -> str:
    """Don't just inspect the apple — inspect the barrel/basket casting prison bars."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Slatted wooden barrel/basket silhouette casting dark shadows -->
      <path d="M 244 196 L 556 196 L 516 376 L 284 376 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <line x1="258" y1="254" x2="542" y2="254" stroke="{pal["muted"]}" stroke-width="5"/>
      <line x1="272" y1="316" x2="528" y2="316" stroke="{pal["muted"]}" stroke-width="5"/>
      <!-- Vertical prison-bar slats inside -->
      {"".join(f'<line x1="{304 + i * 38}" y1="196" x2="{312 + i * 34}" y2="376" stroke="{pal["bg_dark"]}" stroke-width="6" opacity="0.55"/>' for i in range(6))}
      <!-- Apples sitting across rim of basket -->
      <circle cx="332" cy="186" r="28" fill="{pal["cream"]}" opacity="0.9"/>
      <circle cx="468" cy="186" r="28" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Spotlighted changed apple in center -->
      {halo(400, 168, 72, pal["accent"], 0.45, 0.18)}
      <circle cx="400" cy="168" r="34" fill="{pal["accent"]}"/>
      <path d="M 400 134 Q 406 112 422 110" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Subtle radiating dark context brackets framing the whole basket -->
      <path d="M 196 154 L 166 154 L 166 376 L 196 376" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.55"/>
      <path d="M 604 154 L 634 154 L 634 376 L 604 376" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.55"/>
    ''')


def _s198_02(pal: dict) -> str:
    """Anonymity dissolves inner brakes: open daytime wave vs masked monitor spikes."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      {split_divider(pal, 400, shade_left=False, y0=46, y1=404)}
      <!-- LEFT: Calm open daytime figure -->
      {halo(200, 196, 86, pal["cream"], 0.28, 0.1)}
      {figure(200, 152, pal["cream"], 0.88)}
      <path d="M 244 148 Q 272 132 288 152" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
      <!-- RIGHT: Shadowed figure hidden behind blank glowing mask screen emitting spikes -->
      <rect x="478" y="122" width="244" height="172" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Blank mask silhouette centered inside screen -->
      <ellipse cx="600" cy="208" rx="44" ry="56" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="572" y="194" width="20" height="8" rx="4" fill="{pal["accent"]}"/>
      <rect x="608" y="194" width="20" height="8" rx="4" fill="{pal["accent"]}"/>
      <!-- Sharp jagged hostile spikes radiating out -->
      <polygon points="722,162 762,146 734,192" fill="{pal["accent"]}"/>
      <polygon points="722,222 768,236 728,256" fill="{pal["accent"]}"/>
      <polygon points="502,122 482,82 528,112" fill="{pal["accent_soft"]}"/>
      <polygon points="694,122 718,84 672,114" fill="{pal["accent_soft"]}"/>
    ''')


def _s198_03(pal: dict) -> str:
    """Slippery slope of small compromises: tiny tilted domino triggering giant stack."""
    rects = [
        (118, 286, 18, 56, 8, pal["cream"]),
        (184, 266, 26, 82, 16, pal["soft"]),
        (274, 232, 36, 122, 22, pal["accent_soft"]),
        (392, 186, 48, 174, 28, pal["accent"]),
        (542, 124, 64, 240, 34, pal["accent"]),
    ]
    dominoes = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" transform="rotate({ang} {x + w / 2:.1f} {y + h:.1f})" fill="{col}"/>'
        for x, y, w, h, ang, col in rects
    )
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Subtle upward arc showing escalation -->
      <path d="M 110 264 Q 340 164 608 98" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 8" opacity="0.28"/>
      {halo(126, 314, 34, pal["cream"], 0.35, 0.14)}
      {dominoes}
      <!-- Impact dust lines at bottom right -->
      <line x1="690" y1="358" x2="736" y2="336" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="704" y1="364" x2="752" y2="358" stroke="{pal["accent_soft"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s198_04(pal: dict) -> str:
    """Asch conformity lines: obvious matching bar ignored while crowd points wrong."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Left reference card -->
      <rect x="92" y="96" width="144" height="224" rx="12" fill="{pal["cream"]}"/>
      <rect x="156" y="138" width="16" height="142" rx="4" fill="{pal["shadow"]}"/>
      <!-- Right comparison card with 3 bars (middle matches reference exactly) -->
      <rect x="292" y="96" width="388" height="224" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Short bar -->
      <rect x="358" y="200" width="16" height="80" rx="4" fill="{pal["muted"]}"/>
      <!-- Exact matching bar highlighted with faint dashed guide -->
      <line x1="172" y1="138" x2="494" y2="138" stroke="{pal["accent"]}" stroke-width="1.8" stroke-dasharray="6 7" opacity="0.55"/>
      <rect x="478" y="138" width="16" height="142" rx="4" fill="{pal["accent"]}"/>
      <!-- Long bar -->
      <rect x="598" y="112" width="16" height="168" rx="4" fill="{pal["muted"]}"/>
      <!-- Group of muted pointers all pointing toward the wrong long bar -->
      {"".join(f'<line x1="{520 + i * 32}" y1="358" x2="604" y2="294" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>' for i in range(4))}
      {halo(486, 138, 28, pal["accent"], 0.6, 0.22)}
    ''')


def _s198_05(pal: dict) -> str:
    """Milgram obedience: authority shadow behind console dial separated by wall."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall dividing wall -->
      <rect x="498" y="54" width="24" height="322" fill="{pal["muted"]}" opacity="0.65"/>
      <!-- Faint distant figure behind wall -->
      {figure(636, 166, pal["soft"], 0.85, 0.55)}
      <!-- Left console panel of escalating switches -->
      <rect x="132" y="218" width="276" height="158" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {"".join(f'<rect x="{156 + i * 42}" y="256" width="22" height="62" rx="4" fill="{pal["accent"] if i >= 4 else pal["muted"]}"/>' for i in range(6))}
      <!-- Glowing voltage dial arc on top of console -->
      <path d="M 192 204 A 78 78 0 0 1 348 204" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="270" y1="204" x2="328" y2="152" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="270" cy="204" r="9" fill="{pal["cream"]}"/>
      <!-- Towering authority silhouette behind seated operator -->
      {figure(200, 86, pal["cream"], 0.96, 0.34)}
    ''')


def _s198_06(pal: dict) -> str:
    """Bystander effect broken by one person pointing directly at a specific helper."""
    ring = [
        (256, 128), (400, 96), (544, 128),
        (196, 236), (604, 236),
        (264, 344), (536, 344),
    ]
    bystanders = "".join(
        f'<circle cx="{bx}" cy="{by}" r="22" fill="{pal["muted"]}" opacity="0.52"/>'
        for bx, by in ring
    )
    return wrap_svg(f'''
      <!-- Frozen crowd circle -->
      <circle cx="400" cy="228" r="144" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 10" opacity="0.35"/>
      {bystanders}
      <!-- Fallen person at center -->
      <ellipse cx="400" cy="236" rx="34" ry="18" fill="{pal["soft"]}"/>
      <circle cx="362" cy="228" r="12" fill="{pal["soft"]}"/>
      <!-- One active hero stepping in (accent halo) pointing clearly at one chosen helper -->
      {halo(536, 344, 48, pal["accent"], 0.55, 0.22)}
      <circle cx="536" cy="344" r="24" fill="{pal["accent"]}"/>
      <!-- Clear directed beam pointing at chosen individual -->
      <line x1="518" y1="322" x2="224" y2="244" stroke="{pal["accent"]}" stroke-width="5.5" stroke-linecap="round"/>
      <polygon points="210,240 236,232 230,260" fill="{pal["accent"]}"/>
      <!-- Chosen bystander wakes up brightly -->
      {halo(196, 236, 40, pal["cream"], 0.5, 0.2)}
      <circle cx="196" cy="236" r="24" fill="{pal["cream"]}"/>
    ''')


def _s198_07(pal: dict) -> str:
    """Kindness as habit: cafeteria tray sliding over to sit beside isolated student."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Top-down cafeteria table -->
      <rect x="86" y="114" width="628" height="222" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Distant teasing cluster of muted trays on far left -->
      <g opacity="0.45">
        <rect x="122" y="148" width="66" height="44" rx="8" fill="{pal["muted"]}"/>
        <rect x="122" y="254" width="66" height="44" rx="8" fill="{pal["muted"]}"/>
        <rect x="206" y="198" width="66" height="44" rx="8" fill="{pal["muted"]}"/>
      </g>
      <!-- Isolated tray at far right -->
      <rect x="580" y="194" width="96" height="66" rx="10" fill="{pal["cream"]}" opacity="0.88"/>
      <circle cx="628" cy="227" r="14" fill="{pal["accent"]}"/>
      <!-- Warm ally tray sliding in smoothly beside it -->
      {halo(476, 227, 86, pal["accent"], 0.44, 0.16)}
      <line x1="354" y1="227" x2="404" y2="227" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 7"/>
      <rect x="424" y="194" width="96" height="66" rx="10" fill="{pal["accent"]}"/>
      <circle cx="472" cy="227" r="14" fill="{pal["cream"]}"/>
      <!-- Warm connecting glow between both trays -->
      <path d="M 520 227 L 580 227" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      {star4(550, 174, 14, pal["cream"])}
    ''')


# ==============================================================================
# Book 199 — Sendhil Mullainathan & Eldar Shafir (Scarcity)
# ==============================================================================


def _s199_01(pal: dict) -> str:
    """Tunneling: urgent task lit brightly inside beam, forgotten things dimmed outside."""
    return wrap_svg(f'''
      <!-- Outer dark tunnel walls converging inward -->
      <polygon points="0,0 800,0 472,226 328,226" fill="{pal["shadow"]}" opacity="0.72"/>
      <polygon points="0,450 800,450 472,226 328,226" fill="{pal["shadow"]}" opacity="0.72"/>
      <polygon points="0,0 328,226 0,450" fill="{pal["shadow"]}" opacity="0.82"/>
      <polygon points="800,0 472,226 800,450" fill="{pal["shadow"]}" opacity="0.82"/>
      <!-- Bright focused beam at center vanishing point -->
      {halo(400, 226, 98, pal["accent"], 0.55, 0.2)}
      <circle cx="400" cy="226" r="52" fill="{pal["cream"]}"/>
      <line x1="400" y1="226" x2="400" y2="190" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="400" y1="226" x2="426" y2="238" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Dim forgotten envelope, heart & calendar outside tunnel beam -->
      <g opacity="0.34">
        <rect x="86" y="138" width="76" height="50" rx="6" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <polyline points="86,138 124,166 162,138" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="634" y="128" width="68" height="68" rx="10" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="634" y1="152" x2="702" y2="152" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M 142 332 C 118 314 118 292 134 288 C 140 287 142 293 142 297 C 142 293 144 287 150 288 C 166 292 166 314 142 332 Z" fill="{pal["cream"]}"/>
        <circle cx="672" cy="316" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
    ''')


def _s199_02(pal: dict) -> str:
    """Bandwidth tax: before harvest (low clarity gauge) vs after harvest (full clarity)."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, shade_left=True, y0=46, y1=404)}
      <!-- LEFT: Bare dry ground & heavy cloud weighing on low gauge -->
      <rect x="132" y="96" width="136" height="54" rx="26" fill="{pal["muted"]}" opacity="0.6"/>
      <line x1="200" y1="156" x2="200" y2="196" stroke="{pal["muted"]}" stroke-width="4"/>
      <polygon points="200,208 184,186 216,186" fill="{pal["muted"]}"/>
      <!-- Low cognitive clarity bar -->
      <rect x="108" y="242" width="184" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="116" y="250" width="52" height="28" rx="6" fill="{pal["muted"]}"/>
      <!-- RIGHT: Golden wheat harvest sheaves & bright full clarity gauge -->
      {halo(600, 146, 86, pal["accent"], 0.42, 0.14)}
      <path d="M 556 210 Q 564 128 600 96 Q 636 128 644 210" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 526 212 Q 544 148 576 128" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 674 212 Q 656 148 624 128" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Full cognitive clarity bar -->
      <rect x="508" y="242" width="184" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="516" y="250" width="168" height="28" rx="6" fill="{pal["accent"]}"/>
      {star4(600, 86, 12, pal["cream"])}
    ''')


def _s199_03(pal: dict) -> str:
    """Slack isn't waste: bursting suitcase vs neat suitcase with room for souvenir."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, shade_left=True, y0=46, y1=404)}
      <!-- LEFT: Overstuffed bulging suitcase popping seams -->
      <g transform="translate(104, 152)" opacity="0.72">
        <path d="M 56 0 L 56 -16 Q 56 -24 66 -24 L 118 -24 Q 128 -24 128 -16 L 128 0" fill="none" stroke="{pal["muted"]}" stroke-width="6"/>
        <path d="M -8 12 Q 92 -28 192 12 L 198 158 Q 92 184 -14 158 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Tight bulging strap -->
        <rect x="46" y="0" width="16" height="168" fill="{pal["muted"]}"/>
        <rect x="122" y="0" width="16" height="168" fill="{pal["muted"]}"/>
        <!-- Rejected souvenir floating outside -->
        <rect x="148" y="-56" width="38" height="38" rx="6" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="4 4"/>
      </g>
      <!-- RIGHT: Calm structured suitcase with glowing slack pocket holding gift -->
      <g transform="translate(504, 152)">
        <path d="M 56 0 L 56 -16 Q 56 -24 66 -24 L 118 -24 Q 128 -24 128 -16 L 128 0" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
        <rect x="0" y="0" width="184" height="160" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Packed lower blocks -->
        <rect x="18" y="88" width="148" height="54" rx="8" fill="{pal["soft"]}" opacity="0.78"/>
        <!-- Open glowing slack zone at top -->
        <rect x="18" y="18" width="148" height="56" rx="8" fill="{pal["accent"]}" opacity="0.16" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
        <!-- Gift dropping cleanly inside -->
        {halo(92, 46, 36, pal["accent"], 0.45, 0.2)}
        <rect x="70" y="26" width="44" height="40" rx="6" fill="{pal["accent"]}"/>
        <line x1="92" y1="26" x2="92" y2="66" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
    ''')


def _s199_04(pal: dict) -> str:
    """Scarcity juggling trap: plugging one small leak widens into rings around tipping pillar."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Widening chaotic juggling rings -->
      <circle cx="316" cy="236" r="146" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.45"/>
      <circle cx="316" cy="236" r="98" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-dasharray="7 6" opacity="0.7"/>
      <circle cx="316" cy="236" r="52" fill="{pal["accent"]}" opacity="0.22"/>
      <!-- Spinning urgent balls trapped in vortex -->
      <circle cx="218" cy="184" r="16" fill="{pal["accent"]}"/>
      <circle cx="404" cy="168" r="18" fill="{pal["cream"]}"/>
      <circle cx="364" cy="320" r="14" fill="{pal["accent_soft"]}"/>
      <!-- Exhausted center dot -->
      <circle cx="316" cy="236" r="20" fill="{pal["accent"]}"/>
      <!-- Main important tall pillar quietly tipping over on the right -->
      <g transform="translate(612, 368) rotate(18)">
        <rect x="-32" y="-268" width="64" height="268" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="-18" y="-242" width="36" height="18" rx="4" fill="{pal["muted"]}"/>
        <rect x="-18" y="-210" width="36" height="12" rx="4" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
    ''')


def _s199_05(pal: dict) -> str:
    """Build good choices on calm days: automatic pipe filling vault & checklist."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Calm sun orb feeding top reservoir -->
      {halo(180, 128, 62, pal["accent"], 0.4, 0.14)}
      <circle cx="180" cy="128" r="26" fill="{pal["accent"]}"/>
      <!-- Horizontal automated pipe carrying steady golden droplets -->
      <rect x="218" y="182" width="346" height="24" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="272" cy="194" r="7" fill="{pal["accent"]}"/>
      <circle cx="348" cy="194" r="7" fill="{pal["accent"]}"/>
      <circle cx="424" cy="194" r="7" fill="{pal["accent"]}"/>
      <circle cx="500" cy="194" r="7" fill="{pal["accent"]}"/>
      <!-- Small gear driving automation -->
      {gear(180, 232, 38, 28, 8, pal["accent_soft"], pal["bg_dark"], pal["cream"])}
      <!-- Shielded automatic savings vault receiving steady flow on right -->
      {jar(574, 178, 126, 176, pal["cream"], pal["shadow"], glow=True)}
      <rect x="594" y="256" width="86" height="80" rx="10" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Calm shield checkmark hovering above stormy cloud -->
      {checkmark(637, 134, 22, pal["accent"], pal["cream"])}
      <path d="M 326 322 Q 338 292 368 296 Q 388 278 416 294 Q 440 296 436 324 Z" fill="{pal["muted"]}" opacity="0.38"/>
    ''')


def _s199_06(pal: dict) -> str:
    """Overstuffed calendar kills strategic work: jammed tiles vs 2 golden focus blocks."""
    tiles = []
    for c in range(5):
        for r in range(5):
            tx = 128 + c * 110
            ty = 96 + r * 54
            if (c in (1, 3) and r in (1, 2)):
                continue
            tiles.append(f'<rect x="{tx}" y="{ty}" width="96" height="42" rx="7" fill="{pal["muted"]}" opacity="0.38"/>')
            tiles.append(f'<rect x="{tx + 12}" y="{ty + 17}" width="54" height="8" rx="4" fill="{pal["bg_dark"]}" opacity="0.32"/>')
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Subtle weekly calendar frame -->
      <rect x="104" y="72" width="592" height="298" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.92"/>
      {"".join(tiles)}
      <!-- Two serene protected golden focus mornings -->
      {halo(286, 198, 66, pal["accent"], 0.48, 0.16)}
      <rect x="238" y="150" width="96" height="96" rx="12" fill="{pal["accent"]}"/>
      {star4(286, 198, 24, pal["cream"])}
      {halo(506, 198, 66, pal["accent"], 0.48, 0.16)}
      <rect x="458" y="150" width="96" height="96" rx="12" fill="{pal["accent"]}"/>
      {star4(506, 198, 24, pal["cream"])}
    ''')


def _s199_07(pal: dict) -> str:
    """Sudden abundance must be guided: leaky tray vs safe reserve jar + living stream."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, shade_left=True, y0=46, y1=404)}
      <!-- LEFT: Windfall coins pouring straight through open bottom funnel -->
      <circle cx="200" cy="88" r="14" fill="{pal["accent"]}"/>
      <circle cx="176" cy="122" r="11" fill="{pal["cream"]}"/>
      <circle cx="222" cy="128" r="12" fill="{pal["accent_soft"]}"/>
      <polygon points="122,162 278,162 230,236 170,236" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      <line x1="200" y1="246" x2="200" y2="334" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 8"/>
      <circle cx="182" cy="356" r="9" fill="{pal["muted"]}"/>
      <circle cx="218" cy="352" r="10" fill="{pal["muted"]}"/>
      <!-- RIGHT: Guided abundance split cleanly into reserve jar + enjoying wave -->
      <circle cx="584" cy="84" r="16" fill="{pal["accent"]}"/>
      <path d="M 584 106 L 528 166" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 584 106 L 656 166" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Reserve jar -->
      {jar(466, 198, 124, 162, pal["cream"], pal["shadow"], glow=True)}
      <rect x="484" y="268" width="88" height="76" rx="10" fill="{pal["accent"]}"/>
      <!-- Enjoyed gentle arc -->
      {halo(668, 256, 56, pal["accent_soft"], 0.4, 0.16)}
      <circle cx="668" cy="256" r="24" fill="{pal["cream"]}"/>
      {checkmark(668, 256, 16, pal["accent"], pal["cream"])}
    ''')


# ==============================================================================
# Book 200 — Brené Brown (Daring Greatly)
# ==============================================================================


def _s200_01(pal: dict) -> str:
    """The man in the arena: shadowy outer rim critics, bright courage figure center."""
    return wrap_svg(f'''
      <!-- Amphitheater stepped seating arcs -->
      <ellipse cx="400" cy="240" rx="348" ry="164" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.24"/>
      <ellipse cx="400" cy="240" rx="284" ry="132" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.32"/>
      <!-- Shadowed spectator silhouettes high on outer rim -->
      {"".join(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{pal["muted"]}" opacity="0.36"/>' for cx, cy in [(142, 146), (222, 98), (578, 98), (658, 146), (112, 232), (688, 232)])}
      <!-- Sandy spotlight arena floor -->
      <ellipse cx="400" cy="284" rx="196" ry="74" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- Light beam illuminating the figure in the arena -->
      <polygon points="334,34 466,34 552,296 248,296" fill="{pal["accent"]}" opacity="0.1"/>
      {halo(400, 174, 82, pal["accent"], 0.48, 0.18)}
      {figure(400, 144, pal["cream"], 0.92)}
    ''')


def _s200_02(pal: dict) -> str:
    """Guilt corrects vs shame paralyzes: paper plane fix vs tangled dark glass box."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, shade_left=False, y0=46, y1=404)}
      <!-- LEFT: Fast honest correction (paper plane flying cleanly to checkmark) -->
      {halo(284, 154, 58, pal["accent"], 0.45, 0.16)}
      <path d="M 102 276 Q 176 206 246 168" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <polygon points="104,268 176,222 142,292 132,268" fill="{pal["cream"]}"/>
      {checkmark(284, 154, 30, pal["accent"], pal["cream"])}
      <!-- RIGHT: Paralysis (dark glass box filled with tangled self-doubt loops) -->
      <g transform="translate(502, 128)">
        <rect x="0" y="0" width="196" height="196" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <path d="M 42 128 C 22 48 156 32 146 112 C 136 172 48 174 68 88 C 82 32 178 96 122 146"
              fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="98" cy="108" r="14" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
    ''')


def _s200_03(pal: dict) -> str:
    """Perfectionism is armor: cracked dark shield opening to finished glowing webpage."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Finished luminous webpage framed behind cracking shield -->
      <g transform="translate(268, 92)">
        {halo(186, 134, 128, pal["accent"], 0.4, 0.14)}
        <rect x="78" y="0" width="332" height="246" rx="14" fill="{pal["cream"]}"/>
        <rect x="108" y="28" width="184" height="18" rx="6" fill="{pal["accent"]}"/>
        <rect x="108" y="66" width="270" height="84" rx="10" fill="{pal["accent_soft"]}" opacity="0.48"/>
        <rect x="108" y="172" width="124" height="44" rx="8" fill="{pal["shadow"]}" opacity="0.18"/>
        <rect x="254" y="172" width="124" height="44" rx="8" fill="{pal["accent"]}" opacity="0.24"/>
        {checkmark(356, 37, 18, pal["accent"], pal["cream"])}
      </g>
      <!-- Heavy dark armor shield peeled aside to the left with crack spark -->
      <g transform="translate(108, 136)">
        <path d="M 88 0 L 176 34 L 160 148 Q 88 214 88 214 Q 16 148 0 34 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4.5"/>
        <polyline points="88,12 104,76 74,116 96,174" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      {star4(696, 118, 14, pal["accent"])}
      {star4(674, 294, 10, pal["cream"])}
    ''')


def _s200_04(pal: dict) -> str:
    """You can't selectively numb pain without numbing joy: linked volume sliders."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Master horizontal bar linking both sliders mechanically -->
      <rect x="164" y="288" width="472" height="16" rx="8" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- LEFT slider track: Pain / Storm wave muted low -->
      <rect x="220" y="96" width="24" height="236" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <circle cx="232" cy="296" r="24" fill="{pal["muted"]}"/>
      <!-- Faint storm wave icon above left track -->
      <path d="M 152 138 Q 178 112 204 138 T 256 138" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.48"/>
      <!-- RIGHT slider track: Joy / Sun wave dragged down too -->
      <rect x="556" y="96" width="24" height="236" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="568" cy="296" r="24" fill="{pal["accent"]}"/>
      <!-- Dimmed sun ghost high where joy used to be -->
      <circle cx="568" cy="134" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.5"/>
      <!-- Vertical drag-down arrows -->
      <line x1="286" y1="158" x2="286" y2="256" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <line x1="514" y1="158" x2="514" y2="256" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <polygon points="514,270 502,250 526,250" fill="{pal["accent"]}"/>
    ''')


def _s200_05(pal: dict) -> str:
    """Gratitude disarms foreboding joy: peaceful sleeping hills under warm heart halo."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Peaceful crescent moon & starry night sky -->
      <path d="M 164 88 A 34 34 0 1 0 202 136 A 26 26 0 1 1 164 88 Z" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Dissolving faint worry clouds pushed far to sides -->
      <path d="M 604 114 Q 618 86 646 92 Q 674 84 686 112 Z" fill="{pal["muted"]}" opacity="0.28"/>
      <!-- Warm radiant gratitude heart blooming above sleeping beds -->
      {halo(400, 172, 108, pal["accent"], 0.44, 0.16)}
      <path d="M 400 212 C 352 182 348 142 378 134 C 392 130 398 140 400 148 C 402 140 408 130 422 134 C 452 142 448 182 400 212 Z" fill="{pal["accent"]}"/>
      <!-- Two peaceful sleeping silhouettes under curved blanket mound -->
      <path d="M 148 372 Q 264 268 380 372 Z" fill="{pal["soft"]}" opacity="0.82"/>
      <path d="M 396 372 Q 524 256 652 372 Z" fill="{pal["cream"]}" opacity="0.86"/>
      <circle cx="232" cy="306" r="22" fill="{pal["cream"]}"/>
      <circle cx="516" cy="296" r="24" fill="{pal["accent_soft"]}"/>
      {star4(302, 114, 12, pal["cream"])}
      {star4(498, 124, 10, pal["accent"])}
      {star4(400, 82, 14, pal["cream"])}
    ''')


def _s200_06(pal: dict) -> str:
    """The marble jar of trust: jar filling one glowing marble at a time."""
    marbles = [
        (356, 330, pal["accent"]), (394, 334, pal["cream"]), (432, 330, pal["accent_soft"]),
        (372, 300, pal["cream"]), (412, 302, pal["accent"]), (446, 304, pal["cream"]),
        (348, 272, pal["accent_soft"]), (388, 268, pal["accent"]), (428, 270, pal["cream"]),
        (366, 238, pal["cream"]), (408, 238, pal["accent_soft"]),
    ]
    m_svg = "".join(f'<circle cx="{mx}" cy="{my}" r="16" fill="{col}"/>' for mx, my, col in marbles)
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Center glowing marble jar -->
      {jar(320, 144, 160, 218, pal["cream"], pal["shadow"], glow=True)}
      {m_svg}
      <!-- Single new glowing marble dropping in smoothly from above -->
      <path d="M 400 44 L 400 112" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      {halo(400, 86, 40, pal["accent"], 0.55, 0.22)}
      <circle cx="400" cy="86" r="18" fill="{pal["accent"]}"/>
      <circle cx="394" cy="80" r="5" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- One faded broken marble drifting away on left -->
      <circle cx="192" cy="212" r="15" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 5" opacity="0.5"/>
    ''')


def _s200_07(pal: dict) -> str:
    """Take feedback only from those in the arena with you."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left distant spectator bleacher box shooting sarcastic dim spike -->
      <g opacity="0.58">
        <rect x="78" y="88" width="128" height="72" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="142" cy="124" r="18" fill="{pal["muted"]}"/>
        <line x1="218" y1="138" x2="328" y2="188" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 7"/>
      </g>
      <!-- Dotted protective shield deflecting armchair critic -->
      <path d="M 332 146 Q 312 198 332 252" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <!-- Center entrepreneur figure standing tall with storefront emblem -->
      {halo(412, 224, 96, pal["accent"], 0.42, 0.14)}
      {figure(412, 162, pal["cream"], 0.88)}
      <!-- Right peer standing on SAME floor holding helpful golden arrow -->
      {figure(626, 162, pal["accent"], 0.88)}
      <line x1="578" y1="212" x2="478" y2="212" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="462,212 486,196 486,228" fill="{pal["accent"]}"/>
      {star4(528, 178, 12, pal["cream"])}
    ''')


# ==============================================================================
# Book 201 — Bill Perkins (Die With Zero)
# ==============================================================================


def _s201_01(pal: dict) -> str:
    """Memory dividends pay interest for life: backpack blooming into decades of laughter."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Youth travel backpack on left -->
      <g transform="translate(88, 184)">
        <rect x="0" y="18" width="96" height="122" rx="20" fill="{pal["accent"]}"/>
        <path d="M 28 18 L 28 2 Q 28 -10 42 -10 L 54 -10 Q 68 -10 68 2 L 68 18" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
        <rect x="18" y="72" width="60" height="44" rx="10" fill="{pal["cream"]}" opacity="0.9"/>
      </g>
      <!-- Continuous glowing dividend wave compounding across decades -->
      <path d="M 204 244 Q 304 148 404 218 T 612 162" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Glowing ripple nodes along life timeline -->
      <circle cx="312" cy="182" r="14" fill="{pal["accent_soft"]}"/>
      <circle cx="436" cy="212" r="18" fill="{pal["cream"]}"/>
      <circle cx="546" cy="168" r="22" fill="{pal["accent"]}"/>
      <!-- Right: Warm dinner celebration stars & clinking glasses -->
      {halo(656, 154, 78, pal["accent"], 0.45, 0.16)}
      <path d="M 624 134 L 644 134 L 634 166 Z" fill="{pal["cream"]}"/>
      <path d="M 668 134 L 688 134 L 678 166 Z" fill="{pal["accent"]}"/>
      <line x1="634" y1="166" x2="634" y2="196" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="678" y1="166" x2="678" y2="196" stroke="{pal["accent"]}" stroke-width="4"/>
      {star4(656, 108, 14, pal["cream"])}
    ''')


def _s201_02(pal: dict) -> str:
    """Don't die with a full unspent bank account: towering coin pillar vs fading energy arc."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Massive stacked coin tower left-to-right growing too late -->
      {"".join(f'<rect x="{124 + i * 74}" y="{346 - h}" width="54" height="{h}" rx="8" fill="{pal["muted"] if i < 3 else pal["accent"]}"/>' for i, h in enumerate([30, 56, 94, 148, 214, 268]))}
      <!-- Unspent fading energy arc drooping straight down toward end -->
      <path d="M 118 118 Q 344 136 626 334" fill="none" stroke="{pal["cream"]}" stroke-width="5.5" stroke-dasharray="8 8" opacity="0.88"/>
      <circle cx="118" cy="118" r="18" fill="{pal["cream"]}"/>
      <!-- Unvisited mountain/plane ghost silhouette floating high above peak stack -->
      <g opacity="0.45">
        <polygon points="594,96 636,48 678,96" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="662" cy="54" r="10" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
    ''')


def _s201_03(pal: dict) -> str:
    """Health, time, and money rarely peak together: three smooth crossing arcs."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Arc 1: Health descending from high left to low right -->
      <path d="M 96 108 Q 276 118 468 236 T 712 346" fill="none" stroke="{pal["cream"]}" stroke-width="5.5" stroke-linecap="round"/>
      <!-- Arc 2: Money rising gradually from low left to high right -->
      <path d="M 96 346 Q 312 332 496 206 T 712 108" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5.5" stroke-linecap="round"/>
      <!-- Arc 3: Free time U/wave arc -->
      <path d="M 96 172 Q 396 322 712 152" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="8 8" stroke-linecap="round"/>
      <!-- Glowing sweet-spot intersection zone -->
      {halo(432, 214, 72, pal["accent"], 0.48, 0.16)}
      <circle cx="432" cy="214" r="16" fill="{pal["accent"]}"/>
      <!-- Mountain emblem at left youth peak -->
      <polygon points="108,94 128,62 148,94" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Calm ship/horizon crest at right golden peak -->
      <path d="M 656 106 L 704 106 L 694 122 L 666 122 Z" fill="{pal["accent"]}"/>
    ''')


def _s201_04(pal: dict) -> str:
    """Time buckets: closed childhood bucket, open glowing current bucket, future bucket."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Bucket 1: Past childhood bucket SEALED shut -->
      <g transform="translate(106, 206)" opacity="0.52">
        <polygon points="12,0 132,0 116,162 28,162" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Heavy sealed lid -->
        <rect x="0" y="-14" width="144" height="20" rx="6" fill="{pal["muted"]}"/>
        <!-- Padlock emblem -->
        <rect x="56" y="-42" width="32" height="26" rx="5" fill="{pal["muted"]}"/>
        <path d="M 62 -42 A 10 10 0 0 1 82 -42" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- Bucket 2: Current season OPEN & catching glowing memory drops -->
      {halo(400, 224, 108, pal["accent"], 0.44, 0.14)}
      <g transform="translate(328, 206)">
        <polygon points="8,0 136,0 120,162 24,162" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4.5"/>
        <path d="M 28 118 Q 72 96 116 118 L 114 156 L 30 156 Z" fill="{pal["accent"]}" opacity="0.88"/>
        <!-- Golden droplets falling cleanly into open rim -->
        <circle cx="72" cy="-38" r="11" fill="{pal["accent"]}"/>
        <circle cx="54" cy="-76" r="8" fill="{pal["cream"]}"/>
        <circle cx="92" cy="-64" r="9" fill="{pal["accent_soft"]}"/>
      </g>
      <!-- Bucket 3: Future calm season waiting ahead -->
      <g transform="translate(550, 206)" opacity="0.72">
        <polygon points="12,0 132,0 116,162 28,162" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="7 6"/>
      </g>
    ''')


def _s201_05(pal: dict) -> str:
    """Give to kids when money matters: early coin grows big tree vs late chest."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, shade_left=False, y0=46, y1=404)}
      <!-- LEFT: Early moderate seed blossoming into huge radiant canopy -->
      {halo(200, 178, 102, pal["accent"], 0.42, 0.14)}
      <rect x="190" y="218" width="20" height="158" rx="6" fill="{pal["cream"]}"/>
      <circle cx="200" cy="186" r="62" fill="{pal["accent"]}"/>
      <circle cx="154" cy="212" r="36" fill="{pal["accent_soft"]}"/>
      <circle cx="246" cy="212" r="36" fill="{pal["accent_soft"]}"/>
      <circle cx="200" cy="346" r="18" fill="{pal["cream"]}"/>
      <!-- RIGHT: Giant heavy chest arriving beside already-built tall house -->
      <g transform="translate(466, 174)">
        <polygon points="48,0 96,46 0,46" fill="{pal["muted"]}" opacity="0.72"/>
        <rect x="12" y="46" width="72" height="156" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Huge late chest sitting unopen on far right -->
      <g transform="translate(604, 276)">
        <rect x="0" y="18" width="112" height="82" rx="10" fill="{pal["muted"]}" opacity="0.65"/>
        <path d="M 0 18 Q 56 -18 112 18 Z" fill="{pal["soft"]}" opacity="0.65"/>
        <rect x="48" y="40" width="16" height="24" rx="3" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s201_06(pal: dict) -> str:
    """Know when to stop accumulating: dial crossing the enough threshold into free sky."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Large precision gauge arch -->
      <path d="M 156 318 A 244 244 0 0 1 644 318" fill="none" stroke="{pal["shadow"]}" stroke-width="32" stroke-linecap="round"/>
      <path d="M 156 318 A 244 244 0 0 1 516 102" fill="none" stroke="{pal["accent"]}" stroke-width="32" stroke-linecap="round"/>
      <!-- Glowing threshold star marker -->
      {halo(516, 102, 48, pal["accent"], 0.55, 0.22)}
      {star4(516, 102, 22, pal["cream"])}
      <!-- Gauge needle resting cleanly on enough line -->
      <line x1="400" y1="318" x2="504" y2="122" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="400" cy="318" r="22" fill="{pal["cream"]}"/>
      <circle cx="400" cy="318" r="9" fill="{pal["shadow"]}"/>
      <!-- Beyond threshold: calm floating free horizon sun -->
      <circle cx="628" cy="212" r="28" fill="{pal["accent_soft"]}" opacity="0.88"/>
      <path d="M 594 268 Q 628 248 662 268" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
    ''')


def _s201_07(pal: dict) -> str:
    """Prudence vs blind fear: anxious jagged monitor vs calm reserve jar & joyful waves."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, shade_left=True, y0=46, y1=404)}
      <!-- LEFT: Anxiety watching jagged volatile line inside locked cage -->
      <rect x="92" y="106" width="224" height="158" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <polyline points="114,224 148,162 178,236 218,136 254,228 292,188" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linejoin="round"/>
      <!-- Heavy padlock resting on floor -->
      <rect x="176" y="302" width="56" height="44" rx="8" fill="{pal["muted"]}" opacity="0.65"/>
      <path d="M 186 302 A 18 18 0 0 1 222 302" fill="none" stroke="{pal["muted"]}" stroke-width="6"/>
      <!-- RIGHT: Solid reserve jar anchoring peaceful upward yield arcs to sea waves -->
      {jar(464, 198, 108, 156, pal["cream"], pal["shadow"], glow=True)}
      <rect x="480" y="266" width="76" height="72" rx="8" fill="{pal["accent"]}"/>
      <!-- Flowing excess yield stream turning into joyful sea waves & sun -->
      <path d="M 578 268 Q 624 226 672 246" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      {halo(664, 168, 56, pal["accent"], 0.42, 0.14)}
      <circle cx="664" cy="168" r="24" fill="{pal["accent"]}"/>
      <path d="M 604 316 Q 634 294 664 316 T 724 316" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 604 342 Q 634 322 664 342 T 724 342" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


SCENES_BY_BOOK = {
    195: [_s195_01, _s195_02, _s195_03, _s195_04, _s195_05, _s195_06, _s195_07],
    196: [_s196_01, _s196_02, _s196_03, _s196_04, _s196_05, _s196_06, _s196_07],
    197: [_s197_01, _s197_02, _s197_03, _s197_04, _s197_05, _s197_06, _s197_07],
    198: [_s198_01, _s198_02, _s198_03, _s198_04, _s198_05, _s198_06, _s198_07],
    199: [_s199_01, _s199_02, _s199_03, _s199_04, _s199_05, _s199_06, _s199_07],
    200: [_s200_01, _s200_02, _s200_03, _s200_04, _s200_05, _s200_06, _s200_07],
    201: [_s201_01, _s201_02, _s201_03, _s201_04, _s201_05, _s201_06, _s201_07],
}
