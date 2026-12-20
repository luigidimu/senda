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
)


# ==============================================================================
# BOOK 80: Peak. La scienza della performance (10 scenes)
# ==============================================================================


def _s080_01(pal: dict) -> str:
    """Deliberate practice: two golfers, casual scatter vs targeted correction."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: casual golfer hitting unfocused shots -->
      <g opacity="0.62">
        {figure(124, 212, pal["muted"], 0.72)}
        <!-- Casual chat bubble -->
        <rect x="66" y="138" width="66" height="34" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="84" cy="155" r="3" fill="{pal["muted"]}"/>
        <circle cx="99" cy="155" r="3" fill="{pal["muted"]}"/>
        <circle cx="114" cy="155" r="3" fill="{pal["muted"]}"/>
        <!-- Club line -->
        <line x1="146" y1="278" x2="178" y2="362" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Scattered erratic arcs -->
        <path d="M 184 362 Q 218 148 314 252" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 6"/>
        <path d="M 184 362 Q 248 216 364 330" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 6"/>
        <path d="M 184 362 Q 202 88 268 188" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 6"/>
        <circle cx="314" cy="252" r="5" fill="{pal["muted"]}"/>
        <circle cx="364" cy="330" r="5" fill="{pal["muted"]}"/>
        <circle cx="268" cy="188" r="5" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: deliberate golfer with precision angle & target rings -->
      <g>
        {halo(666, 178, 74, pal["accent"], 0.45, 0.16)}
        <circle cx="666" cy="178" r="42" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.65"/>
        <circle cx="666" cy="178" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <circle cx="666" cy="178" r="9" fill="{pal["accent"]}"/>
        <!-- Flag pole -->
        <line x1="666" y1="178" x2="666" y2="368" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
        <!-- Golfer -->
        {figure(476, 212, pal["cream"], 0.72)}
        <!-- Angle protractor near wrist -->
        <path d="M 504 282 A 34 34 0 0 1 536 312" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <line x1="498" y1="278" x2="532" y2="362" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
        <!-- Crisp corrected trajectory -->
        <path d="M 538 362 Q 584 150 666 178" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="538" cy="362" r="5" fill="{pal["cream"]}"/>
        {star4(666, 126, 10, pal["accent"])}
      </g>
    ''')


def _s080_02(pal: dict) -> str:
    """Automaticity plateau: sharp initial rise followed by flat repeated loop."""
    loops = "".join(
        f'<circle cx="{x}" cy="212" r="26" fill="none" stroke="{pal["muted"]}" stroke-width="2.2" opacity="0.32" stroke-dasharray="5 5"/>'
        f'<circle cx="{x}" cy="186" r="4.5" fill="{pal["muted"]}" opacity="0.65"/>'
        for x in (292, 378, 464, 550, 636)
    )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Subtle chart axes -->
      <line x1="86" y1="84" x2="86" y2="366" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28"/>
      <line x1="86" y1="366" x2="720" y2="366" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28"/>
      <!-- Faint unfulfilled rising potential line -->
      <path d="M 244 212 Q 440 166 688 68" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 8" opacity="0.6"/>
      {halo(688, 68, 28, pal["accent"], 0.45, 0.16)}
      <circle cx="688" cy="68" r="7" fill="{pal["accent"]}"/>
      <!-- Actual curve: fast initial climb then flat plateau -->
      <path d="M 96 352 Q 142 222 244 212 L 692 212" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Steering wheel icon at beginning of plateau -->
      <g transform="translate(244, 212)">
        <circle cx="0" cy="0" r="22" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="5" fill="{pal["cream"]}"/>
        <line x1="-18" y1="-4" x2="18" y2="-4" stroke="{pal["cream"]}" stroke-width="3"/>
        <line x1="0" y1="0" x2="0" y2="20" stroke="{pal["cream"]}" stroke-width="3"/>
      </g>
      <!-- Repeating identical habit loops along plateau -->
      {loops}
      <!-- Muted figure walking on flat line -->
      {figure(694, 150, pal["muted"], 0.34, 0.72)}
      <!-- Subtle horizontal shade under plateau -->
      <rect x="244" y="218" width="448" height="148" fill="{pal["shadow"]}" opacity="0.22"/>
    ''')


def _s080_03(pal: dict) -> str:
    """Mental representations: structured chess pattern vs random scattered pieces."""
    def chess_grid(ox: float, oy: float, size: float, cell: float) -> str:
        squares = []
        for r in range(4):
            for c in range(4):
                col = pal["shadow"] if (r + c) % 2 == 0 else pal["bg_mid"]
                squares.append(
                    f'<rect x="{ox + c * cell:.1f}" y="{oy + r * cell:.1f}" width="{cell:.1f}" height="{cell:.1f}" fill="{col}" opacity="0.9"/>'
                )
        return (
            f'<rect x="{ox - 4}" y="{oy - 4}" width="{size + 8}" height="{size + 8}" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.8"/>'
            + "".join(squares)
        )

    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: structured master chessboard with glowing schema constellation -->
      <g>
        {halo(222, 206, 134, pal["accent"], 0.32, 0.1)}
        {chess_grid(110, 94, 224, 56)}
        <!-- Connected tactical pattern lines -->
        <polygon points="138,122 250,122 306,234 194,290 138,234" fill="{pal["accent"]}" fill-opacity="0.14" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <line x1="138" y1="122" x2="194" y2="290" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.6"/>
        <line x1="250" y1="122" x2="138" y2="234" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.6"/>
        <!-- Glowing chess nodes -->
        <circle cx="138" cy="122" r="14" fill="{pal["accent"]}"/>
        <circle cx="250" cy="122" r="14" fill="{pal["cream"]}"/>
        <circle cx="306" cy="234" r="14" fill="{pal["accent"]}"/>
        <circle cx="194" cy="290" r="14" fill="{pal["cream"]}"/>
        <circle cx="138" cy="234" r="14" fill="{pal["accent"]}"/>
        <!-- Tiny crown top-left piece -->
        <polygon points="128,126 131,115 138,120 145,115 148,126" fill="{pal["cream"]}"/>
      </g>
      <!-- RIGHT: random scattered pieces with disconnected dots -->
      <g opacity="0.72">
        {chess_grid(466, 94, 224, 56)}
        <circle cx="496" cy="182" r="12" fill="{pal["muted"]}"/>
        <circle cx="654" cy="134" r="12" fill="{pal["muted"]}"/>
        <circle cx="578" cy="286" r="12" fill="{pal["muted"]}"/>
        <circle cx="512" cy="264" r="12" fill="{pal["muted"]}"/>
        <circle cx="638" cy="222" r="12" fill="{pal["muted"]}"/>
        <line x1="540" y1="142" x2="562" y2="164" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.5"/>
        <line x1="562" y1="142" x2="540" y2="164" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.5"/>
        <line x1="600" y1="242" x2="622" y2="264" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.5"/>
        <line x1="622" y1="242" x2="600" y2="264" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.5"/>
      </g>
    ''')


def _s080_04(pal: dict) -> str:
    """10,000 hours misunderstood: drifting unfocused dots vs focused violin mastery."""
    dots = "".join(
        f'<circle cx="{124 + (i * 29) % 136}" cy="{142 + (i * 41) % 172}" r="4.5" fill="{pal["muted"]}" opacity="0.45"/>'
        for i in range(18)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: dim drifting hourglass of unfocused hours -->
      <g opacity="0.65">
        <polygon points="108,92 268,92 204,226 268,360 108,360 172,226" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <rect x="96" y="80" width="184" height="14" rx="5" fill="{pal["muted"]}"/>
        <rect x="96" y="358" width="184" height="14" rx="5" fill="{pal["muted"]}"/>
        {dots}
      </g>
      <!-- Contrast chevron -->
      <line x1="316" y1="226" x2="380" y2="226" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 7"/>
      <polygon points="396,226 372,210 372,242" fill="{pal["accent"]}"/>
      <!-- RIGHT: minimalist violin under converging focused beam -->
      <g transform="translate(556, 224)">
        {halo(0, -18, 128, pal["accent"], 0.42, 0.14)}
        <!-- Converging light cone from top -->
        <polygon points="-24,-192 24,-192 94,104 -94,104" fill="{pal["accent"]}" opacity="0.1"/>
        <!-- Violin body -->
        <path d="M 0 -64 C -42 -64 -56 -28 -36 0 C -58 24 -52 96 0 96 C 52 96 58 24 36 0 C 56 -28 42 -64 0 -64 Z"
              fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <!-- Neck & scroll -->
        <rect x="-8" y="-146" width="16" height="86" rx="4" fill="{pal["cream"]}"/>
        <circle cx="0" cy="-152" r="14" fill="{pal["cream"]}"/>
        <!-- Strings -->
        <line x1="-3" y1="-132" x2="-3" y2="72" stroke="{pal["shadow"]}" stroke-width="1.6"/>
        <line x1="3" y1="-132" x2="3" y2="72" stroke="{pal["shadow"]}" stroke-width="1.6"/>
        <!-- Bridge -->
        <rect x="-14" y="28" width="28" height="6" rx="2" fill="{pal["cream"]}"/>
        <!-- Bow crossing cleanly -->
        <line x1="-98" y1="62" x2="108" y2="-38" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        {star4(84, -84, 14, pal["cream"])}
        {star4(-88, -68, 10, pal["accent"])}
      </g>
    ''')


def _s080_05(pal: dict) -> str:
    """Absolute pitch: piano keyboard sending aligned harmonic rings."""
    white_keys = "".join(
        f'<rect x="{120 + i * 70}" y="274" width="64" height="114" rx="5" fill="{pal["cream"]}" opacity="0.92"/>'
        for i in range(8)
    )
    black_positions = [166, 236, 376, 446, 516]
    black_keys = "".join(
        f'<rect x="{x}" y="274" width="42" height="68" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>'
        for x in black_positions
    )
    nodes = [(188, 198, pal["cream"]), (328, 142, pal["accent"]), (468, 174, pal["cream"]), (608, 128, pal["accent"])]
    arcs = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="36" fill="none" stroke="{col}" stroke-width="2" opacity="0.45"/>'
        f'<circle cx="{cx}" cy="{cy}" r="18" fill="{col}" opacity="0.9"/>'
        f'<line x1="{cx}" y1="{cy + 18}" x2="{cx}" y2="274" stroke="{col}" stroke-width="2.5" stroke-dasharray="4 5" opacity="0.55"/>'
        for cx, cy, col in nodes
    )
    return wrap_svg(f'''
      {floor_band(pal, 388)}
      <!-- Top harmonic wave uniting all notes -->
      <path d="M 118 196 Q 224 102 328 142 T 538 148 T 682 118" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" opacity="0.8"/>
      {halo(328, 142, 64, pal["accent"], 0.35, 0.14)}
      {halo(608, 128, 56, pal["accent"], 0.35, 0.14)}
      {arcs}
      <!-- Highlighted key glow -->
      <rect x="330" y="274" width="64" height="114" rx="5" fill="{pal["accent"]}" opacity="0.42"/>
      <!-- Piano keyboard base -->
      <rect x="108" y="262" width="584" height="132" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {white_keys}
      {black_keys}
      {star4(398, 72, 13, pal["cream"])}
    ''')


def _s080_06(pal: dict) -> str:
    """Find a good coach: expert eye projecting a corrective sightline beam."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Left: athlete/learner with slight misaligned posture arc -->
      {figure(236, 152, pal["cream"], 0.92)}
      <!-- Misaligned faint angle arc -->
      <path d="M 188 196 L 236 196 L 198 136" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <line x1="236" y1="196" x2="274" y2="128" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Right: coach figure projecting calm lens beam -->
      {figure(568, 132, pal["accent"], 1.0)}
      <!-- Coaching optical beam -->
      <polygon points="528,132 232,96 232,216" fill="{pal["accent"]}" opacity="0.14"/>
      <line x1="528" y1="132" x2="274" y2="128" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
      <!-- Magnifying lens hovering at midpoint -->
      <g transform="translate(402, 146)">
        {halo(0, 0, 52, pal["accent"], 0.45, 0.16)}
        <circle cx="0" cy="0" r="32" fill="{pal["shadow"]}" fill-opacity="0.5" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="22" y1="22" x2="48" y2="48" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        {checkmark(0, 0, 14, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s080_07(pal: dict) -> str:
    """Brain remodels under challenge: London taxi street map inside brain silhouette."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Stylized side-profile brain silhouette filled with street grid -->
      <g transform="translate(400, 198)">
        <path d="M -166 28 C -176 -58 -110 -122 -14 -122 C 62 -122 146 -88 158 -14 C 176 26 154 92 94 102 C 74 128 24 134 -18 114 C -82 128 -154 94 -166 28 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Internal street grid (The Knowledge) -->
        <line x1="-124" y1="-34" x2="112" y2="-34" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="-138" y1="16" x2="128" y2="16" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="-96" y1="62" x2="96" y2="62" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="-68" y1="-96" x2="-68" y2="92" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="-4" y1="-108" x2="-4" y2="98" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <line x1="62" y1="-88" x2="62" y2="86" stroke="{pal["muted"]}" stroke-width="2" opacity="0.45"/>
        <!-- Diagonal Thames-like river path -->
        <path d="M -146 32 Q -60 -12 24 44 T 136 -18" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.55"/>
        <!-- Glowing expanding posterior hippocampus region -->
        {halo(82, 46, 54, pal["accent"], 0.65, 0.22)}
        <circle cx="82" cy="46" r="24" fill="{pal["accent"]}"/>
        <circle cx="82" cy="46" r="9" fill="{pal["cream"]}"/>
      </g>
      <!-- Tiny minimalist London black cab cruising below -->
      <g transform="translate(566, 336)">
        <path d="M -52 24 L -48 2 L -28 -18 L 24 -18 L 36 2 L 56 4 L 56 24 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linejoin="round"/>
        <rect x="-20" y="-10" width="18" height="12" rx="2" fill="{pal["accent"]}" opacity="0.8"/>
        <rect x="4" y="-10" width="22" height="12" rx="2" fill="{pal["accent"]}" opacity="0.8"/>
        <circle cx="-28" cy="24" r="11" fill="{pal["cream"]}"/>
        <circle cx="32" cy="24" r="11" fill="{pal["cream"]}"/>
        <circle cx="56" cy="12" r="4" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s080_08(pal: dict) -> str:
    """Push one step beyond comfort zone: ascending blocks with balanced bounce."""
    steps = []
    for i in range(6):
        x = 122 + i * 94
        h = 54 + i * 38
        y = 366 - h
        is_edge = i == 4
        is_next = i == 5
        col = pal["accent"] if is_edge else (pal["cream"] if is_next else pal["shadow"])
        stroke = pal["cream"] if is_next else (pal["accent"] if is_edge else pal["muted"])
        op = "0.28" if is_next else "1"
        dash = ' stroke-dasharray="6 5"' if is_next else ""
        steps.append(
            f'<rect x="{x}" y="{y}" width="80" height="{h}" rx="6" fill="{col}" fill-opacity="{op}" stroke="{stroke}" stroke-width="3"{dash}/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {"".join(steps)}
      <!-- Comfort zone boundary arc -->
      <line x1="490" y1="68" x2="490" y2="366" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 7" opacity="0.55"/>
      <!-- Glowing ball/digit jumping one step forward into next block -->
      <path d="M 442 152 Q 492 58 538 112" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <polygon points="546,120 526,114 540,98" fill="{pal["accent"]}"/>
      {halo(538, 118, 36, pal["accent"], 0.45, 0.16)}
      <circle cx="538" cy="118" r="13" fill="{pal["cream"]}"/>
      <!-- Subtle step-back safety arc underneath -->
      <path d="M 632 108 Q 586 156 544 132" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 5" opacity="0.65"/>
      <!-- Tiny digit-sequence dots hovering top left -->
      <circle cx="152" cy="134" r="6" fill="{pal["cream"]}" opacity="0.6"/>
      <circle cx="176" cy="134" r="6" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="200" cy="134" r="6" fill="{pal["cream"]}" opacity="0.84"/>
      <circle cx="224" cy="134" r="6" fill="{pal["accent"]}"/>
    ''')


def _s080_09(pal: dict) -> str:
    """Focus, observe errors, correct: three-step self-coaching triangle loop."""
    pts = [(222, 266), (400, 108), (578, 266)]
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Triangular luminous flow orbit -->
      <path d="M 248 238 L 368 134" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <path d="M 432 134 L 552 238" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <path d="M 522 266 L 278 266" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0.45"/>
      <!-- Station 1 (left): Focus / Record (camera lens) -->
      <g transform="translate(222, 266)">
        {halo(0, 0, 62, pal["cream"], 0.3, 0.08)}
        <circle cx="0" cy="0" r="48" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="-24" y="-16" width="48" height="32" rx="6" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="10" fill="{pal["shadow"]}"/>
        <circle cx="0" cy="0" r="4" fill="{pal["accent"]}"/>
      </g>
      <!-- Station 2 (top): Observe single error (magnifying glass on crooked bar) -->
      <g transform="translate(400, 108)">
        {halo(0, 0, 68, pal["accent"], 0.48, 0.16)}
        <circle cx="0" cy="0" r="52" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <line x1="-22" y1="-14" x2="22" y2="-14" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="-22" y1="0" x2="18" y2="8" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="-22" y1="16" x2="22" y2="16" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Station 3 (right): Correct (straightened bars + checkmark) -->
      <g transform="translate(578, 266)">
        {halo(0, 0, 62, pal["accent"], 0.35, 0.12)}
        <circle cx="0" cy="0" r="48" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        {checkmark(0, 0, 26, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s080_10(pal: dict) -> str:
    """Reinforce motivation: protected lantern flame flanked by supportive peers."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Rolling endurance horizon behind -->
      <path d="M 40 318 Q 160 284 260 328 T 520 320 T 760 290 L 760 366 L 40 366 Z" fill="{pal["shadow"]}" opacity="0.5"/>
      <!-- Protective translucent dome around central routine flame -->
      <path d="M 284 366 A 116 146 0 0 1 516 366" fill="{pal["accent"]}" fill-opacity="0.08" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.55"/>
      <!-- Central glowing lantern / flame -->
      <g transform="translate(400, 256)">
        {halo(0, 0, 74, pal["accent"], 0.5, 0.18)}
        <rect x="-32" y="24" width="64" height="86" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M 0 -46 C 34 -4 30 34 0 42 C -30 34 -34 -4 0 -46 Z" fill="{pal["accent"]}"/>
        <path d="M 0 -16 C 16 6 14 26 0 32 C -14 26 -16 6 0 -16 Z" fill="{pal["cream"]}"/>
      </g>
      <!-- Supportive peer silhouettes flanking left and right -->
      {figure(168, 178, pal["cream"], 0.8)}
      {figure(632, 178, pal["cream"], 0.8)}
      <!-- Connecting warm fellowship arcs -->
      <path d="M 218 228 Q 290 198 340 228" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <path d="M 460 228 Q 510 198 582 228" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      {star4(400, 86, 12, pal["cream"])}
    ''')


# ==============================================================================
# BOOK 100: Multipliers (7 scenes)
# ==============================================================================


def _s100_01(pal: dict) -> str:
    """Multipliers vs Diminishers: heavy block crushing vs radiant figure uplifting."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Diminisher heavy cap pressing down tiny muted figures -->
      <g opacity="0.72">
        <rect x="86" y="138" width="228" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="200" y1="182" x2="200" y2="222" stroke="{pal["muted"]}" stroke-width="4"/>
        <polygon points="200,234 188,216 212,216" fill="{pal["muted"]}"/>
        {figure(126, 266, pal["muted"], 0.48)}
        {figure(200, 266, pal["muted"], 0.48)}
        {figure(274, 266, pal["muted"], 0.48)}
      </g>
      <!-- RIGHT: Multiplier radiating energy lifting tall glowing figures -->
      <g>
        {halo(600, 200, 128, pal["accent"], 0.42, 0.14)}
        <line x1="600" y1="164" x2="518" y2="118" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
        <line x1="600" y1="164" x2="600" y2="86" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
        <line x1="600" y1="164" x2="682" y2="118" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
        {figure(506, 204, pal["cream"], 0.72)}
        {figure(600, 166, pal["accent"], 0.88)}
        {figure(694, 204, pal["cream"], 0.72)}
        {star4(600, 74, 14, pal["cream"])}
      </g>
    ''')


def _s100_02(pal: dict) -> str:
    """Talent Magnet: leader as springboard launching talent upward."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Two eager silhouettes queuing left -->
      {figure(126, 234, pal["muted"], 0.6)}
      {figure(204, 224, pal["cream"], 0.66)}
      <!-- Curved springboard platform -->
      <path d="M 244 294 Q 368 294 456 248" fill="none" stroke="{pal["accent"]}" stroke-width="14" stroke-linecap="round"/>
      <polygon points="292,366 322,292 352,366" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Launching arc trail -->
      <path d="M 464 238 Q 534 114 636 106" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <!-- Soaring glowing talent figure -->
      {halo(646, 118, 66, pal["accent"], 0.5, 0.18)}
      <g transform="translate(646, 118) rotate(24) scale(0.76)">
        {figure(0, -48, pal["cream"], 1.0)}
      </g>
      {star4(710, 78, 12, pal["accent"])}
      {star4(584, 72, 9, pal["cream"])}
    ''')


def _s100_03(pal: dict) -> str:
    """Challenger: mountain summit goal with team climbing by lantern light."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Distant jagged mountain silhouettes -->
      <polygon points="220,376 446,138 660,376" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <polygon points="344,376 588,98 760,376" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.9"/>
      <!-- Glowing summit flag -->
      {halo(588, 86, 48, pal["accent"], 0.5, 0.18)}
      <line x1="588" y1="98" x2="588" y2="54" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <polygon points="588,54 634,68 588,82" fill="{pal["accent"]}"/>
      <!-- Winding climb trail -->
      <path d="M 164 366 Q 280 286 384 268 T 526 172 T 584 102" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <!-- Leader questioning from base -->
      {figure(138, 224, pal["accent"], 0.72)}
      <!-- Team climbers stepping upward -->
      {figure(368, 224, pal["cream"], 0.44)}
      {figure(476, 152, pal["cream"], 0.44)}
    ''')


def _s100_04(pal: dict) -> str:
    """Debate Maker: overhead roundtable with converging ideas meeting center."""
    seats = []
    cx, cy, r_seat = 400, 226, 136
    lines = []
    for i in range(5):
        ang = math.radians(-90 + i * 72)
        sx = cx + r_seat * math.cos(ang)
        sy = cy + r_seat * math.sin(ang)
        col = pal["accent"] if i % 2 == 0 else pal["cream"]
        lines.append(
            f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{cx}" y2="{cy}" stroke="{col}" stroke-width="3" stroke-dasharray="6 6" opacity="0.72"/>'
        )
        seats.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="26" fill="{col}" stroke="{pal["shadow"]}" stroke-width="3"/>')
    return wrap_svg(f'''
      <!-- Table aura -->
      {halo(cx, cy, 174, pal["accent"], 0.28, 0.08)}
      <circle cx="{cx}" cy="{cy}" r="102" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {"".join(lines)}
      {"".join(seats)}
      <!-- Radiant central decision diamond -->
      <polygon points="{cx},{cy - 34} {cx + 34},{cy} {cx},{cy + 34} {cx - 34},{cy}" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="{cx}" cy="{cy}" r="9" fill="{pal["cream"]}"/>
    ''')


def _s100_05(pal: dict) -> str:
    """Investor: returning ownership of glowing orb/blueprint to collaborator."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Left: Investor stepping gently back with open light arc -->
      {figure(208, 166, pal["accent"], 0.88)}
      <!-- Right: Collaborator holding glowing ownership orb -->
      {figure(568, 166, pal["cream"], 0.88)}
      <!-- Passing arc from investor back to collaborator -->
      <path d="M 278 214 Q 400 108 506 202" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <polygon points="516,210 494,206 508,188" fill="{pal["accent"]}"/>
      <!-- Glowing blueprint orb firmly in collaborator's ownership circle -->
      {halo(474, 232, 62, pal["accent"], 0.55, 0.2)}
      <circle cx="474" cy="232" r="28" fill="{pal["accent"]}"/>
      {checkmark(474, 232, 16, pal["cream"], pal["accent"])}
      <!-- Subtle dotted ring around collaborator space showing autonomy -->
      <circle cx="568" cy="242" r="118" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 8" opacity="0.3"/>
    ''')


def _s100_06(pal: dict) -> str:
    """Accidental Diminisher: huge glowing dome crowding team underneath."""
    bulbs = [(266, 114), (350, 82), (446, 86), (534, 122), (314, 152), (484, 152)]
    bulb_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="18" fill="{pal["accent"]}" fill-opacity="0.28" stroke="{pal["accent"]}" stroke-width="2.5"/>'
        f'<circle cx="{x}" cy="{y}" r="6" fill="{pal["cream"]}"/>'
        for x, y in bulbs
    )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Well-intentioned oversized canopy dome -->
      <path d="M 164 252 A 236 164 0 0 1 636 252 Z" fill="{pal["shadow"]}" fill-opacity="0.78" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="400" y1="252" x2="400" y2="366" stroke="{pal["accent"]}" stroke-width="5" opacity="0.6"/>
      {bulb_svg}
      <!-- Cramped muted silhouettes squeezed beneath -->
      {figure(242, 272, pal["muted"], 0.45)}
      {figure(332, 272, pal["muted"], 0.45)}
      {figure(468, 272, pal["muted"], 0.45)}
      {figure(558, 272, pal["muted"], 0.45)}
      <!-- Downward pressure ticks -->
      <line x1="242" y1="226" x2="242" y2="242" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <line x1="558" y1="226" x2="558" y2="242" stroke="{pal["muted"]}" stroke-width="2.5"/>
    ''')


def _s100_07(pal: dict) -> str:
    """Make Space: finite stack of speech chips leaving wide room for others' ideas."""
    chips = "".join(
        f'<ellipse cx="182" cy="{286 - i * 24}" rx="56" ry="18" fill="{pal["accent"] if i == 3 else pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="2.5"/>'
        for i in range(4)
    )
    ideas = [(488, 256, 36, pal["accent"]), (596, 174, 54, pal["cream"]), (676, 266, 28, pal["accent"]), (466, 128, 30, pal["cream"])]
    idea_svg = "".join(
        f'{halo(cx, cy, r * 1.4, col, 0.35, 0.12)}'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" fill-opacity="0.22" stroke="{col}" stroke-width="3"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r * 0.28:.1f}" fill="{col}"/>'
        for cx, cy, r, col in ideas
    )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 314, True)}
      <!-- LEFT: finite stack of 4 speaking tokens -->
      {chips}
      <line x1="126" y1="336" x2="238" y2="336" stroke="{pal["muted"]}" stroke-width="3" opacity="0.5"/>
      <!-- RIGHT: wide breathing space blooming with others' idea orbs -->
      {idea_svg}
      {star4(664, 108, 12, pal["accent"])}
    ''')


# ==============================================================================
# BOOK 117: Designing Your Life (7 scenes)
# ==============================================================================


def _s117_01(pal: dict) -> str:
    """Design, don't plan: iterative prototype evolution across workbench."""
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <!-- Workbench grid strip -->
      <rect x="76" y="346" width="648" height="16" rx="4" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Stage 1: rough dashed wireframe box -->
      <rect x="114" y="218" width="114" height="128" rx="8" fill="{pal["shadow"]}" fill-opacity="0.4" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="7 6"/>
      <line x1="136" y1="248" x2="206" y2="318" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 5"/>
      <!-- Loop arrow 1 -->
      <path d="M 244 252 Q 282 184 326 232" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <polygon points="334,240 314,234 328,218" fill="{pal["accent"]}"/>
      <!-- Stage 2: refined layered mid prototype -->
      <rect x="342" y="182" width="116" height="164" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="246" r="32" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="366" y1="308" x2="434" y2="308" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Loop arrow 2 -->
      <path d="M 476 232 Q 518 164 562 212" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <polygon points="570,220 550,214 564,198" fill="{pal["accent"]}"/>
      <!-- Stage 3: glowing finished arched pavilion -->
      {halo(632, 234, 96, pal["accent"], 0.42, 0.14)}
      <path d="M 576 346 L 576 226 A 56 56 0 0 1 688 226 L 688 346 Z" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 604 346 L 604 242 A 28 28 0 0 1 660 242 L 660 346 Z" fill="{pal["shadow"]}"/>
      {star4(632, 118, 12, pal["cream"])}
    ''')


def _s117_02(pal: dict) -> str:
    """Gravity problems: curving luminous path flowing around immovable boulder."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Huge immovable gravity boulder centered -->
      <circle cx="384" cy="286" r="98" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <!-- Downward gravity arrows inside boulder -->
      <line x1="354" y1="242" x2="354" y2="322" stroke="{pal["muted"]}" stroke-width="3"/>
      <polygon points="354,334 344,316 364,316" fill="{pal["muted"]}"/>
      <line x1="414" y1="242" x2="414" y2="322" stroke="{pal["muted"]}" stroke-width="3"/>
      <polygon points="414,334 404,316 424,316" fill="{pal["muted"]}"/>
      <!-- Curved bright workaround path soaring smoothly over the boulder -->
      <path d="M 88 352 Q 168 352 212 248 Q 272 106 436 106 Q 558 106 648 192" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="660,204 636,198 652,180" fill="{pal["accent"]}"/>
      <!-- Tiny poet feather/quill resting safely at destination -->
      {halo(678, 224, 52, pal["accent"], 0.45, 0.16)}
      <path d="M 658 256 C 674 206 704 192 718 190 C 708 218 696 244 658 256 Z" fill="{pal["cream"]}"/>
      <line x1="654" y1="262" x2="704" y2="202" stroke="{pal["accent"]}" stroke-width="2.5"/>
    ''')


def _s117_03(pal: dict) -> str:
    """Good Time Journal: open spread tracking rising energy peaks vs low troughs."""
    return wrap_svg(f'''
      <!-- Open journal cover -->
      <rect x="86" y="78" width="628" height="296" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="400" y1="78" x2="400" y2="374" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
      <!-- Midline energy baseline -->
      <line x1="122" y1="234" x2="678" y2="234" stroke="{pal["muted"]}" stroke-width="1.8" stroke-dasharray="5 6"/>
      <!-- Energy wave curve -->
      <path d="M 128 244 Q 184 128 246 146 T 368 292 T 498 118 T 668 184" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Highlighted peak glow orbs -->
      {halo(236, 142, 34, pal["accent"], 0.5, 0.18)}
      <circle cx="236" cy="142" r="10" fill="{pal["cream"]}"/>
      {halo(498, 118, 42, pal["accent"], 0.55, 0.2)}
      <circle cx="498" cy="118" r="12" fill="{pal["cream"]}"/>
      <!-- Dim low trough node -->
      <circle cx="368" cy="292" r="9" fill="{pal["muted"]}"/>
      <!-- Subtle ruled journal lines -->
      <rect x="132" y="318" width="94" height="8" rx="4" fill="{pal["muted"]}" opacity="0.45"/>
      <rect x="132" y="338" width="144" height="8" rx="4" fill="{pal["muted"]}" opacity="0.32"/>
      <rect x="444" y="318" width="118" height="8" rx="4" fill="{pal["accent"]}" opacity="0.55"/>
      <rect x="444" y="338" width="184" height="8" rx="4" fill="{pal["cream"]}" opacity="0.35"/>
      {star4(498, 62, 10, pal["accent"])}
    ''')


def _s117_04(pal: dict) -> str:
    """Three possible lives: figure standing before three open radial archways."""
    doors = [
        (194, 152, pal["cream"], 0.35),
        (400, 122, pal["accent"], 0.45),
        (606, 152, pal["cream"], 0.35),
    ]
    door_svg = "".join(
        f'{halo(cx, cy + 72, 72, col, op, 0.1)}'
        f'<path d="M {cx - 56} 312 L {cx - 56} {cy + 42} A 56 56 0 0 1 {cx + 56} {cy + 42} L {cx + 56} 312 Z" fill="{pal["shadow"]}" stroke="{col}" stroke-width="3.5"/>'
        f'<circle cx="{cx}" cy="{cy + 42}" r="18" fill="{col}" opacity="0.85"/>'
        for cx, cy, col, op in doors
    )
    return wrap_svg(f'''
      {floor_band(pal, 312)}
      <!-- Diverging path ribbons from foreground figure -->
      <path d="M 400 398 L 194 312" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.55"/>
      <path d="M 400 398 L 400 312" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      <path d="M 400 398 L 606 312" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.55"/>
      {door_svg}
      <!-- Foreground person looking forward -->
      {figure(400, 326, pal["cream"], 0.48)}
    ''')


def _s117_05(pal: dict) -> str:
    """Prototype conversations: two chairs facing over coffee framing a future window."""
    return wrap_svg(f'''
      {floor_band(pal, 362)}
      <!-- Warm window frame behind table hinting at future path -->
      <rect x="292" y="72" width="216" height="158" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {halo(400, 148, 72, pal["accent"], 0.4, 0.16)}
      <circle cx="400" cy="138" r="24" fill="{pal["accent"]}" opacity="0.85"/>
      <path d="M 314 216 Q 368 172 414 198 T 486 184 L 486 216 Z" fill="{pal["cream"]}" opacity="0.35"/>
      <!-- Small round café table -->
      <rect x="336" y="274" width="128" height="12" rx="5" fill="{pal["cream"]}"/>
      <rect x="394" y="286" width="12" height="76" fill="{pal["cream"]}" opacity="0.72"/>
      <!-- Two steaming cups -->
      <rect x="358" y="252" width="24" height="22" rx="4" fill="{pal["accent"]}"/>
      <rect x="418" y="252" width="24" height="22" rx="4" fill="{pal["cream"]}"/>
      <!-- Left and right minimalist chairs / silhouettes -->
      {figure(236, 178, pal["cream"], 0.82)}
      {figure(564, 178, pal["accent"], 0.82)}
      <!-- Gentle conversation wave -->
      <path d="M 294 186 Q 400 132 506 186" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
    ''')


def _s117_06(pal: dict) -> str:
    """The Compass: aligned Workview & Lifeview overlapping behind compass rose."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- Overlapping twin circles (Workview + Lifeview) -->
      <circle cx="316" cy="222" r="144" fill="{pal["cream"]}" fill-opacity="0.08" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="484" cy="222" r="144" fill="{pal["accent"]}" fill-opacity="0.1" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- Glowing compass rose centered at harmony intersection -->
      {halo(400, 222, 92, pal["accent"], 0.5, 0.18)}
      <circle cx="400" cy="222" r="64" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Cardinal tick marks -->
      <line x1="400" y1="150" x2="400" y2="168" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="400" y1="276" x2="400" y2="294" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="328" y1="222" x2="346" y2="222" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="454" y1="222" x2="472" y2="222" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- True north needle -->
      <polygon points="400,174 416,222 400,214 384,222" fill="{pal["accent"]}"/>
      <polygon points="400,270 416,222 400,230 384,222" fill="{pal["cream"]}" opacity="0.72"/>
      <circle cx="400" cy="222" r="7" fill="{pal["cream"]}"/>
      {star4(400, 96, 12, pal["accent"])}
    ''')


def _s117_07(pal: dict) -> str:
    """Choose and move on: two closed latched doors behind, radiant open doorway ahead."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Perspective hallway walls -->
      <line x1="40" y1="42" x2="306" y2="132" stroke="{pal["muted"]}" stroke-width="2" opacity="0.35"/>
      <line x1="760" y1="42" x2="494" y2="132" stroke="{pal["muted"]}" stroke-width="2" opacity="0.35"/>
      <line x1="40" y1="406" x2="306" y2="338" stroke="{pal["muted"]}" stroke-width="2" opacity="0.35"/>
      <line x1="760" y1="406" x2="494" y2="338" stroke="{pal["muted"]}" stroke-width="2" opacity="0.35"/>
      <!-- Left closed latched door -->
      <polygon points="92,102 222,146 222,356 92,390" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <circle cx="196" cy="252" r="7" fill="{pal["muted"]}"/>
      <!-- Right closed latched door -->
      <polygon points="708,102 578,146 578,356 708,390" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <circle cx="604" cy="252" r="7" fill="{pal["muted"]}"/>
      <!-- Center radiant open doorway spilling golden floor path -->
      {halo(400, 218, 122, pal["accent"], 0.42, 0.14)}
      <polygon points="316,338 484,338 564,416 236,416" fill="{pal["accent"]}" opacity="0.24"/>
      <rect x="316" y="106" width="168" height="232" rx="10" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="400" cy="202" r="24" fill="{pal["cream"]}"/>
      <!-- Determined silhouette walking into the open light -->
      {figure(400, 286, pal["shadow"], 0.56)}
    ''')


# ==============================================================================
# BOOK 137: Lettera sulla felicità (7 scenes)
# ==============================================================================


def _s137_01(pal: dict) -> str:
    """Never too early, never too late: young and old bathed under one shared sun."""
    return wrap_svg(f'''
      {floor_band(pal, 358)}
      <!-- Shared overarching sunlit arch -->
      <path d="M 148 358 A 252 212 0 0 1 652 358" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.5"/>
      <!-- Centered luminous sun halo -->
      {halo(400, 146, 94, pal["accent"], 0.48, 0.18)}
      <circle cx="400" cy="146" r="46" fill="{pal["accent"]}"/>
      <!-- Left: young small figure -->
      {figure(208, 224, pal["cream"], 0.62)}
      <!-- Right: older taller figure -->
      {figure(592, 162, pal["cream"], 0.92)}
      <!-- Minimalist hourglass centered low -->
      <polygon points="366,248 434,248 400,304 434,358 366,358 400,304" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <polygon points="378,348 422,348 400,318" fill="{pal["accent"]}"/>
      {star4(268, 128, 10, pal["cream"])}
      {star4(532, 128, 10, pal["cream"])}
    ''')


def _s137_02(pal: dict) -> str:
    """Death is nothing to us: two cleanly non-overlapping orbs (life vs calm silence)."""
    return wrap_svg(f'''
      <!-- Left luminous orb: life & warm sensation waves -->
      <g transform="translate(242, 226)">
        {halo(0, 0, 136, pal["accent"], 0.42, 0.15)}
        <circle cx="0" cy="0" r="102" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="0" cy="0" r="68" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.4"/>
        {figure(0, -34, pal["cream"], 0.64)}
      </g>
      <!-- Right quiet eclipse orb: calm absence of sensation -->
      <g transform="translate(566, 226)">
        <circle cx="0" cy="0" r="102" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.72"/>
        <circle cx="14" cy="-12" r="56" fill="{pal["bg_dark"]}"/>
        <circle cx="0" cy="0" r="3" fill="{pal["cream"]}" opacity="0.45"/>
        <circle cx="-38" cy="-34" r="2.5" fill="{pal["cream"]}" opacity="0.4"/>
        <circle cx="44" cy="36" r="2.5" fill="{pal["cream"]}" opacity="0.35"/>
      </g>
      <!-- Clean clear gap divider reminding they never meet -->
      <line x1="404" y1="88" x2="404" y2="364" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="4 9" opacity="0.28"/>
    ''')


def _s137_03(pal: dict) -> str:
    """Three types of desires: three distinct pedestals (necessary, optional, vain)."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Pedestal 1: Natural & necessary (simple glowing bowl) -->
      <rect x="108" y="256" width="144" height="116" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(180, 198, 54, pal["accent"], 0.48, 0.16)}
      <path d="M 136 196 L 224 196 Q 218 242 180 242 Q 142 242 136 196 Z" fill="{pal["cream"]}"/>
      <ellipse cx="180" cy="196" rx="44" ry="8" fill="{pal["accent"]}"/>
      <!-- Pedestal 2: Natural & optional (refined goblet) -->
      <rect x="328" y="284" width="144" height="88" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.82"/>
      <path d="M 366 198 L 434 198 Q 430 236 400 240 Q 370 236 366 198 Z" fill="{pal["cream"]}" opacity="0.85"/>
      <line x1="400" y1="240" x2="400" y2="274" stroke="{pal["cream"]}" stroke-width="5"/>
      <rect x="374" y="274" width="52" height="8" rx="3" fill="{pal["cream"]}"/>
      <!-- Pedestal 3: Vain & bottomless (overflowing endless coins fading to smoke) -->
      <g opacity="0.65">
        <rect x="548" y="220" width="144" height="152" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
        <polygon points="580,210 588,166 606,188 620,152 634,188 652,166 660,210" fill="{pal["muted"]}"/>
        <circle cx="620" cy="112" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 6"/>
        <circle cx="654" cy="78" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="3 5"/>
      </g>
    ''')


def _s137_04(pal: dict) -> str:
    """Bread and water (+ little jar of cheese): serene Mediterranean still life."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Warm wooden table plank -->
      <rect x="116" y="330" width="568" height="18" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Soft central halo behind loaf and pitcher -->
      {halo(400, 238, 166, pal["accent"], 0.28, 0.12)}
      <!-- Rustic round loaf of bread -->
      <path d="M 164 330 A 92 78 0 0 1 348 330 Z" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 224 274 Q 248 292 246 312" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 272 274 Q 294 292 292 312" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Simple tall water pitcher -->
      <path d="M 412 162 L 456 162 L 472 288 Q 474 330 434 330 Q 394 330 396 288 Z" fill="{pal["cream"]}"/>
      <path d="M 464 196 Q 504 196 504 242 Q 504 282 470 282" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <!-- Small glowing jar of cheese -->
      {jar(542, 236, 92, 92, pal["accent"], pal["shadow"], glow=True)}
      <circle cx="588" cy="288" r="14" fill="{pal["cream"]}" opacity="0.85"/>
    ''')


def _s137_05(pal: dict) -> str:
    """The Garden (Il Giardino): arched olive garden welcoming friends together."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Twilight Mediterranean sky dome -->
      <path d="M 122 366 A 278 278 0 0 1 678 366 Z" fill="{pal["shadow"]}" fill-opacity="0.48" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Flanking olive/cypress silhouettes -->
      <ellipse cx="186" cy="242" rx="44" ry="86" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <ellipse cx="614" cy="242" rx="44" ry="86" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Warm lantern halo uniting the circle -->
      {halo(400, 174, 88, pal["accent"], 0.42, 0.16)}
      <circle cx="400" cy="174" r="18" fill="{pal["accent"]}"/>
      <!-- Four equal silhouettes seated peacefully around garden circle -->
      {figure(274, 246, pal["cream"], 0.56)}
      {figure(358, 256, pal["accent"], 0.56)}
      {figure(442, 256, pal["cream"], 0.56)}
      {figure(526, 246, pal["cream"], 0.56)}
      <!-- Low stone garden bench curve -->
      <path d="M 248 332 Q 400 356 552 332" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      {star4(322, 118, 9, pal["cream"])}
      {star4(484, 126, 11, pal["accent"])}
    ''')


def _s137_06(pal: dict) -> str:
    """Choosing pleasures: balance scale weighing immediate temptation vs lasting health."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Fulcrum stand -->
      <polygon points="366,378 400,328 434,378" fill="{pal["cream"]}"/>
      <line x1="400" y1="156" x2="400" y2="338" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Tilted balance beam (right rises wiser & lighter into sun) -->
      <line x1="176" y1="208" x2="624" y2="128" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="400" cy="168" r="11" fill="{pal["accent"]}"/>
      <!-- Left pan: shiny goblet with heavy dark cloud dragging below -->
      <line x1="176" y1="208" x2="176" y2="274" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <path d="M 122 274 L 230 274 Q 214 294 176 294 Q 138 294 122 274 Z" fill="{pal["muted"]}"/>
      <path d="M 156 232 L 196 232 Q 192 262 176 264 Q 160 262 156 232 Z" fill="{pal["cream"]}"/>
      <ellipse cx="176" cy="330" rx="54" ry="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Right pan: modest effort blooming into bright sun halo -->
      <line x1="624" y1="128" x2="624" y2="196" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <path d="M 570 196 L 678 196 Q 662 216 624 216 Q 586 216 570 196 Z" fill="{pal["accent"]}"/>
      {halo(624, 152, 62, pal["accent"], 0.45, 0.16)}
      <circle cx="624" cy="158" r="22" fill="{pal["accent"]}"/>
      {star4(624, 158, 12, pal["cream"])}
    ''')


def _s137_07(pal: dict) -> str:
    """The Tetrapharmakos: symmetrical 2x2 glowing apothecary remedies."""
    cards = [
        (178, 72, pal["cream"]),
        (422, 72, pal["accent"]),
        (178, 240, pal["accent"]),
        (422, 240, pal["cream"]),
    ]
    frames = "".join(
        f'<rect x="{x}" y="{y}" width="200" height="142" rx="14" fill="{pal["shadow"]}" stroke="{col}" stroke-width="3"/>'
        for x, y, col in cards
    )
    return wrap_svg(f'''
      {frames}
      <!-- Top-left: don't fear gods (calm sky halo replacing thunderbolt) -->
      <g transform="translate(278, 143)">
        <circle cx="0" cy="0" r="34" fill="{pal["cream"]}" fill-opacity="0.14" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="0" cy="0" r="14" fill="{pal["cream"]}"/>
      </g>
      <!-- Top-right: don't fear death (serene crescent) -->
      <g transform="translate(522, 143)">
        <circle cx="0" cy="0" r="34" fill="{pal["accent"]}" fill-opacity="0.16"/>
        <circle cx="0" cy="0" r="22" fill="{pal["accent"]}"/>
        <circle cx="10" cy="-6" r="19" fill="{pal["shadow"]}"/>
      </g>
      <!-- Bottom-left: good is easy to get (simple open loaf/drop) -->
      <g transform="translate(278, 311)">
        <path d="M 0 -28 C 24 0 24 28 0 28 C -24 28 -24 0 0 -28 Z" fill="{pal["accent"]}"/>
        <circle cx="0" cy="8" r="7" fill="{pal["cream"]}"/>
      </g>
      <!-- Bottom-right: evil is easy to endure (calm sturdy shield) -->
      <g transform="translate(522, 311)">
        <path d="M 0 -28 L 28 -16 L 24 12 Q 16 26 0 34 Q -16 26 -24 12 L -28 -16 Z" fill="{pal["cream"]}" opacity="0.9"/>
        {checkmark(0, 2, 14, pal["shadow"], pal["cream"])}
      </g>
    ''')


# ==============================================================================
# BOOK 155: L'inizio dell'infinito (7 scenes)
# ==============================================================================


def _s155_01(pal: dict) -> str:
    """Persephone myth vs tilted Earth axis explaining the seasons."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: mythic underworld arch & descending pomegranate silhouette -->
      <g opacity="0.72">
        <path d="M 102 376 L 102 198 A 98 98 0 0 1 298 198 L 298 376 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="200" cy="216" r="24" fill="{pal["muted"]}"/>
        <polygon points="184,196 192,178 200,188 208,178 216,196" fill="{pal["muted"]}"/>
        <line x1="200" y1="248" x2="200" y2="338" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
      </g>
      <!-- RIGHT: tilted Earth globe & crisp sunlight geometry -->
      <g>
        {halo(688, 126, 62, pal["accent"], 0.45, 0.16)}
        <circle cx="688" cy="126" r="26" fill="{pal["accent"]}"/>
        <!-- Light rays hitting tilted Earth -->
        <line x1="654" y1="142" x2="564" y2="194" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 5"/>
        <line x1="664" y1="158" x2="588" y2="232" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 5"/>
        <!-- Earth sphere tilted 23.5 deg -->
        <g transform="translate(556, 238) rotate(-23.5)">
          <circle cx="0" cy="0" r="74" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
          <path d="M 0 -74 A 74 74 0 0 1 0 74 Z" fill="{pal["accent"]}" opacity="0.28"/>
          <line x1="-74" y1="0" x2="74" y2="0" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 5"/>
          <line x1="0" y1="-108" x2="0" y2="108" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
          <circle cx="0" cy="-112" r="5" fill="{pal["cream"]}"/>
          <circle cx="0" cy="112" r="5" fill="{pal["cream"]}"/>
        </g>
      </g>
    ''')


def _s155_02(pal: dict) -> str:
    """Problems are inevitable, problems are solvable: chain of opening doors."""
    doors = [
        (158, 178, 86, 178, pal["muted"]),
        (308, 146, 108, 210, pal["cream"]),
        (484, 108, 134, 248, pal["accent"]),
    ]
    svg = []
    for x, y, w, h, col in doors:
        svg.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{pal["shadow"]}" stroke="{col}" stroke-width="3.5"/>'
            f'<circle cx="{x + w * 0.72:.1f}" cy="{y + h * 0.52:.1f}" r="7" fill="{col}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      {halo(551, 224, 118, pal["accent"], 0.4, 0.14)}
      {"".join(svg)}
      <!-- Glowing continuous beam passing straight through every unlocked door -->
      <line x1="88" y1="264" x2="692" y2="224" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="8 7"/>
      <polygon points="710,222 684,208 686,238" fill="{pal["accent"]}"/>
      {star4(668, 128, 14, pal["cream"])}
      {star4(426, 98, 10, pal["accent"])}
    ''')


def _s155_03(pal: dict) -> str:
    """Tradition of criticism: Enlightenment beam passing through lens to refine tablet."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Old cracked rigid tablet left -->
      <g transform="translate(106, 116)">
        <rect x="0" y="0" width="144" height="218" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 38 68 L 76 108 L 58 148 L 106 188" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="36" y1="42" x2="108" y2="42" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Critical testing lens centered -->
      <g transform="translate(382, 224)">
        {halo(0, 0, 88, pal["accent"], 0.48, 0.18)}
        <circle cx="0" cy="0" r="64" fill="{pal["accent"]}" fill-opacity="0.16" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="-132" y1="0" x2="-64" y2="0" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 6"/>
        <line x1="64" y1="0" x2="152" y2="0" stroke="{pal["accent"]}" stroke-width="5"/>
        <polygon points="164,0 138,-14 138,14" fill="{pal["accent"]}"/>
      </g>
      <!-- Refined radiant tablet emerging right -->
      <g transform="translate(556, 108)">
        <rect x="0" y="0" width="148" height="226" rx="12" fill="{pal["cream"]}"/>
        <rect x="28" y="38" width="92" height="10" rx="5" fill="{pal["accent"]}"/>
        <rect x="28" y="72" width="92" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.55"/>
        <rect x="28" y="98" width="76" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.55"/>
        {checkmark(74, 168, 24, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s155_04(pal: dict) -> str:
    """Optimism: lighthouse knowledge beam piercing dark geometric clouds."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Dark geometric cloud deck above -->
      <rect x="64" y="54" width="218" height="58" rx="28" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.7"/>
      <rect x="504" y="68" width="232" height="58" rx="28" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.7"/>
      <!-- Expanding luminous lighthouse knowledge cone -->
      <polygon points="384,186 196,42 604,42 416,186" fill="{pal["accent"]}" opacity="0.18"/>
      <line x1="384" y1="186" x2="218" y2="46" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.55"/>
      <line x1="416" y1="186" x2="582" y2="46" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.55"/>
      <!-- Minimalist beacon tower -->
      <polygon points="362,376 382,196 418,196 438,376" fill="{pal["cream"]}"/>
      <rect x="376" y="176" width="48" height="20" rx="4" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(400, 186, 48, pal["accent"], 0.65, 0.24)}
      <circle cx="400" cy="186" r="11" fill="{pal["cream"]}"/>
      <!-- Bright geometric constellation inside the beam -->
      {star4(328, 92, 12, pal["cream"])}
      {star4(476, 86, 14, pal["accent"])}
      {star4(400, 114, 10, pal["cream"])}
    ''')


def _s155_05(pal: dict) -> str:
    """Athens vs Sparta: open colonnade radiating ideas vs closed rigid fortress."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, False)}
      <!-- LEFT: Open classical Athens colonnade radiating concentric ideas -->
      <g>
        {halo(214, 126, 94, pal["accent"], 0.45, 0.16)}
        <polygon points="94,202 214,138 334,202" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="122" y="202" width="22" height="148" fill="{pal["cream"]}"/>
        <rect x="203" y="202" width="22" height="148" fill="{pal["cream"]}"/>
        <rect x="284" y="202" width="22" height="148" fill="{pal["cream"]}"/>
        <rect x="94" y="350" width="240" height="16" rx="4" fill="{pal["cream"]}"/>
        {star4(134, 92, 11, pal["cream"])}
        {star4(294, 98, 13, pal["accent"])}
      </g>
      <!-- RIGHT: Rigid closed Sparta fortress wall under flat bar -->
      <g opacity="0.72">
        <rect x="478" y="182" width="234" height="184" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="466" y="156" width="258" height="26" rx="3" fill="{pal["muted"]}"/>
        <!-- Identical locked dark blocks -->
        <rect x="506" y="208" width="52" height="32" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
        <rect x="570" y="208" width="52" height="32" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
        <rect x="634" y="208" width="52" height="32" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
        <rect x="506" y="256" width="52" height="32" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
        <rect x="570" y="256" width="52" height="32" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
        <rect x="634" y="256" width="52" height="32" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
        <rect x="506" y="304" width="52" height="32" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
        <rect x="570" y="304" width="52" height="32" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
        <rect x="634" y="304" width="52" height="32" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="1.5"/>
      </g>
    ''')


def _s155_06(pal: dict) -> str:
    """Earth is not a spaceship: hostile bare rock vs habitable dome built by knowledge."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: harsh bare jagged rock with cold wind slashes -->
      <g opacity="0.68">
        <polygon points="84,366 138,242 204,284 268,218 336,366" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="88" y1="138" x2="226" y2="114" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="142" y1="172" x2="314" y2="144" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="68" y1="208" x2="188" y2="192" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: warm protective dome enclosing home & agriculture -->
      <g>
        {halo(592, 276, 134, pal["accent"], 0.4, 0.14)}
        <path d="M 454 366 A 138 148 0 0 1 730 366 Z" fill="{pal["shadow"]}" fill-opacity="0.62" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Minimalist house inside -->
        <polygon points="508,292 562,248 616,292" fill="{pal["accent"]}"/>
        <rect x="522" y="292" width="80" height="74" fill="{pal["cream"]}"/>
        <rect x="550" y="324" width="24" height="42" fill="{pal["shadow"]}"/>
        <!-- Stylized wheat/plant stalks beside house -->
        <line x1="654" y1="366" x2="654" y2="274" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="642" cy="306" rx="12" ry="6" transform="rotate(-35 642 306)" fill="{pal["cream"]}"/>
        <ellipse cx="666" cy="306" rx="12" ry="6" transform="rotate(35 666 306)" fill="{pal["cream"]}"/>
        <ellipse cx="642" cy="336" rx="12" ry="6" transform="rotate(-35 642 336)" fill="{pal["accent"]}"/>
        <ellipse cx="666" cy="336" rx="12" ry="6" transform="rotate(35 666 336)" fill="{pal["accent"]}"/>
        {star4(592, 162, 13, pal["cream"])}
      </g>
    ''')


def _s155_07(pal: dict) -> str:
    """Reach of explanations: Newton's apple sending orbital arcs to planets & comet."""
    return wrap_svg(f'''
      <!-- Expanding universal orbital arcs sweeping right -->
      <path d="M 186 244 Q 368 48 648 118" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 7"/>
      <path d="M 186 244 Q 412 222 688 268" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.55"/>
      <path d="M 186 244 Q 372 406 628 362" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.72"/>
      <!-- Left source: simple glowing apple -->
      {halo(186, 244, 68, pal["accent"], 0.48, 0.16)}
      <circle cx="186" cy="248" r="34" fill="{pal["accent"]}"/>
      <path d="M 186 214 Q 194 194 206 190" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="204" cy="202" rx="12" ry="6" transform="rotate(-24 204 202)" fill="{pal["cream"]}"/>
      <!-- Far right destination 1: ringed planet -->
      <g transform="translate(648, 118)">
        <circle cx="0" cy="0" r="28" fill="{pal["cream"]}"/>
        <ellipse cx="0" cy="0" rx="52" ry="12" fill="none" stroke="{pal["accent"]}" stroke-width="4" transform="rotate(-18)"/>
      </g>
      <!-- Destination 2: satellite diamond -->
      <g transform="translate(688, 268)">
        <rect x="-12" y="-12" width="24" height="24" rx="4" fill="{pal["cream"]}"/>
        <rect x="-42" y="-7" width="24" height="14" rx="2" fill="{pal["accent"]}"/>
        <rect x="18" y="-7" width="24" height="14" rx="2" fill="{pal["accent"]}"/>
      </g>
      <!-- Destination 3: ocean tide wave crest -->
      <path d="M 558 364 Q 594 334 628 362 T 698 362" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      {star4(446, 114, 11, pal["cream"])}
    ''')


# ==============================================================================
# BOOK 175: Can't Hurt Me (7 scenes)
# ==============================================================================


def _s175_01(pal: dict) -> str:
    """From 136 kg to Navy SEAL: heavy stagnant silhouette vs agile swimmer crossing waves."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: heavier stooped figure beside dim television box -->
      <g opacity="0.68">
        <rect x="86" y="138" width="94" height="68" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="133" cy="172" r="14" fill="{pal["accent"]}" opacity="0.35"/>
        {figure(272, 184, pal["muted"], 1.02)}
      </g>
      <!-- RIGHT: lean dynamic figure leaping over luminous ocean wave crest -->
      <g>
        {halo(588, 178, 96, pal["accent"], 0.45, 0.16)}
        <path d="M 432 342 Q 512 288 588 338 T 744 316 L 744 366 L 432 366 Z" fill="{pal["accent"]}" opacity="0.28"/>
        <path d="M 432 342 Q 512 288 588 338 T 744 316" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
        <!-- Sharp determined upright figure -->
        {figure(566, 148, pal["cream"], 0.78)}
        <!-- Forward trident-like star emblem -->
        {star4(686, 128, 14, pal["accent"])}
      </g>
    ''')


def _s175_02(pal: dict) -> str:
    """Accountability Mirror: bold frame surrounded by sticky-note squares."""
    notes = [
        (254, 88, pal["accent"]), (254, 152, pal["cream"]), (254, 218, pal["accent"]), (254, 282, pal["cream"]),
        (512, 88, pal["cream"]), (512, 152, pal["accent"]), (512, 218, pal["cream"]), (512, 282, pal["accent"]),
    ]
    note_svg = "".join(
        f'<rect x="{x}" y="{y}" width="36" height="36" rx="4" fill="{col}"/>'
        for x, y, col in notes
    )
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Mirror frame -->
      <rect x="278" y="64" width="244" height="292" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="296" y="82" width="208" height="256" rx="10" fill="{pal["bg_mid"]}"/>
      <!-- Diagonal clean reflection sheen -->
      <polygon points="296,174 398,82 444,82 296,222" fill="{pal["cream"]}" opacity="0.08"/>
      <!-- Determined head-and-shoulders reflection facing straight out -->
      {halo(400, 198, 72, pal["accent"], 0.35, 0.12)}
      {figure(400, 166, pal["cream"], 0.88)}
      <!-- Sticky notes pinned along both sides of the accountability mirror -->
      {note_svg}
    ''')


def _s175_03(pal: dict) -> str:
    """The Cookie Jar: glowing jar packed with hard-won victory tokens."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Centered luminous hero jar -->
      {jar(276, 98, 248, 272, pal["accent"], pal["shadow"], glow=True)}
      <!-- Victory keepsake tokens stacked inside the jar -->
      {star4(344, 314, 20, pal["accent"])}
      <polygon points="418,334 456,282 494,334" fill="{pal["cream"]}"/>
      <circle cx="386" cy="264" r="24" fill="{pal["accent"]}"/>
      {checkmark(386, 264, 14, pal["cream"], pal["accent"])}
      <rect x="316" y="218" width="44" height="24" rx="12" fill="{pal["cream"]}" opacity="0.88"/>
      <polygon points="434,202 464,184 484,218 450,234" fill="{pal["accent"]}"/>
      {star4(388, 162, 16, pal["cream"])}
      <!-- Floating spark outside lid -->
      {star4(224, 148, 12, pal["accent"])}
      {star4(584, 166, 10, pal["cream"])}
    ''')


def _s175_04(pal: dict) -> str:
    """The 40% Rule: gauge showing first tired notch at 40% vs bright reserve 60%."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Horizontal battery/reserve bar -->
      <rect x="96" y="168" width="608" height="118" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Left 40% dimmed spent zone -->
      <rect x="108" y="180" width="234" height="94" rx="10" fill="{pal["muted"]}" opacity="0.52"/>
      <!-- Sharp warning notch divider at 40% -->
      <line x1="348" y1="126" x2="348" y2="328" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <polygon points="348,124 334,104 362,104" fill="{pal["cream"]}"/>
      <!-- Right 60% glowing reserve energy zone -->
      {halo(526, 227, 134, pal["accent"], 0.4, 0.16)}
      <rect x="358" y="180" width="334" height="94" rx="10" fill="{pal["accent"]}"/>
      <!-- Diagonal energy chevrons inside reserve zone -->
      <line x1="418" y1="180" x2="394" y2="274" stroke="{pal["cream"]}" stroke-width="4" opacity="0.35"/>
      <line x1="484" y1="180" x2="460" y2="274" stroke="{pal["cream"]}" stroke-width="4" opacity="0.35"/>
      <line x1="550" y1="180" x2="526" y2="274" stroke="{pal["cream"]}" stroke-width="4" opacity="0.35"/>
      <line x1="616" y1="180" x2="592" y2="274" stroke="{pal["cream"]}" stroke-width="4" opacity="0.35"/>
      <!-- Battery cap tip -->
      <rect x="708" y="202" width="18" height="50" rx="6" fill="{pal["cream"]}"/>
      {star4(548, 128, 13, pal["accent"])}
    ''')


def _s175_05(pal: dict) -> str:
    """100 miles unprepared: lone silhouette crossing relentless desert ribbon to finish arch."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Huge blazing desert sun shifting across sky -->
      {halo(224, 138, 76, pal["accent"], 0.42, 0.16)}
      <circle cx="224" cy="138" r="42" fill="{pal["accent"]}"/>
      <!-- Calm night crescent top right showing 24h endurance -->
      <circle cx="628" cy="108" r="24" fill="{pal["cream"]}"/>
      <circle cx="638" cy="102" r="21" fill="{pal["bg_dark"]}"/>
      <!-- Winding endless ribbon road toward horizon finish arch -->
      <path d="M 106 408 Q 284 318 432 326 T 668 256" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="10 8" opacity="0.72"/>
      <!-- Glowing finish arch distant right -->
      <path d="M 632 288 L 632 222 A 36 36 0 0 1 704 222 L 704 288" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <!-- Lone leaning determined silhouette casting long shadow -->
      {figure(278, 212, pal["cream"], 0.68)}
      <polygon points="244,344 304,344 134,406 96,396" fill="{pal["shadow"]}" opacity="0.6"/>
      <!-- Mile-marker posts along distance -->
      <rect x="384" y="298" width="8" height="28" fill="{pal["muted"]}"/>
      <rect x="518" y="274" width="7" height="24" fill="{pal["accent"]}"/>
    ''')


def _s175_06(pal: dict) -> str:
    """The Pull-Ups: iron bar with athlete ascending above two dimmed prior attempts."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Two faint dimmed prior failed attempt arcs low -->
      <path d="M 164 376 A 64 58 0 0 1 292 376" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.45"/>
      <path d="M 508 376 A 64 58 0 0 1 636 376" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.45"/>
      <!-- Sturdy iron pull-up bar frame -->
      <rect x="132" y="138" width="16" height="238" rx="4" fill="{pal["cream"]}" opacity="0.75"/>
      <rect x="652" y="138" width="16" height="238" rx="4" fill="{pal["cream"]}" opacity="0.75"/>
      <rect x="116" y="132" width="568" height="16" rx="6" fill="{pal["cream"]}"/>
      <!-- Concentric glowing repetition arc rings crowning bar center -->
      {halo(400, 128, 92, pal["accent"], 0.5, 0.18)}
      <circle cx="400" cy="128" r="126" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="6 9" opacity="0.4"/>
      <!-- Athlete head & shoulders triumphant above bar -->
      {figure(400, 102, pal["accent"], 0.78)}
      {star4(400, 48, 14, pal["cream"])}
    ''')


def _s175_07(pal: dict) -> str:
    """Callousing the Mind: runner striding uphill through rain with layered armor halo."""
    rain = "".join(
        f'<line x1="{96 + i * 68}" y1="{58 + (i % 3) * 32}" x2="{68 + i * 68}" y2="{132 + (i % 3) * 32}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.28" stroke-linecap="round"/>'
        for i in range(10)
    )
    return wrap_svg(f'''
      {rain}
      <!-- Uphill diagonal terrain slope -->
      <polygon points="40,398 760,248 760,416 40,416" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Concentric layered diamond mind-armor halo framing uphill runner -->
      <g transform="translate(408, 198)">
        <polygon points="0,-136 136,0 0,136 -136,0" fill="{pal["accent"]}" fill-opacity="0.08" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <polygon points="0,-96 96,0 0,96 -96,0" fill="{pal["accent"]}" fill-opacity="0.14" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <polygon points="0,-58 58,0 0,58 -58,0" fill="{pal["accent"]}" fill-opacity="0.24" stroke="{pal["accent"]}" stroke-width="3"/>
      </g>
      <!-- Runner figure striding uphill -->
      <g transform="translate(408, 224) rotate(-11)">
        {figure(0, -64, pal["cream"], 0.8)}
      </g>
      {star4(668, 108, 13, pal["accent"])}
    ''')


SCENES_BY_BOOK = {
    80: [
        _s080_01, _s080_02, _s080_03, _s080_04, _s080_05,
        _s080_06, _s080_07, _s080_08, _s080_09, _s080_10,
    ],
    100: [
        _s100_01, _s100_02, _s100_03, _s100_04, _s100_05,
        _s100_06, _s100_07,
    ],
    117: [
        _s117_01, _s117_02, _s117_03, _s117_04, _s117_05,
        _s117_06, _s117_07,
    ],
    137: [
        _s137_01, _s137_02, _s137_03, _s137_04, _s137_05,
        _s137_06, _s137_07,
    ],
    155: [
        _s155_01, _s155_02, _s155_03, _s155_04, _s155_05,
        _s155_06, _s155_07,
    ],
    175: [
        _s175_01, _s175_02, _s175_03, _s175_04, _s175_05,
        _s175_06, _s175_07,
    ],
}
