"""Bespoke editorial 16:9 SVG story scenes for books 202..208 (49 scenes total)."""

import math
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


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 202 — Peter Lynch (One Up On Wall Street)
# ─────────────────────────────────────────────────────────────────────────────

def _s202_01(pal: dict) -> str:
    """Osserva il mondo prima dei report di borsa: mall bag -> lens -> clean ledger."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: storefront & shopping bag -->
      <rect x="78" y="138" width="164" height="234" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="64,138 256,138 238,104 82,104" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <rect x="106" y="172" width="108" height="84" rx="4" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.7"/>
      <rect x="130" y="282" width="60" height="90" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <!-- Glowing shopping bag foreground -->
      <g transform="translate(226, 232)">
        <path d="M 18 28 Q 18 0 42 0 Q 66 0 66 28" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="6" y="28" width="72" height="82" rx="6" fill="{pal["accent"]}"/>
        <line x1="22" y1="54" x2="62" y2="54" stroke="{pal["cream"]}" stroke-width="3" opacity="0.6" stroke-linecap="round"/>
      </g>
      <!-- Center: connecting magnifying lens -->
      {halo(404, 218, 76, pal["accent"], 0.48, 0.16)}
      <line x1="306" y1="264" x2="352" y2="238" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.55"/>
      <line x1="454" y1="218" x2="508" y2="218" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.78"/>
      <circle cx="404" cy="210" r="46" fill="{pal["bg_dark"]}" fill-opacity="0.75" stroke="{pal["cream"]}" stroke-width="6"/>
      <line x1="436" y1="244" x2="466" y2="280" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polyline points="382,224 398,206 410,214 428,190" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Right: clean balance ledger -->
      <rect x="518" y="96" width="194" height="260" rx="12" fill="{pal["cream"]}"/>
      <rect x="546" y="128" width="110" height="12" rx="4" fill="{pal["bg_dark"]}"/>
      <rect x="546" y="162" width="138" height="8" rx="4" fill="{pal["muted"]}"/>
      <rect x="546" y="184" width="122" height="8" rx="4" fill="{pal["muted"]}"/>
      <rect x="546" y="218" width="42" height="66" rx="4" fill="{pal["accent_soft"]}"/>
      <rect x="600" y="198" width="42" height="86" rx="4" fill="{pal["accent"]}"/>
      <rect x="654" y="248" width="32" height="36" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
      {checkmark(670, 318, 20, pal["accent"], pal["cream"])}
    ''')


def _s202_02(pal: dict) -> str:
    """Spiega l'investimento in due minuti: simple café thesis vs tangled chart."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: cozy café table with 2 figures and 3 crisp dots speech bubble -->
      <rect x="116" y="274" width="186" height="12" rx="5" fill="{pal["cream"]}"/>
      <rect x="200" y="286" width="16" height="82" fill="{pal["muted"]}"/>
      <rect x="166" y="362" width="84" height="8" rx="4" fill="{pal["muted"]}"/>
      <!-- Two small cups -->
      <rect x="150" y="252" width="24" height="22" rx="3" fill="{pal["accent"]}"/>
      <rect x="242" y="252" width="24" height="22" rx="3" fill="{pal["cream"]}" opacity="0.88"/>
      {figure(108, 174, pal["cream"], 0.72)}
      {figure(308, 174, pal["accent"], 0.72)}
      <!-- Clear concise bubble with 3 glowing bars -->
      {halo(208, 114, 72, pal["accent"], 0.36, 0.12)}
      <rect x="116" y="64" width="184" height="92" rx="22" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <polygon points="184,156 206,156 178,184" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="152" cy="94" r="6" fill="{pal["accent"]}"/>
      <line x1="168" y1="94" x2="268" y2="94" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="152" cy="116" r="6" fill="{pal["accent"]}"/>
      <line x1="168" y1="116" x2="246" y2="116" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="152" cy="138" r="6" fill="{pal["accent"]}"/>
      <line x1="168" y1="138" x2="226" y2="138" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- RIGHT: tangled confusing chart web -->
      <rect x="448" y="76" width="286" height="248" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.82"/>
      <path d="M 472 268 C 510 110, 520 310, 558 140 C 590 290, 620 110, 646 252 C 674 160, 690 280, 714 118"
            fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.7"/>
      <path d="M 472 150 C 520 296, 560 98, 608 286 C 638 142, 668 294, 714 210"
            fill="none" stroke="{pal["soft"]}" stroke-width="3" stroke-dasharray="7 5" opacity="0.85"/>
      <path d="M 478 214 Q 542 184 584 228 T 708 168"
            fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <circle cx="590" cy="196" r="34" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <path d="M 578 184 A 13 13 0 1 1 598 196 C 592 200 590 204 590 209" fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linecap="round"/>
      <circle cx="590" cy="218" r="3" fill="{pal["muted"]}"/>
    ''')


def _s202_03(pal: dict) -> str:
    """Non tutte le aziende corrono allo stesso passo: fast crash vs steady dividend track."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle chart grid -->
      {"".join(f'<line x1="76" y1="{y}" x2="724" y2="{y}" stroke="{pal["cream"]}" stroke-width="1" opacity="0.1"/>' for y in range(84, 360, 56))}
      <!-- Volatile startup rocket curve (spikes then crashes) -->
      <polyline points="86,282 178,246 254,116 330,72 396,174 446,326 520,342"
                fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="9 6" stroke-linejoin="round"/>
      <polygon points="330,52 344,82 316,82" fill="{pal["muted"]}"/>
      <circle cx="446" cy="326" r="9" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Downward splash lines at crash -->
      <line x1="428" y1="306" x2="412" y2="288" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.6"/>
      <line x1="464" y1="306" x2="480" y2="288" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.6"/>
      <!-- Steady food-brand track with regular golden dividend coins -->
      <path d="M 86 308 L 218 282 L 350 256 L 482 228 L 614 198 L 716 174"
            fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      {"".join(
          f'<g><circle cx="{x}" cy="{y}" r="14" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
          f'<line x1="{x}" y1="{y + 14}" x2="{x}" y2="376" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="3 5" opacity="0.28"/></g>'
          for x, y in [(164, 293), (284, 269), (404, 244), (524, 219), (644, 191)]
      )}
      {halo(716, 174, 42, pal["accent"], 0.48, 0.18)}
      <circle cx="716" cy="174" r="12" fill="{pal["cream"]}"/>
    ''')


def _s202_04(pal: dict) -> str:
    """Le previsioni macro distraggono dal lavoro vero: noisy TV vs real shoes, medicine, software."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Background dimmed noisy talk-show TV -->
      <g opacity="0.45">
        <rect x="242" y="56" width="316" height="174" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="354" y1="56" x2="318" y2="28" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="446" y1="56" x2="482" y2="28" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <polyline points="274,162 316,112 346,184 390,94 426,176 462,126 504,158 526,144"
                  fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linejoin="round"/>
        <!-- Radiating noise arcs -->
        <path d="M 218 112 Q 198 142 218 172" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <path d="M 192 94 Q 162 142 192 190" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round"/>
        <path d="M 582 112 Q 602 142 582 172" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <path d="M 608 94 Q 638 142 608 190" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round"/>
      </g>
      <!-- Foreground steady workbench -->
      <rect x="86" y="346" width="628" height="22" rx="6" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- 1. Shoe silhouette -->
      <g transform="translate(120, 250)">
        {halo(76, 46, 62, pal["accent"], 0.34, 0.12)}
        <path d="M 14 78 L 14 26 L 44 18 L 68 54 L 132 62 Q 146 66 146 80 L 146 92 L 14 92 Z" fill="{pal["cream"]}"/>
        <rect x="14" y="82" width="132" height="12" rx="4" fill="{pal["accent"]}"/>
        <line x1="56" y1="36" x2="66" y2="30" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="68" y1="48" x2="78" y2="42" stroke="{pal["shadow"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- 2. Medicine capsule bottle -->
      <g transform="translate(352, 234)">
        {halo(48, 56, 62, pal["accent"], 0.34, 0.12)}
        <rect x="20" y="6" width="56" height="16" rx="4" fill="{pal["cream"]}"/>
        <rect x="12" y="22" width="72" height="88" rx="10" fill="{pal["accent"]}"/>
        <rect x="24" y="42" width="48" height="44" rx="4" fill="{pal["cream"]}"/>
        <rect x="44" y="50" width="8" height="28" rx="2" fill="{pal["accent"]}"/>
        <rect x="34" y="60" width="28" height="8" rx="2" fill="{pal["accent"]}"/>
      </g>
      <!-- 3. Software laptop -->
      <g transform="translate(534, 246)">
        {halo(74, 52, 62, pal["accent"], 0.34, 0.12)}
        <rect x="16" y="10" width="116" height="76" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <polyline points="38,56 58,42 78,52 108,28" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <polygon points="0,88 148,88 136,100 12,100" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s202_05(pal: dict) -> str:
    """Diffida delle mode: hyped bursting bubble vs humble bottle cap & steady gears."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: flashy bursting hype bubble & silhouettes rushing -->
      <g opacity="0.62">
        <circle cx="204" cy="148" r="76" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="14 8"/>
        <circle cx="204" cy="148" r="54" fill="{pal["muted"]}" opacity="0.18"/>
        {star4(264, 96, 16, pal["muted"])}
        {star4(134, 114, 12, pal["muted"])}
        <line x1="258" y1="196" x2="292" y2="218" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="150" y1="204" x2="116" y2="226" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <!-- Rushing tiny crowd -->
        {figure(124, 272, pal["muted"], 0.45)}
        {figure(204, 266, pal["muted"], 0.48)}
        {figure(282, 274, pal["muted"], 0.44)}
      </g>
      <!-- RIGHT: unglamorous bottle cap & steady golden gear producing margin bars -->
      <g transform="translate(596, 184)">
        {halo(0, -14, 114, pal["accent"], 0.42, 0.14)}
        {gear(0, -14, 72, 56, 18, pal["cream"], pal["bg_dark"], pal["accent"])}
        <circle cx="0" cy="-14" r="36" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
      </g>
      <!-- Solid growing margin bars underneath -->
      <rect x="488" y="328" width="44" height="44" rx="5" fill="{pal["accent_soft"]}"/>
      <rect x="548" y="308" width="44" height="64" rx="5" fill="{pal["accent_soft"]}"/>
      <rect x="608" y="286" width="44" height="86" rx="5" fill="{pal["accent"]}"/>
      <rect x="668" y="262" width="44" height="110" rx="5" fill="{pal["accent"]}"/>
    ''')


def _s202_06(pal: dict) -> str:
    """I ribassi sono normali come l'inverno: storm cloud valley, sailboat sailing to sunrise."""
    return wrap_svg(f'''
      <!-- Warm sunrise arch far right -->
      {halo(648, 232, 112, pal["accent"], 0.36, 0.16)}
      <circle cx="648" cy="232" r="56" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Storm cloud left -->
      <g transform="translate(106, 62)" opacity="0.72">
        <circle cx="64" cy="64" r="42" fill="{pal["muted"]}"/>
        <circle cx="118" cy="50" r="52" fill="{pal["muted"]}"/>
        <circle cx="176" cy="64" r="38" fill="{pal["muted"]}"/>
        <rect x="60" y="64" width="120" height="42" fill="{pal["muted"]}"/>
        <!-- Diagonal winter rain streaks -->
        <line x1="68" y1="126" x2="48" y2="178" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.35" stroke-linecap="round"/>
        <line x1="112" y1="122" x2="92" y2="188" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.35" stroke-linecap="round"/>
        <line x1="158" y1="126" x2="138" y2="178" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.35" stroke-linecap="round"/>
      </g>
      <!-- Rolling sea waves dipping left and rising right -->
      <path d="M 0 286 Q 120 356 260 326 Q 420 288 540 264 Q 680 236 800 250 L 800 450 L 0 450 Z" fill="{pal["shadow"]}"/>
      <path d="M 0 286 Q 120 356 260 326 Q 420 288 540 264 Q 680 236 800 250" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      <!-- Steadfast sailboat riding upward toward sunrise -->
      <g transform="translate(416, 250) rotate(-10)">
        <path d="M -56 12 L 56 12 L 38 40 L -38 40 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="12" x2="0" y2="-82" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="4,-76 58,4 4,4" fill="{pal["accent"]}"/>
        <polygon points="-6,-56 -44,4 -6,4" fill="{pal["cream"]}" opacity="0.82"/>
      </g>
      <!-- Compass rose watermark bottom left -->
      <circle cx="136" cy="378" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.28"/>
      <polygon points="136,358 142,378 136,398 130,378" fill="{pal["accent"]}" opacity="0.55"/>
    ''')


def _s202_07(pal: dict) -> str:
    """Espandersi troppo spesso peggiora un'ottima azienda: glowing coffee leaking into tangled box."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Strong core coffee cup pillar left -->
      <g transform="translate(132, 134)">
        {halo(92, 108, 108, pal["accent"], 0.42, 0.14)}
        <path d="M 28 84 L 156 84 L 140 206 Q 134 226 112 226 L 72 226 Q 50 226 44 206 Z" fill="{pal["cream"]}"/>
        <path d="M 152 104 Q 192 104 192 138 Q 192 172 146 172" fill="none" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
        <rect x="18" y="226" width="148" height="12" rx="6" fill="{pal["accent"]}"/>
        <!-- Warm steam ribbons -->
        <path d="M 68 62 Q 56 38 72 18" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 96 58 Q 84 30 100 6" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 124 62 Q 112 38 128 18" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Leaking dashed siphon pipe draining value right -->
      <path d="M 326 248 L 516 248" fill="none" stroke="{pal["muted"]}" stroke-width="10" stroke-dasharray="12 10"/>
      <circle cx="386" cy="274" r="5" fill="{pal["accent"]}" opacity="0.7"/>
      <circle cx="428" cy="292" r="6" fill="{pal["accent"]}" opacity="0.55"/>
      <circle cx="468" cy="318" r="4" fill="{pal["accent"]}" opacity="0.4"/>
      <circle cx="428" cy="356" r="14" fill="{pal["accent"]}" opacity="0.25"/>
      <!-- Disconnected dim electronics box right -->
      <g transform="translate(514, 152)" opacity="0.72">
        <rect x="0" y="0" width="196" height="196" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <rect x="24" y="28" width="148" height="84" rx="6" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="68" y1="50" x2="128" y2="90" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="128" y1="50" x2="68" y2="90" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="52" cy="148" r="12" fill="{pal["muted"]}" opacity="0.6"/>
        <circle cx="98" cy="148" r="12" fill="{pal["muted"]}" opacity="0.6"/>
        <circle cx="144" cy="148" r="12" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 203 — Stanley & Danko (The Millionaire Next Door)
# ─────────────────────────────────────────────────────────────────────────────

def _s203_01(pal: dict) -> str:
    """Un alto reddito non equivale alla ricchezza: flashy car + empty vault vs plain sedan + full vault."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: flashy sports car + nearly empty wealth bar -->
      <g transform="translate(88, 130)">
        <!-- Sleek sports car silhouette -->
        <path d="M 16 122 L 58 88 L 154 88 L 214 114 L 246 122 L 246 150 L 16 150 Z" fill="{pal["cream"]}" opacity="0.72"/>
        <circle cx="66" cy="150" r="20" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="5"/>
        <circle cx="194" cy="150" r="20" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="5"/>
        <!-- Tiny vault bar beneath -->
        <rect x="34" y="196" width="186" height="24" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="38" y="200" width="28" height="16" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: modest sedan + tall glowing golden vault stack -->
      <g transform="translate(468, 92)">
        {halo(130, 128, 118, pal["accent"], 0.4, 0.14)}
        <!-- Tall stacked gold wealth bars -->
        <rect x="28" y="48" width="204" height="28" rx="6" fill="{pal["accent"]}"/>
        <rect x="28" y="84" width="204" height="28" rx="6" fill="{pal["accent_soft"]}"/>
        <rect x="28" y="120" width="204" height="28" rx="6" fill="{pal["accent"]}"/>
        <!-- Plain reliable boxy sedan foreground -->
        <path d="M 16 206 L 44 176 L 146 176 L 182 206 L 236 210 L 236 238 L 16 238 Z" fill="{pal["cream"]}"/>
        <circle cx="68" cy="238" r="19" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="186" cy="238" r="19" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        {checkmark(224, 34, 20, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s203_02(pal: dict) -> str:
    """La frugalità è la base dell'accumulo silenzioso: wide income-expense gap filling glowing jar."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Top horizontal income bar -->
      <rect x="78" y="86" width="644" height="24" rx="10" fill="{pal["cream"]}"/>
      <!-- Lower modest expense bar -->
      <rect x="78" y="216" width="380" height="24" rx="10" fill="{pal["muted"]}"/>
      <!-- Highlighted frugal margin bracket -->
      <line x1="168" y1="118" x2="168" y2="208" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <polygon points="168,116 160,130 176,130" fill="{pal["accent"]}"/>
      <polygon points="168,210 160,196 176,196" fill="{pal["accent"]}"/>
      <!-- Funnel flowing surplus margin into golden jar -->
      <polygon points="468,118 656,118 594,204 530,204" fill="{pal["accent"]}" opacity="0.22"/>
      <line x1="562" y1="120" x2="562" y2="240" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 8"/>
      <!-- Glowing savings jar -->
      {jar(500, 224, 124, 146, pal["cream"], pal["shadow"], glow=True)}
      <rect x="512" y="294" width="100" height="66" rx="10" fill="{pal["accent"]}"/>
      <circle cx="538" cy="272" r="10" fill="{pal["accent"]}"/>
      <circle cx="568" cy="264" r="11" fill="{pal["cream"]}"/>
      <circle cx="586" cy="280" r="9" fill="{pal["accent_soft"]}"/>
      <!-- Modest timeless house silhouette left -->
      <g transform="translate(114, 286)" opacity="0.78">
        <polygon points="0,34 62,0 124,34" fill="{pal["cream"]}"/>
        <rect x="14" y="34" width="96" height="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="50" y="56" width="24" height="34" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s203_03(pal: dict) -> str:
    """La libertà finanziaria batte lo status apparente: weighted by lease loops vs 4-day calendar freedom."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: figure under heavy chained rings & clock pressure -->
      <g opacity="0.75">
        {figure(200, 178, pal["muted"], 0.88)}
        <circle cx="200" cy="112" r="38" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="200" y1="112" x2="200" y2="86" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="200" y1="112" x2="220" y2="112" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <!-- Chained rings beside legs -->
        <circle cx="118" cy="336" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="142" y1="336" x2="176" y2="336" stroke="{pal["muted"]}" stroke-width="4"/>
        <circle cx="282" cy="336" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="224" y1="336" x2="258" y2="336" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: serene 7-day grid (4 work, 3 luminous free days) under sun halo -->
      {halo(600, 128, 72, pal["accent"], 0.45, 0.16)}
      <circle cx="600" cy="128" r="32" fill="{pal["accent"]}"/>
      <g transform="translate(466, 224)">
        {"".join(
            f'<rect x="{i * 40}" y="0" width="32" height="58" rx="6" fill="{pal["muted"] if i < 4 else pal["accent"]}" '
            f'stroke="{pal["cream"]}" stroke-width="{"1.5" if i < 4 else "2.5"}"/>'
            for i in range(7)
        )}
        <rect x="0" y="76" width="152" height="10" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="160" y="76" width="112" height="10" rx="4" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s203_04(pal: dict) -> str:
    """Pianificare il patrimonio richiede tempo vero: tiny clock & chaos vs glowing hourglass & ledger."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: tiny dim hourglass + scattered angled slips -->
      <g transform="translate(152, 232)" opacity="0.6">
        <polygon points="0,0 56,0 28,38" fill="{pal["muted"]}"/>
        <polygon points="28,38 0,76 56,76" fill="{pal["muted"]}"/>
        <rect x="-8" y="-8" width="72" height="8" rx="3" fill="{pal["cream"]}"/>
        <rect x="-8" y="76" width="72" height="8" rx="3" fill="{pal["cream"]}"/>
      </g>
      <rect x="92" y="138" width="72" height="44" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(-14 128 160)"/>
      <rect x="184" y="112" width="76" height="44" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate(11 222 134)"/>
      <!-- RIGHT: large glowing hourglass beside crisp aligned plan sheet -->
      {halo(422, 212, 108, pal["accent"], 0.36, 0.12)}
      <g transform="translate(362, 104)">
        <rect x="-12" y="-12" width="144" height="14" rx="5" fill="{pal["cream"]}"/>
        <polygon points="4,4 116,4 60,104" fill="{pal["accent_soft"]}" opacity="0.8"/>
        <polygon points="60,104 4,212 116,212" fill="{pal["accent"]}"/>
        <rect x="-12" y="212" width="144" height="14" rx="5" fill="{pal["cream"]}"/>
        <line x1="60" y1="92" x2="60" y2="176" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="4 6"/>
      </g>
      <!-- Structured wealth plan ledger -->
      <rect x="536" y="106" width="184" height="226" rx="12" fill="{pal["cream"]}"/>
      <rect x="562" y="136" width="96" height="10" rx="4" fill="{pal["accent"]}"/>
      <line x1="562" y1="168" x2="692" y2="168" stroke="{pal["bg_dark"]}" stroke-width="5" stroke-linecap="round" opacity="0.45"/>
      <line x1="562" y1="196" x2="676" y2="196" stroke="{pal["bg_dark"]}" stroke-width="5" stroke-linecap="round" opacity="0.45"/>
      <line x1="562" y1="224" x2="684" y2="224" stroke="{pal["bg_dark"]}" stroke-width="5" stroke-linecap="round" opacity="0.45"/>
      <rect x="562" y="256" width="132" height="46" rx="8" fill="{pal["accent"]}" opacity="0.22"/>
      {checkmark(668, 279, 17, pal["accent"], pal["cream"])}
    ''')


def _s203_05(pal: dict) -> str:
    """Gli aiuti continui possono indebolire i figli adulti: endless funnel vs independent rooted tree."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: endless golden funnel pouring onto tiny fragile sapling/crutch -->
      <g transform="translate(120, 74)">
        <polygon points="0,0 160,0 100,88 60,88" fill="{pal["muted"]}" opacity="0.55" stroke="{pal["cream"]}" stroke-width="2"/>
        <line x1="80" y1="92" x2="80" y2="230" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="8 8"/>
        <circle cx="80" cy="134" r="7" fill="{pal["muted"]}"/>
        <circle cx="80" cy="172" r="8" fill="{pal["muted"]}"/>
        <!-- Weak leaning plant under constant drip -->
        <path d="M 80 296 Q 60 264 46 242" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.6" stroke-linecap="round"/>
        <ellipse cx="42" cy="240" rx="16" ry="8" transform="rotate(-24 42 240)" fill="{pal["muted"]}"/>
        <rect x="34" y="286" width="92" height="12" rx="4" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
      <!-- RIGHT: independent sturdy tree with deep roots & glowing crown -->
      <g transform="translate(600, 372)">
        {halo(0, -196, 108, pal["accent"], 0.42, 0.14)}
        <!-- Deep roots below ground -->
        <path d="M 0 0 Q -28 24 -64 34" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 0 0 Q 28 24 64 34" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 0 0 L 0 42" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Strong trunk -->
        <rect x="-14" y="-154" width="28" height="156" rx="8" fill="{pal["cream"]}"/>
        <!-- Balanced luminous canopy -->
        <circle cx="0" cy="-214" r="64" fill="{pal["accent"]}"/>
        <circle cx="-48" cy="-168" r="44" fill="{pal["accent_soft"]}"/>
        <circle cx="48" cy="-168" r="44" fill="{pal["accent_soft"]}"/>
        <circle cx="0" cy="-192" r="24" fill="{pal["cream"]}" opacity="0.35"/>
      </g>
    ''')


def _s203_06(pal: dict) -> str:
    """I lavori noiosi costruiscono patrimoni solidi: workshop/gears building silent golden pillars."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Faint magazine cover outline dimmed top-left -->
      <rect x="78" y="62" width="128" height="164" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.38"/>
      <line x1="100" y1="92" x2="184" y2="92" stroke="{pal["muted"]}" stroke-width="6" opacity="0.28"/>
      <!-- Industrial workshop & steady gears left -->
      <g transform="translate(106, 224)">
        <polygon points="0,48 56,12 112,48 168,12 224,48 224,148 0,148" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="28" y="76" width="44" height="72" rx="4" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        {gear(136, 98, 34, 24, 10, pal["accent"], pal["shadow"], pal["cream"])}
        {gear(184, 72, 22, 15, 8, pal["cream"], pal["shadow"])}
      </g>
      <!-- Rising steady cash-flow pillars right -->
      <rect x="386" y="294" width="54" height="78" rx="6" fill="{pal["accent_soft"]}"/>
      <rect x="458" y="250" width="54" height="122" rx="6" fill="{pal["accent_soft"]}"/>
      <rect x="530" y="204" width="54" height="168" rx="6" fill="{pal["accent"]}"/>
      <rect x="602" y="156" width="54" height="216" rx="6" fill="{pal["accent"]}"/>
      <rect x="674" y="106" width="54" height="266" rx="6" fill="{pal["cream"]}"/>
      {halo(701, 106, 54, pal["accent"], 0.45, 0.16)}
      {star4(701, 106, 18, pal["accent"])}
    ''')


def _s203_07(pal: dict) -> str:
    """Conta la parte che trattieni: leaking expanded bucket vs steady full reservoir."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Equal coin rain top both sides -->
      {"".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{pal["accent"]}" opacity="0.88"/>' for x, y in [(164, 74), (214, 98), (254, 68), (546, 74), (596, 98), (636, 68)])}
      <!-- LEFT: wide leaky bucket draining everything -->
      <g transform="translate(114, 154)">
        <polygon points="0,0 194,0 162,158 32,158" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="42" y="124" width="110" height="28" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
        <!-- Leaks shooting out bottom -->
        <line x1="78" y1="158" x2="62" y2="218" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="7 6"/>
        <line x1="116" y1="158" x2="132" y2="218" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="7 6"/>
      </g>
      <!-- RIGHT: compact sealed bucket overflowing into golden reserve -->
      <g transform="translate(506, 166)">
        {halo(90, 86, 114, pal["accent"], 0.36, 0.12)}
        <polygon points="10,0 170,0 152,196 28,196" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="28" y="34" width="124" height="156" rx="10" fill="{pal["accent"]}"/>
        <path d="M 164 34 Q 204 44 204 108 L 204 188" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
        <rect x="180" y="156" width="52" height="44" rx="6" fill="{pal["cream"]}"/>
      </g>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 204 — Morgan Housel (Same as Ever)
# ─────────────────────────────────────────────────────────────────────────────

def _s204_01(pal: dict) -> str:
    """Studia ciò che non cambia mai: deep timeless stone anchor vs swirling surface winds."""
    return wrap_svg(f'''
      <!-- Horizon ground line -->
      <rect x="0" y="218" width="800" height="232" fill="{pal["shadow"]}" opacity="0.65"/>
      <line x1="0" y1="218" x2="800" y2="218" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
      <!-- Swirling surface trends/gusts above -->
      <path d="M 64 114 Q 186 58 294 122 T 536 96 T 736 118" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="10 8" opacity="0.58"/>
      <path d="M 86 164 Q 212 128 342 174 T 640 152" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.45"/>
      <!-- Deep solid timeless anchor embedded underground -->
      {halo(400, 294, 128, pal["accent"], 0.42, 0.14)}
      <line x1="400" y1="86" x2="400" y2="338" stroke="{pal["cream"]}" stroke-width="16" stroke-linecap="round"/>
      <circle cx="400" cy="76" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="10"/>
      <line x1="336" y1="158" x2="464" y2="158" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
      <path d="M 278 272 A 126 126 0 0 0 522 272" fill="none" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
      <polygon points="278,248 256,288 298,284" fill="{pal["accent"]}"/>
      <polygon points="522,248 544,288 502,284" fill="{pal["accent"]}"/>
    ''')


def _s204_02(pal: dict) -> str:
    """La felicità nasce dallo spazio tra realtà e aspettative: calm tight gap vs soaring expectation bar."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: solid reality matching moderate expectation (warm golden space) -->
      <rect x="116" y="218" width="76" height="154" rx="8" fill="{pal["cream"]}"/>
      <rect x="218" y="186" width="76" height="186" rx="8" fill="{pal["accent_soft"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(206, 134, 46, pal["accent"], 0.45, 0.16)}
      {checkmark(206, 134, 20, pal["accent"], pal["cream"])}
      <!-- RIGHT: taller reality yet expectation bar shoots way higher -->
      <rect x="498" y="168" width="76" height="204" rx="8" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="600" y="62" width="76" height="310" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="10 7"/>
      <!-- Stress gap bracket between reality and expectations -->
      <line x1="588" y1="68" x2="588" y2="162" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="588,62 580,78 596,78" fill="{pal["accent"]}"/>
      <polygon points="588,168 580,152 596,152" fill="{pal["accent"]}"/>
      <circle cx="536" cy="116" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
    ''')


def _s204_03(pal: dict) -> str:
    """Il rischio vero è quello che nessuno prevede: umbrella prepared vs surprise bolt caught by reserve cushion."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Traveler with prepared umbrella left -->
      <g transform="translate(216, 108)">
        <path d="M -78 86 A 78 78 0 0 1 78 86 Z" fill="{pal["cream"]}" opacity="0.85"/>
        <line x1="0" y1="86" x2="0" y2="168" stroke="{pal["cream"]}" stroke-width="5"/>
        {figure(0, 118, pal["cream"], 0.72)}
      </g>
      <!-- Unexpected lightning bolt striking from clear sky center-right -->
      <polygon points="528,44 486,156 524,156 492,258 582,126 538,126" fill="{pal["accent"]}"/>
      <!-- Glowing elastic life-ring / cushion reserve saving the platform -->
      {halo(520, 314, 96, pal["accent"], 0.42, 0.14)}
      <rect x="382" y="286" width="276" height="44" rx="22" fill="{pal["accent"]}" fill-opacity="0.32" stroke="{pal["accent"]}" stroke-width="5"/>
      <rect x="418" y="298" width="204" height="20" rx="10" fill="{pal["cream"]}"/>
      <circle cx="446" cy="308" r="5" fill="{pal["accent"]}"/>
      <circle cx="520" cy="308" r="5" fill="{pal["accent"]}"/>
      <circle cx="594" cy="308" r="5" fill="{pal["accent"]}"/>
    ''')


def _s204_04(pal: dict) -> str:
    """Le cose grandi hanno bisogno di tempo lento: compounding exponential curve exploding at far right."""
    pts = []
    for i in range(28):
        t = i / 27.0
        x = 74 + t * 650
        y = 356 - (t ** 3.6) * 268
        pts.append(f"{x:.1f},{y:.1f}")
    poly = f'74,356 {" ".join(pts)} 724,356'
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle vertical decade ticks -->
      {"".join(f'<line x1="{x}" y1="68" x2="{x}" y2="372" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="4 7" opacity="0.16"/>' for x in range(150, 720, 96))}
      <!-- Filled compounding glow -->
      <polygon points="{poly}" fill="{pal["accent"]}" opacity="0.18"/>
      <!-- Curve -->
      <polyline points="{" ".join(pts)}" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Small milestone rings early, giant radiant peak late -->
      <circle cx="150" cy="355" r="7" fill="{pal["cream"]}"/>
      <circle cx="310" cy="348" r="8" fill="{pal["cream"]}"/>
      <circle cx="470" cy="316" r="11" fill="{pal["cream"]}"/>
      {halo(724, 88, 56, pal["accent"], 0.55, 0.22)}
      <circle cx="724" cy="88" r="16" fill="{pal["cream"]}"/>
      {star4(724, 88, 28, pal["accent"])}
    ''')


def _s204_05(pal: dict) -> str:
    """Una storia ben raccontata batte il grafico perfetto: dense scatter grid vs luminous story path."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: dense cold micro-chart matrix -->
      <g transform="translate(88, 92)" opacity="0.62">
        <rect x="0" y="0" width="234" height="234" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<line x1="20" y1="{y}" x2="214" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" opacity="0.4"/>' for y in range(34, 218, 28))}
        {"".join(f'<line x1="{x}" y1="20" x2="{x}" y2="214" stroke="{pal["muted"]}" stroke-width="1" opacity="0.4"/>' for x in range(38, 218, 32))}
        {"".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{pal["cream"]}" opacity="0.55"/>' for x, y in [(46, 178), (74, 154), (92, 168), (118, 122), (144, 146), (172, 96), (194, 114), (132, 82), (82, 108)])}
      </g>
      <!-- RIGHT: warm simple curving story path from home to sunrise -->
      <g transform="translate(442, 74)">
        {halo(222, 94, 86, pal["accent"], 0.42, 0.16)}
        <circle cx="222" cy="94" r="42" fill="{pal["accent"]}"/>
        <path d="M 38 256 C 122 256, 110 156, 206 138" fill="none" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <circle cx="38" cy="256" r="10" fill="{pal["accent"]}"/>
        <!-- Simple cozy family house silhouette -->
        <polygon points="8,242 38,214 68,242" fill="{pal["cream"]}"/>
        <rect x="16" y="242" width="44" height="38" fill="{pal["cream"]}"/>
        <rect x="30" y="258" width="16" height="22" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s204_06(pal: dict) -> str:
    """La crescita reale non sale mai in linea retta: straight dashed trend surrounded by wild jagged peaks."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Ideal smooth upward trend line -->
      <line x1="74" y1="336" x2="722" y2="88" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="10 8" opacity="0.52"/>
      <!-- Real volatile jagged market path weaving wildly around it -->
      <polyline points="74,336 126,282 164,344 232,232 276,296 346,184 398,274 468,142 522,226 594,108 648,176 722,88"
                fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Glowing dot at summit -->
      {halo(722, 88, 52, pal["accent"], 0.48, 0.18)}
      <circle cx="722" cy="88" r="14" fill="{pal["cream"]}"/>
      <!-- Subtle dip rings highlighting volatility is part of the ride -->
      <circle cx="164" cy="344" r="9" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="398" cy="274" r="9" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="522" cy="226" r="9" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
    ''')


def _s204_07(pal: dict) -> str:
    """Le piccole crepe contano prima che crolli il tetto: small controlled fires vs giant wildfire."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: tall healthy trees with small harmless embers clearing underbrush -->
      <g transform="translate(88, 0)">
        <rect x="44" y="132" width="18" height="236" rx="6" fill="{pal["cream"]}"/>
        <circle cx="53" cy="128" r="44" fill="{pal["accent_soft"]}"/>
        <rect x="176" y="106" width="20" height="262" rx="6" fill="{pal["cream"]}"/>
        <circle cx="186" cy="102" r="52" fill="{pal["accent_soft"]}"/>
        <!-- Tiny controlled amber brush flames -->
        <path d="M 102 368 Q 96 336 112 318 Q 124 336 122 368 Z" fill="{pal["accent"]}"/>
        <path d="M 134 368 Q 130 344 142 332 Q 152 344 150 368 Z" fill="{pal["accent"]}" opacity="0.8"/>
      </g>
      <!-- RIGHT: piled dry timber ignited by single lightning into giant blaze -->
      <g transform="translate(466, 0)">
        <polygon points="154,48 128,118 158,118 136,184 196,104 162,104" fill="{pal["cream"]}"/>
        {halo(134, 272, 114, pal["accent"], 0.45, 0.22)}
        <path d="M 38 368 C 18 264, 88 186, 134 156 C 182 192, 248 258, 228 368 Z" fill="{pal["accent"]}"/>
        <path d="M 78 368 C 68 300, 108 242, 134 218 C 164 246, 198 298, 188 368 Z" fill="{pal["cream"]}" opacity="0.82"/>
      </g>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 205 — Ryan Holiday (Ego Is the Enemy)
# ─────────────────────────────────────────────────────────────────────────────

def _s205_01(pal: dict) -> str:
    """Parla meno, costruisci di più: loud empty megaphone vs quiet solid pyramid."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: giant megaphone blasting empty arcs -->
      <g transform="translate(86, 152)" opacity="0.7">
        <polygon points="24,62 154,18 154,142 24,98" fill="{pal["muted"]}"/>
        <rect x="6" y="60" width="22" height="40" rx="4" fill="{pal["cream"]}"/>
        <rect x="44" y="102" width="18" height="48" rx="4" fill="{pal["cream"]}" transform="rotate(-14 53 126)"/>
        <path d="M 184 44 Q 214 80 184 116" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 212 24 Q 254 80 212 136" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: quiet luminous brick pyramid rising row by row -->
      <g transform="translate(466, 128)">
        {halo(134, 62, 68, pal["accent"], 0.42, 0.14)}
        <rect x="110" y="34" width="48" height="36" rx="4" fill="{pal["accent"]}"/>
        <rect x="78" y="76" width="52" height="36" rx="4" fill="{pal["cream"]}"/>
        <rect x="138" y="76" width="52" height="36" rx="4" fill="{pal["accent_soft"]}"/>
        <rect x="46" y="118" width="52" height="36" rx="4" fill="{pal["accent_soft"]}"/>
        <rect x="106" y="118" width="56" height="36" rx="4" fill="{pal["cream"]}"/>
        <rect x="170" y="118" width="52" height="36" rx="4" fill="{pal["accent"]}"/>
        <rect x="14" y="160" width="56" height="36" rx="4" fill="{pal["cream"]}"/>
        <rect x="78" y="160" width="52" height="36" rx="4" fill="{pal["accent"]}"/>
        <rect x="138" y="160" width="52" height="36" rx="4" fill="{pal["cream"]}"/>
        <rect x="198" y="160" width="56" height="36" rx="4" fill="{pal["accent_soft"]}"/>
        <rect x="0" y="202" width="268" height="40" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
    ''')


def _s205_02(pal: dict) -> str:
    """Resta sempre uno studente: plus/minus/equal cycle of 3 figures connected by learning ring."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Cyclical connecting ring -->
      <circle cx="400" cy="212" r="144" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8" opacity="0.58"/>
      <!-- Minus (student teaching) left -->
      {figure(208, 214, pal["muted"], 0.68)}
      <!-- Equal (peer sparring) bottom-center -->
      {halo(400, 214, 72, pal["accent"], 0.42, 0.14)}
      {figure(400, 174, pal["cream"], 0.9)}
      <!-- Plus (mentor above right) -->
      {figure(592, 134, pal["accent"], 1.05)}
      <!-- Upward/forward chevron indicators on ring -->
      <polygon points="300,118 320,104 316,128" fill="{pal["accent"]}"/>
      <polygon points="502,118 486,104 490,128" fill="{pal["accent"]}"/>
      <polygon points="400,362 384,348 416,348" fill="{pal["cream"]}" opacity="0.72"/>
    ''')


def _s205_03(pal: dict) -> str:
    """Lavora dietro le quinte senza rancore: front spotlight vs hidden golden gearmaster."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Spotlight cone on dim empty podium left -->
      <polygon points="154,32 232,32 288,372 100,372" fill="{pal["cream"]}" opacity="0.08"/>
      <rect x="148" y="256" width="92" height="116" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="194" cy="222" r="18" fill="{pal["muted"]}" opacity="0.6"/>
      <!-- Heavy theater curtain dividing front vs behind the scenes -->
      <path d="M 356 32 Q 384 160 356 372" fill="none" stroke="{pal["cream"]}" stroke-width="14" opacity="0.88"/>
      <!-- Behind the scenes: golden gearwork powering the stage -->
      {halo(560, 208, 128, pal["accent"], 0.42, 0.14)}
      {gear(502, 174, 72, 52, 14, pal["accent"], pal["shadow"], pal["cream"])}
      {gear(624, 242, 58, 42, 12, pal["cream"], pal["shadow"], pal["accent"])}
      {gear(628, 118, 38, 26, 8, pal["accent_soft"], pal["shadow"])}
      <!-- Subtle connecting drive rod reaching behind podium -->
      <line x1="242" y1="296" x2="462" y2="296" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="10 6"/>
    ''')


def _s205_04(pal: dict) -> str:
    """Basta il lavoro fatto bene: quiet desk manual sprouting luminous flight trajectory."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Quiet open desk manual left-bottom -->
      <g transform="translate(86, 256)">
        <rect x="0" y="64" width="236" height="16" rx="4" fill="{pal["cream"]}" opacity="0.85"/>
        <path d="M 24 64 L 24 14 Q 72 4 118 22 L 118 64 Z" fill="{pal["cream"]}"/>
        <path d="M 212 64 L 212 14 Q 164 4 118 22 L 118 64 Z" fill="{pal["accent_soft"]}"/>
        <line x1="42" y1="36" x2="98" y2="36" stroke="{pal["bg_dark"]}" stroke-width="3" opacity="0.45"/>
        <line x1="138" y1="36" x2="194" y2="36" stroke="{pal["bg_dark"]}" stroke-width="3" opacity="0.45"/>
      </g>
      <!-- Sweeping radiant flight arc soaring across canvas -->
      <path d="M 226 248 C 312 110, 496 240, 646 98" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="12 8" stroke-linecap="round"/>
      <!-- Sleek minimalist fighter/paper jet icon at crest -->
      {halo(662, 86, 56, pal["accent"], 0.45, 0.16)}
      <g transform="translate(658, 92) rotate(-26)">
        <polygon points="54,0 -34,-26 -18,0 -34,26" fill="{pal["cream"]}"/>
        <line x1="-18" y1="0" x2="48" y2="0" stroke="{pal["accent"]}" stroke-width="4"/>
      </g>
      {star4(420, 114, 14, pal["cream"])}
      {star4(528, 198, 10, pal["accent"])}
    ''')


def _s205_05(pal: dict) -> str:
    """Sii lucido nel successo: tall golden tower topped by isolated dark glass cage."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall golden achievement tower -->
      <rect x="316" y="186" width="168" height="190" rx="8" fill="{pal["accent"]}"/>
      <rect x="342" y="218" width="28" height="44" rx="3" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="386" y="218" width="28" height="44" rx="3" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="430" y="218" width="28" height="44" rx="3" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="342" y="286" width="28" height="44" rx="3" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="386" y="286" width="28" height="44" rx="3" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="430" y="286" width="28" height="44" rx="3" fill="{pal["shadow"]}" opacity="0.5"/>
      <!-- Isolated dark glass box crowning the top -->
      <rect x="292" y="54" width="216" height="126" rx="14" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <line x1="364" y1="54" x2="364" y2="180" stroke="{pal["muted"]}" stroke-width="3" opacity="0.48"/>
      <line x1="436" y1="54" x2="436" y2="180" stroke="{pal["muted"]}" stroke-width="3" opacity="0.48"/>
      {figure(400, 96, pal["muted"], 0.45)}
      <!-- Broken outer connection bridges falling away left and right -->
      <line x1="118" y1="138" x2="246" y2="164" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="10 8"/>
      <line x1="554" y1="164" x2="682" y2="138" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="10 8"/>
    ''')


def _s205_06(pal: dict) -> str:
    """Usa la sconfitta come tempo vivo: prison bars transforming smoothly into library book spines."""
    bars = "".join(
        f'<rect x="{x}" y="68" width="16" height="304" rx="3" fill="{pal["muted"]}" opacity="0.72"/>'
        for x in [92, 148, 204, 260]
    )
    books = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{col}"/>'
        for x, y, w, h, col in [
            (374, 198, 28, 174, pal["cream"]),
            (408, 162, 34, 210, pal["accent"]),
            (448, 184, 26, 188, pal["accent_soft"]),
            (480, 142, 38, 230, pal["cream"]),
            (524, 176, 30, 196, pal["accent"]),
            (560, 152, 36, 220, pal["accent_soft"]),
        ]
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: dim prison bars -->
      <rect x="64" y="68" width="236" height="16" fill="{pal["muted"]}" opacity="0.5"/>
      {bars}
      <!-- Center arrow transition -->
      <line x1="302" y1="220" x2="352" y2="220" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="362,220 342,208 342,232" fill="{pal["accent"]}"/>
      <!-- Right: glowing books rising into warm light arc -->
      {halo(662, 148, 108, pal["accent"], 0.42, 0.16)}
      {books}
      <!-- Open luminous doorway arch far right -->
      <path d="M 624 372 L 624 148 A 56 56 0 0 1 736 148 L 736 372 Z" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      {star4(680, 152, 22, pal["accent"])}
    ''')


def _s205_07(pal: dict) -> str:
    """Tieni la tua misura personale: calm centered figure on laurel circle beside hoop vs blurred scoreboard."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Blurred background scoreboard top-left -->
      <g opacity="0.32">
        <rect x="78" y="62" width="184" height="84" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="102" y="88" width="54" height="32" rx="4" fill="{pal["muted"]}"/>
        <rect x="184" y="88" width="54" height="32" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Basketball hoop right -->
      <g transform="translate(556, 98)">
        <rect x="0" y="0" width="152" height="106" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="44" y="36" width="64" height="46" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="42" y1="84" x2="110" y2="84" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <line x1="48" y1="88" x2="62" y2="140" stroke="{pal["cream"]}" stroke-width="2" opacity="0.7"/>
        <line x1="104" y1="88" x2="90" y2="140" stroke="{pal["cream"]}" stroke-width="2" opacity="0.7"/>
        <line x1="76" y1="88" x2="76" y2="140" stroke="{pal["cream"]}" stroke-width="2" opacity="0.7"/>
      </g>
      <!-- Centered serene figure standing inside radiant inner measure ring -->
      {halo(376, 224, 132, pal["accent"], 0.48, 0.14)}
      <line x1="376" y1="54" x2="376" y2="372" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 8" opacity="0.35"/>
      {figure(376, 152, pal["cream"], 0.96)}
      <circle cx="376" cy="224" r="24" fill="{pal["accent"]}" opacity="0.88"/>
      {checkmark(376, 224, 18, pal["accent"], pal["cream"])}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 206 — Robert Greene (Mastery)
# ─────────────────────────────────────────────────────────────────────────────

def _s206_01(pal: dict) -> str:
    """Torna alla tua inclinazione originaria: luminous pocket compass & magnetic field lines."""
    return wrap_svg(f'''
      <!-- Concentric magnetic field waves -->
      <ellipse cx="400" cy="234" rx="284" ry="134" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="8 8" opacity="0.28"/>
      <ellipse cx="400" cy="234" rx="212" ry="164" fill="none" stroke="{pal["cream"]}" stroke-width="1.6" stroke-dasharray="6 9" opacity="0.22"/>
      {halo(400, 234, 146, pal["accent"], 0.44, 0.14)}
      <!-- Top brass ring of pocket compass -->
      <circle cx="400" cy="72" r="20" fill="none" stroke="{pal["cream"]}" stroke-width="7"/>
      <!-- Compass casing -->
      <circle cx="400" cy="234" r="126" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="7"/>
      <circle cx="400" cy="234" r="106" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.6"/>
      <!-- Cardinal tick marks -->
      {"".join(
          f'<line x1="{400 + 90 * math.cos(math.radians(a)):.1f}" y1="{234 + 90 * math.sin(math.radians(a)):.1f}" '
          f'x2="{400 + 106 * math.cos(math.radians(a)):.1f}" y2="{234 + 106 * math.sin(math.radians(a)):.1f}" '
          f'stroke="{pal["cream"]}" stroke-width="{5 if a % 90 == 0 else 2.2}" stroke-linecap="round"/>'
          for a in range(0, 360, 30)
      )}
      <!-- Radiant needle angled toward discovery -->
      <g transform="translate(400, 234) rotate(36)">
        <polygon points="0,-88 18,0 -18,0" fill="{pal["accent"]}"/>
        <polygon points="0,88 18,0 -18,0" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      </g>
      {star4(584, 108, 18, pal["accent"])}
      {star4(212, 134, 14, pal["cream"])}
    ''')


def _s206_02(pal: dict) -> str:
    """Scegli l'apprendimento prima dei soldi: sailing ship Beagle crossing waves toward discovery island."""
    return wrap_svg(f'''
      <!-- Sky halo & ammonite/fossil spiral emblem -->
      {halo(612, 132, 92, pal["accent"], 0.42, 0.14)}
      <path d="M 612 132 m -42 0 a 42 42 0 1 1 84 0 a 32 32 0 1 1 -64 0 a 22 22 0 1 1 44 0 a 12 12 0 1 1 -24 0"
            fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Distant island silhouette -->
      <path d="M 488 286 Q 554 224 624 256 Q 684 232 754 286 Z" fill="{pal["muted"]}" opacity="0.55"/>
      <!-- Layered rolling sea -->
      <path d="M 0 284 Q 140 256 280 288 T 560 282 T 800 286 L 800 450 L 0 450 Z" fill="{pal["shadow"]}"/>
      <path d="M 0 328 Q 160 302 320 332 T 640 324 T 800 330 L 800 450 L 0 450 Z" fill="{pal["bg_dark"]}" opacity="0.65"/>
      <!-- Stylized exploration ship -->
      <g transform="translate(262, 246)">
        <path d="M -112 10 L 112 10 L 78 52 L -84 52 Z" fill="{pal["cream"]}"/>
        <line x1="-24" y1="10" x2="-24" y2="-136" stroke="{pal["cream"]}" stroke-width="6"/>
        <line x1="36" y1="10" x2="36" y2="-104" stroke="{pal["cream"]}" stroke-width="5"/>
        <polygon points="-20,-128 32,-18 -20,-18" fill="{pal["accent"]}"/>
        <polygon points="40,-96 92,-12 40,-12" fill="{pal["cream"]}" opacity="0.9"/>
        <polygon points="-30,-96 -86,-18 -30,-18" fill="{pal["accent_soft"]}"/>
      </g>
    ''')


def _s206_03(pal: dict) -> str:
    """Sopporta la noia delle basi: pigment mortar grinding transitioning to luminous fresco arch."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: artisan pigment bowls & mortar -->
      <g transform="translate(96, 224)">
        <path d="M 0 88 A 74 62 0 0 0 148 88 Z" fill="{pal["cream"]}"/>
        <rect x="64" y="6" width="20" height="92" rx="8" fill="{pal["accent"]}" transform="rotate(28 74 52)"/>
        <circle cx="176" cy="128" r="24" fill="{pal["accent"]}"/>
        <circle cx="234" cy="128" r="20" fill="{pal["accent_soft"]}"/>
        <circle cx="282" cy="128" r="16" fill="{pal["cream"]}"/>
      </g>
      <!-- Dotted craft progression arc -->
      <path d="M 248 214 Q 368 122 462 198" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <polygon points="472,206 452,204 464,186" fill="{pal["accent"]}"/>
      <!-- Right: arched Renaissance fresco canvas glowing -->
      {halo(604, 212, 134, pal["accent"], 0.4, 0.14)}
      <path d="M 488 372 L 488 186 A 116 116 0 0 1 720 186 L 720 372 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="6"/>
      <circle cx="604" cy="186" r="56" fill="{pal["accent"]}"/>
      <path d="M 526 372 Q 560 256 604 256 Q 648 256 682 372 Z" fill="{pal["cream"]}" opacity="0.9"/>
      {star4(604, 186, 28, pal["cream"])}
    ''')


def _s206_04(pal: dict) -> str:
    """Impara da un mentore con umiltà: apprentice handing bound glowing notebook up to mentor."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle stair risers elevating mentor -->
      <rect x="438" y="328" width="286" height="44" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="492" y="286" width="232" height="42" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Apprentice left -->
      {figure(236, 198, pal["cream"], 0.85)}
      <!-- Mentor elevated right -->
      {figure(568, 128, pal["accent"], 0.96)}
      <!-- Glowing bound notebook passed between them -->
      {halo(400, 214, 62, pal["accent"], 0.45, 0.16)}
      <g transform="translate(362, 178) rotate(-10)">
        <rect x="0" y="0" width="76" height="62" rx="6" fill="{pal["cream"]}"/>
        <rect x="0" y="0" width="14" height="62" rx="4" fill="{pal["accent"]}"/>
        <line x1="24" y1="20" x2="62" y2="20" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.5"/>
        <line x1="24" y1="34" x2="54" y2="34" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.5"/>
      </g>
      <!-- Arcing magnetic/knowledge sparks above -->
      <path d="M 284 128 Q 400 44 522 106" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="8 7"/>
      {star4(400, 74, 16, pal["cream"])}
    ''')


def _s206_05(pal: dict) -> str:
    """Leggi le persone con intelligenza sociale: two rounded pieces interlocking cleanly around shared star."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Faint jagged clash replaced at bottom -->
      <polyline points="322,344 352,324 382,348 418,324 448,348 478,324" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.38"/>
      <!-- Left interlocking rounded figure/piece -->
      <g transform="translate(154, 118)">
        <rect x="0" y="0" width="212" height="174" rx="28" fill="{pal["cream"]}"/>
        <circle cx="212" cy="87" r="42" fill="{pal["cream"]}"/>
        <circle cx="94" cy="87" r="34" fill="{pal["shadow"]}" opacity="0.16"/>
      </g>
      <!-- Right interlocking piece -->
      <g transform="translate(434, 118)">
        <rect x="0" y="0" width="212" height="174" rx="28" fill="{pal["accent"]}"/>
        <circle cx="0" cy="87" r="42" fill="{pal["bg_dark"]}"/>
      </g>
      <!-- Shared glowing bridge star locking right inside the joint -->
      {halo(400, 205, 68, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="205" r="28" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      {star4(400, 205, 16, pal["cream"])}
    ''')


def _s206_06(pal: dict) -> str:
    """Collega idee di mondi diversi: Leonardo notebook quadrants wired into central golden star."""
    return wrap_svg(f'''
      <!-- Open notebook spread frame -->
      <rect x="78" y="48" width="644" height="354" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="400" y1="48" x2="400" y2="402" stroke="{pal["cream"]}" stroke-width="3" opacity="0.32"/>
      <!-- Connecting cross-disciplinary golden arcs -->
      <line x1="238" y1="138" x2="562" y2="306" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.72"/>
      <line x1="562" y1="138" x2="238" y2="306" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.72"/>
      <!-- Q1: Bird wing (top-left) -->
      <g transform="translate(154, 92)">
        <path d="M 10 86 Q 48 16 146 14 Q 112 64 10 86 Z" fill="{pal["cream"]}"/>
        <line x1="28" y1="74" x2="104" y2="36" stroke="{pal["shadow"]}" stroke-width="2.5"/>
      </g>
      <!-- Q2: Water vortex spiral (top-right) -->
      <g transform="translate(562, 138)">
        <path d="M 0 0 m -48 0 a 48 48 0 1 1 96 0 a 34 34 0 1 1 -68 0 a 20 20 0 1 1 40 0"
              fill="none" stroke="{pal["accent_soft"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Q3: Mechanical gear (bottom-left) -->
      {gear(238, 306, 54, 38, 12, pal["accent"], pal["shadow"], pal["cream"])}
      <!-- Q4: Vitruvian proportion circle (bottom-right) -->
      <g transform="translate(562, 306)">
        <circle cx="0" cy="0" r="52" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-36" y="-36" width="72" height="72" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2.5"/>
        <circle cx="0" cy="-16" r="10" fill="{pal["cream"]}"/>
        <line x1="-30" y1="0" x2="30" y2="0" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="0" y1="-6" x2="0" y2="32" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- Center synthesis star -->
      {halo(400, 224, 52, pal["accent"], 0.55, 0.22)}
      {star4(400, 224, 26, pal["accent"])}
    ''')


def _s206_07(pal: dict) -> str:
    """Un giorno tutto scorre senza sforzo: curved piano keys under effortless flowing ribbons."""
    keys = "".join(
        f'<rect x="{84 + i * 45}" y="274" width="40" height="108" rx="4" fill="{pal["cream"]}"/>'
        for i in range(14)
    )
    sharps = "".join(
        f'<rect x="{111 + i * 45}" y="274" width="26" height="62" rx="4" fill="{pal["shadow"]}"/>'
        for i in [0, 1, 3, 4, 5, 7, 8, 10, 11, 12]
    )
    return wrap_svg(f'''
      <!-- Graceful flowing mastery wave ribbons -->
      {halo(400, 148, 142, pal["accent"], 0.36, 0.12)}
      <path d="M 64 196 C 194 74, 312 222, 434 114 C 546 18, 636 164, 738 88"
            fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 64 224 C 214 118, 344 246, 466 154 C 566 78, 646 196, 738 128"
            fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
      {star4(434, 114, 18, pal["cream"])}
      {star4(234, 134, 12, pal["accent"])}
      <!-- Crisp piano keys lower third -->
      {keys}
      {sharps}
      <rect x="64" y="262" width="672" height="16" rx="4" fill="{pal["accent"]}"/>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 207 — Anthony Robbins (Unlimited Power)
# ─────────────────────────────────────────────────────────────────────────────

def _s207_01(pal: dict) -> str:
    """Cambia il corpo per cambiare lo stato: slumped posture under cloud vs tall energized posture."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: slumped hunched silhouette under dim heavy cloud -->
      <g opacity="0.65">
        <ellipse cx="200" cy="108" rx="74" ry="26" fill="{pal["muted"]}"/>
        <circle cx="222" cy="192" r="22" fill="{pal["muted"]}"/>
        <path d="M 164 368 Q 148 258 216 218 Q 238 236 226 300 L 214 368 Z" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: upright energized figure with radiating rising aura chevrons -->
      {halo(600, 178, 128, pal["accent"], 0.45, 0.16)}
      <polyline points="544,124 600,84 656,124" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="562,92 600,62 638,92" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.7"/>
      {figure(600, 152, pal["cream"], 1.0)}
    ''')


def _s207_02(pal: dict) -> str:
    """Fai domande migliori alla tua mente: tangled loop maze vs key unlocking 3 golden paths."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: dead-end spiral loop trapping muted dot -->
      <g transform="translate(200, 214)" opacity="0.65">
        <path d="M 0 0 m -84 0 a 84 84 0 1 1 168 0 a 62 62 0 1 1 -124 0 a 40 40 0 1 1 80 0"
              fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="-12" cy="0" r="14" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: golden key unlocking 3 clear rising pathways -->
      {halo(494, 214, 52, pal["accent"], 0.48, 0.18)}
      <circle cx="494" cy="214" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="8"/>
      <line x1="518" y1="214" x2="564" y2="214" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- 3 ascending action arrows -->
      <path d="M 564 214 Q 624 144 686 114" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 564 214 L 692 214" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 564 214 Q 624 284 686 314" fill="none" stroke="{pal["accent_soft"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="696" cy="112" r="12" fill="{pal["accent"]}"/>
      <circle cx="702" cy="214" r="12" fill="{pal["cream"]}"/>
      <circle cx="696" cy="316" r="12" fill="{pal["accent_soft"]}"/>
    ''')


def _s207_03(pal: dict) -> str:
    """Studia chi ottiene già quel risultato: mentor projecting dashed blueprint onto modeling apprentice."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Elevated master platform right -->
      <rect x="466" y="254" width="246" height="118" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(590, 128, 72, pal["accent"], 0.45, 0.16)}
      {figure(590, 106, pal["accent"], 0.8)}
      <!-- Dashed projection blueprint beams -->
      <line x1="528" y1="118" x2="262" y2="184" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="7 7" opacity="0.58"/>
      <line x1="528" y1="194" x2="262" y2="274" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="7 7" opacity="0.72"/>
      <!-- Modeling apprentice left stepping up -->
      {figure(208, 178, pal["cream"], 0.92)}
      <!-- Ascending stepping blocks toward master -->
      <rect x="294" y="336" width="52" height="36" rx="4" fill="{pal["accent_soft"]}"/>
      <rect x="354" y="306" width="52" height="66" rx="4" fill="{pal["accent_soft"]}"/>
      <rect x="414" y="278" width="52" height="94" rx="4" fill="{pal["accent"]}"/>
    ''')


def _s207_04(pal: dict) -> str:
    """Scegli parole che non ti schiacciano: heavy crushing block vs 3 manageable stepping tiles."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: crushing dark boulder pressing down flat speech shape -->
      <g transform="translate(106, 94)" opacity="0.78">
        <rect x="0" y="0" width="194" height="148" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <polygon points="84,186 110,186 97,214" fill="{pal["muted"]}"/>
        <rect x="18" y="222" width="158" height="22" rx="11" fill="{pal["muted"]}"/>
        <line x1="97" y1="156" x2="97" y2="178" stroke="{pal["muted"]}" stroke-width="6"/>
      </g>
      <!-- RIGHT: same volume split into 3 clean luminous manageable steps -->
      <g transform="translate(466, 134)">
        {halo(134, 96, 114, pal["accent"], 0.36, 0.12)}
        <rect x="0" y="168" width="76" height="70" rx="10" fill="{pal["cream"]}"/>
        <rect x="94" y="114" width="76" height="124" rx="10" fill="{pal["accent_soft"]}"/>
        <rect x="188" y="60" width="76" height="178" rx="10" fill="{pal["accent"]}"/>
        <path d="M 38 148 L 226 36" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="7 7" stroke-linecap="round"/>
        <polygon points="236,30 216,30 226,48" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s207_05(pal: dict) -> str:
    """Crea sintonia partendo dal ritmo dell'altro: fast jagged spikes tuning into calm flowing wave."""
    pts = []
    for i in range(110):
        t = i / 109.0
        x = 64 + t * 672
        amp = 96 * (1 - t * 0.62)
        freq = 36 * (1 - t * 0.72)
        y = 225 + math.sin(t * freq) * amp
        pts.append(f"{x:.1f},{y:.1f}")
    return wrap_svg(f'''
      <line x1="40" y1="225" x2="760" y2="225" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.22"/>
      {halo(646, 225, 92, pal["accent"], 0.36, 0.12)}
      <!-- Matching secondary harmonic curve -->
      <path d="M 64 225 C 240 225, 420 225, 736 225" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.2"/>
      <polyline points="{" ".join(pts)}" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Anchor points marking paced entry -> calm lead -->
      <circle cx="96" cy="225" r="10" fill="{pal["cream"]}"/>
      <circle cx="384" cy="225" r="10" fill="{pal["accent_soft"]}"/>
      <circle cx="716" cy="225" r="12" fill="{pal["cream"]}"/>
    ''')


def _s207_06(pal: dict) -> str:
    """Trasforma un obiettivo vago in passi misurabili: foggy cloud vs warm lamp, open book & daily check dots."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: misty vague floating cloud -->
      <g transform="translate(102, 148)" opacity="0.52">
        <circle cx="64" cy="64" r="44" fill="{pal["muted"]}"/>
        <circle cx="122" cy="48" r="56" fill="{pal["muted"]}"/>
        <circle cx="178" cy="64" r="40" fill="{pal["muted"]}"/>
        <rect x="64" y="64" width="114" height="44" fill="{pal["muted"]}"/>
        <line x1="68" y1="138" x2="174" y2="138" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="8 8"/>
      </g>
      <!-- RIGHT: warm bedside lamp cone illuminating open book & daily habit checkmarks -->
      <polygon points="596,104 684,104 726,286 476,286" fill="{pal["accent"]}" opacity="0.16"/>
      <rect x="580" y="68" width="112" height="36" rx="8" fill="{pal["accent"]}"/>
      <line x1="636" y1="104" x2="636" y2="286" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Open book -->
      <path d="M 484 286 L 484 242 Q 526 232 568 248 L 568 286 Z" fill="{pal["cream"]}"/>
      <path d="M 652 286 L 652 242 Q 610 232 568 248 L 568 286 Z" fill="{pal["accent_soft"]}"/>
      <!-- Row of daily checkmark dots below -->
      {"".join(checkmark(496 + i * 44, 332, 14, pal["accent"] if i < 4 else pal["shadow"], pal["cream"]) for i in range(5))}
    ''')


def _s207_07(pal: dict) -> str:
    """Correggi la rotta in base ai risultati: stacked dead emails pivoting around dial to bullseye."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: downward arc of identical dim envelopes -->
      <g opacity="0.62">
        <rect x="86" y="136" width="66" height="44" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="86,138 119,162 152,138" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="148" y="186" width="66" height="44" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="148,188 181,212 214,188" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="210" y="236" width="66" height="44" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Center: glowing pivot feedback dial -->
      {halo(384, 248, 72, pal["accent"], 0.45, 0.16)}
      <path d="M 332 248 A 52 52 0 1 1 384 300" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="384,300 402,284 404,312" fill="{pal["accent"]}"/>
      <!-- Right: crisp rising trajectory hitting target bullseye -->
      <line x1="428" y1="222" x2="628" y2="148" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="648" cy="142" r="64" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
      <circle cx="648" cy="142" r="40" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <circle cx="648" cy="142" r="18" fill="{pal["accent"]}"/>
      {star4(648, 142, 10, pal["cream"])}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 208 — Jordan B. Peterson (12 Rules for Life)
# ─────────────────────────────────────────────────────────────────────────────

def _s208_01(pal: dict) -> str:
    """Stai dritto con le spalle indietro: curled dim shell left vs proud upright lobster silhouette right."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: small curled dim shell -->
      <g transform="translate(200, 268)" opacity="0.58">
        <path d="M -52 24 Q 0 -36 52 24 L 38 66 L -38 66 Z" fill="{pal["muted"]}"/>
        <circle cx="-46" cy="48" r="16" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: proud upright stylized lobster silhouette with golden vertical axis -->
      {halo(600, 212, 128, pal["accent"], 0.42, 0.14)}
      <line x1="600" y1="62" x2="600" y2="372" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 8" opacity="0.32"/>
      <g transform="translate(600, 224)">
        <!-- Central segmented upright body -->
        <ellipse cx="0" cy="-38" rx="34" ry="52" fill="{pal["accent"]}"/>
        <rect x="-26" y="14" width="52" height="22" rx="10" fill="{pal["accent_soft"]}"/>
        <rect x="-22" y="42" width="44" height="20" rx="9" fill="{pal["accent"]}"/>
        <polygon points="-18,68 18,68 38,108 0,94 -38,108" fill="{pal["cream"]}"/>
        <!-- Raised symmetrical claws -->
        <path d="M -28 -52 Q -84 -74 -92 -128" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <circle cx="-96" cy="-136" r="24" fill="{pal["accent"]}"/>
        <polygon points="-96,-136 -74,-166 -92,-162" fill="{pal["bg_dark"]}"/>
        <path d="M 28 -52 Q 84 -74 92 -128" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <circle cx="96" cy="-136" r="24" fill="{pal["accent"]}"/>
        <polygon points="96,-136 74,-166 92,-162" fill="{pal["bg_dark"]}"/>
      </g>
    ''')


def _s208_02(pal: dict) -> str:
    """Confrontati con te stesso di ieri: distant skyscraper dimmed vs personal staircase rising."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Distant unreachable ladder tower far right background -->
      <g opacity="0.22">
        <rect x="614" y="44" width="110" height="328" rx="8" fill="{pal["muted"]}"/>
        {"".join(f'<line x1="636" y1="{y}" x2="702" y2="{y}" stroke="{pal["bg_dark"]}" stroke-width="6"/>' for y in range(74, 356, 38))}
      </g>
      <!-- Foreground clean personal staircase comparing yesterday vs today -->
      <rect x="116" y="316" width="108" height="56" rx="6" fill="{pal["muted"]}" opacity="0.65"/>
      <rect x="224" y="256" width="108" height="116" rx="6" fill="{pal["accent_soft"]}"/>
      <rect x="332" y="196" width="108" height="176" rx="6" fill="{pal["accent"]}"/>
      <!-- Past self muted -->
      {figure(170, 212, pal["muted"], 0.56)}
      <!-- Present self glowing -->
      {halo(386, 118, 62, pal["accent"], 0.48, 0.16)}
      {figure(386, 98, pal["cream"], 0.62)}
      <!-- Crisp upward personal trajectory arrow -->
      <path d="M 192 184 Q 274 114 344 96" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 7" stroke-linecap="round"/>
      <polygon points="354,94 334,88 338,108" fill="{pal["accent"]}"/>
    ''')


def _s208_03(pal: dict) -> str:
    """Scegli amici che vogliono il tuo bene: anchor drag left vs supportive upward hands & sun halo."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Central growing figure/sapling -->
      {halo(400, 148, 96, pal["accent"], 0.45, 0.16)}
      {figure(400, 142, pal["cream"], 0.94)}
      <!-- Left: muted pulling anchor arrow dragging downward -->
      <g opacity="0.62">
        <line x1="176" y1="224" x2="322" y2="264" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
        <polygon points="164,220 186,210 182,238" fill="{pal["muted"]}"/>
        <circle cx="154" cy="276" r="22" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
      </g>
      <!-- Right: warm supportive figures/arcs lifting upward toward golden sun -->
      <line x1="478" y1="246" x2="612" y2="176" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="624,170 600,168 610,192" fill="{pal["accent"]}"/>
      {figure(622, 232, pal["accent"], 0.68)}
      {star4(648, 128, 22, pal["accent"])}
    ''')


def _s208_04(pal: dict) -> str:
    """Metti ordine nella tua stanza: chaotic tilted blocks left vs calm symmetrical aligned room right."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: messy tilted blocks, scattered dishes, crooked frame -->
      <g transform="translate(88, 92)" opacity="0.68">
        <rect x="44" y="14" width="112" height="72" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="4" transform="rotate(-14 100 50)"/>
        <rect x="18" y="206" width="96" height="58" rx="6" fill="{pal["muted"]}" transform="rotate(11 66 235)"/>
        <rect x="134" y="178" width="84" height="44" rx="6" fill="{pal["muted"]}" transform="rotate(-18 176 200)"/>
        <rect x="92" y="242" width="118" height="28" rx="6" fill="{pal["cream"]}" opacity="0.45" transform="rotate(-6 151 256)"/>
        <circle cx="52" cy="148" r="18" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: serene symmetrical tidy room & glowing lamp -->
      <g transform="translate(468, 92)">
        {halo(132, 82, 86, pal["accent"], 0.36, 0.12)}
        <rect x="74" y="10" width="116" height="74" rx="6" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="132" cy="47" r="16" fill="{pal["accent"]}"/>
        <!-- Tidy bed / desk shelf -->
        <rect x="0" y="176" width="264" height="96" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="22" y="198" width="66" height="32" rx="6" fill="{pal["cream"]}"/>
        <rect x="108" y="198" width="134" height="52" rx="6" fill="{pal["accent"]}"/>
        {checkmark(238, 38, 18, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s208_05(pal: dict) -> str:
    """Insegui ciò che ha senso, non ciò che conviene: crumbling shortcut vs sturdy stone arch to peak."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: fragile cracked shortcut plank dropping into dark void -->
      <g opacity="0.68">
        <line x1="86" y1="262" x2="216" y2="278" stroke="{pal["muted"]}" stroke-width="10" stroke-linecap="round"/>
        <line x1="252" y1="296" x2="348" y2="338" stroke="{pal["muted"]}" stroke-width="10" stroke-dasharray="12 10" stroke-linecap="round"/>
        <rect x="224" y="346" width="18" height="18" rx="3" fill="{pal["muted"]}" transform="rotate(24 233 355)"/>
      </g>
      <!-- Right: sturdy luminous stone arch bridge ascending to golden peak star -->
      <path d="M 392 372 A 164 164 0 0 1 720 372" fill="none" stroke="{pal["cream"]}" stroke-width="16"/>
      <path d="M 426 372 A 130 130 0 0 1 686 372" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="10 8"/>
      <!-- Glowing summit beacon star -->
      {halo(556, 128, 76, pal["accent"], 0.48, 0.18)}
      <line x1="556" y1="158" x2="556" y2="208" stroke="{pal["cream"]}" stroke-width="4"/>
      {star4(556, 128, 28, pal["accent"])}
    ''')


def _s208_06(pal: dict) -> str:
    """Ascolta pensando di non sapere ancora tutto: Venn diagram sound waves illuminating center insight."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Two facing minimalist figures -->
      {figure(148, 178, pal["cream"], 0.88)}
      {figure(652, 178, pal["accent"], 0.88)}
      <!-- Translucent intersecting Venn listening circles -->
      <circle cx="348" cy="212" r="118" fill="{pal["cream"]}" fill-opacity="0.14" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="452" cy="212" r="118" fill="{pal["accent"]}" fill-opacity="0.16" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Illuminated shared understanding lens center -->
      {halo(400, 212, 54, pal["accent"], 0.55, 0.22)}
      {star4(400, 212, 24, pal["cream"])}
    ''')


def _s208_07(pal: dict) -> str:
    """Accarezza un gatto quando lo incontri per strada: warm doorway sunbeam illuminating calm sitting cat."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Dark calm evening street backdrop doorway frame -->
      <rect x="284" y="62" width="232" height="310" rx="12" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Warm diagonal sunlight beam landing softly on sidewalk -->
      <polygon points="104,34 268,34 596,372 324,372" fill="{pal["accent"]}" opacity="0.18"/>
      <!-- Steaming quiet coffee cup beside cat -->
      <g transform="translate(572, 326)">
        <rect x="0" y="14" width="38" height="32" rx="4" fill="{pal["cream"]}"/>
        <path d="M 38 20 Q 52 20 52 30 Q 52 40 38 40" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <path d="M 14 4 Q 10 -8 18 -16" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Graceful sitting cat silhouette illuminated in warm golden glow -->
      {halo(432, 294, 96, pal["accent"], 0.45, 0.16)}
      <g transform="translate(432, 372)">
        <!-- Curled tail -->
        <path d="M 28 -12 Q 74 -12 72 -52 Q 70 -76 48 -72" fill="none" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <!-- Body -->
        <ellipse cx="0" cy="-46" rx="34" ry="48" fill="{pal["cream"]}"/>
        <!-- Head & pointed ears -->
        <circle cx="-4" cy="-106" r="26" fill="{pal["cream"]}"/>
        <polygon points="-24,-120 -26,-152 -2,-128" fill="{pal["cream"]}"/>
        <polygon points="16,-120 18,-152 -6,-128" fill="{pal["cream"]}"/>
        <!-- Calm closed happy eyes -->
        <path d="M -16 -106 Q -11 -112 -6 -106" fill="none" stroke="{pal["bg_dark"]}" stroke-width="3" stroke-linecap="round"/>
        <path d="M 0 -106 Q 5 -112 10 -106" fill="none" stroke="{pal["bg_dark"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Gentle hand reaching softly into the sunbeam -->
      <path d="M 196 196 Q 274 226 364 246" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <circle cx="372" cy="248" r="10" fill="{pal["cream"]}"/>
    ''')


SCENES_BY_BOOK = {
    202: [_s202_01, _s202_02, _s202_03, _s202_04, _s202_05, _s202_06, _s202_07],
    203: [_s203_01, _s203_02, _s203_03, _s203_04, _s203_05, _s203_06, _s203_07],
    204: [_s204_01, _s204_02, _s204_03, _s204_04, _s204_05, _s204_06, _s204_07],
    205: [_s205_01, _s205_02, _s205_03, _s205_04, _s205_05, _s205_06, _s205_07],
    206: [_s206_01, _s206_02, _s206_03, _s206_04, _s206_05, _s206_06, _s206_07],
    207: [_s207_01, _s207_02, _s207_03, _s207_04, _s207_05, _s207_06, _s207_07],
    208: [_s208_01, _s208_02, _s208_03, _s208_04, _s208_05, _s208_06, _s208_07],
}
