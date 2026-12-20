"""Bespoke editorial 16:9 SVG story scenes — Batch 5B.

Books:
- 48: Incognito. La vita segreta della mente (David Eagleman) — 10 scenes
- 96: Turn the Ship Around! (L. David Marquet) — 7 scenes
- 109: Rework (Jason Fried, David Heinemeier Hansson) — 7 scenes
- 128: L'intestino felice (Giulia Enders) — 7 scenes
- 147: La via della seta (Peter Frankopan) — 7 scenes
- 166: The Elements of Style (William Strunk Jr., E. B. White) — 7 scenes
Total: 45 scenes.
"""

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


# =============================================================================
# BOOK 48 — Incognito. La vita segreta della mente (10 scenes)
# =============================================================================


def _s048_01(pal: dict) -> str:
    """La coscienza è la punta dell'iceberg: tiny tip above, vast neural engine below."""
    return wrap_svg(f'''
      <!-- Deep underwater field -->
      <rect x="0" y="170" width="800" height="280" fill="{pal["shadow"]}" opacity="0.58"/>
      <!-- Waterline -->
      <path d="M 0 170 Q 100 158 200 170 T 400 170 T 600 170 T 800 170"
            fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>
      <!-- Submerged vast iceberg body -->
      <polygon points="240,170 560,170 618,248 548,370 420,408 262,364 188,256"
               fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="240,170 412,170 398,402 262,364 188,256"
               fill="{pal["shadow"]}" opacity="0.45"/>
      <!-- Busy underground neural gears & network -->
      {gear(326, 256, 44, 34, 9, pal["muted"], pal["bg_mid"], pal["cream"])}
      {gear(446, 286, 56, 44, 11, pal["accent_soft"], pal["bg_mid"], pal["accent"])}
      {gear(366, 338, 30, 22, 7, pal["soft"], pal["bg_mid"], pal["cream"])}
      <polyline points="248,218 326,256 446,286 544,230"
                fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.72"/>
      <circle cx="248" cy="218" r="6" fill="{pal["accent"]}"/>
      <circle cx="544" cy="230" r="6" fill="{pal["accent"]}"/>
      <circle cx="516" cy="336" r="5" fill="{pal["cream"]}" opacity="0.65"/>
      <line x1="446" y1="286" x2="516" y2="336" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="4 5" opacity="0.45"/>
      <!-- Rising summary arrow toward tip -->
      <line x1="400" y1="210" x2="400" y2="118" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <!-- Tiny luminous iceberg tip above water -->
      {halo(400, 118, 66, pal["accent"], 0.42, 0.16)}
      <polygon points="342,170 400,72 458,170" fill="{pal["cream"]}"/>
      <polygon points="400,72 458,170 400,170" fill="{pal["soft"]}" opacity="0.5"/>
      <!-- Reflex ball curving away from hand cue -->
      <circle cx="578" cy="108" r="14" fill="{pal["accent"]}"/>
      <path d="M 468 126 Q 520 96 560 106" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <!-- Summary sheet icon on left tip flank -->
      <rect x="382" y="128" width="36" height="28" rx="4" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2"/>
      <line x1="389" y1="138" x2="411" y2="138" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linecap="round"/>
      <line x1="389" y1="146" x2="405" y2="146" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round"/>
    ''')


def _s048_02(pal: dict) -> str:
    """Il cervello è una squadra di rivali: two rival neural teams competing for one mic."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Center stage spotlight cone -->
      <polygon points="320,34 480,34 548,378 252,378" fill="{pal["cream"]}" opacity="0.06"/>
      {halo(400, 178, 86, pal["accent"], 0.46, 0.14)}
      <!-- Tall center microphone -->
      <rect x="394" y="218" width="12" height="160" rx="5" fill="{pal["cream"]}"/>
      <ellipse cx="400" cy="378" rx="44" ry="9" fill="{pal["muted"]}"/>
      <rect x="378" y="132" width="44" height="72" rx="22" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="384" y1="158" x2="416" y2="158" stroke="{pal["shadow"]}" stroke-width="2.5"/>
      <line x1="384" y1="170" x2="416" y2="170" stroke="{pal["shadow"]}" stroke-width="2.5"/>
      <line x1="384" y1="182" x2="416" y2="182" stroke="{pal["shadow"]}" stroke-width="2.5"/>
      <!-- LEFT RIVAL: Tonight / Next Episode (play screen) -->
      <rect x="86" y="114" width="176" height="118" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="158,148 158,198 202,173" fill="{pal["accent"]}"/>
      <path d="M 262 173 L 352 173" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="366,173 344,160 344,186" fill="{pal["accent"]}"/>
      {figure(174, 266, pal["accent"], 0.62)}
      <!-- RIGHT RIVAL: Morning Train (clock + train silhouette) -->
      <rect x="538" y="114" width="176" height="118" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="626" cy="173" r="36" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="626" y1="173" x2="626" y2="148" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="626" y1="173" x2="644" y2="182" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 538 173 L 448 173" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="434,173 456,160 456,186" fill="{pal["cream"]}"/>
      {figure(626, 266, pal["cream"], 0.62)}
      <!-- Ground spark bars -->
      <line x1="312" y1="312" x2="368" y2="278" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.55"/>
      <line x1="488" y1="312" x2="432" y2="278" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>
    ''')


def _s048_03(pal: dict) -> str:
    """Gli automatismi sono una risorsa: tense rigid wheel vs effortless cruising road."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- LEFT: Tense first-week driving -->
      <g transform="translate(200, 196)">
        <!-- Jagged stress rays -->
        <polyline points="-108,-68 -86,-52 -102,-32" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
        <polyline points="108,-68 86,-52 102,-32" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
        <polyline points="-94,64 -76,48 -90,28" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.6"/>
        <!-- Steering wheel -->
        <circle cx="0" cy="0" r="82" fill="none" stroke="{pal["muted"]}" stroke-width="14"/>
        <circle cx="0" cy="0" r="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="-68" y1="8" x2="-20" y2="0" stroke="{pal["muted"]}" stroke-width="10"/>
        <line x1="68" y1="8" x2="20" y2="0" stroke="{pal["muted"]}" stroke-width="10"/>
        <line x1="0" y1="22" x2="0" y2="74" stroke="{pal["muted"]}" stroke-width="10"/>
        <!-- Clenched hands -->
        <circle cx="-78" cy="-14" r="18" fill="{pal["accent"]}"/>
        <circle cx="78" cy="-14" r="18" fill="{pal["accent"]}"/>
        <!-- Three pedals below -->
        <rect x="-56" y="128" width="24" height="36" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="-12" y="128" width="24" height="36" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="32" y="128" width="24" height="36" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      </g>
      <!-- RIGHT: Effortless automated highway ribbon -->
      <path d="M 438 388 C 468 292, 650 282, 636 196 C 624 128, 520 112, 574 52"
            fill="none" stroke="{pal["cream"]}" stroke-width="38" stroke-linecap="round" opacity="0.2"/>
      <path d="M 438 388 C 468 292, 650 282, 636 196 C 624 128, 520 112, 574 52"
            fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="10 10" stroke-linecap="round"/>
      <!-- Glowing autopilot vehicle capsule -->
      {halo(584, 240, 56, pal["accent"], 0.45, 0.16)}
      <rect x="556" y="218" width="56" height="34" rx="14" fill="{pal["accent"]}" transform="rotate(-18 584 235)"/>
      <circle cx="584" cy="235" r="8" fill="{pal["cream"]}"/>
      <!-- Calm rhythmic audio waves floating effortlessly -->
      <path d="M 474 114 Q 502 90 530 114 T 586 114" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <path d="M 484 140 Q 512 118 540 140 T 596 140" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.7"/>
      {star4(686, 118, 12, pal["accent"])}
      {star4(472, 232, 9, pal["cream"])}
    ''')


def _s048_04(pal: dict) -> str:
    """Vediamo ciò che il cervello costruisce: checker-shadow illusion with identical-tone bridge."""
    tile_a = pal["muted"]
    cells = []
    ox, oy = 188, 118
    tw, th = 76, 48
    for r in range(5):
        for c in range(5):
            x = ox + c * tw + r * 10
            y = oy + r * th
            is_dark = (r + c) % 2 == 0
            in_shadow = (r >= 2 and c >= 2) or (r == 1 and c >= 3)
            if (r, c) in ((1, 2), (3, 3)):
                fill = tile_a
            elif is_dark:
                fill = pal["shadow"] if in_shadow else pal["bg_dark"]
            else:
                fill = pal["muted"] if in_shadow else pal["cream"]
            cells.append(
                f'<polygon points="{x},{y} {x+tw},{y} {x+tw+10},{y+th} {x+10},{y+th}" '
                f'fill="{fill}" stroke="{pal["bg_dark"]}" stroke-width="1.5"/>'
            )
    ax, ay = ox + 2 * tw + 1 * 10 + 40, oy + 1 * th + 24
    bx, by = ox + 3 * tw + 3 * 10 + 40, oy + 3 * th + 24
    return wrap_svg(f'''
      {"".join(cells)}
      <!-- Cylinder casting shadow on the right -->
      <ellipse cx="566" cy="242" rx="112" ry="34" fill="{pal["shadow"]}" opacity="0.45"/>
      <rect x="506" y="72" width="112" height="162" fill="{pal["soft"]}"/>
      <rect x="562" y="72" width="56" height="162" fill="{pal["shadow"]}" opacity="0.38"/>
      <ellipse cx="562" cy="72" rx="56" ry="18" fill="{pal["cream"]}"/>
      <ellipse cx="562" cy="234" rx="56" ry="18" fill="{pal["muted"]}"/>
      <!-- Same-color proof bridge bars linking the two identical squares -->
      <polygon points="{ax-12},{ay} {ax+12},{ay} {bx+12},{by} {bx-12},{by}"
               fill="{tile_a}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <circle cx="{ax}" cy="{ay}" r="14" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <circle cx="{bx}" cy="{by}" r="14" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
      {halo(ax, ay, 24, pal["accent"], 0.4, 0.08)}
      {halo(bx, by, 24, pal["accent"], 0.4, 0.08)}
      <!-- Framing side brackets (mask cue) -->
      <rect x="74" y="96" width="84" height="248" rx="10" fill="{pal["shadow"]}" opacity="0.42" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 6"/>
      <rect x="96" y="138" width="40" height="40" rx="6" fill="{tile_a}" stroke="{pal["accent"]}" stroke-width="2"/>
      <line x1="116" y1="184" x2="116" y2="250" stroke="{pal["accent"]}" stroke-width="3"/>
      <rect x="96" y="256" width="40" height="40" rx="6" fill="{tile_a}" stroke="{pal["accent"]}" stroke-width="2"/>
    ''')


def _s048_05(pal: dict) -> str:
    """Ciò che non sappiamo di noi: split brain hemispheres — right acts, left invents excuse."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left hemisphere (verbal narrator) -->
      <path d="M 388 92 C 296 86, 250 144, 258 216 C 242 262, 276 312, 336 310 C 358 326, 378 320, 388 300 Z"
            fill="{pal["cream"]}"/>
      <!-- Right hemisphere (silent actor) -->
      <path d="M 412 92 C 504 86, 550 144, 542 216 C 558 262, 524 312, 464 310 C 442 326, 422 320, 412 300 Z"
            fill="{pal["accent"]}"/>
      <!-- Vertical split-brain seam -->
      <line x1="400" y1="62" x2="400" y2="348" stroke="{pal["bg_dark"]}" stroke-width="4" stroke-dasharray="8 8"/>
      <!-- Left speech bubble inventing a drink excuse -->
      <rect x="74" y="118" width="138" height="96" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="212,172 246,192 212,196" fill="{pal["cream"]}"/>
      <!-- Minimalist cup inside bubble -->
      <path d="M 118 144 L 168 144 L 160 190 L 126 190 Z" fill="{pal["cream"]}"/>
      <path d="M 168 152 Q 186 152 186 166 Q 186 180 164 180" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Right impulse arrow to walking shoes -->
      <path d="M 550 196 L 618 196 L 618 260" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="618,274 604,250 632,250" fill="{pal["accent"]}"/>
      <!-- Walking leg / step silhouette -->
      <g transform="translate(626, 306)">
        <line x1="-22" y1="-16" x2="12" y2="48" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="12" y1="48" x2="48" y2="48" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="-38" y1="-10" x2="-62" y2="44" stroke="{pal["cream"]}" stroke-width="12" stroke-linecap="round" opacity="0.72"/>
      </g>
      {halo(526, 166, 26, pal["cream"], 0.45, 0.14)}
      {halo(296, 166, 26, pal["accent"], 0.45, 0.14)}
    ''')


def _s048_06(pal: dict) -> str:
    """Una domanda per la giustizia: balanced scales weighing brain & glowing amygdala node."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Central scale pillar -->
      <rect x="392" y="102" width="16" height="264" rx="6" fill="{pal["cream"]}"/>
      <polygon points="342,378 458,378 432,354 368,354" fill="{pal["muted"]}"/>
      <circle cx="400" cy="96" r="18" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Tilted beam -->
      <g transform="rotate(-7 400 108)">
        <rect x="166" y="100" width="468" height="12" rx="6" fill="{pal["cream"]}"/>
        <!-- Left chain & gavel pan -->
        <line x1="194" y1="112" x2="160" y2="238" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="194" y1="112" x2="228" y2="238" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M 134 238 L 254 238 Q 238 268 194 268 Q 150 268 134 238 Z" fill="{pal["muted"]}"/>
        <!-- Minimalist gavel silhouette -->
        <rect x="162" y="182" width="60" height="26" rx="6" fill="{pal["cream"]}" transform="rotate(-18 192 195)"/>
        <rect x="188" y="200" width="12" height="44" rx="4" fill="{pal["cream"]}" transform="rotate(-18 194 222)"/>
        <!-- Right chain & glowing brain pan -->
        <line x1="606" y1="112" x2="572" y2="238" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="606" y1="112" x2="640" y2="238" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M 546 238 L 666 238 Q 650 268 606 268 Q 562 268 546 238 Z" fill="{pal["accent_soft"]}"/>
        <!-- Brain silhouette with glowing amygdala spot -->
        <circle cx="590" cy="196" r="32" fill="{pal["cream"]}"/>
        <circle cx="622" cy="196" r="30" fill="{pal["cream"]}"/>
        <circle cx="606" cy="212" r="22" fill="{pal["cream"]}"/>
        {halo(606, 206, 30, pal["accent"], 0.65, 0.25)}
        <circle cx="606" cy="206" r="10" fill="{pal["accent"]}"/>
      </g>
      <!-- Subtle question arc floating above pivot -->
      <path d="M 382 54 A 22 22 0 1 1 420 68" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <circle cx="400" cy="70" r="3.5" fill="{pal["accent"]}"/>
    ''')


def _s048_07(pal: dict) -> str:
    """Le pupille decidono prima di noi: identical portrait cards differing only in pupil size."""
    return wrap_svg(f'''
      <!-- Left Card: Normal pupils -->
      <g transform="translate(114, 72)">
        <rect x="0" y="0" width="248" height="306" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="124" cy="128" r="68" fill="{pal["soft"]}"/>
        <!-- Eyes: small pupils -->
        <ellipse cx="98" cy="124" rx="20" ry="12" fill="{pal["cream"]}"/>
        <circle cx="98" cy="124" r="4.5" fill="{pal["shadow"]}"/>
        <ellipse cx="150" cy="124" rx="20" ry="12" fill="{pal["cream"]}"/>
        <circle cx="150" cy="124" r="4.5" fill="{pal["shadow"]}"/>
        <path d="M 104 162 Q 124 174 144 162" fill="none" stroke="{pal["shadow"]}" stroke-width="3.5" stroke-linecap="round"/>
        <rect x="64" y="232" width="120" height="10" rx="5" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="86" y="256" width="76" height="8" rx="4" fill="{pal["muted"]}" opacity="0.35"/>
      </g>
      <!-- Right Card: Dilated pupils (preferred) -->
      <g transform="translate(438, 72)">
        {halo(124, 153, 168, pal["accent"], 0.32, 0.1)}
        <rect x="0" y="0" width="248" height="306" rx="18" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4.5"/>
        <circle cx="124" cy="128" r="68" fill="{pal["cream"]}"/>
        <!-- Eyes: wide dilated pupils -->
        <ellipse cx="98" cy="124" rx="20" ry="12" fill="{pal["bg_dark"]}"/>
        <circle cx="98" cy="124" r="10.5" fill="{pal["shadow"]}"/>
        <circle cx="101" cy="120" r="3" fill="{pal["cream"]}"/>
        <ellipse cx="150" cy="124" rx="20" ry="12" fill="{pal["bg_dark"]}"/>
        <circle cx="150" cy="124" r="10.5" fill="{pal["shadow"]}"/>
        <circle cx="153" cy="120" r="3" fill="{pal["cream"]}"/>
        <path d="M 104 162 Q 124 174 144 162" fill="none" stroke="{pal["shadow"]}" stroke-width="3.5" stroke-linecap="round"/>
        <rect x="64" y="232" width="120" height="10" rx="5" fill="{pal["accent"]}"/>
        <rect x="86" y="256" width="76" height="8" rx="4" fill="{pal["accent_soft"]}"/>
        {checkmark(224, 24, 20, pal["accent"], pal["cream"])}
      </g>
      <!-- Magnifying bridge ring -->
      <circle cx="400" cy="196" r="24" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="392" y1="192" x2="408" y2="192" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="392" y1="201" x2="408" y2="201" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s048_08(pal: dict) -> str:
    """Il punto cieco che non vediamo: eye blind-spot gap seamlessly filled on continuous canvas."""
    stripes = "".join(
        f'<line x1="434" y1="{y}" x2="722" y2="{y}" stroke="{pal["soft"]}" stroke-width="3.5" opacity="0.58"/>'
        for y in range(114, 344, 26)
    )
    return wrap_svg(f'''
      <!-- Left: Cross-section of human eye -->
      <g transform="translate(216, 224)">
        <circle cx="0" cy="0" r="112" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Inner retina arc with gap at optic nerve -->
        <path d="M -88 -54 A 102 102 0 1 1 -88 54" fill="none" stroke="{pal["accent"]}" stroke-width="7"/>
        <!-- Optic nerve cable leaving back (blind spot) -->
        <path d="M -104 -18 L -172 -18 L -172 18 L -104 18" fill="{pal["muted"]}" opacity="0.55"/>
        <circle cx="-102" cy="0" r="15" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <!-- Lens on front right -->
        <ellipse cx="78" cy="0" rx="16" ry="44" fill="{pal["cream"]}" opacity="0.88"/>
        <!-- Light rays focusing past lens -->
        <line x1="164" y1="-54" x2="-102" y2="0" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 5" opacity="0.72"/>
        <line x1="164" y1="54" x2="-102" y2="0" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 5" opacity="0.72"/>
      </g>
      <!-- Right: Woven continuous canvas auto-patching the circular blind spot -->
      <rect x="424" y="88" width="308" height="274" rx="14" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {stripes}
      <!-- Auto-filled circular patch blended cleanly -->
      {halo(578, 224, 58, pal["accent"], 0.65, 0.14)}
      <circle cx="578" cy="224" r="44" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 5"/>
      <line x1="538" y1="192" x2="618" y2="192" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="534" y1="218" x2="622" y2="218" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="538" y1="244" x2="618" y2="244" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      {star4(688, 126, 12, pal["accent"])}
    ''')


def _s048_09(pal: dict) -> str:
    """Il contratto con il nostro io futuro: Ulysses tied to mast resisting siren wave arcs."""
    return wrap_svg(f'''
      <!-- Night sea water -->
      <rect x="0" y="316" width="800" height="134" fill="{pal["shadow"]}" opacity="0.72"/>
      <path d="M 0 316 Q 96 298 192 316 T 384 316 T 576 316 T 768 316 L 800 316"
            fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.58"/>
      <!-- Ship mast & sail -->
      <rect x="334" y="62" width="16" height="222" rx="5" fill="{pal["cream"]}"/>
      <path d="M 334 84 Q 214 148 228 242 L 334 224 Z" fill="{pal["soft"]}" opacity="0.35" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- Ulysses bound tightly to mast -->
      {figure(342, 168, pal["cream"], 0.68)}
      <!-- Glowing accent rope bindings around torso & mast -->
      <line x1="316" y1="202" x2="368" y2="202" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="314" y1="220" x2="370" y2="220" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="318" y1="238" x2="366" y2="238" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Wooden ship hull -->
      <path d="M 164 268 L 516 268 Q 486 342 340 342 Q 194 342 164 268 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Oars dipping into water -->
      <line x1="250" y1="306" x2="218" y2="374" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="306" y1="306" x2="274" y2="374" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="362" y1="306" x2="330" y2="374" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="418" y1="306" x2="386" y2="374" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Siren song wave arcs curving from right island -->
      <path d="M 654 276 Q 668 188 746 184 L 764 276 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      {halo(694, 148, 38, pal["accent"], 0.5, 0.16)}
      <path d="M 642 128 Q 574 114 522 150" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <path d="M 632 160 Q 560 156 502 188" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
      <path d="M 622 192 Q 554 196 492 224" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.5"/>
      <!-- Star guide ahead -->
      {star4(174, 96, 14, pal["cream"])}
    ''')


def _s048_10(pal: dict) -> str:
    """Il cervello chiuso al buio: dark cranial vault receiving camera impulses as tactile grid."""
    dots = "".join(
        f'<circle cx="{356 + c * 22}" cy="{302 + r * 20}" r="{6 if (r + c) % 2 == 0 else 4}" '
        f'fill="{pal["accent"] if (r == 1 and c in (1, 2, 3)) else pal["muted"]}"/>'
        for r in range(3) for c in range(5)
    )
    return wrap_svg(f'''
      <!-- Left: External camera lens capturing bright world -->
      <rect x="78" y="138" width="118" height="88" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="137" cy="182" r="28" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <circle cx="137" cy="182" r="12" fill="{pal["accent"]}"/>
      <rect x="116" y="122" width="42" height="16" rx="4" fill="{pal["cream"]}"/>
      <!-- Electric pulse wire routing down to tongue-pad sensor array -->
      <path d="M 196 182 L 268 182 L 268 322 L 328 322" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <circle cx="232" cy="182" r="5" fill="{pal["cream"]}"/>
      <circle cx="268" cy="248" r="5" fill="{pal["accent"]}"/>
      <!-- Center-top: Sealed dark cranial dome enclosing glowing brain -->
      <path d="M 294 218 A 106 106 0 1 1 506 218 L 486 254 L 314 254 Z"
            fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      {halo(400, 174, 62, pal["accent"], 0.45, 0.16)}
      <circle cx="384" cy="172" r="28" fill="{pal["cream"]}"/>
      <circle cx="416" cy="172" r="28" fill="{pal["cream"]}"/>
      <circle cx="400" cy="190" r="20" fill="{pal["cream"]}"/>
      <!-- Tactile sensor grid pad below dome -->
      <rect x="330" y="280" width="140" height="84" rx="22" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {dots}
      <!-- Right: Decoded glowing spatial orientation beacons -->
      <path d="M 484 322 L 568 322 L 568 238" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <rect x="598" y="108" width="124" height="196" rx="16" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="660" cy="174" r="32" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="660,152 674,186 660,178 646,186" fill="{pal["accent"]}"/>
      <line x1="628" y1="242" x2="692" y2="242" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="640" y1="264" x2="680" y2="264" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


# =============================================================================
# BOOK 96 — Turn the Ship Around! (7 scenes)
# =============================================================================


def _s096_01(pal: dict) -> str:
    """L'ordine impossibile: engine telegraph dial pointing into an empty nonexistent zone."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Submarine bulkhead backdrop ring -->
      <circle cx="400" cy="212" r="168" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="6"/>
      <circle cx="400" cy="212" r="144" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.5"/>
      <!-- Valid speed notches on left side -->
      <line x1="274" y1="212" x2="300" y2="212" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="292" y1="146" x2="314" y2="160" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="336" y1="100" x2="352" y2="122" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="400" y1="84" x2="400" y2="112" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Nonexistent hatched impossible zone on right -->
      <path d="M 426 88 A 126 126 0 0 1 526 212 L 484 212 A 84 84 0 0 0 420 130 Z"
            fill="{pal["accent"]}" opacity="0.22" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
      <!-- Giant dial needle jammed straight into empty impossible zone -->
      {halo(472, 134, 48, pal["accent"], 0.65, 0.2)}
      <line x1="400" y1="212" x2="492" y2="128" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="400" cy="212" r="24" fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="5"/>
      <!-- Warning X inside impossible zone -->
      <line x1="472" y1="158" x2="498" y2="184" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="498" y1="158" x2="472" y2="184" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Pedestal stand -->
      <rect x="366" y="340" width="68" height="38" fill="{pal["muted"]}"/>
      <!-- Two small silhouettes: captain commanding, officer echoing blindly -->
      {figure(148, 214, pal["cream"], 0.8)}
      {figure(652, 214, pal["muted"], 0.8)}
    ''')


def _s096_02(pal: dict) -> str:
    """Io intendo fare: officer projecting submarine dive path, captain approving cleanly."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Left: Officer proposing intent -->
      {figure(192, 198, pal["accent"], 0.88)}
      <!-- Luminous intent speech card with dive curve -->
      <rect x="274" y="96" width="252" height="148" rx="18" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <polygon points="274,186 244,202 274,210" fill="{pal["accent"]}"/>
      <!-- Dive trajectory diagram inside card -->
      <line x1="306" y1="138" x2="494" y2="138" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 5" opacity="0.45"/>
      <path d="M 312 138 Q 372 138 404 176 T 488 206" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="498,206 474,194 474,218" fill="{pal["accent"]}"/>
      <!-- Mini submarine silhouette on dive line -->
      <ellipse cx="404" cy="176" rx="26" ry="10" fill="{pal["cream"]}" transform="rotate(24 404 176)"/>
      <rect x="398" y="158" width="12" height="14" rx="2" fill="{pal["cream"]}" transform="rotate(24 404 176)"/>
      <!-- Right: Calm Captain approving -->
      {figure(608, 198, pal["cream"], 0.88)}
      {halo(608, 118, 52, pal["accent"], 0.5, 0.16)}
      {checkmark(608, 118, 28, pal["accent"], pal["cream"])}
    ''')


def _s096_03(pal: dict) -> str:
    """Porta il potere dove sono le informazioni: helm wheel moving down to engine-room sailor."""
    return wrap_svg(f'''
      <!-- Upper dim bridge deck -->
      <rect x="86" y="64" width="628" height="132" rx="14" fill="{pal["shadow"]}" opacity="0.62" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Faded empty wheel slot upstairs -->
      <circle cx="400" cy="130" r="38" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.55"/>
      {figure(208, 102, pal["muted"], 0.5)}
      <!-- Downward glowing transfer arrow -->
      <line x1="400" y1="168" x2="400" y2="236" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="400,252 384,228 416,228" fill="{pal["accent"]}"/>
      <!-- Lower bright engine/information room -->
      <rect x="86" y="226" width="628" height="162" rx="14" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Instrument gauges & valves flanking crew member -->
      <circle cx="176" cy="296" r="32" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="176" y1="296" x2="196" y2="280" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <rect x="234" y="264" width="28" height="64" rx="5" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <rect x="240" y="286" width="16" height="36" rx="3" fill="{pal["accent"]}"/>
      <circle cx="624" cy="296" r="32" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="624" y1="296" x2="606" y2="278" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <rect x="538" y="264" width="28" height="64" rx="5" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <rect x="544" y="276" width="16" height="46" rx="3" fill="{pal["cream"]}"/>
      <!-- Glowing helm wheel transferred directly to sailor -->
      {halo(400, 306, 62, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="306" r="40" fill="none" stroke="{pal["accent"]}" stroke-width="7"/>
      <circle cx="400" cy="306" r="10" fill="{pal["cream"]}"/>
      <line x1="350" y1="306" x2="450" y2="306" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="400" y1="256" x2="400" y2="356" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="364" y1="270" x2="436" y2="342" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="436" y1="270" x2="364" y2="342" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s096_04(pal: dict) -> str:
    """Prima la competenza: solid knowledge base lifting crew to mastery lever."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Solid stacked blueprint / knowledge pillars on left -->
      <rect x="128" y="316" width="184" height="58" rx="8" fill="{pal["cream"]}"/>
      <rect x="148" y="256" width="184" height="58" rx="8" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <rect x="168" y="196" width="184" height="58" rx="8" fill="{pal["accent"]}"/>
      <!-- Clean lines on each pillar block -->
      <line x1="158" y1="345" x2="282" y2="345" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="178" y1="285" x2="302" y2="285" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="198" y1="225" x2="322" y2="225" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Open briefing table & schematic circle on right -->
      <rect x="438" y="256" width="248" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="478" y="274" width="16" height="104" fill="{pal["shadow"]}"/>
      <rect x="630" y="274" width="16" height="104" fill="{pal["shadow"]}"/>
      <!-- Glowing schematic above table -->
      {halo(562, 162, 74, pal["accent"], 0.42, 0.14)}
      <circle cx="562" cy="162" r="46" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {gear(562, 162, 28, 21, 8, pal["cream"], pal["shadow"], pal["accent"])}
      <!-- Rising checkmark badge linking knowledge to control -->
      <path d="M 358 220 Q 418 148 486 156" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      {checkmark(422, 138, 22, pal["accent"], pal["cream"])}
    ''')


def _s096_05(pal: dict) -> str:
    """Chiarezza sullo scopo: luminous compass beacon aligning independent arrows."""
    return wrap_svg(f'''
      <!-- Concentric guidance rings -->
      <circle cx="400" cy="126" r="184" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="5 9" opacity="0.22"/>
      <circle cx="400" cy="126" r="112" fill="none" stroke="{pal["accent"]}" stroke-width="1.8" opacity="0.35"/>
      <!-- North Star purpose beacon -->
      {halo(400, 126, 78, pal["accent"], 0.55, 0.2)}
      {star4(400, 126, 48, pal["accent"])}
      {star4(400, 126, 20, pal["cream"])}
      <!-- Three independent sailor chevrons all aligned cleanly toward the same beacon -->
      <g transform="translate(178, 326) rotate(-42)">
        <polygon points="0,-38 24,26 0,10 -24,26" fill="{pal["cream"]}"/>
      </g>
      <line x1="210" y1="294" x2="342" y2="176" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.6"/>
      <g transform="translate(400, 352)">
        <polygon points="0,-42 26,28 0,12 -26,28" fill="{pal["accent"]}"/>
      </g>
      <line x1="400" y1="302" x2="400" y2="196" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <g transform="translate(622, 326) rotate(42)">
        <polygon points="0,-38 24,26 0,10 -24,26" fill="{pal["cream"]}"/>
      </g>
      <line x1="590" y1="294" x2="458" y2="176" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.6"/>
    ''')


def _s096_06(pal: dict) -> str:
    """L'azione deliberata: gloved hand pauses, points at valve with alert team rings."""
    return wrap_svg(f'''
      <!-- Bulkhead control panel -->
      <rect x="136" y="76" width="528" height="298" rx="18" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <!-- Inactive side valve -->
      <circle cx="246" cy="224" r="46" fill="none" stroke="{pal["muted"]}" stroke-width="10" opacity="0.5"/>
      <line x1="202" y1="224" x2="290" y2="224" stroke="{pal["muted"]}" stroke-width="6" opacity="0.5"/>
      <line x1="246" y1="180" x2="246" y2="268" stroke="{pal["muted"]}" stroke-width="6" opacity="0.5"/>
      <!-- Highlighted key valve under deliberate pause -->
      {halo(464, 224, 96, pal["accent"], 0.62, 0.18)}
      <circle cx="464" cy="224" r="56" fill="none" stroke="{pal["accent"]}" stroke-width="12"/>
      <circle cx="464" cy="224" r="14" fill="{pal["cream"]}"/>
      <line x1="412" y1="224" x2="516" y2="224" stroke="{pal["accent"]}" stroke-width="7"/>
      <line x1="464" y1="172" x2="464" y2="276" stroke="{pal["accent"]}" stroke-width="7"/>
      <!-- Minimalist pointing arm pausing right outside valve -->
      <g transform="translate(556, 304) rotate(-32)">
        <rect x="0" y="-12" width="112" height="24" rx="12" fill="{pal["cream"]}"/>
        <circle cx="-10" cy="0" r="16" fill="{pal["accent"]}"/>
      </g>
      <!-- Two sound/call-out arcs radiating upward -->
      <path d="M 412 134 A 64 64 0 0 1 516 134" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 384 114 A 96 96 0 0 1 544 114" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
      <!-- Alert team eye watching nearby -->
      <ellipse cx="246" cy="118" rx="34" ry="18" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="246" cy="118" r="9" fill="{pal["accent"]}"/>
    ''')


def _s096_07(pal: dict) -> str:
    """Dalla peggiore alla migliore: rising submarine hull surging from dim floor to crest stars."""
    return wrap_svg(f'''
      <!-- Deep seabed floor -->
      <path d="M 0 388 Q 200 358 400 382 T 800 364 L 800 450 L 0 450 Z" fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Surface horizon -->
      <line x1="0" y1="138" x2="800" y2="138" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
      <!-- Sweeping ascending progress curve -->
      <path d="M 102 326 C 266 320, 420 242, 622 146" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-dasharray="12 10" stroke-linecap="round"/>
      <!-- Past: low dimmed sinking submarine silhouette -->
      <g transform="translate(148, 324)" opacity="0.48">
        <ellipse cx="0" cy="0" rx="68" ry="22" fill="{pal["muted"]}"/>
        <rect x="-12" y="-34" width="24" height="22" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Present/Future: radiant sleek surfacing submarine breaking the wave crest -->
      {halo(608, 146, 108, pal["accent"], 0.44, 0.16)}
      <g transform="translate(594, 152) rotate(-14)">
        <ellipse cx="0" cy="0" rx="92" ry="28" fill="{pal["cream"]}"/>
        <rect x="-16" y="-44" width="32" height="28" rx="6" fill="{pal["cream"]}"/>
        <line x1="-2" y1="-44" x2="-2" y2="-66" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="-2" cy="-70" r="6" fill="{pal["accent"]}"/>
        <circle cx="44" cy="-2" r="7" fill="{pal["accent"]}"/>
      </g>
      <!-- Fleet crest stars celebrating top rating -->
      {star4(514, 72, 16, pal["accent"])}
      {star4(668, 66, 20, pal["cream"])}
      {star4(714, 106, 12, pal["accent"])}
    ''')


# =============================================================================
# BOOK 109 — Rework (7 scenes)
# =============================================================================


def _s109_01(pal: dict) -> str:
    """Pianificare è indovinare: crumbling fragile tall card tower vs solid immediate steps."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Fragile leaning 5-year forecast card stack -->
      <g opacity="0.62">
        <rect x="148" y="310" width="104" height="66" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="164" y="240" width="96" height="62" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" transform="rotate(-7 212 271)"/>
        <rect x="142" y="168" width="92" height="60" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" transform="rotate(9 188 198)"/>
        <rect x="184" y="96" width="84" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5" transform="rotate(-14 226 125)"/>
        <!-- Dotted guess cloud fading out -->
        <circle cx="242" cy="72" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="3 4"/>
      </g>
      <!-- RIGHT: Solid grounded next-step blocks -->
      {halo(618, 224, 96, pal["accent"], 0.4, 0.14)}
      <rect x="462" y="302" width="88" height="74" rx="10" fill="{pal["cream"]}"/>
      <rect x="562" y="256" width="88" height="120" rx="10" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="662" y="206" width="88" height="170" rx="10" fill="{pal["accent"]}"/>
      <!-- Crisp forward directional step arc -->
      <path d="M 506 286 L 606 238 L 706 188" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <circle cx="506" cy="286" r="7" fill="{pal["accent"]}"/>
      <circle cx="606" cy="238" r="7" fill="{pal["cream"]}"/>
      <circle cx="706" cy="188" r="9" fill="{pal["cream"]}"/>
    ''')


def _s109_02(pal: dict) -> str:
    """Le riunioni sono tossiche: giant draining 10-person table vs crisp 3-person decision."""
    dots = "".join(
        f'<circle cx="{126 + i * 52}" cy="118" r="15" fill="{pal["muted"]}" opacity="0.6"/>'
        f'<circle cx="{126 + i * 52}" cy="242" r="15" fill="{pal["muted"]}" opacity="0.6"/>'
        for i in range(5)
    )
    return wrap_svg(f'''
      <!-- Giant time-draining table on left -->
      <rect x="92" y="148" width="286" height="64" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      {dots}
      <!-- Hourglass draining precious hours downward -->
      <g transform="translate(235, 316)">
        <polygon points="-28,-40 28,-40 6,0 -6,0" fill="{pal["accent"]}" opacity="0.72"/>
        <polygon points="-6,0 6,0 28,40 -28,40" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="-32" y1="-40" x2="32" y2="-40" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-32" y1="40" x2="32" y2="40" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      {split_divider(pal, 444, False)}
      <!-- RIGHT: Crisp tiny focused huddle + timer + decision -->
      {halo(612, 212, 108, pal["accent"], 0.44, 0.14)}
      <circle cx="612" cy="212" r="64" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <circle cx="612" cy="128" r="20" fill="{pal["cream"]}"/>
      <circle cx="536" cy="256" r="20" fill="{pal["cream"]}"/>
      <circle cx="688" cy="256" r="20" fill="{pal["cream"]}"/>
      {checkmark(612, 212, 28, pal["accent"], pal["cream"])}
      <!-- Crisp stopwatch above -->
      <circle cx="612" cy="64" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="612" y1="64" x2="622" y2="54" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s109_03(pal: dict) -> str:
    """Gratta il tuo prurito: maker standing inside their own tool fitting exact key."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Giant clean product frame built right around maker -->
      {halo(400, 214, 152, pal["accent"], 0.36, 0.12)}
      <rect x="206" y="76" width="388" height="264" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="234" y="106" width="332" height="26" rx="8" fill="{pal["bg_mid"]}"/>
      <circle cx="256" cy="119" r="6" fill="{pal["accent"]}"/>
      <circle cx="278" cy="119" r="6" fill="{pal["cream"]}" opacity="0.5"/>
      <circle cx="300" cy="119" r="6" fill="{pal["cream"]}" opacity="0.35"/>
      <!-- Maker silhouette centered as first user -->
      {figure(326, 178, pal["cream"], 0.8)}
      <!-- Custom glowing wrench/key fitting seamlessly into lock slot -->
      <g transform="translate(476, 232)">
        <rect x="-56" y="-44" width="112" height="88" rx="14" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="0" cy="-6" r="18" fill="{pal["accent"]}"/>
        <rect x="-7" y="6" width="14" height="22" rx="4" fill="{pal["accent"]}"/>
      </g>
      <!-- Exact bridge connecting maker hand straight to slot -->
      <line x1="364" y1="226" x2="438" y2="226" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      {checkmark(568, 92, 22, pal["accent"], pal["cream"])}
    ''')


def _s109_04(pal: dict) -> str:
    """Metà prodotto, non un prodotto fatto a metà: bloated dim panel vs razor-sharp sculpted gem."""
    clutter = "".join(
        f'<rect x="{104 + (i % 3) * 70}" y="{128 + (i // 3) * 52}" width="54" height="36" rx="6" '
        f'fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 4"/>'
        for i in range(12)
    )
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- LEFT: Bloated half-baked messy grid -->
      <rect x="82" y="96" width="236" height="258" rx="16" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.72"/>
      {clutter}
      <!-- Diagonal red/accent scissors cut line across clutter -->
      <line x1="94" y1="336" x2="306" y2="112" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="8 7" opacity="0.78"/>
      <!-- RIGHT: Half the features, flawlessly crafted -->
      {halo(600, 224, 134, pal["accent"], 0.45, 0.16)}
      <rect x="488" y="96" width="224" height="258" rx="20" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4.5"/>
      <rect x="520" y="138" width="160" height="44" rx="12" fill="{pal["cream"]}"/>
      <rect x="520" y="202" width="160" height="44" rx="12" fill="{pal["accent"]}"/>
      <rect x="520" y="266" width="160" height="44" rx="12" fill="{pal["cream"]}"/>
      {checkmark(658, 160, 12, pal["accent"], pal["cream"])}
      {checkmark(658, 224, 12, pal["cream"], pal["accent"])}
      {checkmark(658, 288, 12, pal["accent"], pal["cream"])}
      {star4(716, 102, 16, pal["accent"])}
      {star4(474, 344, 12, pal["cream"])}
    ''')


def _s109_05(pal: dict) -> str:
    """Lancia adesso: stuck locked drawer vs open drawer launching rocket along user feedback arc."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- LEFT: Closed dusty desk drawer trapping unfinished paper plane -->
      <rect x="92" y="242" width="212" height="114" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="166" y="286" width="64" height="16" rx="6" fill="{pal["muted"]}"/>
      <!-- Faint trapped outline -->
      <polygon points="154,202 238,184 198,224" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <!-- Launch sweep arc soaring cleanly from core to sky -->
      <path d="M 284 268 C 362 246, 440 198, 608 106" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="10 8" stroke-linecap="round"/>
      <!-- Real user feedback nodes bouncing along trajectory -->
      <circle cx="408" cy="212" r="14" fill="{pal["cream"]}"/>
      <circle cx="512" cy="158" r="14" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Crisp soaring launched paper rocket -->
      {halo(632, 96, 68, pal["accent"], 0.45, 0.16)}
      <g transform="translate(632, 96) rotate(-28)">
        <polygon points="58,0 -34,-26 -18,0 -34,26" fill="{pal["accent"]}"/>
        <polygon points="58,0 -18,0 -34,-26" fill="{pal["cream"]}"/>
      </g>
      {star4(706, 152, 12, pal["cream"])}
      {star4(548, 72, 10, pal["accent"])}
    ''')


def _s109_06(pal: dict) -> str:
    """Le interruzioni: deep focus shield bubble deflecting notification pings and phone waves."""
    return wrap_svg(f'''
      <!-- Serene deep-focus sanctuary circle -->
      {halo(400, 224, 152, pal["accent"], 0.52, 0.12)}
      <circle cx="400" cy="224" r="118" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Focused maker assembling crisp vertical stack of blocks -->
      <rect x="348" y="256" width="104" height="24" rx="6" fill="{pal["cream"]}"/>
      <rect x="360" y="224" width="80" height="24" rx="6" fill="{pal["accent"]}"/>
      <rect x="372" y="192" width="56" height="24" rx="6" fill="{pal["cream"]}"/>
      {star4(400, 158, 16, pal["accent"])}
      <!-- Incoming pings deflected off outer shield perimeter -->
      <!-- Left: Notification bell -->
      <g transform="translate(152, 146)">
        <path d="M -22 14 L 22 14 L 16 -8 A 16 16 0 0 0 -16 -8 Z" fill="{pal["muted"]}"/>
        <circle cx="0" cy="20" r="5" fill="{pal["accent"]}"/>
      </g>
      <path d="M 192 162 L 266 184 L 224 128" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <!-- Bottom left: Phone vibration icon -->
      <rect x="138" y="286" width="28" height="44" rx="6" fill="{pal["muted"]}" transform="rotate(-14 152 308)"/>
      <path d="M 184 294 L 274 268 L 228 326" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 5" opacity="0.65"/>
      <!-- Right: Chat bubble interruption bouncing away -->
      <rect x="614" y="158" width="66" height="42" rx="12" fill="{pal["muted"]}"/>
      <path d="M 596 184 L 534 206 L 574 148" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <!-- Bottom right: Mail envelope bouncing away -->
      <rect x="610" y="276" width="60" height="40" rx="6" fill="{pal["muted"]}"/>
      <polyline points="610,276 640,300 670,276" fill="none" stroke="{pal["bg_dark"]}" stroke-width="2.5"/>
      <path d="M 594 286 L 534 264 L 576 322" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 5" opacity="0.65"/>
    ''')


def _s109_07(pal: dict) -> str:
    """Contro lo stakanovismo: exhausted midnight error chaos vs clean calm 8-hour daylight."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Late-night burnout window & error sparks -->
      <rect x="112" y="74" width="176" height="122" rx="12" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <path d="M 218 108 A 28 28 0 1 0 218 158 A 20 20 0 1 1 218 108 Z" fill="{pal["muted"]}"/>
      <!-- Exhausted desk + drooping lamp + jagged error sparks -->
      <rect x="108" y="294" width="184" height="14" rx="4" fill="{pal["muted"]}"/>
      <circle cx="176" cy="256" r="22" fill="{pal["muted"]}" opacity="0.7"/>
      <rect x="234" y="264" width="28" height="30" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <polyline points="204,226 226,204 218,236 244,218" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- RIGHT: Crisp 8-hour balanced day clock & upward bar -->
      {halo(600, 194, 128, pal["accent"], 0.44, 0.14)}
      <circle cx="600" cy="194" r="96" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- One clean highlighted 8-hour wedge slice (1/3 of circle) -->
      <path d="M 600 194 L 600 98 A 96 96 0 0 1 683 242 Z" fill="{pal["accent"]}"/>
      <circle cx="600" cy="194" r="12" fill="{pal["cream"]}"/>
      {checkmark(600, 336, 22, pal["accent"], pal["cream"])}
    ''')


# =============================================================================
# BOOK 128 — L'intestino felice (7 scenes)
# =============================================================================


def _s128_01(pal: dict) -> str:
    """Sedersi o accovacciarsi: kinked 90-degree tube vs smooth straightened squatting flow."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Seated 90-degree posture with kinked inner tube -->
      <rect x="132" y="268" width="96" height="108" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Seated silhouette profile -->
      <circle cx="174" cy="126" r="24" fill="{pal["muted"]}"/>
      <path d="M 164 156 L 164 252 L 246 252 L 246 356" fill="none" stroke="{pal["muted"]}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Kinked pinched inner passage -->
      <path d="M 170 198 L 170 250 L 210 264" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="158" y1="264" x2="188" y2="236" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- RIGHT: Squatting posture with smooth straightened flow -->
      <rect x="514" y="294" width="96" height="82" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Footstool -->
      <rect x="630" y="328" width="54" height="48" rx="6" fill="{pal["accent_soft"]}"/>
      <!-- Squatting silhouette profile -->
      <circle cx="574" cy="138" r="24" fill="{pal["cream"]}"/>
      <path d="M 556 170 L 548 274 L 642 232 L 656 322" fill="none" stroke="{pal["cream"]}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Straight smooth glowing downward passage -->
      {halo(552, 266, 52, pal["accent"], 0.45, 0.14)}
      <line x1="554" y1="196" x2="546" y2="314" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="546,332 532,306 560,306" fill="{pal["accent"]}"/>
    ''')


def _s128_02(pal: dict) -> str:
    """Due guardiani: automatic inner gatekeeper ring & conscious outer hinged gate."""
    return wrap_svg(f'''
      <!-- Winding organic digestive canal -->
      <path d="M 48 224 C 196 224, 244 224, 384 224 C 524 224, 572 224, 752 224"
            fill="none" stroke="{pal["shadow"]}" stroke-width="116" stroke-linecap="round"/>
      <line x1="64" y1="166" x2="736" y2="166" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <line x1="64" y1="282" x2="736" y2="282" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      <!-- Guardian 1: Inner automatic glowing ring pulsing signals upward -->
      {halo(286, 224, 76, pal["accent"], 0.55, 0.18)}
      <rect x="268" y="154" width="36" height="140" rx="18" fill="{pal["accent"]}"/>
      <!-- Signal waves rising gently from guardian 1 -->
      <path d="M 286 138 Q 286 106 336 96" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <circle cx="348" cy="96" r="8" fill="{pal["accent"]}"/>
      <!-- Guardian 2: Outer conscious sturdy valve gate with control dial -->
      <rect x="526" y="148" width="42" height="152" rx="10" fill="{pal["cream"]}"/>
      <circle cx="547" cy="112" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="532" y1="112" x2="562" y2="112" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Smooth flow beads moving toward exit -->
      <circle cx="152" cy="224" r="14" fill="{pal["accent_soft"]}"/>
      <circle cx="404" cy="224" r="12" fill="{pal["cream"]}" opacity="0.72"/>
      <line x1="604" y1="224" x2="712" y2="224" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="730,224 704,208 704,240" fill="{pal["accent"]}"/>
    ''')


def _s128_03(pal: dict) -> str:
    """L'intestino e il cervello: vagus nerve highway linking glowing brain & second-brain gut."""
    return wrap_svg(f'''
      <!-- Top: Main glowing brain dome -->
      {halo(400, 108, 76, pal["cream"], 0.42, 0.14)}
      <circle cx="376" cy="108" r="38" fill="{pal["cream"]}"/>
      <circle cx="424" cy="108" r="38" fill="{pal["cream"]}"/>
      <circle cx="400" cy="128" r="26" fill="{pal["cream"]}"/>
      <!-- Luminous Vagus nerve cable highway connecting brain & gut -->
      <path d="M 382 152 C 344 198, 456 232, 396 276" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <path d="M 418 152 C 456 198, 344 232, 404 276" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="7 7" opacity="0.75"/>
      <!-- Bidirectional pulse beads along vagus highway -->
      <circle cx="370" cy="196" r="8" fill="{pal["cream"]}"/>
      <circle cx="430" cy="212" r="8" fill="{pal["accent"]}"/>
      <circle cx="394" cy="244" r="7" fill="{pal["cream"]}"/>
      <!-- Bottom: Winding coiled second-brain gut garden -->
      {halo(400, 336, 118, pal["accent"], 0.4, 0.14)}
      <path d="M 272 304 C 272 272, 528 272, 528 304 C 528 336, 272 336, 272 368 C 272 396, 528 396, 528 368"
            fill="none" stroke="{pal["accent_soft"]}" stroke-width="34" stroke-linecap="round"/>
      <!-- Glowing enteric neuron nodes inside gut coils -->
      <circle cx="312" cy="296" r="7" fill="{pal["cream"]}"/>
      <circle cx="400" cy="286" r="8" fill="{pal["accent"]}"/>
      <circle cx="488" cy="296" r="7" fill="{pal["cream"]}"/>
      <circle cx="348" cy="348" r="7" fill="{pal["accent"]}"/>
      <circle cx="452" cy="356" r="8" fill="{pal["cream"]}"/>
    ''')


def _s128_04(pal: dict) -> str:
    """I batteri amici: friendly microbes fermenting fiber stems into vitamins & immune stars."""
    return wrap_svg(f'''
      <!-- Organic protective dome cross-section -->
      <rect x="78" y="88" width="644" height="274" rx="137" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <!-- Left: Dietary fiber branching stems -->
      <path d="M 186 296 L 186 154 M 186 238 L 146 196 M 186 218 L 226 178 M 186 186 L 154 152"
            fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="146" cy="196" r="7" fill="{pal["cream"]}"/>
      <circle cx="226" cy="178" r="7" fill="{pal["cream"]}"/>
      <circle cx="186" cy="154" r="7" fill="{pal["cream"]}"/>
      <!-- Flow arrow into microbiome garden -->
      <line x1="254" y1="224" x2="306" y2="224" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <!-- Center: Thriving friendly geometric microbes -->
      {halo(406, 224, 96, pal["accent"], 0.36, 0.14)}
      <rect x="336" y="168" width="62" height="28" rx="14" fill="{pal["accent"]}" transform="rotate(-18 367 182)"/>
      <rect x="404" y="216" width="68" height="30" rx="15" fill="{pal["cream"]}" transform="rotate(14 438 231)"/>
      <circle cx="364" cy="256" r="22" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="432" cy="164" r="16" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Right: Radiant vitamin stars & immune shield sparks -->
      {star4(584, 168, 22, pal["accent"])}
      {star4(628, 232, 16, pal["cream"])}
      <path d="M 552 252 L 598 252 L 598 286 Q 575 314 552 286 Z" fill="{pal["accent"]}" opacity="0.85"/>
    ''')


def _s128_05(pal: dict) -> str:
    """Il topo senza paura: tiny parasite orb altering mouse path directly toward waiting cat."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Waiting cat silhouette perched high on right -->
      <g transform="translate(612, 266)">
        <ellipse cx="0" cy="48" rx="48" ry="62" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="-16" cy="-24" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <polygon points="-44,-40 -36,-76 -16,-50" fill="{pal["cream"]}"/>
        <polygon points="-14,-50 4,-76 14,-40" fill="{pal["cream"]}"/>
        <circle cx="-28" cy="-28" r="4.5" fill="{pal["accent"]}"/>
        <circle cx="-4" cy="-28" r="4.5" fill="{pal["accent"]}"/>
        <path d="M 42 78 Q 92 66 78 12" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      </g>
      <!-- Wavy scent arc drifting from cat toward mouse -->
      <path d="M 548 228 Q 486 198 424 238 T 308 268" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <!-- Bold hypnotic forward arrow from mouse straight to cat -->
      <line x1="258" y1="322" x2="488" y2="322" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="9 7"/>
      <polygon points="504,322 478,306 478,338" fill="{pal["accent"]}"/>
      <!-- Small mouse silhouette with glowing parasite orb inside head -->
      <g transform="translate(178, 326)">
        <path d="M -52 14 Q -96 4 -108 -22" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <ellipse cx="0" cy="0" rx="54" ry="30" fill="{pal["cream"]}"/>
        <circle cx="38" cy="-28" r="16" fill="{pal["cream"]}"/>
        <circle cx="28" cy="-32" r="12" fill="{pal["accent_soft"]}"/>
        {halo(32, -8, 22, pal["accent"], 0.72, 0.25)}
        <circle cx="32" cy="-8" r="7" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s128_06(pal: dict) -> str:
    """Troppa pulizia: sterile bubble with weak shield vs vibrant farm hill with strong shield."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Over-sanitized glass dome & fragile cracked shield -->
      <path d="M 102 376 A 98 98 0 0 1 298 376" fill="{pal["bg_mid"]}" opacity="0.45" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Spray mist puffs -->
      <rect x="114" y="136" width="38" height="68" rx="6" fill="{pal["muted"]}" opacity="0.7"/>
      <circle cx="178" cy="144" r="5" fill="{pal["cream"]}" opacity="0.45"/>
      <circle cx="198" cy="162" r="4" fill="{pal["cream"]}" opacity="0.35"/>
      <!-- Weak cracked immune shield -->
      <path d="M 156 238 L 244 238 L 244 298 Q 200 342 156 298 Z"
            fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polyline points="200,248 188,282 210,294 196,322" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- RIGHT: Vibrant green farm hill & sturdy glowing immune shield -->
      <path d="M 424 376 Q 600 264 776 376 Z" fill="{pal["accent_soft"]}" opacity="0.45"/>
      <!-- Friendly outdoor sun & tiny soil microbes -->
      <circle cx="696" cy="108" r="32" fill="{pal["accent"]}" opacity="0.88"/>
      <circle cx="484" cy="296" r="11" fill="{pal["cream"]}"/>
      <circle cx="516" cy="264" r="8" fill="{pal["accent"]}"/>
      <circle cx="692" cy="288" r="10" fill="{pal["cream"]}"/>
      <!-- Strong solid luminous immune shield -->
      {halo(600, 232, 86, pal["accent"], 0.45, 0.16)}
      <path d="M 548 176 L 652 176 L 652 246 Q 600 302 548 246 Z" fill="{pal["accent"]}"/>
      {checkmark(600, 228, 22, pal["cream"], pal["accent"])}
    ''')


def _s128_07(pal: dict) -> str:
    """Gli antibiotici: capsule shockwave sweeping colony, then gradual sprouting recovery arc."""
    return wrap_svg(f'''
      <!-- Capsule pill splitting at left -->
      <g transform="translate(152, 168) rotate(-26)">
        <rect x="-58" y="-26" width="60" height="52" rx="26" fill="{pal["cream"]}"/>
        <rect x="2" y="-26" width="60" height="52" rx="26" fill="{pal["accent"]}"/>
        <line x1="2" y1="-26" x2="2" y2="26" stroke="{pal["bg_dark"]}" stroke-width="4"/>
      </g>
      <!-- Sweeping shockwave clearing middle colony -->
      <path d="M 248 106 A 92 128 0 0 1 248 294" fill="none" stroke="{pal["accent"]}" stroke-width="5" opacity="0.8"/>
      <path d="M 284 86 A 112 148 0 0 1 284 314" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.5"/>
      <!-- Cleared dim empty patch representing killed good bacteria -->
      <circle cx="348" cy="238" r="18" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.55"/>
      <circle cx="406" cy="274" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.45"/>
      <circle cx="384" cy="186" r="15" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.5"/>
      <!-- Gradual recovery arc rising toward right -->
      <path d="M 332 336 Q 504 338 666 232" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <polygon points="682,222 652,224 666,246" fill="{pal["cream"]}"/>
      <!-- Regrowing thriving colony on right -->
      {halo(618, 174, 78, pal["accent"], 0.42, 0.14)}
      <rect x="556" y="138" width="52" height="22" rx="11" fill="{pal["accent"]}" transform="rotate(-14 582 149)"/>
      <circle cx="628" cy="186" r="18" fill="{pal["cream"]}"/>
      <rect x="582" y="204" width="44" height="20" rx="10" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <circle cx="668" cy="142" r="12" fill="{pal["accent"]}"/>
    ''')


# =============================================================================
# BOOK 147 — La via della seta (7 scenes)
# =============================================================================


def _s147_01(pal: dict) -> str:
    """Il nome di una via: woven silk trade network linking West column, oasis dome & East pagoda."""
    return wrap_svg(f'''
      <!-- Woven interconnected silk road ribbons across Eurasia -->
      <path d="M 124 274 C 242 184, 338 292, 400 224 C 462 156, 568 258, 676 194"
            fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 124 274 C 246 318, 342 162, 400 224 C 458 286, 564 138, 676 194"
            fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="8 8" opacity="0.72"/>
      <!-- Left: West classical arch/column -->
      <g transform="translate(124, 274)">
        <rect x="-36" y="-56" width="72" height="12" rx="3" fill="{pal["cream"]}"/>
        <rect x="-26" y="-44" width="12" height="62" fill="{pal["cream"]}"/>
        <rect x="14" y="-44" width="12" height="62" fill="{pal["cream"]}"/>
        <rect x="-42" y="18" width="84" height="14" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Center: Oasis dome crossroads -->
      {halo(400, 224, 72, pal["accent"], 0.48, 0.16)}
      <path d="M 352 246 Q 400 146 448 246 Z" fill="{pal["accent"]}"/>
      <rect x="342" y="246" width="116" height="22" rx="6" fill="{pal["cream"]}"/>
      <!-- Right: East pagoda tiered roof -->
      <g transform="translate(676, 194)">
        <polygon points="-46,16 0,-18 46,16" fill="{pal["cream"]}"/>
        <polygon points="-34,-12 0,-42 34,-12" fill="{pal["accent"]}"/>
        <rect x="-22" y="16" width="44" height="32" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
      <!-- Traveling silk/spice node beads along the network -->
      <circle cx="258" cy="224" r="9" fill="{pal["cream"]}"/>
      <circle cx="542" cy="198" r="9" fill="{pal["accent"]}"/>
      <circle cx="284" cy="284" r="6" fill="{pal["accent_soft"]}"/>
      <circle cx="518" cy="242" r="6" fill="{pal["cream"]}"/>
      {star4(400, 118, 14, pal["accent"])}
    ''')


def _s147_02(pal: dict) -> str:
    """Il centro del mondo: shifting the historical focus ring from West edge to central hub."""
    return wrap_svg(f'''
      <!-- Dim shifted circle at far left (old Eurocentric view) -->
      <circle cx="152" cy="224" r="56" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.58"/>
      <circle cx="152" cy="224" r="14" fill="{pal["muted"]}" opacity="0.55"/>
      <!-- Bold shift arrow moving focal center right to Persia/Baghdad/Samarkand -->
      <line x1="216" y1="224" x2="298" y2="224" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="7 6"/>
      <polygon points="316,224 290,210 290,238" fill="{pal["accent"]}"/>
      <!-- Grand radiant central hub -->
      <circle cx="468" cy="224" r="184" fill="none" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="5 8" opacity="0.24"/>
      <circle cx="468" cy="224" r="128" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.45"/>
      {halo(468, 224, 92, pal["accent"], 0.55, 0.2)}
      <!-- Stylized golden dome silhouette at dead center -->
      <path d="M 412 252 Q 468 128 524 252 Z" fill="{pal["cream"]}"/>
      <path d="M 432 252 Q 468 176 504 252 Z" fill="{pal["accent"]}"/>
      <rect x="398" y="252" width="140" height="24" rx="6" fill="{pal["cream"]}"/>
      <!-- Radiating trade rays reaching all horizons -->
      <line x1="468" y1="120" x2="468" y2="54" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="468" y1="328" x2="468" y2="394" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="572" y1="224" x2="722" y2="224" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="546" y1="146" x2="664" y2="74" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>
      <line x1="546" y1="302" x2="664" y2="374" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>
      <circle cx="722" cy="224" r="10" fill="{pal["cream"]}"/>
    ''')


def _s147_03(pal: dict) -> str:
    """La Casa della Sapienza: Baghdad horseshoe arch framing astrolabe & converging scrolls."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Grand pointed horseshoe arch -->
      <path d="M 224 382 L 224 202 Q 224 72 400 58 Q 576 72 576 202 L 576 382"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="8"/>
      <path d="M 264 382 L 264 214 Q 264 114 400 100 Q 536 114 536 214 L 536 382"
            fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.65"/>
      <!-- Hanging brass astrolabe in center halo -->
      <line x1="400" y1="58" x2="400" y2="152" stroke="{pal["cream"]}" stroke-width="3"/>
      {halo(400, 214, 78, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="214" r="54" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <circle cx="400" cy="214" r="34" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="348" y1="246" x2="452" y2="182" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="400" cy="214" r="8" fill="{pal["accent"]}"/>
      <!-- Three converging knowledge scrolls/ribbons from outside -->
      <path d="M 78 242 L 286 242" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <rect x="78" y="218" width="44" height="48" rx="6" fill="{pal["cream"]}"/>
      <path d="M 722 242 L 514 242" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <rect x="678" y="218" width="44" height="48" rx="6" fill="{pal["accent"]}"/>
      <!-- Open codex resting below astrolabe -->
      <path d="M 332 342 Q 366 328 400 342 Q 434 328 468 342 L 468 370 Q 434 358 400 370 Q 366 358 332 370 Z"
            fill="{pal["cream"]}"/>
    ''')


def _s147_04(pal: dict) -> str:
    """La peste viaggia: trade ship & caravan routes carrying darkening shadow-spore rings."""
    return wrap_svg(f'''
      <!-- Stylized sea coastline on bottom -->
      <path d="M 0 318 Q 180 286 380 318 T 800 302 L 800 450 L 0 450 Z" fill="{pal["shadow"]}" opacity="0.68"/>
      <!-- Trade route curving west from eastern hills to harbor -->
      <path d="M 712 192 C 562 128, 424 268, 174 282"
            fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="10 8"/>
      <!-- Spreading shadow spore rings creeping west -->
      <circle cx="628" cy="182" r="22" fill="{pal["accent"]}" opacity="0.35"/>
      <circle cx="628" cy="182" r="10" fill="{pal["accent"]}"/>
      <circle cx="484" cy="198" r="32" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.72"/>
      <circle cx="484" cy="198" r="12" fill="{pal["accent"]}"/>
      <circle cx="348" cy="244" r="42" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.65"/>
      <circle cx="348" cy="244" r="14" fill="{pal["accent"]}"/>
      <!-- Moored merchant caravel ship on harbor wave -->
      <g transform="translate(178, 294)">
        <path d="M -68 0 L 68 0 Q 48 38 -48 38 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="0" x2="0" y2="-92" stroke="{pal["cream"]}" stroke-width="5"/>
        <path d="M 0 -84 Q 58 -52 0 -16 Z" fill="{pal["muted"]}" opacity="0.72"/>
        <circle cx="0" cy="-98" r="6" fill="{pal["accent"]}"/>
      </g>
      <!-- Distant dark coastal towers -->
      <rect x="64" y="236" width="28" height="72" fill="{pal["muted"]}" opacity="0.65"/>
      <rect x="96" y="256" width="22" height="52" fill="{pal["muted"]}" opacity="0.5"/>
    ''')


def _s147_05(pal: dict) -> str:
    """Le monete arabe in Svezia: river trail carrying gleaming coins north to Viking prow."""
    coins = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="16" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>'
        f'<circle cx="{cx}" cy="{cy}" r="6" fill="{pal["accent"]}"/>'
        for cx, cy in [(462, 344), (378, 286), (434, 224), (344, 168)]
    )
    return wrap_svg(f'''
      <!-- Winding wide river channel flowing south-to-north -->
      <path d="M 520 406 C 480 318, 326 306, 376 218 C 414 152, 268 122, 226 68"
            fill="none" stroke="{pal["shadow"]}" stroke-width="76" stroke-linecap="round"/>
      <path d="M 520 406 C 480 318, 326 306, 376 218 C 414 152, 268 122, 226 68"
            fill="none" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-dasharray="9 9" stroke-linecap="round"/>
      <!-- Bottom right: Southern Islamic arch origin -->
      <path d="M 564 386 Q 618 308 672 386 Z" fill="{pal["accent"]}"/>
      <rect x="552" y="386" width="132" height="18" rx="4" fill="{pal["cream"]}"/>
      <!-- Top left: Northern pine silhouettes & Viking ship prow -->
      <polygon points="108,176 132,118 156,176" fill="{pal["muted"]}"/>
      <polygon points="146,184 176,104 206,184" fill="{pal["soft"]}"/>
      <!-- Viking longship hull -->
      <path d="M 198 126 Q 272 152 332 104 L 314 148 Q 252 178 198 126 Z" fill="{pal["cream"]}"/>
      <circle cx="242" cy="144" r="9" fill="{pal["accent"]}"/>
      <circle cx="268" cy="146" r="9" fill="{pal["accent"]}"/>
      <circle cx="294" cy="138" r="9" fill="{pal["accent"]}"/>
      <!-- Gleaming silver Arabic coins ascending the river -->
      {halo(434, 224, 52, pal["accent"], 0.35, 0.12)}
      {coins}
    ''')


def _s147_06(pal: dict) -> str:
    """Il petrolio della Persia: pivot from dim coal heap to desert oil derrick fueling ship."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {split_divider(pal, 316, True)}
      <!-- LEFT: Dim coal pile fading into past -->
      <g opacity="0.58">
        <polygon points="94,378 148,298 214,312 268,378" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="172" cy="348" r="18" fill="{pal["muted"]}"/>
        <circle cx="206" cy="356" r="14" fill="{pal["muted"]}"/>
        <rect x="132" y="184" width="28" height="114" fill="{pal["muted"]}"/>
        <circle cx="146" cy="154" r="18" fill="{pal["muted"]}" opacity="0.45"/>
      </g>
      <!-- RIGHT: Persian desert oil derrick & ship funnel -->
      <path d="M 332 378 Q 486 308 648 378 Z" fill="{pal["accent_soft"]}" opacity="0.32"/>
      <!-- Steel oil derrick lattice -->
      <polygon points="404,368 446,118 470,118 512,368" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      <line x1="418" y1="286" x2="498" y2="286" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="430" y1="214" x2="486" y2="214" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="440" y1="158" x2="476" y2="158" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Radiant golden oil droplet surging upward -->
      {halo(458, 92, 46, pal["accent"], 0.52, 0.2)}
      <path d="M 458 58 C 482 92 482 118 458 118 C 434 118 434 92 458 58 Z" fill="{pal["accent"]}"/>
      <!-- Pipeline feeding sleek modern navy ship silhouette -->
      <path d="M 498 298 L 604 298" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="618,298 594,284 594,312" fill="{pal["accent"]}"/>
      <path d="M 622 332 L 736 332 L 718 374 L 638 374 Z" fill="{pal["cream"]}"/>
      <rect x="656" y="290" width="24" height="42" fill="{pal["accent"]}"/>
    ''')


def _s147_07(pal: dict) -> str:
    """Le nuove vie della seta: glowing modern globe arcs, rail viaduct & eastward pulse."""
    return wrap_svg(f'''
      <!-- Sweeping curved planet horizon -->
      <path d="M 32 394 Q 400 224 768 394" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
      <path d="M 32 394 Q 400 224 768 394 L 768 450 L 32 450 Z" fill="{pal["shadow"]}" opacity="0.58"/>
      <!-- Modern rail/shipping arcs lifting across continents -->
      <path d="M 142 342 Q 396 86 658 298" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 248 312 Q 448 164 658 298" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.72"/>
      <!-- Viaduct pillars along western curve -->
      <line x1="256" y1="262" x2="256" y2="334" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      <line x1="336" y1="212" x2="336" y2="306" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      <!-- Western & African ports (small nodes) -->
      <circle cx="142" cy="342" r="14" fill="{pal["cream"]}"/>
      <circle cx="248" cy="312" r="10" fill="{pal["muted"]}"/>
      <!-- Radiant resurgent Eastern hub skyline -->
      {halo(658, 298, 86, pal["accent"], 0.5, 0.18)}
      <rect x="618" y="218" width="22" height="84" rx="3" fill="{pal["cream"]}"/>
      <rect x="646" y="182" width="28" height="120" rx="3" fill="{pal["accent"]}"/>
      <rect x="680" y="232" width="20" height="70" rx="3" fill="{pal["cream"]}"/>
      {star4(660, 146, 16, pal["accent"])}
      <!-- Moving eastward light arrow near top crest -->
      <polygon points="486,178 456,164 462,194" fill="{pal["cream"]}"/>
    ''')


# =============================================================================
# BOOK 166 — The Elements of Style (7 scenes)
# =============================================================================


def _s166_01(pal: dict) -> str:
    """Ometti le parole inutili: bloated row sliced cleanly down to three sharp essentials."""
    bloated = "".join(
        f'<rect x="{88 + i * 92}" y="114" width="76" height="36" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.68"/>'
        for i in range(7)
    )
    return wrap_svg(f'''
      <!-- Top: Bloated unnecessary word blocks struck away -->
      {bloated}
      <line x1="78" y1="132" x2="722" y2="132" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Minimalist scissors pivot hovering center -->
      <g transform="translate(400, 186)">
        <circle cx="-18" cy="18" r="12" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="18" cy="18" r="12" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="-10" y1="8" x2="26" y2="-28" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="10" y1="8" x2="-26" y2="-28" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Downward trimming arrow -->
      <line x1="400" y1="226" x2="400" y2="266" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 5"/>
      <!-- Bottom: Three crisp gleaming essential blocks -->
      {halo(400, 316, 118, pal["accent"], 0.42, 0.14)}
      <rect x="204" y="292" width="112" height="48" rx="12" fill="{pal["cream"]}"/>
      <rect x="344" y="292" width="112" height="48" rx="12" fill="{pal["accent"]}"/>
      <rect x="484" y="292" width="112" height="48" rx="12" fill="{pal["cream"]}"/>
      {star4(628, 286, 14, pal["accent"])}
    ''')


def _s166_02(pal: dict) -> str:
    """La forma attiva: sluggish tangled passive loop vs crisp direct forward active arrow."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- LEFT: Passive sluggish tangled loop dragging backward -->
      <path d="M 326 244 C 242 328, 124 274, 152 178 C 178 96, 286 154, 232 232"
            fill="none" stroke="{pal["muted"]}" stroke-width="10" stroke-dasharray="10 8" stroke-linecap="round"/>
      <polygon points="222,248 224,218 248,234" fill="{pal["muted"]}"/>
      <rect x="278" y="138" width="52" height="36" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- RIGHT: Active direct straight arrow launching envelope forward -->
      {halo(600, 224, 118, pal["accent"], 0.42, 0.14)}
      <circle cx="484" cy="224" r="24" fill="{pal["cream"]}"/>
      <line x1="518" y1="224" x2="664" y2="224" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <polygon points="692,224 652,196 652,252" fill="{pal["accent"]}"/>
      <!-- Envelope at sharp destination -->
      <rect x="698" y="198" width="54" height="52" rx="8" fill="{pal["cream"]}"/>
      <polyline points="698,200 725,226 752,200" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
    ''')


def _s166_03(pal: dict) -> str:
    """La forma positiva: double-negative crossed-out fog vs pure bright illuminated shape."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- LEFT: Double-negative fog obscuring shape -->
      <circle cx="200" cy="224" r="88" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 7"/>
      <circle cx="200" cy="224" r="46" fill="{pal["muted"]}" opacity="0.28"/>
      <!-- Two overlapping confused X slashes -->
      <line x1="138" y1="162" x2="262" y2="286" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="262" y1="162" x2="138" y2="286" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="164" y1="134" x2="236" y2="314" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6" opacity="0.55"/>
      <!-- RIGHT: Clear positive radiant orb & checkmark -->
      {halo(600, 224, 128, pal["accent"], 0.48, 0.18)}
      <circle cx="600" cy="224" r="78" fill="{pal["cream"]}"/>
      {checkmark(600, 224, 42, pal["accent"], pal["cream"])}
      {star4(704, 128, 16, pal["accent"])}
      {star4(496, 316, 12, pal["cream"])}
    ''')


def _s166_04(pal: dict) -> str:
    """Concreto e specifico: vague grey drifting cloud vs crisp framed 3-day rain window."""
    rain = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 16}" y2="{y + 42}" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>'
        for x, y in [(532, 138), (586, 122), (642, 138), (558, 206), (614, 198), (668, 212)]
    )
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- LEFT: Vague drifting abstract grey cloud -->
      <g opacity="0.55">
        <path d="M 118 242 C 92 242, 92 192, 132 192 C 146 146, 226 142, 242 186 C 288 182, 294 242, 254 242 Z"
              fill="{pal["muted"]}"/>
        <line x1="142" y1="276" x2="246" y2="276" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="6 8" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Crisp specific framed rain window & 3 notched day bars -->
      {halo(600, 204, 132, pal["accent"], 0.36, 0.12)}
      <rect x="488" y="88" width="224" height="218" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      {rain}
      <!-- Puddle ripple -->
      <ellipse cx="600" cy="278" rx="68" ry="10" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.65"/>
      <!-- Three crisp day bars directly underneath -->
      <rect x="508" y="330" width="52" height="16" rx="6" fill="{pal["accent"]}"/>
      <rect x="574" y="330" width="52" height="16" rx="6" fill="{pal["accent"]}"/>
      <rect x="640" y="330" width="52" height="16" rx="6" fill="{pal["accent"]}"/>
    ''')


def _s166_05(pal: dict) -> str:
    """Le parole vicine: misplaced telescope sightlines above vs tight aligned chain below."""
    return wrap_svg(f'''
      <!-- TOP: Misaligned scattered words drifting apart -->
      <g opacity="0.58">
        <rect x="114" y="92" width="118" height="38" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="336" y="72" width="126" height="38" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="568" y="102" width="118" height="38" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <path d="M 232 112 Q 284 156 336 92" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
        <path d="M 462 92 Q 515 154 568 122" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 6"/>
      </g>
      <!-- CENTER: Distant hill & telescope clarity illustration -->
      <path d="M 88 268 Q 224 194 362 268 L 712 268" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.3"/>
      <!-- Telescope angled cleanly -->
      <g transform="translate(566, 212) rotate(-18)">
        <rect x="-56" y="-12" width="112" height="24" rx="6" fill="{pal["cream"]}"/>
        <rect x="44" y="-16" width="18" height="32" rx="4" fill="{pal["accent"]}"/>
      </g>
      <line x1="504" y1="212" x2="262" y2="212" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
      <circle cx="236" cy="212" r="14" fill="{pal["accent"]}"/>
      <!-- BOTTOM: Tightly snapped interlocking word blocks -->
      {halo(400, 342, 134, pal["accent"], 0.4, 0.14)}
      <rect x="148" y="314" width="156" height="54" rx="12" fill="{pal["cream"]}"/>
      <rect x="316" y="314" width="168" height="54" rx="12" fill="{pal["accent"]}"/>
      <rect x="496" y="314" width="156" height="54" rx="12" fill="{pal["cream"]}"/>
      <circle cx="310" cy="341" r="8" fill="{pal["bg_dark"]}"/>
      <circle cx="490" cy="341" r="8" fill="{pal["bg_dark"]}"/>
    ''')


def _s166_06(pal: dict) -> str:
    """La fine della frase: understated cadence blocks leading to towering radiant finale."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Understated opening & middle blocks -->
      <rect x="108" y="316" width="92" height="58" rx="10" fill="{pal["muted"]}" opacity="0.72"/>
      <rect x="224" y="294" width="92" height="80" rx="10" fill="{pal["soft"]}"/>
      <rect x="340" y="272" width="92" height="102" rx="10" fill="{pal["cream"]}" opacity="0.85"/>
      <rect x="456" y="250" width="92" height="124" rx="10" fill="{pal["cream"]}"/>
      <!-- Towering powerful radiant end-position block -->
      {halo(632, 198, 118, pal["accent"], 0.5, 0.18)}
      <rect x="576" y="128" width="112" height="246" rx="14" fill="{pal["accent"]}"/>
      {star4(632, 86, 28, pal["accent"])}
      {star4(632, 86, 12, pal["cream"])}
      <!-- Ascending momentum line connecting cadence tops -->
      <path d="M 154 294 L 502 226 L 614 106" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.65"/>
    ''')


def _s166_07(pal: dict) -> str:
    """Non scrivere troppo: heavy over-decorated baroque frame vs pure borderless clarity."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- LEFT: Heavy bloated ornate frame obscuring tiny dim card -->
      <g opacity="0.7">
        <rect x="82" y="96" width="236" height="258" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="18"/>
        <rect x="114" y="128" width="172" height="194" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="10 6"/>
        <circle cx="82" cy="96" r="18" fill="{pal["muted"]}"/>
        <circle cx="318" cy="96" r="18" fill="{pal["muted"]}"/>
        <circle cx="82" cy="354" r="18" fill="{pal["muted"]}"/>
        <circle cx="318" cy="354" r="18" fill="{pal["muted"]}"/>
        <!-- Tiny cramped dim line buried inside -->
        <rect x="158" y="216" width="84" height="16" rx="6" fill="{pal["cream"]}" opacity="0.4"/>
      </g>
      <!-- RIGHT: Effortless invisible clarity — single pure luminous line -->
      {halo(600, 224, 134, pal["accent"], 0.44, 0.14)}
      <rect x="474" y="106" width="252" height="236" rx="18" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.72"/>
      <line x1="518" y1="224" x2="682" y2="224" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="682" cy="224" r="10" fill="{pal["accent"]}"/>
      {star4(600, 152, 12, pal["accent"])}
    ''')


SCENES_BY_BOOK: dict[int, list] = {
    48: [
        _s048_01, _s048_02, _s048_03, _s048_04, _s048_05,
        _s048_06, _s048_07, _s048_08, _s048_09, _s048_10,
    ],
    96: [
        _s096_01, _s096_02, _s096_03, _s096_04, _s096_05,
        _s096_06, _s096_07,
    ],
    109: [
        _s109_01, _s109_02, _s109_03, _s109_04, _s109_05,
        _s109_06, _s109_07,
    ],
    128: [
        _s128_01, _s128_02, _s128_03, _s128_04, _s128_05,
        _s128_06, _s128_07,
    ],
    147: [
        _s147_01, _s147_02, _s147_03, _s147_04, _s147_05,
        _s147_06, _s147_07,
    ],
    166: [
        _s166_01, _s166_02, _s166_03, _s166_04, _s166_05,
        _s166_06, _s166_07,
    ],
}
