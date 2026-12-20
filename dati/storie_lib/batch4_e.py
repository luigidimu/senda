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
# BOOK 64 — Grit. Il potere della passione e della perseveranza (9 scenes)
# ==============================================================================


def _s064_01(pal: dict) -> str:
    """Passione e perseveranza: West Point mountain trail & lone steadfast climber."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Distant mountain ridges -->
      <polygon points="40,378 210,164 380,378" fill="{pal["shadow"]}" opacity="0.58"/>
      <polygon points="240,378 468,128 696,378" fill="{pal["shadow"]}" opacity="0.72"/>
      <polygon points="420,378 640,78 760,378" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2" stroke-opacity="0.24"/>
      <!-- Steep winding perseverance path -->
      <path d="M 86 378 C 190 350 220 296 318 272 C 420 248 452 204 542 184 C 594 172 618 132 640 94"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 8" stroke-linecap="round"/>
      <!-- Faded drop-out markers along the early climb -->
      <circle cx="196" cy="332" r="9" fill="{pal["muted"]}" opacity="0.45"/>
      <circle cx="292" cy="282" r="9" fill="{pal["muted"]}" opacity="0.38"/>
      <circle cx="408" cy="238" r="9" fill="{pal["muted"]}" opacity="0.32"/>
      <!-- Radiant summit beacon & flag -->
      {halo(640, 82, 58, pal["accent"], 0.5, 0.2)}
      <line x1="640" y1="82" x2="640" y2="146" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="640,82 706,102 640,122" fill="{pal["accent"]}"/>
      <!-- Steadfast climber figure near the ridge -->
      {figure(542, 134, pal["cream"], 0.62)}
      {star4(584, 96, 10, pal["accent_soft"])}
      {star4(498, 118, 8, pal["cream"])}
    ''')


def _s064_02(pal: dict) -> str:
    """Lo sforzo conta due volte: twin treadmills, steady effort outlasts raw sprint."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Flashy talent stopping early -->
      <g opacity="0.62">
        <line x1="92" y1="336" x2="312" y2="336" stroke="{pal["muted"]}" stroke-width="14" stroke-linecap="round"/>
        <circle cx="108" cy="336" r="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="296" cy="336" r="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="274" y1="332" x2="292" y2="216" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="248" y1="216" x2="310" y2="216" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <!-- Stopping figure stepping off -->
        {figure(154, 174, pal["muted"], 0.78)}
        <!-- Fading initial burst spark -->
        <circle cx="212" cy="118" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 5"/>
        {star4(212, 118, 12, pal["muted"])}
      </g>
      <!-- RIGHT: Steady effort running on glowing treadmill driving a rising flywheel -->
      <g>
        {halo(604, 146, 84, pal["accent"], 0.42, 0.14)}
        <!-- Rising energy progress bars -->
        <rect x="466" y="132" width="18" height="44" rx="5" fill="{pal["accent_soft"]}" opacity="0.7"/>
        <rect x="494" y="108" width="18" height="68" rx="5" fill="{pal["accent_soft"]}"/>
        <rect x="522" y="76" width="18" height="100" rx="5" fill="{pal["accent"]}"/>
        <!-- Treadmill deck -->
        <line x1="484" y1="336" x2="708" y2="336" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
        <circle cx="502" cy="336" r="11" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="690" cy="336" r="11" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="670" y1="332" x2="688" y2="212" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="644" y1="212" x2="706" y2="212" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <!-- Motion lines -->
        <line x1="454" y1="252" x2="508" y2="252" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="436" y1="274" x2="496" y2="274" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6" stroke-linecap="round"/>
        {figure(590, 174, pal["cream"], 0.78)}
        <!-- Connected double-effort gear -->
        {gear(696, 134, 34, 25, 10, pal["accent"], pal["bg_dark"], pal["cream"])}
      </g>
    ''')


def _s064_03(pal: dict) -> str:
    """L'interesse viene prima: Rouen lunch dish igniting a golden aroma spiral of curiosity."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Warm cafe table -->
      <rect x="184" y="302" width="432" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="386" y="318" width="28" height="54" fill="{pal["shadow"]}"/>
      <rect x="320" y="362" width="160" height="12" rx="5" fill="{pal["muted"]}" opacity="0.7"/>
      <!-- Glowing silver/cream serving cloche lifted slightly -->
      <ellipse cx="400" cy="296" rx="136" ry="12" fill="{pal["muted"]}" opacity="0.45"/>
      <path d="M 284 294 A 116 116 0 0 1 516 294 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="400" cy="172" r="14" fill="{pal["accent"]}"/>
      <!-- Curling aroma ribbons transforming into a glowing star spark -->
      {halo(400, 102, 74, pal["accent"], 0.45, 0.16)}
      <path d="M 354 216 C 328 176 378 148 398 112" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 446 216 C 472 176 422 148 402 112" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 400 222 C 384 188 416 164 400 124" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.8"/>
      {star4(400, 96, 26, pal["accent"])}
      {star4(400, 96, 12, pal["cream"])}
      <!-- Side accent utensils (abstract) -->
      <line x1="224" y1="264" x2="224" y2="298" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.7"/>
      <circle cx="224" cy="252" r="10" fill="{pal["muted"]}" opacity="0.7"/>
      <line x1="576" y1="248" x2="576" y2="298" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.7"/>
      <polygon points="566,248 586,248 576,226" fill="{pal["accent_soft"]}"/>
    ''')


def _s064_04(pal: dict) -> str:
    """Pratica con intenzione: flat mindless playthrough vs focused four-key metronome loop."""
    white_left = "".join(
        f'<rect x="{74 + i * 38}" y="232" width="34" height="122" rx="4" fill="{pal["cream"]}" opacity="0.46"/>'
        for i in range(7)
    )
    black_left = "".join(
        f'<rect x="{96 + i * 38}" y="232" width="22" height="72" rx="3" fill="{pal["shadow"]}"/>'
        for i in (0, 1, 3, 4, 5)
    )
    white_right = "".join(
        f'<rect x="{454 + i * 38}" y="232" width="34" height="122" rx="4" fill="{pal["accent"] if i in (2, 3, 4) else pal["cream"]}" opacity="{1.0 if i in (2, 3, 4) else 0.72}"/>'
        for i in range(7)
    )
    black_right = "".join(
        f'<rect x="{476 + i * 38}" y="232" width="22" height="72" rx="3" fill="{pal["shadow"]}"/>'
        for i in (0, 1, 3, 4, 5)
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: mindless full run -->
      <g opacity="0.72">
        <path d="M 78 164 Q 142 132 206 164 T 334 164" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="78" y1="196" x2="328" y2="196" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 6"/>
        {white_left}
        {black_left}
      </g>
      <!-- RIGHT: deliberate focused repetition loop & metronome -->
      <g>
        {halo(586, 152, 86, pal["accent"], 0.44, 0.14)}
        <!-- Metronome trapezoid -->
        <polygon points="560,192 612,192 598,92 574,92" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="586" y1="184" x2="624" y2="108" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="614" cy="128" r="10" fill="{pal["accent"]}"/>
        <!-- Repeating focus bracket around 3 keys -->
        <path d="M 526 218 L 526 206 L 644 206 L 644 218" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        {white_right}
        {black_right}
        <!-- Tight precision focus ring -->
        <circle cx="585" cy="316" r="44" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
      </g>
    ''')


def _s064_05(pal: dict) -> str:
    """Uno scopo più grande: the three stonemasons (brick, arch wall, radiant cathedral)."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Pedestal 1: Laying a brick -->
      <g transform="translate(152, 0)">
        <rect x="-56" y="316" width="112" height="56" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="-32" y="290" width="64" height="26" rx="4" fill="{pal["muted"]}"/>
        {figure(0, 178, pal["muted"], 0.62)}
      </g>
      <!-- Pedestal 2: Building a wall / arch -->
      <g transform="translate(400, 0)">
        <rect x="-64" y="266" width="128" height="106" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" stroke-opacity="0.5"/>
        <path d="M -38 266 L -38 214 A 38 38 0 0 1 38 214 L 38 266" fill="none" stroke="{pal["cream"]}" stroke-width="10" opacity="0.72"/>
        {figure(0, 212, pal["cream"], 0.62)}
      </g>
      <!-- Pedestal 3: Building a radiant cathedral -->
      <g transform="translate(642, 0)">
        {halo(0, 140, 94, pal["accent"], 0.48, 0.16)}
        <rect x="-72" y="196" width="144" height="176" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <polygon points="-78,196 0,92 78,196" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <!-- Rose window -->
        <circle cx="0" cy="186" r="34" fill="{pal["accent"]}"/>
        <circle cx="0" cy="186" r="20" fill="{pal["bg_dark"]}"/>
        {star4(0, 186, 20, pal["cream"])}
        {figure(0, 250, pal["cream"], 0.64)}
      </g>
      <!-- Rising connecting arc -->
      <path d="M 152 134 Q 400 42 642 64" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.72"/>
    ''')


def _s064_06(pal: dict) -> str:
    """La regola della cosa difficile: unbroken season ring spanning dips to the finish flag."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Large season arc ring -->
      <circle cx="400" cy="212" r="144" fill="{pal["shadow"]}" fill-opacity="0.45" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 8"/>
      <!-- Four season dividers -->
      <line x1="400" y1="54" x2="400" y2="86" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <line x1="558" y1="212" x2="526" y2="212" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <line x1="400" y1="370" x2="400" y2="338" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <line x1="242" y1="212" x2="274" y2="212" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <!-- Full committed golden ring -->
      <path d="M 400 68 A 144 144 0 1 1 392 68.2" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Inner wavy effort path representing tough weeks kept going -->
      <path d="M 294 224 C 324 186 350 258 386 220 C 420 184 446 250 484 198"
            fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="294" cy="224" r="10" fill="{pal["cream"]}"/>
      <circle cx="386" cy="220" r="8" fill="{pal["accent_soft"]}"/>
      <circle cx="484" cy="198" r="12" fill="{pal["accent"]}"/>
      <!-- Season-end checkmark badge at top -->
      {halo(400, 68, 42, pal["accent"], 0.5, 0.2)}
      {checkmark(400, 68, 22, pal["accent"], pal["cream"])}
      <!-- Forbidden early-exit arrows crossed softly inside bottom -->
      <circle cx="400" cy="298" r="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="392" y1="290" x2="408" y2="306" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="408" y1="290" x2="392" y2="306" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s064_07(pal: dict) -> str:
    """La speranza che si muove: passive dice & closed book vs active plan & ascending steps."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Passive hope (closed book + luck die) -->
      <g opacity="0.62">
        <rect x="116" y="254" width="176" height="44" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="116" y1="274" x2="292" y2="274" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Tumbling die above -->
        <rect x="172" y="136" width="64" height="64" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(-16 204 168)"/>
        <circle cx="192" cy="158" r="5" fill="{pal["muted"]}"/>
        <circle cx="216" cy="178" r="5" fill="{pal["muted"]}"/>
        <circle cx="204" cy="168" r="5" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Active agency (open study book + rising steps + upward arrow) -->
      <g>
        {halo(592, 166, 98, pal["accent"], 0.42, 0.14)}
        <!-- Ascending plan steps -->
        <rect x="466" y="298" width="52" height="70" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <rect x="526" y="252" width="52" height="116" rx="4" fill="{pal["shadow"]}" stroke="{pal["accent_soft"]}" stroke-width="2.5"/>
        <rect x="586" y="206" width="52" height="162" rx="4" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <rect x="646" y="156" width="52" height="212" rx="4" fill="{pal["accent"]}"/>
        <!-- Sweeping action arrow -->
        <path d="M 464 252 Q 556 176 668 106" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="682,98 654,102 668,124" fill="{pal["cream"]}"/>
        <!-- Glowing beacon -->
        {star4(672, 92, 16, pal["accent"])}
      </g>
    ''')


def _s064_08(pal: dict) -> str:
    """Esigenti ma al fianco: high elevated target ring + coach standing shoulder to shoulder."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Elevated high standard crossbar & target ring -->
      <line x1="168" y1="108" x2="632" y2="108" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="10 8" opacity="0.45"/>
      {halo(400, 108, 56, pal["accent"], 0.5, 0.18)}
      <circle cx="400" cy="108" r="28" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <circle cx="400" cy="108" r="10" fill="{pal["accent"]}"/>
      <!-- Coach & athlete standing together on level floor -->
      {figure(322, 198, pal["cream"], 0.94)}
      {figure(476, 214, pal["accent_soft"], 0.84)}
      <!-- Supportive connecting golden arc behind shoulders -->
      <path d="M 304 264 Q 400 218 494 274" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Twin vertical growth sightlines aiming up at the high bar -->
      <line x1="322" y1="162" x2="380" y2="120" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.65"/>
      <line x1="476" y1="176" x2="420" y2="120" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.8"/>
    ''')


def _s064_09(pal: dict) -> str:
    """La cultura allena la tenacia: stadium floodlights over aligned team surging uphill."""
    return wrap_svg(f'''
      <!-- Stadium searchlight cones -->
      <polygon points="84,38 148,38 358,380 184,380" fill="{pal["cream"]}" opacity="0.08"/>
      <polygon points="652,38 716,38 616,380 442,380" fill="{pal["cream"]}" opacity="0.08"/>
      <!-- Rising angled field yard-lines -->
      <polygon points="40,396 760,264 760,412 40,412" fill="{pal["shadow"]}" opacity="0.8"/>
      <line x1="40" y1="396" x2="760" y2="264" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="160" y1="412" x2="294" y2="348" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28"/>
      <line x1="340" y1="412" x2="466" y2="318" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28"/>
      <line x1="520" y1="412" x2="646" y2="285" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28"/>
      <!-- Aligned team moving upward together -->
      {figure(236, 260, pal["muted"], 0.6)}
      {figure(346, 238, pal["accent_soft"], 0.68)}
      {figure(464, 212, pal["cream"], 0.76)}
      {figure(592, 184, pal["accent"], 0.84)}
      <!-- Top shared standard bar -->
      <path d="M 196 156 L 642 78" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      {halo(664, 74, 34, pal["accent"], 0.5, 0.2)}
      {star4(664, 74, 18, pal["cream"])}
    ''')


# ==============================================================================
# BOOK 73 — Essentialism (Greg McKeown) — 9 scenes
# ==============================================================================


def _s073_01(pal: dict) -> str:
    """Meno, ma meglio: cluttered panel vs iconic Dieter Rams minimalist dial."""
    dots = "".join(
        f'<rect x="{96 + (i % 5) * 44}" y="{134 + (i // 5) * 44}" width="26" height="26" rx="{4 if i % 2 == 0 else 13}" fill="{pal["muted"]}" opacity="0.58"/>'
        for i in range(20)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Overcrowded confusing control box -->
      <g opacity="0.7">
        <rect x="76" y="108" width="256" height="218" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {dots}
      </g>
      <!-- RIGHT: Minimalist iconic Braun-inspired object -->
      <g>
        {halo(600, 218, 124, pal["accent"], 0.42, 0.14)}
        <rect x="468" y="108" width="264" height="218" rx="22" fill="{pal["cream"]}"/>
        <!-- Speaker perforation lines -->
        {"".join(f'<line x1="504" y1="{y}" x2="578" y2="{y}" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.32"/>' for y in range(154, 286, 22))}
        <!-- One essential luminous dial -->
        <circle cx="654" cy="217" r="46" fill="{pal["shadow"]}"/>
        <circle cx="654" cy="217" r="34" fill="{pal["accent"]}"/>
        <line x1="654" y1="217" x2="674" y2="195" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def _s073_02(pal: dict) -> str:
    """Ogni sì è una rinuncia: open warm home window vs closing door of tradeoff."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: Radiant open doorway (family / cradle) -->
      <rect x="116" y="88" width="194" height="284" rx="10" fill="{pal["accent"]}" fill-opacity="0.16" stroke="{pal["accent"]}" stroke-width="4"/>
      {halo(213, 228, 72, pal["accent"], 0.45, 0.16)}
      <!-- Abstract glowing cradle / moon home icon -->
      <path d="M 164 252 Q 213 292 262 252" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="213" cy="222" r="24" fill="{pal["accent"]}"/>
      <!-- Right: Dim closing meeting doorway (briefcase / clock) -->
      <g opacity="0.62">
        <rect x="490" y="88" width="194" height="284" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <!-- Perspective receding door slab -->
        <polygon points="490,88 576,120 576,340 490,372" fill="{pal["muted"]}" opacity="0.52"/>
        <!-- Briefcase outline -->
        <rect x="598" y="216" width="60" height="44" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <path d="M 616 216 L 616 204 L 640 204 L 640 216" fill="none" stroke="{pal["muted"]}" stroke-width="3.5"/>
      </g>
      <!-- Center decision pivot figure -->
      {figure(400, 186, pal["cream"], 0.88)}
      <line x1="340" y1="312" x2="262" y2="312" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <line x1="460" y1="312" x2="518" y2="312" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
    ''')


def _s073_03(pal: dict) -> str:
    """La regola del 90%: sieve filtering out dim 70% circles so only the radiant gem lands."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Incoming mixed circles above funnel -->
      <circle cx="316" cy="84" r="20" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="378" cy="64" r="16" fill="{pal["muted"]}" opacity="0.45"/>
      <circle cx="448" cy="92" r="22" fill="{pal["muted"]}" opacity="0.52"/>
      <circle cx="512" cy="70" r="15" fill="{pal["muted"]}" opacity="0.4"/>
      {star4(400, 114, 24, pal["accent"])}
      <!-- Funnel / fine sieve -->
      <polygon points="248,150 552,150 456,232 344,232" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="344" y1="232" x2="456" y2="232" stroke="{pal["accent"]}" stroke-width="6"/>
      <!-- Filtered-out 70% circles rolling off to left waste tray -->
      <path d="M 278 190 Q 204 226 176 312" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      <circle cx="152" cy="348" r="18" fill="{pal["muted"]}" opacity="0.45"/>
      <circle cx="194" cy="348" r="16" fill="{pal["muted"]}" opacity="0.38"/>
      <circle cx="232" cy="348" r="14" fill="{pal["muted"]}" opacity="0.32"/>
      <!-- Single radiant 90%+ diamond landing on clean pedestal -->
      {halo(400, 314, 56, pal["accent"], 0.48, 0.18)}
      <line x1="400" y1="240" x2="400" y2="282" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 5"/>
      <polygon points="400,282 430,312 400,342 370,312" fill="{pal["accent"]}"/>
      <rect x="336" y="352" width="128" height="26" rx="6" fill="{pal["cream"]}"/>
    ''')


def _s073_04(pal: dict) -> str:
    """Dire no con eleganza: tangled anxious bubble vs crisp respectful vertical boundary."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Vague anxious reply -->
      <g opacity="0.65">
        <path d="M 88 148 Q 124 108 176 132 Q 238 96 292 146 Q 318 202 272 246 Q 214 276 154 248 Q 92 262 88 198 Z"
              fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="122,188 156,164 188,208 220,162 256,198 282,174"
                  fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="132" cy="296" r="14" fill="{pal["muted"]}" opacity="0.5"/>
        <circle cx="268" cy="296" r="14" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Graceful crisp firm boundary creating trust -->
      <g>
        {halo(600, 198, 92, pal["accent"], 0.36, 0.12)}
        {figure(516, 178, pal["cream"], 0.78)}
        {figure(684, 178, pal["accent_soft"], 0.78)}
        <!-- Crisp graceful vertical shield line -->
        <line x1="600" y1="104" x2="600" y2="338" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="600" cy="104" r="12" fill="{pal["accent"]}"/>
        <!-- Warm respectful trust arc above -->
        <path d="M 526 132 Q 600 84 674 132" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6"/>
      </g>
    ''')


def _s073_05(pal: dict) -> str:
    """Lascia un margine: packed schedule cracking under a jolt vs buffered blocks absorbing it."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- TOP ROW: Zero margin, one tiny bump shatters alignment -->
      <g transform="translate(0, 0)">
        <rect x="78" y="102" width="144" height="58" rx="8" fill="{pal["muted"]}" opacity="0.65"/>
        <rect x="226" y="102" width="144" height="58" rx="8" fill="{pal["muted"]}" opacity="0.65"/>
        <!-- Shockwave crack at center -->
        <polygon points="374,90 402,118 386,136 414,172 374,148 392,130" fill="{pal["accent"]}"/>
        <rect x="418" y="114" width="144" height="58" rx="8" fill="{pal["muted"]}" opacity="0.48" transform="rotate(5 490 143)"/>
        <rect x="568" y="128" width="144" height="58" rx="8" fill="{pal["muted"]}" opacity="0.34" transform="rotate(10 640 157)"/>
      </g>
      <!-- Subtle horizontal divider -->
      <line x1="78" y1="224" x2="722" y2="224" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.24"/>
      <!-- BOTTOM ROW: Generous cushion buffers absorbing the bump calmly -->
      <g>
        <rect x="78" y="268" width="128" height="62" rx="10" fill="{pal["cream"]}"/>
        <!-- Soft cushion buffer -->
        <rect x="218" y="274" width="84" height="50" rx="25" fill="{pal["accent"]}" fill-opacity="0.24" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
        <rect x="314" y="268" width="128" height="62" rx="10" fill="{pal["cream"]}"/>
        <!-- Soft cushion buffer receiving small shock spark smoothly -->
        <rect x="454" y="274" width="128" height="50" rx="25" fill="{pal["accent"]}" fill-opacity="0.3" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="518" cy="299" r="10" fill="{pal["accent"]}"/>
        <rect x="594" y="268" width="128" height="62" rx="10" fill="{pal["cream"]}"/>
      </g>
      {checkmark(658, 299, 18, pal["accent"], pal["cream"])}
    ''')


def _s073_06(pal: dict) -> str:
    """Rendi automatico l'essenziale: Michael Phelps goggles filled with water, calm stroke rhythm."""
    return wrap_svg(f'''
      <!-- Pool lane perspective -->
      <polygon points="0,412 248,142 552,142 800,412" fill="{pal["shadow"]}" opacity="0.7"/>
      <line x1="150" y1="412" x2="310" y2="142" stroke="{pal["muted"]}" stroke-width="3" opacity="0.32"/>
      <line x1="650" y1="412" x2="490" y2="142" stroke="{pal["muted"]}" stroke-width="3" opacity="0.32"/>
      <!-- Glowing touch-pad wall at the far horizon -->
      <rect x="262" y="128" width="276" height="18" rx="4" fill="{pal["accent"]}"/>
      <!-- Center rhythmic stroke guide line leading blind to the wall -->
      <path d="M 400 412 L 400 148" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <circle cx="400" cy="364" r="7" fill="{pal["cream"]}"/>
      <circle cx="400" cy="316" r="6" fill="{pal["cream"]}" opacity="0.88"/>
      <circle cx="400" cy="268" r="5" fill="{pal["accent_soft"]}"/>
      <circle cx="400" cy="222" r="4.5" fill="{pal["accent"]}"/>
      <!-- Foreground stylized swimming goggles filled with dark water ripples -->
      {halo(400, 232, 146, pal["accent"], 0.34, 0.08)}
      <rect x="206" y="182" width="176" height="106" rx="48" fill="{pal["shadow"]}" fill-opacity="0.82" stroke="{pal["cream"]}" stroke-width="5"/>
      <rect x="418" y="182" width="176" height="106" rx="48" fill="{pal["shadow"]}" fill-opacity="0.82" stroke="{pal["cream"]}" stroke-width="5"/>
      <line x1="382" y1="234" x2="418" y2="234" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Water meniscus waves inside goggles -->
      <path d="M 220 242 Q 260 226 294 242 T 368 242" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3.5"/>
      <path d="M 432 246 Q 472 230 506 246 T 580 246" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3.5"/>
    ''')


def _s073_07(pal: dict) -> str:
    """Il gioco accende la mente creativa: basketball arc & doodle turning into an insight spark."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 350, True)}
      <!-- LEFT: Rigid stuck slide layout -->
      <g opacity="0.58">
        <rect x="78" y="118" width="214" height="164" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="108" y="148" width="154" height="22" rx="4" fill="{pal["muted"]}" opacity="0.6"/>
        <rect x="108" y="186" width="120" height="14" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="108" y="216" width="140" height="14" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="108" y="246" width="90" height="14" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
      </g>
      <!-- RIGHT: Playful basketball hoop arc igniting lightbulb starburst -->
      <g>
        <!-- Backboard & rim -->
        <rect x="614" y="118" width="94" height="72" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="640" y="148" width="42" height="32" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="598" y1="190" x2="660" y2="190" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M 604 190 L 614 234 L 644 234 L 654 190" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 4"/>
        <!-- Bouncing playful dotted arc -->
        <path d="M 412 316 Q 512 42 628 168" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 8"/>
        <!-- Basketball orb -->
        <circle cx="436" cy="288" r="24" fill="{pal["accent"]}"/>
        <path d="M 412 288 Q 436 274 460 288" fill="none" stroke="{pal["shadow"]}" stroke-width="2.5"/>
        <!-- Insight lightbulb star exploding at apex -->
        {halo(526, 126, 56, pal["accent"], 0.5, 0.2)}
        {star4(526, 126, 26, pal["cream"])}
        {star4(564, 92, 10, pal["accent"])}
      </g>
    ''')


def _s073_08(pal: dict) -> str:
    """Proteggi il sonno come priorità: crescent moon & serene bed recharging the mind column."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Night arch halo behind bed -->
      <path d="M 118 368 A 282 282 0 0 1 682 368" fill="{pal["shadow"]}" fill-opacity="0.52"/>
      <!-- Glowing crescent moon -->
      <circle cx="242" cy="142" r="46" fill="{pal["accent"]}"/>
      <circle cx="262" cy="128" r="42" fill="{pal["bg_mid"]}"/>
      {star4(174, 112, 10, pal["cream"])}
      {star4(328, 96, 8, pal["accent_soft"])}
      {star4(516, 104, 12, pal["cream"])}
      <!-- Minimalist calm bed & sleeping silhouette -->
      <rect x="136" y="298" width="336" height="24" rx="8" fill="{pal["cream"]}"/>
      <rect x="136" y="268" width="22" height="100" rx="6" fill="{pal["cream"]}"/>
      <rect x="450" y="322" width="22" height="46" rx="4" fill="{pal["muted"]}"/>
      <rect x="166" y="274" width="66" height="24" rx="10" fill="{pal["accent_soft"]}"/>
      <circle cx="204" cy="262" r="18" fill="{pal["cream"]}"/>
      <path d="M 232 296 Q 312 252 440 296 Z" fill="{pal["muted"]}" opacity="0.72"/>
      <!-- Towering vertical recharging battery column beside bed -->
      {halo(604, 218, 96, pal["accent"], 0.42, 0.12)}
      <rect x="576" y="96" width="56" height="16" rx="4" fill="{pal["cream"]}"/>
      <rect x="546" y="112" width="116" height="256" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="562" y="292" width="84" height="58" rx="8" fill="{pal["accent"]}"/>
      <rect x="562" y="220" width="84" height="58" rx="8" fill="{pal["accent"]}"/>
      <rect x="562" y="148" width="84" height="58" rx="8" fill="{pal["accent_soft"]}"/>
    ''')


def _s073_09(pal: dict) -> str:
    """Rimuovi il collo di bottiglia: lightening the slowest hiker's oversized backpack."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Mountain trail rising gently -->
      <path d="M 40 356 L 760 248 L 760 412 L 40 412 Z" fill="{pal["shadow"]}" opacity="0.68"/>
      <line x1="40" y1="356" x2="760" y2="248" stroke="{pal["cream"]}" stroke-width="3" opacity="0.4"/>
      <!-- Three hikers ahead moving briskly once bottleneck clears -->
      {figure(582, 168, pal["cream"], 0.62)}
      {figure(476, 184, pal["cream"], 0.62)}
      {figure(372, 200, pal["cream"], 0.62)}
      <!-- Last hiker with oversized pack being relieved -->
      {figure(208, 224, pal["accent"], 0.68)}
      <!-- Heavy boulder-pack silhouette -->
      <rect x="134" y="232" width="60" height="72" rx="14" fill="{pal["muted"]}" opacity="0.62" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Upward glowing arc lifting heavy excess blocks away -->
      <path d="M 164 218 L 164 114" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="7 6"/>
      <polygon points="164,94 148,120 180,120" fill="{pal["accent"]}"/>
      <rect x="116" y="128" width="32" height="32" rx="6" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="180" y="136" width="28" height="28" rx="6" fill="{pal["muted"]}" opacity="0.42"/>
      <!-- Forward momentum chevrons along the trail -->
      <polyline points="264,296 286,282 264,268" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="638,236 660,222 638,208" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="672,231 694,217 672,203" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity="0.8"/>
    ''')


# ==============================================================================
# BOOK 85 — Good Strategy Bad Strategy (Richard Rumelt) — 10 scenes
# ==============================================================================


def _s085_01(pal: dict) -> str:
    """Il nucleo di una strategia: station coffee bar clearing morning bottleneck cleanly."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Train arrival arrow at far left -->
      <rect x="64" y="196" width="146" height="84" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="86" y="216" width="44" height="30" rx="4" fill="{pal["accent_soft"]}" opacity="0.65"/>
      <rect x="142" y="216" width="44" height="30" rx="4" fill="{pal["accent_soft"]}" opacity="0.65"/>
      <circle cx="98" cy="286" r="10" fill="{pal["muted"]}"/>
      <circle cx="176" cy="286" r="10" fill="{pal["muted"]}"/>
      <!-- Center express espresso bar counter (the coherent action) -->
      {halo(400, 186, 98, pal["accent"], 0.42, 0.14)}
      <rect x="292" y="246" width="216" height="128" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Sleek espresso machine -->
      <rect x="342" y="144" width="116" height="102" rx="10" fill="{pal["cream"]}"/>
      <rect x="364" y="168" width="72" height="22" rx="4" fill="{pal["shadow"]}"/>
      <rect x="386" y="196" width="28" height="24" rx="3" fill="{pal["accent"]}"/>
      <!-- Three swift aligned espresso cups flowing right onto express lane -->
      <line x1="224" y1="304" x2="736" y2="304" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <g transform="translate(556, 250)">
        <rect x="0" y="0" width="42" height="44" rx="6" fill="{pal["accent"]}"/>
        <rect x="64" y="0" width="42" height="44" rx="6" fill="{pal["cream"]}"/>
        <rect x="128" y="0" width="42" height="44" rx="6" fill="{pal["accent"]}"/>
      </g>
      <polygon points="750,304 720,286 720,322" fill="{pal["accent"]}"/>
    ''')


def _s085_02(pal: dict) -> str:
    """Un obiettivo non è una strategia: flashy lofty flag vs solid brick wall blocking the road."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Lofty wish flag floating disconnected high above -->
      {halo(562, 108, 66, pal["accent"], 0.4, 0.12)}
      <line x1="562" y1="74" x2="562" y2="174" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="562,74 646,102 562,130" fill="{pal["accent"]}"/>
      <!-- Presenter / figure cheering left -->
      {figure(148, 224, pal["cream"], 0.78)}
      <path d="M 192 224 Q 344 108 504 114" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 8" opacity="0.5"/>
      <!-- Massive solid dark brick obstacle wall blocking ground reality -->
      <rect x="336" y="216" width="166" height="160" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="336" y1="256" x2="502" y2="256" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="336" y1="296" x2="502" y2="296" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="336" y1="336" x2="502" y2="336" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="418" y1="216" x2="418" y2="256" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="378" y1="256" x2="378" y2="296" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="458" y1="256" x2="458" y2="296" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="418" y1="296" x2="418" y2="336" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Ground path dead-ending squarely at the wall -->
      <line x1="208" y1="348" x2="320" y2="348" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="310" y1="334" x2="326" y2="362" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
    ''')


def _s085_03(pal: dict) -> str:
    """Attenti alle parole vuote: giant hollow hot-air balloon of empty rings above puzzled figures."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Giant ornate hollow buzzword balloon -->
      <ellipse cx="400" cy="166" rx="136" ry="104" fill="{pal["shadow"]}" fill-opacity="0.45" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <!-- Hollow empty floating rings inside (fluff) -->
      <circle cx="352" cy="144" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.34"/>
      <circle cx="436" cy="152" r="32" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.42"/>
      <circle cx="386" cy="206" r="18" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.48"/>
      <!-- Thin strings trailing to tiny empty basket -->
      <line x1="346" y1="254" x2="378" y2="288" stroke="{pal["muted"]}" stroke-width="2"/>
      <line x1="454" y1="254" x2="422" y2="288" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="374" y="288" width="52" height="26" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Three small puzzled figures below pointing in opposite directions -->
      {figure(208, 286, pal["muted"], 0.48)}
      {figure(400, 326, pal["cream"], 0.34)}
      {figure(592, 286, pal["muted"], 0.48)}
      <line x1="184" y1="286" x2="124" y2="286" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <line x1="616" y1="286" x2="676" y2="286" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
    ''')


def _s085_04(pal: dict) -> str:
    """Scegliere vuol dire rinunciare: overflowing messy menu stack vs one iconic curated plate."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Overstuffed chaotic menu stack -->
      <g opacity="0.64">
        <rect x="98" y="286" width="212" height="28" rx="8" fill="{pal["muted"]}"/>
        <rect x="116" y="248" width="186" height="26" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(-4 209 261)"/>
        <rect x="108" y="206" width="194" height="26" rx="8" fill="{pal["muted"]}" opacity="0.8" transform="rotate(6 205 219)"/>
        <rect x="128" y="164" width="164" height="26" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(-7 210 177)"/>
        <rect x="138" y="122" width="144" height="26" rx="8" fill="{pal["muted"]}" opacity="0.6" transform="rotate(8 210 135)"/>
      </g>
      <!-- RIGHT: One signature dish on a crisp elevated plate -->
      <g>
        {halo(600, 224, 114, pal["accent"], 0.44, 0.14)}
        <ellipse cx="600" cy="276" rx="124" ry="26" fill="{pal["cream"]}"/>
        <ellipse cx="600" cy="270" rx="84" ry="15" fill="{pal["shadow"]}" opacity="0.22"/>
        <!-- Radiant curated centerpiece dome -->
        <circle cx="600" cy="242" r="38" fill="{pal["accent"]}"/>
        <ellipse cx="600" cy="200" rx="16" ry="8" fill="{pal["cream"]}"/>
        {star4(600, 146, 20, pal["accent"])}
        {star4(524, 178, 9, pal["cream"])}
        {star4(674, 172, 10, pal["accent_soft"])}
      </g>
    ''')


def _s085_05(pal: dict) -> str:
    """Trova la leva: David's sling stone arcing toward the lone weak spot on giant silhouette."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Looming armored giant shadow on the right -->
      <g opacity="0.88">
        <rect x="524" y="138" width="148" height="196" rx="34" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="598" cy="108" r="44" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="540" y="334" width="44" height="42" fill="{pal["shadow"]}"/>
        <rect x="612" y="334" width="44" height="42" fill="{pal["shadow"]}"/>
      </g>
      <!-- Single vulnerable leverage target spot glowing on the giant's brow -->
      {halo(576, 104, 34, pal["accent"], 0.65, 0.25)}
      <circle cx="576" cy="104" r="10" fill="{pal["accent"]}"/>
      <!-- Small agile figure on left -->
      {figure(154, 248, pal["cream"], 0.68)}
      <!-- Crisp high parabolic sling stone trajectory -->
      <path d="M 184 238 Q 378 24 562 100" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="10 8"/>
      <circle cx="424" cy="96" r="12" fill="{pal["cream"]}"/>
      {star4(576, 104, 18, pal["cream"])}
    ''')


def _s085_06(pal: dict) -> str:
    """Parti dalla diagnosi: scattered crossed-out pills vs stethoscope revealing true root."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 360, True)}
      <!-- LEFT: Random scattered pills crossed out -->
      <g opacity="0.62">
        <rect x="92" y="138" width="52" height="106" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="168" y="172" width="52" height="72" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="244" y="124" width="52" height="120" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="92" y1="296" x2="296" y2="108" stroke="{pal["muted"]}" stroke-width="4" opacity="0.7"/>
      </g>
      <!-- RIGHT: Focused stethoscope diagnosis hitting root pulse below surface -->
      <g>
        <!-- Surface line separating symptom from root cause -->
        <line x1="406" y1="226" x2="736" y2="226" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.35"/>
        <!-- Stethoscope arc descending cleanly -->
        <path d="M 484 102 C 484 188 576 188 576 102" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="484" cy="96" r="10" fill="{pal["cream"]}"/>
        <circle cx="576" cy="96" r="10" fill="{pal["cream"]}"/>
        <path d="M 530 166 C 530 232 612 246 612 288" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Glowing root cause node revealed below -->
        {halo(612, 298, 56, pal["accent"], 0.55, 0.22)}
        <circle cx="612" cy="298" r="24" fill="{pal["accent"]}"/>
        <polyline points="562,298 584,298 596,274 612,322 626,286 638,298 662,298"
                  fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
    ''')


def _s085_07(pal: dict) -> str:
    """Gli obiettivi intermedi: NASA orbital stepping stones arcing cleanly to the Moon."""
    return wrap_svg(f'''
      <!-- Earth horizon arc bottom-left -->
      <circle cx="96" cy="488" r="218" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-opacity="0.48"/>
      <!-- Radiant Moon at top-right -->
      {halo(664, 114, 78, pal["accent"], 0.45, 0.16)}
      <circle cx="664" cy="114" r="46" fill="{pal["cream"]}"/>
      <circle cx="648" cy="98" r="9" fill="{pal["muted"]}" opacity="0.28"/>
      <circle cx="678" cy="130" r="12" fill="{pal["muted"]}" opacity="0.22"/>
      <!-- Curved orbital trajectory linking intermediate milestones -->
      <path d="M 192 292 C 266 208 338 258 418 192 C 492 132 560 156 616 124"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 8"/>
      <!-- Three clear proximate milestone nodes -->
      <circle cx="246" cy="252" r="22" fill="{pal["shadow"]}" stroke="{pal["accent_soft"]}" stroke-width="4"/>
      <circle cx="246" cy="252" r="8" fill="{pal["cream"]}"/>
      <circle cx="388" cy="212" r="26" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      {checkmark(388, 212, 16, pal["accent"], pal["cream"])}
      <circle cx="526" cy="152" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="526,136 538,162 514,162" fill="{pal["accent"]}"/>
      <!-- Star accents -->
      {star4(328, 102, 10, pal["cream"])}
      {star4(472, 76, 8, pal["accent_soft"])}
      {star4(174, 148, 9, pal["muted"])}
    ''')


def _s085_08(pal: dict) -> str:
    """I sistemi ad anello debole: sturdy thick chain links interrupted by one fragile glowing link."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Strong oversized chain links left -->
      <rect x="64" y="182" width="118" height="68" rx="34" fill="none" stroke="{pal["cream"]}" stroke-width="18"/>
      <rect x="156" y="182" width="118" height="68" rx="34" fill="none" stroke="{pal["muted"]}" stroke-width="18"/>
      <rect x="248" y="182" width="104" height="68" rx="34" fill="none" stroke="{pal["cream"]}" stroke-width="18"/>
      <!-- Weak hairline link right at the center with alert halo -->
      {halo(400, 216, 74, pal["accent"], 0.55, 0.2)}
      <rect x="348" y="196" width="104" height="40" rx="20" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="12 6"/>
      <!-- Strong oversized chain links right -->
      <rect x="448" y="182" width="104" height="68" rx="34" fill="none" stroke="{pal["cream"]}" stroke-width="18"/>
      <rect x="526" y="182" width="118" height="68" rx="34" fill="none" stroke="{pal["muted"]}" stroke-width="18"/>
      <rect x="618" y="182" width="118" height="68" rx="34" fill="none" stroke="{pal["cream"]}" stroke-width="18"/>
      <!-- Magnifying focus chevron below weak link -->
      <line x1="400" y1="264" x2="400" y2="334" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <circle cx="400" cy="346" r="14" fill="{pal["accent"]}"/>
      <circle cx="400" cy="346" r="5" fill="{pal["cream"]}"/>
    ''')


def _s085_09(pal: dict) -> str:
    """Cavalca l'onda del cambiamento: old brick shelf sinking vs agile craft riding huge crest."""
    return wrap_svg(f'''
      <!-- Sweeping stylized ocean wave of change -->
      <path d="M 40 388 L 40 296 Q 214 298 342 222 Q 466 146 576 92 Q 528 192 612 246 Q 686 292 760 264 L 760 388 Z"
            fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Secondary cream crest ribbon -->
      <path d="M 278 262 Q 418 184 568 102" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Sinking old VHS / shelf box trapped bottom-left -->
      <g transform="translate(106, 268) rotate(-14)" opacity="0.58">
        <rect x="0" y="0" width="96" height="62" rx="6" fill="{pal["muted"]}"/>
        <circle cx="28" cy="31" r="12" fill="{pal["bg_dark"]}"/>
        <circle cx="68" cy="31" r="12" fill="{pal["bg_dark"]}"/>
      </g>
      <!-- Agile golden boat / surfer silhouette riding the wave crest -->
      {halo(508, 128, 62, pal["accent"], 0.48, 0.16)}
      <g transform="translate(496, 134) rotate(-26)">
        <path d="M -58 8 Q 0 26 58 8 Z" fill="{pal["cream"]}"/>
        <polygon points="0,4 0,-56 42,-8" fill="{pal["accent"]}"/>
      </g>
      {star4(662, 114, 14, pal["cream"])}
    ''')


def _s085_10(pal: dict) -> str:
    """La strategia è un'ipotesi: cozy small Seattle test espresso bar glowing in soft rain."""
    rain = "".join(
        f'<line x1="{x}" y1="54" x2="{x - 18}" y2="122" stroke="{pal["cream"]}" stroke-width="2" opacity="0.22" stroke-linecap="round"/>'
        for x in range(110, 720, 64)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {rain}
      <!-- Small glowing test kiosk / Seattle espresso storefront -->
      {halo(400, 248, 128, pal["accent"], 0.4, 0.14)}
      <rect x="256" y="156" width="288" height="216" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Striped awning -->
      <path d="M 240 162 L 560 162 L 544 198 L 256 198 Z" fill="{pal["accent"]}"/>
      <!-- Warm lit window showing simple cup silhouette -->
      <rect x="292" y="222" width="216" height="104" rx="8" fill="{pal["accent"]}" fill-opacity="0.24" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <path d="M 366 254 L 434 254 L 424 306 L 376 306 Z" fill="{pal["cream"]}"/>
      <path d="M 432 262 Q 452 262 452 278 Q 452 292 428 292" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Curious test visitors flanking store -->
      {figure(164, 242, pal["cream"], 0.68)}
      {figure(636, 242, pal["accent_soft"], 0.68)}
      <!-- Expansion dotted feedback rings radiating outward -->
      <circle cx="400" cy="264" r="190" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 10" opacity="0.45"/>
    ''')


# ==============================================================================
# BOOK 94 — Le 5 disfunzioni di un team (Patrick Lencioni) — 7 scenes
# ==============================================================================


def _s094_01(pal: dict) -> str:
    """Mancanza di fiducia: round retreat table where armor barriers open to glowing warmth."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Circular retreat halo table -->
      <circle cx="400" cy="224" r="126" fill="{pal["shadow"]}" fill-opacity="0.65" stroke="{pal["accent"]}" stroke-width="3.5"/>
      {halo(400, 224, 58, pal["accent"], 0.52, 0.22)}
      <!-- Warm shared campfire/lantern orb at center -->
      <circle cx="400" cy="224" r="22" fill="{pal["accent"]}"/>
      <circle cx="400" cy="224" r="9" fill="{pal["cream"]}"/>
      <!-- Four seated team nodes turning toward center -->
      <circle cx="400" cy="86" r="26" fill="{pal["cream"]}"/>
      <circle cx="538" cy="224" r="26" fill="{pal["cream"]}"/>
      <circle cx="400" cy="362" r="26" fill="{pal["accent_soft"]}"/>
      <circle cx="262" cy="224" r="26" fill="{pal["cream"]}"/>
      <!-- Open beams of vulnerability & trust meeting in the middle -->
      <line x1="400" y1="118" x2="400" y2="196" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="506" y1="224" x2="428" y2="224" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="400" y1="330" x2="400" y2="252" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="294" y1="224" x2="372" y2="224" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s094_02(pal: dict) -> str:
    """Paura del conflitto: polite flat boardroom above vs sharp corridor sparks below."""
    return wrap_svg(f'''
      <!-- Upper level: fake polite harmony -->
      <rect x="78" y="64" width="644" height="142" rx="14" fill="{pal["shadow"]}" fill-opacity="0.4" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="206" y="138" width="388" height="18" rx="6" fill="{pal["cream"]}" opacity="0.65"/>
      <circle cx="268" cy="108" r="18" fill="{pal["muted"]}"/>
      <circle cx="400" cy="108" r="18" fill="{pal["muted"]}"/>
      <circle cx="532" cy="108" r="18" fill="{pal["muted"]}"/>
      <line x1="292" y1="108" x2="374" y2="108" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
      <line x1="426" y1="108" x2="508" y2="108" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
      <!-- Heavy horizontal floor separating meeting from real corridor -->
      <line x1="40" y1="228" x2="760" y2="228" stroke="{pal["cream"]}" stroke-width="4" opacity="0.35"/>
      <!-- Lower corridor: real sharp clashes hidden behind pillars -->
      <rect x="218" y="256" width="24" height="156" rx="4" fill="{pal["shadow"]}"/>
      <rect x="558" y="256" width="24" height="156" rx="4" fill="{pal["shadow"]}"/>
      {figure(148, 286, pal["muted"], 0.62)}
      {figure(652, 286, pal["muted"], 0.62)}
      <!-- Sharp jagged debate lightning sparks colliding in secret -->
      {halo(400, 326, 54, pal["accent"], 0.45, 0.16)}
      <polyline points="282,324 328,298 358,348 400,294 438,346 476,302 522,328"
                fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
    ''')


def _s094_03(pal: dict) -> str:
    """Mancanza di impegno: diverging arrows scattering out vs aligned compass ring."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Everyone walks out pointing a different way -->
      <g opacity="0.72">
        <circle cx="204" cy="224" r="28" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="204" y1="196" x2="204" y2="108" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="204,90 190,114 218,114" fill="{pal["muted"]}"/>
        <line x1="230" y1="210" x2="310" y2="152" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="322,142 296,144 312,166" fill="{pal["muted"]}"/>
        <line x1="178" y1="238" x2="98" y2="296" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="86,306 112,304 96,282" fill="{pal["muted"]}"/>
        <line x1="226" y1="242" x2="298" y2="306" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Voices heard first, all arrows locked onto shared keystone -->
      <g>
        {halo(600, 224, 98, pal["accent"], 0.48, 0.16)}
        <circle cx="600" cy="224" r="34" fill="{pal["accent"]}"/>
        {checkmark(600, 224, 24, pal["accent"], pal["cream"])}
        <!-- Four aligned inward arrows converging -->
        <line x1="518" y1="142" x2="564" y2="188" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="682" y1="142" x2="636" y2="188" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="518" y1="306" x2="564" y2="260" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="682" y1="306" x2="636" y2="260" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def _s094_04(pal: dict) -> str:
    """Evitare di chiedere conto: peers pointing up to boss vs mutual horizontal peer links."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Boss figure elevated high on pedestal -->
      <rect x="344" y="138" width="112" height="22" rx="6" fill="{pal["muted"]}"/>
      {figure(400, 62, pal["cream"], 0.42)}
      <!-- Three peer figures standing together along the floor -->
      {figure(184, 246, pal["accent_soft"], 0.72)}
      {figure(400, 246, pal["accent"], 0.72)}
      {figure(616, 246, pal["accent_soft"], 0.72)}
      <!-- Weak faded upward delegation lines -->
      <line x1="204" y1="226" x2="352" y2="128" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>
      <line x1="596" y1="226" x2="448" y2="128" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>
      <!-- Strong horizontal glowing peer accountability links -->
      <line x1="234" y1="292" x2="350" y2="292" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="450" y1="292" x2="566" y2="292" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="292" cy="292" r="10" fill="{pal["cream"]}"/>
      <circle cx="508" cy="292" r="10" fill="{pal["cream"]}"/>
    ''')


def _s094_05(pal: dict) -> str:
    """Badare ai risultati: isolated silo pillars united beneath one shared golden roof arch."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Three isolated silo columns -->
      <rect x="132" y="218" width="124" height="160" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="164" y="264" width="60" height="84" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="338" y="218" width="124" height="160" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="370" y="246" width="60" height="102" rx="4" fill="{pal["cream"]}" opacity="0.62"/>
      <rect x="544" y="218" width="124" height="160" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="576" y="276" width="60" height="72" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <!-- One unified luminous golden roof arch spanning all three silos -->
      <path d="M 104 202 L 400 76 L 696 202 Z" fill="{pal["accent"]}" fill-opacity="0.22" stroke="{pal["accent"]}" stroke-width="6" stroke-linejoin="round"/>
      {halo(400, 128, 42, pal["accent"], 0.55, 0.2)}
      {star4(400, 128, 22, pal["cream"])}
    ''')


def _s094_06(pal: dict) -> str:
    """La piramide: Lencioni's iconic 5-tier architectural pyramid resting on strong foundation."""
    tiers = [
        (168, 304, 464, 52, pal["accent"], 1.0),
        (216, 246, 368, 50, pal["accent_soft"], 0.92),
        (264, 188, 272, 50, pal["cream"], 0.85),
        (312, 130, 176, 50, pal["muted"], 0.82),
        (356, 74, 88, 48, pal["shadow"], 1.0),
    ]
    bands = []
    for i, (x, y, w, h, col, op) in enumerate(tiers):
        if i == 4:
            bands.append(
                f'<polygon points="400,56 {x},{y + h} {x + w},{y + h}" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
            )
        else:
            bands.append(
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}" fill-opacity="{op}" stroke="{pal["bg_dark"]}" stroke-width="3"/>'
            )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 186, 176, pal["accent"], 0.22, 0.08)}
      {"".join(bands)}
      <!-- Subtle vertical alignment axis rising from base to apex -->
      <line x1="400" y1="358" x2="400" y2="38" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 8" opacity="0.28"/>
      {star4(400, 56, 16, pal["cream"])}
    ''')


def _s094_07(pal: dict) -> str:
    """Il capo mostra per primo: leader stepping forward with lantern lighting up next closed figure."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Leader stepping forward first holding radiant open glow -->
      {halo(248, 206, 98, pal["accent"], 0.48, 0.2)}
      {figure(248, 174, pal["cream"], 0.9)}
      <circle cx="248" cy="242" r="18" fill="{pal["accent"]}"/>
      <!-- Horizontal ripple beam transmitting trust to second closed figure -->
      <line x1="274" y1="242" x2="404" y2="242" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      <polygon points="420,242 394,226 394,258" fill="{pal["accent"]}"/>
      <!-- Second figure opening up & glowing softly -->
      {halo(474, 242, 48, pal["accent_soft"], 0.4, 0.16)}
      {figure(474, 182, pal["accent_soft"], 0.84)}
      <circle cx="474" cy="242" r="13" fill="{pal["cream"]}"/>
      <!-- Third figure ready to follow -->
      <line x1="504" y1="242" x2="588" y2="242" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.5"/>
      {figure(636, 190, pal["muted"], 0.78)}
    ''')


# ==============================================================================
# BOOK 103 — The Hard Thing About Hard Things (Ben Horowitz) — 7 scenes
# ==============================================================================


def _s103_01(pal: dict) -> str:
    """La lotta: lone sleepless figure at 3 AM beside dark storm window holding inner light."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Tall storm window at night -->
      <rect x="284" y="54" width="232" height="248" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <line x1="400" y1="54" x2="400" y2="302" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="284" y1="178" x2="516" y2="178" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Heavy dark clouds outside -->
      <ellipse cx="352" cy="112" rx="46" ry="22" fill="{pal["muted"]}" opacity="0.45"/>
      <ellipse cx="448" cy="128" rx="54" ry="24" fill="{pal["muted"]}" opacity="0.38"/>
      <!-- Faint crescent moon -->
      <circle cx="468" cy="96" r="18" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="476" cy="90" r="16" fill="{pal["shadow"]}"/>
      <!-- Floor beam pouring from lone resilient core -->
      {halo(400, 296, 86, pal["accent"], 0.45, 0.16)}
      {figure(400, 224, pal["cream"], 0.78)}
      <circle cx="400" cy="276" r="12" fill="{pal["accent"]}"/>
    ''')


def _s103_02(pal: dict) -> str:
    """Nessuna pallottola d'argento: crossed-out silver myth above vs anvil hammering real product."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- TOP: Crossed-out mythical winged silver bullet -->
      <g transform="translate(400, 108)" opacity="0.58">
        <path d="M -54 -16 L 18 -16 Q 58 -16 58 0 Q 58 16 18 16 L -54 16 Z" fill="{pal["muted"]}"/>
        <line x1="-68" y1="-34" x2="68" y2="34" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="68" y1="-34" x2="-68" y2="34" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- BOTTOM: Heavy anvil hammering solid lead wedge into real gleaming product -->
      <polygon points="244,296 556,296 516,326 488,326 508,376 292,376 312,326 284,326" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Glowing hot lead block being forged -->
      {halo(400, 272, 62, pal["accent"], 0.5, 0.22)}
      <rect x="342" y="256" width="116" height="40" rx="6" fill="{pal["accent"]}"/>
      <!-- Falling heavy hammer head -->
      <g transform="translate(416, 198) rotate(-18)">
        <rect x="-46" y="-22" width="92" height="44" rx="6" fill="{pal["cream"]}"/>
        <rect x="44" y="-8" width="116" height="16" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Bright forge sparks -->
      {star4(328, 240, 12, pal["cream"])}
      {star4(472, 238, 14, pal["accent"])}
      {star4(356, 212, 8, pal["accent_soft"])}
    ''')


def _s103_03(pal: dict) -> str:
    """Dire le cose come stanno: clear glass window showing truth directly vs opaque curtain."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Opaque curtain hiding storm behind it -->
      <g opacity="0.62">
        <rect x="92" y="96" width="216" height="218" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 92 96 Q 134 196 92 314" fill="{pal["muted"]}" opacity="0.5"/>
        <path d="M 308 96 Q 266 196 308 314" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="128" y="132" width="144" height="146" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 6"/>
      </g>
      <!-- RIGHT: Crystal-clear transparent lens showing real jagged wave openly -->
      <g>
        {halo(600, 206, 114, pal["accent"], 0.42, 0.14)}
        <rect x="484" y="96" width="232" height="218" rx="14" fill="{pal["shadow"]}" fill-opacity="0.4" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Clear honest storm wave shown inside without disguise -->
        <polyline points="512,246 552,188 592,238 634,158 688,214"
                  fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Team figures facing truth steadily -->
        {figure(548, 256, pal["cream"], 0.46)}
        {figure(652, 256, pal["accent_soft"], 0.46)}
      </g>
    ''')


def _s103_04(pal: dict) -> str:
    """Licenziare bene: dignified face-to-face room lit by a calm warm overhead lamp."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Calm overhead pendant lamp illuminating both equally -->
      <line x1="400" y1="0" x2="400" y2="112" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="354,112 446,112 426,84 374,84" fill="{pal["cream"]}"/>
      <polygon points="354,112 446,112 624,372 176,372" fill="{pal["accent"]}" opacity="0.1"/>
      <!-- Low calm room table between two facing figures -->
      <rect x="336" y="286" width="128" height="12" rx="4" fill="{pal["cream"]}"/>
      <rect x="392" y="298" width="16" height="74" fill="{pal["shadow"]}"/>
      <!-- Two figures sitting / facing eye-to-eye with dignity -->
      {figure(242, 188, pal["cream"], 0.86)}
      {figure(558, 188, pal["accent_soft"], 0.86)}
      <!-- Direct level horizontal eye-line -->
      <line x1="286" y1="188" x2="514" y2="188" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 7"/>
      <!-- Watching calm silhouette frame far right -->
      <rect x="668" y="138" width="76" height="234" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
      {figure(706, 224, pal["muted"], 0.56, 0.58)}
    ''')


def _s103_05(pal: dict) -> str:
    """Tempo di pace e tempo di guerra: calm garden horizon vs sharp fortress ramparts."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Peacetime smooth horizon & gentle sailing arc -->
      <g opacity="0.88">
        <circle cx="204" cy="146" r="46" fill="{pal["accent_soft"]}" opacity="0.45"/>
        <path d="M 48 296 Q 124 274 204 296 T 360 296" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.65"/>
        <path d="M 48 334 Q 124 316 204 334 T 360 334" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Calm drifting sailboat -->
        <polygon points="196,268 196,192 246,258" fill="{pal["cream"]}"/>
        <path d="M 164 274 L 248 274 L 234 292 L 178 292 Z" fill="{pal["accent_soft"]}"/>
      </g>
      <!-- RIGHT: Wartime sharp fortress battlements & decisive laser focus -->
      <g>
        {halo(600, 146, 78, pal["accent"], 0.48, 0.16)}
        <!-- Fortress ramparts -->
        <path d="M 448 376 L 448 228 L 484 228 L 484 256 L 520 256 L 520 228 L 556 228 L 556 256 L 644 256 L 644 228 L 680 228 L 680 256 L 716 256 L 716 228 L 752 228 L 752 376 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Sharp decisive diagonal beam -->
        <line x1="600" y1="256" x2="600" y2="86" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <polygon points="600,66 576,108 624,108" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s103_06(pal: dict) -> str:
    """Persone, prodotti, profitti: three stepped pillars in exact priority order."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Pillar 1 (tallest, priority #1): People -->
      <g transform="translate(184, 0)">
        {halo(0, 108, 62, pal["accent"], 0.48, 0.16)}
        <rect x="-72" y="164" width="144" height="214" rx="10" fill="{pal["accent"]}"/>
        <circle cx="-26" cy="116" r="18" fill="{pal["cream"]}"/>
        <circle cx="26" cy="116" r="18" fill="{pal["cream"]}"/>
        <circle cx="0" cy="96" r="22" fill="{pal["cream"]}"/>
      </g>
      <!-- Pillar 2 (priority #2): Products -->
      <g transform="translate(400, 0)">
        <rect x="-72" y="228" width="144" height="150" rx="10" fill="{pal["cream"]}"/>
        <rect x="-32" y="156" width="64" height="64" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        {gear(0, 188, 22, 16, 8, pal["accent"], pal["shadow"])}
      </g>
      <!-- Pillar 3 (priority #3): Profits -->
      <g transform="translate(616, 0)">
        <rect x="-72" y="290" width="144" height="88" rx="10" fill="{pal["muted"]}"/>
        <ellipse cx="0" cy="272" rx="46" ry="12" fill="{pal["accent"]}"/>
        <ellipse cx="0" cy="252" rx="46" ry="12" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="232" rx="46" ry="12" fill="{pal["accent"]}"/>
      </g>
      <!-- Flowing order arrows connecting left to right -->
      <path d="M 262 194 L 318 228" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 478 260 L 534 294" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s103_07(pal: dict) -> str:
    """Vendere a EDS: detaching heavy single-client block to launch agile software upward."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Detached heavy services block settling calmly left -->
      <rect x="86" y="222" width="218" height="156" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <rect x="120" y="256" width="150" height="22" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="120" y="294" width="110" height="22" rx="4" fill="{pal["muted"]}" opacity="0.4"/>
      <!-- Clean glowing separation cut -->
      <line x1="336" y1="158" x2="336" y2="378" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <!-- Nimble software rocket/wedge soaring sharply upward-right -->
      {halo(576, 134, 88, pal["accent"], 0.48, 0.16)}
      <path d="M 382 322 Q 486 246 576 134" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="8 8"/>
      <g transform="translate(592, 118) rotate(38)">
        <polygon points="0,-52 28,24 0,10 -28,24" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-12" r="9" fill="{pal["cream"]}"/>
      </g>
      {star4(664, 84, 14, pal["cream"])}
      {star4(514, 72, 9, pal["accent_soft"])}
    ''')


# ==============================================================================
# BOOK 113 — L'atto creativo (Rick Rubin) — 7 scenes
# ==============================================================================


def _s113_01(pal: dict) -> str:
    """Tutti sono creatori: serene producer figure centered inside radiating musical orbit."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Concentric radiating creative aura rings -->
      <circle cx="400" cy="214" r="176" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.22"/>
      <circle cx="400" cy="214" r="126" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.4"/>
      {halo(400, 214, 82, pal["accent"], 0.5, 0.18)}
      <!-- Minimalist calm sofa silhouette & creator figure -->
      <rect x="292" y="266" width="216" height="58" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {figure(400, 174, pal["cream"], 0.82)}
      <!-- Orbiting creative sparks/tools (vinyl, note, star, brush) -->
      <circle cx="224" cy="186" r="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <circle cx="224" cy="186" r="7" fill="{pal["cream"]}"/>
      <circle cx="576" cy="186" r="20" fill="{pal["accent"]}"/>
      {star4(400, 62, 18, pal["accent"])}
      {star4(528, 92, 12, pal["cream"])}
      {star4(272, 92, 12, pal["accent_soft"])}
    ''')


def _s113_02(pal: dict) -> str:
    """Accorgersi: misty everyday street illuminated by a golden noticing aperture frame."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Quiet muted street perspective lines -->
      <line x1="40" y1="376" x2="340" y2="218" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.35"/>
      <line x1="760" y1="376" x2="460" y2="218" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.35"/>
      <!-- Soft ordinary trees fading in mist -->
      <circle cx="152" cy="176" r="46" fill="{pal["muted"]}" opacity="0.26"/>
      <rect x="144" y="222" width="16" height="106" fill="{pal["muted"]}" opacity="0.26"/>
      <circle cx="648" cy="176" r="46" fill="{pal["muted"]}" opacity="0.26"/>
      <rect x="640" y="222" width="16" height="106" fill="{pal["muted"]}" opacity="0.26"/>
      <!-- Center radiant noticing aperture / viewfinder -->
      {halo(400, 212, 114, pal["accent"], 0.48, 0.16)}
      <circle cx="400" cy="212" r="88" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <!-- Vivid golden leaf discovered inside ordinary light -->
      <path d="M 400 144 C 446 176 446 244 400 278 C 354 244 354 176 400 144 Z" fill="{pal["accent"]}"/>
      <line x1="400" y1="158" x2="400" y2="274" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Corner viewfinder brackets -->
      <polyline points="282,118 282,92 308,92" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <polyline points="518,118 518,92 492,92" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <polyline points="282,306 282,332 308,332" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <polyline points="518,306 518,332 492,332" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s113_03(pal: dict) -> str:
    """Raccogli i semi: constellation of glowing idea seeds drifting into tray, one sprouting."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Floating varied seeds drifting down softly -->
      <circle cx="236" cy="96" r="10" fill="{pal["cream"]}" opacity="0.72"/>
      <ellipse cx="326" cy="136" rx="14" ry="8" transform="rotate(-24 326 136)" fill="{pal["accent_soft"]}"/>
      <circle cx="486" cy="88" r="12" fill="{pal["accent"]}"/>
      <ellipse cx="566" cy="148" rx="12" ry="7" transform="rotate(28 566 148)" fill="{pal["cream"]}" opacity="0.65"/>
      <circle cx="384" cy="72" r="8" fill="{pal["cream"]}" opacity="0.5"/>
      {star4(442, 146, 12, pal["accent_soft"])}
      <!-- Shallow open woven collector bowl -->
      <path d="M 192 276 Q 400 398 608 276 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <ellipse cx="400" cy="276" rx="208" ry="18" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- One seed in the center sprouting tall twin leaves -->
      {halo(400, 212, 68, pal["accent"], 0.45, 0.16)}
      <line x1="400" y1="274" x2="400" y2="188" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
      <ellipse cx="372" cy="206" rx="26" ry="12" transform="rotate(-28 372 206)" fill="{pal["accent"]}"/>
      <ellipse cx="428" cy="206" rx="26" ry="12" transform="rotate(28 428 206)" fill="{pal["accent"]}"/>
      <circle cx="400" cy="274" r="11" fill="{pal["accent"]}"/>
      <circle cx="318" cy="278" r="8" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="486" cy="278" r="9" fill="{pal["accent_soft"]}"/>
    ''')


def _s113_04(pal: dict) -> str:
    """Sperimentare senza regole: standard wave flipped upside-down sparking wild gold chord."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Top: predictable linear wave -->
      <path d="M 96 142 Q 192 92 288 142 T 480 142 T 672 142" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Center dashed mirror reflection axis -->
      <line x1="74" y1="224" x2="726" y2="224" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.32"/>
      <!-- Bottom: bold inverted/mirrored experimental wave bursting into radiant chord -->
      {halo(400, 306, 92, pal["accent"], 0.48, 0.16)}
      <path d="M 96 306 Q 192 356 288 306 T 480 306 T 672 306" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Flip curved arrow on the left -->
      <path d="M 118 168 Q 74 224 118 280" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <polygon points="122,286 104,274 126,266" fill="{pal["cream"]}"/>
      <!-- Breakthrough spark bursts on the experimental wave -->
      {star4(384, 306, 22, pal["cream"])}
      {star4(576, 282, 14, pal["accent"])}
    ''')


def _s113_05(pal: dict) -> str:
    """Finire l'opera: endless revision loop vs sealed completed frame opening next canvas."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Endless trapped revision loop -->
      <g opacity="0.65">
        <circle cx="204" cy="212" r="78" fill="none" stroke="{pal["muted"]}" stroke-width="7" stroke-dasharray="28 14"/>
        <circle cx="204" cy="212" r="46" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="16 10"/>
        <polygon points="282,212 266,192 298,192" fill="{pal["muted"]}"/>
        <polygon points="126,212 110,232 142,232" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Finished vinyl/canvas stamped complete, unlocking bridge to next work -->
      <g>
        {halo(548, 212, 82, pal["accent"], 0.44, 0.14)}
        <circle cx="548" cy="212" r="62" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="548" cy="212" r="24" fill="{pal["accent"]}"/>
        {checkmark(548, 212, 22, pal["accent"], pal["cream"])}
        <!-- Open glowing bridge to fresh next canvas -->
        <line x1="616" y1="212" x2="664" y2="212" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 5"/>
        <rect x="668" y="164" width="66" height="96" rx="8" fill="{pal["cream"]}" fill-opacity="0.2" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
    ''')


def _s113_06(pal: dict) -> str:
    """Ascoltare davvero: calm listening silhouette receiving concentric speaker waves to chest."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Studio speaker cabinet on the left -->
      <rect x="96" y="132" width="118" height="244" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="155" cy="196" r="26" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <circle cx="155" cy="292" r="38" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <circle cx="155" cy="292" r="14" fill="{pal["accent"]}"/>
      <!-- Radiant sound arcs expanding cleanly toward listening figure -->
      <path d="M 254 218 Q 294 268 254 318" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 294 188 Q 352 268 294 348" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 336 164 Q 408 268 336 368" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.65" stroke-linecap="round"/>
      <!-- Calm listening silhouette feeling the resonance in chest -->
      {halo(566, 258, 72, pal["accent"], 0.48, 0.18)}
      {figure(566, 178, pal["cream"], 0.9)}
      <circle cx="566" cy="264" r="16" fill="{pal["accent"]}"/>
      <circle cx="566" cy="264" r="6" fill="{pal["cream"]}"/>
    ''')


def _s113_07(pal: dict) -> str:
    """Fare per sé: distant empty dark seats vs lone creator lit purely by own glowing artwork."""
    seats = "".join(
        f'<rect x="{88 + c * 62}" y="{112 + r * 32}" width="42" height="18" rx="4" fill="{pal["muted"]}" opacity="{0.18 + r * 0.05:.2f}"/>'
        for r in range(3)
        for c in range(10)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Distant dimmed audience rows receding far behind -->
      {seats}
      <!-- Warm focused spotlight cone over lone creator -->
      <polygon points="348,0 452,0 598,376 202,376" fill="{pal["accent"]}" opacity="0.1"/>
      <!-- Lone creator facing their own radiant sculpture -->
      {figure(322, 206, pal["cream"], 0.84)}
      <!-- Radiant pure geometric artwork made for oneself -->
      {halo(478, 224, 92, pal["accent"], 0.5, 0.2)}
      <polygon points="478,154 532,224 478,294 424,224" fill="{pal["accent"]}"/>
      <polygon points="478,184 508,224 478,264 448,224" fill="{pal["cream"]}"/>
      {star4(478, 224, 18, pal["accent"])}
    ''')


SCENES_BY_BOOK: dict[int, list] = {
    64: [
        _s064_01, _s064_02, _s064_03, _s064_04, _s064_05,
        _s064_06, _s064_07, _s064_08, _s064_09,
    ],
    73: [
        _s073_01, _s073_02, _s073_03, _s073_04, _s073_05,
        _s073_06, _s073_07, _s073_08, _s073_09,
    ],
    85: [
        _s085_01, _s085_02, _s085_03, _s085_04, _s085_05,
        _s085_06, _s085_07, _s085_08, _s085_09, _s085_10,
    ],
    94: [
        _s094_01, _s094_02, _s094_03, _s094_04, _s094_05,
        _s094_06, _s094_07,
    ],
    103: [
        _s103_01, _s103_02, _s103_03, _s103_04, _s103_05,
        _s103_06, _s103_07,
    ],
    113: [
        _s113_01, _s113_02, _s113_03, _s113_04, _s113_05,
        _s113_06, _s113_07,
    ],
}
