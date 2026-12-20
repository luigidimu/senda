"""Bespoke editorial 16:9 SVG story scenes for batch 5D (6 books, 45 scenes).

Books:
- 70:  Range. Perché i generalisti trionfano in un mondo di specialisti (10)
- 98:  Team of Teams (7)
- 115: La guerra dell'arte (7)
- 130: Built to Move (7)
- 149: Come funziona davvero il mondo (7)
- 169: How to Take Smart Notes (7)
"""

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


# =============================================================================
# Book 70 — Range (David Epstein) — 10 scenes
# =============================================================================

def _s070_01(pal: dict) -> str:
    """Tiger vs Roger: narrow single golf lane vs wide fan of diverse sports."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Narrow tunnel lane + golf club & ball on tee -->
      <polygon points="150,70 250,70 226,376 174,376" fill="{pal["muted"]}" opacity="0.18"/>
      <line x1="150" y1="70" x2="174" y2="376" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.5"/>
      <line x1="250" y1="70" x2="226" y2="376" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.5"/>
      <!-- Flagstick far back -->
      <line x1="200" y1="92" x2="200" y2="176" stroke="{pal["cream"]}" stroke-width="3" opacity="0.6"/>
      <polygon points="200,92 234,108 200,124" fill="{pal["muted"]}"/>
      <!-- Golf club + tee + ball -->
      <path d="M 160 198 L 194 334 Q 198 344 218 342 L 228 336" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="196,356 204,356 200,374" fill="{pal["cream"]}" opacity="0.7"/>
      <circle cx="200" cy="346" r="10" fill="{pal["cream"]}"/>
      <!-- RIGHT: Radiating fan of diverse sports -->
      <path d="M 600 330 L 456 164 A 220 220 0 0 1 744 164 Z" fill="{pal["accent"]}" opacity="0.11"/>
      {halo(600, 178, 72, pal["accent"], 0.48, 0.16)}
      <!-- Diverse ball icons on arc -->
      <!-- Ski poles far left -->
      <line x1="472" y1="194" x2="518" y2="274" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="486" y1="184" x2="532" y2="264" stroke="{pal["soft"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Swim wave left-mid -->
      <path d="M 508 134 Q 524 118 540 134 T 572 134" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Soccer ball -->
      <circle cx="524" cy="240" r="21" fill="{pal["cream"]}"/>
      <polygon points="524,228 534,235 530,247 518,247 514,235" fill="{pal["shadow"]}"/>
      <!-- Basketball -->
      <circle cx="676" cy="240" r="22" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <path d="M 654 240 H 698 M 676 218 V 262" stroke="{pal["shadow"]}" stroke-width="2.2"/>
      <!-- Handball -->
      <circle cx="696" cy="148" r="16" fill="{pal["cream"]}" opacity="0.88"/>
      <circle cx="696" cy="148" r="7" fill="{pal["shadow"]}" opacity="0.4"/>
      <!-- Central Tennis Racket + glowing ball -->
      <g transform="translate(600, 176) rotate(-18)">
        <ellipse cx="0" cy="-24" rx="34" ry="44" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="6"/>
        <line x1="-20" y1="-44" x2="20" y2="-44" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.5"/>
        <line x1="-28" y1="-24" x2="28" y2="-24" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.5"/>
        <line x1="-20" y1="-4" x2="20" y2="-4" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.5"/>
        <line x1="-12" y1="-60" x2="-12" y2="12" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.5"/>
        <line x1="12" y1="-60" x2="12" y2="12" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.5"/>
        <rect x="-5" y="18" width="10" height="72" rx="4" fill="{pal["cream"]}"/>
      </g>
      <circle cx="634" cy="128" r="14" fill="{pal["accent"]}"/>
      <path d="M 624 118 Q 634 128 624 138" fill="none" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Base pedestal -->
      <circle cx="600" cy="336" r="18" fill="{pal["accent"]}"/>
      {star4(600, 90, 11, pal["cream"])}
    ''')


def _s070_02(pal: dict) -> str:
    """Kind vs wicked environments: rigid chessboard vs shifting terrain."""
    sq = []
    for r in range(4):
        for c in range(4):
            col = pal["cream"] if (r + c) % 2 == 0 else pal["shadow"]
            op = "0.78" if (r + c) % 2 == 0 else "0.9"
            sq.append(
                f'<rect x="{96 + c * 52}" y="{134 + r * 52}" width="52" height="52" fill="{col}" opacity="{op}"/>'
            )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Rigid chessboard (kind environment) -->
      <rect x="86" y="124" width="228" height="228" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      {"".join(sq)}
      <!-- Crisp chess piece (pawn/rook silhouette) -->
      <g transform="translate(200, 224)">
        <circle cx="0" cy="-36" r="16" fill="{pal["accent"]}" stroke="{pal["shadow"]}" stroke-width="2"/>
        <path d="M -14 -18 L 14 -18 L 22 36 L -22 36 Z" fill="{pal["accent"]}" stroke="{pal["shadow"]}" stroke-width="2"/>
        <rect x="-28" y="34" width="56" height="10" rx="4" fill="{pal["shadow"]}"/>
      </g>
      <!-- RIGHT: Shifting wicked environment -->
      <path d="M 432 294 Q 496 248 564 282 T 736 246 L 736 376 L 432 376 Z" fill="{pal["shadow"]}" opacity="0.65"/>
      <path d="M 432 246 Q 510 198 598 232 T 744 190" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="7 6" opacity="0.6"/>
      <path d="M 442 184 Q 528 228 624 148 T 744 134" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Curving fog ribbons -->
      <rect x="466" y="110" width="96" height="14" rx="7" fill="{pal["cream"]}" opacity="0.16"/>
      <rect x="612" y="84" width="110" height="12" rx="6" fill="{pal["cream"]}" opacity="0.14"/>
      <rect x="492" y="318" width="140" height="14" rx="7" fill="{pal["cream"]}" opacity="0.12"/>
      <!-- Branching unpredictable paths from explorer dot -->
      <circle cx="484" cy="274" r="12" fill="{pal["cream"]}"/>
      <path d="M 496 274 Q 560 220 622 252 Q 664 274 714 202" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 496 274 Q 544 168 614 148" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.7"/>
      <path d="M 496 274 Q 576 312 664 316" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.65"/>
      <!-- Spinning/tilted compass ring -->
      {halo(688, 128, 42, pal["accent"], 0.45, 0.14)}
      <circle cx="688" cy="128" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <polygon points="688,108 695,128 688,148 681,128" fill="{pal["accent"]}" transform="rotate(34 688 128)"/>
      <circle cx="716" cy="200" r="8" fill="{pal["accent"]}"/>
    ''')


def _s070_03(pal: dict) -> str:
    """Sampling period: winding trail of 4 stops leading to glowing easel."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Soft distant hill bands -->
      <path d="M 40 376 Q 210 286 380 340 T 760 290 L 760 376 Z" fill="{pal["shadow"]}" opacity="0.45"/>
      <!-- Winding stepping trail -->
      <path d="M 104 318 C 176 232 232 346 318 264 C 396 190 456 312 536 238 C 578 200 612 204 652 210"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 9" stroke-linecap="round"/>
      <!-- Stop 1: Art gallery frame -->
      <g transform="translate(106, 260)">
        <rect x="-34" y="-44" width="68" height="54" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-24" y="-34" width="48" height="34" fill="{pal["muted"]}" opacity="0.5"/>
        <circle cx="0" cy="-17" r="9" fill="{pal["cream"]}" opacity="0.7"/>
        <circle cx="0" cy="48" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Stop 2: Open book (teaching) -->
      <g transform="translate(248, 224)">
        <path d="M -38 -16 Q -18 -26 0 -16 Q 18 -26 38 -16 L 38 22 Q 18 12 0 22 Q -18 12 -38 22 Z"
              fill="{pal["cream"]}" opacity="0.88" stroke="{pal["shadow"]}" stroke-width="2"/>
        <line x1="0" y1="-16" x2="0" y2="22" stroke="{pal["shadow"]}" stroke-width="2.5"/>
        <circle cx="0" cy="52" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Stop 3: Chapel arch (theology) -->
      <g transform="translate(384, 178)">
        <path d="M -28 24 L -28 -12 A 28 28 0 0 1 28 -12 L 28 24 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="0" y1="-52" x2="0" y2="-32" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="-10" y1="-44" x2="10" y2="-44" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="0" cy="56" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Stop 4: Mine lantern -->
      <g transform="translate(504, 248)">
        <rect x="-20" y="-22" width="40" height="44" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="0" cy="0" r="11" fill="{pal["accent_soft"]}"/>
        <path d="M -14 -22 A 14 14 0 0 1 14 -22" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="0" cy="48" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Final Destination: Glowing Easel + Sunflower Palette -->
      <g transform="translate(656, 206)">
        {halo(0, -18, 92, pal["accent"], 0.45, 0.16)}
        <!-- Easel legs -->
        <line x1="-38" y1="36" x2="-58" y2="162" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="38" y1="36" x2="58" y2="162" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="0" y1="-88" x2="0" y2="162" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Canvas -->
        <rect x="-56" y="-82" width="112" height="122" rx="6" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Stylized sun/sunflower painting -->
        <circle cx="0" cy="-24" r="30" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-24" r="14" fill="{pal["shadow"]}"/>
        <path d="M -42 26 Q -12 -4 14 16 T 46 8 L 46 34 L -42 34 Z" fill="{pal["bg_mid"]}"/>
        <!-- Painter palette at bottom -->
        <ellipse cx="-52" cy="96" rx="28" ry="18" fill="{pal["cream"]}" transform="rotate(-18 -52 96)"/>
        <circle cx="-62" cy="92" r="4" fill="{pal["accent"]}"/>
        <circle cx="-48" cy="86" r="4" fill="{pal["bg_mid"]}"/>
        <circle cx="-38" cy="98" r="4" fill="{pal["accent_soft"]}"/>
      </g>
      {star4(656, 86, 12, pal["cream"])}
    ''')


def _s070_04(pal: dict) -> str:
    """Reasoning by analogy: Kepler's Sun orbit linked to magnet, prism, geometry."""
    return wrap_svg(f'''
      <!-- Outer celestial orbit ring -->
      <ellipse cx="400" cy="225" rx="236" ry="112" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.34" transform="rotate(-10 400 225)"/>
      <ellipse cx="400" cy="225" rx="160" ry="72" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2.2" opacity="0.45" transform="rotate(-10 400 225)"/>
      <!-- Connector lines to 3 analogies -->
      <line x1="400" y1="225" x2="152" y2="122" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.72"/>
      <line x1="400" y1="225" x2="652" y2="122" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.72"/>
      <line x1="400" y1="225" x2="400" y2="368" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.72"/>
      <!-- Center: Sun + orbiting planets -->
      {halo(400, 225, 86, pal["accent"], 0.45, 0.18)}
      <circle cx="400" cy="225" r="44" fill="{pal["accent"]}"/>
      <circle cx="400" cy="225" r="30" fill="{pal["cream"]}" opacity="0.28"/>
      <!-- Orbiting planets -->
      <circle cx="560" cy="196" r="14" fill="{pal["cream"]}"/>
      <circle cx="242" cy="256" r="11" fill="{pal["accent_soft"]}"/>
      <circle cx="496" cy="296" r="9" fill="{pal["muted"]}"/>
      <!-- Analogy 1 (Top Left): Horseshoe magnet -->
      <g transform="translate(152, 122)">
        <circle cx="0" cy="0" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M -22 -12 L -22 10 A 22 22 0 0 0 22 10 L 22 -12" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="butt"/>
        <rect x="-29" y="-22" width="14" height="12" fill="{pal["cream"]}"/>
        <rect x="15" y="-22" width="14" height="12" fill="{pal["cream"]}"/>
        <path d="M -18 -30 Q 0 -46 18 -30" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="3 4" opacity="0.7"/>
      </g>
      <!-- Analogy 2 (Top Right): Light prism/rays -->
      <g transform="translate(652, 122)">
        <circle cx="0" cy="0" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="-42" y1="0" x2="-12" y2="0" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="0,-28 28,22 -28,22" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
        <line x1="16" y1="0" x2="44" y2="-16" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="18" y1="6" x2="44" y2="6" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="14" y1="12" x2="42" y2="26" stroke="{pal["accent_soft"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Analogy 3 (Bottom): Inscribed geometry triangle/circle -->
      <g transform="translate(400, 368)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="0" cy="0" r="30" fill="none" stroke="{pal["accent"]}" stroke-width="2.2"/>
        <polygon points="0,-30 26,15 -26,15" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="0" cy="0" r="10" fill="{pal["accent_soft"]}" opacity="0.6"/>
      </g>
      {star4(278, 96, 9, pal["cream"])}
      {star4(528, 342, 10, pal["accent"])}
    ''')


def _s070_05(pal: dict) -> str:
    """Outsiders solve problems: walled specialists inside vs bright outsider with key."""
    specialists = [(322, 162), (478, 162), (322, 290), (478, 290)]
    heads = "".join(
        f'<g opacity="0.55">'
        f'<circle cx="{x}" cy="{y}" r="16" fill="{pal["muted"]}"/>'
        f'<rect x="{x - 18}" y="{y + 20}" width="36" height="22" rx="10" fill="{pal["muted"]}"/>'
        f'</g>'
        for x, y in specialists
    )
    return wrap_svg(f'''
      <!-- Walled circular specialist enclosure with gap on the left -->
      <path d="M 278 134 A 158 158 0 1 1 278 316" fill="none" stroke="{pal["muted"]}" stroke-width="14" stroke-linecap="round" opacity="0.55"/>
      <path d="M 298 150 A 132 132 0 1 1 298 300" fill="{pal["shadow"]}" opacity="0.5"/>
      <!-- Locked central puzzle cube -->
      {halo(400, 225, 68, pal["accent"], 0.45, 0.14)}
      <polygon points="400,174 446,198 446,252 400,276 354,252 354,198" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="400" y1="174" x2="400" y2="276" stroke="{pal["muted"]}" stroke-width="2" opacity="0.6"/>
      <line x1="354" y1="198" x2="400" y2="224" stroke="{pal["muted"]}" stroke-width="2" opacity="0.6"/>
      <line x1="446" y1="198" x2="400" y2="224" stroke="{pal["muted"]}" stroke-width="2" opacity="0.6"/>
      <!-- Specialists staring in circles -->
      {heads}
      <!-- Outsider approaching from outside gap on left -->
      {figure(118, 174, pal["cream"], 0.96)}
      <!-- Glowing beam & key entering straight through the open gap -->
      <line x1="158" y1="225" x2="366" y2="225" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 7" stroke-linecap="round"/>
      <!-- Key icon -->
      <g transform="translate(226, 225)">
        <circle cx="-16" cy="0" r="16" fill="{pal["accent"]}"/>
        <circle cx="-16" cy="0" r="6" fill="{pal["shadow"]}"/>
        <rect x="0" y="-4" width="44" height="8" rx="3" fill="{pal["accent"]}"/>
        <rect x="26" y="4" width="7" height="12" rx="2" fill="{pal["accent"]}"/>
        <rect x="37" y="4" width="7" height="9" rx="2" fill="{pal["accent"]}"/>
      </g>
      <!-- Keyhole spark at center cube -->
      <circle cx="400" cy="225" r="14" fill="{pal["accent"]}"/>
      {star4(400, 148, 12, pal["cream"])}
    ''')


def _s070_06(pal: dict) -> str:
    """Slow learning, better recall: monotonous stack vs varied interleaved staircase."""
    blocks = "".join(
        f'<rect x="116" y="{318 - i * 28}" width="168" height="22" rx="4" fill="{pal["muted"]}" opacity="{0.75 - i * 0.08:.2f}"/>'
        for i in range(6)
    )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Monotonous repetitive identical blocks + crumbling edge -->
      {blocks}
      <!-- Broken flat arrow going nowhere -->
      <line x1="146" y1="138" x2="254" y2="138" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <line x1="238" y1="120" x2="274" y2="156" stroke="{pal["cream"]}" stroke-width="4" opacity="0.5"/>
      <line x1="274" y1="120" x2="238" y2="156" stroke="{pal["cream"]}" stroke-width="4" opacity="0.5"/>
      <!-- RIGHT: Interleaved diverse shapes building sturdy ascending stairs -->
      <!-- Step 1: Circle -->
      <rect x="444" y="320" width="72" height="46" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="480" cy="343" r="13" fill="{pal["accent"]}"/>
      <!-- Step 2: Triangle -->
      <rect x="520" y="274" width="72" height="92" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <polygon points="556,294 574,324 538,324" fill="{pal["cream"]}"/>
      <!-- Step 3: Diamond -->
      <rect x="596" y="228" width="72" height="138" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <polygon points="632,248 648,266 632,284 616,266" fill="{pal["accent_soft"]}"/>
      <!-- Step 4: Hexagon -->
      <rect x="672" y="182" width="72" height="184" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="708,198 724,207 724,225 708,234 692,225 692,207" fill="{pal["accent"]}"/>
      <!-- Ascending luminous arc + star summit -->
      <path d="M 468 292 Q 574 176 708 124" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7" stroke-linecap="round"/>
      {halo(708, 120, 42, pal["accent"], 0.48, 0.16)}
      {star4(708, 120, 20, pal["accent"])}
    ''')


def _s070_07(pal: dict) -> str:
    """Drop your tools: Mann Gulch slope with rising flames, dropped axe, free climber."""
    return wrap_svg(f'''
      <!-- Dramatic diagonal mountainside rising left-to-right -->
      <polygon points="40,396 760,116 760,416 40,416" fill="{pal["shadow"]}"/>
      <line x1="40" y1="396" x2="760" y2="116" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      <!-- Warm stylized fire flames surging on left slope -->
      <g transform="translate(116, 360)">
        <path d="M -52 24 C -62 -28 -22 -54 -14 -88 C 6 -58 2 -26 24 -42 C 28 -78 52 -100 58 -122 C 74 -70 86 -20 68 24 Z"
              fill="{pal["accent"]}" opacity="0.86"/>
        <path d="M -26 24 C -30 -12 -6 -28 4 -52 C 18 -24 38 -12 36 24 Z" fill="{pal["cream"]}" opacity="0.72"/>
      </g>
      <!-- Dropped heavy axe & coiled pack left behind on the ground -->
      <g transform="translate(318, 286) rotate(-22)" opacity="0.75">
        <rect x="-46" y="-5" width="84" height="10" rx="4" fill="{pal["muted"]}"/>
        <path d="M 26 -24 L 46 -18 L 46 22 L 24 28 Q 32 2 26 -24 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Abandoned backpack outline -->
      <g transform="translate(394, 252) rotate(-22)" opacity="0.6">
        <rect x="-18" y="-24" width="36" height="44" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-18" y1="-6" x2="18" y2="-6" stroke="{pal["muted"]}" stroke-width="2.5"/>
      </g>
      <!-- Unburdened agile silhouette sprinting upward toward safe summit -->
      {halo(618, 128, 72, pal["accent"], 0.4, 0.14)}
      <g transform="translate(578, 146) rotate(-20)">
        <circle cx="0" cy="-24" r="14" fill="{pal["cream"]}"/>
        <path d="M -10 -8 L 12 -4 L 4 28 L -14 24 Z" fill="{pal["cream"]}"/>
        <line x1="-4" y1="22" x2="-24" y2="54" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <line x1="6" y1="22" x2="26" y2="48" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <line x1="6" y1="-2" x2="28" y2="-16" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
      <!-- Safe summit beacon -->
      {star4(696, 86, 16, pal["accent"])}
      <line x1="454" y1="226" x2="532" y2="196" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
    ''')


def _s070_08(pal: dict) -> str:
    """Fox vs Hedgehog: rigid spiky circle missing vs agile fox hitting multiple stars."""
    spikes = []
    for i in range(12):
        import math
        ang = math.radians(i * 30)
        x1 = 198 + 58 * math.cos(ang)
        y1 = 232 + 58 * math.sin(ang)
        x2 = 198 + 82 * math.cos(ang)
        y2 = 232 + 82 * math.sin(ang)
        spikes.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Rigid hedgehog ball + single stiff arrow missing far target -->
      {"".join(spikes)}
      <circle cx="198" cy="232" r="56" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <circle cx="220" cy="222" r="5" fill="{pal["cream"]}" opacity="0.7"/>
      <!-- Stiff single line arrow straight up missing target -->
      <line x1="198" y1="146" x2="198" y2="76" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="198,64 186,86 210,86" fill="{pal["muted"]}"/>
      <circle cx="308" cy="108" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <!-- RIGHT: Minimalist geometric fox head + fanned radar arcs hitting 4 targets -->
      <path d="M 556 266 L 520 176 L 568 208 L 600 198 L 632 208 L 680 176 L 644 266 L 600 310 Z"
            fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="2" stroke-linejoin="round"/>
      <polygon points="556,266 600,310 644,266 600,248" fill="{pal["accent"]}"/>
      <circle cx="600" cy="306" r="8" fill="{pal["shadow"]}"/>
      <circle cx="576" cy="242" r="5" fill="{pal["shadow"]}"/>
      <circle cx="624" cy="242" r="5" fill="{pal["shadow"]}"/>
      <!-- Fan sightlines hitting glowing star targets -->
      <path d="M 600 248 L 468 118" fill="none" stroke="{pal["accent"]}" stroke-width="2.8" stroke-dasharray="6 6"/>
      <path d="M 600 248 L 548 86" fill="none" stroke="{pal["accent"]}" stroke-width="2.8" stroke-dasharray="6 6"/>
      <path d="M 600 248 L 656 88" fill="none" stroke="{pal["accent"]}" stroke-width="2.8" stroke-dasharray="6 6"/>
      <path d="M 600 248 L 732 132" fill="none" stroke="{pal["accent"]}" stroke-width="2.8" stroke-dasharray="6 6"/>
      {star4(468, 118, 16, pal["accent"])}
      {star4(548, 86, 13, pal["cream"])}
      {star4(656, 88, 16, pal["accent"])}
      {star4(732, 132, 13, pal["cream"])}
    ''')


def _s070_09(pal: dict) -> str:
    """Changing path isn't failure: dead-end brick wall vs open golden sunrise fork."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Straight dim path hitting brick dead-end wall -->
      <rect x="86" y="294" width="290" height="24" rx="4" fill="{pal["muted"]}" opacity="0.38"/>
      <!-- Brick wall blocking straight path -->
      <g transform="translate(362, 174)">
        <rect x="0" y="0" width="28" height="162" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="0" y1="32" x2="28" y2="32" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="0" y1="64" x2="28" y2="64" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="0" y1="96" x2="28" y2="96" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="0" y1="128" x2="28" y2="128" stroke="{pal["muted"]}" stroke-width="2"/>
      </g>
      <!-- Cross mark by wall -->
      <line x1="312" y1="240" x2="342" y2="270" stroke="{pal["cream"]}" stroke-width="4" opacity="0.45"/>
      <line x1="342" y1="240" x2="312" y2="270" stroke="{pal["cream"]}" stroke-width="4" opacity="0.45"/>
      <!-- Luminous curved detour branching up and over hills -->
      <path d="M 104 306 C 218 306 238 140 420 144 C 520 146 576 218 686 196"
            fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <path d="M 104 306 C 218 306 238 140 420 144 C 520 146 576 218 686 196"
            fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="8 10" stroke-linecap="round" opacity="0.65"/>
      <!-- Rolling horizon hills + radiant sunrise arch at destination -->
      <path d="M 454 376 Q 576 246 760 326 L 760 376 Z" fill="{pal["shadow"]}" opacity="0.55"/>
      {halo(688, 194, 84, pal["accent"], 0.48, 0.18)}
      <circle cx="688" cy="194" r="40" fill="{pal["accent"]}"/>
      <circle cx="688" cy="194" r="24" fill="{pal["cream"]}" opacity="0.3"/>
      <!-- Moving silhouette heading along the curved detour -->
      <circle cx="242" cy="212" r="14" fill="{pal["cream"]}"/>
      {star4(514, 98, 12, pal["cream"])}
    ''')


def _s070_10(pal: dict) -> str:
    """Amateur spirit: sticky tape lifting glowing hexagonal graphene sheet off graphite."""
    hexes = []
    for row in range(3):
        for col in range(4):
            cx = 368 + col * 34 + (17 if row % 2 else 0)
            cy = 148 + row * 28
            hexes.append(
                f'<polygon points="{cx},{cy - 14} {cx + 12},{cy - 7} {cx + 12},{cy + 7} '
                f'{cx},{cy + 14} {cx - 12},{cy + 7} {cx - 12},{cy - 7}" '
                f'fill="none" stroke="{pal["accent"]}" stroke-width="2.6"/>'
            )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Lab tabletop surface -->
      <rect x="96" y="316" width="608" height="18" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Dark layered graphite block on table -->
      <polygon points="184,264 334,264 366,294 216,294" fill="{pal["muted"]}" opacity="0.65"/>
      <rect x="184" y="294" width="150" height="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <polygon points="334,264 366,294 366,316 334,316" fill="{pal["bg_dark"]}"/>
      <!-- Glowing floating hexagonal graphene honeycomb layer lifted upward -->
      {halo(420, 174, 114, pal["accent"], 0.44, 0.14)}
      <g transform="rotate(-12 420 174)">
        {"".join(hexes)}
      </g>
      <!-- Playful adhesive tape strip arching over and lifting the sheet -->
      <path d="M 272 280 Q 344 102 528 118 L 544 152 Q 368 136 296 286 Z"
            fill="{pal["cream"]}" opacity="0.28" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Tape dispenser roll on right -->
      <g transform="translate(612, 260)">
        <circle cx="0" cy="0" r="52" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="22" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-22" y1="-44" x2="-82" y2="-112" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 5" opacity="0.6"/>
      </g>
      <!-- Nobel spark accents -->
      {star4(420, 68, 16, pal["accent"])}
      {star4(526, 78, 11, pal["cream"])}
      {star4(302, 116, 10, pal["accent_soft"])}
    ''')


# =============================================================================
# Book 98 — Team of Teams (Stanley McChrystal) — 7 scenes
# =============================================================================

def _s098_01(pal: dict) -> str:
    """Complicated (engine gears) vs Complex (organic city traffic network)."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Orderly mechanical engine gears inside rigid housing -->
      <rect x="78" y="102" width="244" height="232" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      {gear(164, 186, 56, 44, 10, pal["cream"], pal["shadow"], pal["muted"])}
      {gear(248, 256, 46, 36, 8, pal["accent_soft"], pal["shadow"], pal["cream"])}
      {gear(136, 286, 28, 21, 6, pal["muted"], pal["shadow"], "")}
      <!-- RIGHT: Organic swirling city traffic node network -->
      <circle cx="600" cy="218" r="126" fill="{pal["shadow"]}" opacity="0.5"/>
      <path d="M 484 154 Q 546 210 600 138 T 718 192" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 476 266 Q 554 198 634 268 T 722 284" fill="none" stroke="{pal["cream"]}" stroke-width="3.2" stroke-linecap="round" opacity="0.72"/>
      <path d="M 526 312 Q 600 220 676 116" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <path d="M 518 118 Q 612 248 684 316" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.45"/>
      {halo(600, 218, 44, pal["accent"], 0.55, 0.2)}
      <circle cx="600" cy="218" r="14" fill="{pal["accent"]}"/>
      <circle cx="484" cy="154" r="9" fill="{pal["cream"]}"/>
      <circle cx="718" cy="192" r="9" fill="{pal["cream"]}"/>
      <circle cx="476" cy="266" r="9" fill="{pal["accent_soft"]}"/>
      <circle cx="676" cy="116" r="10" fill="{pal["accent"]}"/>
      <circle cx="526" cy="312" r="8" fill="{pal["cream"]}"/>
      <circle cx="684" cy="316" r="9" fill="{pal["accent_soft"]}"/>
    ''')


def _s098_02(pal: dict) -> str:
    """Efficient yet slow pyramid hierarchy vs fast decentralized network."""
    nodes_r = [(502, 146), (622, 118), (704, 198), (528, 266), (656, 294), (600, 206)]
    edges_r = [(0, 1), (1, 2), (0, 5), (1, 5), (2, 5), (3, 5), (4, 5), (0, 3), (2, 4), (3, 4)]
    lines_r = "".join(
        f'<line x1="{nodes_r[a][0]}" y1="{nodes_r[a][1]}" x2="{nodes_r[b][0]}" y2="{nodes_r[b][1]}" '
        f'stroke="{pal["accent"]}" stroke-width="2.8" opacity="0.72"/>'
        for a, b in edges_r
    )
    dots_r = "".join(
        f'<circle cx="{x}" cy="{y}" r="{15 if i == 5 else 11}" fill="{pal["accent"] if i == 5 else pal["cream"]}"/>'
        for i, (x, y) in enumerate(nodes_r)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Tall rigid pyramid hierarchy (slow zig-zag bottleneck) -->
      <line x1="200" y1="108" x2="128" y2="212" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="200" y1="108" x2="272" y2="212" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="128" y1="212" x2="88" y2="316" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="128" y1="212" x2="168" y2="316" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="272" y1="212" x2="232" y2="316" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="272" y1="212" x2="312" y2="316" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="200" cy="108" r="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <circle cx="128" cy="212" r="14" fill="{pal["muted"]}"/>
      <circle cx="272" cy="212" r="14" fill="{pal["muted"]}"/>
      <circle cx="88" cy="316" r="11" fill="{pal["muted"]}" opacity="0.7"/>
      <circle cx="168" cy="316" r="11" fill="{pal["muted"]}" opacity="0.7"/>
      <circle cx="232" cy="316" r="11" fill="{pal["muted"]}" opacity="0.7"/>
      <circle cx="312" cy="316" r="11" fill="{pal["muted"]}" opacity="0.7"/>
      <!-- Slow dashed zig-zag arrow stuck going up and down -->
      <polyline points="88,292 114,196 184,96" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.5"/>
      <!-- RIGHT: Fast decentralized mesh network -->
      {halo(600, 206, 124, pal["accent"], 0.36, 0.12)}
      {lines_r}
      {dots_r}
      {star4(698, 108, 12, pal["accent"])}
    ''')


def _s098_03(pal: dict) -> str:
    """Team of teams: three tight squads unified inside one overlapping glowing ring."""
    clusters = [(256, 266), (400, 146), (544, 266)]
    inner_links = []
    for cx, cy in clusters:
        pts = [(cx - 32, cy + 16), (cx + 32, cy + 16), (cx, cy - 28)]
        for a, b in [(0, 1), (1, 2), (2, 0)]:
            inner_links.append(
                f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="{pal["cream"]}" stroke-width="2.8" opacity="0.82"/>'
            )
    # Cross-team glowing bridges
    bridges = (
        f'<line x1="288" y1="252" x2="368" y2="162" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>'
        f'<line x1="432" y1="162" x2="512" y2="252" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>'
        f'<line x1="288" y1="282" x2="512" y2="282" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>'
    )
    pods = []
    for cx, cy in clusters:
        pods.append(f'<circle cx="{cx}" cy="{cy}" r="66" fill="{pal["shadow"]}" fill-opacity="0.65" stroke="{pal["cream"]}" stroke-width="2.5"/>')
        for px, py in [(cx - 32, cy + 16), (cx + 32, cy + 16), (cx, cy - 28)]:
            pods.append(f'<circle cx="{px}" cy="{py}" r="11" fill="{pal["cream"]}"/>')
    return wrap_svg(f'''
      <!-- Unified outer glowing Team-of-Teams ring -->
      <circle cx="400" cy="226" r="184" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 9" opacity="0.65"/>
      <circle cx="400" cy="226" r="144" fill="{pal["accent"]}" opacity="0.08"/>
      {bridges}
      {"".join(pods)}
      {"".join(inner_links)}
      {halo(400, 226, 26, pal["accent"], 0.6, 0.25)}
      <circle cx="400" cy="226" r="10" fill="{pal["accent"]}"/>
    ''')


def _s098_04(pal: dict) -> str:
    """Open briefing for all: central screen broadcasting waves to semicircle of listeners."""
    listeners = []
    for i in range(7):
        import math
        ang = math.radians(200 + i * 23.3)
        lx = 400 + 264 * math.cos(ang)
        ly = 232 - 122 * math.sin(ang)
        listeners.append(
            f'<g>'
            f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="13" fill="{pal["cream"] if i % 2 == 0 else pal["accent_soft"]}"/>'
            f'<path d="M {lx - 18:.1f} {ly + 32:.1f} A 18 18 0 0 1 {lx + 18:.1f} {ly + 32:.1f} Z" fill="{pal["cream"] if i % 2 == 0 else pal["accent_soft"]}"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Concentric broadcast waves radiating outward -->
      <circle cx="400" cy="148" r="118" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.5"/>
      <circle cx="400" cy="148" r="176" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.38"/>
      <circle cx="400" cy="148" r="236" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 9" opacity="0.22"/>
      <!-- Giant glowing central briefing screen -->
      {halo(400, 148, 92, pal["accent"], 0.45, 0.16)}
      <rect x="288" y="84" width="224" height="128" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Simple abstract map/network inside screen -->
      <polyline points="322,164 366,128 418,154 476,118" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <circle cx="322" cy="164" r="6" fill="{pal["accent"]}"/>
      <circle cx="366" cy="128" r="6" fill="{pal["cream"]}"/>
      <circle cx="418" cy="154" r="6" fill="{pal["accent"]}"/>
      <circle cx="476" cy="118" r="6" fill="{pal["cream"]}"/>
      <!-- Stand pillar -->
      <rect x="392" y="212" width="16" height="32" fill="{pal["muted"]}"/>
      <!-- Semicircle of diverse listening stations -->
      {"".join(listeners)}
    ''')


def _s098_05(pal: dict) -> str:
    """Liaison officers: twin agency towers bridged by glowing liaison arches."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left tower island -->
      <rect x="82" y="138" width="152" height="238" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="108" y="172" width="38" height="22" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="168" y="172" width="38" height="22" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="108" y="220" width="38" height="22" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="168" y="220" width="38" height="22" rx="4" fill="{pal["accent_soft"]}" opacity="0.7"/>
      <!-- Right tower island -->
      <rect x="566" y="138" width="152" height="238" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="592" y="172" width="38" height="22" rx="4" fill="{pal["accent_soft"]}" opacity="0.7"/>
      <rect x="652" y="172" width="38" height="22" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="592" y="220" width="38" height="22" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <rect x="652" y="220" width="38" height="22" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      <!-- Two glowing arched bridge walkways spanning the chasm -->
      <path d="M 234 214 Q 400 132 566 214" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 234 294 Q 400 228 566 294" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.8"/>
      <!-- Liaison figures exchanging glowing message orbs in center -->
      {halo(400, 174, 54, pal["accent"], 0.45, 0.16)}
      {figure(366, 118, pal["cream"], 0.48)}
      {figure(434, 118, pal["accent"], 0.48)}
      <circle cx="400" cy="148" r="10" fill="{pal["accent"]}"/>
      <!-- Second orb lower arch -->
      <circle cx="400" cy="260" r="12" fill="{pal["cream"]}"/>
      <circle cx="400" cy="260" r="5" fill="{pal["accent"]}"/>
    ''')


def _s098_06(pal: dict) -> str:
    """Decide at the bottom: dimmed bottleneck top desk vs active lit frontline checkmarks."""
    squads = [152, 316, 484, 648]
    cards = []
    for cx in squads:
        cards.append(
            f'<g>'
            f'<line x1="{cx}" y1="158" x2="{cx}" y2="236" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.38"/>'
            f'<rect x="{cx - 56}" y="246" width="112" height="92" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>'
            f'{checkmark(cx, 292, 24, pal["accent"], pal["shadow"])}'
            f'<line x1="{cx}" y1="346" x2="{cx}" y2="384" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>'
            f'<polygon points="{cx},396 {cx - 10},378 {cx + 10},378" fill="{pal["accent"]}"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      <!-- Dimmed bottleneck approval desk far at top (bypassed) -->
      <g opacity="0.42">
        <rect x="308" y="64" width="184" height="68" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="364" cy="98" r="12" fill="{pal["muted"]}"/>
        <rect x="394" y="88" width="70" height="8" rx="4" fill="{pal["muted"]}"/>
        <rect x="394" y="104" width="46" height="6" rx="3" fill="{pal["muted"]}"/>
      </g>
      <!-- Lateral horizontal peer-sync glow across frontline -->
      <line x1="152" y1="292" x2="648" y2="292" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.5"/>
      {halo(400, 292, 134, pal["accent"], 0.28, 0.08)}
      {"".join(cards)}
      {star4(400, 206, 12, pal["cream"])}
    ''')


def _s098_07(pal: dict) -> str:
    """Gardener leader: faint chess piece aside while luminous gardener tends growing beds."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Faint discarded chess knight silhouette far left background -->
      <g transform="translate(120, 286) rotate(-18)" opacity="0.22">
        <path d="M -22 72 L 22 72 L 16 14 Q 26 -14 14 -36 L -8 -44 L -26 -18 L -10 -4 L -22 22 Z" fill="{pal["muted"]}"/>
        <rect x="-30" y="72" width="60" height="12" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Central figure tending garden bed -->
      {figure(292, 152, pal["cream"], 0.94)}
      <!-- Watering can tilted pouring droplets -->
      <g transform="translate(364, 214) rotate(22)">
        <rect x="-26" y="-18" width="52" height="36" rx="8" fill="{pal["accent"]}"/>
        <path d="M 26 -6 L 56 -22 L 62 -10 L 26 8 Z" fill="{pal["cream"]}"/>
        <path d="M -26 -8 A 14 16 0 0 0 -26 12" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      </g>
      <!-- Gentle droplet arcs -->
      <circle cx="442" cy="236" r="4" fill="{pal["accent_soft"]}"/>
      <circle cx="458" cy="256" r="4.5" fill="{pal["cream"]}"/>
      <circle cx="476" cy="240" r="3.5" fill="{pal["accent"]}"/>
      <circle cx="496" cy="264" r="4" fill="{pal["accent_soft"]}"/>
      <circle cx="524" cy="244" r="4" fill="{pal["cream"]}"/>
      <!-- Terraced fertile garden bed -->
      <rect x="404" y="330" width="308" height="46" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Diverse thriving plants connected by glowing roots/arc -->
      <g transform="translate(466, 330)">
        <line x1="0" y1="0" x2="0" y2="-62" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="-16" cy="-32" rx="14" ry="8" transform="rotate(-28 -16 -32)" fill="{pal["accent"]}"/>
        <ellipse cx="16" cy="-42" rx="14" ry="8" transform="rotate(28 16 -42)" fill="{pal["accent_soft"]}"/>
        <circle cx="0" cy="-68" r="10" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(558, 330)">
        {halo(0, -104, 62, pal["accent"], 0.4, 0.14)}
        <line x1="0" y1="0" x2="0" y2="-102" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <ellipse cx="-22" cy="-46" rx="18" ry="9" transform="rotate(-32 -22 -46)" fill="{pal["accent"]}"/>
        <ellipse cx="22" cy="-60" rx="18" ry="9" transform="rotate(32 22 -60)" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-108" r="14" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(650, 330)">
        <line x1="0" y1="0" x2="0" y2="-74" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="-16" cy="-38" rx="14" ry="8" transform="rotate(-26 -16 -38)" fill="{pal["cream"]}"/>
        <ellipse cx="16" cy="-48" rx="14" ry="8" transform="rotate(26 16 -48)" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-80" r="11" fill="{pal["accent_soft"]}"/>
      </g>
    ''')


# =============================================================================
# Book 115 — La guerra dell'arte (Steven Pressfield) — 7 scenes
# =============================================================================

def _s115_01(pal: dict) -> str:
    """Resistance: creator pushing forward into swirling headwind of distractions."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Imposing dark resistance wave/monolith pushing left -->
      <path d="M 434 72 C 378 134 456 214 388 282 C 356 314 382 356 376 376 L 548 376 L 548 72 Z"
            fill="{pal["shadow"]}" opacity="0.82"/>
      <!-- Headwind swirl lines -->
      <path d="M 468 136 Q 382 142 324 128" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>
      <path d="M 454 206 Q 372 214 304 200" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.65"/>
      <path d="M 464 276 Q 388 282 330 272" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" opacity="0.55"/>
      <!-- Distraction icons embedded in the cloud (clock, phone) -->
      <circle cx="486" cy="146" r="24" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="486" y1="146" x2="486" y2="132" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6"/>
      <line x1="486" y1="146" x2="498" y2="152" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6"/>
      <rect x="468" y="218" width="32" height="54" rx="5" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="484" cy="262" r="3" fill="{pal["cream"]}" opacity="0.6"/>
      <!-- Creator leaning bravely forward from left -->
      <g transform="translate(226, 204) rotate(14)">
        <circle cx="0" cy="-34" r="20" fill="{pal["cream"]}"/>
        <path d="M -22 -4 L 22 -4 L 18 72 L -18 72 Z" fill="{pal["cream"]}"/>
        <line x1="-10" y1="70" x2="-28" y2="146" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="12" y1="70" x2="26" y2="148" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      </g>
      <!-- Radiant creative desk/easel shining far right beyond the storm -->
      {halo(664, 232, 92, pal["accent"], 0.48, 0.18)}
      <rect x="614" y="168" width="102" height="122" rx="8" fill="{pal["cream"]}"/>
      <rect x="634" y="196" width="62" height="10" rx="4" fill="{pal["accent"]}"/>
      <rect x="634" y="220" width="52" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
      <rect x="634" y="242" width="58" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
      {star4(664, 114, 14, pal["accent"])}
    ''')


def _s115_02(pal: dict) -> str:
    """Fear as compass: large editorial compass pointing straight to mountain peak."""
    return wrap_svg(f'''
      <!-- Dramatic subtle concentric shadow rings -->
      <circle cx="348" cy="240" r="186" fill="{pal["shadow"]}" opacity="0.34"/>
      <circle cx="348" cy="240" r="142" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 9" opacity="0.4"/>
      <!-- Distant luminous mountain peak Upper Right -->
      <polygon points="528,286 644,98 760,286" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="614,146 644,98 674,146 654,136 644,152 634,136" fill="{pal["cream"]}"/>
      {halo(644, 98, 52, pal["accent"], 0.5, 0.18)}
      {star4(644, 98, 16, pal["accent"])}
      <!-- Ornate central compass dial -->
      <circle cx="348" cy="240" r="108" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="348" cy="240" r="90" fill="none" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.6"/>
      <!-- Cardinal ticks -->
      <line x1="348" y1="138" x2="348" y2="158" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="348" y1="322" x2="348" y2="342" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="246" y1="240" x2="266" y2="240" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="430" y1="240" x2="450" y2="240" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Glowing needle pointing directly at the intimidating peak -->
      <g transform="translate(348, 240) rotate(64)">
        <polygon points="0,-86 18,0 0,12 -18,0" fill="{pal["accent"]}"/>
        <polygon points="0,84 14,0 0,-12 -14,0" fill="{pal["cream"]}" opacity="0.82"/>
      </g>
      <circle cx="348" cy="240" r="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Dotted vector guiding from compass tip to peak -->
      <line x1="430" y1="202" x2="622" y2="112" stroke="{pal["accent"]}" stroke-width="3.2" stroke-dasharray="7 7"/>
    ''')


def _s115_03(pal: dict) -> str:
    """Turn pro: erratic storm waiting for muse vs daily clock & crisp desk lamp."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Amateur waiting under erratic mood cloud -->
      <g opacity="0.65">
        <path d="M 118 148 Q 116 112 156 112 Q 178 88 214 106 Q 254 104 258 142 Q 282 146 276 174 L 114 174 Q 98 166 118 148 Z"
              fill="{pal["muted"]}"/>
        <polyline points="194,178 176,216 204,216 184,254" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4.5" stroke-linejoin="round"/>
        <!-- Empty tilted chair below -->
        <rect x="148" y="302" width="84" height="12" rx="4" fill="{pal["muted"]}"/>
        <rect x="156" y="314" width="10" height="62" fill="{pal["muted"]}"/>
        <rect x="214" y="314" width="10" height="62" fill="{pal["muted"]}"/>
        <rect x="148" y="246" width="12" height="58" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Professional clock + glowing desk lamp + stacked completed pages -->
      <!-- Steady wall clock showing 9:00 -->
      <circle cx="516" cy="144" r="46" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="516" y1="144" x2="516" y2="112" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="516" y1="144" x2="492" y2="144" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="516" cy="144" r="5" fill="{pal["cream"]}"/>
      <!-- Desk surface -->
      <rect x="456" y="302" width="264" height="14" rx="5" fill="{pal["cream"]}"/>
      <rect x="478" y="316" width="14" height="60" fill="{pal["shadow"]}"/>
      <rect x="684" y="316" width="14" height="60" fill="{pal["shadow"]}"/>
      <!-- Desk lamp glowing warm cone -->
      <polygon points="646,192 528,302 708,302" fill="{pal["accent"]}" opacity="0.16"/>
      <polyline points="688,302 688,214 646,184" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 622 192 L 664 168 L 672 204 Z" fill="{pal["accent"]}"/>
      <!-- Clean disciplined stack of finished pages -->
      <rect x="524" y="266" width="108" height="36" rx="4" fill="{pal["cream"]}"/>
      <line x1="538" y1="278" x2="618" y2="278" stroke="{pal["shadow"]}" stroke-width="2.5" opacity="0.4"/>
      <line x1="538" y1="290" x2="606" y2="290" stroke="{pal["shadow"]}" stroke-width="2.5" opacity="0.4"/>
      {checkmark(614, 246, 16, pal["accent"], pal["shadow"])}
    ''')


def _s115_04(pal: dict) -> str:
    """Before the results: calm craft desk centered while noisy roller-coaster results fade behind."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Faint erratic outcome waves behind window -->
      <rect x="116" y="66" width="568" height="164" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.55"/>
      <polyline points="148,186 226,102 312,198 408,92 496,192 586,118 652,156"
                fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity="0.45"/>
      <!-- Focused luminous craft spotlight in foreground -->
      {halo(400, 290, 128, pal["accent"], 0.45, 0.16)}
      <!-- Sturdy pedestal table -->
      <rect x="262" y="318" width="276" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="302" y="336" width="22" height="40" fill="{pal["shadow"]}"/>
      <rect x="476" y="336" width="22" height="40" fill="{pal["shadow"]}"/>
      <!-- Centered luminous clay vessel / sculpture being shaped steadily -->
      <path d="M 358 318 C 352 274 338 258 358 232 L 368 206 L 432 206 L 442 232 C 462 258 448 274 442 318 Z"
            fill="{pal["accent"]}"/>
      <ellipse cx="400" cy="206" rx="34" ry="8" fill="{pal["cream"]}"/>
      <!-- Stylized calm shaping hands framing the vessel -->
      <path d="M 304 268 Q 332 254 352 268 L 352 288 Q 326 286 304 298 Z" fill="{pal["cream"]}"/>
      <path d="M 496 268 Q 468 254 448 268 L 448 288 Q 474 286 496 298 Z" fill="{pal["cream"]}"/>
      {star4(400, 166, 13, pal["cream"])}
    ''')


def _s115_05(pal: dict) -> str:
    """Near the finish line: heaviest shadow barrier right before glowing ribbon tape."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Long track line -->
      <line x1="68" y1="376" x2="732" y2="376" stroke="{pal["cream"]}" stroke-width="3" opacity="0.6"/>
      <!-- Glowing finish posts & ribbon tape at far right -->
      {halo(662, 224, 96, pal["accent"], 0.45, 0.16)}
      <rect x="654" y="120" width="14" height="256" rx="4" fill="{pal["cream"]}"/>
      <path d="M 654 218 Q 586 244 552 212" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <!-- Tallest jagged dark resistance wall standing right before the finish -->
      <polygon points="468,376 476,120 518,164 544,94 568,176 588,376" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Glowing crack bursting straight through the wall -->
      <polyline points="484,264 516,246 544,274 584,250" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Determined runner surging into the final yards -->
      <g transform="translate(358, 232) rotate(16)">
        <circle cx="0" cy="-28" r="18" fill="{pal["cream"]}"/>
        <path d="M -18 -4 L 18 -4 L 14 58 L -14 58 Z" fill="{pal["cream"]}"/>
        <line x1="-6" y1="56" x2="-38" y2="122" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
        <line x1="8" y1="56" x2="36" y2="112" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round"/>
        <line x1="12" y1="6" x2="48" y2="-10" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      </g>
      <!-- Speed streaks behind runner -->
      <line x1="124" y1="224" x2="264" y2="224" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>
      <line x1="168" y1="262" x2="284" y2="262" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.45"/>
      {star4(662, 92, 16, pal["accent"])}
    ''')


def _s115_06(pal: dict) -> str:
    """Muse arrives while working: writer at glowing desk under winged ethereal muse."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Writer silhouette seated at wooden desk -->
      <rect x="228" y="302" width="344" height="16" rx="5" fill="{pal["cream"]}"/>
      <rect x="262" y="318" width="16" height="58" fill="{pal["shadow"]}"/>
      <rect x="522" y="318" width="16" height="58" fill="{pal["shadow"]}"/>
      <!-- Open glowing manuscript notebook on desk -->
      <polygon points="348,292 400,298 452,292 444,302 356,302" fill="{pal["accent"]}"/>
      <!-- Writer leaning in -->
      <circle cx="294" cy="218" r="18" fill="{pal["cream"]}"/>
      <path d="M 272 240 L 316 244 L 336 294 L 274 300 Z" fill="{pal["cream"]}"/>
      <!-- Rising ethereal light column from notebook to winged muse -->
      <polygon points="366,292 434,292 504,76 296,76" fill="{pal["accent"]}" opacity="0.14"/>
      {halo(400, 146, 86, pal["accent"], 0.44, 0.16)}
      <!-- Stylized geometric winged muse silhouette -->
      <path d="M 400 132 C 354 114 316 74 282 104 C 314 140 356 168 394 176 Z" fill="{pal["cream"]}" opacity="0.9"/>
      <path d="M 400 132 C 446 114 484 74 518 104 C 486 140 444 168 406 176 Z" fill="{pal["cream"]}" opacity="0.9"/>
      <circle cx="400" cy="118" r="16" fill="{pal["accent"]}"/>
      <polygon points="388,136 412,136 404,202 396,202" fill="{pal["accent"]}"/>
      <!-- Sparkles drifting onto the page -->
      {star4(366, 224, 10, pal["cream"])}
      {star4(434, 214, 12, pal["accent"])}
      {star4(400, 254, 9, pal["cream"])}
    ''')


def _s115_07(pal: dict) -> str:
    """Rationalization: funnel sieve separating decoy excuse bubbles from one true diamond."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Swirling grey excuse bubbles entering top -->
      <circle cx="294" cy="96" r="24" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="358" cy="78" r="20" fill="{pal["muted"]}" opacity="0.45"/>
      <circle cx="436" cy="86" r="28" fill="{pal["muted"]}" opacity="0.6"/>
      <circle cx="502" cy="108" r="18" fill="{pal["muted"]}" opacity="0.4"/>
      <polygon points="400,56 414,76 400,96 386,76" fill="{pal["accent"]}"/>
      <!-- Wide crisp glowing sorting funnel / sieve -->
      <polygon points="242,148 558,148 446,246 354,246" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <line x1="354" y1="246" x2="354" y2="282" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="446" y1="246" x2="446" y2="282" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Sieve mesh bar inside -->
      <line x1="296" y1="196" x2="504" y2="196" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <!-- Decoy excuse stones deflected cleanly aside to the left -->
      <path d="M 288 228 Q 204 256 154 328" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <circle cx="144" cy="348" r="18" fill="{pal["muted"]}" opacity="0.55"/>
      <circle cx="192" cy="356" r="13" fill="{pal["muted"]}" opacity="0.4"/>
      <!-- One brilliant true diamond emerging straight downward into glowing spotlight -->
      {halo(400, 336, 56, pal["accent"], 0.55, 0.2)}
      <polygon points="400,296 434,330 400,364 366,330" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {star4(462, 306, 12, pal["cream"])}
    ''')


# =============================================================================
# Book 130 — Built to Move (Kelly & Juliet Starrett) — 7 scenes
# =============================================================================

def _s130_01(pal: dict) -> str:
    """Sit-rise test: 3-stage smooth transition from cross-legged floor to tall standing."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Sweeping upward momentum dotted arc -->
      <path d="M 164 256 Q 386 78 632 132" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 9" stroke-linecap="round"/>
      <!-- Stage 1 (Left): Seated cross-legged on floor -->
      <g transform="translate(164, 344)">
        <circle cx="0" cy="-76" r="18" fill="{pal["muted"]}"/>
        <path d="M -20 -52 L 20 -52 L 24 0 L -24 0 Z" fill="{pal["muted"]}"/>
        <ellipse cx="-24" cy="6" rx="28" ry="12" fill="{pal["muted"]}"/>
        <ellipse cx="24" cy="6" rx="28" ry="12" fill="{pal["muted"]}"/>
      </g>
      <!-- Stage 2 (Middle): Rising halfway gracefully without hands -->
      <g transform="translate(396, 304)">
        <circle cx="6" cy="-104" r="19" fill="{pal["cream"]}"/>
        <path d="M -16 -78 L 24 -76 L 12 -18 L -24 -22 Z" fill="{pal["cream"]}"/>
        <polyline points="-12,-20 26,-4 6,54" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
        <polyline points="-18,-22 -44,18 -26,56" fill="none" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Stage 3 (Right): Standing tall & strong with glowing halo -->
      {halo(632, 134, 64, pal["accent"], 0.45, 0.16)}
      {figure(632, 134, pal["accent"], 1.0)}
      {checkmark(632, 54, 18, pal["accent"], pal["shadow"])}
    ''')


def _s130_02(pal: dict) -> str:
    """Sitting on the floor: stiff slumped armchair vs agile cross-legged floor rug."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Stiff boxy armchair holding slumped angular silhouette -->
      <g opacity="0.62">
        <rect x="116" y="168" width="168" height="198" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="136" y="276" width="128" height="24" rx="6" fill="{pal["muted"]}"/>
        <!-- Slumped body -->
        <circle cx="212" cy="198" r="16" fill="{pal["muted"]}"/>
        <polyline points="204,218 182,272 244,274 256,356" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" opacity="0.5"/>
      </g>
      <!-- RIGHT: Cozy rug + flexible seated figure facing warm screen glow -->
      <ellipse cx="596" cy="366" rx="132" ry="18" fill="{pal["accent"]}" opacity="0.28"/>
      <ellipse cx="596" cy="366" rx="100" ry="10" fill="{pal["accent"]}" opacity="0.55"/>
      <!-- Soft warm screen light beam from right edge -->
      <rect x="720" y="148" width="14" height="118" rx="5" fill="{pal["cream"]}"/>
      <polygon points="720,148 564,212 564,322 720,266" fill="{pal["accent"]}" opacity="0.1"/>
      <!-- Mobility angle arcs framing hips and knees -->
      <path d="M 526 306 A 70 70 0 0 1 666 306" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
      <!-- Agile seated figure cross-legged -->
      <circle cx="596" cy="212" r="20" fill="{pal["cream"]}"/>
      <path d="M 574 238 L 618 238 L 622 332 L 570 332 Z" fill="{pal["cream"]}"/>
      <ellipse cx="566" cy="340" rx="32" ry="13" fill="{pal["accent"]}"/>
      <ellipse cx="626" cy="340" rx="32" ry="13" fill="{pal["accent"]}"/>
      {star4(596, 134, 14, pal["accent"])}
    ''')


def _s130_03(pal: dict) -> str:
    """Walk every day: sweeping scenic morning hill trail with glowing footprints."""
    steps = [
        (132, 348, 22), (186, 326, 20), (244, 304, 18), (308, 294, 14),
        (376, 298, 2), (446, 286, -12), (512, 260, -18), (574, 224, -22),
    ]
    prints = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="12" ry="7" fill="{pal["accent"]}" transform="rotate({rot} {x} {y})"/>'
        for x, y, rot in steps
    )
    return wrap_svg(f'''
      <!-- Warm rising morning sun halo on horizon -->
      {halo(646, 152, 118, pal["accent"], 0.42, 0.16)}
      <circle cx="646" cy="152" r="56" fill="{pal["accent"]}"/>
      <!-- Rolling scenic hill silhouettes -->
      <path d="M 40 286 Q 214 198 386 258 T 760 198 L 760 416 L 40 416 Z" fill="{pal["shadow"]}" opacity="0.58"/>
      <path d="M 40 332 Q 260 250 480 318 T 760 232 L 760 416 L 40 416 Z" fill="{pal["bg_dark"]}" opacity="0.78"/>
      <!-- Winding glowing path -->
      <path d="M 88 372 Q 248 278 396 300 T 624 196" fill="none" stroke="{pal["cream"]}" stroke-width="46" stroke-linecap="round" opacity="0.16"/>
      <path d="M 88 372 Q 248 278 396 300 T 624 196" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="8 9" stroke-linecap="round" opacity="0.45"/>
      <!-- Trail of crisp stepping footprints ascending -->
      {prints}
      <!-- Soft distant cloud ribbons -->
      <rect x="116" y="102" width="118" height="16" rx="8" fill="{pal["cream"]}" opacity="0.2"/>
      <rect x="292" y="76" width="96" height="12" rx="6" fill="{pal["cream"]}" opacity="0.15"/>
      {star4(646, 62, 12, pal["cream"])}
    ''')


def _s130_04(pal: dict) -> str:
    """800 grams: kitchen pedestal scale overflowing with stylized fruits and vegetables."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 178, 128, pal["accent"], 0.4, 0.14)}
      <!-- Pedestal scale base & circular dial -->
      <rect x="334" y="294" width="132" height="82" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="400" cy="336" r="28" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="400" y1="336" x2="418" y2="320" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <circle cx="400" cy="336" r="4" fill="{pal["accent"]}"/>
      <!-- Wide scale neck & bowl -->
      <rect x="386" y="264" width="28" height="32" fill="{pal["cream"]}"/>
      <path d="M 244 218 L 556 218 Q 536 274 400 274 Q 264 274 244 218 Z" fill="{pal["cream"]}"/>
      <!-- Overflowing colorful produce inside bowl -->
      <!-- Leafy greens far left -->
      <ellipse cx="294" cy="196" rx="28" ry="16" transform="rotate(-38 294 196)" fill="{pal["accent"]}"/>
      <ellipse cx="322" cy="182" rx="26" ry="14" transform="rotate(-18 322 182)" fill="{pal["accent_soft"]}"/>
      <!-- Apple -->
      <circle cx="364" cy="184" r="32" fill="{pal["accent"]}"/>
      <path d="M 364 152 Q 368 134 382 130" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Citrus slice center-high -->
      <circle cx="424" cy="162" r="34" fill="{pal["cream"]}"/>
      <circle cx="424" cy="162" r="26" fill="{pal["accent_soft"]}"/>
      <line x1="424" y1="136" x2="424" y2="188" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="398" y1="162" x2="450" y2="162" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Carrot peeking right -->
      <g transform="translate(494, 178) rotate(36)">
        <polygon points="-14,-36 14,-36 0,46" fill="{pal["accent"]}"/>
        <path d="M -6,-36 Q -14,-54 -22,-58 M 0,-36 L 0,-60 M 6,-36 Q 14,-54 22,-58" stroke="{pal["cream"]}" stroke-width="3" fill="none" stroke-linecap="round"/>
      </g>
      <!-- Berry cluster -->
      <circle cx="458" cy="204" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <circle cx="478" cy="210" r="12" fill="{pal["accent_soft"]}"/>
      {star4(328, 108, 12, pal["cream"])}
      {star4(488, 98, 14, pal["accent"])}
    ''')


def _s130_05(pal: dict) -> str:
    """Balance on one foot: centered serene figure over calm concentric ripple rings."""
    return wrap_svg(f'''
      <!-- Plumb vertical balance axis line -->
      <line x1="400" y1="42" x2="400" y2="394" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="6 8" opacity="0.55"/>
      <!-- Calm concentric water/floor balance ripples beneath standing foot -->
      <ellipse cx="400" cy="364" rx="188" ry="26" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.22"/>
      <ellipse cx="400" cy="364" rx="124" ry="18" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.55"/>
      <ellipse cx="400" cy="364" rx="64" ry="10" fill="{pal["accent"]}" opacity="0.32"/>
      <!-- Serene balancing figure (tree pose) -->
      {halo(400, 114, 54, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="114" r="22" fill="{pal["cream"]}"/>
      <!-- Extended arms for calm equilibrium -->
      <line x1="296" y1="168" x2="504" y2="168" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <!-- Torso -->
      <path d="M 374 148 L 426 148 L 418 238 L 382 238 Z" fill="{pal["cream"]}"/>
      <!-- Straight supporting leg -->
      <rect x="390" y="236" width="20" height="126" rx="10" fill="{pal["cream"]}"/>
      <!-- Bent resting knee leg -->
      <polyline points="412,238 468,266 410,302" fill="none" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
      {star4(288, 134, 10, pal["accent"])}
      {star4(514, 134, 10, pal["accent"])}
    ''')


def _s130_06(pal: dict) -> str:
    """Deep squat: clean side-profile deep rest squat framed by mobility arcs."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Sturdy floor mat -->
      <rect x="196" y="352" width="408" height="14" rx="5" fill="{pal["accent"]}" opacity="0.48"/>
      <!-- Subtle glowing joint-mobility brackets around hip/knee/ankle -->
      <path d="M 294 218 A 56 56 0 0 0 294 316" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <path d="M 464 218 A 52 52 0 0 1 496 296" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <!-- Deep squat profile silhouette -->
      {halo(376, 174, 46, pal["accent"], 0.35, 0.12)}
      <!-- Head -->
      <circle cx="404" cy="146" r="22" fill="{pal["cream"]}"/>
      <!-- Upright relaxed spine -->
      <line x1="394" y1="176" x2="346" y2="294" stroke="{pal["cream"]}" stroke-width="34" stroke-linecap="round"/>
      <!-- Thigh tucked forward to knee -->
      <line x1="346" y1="294" x2="452" y2="246" stroke="{pal["cream"]}" stroke-width="28" stroke-linecap="round"/>
      <!-- Shin down to flat foot on mat -->
      <line x1="452" y1="246" x2="424" y2="344" stroke="{pal["accent"]}" stroke-width="22" stroke-linecap="round"/>
      <!-- Flat foot -->
      <rect x="406" y="336" width="54" height="16" rx="7" fill="{pal["accent"]}"/>
      <!-- Relaxed arm resting over knee -->
      <line x1="390" y1="196" x2="462" y2="238" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <!-- Serene potted plant nearby -->
      <g transform="translate(612, 352)">
        <polygon points="-24,-40 24,-40 18,0 -18,0" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="0" y1="-40" x2="0" y2="-98" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <ellipse cx="-16" cy="-68" rx="16" ry="8" transform="rotate(-32 -16 -68)" fill="{pal["accent"]}"/>
        <ellipse cx="16" cy="-78" rx="16" ry="8" transform="rotate(32 16 -78)" fill="{pal["accent_soft"]}"/>
      </g>
    ''')


def _s130_07(pal: dict) -> str:
    """Sleep is training: serene moonlit window & resting bed beside charging vitality bars."""
    bars = "".join(
        f'<rect x="{586 + i * 26}" y="{258 - i * 18}" width="18" height="{48 + i * 18}" rx="5" fill="{pal["accent"] if i >= 2 else pal["cream"]}" opacity="{0.5 + i * 0.14:.2f}"/>'
        for i in range(4)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Night bedroom window framing crescent moon & stars -->
      <rect x="128" y="64" width="234" height="158" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="245" y1="64" x2="245" y2="222" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28"/>
      <line x1="128" y1="143" x2="362" y2="143" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28"/>
      <!-- Crescent moon -->
      <circle cx="204" cy="118" r="28" fill="{pal["accent"]}"/>
      <circle cx="218" cy="108" r="24" fill="{pal["shadow"]}"/>
      {star4(302, 100, 10, pal["cream"])}
      {star4(322, 174, 8, pal["accent_soft"])}
      <!-- Cozy minimalist bed -->
      <rect x="108" y="294" width="388" height="82" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="108" y="246" width="28" height="130" rx="6" fill="{pal["cream"]}"/>
      <!-- Pillow + sleeping head -->
      <rect x="148" y="266" width="76" height="28" rx="12" fill="{pal["cream"]}"/>
      <circle cx="192" cy="260" r="20" fill="{pal["accent_soft"]}"/>
      <!-- Layered cozy blanket quilt -->
      <path d="M 224 272 Q 348 256 482 280 L 482 328 L 224 328 Z" fill="{pal["accent"]}" opacity="0.82"/>
      <!-- Ascending battery/recovery bars glowing next to headboard -->
      {halo(628, 250, 92, pal["accent"], 0.35, 0.1)}
      {bars}
      {star4(686, 146, 14, pal["accent"])}
    ''')


# =============================================================================
# Book 149 — Come funziona davvero il mondo (Vaclav Smil) — 7 scenes
# =============================================================================

def _s149_01(pal: dict) -> str:
    """Four pillars: classical pediment & globe resting on concrete, steel, plastic, ammonia."""
    pillars = [
        (178, "concrete"),
        (326, "steel"),
        (474, "plastic"),
        (622, "ammonia"),
    ]
    cols = []
    for cx, kind in pillars:
        cols.append(f'<rect x="{cx - 42}" y="198" width="84" height="156" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>')
        cols.append(f'<rect x="{cx - 50}" y="186" width="100" height="14" rx="3" fill="{pal["cream"]}"/>')
        cols.append(f'<rect x="{cx - 50}" y="352" width="100" height="14" rx="3" fill="{pal["cream"]}"/>')
        if kind == "concrete":
            cols.append(f'<rect x="{cx - 22}" y="244" width="44" height="44" fill="{pal["muted"]}"/>')
            cols.append(f'<rect x="{cx - 10}" y="256" width="20" height="20" fill="{pal["cream"]}"/>')
        elif kind == "steel":
            cols.append(f'<rect x="{cx - 24}" y="240" width="48" height="10" fill="{pal["accent"]}"/>')
            cols.append(f'<rect x="{cx - 8}" y="250" width="16" height="36" fill="{pal["accent"]}"/>')
            cols.append(f'<rect x="{cx - 24}" y="286" width="48" height="10" fill="{pal["accent"]}"/>')
        elif kind == "plastic":
            cols.append(f'<circle cx="{cx - 10}" cy="260" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>')
            cols.append(f'<circle cx="{cx + 10}" cy="276" r="14" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5"/>')
        else:
            cols.append(f'<circle cx="{cx}" cy="248" r="13" fill="{pal["accent"]}"/>')
            cols.append(f'<circle cx="{cx - 18}" cy="280" r="9" fill="{pal["cream"]}"/>')
            cols.append(f'<circle cx="{cx + 18}" cy="280" r="9" fill="{pal["cream"]}"/>')
            cols.append(f'<line x1="{cx}" y1="248" x2="{cx - 18}" y2="280" stroke="{pal["cream"]}" stroke-width="3"/>')
            cols.append(f'<line x1="{cx}" y1="248" x2="{cx + 18}" y2="280" stroke="{pal["cream"]}" stroke-width="3"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Classical world entablature & globe resting atop -->
      <rect x="96" y="164" width="608" height="24" rx="4" fill="{pal["cream"]}"/>
      <polygon points="108,164 400,72 692,164" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- Glowing minimalist globe centered inside pediment -->
      {halo(400, 128, 36, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="128" r="24" fill="{pal["accent"]}"/>
      <ellipse cx="400" cy="128" rx="10" ry="24" fill="none" stroke="{pal["cream"]}" stroke-width="2"/>
      <line x1="376" y1="128" x2="424" y2="128" stroke="{pal["cream"]}" stroke-width="2"/>
      {"".join(cols)}
    ''')


def _s149_02(pal: dict) -> str:
    """Ammonia synthesis: air nitrogen -> industrial reactor -> golden wheat feeding world."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Atmospheric nitrogen twin molecules -->
      <g transform="translate(132, 166)">
        <circle cx="-16" cy="-24" r="12" fill="{pal["cream"]}"/>
        <circle cx="14" cy="-24" r="12" fill="{pal["cream"]}"/>
        <line x1="-16" y1="-24" x2="14" y2="-24" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="-24" cy="36" r="10" fill="{pal["accent_soft"]}"/>
        <circle cx="4" cy="36" r="10" fill="{pal["accent_soft"]}"/>
        <line x1="-24" y1="36" x2="4" y2="36" stroke="{pal["accent_soft"]}" stroke-width="4"/>
      </g>
      <line x1="186" y1="196" x2="262" y2="196" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <polygon points="274,196 254,184 254,208" fill="{pal["accent"]}"/>
      <!-- Center: Industrial Haber-Bosch cylindrical reactor tank -->
      {halo(372, 224, 104, pal["accent"], 0.35, 0.12)}
      <rect x="292" y="128" width="160" height="224" rx="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="316" y="182" width="112" height="16" rx="6" fill="{pal["accent"]}"/>
      <rect x="316" y="218" width="112" height="16" rx="6" fill="{pal["muted"]}"/>
      <circle cx="372" cy="286" r="24" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="372" y1="286" x2="386" y2="274" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Output arrow to abundant wheat -->
      <line x1="464" y1="234" x2="534" y2="234" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <polygon points="546,234 526,222 526,246" fill="{pal["accent"]}"/>
      <!-- Right: Lush golden wheat stalks feeding people -->
      <g transform="translate(626, 376)">
        <line x1="-28" y1="0" x2="-48" y2="-218" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <ellipse cx="-58" cy="-164" rx="14" ry="7" transform="rotate(-38 -58 -164)" fill="{pal["accent"]}"/>
        <ellipse cx="-32" cy="-182" rx="14" ry="7" transform="rotate(38 -32 -182)" fill="{pal["accent"]}"/>
        <ellipse cx="-58" cy="-198" rx="14" ry="7" transform="rotate(-38 -58 -198)" fill="{pal["cream"]}"/>
        <line x1="0" y1="0" x2="0" y2="-242" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <ellipse cx="-14" cy="-178" rx="15" ry="8" transform="rotate(-34 -14 -178)" fill="{pal["accent"]}"/>
        <ellipse cx="14" cy="-198" rx="15" ry="8" transform="rotate(34 14 -198)" fill="{pal["cream"]}"/>
        <ellipse cx="-14" cy="-218" rx="15" ry="8" transform="rotate(-34 -14 -218)" fill="{pal["accent"]}"/>
        <ellipse cx="0" cy="-244" rx="9" ry="18" fill="{pal["accent"]}"/>
        <line x1="28" y1="0" x2="48" y2="-206" stroke="{pal["accent_soft"]}" stroke-width="5" stroke-linecap="round"/>
        <ellipse cx="32" cy="-168" rx="13" ry="7" transform="rotate(-36 32 -168)" fill="{pal["accent_soft"]}"/>
        <ellipse cx="56" cy="-188" rx="13" ry="7" transform="rotate(36 56 -188)" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s149_03(pal: dict) -> str:
    """Almería tomato: glossy tomato atop greenhouse dome fed by hidden diesel energy tubes."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Arched greenhouse grid dome behind bottom -->
      <path d="M 164 376 A 236 168 0 0 1 636 376" fill="{pal["shadow"]}" opacity="0.58" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <path d="M 244 376 A 156 168 0 0 1 556 376" fill="none" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.45"/>
      <line x1="400" y1="208" x2="400" y2="376" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.45"/>
      <!-- Dashed energy input lines feeding giant tomato -->
      <line x1="168" y1="158" x2="316" y2="188" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <line x1="168" y1="262" x2="316" y2="218" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <line x1="632" y1="158" x2="484" y2="188" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <!-- Left top: Oil drop spoon -->
      <g transform="translate(132, 148)">
        <circle cx="0" cy="0" r="38" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <path d="M 0 -20 C -14 0 -16 18 0 18 C 16 18 14 0 0 -20 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Left bottom: Plastic film roll -->
      <g transform="translate(132, 266)">
        <circle cx="0" cy="0" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="0" cy="0" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- Right top: Freight truck silhouette -->
      <g transform="translate(668, 148)">
        <circle cx="0" cy="0" r="38" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <rect x="-24" y="-12" width="32" height="20" rx="2" fill="{pal["cream"]}"/>
        <rect x="8" y="-4" width="14" height="12" rx="2" fill="{pal["accent"]}"/>
        <circle cx="-12" cy="12" r="5" fill="{pal["accent"]}"/>
        <circle cx="14" cy="12" r="5" fill="{pal["accent"]}"/>
      </g>
      <!-- Centerpiece giant glossy tomato -->
      {halo(400, 198, 108, pal["accent"], 0.45, 0.16)}
      <ellipse cx="400" cy="202" rx="88" ry="74" fill="{pal["accent"]}"/>
      <ellipse cx="368" cy="176" rx="18" ry="10" transform="rotate(-32 368 176)" fill="{pal["cream"]}" opacity="0.5"/>
      <!-- Tomato calyx stem -->
      <path d="M 400 132 L 374 114 L 392 134 L 366 138 L 394 144 L 400 112 L 406 144 L 434 138 L 408 134 L 426 114 Z" fill="{pal["cream"]}"/>
    ''')


def _s149_04(pal: dict) -> str:
    """Slow energy transitions: overlapping wood, coal, oil curves + emerging solar/wind bud."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle horizontal timeline grid -->
      <line x1="68" y1="376" x2="732" y2="376" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
      <!-- Wave 1: Wood / Timber (early) -->
      <path d="M 68 376 C 118 228 198 168 320 264 L 484 376 Z" fill="{pal["muted"]}" opacity="0.38"/>
      <!-- Wave 2: Coal (mid) -->
      <path d="M 192 376 C 284 188 376 134 522 252 L 664 376 Z" fill="{pal["shadow"]}" opacity="0.72" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Wave 3: Oil & Gas (dominant) -->
      <path d="M 332 376 C 438 148 548 104 714 146 L 732 376 Z" fill="{pal["accent_soft"]}" opacity="0.46" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Emerging small green/accent wind-turbine curve far right -->
      <path d="M 596 376 Q 664 344 732 258 L 732 376 Z" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Minimalist wind turbine icon perched on emerging curve -->
      <g transform="translate(696, 266)">
        <line x1="0" y1="0" x2="0" y2="54" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <line x1="0" y1="0" x2="0" y2="-28" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="24" y2="14" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="-24" y2="14" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="4" fill="{pal["accent"]}"/>
      </g>
      <!-- Tiny wood log icon left -->
      <ellipse cx="164" cy="276" rx="18" ry="11" fill="{pal["cream"]}" opacity="0.5"/>
      {star4(702, 118, 12, pal["accent"])}
    ''')


def _s149_05(pal: dict) -> str:
    """Understanding risk: plane vs car real probability bars checked by magnifying glass."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Airplane soaring high over tiny low risk bar -->
      <g transform="translate(200, 146) rotate(-12)">
        <ellipse cx="0" cy="0" rx="64" ry="12" fill="{pal["cream"]}"/>
        <polygon points="-14,-4 12,-4 -26,-42 -42,-42" fill="{pal["cream"]}"/>
        <polygon points="-14,4 12,4 -26,42 -42,42" fill="{pal["cream"]}"/>
        <polygon points="-58,-4 -42,-4 -68,-26 -76,-26" fill="{pal["accent"]}"/>
      </g>
      <rect x="166" y="348" width="68" height="28" rx="6" fill="{pal["accent"]}"/>
      <!-- RIGHT: Car driving over much taller real risk bar -->
      <g transform="translate(556, 152)">
        <rect x="-46" y="-8" width="92" height="28" rx="8" fill="{pal["cream"]}"/>
        <polygon points="-32,-8 -16,-30 22,-30 34,-8" fill="{pal["cream"]}"/>
        <circle cx="-26" cy="22" r="11" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="26" cy="22" r="11" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <rect x="522" y="216" width="68" height="160" rx="6" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Editorial magnifying glass inspecting the comparison -->
      <g transform="translate(656, 268)">
        <circle cx="0" cy="0" r="38" fill="{pal["bg_mid"]}" fill-opacity="0.4" stroke="{pal["accent"]}" stroke-width="6"/>
        <line x1="28" y1="28" x2="62" y2="62" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      </g>
    ''')


def _s149_06(pal: dict) -> str:
    """Connected world: historic sailing caravel silhouette behind colossal container ship."""
    return wrap_svg(f'''
      <!-- Horizon globe arc water surface -->
      <path d="M 40 318 Q 400 264 760 318 L 760 416 L 40 416 Z" fill="{pal["shadow"]}" opacity="0.74"/>
      <path d="M 40 318 Q 400 264 760 318" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
      <!-- Distant sailing caravel silhouette left background -->
      <g transform="translate(174, 248)" opacity="0.42">
        <path d="M -42 26 Q 0 56 42 26 L 34 6 L -34 6 Z" fill="{pal["muted"]}"/>
        <line x1="-12" y1="6" x2="-12" y2="-56" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M -12 -52 Q 20 -32 -12 -8 Z" fill="{pal["cream"]}"/>
        <line x1="16" y1="6" x2="16" y2="-38" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 16 -34 Q 38 -20 16 -4 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Modern colossal container ship foreground -->
      <g transform="translate(496, 268)">
        <!-- Hull -->
        <polygon points="-208,36 184,36 218,-8 148,-8 140,6 -194,6" fill="{pal["cream"]}"/>
        <rect x="-194" y="20" width="388" height="16" fill="{pal["accent"]}"/>
        <!-- Bridge tower -->
        <rect x="-176" y="-76" width="46" height="82" rx="4" fill="{pal["cream"]}"/>
        <rect x="-166" y="-64" width="26" height="14" rx="2" fill="{pal["shadow"]}"/>
        <!-- Crisp stacked shipping containers -->
        <rect x="-118" y="-34" width="58" height="36" rx="2" fill="{pal["accent"]}"/>
        <rect x="-54" y="-34" width="58" height="36" rx="2" fill="{pal["accent_soft"]}"/>
        <rect x="10" y="-34" width="58" height="36" rx="2" fill="{pal["muted"]}"/>
        <rect x="74" y="-34" width="58" height="36" rx="2" fill="{pal["accent"]}"/>
        <rect x="-118" y="-74" width="58" height="36" rx="2" fill="{pal["muted"]}"/>
        <rect x="-54" y="-74" width="58" height="36" rx="2" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="10" y="-74" width="58" height="36" rx="2" fill="{pal["accent"]}"/>
      </g>
      <!-- Global trade arc linking left and right -->
      <path d="M 174 148 Q 400 58 618 148" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 8"/>
      {star4(400, 96, 12, pal["accent"])}
    ''')


def _s149_07(pal: dict) -> str:
    """Neither apocalypse nor miracles: calm steady measurement dial centered between extremes."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left extreme dimmed: Apocalypse storm cloud -->
      <g transform="translate(154, 186)" opacity="0.45">
        <path d="M -52 14 Q -52 -24 -12 -24 Q 12 -46 42 -24 Q 68 -24 64 14 Z" fill="{pal["muted"]}"/>
        <polyline points="6,14 -12,48 16,48 -6,86" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linejoin="round"/>
      </g>
      <!-- Right extreme dimmed: Flashy magic miracle wand burst -->
      <g transform="translate(646, 186)" opacity="0.45">
        <line x1="-36" y1="54" x2="28" y2="-16" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        {star4(32, -20, 26, pal["accent_soft"])}
        {star4(-14, -36, 12, pal["cream"])}
      </g>
      <!-- Center calm radiant empirical dial & data notebook -->
      {halo(400, 198, 124, pal["accent"], 0.45, 0.16)}
      <path d="M 294 238 A 106 106 0 0 1 506 238" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <line x1="400" y1="238" x2="400" y2="152" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="400" cy="238" r="14" fill="{pal["cream"]}"/>
      <!-- Open factual notebook below dial -->
      <rect x="308" y="274" width="184" height="84" rx="8" fill="{pal["cream"]}"/>
      <line x1="400" y1="274" x2="400" y2="358" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="328" y1="300" x2="380" y2="300" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.5"/>
      <line x1="328" y1="322" x2="372" y2="322" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.5"/>
      <line x1="420" y1="300" x2="472" y2="300" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="420" y1="322" x2="462" y2="322" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.5"/>
      {star4(400, 68, 12, pal["cream"])}
    ''')


# =============================================================================
# Book 169 — How to Take Smart Notes (Sönke Ahrens) — 7 scenes
# =============================================================================

def _s169_01(pal: dict) -> str:
    """Luhmann's slip-box: iconic wooden card cabinet bursting upward into books."""
    cards = "".join(
        f'<rect x="{266 + i * 16}" y="206" width="12" height="54" rx="2" fill="{pal["accent"] if i == 6 else pal["cream"]}" opacity="{0.65 + (i % 3) * 0.14:.2f}"/>'
        for i in range(14)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Iconic wooden Zettelkasten drawer cabinet -->
      <rect x="206" y="256" width="388" height="120" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="242" y="274" width="316" height="44" rx="4" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="400" cy="296" r="8" fill="{pal["accent"]}"/>
      <!-- Row of neatly indexed cards peeking up from open drawer -->
      {cards}
      <!-- Radiating fountain of published books floating upward from the box -->
      {halo(400, 122, 108, pal["accent"], 0.42, 0.14)}
      <rect x="276" y="98" width="46" height="72" rx="4" fill="{pal["cream"]}" transform="rotate(-14 299 134)"/>
      <rect x="372" y="70" width="56" height="86" rx="5" fill="{pal["accent"]}"/>
      <rect x="478" y="98" width="46" height="72" rx="4" fill="{pal["cream"]}" transform="rotate(14 501 134)"/>
      <!-- Subtle dotted lift lines -->
      <line x1="330" y1="202" x2="308" y2="176" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <line x1="400" y1="202" x2="400" y2="162" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <line x1="470" y1="202" x2="492" y2="176" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      {star4(400, 44, 14, pal["cream"])}
    ''')


def _s169_02(pal: dict) -> str:
    """Three types of notes: fleeting slip -> literature summary -> permanent linked card."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- 1. Fleeting note fluttering left -->
      <g transform="translate(152, 224) rotate(-14)">
        <rect x="-56" y="-70" width="112" height="140" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="7 6"/>
        <line x1="-34" y1="-34" x2="26" y2="-28" stroke="{pal["cream"]}" stroke-width="4" opacity="0.5"/>
        <line x1="-34" y1="0" x2="18" y2="-6" stroke="{pal["cream"]}" stroke-width="4" opacity="0.5"/>
      </g>
      <!-- Arrow 1 -> 2 -->
      <line x1="234" y1="224" x2="288" y2="224" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="300,224 282,212 282,236" fill="{pal["cream"]}"/>
      <!-- 2. Literature note beside open book -->
      <g transform="translate(400, 224)">
        <path d="M -64 -76 Q -32 -88 0 -76 Q 32 -88 64 -76 L 64 -38 Q 32 -50 0 -38 Q -32 -50 -64 -38 Z" fill="{pal["accent_soft"]}"/>
        <rect x="-58" y="-22" width="116" height="114" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="-36" y1="8" x2="36" y2="8" stroke="{pal["cream"]}" stroke-width="4" opacity="0.8"/>
        <line x1="-36" y1="34" x2="24" y2="34" stroke="{pal["cream"]}" stroke-width="4" opacity="0.6"/>
        <line x1="-36" y1="60" x2="32" y2="60" stroke="{pal["cream"]}" stroke-width="4" opacity="0.6"/>
      </g>
      <!-- Arrow 2 -> 3 -->
      <line x1="484" y1="224" x2="538" y2="224" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="550,224 532,212 532,236" fill="{pal["accent"]}"/>
      <!-- 3. Permanent glowing anchored card -->
      <g transform="translate(648, 224)">
        {halo(0, 0, 92, pal["accent"], 0.45, 0.16)}
        <rect x="-64" y="-82" width="128" height="164" rx="10" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <rect x="-40" y="-54" width="66" height="12" rx="4" fill="{pal["accent"]}"/>
        <rect x="-40" y="-24" width="80" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        <rect x="-40" y="0" width="68" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        <rect x="-40" y="24" width="76" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        {checkmark(0, 54, 15, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s169_03(pal: dict) -> str:
    """In your own words: mechanical photocopy clone vs transformed organic prism idea."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Mechanical copy machine duplicating identical dull grid -->
      <g opacity="0.6">
        <rect x="88" y="164" width="84" height="114" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="106" y1="196" x2="154" y2="196" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="106" y1="220" x2="154" y2="220" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="106" y1="244" x2="154" y2="244" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="184" y1="221" x2="222" y2="221" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="234" y="164" width="84" height="114" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="252" y1="196" x2="300" y2="196" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="252" y1="220" x2="300" y2="220" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="252" y1="244" x2="300" y2="244" stroke="{pal["muted"]}" stroke-width="5"/>
      </g>
      <!-- RIGHT: Source square transformed through glowing prism into original lightbulb card -->
      <rect x="466" y="188" width="52" height="66" rx="6" fill="{pal["muted"]}" opacity="0.7"/>
      <line x1="528" y1="221" x2="562" y2="221" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Glowing prism -->
      <polygon points="596,158 636,246 556,246" fill="{pal["accent"]}"/>
      <line x1="628" y1="212" x2="656" y2="212" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Fresh glowing personal note card with lightbulb -->
      {halo(704, 218, 56, pal["accent"], 0.45, 0.16)}
      <rect x="662" y="158" width="84" height="122" rx="10" fill="{pal["cream"]}"/>
      <circle cx="704" cy="204" r="18" fill="{pal["accent"]}"/>
      <rect x="696" y="220" width="16" height="12" rx="3" fill="{pal["shadow"]}"/>
      <line x1="682" y1="252" x2="726" y2="252" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s169_04(pal: dict) -> str:
    """Connect the notes: constellation web of floating index cards linked by glowing threads."""
    cards = [
        (178, 134, False),
        (400, 108, True),
        (626, 138, False),
        (216, 304, False),
        (400, 256, True),
        (594, 308, False),
    ]
    edges = [(0, 1), (1, 2), (0, 4), (1, 4), (2, 4), (3, 4), (4, 5), (0, 3), (2, 5), (3, 5)]
    lines = "".join(
        f'<line x1="{cards[a][0]}" y1="{cards[a][1]}" x2="{cards[b][0]}" y2="{cards[b][1]}" '
        f'stroke="{pal["accent"] if (a == 4 or b == 4) else pal["cream"]}" stroke-width="{"3.2" if (a == 4 or b == 4) else "2"}" opacity="0.68"/>'
        for a, b in edges
    )
    items = []
    for cx, cy, hi in cards:
        w, h = (118, 72) if hi else (96, 58)
        items.append(
            f'<g>'
            f'<rect x="{cx - w/2}" y="{cy - h/2}" width="{w}" height="{h}" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"] if hi else pal["cream"]}" stroke-width="{"3.5" if hi else "2.5"}"/>'
            f'<rect x="{cx - w/2 + 16}" y="{cy - 10}" width="{w - 32}" height="7" rx="3" fill="{pal["accent"] if hi else pal["cream"]}"/>'
            f'<rect x="{cx - w/2 + 16}" y="{cy + 6}" width="{w - 48}" height="6" rx="3" fill="{pal["muted"]}"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      <circle cx="400" cy="225" r="196" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="5 9" opacity="0.2"/>
      {halo(400, 256, 86, pal["accent"], 0.4, 0.14)}
      {lines}
      {"".join(items)}
      {star4(294, 182, 9, pal["accent"])}
      {star4(514, 182, 9, pal["cream"])}
    ''')


def _s169_05(pal: dict) -> str:
    """Never start with a blank page: frozen empty sheet vs gliding note cards assembling manuscript."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Stark frozen blank page + slumped tiny writer -->
      <rect x="116" y="108" width="168" height="222" rx="8" fill="{pal["cream"]}" opacity="0.82"/>
      <circle cx="200" cy="218" r="12" fill="{pal["muted"]}" opacity="0.35"/>
      <line x1="154" y1="218" x2="246" y2="218" stroke="{pal["muted"]}" stroke-width="2" opacity="0.3"/>
      <!-- RIGHT: Three note cards flowing along glowing arc directly into completed manuscript -->
      <path d="M 468 296 Q 542 152 634 152" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <rect x="444" y="264" width="66" height="44" rx="5" fill="{pal["accent"]}" transform="rotate(-14 477 286)"/>
      <rect x="488" y="198" width="66" height="44" rx="5" fill="{pal["cream"]}" transform="rotate(-6 521 220)"/>
      <rect x="528" y="132" width="66" height="44" rx="5" fill="{pal["accent_soft"]}"/>
      <!-- Finished full vertical manuscript glowing right -->
      {halo(664, 224, 92, pal["accent"], 0.42, 0.14)}
      <rect x="598" y="108" width="132" height="228" rx="10" fill="{pal["cream"]}"/>
      <rect x="618" y="134" width="92" height="36" rx="4" fill="{pal["accent"]}" opacity="0.32"/>
      <rect x="618" y="182" width="92" height="36" rx="4" fill="{pal["shadow"]}" opacity="0.18"/>
      <rect x="618" y="230" width="92" height="36" rx="4" fill="{pal["accent_soft"]}" opacity="0.45"/>
      {checkmark(690, 298, 16, pal["accent"], pal["cream"])}
    ''')


def _s169_06(pal: dict) -> str:
    """Thirty-year project: long serene rising timeline arc culminating in monumental volume."""
    ticks = "".join(
        f'<line x1="{108 + i * 20}" y1="{340 - i * 4}" x2="{108 + i * 20}" y2="{352 - i * 4}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>'
        for i in range(25)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Sweeping 30-year rising arc -->
      <path d="M 96 348 Q 368 296 638 142" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      {ticks}
      <!-- Start: Modest young desk / arch on left -->
      <g transform="translate(116, 312)">
        <rect x="-24" y="-34" width="48" height="34" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="0" cy="-16" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Midpoint: Growing stacked card tower -->
      <g transform="translate(384, 244)">
        <rect x="-22" y="-12" width="44" height="24" rx="4" fill="{pal["cream"]}" opacity="0.8"/>
        <rect x="-18" y="-38" width="36" height="22" rx="4" fill="{pal["accent_soft"]}"/>
      </g>
      <!-- End: Monumental glowing completed volume/tower -->
      {halo(644, 174, 108, pal["accent"], 0.45, 0.16)}
      <rect x="578" y="88" width="132" height="218" rx="10" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <rect x="598" y="122" width="92" height="14" rx="4" fill="{pal["accent"]}"/>
      <rect x="598" y="154" width="84" height="10" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
      <rect x="598" y="178" width="92" height="10" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
      <rect x="598" y="202" width="76" height="10" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
      {checkmark(644, 258, 22, pal["accent"], pal["cream"])}
    ''')


def _s169_07(pal: dict) -> str:
    """Follow your interest: organic layered mounds of notes revealing highest glowing summit."""
    def stack(cx: float, count: int, hi: bool = False) -> str:
        out = []
        for i in range(count):
            col = pal["accent"] if (hi and i >= count - 2) else (pal["cream"] if i % 2 == 0 else pal["muted"])
            op = "0.95" if hi else "0.52"
            out.append(
                f'<rect x="{cx - 38}" y="{350 - i * 24}" width="76" height="18" rx="4" fill="{col}" opacity="{op}"/>'
            )
        return "".join(out)

    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Bottom-up organic hills of note clusters -->
      {stack(156, 3, False)}
      {stack(278, 5, False)}
      {halo(400, 152, 92, pal["accent"], 0.48, 0.16)}
      {stack(400, 9, True)}
      {stack(522, 4, False)}
      {stack(644, 2, False)}
      <!-- Blooming interest beacon flag atop the tallest naturally formed mound -->
      <line x1="400" y1="138" x2="400" y2="74" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="400,74 452,92 400,110" fill="{pal["accent"]}"/>
      {star4(400, 56, 13, pal["accent"])}
    ''')


SCENES_BY_BOOK = {
    70: [
        _s070_01, _s070_02, _s070_03, _s070_04, _s070_05,
        _s070_06, _s070_07, _s070_08, _s070_09, _s070_10,
    ],
    98: [
        _s098_01, _s098_02, _s098_03, _s098_04, _s098_05,
        _s098_06, _s098_07,
    ],
    115: [
        _s115_01, _s115_02, _s115_03, _s115_04, _s115_05,
        _s115_06, _s115_07,
    ],
    130: [
        _s130_01, _s130_02, _s130_03, _s130_04, _s130_05,
        _s130_06, _s130_07,
    ],
    149: [
        _s149_01, _s149_02, _s149_03, _s149_04, _s149_05,
        _s149_06, _s149_07,
    ],
    169: [
        _s169_01, _s169_02, _s169_03, _s169_04, _s169_05,
        _s169_06, _s169_07,
    ],
}
