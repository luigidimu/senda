"""Bespoke editorial 16:9 SVG story scenes for Senda batch 3E.

Books included:
- 14: Intelligenza emotiva (12 scenes)
- 23: Nudge. La spinta gentile (10 scenes)
- 32: La dittatura delle abitudini (10 scenes)
- 43: Mindset (9 scenes)
"""

from .base import (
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
# Book 14: Intelligenza emotiva (Daniel Goleman) - 12 scenes
# ---------------------------------------------------------------------------

def _s014_01(pal: dict) -> str:
    """Five emotional intelligence capacities: reactive outburst vs calm guidance."""
    nodes = [(500, 128), (578, 108), (656, 134), (628, 224), (528, 224)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2), (1, 4)]
    net = "".join(
        f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" '
        f'stroke="{pal["accent"]}" stroke-width="2.2" opacity="0.6"/>'
        for a, b in edges
    )
    dots = "".join(
        f'<circle cx="{nx}" cy="{ny}" r="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>'
        f'<circle cx="{nx}" cy="{ny}" r="5" fill="{pal["cream"]}"/>'
        for nx, ny in nodes
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 392, True)}
      <!-- LEFT: Furious email & reactive blast -->
      <g transform="translate(88, 126)">
        <rect x="0" y="18" width="166" height="106" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="6,26 83,84 160,26" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="152" cy="24" r="20" fill="{pal["accent"]}" opacity="0.85"/>
        <line x1="152" y1="13" x2="152" y2="26" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="152" cy="34" r="2.8" fill="{pal["cream"]}"/>
        <!-- Jagged angry bolt shooting down -->
        <polyline points="118,130 94,162 128,166 96,204" fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="212" cy="188" r="22" fill="{pal["muted"]}" opacity="0.5"/>
        <path d="M 188 242 Q 212 204 236 242 Z" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Calm breath & 5 connected capacities guiding the team -->
      {halo(578, 174, 128, pal["accent"], 0.32, 0.12)}
      {net}
      {dots}
      <!-- Calm team figures below -->
      {figure(504, 272, pal["soft"], 0.55, 0.85)}
      {figure(578, 258, pal["cream"], 0.64, 1.0)}
      {figure(652, 272, pal["soft"], 0.55, 0.85)}
    ''')


def _s014_02(pal: dict) -> str:
    """Emotional hijacking: fiery emotional orb seizing the steering wheel."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Jagged racing heartbeat behind -->
      <polyline points="48,224 140,224 168,184 196,262 224,132 252,298 282,196 314,224 486,224 514,186 544,264 574,142 602,292 630,204 662,224 752,224"
                fill="none" stroke="{pal["accent_soft"]}" stroke-width="2.5" opacity="0.4"/>
      <!-- Muted rational dome sidelined high -->
      <g opacity="0.42">
        <path d="M 332 108 C 332 58 468 58 468 108 L 468 122 L 332 122 Z" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="400" y1="68" x2="400" y2="122" stroke="{pal["cream"]}" stroke-width="2"/>
      </g>
      <!-- Large central steering wheel tilted abruptly -->
      <g transform="translate(400, 244) rotate(24)">
        <circle cx="0" cy="0" r="106" fill="none" stroke="{pal["cream"]}" stroke-width="18"/>
        <circle cx="0" cy="0" r="106" fill="none" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.4"/>
        <line x1="-98" y1="0" x2="98" y2="0" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="0" y2="98" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="30" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- Fiery hijacking orb grabbing left rim -->
      {halo(298, 198, 66, pal["accent"], 0.65, 0.25)}
      <circle cx="298" cy="198" r="28" fill="{pal["accent"]}"/>
      <polygon points="298,176 286,204 300,204 294,220 314,192 299,192" fill="{pal["cream"]}"/>
      <!-- Regret chat bubble ticking right -->
      <g transform="translate(556, 86)">
        <rect x="0" y="0" width="144" height="66" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.85"/>
        <polygon points="26,66 44,66 18,90" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="22" y1="24" x2="120" y2="24" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="22" y1="42" x2="88" y2="42" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
    ''')


def _s014_03(pal: dict) -> str:
    """Naming emotions: dense fog cloud clarified through lens into crisp shapes."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Atmospheric soft circle behind center lens -->
      {halo(400, 210, 148, pal["accent"], 0.26, 0.08)}
      <!-- LEFT: Heavy tangled fog cloud -->
      <g transform="translate(76, 134)">
        <circle cx="72" cy="84" r="56" fill="{pal["shadow"]}"/>
        <circle cx="128" cy="56" r="48" fill="{pal["shadow"]}"/>
        <circle cx="144" cy="108" r="46" fill="{pal["shadow"]}"/>
        <circle cx="62" cy="116" r="36" fill="{pal["shadow"]}"/>
        <path d="M 38 92 C 74 44 108 134 152 72 C 176 42 150 128 118 116 C 84 104 72 64 56 120"
              fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.72"/>
      </g>
      <!-- CENTER: Clarifying magnifying lens / aperture -->
      <line x1="296" y1="216" x2="342" y2="216" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.5"/>
      <line x1="458" y1="216" x2="504" y2="216" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.8"/>
      <g transform="translate(400, 216)">
        <rect x="44" y="42" width="18" height="78" rx="8" fill="{pal["cream"]}" transform="rotate(-42 53 42)"/>
        <circle cx="0" cy="0" r="64" fill="{pal["bg_mid"]}" fill-opacity="0.75" stroke="{pal["accent"]}" stroke-width="8"/>
        <circle cx="0" cy="0" r="48" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
        <path d="M -28 -22 A 36 36 0 0 1 8 -34" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.55"/>
      </g>
      <!-- RIGHT: Three clear distinct geometric emotion tokens -->
      <g transform="translate(524, 102)">
        <rect x="0" y="0" width="194" height="58" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <circle cx="34" cy="29" r="14" fill="{pal["accent"]}"/>
        <rect x="64" y="23" width="102" height="12" rx="6" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(524, 186)">
        <rect x="0" y="0" width="194" height="58" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <polygon points="34,15 48,41 20,41" fill="{pal["cream"]}"/>
        <rect x="64" y="23" width="84" height="12" rx="6" fill="{pal["soft"]}"/>
      </g>
      <g transform="translate(524, 270)">
        <rect x="0" y="0" width="194" height="58" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent_soft"]}" stroke-width="2.5"/>
        <polygon points="34,14 48,29 34,44 20,29" fill="{pal["accent_soft"]}"/>
        <rect x="64" y="23" width="96" height="12" rx="6" fill="{pal["cream"]}" opacity="0.85"/>
      </g>
    ''')


def _s014_04(pal: dict) -> str:
    """Delaying gratification: single marshmallow now vs waiting for double reward."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle curved arc connecting now to later -->
      <path d="M 228 240 Q 400 72 574 176" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="8 8" opacity="0.72"/>
      <polygon points="582,181 559,179 571,160" fill="{pal["accent"]}"/>
      <!-- LEFT TABLE: Single marshmallow -->
      <rect x="128" y="302" width="184" height="16" rx="5" fill="{pal["muted"]}"/>
      <rect x="160" y="318" width="14" height="54" fill="{pal["shadow"]}"/>
      <rect x="266" y="318" width="14" height="54" fill="{pal["shadow"]}"/>
      <ellipse cx="220" cy="296" rx="68" ry="12" fill="{pal["soft"]}"/>
      <!-- Single cylinder marshmallow -->
      <g transform="translate(220, 260)">
        <rect x="-26" y="-22" width="52" height="50" rx="10" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="-22" rx="26" ry="8" fill="{pal["cream"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
      </g>
      <!-- CENTER: Tall golden hourglass -->
      <g transform="translate(400, 246)">
        {halo(0, 0, 74, pal["accent"], 0.35, 0.14)}
        <rect x="-42" y="-76" width="84" height="10" rx="4" fill="{pal["accent"]}"/>
        <rect x="-42" y="66" width="84" height="10" rx="4" fill="{pal["accent"]}"/>
        <path d="M -32 -66 L 32 -66 L 6 0 L 32 66 L -32 66 L -6 0 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
        <polygon points="-22,-54 22,-54 0,-12" fill="{pal["accent"]}"/>
        <line x1="0" y1="-10" x2="0" y2="54" stroke="{pal["accent"]}" stroke-width="3"/>
        <polygon points="-24,62 24,62 0,34" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT TABLE: Double glowing marshmallow reward -->
      <rect x="492" y="302" width="196" height="16" rx="5" fill="{pal["cream"]}"/>
      <rect x="526" y="318" width="14" height="54" fill="{pal["shadow"]}"/>
      <rect x="640" y="318" width="14" height="54" fill="{pal["shadow"]}"/>
      {halo(590, 250, 96, pal["accent"], 0.45, 0.18)}
      <ellipse cx="590" cy="296" rx="82" ry="13" fill="{pal["accent"]}"/>
      <g transform="translate(558, 258)">
        <rect x="-26" y="-24" width="52" height="52" rx="10" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="-24" rx="26" ry="8" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="2"/>
      </g>
      <g transform="translate(622, 258)">
        <rect x="-26" y="-24" width="52" height="52" rx="10" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="-24" rx="26" ry="8" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="2"/>
      </g>
      {star4(590, 178, 14, pal["cream"])}
    ''')


def _s014_05(pal: dict) -> str:
    """Empathy reads the unspoken: bright empty bubble vs subtle body signals."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Cafe table -->
      <rect x="148" y="256" width="504" height="16" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="210" y="272" width="16" height="94" fill="{pal["shadow"]}"/>
      <rect x="574" y="272" width="16" height="94" fill="{pal["shadow"]}"/>
      <!-- Left figure with slightly slumped posture -->
      <g transform="translate(216, 152)">
        <circle cx="8" cy="10" r="21" fill="{pal["soft"]}"/>
        <path d="M -26 104 L -22 66 Q 0 34 32 52 L 32 104 Z" fill="{pal["soft"]}"/>
        <!-- Downcast heart-pulse wave hidden low -->
        <polyline points="-18,142 -4,142 6,124 18,162 28,136 42,142" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Polite blank bright speech bubble overhead masking discomfort -->
      <g transform="translate(166, 62)">
        <rect x="0" y="0" width="164" height="62" rx="22" fill="{pal["cream"]}"/>
        <polygon points="48,62 66,62 42,84" fill="{pal["cream"]}"/>
        <line x1="34" y1="31" x2="130" y2="31" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.45"/>
      </g>
      <!-- Right attentive listener tuning in with glowing concentric arcs -->
      {figure(584, 146, pal["cream"], 0.92)}
      <path d="M 526 138 A 66 66 0 0 0 526 226" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.85"/>
      <path d="M 498 122 A 94 94 0 0 0 498 242" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.55"/>
      <path d="M 468 108 A 122 122 0 0 0 468 256" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.4"/>
      <!-- Warm glowing connection line underneath table to unspoken pulse -->
      {halo(400, 298, 48, pal["accent"], 0.45, 0.16)}
      <path d="M 278 298 Q 400 326 522 298" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
    ''')


def _s014_06(pal: dict) -> str:
    """Emotional skills equal technical skills: balanced scale favoring harmony."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Central scale pedestal -->
      <polygon points="348,376 452,376 426,336 374,336" fill="{pal["cream"]}"/>
      <rect x="392" y="138" width="16" height="202" rx="4" fill="{pal["cream"]}"/>
      <circle cx="400" cy="134" r="18" fill="{pal["accent"]}"/>
      <circle cx="400" cy="134" r="7" fill="{pal["cream"]}"/>
      <!-- Balanced beam tilted slightly toward right (EQ + team) -->
      <g transform="translate(400, 134) rotate(5)">
        <rect x="-236" y="-7" width="472" height="14" rx="7" fill="{pal["cream"]}"/>
        <!-- Left hanging pan: cold hard technical gears -->
        <line x1="-210" y1="7" x2="-250" y2="128" stroke="{pal["soft"]}" stroke-width="2.5"/>
        <line x1="-210" y1="7" x2="-170" y2="128" stroke="{pal["soft"]}" stroke-width="2.5"/>
        <path d="M -274 128 Q -210 154 -146 128 Z" fill="{pal["muted"]}"/>
        <g transform="rotate(-5 -210 88)">
          {gear(-228, 92, 30, 22, 8, pal["soft"], pal["bg_mid"])}
          {gear(-184, 104, 22, 16, 6, pal["muted"], pal["bg_mid"])}
        </g>
        <!-- Right hanging pan: glowing gear + team heart halo -->
        <line x1="210" y1="7" x2="170" y2="128" stroke="{pal["accent"]}" stroke-width="2.8"/>
        <line x1="210" y1="7" x2="250" y2="128" stroke="{pal["accent"]}" stroke-width="2.8"/>
        <path d="M 146 128 Q 210 154 274 128 Z" fill="{pal["accent"]}"/>
        <g transform="rotate(-5 210 76)">
          {halo(210, 82, 68, pal["accent"], 0.42, 0.16)}
          {gear(210, 82, 42, 32, 8, pal["cream"], pal["shadow"])}
          <path d="M 210 96 C 192 84 190 68 202 65 C 207 64 209 68 210 71 C 211 68 213 64 218 65 C 230 68 228 84 210 96 Z" fill="{pal["accent"]}"/>
        </g>
      </g>
    ''')


def _s014_07(pal: dict) -> str:
    """Venting anger feeds it: looping road circle fueling a rising gauge."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- LEFT/CENTER: Looping circular rumination road feeding back on itself -->
      <g transform="translate(310, 218)">
        <circle cx="0" cy="0" r="134" fill="{pal["shadow"]}" opacity="0.5"/>
        <circle cx="0" cy="0" r="108" fill="none" stroke="{pal["accent"]}" stroke-width="18" opacity="0.88"/>
        <circle cx="0" cy="0" r="108" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="14 14" opacity="0.7"/>
        <!-- Directional loop arrow head top -->
        <polygon points="18,-108 -10,-128 -10,-88" fill="{pal["cream"]}"/>
        <!-- Angry small car silhouette inside loop -->
        <rect x="-46" y="-10" width="92" height="32" rx="8" fill="{pal["cream"]}"/>
        <path d="M -28 -10 L -14 -34 L 22 -34 L 34 -10 Z" fill="{pal["cream"]}"/>
        <circle cx="-24" cy="24" r="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="24" cy="24" r="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Heat zig-zag arcs radiating outward -->
        <polyline points="-30,-48 -18,-62 -28,-74" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <polyline points="2,-52 14,-66 4,-78" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <polyline points="32,-48 44,-62 34,-74" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Connector arrow pushing heat into thermometer -->
      <line x1="448" y1="218" x2="544" y2="218" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 6"/>
      <polygon points="556,218 532,202 532,234" fill="{pal["accent"]}"/>
      <!-- RIGHT: Rising pressure thermometer / gauge -->
      <g transform="translate(618, 86)">
        {halo(0, 212, 68, pal["accent"], 0.45, 0.2)}
        <rect x="-24" y="0" width="48" height="206" rx="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="212" r="42" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Rising hot accent fill nearly at top -->
        <rect x="-12" y="28" width="24" height="178" rx="12" fill="{pal["accent"]}"/>
        <circle cx="0" cy="212" r="28" fill="{pal["accent"]}"/>
        <!-- Tick marks -->
        <line x1="34" y1="40" x2="52" y2="40" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
        <line x1="34" y1="88" x2="46" y2="88" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
        <line x1="34" y1="136" x2="52" y2="136" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      </g>
    ''')


def _s014_08(pal: dict) -> str:
    """Worrying constructively: midnight racing spiral vs calm note on nightstand."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Night window moon + swirling worry spiral over pillow -->
      <g transform="translate(96, 84)">
        <rect x="0" y="0" width="94" height="106" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 56 26 A 24 24 0 1 0 56 74 A 18 18 0 1 1 56 26 Z" fill="{pal["soft"]}"/>
        <!-- Swirling dark worry loop -->
        <path d="M 156 146 C 122 104 226 66 228 128 C 230 182 132 178 148 128 C 160 88 206 108 194 142"
              fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linecap="round"/>
        <!-- Pillow bed -->
        <rect x="8" y="218" width="232" height="66" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="26" y="198" width="76" height="30" rx="14" fill="{pal["muted"]}" opacity="0.55"/>
      </g>
      <!-- RIGHT: Warm bedside lamp lighting a neat action notebook -->
      <g transform="translate(474, 88)">
        <!-- Lamp glow cone -->
        <polygon points="126,64 16,280 236,280" fill="{pal["accent"]}" opacity="0.14"/>
        {halo(126, 56, 52, pal["accent"], 0.4, 0.16)}
        <!-- Lamp shade & stand -->
        <polygon points="88,68 164,68 146,18 106,18" fill="{pal["accent"]}"/>
        <rect x="120" y="68" width="12" height="104" fill="{pal["cream"]}"/>
        <ellipse cx="126" cy="172" rx="44" ry="8" fill="{pal["cream"]}"/>
        <!-- Neat open notebook with checkmark -->
        <rect x="44" y="190" width="164" height="86" rx="8" fill="{pal["cream"]}"/>
        <line x1="126" y1="194" x2="126" y2="272" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
        <line x1="60" y1="216" x2="112" y2="216" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="60" y1="238" x2="104" y2="238" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="60" y1="258" x2="96" y2="258" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
        {checkmark(168, 233, 22, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s014_09(pal: dict) -> str:
    """Flow state: absorbed figure inside radiant concentric wave tunnel, clock fading."""
    rings = "".join(
        f'<circle cx="400" cy="222" r="{r}" fill="none" stroke="{pal["accent"] if i % 2 == 0 else pal["cream"]}" '
        f'stroke-width="{3.2 - i * 0.45:.1f}" opacity="{0.52 - i * 0.08:.2f}"/>'
        for i, r in enumerate([76, 114, 152, 190])
    )
    return wrap_svg(f'''
      <!-- Distant faint clock fading into background -->
      <g transform="translate(658, 112)" opacity="0.32">
        <circle cx="0" cy="0" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
        <line x1="0" y1="0" x2="0" y2="-28" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="22" y2="10" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      <!-- Concentric luminous flow wave rings -->
      <circle cx="400" cy="222" r="192" fill="{pal["accent"]}" opacity="0.06"/>
      {rings}
      <!-- Floating spark accents -->
      {star4(220, 124, 12, pal["accent"])}
      {star4(584, 304, 10, pal["cream"])}
      {star4(268, 326, 9, pal["cream"])}
      <!-- Central glowing creative desk/sheet & absorbed figure -->
      <g transform="translate(400, 222)">
        <circle cx="0" cy="-58" r="24" fill="{pal["cream"]}"/>
        <path d="M -42 36 Q -42 -22 0 -22 Q 42 -22 42 36 Z" fill="{pal["cream"]}"/>
        <!-- Glowing open work surface right in front -->
        <polygon points="-86,36 86,36 108,84 -108,84" fill="{pal["accent"]}"/>
        <line x1="-58" y1="54" x2="58" y2="54" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-42" y1="68" x2="42" y2="68" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>
      </g>
    ''')


def _s014_10(pal: dict) -> str:
    """Learned optimism: dead-end defeat vs analyzing error to climb toward next door."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Closed dark door & downward defeated arrow -->
      <g transform="translate(116, 104)" opacity="0.78">
        <rect x="44" y="20" width="124" height="218" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <circle cx="144" cy="134" r="7" fill="{pal["muted"]}"/>
        <!-- Big X across closed door -->
        <line x1="78" y1="88" x2="134" y2="144" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="134" y1="88" x2="78" y2="144" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Downward quitting arrow -->
        <path d="M 106 244 L 106 268" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Ascending steps leading to bright open door -->
      <g transform="translate(446, 104)">
        {halo(204, 114, 108, pal["accent"], 0.36, 0.14)}
        <!-- Three confident steps up -->
        <rect x="14" y="220" width="66" height="48" fill="{pal["soft"]}"/>
        <rect x="80" y="182" width="66" height="86" fill="{pal["soft"]}"/>
        <rect x="146" y="144" width="112" height="124" fill="{pal["cream"]}" opacity="0.22"/>
        <!-- Bright open doorway -->
        <rect x="158" y="24" width="96" height="120" rx="8" fill="{pal["accent"]}"/>
        <polygon points="158,24 202,42 202,162 158,144" fill="{pal["cream"]}"/>
        <!-- Ascending golden path arrow -->
        <polyline points="38,196 106,154 148,118" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <polygon points="156,110 132,114 148,132" fill="{pal["accent"]}"/>
        <!-- Small magnifying circle examining step 1 -->
        <circle cx="48" cy="188" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
    ''')


def _s014_11(pal: dict) -> str:
    """Emotional contagion: tense leader radiating dark ripples across meeting table."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Long conference table -->
      <rect x="206" y="254" width="496" height="16" rx="5" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="260" y="270" width="14" height="100" fill="{pal["shadow"]}"/>
      <rect x="634" y="270" width="14" height="100" fill="{pal["shadow"]}"/>
      <!-- Left: Tense leader standing under stormy furrowed brow cloud -->
      <g transform="translate(132, 134)">
        {figure(0, 24, pal["accent"], 0.96)}
        <!-- Dark storm cloud above leader -->
        <circle cx="-18" cy="-26" r="22" fill="{pal["shadow"]}"/>
        <circle cx="8" cy="-32" r="26" fill="{pal["shadow"]}"/>
        <circle cx="30" cy="-22" r="18" fill="{pal["shadow"]}"/>
      </g>
      <!-- Concentric contagion wave arcs sweeping across the room -->
      <path d="M 192 98 A 120 120 0 0 1 192 276" fill="none" stroke="{pal["accent"]}" stroke-width="4" opacity="0.8"/>
      <path d="M 278 72 A 164 164 0 0 1 278 302" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.56"/>
      <path d="M 382 56 A 208 208 0 0 1 382 318" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2.5" stroke-dasharray="7 8" opacity="0.45"/>
      <path d="M 498 52 A 244 244 0 0 1 498 322" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="7 8" opacity="0.35"/>
      <!-- Four seated team members progressively shrinking / leaning back -->
      {figure(312, 168, pal["cream"], 0.62, 0.95)}
      {figure(418, 178, pal["soft"], 0.56, 0.85)}
      {figure(522, 188, pal["soft"], 0.50, 0.72)}
      {figure(626, 198, pal["muted"], 0.44, 0.58)}
    ''')


def _s014_12(pal: dict) -> str:
    """Stonewalling damages relationships: thick brick wall between racing heart and partner."""
    bricks = []
    for row, y in enumerate(range(86, 366, 28)):
        offset = 0 if row % 2 == 0 else -18
        for x in range(358 + offset, 444, 38):
            x0 = max(358, x)
            w = min(442, x + 34) - x0
            if w > 6:
                bricks.append(f'<rect x="{x0}" y="{y}" width="{w}" height="24" rx="3" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>')
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Central tall stonewall barrier -->
      <rect x="352" y="76" width="96" height="292" rx="6" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      {"".join(bricks)}
      <!-- LEFT: Trapped figure turned inward with racing heartbeat spike -->
      <g transform="translate(206, 152)">
        {figure(0, 12, pal["soft"], 0.92)}
        <polyline points="-74,64 -44,64 -32,32 -18,94 -4,18 10,82 22,52 44,64"
                  fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- RIGHT: Reaching partner whose arcs bounce off the cold wall -->
      <g transform="translate(596, 152)">
        {figure(0, 12, pal["cream"], 0.92)}
      </g>
      <!-- Sound/plea waves hitting wall and bouncing back -->
      <path d="M 526 168 Q 478 168 456 168" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <polyline points="472,144 456,168 472,192" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="454" y1="126" x2="486" y2="108" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="454" y1="210" x2="486" y2="228" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
    ''')


# ---------------------------------------------------------------------------
# Book 23: Nudge. La spinta gentile (Thaler & Sunstein) - 10 scenes
# ---------------------------------------------------------------------------

def _s023_01(pal: dict) -> str:
    """Choice architecture: cafeteria shelves placing fruit at eye level."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Shelving unit frame -->
      <rect x="132" y="76" width="536" height="300" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.9"/>
      <!-- Spotlight band behind eye-level shelf -->
      <rect x="148" y="138" width="504" height="86" rx="6" fill="{pal["accent"]}" opacity="0.18"/>
      <!-- Three horizontal shelves -->
      <rect x="148" y="218" width="504" height="12" rx="3" fill="{pal["accent"]}"/>
      <rect x="148" y="306" width="504" height="12" rx="3" fill="{pal["muted"]}"/>
      <!-- Top eye-level shelf: glowing healthy fruits & bowls -->
      <circle cx="222" cy="190" r="24" fill="{pal["accent"]}"/>
      <path d="M 222 166 Q 230 148 242 152" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <circle cx="312" cy="190" r="24" fill="{pal["cream"]}"/>
      <path d="M 312 166 Q 320 148 332 152" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 374 188 A 40 30 0 0 0 454 188 Z" fill="{pal["cream"]}"/>
      <circle cx="400" cy="182" r="9" fill="{pal["accent"]}"/>
      <circle cx="424" cy="180" r="9" fill="{pal["accent_soft"]}"/>
      <circle cx="514" cy="190" r="24" fill="{pal["accent"]}"/>
      <circle cx="590" cy="190" r="24" fill="{pal["cream"]}"/>
      <!-- Lower shaded shelf: muted distant sweets/cupcakes -->
      <g opacity="0.45">
        <polygon points="210,306 238,306 232,282 216,282" fill="{pal["muted"]}"/>
        <circle cx="224" cy="276" r="14" fill="{pal["muted"]}"/>
        <polygon points="300,306 328,306 322,282 306,282" fill="{pal["muted"]}"/>
        <circle cx="314" cy="276" r="14" fill="{pal["muted"]}"/>
        <rect x="478" y="274" width="44" height="32" rx="4" fill="{pal["muted"]}"/>
        <rect x="556" y="274" width="44" height="32" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Eye-level indicator arrow from left -->
      <line x1="68" y1="184" x2="116" y2="184" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="128,184 106,170 106,198" fill="{pal["accent"]}"/>
      <!-- Subtle dotted tray bar below shelf -->
      <rect x="196" y="346" width="408" height="12" rx="6" fill="{pal["cream"]}" opacity="0.35"/>
    ''')


def _s023_02(pal: dict) -> str:
    """Power of default option: empty opt-in box vs glowing pre-checked opt-out."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Opt-in empty box + few dots filled -->
      <g transform="translate(96, 86)">
        <rect x="0" y="0" width="208" height="176" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="28" y="36" width="42" height="42" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <rect x="88" y="46" width="92" height="10" rx="5" fill="{pal["muted"]}"/>
        <rect x="88" y="66" width="64" height="8" rx="4" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="28" y="108" width="152" height="10" rx="5" fill="{pal["muted"]}" opacity="0.4"/>
        <rect x="28" y="132" width="124" height="10" rx="5" fill="{pal["muted"]}" opacity="0.4"/>
        <!-- Low participation bar -->
        <rect x="0" y="216" width="208" height="24" rx="12" fill="{pal["shadow"]}"/>
        <rect x="0" y="216" width="46" height="24" rx="12" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Pre-checked glowing default box + nearly full bar -->
      <g transform="translate(496, 86)">
        {halo(104, 88, 128, pal["accent"], 0.36, 0.14)}
        <rect x="0" y="0" width="208" height="176" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        {checkmark(49, 57, 22, pal["accent"], pal["cream"])}
        <rect x="88" y="46" width="92" height="10" rx="5" fill="{pal["cream"]}"/>
        <rect x="88" y="66" width="72" height="8" rx="4" fill="{pal["soft"]}"/>
        <rect x="28" y="108" width="152" height="10" rx="5" fill="{pal["cream"]}" opacity="0.65"/>
        <rect x="28" y="132" width="132" height="10" rx="5" fill="{pal["cream"]}" opacity="0.65"/>
        <!-- High participation bar -->
        <rect x="0" y="216" width="208" height="24" rx="12" fill="{pal["shadow"]}"/>
        <rect x="0" y="216" width="188" height="24" rx="12" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s023_03(pal: dict) -> str:
    """Humans, not calculators: moving the tempting cashew bowl out of reach."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Sofa & side table foreground left -->
      <g transform="translate(88, 178)">
        <rect x="0" y="88" width="196" height="80" rx="14" fill="{pal["soft"]}"/>
        <rect x="0" y="54" width="196" height="44" rx="12" fill="{pal["cream"]}" opacity="0.22"/>
        <rect x="18" y="168" width="16" height="26" fill="{pal["shadow"]}"/>
        <rect x="162" y="168" width="16" height="26" fill="{pal["shadow"]}"/>
        <!-- Ghost outline where bowl used to sit -->
        <path d="M 226 106 A 42 28 0 0 0 310 106 Z" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
        <rect x="218" y="134" width="100" height="12" rx="4" fill="{pal["muted"]}"/>
        <rect x="262" y="146" width="12" height="48" fill="{pal["shadow"]}"/>
      </g>
      <!-- Arc moving temptation bowl away to the far kitchen counter -->
      <path d="M 358 246 Q 486 102 612 204" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7"/>
      <polygon points="622,212 598,207 612,188" fill="{pal["accent"]}"/>
      <!-- Far kitchen shelf doorway + bowl safely removed -->
      <g transform="translate(558, 114)">
        <rect x="0" y="0" width="154" height="258" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.85"/>
        <line x1="16" y1="146" x2="138" y2="146" stroke="{pal["cream"]}" stroke-width="3"/>
        {halo(77, 124, 58, pal["accent"], 0.4, 0.16)}
        <!-- Bowl filled with cashew crescents -->
        <path d="M 34 114 A 43 32 0 0 0 120 114 Z" fill="{pal["cream"]}"/>
        <circle cx="58" cy="106" r="9" fill="{pal["accent"]}"/>
        <circle cx="77" cy="98" r="10" fill="{pal["accent"]}"/>
        <circle cx="96" cy="106" r="9" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s023_04(pal: dict) -> str:
    """Save More Tomorrow: steady baseline salary with future raises saved into jar."""
    bars = [
        (114, 240, 0),
        (210, 212, 28),
        (306, 178, 62),
        (402, 142, 98),
    ]
    bar_svg = []
    for x, y_top, saved_h in bars:
        base_h = 372 - (y_top + saved_h)
        bar_svg.append(f'<rect x="{x}" y="{y_top + saved_h}" width="68" height="{base_h}" rx="4" fill="{pal["soft"]}"/>')
        if saved_h > 0:
            bar_svg.append(f'<rect x="{x}" y="{y_top}" width="68" height="{saved_h - 4}" rx="4" fill="{pal["accent"]}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Protected baseline dashed line -->
      <line x1="84" y1="240" x2="508" y2="240" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="7 7" opacity="0.65"/>
      {"".join(bar_svg)}
      <!-- Curved arc funneling saved wedges into the savings jar -->
      <path d="M 476 164 Q 530 118 594 166" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <polygon points="604,174 580,168 594,150" fill="{pal["accent"]}"/>
      <!-- Radiant savings jar filled with golden coins -->
      <g transform="translate(556, 186)">
        {jar(0, 0, 128, 170, pal["cream"], pal["shadow"], glow=True)}
        <circle cx="42" cy="140" r="16" fill="{pal["accent"]}"/>
        <circle cx="84" cy="142" r="16" fill="{pal["accent"]}"/>
        <circle cx="64" cy="116" r="17" fill="{pal["accent"]}"/>
        <circle cx="46" cy="92" r="14" fill="{pal["accent_soft"]}"/>
        <circle cx="84" cy="90" r="14" fill="{pal["accent_soft"]}"/>
        <circle cx="64" cy="68" r="12" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s023_05(pal: dict) -> str:
    """Libertarian paternalism: Schiphol etched tiny fly target guiding gentle aim."""
    return wrap_svg(f'''
      {floor_band(pal, 384)}
      <!-- Smooth luminous ceramic basin oval -->
      <ellipse cx="400" cy="212" rx="224" ry="152" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <ellipse cx="400" cy="212" rx="184" ry="120" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.5"/>
      <!-- Concentric gentle aiming ripples -->
      <circle cx="386" cy="236" r="96" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.4"/>
      <circle cx="386" cy="236" r="56" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.65"/>
      {halo(386, 236, 44, pal["accent"], 0.55, 0.2)}
      <!-- Tiny crisp etched fly silhouette -->
      <g transform="translate(386, 236)">
        <ellipse cx="-11" cy="-6" rx="12" ry="6" transform="rotate(-30 -11 -6)" fill="{pal["cream"]}" opacity="0.88"/>
        <ellipse cx="11" cy="-6" rx="12" ry="6" transform="rotate(30 11 -6)" fill="{pal["cream"]}" opacity="0.88"/>
        <ellipse cx="0" cy="2" rx="6" ry="11" fill="{pal["shadow"]}"/>
        <circle cx="0" cy="-10" r="4.5" fill="{pal["shadow"]}"/>
      </g>
      <!-- Gentle dotted guide arc curving toward the dot -->
      <path d="M 118 88 Q 260 120 354 212" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 8"/>
      <polygon points="362,220 340,214 354,198" fill="{pal["accent"]}"/>
      <!-- Sparkles showing clean outcome -->
      {star4(588, 114, 15, pal["accent"])}
      {star4(626, 148, 10, pal["cream"])}
      {star4(188, 304, 12, pal["cream"])}
    ''')


def _s023_06(pal: dict) -> str:
    """Social norms nudge: neighborhood houses compared against average + smile badge."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Neighborhood average dashed reference line -->
      <line x1="76" y1="212" x2="724" y2="212" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="8 8" opacity="0.68"/>
      <!-- House 1: high consumer nudged down -->
      <g transform="translate(132, 0)">
        <rect x="28" y="106" width="84" height="266" rx="8" fill="{pal["muted"]}" opacity="0.72"/>
        <polygon points="12,116 70,68 128,116" fill="{pal["muted"]}"/>
        <!-- Downward nudge arrow -->
        <line x1="140" y1="126" x2="140" y2="196" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="140,208 126,184 154,184" fill="{pal["accent"]}"/>
      </g>
      <!-- House 2: average neighbor -->
      <g transform="translate(332, 0)">
        <rect x="28" y="212" width="84" height="160" rx="8" fill="{pal["soft"]}"/>
        <polygon points="12,220 70,174 128,220" fill="{pal["cream"]}" opacity="0.88"/>
      </g>
      <!-- House 3: virtuous low consumer wearing radiant smile badge -->
      <g transform="translate(532, 0)">
        <rect x="28" y="256" width="84" height="116" rx="8" fill="{pal["accent"]}"/>
        <polygon points="12,262 70,222 128,262" fill="{pal["cream"]}"/>
        <!-- Glowing smile orb above roof -->
        {halo(70, 148, 50, pal["accent"], 0.48, 0.18)}
        <circle cx="70" cy="148" r="32" fill="{pal["cream"]}"/>
        <circle cx="59" cy="142" r="3.8" fill="{pal["shadow"]}"/>
        <circle cx="81" cy="142" r="3.8" fill="{pal["shadow"]}"/>
        <path d="M 55 154 Q 70 170 85 154" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      </g>
    ''')


def _s023_07(pal: dict) -> str:
    """Anchoring effect: heavy anchor fixes starting point high vs light anchor low."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Giant heavy anchor pulling estimate bar high -->
      <g transform="translate(200, 118)">
        <line x1="0" y1="-52" x2="0" y2="18" stroke="{pal["cream"]}" stroke-width="6"/>
        <circle cx="0" cy="-60" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="6"/>
        <line x1="-54" y1="36" x2="54" y2="36" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <path d="M -82 146 A 84 84 0 0 0 82 146" fill="none" stroke="{pal["accent"]}" stroke-width="16" stroke-linecap="round"/>
        <line x1="0" y1="18" x2="0" y2="212" stroke="{pal["accent"]}" stroke-width="16" stroke-linecap="round"/>
        <!-- High horizontal datum indicator -->
        <line x1="-116" y1="-16" x2="116" y2="-16" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      </g>
      <!-- RIGHT: Small light anchor setting estimate bar much lower -->
      <g transform="translate(600, 224)">
        <line x1="0" y1="-40" x2="0" y2="10" stroke="{pal["soft"]}" stroke-width="4"/>
        <circle cx="0" cy="-46" r="10" fill="none" stroke="{pal["soft"]}" stroke-width="4"/>
        <line x1="-30" y1="22" x2="30" y2="22" stroke="{pal["soft"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M -46 86 A 48 48 0 0 0 46 86" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <line x1="0" y1="10" x2="0" y2="120" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <!-- Low horizontal datum indicator -->
        <line x1="-116" y1="0" x2="116" y2="0" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6"/>
      </g>
    ''')


def _s023_08(pal: dict) -> str:
    """Availability heuristic: vivid quake wave + big shield fading down calm timeline."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Baseline seismic timeline flowing left to right -->
      <polyline points="68,284 118,284 146,162 176,348 206,120 238,318 268,236 296,284 368,284 468,284 568,284 732,284"
                fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- LEFT: Giant protective insurance shield during vivid memory -->
      <g transform="translate(206, 178)">
        {halo(0, -18, 92, pal["accent"], 0.42, 0.14)}
        <path d="M -52 -66 L 0 -86 L 52 -66 L 52 -4 C 52 38 0 64 0 64 C 0 64 -52 38 -52 -4 Z"
              fill="{pal["cream"]}" opacity="0.92"/>
        <path d="M -28 -44 L 0 -56 L 28 -44 L 28 -6 C 28 20 0 38 0 38 C 0 38 -28 20 -28 -6 Z"
              fill="{pal["accent"]}"/>
      </g>
      <!-- MID: Smaller fading shield -->
      <g transform="translate(466, 224)" opacity="0.58">
        <path d="M -30 -38 L 0 -50 L 30 -38 L 30 -2 C 30 22 0 38 0 38 C 0 38 -30 22 -30 -2 Z"
              fill="{pal["soft"]}"/>
      </g>
      <!-- RIGHT: Tiny faint forgotten shield -->
      <g transform="translate(658, 250)" opacity="0.3">
        <path d="M -18 -22 L 0 -28 L 18 -22 L 18 0 C 18 14 0 22 0 22 C 0 22 -18 14 -18 0 Z"
              fill="{pal["muted"]}"/>
      </g>
      <!-- Fading arc -->
      <path d="M 276 116 Q 486 106 664 214" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.55"/>
    ''')


def _s023_09(pal: dict) -> str:
    """Timely feedback: dark blind film strip vs instant glowing camera/gauge signal."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Old dark blurry film strip -->
      <g transform="translate(96, 134)" opacity="0.72">
        <rect x="0" y="0" width="208" height="148" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="18" y="18" width="16" height="16" rx="3" fill="{pal["muted"]}"/>
        <rect x="18" y="66" width="16" height="16" rx="3" fill="{pal["muted"]}"/>
        <rect x="18" y="114" width="16" height="16" rx="3" fill="{pal["muted"]}"/>
        <rect x="174" y="18" width="16" height="16" rx="3" fill="{pal["muted"]}"/>
        <rect x="174" y="66" width="16" height="16" rx="3" fill="{pal["muted"]}"/>
        <rect x="174" y="114" width="16" height="16" rx="3" fill="{pal["muted"]}"/>
        <!-- Faint blurry shape inside -->
        <circle cx="104" cy="74" r="32" fill="{pal["muted"]}" opacity="0.45"/>
        <circle cx="104" cy="74" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="4 6" opacity="0.4"/>
      </g>
      <!-- RIGHT: Crisp instant digital viewfinder + glowing warning light -->
      <g transform="translate(474, 118)">
        {halo(126, 98, 128, pal["accent"], 0.36, 0.14)}
        <rect x="0" y="20" width="252" height="156" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="22" y="42" width="144" height="112" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <!-- Viewfinder corners + crisp peak -->
        <polygon points="38,136 82,78 118,116 142,92 154,136" fill="{pal["cream"]}" opacity="0.88"/>
        <circle cx="122" cy="64" r="10" fill="{pal["accent"]}"/>
        <!-- Immediate glowing alert dial beside screen -->
        <circle cx="206" cy="98" r="28" fill="{pal["accent"]}"/>
        <line x1="206" y1="82" x2="206" y2="100" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="206" cy="112" r="3.5" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s023_10(pal: dict) -> str:
    """Mapping numbers to results: abstract blocks translated into real photo & runner."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Abstract opaque data bars/matrix -->
      <g transform="translate(86, 134)" opacity="0.8">
        <rect x="0" y="0" width="186" height="168" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="28" y="34" width="44" height="22" rx="4" fill="{pal["muted"]}"/>
        <rect x="86" y="34" width="72" height="22" rx="4" fill="{pal["soft"]}"/>
        <rect x="28" y="72" width="130" height="22" rx="4" fill="{pal["muted"]}"/>
        <rect x="28" y="110" width="64" height="22" rx="4" fill="{pal["soft"]}"/>
        <rect x="108" y="110" width="50" height="22" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- CENTER: Radiant translation prism / arrow -->
      <polygon points="326,218 416,162 416,274" fill="{pal["accent"]}"/>
      <line x1="286" y1="218" x2="334" y2="218" stroke="{pal["cream"]}" stroke-width="5"/>
      <line x1="416" y1="192" x2="486" y2="152" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="416" y1="244" x2="486" y2="284" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- RIGHT TOP: Tangible framed photo print -->
      <g transform="translate(494, 88)">
        <rect x="0" y="0" width="212" height="122" rx="10" fill="{pal["cream"]}"/>
        <rect x="14" y="14" width="184" height="94" rx="4" fill="{pal["shadow"]}"/>
        <polygon points="26,96 74,44 122,82 152,58 186,96" fill="{pal["accent"]}"/>
        <circle cx="152" cy="36" r="10" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT BOTTOM: Tangible stopwatch & running figure icon -->
      <g transform="translate(494, 240)">
        <rect x="0" y="0" width="212" height="92" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="60" cy="46" r="28" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="52" y="10" width="16" height="8" rx="3" fill="{pal["cream"]}"/>
        <line x1="60" y1="46" x2="60" y2="28" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="60" y1="46" x2="74" y2="46" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Minimalist runner stride lines -->
        <circle cx="144" cy="24" r="9" fill="{pal["cream"]}"/>
        <polyline points="122,44 140,36 154,50 174,42" fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <polyline points="140,36 132,62 114,72" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
        <polyline points="132,62 156,64 166,78" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 32: La dittatura delle abitudini (Charles Duhigg) - 10 scenes
# ---------------------------------------------------------------------------

def _s032_01(pal: dict) -> str:
    """Cue, routine, reward: MIT T-maze with automated smooth path to glowing reward."""
    return wrap_svg(f'''
      <!-- T-maze architectural walls -->
      <path d="M 332 396 L 332 198 L 106 198 L 106 94 L 694 94 L 694 198 L 468 198 L 468 396"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5" stroke-linejoin="round"/>
      <!-- Subtle dim left dead-end arm -->
      <circle cx="164" cy="146" r="18" fill="{pal["muted"]}" opacity="0.28"/>
      <!-- Start cue ripple click at bottom -->
      {halo(400, 358, 48, pal["accent"], 0.6, 0.2)}
      <circle cx="400" cy="358" r="12" fill="{pal["accent"]}"/>
      <!-- Smooth golden automated routine path curving right -->
      <path d="M 400 342 L 400 198 Q 400 146 456 146 L 598 146"
            fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="612,146 586,130 586,162" fill="{pal["accent"]}"/>
      <!-- Glowing reward wedge (chocolate) on right arm -->
      {halo(642, 146, 52, pal["accent"], 0.5, 0.22)}
      <rect x="616" y="122" width="52" height="48" rx="8" fill="{pal["cream"]}"/>
      <line x1="634" y1="122" x2="634" y2="170" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="652" y1="122" x2="652" y2="170" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="616" y1="146" x2="668" y2="146" stroke="{pal["shadow"]}" stroke-width="3"/>
      <!-- Star glint -->
      {star4(642, 76, 12, pal["accent"])}
    ''')


def _s032_02(pal: dict) -> str:
    """Craving drives habits: toothbrush & minty sparkling swirl toward fresh shine."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {halo(468, 178, 146, pal["accent"], 0.34, 0.14)}
      <!-- Glowing mint sparkle ribbon sweeping upward -->
      <path d="M 192 288 C 288 268 296 156 420 148 C 510 142 548 214 636 168"
            fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 218 312 C 324 294 334 186 446 178 C 524 172 562 234 652 194"
            fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="10 10" stroke-linecap="round" opacity="0.72"/>
      <!-- Angled crisp toothbrush -->
      <g transform="translate(118, 304) rotate(-18)">
        <rect x="0" y="0" width="318" height="24" rx="12" fill="{pal["cream"]}"/>
        <rect x="244" y="-34" width="66" height="36" rx="8" fill="{pal["accent"]}"/>
        <line x1="258" y1="-34" x2="258" y2="0" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="274" y1="-34" x2="274" y2="0" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="290" y1="-34" x2="290" y2="0" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Radiant clean tooth / crescent freshness icon -->
      <g transform="translate(556, 172)">
        <path d="M -38 -22 C -38 -54 0 -46 0 -36 C 0 -46 38 -54 38 -22 C 38 14 26 54 14 54 C 6 54 4 22 0 22 C -4 22 -6 54 -14 54 C -26 54 -38 14 -38 -22 Z"
              fill="{pal["cream"]}"/>
      </g>
      {star4(492, 92, 18, pal["accent"])}
      {star4(634, 108, 14, pal["cream"])}
      {star4(628, 246, 11, pal["accent"])}
    ''')


def _s032_03(pal: dict) -> str:
    """Golden Rule: keep cue & reward locked, swap the cookie routine for a chat break."""
    return wrap_svg(f'''
      <!-- Main golden habit loop ring -->
      <circle cx="400" cy="222" r="134" fill="none" stroke="{pal["cream"]}" stroke-width="5" opacity="0.32"/>
      <path d="M 400 88 A 134 134 0 0 1 534 222" fill="none" stroke="{pal["accent"]}" stroke-width="7"/>
      <path d="M 400 356 A 134 134 0 0 1 266 222" fill="none" stroke="{pal["accent"]}" stroke-width="7"/>
      <!-- TOP CUE NODE: Clock kept fixed -->
      <g transform="translate(400, 88)">
        <circle cx="0" cy="0" r="38" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <line x1="0" y1="0" x2="0" y2="-18" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="14" y2="8" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- BOTTOM REWARD NODE: Warm social break bubbles kept fixed -->
      <g transform="translate(400, 356)">
        <circle cx="0" cy="0" r="38" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <rect x="-20" y="-14" width="26" height="18" rx="6" fill="{pal["cream"]}"/>
        <rect x="-4" y="0" width="26" height="18" rx="6" fill="{pal["accent"]}"/>
      </g>
      <!-- LEFT OLD ROUTINE: Crossed out cookie -->
      <g transform="translate(266, 222)" opacity="0.62">
        <circle cx="0" cy="0" r="36" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-10" cy="-8" r="4" fill="{pal["muted"]}"/>
        <circle cx="10" cy="-4" r="4" fill="{pal["muted"]}"/>
        <circle cx="-2" cy="12" r="4" fill="{pal["muted"]}"/>
        <line x1="-26" y1="-26" x2="26" y2="26" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- Swap arrow straight across center -->
      <line x1="316" y1="222" x2="472" y2="222" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 6"/>
      <polygon points="484,222 460,206 460,238" fill="{pal["accent"]}"/>
      <!-- RIGHT NEW ROUTINE: Friendly coffee cup & walk -->
      <g transform="translate(534, 222)">
        {halo(0, 0, 56, pal["accent"], 0.5, 0.2)}
        <circle cx="0" cy="0" r="38" fill="{pal["accent"]}"/>
        <path d="M -16 -8 L 16 -8 L 12 16 L -12 16 Z" fill="{pal["cream"]}"/>
        <path d="M 15 -4 Q 24 -4 24 4 Q 24 11 14 11" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
      </g>
    ''')


def _s032_04(pal: dict) -> str:
    """Keystone habit: central safety shield radiating ripples into gears & rising bar."""
    return wrap_svg(f'''
      <!-- Concentric ripple rings expanding outward -->
      <circle cx="400" cy="225" r="108" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.52"/>
      <circle cx="400" cy="225" r="168" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2" stroke-dasharray="8 8" opacity="0.4"/>
      <circle cx="400" cy="225" r="224" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 9" opacity="0.22"/>
      <!-- Satellite gears & rising efficiency chart driven by central keystone -->
      {gear(186, 152, 46, 35, 8, pal["cream"], pal["shadow"])}
      {gear(186, 294, 38, 28, 7, pal["soft"], pal["shadow"])}
      <g transform="translate(566, 168)">
        <rect x="0" y="68" width="24" height="44" rx="4" fill="{pal["soft"]}"/>
        <rect x="34" y="42" width="24" height="70" rx="4" fill="{pal["cream"]}"/>
        <rect x="68" y="8" width="24" height="104" rx="4" fill="{pal["accent"]}"/>
      </g>
      <!-- Central keystone safety shield -->
      {halo(400, 225, 86, pal["accent"], 0.55, 0.2)}
      <path d="M 400 144 L 468 170 L 468 232 C 468 278 400 310 400 310 C 400 310 332 278 332 232 L 332 170 Z"
            fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      {checkmark(400, 224, 30, pal["cream"], pal["shadow"])}
    ''')


def _s032_05(pal: dict) -> str:
    """Plan for hard moments: prepared script card softening jagged incoming waves."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Jagged incoming stress zig-zags -->
      <polyline points="68,148 124,116 146,166 196,124 218,176 266,142"
                fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="84,224 136,196 164,242 212,202 240,248 266,226"
                fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- CENTER: Calm prepared playbook / script card acting as buffer -->
      <g transform="translate(292, 96)">
        {halo(102, 134, 136, pal["accent"], 0.34, 0.14)}
        <rect x="0" y="0" width="204" height="252" rx="14" fill="{pal["cream"]}"/>
        <rect x="28" y="34" width="148" height="14" rx="7" fill="{pal["accent"]}"/>
        <!-- Checked rehearsed steps -->
        {checkmark(46, 94, 14, pal["accent"], pal["cream"])}
        <line x1="74" y1="94" x2="174" y2="94" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round"/>
        {checkmark(46, 144, 14, pal["accent"], pal["cream"])}
        <line x1="74" y1="144" x2="160" y2="144" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round"/>
        {checkmark(46, 194, 14, pal["accent"], pal["cream"])}
        <line x1="74" y1="194" x2="168" y2="194" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Soft smooth outgoing calm ripples + warm cup -->
      <path d="M 526 178 Q 574 162 622 178 T 718 178" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 526 218 Q 574 202 622 218 T 718 218" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 526 258 Q 574 242 622 258 T 718 258" fill="none" stroke="{pal["soft"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s032_06(pal: dict) -> str:
    """Group helps you believe: circle of supportive figures around warm glowing hearth."""
    pts = [
        (400, 98), (546, 152), (546, 286),
        (400, 342), (254, 286), (254, 152),
    ]
    links = "".join(
        f'<line x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[(i + 1) % 6][0]}" y2="{pts[(i + 1) % 6][1]}" '
        f'stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.72"/>'
        for i in range(6)
    )
    spokes = "".join(
        f'<line x1="400" y1="220" x2="{px}" y2="{py}" stroke="{pal["cream"]}" stroke-width="1.8" stroke-dasharray="5 6" opacity="0.32"/>'
        for px, py in pts
    )
    nodes = "".join(
        f'<circle cx="{px}" cy="{py}" r="28" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
        f'<circle cx="{px}" cy="{py - 6}" r="8" fill="{pal["cream"]}"/>'
        f'<path d="M {px - 14} {py + 14} Q {px} {py} {px + 14} {py + 14}" fill="{pal["cream"]}"/>'
        for px, py in pts
    )
    return wrap_svg(f'''
      <!-- Protective outer shadow ring held back by the circle -->
      <circle cx="400" cy="220" r="196" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.28"/>
      {halo(400, 220, 128, pal["accent"], 0.42, 0.16)}
      {spokes}
      {links}
      <!-- Warm central belief core star -->
      <circle cx="400" cy="220" r="34" fill="{pal["accent"]}"/>
      {star4(400, 220, 22, pal["cream"])}
      {nodes}
    ''')


def _s032_07(pal: dict) -> str:
    """Sense of control protects willpower: forced rigid cage vs free choice battery."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Rigid cage bars pressing down + drained battery -->
      <g transform="translate(106, 98)" opacity="0.76">
        <rect x="0" y="0" width="188" height="176" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="48" y1="0" x2="48" y2="176" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="94" y1="0" x2="94" y2="176" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="140" y1="0" x2="140" y2="176" stroke="{pal["muted"]}" stroke-width="4"/>
        <!-- Low drained willpower battery below -->
        <rect x="28" y="210" width="124" height="36" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <rect x="152" y="220" width="10" height="16" rx="2" fill="{pal["muted"]}"/>
        <rect x="34" y="216" width="24" height="24" rx="3" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Open unlocked doorway / autonomy + full glowing willpower battery -->
      <g transform="translate(504, 98)">
        {halo(94, 88, 122, pal["accent"], 0.38, 0.14)}
        <rect x="16" y="0" width="156" height="176" rx="12" fill="{pal["accent"]}"/>
        <polygon points="16,0 76,22 76,198 16,176" fill="{pal["cream"]}"/>
        <!-- Full charged willpower battery below -->
        <rect x="28" y="210" width="124" height="36" rx="6" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="152" y="220" width="10" height="16" rx="2" fill="{pal["cream"]}"/>
        <rect x="34" y="216" width="112" height="24" rx="3" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s032_08(pal: dict) -> str:
    """Crisis breaks old routines: rigid silo walls cracked open toward unified exit."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Three rigid vertical compartment silos cracked open in center -->
      <rect x="116" y="96" width="158" height="276" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="320" y="96" width="160" height="276" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="10 8"/>
      <rect x="526" y="96" width="158" height="276" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Dramatic crisis spark bursting open center dividing walls -->
      {halo(400, 224, 108, pal["accent"], 0.55, 0.22)}
      <polygon points="400,132 422,192 486,184 434,228 468,284 400,252 332,284 366,228 314,184 378,192"
               fill="{pal["accent"]}"/>
      <!-- Bright dashed arrows cutting across all compartments to open right exit -->
      <line x1="156" y1="224" x2="646" y2="224" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="10 8"/>
      <polygon points="658,224 630,206 630,242" fill="{pal["cream"]}"/>
      <!-- Open glowing exit doorway on right edge -->
      <rect x="652" y="168" width="44" height="112" rx="6" fill="{pal["accent"]}"/>
    ''')


def _s032_09(pal: dict) -> str:
    """Wrap the new in the familiar: bold new disc nestled between two classic records."""
    return wrap_svg(f'''
      <!-- Unified smooth radio wave ribbon flowing behind all three discs -->
      <path d="M 48 225 Q 140 162 232 225 T 400 225 T 568 225 T 752 225"
            fill="none" stroke="{pal["accent_soft"]}" stroke-width="10" opacity="0.45" stroke-linecap="round"/>
      <!-- Left familiar vinyl record -->
      <g transform="translate(200, 225)">
        <circle cx="0" cy="0" r="98" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="72" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
        <circle cx="0" cy="0" r="48" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
        <circle cx="0" cy="0" r="26" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="7" fill="{pal["shadow"]}"/>
      </g>
      <!-- Right familiar vinyl record -->
      <g transform="translate(600, 225)">
        <circle cx="0" cy="0" r="98" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="72" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
        <circle cx="0" cy="0" r="48" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
        <circle cx="0" cy="0" r="26" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="7" fill="{pal["shadow"]}"/>
      </g>
      <!-- Center bold new star-shaped hit cradled safely between them -->
      {halo(400, 225, 114, pal["accent"], 0.55, 0.22)}
      <circle cx="400" cy="225" r="78" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      {star4(400, 225, 52, pal["cream"])}
      <circle cx="400" cy="225" r="14" fill="{pal["shadow"]}"/>
    ''')


def _s032_10(pal: dict) -> str:
    """Weak ties make change last: central bus hub radiating inner ring to wide network."""
    outer = [
        (126, 134), (242, 76), (558, 76), (674, 134),
        (704, 272), (596, 356), (204, 356), (96, 272),
    ]
    inner = [(296, 146), (504, 146), (504, 298), (296, 298)]
    outer_lines = "".join(
        f'<line x1="{outer[i][0]}" y1="{outer[i][1]}" x2="{outer[(i + 1) % 8][0]}" y2="{outer[(i + 1) % 8][1]}" '
        f'stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.34"/>'
        for i in range(8)
    )
    bridge_lines = "".join(
        f'<line x1="{inner[i // 2][0]}" y1="{inner[i // 2][1]}" x2="{outer[i][0]}" y2="{outer[i][1]}" '
        f'stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.62"/>'
        for i in range(8)
    )
    inner_lines = "".join(
        f'<line x1="{inner[i][0]}" y1="{inner[i][1]}" x2="{inner[(i + 1) % 4][0]}" y2="{inner[(i + 1) % 4][1]}" '
        f'stroke="{pal["accent"]}" stroke-width="3.2"/>'
        for i in range(4)
    )
    outer_dots = "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{pal["cream"]}"/>' for x, y in outer)
    inner_dots = "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>' for x, y in inner)
    return wrap_svg(f'''
      {outer_lines}
      {bridge_lines}
      {inner_lines}
      {halo(400, 222, 86, pal["accent"], 0.42, 0.14)}
      <!-- Central stylized bus silhouette -->
      <rect x="336" y="182" width="128" height="72" rx="14" fill="{pal["cream"]}"/>
      <rect x="352" y="196" width="28" height="24" rx="4" fill="{pal["shadow"]}"/>
      <rect x="388" y="196" width="28" height="24" rx="4" fill="{pal["shadow"]}"/>
      <rect x="424" y="196" width="26" height="24" rx="4" fill="{pal["shadow"]}"/>
      <circle cx="364" cy="256" r="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="436" cy="256" r="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {inner_dots}
      {outer_dots}
    ''')


# ---------------------------------------------------------------------------
# Book 43: Mindset (Carol S. Dweck) - 9 scenes
# ---------------------------------------------------------------------------

def _s043_01(pal: dict) -> str:
    """Fixed vs growth mindset: closed rigid bell-jar vs open sketchbook growing up."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Closed laptop sealed inside rigid glass bell-jar -->
      <g transform="translate(96, 118)" opacity="0.78">
        <path d="M 24 218 L 24 114 A 80 80 0 0 1 184 114 L 184 218 Z"
              fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="48" y="156" width="112" height="16" rx="4" fill="{pal["muted"]}"/>
        <line x1="88" y1="98" x2="120" y2="130" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="120" y1="98" x2="88" y2="130" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <rect x="8" y="218" width="192" height="14" rx="6" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Open glowing sketchbook with rising compass curve & swatches -->
      <g transform="translate(468, 108)">
        {halo(132, 112, 128, pal["accent"], 0.36, 0.14)}
        <rect x="0" y="138" width="248" height="106" rx="10" fill="{pal["cream"]}"/>
        <line x1="124" y1="142" x2="124" y2="240" stroke="{pal["muted"]}" stroke-width="2" opacity="0.4"/>
        <rect x="24" y="160" width="76" height="22" rx="4" fill="{pal["accent"]}" opacity="0.8"/>
        <rect x="24" y="196" width="76" height="22" rx="4" fill="{pal["soft"]}"/>
        <polyline points="144,218 174,186 202,196 228,154" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Sprouting upward golden arrow rising right out of book -->
        <path d="M 124 138 Q 146 66 206 38" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <polygon points="218,32 192,32 204,54" fill="{pal["accent"]}"/>
        {star4(228, 18, 12, pal["cream"])}
      </g>
    ''')


def _s043_02(pal: dict) -> str:
    """Failure as information: tilted slide examined under lens turning into retry arc."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Tilted presentation card with single highlighted data node -->
      <g transform="translate(152, 114) rotate(-6)">
        <rect x="0" y="0" width="318" height="202" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="30" y="34" width="128" height="12" rx="6" fill="{pal["muted"]}"/>
        <polyline points="36,154 96,104 148,136 208,68 278,122" fill="none" stroke="{pal["soft"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="208" cy="68" r="14" fill="{pal["accent"]}"/>
      </g>
      <!-- Bright magnifying lens isolating the mistake as data -->
      <g transform="translate(362, 182)">
        {halo(0, 0, 82, pal["accent"], 0.55, 0.2)}
        <rect x="52" y="52" width="18" height="86" rx="8" fill="{pal["cream"]}" transform="rotate(-45 61 52)"/>
        <circle cx="0" cy="0" r="68" fill="{pal["bg_mid"]}" fill-opacity="0.7" stroke="{pal["accent"]}" stroke-width="8"/>
        <circle cx="0" cy="0" r="18" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="6" fill="{pal["cream"]}"/>
      </g>
      <!-- Confident circular retry loop arrow surging forward right -->
      <path d="M 464 142 A 96 96 0 1 1 516 286" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="502,292 528,298 524,270" fill="{pal["cream"]}"/>
    ''')


def _s043_03(pal: dict) -> str:
    """The power of 'not yet': staircase upward past halfway checkpoint toward summit star."""
    steps = [
        (104, 336, 114, 36),
        (218, 286, 114, 86),
        (332, 236, 114, 136),
        (446, 186, 114, 186),
        (560, 136, 136, 236),
    ]
    step_svg = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{pal["accent"] if i == 2 else pal["soft"] if i < 2 else pal["cream"]}" opacity="{0.95 if i == 2 else 0.72 if i < 2 else 0.9}"/>'
        for i, (x, y, w, h) in enumerate(steps)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Faint glowing summit aura -->
      {halo(628, 86, 78, pal["accent"], 0.45, 0.2)}
      {star4(628, 86, 28, pal["cream"])}
      {step_svg}
      <!-- Climbing figure right at halfway 'not yet' checkpoint step -->
      {figure(388, 128, pal["cream"], 0.78)}
      <!-- Halfway flag/beacon pulsing forward -->
      <line x1="432" y1="236" x2="432" y2="148" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="432,148 474,162 432,176" fill="{pal["accent"]}"/>
      <!-- Upward dotted continuation curve -->
      <path d="M 468 156 Q 538 110 598 92" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7"/>
    ''')


def _s043_04(pal: dict) -> str:
    """Praise effort, not talent: easy rigid 2-piece puzzle vs bold challenging climb."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Shiny rigid crown protecting tiny easy 2-block puzzle -->
      <g transform="translate(106, 114)" opacity="0.78">
        <polygon points="56,42 66,8 88,28 104,0 120,28 142,8 152,42" fill="{pal["muted"]}"/>
        <rect x="34" y="132" width="66" height="66" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <rect x="108" y="132" width="66" height="66" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <line x1="20" y1="224" x2="188" y2="224" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- RIGHT: Radiant multi-piece interlocking challenging puzzle stack -->
      <g transform="translate(476, 86)">
        {halo(122, 134, 132, pal["accent"], 0.42, 0.16)}
        <rect x="26" y="184" width="64" height="64" rx="10" fill="{pal["cream"]}"/>
        <rect x="96" y="184" width="64" height="64" rx="10" fill="{pal["soft"]}"/>
        <rect x="166" y="184" width="64" height="64" rx="10" fill="{pal["cream"]}"/>
        <rect x="60" y="114" width="64" height="64" rx="10" fill="{pal["accent"]}"/>
        <rect x="130" y="114" width="64" height="64" rx="10" fill="{pal["cream"]}"/>
        <!-- Top golden keystone piece clicking into place -->
        <rect x="95" y="28" width="64" height="64" rx="10" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <line x1="127" y1="98" x2="127" y2="112" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="4 4"/>
        {star4(204, 52, 14, pal["cream"])}
      </g>
    ''')


def _s043_05(pal: dict) -> str:
    """Effort is not shameful: graceful iceberg performance above vs practice below."""
    return wrap_svg(f'''
      <!-- Stage / waterline dividing visible mastery from hidden practice -->
      <rect x="0" y="214" width="800" height="236" fill="{pal["shadow"]}" opacity="0.68"/>
      <line x1="0" y1="214" x2="800" y2="214" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- ABOVE: Spotlight & sleek effortless peak / stage arc -->
      <polygon points="340,26 460,26 564,214 236,214" fill="{pal["accent"]}" opacity="0.16"/>
      <polygon points="312,214 400,88 488,214" fill="{pal["cream"]}"/>
      {star4(400, 62, 16, pal["accent"])}
      <!-- BELOW: Deep broad iceberg base packed with gears, draft sheets & effort -->
      <polygon points="186,214 614,214 548,386 252,386" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <!-- Layered hidden practice artifacts -->
      {gear(286, 286, 36, 26, 7, pal["accent"], pal["shadow"])}
      {gear(514, 294, 32, 24, 6, pal["soft"], pal["shadow"])}
      <rect x="358" y="246" width="84" height="58" rx="6" fill="{pal["cream"]}" opacity="0.9"/>
      <line x1="372" y1="264" x2="428" y2="264" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="372" y1="282" x2="416" y2="282" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Crumpled trial dots along base -->
      <circle cx="348" cy="348" r="10" fill="{pal["muted"]}"/>
      <circle cx="394" cy="354" r="12" fill="{pal["accent"]}"/>
      <circle cx="446" cy="346" r="10" fill="{pal["muted"]}"/>
    ''')


def _s043_06(pal: dict) -> str:
    """Growth mindset in relationships: cracked spark healed by restorative arch."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Sofa base silhouette -->
      <rect x="168" y="268" width="464" height="72" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="196" y="340" width="16" height="32" fill="{pal["shadow"]}"/>
      <rect x="588" y="340" width="16" height="32" fill="{pal["shadow"]}"/>
      <!-- Two figures sitting on sofa -->
      {figure(278, 152, pal["cream"], 0.88)}
      {figure(522, 152, pal["soft"], 0.88)}
      <!-- Faint past lightning crack low between them -->
      <polyline points="400,202 384,228 416,244 398,266" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" opacity="0.55"/>
      <!-- Radiant warm restorative dialogue arch overhead -->
      <path d="M 278 118 A 122 86 0 0 1 522 118" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      {halo(400, 68, 42, pal["accent"], 0.55, 0.22)}
      <path d="M 400 84 C 378 68 378 52 391 49 C 397 48 399 52 400 55 C 401 52 403 48 409 49 C 422 52 422 68 400 84 Z"
            fill="{pal["cream"]}"/>
    ''')


def _s043_07(pal: dict) -> str:
    """The brain is a muscle: expanding synaptic network glowing stronger with training."""
    nodes = [(432, 146), (488, 118), (546, 156), (504, 214), (562, 248), (446, 266), (412, 206)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (5, 6), (6, 0), (0, 3), (2, 4), (6, 3)]
    net = "".join(
        f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" '
        f'stroke="{pal["accent"]}" stroke-width="3.2" opacity="0.8"/>'
        for a, b in edges
    )
    dots = "".join(
        f'<circle cx="{nx}" cy="{ny}" r="11" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>'
        for nx, ny in nodes
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(488, 194, 134, pal["accent"], 0.36, 0.14)}
      <!-- Stylized dual-hemisphere brain outline -->
      <path d="M 396 108 C 316 86 244 134 252 204 C 242 256 292 316 396 300 Z"
            fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <path d="M 404 108 C 492 84 584 128 574 204 C 588 264 522 318 404 300 Z"
            fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <!-- Left simple dormant creases -->
      <path d="M 326 156 Q 352 174 332 208" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 294 216 Q 324 232 308 262" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Right thriving luminous synaptic connections -->
      {net}
      {dots}
      <!-- Minimalist barbell icon symbolizing training below -->
      <g transform="translate(400, 344)">
        <line x1="-88" y1="0" x2="88" y2="0" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <rect x="-102" y="-20" width="20" height="40" rx="5" fill="{pal["accent"]}"/>
        <rect x="82" y="-20" width="20" height="40" rx="5" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s043_08(pal: dict) -> str:
    """Genius-complex boss: isolated dark crown pedestal ignoring tiny team warnings."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall solitary shadowed pedestal rising up the center -->
      <rect x="332" y="168" width="136" height="208" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Boss figure isolated on top wearing oversized dark crown -->
      {figure(400, 96, pal["cream"], 0.72)}
      <polygon points="366,76 374,40 388,58 400,32 412,58 426,40 434,76" fill="{pal["accent"]}"/>
      <!-- Dark blindfold band across boss's eyes -->
      <rect x="378" y="88" width="44" height="10" rx="3" fill="{pal["shadow"]}"/>
      <!-- Small talented team figures pushed far out left and right -->
      {figure(124, 246, pal["soft"], 0.62, 0.78)}
      {figure(208, 258, pal["muted"], 0.56, 0.62)}
      {figure(592, 258, pal["muted"], 0.56, 0.62)}
      {figure(676, 246, pal["soft"], 0.62, 0.78)}
      <!-- Tiny sharp warning dots blocked at the pedestal walls -->
      <circle cx="294" cy="242" r="9" fill="{pal["accent"]}" opacity="0.8"/>
      <circle cx="506" cy="242" r="9" fill="{pal["accent"]}" opacity="0.8"/>
      <line x1="316" y1="204" x2="316" y2="306" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.5"/>
      <line x1="484" y1="204" x2="484" y2="306" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.5"/>
    ''')


def _s043_09(pal: dict) -> str:
    """Beware false growth mindset: sterile effort wheel vs guided strategy compass."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Spinning sterile hamster/effort wheel going nowhere -->
      <g transform="translate(200, 212)" opacity="0.72">
        <circle cx="0" cy="0" r="102" fill="none" stroke="{pal["muted"]}" stroke-width="10"/>
        <circle cx="0" cy="0" r="68" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="8 8"/>
        <line x1="-102" y1="0" x2="102" y2="0" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="0" y1="-102" x2="0" y2="102" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Sweat drop fading -->
        <path d="M 0 -22 C 16 0 16 20 0 20 C -16 20 -16 0 0 -22 Z" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Focused compass needle guiding effort cleanly toward target star -->
      <g transform="translate(568, 212)">
        {halo(0, 0, 114, pal["accent"], 0.42, 0.14)}
        <circle cx="0" cy="0" r="78" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4.5"/>
        <!-- Compass needle pointing smartly northeast toward star -->
        <polygon points="0,0 50,-50 -10,-16" fill="{pal["accent"]}"/>
        <polygon points="0,0 -44,44 10,16" fill="{pal["cream"]}" opacity="0.72"/>
        <circle cx="0" cy="0" r="10" fill="{pal["cream"]}"/>
        <!-- Target star achieved -->
        {star4(98, -94, 24, pal["accent"])}
        <line x1="56" y1="-54" x2="80" y2="-76" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 5"/>
      </g>
    ''')


SCENES_BY_BOOK = {
    14: [
        _s014_01, _s014_02, _s014_03, _s014_04, _s014_05, _s014_06,
        _s014_07, _s014_08, _s014_09, _s014_10, _s014_11, _s014_12,
    ],
    23: [
        _s023_01, _s023_02, _s023_03, _s023_04, _s023_05,
        _s023_06, _s023_07, _s023_08, _s023_09, _s023_10,
    ],
    32: [
        _s032_01, _s032_02, _s032_03, _s032_04, _s032_05,
        _s032_06, _s032_07, _s032_08, _s032_09, _s032_10,
    ],
    43: [
        _s043_01, _s043_02, _s043_03, _s043_04, _s043_05,
        _s043_06, _s043_07, _s043_08, _s043_09,
    ],
}
