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
# BOOK 8 — L'arte di fare domande (Edgar H. Schein) — 7 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s008_01(pal: dict) -> str:
    """Chiedere invece di dire: rigid megaphone withheld; team uncovers shorter glowing path."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: dimmed directive megaphone locked down -->
      <g transform="translate(88, 128)" opacity="0.52">
        <rect x="0" y="138" width="136" height="106" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polygon points="28,74 106,36 106,120 28,88" fill="{pal["muted"]}"/>
        <rect x="14" y="70" width="18" height="22" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="120" y1="54" x2="152" y2="42" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="122" y1="78" x2="158" y2="78" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="120" y1="102" x2="152" y2="114" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Cross bar dimming command mode -->
        <line x1="8" y1="22" x2="164" y2="128" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.6"/>
      </g>
      <!-- Vertical subtle divider -->
      {split_divider(pal, 290, True, 48, 396)}
      <!-- Right: open inquiry spark illuminating shorter team shortcut -->
      <g transform="translate(320, 48)">
        {halo(222, 166, 148, pal["accent"], 0.35, 0.12)}
        <!-- Background long winding muted route -->
        <path d="M 48 258 C 74 118 228 312 292 128 C 322 52 382 222 394 128"
              fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="7 8" opacity="0.55"/>
        <!-- Luminous direct shortcut discovered together -->
        <path d="M 48 258 Q 218 220 394 128"
              fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
        <circle cx="48" cy="258" r="14" fill="{pal["cream"]}"/>
        <circle cx="394" cy="128" r="18" fill="{pal["accent"]}"/>
        {checkmark(394, 128, 18, pal["accent"], pal["cream"])}
        <!-- Two collaborating nodes rising along shortcut -->
        <circle cx="176" cy="222" r="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="176" cy="222" r="8" fill="{pal["cream"]}"/>
        <circle cx="294" cy="176" r="22" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="294" cy="176" r="8" fill="{pal["accent"]}"/>
        <!-- Graceful question arc above -->
        <path d="M 196 92 A 28 28 0 1 1 236 116 C 226 124 222 132 222 142"
              fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <circle cx="222" cy="158" r="5.5" fill="{pal["accent"]}"/>
        {star4(344, 72, 13, pal["cream"])}
      </g>
    ''')


def _s008_02(pal: dict) -> str:
    """Umiltà del qui e ora: operating lamp cone, surgeon & nurse spotting swapped tool on cart."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Overhead surgical lamp fixture -->
      <rect x="388" y="34" width="24" height="36" rx="4" fill="{pal["muted"]}"/>
      <path d="M 316 96 A 84 34 0 0 1 484 96 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <ellipse cx="400" cy="96" rx="74" ry="12" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Soft cone of light -->
      <polygon points="328,96 472,96 584,376 216,376" fill="{pal["cream"]}" opacity="0.09"/>
      <!-- Central instrument cart -->
      <rect x="292" y="256" width="216" height="16" rx="5" fill="{pal["cream"]}"/>
      <rect x="312" y="272" width="10" height="92" fill="{pal["muted"]}"/>
      <rect x="478" y="272" width="10" height="92" fill="{pal["muted"]}"/>
      <rect x="312" y="328" width="176" height="8" rx="3" fill="{pal["muted"]}" opacity="0.7"/>
      <circle cx="317" cy="368" r="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="483" cy="368" r="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Tools laid on cart: two normal + one swapped gleaming tool -->
      <rect x="318" y="242" width="46" height="10" rx="4" fill="{pal["muted"]}"/>
      <rect x="374" y="242" width="46" height="10" rx="4" fill="{pal["muted"]}"/>
      {halo(454, 244, 42, pal["accent"], 0.65, 0.22)}
      <rect x="430" y="236" width="52" height="16" rx="6" fill="{pal["accent"]}" transform="rotate(-12 456 244)"/>
      <!-- Left: Surgeon reaching pause -->
      {figure(192, 168, pal["cream"], 0.96)}
      <!-- Right: Nurse pointing out the critical detail -->
      {figure(608, 168, pal["accent"], 0.96)}
      <!-- Horizontal trust eye-level beam linking both -->
      <line x1="234" y1="168" x2="566" y2="168" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.72"/>
      <circle cx="400" cy="168" r="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="400" cy="168" r="5" fill="{pal["accent"]}"/>
      <!-- Subtle arc from nurse downward to flagged tool -->
      <path d="M 556 206 Q 512 206 478 232" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <polygon points="470,238 486,236 478,223" fill="{pal["accent"]}"/>
    ''')


def _s008_03(pal: dict) -> str:
    """Domande che non contengono la risposta: funnel leading-question box vs open branching fan."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True, 42, 408)}
      <!-- LEFT: Dense presentation deck forced into narrow funnel -->
      <g transform="translate(70, 96)" opacity="0.72">
        <rect x="0" y="0" width="166" height="114" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<rect x="18" y="{20 + i * 20}" width="{130 - (i % 2) * 24}" height="8" rx="4" fill="{pal["muted"]}"/>' for i in range(4))}
        <!-- Rigid leading funnel -->
        <polygon points="184,18 286,52 286,62 184,96" fill="{pal["muted"]}" opacity="0.45"/>
        <line x1="184" y1="57" x2="294" y2="57" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Tiny trapped padlock square at bottom -->
        <rect x="64" y="158" width="176" height="72" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="128" y="190" width="48" height="28" rx="6" fill="{pal["muted"]}"/>
        <path d="M 138 190 V 178 A 14 14 0 0 1 166 178 V 190" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Open fan revealing unexpected glowing insights -->
      <g transform="translate(454, 88)">
        {halo(174, 134, 138, pal["accent"], 0.35, 0.14)}
        <!-- Source deck tile -->
        <rect x="12" y="88" width="84" height="92" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="28" y1="118" x2="80" y2="118" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="28" y1="138" x2="72" y2="138" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="28" y1="158" x2="78" y2="158" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Expanding open question rays -->
        <path d="M 106 134 L 252 44" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.8"/>
        <path d="M 106 134 L 274 114" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 106 134 L 274 184" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.8"/>
        <path d="M 106 134 L 244 248" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.9"/>
        <circle cx="252" cy="44" r="14" fill="{pal["cream"]}"/>
        <circle cx="274" cy="114" r="22" fill="{pal["accent"]}"/>
        {star4(274, 114, 11, pal["cream"])}
        <circle cx="274" cy="184" r="14" fill="{pal["cream"]}"/>
        <circle cx="244" cy="248" r="12" fill="{pal["accent_soft"]}"/>
        <!-- Open dashed arc showing space for surprise -->
        <path d="M 224 22 A 140 140 0 0 1 224 268" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.6"/>
      </g>
    ''')


def _s008_04(pal: dict) -> str:
    """Chi comanda deve chiedere di più: warehouse shelves, silent nodding row vs spotlighted broken scanner."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Warehouse shelving backdrop -->
      <g opacity="0.45">
        <rect x="66" y="88" width="178" height="280" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="66" y1="176" x2="244" y2="176" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="66" y1="268" x2="244" y2="268" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="86" y="124" width="56" height="52" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="156" y="114" width="68" height="62" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="92" y="210" width="64" height="58" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="168" y="220" width="54" height="48" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      </g>
      <!-- Left: Crowd of silent nodding figures -->
      <g opacity="0.52">
        {figure(104, 212, pal["muted"], 0.62)}
        {figure(154, 212, pal["muted"], 0.62)}
        {figure(204, 212, pal["muted"], 0.62)}
        <rect x="82" y="126" width="144" height="44" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="108" y1="148" x2="200" y2="148" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 7"/>
      </g>
      <!-- Right: Focused one-on-one beside forklift pallet & broken scanner -->
      <g>
        {halo(526, 232, 134, pal["accent"], 0.42, 0.14)}
        <!-- Pallet + stacked box -->
        <rect x="444" y="344" width="164" height="24" rx="3" fill="{pal["muted"]}" opacity="0.7"/>
        <rect x="462" y="278" width="128" height="66" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Broken barcode scanner highlighted with pulse -->
        <g transform="translate(502, 186)">
          <path d="M 8 24 L 44 24 L 54 66 L 34 72 L 24 44 L 8 44 Z" fill="{pal["cream"]}"/>
          <rect x="0" y="20" width="16" height="26" rx="3" fill="{pal["accent"]}"/>
          <!-- Jagged spark indicating fault -->
          <polyline points="-10,12 -24,2 -18,22 -34,18 -20,34" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <!-- Director & warehouse operator looking straight at scanner -->
        {figure(366, 178, pal["cream"], 0.88)}
        {figure(676, 178, pal["accent"], 0.88)}
        <!-- Curved beam from director to real bottleneck -->
        <path d="M 408 176 Q 456 140 494 186" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      </g>
    ''')


def _s008_05(pal: dict) -> str:
    """Relazioni personali, non solo di ruolo: customs barrier opened by warm coffee & golden bridge."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Left: stacked shipping containers stuck behind striped customs barrier -->
      <rect x="78" y="220" width="128" height="68" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="108" y1="220" x2="108" y2="288" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <line x1="142" y1="220" x2="142" y2="288" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <line x1="176" y1="220" x2="176" y2="288" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <rect x="94" y="288" width="144" height="80" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.72"/>
      <!-- Vertical gate pole & lifted striped arm -->
      <rect x="296" y="256" width="18" height="112" rx="4" fill="{pal["cream"]}"/>
      <g transform="translate(305, 266) rotate(-32)">
        <rect x="0" y="-8" width="176" height="16" rx="6" fill="{pal["accent"]}"/>
        <rect x="26" y="-8" width="22" height="16" fill="{pal["cream"]}"/>
        <rect x="78" y="-8" width="22" height="16" fill="{pal["cream"]}"/>
        <rect x="130" y="-8" width="22" height="16" fill="{pal["cream"]}"/>
      </g>
      <!-- Center glowing coffee bridge rising over customs barrier -->
      {halo(400, 128, 92, pal["accent"], 0.45, 0.16)}
      <path d="M 158 198 Q 400 22 624 198" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      <!-- Warm coffee cup resting at the apex -->
      <g transform="translate(358, 96)">
        <path d="M 14 22 L 70 22 L 62 66 Q 60 72 52 72 L 32 72 Q 24 72 22 66 Z" fill="{pal["cream"]}"/>
        <path d="M 68 30 Q 86 30 86 44 Q 86 58 66 58" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <ellipse cx="42" cy="74" rx="34" ry="6" fill="{pal["accent"]}"/>
        <path d="M 32 10 Q 26 2 32 -6" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <path d="M 52 10 Q 58 2 52 -6" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Right: delivery truck gliding cleanly out toward recipient -->
      <g transform="translate(494, 242)">
        <rect x="0" y="28" width="144" height="78" rx="6" fill="{pal["accent"]}"/>
        <path d="M 144 48 L 194 48 L 214 78 L 214 106 L 144 106 Z" fill="{pal["cream"]}"/>
        <polygon points="154,58 188,58 202,78 154,78" fill="{pal["shadow"]}"/>
        <circle cx="44" cy="112" r="20" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="176" cy="112" r="20" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      </g>
      <!-- Speed trails behind truck -->
      <line x1="436" y1="306" x2="478" y2="306" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.6"/>
      <line x1="452" y1="326" x2="482" y2="326" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s008_06(pal: dict) -> str:
    """Fiducia prima delle informazioni: courtroom gavel & shields vs warm lens illuminating pipe snag."""
    return wrap_svg(f'''
      {split_divider(pal, 378, True, 44, 406)}
      <!-- LEFT: harsh interrogation lamp & closed shields -->
      <g transform="translate(64, 72)" opacity="0.72">
        <!-- Gavel overhead -->
        <g transform="translate(116, 48) rotate(-26)">
          <rect x="-36" y="-14" width="72" height="28" rx="6" fill="{pal["muted"]}"/>
          <rect x="-6" y="14" width="12" height="68" rx="4" fill="{pal["muted"]}"/>
        </g>
        <!-- Sharp spotlight cone downward -->
        <polygon points="122,88 26,282 248,282" fill="{pal["cream"]}" opacity="0.06"/>
        <!-- Three defensive closed shields -->
        <path d="M 38 228 L 100 228 L 100 264 Q 69 294 38 264 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 116 218 L 178 218 L 178 258 Q 147 290 116 258 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 194 228 L 256 228 L 256 264 Q 225 294 194 264 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: warm open lens finding the tangled snag inside the pipework -->
      <g transform="translate(424, 58)">
        {halo(174, 166, 138, pal["accent"], 0.42, 0.14)}
        <!-- Horizontal & vertical system pipes -->
        <rect x="20" y="150" width="308" height="28" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="160" y="42" width="28" height="252" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Warning snag glowing right in the junction -->
        <circle cx="174" cy="164" r="32" fill="{pal["accent"]}"/>
        <circle cx="174" cy="164" r="14" fill="{pal["cream"]}"/>
        <!-- Large crisp magnifying lens centered over snag -->
        <circle cx="174" cy="164" r="78" fill="{pal["accent"]}" fill-opacity="0.12" stroke="{pal["cream"]}" stroke-width="6"/>
        <line x1="229" y1="219" x2="294" y2="284" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="229" y1="219" x2="294" y2="284" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Small discovery sparks -->
        {star4(82, 86, 14, pal["accent"])}
        {star4(274, 88, 10, pal["cream"])}
      </g>
    ''')


def _s008_07(pal: dict) -> str:
    """Distingui la domanda umile da quella diagnostica: rigid narrow walled corridor vs open compass rose."""
    return wrap_svg(f'''
      <!-- Background subtle radial contour rings -->
      <circle cx="486" cy="226" r="174" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="5 9" opacity="0.18"/>
      <circle cx="486" cy="226" r="120" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="5 9" opacity="0.22"/>
      <!-- Left inset: diagnostic narrow corridor forcing one direction -->
      <g transform="translate(64, 134)" opacity="0.62">
        <rect x="0" y="0" width="222" height="182" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Rigid parallel walls -->
        <rect x="30" y="44" width="162" height="18" rx="4" fill="{pal["muted"]}"/>
        <rect x="30" y="118" width="162" height="18" rx="4" fill="{pal["muted"]}"/>
        <!-- Forced single arrow -->
        <line x1="34" y1="90" x2="174" y2="90" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="190,90 166,76 166,104" fill="{pal["cream"]}"/>
      </g>
      <!-- Right hero: open compass rose radiating 4 luminous branching options -->
      <g transform="translate(486, 226)">
        {halo(0, 0, 148, pal["accent"], 0.36, 0.12)}
        <!-- Radial dashed guide spokes -->
        <line x1="0" y1="0" x2="0" y2="-142" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="132" y2="-56" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="112" y2="96" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="-92" y2="112" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="-122" y2="-68" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 6" opacity="0.7"/>
        <!-- Destination flag stars -->
        <circle cx="0" cy="-142" r="14" fill="{pal["cream"]}"/>
        <circle cx="132" cy="-56" r="22" fill="{pal["accent"]}"/>
        {star4(132, -56, 11, pal["cream"])}
        <circle cx="112" cy="96" r="14" fill="{pal["cream"]}"/>
        <circle cx="-92" cy="112" r="12" fill="{pal["accent_soft"]}"/>
        <circle cx="-122" cy="-68" r="10" fill="{pal["muted"]}"/>
        <!-- Crisp central compass hub -->
        <circle cx="0" cy="0" r="36" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <polygon points="0,-24 8,0 0,24 -8,0" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="7" fill="{pal["cream"]}"/>
      </g>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 22 — SPIN Selling (Neil Rackham) — 9 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s022_01(pal: dict) -> str:
    """Le vendite grandi sono diverse: heavy stamp piston on tiny coin vs calm balance table & compass."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 316, True, 44, 404)}
      <!-- LEFT: small impulse sale pressed by heavy stamp piston -->
      <g transform="translate(88, 92)" opacity="0.68">
        <rect x="44" y="0" width="44" height="106" rx="4" fill="{pal["muted"]}"/>
        <rect x="14" y="106" width="104" height="32" rx="6" fill="{pal["muted"]}"/>
        <polygon points="36,144 96,144 66,184" fill="{pal["muted"]}"/>
        <!-- Tiny price tag/coin beneath downward push -->
        <circle cx="66" cy="242" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="66" cy="242" r="16" fill="{pal["cream"]}" opacity="0.7"/>
        <line x1="66" y1="186" x2="66" y2="206" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="4 4"/>
      </g>
      <!-- RIGHT: grand consultative table with balanced golden scales & blueprint -->
      <g transform="translate(362, 74)">
        {halo(196, 128, 138, pal["accent"], 0.34, 0.12)}
        <!-- Tall architectural arched window behind -->
        <path d="M 116 240 V 96 A 80 80 0 0 1 276 96 V 240 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.6"/>
        <!-- Balanced brass-like scale above table -->
        <line x1="196" y1="68" x2="196" y2="178" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="114" y1="92" x2="278" y2="92" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="196" cy="92" r="10" fill="{pal["accent"]}"/>
        <line x1="120" y1="92" x2="120" y2="138" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M 92 138 Q 120 162 148 138 Z" fill="{pal["accent"]}"/>
        <line x1="272" y1="92" x2="272" y2="138" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <path d="M 244 138 Q 272 162 300 138 Z" fill="{pal["accent"]}"/>
        <!-- Solid conference table -->
        <rect x="44" y="218" width="304" height="18" rx="6" fill="{pal["cream"]}"/>
        <rect x="82" y="236" width="18" height="62" fill="{pal["shadow"]}"/>
        <rect x="292" y="236" width="18" height="62" fill="{pal["shadow"]}"/>
        <!-- Calm two figures on either side -->
        <circle cx="62" cy="148" r="22" fill="{pal["cream"]}"/>
        <path d="M 32 218 V 196 A 30 30 0 0 1 92 196 V 218 Z" fill="{pal["cream"]}"/>
        <circle cx="330" cy="148" r="22" fill="{pal["accent"]}"/>
        <path d="M 300 218 V 196 A 30 30 0 0 1 360 196 V 218 Z" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s022_02(pal: dict) -> str:
    """S: domande di situazione: boring giant clipboard firing dull boxes while director checks wall clock."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Oversized clipboard interrogating on the left -->
      <g transform="translate(84, 92)">
        <rect x="0" y="18" width="196" height="248" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="62" y="0" width="72" height="34" rx="8" fill="{pal["muted"]}"/>
        {"".join(f'<rect x="28" y="{68 + i * 44}" width="22" height="22" rx="4" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>'
                 f'<line x1="64" y1="{79 + i * 44}" x2="164" y2="{79 + i * 44}" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>'
                 for i in range(4))}
      </g>
      <!-- Dotted dull arrows drifting right -->
      <line x1="302" y1="168" x2="404" y2="168" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 8"/>
      <line x1="302" y1="212" x2="394" y2="212" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 8"/>
      <line x1="302" y1="256" x2="386" y2="256" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 8"/>
      <!-- Center-top: Large round wall clock ticking away -->
      <g transform="translate(508, 134)">
        {halo(0, 0, 86, pal["accent"], 0.42, 0.14)}
        <circle cx="0" cy="0" r="62" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="0" y1="0" x2="0" y2="-38" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="34" y2="16" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="7" fill="{pal["accent"]}"/>
        <!-- Sweeping patience arc -->
        <path d="M 0 -76 A 76 76 0 0 1 68 34" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Right-bottom: Open laptop already glowing with pre-research warehouse map -->
      <g transform="translate(468, 250)">
        <rect x="26" y="0" width="184" height="106" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Mini warehouse nodes already visible on screen -->
        <rect x="52" y="28" width="40" height="48" rx="4" fill="{pal["accent"]}" opacity="0.85"/>
        <rect x="104" y="42" width="38" height="34" rx="4" fill="{pal["cream"]}" opacity="0.85"/>
        <rect x="154" y="22" width="32" height="54" rx="4" fill="{pal["accent_soft"]}"/>
        <polygon points="0,106 236,106 218,126 18,126" fill="{pal["cream"]}"/>
      </g>
      {star4(668, 128, 14, pal["cream"])}
    ''')


def _s022_03(pal: dict) -> str:
    """P: domande sul problema: ignored thick catalog vs glowing frayed month-end calendar square."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Left: ignored open glossy catalog brochure -->
      <g transform="translate(76, 178) rotate(-8)" opacity="0.58">
        <polygon points="0,24 102,0 102,138 0,162" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="102,0 204,24 204,162 102,138" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<line x1="20" y1="{48 + i * 24}" x2="82" y2="{34 + i * 24}" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>' for i in range(4))}
        {"".join(f'<rect x="122" y="{36 + i * 32}" width="62" height="18" rx="4" fill="{pal["muted"]}" opacity="0.7"/>' for i in range(3))}
      </g>
      <!-- Right hero: month calendar grid with frayed glowing problem square -->
      <g transform="translate(384, 72)">
        <rect x="0" y="24" width="320" height="248" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="0" y="24" width="320" height="44" rx="14" fill="{pal["muted"]}" opacity="0.4"/>
        <!-- Rings along top -->
        <rect x="58" y="8" width="14" height="32" rx="7" fill="{pal["cream"]}"/>
        <rect x="153" y="8" width="14" height="32" rx="7" fill="{pal["cream"]}"/>
        <rect x="248" y="8" width="14" height="32" rx="7" fill="{pal["cream"]}"/>
        <!-- Grid of calm days -->
        {"".join(
            f'<rect x="{28 + c * 68}" y="{92 + r * 54}" width="54" height="40" rx="6" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>'
            for r in range(3) for c in range(4) if not (r == 2 and c == 3)
        )}
        <!-- Month-end problem square pulsing brightly -->
        {halo(259, 220, 62, pal["accent"], 0.55, 0.22)}
        <rect x="232" y="200" width="54" height="40" rx="6" fill="{pal["accent"]}"/>
        <!-- Cracked zigzag inside problem tile -->
        <polyline points="246,210 256,222 264,214 274,230" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Pen set down peacefully beside calendar -->
      <g transform="translate(324, 336) rotate(-14)">
        <rect x="0" y="0" width="112" height="14" rx="6" fill="{pal["cream"]}"/>
        <polygon points="112,0 134,7 112,14" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s022_04(pal: dict) -> str:
    """I: domande sulle implicazioni: tiny tilted delivery crate triggering towering domino chain to VIP crown."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Atmospheric perspective glow behind largest final block -->
      {halo(618, 178, 148, pal["accent"], 0.38, 0.14)}
      <!-- Domino 1: tiny tilted crate on left -->
      <g transform="translate(118, 326) rotate(18)">
        <rect x="-18" y="-58" width="36" height="58" rx="5" fill="{pal["cream"]}"/>
        <rect x="-10" y="-44" width="20" height="8" rx="2" fill="{pal["shadow"]}"/>
      </g>
      <!-- Domino 2 -->
      <g transform="translate(208, 340) rotate(14)">
        <rect x="-20" y="-96" width="40" height="96" rx="6" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
      <!-- Domino 3 -->
      <g transform="translate(314, 352) rotate(10)">
        <rect x="-24" y="-142" width="48" height="142" rx="7" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
      <!-- Domino 4 -->
      <g transform="translate(438, 362) rotate(7)">
        <rect x="-30" y="-194" width="60" height="194" rx="8" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Final Giant Domino: VIP Client Renewal Pillar wobbling -->
      <g transform="translate(604, 368) rotate(5)">
        <rect x="-46" y="-242" width="92" height="242" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
        <!-- Golden crown icon inside pillar -->
        <polygon points="-28,-132 -22,-176 -6,-152 0,-184 6,-152 22,-176 28,-132" fill="{pal["accent"]}"/>
        <rect x="-26" y="-114" width="52" height="10" rx="4" fill="{pal["cream"]}"/>
        <rect x="-20" y="-92" width="40" height="8" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Sweeping magnification arc tracing escalating cost -->
      <path d="M 106 232 Q 320 92 598 76" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 8"/>
      <polygon points="614,76 588,62 590,90" fill="{pal["accent"]}"/>
    ''')


def _s022_05(pal: dict) -> str:
    """N: domande sul vantaggio: Monday sunrise desk with ready report, checkmark & warm morning steam."""
    return wrap_svg(f'''
      <!-- Warm arched window pouring sunrise halo -->
      <path d="M 224 278 V 142 A 176 176 0 0 1 576 142 V 278 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      {halo(400, 184, 152, pal["accent"], 0.44, 0.16)}
      <!-- Rising sun disc -->
      <circle cx="400" cy="212" r="78" fill="{pal["accent"]}"/>
      <!-- Sunburst rays -->
      {"".join(
          f'<line x1="{400 + 96 * math.cos(math.radians(a)):.1f}" y1="{212 + 96 * math.sin(math.radians(a)):.1f}" '
          f'x2="{400 + 124 * math.cos(math.radians(a)):.1f}" y2="{212 + 124 * math.sin(math.radians(a)):.1f}" '
          f'stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>'
          for a in range(200, 350, 28)
      )}
      <!-- Wide warm desk foreground -->
      <rect x="64" y="274" width="672" height="22" rx="8" fill="{pal["cream"]}"/>
      <rect x="64" y="296" width="672" height="154" fill="{pal["shadow"]}" opacity="0.7"/>
      <!-- Left: Steaming Monday coffee cup -->
      <g transform="translate(132, 186)">
        <path d="M 14 28 L 82 28 L 72 86 Q 70 92 60 92 L 36 92 Q 26 92 24 86 Z" fill="{pal["cream"]}"/>
        <path d="M 80 38 Q 102 38 102 56 Q 102 74 78 74" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <ellipse cx="48" cy="94" rx="44" ry="8" fill="{pal["accent"]}"/>
        <path d="M 34 12 Q 28 0 36 -12" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M 58 12 Q 66 0 58 -12" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Center: Ready finished Monday report sheet -->
      <g transform="translate(316, 206)">
        <rect x="0" y="0" width="168" height="114" rx="10" fill="{pal["cream"]}"/>
        <rect x="22" y="24" width="84" height="10" rx="4" fill="{pal["accent"]}"/>
        <rect x="22" y="48" width="122" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
        <rect x="22" y="68" width="102" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.45"/>
        {checkmark(132, 82, 20, pal["accent"], pal["cream"])}
      </g>
      <!-- Right: open calendar with gleaming free morning arc -->
      <g transform="translate(556, 214)">
        <rect x="0" y="0" width="114" height="86" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <rect x="16" y="18" width="82" height="10" rx="4" fill="{pal["accent"]}"/>
        <rect x="16" y="40" width="34" height="28" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="62" y="40" width="36" height="28" rx="4" fill="{pal["accent"]}" opacity="0.35"/>
      </g>
    ''')


def _s022_06(pal: dict) -> str:
    """Ogni incontro deve far avanzare: drifting vague email envelope vs locked stepping stone & flag date."""
    return wrap_svg(f'''
      {split_divider(pal, 344, True, 44, 404)}
      <!-- LEFT: fading email envelope drifting into empty fog -->
      <g transform="translate(88, 128)" opacity="0.58">
        <path d="M 16 144 Q 90 112 164 144 Q 204 162 184 202 H 16 Z" fill="{pal["muted"]}" opacity="0.25"/>
        <g transform="translate(22, 46) rotate(-14)">
          <rect x="0" y="0" width="136" height="88" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
          <polyline points="0,4 68,52 136,4" fill="none" stroke="{pal["muted"]}" stroke-width="3.5"/>
        </g>
        <!-- Fading motion dashes -->
        <line x1="168" y1="68" x2="210" y2="54" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 7"/>
        <line x1="176" y1="92" x2="216" y2="82" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 7"/>
      </g>
      <!-- RIGHT: decisive stepping stones locking into pinned calendar date -->
      <g transform="translate(384, 72)">
        {halo(256, 134, 122, pal["accent"], 0.4, 0.14)}
        <!-- Three rising stepping blocks -->
        <rect x="20" y="246" width="84" height="36" rx="8" fill="{pal["cream"]}" opacity="0.68"/>
        <rect x="114" y="210" width="84" height="72" rx="8" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="208" y="168" width="98" height="114" rx="10" fill="{pal["accent"]}"/>
        <!-- Connecting upward arc -->
        <path d="M 62 226 Q 120 174 156 190 Q 202 142 256 146" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 6"/>
        <!-- Concrete calendar date tile with flag pinned on top -->
        <rect x="224" y="192" width="66" height="62" rx="8" fill="{pal["cream"]}"/>
        <rect x="224" y="192" width="66" height="18" rx="6" fill="{pal["shadow"]}"/>
        {checkmark(257, 232, 16, pal["accent"], pal["cream"])}
        <!-- Tall summit flag -->
        <line x1="257" y1="168" x2="257" y2="68" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="257,68 322,92 257,118" fill="{pal["cream"]}"/>
        {star4(178, 102, 12, pal["accent"])}
      </g>
    ''')


def _s022_07(pal: dict) -> str:
    """Bisogni impliciti ed espliciti: spreadsheet annoyance underwater vs glowing crystal urgency spire above."""
    return wrap_svg(f'''
      <!-- Waterline separating implicit (below) vs explicit (above) -->
      <rect x="0" y="244" width="800" height="206" fill="{pal["shadow"]}" opacity="0.64"/>
      <line x1="40" y1="244" x2="760" y2="244" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.58"/>
      <!-- LEFT BELOW: tangled spreadsheet annoyance -->
      <g transform="translate(96, 268)" opacity="0.7">
        <rect x="0" y="0" width="212" height="114" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        {"".join(f'<line x1="0" y1="{28 * i}" x2="212" y2="{28 * i}" stroke="{pal["muted"]}" stroke-width="1.5"/>' for i in range(1, 4))}
        {"".join(f'<line x1="{54 * i}" y1="0" x2="{54 * i}" y2="114" stroke="{pal["muted"]}" stroke-width="1.5"/>' for i in range(1, 4))}
        <line x1="22" y1="18" x2="188" y2="92" stroke="{pal["accent_soft"]}" stroke-width="4" opacity="0.7"/>
      </g>
      <!-- Rising transformation steps up through waterline -->
      <polyline points="296,312 372,262 436,214 522,162" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="372" cy="262" r="9" fill="{pal["soft"]}"/>
      <circle cx="436" cy="214" r="12" fill="{pal["cream"]}"/>
      <!-- RIGHT ABOVE: blazing explicit urgency crystal / iceberg peak -->
      <g transform="translate(556, 174)">
        {halo(0, -18, 134, pal["accent"], 0.45, 0.16)}
        <!-- Submerged base -->
        <polygon points="-98,70 98,70 64,174 -58,174" fill="{pal["muted"]}" opacity="0.38"/>
        <!-- Radiant explicit crystal peak above surface -->
        <polygon points="0,-128 96,70 -96,70" fill="{pal["cream"]}"/>
        <polygon points="0,-128 96,70 12,70" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-128" r="12" fill="{pal["accent"]}"/>
        {star4(-78, -56, 13, pal["cream"])}
        {star4(88, -32, 10, pal["accent"])}
      </g>
    ''')


def _s022_08(pal: dict) -> str:
    """Vantaggi e benefici veri: dim generic silent gears plugged straight into glowing night-factory solution."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: unrequested specs (silent motor dial + leaf waves dimmed) -->
      <g transform="translate(88, 128)" opacity="0.62">
        <rect x="0" y="0" width="188" height="196" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {gear(94, 98, 56, 42, 8, pal["muted"], pal["shadow"], pal["cream"])}
        <path d="M 38 42 Q 20 72 38 102" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <path d="M 150 42 Q 168 72 150 102" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Bold golden glowing power bridge connecting capability to exact need -->
      <path d="M 276 226 C 334 226 356 196 426 196" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="352" cy="211" r="18" fill="{pal["accent"]}"/>
      {star4(352, 211, 9, pal["cream"])}
      <!-- RIGHT: Night factory silhouette lit warmly beneath crescent moon -->
      <g transform="translate(426, 78)">
        {halo(162, 152, 146, pal["accent"], 0.36, 0.14)}
        <!-- Crescent moon -->
        <path d="M 256 26 A 32 32 0 1 0 288 76 A 24 24 0 1 1 256 26 Z" fill="{pal["cream"]}"/>
        <!-- Factory roofline -->
        <polygon points="12,298 12,174 88,128 88,174 168,128 168,174 248,128 248,298"
                 fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <!-- Lit bright factory windows running smoothly -->
        {"".join(f'<rect x="{38 + i * 68}" y="206" width="44" height="44" rx="5" fill="{pal["accent"]}"/>' for i in range(3))}
        {checkmark(132, 128, 24, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s022_09(pal: dict) -> str:
    """Prevenire le obiezioni: golden trajectory lifting cleanly over barrier wall atop stepped value foundation."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall heavy barrier wall (price objection) -->
      <rect x="406" y="186" width="48" height="190" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <line x1="406" y1="234" x2="454" y2="234" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="406" y1="282" x2="454" y2="282" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="406" y1="330" x2="454" y2="330" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Dead blunt arrow colliding into wall (dimmed) -->
      <g opacity="0.45">
        <line x1="194" y1="276" x2="388" y2="276" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="6 6"/>
        <line x1="382" y1="262" x2="398" y2="290" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="398" y1="262" x2="382" y2="290" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- Stepped golden foundation blocks built BEFORE presenting -->
      <rect x="92" y="330" width="66" height="46" rx="6" fill="{pal["soft"]}"/>
      <rect x="166" y="294" width="66" height="82" rx="6" fill="{pal["cream"]}" opacity="0.72"/>
      <rect x="240" y="252" width="66" height="124" rx="6" fill="{pal["cream"]}"/>
      <!-- Effortless golden arc vaulting cleanly over the objection wall -->
      <path d="M 122 318 C 228 62 478 46 618 228" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <!-- Target destination behind wall -->
      {halo(632, 248, 72, pal["accent"], 0.45, 0.16)}
      <circle cx="632" cy="248" r="36" fill="{pal["accent"]}"/>
      {checkmark(632, 248, 22, pal["accent"], pal["cream"])}
      {star4(388, 92, 13, pal["cream"])}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 6 — Supercommunicators (Charles Duhigg) — 9 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s006_01(pal: dict) -> str:
    """Tre tipi di conversazione: three distinct mode rings (gear/heart/nodes) & mismatched notepad vs heart."""
    return wrap_svg(f'''
      <!-- Top row: 3 iconic conversation mode rings -->
      <g transform="translate(198, 128)">
        {halo(0, 0, 66, pal["cream"], 0.35, 0.1)}
        {gear(0, 0, 32, 23, 8, pal["cream"], pal["bg_dark"], pal["accent"])}
      </g>
      <g transform="translate(400, 114)">
        {halo(0, 0, 74, pal["accent"], 0.5, 0.18)}
        <path d="M 0 28 C -34 4 -36 -24 -14 -28 C -5 -30 -1 -22 0 -16 C 1 -22 5 -30 14 -28 C 36 -24 34 4 0 28 Z" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(602, 128)">
        {halo(0, 0, 66, pal["cream"], 0.35, 0.1)}
        <circle cx="-18" cy="12" r="11" fill="{pal["cream"]}"/>
        <circle cx="18" cy="12" r="11" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-16" r="11" fill="{pal["accent_soft"]}"/>
        <line x1="-18" y1="12" x2="0" y2="-16" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="18" y1="12" x2="0" y2="-16" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="-18" y1="12" x2="18" y2="12" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Lower story scene: separated emotional bubble & rigid checklist pad -->
      {floor_band(pal, 386)}
      <!-- Left: warm hurt/seeking empathy cloud drifting away -->
      <g transform="translate(216, 286)">
        <rect x="-78" y="-36" width="156" height="72" rx="34" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <path d="M 0 18 C -20 2 -22 -14 -9 -18 C -3 -19 -1 -14 0 -10 C 1 -14 3 -19 9 -18 C 22 -14 20 2 0 18 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Mismatch jagged divide spark between them -->
      <line x1="400" y1="242" x2="400" y2="334" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      <line x1="382" y1="274" x2="418" y2="306" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
      <line x1="418" y1="274" x2="382" y2="306" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
      <!-- Right: cold practical checklist notepad & pen -->
      <g transform="translate(524, 244)">
        <rect x="0" y="0" width="128" height="96" rx="10" fill="{pal["cream"]}"/>
        {"".join(f'<rect x="18" y="{18 + i * 24}" width="14" height="14" rx="3" fill="{pal["shadow"]}"/>'
                 f'<line x1="42" y1="{25 + i * 24}" x2="106" y2="{25 + i * 24}" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>'
                 for i in range(3))}
      </g>
    ''')


def _s006_02(pal: dict) -> str:
    """Il principio della corrispondenza: doctor charts vs patient fear wave locked into harmonic phase."""
    wave_a = " ".join(f"{160 + i * 8},{224 + 42 * math.sin(i * 0.24):.1f}" for i in range(61))
    wave_b = " ".join(f"{160 + i * 8},{224 + 42 * math.sin(i * 0.24 + (0 if i > 30 else 2.2)):.1f}" for i in range(61))
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle grid backdrop -->
      {"".join(f'<line x1="160" y1="{y}" x2="640" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" opacity="0.18"/>' for y in range(114, 340, 44))}
      <!-- Left out-of-phase dim chart zone vs right synced golden glow -->
      {halo(526, 224, 134, pal["accent"], 0.4, 0.14)}
      <!-- Twin harmonic sinusoidal waves converging into phase lock -->
      <polyline points="{wave_a}" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <polyline points="{wave_b}" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Left: Doctor icon + stacked data bars -->
      <g transform="translate(86, 152)">
        <rect x="0" y="0" width="84" height="148" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="18" y="96" width="12" height="32" rx="2" fill="{pal["muted"]}"/>
        <rect x="36" y="72" width="12" height="56" rx="2" fill="{pal["cream"]}"/>
        <rect x="54" y="48" width="12" height="80" rx="2" fill="{pal["cream"]}"/>
        <circle cx="42" cy="24" r="10" fill="{pal["cream"]}"/>
      </g>
      <!-- Right: Warm shield-heart emblem locking both waves -->
      <g transform="translate(672, 224)">
        <path d="M -38 -48 H 38 V 8 Q 0 58 -38 8 Z" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <path d="M 0 18 C -20 2 -22 -14 -9 -18 C -3 -19 -1 -14 0 -10 C 1 -14 3 -19 9 -18 C 22 -14 20 2 0 18 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Phase lock milestone ring -->
      <circle cx="412" cy="224" r="18" fill="{pal["accent"]}"/>
      {checkmark(412, 224, 18, pal["accent"], pal["cream"])}
    ''')


def _s006_03(pal: dict) -> str:
    """Ripeti per verificare: circular listening loop calming two partners beside rising bar graph."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle rising price bar chart behind -->
      <g opacity="0.28">
        <rect x="328" y="290" width="28" height="86" rx="4" fill="{pal["muted"]}"/>
        <rect x="374" y="252" width="28" height="124" rx="4" fill="{pal["muted"]}"/>
        <rect x="420" y="212" width="28" height="164" rx="4" fill="{pal["accent"]}"/>
      </g>
      <!-- Twin partner silhouettes -->
      {figure(176, 172, pal["cream"], 0.9)}
      {figure(624, 172, pal["accent"], 0.9)}
      <!-- Central golden circular echo-loop (ask -> listen -> reflect -> confirm) -->
      {halo(400, 184, 118, pal["accent"], 0.36, 0.12)}
      <path d="M 316 144 A 96 96 0 0 1 484 144" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="496,154 470,152 486,128" fill="{pal["cream"]}"/>
      <path d="M 484 224 A 96 96 0 0 1 316 224" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="304,214 330,216 314,240" fill="{pal["accent"]}"/>
      <!-- Crisp verification checkmark at heart of loop -->
      <circle cx="400" cy="184" r="36" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      {checkmark(400, 184, 24, pal["accent"], pal["cream"])}
    ''')


def _s006_04(pal: dict) -> str:
    """Le domande profonde: identical dim business cards left vs glowing lantern aperitivo dialogue."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Background dimmed stack of flat business cards -->
      <g transform="translate(86, 148)" opacity="0.48">
        <rect x="0" y="0" width="136" height="82" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="18" y="18" width="136" height="82" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="36" y="36" width="136" height="82" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="60" y1="68" x2="146" y2="68" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="60" y1="88" x2="118" y2="88" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Foreground hero: twin aperitivo glasses flanking radiant inner spark lantern -->
      <g transform="translate(492, 236)">
        {halo(0, -82, 142, pal["accent"], 0.42, 0.16)}
        <!-- High round table top -->
        <ellipse cx="0" cy="108" rx="154" ry="18" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="-12" y="122" width="24" height="58" fill="{pal["shadow"]}"/>
        <!-- Left stemmed glass -->
        <path d="M -116 4 L -62 4 L -89 54 Z" fill="{pal["cream"]}" opacity="0.9"/>
        <line x1="-89" y1="54" x2="-89" y2="104" stroke="{pal["cream"]}" stroke-width="5"/>
        <ellipse cx="-89" cy="104" rx="22" ry="5" fill="{pal["cream"]}"/>
        <!-- Right stemmed glass -->
        <path d="M 62 4 L 116 4 L 89 54 Z" fill="{pal["accent"]}" opacity="0.92"/>
        <line x1="89" y1="54" x2="89" y2="104" stroke="{pal["cream"]}" stroke-width="5"/>
        <ellipse cx="89" cy="104" rx="22" ry="5" fill="{pal["cream"]}"/>
        <!-- Radiant inner glow orb rising deep between glasses -->
        <circle cx="0" cy="-78" r="46" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-78" r="24" fill="{pal["cream"]}"/>
        {star4(-78, -144, 14, pal["cream"])}
        {star4(86, -124, 12, pal["accent"])}
        {star4(0, -166, 16, pal["accent"])}
      </g>
    ''')


def _s006_05(pal: dict) -> str:
    """Nei conflitti c'entra l'identità: town map unfolded reconciling bicycle wheel & shopfront awning."""
    return wrap_svg(f'''
      <!-- Unfolded city map centerpiece -->
      <polygon points="104,244 268,204 532,228 696,192 696,368 532,398 268,374 104,404"
               fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <!-- Curved bike lane flowing peacefully across the map -->
      <path d="M 136 336 C 276 286 424 334 664 262" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <path d="M 136 336 C 276 286 424 334 664 262" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="10 10"/>
      <!-- Fold crease lines -->
      <line x1="268" y1="204" x2="268" y2="374" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.24"/>
      <line x1="532" y1="228" x2="532" y2="398" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.24"/>
      <!-- Upper pair of respected identity emblems bridged by shared halo -->
      {halo(400, 118, 126, pal["accent"], 0.36, 0.12)}
      <!-- Left: shopfront awning emblem -->
      <g transform="translate(216, 86)">
        <rect x="0" y="28" width="96" height="62" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <polygon points="-8,28 104,28 90,0 6,0" fill="{pal["accent"]}"/>
        <rect x="34" y="48" width="28" height="42" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Right: minimalist bicycle wheel emblem -->
      <g transform="translate(526, 132)">
        <circle cx="0" cy="0" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
        <circle cx="0" cy="0" r="10" fill="{pal["accent"]}"/>
        {"".join(
            f'<line x1="0" y1="0" x2="{42 * math.cos(math.radians(a)):.1f}" y2="{42 * math.sin(math.radians(a)):.1f}" '
            f'stroke="{pal["muted"]}" stroke-width="2"/>' for a in range(0, 360, 45)
        )}
      </g>
      <!-- Shared respect bridge connecting both emblems -->
      <path d="M 326 128 Q 400 84 470 128" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      {checkmark(400, 108, 18, pal["accent"], pal["cream"])}
    ''')


def _s006_06(pal: dict) -> str:
    """Fai notare gli obiettivi di ciascuno: evening listening armchair & moon vs daytime calendar grid."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True, 44, 406)}
      <!-- LEFT: Stasera — calm listening armchair under crescent moon -->
      <g transform="translate(88, 72)">
        {halo(122, 118, 112, pal["accent"], 0.4, 0.14)}
        <path d="M 106 42 A 30 30 0 1 0 138 92 A 22 22 0 1 1 106 42 Z" fill="{pal["cream"]}"/>
        <!-- Cozy armchair silhouette -->
        <rect x="42" y="148" width="160" height="96" rx="22" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <rect x="22" y="198" width="42" height="76" rx="14" fill="{pal["accent"]}"/>
        <rect x="180" y="198" width="42" height="76" rx="14" fill="{pal["accent"]}"/>
        <rect x="48" y="230" width="148" height="44" rx="10" fill="{pal["cream"]}"/>
        <!-- Calm soft pause dots -->
        <circle cx="96" cy="196" r="8" fill="{pal["cream"]}"/>
        <circle cx="148" cy="196" r="8" fill="{pal["cream"]}"/>
      </g>
      <!-- Center pause / agreement pill crossing divider -->
      <rect x="372" y="188" width="56" height="74" rx="16" fill="{pal["accent"]}"/>
      <rect x="387" y="206" width="9" height="38" rx="4" fill="{pal["cream"]}"/>
      <rect x="404" y="206" width="9" height="38" rx="4" fill="{pal["cream"]}"/>
      <!-- RIGHT: Domani — sunlit crisp schedule calendar -->
      <g transform="translate(492, 92)">
        <circle cx="116" cy="36" r="26" fill="{pal["accent"]}" opacity="0.9"/>
        <rect x="16" y="88" width="200" height="178" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="16" y="88" width="200" height="38" rx="12" fill="{pal["cream"]}"/>
        {"".join(
            f'<rect x="{38 + c * 56}" y="{146 + r * 48}" width="42" height="32" rx="6" '
            f'fill="{pal["accent"] if (r == 0 and c == 1) else pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>'
            for r in range(2) for c in range(3)
        )}
      </g>
    ''')


def _s006_07(pal: dict) -> str:
    """Ascolta le emozioni che passano dal tono: video call calm mask above vs drooping tired waveform below."""
    wave = " ".join(
        f"{172 + i * 10},{334 + (22 if i < 16 else 8) * math.sin(i * 0.45) + (18 if i > 24 else 0):.1f}"
        for i in range(47)
    )
    return wrap_svg(f'''
      <!-- Laptop monitor frame -->
      <rect x="176" y="54" width="448" height="232" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Camera indicator -->
      <circle cx="400" cy="70" r="4" fill="{pal["accent"]}"/>
      <!-- Inside call: flat composed shoulders + neat mask face -->
      <g transform="translate(400, 178)">
        <circle cx="0" cy="-26" r="38" fill="{pal["cream"]}" opacity="0.9"/>
        <path d="M -78 86 V 48 A 78 44 0 0 1 78 48 V 86 Z" fill="{pal["muted"]}" opacity="0.72"/>
        <!-- Flat polite mask mouth -->
        <line x1="-16" y1="-14" x2="16" y2="-14" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="-13" cy="-34" r="4" fill="{pal["shadow"]}"/>
        <circle cx="13" cy="-34" r="4" fill="{pal["shadow"]}"/>
      </g>
      <!-- Low glowing battery bar tucked right side inside call -->
      <g transform="translate(534, 96)">
        <rect x="0" y="0" width="56" height="28" rx="5" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <rect x="56" y="8" width="6" height="12" rx="2" fill="{pal["accent"]}"/>
        <rect x="6" y="6" width="14" height="16" rx="2" fill="{pal["accent"]}"/>
      </g>
      <!-- Laptop base -->
      <polygon points="124,286 676,286 646,304 154,304" fill="{pal["cream"]}"/>
      <!-- Underneath screen: revealed emotional voice waveform fading low -->
      {halo(526, 356, 86, pal["accent"], 0.42, 0.14)}
      <polyline points="{wave}" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Warm gentle ear / listening arc catching the true tone -->
      <path d="M 656 322 A 28 28 0 0 1 656 378" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 672 308 A 46 46 0 0 1 672 392" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s006_08(pal: dict) -> str:
    """La vulnerabilità reciproca apre la fiducia: leader lowers frosted shield, 3 peers mirror & link puzzle nodes."""
    peers = [(192, 168), (192, 294), (608, 168), (608, 294)]
    lines = "".join(
        f'<line x1="400" y1="226" x2="{px}" y2="{py}" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>'
        for px, py in peers
    )
    nodes = "".join(
        f'<g>'
        f'<rect x="{px - 42}" y="{py - 32}" width="84" height="64" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
        f'<circle cx="{px}" cy="{py}" r="14" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
        f'</g>'
        for i, (px, py) in enumerate(peers)
    )
    return wrap_svg(f'''
      <!-- Soft connecting ring -->
      <circle cx="400" cy="226" r="196" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="5 9" opacity="0.2"/>
      {halo(400, 226, 114, pal["accent"], 0.45, 0.16)}
      {lines}
      {nodes}
      <!-- Center leader with open honest heart/puzzle tile lowered -->
      <rect x="336" y="156" width="128" height="118" rx="22" fill="{pal["cream"]}"/>
      <!-- Missing notch clearly visible (authentic doubt shared) -->
      <circle cx="400" cy="198" r="24" fill="{pal["accent"]}"/>
      <circle cx="400" cy="198" r="10" fill="{pal["cream"]}"/>
      <!-- Lowered translucent pane lying calmly underneath -->
      <rect x="328" y="290" width="144" height="16" rx="6" fill="{pal["muted"]}" opacity="0.65"/>
      {star4(400, 96, 16, pal["accent"])}
      {star4(328, 124, 10, pal["cream"])}
      {star4(472, 124, 10, pal["cream"])}
    ''')


def _s006_09(pal: dict) -> str:
    """La risata segnala connessione, non solo battute: twin warm smile-wave arcs melting rigid wall behind."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Dimmed rigid diagonal walls curving softly away -->
      <path d="M 106 86 Q 178 226 106 366" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.45"/>
      <path d="M 694 86 Q 622 226 694 366" fill="none" stroke="{pal["muted"]}" stroke-width="4" opacity="0.45"/>
      <!-- Negotiation desk with contract folders calm below -->
      <rect x="192" y="286" width="416" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="268" y="268" width="96" height="18" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="436" y="268" width="96" height="18" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Two figures leaning warmly across -->
      {figure(236, 162, pal["cream"], 0.88)}
      {figure(564, 162, pal["accent"], 0.88)}
      <!-- Joyful interlocking concentric smile-wave ribbons between them -->
      {halo(400, 174, 118, pal["accent"], 0.36, 0.14)}
      <path d="M 304 176 Q 400 248 496 176" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <path d="M 326 154 Q 400 212 474 154" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 352 132 Q 400 172 448 132" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Warm floating resonance sparks -->
      <circle cx="364" cy="96" r="8" fill="{pal["cream"]}"/>
      <circle cx="400" cy="78" r="11" fill="{pal["accent"]}"/>
      <circle cx="436" cy="96" r="8" fill="{pal["cream"]}"/>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 28 — Vendere è umano (Daniel H. Pink) — 9 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s028_01(pal: dict) -> str:
    """Vendiamo tutti, ogni giorno: triptych of everyday persuaders linked by one golden thread."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- One continuous golden persuasion thread linking all three panels -->
      <path d="M 104 214 Q 264 96 400 214 Q 536 332 696 196" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 8"/>
      <!-- Panel 1: Teacher sparking a classroom board -->
      <g transform="translate(88, 92)">
        <rect x="0" y="0" width="176" height="224" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="22" y="28" width="132" height="78" rx="6" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <circle cx="88" cy="66" r="20" fill="{pal["accent"]}"/>
        {star4(88, 66, 10, pal["cream"])}
        <circle cx="88" cy="148" r="18" fill="{pal["cream"]}"/>
        <path d="M 56 206 V 188 A 32 32 0 0 1 120 188 V 206 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Panel 2: Doctor guiding balanced health dial -->
      <g transform="translate(312, 74)">
        {halo(88, 128, 108, pal["accent"], 0.36, 0.14)}
        <rect x="0" y="0" width="176" height="242" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <!-- Minimalist cross + heart pulse -->
        <rect x="74" y="34" width="28" height="74" rx="6" fill="{pal["cream"]}"/>
        <rect x="51" y="57" width="74" height="28" rx="6" fill="{pal["cream"]}"/>
        <circle cx="88" cy="166" r="18" fill="{pal["accent"]}"/>
        <path d="M 56 224 V 206 A 32 32 0 0 1 120 206 V 224 Z" fill="{pal["accent"]}"/>
      </g>
      <!-- Panel 3: Colleague launching paper-plane idea -->
      <g transform="translate(536, 92)">
        <rect x="0" y="0" width="176" height="224" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <polygon points="34,78 142,36 104,116 86,84" fill="{pal["accent"]}"/>
        <line x1="86" y1="84" x2="142" y2="36" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="88" cy="148" r="18" fill="{pal["cream"]}"/>
        <path d="M 56 206 V 188 A 32 32 0 0 1 120 188 V 206 Z" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s028_02(pal: dict) -> str:
    """Sintonia: forehead perspective metaphor using asymmetric three-prong comb glyph mirrored outward."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True, 44, 406)}
      <!-- LEFT: high-power silhouette facing inward only (unreadable from outside) -->
      <g transform="translate(106, 96)" opacity="0.72">
        <circle cx="96" cy="112" r="68" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Small crown marking status -->
        <polygon points="62,48 70,18 96,36 122,18 130,48" fill="{pal["muted"]}"/>
        <!-- Asymmetric three-bar shape drawn backwards (self-oriented) -->
        <g transform="translate(80, 74)">
          <rect x="28" y="0" width="8" height="44" rx="3" fill="{pal["cream"]}" opacity="0.65"/>
          <rect x="0" y="0" width="32" height="8" rx="3" fill="{pal["cream"]}" opacity="0.65"/>
          <rect x="6" y="18" width="26" height="8" rx="3" fill="{pal["cream"]}" opacity="0.65"/>
          <rect x="0" y="36" width="32" height="8" rx="3" fill="{pal["cream"]}" opacity="0.65"/>
        </g>
        <!-- Eye arrow bouncing back toward self -->
        <path d="M 42 204 A 54 54 0 0 1 150 204" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
      </g>
      <!-- RIGHT: attuned figure flipping perspective clearly toward the observer -->
      <g transform="translate(494, 96)">
        {halo(96, 112, 114, pal["accent"], 0.44, 0.16)}
        <circle cx="96" cy="112" r="68" fill="{pal["cream"]}"/>
        <!-- Clear forward-facing three-bar glyph oriented for the listener -->
        <g transform="translate(78, 90)">
          <rect x="0" y="0" width="8" height="44" rx="3" fill="{pal["accent"]}"/>
          <rect x="0" y="0" width="36" height="8" rx="3" fill="{pal["accent"]}"/>
          <rect x="0" y="18" width="28" height="8" rx="3" fill="{pal["accent"]}"/>
          <rect x="0" y="36" width="36" height="8" rx="3" fill="{pal["accent"]}"/>
        </g>
        <!-- Luminous sightline projecting cleanly outward toward viewer -->
        <line x1="96" y1="196" x2="96" y2="236" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="96" cy="248" r="16" fill="{pal["accent"]}"/>
        {checkmark(96, 248, 16, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s028_03(pal: dict) -> str:
    """Gli ambiversi vendono meglio: bell curve chart crowning balanced listening/speaking headset peak."""
    curve = " ".join(
        f"{96 + i * 12},{346 - 216 * math.exp(-((i - 25) ** 2) / 145):.1f}"
        for i in range(51)
    )
    fill_pts = f"96,346 {curve} 696,346"
    return wrap_svg(f'''
      {floor_band(pal, 346)}
      <!-- Bell curve area & glowing outline -->
      <polygon points="{fill_pts}" fill="{pal["accent"]}" opacity="0.16"/>
      <polyline points="{curve}" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Left edge: muted quiet dot -->
      <g transform="translate(128, 286)" opacity="0.55">
        <rect x="-12" y="-22" width="24" height="36" rx="12" fill="{pal["muted"]}"/>
        <line x1="-22" y1="10" x2="22" y2="-18" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Right edge: blaring loud megaphone -->
      <g transform="translate(668, 282)" opacity="0.58">
        <polygon points="-24,-6 14,-24 14,16 -24,0" fill="{pal["muted"]}"/>
        <line x1="22" y1="-22" x2="36" y2="-32" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="24" y1="-4" x2="42" y2="-4" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="22" y1="14" x2="36" y2="24" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Center Peak: Balanced Ambivert Halo + headset + speak/listen waves -->
      {halo(396, 128, 86, pal["accent"], 0.48, 0.2)}
      <line x1="396" y1="176" x2="396" y2="346" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      <circle cx="396" cy="128" r="46" fill="{pal["accent"]}"/>
      <!-- Minimalist dual headset arc inside peak badge -->
      <path d="M 370 132 A 26 26 0 0 1 422 132" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <rect x="364" y="128" width="12" height="22" rx="5" fill="{pal["cream"]}"/>
      <rect x="416" y="128" width="12" height="22" rx="5" fill="{pal["cream"]}"/>
      <!-- Equal speak/listen dots flanking center -->
      <circle cx="322" cy="128" r="7" fill="{pal["cream"]}"/>
      <circle cx="470" cy="128" r="7" fill="{pal["cream"]}"/>
      {star4(396, 56, 14, pal["cream"])}
    ''')


def _s028_04(pal: dict) -> str:
    """Galleggiare tra i no: rigid boxed mirror vs open doorway framing calm strategy gears & checkmarks."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True, 44, 406)}
      <!-- LEFT: stiff silhouette boxed inside rigid mirror reflection -->
      <g transform="translate(106, 96)" opacity="0.62">
        <rect x="14" y="14" width="172" height="226" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="8"/>
        <circle cx="100" cy="96" r="24" fill="{pal["muted"]}"/>
        <rect x="74" y="128" width="52" height="84" rx="10" fill="{pal["muted"]}"/>
        <!-- Harsh diagonal reflection bars -->
        <line x1="28" y1="54" x2="88" y2="20" stroke="{pal["cream"]}" stroke-width="3" opacity="0.28"/>
        <line x1="112" y1="224" x2="170" y2="188" stroke="{pal["cream"]}" stroke-width="3" opacity="0.28"/>
      </g>
      <!-- RIGHT: open doorway revealing branching preparation plan & checkmarks -->
      <g transform="translate(476, 84)">
        {halo(122, 134, 132, pal["accent"], 0.4, 0.14)}
        <!-- Open glowing frame -->
        <rect x="16" y="16" width="212" height="248" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4.5"/>
        <!-- Stepping gears turning anxiety into motion -->
        {gear(86, 102, 34, 24, 8, pal["cream"], pal["shadow"], pal["accent"])}
        {gear(148, 132, 26, 18, 7, pal["accent"], pal["shadow"], pal["cream"])}
        <!-- Two concrete action checkmark bars -->
        <rect x="46" y="182" width="152" height="24" rx="10" fill="{pal["bg_mid"]}"/>
        {checkmark(62, 194, 11, pal["accent"], pal["cream"])}
        <line x1="84" y1="194" x2="180" y2="194" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="46" y="218" width="152" height="24" rx="10" fill="{pal["bg_mid"]}"/>
        {checkmark(62, 230, 11, pal["accent"], pal["cream"])}
        <line x1="84" y1="230" x2="164" y2="230" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def _s028_05(pal: dict) -> str:
    """Chiarezza: trovare il problema giusto: lens bypassing wrong oversized wrench to highlight exact key."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Blurred background store shelves packed with spec boxes -->
      <g opacity="0.34">
        {"".join(
            f'<rect x="{88 + c * 92}" y="{64 + r * 62}" width="68" height="44" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>'
            for r in range(2) for c in range(7)
        )}
      </g>
      <!-- Left: oversized wrong wrench dimmed & crossed out -->
      <g transform="translate(152, 256) rotate(-22)" opacity="0.52">
        <rect x="0" y="-12" width="136" height="24" rx="8" fill="{pal["muted"]}"/>
        <circle cx="0" cy="0" r="28" fill="{pal["muted"]}"/>
        <rect x="-32" y="-12" width="28" height="24" fill="{pal["bg_dark"]}"/>
        <line x1="20" y1="-44" x2="108" y2="44" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Right hero: crisp magnifying glass spotlighting exact hexagonal key into lock -->
      <g transform="translate(526, 232)">
        {halo(0, 0, 134, pal["accent"], 0.45, 0.16)}
        <!-- Lock cylinder -->
        <rect x="44" y="-44" width="96" height="88" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <polygon points="92,-16 112,-4 112,18 92,30 72,18 72,-4" fill="{pal["accent"]}"/>
        <!-- Exact matching golden key -->
        <rect x="-78" y="-10" width="122" height="20" rx="6" fill="{pal["accent"]}"/>
        <circle cx="-78" cy="0" r="26" fill="none" stroke="{pal["cream"]}" stroke-width="8"/>
        <!-- Magnifying lens framing exact fit -->
        <circle cx="-6" cy="0" r="96" fill="{pal["cream"]}" fill-opacity="0.06" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="62" y1="68" x2="122" y2="128" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      </g>
      <!-- Three luminous diagnostic dots curving toward lock -->
      <circle cx="318" cy="192" r="9" fill="{pal["cream"]}"/>
      <circle cx="352" cy="176" r="11" fill="{pal["accent_soft"]}"/>
      <circle cx="388" cy="168" r="13" fill="{pal["accent"]}"/>
    ''')


def _s028_06(pal: dict) -> str:
    """Servire, non manipolare: towering expensive engine replacement vs honest single tightened bolt & referrals."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 392, True, 44, 406)}
      <!-- LEFT: overpriced replacement stack looming over car -->
      <g transform="translate(88, 92)" opacity="0.68">
        <!-- Towering stacked price bars -->
        <rect x="196" y="42" width="46" height="218" rx="6" fill="{pal["muted"]}"/>
        <rect x="140" y="96" width="46" height="164" rx="6" fill="{pal["muted"]}" opacity="0.72"/>
        <!-- Heavy crate engine hanging ominously -->
        <rect x="12" y="34" width="112" height="86" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="68" y1="0" x2="68" y2="34" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Simple car silhouette underneath -->
        <path d="M 10 248 L 28 214 H 104 L 122 248 Z" fill="{pal["cream"]}" opacity="0.55"/>
        <circle cx="38" cy="250" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="94" cy="250" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: honest mechanic tightening one gleaming bolt + 3 referral circles returning -->
      <g transform="translate(448, 86)">
        {halo(134, 148, 128, pal["accent"], 0.44, 0.16)}
        <!-- Large crisp hex bolt centered -->
        <polygon points="134,92 178,118 178,168 134,194 90,168 90,118" fill="{pal["accent"]}"/>
        <circle cx="134" cy="143" r="20" fill="{pal["cream"]}"/>
        <!-- Sleek wrench gripping bolt -->
        <g transform="translate(134, 143) rotate(-32)">
          <rect x="24" y="-12" width="132" height="24" rx="8" fill="{pal["cream"]}"/>
          <circle cx="152" cy="0" r="14" fill="{pal["shadow"]}"/>
        </g>
        <!-- Three warm referral nodes radiating right back -->
        <path d="M 52 242 Q 134 294 216 242" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
        <circle cx="52" cy="242" r="18" fill="{pal["cream"]}"/>
        <circle cx="134" cy="266" r="20" fill="{pal["accent"]}"/>
        <circle cx="216" cy="242" r="18" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s028_07(pal: dict) -> str:
    """Il pitch in forma di domanda: stage podium projecting single giant question-arc lighting audience bulbs."""
    return wrap_svg(f'''
      <!-- Twin stage spotlights crossing softly -->
      <polygon points="96,0 246,0 448,376 226,376" fill="{pal["cream"]}" opacity="0.06"/>
      {floor_band(pal, 376)}
      <!-- Debate podium on left -->
      <g transform="translate(114, 212)">
        <rect x="24" y="34" width="84" height="130" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <polygon points="0,12 132,12 118,38 14,38" fill="{pal["cream"]}"/>
        <rect x="52" y="64" width="28" height="44" rx="4" fill="{pal["accent"]}"/>
        <!-- Tiny discarded list scroll off side -->
        <rect x="-46" y="136" width="52" height="22" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
      </g>
      <!-- Single giant luminous question arc projecting across the room -->
      {halo(378, 134, 108, pal["accent"], 0.42, 0.14)}
      <path d="M 332 94 A 46 46 0 1 1 398 134 C 382 146 378 162 378 178"
            fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <circle cx="378" cy="206" r="9" fill="{pal["accent"]}"/>
      <!-- Right: audience silhouettes lit up by individual glowing spark bulbs -->
      <g transform="translate(466, 218)">
        {"".join(
            f'<g transform="translate({x}, {y})">'
            f'<circle cx="0" cy="-34" r="10" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
            f'<circle cx="0" cy="0" r="16" fill="{pal["cream"]}"/>'
            f'<path d="M -24 58 V 36 A 24 24 0 0 1 24 36 V 58 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
            f'</g>'
            for i, (x, y) in enumerate([(44, 96), (118, 72), (192, 96), (82, 22), (156, 22)])
        )}
      </g>
    ''')


def _s028_08(pal: dict) -> str:
    """Improvvisa con il "sì, e...": paper plane stopped by brick wall vs stacked collaborative launch blocks."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 384, True, 44, 406)}
      <!-- LEFT: "Sì, ma..." idea blocked flat against brick wall -->
      <g transform="translate(68, 128)" opacity="0.62">
        <!-- Heavy brick barrier wall -->
        <rect x="196" y="34" width="66" height="214" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<line x1="196" y1="{72 + i * 42}" x2="262" y2="{72 + i * 42}" stroke="{pal["muted"]}" stroke-width="2.5"/>' for i in range(4))}
        <!-- Crumpled dropped plane -->
        <g transform="translate(86, 178) rotate(22)">
          <polygon points="0,0 78,-14 54,32 42,10" fill="{pal["muted"]}"/>
        </g>
        <path d="M 16 118 Q 108 118 178 148" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
      </g>
      <!-- RIGHT: "Sì, e..." collaborative stepping blocks lifting straight toward launch -->
      <g transform="translate(426, 86)">
        {halo(186, 138, 132, pal["accent"], 0.4, 0.14)}
        <!-- Three interlocking escalating blocks -->
        <rect x="16" y="218" width="92" height="72" rx="10" fill="{pal["cream"]}"/>
        <rect x="114" y="156" width="92" height="134" rx="10" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="212" y="92" width="92" height="198" rx="10" fill="{pal["accent"]}"/>
        <!-- Plus emblem joining blocks smoothly -->
        <circle cx="112" cy="184" r="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="103" y1="184" x2="121" y2="184" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="112" y1="175" x2="112" y2="193" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Glowing paper plane soaring free upward -->
        <polygon points="212,62 322,12 276,94 258,64" fill="{pal["cream"]}"/>
        {star4(178, 52, 13, pal["accent"])}
      </g>
    ''')


def _s028_09(pal: dict) -> str:
    """Offri una via d'uscita chiara: ominous fear pamphlet left vs clear campus map, clock & lit clinic door."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 336, True, 44, 406)}
      <!-- LEFT: ominous fear brochure with no direction -->
      <g transform="translate(88, 106)" opacity="0.62">
        <rect x="0" y="0" width="166" height="224" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Jagged storm cloud inside pamphlet -->
        <path d="M 42 98 A 26 26 0 0 1 88 78 A 32 32 0 0 1 132 98 Z" fill="{pal["muted"]}"/>
        <polygon points="86,104 68,144 92,144 78,184 114,132 88,132" fill="{pal["accent"]}" opacity="0.7"/>
      </g>
      <!-- RIGHT: clear campus map with dotted path, rounded clock & inviting clinic cross door -->
      <g transform="translate(382, 74)">
        {halo(182, 152, 146, pal["accent"], 0.36, 0.14)}
        <rect x="0" y="0" width="356" height="264" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Campus paths -->
        <rect x="28" y="34" width="104" height="62" rx="8" fill="{pal["bg_mid"]}"/>
        <rect x="28" y="168" width="104" height="62" rx="8" fill="{pal["bg_mid"]}"/>
        <!-- Glowing dotted route straight to clinic -->
        <path d="M 68 134 C 138 134 156 184 222 184 H 254" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-dasharray="10 10" stroke-linecap="round"/>
        <circle cx="68" cy="134" r="14" fill="{pal["cream"]}"/>
        <!-- Clock landmark top right -->
        <circle cx="294" cy="64" r="34" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <line x1="294" y1="64" x2="294" y2="42" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="294" y1="64" x2="312" y2="72" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Welcoming clinic doorway with crisp cross emblem -->
        <rect x="258" y="134" width="70" height="98" rx="10" fill="{pal["accent"]}"/>
        <rect x="286" y="158" width="14" height="46" rx="3" fill="{pal["cream"]}"/>
        <rect x="270" y="174" width="46" height="14" rx="3" fill="{pal["cream"]}"/>
      </g>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# BOOK 12 — Non dividere mai la differenza (Chris Voss) — 10 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s012_01(pal: dict) -> str:
    """Empatia tattica: heavy pressure anvil cradled by warm calm acoustic arc instead of legal shield."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Caller feeling heavy pressure weight pressing shoulders down -->
      <g transform="translate(216, 108)">
        <!-- Pressure weight block hovering above -->
        <path d="M -52 14 L 52 14 L 66 64 L -66 64 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="-22" y1="74" x2="-22" y2="96" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="0" y1="74" x2="0" y2="104" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="22" y1="74" x2="22" y2="96" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      {figure(216, 232, pal["cream"], 0.78)}
      <!-- Right: Calm listener sending gentle cradling halo arc under the weight -->
      {halo(576, 236, 98, pal["accent"], 0.42, 0.16)}
      {figure(576, 214, pal["accent"], 0.88)}
      <!-- Soft supportive acoustic wave cradling both -->
      <path d="M 520 198 Q 396 84 268 184" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 512 224 Q 396 128 274 212" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 8" opacity="0.72"/>
      <!-- Tiny discarded legal scroll lying quiet on floor -->
      <rect x="444" y="346" width="66" height="18" rx="9" fill="{pal["muted"]}" opacity="0.45"/>
    ''')


def _s012_02(pal: dict) -> str:
    """Il rispecchiamento: curved acoustic mirror echoing phrase softly & unlocking budget briefcase."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Center curved gleaming acoustic mirror -->
      {halo(400, 212, 118, pal["accent"], 0.36, 0.14)}
      <path d="M 392 86 Q 442 212 392 338" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <path d="M 392 86 Q 442 212 392 338" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Left: incoming tense quote wave hitting mirror -->
      <path d="M 116 184 L 166 154 L 214 212 L 266 154 L 316 196 L 372 196"
            fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Reflected calm widened ripple drifting back left & golden unlock beam to briefcase -->
      <path d="M 366 244 Q 292 244 236 276 Q 178 308 116 286"
            fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="426" y1="212" x2="508" y2="212" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 7" stroke-linecap="round"/>
      <polygon points="514,212 498,203 498,221" fill="{pal["accent"]}"/>
      <!-- Unlocked budget briefcase revealing neat payment calendar blocks -->
      <g transform="translate(514, 178)">
        <rect x="46" y="-26" width="76" height="32" rx="10" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
        <rect x="0" y="0" width="168" height="128" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Unlocked golden clasp -->
        <circle cx="84" cy="24" r="10" fill="{pal["accent"]}"/>
        <!-- Inside calm payment schedule tiles -->
        <rect x="26" y="56" width="32" height="44" rx="5" fill="{pal["cream"]}"/>
        <rect x="68" y="56" width="32" height="44" rx="5" fill="{pal["accent_soft"]}"/>
        <rect x="110" y="56" width="32" height="44" rx="5" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s012_03(pal: dict) -> str:
    """Dai un nome alle emozioni: Harlem night skyline, glass bell-jar calming storm cloud inside glowing window."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Night city building silhouettes -->
      <rect x="64" y="132" width="128" height="244" fill="{pal["shadow"]}"/>
      <rect x="608" y="106" width="128" height="270" fill="{pal["shadow"]}"/>
      <rect x="92" y="164" width="24" height="32" rx="3" fill="{pal["muted"]}" opacity="0.25"/>
      <rect x="136" y="218" width="24" height="32" rx="3" fill="{pal["muted"]}" opacity="0.25"/>
      <rect x="640" y="148" width="24" height="32" rx="3" fill="{pal["muted"]}" opacity="0.25"/>
      <!-- Center apartment facade with glowing framed doorway -->
      <rect x="234" y="76" width="332" height="300" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Warm open glass-jar containment calming jagged fear cloud -->
      {halo(400, 198, 128, pal["accent"], 0.45, 0.16)}
      {jar(328, 122, 144, 152, pal["cream"], pal["bg_mid"], True)}
      <!-- Small calmed storm cloud turning softly inside jar -->
      <path d="M 358 206 A 22 22 0 0 1 398 188 A 26 26 0 0 1 440 206 Z" fill="{pal["muted"]}"/>
      <!-- Steady golden calm heartbeat line beneath cloud -->
      <polyline points="354,238 378,238 390,220 404,250 416,238 446,238"
                fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Open peaceful doorway at bottom -->
      <rect x="358" y="310" width="84" height="66" rx="6" fill="{pal["accent"]}"/>
      <circle cx="426" cy="344" r="6" fill="{pal["cream"]}"/>
    ''')


def _s012_04(pal: dict) -> str:
    """Cerca il no, non il sì: heavy bolted pushed door left vs gently open safe hinged door right."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True, 44, 406)}
      <!-- LEFT: heavy bolted locked door resisting pushed arrows -->
      <g transform="translate(106, 88)" opacity="0.64">
        <rect x="34" y="0" width="144" height="264" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Heavy cross bolts -->
        <rect x="18" y="92" width="176" height="16" rx="4" fill="{pal["muted"]}"/>
        <rect x="18" y="156" width="176" height="16" rx="4" fill="{pal["muted"]}"/>
        <!-- Pushing arrows bouncing away -->
        <line x1="-22" y1="132" x2="10" y2="132" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: safe unlocked door swinging gently open pouring warm golden light -->
      <g transform="translate(492, 88)">
        {halo(104, 148, 128, pal["accent"], 0.42, 0.16)}
        <!-- Warm glowing doorway opening -->
        <rect x="28" y="0" width="152" height="264" rx="10" fill="{pal["accent"]}"/>
        <!-- Perspective door swung calmly open -->
        <polygon points="28,0 112,24 112,286 28,264" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="96" cy="148" r="8" fill="{pal["accent"]}"/>
        <!-- Light rays welcoming conversation outward -->
        <polygon points="112,24 180,0 238,264 112,286" fill="{pal["cream"]}" opacity="0.16"/>
        {star4(152, 92, 16, pal["cream"])}
      </g>
    ''')


def _s012_05(pal: dict) -> str:
    """Domande che iniziano con "come" e "cosa": ransom weight table reframed into collaborative twin gears."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Conference table holding giant challenging block -->
      <rect x="148" y="274" width="504" height="20" rx="6" fill="{pal["cream"]}"/>
      <rect x="198" y="294" width="18" height="82" fill="{pal["shadow"]}"/>
      <rect x="584" y="294" width="18" height="82" fill="{pal["shadow"]}"/>
      <!-- Left & Right figures collaborating instead of clashing -->
      {figure(126, 174, pal["cream"], 0.88)}
      {figure(674, 174, pal["accent"], 0.88)}
      <!-- Center tabletop challenge transforming into interlocking gears -->
      {halo(400, 186, 134, pal["accent"], 0.42, 0.14)}
      <rect x="278" y="206" width="244" height="68" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      {gear(352, 166, 52, 38, 9, pal["cream"], pal["shadow"], pal["accent"])}
      {gear(448, 182, 42, 30, 8, pal["accent"], pal["shadow"], pal["cream"])}
      <!-- Soft question-arc floating calmly above the shared puzzle -->
      <path d="M 382 68 A 22 22 0 1 1 414 88 C 406 94 404 100 404 108"
            fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="404" cy="122" r="4.5" fill="{pal["accent"]}"/>
    ''')


def _s012_06(pal: dict) -> str:
    """Anticipa le accuse: translucent umbrella dome deflecting shadow arrows to reveal bright Plan-B path."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Incoming shadow accusations raining from upper left/center -->
      <g opacity="0.58">
        <line x1="176" y1="54" x2="254" y2="128" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="278" y1="38" x2="312" y2="112" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="406" y1="42" x2="384" y2="108" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="498" y1="68" x2="438" y2="128" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Graceful luminous protective dome umbrella deflecting criticism harmlessly -->
      {halo(346, 224, 152, pal["accent"], 0.35, 0.12)}
      <path d="M 192 212 A 154 114 0 0 1 500 212 Z" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="6"/>
      <path d="M 346 212 V 334 A 24 24 0 0 1 298 334" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Clean glowing Plan-B stepping stones running safely onward right -->
      <rect x="444" y="336" width="58" height="28" rx="6" fill="{pal["cream"]}" opacity="0.72"/>
      <rect x="524" y="302" width="66" height="62" rx="8" fill="{pal["cream"]}"/>
      <rect x="614" y="256" width="84" height="108" rx="10" fill="{pal["accent"]}"/>
      {checkmark(656, 304, 22, pal["cream"], pal["accent"])}
    ''')


def _s012_07(pal: dict) -> str:
    """La voce da DJ notturno: vintage late-night mic calming frantic zigzags into deep slow waves."""
    frantic = " ".join(
        f"{72 + i * 11},{226 + (54 if i % 2 == 0 else -54) * (1 - i * 0.03):.1f}"
        for i in range(21)
    )
    calm = " ".join(
        f"{492 + i * 10},{226 + 34 * math.sin(i * 0.24) + i * 1.4:.1f}"
        for i in range(25)
    )
    return wrap_svg(f'''
      <!-- Deep moonlit studio window halo -->
      {halo(400, 198, 152, pal["accent"], 0.36, 0.12)}
      <!-- Crescent moon softly glowing behind mic -->
      <path d="M 526 62 A 28 28 0 1 0 554 110 A 21 21 0 1 1 526 62 Z" fill="{pal["cream"]}"/>
      <!-- Left: frantic spiky stress waveform -->
      <polyline points="{frantic}" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity="0.78"/>
      <!-- Center hero: vintage late-night radio microphone -->
      <g transform="translate(400, 198)">
        <rect x="-42" y="-76" width="84" height="132" rx="42" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
        {"".join(f'<line x1="-26" y1="{y}" x2="26" y2="{y}" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>' for y in range(-44, 24, 16))}
        <!-- Stand yoke -->
        <path d="M -60 -6 V 26 A 60 60 0 0 0 60 26 V -6" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <rect x="-8" y="86" width="16" height="62" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="150" rx="58" ry="12" fill="{pal["accent"]}"/>
      </g>
      <!-- Right: slow downward-sloping calm soothing waves -->
      <polyline points="{calm}" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="496" y1="278" x2="722" y2="306" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.45"/>
    ''')


def _s012_08(pal: dict) -> str:
    """Arriva al «così è»: off-axis hollow waves vs two precision lenses aligning into radiant checkmark star."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: shallow drifting off-axis hollow nodding rings -->
      <g transform="translate(152, 224)" opacity="0.48">
        <circle cx="-24" cy="-22" r="56" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="7 7"/>
        <circle cx="32" cy="24" r="56" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="7 7"/>
        <line x1="-24" y1="-22" x2="32" y2="24" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Arrow transitioning left to precise right alignment -->
      <line x1="258" y1="224" x2="342" y2="224" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 7"/>
      <polygon points="356,224 332,210 332,238" fill="{pal["accent"]}"/>
      <!-- Right hero: two translucent perspective lenses locking into perfect overlap -->
      <g transform="translate(534, 214)">
        {halo(0, 0, 148, pal["accent"], 0.42, 0.14)}
        <circle cx="-38" cy="0" r="88" fill="{pal["cream"]}" fill-opacity="0.16" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="38" cy="0" r="88" fill="{pal["accent"]}" fill-opacity="0.22" stroke="{pal["accent"]}" stroke-width="5"/>
        <!-- Radiant aligned sweet-spot lens center -->
        <ellipse cx="0" cy="0" rx="44" ry="74" fill="{pal["accent"]}"/>
        {checkmark(0, 0, 28, pal["cream"], pal["accent"])}
        {star4(-88, -96, 14, pal["cream"])}
        {star4(88, -96, 12, pal["accent"])}
      </g>
    ''')


def _s012_09(pal: dict) -> str:
    """Non dividere mai a metà: iconic mismatched pair of shoes divided by dashed scissors line."""
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <!-- Subtle split dashed symmetry line highlighting absurd compromise -->
      <line x1="400" y1="54" x2="400" y2="386" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="7 9" opacity="0.45"/>
      <!-- Top minimalist scissors emblem -->
      <g transform="translate(400, 92)" opacity="0.72">
        <circle cx="-18" cy="-16" r="10" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <circle cx="18" cy="-16" r="10" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <line x1="-12" y1="-8" x2="20" y2="30" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="12" y1="-8" x2="-20" y2="30" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Left shoe: sleek dark formal pointed dress shoe -->
      <g transform="translate(96, 206)">
        {halo(132, 92, 98, pal["muted"], 0.25, 0.12)}
        <!-- Shoe body -->
        <path d="M 38 42 L 106 42 L 128 84 L 244 106 Q 262 112 262 132 L 262 142 L 18 142 L 18 82 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linejoin="round"/>
        <!-- Distinct heel block -->
        <rect x="20" y="142" width="54" height="16" rx="2" fill="{pal["cream"]}"/>
        <!-- Sleek lace bars -->
        <line x1="108" y1="58" x2="124" y2="54" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="120" y1="74" x2="136" y2="70" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Right shoe: totally mismatched rugged rounded accent boot -->
      <g transform="translate(448, 178)">
        {halo(132, 108, 108, pal["accent"], 0.42, 0.16)}
        <!-- High rounded boot facing opposite way -->
        <path d="M 226 12 L 226 168 L 16 168 L 16 132 Q 16 96 68 96 L 132 96 L 154 12 Z"
              fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linejoin="round"/>
        <!-- Thick lug sole -->
        <rect x="14" y="168" width="214" height="18" rx="4" fill="{pal["cream"]}"/>
        <!-- Chunky eyelets -->
        <circle cx="152" cy="40" r="5" fill="{pal["shadow"]}"/>
        <circle cx="146" cy="64" r="5" fill="{pal["shadow"]}"/>
        <circle cx="140" cy="88" r="5" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s012_10(pal: dict) -> str:
    """Cerca il cigno nero: white swan beside price lockbox vs hidden glowing black swan & quarter-end clock."""
    return wrap_svg(f'''
      <!-- Calm night lake surface -->
      <rect x="0" y="294" width="800" height="156" fill="{pal["shadow"]}" opacity="0.65"/>
      <path d="M 0 294 Q 100 284 200 294 T 400 294 T 600 294 T 800 294" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.55"/>
      <!-- Subtle tall reeds curtain framing discovery -->
      <g opacity="0.45">
        <line x1="88" y1="304" x2="72" y2="128" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="112" y1="304" x2="128" y2="148" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="696" y1="304" x2="718" y2="112" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Left: expected bright white swan drifting beside locked price box -->
      <g transform="translate(198, 224)" opacity="0.72">
        <path d="M -54 46 C -42 26 24 26 48 46 C 32 76 -42 76 -54 46 Z" fill="{pal["cream"]}"/>
        <path d="M 38 42 C 58 26 62 -16 42 -26 C 28 -32 22 -18 28 -10" fill="none" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
      </g>
      <!-- Closed small price box on left bank -->
      <rect x="136" y="328" width="96" height="58" rx="8" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="174" y="348" width="20" height="20" rx="4" fill="{pal["muted"]}"/>
      <!-- Right hero: Radiant glowing hidden Black Swan revealing the secret clock constraint -->
      <g transform="translate(518, 206)">
        {halo(0, -14, 152, pal["accent"], 0.45, 0.16)}
        <!-- Elegant dark-silhouette Black Swan rimmed in bright accent glow -->
        <path d="M -92 66 C -68 18 42 18 96 66 C 64 114 -68 114 -92 66 Z"
              fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="6"/>
        <path d="M -78 54 C -106 24 -108 -54 -68 -74 C -42 -86 -28 -58 -42 -42"
              fill="none" stroke="{pal["shadow"]}" stroke-width="26" stroke-linecap="round"/>
        <path d="M -78 54 C -106 24 -108 -54 -68 -74 C -42 -86 -28 -58 -42 -42"
              fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="-64" cy="-62" r="4.5" fill="{pal["cream"]}"/>
        <!-- Hidden glowing quarter-end clock emblem discovered inside its halo -->
        <circle cx="18" cy="-42" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="18" y1="-42" x2="18" y2="-62" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="18" y1="-42" x2="36" y2="-34" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
        {star4(-114, -96, 15, pal["cream"])}
        {star4(88, -88, 12, pal["accent"])}
      </g>
    ''')


SCENES_BY_BOOK = {
    8: [_s008_01, _s008_02, _s008_03, _s008_04, _s008_05, _s008_06, _s008_07],
    22: [_s022_01, _s022_02, _s022_03, _s022_04, _s022_05, _s022_06, _s022_07, _s022_08, _s022_09],
    6: [_s006_01, _s006_02, _s006_03, _s006_04, _s006_05, _s006_06, _s006_07, _s006_08, _s006_09],
    28: [_s028_01, _s028_02, _s028_03, _s028_04, _s028_05, _s028_06, _s028_07, _s028_08, _s028_09],
    12: [_s012_01, _s012_02, _s012_03, _s012_04, _s012_05, _s012_06, _s012_07, _s012_08, _s012_09, _s012_10],
}
