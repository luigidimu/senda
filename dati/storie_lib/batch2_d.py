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


def _pts(coords: list[tuple[float, float]]) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)


# =============================================================================
# BOOK 15 — Il coraggio di non piacere (Ichiro Kishimi & Fumitake Koga) — 9
# =============================================================================

def _s015_01(pal: dict) -> str:
    """Spilled coffee triggers a staged puppet-mask explosion of anger."""
    drops = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pal["accent"]}" opacity="{op}"/>'
        for x, y, r, op in [
            (258, 294, 5, 0.9), (284, 308, 7, 0.8), (308, 326, 4.5, 0.75),
            (242, 322, 6, 0.65), (272, 344, 5.5, 0.55), (326, 302, 3.8, 0.7),
        ]
    )
    burst = _pts([
        (518, 92), (546, 134), (598, 108), (584, 158), (642, 168),
        (596, 206), (634, 248), (576, 242), (564, 292), (524, 250),
        (482, 286), (478, 236), (424, 236), (464, 198), (432, 156),
        (488, 154), (484, 102),
    ])
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <circle cx="528" cy="196" r="144" fill="{pal["shadow"]}" opacity="0.45"/>
      <!-- Stage spotlight beams framing the manufactured reaction -->
      <polygon points="480,34 576,34 656,368 408,368" fill="{pal["cream"]}" opacity="0.06"/>
      <!-- Puppet crossbar above anger cloud -->
      <line x1="454" y1="62" x2="602" y2="62" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="528" y1="36" x2="528" y2="62" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="474" y1="62" x2="486" y2="148" stroke="{pal["cream"]}" stroke-width="1.6" stroke-dasharray="4 5" opacity="0.48"/>
      <line x1="582" y1="62" x2="574" y2="152" stroke="{pal["cream"]}" stroke-width="1.6" stroke-dasharray="4 5" opacity="0.48"/>
      <line x1="528" y1="62" x2="528" y2="128" stroke="{pal["accent"]}" stroke-width="1.8" stroke-dasharray="4 5" opacity="0.62"/>
      <!-- Manufactured jagged rage burst & theatrical mask -->
      <polygon points="{burst}" fill="{pal["accent"]}" opacity="0.24" stroke="{pal["accent"]}" stroke-width="3" stroke-linejoin="round"/>
      <path d="M 488 168 L 516 184 M 568 168 L 540 184" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="506" cy="192" r="5" fill="{pal["cream"]}"/>
      <circle cx="550" cy="192" r="5" fill="{pal["cream"]}"/>
      <path d="M 498 228 Q 528 206 558 228" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Small calm core hidden untouched beneath the drama -->
      {halo(528, 326, 36, pal["accent_soft"], 0.48, 0.16)}
      <circle cx="528" cy="326" r="14" fill="{pal["cream"]}"/>
      <!-- Left: tilted waiter saucer & spilled coffee cup -->
      <g transform="translate(128, 174)">
        <ellipse cx="96" cy="166" rx="92" ry="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <ellipse cx="96" cy="162" rx="68" ry="10" fill="{pal["cream"]}" opacity="0.2"/>
        <g transform="translate(76, 68) rotate(36)">
          <path d="M -38 0 L 38 0 L 28 66 Q 24 76 12 76 L -12 76 Q -24 76 -28 66 Z" fill="{pal["cream"]}"/>
          <path d="M 35 12 Q 62 12 62 32 Q 62 52 30 52" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
          <ellipse cx="0" cy="0" rx="38" ry="9" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        </g>
        <!-- Flowing spill stream -->
        <path d="M 102 108 C 128 118 148 134 156 158 C 138 158 114 154 96 144 Z" fill="{pal["shadow"]}" opacity="0.85"/>
        <path d="M 102 108 C 138 106 168 122 182 146" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      {drops}
      <!-- Subtle dotted arc connecting accidental spill to staged outburst -->
      <path d="M 304 226 Q 374 176 436 188" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.45"/>
      {star4(618, 92, 10, pal["cream"])}
    ''')


def _s015_02(pal: dict) -> str:
    """Peaceful desert island contrasted with comparison shadows of house, trophy, eyes."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 398, False, 48, 396)}
      <!-- LEFT: Calm desert island at peace -->
      {halo(186, 152, 88, pal["accent_soft"], 0.36, 0.14)}
      <circle cx="186" cy="152" r="46" fill="{pal["cream"]}" opacity="0.92"/>
      <!-- Water horizon -->
      <rect x="44" y="304" width="328" height="68" rx="14" fill="{pal["shadow"]}" opacity="0.58"/>
      <path d="M 60 324 Q 124 314 188 324 T 316 324 T 360 324" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.32"/>
      <path d="M 78 346 Q 148 338 218 346 T 346 346" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.36"/>
      <!-- Island sand dune -->
      <path d="M 88 312 Q 204 244 322 312 Z" fill="{pal["accent"]}"/>
      <!-- Palm tree silhouette -->
      <path d="M 136 286 Q 124 226 150 182" fill="none" stroke="{pal["shadow"]}" stroke-width="11" stroke-linecap="round"/>
      <path d="M 150 182 Q 112 162 84 186 Q 118 182 150 182 Z" fill="{pal["cream"]}" opacity="0.88"/>
      <path d="M 150 182 Q 124 140 162 128 Q 152 158 150 182 Z" fill="{pal["cream"]}" opacity="0.82"/>
      <path d="M 150 182 Q 192 150 220 176 Q 186 174 150 182 Z" fill="{pal["cream"]}" opacity="0.9"/>
      <path d="M 150 182 Q 184 188 202 214 Q 174 198 150 182 Z" fill="{pal["muted"]}"/>
      <!-- Calm lone seated figure -->
      <circle cx="242" cy="242" r="14" fill="{pal["cream"]}"/>
      <path d="M 224 288 C 224 260 260 260 260 288 Z" fill="{pal["cream"]}"/>
      <!-- RIGHT: Towering comparison silhouettes looming over a small figure -->
      <!-- Friend's grand house -->
      <g transform="translate(446, 134)" opacity="0.85">
        <polygon points="0,42 54,0 108,42" fill="{pal["muted"]}"/>
        <rect x="10" y="42" width="88" height="72" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="26" y="60" width="20" height="20" rx="3" fill="{pal["accent_soft"]}"/>
        <rect x="62" y="60" width="20" height="20" rx="3" fill="{pal["accent_soft"]}"/>
        <rect x="44" y="88" width="20" height="26" rx="2" fill="{pal["cream"]}" opacity="0.7"/>
      </g>
      <!-- Sibling's promotion podium -->
      <g transform="translate(612, 114)" opacity="0.9">
        <rect x="0" y="76" width="38" height="58" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="42" y="34" width="42" height="100" rx="4" fill="{pal["accent"]}" opacity="0.88"/>
        <rect x="88" y="62" width="36" height="72" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        {star4(63, 14, 14, pal["cream"])}
      </g>
      <!-- Watching eyes of judgment above -->
      <g opacity="0.72">
        <path d="M 488 86 Q 536 52 584 86 Q 536 116 488 86 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="536" cy="86" r="11" fill="{pal["accent"]}"/>
        <circle cx="536" cy="86" r="4.5" fill="{pal["shadow"]}"/>
      </g>
      <!-- Weight arrows pressing down on small figure -->
      <line x1="504" y1="258" x2="564" y2="286" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <line x1="654" y1="254" x2="606" y2="286" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <line x1="586" y1="126" x2="586" y2="264" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.45"/>
      {figure(586, 286, pal["soft"], 0.48, 0.95)}
      <!-- Heavy floating dark disc above head -->
      <rect x="536" y="264" width="100" height="10" rx="5" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2"/>
    ''')


def _s015_03(pal: dict) -> str:
    """Horse at the river bank & clean separation between parent and child's study task."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Soft distant hills -->
      <path d="M 0 264 Q 190 198 380 260 T 800 248 L 800 372 L 0 372 Z" fill="{pal["shadow"]}" opacity="0.32"/>
      <!-- Clear vertical dashed boundary separating tasks -->
      <line x1="406" y1="62" x2="406" y2="394" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="9 9"/>
      <circle cx="406" cy="62" r="7" fill="{pal["accent"]}"/>
      <circle cx="406" cy="394" r="7" fill="{pal["accent"]}"/>
      <!-- LEFT: Flowing river & horse calmly refusing to be forced -->
      <path d="M 48 318 Q 160 296 270 318 T 386 314 L 386 372 L 48 372 Z" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2"/>
      <path d="M 76 338 Q 146 326 218 338 T 356 334" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.38"/>
      <path d="M 102 356 Q 190 348 282 356" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2.5" opacity="0.5"/>
      <!-- Sleek geometric horse silhouette standing calm with head lifted -->
      <g transform="translate(154, 150)">
        <path d="M 22 106 L 112 106 Q 134 106 142 82 L 154 34 L 182 28 L 194 42 L 166 56 L 156 108 L 152 172 L 136 172 L 136 128 L 122 128 L 114 172 L 98 172 L 106 128 L 52 128 L 48 172 L 32 172 L 32 124 L 18 172 L 4 172 L 14 114 Z"
              fill="{pal["cream"]}"/>
        <!-- Flowing tail -->
        <path d="M 18 108 Q -18 118 -20 158 Q 2 152 18 128 Z" fill="{pal["accent_soft"]}"/>
        <!-- Mane & calm eye -->
        <path d="M 152 34 Q 130 56 130 88 L 142 82 Z" fill="{pal["accent"]}"/>
        <circle cx="170" cy="39" r="3" fill="{pal["shadow"]}"/>
      </g>
      <!-- Slack gentle rope lying unforced on grass -->
      <path d="M 78 292 Q 112 316 146 284 Q 178 258 214 276" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      {figure(92, 188, pal["soft"], 0.78)}
      <!-- RIGHT: Warm study desk & open glowing book inside child's own ring -->
      {halo(598, 224, 134, pal["accent"], 0.42, 0.14)}
      <!-- Desk lamp casting cone of focus -->
      <path d="M 656 116 L 688 148 L 620 148 Z" fill="{pal["accent"]}"/>
      <rect x="650" y="148" width="8" height="106" rx="4" fill="{pal["cream"]}"/>
      <rect x="626" y="254" width="56" height="10" rx="5" fill="{pal["cream"]}"/>
      <polygon points="622,148 686,148 730,264 504,264" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Desk surface -->
      <rect x="464" y="264" width="268" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="488" y="280" width="14" height="92" fill="{pal["shadow"]}"/>
      <rect x="694" y="280" width="14" height="92" fill="{pal["shadow"]}"/>
      <!-- Open glowing book -->
      <g transform="translate(502, 214)">
        <path d="M 0 42 Q 44 26 84 44 L 84 52 Q 44 36 0 50 Z" fill="{pal["accent"]}"/>
        <path d="M 168 42 Q 124 26 84 44 L 84 52 Q 124 36 168 50 Z" fill="{pal["accent"]}"/>
        <path d="M 8 10 Q 46 -2 84 16 L 84 44 Q 44 26 8 40 Z" fill="{pal["cream"]}"/>
        <path d="M 160 10 Q 122 -2 84 16 L 84 44 Q 124 26 160 40 Z" fill="{pal["cream"]}"/>
        <line x1="22" y1="18" x2="70" y2="24" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="22" y1="29" x2="64" y2="34" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="98" y1="24" x2="146" y2="18" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="104" y1="34" x2="146" y2="29" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      {star4(584, 128, 12, pal["cream"])}
      {checkmark(466, 134, 20, pal["accent"], pal["cream"])}
    ''')


def _s015_04(pal: dict) -> str:
    """Gently declining an unwanted invitation to keep a warm serene evening home."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Night sky mood outside left -->
      <rect x="44" y="54" width="290" height="320" rx="16" fill="{pal["shadow"]}" opacity="0.52"/>
      <!-- Buzzing unwanted invitation envelope & phone -->
      <g transform="translate(122, 162) rotate(-10)">
        <rect x="0" y="0" width="144" height="96" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <polyline points="4,6 72,56 140,6" fill="none" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <!-- Vibration arcs -->
        <path d="M -22 20 Q -36 48 -22 76" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" opacity="0.72"/>
        <path d="M 166 20 Q 180 48 166 76" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" opacity="0.72"/>
        <circle cx="136" cy="4" r="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="127" y1="-5" x2="145" y2="13" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="145" y1="-5" x2="127" y2="13" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Solid closed doorway dividing outside demands from warm sanctuary -->
      <rect x="336" y="48" width="26" height="326" rx="6" fill="{pal["cream"]}"/>
      <circle cx="349" cy="236" r="7" fill="{pal["accent"]}"/>
      <!-- Polite curved boundary arc -->
      <path d="M 314 148 Q 282 214 314 280" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.65"/>
      <!-- RIGHT: Warm sanctuary interior -->
      <rect x="362" y="48" width="394" height="326" rx="16" fill="{pal["bg_mid"]}" opacity="0.62"/>
      <!-- Arched window with serene crescent moon & stars -->
      <path d="M 594 176 L 594 114 A 48 48 0 0 1 690 114 L 690 176 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 642 92 A 22 22 0 1 0 658 128 A 17 17 0 1 1 642 92 Z" fill="{pal["cream"]}"/>
      {star4(616, 118, 7, pal["accent"])}
      {star4(668, 146, 5.5, pal["cream"])}
      <!-- Warm halo around cozy evening sanctuary -->
      {halo(506, 232, 126, pal["accent"], 0.42, 0.16)}
      <!-- Armchair -->
      <path d="M 432 252 Q 432 210 474 210 L 538 210 Q 580 210 580 252 L 580 318 L 432 318 Z" fill="{pal["accent"]}"/>
      <rect x="412" y="274" width="34" height="58" rx="14" fill="{pal["cream"]}"/>
      <rect x="566" y="274" width="34" height="58" rx="14" fill="{pal["cream"]}"/>
      <rect x="444" y="302" width="124" height="30" rx="10" fill="{pal["cream"]}" opacity="0.92"/>
      <rect x="434" y="332" width="14" height="42" rx="4" fill="{pal["shadow"]}"/>
      <rect x="564" y="332" width="14" height="42" rx="4" fill="{pal["shadow"]}"/>
      <!-- Small side table with steaming warm mug -->
      <rect x="616" y="294" width="92" height="10" rx="5" fill="{pal["cream"]}"/>
      <rect x="656" y="304" width="12" height="70" fill="{pal["shadow"]}"/>
      <rect x="638" y="260" width="36" height="34" rx="6" fill="{pal["cream"]}"/>
      <path d="M 674 268 Q 688 268 688 278 Q 688 288 674 288" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      <path d="M 648 250 Q 642 238 652 228" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 664 250 Q 658 238 668 228" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Open calm book resting on cushion -->
      <rect x="478" y="280" width="56" height="22" rx="4" fill="{pal["shadow"]}" opacity="0.82"/>
      <line x1="506" y1="280" x2="506" y2="302" stroke="{pal["cream"]}" stroke-width="2"/>
    ''')


def _s015_05(pal: dict) -> str:
    """Hierarchical top-down praise vs genuine gratitude between equals on one level."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Vertical top-down praise/judgment hierarchy -->
      <!-- High pedestal -->
      <rect x="86" y="214" width="96" height="156" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      {figure(134, 88, pal["muted"], 0.72, 0.85)}
      <!-- Downward judgment arrows -->
      <line x1="184" y1="142" x2="256" y2="212" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="266,222 246,216 260,200" fill="{pal["muted"]}"/>
      <line x1="184" y1="168" x2="246" y2="230" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <!-- Small figure below holding plate -->
      {figure(292, 248, pal["soft"], 0.62, 0.88)}
      <ellipse cx="292" cy="296" rx="34" ry="8" fill="{pal["cream"]}" opacity="0.55"/>
      <!-- Subtle downward crown shadow -->
      <polygon points="104,58 118,40 134,54 150,40 164,58" fill="{pal["muted"]}" opacity="0.45"/>
      <!-- RIGHT: Equal horizontal relationship on luminous shared beam -->
      {halo(600, 198, 128, pal["accent"], 0.4, 0.14)}
      <!-- Level golden base beam -->
      <rect x="448" y="332" width="304" height="16" rx="8" fill="{pal["accent"]}"/>
      <!-- Two figures of exact equal height -->
      {figure(516, 152, pal["cream"], 0.88)}
      {figure(684, 152, pal["cream"], 0.88)}
      <!-- Horizontal equal gratitude bridge & heart spark -->
      <line x1="556" y1="214" x2="644" y2="214" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 600 232 C 578 214 576 194 590 190 C 596 188 599 193 600 197 C 601 193 604 188 610 190 C 624 194 622 214 600 232 Z"
            fill="{pal["accent"]}"/>
      <!-- Equal horizontal alignment guide lines -->
      <line x1="472" y1="152" x2="728" y2="152" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.32"/>
      {star4(600, 114, 14, pal["cream"])}
      {star4(498, 108, 7, pal["accent_soft"])}
      {star4(702, 108, 7, pal["accent_soft"])}
    ''')


def _s015_06(pal: dict) -> str:
    """Senior neighbor watering terrace plants and tending mail, feeling valuable again."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Distant sunset arc & tiny airplane showing traveling couple -->
      {halo(646, 114, 72, pal["accent_soft"], 0.34, 0.14)}
      <path d="M 548 112 Q 624 72 706 94" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="5 7" opacity="0.4"/>
      <polygon points="712,96 694,88 700,98 692,106" fill="{pal["cream"]}" opacity="0.78"/>
      <!-- Balcony balustrade in midground -->
      <rect x="64" y="254" width="672" height="12" rx="4" fill="{pal["cream"]}" opacity="0.32"/>
      {"".join(f'<rect x="{x}" y="266" width="12" height="100" fill="{pal["shadow"]}" opacity="0.65"/>' for x in range(88, 720, 62))}
      <!-- Glowing senior figure feeling renewed -->
      {halo(222, 178, 92, pal["accent"], 0.42, 0.16)}
      {figure(222, 166, pal["cream"], 0.94)}
      <!-- Watering can tilted pouring golden drops -->
      <g transform="translate(318, 198) rotate(24)">
        <rect x="0" y="0" width="70" height="52" rx="10" fill="{pal["accent"]}"/>
        <path d="M 0 12 Q -26 12 -26 30 Q -26 44 0 44" fill="none" stroke="{pal["accent"]}" stroke-width="8"/>
        <polygon points="70,18 116,4 120,24 70,40" fill="{pal["cream"]}"/>
      </g>
      <!-- Sparkling water droplets -->
      {"".join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="7" transform="rotate(-12 {x} {y})" fill="{pal["accent_soft"]}"/>' for x, y in [(434, 246), (452, 266), (426, 276), (468, 286), (446, 296), (484, 268)])}
      <!-- Lush blooming terrace plants -->
      <g transform="translate(462, 366)">
        <polygon points="-38,-68 38,-68 28,0 -28,0" fill="{pal["accent"]}"/>
        <rect x="-44" y="-80" width="88" height="14" rx="5" fill="{pal["cream"]}"/>
        <line x1="0" y1="-80" x2="0" y2="-168" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <ellipse cx="-26" cy="-112" rx="24" ry="11" transform="rotate(-34 -26 -112)" fill="{pal["cream"]}"/>
        <ellipse cx="26" cy="-112" rx="24" ry="11" transform="rotate(34 26 -112)" fill="{pal["cream"]}"/>
        <ellipse cx="-22" cy="-148" rx="22" ry="10" transform="rotate(-24 -22 -148)" fill="{pal["accent_soft"]}"/>
        <ellipse cx="22" cy="-148" rx="22" ry="10" transform="rotate(24 22 -148)" fill="{pal["accent_soft"]}"/>
        <circle cx="0" cy="-174" r="14" fill="{pal["accent"]}"/>
      </g>
      <!-- Second smaller blooming pot -->
      <g transform="translate(566, 366)">
        <polygon points="-24,-46 24,-46 18,0 -18,0" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <ellipse cx="-16" cy="-70" rx="16" ry="8" transform="rotate(-35 -16 -70)" fill="{pal["cream"]}"/>
        <ellipse cx="16" cy="-70" rx="16" ry="8" transform="rotate(35 16 -70)" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-86" r="10" fill="{pal["accent"]}"/>
      </g>
      <!-- Arched terrace mailbox holding neat envelopes -->
      <g transform="translate(626, 238)">
        <rect x="38" y="68" width="12" height="60" fill="{pal["shadow"]}"/>
        <path d="M 0 68 L 0 26 A 42 42 0 0 1 84 26 L 84 68 Z" fill="{pal["cream"]}"/>
        <rect x="14" y="24" width="56" height="10" rx="4" fill="{pal["shadow"]}"/>
        <rect x="20" y="10" width="38" height="26" rx="3" transform="rotate(-8 39 23)" fill="{pal["accent"]}"/>
        <rect x="58" y="4" width="10" height="36" rx="3" fill="{pal["accent"]}"/>
        <circle cx="63" cy="4" r="7" fill="{pal["cream"]}"/>
      </g>
      {star4(222, 82, 12, pal["cream"])}
    ''')


def _s015_07(pal: dict) -> str:
    """Dropping the whip of comparison and tall podium to walk calmly on an open road."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Distant dimmed obsession podium & tilted crown fading behind -->
      <g opacity="0.34">
        <rect x="92" y="220" width="56" height="156" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="152" y="142" width="68" height="234" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="224" y="248" width="52" height="128" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <polygon points="154,116 164,86 184,104 198,82 212,108 228,94 222,126" fill="{pal["muted"]}" transform="rotate(-14 190 104)"/>
      </g>
      <!-- Dropped whip curving harmlessly to the ground -->
      <path d="M 192 368 Q 254 328 312 356 Q 354 374 378 342" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <rect x="148" y="362" width="52" height="10" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Open luminous horizon & peaceful golden path -->
      {halo(578, 188, 152, pal["accent"], 0.36, 0.14)}
      <path d="M 332 376 L 560 226 L 598 226 L 748 376 Z" fill="{pal["accent"]}" opacity="0.28"/>
      <path d="M 332 376 L 560 226" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      <path d="M 748 376 L 598 226" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Calm symmetric hills -->
      <path d="M 304 376 Q 436 254 578 316 Q 690 264 780 376 Z" fill="{pal["shadow"]}" opacity="0.4"/>
      <!-- Ordinary radiant figure stepping serenely forward -->
      {figure(568, 156, pal["cream"], 0.98)}
      <circle cx="568" cy="156" r="34" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.65"/>
      <!-- Balanced soft constellation of ordinary stars -->
      {star4(442, 118, 9, pal["cream"])}
      {star4(686, 108, 11, pal["cream"])}
      {star4(632, 74, 7, pal["accent"])}
      {star4(498, 72, 6, pal["accent_soft"])}
      <circle cx="386" cy="162" r="4" fill="{pal["soft"]}"/>
      <circle cx="722" cy="186" r="5" fill="{pal["accent_soft"]}"/>
    ''')


def _s015_08(pal: dict) -> str:
    """Life is not a train track to a station, it is a flowing dance in every step."""
    return wrap_svg(f'''
      <!-- Upper-left faint train track & station box (crossed/faded metaphor) -->
      <g opacity="0.34">
        <line x1="62" y1="88" x2="366" y2="88" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="62" y1="106" x2="366" y2="106" stroke="{pal["muted"]}" stroke-width="4"/>
        {"".join(f'<line x1="{x}" y1="82" x2="{x}" y2="112" stroke="{pal["muted"]}" stroke-width="3"/>' for x in range(84, 340, 34))}
        <rect x="348" y="64" width="54" height="50" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="342,66 375,44 408,66" fill="{pal["muted"]}"/>
        <line x1="60" y1="54" x2="416" y2="122" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 6"/>
      </g>
      <!-- Concentric rhythm rings filling the main dance floor -->
      {halo(420, 266, 174, pal["accent"], 0.28, 0.08)}
      <ellipse cx="420" cy="316" rx="304" ry="72" fill="none" stroke="{pal["cream"]}" stroke-width="1.6" stroke-dasharray="7 9" opacity="0.28"/>
      <ellipse cx="420" cy="316" rx="218" ry="48" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.48"/>
      <!-- Sweeping luminous dance ribbon -->
      <path d="M 96 318 C 194 148 338 388 456 226 C 554 92 642 294 728 214"
            fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 96 332 C 194 162 338 402 456 240 C 554 106 642 308 728 228"
            fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.72"/>
      <!-- Rhythmic glowing stepping marks along the ribbon -->
      {"".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="6" transform="rotate({rot} {x} {y})" fill="{pal["cream"]}" opacity="0.78"/>'
               for x, y, rot in [(164, 290, -28), (242, 232, 22), (334, 304, -12), (496, 188, -22), (610, 226, 14)])}
      <!-- Swirling dancer silhouette centered in motion -->
      <g transform="translate(412, 226)">
        <circle cx="0" cy="-68" r="18" fill="{pal["cream"]}"/>
        <path d="M -8 -44 L 18 -38 L 42 18 L -34 26 Z" fill="{pal["cream"]}"/>
        <path d="M -38 -18 Q -6 -48 36 -56" fill="none" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <path d="M -20 26 L -48 76 M 18 22 L 58 62" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <path d="M -44 18 Q 2 42 54 10" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- Floating joyful sparkle shapes -->
      {star4(288, 178, 12, pal["cream"])}
      {star4(554, 134, 15, pal["accent"])}
      {star4(662, 168, 9, pal["cream"])}
      <circle cx="204" cy="188" r="6" fill="{pal["accent"]}"/>
      <circle cx="520" cy="288" r="7" fill="{pal["cream"]}"/>
    ''')


def _s015_09(pal: dict) -> str:
    """Locked contract/credit on the left vs open unconditional hands holding trust."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Heavy locked contract & chains (credit, not trust) -->
      <g transform="translate(114, 108)" opacity="0.86">
        <rect x="0" y="0" width="174" height="218" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <line x1="28" y1="44" x2="146" y2="44" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="28" y1="74" x2="132" y2="74" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="28" y1="104" x2="140" y2="104" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="28" y1="168" x2="112" y2="168" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
        <!-- Heavy chain bands across document -->
        <line x1="-10" y1="128" x2="184" y2="128" stroke="{pal["cream"]}" stroke-width="6" stroke-dasharray="16 8" opacity="0.5"/>
        <!-- Chunky padlock -->
        <path d="M 112 134 L 112 108 A 24 24 0 0 1 160 108 L 160 134" fill="none" stroke="{pal["muted"]}" stroke-width="9"/>
        <rect x="100" y="132" width="72" height="58" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <circle cx="136" cy="158" r="8" fill="{pal["shadow"]}"/>
        <rect x="132" y="160" width="8" height="16" rx="2" fill="{pal["shadow"]}"/>
      </g>
      <!-- RIGHT: Two open palms cradling a free glowing orb of trust -->
      {halo(600, 198, 128, pal["accent"], 0.45, 0.16)}
      <!-- Floating free luminous orb (zero locks, zero tethers) -->
      <circle cx="600" cy="186" r="46" fill="{pal["accent"]}"/>
      <path d="M 600 208 C 578 190 578 170 591 166 C 596 164 599 169 600 173 C 601 169 604 164 609 166 C 622 170 622 190 600 208 Z"
            fill="{pal["cream"]}"/>
      <!-- Open cupped left palm -->
      <path d="M 454 276 Q 512 316 588 286 Q 560 258 518 264 L 466 244 Z" fill="{pal["cream"]}"/>
      <rect x="424" y="248" width="44" height="34" rx="8" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Open cupped right palm -->
      <path d="M 746 276 Q 688 316 612 286 Q 640 258 682 264 L 734 244 Z" fill="{pal["cream"]}"/>
      <rect x="732" y="248" width="44" height="34" rx="8" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Subtle radiating trust sparks -->
      {star4(528, 124, 10, pal["cream"])}
      {star4(672, 124, 10, pal["cream"])}
      {star4(600, 96, 14, pal["accent_soft"])}
    ''')


# =============================================================================
# BOOK 62 — Colloqui con sé stesso (Marco Aurelio) — 11
# =============================================================================

def _s062_01(pal: dict) -> str:
    """Roman campaign tent on the stormy Danube with a serene inner lantern & journal."""
    rain = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 16}" y2="{y + 34}" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.24" stroke-linecap="round"/>'
        for x, y in [
            (92, 62), (146, 98), (112, 168), (178, 198), (82, 242),
            (634, 72), (694, 112), (736, 78), (668, 184), (722, 226), (654, 274),
        ]
    )
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Stormy Danube river waves outside -->
      <path d="M 0 340 Q 90 326 180 340 T 360 340 T 540 340 T 720 340 T 800 340 L 800 370 L 0 370 Z" fill="{pal["shadow"]}" opacity="0.7"/>
      {rain}
      <!-- Subtle lightning bolt far outside left -->
      <polyline points="148,54 128,104 152,104 132,158" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linejoin="round" opacity="0.58"/>
      <!-- Imperial Roman campaign tent -->
      <line x1="400" y1="62" x2="400" y2="118" stroke="{pal["accent"]}" stroke-width="5"/>
      <polygon points="400,68 468,84 400,102" fill="{pal["accent"]}"/>
      <polygon points="400,110 156,348 644,348" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <!-- Tent ropes staked down -->
      <line x1="156" y1="348" x2="96" y2="370" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="644" y1="348" x2="704" y2="370" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Warm triangular sanctuary opening inside tent -->
      <polygon points="400,164 294,348 506,348" fill="{pal["bg_mid"]}"/>
      {halo(400, 266, 98, pal["accent"], 0.45, 0.2)}
      <!-- Oil lamp flame -->
      <ellipse cx="400" cy="214" rx="18" ry="8" fill="{pal["cream"]}"/>
      <path d="M 400 176 C 414 196 412 208 400 208 C 388 208 386 196 400 176 Z" fill="{pal["accent"]}"/>
      <!-- Low writing table with open journal -->
      <rect x="334" y="302" width="132" height="12" rx="4" fill="{pal["cream"]}"/>
      <rect x="352" y="314" width="10" height="34" fill="{pal["shadow"]}"/>
      <rect x="438" y="314" width="10" height="34" fill="{pal["shadow"]}"/>
      <path d="M 358 286 L 400 294 L 442 286 L 442 302 L 358 302 Z" fill="{pal["cream"]}"/>
      <line x1="400" y1="292" x2="400" y2="302" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- Subtle Roman crest ring framing the calm inner axis -->
      <circle cx="400" cy="266" r="154" fill="none" stroke="{pal["accent"]}" stroke-width="1.4" stroke-dasharray="5 9" opacity="0.28"/>
    ''')


def _s062_02(pal: dict) -> str:
    """Unprepared commuter shattered by morning horn vs prepared commuter with calm shield."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Fragile expectation shattered by horn/chaos -->
      <circle cx="144" cy="128" r="34" fill="{pal["muted"]}" opacity="0.48"/>
      <!-- Sharp blaring horn arcs & chaotic zig-zags -->
      <g transform="translate(274, 154)">
        <polygon points="0,0 56,-28 56,28" fill="{pal["accent"]}" opacity="0.85"/>
        <rect x="-24" y="-12" width="24" height="24" rx="6" fill="{pal["cream"]}" opacity="0.72"/>
        <path d="M -38 -20 L -56 -32 M -44 0 L -68 0 M -38 20 L -56 32" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Cracked bubble over startled figure -->
      {figure(176, 224, pal["soft"], 0.8)}
      <path d="M 118 228 A 66 66 0 0 1 224 198" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="8 6" opacity="0.42"/>
      <polyline points="172,158 184,182 168,196 188,212" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- RIGHT: Calm morning sun & protective umbrella-shield deflecting spikes -->
      {halo(604, 128, 72, pal["accent"], 0.42, 0.16)}
      <circle cx="604" cy="128" r="34" fill="{pal["accent"]}"/>
      <!-- Curved calm umbrella dome deflecting small obstacles -->
      <path d="M 508 216 A 96 76 0 0 1 700 216 Z" fill="{pal["cream"]}"/>
      <line x1="604" y1="216" x2="604" y2="296" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 604 296 Q 604 312 588 312" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Small spiky obstacle dots bouncing harmlessly off dome -->
      <circle cx="512" cy="156" r="8" fill="{pal["muted"]}"/>
      <path d="M 526 164 L 548 152 M 526 164 L 516 138" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round"/>
      <circle cx="702" cy="172" r="9" fill="{pal["muted"]}"/>
      <path d="M 686 178 L 710 144" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round"/>
      <!-- Steady composed figure beneath -->
      {figure(604, 244, pal["accent"], 0.72)}
      {checkmark(688, 286, 18, pal["accent"], pal["cream"])}
    ''')


def _s062_03(pal: dict) -> str:
    """Identical neutral colleague silhouette creating stormy vs calm thought bubbles."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Faint corridor perspective lines behind -->
      <line x1="80" y1="48" x2="400" y2="176" stroke="{pal["cream"]}" stroke-width="1" opacity="0.16"/>
      <line x1="720" y1="48" x2="400" y2="176" stroke="{pal["cream"]}" stroke-width="1" opacity="0.16"/>
      <!-- Center: identical neutral walking colleague silhouette -->
      <circle cx="400" cy="212" r="56" fill="{pal["shadow"]}" opacity="0.5"/>
      {figure(400, 196, pal["muted"], 0.9)}
      <!-- Straight gaze / neutral arrows pointing equally outward -->
      <line x1="344" y1="224" x2="262" y2="206" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
      <line x1="456" y1="224" x2="538" y2="206" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
      <!-- LEFT: Observer with dark stormy inner commentary -->
      {figure(164, 242, pal["soft"], 0.74)}
      <circle cx="164" cy="128" r="78" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <circle cx="164" cy="212" r="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <!-- Dark storm cloud & sharp arrow lightning inside thought -->
      <path d="M 118 128 A 20 20 0 0 1 152 104 A 24 24 0 0 1 196 112 A 18 18 0 0 1 206 140 L 122 140 Z" fill="{pal["muted"]}"/>
      <polyline points="166,138 152,162 172,162 156,184" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linejoin="round"/>
      <!-- RIGHT: Observer with calm serene inner interpretation -->
      {figure(636, 242, pal["cream"], 0.74)}
      {halo(636, 128, 94, pal["accent"], 0.35, 0.14)}
      <circle cx="636" cy="128" r="78" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="636" cy="212" r="10" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Gentle horizon waves & calm dot inside thought -->
      <circle cx="636" cy="112" r="18" fill="{pal["accent"]}"/>
      <path d="M 592 148 Q 614 138 636 148 T 680 148" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 604 166 Q 636 156 668 166" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-linecap="round"/>
    ''')


def _s062_04(pal: dict) -> str:
    """Sculptural hourglass with dissolving concentric ripples showing impermanence."""
    rings = "".join(
        f'<circle cx="400" cy="226" r="{r}" fill="none" stroke="{pal["cream"] if i % 2 == 0 else pal["accent"]}" stroke-width="2" opacity="{op}"/>'
        for i, (r, op) in enumerate([(132, 0.45), (186, 0.3), (242, 0.2), (304, 0.12), (366, 0.06)])
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {rings}
      <!-- Center sculpted hourglass -->
      <g transform="translate(400, 224)">
        {halo(0, 0, 86, pal["accent"], 0.4, 0.12)}
        <!-- Top & bottom caps -->
        <rect x="-88" y="-128" width="176" height="16" rx="8" fill="{pal["cream"]}"/>
        <rect x="-88" y="112" width="176" height="16" rx="8" fill="{pal["cream"]}"/>
        <!-- Glass bulbs -->
        <path d="M -74 -112 C -74 -44 -20 -18 -8 0 C -20 18 -74 44 -74 112 L 74 112 C 74 44 20 18 8 0 C 20 -18 74 -44 74 -112 Z"
              fill="{pal["shadow"]}" fill-opacity="0.72" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Diminishing sand upper bulb -->
        <path d="M -52 -66 Q 0 -78 52 -66 C 34 -34 12 -18 4 -6 L -4 -6 C -12 -18 -34 -34 -52 -66 Z" fill="{pal["accent"]}"/>
        <!-- Falling thin stream of golden sand -->
        <line x1="0" y1="-6" x2="0" y2="82" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 4"/>
        <!-- Lower settled sand mound -->
        <path d="M -62 110 Q 0 46 62 110 Z" fill="{pal["accent"]}"/>
        <ellipse cx="0" cy="110" rx="62" ry="6" fill="{pal["accent_soft"]}"/>
      </g>
      <!-- Left small fading ghost silhouette of past disappointment -->
      <g transform="translate(152, 294)" opacity="0.34">
        <path d="M -24 0 L 24 0 L 18 82 L -18 82 Z" fill="{pal["muted"]}"/>
        <circle cx="0" cy="-18" r="14" fill="{pal["muted"]}"/>
      </g>
      <!-- Right warm glowing candle celebrating the fleeting present -->
      <g transform="translate(646, 266)">
        {halo(0, -18, 42, pal["accent"], 0.45, 0.2)}
        <rect x="-14" y="8" width="28" height="104" rx="5" fill="{pal["cream"]}"/>
        <path d="M 0 -38 C 16 -14 14 4 0 4 C -14 4 -16 -14 0 -38 Z" fill="{pal["accent"]}"/>
        <ellipse cx="0" cy="110" rx="34" ry="8" fill="{pal["accent_soft"]}" opacity="0.65"/>
      </g>
    ''')


def _s062_05(pal: dict) -> str:
    """Canceled train platform: angry pacing passenger vs calm passenger opening a notebook."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Overhead station canopy -->
      <polygon points="48,96 752,96 720,126 80,126" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.8"/>
      <rect x="134" y="126" width="12" height="244" fill="{pal["shadow"]}"/>
      <rect x="654" y="126" width="12" height="244" fill="{pal["shadow"]}"/>
      <!-- Hanging station lamp glow -->
      <rect x="374" y="126" width="52" height="14" rx="5" fill="{pal["cream"]}"/>
      <polygon points="374,140 426,140 546,370 254,370" fill="{pal["accent"]}" opacity="0.08"/>
      <!-- Bold stop/canceled signal disc on left rail track -->
      <line x1="176" y1="210" x2="176" y2="370" stroke="{pal["muted"]}" stroke-width="6"/>
      <circle cx="176" cy="198" r="28" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <rect x="158" y="192" width="36" height="12" rx="4" fill="{pal["accent"]}"/>
      <!-- Left: frustrated passenger with spiky sigh clouds -->
      {figure(278, 208, pal["muted"], 0.82, 0.78)}
      <path d="M 244 166 L 230 148 M 278 158 L 278 136 M 312 166 L 326 148" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Right: slatted wooden bench & serene passenger writing project outline -->
      <g transform="translate(454, 294)">
        <rect x="0" y="0" width="186" height="12" rx="4" fill="{pal["cream"]}" opacity="0.82"/>
        <rect x="0" y="-38" width="186" height="10" rx="4" fill="{pal["cream"]}" opacity="0.62"/>
        <rect x="16" y="12" width="12" height="64" fill="{pal["shadow"]}"/>
        <rect x="158" y="12" width="12" height="64" fill="{pal["shadow"]}"/>
      </g>
      {halo(548, 232, 92, pal["accent"], 0.42, 0.16)}
      {figure(548, 198, pal["cream"], 0.72)}
      <!-- Glowing open notebook held in hands -->
      <g transform="translate(508, 246)">
        <polygon points="0,8 40,0 80,8 80,44 40,36 0,44" fill="{pal["accent"]}"/>
        <line x1="12" y1="16" x2="32" y2="12" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="12" y1="26" x2="32" y2="22" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="48" y1="12" x2="68" y2="16" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="48" y1="22" x2="68" y2="26" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      {star4(622, 166, 12, pal["cream"])}
    ''')


def _s062_06(pal: dict) -> str:
    """Noisy spiraling meeting bubbles contrasted with quiet crisp action completing the job."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Endless circular debate cloud -->
      <g opacity="0.72">
        <rect x="78" y="102" width="128" height="64" rx="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="104" y1="134" x2="180" y2="134" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="192" y="148" width="144" height="72" rx="26" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="222" y1="184" x2="306" y2="184" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="108" y="216" width="136" height="64" rx="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="136" y1="248" x2="216" y2="248" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Looping idle arrow going nowhere -->
        <path d="M 284 268 A 34 34 0 1 1 256 294" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="5 5" opacity="0.5"/>
        <polygon points="246,288 264,296 248,308" fill="{pal["cream"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Quiet decisive execution stacking clean golden blocks & check -->
      {halo(600, 214, 128, pal["accent"], 0.4, 0.14)}
      <rect x="486" y="88" width="228" height="248" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Clean completed task bars -->
      <rect x="518" y="128" width="118" height="16" rx="8" fill="{pal["cream"]}"/>
      {checkmark(674, 136, 16, pal["accent"], pal["cream"])}
      <rect x="518" y="182" width="118" height="16" rx="8" fill="{pal["cream"]}"/>
      {checkmark(674, 190, 16, pal["accent"], pal["cream"])}
      <rect x="518" y="236" width="118" height="16" rx="8" fill="{pal["accent"]}"/>
      {checkmark(674, 244, 16, pal["accent"], pal["cream"])}
      <!-- Crisp foundation bar beneath -->
      <rect x="518" y="286" width="166" height="12" rx="6" fill="{pal["accent_soft"]}" opacity="0.65"/>
      {star4(728, 86, 13, pal["accent"])}
    ''')


def _s062_07(pal: dict) -> str:
    """Inner citadel sanctuary housed securely inside a calm human profile."""
    return wrap_svg(f'''
      {floor_band(pal, 392)}
      <!-- Faint distant escape fantasies: sailboat (left) & mountains (right) -->
      <g opacity="0.28">
        <path d="M 74 148 Q 118 140 162 148" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <polygon points="104,142 138,142 126,110" fill="{pal["cream"]}"/>
        <polygon points="94,148 146,148 136,162 104,162" fill="{pal["muted"]}"/>
      </g>
      <g opacity="0.28">
        <polygon points="622,162 666,94 708,162" fill="{pal["muted"]}"/>
        <polygon points="668,162 706,112 746,162" fill="{pal["cream"]}"/>
      </g>
      <!-- Outer protective geometric rings surrounding the mind -->
      <circle cx="400" cy="224" r="186" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="6 10" opacity="0.22"/>
      {halo(400, 224, 148, pal["accent"], 0.42, 0.14)}
      <!-- Calm monumental head/bust silhouette centered -->
      <path d="M 284 392 L 284 334 C 242 308 232 246 250 184 C 266 122 326 84 398 84 C 482 84 536 138 536 218 C 536 270 508 316 468 334 L 468 392 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Stepped inner classical citadel / Roman arched sanctuary glowing inside -->
      <g transform="translate(400, 226)">
        <rect x="-82" y="42" width="164" height="20" rx="4" fill="{pal["cream"]}"/>
        <rect x="-66" y="-22" width="14" height="64" fill="{pal["cream"]}"/>
        <rect x="-24" y="-22" width="14" height="64" fill="{pal["cream"]}"/>
        <rect x="10" y="-22" width="14" height="64" fill="{pal["cream"]}"/>
        <rect x="52" y="-22" width="14" height="64" fill="{pal["cream"]}"/>
        <!-- Glowing center inner flame arch -->
        <path d="M -20 42 L -20 8 A 20 20 0 0 1 20 8 L 20 42 Z" fill="{pal["accent"]}"/>
        <circle cx="0" cy="14" r="7" fill="{pal["cream"]}"/>
        <!-- Classical pediment roof -->
        <polygon points="-88,-24 0,-74 88,-24" fill="{pal["accent"]}"/>
        <rect x="-82" y="-26" width="164" height="10" rx="3" fill="{pal["cream"]}"/>
      </g>
      {star4(400, 56, 12, pal["accent"])}
    ''')


def _s062_08(pal: dict) -> str:
    """Marionette strings pulling toward a vibrating phone being cleanly snipped free."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Marionette wooden control crossbar above left -->
      <rect x="136" y="64" width="212" height="18" rx="6" fill="{pal["muted"]}" transform="rotate(-6 242 73)"/>
      <line x1="242" y1="34" x2="242" y2="66" stroke="{pal["muted"]}" stroke-width="5"/>
      <!-- Taut puppet strings pulled downward -->
      <line x1="168" y1="84" x2="188" y2="218" stroke="{pal["cream"]}" stroke-width="2" opacity="0.58"/>
      <line x1="242" y1="78" x2="238" y2="196" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.8"/>
      <line x1="316" y1="74" x2="294" y2="218" stroke="{pal["cream"]}" stroke-width="2" opacity="0.58"/>
      <!-- Left: vibrating buzzing smartphone pulling attention -->
      <g transform="translate(178, 206) rotate(-8)">
        <rect x="0" y="0" width="96" height="156" rx="18" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <rect x="14" y="22" width="68" height="104" rx="8" fill="{pal["bg_mid"]}"/>
        <circle cx="48" cy="142" r="6" fill="{pal["muted"]}"/>
        <!-- Notification alert dot & pulsing buzz arcs -->
        <circle cx="88" cy="14" r="14" fill="{pal["accent"]}"/>
        <path d="M -22 36 Q -36 74 -22 112" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M 118 36 Q 132 74 118 112" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Center golden cutting arc / sleek scissors snipping the control thread -->
      <g transform="translate(384, 152) rotate(-18)">
        {halo(0, 0, 52, pal["accent"], 0.45, 0.16)}
        <line x1="-68" y1="0" x2="48" y2="0" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="8 8"/>
        <polygon points="-28,-8 44,0 -28,8" fill="{pal["cream"]}"/>
        <polygon points="-28,16 38,-6 -28,-16" fill="{pal["accent"]}" opacity="0.88"/>
        <circle cx="-36" cy="-12" r="12" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="-36" cy="14" r="12" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      </g>
      <!-- Right: calm focused desk document & golden pen free from strings -->
      <g transform="translate(494, 114)">
        {halo(96, 128, 126, pal["accent"], 0.36, 0.14)}
        <rect x="0" y="0" width="192" height="242" rx="14" fill="{pal["cream"]}"/>
        <rect x="28" y="34" width="96" height="12" rx="6" fill="{pal["accent"]}"/>
        <rect x="28" y="72" width="136" height="9" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        <rect x="28" y="102" width="122" height="9" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        <rect x="28" y="132" width="136" height="9" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        <rect x="28" y="162" width="108" height="9" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        {checkmark(152, 200, 19, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s062_09(pal: dict) -> str:
    """View from above: curving orbital Earth horizon dwarfing tiny fleeting city sparks."""
    stars = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pal["cream"]}" opacity="{op}"/>'
        for x, y, r, op in [
            (92, 74, 2.5, 0.7), (168, 52, 1.8, 0.5), (254, 108, 3, 0.8), (348, 62, 2, 0.6),
            (462, 54, 2.4, 0.75), (566, 98, 2, 0.55), (674, 62, 3, 0.82), (728, 134, 1.8, 0.5),
            (114, 168, 2, 0.48), (626, 152, 2.2, 0.6),
        ]
    )
    city_dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pal["accent"]}" opacity="0.88"/>'
        for x, y, r in [
            (256, 304, 4), (318, 286, 5.5), (384, 268, 4.5), (434, 276, 6), (508, 294, 4.5),
            (552, 318, 3.5), (218, 336, 3.5), (362, 326, 3), (476, 332, 3.5),
        ]
    )
    return wrap_svg(f'''
      {stars}
      {star4(204, 88, 9, pal["accent"])}
      {star4(584, 66, 11, pal["cream"])}
      <!-- Deep orbital latitude rings -->
      <ellipse cx="400" cy="496" rx="520" ry="308" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="6 10" opacity="0.22"/>
      <ellipse cx="400" cy="496" rx="442" ry="266" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.34"/>
      <!-- Atmospheric luminous halo & curved Earth globe -->
      <circle cx="400" cy="542" r="348" fill="{pal["accent"]}" opacity="0.14"/>
      <circle cx="400" cy="542" r="316" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Swirling calm cloud arcs -->
      <path d="M 164 334 Q 268 292 384 316" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.22"/>
      <path d="M 418 298 Q 528 282 642 332" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.22"/>
      <!-- Tiny luminous city network lines connecting human scale -->
      <polyline points="256,304 318,286 384,268 434,276 508,294 552,318" fill="none" stroke="{pal["accent_soft"]}" stroke-width="1.8" opacity="0.62"/>
      {city_dots}
      <!-- Floating orbital eye/perspective symbol above -->
      <path d="M 352 138 Q 400 104 448 138 Q 400 172 352 138 Z" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="138" r="11" fill="{pal["accent"]}"/>
      <line x1="400" y1="172" x2="400" y2="232" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 7" opacity="0.65"/>
    ''')


def _s062_10(pal: dict) -> str:
    """Stripping luxury aura: ornate goblet reveals grapes; purple robe reveals murex shell."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Two clean vertical museum pedestals -->
      <rect x="132" y="314" width="166" height="62" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="502" y="314" width="166" height="62" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- LEFT: Dotted lifted goblet aura revealing humble grape cluster -->
      <g transform="translate(215, 224)">
        <!-- Lifted dashed ornate wine goblet outline -->
        <path d="M -54 -138 L 54 -138 Q 48 -64 0 -64 Q -48 -64 -54 -138 Z" fill="none" stroke="{pal["muted"]}" stroke-width="2.8" stroke-dasharray="6 6"/>
        <line x1="0" y1="-64" x2="0" y2="-18" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <path d="M 0 -46 L 0 -10" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <polygon points="-8,-14 8,-14 0,-4" fill="{pal["accent"]}"/>
        <!-- Real substance: simple grape cluster glowing cleanly -->
        {halo(0, 42, 62, pal["accent"], 0.4, 0.14)}
        <circle cx="-22" cy="22" r="14" fill="{pal["cream"]}"/>
        <circle cx="0" cy="22" r="14" fill="{pal["cream"]}"/>
        <circle cx="22" cy="22" r="14" fill="{pal["cream"]}"/>
        <circle cx="-11" cy="44" r="14" fill="{pal["accent"]}"/>
        <circle cx="11" cy="44" r="14" fill="{pal["accent"]}"/>
        <circle cx="0" cy="66" r="14" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Dotted imperial robe aura revealing humble spiral seashell & wool -->
      <g transform="translate(585, 224)">
        <!-- Lifted dashed imperial mantle -->
        <path d="M -56 -138 L 56 -138 L 76 -48 L -76 -48 Z" fill="none" stroke="{pal["muted"]}" stroke-width="2.8" stroke-dasharray="6 6"/>
        <path d="M 0 -46 L 0 -10" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <polygon points="-8,-14 8,-14 0,-4" fill="{pal["accent"]}"/>
        <!-- Real substance: minimalist spiral murex shell + drop -->
        {halo(0, 42, 62, pal["accent"], 0.4, 0.14)}
        <path d="M -42 54 C -42 14 -6 2 32 22 C 56 34 48 68 18 72 L -36 72 Z" fill="{pal["cream"]}"/>
        <path d="M 10 44 A 16 16 0 1 1 28 32 A 9 9 0 1 1 20 42" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
        <circle cx="-28" cy="18" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Center horizontal balance magnifying lens bridging both -->
      <circle cx="400" cy="214" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.72"/>
      <line x1="400" y1="260" x2="400" y2="338" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.72"/>
      <line x1="378" y1="214" x2="422" y2="214" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s062_11(pal: dict) -> str:
    """Interlocking gears and twin harmonious arches supporting a unified golden keystone."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Interlocking synchronized gears beneath arch -->
      {gear(332, 276, 62, 48, 10, pal["cream"], pal["bg_mid"], pal["accent"])}
      {gear(468, 276, 62, 48, 10, pal["accent"], pal["bg_mid"], pal["cream"])}
      <!-- Twin harmonious supporting pillars -->
      <rect x="136" y="162" width="54" height="214" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="610" y="162" width="54" height="214" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Symmetrical golden arch connecting both sides to keystone -->
      <path d="M 163 168 A 237 132 0 0 1 637 168" fill="none" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
      <path d="M 192 178 A 208 106 0 0 1 608 178" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.5"/>
      <!-- Shared keystone sphere at apex -->
      {halo(400, 74, 52, pal["accent"], 0.48, 0.2)}
      <circle cx="400" cy="74" r="24" fill="{pal["cream"]}"/>
      <circle cx="400" cy="74" r="10" fill="{pal["accent"]}"/>
      <!-- Two figures working together inside the pillars pushing center upward -->
      {figure(228, 232, pal["cream"], 0.68)}
      {figure(572, 232, pal["cream"], 0.68)}
      {star4(278, 106, 9, pal["cream"])}
      {star4(522, 106, 9, pal["cream"])}
    ''')


# =============================================================================
# BOOK 65 — L'ostacolo è la via (Ryan Holiday) — 8
# =============================================================================

def _s065_01(pal: dict) -> str:
    """Edison's laboratory fire watched calmly, turning loss into three clear steps."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- West Orange factory building & tall chimneys in silhouette -->
      <rect x="78" y="218" width="292" height="156" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="116" y="138" width="28" height="80" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="166" y="158" width="24" height="60" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      {"".join(f'<rect x="{x}" y="252" width="38" height="44" rx="4" fill="{pal["accent"]}" opacity="0.48"/>' for x in [104, 162, 220, 278])}
      <!-- Towering stylized editorial flames rising calmly -->
      {halo(224, 186, 134, pal["accent"], 0.34, 0.16)}
      <path d="M 118 228 C 102 156 164 148 168 84 C 218 118 242 62 278 134 C 314 114 338 166 328 228 Z" fill="{pal["accent"]}"/>
      <path d="M 164 228 C 154 176 196 172 212 126 C 244 154 274 142 284 228 Z" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Calm composed figure watching from foreground right -->
      {figure(456, 206, pal["cream"], 0.88)}
      <!-- Three ascending golden step medallions (perception -> action -> will) -->
      <path d="M 526 296 L 708 114" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <circle cx="546" cy="276" r="28" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <path d="M 528 276 Q 546 262 564 276 Q 546 290 528 276 Z" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="546" cy="276" r="5" fill="{pal["accent"]}"/>
      <circle cx="624" cy="198" r="28" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <polygon points="614,186 638,198 614,210" fill="{pal["accent"]}"/>
      <circle cx="702" cy="120" r="28" fill="{pal["accent"]}"/>
      <path d="M 702 102 L 718 110 L 718 124 C 718 134 702 140 702 140 C 702 140 686 134 686 124 L 686 110 Z" fill="{pal["cream"]}"/>
    ''')


def _s065_02(pal: dict) -> str:
    """Drama storm over rejection vs magnifying lens revealing the exact objection in notes."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Drama magnifying a single rejection into a shattered storm -->
      <rect x="86" y="138" width="218" height="142" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="158" y1="184" x2="232" y2="238" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <line x1="232" y1="184" x2="158" y2="238" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <!-- Heavy dramatic storm cloud descending above screen -->
      <path d="M 102 126 A 30 30 0 0 1 154 96 A 38 38 0 0 1 224 102 A 28 28 0 0 1 268 126 Z" fill="{pal["muted"]}" opacity="0.72"/>
      <polyline points="178,128 164,154 186,154 170,178" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.5"/>
      <!-- RIGHT: Calm note card with magnifying glass highlighting the exact key node -->
      {halo(600, 206, 134, pal["accent"], 0.4, 0.14)}
      <rect x="488" y="96" width="224" height="248" rx="12" fill="{pal["cream"]}"/>
      <rect x="518" y="132" width="144" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.38"/>
      <rect x="518" y="164" width="164" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.38"/>
      <rect x="518" y="196" width="152" height="10" rx="5" fill="{pal["accent"]}"/>
      <rect x="518" y="228" width="136" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.38"/>
      <rect x="518" y="260" width="156" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.38"/>
      <!-- Crisp magnifying glass centered on the highlighted objection line -->
      <circle cx="598" cy="201" r="46" fill="{pal["accent"]}" fill-opacity="0.16" stroke="{pal["shadow"]}" stroke-width="8"/>
      <circle cx="598" cy="201" r="46" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="631" y1="234" x2="682" y2="288" stroke="{pal["shadow"]}" stroke-width="11" stroke-linecap="round"/>
      {star4(598, 201, 16, pal["accent"])}
    ''')


def _s065_03(pal: dict) -> str:
    """Ignore the distant scoreboard trophy; focus strictly on the next luminous step."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Distant dimmed scoreboard grid & trophy silhouette in upper background -->
      <g opacity="0.28">
        <rect x="268" y="46" width="264" height="84" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="296" y="68" width="84" height="40" rx="4" fill="{pal["muted"]}" opacity="0.4"/>
        <rect x="420" y="68" width="84" height="40" rx="4" fill="{pal["muted"]}" opacity="0.4"/>
        <!-- Subtle trophy cup fading far away -->
        <path d="M 656 76 L 696 76 L 690 112 Q 676 126 662 112 Z" fill="{pal["muted"]}"/>
        <rect x="672" y="120" width="8" height="22" fill="{pal["muted"]}"/>
        <rect x="658" y="142" width="36" height="8" rx="3" fill="{pal["muted"]}"/>
      </g>
      <!-- Converging perspective field yard-lines -->
      <line x1="112" y1="378" x2="368" y2="162" stroke="{pal["cream"]}" stroke-width="2" opacity="0.22"/>
      <line x1="688" y1="378" x2="432" y2="162" stroke="{pal["cream"]}" stroke-width="2" opacity="0.22"/>
      <line x1="210" y1="316" x2="590" y2="316" stroke="{pal["cream"]}" stroke-width="2" opacity="0.2"/>
      <line x1="286" y1="248" x2="514" y2="248" stroke="{pal["cream"]}" stroke-width="2" opacity="0.2"/>
      <line x1="340" y1="196" x2="460" y2="196" stroke="{pal["cream"]}" stroke-width="2" opacity="0.2"/>
      <!-- Focused luminous bullseye solely on the ONE next step -->
      {halo(400, 326, 114, pal["accent"], 0.45, 0.16)}
      <ellipse cx="400" cy="336" rx="96" ry="24" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      <ellipse cx="400" cy="336" rx="52" ry="13" fill="{pal["accent"]}"/>
      <!-- Minimalist focused sprinter/figure stepping onto that single mark -->
      <g transform="translate(384, 212)">
        <circle cx="24" cy="-34" r="18" fill="{pal["cream"]}"/>
        <path d="M -8 24 L 22 -8 L 54 12 L 42 54 L 6 58 Z" fill="{pal["cream"]}"/>
        <line x1="18" y1="54" x2="12" y2="118" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="38" y1="50" x2="72" y2="92" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      </g>
      <!-- Forward quiet arrow indicating ONLY the next move -->
      <path d="M 484 316 L 548 282" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" stroke-dasharray="6 6"/>
      <polygon points="560,276 536,274 546,294" fill="{pal["cream"]}"/>
    ''')


def _s065_04(pal: dict) -> str:
    """Demosthenes training his voice against crashing ocean waves with small pebbles."""
    return wrap_svg(f'''
      <!-- Dramatic layered curling ocean waves left -->
      <path d="M 0 388 L 0 184 Q 98 112 184 188 Q 254 248 220 318 L 0 388 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.72"/>
      <path d="M 0 282 C 94 214 196 154 294 124 C 242 188 268 242 356 274 C 316 332 232 368 0 388 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 86 218 Q 186 138 294 124" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="308" cy="112" r="8" fill="{pal["cream"]}"/>
      <circle cx="332" cy="138" r="5" fill="{pal["cream"]}" opacity="0.8"/>
      <circle cx="288" cy="96" r="5.5" fill="{pal["accent_soft"]}"/>
      <!-- Rocky cliff promontory on right -->
      <path d="M 448 396 L 494 298 L 574 282 L 758 296 L 758 396 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Demosthenes draped orator silhouette projecting golden voice rings -->
      {halo(574, 178, 92, pal["accent"], 0.38, 0.14)}
      <circle cx="574" cy="146" r="20" fill="{pal["cream"]}"/>
      <path d="M 548 286 L 548 202 Q 574 176 604 202 L 620 286 Z" fill="{pal["cream"]}"/>
      <path d="M 556 208 L 614 236 L 604 286 L 560 286 Z" fill="{pal["accent"]}" opacity="0.85"/>
      <!-- Strong expanding smooth golden voice wave arcs cutting right back through storm -->
      <path d="M 524 126 A 42 42 0 0 0 524 174" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <path d="M 490 102 A 76 76 0 0 0 490 198" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round" opacity="0.82"/>
      <path d="M 452 78 A 112 112 0 0 0 452 222" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.65"/>
      <!-- Smooth small pebbles resting beside orator on rock ledge -->
      <ellipse cx="516" cy="318" rx="14" ry="8" fill="{pal["cream"]}"/>
      <ellipse cx="546" cy="326" rx="11" ry="7" fill="{pal["accent_soft"]}"/>
      <ellipse cx="572" cy="316" rx="9" ry="6" fill="{pal["cream"]}"/>
      {floor_band(pal, 396)}
    ''')


def _s065_05(pal: dict) -> str:
    """Dropped Wi-Fi panic during presentation vs calm local backup & printed outline."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Broken Wi-Fi signal causing freeze & panic -->
      <g transform="translate(200, 152)">
        <rect x="-112" y="-66" width="224" height="148" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <!-- Broken Wi-Fi arcs -->
        <path d="M -46 -4 A 64 64 0 0 1 46 -4" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M -28 18 A 38 38 0 0 1 28 18" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="0" cy="40" r="8" fill="{pal["muted"]}"/>
        <line x1="-48" y1="-24" x2="48" y2="54" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
      <!-- Startled silhouette with jagged panic zigzags -->
      {figure(200, 266, pal["soft"], 0.6)}
      <path d="M 142 252 L 154 242 L 146 232 M 258 252 L 246 242 L 254 232" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- RIGHT: Prepared speaker with offline backup folder & printed cards -->
      {halo(600, 206, 134, pal["accent"], 0.42, 0.14)}
      <!-- Crisp connected local drive icon -->
      <rect x="498" y="96" width="128" height="96" rx="12" fill="{pal["cream"]}"/>
      <rect x="518" y="118" width="88" height="12" rx="6" fill="{pal["accent"]}"/>
      <circle cx="534" cy="158" r="7" fill="{pal["accent"]}"/>
      <circle cx="558" cy="158" r="7" fill="{pal["shadow"]}" opacity="0.4"/>
      <line x1="626" y1="144" x2="664" y2="144" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="668,144 652,134 652,154" fill="{pal["accent"]}"/>
      <!-- Printed clean outline stack -->
      <g transform="translate(566, 206)">
        <rect x="14" y="14" width="114" height="142" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <rect x="0" y="0" width="114" height="142" rx="8" fill="{pal["cream"]}"/>
        <rect x="20" y="28" width="74" height="9" rx="4" fill="{pal["accent"]}"/>
        <rect x="20" y="54" width="74" height="7" rx="3" fill="{pal["shadow"]}" opacity="0.45"/>
        <rect x="20" y="76" width="60" height="7" rx="3" fill="{pal["shadow"]}" opacity="0.45"/>
        <rect x="20" y="98" width="74" height="7" rx="3" fill="{pal["shadow"]}" opacity="0.45"/>
      </g>
      {checkmark(702, 144, 24, pal["accent"], pal["cream"])}
    ''')


def _s065_06(pal: dict) -> str:
    """Broken contract chain opening up to an artisan's radiant independent new venture."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: heavy broken iron chain links falling open -->
      <g transform="translate(148, 224)">
        <rect x="-56" y="-20" width="78" height="36" rx="18" transform="rotate(-24)" fill="none" stroke="{pal["muted"]}" stroke-width="10"/>
        <path d="M 38 -36 L 68 -52 A 18 18 0 0 1 94 -26 L 66 2" fill="none" stroke="{pal["muted"]}" stroke-width="10" stroke-linecap="round"/>
        <path d="M 60 36 L 86 58" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="6 6"/>
      </g>
      <!-- Dynamic golden sprout/compass rising directly out of the break -->
      {halo(494, 204, 146, pal["accent"], 0.44, 0.16)}
      <path d="M 218 232 Q 328 232 376 164 T 566 122" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="586,120 554,106 558,136" fill="{pal["accent"]}"/>
      <!-- Right: sturdy artisan workbench & glowing new emblem -->
      <rect x="372" y="274" width="286" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="398" y="292" width="18" height="84" fill="{pal["shadow"]}"/>
      <rect x="614" y="292" width="18" height="84" fill="{pal["shadow"]}"/>
      <!-- Sculptural compass & flourishing leaf emblem hovering above bench -->
      <g transform="translate(514, 212)">
        <line x1="0" y1="-54" x2="-36" y2="54" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <line x1="0" y1="-54" x2="36" y2="54" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <circle cx="0" cy="-56" r="14" fill="{pal["accent"]}"/>
        <path d="M -22 6 A 36 36 0 0 0 22 6" fill="none" stroke="{pal["accent"]}" stroke-width="4.5"/>
      </g>
      <!-- Radiant workshop pennant & stars -->
      <polygon points="628,154 708,176 628,198" fill="{pal["accent"]}"/>
      <line x1="628" y1="150" x2="628" y2="274" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      {star4(388, 126, 12, pal["cream"])}
      {star4(686, 114, 14, pal["accent_soft"])}
    ''')


def _s065_07(pal: dict) -> str:
    """Gandhi's Salt March: peaceful balance lever flipping heavy force upward into light."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle coastal horizon & glistening pyramid mounds of salt -->
      <path d="M 0 326 Q 160 310 320 326 T 640 326 T 800 326 L 800 372 L 0 372 Z" fill="{pal["shadow"]}" opacity="0.45"/>
      <polygon points="58,372 104,316 150,372" fill="{pal["cream"]}" opacity="0.9"/>
      <polygon points="122,372 158,334 194,372" fill="{pal["cream"]}" opacity="0.65"/>
      <!-- Dramatic tilted fulcrum balance lever -->
      <polygon points="400,308 368,372 432,372" fill="{pal["accent"]}"/>
      <g transform="translate(400, 308) rotate(-14)">
        <rect x="-258" y="-12" width="516" height="20" rx="8" fill="{pal["cream"]}"/>
        <!-- Heavy dark block of empire force pressing downward on left -->
        <rect x="-242" y="-114" width="108" height="102" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="-224" y1="-92" x2="-152" y2="-92" stroke="{pal["muted"]}" stroke-width="6"/>
        <line x1="-224" y1="-64" x2="-152" y2="-64" stroke="{pal["muted"]}" stroke-width="6"/>
        <!-- Radiant golden sphere lifted high into light by the opponent's own weight -->
        <circle cx="192" cy="-58" r="46" fill="{pal["accent"]}"/>
        <circle cx="192" cy="-58" r="24" fill="{pal["cream"]}" opacity="0.88"/>
      </g>
      <!-- Peaceful marching silhouettes walking steadily along lower path -->
      {figure(292, 266, pal["cream"], 0.44, 0.85)}
      {figure(338, 266, pal["cream"], 0.44, 0.92)}
      <!-- Small radiant halo around lifted globe -->
      {halo(578, 198, 92, pal["accent"], 0.44, 0.16)}
      {star4(578, 86, 13, pal["cream"])}
      {star4(668, 136, 9, pal["accent_soft"])}
    ''')


def _s065_08(pal: dict) -> str:
    """Strategic overhead map of Vicksburg siege: winding river, failed loops, bold flanking arc."""
    return wrap_svg(f'''
      <!-- Parchment tactical map border -->
      <rect x="52" y="42" width="696" height="366" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.82"/>
      <!-- Winding Mississippi river & marsh loops -->
      <path d="M 118 44 C 244 102 128 214 294 218 C 436 222 362 112 486 148 C 564 172 444 278 584 316 C 656 336 694 374 746 392"
            fill="none" stroke="{pal["bg_mid"]}" stroke-width="48" stroke-linecap="round"/>
      <path d="M 118 44 C 244 102 128 214 294 218 C 436 222 362 112 486 148 C 564 172 444 278 584 316 C 656 336 694 374 746 392"
            fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28"/>
      <!-- Failed dead-end canal attempts (faded dashed lines) -->
      <path d="M 218 112 Q 284 74 348 118" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 7"/>
      <path d="M 252 178 Q 308 134 376 168" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 7"/>
      <!-- Subtle marsh lines -->
      {"".join(f'<line x1="{x}" y1="{y}" x2="{x + 34}" y2="{y}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.38"/>'
               for x, y in [(116, 134), (138, 152), (104, 248), (156, 266), (348, 294), (372, 312)])}
      <!-- Star fortress at Vicksburg bluff -->
      <g transform="translate(514, 186)">
        {halo(0, 0, 62, pal["accent"], 0.42, 0.16)}
        <polygon points="0,-38 14,-14 40,-18 22,2 34,28 8,18 -14,38 -16,12 -42,2 -18,-14 -24,-36 -2,-20"
                 fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="3"/>
        <circle cx="0" cy="0" r="10" fill="{pal["accent"]}"/>
      </g>
      <!-- Bold persistent flanking maneuver curving all the way around south & behind -->
      <path d="M 156 184 C 138 358 348 394 524 352 C 668 318 688 212 586 188"
            fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="564,184 598,174 592,202" fill="{pal["accent"]}"/>
      <!-- Severed fortress supply line dashed -->
      <line x1="564" y1="142" x2="692" y2="96" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="7 8"/>
      <line x1="618" y1="108" x2="640" y2="136" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <line x1="640" y1="108" x2="618" y2="136" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      {star4(156, 184, 12, pal["cream"])}
      <!-- Minimalist compass rose corner -->
      <g transform="translate(684, 336)" opacity="0.55">
        <circle cx="0" cy="0" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="2"/>
        <polygon points="0,-20 5,0 0,20 -5,0" fill="{pal["accent"]}"/>
        <polygon points="-20,0 0,-5 20,0 0,5" fill="{pal["cream"]}"/>
      </g>
    ''')


# =============================================================================
# BOOK 124 — Perché alle zebre non viene l'ulcera? (Robert M. Sapolsky) — 7
# =============================================================================

def _s124_01(pal: dict) -> str:
    """Zebra sprinting from lion then calmly grazing vs human stress over mortgage, traffic, work."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Savanna acacia tree, zebra sprinting from lion, returning to peace -->
      <g opacity="0.45">
        <rect x="206" y="106" width="12" height="92" fill="{pal["cream"]}"/>
        <ellipse cx="212" cy="102" rx="84" ry="20" fill="{pal["cream"]}"/>
      </g>
      <!-- Sleek lion silhouette chasing -->
      <path d="M 68 292 Q 96 254 148 258 L 172 246 L 194 268 L 166 286 L 156 322 L 138 322 L 138 292 L 96 292 L 88 322 L 72 322 Z"
            fill="{pal["muted"]}"/>
      <!-- Iconic striped leaping zebra silhouette -->
      <g transform="translate(238, 224)">
        <path d="M 0 58 Q 42 28 84 42 L 106 10 L 128 24 L 116 42 L 104 68 L 116 116 L 100 116 L 86 78 L 36 78 L 16 118 L 0 114 L 14 78 Z"
              fill="{pal["cream"]}"/>
        <!-- Bold zebra stripes -->
        <line x1="28" y1="46" x2="22" y2="74" stroke="{pal["shadow"]}" stroke-width="5"/>
        <line x1="48" y1="40" x2="42" y2="74" stroke="{pal["shadow"]}" stroke-width="5"/>
        <line x1="68" y1="42" x2="62" y2="74" stroke="{pal["shadow"]}" stroke-width="5"/>
        <line x1="88" y1="46" x2="96" y2="28" stroke="{pal["shadow"]}" stroke-width="4.5"/>
      </g>
      <!-- Smooth flat recovery pulse line beneath zebra -->
      <polyline points="68,354 128,354 142,326 154,364 166,354 366,354" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- RIGHT: Human office desk flooded by identical constant stress spikes -->
      {halo(600, 212, 132, pal["accent"], 0.34, 0.14)}
      {figure(600, 198, pal["cream"], 0.8)}
      <!-- Floating modern stressors orbiting: car/traffic, house/mortgage, ticking clock -->
      <g transform="translate(466, 98)">
        <rect x="0" y="18" width="66" height="26" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <path d="M 12 18 L 22 4 L 44 4 L 54 18 Z" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <circle cx="16" cy="46" r="7" fill="{pal["cream"]}"/>
        <circle cx="50" cy="46" r="7" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(658, 92)">
        <polygon points="0,24 30,0 60,24" fill="{pal["accent"]}"/>
        <rect x="8" y="24" width="44" height="34" rx="3" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
      <g transform="translate(698, 224)">
        <circle cx="0" cy="0" r="26" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="0" y1="0" x2="0" y2="-16" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="12" y2="6" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Continuous jagged unceasing adrenaline pulse line -->
      <polyline points="434,354 452,324 470,364 488,324 506,364 524,324 542,364 560,324 578,364 596,324 614,364 632,324 650,364 668,324 686,364 704,324 722,364 740,324 758,354"
                fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linejoin="round"/>
    ''')


def _s124_02(pal: dict) -> str:
    """Chronic stress hormones overloading pressure, digestion, immunity, and sleep."""
    return wrap_svg(f'''
      {floor_band(pal, 392)}
      <!-- Pulsing stress halo rings around central torso -->
      <circle cx="400" cy="222" r="168" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="8 8" opacity="0.34"/>
      <circle cx="400" cy="222" r="118" fill="{pal["accent"]}" opacity="0.1"/>
      <!-- Central human bust/body silhouette -->
      <circle cx="400" cy="128" r="34" fill="{pal["cream"]}"/>
      <path d="M 338 328 L 338 202 A 62 62 0 0 1 462 202 L 462 328 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Glowing stress core pulse line down spine -->
      <polyline points="400,168 400,206 382,222 418,240 400,256 400,312" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Connector lines to 4 satellite body systems -->
      <line x1="258" y1="138" x2="352" y2="196" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      <line x1="542" y1="138" x2="448" y2="196" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      <line x1="258" y1="306" x2="348" y2="262" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      <line x1="542" y1="306" x2="452" y2="262" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      <!-- TOP-LEFT: Pressure gauge pegged high -->
      <g transform="translate(212, 126)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -28 16 A 32 32 0 0 1 28 16" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
        <path d="M 10 -24 A 32 32 0 0 1 28 16" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
        <line x1="0" y1="10" x2="22" y2="-16" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="0" cy="10" r="6" fill="{pal["accent"]}"/>
      </g>
      <!-- TOP-RIGHT: Cracked immune shield -->
      <g transform="translate(588, 126)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M 0 -26 L 24 -16 L 24 6 C 24 22 0 32 0 32 C 0 32 -24 22 -24 6 L -24 -16 Z" fill="{pal["accent"]}" opacity="0.88"/>
        <polyline points="-4,-24 6,-6 -6,6 4,28" fill="none" stroke="{pal["shadow"]}" stroke-width="4.5" stroke-linejoin="round"/>
      </g>
      <!-- BOTTOM-LEFT: Knotted digestion loop -->
      <g transform="translate(212, 316)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -18 -14 C -18 -26 22 -24 20 -6 C 18 10 -22 4 -18 20 C -14 34 22 30 22 14" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
      <!-- BOTTOM-RIGHT: Disrupted sleep moon & broken wave -->
      <g transform="translate(588, 316)">
        <circle cx="0" cy="0" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -6 -22 A 22 22 0 1 0 18 14 A 16 16 0 1 1 -6 -22 Z" fill="{pal["cream"]}"/>
        <polyline points="-24,22 -12,12 0,24 12,10 24,22" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
    ''')


def _s124_03(pal: dict) -> str:
    """Two lab chambers: warning bell before shock dramatically reduces damage vs surprise shock."""
    def rat(cx: float, cy: float, col: str) -> str:
        return (
            f'<g transform="translate({cx},{cy})">'
            f'<ellipse cx="0" cy="0" rx="34" ry="20" fill="{col}"/>'
            f'<circle cx="32" cy="-6" r="15" fill="{col}"/>'
            f'<circle cx="24" cy="-22" r="9" fill="{col}"/>'
            f'<circle cx="36" cy="-9" r="3" fill="{pal["shadow"]}"/>'
            f'<path d="M -32 0 Q -62 -10 -70 16" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, False)}
      <!-- LEFT CHAMBER: Warning bell signal -> protected alert rat -->
      <rect x="64" y="138" width="286" height="196" rx="18" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Glowing warning bell above -->
      {halo(207, 94, 52, pal["accent"], 0.48, 0.2)}
      <path d="M 184 114 L 230 114 L 222 86 A 15 15 0 0 0 192 86 Z" fill="{pal["accent"]}"/>
      <circle cx="207" cy="118" r="6" fill="{pal["cream"]}"/>
      <!-- Gentle predictive sound arcs descending -->
      <path d="M 164 156 A 48 22 0 0 0 250 156" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 142 178 A 70 30 0 0 0 272 178" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
      {rat(214, 294, pal["cream"])}
      <!-- Grid floor with small calm shock bar -->
      <line x1="92" y1="316" x2="322" y2="316" stroke="{pal["accent"]}" stroke-width="3"/>
      {checkmark(112, 186, 20, pal["accent"], pal["cream"])}
      <!-- RIGHT CHAMBER: Zero warning -> chaotic lightning shocks hitting crouched rat -->
      <rect x="450" y="138" width="286" height="196" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <!-- Unpredictable jagged lightning bolts striking from dark top -->
      <polyline points="528,138 512,188 538,188 518,244" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
      <polyline points="624,138 608,176 634,176 616,232" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round" opacity="0.8"/>
      <polyline points="684,138 670,192 694,192 678,248" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
      {rat(594, 300, pal["muted"])}
      <line x1="478" y1="316" x2="708" y2="316" stroke="{pal["muted"]}" stroke-width="3"/>
    ''')


def _s124_04(pal: dict) -> str:
    """Gnawing a wooden block gives a physical outlet reducing stress vs trapped empty cage."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Trapped empty chamber with downward stress pressure -->
      <rect x="64" y="126" width="286" height="214" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <!-- Coiled heavy spring pushing down on crouched rat -->
      <path d="M 164 148 L 248 168 L 164 190 L 248 212 L 164 234 L 248 252" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="207,274 188,248 226,248" fill="{pal["muted"]}"/>
      <ellipse cx="206" cy="306" rx="40" ry="22" fill="{pal["muted"]}" opacity="0.82"/>
      <circle cx="242" cy="302" r="14" fill="{pal["muted"]}" opacity="0.82"/>
      <!-- RIGHT: Physical outlet — wooden block being gnawed, releasing smooth waves -->
      <rect x="450" y="126" width="286" height="214" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      {halo(608, 252, 92, pal["accent"], 0.4, 0.14)}
      <!-- Calm rat engaged with wooden gnawing block -->
      <g transform="translate(546, 294)">
        <ellipse cx="0" cy="0" rx="36" ry="21" fill="{pal["cream"]}"/>
        <circle cx="34" cy="-6" r="15" fill="{pal["cream"]}"/>
        <circle cx="26" cy="-22" r="9" fill="{pal["cream"]}"/>
        <circle cx="38" cy="-9" r="3" fill="{pal["shadow"]}"/>
        <path d="M -34 0 Q -62 -10 -70 16" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Textured wooden outlet block -->
      <rect x="614" y="266" width="74" height="52" rx="8" fill="{pal["accent"]}"/>
      <line x1="628" y1="280" x2="674" y2="280" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.45"/>
      <line x1="628" y1="296" x2="674" y2="296" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.45"/>
      <line x1="628" y1="308" x2="660" y2="308" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.45"/>
      <!-- Smooth releasing waves floating upward out of block -->
      <path d="M 632 248 Q 618 220 638 192 T 624 148" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 664 248 Q 650 218 670 190 T 658 148" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.72"/>
      {star4(520, 178, 12, pal["accent"])}
      {checkmark(496, 176, 18, pal["accent"], pal["cream"])}
    ''')


def _s124_05(pal: dict) -> str:
    """Kenya savanna baboon rank hierarchy: sunlit alpha peak vs low-rank stress in blood."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Wide African savanna sun & flat acacia tree -->
      <circle cx="152" cy="118" r="56" fill="{pal["accent_soft"]}" opacity="0.28"/>
      <rect x="652" y="138" width="14" height="128" fill="{pal["shadow"]}"/>
      <ellipse cx="659" cy="134" rx="76" ry="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Stepped rock hierarchy cliff -->
      <path d="M 78 376 L 78 196 L 268 196 L 298 278 L 478 278 L 512 376 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Alpha baboon perched relaxed on sunlit upper rock -->
      <g transform="translate(176, 148)">
        <ellipse cx="0" cy="20" rx="26" ry="28" fill="{pal["cream"]}"/>
        <circle cx="18" cy="-12" r="15" fill="{pal["cream"]}"/>
        <path d="M -22 36 Q -52 24 -42 -12" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
      <!-- Low-ranking hunched baboon below receiving downward pressure -->
      <g transform="translate(384, 240)">
        <ellipse cx="0" cy="18" rx="20" ry="20" fill="{pal["muted"]}"/>
        <circle cx="14" cy="2" r="11" fill="{pal["muted"]}"/>
      </g>
      <!-- Downward dominance arrows -->
      <line x1="256" y1="158" x2="352" y2="218" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <polygon points="362,224 342,222 352,206" fill="{pal["accent"]}"/>
      <!-- Magnified blood-drop biomarker icon showing elevated stress bars -->
      <g transform="translate(592, 232)">
        {halo(0, 12, 86, pal["accent"], 0.44, 0.16)}
        <path d="M 0 -64 C 44 -4 52 28 52 44 A 52 52 0 1 1 -52 44 C -52 28 -44 -4 0 -64 Z"
              fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Elevated spiky hormone chart inside drop -->
        <rect x="-26" y="42" width="12" height="24" rx="3" fill="{pal["cream"]}" opacity="0.65"/>
        <rect x="-6" y="24" width="12" height="42" rx="3" fill="{pal["cream"]}" opacity="0.82"/>
        <rect x="14" y="2" width="12" height="64" rx="3" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s124_06(pal: dict) -> str:
    """Whitehall study staircase: neoclassical civil service tiers and rising cardiac spikes below."""
    levels = []
    for i in range(5):
        y = 104 + i * 54
        w = 340
        is_low = i >= 3
        col = pal["accent"] if is_low else pal["cream"]
        op = 0.28 + i * 0.12
        levels.append(
            f'<rect x="116" y="{y}" width="{w}" height="42" rx="6" fill="{pal["shadow"]}" stroke="{col}" stroke-width="{"3.5" if is_low else "2"}" opacity="{min(1.0, op + 0.35):.2f}"/>'
            f'<rect x="138" y="{y + 14}" width="{160 - i * 16}" height="12" rx="6" fill="{col}" opacity="0.72"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Classical neoclassical pediment evoking Whitehall -->
      <polygon points="88,92 286,38 484,92" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="98" y="88" width="376" height="10" rx="3" fill="{pal["shadow"]}"/>
      {"".join(levels)}
      <!-- Heart pulse monitor running beside every career rung -->
      <!-- Top rung: smooth gentle heartbeat -->
      <polyline points="484,125 538,125 548,112 558,136 568,125 712,125" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <!-- Mid rung: faster pulse -->
      <polyline points="484,232 518,232 528,208 538,252 548,232 586,232 596,208 606,252 616,232 712,232" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3.5"/>
      <!-- Bottom rungs: intense spiked cardiac stress -->
      <polyline points="484,338 504,338 514,296 526,368 538,338 558,338 568,286 580,368 592,338 612,338 622,292 634,368 646,338 712,338"
                fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linejoin="round"/>
      <!-- Crisp heart emblem at lower right highlighting risk -->
      <path d="M 718 286 C 692 266 692 242 708 238 C 714 236 717 242 718 246 C 719 242 722 236 728 238 C 744 242 744 266 718 286 Z"
            fill="{pal["accent"]}"/>
      <!-- Vertical dashed guide separating building & monitor -->
      <line x1="472" y1="100" x2="472" y2="376" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.28"/>
    ''')


def _s124_07(pal: dict) -> str:
    """Protective luminous dome uniting two bonded companions deflecting external stress."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- External harsh jagged stress spikes bouncing off outer shield dome -->
      <polyline points="82,118 134,148 118,176 172,202" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="718,118 666,148 682,176 628,202" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 134 266 L 182 252 M 134 294 L 178 302" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.7"/>
      <path d="M 666 266 L 618 252 M 666 294 L 622 302" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.7"/>
      <!-- Warm protective social support dome -->
      {halo(400, 256, 206, pal["accent"], 0.48, 0.16)}
      <path d="M 184 376 A 216 216 0 0 1 616 376 Z" fill="{pal["shadow"]}" fill-opacity="0.48" stroke="{pal["accent"]}" stroke-width="4.5"/>
      <!-- Two bonded figures leaning comfortably side-by-side -->
      {figure(338, 198, pal["cream"], 0.9)}
      {figure(462, 198, pal["cream"], 0.9)}
      <!-- Linking warm arms/heart bridge between companions -->
      <path d="M 358 272 Q 400 296 442 272" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 400 218 C 378 200 378 180 391 176 C 396 174 399 179 400 183 C 401 179 404 174 409 176 C 422 180 422 200 400 218 Z"
            fill="{pal["accent"]}"/>
      <!-- Calm gentle flat heartbeat wave below them inside dome -->
      <polyline points="234,358 342,358 358,342 372,366 386,358 566,358" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-linecap="round"/>
      {star4(400, 108, 14, pal["cream"])}
    ''')


# =============================================================================
# BOOK 135 — Il potere di adesso (Eckhart Tolle) — 7
# =============================================================================

def _s135_01(pal: dict) -> str:
    """Night of inner crisis breaking into luminous dawn above a peaceful park bench."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Diagonal dusk-to-dawn sky gradient layers -->
      <polygon points="0,0 448,0 182,368 0,368" fill="{pal["shadow"]}" opacity="0.62"/>
      <!-- Night stars & crescent fading left -->
      <path d="M 118 88 A 28 28 0 1 0 138 134 A 22 22 0 1 1 118 88 Z" fill="{pal["muted"]}" opacity="0.72"/>
      <circle cx="218" cy="76" r="3" fill="{pal["cream"]}" opacity="0.5"/>
      <circle cx="88" cy="186" r="2.5" fill="{pal["cream"]}" opacity="0.4"/>
      <circle cx="242" cy="142" r="2.2" fill="{pal["cream"]}" opacity="0.45"/>
      <!-- Radiant dawn sunrise blooming on right horizon -->
      {halo(576, 224, 168, pal["accent"], 0.44, 0.18)}
      <circle cx="576" cy="224" r="68" fill="{pal["accent"]}"/>
      <circle cx="576" cy="224" r="42" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Graceful overarching leafy tree branch right -->
      <path d="M 756 124 Q 652 146 588 86" fill="none" stroke="{pal["shadow"]}" stroke-width="10" stroke-linecap="round"/>
      <ellipse cx="642" cy="112" rx="22" ry="10" transform="rotate(-18 642 112)" fill="{pal["cream"]}" opacity="0.75"/>
      <ellipse cx="696" cy="132" rx="24" ry="11" transform="rotate(14 696 132)" fill="{pal["accent_soft"]}" opacity="0.82"/>
      <ellipse cx="596" cy="88" rx="18" ry="8" transform="rotate(-32 596 88)" fill="{pal["cream"]}" opacity="0.75"/>
      <!-- Minimalist peaceful wooden park bench foreground -->
      <g transform="translate(314, 294)">
        <rect x="0" y="0" width="236" height="14" rx="5" fill="{pal["cream"]}"/>
        <rect x="0" y="-44" width="236" height="12" rx="5" fill="{pal["cream"]}" opacity="0.78"/>
        <rect x="24" y="-44" width="12" height="118" fill="{pal["shadow"]}"/>
        <rect x="200" y="-44" width="12" height="118" fill="{pal["shadow"]}"/>
      </g>
      <!-- Serene figure seated watching the morning light -->
      {figure(432, 206, pal["cream"], 0.72)}
      <circle cx="432" cy="206" r="28" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.7"/>
      {star4(432, 114, 12, pal["cream"])}
    ''')


def _s135_02(pal: dict) -> str:
    """Cat poised silently before a mouse hole, waiting alertly for the next thought."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Quiet baseboard wall on right housing the arched thought mouse-hole -->
      <rect x="528" y="88" width="212" height="280" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.88"/>
      <!-- Luminous open stillness gap right in front of the hole -->
      {halo(524, 304, 134, pal["accent"], 0.38, 0.14)}
      <!-- Arched dark mouse hole -->
      <path d="M 594 368 L 594 282 A 42 42 0 0 1 678 282 L 678 368 Z" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Poised watchful minimalist cat silhouette facing the hole -->
      <g transform="translate(264, 168)">
        <!-- Upright alert tail curling gracefully -->
        <path d="M -52 192 Q -96 164 -82 88 Q -76 58 -58 72" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <!-- Sleek seated body -->
        <path d="M -54 200 C -54 114 -18 68 38 68 L 56 200 Z" fill="{pal["cream"]}"/>
        <!-- Head & perked pointed ears -->
        <circle cx="42" cy="46" r="32" fill="{pal["cream"]}"/>
        <polygon points="18,24 22,-8 44,16" fill="{pal["cream"]}"/>
        <polygon points="44,16 66,-6 68,26" fill="{pal["cream"]}"/>
        <!-- Alert glowing eye focused forward -->
        <ellipse cx="56" cy="42" rx="6" ry="7" fill="{pal["accent"]}"/>
        <circle cx="57" cy="42" r="2.5" fill="{pal["shadow"]}"/>
      </g>
      <!-- Laser-calm dotted sightline between cat's gaze and hole -->
      <line x1="336" y1="216" x2="604" y2="314" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 9" opacity="0.68"/>
      <!-- Fading silent bubble puffs far above (empty space between thoughts) -->
      <circle cx="468" cy="146" r="22" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.34"/>
      <circle cx="526" cy="108" r="14" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.34"/>
      {star4(436, 206, 11, pal["accent"])}
    ''')


def _s135_03(pal: dict) -> str:
    """Practical clock time at center vs foggy past regrets & anxious future ghosts flanking."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- LEFT: Ghostly receding past regrets -->
      <g opacity="0.34">
        <circle cx="152" cy="224" r="66" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
        <circle cx="204" cy="224" r="52" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <path d="M 164 224 Q 144 198 124 224 Q 144 250 164 224" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Leaning hazy future worry silhouettes -->
      <g opacity="0.34">
        <circle cx="648" cy="224" r="66" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
        <circle cx="596" cy="224" r="52" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <path d="M 632 204 A 18 18 0 1 1 654 222 C 646 228 644 234 644 242" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="644" cy="256" r="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Arrows pulling outward horizontally (psychological time trap) -->
      <line x1="286" y1="224" x2="232" y2="224" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <polygon points="222,224 238,214 238,234" fill="{pal["muted"]}"/>
      <line x1="514" y1="224" x2="568" y2="224" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <polygon points="578,224 562,214 562,234" fill="{pal["muted"]}"/>
      <!-- Vertical luminous anchor beam marking NOW -->
      <line x1="400" y1="42" x2="400" y2="406" stroke="{pal["accent"]}" stroke-width="4" opacity="0.65"/>
      {halo(400, 224, 134, pal["accent"], 0.48, 0.16)}
      <!-- Center crisp analog clock dial (present moment / practical time) -->
      <circle cx="400" cy="224" r="96" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="6"/>
      {"".join(f'<line x1="{400 + 76 * math.cos(math.radians(a)):.1f}" y1="{224 + 76 * math.sin(math.radians(a)):.1f}" '
               f'x2="{400 + 88 * math.cos(math.radians(a)):.1f}" y2="{224 + 88 * math.sin(math.radians(a)):.1f}" '
               f'stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>' for a in range(0, 360, 30))}
      <line x1="400" y1="224" x2="400" y2="164" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <line x1="400" y1="224" x2="444" y2="246" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="400" cy="224" r="10" fill="{pal["accent"]}"/>
      {star4(400, 62, 13, pal["cream"])}
    ''')


def _s135_04(pal: dict) -> str:
    """Tiny harmless trigger spark awakening a massive lurking shadow pain-body behind."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tiny fragile trigger spark falling softly from small speech arc left -->
      <rect x="86" y="138" width="96" height="46" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="112" y1="161" x2="156" y2="161" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="184" y1="176" x2="294" y2="236" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 7"/>
      {star4(294, 236, 16, pal["accent"])}
      <!-- Colossal dark pain-body shadow looming disproportionately behind figure -->
      {halo(526, 206, 162, pal["accent"], 0.34, 0.14)}
      <path d="M 332 376 C 314 274 368 232 356 142 C 424 128 456 62 536 96 C 608 58 674 126 654 206 C 724 238 712 316 692 376 Z"
            fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.92"/>
      <!-- Swirling heavy internal emotional echo arcs -->
      <path d="M 418 228 Q 518 148 618 236" fill="none" stroke="{pal["muted"]}" stroke-width="5" opacity="0.48"/>
      <path d="M 432 276 Q 524 218 626 286" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.4"/>
      <!-- Glowing intense awakened eyes of the shadow -->
      <path d="M 456 168 L 494 186" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 594 168 L 556 186" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="480" cy="196" r="8" fill="{pal["accent"]}"/>
      <circle cx="570" cy="196" r="8" fill="{pal["accent"]}"/>
      <!-- Small calm human standing in foreground right facing reality -->
      {figure(392, 266, pal["cream"], 0.62)}
    ''')


def _s135_05(pal: dict) -> str:
    """Restless queue of impatient figures vs one serene person breathing in the moment."""
    back_figs = "".join(
        figure(x, 212, pal["muted"], 0.68, 0.45 + idx * 0.1) +
        f'<path d="M {x - 18} 174 L {x - 6} 164 L {x + 6} 174 L {x + 18} 164" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.55"/>'
        for idx, x in enumerate([114, 212, 310, 668])
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Faint perspective queue barrier ropes -->
      <line x1="68" y1="296" x2="732" y2="296" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.22"/>
      {back_figs}
      <!-- Serene foreground figure centered inside expanding calm breath circles -->
      {halo(488, 224, 152, pal["accent"], 0.42, 0.14)}
      <circle cx="488" cy="224" r="118" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.34"/>
      <circle cx="488" cy="224" r="84" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.62"/>
      {figure(488, 198, pal["cream"], 0.88)}
      <!-- Soft breath waves floating gracefully upward -->
      <path d="M 454 148 Q 488 122 522 148" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 468 126 Q 488 108 508 126" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      {star4(388, 128, 10, pal["cream"])}
      {star4(588, 134, 12, pal["accent_soft"])}
      <circle cx="418" cy="276" r="5" fill="{pal["accent_soft"]}"/>
      <circle cx="556" cy="264" r="6" fill="{pal["cream"]}"/>
    ''')


def _s135_06(pal: dict) -> str:
    """Picnic rain: fighting the falling rain vs serene acceptance under a graceful umbrella."""
    rain_l = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 16}" y2="{y + 38}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.65"/>'
        for x, y in [(94, 118), (154, 148), (222, 106), (294, 136), (128, 218), (264, 212), (186, 268), (336, 192)]
    )
    rain_r = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 12}" y2="{y + 28}" stroke="{pal["accent_soft"]}" stroke-width="2.2" stroke-linecap="round" opacity="0.68"/>'
        for x, y in [(478, 92), (554, 72), (636, 86), (712, 114), (456, 178), (728, 196)]
    )
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Fighting the rain — tossed umbrella, dark storm cloud, tense posture -->
      <path d="M 92 108 A 34 34 0 0 1 154 84 A 42 42 0 0 1 236 86 A 30 30 0 0 1 294 108 Z" fill="{pal["muted"]}" opacity="0.72"/>
      {rain_l}
      {figure(208, 232, pal["soft"], 0.78, 0.85)}
      <!-- Tense clenched frustration lines -->
      <path d="M 164 202 L 150 186 M 252 202 L 266 186" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Closed folded umbrella dropped beside feet -->
      <line x1="258" y1="358" x2="334" y2="334" stroke="{pal["muted"]}" stroke-width="9" stroke-linecap="round"/>
      <!-- RIGHT: Accepting the rain — wide serene dome umbrella & cozy thermos basket -->
      {halo(600, 262, 128, pal["accent"], 0.36, 0.14)}
      {rain_r}
      <!-- Graceful wide open umbrella sheltering calmly -->
      <path d="M 484 218 A 116 86 0 0 1 716 218 Z" fill="{pal["accent"]}"/>
      <path d="M 484 218 Q 522 204 560 218 Q 600 204 640 218 Q 678 204 716 218" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="600" y1="126" x2="600" y2="338" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Calm seated figure + warm thermos underneath -->
      {figure(566, 256, pal["cream"], 0.66)}
      <rect x="634" y="312" width="44" height="60" rx="8" fill="{pal["cream"]}"/>
      <path d="M 644 312 Q 656 294 668 312" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
      <rect x="634" y="330" width="44" height="10" fill="{pal["accent"]}"/>
      {star4(600, 72, 12, pal["cream"])}
    ''')


def _s135_07(pal: dict) -> str:
    """Two cupped hands radiating warm concentric inner aliveness and tingling light."""
    dots = "".join(
        f'<circle cx="{400 + r * math.cos(math.radians(a)):.1f}" cy="{224 + r * math.sin(math.radians(a)):.1f}" '
        f'r="{sz}" fill="{pal["cream"] if i % 2 == 0 else pal["accent"]}" opacity="0.82"/>'
        for i, (r, a, sz) in enumerate([
            (72, -135, 4.5), (84, -90, 5.5), (72, -45, 4.5),
            (116, -155, 3.8), (118, -110, 4.2), (118, -70, 4.2), (116, -25, 3.8),
            (156, -132, 3.2), (156, -90, 4.8), (156, -48, 3.2),
        ])
    )
    return wrap_svg(f'''
      <!-- Deep meditative concentric aura petals radiating symmetrically -->
      <circle cx="400" cy="224" r="192" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="6 10" opacity="0.24"/>
      <circle cx="400" cy="224" r="154" fill="{pal["accent"]}" opacity="0.1"/>
      <circle cx="400" cy="224" r="118" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.52"/>
      {halo(400, 212, 74, pal["accent"], 0.58, 0.24)}
      <!-- Radiant inner energy orb hovering cleanly between palms -->
      <circle cx="400" cy="206" r="34" fill="{pal["cream"]}"/>
      <circle cx="400" cy="206" r="18" fill="{pal["accent"]}"/>
      <!-- Delicate lotus-ray petals opening symmetrically -->
      <path d="M 400 112 Q 422 152 400 176 Q 378 152 400 112 Z" fill="{pal["accent"]}" opacity="0.72"/>
      <path d="M 332 138 Q 368 154 374 186 Q 344 176 332 138 Z" fill="{pal["cream"]}" opacity="0.55"/>
      <path d="M 468 138 Q 432 154 426 186 Q 456 176 468 138 Z" fill="{pal["cream"]}" opacity="0.55"/>
      {dots}
      <!-- Cupped left open hand silhouette -->
      <path d="M 218 286 Q 282 356 392 316 Q 368 272 320 278 Q 272 256 238 258 Z" fill="{pal["cream"]}"/>
      <rect x="172" y="254" width="58" height="44" rx="10" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Cupped right open hand silhouette -->
      <path d="M 582 286 Q 518 356 408 316 Q 432 272 480 278 Q 528 256 562 258 Z" fill="{pal["cream"]}"/>
      <rect x="570" y="254" width="58" height="44" rx="10" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Subtle ground line anchor -->
      <line x1="254" y1="386" x2="546" y2="386" stroke="{pal["cream"]}" stroke-width="1.6" opacity="0.22"/>
      {star4(400, 74, 14, pal["cream"])}
    ''')


SCENES_BY_BOOK: dict[int, list] = {
    15: [
        _s015_01, _s015_02, _s015_03, _s015_04, _s015_05,
        _s015_06, _s015_07, _s015_08, _s015_09,
    ],
    62: [
        _s062_01, _s062_02, _s062_03, _s062_04, _s062_05,
        _s062_06, _s062_07, _s062_08, _s062_09, _s062_10, _s062_11,
    ],
    65: [
        _s065_01, _s065_02, _s065_03, _s065_04,
        _s065_05, _s065_06, _s065_07, _s065_08,
    ],
    124: [
        _s124_01, _s124_02, _s124_03, _s124_04,
        _s124_05, _s124_06, _s124_07,
    ],
    135: [
        _s135_01, _s135_02, _s135_03, _s135_04,
        _s135_05, _s135_06, _s135_07,
    ],
}
