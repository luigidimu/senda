import math
import queue
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from PIL import Image

SENDA_DIR = Path(r"C:\claude\senda")
OUT_DIR = SENDA_DIR / "storie" / "04-abitudini"
SCRATCH_DIR = Path(r"C:\Users\Utente\.gemini\antigravity\brain\3530aac3-3ca6-49ac-ba46-f73854084705\scratch")
EDGE_EXE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

# Abitudini palette harmonised with Senda dark UI
BG_DARK = "#142F2B"
BG_MID = "#1F4E46"
SHADOW = "#0E1D1B"
SAGE = "#4C8277"
CREAM = "#F5F2EB"
AMBER = "#E09F3E"


def svg_01_bike() -> str:
    """Dave Brailsford / British Cycling: road racing bike with 3 golden +1% detail halos & rising arc."""
    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Ground & horizon -->
      <line x1="0" y1="364" x2="800" y2="364" stroke="{CREAM}" stroke-width="1.5" opacity="0.18"/>
      <rect x="0" y="364" width="800" height="86" fill="{SHADOW}" opacity="0.45"/>

      <!-- Rising exponential +1% compounding curve -->
      <path d="M 118 332 Q 430 318 656 112" fill="none" stroke="{AMBER}" stroke-width="2.8" stroke-dasharray="6 9" opacity="0.72"/>
      <!-- Medal sun at peak -->
      <circle cx="662" cy="108" r="46" fill="{AMBER}" opacity="0.16"/>
      <circle cx="662" cy="108" r="30" fill="{AMBER}"/>
      <circle cx="662" cy="108" r="18" fill="none" stroke="{BG_DARK}" stroke-width="2.2" opacity="0.45"/>
      <path d="M 650 134 L 642 164 L 662 154 L 682 164 L 674 134" fill="{CREAM}" opacity="0.88"/>

      <!-- Sleek road racing bicycle -->
      <g transform="translate(150, 96)">
        <!-- Rear & front wheels -->
        <circle cx="118" cy="206" r="62" fill="none" stroke="{CREAM}" stroke-width="6"/>
        <circle cx="118" cy="206" r="50" fill="none" stroke="{SAGE}" stroke-width="1.5" opacity="0.55"/>
        <circle cx="118" cy="206" r="8" fill="{AMBER}"/>
        <!-- Spokes -->
        {"".join(f'<line x1="118" y1="206" x2="{118 + 56 * math.cos(math.radians(a)):.1f}" y2="{206 + 56 * math.sin(math.radians(a)):.1f}" stroke="{CREAM}" stroke-width="1" opacity="0.28"/>' for a in range(0, 360, 45))}

        <circle cx="332" cy="206" r="62" fill="none" stroke="{CREAM}" stroke-width="6"/>
        <circle cx="332" cy="206" r="50" fill="none" stroke="{SAGE}" stroke-width="1.5" opacity="0.55"/>
        <circle cx="332" cy="206" r="8" fill="{AMBER}"/>
        {"".join(f'<line x1="332" y1="206" x2="{332 + 56 * math.cos(math.radians(a)):.1f}" y2="{206 + 56 * math.sin(math.radians(a)):.1f}" stroke="{CREAM}" stroke-width="1" opacity="0.28"/>' for a in range(0, 360, 45))}

        <!-- Frame geometry -->
        <polyline points="118,206 206,206 286,120 172,120 118,206" fill="none" stroke="{CREAM}" stroke-width="7" stroke-linejoin="round"/>
        <line x1="206" y1="206" x2="172" y2="120" stroke="{CREAM}" stroke-width="7"/>
        <line x1="286" y1="120" x2="332" y2="206" stroke="{CREAM}" stroke-width="7"/>
        <!-- Crankset -->
        <circle cx="206" cy="206" r="19" fill="{SHADOW}" stroke="{AMBER}" stroke-width="4"/>
        <!-- Seat & drop handlebars -->
        <line x1="172" y1="120" x2="160" y2="86" stroke="{CREAM}" stroke-width="5"/>
        <path d="M 134 86 L 184 86" stroke="{AMBER}" stroke-width="9" stroke-linecap="round"/>
        <path d="M 286 120 L 278 86 L 314 86 Q 338 86 338 108 Q 338 124 316 126" fill="none" stroke="{AMBER}" stroke-width="7" stroke-linecap="round"/>

        <!-- 3 subtle golden +1% detail halos -->
        <circle cx="160" cy="84" r="30" fill="none" stroke="{AMBER}" stroke-width="2" stroke-dasharray="4 5" opacity="0.88"/>
        <circle cx="316" cy="96" r="30" fill="none" stroke="{AMBER}" stroke-width="2" stroke-dasharray="4 5" opacity="0.88"/>
        <circle cx="332" cy="206" r="78" fill="none" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="5 6" opacity="0.65"/>

        <!-- Speed trails -->
        <line x1="-70" y1="176" x2="32" y2="176" stroke="{CREAM}" stroke-width="2.5" opacity="0.28" stroke-linecap="round"/>
        <line x1="-38" y1="208" x2="26" y2="208" stroke="{AMBER}" stroke-width="2.5" opacity="0.52" stroke-linecap="round"/>
        <line x1="-58" y1="242" x2="38" y2="242" stroke="{CREAM}" stroke-width="2" opacity="0.2" stroke-linecap="round"/>
      </g>
    </svg>'''


def svg_02_systems() -> str:
    """Bill Walsh / 49ers systems: coach's tactical playbook board linked to interlocking system gears."""
    def gear(cx, cy, r_out, r_in, teeth, col):
        pts = []
        for i in range(teeth * 2):
            ang = math.radians(i * (180 / teeth))
            r = r_out if i % 2 == 0 else r_in
            pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="{r_in * 0.42:.1f}" fill="{BG_DARK}"/><circle cx="{cx}" cy="{cy}" r="{r_in * 0.16:.1f}" fill="{CREAM}"/>'

    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Subtle angled background field lines -->
      <rect x="0" y="366" width="800" height="84" fill="{SHADOW}" opacity="0.4"/>
      <line x1="0" y1="366" x2="800" y2="366" stroke="{CREAM}" stroke-width="1.4" opacity="0.16"/>

      <!-- Tactical Playbook Board (left) -->
      <g transform="translate(88, 72)">
        <rect x="0" y="0" width="330" height="260" rx="14" fill="{SHADOW}" stroke="{CREAM}" stroke-width="3" opacity="0.95"/>
        <!-- Clipboard clip -->
        <rect x="115" y="-14" width="100" height="26" rx="6" fill="{AMBER}"/>
        <!-- Yard lines -->
        <line x1="28" y1="68" x2="302" y2="68" stroke="{SAGE}" stroke-width="1.5" opacity="0.45"/>
        <line x1="28" y1="130" x2="302" y2="130" stroke="{SAGE}" stroke-width="1.5" opacity="0.45"/>
        <line x1="28" y1="192" x2="302" y2="192" stroke="{SAGE}" stroke-width="1.5" opacity="0.45"/>
        <!-- Play routes (X / O + curved arrows) -->
        <circle cx="88" cy="192" r="11" fill="none" stroke="{CREAM}" stroke-width="3"/>
        <circle cx="152" cy="192" r="11" fill="{AMBER}"/>
        <circle cx="222" cy="192" r="11" fill="none" stroke="{CREAM}" stroke-width="3"/>
        <path d="M 88 180 L 88 104 L 138 66" fill="none" stroke="{CREAM}" stroke-width="3.2" stroke-linecap="round"/>
        <path d="M 152 180 Q 152 118 228 96" fill="none" stroke="{AMBER}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="240,92 216,86 224,110" fill="{AMBER}"/>
        <path d="M 222 180 L 266 138" fill="none" stroke="{CREAM}" stroke-width="2.5" stroke-dasharray="5 5"/>
        <!-- X markers -->
        <g stroke="{SAGE}" stroke-width="3.5" stroke-linecap="round">
          <line x1="78" y1="112" x2="94" y2="128"/><line x1="94" y1="112" x2="78" y2="128"/>
          <line x1="184" y1="74" x2="200" y2="90"/><line x1="200" y1="74" x2="184" y2="90"/>
          <line x1="258" y1="112" x2="274" y2="128"/><line x1="274" y1="112" x2="258" y2="128"/>
        </g>
      </g>

      <!-- Connecting flow thread from board to gears -->
      <path d="M 418 202 L 490 202" stroke="{AMBER}" stroke-width="3" stroke-dasharray="6 6" opacity="0.78"/>
      <circle cx="454" cy="202" r="6" fill="{AMBER}"/>

      <!-- Interlocking System Gears (right) -->
      {gear(568, 178, 72, 57, 10, CREAM)}
      {gear(676, 258, 56, 44, 8, AMBER)}
      {gear(548, 294, 42, 33, 6, SAGE)}
    </svg>'''


def svg_03_identity() -> str:
    """Identity: 'sto cercando di smettere' (smoke/cigarette) vs 'non fumo' (calm upright figure & pillar)."""
    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Subtle split background -->
      <rect x="0" y="0" width="400" height="450" fill="{SHADOW}" opacity="0.48"/>
      <line x1="400" y1="42" x2="400" y2="408" stroke="{CREAM}" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.28"/>

      <!-- LEFT: Cigarette & wavering tangled smoke curls -->
      <g transform="translate(86, 118)">
        <!-- Wavering tangled smoke -->
        <path d="M 206 176 Q 248 134 198 102 T 218 22" fill="none" stroke="{CREAM}" stroke-width="10" stroke-linecap="round" opacity="0.26"/>
        <path d="M 206 176 Q 178 128 224 88 T 186 12" fill="none" stroke="{SAGE}" stroke-width="6" stroke-linecap="round" opacity="0.4"/>
        <!-- Cigarette body angled -->
        <g transform="rotate(-14 132 192)">
          <rect x="36" y="182" width="136" height="24" rx="4" fill="{CREAM}" opacity="0.72"/>
          <rect x="36" y="182" width="48" height="24" rx="4" fill="{AMBER}" opacity="0.55"/>
          <rect x="172" y="182" width="16" height="24" fill="{SHADOW}"/>
          <rect x="188" y="182" width="6" height="24" fill="{AMBER}" opacity="0.9"/>
        </g>
        <!-- Subtle hesitant dashed ring around -->
        <circle cx="132" cy="196" r="102" fill="none" stroke="{CREAM}" stroke-width="1.6" stroke-dasharray="6 9" opacity="0.2"/>
      </g>

      <!-- RIGHT: Calm confident figure beside luminous golden identity pillar -->
      <g transform="translate(460, 0)">
        <!-- Warm radiant halo behind figure -->
        <circle cx="152" cy="212" r="126" fill="{AMBER}" opacity="0.13"/>
        <circle cx="152" cy="212" r="88" fill="none" stroke="{AMBER}" stroke-width="1.8" opacity="0.45"/>

        <!-- Solid unbroken golden pillar -->
        <rect x="218" y="96" width="24" height="268" rx="4" fill="{AMBER}"/>
        <rect x="206" y="352" width="48" height="14" rx="3" fill="{CREAM}"/>

        <!-- Minimalist confident upright figure -->
        <circle cx="136" cy="134" r="28" fill="{CREAM}"/>
        <path d="M 100 282 L 100 212 A 36 36 0 0 1 172 212 L 172 282 Z" fill="{CREAM}"/>
        <rect x="108" y="280" width="22" height="84" rx="6" fill="{CREAM}"/>
        <rect x="142" y="280" width="22" height="84" rx="6" fill="{CREAM}"/>

        <!-- Ground bar -->
        <line x1="56" y1="364" x2="278" y2="364" stroke="{CREAM}" stroke-width="2.5" opacity="0.55"/>
        <!-- Clear checkmark badge -->
        <circle cx="230" cy="84" r="20" fill="{CREAM}"/>
        <polyline points="220,84 227,92 241,76" fill="none" stroke="{BG_DARK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
    </svg>'''


def svg_04_guitar() -> str:
    """Guitar closed in closet (left) vs standing on living-room stand in spotlight (right)."""
    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Floor -->
      <rect x="0" y="370" width="800" height="80" fill="{SHADOW}" opacity="0.5"/>
      <line x1="0" y1="370" x2="800" y2="370" stroke="{CREAM}" stroke-width="1.5" opacity="0.18"/>

      <!-- LEFT: Dim closed closet door -->
      <rect x="0" y="0" width="380" height="370" fill="{SHADOW}" opacity="0.48"/>
      <g transform="translate(106, 76)">
        <rect x="0" y="0" width="168" height="294" fill="{BG_DARK}" stroke="{SAGE}" stroke-width="3" opacity="0.72"/>
        <line x1="84" y1="0" x2="84" y2="294" stroke="{SAGE}" stroke-width="2.5" opacity="0.65"/>
        <rect x="18" y="24" width="50" height="106" fill="none" stroke="{SAGE}" stroke-width="1.5" opacity="0.35"/>
        <rect x="100" y="24" width="50" height="106" fill="none" stroke="{SAGE}" stroke-width="1.5" opacity="0.35"/>
        <circle cx="68" cy="156" r="5" fill="{SAGE}"/>
        <circle cx="100" cy="156" r="5" fill="{SAGE}"/>
        <!-- Ghostly hidden guitar silhouette inside -->
        <circle cx="44" cy="240" r="22" fill="{CREAM}" opacity="0.06"/>
        <circle cx="44" cy="206" r="15" fill="{CREAM}" opacity="0.06"/>
        <rect x="41" y="138" width="6" height="62" fill="{CREAM}" opacity="0.06"/>
      </g>

      <!-- Divider -->
      <line x1="380" y1="42" x2="380" y2="370" stroke="{CREAM}" stroke-width="1.4" stroke-dasharray="5 7" opacity="0.22"/>

      <!-- RIGHT: Warm spotlight illuminating acoustic guitar on living-room stand -->
      <polygon points="590,0 648,0 744,370 436,370" fill="{AMBER}" opacity="0.14"/>
      <polygon points="604,0 634,0 698,370 482,370" fill="{CREAM}" opacity="0.06"/>
      <rect x="572" y="0" width="94" height="10" rx="5" fill="{AMBER}"/>

      <!-- Floor elliptical pool of light -->
      <ellipse cx="590" cy="370" rx="112" ry="18" fill="{AMBER}" opacity="0.22"/>

      <!-- Acoustic guitar upright on stand -->
      <g transform="translate(590, 210)">
        <!-- Stand legs -->
        <line x1="-22" y1="120" x2="-48" y2="162" stroke="{SAGE}" stroke-width="5" stroke-linecap="round"/>
        <line x1="22" y1="120" x2="48" y2="162" stroke="{SAGE}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-38" y1="146" x2="38" y2="146" stroke="{SAGE}" stroke-width="3.5"/>

        <!-- Body (lower & upper bout) -->
        <circle cx="0" cy="74" r="62" fill="{AMBER}"/>
        <circle cx="0" cy="8" r="46" fill="{AMBER}"/>
        <!-- Neck & headstock -->
        <rect x="-8" y="-118" width="16" height="128" fill="{CREAM}"/>
        <rect x="-14" y="-150" width="28" height="36" rx="4" fill="{SHADOW}" stroke="{CREAM}" stroke-width="2.5"/>
        <!-- Sound hole & bridge -->
        <circle cx="0" cy="18" r="19" fill="{SHADOW}" stroke="{CREAM}" stroke-width="2.5"/>
        <rect x="-24" y="82" width="48" height="10" rx="3" fill="{SHADOW}"/>
        <!-- Strings -->
        <line x1="-4" y1="-114" x2="-4" y2="84" stroke="{CREAM}" stroke-width="1" opacity="0.8"/>
        <line x1="0" y1="-114" x2="0" y2="84" stroke="{CREAM}" stroke-width="1" opacity="0.8"/>
        <line x1="4" y1="-114" x2="4" y2="84" stroke="{CREAM}" stroke-width="1" opacity="0.8"/>
      </g>

      <!-- Subtle floating music note waves -->
      <path d="M 678 196 Q 704 176 704 148" fill="none" stroke="{CREAM}" stroke-width="2" opacity="0.45"/>
      <circle cx="716" cy="142" r="6" fill="{AMBER}"/>
      <line x1="722" y1="142" x2="722" y2="112" stroke="{AMBER}" stroke-width="2.5"/>
    </svg>'''


def svg_05_moka() -> str:
    """Italian Moka coffee pot emitting warm steam ribbons flowing into golden calm breath rings."""
    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Warm morning tabletop -->
      <rect x="0" y="362" width="800" height="88" fill="{SHADOW}" opacity="0.52"/>
      <line x1="0" y1="362" x2="800" y2="362" stroke="{CREAM}" stroke-width="2" opacity="0.22"/>

      <!-- Left: Iconic octagonal Italian Moka pot -->
      <g transform="translate(148, 86)">
        <!-- Handle -->
        <path d="M 42 74 L -18 74 Q -38 74 -38 96 L -22 184 Q -20 198 -4 198 L 40 198"
              fill="none" stroke="{SHADOW}" stroke-width="18" stroke-linejoin="round"/>
        <path d="M 42 74 L -18 74 Q -38 74 -38 96 L -22 184 Q -20 198 -4 198 L 40 198"
              fill="none" stroke="{SAGE}" stroke-width="2" stroke-linejoin="round" opacity="0.45"/>
        <!-- Spout -->
        <polygon points="154,68 188,68 158,108" fill="{CREAM}"/>
        <!-- Upper chamber (flared facets) -->
        <polygon points="48,66 152,66 138,162 62,162" fill="{CREAM}"/>
        <polygon points="78,66 122,66 116,162 84,162" fill="#E3DDD0"/>
        <!-- Waist gasket band -->
        <rect x="54" y="160" width="92" height="16" rx="4" fill="{SHADOW}"/>
        <!-- Lower boiler base -->
        <polygon points="60,176 140,176 158,274 42,274" fill="{CREAM}"/>
        <polygon points="84,176 116,176 124,274 76,274" fill="#E3DDD0"/>
        <!-- Lid & amber knob -->
        <polygon points="42,66 158,66 100,26" fill="{CREAM}"/>
        <rect x="90" y="6" width="20" height="22" rx="5" fill="{AMBER}"/>
        <!-- Safety valve dot -->
        <circle cx="136" cy="216" r="6" fill="{AMBER}"/>
      </g>

      <!-- Warm steam ribbons flowing rightward from spout into calm breath rings -->
      <path d="M 338 156 C 402 152 406 206 472 214" fill="none" stroke="{CREAM}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>
      <path d="M 342 140 C 414 114 434 186 492 198" fill="none" stroke="{AMBER}" stroke-width="3" stroke-linecap="round" opacity="0.65"/>
      <path d="M 332 174 C 388 188 416 242 468 236" fill="none" stroke="{CREAM}" stroke-width="2.5" stroke-linecap="round" opacity="0.45"/>

      <!-- Right: Serene concentric breath-wave rings -->
      <g transform="translate(594, 212)">
        <circle cx="0" cy="0" r="126" fill="none" stroke="{SAGE}" stroke-width="1.8" stroke-dasharray="6 7" opacity="0.55"/>
        <circle cx="0" cy="0" r="96" fill="none" stroke="{CREAM}" stroke-width="2.6" opacity="0.52"/>
        <circle cx="0" cy="0" r="66" fill="{AMBER}" opacity="0.18" stroke="{AMBER}" stroke-width="3.2"/>
        <circle cx="0" cy="0" r="36" fill="{AMBER}"/>
        <circle cx="0" cy="0" r="12" fill="{CREAM}"/>
        <!-- Delicate cardinal balance marks -->
        <line x1="-142" y1="0" x2="-130" y2="0" stroke="{AMBER}" stroke-width="2.5"/>
        <line x1="130" y1="0" x2="142" y2="0" stroke="{AMBER}" stroke-width="2.5"/>
        <line x1="0" y1="-142" x2="0" y2="-130" stroke="{AMBER}" stroke-width="2.5"/>
        <line x1="0" y1="130" x2="0" y2="142" stroke="{AMBER}" stroke-width="2.5"/>
      </g>
    </svg>'''


def svg_06_fridge() -> str:
    """Anne Thorndike / hospital cafeteria: dim cans pushed back, bright water bottles at eye level."""
    dim_cans = []
    for col in range(5):
        x = 204 + col * 84
        dim_cans.append(f'<rect x="{x}" y="114" width="42" height="62" rx="6" fill="{SAGE}" opacity="0.28"/>')
        dim_cans.append(f'<rect x="{x + 8}" y="274" width="42" height="58" rx="6" fill="{SAGE}" opacity="0.24"/>')

    bottles = []
    for col in range(5):
        x = 206 + col * 84
        is_hi = col in (1, 2, 3)
        fill = CREAM if is_hi else SAGE
        cap = AMBER
        bottles.append(f'''
          <g transform="translate({x}, 182)">
            <rect x="8" y="0" width="24" height="10" rx="2" fill="{cap}"/>
            <path d="M 10 10 L 30 10 L 38 26 L 38 82 Q 38 90 30 90 L 10 90 Q 2 90 2 82 L 2 26 Z" fill="{fill}" opacity="{0.96 if is_hi else 0.72}"/>
            <rect x="4" y="42" width="32" height="18" fill="{AMBER if is_hi else BG_DARK}" opacity="0.88"/>
            <line x1="10" y1="30" x2="10" y2="78" stroke="{BG_DARK}" stroke-width="2" opacity="0.16"/>
          </g>
        ''')

    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Outer illuminated fridge frame -->
      <rect x="136" y="48" width="528" height="354" rx="20" fill="{SHADOW}" stroke="{CREAM}" stroke-width="3"/>
      <!-- Warm interior glow behind eye-level shelf -->
      <rect x="156" y="168" width="488" height="114" fill="{AMBER}" opacity="0.16"/>

      <!-- Dim shelves top & bottom -->
      <line x1="154" y1="176" x2="646" y2="176" stroke="{SAGE}" stroke-width="5"/>
      <line x1="154" y1="274" x2="646" y2="274" stroke="{AMBER}" stroke-width="6"/>
      <line x1="154" y1="334" x2="646" y2="334" stroke="{SAGE}" stroke-width="5"/>

      {"".join(dim_cans)}
      {"".join(bottles)}

      <!-- Subtle eye-level guide arrows on sides -->
      <polygon points="82,226 116,208 116,244" fill="{AMBER}"/>
      <polygon points="718,226 684,208 684,244" fill="{AMBER}"/>
      <line x1="146" y1="48" x2="654" y2="48" stroke="{AMBER}" stroke-width="3" opacity="0.6"/>
    </svg>'''


def svg_07_gym_5min() -> str:
    """5 minutes in the gym: crisp stopwatch with glowing 5-min wedge beside open doorway framing dumbbell."""
    ticks = "".join(
        f'<line x1="{248 + 94 * math.cos(math.radians(a)):.1f}" y1="{236 + 94 * math.sin(math.radians(a)):.1f}" '
        f'x2="{248 + 108 * math.cos(math.radians(a)):.1f}" y2="{236 + 108 * math.sin(math.radians(a)):.1f}" '
        f'stroke="{CREAM}" stroke-width="{3.2 if i % 3 == 0 else 1.5}" opacity="0.8"/>'
        for i, a in enumerate(range(0, 360, 30))
    )
    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Floor -->
      <rect x="0" y="370" width="800" height="80" fill="{SHADOW}" opacity="0.5"/>
      <line x1="0" y1="370" x2="800" y2="370" stroke="{CREAM}" stroke-width="1.5" opacity="0.18"/>

      <!-- Left: Bold editorial stopwatch showing 5-minute wedge -->
      <g>
        <rect x="230" y="88" width="36" height="22" rx="4" fill="{AMBER}"/>
        <rect x="241" y="106" width="14" height="14" fill="{CREAM}"/>
        <circle cx="248" cy="236" r="118" fill="{SHADOW}" stroke="{CREAM}" stroke-width="6"/>
        <!-- Golden 5-minute wedge (12 o'clock to 1 o'clock = 30 deg) -->
        <path d="M 248 236 L 248 140 A 96 96 0 0 1 296 153 Z" fill="{AMBER}"/>
        {ticks}
        <line x1="248" y1="236" x2="248" y2="146" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/>
        <line x1="248" y1="236" x2="290" y2="162" stroke="{AMBER}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="248" cy="236" r="11" fill="{CREAM}"/>
      </g>

      <!-- Right: Inviting open gym doorway with light beam & dumbbell -->
      <g transform="translate(468, 72)">
        <polygon points="34,298 186,298 258,348 -14,348" fill="{AMBER}" opacity="0.16"/>
        <rect x="20" y="0" width="180" height="298" rx="8" fill="{BG_MID}" stroke="{CREAM}" stroke-width="4"/>
        <!-- Open door panel -->
        <polygon points="20,0 78,24 78,274 20,298" fill="{SHADOW}" stroke="{SAGE}" stroke-width="2"/>
        <!-- Minimalist dumbbell inside bright doorway -->
        <g transform="translate(128, 250)">
          <rect x="-46" y="-6" width="92" height="12" rx="4" fill="{CREAM}"/>
          <rect x="-56" y="-26" width="16" height="52" rx="4" fill="{AMBER}"/>
          <rect x="-38" y="-18" width="10" height="36" rx="3" fill="{CREAM}"/>
          <rect x="40" y="-26" width="16" height="52" rx="4" fill="{AMBER}"/>
          <rect x="28" y="-18" width="10" height="36" rx="3" fill="{CREAM}"/>
        </g>
        <!-- Warm beacon above doorway -->
        <circle cx="110" cy="78" r="24" fill="{AMBER}" opacity="0.22"/>
        <circle cx="110" cy="78" r="10" fill="{AMBER}"/>
      </g>
    </svg>'''


def svg_08_never_miss_twice() -> str:
    """Never miss twice: 7-day horizontal strip with dashed skipped Day 2 bridged by golden thread."""
    nodes = []
    for i in range(7):
        x = 122 + i * 92
        y = 232
        if i == 1:
            # Skipped Tuesday: hollow dashed ring
            nodes.append(f'<circle cx="{x}" cy="{y}" r="28" fill="{SHADOW}" stroke="{CREAM}" stroke-width="3" stroke-dasharray="6 6" opacity="0.55"/>')
            nodes.append(f'<line x1="{x - 10}" y1="{y - 10}" x2="{x + 10}" y2="{y + 10}" stroke="{CREAM}" stroke-width="2.5" opacity="0.45"/>')
            nodes.append(f'<line x1="{x + 10}" y1="{y - 10}" x2="{x - 10}" y2="{y + 10}" stroke="{CREAM}" stroke-width="2.5" opacity="0.45"/>')
        else:
            col = AMBER if i == 2 else (CREAM if i == 0 else AMBER)
            glow = f'<circle cx="{x}" cy="{y}" r="42" fill="{AMBER}" opacity="0.2"/>' if i == 2 else ''
            nodes.append(glow)
            nodes.append(f'<circle cx="{x}" cy="{y}" r="28" fill="{col}"/>')
            nodes.append(f'<polyline points="{x - 10},{y + 1} {x - 3},{y + 9} {x + 12},{y - 8}" fill="none" stroke="{BG_DARK}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>')

    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Subtle horizontal baseline -->
      <line x1="76" y1="232" x2="724" y2="232" stroke="{SAGE}" stroke-width="3" opacity="0.45"/>

      <!-- Graceful golden bridge arc leaping over Day 2 directly to Day 3 -->
      <path d="M 122 198 Q 214 96 306 198" fill="none" stroke="{AMBER}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="312,204 294,196 306,184" fill="{AMBER}"/>

      <!-- Continuous golden momentum line from Day 3 to Day 7 -->
      <line x1="306" y1="232" x2="674" y2="232" stroke="{AMBER}" stroke-width="6"/>

      {"".join(nodes)}

      <!-- Subtle base week bar -->
      <rect x="92" y="314" width="616" height="6" rx="3" fill="{SHADOW}" opacity="0.7"/>
      <rect x="92" y="314" width="54" height="6" rx="3" fill="{CREAM}" opacity="0.6"/>
      <rect x="276" y="314" width="432" height="6" rx="3" fill="{AMBER}" opacity="0.85"/>
    </svg>'''


def svg_09_ice_cube() -> str:
    """Plateau of latent potential: solid ice cube crossing 0° threshold line into glowing water ripples."""
    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Tabletop horizon -->
      <rect x="0" y="336" width="800" height="114" fill="{SHADOW}" opacity="0.5"/>
      <line x1="0" y1="336" x2="800" y2="336" stroke="{CREAM}" stroke-width="2" opacity="0.24"/>

      <!-- Center golden threshold line (0 degrees) -->
      <line x1="400" y1="42" x2="400" y2="386" stroke="{AMBER}" stroke-width="3" stroke-dasharray="7 6"/>
      <!-- Minimalist thermometer on threshold -->
      <rect x="386" y="88" width="28" height="140" rx="14" fill="{SHADOW}" stroke="{CREAM}" stroke-width="3"/>
      <rect x="394" y="138" width="12" height="82" rx="6" fill="{AMBER}"/>
      <circle cx="400" cy="232" r="22" fill="{AMBER}" stroke="{CREAM}" stroke-width="3"/>

      <!-- LEFT: Frozen solid geometric ice cube -->
      <g transform="translate(152, 168)">
        <polygon points="84,0 168,42 84,84 0,42" fill="{CREAM}" opacity="0.92"/>
        <polygon points="0,42 84,84 84,168 0,126" fill="{SAGE}" opacity="0.72"/>
        <polygon points="168,42 84,84 84,168 168,126" fill="{CREAM}" opacity="0.55"/>
        <!-- Subtle inner highlight facet -->
        <polyline points="24,42 84,14 144,42" fill="none" stroke="{BG_DARK}" stroke-width="2" opacity="0.2"/>
        <!-- Small frost dots -->
        <circle cx="-24" cy="64" r="5" fill="{CREAM}" opacity="0.4"/>
        <circle cx="-8" cy="22" r="4" fill="{CREAM}" opacity="0.32"/>
      </g>

      <!-- RIGHT: Melting breakthrough into luminous expanding water ripples -->
      <g transform="translate(592, 336)">
        <ellipse cx="0" cy="0" rx="142" ry="26" fill="none" stroke="{AMBER}" stroke-width="2.5" opacity="0.48"/>
        <ellipse cx="0" cy="0" rx="104" ry="18" fill="none" stroke="{CREAM}" stroke-width="3" opacity="0.72"/>
        <ellipse cx="0" cy="0" rx="64" ry="12" fill="{AMBER}" opacity="0.88"/>
        <!-- Smaller softened ice gem melting into pool -->
        <polygon points="0,-104 42,-80 0,-56 -42,-80" fill="{CREAM}" opacity="0.9"/>
        <polygon points="-42,-80 0,-56 0,-18 -42,-42" fill="{SAGE}" opacity="0.78"/>
        <polygon points="42,-80 0,-56 0,-18 42,-42" fill="{CREAM}" opacity="0.6"/>
        <!-- Rising radiant breakthrough drop -->
        <circle cx="0" cy="-142" r="9" fill="{AMBER}"/>
        <circle cx="-54" cy="-118" r="5" fill="{CREAM}" opacity="0.7"/>
        <circle cx="58" cy="-112" r="6" fill="{AMBER}" opacity="0.75"/>
      </g>
    </svg>'''


def svg_10_cyclette() -> str:
    """Ronan Byrne: stationary exercise bike wired across the floor to a lit cinema play screen."""
    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Floor -->
      <rect x="0" y="366" width="800" height="84" fill="{SHADOW}" opacity="0.5"/>
      <line x1="0" y1="366" x2="800" y2="366" stroke="{CREAM}" stroke-width="1.5" opacity="0.18"/>

      <!-- Radiant glowing cable linking bike pedal sensor to screen -->
      <path d="M 272 308 Q 396 364 522 282" fill="none" stroke="{AMBER}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 272 308 Q 396 364 522 282" fill="none" stroke="{CREAM}" stroke-width="2" stroke-dasharray="8 10" stroke-linecap="round"/>

      <!-- Left: Geometric stationary exercise bike -->
      <g transform="translate(106, 98)">
        <!-- Base stabilizer -->
        <rect x="30" y="252" width="208" height="16" rx="8" fill="{SAGE}"/>
        <!-- Front flywheel -->
        <circle cx="204" cy="182" r="52" fill="{SHADOW}" stroke="{CREAM}" stroke-width="6"/>
        <circle cx="204" cy="182" r="34" fill="none" stroke="{AMBER}" stroke-width="3" stroke-dasharray="8 6"/>
        <circle cx="204" cy="182" r="10" fill="{AMBER}"/>
        <!-- Frame posts -->
        <line x1="78" y1="252" x2="122" y2="112" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>
        <line x1="122" y1="186" x2="204" y2="182" stroke="{CREAM}" stroke-width="9"/>
        <line x1="194" y1="252" x2="174" y2="86" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>
        <!-- Saddle & handlebar -->
        <line x1="94" y1="112" x2="146" y2="112" stroke="{AMBER}" stroke-width="12" stroke-linecap="round"/>
        <line x1="158" y1="86" x2="204" y2="86" stroke="{AMBER}" stroke-width="10" stroke-linecap="round"/>
        <!-- Glowing amber pedal crank -->
        <circle cx="144" cy="198" r="24" fill="{AMBER}"/>
        <circle cx="144" cy="198" r="8" fill="{BG_DARK}"/>
        <line x1="144" y1="198" x2="168" y2="218" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/>
      </g>

      <!-- Right: Lit cinema/TV screen with bold Play triangle -->
      <g transform="translate(468, 92)">
        <!-- Screen glow halo -->
        <rect x="-14" y="-14" width="278" height="196" rx="22" fill="{AMBER}" opacity="0.16"/>
        <!-- TV frame -->
        <rect x="0" y="0" width="250" height="168" rx="14" fill="{SHADOW}" stroke="{CREAM}" stroke-width="5"/>
        <!-- Inner glowing canvas -->
        <rect x="14" y="14" width="222" height="140" rx="8" fill="{BG_MID}"/>
        <!-- Play circle + triangle -->
        <circle cx="125" cy="84" r="44" fill="{AMBER}"/>
        <polygon points="113,62 152,84 113,106" fill="{CREAM}"/>
        <!-- TV Stand -->
        <line x1="125" y1="168" x2="125" y2="262" stroke="{CREAM}" stroke-width="8"/>
        <rect x="70" y="258" width="110" height="14" rx="6" fill="{CREAM}"/>
      </g>
    </svg>'''


def svg_11_paperclips() -> str:
    """Trent Dyrsmid: two glass jars, one golden paperclip arcing cleanly from left jar to right jar."""
    left_clips = [
        (36, 174, -22), (72, 184, 18), (52, 146, 36), (86, 152, -32),
        (32, 134, 12), (68, 122, -16), (48, 98, 42),
    ]
    right_clips = [
        (34, 178, 15), (72, 174, -18), (54, 148, -32), (88, 152, 26),
        (36, 128, 38), (74, 120, -14), (54, 96, 8), (82, 88, -28),
        (42, 68, -20),
    ]

    def clip_shape(cx, cy, rot, col):
        return f'<rect x="{cx - 12}" y="{cy - 5}" width="24" height="10" rx="5" fill="none" stroke="{col}" stroke-width="3.2" transform="rotate({rot} {cx} {cy})"/>'

    l_svg = "".join(clip_shape(x, y, r, CREAM) for x, y, r in left_clips)
    r_svg = "".join(clip_shape(x, y, r, AMBER) for x, y, r in right_clips)

    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Desk surface -->
      <rect x="0" y="366" width="800" height="84" fill="{SHADOW}" opacity="0.52"/>
      <line x1="0" y1="366" x2="800" y2="366" stroke="{CREAM}" stroke-width="2" opacity="0.24"/>

      <!-- Arcing golden trajectory between jars -->
      <path d="M 248 154 Q 400 32 552 154" fill="none" stroke="{AMBER}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.7"/>
      <!-- Mid-air golden flying paperclip -->
      <g transform="translate(400, 92) rotate(-12)">
        <circle cx="0" cy="0" r="32" fill="{AMBER}" opacity="0.18"/>
        <rect x="-24" y="-10" width="48" height="20" rx="10" fill="none" stroke="{AMBER}" stroke-width="5.5"/>
      </g>

      <!-- Left Jar (cream paperclips) -->
      <g transform="translate(178, 152)">
        <rect x="20" y="-14" width="80" height="18" rx="6" fill="none" stroke="{CREAM}" stroke-width="4" opacity="0.72"/>
        <rect x="0" y="4" width="120" height="210" rx="22" fill="{SHADOW}" fill-opacity="0.55" stroke="{CREAM}" stroke-width="4"/>
        {l_svg}
        <line x1="18" y1="28" x2="18" y2="188" stroke="{CREAM}" stroke-width="2.5" opacity="0.2" stroke-linecap="round"/>
      </g>

      <!-- Right Jar (accumulated golden paperclips + soft glow) -->
      <g transform="translate(502, 152)">
        <rect x="-12" y="-6" width="144" height="228" rx="28" fill="{AMBER}" opacity="0.12"/>
        <rect x="20" y="-14" width="80" height="18" rx="6" fill="none" stroke="{AMBER}" stroke-width="4" opacity="0.88"/>
        <rect x="0" y="4" width="120" height="210" rx="22" fill="{SHADOW}" fill-opacity="0.55" stroke="{AMBER}" stroke-width="4"/>
        {r_svg}
        <line x1="18" y1="28" x2="18" y2="188" stroke="{CREAM}" stroke-width="2.5" opacity="0.24" stroke-linecap="round"/>
      </g>
    </svg>'''


def svg_12_tennis() -> str:
    """Goldilocks Rule: angled minimalist tennis court with golden rally arc into sweet-spot zone."""
    return f'''
    <svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <!-- Angled perspective tennis court -->
      <polygon points="108,368 692,368 588,162 212,162" fill="{BG_MID}" stroke="{CREAM}" stroke-width="4"/>
      <!-- Service lines & center line -->
      <line x1="158" y1="268" x2="642" y2="268" stroke="{CREAM}" stroke-width="2" opacity="0.55"/>
      <line x1="400" y1="162" x2="400" y2="368" stroke="{CREAM}" stroke-width="2" opacity="0.55"/>
      <!-- Singles sidelines -->
      <line x1="176" y1="368" x2="256" y2="162" stroke="{CREAM}" stroke-width="2" opacity="0.55"/>
      <line x1="624" y1="368" x2="544" y2="162" stroke="{CREAM}" stroke-width="2" opacity="0.55"/>

      <!-- Glowing Goldilocks sweet-spot zone on right side -->
      <ellipse cx="524" cy="284" rx="58" ry="26" fill="{AMBER}" opacity="0.26" stroke="{AMBER}" stroke-width="2.5"/>
      <ellipse cx="524" cy="284" rx="28" ry="12" fill="{AMBER}" opacity="0.45"/>

      <!-- Central net rising vertically -->
      <line x1="138" y1="242" x2="662" y2="242" stroke="{CREAM}" stroke-width="5"/>
      <rect x="138" y="242" width="524" height="32" fill="{SHADOW}" opacity="0.42"/>
      {"".join(f'<line x1="{x}" y1="242" x2="{x}" y2="274" stroke="{CREAM}" stroke-width="1" opacity="0.28"/>' for x in range(158, 660, 26))}
      <rect x="132" y="236" width="10" height="46" fill="{CREAM}"/>
      <rect x="658" y="236" width="10" height="46" fill="{CREAM}"/>

      <!-- Graceful golden rally arc crossing the net to sweet spot -->
      <path d="M 228 318 Q 378 52 524 278" fill="none" stroke="{AMBER}" stroke-width="5" stroke-dasharray="10 8" stroke-linecap="round"/>
      <!-- Starting racket node -->
      <circle cx="228" cy="318" r="10" fill="{CREAM}" opacity="0.72"/>
      <!-- Tennis ball floating high at apex -->
      <g transform="translate(382, 162)">
        <circle cx="0" cy="0" r="32" fill="{AMBER}" opacity="0.22"/>
        <circle cx="0" cy="0" r="18" fill="{AMBER}"/>
        <path d="M -12 -12 Q 0 0 -12 12" fill="none" stroke="{CREAM}" stroke-width="2.5"/>
        <path d="M 12 -12 Q 0 0 12 12" fill="none" stroke="{CREAM}" stroke-width="2.5"/>
      </g>
      <!-- Landing spark -->
      <circle cx="524" cy="284" r="7" fill="{CREAM}"/>
    </svg>'''


SCENES = [
    ("atomic-habits-01.webp", svg_01_bike),
    ("atomic-habits-02.webp", svg_02_systems),
    ("atomic-habits-03.webp", svg_03_identity),
    ("atomic-habits-04.webp", svg_04_guitar),
    ("atomic-habits-05.webp", svg_05_moka),
    ("atomic-habits-06.webp", svg_06_fridge),
    ("atomic-habits-07.webp", svg_07_gym_5min),
    ("atomic-habits-08.webp", svg_08_never_miss_twice),
    ("atomic-habits-09.webp", svg_09_ice_cube),
    ("atomic-habits-10.webp", svg_10_cyclette),
    ("atomic-habits-11.webp", svg_11_paperclips),
    ("atomic-habits-12.webp", svg_12_tennis),
]


def build_html(svg_inner: str) -> str:
    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 800px;
    height: 450px;
    overflow: hidden;
    background: {BG_DARK};
  }}
  .canvas {{
    position: relative;
    width: 800px;
    height: 450px;
    background-color: {BG_DARK};
    background-image:
      radial-gradient(ellipse 72% 88% at 50% 38%, {BG_MID} 0%, {BG_DARK} 72%);
  }}
  .canvas svg.scene {{
    position: relative;
    z-index: 2;
    width: 800px;
    height: 450px;
    display: block;
  }}
  .grain {{
    position: absolute;
    inset: 0;
    width: 800px;
    height: 450px;
    pointer-events: none;
    opacity: 0.045;
    mix-blend-mode: overlay;
    z-index: 4;
  }}
  .frame {{
    position: absolute;
    inset: 14px;
    border: 1px solid {CREAM};
    border-radius: 10px;
    opacity: 0.12;
    pointer-events: none;
    z-index: 5;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="frame"></div>
    <svg class="grain" viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
      <filter id="n"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
      <rect width="800" height="450" filter="url(#n)"/>
    </svg>
    {svg_inner.replace('<svg ', '<svg class="scene" ', 1)}
  </div>
</body>
</html>'''


def render_one(name: str, fn, profile_pool: queue.Queue, html_dir: Path, png_dir: Path) -> str:
    tmp_html = html_dir / (name.replace(".webp", ".html"))
    tmp_png = png_dir / (name.replace(".webp", ".png"))
    out_webp = OUT_DIR / name

    tmp_html.write_text(build_html(fn()), encoding="utf-8")
    profile_dir = profile_pool.get()
    try:
        cmd = [
            str(EDGE_EXE),
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--no-first-run",
            "--no-default-browser-check",
            f"--user-data-dir={profile_dir}",
            "--window-size=800,450",
            "--force-device-scale-factor=2",
            "--virtual-time-budget=1000",
            f"--screenshot={tmp_png}",
            tmp_html.resolve().as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=45)
        with Image.open(tmp_png) as im:
            resized = im.convert("RGB").resize((800, 450), Image.Resampling.LANCZOS)
            resized.save(out_webp, format="WEBP", quality=86, method=6)
        kb = out_webp.stat().st_size / 1024
        return f"OK: {name} -> 800x450 ({kb:.1f} KB)"
    finally:
        profile_pool.put(profile_dir)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    html_dir = SCRATCH_DIR / "story_html"
    png_dir = SCRATCH_DIR / "story_png"
    html_dir.mkdir(parents=True, exist_ok=True)
    png_dir.mkdir(parents=True, exist_ok=True)

    pool: queue.Queue = queue.Queue()
    for i in range(4):
        p = SCRATCH_DIR / f"edge-story-prof-{i}"
        p.mkdir(parents=True, exist_ok=True)
        pool.put(p)

    t0 = time.time()
    results = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(render_one, name, fn, pool, html_dir, png_dir) for name, fn in SCENES]
        for fut in as_completed(futs):
            results.append(fut.result())

    for line in sorted(results):
        print(line)
    total_kb = sum((OUT_DIR / name).stat().st_size for name, _ in SCENES) / 1024
    print(f"Done: 12/12 story illustrations in {time.time() - t0:.1f}s (total {total_kb:.1f} KB).")


if __name__ == "__main__":
    main()
