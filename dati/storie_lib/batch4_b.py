import math
from .base import derive_palette, wrap_svg, floor_band, split_divider, halo, figure, gear, jar, checkmark, star4, blend


# ---------------------------------------------------------------------------
# Book 52 — A spasso per Wall Street (12 scenes)
# ---------------------------------------------------------------------------

def _s052_01(pal: dict) -> str:
    """Il cammino casuale: blindfolded monkey tossing darts across market grid."""
    grid = []
    for r in range(4):
        for c in range(5):
            x = 340 + c * 74
            y = 86 + r * 66
            hi = (r, c) in {(0, 2), (1, 0), (1, 4), (2, 2), (3, 1), (3, 3)}
            grid.append(
                f'<rect x="{x}" y="{y}" width="62" height="52" rx="6" '
                f'fill="{pal["accent_soft"] if hi else pal["shadow"]}" '
                f'fill-opacity="{"0.55" if hi else "0.7"}" '
                f'stroke="{pal["accent"] if hi else pal["muted"]}" stroke-width="{"2" if hi else "1.2"}"/>'
            )
            grid.append(
                f'<line x1="{x + 12}" y1="{y + 18}" x2="{x + 48}" y2="{y + 18}" '
                f'stroke="{pal["cream"]}" stroke-width="3" opacity="0.28" stroke-linecap="round"/>'
            )
            grid.append(
                f'<line x1="{x + 12}" y1="{y + 32}" x2="{x + 36}" y2="{y + 32}" '
                f'stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.4" stroke-linecap="round"/>'
            )
    darts = [(371, 168), (519, 112), (519, 244), (667, 178), (445, 310), (593, 310)]
    dart_svgs = "".join(
        f'<g transform="translate({dx},{dy}) rotate(-28)">'
        f'<line x1="-30" y1="0" x2="0" y2="0" stroke="{pal["cream"]}" stroke-width="2.8" stroke-linecap="round"/>'
        f'<polygon points="0,0 -10,-4 -10,4" fill="{pal["accent"]}"/>'
        f'<polygon points="-30,0 -40,-8 -34,0 -40,8" fill="{pal["accent"]}"/>'
        f'</g><circle cx="{dx}" cy="{dy}" r="5" fill="{pal["accent"]}"/>'
        for dx, dy in darts
    )
    arcs = "".join(
        f'<path d="M 222 192 Q {(222 + dx) / 2:.0f} {min(192, dy) - 54:.0f} {dx - 24} {dy - 8}" '
        f'fill="none" stroke="{pal["accent"]}" stroke-width="1.6" stroke-dasharray="4 6" opacity="0.42"/>'
        for dx, dy in darts[:4]
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {"".join(grid)}
      <!-- Blindfolded monkey silhouette -->
      <g transform="translate(152, 224)">
        {halo(0, -18, 86, pal["accent"], 0.28, 0.10)}
        <circle cx="-42" cy="-58" r="18" fill="{pal["cream"]}"/>
        <circle cx="42" cy="-58" r="18" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-48" r="42" fill="{pal["cream"]}"/>
        <!-- Blindfold band -->
        <rect x="-44" y="-62" width="88" height="18" rx="6" fill="{pal["accent"]}"/>
        <path d="M -44 -53 Q -66 -46 -72 -28" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M -22 -24 Q 0 -10 22 -24" fill="none" stroke="{pal["shadow"]}" stroke-width="3.2" stroke-linecap="round"/>
        <!-- Body & tail -->
        <ellipse cx="0" cy="48" rx="46" ry="58" fill="{pal["cream"]}"/>
        <path d="M -38 82 Q -88 84 -86 30 Q -84 -4 -58 6" fill="none" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
        <!-- Throwing arm -->
        <path d="M 32 16 Q 66 -12 88 -26" fill="none" stroke="{pal["cream"]}" stroke-width="16" stroke-linecap="round"/>
        <circle cx="92" cy="-28" r="9" fill="{pal["accent"]}"/>
      </g>
      {arcs}
      {dart_svgs}
    ''')


def _s052_02(pal: dict) -> str:
    """Pochi battono il mercato a lungo: erratic fee-eroded active line vs steady index."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle chart grid -->
      {"".join(f'<line x1="76" y1="{y}" x2="724" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" opacity="0.22"/>' for y in (96, 162, 228, 294))}
      {"".join(f'<line x1="{x}" y1="74" x2="{x}" y2="352" stroke="{pal["muted"]}" stroke-width="1" opacity="0.18"/>' for x in range(140, 720, 110))}
      <!-- Fee barrier gates eroding active manager -->
      {"".join(f'<rect x="{x}" y="110" width="10" height="240" rx="4" fill="{pal["shadow"]}" opacity="0.72" stroke="{pal["muted"]}" stroke-width="1.4"/>' for x in (260, 420, 570))}
      <!-- Erratic active fund line peaking early then losing ground -->
      <polyline points="92,318 164,200 226,126 266,184 328,242 384,158 426,216 492,268 576,294 648,256 710,278"
                fill="none" stroke="{pal["soft"]}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.82"/>
      <!-- Star icon on early peak -->
      {star4(226, 126, 16, pal["soft"])}
      <circle cx="710" cy="278" r="8" fill="{pal["soft"]}"/>
      <!-- Steady rising index line finishing calmly ahead -->
      {halo(704, 112, 48, pal["accent"], 0.45, 0.16)}
      <path d="M 92 318 C 260 284 480 204 704 112" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="718,106 690,104 700,128" fill="{pal["accent"]}"/>
      <!-- Legend dots (pure visual) -->
      <rect x="92" y="54" width="38" height="10" rx="5" fill="{pal["accent"]}"/>
      <rect x="148" y="54" width="38" height="10" rx="5" fill="{pal["soft"]}" opacity="0.7"/>
      <!-- Small fee coins dropping at each gate -->
      {"".join(f'<circle cx="{x + 5}" cy="{344}" r="6" fill="{pal["muted"]}" opacity="0.65"/><circle cx="{x + 5}" cy="{326}" r="5" fill="{pal["muted"]}" opacity="0.4"/>' for x in (260, 420, 570))}
    ''')


def _s052_03(pal: dict) -> str:
    """Le bolle si ripetono: 1600s tulip bulb bubble vs modern iridescent dot bubble."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Tulip bulb mania -->
      <g transform="translate(200, 210)">
        {halo(0, -44, 108, pal["accent"], 0.34, 0.12)}
        <path d="M -132 134 C -84 128 -48 80 -30 -8 C -18 -72 16 -72 28 -8 C 46 80 76 130 120 134"
              fill="none" stroke="{pal["soft"]}" stroke-width="3.5" stroke-dasharray="6 6" opacity="0.6"/>
        <!-- Tulip stem & leaves -->
        <line x1="0" y1="142" x2="0" y2="-16" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <path d="M 0 118 Q -58 84 -42 26 Q -18 68 0 100" fill="{pal["muted"]}"/>
        <path d="M 0 118 Q 58 84 42 26 Q 18 68 0 100" fill="{pal["muted"]}"/>
        <!-- Tulip flower -->
        <path d="M -42 -42 C -48 6 48 6 42 -42 L 22 -24 L 0 -64 L -22 -24 Z" fill="{pal["accent"]}"/>
        <!-- Burst ring above -->
        <circle cx="0" cy="-48" r="78" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="8 8" opacity="0.32"/>
      </g>
      <!-- RIGHT: Repeating modern sphere bubble popping -->
      <g transform="translate(600, 210)">
        {halo(0, -44, 108, pal["accent"], 0.42, 0.14)}
        <path d="M -132 134 C -84 128 -48 80 -30 -8 C -18 -72 16 -72 28 -8 C 46 80 76 130 120 134"
              fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6" opacity="0.72"/>
        <!-- Giant glossy bubble -->
        <circle cx="0" cy="-32" r="68" fill="{pal["accent_soft"]}" fill-opacity="0.35" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <path d="M -38 -58 A 48 48 0 0 1 -6 -82" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.75"/>
        <!-- Pop spikes -->
        <line x1="66" y1="-84" x2="88" y2="-102" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="78" y1="-54" x2="104" y2="-58" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="56" y1="-102" x2="66" y2="-126" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <!-- Falling coins underneath -->
        <circle cx="-18" cy="76" r="10" fill="{pal["accent"]}"/>
        <circle cx="22" cy="96" r="8" fill="{pal["cream"]}" opacity="0.7"/>
        <circle cx="-4" cy="118" r="7" fill="{pal["accent"]}" opacity="0.6"/>
      </g>
    ''')


def _s052_04(pal: dict) -> str:
    """Diversificare riduce il rischio: island with sun-hotel & rain-umbrella factory."""
    return wrap_svg(f'''
      <!-- Calm ocean base -->
      <rect x="0" y="316" width="800" height="134" fill="{pal["shadow"]}" opacity="0.68"/>
      <path d="M 0 316 Q 66 306 132 316 T 264 316 T 396 316 T 528 316 T 660 316 T 800 316"
            fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.35"/>
      <!-- Island landmass -->
      <path d="M 88 316 Q 190 250 400 264 Q 610 250 712 316 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Divider between weather halves -->
      <line x1="400" y1="54" x2="400" y2="276" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 7" opacity="0.28"/>
      <!-- LEFT: Sunny sky & beach hotel -->
      <g transform="translate(226, 118)">
        {halo(0, 0, 56, pal["accent"], 0.45, 0.22)}
        <circle cx="0" cy="0" r="28" fill="{pal["accent"]}"/>
        {"".join(f'<line x1="{40 * math.cos(math.radians(a)):.1f}" y1="{40 * math.sin(math.radians(a)):.1f}" x2="{52 * math.cos(math.radians(a)):.1f}" y2="{52 * math.sin(math.radians(a)):.1f}" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>' for a in range(0, 360, 45))}
      </g>
      <g transform="translate(178, 198)">
        <rect x="0" y="0" width="96" height="92" rx="6" fill="{pal["cream"]}"/>
        <polygon points="-10,0 48,-24 106,0" fill="{pal["accent"]}"/>
        <rect x="18" y="18" width="16" height="16" rx="2" fill="{pal["shadow"]}"/>
        <rect x="62" y="18" width="16" height="16" rx="2" fill="{pal["shadow"]}"/>
        <rect x="18" y="46" width="16" height="16" rx="2" fill="{pal["shadow"]}"/>
        <rect x="62" y="46" width="16" height="16" rx="2" fill="{pal["shadow"]}"/>
        <rect x="38" y="64" width="20" height="28" rx="3" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: Rainy cloud & umbrella -->
      <g transform="translate(574, 110)">
        <path d="M -52 16 Q -62 -16 -28 -20 Q -12 -46 22 -30 Q 58 -30 56 8 Q 66 24 44 26 L -40 26 Q -56 26 -52 16 Z" fill="{pal["soft"]}"/>
        {"".join(f'<line x1="{rx}" y1="36" x2="{rx - 8}" y2="62" stroke="{pal["cream"]}" stroke-width="2.6" stroke-linecap="round" opacity="0.68"/>' for rx in (-34, -8, 18, 42))}
      </g>
      <g transform="translate(574, 248)">
        <path d="M -68 0 A 68 58 0 0 1 68 0 Z" fill="{pal["accent"]}"/>
        <path d="M -68 0 A 22 14 0 0 1 -24 0 A 24 14 0 0 1 24 0 A 22 14 0 0 1 68 0" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M 0 0 L 0 42 Q 0 54 -14 54" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Steady golden combined balance line across bottom -->
      <line x1="112" y1="368" x2="688" y2="368" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="226" cy="368" r="10" fill="{pal["cream"]}"/>
      <circle cx="400" cy="368" r="13" fill="{pal["accent"]}"/>
      <circle cx="574" cy="368" r="10" fill="{pal["cream"]}"/>
    ''')


def _s052_05(pal: dict) -> str:
    """L'età decide il mix: two passengers on train facing same market storm."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Train carriage outer frame -->
      <rect x="64" y="64" width="672" height="296" rx="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Panoramic window showing plunging market storm -->
      <rect x="108" y="96" width="584" height="122" rx="18" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <polyline points="124,124 220,152 296,136 372,188 452,168 532,202 612,172 674,196"
                fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
      <!-- Center carriage pillar -->
      <line x1="400" y1="96" x2="400" y2="360" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.28"/>
      <!-- Left seat: young passenger with long horizon rising arrow -->
      <g transform="translate(246, 260)">
        <rect x="-54" y="18" width="108" height="58" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        {figure(0, -40, pal["cream"], 0.62)}
        <path d="M -86 92 C -26 88 24 62 96 36" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="108,32 82,28 88,48" fill="{pal["accent"]}"/>
      </g>
      <!-- Right seat: near-retirement passenger protecting solid house/shield -->
      <g transform="translate(554, 260)">
        <rect x="-54" y="18" width="108" height="58" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        {figure(-18, -40, pal["soft"], 0.62)}
        {halo(42, 4, 42, pal["accent"], 0.45, 0.16)}
        <polygon points="42,-28 70,-8 70,28 14,28 14,-8" fill="{pal["accent"]}"/>
        <rect x="34" y="8" width="16" height="20" rx="2" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s052_06(pal: dict) -> str:
    """Ribilanciare con regolarità: tilted overgrown wheel gently rebalanced to symmetry."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: Unbalanced tilted pie -->
      <g transform="translate(204, 214)">
        <circle cx="0" cy="0" r="106" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Giant swollen accent wedge -->
        <path d="M 0 0 L 0 -106 A 106 106 0 1 1 -88 58 Z" fill="{pal["accent"]}" opacity="0.88"/>
        <!-- Small squeezed slice -->
        <path d="M 0 0 L -88 58 A 106 106 0 0 1 0 -106 Z" fill="{pal["cream"]}" opacity="0.88"/>
        <circle cx="0" cy="0" r="24" fill="{pal["bg_dark"]}"/>
        <!-- Warning tilt arc -->
        <path d="M 92 -94 A 132 132 0 0 1 128 24" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      </g>
      <!-- Center rebalance arrows -->
      <path d="M 342 192 Q 400 156 458 192" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="470,198 446,198 456,178" fill="{pal["accent"]}"/>
      <path d="M 458 244 Q 400 280 342 244" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
      <!-- RIGHT: Balanced crisp 50/50 harmonic wheel -->
      <g transform="translate(596, 214)">
        {halo(0, 0, 128, pal["accent"], 0.35, 0.12)}
        <path d="M 0 0 L 0 -106 A 106 106 0 0 1 0 106 Z" fill="{pal["accent"]}"/>
        <path d="M 0 0 L 0 106 A 106 106 0 0 1 0 -106 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="-108" x2="0" y2="108" stroke="{pal["bg_dark"]}" stroke-width="5"/>
        <circle cx="0" cy="0" r="28" fill="{pal["bg_dark"]}"/>
        {checkmark(0, 0, 22, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s052_07(pal: dict) -> str:
    """Castelli in aria e valore intrinseco: floating cloud castle vs solid gem vault."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Castle in the air + crowd eyes looking up -->
      <g transform="translate(200, 174)">
        <path d="M -88 32 Q -96 -6 -58 -12 Q -38 -42 2 -28 Q 42 -42 62 -12 Q 96 -6 88 32 Z" fill="{pal["soft"]}" opacity="0.72"/>
        <!-- Spires -->
        <rect x="-48" y="-64" width="24" height="58" fill="{pal["cream"]}" opacity="0.82"/>
        <polygon points="-52,-64 -36,-96 -20,-64" fill="{pal["accent"]}" opacity="0.85"/>
        <rect x="-14" y="-82" width="28" height="76" fill="{pal["cream"]}" opacity="0.9"/>
        <polygon points="-18,-82 0,-122 18,-82" fill="{pal["accent"]}"/>
        <rect x="24" y="-64" width="24" height="58" fill="{pal["cream"]}" opacity="0.82"/>
        <polygon points="20,-64 36,-96 52,-64" fill="{pal["accent"]}" opacity="0.85"/>
        <!-- Crowd eye silhouettes below watching each other -->
        {"".join(f'<g transform="translate({ex}, 126)"><ellipse cx="0" cy="0" rx="22" ry="12" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/><circle cx="0" cy="0" r="6" fill="{pal["cream"]}" opacity="0.6"/></g>' for ex in (-82, 0, 82))}
      </g>
      <!-- RIGHT: Solid grounded foundation & glowing intrinsic gem -->
      <g transform="translate(600, 224)">
        {halo(0, -44, 96, pal["accent"], 0.45, 0.16)}
        <!-- Foundation bricks -->
        <rect x="-112" y="88" width="224" height="32" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="-86" y="48" width="172" height="40" rx="4" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="-30" y1="48" x2="-30" y2="88" stroke="{pal["cream"]}" stroke-width="2"/>
        <line x1="30" y1="48" x2="30" y2="88" stroke="{pal["cream"]}" stroke-width="2"/>
        <!-- Glowing diamond gem -->
        <polygon points="-46,-74 46,-74 74,-34 0,34 -74,-34" fill="{pal["accent"]}"/>
        <polygon points="-46,-74 46,-74 22,-34 -22,-34" fill="{pal["cream"]}" opacity="0.38"/>
        <polygon points="0,34 -22,-34 22,-34" fill="{pal["cream"]}" opacity="0.22"/>
      </g>
    ''')


def _s052_08(pal: dict) -> str:
    """L'analisi tecnica non batte il caso: coin flip generating fake chart pattern."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Flipping coin arc on left -->
      <g transform="translate(174, 152)">
        {halo(0, -28, 58, pal["accent"], 0.42, 0.16)}
        <ellipse cx="0" cy="-28" rx="34" ry="18" transform="rotate(-18 0 -28)" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -28 118 Q -42 36 -12 0" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
        <path d="M 14 2 C 52 38 78 68 122 86" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      </g>
      <!-- Chart sheet with random jagged walk -->
      <rect x="292" y="76" width="420" height="266" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polyline points="326,286 362,248 398,272 434,186 468,218 504,132 542,198 578,166 614,228 652,188 686,210"
                fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>
      <!-- Phantom dashed trend triangles drawn over noise -->
      <polygon points="434,186 504,132 578,166" fill="{pal["accent"]}" fill-opacity="0.18" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 5"/>
      <!-- Magnifying glass inspecting pure noise -->
      <g transform="translate(534, 210)">
        <circle cx="0" cy="0" r="68" fill="{pal["bg_mid"]}" fill-opacity="0.25" stroke="{pal["accent"]}" stroke-width="7"/>
        <line x1="48" y1="48" x2="108" y2="108" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
      </g>
      <!-- Little random flip dots beneath sheet -->
      {"".join(f'<circle cx="{x}" cy="364" r="6" fill="{pal["accent"] if i % 2 == 0 else pal["muted"]}"/>' for i, x in enumerate(range(330, 690, 44)))}
    ''')


def _s052_09(pal: dict) -> str:
    """I limiti dell'analisi fondamentale: spotless balance sheet tilted by surprise wave."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Spotless tilted ledger / report sheet -->
      <g transform="translate(300, 224) rotate(-8)">
        <rect x="-152" y="-128" width="248" height="264" rx="12" fill="{pal["cream"]}"/>
        <rect x="-124" y="-96" width="128" height="16" rx="4" fill="{pal["shadow"]}"/>
        {"".join(f'<rect x="-124" y="{y}" width="{w}" height="10" rx="4" fill="{pal["muted"]}" opacity="0.6"/>' for y, w in ((-58, 192), (-32, 164), (-6, 184), (20, 146)))}
        <rect x="-124" y="56" width="192" height="52" rx="6" fill="{pal["accent"]}" opacity="0.22"/>
        {checkmark(42, 82, 18, pal["accent"], pal["cream"])}
      </g>
      <!-- Incoming sudden lightning / surprise gear storm from right -->
      <g transform="translate(596, 198)">
        {halo(0, 0, 108, pal["accent"], 0.45, 0.16)}
        {gear(0, 0, 74, 56, 10, pal["shadow"], pal["bg_dark"], pal["accent"])}
        <!-- Surprise bolt splitting past forecast -->
        <polygon points="-24,-88 22,-88 -4,-14 34,-14 -32,88 -8,14 -42,14" fill="{pal["accent"]}"/>
      </g>
      <!-- Forecast cone dashed lines shattering outward -->
      <line x1="420" y1="158" x2="508" y2="112" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.5"/>
      <line x1="420" y1="242" x2="508" y2="288" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.5"/>
    ''')


def _s052_10(pal: dict) -> str:
    """La finanza comportamentale e i tuoi bias: cashing tiny win vs clinging to anchor."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Tiny rising gain grabbed prematurely into jar -->
      <g transform="translate(200, 210)">
        <polyline points="-110,94 -54,48 0,14 58,-34" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.55"/>
        {jar(-56, -8, 112, 138, pal["cream"], pal["shadow"], False)}
        {halo(0, 48, 38, pal["accent"], 0.5, 0.2)}
        <circle cx="0" cy="52" r="18" fill="{pal["accent"]}"/>
        <polygon points="0,34 10,50 -10,50" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Heavy plunging anchor held stubbornly -->
      <g transform="translate(600, 178)">
        <polyline points="-110,-62 -52,-18 0,24 0,98" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
        <circle cx="0" cy="-24" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="9"/>
        <line x1="0" y1="0" x2="0" y2="112" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <line x1="-44" y1="24" x2="44" y2="24" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <path d="M -68 74 Q 0 156 68 74" fill="none" stroke="{pal["accent"]}" stroke-width="13" stroke-linecap="round"/>
        <polygon points="-82,58 -52,66 -70,92" fill="{pal["accent"]}"/>
        <polygon points="82,58 52,66 70,92" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s052_11(pal: dict) -> str:
    """Il piano di accumulo doma le emozioni: steady equal drops across volatile waves."""
    xs = [110, 206, 302, 398, 494, 590, 686]
    ys = [156, 268, 128, 294, 148, 252, 172]
    wave = "M 64 218 C 110 100 164 316 206 268 C 254 214 260 100 302 128 C 350 160 356 322 398 294 C 446 262 452 114 494 148 C 542 186 552 292 590 252 C 636 204 654 142 736 172"
    drops = []
    for i, (x, y) in enumerate(zip(xs, ys)):
        # More coins when price is lower (larger y)
        count = 3 if y > 240 else (2 if y > 165 else 1)
        drops.append(f'<line x1="{x}" y1="68" x2="{x}" y2="{y - 16}" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="4 6" opacity="0.45"/>')
        drops.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{pal["accent"]}"/>')
        for k in range(count):
            drops.append(f'<rect x="{x - 20}" y="{352 - k * 16}" width="40" height="12" rx="4" fill="{pal["accent"] if k == count - 1 else pal["cream"]}" opacity="0.9"/>')
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Wild market wave -->
      <path d="{wave}" fill="none" stroke="{pal["soft"]}" stroke-width="4.5" stroke-linecap="round" opacity="0.68"/>
      <!-- Calm smooth average line cutting through middle -->
      <line x1="64" y1="208" x2="736" y2="208" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <!-- Equal interval bar top -->
      <rect x="92" y="54" width="612" height="14" rx="7" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="1.8"/>
      {"".join(drops)}
    ''')


def _s052_12(pal: dict) -> str:
    """Oltre il beta: il vero rischio: twin dials diverging wildly during a crisis trough."""
    return wrap_svg(f'''
      <!-- Calm upper zone vs crisis lower zone -->
      <rect x="0" y="218" width="800" height="232" fill="{pal["shadow"]}" opacity="0.58"/>
      <line x1="0" y1="218" x2="800" y2="218" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="8 8" opacity="0.35"/>
      <!-- Twin identical beta dials above -->
      <g transform="translate(242, 128)">
        <path d="M -70 28 A 70 70 0 0 1 70 28" fill="none" stroke="{pal["muted"]}" stroke-width="14" stroke-linecap="round"/>
        <path d="M -70 28 A 70 70 0 0 1 0 -42" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="0" y1="28" x2="0" y2="-28" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="0" cy="28" r="10" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(558, 128)">
        <path d="M -70 28 A 70 70 0 0 1 70 28" fill="none" stroke="{pal["muted"]}" stroke-width="14" stroke-linecap="round"/>
        <path d="M -70 28 A 70 70 0 0 1 0 -42" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="0" y1="28" x2="0" y2="-28" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="0" cy="28" r="10" fill="{pal["cream"]}"/>
      </g>
      <!-- Equals sign between gauges -->
      <line x1="378" y1="118" x2="422" y2="118" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="378" y1="138" x2="422" y2="138" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Downward crisis arrows -->
      <line x1="242" y1="184" x2="242" y2="256" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 5" opacity="0.6"/>
      <line x1="558" y1="184" x2="558" y2="256" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5" opacity="0.8"/>
      <!-- Left below: steady raft holding firm in crisis -->
      <g transform="translate(242, 312)">
        {halo(0, -4, 62, pal["accent"], 0.35, 0.14)}
        <path d="M -92 26 Q 0 10 92 26" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="-58" y="-26" width="116" height="44" rx="10" fill="{pal["cream"]}"/>
        {checkmark(0, -4, 16, pal["accent"], pal["cream"])}
      </g>
      <!-- Right below: cracked block sinking steeply -->
      <g transform="translate(558, 336) rotate(14)">
        <polygon points="-58,-34 6,-34 -10,0 14,34 -58,34" fill="{pal["muted"]}" opacity="0.72"/>
        <polygon points="18,-34 62,-34 62,34 26,34 4,0" fill="{pal["accent"]}" opacity="0.88"/>
      </g>
      <path d="M 456 266 Q 558 292 660 266" fill="none" stroke="{pal["muted"]}" stroke-width="3" opacity="0.5"/>
    ''')


# ---------------------------------------------------------------------------
# Book 63 — Lettere a Lucilio (12 scenes)
# ---------------------------------------------------------------------------

def _s063_01(pal: dict) -> str:
    """La vita non è breve, la sprechiamo: guarded purse vs leaking hourglass."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Fiercely guarded coin pouch -->
      <g transform="translate(200, 214)">
        {halo(0, 12, 102, pal["cream"], 0.25, 0.08)}
        <path d="M -52 -54 C -18 -36 18 -36 52 -54 L 38 -20 C 78 6 88 92 0 104 C -88 92 -78 6 -38 -20 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="-42" y1="-20" x2="42" y2="-20" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Protective shield emblem -->
        <path d="M -28 18 L 28 18 L 28 52 Q 0 82 -28 52 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: Hourglass leaking precious golden drops away -->
      <g transform="translate(600, 210)">
        {halo(0, 0, 108, pal["accent"], 0.36, 0.12)}
        <rect x="-72" y="-114" width="144" height="16" rx="6" fill="{pal["cream"]}"/>
        <rect x="-72" y="98" width="144" height="16" rx="6" fill="{pal["cream"]}"/>
        <path d="M -56 -98 C -56 -30 -12 -14 -12 0 C -12 14 -56 30 -56 98 L 56 98 C 56 30 12 14 12 0 C 12 -14 56 -30 56 -98 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <polygon points="-44,-82 44,-82 10,-16 -10,-16" fill="{pal["accent"]}"/>
        <!-- Leaking sparks escaping sideways into empty notification rings -->
        <path d="M 38 6 Q 82 -8 106 -42" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="4 6"/>
        <circle cx="114" cy="-52" r="14" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="114" cy="-52" r="5" fill="{pal["accent"]}"/>
        <path d="M 46 34 Q 88 46 118 28" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.55"/>
        <circle cx="128" cy="24" r="10" fill="{pal["muted"]}"/>
      </g>
    ''')


def _s063_02(pal: dict) -> str:
    """Soffriamo più nella fantasia: tiny envelope casting monstrous storm shadow."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Huge menacing imagined shadow cloud towering above -->
      <path d="M 192 276 C 118 196 154 68 278 62 C 334 24 448 28 492 78 C 584 60 662 128 622 214 C 668 258 614 316 544 312 Z"
            fill="{pal["shadow"]}" opacity="0.92" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Jagged anxiety lightning inside shadow -->
      <polyline points="354,96 322,158 374,158 334,232" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linejoin="round" opacity="0.65"/>
      <polyline points="484,116 462,162 498,162 468,214" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linejoin="round" opacity="0.5"/>
      <!-- Light beam illuminating the small real object -->
      <polygon points="178,342 368,298 634,376 178,376" fill="{pal["cream"]}" opacity="0.08"/>
      <!-- Tiny harmless real letter envelope -->
      <g transform="translate(520, 326)">
        {halo(0, 0, 56, pal["accent"], 0.45, 0.2)}
        <rect x="-46" y="-28" width="92" height="56" rx="6" fill="{pal["cream"]}"/>
        <polyline points="-44,-26 0,6 44,-26" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
      </g>
      <!-- Calm seated figure below left -->
      {figure(236, 224, pal["cream"], 0.72)}
    ''')


def _s063_03(pal: dict) -> str:
    """Allenati alla difficoltà: simple bowl, water pitcher & cloak dissolving fear shadow."""
    return wrap_svg(f'''
      {floor_band(pal, 358)}
      <!-- Subtle dissolved jagged shadow behind -->
      <path d="M 164 358 L 204 128 L 278 184 L 352 96 L 434 176 L 512 108 L 584 192 L 636 358 Z"
            fill="{pal["shadow"]}" opacity="0.45"/>
      <!-- Warm halo illuminating calm essential still life -->
      {halo(400, 248, 174, pal["accent"], 0.36, 0.12)}
      <!-- Minimalist clay water pitcher -->
      <g transform="translate(274, 248)">
        <path d="M -24 -76 L 24 -76 L 18 -46 C 58 -24 58 68 38 110 L -38 110 C -58 68 -58 -24 -18 -46 Z" fill="{pal["cream"]}"/>
        <path d="M 28 -36 Q 68 -36 68 6 Q 68 48 38 56" fill="none" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <ellipse cx="0" cy="-76" rx="26" ry="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Simple ceramic bowl -->
      <g transform="translate(466, 304)">
        <path d="M -78 -14 L 78 -14 C 72 42 42 54 0 54 C -42 54 -72 42 -78 -14 Z" fill="{pal["accent"]}"/>
        <ellipse cx="0" cy="-14" rx="78" ry="12" fill="{pal["cream"]}"/>
      </g>
      <!-- Folded plain tunic/cloak stack -->
      <g transform="translate(612, 316)">
        <rect x="-54" y="-12" width="108" height="24" rx="8" fill="{pal["soft"]}"/>
        <rect x="-60" y="14" width="120" height="28" rx="8" fill="{pal["cream"]}" opacity="0.88"/>
      </g>
      {star4(400, 128, 16, pal["accent"])}
    ''')


def _s063_04(pal: dict) -> str:
    """Pochi libri, letti a fondo: shallow uprooted sprouts vs one book with deep roots."""
    return wrap_svg(f'''
      {floor_band(pal, 268)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Many shallow uprooted sprouts / books -->
      {"".join(
          f'<g transform="translate({x}, 256)" opacity="0.62">'
          f'<polygon points="-24,0 24,0 18,32 -18,32" fill="{pal["muted"]}"/>'
          f'<line x1="0" y1="0" x2="0" y2="-46" stroke="{pal["cream"]}" stroke-width="3.5"/>'
          f'<ellipse cx="-14" cy="-36" rx="14" ry="7" transform="rotate(-30 -14 -36)" fill="{pal["soft"]}"/>'
          f'<ellipse cx="14" cy="-36" rx="14" ry="7" transform="rotate(30 14 -36)" fill="{pal["soft"]}"/>'
          f'<path d="M -8 32 Q -14 48 -4 52" fill="none" stroke="{pal["muted"]}" stroke-width="2"/>'
          f'<path d="M 8 32 Q 14 48 4 52" fill="none" stroke="{pal["muted"]}" stroke-width="2"/>'
          f'</g>'
          for x in (118, 200, 282)
      )}
      <!-- RIGHT: One single open book growing deep glowing roots below -->
      <g transform="translate(596, 252)">
        {halo(0, -56, 86, pal["accent"], 0.38, 0.14)}
        <!-- Deep sprawling glowing roots underneath ground -->
        <path d="M 0 16 C -10 68 -86 78 -118 134" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 0 16 C -22 84 -32 122 -52 156" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 0 16 C 12 76 14 118 28 164" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 0 16 C 36 68 88 84 116 140" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Open book -->
        <path d="M -88 -24 Q -42 -42 0 -16 Q 42 -42 88 -24 L 88 12 Q 42 -6 0 18 Q -42 -6 -88 12 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="-16" x2="0" y2="18" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Flourishing single crown sprout rising upward -->
        <line x1="0" y1="-18" x2="0" y2="-112" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <ellipse cx="-26" cy="-76" rx="24" ry="12" transform="rotate(-32 -26 -76)" fill="{pal["accent"]}"/>
        <ellipse cx="26" cy="-76" rx="24" ry="12" transform="rotate(32 26 -76)" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-120" r="14" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s063_05(pal: dict) -> str:
    """Scegli gli amici con cura: toxic spiky orbit vs warm luminous orbit."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Central figure dulled by spiky dark complaining orbits -->
      <g transform="translate(200, 214)">
        <circle cx="0" cy="0" r="118" fill="none" stroke="{pal["muted"]}" stroke-width="1.8" stroke-dasharray="5 7" opacity="0.35"/>
        <circle cx="0" cy="0" r="38" fill="{pal["muted"]}"/>
        {"".join(
            f'<polygon points="{cx},{cy - 22} {cx + 8},{cy - 8} {cx + 22},{cy - 10} {cx + 12},{cy + 4} {cx + 20},{cy + 20} {cx + 2},{cy + 12} {cx - 12},{cy + 22} {cx - 10},{cy + 6} {cx - 22},{cy - 2} {cx - 8},{cy - 8}" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>'
            for cx, cy in ((0, -108), (-102, 54), (102, 54))
        )}
      </g>
      <!-- RIGHT: Central figure glowing brightly inside warm harmonious orbit -->
      <g transform="translate(600, 214)">
        {halo(0, 0, 118, pal["accent"], 0.42, 0.14)}
        <circle cx="0" cy="0" r="42" fill="{pal["accent"]}"/>
        {"".join(
            f'<line x1="0" y1="0" x2="{cx}" y2="{cy}" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.55"/>'
            f'<circle cx="{cx}" cy="{cy}" r="22" fill="{pal["cream"]}"/>'
            for cx, cy in ((0, -108), (-102, 54), (102, 54))
        )}
      </g>
    ''')


def _s063_06(pal: dict) -> str:
    """L'esame della sera: arched night window, dimmed lamp, journal & calm star."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Arched bedroom window looking at night sky -->
      <path d="M 272 344 L 272 152 A 128 118 0 0 1 528 152 L 528 344 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Crescent moon -->
      <g transform="translate(442, 134)">
        <circle cx="0" cy="0" r="34" fill="{pal["cream"]}"/>
        <circle cx="14" cy="-10" r="30" fill="{pal["shadow"]}"/>
      </g>
      {star4(344, 120, 11, pal["accent"])}
      {star4(388, 174, 8, pal["cream"])}
      <!-- Window sill -->
      <rect x="248" y="334" width="304" height="16" rx="5" fill="{pal["cream"]}"/>
      <!-- Calm open journal resting in moonlight -->
      <g transform="translate(400, 312)">
        <path d="M -78 -12 Q -38 -24 0 -8 Q 38 -24 78 -12 L 78 22 Q 38 10 0 24 Q -38 10 -78 22 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="-8" x2="0" y2="24" stroke="{pal["accent"]}" stroke-width="4"/>
      </g>
      <!-- Bedside quiet lamp on left -->
      <g transform="translate(152, 244)">
        {halo(0, -14, 72, pal["accent"], 0.35, 0.14)}
        <polygon points="-32,-38 32,-38 48,14 -48,14" fill="{pal["accent"]}"/>
        <rect x="-6" y="14" width="12" height="72" fill="{pal["cream"]}"/>
        <rect x="-34" y="86" width="68" height="14" rx="5" fill="{pal["cream"]}"/>
      </g>
      <!-- Small glowing reflection orb on right -->
      <g transform="translate(652, 252)">
        {halo(0, 0, 56, pal["accent"], 0.42, 0.14)}
        <circle cx="0" cy="0" r="26" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        {checkmark(0, 0, 18, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s063_07(pal: dict) -> str:
    """Nessun vento aiuta senza porto: drifting sailboat vs glowing lighthouse harbor."""
    return wrap_svg(f'''
      <!-- Sea horizon -->
      <rect x="0" y="294" width="800" height="156" fill="{pal["shadow"]}" opacity="0.65"/>
      <path d="M 0 294 Q 80 282 160 294 T 320 294 T 480 294 T 640 294 T 800 294"
            fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <!-- Contradictory swirling wind arcs on left -->
      <path d="M 96 120 Q 178 88 228 134" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="6 6" stroke-linecap="round"/>
      <path d="M 278 184 Q 204 222 132 192" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="6 6" stroke-linecap="round"/>
      <!-- Sailboat sailing decisively toward lighthouse -->
      <g transform="translate(274, 294)">
        <polygon points="-76,0 76,0 52,32 -52,32" fill="{pal["cream"]}"/>
        <line x1="0" y1="0" x2="0" y2="-154" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="6,-144 6,-22 86,-22" fill="{pal["accent"]}"/>
        <polygon points="-6,-124 -6,-22 -64,-22" fill="{pal["soft"]}"/>
      </g>
      <!-- Lighthouse beam guiding straight path across sea -->
      <polygon points="622,124 316,74 316,204" fill="{pal["accent"]}" opacity="0.18"/>
      <!-- Distant rocky cape & lighthouse -->
      <path d="M 526 294 Q 604 246 734 294 Z" fill="{pal["bg_mid"]}"/>
      <g transform="translate(622, 268)">
        {halo(0, -148, 76, pal["accent"], 0.45, 0.2)}
        <polygon points="-28,0 28,0 18,-126 -18,-126" fill="{pal["cream"]}"/>
        <rect x="-24" y="-82" width="48" height="22" fill="{pal["accent"]}"/>
        <rect x="-18" y="-158" width="36" height="32" rx="4" fill="{pal["accent"]}"/>
        <polygon points="-24,-158 0,-182 24,-158" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s063_08(pal: dict) -> str:
    """Il viaggio non ti cambia: curved globe path where traveler carries the same heavy cloud."""
    return wrap_svg(f'''
      <!-- Huge curved globe horizon -->
      <circle cx="400" cy="708" r="410" fill="{pal["shadow"]}" opacity="0.65" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Distant city monument silhouettes along the curve -->
      <polygon points="154,370 174,300 194,370" fill="{pal["muted"]}" opacity="0.45"/>
      <rect x="576" y="302" width="24" height="58" fill="{pal["muted"]}" opacity="0.45"/>
      <rect x="610" y="274" width="32" height="86" fill="{pal["muted"]}" opacity="0.45"/>
      <!-- Dotted travel loop arc behind -->
      <path d="M 164 268 Q 400 76 636 268" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 8" opacity="0.65"/>
      <!-- Three repetitions of the exact same traveler + heavy cloud -->
      <g transform="translate(184, 240)" opacity="0.42">
        {figure(0, -10, pal["soft"], 0.45)}
        <path d="M -28 -44 Q -32 -66 -12 -66 Q 0 -80 18 -68 Q 34 -64 28 -44 Z" fill="{pal["muted"]}"/>
      </g>
      <g transform="translate(400, 196)">
        {halo(0, -56, 66, pal["accent"], 0.35, 0.14)}
        {figure(0, -10, pal["cream"], 0.62)}
        <!-- Same persistent heavy cloud tethered to traveler -->
        <line x1="0" y1="-34" x2="0" y2="-56" stroke="{pal["accent"]}" stroke-width="3"/>
        <path d="M -42 -60 Q -48 -88 -18 -90 Q 0 -108 26 -92 Q 48 -86 42 -60 Z" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(616, 240)" opacity="0.42">
        {figure(0, -10, pal["soft"], 0.45)}
        <path d="M -28 -44 Q -32 -66 -12 -66 Q 0 -80 18 -68 Q 34 -64 28 -44 Z" fill="{pal["muted"]}"/>
      </g>
    ''')


def _s063_09(pal: dict) -> str:
    """La folla abbassa lo sguardo: roaring amphitheater arches behind calm departing figure."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Amphitheater curved arena tiers on left -->
      <g transform="translate(68, 72)">
        <rect x="0" y="0" width="444" height="300" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        {"".join(f'<path d="M 32 {y} Q 222 {y - 34} 412 {y}" fill="none" stroke="{pal["muted"]}" stroke-width="3" opacity="0.45"/>' for y in (94, 152, 210, 268))}
        <!-- Chaotic crowd silhouette dots inside -->
        {"".join(f'<circle cx="{76 + c * 42}" cy="{76 + r * 54 + (c % 2) * 8}" r="10" fill="{pal["muted"] if (r + c) % 3 else pal["soft"]}" opacity="0.65"/>' for r in range(3) for c in range(8))}
        <!-- Harsh clashing X sparks in center arena -->
        <line x1="176" y1="224" x2="268" y2="274" stroke="{pal["accent"]}" stroke-width="4" opacity="0.5"/>
        <line x1="268" y1="224" x2="176" y2="274" stroke="{pal["accent"]}" stroke-width="4" opacity="0.5"/>
      </g>
      <!-- Open serene arch exit on right -->
      <path d="M 556 372 L 556 144 A 92 92 0 0 1 740 144 L 740 372 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {halo(648, 224, 98, pal["accent"], 0.42, 0.16)}
      {figure(648, 178, pal["cream"], 0.88)}
    ''')


def _s063_10(pal: dict) -> str:
    """Povero è chi desidera troppo: modest warm cottage vs towering restless mansion."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Modest peaceful cottage bathed in warm glow -->
      <g transform="translate(200, 270)">
        {halo(0, -18, 108, pal["accent"], 0.36, 0.16)}
        <rect x="-78" y="-34" width="156" height="132" rx="6" fill="{pal["cream"]}"/>
        <polygon points="-98,-30 0,-108 98,-30" fill="{pal["accent"]}"/>
        <!-- Warm glowing windows & doorway -->
        <rect x="-50" y="2" width="32" height="32" rx="4" fill="{pal["accent"]}"/>
        <rect x="18" y="2" width="32" height="32" rx="4" fill="{pal["accent"]}"/>
        <rect x="-18" y="48" width="36" height="50" rx="4" fill="{pal["shadow"]}"/>
      </g>
      <!-- RIGHT: Towering grand house still craving higher floating tier -->
      <g transform="translate(600, 240)">
        <rect x="-102" y="-64" width="204" height="192" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="-112,-64 0,-116 112,-64" fill="{pal["muted"]}" opacity="0.65"/>
        {"".join(f'<rect x="{wx}" y="{wy}" width="26" height="28" rx="3" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>' for wx in (-70, -13, 44) for wy in (-34, 18))}
        <!-- Craving dashed phantom extra floor above -->
        <rect x="-66" y="-178" width="132" height="44" rx="6" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 6"/>
        <line x1="0" y1="-116" x2="0" y2="-134" stroke="{pal["accent"]}" stroke-width="3"/>
        <polygon points="0,-138 -8,-126 8,-126" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s063_11(pal: dict) -> str:
    """Smetti di rimandare la vita: receding horizon of postponed pages vs glowing present dot."""
    pages = []
    for i in range(6):
        sc = 1.0 - i * 0.12
        x = 240 + i * 74
        y = 112 + i * 16
        pages.append(
            f'<rect x="{x}" y="{y}" width="{82 * sc:.1f}" height="{118 * sc:.1f}" rx="8" '
            f'fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="{0.92 - i * 0.13:.2f}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Receding line of postponed 'later' calendar pages -->
      {"".join(pages)}
      <!-- Dashed procrastination arrow skipping forward -->
      <path d="M 164 252 Q 396 42 668 184" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 8"/>
      <polygon points="682,190 658,192 666,170" fill="{pal["muted"]}"/>
      <!-- Radiant golden PRESENT sun right beneath the waiting figure -->
      <g transform="translate(154, 248)">
        {halo(0, 0, 86, pal["accent"], 0.48, 0.22)}
        <circle cx="0" cy="0" r="36" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="14" fill="{pal["cream"]}"/>
      </g>
      {star4(154, 152, 12, pal["cream"])}
    ''')


def _s063_12(pal: dict) -> str:
    """La saggezza va vissuta: ornate empty pedestal speaker vs balanced walker on rocks."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Pedestal megaphone overflowing with decorative chatter -->
      <g transform="translate(200, 224)" opacity="0.72">
        <rect x="-46" y="76" width="92" height="76" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polygon points="-58,0 26,-42 26,42" fill="{pal["muted"]}"/>
        <circle cx="52" cy="-24" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="82" cy="-4" r="10" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="62" cy="22" r="8" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: Grounded figure stepping steadily across real jagged rocks -->
      <g transform="translate(600, 224)">
        {halo(0, -18, 96, pal["accent"], 0.36, 0.14)}
        <!-- Jagged stones -->
        <polygon points="-132,152 -92,98 -42,152" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <polygon points="-38,152 0,88 46,152" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <polygon points="44,152 94,108 134,152" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <!-- Calm balanced figure on apex -->
        {figure(0, -76, pal["cream"], 0.72)}
        <!-- Golden horizontal poise line -->
        <line x1="-68" y1="-16" x2="68" y2="-16" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 72 — Detto, fatto! (10 scenes)
# ---------------------------------------------------------------------------

def _s072_01(pal: dict) -> str:
    """La mente serve per pensare, non per ricordare: tangled head loops emptying into notebook."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Profile head outline filled with swirling loops -->
      <g transform="translate(226, 178)">
        <circle cx="0" cy="0" r="88" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <path d="M -38 -22 C -46 -58 18 -64 24 -22 C 30 16 -30 22 -14 -6 C 2 -32 48 -24 44 12"
              fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="-22" cy="-24" r="6" fill="{pal["accent"]}"/>
        <circle cx="18" cy="-30" r="6" fill="{pal["accent"]}"/>
        <circle cx="26" cy="24" r="6" fill="{pal["accent"]}"/>
      </g>
      <!-- Smooth emptying arc funnel into notebook -->
      <path d="M 326 178 Q 416 178 464 218" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="476,228 450,226 462,204" fill="{pal["accent"]}"/>
      <!-- Crisp lined notebook capturing the 3 loops cleanly -->
      <g transform="translate(578, 224)">
        {halo(0, 0, 114, pal["accent"], 0.32, 0.10)}
        <rect x="-86" y="-114" width="172" height="228" rx="12" fill="{pal["cream"]}"/>
        {"".join(
            f'<circle cx="-50" cy="{y}" r="11" fill="{pal["accent"]}"/>'
            f'<line x1="-26" y1="{y}" x2="58" y2="{y}" stroke="{pal["shadow"]}" stroke-width="7" stroke-linecap="round"/>'
            for y in (-56, 0, 56)
        )}
      </g>
    ''')


def _s072_02(pal: dict) -> str:
    """Cattura tutto: scattered loose scraps converging into one trusted central inbox."""
    sources = [(134, 96, -14), (168, 232, 18), (666, 102, 16), (642, 238, -12), (400, 62, 6)]
    items = []
    for sx, sy, rot in sources:
        items.append(f'<line x1="{sx}" y1="{sy}" x2="400" y2="296" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.55"/>')
        items.append(f'<rect x="{sx - 24}" y="{sy - 16}" width="48" height="32" rx="5" transform="rotate({rot} {sx} {sy})" fill="{pal["cream"]}" opacity="0.88"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {"".join(items)}
      <!-- One single glowing trusted inbox tray -->
      <g transform="translate(400, 304)">
        {halo(0, 0, 104, pal["accent"], 0.45, 0.18)}
        <path d="M -112 -24 L -112 52 Q -112 68 -94 68 L 94 68 Q 112 68 112 52 L 112 -24 L 68 -24 L 52 8 L -52 8 L -68 -24 Z"
              fill="{pal["accent"]}"/>
        <rect x="-82" y="-38" width="164" height="14" rx="5" fill="{pal["cream"]}"/>
        {checkmark(0, 36, 16, pal["cream"], pal["accent"])}
      </g>
    ''')


def _s072_03(pal: dict) -> str:
    """Qual è la prossima azione?: vague heavy cloud breaking into clear first stepping stone."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: giant heavy vague fog boulder -->
      <g transform="translate(214, 210)">
        <path d="M -112 58 C -132 -18 -74 -102 6 -94 C 82 -102 128 -16 112 58 Z"
              fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M -42 -24 C -42 -58 24 -58 14 -18 C 6 -4 -10 2 -10 18" fill="none" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
        <circle cx="-10" cy="36" r="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Arrow breaking fog into concrete physical steps -->
      <line x1="348" y1="268" x2="424" y2="268" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="438,268 416,254 416,282" fill="{pal["accent"]}"/>
      <!-- Right: clear ascending physical stepping stones led by glowing first tile -->
      <g transform="translate(498, 286)">
        {halo(0, -10, 56, pal["accent"], 0.48, 0.22)}
        <rect x="-36" y="-26" width="72" height="32" rx="10" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-10" r="9" fill="{pal["cream"]}"/>
      </g>
      <rect x="568" y="232" width="66" height="28" rx="8" fill="{pal["cream"]}" opacity="0.72"/>
      <rect x="638" y="198" width="66" height="28" rx="8" fill="{pal["cream"]}" opacity="0.5"/>
    ''')


def _s072_04(pal: dict) -> str:
    """La regola dei due minuti: fast glowing arc sending document past tall backlog pile."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall stale backlog stack left behind -->
      <g transform="translate(178, 240)" opacity="0.52">
        {"".join(f'<rect x="-66" y="{y}" width="132" height="24" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>' for y in range(-64, 128, 30))}
      </g>
      <!-- Center glowing minimal 2-minute timer dial -->
      <g transform="translate(400, 214)">
        {halo(0, 0, 108, pal["accent"], 0.42, 0.16)}
        <circle cx="0" cy="0" r="82" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <path d="M 0 -82 A 82 82 0 0 1 68 -44" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="0" y2="-48" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="38" y2="-24" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="8" fill="{pal["cream"]}"/>
      </g>
      <!-- Right: crisp paper plane sent straight out -->
      <g transform="translate(628, 178)">
        <line x1="-112" y1="22" x2="-34" y2="2" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
        <polygon points="-44,-22 72,-48 -4,44 -14,6" fill="{pal["cream"]}"/>
        <polygon points="72,-48 -14,6 -2,24" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s072_05(pal: dict) -> str:
    """Cinque fasi: five smooth interlocking workflow nodes in continuous luminous cycle."""
    cx, cy, R = 400, 224, 126
    nodes = [(cx + R * math.cos(math.radians(-90 + i * 72)), cy + R * math.sin(math.radians(-90 + i * 72))) for i in range(5)]
    edges = "".join(
        f'<line x1="{nodes[i][0]:.1f}" y1="{nodes[i][1]:.1f}" x2="{nodes[(i + 1) % 5][0]:.1f}" y2="{nodes[(i + 1) % 5][1]:.1f}" '
        f'stroke="{pal["accent"]}" stroke-width="4" opacity="0.72"/>'
        for i in range(5)
    )
    circles = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="34" fill="{pal["accent"] if i == 0 else pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{pal["cream"] if i == 0 else pal["accent"]}"/>'
        for i, (x, y) in enumerate(nodes)
    )
    return wrap_svg(f'''
      <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.22"/>
      {halo(cx, cy, 72, pal["accent"], 0.4, 0.14)}
      {edges}
      {circles}
      {checkmark(cx, cy, 28, pal["accent"], pal["cream"])}
    ''')


def _s072_06(pal: dict) -> str:
    """La revisione settimanale: peaceful Friday desk with coffee, closed stacks & sunset."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Calm sunset window behind desk -->
      <rect x="218" y="64" width="364" height="194" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="210" r="68" fill="{pal["accent"]}" opacity="0.88"/>
      <rect x="218" y="210" width="364" height="48" fill="{pal["bg_dark"]}" opacity="0.65"/>
      <!-- Clean desk surface -->
      <rect x="88" y="274" width="624" height="24" rx="8" fill="{pal["cream"]}"/>
      <!-- Left: neatly closed folder stack -->
      <g transform="translate(218, 250)">
        <rect x="-56" y="-22" width="112" height="22" rx="4" fill="{pal["soft"]}"/>
        <rect x="-64" y="0" width="128" height="24" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      </g>
      <!-- Center: serene cleared mat with checkmark -->
      <rect x="334" y="256" width="132" height="18" rx="4" fill="{pal["accent"]}"/>
      {checkmark(400, 212, 22, pal["cream"], pal["accent"])}
      <!-- Right: steaming coffee cup -->
      <g transform="translate(574, 240)">
        <path d="M -28 -24 L 28 -24 L 22 34 L -22 34 Z" fill="{pal["cream"]}"/>
        <path d="M 26 -14 Q 46 -14 46 2 Q 46 18 24 18" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M -10 -36 Q -18 -54 -6 -68" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M 10 -36 Q 18 -54 6 -68" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
    ''')


def _s072_07(pal: dict) -> str:
    """Organizza le azioni per contesto: airport phone showing only matching context actions."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Airport window silhouette behind -->
      <rect x="74" y="58" width="652" height="264" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Minimalist airplane silhouette outside -->
      <g transform="translate(576, 144) rotate(-14)" opacity="0.48">
        <path d="M -64 0 L 64 0 L 76 -6 L 56 -12 L -18 -12 L -46 -46 L -60 -46 L -38 -12 L -64 -12 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Faded irrelevant desktop/wrench circles -->
      <circle cx="196" cy="176" r="32" fill="{pal["muted"]}" opacity="0.24"/>
      <rect x="176" y="160" width="40" height="26" rx="4" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.32"/>
      <circle cx="628" cy="244" r="28" fill="{pal["muted"]}" opacity="0.24"/>
      <!-- Focused glowing mobile phone showing 3 crisp possible items -->
      <g transform="translate(400, 226)">
        {halo(0, 0, 128, pal["accent"], 0.42, 0.16)}
        <rect x="-78" y="-138" width="156" height="276" rx="26" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <rect x="-24" y="-120" width="48" height="8" rx="4" fill="{pal["muted"]}"/>
        {"".join(
            f'<rect x="-56" y="{y}" width="112" height="44" rx="10" fill="{pal["accent"] if i == 0 else pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="1.5"/>'
            f'<circle cx="-34" cy="{y + 22}" r="9" fill="{pal["cream"] if i == 0 else pal["accent"]}"/>'
            f'<line x1="-14" y1="{y + 22}" x2="38" y2="{y + 22}" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>'
            for i, y in enumerate((-78, -18, 42))
        )}
      </g>
    ''')


def _s072_08(pal: dict) -> str:
    """La lista 'In attesa di': parked envelope with calm hourglass clearing head."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Serene clear head circle left -->
      <g transform="translate(182, 224)">
        {halo(0, 0, 78, pal["cream"], 0.28, 0.08)}
        <circle cx="0" cy="0" r="56" fill="{pal["cream"]}" opacity="0.92"/>
        {checkmark(0, 0, 22, pal["accent"], pal["cream"])}
      </g>
      <!-- Dotted waiting handoff line -->
      <line x1="254" y1="224" x2="424" y2="224" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 8"/>
      <!-- Right: Parked Waiting-For tray + calm hourglass -->
      <g transform="translate(566, 224)">
        <rect x="-126" y="-82" width="252" height="164" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Envelope awaiting return -->
        <rect x="-92" y="-32" width="96" height="64" rx="8" fill="{pal["cream"]}"/>
        <polyline points="-90,-30 -44,6 2,-30" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
        <!-- Minimal hourglass beside envelope -->
        <g transform="translate(56, 0)">
          <rect x="-28" y="-44" width="56" height="8" rx="3" fill="{pal["accent"]}"/>
          <rect x="-28" y="36" width="56" height="8" rx="3" fill="{pal["accent"]}"/>
          <polygon points="-22,-36 22,-36 0,0 -22,36 22,36 0,0" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
          <polygon points="-12,-24 12,-24 0,-4" fill="{pal["accent"]}"/>
        </g>
      </g>
    ''')


def _s072_09(pal: dict) -> str:
    """La lista 'Forse un giorno': crisp active list below vs dreamy someday jar above."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Crisp grounded today list -->
      <g transform="translate(200, 228)">
        <rect x="-98" y="-116" width="196" height="232" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        {"".join(
            f'<circle cx="-54" cy="{y}" r="12" fill="{pal["accent"]}"/>'
            f'<line x1="-26" y1="{y}" x2="66" y2="{y}" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>'
            for y in (-54, 0, 54)
        )}
      </g>
      <!-- RIGHT: Dreamy someday jar holding future dreams gently -->
      <g transform="translate(600, 212)">
        {halo(0, -10, 114, pal["accent"], 0.4, 0.14)}
        {jar(-86, -84, 172, 188, pal["accent"], pal["shadow"], True)}
        <!-- Tiny ceramic vase inside -->
        <ellipse cx="-26" cy="48" rx="22" ry="28" fill="{pal["cream"]}"/>
        <rect x="-38" y="8" width="24" height="16" rx="4" fill="{pal["cream"]}"/>
        <!-- Tiny sailboat inside -->
        <polygon points="10,48 56,48 46,66 18,66" fill="{pal["accent"]}"/>
        <polygon points="34,48 34,-6 62,38" fill="{pal["cream"]}"/>
        {star4(0, -34, 14, pal["accent"])}
      </g>
    ''')


def _s072_10(pal: dict) -> str:
    """Pianifica come faresti per una cena: top-down warm round dinner table with flow."""
    seats = [(400, 86), (546, 224), (400, 362), (254, 224)]
    seat_svgs = "".join(
        f'<circle cx="{sx}" cy="{sy}" r="28" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
        f'<circle cx="{sx}" cy="{sy}" r="16" fill="{pal["shadow"]}" opacity="0.25"/>'
        for i, (sx, sy) in enumerate(seats)
    )
    arcs = "".join(
        f'<path d="M {sx} {sy} Q 400 224 {nx} {ny}" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.5"/>'
        for (sx, sy), (nx, ny) in zip(seats, seats[1:] + seats[:1])
    )
    return wrap_svg(f'''
      {halo(400, 224, 186, pal["accent"], 0.28, 0.10)}
      {arcs}
      <!-- Top-down round table -->
      <circle cx="400" cy="224" r="102" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Warm center candle / star centerpiece -->
      {halo(400, 224, 42, pal["accent"], 0.55, 0.22)}
      <circle cx="400" cy="224" r="22" fill="{pal["accent"]}"/>
      {star4(400, 224, 12, pal["cream"])}
      {seat_svgs}
      <!-- Small outer stepping notes orbiting -->
      <circle cx="136" cy="144" r="16" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="664" cy="144" r="16" fill="{pal["accent"]}" opacity="0.82"/>
      <circle cx="136" cy="304" r="16" fill="{pal["accent"]}" opacity="0.82"/>
      <circle cx="664" cy="304" r="16" fill="{pal["cream"]}" opacity="0.72"/>
    ''')


# ---------------------------------------------------------------------------
# Book 93 — The Culture Code (7 scenes)
# ---------------------------------------------------------------------------

def _s093_01(pal: dict) -> str:
    """La sfida degli spaghetti: fallen blueprint vs tall pasta tower with marshmallow."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Strategy whiteboard loops + collapsed flat pasta sticks -->
      <g transform="translate(200, 210)">
        <rect x="-102" y="-114" width="204" height="114" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <path d="M -68 -66 Q -24 -94 14 -58 T 74 -72" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <!-- Collapsed spaghetti + marshmallow flat on floor -->
        <line x1="-88" y1="146" x2="62" y2="128" stroke="{pal["cream"]}" stroke-width="4" opacity="0.65"/>
        <line x1="-42" y1="118" x2="96" y2="148" stroke="{pal["cream"]}" stroke-width="4" opacity="0.55"/>
        <rect x="24" y="122" width="38" height="30" rx="10" fill="{pal["soft"]}"/>
      </g>
      <!-- RIGHT: Tall triumphant crisscross spaghetti tower crowned with marshmallow -->
      <g transform="translate(600, 372)">
        {halo(0, -256, 76, pal["accent"], 0.45, 0.2)}
        <!-- Structural triangles -->
        <line x1="-86" y1="0" x2="0" y2="-234" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="86" y1="0" x2="0" y2="-234" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-58" y1="-76" x2="58" y2="-76" stroke="{pal["accent"]}" stroke-width="4"/>
        <line x1="-36" y1="-142" x2="36" y2="-142" stroke="{pal["accent"]}" stroke-width="4"/>
        <line x1="-86" y1="0" x2="58" y2="-76" stroke="{pal["cream"]}" stroke-width="3" opacity="0.72"/>
        <line x1="86" y1="0" x2="-58" y2="-76" stroke="{pal["cream"]}" stroke-width="3" opacity="0.72"/>
        <!-- Glowing marshmallow on apex -->
        <rect x="-26" y="-278" width="52" height="44" rx="14" fill="{pal["accent"]}"/>
        {star4(0, -256, 12, pal["cream"])}
      </g>
    ''')


def _s093_02(pal: dict) -> str:
    """La mela marcia: dull spreading rings vs warm connector healing the team."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Bad apple radiating dull rings darkening neighbors -->
      <g transform="translate(200, 224)">
        <circle cx="0" cy="0" r="78" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.45"/>
        <circle cx="0" cy="0" r="118" fill="none" stroke="{pal["muted"]}" stroke-width="1.5" stroke-dasharray="6 6" opacity="0.28"/>
        <circle cx="0" cy="0" r="30" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        {"".join(f'<circle cx="{nx}" cy="{ny}" r="22" fill="{pal["muted"]}" opacity="0.58"/>' for nx, ny in ((-84, -56), (84, -56), (0, 92)))}
      </g>
      <!-- RIGHT: Warm radiant connector bridging everyone together -->
      <g transform="translate(600, 224)">
        {halo(0, 0, 124, pal["accent"], 0.42, 0.14)}
        {"".join(f'<line x1="0" y1="0" x2="{nx}" y2="{ny}" stroke="{pal["accent"]}" stroke-width="4"/>' for nx, ny in ((-84, -56), (84, -56), (0, 92)))}
        <circle cx="0" cy="0" r="34" fill="{pal["accent"]}"/>
        {checkmark(0, 0, 18, pal["accent"], pal["cream"])}
        {"".join(f'<circle cx="{nx}" cy="{ny}" r="24" fill="{pal["cream"]}"/>' for nx, ny in ((-84, -56), (84, -56), (0, 92)))}
      </g>
    ''')


def _s093_03(pal: dict) -> str:
    """Il volo 232: jet aligned toward runway guided by three connected thrust nodes."""
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <!-- Runway perspective strip below -->
      <polygon points="320,356 480,356 640,450 160,450" fill="{pal["shadow"]}" opacity="0.72"/>
      <line x1="400" y1="364" x2="400" y2="438" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 10"/>
      <!-- Twin-engine jet silhouette level and guided -->
      <g transform="translate(400, 174)">
        {halo(0, 0, 118, pal["accent"], 0.34, 0.10)}
        <ellipse cx="0" cy="0" rx="52" ry="22" fill="{pal["cream"]}"/>
        <line x1="-186" y1="6" x2="186" y2="6" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="0" y1="-16" x2="0" y2="-66" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <!-- Balanced wing engine nacelles glowing accent -->
        <circle cx="-96" cy="20" r="16" fill="{pal["accent"]}"/>
        <circle cx="96" cy="20" r="16" fill="{pal["accent"]}"/>
      </g>
      <!-- Three collaborative pilot nodes below coordinating symmetrically -->
      <line x1="256" y1="304" x2="400" y2="278" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="544" y1="304" x2="400" y2="278" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="256" y1="304" x2="544" y2="304" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.5"/>
      <circle cx="256" cy="304" r="24" fill="{pal["cream"]}"/>
      <circle cx="400" cy="278" r="28" fill="{pal["accent"]}"/>
      <circle cx="544" cy="304" r="24" fill="{pal["cream"]}"/>
    ''')


def _s093_04(pal: dict) -> str:
    """Il ciclo della vulnerabilità: two figures linked by a glowing infinity trust loop."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 210, 128, pal["accent"], 0.36, 0.12)}
      <!-- Infinity vulnerability exchange loop -->
      <path d="M 278 210 C 278 144 358 144 400 210 C 442 276 522 276 522 210 C 522 144 442 144 400 210 C 358 276 278 276 278 210 Z"
            fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Center heart/trust spark -->
      <circle cx="400" cy="210" r="18" fill="{pal["cream"]}"/>
      <circle cx="400" cy="210" r="8" fill="{pal["accent"]}"/>
      <!-- Left & right silhouettes facing each other -->
      {figure(184, 152, pal["cream"], 0.9)}
      {figure(616, 152, pal["accent"], 0.9)}
    ''')


def _s093_05(pal: dict) -> str:
    """Segnali di appartenenza: warm dinner table + basketball beside welcoming seats."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 214, 168, pal["accent"], 0.34, 0.12)}
      <!-- Warm glowing oval table -->
      <ellipse cx="400" cy="236" rx="164" ry="72" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Glowing shared center lantern -->
      <circle cx="400" cy="224" r="24" fill="{pal["accent"]}"/>
      <circle cx="400" cy="224" r="10" fill="{pal["cream"]}"/>
      <!-- Four welcoming seats/heads around the table -->
      <circle cx="292" cy="148" r="26" fill="{pal["cream"]}"/>
      <circle cx="508" cy="148" r="26" fill="{pal["cream"]}"/>
      <circle cx="272" cy="316" r="26" fill="{pal["accent"]}"/>
      <circle cx="528" cy="316" r="26" fill="{pal["accent"]}"/>
      <!-- Warm curved connection arcs -->
      <path d="M 326 144 Q 400 108 474 144" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <!-- Minimalist basketball resting beside coach's chair -->
      <g transform="translate(658, 336)">
        <circle cx="0" cy="0" r="34" fill="{pal["accent"]}"/>
        <line x1="-34" y1="0" x2="34" y2="0" stroke="{pal["shadow"]}" stroke-width="3"/>
        <path d="M -22 -26 Q 0 0 -22 26" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
        <path d="M 22 -26 Q 0 0 22 26" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
      </g>
    ''')


def _s093_06(pal: dict) -> str:
    """Storie che orientano: guiding lantern beam broadcasting repeating rhythmic arcs."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Repeating guiding echo arcs radiating from leader lantern -->
      <path d="M 244 106 A 142 142 0 0 1 244 334" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.65"/>
      <path d="M 344 74 A 188 188 0 0 1 344 366" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 8" opacity="0.5"/>
      <path d="M 454 56 A 232 232 0 0 1 454 384" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 10" opacity="0.34"/>
      <!-- Leader silhouette holding glowing beacon -->
      {figure(164, 152, pal["cream"], 0.88)}
      {halo(232, 206, 52, pal["accent"], 0.55, 0.24)}
      <circle cx="232" cy="206" r="18" fill="{pal["accent"]}"/>
      <!-- Three aligned team silhouettes echoing the story forward -->
      {figure(396, 174, pal["accent"], 0.72)}
      {figure(526, 184, pal["cream"], 0.66)}
      {figure(646, 194, pal["accent"], 0.6)}
    ''')


def _s093_07(pal: dict) -> str:
    """Il Braintrust: round critique table transforming rough sketch frame into golden star."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Projector beam illuminating film frame -->
      <polygon points="164,194 456,82 456,282" fill="{pal["cream"]}" opacity="0.08"/>
      <!-- Rough draft film frame -->
      <g transform="translate(274, 184)">
        <rect x="-74" y="-58" width="148" height="116" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-46" y1="-18" x2="42" y2="-4" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="-38" y1="18" x2="36" y2="8" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Collaborative transformation arrow -->
      <line x1="366" y1="184" x2="462" y2="184" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="478,184 452,168 452,200" fill="{pal["accent"]}"/>
      <!-- Luminous polished golden film frame -->
      <g transform="translate(578, 184)">
        {halo(0, 0, 108, pal["accent"], 0.45, 0.16)}
        <rect x="-82" y="-64" width="164" height="128" rx="12" fill="{pal["cream"]}"/>
        {star4(0, 0, 38, pal["accent"])}
      </g>
      <!-- Round Braintrust critique table nodes below -->
      <ellipse cx="400" cy="340" rx="188" ry="26" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      {"".join(f'<circle cx="{cx}" cy="336" r="14" fill="{pal["accent"] if i % 2 else pal["cream"]}"/>' for i, cx in enumerate((256, 328, 400, 472, 544)))}
    ''')


# ---------------------------------------------------------------------------
# Book 102 — Partire leggeri (7 scenes)
# ---------------------------------------------------------------------------

def _s102_01(pal: dict) -> str:
    """IMVU: heavy unused cable bridge vs open plaza where dots meet directly."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Heavy unused rigid cable bridge to closed old tower -->
      <g transform="translate(200, 224)" opacity="0.58">
        <rect x="-112" y="-68" width="66" height="184" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="46" y="-68" width="66" height="184" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="-46" y="4" width="92" height="22" rx="4" fill="{pal["muted"]}"/>
        <line x1="-46" y1="36" x2="46" y2="-16" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="-46" y1="-16" x2="46" y2="36" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: Open glowing plaza where fresh user pairs connect naturally -->
      <g transform="translate(600, 224)">
        {halo(0, 0, 128, pal["accent"], 0.42, 0.14)}
        <circle cx="-54" cy="-36" r="24" fill="{pal["cream"]}"/>
        <circle cx="54" cy="-36" r="24" fill="{pal["accent"]}"/>
        <line x1="-26" y1="-36" x2="26" y2="-36" stroke="{pal["accent"]}" stroke-width="5"/>
        <circle cx="-54" cy="56" r="24" fill="{pal["accent"]}"/>
        <circle cx="54" cy="56" r="24" fill="{pal["cream"]}"/>
        <line x1="-26" y1="56" x2="26" y2="56" stroke="{pal["cream"]}" stroke-width="5"/>
        {star4(0, 10, 16, pal["accent"])}
      </g>
    ''')


def _s102_02(pal: dict) -> str:
    """Costruisci, misura, impara: bold swift three-station feedback loop."""
    pts = [(400, 96), (558, 304), (242, 304)]
    icons = [
        # Build: stacked blocks
        f'<rect x="{pts[0][0] - 20}" y="{pts[0][1] - 6}" width="40" height="20" rx="4" fill="{pal["cream"]}"/>'
        f'<rect x="{pts[0][0] - 12}" y="{pts[0][1] - 24}" width="24" height="16" rx="4" fill="{pal["accent"]}"/>',
        # Measure: dial gauge
        f'<path d="M {pts[1][0] - 24} {pts[1][1] + 10} A 24 24 0 0 1 {pts[1][0] + 24} {pts[1][1] + 10}" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>'
        f'<line x1="{pts[1][0]}" y1="{pts[1][1] + 10}" x2="{pts[1][0] + 14}" y2="{pts[1][1] - 12}" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>',
        # Learn: glowing spark bulb
        f'<circle cx="{pts[2][0]}" cy="{pts[2][1] - 6}" r="18" fill="{pal["accent"]}"/>'
        f'<rect x="{pts[2][0] - 10}" y="{pts[2][1] + 12}" width="20" height="10" rx="3" fill="{pal["cream"]}"/>',
    ]
    return wrap_svg(f'''
      {halo(400, 232, 148, pal["accent"], 0.36, 0.12)}
      <circle cx="400" cy="232" r="136" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="28 18"/>
      {"".join(f'<circle cx="{px}" cy="{py}" r="52" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>' for px, py in pts)}
      {"".join(icons)}
      <!-- Center speed arrow -->
      {star4(400, 232, 22, pal["accent"])}
    ''')


def _s102_03(pal: dict) -> str:
    """Le scarpe di Zappos: camera viewfinder photographing sneaker straight to doorstep box."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Camera frame left -->
      <g transform="translate(216, 214)">
        {halo(0, 0, 108, pal["accent"], 0.34, 0.12)}
        <!-- Corner viewfinder brackets -->
        <path d="M -94 -58 L -94 -84 L -68 -84 M 68 -84 L 94 -84 L 94 -58 M 94 58 L 94 84 L 68 84 M -68 84 L -94 84 L -94 58"
              fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Minimalist sneaker silhouette -->
        <path d="M -68 38 L 68 38 Q 74 12 42 4 L 4 -34 L -26 -14 Q -52 -6 -68 38 Z" fill="{pal["accent"]}"/>
        <rect x="-70" y="34" width="140" height="14" rx="5" fill="{pal["cream"]}"/>
      </g>
      <!-- Direct dotted shipping arc skipping any warehouse -->
      <path d="M 334 198 Q 420 132 508 198" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 8"/>
      <polygon points="520,206 494,204 504,184" fill="{pal["accent"]}"/>
      <!-- Delivered parcel box right -->
      <g transform="translate(612, 234)">
        <rect x="-74" y="-58" width="148" height="124" rx="10" fill="{pal["cream"]}"/>
        <rect x="-14" y="-58" width="28" height="124" fill="{pal["accent"]}"/>
        {checkmark(0, 4, 24, pal["shadow"], pal["cream"])}
      </g>
    ''')


def _s102_04(pal: dict) -> str:
    """Il video di Dropbox: glowing play button triggering massive rising waitlist wave."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Video player frame on left -->
      <g transform="translate(226, 214)">
        {halo(0, 0, 118, pal["accent"], 0.42, 0.14)}
        <rect x="-126" y="-82" width="252" height="164" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="38" fill="{pal["accent"]}"/>
        <polygon points="-10,-18 22,0 -10,18" fill="{pal["cream"]}"/>
      </g>
      <!-- Dramatic exponential waitlist curve surging upward on right -->
      <path d="M 382 326 C 468 322 528 296 588 188 C 618 134 652 98 708 78"
            fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="722,74 694,68 704,94" fill="{pal["accent"]}"/>
      <!-- Rising crowd dots under curve -->
      {"".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{pal["cream"]}" opacity="0.82"/>' for cx, cy, r in ((406, 350, 7), (456, 342, 9), (512, 326, 11), (566, 294, 13), (620, 238, 15), (674, 164, 17)))}
    ''')


def _s102_05(pal: dict) -> str:
    """Le metriche di vanità: hollow balloon bars vs meaningful stepped cohort bars."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Empty hollow vanity bars rising endlessly -->
      <g transform="translate(88, 372)" opacity="0.58">
        {"".join(f'<rect x="{i * 68}" y="{-h}" width="46" height="{h}" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>' for i, h in enumerate((90, 140, 194, 248)))}
      </g>
      <!-- RIGHT: Solid returning cohort dot rows stepping cleanly -->
      <g transform="translate(468, 118)">
        {"".join(
            f'<g transform="translate(0, {r * 58})">'
            + "".join(
                f'<circle cx="{c * 58}" cy="0" r="18" fill="{pal["accent"] if c < (4 - (r % 2)) else pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>'
                for c in range(5)
            )
            + f'</g>'
            for r in range(4)
        )}
      </g>
    ''')


def _s102_06(pal: dict) -> str:
    """Cambiare rotta: blocked dashed line pivoting cleanly 90° onto bright open path."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Old blocked dead-end path -->
      <line x1="88" y1="296" x2="380" y2="296" stroke="{pal["muted"]}" stroke-width="8" stroke-dasharray="10 10" stroke-linecap="round"/>
      <!-- Solid barrier wall stopping old route -->
      <rect x="438" y="236" width="28" height="122" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Crisp pivot ring keeping learned lessons -->
      <g transform="translate(380, 296)">
        {halo(0, 0, 56, pal["accent"], 0.45, 0.2)}
        <circle cx="0" cy="0" r="22" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="10" fill="{pal["accent"]}"/>
      </g>
      <!-- Clean sweeping 90-degree pivot upward to open horizon beacon -->
      <path d="M 380 274 C 380 176 468 118 648 118" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="668,118 636,100 636,136" fill="{pal["accent"]}"/>
      {star4(692, 118, 22, pal["cream"])}
    ''')


def _s102_07(pal: dict) -> str:
    """I cinque perché: five descending inquiry rings uncovering glowing root cause."""
    rings = []
    for i in range(5):
        cx = 166 + i * 116
        cy = 104 + i * 62
        is_last = i == 4
        rings.append(
            f'<g transform="translate({cx}, {cy})">'
            + (halo(0, 0, 58, pal["accent"], 0.5, 0.22) if is_last else "")
            + f'<circle cx="0" cy="0" r="{34 if is_last else 28}" fill="{pal["accent"] if is_last else pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
            + (f'<circle cx="0" cy="0" r="11" fill="{pal["cream"]}"/>' if is_last else f'<path d="M -8 -6 C -8 -16 8 -16 8 -6 C 8 0 0 2 0 8" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/><circle cx="0" cy="14" r="2.5" fill="{pal["accent"]}"/>')
            + f'</g>'
        )
        if i < 4:
            rings.append(f'<line x1="{cx + 24}" y1="{cy + 14}" x2="{cx + 92}" y2="{cy + 48}" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 5"/>')
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- Subtle descending underground strata -->
      <line x1="60" y1="154" x2="740" y2="154" stroke="{pal["muted"]}" stroke-width="1" opacity="0.22"/>
      <line x1="60" y1="216" x2="740" y2="216" stroke="{pal["muted"]}" stroke-width="1" opacity="0.22"/>
      <line x1="60" y1="278" x2="740" y2="278" stroke="{pal["muted"]}" stroke-width="1" opacity="0.22"/>
      {"".join(rings)}
    ''')


# ---------------------------------------------------------------------------
# Book 122 — L'arte di respirare (7 scenes)
# ---------------------------------------------------------------------------

def _s122_01(pal: dict) -> str:
    """Dieci giorni con il naso tappato: jagged mouth-breathing stress vs calm nasal flow."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Plugged nose, turbulent mouth air & jagged pulse -->
      <g transform="translate(200, 198)">
        <circle cx="0" cy="-24" r="56" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Nose plug dot -->
        <circle cx="56" cy="-20" r="10" fill="{pal["accent"]}"/>
        <!-- Chaotic short mouth air waves -->
        <polyline points="52,18 76,6 92,30 112,8 128,28" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linejoin="round"/>
        <!-- Spiky stress pulse below -->
        <polyline points="-108,118 -72,118 -56,74 -36,144 -16,66 4,138 26,84 48,128 84,118 112,118"
                  fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linejoin="round"/>
      </g>
      <!-- RIGHT: Open clear nasal arc flowing smoothly with serene steady pulse -->
      <g transform="translate(600, 198)">
        {halo(0, -24, 96, pal["accent"], 0.42, 0.14)}
        <circle cx="0" cy="-24" r="56" fill="{pal["cream"]}" opacity="0.92"/>
        <!-- Smooth glowing nasal airflow ribbon -->
        <path d="M 118 -38 C 72 -42 54 -28 24 -12" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <!-- Serene low-amplitude calm pulse wave -->
        <path d="M -112 118 Q -56 96 0 118 T 112 118" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
    ''')


def _s122_02(pal: dict) -> str:
    """Il naso lavora: stylized nasal spiral baffles warming & enriching air with NO dots."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Stylized nasal chamber cross-section frame -->
      <path d="M 152 246 C 148 116 286 76 416 96 C 538 116 588 184 584 268 C 580 326 492 334 398 318 C 288 302 222 308 152 246 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Internal curved warming/filtering spiral turbinate baffles -->
      <path d="M 218 228 C 264 148 358 148 408 210 C 446 254 504 234 522 184"
            fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <path d="M 268 258 C 318 218 368 232 418 274"
            fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.72"/>
      <!-- Sparkling nitric-oxide particles flowing downward smoothly -->
      {halo(592, 266, 62, pal["accent"], 0.45, 0.16)}
      {"".join(f'<circle cx="{px}" cy="{py}" r="{r}" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>' for i, (px, py, r) in enumerate(((112, 256, 7), (192, 212, 8), (308, 178, 9), (446, 174, 8), (546, 224, 10), (596, 272, 11), (624, 326, 9))))}
    ''')


def _s122_03(pal: dict) -> str:
    """Respirare lento: wide balanced 5.5s sine breath wave embracing serene silhouette."""
    return wrap_svg(f'''
      <!-- Gentle horizontal symmetry line -->
      <line x1="64" y1="224" x2="736" y2="224" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.25"/>
      <!-- Balanced luminous inhale/exhale sine curve -->
      <path d="M 64 224 C 148 224 198 76 286 76 C 374 76 426 372 514 372 C 602 372 652 224 736 224"
            fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Center serene concentric breathing orb -->
      {halo(400, 224, 106, pal["accent"], 0.42, 0.14)}
      <circle cx="400" cy="224" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="400" cy="224" r="24" fill="{pal["accent"]}"/>
      <!-- Balance peak markers -->
      <circle cx="286" cy="76" r="10" fill="{pal["cream"]}"/>
      <circle cx="514" cy="372" r="10" fill="{pal["cream"]}"/>
    ''')


def _s122_04(pal: dict) -> str:
    """Respirare meno: frantic rapid panting vs single calm feather hovering in stillness."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Frantic rapid high-amplitude spiky bursts -->
      <g transform="translate(88, 224)" opacity="0.68">
        <polyline points="0,0 18,-68 36,68 54,-74 72,74 90,-68 108,68 126,-74 144,74 162,-68 180,68 198,-64 216,64"
                  fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Calm floating feather gliding effortlessly over gentle pause line -->
      <g transform="translate(600, 214)">
        {halo(0, -12, 106, pal["accent"], 0.42, 0.16)}
        <path d="M -52 28 C -22 -48 48 -68 74 -48 C 48 -14 14 26 -52 28 Z" fill="{pal["cream"]}"/>
        <line x1="-68" y1="42" x2="64" y2="-42" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Wide serene calm pause ribbon underneath -->
        <line x1="-116" y1="88" x2="116" y2="88" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
    ''')


def _s122_05(pal: dict) -> str:
    """Le bocche si sono ristrette: broad strong ancient arch & airway vs narrow modern jaw."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Wide strong historical dental arch & open airway -->
      <g transform="translate(200, 224)">
        {halo(0, 0, 112, pal["accent"], 0.36, 0.12)}
        <path d="M -92 64 C -92 -82 92 -82 92 64" fill="none" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
        <!-- Wide clear airway channel center -->
        <circle cx="0" cy="18" r="42" fill="{pal["accent"]}" fill-opacity="0.35" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="0" cy="18" r="18" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: Narrower compressed arch & pinched airway -->
      <g transform="translate(600, 224)">
        <path d="M -48 64 C -54 -82 54 -82 48 64" fill="none" stroke="{pal["soft"]}" stroke-width="16" stroke-linecap="round"/>
        <circle cx="0" cy="18" r="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <!-- Pinching inward arrows -->
        <line x1="-108" y1="18" x2="-68" y2="18" stroke="{pal["accent"]}" stroke-width="4"/>
        <polygon points="-62,18 -76,10 -76,26" fill="{pal["accent"]}"/>
        <line x1="108" y1="18" x2="68" y2="18" stroke="{pal["accent"]}" stroke-width="4"/>
        <polygon points="62,18 76,10 76,26" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s122_06(pal: dict) -> str:
    """Espirare fino in fondo: lungs exhaling smoothly down to serene open baseline."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 206, 138, pal["accent"], 0.34, 0.12)}
      <!-- Stylized symmetrical lungs emptying cleanly -->
      <path d="M 382 114 C 314 114 256 174 264 254 C 268 292 312 294 374 274 Z"
            fill="{pal["cream"]}" opacity="0.9"/>
      <path d="M 418 114 C 486 114 544 174 536 254 C 532 292 488 294 426 274 Z"
            fill="{pal["cream"]}" opacity="0.9"/>
      <line x1="400" y1="68" x2="400" y2="148" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Long sweeping downward exhale ribbons freeing fresh space -->
      <path d="M 342 292 C 324 342 268 358 184 358" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 458 292 C 476 342 532 358 616 358" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 400 286 L 400 352" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 7" opacity="0.65"/>
      <polygon points="400,362 390,344 410,344" fill="{pal["accent"]}"/>
    ''')


def _s122_07(pal: dict) -> str:
    """Respiri potenti: tall rhythmic deep breath peaks settling into a still pause valley."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall energetic rhythmic deep-breath peaks transitioning into long still pause -->
      <path d="M 76 232 Q 112 72 148 232 T 220 232 T 292 232 T 364 232 L 716 232"
            fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Energized aura resting around reclined calm figure below pause valley -->
      <g transform="translate(540, 326)">
        {halo(0, -18, 86, pal["accent"], 0.42, 0.16)}
        <rect x="-112" y="18" width="224" height="12" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <!-- Reclined calm silhouette -->
        <circle cx="-68" cy="-8" r="18" fill="{pal["cream"]}"/>
        <rect x="-42" y="-12" width="128" height="24" rx="12" fill="{pal["cream"]}"/>
        {star4(0, -64, 14, pal["accent"])}
      </g>
      <!-- Subtle peak glow dots -->
      <circle cx="112" cy="152" r="8" fill="{pal["cream"]}"/>
      <circle cx="256" cy="152" r="8" fill="{pal["cream"]}"/>
    ''')


SCENES_BY_BOOK = {
    52: [
        _s052_01, _s052_02, _s052_03, _s052_04, _s052_05, _s052_06,
        _s052_07, _s052_08, _s052_09, _s052_10, _s052_11, _s052_12,
    ],
    63: [
        _s063_01, _s063_02, _s063_03, _s063_04, _s063_05, _s063_06,
        _s063_07, _s063_08, _s063_09, _s063_10, _s063_11, _s063_12,
    ],
    72: [
        _s072_01, _s072_02, _s072_03, _s072_04, _s072_05,
        _s072_06, _s072_07, _s072_08, _s072_09, _s072_10,
    ],
    93: [
        _s093_01, _s093_02, _s093_03, _s093_04, _s093_05, _s093_06, _s093_07,
    ],
    102: [
        _s102_01, _s102_02, _s102_03, _s102_04, _s102_05, _s102_06, _s102_07,
    ],
    122: [
        _s122_01, _s122_02, _s122_03, _s122_04, _s122_05, _s122_06, _s122_07,
    ],
}
