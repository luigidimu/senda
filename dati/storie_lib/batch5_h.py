from .base import blend, checkmark, derive_palette, figure, floor_band, gear, halo, jar, split_divider, star4, wrap_svg


# ─────────────────────────────────────────────────────────────────────────────
# Book 19: Attached (Amir Levine & Rachel Heller) — 9 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s019_01(pal: dict) -> str:
    """Three attachment styles waiting 4 hours for a reply."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle triptych dividers -->
      <line x1="274" y1="48" x2="274" y2="372" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="5 7" opacity="0.22"/>
      <line x1="526" y1="48" x2="526" y2="372" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="5 7" opacity="0.22"/>

      <!-- Left: Secure (calm phone, steady clock & soft halo) -->
      <g transform="translate(154, 0)">
        {halo(0, 148, 72, pal["accent"], 0.32, 0.12)}
        <rect x="-26" y="210" width="52" height="90" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="-10" y1="286" x2="10" y2="286" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <circle cx="0" cy="148" r="32" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="0" y1="148" x2="0" y2="128" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="148" x2="16" y2="148" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        {checkmark(0, 336, 17, pal["accent"], pal["cream"])}
      </g>

      <!-- Center: Anxious (pulsing rings, repeated stacked chat bubbles) -->
      <g transform="translate(400, 0)">
        <circle cx="0" cy="240" r="88" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.22"/>
        <circle cx="0" cy="240" r="66" fill="none" stroke="{pal["accent"]}" stroke-width="2.2" opacity="0.38"/>
        <rect x="-28" y="206" width="56" height="94" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <rect x="-18" y="220" width="36" height="14" rx="4" fill="{pal["accent"]}" opacity="0.85"/>
        <rect x="-18" y="240" width="28" height="14" rx="4" fill="{pal["cream"]}" opacity="0.8"/>
        <rect x="-18" y="260" width="36" height="14" rx="4" fill="{pal["accent"]}" opacity="0.85"/>
        <!-- Repeated worried thought bubbles above -->
        <rect x="-58" y="96" width="68" height="32" rx="12" fill="{pal["accent"]}" opacity="0.72"/>
        <rect x="-12" y="136" width="70" height="32" rx="12" fill="{pal["cream"]}" opacity="0.85"/>
        <circle cx="0" cy="184" r="6" fill="{pal["accent"]}"/>
        <circle cx="-14" cy="196" r="4" fill="{pal["accent"]}" opacity="0.7"/>
        <line x1="-18" y1="112" x2="-4" y2="112" stroke="{pal["shadow"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="8" y1="152" x2="36" y2="152" stroke="{pal["shadow"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>

      <!-- Right: Avoidant (phone flipped away behind a closed barrier arc) -->
      <g transform="translate(646, 0)">
        <rect x="-56" y="114" width="112" height="222" rx="16" fill="{pal["shadow"]}" opacity="0.55" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 6"/>
        <path d="M -38 290 L -38 186 Q -38 148 0 148 Q 38 148 38 186 L 38 290" fill="none" stroke="{pal["muted"]}" stroke-width="5" opacity="0.72"/>
        <g transform="translate(-14, 260) rotate(-18)">
          <rect x="-26" y="-42" width="52" height="84" rx="9" fill="{pal["muted"]}" opacity="0.65" stroke="{pal["cream"]}" stroke-width="2.5"/>
          <line x1="-10" y1="0" x2="10" y2="0" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
        </g>
        <path d="M 38 228 L 70 228 M 58 214 L 74 228 L 58 242" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.75"/>
      </g>
    ''')


def _s019_02(pal: dict) -> str:
    """Biological need for closeness: holding hands calms the nervous system wave."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Calm glowing core aura behind joined hands -->
      {halo(400, 224, 134, pal["accent"], 0.36, 0.14)}
      {halo(400, 224, 72, pal["accent"], 0.55, 0.22)}
      <!-- Two figures standing close -->
      {figure(292, 132, pal["cream"], 0.92)}
      {figure(508, 132, pal["cream"], 0.92)}
      <!-- Reaching arms joined at center -->
      <line x1="316" y1="208" x2="394" y2="226" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <line x1="484" y1="208" x2="406" y2="226" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <circle cx="400" cy="226" r="18" fill="{pal["accent"]}"/>
      <circle cx="400" cy="226" r="8" fill="{pal["cream"]}"/>
      <!-- Nervous system signal calming from jagged outside to smooth center -->
      <polyline points="62,226 88,184 108,266 128,176 148,272 168,198 188,248 214,226"
                fill="none" stroke="{pal["muted"]}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" opacity="0.72"/>
      <path d="M 214 226 Q 260 214 306 226 T 400 226 T 494 226 T 586 226"
            fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <polyline points="586,226 612,248 632,198 652,272 672,176 692,266 712,184 738,226"
                fill="none" stroke="{pal["muted"]}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" opacity="0.72"/>
      <!-- Soft pulse stars overhead -->
      {star4(400, 92, 13, pal["accent"])}
      {star4(344, 108, 7, pal["cream"])}
      {star4(456, 108, 7, pal["cream"])}
    ''')


def _s019_03(pal: dict) -> str:
    """Dependency paradox: secure base on park bench lets child climb the tall slide."""
    return wrap_svg(f'''
      {floor_band(pal, 358)}
      <!-- Distant park bushes -->
      <circle cx="150" cy="348" r="56" fill="{pal["shadow"]}" opacity="0.7"/>
      <circle cx="220" cy="356" r="42" fill="{pal["shadow"]}" opacity="0.7"/>
      <circle cx="664" cy="346" r="58" fill="{pal["shadow"]}" opacity="0.7"/>
      <!-- Left: Calm park bench + secure base figure with warm halo -->
      {halo(182, 240, 108, pal["accent"], 0.36, 0.14)}
      <rect x="92" y="294" width="180" height="16" rx="5" fill="{pal["soft"]}"/>
      <rect x="108" y="310" width="12" height="48" fill="{pal["muted"]}"/>
      <rect x="244" y="310" width="12" height="48" fill="{pal["muted"]}"/>
      <rect x="96" y="248" width="172" height="24" rx="5" fill="{pal["soft"]}" opacity="0.75"/>
      <!-- Seated parent silhouette -->
      <circle cx="182" cy="194" r="21" fill="{pal["cream"]}"/>
      <path d="M 154 294 L 154 242 A 28 28 0 0 1 210 242 L 210 294 Z" fill="{pal["cream"]}"/>

      <!-- Reassuring golden dotted arc linking secure base to exploring child -->
      <path d="M 218 192 Q 368 82 508 162" fill="none" stroke="{pal["accent"]}" stroke-width="3.2" stroke-dasharray="6 8" opacity="0.78"/>
      {star4(368, 124, 12, pal["accent"])}

      <!-- Right: Tall playground slide -->
      <line x1="472" y1="358" x2="532" y2="148" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="484" y1="316" x2="516" y2="316" stroke="{pal["muted"]}" stroke-width="5"/>
      <line x1="494" y1="276" x2="526" y2="276" stroke="{pal["muted"]}" stroke-width="5"/>
      <line x1="504" y1="236" x2="536" y2="236" stroke="{pal["muted"]}" stroke-width="5"/>
      <line x1="514" y1="196" x2="546" y2="196" stroke="{pal["muted"]}" stroke-width="5"/>
      <!-- Platform & sweeping slide chute -->
      <rect x="520" y="142" width="58" height="14" rx="4" fill="{pal["cream"]}"/>
      <line x1="566" y1="156" x2="566" y2="358" stroke="{pal["muted"]}" stroke-width="8"/>
      <path d="M 564 152 Q 618 272 722 346" fill="none" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
      <path d="M 564 152 Q 618 272 722 346" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65" stroke-linecap="round"/>
      <!-- Child silhouette happily climbing near the top -->
      {figure(504, 174, pal["accent"], 0.48)}
    ''')


def _s019_04(pal: dict) -> str:
    """Anxious-avoidant trap: three frantic messages trigger phone-flip silence loop."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- Left: Anxious sender firing 3 escalating bubbles -->
      {figure(132, 166, pal["cream"], 0.84)}
      <rect x="196" y="112" width="146" height="36" rx="14" fill="{pal["accent"]}"/>
      <line x1="216" y1="130" x2="314" y2="130" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <rect x="210" y="162" width="150" height="36" rx="14" fill="{pal["accent"]}" opacity="0.9"/>
      <line x1="230" y1="180" x2="334" y2="180" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <rect x="224" y="212" width="146" height="36" rx="14" fill="{pal["cream"]}"/>
      <line x1="244" y1="230" x2="342" y2="230" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Alarm pulse around sender -->
      <path d="M 96 122 A 48 48 0 0 1 168 122" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.7"/>
      <path d="M 80 108 A 66 66 0 0 1 184 108" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.4"/>

      <!-- Right: Avoidant partner flipping phone face-down behind shield -->
      {figure(668, 166, pal["muted"], 0.84)}
      <!-- Table & flipped dark phone -->
      <rect x="466" y="256" width="148" height="14" rx="5" fill="{pal["soft"]}"/>
      <rect x="504" y="242" width="72" height="12" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Flip motion arc -->
      <path d="M 488 212 Q 540 166 592 222" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.6"/>
      <!-- Vertical cold silence shield -->
      <line x1="442" y1="110" x2="442" y2="286" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.8"/>

      <!-- Feedback loop arrow underneath bouncing back to anxious alarm -->
      <path d="M 540 296 Q 400 398 242 296" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7"/>
      <polygon points="228,288 254,288 242,310" fill="{pal["accent"]}"/>
      <path d="M 278 96 Q 400 36 522 96" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.5"/>
      <polygon points="536,104 510,104 522,82" fill="{pal["cream"]}" opacity="0.5"/>
    ''')


def _s019_05(pal: dict) -> str:
    """Communicate needs directly: clear message + clock beats silent cold shoulder."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- Left: Dim silent wall / tangled indirect darts -->
      <g transform="translate(88, 120)" opacity="0.6">
        <rect x="18" y="34" width="186" height="122" rx="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="7 7"/>
        <path d="M 56 88 Q 84 62 110 92 T 164 84" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="78" y1="120" x2="146" y2="120" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Padlock symbol for closed silence -->
        <rect x="86" y="180" width="50" height="40" rx="8" fill="{pal["muted"]}"/>
        <path d="M 96 180 L 96 164 A 15 15 0 0 1 126 164 L 126 180" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
      </g>

      <!-- Right: Clear direct speech bubble with clock icon & checkmark -->
      <g transform="translate(464, 98)">
        {halo(138, 120, 124, pal["accent"], 0.4, 0.14)}
        <rect x="8" y="28" width="256" height="148" rx="26" fill="{pal["cream"]}"/>
        <polygon points="56,176 92,176 48,218" fill="{pal["cream"]}"/>
        <!-- Clock inside clear message -->
        <circle cx="78" cy="102" r="36" fill="{pal["shadow"]}"/>
        <line x1="78" y1="102" x2="78" y2="78" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="78" y1="102" x2="96" y2="112" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Crisp minimal message lines -->
        <rect x="134" y="80" width="98" height="12" rx="6" fill="{pal["shadow"]}"/>
        <rect x="134" y="108" width="76" height="10" rx="5" fill="{pal["accent"]}"/>
        <rect x="134" y="132" width="52" height="8" rx="4" fill="{pal["muted"]}"/>
        {checkmark(244, 42, 22, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s019_06(pal: dict) -> str:
    """Attachment styles can shift: jagged alarm wave softens into steady calm."""
    steps = [130, 290, 450, 610]
    bars = []
    for i, x in enumerate(steps):
        col = pal["accent"] if i == 3 else (pal["soft"] if i == 2 else pal["muted"])
        op = 0.92 if i == 3 else 0.45 + i * 0.12
        bars.append(f'<rect x="{x - 44}" y="{322 - i * 16}" width="88" height="{48 + i * 16}" rx="10" fill="{col}" opacity="{op:.2f}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {"".join(bars)}
      <!-- Progressive wave morphing from high alarm to gentle flat calm -->
      <path d="M 76 198 L 100 106 L 122 256 L 144 96 L 168 242 L 194 148 L 220 226 L 252 152 L 284 222 L 316 168 L 352 212 Q 396 176 440 198 T 540 198 T 690 198"
            fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Glowing calm destination beacon at right -->
      {halo(610, 198, 92, pal["accent"], 0.48, 0.18)}
      <circle cx="610" cy="198" r="24" fill="{pal["accent"]}"/>
      {checkmark(610, 198, 24, pal["accent"], pal["cream"])}
      <!-- Subtle steady anchor dots along right side -->
      <circle cx="450" cy="198" r="7" fill="{pal["cream"]}"/>
      <circle cx="530" cy="198" r="7" fill="{pal["accent"]}"/>
      {star4(690, 126, 12, pal["accent"])}
      {star4(548, 108, 8, pal["cream"])}
    ''')


def _s019_07(pal: dict) -> str:
    """When chemistry is just alarm: roller coaster spikes vs calm steady beacon."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- Left: Volatile roller-coaster loop -->
      <g transform="translate(46, 0)">
        <path d="M 16 286 Q 76 74 134 242 T 236 122 T 318 282"
              fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <circle cx="176" cy="166" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.72"/>
        <!-- Support struts -->
        <line x1="88" y1="194" x2="88" y2="368" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.5"/>
        <line x1="236" y1="122" x2="236" y2="368" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.5"/>
        <circle cx="176" cy="120" r="10" fill="{pal["accent"]}"/>
        <!-- Tiny spark spikes -->
        <line x1="176" y1="90" x2="176" y2="104" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="146" y1="100" x2="156" y2="110" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="206" y1="100" x2="196" y2="110" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      </g>

      <!-- Right: Calm glowing lighthouse / steady horizontal path -->
      <g transform="translate(600, 0)">
        {halo(0, 146, 118, pal["accent"], 0.42, 0.14)}
        <polygon points="-28,368 -16,162 16,162 28,368" fill="{pal["cream"]}"/>
        <rect x="-22" y="138" width="44" height="24" rx="4" fill="{pal["accent"]}"/>
        <polygon points="-26,138 0,112 26,138" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="-18" y="218" width="36" height="26" fill="{pal["accent"]}" opacity="0.88"/>
        <rect x="-22" y="286" width="44" height="26" fill="{pal["accent"]}" opacity="0.88"/>
        <!-- Steady warm beam sweeping smoothly horizontally -->
        <polygon points="22,144 172,110 172,188 22,156" fill="{pal["accent"]}" opacity="0.22"/>
        <polygon points="-22,144 -172,110 -172,188 -22,156" fill="{pal["accent"]}" opacity="0.22"/>
        <line x1="-138" y1="334" x2="138" y2="334" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.8"/>
      </g>
    ''')


def _s019_08(pal: dict) -> str:
    """Deactivating strategies: magnifying glass exaggerating tiny flaws & braking closeness."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Two figures slightly pushed apart -->
      {figure(176, 162, pal["cream"], 0.88)}
      {figure(624, 162, pal["cream"], 0.88)}
      <!-- Center glowing heart partially shielded by magnifying glass -->
      {halo(400, 204, 108, pal["accent"], 0.25, 0.1)}
      <path d="M 400 248 C 350 214 346 168 378 160 C 392 156 398 168 400 176 C 402 168 408 156 422 160 C 454 168 450 214 400 248 Z"
            fill="{pal["accent"]}" opacity="0.55"/>
      <!-- Giant magnifying glass zooming artificially on tiny jagged flaw dots -->
      <circle cx="400" cy="196" r="76" fill="{pal["shadow"]}" fill-opacity="0.72" stroke="{pal["cream"]}" stroke-width="7"/>
      <line x1="454" y1="250" x2="508" y2="304" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <!-- Magnified jagged zig-zag flaw specks -->
      <polygon points="376,178 394,162 402,190 380,198" fill="{pal["accent"]}"/>
      <circle cx="426" cy="186" r="14" fill="{pal["muted"]}" opacity="0.8"/>
      <circle cx="408" cy="224" r="11" fill="{pal["cream"]}" opacity="0.75"/>
      <!-- Brake bar low between them pushing away -->
      <line x1="254" y1="322" x2="352" y2="322" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="242,322 262,310 262,334" fill="{pal["accent"]}"/>
      <line x1="448" y1="322" x2="546" y2="322" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="558,322 538,310 538,334" fill="{pal["accent"]}"/>
    ''')


def _s019_09(pal: dict) -> str:
    """Choosing a secure partner: balanced pedestals, steady pulse bridge, compass star."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Matching grounded pedestals -->
      <rect x="136" y="330" width="164" height="46" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="500" y="330" width="164" height="46" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      {figure(218, 144, pal["cream"], 0.9)}
      {figure(582, 144, pal["accent"], 0.9)}
      <!-- Consistent evenly spaced pulse dots connecting both -->
      {"".join(f'<circle cx="{x}" cy="228" r="{8 if i % 2 == 0 else 5}" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>' for i, x in enumerate(range(308, 500, 32)))}
      <!-- Luminous central star/compass emblem overhead -->
      {halo(400, 118, 72, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="118" r="38" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      {star4(400, 118, 28, pal["cream"])}
      {checkmark(400, 320, 22, pal["accent"], pal["cream"])}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# Book 76: Make Time (Jake Knapp & John Zeratsky) — 9 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s076_01(pal: dict) -> str:
    """One Highlight per day rising above muted small tasks."""
    muted_cards = [(146, 250), (268, 272), (532, 272), (654, 250), (206, 320), (594, 320)]
    items = "".join(
        f'<rect x="{x - 46}" y="{y - 22}" width="92" height="44" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.68"/>'
        f'<line x1="{x - 28}" y1="{y}" x2="{x + 28}" y2="{y}" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>'
        for x, y in muted_cards
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Spotlight cone from top onto the single highlight -->
      <polygon points="320,34 480,34 548,372 252,372" fill="{pal["accent"]}" opacity="0.12"/>
      {items}
      <!-- Center elevated Highlight card -->
      {halo(400, 174, 118, pal["accent"], 0.48, 0.18)}
      <rect x="308" y="96" width="184" height="156" rx="18" fill="{pal["cream"]}"/>
      <circle cx="400" cy="154" r="32" fill="{pal["accent"]}"/>
      {star4(400, 154, 22, pal["cream"])}
      <rect x="342" y="204" width="116" height="10" rx="5" fill="{pal["shadow"]}"/>
      <rect x="360" y="224" width="80" height="8" rx="4" fill="{pal["accent"]}"/>
    ''')


def _s076_02(pal: dict) -> str:
    """Laser mode: clean phone protected by friction shield deflecting pings."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Protective outer laser friction ring -->
      <circle cx="400" cy="212" r="144" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="10 8" opacity="0.65"/>
      {halo(400, 212, 108, pal["accent"], 0.42, 0.15)}
      <!-- Clean minimal smartphone at center -->
      <rect x="342" y="106" width="116" height="212" rx="22" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4.5"/>
      <rect x="358" y="130" width="84" height="156" rx="8" fill="{pal["bg_mid"]}"/>
      <rect x="380" y="116" width="40" height="5" rx="2.5" fill="{pal["muted"]}"/>
      <!-- Padlock inside phone screen symbolizing deliberate friction -->
      <rect x="376" y="198" width="48" height="40" rx="8" fill="{pal["accent"]}"/>
      <path d="M 386 198 L 386 182 A 14 14 0 0 1 414 182 L 414 198" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="400" cy="216" r="5" fill="{pal["shadow"]}"/>
      <!-- Deflected notification icons bouncing outward -->
      <g transform="translate(152, 148) rotate(-16)" opacity="0.72">
        <rect x="-26" y="-18" width="52" height="36" rx="6" fill="{pal["muted"]}"/>
        <polyline points="-26,-18 0,2 26,-18" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
      </g>
      <path d="M 252 178 L 194 162" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <circle cx="176" cy="278" r="18" fill="{pal["muted"]}" opacity="0.65"/>
      <path d="M 264 246 L 204 268" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <g transform="translate(646, 152) rotate(14)" opacity="0.72">
        <rect x="-24" y="-20" width="48" height="40" rx="10" fill="{pal["muted"]}"/>
        <line x1="-12" y1="-4" x2="12" y2="-4" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-12" y1="8" x2="6" y2="8" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <path d="M 548 184 L 606 164" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <polygon points="622,258 648,298 596,298" fill="{pal["muted"]}" opacity="0.65"/>
      <path d="M 536 250 L 594 274" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
    ''')


def _s076_03(pal: dict) -> str:
    """Infinity pools: closed book with clear finish line vs endless cascading feed."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, False)}
      <!-- Left: Closed book with warm bookmark & crisp end -->
      <g transform="translate(96, 108)">
        {halo(104, 120, 104, pal["accent"], 0.35, 0.12)}
        <rect x="24" y="18" width="160" height="204" rx="12" fill="{pal["cream"]}"/>
        <rect x="24" y="18" width="26" height="204" rx="6" fill="{pal["accent"]}"/>
        <rect x="72" y="64" width="84" height="12" rx="4" fill="{pal["shadow"]}"/>
        <rect x="72" y="90" width="62" height="8" rx="4" fill="{pal["muted"]}"/>
        <polygon points="148,18 168,18 168,84 158,72 148,84" fill="{pal["accent"]}"/>
        {checkmark(104, 174, 22, pal["accent"], pal["cream"])}
      </g>

      <!-- Right: Endless infinity pool pouring downward without an edge -->
      <g transform="translate(454, 88)">
        <rect x="0" y="34" width="276" height="148" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Flowing horizon water lines spilling down over edge -->
        <line x1="20" y1="74" x2="256" y2="74" stroke="{pal["cream"]}" stroke-width="3" opacity="0.28"/>
        <line x1="40" y1="108" x2="236" y2="108" stroke="{pal["cream"]}" stroke-width="3" opacity="0.38"/>
        <line x1="20" y1="142" x2="256" y2="142" stroke="{pal["accent"]}" stroke-width="4" opacity="0.65"/>
        <!-- Endless waterfall feed cards dropping past bottom -->
        <rect x="34" y="182" width="208" height="32" rx="6" fill="{pal["muted"]}" opacity="0.52"/>
        <rect x="50" y="226" width="176" height="28" rx="6" fill="{pal["muted"]}" opacity="0.38"/>
        <rect x="70" y="266" width="136" height="24" rx="6" fill="{pal["muted"]}" opacity="0.24"/>
        <!-- Infinity loop emblem glowing faintly on surface -->
        <path d="M 96 108 C 96 84 134 84 138 108 C 142 132 180 132 180 108 C 180 84 142 84 138 108 C 134 132 96 132 96 108 Z"
              fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
      </g>
    ''')


def _s076_04(pal: dict) -> str:
    """Energize: heavy afternoon slump vs brisk outdoor walk recharging battery."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- Left: Sluggish desk slump + nearly empty battery -->
      <g transform="translate(88, 92)" opacity="0.72">
        <!-- Low battery -->
        <rect x="54" y="22" width="112" height="44" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="166" y="34" width="10" height="20" rx="3" fill="{pal["muted"]}"/>
        <rect x="64" y="32" width="22" height="24" rx="3" fill="{pal["accent"]}"/>
        <!-- Heavy drooping desk figure -->
        <rect x="26" y="206" width="172" height="14" rx="4" fill="{pal["muted"]}"/>
        <circle cx="112" cy="184" r="24" fill="{pal["muted"]}"/>
        <rect x="54" y="160" width="28" height="46" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="48" y1="220" x2="48" y2="274" stroke="{pal["muted"]}" stroke-width="8"/>
        <line x1="176" y1="220" x2="176" y2="274" stroke="{pal["muted"]}" stroke-width="8"/>
      </g>

      <!-- Right: Energetic sunlit park walk + full glowing battery -->
      <g transform="translate(468, 92)">
        {halo(132, 166, 118, pal["accent"], 0.36, 0.13)}
        <!-- Full battery -->
        <rect x="68" y="22" width="112" height="44" rx="8" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <rect x="180" y="34" width="10" height="20" rx="3" fill="{pal["cream"]}"/>
        <rect x="78" y="32" width="26" height="24" rx="3" fill="{pal["accent"]}"/>
        <rect x="110" y="32" width="26" height="24" rx="3" fill="{pal["accent"]}"/>
        <rect x="142" y="32" width="26" height="24" rx="3" fill="{pal["accent"]}"/>
        <!-- Simple trees & walking figure -->
        <rect x="44" y="208" width="10" height="66" fill="{pal["muted"]}"/>
        <circle cx="49" cy="184" r="32" fill="{pal["soft"]}"/>
        <rect x="214" y="222" width="10" height="52" fill="{pal["muted"]}"/>
        <circle cx="219" cy="202" r="24" fill="{pal["soft"]}"/>
        <!-- Brisk striding silhouette -->
        <circle cx="132" cy="134" r="20" fill="{pal["cream"]}"/>
        <path d="M 116 210 L 148 210 L 154 166 Q 132 152 110 166 Z" fill="{pal["cream"]}"/>
        <line x1="126" y1="208" x2="96" y2="270" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        <line x1="140" y1="208" x2="170" y2="270" stroke="{pal["accent"]}" stroke-width="11" stroke-linecap="round"/>
      </g>
    ''')


def _s076_05(pal: dict) -> str:
    """Schedule your Highlight: fragile sticky note vs protected calendar block."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Left: Fragile crooked sticky note hit by incoming arrows -->
      <g transform="translate(106, 134) rotate(-8)">
        <rect x="0" y="0" width="142" height="142" rx="6" fill="{pal["soft"]}" opacity="0.72"/>
        <line x1="22" y1="42" x2="112" y2="42" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round" opacity="0.5"/>
        <line x1="22" y1="68" x2="96" y2="68" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round" opacity="0.5"/>
        <line x1="22" y1="94" x2="104" y2="94" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round" opacity="0.5"/>
      </g>
      <!-- Incoming interruption arrow -->
      <line x1="56" y1="204" x2="110" y2="204" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="122,204 102,192 102,216" fill="{pal["accent"]}"/>

      <!-- Transition arrow -->
      <line x1="286" y1="214" x2="352" y2="214" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 6" opacity="0.55"/>
      <polygon points="366,214 344,202 344,226" fill="{pal["cream"]}" opacity="0.55"/>

      <!-- Right: Crisp calendar grid with protected locked Highlight block -->
      <g transform="translate(396, 68)">
        <rect x="0" y="0" width="320" height="288" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Calendar header rings -->
        <rect x="0" y="0" width="320" height="44" rx="16" fill="{pal["muted"]}" opacity="0.45"/>
        <rect x="64" y="-12" width="16" height="28" rx="6" fill="{pal["cream"]}"/>
        <rect x="240" y="-12" width="16" height="28" rx="6" fill="{pal["cream"]}"/>
        <!-- Horizontal hour lines -->
        <line x1="24" y1="98" x2="296" y2="98" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.35"/>
        <line x1="24" y1="152" x2="296" y2="152" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.35"/>
        <line x1="24" y1="206" x2="296" y2="206" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.35"/>
        <line x1="24" y1="260" x2="296" y2="260" stroke="{pal["muted"]}" stroke-width="1.5" opacity="0.35"/>
        <!-- Protected solid Highlight time block -->
        {halo(160, 152, 110, pal["accent"], 0.35, 0.14)}
        <rect x="34" y="106" width="252" height="92" rx="12" fill="{pal["accent"]}"/>
        <rect x="56" y="134" width="128" height="12" rx="6" fill="{pal["cream"]}"/>
        <rect x="56" y="158" width="84" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.55"/>
        {checkmark(246, 152, 22, pal["cream"], pal["accent"])}
      </g>
    ''')


def _s076_06(pal: dict) -> str:
    """Evening reflection: calm crescent moon window & open three-line journal."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Arched evening window with crescent moon & stars -->
      <path d="M 118 286 L 118 148 A 82 82 0 0 1 282 148 L 282 286 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <circle cx="204" cy="148" r="34" fill="{pal["cream"]}"/>
      <circle cx="218" cy="138" r="30" fill="{pal["shadow"]}"/>
      {star4(154, 118, 9, pal["accent"])}
      {star4(248, 198, 7, pal["cream"])}
      {star4(150, 212, 6, pal["cream"])}

      <!-- Right: Open reflection notebook with 3 crisp evening lines -->
      <g transform="translate(348, 116)">
        {halo(190, 116, 134, pal["accent"], 0.3, 0.11)}
        <rect x="0" y="0" width="380" height="224" rx="14" fill="{pal["cream"]}"/>
        <line x1="190" y1="0" x2="190" y2="224" stroke="{pal["muted"]}" stroke-width="3" opacity="0.45"/>
        <!-- Left page: calm icon + 3 reflection lines -->
        <circle cx="94" cy="64" r="22" fill="{pal["accent"]}"/>
        {checkmark(94, 64, 22, pal["accent"], pal["cream"])}
        <rect x="34" y="114" width="120" height="10" rx="5" fill="{pal["shadow"]}"/>
        <rect x="34" y="140" width="106" height="10" rx="5" fill="{pal["muted"]}"/>
        <rect x="34" y="166" width="88" height="10" rx="5" fill="{pal["muted"]}"/>
        <!-- Right page: small arrow forward to tomorrow -->
        <rect x="224" y="58" width="120" height="10" rx="5" fill="{pal["accent"]}"/>
        <rect x="224" y="86" width="102" height="10" rx="5" fill="{pal["shadow"]}"/>
        <rect x="224" y="114" width="114" height="10" rx="5" fill="{pal["muted"]}"/>
        <!-- Resting minimalist pencil -->
        <g transform="translate(264, 178) rotate(-14)">
          <polygon points="0,0 18,-7 18,7" fill="{pal["shadow"]}"/>
          <rect x="18" y="-7" width="88" height="14" fill="{pal["accent"]}"/>
          <rect x="106" y="-7" width="14" height="14" rx="3" fill="{pal["muted"]}"/>
        </g>
      </g>
    ''')


def _s076_07(pal: dict) -> str:
    """Exit the busyness bandwagon: frantic spinning wheel vs calm straight path."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: Spinning frantic gear/hamster wheel full of busy bars -->
      <g transform="translate(268, 212)">
        {gear(0, 0, 146, 122, 16, pal["muted"], pal["bg_dark"])}
        <circle cx="0" cy="0" r="96" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="7 7" opacity="0.4"/>
        <!-- Cluttered stacked bars spinning inside -->
        <rect x="-56" y="-42" width="112" height="14" rx="4" fill="{pal["cream"]}" opacity="0.45" transform="rotate(-12)"/>
        <rect x="-48" y="-12" width="96" height="14" rx="4" fill="{pal["accent"]}" opacity="0.72" transform="rotate(8)"/>
        <rect x="-58" y="18" width="116" height="14" rx="4" fill="{pal["cream"]}" opacity="0.45" transform="rotate(-6)"/>
        <circle cx="0" cy="0" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>

      <!-- Stepping off path to right -->
      <line x1="414" y1="316" x2="736" y2="316" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      {halo(618, 178, 92, pal["accent"], 0.4, 0.14)}
      <!-- Calm upright figure walking forward off the wheel -->
      {figure(568, 152, pal["cream"], 0.88)}
      <polygon points="736,316 706,298 706,334" fill="{pal["accent"]}"/>
      {star4(668, 118, 14, pal["accent"])}
    ''')


def _s076_08(pal: dict) -> str:
    """Delay checking email: chaotic morning inbox storm vs serene sunrise cup."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- Left: Dim phone bursting with frantic envelopes right at wake-up -->
      <g transform="translate(88, 92)" opacity="0.75">
        <rect x="64" y="164" width="92" height="110" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <!-- Bursting envelopes overhead -->
        <g transform="translate(64, 118) rotate(-22)">
          <rect x="-28" y="-18" width="56" height="36" rx="5" fill="{pal["accent"]}"/>
          <polyline points="-28,-18 0,4 28,-18" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
        </g>
        <g transform="translate(154, 102) rotate(18)">
          <rect x="-28" y="-18" width="56" height="36" rx="5" fill="{pal["muted"]}"/>
          <polyline points="-28,-18 0,4 28,-18" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
        </g>
        <g transform="translate(110, 54) rotate(-6)">
          <rect x="-32" y="-20" width="64" height="40" rx="5" fill="{pal["cream"]}" opacity="0.82"/>
          <polyline points="-32,-20 0,6 32,-20" fill="none" stroke="{pal["shadow"]}" stroke-width="3"/>
        </g>
      </g>

      <!-- Right: Calm sunrise horizon & warm cup, sealed envelope waiting patiently -->
      <g transform="translate(600, 0)">
        {halo(0, 174, 128, pal["accent"], 0.42, 0.16)}
        <path d="M -92 224 A 92 92 0 0 1 92 224 Z" fill="{pal["accent"]}"/>
        <line x1="-132" y1="224" x2="132" y2="224" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Warm morning cup -->
        <path d="M -42 262 L 42 262 L 32 332 L -32 332 Z" fill="{pal["cream"]}"/>
        <path d="M 40 274 Q 68 274 68 294 Q 68 314 36 314" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <ellipse cx="0" cy="336" rx="56" ry="8" fill="{pal["accent"]}"/>
        <!-- Sealed envelope tucked calmly to the side -->
        <rect x="78" y="294" width="54" height="36" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="78,294 105,314 132,294" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
      </g>
    ''')


def _s076_09(pal: dict) -> str:
    """Delay first coffee: smooth energy curve vs jagged early-caffeine crash."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Subtle horizontal reference baseline -->
      <line x1="76" y1="268" x2="724" y2="268" stroke="{pal["muted"]}" stroke-width="1.5" stroke-dasharray="5 6" opacity="0.4"/>
      <!-- Faint jagged early-coffee crash curve -->
      <path d="M 96 268 Q 148 112 204 128 Q 272 152 346 318 Q 410 342 464 166 Q 542 186 646 326"
            fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="7 7" opacity="0.62"/>
      <!-- Smooth ideal circadian energy curve with delayed cup -->
      <path d="M 96 268 Q 196 154 316 146 T 552 156 Q 636 172 706 254"
            fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Rising sun marker at wake-up (left) -->
      <circle cx="116" cy="268" r="24" fill="{pal["cream"]}"/>
      <line x1="116" y1="226" x2="116" y2="236" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="82" y1="242" x2="90" y2="248" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="150" y1="242" x2="142" y2="248" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Dashed calm waiting gap -->
      <line x1="156" y1="298" x2="292" y2="298" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.7"/>
      <!-- Delayed coffee cup anchored smoothly at peak curve -->
      {halo(328, 146, 68, pal["accent"], 0.48, 0.16)}
      <path d="M 300 128 L 356 128 L 348 176 L 308 176 Z" fill="{pal["cream"]}"/>
      <path d="M 354 136 Q 372 136 372 150 Q 372 164 352 164" fill="none" stroke="{pal["cream"]}" stroke-width="5.5" stroke-linecap="round"/>
      <path d="M 316 116 Q 322 104 316 94" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 336 116 Q 342 104 336 94" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
      {checkmark(646, 198, 22, pal["accent"], pal["cream"])}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# Book 119: Don't Make Me Think (Steve Krug) — 7 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s119_01(pal: dict) -> str:
    """First law: obvious effortless browser interface with one glowing target."""
    return wrap_svg(f'''
      <!-- Clean spacious browser window -->
      <rect x="116" y="66" width="568" height="318" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="116" y="66" width="568" height="44" rx="18" fill="{pal["muted"]}" opacity="0.32"/>
      <circle cx="148" cy="88" r="6" fill="{pal["accent"]}"/>
      <circle cx="170" cy="88" r="6" fill="{pal["cream"]}" opacity="0.6"/>
      <circle cx="192" cy="88" r="6" fill="{pal["muted"]}"/>
      <!-- Uncluttered focal layout -->
      <rect x="196" y="156" width="212" height="18" rx="9" fill="{pal["cream"]}"/>
      <rect x="196" y="188" width="164" height="12" rx="6" fill="{pal["muted"]}"/>
      <!-- Single unmistakable glowing CTA button -->
      {halo(524, 248, 96, pal["accent"], 0.45, 0.16)}
      <rect x="434" y="216" width="180" height="64" rx="16" fill="{pal["accent"]}"/>
      <rect x="472" y="242" width="104" height="12" rx="6" fill="{pal["cream"]}"/>
      <!-- Direct effortless sightline arrow straight to button -->
      <line x1="208" y1="248" x2="412" y2="248" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="8 7"/>
      <polygon points="424,248 400,234 400,262" fill="{pal["cream"]}"/>
      <!-- Minimalist cursor clicking squarely -->
      <polygon points="562,262 562,318 576,304 590,328 602,322 588,298 606,296" fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="2.5"/>
    ''')


def _s119_02(pal: dict) -> str:
    """We don't read, we scan: highway billboard clarity & fast diagonal eye sweep."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Highway receding road lines -->
      <polygon points="180,450 370,344 430,344 620,450" fill="{pal["shadow"]}" opacity="0.8"/>
      <line x1="400" y1="354" x2="400" y2="440" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="14 14" opacity="0.45"/>
      <!-- Giant clean billboard frame -->
      <rect x="278" y="286" width="18" height="72" fill="{pal["muted"]}"/>
      <rect x="504" y="286" width="18" height="72" fill="{pal["muted"]}"/>
      <rect x="136" y="76" width="528" height="214" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4.5"/>
      <!-- Muted secondary lines skipped over -->
      <rect x="180" y="126" width="182" height="12" rx="6" fill="{pal["muted"]}" opacity="0.42"/>
      <rect x="180" y="156" width="224" height="12" rx="6" fill="{pal["muted"]}" opacity="0.42"/>
      <rect x="180" y="186" width="146" height="12" rx="6" fill="{pal["muted"]}" opacity="0.42"/>
      <rect x="180" y="216" width="194" height="12" rx="6" fill="{pal["muted"]}" opacity="0.42"/>
      <!-- Glowing focal keyword spot catching fast scan -->
      {halo(526, 182, 92, pal["accent"], 0.5, 0.2)}
      <rect x="444" y="152" width="164" height="60" rx="14" fill="{pal["accent"]}"/>
      <rect x="472" y="176" width="108" height="12" rx="6" fill="{pal["cream"]}"/>
      <!-- Fast eye-scan sweep path -->
      <path d="M 116 110 Q 268 62 436 170" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <polygon points="444,176 420,174 432,154" fill="{pal["cream"]}"/>
    ''')


def _s119_03(pal: dict) -> str:
    """Satisficing: clicking the first reasonable option with a safe U-turn arc."""
    cards = [152, 316, 480, 644]
    elems = []
    for i, cx in enumerate(cards):
        is_pick = i == 0
        col = pal["accent"] if is_pick else pal["muted"]
        elems.append(
            f'<rect x="{cx - 64}" y="142" width="128" height="148" rx="14" fill="{pal["cream"] if is_pick else pal["shadow"]}" stroke="{col}" stroke-width="{"4" if is_pick else "2.5"}"/>'
            f'<circle cx="{cx}" cy="198" r="24" fill="{col}" opacity="{"1" if is_pick else "0.45"}"/>'
            f'<rect x="{cx - 38}" y="242" width="76" height="10" rx="5" fill="{pal["shadow"] if is_pick else pal["muted"]}" opacity="0.65"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(152, 216, 108, pal["accent"], 0.45, 0.16)}
      {"".join(elems)}
      <!-- Cursor immediately selecting first option -->
      <polygon points="164,234 164,296 180,280 196,308 210,300 194,274 214,270" fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="2.5"/>
      <!-- Soft dashed U-turn safety arc if wrong -->
      <path d="M 316 312 Q 234 368 152 312" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.6"/>
      <polygon points="146,306 168,308 156,326" fill="{pal["cream"]}" opacity="0.6"/>
      {checkmark(152, 106, 20, pal["accent"], pal["cream"])}
    ''')


def _s119_04(pal: dict) -> str:
    """Omit needless words: cut half, then cut half again."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Stage 1: Cluttered dense block -->
      <g transform="translate(88, 102)">
        <rect x="0" y="0" width="164" height="236" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        {"".join(f'<rect x="20" y="{y}" width="{124 if i % 2 == 0 else 98}" height="8" rx="4" fill="{pal["muted"]}" opacity="0.65"/>' for i, y in enumerate(range(28, 212, 20)))}
      </g>
      <!-- Arrow 1 -->
      <line x1="266" y1="220" x2="304" y2="220" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="314,220 296,208 296,232" fill="{pal["accent"]}"/>

      <!-- Stage 2: Half cut away -->
      <g transform="translate(322, 102)">
        <rect x="0" y="0" width="164" height="236" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        {"".join(f'<rect x="20" y="{y}" width="112" height="10" rx="5" fill="{pal["cream"]}" opacity="0.72"/>' for y in [44, 78, 112, 146])}
        <line x1="16" y1="184" x2="148" y2="184" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      </g>
      <!-- Arrow 2 -->
      <line x1="500" y1="220" x2="538" y2="220" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="548,220 530,208 530,232" fill="{pal["accent"]}"/>

      <!-- Stage 3: Pure luminous essence -->
      <g transform="translate(556, 102)">
        {halo(82, 118, 108, pal["accent"], 0.45, 0.16)}
        <rect x="0" y="0" width="164" height="236" rx="14" fill="{pal["cream"]}"/>
        <rect x="24" y="88" width="116" height="18" rx="9" fill="{pal["accent"]}"/>
        <rect x="38" y="128" width="88" height="12" rx="6" fill="{pal["shadow"]}"/>
        {star4(82, 46, 16, pal["accent"])}
        {checkmark(82, 192, 20, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s119_05(pal: dict) -> str:
    """Usability testing with 3 people thinking aloud while designer observes silently."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Central glowing screen being tested -->
      <rect x="312" y="82" width="176" height="118" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <rect x="336" y="108" width="128" height="14" rx="5" fill="{pal["cream"]}"/>
      <rect x="336" y="138" width="76" height="10" rx="5" fill="{pal["accent"]}"/>
      <rect x="388" y="200" width="24" height="24" fill="{pal["muted"]}"/>

      <!-- 3 everyday testers seated across with speech-wave arcs -->
      {figure(176, 206, pal["cream"], 0.78)}
      {figure(400, 232, pal["accent"], 0.78)}
      {figure(624, 206, pal["cream"], 0.78)}
      <!-- Think-aloud arcs radiating softly toward screen -->
      <path d="M 224 186 Q 262 152 296 154" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <path d="M 400 212 L 400 184" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <path d="M 576 186 Q 538 152 504 154" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      {star4(236, 134, 10, pal["accent"])}
      {star4(564, 134, 10, pal["accent"])}
    ''')


def _s119_06(pal: dict) -> str:
    """Trunk test: dropped straight onto a page, four clear landmarks orient you instantly."""
    return wrap_svg(f'''
      <!-- Stylized open car trunk / spotlight frame -->
      <path d="M 86 382 L 122 146 Q 134 86 196 86 L 604 86 Q 666 86 678 146 L 714 382 Z"
            fill="{pal["shadow"]}" opacity="0.55" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Glowing wireframe webpage inside trunk view -->
      <rect x="176" y="114" width="448" height="242" rx="14" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- 4 glowing navigation landmarks -->
      <!-- 1: Site ID (top left) -->
      <rect x="196" y="132" width="84" height="32" rx="8" fill="{pal["accent"]}"/>
      <!-- 2: Primary nav bar (top right) -->
      <rect x="296" y="138" width="66" height="20" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="376" y="138" width="66" height="20" rx="6" fill="{pal["cream"]}" opacity="0.5"/>
      <rect x="456" y="138" width="66" height="20" rx="6" fill="{pal["cream"]}" opacity="0.5"/>
      <!-- 3: Local page title / content -->
      <rect x="196" y="190" width="212" height="20" rx="6" fill="{pal["cream"]}"/>
      <rect x="196" y="226" width="388" height="14" rx="5" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="196" y="256" width="318" height="14" rx="5" fill="{pal["muted"]}" opacity="0.55"/>
      <!-- 4: You-are-here glowing beacon pin -->
      {halo(548, 304, 52, pal["accent"], 0.55, 0.2)}
      <circle cx="548" cy="304" r="18" fill="{pal["accent"]}"/>
      <circle cx="548" cy="304" r="7" fill="{pal["cream"]}"/>
      <!-- Compass crosshair framing -->
      <circle cx="400" cy="234" r="184" fill="none" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.32"/>
    ''')


def _s119_07(pal: dict) -> str:
    """Reservoir of goodwill: friction blocks drain it, helpful gestures refill it."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Central tall goodwill reservoir jar -->
      {jar(316, 98, 168, 266, pal["cream"], pal["shadow"], glow=True)}
      <!-- Glowing goodwill level filling reservoir -->
      <rect x="328" y="176" width="144" height="178" rx="14" fill="{pal["accent"]}" opacity="0.88"/>
      <ellipse cx="400" cy="176" rx="72" ry="12" fill="{pal["cream"]}" opacity="0.55"/>

      <!-- Left: Friction/clutter dropping out (draining) -->
      <g transform="translate(158, 178)">
        <rect x="-46" y="-26" width="92" height="52" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-18" y1="-12" x2="18" y2="12" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="18" y1="-12" x2="-18" y2="12" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <path d="M 312 246 L 236 246 L 236 306" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <polygon points="236,320 222,298 250,298" fill="{pal["muted"]}"/>

      <!-- Right: Helpful clear gesture pouring warm drops back in -->
      <path d="M 604 128 Q 486 92 436 154" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <circle cx="420" cy="144" r="9" fill="{pal["accent"]}"/>
      <circle cx="400" cy="166" r="7" fill="{pal["cream"]}"/>
      {halo(632, 168, 66, pal["accent"], 0.42, 0.14)}
      {checkmark(632, 168, 32, pal["accent"], pal["cream"])}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# Book 139: La saggezza dell'insicurezza (Alan Watts) — 7 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s139_01(pal: dict) -> str:
    """The age of anxiety: material comfort vaults beneath swirling restless storm rings."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Swirling anxious sky rings overhead -->
      <ellipse cx="400" cy="112" rx="284" ry="62" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.28"/>
      <ellipse cx="400" cy="112" rx="212" ry="44" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" stroke-dasharray="8 8" opacity="0.34"/>
      <ellipse cx="400" cy="112" rx="134" ry="26" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.58"/>
      <!-- Cozy geometric buildings / safe comfort vault -->
      <rect x="148" y="246" width="112" height="120" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="176" y="274" width="22" height="22" rx="3" fill="{pal["accent"]}" opacity="0.55"/>
      <rect x="210" y="274" width="22" height="22" rx="3" fill="{pal["accent"]}" opacity="0.55"/>
      <polygon points="312,216 400,152 488,216" fill="{pal["cream"]}" opacity="0.9"/>
      <rect x="328" y="216" width="144" height="150" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="378" y="294" width="44" height="72" rx="6" fill="{pal["accent"]}"/>
      <rect x="536" y="256" width="118" height="110" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <circle cx="595" cy="306" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.65"/>
      <circle cx="595" cy="306" r="8" fill="{pal["accent"]}"/>
    ''')


def _s139_02(pal: dict) -> str:
    """Floating: thrashing sinks you down, relaxing lets water carry you."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True)}
      <!-- Water volume -->
      <rect x="0" y="214" width="800" height="236" fill="{pal["shadow"]}" opacity="0.58"/>
      <path d="M 0 214 Q 100 198 200 214 T 400 214 T 600 214 T 800 214" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.68"/>

      <!-- Left: Struggling silhouette sinking below surface -->
      <g transform="translate(200, 294)" opacity="0.78">
        <circle cx="0" cy="-22" r="20" fill="{pal["muted"]}"/>
        <path d="M -24 44 L -16 -2 L 16 -2 L 24 44 Z" fill="{pal["muted"]}"/>
        <line x1="-18" y1="6" x2="-58" y2="-38" stroke="{pal["muted"]}" stroke-width="10" stroke-linecap="round"/>
        <line x1="18" y1="6" x2="58" y2="-44" stroke="{pal["muted"]}" stroke-width="10" stroke-linecap="round"/>
        <!-- Sinking downward bubbles & arrow -->
        <circle cx="-38" cy="-58" r="5" fill="{pal["cream"]}" opacity="0.45"/>
        <circle cx="42" cy="-64" r="6" fill="{pal["cream"]}" opacity="0.45"/>
        <line x1="0" y1="62" x2="0" y2="104" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="5 5"/>
      </g>

      <!-- Right: Relaxed figure floating peacefully along surface -->
      <g transform="translate(600, 206)">
        {halo(0, -18, 96, pal["accent"], 0.42, 0.14)}
        <circle cx="-64" cy="-6" r="20" fill="{pal["cream"]}"/>
        <rect x="-38" y="-8" width="96" height="28" rx="14" fill="{pal["cream"]}"/>
        <rect x="52" y="-2" width="66" height="18" rx="9" fill="{pal["accent"]}"/>
        <path d="M -98 28 Q 0 18 118 28" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.8"/>
      </g>
    ''')


def _s139_03(pal: dict) -> str:
    """Living in anticipation: chasing distant flags while stepping past the glowing present."""
    return wrap_svg(f'''
      {floor_band(pal, 354)}
      <!-- Receding road path toward distant horizon flags -->
      <path d="M 106 354 Q 380 286 734 252" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="9 8" opacity="0.58"/>
      <!-- 3 distant milestone flags -->
      <line x1="484" y1="286" x2="484" y2="196" stroke="{pal["muted"]}" stroke-width="4"/>
      <polygon points="484,196 534,212 484,228" fill="{pal["muted"]}" opacity="0.72"/>
      <line x1="598" y1="270" x2="598" y2="152" stroke="{pal["cream"]}" stroke-width="4"/>
      <polygon points="598,152 652,170 598,188" fill="{pal["cream"]}" opacity="0.75"/>
      <line x1="704" y1="254" x2="704" y2="112" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="704,112 754,128 704,144" fill="{pal["accent"]}" opacity="0.8"/>

      <!-- Figure leaning forward staring far ahead -->
      {figure(292, 168, pal["cream"], 0.85)}
      <line x1="320" y1="168" x2="676" y2="128" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 8" opacity="0.45"/>

      <!-- Glowing present moment bloom right beneath their feet, unnoticed -->
      {halo(196, 326, 62, pal["accent"], 0.55, 0.22)}
      <circle cx="196" cy="326" r="18" fill="{pal["accent"]}"/>
      {star4(196, 326, 14, pal["cream"])}
    ''')


def _s139_04(pal: dict) -> str:
    """Stop resisting: tight iron brackets double the pain vs open airy acceptance."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- Left: Pain orb trapped inside squeezing jagged brackets -->
      <g transform="translate(200, 212)">
        <circle cx="0" cy="0" r="38" fill="{pal["accent"]}" opacity="0.82"/>
        <!-- Heavy squeezing resistance brackets pushing inward -->
        <path d="M -86 -84 L -116 -84 L -116 84 L -86 84" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linejoin="round" opacity="0.75"/>
        <path d="M 86 -84 L 116 -84 L 116 84 L 86 84" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linejoin="round" opacity="0.75"/>
        <polygon points="-58,0 -84,-16 -84,16" fill="{pal["cream"]}" opacity="0.65"/>
        <polygon points="58,0 84,-16 84,16" fill="{pal["cream"]}" opacity="0.65"/>
        <circle cx="0" cy="0" r="68" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
      </g>

      <!-- Right: Same orb resting freely inside wide open airy halo -->
      <g transform="translate(600, 212)">
        {halo(0, 0, 128, pal["accent"], 0.36, 0.14)}
        <circle cx="0" cy="0" r="92" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="8 10" opacity="0.45"/>
        <circle cx="0" cy="0" r="38" fill="{pal["accent"]}"/>
        <circle cx="0" cy="0" r="14" fill="{pal["cream"]}" opacity="0.85"/>
        {star4(-58, -56, 10, pal["cream"])}
        {star4(62, 52, 9, pal["accent"])}
      </g>
    ''')


def _s139_05(pal: dict) -> str:
    """The observing self: dissolving the box inside the head into seamless concentric waves."""
    return wrap_svg(f'''
      <!-- Seamless concentric waves connecting inner & outer world -->
      <circle cx="400" cy="224" r="190" fill="none" stroke="{pal["cream"]}" stroke-width="1.8" opacity="0.18"/>
      <circle cx="400" cy="224" r="144" fill="none" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="8 9" opacity="0.36"/>
      <circle cx="400" cy="224" r="98" fill="none" stroke="{pal["cream"]}" stroke-width="2.6" opacity="0.52"/>
      {halo(400, 224, 58, pal["accent"], 0.6, 0.24)}
      <!-- Minimalist dashed profile silhouette dissolving softly -->
      <path d="M 332 342 C 332 292 316 266 316 220 C 316 146 364 114 416 114 C 468 114 494 152 494 204 L 512 228 L 490 238 C 488 278 468 296 446 302 L 446 342"
            fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="7 7" stroke-linecap="round"/>
      <!-- Glowing unified center orb (no separate trapped observer box) -->
      <circle cx="400" cy="224" r="22" fill="{pal["accent"]}"/>
      <circle cx="400" cy="224" r="9" fill="{pal["cream"]}"/>
      {star4(236, 152, 10, pal["accent"])}
      {star4(572, 286, 11, pal["cream"])}
    ''')


def _s139_06(pal: dict) -> str:
    """Water in hand: clenched fist loses water, open palm cradles a luminous pool."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- Left: Clenched fist with droplets slipping through fingers -->
      <g transform="translate(200, 174)">
        <rect x="-48" y="-34" width="96" height="72" rx="22" fill="{pal["muted"]}"/>
        <line x1="-22" y1="-34" x2="-22" y2="12" stroke="{pal["shadow"]}" stroke-width="3.5"/>
        <line x1="2" y1="-34" x2="2" y2="12" stroke="{pal["shadow"]}" stroke-width="3.5"/>
        <line x1="26" y1="-34" x2="26" y2="12" stroke="{pal["shadow"]}" stroke-width="3.5"/>
        <!-- Slipping water drops escaping downward -->
        <path d="M -28 66 Q -28 84 -18 84 Q -8 84 -8 66 L -18 46 Z" fill="{pal["accent"]}" opacity="0.68"/>
        <path d="M 8 106 Q 8 124 18 124 Q 28 124 28 106 L 18 86 Z" fill="{pal["cream"]}" opacity="0.6"/>
        <path d="M -8 144 Q -8 158 0 158 Q 8 158 8 144 L 0 128 Z" fill="{pal["accent"]}" opacity="0.5"/>
      </g>

      <!-- Right: Open cupped palm holding serene glowing pool -->
      <g transform="translate(600, 224)">
        {halo(0, -18, 108, pal["accent"], 0.42, 0.15)}
        <!-- Cupped palm arc -->
        <path d="M -92 -10 Q -48 64 0 64 Q 48 64 92 -10" fill="none" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
        <!-- Calm luminous water pool cradled inside -->
        <ellipse cx="0" cy="-14" rx="74" ry="28" fill="{pal["accent"]}"/>
        <ellipse cx="0" cy="-14" rx="46" ry="14" fill="{pal["cream"]}" opacity="0.38"/>
        {star4(0, -56, 16, pal["cream"])}
      </g>
    ''')


def _s139_07(pal: dict) -> str:
    """Thinking about thinking: self-conscious mirror stumble vs effortless dancer."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- Left: Stiff figure staring into a mirror frame, stumbling on a block -->
      <g transform="translate(88, 0)" opacity="0.78">
        <rect x="28" y="96" width="84" height="222" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="48" y1="128" x2="92" y2="172" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.35"/>
        <line x1="56" y1="168" x2="88" y2="200" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.25"/>
        {figure(188, 152, pal["muted"], 0.85)}
        <!-- Stumble block under foot -->
        <rect x="138" y="346" width="44" height="22" rx="4" fill="{pal["accent"]}" opacity="0.8"/>
        <path d="M 164 152 L 116 152" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
      </g>

      <!-- Right: Free graceful dancer spinning with flowing motion arcs -->
      <g transform="translate(600, 0)">
        {halo(0, 212, 118, pal["accent"], 0.36, 0.14)}
        <path d="M -92 268 Q -48 112 72 138" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M -72 308 Q 22 332 98 202" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="8 8" opacity="0.65"/>
        <!-- Graceful tilted dancer silhouette -->
        <g transform="translate(0, 198) rotate(12)">
          <circle cx="0" cy="-64" r="20" fill="{pal["cream"]}"/>
          <polygon points="-16,-36 16,-36 42,58 -42,58" fill="{pal["accent"]}"/>
          <line x1="-14" y1="-26" x2="-68" y2="-66" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
          <line x1="14" y1="-26" x2="66" y2="-52" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
          <line x1="-12" y1="58" x2="-24" y2="128" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
          <line x1="16" y1="58" x2="54" y2="112" stroke="{pal["cream"]}" stroke-width="11" stroke-linecap="round"/>
        </g>
      </g>
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# Book 157: Co-Intelligence (Ethan Mollick) — 7 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s157_01(pal: dict) -> str:
    """Always invite AI to the table: round meeting table with glowing AI seat."""
    seats = [(400, 92, False), (254, 224, False), (546, 224, False), (400, 356, True)]
    seat_svg = []
    for cx, cy, is_ai in seats:
        if is_ai:
            seat_svg.append(
                f'{halo(cx, cy, 58, pal["accent"], 0.55, 0.22)}'
                f'<polygon points="{cx},{cy - 30} {cx + 30},{cy} {cx},{cy + 30} {cx - 30},{cy}" fill="{pal["accent"]}"/>'
                f'{star4(cx, cy, 14, pal["cream"])}'
            )
        else:
            seat_svg.append(
                f'<circle cx="{cx}" cy="{cy}" r="26" fill="{pal["cream"]}"/>'
                f'<circle cx="{cx}" cy="{cy}" r="12" fill="{pal["shadow"]}" opacity="0.25"/>'
            )
    return wrap_svg(f'''
      <!-- Subtle outer orbit -->
      <circle cx="400" cy="224" r="158" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.25"/>
      <!-- Center round conference table -->
      <circle cx="400" cy="224" r="96" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="224" r="68" fill="{pal["bg_mid"]}" opacity="0.7"/>
      <!-- Connecting lines from every seat into the center -->
      <line x1="400" y1="122" x2="400" y2="322" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.6"/>
      <line x1="284" y1="224" x2="516" y2="224" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.45"/>
      <circle cx="400" cy="224" r="16" fill="{pal["accent"]}"/>
      {"".join(seat_svg)}
    ''')


def _s157_02(pal: dict) -> str:
    """The jagged frontier: sharp sawtooth boundary separating checks from warning errors."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Jagged frontier polygon shading the safe capability side -->
      <polygon points="40,376 40,148 164,198 258,108 358,248 456,86 562,232 672,144 760,218 760,376"
               fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Bold jagged frontier edge line -->
      <polyline points="40,148 164,198 258,108 358,248 456,86 562,232 672,144 760,218"
                fill="none" stroke="{pal["accent"]}" stroke-width="5.5" stroke-linejoin="round"/>
      <!-- Safe tasks inside capability frontier -->
      {checkmark(142, 294, 22, pal["accent"], pal["cream"])}
      {checkmark(274, 256, 22, pal["accent"], pal["cream"])}
      {checkmark(466, 298, 22, pal["accent"], pal["cream"])}
      {checkmark(634, 286, 22, pal["accent"], pal["cream"])}
      <!-- Outside frontier error warning diamond -->
      {halo(562, 134, 52, pal["cream"], 0.45, 0.14)}
      <polygon points="562,98 598,134 562,170 526,134" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="550" y1="122" x2="574" y2="146" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <line x1="574" y1="122" x2="550" y2="146" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <!-- Second distant warning peak -->
      <circle cx="258" cy="72" r="10" fill="{pal["cream"]}" opacity="0.65"/>
    ''')


def _s157_03(pal: dict) -> str:
    """Human in the loop: circular feedback cycle with human checkpoint at the helm."""
    return wrap_svg(f'''
      <!-- Main circular loop track -->
      <circle cx="400" cy="226" r="134" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="12 10" opacity="0.5"/>
      <!-- Directional accent arcs along the loop -->
      <path d="M 462 106 A 134 134 0 0 1 532 246" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 338 346 A 134 134 0 0 1 268 206" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>

      <!-- Top node: Human overseeing the entire loop -->
      {halo(400, 92, 66, pal["accent"], 0.48, 0.18)}
      <circle cx="400" cy="92" r="40" fill="{pal["cream"]}"/>
      <circle cx="400" cy="82" r="12" fill="{pal["shadow"]}"/>
      <path d="M 380 112 A 20 18 0 0 1 420 112" fill="{pal["shadow"]}"/>

      <!-- Bottom-right node: AI diamond core -->
      <polygon points="518,266 560,308 518,350 476,308" fill="{pal["accent"]}"/>
      {star4(518, 308, 18, pal["cream"])}

      <!-- Bottom-left node: Magnifying glass / verification check -->
      <circle cx="282" cy="308" r="38" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      {checkmark(282, 308, 20, pal["accent"], pal["cream"])}

      <!-- Core glowing checkmark inside loop -->
      <circle cx="400" cy="226" r="18" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="400" cy="226" r="7" fill="{pal["accent"]}"/>
    ''')


def _s157_04(pal: dict) -> str:
    """Give AI a role: generic grey cube vs dressed tailored persona emitting sharp beams."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- Left: Generic unguided cube emitting dull flat output -->
      <g transform="translate(200, 212)" opacity="0.68">
        <rect x="-56" y="-56" width="112" height="112" rx="14" fill="{pal["muted"]}"/>
        <rect x="-32" y="-10" width="64" height="20" rx="6" fill="{pal["shadow"]}" opacity="0.55"/>
        <line x1="-112" y1="88" x2="112" y2="88" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>

      <!-- Right: Tailored AI persona radiating structured bright beams -->
      <g transform="translate(600, 206)">
        {halo(0, -10, 128, pal["accent"], 0.42, 0.14)}
        <!-- Radiating targeted beams -->
        <line x1="0" y1="-10" x2="-104" y2="-82" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
        <line x1="0" y1="-10" x2="104" y2="-82" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
        <line x1="0" y1="-10" x2="-112" y2="28" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.6"/>
        <line x1="0" y1="-10" x2="112" y2="28" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.6"/>
        <!-- Distinct crowned/hatted faceted AI persona core -->
        <polygon points="-44,-46 0,-86 44,-46" fill="{pal["cream"]}"/>
        <polygon points="0,-54 58,4 0,62 -58,4" fill="{pal["accent"]}"/>
        <circle cx="0" cy="4" r="22" fill="{pal["cream"]}"/>
        {star4(0, 4, 13, pal["accent"])}
      </g>
    ''')


def _s157_05(pal: dict) -> str:
    """The worst AI you will ever use: rising exponential trajectory staircase."""
    bars = [
        (134, 314, 56, 0.42),
        (246, 272, 98, 0.56),
        (358, 222, 148, 0.72),
        (470, 160, 210, 0.86),
        (582, 86, 284, 1.0),
    ]
    rects = "".join(
        f'<rect x="{x}" y="{y}" width="84" height="{h}" rx="10" fill="{pal["accent"] if i == 4 else (pal["cream"] if i == 3 else pal["muted"])}" opacity="{op}"/>'
        for i, (x, y, h, op) in enumerate(bars)
    )
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {rects}
      <!-- Ascending exponential curve arrow -->
      <path d="M 118 312 Q 368 258 648 64" fill="none" stroke="{pal["cream"]}" stroke-width="4.5" stroke-dasharray="9 7"/>
      <polygon points="668,52 638,56 654,82" fill="{pal["cream"]}"/>
      {halo(624, 138, 66, pal["accent"], 0.48, 0.16)}
      {star4(624, 138, 22, pal["cream"])}
      <!-- Small baseline dot on leftmost step -->
      <circle cx="176" cy="296" r="8" fill="{pal["cream"]}" opacity="0.72"/>
    ''')


def _s157_06(pal: dict) -> str:
    """Centaurs vs Cyborgs: crisp division of labor vs continuously braided collaboration."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, False)}
      <!-- Left: Centaur (clean half-and-half division) -->
      <g transform="translate(106, 128)">
        <rect x="0" y="0" width="94" height="192" rx="14" fill="{pal["cream"]}"/>
        <circle cx="47" cy="72" r="22" fill="{pal["shadow"]}"/>
        <path d="M 22 142 A 25 22 0 0 1 72 142" fill="{pal["shadow"]}"/>
        <rect x="102" y="0" width="94" height="192" rx="14" fill="{pal["accent"]}"/>
        <polygon points="149,54 176,96 149,138 122,96" fill="{pal["cream"]}"/>
        <!-- Crisp vertical seam -->
        <line x1="98" y1="-22" x2="98" y2="214" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.65"/>
      </g>

      <!-- Right: Cyborg (continuously intertwined helix ribbons) -->
      <g transform="translate(600, 224)">
        {halo(0, 0, 122, pal["accent"], 0.34, 0.12)}
        <path d="M -98 -96 C -42 -96 -42 96 14 96 C 70 96 70 -96 118 -96"
              fill="none" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
        <path d="M -98 96 C -42 96 -42 -96 14 -96 C 70 -96 70 96 118 96"
              fill="none" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
        <!-- Node intersections -->
        <circle cx="-42" cy="0" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="70" cy="0" r="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      </g>
    ''')


def _s157_07(pal: dict) -> str:
    """Ideation fountain: central AI spark fanning into a canopy of glowing ideas."""
    orbs = [
        (168, 174, 18), (222, 118, 22), (298, 90, 26), (400, 74, 30),
        (502, 90, 26), (578, 118, 22), (632, 174, 18),
        (258, 184, 16), (344, 152, 20), (456, 152, 20), (542, 184, 16),
    ]
    branches = "".join(
        f'<path d="M 400 326 Q {(400 + x) / 2:.1f} {y + 108:.1f} {x} {y}" fill="none" stroke="{pal["accent"] if i % 2 == 0 else pal["cream"]}" stroke-width="2.6" opacity="0.52"/>'
        for i, (x, y, _) in enumerate(orbs)
    )
    nodes = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
        f'{star4(x, y, r * 0.48, pal["shadow"] if i % 2 == 1 else pal["cream"])}'
        for i, (x, y, r) in enumerate(orbs)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 322, 74, pal["accent"], 0.45, 0.16)}
      {branches}
      {nodes}
      <!-- Central AI spark core at base -->
      <polygon points="400,282 444,326 400,370 356,326" fill="{pal["accent"]}"/>
      {star4(400, 326, 20, pal["cream"])}
    ''')


# ─────────────────────────────────────────────────────────────────────────────
# Book 177: Lungo cammino verso la libertà (Nelson Mandela) — 7 scenes
# ─────────────────────────────────────────────────────────────────────────────

def _s177_01(pal: dict) -> str:
    """Shepherd behind the flock: leading calmly from the rear up sunlit hills."""
    return wrap_svg(f'''
      <!-- Warm distant rising horizon sun -->
      {halo(646, 134, 128, pal["accent"], 0.34, 0.14)}
      <circle cx="646" cy="134" r="56" fill="{pal["accent"]}"/>
      <!-- Rolling landscape hills -->
      <path d="M 0 318 Q 220 226 480 286 T 800 236 L 800 450 L 0 450 Z" fill="{pal["shadow"]}" opacity="0.68"/>
      <path d="M 0 356 Q 280 282 540 332 T 800 296 L 800 450 L 0 450 Z" fill="{pal["bg_mid"]}"/>
      <!-- Flock moving ahead toward the sunlit horizon -->
      {figure(398, 232, pal["cream"], 0.48)}
      {figure(476, 214, pal["cream"], 0.52)}
      {figure(558, 198, pal["cream"], 0.54)}
      {figure(626, 210, pal["soft"], 0.48)}
      <!-- Calm shepherd silhouette guiding from behind with staff -->
      {halo(186, 224, 96, pal["accent"], 0.4, 0.14)}
      {figure(186, 214, pal["accent"], 0.78)}
      <line x1="224" y1="176" x2="224" y2="346" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 224 176 Q 242 154 252 178" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
    ''')


def _s177_02(pal: dict) -> str:
    """Rivonia Trial: tall courtroom columns & single dignified figure in shaft of light."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall solemn courtroom columns -->
      <rect x="86" y="42" width="46" height="334" fill="{pal["shadow"]}"/>
      <rect x="206" y="42" width="46" height="334" fill="{pal["shadow"]}"/>
      <rect x="548" y="42" width="46" height="334" fill="{pal["shadow"]}"/>
      <rect x="668" y="42" width="46" height="334" fill="{pal["shadow"]}"/>
      <!-- Diagonal luminous beam piercing down onto the dock -->
      <polygon points="334,34 466,34 522,376 278,376" fill="{pal["accent"]}" opacity="0.18"/>
      {halo(400, 178, 92, pal["accent"], 0.4, 0.14)}
      <!-- Upright dignified figure in defendant's dock -->
      {figure(400, 152, pal["cream"], 0.92)}
      <!-- Courtroom wooden dock railing -->
      <rect x="312" y="294" width="176" height="82" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="336" y1="316" x2="464" y2="316" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s177_03(pal: dict) -> str:
    """Robben Island: stark barred cell window paired with the glowing university book."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Stark cell window with vertical bars casting crisp angled rays -->
      <rect x="116" y="76" width="212" height="196" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <line x1="168" y1="76" x2="168" y2="272" stroke="{pal["shadow"]}" stroke-width="10"/>
      <line x1="222" y1="76" x2="222" y2="272" stroke="{pal["shadow"]}" stroke-width="10"/>
      <line x1="276" y1="76" x2="276" y2="272" stroke="{pal["shadow"]}" stroke-width="10"/>
      <!-- Sunlight shaft sweeping down to the glowing book -->
      <polygon points="116,272 328,272 642,376 346,376" fill="{pal["accent"]}" opacity="0.16"/>

      <!-- Right: Open illuminated book ("the university") radiating ideas -->
      <g transform="translate(416, 224)">
        {halo(132, 34, 128, pal["accent"], 0.45, 0.16)}
        <polygon points="0,48 132,6 132,126 0,148" fill="{pal["cream"]}"/>
        <polygon points="264,48 132,6 132,126 264,148" fill="{pal["soft"]}"/>
        <line x1="132" y1="6" x2="132" y2="126" stroke="{pal["accent"]}" stroke-width="5"/>
        <line x1="28" y1="72" x2="108" y2="48" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.5"/>
        <line x1="28" y1="102" x2="108" y2="78" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.5"/>
        <line x1="156" y1="48" x2="236" y2="72" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.5"/>
        <line x1="156" y1="78" x2="236" y2="102" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.5"/>
        {star4(132, -38, 16, pal["accent"])}
        {star4(66, -12, 9, pal["cream"])}
        {star4(198, -12, 9, pal["cream"])}
      </g>
    ''')


def _s177_04(pal: dict) -> str:
    """Learning Afrikaans: dialogue arcs crossing prison bars via a shared open book."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Two figures on opposite sides of tall vertical bars -->
      {figure(174, 162, pal["cream"], 0.88)}
      {figure(626, 162, pal["muted"], 0.88)}
      <!-- Barred divider wall -->
      <line x1="364" y1="54" x2="364" y2="372" stroke="{pal["shadow"]}" stroke-width="10"/>
      <line x1="400" y1="54" x2="400" y2="372" stroke="{pal["shadow"]}" stroke-width="10"/>
      <line x1="436" y1="54" x2="436" y2="372" stroke="{pal["shadow"]}" stroke-width="10"/>
      <!-- Shared open book bridging the bars at center -->
      {halo(400, 266, 86, pal["accent"], 0.45, 0.16)}
      <rect x="336" y="236" width="128" height="62" rx="8" fill="{pal["cream"]}"/>
      <line x1="400" y1="236" x2="400" y2="298" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Dialogue wave arcs curving gracefully across the barrier -->
      <path d="M 224 148 Q 400 44 576 148" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7"/>
      <path d="M 244 176 Q 400 94 556 176" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.68"/>
      {star4(400, 92, 12, pal["accent"])}
    ''')


def _s177_05(pal: dict) -> str:
    """Conquering fear: poised upright figure stepping out of towering shadow with lantern glow."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Looming towering angular shadow wall on left -->
      <polygon points="40,370 40,68 238,142 328,370" fill="{pal["shadow"]}"/>
      <polygon points="154,370 258,92 374,370" fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Rising radiant beam to the right -->
      <polygon points="442,370 606,62 760,62 760,370" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Poised courageous figure striding forward carrying glowing core -->
      {halo(456, 206, 108, pal["accent"], 0.48, 0.18)}
      {figure(456, 146, pal["cream"], 0.92)}
      <!-- Glowing lantern/courage orb held forward -->
      <circle cx="518" cy="212" r="20" fill="{pal["accent"]}"/>
      <circle cx="518" cy="212" r="8" fill="{pal["cream"]}"/>
      {star4(584, 144, 14, pal["accent"])}
      {star4(648, 186, 10, pal["cream"])}
    ''')


def _s177_06(pal: dict) -> str:
    """Walk out of prison: wide-open heavy gates, broken chains behind, rising dawn path."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Distant dawn sun rising over horizon -->
      {halo(592, 236, 134, pal["accent"], 0.44, 0.18)}
      <path d="M 484 366 A 108 108 0 0 1 700 366 Z" fill="{pal["accent"]}"/>
      <!-- Wide open prison gates swinging outward on left -->
      <rect x="86" y="78" width="22" height="288" fill="{pal["shadow"]}"/>
      <polygon points="108,78 214,124 214,328 108,366" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <polygon points="312,78 242,124 242,328 312,366" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <!-- Left behind unattached broken chain links -->
      <ellipse cx="164" cy="348" rx="16" ry="9" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      <ellipse cx="192" cy="354" rx="16" ry="9" fill="none" stroke="{pal["muted"]}" stroke-width="4"/>
      <!-- Figure striding freely out toward the light -->
      <path d="M 228 366 L 592 366" stroke="{pal["cream"]}" stroke-width="4" opacity="0.65"/>
      {figure(404, 166, pal["cream"], 0.88)}
    ''')


def _s177_07(pal: dict) -> str:
    """President of all: diverse arc of unity beneath a glowing reconciliation bridge."""
    people = [
        (136, 266, pal["cream"]),
        (216, 246, pal["muted"]),
        (304, 232, pal["accent"]),
        (400, 212, pal["cream"]),
        (496, 232, pal["muted"]),
        (584, 246, pal["accent"]),
        (664, 266, pal["cream"]),
    ]
    figs = "".join(figure(x, y, col, 0.56 if i != 3 else 0.72) for i, (x, y, col) in enumerate(people))
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Luminous rising reconciliation rainbow/bridge arc uniting everyone -->
      {halo(400, 174, 118, pal["accent"], 0.35, 0.12)}
      <path d="M 96 312 A 304 268 0 0 1 704 312" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 136 312 A 264 230 0 0 1 664 312" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="9 9" opacity="0.65"/>
      {star4(400, 112, 18, pal["cream"])}
      {figs}
    ''')


SCENES_BY_BOOK = {
    19: [
        _s019_01, _s019_02, _s019_03, _s019_04, _s019_05,
        _s019_06, _s019_07, _s019_08, _s019_09,
    ],
    76: [
        _s076_01, _s076_02, _s076_03, _s076_04, _s076_05,
        _s076_06, _s076_07, _s076_08, _s076_09,
    ],
    119: [
        _s119_01, _s119_02, _s119_03, _s119_04, _s119_05,
        _s119_06, _s119_07,
    ],
    139: [
        _s139_01, _s139_02, _s139_03, _s139_04, _s139_05,
        _s139_06, _s139_07,
    ],
    157: [
        _s157_01, _s157_02, _s157_03, _s157_04, _s157_05,
        _s157_06, _s157_07,
    ],
    177: [
        _s177_01, _s177_02, _s177_03, _s177_04, _s177_05,
        _s177_06, _s177_07,
    ],
}
