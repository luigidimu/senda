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


# ---------------------------------------------------------------------------
# Book 30: The Catalyst (Jonah Berger) — 8 scenes
# ---------------------------------------------------------------------------


def _s030_01(pal: dict) -> str:
    """Boulder held back on a gentle slope by a tiny wedge; remove wedge to roll."""
    return wrap_svg(f'''
      <!-- Gentle downward slope -->
      <polygon points="40,180 760,378 760,416 40,416" fill="{pal["shadow"]}" opacity="0.7"/>
      <line x1="40" y1="180" x2="760" y2="378" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <!-- Dashed roll trajectory ahead -->
      <path d="M 355 215 Q 500 220 658 296" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 8" opacity="0.7"/>
      <polygon points="668,302 646,304 655,283" fill="{pal["accent"]}"/>
      <!-- Massive boulder -->
      {halo(280, 178, 108, pal["cream"], 0.16, 0.06)}
      <circle cx="280" cy="178" r="82" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 226 140 Q 272 112 324 134" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.32" stroke-linecap="round"/>
      <!-- Tiny glowing wedge pulled out -->
      <g transform="translate(362, 266) rotate(16)">
        {halo(18, 0, 38, pal["accent"], 0.5, 0.18)}
        <polygon points="-24,12 24,12 24,-10" fill="{pal["accent"]}"/>
        <line x1="34" y1="2" x2="76" y2="2" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="86,2 68,-8 68,12" fill="{pal["accent"]}"/>
      </g>
      <!-- Faint wasted push lines behind boulder -->
      <g opacity="0.32">
        <line x1="126" y1="168" x2="180" y2="168" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="138" y1="194" x2="186" y2="194" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="116" y1="184" x2="128" y2="168" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Ghost future boulder -->
      <circle cx="672" cy="272" r="48" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
    ''')


def _s030_02(pal: dict) -> str:
    """Reactance: harsh command wall bounced back vs two calm autonomous choices."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Push command hitting defensive shield -->
      <g opacity="0.88">
        <rect x="68" y="154" width="110" height="58" rx="12" fill="{pal["muted"]}" opacity="0.45" stroke="{pal["cream"]}" stroke-width="2"/>
        <line x1="88" y1="183" x2="152" y2="183" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="164,183 144,170 144,196" fill="{pal["cream"]}"/>
        <!-- Shield barrier -->
        <path d="M 276 112 Q 214 184 276 266" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <!-- Rebounding arrows -->
        <line x1="238" y1="158" x2="194" y2="132" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <polygon points="186,127 196,144 205,129" fill="{pal["accent"]}"/>
        <line x1="238" y1="218" x2="194" y2="244" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <polygon points="186,249 205,247 196,232" fill="{pal["accent"]}"/>
        <!-- Figure retreating -->
        {figure(322, 166, pal["muted"], 0.78)}
      </g>
      <!-- RIGHT: Fork offering two calm glowing options -->
      <g>
        {halo(600, 174, 126, pal["accent"], 0.3, 0.1)}
        <!-- Fork path -->
        <path d="M 526 324 L 526 260 Q 526 208 484 182" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.7"/>
        <path d="M 526 260 Q 526 208 618 164" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <!-- Option A: Sunset / before -->
        <circle cx="484" cy="144" r="36" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="484" cy="144" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="484" y1="144" x2="484" y2="134" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round"/>
        <line x1="484" y1="144" x2="493" y2="144" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round"/>
        <!-- Option B: Chosen / checkmark -->
        <circle cx="642" cy="144" r="46" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        {checkmark(642, 144, 24, pal["accent"], pal["cream"])}
        <!-- Small calm house/tidy cube -->
        <rect x="650" y="254" width="66" height="58" rx="8" fill="{pal["cream"]}" opacity="0.88"/>
        <polygon points="642,256 683,222 724,256" fill="{pal["accent"]}"/>
        <rect x="673" y="280" width="20" height="32" rx="3" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s030_03(pal: dict) -> str:
    """Endowment effect: heavy wasted hours of old software tipping the scale."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Balance fulcrum -->
      <polygon points="400,262 362,378 438,378" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Tilted beam -->
      <g transform="rotate(14 400 262)">
        <rect x="128" y="252" width="544" height="18" rx="6" fill="{pal["cream"]}"/>
        <!-- RIGHT (sinking heavy): old clunky box + tall stack of wasted hour blocks -->
        <g transform="translate(592, 252)">
          <!-- Old monitor -->
          <rect x="-56" y="-164" width="112" height="82" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
          <line x1="-30" y1="-130" x2="30" y2="-130" stroke="{pal["muted"]}" stroke-width="4"/>
          <line x1="-30" y1="-112" x2="14" y2="-112" stroke="{pal["muted"]}" stroke-width="4"/>
          <!-- Stack of wasted time blocks -->
          <rect x="-72" y="-76" width="144" height="22" rx="4" fill="{pal["accent"]}" opacity="0.9"/>
          <rect x="-66" y="-50" width="132" height="22" rx="4" fill="{pal["accent"]}" opacity="0.72"/>
          <rect x="-76" y="-24" width="152" height="22" rx="4" fill="{pal["accent"]}" opacity="0.54"/>
        </g>
        <!-- LEFT (rising light): sleek sparkling new card -->
        <g transform="translate(208, 252)">
          {halo(0, -86, 68, pal["accent"], 0.4, 0.14)}
          <rect x="-52" y="-138" width="104" height="104" rx="18" fill="{pal["cream"]}"/>
          <polygon points="-14,-108 26,-86 -14,-64" fill="{pal["accent"]}"/>
        </g>
      </g>
      <!-- Little ticking clock emblem at top right -->
      <circle cx="678" cy="96" r="34" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="678" y1="96" x2="678" y2="74" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="678" y1="96" x2="696" y2="104" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      {star4(238, 108, 14, pal["accent"])}
    ''')


def _s030_04(pal: dict) -> str:
    """Ask for less: daunting far peak vs reachable stepping stones inside arc."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Zone of acceptance concentric arcs from left figure -->
      <path d="M 136 376 A 272 272 0 0 1 408 104" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.65"/>
      <path d="M 136 376 A 188 188 0 0 1 324 188" fill="{pal["accent"]}" opacity="0.09"/>
      <!-- Starting figure -->
      {figure(118, 224, pal["cream"], 0.88)}
      <!-- Reachable stepping stones path inside zone -->
      <g>
        {halo(256, 338, 28, pal["accent"], 0.45, 0.16)}
        <ellipse cx="256" cy="348" rx="34" ry="11" fill="{pal["accent"]}"/>
        <ellipse cx="348" cy="316" rx="30" ry="10" fill="{pal["accent"]}" opacity="0.82"/>
        <ellipse cx="436" cy="284" rx="26" ry="9" fill="{pal["cream"]}" opacity="0.6"/>
        <path d="M 164 358 Q 204 318 250 338" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="5 5"/>
        <path d="M 284 340 Q 312 310 342 312" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
        {checkmark(256, 294, 18, pal["accent"], pal["cream"])}
      </g>
      <!-- Daunting far mountain peak (outside zone, muted) -->
      <g opacity="0.48">
        <polygon points="484,376 626,86 762,376" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="585,170 626,86 664,170 640,152 626,174 608,154" fill="{pal["cream"]}" opacity="0.5"/>
        <line x1="626" y1="86" x2="626" y2="54" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="626,54 664,66 626,78" fill="{pal["muted"]}"/>
      </g>
      <!-- Subtle barrier X toward the huge jump -->
      <line x1="472" y1="126" x2="498" y2="152" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.45"/>
      <line x1="498" y1="126" x2="472" y2="152" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.45"/>
    ''')


def _s030_05(pal: dict) -> str:
    """Uncertainty: open shoebox with risk-free circular return arrow."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {halo(400, 212, 162, pal["accent"], 0.25, 0.08)}
      <!-- Open cardboard shipping box -->
      <polygon points="244,238 400,294 400,368 244,312" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="556,238 400,294 400,368 556,312" fill="{pal["muted"]}" fill-opacity="0.45" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Open flaps -->
      <polygon points="244,238 192,192 346,162 400,206" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <polygon points="556,238 608,192 454,162 400,206" fill="{pal["muted"]}" fill-opacity="0.3" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Stylized crisp shoe rising out -->
      <g transform="translate(332, 132)">
        <path d="M 10 92 L 154 92 Q 166 92 162 76 L 146 60 Q 112 58 88 30 L 42 48 L 12 42 Q 0 64 10 92 Z"
              fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
        <rect x="8" y="88" width="156" height="14" rx="5" fill="{pal["accent"]}"/>
        <line x1="88" y1="42" x2="104" y2="54" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="98" y1="34" x2="114" y2="46" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Two-way circular return arrows (free try & return) -->
      <path d="M 184 260 A 218 148 0 0 1 304 82" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="316,78 293,72 299,94" fill="{pal["accent"]}"/>
      <path d="M 616 184 A 218 148 0 0 1 496 344" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="8 7" stroke-linecap="round" opacity="0.72"/>
      <polygon points="484,348 507,354 501,332" fill="{pal["cream"]}"/>
      <!-- Trust checkmark badge -->
      {checkmark(614, 108, 28, pal["accent"], pal["cream"])}
    ''')


def _s030_06(pal: dict) -> str:
    """Corroborating evidence: single dim voice vs three distinct converging rays."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      {split_divider(pal, 316, True)}
      <!-- LEFT: Lone voice fading against a thick wall -->
      <g opacity="0.72">
        <circle cx="102" cy="212" r="24" fill="{pal["muted"]}"/>
        <line x1="138" y1="212" x2="226" y2="212" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="6 6"/>
        <rect x="234" y="106" width="26" height="214" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: Three distinct sources converging into central breakthrough -->
      <!-- Central glowing node -->
      {halo(646, 212, 92, pal["accent"], 0.45, 0.16)}
      <circle cx="646" cy="212" r="46" fill="{pal["accent"]}"/>
      {star4(646, 212, 24, pal["cream"])}
      <!-- Source 1 (top left): Colleague -->
      <line x1="432" y1="98" x2="602" y2="188" stroke="{pal["cream"]}" stroke-width="5" opacity="0.82"/>
      <circle cx="424" cy="94" r="30" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="424" cy="88" r="9" fill="{pal["cream"]}"/>
      <path d="M 408 112 A 16 14 0 0 1 440 112" fill="{pal["cream"]}"/>
      <!-- Source 2 (middle left): Client -->
      <line x1="422" y1="212" x2="594" y2="212" stroke="{pal["accent"]}" stroke-width="6"/>
      <rect x="382" y="182" width="60" height="60" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {star4(412, 212, 16, pal["accent"])}
      <!-- Source 3 (bottom left): Friend -->
      <line x1="432" y1="326" x2="602" y2="236" stroke="{pal["cream"]}" stroke-width="5" opacity="0.82"/>
      <polygon points="424,292 456,342 392,342" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="424" cy="326" r="7" fill="{pal["cream"]}"/>
    ''')


def _s030_07(pal: dict) -> str:
    """Persuadable middle: three doors — locked rival, already open fan, ajar center."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: Locked rigid door (rival) -->
      <g opacity="0.5">
        <rect x="92" y="128" width="142" height="248" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="148" y="232" width="30" height="26" rx="4" fill="{pal["muted"]}"/>
        <path d="M 154 232 L 154 218 A 9 9 0 0 1 172 218 L 172 232" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- CENTER: Radiant slightly ajar door (the convincible middle) -->
      {halo(400, 232, 152, pal["accent"], 0.42, 0.16)}
      <rect x="322" y="102" width="156" height="274" rx="10" fill="{pal["accent"]}" opacity="0.28" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Warm light triangle spilling from ajar gap -->
      <polygon points="418,106 476,106 476,372 418,372" fill="{pal["accent"]}"/>
      <polygon points="418,106 476,372 346,372" fill="{pal["accent"]}" opacity="0.22"/>
      <!-- Door slab swung slightly open -->
      <polygon points="326,106 420,122 420,360 326,372" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="404" cy="242" r="7" fill="{pal["cream"]}"/>
      <!-- Inviting footsteps -->
      <ellipse cx="386" cy="398" rx="14" ry="5" fill="{pal["accent"]}"/>
      <ellipse cx="422" cy="412" rx="14" ry="5" fill="{pal["accent"]}" opacity="0.7"/>
      <!-- RIGHT: Already wide open lit door (supporter) -->
      <g opacity="0.62">
        <rect x="566" y="128" width="142" height="248" rx="8" fill="{pal["cream"]}" opacity="0.16" stroke="{pal["cream"]}" stroke-width="3"/>
        {checkmark(637, 240, 24, pal["muted"], pal["cream"])}
      </g>
    ''')


def _s030_08(pal: dict) -> str:
    """Highlighting the inner gap: future dream horizon vs cigarette smoke conflict."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Subtle central mirror / gap line -->
      <line x1="400" y1="62" x2="400" y2="378" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.35"/>
      <!-- LEFT: Cigarette & drifting dark smoke cloud -->
      <g transform="translate(96, 206)">
        <rect x="0" y="56" width="166" height="28" rx="4" fill="{pal["cream"]}"/>
        <rect x="0" y="56" width="46" height="28" rx="4" fill="{pal["accent"]}" opacity="0.8"/>
        <rect x="158" y="56" width="12" height="28" rx="2" fill="{pal["shadow"]}"/>
        <!-- Rising curling smoke -->
        <path d="M 164 46 C 142 18 194 -12 162 -46 C 134 -76 184 -106 154 -132" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round" opacity="0.72"/>
        <circle cx="176" cy="-78" r="22" fill="{pal["muted"]}" opacity="0.28"/>
        <circle cx="144" cy="-118" r="30" fill="{pal["muted"]}" opacity="0.22"/>
      </g>
      <!-- RIGHT: Radiant future values horizon (family/health/stars) -->
      <g transform="translate(596, 178)">
        {halo(0, 0, 118, pal["accent"], 0.4, 0.16)}
        <path d="M -86 58 A 86 86 0 0 1 86 58 Z" fill="{pal["accent"]}" opacity="0.88"/>
        <line x1="-102" y1="58" x2="102" y2="58" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Heart pulse inside sun -->
        <path d="M 0 36 C -26 16 -28 -8 -10 -12 C -2 -14 0 -8 0 -4 C 0 -8 2 -14 10 -12 C 28 -8 26 16 0 36 Z" fill="{pal["cream"]}"/>
        {star4(-58, -56, 12, pal["cream"])}
        {star4(66, -42, 10, pal["accent"])}
      </g>
      <!-- Double-headed bridge arrow highlighting the gap -->
      <line x1="308" y1="226" x2="492" y2="226" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="296,226 318,213 318,239" fill="{pal["accent"]}"/>
      <polygon points="504,226 482,213 482,239" fill="{pal["accent"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 37: La forza di volontà (Kelly McGonigal) — 10 scenes
# ---------------------------------------------------------------------------


def _s037_01(pal: dict) -> str:
    """Three powers: Won't (dimmed phone), Will (pen writing), Want (weekend sun)."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Top overarching Want power: radiant sun horizon -->
      <g transform="translate(400, 120)">
        {halo(0, 0, 82, pal["accent"], 0.45, 0.16)}
        <circle cx="0" cy="0" r="40" fill="{pal["accent"]}"/>
        {star4(0, 0, 20, pal["cream"])}
      </g>
      <!-- Connecting triad lines -->
      <line x1="354" y1="146" x2="212" y2="226" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.48"/>
      <line x1="446" y1="146" x2="588" y2="226" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
      <!-- LEFT: Won't power (phone ignored / crossed) -->
      <g transform="translate(154, 210)" opacity="0.72">
        <rect x="0" y="0" width="96" height="156" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="14" y="22" width="68" height="96" rx="4" fill="{pal["bg_mid"]}"/>
        <circle cx="72" cy="36" r="10" fill="{pal["accent"]}" opacity="0.65"/>
        <line x1="-14" y1="-10" x2="110" y2="164" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Will power (letter & pen taking action) -->
      <g transform="translate(514, 214)">
        <rect x="0" y="0" width="136" height="148" rx="10" fill="{pal["cream"]}"/>
        <line x1="22" y1="36" x2="108" y2="36" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="22" y1="64" x2="96" y2="64" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
        <line x1="22" y1="90" x2="112" y2="90" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>
        <!-- Angled pen -->
        <g transform="translate(96, 108) rotate(-42)">
          <polygon points="0,0 18,-8 18,8" fill="{pal["shadow"]}"/>
          <rect x="18" y="-8" width="76" height="16" rx="3" fill="{pal["accent"]}"/>
        </g>
      </g>
    ''')


def _s037_02(pal: dict) -> str:
    """Pause and plan: jagged alarm reaction vs slow calming breath rings."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Fight-or-flight alarm spike -->
      <g>
        <!-- Spiky alert burst -->
        <polygon points="200,82 222,138 282,126 244,174 294,218 232,226 238,284 192,242 142,276 154,218 100,192 156,162 136,108 186,140"
                 fill="{pal["muted"]}" opacity="0.34" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <!-- Jagged heartbeat line -->
        <polyline points="68,318 124,318 144,274 166,348 188,264 210,336 232,318 332,318"
                  fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Pause and plan calm concentric breath -->
      <g transform="translate(600, 198)">
        <circle cx="0" cy="0" r="134" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.24"/>
        <circle cx="0" cy="0" r="102" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.45"/>
        <circle cx="0" cy="0" r="68" fill="{pal["accent"]}" opacity="0.22"/>
        <circle cx="0" cy="0" r="38" fill="{pal["cream"]}"/>
        <!-- Smooth calm sine wave below -->
        <path d="M -134 120 Q -67 90 0 120 T 134 120" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def _s037_03(pal: dict) -> str:
    """Body supports willpower: sleep moon, walking steps, calm breath charging core."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Central silhouette with radiant charged core -->
      {halo(400, 224, 118, pal["accent"], 0.35, 0.12)}
      {figure(400, 146, pal["cream"], 1.0)}
      <!-- Inner battery glow -->
      <rect x="382" y="204" width="36" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <rect x="387" y="216" width="26" height="41" rx="3" fill="{pal["accent"]}"/>
      <!-- Pillar 1 (left top): Sleep crescent moon -->
      <g transform="translate(154, 148)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -4 -24 A 24 24 0 1 0 22 14 A 18 18 0 1 1 -4 -24 Z" fill="{pal["accent"]}"/>
        <line x1="56" y1="18" x2="146" y2="56" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      </g>
      <!-- Pillar 2 (right top): Gentle breath spirals -->
      <g transform="translate(646, 148)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -22 -4 Q -6 -18 10 -4 Q 20 4 24 -8" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M -18 12 Q -2 0 14 12" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-56" y1="18" x2="-146" y2="56" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      </g>
      <!-- Pillar 3 (bottom left & right): Walking footsteps arc -->
      <ellipse cx="222" cy="316" rx="20" ry="9" transform="rotate(-12 222 316)" fill="{pal["accent"]}"/>
      <ellipse cx="276" cy="296" rx="20" ry="9" transform="rotate(-12 276 296)" fill="{pal["cream"]}" opacity="0.82"/>
      <ellipse cx="524" cy="296" rx="20" ry="9" transform="rotate(12 524 296)" fill="{pal["cream"]}" opacity="0.82"/>
      <ellipse cx="578" cy="316" rx="20" ry="9" transform="rotate(12 578 316)" fill="{pal["accent"]}"/>
    ''')


def _s037_04(pal: dict) -> str:
    """Moral licensing: earned shiny trophy tips balance toward indulgence slice."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Central seesaw fulcrum -->
      <polygon points="400,268 364,376 436,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <g transform="rotate(10 400 268)">
        <rect x="114" y="256" width="572" height="18" rx="6" fill="{pal["cream"]}"/>
        <!-- LEFT: Earned golden trophy / medal -->
        <g transform="translate(212, 256)">
          {halo(0, -86, 62, pal["accent"], 0.42, 0.16)}
          <path d="M -38 -124 L 38 -124 L 26 -60 L -26 -60 Z" fill="{pal["accent"]}"/>
          <rect x="-10" y="-60" width="20" height="36" fill="{pal["cream"]}"/>
          <rect x="-32" y="-24" width="64" height="18" rx="4" fill="{pal["accent"]}"/>
          {star4(0, -94, 15, pal["cream"])}
        </g>
        <!-- RIGHT: Giant pizza slice & phone indulgence -->
        <g transform="translate(592, 256)">
          <!-- Pizza slice -->
          <polygon points="-66,-18 58,-96 58,-18" fill="{pal["accent"]}"/>
          <path d="M 52 -102 Q 70 -56 54 -14" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
          <circle cx="8" cy="-42" r="9" fill="{pal["shadow"]}"/>
          <circle cx="34" cy="-62" r="7" fill="{pal["shadow"]}"/>
          <!-- Phone screen behind -->
          <rect x="-54" y="-134" width="48" height="84" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
          <line x1="-42" y1="-112" x2="-18" y2="-112" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
          <line x1="-42" y1="-94" x2="-22" y2="-94" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        </g>
      </g>
    ''')


def _s037_05(pal: dict) -> str:
    """What-the-hell effect: one cookie dropped into cliff vs gentle compass recovery."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: One cookie triggers overflowing spill down a cliff -->
      <g>
        <!-- Falling cookie cascade -->
        <circle cx="152" cy="116" r="26" fill="{pal["accent"]}"/>
        <circle cx="144" cy="108" r="4" fill="{pal["shadow"]}"/>
        <circle cx="162" cy="122" r="3.5" fill="{pal["shadow"]}"/>
        <!-- Cliff edge -->
        <polyline points="56,174 202,174 226,376" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
        <!-- Tumbling pile of cookies -->
        <circle cx="242" cy="236" r="20" fill="{pal["accent"]}" opacity="0.82"/>
        <circle cx="276" cy="290" r="22" fill="{pal["accent"]}" opacity="0.72"/>
        <circle cx="256" cy="348" r="24" fill="{pal["muted"]}"/>
        <circle cx="308" cy="352" r="22" fill="{pal["muted"]}"/>
        <circle cx="348" cy="354" r="18" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: One cookie gently encircled; steady horizontal line continues -->
      <g>
        {halo(526, 212, 62, pal["accent"], 0.45, 0.14)}
        <circle cx="526" cy="212" r="28" fill="{pal["accent"]}"/>
        <circle cx="516" cy="204" r="4" fill="{pal["shadow"]}"/>
        <circle cx="536" cy="218" r="3.5" fill="{pal["shadow"]}"/>
        <!-- Calm steady path continuing past the bump -->
        <path d="M 434 268 L 496 268 Q 526 244 556 268 L 728 268" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="738,268 716,254 716,282" fill="{pal["cream"]}"/>
        {checkmark(668, 212, 22, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s037_06(pal: dict) -> str:
    """Future self as stranger: frosted divider wall tossing burden to faded silhouette."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Present solid figure on left -->
      {figure(208, 166, pal["cream"], 0.96)}
      <!-- Frosted glass / calendar barrier separating now from future -->
      <rect x="382" y="82" width="36" height="294" rx="8" fill="{pal["cream"]}" opacity="0.22" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="382" y1="146" x2="418" y2="146" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <line x1="382" y1="226" x2="418" y2="226" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <line x1="382" y1="306" x2="418" y2="306" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <!-- Arc throwing heavy boxes/tasks over the barrier -->
      <path d="M 262 194 Q 400 32 544 176" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7"/>
      <polygon points="552,184 532,180 546,164" fill="{pal["accent"]}"/>
      <!-- Flying heavy luggage / task cube -->
      <g transform="translate(384, 96) rotate(-18)">
        <rect x="-26" y="-22" width="52" height="44" rx="6" fill="{pal["accent"]}"/>
        <path d="M -10 -22 L -10 -32 L 10 -32 L 10 -22" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Faded translucent future self on right -->
      {figure(608, 166, pal["muted"], 0.96, 0.42)}
      <circle cx="608" cy="166" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.5"/>
    ''')


def _s037_07(pal: dict) -> str:
    """Wanting vs liking: steep dopamine roller-coaster peak at click, flat drop at box."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle chart grid -->
      <line x1="84" y1="276" x2="716" y2="276" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 8" opacity="0.28"/>
      <!-- Dopamine promise curve: high peak then flat muted drop -->
      <path d="M 88 276 Q 214 268 292 104 Q 332 38 378 134 Q 438 286 520 322 L 712 322"
            fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Glowing peak node (anticipation / click) -->
      {halo(328, 86, 62, pal["accent"], 0.5, 0.2)}
      <circle cx="328" cy="86" r="18" fill="{pal["accent"]}"/>
      {star4(328, 86, 9, pal["cream"])}
      <!-- Floating click cursor / shopping badge at peak -->
      <g transform="translate(226, 98)">
        <rect x="0" y="0" width="54" height="44" rx="8" fill="{pal["cream"]}"/>
        <polygon points="20,16 40,28 30,30 28,40" fill="{pal["shadow"]}"/>
      </g>
      <!-- Open empty flat box at trough (disappointment) -->
      <g transform="translate(568, 250)" opacity="0.72">
        <polygon points="0,34 62,14 124,34 62,56" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="0,34 62,56 62,102 0,80" fill="{pal["muted"]}" fill-opacity="0.35" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="124,34 62,56 62,102 124,80" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
    ''')


def _s037_08(pal: dict) -> str:
    """False reliefs increase stress: looping dark tangle vs calm sun recharge bar."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Phone/snack feeding tightening stress vortex -->
      <g>
        <path d="M 118 306 C 60 220 260 268 238 176 C 216 90 92 162 126 112 C 154 70 282 104 252 152"
              fill="none" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <!-- Heavy cloud at top -->
        <circle cx="198" cy="112" r="32" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="164" cy="126" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="232" cy="126" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Small exhausted dot/figure below -->
        <rect x="114" y="290" width="46" height="70" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        {figure(242, 232, pal["muted"], 0.65)}
      </g>
      <!-- RIGHT: Real serene recharge battery filling up cleanly -->
      <g transform="translate(496, 134)">
        {halo(104, 96, 118, pal["accent"], 0.35, 0.12)}
        <rect x="0" y="34" width="208" height="124" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="208" y="72" width="18" height="48" rx="6" fill="{pal["cream"]}"/>
        <!-- Solid bright charge bars -->
        <rect x="18" y="52" width="48" height="88" rx="10" fill="{pal["accent"]}"/>
        <rect x="78" y="52" width="48" height="88" rx="10" fill="{pal["accent"]}" opacity="0.88"/>
        <rect x="138" y="52" width="48" height="88" rx="10" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s037_09(pal: dict) -> str:
    """Contagious willpower: radiant central mentor illuminating surrounding silhouettes."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Concentric radiating ripple rings from center -->
      <circle cx="400" cy="212" r="96" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.65"/>
      <circle cx="400" cy="212" r="168" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
      <circle cx="400" cy="212" r="244" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.22"/>
      <!-- Center radiant mentor figure -->
      {halo(400, 146, 76, pal["accent"], 0.5, 0.2)}
      {figure(400, 152, pal["accent"], 1.04)}
      <!-- Flanking figures catching the glow (mid tone to bright) -->
      {figure(242, 184, pal["cream"], 0.84, 0.9)}
      {figure(558, 184, pal["cream"], 0.84, 0.9)}
      {figure(116, 214, pal["muted"], 0.68, 0.6)}
      {figure(684, 214, pal["muted"], 0.68, 0.6)}
      <!-- Small sparks connecting them -->
      {star4(322, 148, 10, pal["cream"])}
      {star4(478, 148, 10, pal["cream"])}
    ''')


def _s037_10(pal: dict) -> str:
    """Urge surfing: calm orb gliding over a curling wave instead of fighting it."""
    return wrap_svg(f'''
      <!-- Deep calm sea floor -->
      <rect x="0" y="346" width="800" height="104" fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Sweeping graceful wave rising and dissolving peacefully -->
      <path d="M 40 346 Q 168 340 256 218 Q 348 82 448 168 Q 528 240 606 312 Q 668 346 760 346 Z"
            fill="{pal["muted"]}" fill-opacity="0.34" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Luminous crest ribbon -->
      <path d="M 118 338 Q 204 300 282 184 Q 354 78 446 164 Q 530 242 626 322 Q 684 346 752 346"
            fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Surfer orb serenely balanced on crest -->
      {halo(372, 128, 56, pal["accent"], 0.5, 0.2)}
      <circle cx="372" cy="128" r="22" fill="{pal["cream"]}"/>
      <!-- Tiny curved board -->
      <path d="M 332 150 Q 372 162 414 146" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Dotted trajectory ahead into flat calm water -->
      <line x1="650" y1="306" x2="736" y2="306" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
      {star4(686, 258, 12, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# Book 47: Felicità: un'ipotesi (Jonathan Haidt) — 10 scenes
# ---------------------------------------------------------------------------


def _s047_01(pal: dict) -> str:
    """The elephant and the rider: cozy warm bed pulls huge elephant against tiny rider."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- RIGHT: Cozy warm inviting bed / pillow -->
      <g transform="translate(566, 248)">
        {halo(92, 32, 92, pal["accent"], 0.36, 0.14)}
        <rect x="0" y="64" width="166" height="64" rx="10" fill="{pal["accent"]}"/>
        <rect x="18" y="34" width="66" height="36" rx="14" fill="{pal["cream"]}"/>
        <rect x="0" y="102" width="166" height="26" rx="6" fill="{pal["shadow"]}"/>
      </g>
      <!-- LEFT (faint): Cold distant sunrise running path -->
      <g opacity="0.45">
        <path d="M 88 188 L 154 128" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 6"/>
        <circle cx="96" cy="112" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Stylized giant minimalist elephant walking toward the bed -->
      <g transform="translate(226, 174)">
        <!-- Legs -->
        <rect x="28" y="128" width="38" height="74" rx="10" fill="{pal["muted"]}"/>
        <rect x="128" y="128" width="38" height="74" rx="10" fill="{pal["muted"]}"/>
        <!-- Massive body -->
        <rect x="0" y="42" width="212" height="114" rx="54" fill="{pal["cream"]}"/>
        <!-- Head & trunk reaching right -->
        <circle cx="212" cy="88" r="48" fill="{pal["cream"]}"/>
        <path d="M 248 92 Q 282 118 268 158 Q 258 172 246 156" fill="none" stroke="{pal["cream"]}" stroke-width="24" stroke-linecap="round"/>
        <!-- Ear -->
        <ellipse cx="188" cy="92" rx="22" ry="30" fill="{pal["muted"]}"/>
        <circle cx="226" cy="76" r="5" fill="{pal["shadow"]}"/>
        <!-- Tiny rider pointing left (ignored!) -->
        <g transform="translate(106, -24)">
          <circle cx="0" cy="0" r="14" fill="{pal["accent"]}"/>
          <rect x="-12" y="18" width="24" height="48" rx="8" fill="{pal["accent"]}"/>
          <line x1="-10" y1="30" x2="-48" y2="12" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        </g>
      </g>
    ''')


def _s047_02(pal: dict) -> str:
    """Negativity bias: ten gentle glowing smiles overshadowed by one giant scowl."""
    dots = [(108, 128), (186, 114), (264, 134), (134, 212), (218, 198),
            (296, 218), (104, 296), (184, 286), (266, 304), (336, 174)]
    smiles = "".join(
        f'<g opacity="0.72">'
        f'<circle cx="{x}" cy="{y}" r="24" fill="{pal["cream"]}"/>'
        f'<circle cx="{x - 7}" cy="{y - 5}" r="2.5" fill="{pal["shadow"]}"/>'
        f'<circle cx="{x + 7}" cy="{y - 5}" r="2.5" fill="{pal["shadow"]}"/>'
        f'<path d="M {x - 9} {y + 6} Q {x} {y + 15} {x + 9} {y + 6}" fill="none" stroke="{pal["shadow"]}" stroke-width="2.5" stroke-linecap="round"/>'
        f'</g>'
        for x, y in dots
    )
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      {smiles}
      <!-- Giant looming negative face in harsh spotlight -->
      <polygon points="560,0 760,384 360,384" fill="{pal["accent"]}" opacity="0.1"/>
      {halo(566, 218, 148, pal["accent"], 0.45, 0.16)}
      <circle cx="566" cy="218" r="108" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="6"/>
      <line x1="514" y1="184" x2="548" y2="198" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="618" y1="184" x2="584" y2="198" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="534" cy="210" r="8" fill="{pal["cream"]}"/>
      <circle cx="598" cy="210" r="8" fill="{pal["cream"]}"/>
      <path d="M 522 268 Q 566 232 610 268" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
    ''')


def _s047_03(pal: dict) -> str:
    """Hedonic adaptation: gleaming new upgrade fading right into ordinary grey backdrop."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Step 1: Radiant newly acquired house/car glowing brightly -->
      <g transform="translate(96, 174)">
        {halo(82, 82, 108, pal["accent"], 0.48, 0.18)}
        <rect x="20" y="76" width="124" height="126" rx="8" fill="{pal["cream"]}"/>
        <polygon points="4,80 82,16 160,80" fill="{pal["accent"]}"/>
        <rect x="64" y="132" width="36" height="70" rx="4" fill="{pal["shadow"]}"/>
        {star4(26, 22, 14, pal["accent"])}
        {star4(142, 34, 12, pal["cream"])}
      </g>
      <!-- Fading transition arrows -->
      <line x1="286" y1="274" x2="342" y2="274" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <!-- Step 2: Same house faded half into background -->
      <g transform="translate(358, 198)" opacity="0.46">
        <rect x="18" y="68" width="112" height="110" rx="8" fill="{pal["muted"]}"/>
        <polygon points="4,72 74,14 144,72" fill="{pal["muted"]}"/>
      </g>
      <!-- Step 3: Dashed outline chasing the next shiny peak -->
      <g transform="translate(572, 114)">
        <rect x="18" y="80" width="118" height="124" rx="8" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 7"/>
        <polygon points="4,84 77,20 150,84" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 7"/>
        {halo(77, 84, 52, pal["accent"], 0.35, 0.1)}
        <circle cx="77" cy="128" r="10" fill="{pal["accent"]}"/>
      </g>
      <!-- Curved eye-gaze line looking ahead to next upgrade -->
      <path d="M 432 190 Q 504 112 562 128" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.6"/>
      <polygon points="572,130 552,118 552,140" fill="{pal["cream"]}"/>
    ''')


def _s047_04(pal: dict) -> str:
    """Happiness formula: fading sofa vs sharp relentless traffic noise cut by scissors."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Comfortable sofa quickly fading into routine -->
      <g transform="translate(96, 206)" opacity="0.56">
        <rect x="0" y="34" width="208" height="68" rx="18" fill="{pal["muted"]}"/>
        <rect x="-12" y="64" width="38" height="68" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="182" y="64" width="38" height="68" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="14" y="102" width="180" height="32" rx="6" fill="{pal["shadow"]}"/>
        <circle cx="104" cy="-42" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      </g>
      <!-- RIGHT: Relentless jagged traffic/noise wave cut cleanly by scissors -->
      <g>
        <!-- Brick / wall silhouette -->
        <rect x="448" y="108" width="28" height="268" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Sharp persistent noise waves -->
        <polyline points="484,184 514,148 544,218 574,148 604,218 634,148"
                  fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linejoin="round"/>
        <polyline points="484,264 514,228 544,298 574,228 604,298 634,228"
                  fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round" opacity="0.72"/>
        <!-- Scissors / clean cut badge breaking the noise -->
        {halo(688, 224, 52, pal["accent"], 0.45, 0.16)}
        <circle cx="672" cy="202" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="672" cy="246" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="684" y1="210" x2="730" y2="246" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="684" y1="238" x2="730" y2="202" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def _s047_05(pal: dict) -> str:
    """Post-traumatic growth: storm clouds parting to illuminate strong deep-rooted sprout."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Storm cloud left parting -->
      <g opacity="0.58">
        <circle cx="154" cy="118" r="46" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="212" cy="108" r="56" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="268" cy="126" r="40" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="158" y1="176" x2="136" y2="226" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="208" y1="184" x2="186" y2="234" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="252" y1="176" x2="230" y2="226" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Radiant beam breaking through from top right -->
      <polygon points="564,0 740,0 500,344 330,344" fill="{pal["accent"]}" opacity="0.14"/>
      {halo(592, 92, 68, pal["accent"], 0.45, 0.2)}
      <circle cx="592" cy="92" r="28" fill="{pal["accent"]}"/>
      <!-- Deep branching roots anchored below ground line -->
      <path d="M 416 344 Q 386 380 342 402" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.6" stroke-linecap="round"/>
      <path d="M 416 344 Q 446 384 494 404" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.6" stroke-linecap="round"/>
      <path d="M 416 344 L 416 410" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" opacity="0.7" stroke-linecap="round"/>
      <!-- Resilient blooming tree sprout -->
      <line x1="416" y1="344" x2="416" y2="176" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <ellipse cx="378" cy="252" rx="34" ry="16" transform="rotate(-28 378 252)" fill="{pal["cream"]}"/>
      <ellipse cx="454" cy="228" rx="34" ry="16" transform="rotate(28 454 228)" fill="{pal["accent"]}"/>
      <ellipse cx="386" cy="192" rx="28" ry="13" transform="rotate(-32 386 192)" fill="{pal["accent"]}"/>
      <circle cx="416" cy="166" r="20" fill="{pal["accent"]}"/>
    ''')


def _s047_06(pal: dict) -> str:
    """Happiness comes from between: flourishing plant bridging inner roots, sun, and people."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Warm sun rays top -->
      {halo(400, 84, 72, pal["accent"], 0.42, 0.16)}
      <circle cx="400" cy="84" r="30" fill="{pal["accent"]}"/>
      <!-- Two silhouettes tending plant from both sides -->
      {figure(184, 178, pal["cream"], 0.9)}
      {figure(616, 178, pal["cream"], 0.9)}
      <!-- Center blooming plant uniting soil roots + stem + sun -->
      <polygon points="348,292 452,292 436,344 364,344" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 384 344 Q 360 380 326 400" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.65"/>
      <path d="M 416 344 Q 440 380 474 400" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.65"/>
      <line x1="400" y1="292" x2="400" y2="152" stroke="{pal["cream"]}" stroke-width="6.5" stroke-linecap="round"/>
      <ellipse cx="364" cy="240" rx="30" ry="13" transform="rotate(-28 364 240)" fill="{pal["accent"]}"/>
      <ellipse cx="436" cy="240" rx="30" ry="13" transform="rotate(28 436 240)" fill="{pal["accent"]}"/>
      <ellipse cx="370" cy="188" rx="26" ry="12" transform="rotate(-26 370 188)" fill="{pal["cream"]}"/>
      <ellipse cx="430" cy="188" rx="26" ry="12" transform="rotate(26 430 188)" fill="{pal["cream"]}"/>
      <!-- Gentle connecting arcs showing the "between" -->
      <path d="M 242 214 Q 312 184 360 222" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      <path d="M 558 214 Q 488 184 440 222" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
    ''')


def _s047_07(pal: dict) -> str:
    """Reciprocity: one single postcard sent out arcing back into a shower of cards."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Sending card on left -->
      <g transform="translate(88, 224) rotate(-8)">
        {halo(58, 38, 72, pal["accent"], 0.4, 0.14)}
        <rect x="0" y="0" width="116" height="76" rx="8" fill="{pal["accent"]}"/>
        <polyline points="0,0 58,44 116,0" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      </g>
      <!-- Graceful arc trajectory -->
      <path d="M 224 214 Q 400 44 548 148" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7"/>
      <polygon points="560,156 540,156 548,136" fill="{pal["accent"]}"/>
      <!-- Returning bouquet cascade of cards -->
      <g transform="translate(566, 98) rotate(12)">
        <rect x="0" y="0" width="94" height="62" rx="6" fill="{pal["cream"]}"/>
        <polyline points="0,0 47,34 94,0" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
      </g>
      <g transform="translate(612, 182) rotate(-10)">
        <rect x="0" y="0" width="104" height="68" rx="6" fill="{pal["cream"]}"/>
        <polyline points="0,0 52,38 104,0" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
      </g>
      <g transform="translate(544, 266) rotate(6)">
        <rect x="0" y="0" width="98" height="64" rx="6" fill="{pal["accent"]}" opacity="0.88"/>
        <polyline points="0,0 49,36 98,0" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <g transform="translate(464, 212) rotate(-14)" opacity="0.8">
        <rect x="0" y="0" width="84" height="56" rx="6" fill="{pal["muted"]}"/>
        <polyline points="0,0 42,30 84,0" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
      <!-- Return dashed arrow looping back -->
      <path d="M 456 292 Q 328 346 218 294" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.62"/>
      <polygon points="208,288 228,286 220,306" fill="{pal["cream"]}"/>
    ''')


def _s047_08(pal: dict) -> str:
    """Double standard: harsh magnifier on other driver vs golden halo excusing oneself."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Other car judged under harsh magnifying glass -->
      <g>
        <!-- Stylized car -->
        <rect x="120" y="226" width="156" height="48" rx="12" fill="{pal["muted"]}"/>
        <polygon points="148,226 168,186 230,186 250,226" fill="{pal["muted"]}"/>
        <circle cx="156" cy="276" r="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="240" cy="276" r="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Harsh magnifying ring -->
        <circle cx="198" cy="226" r="92" fill="none" stroke="{pal["accent"]}" stroke-width="7"/>
        <line x1="264" y1="292" x2="320" y2="348" stroke="{pal["accent"]}" stroke-width="11" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Identical car framed by forgiving warm halo & cross/clock excuse -->
      <g>
        {halo(600, 224, 118, pal["accent"], 0.4, 0.14)}
        <rect x="522" y="226" width="156" height="48" rx="12" fill="{pal["cream"]}"/>
        <polygon points="550,226 570,186 632,186 652,226" fill="{pal["cream"]}"/>
        <circle cx="558" cy="276" r="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="642" cy="276" r="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Gentle hospital cross excuse floating above -->
        <circle cx="600" cy="122" r="30" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="594" y="106" width="12" height="32" rx="3" fill="{pal["accent"]}"/>
        <rect x="584" y="116" width="32" height="12" rx="3" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s047_09(pal: dict) -> str:
    """Secure attachment: warm grounded parent base lets child explore bravely."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Warm secure base aura radiating from parent -->
      <path d="M 188 368 A 226 226 0 0 1 414 142" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.5"/>
      <path d="M 188 368 A 144 144 0 0 1 332 224" fill="{pal["accent"]}" opacity="0.1"/>
      <!-- Parent steady anchor silhouette -->
      {halo(188, 178, 72, pal["accent"], 0.42, 0.16)}
      {figure(188, 172, pal["accent"], 1.0)}
      <!-- Delicate secure tether arc -->
      <path d="M 228 248 Q 378 192 508 264" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 7" opacity="0.72"/>
      <!-- Playful small child figure exploring blocks -->
      {figure(526, 232, pal["cream"], 0.62)}
      <!-- Bright stacked toy blocks -->
      <rect x="614" y="316" width="52" height="52" rx="8" fill="{pal["cream"]}"/>
      <rect x="674" y="316" width="52" height="52" rx="8" fill="{pal["accent"]}"/>
      <rect x="644" y="256" width="52" height="52" rx="8" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {star4(670, 224, 14, pal["accent"])}
    ''')


def _s047_10(pal: dict) -> str:
    """Awe expands beyond self: tiny figure gazing over vast canyon sunset ridges."""
    return wrap_svg(f'''
      <!-- Vast glowing horizon sunset -->
      {halo(400, 188, 154, pal["accent"], 0.35, 0.16)}
      <circle cx="400" cy="188" r="66" fill="{pal["accent"]}"/>
      <!-- Layered sweeping canyon ridges -->
      <polygon points="40,264 198,196 346,248 492,184 654,244 760,210 760,416 40,416"
               fill="{pal["muted"]}" opacity="0.45"/>
      <polygon points="40,312 224,254 400,296 588,242 760,298 760,416 40,416"
               fill="{pal["shadow"]}" opacity="0.82"/>
      <!-- Foreground cliff overlook -->
      <polygon points="40,368 258,342 328,416 40,416" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.9"/>
      <!-- Tiny silhouetted figure standing in awe -->
      {figure(184, 286, pal["cream"], 0.42)}
      <!-- Tiny twinkling stars in expansive upper sky -->
      {star4(178, 88, 10, pal["cream"])}
      {star4(632, 82, 12, pal["cream"])}
      {star4(548, 122, 8, pal["accent"])}
      {star4(264, 126, 8, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# Book 58: Padre ricco, padre povero (Robert T. Kiyosaki) — 8 scenes
# ---------------------------------------------------------------------------


def _s058_01(pal: dict) -> str:
    """Assets vs liabilities: money flowing inward into pocket vs draining outward."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Liability draining money DOWN and OUT -->
      <g transform="translate(106, 118)">
        <rect x="0" y="0" width="188" height="122" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Simple house/car outline inside -->
        <polygon points="56,64 94,32 132,64" fill="{pal["muted"]}"/>
        <rect x="66" y="64" width="56" height="36" fill="{pal["muted"]}"/>
        <!-- Downward leaking coins -->
        <line x1="94" y1="132" x2="94" y2="212" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="6 6"/>
        <polygon points="94,226 78,200 110,200" fill="{pal["muted"]}"/>
        <circle cx="64" cy="176" r="10" fill="{pal["muted"]}" opacity="0.65"/>
        <circle cx="124" cy="198" r="12" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Asset pumping bright coins UP and IN -->
      <g transform="translate(506, 148)">
        {halo(94, 48, 108, pal["accent"], 0.42, 0.16)}
        <rect x="0" y="54" width="188" height="122" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Rising chart icon inside -->
        <polyline points="38,142 74,112 104,126 150,82" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Upward coins pouring into wallet/sky -->
        <line x1="94" y1="42" x2="94" y2="-46" stroke="{pal["accent"]}" stroke-width="6"/>
        <polygon points="94,-60 76,-32 112,-32" fill="{pal["accent"]}"/>
        <circle cx="58" cy="-16" r="12" fill="{pal["cream"]}"/>
        <circle cx="132" cy="-34" r="14" fill="{pal["accent"]}"/>
        <circle cx="100" cy="-84" r="11" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s058_02(pal: dict) -> str:
    """Rat race: running faster inside a giant wheel with dangling raise/car/bills."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Wheel stand legs -->
      <line x1="256" y1="384" x2="328" y2="294" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="544" y1="384" x2="472" y2="294" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Giant hamster wheel -->
      <circle cx="400" cy="212" r="146" fill="none" stroke="{pal["cream"]}" stroke-width="10"/>
      <circle cx="400" cy="212" r="122" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="8 10"/>
      <!-- Spokes -->
      <line x1="400" y1="66" x2="400" y2="358" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
      <line x1="254" y1="212" x2="546" y2="212" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
      <!-- Running figure trapped inside bottom center -->
      <g transform="translate(392, 232) rotate(12)">
        {figure(0, 0, pal["cream"], 0.6)}
      </g>
      <!-- Dangling tempting coin just ahead of figure -->
      {halo(482, 224, 34, pal["accent"], 0.5, 0.2)}
      <circle cx="482" cy="224" r="16" fill="{pal["accent"]}"/>
      <!-- Circular motion arrows outside wheel showing stuck loop -->
      <path d="M 222 152 A 188 188 0 0 1 322 44" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="334,40 310,34 316,56" fill="{pal["accent"]}"/>
      <path d="M 578 272 A 188 188 0 0 1 478 380" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="466,384 490,390 484,368" fill="{pal["accent"]}"/>
    ''')


def _s058_03(pal: dict) -> str:
    """Work to learn: talent books bridged by megaphone/sales skill into rewards."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: Stack of brilliant quiet books -->
      <g transform="translate(96, 206)">
        <rect x="0" y="128" width="164" height="42" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="14" y="84" width="142" height="42" rx="6" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="26" y="42" width="128" height="42" rx="6" fill="{pal["cream"]}"/>
      </g>
      <!-- Bridge arrow carrying idea upward -->
      <path d="M 278 264 Q 348 168 418 192" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <!-- CENTER: Radiant megaphone / communication skill -->
      <g transform="translate(422, 162) rotate(-14)">
        {halo(32, 28, 72, pal["accent"], 0.4, 0.14)}
        <polygon points="0,20 72,-18 72,72 0,38" fill="{pal["accent"]}"/>
        <rect x="-12" y="18" width="16" height="22" rx="4" fill="{pal["cream"]}"/>
        <rect x="20" y="46" width="14" height="44" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Coins/value flowing from clear communication -->
      <g transform="translate(612, 152)">
        <circle cx="48" cy="48" r="32" fill="{pal["accent"]}"/>
        <circle cx="88" cy="112" r="24" fill="{pal["cream"]}"/>
        <circle cx="28" cy="148" r="26" fill="{pal["accent"]}" opacity="0.82"/>
        {star4(48, 48, 14, pal["cream"])}
      </g>
    ''')


def _s058_04(pal: dict) -> str:
    """Financial education missing at school: graduation cap vs unlocked ledger chart."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Academic mortarboard & geometric formulas -->
      <g transform="translate(198, 164)" opacity="0.65">
        <polygon points="0,-54 114,-10 0,34 -114,-10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -62 12 L -62 58 Q 0 88 62 58 L 62 12" fill="{pal["muted"]}" fill-opacity="0.45" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="114" y1="-10" x2="114" y2="54" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <circle cx="114" cy="58" r="7" fill="{pal["cream"]}"/>
        <!-- Abstract blank gap box below -->
        <rect x="-78" y="102" width="156" height="62" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
      </g>
      <!-- RIGHT: Illuminated open book revealing rising financial chart & key -->
      <g transform="translate(476, 128)">
        {halo(122, 98, 126, pal["accent"], 0.4, 0.14)}
        <rect x="0" y="28" width="244" height="174" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <line x1="122" y1="28" x2="122" y2="202" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.5"/>
        <!-- Mini balance sheet bars left page -->
        <rect x="26" y="72" width="72" height="12" rx="4" fill="{pal["cream"]}"/>
        <rect x="26" y="102" width="54" height="10" rx="4" fill="{pal["muted"]}"/>
        <rect x="26" y="128" width="68" height="10" rx="4" fill="{pal["muted"]}"/>
        <!-- Rising chart right page -->
        <rect x="142" y="138" width="18" height="40" rx="3" fill="{pal["muted"]}"/>
        <rect x="168" y="114" width="18" height="64" rx="3" fill="{pal["cream"]}"/>
        <rect x="194" y="84" width="18" height="94" rx="3" fill="{pal["accent"]}"/>
        <!-- Key floating above -->
        <circle cx="122" cy="-16" r="18" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
        <line x1="140" y1="-16" x2="188" y2="-16" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="172" y1="-16" x2="172" y2="2" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
    ''')


def _s058_05(pal: dict) -> str:
    """Home isn't always an asset: two giant keys on table — expenses vs rental stream."""
    return wrap_svg(f'''
      {floor_band(pal, 358)}
      <!-- Tabletop horizontal surface -->
      <rect x="92" y="254" width="616" height="16" rx="6" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- LEFT KEY: Own home (steady warm cost drops down) -->
      <g transform="translate(216, 152)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <polygon points="-22,12 0,-12 22,12" fill="{pal["cream"]}"/>
        <rect x="-14" y="12" width="28" height="18" fill="{pal["cream"]}"/>
        <rect x="44" y="-8" width="92" height="16" rx="4" fill="{pal["cream"]}"/>
        <rect x="108" y="8" width="14" height="22" fill="{pal["cream"]}"/>
        <!-- Outgoing monthly cost droplets below -->
        <circle cx="38" cy="148" r="9" fill="{pal["muted"]}"/>
        <circle cx="38" cy="178" r="7" fill="{pal["muted"]}" opacity="0.65"/>
        <circle cx="72" cy="162" r="8" fill="{pal["muted"]}" opacity="0.8"/>
      </g>
      <!-- RIGHT KEY: Rental apartment (bright upward coin stack) -->
      <g transform="translate(566, 152)">
        {halo(0, 0, 74, pal["accent"], 0.45, 0.16)}
        <circle cx="0" cy="0" r="46" fill="{pal["accent"]}"/>
        <rect x="-18" y="-18" width="36" height="36" rx="4" fill="{pal["shadow"]}"/>
        <rect x="44" y="-8" width="92" height="16" rx="4" fill="{pal["accent"]}"/>
        <rect x="108" y="8" width="14" height="22" fill="{pal["accent"]}"/>
        <!-- Upward radiant coin stack -->
        <rect x="-24" y="126" width="48" height="14" rx="4" fill="{pal["accent"]}"/>
        <rect x="-24" y="144" width="48" height="14" rx="4" fill="{pal["cream"]}"/>
        <rect x="-24" y="162" width="48" height="14" rx="4" fill="{pal["accent"]}" opacity="0.82"/>
        <polygon points="48,142 36,162 60,162" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s058_06(pal: dict) -> str:
    """Read critically: open book splits into impulsive rocket vs compass & verified chart."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Bottom center open book -->
      <g transform="translate(306, 286)">
        <path d="M 0 18 Q 48 0 94 18 Q 140 0 188 18 L 188 86 Q 140 68 94 86 Q 48 68 0 86 Z"
              fill="{pal["cream"]}"/>
        <line x1="94" y1="18" x2="94" y2="86" stroke="{pal["shadow"]}" stroke-width="3"/>
      </g>
      <!-- Left branch: impulsive tipping rocket -->
      <path d="M 342 280 Q 252 214 202 156" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <g transform="translate(174, 128) rotate(-42)" opacity="0.68">
        <polygon points="0,-42 22,18 -22,18" fill="{pal["muted"]}"/>
        <rect x="-12" y="18" width="24" height="12" fill="{pal["accent"]}"/>
      </g>
      <!-- Right branch: calm verified compass & steady bar growth -->
      <path d="M 458 280 Q 548 214 598 156" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
      <g transform="translate(612, 148)">
        {halo(0, 0, 74, pal["accent"], 0.45, 0.16)}
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <polygon points="0,-30 12,0 0,30 -12,0" fill="{pal["cream"]}"/>
        <polygon points="0,-30 12,0 -12,0" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="5" fill="{pal["shadow"]}"/>
        {checkmark(48, -42, 18, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s058_07(pal: dict) -> str:
    """Fear and greed: pendulum swinging between dark storm cloud and shiny magnet."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Pendulum pivot at top center -->
      <circle cx="400" cy="58" r="10" fill="{pal["cream"]}"/>
      <path d="M 192 228 A 276 276 0 0 0 608 228" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.32"/>
      <!-- Pendulum rod swinging toward greed -->
      <line x1="400" y1="58" x2="520" y2="262" stroke="{pal["accent"]}" stroke-width="5"/>
      <circle cx="520" cy="262" r="24" fill="{pal["accent"]}"/>
      <!-- Faint left rod (fear swing) -->
      <line x1="400" y1="58" x2="280" y2="262" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.6"/>
      <!-- LEFT: Fear dark storm cloud -->
      <g transform="translate(154, 212)" opacity="0.82">
        <circle cx="0" cy="0" r="38" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-34" cy="14" r="28" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="34" cy="14" r="28" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="0,38 -12,68 4,68 -8,96" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      </g>
      <!-- RIGHT: Greed glittering diamond -->
      <g transform="translate(646, 212)">
        {halo(0, 0, 72, pal["accent"], 0.48, 0.18)}
        <polygon points="0,-42 46,-6 0,48 -46,-6" fill="{pal["accent"]}"/>
        <polygon points="0,-42 22,-6 0,48 -22,-6" fill="{pal["cream"]}" opacity="0.35"/>
      </g>
      <!-- Trapped figure standing centered below pivot -->
      {figure(400, 224, pal["cream"], 0.72, 0.85)}
    ''')


def _s058_08(pal: dict) -> str:
    """Build your own asset column: towering golden asset blocks vs feeding others' silo."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- LEFT: Long muted conveyor feeding someone else's tall dark silo -->
      <g opacity="0.52">
        <rect x="76" y="138" width="96" height="240" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="176" y1="306" x2="318" y2="306" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
        <circle cx="204" cy="288" r="10" fill="{pal["muted"]}"/>
        <circle cx="256" cy="288" r="10" fill="{pal["muted"]}"/>
        <circle cx="304" cy="288" r="10" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Radiant personal asset column stacking tall -->
      <g transform="translate(466, 0)">
        {halo(104, 152, 134, pal["accent"], 0.35, 0.12)}
        <!-- Block 1 (base) -->
        <rect x="0" y="316" width="208" height="62" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <circle cx="42" cy="347" r="14" fill="{pal["accent"]}"/>
        <rect x="72" y="338" width="104" height="18" rx="4" fill="{pal["cream"]}" opacity="0.8"/>
        <!-- Block 2 -->
        <rect x="14" y="246" width="180" height="62" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <polygon points="44,292 60,264 76,292" fill="{pal["cream"]}"/>
        <rect x="92" y="268" width="76" height="18" rx="4" fill="{pal["accent"]}"/>
        <!-- Block 3 -->
        <rect x="28" y="176" width="152" height="62" rx="10" fill="{pal["accent"]}"/>
        <polyline points="54,218 84,196 108,208 148,186" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Radiant star capstone -->
        {star4(104, 126, 28, pal["accent"])}
        {star4(104, 126, 12, pal["cream"])}
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 67: Antifragile (Nassim Nicholas Taleb) — 13 scenes
# ---------------------------------------------------------------------------


def _s067_01(pal: dict) -> str:
    """Fragile (shattered goblet), Robust (solid cube), Antifragile (hydra growing stronger)."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Pedestal 1: Fragile goblet cracking under sword -->
      <g transform="translate(148, 0)">
        <rect x="-56" y="328" width="112" height="48" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Vertical sword overhead -->
        <line x1="0" y1="62" x2="0" y2="162" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="-22" y1="92" x2="22" y2="92" stroke="{pal["cream"]}" stroke-width="5"/>
        <polygon points="0,174 -9,156 9,156" fill="{pal["cream"]}"/>
        <!-- Wine glass cracked -->
        <path d="M -32 214 L 32 214 Q 32 268 0 268 Q -32 268 -32 214 Z" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="0" y1="268" x2="0" y2="326" stroke="{pal["muted"]}" stroke-width="4"/>
        <polyline points="-10,224 4,242 -6,258" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
      </g>
      <!-- Pedestal 2: Robust steel block unchanged -->
      <g transform="translate(400, 0)">
        <rect x="-56" y="328" width="112" height="48" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="-46" y="218" width="92" height="108" rx="10" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="-28" y1="242" x2="28" y2="242" stroke="{pal["cream"]}" stroke-width="4" opacity="0.5"/>
        <line x1="-28" y1="272" x2="28" y2="272" stroke="{pal["cream"]}" stroke-width="4" opacity="0.5"/>
      </g>
      <!-- Pedestal 3: Antifragile Hydra multiplying stronger golden crests -->
      <g transform="translate(652, 0)">
        {halo(0, 212, 92, pal["accent"], 0.45, 0.16)}
        <rect x="-56" y="328" width="112" height="48" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <path d="M 0 326 C 0 278 -48 258 -48 206" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
        <path d="M 0 326 C 0 278 48 258 48 206" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
        <path d="M 0 326 L 0 162" fill="none" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
        <circle cx="-48" cy="196" r="18" fill="{pal["accent"]}"/>
        <circle cx="48" cy="196" r="18" fill="{pal["accent"]}"/>
        <circle cx="0" cy="152" r="24" fill="{pal["accent"]}"/>
        {star4(0, 152, 12, pal["cream"])}
      </g>
    ''')


def _s067_02(pal: dict) -> str:
    """Barbell strategy: heavy safe anchor on left, small playful bets on right."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Central barbell bar resting on calm fulcrum -->
      <polygon points="400,256 368,376 432,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="92" y="238" width="616" height="18" rx="8" fill="{pal["cream"]}"/>
      <!-- LEFT: Massive safe stable weight block -->
      <g transform="translate(166, 246)">
        <rect x="-58" y="-92" width="116" height="184" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <rect x="-34" y="-56" width="68" height="112" rx="10" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Cluster of small high-upside sparkling experiments -->
      <g transform="translate(626, 246)">
        {halo(0, -18, 92, pal["accent"], 0.45, 0.16)}
        <circle cx="-18" cy="-42" r="24" fill="{pal["accent"]}"/>
        <circle cx="28" cy="-16" r="18" fill="{pal["cream"]}"/>
        <circle cx="-26" cy="24" r="20" fill="{pal["accent"]}" opacity="0.82"/>
        <circle cx="22" cy="48" r="16" fill="{pal["accent"]}"/>
        {star4(18, -76, 18, pal["accent"])}
        {star4(-44, -84, 12, pal["cream"])}
      </g>
    ''')


def _s067_03(pal: dict) -> str:
    """Via negativa: remove clutter vs pure simple hand-washing water droplets."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Overstuffed shelf of pills/potions/apps weighing down -->
      <g transform="translate(88, 124)" opacity="0.62">
        <rect x="0" y="96" width="224" height="12" rx="4" fill="{pal["muted"]}"/>
        <rect x="18" y="34" width="38" height="62" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="70" y="18" width="44" height="78" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="128" y="42" width="34" height="54" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="174" y="24" width="36" height="72" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-10" y1="12" x2="236" y2="122" stroke="{pal["accent"]}" stroke-width="5" opacity="0.7"/>
      </g>
      <!-- RIGHT: Pure simple clean water drops under serene halo -->
      <g transform="translate(600, 198)">
        {halo(0, 0, 118, pal["accent"], 0.4, 0.14)}
        <!-- Pure water drop -->
        <path d="M 0 -76 C 48 -14 54 34 0 34 C -54 34 -48 -14 0 -76 Z" fill="{pal["cream"]}"/>
        <ellipse cx="-14" cy="-6" rx="8" ry="18" transform="rotate(14 -14 -6)" fill="{pal["accent"]}" opacity="0.6"/>
        <!-- Serene clean basin ripples -->
        <ellipse cx="0" cy="86" rx="86" ry="16" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
        <ellipse cx="0" cy="86" rx="46" ry="8" fill="{pal["accent"]}" opacity="0.5"/>
      </g>
    ''')


def _s067_04(pal: dict) -> str:
    """Skin in the game: builder stands right underneath his own house roof."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Sturdy arched house built cleanly with golden plumb line -->
      <g transform="translate(274, 112)">
        <polygon points="-24,108 126,0 276,108" fill="{pal["accent"]}"/>
        <rect x="12" y="108" width="228" height="158" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Interior arch opening -->
        <path d="M 62 266 L 62 178 A 64 64 0 0 1 190 178 L 190 266" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <!-- Vertical plumb line straight from roof peak onto builder -->
        <line x1="126" y1="24" x2="126" y2="152" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 5"/>
        <!-- Builder standing safely inside with skin in the game -->
        {figure(126, 174, pal["cream"], 0.62)}
      </g>
      <!-- Subtle ancient law stele column beside house -->
      <g transform="translate(96, 176)" opacity="0.52">
        <path d="M 0 202 L 0 28 A 34 28 0 0 1 68 28 L 68 202 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="16" y1="64" x2="52" y2="64" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="16" y1="92" x2="52" y2="92" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="16" y1="120" x2="46" y2="120" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
    ''')


def _s067_05(pal: dict) -> str:
    """Optionality: one closed dead-end vs three glowing diverging paths open ahead."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Starting node left -->
      {halo(146, 224, 52, pal["cream"], 0.35, 0.12)}
      <circle cx="146" cy="224" r="24" fill="{pal["cream"]}"/>
      <!-- Closed dead-end top -->
      <path d="M 164 206 L 312 104" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="5 6" opacity="0.55"/>
      <rect x="318" y="68" width="22" height="72" rx="4" fill="{pal["muted"]}" opacity="0.65"/>
      <!-- Three radiant open diverging paths -->
      <path d="M 170 224 Q 332 162 598 118" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 170 224 L 614 224" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 170 224 Q 332 286 598 330" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Open golden portal arches on right -->
      <g transform="translate(646, 118)">
        <circle cx="0" cy="0" r="36" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="12" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(662, 224)">
        <circle cx="0" cy="0" r="36" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="12" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(646, 330)">
        <circle cx="0" cy="0" r="36" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="12" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s067_06(pal: dict) -> str:
    """Hormesis: fragile pale sprout under glass cloche vs wind-tested sturdy tree."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Fragile plant sheltered inside glass cloche dome -->
      <g transform="translate(200, 368)">
        <path d="M -92 0 L -92 -128 A 92 92 0 0 1 92 -128 L 92 0 Z"
              fill="{pal["cream"]}" opacity="0.1" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="0" cy="-226" r="10" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Thin drooping pale plant -->
        <path d="M 0 0 Q -4 -66 -22 -118" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <ellipse cx="-34" cy="-98" rx="18" ry="8" transform="rotate(28 -34 -98)" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Resilient plant bending into wind ribbons and flourishing -->
      <g transform="translate(600, 368)">
        {halo(14, -158, 92, pal["accent"], 0.35, 0.14)}
        <!-- Stylized wind ribbons sweeping right -->
        <path d="M -146 -196 Q -78 -222 -18 -196" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
        <path d="M -164 -144 Q -96 -164 -38 -144" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.45"/>
        <!-- Strong leaning trunk -->
        <path d="M 0 0 Q 12 -98 34 -188" fill="none" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <ellipse cx="4" cy="-118" rx="34" ry="15" transform="rotate(-18 4 -118)" fill="{pal["cream"]}"/>
        <ellipse cx="48" cy="-136" rx="36" ry="16" transform="rotate(14 48 -136)" fill="{pal["accent"]}"/>
        <ellipse cx="14" cy="-176" rx="32" ry="14" transform="rotate(-22 14 -176)" fill="{pal["accent"]}"/>
        <circle cx="38" cy="-204" r="22" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s067_07(pal: dict) -> str:
    """Turkey problem: smooth upward curve of 1000 good days plunging off sudden cliff."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Subtle chart grid axes -->
      <line x1="88" y1="74" x2="88" y2="378" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <!-- Rising comforting smooth line -->
      <polyline points="88,332 220,286 352,234 484,174 584,116"
                fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Sudden catastrophic vertical cliff drop -->
      <line x1="584" y1="116" x2="604" y2="374" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Warning halo at the inflection peak -->
      {halo(584, 116, 48, pal["accent"], 0.55, 0.2)}
      <circle cx="584" cy="116" r="14" fill="{pal["accent"]}"/>
      <!-- Dots along the "safe" 1000 days -->
      <circle cx="220" cy="286" r="7" fill="{pal["cream"]}"/>
      <circle cx="352" cy="234" r="7" fill="{pal["cream"]}"/>
      <circle cx="484" cy="174" r="7" fill="{pal["cream"]}"/>
      <!-- Minimalist stylized bird silhouette sitting on the happy curve -->
      <g transform="translate(396, 152) scale(0.85)">
        <circle cx="14" cy="26" r="28" fill="{pal["muted"]}"/>
        <circle cx="40" cy="4" r="14" fill="{pal["cream"]}"/>
        <polygon points="52,2 64,6 52,12" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s067_08(pal: dict) -> str:
    """Lindy effect: short-lived trendy book fading vs ancient classic glowing through ages."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Flashy fleeting bestseller sinking in dust -->
      <g transform="translate(148, 206)" opacity="0.58">
        <rect x="0" y="0" width="112" height="156" rx="6" fill="{pal["muted"]}"/>
        {star4(56, 56, 18, pal["cream"])}
        <line x1="22" y1="104" x2="90" y2="104" stroke="{pal["shadow"]}" stroke-width="5"/>
        <line x1="28" y1="122" x2="84" y2="122" stroke="{pal["shadow"]}" stroke-width="5"/>
      </g>
      <!-- RIGHT: Timeless ancient classic surrounded by century rings -->
      <g transform="translate(600, 212)">
        <circle cx="0" cy="0" r="142" fill="none" stroke="{pal["accent"]}" stroke-width="1.8" opacity="0.26"/>
        <circle cx="0" cy="0" r="112" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.48"/>
        {halo(0, 0, 88, pal["accent"], 0.45, 0.16)}
        <!-- Thick monumental classic book -->
        <rect x="-56" y="-82" width="112" height="164" rx="8" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="5"/>
        <rect x="-56" y="-82" width="22" height="164" rx="4" fill="{pal["accent"]}"/>
        <circle cx="12" cy="-6" r="24" fill="none" stroke="{pal["shadow"]}" stroke-width="4"/>
        <circle cx="12" cy="-6" r="8" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s067_09(pal: dict) -> str:
    """Redundancy: twin reserve jars/tanks connected so one cracked leaves flow steady."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Connecting cross-bridge pipe between twin reserves -->
      <rect x="336" y="254" width="128" height="22" fill="{pal["accent"]}"/>
      <!-- LEFT TANK: Cracked / interrupted -->
      <g opacity="0.62">
        {jar(158, 126, 178, 224, pal["muted"], pal["shadow"], False)}
        <!-- Crack lines -->
        <polyline points="208,162 246,204 222,248 258,292" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT TANK: Full glowing backup reserve flowing -->
      <g>
        {jar(464, 126, 178, 224, pal["cream"], pal["shadow"], True)}
        <rect x="476" y="168" width="154" height="170" rx="14" fill="{pal["accent"]}" opacity="0.88"/>
        <ellipse cx="553" cy="168" rx="77" ry="10" fill="{pal["cream"]}" opacity="0.65"/>
        {checkmark(553, 252, 24, pal["shadow"], pal["cream"])}
      </g>
    ''')


def _s067_10(pal: dict) -> str:
    """Non-linear shocks: ten tiny pebbles bounce gently; one giant boulder shatters floor."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- LEFT: Ten small harmless pebbles bouncing off calm line -->
      <line x1="64" y1="306" x2="366" y2="306" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <g fill="{pal["cream"]}" opacity="0.82">
        <circle cx="94" cy="146" r="10"/><circle cx="136" cy="192" r="11"/>
        <circle cx="178" cy="122" r="9"/><circle cx="216" cy="224" r="12"/>
        <circle cx="256" cy="158" r="10"/><circle cx="298" cy="208" r="11"/>
        <circle cx="122" cy="264" r="11"/><circle cx="192" cy="272" r="10"/>
        <circle cx="268" cy="276" r="12"/><circle cx="332" cy="242" r="9"/>
      </g>
      <!-- RIGHT: One massive boulder smashing completely through -->
      <polyline points="434,306 534,306 564,344 636,344 666,306 736,306"
                fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linejoin="round"/>
      <line x1="598" y1="84" x2="598" y2="176" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="8 7"/>
      {halo(600, 266, 82, pal["accent"], 0.45, 0.16)}
      <circle cx="600" cy="266" r="68" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <!-- Radial impact cracks -->
      <line x1="538" y1="316" x2="496" y2="378" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="662" y1="316" x2="704" y2="378" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s067_11(pal: dict) -> str:
    """Procrustean bed: rigid iron frame slicing an organic flowing golden wave."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Organic glowing curved wave overflowing both sides -->
      <path d="M 78 242 Q 178 142 292 222 Q 400 286 508 212 Q 618 142 722 246"
            fill="none" stroke="{pal["accent"]}" stroke-width="24" stroke-linecap="round" opacity="0.34"/>
      <path d="M 222 204 Q 400 278 578 204"
            fill="none" stroke="{pal["accent"]}" stroke-width="24" stroke-linecap="round"/>
      <!-- Rigid iron rectangular bed frame forcing fit -->
      <rect x="218" y="138" width="364" height="196" rx="4" fill="none" stroke="{pal["cream"]}" stroke-width="8"/>
      <line x1="218" y1="334" x2="218" y2="378" stroke="{pal["cream"]}" stroke-width="10"/>
      <line x1="582" y1="334" x2="582" y2="378" stroke="{pal["cream"]}" stroke-width="10"/>
      <!-- Harsh vertical cut dashed lines at edges -->
      <line x1="218" y1="88" x2="218" y2="138" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <line x1="582" y1="88" x2="582" y2="138" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
    ''')


def _s067_12(pal: dict) -> str:
    """Tinkering before theory: bird soaring effortlessly above rigid equation chalkboard."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Top expansive sky: graceful stylized bird soaring on luminous wind arcs -->
      <path d="M 88 188 Q 272 78 486 128 T 724 88" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 8" opacity="0.7"/>
      <g transform="translate(464, 118)">
        {halo(0, 0, 76, pal["accent"], 0.35, 0.14)}
        <path d="M -86 18 Q -34 -56 0 -6 Q 38 -56 96 14 Q 32 -16 0 18 Q -30 -16 -86 18 Z"
              fill="{pal["cream"]}"/>
      </g>
      <!-- Bottom muted rigid chalkboard of straight lines/angles -->
      <g transform="translate(216, 232)" opacity="0.58">
        <rect x="0" y="0" width="368" height="124" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <polygon points="56,96 146,96 56,36" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="184" y1="42" x2="324" y2="42" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="184" y1="70" x2="296" y2="70" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="184" y1="98" x2="314" y2="98" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
    ''')


def _s067_13(pal: dict) -> str:
    """Noise vs signal: chaotic jagged spikes pierced by smooth radiant ascending curve."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Chaotic jagged short-term noise needle spikes across frame -->
      <polyline points="56,288 82,196 108,334 134,158 160,312 186,184 212,326 238,142 264,296 290,168 316,304 342,134 368,266 394,154 420,284 446,122 472,254 498,138 524,264 550,96 576,228 602,112 628,236 654,84 680,192 706,104 736,164"
                fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.58" stroke-linejoin="round"/>
      <!-- Thick radiant smooth ascending true signal curve -->
      <path d="M 64 316 Q 286 286 446 214 T 736 108"
            fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      {halo(736, 108, 42, pal["accent"], 0.55, 0.22)}
      <circle cx="736" cy="108" r="14" fill="{pal["cream"]}"/>
      <!-- Calm anchor dots on the real trend -->
      <circle cx="242" cy="274" r="8" fill="{pal["cream"]}"/>
      <circle cx="486" cy="196" r="8" fill="{pal["cream"]}"/>
    ''')


SCENES_BY_BOOK = {
    30: [
        _s030_01, _s030_02, _s030_03, _s030_04,
        _s030_05, _s030_06, _s030_07, _s030_08,
    ],
    37: [
        _s037_01, _s037_02, _s037_03, _s037_04, _s037_05,
        _s037_06, _s037_07, _s037_08, _s037_09, _s037_10,
    ],
    47: [
        _s047_01, _s047_02, _s047_03, _s047_04, _s047_05,
        _s047_06, _s047_07, _s047_08, _s047_09, _s047_10,
    ],
    58: [
        _s058_01, _s058_02, _s058_03, _s058_04,
        _s058_05, _s058_06, _s058_07, _s058_08,
    ],
    67: [
        _s067_01, _s067_02, _s067_03, _s067_04, _s067_05,
        _s067_06, _s067_07, _s067_08, _s067_09, _s067_10,
        _s067_11, _s067_12, _s067_13,
    ],
}
