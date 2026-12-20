"""Editorial 16:9 SVG story scenes — batch 5i (6 books, 46 scenes).

Books:
  50  - Inciampare nella felicita (9 scenes)
  77  - Crea il tuo secondo cervello (9 scenes)
  120 - Come risolvere i problemi di matematica (7 scenes)
  140 - Le consolazioni della filosofia (7 scenes)
  158 - L'onda che verra (7 scenes)
  178 - Sta scherzando, Mr. Feynman! (7 scenes)
"""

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


# ---------------------------------------------------------------------------
# Book 50: Inciampare nella felicita (9 scenes)
# ---------------------------------------------------------------------------

def _s050_01(pal: dict) -> str:
    """Young professors: dramatic predicted storm trough vs serene actual horizon."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Subtle horizontal baseline of actual serenity -->
      <line x1="68" y1="214" x2="732" y2="214" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.28"/>
      <!-- Dramatic predicted plunge (dashed curve going way down) -->
      <path d="M 96 208 C 210 212 248 358 378 356 C 488 354 574 334 696 322"
            fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="10 8" opacity="0.72"/>
      <polygon points="704,321 684,312 686,332" fill="{pal["muted"]}" opacity="0.72"/>
      <!-- Storm cloud marking feared catastrophe -->
      <g transform="translate(274, 304)" opacity="0.45">
        <path d="M -38 8 A 20 20 0 0 1 -16 -14 A 24 24 0 0 1 28 -10 A 18 18 0 0 1 40 8 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="-14" y1="16" x2="-20" y2="28" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round"/>
        <line x1="6" y1="16" x2="0" y2="28" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round"/>
        <line x1="24" y1="16" x2="18" y2="28" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round"/>
      </g>
      <!-- Actual steady golden curve -->
      <path d="M 96 208 C 216 184 316 230 426 204 C 528 180 612 206 704 190"
            fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      {halo(704, 190, 42, pal["accent"], 0.45, 0.16)}
      <circle cx="96" cy="208" r="10" fill="{pal["cream"]}"/>
      <!-- Two professors standing nearly level on right -->
      <g transform="translate(524, 108)">
        {halo(0, 42, 48, pal["accent"], 0.3, 0.1)}
        <circle cx="0" cy="14" r="14" fill="{pal["cream"]}"/>
        <polygon points="-22,-2 0,-12 22,-2 0,6" fill="{pal["accent"]}"/>
        <path d="M -18 52 A 18 18 0 0 1 18 52 L 18 82 L -18 82 Z" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(612, 122)">
        <circle cx="0" cy="14" r="14" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="-15" y="34" width="30" height="36" rx="10" fill="{pal["cream"]}" opacity="0.88"/>
        <circle cx="0" cy="14" r="22" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.6"/>
      </g>
      <!-- Equal-level bracket connecting both serenities -->
      <line x1="510" y1="226" x2="626" y2="226" stroke="{pal["accent_soft"]}" stroke-width="3" stroke-linecap="round"/>
      {star4(568, 80, 14, pal["accent"])}
    ''')


def _s050_02(pal: dict) -> str:
    """Cold clumped spaghetti thought vs retouched beach postcard hiding wind & sand."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Plate of cold spaghetti inside wrinkled thought cloud -->
      <g transform="translate(204, 210)">
        <circle cx="-116" cy="-76" r="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <circle cx="-90" cy="-102" r="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <ellipse cx="0" cy="64" rx="116" ry="28" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <ellipse cx="0" cy="54" rx="92" ry="18" fill="{pal["bg_mid"]}"/>
        <!-- Clumped pasta tangle -->
        <path d="M -62 50 C -58 0 -18 -24 10 -6 C 36 10 56 -16 64 46" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
        <path d="M -48 54 C -36 14 4 8 28 22 C 46 32 42 46 34 54" fill="none" stroke="{pal["soft"]}" stroke-width="7" stroke-linecap="round"/>
        <path d="M -26 52 C -12 24 18 28 18 52" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.65"/>
        <!-- Cold sauce blob & frost stars -->
        <circle cx="-4" cy="14" r="18" fill="{pal["accent_soft"]}" opacity="0.5"/>
        <g stroke="{pal["cream"]}" stroke-width="2" opacity="0.45">
          <line x1="-68" y1="-34" x2="-52" y2="-34"/>
          <line x1="-60" y1="-42" x2="-60" y2="-26"/>
          <line x1="68" y1="-26" x2="84" y2="-26"/>
          <line x1="76" y1="-34" x2="76" y2="-18"/>
        </g>
        <!-- Fork recoiling -->
        <line x1="68" y1="-64" x2="108" y2="-18" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 62 -72 L 74 -58 M 68 -78 L 80 -64 M 56 -66 L 68 -52" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Retouched glossy beach poster with hidden annoyances peeking behind -->
      <g transform="translate(596, 206)">
        <!-- Hidden back card: traffic cars & wind gusts peeking out -->
        <g transform="rotate(9) translate(28, -14)">
          <rect x="-112" y="-128" width="224" height="256" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
          <!-- Traffic car shapes peeking top-right -->
          <rect x="44" y="-108" width="46" height="18" rx="5" fill="{pal["muted"]}"/>
          <circle cx="54" cy="-88" r="5" fill="{pal["shadow"]}"/>
          <circle cx="80" cy="-88" r="5" fill="{pal["shadow"]}"/>
          <!-- Wind swirls peeking right -->
          <path d="M 62 -28 Q 92 -28 92 -42 Q 92 -52 78 -52" fill="none" stroke="{pal["soft"]}" stroke-width="3" stroke-linecap="round"/>
          <path d="M 56 -6 Q 94 -6 94 10" fill="none" stroke="{pal["soft"]}" stroke-width="3" stroke-linecap="round"/>
          <!-- Sand grains peeking bottom-right -->
          <circle cx="72" cy="78" r="3" fill="{pal["accent_soft"]}"/>
          <circle cx="84" cy="92" r="2.5" fill="{pal["accent_soft"]}"/>
          <circle cx="62" cy="100" r="3.5" fill="{pal["accent_soft"]}"/>
        </g>
        <!-- Glossy front beach postcard -->
        <g transform="rotate(-4)">
          <rect x="-118" y="-124" width="236" height="248" rx="14" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
          <rect x="-102" y="-108" width="204" height="200" rx="8" fill="{pal["shadow"]}"/>
          {halo(42, -52, 46, pal["accent"], 0.4, 0.22)}
          <circle cx="42" cy="-52" r="24" fill="{pal["accent"]}"/>
          <!-- Calm sea waves -->
          <path d="M -102 22 Q -50 6 0 22 T 102 22 L 102 92 L -102 92 Z" fill="{pal["muted"]}" opacity="0.45"/>
          <path d="M -102 52 Q -40 38 18 52 T 102 48 L 102 92 L -102 92 Z" fill="{pal["accent_soft"]}" opacity="0.72"/>
          <!-- Palm silhouette -->
          <path d="M -64 92 Q -54 10 -34 -36" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
          <path d="M -34 -36 Q -78 -56 -90 -24" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
          <path d="M -34 -36 Q -62 -76 -16 -74" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
          <path d="M -34 -36 Q 4 -66 18 -30" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
          {star4(-78, -88, 10, pal["cream"])}
        </g>
      </g>
    ''')


def _s050_03(pal: dict) -> str:
    """Grocery shopping hungry (cookies/chips overflowing) vs full (salad & yogurt)."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Hungry moon/hollow stomach indicator + overflowing cart -->
      <g transform="translate(88, 66)">
        <circle cx="114" cy="40" r="28" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 5"/>
        <circle cx="114" cy="40" r="10" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
      </g>
      <g transform="translate(96, 178)">
        <!-- Overflowing snacks: cookies, chips bags, double boxes -->
        <rect x="34" y="-32" width="54" height="68" rx="6" fill="{pal["accent"]}"/>
        <rect x="44" y="-18" width="34" height="14" rx="3" fill="{pal["cream"]}" opacity="0.82"/>
        <rect x="94" y="-48" width="56" height="84" rx="8" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="122" cy="-10" r="14" fill="{pal["cream"]}" opacity="0.75"/>
        <circle cx="164" cy="-16" r="24" fill="{pal["accent"]}"/>
        <circle cx="156" cy="-22" r="3" fill="{pal["shadow"]}"/>
        <circle cx="172" cy="-14" r="3" fill="{pal["shadow"]}"/>
        <circle cx="160" cy="-6" r="3" fill="{pal["shadow"]}"/>
        <circle cx="62" cy="18" r="20" fill="{pal["cream"]}" opacity="0.85"/>
        <circle cx="56" cy="14" r="2.5" fill="{pal["shadow"]}"/>
        <circle cx="68" cy="22" r="2.5" fill="{pal["shadow"]}"/>
        <!-- Cart basket -->
        <path d="M -8 24 L 22 24 L 46 122 L 184 122 L 208 38 L 28 38" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
        <line x1="68" y1="38" x2="78" y2="122" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
        <line x1="118" y1="38" x2="118" y2="122" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
        <line x1="164" y1="38" x2="152" y2="122" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
        <circle cx="64" cy="152" r="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="168" cy="152" r="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Full calm glowing orb + modest salad & yogurt cart -->
      <g transform="translate(492, 66)">
        {halo(114, 40, 38, pal["cream"], 0.35, 0.14)}
        <circle cx="114" cy="40" r="24" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(496, 178)">
        <!-- Calm salad bowl + leafy greens -->
        <path d="M 52 54 A 34 26 0 0 0 120 54 Z" fill="{pal["cream"]}"/>
        <ellipse cx="70" cy="44" rx="18" ry="11" transform="rotate(-24 70 44)" fill="{pal["accent_soft"]}"/>
        <ellipse cx="94" cy="36" rx="18" ry="11" transform="rotate(14 94 36)" fill="{pal["accent"]}"/>
        <ellipse cx="106" cy="46" rx="14" ry="9" transform="rotate(34 106 46)" fill="{pal["accent_soft"]}"/>
        <!-- Neat yogurt cup -->
        <polygon points="134,26 176,26 168,88 142,88" fill="{pal["cream"]}" opacity="0.9"/>
        <rect x="130" y="18" width="50" height="10" rx="4" fill="{pal["accent"]}"/>
        <!-- Cart basket -->
        <path d="M -8 24 L 22 24 L 46 122 L 184 122 L 208 38 L 28 38" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
        <line x1="68" y1="38" x2="78" y2="122" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
        <line x1="118" y1="38" x2="118" y2="122" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
        <line x1="164" y1="38" x2="152" y2="122" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
        <circle cx="64" cy="152" r="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="168" cy="152" r="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
    ''')


def _s050_04(pal: dict) -> str:
    """Psychological immune system stitching a cracked heart/house silhouette with golden thread."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 212, 168, pal["accent"], 0.25, 0.08)}
      <!-- Protective outer translucent shield contour -->
      <path d="M 400 58 L 548 112 L 534 250 C 520 326 462 368 400 392 C 338 368 280 326 266 250 L 252 112 Z"
            fill="{pal["shadow"]}" fill-opacity="0.55" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 6" opacity="0.72"/>
      <!-- Heart halves gently rejoined -->
      <path d="M 394 316 C 304 258 288 182 342 152 C 368 138 386 154 394 176 L 382 212 L 402 246 L 386 278 Z"
            fill="{pal["cream"]}" opacity="0.9"/>
      <path d="M 406 316 C 496 258 512 182 458 152 C 432 138 414 154 406 176 L 394 212 L 414 246 L 398 278 Z"
            fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Glowing golden stitches closing the seam -->
      <g stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round">
        <line x1="372" y1="194" x2="424" y2="194"/>
        <line x1="376" y1="228" x2="428" y2="228"/>
        <line x1="376" y1="262" x2="424" y2="262"/>
        <line x1="382" y1="294" x2="416" y2="294"/>
      </g>
      <!-- Curved sewing needle pulling luminous thread -->
      <path d="M 424 194 Q 502 154 576 196 Q 624 224 654 184" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 5"/>
      <g transform="translate(656, 178) rotate(-32)">
        <polygon points="0,-5 68,0 0,5" fill="{pal["cream"]}"/>
        <ellipse cx="-10" cy="0" rx="8" ry="3.5" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
      <!-- Tiny hopeful sprout growing from the healed top seam -->
      <path d="M 400 170 L 400 122" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="380" cy="128" rx="18" ry="9" transform="rotate(-28 380 128)" fill="{pal["accent"]}"/>
      <ellipse cx="420" cy="122" rx="18" ry="9" transform="rotate(24 420 122)" fill="{pal["accent_soft"]}"/>
      {star4(290, 128, 11, pal["cream"])}
      {star4(520, 114, 9, pal["accent"])}
    ''')


def _s050_05(pal: dict) -> str:
    """Speed dating: guessing from glossy photos misses; asking a stranger who went nails bullseye."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Staring at portrait photos -> missed target -->
      <g transform="translate(88, 92)">
        <rect x="0" y="16" width="110" height="132" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="55" cy="64" r="22" fill="{pal["muted"]}" opacity="0.65"/>
        <path d="M 22 126 A 33 33 0 0 1 88 126 Z" fill="{pal["muted"]}" opacity="0.65"/>
        <rect x="128" y="34" width="96" height="114" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.65"/>
        <circle cx="176" cy="76" r="18" fill="{pal["muted"]}" opacity="0.5"/>
        <path d="M 150 128 A 26 26 0 0 1 202 128 Z" fill="{pal["muted"]}" opacity="0.5"/>
        <!-- Crossed misses -->
        <line x1="70" y1="196" x2="108" y2="234" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" opacity="0.72"/>
        <line x1="108" y1="196" x2="70" y2="234" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" opacity="0.72"/>
        <line x1="138" y1="198" x2="172" y2="232" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.6"/>
        <line x1="172" y1="198" x2="138" y2="232" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.6"/>
      </g>
      <!-- RIGHT: Listening to smiling neighbor's simple rating -> dead-center bullseye -->
      <g transform="translate(466, 98)">
        <!-- Neighbor silhouette with glowing rating ribbon -->
        <circle cx="52" cy="72" r="34" fill="{pal["cream"]}"/>
        <path d="M 14 176 A 38 38 0 0 1 90 176 Z" fill="{pal["cream"]}" opacity="0.88"/>
        <!-- Radiant speech badge with 3 stars -->
        <rect x="98" y="24" width="114" height="58" rx="18" fill="{pal["accent"]}"/>
        {star4(126, 53, 11, pal["cream"])}
        {star4(155, 53, 11, pal["cream"])}
        {star4(184, 53, 11, pal["cream"])}
        <!-- Curved glowing arrow straight to target center -->
        <path d="M 164 96 Q 198 148 164 198" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
        <polygon points="158,208 158,184 178,194" fill="{pal["accent"]}"/>
        <!-- Bullseye target -->
        {halo(152, 224, 54, pal["accent"], 0.4, 0.14)}
        <circle cx="152" cy="224" r="34" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="152" cy="224" r="18" fill="{pal["accent"]}"/>
        <circle cx="152" cy="224" r="6" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s050_06(pal: dict) -> str:
    """Reversible photo swap makes people unhappier; locked final choice glows warmly."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Two overlapping prints with endless swap arrows (dim & anxious) -->
      <g transform="translate(200, 208)" opacity="0.72">
        <rect x="-126" y="-82" width="112" height="146" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(-7 -70 -9)"/>
        <circle cx="-82" cy="-32" r="16" fill="{pal["muted"]}" opacity="0.45"/>
        <path d="M -112 36 L -74 -4 L -40 36 Z" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="14" y="-82" width="112" height="146" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" transform="rotate(7 70 -9)"/>
        <path d="M 30 34 L 74 -14 L 106 34 Z" fill="{pal["muted"]}" opacity="0.45"/>
        <!-- Circling swap arrows -->
        <path d="M -46 -110 Q 0 -142 46 -110" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 5" opacity="0.65"/>
        <polygon points="56,-104 38,-102 46,-120" fill="{pal["cream"]}" opacity="0.65"/>
        <path d="M 46 86 Q 0 118 -46 86" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 5" opacity="0.65"/>
        <polygon points="-56,80 -38,78 -46,96" fill="{pal["cream"]}" opacity="0.65"/>
      </g>
      <!-- RIGHT: Single cherished framed photo locked securely in golden light -->
      <g transform="translate(600, 200)">
        {halo(0, -12, 134, pal["accent"], 0.42, 0.16)}
        <rect x="-86" y="-110" width="172" height="204" rx="12" fill="{pal["cream"]}"/>
        <rect x="-68" y="-92" width="136" height="144" rx="6" fill="{pal["shadow"]}"/>
        <!-- Warm landscape inside photo -->
        <circle cx="28" cy="-48" r="18" fill="{pal["accent"]}"/>
        <path d="M -68 52 L -20 -12 L 24 34 L 46 10 L 68 52 Z" fill="{pal["accent_soft"]}"/>
        <!-- Solid padlock seal at bottom frame -->
        <g transform="translate(0, 96)">
          <path d="M -16 -6 L -16 -22 A 16 16 0 0 1 16 -22 L 16 -6" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
          <rect x="-26" y="-8" width="52" height="40" rx="8" fill="{pal["accent"]}"/>
          <circle cx="0" cy="10" r="6" fill="{pal["cream"]}"/>
          <rect x="-3" y="12" width="6" height="12" rx="2" fill="{pal["cream"]}"/>
        </g>
        {star4(-98, -94, 14, pal["accent"])}
        {star4(104, -76, 11, pal["cream"])}
      </g>
    ''')


def _s050_07(pal: dict) -> str:
    """Focusing illusion: huge spotlight illuminates only California sun, hiding traffic & bills."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Wide shadowed everyday reality on left & right -->
      <g opacity="0.34">
        <!-- Left: traffic jam cars -->
        <rect x="64" y="314" width="76" height="28" rx="8" fill="{pal["muted"]}"/>
        <rect x="80" y="298" width="44" height="20" rx="6" fill="{pal["muted"]}"/>
        <circle cx="82" cy="344" r="9" fill="{pal["shadow"]}"/>
        <circle cx="124" cy="344" r="9" fill="{pal["shadow"]}"/>
        <rect x="162" y="316" width="74" height="26" rx="8" fill="{pal["muted"]}"/>
        <rect x="176" y="300" width="42" height="20" rx="6" fill="{pal["muted"]}"/>
        <circle cx="180" cy="344" r="9" fill="{pal["shadow"]}"/>
        <circle cx="220" cy="344" r="9" fill="{pal["shadow"]}"/>
        <!-- Right: tall apartment rent tower + desk clock -->
        <rect x="572" y="142" width="118" height="224" rx="6" fill="{pal["muted"]}"/>
        <rect x="594" y="168" width="24" height="24" rx="3" fill="{pal["shadow"]}"/>
        <rect x="644" y="168" width="24" height="24" rx="3" fill="{pal["shadow"]}"/>
        <rect x="594" y="212" width="24" height="24" rx="3" fill="{pal["shadow"]}"/>
        <rect x="644" y="212" width="24" height="24" rx="3" fill="{pal["shadow"]}"/>
        <rect x="594" y="256" width="24" height="24" rx="3" fill="{pal["shadow"]}"/>
        <rect x="644" y="256" width="24" height="24" rx="3" fill="{pal["shadow"]}"/>
        <circle cx="728" cy="296" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="728" y1="296" x2="728" y2="280" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="728" y1="296" x2="740" y2="298" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Narrow dramatic overhead spotlight beam -->
      <polygon points="366,34 434,34 536,366 264,366" fill="{pal["accent"]}" opacity="0.16"/>
      <rect x="358" y="28" width="84" height="14" rx="6" fill="{pal["cream"]}"/>
      <!-- Bright California sun & palm inside spotlight -->
      {halo(400, 178, 86, pal["accent"], 0.45, 0.22)}
      <circle cx="400" cy="178" r="46" fill="{pal["accent"]}"/>
      <path d="M 380 366 Q 388 286 408 242" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 408 242 Q 354 228 338 262" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 408 242 Q 378 202 426 206" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 408 242 Q 456 226 468 258" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Tiny spotlight floor oval -->
      <ellipse cx="400" cy="366" rx="136" ry="12" fill="{pal["accent"]}" opacity="0.28"/>
    ''')


def _s050_08(pal: dict) -> str:
    """Same vacation memory fragments tinted golden by one friend, stormy by another."""
    return wrap_svg(f'''
      <!-- Central neutral loose memory filmstrip pieces -->
      <g transform="translate(400, 224)">
        <rect x="-56" y="-86" width="112" height="72" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -56 -26 L -18 -58 L 16 -36 L 56 -64 L 56 -14 L -56 -14 Z" fill="{pal["muted"]}" opacity="0.6"/>
        <rect x="-46" y="14" width="92" height="62" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" transform="rotate(6 0 45)"/>
        <circle cx="0" cy="44" r="14" fill="{pal["muted"]}" opacity="0.65"/>
        <!-- Perforation dots -->
        <rect x="-68" y="-128" width="136" height="256" rx="12" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.22"/>
      </g>
      <!-- Left friend pulling golden sunset & laughter -->
      <g transform="translate(154, 214)">
        {halo(0, -18, 92, pal["accent"], 0.4, 0.14)}
        <circle cx="0" cy="-18" r="54" fill="{pal["accent"]}"/>
        <circle cx="-18" cy="-30" r="5" fill="{pal["shadow"]}"/>
        <circle cx="18" cy="-30" r="5" fill="{pal["shadow"]}"/>
        <path d="M -22 -4 Q 0 22 22 -4" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M 68 -36 Q 124 -56 172 -32" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
        <path d="M 68 18 Q 128 36 176 26" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
        {star4(-54, -84, 13, pal["cream"])}
      </g>
      <!-- Right friend pulling raincloud & grey recollection -->
      <g transform="translate(646, 214)">
        <circle cx="0" cy="-18" r="54" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <circle cx="-18" cy="-28" r="5" fill="{pal["muted"]}"/>
        <circle cx="18" cy="-28" r="5" fill="{pal["muted"]}"/>
        <path d="M -22 10 Q 0 -10 22 10" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Rain streaks -->
        <line x1="-22" y1="54" x2="-30" y2="82" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="2" y1="54" x2="-6" y2="82" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="26" y1="54" x2="18" y2="82" stroke="{pal["soft"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M -68 -36 Q -124 -56 -172 -32" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
        <path d="M -68 18 Q -128 36 -176 26" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      </g>
    ''')


def _s050_09(pal: dict) -> str:
    """Ignoring a trusted friend's warning sign to step into an isolated 'I am unique' bubble."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Restaurant cloche/dome marked with warning X on far right -->
      <g transform="translate(632, 276)">
        <rect x="-66" y="42" width="132" height="12" rx="5" fill="{pal["muted"]}"/>
        <path d="M -56 42 A 56 56 0 0 1 56 42 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <circle cx="0" cy="-22" r="9" fill="{pal["muted"]}"/>
        <circle cx="0" cy="-94" r="28" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
        <line x1="-14" y1="-108" x2="14" y2="-80" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
        <line x1="14" y1="-108" x2="-14" y2="-80" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      </g>
      <!-- Friend on left holding up warning stop lantern/sign -->
      {figure(152, 166, pal["muted"], 0.88)}
      <line x1="208" y1="224" x2="296" y2="224" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <polygon points="292,208 268,224 292,240" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Footsteps curving away from danger ignored -->
      <g fill="{pal["muted"]}" opacity="0.45">
        <ellipse cx="236" cy="340" rx="10" ry="5" transform="rotate(-14 236 340)"/>
        <ellipse cx="272" cy="332" rx="10" ry="5" transform="rotate(-10 272 332)"/>
      </g>
      <!-- Lone figure marching inside isolated glowing uniqueness bubble toward dome -->
      <g transform="translate(416, 174)">
        {halo(0, 62, 114, pal["cream"], 0.42, 0.08)}
        <circle cx="0" cy="62" r="98" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="10 7"/>
        {figure(0, 0, pal["cream"], 0.86)}
        <!-- Crown / spark above head showing illusion of uniqueness -->
        {star4(0, -48, 16, pal["accent"])}
      </g>
      <path d="M 508 258 L 560 258" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 5"/>
      <polygon points="568,258 550,246 550,270" fill="{pal["accent"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 77: Crea il tuo secondo cervello (9 scenes)
# ---------------------------------------------------------------------------

def _s077_01(pal: dict) -> str:
    """Scattered medical notes/symptoms flowing from head into organized digital second brain."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: human profile silhouette overwhelmed by loose floating fragments -->
      <g transform="translate(182, 212)">
        <circle cx="0" cy="-24" r="64" fill="{pal["muted"]}" opacity="0.82"/>
        <path d="M -52 134 A 52 52 0 0 1 52 134 Z" fill="{pal["muted"]}" opacity="0.82"/>
        <!-- Tangled floating note dots inside & around head -->
        <rect x="-86" y="-92" width="28" height="20" rx="3" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2" transform="rotate(-14 -72 -82)"/>
        <rect x="44" y="-110" width="26" height="18" rx="3" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2" transform="rotate(18 57 -101)"/>
        <circle cx="-18" cy="-36" r="6" fill="{pal["accent"]}"/>
        <line x1="-18" y1="-22" x2="-18" y2="-46" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6"/>
        <line x1="-30" y1="-34" x2="-6" y2="-34" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6"/>
      </g>
      <!-- Dotted funnel streams carrying data rightward -->
      <path d="M 278 164 Q 350 152 436 168" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <path d="M 284 206 Q 356 206 436 212" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.7"/>
      <path d="M 278 248 Q 352 264 436 254" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <!-- Right: Structured glowing digital second brain grid cabinet -->
      <g transform="translate(454, 96)">
        {halo(130, 118, 128, pal["accent"], 0.35, 0.12)}
        <rect x="0" y="0" width="260" height="236" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Organized 3x3 note tiles with connecting glowing pattern line -->
        {"".join(
            f'<rect x="{26 + col * 74}" y="{28 + row * 66}" width="60" height="48" rx="8" fill="{pal["accent"] if (row, col) in [(0,0),(1,1),(2,2)] else pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.92"/>'
            for row in range(3) for col in range(3)
        )}
        <polyline points="56,52 130,118 204,184" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="56" cy="52" r="7" fill="{pal["cream"]}"/>
        <circle cx="130" cy="118" r="9" fill="{pal["cream"]}"/>
        <circle cx="204" cy="184" r="7" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s077_02(pal: dict) -> str:
    """Overwhelming unread bookmark stack vs 3 resonant highlighted cards."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Leaning unstable tower of unread saved articles -->
      <g transform="translate(200, 368)">
        {"".join(
            f'<rect x="{-88 + (i % 3) * 8 - (i % 2) * 5}" y="{-22 * (i + 1)}" width="166" height="18" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" transform="rotate({(i % 3 - 1) * 2} 0 {-22 * (i + 1)})"/>'
            for i in range(11)
        )}
        <!-- Dust / cobweb arcs -->
        <path d="M 64 -264 Q 94 -244 84 -212" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
        <path d="M -92 -232 Q -114 -208 -102 -176" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      </g>
      <!-- RIGHT: Minimal tray with just 3 radiant resonant note cards -->
      <g transform="translate(600, 224)">
        {halo(0, -18, 134, pal["accent"], 0.4, 0.14)}
        <!-- Three fanned crisp resonant cards -->
        <rect x="-112" y="-74" width="96" height="134" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" transform="rotate(-12 -64 -7)"/>
        <rect x="16" y="-74" width="96" height="134" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" transform="rotate(12 64 -7)"/>
        <rect x="-54" y="-92" width="108" height="154" rx="12" fill="{pal["cream"]}"/>
        <rect x="-34" y="-58" width="68" height="12" rx="4" fill="{pal["accent"]}"/>
        <rect x="-34" y="-32" width="68" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        <rect x="-34" y="-12" width="52" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        <circle cx="0" cy="28" r="14" fill="{pal["accent"]}"/>
        {star4(0, 28, 8, pal["cream"])}
        <!-- Clean minimal wooden tray base -->
        <rect x="-126" y="102" width="252" height="18" rx="8" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s077_03(pal: dict) -> str:
    """Rigid topic library shelves with frantic loops vs active project folder hub."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Static library grid shelves with tangled dashed search path -->
      <g transform="translate(80, 96)">
        <rect x="0" y="0" width="244" height="238" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="0" y1="80" x2="244" y2="80" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="0" y1="160" x2="244" y2="160" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="122" y1="0" x2="122" y2="238" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.6"/>
        <!-- Small static books -->
        <rect x="18" y="34" width="22" height="46" rx="2" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="46" y="24" width="22" height="56" rx="2" fill="{pal["muted"]}" opacity="0.35"/>
        <rect x="148" y="114" width="24" height="46" rx="2" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="28" y="192" width="24" height="46" rx="2" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="184" y="182" width="24" height="56" rx="2" fill="{pal["muted"]}" opacity="0.4"/>
        <!-- Tangled frantic search path jumping across rooms -->
        <polyline points="30,44 196,42 158,128 42,208 194,200" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 5" opacity="0.72"/>
      </g>
      <!-- RIGHT: Active project folder hub drawing relevant cards right into focus -->
      <g transform="translate(466, 108)">
        {halo(134, 118, 128, pal["accent"], 0.35, 0.14)}
        <!-- Three converging action cards pulling into central folder -->
        <rect x="22" y="-12" width="76" height="52" rx="6" fill="{pal["cream"]}" transform="rotate(-14 60 14)"/>
        <rect x="172" y="-16" width="76" height="52" rx="6" fill="{pal["accent_soft"]}" transform="rotate(14 210 10)"/>
        <line x1="68" y1="44" x2="112" y2="96" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <line x1="196" y1="42" x2="156" y2="96" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
        <!-- Front glowing active project folder -->
        <path d="M 16 102 L 96 102 L 116 122 L 252 122 L 252 232 L 16 232 Z" fill="{pal["accent"]}"/>
        <rect x="34" y="138" width="198" height="76" rx="8" fill="{pal["shadow"]}" fill-opacity="0.28"/>
        <polygon points="122,158 164,176 122,194" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s077_04(pal: dict) -> str:
    """Progressive summarization: 3 diagonal distilled layers shrinking to one golden essence."""
    return wrap_svg(f'''
      <!-- Layer 1 (back): dense full map terrain sheet -->
      <g transform="translate(106, 84)" opacity="0.58">
        <rect x="0" y="0" width="290" height="226" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<line x1="28" y1="{34 + i * 24}" x2="{250 - (i % 3) * 28}" y2="{34 + i * 24}" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>' for i in range(7))}
      </g>
      <!-- Layer 2 (middle): bold selected highlights -->
      <g transform="translate(262, 118)" opacity="0.86">
        <rect x="0" y="0" width="286" height="224" rx="12" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="30" y="42" width="194" height="14" rx="5" fill="{pal["cream"]}" opacity="0.35"/>
        <rect x="30" y="80" width="224" height="18" rx="6" fill="{pal["accent_soft"]}"/>
        <rect x="30" y="122" width="166" height="14" rx="5" fill="{pal["cream"]}" opacity="0.35"/>
        <rect x="30" y="162" width="208" height="18" rx="6" fill="{pal["accent_soft"]}"/>
      </g>
      <!-- Layer 3 (front): single radiant distilled essence gem -->
      <g transform="translate(454, 162)">
        {halo(130, 96, 98, pal["accent"], 0.45, 0.16)}
        <rect x="0" y="0" width="248" height="196" rx="14" fill="{pal["cream"]}"/>
        <rect x="28" y="46" width="142" height="14" rx="5" fill="{pal["shadow"]}" opacity="0.22"/>
        <rect x="28" y="82" width="192" height="26" rx="8" fill="{pal["accent"]}"/>
        <rect x="28" y="130" width="112" height="14" rx="5" fill="{pal["shadow"]}" opacity="0.22"/>
        {star4(204, 44, 14, pal["accent"])}
      </g>
      <!-- Cascading chevron connectors -->
      <polygon points="412,118 430,130 412,142" fill="{pal["accent"]}"/>
      <polygon points="562,146 580,158 562,170" fill="{pal["accent"]}"/>
    ''')


def _s077_05(pal: dict) -> str:
    """Closed spinning folder loop vs notes flowing outward into a finished glowing presentation."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Endless circular gear loop keeping notes trapped inside -->
      <g transform="translate(200, 212)" opacity="0.72">
        <circle cx="0" cy="0" r="112" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="12 10"/>
        <polygon points="104,-28 118,2 88,-2" fill="{pal["muted"]}"/>
        <polygon points="-104,28 -118,-2 -88,2" fill="{pal["muted"]}"/>
        {gear(0, 0, 56, 40, 8, pal["shadow"], pal["bg_mid"], pal["muted"])}
        <rect x="-26" y="-14" width="52" height="32" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Open portal shooting simple notes straight into finished radiating article -->
      <g transform="translate(466, 108)">
        {halo(166, 114, 126, pal["accent"], 0.42, 0.16)}
        <!-- Small input brick entering from left -->
        <rect x="-26" y="96" width="54" height="34" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
        <line x1="34" y1="113" x2="66" y2="113" stroke="{pal["accent"]}" stroke-width="5"/>
        <polygon points="74,113 56,101 56,125" fill="{pal["accent"]}"/>
        <!-- Standing finished glowing presentation board -->
        <rect x="82" y="12" width="168" height="206" rx="12" fill="{pal["cream"]}"/>
        <rect x="106" y="38" width="120" height="62" rx="6" fill="{pal["accent"]}"/>
        <polygon points="154,54 186,69 154,84" fill="{pal["cream"]}"/>
        <rect x="106" y="120" width="120" height="10" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        <rect x="106" y="144" width="98" height="10" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        <rect x="106" y="168" width="114" height="10" rx="4" fill="{pal["shadow"]}" opacity="0.5"/>
        {star4(236, 16, 15, pal["accent"])}
      </g>
    ''')


def _s077_06(pal: dict) -> str:
    """Mise en place: neat pre-cut reusable ingredient bowls feeding into a finished warm dish."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Wide minimalist wooden cutting board / prep station -->
      <rect x="74" y="116" width="386" height="224" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- 4 crisp symmetrical prep bowls (intermediate packets) -->
      <g>
        <circle cx="164" cy="184" r="44" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <polygon points="146,196 164,160 182,196" fill="{pal["accent"]}"/>
        <circle cx="298" cy="184" r="44" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="278" y="164" width="40" height="40" rx="6" fill="{pal["accent_soft"]}"/>
        <circle cx="164" cy="284" r="44" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="164" cy="284" r="18" fill="{pal["cream"]}"/>
        <circle cx="298" cy="284" r="44" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="276" y="274" width="44" height="10" rx="4" fill="{pal["accent"]}"/>
        <rect x="276" y="290" width="32" height="8" rx="4" fill="{pal["cream"]}" opacity="0.7"/>
      </g>
      <!-- Dotted flowing arrows assembling right -->
      <path d="M 358 184 Q 446 184 494 222" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <path d="M 358 284 Q 446 284 494 246" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <!-- Finished steaming pot/plate on right -->
      <g transform="translate(612, 242)">
        {halo(0, -10, 108, pal["accent"], 0.4, 0.14)}
        <path d="M -84 12 L 84 12 L 72 86 Q 68 98 52 98 L -52 98 Q -68 98 -72 86 Z" fill="{pal["cream"]}"/>
        <rect x="-94" y="0" width="188" height="14" rx="6" fill="{pal["accent"]}"/>
        <rect x="-20" y="-16" width="40" height="16" rx="5" fill="{pal["accent"]}"/>
        <!-- Warm curling steam -->
        <path d="M -36 -38 Q -48 -68 -32 -92" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 0 -46 Q -12 -78 4 -106" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.75"/>
        <path d="M 36 -38 Q 24 -68 40 -92" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def _s077_07(pal: dict) -> str:
    """Feynman's twelve favorite open questions catching sparks from a new incoming book."""
    nodes = []
    lit = {1, 5, 10}
    idx = 0
    for r in range(3):
        for c in range(4):
            cx = 314 + c * 116
            cy = 122 + r * 102
            is_lit = idx in lit
            nodes.append((cx, cy, is_lit))
            idx += 1
    beams = "".join(
        f'<line x1="154" y1="224" x2="{cx}" y2="{cy}" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="8 6" opacity="0.82"/>'
        for cx, cy, is_lit in nodes if is_lit
    )
    circles = []
    for cx, cy, is_lit in nodes:
        if is_lit:
            circles.append(
                f'{halo(cx, cy, 42, pal["accent"], 0.45, 0.16)}'
                f'<circle cx="{cx}" cy="{cy}" r="26" fill="{pal["accent"]}"/>'
                f'<circle cx="{cx}" cy="{cy}" r="8" fill="{pal["cream"]}"/>'
            )
        else:
            circles.append(
                f'<circle cx="{cx}" cy="{cy}" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.72"/>'
                f'<circle cx="{cx}" cy="{cy}" r="5" fill="{pal["muted"]}"/>'
            )
    return wrap_svg(f'''
      <!-- Faint outer grid framing -->
      <rect x="256" y="64" width="464" height="320" rx="20" fill="{pal["shadow"]}" fill-opacity="0.34" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.28"/>
      {beams}
      {"".join(circles)}
      <!-- Incoming glowing open book spark on left -->
      <g transform="translate(118, 224)">
        {halo(0, 0, 74, pal["cream"], 0.35, 0.12)}
        <path d="M -48 -32 Q -24 -44 0 -30 L 0 42 Q -24 28 -48 40 Z" fill="{pal["cream"]}"/>
        <path d="M 48 -32 Q 24 -44 0 -30 L 0 42 Q 24 28 48 40 Z" fill="{pal["accent_soft"]}"/>
        {star4(0, -64, 14, pal["accent"])}
      </g>
    ''')


def _s077_08(pal: dict) -> str:
    """Hemingway's bridge: stopping mid-sentence leaves a glowing span ready for tomorrow."""
    return wrap_svg(f'''
      <!-- Two day cliffs separated by gap -->
      <path d="M 0 276 L 268 276 L 268 450 L 0 450 Z" fill="{pal["shadow"]}"/>
      <path d="M 532 276 L 800 276 L 800 450 L 532 450 Z" fill="{pal["shadow"]}"/>
      <line x1="0" y1="276" x2="268" y2="276" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      <line x1="532" y1="276" x2="800" y2="276" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5"/>
      <!-- Warm desk lamp on Left (Day 1) -->
      <g transform="translate(132, 276)">
        <rect x="-32" y="-12" width="64" height="12" rx="4" fill="{pal["cream"]}"/>
        <line x1="0" y1="-12" x2="-24" y2="-92" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="-24" y1="-92" x2="34" y2="-122" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="16,-116 58,-132 68,-94 28,-88" fill="{pal["accent"]}"/>
        <polygon points="28,-88 68,-94 128,0 -8,0" fill="{pal["accent"]}" opacity="0.14"/>
      </g>
      <!-- Luminous arched Hemingway bridge spanning the canyon -->
      <path d="M 248 268 Q 400 132 552 268" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 248 268 Q 400 164 552 268" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.7"/>
      <!-- Fountain pen nib waiting cleanly on Right (Day 2) -->
      <g transform="translate(652, 232) rotate(-28)">
        {halo(0, 0, 56, pal["accent"], 0.4, 0.14)}
        <polygon points="-46,0 16,-18 28,0 16,18" fill="{pal["cream"]}"/>
        <rect x="24" y="-16" width="76" height="32" rx="6" fill="{pal["accent"]}"/>
        <circle cx="-4" cy="0" r="5" fill="{pal["shadow"]}"/>
      </g>
      <!-- Rising sun orb over Day 2 -->
      {halo(644, 108, 48, pal["accent_soft"], 0.35, 0.16)}
      <circle cx="644" cy="108" r="24" fill="{pal["cream"]}"/>
    ''')


def _s077_09(pal: dict) -> str:
    """Diverge widely first (collect), then converge tightly (distill/select)."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Wide fanning diverge cone on left -->
      <polygon points="96,216 382,78 382,354" fill="{pal["accent"]}" opacity="0.14"/>
      <line x1="96" y1="216" x2="382" y2="78" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="96" y1="216" x2="382" y2="354" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Floating wild ideas expanding freely inside left cone -->
      <circle cx="212" cy="186" r="14" fill="{pal["cream"]}"/>
      <circle cx="268" cy="242" r="12" fill="{pal["accent_soft"]}"/>
      <circle cx="282" cy="144" r="16" fill="{pal["accent"]}"/>
      <rect x="314" y="198" width="28" height="28" rx="6" fill="{pal["cream"]}" opacity="0.82" transform="rotate(18 328 212)"/>
      <circle cx="332" cy="296" r="15" fill="{pal["accent_soft"]}"/>
      {star4(212, 248, 12, pal["accent"])}
      <!-- Center vertical pause/filter line -->
      <line x1="400" y1="54" x2="400" y2="378" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 8"/>
      <!-- Narrowing converge cone on right -->
      <polygon points="418,78 704,216 418,354" fill="{pal["accent_soft"]}" opacity="0.12"/>
      <line x1="418" y1="78" x2="704" y2="216" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="418" y1="354" x2="704" y2="216" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Inner converging guidelines -->
      <line x1="418" y1="154" x2="646" y2="216" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.4"/>
      <line x1="418" y1="278" x2="646" y2="216" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.4"/>
      <!-- Polished radiant gem emerging at right vertex -->
      {halo(704, 216, 48, pal["accent"], 0.45, 0.2)}
      <polygon points="704,186 734,216 704,246 674,216" fill="{pal["accent"]}"/>
      <polygon points="704,198 722,216 704,234 686,216" fill="{pal["cream"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 120: Come risolvere i problemi di matematica (7 scenes)
# ---------------------------------------------------------------------------

def _s120_01(pal: dict) -> str:
    """Polya's four phases: Understand, Plan, Execute, Review ascending step by step."""
    steps = [
        (134, 286, pal["muted"]),
        (312, 232, pal["accent_soft"]),
        (490, 178, pal["cream"]),
        (668, 124, pal["accent"]),
    ]
    blocks = []
    for cx, y_top, col in steps:
        blocks.append(
            f'<rect x="{cx - 72}" y="{y_top}" width="144" height="{378 - y_top}" rx="12" fill="{pal["shadow"]}" stroke="{col}" stroke-width="3.5"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {"".join(blocks)}
      <!-- Phase 1 icon: Magnifying glass -->
      <circle cx="126" cy="318" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="139" y1="331" x2="156" y2="348" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Phase 2 icon: Blueprint route node map -->
      <polyline points="282,292 312,262 342,276" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="282" cy="292" r="6" fill="{pal["accent"]}"/>
      <circle cx="342" cy="276" r="6" fill="{pal["accent"]}"/>
      <!-- Phase 3 icon: Turning gear -->
      {gear(490, 236, 30, 22, 8, pal["accent_soft"], pal["shadow"], pal["cream"])}
      <!-- Phase 4 icon: Glowing review loop + check -->
      {halo(668, 186, 48, pal["accent"], 0.45, 0.16)}
      {checkmark(668, 186, 24, pal["accent"], pal["cream"])}
      <!-- Connecting upward flow arcs -->
      <path d="M 192 262 Q 222 232 252 246" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <path d="M 370 208 Q 400 178 430 192" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <path d="M 548 154 Q 578 124 608 138" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
    ''')


def _s120_02(pal: dict) -> str:
    """Rushing into tangled wrong calculations vs drawing a clean geometric diagram."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Frantic tangled calculation loop hitting X -->
      <g transform="translate(200, 212)" opacity="0.7">
        <path d="M -98 22 C -112 -74 28 -108 18 -14 C 8 68 -74 78 -36 16 C -2 -32 82 -64 96 42"
              fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="96" cy="54" r="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <line x1="86" y1="44" x2="106" y2="64" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="106" y1="44" x2="86" y2="64" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Crisp drafting blueprint isolating the unknown -->
      <g transform="translate(600, 212)">
        <rect x="-132" y="-128" width="264" height="256" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <polygon points="-78,76 86,76 -12,-76" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
        <line x1="-12" y1="-76" x2="-12" y2="76" stroke="{pal["accent_soft"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
        <rect x="-12" y="60" width="16" height="16" fill="none" stroke="{pal["cream"]}" stroke-width="2"/>
        <!-- Glowing unknown circle vertex -->
        {halo(-12, -76, 36, pal["accent"], 0.45, 0.2)}
        <circle cx="-12" cy="-76" r="12" fill="{pal["accent"]}"/>
        <!-- Known datum dots -->
        <circle cx="-78" cy="76" r="8" fill="{pal["cream"]}"/>
        <circle cx="86" cy="76" r="8" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s120_03(pal: dict) -> str:
    """Matching a familiar solved shape pattern across a glowing bridge to solve a new problem."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: Previously solved problem shape -->
      <g transform="translate(214, 212)">
        <rect x="-122" y="-116" width="244" height="232" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="-58,56 -22,-54 68,-18 32,68" fill="{pal["muted"]}" opacity="0.45" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <!-- Core highlighted matching diagonal -->
        <line x1="-22" y1="-54" x2="32" y2="68" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        {checkmark(76, -72, 22, pal["accent"], pal["cream"])}
      </g>
      <!-- Glowing similarity bridge arc -->
      <path d="M 336 168 Q 400 108 464 168" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 6"/>
      <polygon points="472,174 452,170 462,154" fill="{pal["accent"]}"/>
      <!-- RIGHT: Larger rotated new problem lighting up with same core diagonal -->
      <g transform="translate(586, 212)">
        {halo(0, 0, 136, pal["accent"], 0.35, 0.12)}
        <rect x="-128" y="-120" width="256" height="240" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <g transform="rotate(24) scale(1.16)">
          <polygon points="-58,56 -22,-54 68,-18 32,68" fill="{pal["accent_soft"]}" fill-opacity="0.32" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
          <line x1="-22" y1="-54" x2="32" y2="68" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        </g>
        {star4(82, -76, 14, pal["accent"])}
      </g>
    ''')


def _s120_04(pal: dict) -> str:
    """Working backward from the radiant goal flag via stepping stones back to known data."""
    stones = [(644, 152), (518, 222), (392, 184), (268, 266), (144, 294)]
    path_d = "M 644 152 Q 582 192 518 222 T 392 184 T 268 266 T 144 294"
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Smooth backward dashed trajectory -->
      <path d="{path_d}" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 8"/>
      <!-- Directional backward arrowheads between stones -->
      <polygon points="572,194 590,178 594,198" fill="{pal["accent"]}"/>
      <polygon points="444,198 462,188 460,210" fill="{pal["accent"]}"/>
      <polygon points="322,232 340,214 344,234" fill="{pal["accent"]}"/>
      <polygon points="198,284 218,270 218,292" fill="{pal["accent"]}"/>
      <!-- Radiant goal star on Right -->
      {halo(644, 152, 62, pal["accent"], 0.48, 0.2)}
      <line x1="644" y1="152" x2="644" y2="278" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="644,108 708,130 644,152" fill="{pal["accent"]}"/>
      <!-- Stepping stone nodes -->
      {"".join(
          f'<circle cx="{x}" cy="{y}" r="{18 if i == 0 else (20 if i == 4 else 14)}" fill="{pal["cream"] if i == 4 else pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>'
          for i, (x, y) in enumerate(stones)
      )}
      <!-- Starting known data dots cluster on Left -->
      <circle cx="96" cy="286" r="8" fill="{pal["cream"]}"/>
      <circle cx="114" cy="316" r="7" fill="{pal["accent_soft"]}"/>
    ''')


def _s120_05(pal: dict) -> str:
    """Solving a tiny simple version inside a lens to unlock a giant intimidating maze."""
    return wrap_svg(f'''
      <!-- Giant intimidating background complex polygon maze -->
      <g opacity="0.28">
        <rect x="92" y="58" width="616" height="334" rx="18" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        {"".join(f'<line x1="{154 + i * 76}" y1="58" x2="{154 + i * 76}" y2="392" stroke="{pal["muted"]}" stroke-width="2"/>' for i in range(7))}
        {"".join(f'<line x1="92" y1="{114 + j * 56}" x2="708" y2="{114 + j * 56}" stroke="{pal["muted"]}" stroke-width="2"/>' for j in range(5))}
      </g>
      <!-- Bright focused magnifying window isolating simple 2x2 case -->
      {halo(400, 224, 152, pal["accent"], 0.45, 0.14)}
      <circle cx="400" cy="224" r="118" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="8"/>
      <line x1="484" y1="308" x2="556" y2="380" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <!-- Clean simple 2x2 grid inside lens with direct golden solution -->
      <rect x="334" y="158" width="132" height="132" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="400" y1="158" x2="400" y2="290" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="334" y1="224" x2="466" y2="224" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Direct luminous golden route -->
      <polyline points="354,270 400,224 446,178" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="354" cy="270" r="10" fill="{pal["cream"]}"/>
      <circle cx="446" cy="178" r="12" fill="{pal["accent"]}"/>
      {star4(446, 178, 18, pal["cream"])}
    ''')


def _s120_06(pal: dict) -> str:
    """Verifying each step: interlocking bridge tiles stamped one by one with checkmarks."""
    tiles = [(128, 258), (264, 232), (400, 206), (536, 232), (672, 258)]
    parts = []
    for i, (cx, cy) in enumerate(tiles):
        is_c = i == 2
        parts.append(
            f'<rect x="{cx - 56}" y="{cy - 34}" width="112" height="68" rx="12" '
            f'fill="{pal["accent"] if is_c else pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="{4 if is_c else 3}"/>'
            f'{checkmark(cx, cy, 20, pal["cream"] if is_c else pal["accent"], pal["accent"] if is_c else pal["cream"])}'
        )
    return wrap_svg(f'''
      <!-- Deep chasm below -->
      <path d="M 0 366 L 136 312 L 244 450 L 556 450 L 664 312 L 800 366 L 800 450 L 0 450 Z" fill="{pal["shadow"]}" opacity="0.65"/>
      <!-- Inspection glow overhead on center keystone -->
      <polygon points="348,34 452,34 486,204 314,204" fill="{pal["accent"]}" opacity="0.13"/>
      {halo(400, 206, 86, pal["accent"], 0.42, 0.14)}
      <!-- Interlocking connecting bars -->
      <line x1="128" y1="258" x2="400" y2="206" stroke="{pal["cream"]}" stroke-width="5"/>
      <line x1="400" y1="206" x2="672" y2="258" stroke="{pal["cream"]}" stroke-width="5"/>
      {"".join(parts)}
    ''')


def _s120_07(pal: dict) -> str:
    """Looking back from the completed summit arch to discover cleaner shortcut paths below."""
    return wrap_svg(f'''
      <!-- Layered valley landscape -->
      <path d="M 0 338 Q 200 264 400 318 T 800 296 L 800 450 L 0 450 Z" fill="{pal["shadow"]}" opacity="0.58"/>
      <path d="M 0 378 Q 260 328 520 388 T 800 356 L 800 450 L 0 450 Z" fill="{pal["bg_dark"]}" opacity="0.72"/>
      <!-- Winding original long path climbing from left -->
      <path d="M 96 364 C 156 266 232 332 318 258 C 402 184 488 228 576 168"
            fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-dasharray="6 7"/>
      <!-- Newly discovered luminous shortcut arc seen from above -->
      <path d="M 96 364 Q 312 186 576 168"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Summit cliff & figure looking calmly backward -->
      <path d="M 526 450 L 568 182 L 734 182 L 776 450 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {halo(646, 126, 76, pal["accent"], 0.4, 0.16)}
      {figure(646, 86, pal["cream"], 0.72)}
      <!-- Glowing sightline cone looking back across valley -->
      <polygon points="628,96 144,296 226,374" fill="{pal["accent"]}" opacity="0.1"/>
      <circle cx="96" cy="364" r="10" fill="{pal["cream"]}"/>
      {star4(576, 168, 12, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# Book 140: Le consolazioni della filosofia (7 scenes)
# ---------------------------------------------------------------------------

def _s140_01(pal: dict) -> str:
    """Socrates standing calm as one radiant column opposite a semicircle crowd of 500."""
    dots = []
    for r_i, rad in enumerate([110, 152, 194, 236]):
        count = 6 + r_i * 2
        for k in range(count):
            ang = math.radians(-62 + (124 * k / max(1, count - 1)))
            cx = 492 + rad * math.cos(ang)
            cy = 224 + rad * math.sin(ang) * 0.85
            if cx < 756 and 46 < cy < 396:
                dots.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{10 - r_i * 0.6:.1f}" fill="{pal["muted"]}" opacity="{0.82 - r_i * 0.14:.2f}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Curved amphitheater seating rings behind majority -->
      <path d="M 556 76 A 188 188 0 0 1 556 372" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.32"/>
      <path d="M 594 52 A 226 226 0 0 1 594 396" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.22"/>
      {"".join(dots)}
      <!-- Lone luminous Greek column & Socrates figure standing firm -->
      <g transform="translate(208, 224)">
        {halo(0, -18, 124, pal["accent"], 0.45, 0.18)}
        <rect x="-56" y="132" width="112" height="20" rx="4" fill="{pal["cream"]}"/>
        <rect x="-44" y="-88" width="88" height="220" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <line x1="-22" y1="-84" x2="-22" y2="128" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
        <line x1="0" y1="-84" x2="0" y2="128" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
        <line x1="22" y1="-84" x2="22" y2="128" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
        <rect x="-60" y="-108" width="120" height="22" rx="6" fill="{pal["accent"]}"/>
        {star4(0, -142, 18, pal["accent"])}
      </g>
    ''')


def _s140_02(pal: dict) -> str:
    """Epicurus' balance: frugal essentials (friends, freedom, thought) outweigh gold stack."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Minimalist classical balance scale -->
      <rect x="392" y="128" width="16" height="236" rx="6" fill="{pal["cream"]}"/>
      <rect x="328" y="358" width="144" height="18" rx="6" fill="{pal["cream"]}"/>
      <circle cx="400" cy="128" r="14" fill="{pal["accent"]}"/>
      <!-- Tilted beam: heavier true wealth on RIGHT -->
      <g transform="rotate(6 400 128)">
        <line x1="176" y1="128" x2="624" y2="128" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      </g>
      <!-- Left pan (higher, lighter): coin stack -->
      <g transform="translate(178, 108)">
        <line x1="0" y1="0" x2="-58" y2="112" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="0" y1="0" x2="58" y2="112" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <path d="M -68 112 A 68 24 0 0 0 68 112 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="-28" y="88" width="56" height="16" rx="4" fill="{pal["muted"]}"/>
        <rect x="-28" y="68" width="56" height="16" rx="4" fill="{pal["muted"]}" opacity="0.8"/>
        <rect x="-28" y="48" width="56" height="16" rx="4" fill="{pal["muted"]}" opacity="0.65"/>
      </g>
      <!-- Right pan (lower, radiant): Friends + Freedom bird + Thought crescent -->
      <g transform="translate(622, 150)">
        {halo(0, 82, 104, pal["accent"], 0.4, 0.14)}
        <line x1="0" y1="0" x2="-66" y2="116" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="0" y1="0" x2="66" y2="116" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M -78 116 A 78 26 0 0 0 78 116 Z" fill="{pal["accent"]}"/>
        <!-- Two tiny linked friends -->
        <circle cx="-36" cy="72" r="10" fill="{pal["cream"]}"/>
        <circle cx="-12" cy="72" r="10" fill="{pal["cream"]}"/>
        <path d="M -46 106 A 12 12 0 0 1 -24 106" fill="{pal["cream"]}"/>
        <path d="M -22 106 A 12 12 0 0 1 0 106" fill="{pal["cream"]}"/>
        <!-- Flying freedom bird wing V -->
        <path d="M 10 42 Q 26 26 38 42 Q 50 26 64 42" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Calm contemplation moon/circle -->
        <circle cx="34" cy="84" r="16" fill="{pal["cream"]}"/>
        <circle cx="42" cy="78" r="12" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s140_03(pal: dict) -> str:
    """Seneca: shattered unexpected lightning expectations vs calm concentric Stoic flame."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Jagged lightning striking expectation box -->
      <g transform="translate(200, 212)" opacity="0.78">
        <polygon points="18,-126 -38,-14 6,-14 -24,84 48,-36 4,-36" fill="{pal["accent"]}"/>
        <rect x="-78" y="88" width="156" height="44" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-28" y1="88" x2="-8" y2="132" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="22" y1="88" x2="4" y2="132" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: Calm Stoic courtyard arch & steady candle flame -->
      <g transform="translate(600, 232)">
        <path d="M -112 144 L -112 -22 A 112 112 0 0 1 112 -22 L 112 144" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.45"/>
        <circle cx="0" cy="-16" r="88" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.28"/>
        <circle cx="0" cy="-16" r="62" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.48"/>
        {halo(0, -16, 46, pal["accent"], 0.5, 0.22)}
        <!-- Candle pillar & serene flame -->
        <rect x="-18" y="18" width="36" height="96" rx="6" fill="{pal["cream"]}"/>
        <path d="M 0 -52 C 18 -24 20 6 0 12 C -20 6 -18 -24 0 -52 Z" fill="{pal["accent"]}"/>
        <ellipse cx="0" cy="0" rx="6" ry="12" fill="{pal["cream"]}"/>
        <rect x="-36" y="114" width="72" height="14" rx="5" fill="{pal["accent_soft"]}"/>
      </g>
    ''')


def _s140_04(pal: dict) -> str:
    """Montaigne: grand pedestal bust humanized by honest everyday journal & simple teacup."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Grand marble bust silhouette gently resting on left -->
      <g transform="translate(216, 224)">
        <rect x="-66" y="96" width="132" height="56" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="0" cy="-58" r="46" fill="{pal["cream"]}" opacity="0.9"/>
        <path d="M -64 96 C -64 12 -32 -8 0 -8 C 32 -8 64 12 64 96 Z" fill="{pal["cream"]}" opacity="0.82"/>
        <!-- Gentle warm heart & belly humanness dot -->
        <circle cx="0" cy="48" r="14" fill="{pal["accent"]}"/>
      </g>
      <!-- Open honest diary notebook on right with simple everyday icons -->
      <g transform="translate(534, 212)">
        {halo(0, 0, 146, pal["accent"], 0.3, 0.1)}
        <rect x="-148" y="-114" width="296" height="228" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <line x1="0" y1="-108" x2="0" y2="108" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
        <!-- Left page: gentle heartbeat/digestion wave & apple -->
        <circle cx="-74" cy="-42" r="22" fill="{pal["accent"]}"/>
        <path d="M -74 -64 Q -62 -80 -50 -70" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4" stroke-linecap="round"/>
        <polyline points="-118,38 -94,38 -82,12 -66,64 -52,38 -28,38" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Right page: steaming teacup + feather quill -->
        <path d="M 38 14 L 106 14 L 98 64 Q 94 74 80 74 L 64 74 Q 50 74 46 64 Z" fill="{pal["cream"]}"/>
        <path d="M 104 24 Q 124 24 124 40 Q 124 54 102 54" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <path d="M 64 -48 Q 92 -76 116 -82 Q 100 -42 64 -26 Z" fill="{pal["accent_soft"]}"/>
      </g>
    ''')


def _s140_05(pal: dict) -> str:
    """Schopenhauer: calm solitary figure beside two curled poodles under quiet window night."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Tall quiet night window casting calm diagonal moonlight -->
      <rect x="488" y="64" width="186" height="232" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="581" y1="64" x2="581" y2="296" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
      <line x1="488" y1="180" x2="674" y2="180" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>
      <circle cx="626" cy="118" r="24" fill="{pal["cream"]}" opacity="0.88"/>
      <polygon points="488,296 674,296 588,368 358,368" fill="{pal["cream"]}" opacity="0.08"/>
      <!-- Solitary calm thinker silhouette seated on bench -->
      {figure(236, 174, pal["cream"], 0.88)}
      <!-- Glowing intact heart floating serenely above crack mending -->
      {halo(352, 134, 62, pal["accent"], 0.42, 0.16)}
      <path d="M 352 162 C 316 138 312 108 334 102 C 344 99 350 106 352 112 C 354 106 360 99 370 102 C 392 108 388 138 352 162 Z" fill="{pal["accent"]}"/>
      <!-- Two minimalist curled poodle companions resting peacefully -->
      <g transform="translate(362, 344)">
        <ellipse cx="0" cy="0" rx="34" ry="20" fill="{pal["accent_soft"]}"/>
        <circle cx="-24" cy="-16" r="14" fill="{pal["accent_soft"]}"/>
        <circle cx="-36" cy="-18" r="8" fill="{pal["cream"]}"/>
        <circle cx="28" cy="-8" r="9" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(462, 348) scale(0.84)">
        <ellipse cx="0" cy="0" rx="34" ry="20" fill="{pal["cream"]}"/>
        <circle cx="-24" cy="-16" r="14" fill="{pal["cream"]}"/>
        <circle cx="-36" cy="-18" r="8" fill="{pal["accent"]}"/>
        <circle cx="28" cy="-8" r="9" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s140_06(pal: dict) -> str:
    """Nietzsche in Sils Maria: thorny roots feeding a radiant alpine bloom atop sharp peaks."""
    return wrap_svg(f'''
      <!-- Radiant dawn sun behind jagged alpine range -->
      {halo(512, 114, 96, pal["accent"], 0.42, 0.18)}
      <circle cx="512" cy="114" r="46" fill="{pal["accent"]}"/>
      <!-- Far mountain peaks -->
      <polygon points="44,398 228,158 382,398" fill="{pal["shadow"]}" opacity="0.72"/>
      <polygon points="246,398 486,126 756,398" fill="{pal["bg_dark"]}"/>
      <polygon points="486,126 426,216 486,192 544,226" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Winding trail climbing toward crest -->
      <path d="M 144 402 C 254 326 322 356 382 288 C 436 226 456 178 486 126"
            fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="9 7"/>
      <!-- Foreground dark thorny roots anchoring directly into bright alpine bloom -->
      <g transform="translate(226, 304)">
        <path d="M 0 0 C -36 36 -74 34 -98 76" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M 0 0 C 32 34 68 42 96 76" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="-44,32 -54,18 -36,24" fill="{pal["muted"]}"/>
        <polygon points="40,30 56,22 44,40" fill="{pal["muted"]}"/>
        <line x1="0" y1="0" x2="0" y2="-76" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        {halo(0, -86, 42, pal["accent"], 0.45, 0.2)}
        <circle cx="0" cy="-86" r="20" fill="{pal["accent"]}"/>
        {star4(0, -86, 12, pal["cream"])}
      </g>
    ''')


def _s140_07(pal: dict) -> str:
    """Philosophy as practical everyday toolbox displaying 6 radiant instruments."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Open horizontal craftsman's toolbox -->
      <g transform="translate(132, 128)">
        {halo(268, 122, 186, pal["accent"], 0.25, 0.08)}
        <rect x="0" y="96" width="536" height="148" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Raised lid holding 3 glowing icons -->
        <polygon points="28,96 72,0 464,0 508,96" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Lid icons: Compass, Shield, Lamp -->
        <circle cx="152" cy="48" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
        <polygon points="152,30 160,48 152,66 144,48" fill="{pal["cream"]}"/>
        <path d="M 268 24 L 296 34 L 292 60 C 288 74 268 82 268 82 C 268 82 248 74 244 60 L 240 34 Z" fill="{pal["accent_soft"]}"/>
        <circle cx="384" cy="42" r="18" fill="{pal["accent"]}"/>
        <rect x="376" y="60" width="16" height="12" rx="3" fill="{pal["cream"]}"/>
        <!-- Bottom tray: 3 glowing practical everyday compartments -->
        <rect x="34" y="128" width="136" height="84" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["accent_soft"]}" stroke-width="2.5"/>
        <path d="M 102 188 C 82 172 78 152 94 148 C 100 146 102 152 102 152 C 102 152 104 146 110 148 C 126 152 122 172 102 188 Z" fill="{pal["accent"]}"/>
        <rect x="200" y="128" width="136" height="84" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M 232 146 L 268 146 L 268 192 L 232 192 Z" fill="{pal["cream"]}"/>
        <path d="M 268 146 L 304 146 L 304 192 L 268 192 Z" fill="{pal["accent_soft"]}"/>
        <rect x="366" y="128" width="136" height="84" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <line x1="398" y1="186" x2="470" y2="186" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="434" cy="166" r="14" fill="{pal["accent"]}"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 158: L'onda che verra (7 scenes)
# ---------------------------------------------------------------------------

def _s158_01(pal: dict) -> str:
    """AlphaGo Move 37: traditional corner clusters vs one radiant surprising stone in open space."""
    grid_lines = []
    for i in range(9):
        x = 184 + i * 54
        grid_lines.append(f'<line x1="{x}" y1="54" x2="{x}" y2="396" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.28"/>')
    for j in range(7):
        y = 54 + j * 57
        grid_lines.append(f'<line x1="184" y1="{y}" x2="616" y2="{y}" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.28"/>')
    dark_stones = [(184, 111), (238, 111), (238, 168), (184, 282), (292, 339), (562, 111)]
    light_stones = [(238, 54), (292, 111), (184, 225), (238, 282), (562, 282), (616, 225)]
    return wrap_svg(f'''
      <!-- Clean warm editorial Go board frame -->
      <rect x="148" y="34" width="504" height="382" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {"".join(grid_lines)}
      {"".join(f'<circle cx="{x}" cy="{y}" r="18" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>' for x, y in dark_stones)}
      {"".join(f'<circle cx="{x}" cy="{y}" r="18" fill="{pal["cream"]}" opacity="0.9"/>' for x, y in light_stones)}
      <!-- Move 37: single radiant stone out in open unexpected space -->
      {halo(454, 225, 68, pal["accent"], 0.52, 0.22)}
      <circle cx="454" cy="225" r="24" fill="{pal["accent"]}"/>
      <circle cx="454" cy="225" r="10" fill="{pal["cream"]}"/>
      <!-- Subtle radiating strategic sightlines connecting open board -->
      <line x1="454" y1="225" x2="292" y2="111" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.65"/>
      <line x1="454" y1="225" x2="562" y2="111" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.65"/>
      <line x1="454" y1="225" x2="562" y2="282" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.65"/>
    ''')


def _s158_02(pal: dict) -> str:
    """Monumental technological wave surging against a glowing lattice containment barrier."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Towering surging wave from left -->
      <path d="M 40 384 L 40 164 Q 186 106 286 156 Q 382 204 422 92 Q 456 172 486 246 Q 518 326 486 384 Z"
            fill="{pal["accent"]}" opacity="0.28"/>
      <path d="M 40 242 Q 168 158 296 206 Q 416 250 472 134 C 522 218 524 316 492 384 L 40 384 Z"
            fill="{pal["accent_soft"]}" opacity="0.72"/>
      <!-- Foam crest curls -->
      <circle cx="468" cy="136" r="14" fill="{pal["cream"]}"/>
      <circle cx="446" cy="116" r="9" fill="{pal["cream"]}" opacity="0.8"/>
      <!-- Containment lattice barrier gate on Right -->
      <g transform="translate(556, 76)">
        {halo(34, 152, 118, pal["cream"], 0.28, 0.08)}
        <rect x="0" y="0" width="68" height="308" rx="10" fill="{pal["shadow"]}" fill-opacity="0.7" stroke="{pal["cream"]}" stroke-width="4"/>
        {"".join(f'<line x1="0" y1="{44 * i}" x2="68" y2="{44 * i}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>' for i in range(1, 7))}
        {"".join(f'<circle cx="34" cy="{44 * i}" r="6" fill="{pal["accent"]}"/>' for i in range(1, 7))}
      </g>
      <!-- Calmer channeled ripples emerging past gate -->
      <path d="M 642 296 Q 692 284 756 298" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
      <path d="M 642 336 Q 692 324 756 338" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3"/>
    ''')


def _s158_03(pal: dict) -> str:
    """Gutenberg printing press sending a sweeping fan of books across European horizon towers."""
    pages = [
        (366, 154, -22),
        (458, 108, -6),
        (562, 122, 14),
        (652, 178, 28),
        (526, 226, 8),
    ]
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Distant stylized European silhouette domes & towers along horizon -->
      <g fill="{pal["shadow"]}" opacity="0.65">
        <rect x="442" y="294" width="38" height="82"/>
        <path d="M 442 294 A 19 28 0 0 1 480 294 Z"/>
        <rect x="522" y="272" width="44" height="104"/>
        <polygon points="522,272 544,232 566,272"/>
        <rect x="616" y="308" width="66" height="68"/>
        <path d="M 616 308 A 33 26 0 0 1 682 308 Z"/>
      </g>
      <!-- Vintage wooden printing press frame on Left -->
      <g transform="translate(116, 118)">
        <rect x="0" y="0" width="24" height="258" rx="4" fill="{pal["cream"]}"/>
        <rect x="136" y="0" width="24" height="258" rx="4" fill="{pal["cream"]}"/>
        <rect x="-12" y="0" width="184" height="28" rx="6" fill="{pal["accent"]}"/>
        <rect x="72" y="28" width="16" height="118" fill="{pal["cream"]}"/>
        <line x1="80" y1="86" x2="188" y2="86" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
        <rect x="16" y="146" width="128" height="24" rx="4" fill="{pal["accent"]}"/>
        <rect x="-8" y="182" width="176" height="28" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Wave of flying printed pages fanning across continent -->
      {"".join(
          f'<g transform="translate({x},{y}) rotate({ang})">'
          f'<rect x="-28" y="-34" width="56" height="68" rx="5" fill="{pal["cream"]}"/>'
          f'<line x1="-16" y1="-16" x2="16" y2="-16" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.45"/>'
          f'<line x1="-16" y1="0" x2="16" y2="0" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.45"/>'
          f'<line x1="-16" y1="16" x2="6" y2="16" stroke="{pal["accent"]}" stroke-width="4"/>'
          f'</g>'
          for x, y, ang in pages
      )}
    ''')


def _s158_04(pal: dict) -> str:
    """Synthetic biology: DNA double helix with precision CRISPR edit clamp between leaf & warning."""
    rungs = []
    strand_a = []
    strand_b = []
    for i in range(13):
        x = 92 + i * 52
        phase = i * 0.56
        y1 = 224 + 86 * math.sin(phase)
        y2 = 224 - 86 * math.sin(phase)
        strand_a.append(f"{x:.1f},{y1:.1f}")
        strand_b.append(f"{x:.1f},{y2:.1f}")
        if i != 6:
            rungs.append(f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" stroke="{pal["cream"]}" stroke-width="5" opacity="0.52"/>')
    return wrap_svg(f'''
      {"".join(rungs)}
      <polyline points="{" ".join(strand_a)}" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <polyline points="{" ".join(strand_b)}" fill="none" stroke="{pal["accent_soft"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Precision gene-editing clamp replacing center rung -->
      {halo(404, 224, 72, pal["accent"], 0.48, 0.2)}
      <line x1="404" y1="156" x2="404" y2="292" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <rect x="372" y="198" width="64" height="52" rx="10" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Dual-use indicators above & below: Cure leaf vs Caution triangle -->
      <g transform="translate(404, 68)">
        <ellipse cx="-14" cy="0" rx="22" ry="11" transform="rotate(-28 -14 0)" fill="{pal["accent_soft"]}"/>
        <ellipse cx="14" cy="0" rx="22" ry="11" transform="rotate(28 14 0)" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(404, 384)">
        <polygon points="0,-24 28,22 -28,22" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linejoin="round"/>
        <circle cx="0" cy="12" r="3.5" fill="{pal["accent"]}"/>
        <line x1="0" y1="-8" x2="0" y2="3" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
    ''')


def _s158_05(pal: dict) -> str:
    """Pessimism aversion: speaker pointing to warning chart while others turn toward bright distractions."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Warning rising wave board behind speaker -->
      <rect x="78" y="88" width="184" height="126" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <polyline points="104,190 144,164 176,174 236,114" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="244,108 224,110 236,126" fill="{pal["accent"]}"/>
      <!-- Speaker standing calmly beside chart -->
      {figure(292, 166, pal["cream"], 0.88)}
      <!-- Round conference table -->
      <ellipse cx="534" cy="306" rx="164" ry="26" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Listeners turning away toward glowing distractor orbs -->
      <g opacity="0.82">
        <circle cx="486" cy="224" r="24" fill="{pal["muted"]}"/>
        <path d="M 454 294 A 32 32 0 0 1 518 294 Z" fill="{pal["muted"]}"/>
        <circle cx="584" cy="224" r="24" fill="{pal["muted"]}"/>
        <path d="M 552 294 A 32 32 0 0 1 616 294 Z" fill="{pal["muted"]}"/>
      </g>
      <!-- Bright distracting bubbles pulling gaze rightward -->
      {halo(694, 152, 48, pal["cream"], 0.3, 0.14)}
      <circle cx="694" cy="152" r="22" fill="{pal["accent_soft"]}"/>
      <circle cx="648" cy="108" r="14" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="718" cy="224" r="12" fill="{pal["cream"]}" opacity="0.5"/>
      <line x1="518" y1="214" x2="646" y2="122" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
      <line x1="612" y1="216" x2="674" y2="168" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
    ''')


def _s158_06(pal: dict) -> str:
    """Narrow path between uncontrolled chaos waves above and total surveillance eye below."""
    return wrap_svg(f'''
      <!-- Upper danger: uncontrolled jagged wave/fire storm -->
      <path d="M 40 42 L 760 42 L 760 156 Q 660 104 548 164 Q 428 214 318 148 Q 196 92 40 164 Z"
            fill="{pal["accent"]}" opacity="0.24"/>
      <path d="M 40 148 Q 196 78 318 134 Q 428 198 548 148 Q 660 88 760 140"
            fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Lower danger: giant stark surveillance eye grid -->
      <path d="M 40 318 Q 214 366 400 296 Q 586 366 760 318 L 760 416 L 40 416 Z"
            fill="{pal["shadow"]}" opacity="0.88"/>
      <g transform="translate(400, 362)">
        <path d="M -88 0 Q 0 -52 88 0 Q 0 52 -88 0 Z" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="20" fill="{pal["muted"]}"/>
        <circle cx="0" cy="0" r="8" fill="{pal["shadow"]}"/>
      </g>
      <!-- Center narrow luminous winding safe path -->
      <path d="M 40 236 C 216 218 308 264 468 232 C 584 208 666 238 760 222"
            fill="none" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round" opacity="0.92"/>
      <path d="M 40 236 C 216 218 308 264 468 232 C 584 208 666 238 760 222"
            fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 10" stroke-linecap="round"/>
      <!-- Lone balanced traveler dot walking the narrow path -->
      {halo(400, 240, 36, pal["accent"], 0.55, 0.2)}
      <circle cx="400" cy="240" r="12" fill="{pal["accent"]}"/>
    ''')


def _s158_07(pal: dict) -> str:
    """Ten containment pillars forming a stepped protective arc slowing an oncoming wave."""
    pillars = []
    for i in range(10):
        ang = math.radians(-58 + i * (116 / 9))
        cx = 400 + 258 * math.sin(ang)
        cy = 328 - 178 * math.cos(ang)
        pillars.append(
            f'<rect x="{cx - 18:.1f}" y="{cy:.1f}" width="36" height="{384 - cy:.1f}" rx="8" '
            f'fill="{pal["shadow"]}" stroke="{pal["accent"] if i in (2,4,5,7) else pal["cream"]}" stroke-width="3"/>'
            f'<circle cx="{cx:.1f}" cy="{cy + 20:.1f}" r="8" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Subtle radiating wave arc being calmed behind pillars -->
      <path d="M 116 184 Q 400 42 684 184" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8" opacity="0.58"/>
      <path d="M 152 214 Q 400 84 648 214" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.32"/>
      {halo(400, 148, 86, pal["accent"], 0.3, 0.12)}
      {"".join(pillars)}
      <!-- Central golden shield crest tying all ten steps together -->
      <circle cx="400" cy="148" r="24" fill="{pal["accent"]}"/>
      {checkmark(400, 148, 22, pal["accent"], pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# Book 178: Sta scherzando, Mr. Feynman! (7 scenes)
# ---------------------------------------------------------------------------

def _s178_01(pal: dict) -> str:
    """Young Feynman fixing radios by thinking: swapping two vacuum tubes turns static into smooth waves."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left jagged loud static waves entering -->
      <polyline points="54,234 78,192 98,274 120,180 142,280 166,232"
                fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
      <!-- Mid-century wooden tabletop radio cutaway -->
      <rect x="184" y="106" width="432" height="248" rx="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="214" y="136" width="372" height="162" rx="14" fill="{pal["bg_mid"]}"/>
      <!-- Two glowing glass vacuum tubes inside -->
      <g transform="translate(324, 246)">
        <rect x="-32" y="16" width="64" height="24" rx="6" fill="{pal["muted"]}"/>
        <path d="M -26 16 L -26 -54 A 26 26 0 0 1 26 -54 L 26 16 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <circle cx="0" cy="-26" r="12" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(476, 246)">
        <rect x="-32" y="16" width="64" height="24" rx="6" fill="{pal["muted"]}"/>
        <path d="M -26 16 L -26 -54 A 26 26 0 0 1 26 -54 L 26 16 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <circle cx="0" cy="-26" r="12" fill="{pal["accent_soft"]}"/>
      </g>
      <!-- Swap arc arrows bridging the two tubes -->
      <path d="M 332 162 Q 400 116 468 162" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 5"/>
      <polygon points="476,166 456,166 464,148" fill="{pal["accent"]}"/>
      <path d="M 468 272 Q 400 302 332 272" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 5"/>
      <!-- Right smooth harmonic sine wave flowing cleanly out -->
      <path d="M 634 234 Q 656 184 678 234 T 722 234 T 756 234"
            fill="none" stroke="{pal["accent"]}" stroke-width="5.5" stroke-linecap="round"/>
      <!-- Bottom dials -->
      <circle cx="352" cy="328" r="12" fill="{pal["cream"]}"/>
      <circle cx="448" cy="328" r="12" fill="{pal["accent"]}"/>
    ''')


def _s178_02(pal: dict) -> str:
    """Spinning Cornell cafeteria plate showing fast spin & wobble precession leading to Nobel star."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Upward playful launch arc -->
      <path d="M 192 384 Q 214 274 378 214" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="7 8" opacity="0.45"/>
      <!-- Wobble precession outer orbit ring -->
      <ellipse cx="400" cy="214" rx="184" ry="74" transform="rotate(-14 400 214)" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="10 7"/>
      <ellipse cx="400" cy="214" rx="124" ry="124" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 9" opacity="0.32"/>
      <!-- Tilted spinning dinner plate with golden emblem mark -->
      <g transform="translate(400, 214) rotate(-14)">
        {halo(0, 0, 114, pal["accent"], 0.3, 0.12)}
        <ellipse cx="0" cy="14" rx="128" ry="44" fill="{pal["shadow"]}"/>
        <ellipse cx="0" cy="0" rx="128" ry="44" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="0" rx="88" ry="26" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="72" cy="-2" r="12" fill="{pal["accent"]}"/>
      </g>
      <!-- Dual rotation arrow badges -->
      <path d="M 556 146 Q 608 168 588 220" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="584,228 578,208 598,216" fill="{pal["accent"]}"/>
      <!-- Glowing physics insight star floating above -->
      {halo(644, 96, 48, pal["accent"], 0.45, 0.18)}
      {star4(644, 96, 22, pal["accent"])}
      <circle cx="644" cy="96" r="32" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="4 5" opacity="0.6"/>
    ''')


def _s178_03(pal: dict) -> str:
    """Los Alamos safe door cracked open with spinning dial & careless sticky note taped beside handle."""
    ticks = []
    for i in range(16):
        ang = math.radians(i * 22.5)
        x1 = 376 + 50 * math.cos(ang)
        y1 = 224 + 50 * math.sin(ang)
        x2 = 376 + 62 * math.cos(ang)
        y2 = 224 + 62 * math.sin(ang)
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{pal["cream"]}" stroke-width="2.5"/>')
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Heavy safe body revealing glowing secret folders inside right crack -->
      <rect x="208" y="68" width="384" height="316" rx="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <rect x="536" y="88" width="36" height="276" rx="6" fill="{pal["accent"]}" opacity="0.24"/>
      <!-- Heavy door slightly swung open to left -->
      <rect x="224" y="88" width="312" height="276" rx="16" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Hinges -->
      <rect x="212" y="132" width="18" height="44" rx="4" fill="{pal["cream"]}"/>
      <rect x="212" y="274" width="18" height="44" rx="4" fill="{pal["cream"]}"/>
      <!-- Combination dial wheel glowing in accent -->
      {halo(376, 224, 92, pal["accent"], 0.42, 0.14)}
      {"".join(ticks)}
      <circle cx="376" cy="224" r="46" fill="{pal["accent"]}"/>
      <circle cx="376" cy="224" r="24" fill="{pal["shadow"]}"/>
      <line x1="376" y1="176" x2="376" y2="196" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Handle bar -->
      <rect x="488" y="182" width="16" height="84" rx="6" fill="{pal["cream"]}"/>
      <!-- Careless sticky note taped right beside the dial! -->
      <g transform="translate(556, 134) rotate(9)">
        <rect x="-32" y="-32" width="64" height="64" rx="4" fill="{pal["cream"]}"/>
        <line x1="-18" y1="-10" x2="18" y2="-10" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.6"/>
        <line x1="-18" y1="8" x2="12" y2="8" stroke="{pal["accent"]}" stroke-width="4"/>
        <rect x="-14" y="-38" width="28" height="12" rx="2" fill="{pal["accent_soft"]}" opacity="0.8"/>
      </g>
    ''')


def _s178_04(pal: dict) -> str:
    """Brazil physics students: dry stack of memorized books vs real sunlight reflecting off sea waves."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Rigid identical closed textbooks stacked flat -->
      <g transform="translate(200, 368)">
        {"".join(
            f'<rect x="-92" y="{-44 * (i + 1)}" width="184" height="38" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>'
            f'<line x1="-70" y1="{-44 * (i + 1) + 19}" x2="64" y2="{-44 * (i + 1) + 19}" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>'
            for i in range(5)
        )}
      </g>
      <!-- RIGHT: Real ocean horizon with radiant sun & reflecting light ray -->
      <g transform="translate(466, 76)">
        {halo(64, 52, 54, pal["accent"], 0.4, 0.2)}
        <circle cx="64" cy="52" r="26" fill="{pal["accent"]}"/>
        <!-- Incident ray down to sea, bouncing out symmetrically -->
        <line x1="78" y1="74" x2="152" y2="212" stroke="{pal["cream"]}" stroke-width="4.5"/>
        <line x1="152" y1="212" x2="238" y2="84" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="244,74 226,84 242,96" fill="{pal["accent"]}"/>
        <!-- Vertical normal dashed line -->
        <line x1="152" y1="118" x2="152" y2="212" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
        <!-- Rolling ocean waves -->
        <path d="M -22 212 Q 38 196 98 212 T 218 212 T 292 212 L 292 292 L -22 292 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -22 246 Q 48 232 118 246 T 258 246" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3.5" opacity="0.72"/>
      </g>
    ''')


def _s178_05(pal: dict) -> str:
    """Joy of Feynman's diverse passions: bongo drums, sketchpad portrait, and glowing atom orbit."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Center-top: Glowing atom emblem linking science and play -->
      <g transform="translate(400, 128)">
        {halo(0, 0, 74, pal["accent"], 0.35, 0.14)}
        <ellipse cx="0" cy="0" rx="68" ry="22" transform="rotate(28)" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
        <ellipse cx="0" cy="0" rx="68" ry="22" transform="rotate(-28)" fill="none" stroke="{pal["accent_soft"]}" stroke-width="3"/>
        <circle cx="0" cy="0" r="14" fill="{pal["accent"]}"/>
      </g>
      <!-- Left: Bongo drums with vibrant rhythmic ripples -->
      <g transform="translate(212, 268)">
        <rect x="-78" y="-36" width="66" height="106" rx="14" fill="{pal["cream"]}"/>
        <ellipse cx="-45" cy="-36" rx="33" ry="12" fill="{pal["accent"]}"/>
        <rect x="8" y="-18" width="58" height="88" rx="14" fill="{pal["accent_soft"]}"/>
        <ellipse cx="37" cy="-18" rx="29" ry="11" fill="{pal["cream"]}"/>
        <rect x="-12" y="14" width="20" height="18" rx="3" fill="{pal["shadow"]}"/>
        <!-- Sound rhythm arcs -->
        <path d="M -86 -64 Q -48 -84 -10 -64" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M 8 -46 Q 38 -62 66 -46" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.72"/>
      </g>
      <!-- Right: Minimalist sketchpad with graceful line-art drawing & pencil -->
      <g transform="translate(576, 256) rotate(5)">
        <rect x="-86" y="-82" width="172" height="184" rx="12" fill="{pal["cream"]}"/>
        <path d="M -42 -26 C -18 -58 26 -54 32 -14 C 36 18 2 44 -28 24 C -52 8 -58 -6 -42 -26 Z"
              fill="none" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M -46 58 Q 0 28 46 62" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Angled pencil -->
        <g transform="translate(48, 34) rotate(-42)">
          <polygon points="0,0 18,-7 18,7" fill="{pal["shadow"]}"/>
          <rect x="18" y="-7" width="76" height="14" fill="{pal["accent"]}"/>
        </g>
      </g>
    ''')


def _s178_06(pal: dict) -> str:
    """Cargo cult science (hollow wooden decoy plane) vs honest prism tested under magnifying glass."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Empty cargo-cult wooden decoy airplane contour (dashed hollow form) -->
      <g transform="translate(200, 212)" opacity="0.58">
        <path d="M -126 16 L -28 4 L -6 -68 L 16 -68 L 24 0 L 106 -12 L 122 12 L 32 32 L 16 86 L -8 86 L -18 32 Z"
              fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="9 6" stroke-linejoin="round"/>
        <!-- Dummy wooden stick control tower beside runway -->
        <line x1="-108" y1="128" x2="-108" y2="58" stroke="{pal["muted"]}" stroke-width="4"/>
        <circle cx="-108" cy="52" r="10" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: Solid honest prism scrutinized clearly by magnifying glass & plumb line -->
      <g transform="translate(600, 224)">
        {halo(0, 0, 124, pal["accent"], 0.42, 0.16)}
        <!-- True vertical plumb-line checking honesty -->
        <line x1="0" y1="-134" x2="0" y2="112" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.55"/>
        <!-- Solid crystal diamond prism -->
        <polygon points="0,-78 72,0 0,78 -72,0" fill="{pal["accent"]}"/>
        <polygon points="0,-54 44,0 0,54 -44,0" fill="{pal["cream"]}" opacity="0.88"/>
        <!-- Magnifying lens examining edge -->
        <circle cx="52" cy="36" r="36" fill="{pal["shadow"]}" fill-opacity="0.35" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="78" y1="62" x2="114" y2="98" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        {star4(0, -108, 13, pal["accent"])}
      </g>
    ''')


def _s178_07(pal: dict) -> str:
    """Young Feynman debating Niels Bohr as an equal across a shared physics blackboard."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Shared chalkboard centered behind both figures -->
      <rect x="228" y="88" width="344" height="172" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 278 188 Q 332 118 394 176 T 518 148" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="394" cy="176" r="10" fill="{pal["cream"]}"/>
      <!-- Revered elder physicist on left surrounded by ornate fame halo rings -->
      <g transform="translate(154, 152)">
        <circle cx="0" cy="48" r="88" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.55"/>
        <circle cx="0" cy="48" r="64" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
        {figure(0, 0, pal["muted"], 1.02)}
      </g>
      <!-- Fearless young Feynman standing upright on same level floor pointing right at flaw -->
      <g transform="translate(644, 166)">
        {halo(0, 12, 68, pal["accent"], 0.42, 0.16)}
        {figure(0, 0, pal["cream"], 0.92)}
      </g>
      <!-- Direct luminous pointing beam straight from young physicist to board point -->
      <line x1="598" y1="212" x2="412" y2="178" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="402,176 424,168 420,190" fill="{pal["accent"]}"/>
    ''')


SCENES_BY_BOOK = {
    50: [
        _s050_01, _s050_02, _s050_03, _s050_04, _s050_05,
        _s050_06, _s050_07, _s050_08, _s050_09,
    ],
    77: [
        _s077_01, _s077_02, _s077_03, _s077_04, _s077_05,
        _s077_06, _s077_07, _s077_08, _s077_09,
    ],
    120: [
        _s120_01, _s120_02, _s120_03, _s120_04, _s120_05,
        _s120_06, _s120_07,
    ],
    140: [
        _s140_01, _s140_02, _s140_03, _s140_04, _s140_05,
        _s140_06, _s140_07,
    ],
    158: [
        _s158_01, _s158_02, _s158_03, _s158_04, _s158_05,
        _s158_06, _s158_07,
    ],
    178: [
        _s178_01, _s178_02, _s178_03, _s178_04, _s178_05,
        _s178_06, _s178_07,
    ],
}
