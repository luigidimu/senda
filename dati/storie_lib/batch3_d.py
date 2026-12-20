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
# Book 7: Il principio della piramide (Barbara Minto) — 7 scenes
# ---------------------------------------------------------------------------

def _s007_01(pal: dict) -> str:
    """Parti dalla conclusione: mystery spiral vs inverted golden pyramid."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Mystery report burying answer at bottom -->
      <g opacity="0.68">
        <rect x="118" y="88" width="164" height="236" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="142" y1="120" x2="258" y2="120" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="142" y1="146" x2="244" y2="146" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="142" y1="172" x2="256" y2="172" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="142" y1="198" x2="232" y2="198" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="142" y1="224" x2="252" y2="224" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Winding downward detour path -->
        <path d="M 200 112 C 130 144 270 184 152 224 C 128 238 164 268 200 282"
              fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.45"/>
        <!-- Tiny dimmed conclusion dot buried at bottom -->
        <circle cx="200" cy="292" r="14" fill="{pal["bg_mid"]}" stroke="{pal["accent_soft"]}" stroke-width="2.5"/>
        <circle cx="200" cy="292" r="5" fill="{pal["accent_soft"]}"/>
      </g>
      <!-- RIGHT: Pyramid with radiant conclusion right at the apex -->
      {halo(600, 124, 96, pal["accent"], 0.42, 0.16)}
      <!-- Supporting base tier -->
      <rect x="466" y="294" width="76" height="44" rx="7" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <rect x="562" y="294" width="76" height="44" rx="7" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <rect x="658" y="294" width="76" height="44" rx="7" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <!-- Mid tier -->
      <rect x="502" y="214" width="84" height="46" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="614" y="214" width="84" height="46" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Connector lines -->
      <line x1="600" y1="164" x2="544" y2="214" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>
      <line x1="600" y1="164" x2="656" y2="214" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>
      <line x1="544" y1="260" x2="504" y2="294" stroke="{pal["soft"]}" stroke-width="2" opacity="0.6"/>
      <line x1="544" y1="260" x2="600" y2="294" stroke="{pal["soft"]}" stroke-width="2" opacity="0.6"/>
      <line x1="656" y1="260" x2="600" y2="294" stroke="{pal["soft"]}" stroke-width="2" opacity="0.6"/>
      <line x1="656" y1="260" x2="696" y2="294" stroke="{pal["soft"]}" stroke-width="2" opacity="0.6"/>
      <!-- Glowing apex conclusion card -->
      <rect x="530" y="92" width="140" height="72" rx="12" fill="{pal["accent"]}"/>
      <rect x="554" y="116" width="92" height="10" rx="5" fill="{pal["cream"]}"/>
      <rect x="568" y="136" width="64" height="8" rx="4" fill="{pal["cream"]}" opacity="0.72"/>
      {star4(686, 86, 12, pal["cream"])}
    ''')


def _s007_02(pal: dict) -> str:
    """Ogni livello riassume quello sotto: 12 chaotic tiles summarized into one crisp bar."""
    tiles = []
    xs = [122, 224, 326, 428, 530, 632]
    ys = [258, 320]
    for r, y in enumerate(ys):
        for c, x in enumerate(xs):
            fill = pal["accent_soft"] if (r == 0 and c in (1, 4)) else pal["shadow"]
            stroke = pal["muted"] if not (r == 0 and c == 5) else pal["soft"]
            tiles.append(
                f'<rect x="{x}" y="{y}" width="80" height="44" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            )
            if r == 1 and c == 5:
                # Tiny coffee cup detail representing irrelevant noise
                tiles.append(
                    f'<rect x="{x + 28}" y="{y + 13}" width="20" height="18" rx="3" fill="{pal["muted"]}" opacity="0.8"/>'
                    f'<path d="M {x + 48} {y + 16} Q {x + 56} {y + 16} {x + 56} {y + 22} Q {x + 56} {y + 28} {x + 48} {y + 28}" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>'
                )
            else:
                tiles.append(
                    f'<line x1="{x + 14}" y1="{y + 22}" x2="{x + 62}" y2="{y + 22}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.38"/>'
                )
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      {halo(400, 128, 126, pal["accent"], 0.35, 0.14)}
      <!-- Bracket / funnel gathering all 12 items -->
      <path d="M 140 242 Q 140 204 220 204 L 372 204 Q 400 204 400 180 Q 400 204 428 204 L 580 204 Q 660 204 660 242"
            fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.82"/>
      <!-- Clean top synthesis headline card -->
      <rect x="172" y="84" width="456" height="86" rx="14" fill="{pal["cream"]}"/>
      <!-- Up arrow icon (revenue up) -->
      <g transform="translate(226, 127)">
        <circle cx="0" cy="0" r="24" fill="{pal["bg_mid"]}"/>
        <polyline points="-10,6 0,-8 10,6" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <line x1="0" y1="-6" x2="0" y2="11" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      </g>
      <rect x="272" y="114" width="166" height="12" rx="6" fill="{pal["bg_dark"]}"/>
      <rect x="272" y="136" width="112" height="9" rx="4.5" fill="{pal["muted"]}"/>
      <!-- Two compressed cost bar pills -->
      <rect x="492" y="106" width="40" height="44" rx="6" fill="{pal["accent"]}"/>
      <rect x="546" y="118" width="40" height="32" rx="6" fill="{pal["accent_soft"]}"/>
      <line x1="484" y1="100" x2="594" y2="100" stroke="{pal["bg_dark"]}" stroke-width="3" stroke-linecap="round" opacity="0.5"/>
      <!-- Scattered 12-tile noise grid below -->
      {"".join(tiles)}
    ''')


def _s007_03(pal: dict) -> str:
    """Raggruppa in pochi punti: 11 scattered strips -> 3 crisp pillar cards."""
    strips = "".join(
        f'<rect x="92" y="{78 + i * 27}" width="{168 if i % 2 == 0 else 138}" height="15" rx="4" '
        f'fill="{pal["muted"]}" opacity="{0.62 - i * 0.03:.2f}"/>'
        for i in range(11)
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Left: 11 ungrouped thin strips -->
      <rect x="74" y="64" width="208" height="314" rx="12" fill="{pal["shadow"]}" opacity="0.55" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 6"/>
      {strips}
      <!-- Conversion chevron arrow -->
      <line x1="306" y1="220" x2="366" y2="220" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="384,220 356,204 356,236" fill="{pal["accent"]}"/>
      <!-- Right: 3 clear grouped pillar blocks under one golden roof bar -->
      {halo(572, 134, 138, pal["accent"], 0.32, 0.12)}
      <rect x="408" y="96" width="328" height="22" rx="7" fill="{pal["accent"]}"/>
      <!-- Connectors from roof to 3 groups -->
      <line x1="464" y1="118" x2="464" y2="152" stroke="{pal["cream"]}" stroke-width="3" opacity="0.7"/>
      <line x1="572" y1="118" x2="572" y2="152" stroke="{pal["cream"]}" stroke-width="3" opacity="0.7"/>
      <line x1="680" y1="118" x2="680" y2="152" stroke="{pal["cream"]}" stroke-width="3" opacity="0.7"/>
      <!-- Group 1: Supplier / truck -->
      <rect x="412" y="152" width="96" height="184" rx="12" fill="{pal["cream"]}"/>
      <rect x="434" y="182" width="40" height="26" rx="4" fill="{pal["bg_mid"]}"/>
      <rect x="474" y="190" width="16" height="18" rx="3" fill="{pal["accent"]}"/>
      <circle cx="446" cy="212" r="6" fill="{pal["bg_dark"]}"/>
      <circle cx="480" cy="212" r="6" fill="{pal["bg_dark"]}"/>
      <rect x="428" y="246" width="64" height="8" rx="4" fill="{pal["bg_dark"]}" opacity="0.5"/>
      <rect x="428" y="268" width="54" height="8" rx="4" fill="{pal["muted"]}"/>
      <rect x="428" y="290" width="60" height="8" rx="4" fill="{pal["muted"]}"/>
      <!-- Group 2: Spec / blueprint -->
      <rect x="524" y="152" width="96" height="184" rx="12" fill="{pal["cream"]}"/>
      <rect x="548" y="176" width="48" height="40" rx="5" fill="{pal["bg_mid"]}"/>
      <polyline points="558,200 568,188 576,196 588,184" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
      <rect x="540" y="246" width="64" height="8" rx="4" fill="{pal["bg_dark"]}" opacity="0.5"/>
      <rect x="540" y="268" width="50" height="8" rx="4" fill="{pal["muted"]}"/>
      <rect x="540" y="290" width="62" height="8" rx="4" fill="{pal["muted"]}"/>
      <!-- Group 3: Calendar / unexpected leave -->
      <rect x="636" y="152" width="96" height="184" rx="12" fill="{pal["cream"]}"/>
      <rect x="660" y="178" width="48" height="38" rx="5" fill="{pal["bg_mid"]}"/>
      <rect x="660" y="178" width="48" height="12" rx="3" fill="{pal["accent"]}"/>
      <circle cx="674" cy="202" r="3.5" fill="{pal["cream"]}"/>
      <circle cx="688" cy="202" r="3.5" fill="{pal["cream"]}"/>
      <circle cx="698" cy="202" r="3.5" fill="{pal["accent"]}"/>
      <rect x="652" y="246" width="64" height="8" rx="4" fill="{pal["bg_dark"]}" opacity="0.5"/>
      <rect x="652" y="268" width="56" height="8" rx="4" fill="{pal["muted"]}"/>
      <rect x="652" y="290" width="48" height="8" rx="4" fill="{pal["muted"]}"/>
    ''')


def _s007_04(pal: dict) -> str:
    """Gruppi senza sovrapposizioni né buchi (MECE): messy overlapping Venn vs crisp full pie."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Messy overlapping circles + gap hole -->
      <g opacity="0.78">
        <circle cx="174" cy="196" r="76" fill="{pal["muted"]}" fill-opacity="0.32" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="240" cy="196" r="76" fill="{pal["accent_soft"]}" fill-opacity="0.36" stroke="{pal["accent_soft"]}" stroke-width="3.5"/>
        <!-- Highlighted double-counted overlap sliver -->
        <ellipse cx="207" cy="196" rx="22" ry="62" fill="{pal["accent"]}" opacity="0.55"/>
        <!-- Missing gap circle beside them -->
        <circle cx="192" cy="316" r="28" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.5"/>
        <line x1="258" y1="316" x2="298" y2="316" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.4"/>
      </g>
      <!-- RIGHT: MECE crisp 4-quadrant circle fitting flush with zero overlap or gap -->
      {halo(600, 214, 134, pal["accent"], 0.4, 0.14)}
      <path d="M 596 210 L 596 100 A 110 110 0 0 0 486 210 Z" fill="{pal["cream"]}"/>
      <path d="M 604 210 L 714 210 A 110 110 0 0 0 604 100 Z" fill="{pal["accent"]}"/>
      <path d="M 596 218 L 486 218 A 110 110 0 0 0 596 328 Z" fill="{pal["soft"]}"/>
      <path d="M 604 218 L 604 328 A 110 110 0 0 0 714 218 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Center badge locking all four cleanly -->
      {checkmark(600, 214, 24, pal["bg_dark"], pal["accent"])}
    ''')


def _s007_05(pal: dict) -> str:
    """Introduzione: situazione, complicazione, domanda (3 stepped visual beats)."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle faded 5-paragraph wall left background -->
      <g opacity="0.22">
        <rect x="64" y="88" width="128" height="224" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <line x1="82" y1="120" x2="174" y2="120" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="82" y1="150" x2="174" y2="150" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="82" y1="180" x2="174" y2="180" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="82" y1="210" x2="174" y2="210" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="82" y1="240" x2="174" y2="240" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Three rising SCQ story cards -->
      <!-- 1. Situation: calm flat steady line -->
      <rect x="136" y="198" width="166" height="122" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="168" y1="264" x2="270" y2="264" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="174" cy="264" r="7" fill="{pal["cream"]}"/>
      <circle cx="264" cy="264" r="7" fill="{pal["cream"]}"/>
      <circle cx="219" cy="226" r="10" fill="{pal["soft"]}"/>
      <!-- Arrow 1 -> 2 -->
      <line x1="308" y1="248" x2="334" y2="226" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- 2. Complication: diverging sales drop & cost rise -->
      <rect x="336" y="142" width="174" height="132" rx="14" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <polyline points="366,232 414,202 478,166" fill="none" stroke="{pal["accent"]}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="366,182 414,212 478,244" fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.72"/>
      <circle cx="478" cy="166" r="7" fill="{pal["accent"]}"/>
      <circle cx="478" cy="244" r="6" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Arrow 2 -> 3 -->
      <line x1="516" y1="196" x2="544" y2="174" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- 3. Question: radiant circular question orb -->
      {halo(632, 168, 96, pal["accent"], 0.45, 0.18)}
      <circle cx="632" cy="168" r="70" fill="{pal["accent"]}"/>
      <path d="M 608 148 A 24 24 0 1 1 644 170 C 636 177 632 184 632 192"
            fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="632" cy="212" r="6.5" fill="{pal["cream"]}"/>
      <!-- Ground reflection dots -->
      <circle cx="219" cy="348" r="6" fill="{pal["muted"]}"/>
      <circle cx="423" cy="348" r="6" fill="{pal["accent_soft"]}"/>
      <circle cx="632" cy="348" r="8" fill="{pal["accent"]}"/>
    ''')


def _s007_06(pal: dict) -> str:
    """Sotto il titolo, frasi che dicono qualcosa: open report spread with mute labels vs action headers."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Soft shadow behind open spread -->
      <rect x="98" y="88" width="604" height="264" rx="14" fill="{pal["shadow"]}" opacity="0.65"/>
      <!-- Left page: dim mute labels -->
      <rect x="110" y="76" width="286" height="264" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="142" y="114" width="76" height="16" rx="6" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="142" y="144" width="218" height="32" rx="6" fill="{pal["shadow"]}"/>
      <rect x="142" y="198" width="76" height="16" rx="6" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="142" y="228" width="218" height="32" rx="6" fill="{pal["shadow"]}"/>
      <rect x="142" y="282" width="76" height="16" rx="6" fill="{pal["muted"]}" opacity="0.55"/>
      <!-- Center book spine -->
      <line x1="400" y1="74" x2="400" y2="342" stroke="{pal["shadow"]}" stroke-width="8"/>
      <!-- Right page: crisp action headers with mini insight icons -->
      {halo(552, 206, 152, pal["accent"], 0.28, 0.1)}
      <rect x="404" y="76" width="286" height="264" rx="10" fill="{pal["cream"]}"/>
      <!-- Row 1: Action bar + rising pie half -->
      <rect x="432" y="110" width="230" height="52" rx="9" fill="{pal["accent"]}"/>
      <circle cx="462" cy="136" r="14" fill="{pal["cream"]}"/>
      <path d="M 462 136 L 462 122 A 14 14 0 0 1 476 136 Z" fill="{pal["bg_dark"]}"/>
      <rect x="488" y="126" width="146" height="8" rx="4" fill="{pal["cream"]}"/>
      <rect x="488" y="140" width="106" height="6" rx="3" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Row 2: Action bar + mini bar chart -->
      <rect x="432" y="180" width="230" height="52" rx="9" fill="{pal["bg_mid"]}"/>
      <rect x="448" y="206" width="8" height="14" rx="2" fill="{pal["cream"]}"/>
      <rect x="460" y="198" width="8" height="22" rx="2" fill="{pal["cream"]}"/>
      <rect x="472" y="192" width="8" height="28" rx="2" fill="{pal["accent"]}"/>
      <rect x="494" y="196" width="140" height="8" rx="4" fill="{pal["cream"]}"/>
      <rect x="494" y="210" width="112" height="6" rx="3" fill="{pal["soft"]}"/>
      <!-- Row 3: Action bar + check -->
      <rect x="432" y="250" width="230" height="52" rx="9" fill="{pal["shadow"]}"/>
      {checkmark(462, 276, 13, pal["accent"], pal["cream"])}
      <rect x="488" y="266" width="146" height="8" rx="4" fill="{pal["cream"]}"/>
      <rect x="488" y="280" width="96" height="6" rx="3" fill="{pal["muted"]}"/>
    ''')


def _s007_07(pal: dict) -> str:
    """Scegli logica deduttiva o induttiva, non mischiarle."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Deductive vertical chain (Premise -> Premise -> Conclusion) -->
      {halo(204, 306, 68, pal["accent"], 0.42, 0.16)}
      <rect x="116" y="74" width="176" height="56" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="142" y="96" width="124" height="10" rx="5" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Link arrow down -->
      <line x1="204" y1="130" x2="204" y2="162" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <polygon points="204,168 195,154 213,154" fill="{pal["cream"]}"/>
      <rect x="116" y="170" width="176" height="56" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="142" y="192" width="124" height="10" rx="5" fill="{pal["cream"]}"/>
      <!-- Link arrow down to conclusion -->
      <line x1="204" y1="226" x2="204" y2="262" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="204,270 194,254 214,254" fill="{pal["accent"]}"/>
      <rect x="104" y="272" width="200" height="68" rx="12" fill="{pal["accent"]}"/>
      <rect x="134" y="300" width="140" height="12" rx="6" fill="{pal["cream"]}"/>
      <!-- RIGHT: Inductive parallel pillars lifting one shared conclusion beam -->
      {halo(596, 114, 78, pal["accent"], 0.42, 0.16)}
      <rect x="466" y="78" width="260" height="66" rx="12" fill="{pal["accent"]}"/>
      <rect x="514" y="105" width="164" height="12" rx="6" fill="{pal["cream"]}"/>
      <!-- Three parallel upward arrows -->
      <line x1="504" y1="210" x2="504" y2="156" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <polygon points="504,148 494,164 514,164" fill="{pal["cream"]}"/>
      <line x1="596" y1="210" x2="596" y2="156" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <polygon points="596,148 586,164 606,164" fill="{pal["cream"]}"/>
      <line x1="688" y1="210" x2="688" y2="156" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <polygon points="688,148 678,164 698,164" fill="{pal["cream"]}"/>
      <!-- Three equal parallel reason cards -->
      <rect x="468" y="216" width="72" height="124" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="504" cy="258" r="13" fill="{pal["cream"]}"/>
      <rect x="484" y="290" width="40" height="7" rx="3.5" fill="{pal["muted"]}"/>
      <rect x="560" y="216" width="72" height="124" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="596" cy="258" r="13" fill="{pal["cream"]}"/>
      <rect x="576" y="290" width="40" height="7" rx="3.5" fill="{pal["muted"]}"/>
      <rect x="652" y="216" width="72" height="124" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="688" cy="258" r="13" fill="{pal["cream"]}"/>
      <rect x="668" y="290" width="40" height="7" rx="3.5" fill="{pal["muted"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 163: Storyworthy (Matthew Dicks) — 7 scenes
# ---------------------------------------------------------------------------

def _s163_01(pal: dict) -> str:
    """I compiti per la vita: nightly log grid turning into a glowing mine of story gems."""
    cells = []
    for r in range(5):
        for c in range(4):
            x = 188 + c * 92
            y = 122 + r * 44
            is_today = (r == 2 and c == 2)
            fill = pal["accent"] if is_today else (pal["bg_mid"] if (r * 4 + c) < 10 else pal["shadow"])
            stroke = pal["cream"] if is_today else pal["muted"]
            cells.append(f'<rect x="{x}" y="{y}" width="78" height="32" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{"3" if is_today else "1.8"}"/>')
            if is_today:
                cells.append(f'<line x1="{x + 14}" y1="{y + 16}" x2="{x + 62}" y2="{y + 16}" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>')
            elif (r * 4 + c) < 10:
                cells.append(f'<line x1="{x + 14}" y1="{y + 16}" x2="{x + 50}" y2="{y + 16}" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.45"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Warm desk lamp glow from top left -->
      <polygon points="108,58 214,58 580,376 112,376" fill="{pal["accent"]}" opacity="0.08"/>
      <!-- Open notebook frame -->
      <rect x="156" y="88" width="488" height="270" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="188" y="100" width="424" height="10" rx="5" fill="{pal["soft"]}" opacity="0.5"/>
      {halo(411, 226, 98, pal["accent"], 0.42, 0.16)}
      {"".join(cells)}
      <!-- Glowing fountain pen landing on tonight's highlighted entry -->
      <g transform="translate(450, 224) rotate(-32)">
        <polygon points="0,0 26,-11 26,11" fill="{pal["cream"]}"/>
        <rect x="26" y="-11" width="128" height="22" rx="4" fill="{pal["accent"]}"/>
        <rect x="154" y="-11" width="20" height="22" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Twinkling story stars harvested above the log -->
      {star4(668, 96, 16, pal["accent"])}
      {star4(706, 140, 10, pal["cream"])}
      {star4(114, 134, 12, pal["accent"])}
    ''')


def _s163_02(pal: dict) -> str:
    """I cinque secondi: before silhouette -> radiant 5-second turning point dial -> after silhouette."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: 'before' muted figure -->
      {figure(168, 178, pal["muted"], 0.88, 0.72)}
      <!-- Connecting timeline beam -->
      <line x1="214" y1="242" x2="314" y2="242" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="6 8"/>
      <!-- Center: radiant 5-second transformation stopwatch dial -->
      {halo(400, 212, 138, pal["accent"], 0.48, 0.18)}
      <rect x="382" y="96" width="36" height="18" rx="5" fill="{pal["cream"]}"/>
      <circle cx="400" cy="212" r="88" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="400" cy="212" r="70" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-dasharray="48 400" stroke-linecap="round"/>
      <!-- 5 crisp clock tick marks around dial -->
      <line x1="400" y1="138" x2="400" y2="154" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="454" y1="168" x2="442" y2="178" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="468" y1="212" x2="452" y2="212" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="400" y1="286" x2="400" y2="270" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="332" y1="212" x2="348" y2="212" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Clock hand snapping to transformation star -->
      <line x1="400" y1="212" x2="438" y2="164" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      {star4(400, 212, 22, pal["accent"])}
      <circle cx="400" cy="212" r="7" fill="{pal["cream"]}"/>
      <!-- Radiant forward line -->
      <line x1="494" y1="242" x2="584" y2="242" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Right: 'after' elevated luminous figure -->
      {figure(632, 162, pal["cream"], 0.94, 1.0)}
      {star4(632, 108, 14, pal["accent"])}
    ''')


def _s163_03(pal: dict) -> str:
    """Partire dalla fine: glowing destination flag right, golden arc leaping back to farthest opposite start."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Distant stylized hills -->
      <path d="M 0 366 Q 190 258 400 330 Q 610 242 800 318 L 800 366 Z" fill="{pal["shadow"]}" opacity="0.58"/>
      <!-- Glowing sweeping arc from the KNOWN END back to the FARTHEST START -->
      <path d="M 656 170 Q 400 44 152 196" fill="none" stroke="{pal["accent"]}" stroke-width="5.5" stroke-dasharray="10 8" stroke-linecap="round"/>
      <polygon points="140,204 166,204 156,180" fill="{pal["accent"]}"/>
      <!-- Forward grounded journey path -->
      <path d="M 134 328 Q 280 280 412 316 Q 530 348 656 268" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.55"/>
      <!-- LEFT: Start marker (farthest opposite: closed lock badge) -->
      {halo(134, 266, 64, pal["soft"], 0.35, 0.14)}
      <circle cx="134" cy="266" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="119" y="262" width="30" height="24" rx="5" fill="{pal["cream"]}"/>
      <path d="M 124 262 L 124 252 A 10 10 0 0 1 144 252 L 144 262" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="134" y1="300" x2="134" y2="366" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- RIGHT: Destination flag (the ending known first) -->
      {halo(656, 206, 98, pal["accent"], 0.45, 0.18)}
      <line x1="656" y1="132" x2="656" y2="366" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="656,134 742,168 656,202" fill="{pal["accent"]}"/>
      {star4(688, 168, 14, pal["cream"])}
    ''')


def _s163_04(pal: dict) -> str:
    """La rapina: nocturnal diner counter and glowing turning-point spotlight breaking the dark night."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Night rain streaks faded on left -->
      <g opacity="0.24">
        <line x1="94" y1="68" x2="72" y2="148" stroke="{pal["cream"]}" stroke-width="2" stroke-linecap="round"/>
        <line x1="158" y1="92" x2="136" y2="172" stroke="{pal["cream"]}" stroke-width="2" stroke-linecap="round"/>
        <line x1="234" y1="62" x2="212" y2="142" stroke="{pal["cream"]}" stroke-width="2" stroke-linecap="round"/>
        <line x1="646" y1="84" x2="624" y2="164" stroke="{pal["cream"]}" stroke-width="2" stroke-linecap="round"/>
        <line x1="712" y1="108" x2="690" y2="188" stroke="{pal["cream"]}" stroke-width="2" stroke-linecap="round"/>
      </g>
      <!-- Diner window frame / architectural box -->
      <rect x="134" y="122" width="532" height="248" rx="14" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="3"/>
      <rect x="158" y="146" width="484" height="118" rx="8" fill="{pal["bg_dark"]}" opacity="0.88"/>
      <!-- Dramatic warm spotlight cone breaking through center window -->
      <polygon points="348,146 452,146 534,370 266,370" fill="{pal["accent"]}" opacity="0.18"/>
      <!-- Hanging diner lamps -->
      <line x1="244" y1="122" x2="244" y2="162" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <path d="M 222 174 A 22 14 0 0 1 266 174 Z" fill="{pal["muted"]}"/>
      <line x1="556" y1="122" x2="556" y2="162" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <path d="M 534 174 A 22 14 0 0 1 578 174 Z" fill="{pal["muted"]}"/>
      <!-- Counter desk -->
      <rect x="134" y="286" width="532" height="18" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Center glowing turning-point frame/heart-star emerging -->
      {halo(400, 212, 74, pal["accent"], 0.48, 0.22)}
      <circle cx="400" cy="212" r="36" fill="{pal["accent"]}"/>
      {star4(400, 212, 22, pal["cream"])}
      <!-- Counter stools -->
      <rect x="234" y="328" width="48" height="10" rx="5" fill="{pal["muted"]}"/>
      <rect x="252" y="338" width="12" height="32" fill="{pal["bg_mid"]}"/>
      <rect x="518" y="328" width="48" height="10" rx="5" fill="{pal["muted"]}"/>
      <rect x="536" y="338" width="12" height="32" fill="{pal["bg_mid"]}"/>
    ''')


def _s163_05(pal: dict) -> str:
    """Portare il pubblico nella scena: cinema viewfinder POV from inside a parked car at night."""
    return wrap_svg(f'''
      <!-- Distant parking lot night lamps glowing outside -->
      <rect x="0" y="0" width="800" height="450" fill="{pal["bg_dark"]}"/>
      {halo(224, 152, 62, pal["accent_soft"], 0.22, 0.14)}
      <line x1="224" y1="152" x2="224" y2="262" stroke="{pal["muted"]}" stroke-width="5"/>
      <circle cx="224" cy="152" r="8" fill="{pal["cream"]}"/>
      {halo(576, 146, 72, pal["accent"], 0.28, 0.16)}
      <line x1="576" y1="146" x2="576" y2="262" stroke="{pal["muted"]}" stroke-width="5"/>
      <circle cx="576" cy="146" r="9" fill="{pal["accent"]}"/>
      <!-- Rain-wet asphalt reflection horizon -->
      <rect x="0" y="246" width="800" height="204" fill="{pal["shadow"]}"/>
      <ellipse cx="224" cy="276" rx="54" ry="8" fill="{pal["cream"]}" opacity="0.16"/>
      <ellipse cx="576" cy="278" rx="68" ry="10" fill="{pal["accent"]}" opacity="0.26"/>
      <!-- Car interior windshield pillars & roof -->
      <path d="M 0 0 L 800 0 L 800 94 Q 400 58 0 94 Z" fill="{pal["shadow"]}"/>
      <polygon points="0,78 134,88 76,340 0,340" fill="{pal["shadow"]}"/>
      <polygon points="800,78 666,88 724,340 800,340" fill="{pal["shadow"]}"/>
      <!-- Rearview mirror -->
      <line x1="400" y1="68" x2="400" y2="108" stroke="{pal["muted"]}" stroke-width="5"/>
      <rect x="342" y="106" width="116" height="32" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Dashboard silhouette -->
      <path d="M 0 326 Q 400 296 800 326 L 800 450 L 0 450 Z" fill="{pal["bg_dark"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <!-- Steering wheel arc on left -->
      <circle cx="268" cy="396" r="92" fill="none" stroke="{pal["cream"]}" stroke-width="16" opacity="0.88"/>
      <line x1="268" y1="396" x2="188" y2="396" stroke="{pal["cream"]}" stroke-width="12"/>
      <line x1="268" y1="396" x2="348" y2="396" stroke="{pal["cream"]}" stroke-width="12"/>
      <circle cx="268" cy="396" r="24" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Glowing dashboard clock (20 minutes elapsed) -->
      {halo(464, 344, 34, pal["accent"], 0.45, 0.2)}
      <circle cx="464" cy="344" r="22" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="464" y1="344" x2="464" y2="332" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="464" y1="344" x2="474" y2="352" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Cinema viewfinder corner brackets framing the scene -->
      <path d="M 76 92 L 76 64 L 108 64" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      <path d="M 724 92 L 724 64 L 692 64" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      <path d="M 76 358 L 76 386 L 108 386" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      <path d="M 724 358 L 724 386 L 692 386" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
    ''')


def _s163_06(pal: dict) -> str:
    """La posta in gioco: tightrope walker balancing over a dark chasm holding a glowing orb."""
    return wrap_svg(f'''
      <!-- Deep chasm canyon shadows -->
      <polygon points="0,164 186,164 164,450 0,450" fill="{pal["shadow"]}"/>
      <polygon points="800,164 614,164 636,450 800,450" fill="{pal["shadow"]}"/>
      <!-- Tension wire stretched taut across chasm -->
      <line x1="176" y1="226" x2="624" y2="226" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="176" y1="226" x2="400" y2="238" stroke="{pal["accent"]}" stroke-width="2" opacity="0.55"/>
      <line x1="624" y1="226" x2="400" y2="238" stroke="{pal["accent"]}" stroke-width="2" opacity="0.55"/>
      <!-- Faint concentric tension ripples rising from the drop -->
      <ellipse cx="400" cy="378" rx="134" ry="20" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.38"/>
      <ellipse cx="400" cy="378" rx="76" ry="12" fill="{pal["accent"]}" opacity="0.12"/>
      <!-- Balancing tightrope figure -->
      <g transform="translate(400, 114)">
        {halo(0, -18, 62, pal["accent"], 0.42, 0.16)}
        <!-- Glowing golden balancing pole / stakes -->
        <line x1="-116" y1="44" x2="116" y2="20" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="-118" cy="44" r="10" fill="{pal["cream"]}"/>
        <circle cx="118" cy="20" r="14" fill="{pal["accent"]}"/>
        <!-- Minimalist figure torso & head -->
        <circle cx="0" cy="-2" r="18" fill="{pal["cream"]}"/>
        <rect x="-18" y="20" width="36" height="54" rx="14" fill="{pal["cream"]}"/>
        <line x1="-8" y1="74" x2="-12" y2="112" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <line x1="8" y1="74" x2="14" y2="112" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
      </g>
      <!-- Goal flag glowing on right cliff -->
      <line x1="664" y1="108" x2="664" y2="164" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="664,108 712,126 664,144" fill="{pal["accent"]}"/>
    ''')


def _s163_07(pal: dict) -> str:
    """Rallentare nel momento giusto: dramatic architectural hourglass with frozen golden droplet."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- Top & bottom hourglass caps -->
      <rect x="272" y="64" width="256" height="18" rx="9" fill="{pal["cream"]}"/>
      <rect x="272" y="368" width="256" height="18" rx="9" fill="{pal["cream"]}"/>
      <!-- Glass silhouette outline -->
      <path d="M 300 82 C 300 174 374 198 388 225 C 374 252 300 276 300 368 L 500 368 C 500 276 426 252 412 225 C 426 198 500 174 500 82 Z"
            fill="{pal["shadow"]}" fill-opacity="0.7" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Upper sand mass (fast) -->
      <path d="M 318 118 Q 400 144 482 118 C 474 166 426 194 400 212 C 374 194 326 166 318 118 Z"
            fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Lower calm pool -->
      <path d="M 326 364 Q 400 306 474 364 Z" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Slowed dramatic glowing golden droplet suspended in the neck -->
      {halo(400, 232, 92, pal["accent"], 0.48, 0.2)}
      <circle cx="400" cy="232" r="14" fill="{pal["accent"]}"/>
      <circle cx="400" cy="266" r="8" fill="{pal["accent_soft"]}"/>
      <circle cx="400" cy="296" r="5" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Side frame-by-frame timeline tick marks indicating slow motion -->
      <g opacity="0.68">
        <line x1="168" y1="225" x2="294" y2="225" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="4 6"/>
        <line x1="506" y1="225" x2="632" y2="225" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="4 6"/>
        <rect x="128" y="206" width="8" height="38" rx="4" fill="{pal["accent"]}"/>
        <rect x="150" y="212" width="8" height="26" rx="4" fill="{pal["cream"]}"/>
        <rect x="642" y="212" width="8" height="26" rx="4" fill="{pal["cream"]}"/>
        <rect x="664" y="206" width="8" height="38" rx="4" fill="{pal["accent"]}"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 29: Building a StoryBrand (Donald Miller) — 7 scenes
# ---------------------------------------------------------------------------

def _s029_01(pal: dict) -> str:
    """Il cliente è l'eroe: spotlight hero on pedestal with wise smaller guide offering lantern."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Heroic vertical spotlight cone -->
      <polygon points="312,0 532,0 604,372 240,372" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Raised pedestal for the Hero (customer) -->
      <rect x="336" y="330" width="172" height="42" rx="8" fill="{pal["cream"]}" opacity="0.9"/>
      <rect x="316" y="352" width="212" height="20" rx="6" fill="{pal["shadow"]}"/>
      <!-- Hero figure center-forward holding glowing beacon sword/wand -->
      {halo(422, 166, 98, pal["accent"], 0.42, 0.16)}
      {figure(422, 160, pal["cream"], 0.96)}
      <line x1="454" y1="216" x2="508" y2="118" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      {star4(514, 108, 18, pal["accent"])}
      <!-- Wise guide figure standing modestly to the left holding warm lantern -->
      {figure(208, 198, pal["soft"], 0.78, 0.88)}
      <path d="M 180 232 Q 208 214 236 232 L 244 366 L 172 366 Z" fill="{pal["shadow"]}" opacity="0.55"/>
      <line x1="238" y1="264" x2="292" y2="236" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="296" cy="234" r="13" fill="{pal["accent"]}"/>
      <circle cx="296" cy="234" r="5" fill="{pal["cream"]}"/>
    ''')


def _s029_02(pal: dict) -> str:
    """Se confondi, perdi: tangled jargon browser window vs crisp clear moving-house window."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Confusing jargon browser window -->
      <g transform="translate(76, 106)" opacity="0.72">
        <rect x="0" y="0" width="256" height="218" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="0" y="0" width="256" height="32" rx="10" fill="{pal["bg_mid"]}"/>
        <circle cx="22" cy="16" r="5" fill="{pal["muted"]}"/>
        <circle cx="38" cy="16" r="5" fill="{pal["muted"]}"/>
        <!-- Tangled unreadable jargon knot -->
        <path d="M 48 96 C 122 50 42 186 132 134 C 222 82 128 202 208 118 C 194 64 98 76 112 162"
              fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round" opacity="0.55"/>
        <!-- Close X badge -->
        <circle cx="236" cy="16" r="16" fill="{pal["accent_soft"]}"/>
        <line x1="230" y1="10" x2="242" y2="22" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="242" y1="10" x2="230" y2="22" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Crystal-clear promise browser window -->
      {halo(596, 214, 148, pal["accent"], 0.36, 0.14)}
      <g transform="translate(468, 106)">
        <rect x="0" y="0" width="256" height="218" rx="12" fill="{pal["cream"]}"/>
        <rect x="0" y="0" width="256" height="32" rx="10" fill="{pal["bg_mid"]}"/>
        <circle cx="22" cy="16" r="5" fill="{pal["accent"]}"/>
        <circle cx="38" cy="16" r="5" fill="{pal["cream"]}" opacity="0.7"/>
        <!-- Simple crisp moving truck + house icon -->
        <rect x="44" y="88" width="90" height="58" rx="6" fill="{pal["bg_mid"]}"/>
        <polygon points="134,104 166,104 176,126 176,146 134,146" fill="{pal["accent"]}"/>
        <circle cx="74" cy="152" r="12" fill="{pal["bg_dark"]}"/>
        <circle cx="152" cy="152" r="12" fill="{pal["bg_dark"]}"/>
        <rect x="44" y="182" width="128" height="11" rx="5.5" fill="{pal["bg_dark"]}"/>
        {checkmark(208, 182, 20, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s029_03(pal: dict) -> str:
    """Il problema ha tre livelli: house cross-section showing external, internal & philosophical layers."""
    return wrap_svg(f'''
      {floor_band(pal, 396)}
      <!-- Cozy house architectural outer silhouette -->
      <polygon points="196,154 400,48 604,154" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <rect x="226" y="154" width="348" height="242" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- LAYER 1 (Top / External): cracked plaster wall -->
      <rect x="236" y="164" width="328" height="68" fill="{pal["bg_mid"]}"/>
      <polyline points="354,164 342,188 358,204 346,232" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity="0.8"/>
      <rect x="424" y="182" width="54" height="36" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="290" cy="198" r="10" fill="{pal["soft"]}"/>
      <!-- LAYER 2 (Middle / Internal): warm dining table vs shadow embarrassment cloud -->
      <line x1="226" y1="234" x2="574" y2="234" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="236" y="238" width="328" height="72" fill="{pal["bg_dark"]}"/>
      <rect x="336" y="276" width="128" height="10" rx="4" fill="{pal["cream"]}" opacity="0.8"/>
      <circle cx="304" cy="272" r="14" fill="{pal["muted"]}"/>
      <circle cx="496" cy="272" r="14" fill="{pal["muted"]}"/>
      <path d="M 380 264 C 370 254 374 242 386 244 C 392 238 408 238 414 244 C 426 242 430 254 420 264 Z"
            fill="{pal["accent_soft"]}"/>
      <!-- LAYER 3 (Foundation / Philosophical): glowing golden heart/balance keystone -->
      <line x1="226" y1="312" x2="574" y2="312" stroke="{pal["accent"]}" stroke-width="4"/>
      {halo(400, 354, 72, pal["accent"], 0.45, 0.2)}
      <rect x="236" y="316" width="328" height="76" fill="{pal["accent"]}" fill-opacity="0.18"/>
      <path d="M 400 378 C 368 356 368 332 386 328 C 394 326 398 332 400 338 C 402 332 406 326 414 328 C 432 332 432 356 400 378 Z"
            fill="{pal["accent"]}"/>
      <!-- Side level indicator dots -->
      <circle cx="152" cy="198" r="11" fill="{pal["soft"]}"/>
      <circle cx="152" cy="274" r="11" fill="{pal["accent_soft"]}"/>
      <circle cx="152" cy="354" r="14" fill="{pal["accent"]}"/>
      <line x1="168" y1="198" x2="220" y2="198" stroke="{pal["soft"]}" stroke-width="2.5" stroke-dasharray="4 5"/>
      <line x1="168" y1="274" x2="220" y2="274" stroke="{pal["accent_soft"]}" stroke-width="2.5" stroke-dasharray="4 5"/>
      <line x1="168" y1="354" x2="220" y2="354" stroke="{pal["accent"]}" stroke-width="3"/>
    ''')


def _s029_04(pal: dict) -> str:
    """La guida ha empatia e autorità: crescent night halo with interlocking heart & star crest rings."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Calm night crescent moon & tiny stars above -->
      <path d="M 654 78 A 34 34 0 1 0 688 130 A 26 26 0 1 1 654 78 Z" fill="{pal["cream"]}" opacity="0.88"/>
      {star4(134, 102, 12, pal["accent"])}
      {star4(182, 134, 8, pal["cream"])}
      <!-- Soft fading rigid clipboard wall behind left -->
      <g opacity="0.24">
        <rect x="86" y="168" width="110" height="148" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="108" y="200" width="66" height="8" rx="4" fill="{pal["muted"]}"/>
        <rect x="108" y="226" width="54" height="8" rx="4" fill="{pal["muted"]}"/>
        <rect x="108" y="252" width="66" height="8" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Two interlocking luminous rings: Empathy (heart) + Authority (star medal) -->
      {halo(400, 224, 152, pal["accent"], 0.34, 0.12)}
      <!-- Left ring: Empathy heart -->
      <circle cx="326" cy="224" r="102" fill="{pal["shadow"]}" fill-opacity="0.72" stroke="{pal["cream"]}" stroke-width="6"/>
      <path d="M 304 252 C 266 226 266 194 288 190 C 296 188 302 194 304 202 C 306 194 312 188 320 190 C 342 194 342 226 304 252 Z"
            fill="{pal["cream"]}"/>
      <!-- Right ring: Authority crest star -->
      <circle cx="474" cy="224" r="102" fill="{pal["bg_mid"]}" fill-opacity="0.72" stroke="{pal["accent"]}" stroke-width="6"/>
      <circle cx="496" cy="224" r="38" fill="{pal["accent"]}"/>
      {star4(496, 224, 24, pal["cream"])}
      <!-- Bright overlap fusion core -->
      <ellipse cx="400" cy="224" rx="26" ry="66" fill="{pal["accent"]}" opacity="0.28"/>
      {star4(400, 224, 14, pal["cream"])}
    ''')


def _s029_05(pal: dict) -> str:
    """Dai un piano e un invito chiaro: 3 stepping stones leading straight to luminous CTA pill."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Dashed connecting bridge curve between the 3 simple steps -->
      <line x1="168" y1="210" x2="544" y2="210" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="9 9" opacity="0.62"/>
      <!-- Step 1: Book / Calendar -->
      <circle cx="168" cy="210" r="52" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="148" y="192" width="40" height="36" rx="5" fill="{pal["cream"]}"/>
      <rect x="148" y="192" width="40" height="12" rx="3" fill="{pal["accent"]}"/>
      <circle cx="168" cy="284" r="9" fill="{pal["cream"]}"/>
      <!-- Step 2: Visit / Medical Cross -->
      <circle cx="348" cy="210" r="52" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="340" y="188" width="16" height="44" rx="3" fill="{pal["cream"]}"/>
      <rect x="326" y="202" width="44" height="16" rx="3" fill="{pal["cream"]}"/>
      <circle cx="348" cy="284" r="9" fill="{pal["cream"]}"/>
      <!-- Step 3: Follow path / Checkmark -->
      <circle cx="528" cy="210" r="52" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      {checkmark(528, 210, 26, pal["accent"], pal["cream"])}
      <circle cx="528" cy="284" r="9" fill="{pal["accent"]}"/>
      <!-- Forward arrow to prominent CTA pill button -->
      <line x1="588" y1="210" x2="620" y2="210" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      {halo(688, 210, 72, pal["accent"], 0.48, 0.22)}
      <rect x="616" y="176" width="136" height="68" rx="34" fill="{pal["accent"]}"/>
      <line x1="654" y1="210" x2="706" y2="210" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <polyline points="692,194 712,210 692,226" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
    ''')


def _s029_06(pal: dict) -> str:
    """Mostra la posta in gioco: failing cracked laptop dropping photos vs glowing cloud shield vault."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Cracked laptop losing precious photo frames into shadow -->
      <g transform="translate(86, 152)" opacity="0.82">
        <rect x="28" y="0" width="176" height="122" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <polyline points="116,4 102,42 126,64 104,98 118,120" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <rect x="0" y="122" width="232" height="16" rx="6" fill="{pal["muted"]}"/>
        <!-- Falling photo frames slipping downward -->
        <rect x="52" y="156" width="44" height="34" rx="4" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(-18 74 173)"/>
        <rect x="136" y="166" width="44" height="34" rx="4" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(22 158 183)"/>
      </g>
      <!-- RIGHT: Glowing cloud shield safely holding bright photos -->
      {halo(600, 212, 134, pal["accent"], 0.42, 0.16)}
      <!-- Cloud silhouette -->
      <path d="M 516 266 L 684 266 A 42 42 0 0 0 688 184 A 58 58 0 0 0 578 158 A 48 48 0 0 0 516 266 Z"
            fill="{pal["cream"]}"/>
      <!-- Protected photo cards inside cloud -->
      <rect x="548" y="190" width="54" height="44" rx="6" fill="{pal["bg_mid"]}"/>
      <circle cx="566" cy="206" r="6" fill="{pal["accent"]}"/>
      <polygon points="554,228 572,212 584,222 596,216 596,228" fill="{pal["cream"]}" opacity="0.8"/>
      <rect x="614" y="182" width="48" height="58" rx="6" fill="{pal["bg_dark"]}"/>
      <rect x="624" y="196" width="28" height="6" rx="3" fill="{pal["cream"]}"/>
      <rect x="624" y="210" width="22" height="6" rx="3" fill="{pal["soft"]}"/>
      {checkmark(600, 268, 26, pal["accent"], pal["cream"])}
    ''')


def _s029_07(pal: dict) -> str:
    """Il test dei cinque secondi: minimalist viewer glancing at glowing screen beside 5-tick ring."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Observer silhouette looking straight ahead -->
      {figure(164, 158, pal["cream"], 0.92)}
      <!-- Sightline beam to screen -->
      <polygon points="204,158 378,108 378,292 204,166" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- 5-second quick timer ring floating above sightline -->
      <circle cx="290" cy="108" r="28" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <path d="M 290 80 A 28 28 0 0 1 316 118" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="290" y1="108" x2="306" y2="96" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Right: Glowing billboard website screen with 3 clear instant icons -->
      {halo(552, 206, 148, pal["accent"], 0.36, 0.14)}
      <rect x="378" y="96" width="348" height="218" rx="16" fill="{pal["cream"]}"/>
      <rect x="378" y="96" width="348" height="32" rx="14" fill="{pal["bg_mid"]}"/>
      <circle cx="402" cy="112" r="5" fill="{pal["accent"]}"/>
      <circle cx="418" cy="112" r="5" fill="{pal["cream"]}" opacity="0.7"/>
      <!-- Icon 1: What you sell (gift box) -->
      <rect x="412" y="162" width="76" height="72" rx="10" fill="{pal["bg_mid"]}"/>
      <rect x="444" y="162" width="12" height="72" fill="{pal["accent"]}"/>
      <rect x="412" y="192" width="76" height="12" fill="{pal["accent"]}"/>
      <!-- Icon 2: How it helps (upward spark/smile) -->
      <rect x="514" y="162" width="76" height="72" rx="10" fill="{pal["bg_dark"]}"/>
      <circle cx="552" cy="198" r="20" fill="{pal["accent"]}"/>
      {star4(552, 198, 13, pal["cream"])}
      <!-- Icon 3: How to buy (glowing arrow pill button) -->
      <rect x="616" y="162" width="76" height="72" rx="36" fill="{pal["accent"]}"/>
      <polyline points="646,184 666,198 646,212" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Clear baseline strip -->
      <rect x="412" y="256" width="280" height="14" rx="7" fill="{pal["bg_dark"]}" opacity="0.22"/>
      <rect x="412" y="256" width="184" height="14" rx="7" fill="{pal["bg_mid"]}"/>
      <!-- Screen stand -->
      <rect x="534" y="314" width="36" height="46" fill="{pal["muted"]}"/>
      <rect x="488" y="356" width="128" height="14" rx="7" fill="{pal["cream"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 26: Pitch Anything (Oren Klaff) — 7 scenes
# ---------------------------------------------------------------------------

def _s026_01(pal: dict) -> str:
    """Il cervello che decide è primitivo: inner glowing core gatekeeper bouncing dense slide noise."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Left: dense technical chart slides bouncing off the shield -->
      <g opacity="0.65">
        <rect x="82" y="118" width="96" height="68" rx="7" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(-12 130 152)"/>
        <line x1="98" y1="138" x2="156" y2="128" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="102" y1="154" x2="162" y2="144" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="104" y="238" width="96" height="68" rx="7" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(14 152 272)"/>
        <line x1="120" y1="260" x2="178" y2="274" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Curved invisible gatekeeper shield arc -->
      <path d="M 278 96 Q 214 222 278 348" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 8"/>
      <!-- Right: Stylized head/brain silhouette with glowing primitive core -->
      {halo(486, 224, 152, pal["accent"], 0.32, 0.12)}
      <path d="M 358 340 C 314 276 312 164 388 106 C 464 48 618 68 654 176 C 678 248 634 318 572 340 L 572 382 L 358 382 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Outer analytical mesh lines (dim) -->
      <path d="M 392 168 Q 486 98 592 164" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7"/>
      <path d="M 378 216 Q 492 138 614 218" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7"/>
      <!-- Dominant glowing primitive decision core -->
      {halo(494, 248, 72, pal["accent"], 0.5, 0.24)}
      <circle cx="494" cy="248" r="46" fill="{pal["accent"]}"/>
      <polygon points="494,218 524,248 494,278 464,248" fill="{pal["cream"]}"/>
      <circle cx="494" cy="248" r="8" fill="{pal["accent"]}"/>
    ''')


def _s026_02(pal: dict) -> str:
    """Chi controlla la cornice: commanding golden frame centered over sidelined phone notification."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Distracting phone pushed down to the lower-left outside the frame -->
      <g transform="translate(88, 228) rotate(-18)" opacity="0.58">
        <rect x="0" y="0" width="84" height="142" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="12" y="28" width="60" height="22" rx="5" fill="{pal["accent_soft"]}"/>
        <rect x="12" y="60" width="60" height="22" rx="5" fill="{pal["muted"]}" opacity="0.5"/>
        <circle cx="78" cy="12" r="10" fill="{pal["accent"]}"/>
      </g>
      <!-- Commanding tall golden outer frame dominating the canvas -->
      {halo(432, 206, 178, pal["accent"], 0.36, 0.12)}
      <rect x="242" y="68" width="380" height="278" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="10"/>
      <rect x="260" y="86" width="344" height="242" rx="10" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
      <!-- Calm closed portfolio binder centered with authority inside the frame -->
      <g transform="translate(338, 126)">
        <rect x="0" y="0" width="188" height="160" rx="12" fill="{pal["cream"]}"/>
        <rect x="0" y="0" width="26" height="160" rx="6" fill="{pal["bg_mid"]}"/>
        <rect x="148" y="64" width="46" height="32" rx="8" fill="{pal["accent"]}"/>
        <circle cx="164" cy="80" r="6" fill="{pal["cream"]}"/>
      </g>
      <!-- Subtle corner accents on main frame -->
      {star4(622, 68, 15, pal["cream"])}
      {star4(242, 346, 11, pal["accent"])}
    ''')


def _s026_03(pal: dict) -> str:
    """Sei tu il premio: bowed anxious silhouette vs glowing jewel crystal on a tall pedestal."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Desperate bowed figure carrying heavy drooping stack of concessions -->
      <g opacity="0.62">
        {figure(182, 198, pal["muted"], 0.86)}
        <rect x="228" y="218" width="76" height="16" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(14 266 226)"/>
        <rect x="234" y="242" width="76" height="16" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(8 272 250)"/>
        <rect x="238" y="266" width="76" height="16" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(18 276 274)"/>
      </g>
      <!-- RIGHT: You are the Prize — radiant diamond on a tall stately pedestal -->
      <polygon points="528,0 672,0 716,376 484,376" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Pedestal column -->
      <rect x="546" y="236" width="108" height="140" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="530" y="220" width="140" height="20" rx="5" fill="{pal["cream"]}"/>
      <rect x="524" y="360" width="152" height="16" rx="5" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Glowing faceted diamond prize floating just above pedestal -->
      {halo(600, 148, 86, pal["accent"], 0.48, 0.2)}
      <polygon points="600,82 652,134 600,204 548,134" fill="{pal["accent"]}"/>
      <polygon points="600,82 628,134 600,204 572,134" fill="{pal["cream"]}" opacity="0.34"/>
      <line x1="548" y1="134" x2="652" y2="134" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.65"/>
      {star4(668, 92, 13, pal["cream"])}
      {star4(528, 108, 9, pal["accent"])}
    ''')


def _s026_04(pal: dict) -> str:
    """L'attenzione dura poco: sleek battery meter draining right over focused deck vs slide avalanche."""
    avalanche = "".join(
        f'<rect x="{446 + i * 11}" y="{204 + (i % 4) * 14 + i * 2}" width="66" height="88" rx="5" '
        f'fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="1.5" opacity="{0.65 - i * 0.025:.2f}" '
        f'transform="rotate({6 + i * 2.4:.1f} {479 + i * 11} {248 + i * 2})"/>'
        for i in range(14)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Top attention battery gauge -->
      <rect x="136" y="76" width="516" height="44" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="652" y="88" width="16" height="20" rx="4" fill="{pal["cream"]}"/>
      <!-- Charged bright green/accent 20-minute sweet spot -->
      <rect x="148" y="86" width="212" height="24" rx="6" fill="{pal["accent"]}"/>
      <!-- Fading depleted tail -->
      <rect x="368" y="86" width="272" height="24" rx="6" fill="{pal["muted"]}" opacity="0.22"/>
      <!-- Left: crisp focused 3-card deck radiating live energy -->
      {halo(254, 248, 114, pal["accent"], 0.4, 0.14)}
      <rect x="176" y="198" width="128" height="148" rx="10" fill="{pal["soft"]}" opacity="0.5" transform="rotate(-8 240 272)"/>
      <rect x="190" y="192" width="128" height="148" rx="10" fill="{pal["cream"]}"/>
      <rect x="210" y="218" width="88" height="12" rx="6" fill="{pal["accent"]}"/>
      <rect x="210" y="246" width="76" height="8" rx="4" fill="{pal["bg_dark"]}" opacity="0.65"/>
      <rect x="210" y="266" width="84" height="8" rx="4" fill="{pal["bg_dark"]}" opacity="0.45"/>
      {checkmark(254, 304, 18, pal["accent"], pal["cream"])}
      <!-- Right: collapsing avalanche of too many boring slides -->
      {avalanche}
    ''')


def _s026_05(pal: dict) -> str:
    """Crea curiosità: auditorium heads looking down at phones vs all heads snapping up to keyhole beam."""
    # Left dim audience rows looking down
    left_aud = []
    for r in range(3):
        for c in range(3):
            cx = 114 + c * 74
            cy = 248 + r * 44
            left_aud.append(
                f'<circle cx="{cx}" cy="{cy}" r="16" fill="{pal["muted"]}" opacity="0.65"/>'
                f'<rect x="{cx - 7}" y="{cy + 14}" width="14" height="18" rx="3" fill="{pal["bg_mid"]}" stroke="{pal["soft"]}" stroke-width="1.5"/>'
            )
    # Right engaged audience rows all facing straight up toward glowing keyhole
    right_aud = []
    for r in range(3):
        for c in range(3):
            cx = 508 + c * 74
            cy = 248 + r * 44
            right_aud.append(
                f'<circle cx="{cx}" cy="{cy}" r="16" fill="{pal["cream"]}"/>'
                f'<circle cx="{cx}" cy="{cy - 8}" r="4" fill="{pal["accent"]}"/>'
            )
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Boring screen + distracted phones -->
      <rect x="108" y="88" width="184" height="92" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="142" y1="126" x2="258" y2="126" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="142" y1="146" x2="232" y2="146" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      {"".join(left_aud)}
      <!-- RIGHT: Glowing curiosity keyhole spotlight capturing every single head -->
      <polygon points="562,146 638,146 736,368 464,368" fill="{pal["accent"]}" opacity="0.16"/>
      {halo(600, 126, 86, pal["accent"], 0.46, 0.2)}
      <circle cx="600" cy="112" r="28" fill="{pal["accent"]}"/>
      <polygon points="586,128 614,128 624,174 576,174" fill="{pal["accent"]}"/>
      <circle cx="600" cy="112" r="10" fill="{pal["cream"]}"/>
      {"".join(right_aud)}
    ''')


def _s026_06(pal: dict) -> str:
    """Attenzione al bisogno di approvazione: nervous question-bubble swarm vs calm price card & silence rings."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Nervous figure surrounded by anxious confirmation bubbles -->
      <g opacity="0.72">
        {figure(192, 186, pal["muted"], 0.86)}
        <circle cx="116" cy="134" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 4"/>
        <circle cx="176" cy="96" r="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 4"/>
        <circle cx="268" cy="114" r="26" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 4"/>
        <circle cx="294" cy="186" r="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 4"/>
        <line x1="108" y1="134" x2="124" y2="134" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
        <line x1="258" y1="114" x2="278" y2="114" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      </g>
      <!-- RIGHT: Calm confident figure presenting price card with poised silence ripples -->
      {halo(526, 214, 96, pal["accent"], 0.34, 0.14)}
      {figure(492, 166, pal["cream"], 0.92)}
      <!-- Crisp solid price tag / offer card -->
      <g transform="translate(556, 152)">
        <polygon points="0,24 24,0 132,0 132,84 24,84 0,60" fill="{pal["accent"]}"/>
        <circle cx="28" cy="42" r="8" fill="{pal["cream"]}"/>
        <rect x="52" y="28" width="58" height="10" rx="5" fill="{pal["cream"]}"/>
        <rect x="52" y="48" width="40" height="8" rx="4" fill="{pal["cream"]}" opacity="0.78"/>
      </g>
      <!-- Two calm concentric silence arcs extending right -->
      <path d="M 656 268 A 42 42 0 0 1 656 324" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.68"/>
      <path d="M 684 252 A 64 64 0 0 1 684 340" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.88"/>
    ''')


def _s026_07(pal: dict) -> str:
    """Sottraiti alla trappola dei dettagli: rising vision arc sweeping cleanly past deep Excel vortex."""
    grid_lines = "".join(
        f'<line x1="126" y1="{y}" x2="386" y2="{y}" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.35"/>'
        for y in range(246, 376, 26)
    ) + "".join(
        f'<line x1="{x}" y1="226" x2="{x}" y2="376" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.35"/>'
        for x in range(126, 396, 52)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Bottom-left: Excel detail trap pit -->
      <rect x="116" y="226" width="280" height="150" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      {grid_lines}
      <!-- Highlighted tiny footnote trap cell under magnifying glass -->
      <rect x="230" y="298" width="52" height="26" fill="{pal["accent_soft"]}" opacity="0.6"/>
      <circle cx="256" cy="311" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 6" opacity="0.65"/>
      <!-- Downward spiral warning line -->
      <path d="M 206 184 Q 238 228 256 290" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <!-- Dramatic golden escape arc lifting right past the trap toward big-picture horizon -->
      <path d="M 118 202 Q 290 66 564 152" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="582,158 552,134 544,166" fill="{pal["accent"]}"/>
      <!-- Right: panoramic big-picture horizon mountain & sun halo -->
      {halo(608, 224, 128, pal["accent"], 0.42, 0.16)}
      <circle cx="608" cy="224" r="102" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="640" cy="186" r="24" fill="{pal["accent"]}"/>
      <polygon points="528,278 584,202 628,256 654,228 692,278" fill="{pal["cream"]}"/>
      <rect x="518" y="278" width="180" height="8" rx="4" fill="{pal["shadow"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 3: Conversazioni cruciali — 10 scenes
# ---------------------------------------------------------------------------

def _s003_01(pal: dict) -> str:
    """Quando una conversazione è cruciale: medical cross context, high stakes + emotion + padlock silence."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle hospital corridor frame & muted medical cross -->
      <rect x="276" y="74" width="248" height="302" rx="14" fill="{pal["shadow"]}" opacity="0.58" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <rect x="382" y="106" width="36" height="96" rx="6" fill="{pal["cream"]}" opacity="0.22"/>
      <rect x="352" y="136" width="96" height="36" rx="6" fill="{pal["cream"]}" opacity="0.22"/>
      <!-- Left: Rising stakes bar gauge -->
      <rect x="136" y="128" width="36" height="196" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="144" y="176" width="20" height="140" rx="10" fill="{pal["accent"]}"/>
      <circle cx="154" cy="316" r="26" fill="{pal["accent"]}"/>
      <!-- Right: High emotions ECG pulse wave -->
      <polyline points="576,226 606,226 624,158 648,288 672,188 692,226 726,226"
                fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Center foreground: Heavy locked padlock silencing the middle -->
      {halo(400, 266, 78, pal["accent"], 0.45, 0.18)}
      <path d="M 366 246 L 366 218 A 34 34 0 0 1 434 218 L 434 246" fill="none" stroke="{pal["cream"]}" stroke-width="10"/>
      <rect x="348" y="246" width="104" height="80" rx="14" fill="{pal["cream"]}"/>
      <circle cx="400" cy="280" r="12" fill="{pal["bg_dark"]}"/>
      <rect x="394" y="286" width="12" height="22" rx="4" fill="{pal["bg_dark"]}"/>
    ''')


def _s003_02(pal: dict) -> str:
    """Il bacino di significato condiviso: pool filling from one side while right stream is corked."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Two figures on upper ledges facing the shared pool -->
      {figure(152, 134, pal["cream"], 0.86)}
      {figure(648, 134, pal["accent_soft"], 0.86)}
      <!-- Wide luminous shared meaning basin -->
      <path d="M 192 276 L 608 276 L 574 368 Q 400 384 226 368 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Water only half-filled because key truth didn't enter -->
      <path d="M 212 318 Q 306 306 400 318 Q 494 330 588 318 L 574 366 Q 400 380 226 366 Z" fill="{pal["accent"]}" opacity="0.72"/>
      <!-- Left flowing stream entering pool openly -->
      <path d="M 198 168 Q 272 178 292 316" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="292" cy="318" r="14" fill="{pal["cream"]}"/>
      <!-- Right vital insight orb trapped inside a locked floating bubble above the pool -->
      {halo(524, 178, 62, pal["accent"], 0.45, 0.16)}
      <circle cx="524" cy="178" r="34" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 5"/>
      {star4(524, 178, 16, pal["accent"])}
      <!-- Blocked X line keeping it from pouring down -->
      <line x1="484" y1="234" x2="564" y2="234" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
      <line x1="524" y1="248" x2="524" y2="294" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="4 6"/>
    ''')


def _s003_03(pal: dict) -> str:
    """Silenzio e aggressività sono segnali: withdrawal shutter vs spiky aggression under calm beacon."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Top center calm beacon detecting both signals -->
      {halo(400, 102, 74, pal["accent"], 0.48, 0.2)}
      <polygon points="366,102 184,228 242,262" fill="{pal["accent"]}" opacity="0.1"/>
      <polygon points="434,102 616,228 558,262" fill="{pal["accent"]}" opacity="0.1"/>
      <circle cx="400" cy="102" r="26" fill="{pal["accent"]}"/>
      <circle cx="400" cy="102" r="9" fill="{pal["cream"]}"/>
      <!-- LEFT: Silence / withdrawal closed shutter mask -->
      <g transform="translate(116, 172)">
        <rect x="0" y="0" width="168" height="176" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <line x1="22" y1="42" x2="146" y2="42" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="22" y1="74" x2="146" y2="74" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="22" y1="106" x2="146" y2="106" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="22" y1="138" x2="146" y2="138" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Aggression / sarcasm sharp spiky chevron arcs -->
      <g transform="translate(516, 172)">
        <rect x="0" y="0" width="168" height="176" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <polyline points="30,136 56,64 84,116 112,48 138,136" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Calm bridge arc linking both signals back to understanding -->
      <path d="M 294 260 Q 400 226 506 260" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="7 7" opacity="0.72"/>
      <circle cx="400" cy="244" r="14" fill="{pal["cream"]}"/>
    ''')


def _s003_04(pal: dict) -> str:
    """Parti dal cuore: crossed-out harsh CC email paper-plane vs warm heart compass & private phone."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Sharp hostile paper-plane email crossed out -->
      <g transform="translate(106, 148)" opacity="0.68">
        <polygon points="10,126 196,26 128,158 92,102" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <line x1="92" y1="102" x2="196" y2="26" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="104" cy="94" r="76" fill="none" stroke="{pal["cream"]}" stroke-width="5" opacity="0.65"/>
        <line x1="50" y1="40" x2="158" y2="148" stroke="{pal["cream"]}" stroke-width="5" opacity="0.65"/>
      </g>
      <!-- RIGHT: Glowing heart compass radiating 3 balanced intention rings (me, you, project) -->
      {halo(596, 198, 126, pal["accent"], 0.44, 0.18)}
      <circle cx="546" cy="212" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
      <circle cx="646" cy="212" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
      <circle cx="596" cy="144" r="46" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.82"/>
      <!-- Warm central heart -->
      <path d="M 596 226 C 556 198 556 164 580 158 C 588 156 594 162 596 170 C 598 162 604 156 612 158 C 636 164 636 198 596 226 Z"
            fill="{pal["accent"]}"/>
      <!-- Calm private phone handset resting at bottom -->
      <path d="M 548 312 Q 596 346 644 312" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <circle cx="544" cy="310" r="10" fill="{pal["cream"]}"/>
      <circle cx="648" cy="310" r="10" fill="{pal["cream"]}"/>
    ''')


def _s003_05(pal: dict) -> str:
    """Come dire una cosa scomoda: 3 canceled calendar tiles leading through calm fact to warm lantern door."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Top-left: 3 canceled dinner dates -->
      <g transform="translate(88, 114)">
        <rect x="0" y="0" width="66" height="66" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="18" y1="18" x2="48" y2="48" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="48" y1="18" x2="18" y2="48" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
        <rect x="82" y="0" width="66" height="66" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="100" y1="18" x2="130" y2="48" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="130" y1="18" x2="100" y2="48" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
        <rect x="164" y="0" width="66" height="66" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="182" y1="18" x2="212" y2="48" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
        <line x1="212" y1="18" x2="182" y2="48" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      </g>
      <!-- Calm path: facts -> gentle dotted hypothesis -> open warm doorway -->
      <path d="M 204 196 L 204 268 L 448 268" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="8 8" stroke-linecap="round"/>
      <circle cx="204" cy="268" r="22" fill="{pal["cream"]}"/>
      <rect x="304" y="238" width="94" height="58" rx="16" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <circle cx="332" cy="267" r="5" fill="{pal["cream"]}"/>
      <circle cx="351" cy="267" r="5" fill="{pal["cream"]}"/>
      <circle cx="370" cy="267" r="5" fill="{pal["accent"]}"/>
      <!-- Open warm doorway glowing inside revealing supportive human connection -->
      {halo(586, 224, 124, pal["accent"], 0.42, 0.16)}
      <rect x="498" y="102" width="176" height="274" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="512,116 660,116 660,376 512,376" fill="{pal["accent"]}" opacity="0.22"/>
      <!-- Open door leaf swung slightly inward -->
      <polygon points="512,116 588,136 588,356 512,376" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="574" cy="252" r="5" fill="{pal["accent"]}"/>
      <!-- Soft warm heart/lantern glow inside -->
      <circle cx="624" cy="204" r="18" fill="{pal["accent"]}"/>
      <circle cx="624" cy="204" r="6" fill="{pal["cream"]}"/>
    ''')


def _s003_06(pal: dict) -> str:
    """Chiudi con chi fa cosa entro quando: crisp action board with WHO + WHAT + WHEN rows."""
    rows = []
    for i, y in enumerate([146, 214, 282]):
        is_hi = i == 0
        rows.append(
            f'<rect x="196" y="{y}" width="408" height="52" rx="10" fill="{pal["bg_mid"] if not is_hi else pal["shadow"]}" '
            f'stroke="{pal["accent"] if is_hi else pal["soft"]}" stroke-width="2.5"/>'
            # WHO: person circle
            f'<circle cx="240" cy="{y + 26}" r="14" fill="{pal["accent"] if is_hi else pal["cream"]}"/>'
            # WHAT: action bar + small box
            f'<rect x="292" y="{y + 18}" width="128" height="16" rx="6" fill="{pal["cream"]}" opacity="{0.95 if is_hi else 0.72}"/>'
            # WHEN: mini calendar square
            f'<rect x="466" y="{y + 11}" width="32" height="30" rx="5" fill="{pal["cream"]}"/>'
            f'<rect x="466" y="{y + 11}" width="32" height="9" rx="3" fill="{pal["accent"]}"/>'
            # Check dot
            f'{checkmark(556, y + 26, 13, pal["accent"] if is_hi else pal["soft"], pal["cream"] if is_hi else pal["bg_dark"])}'
        )
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      {halo(400, 224, 178, pal["accent"], 0.3, 0.1)}
      <!-- Main clipboard / action board -->
      <rect x="164" y="84" width="472" height="278" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="334" y="66" width="132" height="30" rx="8" fill="{pal["accent"]}"/>
      <!-- Column header indicator dots (Who / What / When) -->
      <circle cx="240" cy="122" r="5" fill="{pal["muted"]}"/>
      <rect x="292" y="118" width="68" height="8" rx="4" fill="{pal["muted"]}"/>
      <rect x="466" y="118" width="32" height="8" rx="4" fill="{pal["muted"]}"/>
      {"".join(rows)}
    ''')


def _s003_07(pal: dict) -> str:
    """Usa il contrasto per ricreare sicurezza: shield NO-frame vs bright target YES-frame."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: What I do NOT mean (crossed lightning bolt inside calm frame) -->
      <rect x="88" y="112" width="234" height="198" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="8 6"/>
      <polygon points="214,158 182,216 208,216 196,264 234,202 206,202" fill="{pal["muted"]}"/>
      <circle cx="205" cy="211" r="64" fill="none" stroke="{pal["cream"]}" stroke-width="5" opacity="0.65"/>
      <line x1="160" y1="166" x2="250" y2="256" stroke="{pal["cream"]}" stroke-width="5" opacity="0.65"/>
      <!-- Center safety pivot / bridge joining both statements -->
      <line x1="336" y1="211" x2="464" y2="211" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="400" cy="211" r="24" fill="{pal["accent"]}"/>
      {star4(400, 211, 13, pal["cream"])}
      <!-- Right: What I DO mean (radiant shield & handshake goal) -->
      {halo(595, 211, 134, pal["accent"], 0.42, 0.16)}
      <rect x="478" y="112" width="234" height="198" rx="16" fill="{pal["cream"]}"/>
      <path d="M 595 148 L 652 170 L 652 216 C 652 252 624 274 595 288 C 566 274 538 252 538 216 L 538 170 Z"
            fill="{pal["bg_mid"]}"/>
      {checkmark(595, 218, 28, pal["accent"], pal["cream"])}
    ''')


def _s003_08(pal: dict) -> str:
    """Controlla la storia che ti racconti: bare fact branching into stormy story vs calm real story."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Bottom-center anchor: bare neutral fact (unanswered phone) -->
      <rect x="366" y="294" width="68" height="72" rx="12" fill="{pal["cream"]}"/>
      <rect x="378" y="308" width="44" height="38" rx="5" fill="{pal["bg_dark"]}"/>
      <circle cx="400" cy="356" r="4" fill="{pal["bg_dark"]}"/>
      <!-- Branching dotted paths rising left (stormy story) and right (true explanation) -->
      <path d="M 380 288 Q 290 250 228 214" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <path d="M 420 288 Q 510 250 572 214" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <!-- LEFT: Dark stormy assumption cloud -->
      <g opacity="0.72">
        <path d="M 118 198 L 314 198 A 34 34 0 0 0 306 130 A 48 48 0 0 0 218 110 A 42 42 0 0 0 118 198 Z"
              fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <polygon points="212,138 192,172 210,172 202,202 228,162 210,162" fill="{pal["accent_soft"]}"/>
      </g>
      <!-- RIGHT: Calm sunlit alternative reality bubble (broken phone + travel plane) -->
      {halo(576, 152, 114, pal["accent"], 0.44, 0.16)}
      <circle cx="576" cy="152" r="82" fill="{pal["cream"]}"/>
      <!-- Little airplane silhouette -->
      <polygon points="528,128 614,108 584,148 564,138" fill="{pal["accent"]}"/>
      <!-- Cracked phone silhouette -->
      <rect x="556" y="156" width="38" height="58" rx="6" fill="{pal["bg_mid"]}"/>
      <polyline points="576,158 568,176 582,188 572,208" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
    ''')


def _s003_09(pal: dict) -> str:
    """Fai parlare chi si chiude con curiosità: gentle ripple arcs coaxing open an armored shell."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Calm listener sending gentle curiosity ripple arcs -->
      {figure(158, 174, pal["cream"], 0.9)}
      <path d="M 248 164 A 66 66 0 0 1 248 258" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.55"/>
      <path d="M 294 140 A 96 96 0 0 1 294 282" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
      <path d="M 342 118 A 126 126 0 0 1 342 304" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <!-- Right: Armored closed shell parting open to reveal the hidden critical gem/bug inside -->
      {halo(562, 212, 118, pal["accent"], 0.46, 0.18)}
      <!-- Upper shell wing opened -->
      <path d="M 464 218 A 104 94 0 0 1 664 176 L 564 218 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Lower shell base -->
      <path d="M 464 226 A 104 92 0 0 0 662 248 L 564 226 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Revealed luminous golden gem/truth inside -->
      <circle cx="564" cy="218" r="28" fill="{pal["accent"]}"/>
      {star4(564, 218, 18, pal["cream"])}
      {star4(666, 134, 12, pal["accent"])}
    ''')


def _s003_10(pal: dict) -> str:
    """Cerca uno scopo comune per uscire dallo scontro: sea vs mountain fork unified in shared horizon."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- Bottom-left small conflicted sign: Ocean Waves -->
      <g transform="translate(86, 266)" opacity="0.68">
        <rect x="0" y="0" width="114" height="82" rx="12" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
        <path d="M 18 46 Q 36 30 56 46 T 96 46" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 18 62 Q 36 46 56 62 T 96 62" fill="none" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Bottom-right small conflicted sign: Mountain Peaks -->
      <g transform="translate(600, 266)" opacity="0.68">
        <rect x="0" y="0" width="114" height="82" rx="12" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
        <polygon points="18,64 46,24 68,52 84,34 98,64" fill="{pal["cream"]}"/>
      </g>
      <!-- Rising golden converging arrows upward into shared purpose horizon -->
      <path d="M 206 278 Q 272 232 328 214" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="7 7"/>
      <path d="M 594 278 Q 528 232 472 214" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="7 7"/>
      <!-- Center grand unified horizon circle: calm mountain lake reflecting warm sun -->
      {halo(400, 194, 152, pal["accent"], 0.46, 0.16)}
      <circle cx="400" cy="194" r="118" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Sun -->
      <circle cx="400" cy="148" r="34" fill="{pal["accent"]}"/>
      <!-- Quiet mountain ridge -->
      <polygon points="300,214 358,154 402,198 444,162 500,214" fill="{pal["shadow"]}"/>
      <!-- Calm serene water waves reflecting sun -->
      <path d="M 288 214 L 512 214 A 118 118 0 0 1 288 214 Z" fill="{pal["bg_dark"]}" opacity="0.88"/>
      <path d="M 326 238 Q 364 228 400 238 T 474 238" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 346 260 Q 374 252 400 260 T 454 260" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.65"/>
      {star4(400, 96, 12, pal["cream"])}
    ''')


SCENES_BY_BOOK = {
    7: [
        _s007_01, _s007_02, _s007_03, _s007_04, _s007_05, _s007_06, _s007_07,
    ],
    163: [
        _s163_01, _s163_02, _s163_03, _s163_04, _s163_05, _s163_06, _s163_07,
    ],
    29: [
        _s029_01, _s029_02, _s029_03, _s029_04, _s029_05, _s029_06, _s029_07,
    ],
    26: [
        _s026_01, _s026_02, _s026_03, _s026_04, _s026_05, _s026_06, _s026_07,
    ],
    3: [
        _s003_01, _s003_02, _s003_03, _s003_04, _s003_05,
        _s003_06, _s003_07, _s003_08, _s003_09, _s003_10,
    ],
}
