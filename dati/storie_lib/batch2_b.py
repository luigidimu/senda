from .base import derive_palette, wrap_svg, floor_band, split_divider, halo, figure, gear, jar, checkmark, star4


# =============================================================================
# BOOK 171 — L'arte della vittoria (Phil Knight) — 7 scenes
# =============================================================================

def _s171_01(pal: dict) -> str:
    """1962 trip to Japan, Blue Ribbon Sports, selling running shoes from a car trunk."""
    return wrap_svg(f'''
      <!-- Atmospheric track horizon and rising sun disc -->
      <circle cx="172" cy="148" r="92" fill="{pal["accent"]}" opacity="0.14"/>
      <circle cx="172" cy="148" r="56" fill="{pal["accent"]}" opacity="0.9"/>
      <path d="M 48 168 Q 172 152 296 168" fill="none" stroke="{pal["bg_dark"]}" stroke-width="4" opacity="0.35"/>
      <!-- Dotted flight path arcing from Japan to Oregon -->
      <path d="M 226 124 Q 410 38 564 162" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="7 9" opacity="0.55"/>
      <polygon points="572,168 552,166 560,150" fill="{pal["cream"]}" opacity="0.8"/>
      <!-- Track lanes on ground -->
      {floor_band(pal, 356)}
      <line x1="40" y1="382" x2="760" y2="382" stroke="{pal["accent"]}" stroke-width="2" opacity="0.28"/>
      <line x1="40" y1="404" x2="760" y2="404" stroke="{pal["cream"]}" stroke-width="1.4" opacity="0.16"/>
      <!-- Small mountain silhouette in distance -->
      <polygon points="74,356 154,264 234,356" fill="{pal["shadow"]}" opacity="0.55"/>
      <polygon points="168,356 238,284 316,356" fill="{pal["shadow"]}" opacity="0.4"/>
      <!-- Retro sedan trunk open at right-center -->
      <g transform="translate(320, 178)">
        <!-- Open trunk lid angled up-left -->
        <polygon points="28,74 134,8 148,22 54,84" fill="{pal["cream"]}" opacity="0.92"/>
        <!-- Car body rear three-quarter profile -->
        <path d="M 16 146 L 16 92 Q 16 74 38 74 L 182 74 Q 204 74 218 46 L 246 28 Q 260 22 332 22 Q 368 22 384 62 L 398 92 Q 416 96 416 122 L 416 146 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
        <!-- Cabin window -->
        <path d="M 228 66 L 252 38 Q 262 32 322 32 Q 348 32 362 66 Z" fill="{pal["soft"]}" opacity="0.45"/>
        <!-- Rear bumper & taillight -->
        <rect x="4" y="132" width="32" height="14" rx="5" fill="{pal["cream"]}"/>
        <circle cx="24" cy="108" r="8" fill="{pal["accent"]}"/>
        <!-- Stacked shoe boxes peeking out of trunk -->
        <rect x="44" y="54" width="62" height="32" rx="3" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <rect x="110" y="42" width="64" height="38" rx="3" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <rect x="76" y="28" width="58" height="28" rx="3" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2" transform="rotate(-8 105 42)"/>
        <!-- Wheels -->
        <circle cx="116" cy="156" r="30" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="116" cy="156" r="12" fill="{pal["muted"]}"/>
        <circle cx="332" cy="156" r="30" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="332" cy="156" r="12" fill="{pal["muted"]}"/>
      </g>
      <!-- Hero running shoe lifted out above trunk under halo -->
      {halo(422, 134, 62, pal["accent"], 0.48, 0.16)}
      <g transform="translate(364, 112) rotate(-14)">
        <path d="M 8 36 Q 10 10 26 8 L 42 22 Q 62 24 88 18 L 104 28 Q 116 32 114 42 L 6 44 Z" fill="{pal["cream"]}"/>
        <path d="M 4 42 L 116 42 Q 116 50 106 52 L 12 52 Q 4 50 4 42 Z" fill="{pal["accent"]}"/>
        <path d="M 28 32 Q 52 38 92 22 Q 66 42 24 38 Z" fill="{pal["accent"]}"/>
      </g>
      {star4(328, 92, 10, pal["cream"])}
      {star4(514, 118, 8, pal["accent"])}
    ''')


def _s171_02(pal: dict) -> str:
    """Bill Bowerman pours liquid rubber into a waffle iron, inventing the waffle sole."""
    grid_cells = "".join(
        f'<rect x="{196 + c * 28}" y="{98 + r * 20}" width="20" height="14" rx="3" fill="{pal["bg_dark"]}" opacity="0.72"/>'
        for r in range(3) for c in range(4)
    )
    sole_lugs = "".join(
        f'<rect x="{318 + c * 32}" y="{322}" width="20" height="14" rx="3" fill="{pal["accent"]}"/>'
        for c in range(10)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <circle cx="400" cy="212" r="184" fill="{pal["soft"]}" opacity="0.09"/>
      <circle cx="400" cy="212" r="138" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="5 9" opacity="0.2"/>
      <!-- Waffle iron clamshell tilted open top-left -->
      <g transform="translate(0, 6)">
        <!-- Upper lid hinged open -->
        <g transform="translate(154, 168) rotate(-24)">
          <rect x="0" y="-86" width="164" height="86" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
          <rect x="16" y="-72" width="132" height="58" rx="8" fill="{pal["muted"]}" opacity="0.45"/>
          <line x1="82" y1="-86" x2="82" y2="-112" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
          <rect x="52" y="-122" width="60" height="12" rx="6" fill="{pal["cream"]}"/>
        </g>
        <!-- Lower plate flat -->
        <rect x="176" y="168" width="162" height="26" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="192" y="175" width="130" height="12" rx="4" fill="{pal["accent"]}" opacity="0.82"/>
        <!-- Waffle grid hint on side -->
        {grid_cells}
        <!-- Hinges -->
        <circle cx="176" cy="176" r="10" fill="{pal["cream"]}"/>
        <!-- Handle -->
        <rect x="98" y="174" width="70" height="14" rx="7" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <!-- Steam curls -->
        <path d="M 224 152 Q 214 134 226 118" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.35"/>
        <path d="M 278 148 Q 268 128 282 110" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.35"/>
      </g>
      <!-- Pouring liquid rubber arc from pitcher/spout into glowing sole mold -->
      <path d="M 332 184 Q 408 188 416 258" fill="none" stroke="{pal["accent"]}" stroke-width="11" stroke-linecap="round"/>
      <circle cx="386" cy="204" r="7" fill="{pal["accent"]}"/>
      <circle cx="408" cy="228" r="5" fill="{pal["cream"]}"/>
      <circle cx="436" cy="242" r="4" fill="{pal["accent"]}"/>
      <!-- Right-center hero: magnified running shoe highlighting textured waffle sole -->
      {halo(488, 290, 128, pal["accent"], 0.44, 0.14)}
      <g transform="translate(274, 0)">
        <!-- Upper silhouette -->
        <path d="M 52 292 Q 64 218 118 214 L 154 246 Q 218 250 296 226 L 348 252 Q 378 264 382 296 L 44 296 Z"
              fill="{pal["cream"]}"/>
        <!-- Collar trim -->
        <path d="M 106 216 Q 134 246 164 246" fill="none" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Dynamic side stripe -->
        <path d="M 118 268 Q 198 288 308 242 Q 222 298 110 282 Z" fill="{pal["accent"]}"/>
        <!-- Thick midsole -->
        <rect x="38" y="294" width="352" height="24" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <!-- Waffle sole base -->
        <rect x="40" y="318" width="348" height="8" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
      </g>
      {sole_lugs}
      <!-- Magnifying accent sparkles on waffle tread -->
      {star4(668, 304, 12, pal["cream"])}
      {star4(322, 344, 9, pal["accent"])}
    ''')


def _s171_03(pal: dict) -> str:
    """Last-minute name inspired by a dream of victory; student sketches the swoosh for a few coins."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Large urgent ticking clock in background right -->
      <g transform="translate(612, 162)" opacity="0.58">
        <circle cx="0" cy="0" r="96" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="80" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 14" opacity="0.5"/>
        <!-- Hands near midnight deadline -->
        <line x1="0" y1="0" x2="0" y2="-62" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="-22" y2="-48" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Dream cloud drifting from top-left with minimalist laurel victory wreath -->
      <g transform="translate(182, 126)">
        <path d="M -78 18 Q -88 -26 -42 -36 Q -24 -68 18 -58 Q 62 -64 78 -26 Q 112 -18 104 20 Q 96 46 60 44 L -56 44 Q -78 44 -78 18 Z"
              fill="{pal["soft"]}" opacity="0.34" stroke="{pal["cream"]}" stroke-width="2"/>
        <circle cx="-68" cy="64" r="10" fill="{pal["soft"]}" opacity="0.34"/>
        <circle cx="-48" cy="84" r="6" fill="{pal["soft"]}" opacity="0.34"/>
        <!-- Winged laurel / victory emblem inside dream cloud -->
        <path d="M -18 22 C -34 6 -34 -22 -14 -34" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 38 22 C 54 6 54 -22 34 -34" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="-26" cy="-14" rx="9" ry="4" transform="rotate(-35 -26 -14)" fill="{pal["cream"]}"/>
        <ellipse cx="-22" cy="4" rx="9" ry="4" transform="rotate(-20 -22 4)" fill="{pal["cream"]}"/>
        <ellipse cx="46" cy="-14" rx="9" ry="4" transform="rotate(35 46 -14)" fill="{pal["cream"]}"/>
        <ellipse cx="42" cy="4" rx="9" ry="4" transform="rotate(20 42 4)" fill="{pal["cream"]}"/>
        {star4(10, -10, 18, pal["accent"])}
      </g>
      <!-- Foreground studio drafting sheet with bold dynamic wing-curve stroke -->
      {halo(406, 266, 134, pal["accent"], 0.4, 0.14)}
      <g transform="translate(216, 168) rotate(-4)">
        <rect x="0" y="0" width="388" height="206" rx="10" fill="{pal["cream"]}"/>
        <!-- Tape strips holding sheet -->
        <rect x="16" y="-12" width="60" height="22" rx="3" fill="{pal["accent_soft"]}" opacity="0.82" transform="rotate(-14 46 -1)"/>
        <rect x="312" y="-10" width="60" height="22" rx="3" fill="{pal["accent_soft"]}" opacity="0.82" transform="rotate(14 342 1)"/>
        <!-- Faint guide lines -->
        <line x1="36" y1="108" x2="352" y2="108" stroke="{pal["muted"]}" stroke-width="1.2" stroke-dasharray="5 6" opacity="0.5"/>
        <line x1="124" y1="28" x2="124" y2="178" stroke="{pal["muted"]}" stroke-width="1.2" stroke-dasharray="5 6" opacity="0.5"/>
        <!-- Iconic sweeping victory curve (abstract swoosh) -->
        <path d="M 106 72 C 62 128 84 176 154 150 C 228 124 316 74 344 58 C 292 84 214 120 156 130 C 110 138 98 112 118 76 Z"
              fill="{pal["accent"]}"/>
        <!-- Fine ink pen angled beside stroke -->
        <g transform="translate(342, 62) rotate(-32)">
          <polygon points="0,0 24,-9 24,9" fill="{pal["shadow"]}"/>
          <rect x="24" y="-9" width="114" height="18" rx="3" fill="{pal["bg_dark"]}"/>
          <rect x="128" y="-9" width="18" height="18" rx="3" fill="{pal["accent"]}"/>
        </g>
      </g>
      <!-- Small stack of coins (modest student fee) bottom-left -->
      <g transform="translate(118, 344)">
        <ellipse cx="0" cy="24" rx="28" ry="9" fill="{pal["shadow"]}"/>
        <rect x="-28" y="10" width="56" height="14" fill="{pal["accent_soft"]}"/>
        <ellipse cx="0" cy="10" rx="28" ry="9" fill="{pal["accent"]}"/>
        <rect x="-28" y="-4" width="56" height="14" fill="{pal["accent_soft"]}"/>
        <ellipse cx="0" cy="-4" rx="28" ry="9" fill="{pal["accent"]}"/>
        <ellipse cx="0" cy="-4" rx="18" ry="5" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.65"/>
      </g>
    ''')


def _s171_04(pal: dict) -> str:
    """Zero cash, closed banks, saved by a Japanese trading partner bridging credit."""
    boxes = [
        (308, 314, 72, 42, pal["muted"]),
        (386, 314, 72, 42, pal["soft"]),
        (334, 270, 72, 42, pal["cream"]),
        (412, 270, 72, 42, pal["muted"]),
        (358, 226, 72, 42, pal["soft"]),
        (382, 182, 72, 42, pal["cream"]),
        (406, 138, 72, 42, pal["accent"]),
    ]
    box_svg = "".join(
        f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}" stroke="{pal["shadow"]}" stroke-width="2.5"/>'
        f'<line x1="{x + 12}" y1="{y + 12}" x2="{x + w - 12}" y2="{y + 12}" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.35"/></g>'
        for x, y, w, h, c in boxes
    )
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <!-- Left: closed bank facade with padlock -->
      <g transform="translate(66, 136)" opacity="0.72">
        <polygon points="0,42 94,0 188,42" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="8" y="42" width="172" height="178" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="24" y="64" width="22" height="156" fill="{pal["bg_mid"]}"/>
        <rect x="82" y="64" width="24" height="156" fill="{pal["bg_mid"]}"/>
        <rect x="142" y="64" width="22" height="156" fill="{pal["bg_mid"]}"/>
        <!-- Closed crossed bars + padlock -->
        <line x1="20" y1="74" x2="168" y2="210" stroke="{pal["cream"]}" stroke-width="4" opacity="0.32"/>
        <line x1="168" y1="74" x2="20" y2="210" stroke="{pal["cream"]}" stroke-width="4" opacity="0.32"/>
        <circle cx="94" cy="146" r="24" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M 86 144 L 86 138 A 8 8 0 0 1 102 138 L 102 144" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="82" y="144" width="24" height="18" rx="3" fill="{pal["muted"]}"/>
      </g>
      <!-- Tiny nearly empty coin jar beside base of shoe-box tower -->
      {jar(258, 294, 42, 58, pal["cream"], pal["shadow"], False)}
      <circle cx="279" cy="346" r="6" fill="{pal["accent"]}" opacity="0.7"/>
      <!-- Center: soaring reinvestment tower of shoe boxes -->
      {halo(432, 166, 98, pal["accent"], 0.35, 0.12)}
      {box_svg}
      <!-- Right: luminous trading ship / sun partner lifting lifeline to the tower -->
      <g transform="translate(556, 114)">
        {halo(96, 78, 86, pal["accent"], 0.45, 0.16)}
        <circle cx="96" cy="78" r="52" fill="{pal["accent"]}" opacity="0.88"/>
        <path d="M 46 92 L 146 92 L 130 124 L 62 124 Z" fill="{pal["cream"]}"/>
        <rect x="86" y="48" width="20" height="44" rx="2" fill="{pal["shadow"]}"/>
        <rect x="64" y="68" width="18" height="24" rx="2" fill="{pal["cream"]}" opacity="0.85"/>
        <rect x="110" y="62" width="18" height="30" rx="2" fill="{pal["cream"]}" opacity="0.85"/>
      </g>
      <!-- Strong lifeline bridge from right partner to top box -->
      <path d="M 604 198 Q 542 150 478 158" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="604" cy="198" r="9" fill="{pal["cream"]}"/>
      <circle cx="478" cy="158" r="9" fill="{pal["cream"]}"/>
      <!-- Rising arrow over tower -->
      <path d="M 498 310 L 548 256 L 548 310" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="4 6" opacity="0.35"/>
      {star4(442, 92, 13, pal["cream"])}
    ''')


def _s171_05(pal: dict) -> str:
    """Oddball passionate team united around a shared drive to win."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Subtle curved track arc connecting the whole team -->
      <path d="M 104 352 Q 400 294 696 352" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.45"/>
      <!-- Shared victory beacon radiating behind center -->
      {halo(400, 128, 126, pal["accent"], 0.45, 0.16)}
      <line x1="400" y1="128" x2="400" y2="338" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.35"/>
      <!-- Floating shared victory star/crown -->
      <circle cx="400" cy="112" r="32" fill="{pal["accent"]}"/>
      {star4(400, 112, 22, pal["cream"])}
      <!-- Team member 1 (left): long-letter-writing ex-runner with envelope/scroll -->
      <g transform="translate(168, 0)">
        {figure(0, 166, pal["cream"], 0.92)}
        <!-- Scroll/long letter tucked cleanly -->
        <rect x="26" y="210" width="28" height="44" rx="4" fill="{pal["accent"]}" transform="rotate(14 40 232)"/>
        <line x1="34" y1="222" x2="48" y2="226" stroke="{pal["cream"]}" stroke-width="2"/>
        <line x1="32" y1="232" x2="46" y2="236" stroke="{pal["cream"]}" stroke-width="2"/>
        <line x1="30" y1="242" x2="44" y2="246" stroke="{pal["cream"]}" stroke-width="2"/>
      </g>
      <!-- Team member 2 (mid-left): broader loyal accountant holding ledger -->
      <g transform="translate(316, 0)">
        <circle cx="0" cy="158" r="24" fill="{pal["soft"]}"/>
        <path d="M -40 278 L -40 226 A 40 40 0 0 1 40 226 L 40 278 Z" fill="{pal["soft"]}"/>
        <rect x="-28" y="276" width="22" height="72" rx="6" fill="{pal["soft"]}"/>
        <rect x="6" y="276" width="22" height="72" rx="6" fill="{pal["soft"]}"/>
        <!-- Ledger block -->
        <rect x="-50" y="220" width="32" height="40" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <line x1="-42" y1="232" x2="-26" y2="232" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <line x1="-42" y1="242" x2="-26" y2="242" stroke="{pal["cream"]}" stroke-width="2"/>
        <line x1="-42" y1="252" x2="-26" y2="252" stroke="{pal["cream"]}" stroke-width="2"/>
      </g>
      <!-- Team member 3 (mid-right): founder holding team line high -->
      <g transform="translate(476, 0)">
        {figure(0, 152, pal["accent"], 1.0)}
        <!-- Raised arm reaching toward shared beacon -->
        <path d="M -18 202 Q -46 168 -66 136" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      </g>
      <!-- Team member 4 (right): sharp lawyer in minimalist wheelchair with briefcase -->
      <g transform="translate(622, 0)">
        <circle cx="0" cy="182" r="21" fill="{pal["cream"]}"/>
        <path d="M -22 212 L 16 212 Q 26 212 26 226 L 26 276 L -24 276 Z" fill="{pal["cream"]}"/>
        <!-- Wheelchair backrest & frame -->
        <path d="M -28 214 L -28 286 L 28 286 L 44 334" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Large crisp wheel -->
        <circle cx="-10" cy="306" r="42" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
        <circle cx="-10" cy="306" r="30" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="10 8"/>
        <circle cx="-10" cy="306" r="8" fill="{pal["accent"]}"/>
        <!-- Front caster -->
        <circle cx="44" cy="342" r="10" fill="{pal["cream"]}"/>
        <!-- Briefcase resting on lap -->
        <rect x="6" y="246" width="38" height="28" rx="4" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <path d="M 18 246 L 18 238 L 32 238 L 32 246" fill="none" stroke="{pal["accent"]}" stroke-width="2.5"/>
      </g>
      <!-- Linking light threads behind shoulders -->
      <path d="M 168 206 Q 242 184 316 202 Q 396 184 476 200 Q 549 194 622 222"
            fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>
    ''')


def _s171_06(pal: dict) -> str:
    """Heavy customs tariff battle fought until reaching a balanced settlement."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Background courthouse/customs colonnade silhouettes -->
      <g opacity="0.22">
        <rect x="92" y="92" width="26" height="280" fill="{pal["cream"]}"/>
        <rect x="164" y="92" width="26" height="280" fill="{pal["cream"]}"/>
        <rect x="610" y="92" width="26" height="280" fill="{pal["cream"]}"/>
        <rect x="682" y="92" width="26" height="280" fill="{pal["cream"]}"/>
        <rect x="64" y="72" width="672" height="20" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Center classical balance scale coming into equilibrium -->
      {halo(400, 174, 118, pal["accent"], 0.4, 0.12)}
      <!-- Base pillar -->
      <rect x="336" y="348" width="128" height="24" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="392" y="128" width="16" height="222" rx="4" fill="{pal["cream"]}"/>
      <circle cx="400" cy="126" r="16" fill="{pal["accent"]}"/>
      <!-- Scale beam tilted only very slightly (fought back to fair deal) -->
      <g transform="translate(400, 126) rotate(-5)">
        <line x1="-226" y1="0" x2="226" y2="0" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <!-- Left hanging chains & heavy tariff weight block -->
        <line x1="-206" y1="0" x2="-246" y2="122" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="-206" y1="0" x2="-166" y2="122" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M -262 122 L -150 122 Q -162 154 -206 154 Q -250 154 -262 122 Z" fill="{pal["muted"]}"/>
        <!-- Heavy dark crate/tariff stamp weight -->
        <rect x="-242" y="64" width="72" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="-226" y1="82" x2="-186" y2="108" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-186" y1="82" x2="-226" y2="108" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Right hanging chains & glowing shipping box + settlement rings -->
        <line x1="206" y1="0" x2="166" y2="122" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="206" y1="0" x2="246" y2="122" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M 150 122 L 262 122 Q 250 154 206 154 Q 162 154 150 122 Z" fill="{pal["cream"]}"/>
        <rect x="172" y="72" width="68" height="50" rx="6" fill="{pal["accent"]}"/>
        <path d="M 192 98 Q 206 80 220 98" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Foreground interlocking agreement rings at base of pillar -->
      <circle cx="384" cy="306" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <circle cx="416" cy="306" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
      {checkmark(400, 232, 20, pal["accent"], pal["cream"])}
    ''')


def _s171_07(pal: dict) -> str:
    """Keep going uphill toward the glowing horizon, never stop even when others doubt."""
    return wrap_svg(f'''
      <!-- Distant bright sunrise horizon portal -->
      {halo(646, 134, 152, pal["accent"], 0.42, 0.16)}
      <circle cx="646" cy="134" r="66" fill="{pal["accent"]}"/>
      <circle cx="646" cy="134" r="38" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Soft distant star sparks -->
      {star4(236, 98, 10, pal["cream"])}
      {star4(442, 76, 8, pal["accent"])}
      {star4(722, 66, 9, pal["cream"])}
      <!-- Doubting shadow clouds drifting behind lower-left -->
      <g opacity="0.45">
        <path d="M 62 248 Q 52 214 88 208 Q 108 182 142 198 Q 168 198 172 226 Q 178 248 150 250 Z" fill="{pal["shadow"]}"/>
        <line x1="94" y1="224" x2="142" y2="224" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 118 160 Q 112 138 136 134 Q 150 118 174 130 Q 188 136 184 156 Z" fill="{pal["shadow"]}"/>
      </g>
      <!-- Layered sweeping mountain / hillside silhouettes climbing right -->
      <path d="M 0 388 Q 220 356 460 278 Q 620 226 800 186 L 800 450 L 0 450 Z" fill="{pal["shadow"]}" opacity="0.58"/>
      <path d="M 0 422 Q 240 374 470 302 Q 640 248 800 206 L 800 450 L 0 450 Z" fill="{pal["bg_dark"]}" opacity="0.72"/>
      <!-- Luminous uphill track ribbon climbing to the horizon -->
      <path d="M 48 446 Q 280 354 646 154 L 664 166 Q 360 368 208 450 Z" fill="{pal["accent"]}" opacity="0.28"/>
      <path d="M 106 450 Q 320 358 652 158" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="10 12" opacity="0.7"/>
      <!-- Lone determined runner silhouette mid-stride uphill -->
      <g transform="translate(362, 246) rotate(-18)">
        <!-- Long shadow down track -->
        <ellipse cx="-26" cy="116" rx="52" ry="9" fill="{pal["bg_dark"]}" opacity="0.65"/>
        <!-- Head -->
        <circle cx="14" cy="0" r="18" fill="{pal["cream"]}"/>
        <!-- Leaning torso -->
        <path d="M -8 28 L 22 24 L 10 78 L -18 76 Z" fill="{pal["cream"]}"/>
        <!-- Front arm forward -->
        <path d="M 18 32 L 42 50 L 58 34" fill="none" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Back arm pumping -->
        <path d="M -6 34 L -32 52 L -46 38" fill="none" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Back leg driving off -->
        <path d="M -12 72 L -36 108 L -58 112" fill="none" stroke="{pal["cream"]}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Front leg striding up -->
        <path d="M 8 72 L 38 92 L 32 122" fill="none" stroke="{pal["cream"]}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Glowing running shoes -->
        <ellipse cx="-62" cy="112" rx="14" ry="6" fill="{pal["accent"]}"/>
        <ellipse cx="36" cy="124" rx="14" ry="6" fill="{pal["accent"]}"/>
      </g>
    ''')


# =============================================================================
# BOOK 1 — Le parole sono finestre (oppure muri) (Rosenberg) — 9 scenes
# =============================================================================

def _s001_01(pal: dict) -> str:
    """Four steps bridge: observe, feel, need, request — defenses lower into open dialogue."""
    nodes = [
        (164, 248, pal["soft"]),
        (316, 198, pal["cream"]),
        (472, 198, pal["cream"]),
        (628, 248, pal["accent"]),
    ]
    connectors = "".join(
        f'<line x1="{nodes[i][0] + 42}" y1="{nodes[i][1]}" x2="{nodes[i + 1][0] - 42}" y2="{nodes[i + 1][1]}" '
        f'stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>'
        for i in range(3)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle receding arch connecting start to finish -->
      <path d="M 104 342 Q 400 72 696 342" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 9" opacity="0.22"/>
      <!-- Left: faint receding defensive wall crack -->
      <g opacity="0.4">
        <rect x="44" y="138" width="44" height="234" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <polyline points="66,144 58,186 72,226 60,268 68,312" fill="none" stroke="{pal["cream"]}" stroke-width="2"/>
      </g>
      <!-- Right: open luminous window/doorway frame -->
      <g transform="translate(712, 152)">
        <rect x="0" y="0" width="44" height="220" rx="4" fill="{pal["accent"]}" opacity="0.28" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <line x1="22" y1="0" x2="22" y2="220" stroke="{pal["accent"]}" stroke-width="2" opacity="0.5"/>
      </g>
      {connectors}
      <!-- Step 1: Observe (minimalist eye) -->
      {halo(164, 248, 56, pal["soft"], 0.35, 0.12)}
      <circle cx="164" cy="248" r="42" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 136 248 Q 164 222 192 248 Q 164 274 136 248 Z" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="164" cy="248" r="9" fill="{pal["accent"]}"/>
      <!-- Step 2: Feel (warm heart) -->
      {halo(316, 198, 58, pal["cream"], 0.35, 0.12)}
      <circle cx="316" cy="198" r="42" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 316 218 C 292 200 290 178 305 175 C 312 173 315 179 316 184 C 317 179 320 173 327 175 C 342 178 340 200 316 218 Z"
            fill="{pal["accent"]}"/>
      <!-- Step 3: Need (sprouting seed / core light) -->
      {halo(472, 198, 58, pal["cream"], 0.35, 0.12)}
      <circle cx="472" cy="198" r="42" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="472" y1="222" x2="472" y2="184" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="458" cy="192" rx="13" ry="7" transform="rotate(-32 458 192)" fill="{pal["accent"]}"/>
      <ellipse cx="486" cy="186" rx="13" ry="7" transform="rotate(32 486 186)" fill="{pal["accent"]}"/>
      <circle cx="472" cy="222" r="5" fill="{pal["cream"]}"/>
      <!-- Step 4: Request (open beacon checkmark) -->
      {halo(628, 248, 64, pal["accent"], 0.5, 0.18)}
      <circle cx="628" cy="248" r="44" fill="{pal["accent"]}"/>
      {checkmark(628, 248, 28, pal["accent"], pal["cream"])}
      <!-- Ground reflection dots -->
      <circle cx="164" cy="340" r="5" fill="{pal["soft"]}"/>
      <circle cx="316" cy="340" r="5" fill="{pal["cream"]}"/>
      <circle cx="472" cy="340" r="5" fill="{pal["cream"]}"/>
      <circle cx="628" cy="340" r="6" fill="{pal["accent"]}"/>
      <line x1="164" y1="290" x2="164" y2="334" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.25"/>
      <line x1="316" y1="240" x2="316" y2="334" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.25"/>
      <line x1="472" y1="240" x2="472" y2="334" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.25"/>
      <line x1="628" y1="292" x2="628" y2="334" stroke="{pal["accent"]}" stroke-width="2" opacity="0.5"/>
    ''')


def _s001_02(pal: dict) -> str:
    """Observe without judging: harsh tangled label vs clearly seeing three pots in the sink."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Harsh judgmental label cloud with sharp spikes -->
      <g transform="translate(200, 178)">
        <polygon points="-112,-34 -74,-52 -88,-84 -42,-66 -12,-98 18,-66 64,-82 52,-46 108,-38 72,-8 104,26 56,28 58,66 12,48 -24,78 -42,42 -96,50 -74,12"
                 fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-20" cy="-6" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
        <circle cx="24" cy="14" r="10" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="-60" y1="16" x2="54" y2="-28" stroke="{pal["accent"]}" stroke-width="4" opacity="0.65"/>
        <!-- Dim sink base below -->
        <rect x="-82" y="138" width="164" height="56" rx="6" fill="{pal["shadow"]}" opacity="0.6"/>
      </g>
      <!-- RIGHT: Calm clear window revealing exactly three concrete pots -->
      {halo(600, 198, 128, pal["accent"], 0.42, 0.14)}
      <!-- Window / magnifying frame -->
      <rect x="466" y="92" width="268" height="218" rx="18" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Kitchen counter & sink basin -->
      <rect x="466" y="256" width="268" height="16" fill="{pal["cream"]}"/>
      <rect x="498" y="272" width="204" height="38" rx="8" fill="{pal["shadow"]}"/>
      <!-- Faucet arc -->
      <path d="M 520 256 L 520 156 Q 520 130 546 130 Q 564 130 564 150" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Three crisp distinct pots (exact visual fact) -->
      <!-- Pot 1 -->
      <rect x="514" y="218" width="54" height="38" rx="6" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="506" y="212" width="70" height="8" rx="3" fill="{pal["cream"]}"/>
      <!-- Pot 2 -->
      <rect x="578" y="198" width="58" height="58" rx="6" fill="{pal["accent"]}"/>
      <rect x="570" y="192" width="74" height="8" rx="3" fill="{pal["cream"]}"/>
      <line x1="636" y1="210" x2="650" y2="210" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Pot 3 -->
      <rect x="646" y="226" width="54" height="30" rx="6" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="638" y="220" width="70" height="8" rx="3" fill="{pal["cream"]}"/>
      <!-- Calm checkmark badge above counter -->
      {checkmark(678, 134, 22, pal["accent"], pal["cream"])}
    ''')


def _s001_03(pal: dict) -> str:
    """Dinner with phone distraction vs expressing real feelings around warm candlelight."""
    return wrap_svg(f'''
      {floor_band(pal, 358)}
      <!-- Dinner table top -->
      <rect x="116" y="266" width="568" height="18" rx="7" fill="{pal["cream"]}"/>
      <rect x="166" y="284" width="18" height="74" fill="{pal["shadow"]}"/>
      <rect x="616" y="284" width="18" height="74" fill="{pal["shadow"]}"/>
      <!-- Left figure (checking/facing away toward old harsh phone glow) -->
      {figure(194, 146, pal["soft"], 0.88)}
      <!-- Right figure (expressing gentle real feeling) -->
      {figure(606, 146, pal["cream"], 0.88)}
      <!-- Old cold phone wedge on left faded off to side -->
      <g transform="translate(274, 232)" opacity="0.52">
        <polygon points="-24,-62 24,-62 6,28 -6,28" fill="{pal["muted"]}" opacity="0.32"/>
        <rect x="-14" y="18" width="44" height="14" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      </g>
      <!-- Centerpiece: warm glowing dinner candle bringing them back together -->
      {halo(400, 186, 108, pal["accent"], 0.44, 0.16)}
      <rect x="388" y="206" width="24" height="60" rx="5" fill="{pal["cream"]}"/>
      <ellipse cx="400" cy="264" rx="22" ry="6" fill="{pal["accent"]}"/>
      <!-- Flame teardrop -->
      <path d="M 400 156 Q 416 184 400 198 Q 384 184 400 156 Z" fill="{pal["accent"]}"/>
      <path d="M 400 172 Q 408 186 400 194 Q 392 186 400 172 Z" fill="{pal["cream"]}"/>
      <!-- Subtle soft heart & droplet orb floating smoothly from right toward candle -->
      <circle cx="512" cy="126" r="34" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <path d="M 512 142 C 492 128 492 110 504 108 C 509 107 511 112 512 116 C 513 112 515 107 520 108 C 532 110 532 128 512 142 Z"
            fill="{pal["accent"]}"/>
      <!-- Smooth connecting ribbon bridging across to Marco -->
      <path d="M 478 126 Q 400 92 262 142" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <circle cx="262" cy="142" r="7" fill="{pal["accent"]}"/>
      <!-- Face-down muted phone placed calmly at far right -->
      <rect x="498" y="252" width="54" height="10" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
    ''')


def _s001_04(pal: dict) -> str:
    """Harsh shouts pass through an empathetic heart-lens and emerge as calm dialogue waves."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Weathered central wall opening into an arched doorway -->
      <rect x="366" y="46" width="68" height="330" fill="{pal["shadow"]}" opacity="0.65"/>
      <path d="M 358 376 L 358 176 A 42 42 0 0 1 442 176 L 442 376 Z" fill="{pal["bg_mid"]}"/>
      <!-- Left: sharp jagged shout rays striking the lens -->
      <polyline points="118,162 172,188 158,208 242,202 224,224 316,220"
                fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linejoin="round" opacity="0.72"/>
      <polyline points="134,274 188,246 184,264 252,240 250,256 318,236"
                fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round" opacity="0.65"/>
      <!-- Left speaker silhouette -->
      {figure(108, 184, pal["soft"], 0.85)}
      <!-- Center: radiant magnifying heart-lens inside arch doorway -->
      {halo(400, 224, 96, pal["accent"], 0.55, 0.2)}
      <circle cx="400" cy="224" r="64" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="224" r="50" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.6"/>
      <path d="M 400 252 C 368 230 368 202 386 198 C 394 196 398 203 400 208 C 402 203 406 196 414 198 C 432 202 432 230 400 252 Z"
            fill="{pal["accent"]}"/>
      <!-- Right: smooth warm concentric dialogue waves emerging -->
      <path d="M 476 178 Q 518 224 476 270" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 510 156 Q 566 224 510 292" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.78"/>
      <path d="M 546 138 Q 614 224 546 310" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.55"/>
      <!-- Right receptive listener silhouette -->
      {figure(676, 184, pal["cream"], 0.85)}
    ''')


def _s001_05(pal: dict) -> str:
    """Rigid locked demand barrier vs branching open request welcoming alternatives."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Rigid locked single-lane demand gate -->
      <g transform="translate(200, 210)" opacity="0.75">
        <line x1="-114" y1="108" x2="114" y2="108" stroke="{pal["muted"]}" stroke-width="6"/>
        <rect x="-78" y="-92" width="156" height="200" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Heavy vertical prison bars -->
        <line x1="-38" y1="-92" x2="-38" y2="108" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="0" y1="-92" x2="0" y2="108" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="38" y1="-92" x2="38" y2="108" stroke="{pal["muted"]}" stroke-width="5"/>
        <!-- Heavy lock -->
        <circle cx="0" cy="8" r="28" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -9 6 L -9 -4 A 9 9 0 0 1 9 -4 L 9 6" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="-12" y="6" width="24" height="18" rx="3" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Graceful Y-branching request path welcoming a no & alternative -->
      {halo(592, 162, 128, pal["accent"], 0.4, 0.14)}
      <!-- Trunk path from bottom center splitting gracefully into two open arches -->
      <path d="M 592 362 L 592 264" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 592 264 Q 592 204 514 156" fill="none" stroke="{pal["soft"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 592 264 Q 592 204 670 156" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Center fork node -->
      <circle cx="592" cy="264" r="18" fill="{pal["cream"]}"/>
      <circle cx="592" cy="264" r="7" fill="{pal["accent"]}"/>
      <!-- Left option arch (respectful 'no' / alternative door) -->
      <g transform="translate(506, 134)">
        <path d="M -34 28 L -34 -12 A 34 34 0 0 1 34 -12 L 34 28 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="0" cy="-6" r="11" fill="{pal["soft"]}"/>
      </g>
      <!-- Right option arch (agreed alternative document / lab report) -->
      <g transform="translate(678, 134)">
        <path d="M -38 28 L -38 -14 A 38 38 0 0 1 38 -14 L 38 28 Z" fill="{pal["accent"]}"/>
        <rect x="-18" y="-26" width="36" height="44" rx="4" fill="{pal["cream"]}"/>
        <line x1="-10" y1="-12" x2="10" y2="-12" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="-10" y1="-2" x2="10" y2="-2" stroke="{pal["shadow"]}" stroke-width="2.5"/>
        <line x1="-10" y1="8" x2="4" y2="8" stroke="{pal["shadow"]}" stroke-width="2.5"/>
      </g>
    ''')


def _s001_06(pal: dict) -> str:
    """Empathetic listening: partner sets aside advice and holds calm resonant space."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Faded deflected downward advice arrows upper-left -->
      <g opacity="0.28">
        <line x1="156" y1="68" x2="188" y2="118" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="4 5"/>
        <polygon points="192,126 180,116 194,110" fill="{pal["muted"]}"/>
        <line x1="238" y1="54" x2="238" y2="106" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="4 5"/>
        <polygon points="238,116 230,102 246,102" fill="{pal["muted"]}"/>
      </g>
      <!-- Left: tired figure with heavy dark thought cloud softening as it flows right -->
      {figure(208, 178, pal["soft"], 0.92)}
      <path d="M 158 148 Q 148 112 184 106 Q 204 82 238 98 Q 268 102 264 134 Q 260 156 226 156 L 174 156 Z"
            fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Soft luminous ribbon drawn gracefully from cloud into listening ear shell -->
      <path d="M 266 130 Q 372 110 472 186" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 272 146 Q 378 140 468 212" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.65"/>
      <!-- Center-right: vast warm acoustic crescent halo framing attentive listener -->
      {halo(562, 224, 148, pal["accent"], 0.4, 0.14)}
      <path d="M 526 98 A 128 128 0 0 0 526 350" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 548 134 A 92 92 0 0 0 548 314" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.65"/>
      <!-- Calm grounded listening figure -->
      {figure(596, 170, pal["cream"], 0.96)}
      {star4(386, 118, 11, pal["cream"])}
    ''')


def _s001_07(pal: dict) -> str:
    """Self-empathy: tight knot in the throat unravels into calm breathing rings before a tense meeting."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Faint distant meeting-room door background right -->
      <g transform="translate(658, 126)" opacity="0.28">
        <rect x="0" y="0" width="84" height="256" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <circle cx="16" cy="140" r="5" fill="{pal["cream"]}"/>
      </g>
      <!-- Expanding concentric calm breath rings centered on chest/heart -->
      <circle cx="386" cy="216" r="176" fill="none" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="6 10" opacity="0.2"/>
      <circle cx="386" cy="216" r="134" fill="{pal["accent"]}" opacity="0.1"/>
      <circle cx="386" cy="216" r="102" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.45"/>
      <circle cx="386" cy="216" r="72" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.35"/>
      <!-- Calm centered bust silhouette -->
      <g transform="translate(386, 0)">
        <circle cx="0" cy="134" r="46" fill="{pal["cream"]}"/>
        <path d="M -98 382 L -98 286 A 98 98 0 0 1 98 286 L 98 382 Z" fill="{pal["cream"]}"/>
        <!-- Throat tight knot unraveling into luminous smooth spiral -->
        <path d="M -22 194 C -12 178 12 210 22 194" fill="none" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.45"/>
        <!-- Unraveled glowing upward breath ribbons -->
        <path d="M 0 198 C -28 176 -62 178 -86 154" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>
        <path d="M 0 198 C 28 176 62 178 86 154" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>
        <!-- Radiant inner clarity star inside chest -->
        {halo(0, 266, 48, pal["accent"], 0.6, 0.22)}
        <circle cx="0" cy="266" r="24" fill="{pal["accent"]}"/>
        {star4(0, 266, 15, pal["cream"])}
      </g>
      <!-- Quiet breathing sparkles -->
      {star4(236, 134, 9, pal["cream"])}
      {star4(538, 128, 10, pal["accent"])}
    ''')


def _s001_08(pal: dict) -> str:
    """Anger as a signal: overdue bill spark on the surface, hidden need for safety beneath."""
    return wrap_svg(f'''
      <!-- Deep cross-section split: table surface above, hidden core below -->
      <rect x="0" y="214" width="800" height="236" fill="{pal["shadow"]}" opacity="0.72"/>
      <line x1="0" y1="214" x2="800" y2="214" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="10 8" opacity="0.62"/>
      <!-- ABOVE TABLE: overdue bill + fiery spark triangle -->
      <g transform="translate(400, 146)">
        <!-- Radiating anger zigzags -->
        <polyline points="-112,-34 -78,-22 -90,-4 -54,6" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.65"/>
        <polyline points="112,-34 78,-22 90,-4 54,6" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.65"/>
        <!-- Stylized flame spark peak -->
        <path d="M 0 -92 Q 36 -42 26 12 Q 16 -2 0 -18 Q -16 -2 -26 12 Q -36 -42 0 -92 Z" fill="{pal["accent"]}"/>
        <!-- Overdue bill envelope resting on table -->
        <rect x="-66" y="18" width="132" height="44" rx="5" fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="2.5"/>
        <polyline points="-66,18 0,46 66,18" fill="none" stroke="{pal["shadow"]}" stroke-width="2.5"/>
        <circle cx="44" cy="48" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Tip-of-iceberg connecting vertical beam plunging beneath the surface -->
      <polygon points="348,214 452,214 552,334 248,334" fill="{pal["accent"]}" opacity="0.14"/>
      <polygon points="292,284 508,284 400,418" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- BELOW SURFACE: true calm need — sturdy protective shield cradling warm glowing heart -->
      {halo(400, 326, 78, pal["accent"], 0.48, 0.18)}
      <path d="M 358 286 L 442 286 L 442 326 Q 442 362 400 382 Q 358 362 358 326 Z"
            fill="{pal["cream"]}"/>
      <path d="M 400 350 C 378 334 378 314 391 312 C 396 311 399 316 400 319 C 401 316 404 311 409 312 C 422 314 422 334 400 350 Z"
            fill="{pal["accent"]}"/>
      <!-- Calm foundation bars flanking iceberg -->
      <line x1="120" y1="326" x2="220" y2="326" stroke="{pal["soft"]}" stroke-width="2" opacity="0.45"/>
      <line x1="580" y1="326" x2="680" y2="326" stroke="{pal["soft"]}" stroke-width="2" opacity="0.45"/>
    ''')


def _s001_09(pal: dict) -> str:
    """Specific gratitude highlights the exact proofread contract line, glowing deeply."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Left: dim generic praise bubbles drifting away unnoticed -->
      <g opacity="0.34" transform="translate(116, 128)">
        <rect x="0" y="0" width="112" height="50" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="22" y1="25" x2="90" y2="25" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="28" y="88" width="96" height="44" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="48" y1="110" x2="104" y2="110" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="14" cy="176" r="14" fill="{pal["muted"]}"/>
      </g>
      <!-- Center-right hero: crisp contract document under glowing magnifying lens -->
      {halo(472, 224, 152, pal["accent"], 0.42, 0.14)}
      <g transform="translate(316, 86)">
        <rect x="0" y="0" width="236" height="278" rx="12" fill="{pal["cream"]}"/>
        <!-- Contract header bar -->
        <rect x="30" y="34" width="118" height="14" rx="4" fill="{pal["shadow"]}"/>
        <!-- Normal muted lines -->
        <rect x="30" y="76" width="176" height="8" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
        <rect x="30" y="100" width="152" height="8" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
        <!-- Highlighted specific line noticed with gratitude -->
        <rect x="20" y="128" width="196" height="46" rx="8" fill="{pal["accent"]}" opacity="0.22"/>
        <rect x="30" y="146" width="142" height="10" rx="5" fill="{pal["accent"]}"/>
        {checkmark(192, 151, 14, pal["accent"], pal["cream"])}
        <!-- Remaining lines -->
        <rect x="30" y="198" width="172" height="8" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
        <rect x="30" y="222" width="128" height="8" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
      </g>
      <!-- Magnifying glass handle leaning neatly on highlighted row -->
      <g transform="translate(508, 236)">
        <circle cx="0" cy="0" r="46" fill="none" stroke="{pal["accent"]}" stroke-width="8"/>
        <line x1="34" y1="34" x2="88" y2="88" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      </g>
      <!-- Glowing gratitude heart badge rising above document -->
      <g transform="translate(566, 98)">
        <circle cx="0" cy="0" r="34" fill="{pal["accent"]}"/>
        <path d="M 0 15 C -17 2 -17 -14 -7 -16 C -3 -17 -1 -12 0 -9 C 1 -12 3 -17 7 -16 C 17 -14 17 2 0 15 Z"
              fill="{pal["cream"]}"/>
      </g>
      {star4(644, 158, 12, pal["cream"])}
      {star4(284, 108, 10, pal["accent"])}
    ''')


# =============================================================================
# BOOK 79 — Ingoia il rospo! (Brian Tracy) — 8 scenes
# =============================================================================

def _frog(cx: float, cy: float, scale: float, fill_col: str, belly_col: str, eye_col: str, stroke_col: str = "") -> str:
    """Minimalist geometric editorial frog silhouette."""
    st = f'stroke="{stroke_col}" stroke-width="3"' if stroke_col else ""
    return (
        f'<g transform="translate({cx},{cy}) scale({scale})">'
        # Hind folded legs
        f'<ellipse cx="-48" cy="24" rx="28" ry="18" transform="rotate(-18 -48 24)" fill="{fill_col}" {st}/>'
        f'<ellipse cx="48" cy="24" rx="28" ry="18" transform="rotate(18 48 24)" fill="{fill_col}" {st}/>'
        # Wide rounded torso
        f'<ellipse cx="0" cy="6" rx="58" ry="42" fill="{fill_col}" {st}/>'
        # Belly curve
        f'<ellipse cx="0" cy="20" rx="34" ry="20" fill="{belly_col}" opacity="0.28"/>'
        # Raised bulging eye mounds
        f'<circle cx="-26" cy="-34" r="18" fill="{fill_col}" {st}/>'
        f'<circle cx="26" cy="-34" r="18" fill="{fill_col}" {st}/>'
        f'<circle cx="-26" cy="-34" r="9" fill="{eye_col}"/>'
        f'<circle cx="26" cy="-34" r="9" fill="{eye_col}"/>'
        f'<circle cx="-24" cy="-36" r="4" fill="{fill_col}"/>'
        f'<circle cx="28" cy="-36" r="4" fill="{fill_col}"/>'
        # Wide calm mouth line
        f'<path d="M -30 0 Q 0 14 30 0" fill="none" stroke="{eye_col}" stroke-width="3.5" stroke-linecap="round"/>'
        f'</g>'
    )


def _s079_01(pal: dict) -> str:
    """Eat the frog first thing in the morning: bright frog on ceramic plate at sunrise."""
    return wrap_svg(f'''
      {floor_band(pal, 342)}
      <!-- Rising morning sun arch behind plate -->
      <circle cx="400" cy="236" r="182" fill="{pal["accent"]}" opacity="0.12"/>
      <path d="M 248 342 A 152 152 0 0 1 552 342 Z" fill="{pal["accent"]}" opacity="0.26"/>
      <!-- Sun rays -->
      <line x1="400" y1="54" x2="400" y2="86" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>
      <line x1="296" y1="92" x2="318" y2="114" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>
      <line x1="504" y1="92" x2="482" y2="114" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>
      <!-- Dim ignored emails drifting away at edges -->
      <g opacity="0.34">
        <rect x="82" y="138" width="66" height="44" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(-12 115 160)"/>
        <polyline points="82,142 115,164 148,142" fill="none" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(-12 115 160)"/>
        <rect x="652" y="152" width="66" height="44" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(14 685 174)"/>
        <polyline points="652,156 685,178 718,156" fill="none" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(14 685 174)"/>
      </g>
      <!-- Cutlery flanking ceramic plate -->
      <g transform="translate(198, 224)">
        <rect x="-5" y="24" width="10" height="106" rx="4" fill="{pal["cream"]}"/>
        <rect x="-12" y="-12" width="4" height="42" rx="2" fill="{pal["cream"]}"/>
        <rect x="-2" y="-12" width="4" height="42" rx="2" fill="{pal["cream"]}"/>
        <rect x="8" y="-12" width="4" height="42" rx="2" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(602, 224)">
        <rect x="-5" y="34" width="10" height="96" rx="4" fill="{pal["cream"]}"/>
        <path d="M -6 36 L -6 -10 Q 14 -6 10 36 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Ceramic plate -->
      <ellipse cx="400" cy="316" rx="166" ry="38" fill="{pal["cream"]}"/>
      <ellipse cx="400" cy="312" rx="126" ry="26" fill="none" stroke="{pal["shadow"]}" stroke-width="2.5" opacity="0.28"/>
      <!-- Bold hero frog sitting proudly on morning plate -->
      {_frog(400, 260, 1.32, pal["accent"], pal["cream"], pal["bg_dark"])}
      {star4(306, 174, 11, pal["cream"])}
      {star4(498, 168, 9, pal["cream"])}
    ''')


def _s079_02(pal: dict) -> str:
    """Two frogs on the desk: do the biggest, ugliest one (hard phone call) first."""
    return wrap_svg(f'''
      {floor_band(pal, 358)}
      <!-- Subtle comparison desk line -->
      <line x1="88" y1="358" x2="712" y2="358" stroke="{pal["cream"]}" stroke-width="3" opacity="0.35"/>
      <!-- Left: small easy task frog beside neat invoice stack -->
      <g transform="translate(182, 0)" opacity="0.72">
        <rect x="-56" y="304" width="112" height="54" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="-38" y1="322" x2="38" y2="322" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
        <line x1="-38" y1="338" x2="22" y2="338" stroke="{pal["cream"]}" stroke-width="3" opacity="0.4"/>
        {_frog(0, 268, 0.72, pal["soft"], pal["cream"], pal["shadow"])}
      </g>
      <!-- Right: huge looming difficult frog perched on classic ringing telephone -->
      {halo(528, 206, 152, pal["accent"], 0.48, 0.16)}
      <!-- Acoustic ringing arcs -->
      <path d="M 382 146 Q 354 118 378 88" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 674 146 Q 702 118 678 88" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Vintage telephone base under big frog -->
      <g transform="translate(528, 316)">
        <path d="M -98 42 L -74 -12 L 74 -12 L 98 42 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="0" cy="18" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="4 5"/>
        <!-- Handset cradle -->
        <rect x="-112" y="-26" width="224" height="22" rx="11" fill="{pal["cream"]}"/>
      </g>
      <!-- Towering hero frog -->
      {_frog(528, 226, 1.56, pal["accent"], pal["cream"], pal["bg_dark"], pal["cream"])}
      <!-- Priority downward pointer badge straight over the biggest frog -->
      <polygon points="528,118 504,76 552,76" fill="{pal["cream"]}"/>
      <line x1="256" y1="210" x2="352" y2="210" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>
    ''')


def _s079_03(pal: dict) -> str:
    """Plan the night before: chaotic reactive morning desk vs serene ordered desk ready at dawn."""
    return wrap_svg(f'''
      {floor_band(pal, 362)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Unplanned chaotic morning chasing pings -->
      <g transform="translate(200, 0)" opacity="0.72">
        <!-- Cluttered overlapping bubbles -->
        <rect x="-132" y="102" width="116" height="58" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" transform="rotate(-9 -74 131)"/>
        <rect x="6" y="76" width="124" height="62" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5" transform="rotate(8 68 107)"/>
        <rect x="-78" y="176" width="142" height="52" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" transform="rotate(4 -7 202)"/>
        <!-- Stress clock bouncing -->
        <circle cx="-86" cy="288" r="36" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-86" y1="288" x2="-86" y2="266" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="-86" y1="288" x2="-68" y2="296" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <!-- Messy tilted papers -->
        <rect x="-12" y="294" width="108" height="64" rx="4" fill="{pal["muted"]}" transform="rotate(-10 42 326)"/>
        <rect x="2" y="298" width="108" height="64" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="1.5" transform="rotate(6 56 330)"/>
      </g>
      <!-- RIGHT: Serene moon-to-dawn planned desk ready to execute -->
      {halo(600, 214, 134, pal["accent"], 0.42, 0.14)}
      <!-- Tiny peaceful crescent moon top-right -->
      <path d="M 692 66 A 22 22 0 1 0 718 96 A 16 16 0 1 1 692 66 Z" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Clean ordered clipboard centered -->
      <g transform="translate(502, 108)">
        <rect x="0" y="14" width="196" height="236" rx="12" fill="{pal["cream"]}"/>
        <!-- Top brass clip -->
        <rect x="64" y="0" width="68" height="26" rx="6" fill="{pal["accent"]}"/>
        <!-- Item 1 glowing ready to start -->
        <rect x="20" y="56" width="156" height="44" rx="8" fill="{pal["accent"]}" opacity="0.24"/>
        <circle cx="44" cy="78" r="10" fill="{pal["accent"]}"/>
        <rect x="66" y="72" width="94" height="12" rx="5" fill="{pal["accent"]}"/>
        <!-- Item 2 calm -->
        <circle cx="44" cy="136" r="9" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
        <rect x="66" y="130" width="84" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.45"/>
        <!-- Item 3 calm -->
        <circle cx="44" cy="186" r="9" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
        <rect x="66" y="180" width="66" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.45"/>
      </g>
      {checkmark(690, 178, 22, pal["accent"], pal["cream"])}
    ''')


def _s079_04(pal: dict) -> str:
    """Pareto 80/20 rule: many tiny tasks on one side outweighed by a few massive high-value ones."""
    pebbles = [
        (134, 248), (168, 250), (202, 248), (236, 250), (266, 248),
        (150, 228), (186, 226), (220, 228), (252, 228),
        (168, 208), (204, 206), (236, 208),
        (186, 188), (220, 190),
        (202, 170),
    ]
    pebble_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="12" fill="{pal["muted"]}" opacity="0.78"/>'
        for x, y in pebbles
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Subtle radiating arcs behind lever -->
      <circle cx="400" cy="242" r="226" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="5 10" opacity="0.16"/>
      <!-- Center fulcrum triangle -->
      <polygon points="400,256 346,378 454,378" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="256" r="14" fill="{pal["cream"]}"/>
      <!-- Heavily tipped balance beam (right side decisively heavier!) -->
      <g transform="translate(400, 256) rotate(13)">
        <line x1="-256" y1="0" x2="256" y2="0" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <!-- Left tray high with tiny tasks -->
        <rect x="-284" y="-14" width="176" height="12" rx="5" fill="{pal["soft"]}"/>
        <!-- Right tray low cradling massive golden yield -->
        <rect x="108" y="-14" width="176" height="12" rx="5" fill="{pal["accent"]}"/>
      </g>
      <!-- Left cluster of 15 tiny muted dots floating above tipped left tray -->
      <g transform="translate(6, -54)">
        {pebble_svg}
      </g>
      <!-- Right trio of luminous massive high-impact spheres tipping the scale -->
      {halo(584, 242, 118, pal["accent"], 0.45, 0.16)}
      <circle cx="552" cy="264" r="36" fill="{pal["accent"]}"/>
      <circle cx="628" cy="268" r="32" fill="{pal["cream"]}"/>
      <circle cx="588" cy="204" r="40" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {star4(588, 204, 18, pal["cream"])}
    ''')


def _s079_05(pal: dict) -> str:
    """ABCDE hierarchy: towering glowing priority pillar stepping down to tiny optional items."""
    bars = [
        (112, 108, 98, 266, pal["accent"], 1.0),
        (238, 178, 86, 196, pal["cream"], 0.94),
        (356, 238, 76, 136, pal["soft"], 0.85),
        (466, 294, 68, 80, pal["muted"], 0.7),
        (566, 336, 62, 38, pal["shadow"], 0.75),
    ]
    bar_svg = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}" opacity="{op}" '
        f'stroke="{pal["cream"]}" stroke-width="{"3" if i == 0 else "1.8"}"/>'
        for i, (x, y, w, h, c, op) in enumerate(bars)
    )
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Steep descending priority curve guiding the eye -->
      <path d="M 160 88 Q 360 156 646 332" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 9" opacity="0.55"/>
      {halo(161, 128, 92, pal["accent"], 0.5, 0.16)}
      {bar_svg}
      <!-- Crown star / slide-deck screen perched atop the top priority block -->
      <rect x="130" y="132" width="62" height="44" rx="5" fill="{pal["cream"]}"/>
      <line x1="142" y1="148" x2="180" y2="148" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="142" y1="162" x2="168" y2="162" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
      {star4(161, 76, 18, pal["cream"])}
      <!-- Tiny drifting optional dots far right -->
      <circle cx="678" cy="354" r="10" fill="{pal["muted"]}" opacity="0.45"/>
      <circle cx="712" cy="362" r="7" fill="{pal["muted"]}" opacity="0.32"/>
      <!-- Subtle pedestal dots inside pillars 2 & 3 -->
      <circle cx="281" cy="212" r="10" fill="{pal["shadow"]}" opacity="0.4"/>
      <circle cx="394" cy="268" r="8" fill="{pal["shadow"]}" opacity="0.38"/>
    ''')


def _s079_06(pal: dict) -> str:
    """Think of consequences: a quick chat ping dead-ends while the key proposal leads far ahead."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Crossroads origin point bottom-center-left -->
      <!-- Left short dead-end path: tiny distracting chat ping -->
      <path d="M 326 376 Q 266 286 206 238" fill="none" stroke="{pal["muted"]}" stroke-width="18" stroke-linecap="round" opacity="0.42"/>
      <g transform="translate(178, 174)">
        <rect x="-56" y="-36" width="112" height="62" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-22" cy="-5" r="6" fill="{pal["muted"]}"/>
        <circle cx="0" cy="-5" r="6" fill="{pal["muted"]}"/>
        <circle cx="22" cy="-5" r="6" fill="{pal["muted"]}"/>
        <!-- Tiny puff of smoke dead-end above -->
        <circle cx="-38" cy="-64" r="14" fill="{pal["shadow"]}" opacity="0.4"/>
        <circle cx="24" cy="-76" r="10" fill="{pal["shadow"]}" opacity="0.35"/>
      </g>
      <!-- Right sweeping luminous long-consequence road climbing toward client trophy/contract -->
      <path d="M 326 376 Q 416 256 618 158" fill="none" stroke="{pal["accent"]}" stroke-width="26" stroke-linecap="round" opacity="0.9"/>
      <path d="M 326 376 Q 416 256 618 158" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="10 12" opacity="0.72"/>
      <!-- Origin decision node -->
      <circle cx="326" cy="368" r="24" fill="{pal["cream"]}"/>
      <circle cx="326" cy="368" r="9" fill="{pal["accent"]}"/>
      <!-- Destination: glowing sealed contract / key client pillar -->
      {halo(618, 146, 98, pal["accent"], 0.48, 0.16)}
      <g transform="translate(566, 86)">
        <rect x="0" y="0" width="104" height="122" rx="10" fill="{pal["cream"]}"/>
        <rect x="20" y="24" width="64" height="10" rx="4" fill="{pal["accent"]}"/>
        <rect x="20" y="48" width="54" height="7" rx="3" fill="{pal["shadow"]}" opacity="0.45"/>
        <rect x="20" y="66" width="62" height="7" rx="3" fill="{pal["shadow"]}" opacity="0.45"/>
        {checkmark(76, 96, 18, pal["accent"], pal["cream"])}
      </g>
      {star4(504, 108, 11, pal["cream"])}
    ''')


def _s079_07(pal: dict) -> str:
    """Procrastinate creatively: leave minor files undone and ship the crucial proposal by evening."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, False)}
      <!-- Subtle shared evening crescent sky -->
      <path d="M 382 72 A 22 22 0 1 0 408 102 A 16 16 0 1 1 382 72 Z" fill="{pal["cream"]}" opacity="0.4"/>
      <!-- LEFT (smart procrastination): key proposal launched upward, old folders left peacefully -->
      {halo(204, 178, 112, pal["accent"], 0.45, 0.15)}
      <!-- Launched glowing proposal envelope with wings/upward motion -->
      <g transform="translate(122, 134)">
        <rect x="0" y="0" width="164" height="104" rx="10" fill="{pal["cream"]}"/>
        <polyline points="0,4 82,62 164,4" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
        {checkmark(136, 82, 22, pal["accent"], pal["cream"])}
      </g>
      <!-- Tiny resting low-priority folders left calmly behind -->
      <g transform="translate(96, 314)" opacity="0.52">
        <rect x="0" y="10" width="74" height="42" rx="4" fill="{pal["muted"]}"/>
        <rect x="0" y="0" width="32" height="12" rx="3" fill="{pal["muted"]}"/>
        <rect x="134" y="16" width="66" height="36" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      </g>
      <!-- RIGHT (bad procrastination): piles of tiny check chips, giant crucial proposal sinking -->
      <g transform="translate(600, 0)" opacity="0.72">
        <!-- Confetti of tiny trivial tasks done -->
        <circle cx="-86" cy="126" r="14" fill="{pal["soft"]}"/>
        <circle cx="-38" cy="106" r="11" fill="{pal["muted"]}"/>
        <circle cx="18" cy="134" r="13" fill="{pal["soft"]}"/>
        <circle cx="72" cy="116" r="12" fill="{pal["muted"]}"/>
        <circle cx="-62" cy="166" r="10" fill="{pal["muted"]}"/>
        <circle cx="48" cy="168" r="10" fill="{pal["soft"]}"/>
        <!-- Giant heavy untouched dark proposal block sinking into shadow pit -->
        <rect x="-102" y="242" width="204" height="124" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-68" y1="286" x2="68" y2="286" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="-68" y1="316" x2="36" y2="316" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Downward arrow pushing it back another day -->
        <path d="M 0 186 L 0 226" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="0,234 -12,216 12,216" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s079_08(pal: dict) -> str:
    """Single-tasking: keep notifications outside the focus ring so the steady flame boils the pot."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Protective outer focus shield ring keeping notifications out -->
      <circle cx="400" cy="224" r="158" fill="{pal["accent"]}" opacity="0.08"/>
      <circle cx="400" cy="224" r="158" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="10 8" opacity="0.45"/>
      <!-- Bounced distraction notification bells outside the shield -->
      <g opacity="0.48">
        <!-- Left bell -->
        <g transform="translate(148, 166) rotate(-18)">
          <path d="M -22 18 L 22 18 L 16 -10 A 16 16 0 0 0 -16 -10 Z" fill="{pal["muted"]}"/>
          <circle cx="0" cy="22" r="6" fill="{pal["cream"]}"/>
          <line x1="-26" y1="-26" x2="26" y2="26" stroke="{pal["accent"]}" stroke-width="3.5"/>
        </g>
        <!-- Right chat ping -->
        <g transform="translate(652, 178) rotate(14)">
          <rect x="-26" y="-20" width="52" height="36" rx="10" fill="{pal["muted"]}"/>
          <circle cx="22" cy="-16" r="8" fill="{pal["accent"]}"/>
          <line x1="-28" y1="-24" x2="28" y2="24" stroke="{pal["cream"]}" stroke-width="3.5"/>
        </g>
        <!-- Lower-left envelope -->
        <g transform="translate(172, 292) rotate(12)">
          <rect x="-24" y="-16" width="48" height="32" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
          <polyline points="-24,-16 0,2 24,-16" fill="none" stroke="{pal["muted"]}" stroke-width="2"/>
        </g>
      </g>
      <!-- Steady uninterrupted stove burner & roaring flame -->
      <rect x="304" y="348" width="192" height="20" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Continuous glowing flame peaks -->
      <path d="M 326 348 Q 338 308 352 342 Q 372 288 392 340 Q 410 282 428 340 Q 448 294 468 342 Q 478 318 474 348 Z"
            fill="{pal["accent"]}"/>
      <!-- Saucepan resting solidly over flame -->
      <rect x="308" y="216" width="184" height="104" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="492" y="232" width="76" height="18" rx="9" fill="{pal["cream"]}"/>
      <ellipse cx="400" cy="216" rx="92" ry="18" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Lively boiling bubbles inside rim -->
      <circle cx="364" cy="208" r="10" fill="{pal["cream"]}"/>
      <circle cx="408" cy="198" r="14" fill="{pal["cream"]}" opacity="0.92"/>
      <circle cx="446" cy="210" r="8" fill="{pal["cream"]}"/>
      <circle cx="384" cy="184" r="6" fill="{pal["accent"]}"/>
      <!-- Bold steady rising steam curls -->
      <path d="M 358 178 Q 340 142 364 110 Q 382 88 366 66" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.82"/>
      <path d="M 404 172 Q 422 134 398 102 Q 384 80 404 54" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 448 180 Q 466 146 444 114 Q 430 96 446 76" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
    ''')


# =============================================================================
# BOOK 104 — The Mom Test (Rob Fitzpatrick) — 7 scenes
# =============================================================================

def _s104_01(pal: dict) -> str:
    """The Mom Test: polite glowing tablet praise vs real printed cookbook used every day."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Sleek tablet surrounded by polite flattering smile-heart ribbon -->
      <g transform="translate(200, 214)" opacity="0.72">
        <rect x="-78" y="-102" width="156" height="204" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="-60" y="-78" width="120" height="148" rx="6" fill="{pal["bg_mid"]}"/>
        <!-- Recipe tiles -->
        <rect x="-46" y="-62" width="42" height="42" rx="6" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="4" y="-62" width="42" height="42" rx="6" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="-46" y="-8" width="92" height="14" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="-46" y="18" width="68" height="10" rx="4" fill="{pal["muted"]}" opacity="0.35"/>
        <!-- Flattering polite heart bubble hovering above -->
        <circle cx="72" cy="-98" r="28" fill="{pal["accent_soft"]}"/>
        <path d="M 72 -85 C 58 -96 58 -110 66 -112 C 69 -113 71 -109 72 -106 C 73 -109 75 -113 78 -112 C 86 -110 86 -96 72 -85 Z"
              fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Reality — open well-loved printed cookbook + wooden spoon -->
      {halo(600, 224, 134, pal["accent"], 0.44, 0.14)}
      <g transform="translate(600, 238)">
        <!-- Wooden spoon resting behind -->
        <g transform="translate(76, -86) rotate(28)">
          <rect x="-6" y="10" width="12" height="128" rx="6" fill="{pal["accent_soft"]}"/>
          <ellipse cx="0" cy="-4" rx="22" ry="30" fill="{pal["accent"]}"/>
        </g>
        <!-- Open book cover -->
        <rect x="-122" y="-58" width="244" height="150" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Left page -->
        <path d="M -112 -48 Q -58 -60 0 -46 L 0 82 Q -58 68 -112 80 Z" fill="{pal["cream"]}"/>
        <!-- Right page -->
        <path d="M 112 -48 Q 58 -60 0 -46 L 0 82 Q 58 68 112 80 Z" fill="{pal["cream"]}" opacity="0.92"/>
        <!-- Book printed lines -->
        <line x1="-92" y1="-16" x2="-22" y2="-16" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.35"/>
        <line x1="-92" y1="6" x2="-28" y2="6" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.35"/>
        <line x1="-92" y1="28" x2="-22" y2="28" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.35"/>
        <rect x="24" y="-22" width="66" height="44" rx="5" fill="{pal["accent"]}" opacity="0.28"/>
        <line x1="24" y1="42" x2="88" y2="42" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.35"/>
        <!-- Ribbon bookmark draped over spine -->
        <path d="M -6 -46 L 6 -46 L 6 106 L 0 96 L -6 106 Z" fill="{pal["accent"]}"/>
      </g>
      {checkmark(692, 134, 22, pal["accent"], pal["cream"])}
    ''')


def _s104_02(pal: dict) -> str:
    """Past vs future: solid paid receipts/coins behind vs hazy hollow promise clouds ahead."""
    return wrap_svg(f'''
      {floor_band(pal, 362)}
      <!-- Timeline baseline running across -->
      <line x1="68" y1="318" x2="732" y2="318" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <!-- Center vertical NOW divider pin -->
      <line x1="400" y1="78" x2="400" y2="362" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 8"/>
      <circle cx="400" cy="318" r="14" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- LEFT (PAST — concrete verified spend): solid stacked coins & stamped receipt -->
      {halo(222, 222, 128, pal["accent"], 0.42, 0.14)}
      <!-- Receipt sheet -->
      <g transform="translate(106, 118)">
        <path d="M 0 0 L 116 0 L 116 196 L 100 184 L 84 196 L 68 184 L 52 196 L 36 184 L 20 196 L 0 184 Z"
              fill="{pal["cream"]}"/>
        <rect x="20" y="28" width="76" height="10" rx="4" fill="{pal["accent"]}"/>
        <line x1="20" y1="62" x2="94" y2="62" stroke="{pal["shadow"]}" stroke-width="5" opacity="0.4"/>
        <line x1="20" y1="88" x2="82" y2="88" stroke="{pal["shadow"]}" stroke-width="5" opacity="0.4"/>
        <line x1="20" y1="114" x2="94" y2="114" stroke="{pal["shadow"]}" stroke-width="5" opacity="0.4"/>
        {checkmark(80, 154, 18, pal["accent"], pal["cream"])}
      </g>
      <!-- Rising solid coin stack -->
      <g transform="translate(294, 304)">
        <ellipse cx="0" cy="0" rx="34" ry="11" fill="{pal["accent"]}"/>
        <rect x="-34" y="-36" width="68" height="36" fill="{pal["accent_soft"]}"/>
        <ellipse cx="0" cy="-36" rx="34" ry="11" fill="{pal["accent"]}"/>
        <rect x="-34" y="-72" width="68" height="36" fill="{pal["accent_soft"]}"/>
        <ellipse cx="0" cy="-72" rx="34" ry="11" fill="{pal["accent"]}"/>
        <rect x="-34" y="-108" width="68" height="36" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="-108" rx="34" ry="11" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT (FUTURE — hollow promises): fading dashed ghost bubbles drifting up -->
      <g opacity="0.48">
        <path d="M 468 248 Q 456 206 504 202 Q 530 170 578 188 Q 618 192 618 232 Q 618 258 576 258 L 494 258 Z"
              fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="8 8"/>
        <circle cx="518" cy="142" r="28" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
        <circle cx="642" cy="144" r="38" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8"/>
        <circle cx="696" cy="212" r="20" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 6"/>
      </g>
    ''')


def _s104_03(pal: dict) -> str:
    """Talk less: quiet paused interviewer vs expansive luminous customer story waves."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: small calm paused interviewer -->
      <g transform="translate(154, 0)">
        <circle cx="0" cy="146" r="32" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Minimalist pause symbol -->
        <rect x="-10" y="134" width="7" height="24" rx="3" fill="{pal["cream"]}"/>
        <rect x="3" y="134" width="7" height="24" rx="3" fill="{pal["cream"]}"/>
        {figure(0, 224, pal["soft"], 0.72)}
      </g>
      <!-- Center-right vast glowing sound wave amphitheater from customer -->
      {halo(560, 224, 152, pal["accent"], 0.4, 0.14)}
      <path d="M 488 164 A 86 86 0 0 0 488 284" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <path d="M 450 132 A 132 132 0 0 0 450 316" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.82"/>
      <path d="M 408 100 A 180 180 0 0 0 408 348" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.58"/>
      <path d="M 364 76 A 228 228 0 0 0 364 372" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="7 10" opacity="0.34"/>
      <!-- Right: energized speaking customer silhouette -->
      {figure(622, 178, pal["cream"], 0.96)}
      <!-- Floating glowing story card beside customer -->
      <g transform="translate(508, 94)">
        <rect x="0" y="0" width="96" height="58" rx="14" fill="{pal["accent"]}"/>
        <line x1="20" y1="22" x2="76" y2="22" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="20" y1="36" x2="60" y2="36" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>
      </g>
    ''')


def _s104_04(pal: dict) -> str:
    """Compliments are fool's gold: hollow glittering shards above vs solid gem sifted beneath."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Top-left: glittering hollow fool's gold faceted shards -->
      <g transform="translate(226, 134)" opacity="0.58">
        <polygon points="-58,-18 -24,-54 14,-28 -8,14" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <polygon points="32,-44 74,-22 64,22 20,8" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <polygon points="-16,28 26,38 4,76 -30,58" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Hollow sparkle crosses -->
        {star4(-82, -46, 10, pal["cream"])}
        {star4(92, -42, 8, pal["accent"])}
      </g>
      <!-- Center downward sifting screen / prospector pan -->
      <g transform="translate(400, 224)">
        <path d="M -134 -18 L 134 -18 L 106 34 L -106 34 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Mesh slots -->
        <line x1="-68" y1="-18" x2="-52" y2="34" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
        <line x1="-22" y1="-18" x2="-18" y2="34" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
        <line x1="22" y1="-18" x2="18" y2="34" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
        <line x1="68" y1="-18" x2="52" y2="34" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
        <!-- Pan handle -->
        <rect x="122" y="-12" width="112" height="18" rx="9" fill="{pal["cream"]}"/>
      </g>
      <!-- Solid radiant nugget dropping cleanly through to rest grounded below -->
      <path d="M 400 258 L 400 302" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 6"/>
      {halo(400, 332, 68, pal["accent"], 0.52, 0.2)}
      <polygon points="400,292 442,324 426,368 374,368 358,324" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="400,292 418,328 400,368 382,328" fill="{pal["cream"]}" opacity="0.32"/>
      <!-- Magnifying arc inspecting the true problem nugget -->
      <circle cx="542" cy="316" r="32" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.8"/>
      <line x1="566" y1="340" x2="606" y2="374" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round" opacity="0.8"/>
      {star4(324, 308, 12, pal["cream"])}
    ''')


def _s104_05(pal: dict) -> str:
    """Real commitment: calendar slot, warm intro link, and deposit coin stack vs drifting paper plane."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 316, True)}
      <!-- LEFT: Vague drifting 'let me know' paper plane fading away -->
      <g transform="translate(158, 206)" opacity="0.48">
        <path d="M -84 22 Q -22 8 36 -26" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 8"/>
        <polygon points="74,-52 -16,-14 14,4 24,36 42,6 68,18" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Three solid concrete commitment tokens stacked around glowing core -->
      {halo(558, 214, 152, pal["accent"], 0.44, 0.14)}
      <!-- Token 1 (top-center): calendar slot card -->
      <g transform="translate(494, 82)">
        <rect x="0" y="0" width="128" height="96" rx="12" fill="{pal["cream"]}"/>
        <rect x="0" y="0" width="128" height="28" rx="12" fill="{pal["accent"]}"/>
        <rect x="0" y="16" width="128" height="12" fill="{pal["accent"]}"/>
        <circle cx="32" cy="54" r="7" fill="{pal["shadow"]}" opacity="0.35"/>
        <circle cx="64" cy="54" r="7" fill="{pal["accent"]}"/>
        <circle cx="96" cy="54" r="7" fill="{pal["shadow"]}" opacity="0.35"/>
        <circle cx="32" cy="76" r="7" fill="{pal["shadow"]}" opacity="0.35"/>
        <circle cx="64" cy="76" r="7" fill="{pal["shadow"]}" opacity="0.35"/>
      </g>
      <!-- Token 2 (bottom-left): warm intro linked circles -->
      <g transform="translate(448, 266)">
        <circle cx="-18" cy="0" r="32" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="18" cy="0" r="32" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="-18" cy="-4" r="10" fill="{pal["cream"]}"/>
        <circle cx="18" cy="-4" r="10" fill="{pal["accent"]}"/>
      </g>
      <!-- Token 3 (bottom-right): solid deposit coins -->
      <g transform="translate(658, 294)">
        <ellipse cx="0" cy="18" rx="42" ry="13" fill="{pal["accent"]}"/>
        <rect x="-42" y="-12" width="84" height="30" fill="{pal["accent_soft"]}"/>
        <ellipse cx="0" cy="-12" rx="42" ry="13" fill="{pal["accent"]}"/>
        <rect x="-42" y="-42" width="84" height="30" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="-42" rx="42" ry="13" fill="{pal["cream"]}"/>
      </g>
      <!-- Connecting triangle lines + glowing center checkmark seal -->
      <polygon points="558,186 462,256 648,256" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.65"/>
      {checkmark(558, 232, 26, pal["accent"], pal["cream"])}
    ''')


def _s104_06(pal: dict) -> str:
    """Choose a narrow customer segment: chaotic mismatched crowd focused through lens into aligned clarity."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Left: chaotic contradictory shapes drifting in different directions -->
      <g opacity="0.65">
        <polygon points="108,118 136,162 80,162" fill="{pal["muted"]}"/>
        <rect x="172" y="96" width="42" height="42" rx="4" fill="{pal["soft"]}" transform="rotate(24 193 117)"/>
        <circle cx="118" cy="236" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <polygon points="212,202 246,226 212,254 178,226" fill="{pal["muted"]}"/>
        <rect x="128" y="294" width="44" height="24" rx="6" fill="{pal["soft"]}" transform="rotate(-18 150 306)"/>
        <polygon points="222,282 252,324 192,324" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <!-- Contradictory tiny arrows -->
        <line x1="146" y1="146" x2="176" y2="122" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
        <line x1="158" y1="242" x2="188" y2="278" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      </g>
      <!-- Center optical funnel/lens narrowing the focus -->
      <polygon points="268,94 416,184 416,264 268,354" fill="{pal["soft"]}" opacity="0.14"/>
      {halo(422, 224, 92, pal["accent"], 0.5, 0.16)}
      <ellipse cx="422" cy="224" rx="28" ry="86" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <ellipse cx="422" cy="224" rx="14" ry="52" fill="{pal["accent"]}" opacity="0.82"/>
      <!-- Right: focused aligned beam + harmonious identical customer silhouettes -->
      <polygon points="434,184 748,144 748,304 434,264" fill="{pal["accent"]}" opacity="0.14"/>
      <line x1="450" y1="224" x2="736" y2="224" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.4"/>
      <!-- Three matching coherent nodes aligned neatly -->
      <g transform="translate(524, 224)">
        <circle cx="0" cy="-16" r="18" fill="{pal["cream"]}"/>
        <path d="M -24 38 L -24 18 A 24 24 0 0 1 24 18 L 24 38 Z" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(612, 224)">
        <circle cx="0" cy="-16" r="18" fill="{pal["accent"]}"/>
        <path d="M -24 38 L -24 18 A 24 24 0 0 1 24 18 L 24 38 Z" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(700, 224)">
        <circle cx="0" cy="-16" r="18" fill="{pal["cream"]}"/>
        <path d="M -24 38 L -24 18 A 24 24 0 0 1 24 18 L 24 38 Z" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s104_07(pal: dict) -> str:
    """Casual cafe conversations over coffee uncover real needs better than formal clipboards."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Far background left: crossed-out rigid formal clipboard -->
      <g transform="translate(114, 108) rotate(-8)" opacity="0.38">
        <rect x="0" y="10" width="96" height="128" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="28" y="0" width="40" height="18" rx="4" fill="{pal["muted"]}"/>
        <line x1="20" y1="48" x2="76" y2="48" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="20" y1="74" x2="76" y2="74" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="20" y1="100" x2="76" y2="100" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="-12" y1="-6" x2="108" y2="144" stroke="{pal["accent"]}" stroke-width="4"/>
      </g>
      <!-- Overhead pendant lamp casting warm inviting cone -->
      <line x1="468" y1="0" x2="468" y2="72" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="468,68 232,366 704,366" fill="{pal["accent"]}" opacity="0.1"/>
      <path d="M 416 98 A 52 52 0 0 1 520 98 Z" fill="{pal["accent"]}"/>
      <circle cx="468" cy="98" r="10" fill="{pal["cream"]}"/>
      <!-- Two relaxed cafe chairs flanking round bistro table -->
      <path d="M 272 256 L 272 366 M 272 308 L 328 308 L 328 366" fill="none" stroke="{pal["soft"]}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 664 256 L 664 366 M 664 308 L 608 308 L 608 366" fill="none" stroke="{pal["soft"]}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Bistro pedestal table -->
      <rect x="460" y="256" width="16" height="108" fill="{pal["shadow"]}"/>
      <ellipse cx="468" cy="364" rx="52" ry="8" fill="{pal["shadow"]}"/>
      <rect x="358" y="242" width="220" height="16" rx="8" fill="{pal["cream"]}"/>
      <!-- Two steaming coffee cups facing each other -->
      <path d="M 386 202 L 434 202 L 428 240 L 392 240 Z" fill="{pal["cream"]}"/>
      <path d="M 432 208 Q 448 208 448 220 Q 448 232 430 232" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 502 202 L 550 202 L 544 240 L 508 240 Z" fill="{pal["accent"]}"/>
      <path d="M 504 208 Q 488 208 488 220 Q 488 232 506 232" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Organic intertwining warm steam/conversation ribbons -->
      <path d="M 410 190 Q 436 146 468 158 Q 500 170 526 190" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 418 178 Q 468 112 518 178" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.82"/>
      {star4(468, 134, 12, pal["cream"])}
    ''')


# =============================================================================
# BOOK 168 — Make It Stick (Brown, Roediger, McDaniel) — 7 scenes
# =============================================================================

def _s168_01(pal: dict) -> str:
    """Rereading tricks the mind: brightly highlighted familiar page vs blank sheet on exam day."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Heavily highlighted textbook radiating deceptive shimmer -->
      <g transform="translate(200, 214)">
        {halo(0, -18, 108, pal["accent"], 0.3, 0.14)}
        <rect x="-92" y="-114" width="184" height="228" rx="10" fill="{pal["cream"]}" opacity="0.9"/>
        <!-- Bright highlighter stripes over lines -->
        <rect x="-68" y="-82" width="136" height="18" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <rect x="-68" y="-44" width="122" height="18" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <rect x="-68" y="-6" width="132" height="18" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <rect x="-68" y="32" width="108" height="18" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <rect x="-68" y="70" width="128" height="18" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <!-- Angled highlighter marker -->
        <g transform="translate(72, -16) rotate(36)">
          <polygon points="-14,0 0,-18 14,0" fill="{pal["accent"]}"/>
          <rect x="-14" y="0" width="28" height="82" rx="4" fill="{pal["shadow"]}"/>
        </g>
      </g>
      <!-- RIGHT: Stark blank exam paper under overhead shadow lamp -->
      <g transform="translate(600, 214)">
        <!-- Overhead spotlight cone -->
        <polygon points="0,-168 -136,158 136,158" fill="{pal["cream"]}" opacity="0.06"/>
        <rect x="-92" y="-114" width="184" height="228" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Empty faint lines -->
        <line x1="-64" y1="-58" x2="64" y2="-58" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
        <line x1="-64" y1="-16" x2="64" y2="-16" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
        <line x1="-64" y1="26" x2="64" y2="26" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.45"/>
        <!-- Hollow floating question mark shape inside empty page -->
        <path d="M -24 -28 A 24 24 0 1 1 16 -8 C 4 0 0 8 0 22" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <circle cx="0" cy="46" r="7" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s168_02(pal: dict) -> str:
    """Self-testing: active retrieval pulse strengthens the bridge between mind and flashcards."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: mind node with strengthening concentric ripple rings -->
      <g transform="translate(212, 218)">
        <circle cx="0" cy="0" r="118" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 9" opacity="0.22"/>
        {halo(0, 0, 88, pal["accent"], 0.48, 0.16)}
        <circle cx="0" cy="0" r="58" fill="{pal["cream"]}"/>
        <!-- Minimal geometric gear/thought nodes inside mind -->
        {gear(-14, -8, 22, 15, 7, pal["accent"], pal["cream"])}
        {gear(20, 18, 15, 10, 6, pal["shadow"], pal["cream"])}
      </g>
      <!-- Strong pulsing retrieval arrows between mind and flashcard deck -->
      <path d="M 304 196 Q 400 132 492 188" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="502,194 480,196 490,174" fill="{pal["accent"]}"/>
      <path d="M 498 246 Q 400 306 312 248" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="8 8" stroke-linecap="round"/>
      <polygon points="302,242 324,242 314,262" fill="{pal["cream"]}"/>
      <!-- Right: stacked flashcards with top card flipped revealing checkmark star -->
      <g transform="translate(514, 128)">
        <rect x="26" y="22" width="152" height="196" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="13" y="11" width="152" height="196" rx="12" fill="{pal["soft"]}" opacity="0.65" stroke="{pal["cream"]}" stroke-width="2"/>
        <rect x="0" y="0" width="152" height="196" rx="12" fill="{pal["cream"]}"/>
        <!-- Top card front: crisp active check halo -->
        {checkmark(76, 84, 34, pal["accent"], pal["cream"])}
        <line x1="36" y1="146" x2="116" y2="146" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round" opacity="0.45"/>
        <line x1="48" y1="168" x2="104" y2="168" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      {star4(400, 122, 13, pal["cream"])}
    ''')


def _s168_03(pal: dict) -> str:
    """Spaced repetition: cramming drops sharply while spaced reviews lift memory higher each time."""
    return wrap_svg(f'''
      <!-- Architectural chart card backdrop -->
      <rect x="74" y="64" width="652" height="322" rx="16" fill="{pal["shadow"]}" opacity="0.58" stroke="{pal["cream"]}" stroke-width="2" stroke-opacity="0.28"/>
      <!-- Subtle chart grid -->
      <line x1="126" y1="128" x2="674" y2="128" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 8" opacity="0.28"/>
      <line x1="126" y1="204" x2="674" y2="204" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 8" opacity="0.28"/>
      <line x1="126" y1="280" x2="674" y2="280" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 8" opacity="0.28"/>
      <!-- Axes -->
      <line x1="126" y1="100" x2="126" y2="344" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <line x1="126" y1="344" x2="684" y2="344" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <!-- Dim cramming forgetting curve plunging steeply -->
      <path d="M 126 138 Q 168 312 318 338" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="8 8" opacity="0.65"/>
      <!-- Luminous spaced-repetition curve bouncing higher & flatter across 4 review nodes -->
      <path d="M 126 138 Q 168 236 226 248 L 226 124 Q 302 192 384 202 L 384 114 Q 474 154 552 162 L 552 106 Q 618 118 672 126"
            fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Spaced review anchor pins along the axis -->
      <circle cx="226" cy="124" r="10" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="384" cy="114" r="10" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="552" cy="106" r="11" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(672, 126, 42, pal["accent"], 0.55, 0.22)}
      <circle cx="672" cy="126" r="14" fill="{pal["accent"]}"/>
      <!-- Vertical rhythm markers -->
      <line x1="226" y1="252" x2="226" y2="344" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.4"/>
      <line x1="384" y1="208" x2="384" y2="344" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.4"/>
      <line x1="552" y1="168" x2="552" y2="344" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.4"/>
      <!-- Tick dots on timeline -->
      <circle cx="226" cy="344" r="6" fill="{pal["cream"]}"/>
      <circle cx="384" cy="344" r="6" fill="{pal["cream"]}"/>
      <circle cx="552" cy="344" r="6" fill="{pal["cream"]}"/>
      <circle cx="672" cy="344" r="6" fill="{pal["accent"]}"/>
    ''')


def _s168_04(pal: dict) -> str:
    """Beanbag experiment: practicing from mixed distances outperforms practicing only at one fixed spot."""
    return wrap_svg(f'''
      {floor_band(pal, 358)}
      <!-- Target floor marker line -->
      <line x1="92" y1="382" x2="668" y2="382" stroke="{pal["cream"]}" stroke-width="2" opacity="0.3"/>
      <!-- Right: prominent woven target basket inside halo -->
      {halo(632, 304, 92, pal["accent"], 0.45, 0.14)}
      <g transform="translate(566, 266)">
        <polygon points="0,0 132,0 112,92 20,92" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <ellipse cx="66" cy="0" rx="66" ry="13" fill="{pal["accent"]}"/>
        <!-- Woven cross ribs -->
        <line x1="28" y1="18" x2="104" y2="18" stroke="{pal["cream"]}" stroke-width="2" opacity="0.3"/>
        <line x1="34" y1="44" x2="98" y2="44" stroke="{pal["cream"]}" stroke-width="2" opacity="0.3"/>
        <line x1="40" y1="70" x2="92" y2="70" stroke="{pal["cream"]}" stroke-width="2" opacity="0.3"/>
      </g>
      <!-- Three varied mixed-distance launch arcs soaring into the basket -->
      <!-- Close high arc -->
      <path d="M 412 346 Q 516 116 618 258" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="7 7" opacity="0.88"/>
      <!-- Medium optimal arc -->
      <path d="M 274 346 Q 456 82 634 256" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      <!-- Far wide arc -->
      <path d="M 118 346 Q 384 26 650 258" fill="none" stroke="{pal["soft"]}" stroke-width="4" stroke-dasharray="7 7" opacity="0.88"/>
      <!-- Beanbag stacks at three mixed launch distances -->
      <rect x="96" y="340" width="44" height="22" rx="8" fill="{pal["soft"]}"/>
      <rect x="252" y="340" width="44" height="22" rx="8" fill="{pal["accent"]}"/>
      <rect x="390" y="340" width="44" height="22" rx="8" fill="{pal["cream"]}"/>
      <!-- Landing beanbags glowing cleanly over target rim -->
      <rect x="598" y="238" width="28" height="16" rx="6" fill="{pal["cream"]}" transform="rotate(-14 612 246)"/>
      <rect x="622" y="228" width="30" height="16" rx="6" fill="{pal["accent"]}" transform="rotate(10 637 236)"/>
      <rect x="646" y="242" width="26" height="15" rx="6" fill="{pal["soft"]}" transform="rotate(24 659 250)"/>
      <!-- Floor distance tick dots -->
      <circle cx="118" cy="382" r="5" fill="{pal["soft"]}"/>
      <circle cx="274" cy="382" r="6" fill="{pal["accent"]}"/>
      <circle cx="412" cy="382" r="5" fill="{pal["cream"]}"/>
      <circle cx="632" cy="382" r="7" fill="{pal["accent"]}"/>
    ''')


def _s168_05(pal: dict) -> str:
    """Desirable difficulties: climbing stepped obstacles builds deeper lasting strength."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Smooth flat easy path fading into fragile dim ground -->
      <path d="M 52 356 L 340 356" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="6 8" opacity="0.38"/>
      <rect x="352" y="330" width="44" height="46" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.36"/>
      <!-- Hero stepped stone incline rising boldly across the canvas -->
      <polygon points="104,376 238,376 238,314 366,314 366,252 496,252 496,188 646,188 646,376"
               fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Accent glow crests along each desirable step -->
      <line x1="238" y1="314" x2="366" y2="314" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="366" y1="252" x2="496" y2="252" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="496" y1="188" x2="646" y2="188" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Subtle milestone symbols etched onto the 3 steps (test / space / mix) -->
      <circle cx="302" cy="346" r="10" fill="{pal["accent"]}" opacity="0.72"/>
      <rect x="421" y="274" width="20" height="20" rx="4" fill="{pal["cream"]}" opacity="0.75"/>
      <polygon points="571,208 585,232 557,232" fill="{pal["accent"]}"/>
      <!-- Agile climbing silhouette reaching up onto upper tier -->
      <g transform="translate(454, 152) rotate(-14)">
        <circle cx="10" cy="0" r="15" fill="{pal["cream"]}"/>
        <path d="M -8 22 L 16 18 L 8 62 L -14 60 Z" fill="{pal["cream"]}"/>
        <path d="M 14 26 L 38 42 L 50 28" fill="none" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M -8 58 L -28 88" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <path d="M 6 58 L 28 72 L 22 96" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Radiant summit beacon diamond -->
      {halo(646, 118, 76, pal["accent"], 0.5, 0.18)}
      <line x1="646" y1="138" x2="646" y2="188" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="646,78 676,118 646,154 616,118" fill="{pal["accent"]}"/>
      {star4(646, 116, 18, pal["cream"])}
    ''')


def _s168_06(pal: dict) -> str:
    """Try before seeing the answer: early attempt primes the lock so the final piece clicks cleanly."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: early rough trial piece sparking as it probes the problem -->
      <g transform="translate(198, 224)">
        <circle cx="0" cy="0" r="68" fill="{pal["shadow"]}" opacity="0.55" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
        <rect x="-42" y="-34" width="68" height="68" rx="10" fill="{pal["soft"]}" transform="rotate(-14 -8 0)"/>
        <circle cx="28" cy="-8" r="14" fill="{pal["soft"]}" transform="rotate(-14 28 -8)"/>
        <!-- Small learning sparks -->
        <line x1="56" y1="-44" x2="74" y2="-58" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="64" y1="-12" x2="86" y2="-16" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Guided arcing trajectory from attempt to primed lock -->
      <path d="M 278 192 Q 372 112 464 176" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 7"/>
      <polygon points="472,182 452,182 462,162" fill="{pal["accent"]}"/>
      <!-- Right: glowing target puzzle slot receiving exact final fitting key -->
      {halo(562, 228, 128, pal["accent"], 0.45, 0.16)}
      <g transform="translate(466, 134)">
        <!-- Outer frame socket -->
        <rect x="0" y="0" width="192" height="188" rx="18" fill="{pal["cream"]}"/>
        <!-- Recessed cutout cavity receiving glowing accent core -->
        <path d="M 48 48 L 144 48 L 144 140 L 48 140 Z" fill="{pal["bg_mid"]}"/>
        <!-- Snapped-in exact puzzle piece -->
        <rect x="56" y="56" width="80" height="76" rx="10" fill="{pal["accent"]}"/>
        <circle cx="96" cy="56" r="16" fill="{pal["accent"]}"/>
        {checkmark(96, 94, 24, pal["accent"], pal["cream"])}
      </g>
      {star4(662, 118, 14, pal["cream"])}
      {star4(456, 128, 10, pal["accent"])}
    ''')


def _s168_07(pal: dict) -> str:
    """Elaboration: connect abstract heat physics directly to a familiar steaming pot on the stove."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Atmospheric spanning ring uniting both worlds -->
      <circle cx="400" cy="212" r="248" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="6 10" opacity="0.16"/>
      <!-- LEFT ORB: Abstract thermal / physics wave lattice -->
      <g transform="translate(206, 212)">
        {halo(0, 0, 118, pal["soft"], 0.36, 0.12)}
        <circle cx="0" cy="0" r="96" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Abstract atomic / thermal wave rings -->
        <ellipse cx="0" cy="0" rx="64" ry="24" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.72"/>
        <ellipse cx="0" cy="0" rx="64" ry="24" transform="rotate(60)" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.82"/>
        <ellipse cx="0" cy="0" rx="64" ry="24" transform="rotate(-60)" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.72"/>
        <circle cx="0" cy="0" r="14" fill="{pal["accent"]}"/>
        <circle cx="52" cy="14" r="7" fill="{pal["cream"]}"/>
        <circle cx="-46" cy="-24" r="6" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT ORB: Familiar kitchen pot heating on stove -->
      <g transform="translate(594, 212)">
        {halo(0, 0, 118, pal["accent"], 0.45, 0.15)}
        <circle cx="0" cy="0" r="96" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <!-- Stove ring & flame -->
        <line x1="-54" y1="54" x2="54" y2="54" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M -32 54 Q -22 30 -10 50 Q 0 24 12 50 Q 24 32 32 54 Z" fill="{pal["accent"]}"/>
        <!-- Pot body -->
        <rect x="-46" y="-8" width="92" height="50" rx="10" fill="{pal["cream"]}"/>
        <rect x="46" y="2" width="26" height="10" rx="5" fill="{pal["cream"]}"/>
        <!-- Steam waves rising smoothly -->
        <path d="M -22 -18 Q -32 -36 -18 -54" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 2 -20 Q 14 -38 0 -58" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 26 -18 Q 16 -36 30 -52" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Glowing neural bridge linking physics molecules to familiar kitchen heat -->
      <path d="M 304 188 Q 400 132 496 188" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 304 236 Q 400 292 496 236" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 6" stroke-linecap="round"/>
      <!-- Shared neural anchor dots -->
      <circle cx="400" cy="160" r="10" fill="{pal["accent"]}"/>
      <circle cx="400" cy="264" r="8" fill="{pal["cream"]}"/>
      <circle cx="348" cy="168" r="5" fill="{pal["cream"]}"/>
      <circle cx="452" cy="168" r="5" fill="{pal["cream"]}"/>
      {star4(400, 212, 16, pal["cream"])}
    ''')


SCENES_BY_BOOK = {
    171: [_s171_01, _s171_02, _s171_03, _s171_04, _s171_05, _s171_06, _s171_07],
    1: [_s001_01, _s001_02, _s001_03, _s001_04, _s001_05, _s001_06, _s001_07, _s001_08, _s001_09],
    79: [_s079_01, _s079_02, _s079_03, _s079_04, _s079_05, _s079_06, _s079_07, _s079_08],
    104: [_s104_01, _s104_02, _s104_03, _s104_04, _s104_05, _s104_06, _s104_07],
    168: [_s168_01, _s168_02, _s168_03, _s168_04, _s168_05, _s168_06, _s168_07],
}
