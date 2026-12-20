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
)


# ---------------------------------------------------------------------------
# Book 54 — L'investitore intelligente (Benjamin Graham) — 13 scenes
# ---------------------------------------------------------------------------

def _s054_01(pal: dict) -> str:
    """Il signor Mercato: moody partner knocking with wild up/down signs vs calm door."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {halo(256, 174, 118, pal["accent"], 0.25, 0.08)}
      <!-- Wild erratic mood zigzag behind Mr. Market -->
      <polyline points="88,248 124,142 158,236 196,98 232,196 266,118 308,262"
                fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="6 6" opacity="0.55"/>
      <!-- Mr. Market silhouette knocking -->
      {figure(228, 168, pal["muted"], 0.92, 0.92)}
      <!-- Floating euphoric up card -->
      <g transform="translate(116, 108) rotate(-10)">
        <rect x="0" y="0" width="66" height="44" rx="7" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <polyline points="14,32 28,22 38,26 52,12" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Floating panic down card -->
      <g transform="translate(292, 128) rotate(12)">
        <rect x="0" y="0" width="66" height="44" rx="7" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="14,14 28,24 38,18 52,32" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Sturdy closed doorway separating calm investor -->
      <rect x="408" y="82" width="18" height="288" rx="4" fill="{pal["cream"]}" opacity="0.9"/>
      <rect x="426" y="102" width="228" height="268" rx="6" fill="{pal["shadow"]}" opacity="0.55"/>
      <!-- Knocking ripples -->
      <path d="M 388 188 A 24 24 0 0 0 388 228" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.7"/>
      <path d="M 374 176 A 40 40 0 0 0 374 240" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.4"/>
      <!-- Calm investor inside with coffee/book aura -->
      {halo(552, 206, 98, pal["accent"], 0.42, 0.14)}
      {figure(552, 168, pal["cream"], 0.92)}
      <circle cx="552" cy="112" r="18" fill="{pal["accent"]}"/>
      {checkmark(552, 112, 18, pal["accent"], pal["shadow"])}
    ''')


def _s054_02(pal: dict) -> str:
    """Il margine di sicurezza: over-engineered arched bridge above normal load."""
    return wrap_svg(f'''
      <!-- Distant river chasm -->
      <rect x="0" y="346" width="800" height="104" fill="{pal["shadow"]}" opacity="0.65"/>
      <path d="M 0 364 Q 100 354 200 364 T 400 364 T 600 364 T 800 364" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
      <!-- Safety buffer glow band -->
      {halo(400, 214, 152, pal["accent"], 0.22, 0.08)}
      <rect x="96" y="218" width="608" height="32" rx="6" fill="{pal["accent"]}" opacity="0.22"/>
      <line x1="96" y1="218" x2="704" y2="218" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="8 6" opacity="0.75"/>
      <!-- Thick stone/steel abutments -->
      <rect x="74" y="190" width="64" height="176" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="662" y="190" width="64" height="176" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Massive supporting arch -->
      <path d="M 138 346 A 262 152 0 0 1 662 346" fill="none" stroke="{pal["cream"]}" stroke-width="18"/>
      <path d="M 138 346 A 262 152 0 0 1 662 346" fill="none" stroke="{pal["accent"]}" stroke-width="4" opacity="0.85"/>
      <!-- Vertical truss pillars -->
      {"".join(f'<line x1="{x}" y1="196" x2="{x}" y2="{y}" stroke="{pal["cream"]}" stroke-width="4" opacity="0.7"/>' for x, y in [(216, 266), (308, 212), (400, 198), (492, 212), (584, 266)])}
      <!-- Main sturdy deck -->
      <rect x="74" y="180" width="652" height="18" rx="4" fill="{pal["cream"]}"/>
      <!-- Modest everyday vehicle crossing easily -->
      <g transform="translate(342, 134)">
        <rect x="0" y="18" width="116" height="24" rx="7" fill="{pal["accent"]}"/>
        <path d="M 18 18 L 32 0 L 82 0 L 98 18 Z" fill="{pal["accent_soft"]}"/>
        <circle cx="28" cy="42" r="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="88" cy="42" r="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Margin vertical caliper indicator on right -->
      <line x1="628" y1="218" x2="628" y2="250" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="618" y1="218" x2="638" y2="218" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="618" y1="250" x2="638" y2="250" stroke="{pal["accent"]}" stroke-width="3"/>
      {star4(400, 88, 13, pal["accent"])}
    ''')


def _s054_03(pal: dict) -> str:
    """Investire non è speculare: disciplined analysis vs tumbling dice."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Investing — steady ledger pillars & magnifying glass -->
      {halo(204, 198, 118, pal["accent"], 0.35, 0.12)}
      <rect x="98" y="294" width="38" height="76" rx="4" fill="{pal["soft"]}"/>
      <rect x="148" y="256" width="38" height="114" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="198" y="218" width="38" height="152" rx="4" fill="{pal["cream"]}"/>
      <rect x="248" y="176" width="38" height="194" rx="4" fill="{pal["accent"]}"/>
      <!-- Magnifying glass inspecting solid bars -->
      <circle cx="222" cy="182" r="52" fill="{pal["bg_mid"]}" fill-opacity="0.35" stroke="{pal["cream"]}" stroke-width="6"/>
      <line x1="260" y1="220" x2="306" y2="266" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
      {checkmark(222, 182, 22, pal["accent"], pal["shadow"])}
      <!-- RIGHT: Speculating — tumbling pair of dice -->
      <g opacity="0.9">
        <g transform="translate(524, 168) rotate(-18)">
          <rect x="-46" y="-46" width="92" height="92" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
          <circle cx="-20" cy="-20" r="8" fill="{pal["cream"]}"/>
          <circle cx="20" cy="20" r="8" fill="{pal["cream"]}"/>
          <circle cx="0" cy="0" r="8" fill="{pal["muted"]}"/>
        </g>
        <g transform="translate(626, 256) rotate(22)">
          <rect x="-40" y="-40" width="80" height="80" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
          <circle cx="-18" cy="-18" r="7" fill="{pal["cream"]}"/>
          <circle cx="18" cy="-18" r="7" fill="{pal["cream"]}"/>
          <circle cx="-18" cy="18" r="7" fill="{pal["cream"]}"/>
          <circle cx="18" cy="18" r="7" fill="{pal["cream"]}"/>
        </g>
        <!-- Motion trail arcs -->
        <path d="M 464 128 Q 520 82 590 124" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
        <path d="M 552 332 Q 618 354 676 314" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      </g>
    ''')


def _s054_04(pal: dict) -> str:
    """Difensivo o intraprendente: exhausted late-night screen vs calm shield & moon."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Late-night exhausting stock picking monitors -->
      <rect x="78" y="138" width="246" height="148" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <polyline points="100,248 134,196 164,234 194,162 224,228 256,178 282,256 306,204"
                fill="none" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <rect x="182" y="286" width="38" height="46" fill="{pal["muted"]}" opacity="0.7"/>
      <rect x="136" y="332" width="130" height="12" rx="4" fill="{pal["muted"]}" opacity="0.7"/>
      <!-- Stacked articles / papers -->
      <rect x="92" y="302" width="68" height="12" rx="2" fill="{pal["soft"]}" transform="rotate(-6 126 308)"/>
      <rect x="96" y="316" width="68" height="12" rx="2" fill="{pal["cream"]}" opacity="0.5"/>
      <rect x="260" y="306" width="64" height="12" rx="2" fill="{pal["soft"]}" transform="rotate(8 292 312)"/>
      <!-- Harsh lamp beam -->
      <polygon points="102,76 132,76 236,138 66,138" fill="{pal["cream"]}" opacity="0.08"/>
      <circle cx="117" cy="74" r="10" fill="{pal["muted"]}"/>
      <!-- RIGHT: Calm defensive shield with peaceful crescent moon -->
      {halo(600, 206, 132, pal["accent"], 0.44, 0.16)}
      <path d="M 600 96 L 690 132 L 690 214 C 690 278 648 318 600 338 C 552 318 510 278 510 214 L 510 132 Z"
            fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
      <!-- Crescent moon inside shield -->
      <path d="M 616 164 A 46 46 0 1 0 616 254 A 34 34 0 1 1 616 164 Z" fill="{pal["cream"]}"/>
      {star4(628, 186, 11, pal["accent"])}
      {star4(584, 244, 7, pal["accent_soft"])}
    ''')


def _s054_05(pal: dict) -> str:
    """Il nemico sei tu: calm investor looking at panicked jagged mirror reflection."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Large ornate standing mirror -->
      <rect x="266" y="64" width="268" height="312" rx="134" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <rect x="284" y="82" width="232" height="276" rx="116" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="2" opacity="0.9"/>
      <!-- Inner reflection: erratic panic bolts & shadowy figure -->
      {halo(400, 204, 88, pal["accent"], 0.35, 0.12)}
      <polyline points="308,162 342,192 326,222 362,256" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <polyline points="492,152 456,184 474,216 438,248" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      {figure(400, 168, pal["muted"], 0.88, 0.82)}
      <!-- Foreground investor facing mirror from left & right perspective -->
      {figure(176, 166, pal["cream"], 0.96)}
      <!-- Dashed sightlines connecting investor and mirror-self -->
      <line x1="234" y1="168" x2="352" y2="168" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.5"/>
      <!-- Small steady chart pill floating near investor -->
      <g transform="translate(592, 168)">
        <rect x="0" y="0" width="114" height="74" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <polyline points="18,52 42,40 62,46 96,20" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      </g>
    ''')


def _s054_06(pal: dict) -> str:
    """Non serve prevedere: dimmed crossed crystal ball vs grounded balance scale."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Dim crossed-out crystal ball -->
      <g transform="translate(200, 194)" opacity="0.7">
        <polygon points="-58,128 58,128 42,84 -42,84" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="0" cy="0" r="82" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Foggy question curves inside -->
        <path d="M -38 -12 Q 0 -46 38 -12" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M -28 24 Q 6 0 34 24" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Diagonal cross-out -->
        <circle cx="0" cy="0" r="102" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.6"/>
        <line x1="-72" y1="-72" x2="72" y2="72" stroke="{pal["cream"]}" stroke-width="4" opacity="0.6"/>
      </g>
      <!-- RIGHT: Grounded present-value scale & price badge -->
      <g transform="translate(598, 200)">
        {halo(0, -14, 118, pal["accent"], 0.42, 0.14)}
        <rect x="-8" y="-32" width="16" height="198" rx="4" fill="{pal["cream"]}"/>
        <rect x="-64" y="152" width="128" height="16" rx="5" fill="{pal["cream"]}"/>
        <line x1="-108" y1="-16" x2="108" y2="-16" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <!-- Left pan: solid block (value) -->
        <line x1="-98" y1="-16" x2="-98" y2="54" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-132" y="54" width="68" height="12" rx="4" fill="{pal["cream"]}"/>
        <rect x="-120" y="12" width="44" height="42" rx="6" fill="{pal["accent"]}"/>
        <!-- Right pan: fair price tag -->
        <line x1="98" y1="-16" x2="98" y2="54" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="64" y="54" width="68" height="12" rx="4" fill="{pal["cream"]}"/>
        <polygon points="78,14 118,14 128,34 118,54 78,54" fill="{pal["cream"]}"/>
        <circle cx="112" cy="34" r="5" fill="{pal["shadow"]}"/>
        <circle cx="0" cy="-16" r="14" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s054_07(pal: dict) -> str:
    """Azioni e obbligazioni: balanced seesaw between dynamic equities and steady bonds."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 224, 148, pal["accent"], 0.25, 0.08)}
      <!-- Central triangular fulcrum -->
      <polygon points="400,262 342,376 458,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <circle cx="400" cy="262" r="14" fill="{pal["accent"]}"/>
      <!-- Balanced horizontal beam -->
      <rect x="128" y="246" width="544" height="16" rx="6" fill="{pal["cream"]}"/>
      <!-- LEFT: Equities growth spire (tall dynamic bars) -->
      <g transform="translate(174, 118)">
        <rect x="0" y="76" width="26" height="52" rx="4" fill="{pal["soft"]}"/>
        <rect x="34" y="48" width="26" height="80" rx="4" fill="{pal["cream"]}"/>
        <rect x="68" y="16" width="26" height="112" rx="4" fill="{pal["accent"]}"/>
        <polyline points="8,62 47,30 84,0" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Steady bonds fortress blocks -->
      <g transform="translate(520, 128)">
        <rect x="0" y="78" width="110" height="40" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="10" y="38" width="90" height="40" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="20" y="0" width="70" height="38" rx="6" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Balanced horizon dotted arc -->
      <path d="M 224 98 A 232 132 0 0 1 576 98" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.55"/>
      {star4(400, 62, 12, pal["accent"])}
    ''')


def _s054_08(pal: dict) -> str:
    """L'inflazione è il rischio silenzioso: static jar vs shrinking purchasing power."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Static cash jar on left (same nominal level) -->
      {jar(108, 152, 134, 194, pal["cream"], pal["shadow"], False)}
      <rect x="122" y="218" width="106" height="114" rx="10" fill="{pal["muted"]}" opacity="0.55"/>
      <line x1="122" y1="218" x2="228" y2="218" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 5"/>
      <!-- Time progression arrow -->
      <line x1="274" y1="248" x2="404" y2="248" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <polygon points="418,248 394,234 394,262" fill="{pal["accent"]}"/>
      <!-- Right: 3 progressively smaller shopping baskets showing real erosion -->
      <g transform="translate(446, 178)">
        <!-- Full basket (Year 1) -->
        <polygon points="0,126 106,126 94,194 12,194" fill="{pal["cream"]}"/>
        <path d="M 16 126 Q 53 68 90 126" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
        <circle cx="38" cy="108" r="14" fill="{pal["accent"]}"/>
        <circle cx="68" cy="102" r="16" fill="{pal["accent_soft"]}"/>
        <!-- Medium basket (Year 5) -->
        <polygon points="122,148 202,148 192,194 132,194" fill="{pal["soft"]}"/>
        <path d="M 134 148 Q 162 108 190 148" fill="none" stroke="{pal["soft"]}" stroke-width="5"/>
        <circle cx="162" cy="134" r="12" fill="{pal["accent"]}" opacity="0.75"/>
        <!-- Tiny basket (Year 10) -->
        <polygon points="220,166 276,166 270,194 226,194" fill="{pal["muted"]}"/>
        <path d="M 228 166 Q 248 140 268 166" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- Rising subtle erosion slope line above baskets -->
      <line x1="446" y1="158" x2="718" y2="92" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <polygon points="732,88 706,82 714,106" fill="{pal["accent"]}"/>
    ''')


def _s054_09(pal: dict) -> str:
    """Il piano di acquisto costante: sine wave market with equal coin drops."""
    pts = []
    for i in range(60):
        x = 80 + i * (640 / 59)
        y = 178 - 68 * math.sin(i * 0.21)
        pts.append(f"{x:.1f},{y:.1f}")
    drops = [
        (140, 114, 2),
        (270, 174, 3),
        (400, 244, 5),
        (530, 152, 3),
        (660, 112, 2),
    ]
    stacks = []
    for x, y_curve, n in drops:
        stacks.append(f'<line x1="{x}" y1="68" x2="{x}" y2="366" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.24"/>')
        stacks.append(f'<circle cx="{x}" cy="{y_curve}" r="8" fill="{pal["accent"]}"/>')
        for k in range(n):
            cy = 354 - k * 14
            stacks.append(f'<ellipse cx="{x}" cy="{cy}" rx="28" ry="8" fill="{pal["accent"] if k == n - 1 else pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="2"/>')
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {"".join(stacks)}
      <polyline points="{" ".join(pts)}" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Steady metronome bar at top -->
      <line x1="110" y1="68" x2="690" y2="68" stroke="{pal["accent"]}" stroke-width="3" opacity="0.65"/>
      {"".join(f'<circle cx="{x}" cy="68" r="6" fill="{pal["accent"]}"/>' for x, _, _ in drops)}
    ''')


def _s054_10(pal: dict) -> str:
    """Il prezzo conta anche sulle ottime aziende: crown pedestal on fragile tall stilts."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 114, 96, pal["accent"], 0.44, 0.16)}
      <!-- Tall fragile stilts supporting brilliant company crown -->
      <line x1="358" y1="158" x2="342" y2="376" stroke="{pal["muted"]}" stroke-width="5"/>
      <line x1="442" y1="158" x2="458" y2="376" stroke="{pal["muted"]}" stroke-width="5"/>
      <!-- Crack zig-zag warning on stilts -->
      <polyline points="338,266 356,278 342,292" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <polyline points="462,288 444,300 458,314" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Elevated gilded pedestal -->
      <rect x="312" y="138" width="176" height="24" rx="5" fill="{pal["cream"]}"/>
      <!-- Brilliant crown / brand badge on top -->
      <polygon points="336,138 346,72 376,104 400,56 424,104 454,72 464,138" fill="{pal["accent"]}"/>
      <circle cx="400" cy="54" r="8" fill="{pal["cream"]}"/>
      <!-- Crowd of tiny excited silhouettes pushing price skyward -->
      {figure(176, 266, pal["soft"], 0.56)}
      {figure(226, 266, pal["cream"], 0.56)}
      {figure(276, 266, pal["soft"], 0.56)}
      {figure(524, 266, pal["soft"], 0.56)}
      {figure(574, 266, pal["cream"], 0.56)}
      {figure(624, 266, pal["soft"], 0.56)}
      <!-- Upward crowd arrows -->
      <line x1="250" y1="214" x2="296" y2="162" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5" opacity="0.65"/>
      <line x1="550" y1="214" x2="504" y2="162" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5" opacity="0.65"/>
    ''')


def _s054_11(pal: dict) -> str:
    """Criteri solidi per l'investitore difensivo: sieve funnel filtering noisy tickers."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Noisy scattered candidate circles entering top -->
      {"".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{pal["muted"]}" opacity="0.65"/>' for cx, cy, r in [(274, 72, 11), (318, 92, 9), (356, 62, 13), (402, 84, 10), (446, 68, 12), (488, 94, 9), (528, 70, 11)])}
      <!-- Main architectural funnel -->
      <polygon points="214,116 586,116 458,286 342,286" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <!-- 4 rigorous horizontal filter bars inside funnel -->
      <line x1="252" y1="158" x2="548" y2="158" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="280" y1="196" x2="520" y2="196" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <line x1="308" y1="234" x2="492" y2="234" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="332" y1="270" x2="468" y2="270" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <!-- Discarded faint noise escaping sideways -->
      <circle cx="176" cy="186" r="8" fill="{pal["muted"]}" opacity="0.35"/>
      <circle cx="148" cy="224" r="6" fill="{pal["muted"]}" opacity="0.28"/>
      <circle cx="628" cy="196" r="9" fill="{pal["muted"]}" opacity="0.35"/>
      <circle cx="654" cy="238" r="7" fill="{pal["muted"]}" opacity="0.28"/>
      <!-- Selected quality outputs dropping cleanly below -->
      {halo(400, 336, 68, pal["accent"], 0.48, 0.16)}
      <rect x="348" y="318" width="44" height="44" rx="10" fill="{pal["accent"]}"/>
      <rect x="408" y="318" width="44" height="44" rx="10" fill="{pal["cream"]}"/>
      {checkmark(370, 340, 14, pal["accent"], pal["shadow"])}
      {checkmark(430, 340, 14, pal["cream"], pal["shadow"])}
    ''')


def _s054_12(pal: dict) -> str:
    """I dividendi dimostrano disciplina: hollow hype cloud vs steady cashflow pipe."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Empty promise cloud / megaphone spending without discipline -->
      <g transform="translate(106, 118)" opacity="0.78">
        <path d="M 38 112 Q 20 72 64 56 Q 82 22 128 36 Q 176 18 192 64 Q 222 84 196 120 Z"
              fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="88,136 112,188 76,222" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="7 6"/>
        <line x1="142" y1="138" x2="178" y2="218" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="7 6"/>
        <circle cx="96" cy="76" r="10" fill="{pal["muted"]}" opacity="0.5"/>
        <circle cx="144" cy="76" r="10" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Steady dividend faucet dispensing golden coins into vessel -->
      <g transform="translate(476, 100)">
        {halo(138, 174, 118, pal["accent"], 0.42, 0.14)}
        <!-- Horizontal disciplined pipe -->
        <rect x="0" y="34" width="142" height="28" rx="8" fill="{pal["cream"]}"/>
        <rect x="116" y="48" width="38" height="44" rx="6" fill="{pal["cream"]}"/>
        <rect x="52" y="16" width="54" height="18" rx="5" fill="{pal["accent"]}"/>
        <!-- Steady coin droplets falling straight -->
        <circle cx="135" cy="122" r="12" fill="{pal["accent"]}"/>
        <circle cx="135" cy="162" r="12" fill="{pal["accent"]}"/>
        <circle cx="135" cy="202" r="12" fill="{pal["accent"]}"/>
        <!-- Catching shareholder vessel -->
        <path d="M 66 218 L 204 218 L 190 272 L 80 272 Z" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      </g>
    ''')


def _s054_13(pal: dict) -> str:
    """Prezzo di mercato e valore aziendale: real neighborhood bakery vs erratic ticker."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- LEFT: Warm thriving real neighborhood bakery -->
      {halo(258, 226, 148, pal["accent"], 0.42, 0.14)}
      <g transform="translate(114, 128)">
        <!-- Roof & awning -->
        <polygon points="0,42 288,42 268,0 20,0" fill="{pal["accent"]}"/>
        <path d="M -8 42 Q 18 76 44 42 Q 70 76 96 42 Q 122 76 148 42 Q 174 76 200 42 Q 226 76 252 42 Q 278 76 296 42"
              fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="2"/>
        <!-- Solid storefront body -->
        <rect x="8" y="60" width="272" height="182" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Warm glowing bakery window -->
        <rect x="34" y="102" width="118" height="86" rx="8" fill="{pal["accent_soft"]}" opacity="0.72"/>
        <!-- Golden bread loaves inside window -->
        <ellipse cx="70" cy="166" rx="22" ry="12" fill="{pal["accent"]}"/>
        <ellipse cx="116" cy="166" rx="22" ry="12" fill="{pal["accent"]}"/>
        <ellipse cx="92" cy="144" rx="20" ry="10" fill="{pal["cream"]}"/>
        <!-- Welcoming arched door -->
        <path d="M 182 242 L 182 146 A 36 36 0 0 1 254 146 L 254 242 Z" fill="{pal["cream"]}" opacity="0.9"/>
        <circle cx="238" cy="196" r="5" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: Noisy flashing ticker screen detached from real bakery -->
      <g transform="translate(502, 138)" opacity="0.75">
        <rect x="0" y="0" width="198" height="134" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <polyline points="20,98 52,38 82,108 114,54 144,96 178,28"
                  fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="178" cy="28" r="6" fill="{pal["accent"]}"/>
        <!-- Unrelated dotted divider -->
        <line x1="-44" y1="68" x2="-14" y2="68" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 6"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 33 — Tiny Habits (BJ Fogg) — 9 scenes
# ---------------------------------------------------------------------------

def _s033_01(pal: dict) -> str:
    """B = MAP: three interlocking gears converging on a single golden tap spark."""
    return wrap_svg(f'''
      {floor_band(pal, 380)}
      {halo(400, 214, 152, pal["accent"], 0.35, 0.12)}
      <!-- Three interlocking precision gears -->
      {gear(268, 206, 86, 68, 12, pal["cream"], pal["shadow"], pal["accent"])}
      {gear(408, 146, 68, 52, 10, pal["accent"], pal["shadow"], pal["cream"])}
      {gear(412, 286, 70, 54, 10, pal["soft"], pal["shadow"], pal["cream"])}
      <!-- Converging pulse arrow triggering simple tap button -->
      <line x1="484" y1="214" x2="554" y2="214" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="568,214 544,200 544,228" fill="{pal["accent"]}"/>
      <!-- Single-tap smartphone screen -->
      <rect x="582" y="130" width="112" height="178" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="638" cy="218" r="28" fill="{pal["accent"]}"/>
      {checkmark(638, 218, 20, pal["accent"], pal["shadow"])}
      {star4(638, 92, 14, pal["accent"])}
    ''')


def _s033_02(pal: dict) -> str:
    """Non contare sulla motivazione: giant unpredictable ocean wave cresting and crashing."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Sun on high Sunday crest -->
      {halo(222, 114, 52, pal["accent"], 0.42, 0.18)}
      <circle cx="222" cy="114" r="24" fill="{pal["accent"]}"/>
      <!-- Raincloud over Wednesday trough -->
      <path d="M 526 124 Q 524 94 556 92 Q 572 70 602 82 Q 630 82 632 108 Q 648 118 630 132 L 534 132 Z"
            fill="{pal["muted"]}" opacity="0.72"/>
      <line x1="556" y1="146" x2="546" y2="178" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="586" y1="146" x2="576" y2="178" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="614" y1="146" x2="604" y2="178" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Dramatic motivation wave -->
      <path d="M 48 310 C 138 124 278 124 368 258 C 446 376 588 376 742 224 L 742 378 L 48 378 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 48 310 C 138 124 278 124 368 258 C 446 376 588 376 742 224"
            fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <!-- Tiny runner dot high on peak, sleepy dot in trough -->
      <circle cx="222" cy="178" r="14" fill="{pal["cream"]}"/>
      <circle cx="582" cy="316" r="12" fill="{pal["muted"]}"/>
    ''')


def _s033_03(pal: dict) -> str:
    """Parti minuscolo: overwhelming row of teeth faded vs single glowing flossed tooth."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Faded overwhelming row of teeth in background -->
      <g opacity="0.24">
        {"".join(f'<rect x="{x}" y="176" width="52" height="72" rx="18" fill="{pal["cream"]}"/>' for x in [92, 158, 224, 522, 588, 654])}
      </g>
      <!-- Hero single tiny sparkling tooth centered -->
      {halo(400, 212, 134, pal["accent"], 0.45, 0.16)}
      <path d="M 332 184 Q 332 122 376 132 Q 400 138 424 132 Q 468 122 468 184 C 468 232 448 256 442 292 C 438 316 416 312 410 282 Q 400 242 390 282 C 384 312 362 316 358 292 C 352 256 332 232 332 184 Z"
            fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Delicate golden floss ribbon sweeping around the one tooth -->
      <path d="M 192 224 Q 272 224 334 212 Q 400 202 466 212 Q 528 224 608 224"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Sparkles around the single win -->
      {star4(314, 128, 16, pal["accent"])}
      {star4(492, 146, 12, pal["cream"])}
      {star4(462, 294, 10, pal["accent"])}
    ''')


def _s033_04(pal: dict) -> str:
    """La formula dell'ancora: ship anchor hooking an existing routine to a new tiny action."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Existing routine anchor symbol -->
      <g transform="translate(226, 206)">
        {halo(0, 0, 118, pal["accent"], 0.38, 0.12)}
        <circle cx="0" cy="-76" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="8"/>
        <line x1="0" y1="-58" x2="0" y2="96" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <line x1="-44" y1="-26" x2="44" y2="-26" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <path d="M -78 44 A 78 78 0 0 0 78 44" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      </g>
      <!-- Linking golden chain arcs -->
      <rect x="334" y="196" width="54" height="24" rx="12" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <rect x="372" y="196" width="54" height="24" rx="12" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
      <rect x="410" y="196" width="54" height="24" rx="12" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <!-- Right: New tiny exercise bar & radiant checkmark -->
      <g transform="translate(574, 212)">
        <rect x="-78" y="-78" width="156" height="156" rx="22" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Minimalist push-up / movement icon -->
        <circle cx="-32" cy="-20" r="14" fill="{pal["cream"]}"/>
        <line x1="-18" y1="-6" x2="36" y2="28" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <line x1="-22" y1="-2" x2="-22" y2="38" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="36" y1="28" x2="54" y2="38" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="-52" y1="44" x2="62" y2="44" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
    ''')


def _s033_05(pal: dict) -> str:
    """Festeggia subito: simple water glass sparking an instant burst of celebration."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Radiant firework burst halo behind glass -->
      {halo(400, 198, 166, pal["accent"], 0.35, 0.14)}
      {"".join(
          f'<line x1="{400 + 82 * math.cos(math.radians(a)):.1f}" y1="{198 + 82 * math.sin(math.radians(a)):.1f}" '
          f'x2="{400 + 138 * math.cos(math.radians(a)):.1f}" y2="{198 + 138 * math.sin(math.radians(a)):.1f}" '
          f'stroke="{pal["accent"] if i % 2 == 0 else pal["cream"]}" stroke-width="5" stroke-linecap="round"/>'
          for i, a in enumerate(range(-155, -20, 22))
      )}
      <!-- Tiny confetti stars -->
      {star4(236, 134, 15, pal["accent"])}
      {star4(564, 146, 16, pal["accent"])}
      {star4(294, 78, 10, pal["cream"])}
      {star4(514, 86, 11, pal["cream"])}
      <!-- Crisp minimal glass of water -->
      <polygon points="342,162 458,162 440,362 360,362" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <polygon points="350,224 450,224 438,354 362,354" fill="{pal["accent_soft"]}" opacity="0.82"/>
      <!-- Celebratory raised checkmark crest above glass -->
      {checkmark(400, 128, 28, pal["accent"], pal["shadow"])}
    ''')


def _s033_06(pal: dict) -> str:
    """Se non funziona, cambia il piano: shattered 20-min timer vs 3 calm breaths."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Overwhelming cracked clock at midnight -->
      <g transform="translate(200, 206)" opacity="0.72">
        <circle cx="0" cy="0" r="88" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="0" y1="0" x2="0" y2="-56" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="-12" y2="-42" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polyline points="26,-82 6,-32 34,2 -8,44 16,86" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Closed laptop + 3 calm concentric breath waves -->
      <g transform="translate(600, 246)">
        {halo(0, -82, 108, pal["accent"], 0.42, 0.14)}
        <!-- Three gentle curved breath arcs -->
        <path d="M -32 -44 Q 0 -64 32 -44" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M -56 -78 Q 0 -108 56 -78" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M -82 -114 Q 0 -154 82 -114" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Sleek closed laptop base -->
        <rect x="-92" y="18" width="184" height="22" rx="8" fill="{pal["cream"]}"/>
        <rect x="-108" y="40" width="216" height="10" rx="5" fill="{pal["muted"]}"/>
      </g>
    ''')


def _s033_07(pal: dict) -> str:
    """Rinforza l'anello debole dell'abilità: 5-link chain with highlighted 4th link."""
    xs = [152, 276, 400, 524, 648]
    links = []
    for i, x in enumerate(xs):
        is_weak = i == 3
        col = pal["accent"] if is_weak else pal["cream"]
        if is_weak:
            links.append(halo(x, 224, 82, pal["accent"], 0.55, 0.18))
        links.append(
            f'<rect x="{x - 58}" y="{190}" width="116" height="68" rx="34" fill="none" '
            f'stroke="{col}" stroke-width="{"14" if is_weak else "11"}" opacity="{"1.0" if is_weak else "0.82"}"/>'
        )
        # Small subtle icon dot inside each link
        links.append(f'<circle cx="{x}" cy="224" r="{9 if is_weak else 6}" fill="{col}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {"".join(links)}
      <!-- Golden repair shield/badge descending onto weak 4th link -->
      <line x1="524" y1="86" x2="524" y2="146" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 5"/>
      {checkmark(524, 90, 22, pal["accent"], pal["shadow"])}
      {star4(584, 152, 11, pal["accent"])}
      {star4(464, 294, 10, pal["cream"])}
    ''')


def _s033_08(pal: dict) -> str:
    """Scegli i comportamenti d'oro: Venn overlap highlighting the golden star behavior."""
    return wrap_svg(f'''
      {halo(400, 222, 174, pal["accent"], 0.22, 0.08)}
      <!-- Three balanced Venn circles -->
      <circle cx="400" cy="166" r="108" fill="{pal["cream"]}" fill-opacity="0.1" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="328" cy="274" r="108" fill="{pal["accent_soft"]}" fill-opacity="0.14" stroke="{pal["soft"]}" stroke-width="3.5"/>
      <circle cx="472" cy="274" r="108" fill="{pal["accent"]}" fill-opacity="0.14" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Scattered dim non-golden options -->
      <circle cx="366" cy="108" r="8" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="446" cy="126" r="7" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="268" cy="264" r="9" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="294" cy="322" r="7" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="526" cy="284" r="9" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="496" cy="336" r="7" fill="{pal["muted"]}" opacity="0.55"/>
      <!-- Center golden behavior star shining brightly -->
      {halo(400, 238, 48, pal["accent"], 0.65, 0.25)}
      <circle cx="400" cy="238" r="24" fill="{pal["accent"]}"/>
      {star4(400, 238, 32, pal["cream"])}
    ''')


def _s033_09(pal: dict) -> str:
    """Trasforma i fastidi in abitudini perla: oyster transforming sand grain into pearl."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle red-light cue converted into breathing rhythm on left -->
      <g transform="translate(132, 128)" opacity="0.72">
        <rect x="0" y="0" width="54" height="128" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="27" cy="34" r="14" fill="{pal["accent"]}"/>
        <circle cx="27" cy="68" r="12" fill="{pal["muted"]}" opacity="0.35"/>
        <circle cx="27" cy="100" r="12" fill="{pal["muted"]}" opacity="0.35"/>
      </g>
      <path d="M 206 196 Q 256 176 298 206" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <!-- Hero open oyster shell cradling radiant pearl -->
      <g transform="translate(462, 236)">
        {halo(0, -14, 152, pal["accent"], 0.45, 0.16)}
        <!-- Upper fluted shell -->
        <path d="M -148 16 C -144 -116 144 -116 148 16 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <path d="M -112 12 C -96 -68 96 -68 112 12" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.55"/>
        <!-- Lower shell cradle -->
        <path d="M -160 16 C -142 120 142 120 160 16 Z" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Luminous pearl with tiny sand grain core -->
        <circle cx="0" cy="-10" r="46" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-10" r="46" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="-14" cy="-24" r="10" fill="{pal["accent_soft"]}" opacity="0.7"/>
        <circle cx="0" cy="-10" r="6" fill="{pal["accent"]}"/>
        {star4(-84, -84, 12, pal["accent"])}
        {star4(92, -92, 14, pal["cream"])}
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 40 — Perché dormiamo (Matthew Walker) — 12 scenes
# ---------------------------------------------------------------------------

def _s040_01(pal: dict) -> str:
    """Il sonno non si recupera: depleted battery vs weekend plug unable to erase debt."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- 5 weekday depleted bars on left -->
      {"".join(f'<rect x="{96 + i * 48}" y="{256 + i * 16}" width="32" height="{116 - i * 16}" rx="6" fill="{pal["muted"]}" opacity="{0.82 - i * 0.1}"/>' for i in range(5))}
      <!-- Arrow trying to repay on weekend -->
      <line x1="354" y1="248" x2="438" y2="248" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="452,248 428,234 428,262" fill="{pal["accent"]}"/>
      <!-- Large cracked battery tank still half empty despite extra weekend bar -->
      <g transform="translate(476, 128)">
        <rect x="64" y="-20" width="84" height="20" rx="6" fill="{pal["cream"]}"/>
        <rect x="0" y="0" width="212" height="244" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Unfilled debt upper region -->
        <rect x="20" y="22" width="172" height="106" rx="10" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="7 6"/>
        <!-- Partial regained fill -->
        <rect x="20" y="140" width="172" height="84" rx="12" fill="{pal["accent"]}" opacity="0.88"/>
        <!-- Jagged fracture indicating irrecoverable debt -->
        <polyline points="86,18 112,72 82,114 120,162" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
    ''')


def _s040_02(pal: dict) -> str:
    """Il sonno fissa la memoria: overflowing inbox archiving neatly under moon bridge."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Crescent moon lighting the memory transfer arc -->
      {halo(400, 96, 62, pal["accent"], 0.4, 0.14)}
      <path d="M 412 68 A 28 28 0 1 0 412 124 A 21 21 0 1 1 412 68 Z" fill="{pal["accent"]}"/>
      <!-- Left: Overflowing hippocampus temporary inbox -->
      <g transform="translate(106, 206)">
        <path d="M 0 68 L 166 68 L 154 148 L 12 148 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="24" y="18" width="94" height="58" rx="6" fill="{pal["soft"]}" transform="rotate(-14 70 46)"/>
        <rect x="52" y="28" width="94" height="58" rx="6" fill="{pal["cream"]}" transform="rotate(8 98 56)"/>
      </g>
      <!-- Dotted curved archival bridge -->
      <path d="M 224 198 Q 400 108 566 196" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="9 8"/>
      <polygon points="582,202 558,182 556,208" fill="{pal["accent"]}"/>
      <!-- Right: Crisp permanent filing cabinet -->
      <g transform="translate(534, 152)">
        <rect x="0" y="0" width="166" height="224" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="18" y="22" width="130" height="52" rx="6" fill="{pal["accent"]}"/>
        <rect x="64" y="42" width="38" height="10" rx="4" fill="{pal["shadow"]}"/>
        <rect x="18" y="88" width="130" height="52" rx="6" fill="{pal["cream"]}" opacity="0.86"/>
        <rect x="64" y="108" width="38" height="10" rx="4" fill="{pal["shadow"]}"/>
        <rect x="18" y="154" width="130" height="52" rx="6" fill="{pal["cream"]}" opacity="0.7"/>
        <rect x="64" y="174" width="38" height="10" rx="4" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s040_03(pal: dict) -> str:
    """La fase REM regola le emozioni: jagged stress shards smoothed through dream wave."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Central serene dream wave ribbon (REM night therapy) -->
      {halo(400, 224, 158, pal["accent"], 0.36, 0.14)}
      <path d="M 332 82 C 412 146 388 292 468 358" fill="none" stroke="{pal["accent"]}" stroke-width="26" stroke-linecap="round" opacity="0.45"/>
      <path d="M 332 82 C 412 146 388 292 468 358" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <!-- LEFT: Sharp jagged emotional shards -->
      <polygon points="108,148 164,124 148,184 96,178" fill="{pal["muted"]}"/>
      <polygon points="196,216 254,186 242,248 182,240" fill="{pal["cream"]}" opacity="0.82"/>
      <polygon points="136,282 186,256 178,318 118,308" fill="{pal["accent_soft"]}"/>
      <!-- Arrows guiding through therapy ribbon -->
      <line x1="274" y1="224" x2="348" y2="224" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <line x1="452" y1="224" x2="526" y2="224" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <!-- RIGHT: Smooth calm glowing pebbles -->
      <circle cx="596" cy="162" r="28" fill="{pal["cream"]}"/>
      <circle cx="654" cy="232" r="34" fill="{pal["accent"]}"/>
      <circle cx="578" cy="296" r="24" fill="{pal["accent_soft"]}"/>
      {star4(662, 146, 12, pal["accent"])}
    ''')


def _s040_04(pal: dict) -> str:
    """La caffeina resta a lungo: espresso cup casting long lingering wave into midnight."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Sun (afternoon) on left, Crescent Moon (night) on right -->
      <circle cx="154" cy="108" r="28" fill="{pal["accent"]}"/>
      <path d="M 656 80 A 30 30 0 1 0 656 140 A 22 22 0 1 1 656 80 Z" fill="{pal["cream"]}"/>
      <!-- Espresso cup at afternoon mark -->
      <g transform="translate(106, 206)">
        <path d="M 0 0 L 96 0 L 82 96 Q 78 108 62 108 L 34 108 Q 18 108 14 96 Z" fill="{pal["cream"]}"/>
        <path d="M 94 14 Q 124 14 124 40 Q 124 64 88 64" fill="none" stroke="{pal["cream"]}" stroke-width="8"/>
        <ellipse cx="48" cy="112" rx="58" ry="9" fill="{pal["accent"]}"/>
      </g>
      <!-- Decaying caffeine wave extending far into night -->
      <path d="M 224 186 Q 368 188 498 226 Q 608 258 708 264 L 708 368 L 224 368 Z"
            fill="{pal["accent"]}" opacity="0.22"/>
      <path d="M 224 186 Q 368 188 498 226 Q 608 258 708 264"
            fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Restless blocked bed pillow icon at midnight -->
      <g transform="translate(592, 294)">
        <rect x="0" y="20" width="114" height="32" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <circle cx="57" cy="20" r="14" fill="{pal["accent"]}" opacity="0.75"/>
      </g>
      <!-- Time dashed divider -->
      <line x1="400" y1="68" x2="400" y2="368" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.25"/>
    ''')


def _s040_05(pal: dict) -> str:
    """L'alcol non fa dormire bene: wine glasses fracturing a smooth dream wave."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Two wine glasses on left -->
      <g transform="translate(118, 134)">
        <path d="M 0 0 L 76 0 C 76 68 58 92 38 92 C 18 92 0 68 0 0 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <path d="M 8 36 L 68 36 C 66 72 52 84 38 84 C 24 84 10 72 8 36 Z" fill="{pal["accent"]}" opacity="0.82"/>
        <line x1="38" y1="92" x2="38" y2="212" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="12" y1="212" x2="64" y2="212" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <g transform="translate(216, 152) scale(0.88)">
        <path d="M 0 0 L 76 0 C 76 68 58 92 38 92 C 18 92 0 68 0 0 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <path d="M 8 44 L 68 44 C 66 72 52 84 38 84 C 24 84 10 72 8 44 Z" fill="{pal["muted"]}" opacity="0.65"/>
        <line x1="38" y1="92" x2="38" y2="212" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="12" y1="212" x2="64" y2="212" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Smooth expected wave dashed in background -->
      <path d="M 336 226 Q 430 144 524 226 T 712 226" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.32"/>
      <!-- Fragmented interrupted jagged wake spikes -->
      <polyline points="336,246 374,246 384,118 394,264 438,264 452,138 466,258 518,258 530,112 542,272 592,272 604,132 616,254 676,254 686,124 702,248"
                fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    ''')


def _s040_06(pal: dict) -> str:
    """Le regole semplici: chaotic harsh screen vs calm clock, dim lamp, cool room."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Harsh late-night glowing phone screen + tilted alarm -->
      <g transform="translate(116, 114)" opacity="0.78">
        <polygon points="88,48 228,12 228,176 88,126" fill="{pal["cream"]}" opacity="0.1"/>
        <rect x="24" y="42" width="76" height="148" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="34" y="58" width="56" height="114" rx="6" fill="{pal["cream"]}" opacity="0.55"/>
        <!-- Tilted erratic clock -->
        <circle cx="176" cy="206" r="42" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="176" y1="206" x2="156" y2="180" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Balanced trio of simple sleep rules -->
      {halo(600, 206, 138, pal["accent"], 0.4, 0.14)}
      <!-- 1. Consistent Clock -->
      <g transform="translate(524, 152)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="0" y1="0" x2="0" y2="-28" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="22" y2="10" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- 2. Dim warm hanging lamp -->
      <g transform="translate(658, 92)">
        <line x1="0" y1="-26" x2="0" y2="32" stroke="{pal["cream"]}" stroke-width="3"/>
        <polygon points="-32,68 32,68 18,32 -18,32" fill="{pal["accent"]}"/>
        <circle cx="0" cy="76" r="10" fill="{pal["cream"]}"/>
      </g>
      <!-- 3. Cool snowflake / thermostat pill -->
      <g transform="translate(596, 286)">
        <line x1="-26" y1="0" x2="26" y2="0" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="0" y1="-26" x2="0" y2="26" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-18" y1="-18" x2="18" y2="18" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="18" y1="-18" x2="-18" y2="18" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
    ''')


def _s040_07(pal: dict) -> str:
    """I due motori che chiamano il sonno: rising adenosine ramp + circadian wave."""
    circ_pts = [f"{88 + i * (624 / 59):.1f},{188 + 72 * math.cos(i * 0.14):.1f}" for i in range(60)]
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Sun & Moon anchors for circadian wave -->
      <circle cx="290" cy="86" r="22" fill="{pal["accent"]}"/>
      <path d="M 606 64 A 24 24 0 1 0 606 112 A 17 17 0 1 1 606 64 Z" fill="{pal["cream"]}"/>
      <!-- Steady rising adenosine sleep-pressure curve -->
      <path d="M 88 342 Q 340 278 696 106" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Sinusoidal circadian rhythm curve -->
      <polyline points="{" ".join(circ_pts)}" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.88"/>
      <!-- Intersection glow node showing maximum alertness vs deep sleep push -->
      {halo(576, 158, 52, pal["accent"], 0.55, 0.2)}
      <circle cx="576" cy="158" r="13" fill="{pal["accent"]}"/>
      <circle cx="576" cy="158" r="5" fill="{pal["cream"]}"/>
      <!-- Baseline axis -->
      <line x1="88" y1="354" x2="712" y2="354" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
    ''')


def _s040_08(pal: dict) -> str:
    """Allodole e gufi sono scritti nella biologia: dawn lark, midnight owl, DNA ribbon."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle central campfire glow -->
      {halo(400, 326, 78, pal["accent"], 0.35, 0.16)}
      <polygon points="400,278 374,348 426,348" fill="{pal["accent"]}"/>
      <polygon points="400,302 384,348 416,348" fill="{pal["cream"]}"/>
      <!-- LEFT: Early lark + sunrise -->
      <g transform="translate(186, 186)">
        <circle cx="0" cy="-68" r="34" fill="{pal["accent"]}" opacity="0.72"/>
        <!-- Minimalist perched/soaring bird silhouette -->
        <path d="M -52 16 Q -12 -32 36 -8 Q 62 -24 68 0 Q 22 44 -48 36 Z" fill="{pal["cream"]}"/>
        <circle cx="44" cy="-6" r="4" fill="{pal["shadow"]}"/>
      </g>
      <!-- RIGHT: Night owl + crescent moon -->
      <g transform="translate(614, 198)">
        <path d="M 12 -98 A 28 28 0 1 0 12 -42 A 20 20 0 1 1 12 -98 Z" fill="{pal["cream"]}"/>
        <!-- Minimalist geometric owl -->
        <ellipse cx="0" cy="18" rx="44" ry="56" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="-16" cy="2" r="11" fill="{pal["cream"]}"/>
        <circle cx="16" cy="2" r="11" fill="{pal["cream"]}"/>
        <circle cx="-16" cy="2" r="4" fill="{pal["shadow"]}"/>
        <circle cx="16" cy="2" r="4" fill="{pal["shadow"]}"/>
        <polygon points="0,12 -7,24 7,24" fill="{pal["accent"]}"/>
      </g>
      <!-- Delicate DNA double-helix arc connecting both chronotypes -->
      <path d="M 278 148 Q 338 92 400 148 T 522 148" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.8"/>
      <path d="M 278 148 Q 338 204 400 148 T 522 148" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.8"/>
    ''')


def _s040_09(pal: dict) -> str:
    """Di notte il cervello fa le pulizie profonde: cleansing wave through brain silhouette."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {halo(400, 212, 162, pal["accent"], 0.3, 0.12)}
      <!-- Minimalist rounded brain silhouette -->
      <path d="M 244 256 C 218 230 226 176 266 158 C 282 106 348 86 402 102 C 454 86 520 108 536 160 C 578 178 586 232 558 260 C 542 296 492 316 446 306 C 414 334 382 332 356 306 C 312 316 264 294 244 256 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4.5"/>
      <!-- Widening luminous cleansing fluid channels inside -->
      <path d="M 232 214 Q 320 162 400 212 T 582 214" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round" opacity="0.72"/>
      <path d="M 262 254 Q 348 228 424 264 T 566 254" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round" opacity="0.6"/>
      <!-- Metabolic debris drifting cleanly out to the right -->
      <circle cx="622" cy="198" r="8" fill="{pal["muted"]}" opacity="0.7"/>
      <circle cx="654" cy="226" r="10" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="686" cy="204" r="6" fill="{pal["muted"]}" opacity="0.4"/>
      <circle cx="642" cy="264" r="7" fill="{pal["muted"]}" opacity="0.45"/>
      {star4(328, 146, 12, pal["accent"])}
      {star4(472, 142, 10, pal["cream"])}
    ''')


def _s040_10(pal: dict) -> str:
    """I sogni collegano idee lontane: musical notes bridged to periodic honeycomb tiles."""
    hex_pts = [(578, 184), (626, 184), (602, 224), (554, 224), (650, 224), (578, 264), (626, 264)]
    tiles = "".join(
        f'<rect x="{x - 18}" y="{y - 18}" width="36" height="36" rx="7" fill="{pal["accent"] if i == 2 else pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
        for i, (x, y) in enumerate(hex_pts)
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {halo(400, 142, 118, pal["accent"], 0.35, 0.12)}
      <!-- Sweeping luminous dream arc linking two distant worlds -->
      <path d="M 192 178 Q 400 34 602 178" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 8"/>
      {star4(400, 106, 18, pal["accent"])}
      <!-- LEFT ISLAND: Musical melody / note -->
      <circle cx="192" cy="228" r="88" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="166" y1="264" x2="166" y2="184" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="224" y1="252" x2="224" y2="172" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="166" y1="184" x2="224" y2="172" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <ellipse cx="154" cy="264" rx="16" ry="11" fill="{pal["accent"]}"/>
      <ellipse cx="212" cy="252" rx="16" ry="11" fill="{pal["cream"]}"/>
      <!-- RIGHT ISLAND: Periodic grid matrix -->
      <circle cx="602" cy="228" r="88" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      {tiles}
    ''')


def _s040_11(pal: dict) -> str:
    """Dormire poco accende la fame di zuccheri: low sleep tilting balance toward sweets."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tilted fulcrum & beam -->
      <polygon points="400,262 346,376 454,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <circle cx="400" cy="262" r="13" fill="{pal["accent"]}"/>
      <g transform="rotate(14 400 262)">
        <rect x="136" y="254" width="528" height="14" rx="6" fill="{pal["cream"]}"/>
        <!-- High neglected apple side (left) -->
        <g transform="translate(216, 206)">
          <circle cx="0" cy="14" r="36" fill="{pal["soft"]}"/>
          <path d="M 0 -22 Q 8 -40 24 -36" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        </g>
        <!-- Heavy weighted pastry/donut side (right) -->
        <g transform="translate(578, 196)">
          {halo(0, 12, 82, pal["accent"], 0.45, 0.16)}
          <circle cx="0" cy="12" r="46" fill="{pal["accent"]}"/>
          <circle cx="0" cy="12" r="16" fill="{pal["shadow"]}"/>
          <circle cx="-18" cy="-12" r="4" fill="{pal["cream"]}"/>
          <circle cx="20" cy="-6" r="4" fill="{pal["cream"]}"/>
          <circle cx="4" cy="34" r="4" fill="{pal["cream"]}"/>
        </g>
      </g>
      <!-- Tiny drained moon badge above left -->
      <g transform="translate(184, 96)">
        <rect x="0" y="0" width="66" height="32" rx="7" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="8" y="8" width="14" height="16" rx="3" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s040_12(pal: dict) -> str:
    """I microsonni colpiscono senza avviso: road drifting car + shutting eyelid warning."""
    return wrap_svg(f'''
      <!-- Night road vanishing perspective -->
      <rect x="0" y="246" width="800" height="204" fill="{pal["shadow"]}" opacity="0.72"/>
      <polygon points="334,246 466,246 726,450 74,450" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="400" y1="252" x2="400" y2="444" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="18 22" opacity="0.45"/>
      <!-- Drifting car veering right across lane line -->
      <g transform="translate(468, 306) rotate(12)">
        <rect x="-54" y="-22" width="108" height="44" rx="12" fill="{pal["cream"]}"/>
        <rect x="-36" y="-40" width="72" height="24" rx="8" fill="{pal["soft"]}"/>
        <circle cx="-36" cy="2" r="9" fill="{pal["accent"]}"/>
        <circle cx="36" cy="2" r="9" fill="{pal["accent"]}"/>
      </g>
      <!-- Giant shutting eyelid framed above the highway -->
      {halo(400, 134, 108, pal["accent"], 0.42, 0.14)}
      <path d="M 244 134 Q 400 46 556 134 Q 400 176 244 134 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Closed heavy upper lid curve -->
      <path d="M 244 134 Q 400 176 556 134" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <!-- Subtle alert triangle peak -->
      <polygon points="400,56 418,90 382,90" fill="{pal["accent"]}"/>
      <circle cx="400" cy="82" r="3.5" fill="{pal["shadow"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 92 — Partire dal perché (Simon Sinek) — 7 scenes
# ---------------------------------------------------------------------------

def _s092_01(pal: dict) -> str:
    """Il cerchio d'oro: 3 crisp concentric rings radiating outward from golden core."""
    return wrap_svg(f'''
      {halo(400, 225, 198, pal["accent"], 0.25, 0.08)}
      <!-- Outer ring (What) -->
      <circle cx="400" cy="225" r="168" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="6"/>
      <!-- Middle ring (How) -->
      <circle cx="400" cy="225" r="112" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="6"/>
      <!-- Inner radiant core (Why) -->
      <circle cx="400" cy="225" r="56" fill="{pal["accent"]}"/>
      {star4(400, 225, 28, pal["cream"])}
      <!-- Outward directional communication rays from center -->
      <line x1="458" y1="225" x2="616" y2="225" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <polygon points="632,225 608,211 608,239" fill="{pal["accent"]}"/>
      <line x1="342" y1="225" x2="184" y2="225" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <polygon points="168,225 192,211 192,239" fill="{pal["accent"]}"/>
      <line x1="400" y1="167" x2="400" y2="48" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <polygon points="400,34 388,54 412,54" fill="{pal["accent"]}"/>
    ''')


def _s092_02(pal: dict) -> str:
    """I fratelli Wright: heavy grounded coin pedestal vs bicycle wheel soaring as biplane."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Langley — funded heavy podium grounded on earth -->
      <g transform="translate(120, 166)" opacity="0.72">
        <rect x="0" y="138" width="160" height="68" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="46" cy="108" r="24" fill="{pal["muted"]}"/>
        <circle cx="114" cy="108" r="24" fill="{pal["muted"]}"/>
        <circle cx="80" cy="76" r="26" fill="{pal["soft"]}"/>
        <!-- Downward gravity arrow -->
        <line x1="80" y1="10" x2="80" y2="42" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Wright brothers — bicycle wheel soaring into minimalist biplane -->
      {halo(600, 168, 126, pal["accent"], 0.42, 0.14)}
      <!-- Sweeping flight arc rising from wheel -->
      <path d="M 468 326 Q 536 276 594 184" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 8"/>
      <!-- Bicycle wheel on ground -->
      <circle cx="478" cy="336" r="34" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="478" cy="336" r="6" fill="{pal["accent"]}"/>
      <!-- Sleek minimalist biplane soaring high -->
      <g transform="translate(604, 154) rotate(-14)">
        <rect x="-78" y="-34" width="156" height="12" rx="6" fill="{pal["cream"]}"/>
        <rect x="-64" y="-8" width="128" height="12" rx="6" fill="{pal["accent"]}"/>
        <line x1="-38" y1="-22" x2="-38" y2="-8" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="38" y1="-22" x2="38" y2="-8" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="-92" y="-22" width="18" height="22" rx="4" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s092_03(pal: dict) -> str:
    """Ho un sogno, non un piano: radiant microphone stand calling unified crowd silhouettes."""
    crowd = [
        (164, 346), (222, 336), (280, 348), (338, 338),
        (462, 338), (520, 348), (578, 336), (636, 346),
        (194, 378), (254, 372), (314, 380), (486, 380), (546, 372), (606, 378),
    ]
    dots = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="14" fill="{pal["accent"] if i % 3 == 0 else pal["cream"]}" opacity="0.88"/>'
        for i, (cx, cy) in enumerate(crowd)
    )
    return wrap_svg(f'''
      {floor_band(pal, 392)}
      <!-- Grand sweeping inspiration wave arcs radiating from center -->
      {halo(400, 142, 178, pal["accent"], 0.28, 0.1)}
      <circle cx="400" cy="142" r="118" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.45"/>
      <circle cx="400" cy="142" r="76" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
      <!-- Minimalist monumental steps -->
      <rect x="242" y="294" width="316" height="14" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="288" y="274" width="224" height="16" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Central golden microphone stand -->
      <line x1="400" y1="158" x2="400" y2="274" stroke="{pal["cream"]}" stroke-width="6"/>
      <rect x="382" y="106" width="36" height="58" rx="18" fill="{pal["accent"]}"/>
      <!-- Sea of unified silhouettes drawn toward the dream -->
      {dots}
      {star4(400, 62, 14, pal["accent"])}
    ''')


def _s092_04(pal: dict) -> str:
    """Il test del sedano: mismatched junk basket vs aligned healthy celery basket."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Mismatched cluttered basket -->
      <g transform="translate(114, 152)" opacity="0.72">
        <!-- Random mismatched shapes sticking out -->
        <rect x="24" y="14" width="38" height="72" rx="8" fill="{pal["muted"]}" transform="rotate(-14 42 50)"/>
        <circle cx="96" cy="36" r="26" fill="{pal["soft"]}"/>
        <polygon points="118,22 156,74 114,74" fill="{pal["muted"]}"/>
        <polygon points="0,78 172,78 152,188 20,188" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Crisp celery & healthy aligned basket -->
      <g transform="translate(514, 128)">
        {halo(86, 98, 124, pal["accent"], 0.42, 0.14)}
        <!-- Tall crisp celery stalks -->
        <rect x="30" y="0" width="16" height="114" rx="8" fill="{pal["accent"]}" transform="rotate(-8 38 56)"/>
        <rect x="52" y="-12" width="18" height="126" rx="9" fill="{pal["cream"]}"/>
        <rect x="78" y="4" width="16" height="110" rx="8" fill="{pal["accent"]}" transform="rotate(8 86 56)"/>
        <!-- Healthy milk bottle & round fruit -->
        <rect x="108" y="28" width="34" height="82" rx="8" fill="{pal["cream"]}" opacity="0.9"/>
        <circle cx="14" cy="90" r="22" fill="{pal["accent_soft"]}"/>
        <!-- Clean woven basket -->
        <polygon points="0,102 172,102 152,212 20,212" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        {checkmark(86, 158, 22, pal["accent"], pal["shadow"])}
      </g>
    ''')


def _s092_05(pal: dict) -> str:
    """Clienti fedeli o clienti comprati: soaring loyal plane vs falling price tag."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Fragile bargain price tag slipping downward -->
      <g transform="translate(152, 166)" opacity="0.76">
        <line x1="48" y1="-58" x2="48" y2="6" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <polygon points="10,6 86,6 96,42 48,144 0,42" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <circle cx="48" cy="30" r="10" fill="{pal["muted"]}"/>
        <polyline points="26,96 48,120 70,96" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Soaring loyal airplane inside warm heart halo -->
      {halo(600, 198, 126, pal["accent"], 0.44, 0.16)}
      <path d="M 484 316 Q 554 228 672 134" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="9 8"/>
      <!-- Minimalist soaring plane -->
      <g transform="translate(612, 178) rotate(-28)">
        <polygon points="64,0 -48,-36 -26,0 -48,36" fill="{pal["cream"]}"/>
        <polygon points="64,0 -26,0 -48,36" fill="{pal["accent"]}"/>
      </g>
      <!-- Loyal heart emblem below flight arc -->
      <path d="M 556 318 C 534 300 532 280 546 276 C 552 274 555 279 556 284 C 557 279 560 274 566 276 C 580 280 578 300 556 318 Z"
            fill="{pal["accent"]}"/>
    ''')


def _s092_06(pal: dict) -> str:
    """I primi che ti seguono: bell curve with illuminated left 16% innovators slice."""
    pts_full = []
    pts_left = []
    for i in range(65):
        t = (i - 32) / 11.5
        x = 80 + i * (640 / 64)
        y = 356 - 238 * math.exp(-0.5 * t * t)
        pts_full.append(f"{x:.1f},{y:.1f}")
        if x <= 264:
            pts_left.append(f"{x:.1f},{y:.1f}")
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Subtle full adoption bell curve (majority muted) -->
      <path d="M 80 356 L {" ".join(pts_full)} L 720 356 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Illuminated first 16% innovators & early adopters slice -->
      {halo(222, 266, 86, pal["accent"], 0.48, 0.18)}
      <path d="M 80 356 L {" ".join(pts_left)} L 264 356 Z" fill="{pal["accent"]}"/>
      <!-- Vertical tipping-point threshold line -->
      <line x1="264" y1="88" x2="264" y2="368" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <!-- Momentum wave arrows crossing tipping point toward majority -->
      <path d="M 218 198 Q 338 118 456 154" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="8 7"/>
      <polygon points="472,160 448,140 446,166" fill="{pal["cream"]}"/>
      {star4(264, 78, 14, pal["accent"])}
    ''')


def _s092_07(pal: dict) -> str:
    """Quando il fondatore se ne va: The Split — Why path drifting away from What line."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Shared origin node on left (founder's start) -->
      {halo(152, 224, 62, pal["accent"], 0.5, 0.18)}
      <circle cx="152" cy="224" r="24" fill="{pal["accent"]}"/>
      <circle cx="152" cy="224" r="8" fill="{pal["cream"]}"/>
      <!-- Shared early unified trunk -->
      <line x1="176" y1="224" x2="318" y2="224" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Split point node -->
      <circle cx="318" cy="224" r="12" fill="{pal["cream"]}"/>
      <!-- Upper diverging luminous WHY path fading smoothly -->
      <path d="M 318 224 Q 446 218 524 148 Q 598 86 686 96" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-dasharray="10 8" stroke-linecap="round"/>
      {star4(690, 96, 15, pal["accent"])}
      <!-- Lower mechanical rigid WHAT path driving toward cold volume/price -->
      <path d="M 318 224 Q 446 238 532 296 L 686 322" fill="none" stroke="{pal["muted"]}" stroke-width="9" stroke-linecap="round"/>
      <rect x="652" y="294" width="52" height="52" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <!-- Vertical separation gap indicator -->
      <line x1="588" y1="128" x2="588" y2="286" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
      <polygon points="588,118 578,136 598,136" fill="{pal["accent"]}"/>
      <polygon points="588,296 578,278 598,278" fill="{pal["muted"]}"/>
    ''')


SCENES_BY_BOOK = {
    54: [
        _s054_01, _s054_02, _s054_03, _s054_04, _s054_05, _s054_06, _s054_07,
        _s054_08, _s054_09, _s054_10, _s054_11, _s054_12, _s054_13,
    ],
    33: [
        _s033_01, _s033_02, _s033_03, _s033_04, _s033_05,
        _s033_06, _s033_07, _s033_08, _s033_09,
    ],
    40: [
        _s040_01, _s040_02, _s040_03, _s040_04, _s040_05, _s040_06,
        _s040_07, _s040_08, _s040_09, _s040_10, _s040_11, _s040_12,
    ],
    92: [
        _s092_01, _s092_02, _s092_03, _s092_04, _s092_05, _s092_06, _s092_07,
    ],
}
