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
)


# ---------------------------------------------------------------------------
# Book 66: La sottile arte di fare quello che c***o ti pare (Mark Manson) — 8
# ---------------------------------------------------------------------------

def _s066_01(pal: dict) -> str:
    """Finite attention: petty distractions drain energy; protect one calm focal glow."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Left: scattered petty irritation tokens draining away -->
      <g opacity="0.72">
        <rect x="82" y="102" width="112" height="62" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="104" y1="126" x2="170" y2="126" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="104" y1="144" x2="152" y2="144" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="108,164 128,164 102,188" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>

        <circle cx="242" cy="148" r="34" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="242" y1="148" x2="242" y2="128" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="242" y1="148" x2="258" y2="156" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>

        <rect x="136" y="218" width="96" height="58" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polygon points="164,240 184,232 178,248 202,240 176,262 182,248" fill="{pal["muted"]}"/>

        <circle cx="104" cy="294" r="18" fill="{pal["muted"]}" opacity="0.45"/>
        <circle cx="272" cy="264" r="14" fill="{pal["muted"]}" opacity="0.45"/>
        <circle cx="226" cy="316" r="12" fill="{pal["muted"]}" opacity="0.38"/>
      </g>
      <!-- Faint drain dashed lines toward center barrier -->
      <line x1="286" y1="158" x2="354" y2="206" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>
      <line x1="252" y1="246" x2="354" y2="232" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>
      <!-- Vertical shield divider -->
      <line x1="364" y1="74" x2="364" y2="356" stroke="{pal["cream"]}" stroke-width="3" opacity="0.28"/>
      <path d="M 364 188 L 382 214 L 364 240 Z" fill="{pal["accent"]}" opacity="0.8"/>
      <!-- Right: jar holding limited glowing golden attention -->
      {halo(562, 224, 134, pal["accent"], 0.38, 0.14)}
      {jar(492, 134, 140, 214, pal["cream"], pal["shadow"], glow=True)}
      <circle cx="562" cy="252" r="36" fill="{pal["accent"]}"/>
      <path d="M 562 272 C 538 256 534 234 550 230 C 556 228 560 234 562 239 C 564 234 568 228 574 230 C 590 234 586 256 562 272 Z" fill="{pal["cream"]}"/>
      {star4(562, 182, 16, pal["accent"])}
      {star4(666, 136, 12, pal["cream"])}
      {star4(456, 152, 10, pal["accent_soft"])}
    ''')


def _s066_02(pal: dict) -> str:
    """Happiness is solving problems: desk lamp, stacked drafts & climbing effort over distant trophy."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Distant faint floating trophy cloud -->
      <g transform="translate(152, 108)" opacity="0.34">
        <circle cx="0" cy="0" r="56" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7"/>
        <path d="M -26 -24 L 26 -24 L 18 14 L -18 14 Z" fill="{pal["muted"]}"/>
        <rect x="-8" y="14" width="16" height="16" fill="{pal["muted"]}"/>
        <rect x="-22" y="30" width="44" height="10" rx="3" fill="{pal["muted"]}"/>
      </g>
      <!-- Desk surface -->
      <rect x="86" y="308" width="628" height="16" rx="5" fill="{pal["cream"]}" opacity="0.9"/>
      <rect x="132" y="324" width="18" height="44" fill="{pal["shadow"]}"/>
      <rect x="650" y="324" width="18" height="44" fill="{pal["shadow"]}"/>
      <!-- Desk lamp casting warm light cone -->
      <polygon points="562,118 408,308 666,308" fill="{pal["accent"]}" opacity="0.14"/>
      <path d="M 628 308 L 628 196 L 566 118" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      <rect x="596" y="294" width="64" height="14" rx="5" fill="{pal["cream"]}"/>
      <path d="M 526 122 L 598 92 L 596 138 Z" fill="{pal["accent"]}"/>
      <!-- Stepping stacks of draft manuscripts climbing upward -->
      <rect x="194" y="276" width="84" height="32" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="292" y="248" width="84" height="60" rx="4" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <rect x="390" y="216" width="84" height="92" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Glowing finished page on top under lamp -->
      {halo(526, 250, 56, pal["accent"], 0.44, 0.16)}
      <rect x="488" y="196" width="76" height="112" rx="6" fill="{pal["cream"]}"/>
      <line x1="504" y1="222" x2="548" y2="222" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="504" y1="242" x2="544" y2="242" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.55"/>
      <line x1="504" y1="262" x2="548" y2="262" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.55"/>
      <line x1="504" y1="282" x2="534" y2="282" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round" opacity="0.55"/>
      <!-- Upward effort arc -->
      <path d="M 228 262 Q 354 148 482 178" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7" stroke-linecap="round"/>
      <polygon points="494,182 474,166 472,190" fill="{pal["accent"]}"/>
    ''')


def _s066_03(pal: dict) -> str:
    """Feedback loop from hell: spiraling rings tightening vs calm open release wave."""
    return wrap_svg(f'''
      {split_divider(pal, 412, True, 44, 406)}
      <!-- LEFT: tightening concentric feedback spiral -->
      <g transform="translate(216, 224)">
        <circle cx="0" cy="0" r="134" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="62 18" opacity="0.52"/>
        <circle cx="0" cy="0" r="98" fill="none" stroke="{pal["soft"]}" stroke-width="7" stroke-dasharray="48 16" opacity="0.72"/>
        <circle cx="0" cy="0" r="64" fill="none" stroke="{pal["accent_soft"]}" stroke-width="8" stroke-dasharray="36 14"/>
        <!-- Arrow tips driving loop -->
        <polygon points="134,-4 122,-22 146,-20" fill="{pal["muted"]}"/>
        <polygon points="-98,4 -110,22 -86,20" fill="{pal["soft"]}"/>
        <polygon points="64,-2 52,-18 76,-16" fill="{pal["accent_soft"]}"/>
        <!-- Knotted central core -->
        <circle cx="0" cy="0" r="30" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -14 -8 L 14 8 M 14 -8 L -14 8" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: calm open release wave -->
      <g transform="translate(454, 224)">
        {halo(152, 0, 118, pal["accent"], 0.36, 0.14)}
        <path d="M 0 0 C 48 -78 106 78 158 0 C 206 -72 252 -42 292 -42" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.88"/>
        <path d="M 0 34 C 58 -24 114 96 172 34 C 218 -14 258 4 292 4" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 8" stroke-linecap="round" opacity="0.72"/>
        <circle cx="152" cy="0" r="24" fill="{pal["accent"]}"/>
        <circle cx="152" cy="0" r="9" fill="{pal["cream"]}"/>
        {star4(278, -68, 15, pal["accent"])}
        {star4(92, -88, 11, pal["cream"])}
      </g>
    ''')


def _s066_04(pal: dict) -> str:
    """Responsibility vs fault: open sunlit doorway, bundle on threshold, fading footsteps behind."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Fading footsteps in shadow left (someone else's fault) -->
      <g opacity="0.34">
        <ellipse cx="92" cy="390" rx="14" ry="7" fill="{pal["muted"]}"/>
        <ellipse cx="144" cy="398" rx="14" ry="7" fill="{pal["muted"]}"/>
        <ellipse cx="198" cy="388" rx="14" ry="7" fill="{pal["muted"]}"/>
        <ellipse cx="252" cy="398" rx="14" ry="7" fill="{pal["muted"]}"/>
      </g>
      <!-- Door frame & warm open doorway -->
      <rect x="278" y="68" width="244" height="300" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="300,90 500,90 500,368 300,368" fill="{pal["accent"]}" opacity="0.16"/>
      <polygon points="300,90 388,128 388,368 300,368" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="370" cy="236" r="7" fill="{pal["accent"]}"/>
      <!-- Threshold light pool -->
      <polygon points="388,368 500,368 634,424 274,424" fill="{pal["accent"]}" opacity="0.18"/>
      <!-- Basket / wrapped bundle on threshold -->
      {halo(448, 326, 62, pal["accent"], 0.48, 0.18)}
      <path d="M 404 330 L 492 330 L 480 368 L 416 368 Z" fill="{pal["accent"]}"/>
      <rect x="418" y="302" width="60" height="32" rx="14" fill="{pal["cream"]}"/>
      <circle cx="448" cy="312" r="14" fill="{pal["cream"]}" stroke="{pal["accent_soft"]}" stroke-width="3"/>
      <!-- Calm figure stepping forward from right to take responsibility -->
      {figure(596, 152, pal["cream"], 0.96)}
      <!-- Subtle connecting arc from figure to bundle -->
      <path d="M 556 264 Q 508 268 476 300" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6" stroke-linecap="round"/>
      {star4(448, 250, 14, pal["accent"])}
    ''')


def _s066_05(pal: dict) -> str:
    """Good vs bad values: gleaming vinyl record shadowed by rival's towering distant trophy."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Looming giant rival shadow silhouette on left -->
      <g opacity="0.38">
        <path d="M 102 82 L 296 82 L 266 238 L 132 238 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="176" y="238" width="46" height="62" fill="{pal["shadow"]}"/>
        <rect x="128" y="300" width="142" height="28" rx="4" fill="{pal["shadow"]}"/>
        <!-- Long shadow cone cast over the musician's disc -->
        <polygon points="296,82 652,372 270,372" fill="{pal["shadow"]}" opacity="0.52"/>
      </g>
      <!-- Foreground: Huge accomplished golden vinyl record (still overshadowed by bad yardstick) -->
      <g transform="translate(514, 224)">
        {halo(0, 0, 134, pal["accent"], 0.35, 0.14)}
        <circle cx="0" cy="0" r="108" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="88" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.48"/>
        <circle cx="0" cy="0" r="70" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.48"/>
        <circle cx="0" cy="0" r="54" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.48"/>
        <circle cx="0" cy="0" r="38" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="11" fill="{pal["bg_dark"]}"/>
      </g>
      <!-- Small external crooked measuring line comparing trophy to record -->
      <line x1="296" y1="82" x2="514" y2="116" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.68"/>
      <circle cx="514" cy="116" r="6" fill="{pal["accent"]}"/>
      <circle cx="296" cy="82" r="6" fill="{pal["muted"]}"/>
    ''')


def _s066_06(pal: dict) -> str:
    """Be less certain: rigid shield/trophy blocking truth vs open lens uncovering missing gear."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: figure clutching rigid spiked shield -->
      {figure(188, 152, pal["muted"], 0.88, 0.82)}
      <path d="M 264 156 L 332 178 L 320 278 L 264 306 L 208 278 L 196 178 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4" stroke-linejoin="round"/>
      <line x1="264" y1="186" x2="264" y2="274" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="230" y1="226" x2="298" y2="226" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Bouncing arrows off shield -->
      <path d="M 358 202 L 336 218 L 358 234" fill="none" stroke="{pal["soft"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity="0.6"/>
      <!-- RIGHT: calm figure with glowing magnifying lens inspecting hidden flaw -->
      {figure(622, 152, pal["cream"], 0.88)}
      {halo(506, 206, 86, pal["accent"], 0.45, 0.16)}
      <line x1="554" y1="254" x2="606" y2="306" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
      <circle cx="506" cy="206" r="64" fill="{pal["shadow"]}" fill-opacity="0.72" stroke="{pal["accent"]}" stroke-width="7"/>
      <!-- Revealed interlocking gears inside lens -->
      {gear(488, 206, 24, 17, 7, pal["cream"], pal["shadow"], pal["accent"])}
      {gear(528, 218, 17, 12, 6, pal["accent"], pal["shadow"])}
      {star4(474, 124, 13, pal["accent"])}
    ''')


def _s066_07(pal: dict) -> str:
    """Act before feeling ready: rough crumpled drafts evolving step by step into luminous spark."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Step 1: dim crumpled draft sheet -->
      <polygon points="94,296 148,284 164,344 108,358" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="112" y1="312" x2="146" y2="304" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Step 2: slightly straighter sheet -->
      <rect x="208" y="246" width="84" height="114" rx="6" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="3" transform="rotate(-6 250 303)"/>
      <line x1="224" y1="278" x2="274" y2="272" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="226" y1="302" x2="268" y2="296" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Step 3: crisp aligned sheet -->
      <rect x="348" y="190" width="96" height="132" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="368" y1="222" x2="424" y2="222" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="368" y1="248" x2="416" y2="248" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
      <line x1="368" y1="272" x2="422" y2="272" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
      <!-- Step 4: radiant finished page + soaring spark -->
      {halo(574, 186, 118, pal["accent"], 0.44, 0.16)}
      <rect x="514" y="106" width="120" height="162" rx="10" fill="{pal["cream"]}"/>
      <rect x="536" y="132" width="76" height="12" rx="4" fill="{pal["accent"]}"/>
      <line x1="536" y1="168" x2="610" y2="168" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.6"/>
      <line x1="536" y1="194" x2="598" y2="194" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.6"/>
      <line x1="536" y1="220" x2="612" y2="220" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.6"/>
      {star4(666, 98, 22, pal["accent"])}
      {star4(692, 146, 12, pal["cream"])}
      <!-- Momentum ascending curve -->
      <path d="M 122 268 Q 332 104 510 100" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7" stroke-linecap="round"/>
      <polygon points="522,100 500,88 502,112" fill="{pal["accent"]}"/>
    ''')


def _s066_08(pal: dict) -> str:
    """Freedom comes from saying no: cramped calendar vs spacious open schedule with barrier arm."""
    left_blocks = "".join(
        f'<rect x="{96 + (i % 4) * 58}" y="{134 + (i // 4) * 54}" width="48" height="44" rx="5" fill="{pal["muted"]}" opacity="{0.42 + (i % 3) * 0.14}"/>'
        for i in range(16)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: crammed suffocating schedule grid -->
      <rect x="78" y="96" width="268" height="258" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="78" y="96" width="268" height="28" rx="8" fill="{pal["muted"]}" opacity="0.48"/>
      {left_blocks}
      <!-- RIGHT: open airy calendar with two glowing blocks + deflecting gate bar -->
      {halo(592, 224, 134, pal["accent"], 0.34, 0.12)}
      <rect x="458" y="96" width="268" height="258" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="458" y="96" width="268" height="28" rx="8" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Subtle empty grid slots -->
      {"".join(f'<line x1="478" y1="{y}" x2="706" y2="{y}" stroke="{pal["muted"]}" stroke-width="1.2" opacity="0.24"/>' for y in range(180, 340, 52))}
      <!-- Two intentional chosen focus blocks -->
      <rect x="484" y="144" width="102" height="58" rx="10" fill="{pal["accent"]}"/>
      {checkmark(562, 173, 14, pal["cream"], pal["accent"])}
      <rect x="598" y="256" width="102" height="58" rx="10" fill="{pal["cream"]}"/>
      {star4(649, 285, 16, pal["accent"])}
      <!-- Calm boundary barrier deflecting stray block -->
      <line x1="432" y1="186" x2="432" y2="288" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <rect x="380" y="218" width="38" height="32" rx="6" fill="{pal["muted"]}" opacity="0.52" transform="rotate(-14 399 234)"/>
    ''')


# ---------------------------------------------------------------------------
# Book 75: Il principio 80/20 (Richard Koch) — 9
# ---------------------------------------------------------------------------

def _s075_01(pal: dict) -> str:
    """Pareto's garden: a few glowing pea pods yield almost the entire harvest."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Arched garden vine stem -->
      <path d="M 86 356 C 148 168 352 72 694 128" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.72"/>
      <!-- Many small dim empty pods along left/far vine -->
      <g opacity="0.48">
        <ellipse cx="144" cy="286" rx="14" ry="42" transform="rotate(-16 144 286)" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <ellipse cx="204" cy="224" rx="13" ry="38" transform="rotate(-8 204 224)" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <ellipse cx="566" cy="158" rx="13" ry="36" transform="rotate(14 566 158)" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <ellipse cx="628" cy="176" rx="12" ry="34" transform="rotate(20 628 176)" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <ellipse cx="680" cy="196" rx="11" ry="30" transform="rotate(24 680 196)" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      </g>
      <!-- Two dominant glowing ripe pods bursting with golden peas -->
      {halo(376, 224, 134, pal["accent"], 0.4, 0.14)}
      <path d="M 318 118 C 282 198 292 288 332 342 C 370 290 382 200 344 118 Z" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4.5"/>
      <circle cx="332" cy="166" r="18" fill="{pal["accent"]}"/>
      <circle cx="332" cy="216" r="22" fill="{pal["accent"]}"/>
      <circle cx="332" cy="268" r="21" fill="{pal["cream"]}"/>
      <circle cx="332" cy="312" r="14" fill="{pal["accent"]}"/>

      <path d="M 432 108 C 402 186 410 266 446 314 C 482 266 492 186 458 108 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="445" cy="156" r="16" fill="{pal["cream"]}"/>
      <circle cx="445" cy="204" r="21" fill="{pal["accent"]}"/>
      <circle cx="445" cy="252" r="19" fill="{pal["accent"]}"/>
      <!-- Fallen golden peas pooled below -->
      <circle cx="364" cy="358" r="10" fill="{pal["accent"]}"/>
      <circle cx="392" cy="358" r="11" fill="{pal["cream"]}"/>
      <circle cx="418" cy="358" r="9" fill="{pal["accent"]}"/>
      {star4(392, 92, 16, pal["accent"])}
    ''')


def _s075_02(pal: dict) -> str:
    """Find your 20%: wardrobe closet where two glowing garments outshine eight dusty ones."""
    hangers = []
    for i in range(8):
        x = 128 + i * 74
        is_hot = i in (2, 5)
        col = pal["accent"] if i == 2 else (pal["cream"] if i == 5 else pal["muted"])
        op = "1.0" if is_hot else "0.34"
        h_body = 178 if is_hot else 148
        glow_bg = halo(x, 224, 56, pal["accent"], 0.35, 0.14) if is_hot else ""
        hangers.append(
            f'{glow_bg}'
            f'<g opacity="{op}">'
            f'<path d="M {x} 104 L {x} 124 L {x - 24} 148 L {x + 24} 148 L {x} 124" fill="none" stroke="{col}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M {x - 26} 148 L {x + 26} 148 L {x + 30} {148 + h_body} L {x - 30} {148 + h_body} Z" fill="{col}" rx="4"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Wardrobe frame -->
      <rect x="74" y="64" width="652" height="314" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Hanging closet rod -->
      <line x1="92" y1="104" x2="708" y2="104" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      {"".join(hangers)}
      <!-- Highlight dots beneath the two chosen garments -->
      <circle cx="276" cy="356" r="8" fill="{pal["accent"]}"/>
      <circle cx="498" cy="356" r="8" fill="{pal["cream"]}"/>
    ''')


def _s075_03(pal: dict) -> str:
    """Do less, achieve more: towering spreadsheet clutter vs sunlit calm desk with two proposals."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: buried under endless dull report stacks -->
      <g opacity="0.62">
        <rect x="86" y="136" width="96" height="232" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        {"".join(f'<line x1="98" y1="{y}" x2="170" y2="{y}" stroke="{pal["muted"]}" stroke-width="4"/>' for y in range(158, 356, 20))}
        <rect x="196" y="176" width="96" height="192" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        {"".join(f'<line x1="208" y1="{y}" x2="280" y2="{y}" stroke="{pal["muted"]}" stroke-width="4"/>' for y in range(198, 356, 20))}
        <rect x="304" y="218" width="66" height="150" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      </g>
      <!-- RIGHT: warm sunlight beam onto two crisp high-value proposals -->
      <polygon points="520,38 698,38 698,368 446,368" fill="{pal["accent"]}" opacity="0.1"/>
      <rect x="444" y="302" width="278" height="14" rx="5" fill="{pal["cream"]}"/>
      {halo(584, 198, 108, pal["accent"], 0.42, 0.14)}
      <!-- Two tall shining proposals -->
      <rect x="478" y="134" width="94" height="168" rx="8" fill="{pal["cream"]}"/>
      <rect x="498" y="160" width="54" height="10" rx="4" fill="{pal["accent"]}"/>
      <line x1="498" y1="188" x2="552" y2="188" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.55"/>
      <line x1="498" y1="208" x2="544" y2="208" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.55"/>
      {checkmark(525, 256, 18, pal["accent"], pal["cream"])}

      <rect x="594" y="156" width="94" height="146" rx="8" fill="{pal["accent"]}"/>
      <rect x="614" y="182" width="54" height="10" rx="4" fill="{pal["cream"]}"/>
      <line x1="614" y1="210" x2="668" y2="210" stroke="{pal["cream"]}" stroke-width="4" opacity="0.72"/>
      {star4(641, 254, 16, pal["cream"])}
    ''')


def _s075_04(pal: dict) -> str:
    """Not all clients are equal: midnight storm draining client vs sunlit referral hub clients."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Balance beam tilted strongly toward high-value right -->
      <polygon points="400,264 368,372 432,372" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="126" y1="296" x2="674" y2="226" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- LEFT: tiny coin under stormy midnight moon & lightning ping -->
      <g transform="translate(186, 182)">
        <path d="M -28 -68 A 34 34 0 1 0 18 -20 A 26 26 0 1 1 -28 -68 Z" fill="{pal["muted"]}" opacity="0.7"/>
        <polygon points="12,-46 28,-54 18,-30 34,-34 10,-6 18,-26" fill="{pal["muted"]}"/>
        <circle cx="0" cy="64" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-2" y1="88" x2="-2" y2="110" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: two radiant golden client hubs sprouting referral satellites -->
      <g transform="translate(596, 168)">
        {halo(0, -16, 118, pal["accent"], 0.4, 0.14)}
        <line x1="-26" y1="-28" x2="-88" y2="-86" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
        <line x1="26" y1="-28" x2="88" y2="-82" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
        <line x1="48" y1="-8" x2="108" y2="-16" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.62"/>
        <circle cx="-88" cy="-86" r="16" fill="{pal["cream"]}"/>
        <circle cx="88" cy="-82" r="18" fill="{pal["accent"]}"/>
        <circle cx="108" cy="-16" r="12" fill="{pal["cream"]}"/>
        <circle cx="-28" cy="18" r="36" fill="{pal["accent"]}"/>
        <circle cx="38" cy="8" r="30" fill="{pal["cream"]}"/>
        {star4(-28, 18, 15, pal["cream"])}
      </g>
    ''')


def _s075_05(pal: dict) -> str:
    """Relationships 80/20: hundreds of faint distant nodes vs three bright energizing inner bonds."""
    dim_pts = [
        (96, 112), (168, 76), (254, 92), (118, 224), (96, 336), (176, 366),
        (294, 386), (512, 384), (624, 358), (706, 318), (696, 198), (656, 98),
        (558, 74), (472, 66), (326, 68), (192, 168), (602, 152), (636, 268),
    ]
    dim_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="12" fill="{pal["muted"]}" opacity="0.28"/>'
        for x, y in dim_pts
    )
    inner = [(276, 182), (400, 128), (528, 194)]
    lines = "".join(
        f'<line x1="400" y1="274" x2="{x}" y2="{y}" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>'
        for x, y in inner
    )
    nodes = "".join(
        f'{halo(x, y, 42, pal["accent"], 0.44, 0.16)}'
        f'<circle cx="{x}" cy="{y}" r="24" fill="{pal["cream"]}"/>'
        f'<circle cx="{x}" cy="{y}" r="10" fill="{pal["accent"]}"/>'
        for x, y in inner
    )
    return wrap_svg(f'''
      <circle cx="400" cy="226" r="196" fill="none" stroke="{pal["muted"]}" stroke-width="1.2" stroke-dasharray="5 9" opacity="0.24"/>
      <circle cx="400" cy="226" r="134" fill="none" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.35"/>
      {dim_svg}
      {lines}
      {nodes}
      <!-- Central glowing figure heart/anchor -->
      {halo(400, 274, 58, pal["accent"], 0.5, 0.18)}
      <circle cx="400" cy="274" r="34" fill="{pal["accent"]}"/>
      <path d="M 400 292 C 378 278 376 258 390 254 C 395 253 398 258 400 262 C 402 258 405 253 410 254 C 424 258 422 278 400 292 Z" fill="{pal["cream"]}"/>
    ''')


def _s075_06(pal: dict) -> str:
    """Not an exact rule: compass guiding toward the key wedge vs crossed-out rigid ruler."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 386, True)}
      <!-- LEFT: rigid ruler crossed out -->
      <g transform="translate(198, 224) rotate(-22)" opacity="0.62">
        <rect x="-126" y="-26" width="252" height="52" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<line x1="{x}" y1="-26" x2="{x}" y2="{-2 if (x // 20) % 2 == 0 else -12}" stroke="{pal["muted"]}" stroke-width="3"/>' for x in range(-100, 110, 20))}
        <circle cx="0" cy="0" r="76" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.58"/>
        <line x1="-54" y1="-54" x2="54" y2="54" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.58"/>
      </g>
      <!-- RIGHT: organic compass needle pointing straight to dominant golden wedge -->
      <g transform="translate(592, 224)">
        {halo(0, 0, 134, pal["accent"], 0.4, 0.14)}
        <!-- Pie ring with one highlighted wedge -->
        <circle cx="0" cy="0" r="102" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 0 0 L 0 -102 A 102 102 0 0 1 94 -38 Z" fill="{pal["accent"]}"/>
        <!-- Compass needle pointing NE -->
        <polygon points="0,0 56,-68 -8,-18" fill="{pal["cream"]}"/>
        <polygon points="0,0 -56,68 8,18" fill="{pal["muted"]}" opacity="0.72"/>
        <circle cx="0" cy="0" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        {star4(84, -84, 15, pal["accent"])}
      </g>
    ''')


def _s075_07(pal: dict) -> str:
    """Use 80/20 on your time: frantic tiny checkboxes vs one calm golden target moving the lever."""
    tiny = "".join(
        f'<rect x="{88 + (i % 3) * 82}" y="{118 + (i // 3) * 72}" width="60" height="50" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>'
        f'<line x1="{102 + (i % 3) * 82}" y1="{143 + (i // 3) * 72}" x2="{132 + (i % 3) * 82}" y2="{143 + (i // 3) * 72}" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>'
        for i in range(9)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 396, True)}
      <!-- LEFT: busy flurry of tiny low-value checklist boxes -->
      <g opacity="0.62">{tiny}</g>
      <!-- RIGHT: calm focused clock/target needle moving one big needle -->
      <g transform="translate(594, 214)">
        {halo(0, 0, 128, pal["accent"], 0.44, 0.16)}
        <circle cx="0" cy="0" r="98" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="68" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="38" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="14" fill="{pal["cream"]}"/>
        <!-- Clean clock arc highlighting one calm focused hour -->
        <path d="M 0 -98 A 98 98 0 0 1 84 -48" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
        <!-- Arrow hitting dead center -->
        <line x1="-112" y1="68" x2="-8" y2="5" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="0,0 -24,2 -14,22" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s075_08(pal: dict) -> str:
    """Protect your islands of happiness: three serene glowing islands in dark calm water."""
    return wrap_svg(f'''
      <!-- Serene dark water background -->
      <rect x="0" y="212" width="800" height="238" fill="{pal["shadow"]}" opacity="0.58"/>
      <path d="M 0 248 Q 140 236 280 248 T 560 248 T 800 248" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.28"/>
      <path d="M 0 338 Q 160 326 320 338 T 640 338 T 800 338" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.28"/>
      <!-- Small stormy reefs in far corners (stressors) -->
      <polygon points="56,226 88,196 122,226" fill="{pal["muted"]}" opacity="0.35"/>
      <polygon points="682,228 712,194 748,228" fill="{pal["muted"]}" opacity="0.35"/>
      <!-- Island 1: nature walk tree -->
      <g transform="translate(204, 242)">
        {halo(0, -48, 68, pal["accent"], 0.34, 0.12)}
        <ellipse cx="0" cy="24" rx="88" ry="22" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="-7" y="-44" width="14" height="68" rx="4" fill="{pal["shadow"]}"/>
        <circle cx="0" cy="-64" r="36" fill="{pal["accent"]}"/>
        <circle cx="-24" cy="-48" r="22" fill="{pal["accent_soft"]}"/>
        <circle cx="24" cy="-48" r="22" fill="{pal["cream"]}"/>
      </g>
      <!-- Island 2: slow dinner candle & dome -->
      <g transform="translate(402, 294)">
        {halo(0, -42, 78, pal["accent"], 0.44, 0.16)}
        <ellipse cx="0" cy="28" rx="102" ry="24" fill="{pal["accent"]}"/>
        <rect x="-44" y="-8" width="88" height="12" rx="4" fill="{pal["cream"]}"/>
        <rect x="-8" y="-48" width="16" height="40" rx="3" fill="{pal["cream"]}"/>
        <path d="M 0 -78 Q 14 -58 0 -48 Q -14 -58 0 -78 Z" fill="{pal["cream"]}"/>
        {star4(0, -96, 12, pal["accent"])}
      </g>
      <!-- Island 3: creative brush / sun hour -->
      <g transform="translate(598, 242)">
        {halo(0, -44, 68, pal["accent"], 0.34, 0.12)}
        <ellipse cx="0" cy="24" rx="86" ry="22" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="-32" y="-76" width="64" height="78" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="0" cy="-42" r="18" fill="{pal["accent"]}"/>
        <line x1="-18" y1="22" x2="-34" y2="2" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="18" y1="22" x2="34" y2="2" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
    ''')


def _s075_09(pal: dict) -> str:
    """Complexity hides invisible costs: overflowing chaotic café menu vs 3 balanced signature cups."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: towering overcrowded menu & wobbling dishes -->
      <rect x="86" y="88" width="228" height="252" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      {"".join(f'<rect x="112" y="{y}" width="{168 if i % 2 == 0 else 132}" height="12" rx="4" fill="{pal["muted"]}" opacity="0.58"/>' for i, y in enumerate(range(118, 326, 26)))}
      <!-- Tangled warning loop over overloaded counter -->
      <circle cx="332" cy="142" r="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <path d="M 324 134 L 340 150 M 340 134 L 324 150" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- RIGHT: streamlined board & 3 luminous balanced coffee cups -->
      <rect x="462" y="102" width="258" height="106" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="492" y="128" width="124" height="12" rx="4" fill="{pal["accent"]}"/>
      <rect x="492" y="152" width="176" height="10" rx="4" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="492" y="176" width="152" height="10" rx="4" fill="{pal["cream"]}" opacity="0.62"/>
      <!-- 3 signature cups perfectly balanced on counter -->
      {halo(592, 304, 108, pal["accent"], 0.34, 0.12)}
      <line x1="458" y1="336" x2="726" y2="336" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <g transform="translate(502, 272)">
        <path d="M -22 0 L 22 0 L 16 58 L -16 58 Z" fill="{pal["cream"]}"/>
        <path d="M 20 12 Q 38 12 38 28 Q 38 42 18 42" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      </g>
      <g transform="translate(592, 258)">
        <path d="M -26 0 L 26 0 L 20 72 L -20 72 Z" fill="{pal["accent"]}"/>
        <path d="M 24 14 Q 44 14 44 32 Q 44 48 22 48" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
        {star4(0, -24, 12, pal["accent"])}
      </g>
      <g transform="translate(682, 272)">
        <path d="M -22 0 L 22 0 L 16 58 L -16 58 Z" fill="{pal["cream"]}"/>
        <path d="M 20 12 Q 38 12 38 28 Q 38 42 18 42" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 87: L'arte di pensare chiaramente (Rolf Dobelli) — 12
# ---------------------------------------------------------------------------

def _s087_01(pal: dict) -> str:
    """Survivorship bias: bomber plane with wing bullet holes vs glowing intact cockpit/engines."""
    holes = [
        (178, 198), (206, 212), (242, 188), (264, 224), (218, 242),
        (542, 194), (586, 206), (622, 222), (564, 236), (598, 248),
        (388, 344), (414, 356), (398, 378),
    ]
    holes_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="6" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2"/>'
        for x, y in holes
    )
    return wrap_svg(f'''
      <!-- Faint drafting grid circles -->
      <circle cx="400" cy="224" r="196" fill="none" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="5 9" opacity="0.24"/>
      <!-- Top-down bomber aircraft silhouette -->
      <g>
        <!-- Wings -->
        <polygon points="122,226 368,162 432,162 678,226 672,256 432,248 368,248 128,256" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <!-- Tailplane -->
        <polygon points="328,362 472,362 466,386 334,386" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Fuselage -->
        <path d="M 400 72 C 428 72 434 114 434 162 L 424 388 L 376 388 L 366 162 C 366 114 372 72 400 72 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Engine nacelles (unhit critical points) -->
        <rect x="302" y="164" width="32" height="62" rx="10" fill="{pal["accent"]}"/>
        <rect x="466" y="164" width="32" height="62" rx="10" fill="{pal["accent"]}"/>
      </g>
      <!-- Highlight rings on intact fatal areas (engines & cockpit) -->
      {halo(400, 128, 44, pal["accent"], 0.65, 0.2)}
      {halo(318, 195, 36, pal["accent"], 0.55, 0.16)}
      {halo(482, 195, 36, pal["accent"], 0.55, 0.16)}
      <!-- Bullet holes ONLY in surviving outer wings/tail -->
      {holes_svg}
    ''')


def _s087_02(pal: dict) -> str:
    """Sunk cost fallacy: dark cinema beam & wasted ticket stub vs bright open exit door."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Projector beam angled to dark unappealing screen on left -->
      <polygon points="62,92 374,108 374,296 62,148" fill="{pal["muted"]}" opacity="0.14"/>
      <rect x="356" y="96" width="18" height="212" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Cinema seats silhouettes -->
      <rect x="116" y="302" width="46" height="72" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="186" y="302" width="46" height="72" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="256" y="302" width="46" height="72" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Torn ticket stub sinking into dark hole -->
      <g transform="translate(212, 232) rotate(-18)" opacity="0.72">
        <rect x="-54" y="-26" width="108" height="52" rx="6" fill="{pal["muted"]}"/>
        <circle cx="-54" cy="0" r="10" fill="{pal["bg_dark"]}"/>
        <circle cx="54" cy="0" r="10" fill="{pal["bg_dark"]}"/>
        <line x1="-22" y1="-8" x2="22" y2="8" stroke="{pal["bg_dark"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Bright open golden exit door on right -->
      {halo(606, 224, 134, pal["accent"], 0.44, 0.16)}
      <rect x="526" y="88" width="160" height="286" rx="10" fill="{pal["accent"]}"/>
      <polygon points="526,88 576,128 576,348 526,374" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Stepping arrow out the door -->
      <line x1="406" y1="248" x2="496" y2="248" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="512,248 486,232 486,264" fill="{pal["cream"]}"/>
      {star4(626, 206, 20, pal["cream"])}
    ''')


def _s087_03(pal: dict) -> str:
    """Confirmation bias: magnifying filter accepting praising cards & bouncing away critical card."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tilted filter glass barrier -->
      <line x1="396" y1="78" x2="432" y2="352" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round" opacity="0.72"/>
      <!-- Left: praised agreeing cards passing straight through -->
      <rect x="118" y="114" width="134" height="68" rx="10" fill="{pal["accent"]}"/>
      {checkmark(158, 148, 18, pal["cream"], pal["accent"])}
      <line x1="190" y1="148" x2="232" y2="148" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="262" y1="148" x2="546" y2="148" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7"/>

      <rect x="158" y="212" width="134" height="68" rx="10" fill="{pal["cream"]}"/>
      {checkmark(198, 246, 18, pal["accent"], pal["cream"])}
      <line x1="230" y1="246" x2="272" y2="246" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round" opacity="0.55"/>
      <line x1="302" y1="246" x2="546" y2="246" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="8 7"/>
      <!-- Accepted cozy glowing echo bubble on right -->
      {halo(618, 198, 92, pal["accent"], 0.42, 0.16)}
      <circle cx="618" cy="198" r="62" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      {star4(618, 198, 26, pal["accent"])}
      <!-- Critical disconfirming card deflected downward left -->
      <g transform="translate(278, 326) rotate(-22)">
        <rect x="-66" y="-28" width="132" height="56" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-36" cy="0" r="14" fill="{pal["muted"]}"/>
        <line x1="-12" y1="0" x2="46" y2="0" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <path d="M 412 296 Q 368 318 352 332" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
    ''')


def _s087_04(pal: dict) -> str:
    """Regression to the mean: high peak and deep trough both curving naturally back to centerline."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Mean horizontal baseline -->
      <line x1="68" y1="224" x2="732" y2="224" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <circle cx="72" cy="224" r="6" fill="{pal["accent"]}"/>
      <circle cx="728" cy="224" r="6" fill="{pal["accent"]}"/>
      <!-- Dramatic oscillating wave returning toward baseline -->
      <path d="M 96 224 C 148 56 232 56 286 224 C 344 388 432 388 492 224 C 546 146 616 288 696 224"
            fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Peak halo & downward return arrow -->
      {halo(192, 98, 42, pal["accent"], 0.48, 0.16)}
      <circle cx="192" cy="98" r="14" fill="{pal["accent"]}"/>
      <line x1="192" y1="124" x2="192" y2="196" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <polygon points="192,208 182,190 202,190" fill="{pal["cream"]}"/>
      <!-- Trough halo & upward return arrow -->
      {halo(388, 348, 42, pal["accent_soft"], 0.48, 0.16)}
      <circle cx="388" cy="348" r="14" fill="{pal["cream"]}"/>
      <line x1="388" y1="322" x2="388" y2="252" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <polygon points="388,240 378,258 398,258" fill="{pal["cream"]}"/>
      <!-- Stabilized endpoint on the mean -->
      {halo(696, 224, 34, pal["accent"], 0.52, 0.2)}
      <circle cx="696" cy="224" r="12" fill="{pal["accent"]}"/>
    ''')


def _s087_05(pal: dict) -> str:
    """Availability heuristic: giant glowing TV screen magnifying rare plane vs ignored busy road."""
    return wrap_svg(f'''
      {floor_band(pal, 348)}
      <!-- Giant dramatic TV screen magnifying one rare airplane -->
      <rect x="136" y="54" width="528" height="232" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <rect x="158" y="76" width="484" height="188" rx="10" fill="{pal["bg_mid"]}"/>
      {halo(400, 170, 96, pal["accent"], 0.45, 0.18)}
      <!-- Dramatic tilted plane silhouette inside screen -->
      <g transform="translate(400, 170) rotate(-18)">
        <polygon points="-96,6 96,-14 78,8 -84,22" fill="{pal["cream"]}"/>
        <polygon points="-14,-12 24,-54 44,-50 18,-6" fill="{pal["accent"]}"/>
        <polygon points="-12,12 18,52 38,48 16,8" fill="{pal["accent"]}"/>
        <polygon points="-92,4 -116,-28 -96,-28 -74,2" fill="{pal["cream"]}"/>
      </g>
      <!-- Below: quiet ignored busy traffic highway filled with tiny car lights -->
      <rect x="64" y="348" width="672" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <line x1="88" y1="377" x2="712" y2="377" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="14 14" opacity="0.45"/>
      {"".join(f'<rect x="{x}" y="356" width="38" height="16" rx="5" fill="{pal["muted"]}" opacity="0.7"/>' for x in (96, 176, 268, 364, 468, 566, 654))}
      {"".join(f'<rect x="{x}" y="384" width="38" height="16" rx="5" fill="{pal["soft"]}" opacity="0.6"/>' for x in (132, 242, 344, 444, 542, 622))}
    ''')


def _s087_06(pal: dict) -> str:
    """Avoiding mistakes wins: overhead tennis court where patient golden shots beat erratic faults."""
    return wrap_svg(f'''
      <!-- Overhead stylized tennis court -->
      <rect x="108" y="64" width="584" height="322" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="108" y1="120" x2="692" y2="120" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      <line x1="108" y1="330" x2="692" y2="330" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      <line x1="254" y1="120" x2="254" y2="330" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      <line x1="546" y1="120" x2="546" y2="330" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      <line x1="254" y1="225" x2="546" y2="225" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      <!-- Center net -->
      <line x1="400" y1="48" x2="400" y2="402" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="10 6"/>
      <!-- LEFT: unforced errors flying out / hitting net -->
      <g opacity="0.62">
        <path d="M 164 256 L 386 196" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
        <circle cx="386" cy="196" r="10" fill="{pal["muted"]}"/>
        <path d="M 192 168 L 284 42" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
        <circle cx="284" cy="42" r="10" fill="{pal["muted"]}"/>
        <path d="M 176 312 L 320 412" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
        <circle cx="320" cy="412" r="10" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: steady safe golden arc balls landing cleanly in-bounds -->
      <path d="M 624 278 Q 492 178 318 268" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 612 162 Q 492 132 308 164" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      {halo(318, 268, 36, pal["accent"], 0.55, 0.2)}
      <circle cx="318" cy="268" r="13" fill="{pal["accent"]}"/>
      <circle cx="308" cy="164" r="10" fill="{pal["cream"]}"/>
      {checkmark(614, 224, 22, pal["accent"], pal["cream"])}
    ''')


def _s087_07(pal: dict) -> str:
    """Social proof: empty glowing restaurant vs dim restaurant with long blindly-following queue."""
    queue = "".join(
        figure(458 + i * 54, 214, pal["muted"] if i > 0 else pal["soft"], 0.62, 0.72)
        for i in range(5)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 386, False, 52, 404)}
      <!-- LEFT: quiet warm glowing trattoria empty inside -->
      <g transform="translate(88, 108)">
        {halo(116, 124, 106, pal["accent"], 0.36, 0.14)}
        <rect x="0" y="28" width="232" height="236" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <path d="M -10 28 L 242 28 L 222 -14 L 10 -14 Z" fill="{pal["accent"]}"/>
        <rect x="28" y="88" width="76" height="106" rx="8" fill="{pal["accent"]}" opacity="0.26" stroke="{pal["accent"]}" stroke-width="3"/>
        <rect x="128" y="88" width="76" height="106" rx="8" fill="{pal["accent"]}" opacity="0.26" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="116" cy="56" r="12" fill="{pal["cream"]}"/>
        {star4(116, 56, 16, pal["accent"])}
      </g>
      <!-- RIGHT: dim storefront with long snaking crowd queue outside -->
      <g transform="translate(432, 108)">
        <rect x="0" y="28" width="286" height="162" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M -8 28 L 294 28 L 274 -14 L 12 -14 Z" fill="{pal["muted"]}" opacity="0.62"/>
        <rect x="34" y="72" width="66" height="118" rx="6" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      </g>
      {queue}
      <!-- Winding queue arrow -->
      <line x1="712" y1="358" x2="444" y2="358" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
    ''')


def _s087_08(pal: dict) -> str:
    """Halo effect: radiant speaker spotlight spilling golden glow onto unchecked empty skill badges."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Stage spotlight cone -->
      <polygon points="186,0 326,0 416,368 96,368" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Giant radiating halo centered on charismatic speaker -->
      {halo(256, 178, 164, pal["accent"], 0.48, 0.16)}
      <circle cx="256" cy="178" r="244" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 10" opacity="0.32"/>
      {figure(256, 152, pal["cream"], 0.96)}
      {star4(256, 102, 16, pal["accent"])}
      <!-- Halo falsely spilling across three blank unverified badges -->
      <g transform="translate(476, 114)">
        <rect x="0" y="0" width="234" height="58" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 5"/>
        <circle cx="34" cy="29" r="14" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3"/>
        <line x1="66" y1="29" x2="188" y2="29" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" opacity="0.45"/>
      </g>
      <g transform="translate(476, 198)">
        <rect x="0" y="0" width="234" height="58" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 5"/>
        <circle cx="34" cy="29" r="14" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3"/>
        <line x1="66" y1="29" x2="168" y2="29" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" opacity="0.45"/>
      </g>
      <g transform="translate(476, 282)">
        <rect x="0" y="0" width="234" height="58" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 5"/>
        <circle cx="34" cy="29" r="14" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3"/>
        <line x1="66" y1="29" x2="196" y2="29" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" opacity="0.45"/>
      </g>
    ''')


def _s087_09(pal: dict) -> str:
    """Loss aversion: identical banknote lifts a tiny smile vs drops deeply like a heavy weight."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Tilted asymmetric balance scale -->
      <polygon points="400,206 368,384 432,384" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="126" y1="158" x2="674" y2="288" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
      <!-- LEFT: modest gain banknote rising lightly -->
      <g transform="translate(186, 128)">
        <rect x="-56" y="-28" width="112" height="56" rx="8" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="0" cy="0" r="14" fill="{pal["accent"]}"/>
        <path d="M -18 -56 Q 0 -76 18 -56" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: identical loss banknote plunging heavily with shadow ripples -->
      <g transform="translate(612, 312)">
        {halo(0, 0, 74, pal["muted"], 0.35, 0.14)}
        <rect x="-56" y="-28" width="112" height="56" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <circle cx="0" cy="0" r="14" fill="{pal["muted"]}"/>
        <!-- Heavy downward pull arrows -->
        <line x1="-24" y1="-64" x2="-24" y2="-36" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="24" y1="-64" x2="24" y2="-36" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="-24,-30 -32,-44 -16,-44" fill="{pal["accent"]}"/>
        <polygon points="24,-30 16,-44 32,-44" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s087_10(pal: dict) -> str:
    """Anchoring effect: jacket tag anchored by a giant heavy iron anchor to an inflated crossed-out price."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Clothes rack rail -->
      <line x1="94" y1="86" x2="706" y2="86" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Minimalist hanging jacket -->
      <g transform="translate(264, 86)">
        <path d="M 0 0 L 0 28 L -48 64 L 48 64 L 0 28" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <path d="M -52 64 L 52 64 L 96 154 L 64 166 L 44 120 L 44 254 L -44 254 L -44 120 L -64 166 L -96 154 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <line x1="0" y1="64" x2="0" y2="254" stroke="{pal["muted"]}" stroke-width="2.5"/>
      </g>
      <!-- String pulling right to giant crossed-out anchor tag -->
      <path d="M 308 164 Q 388 152 442 156" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Big crossed-out price tag (high anchor) -->
      <g transform="translate(514, 152)">
        <polygon points="-72,0 -44,-34 78,-34 78,34 -44,34" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="-46" cy="0" r="6" fill="{pal["bg_dark"]}"/>
        <line x1="-18" y1="0" x2="56" y2="0" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="-26" y1="-22" x2="64" y2="22" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Heavy iron anchor hanging down from high tag -->
      <g transform="translate(514, 246)">
        <line x1="0" y1="-60" x2="0" y2="88" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="-38" y1="-16" x2="38" y2="-16" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <path d="M -62 46 Q 0 112 62 46" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      </g>
      <!-- Smaller glowing "discount" tag hanging beside it -->
      <g transform="translate(656, 212) rotate(12)">
        {halo(0, 0, 52, pal["accent"], 0.44, 0.16)}
        <polygon points="-40,0 -22,-24 44,-24 44,24 -22,24" fill="{pal["cream"]}"/>
        <line x1="-8" y1="0" x2="26" y2="0" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
    ''')


def _s087_11(pal: dict) -> str:
    """Endowment effect: humble chipped ceramic mug glorified on a museum pedestal under a glass dome."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Dramatic overhead museum spotlight -->
      <polygon points="318,0 482,0 606,376 194,376" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Pedestal -->
      <rect x="292" y="294" width="216" height="82" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="274" y="278" width="252" height="18" rx="4" fill="{pal["cream"]}"/>
      <!-- Glass cloche dome -->
      <path d="M 304 278 L 304 168 A 96 96 0 0 1 496 168 L 496 278 Z" fill="{pal["cream"]}" fill-opacity="0.08" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="60" r="12" fill="{pal["cream"]}"/>
      <!-- Humble chipped mug glowing like a priceless jewel -->
      {halo(400, 214, 72, pal["accent"], 0.48, 0.18)}
      <g transform="translate(400, 224)">
        <path d="M -38 -42 L 38 -42 L 32 42 Q 30 52 16 52 L -16 52 Q -30 52 -32 42 Z" fill="{pal["cream"]}"/>
        <path d="M 36 -28 Q 66 -28 66 -4 Q 66 20 34 20" fill="none" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <!-- Tiny visible chip & crack line -->
        <polygon points="-38,-42 -22,-42 -28,-28" fill="{pal["bg_dark"]}"/>
        <polyline points="-18,-36 -10,-18 -20,2 -8,20" fill="none" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      {star4(328, 126, 16, pal["accent"])}
      {star4(474, 134, 14, pal["cream"])}
    ''')


def _s087_12(pal: dict) -> str:
    """Authority bias: towering apex chair casting shadow over hesitant junior figures holding warnings."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Towering authority throne/chair silhouette at center -->
      <rect x="336" y="72" width="128" height="224" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="362,72 374,40 400,58 426,40 438,72" fill="{pal["accent"]}"/>
      {figure(400, 142, pal["cream"], 0.92)}
      <!-- Giant silencing shadow fans left and right -->
      <polygon points="336,120 74,372 336,372" fill="{pal["shadow"]}" opacity="0.58"/>
      <polygon points="464,120 726,372 464,372" fill="{pal["shadow"]}" opacity="0.58"/>
      <!-- Smaller junior figures holding muted glowing warning triangles -->
      {figure(168, 224, pal["muted"], 0.64, 0.85)}
      <polygon points="222,198 242,232 202,232" fill="{pal["accent"]}"/>
      <line x1="222" y1="210" x2="222" y2="222" stroke="{pal["bg_dark"]}" stroke-width="3" stroke-linecap="round"/>

      {figure(632, 224, pal["muted"], 0.64, 0.85)}
      <polygon points="578,198 598,232 558,232" fill="{pal["accent"]}"/>
      <line x1="578" y1="210" x2="578" y2="222" stroke="{pal["bg_dark"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Dashed lines stopped halfway before reaching apex -->
      <line x1="248" y1="216" x2="314" y2="216" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <line x1="552" y1="216" x2="486" y2="216" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
    ''')


# ---------------------------------------------------------------------------
# Book 95: High Output Management (Andrew S. Grove) — 7
# ---------------------------------------------------------------------------

def _s095_01(pal: dict) -> str:
    """Breakfast factory: boiling egg (limiting step), toast & coffee aligning to one hot serving line."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Synchronized finish serving vertical line -->
      <line x1="656" y1="62" x2="656" y2="366" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="9 6"/>
      {halo(656, 214, 62, pal["accent"], 0.4, 0.12)}
      <!-- Lane 1: Boiling egg (longest critical-path bar) -->
      <rect x="92" y="102" width="564" height="44" rx="22" fill="{pal["accent"]}"/>
      <ellipse cx="142" cy="124" rx="18" ry="14" fill="{pal["cream"]}"/>
      <circle cx="656" cy="124" r="11" fill="{pal["cream"]}"/>
      <!-- Lane 2: Toast (starts later, finishes simultaneously) -->
      <rect x="292" y="192" width="364" height="44" rx="22" fill="{pal["cream"]}" opacity="0.92"/>
      <rect x="316" y="202" width="34" height="24" rx="6" fill="{pal["shadow"]}"/>
      <circle cx="656" cy="214" r="11" fill="{pal["accent"]}"/>
      <!-- Lane 3: Coffee (shortest, starts last, finishes simultaneously) -->
      <rect x="442" y="282" width="214" height="44" rx="22" fill="{pal["accent_soft"]}"/>
      <path d="M 468 292 L 494 292 L 490 318 L 472 318 Z" fill="{pal["cream"]}"/>
      <circle cx="656" cy="304" r="11" fill="{pal["cream"]}"/>
      <!-- Plate badge at right end -->
      <circle cx="718" cy="214" r="32" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="718" cy="214" r="16" fill="{pal["accent"]}"/>
    ''')


def _s095_02(pal: dict) -> str:
    """Manager's output: lone technician cog vs manager hub unlocking ten synchronized figures."""
    team = [
        (506, 114), (586, 102), (666, 114), (722, 184),
        (722, 266), (666, 336), (586, 348), (506, 336),
    ]
    rays = "".join(
        f'<line x1="586" y1="224" x2="{x}" y2="{y}" stroke="{pal["accent"]}" stroke-width="3" opacity="0.62"/>'
        for x, y in team
    )
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="20" fill="{pal["cream"]}"/>'
        f'<circle cx="{x}" cy="{y}" r="8" fill="{pal["accent"]}"/>'
        for x, y in team
    )
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      {split_divider(pal, 356, True)}
      <!-- LEFT: solo manager doing one tiny task -->
      <g opacity="0.68">
        {figure(148, 162, pal["muted"], 0.85)}
        {gear(256, 246, 36, 26, 8, pal["muted"], pal["shadow"])}
      </g>
      <!-- RIGHT: high-leverage hub radiating output to the whole team -->
      {halo(586, 224, 152, pal["accent"], 0.34, 0.12)}
      {rays}
      {dots}
      <circle cx="586" cy="224" r="42" fill="{pal["accent"]}"/>
      <circle cx="586" cy="224" r="16" fill="{pal["cream"]}"/>
    ''')


def _s095_03(pal: dict) -> str:
    """High leverage: tiny golden effort block far right on lever lifts massive output stack on left."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Triangular fulcrum placed close to heavy load -->
      <polygon points="274,264 234,372 314,372" fill="{pal["cream"]}"/>
      <!-- Long sleek lever bar angled up on left -->
      <line x1="112" y1="226" x2="688" y2="328" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
      <!-- Massive heavy output stack lifted on short left arm -->
      <g transform="translate(152, 128)">
        <rect x="-54" y="0" width="108" height="32" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-54" y="34" width="108" height="32" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-54" y="68" width="108" height="32" rx="6" fill="{pal["cream"]}"/>
      </g>
      <!-- Tiny glowing golden effort block pressing down far on right arm -->
      {halo(646, 282, 58, pal["accent"], 0.55, 0.2)}
      <rect x="618" y="264" width="56" height="56" rx="10" fill="{pal["accent"]}"/>
      <!-- Downward force arrow above small block -->
      <line x1="646" y1="158" x2="646" y2="236" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="646,252 628,224 664,224" fill="{pal["accent"]}"/>
      {star4(152, 92, 18, pal["accent"])}
    ''')


def _s095_04(pal: dict) -> str:
    """One-on-one meeting: collaborator brings agenda topics; manager listens & coaches warmly."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Round conversation table -->
      <rect x="276" y="264" width="248" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="386" y="280" width="28" height="92" fill="{pal["shadow"]}"/>
      <!-- Left: Collaborator projecting glowing topic cards -->
      {figure(184, 152, pal["accent"], 0.94)}
      <!-- Right: Manager leaning in with calm listening waves -->
      {figure(616, 152, pal["cream"], 0.94)}
      <!-- Floating glowing topic cards owned by collaborator -->
      {halo(400, 148, 86, pal["accent"], 0.34, 0.12)}
      <rect x="312" y="102" width="112" height="52" rx="12" fill="{pal["accent"]}"/>
      <line x1="332" y1="128" x2="404" y2="128" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <rect x="342" y="174" width="124" height="52" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="364" y1="200" x2="444" y2="200" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Attentive arcs around manager -->
      <path d="M 548 134 Q 528 164 548 194" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 530 118 Q 502 164 530 210" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.6"/>
    ''')


def _s095_05(pal: dict) -> str:
    """Task-relevant maturity: guided step-by-step path for novice vs autonomous stride for expert."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: novice climbing crisp guided stepping blocks with signposts -->
      <rect x="92" y="328" width="64" height="44" rx="4" fill="{pal["accent_soft"]}"/>
      <rect x="172" y="284" width="64" height="88" rx="4" fill="{pal["accent_soft"]}"/>
      <rect x="252" y="236" width="64" height="136" rx="4" fill="{pal["accent"]}"/>
      <!-- Guide flags above each step -->
      <line x1="124" y1="286" x2="124" y2="328" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="124,286 152,298 124,310" fill="{pal["cream"]}"/>
      <line x1="204" y1="242" x2="204" y2="284" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="204,242 232,254 204,266" fill="{pal["cream"]}"/>
      {star4(284, 206, 16, pal["accent"])}
      <!-- RIGHT: autonomous expert striding freely toward horizon star -->
      {halo(644, 152, 86, pal["accent"], 0.44, 0.16)}
      {star4(644, 152, 28, pal["accent"])}
      <line x1="452" y1="312" x2="726" y2="206" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="10 8" stroke-linecap="round"/>
      {figure(506, 198, pal["cream"], 0.88)}
    ''')


def _s095_06(pal: dict) -> str:
    """OKRs: one glowing Objective diamond branching cleanly down to three Key Result gauges."""
    bars = [(222, 0.84), (400, 0.66), (578, 0.92)]
    branches = "".join(
        f'<line x1="400" y1="138" x2="{x}" y2="246" stroke="{pal["accent"]}" stroke-width="4" opacity="0.72"/>'
        f'<rect x="{x - 68}" y="246" width="136" height="86" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
        f'<rect x="{x - 48}" y="280" width="96" height="18" rx="9" fill="{pal["bg_dark"]}"/>'
        f'<rect x="{x - 48}" y="280" width="{int(96 * pct)}" height="18" rx="9" fill="{pal["accent"] if pct > 0.8 else pal["cream"]}"/>'
        f'{checkmark(x + 48, 258, 12, pal["accent"], pal["cream"]) if pct > 0.8 else ""}'
        for x, pct in bars
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Objective diamond crown at top -->
      {halo(400, 108, 76, pal["accent"], 0.46, 0.18)}
      <polygon points="400,48 456,108 400,168 344,108" fill="{pal["accent"]}"/>
      {star4(400, 108, 22, pal["cream"])}
      {branches}
    ''')


def _s095_07(pal: dict) -> str:
    """Paired indicators: dual balanced gauges (quantity & quality) keeping central beam level."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Horizontal balanced yoke connecting two opposing dials -->
      <line x1="234" y1="224" x2="566" y2="224" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="400,224 374,374 426,374" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="224" r="18" fill="{pal["accent"]}"/>
      <!-- Left gauge (Quantity / Speed) -->
      {halo(224, 212, 92, pal["cream"], 0.34, 0.1)}
      <circle cx="224" cy="212" r="78" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 168 244 A 64 64 0 1 1 280 244" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 168 244 A 64 64 0 0 1 248 152" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="224" y1="212" x2="254" y2="164" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="224" cy="212" r="10" fill="{pal["cream"]}"/>
      <!-- Right gauge (Quality / Zero Defects) -->
      {halo(576, 212, 92, pal["accent"], 0.4, 0.14)}
      <circle cx="576" cy="212" r="78" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <path d="M 520 244 A 64 64 0 1 1 632 244" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 520 244 A 64 64 0 0 1 604 154" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="576" y1="212" x2="606" y2="164" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="576" cy="212" r="10" fill="{pal["accent"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 105: Strategia Oceano Blu (W. Chan Kim, Renée Mauborgne) — 7
# ---------------------------------------------------------------------------

def _s105_01(pal: dict) -> str:
    """Cirque du Soleil: faded circus cage left transformed into soaring acrobatic theatrical ribbons."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 376, True)}
      <!-- LEFT: old costly circus cage bars fading -->
      <g opacity="0.46">
        <rect x="92" y="136" width="212" height="240" rx="12" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        {"".join(f'<line x1="{x}" y1="136" x2="{x}" y2="376" stroke="{pal["muted"]}" stroke-width="4"/>' for x in range(126, 290, 32))}
        <line x1="78" y1="122" x2="318" y2="376" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: theatrical spotlighted stage & soaring acrobatic arcs -->
      <polygon points="586,38 418,376 756,376" fill="{pal["accent"]}" opacity="0.16"/>
      <path d="M 418 336 C 468 92 612 68 728 198" fill="none" stroke="{pal["accent"]}" stroke-width="11" stroke-linecap="round"/>
      <path d="M 442 356 C 508 158 624 142 712 286" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.88"/>
      {halo(576, 134, 52, pal["accent"], 0.48, 0.18)}
      <circle cx="576" cy="134" r="22" fill="{pal["cream"]}"/>
      {star4(576, 134, 14, pal["accent"])}
      {star4(474, 108, 12, pal["cream"])}
      {star4(686, 118, 14, pal["accent"])}
    ''')


def _s105_02(pal: dict) -> str:
    """Red Ocean vs Blue Ocean: crowded jagged competing fins vs vast calm open sea & single sleek boat."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- LEFT: crowded stormy red ocean filled with competing fins -->
      <rect x="0" y="218" width="400" height="232" fill="{pal["shadow"]}" opacity="0.72"/>
      <polygon points="0,218 46,192 94,224 146,188 198,226 254,190 306,222 356,194 400,220 400,248 0,248" fill="{pal["muted"]}" opacity="0.48"/>
      <polygon points="94,296 138,238 148,296" fill="{pal["muted"]}"/>
      <polygon points="186,322 224,256 238,322" fill="{pal["soft"]}"/>
      <polygon points="274,298 314,242 326,298" fill="{pal["muted"]}"/>
      <polygon points="134,378 174,316 188,378" fill="{pal["muted"]}" opacity="0.7"/>
      <!-- RIGHT: serene vast blue ocean horizon with one graceful gliding vessel -->
      <rect x="400" y="224" width="400" height="226" fill="{pal["accent"]}" opacity="0.16"/>
      <line x1="400" y1="224" x2="800" y2="224" stroke="{pal["accent"]}" stroke-width="3" opacity="0.78"/>
      <path d="M 424 304 Q 542 292 664 304 T 788 304" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.42"/>
      <!-- Sleek minimalist sailboat -->
      {halo(602, 168, 86, pal["accent"], 0.36, 0.14)}
      <polygon points="586,214 586,102 658,202" fill="{pal["cream"]}"/>
      <polygon points="576,214 576,136 534,202" fill="{pal["accent"]}"/>
      <path d="M 508 220 L 686 220 L 656 254 L 538 254 Z" fill="{pal["cream"]}"/>
    ''')


def _s105_03(pal: dict) -> str:
    """ERRC 4-actions grid: Eliminate, Reduce, Raise, Create."""
    return wrap_svg(f'''
      <!-- Clean 2x2 strategic grid frame -->
      <rect x="92" y="62" width="292" height="152" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="416" y="62" width="292" height="152" rx="14" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="3"/>
      <rect x="92" y="236" width="292" height="152" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="416" y="236" width="292" height="152" rx="14" fill="{pal["accent"]}" fill-opacity="0.16" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Q1: Eliminate (shape crossed out cleanly) -->
      <circle cx="238" cy="138" r="38" fill="none" stroke="{pal["muted"]}" stroke-width="6"/>
      <line x1="208" y1="108" x2="268" y2="168" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Q2: Reduce (descending bar arrow) -->
      <rect x="498" y="102" width="42" height="82" rx="6" fill="{pal["muted"]}" opacity="0.58"/>
      <rect x="572" y="142" width="42" height="42" rx="6" fill="{pal["soft"]}"/>
      <path d="M 548 112 L 566 132" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Q3: Raise (bold rising column) -->
      <rect x="174" y="316" width="42" height="42" rx="6" fill="{pal["muted"]}" opacity="0.58"/>
      <rect x="248" y="264" width="42" height="94" rx="6" fill="{pal["cream"]}"/>
      <polygon points="269,246 254,264 284,264" fill="{pal["cream"]}"/>
      <!-- Q4: Create (brand-new radiant star) -->
      {halo(562, 312, 56, pal["accent"], 0.48, 0.2)}
      {star4(562, 312, 36, pal["accent"])}
      {star4(562, 312, 14, pal["cream"])}
    ''')


def _s105_04(pal: dict) -> str:
    """Three tiers of noncustomers: expanding concentric radar rings around tiny existing core."""
    outer = [
        (216, 134), (596, 134), (168, 286), (636, 284), (400, 74), (400, 384),
        (286, 362), (518, 362), (296, 92), (506, 92),
    ]
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="14" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
        for i, (x, y) in enumerate(outer)
    )
    return wrap_svg(f'''
      <!-- Expanding radar tiers -->
      <circle cx="400" cy="224" r="196" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 9" opacity="0.4"/>
      <circle cx="400" cy="224" r="142" fill="none" stroke="{pal["soft"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.56"/>
      <circle cx="400" cy="224" r="88" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
      <!-- Tiny current market core -->
      <circle cx="400" cy="224" r="32" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="400" cy="224" r="12" fill="{pal["cream"]}"/>
      <!-- Undiscovered noncustomer nodes waiting across the three tiers -->
      {dots}
      {halo(596, 134, 30, pal["accent"], 0.45, 0.16)}
      {halo(168, 286, 30, pal["cream"], 0.42, 0.14)}
    ''')


def _s105_05(pal: dict) -> str:
    """Yellow Tail: austere technical wine bottles left vs friendly simple glowing bottle right."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: stiff complicated wine bottles packed with dense lines -->
      <g opacity="0.62">
        <path d="M 118 374 L 118 202 L 136 164 L 136 112 L 154 112 L 154 164 L 172 202 L 172 374 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="124" y="232" width="42" height="86" fill="{pal["muted"]}" opacity="0.35"/>
        {"".join(f'<line x1="130" y1="{y}" x2="160" y2="{y}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>' for y in range(248, 308, 12))}

        <path d="M 224 374 L 224 196 L 242 158 L 242 106 L 260 106 L 260 158 L 278 196 L 278 374 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="230" y="228" width="42" height="88" fill="{pal["muted"]}" opacity="0.35"/>
        {"".join(f'<line x1="236" y1="{y}" x2="266" y2="{y}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>' for y in range(244, 304, 12))}
      </g>
      <!-- RIGHT: bold approachable friendly bottle with playful leaping arc badge -->
      {halo(592, 242, 134, pal["accent"], 0.44, 0.16)}
      <path d="M 542 374 L 542 194 L 570 150 L 570 98 L 614 98 L 614 150 L 642 194 L 642 374 Z" fill="{pal["cream"]}"/>
      <rect x="556" y="218" width="72" height="96" rx="10" fill="{pal["accent"]}"/>
      <!-- Playful minimalist leaping arc icon on label -->
      <path d="M 568 286 Q 592 232 616 266" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="614" cy="248" r="6" fill="{pal["cream"]}"/>
      {star4(684, 152, 16, pal["accent"])}
      {star4(504, 162, 12, pal["cream"])}
    ''')


def _s105_06(pal: dict) -> str:
    """Value innovation: falling cost curve and rising value curve converging on glowing peak diamond."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Cost curve sweeping smoothly downward -->
      <path d="M 96 108 Q 252 122 398 214" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="96" cy="108" r="10" fill="{pal["cream"]}"/>
      <!-- Value curve soaring smoothly upward -->
      <path d="M 96 332 Q 252 318 398 214" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="96" cy="332" r="10" fill="{pal["accent"]}"/>
      <!-- Converged radiant Value Innovation diamond -->
      {halo(432, 214, 92, pal["accent"], 0.48, 0.18)}
      <polygon points="432,144 502,214 432,284 362,214" fill="{pal["accent"]}"/>
      {star4(432, 214, 28, pal["cream"])}
      <!-- Right expansion arrow shooting cleanly into open space -->
      <line x1="518" y1="214" x2="684" y2="214" stroke="{pal["cream"]}" stroke-width="7" stroke-dasharray="10 7" stroke-linecap="round"/>
      <polygon points="708,214 674,192 674,236" fill="{pal["cream"]}"/>
    ''')


def _s105_07(pal: dict) -> str:
    """Strategy canvas: dim overlapping competitor lines vs one bold divergent blue-ocean curve."""
    axes = "".join(
        f'<line x1="{x}" y1="78" x2="{x}" y2="358" stroke="{pal["muted"]}" stroke-width="1.5" stroke-dasharray="4 7" opacity="0.4"/>'
        for x in (134, 242, 350, 458, 566, 674)
    )
    return wrap_svg(f'''
      <line x1="88" y1="358" x2="718" y2="358" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      {axes}
      <!-- Clustered lookalike red-ocean competitors -->
      <polyline points="134,218 242,202 350,224 458,208 566,222 674,204" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.62"/>
      <polyline points="134,234 242,218 350,206 458,228 566,210 674,228" fill="none" stroke="{pal["soft"]}" stroke-width="4" opacity="0.62"/>
      <!-- Divergent Blue Ocean curve cutting sharply new path -->
      <polyline points="134,318 242,324 350,148 458,128 566,94 674,122" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      {halo(566, 94, 42, pal["accent"], 0.52, 0.2)}
      <circle cx="134" cy="318" r="9" fill="{pal["accent"]}"/>
      <circle cx="242" cy="324" r="9" fill="{pal["accent"]}"/>
      <circle cx="350" cy="148" r="10" fill="{pal["cream"]}"/>
      <circle cx="458" cy="128" r="10" fill="{pal["cream"]}"/>
      <circle cx="566" cy="94" r="14" fill="{pal["accent"]}"/>
      <circle cx="674" cy="122" r="10" fill="{pal["cream"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 114: Creatività e azienda (Ed Catmull, Amy Wallace) — 7
# ---------------------------------------------------------------------------

def _s114_01(pal: dict) -> str:
    """Films start ugly: filmstrip evolving from rough awkward blob into radiant shining hero star."""
    return wrap_svg(f'''
      <!-- Filmstrip borders -->
      <rect x="64" y="106" width="672" height="238" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      {"".join(f'<rect x="{x}" y="120" width="24" height="14" rx="3" fill="{pal["bg_dark"]}"/><rect x="{x}" y="316" width="24" height="14" rx="3" fill="{pal["bg_dark"]}"/>' for x in range(88, 700, 48))}
      <!-- Frame 1: rough awkward scribbled blob -->
      <rect x="92" y="152" width="176" height="148" rx="8" fill="{pal["bg_mid"]}"/>
      <polygon points="148,188 198,176 226,226 192,268 134,254 128,214" fill="{pal["muted"]}" opacity="0.65"/>
      <!-- Frame 2: cleaner evolving geometric draft -->
      <rect x="312" y="152" width="176" height="148" rx="8" fill="{pal["bg_mid"]}"/>
      <polygon points="400,174 446,226 400,278 354,226" fill="{pal["cream"]}" opacity="0.78"/>
      <!-- Frame 3: polished glowing masterpiece star -->
      <rect x="532" y="152" width="176" height="148" rx="8" fill="{pal["accent"]}" fill-opacity="0.22" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(620, 226, 56, pal["accent"], 0.48, 0.2)}
      {star4(620, 226, 40, pal["accent"])}
      {star4(620, 226, 16, pal["cream"])}
    ''')


def _s114_02(pal: dict) -> str:
    """The Braintrust: candid peer circle sending constructive rays inward to the deciding director."""
    peers = [(186, 146), (296, 86), (504, 86), (614, 146), (602, 306), (198, 306)]
    rays = "".join(
        f'<line x1="{x}" y1="{y}" x2="400" y2="218" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.68"/>'
        f'<circle cx="{x}" cy="{y}" r="22" fill="{pal["cream"]}"/>'
        f'<circle cx="{x}" cy="{y}" r="9" fill="{pal["shadow"]}"/>'
        for x, y in peers
    )
    return wrap_svg(f'''
      <ellipse cx="400" cy="224" rx="226" ry="138" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.34"/>
      {rays}
      <!-- Central director holding decision easel -->
      {halo(400, 218, 72, pal["accent"], 0.48, 0.18)}
      <rect x="352" y="168" width="96" height="100" rx="12" fill="{pal["accent"]}"/>
      {checkmark(400, 218, 22, pal["cream"], pal["accent"])}
    ''')


def _s114_03(pal: dict) -> str:
    """Toy Story 2 deleted: crumbling studio film reel rescued by safe home-window backup beam."""
    fragments = [
        (164, 164), (212, 198), (138, 242), (192, 276), (242, 246),
        (268, 174), (112, 192), (232, 316),
    ]
    frag_svg = "".join(
        f'<rect x="{x}" y="{y}" width="22" height="22" rx="4" fill="{pal["muted"]}" opacity="0.52"/>'
        for x, y in fragments
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: disintegrating studio reel -->
      <circle cx="192" cy="236" r="88" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="12 10" opacity="0.58"/>
      {frag_svg}
      <!-- Golden rescue bridge beam from distant home computer -->
      <path d="M 556 218 Q 400 112 246 212" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="9 7" stroke-linecap="round"/>
      <polygon points="232,222 256,218 244,198" fill="{pal["accent"]}"/>
      <!-- Right: cozy house silhouette guarding glowing intact backup reel -->
      {halo(608, 246, 108, pal["accent"], 0.42, 0.16)}
      <polygon points="516,204 608,128 700,204" fill="{pal["cream"]}"/>
      <rect x="536" y="204" width="144" height="172" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="608" cy="284" r="46" fill="{pal["accent"]}"/>
      <circle cx="608" cy="284" r="14" fill="{pal["cream"]}"/>
      <circle cx="608" cy="254" r="7" fill="{pal["shadow"]}"/>
      <circle cx="608" cy="314" r="7" fill="{pal["shadow"]}"/>
      <circle cx="578" cy="284" r="7" fill="{pal["shadow"]}"/>
      <circle cx="638" cy="284" r="7" fill="{pal["shadow"]}"/>
    ''')


def _s114_04(pal: dict) -> str:
    """Remaking Toy Story 2: small abandoned video box pivoting boldly up into grand cinema arch."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Small abandoned video tape box sloping dim left -->
      <g opacity="0.54">
        <rect x="96" y="246" width="138" height="92" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="118" y="274" width="94" height="32" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Bold pivoting U-turn upward curve -->
      <path d="M 248 292 C 362 292 318 164 434 164" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="452,164 424,146 424,182" fill="{pal["accent"]}"/>
      <!-- Grand glowing widescreen cinema arch right -->
      {halo(586, 206, 128, pal["accent"], 0.44, 0.16)}
      <rect x="466" y="102" width="240" height="172" rx="16" fill="{pal["cream"]}"/>
      <rect x="488" y="124" width="196" height="128" rx="8" fill="{pal["shadow"]}"/>
      {star4(586, 188, 34, pal["accent"])}
      <line x1="454" y1="296" x2="718" y2="296" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
    ''')


def _s114_05(pal: dict) -> str:
    """Show unfinished work: studio easel displaying half-wireframe, half-glowing painting with warm rings."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Easel wooden legs -->
      <line x1="342" y1="294" x2="296" y2="376" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="458" y1="294" x2="504" y2="376" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="400" y1="106" x2="400" y2="376" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Supportive concentric peer feedback ripples -->
      <circle cx="400" cy="196" r="176" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 10" opacity="0.34"/>
      <circle cx="400" cy="196" r="144" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 8" opacity="0.28"/>
      <!-- Half-finished canvas -->
      <rect x="256" y="96" width="288" height="202" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Left half: rough wireframe sketch -->
      <circle cx="348" cy="196" r="46" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <line x1="286" y1="146" x2="394" y2="246" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 5"/>
      <!-- Right half: luminous polished color emerging -->
      <path d="M 400 102 L 538 102 L 538 292 L 400 292 Z" fill="{pal["accent"]}" opacity="0.24"/>
      <circle cx="446" cy="196" r="46" fill="{pal["accent"]}"/>
      {star4(446, 196, 20, pal["cream"])}
    ''')


def _s114_06(pal: dict) -> str:
    """Anyone can pull the cord: smallest figure pulls overhead line to halt a cracked box."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Overhead safety pull cord -->
      <line x1="88" y1="92" x2="712" y2="92" stroke="{pal["cream"]}" stroke-width="5" opacity="0.68"/>
      <line x1="564" y1="92" x2="564" y2="196" stroke="{pal["accent"]}" stroke-width="6"/>
      <circle cx="564" cy="202" r="14" fill="{pal["accent"]}"/>
      <!-- Conveyor belt line -->
      <rect x="78" y="316" width="644" height="26" rx="13" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {"".join(f'<circle cx="{x}" cy="329" r="6" fill="{pal["muted"]}"/>' for x in range(118, 700, 62))}
      <!-- Smooth intact boxes rolling left -->
      <rect x="132" y="244" width="68" height="68" rx="8" fill="{pal["cream"]}"/>
      <rect x="244" y="244" width="68" height="68" rx="8" fill="{pal["cream"]}"/>
      <!-- Defective cracked box halted right inside warning ring -->
      {halo(406, 272, 62, pal["accent"], 0.52, 0.18)}
      <rect x="372" y="240" width="68" height="68" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4" transform="rotate(-6 406 274)"/>
      <polyline points="392,248 408,268 398,282 414,302" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Smallest figure bravely pulling the cord -->
      {figure(622, 238, pal["cream"], 0.64)}
    ''')


def _s114_07(pal: dict) -> str:
    """Protect the new: fragile glowing sprout safely sheltered under glass dome from harsh gears."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Harsh giant corporate gears turning safely outside -->
      <g opacity="0.45">
        {gear(142, 214, 78, 60, 10, pal["muted"], pal["bg_dark"])}
        {gear(666, 236, 72, 54, 9, pal["muted"], pal["bg_dark"])}
        {gear(198, 102, 38, 28, 7, pal["muted"], pal["bg_dark"])}
      </g>
      <!-- Protective transparent dome shielding delicate seedling -->
      {halo(400, 268, 128, pal["accent"], 0.38, 0.14)}
      <path d="M 278 376 L 278 214 A 122 122 0 0 1 522 214 L 522 376 Z" fill="{pal["cream"]}" fill-opacity="0.09" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="78" r="11" fill="{pal["cream"]}"/>
      <!-- Fragile glowing young sprout inside -->
      <ellipse cx="400" cy="356" rx="58" ry="14" fill="{pal["shadow"]}"/>
      <path d="M 400 356 Q 396 274 400 218" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 400 282 Q 348 258 342 214 Q 388 228 400 282 Z" fill="{pal["accent"]}"/>
      <path d="M 400 256 Q 452 232 458 188 Q 412 204 400 256 Z" fill="{pal["cream"]}"/>
      <circle cx="400" cy="202" r="16" fill="{pal["accent"]}"/>
      {star4(400, 152, 16, pal["accent"])}
    ''')


SCENES_BY_BOOK = {
    66: [
        _s066_01, _s066_02, _s066_03, _s066_04,
        _s066_05, _s066_06, _s066_07, _s066_08,
    ],
    75: [
        _s075_01, _s075_02, _s075_03, _s075_04, _s075_05,
        _s075_06, _s075_07, _s075_08, _s075_09,
    ],
    87: [
        _s087_01, _s087_02, _s087_03, _s087_04, _s087_05, _s087_06,
        _s087_07, _s087_08, _s087_09, _s087_10, _s087_11, _s087_12,
    ],
    95: [
        _s095_01, _s095_02, _s095_03, _s095_04,
        _s095_05, _s095_06, _s095_07,
    ],
    105: [
        _s105_01, _s105_02, _s105_03, _s105_04,
        _s105_05, _s105_06, _s105_07,
    ],
    114: [
        _s114_01, _s114_02, _s114_03, _s114_04,
        _s114_05, _s114_06, _s114_07,
    ],
}
