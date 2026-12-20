"""Editorial 16:9 SVG story scenes for Senda batch 4 (books 17, 27, 36, 46, 57)."""

import math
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
# BOOK 17 — Dare e avere (Adam Grant) — 9 scenes
# ---------------------------------------------------------------------------

def _s017_01(pal: dict) -> str:
    """Three styles: matcher (even exchange), taker (pulls merit up), giver (shares slides)."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle vertical column dividers -->
      <line x1="274" y1="62" x2="274" y2="360" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="4 7" opacity="0.2"/>
      <line x1="526" y1="62" x2="526" y2="360" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="4 7" opacity="0.2"/>

      <!-- Left: Matcher (equal reciprocal arrows) -->
      <rect x="76" y="330" width="166" height="42" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      {figure(120, 198, pal["muted"], 0.62)}
      {figure(198, 198, pal["muted"], 0.62)}
      <line x1="118" y1="138" x2="194" y2="138" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="204,138 188,129 188,147" fill="{pal["cream"]}"/>
      <line x1="200" y1="158" x2="124" y2="158" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="114,158 130,149 130,167" fill="{pal["soft"]}"/>

      <!-- Center: Taker (elevated crown pedestal, pulling blocks toward self) -->
      <rect x="316" y="294" width="168" height="78" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      {figure(400, 162, pal["soft"], 0.66)}
      <polygon points="376,128 382,102 394,116 400,94 406,116 418,102 424,128" fill="{pal["muted"]}"/>
      <!-- Inward grabbing arrows -->
      <line x1="322" y1="226" x2="356" y2="212" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="364,208 348,205 354,221" fill="{pal["muted"]}"/>
      <line x1="478" y1="226" x2="444" y2="212" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="436,208 452,205 446,221" fill="{pal["muted"]}"/>

      <!-- Right: Giver (radiant halo, helping teammate with slide deck) -->
      {halo(640, 210, 118, pal["accent"], 0.42, 0.14)}
      <rect x="556" y="330" width="168" height="42" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2"/>
      {figure(598, 198, pal["accent"], 0.62)}
      {figure(684, 198, pal["cream"], 0.62)}
      <!-- Glowing slide card passed smoothly across -->
      <rect x="614" y="138" width="56" height="40" rx="6" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <rect x="624" y="148" width="22" height="6" rx="2" fill="{pal["accent"]}"/>
      <rect x="624" y="159" width="36" height="4" rx="2" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="624" y="167" width="28" height="4" rx="2" fill="{pal["shadow"]}" opacity="0.5"/>
      <path d="M 604 176 Q 642 114 680 176" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      {star4(642, 92, 14, pal["accent"])}
    ''')


def _s017_02(pal: dict) -> str:
    """Paradox of givers occupying both the bottom and top of the ladder."""
    rungs = "".join(
        f'<rect x="{250 + i * 24}" y="{346 - i * 44}" width="{300 - i * 48}" height="24" rx="5" '
        f'fill="{pal["shadow"] if i in (0, 5) else pal["bg_mid"]}" '
        f'stroke="{pal["accent"] if i in (0, 5) else pal["muted"]}" stroke-width="{2.5 if i in (0, 5) else 1.5}" opacity="{0.95 if i in (0, 5) else 0.55}"/>'
        for i in range(6)
    )
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Stepped performance pyramid -->
      {rungs}
      <!-- Top giver: radiant, clear, focused -->
      {halo(400, 72, 62, pal["accent"], 0.5, 0.2)}
      {figure(400, 56, pal["accent"], 0.38)}
      {star4(328, 62, 12, pal["cream"])}
      {star4(472, 68, 10, pal["accent"])}
      <!-- Middle crowd (muted silhouettes) -->
      {figure(340, 210, pal["muted"], 0.28, 0.55)}
      {figure(460, 210, pal["muted"], 0.28, 0.55)}
      {figure(400, 254, pal["muted"], 0.28, 0.45)}
      <!-- Bottom giver: weighed down by scattered task blocks -->
      <g opacity="0.9">
        {halo(162, 304, 58, pal["accent_soft"], 0.35, 0.14)}
        {figure(162, 260, pal["cream"], 0.58)}
        <rect x="86" y="218" width="44" height="28" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="196" y="206" width="46" height="28" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="122" y="182" width="42" height="26" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="162" y1="358" x2="250" y2="358" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      </g>
      <!-- Rising curved contrast arrow from bottom to top -->
      <path d="M 608 352 Q 666 218 470 96" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7" stroke-linecap="round"/>
      <polygon points="458,90 480,88 470,108" fill="{pal["accent"]}"/>
      <circle cx="608" cy="352" r="10" fill="{pal["muted"]}"/>
    ''')


def _s017_03(pal: dict) -> str:
    """Smart giving: constant chat drain vs protected morning block + Friday mentoring."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Drained designer swarmed by constant chat bubbles -->
      <g transform="translate(68, 86)">
        <rect x="16" y="184" width="232" height="14" rx="5" fill="{pal["muted"]}" opacity="0.5"/>
        {figure(132, 118, pal["muted"], 0.72, 0.85)}
        <!-- Chaotic notification bubbles -->
        <rect x="14" y="16" width="84" height="44" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2"/>
        <circle cx="96" cy="18" r="8" fill="{pal["accent"]}"/>
        <rect x="166" y="8" width="94" height="46" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2"/>
        <circle cx="256" cy="10" r="8" fill="{pal["accent"]}"/>
        <rect x="0" y="96" width="76" height="40" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="196" y="84" width="82" height="44" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <!-- Low drained battery below desk -->
        <rect x="92" y="230" width="80" height="32" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="172" y="239" width="7" height="14" rx="2" fill="{pal["muted"]}"/>
        <rect x="98" y="236" width="14" height="20" rx="2" fill="{pal["accent"]}" opacity="0.8"/>
      </g>
      <!-- RIGHT: Structured week grid with protected deep work + focused mentoring block -->
      <g transform="translate(456, 86)">
        {halo(152, 134, 132, pal["accent"], 0.3, 0.1)}
        <rect x="12" y="16" width="276" height="214" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <!-- 5 columns for weekdays -->
        {"".join(
            f'<rect x="{30 + c * 50}" y="38" width="38" height="104" rx="6" fill="{pal["cream"]}" opacity="0.82"/>'
            if c < 4 else
            f'<rect x="{30 + c * 50}" y="38" width="38" height="104" rx="6" fill="{pal["cream"]}" opacity="0.35"/>'
            for c in range(5)
        )}
        <!-- Dedicated glowing golden mentoring block on Friday -->
        <rect x="230" y="154" width="38" height="56" rx="6" fill="{pal["accent"]}"/>
        <circle cx="249" cy="182" r="9" fill="{pal["cream"]}"/>
        <!-- Shield / calm checkmark bar -->
        {"".join(f'<rect x="{30 + c * 50}" y="154" width="38" height="16" rx="4" fill="{pal["muted"]}" opacity="0.32"/>' for c in range(4))}
        <!-- Full glowing battery below -->
        <rect x="108" y="246" width="84" height="32" rx="6" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="192" y="255" width="7" height="14" rx="2" fill="{pal["cream"]}"/>
        <rect x="114" y="252" width="72" height="20" rx="3" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s017_04(pal: dict) -> str:
    """Five-minute favors: small stopwatch wedge radiating lasting golden connections."""
    cx, cy = 400, 224
    # 5-minute wedge arc (30 degrees from top)
    return wrap_svg(f'''
      <!-- Orbital trust rings -->
      <circle cx="{cx}" cy="{cy}" r="168" fill="none" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="5 8" opacity="0.22"/>
      <circle cx="{cx}" cy="{cy}" r="122" fill="none" stroke="{pal["accent"]}" stroke-width="1.4" opacity="0.28"/>
      <!-- Radiating golden connection lines -->
      <line x1="{cx}" y1="{cy}" x2="180" y2="128" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
      <line x1="{cx}" y1="{cy}" x2="626" y2="132" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
      <line x1="{cx}" y1="{cy}" x2="178" y2="322" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
      <line x1="{cx}" y1="{cy}" x2="622" y2="324" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
      <!-- Central stopwatch -->
      {halo(cx, cy, 94, pal["accent"], 0.45, 0.16)}
      <rect x="{cx - 18}" y="{cy - 98}" width="36" height="14" rx="5" fill="{pal["cream"]}"/>
      <rect x="{cx - 7}" y="{cy - 84}" width="14" height="12" fill="{pal["cream"]}"/>
      <circle cx="{cx}" cy="{cy}" r="74" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Tiny glowing 5-minute wedge -->
      <path d="M {cx} {cy} L {cx} {cy - 60} A 60 60 0 0 1 {cx + 30} {cy - 52} Z" fill="{pal["accent"]}"/>
      <circle cx="{cx}" cy="{cy}" r="8" fill="{pal["cream"]}"/>
      <!-- Node 1: Intro between two figures -->
      <g transform="translate(132, 92)">
        <rect x="0" y="0" width="96" height="72" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="30" cy="36" r="14" fill="{pal["cream"]}"/>
        <circle cx="66" cy="36" r="14" fill="{pal["accent"]}"/>
      </g>
      <!-- Node 2: Useful article shared -->
      <g transform="translate(578, 96)">
        <rect x="0" y="0" width="96" height="72" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="22" y="18" width="52" height="8" rx="3" fill="{pal["accent"]}"/>
        <rect x="22" y="34" width="44" height="6" rx="3" fill="{pal["cream"]}" opacity="0.7"/>
        <rect x="22" y="46" width="32" height="6" rx="3" fill="{pal["cream"]}" opacity="0.5"/>
      </g>
      <!-- Node 3: Quick advice spark -->
      <g transform="translate(130, 286)">
        <rect x="0" y="0" width="96" height="72" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        {star4(48, 36, 20, pal["accent"])}
      </g>
      <!-- Node 4: Strong growing bond -->
      <g transform="translate(574, 288)">
        <rect x="0" y="0" width="96" height="72" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        {checkmark(48, 36, 20, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s017_05(pal: dict) -> str:
    """Dormant ties: bright distant outer nodes bringing fresh ideas to center."""
    return wrap_svg(f'''
      <!-- Inner ring: close familiar ties (dimmer) -->
      <circle cx="400" cy="225" r="96" fill="none" stroke="{pal["muted"]}" stroke-width="1.6" stroke-dasharray="4 6" opacity="0.45"/>
      <!-- Outer ring: dormant distant ties -->
      <circle cx="400" cy="225" r="188" fill="none" stroke="{pal["accent"]}" stroke-width="1.8" stroke-dasharray="6 8" opacity="0.35"/>
      <!-- Inner familiar nodes -->
      <line x1="400" y1="225" x2="322" y2="176" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.55"/>
      <line x1="400" y1="225" x2="476" y2="172" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.55"/>
      <line x1="400" y1="225" x2="400" y2="320" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.55"/>
      <circle cx="322" cy="176" r="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="476" cy="172" r="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="400" cy="320" r="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Long glowing bridges reactivating distant dormant ties -->
      <path d="M 400 225 Q 260 112 146 142" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <path d="M 400 225 Q 540 94 648 134" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <path d="M 400 225 Q 248 332 162 344" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <path d="M 400 225 Q 560 326 654 334" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <!-- Distant bright idea nodes -->
      {halo(146, 142, 34, pal["accent"], 0.45, 0.16)}
      <circle cx="146" cy="142" r="20" fill="{pal["cream"]}"/>
      {star4(146, 142, 11, pal["accent"])}
      {halo(648, 134, 34, pal["accent"], 0.45, 0.16)}
      <circle cx="648" cy="134" r="20" fill="{pal["cream"]}"/>
      {star4(648, 134, 11, pal["accent"])}
      {halo(162, 344, 34, pal["accent"], 0.45, 0.16)}
      <circle cx="162" cy="344" r="20" fill="{pal["cream"]}"/>
      {star4(162, 344, 11, pal["accent"])}
      {halo(654, 334, 34, pal["accent"], 0.45, 0.16)}
      <circle cx="654" cy="334" r="20" fill="{pal["cream"]}"/>
      {star4(654, 334, 11, pal["accent"])}
      <!-- Center self -->
      {halo(400, 225, 52, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="225" r="28" fill="{pal["accent"]}"/>
      <circle cx="400" cy="225" r="10" fill="{pal["cream"]}"/>
    ''')


def _s017_06(pal: dict) -> str:
    """Spot the taker: warm obsequious smile to VIP above, cold jagged edge to waiter below."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Left: Tall elevated VIP pedestal -->
      <rect x="64" y="218" width="128" height="160" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {figure(128, 112, pal["cream"], 0.72)}
      <polygon points="104,76 112,52 128,68 144,52 152,76" fill="{pal["accent"]}"/>
      <!-- Center: Two-faced taker figure -->
      {figure(400, 186, pal["soft"], 0.85)}
      <!-- Warm flattering rays pointing UP-LEFT to VIP -->
      <path d="M 358 178 Q 272 106 196 122" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="282" cy="118" r="18" fill="{pal["accent"]}"/>
      <path d="M 272 120 Q 282 130 292 120" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Harsh jagged dismissal bolts pointing RIGHT to server/intern -->
      <polyline points="444,218 486,204 476,232 528,218 518,242 562,232" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
      <!-- Right: Lower humble server carrying tray -->
      {figure(656, 206, pal["muted"], 0.72)}
      <rect x="596" y="254" width="66" height="8" rx="4" fill="{pal["cream"]}"/>
      <path d="M 610 254 Q 629 228 648 254 Z" fill="{pal["cream"]}" opacity="0.85"/>
    ''')


def _s017_07(pal: dict) -> str:
    """Ask for advice instead of imposing: rigid megaphone wall vs open invited bulb."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Rigid imposing speaker wall -->
      <g transform="translate(64, 118)" opacity="0.72">
        {figure(70, 88, pal["muted"], 0.72)}
        <!-- Giant flat cone blocking listener -->
        <polygon points="116,86 196,38 196,134" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="214" y1="22" x2="214" y2="188" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        {figure(268, 96, pal["muted"], 0.68, 0.5)}
      </g>
      <!-- RIGHT: Open invitation drawing skeptic into glowing partnership -->
      <g transform="translate(454, 108)">
        {halo(152, 82, 84, pal["accent"], 0.45, 0.16)}
        <!-- Open glowing bulb/idea draft between both figures -->
        <rect x="116" y="42" width="74" height="86" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="153" cy="76" r="16" fill="{pal["accent"]}"/>
        <line x1="138" y1="106" x2="168" y2="106" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Two curved welcoming arms/arcs bringing skeptic in -->
        <path d="M 88 112 Q 112 162 153 142" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <path d="M 218 112 Q 194 162 153 142" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        {figure(66, 102, pal["cream"], 0.72)}
        {figure(240, 102, pal["accent"], 0.72)}
      </g>
    ''')


def _s017_08(pal: dict) -> str:
    """Invisible work of others: pie chart overflowing >100% above iceberg waterline."""
    return wrap_svg(f'''
      <!-- Waterline separating visible self-effort vs hidden team work -->
      <rect x="0" y="246" width="800" height="204" fill="{pal["shadow"]}" opacity="0.62"/>
      <path d="M 0 246 Q 100 236 200 246 T 400 246 T 600 246 T 800 246" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
      <!-- Center overlapping circle wedges overflowing 100% -->
      {halo(400, 168, 128, pal["accent"], 0.35, 0.12)}
      <!-- Wedge 1 (cream) -->
      <path d="M 336 168 L 336 86 A 82 82 0 0 1 416 184 Z" fill="{pal["cream"]}" opacity="0.85"/>
      <!-- Wedge 2 (accent overlapping past center) -->
      <path d="M 400 176 L 400 84 A 92 92 0 0 1 486 204 Z" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Wedge 3 (accent_soft overlapping below) -->
      <path d="M 464 168 L 464 106 A 76 76 0 0 0 368 232 Z" fill="{pal["accent_soft"]}" opacity="0.65" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Dashed reference ring -->
      <circle cx="400" cy="168" r="96" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.45"/>
      <!-- Submerged hidden foundation blocks representing behind-the-scenes work -->
      <g opacity="0.72">
        <rect x="242" y="276" width="88" height="44" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <rect x="356" y="284" width="96" height="52" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <rect x="478" y="276" width="86" height="44" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <rect x="296" y="340" width="102" height="40" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="418" y="340" width="96" height="40" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      </g>
    ''')


def _s017_09(pal: dict) -> str:
    """Seeing the impact heals burnout: tired desk linked by golden line to smiling family home."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: Call desk & exhausted silhouette -->
      <g transform="translate(86, 152)">
        <rect x="18" y="132" width="176" height="16" rx="5" fill="{pal["muted"]}" opacity="0.65"/>
        <rect x="38" y="148" width="14" height="72" fill="{pal["shadow"]}"/>
        <rect x="160" y="148" width="14" height="72" fill="{pal["shadow"]}"/>
        {figure(106, 46, pal["soft"], 0.72)}
        <!-- Headset arc -->
        <path d="M 88 44 A 18 18 0 0 1 124 44" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <circle cx="88" cy="48" r="5" fill="{pal["accent"]}"/>
        <!-- Glowing recharged heart inside chest -->
        <path d="M 106 106 C 92 96 92 84 100 82 C 104 81 106 84 106 87 C 106 84 108 81 112 82 C 120 84 120 96 106 106 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Luminous bridge of purpose connecting work to real human impact -->
      <path d="M 278 214 Q 400 132 508 212" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 7" stroke-linecap="round"/>
      {star4(398, 174, 18, pal["accent"])}
      <!-- Right: Warm illuminated home window with grateful family silhouettes -->
      <g transform="translate(514, 98)">
        {halo(102, 134, 132, pal["accent"], 0.45, 0.16)}
        <polygon points="102,12 6,102 198,102" fill="{pal["accent"]}"/>
        <rect x="24" y="102" width="156" height="172" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Warm glowing window frame -->
        <rect x="46" y="128" width="112" height="98" rx="8" fill="{pal["cream"]}"/>
        <circle cx="80" cy="168" r="14" fill="{pal["accent"]}"/>
        <circle cx="124" cy="168" r="14" fill="{pal["accent"]}"/>
        <circle cx="102" cy="186" r="10" fill="{pal["shadow"]}"/>
        <path d="M 62 218 A 20 20 0 0 1 98 218" fill="{pal["accent"]}"/>
        <path d="M 106 218 A 20 20 0 0 1 142 218" fill="{pal["accent"]}"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# BOOK 27 — Questo è il marketing (Seth Godin) — 9 scenes
# ---------------------------------------------------------------------------

def _s027_01(pal: dict) -> str:
    """Loud discount megaphone vs warm Sunday morning bakery table ritual."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Noisy megaphone blasting scattered flyers -->
      <g transform="translate(68, 114)" opacity="0.65">
        <polygon points="24,96 146,40 146,152" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <rect x="48" y="122" width="18" height="44" rx="5" fill="{pal["muted"]}" transform="rotate(-18 56 142)"/>
        <!-- Scattered chaotic flyers -->
        <rect x="176" y="16" width="38" height="28" rx="3" fill="{pal["muted"]}" transform="rotate(-18 195 30)"/>
        <rect x="218" y="64" width="42" height="30" rx="3" fill="{pal["cream"]}" opacity="0.35" transform="rotate(22 239 79)"/>
        <rect x="180" y="114" width="36" height="26" rx="3" fill="{pal["muted"]}" transform="rotate(14 198 127)"/>
        <rect x="226" y="148" width="40" height="28" rx="3" fill="{pal["cream"]}" opacity="0.28" transform="rotate(-24 246 162)"/>
      </g>
      <!-- RIGHT: Warm glowing bakery loaf & family morning table -->
      <g transform="translate(466, 98)">
        {halo(134, 128, 124, pal["accent"], 0.45, 0.16)}
        <!-- Steaming round artisan loaf on wooden table -->
        <ellipse cx="134" cy="212" rx="108" ry="18" fill="{pal["cream"]}"/>
        <path d="M 54 206 A 80 68 0 0 1 214 206 Z" fill="{pal["accent"]}"/>
        <!-- Bread scoring lines -->
        <path d="M 96 154 Q 108 176 116 194" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 134 146 Q 144 172 150 194" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 172 156 Q 178 176 182 194" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Gentle warm steam ribbons -->
        <path d="M 106 122 Q 96 98 108 76" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.72"/>
        <path d="M 134 114 Q 146 88 134 62" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.82"/>
        <path d="M 162 122 Q 152 98 164 76" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.72"/>
        <!-- Subtle flanking mugs -->
        <rect x="28" y="218" width="28" height="28" rx="4" fill="{pal["cream"]}" opacity="0.85"/>
        <rect x="212" y="218" width="28" height="28" rx="4" fill="{pal["cream"]}" opacity="0.85"/>
      </g>
    ''')


def _s027_02(pal: dict) -> str:
    """Smallest viable audience: single-origin pour-over carafe under focused spotlight."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Dim row of identical generic cups fading behind -->
      <g opacity="0.28">
        {"".join(
            f'<rect x="{78 + i * 74}" y="276" width="44" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>'
            for i in range(9) if i not in (3, 4, 5)
        )}
      </g>
      <!-- Narrow focused spotlight beam on the center carafe -->
      <polygon points="348,26 452,26 534,374 266,374" fill="{pal["accent"]}" opacity="0.14"/>
      {halo(400, 224, 118, pal["accent"], 0.48, 0.16)}
      <!-- Artisan pour-over carafe -->
      <polygon points="354,158 446,158 418,224 382,224" fill="{pal["cream"]}"/>
      <path d="M 382 224 L 418 224 L 444 336 Q 446 354 424 354 L 376 354 Q 354 354 356 336 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <path d="M 366 286 L 434 286 L 440 338 Q 442 348 424 348 L 376 348 Q 358 348 360 338 Z" fill="{pal["accent"]}"/>
      <rect x="380" y="218" width="40" height="12" rx="4" fill="{pal["accent"]}"/>
      <!-- Small devoted circle of glowing stars around the chosen craft -->
      {star4(298, 224, 15, pal["accent"])}
      {star4(504, 214, 15, pal["accent"])}
      {star4(328, 128, 12, pal["cream"])}
      {star4(474, 122, 12, pal["cream"])}
    ''')


def _s027_03(pal: dict) -> str:
    """People like us: flashy billboard sneaker vs rugged mountain trail boot."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Flashy TV sneaker framed inside billboard -->
      <g transform="translate(82, 108)" opacity="0.68">
        <rect x="0" y="0" width="236" height="156" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 52 108 L 88 68 L 128 92 L 182 96 Q 198 96 198 112 L 52 112 Z" fill="{pal["cream"]}" opacity="0.8"/>
        <rect x="48" y="112" width="154" height="14" rx="5" fill="{pal["muted"]}"/>
        <!-- TV stand -->
        <rect x="102" y="156" width="32" height="44" fill="{pal["muted"]}"/>
        <rect x="68" y="200" width="100" height="12" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Mountain peak + rugged trail boot + cabin flag -->
      <g transform="translate(442, 72)">
        {halo(166, 158, 128, pal["accent"], 0.35, 0.12)}
        <!-- Mountain silhouette -->
        <polygon points="18,284 114,96 206,284" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <polygon points="122,284 218,128 296,284" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <!-- Summit flag -->
        <line x1="114" y1="96" x2="114" y2="52" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <polygon points="114,52 152,64 114,76" fill="{pal["accent"]}"/>
        <!-- Foreground rugged boot -->
        <g transform="translate(94, 198)">
          <path d="M 14 0 L 62 0 L 68 58 L 128 72 Q 144 76 144 92 L 12 92 Z" fill="{pal["accent"]}"/>
          <rect x="8" y="88" width="140" height="16" rx="5" fill="{pal["cream"]}"/>
          <line x1="66" y1="22" x2="80" y2="22" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
          <line x1="68" y1="38" x2="82" y2="38" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        </g>
      </g>
    ''')


def _s027_04(pal: dict) -> str:
    """Status drives choices: electric minimalist coupe vs classic stately sedan."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Upper lane: sleek electric coupe + minimalist leaf emblem -->
      <rect x="64" y="182" width="672" height="4" rx="2" fill="{pal["cream"]}" opacity="0.22"/>
      {halo(268, 124, 88, pal["accent"], 0.35, 0.1)}
      <g transform="translate(132, 86)">
        <path d="M 28 66 L 74 28 Q 108 16 172 22 L 228 48 L 266 56 Q 282 60 282 78 L 12 78 Q 12 66 28 66 Z" fill="{pal["cream"]}"/>
        <path d="M 84 32 L 166 28 L 208 48 L 78 48 Z" fill="{pal["shadow"]}" opacity="0.72"/>
        <circle cx="72" cy="80" r="20" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="222" cy="80" r="20" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      </g>
      <!-- Minimalist leaf badge on right of upper lane -->
      <g transform="translate(566, 98)">
        <path d="M 0 42 Q 22 -16 74 6 Q 52 58 0 42 Z" fill="{pal["accent"]}"/>
        <path d="M 10 38 Q 36 22 60 14" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>

      <!-- Lower lane: stately classic sedan + classical columns emblem -->
      <g transform="translate(384, 254)">
        <path d="M 18 68 L 46 30 L 188 26 L 234 52 L 282 58 Q 294 60 294 78 L 10 78 Q 10 68 18 68 Z" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="64" y="34" width="60" height="22" rx="3" fill="{pal["shadow"]}" opacity="0.7"/>
        <rect x="136" y="34" width="54" height="22" rx="3" fill="{pal["shadow"]}" opacity="0.7"/>
        <circle cx="70" cy="80" r="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="236" cy="80" r="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- Classical pillar crest on left of lower lane -->
      <g transform="translate(154, 266)" opacity="0.88">
        <polygon points="0,16 56,-6 112,16" fill="{pal["cream"]}"/>
        <rect x="12" y="20" width="14" height="58" rx="2" fill="{pal["muted"]}"/>
        <rect x="49" y="20" width="14" height="58" rx="2" fill="{pal["muted"]}"/>
        <rect x="86" y="20" width="14" height="58" rx="2" fill="{pal["muted"]}"/>
        <rect x="0" y="78" width="112" height="10" rx="3" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s027_05(pal: dict) -> str:
    """Create tension: gap between today and tomorrow linked by glowing leap arc."""
    return wrap_svg(f'''
      <!-- Left cliff (Today) -->
      <polygon points="0,256 244,256 266,450 0,450" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Right cliff (Tomorrow) -->
      <polygon points="536,192 800,192 800,450 510,450" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <!-- Figure on left leaning forward -->
      {figure(178, 128, pal["cream"], 0.72)}
      <!-- Glowing flag/destination summit on right -->
      {halo(646, 114, 72, pal["accent"], 0.48, 0.16)}
      <line x1="646" y1="192" x2="646" y2="76" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
      <polygon points="646,76 714,98 646,120" fill="{pal["accent"]}"/>
      <!-- Taut luminous tension arc spanning the chasm -->
      <path d="M 232 232 Q 400 72 562 178" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="10 8" stroke-linecap="round"/>
      <circle cx="232" cy="232" r="10" fill="{pal["cream"]}"/>
      <circle cx="562" cy="178" r="12" fill="{pal["accent"]}"/>
      {star4(400, 128, 18, pal["accent"])}
      <!-- Deep subtle chasm echoes -->
      <line x1="330" y1="330" x2="466" y2="330" stroke="{pal["muted"]}" stroke-width="2" opacity="0.22"/>
      <line x1="354" y1="364" x2="442" y2="364" stroke="{pal["muted"]}" stroke-width="2" opacity="0.16"/>
    ''')


def _s027_06(pal: dict) -> str:
    """Consistency builds trust: fleeting fireworks burst vs steady corner trattoria lights."""
    lights = "".join(
        f'<circle cx="{116 + i * 52}" cy="294" r="9" fill="{pal["accent"]}"/>'
        for i in range(12)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Upper: brief flashy fireworks fading quickly -->
      <g transform="translate(216, 108)" opacity="0.62">
        <line x1="0" y1="-52" x2="0" y2="-24" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="0" y1="24" x2="0" y2="52" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="-52" y1="0" x2="-24" y2="0" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="24" y1="0" x2="52" y2="0" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="-36" y1="-36" x2="-18" y2="-18" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="36" y1="-36" x2="18" y2="-18" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="-36" y1="36" x2="-18" y2="18" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="36" y1="36" x2="18" y2="18" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Declining fading curve -->
      <polyline points="326,64 388,92 436,148 518,162 634,174" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="326" cy="64" r="7" fill="{pal["muted"]}"/>

      <!-- Horizontal divider -->
      <line x1="64" y1="210" x2="736" y2="210" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="6 8" opacity="0.22"/>

      <!-- Lower: Warm steady row of evening trattoria lights & rising flat-steady line -->
      <rect x="78" y="254" width="644" height="84" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <path d="M 116 294 L 688 294" stroke="{pal["cream"]}" stroke-width="2" opacity="0.3"/>
      {lights}
      {halo(400, 294, 48, pal["accent"], 0.3, 0.1)}
      {checkmark(688, 254, 22, pal["accent"], pal["cream"])}
    ''')


def _s027_07(pal: dict) -> str:
    """Permission marketing: blocked cold call vs welcomed envelope opening a doorway."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Cold call bouncing off brick barrier -->
      <g transform="translate(76, 118)" opacity="0.72">
        <rect x="164" y="24" width="46" height="196" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="164" y1="74" x2="210" y2="74" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="164" y1="124" x2="210" y2="124" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="164" y1="174" x2="210" y2="174" stroke="{pal["muted"]}" stroke-width="2"/>
        <!-- Bouncing phone handset silhouette -->
        <path d="M 48 82 Q 38 122 68 152 Q 98 182 128 172 L 116 146 Q 98 152 84 138 Q 70 124 76 106 Z" fill="{pal["muted"]}"/>
        <line x1="126" y1="88" x2="152" y2="112" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="152" y1="88" x2="126" y2="112" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Open welcome envelope leading into glowing archway -->
      <g transform="translate(476, 98)">
        {halo(126, 128, 122, pal["accent"], 0.45, 0.16)}
        <!-- Glowing arch doorway behind -->
        <path d="M 48 264 L 48 112 A 78 78 0 0 1 204 112 L 204 264 Z" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <!-- Crisp welcoming envelope emerging forward -->
        <rect x="64" y="136" width="124" height="86" rx="8" fill="{pal["cream"]}"/>
        <polygon points="64,136 126,184 188,136" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
        {checkmark(126, 92, 22, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s027_08(pal: dict) -> str:
    """Start with innovators: bell curve adoption wave with glowing early-adopter edge."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Bell curve mass (muted majority) -->
      <path d="M 74 368 C 190 368 250 112 400 112 C 550 112 610 368 726 368 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Glowing left innovator tail highlight -->
      <path d="M 74 368 C 148 368 188 264 226 244 L 226 368 Z" fill="{pal["accent"]}" opacity="0.88"/>
      <line x1="226" y1="244" x2="226" y2="368" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <!-- Sleek glowing e-reader floating above early adopters -->
      {halo(166, 152, 68, pal["accent"], 0.45, 0.16)}
      <rect x="132" y="106" width="68" height="92" rx="10" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <rect x="142" y="118" width="48" height="58" rx="4" fill="{pal["shadow"]}"/>
      <line x1="148" y1="132" x2="180" y2="132" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="148" y1="146" x2="174" y2="146" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="148" y1="160" x2="178" y2="160" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Wave ripples spreading right across curve -->
      <path d="M 244 218 Q 332 184 422 218" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6" stroke-linecap="round"/>
      <path d="M 438 228 Q 528 210 618 278" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.5"/>
    ''')


def _s027_09(pal: dict) -> str:
    """Price tells a story: artisan stitched leather bag on velvet pedestal with golden tag."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Pedestal -->
      <rect x="256" y="316" width="288" height="60" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <rect x="234" y="302" width="332" height="16" rx="4" fill="{pal["cream"]}" opacity="0.9"/>
      {halo(400, 198, 134, pal["accent"], 0.45, 0.14)}
      <!-- Hand-stitched artisan leather bag -->
      <path d="M 342 152 A 58 58 0 0 1 458 152" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <rect x="292" y="152" width="216" height="150" rx="22" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Fine saddle stitching dashes -->
      <rect x="308" y="168" width="184" height="118" rx="14" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.68"/>
      <!-- Brass clasp -->
      <rect x="382" y="206" width="36" height="32" rx="6" fill="{pal["cream"]}"/>
      <circle cx="400" cy="222" r="6" fill="{pal["shadow"]}"/>
      <!-- Elevated golden price tag dangling from strap -->
      <line x1="458" y1="126" x2="544" y2="126" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <polygon points="544,126 574,106 636,106 636,148 574,148" fill="{pal["cream"]}"/>
      <circle cx="566" cy="127" r="6" fill="{pal["shadow"]}"/>
      {star4(604, 127, 11, pal["accent"])}
      <!-- Subtle bargain tag crossed out far left -->
      <g transform="translate(114, 246)" opacity="0.45">
        <polygon points="0,18 22,0 80,0 80,36 22,36" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="8" y1="-8" x2="72" y2="44" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# BOOK 36 — Better Than Before (Gretchen Rubin) — 9 scenes
# ---------------------------------------------------------------------------

def _s036_01(pal: dict) -> str:
    """The Four Tendencies: 2x2 grid of four distinct response archetypes."""
    return wrap_svg(f'''
      <!-- Clean 2x2 editorial quadrant dividers -->
      <line x1="400" y1="42" x2="400" y2="408" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.24"/>
      <line x1="56" y1="225" x2="744" y2="225" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.24"/>

      <!-- Q1 (Top-Left): Upholder — checkmark on crisp calendar clock -->
      <g transform="translate(160, 74)">
        <rect x="0" y="0" width="128" height="114" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        {checkmark(64, 58, 30, pal["accent"], pal["cream"])}
      </g>

      <!-- Q2 (Top-Right): Questioner — magnifying lens examining path -->
      <g transform="translate(508, 72)">
        <circle cx="52" cy="54" r="36" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="78" y1="80" x2="114" y2="114" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <circle cx="52" cy="54" r="14" fill="{pal["accent"]}"/>
      </g>

      <!-- Q3 (Bottom-Left): Obliger — linked duo walking together -->
      <g transform="translate(154, 260)">
        {figure(34, 22, pal["cream"], 0.48)}
        {figure(104, 22, pal["accent"], 0.48)}
        <path d="M 48 64 Q 69 44 90 64" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>

      <!-- Q4 (Bottom-Right): Rebel — winding open free arrow breaking free of box -->
      <g transform="translate(504, 264)">
        <rect x="0" y="24" width="64" height="64" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 5"/>
        <path d="M 32 56 Q 82 22 132 16" fill="none" stroke="{pal["accent"]}" stroke-width="5.5" stroke-linecap="round"/>
        <polygon points="144,14 122,4 126,28" fill="{pal["accent"]}"/>
        {star4(114, 72, 13, pal["cream"])}
      </g>
    ''')


def _s036_02(pal: dict) -> str:
    """Obliger: skips solo gym, never misses rainy Tuesday tennis match with a friend."""
    rain = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 16}" y2="{y + 34}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28" stroke-linecap="round"/>'
        for x, y in [(460, 62), (512, 84), (576, 54), (632, 92), (694, 68), (484, 152), (656, 156), (722, 138)]
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Empty solo dumbbell waiting untouched -->
      <g transform="translate(96, 168)" opacity="0.5">
        <rect x="24" y="64" width="160" height="16" rx="8" fill="{pal["muted"]}"/>
        <rect x="10" y="34" width="24" height="76" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="174" y="34" width="24" height="76" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Subtle zzz / pause bars -->
        <rect x="86" y="138" width="38" height="12" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Rainy tennis court with two committed friends -->
      {rain}
      <line x1="600" y1="264" x2="600" y2="376" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="4 4"/>
      {halo(600, 174, 114, pal["accent"], 0.35, 0.12)}
      {figure(492, 188, pal["cream"], 0.66)}
      {figure(708, 188, pal["accent"], 0.66)}
      <!-- Arc of glowing tennis ball soaring over net -->
      <path d="M 516 172 Q 600 94 684 172" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 5"/>
      <circle cx="600" cy="132" r="14" fill="{pal["accent"]}"/>
    ''')


def _s036_03(pal: dict) -> str:
    """Abstainer vs Moderator: single serene square vs clean sealed jar/box."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Moderator — one neat chocolate square resting on serene dish -->
      <g transform="translate(86, 134)">
        {halo(114, 118, 86, pal["accent"], 0.4, 0.12)}
        <ellipse cx="114" cy="176" rx="92" ry="16" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="84" y="114" width="60" height="58" rx="8" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="96" y="126" width="36" height="34" rx="4" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.6"/>
        {checkmark(114, 62, 18, pal["accent"], pal["cream"])}
      </g>
      <!-- RIGHT: Abstainer — clean closed lid jar / vault bringing total calm -->
      <g transform="translate(526, 128)">
        {jar(12, 34, 124, 168, pal["cream"], pal["shadow"], glow=True)}
        <!-- Horizontal padlock bar across lid -->
        <rect x="44" y="12" width="60" height="22" rx="6" fill="{pal["accent"]}"/>
        <circle cx="74" cy="126" r="24" fill="{pal["accent"]}" opacity="0.22"/>
        {checkmark(74, 126, 22, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s036_04(pal: dict) -> str:
    """The Foundation: calm figure standing atop three sturdy blocks (sleep, food, rhythm)."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Balanced upright figure standing calmly atop foundation platform -->
      {halo(400, 146, 92, pal["accent"], 0.42, 0.14)}
      {figure(400, 86, pal["cream"], 0.68)}
      <!-- Horizontal platform slab -->
      <rect x="128" y="242" width="544" height="16" rx="6" fill="{pal["cream"]}"/>
      <!-- Pillar 1: Sleep (crescent moon) -->
      <g transform="translate(148, 258)">
        <rect x="0" y="0" width="144" height="118" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <path d="M 86 34 A 28 28 0 1 0 86 86 A 22 22 0 1 1 86 34 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Pillar 2: Nourishment (warm bowl) -->
      <g transform="translate(328, 258)">
        <rect x="0" y="0" width="144" height="118" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <path d="M 38 62 L 106 62 A 34 30 0 0 1 38 62 Z" fill="{pal["cream"]}"/>
        <path d="M 56 48 Q 62 34 70 48" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M 78 46 Q 84 32 90 46" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Pillar 3: Rhythm/movement (smooth steady wave) -->
      <g transform="translate(508, 258)">
        <rect x="0" y="0" width="144" height="118" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <path d="M 28 64 Q 50 32 72 64 T 116 64" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
    ''')


def _s036_05(pal: dict) -> str:
    """Watch for loopholes: magnifying glass exposing sneaky excuse bubbles."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Curved tempting detour path on background -->
      <path d="M 104 332 Q 360 326 694 144" fill="none" stroke="{pal["muted"]}" stroke-width="14" stroke-dasharray="12 10" opacity="0.28"/>
      <!-- Figure standing still, spotting excuses -->
      {figure(208, 174, pal["cream"], 0.78)}
      <!-- Cluster of floating loophole clouds caught inside magnifying lens -->
      <circle cx="484" cy="186" r="108" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="7"/>
      <line x1="560" y1="262" x2="646" y2="348" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
      <!-- Tiny sneaky bubbles exposed inside lens -->
      <rect x="418" y="132" width="92" height="34" rx="14" fill="{pal["cream"]}" opacity="0.24"/>
      <line x1="436" y1="149" x2="492" y2="149" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <rect x="458" y="182" width="88" height="34" rx="14" fill="{pal["accent"]}" opacity="0.45"/>
      <line x1="476" y1="199" x2="528" y2="199" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <rect x="424" y="232" width="76" height="28" rx="12" fill="{pal["cream"]}" opacity="0.18"/>
      <!-- Crisp diagonal reveal slash over the cluster -->
      <line x1="416" y1="252" x2="546" y2="122" stroke="{pal["accent"]}" stroke-width="4" opacity="0.72"/>
    ''')


def _s036_06(pal: dict) -> str:
    """Clean slate: dusty guitar behind loud TV vs sunlit guitar on front easel."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Old room — dominating TV screen hiding dusty guitar -->
      <g transform="translate(76, 128)" opacity="0.65">
        <!-- Dim guitar tucked behind -->
        <ellipse cx="186" cy="186" rx="28" ry="34" fill="{pal["muted"]}" opacity="0.4"/>
        <rect x="180" y="92" width="12" height="72" fill="{pal["muted"]}" opacity="0.4"/>
        <!-- Loud boxy TV dominating foreground -->
        <rect x="16" y="54" width="166" height="114" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="34" y="72" width="130" height="78" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="64" y="168" width="70" height="16" rx="3" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Fresh room — sunlit window spotlighting acoustic guitar -->
      <g transform="translate(466, 76)">
        <!-- Window frame with warm diagonal light -->
        <rect x="14" y="14" width="112" height="148" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="70" y1="14" x2="70" y2="162" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="14" y1="88" x2="126" y2="88" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <polygon points="126,14 256,300 84,300 14,162" fill="{pal["accent"]}" opacity="0.14"/>
        <!-- Hero guitar standing proudly on stand -->
        {halo(174, 198, 92, pal["accent"], 0.42, 0.14)}
        <rect x="168" y="64" width="12" height="118" rx="3" fill="{pal["cream"]}"/>
        <rect x="164" y="52" width="20" height="16" rx="4" fill="{pal["accent"]}"/>
        <ellipse cx="174" cy="204" rx="36" ry="32" fill="{pal["accent"]}"/>
        <ellipse cx="174" cy="246" rx="48" ry="40" fill="{pal["accent"]}"/>
        <circle cx="174" cy="212" r="14" fill="{pal["shadow"]}"/>
        <rect x="156" y="256" width="36" height="6" rx="3" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s036_07(pal: dict) -> str:
    """Clarity eliminates bargaining: tangled haze compressed through prism into single arrow."""
    return wrap_svg(f'''
      <!-- Left: Tangled wavy negotiation loops -->
      <g opacity="0.58">
        <path d="M 64 148 Q 146 68 214 176 T 318 148" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        <path d="M 68 232 Q 162 326 232 214 T 316 254" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        <path d="M 86 286 Q 194 148 264 294 T 322 224" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6"/>
      </g>
      <!-- Center: Sharp clarifying diamond prism -->
      {halo(400, 225, 86, pal["accent"], 0.45, 0.16)}
      <polygon points="400,118 476,225 400,332 324,225" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="400,152 448,225 400,298 352,225" fill="{pal["accent"]}" opacity="0.24"/>
      <!-- Right: Single decisive golden arrow lined with crisp checkmarks -->
      <line x1="476" y1="225" x2="706" y2="225" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="732,225 696,204 696,246" fill="{pal["accent"]}"/>
      {checkmark(538, 174, 16, pal["accent"], pal["cream"])}
      {checkmark(616, 174, 16, pal["accent"], pal["cream"])}
      {checkmark(538, 276, 16, pal["cream"], pal["shadow"])}
      {checkmark(616, 276, 16, pal["cream"], pal["shadow"])}
    ''')


def _s036_08(pal: dict) -> str:
    """Healthy treats prevent rebellion: rigid padlock balanced by music, tea, and warm sun."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Balance scale fulcrum -->
      <polygon points="400,278 364,384 436,384" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="168" y1="224" x2="632" y2="224" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="400" cy="224" r="14" fill="{pal["accent"]}"/>
      <!-- Left pan: heavy strict discipline padlock -->
      <line x1="196" y1="224" x2="196" y2="196" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="148" y="138" width="96" height="62" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <path d="M 174 138 A 22 22 0 0 1 220 138" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="196" cy="168" r="8" fill="{pal["muted"]}"/>
      <!-- Right pan: cluster of joyful healthy treats (teacup, music note, sun spark) -->
      {halo(600, 152, 92, pal["accent"], 0.42, 0.14)}
      <line x1="600" y1="224" x2="600" y2="196" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Steaming teacup -->
      <path d="M 548 162 L 606 162 L 600 198 L 554 198 Z" fill="{pal["cream"]}"/>
      <path d="M 572 148 Q 578 134 584 148" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Musical note -->
      <circle cx="628" cy="176" r="10" fill="{pal["accent"]}"/>
      <line x1="638" y1="176" x2="638" y2="128" stroke="{pal["accent"]}" stroke-width="4.5"/>
      <line x1="638" y1="128" x2="662" y2="136" stroke="{pal["accent"]}" stroke-width="4.5"/>
      <!-- Sun star -->
      {star4(584, 98, 18, pal["accent"])}
    ''')


def _s036_09(pal: dict) -> str:
    """Strategy of lightning: single golden bolt splitting dark block into blooming sprout."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Heavy dark cloud above -->
      <path d="M 244 128 A 48 48 0 0 1 324 88 A 58 58 0 0 1 446 76 A 48 48 0 0 1 548 122 A 34 34 0 0 1 536 162 L 262 162 A 34 34 0 0 1 244 128 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Dramatic golden lightning bolt striking downward -->
      {halo(400, 224, 94, pal["accent"], 0.45, 0.16)}
      <polygon points="418,142 362,236 404,236 378,332 456,214 412,214" fill="{pal["accent"]}"/>
      <!-- Split old stone block halves separating cleanly -->
      <polygon points="244,376 266,294 364,294 348,376" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="452,376 436,294 534,294 556,376" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Fresh sprout rising in the split gap -->
      <line x1="400" y1="376" x2="400" y2="332" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
      <ellipse cx="384" cy="342" rx="16" ry="8" transform="rotate(-28 384 342)" fill="{pal["cream"]}"/>
      <ellipse cx="416" cy="342" rx="16" ry="8" transform="rotate(28 416 342)" fill="{pal["cream"]}"/>
    ''')


# ---------------------------------------------------------------------------
# BOOK 46 — Il corpo accusa il colpo (Bessel van der Kolk) — 12 scenes
# ---------------------------------------------------------------------------

def _s046_01(pal: dict) -> str:
    """Stress stays in the body: braking van headlights outside vs pounding chest shockwaves."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Cafe window dividing street shock from quiet interior -->
      <rect x="64" y="54" width="320" height="232" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Braking van silhouette & red/accent headlight beams outside -->
      <polygon points="94,196 94,126 244,126 286,162 286,216 94,216" fill="{pal["muted"]}" opacity="0.65"/>
      <circle cx="136" cy="218" r="18" fill="{pal["bg_dark"]}"/>
      <circle cx="242" cy="218" r="18" fill="{pal["bg_dark"]}"/>
      <polygon points="286,184 374,148 374,220" fill="{pal["accent"]}" opacity="0.4"/>
      <!-- Motion brake streaks -->
      <line x1="78" y1="248" x2="236" y2="248" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 6"/>
      <!-- Seated figure inside café with pounding concentric heart shockwaves -->
      <rect x="442" y="268" width="128" height="14" rx="5" fill="{pal["cream"]}" opacity="0.72"/>
      {figure(636, 152, pal["cream"], 0.8)}
      {halo(636, 224, 72, pal["accent"], 0.65, 0.2)}
      <circle cx="636" cy="224" r="18" fill="{pal["accent"]}"/>
      <circle cx="636" cy="224" r="46" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.55"/>
    ''')


def _s046_02(pal: dict) -> str:
    """Overactive smoke alarm screaming over harmless toaster."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Ceiling bar & smoke detector -->
      <line x1="120" y1="54" x2="680" y2="54" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      <rect x="336" y="54" width="128" height="32" rx="12" fill="{pal["cream"]}"/>
      <circle cx="400" cy="70" r="8" fill="{pal["accent"]}"/>
      <!-- Massive exaggerated alarm rings -->
      <circle cx="400" cy="70" r="76" fill="none" stroke="{pal["accent"]}" stroke-width="4" opacity="0.82"/>
      <circle cx="400" cy="70" r="126" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.56"/>
      <circle cx="400" cy="70" r="176" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="10 8" opacity="0.36"/>
      <!-- Tiny harmless toaster on table below -->
      <rect x="266" y="316" width="268" height="14" rx="4" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="348" y="254" width="104" height="62" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="364" y="232" width="32" height="24" rx="4" fill="{pal["cream"]}" opacity="0.85"/>
      <rect x="404" y="238" width="32" height="18" rx="4" fill="{pal["cream"]}" opacity="0.85"/>
      <!-- Delicate tiny curl of toast steam -->
      <path d="M 380 222 Q 372 198 386 176" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45" stroke-linecap="round"/>
      <path d="M 416 226 Q 426 202 412 182" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45" stroke-linecap="round"/>
    ''')


def _s046_03(pal: dict) -> str:
    """Words aren't enough: flat calm speech line above vs coiled knot in chest below."""
    return wrap_svg(f'''
      <!-- Flat waterline separating verbal surface vs somatic body below -->
      <rect x="0" y="196" width="800" height="254" fill="{pal["shadow"]}" opacity="0.55"/>
      <line x1="0" y1="196" x2="800" y2="196" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 7" opacity="0.4"/>
      <!-- Above: calm flat speech bubble -->
      <rect x="448" y="76" width="240" height="72" rx="20" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="484" y1="112" x2="652" y2="112" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.72"/>
      <!-- Large minimalist profile head & torso crossing waterline -->
      <circle cx="294" cy="116" r="46" fill="{pal["cream"]}"/>
      <path d="M 218 394 L 218 256 A 76 76 0 0 1 370 256 L 370 394 Z" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Tangled glowing tension knot deep inside chest/throat -->
      {halo(294, 286, 68, pal["accent"], 0.45, 0.16)}
      <path d="M 262 288 C 254 246 334 246 326 292 C 318 334 252 322 274 274 C 296 226 338 292 294 316" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
    ''')


def _s046_04(pal: dict) -> str:
    """Finding safety in the body: grounded yoga pose rooted firmly to floor mat."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Warm grounding halo -->
      {halo(400, 214, 152, pal["accent"], 0.4, 0.12)}
      <!-- Yoga mat -->
      <rect x="196" y="362" width="408" height="16" rx="8" fill="{pal["accent"]}"/>
      <!-- Centered calm silhouette (mountain pose with arms softened downward) -->
      <circle cx="400" cy="126" r="24" fill="{pal["cream"]}"/>
      <path d="M 358 262 L 368 184 A 32 32 0 0 1 432 184 L 442 262 Z" fill="{pal["cream"]}"/>
      <rect x="372" y="260" width="22" height="102" rx="8" fill="{pal["cream"]}"/>
      <rect x="406" y="260" width="22" height="102" rx="8" fill="{pal["cream"]}"/>
      <!-- Deep calming grounding anchor curves beneath feet -->
      <path d="M 382 378 Q 348 412 294 416" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.65" stroke-linecap="round"/>
      <path d="M 418 378 Q 452 412 506 416" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.65" stroke-linecap="round"/>
      <path d="M 400 378 L 400 422" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45" stroke-linecap="round"/>
    ''')


def _s046_05(pal: dict) -> str:
    """Relationships heal: calm friend offering steaming cup softens jagged wave."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Shared bench -->
      <rect x="164" y="294" width="472" height="18" rx="6" fill="{pal["cream"]}" opacity="0.85"/>
      <rect x="206" y="312" width="16" height="56" fill="{pal["shadow"]}"/>
      <rect x="578" y="312" width="16" height="56" fill="{pal["shadow"]}"/>
      <!-- Left: Tense silhouette whose wave is calming -->
      {figure(274, 152, pal["soft"], 0.78)}
      <!-- Right: Warm grounded companion -->
      {figure(526, 152, pal["cream"], 0.78)}
      <!-- Warm steaming teacup shared at center -->
      {halo(400, 224, 58, pal["accent"], 0.45, 0.16)}
      <path d="M 378 214 L 422 214 L 416 250 L 384 250 Z" fill="{pal["accent"]}"/>
      <path d="M 420 220 Q 436 220 436 232 Q 436 244 418 244" fill="none" stroke="{pal["accent"]}" stroke-width="4.5"/>
      <path d="M 392 198 Q 388 182 400 172" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 408 198 Q 412 182 404 172" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Wave transforming from jagged (left) to smooth (right) -->
      <polyline points="146,126 168,94 188,144 214,108 240,126" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" opacity="0.6"/>
      <path d="M 240 126 Q 396 86 588 126" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s046_06(pal: dict) -> str:
    """Healing is possible: neuroplastic brain silhouette blossoming with golden branches."""
    return wrap_svg(f'''
      {halo(400, 224, 158, pal["accent"], 0.36, 0.12)}
      <!-- Stylized side brain contour -->
      <path d="M 232 238 C 218 134 316 74 426 88 C 538 102 586 184 556 266 C 536 322 462 332 426 306 L 386 356 L 344 334 L 352 292 C 282 312 242 292 232 238 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Old rigid muted groove -->
      <path d="M 268 232 Q 318 228 358 242" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.5"/>
      <!-- New luminous branching golden pathways -->
      <path d="M 358 242 Q 402 184 468 158" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 404 192 Q 464 212 512 198" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 426 176 Q 438 132 486 126" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 382 224 Q 352 162 316 146" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Glowing synaptic blossoms -->
      <circle cx="468" cy="158" r="10" fill="{pal["accent"]}"/>
      <circle cx="512" cy="198" r="8" fill="{pal["cream"]}"/>
      <circle cx="486" cy="126" r="8" fill="{pal["accent"]}"/>
      <circle cx="316" cy="146" r="9" fill="{pal["cream"]}"/>
      {star4(524, 134, 14, pal["accent"])}
    ''')


def _s046_07(pal: dict) -> str:
    """Silence of the rational brain: MRI scanner ring, dark Broca area, bright fear core."""
    return wrap_svg(f'''
      <!-- MRI scanner circular gantry -->
      <circle cx="400" cy="225" r="176" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="10 8" opacity="0.24"/>
      <circle cx="400" cy="225" r="148" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="5"/>
      <!-- Brain outline centered in scanner -->
      <path d="M 294 226 C 284 148 354 112 426 122 C 504 134 528 198 506 258 C 488 308 424 316 382 292 C 334 308 302 276 294 226 Z"
            fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Left front language area (Broca) dimmed & silent -->
      <circle cx="344" cy="212" r="28" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <line x1="330" y1="212" x2="358" y2="212" stroke="{pal["muted"]}" stroke-width="3" opacity="0.6"/>
      <!-- Deep central fear core (amygdala) blazing intensely -->
      {halo(422, 234, 52, pal["accent"], 0.72, 0.28)}
      <circle cx="422" cy="234" r="22" fill="{pal["accent"]}"/>
      <circle cx="422" cy="234" r="9" fill="{pal["cream"]}"/>
    ''')


def _s046_08(pal: dict) -> str:
    """When the body freezes: crystalline translucent shield encasing a still silhouette."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Looming shadow wave from left -->
      <path d="M 0 92 Q 168 122 256 266 Q 184 376 0 376 Z" fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Translucent hexagonal freeze-prism shield -->
      <polygon points="400,72 528,144 528,302 400,374 272,302 272,144" fill="{pal["cream"]}" fill-opacity="0.14" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <polygon points="400,104 498,160 498,286 400,342 302,286 302,160" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.35"/>
      <!-- Calm still protected figure inside prism -->
      {figure(400, 178, pal["cream"], 0.72, 0.92)}
      <!-- Soft living pilot-light heart pulse inside -->
      {halo(400, 240, 32, pal["accent"], 0.65, 0.24)}
      <circle cx="400" cy="240" r="10" fill="{pal["accent"]}"/>
    ''')


def _s046_09(pal: dict) -> str:
    """Window of tolerance: spiked top band, calm middle wave window, flat bottom band."""
    return wrap_svg(f'''
      <!-- Middle window of tolerance safe band -->
      <rect x="64" y="156" width="672" height="138" rx="14" fill="{pal["accent"]}" opacity="0.12" stroke="{pal["accent"]}" stroke-width="2"/>
      <!-- Dashed threshold lines -->
      <line x1="64" y1="156" x2="736" y2="156" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="6 7" opacity="0.45"/>
      <line x1="64" y1="294" x2="736" y2="294" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="6 7" opacity="0.45"/>
      <!-- Top band: hyperarousal jagged spikes -->
      <polyline points="86,124 128,62 162,138 198,52 242,134 278,66 322,128 364,48 408,136 452,58 494,132 544,64 592,134 646,56 706,122"
                fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Middle band: smooth steady breathing sine wave -->
      <path d="M 86 225 Q 162 182 238 225 T 390 225 T 542 225 T 694 225"
            fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="390" cy="225" r="10" fill="{pal["accent"]}"/>
      <!-- Bottom band: flat shut-down hypoarousal line -->
      <line x1="86" y1="354" x2="706" y2="354" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
      <circle cx="86" cy="354" r="6" fill="{pal["muted"]}"/>
      <circle cx="706" cy="354" r="6" fill="{pal["muted"]}"/>
    ''')


def _s046_10(pal: dict) -> str:
    """Shared rhythm: five figures aligned on a harmonious sweeping wave."""
    figs = "".join(
        figure(140 + i * 130, 168 - int(26 * math.sin(i * 0.78)), pal["accent"] if i == 2 else pal["cream"], 0.62)
        for i in range(5)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Sweeping musical harmony wave connecting all five -->
      <path d="M 84 268 Q 242 184 400 224 T 716 206" fill="none" stroke="{pal["accent"]}" stroke-width="5" opacity="0.72" stroke-linecap="round"/>
      <path d="M 84 294 Q 242 210 400 250 T 716 232" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.35" stroke-linecap="round"/>
      {halo(400, 168, 132, pal["accent"], 0.35, 0.1)}
      {figs}
      <!-- Floating musical note accents above -->
      <circle cx="268" cy="96" r="8" fill="{pal["accent"]}"/>
      <line x1="276" y1="96" x2="276" y2="60" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <circle cx="532" cy="88" r="8" fill="{pal["cream"]}"/>
      <line x1="540" y1="88" x2="540" y2="52" stroke="{pal["cream"]}" stroke-width="3.5"/>
    ''')


def _s046_11(pal: dict) -> str:
    """Writing shapes chaos: tangled scribbles on left page become crisp ordered lines on right."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Open journal spread -->
      <rect x="108" y="88" width="292" height="274" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="400" y="88" width="292" height="274" rx="12" fill="{pal["cream"]}"/>
      <line x1="400" y1="88" x2="400" y2="362" stroke="{pal["shadow"]}" stroke-width="4"/>
      <!-- Left page: tangled dark chaos scribbles -->
      <path d="M 152 246 C 142 134 328 118 282 264 C 242 336 168 184 316 172 C 354 168 332 308 214 294"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" opacity="0.8"/>
      <!-- Right page: neat calm aligned ordered lines -->
      <rect x="438" y="138" width="144" height="10" rx="5" fill="{pal["accent"]}"/>
      <rect x="438" y="172" width="214" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="438" y="198" width="196" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="438" y="224" width="214" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="438" y="250" width="178" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
      {checkmark(626, 308, 22, pal["accent"], pal["cream"])}
    ''')


def _s046_12(pal: dict) -> str:
    """Finding active center: grounded figure pressing firmly against strike pad with force arcs."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Firm grounded active figure pushing forward -->
      {halo(286, 206, 98, pal["accent"], 0.42, 0.14)}
      <circle cx="272" cy="134" r="24" fill="{pal["cream"]}"/>
      <path d="M 224 268 L 246 184 A 28 28 0 0 1 302 184 L 296 268 Z" fill="{pal["cream"]}"/>
      <!-- Wide firm grounded legs -->
      <line x1="250" y1="264" x2="212" y2="372" stroke="{pal["cream"]}" stroke-width="20" stroke-linecap="round"/>
      <line x1="286" y1="264" x2="326" y2="372" stroke="{pal["cream"]}" stroke-width="20" stroke-linecap="round"/>
      <!-- Forward pressing arm -->
      <line x1="292" y1="202" x2="466" y2="202" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
      <!-- Bold impact force arcs -->
      <path d="M 484 148 Q 518 202 484 256" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 508 134 Q 548 202 508 270" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.6" stroke-linecap="round"/>
      <!-- Cushioned strike pad on right -->
      <rect x="536" y="114" width="76" height="204" rx="22" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <rect x="562" y="148" width="24" height="136" rx="8" fill="{pal["accent"]}" opacity="0.35"/>
      <!-- Core strength star -->
      {star4(268, 224, 16, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 57 — I quattro pilastri dell'investimento (William J. Bernstein) — 10 scenes
# ---------------------------------------------------------------------------

def _s057_01(pal: dict) -> str:
    """Four pillars table supporting balanced investment sphere."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Glowing balanced sphere resting atop table -->
      {halo(400, 126, 78, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="126" r="46" fill="{pal["accent"]}"/>
      <circle cx="400" cy="126" r="22" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Solid tabletop -->
      <rect x="114" y="176" width="572" height="24" rx="6" fill="{pal["cream"]}"/>
      <!-- Pillar 1: Theory (bar chart) -->
      <rect x="148" y="200" width="84" height="176" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="166" y="302" width="12" height="44" rx="2" fill="{pal["accent"]}"/>
      <rect x="184" y="274" width="12" height="72" rx="2" fill="{pal["accent"]}"/>
      <rect x="202" y="246" width="12" height="100" rx="2" fill="{pal["cream"]}"/>
      <!-- Pillar 2: History (hourglass) -->
      <rect x="284" y="200" width="84" height="176" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <polygon points="304,244 348,244 326,288" fill="{pal["accent"]}"/>
      <polygon points="304,332 348,332 326,288" fill="{pal["cream"]}"/>
      <!-- Pillar 3: Psychology (calm mind ring) -->
      <rect x="424" y="200" width="84" height="176" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="466" cy="286" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
      <circle cx="466" cy="286" r="8" fill="{pal["cream"]}"/>
      <!-- Pillar 4: Business/costs (coin stack) -->
      <rect x="564" y="200" width="84" height="176" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <ellipse cx="606" cy="322" rx="24" ry="8" fill="{pal["accent"]}"/>
      <ellipse cx="606" cy="304" rx="24" ry="8" fill="{pal["cream"]}"/>
      <ellipse cx="606" cy="286" rx="24" ry="8" fill="{pal["accent"]}"/>
      <ellipse cx="606" cy="268" rx="24" ry="8" fill="{pal["cream"]}"/>
    ''')


def _s057_02(pal: dict) -> str:
    """Risk and return travel together on a precision balance scale."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Central pivot column -->
      <polygon points="400,264 358,384 442,384" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="158" y1="208" x2="642" y2="208" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="400" cy="208" r="14" fill="{pal["accent"]}"/>
      <!-- Left: Heavy faceted risk boulder -->
      <line x1="204" y1="208" x2="204" y2="178" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="154,182 174,116 226,106 258,144 246,182" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Right: Towering gleaming return coins -->
      {halo(596, 136, 76, pal["accent"], 0.42, 0.14)}
      <line x1="596" y1="208" x2="596" y2="182" stroke="{pal["cream"]}" stroke-width="3"/>
      <ellipse cx="596" cy="176" rx="44" ry="12" fill="{pal["accent"]}"/>
      <ellipse cx="596" cy="154" rx="44" ry="12" fill="{pal["cream"]}"/>
      <ellipse cx="596" cy="132" rx="44" ry="12" fill="{pal["accent"]}"/>
      <ellipse cx="596" cy="110" rx="44" ry="12" fill="{pal["cream"]}"/>
    ''')


def _s057_03(pal: dict) -> str:
    """South Sea bubble: steep surge and crash curve catching even brilliant Newton."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Steep historical bubble curve -->
      <path d="M 88 336 Q 238 332 344 236 T 498 76 Q 536 74 568 334 L 716 336"
            fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Shaded interior area -->
      <path d="M 88 336 Q 238 332 344 236 T 498 76 Q 536 74 568 334 L 716 336 L 716 376 L 88 376 Z"
            fill="{pal["shadow"]}" opacity="0.5"/>
      <!-- Early smart exit dot -->
      <circle cx="312" cy="264" r="11" fill="{pal["cream"]}"/>
      <!-- Temptation dashed arc jumping back in right near the peak -->
      <path d="M 312 264 Q 354 112 468 92" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      {halo(498, 76, 48, pal["accent"], 0.65, 0.22)}
      <circle cx="498" cy="76" r="14" fill="{pal["accent"]}"/>
      <!-- Newton apple emblem hovering on left -->
      <circle cx="152" cy="186" r="24" fill="{pal["accent"]}" opacity="0.88"/>
      <line x1="152" y1="162" x2="158" y2="144" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="168" cy="150" rx="12" ry="6" transform="rotate(-24 168 150)" fill="{pal["cream"]}"/>
    ''')


def _s057_04(pal: dict) -> str:
    """Overconfidence bias: cars all crowding into the center 'above average' lane."""
    return wrap_svg(f'''
      <!-- Highway receding lanes -->
      <polygon points="104,450 286,74 514,74 696,450" fill="{pal["shadow"]}" opacity="0.65"/>
      <line x1="104" y1="450" x2="286" y2="74" stroke="{pal["cream"]}" stroke-width="3" opacity="0.3"/>
      <line x1="696" y1="450" x2="514" y2="74" stroke="{pal["cream"]}" stroke-width="3" opacity="0.3"/>
      <line x1="400" y1="74" x2="400" y2="450" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="10 10" opacity="0.28"/>
      <!-- Identical car icons all crowned & believing they are ahead -->
      {halo(400, 146, 42, pal["accent"], 0.4, 0.14)}
      <rect x="372" y="128" width="56" height="34" rx="8" fill="{pal["accent"]}"/>
      <rect x="284" y="214" width="68" height="42" rx="10" fill="{pal["cream"]}"/>
      <rect x="448" y="214" width="68" height="42" rx="10" fill="{pal["cream"]}"/>
      <rect x="206" y="316" width="84" height="50" rx="12" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <rect x="358" y="316" width="84" height="50" rx="12" fill="{pal["accent"]}"/>
      <rect x="510" y="316" width="84" height="50" rx="12" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Tiny identical crowns above each -->
      <polygon points="384,122 392,108 400,118 408,108 416,122" fill="{pal["cream"]}"/>
      <polygon points="384,308 392,294 400,304 408,294 416,308" fill="{pal["cream"]}"/>
    ''')


def _s057_05(pal: dict) -> str:
    """Hidden system costs: 'free' coffee cup atop brochure draining thin coin slices below."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Warm 'free' coffee cup sitting on glossy stack -->
      <path d="M 332 108 L 468 108 L 454 176 Q 450 188 432 188 L 368 188 Q 350 188 346 176 Z" fill="{pal["cream"]}"/>
      <path d="M 464 122 Q 496 122 496 144 Q 496 164 458 164" fill="none" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
      <path d="M 378 88 Q 370 68 382 52" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 406 84 Q 416 64 404 48" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Glossy fee brochure layers underneath being sliced away -->
      <rect x="276" y="196" width="248" height="28" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="276" y="232" width="248" height="28" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <rect x="276" y="268" width="248" height="28" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <rect x="276" y="304" width="248" height="28" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Subtle leaking coins slipping downward -->
      <circle cx="566" cy="246" r="14" fill="{pal["accent"]}"/>
      <circle cx="598" cy="292" r="12" fill="{pal["accent"]}"/>
      <circle cx="628" cy="342" r="10" fill="{pal["accent"]}" opacity="0.72"/>
      <!-- Magnifying glass highlighting hidden cost slices -->
      <circle cx="242" cy="264" r="46" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <line x1="208" y1="298" x2="162" y2="344" stroke="{pal["accent"]}" stroke-width="11" stroke-linecap="round"/>
    ''')


def _s057_06(pal: dict) -> str:
    """Decide the mix and hold steady: minimalist sailboat with locked trim cutting across waves."""
    return wrap_svg(f'''
      <!-- Faint compass rose behind -->
      <circle cx="400" cy="196" r="148" fill="none" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="6 8" opacity="0.2"/>
      <!-- Stylized calm ocean waves -->
      <rect x="0" y="316" width="800" height="134" fill="{pal["shadow"]}" opacity="0.65"/>
      <path d="M 0 316 Q 100 296 200 316 T 400 316 T 600 316 T 800 316" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.7"/>
      <path d="M 0 356 Q 100 338 200 356 T 400 356 T 600 356 T 800 356" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.45"/>
      <!-- Steady sailboat hull & balanced two-sail asset mix -->
      <path d="M 276 284 L 524 284 L 486 332 L 314 332 Z" fill="{pal["cream"]}"/>
      <line x1="400" y1="284" x2="400" y2="86" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Main sail (stocks / growth) -->
      <polygon points="400,96 400,268 514,268" fill="{pal["accent"]}"/>
      <!-- Balanced jib sail (bonds / stability) -->
      <polygon points="390,126 390,268 302,268" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Steady wind arrow flowing right -->
      <line x1="112" y1="168" x2="226" y2="168" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="8 6" opacity="0.5"/>
      <polygon points="242,168 220,156 220,180" fill="{pal["cream"]}" opacity="0.5"/>
    ''')


def _s057_07(pal: dict) -> str:
    """Bonds act as brakes: glowing brake caliper gripping wheel descending safely."""
    return wrap_svg(f'''
      <!-- Steep descending mountain road slope -->
      <line x1="40" y1="88" x2="760" y2="396" stroke="{pal["cream"]}" stroke-width="4" opacity="0.35"/>
      <polygon points="40,88 760,396 760,450 40,450" fill="{pal["shadow"]}" opacity="0.55"/>
      <!-- Large precision car wheel & glowing disc brake -->
      {halo(400, 224, 134, pal["accent"], 0.42, 0.14)}
      <circle cx="400" cy="224" r="108" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="14"/>
      <circle cx="400" cy="224" r="76" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Inner metallic brake rotor -->
      <circle cx="400" cy="224" r="54" fill="none" stroke="{pal["cream"]}" stroke-width="12" opacity="0.65"/>
      <circle cx="400" cy="224" r="16" fill="{pal["cream"]}"/>
      <!-- Glowing gold brake caliper clamping steady on right edge -->
      <path d="M 436 168 A 66 66 0 0 1 466 246 L 444 238 A 44 44 0 0 0 426 184 Z" fill="{pal["accent"]}"/>
      <!-- Subtle steady downward control arcs -->
      <path d="M 272 204 A 132 132 0 0 1 304 128" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>
    ''')


def _s057_08(pal: dict) -> str:
    """Ignore financial media noise: calm reader under protective dome deflecting headlines."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Protective tranquil dome shielding investor -->
      {halo(400, 286, 138, pal["accent"], 0.35, 0.1)}
      <path d="M 244 376 A 156 156 0 0 1 556 376" fill="{pal["shadow"]}" fill-opacity="0.7" stroke="{pal["accent"]}" stroke-width="4"/>
      {figure(400, 232, pal["cream"], 0.72)}
      <!-- Falling chaotic news sheets & sharp alerts bouncing harmlessly off dome -->
      <g opacity="0.68">
        <rect x="136" y="76" width="84" height="58" rx="6" fill="{pal["muted"]}" transform="rotate(-18 178 105)"/>
        <rect x="278" y="42" width="92" height="56" rx="6" fill="{pal["cream"]}" opacity="0.45" transform="rotate(14 324 70)"/>
        <rect x="468" y="52" width="86" height="54" rx="6" fill="{pal["muted"]}" transform="rotate(-12 511 79)"/>
        <rect x="598" y="108" width="82" height="56" rx="6" fill="{pal["cream"]}" opacity="0.38" transform="rotate(20 639 136)"/>
        <!-- Sharp bounce sparks -->
        <line x1="256" y1="184" x2="224" y2="152" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="544" y1="184" x2="576" y2="152" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
    ''')


def _s057_09(pal: dict) -> str:
    """Patience with small neglected companies: giant flashy tower vs steady growing sapling."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Giant hyped spotlight skyscraper -->
      <g transform="translate(114, 72)" opacity="0.65">
        <rect x="34" y="34" width="124" height="270" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="56" y="64" width="24" height="24" rx="3" fill="{pal["cream"]}" opacity="0.4"/>
        <rect x="112" y="64" width="24" height="24" rx="3" fill="{pal["cream"]}" opacity="0.4"/>
        <rect x="56" y="108" width="24" height="24" rx="3" fill="{pal["cream"]}" opacity="0.4"/>
        <rect x="112" y="108" width="24" height="24" rx="3" fill="{pal["cream"]}" opacity="0.4"/>
        <rect x="56" y="152" width="24" height="24" rx="3" fill="{pal["cream"]}" opacity="0.4"/>
        <rect x="112" y="152" width="24" height="24" rx="3" fill="{pal["cream"]}" opacity="0.4"/>
        {star4(96, 12, 16, pal["muted"])}
      </g>
      <!-- RIGHT: Humble sturdy small sapling with deep roots & glowing growth -->
      <g transform="translate(466, 98)">
        {halo(134, 152, 114, pal["accent"], 0.42, 0.14)}
        <!-- Deep root foundation beneath floorline -->
        <path d="M 134 278 Q 108 318 68 332" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M 134 278 Q 160 318 200 332" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <!-- Sturdy modest plant rising smoothly -->
        <line x1="134" y1="278" x2="134" y2="114" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <ellipse cx="96" cy="212" rx="32" ry="15" transform="rotate(-28 96 212)" fill="{pal["cream"]}"/>
        <ellipse cx="172" cy="196" rx="32" ry="15" transform="rotate(28 172 196)" fill="{pal["accent"]}"/>
        <ellipse cx="102" cy="152" rx="28" ry="13" transform="rotate(-26 102 152)" fill="{pal["accent"]}"/>
        <ellipse cx="166" cy="144" rx="28" ry="13" transform="rotate(26 166 144)" fill="{pal["cream"]}"/>
        <circle cx="134" cy="106" r="18" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s057_10(pal: dict) -> str:
    """Simple expected return formula: steady dividend block + modest growth wedge = realistic bar."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Block 1: Dividend yield coins -->
      <g transform="translate(108, 178)">
        <rect x="0" y="76" width="128" height="122" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <ellipse cx="64" cy="166" rx="36" ry="10" fill="{pal["accent"]}"/>
        <ellipse cx="64" cy="144" rx="36" ry="10" fill="{pal["cream"]}"/>
        <ellipse cx="64" cy="122" rx="36" ry="10" fill="{pal["accent"]}"/>
      </g>
      <!-- Geometric plus sign -->
      <g transform="translate(268, 286)">
        <rect x="16" y="0" width="12" height="44" rx="4" fill="{pal["cream"]}"/>
        <rect x="0" y="16" width="44" height="12" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Block 2: Historical dividend growth -->
      <g transform="translate(342, 178)">
        <rect x="0" y="54" width="128" height="144" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <polyline points="22,164 54,136 82,144 106,96" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="106" cy="96" r="7" fill="{pal["cream"]}"/>
      </g>
      <!-- Geometric equals sign -->
      <g transform="translate(502, 290)">
        <rect x="0" y="0" width="42" height="11" rx="4" fill="{pal["cream"]}"/>
        <rect x="0" y="22" width="42" height="11" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Combined grounded realistic return tower -->
      {halo(638, 206, 86, pal["accent"], 0.42, 0.14)}
      <g transform="translate(574, 114)">
        <rect x="0" y="140" width="128" height="122" rx="10" fill="{pal["cream"]}"/>
        <rect x="0" y="22" width="128" height="112" rx="10" fill="{pal["accent"]}"/>
        {checkmark(64, 78, 22, pal["cream"], pal["shadow"])}
      </g>
    ''')


SCENES_BY_BOOK = {
    17: [
        _s017_01, _s017_02, _s017_03, _s017_04, _s017_05,
        _s017_06, _s017_07, _s017_08, _s017_09,
    ],
    27: [
        _s027_01, _s027_02, _s027_03, _s027_04, _s027_05,
        _s027_06, _s027_07, _s027_08, _s027_09,
    ],
    36: [
        _s036_01, _s036_02, _s036_03, _s036_04, _s036_05,
        _s036_06, _s036_07, _s036_08, _s036_09,
    ],
    46: [
        _s046_01, _s046_02, _s046_03, _s046_04, _s046_05, _s046_06,
        _s046_07, _s046_08, _s046_09, _s046_10, _s046_11, _s046_12,
    ],
    57: [
        _s057_01, _s057_02, _s057_03, _s057_04, _s057_05,
        _s057_06, _s057_07, _s057_08, _s057_09, _s057_10,
    ],
}
