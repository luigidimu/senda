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
# Book 125: Il codice circadiano (Satchin Panda) — 7 scenes
# ---------------------------------------------------------------------------

def _s125_01(pal: dict) -> str:
    """Two mice groups: unrestricted 24h feeding vs crisp 8h feeding window."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True, 44, 412)}
      <!-- LEFT: 24h unrestricted dial + pellets all around + heavy mouse -->
      <g transform="translate(200, 174)">
        <circle cx="0" cy="0" r="92" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="5"/>
        <circle cx="0" cy="0" r="70" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.5"/>
        <circle cx="0" cy="-76" r="8" fill="{pal["soft"]}"/>
        <circle cx="54" cy="-54" r="8" fill="{pal["soft"]}"/>
        <circle cx="76" cy="0" r="8" fill="{pal["soft"]}"/>
        <circle cx="54" cy="54" r="8" fill="{pal["soft"]}"/>
        <circle cx="0" cy="76" r="8" fill="{pal["soft"]}"/>
        <circle cx="-54" cy="54" r="8" fill="{pal["soft"]}"/>
        <circle cx="-76" cy="0" r="8" fill="{pal["soft"]}"/>
        <circle cx="-54" cy="-54" r="8" fill="{pal["soft"]}"/>
        <line x1="0" y1="0" x2="0" y2="-46" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="34" y2="20" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Heavy round mouse silhouette -->
      <g transform="translate(200, 342)" opacity="0.82">
        <path d="M -52 24 C -58 -26 42 -36 56 24 Z" fill="{pal["muted"]}"/>
        <circle cx="42" cy="-12" r="14" fill="{pal["muted"]}"/>
        <circle cx="28" cy="-24" r="11" fill="{pal["soft"]}"/>
        <path d="M -52 14 Q -84 22 -90 2" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="48" cy="-8" r="3" fill="{pal["shadow"]}"/>
      </g>
      <!-- RIGHT: Focused 8h glowing window + healthy sleek mouse -->
      <g transform="translate(600, 174)">
        {halo(0, 0, 114, pal["accent"], 0.35, 0.12)}
        <circle cx="0" cy="0" r="92" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" opacity="0.9"/>
        <!-- 8h sector wedge (120 deg) -->
        <path d="M 0 0 L 0 -92 A 92 92 0 0 1 79.7 46 Z" fill="{pal["accent"]}" opacity="0.88"/>
        <circle cx="0" cy="0" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="32" cy="-58" r="7" fill="{pal["cream"]}"/>
        <circle cx="64" cy="-12" r="7" fill="{pal["cream"]}"/>
        <circle cx="54" cy="24" r="7" fill="{pal["cream"]}"/>
        <line x1="0" y1="0" x2="0" y2="-56" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="48" y2="28" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
        {checkmark(64, -76, 17, pal["accent"], pal["cream"])}
      </g>
      <!-- Sleek active mouse silhouette -->
      <g transform="translate(596, 344)">
        <path d="M -46 24 C -36 -14 32 -16 54 24 Z" fill="{pal["cream"]}"/>
        <circle cx="42" cy="-4" r="12" fill="{pal["cream"]}"/>
        <circle cx="30" cy="-16" r="10" fill="{pal["accent"]}"/>
        <path d="M -46 14 Q -80 8 -96 20" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="46" cy="-2" r="2.8" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s125_02(pal: dict) -> str:
    """Every organ has its own internal clock synced around a central hub."""
    return wrap_svg(f'''
      <circle cx="400" cy="225" r="158" fill="none" stroke="{pal["cream"]}" stroke-width="1.6" stroke-dasharray="6 9" opacity="0.22"/>
      <circle cx="400" cy="225" r="110" fill="none" stroke="{pal["accent"]}" stroke-width="2" opacity="0.3"/>
      <!-- Radial sync lines -->
      <line x1="400" y1="225" x2="210" y2="112" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
      <line x1="400" y1="225" x2="590" y2="112" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
      <line x1="400" y1="225" x2="210" y2="338" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
      <line x1="400" y1="225" x2="590" y2="338" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
      <!-- Central master sun-clock -->
      {halo(400, 225, 76, pal["accent"], 0.5, 0.2)}
      <circle cx="400" cy="225" r="46" fill="{pal["accent"]}"/>
      <circle cx="400" cy="225" r="34" fill="none" stroke="{pal["cream"]}" stroke-width="2.4" opacity="0.8"/>
      <line x1="400" y1="225" x2="400" y2="200" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round"/>
      <line x1="400" y1="225" x2="420" y2="214" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="400" cy="225" r="5" fill="{pal["cream"]}"/>
      <!-- Top-left: Brain clock -->
      <g transform="translate(210, 112)">
        <circle cx="0" cy="0" r="52" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -22 6 C -28 -16 -6 -24 0 -10 C 6 -24 28 -16 22 6 C 24 20 8 24 0 18 C -8 24 -24 20 -22 6 Z" fill="{pal["accent_soft"]}" opacity="0.85"/>
        <line x1="0" y1="0" x2="0" y2="-28" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="18" y2="-8" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Top-right: Liver/leaf lobe clock -->
      <g transform="translate(590, 112)">
        <circle cx="0" cy="0" r="52" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -26 4 Q -16 -26 26 -14 Q 14 14 -6 18 Q -22 22 -26 4 Z" fill="{pal["accent_soft"]}" opacity="0.85"/>
        <line x1="0" y1="0" x2="0" y2="-28" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="20" y2="10" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Bottom-left: Gut/stomach clock -->
      <g transform="translate(210, 338)">
        <circle cx="0" cy="0" r="52" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -8 -22 Q 20 -20 18 6 Q 16 26 -10 22 Q -28 18 -18 0 Q -12 -10 -8 -22 Z" fill="{pal["accent_soft"]}" opacity="0.85"/>
        <line x1="0" y1="0" x2="0" y2="-28" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="-18" y2="12" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Bottom-right: Heart/muscle clock -->
      <g transform="translate(590, 338)">
        <circle cx="0" cy="0" r="52" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M 0 22 C -24 6 -24 -16 -8 -18 C -2 -19 0 -14 0 -10 C 0 -14 2 -19 8 -18 C 24 -16 24 6 0 22 Z" fill="{pal["accent_soft"]}" opacity="0.85"/>
        <line x1="0" y1="0" x2="0" y2="-28" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="18" y2="-10" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="4" fill="{pal["cream"]}"/>
      </g>
      {star4(400, 74, 11, pal["cream"])}
      {star4(400, 376, 11, pal["accent"])}
    ''')


def _s125_03(pal: dict) -> str:
    """Morning sunlight flooding through window waking the central brain clock."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Huge window opening with rising sun -->
      <rect x="64" y="54" width="248" height="278" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 102 222 A 86 86 0 0 1 274 222 Z" fill="{pal["accent"]}"/>
      {halo(188, 220, 108, pal["accent"], 0.4, 0.16)}
      <line x1="64" y1="222" x2="312" y2="222" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="188" y1="54" x2="188" y2="332" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
      <!-- Soft clouds inside window -->
      <rect x="92" y="106" width="66" height="16" rx="8" fill="{pal["cream"]}" opacity="0.4"/>
      <rect x="218" y="132" width="58" height="14" rx="7" fill="{pal["cream"]}" opacity="0.35"/>
      <!-- Sweeping diagonal sunlight beams across room -->
      <polygon points="312,68 728,186 728,358 312,318" fill="{pal["cream"]}" opacity="0.11"/>
      <polygon points="312,138 688,218 688,308 312,258" fill="{pal["accent"]}" opacity="0.12"/>
      <!-- Small dim desk lamp dwarfed by sunlight -->
      <g transform="translate(420, 318)" opacity="0.5">
        <rect x="-24" y="42" width="48" height="12" rx="4" fill="{pal["muted"]}"/>
        <line x1="0" y1="42" x2="-10" y2="-2" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="-28,0 16,-24 24,8 -20,22" fill="{pal["muted"]}"/>
      </g>
      <!-- Calm figure silhouette lit brightly facing morning sun -->
      <g transform="translate(612, 168)">
        {halo(0, -10, 68, pal["accent"], 0.48, 0.2)}
        <circle cx="0" cy="-10" r="34" fill="{pal["cream"]}"/>
        <!-- Glowing clock dial inside head -->
        <circle cx="0" cy="-10" r="21" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <line x1="0" y1="-10" x2="0" y2="-24" stroke="{pal["shadow"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="-10" x2="12" y2="-10" stroke="{pal["shadow"]}" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M -42 128 L -42 64 A 42 42 0 0 1 42 64 L 42 128 Z" fill="{pal["cream"]}" opacity="0.92"/>
      </g>
      {star4(520, 118, 12, pal["cream"])}
      {star4(704, 126, 10, pal["accent"])}
    ''')


def _s125_04(pal: dict) -> str:
    """Evening bright phone screen delaying melatonin vs dimmed night calm."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, False, 44, 412)}
      <!-- LEFT: Harsh bright screen beam keeping eye/brain wide awake -->
      <g transform="translate(106, 126)">
        <polygon points="94,160 250,24 250,220 94,186" fill="{pal["accent"]}" opacity="0.18"/>
        <!-- Tilted smartphone -->
        <rect x="0" y="96" width="96" height="150" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4" transform="rotate(-12 48 171)"/>
        <rect x="12" y="114" width="72" height="106" rx="6" fill="{pal["accent"]}" transform="rotate(-12 48 171)"/>
        <!-- Wide open awake eye -->
        <g transform="translate(208, 124)">
          <path d="M -52 0 Q 0 -42 52 0 Q 0 42 -52 0 Z" fill="{pal["cream"]}"/>
          <circle cx="0" cy="0" r="19" fill="{pal["shadow"]}"/>
          <circle cx="6" cy="-6" r="6" fill="{pal["accent"]}"/>
        </g>
        <!-- Delayed blocked melatonin arc -->
        <line x1="162" y1="210" x2="254" y2="210" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
        <circle cx="176" cy="210" r="8" fill="{pal["muted"]}"/>
        <circle cx="208" cy="210" r="8" fill="{pal["muted"]}" opacity="0.55"/>
        <circle cx="240" cy="210" r="8" fill="{pal["muted"]}" opacity="0.28"/>
      </g>
      <!-- RIGHT: Dimmed moonlit side with calm crescent & melatonin drops flowing -->
      <g transform="translate(600, 146)">
        {halo(0, -14, 92, pal["cream"], 0.28, 0.1)}
        <!-- Crescent moon -->
        <path d="M 18 -64 A 52 52 0 1 0 54 24 A 40 40 0 1 1 18 -64 Z" fill="{pal["cream"]}"/>
        {star4(-68, -42, 10, pal["cream"])}
        {star4(66, -48, 8, pal["accent"])}
        {star4(-54, 42, 7, pal["soft"])}
      </g>
      <!-- Gentle downward melatonin drops into closed sleeping arc -->
      <circle cx="566" cy="224" r="9" fill="{pal["accent"]}" opacity="0.85"/>
      <circle cx="600" cy="248" r="11" fill="{pal["accent"]}"/>
      <circle cx="634" cy="226" r="8" fill="{pal["accent"]}" opacity="0.7"/>
      <path d="M 526 306 Q 560 334 594 306" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 606 306 Q 640 334 674 306" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
    ''')


def _s125_05(pal: dict) -> str:
    """Horizontal 24h timeline dominated by >15h eating arc & camera reticle."""
    dots = [(112 + i * 48, 266) for i in range(11)]
    dot_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="{13 if i in (0, 5, 10) else 8}" fill="{pal["cream"] if i % 2 == 0 else pal["accent"]}"/>'
        for i, (x, y) in enumerate(dots)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Smartphone viewfinder reticle framing meals -->
      <g transform="translate(400, 118)">
        <rect x="-66" y="-48" width="132" height="96" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -42 -16 L -42 -30 L -28 -30 M 28 -30 L 42 -30 L 42 -16 M -42 16 L -42 30 L -28 30 M 28 30 L 42 30 L 42 16" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="18" fill="{pal["accent"]}" opacity="0.88"/>
        <circle cx="0" cy="0" r="9" fill="{pal["cream"]}"/>
      </g>
      <!-- Connector lines from viewfinder down to stretched eating band -->
      <line x1="334" y1="166" x2="112" y2="232" stroke="{pal["cream"]}" stroke-width="1.6" stroke-dasharray="5 7" opacity="0.3"/>
      <line x1="466" y1="166" x2="592" y2="232" stroke="{pal["cream"]}" stroke-width="1.6" stroke-dasharray="5 7" opacity="0.3"/>
      <!-- Full 24h track -->
      <rect x="64" y="246" width="672" height="40" rx="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Overly wide 15h+ eating window band -->
      <rect x="86" y="246" width="526" height="40" rx="20" fill="{pal["accent"]}" opacity="0.45" stroke="{pal["accent"]}" stroke-width="3"/>
      {dot_svg}
      <!-- Tiny night gap remaining -->
      <rect x="626" y="256" width="96" height="20" rx="10" fill="{pal["bg_dark"]}" opacity="0.85"/>
      <path d="M 678 260 A 6 6 0 1 0 682 271 A 4.8 4.8 0 1 1 678 260 Z" fill="{pal["cream"]}" opacity="0.7"/>
      <!-- Bracket showing excessive width -->
      <path d="M 86 306 L 86 322 L 612 322 L 612 306" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="349" cy="322" r="7" fill="{pal["accent"]}"/>
      <!-- Dawn sun on far left -->
      <circle cx="88" cy="212" r="14" fill="{pal["cream"]}"/>
      <circle cx="674" cy="212" r="12" fill="{pal["muted"]}"/>
    ''')


def _s125_06(pal: dict) -> str:
    """Closing the last meal 2-3 hours before bedtime."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- LEFT: Covered dinner cloche cleanly closed -->
      <g transform="translate(186, 266)">
        {halo(0, -18, 92, pal["cream"], 0.25, 0.08)}
        <rect x="-86" y="10" width="172" height="14" rx="7" fill="{pal["cream"]}"/>
        <path d="M -72 10 A 72 72 0 0 1 72 10 Z" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <circle cx="0" cy="-70" r="10" fill="{pal["accent"]}"/>
        <rect x="-78" y="30" width="156" height="62" rx="8" fill="{pal["shadow"]}" opacity="0.7"/>
      </g>
      <!-- CENTER: Calm 3-step glowing countdown buffer -->
      <line x1="304" y1="242" x2="496" y2="242" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.7"/>
      <g transform="translate(342, 242)">
        <circle cx="0" cy="0" r="20" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <circle cx="0" cy="0" r="7" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(400, 242)">
        <circle cx="0" cy="0" r="20" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <circle cx="0" cy="0" r="7" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(458, 242)">
        <circle cx="0" cy="0" r="20" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <circle cx="0" cy="0" r="7" fill="{pal["accent"]}"/>
      </g>
      <polygon points="496,242 478,230 478,254" fill="{pal["accent"]}"/>
      <!-- RIGHT: Peaceful bed under starry crescent moon -->
      <g transform="translate(612, 274)">
        <rect x="-92" y="-12" width="184" height="58" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <rect x="-82" y="-42" width="22" height="134" rx="6" fill="{pal["cream"]}"/>
        <rect x="66" y="-2" width="18" height="94" rx="6" fill="{pal["cream"]}"/>
        <!-- Pillow + blanket -->
        <rect x="-54" y="-26" width="54" height="22" rx="10" fill="{pal["cream"]}"/>
        <path d="M -8 -12 L 66 -12 L 66 36 L -24 36 Q -24 0 -8 -12 Z" fill="{pal["accent"]}" opacity="0.88"/>
      </g>
      <!-- Moon & stars above bed -->
      <g transform="translate(626, 128)">
        {halo(0, 0, 56, pal["accent"], 0.36, 0.14)}
        <path d="M 10 -32 A 30 30 0 1 0 32 14 A 24 24 0 1 1 10 -32 Z" fill="{pal["cream"]}"/>
        {star4(-50, -24, 9, pal["accent"])}
        {star4(44, -30, 8, pal["cream"])}
      </g>
    ''')


def _s125_07(pal: dict) -> str:
    """Night-shift worker & late laptop living against misaligned clock rings."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Night window behind -->
      <rect x="76" y="54" width="212" height="202" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <path d="M 188 94 A 34 34 0 1 0 212 142 A 27 27 0 1 1 188 94 Z" fill="{pal["cream"]}" opacity="0.82"/>
      {star4(122, 98, 9, pal["cream"])}
      {star4(242, 186, 7, pal["soft"])}
      {star4(134, 198, 7, pal["muted"])}
      <!-- Misaligned overlapping circadian rings on upper right -->
      <g transform="translate(534, 152)">
        <circle cx="-38" cy="0" r="76" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="14 8"/>
        <circle cx="38" cy="0" r="76" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
        <line x1="-38" y1="0" x2="-38" y2="-48" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="38" y1="0" x2="38" y2="48" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="-38" cy="0" r="7" fill="{pal["muted"]}"/>
        <circle cx="38" cy="0" r="7" fill="{pal["accent"]}"/>
        <!-- Friction spark where rings clash -->
        {star4(0, 0, 18, pal["accent"])}
      </g>
      <!-- Desk with glowing late laptop + worker silhouette -->
      <rect x="192" y="302" width="446" height="16" rx="5" fill="{pal["cream"]}" opacity="0.8"/>
      <rect x="232" y="318" width="16" height="58" fill="{pal["shadow"]}"/>
      <rect x="582" y="318" width="16" height="58" fill="{pal["shadow"]}"/>
      <!-- Glowing laptop screen -->
      <polygon points="338,236 450,236 436,302 324,302" fill="{pal["accent"]}" opacity="0.9"/>
      <rect x="312" y="294" width="142" height="10" rx="4" fill="{pal["cream"]}"/>
      <polygon points="338,236 226,176 226,312 324,302" fill="{pal["accent"]}" opacity="0.12"/>
      <!-- Worker silhouette leaning toward screen -->
      <g transform="translate(274, 240)">
        <circle cx="0" cy="-34" r="22" fill="{pal["cream"]}"/>
        <path d="M -30 62 L -20 6 A 26 26 0 0 1 28 10 L 34 62 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Coffee cup beside laptop -->
      <rect x="498" y="266" width="32" height="36" rx="5" fill="{pal["soft"]}"/>
      <path d="M 530 274 Q 546 274 546 286 Q 546 296 530 296" fill="none" stroke="{pal["soft"]}" stroke-width="4"/>
      <!-- Broken wavy dashed line along floor band -->
      <path d="M 64 408 Q 148 390 232 408 T 400 408 T 568 416 T 736 398" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.65"/>
    ''')


# ---------------------------------------------------------------------------
# Book 134: Guida alla buona vita (William B. Irvine) — 7 scenes
# ---------------------------------------------------------------------------

def _s134_01(pal: dict) -> str:
    """Four classical Stoic columns with glowing lantern arch & balanced stones."""
    cols = [176, 326, 474, 624]
    col_svg = "".join(
        f'<rect x="{x - 24}" y="138" width="48" height="196" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
        f'<line x1="{x - 9}" y1="154" x2="{x - 9}" y2="320" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>'
        f'<line x1="{x + 9}" y1="154" x2="{x + 9}" y2="320" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>'
        f'<rect x="{x - 34}" y="124" width="68" height="16" rx="4" fill="{pal["cream"]}"/>'
        f'<rect x="{x - 34}" y="330" width="68" height="14" rx="4" fill="{pal["cream"]}"/>'
        for x in cols
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Pediment & plinth -->
      <polygon points="104,118 400,46 696,118" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <rect x="120" y="116" width="560" height="12" rx="3" fill="{pal["cream"]}"/>
      <rect x="108" y="344" width="584" height="16" rx="4" fill="{pal["soft"]}"/>
      <rect x="86" y="360" width="628" height="14" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      {col_svg}
      <!-- Center glowing Stoic lantern & balanced zen stones -->
      {halo(400, 234, 68, pal["accent"], 0.45, 0.2)}
      <ellipse cx="400" cy="316" rx="44" ry="15" fill="{pal["cream"]}"/>
      <ellipse cx="400" cy="288" rx="32" ry="13" fill="{pal["accent"]}"/>
      <ellipse cx="400" cy="264" rx="22" ry="11" fill="{pal["cream"]}"/>
      <circle cx="400" cy="238" r="11" fill="{pal["accent"]}"/>
      <!-- Laurel apex star -->
      {star4(400, 88, 16, pal["accent"])}
    ''')


def _s134_02(pal: dict) -> str:
    """Negative visualization: solid cherished home vs fading dashed ghost."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True, 56, 406)}
      <!-- LEFT: Dashed fading outline imagining loss -->
      <g transform="translate(196, 250)" opacity="0.62">
        <polygon points="-86,-22 0,-96 86,-22" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="9 7" stroke-linejoin="round"/>
        <rect x="-68" y="-22" width="136" height="144" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="9 7"/>
        <rect x="-20" y="56" width="40" height="66" rx="4" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
        <circle cx="0" cy="-2" r="16" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      </g>
      <!-- Reflective eye/arc curving from left to right -->
      <path d="M 272 118 Q 400 44 528 118" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <polygon points="538,124 514,122 524,104" fill="{pal["accent"]}"/>
      <!-- RIGHT: Warm solid glowing cherished home -->
      <g transform="translate(604, 250)">
        {halo(0, 12, 134, pal["accent"], 0.42, 0.16)}
        <polygon points="-92,-22 0,-102 92,-22" fill="{pal["accent"]}"/>
        <rect x="-72" y="-22" width="144" height="144" rx="6" fill="{pal["cream"]}"/>
        <rect x="-22" y="56" width="44" height="66" rx="4" fill="{pal["shadow"]}"/>
        <rect x="-52" y="6" width="28" height="28" rx="4" fill="{pal["accent"]}"/>
        <rect x="24" y="6" width="28" height="28" rx="4" fill="{pal["accent"]}"/>
        {star4(0, -130, 14, pal["cream"])}
      </g>
    ''')


def _s134_03(pal: dict) -> str:
    """Trichotomy of control: three concentric rings with tennis focus inside core."""
    return wrap_svg(f'''
      <!-- Outer ring: no control -->
      <circle cx="400" cy="225" r="182" fill="{pal["shadow"]}" fill-opacity="0.45" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="10 9"/>
      <!-- Middle ring: partial control -->
      <circle cx="400" cy="225" r="126" fill="{pal["bg_mid"]}" fill-opacity="0.65" stroke="{pal["soft"]}" stroke-width="3.5"/>
      <!-- Inner ring: full internal control -->
      {halo(400, 225, 86, pal["accent"], 0.5, 0.22)}
      <circle cx="400" cy="225" r="68" fill="{pal["accent"]}"/>
      <!-- Minimalist tennis racket & ball centered cleanly inside control ring -->
      <g transform="translate(394, 225) rotate(-32)">
        <ellipse cx="0" cy="-16" rx="22" ry="28" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="-18" y1="-16" x2="18" y2="-16" stroke="{pal["cream"]}" stroke-width="1.6" opacity="0.7"/>
        <line x1="-14" y1="-32" x2="14" y2="-32" stroke="{pal["cream"]}" stroke-width="1.6" opacity="0.7"/>
        <line x1="0" y1="-44" x2="0" y2="12" stroke="{pal["cream"]}" stroke-width="1.6" opacity="0.7"/>
        <rect x="-5" y="12" width="10" height="38" rx="4" fill="{pal["cream"]}"/>
      </g>
      <circle cx="430" cy="198" r="12" fill="{pal["cream"]}"/>
      <path d="M 421 190 Q 430 198 422 206" fill="none" stroke="{pal["accent"]}" stroke-width="2"/>
      <!-- Drifting uncontrolled wind/clouds outside -->
      <circle cx="242" cy="164" r="7" fill="{pal["muted"]}" opacity="0.6"/>
      <circle cx="556" cy="288" r="9" fill="{pal["muted"]}" opacity="0.6"/>
      <circle cx="512" cy="96" r="6" fill="{pal["soft"]}" opacity="0.6"/>
      <circle cx="292" cy="348" r="8" fill="{pal["muted"]}" opacity="0.5"/>
      <!-- Outer floating trophy outside control -->
      <g transform="translate(652, 134)" opacity="0.45">
        <path d="M -20 -18 L 20 -18 L 14 10 L -14 10 Z" fill="{pal["muted"]}"/>
        <rect x="-5" y="10" width="10" height="14" fill="{pal["muted"]}"/>
        <rect x="-14" y="24" width="28" height="6" rx="2" fill="{pal["muted"]}"/>
      </g>
    ''')


def _s134_04(pal: dict) -> str:
    """Voluntary discomfort: simple bowl/stool vs cold shower & inner warmth."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True, 44, 412)}
      <!-- LEFT: Simple wooden stool & humble bowl -->
      <g transform="translate(200, 266)">
        <rect x="-64" y="34" width="128" height="16" rx="5" fill="{pal["cream"]}"/>
        <line x1="-44" y1="50" x2="-54" y2="106" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <line x1="44" y1="50" x2="54" y2="106" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
        <!-- Simple bowl -->
        <path d="M -46 -12 L 46 -12 A 46 38 0 0 1 -46 -12 Z" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-32" y="-20" width="64" height="8" rx="4" fill="{pal["cream"]}" opacity="0.5"/>
        <!-- Folded plain cloak -->
        <rect x="-52" y="-88" width="104" height="18" rx="8" fill="{pal["muted"]}"/>
        <rect x="-44" y="-108" width="88" height="18" rx="8" fill="{pal["soft"]}"/>
      </g>
      <!-- RIGHT: Brisk cold shower droplets over calm glowing figure -->
      <g transform="translate(600, 102)">
        <path d="M -58 0 A 58 34 0 0 1 58 0 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="-64" x2="0" y2="-32" stroke="{pal["cream"]}" stroke-width="8"/>
        <!-- Diagonal brisk water drops -->
        <line x1="-42" y1="18" x2="-48" y2="54" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-14" y1="24" x2="-20" y2="62" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="14" y1="20" x2="8" y2="56" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="42" y1="26" x2="36" y2="64" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-28" y1="76" x2="-34" y2="112" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="0" y1="84" x2="-6" y2="122" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="28" y1="78" x2="22" y2="114" stroke="{pal["accent_soft"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      {halo(600, 294, 72, pal["accent"], 0.45, 0.2)}
      {figure(600, 226, pal["cream"], 0.8)}
    ''')


def _s134_05(pal: dict) -> str:
    """Cato at the baths: jagged insults bouncing off a serene curved shield."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Classical bathhouse arch backdrop -->
      <path d="M 110 372 L 110 194 A 290 160 0 0 1 690 194 L 690 372" fill="none" stroke="{pal["muted"]}" stroke-width="3" opacity="0.28"/>
      <!-- Left: aggressive figure hurling jagged insults -->
      {figure(182, 168, pal["muted"], 0.9)}
      <!-- Sharp jagged insult shards flying right -->
      <polygon points="244,186 296,174 286,188 342,182 288,198 296,208" fill="{pal["cream"]}" opacity="0.78"/>
      <polygon points="262,226 320,214 312,228 366,222 314,238 320,248" fill="{pal["soft"]}" opacity="0.68"/>
      <polygon points="248,144 294,142 288,154 332,158 286,164 290,174" fill="{pal["muted"]}" opacity="0.7"/>
      <!-- Serene Stoic curved deflection shield -->
      <path d="M 412 104 A 118 142 0 0 1 412 318" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 432 126 A 104 120 0 0 1 432 296" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.5"/>
      <!-- Soft dissolving sparks on shield edge -->
      <circle cx="430" cy="164" r="6" fill="{pal["accent"]}"/>
      <circle cx="446" cy="212" r="8" fill="{pal["cream"]}"/>
      <circle cx="428" cy="256" r="5" fill="{pal["accent"]}"/>
      <!-- Right: Calm unbothered Cato silhouette -->
      {halo(578, 224, 96, pal["accent"], 0.42, 0.16)}
      {figure(578, 168, pal["cream"], 0.9)}
    ''')


def _s134_06(pal: dict) -> str:
    """Marcus Aurelius preparing at sunrise for difficult people ahead."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Sunrise horizon semicircle -->
      <path d="M 136 372 A 264 264 0 0 1 664 372 Z" fill="{pal["accent"]}" opacity="0.1"/>
      <path d="M 248 372 A 152 152 0 0 1 552 372" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.4"/>
      <!-- Left: Calm protagonist grounded inside luminous aura -->
      {halo(178, 236, 92, pal["accent"], 0.45, 0.18)}
      {figure(178, 174, pal["cream"], 0.9)}
      <!-- Three spiky / stormy silhouettes waiting along the morning road -->
      <g transform="translate(416, 0)" opacity="0.86">
        {figure(0, 184, pal["muted"], 0.8)}
        <polygon points="-28,118 -8,144 6,112 18,142 36,120 22,150 -22,150" fill="{pal["accent"]}"/>
      </g>
      <g transform="translate(546, 0)" opacity="0.78">
        {figure(0, 188, pal["soft"], 0.78)}
        <path d="M -26 144 Q -24 126 -6 128 Q 6 116 20 128 Q 34 128 30 144 Z" fill="{pal["muted"]}"/>
      </g>
      <g transform="translate(668, 0)" opacity="0.7">
        {figure(0, 192, pal["muted"], 0.76)}
        <line x1="-18" y1="138" x2="18" y2="122" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-18" y1="122" x2="18" y2="138" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Steady dashed path connecting protagonist past them -->
      <path d="M 218 338 Q 350 322 696 346" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="7 8" opacity="0.45"/>
    ''')


def _s134_07(pal: dict) -> str:
    """Wanting what you have: hedonic loop chasing orbs vs grounded peace."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True, 44, 412)}
      <!-- LEFT: Endless treadmill stairs chasing distant fading orbs -->
      <g transform="translate(102, 126)" opacity="0.82">
        <polyline points="12,216 62,216 62,174 112,174 112,132 162,132 162,90 212,90" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linejoin="round"/>
        <!-- Circular treadmill loop arrow -->
        <path d="M 212 128 A 56 56 0 1 1 132 192" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
        <circle cx="98" cy="112" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="152" cy="68" r="16" fill="none" stroke="{pal["soft"]}" stroke-width="3"/>
        <circle cx="206" cy="24" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.7"/>
        <!-- Climbing silhouette -->
        <circle cx="62" cy="126" r="16" fill="{pal["muted"]}"/>
        <line x1="62" y1="142" x2="62" y2="174" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Grounded figure beside warm heart & simple glowing cup -->
      <g transform="translate(600, 224)">
        {halo(0, 0, 134, pal["accent"], 0.44, 0.16)}
        <circle cx="0" cy="0" r="88" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Warm glowing heart centered -->
        <path d="M 0 38 C -46 6 -48 -32 -18 -38 C -6 -40 0 -30 0 -22 C 0 -30 6 -40 18 -38 C 48 -32 46 6 0 38 Z" fill="{pal["accent"]}"/>
        <!-- Two calm cradling curved arms/leaves -->
        <path d="M -56 26 Q -42 64 0 66 Q 42 64 56 26" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        {star4(-62, -62, 12, pal["cream"])}
        {star4(66, -54, 10, pal["accent"])}
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 144: Perché le nazioni falliscono (Acemoglu & Robinson) — 7 scenes
# ---------------------------------------------------------------------------

def _s144_01(pal: dict) -> str:
    """Nogales split cleanly down the middle by the border wall."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Sky sun arching evenly over both sides -->
      <path d="M 326 112 A 74 74 0 0 1 474 112" fill="{pal["accent"]}" opacity="0.28"/>
      <!-- LEFT HALF: Prospering ordered houses, trees, paved avenue -->
      <g transform="translate(88, 178)">
        <rect x="0" y="96" width="84" height="92" rx="4" fill="{pal["cream"]}"/>
        <polygon points="-8,96 42,56 92,96" fill="{pal["accent"]}"/>
        <rect x="28" y="138" width="28" height="50" fill="{pal["shadow"]}"/>
        <rect x="114" y="54" width="96" height="134" rx="4" fill="{pal["cream"]}"/>
        <rect x="106" y="42" width="112" height="16" rx="3" fill="{pal["accent"]}"/>
        <rect x="132" y="78" width="22" height="22" rx="2" fill="{pal["accent"]}"/>
        <rect x="168" y="78" width="22" height="22" rx="2" fill="{pal["accent"]}"/>
        <rect x="132" y="118" width="22" height="22" rx="2" fill="{pal["accent"]}"/>
        <rect x="168" y="118" width="22" height="22" rx="2" fill="{pal["accent"]}"/>
        <!-- Lush round tree -->
        <rect x="242" y="136" width="10" height="52" fill="{pal["soft"]}"/>
        <circle cx="247" cy="122" r="26" fill="{pal["accent"]}"/>
      </g>
      <!-- CENTER: Tall stark vertical border fence/wall -->
      <rect x="388" y="54" width="24" height="332" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {"".join(f'<line x1="392" y1="{y}" x2="408" y2="{y}" stroke="{pal["muted"]}" stroke-width="2"/>' for y in range(74, 376, 22))}
      <!-- RIGHT HALF: Sparse dim structures & cracked uneven road -->
      <g transform="translate(454, 178)" opacity="0.72">
        <rect x="0" y="110" width="88" height="78" rx="4" fill="{pal["muted"]}"/>
        <polygon points="-6,110 44,82 94,110" fill="{pal["shadow"]}"/>
        <rect x="32" y="142" width="24" height="46" fill="{pal["shadow"]}"/>
        <rect x="128" y="92" width="104" height="96" rx="4" fill="{pal["soft"]}"/>
        <rect x="120" y="84" width="120" height="10" fill="{pal["shadow"]}"/>
        <rect x="148" y="114" width="18" height="18" fill="{pal["shadow"]}"/>
        <rect x="188" y="114" width="18" height="18" fill="{pal["shadow"]}"/>
        <!-- Bare small tree -->
        <line x1="262" y1="188" x2="262" y2="128" stroke="{pal["muted"]}" stroke-width="7"/>
        <line x1="262" y1="152" x2="244" y2="132" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="262" y1="146" x2="280" y2="128" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- Smooth road marks on left vs jagged cracks on right -->
      <line x1="88" y1="402" x2="366" y2="402" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="28 16"/>
      <polyline points="434,406 492,396 544,412 608,398 672,410 718,402" fill="none" stroke="{pal["muted"]}" stroke-width="3.5"/>
    ''')


def _s144_02(pal: dict) -> str:
    """Inclusive broad-based dome vs extractive narrow crown funnel."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, False, 44, 412)}
      <!-- LEFT: Inclusive broad pillars lifting a radiant open dome -->
      <g transform="translate(200, 124)">
        {halo(0, 72, 126, pal["accent"], 0.32, 0.12)}
        <path d="M -132 104 A 132 104 0 0 1 132 104 Z" fill="{pal["accent"]}" opacity="0.88"/>
        <rect x="-140" y="102" width="280" height="16" rx="4" fill="{pal["cream"]}"/>
        <!-- Many equal supporting pillars -->
        {"".join(f'<rect x="{x - 10}" y="118" width="20" height="122" rx="3" fill="{pal["cream"]}"/>' for x in (-104, -52, 0, 52, 104))}
        <rect x="-136" y="236" width="272" height="14" rx="4" fill="{pal["accent"]}"/>
        {star4(0, -14, 14, pal["cream"])}
      </g>
      <!-- RIGHT: Extractive inverted funnel pulling drops into one vault crown -->
      <g transform="translate(600, 124)">
        <polygon points="-44,-6 -34,-44 -14,-24 0,-48 14,-24 34,-44 44,-6" fill="{pal["muted"]}"/>
        <rect x="-48" y="0" width="96" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="-28,58 28,58 138,246 -138,246" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" opacity="0.85"/>
        <!-- Coins pulled upward into top narrow apex -->
        <circle cx="-64" cy="212" r="10" fill="{pal["soft"]}"/>
        <circle cx="0" cy="218" r="10" fill="{pal["soft"]}"/>
        <circle cx="64" cy="212" r="10" fill="{pal["soft"]}"/>
        <circle cx="-26" cy="158" r="9" fill="{pal["muted"]}"/>
        <circle cx="26" cy="158" r="9" fill="{pal["muted"]}"/>
        <circle cx="0" cy="108" r="9" fill="{pal["accent"]}"/>
        <line x1="0" y1="196" x2="0" y2="74" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
      </g>
    ''')


def _s144_03(pal: dict) -> str:
    """1589 William Lee's stocking knitting frame blocked by Queen Elizabeth's veto."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Mechanical wooden knitting frame & stocking -->
      <g transform="translate(238, 124)">
        {halo(0, 108, 124, pal["accent"], 0.34, 0.12)}
        <rect x="-112" y="20" width="224" height="24" rx="4" fill="{pal["cream"]}"/>
        <rect x="-102" y="44" width="20" height="204" fill="{pal["soft"]}"/>
        <rect x="82" y="44" width="20" height="204" fill="{pal["soft"]}"/>
        <rect x="-102" y="136" width="204" height="16" fill="{pal["cream"]}"/>
        <!-- Knitting needles comb -->
        {"".join(f'<line x1="{x}" y1="44" x2="{x}" y2="112" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>' for x in range(-72, 80, 20))}
        <!-- Hanging stocking silhouette -->
        <path d="M -26 112 L 18 112 L 18 188 L 46 206 Q 56 218 42 228 L -18 228 Q -30 226 -26 208 Z" fill="{pal["accent"]}"/>
        {gear(102, 144, 28, 21, 8, pal["accent"], pal["shadow"])}
      </g>
      <!-- RIGHT: Regal crown & veto stamp blocking patent -->
      <g transform="translate(576, 178)">
        <polygon points="-58,-44 -48,-96 -22,-68 0,-104 22,-68 48,-96 58,-44" fill="{pal["cream"]}"/>
        <rect x="-62" y="-44" width="124" height="16" rx="4" fill="{pal["accent"]}"/>
        <!-- Crossed out scroll/patent circle -->
        <rect x="-56" y="12" width="112" height="132" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-34" y1="48" x2="34" y2="48" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-34" y1="76" x2="26" y2="76" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-34" y1="104" x2="32" y2="104" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="0" cy="78" r="56" fill="none" stroke="{pal["accent"]}" stroke-width="8"/>
        <line x1="-38" y1="40" x2="38" y2="116" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      </g>
    ''')


def _s144_04(pal: dict) -> str:
    """Black Death shock forking into open fields (West) vs tight bars (East)."""
    return wrap_svg(f'''
      <!-- Central shock cloud / hourglass junction -->
      <g transform="translate(152, 225)">
        {halo(0, 0, 82, pal["muted"], 0.35, 0.14)}
        <polygon points="-38,-56 38,-56 8,0 -8,0" fill="{pal["muted"]}"/>
        <polygon points="-8,0 8,0 38,56 -38,56" fill="{pal["soft"]}"/>
        <rect x="-46" y="-64" width="92" height="10" rx="4" fill="{pal["cream"]}"/>
        <rect x="-46" y="54" width="92" height="10" rx="4" fill="{pal["cream"]}"/>
      </g>
      <!-- Diverging bold pathways -->
      <path d="M 218 206 C 320 206 340 124 446 124" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="462,124 438,110 438,138" fill="{pal["accent"]}"/>
      <path d="M 218 244 C 320 244 340 326 446 326" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="462,326 438,312 438,340" fill="{pal["muted"]}"/>
      <!-- UPPER RIGHT: Broken chain & rising golden wheat sun (West) -->
      <g transform="translate(598, 124)">
        <rect x="-112" y="-68" width="224" height="136" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="-48" cy="18" r="26" fill="none" stroke="{pal["cream"]}" stroke-width="7"/>
        <circle cx="48" cy="-14" r="26" fill="none" stroke="{pal["cream"]}" stroke-width="7"/>
        {star4(0, 0, 20, pal["accent"])}
        {checkmark(82, -40, 16, pal["accent"], pal["cream"])}
      </g>
      <!-- LOWER RIGHT: Heavy iron bars fortress (East) -->
      <g transform="translate(598, 326)">
        <rect x="-112" y="-68" width="224" height="136" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        {"".join(f'<rect x="{x}" y="-48" width="12" height="96" rx="3" fill="{pal["muted"]}"/>' for x in range(-76, 84, 34))}
        <rect x="-92" y="-12" width="184" height="12" rx="3" fill="{pal["soft"]}"/>
        <rect x="-92" y="20" width="184" height="12" rx="3" fill="{pal["soft"]}"/>
      </g>
    ''')


def _s144_05(pal: dict) -> str:
    """Glorious Revolution 1688: balanced scale putting Parliament alongside Crown + gears."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Industrial gears rising gently behind the scale -->
      <g opacity="0.28">
        {gear(584, 152, 68, 54, 12, pal["accent"], pal["bg_dark"])}
        {gear(676, 232, 46, 36, 9, pal["cream"], pal["bg_dark"])}
      </g>
      <!-- Central scale stand -->
      <rect x="388" y="102" width="24" height="260" rx="6" fill="{pal["cream"]}"/>
      <rect x="318" y="354" width="164" height="22" rx="6" fill="{pal["accent"]}"/>
      <circle cx="400" cy="108" r="18" fill="{pal["accent"]}"/>
      <!-- Balanced horizontal beam -->
      <rect x="148" y="100" width="504" height="14" rx="7" fill="{pal["cream"]}"/>
      <!-- Left suspension & pan holding Crown -->
      <line x1="204" y1="114" x2="152" y2="238" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="204" y1="114" x2="256" y2="238" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <path d="M 136 238 L 272 238 A 68 30 0 0 1 136 238 Z" fill="{pal["soft"]}"/>
      <polygon points="164,234 172,194 190,214 204,188 218,214 236,194 244,234" fill="{pal["cream"]}"/>
      <!-- Right suspension & pan holding Parliament Dome -->
      <line x1="596" y1="114" x2="544" y2="238" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="596" y1="114" x2="648" y2="238" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <path d="M 528 238 L 664 238 A 68 30 0 0 1 528 238 Z" fill="{pal["accent"]}"/>
      <path d="M 548 234 A 48 44 0 0 1 644 234 Z" fill="{pal["cream"]}"/>
      <rect x="542" y="226" width="108" height="10" rx="3" fill="{pal["cream"]}"/>
      {star4(596, 174, 11, pal["accent"])}
    ''')


def _s144_06(pal: dict) -> str:
    """Botswana: diamond wealth channeled cleanly into shared schools, roads, trees."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Brilliant top diamond radiating wealth downward -->
      <g transform="translate(400, 116)">
        {halo(0, 0, 86, pal["accent"], 0.48, 0.2)}
        <polygon points="-44,-24 44,-24 68,6 0,68 -68,6" fill="{pal["accent"]}"/>
        <polygon points="-44,-24 44,-24 22,6 -22,6" fill="{pal["cream"]}" opacity="0.65"/>
        <polygon points="-22,6 22,6 0,68" fill="{pal["cream"]}" opacity="0.35"/>
      </g>
      <!-- Three branching pipelines feeding the country -->
      <path d="M 358 176 Q 274 226 196 276" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 6"/>
      <line x1="400" y1="186" x2="400" y2="276" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 6"/>
      <path d="M 442 176 Q 526 226 604 276" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="8 6"/>
      <!-- Left: Schoolhouse -->
      <g transform="translate(192, 326)">
        <polygon points="-64,-12 0,-56 64,-12" fill="{pal["cream"]}"/>
        <rect x="-52" y="-12" width="104" height="58" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-14" y="10" width="28" height="36" fill="{pal["accent"]}"/>
      </g>
      <!-- Center: Paved ascending road -->
      <g transform="translate(400, 326)">
        <polygon points="-32,-38 32,-38 72,46 -72,46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="0" y1="-26" x2="0" y2="34" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="10 8"/>
      </g>
      <!-- Right: Thriving acacia tree -->
      <g transform="translate(608, 326)">
        <rect x="-8" y="-18" width="16" height="64" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="-26" rx="68" ry="20" fill="{pal["accent"]}"/>
        <ellipse cx="-26" cy="-42" rx="34" ry="12" fill="{pal["cream"]}" opacity="0.72"/>
      </g>
    ''')


def _s144_07(pal: dict) -> str:
    """Vicious downward crown loop vs virtuous ascending interlocking gears loop."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True, 44, 412)}
      <!-- LEFT: Vicious dark circular trap -->
      <g transform="translate(200, 225)">
        <circle cx="0" cy="0" r="118" fill="none" stroke="{pal["muted"]}" stroke-width="10" stroke-dasharray="48 20"/>
        <polygon points="96,42 128,48 112,78" fill="{pal["muted"]}"/>
        <polygon points="-112,-42 -84,-52 -100,-80" fill="{pal["muted"]}"/>
        <circle cx="0" cy="0" r="68" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="-30,10 -24,-22 -8,-6 0,-26 8,-6 24,-22 30,10" fill="{pal["muted"]}"/>
        <rect x="-32" y="10" width="64" height="10" rx="3" fill="{pal["soft"]}"/>
      </g>
      <!-- RIGHT: Virtuous ascending interlocking cycle -->
      <g transform="translate(600, 225)">
        {halo(0, 0, 146, pal["accent"], 0.42, 0.14)}
        <circle cx="0" cy="0" r="118" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-dasharray="52 18"/>
        <polygon points="-4,-118 22,-134 22,-102" fill="{pal["accent"]}"/>
        <polygon points="4,118 -22,102 -22,134" fill="{pal["accent"]}"/>
        {gear(-28, -22, 42, 33, 8, pal["cream"], pal["bg_dark"], pal["accent"])}
        {gear(34, 28, 36, 28, 8, pal["accent"], pal["bg_dark"], pal["cream"])}
        {checkmark(88, -82, 18, pal["accent"], pal["cream"])}
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 154: Algoritmi per vivere (Brian Christian, Tom Griffiths) — 7 scenes
# ---------------------------------------------------------------------------

def _s154_01(pal: dict) -> str:
    """The 37% rule: observing first 3 apartments, choosing the next best."""
    houses = [
        (96, 276, 62, 86, False, False),
        (178, 250, 62, 112, False, False),
        (260, 266, 62, 96, False, False),
        (364, 282, 62, 80, False, False),
        (454, 178, 76, 184, True, True),
        (556, 254, 62, 108, False, False),
        (642, 272, 62, 90, False, False),
    ]
    h_svg = []
    for x, y, w, h, pick, bright in houses:
        fill = pal["accent"] if bright else (pal["muted"] if x < 340 else pal["soft"])
        op = "1" if bright else ("0.55" if x < 340 else "0.78")
        roof = f'<polygon points="{x - 8},{y} {x + w / 2},{y - 34} {x + w + 8},{y}" fill="{pal["cream"] if bright else fill}"/>'
        win = f'<rect x="{x + 16}" y="{y + 24}" width="{w - 32}" height="28" rx="4" fill="{pal["cream"] if bright else pal["shadow"]}"/>'
        h_svg.append(f'<g opacity="{op}">{roof}<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}"/>{win}</g>')
    return wrap_svg(f'''
      {floor_band(pal, 362)}
      <!-- Observation bracket around first 37% -->
      <rect x="74" y="182" width="268" height="186" rx="14" fill="{pal["shadow"]}" fill-opacity="0.48" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="7 7"/>
      <!-- Glowing halo behind chosen best apartment -->
      {halo(492, 224, 108, pal["accent"], 0.45, 0.16)}
      {"".join(h_svg)}
      <!-- Peak threshold dashed line from tallest observed house -->
      <line x1="178" y1="216" x2="698" y2="216" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.5"/>
      {checkmark(492, 108, 22, pal["accent"], pal["cream"])}
    ''')


def _s154_02(pal: dict) -> str:
    """Explore vs Exploit: full hourglass & mystery cloches vs empty & favorite plate."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, False, 44, 412)}
      <!-- LEFT: Full hourglass -> explore 3 mystery dishes -->
      <g transform="translate(200, 124)">
        <polygon points="-32,-38 32,-38 6,0 -6,0" fill="{pal["accent"]}"/>
        <polygon points="-6,0 6,0 32,38 -32,38" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="-38" y="-44" width="76" height="8" rx="3" fill="{pal["cream"]}"/>
        <rect x="-38" y="36" width="76" height="8" rx="3" fill="{pal["cream"]}"/>
      </g>
      <!-- Three mystery glowing cloches -->
      <g transform="translate(110, 316)">
        <path d="M -38 0 A 38 38 0 0 1 38 0 Z" fill="{pal["accent_soft"]}"/>
        <rect x="-44" y="0" width="88" height="8" rx="4" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-42" r="6" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(200, 316)">
        <path d="M -38 0 A 38 38 0 0 1 38 0 Z" fill="{pal["accent"]}"/>
        <rect x="-44" y="0" width="88" height="8" rx="4" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-42" r="6" fill="{pal["cream"]}"/>
        {star4(0, -68, 12, pal["accent"])}
      </g>
      <g transform="translate(290, 316)">
        <path d="M -38 0 A 38 38 0 0 1 38 0 Z" fill="{pal["soft"]}"/>
        <rect x="-44" y="0" width="88" height="8" rx="4" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-42" r="6" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: Low hourglass -> spotlight on beloved favorite plate -->
      <g transform="translate(600, 124)">
        <polygon points="-32,-38 32,-38 6,0 -6,0" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polygon points="-6,0 6,0 32,38 -32,38" fill="{pal["cream"]}"/>
        <rect x="-38" y="-44" width="76" height="8" rx="3" fill="{pal["cream"]}"/>
        <rect x="-38" y="36" width="76" height="8" rx="3" fill="{pal["cream"]}"/>
      </g>
      {halo(600, 296, 86, pal["accent"], 0.45, 0.18)}
      <ellipse cx="600" cy="316" rx="88" ry="20" fill="{pal["cream"]}"/>
      <ellipse cx="600" cy="310" rx="62" ry="13" fill="{pal["accent"]}"/>
      <path d="M 600 296 C 574 276 574 252 590 250 C 596 249 600 254 600 258 C 600 254 604 249 610 250 C 626 252 626 276 600 296 Z" fill="{pal["accent"]}"/>
    ''')


def _s154_03(pal: dict) -> str:
    """Pruning network with age: wide loose crowd vs tight radiant close circle."""
    crowd = [
        (114, 152), (176, 114), (248, 134), (294, 186), (132, 224),
        (196, 198), (256, 232), (118, 296), (192, 286), (274, 304), (232, 342),
    ]
    c_lines = "".join(
        f'<line x1="{crowd[i][0]}" y1="{crowd[i][1]}" x2="{crowd[i + 1][0]}" y2="{crowd[i + 1][1]}" stroke="{pal["muted"]}" stroke-width="1.6" opacity="0.4"/>'
        for i in range(len(crowd) - 1)
    )
    c_dots = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{pal["muted"]}" opacity="0.72"/>' for x, y in crowd)
    return wrap_svg(f'''
      {split_divider(pal, 400, True, 44, 412)}
      <!-- LEFT: Wide loose network of acquaintances -->
      {c_lines}
      {c_dots}
      <!-- Transition arrow -->
      <line x1="342" y1="225" x2="438" y2="225" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <polygon points="454,225 430,211 430,239" fill="{pal["accent"]}"/>
      <!-- RIGHT: Tight luminous triad of closest friends -->
      {halo(600, 225, 134, pal["accent"], 0.42, 0.16)}
      <line x1="600" y1="138" x2="516" y2="286" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="600" y1="138" x2="684" y2="286" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="516" y1="286" x2="684" y2="286" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="600" cy="138" r="32" fill="{pal["cream"]}"/>
      <circle cx="516" cy="286" r="32" fill="{pal["cream"]}"/>
      <circle cx="684" cy="286" r="32" fill="{pal["cream"]}"/>
      <circle cx="600" cy="138" r="12" fill="{pal["accent"]}"/>
      <circle cx="516" cy="286" r="12" fill="{pal["accent"]}"/>
      <circle cx="684" cy="286" r="12" fill="{pal["accent"]}"/>
      {star4(600, 236, 16, pal["accent"])}
    ''')


def _s154_04(pal: dict) -> str:
    """Desk paper stack working as LRU cache: used sheet lifted back on top."""
    layers = [
        (306, pal["muted"], "0.55"),
        (282, pal["soft"], "0.7"),
        (258, pal["muted"], "0.62"),
        (234, pal["soft"], "0.75"),
        (210, pal["cream"], "0.88"),
        (186, pal["soft"], "0.78"),
    ]
    stack_svg = "".join(
        f'<rect x="242" y="{y}" width="316" height="18" rx="4" fill="{col}" opacity="{op}" stroke="{pal["shadow"]}" stroke-width="1.5"/>'
        for y, col, op in layers
    )
    return wrap_svg(f'''
      {floor_band(pal, 342)}
      <!-- Desk surface edge -->
      <rect x="116" y="330" width="568" height="22" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="168" y="352" width="18" height="62" fill="{pal["shadow"]}"/>
      <rect x="614" y="352" width="18" height="62" fill="{pal["shadow"]}"/>
      <!-- Paper stack -->
      {stack_svg}
      <!-- Glowing top active cache sheet -->
      {halo(400, 128, 118, pal["accent"], 0.34, 0.14)}
      <polygon points="274,116 526,116 566,154 234,154" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="302" y1="134" x2="498" y2="134" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Curved LRU lift arrow bringing sheet from mid-stack right to the top -->
      <path d="M 564 268 C 668 268 672 132 568 132" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="552,132 578,118 578,146" fill="{pal["accent"]}"/>
      <!-- Symmetrical faint ghost slot -->
      <line x1="258" y1="267" x2="542" y2="267" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.4"/>
    ''')


def _s154_05(pal: dict) -> str:
    """Mars Pathfinder 1997 bug: priority inversion fixed from Earth."""
    return wrap_svg(f'''
      <!-- Deep sky with distant glowing Earth -->
      {star4(114, 92, 9, pal["cream"])}
      {star4(268, 72, 7, pal["soft"])}
      {star4(498, 86, 8, pal["cream"])}
      <g transform="translate(658, 96)">
        {halo(0, 0, 56, pal["accent"], 0.4, 0.18)}
        <circle cx="0" cy="0" r="28" fill="{pal["accent"]}"/>
        <path d="M -14 -8 Q 0 -16 14 -4 Q 8 10 -6 8 Z" fill="{pal["cream"]}" opacity="0.8"/>
      </g>
      <!-- Signal beam from Earth down to rover antenna -->
      <line x1="636" y1="118" x2="404" y2="218" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 8"/>
      <!-- Rolling Martian surface horizon -->
      <path d="M 0 326 Q 160 282 320 318 T 640 312 T 800 326 L 800 450 L 0 450 Z" fill="{pal["shadow"]}"/>
      <ellipse cx="148" cy="364" rx="46" ry="12" fill="{pal["bg_dark"]}" opacity="0.7"/>
      <ellipse cx="642" cy="382" rx="62" ry="14" fill="{pal["bg_dark"]}" opacity="0.7"/>
      <!-- Minimalist Mars rover -->
      <g transform="translate(318, 294)">
        <rect x="-78" y="-32" width="156" height="44" rx="8" fill="{pal["cream"]}"/>
        <line x1="86" y1="-32" x2="86" y2="-82" stroke="{pal["cream"]}" stroke-width="5"/>
        <circle cx="86" cy="-82" r="14" fill="{pal["accent"]}"/>
        <rect x="-46" y="-58" width="54" height="26" rx="4" fill="{pal["accent"]}"/>
        <!-- 6 rover wheels -->
        <circle cx="-62" cy="24" r="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="0" cy="24" r="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="62" cy="24" r="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      </g>
      <!-- Priority swap gears/bars floating beside rover -->
      <g transform="translate(152, 168)">
        <rect x="-56" y="-26" width="112" height="18" rx="9" fill="{pal["accent"]}"/>
        <rect x="-56" y="4" width="76" height="18" rx="9" fill="{pal["muted"]}" opacity="0.65"/>
        <path d="M 74 -16 Q 94 0 74 14" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
    ''')


def _s154_06(pal: dict) -> str:
    """Berlin Wall & Copernican interval prediction arc."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Observation timeline bracketing past & future span -->
      <path d="M 104 166 Q 388 54 672 166" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="8 7"/>
      <circle cx="104" cy="166" r="10" fill="{pal["cream"]}"/>
      <circle cx="326" cy="116" r="13" fill="{pal["accent"]}"/>
      <circle cx="672" cy="166" r="10" fill="{pal["accent"]}"/>
      <!-- Intact wall running across left/center -->
      <rect x="64" y="216" width="448" height="156" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="64" y="196" width="448" height="20" rx="10" fill="{pal["soft"]}"/>
      {"".join(f'<line x1="{x}" y1="216" x2="{x}" y2="372" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>' for x in range(138, 490, 74))}
      <!-- Observer standing calmly looking at wall -->
      {figure(326, 256, pal["cream"], 0.62)}
      <!-- Wall crumbling into free falling blocks on right -->
      <rect x="536" y="236" width="52" height="44" rx="4" fill="{pal["soft"]}" transform="rotate(14 562 258)"/>
      <rect x="606" y="284" width="56" height="42" rx="4" fill="{pal["accent"]}" transform="rotate(-18 634 305)"/>
      <rect x="546" y="318" width="60" height="48" rx="4" fill="{pal["muted"]}" transform="rotate(6 576 342)"/>
      <rect x="668" y="328" width="50" height="40" rx="4" fill="{pal["soft"]}" transform="rotate(24 693 348)"/>
      {star4(624, 214, 15, pal["accent"])}
    ''')


def _s154_07(pal: dict) -> str:
    """Overfitting: smooth generalizing curve vs wildly zigzagging noisy fit."""
    dots = [(118, 294), (186, 256), (254, 266), (322, 224), (390, 212), (458, 178), (526, 176), (594, 148), (662, 128)]
    dot_svg = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{pal["cream"]}"/>' for x, y in dots)
    return wrap_svg(f'''
      <!-- Clean chart frame -->
      <rect x="68" y="54" width="664" height="334" rx="14" fill="{pal["shadow"]}" fill-opacity="0.55" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Future prediction zone shaded right -->
      <rect x="548" y="54" width="184" height="334" rx="14" fill="{pal["accent"]}" opacity="0.08"/>
      <line x1="548" y1="54" x2="548" y2="388" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.5"/>
      <!-- Wildly overfitting zigzag line flying off in future -->
      <polyline points="94,350 118,294 152,326 186,256 220,308 254,266 288,162 322,224 356,282 390,212 424,116 458,178 492,262 526,176 594,318 662,68 708,364"
                fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linejoin="round" opacity="0.82"/>
      <!-- Smooth generalizing accent curve gliding cleanly -->
      <path d="M 96 312 Q 360 222 702 114" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      {dot_svg}
      {checkmark(674, 122, 18, pal["accent"], pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# Book 165: Story (Robert McKee) — 7 scenes
# ---------------------------------------------------------------------------

def _s165_01(pal: dict) -> str:
    """Principles not rules: rigid iron box vs compass & soaring paper plane."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True, 44, 412)}
      <!-- LEFT: Rigid locked rule grid trapping dim small plane -->
      <g transform="translate(200, 225)" opacity="0.72">
        <rect x="-112" y="-112" width="224" height="224" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="-112" y1="-36" x2="112" y2="-36" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-112" y1="36" x2="112" y2="36" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-36" y1="-112" x2="-36" y2="112" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="36" y1="-112" x2="36" y2="112" stroke="{pal["muted"]}" stroke-width="3"/>
        <polygon points="-28,12 28,-8 4,24" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Open compass arch launching dynamic soaring paper plane -->
      <g transform="translate(600, 225)">
        {halo(0, -10, 126, pal["accent"], 0.36, 0.14)}
        <path d="M -98 112 L 0 -106 L 98 112" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="0" cy="-106" r="14" fill="{pal["accent"]}"/>
        <path d="M -72 28 Q 0 -32 72 28" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
        <!-- Dynamic soaring paper plane escaping frame -->
        <g transform="translate(36, -12) rotate(-26)">
          <polygon points="-44,18 52,-14 -8,34" fill="{pal["cream"]}"/>
          <polygon points="-44,18 52,-14 -14,2" fill="{pal["accent"]}"/>
        </g>
        {star4(-78, -68, 12, pal["accent"])}
      </g>
    ''')


def _s165_02(pal: dict) -> str:
    """Inciting incident shattering flat equilibrium into a rising dramatic arc."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Calm flat line on left leading to fracture point -->
      <line x1="68" y1="262" x2="328" y2="262" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Glowing envelope/comet striking equilibrium -->
      {halo(328, 262, 68, pal["accent"], 0.55, 0.22)}
      <line x1="212" y1="68" x2="322" y2="246" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="328,256 300,236 334,218" fill="{pal["accent"]}"/>
      <!-- Shatter spark rays -->
      <line x1="328" y1="262" x2="294" y2="296" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="328" y1="262" x2="364" y2="302" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Sweeping dramatic rising story arc launching right -->
      <path d="M 332 262 Q 464 260 546 168 T 722 96" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="722" cy="96" r="14" fill="{pal["cream"]}"/>
      <circle cx="328" cy="262" r="16" fill="{pal["cream"]}"/>
      {star4(588, 128, 14, pal["cream"])}
    ''')


def _s165_03(pal: dict) -> str:
    """The Gap: expected dashed line vs dramatic chasm opening into discovery."""
    return wrap_svg(f'''
      <!-- Two dramatic dark cliff ledges framing the glowing gap -->
      <path d="M 0 218 L 246 218 L 298 450 L 0 450 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 554 218 L 800 218 L 800 450 L 502 450 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Glowing canyon chasm energy -->
      <path d="M 298 450 L 246 218 L 554 218 L 502 450 Z" fill="{pal["accent"]}" opacity="0.1"/>
      <!-- Straight dashed expectation line across gap -->
      <line x1="214" y1="168" x2="594" y2="168" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="9 9"/>
      <circle cx="594" cy="168" r="10" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Dramatic unexpected curved leap dropping into chasm then soaring -->
      <path d="M 214 168 Q 372 368 486 244 T 668 104" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Small protagonist standing at left ledge -->
      {figure(176, 134, pal["cream"], 0.45)}
      {star4(668, 104, 22, pal["accent"])}
      {halo(400, 326, 62, pal["accent"], 0.35, 0.14)}
    ''')


def _s165_04(pal: dict) -> str:
    """True character revealed by choice under high pressure."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Pressing dark walls closing symmetrically from both sides -->
      <polygon points="0,0 184,84 184,376 0,450" fill="{pal["shadow"]}" opacity="0.88"/>
      <polygon points="800,0 616,84 616,376 800,450" fill="{pal["shadow"]}" opacity="0.88"/>
      <!-- Narrow dramatic overhead spotlight cone -->
      <polygon points="344,0 456,0 562,376 238,376" fill="{pal["cream"]}" opacity="0.12"/>
      <!-- Two diverging choice portals left & right -->
      <rect x="218" y="138" width="96" height="148" rx="48" fill="none" stroke="{pal["muted"]}" stroke-width="6"/>
      <rect x="486" y="138" width="96" height="148" rx="48" fill="{pal["accent"]}" fill-opacity="0.24" stroke="{pal["accent"]}" stroke-width="6"/>
      {star4(534, 206, 18, pal["accent"])}
      <!-- Lone figure poised at center crossroads -->
      {halo(400, 232, 68, pal["accent"], 0.44, 0.16)}
      {figure(400, 174, pal["cream"], 0.85)}
    ''')


def _s165_05(pal: dict) -> str:
    """Every scene turns: dynamic storyboard polarity flip around central pivot."""
    return wrap_svg(f'''
      <!-- Diagonal tilted storyboard frame -->
      <g transform="translate(400, 225) rotate(-5)">
        <rect x="-306" y="-144" width="612" height="288" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Film sprocket holes top & bottom -->
        {"".join(f'<rect x="{x}" y="-128" width="26" height="14" rx="3" fill="{pal["muted"]}" opacity="0.5"/>' for x in range(-278, 280, 56))}
        {"".join(f'<rect x="{x}" y="114" width="26" height="14" rx="3" fill="{pal["muted"]}" opacity="0.5"/>' for x in range(-278, 280, 56))}
        <!-- Left half: dark shaded negative polarity -->
        <rect x="-284" y="-98" width="264" height="196" rx="8" fill="{pal["bg_dark"]}"/>
        <path d="M -226 -42 A 42 42 0 1 0 -174 34 A 34 34 0 1 1 -226 -42 Z" fill="{pal["muted"]}"/>
        <line x1="-220" y1="62" x2="-92" y2="62" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Right half: luminous positive polarity -->
        <rect x="20" y="-98" width="264" height="196" rx="8" fill="{pal["accent"]}" opacity="0.22" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="152" cy="-4" r="44" fill="{pal["accent"]}"/>
        <polyline points="86,62 152,4 218,62" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Bold central revolving turn arrow -->
        {halo(0, 0, 54, pal["accent"], 0.65, 0.25)}
        <circle cx="0" cy="0" r="34" fill="{pal["cream"]}"/>
        <path d="M -14 -8 A 16 16 0 0 1 14 -8" fill="none" stroke="{pal["shadow"]}" stroke-width="4.5" stroke-linecap="round"/>
        <polygon points="18,-2 8,-14 22,-14" fill="{pal["shadow"]}"/>
        <path d="M 14 8 A 16 16 0 0 1 -14 8" fill="none" stroke="{pal["shadow"]}" stroke-width="4.5" stroke-linecap="round"/>
        <polygon points="-18,2 -8,14 -22,14" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s165_06(pal: dict) -> str:
    """Subtext iceberg: polite tidy teacups above vs huge emotional currents below."""
    return wrap_svg(f'''
      <!-- Deep underwater shadow section -->
      <rect x="0" y="206" width="800" height="244" fill="{pal["shadow"]}" opacity="0.82"/>
      <path d="M 0 206 Q 100 194 200 206 T 400 206 T 600 206 T 800 206" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.7"/>
      <!-- ABOVE: Two polite small figures & tidy speech bubbles -->
      {figure(236, 98, pal["cream"], 0.56)}
      {figure(564, 98, pal["cream"], 0.56)}
      <rect x="292" y="88" width="86" height="40" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="312" y1="108" x2="358" y2="108" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <rect x="422" y="88" width="86" height="40" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="442" y1="108" x2="488" y2="108" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Small tip of iceberg on surface -->
      <polygon points="338,206 400,158 462,206" fill="{pal["soft"]}"/>
      <!-- BELOW: Massive dramatic glowing subtext iceberg & colliding waves -->
      <polygon points="242,206 558,206 608,326 400,418 192,326" fill="{pal["accent"]}" fill-opacity="0.28" stroke="{pal["accent"]}" stroke-width="4"/>
      <polygon points="318,246 400,378 482,246" fill="{pal["accent"]}" opacity="0.45"/>
      <!-- Bold jagged internal wave arcs -->
      <polyline points="118,308 188,268 258,332 328,262" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.45"/>
      <polyline points="472,262 542,332 612,268 682,308" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.45"/>
      {star4(400, 314, 22, pal["cream"])}
    ''')


def _s165_07(pal: dict) -> str:
    """Climax: steep summit peak under blazing eclipse halo flare."""
    return wrap_svg(f'''
      <!-- Dramatic eclipse sun halo directly behind razor summit -->
      {halo(400, 146, 118, pal["accent"], 0.48, 0.2)}
      <circle cx="400" cy="146" r="56" fill="{pal["cream"]}"/>
      <circle cx="400" cy="146" r="46" fill="{pal["accent"]}"/>
      <!-- Steep rising mountain ridge silhouette -->
      <polygon points="40,420 218,256 298,292 400,162 502,292 582,256 760,420" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <!-- Highlighted snow/light left ridge leading to peak -->
      <polygon points="400,162 298,292 362,318 400,214" fill="{pal["cream"]}" opacity="0.16"/>
      <!-- Sweeping converging dramatic energy arcs bursting at peak -->
      <path d="M 96 368 Q 282 264 394 156" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 704 368 Q 518 264 406 156" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="8 8"/>
      <!-- Razor burst flare star at climax point -->
      {star4(400, 146, 34, pal["cream"])}
      <circle cx="400" cy="146" r="10" fill="{pal["shadow"]}"/>
    ''')


# ---------------------------------------------------------------------------
# Book 174: Open. La mia storia (Andre Agassi) — 7 scenes
# ---------------------------------------------------------------------------

def _s174_01(pal: dict) -> str:
    """I hate tennis: tilted court, looming giant racket shadow over small kid."""
    return wrap_svg(f'''
      <!-- Geometric perspective tennis court -->
      <polygon points="124,256 676,256 748,408 52,408" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="400" y1="256" x2="400" y2="408" stroke="{pal["cream"]}" stroke-width="3" opacity="0.7"/>
      <line x1="88" y1="326" x2="712" y2="326" stroke="{pal["cream"]}" stroke-width="3" opacity="0.7"/>
      <!-- Net line raised -->
      <line x1="124" y1="226" x2="676" y2="226" stroke="{pal["accent"]}" stroke-width="5"/>
      <line x1="124" y1="226" x2="124" y2="274" stroke="{pal["cream"]}" stroke-width="5"/>
      <line x1="676" y1="226" x2="676" y2="274" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Giant looming oppressive racket silhouette -->
      <g transform="translate(468, 128) rotate(32)" opacity="0.88">
        <ellipse cx="0" cy="-16" rx="76" ry="96" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="10"/>
        <line x1="-58" y1="-16" x2="58" y2="-16" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-46" y1="-64" x2="46" y2="-64" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-46" y1="32" x2="46" y2="32" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="0" y1="-112" x2="0" y2="80" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="-12" y="80" width="24" height="128" rx="6" fill="{pal["muted"]}"/>
      </g>
      <!-- Small solitary child figure standing in vast shadow -->
      {halo(256, 286, 48, pal["accent"], 0.36, 0.14)}
      {figure(256, 246, pal["cream"], 0.56)}
      <circle cx="298" cy="342" r="10" fill="{pal["accent"]}"/>
    ''')


def _s174_02(pal: dict) -> str:
    """The Dragon: ball machine launching relentless fan of tennis balls."""
    balls = [
        (332, 178, 11), (382, 146, 12), (432, 122, 10), (484, 152, 11),
        (356, 224, 11), (424, 206, 13), (492, 198, 10), (546, 174, 11),
        (396, 256, 10), (464, 242, 12), (534, 232, 11), (594, 212, 11),
    ]
    b_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="1.5"/>'
        for x, y, r in balls
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- The Dragon ball-launching machine -->
      <g transform="translate(158, 258)">
        <rect x="-74" y="-58" width="148" height="126" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Ball hopper top -->
        <polygon points="-58,-58 58,-58 84,-118 -84,-118" fill="{pal["soft"]}" opacity="0.72"/>
        <circle cx="-32" cy="-78" r="11" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-78" r="11" fill="{pal["accent"]}"/>
        <circle cx="32" cy="-78" r="11" fill="{pal["accent"]}"/>
        <!-- Firing cannon barrel -->
        <polygon points="56,-28 136,-64 148,-24 64,14" fill="{pal["cream"]}"/>
        <ellipse cx="142" cy="-44" rx="10" ry="20" fill="{pal["accent"]}"/>
        <!-- Heavy drive wheels -->
        <circle cx="-44" cy="86" r="24" fill="{pal["muted"]}"/>
        <circle cx="44" cy="86" r="24" fill="{pal["muted"]}"/>
      </g>
      <!-- Fan trajectories blasting toward kid -->
      <path d="M 304 214 Q 442 126 608 168" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.5"/>
      <path d="M 304 214 Q 448 206 618 228" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.5"/>
      {b_svg}
      <!-- Braced small silhouette on right with racket raised -->
      {figure(668, 224, pal["cream"], 0.7)}
      <g transform="translate(626, 252) rotate(-28)">
        <ellipse cx="0" cy="-22" rx="18" ry="24" fill="none" stroke="{pal["cream"]}" stroke-width="4.5"/>
        <rect x="-4" y="2" width="8" height="28" rx="3" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s174_03(pal: dict) -> str:
    """The wig held nervously by hairpins during the 1990 Roland Garros final."""
    return wrap_svg(f'''
      <!-- Dramatic arena spotlight cone -->
      <polygon points="292,0 508,0 648,450 152,450" fill="{pal["cream"]}" opacity="0.09"/>
      <!-- Blurred stadium crowd arcs behind -->
      <path d="M 48 312 Q 400 228 752 312" fill="none" stroke="{pal["muted"]}" stroke-width="14" opacity="0.24"/>
      <path d="M 48 348 Q 400 264 752 348" fill="none" stroke="{pal["muted"]}" stroke-width="14" opacity="0.18"/>
      <!-- Center silhouette head -->
      <g transform="translate(400, 246)">
        <circle cx="0" cy="0" r="88" fill="{pal["cream"]}"/>
        <!-- Tilted slipping wavy hairpiece/wig -->
        <g transform="translate(8, -68) rotate(11)">
          <path d="M -98 22 C -106 -52 -32 -78 24 -64 C 86 -52 112 -14 96 28 C 64 12 -46 8 -98 22 Z" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
          <!-- Two tiny gleaming hairpins holding it desperately -->
          <rect x="-54" y="-8" width="42" height="8" rx="4" fill="{pal["accent"]}" transform="rotate(-14 -33 -4)"/>
          <rect x="22" y="-12" width="42" height="8" rx="4" fill="{pal["accent"]}" transform="rotate(16 43 -8)"/>
        </g>
        <!-- Worried simple curved brow/wind gusts -->
        <path d="M -182 -56 Q -132 -72 -106 -44" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 118 -82 Q 168 -96 206 -64" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="7 7" stroke-linecap="round"/>
      </g>
      {star4(236, 134, 12, pal["accent"])}
      {star4(578, 126, 10, pal["cream"])}
    ''')


def _s174_04(pal: dict) -> str:
    """The fall to rank 141: plunging line, discarded racket & folded confession letter."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Steep plunging ranking trajectory dropping to valley -->
      <polyline points="96,86 214,132 304,118 432,262 548,342 688,354"
                fill="none" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="96" cy="86" r="12" fill="{pal["cream"]}"/>
      <circle cx="548" cy="342" r="13" fill="{pal["accent"]}"/>
      <!-- Subtle cracked horizontal court lines underneath -->
      <line x1="126" y1="312" x2="362" y2="312" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.4"/>
      <!-- Discarded flat tennis racket resting on ground -->
      <g transform="translate(274, 344) rotate(78)" opacity="0.78">
        <ellipse cx="0" cy="-24" rx="28" ry="38" fill="none" stroke="{pal["soft"]}" stroke-width="6"/>
        <rect x="-6" y="14" width="12" height="54" rx="4" fill="{pal["soft"]}"/>
      </g>
      <!-- Folded sealed letter envelope with dim single spotlight -->
      <g transform="translate(492, 266)">
        {halo(0, 0, 62, pal["accent"], 0.36, 0.14)}
        <rect x="-58" y="-38" width="116" height="76" rx="8" fill="{pal["cream"]}"/>
        <polyline points="-54,-34 0,8 54,-34" fill="none" stroke="{pal["shadow"]}" stroke-width="4" stroke-linejoin="round"/>
        <circle cx="0" cy="8" r="10" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s174_05(pal: dict) -> str:
    """The comeback: 4 Grand Slam pedestals ascending to golden cup & #1 crown."""
    steps = [
        (162, 294, 78, 72, pal["soft"]),
        (288, 250, 78, 116, pal["soft"]),
        (414, 206, 78, 160, pal["cream"]),
        (540, 154, 92, 212, pal["accent"]),
    ]
    p_svg = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}"/>'
        for x, y, w, h, col in steps
    )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {p_svg}
      <!-- Rising comeback dashed arc -->
      <path d="M 118 332 Q 348 212 586 84" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="8 7"/>
      <!-- Radiant Career Grand Slam trophy crowning top pedestal -->
      <g transform="translate(586, 114)">
        {halo(0, -14, 76, pal["accent"], 0.5, 0.2)}
        <path d="M -32 -32 L 32 -32 L 22 14 Q 0 26 -22 14 Z" fill="{pal["cream"]}"/>
        <path d="M -32 -22 Q -52 -22 -48 -4 Q -44 10 -24 6" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <path d="M 32 -22 Q 52 -22 48 -4 Q 44 10 24 6" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <rect x="-8" y="18" width="16" height="16" fill="{pal["cream"]}"/>
        <rect x="-24" y="34" width="48" height="8" rx="3" fill="{pal["cream"]}"/>
        {star4(0, -56, 15, pal["cream"])}
      </g>
      <!-- Two supportive standing silhouettes on left -->
      {figure(116, 266, pal["cream"], 0.44)}
      {figure(201, 216, pal["accent"], 0.36)}
    ''')


def _s174_06(pal: dict) -> str:
    """Agassi's school in Las Vegas built atop tennis court lines."""
    return wrap_svg(f'''
      {floor_band(pal, 362)}
      <!-- Subtle tennis court lines beneath walkway -->
      <polygon points="108,362 692,362 742,418 58,418" fill="{pal["shadow"]}" opacity="0.7"/>
      <line x1="400" y1="362" x2="400" y2="418" stroke="{pal["accent"]}" stroke-width="3" opacity="0.65"/>
      <!-- Warm schoolhouse building -->
      <g transform="translate(400, 218)">
        {halo(0, -34, 152, pal["accent"], 0.32, 0.1)}
        <polygon points="-216,-24 0,-138 216,-24" fill="{pal["accent"]}"/>
        <rect x="-184" y="-24" width="368" height="168" rx="6" fill="{pal["cream"]}"/>
        <!-- Glowing arched school doorway -->
        <path d="M -42 144 L -42 68 A 42 42 0 0 1 42 68 L 42 144 Z" fill="{pal["shadow"]}"/>
        <circle cx="0" cy="-64" r="22" fill="{pal["cream"]}"/>
        <!-- Bright warm classroom windows -->
        <rect x="-148" y="12" width="66" height="58" rx="6" fill="{pal["accent"]}"/>
        <rect x="82" y="12" width="66" height="58" rx="6" fill="{pal["accent"]}"/>
        <rect x="-148" y="88" width="66" height="34" rx="4" fill="{pal["soft"]}"/>
        <rect x="82" y="88" width="66" height="34" rx="4" fill="{pal["soft"]}"/>
      </g>
      <!-- Three joyful child silhouettes walking in -->
      {figure(326, 316, pal["accent"], 0.28)}
      {figure(400, 306, pal["cream"], 0.32)}
      {figure(474, 316, pal["accent"], 0.28)}
      {star4(400, 52, 16, pal["cream"])}
    ''')


def _s174_07(pal: dict) -> str:
    """Brad Gilbert coaching: flashy missed shots vs surgical corner targeting."""
    return wrap_svg(f'''
      {split_divider(pal, 400, True, 44, 412)}
      <!-- LEFT: Flashy wild out-of-bounds arcs -->
      <g transform="translate(200, 225)">
        <rect x="-102" y="-132" width="204" height="264" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-102" y1="0" x2="102" y2="0" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M -22 104 Q -138 -36 128 -114" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="8 6"/>
        <path d="M 38 108 Q 134 -28 -126 -96" fill="none" stroke="{pal["soft"]}" stroke-width="4" stroke-dasharray="8 6"/>
        <circle cx="128" cy="-114" r="9" fill="{pal["muted"]}"/>
        <circle cx="-126" cy="-96" r="9" fill="{pal["soft"]}"/>
      </g>
      <!-- RIGHT: Calm tactical court targeting open corners -->
      <g transform="translate(600, 225)">
        {halo(0, -64, 96, pal["accent"], 0.32, 0.1)}
        <rect x="-102" y="-132" width="204" height="264" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <line x1="-102" y1="0" x2="102" y2="0" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Target rings in opponent open corners -->
        <circle cx="-68" cy="-96" r="24" fill="{pal["accent"]}" opacity="0.28" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="-68" cy="-96" r="8" fill="{pal["accent"]}"/>
        <circle cx="68" cy="-96" r="24" fill="{pal["accent"]}" opacity="0.28" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="68" cy="-96" r="8" fill="{pal["accent"]}"/>
        <!-- Clean precise trajectory lines -->
        <line x1="0" y1="96" x2="-68" y2="-96" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="0" y1="96" x2="68" y2="-96" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="7 7"/>
        <circle cx="0" cy="96" r="12" fill="{pal["cream"]}"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 18: Radical Candor (Kim Scott) — 9 scenes
# ---------------------------------------------------------------------------

def _s18_01(pal: dict) -> str:
    """2x2 Radical Candor quadrant: top-right glows where Care + Challenge meet."""
    return wrap_svg(f'''
      <!-- Clean 2x2 matrix frame -->
      <rect x="176" y="72" width="448" height="316" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Highlighted top-right Radical Candor quadrant -->
      <rect x="404" y="76" width="216" height="150" rx="12" fill="{pal["accent"]}" opacity="0.26" stroke="{pal["accent"]}" stroke-width="4"/>
      {halo(512, 151, 86, pal["accent"], 0.42, 0.14)}
      <!-- Quadrant divider axes -->
      <line x1="400" y1="72" x2="400" y2="388" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="176" y1="230" x2="624" y2="230" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Vertical axis emblem: Care (Heart at top) -->
      <path d="M 400 58 C 382 44 382 28 392 27 C 397 26 399 30 400 32 C 401 30 403 26 408 27 C 418 28 418 44 400 58 Z" fill="{pal["accent"]}"/>
      <!-- Horizontal axis emblem: Challenge (Arrow at right) -->
      <line x1="636" y1="230" x2="682" y2="230" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="694,230 672,216 672,244" fill="{pal["accent"]}"/>
      <!-- Top-right glowing pair meeting directly -->
      <circle cx="476" cy="151" r="22" fill="{pal["cream"]}"/>
      <circle cx="548" cy="151" r="22" fill="{pal["accent"]}"/>
      {star4(512, 114, 13, pal["cream"])}
      <!-- Dim other three quadrants -->
      <circle cx="288" cy="151" r="18" fill="{pal["muted"]}" opacity="0.45"/>
      <circle cx="288" cy="309" r="18" fill="{pal["muted"]}" opacity="0.32"/>
      <circle cx="512" cy="309" r="18" fill="{pal["muted"]}" opacity="0.45"/>
    ''')


def _s18_02(pal: dict) -> str:
    """Ruinous empathy: muffled soft bubble hiding plunging curve until sudden exit."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: Oversized soft muffling bubble around dim declining graph -->
      <g transform="translate(268, 224)">
        <circle cx="0" cy="0" r="126" fill="{pal["cream"]}" opacity="0.14" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="10 8"/>
        <circle cx="0" cy="0" r="88" fill="{pal["shadow"]}" opacity="0.7"/>
        <!-- Muffled plunging curve hidden inside -->
        <polyline points="-72,-28 -18,-8 36,36 86,56" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <line x1="-18" y1="-34" x2="26" y2="-34" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.45"/>
        <line x1="-26" y1="0" x2="18" y2="0" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.35"/>
      </g>
      <!-- Plunging arrow out of bubble -->
      <line x1="398" y1="252" x2="496" y2="296" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 7"/>
      <!-- RIGHT: Sudden shocking open exit doorway -->
      <g transform="translate(612, 246)">
        <rect x="-78" y="-128" width="156" height="258" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <polygon points="-78,-128 32,-104 32,106 -78,130" fill="{pal["accent"]}" opacity="0.82"/>
        <circle cx="14" cy="0" r="7" fill="{pal["shadow"]}"/>
      </g>
      <!-- Surprised silhouette stepping away -->
      {figure(504, 246, pal["cream"], 0.62)}
    ''')


def _s18_03(pal: dict) -> str:
    """Two traps: obnoxious aggression spotlight vs manipulative backstab coffee chat."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True, 44, 412)}
      <!-- LEFT: Harsh megaphone/spotlight piercing junior's bar chart -->
      <g transform="translate(200, 212)">
        <polygon points="-132,-78 -36,-116 -36,-40" fill="{pal["accent"]}"/>
        <polygon points="-36,-112 128,-46 128,42 -36,-44" fill="{pal["accent"]}" opacity="0.18"/>
        <!-- Broken sagging bar chart -->
        <rect x="12" y="18" width="26" height="86" rx="4" fill="{pal["muted"]}"/>
        <rect x="52" y="54" width="26" height="50" rx="4" fill="{pal["soft"]}"/>
        <rect x="92" y="84" width="26" height="20" rx="4" fill="{pal["muted"]}"/>
        <!-- Shrinking sharp bolts -->
        <polygon points="18,-28 52,-12 36,2 72,22 24,8 38,-6" fill="{pal["cream"]}" opacity="0.78"/>
      </g>
      <!-- RIGHT: Two-faced smile in front & dark whisper cloud by coffee machine -->
      <g transform="translate(600, 218)">
        <!-- Smiling polite front mask -->
        <circle cx="-68" cy="-38" r="46" fill="{pal["cream"]}"/>
        <circle cx="-82" cy="-48" r="5" fill="{pal["shadow"]}"/>
        <circle cx="-54" cy="-48" r="5" fill="{pal["shadow"]}"/>
        <path d="M -84 -24 Q -68 -8 -52 -24" fill="none" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Dark coffee machine behind -->
        <rect x="28" y="-12" width="76" height="106" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="44" y="6" width="44" height="24" rx="4" fill="{pal["muted"]}"/>
        <!-- Dark whisper dagger bubble floating above coffee machine -->
        <path d="M 16 -84 Q 58 -126 112 -86 Q 134 -64 96 -42 L 74 -24 L 66 -44 Q 24 -44 16 -84 Z" fill="{pal["muted"]}" opacity="0.88"/>
        <line x1="42" y1="-74" x2="94" y2="-74" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
    ''')


def _s18_04(pal: dict) -> str:
    """Ask for feedback first: open listening arc + calm pause hourglass."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Manager on left leaning open -->
      {figure(188, 158, pal["cream"], 0.85)}
      <!-- Calm hourglass holding silent space in center -->
      <g transform="translate(400, 148)">
        {halo(0, 0, 62, pal["accent"], 0.35, 0.14)}
        <polygon points="-28,-38 28,-38 6,0 -6,0" fill="{pal["accent"]}"/>
        <polygon points="-6,0 6,0 28,38 -28,38" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="-34" y="-44" width="68" height="8" rx="3" fill="{pal["cream"]}"/>
        <rect x="-34" y="36" width="68" height="8" rx="3" fill="{pal["cream"]}"/>
      </g>
      <!-- Open welcoming receiving arc reaching from right teammate back to manager -->
      <path d="M 552 178 Q 400 282 248 182" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="236,174 264,172 252,196" fill="{pal["accent"]}"/>
      <!-- Teammate on right speaking freely -->
      {figure(612, 158, pal["accent"], 0.85)}
      <circle cx="536" cy="116" r="14" fill="{pal["accent"]}"/>
      {star4(536, 116, 8, pal["cream"])}
    ''')


def _s18_05(pal: dict) -> str:
    """Immediate, brief, in private: stepping aside from video call for 3-minute chat."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: just-finished video call screen fading in background -->
      <g transform="translate(174, 198)" opacity="0.48">
        <rect x="-106" y="-86" width="212" height="142" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-46" cy="-16" r="22" fill="{pal["muted"]}"/>
        <circle cx="46" cy="-16" r="22" fill="{pal["muted"]}"/>
        <rect x="-38" y="56" width="76" height="12" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Frosted privacy partition dividing room -->
      <rect x="332" y="64" width="14" height="308" rx="7" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Right: Focused intimate private exchange with compact stopwatch arc -->
      {halo(558, 224, 128, pal["accent"], 0.36, 0.12)}
      {figure(476, 186, pal["cream"], 0.78)}
      {figure(640, 186, pal["accent"], 0.78)}
      <!-- Minimalist 3-minute stopwatch above them -->
      <g transform="translate(558, 108)">
        <circle cx="0" cy="0" r="36" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M 0 0 L 0 -30 A 30 30 0 0 1 26 -14 Z" fill="{pal["accent"]}"/>
        <rect x="-10" y="-44" width="20" height="8" rx="3" fill="{pal["cream"]}"/>
      </g>
      <path d="M 520 202 Q 558 178 596 202" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s18_06(pal: dict) -> str:
    """Critique the behavior (specific slide error), not the person's identity."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True, 44, 412)}
      <!-- LEFT: Dartboard targeting human identity silhouette -->
      <g transform="translate(200, 224)">
        <circle cx="0" cy="0" r="106" fill="none" stroke="{pal["muted"]}" stroke-width="5" opacity="0.55"/>
        <circle cx="0" cy="0" r="74" fill="none" stroke="{pal["muted"]}" stroke-width="5" opacity="0.72"/>
        {figure(0, -34, pal["muted"], 0.74)}
        <line x1="-88" y1="-64" x2="-16" y2="-12" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="-8,-6 -34,-12 -22,-32" fill="{pal["accent"]}"/>
      </g>
      <!-- RIGHT: Magnifying glass zooming cleanly onto a single slide box -->
      <g transform="translate(600, 224)">
        <rect x="-108" y="-82" width="216" height="156" rx="12" fill="{pal["cream"]}"/>
        <rect x="-82" y="-56" width="112" height="14" rx="4" fill="{pal["shadow"]}" opacity="0.4"/>
        <rect x="-82" y="-22" width="84" height="58" rx="6" fill="{pal["soft"]}" opacity="0.6"/>
        <!-- Highlighted fixable chart bar cell -->
        <rect x="22" y="-22" width="60" height="58" rx="6" fill="{pal["accent"]}"/>
        <!-- Clean magnifying glass over exact target -->
        <circle cx="52" cy="8" r="56" fill="none" stroke="{pal["accent"]}" stroke-width="10"/>
        <line x1="92" y1="48" x2="138" y2="96" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
        {checkmark(52, 8, 16, pal["cream"], pal["accent"])}
      </g>
    ''')


def _s18_07(pal: dict) -> str:
    """Rockstar & Superstar: deep steady pillar & steep soaring rocket stairs."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Shared team baseline platform -->
      <rect x="96" y="346" width="608" height="26" rx="6" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- LEFT: Rockstar — steady glowing foundational pillar radiating rings -->
      <g transform="translate(248, 246)">
        {halo(0, -14, 96, pal["accent"], 0.36, 0.14)}
        <rect x="-56" y="-42" width="112" height="142" rx="12" fill="{pal["cream"]}"/>
        <rect x="-36" y="-12" width="72" height="14" rx="5" fill="{pal["accent"]}"/>
        <rect x="-36" y="18" width="72" height="14" rx="5" fill="{pal["accent"]}"/>
        <rect x="-36" y="48" width="72" height="14" rx="5" fill="{pal["accent"]}"/>
        <circle cx="0" cy="-78" r="24" fill="{pal["accent"]}"/>
        {star4(0, -78, 12, pal["cream"])}
      </g>
      <!-- RIGHT: Superstar — steep rising staircase ascending to high star -->
      <g transform="translate(468, 346)">
        <rect x="0" y="-46" width="52" height="46" rx="4" fill="{pal["soft"]}"/>
        <rect x="52" y="-98" width="52" height="98" rx="4" fill="{pal["cream"]}"/>
        <rect x="104" y="-158" width="52" height="158" rx="4" fill="{pal["accent"]}"/>
        <path d="M 12 -64 Q 88 -134 148 -216" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 7"/>
        <polygon points="154,-228 130,-212 158,-196" fill="{pal["accent"]}"/>
        {star4(130, -248, 24, pal["cream"])}
      </g>
    ''')


def _s18_08(pal: dict) -> str:
    """Four-stage flow: Listen -> Clarify -> Debate -> Decide."""
    xs = [126, 308, 492, 674]
    conn = "".join(
        f'<line x1="{xs[i] + 58}" y1="225" x2="{xs[i + 1] - 58}" y2="225" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>'
        for i in range(3)
    )
    return wrap_svg(f'''
      {conn}
      <!-- 1. Listen (ear arc + quiet voice wave) -->
      <g transform="translate(126, 225)">
        <circle cx="0" cy="0" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -8 -22 A 22 22 0 1 1 -12 22 C -12 12 4 10 4 0" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <!-- 2. Clarify (lens framing sharp diamond) -->
      <g transform="translate(308, 225)">
        <circle cx="0" cy="0" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="-6" cy="-6" r="22" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="10" y1="10" x2="26" y2="26" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      </g>
      <!-- 3. Debate (overlapping balanced dialogue circles) -->
      <g transform="translate(492, 225)">
        <circle cx="0" cy="0" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="-14" cy="-6" r="20" fill="{pal["cream"]}" opacity="0.82"/>
        <circle cx="14" cy="6" r="20" fill="{pal["accent"]}" opacity="0.88"/>
      </g>
      <!-- 4. Decide (glowing forward directional arrow) -->
      <g transform="translate(674, 225)">
        {halo(0, 0, 74, pal["accent"], 0.48, 0.2)}
        <circle cx="0" cy="0" r="56" fill="{pal["accent"]}"/>
        <line x1="-22" y1="0" x2="18" y2="0" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <polygon points="30,0 8,-18 8,18" fill="{pal["cream"]}"/>
      </g>
      {star4(674, 134, 14, pal["cream"])}
    ''')


def _s18_09(pal: dict) -> str:
    """1-on-1 belongs to the employee: status checklist pushed aside, open agenda centered."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Round table top -->
      <rect x="136" y="264" width="528" height="22" rx="10" fill="{pal["cream"]}" opacity="0.9"/>
      <rect x="206" y="286" width="18" height="86" fill="{pal["shadow"]}"/>
      <rect x="576" y="286" width="18" height="86" fill="{pal["shadow"]}"/>
      <!-- Pushed-aside muted task clipboard far left -->
      <g transform="translate(178, 224) rotate(-14)" opacity="0.45">
        <rect x="-36" y="-44" width="72" height="88" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-20" y1="-16" x2="20" y2="-16" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="-20" y1="4" x2="20" y2="4" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="-20" y1="24" x2="12" y2="24" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- Two figures sitting across table -->
      {figure(236, 136, pal["soft"], 0.78)}
      {figure(564, 136, pal["cream"], 0.78)}
      <!-- Radiant open collaborator agenda sheet elevated right in the center -->
      <g transform="translate(400, 178)">
        {halo(0, 0, 88, pal["accent"], 0.48, 0.18)}
        <rect x="-66" y="-82" width="132" height="158" rx="12" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <rect x="-42" y="-54" width="84" height="12" rx="4" fill="{pal["accent"]}"/>
        <line x1="-42" y1="-18" x2="42" y2="-18" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-42" y1="8" x2="34" y2="8" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-42" y1="34" x2="42" y2="34" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
        {star4(0, -104, 15, pal["accent"])}
      </g>
    ''')


SCENES_BY_BOOK: dict[int, list] = {
    125: [_s125_01, _s125_02, _s125_03, _s125_04, _s125_05, _s125_06, _s125_07],
    134: [_s134_01, _s134_02, _s134_03, _s134_04, _s134_05, _s134_06, _s134_07],
    144: [_s144_01, _s144_02, _s144_03, _s144_04, _s144_05, _s144_06, _s144_07],
    154: [_s154_01, _s154_02, _s154_03, _s154_04, _s154_05, _s154_06, _s154_07],
    165: [_s165_01, _s165_02, _s165_03, _s165_04, _s165_05, _s165_06, _s165_07],
    174: [_s174_01, _s174_02, _s174_03, _s174_04, _s174_05, _s174_06, _s174_07],
    18: [
        _s18_01, _s18_02, _s18_03, _s18_04, _s18_05,
        _s18_06, _s18_07, _s18_08, _s18_09,
    ],
}
