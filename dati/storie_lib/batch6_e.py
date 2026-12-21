"""Bespoke editorial 16:9 SVG story scenes for books 209-216 (56 scenes total)."""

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


# =============================================================================
# BOOK 209 — Cal Newport (Slow Productivity)
# =============================================================================

def _s209_01(pal: dict) -> str:
    """Busyness vs output: swirling chat noise vs single monumental pillar."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- Left: frantic chat bubbles & exhausted zigzag -->
      <g opacity="0.72">
        <circle cx="212" cy="186" r="106" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.4"/>
        <rect x="88" y="96" width="118" height="46" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="110" y1="119" x2="184" y2="119" stroke="{pal["cream"]}" stroke-width="4" opacity="0.38" stroke-linecap="round"/>
        <rect x="224" y="132" width="110" height="44" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="246" y1="154" x2="312" y2="154" stroke="{pal["cream"]}" stroke-width="4" opacity="0.38" stroke-linecap="round"/>
        <rect x="114" y="200" width="132" height="48" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="138" y1="224" x2="220" y2="224" stroke="{pal["cream"]}" stroke-width="4" opacity="0.38" stroke-linecap="round"/>
        <circle cx="304" cy="242" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="304,228 304,242 316,248" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.5"/>
        <polyline points="82,318 124,296 156,334 198,292 232,338 276,304 328,332" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
      <!-- Right: single glowing monumental pillar -->
      {halo(598, 178, 118, pal["accent"], 0.42, 0.14)}
      <rect x="520" y="346" width="156" height="24" rx="4" fill="{pal["soft"]}"/>
      <rect x="542" y="128" width="112" height="218" rx="8" fill="{pal["cream"]}"/>
      <rect x="562" y="152" width="14" height="170" rx="4" fill="{pal["shadow"]}" opacity="0.22"/>
      <rect x="591" y="152" width="14" height="170" rx="4" fill="{pal["shadow"]}" opacity="0.22"/>
      <rect x="620" y="152" width="14" height="170" rx="4" fill="{pal["shadow"]}" opacity="0.22"/>
      <rect x="528" y="110" width="140" height="20" rx="5" fill="{pal["accent"]}"/>
      {checkmark(598, 76, 22, pal["accent"], pal["cream"])}
      {star4(490, 124, 10, pal["accent"])}
      {star4(706, 138, 12, pal["cream"])}
    ''')


def _s209_02(pal: dict) -> str:
    """Do fewer things together: 7 tangled cards vs 2-3 focused tracks + queue tray."""
    tangled = [
        (84, 96, -8), (164, 88, 6), (242, 106, -5),
        (110, 176, 10), (206, 184, -9), (96, 258, -4), (218, 266, 7),
    ]
    cards_left = "".join(
        f'<g transform="translate({x},{y}) rotate({r})">'
        f'<rect width="98" height="58" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>'
        f'<line x1="16" y1="22" x2="76" y2="22" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>'
        f'<line x1="16" y1="38" x2="54" y2="38" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>'
        f'</g>'
        for x, y, r in tangled
    )
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      {split_divider(pal, 384, True)}
      <!-- Left: 7 tangled overlapping cards -->
      <g opacity="0.78">
        <path d="M 120 124 Q 200 220 264 134 T 164 286" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.55"/>
        {cards_left}
      </g>
      <!-- Right: 3 clean active bars finishing smoothly -->
      {halo(576, 166, 114, pal["accent"], 0.35, 0.12)}
      <g>
        <rect x="444" y="88" width="268" height="48" rx="12" fill="{pal["cream"]}"/>
        <rect x="462" y="106" width="166" height="12" rx="6" fill="{pal["accent"]}"/>
        {checkmark(680, 112, 16, pal["accent"], pal["cream"])}

        <rect x="444" y="156" width="268" height="48" rx="12" fill="{pal["cream"]}"/>
        <rect x="462" y="174" width="138" height="12" rx="6" fill="{pal["accent"]}"/>
        {checkmark(680, 180, 16, pal["accent"], pal["cream"])}

        <rect x="444" y="224" width="268" height="48" rx="12" fill="{pal["cream"]}" opacity="0.9"/>
        <rect x="462" y="242" width="96" height="12" rx="6" fill="{pal["accent_soft"]}"/>
        <circle cx="680" cy="248" r="10" fill="none" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.5"/>
      </g>
      <!-- Parked queue tray -->
      <rect x="444" y="302" width="268" height="52" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 5"/>
      <rect x="464" y="316" width="48" height="24" rx="5" fill="{pal["muted"]}" opacity="0.55"/>
      <rect x="524" y="316" width="48" height="24" rx="5" fill="{pal["muted"]}" opacity="0.45"/>
      <rect x="584" y="316" width="48" height="24" rx="5" fill="{pal["muted"]}" opacity="0.35"/>
      <rect x="644" y="316" width="48" height="24" rx="5" fill="{pal["muted"]}" opacity="0.25"/>
    ''')


def _s209_03(pal: dict) -> str:
    """Work at a natural pace: seasonal sun/moon arc over winding hills and walking path."""
    return wrap_svg(f'''
      <!-- Sky arc rhythm -->
      <path d="M 110 262 A 290 212 0 0 1 690 262" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 10" opacity="0.28"/>
      <!-- Radiant sun on left rise -->
      {halo(248, 122, 68, pal["accent"], 0.45, 0.16)}
      <circle cx="248" cy="122" r="32" fill="{pal["accent"]}"/>
      <!-- Calm crescent moon on right descent -->
      <g transform="translate(558, 126)">
        <circle cx="0" cy="0" r="28" fill="{pal["cream"]}" opacity="0.9"/>
        <circle cx="12" cy="-8" r="24" fill="{pal["bg_mid"]}"/>
      </g>
      <!-- Rolling horizon hills -->
      <path d="M 40 318 Q 210 210 400 282 T 760 250 L 760 416 L 40 416 Z" fill="{pal["shadow"]}" opacity="0.72"/>
      <path d="M 40 348 Q 220 278 420 330 T 760 302 L 760 416 L 40 416 Z" fill="{pal["soft"]}" opacity="0.52"/>
      <!-- Serene winding path -->
      <path d="M 380 416 Q 438 358 362 322 Q 302 292 418 264 Q 492 246 476 226" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.82"/>
      <!-- Sprouting glowing seed at quiet crest -->
      <line x1="476" y1="226" x2="476" y2="196" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="464" cy="202" rx="12" ry="6" transform="rotate(-30 464 202)" fill="{pal["accent"]}"/>
      <ellipse cx="488" cy="198" rx="12" ry="6" transform="rotate(30 488 198)" fill="{pal["cream"]}"/>
      <!-- Strolling small figure -->
      <g transform="translate(362, 266) scale(0.45)">
        {figure(0, 0, pal["cream"], 1.0)}
      </g>
      {star4(400, 74, 10, pal["cream"])}
      {star4(642, 92, 8, pal["accent"])}
    ''')


def _s209_04(pal: dict) -> str:
    """Cap what you start: clean gate holding active slots while extras wait outside."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Waiting queue outside on left -->
      <g opacity="0.65">
        <rect x="66" y="214" width="66" height="46" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="66,216 99,240 132,216" fill="none" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="148" y="214" width="66" height="46" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="148,216 181,240 214,216" fill="none" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="230" y="214" width="66" height="46" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="230,216 263,240 296,216" fill="none" stroke="{pal["muted"]}" stroke-width="2"/>
        <line x1="66" y1="292" x2="310" y2="292" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 8"/>
      </g>
      <!-- Solid glowing cap gate barrier -->
      <rect x="336" y="88" width="22" height="278" rx="8" fill="{pal["accent"]}"/>
      <circle cx="347" cy="88" r="18" fill="{pal["cream"]}"/>
      <circle cx="347" cy="88" r="7" fill="{pal["accent"]}"/>
      <line x1="347" y1="126" x2="347" y2="346" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.45"/>
      <!-- Right calm bounded container holding exactly 3 active orbs -->
      <rect x="404" y="122" width="328" height="206" rx="20" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {halo(472, 225, 42, pal["accent"], 0.4, 0.14)}
      <circle cx="472" cy="225" r="28" fill="{pal["accent"]}"/>
      {halo(568, 225, 42, pal["accent"], 0.4, 0.14)}
      <circle cx="568" cy="225" r="28" fill="{pal["accent"]}"/>
      {halo(664, 225, 42, pal["accent"], 0.4, 0.14)}
      <circle cx="664" cy="225" r="28" fill="{pal["cream"]}"/>
      <!-- Overhead capacity arc -->
      <path d="M 424 102 Q 568 62 712 102" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" opacity="0.72"/>
    ''')


def _s209_05(pal: dict) -> str:
    """Slow timeless craft (Jane Austen): cozy cottage silhouette, lamp halo, open book."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Subtle radiating timeless rings behind house -->
      <circle cx="400" cy="224" r="196" fill="none" stroke="{pal["cream"]}" stroke-width="1.4" stroke-dasharray="6 10" opacity="0.18"/>
      <circle cx="400" cy="224" r="154" fill="none" stroke="{pal["accent"]}" stroke-width="1.6" opacity="0.22"/>
      <!-- Modest cottage outline -->
      <polygon points="196,192 400,66 604,192" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <rect x="234" y="192" width="332" height="178" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Warm glowing lamp halo inside -->
      {halo(400, 266, 98, pal["accent"], 0.45, 0.2)}
      <!-- Open refined leather book centerpiece -->
      <g transform="translate(400, 294)">
        <path d="M -98 -34 Q -50 -48 0 -28 Q 50 -48 98 -34 L 98 34 Q 50 20 0 40 Q -50 20 -98 34 Z" fill="{pal["cream"]}"/>
        <line x1="0" y1="-28" x2="0" y2="40" stroke="{pal["shadow"]}" stroke-width="3"/>
        <line x1="-76" y1="-10" x2="-18" y2="-4" stroke="{pal["shadow"]}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>
        <line x1="-76" y1="8" x2="-18" y2="14" stroke="{pal["shadow"]}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>
        <line x1="18" y1="-4" x2="76" y2="-10" stroke="{pal["shadow"]}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>
        <line x1="18" y1="14" x2="76" y2="8" stroke="{pal["shadow"]}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>
        <!-- Glowing bookmark ribbon -->
        <polygon points="34,-34 50,-38 50,18 42,8 34,18" fill="{pal["accent"]}"/>
      </g>
      <!-- Elegant quill resting beside book -->
      <path d="M 484 268 Q 528 214 532 162 Q 492 192 484 268 Z" fill="{pal["accent"]}" opacity="0.9"/>
      <line x1="484" y1="268" x2="468" y2="294" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      {star4(328, 206, 9, pal["cream"])}
      {star4(472, 162, 11, pal["accent"])}
    ''')


def _s209_06(pal: dict) -> str:
    """Deep work ritual: desk with coffee mug, open notebook, clock, shielding arc."""
    return wrap_svg(f'''
      {floor_band(pal, 342)}
      <!-- Protective ritual dome halo -->
      <path d="M 118 342 A 282 260 0 0 1 682 342" fill="{pal["accent"]}" opacity="0.08"/>
      <path d="M 118 342 A 282 260 0 0 1 682 342" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="10 8" opacity="0.58"/>
      <!-- Analog wall clock centered high -->
      <circle cx="400" cy="128" r="46" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="400" cy="128" r="6" fill="{pal["accent"]}"/>
      <line x1="400" y1="128" x2="400" y2="96" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="400" y1="128" x2="424" y2="140" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Desk surface -->
      <rect x="132" y="324" width="536" height="18" rx="6" fill="{pal["cream"]}"/>
      <!-- Left: steaming coffee cup -->
      <g transform="translate(226, 250)">
        <path d="M -28 0 L 28 0 L 22 68 Q 20 74 10 74 L -10 74 Q -20 74 -22 68 Z" fill="{pal["accent"]}"/>
        <path d="M 26 14 Q 48 14 48 30 Q 48 46 24 46" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
        <path d="M -10 -12 Q -18 -30 -8 -44" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.65"/>
        <path d="M 10 -14 Q 2 -32 12 -46" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.65"/>
      </g>
      <!-- Center: crisp open notebook -->
      <rect x="308" y="274" width="184" height="50" rx="6" fill="{pal["cream"]}"/>
      <line x1="400" y1="274" x2="400" y2="324" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="326" y1="294" x2="382" y2="294" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.4"/>
      <line x1="418" y1="294" x2="474" y2="294" stroke="{pal["shadow"]}" stroke-width="3" opacity="0.4"/>
      <!-- Right: hourglass end-of-session cue -->
      <g transform="translate(572, 240)">
        <rect x="-26" y="0" width="52" height="8" rx="3" fill="{pal["cream"]}"/>
        <rect x="-26" y="76" width="52" height="8" rx="3" fill="{pal["cream"]}"/>
        <polygon points="-20,8 20,8 0,42" fill="{pal["accent"]}" opacity="0.45"/>
        <polygon points="0,42 -20,76 20,76" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s209_07(pal: dict) -> str:
    """Realistic schedule: tight redlining bar crashing vs cushioned calm bar finishing early."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Shared deadline vertical marker -->
      <line x1="590" y1="54" x2="590" y2="370" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="7 7" opacity="0.5"/>
      <polygon points="590,54 622,68 590,82" fill="{pal["accent"]}"/>
      <!-- Top lane: fragile tight bar overflowing past crash -->
      <g opacity="0.72">
        <rect x="86" y="128" width="628" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="96" y="136" width="440" height="28" rx="6" fill="{pal["muted"]}"/>
        <polyline points="536,150 554,132 572,166 590,136 608,162 630,144" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
        <line x1="654" y1="136" x2="682" y2="164" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="682" y1="136" x2="654" y2="164" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Bottom lane: generous realistic bar with buffer cushion & early check -->
      {halo(590, 272, 68, pal["accent"], 0.35, 0.14)}
      <rect x="86" y="250" width="628" height="48" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="96" y="258" width="384" height="32" rx="8" fill="{pal["cream"]}"/>
      <rect x="488" y="258" width="96" height="32" rx="8" fill="{pal["accent"]}" opacity="0.48"/>
      {checkmark(590, 274, 24, pal["accent"], pal["cream"])}
      <!-- Gentle calm tick marks -->
      {"".join(f'<line x1="{x}" y1="322" x2="{x}" y2="338" stroke="{pal["cream"]}" stroke-width="2" opacity="0.35"/>' for x in range(110, 710, 80))}
    ''')


# =============================================================================
# BOOK 210 — Ryder Carroll (Bullet Journal)
# =============================================================================

def _s210_01(pal: dict) -> str:
    """Use paper to clear the mind: buzzing phone vs serene dot-grid notebook & pen."""
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="1.8" fill="{pal["muted"]}" opacity="0.42"/>'
        for x in range(474, 694, 26)
        for y in range(122, 336, 26)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 396, True)}
      <!-- Left: phone vibrating with notification bursts -->
      <g transform="translate(148, 108)" opacity="0.78">
        <rect x="0" y="0" width="114" height="218" rx="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <rect x="14" y="24" width="86" height="162" rx="6" fill="{pal["bg_mid"]}"/>
        <circle cx="96" cy="18" r="14" fill="{pal["accent"]}"/>
        <circle cx="-12" cy="76" r="11" fill="{pal["muted"]}"/>
        <circle cx="122" cy="108" r="12" fill="{pal["accent_soft"]}"/>
        <circle cx="-10" cy="152" r="9" fill="{pal["muted"]}"/>
        <line x1="-26" y1="38" x2="-40" y2="26" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5" stroke-linecap="round"/>
        <line x1="140" y1="54" x2="156" y2="42" stroke="{pal["cream"]}" stroke-width="3" opacity="0.5" stroke-linecap="round"/>
      </g>
      <!-- Right: open dot-grid notebook with minimal clean pen -->
      {halo(584, 224, 128, pal["accent"], 0.35, 0.12)}
      <rect x="448" y="96" width="272" height="256" rx="14" fill="{pal["cream"]}"/>
      {dots}
      <!-- Minimal bullet symbols -->
      <circle cx="486" cy="148" r="5" fill="{pal["shadow"]}"/>
      <line x1="508" y1="148" x2="628" y2="148" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.68"/>
      <circle cx="486" cy="196" r="6" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="508" y1="196" x2="610" y2="196" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.68"/>
      <line x1="480" y1="244" x2="492" y2="244" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="508" y1="244" x2="646" y2="244" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.5"/>
      <!-- Sleek angled pen -->
      <g transform="translate(626, 266) rotate(-32)">
        <polygon points="0,0 18,-7 18,7" fill="{pal["shadow"]}"/>
        <rect x="18" y="-7" width="96" height="14" rx="2" fill="{pal["accent"]}"/>
        <rect x="114" y="-7" width="16" height="14" rx="3" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s210_02(pal: dict) -> str:
    """Separate tasks, events, notes: dense text wall vs crisp symbol-coded lines."""
    return wrap_svg(f'''
      <!-- Open journal spread -->
      <rect x="92" y="68" width="616" height="314" rx="14" fill="{pal["cream"]}"/>
      <line x1="400" y1="68" x2="400" y2="382" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.35"/>
      <!-- Left page: dense exhausting wall of wavy lines -->
      <g opacity="0.45">
        {"".join(f'<line x1="126" y1="{y}" x2="{362 if i % 2 == 0 else 338}" y2="{y}" stroke="{pal["shadow"]}" stroke-width="7" stroke-linecap="round"/>' for i, y in enumerate(range(118, 342, 24)))}
      </g>
      <!-- Right page: clean categorized rows (dot, circle, dash) -->
      {halo(552, 224, 126, pal["accent"], 0.3, 0.1)}
      <!-- Task bullets -->
      <circle cx="446" cy="126" r="7" fill="{pal["accent"]}"/>
      <line x1="472" y1="126" x2="646" y2="126" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="446" cy="168" r="7" fill="{pal["accent"]}"/>
      <line x1="472" y1="168" x2="616" y2="168" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Event bullets -->
      <circle cx="446" cy="224" r="8" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="472" y1="224" x2="634" y2="224" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="446" cy="266" r="8" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="472" y1="266" x2="594" y2="266" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Note bullets -->
      <line x1="436" y1="322" x2="456" y2="322" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="472" y1="322" x2="652" y2="322" stroke="{pal["shadow"]}" stroke-width="6" stroke-linecap="round" opacity="0.58"/>
    ''')


def _s210_03(pal: dict) -> str:
    """Mindful migration: dropping dead tasks, moving vital ones to fresh page."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Old left page -->
      <rect x="108" y="96" width="194" height="248" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="134" y="130" width="142" height="26" rx="6" fill="{pal["accent"]}"/>
      <rect x="134" y="176" width="142" height="26" rx="6" fill="{pal["accent"]}"/>
      <rect x="134" y="232" width="142" height="24" rx="6" fill="{pal["muted"]}" opacity="0.45"/>
      <line x1="130" y1="244" x2="280" y2="244" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <rect x="134" y="274" width="142" height="24" rx="6" fill="{pal["muted"]}" opacity="0.35"/>
      <line x1="130" y1="286" x2="280" y2="286" stroke="{pal["cream"]}" stroke-width="3" opacity="0.65"/>
      <!-- Curved migration arrows carrying vital blocks -->
      <path d="M 284 143 Q 400 72 496 143" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="502,147 480,148 492,128" fill="{pal["accent"]}"/>
      <path d="M 284 189 Q 396 138 496 189" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>
      <polygon points="502,193 482,195 492,175" fill="{pal["accent"]}"/>
      <!-- Dropped clutter falling neatly into small basket below center -->
      <path d="M 294 256 Q 368 278 394 316" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <polygon points="366,326 426,326 416,374 376,374" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Fresh clean right page -->
      {halo(595, 220, 114, pal["accent"], 0.35, 0.12)}
      <rect x="498" y="96" width="194" height="248" rx="12" fill="{pal["cream"]}"/>
      <rect x="524" y="130" width="142" height="26" rx="6" fill="{pal["accent"]}"/>
      <rect x="524" y="176" width="142" height="26" rx="6" fill="{pal["accent"]}"/>
      {checkmark(595, 274, 24, pal["accent"], pal["cream"])}
    ''')


def _s210_04(pal: dict) -> str:
    """Create an index instead of rigid empty tabs."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 396, True)}
      <!-- Left: rigid tabbed sections (wasted blank vs overflowing) -->
      <g transform="translate(86, 106)" opacity="0.78">
        <rect x="0" y="0" width="218" height="224" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="218" y="20" width="28" height="44" rx="5" fill="{pal["muted"]}"/>
        <rect x="218" y="84" width="28" height="44" rx="5" fill="{pal["accent_soft"]}"/>
        <rect x="218" y="148" width="28" height="44" rx="5" fill="{pal["muted"]}"/>
        <!-- Top empty compartment -->
        <rect x="18" y="18" width="182" height="48" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 5"/>
        <!-- Middle bursting lines -->
        <line x1="20" y1="90" x2="206" y2="90" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="20" y1="106" x2="232" y2="106" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="20" y1="122" x2="220" y2="122" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <!-- Bottom empty compartment -->
        <rect x="18" y="150" width="182" height="52" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 5"/>
      </g>
      <!-- Right: clean index sheet connecting smoothly to growing pages -->
      <g transform="translate(454, 106)">
        <rect x="0" y="0" width="118" height="224" rx="10" fill="{pal["cream"]}"/>
        <rect x="18" y="26" width="82" height="10" rx="5" fill="{pal["accent"]}"/>
        <line x1="18" y1="68" x2="96" y2="68" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.7"/>
        <line x1="18" y1="114" x2="96" y2="114" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.7"/>
        <line x1="18" y1="160" x2="96" y2="160" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round" opacity="0.7"/>
        <!-- Graceful connector arcs to sequential pages -->
        <path d="M 118 68 Q 148 56 170 42" fill="none" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <path d="M 118 114 Q 148 114 170 114" fill="none" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <path d="M 118 160 Q 148 172 170 186" fill="none" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <!-- Stack of evenly filled pages -->
        <rect x="172" y="16" width="96" height="54" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
        <rect x="172" y="88" width="96" height="54" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="172" y="160" width="96" height="54" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      </g>
    ''')


def _s210_05(pal: dict) -> str:
    """Brief morning and evening review: rising sun check & calm evening moon check."""
    return wrap_svg(f'''
      {floor_band(pal, 360)}
      {split_divider(pal, 400, False)}
      <!-- Left half: Morning horizon rising sun -->
      <path d="M 134 226 A 84 84 0 0 1 302 226 Z" fill="{pal["accent"]}"/>
      <line x1="86" y1="226" x2="350" y2="226" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.5"/>
      <line x1="218" y1="112" x2="218" y2="128" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="142" y1="142" x2="154" y2="154" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="294" y1="142" x2="282" y2="154" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Open crisp morning notebook -->
      <rect x="148" y="256" width="140" height="84" rx="8" fill="{pal["cream"]}"/>
      <circle cx="176" cy="282" r="5" fill="{pal["accent"]}"/>
      <line x1="194" y1="282" x2="266" y2="282" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="176" cy="312" r="5" fill="{pal["accent"]}"/>
      <line x1="194" y1="312" x2="250" y2="312" stroke="{pal["shadow"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Right half: Evening calm crescent moon -->
      <g transform="translate(584, 168)">
        {halo(0, 0, 74, pal["cream"], 0.25, 0.08)}
        <circle cx="0" cy="0" r="46" fill="{pal["cream"]}"/>
        <circle cx="18" cy="-14" r="40" fill="{pal["bg_mid"]}"/>
      </g>
      {star4(498, 128, 10, pal["accent"])}
      {star4(668, 118, 8, pal["cream"])}
      <!-- Evening closed/checked journal -->
      <rect x="514" y="256" width="140" height="84" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {checkmark(584, 298, 22, pal["accent"], pal["cream"])}
    ''')


def _s210_06(pal: dict) -> str:
    """Protect the list from clutter: faded rainbow markers vs single sleek minimalist pen."""
    markers = [(108, 120), (144, 104), (180, 128), (216, 98), (252, 122), (288, 112)]
    m_svg = "".join(
        f'<rect x="{x}" y="{y}" width="20" height="196" rx="6" fill="{pal["muted"]}" opacity="0.38"/>'
        f'<rect x="{x + 2}" y="{y - 18}" width="16" height="22" rx="4" fill="{pal["muted"]}" opacity="0.58"/>'
        for x, y in markers
    )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 396, True)}
      <!-- Left: distracting decorative markers & stickers -->
      <g opacity="0.72">
        {m_svg}
        <line x1="88" y1="92" x2="322" y2="338" stroke="{pal["cream"]}" stroke-width="3" opacity="0.45"/>
      </g>
      <!-- Right: clean airy sheet with one bold minimalist pen -->
      {halo(586, 222, 126, pal["accent"], 0.35, 0.12)}
      <rect x="470" y="96" width="232" height="248" rx="14" fill="{pal["cream"]}"/>
      <circle cx="508" cy="148" r="5" fill="{pal["shadow"]}"/>
      <line x1="528" y1="148" x2="660" y2="148" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="508" cy="190" r="5" fill="{pal["shadow"]}"/>
      <line x1="528" y1="190" x2="634" y2="190" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="508" cy="232" r="5" fill="{pal["accent"]}"/>
      <line x1="528" y1="232" x2="612" y2="232" stroke="{pal["shadow"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Single iconic diagonal pen -->
      <g transform="translate(498, 294) rotate(-24)">
        <polygon points="-24,0 0,-10 0,10" fill="{pal["shadow"]}"/>
        <rect x="0" y="-10" width="166" height="20" rx="4" fill="{pal["accent"]}"/>
        <rect x="166" y="-10" width="24" height="20" rx="4" fill="{pal["shadow"]}"/>
      </g>
    ''')


def _s210_07(pal: dict) -> str:
    """Break big goals into small concrete bricks forming an easy staircase."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Left: giant heavy boulder -->
      <polygon points="88,370 112,216 196,154 294,196 312,370" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <line x1="154" y1="226" x2="218" y2="278" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <line x1="218" y1="278" x2="256" y2="246" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <!-- Splitting arrow -->
      <line x1="336" y1="264" x2="404" y2="264" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="416,264 394,250 394,278" fill="{pal["accent"]}"/>
      <!-- Right: ascending staircase of crisp small glowing bricks -->
      {halo(646, 134, 64, pal["accent"], 0.42, 0.14)}
      <rect x="438" y="326" width="54" height="44" rx="6" fill="{pal["cream"]}"/>
      <rect x="502" y="280" width="54" height="44" rx="6" fill="{pal["cream"]}"/>
      <rect x="566" y="234" width="54" height="44" rx="6" fill="{pal["accent_soft"]}"/>
      <rect x="630" y="188" width="54" height="44" rx="6" fill="{pal["accent"]}"/>
      <rect x="502" y="326" width="182" height="44" rx="6" fill="{pal["shadow"]}" opacity="0.5"/>
      {checkmark(657, 134, 22, pal["accent"], pal["cream"])}
      {star4(456, 266, 9, pal["cream"])}
      {star4(592, 182, 11, pal["accent"])}
    ''')


# =============================================================================
# BOOK 211 — Barbara Oakley (A Mind for Numbers)
# =============================================================================

def _s211_01(pal: dict) -> str:
    """Focused beam vs diffuse mode (Edison/Dalí dropping key & sparking insight)."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- Left: tight narrow spotlight focus beam -->
      <circle cx="196" cy="128" r="34" fill="{pal["cream"]}"/>
      <polygon points="196,158 148,368 244,368" fill="{pal["accent"]}" opacity="0.22"/>
      <rect x="166" y="324" width="60" height="44" rx="6" fill="{pal["accent"]}"/>
      <line x1="196" y1="162" x2="196" y2="316" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <!-- Right: wide relaxed constellation + falling brass key -->
      {halo(598, 174, 134, pal["accent"], 0.3, 0.1)}
      <path d="M 508 168 Q 558 92 642 126 T 684 218" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 8" opacity="0.6"/>
      <circle cx="516" cy="164" r="10" fill="{pal["cream"]}"/>
      <circle cx="598" cy="108" r="13" fill="{pal["accent"]}"/>
      <circle cx="678" cy="158" r="10" fill="{pal["cream"]}"/>
      <line x1="516" y1="164" x2="598" y2="108" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <line x1="598" y1="108" x2="678" y2="158" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <!-- Minimal falling key -->
      <g transform="translate(598, 258) rotate(32)">
        <circle cx="0" cy="0" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="7"/>
        <line x1="18" y1="0" x2="68" y2="0" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
        <line x1="48" y1="0" x2="48" y2="14" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="62" y1="0" x2="62" y2="18" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      </g>
      <circle cx="598" cy="368" r="6" fill="{pal["accent"]}"/>
      <path d="M 564 368 A 34 12 0 0 1 632 368" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.6"/>
    ''')


def _s211_02(pal: dict) -> str:
    """Active recall vs rereading: highlighter book vs closed book + recalled glowing nodes."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- Left: over-highlighted open book -->
      <g transform="translate(96, 148)" opacity="0.72">
        <rect x="0" y="0" width="212" height="148" rx="10" fill="{pal["cream"]}" opacity="0.88"/>
        <line x1="106" y1="0" x2="106" y2="148" stroke="{pal["shadow"]}" stroke-width="3"/>
        <rect x="20" y="32" width="68" height="16" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <rect x="20" y="64" width="62" height="16" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <rect x="20" y="96" width="68" height="16" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <rect x="124" y="32" width="68" height="16" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <rect x="124" y="64" width="62" height="16" rx="4" fill="{pal["accent"]}" opacity="0.65"/>
        <!-- Dim dashed fading loop above -->
        <path d="M 64 -34 A 42 42 0 1 1 148 -34" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6"/>
      </g>
      <!-- Right: closed book beneath glowing active-recall sheet -->
      <rect x="492" y="294" width="208" height="32" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {halo(596, 178, 108, pal["accent"], 0.4, 0.14)}
      <rect x="504" y="88" width="184" height="186" rx="12" fill="{pal["cream"]}"/>
      <circle cx="552" cy="146" r="14" fill="{pal["accent"]}"/>
      <circle cx="640" cy="146" r="14" fill="{pal["accent"]}"/>
      <circle cx="596" cy="216" r="16" fill="{pal["accent"]}"/>
      <line x1="552" y1="146" x2="640" y2="146" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="552" y1="146" x2="596" y2="216" stroke="{pal["shadow"]}" stroke-width="3"/>
      <line x1="640" y1="146" x2="596" y2="216" stroke="{pal["shadow"]}" stroke-width="3"/>
      {checkmark(674, 96, 20, pal["accent"], pal["cream"])}
    ''')


def _s211_03(pal: dict) -> str:
    """Chunking: scattered loose tiles locking into one smooth cohesive rotating gear."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Left: scattered loose building blocks -->
      <rect x="92" y="120" width="48" height="48" rx="8" fill="{pal["muted"]}" transform="rotate(-14 116 144)"/>
      <rect x="172" y="96" width="44" height="44" rx="8" fill="{pal["cream"]}" opacity="0.7" transform="rotate(12 194 118)"/>
      <rect x="128" y="216" width="52" height="40" rx="8" fill="{pal["accent_soft"]}" transform="rotate(8 154 236)"/>
      <rect x="218" y="192" width="46" height="46" rx="8" fill="{pal["muted"]}" transform="rotate(-10 241 215)"/>
      <rect x="180" y="276" width="44" height="44" rx="8" fill="{pal["cream"]}" opacity="0.65" transform="rotate(16 202 298)"/>
      <!-- Converging guide arrows -->
      <path d="M 284 152 Q 368 164 422 196" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <path d="M 284 268 Q 368 256 422 224" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      <!-- Right: unified sleek golden chunk gearwheel -->
      {halo(562, 214, 134, pal["accent"], 0.42, 0.14)}
      {gear(562, 214, 102, 76, 10, pal["accent"], pal["shadow"], pal["cream"])}
      <circle cx="562" cy="214" r="32" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      {star4(686, 108, 12, pal["cream"])}
      {star4(456, 114, 10, pal["accent"])}
    ''')


def _s211_04(pal: dict) -> str:
    """Pomodoro technique: sleek timer dial with 25-min wedge soothing jagged resistance wave."""
    cx, cy, r = 400, 198, 108
    ang = math.radians(-90 + 150)
    x2 = cx + r * math.cos(ang)
    y2 = cy + r * math.sin(ang)
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Resistance jagged line left fading into smooth golden ribbon right -->
      <polyline points="62,216 96,174 128,254 162,168 196,246 232,196 276,198" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 526 198 Q 594 176 662 198 T 744 198" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Sleek tomato timer dial -->
      {halo(cx, cy, 136, pal["accent"], 0.4, 0.14)}
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- 25-min active wedge -->
      <path d="M {cx} {cy} L {cx} {cy - r + 10} A {r - 10} {r - 10} 0 0 1 {x2:.1f} {y2:.1f} Z" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Top cap / stem -->
      <rect x="{cx - 22}" y="{cy - r - 18}" width="44" height="14" rx="5" fill="{pal["cream"]}"/>
      <circle cx="{cx}" cy="{cy}" r="12" fill="{pal["cream"]}"/>
      <line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s211_05(pal: dict) -> str:
    """Sleep cleans and consolidates: crescent moon ordering messy dots into glowing shelves."""
    return wrap_svg(f'''
      <!-- Night sky moon -->
      <g transform="translate(154, 114)">
        {halo(0, 0, 62, pal["cream"], 0.25, 0.08)}
        <circle cx="0" cy="0" r="38" fill="{pal["cream"]}"/>
        <circle cx="15" cy="-12" r="34" fill="{pal["bg_mid"]}"/>
      </g>
      {star4(248, 86, 9, pal["accent"])}
      {star4(662, 102, 10, pal["cream"])}
      <!-- Floating messy dots rising from left into tidy shelves on right -->
      <g opacity="0.68">
        <circle cx="242" cy="242" r="8" fill="{pal["muted"]}"/>
        <circle cx="288" cy="202" r="10" fill="{pal["cream"]}"/>
        <circle cx="268" cy="284" r="7" fill="{pal["accent_soft"]}"/>
        <circle cx="332" cy="236" r="9" fill="{pal["muted"]}"/>
      </g>
      <path d="M 358 214 Q 416 168 468 188" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <!-- Orderly consolidated glowing rows -->
      <rect x="488" y="136" width="218" height="156" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="536" cy="178" r="11" fill="{pal["accent"]}"/>
      <circle cx="578" cy="178" r="11" fill="{pal["accent"]}"/>
      <circle cx="620" cy="178" r="11" fill="{pal["accent"]}"/>
      <circle cx="662" cy="178" r="11" fill="{pal["cream"]}"/>
      <line x1="522" y1="214" x2="672" y2="214" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.72"/>
      <line x1="522" y1="248" x2="646" y2="248" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Minimal bed silhouette below -->
      {floor_band(pal, 378)}
      <rect x="108" y="330" width="242" height="48" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="122" y="310" width="54" height="22" rx="10" fill="{pal["cream"]}"/>
      <path d="M 178 330 Q 254 294 338 330" fill="{pal["accent"]}" opacity="0.88"/>
    ''')


def _s211_06(pal: dict) -> str:
    """Explain with simple metaphors: water pipe pressure/constriction mirroring circuit."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Top: intuitive cutaway water pipe with pressure piston & narrow constriction -->
      <path d="M 104 128 L 328 128 Q 372 128 386 146 L 414 146 Q 428 128 472 128 L 696 128 L 696 196 L 472 196 Q 428 196 414 178 L 386 178 Q 372 196 328 196 L 104 196 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- Flowing water arrows -->
      <path d="M 150 162 L 328 162" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 358 162 L 442 162" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 472 162 L 642 162" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="660,162 634,146 634,178" fill="{pal["accent"]}"/>
      <!-- Vertical metaphor bridge lines -->
      <line x1="210" y1="208" x2="210" y2="256" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
      <line x1="400" y1="208" x2="400" y2="256" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
      <line x1="590" y1="208" x2="590" y2="256" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
      <!-- Bottom: clean circuit ring -->
      <rect x="148" y="266" width="504" height="72" rx="34" fill="none" stroke="{pal["cream"]}" stroke-width="4.5"/>
      <!-- Resistor zigzag matching narrow pipe -->
      <polyline points="348,266 362,250 378,282 394,250 410,282 426,250 442,266" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
      {halo(400, 266, 54, pal["accent"], 0.35, 0.14)}
      <!-- Glowing battery symbol on left -->
      <rect x="196" y="246" width="12" height="40" rx="4" fill="{pal["accent"]}"/>
      <rect x="218" y="256" width="8" height="20" rx="3" fill="{pal["cream"]}"/>
      <!-- Lightbulb glowing on right -->
      <circle cx="590" cy="266" r="22" fill="{pal["accent"]}"/>
      <circle cx="590" cy="266" r="10" fill="{pal["cream"]}"/>
    ''')


def _s211_07(pal: dict) -> str:
    """Hard start, jump to easy: touch giant block, hop through small blocks, return to unlock."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Tall hard problem block on left -->
      {halo(186, 176, 86, pal["accent"], 0.35, 0.12)}
      <rect x="116" y="106" width="140" height="262" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="144" y="142" width="84" height="16" rx="6" fill="{pal["accent"]}"/>
      <line x1="144" y1="184" x2="212" y2="184" stroke="{pal["cream"]}" stroke-width="4" opacity="0.5"/>
      <line x1="144" y1="208" x2="196" y2="208" stroke="{pal["cream"]}" stroke-width="4" opacity="0.35"/>
      <!-- Curved jump down to easy steps -->
      <path d="M 264 188 Q 344 180 374 282" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <polygon points="378,292 362,272 384,268" fill="{pal["cream"]}"/>
      <!-- Three easy golden stepping blocks -->
      <rect x="348" y="302" width="84" height="66" rx="10" fill="{pal["cream"]}"/>
      <rect x="458" y="274" width="84" height="94" rx="10" fill="{pal["cream"]}"/>
      <rect x="568" y="246" width="84" height="122" rx="10" fill="{pal["accent_soft"]}"/>
      <!-- Loop back high arc bringing glowing solution checkmark to hard block -->
      <path d="M 610 232 Q 446 42 222 108" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="210,112 232,96 234,118" fill="{pal["accent"]}"/>
      {checkmark(186, 286, 26, pal["accent"], pal["cream"])}
    ''')


# =============================================================================
# BOOK 212 — Jeff Sutherland (Scrum)
# =============================================================================

def _s212_01(pal: dict) -> str:
    """Short sprint cycles: rigid 18-month monolith vs iterative circular loops delivering value."""
    loops = [174, 344, 514, 666]
    l_svg = "".join(
        f'<g>'
        f'<circle cx="{cx}" cy="264" r="54" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-dasharray="284 56"/>'
        f'<polygon points="{cx + 50},244 {cx + 66},264 {cx + 42},268" fill="{pal["accent"]}"/>'
        f'<rect x="{cx - 18}" y="246" width="36" height="36" rx="6" fill="{pal["cream"]}"/>'
        f'</g>'
        for cx in loops[:-1]
    )
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Top: brittle long waterfall bar ending in crack -->
      <g opacity="0.68">
        <rect x="108" y="88" width="548" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="116" y="96" width="460" height="28" rx="6" fill="{pal["muted"]}" opacity="0.6"/>
        <line x1="668" y1="88" x2="704" y2="132" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="704" y1="88" x2="668" y2="132" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Bottom: 3 clean glowing sprint loops delivering checkmark -->
      {l_svg}
      <line x1="228" y1="264" x2="290" y2="264" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="4 6" opacity="0.5"/>
      <line x1="398" y1="264" x2="460" y2="264" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="4 6" opacity="0.5"/>
      <line x1="568" y1="264" x2="626" y2="264" stroke="{pal["accent"]}" stroke-width="4"/>
      {halo(666, 264, 58, pal["accent"], 0.45, 0.16)}
      {checkmark(666, 264, 30, pal["accent"], pal["cream"])}
    ''')


def _s212_02(pal: dict) -> str:
    """Daily standup: 4 figures circled tightly around a glowing 3-part center emblem."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Shared tight floor ellipse -->
      <ellipse cx="400" cy="306" rx="236" ry="44" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="7 8" opacity="0.3"/>
      <!-- Center glowing triad (done / next / blocker) -->
      {halo(400, 186, 68, pal["accent"], 0.42, 0.16)}
      <circle cx="400" cy="186" r="38" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="400" cy="166" r="8" fill="{pal["cream"]}"/>
      <circle cx="382" cy="198" r="8" fill="{pal["accent"]}"/>
      <circle cx="418" cy="198" r="8" fill="{pal["accent_soft"]}"/>
      <!-- 4 standing minimalist teammates facing in -->
      {figure(192, 134, pal["cream"], 0.85)}
      {figure(292, 114, pal["accent"], 0.85)}
      {figure(508, 114, pal["accent"], 0.85)}
      {figure(608, 134, pal["cream"], 0.85)}
    ''')


def _s212_03(pal: dict) -> str:
    """Three-column Kanban wall: balanced visible cards flowing cleanly into Done."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Board outer frame -->
      <rect x="108" y="64" width="584" height="292" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Column dividers -->
      <line x1="302" y1="64" x2="302" y2="356" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
      <line x1="498" y1="64" x2="498" y2="356" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.4"/>
      <!-- Column header bars -->
      <rect x="140" y="88" width="130" height="12" rx="5" fill="{pal["muted"]}"/>
      <rect x="334" y="88" width="130" height="12" rx="5" fill="{pal["accent_soft"]}"/>
      <rect x="530" y="88" width="130" height="12" rx="5" fill="{pal["accent"]}"/>
      <!-- Column 1: Backlog cards -->
      <rect x="144" y="128" width="122" height="44" rx="8" fill="{pal["muted"]}" opacity="0.58"/>
      <rect x="144" y="186" width="122" height="44" rx="8" fill="{pal["muted"]}" opacity="0.48"/>
      <rect x="144" y="244" width="122" height="44" rx="8" fill="{pal["muted"]}" opacity="0.38"/>
      <!-- Column 2: Limited WIP (only 2 glowing active cards) -->
      <rect x="338" y="128" width="122" height="52" rx="8" fill="{pal["cream"]}"/>
      <rect x="358" y="148" width="82" height="12" rx="5" fill="{pal["accent"]}"/>
      <rect x="338" y="198" width="122" height="52" rx="8" fill="{pal["cream"]}"/>
      <rect x="358" y="218" width="66" height="12" rx="5" fill="{pal["accent_soft"]}"/>
      <!-- Column 3: Done column with glowing check badges -->
      {halo(595, 224, 96, pal["accent"], 0.35, 0.12)}
      <rect x="534" y="128" width="122" height="44" rx="8" fill="{pal["accent"]}"/>
      {checkmark(632, 150, 12, pal["cream"], pal["accent"])}
      <rect x="534" y="186" width="122" height="44" rx="8" fill="{pal["accent"]}"/>
      {checkmark(632, 208, 12, pal["cream"], pal["accent"])}
      <rect x="534" y="244" width="122" height="44" rx="8" fill="{pal["accent"]}"/>
      {checkmark(632, 266, 12, pal["cream"], pal["accent"])}
    ''')


def _s212_04(pal: dict) -> str:
    """Hidden cost of multitasking: smooth parallel tracks vs tangled crisscrossing threads."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- Left: tangled task switching -->
      <g opacity="0.8">
        <path d="M 78 134 C 148 308, 222 86, 336 286" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 78 214 C 166 78, 214 334, 336 146" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>
        <path d="M 78 294 C 154 202, 250 318, 336 218" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="204" cy="212" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="204" y1="212" x2="204" y2="196" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="204" y1="212" x2="216" y2="218" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Right: clean sequential horizontal bars finishing crisp -->
      {halo(662, 214, 88, pal["accent"], 0.35, 0.12)}
      <rect x="448" y="132" width="204" height="28" rx="14" fill="{pal["cream"]}"/>
      {checkmark(676, 146, 16, pal["accent"], pal["cream"])}
      <rect x="448" y="200" width="204" height="28" rx="14" fill="{pal["cream"]}"/>
      {checkmark(676, 214, 16, pal["accent"], pal["cream"])}
      <rect x="448" y="268" width="204" height="28" rx="14" fill="{pal["accent"]}"/>
      {checkmark(676, 282, 16, pal["cream"], pal["accent"])}
    ''')


def _s212_05(pal: dict) -> str:
    """Spot bottlenecks fast: lifting a heavy gate so bright work cards stream freely."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Flow channel -->
      <line x1="68" y1="234" x2="732" y2="234" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 8" opacity="0.4"/>
      <line x1="68" y1="304" x2="732" y2="304" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 8" opacity="0.4"/>
      <!-- Lifted barrier block hoisted cleanly upward -->
      <path d="M 398 118 L 398 54" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="398,46 384,68 412,68" fill="{pal["accent"]}"/>
      <rect x="366" y="118" width="64" height="84" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="382" y1="138" x2="414" y2="170" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="414" y1="138" x2="382" y2="170" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Streaming glowing work units gliding beneath lifted gate -->
      <rect x="116" y="246" width="68" height="46" rx="8" fill="{pal["cream"]}"/>
      <rect x="220" y="246" width="68" height="46" rx="8" fill="{pal["cream"]}"/>
      <rect x="348" y="246" width="82" height="46" rx="8" fill="{pal["accent"]}"/>
      <rect x="468" y="246" width="82" height="46" rx="8" fill="{pal["accent"]}"/>
      <rect x="588" y="246" width="82" height="46" rx="8" fill="{pal["cream"]}"/>
      <polygon points="718,269 692,252 692,286" fill="{pal["accent"]}"/>
    ''')


def _s212_06(pal: dict) -> str:
    """Sprint retrospective: balanced two-part mirror circle (keep + one small tune)."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Outer circular continuous improvement ring -->
      <circle cx="400" cy="214" r="148" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="12 10" opacity="0.38"/>
      <polygon points="400,66 420,56 418,78" fill="{pal["accent"]}"/>
      <!-- Left card: Keep what worked (glowing check) -->
      <rect x="184" y="136" width="184" height="156" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {halo(276, 214, 52, pal["cream"], 0.35, 0.1)}
      {checkmark(276, 214, 30, pal["cream"], pal["shadow"])}
      <!-- Right card: One small tweak (sleek golden gear) -->
      <rect x="432" y="136" width="184" height="156" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(524, 214, 54, pal["accent"], 0.4, 0.14)}
      {gear(524, 214, 38, 28, 8, pal["accent"], pal["shadow"], pal["cream"])}
      {star4(400, 362, 12, pal["accent"])}
    ''')


def _s212_07(pal: dict) -> str:
    """Team happiness predicts future velocity: rising arc lifted by 3 glowing medallions."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Three foundational well-being orbs -->
      {halo(224, 294, 48, pal["accent"], 0.3, 0.12)}
      <circle cx="224" cy="294" r="30" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 224 307 C 204 294 202 278 214 276 C 220 275 223 279 224 282 C 225 279 228 275 234 276 C 246 278 244 294 224 307 Z" fill="{pal["accent"]}"/>

      {halo(400, 294, 48, pal["accent"], 0.3, 0.12)}
      <circle cx="400" cy="294" r="30" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="400,276 416,284 416,302 400,312 384,302 384,284" fill="{pal["cream"]}"/>

      {halo(576, 294, 48, pal["accent"], 0.3, 0.12)}
      <circle cx="576" cy="294" r="30" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="576,274 588,294 576,314 564,294" fill="{pal["accent"]}"/>
      <!-- Rising future velocity arc above -->
      <path d="M 118 228 Q 348 206 664 92" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <polygon points="684,84 654,78 666,108" fill="{pal["accent"]}"/>
      <circle cx="224" cy="212" r="9" fill="{pal["cream"]}"/>
      <circle cx="400" cy="182" r="9" fill="{pal["cream"]}"/>
      <circle cx="576" cy="126" r="10" fill="{pal["cream"]}"/>
    ''')


# =============================================================================
# BOOK 213 — Kahneman, Sibony, Sunstein (Noise)
# =============================================================================

def _s213_01(pal: dict) -> str:
    """Wherever there is judgment, there is noise: one folder fanning into wild sliders."""
    ys = [108, 152, 206, 256, 304, 344]
    knobs = [242, 650, 316, 560, 174, 608]
    rows = "".join(
        f'<line x1="126" y1="{y}" x2="674" y2="{y}" stroke="{pal["muted"]}" stroke-width="3" opacity="0.45"/>'
        f'<circle cx="{k}" cy="{y}" r="11" fill="{pal["accent"] if i % 2 == 0 else pal["cream"]}"/>'
        for i, (y, k) in enumerate(zip(ys, knobs))
    )
    return wrap_svg(f'''
      <!-- Identical source folder above -->
      <rect x="342" y="34" width="116" height="46" rx="8" fill="{pal["cream"]}"/>
      <rect x="342" y="34" width="44" height="14" rx="4" fill="{pal["accent"]}"/>
      <line x1="400" y1="80" x2="400" y2="108" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <!-- Reference expected center line -->
      <line x1="400" y1="96" x2="400" y2="370" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.32"/>
      <!-- Wide scattered judge evaluations -->
      {rows}
      {floor_band(pal, 382)}
    ''')


def _s213_02(pal: dict) -> str:
    """Noise vs bias: two archery targets (tight cluster off-center vs scattered around center)."""
    def _target(cx: float, cy: float) -> str:
        return (
            f'<circle cx="{cx}" cy="{cy}" r="118" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.8"/>'
            f'<circle cx="{cx}" cy="{cy}" r="14" fill="{pal["accent"]}"/>'
        )
    bias_hits = [(164, 152), (178, 144), (154, 168), (170, 174), (186, 158)]
    noise_hits = [(520, 140), (668, 162), (554, 286), (656, 294), (586, 198), (618, 250)]
    b_svg = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{pal["cream"]}" stroke="{pal["shadow"]}" stroke-width="2"/>' for x, y in bias_hits)
    n_svg = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{pal["accent"]}" stroke="{pal["shadow"]}" stroke-width="2"/>' for x, y in noise_hits)
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- Left: BIAS (consistent error, tight cluster high-left) -->
      {_target(206, 214)}
      {b_svg}
      <!-- Right: NOISE (scattered wildly around bullseye) -->
      {_target(594, 214)}
      {n_svg}
    ''')


def _s213_03(pal: dict) -> str:
    """Occasion noise: courtroom balance scale tilted subtly by mood cloud & coffee cup."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Subtle storm cloud / mood wave over left pan -->
      <g opacity="0.78">
        <path d="M 156 128 Q 156 98 188 98 Q 204 72 238 82 Q 266 84 268 112 Q 284 114 282 132 Z" fill="{pal["muted"]}"/>
        <line x1="196" y1="142" x2="188" y2="158" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="226" y1="142" x2="218" y2="158" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
        <line x1="256" y1="142" x2="248" y2="158" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Bright warm sun over right pan -->
      {halo(584, 112, 42, pal["accent"], 0.4, 0.14)}
      <circle cx="584" cy="112" r="22" fill="{pal["accent"]}"/>
      <!-- Scale stand -->
      <rect x="388" y="138" width="24" height="230" rx="6" fill="{pal["cream"]}"/>
      <rect x="330" y="352" width="140" height="16" rx="6" fill="{pal["cream"]}"/>
      <!-- Tilted beam -->
      <g transform="translate(400, 146) rotate(-11)">
        <rect x="-204" y="-8" width="408" height="16" rx="6" fill="{pal["cream"]}"/>
        <!-- Left heavy pan down -->
        <line x1="-186" y1="8" x2="-186" y2="94" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M -234 94 L -138 94 Q -152 128 -186 128 Q -220 128 -234 94 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Right light pan up -->
        <line x1="186" y1="8" x2="186" y2="94" stroke="{pal["cream"]}" stroke-width="3"/>
        <path d="M 138 94 L 234 94 Q 220 128 186 128 Q 152 128 138 94 Z" fill="{pal["accent"]}"/>
      </g>
      <circle cx="400" cy="146" r="14" fill="{pal["accent"]}"/>
    ''')


def _s213_04(pal: dict) -> str:
    """Break judgment into independent factors: blinding halo star vs 3 parallel sealed lanes."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 388, True)}
      <!-- Left: blinding halo effect star -->
      {halo(196, 206, 118, pal["accent"], 0.45, 0.22)}
      {star4(196, 206, 78, pal["accent"])}
      <circle cx="196" cy="206" r="18" fill="{pal["cream"]}"/>
      <!-- Right: 3 independent structured lanes combining cleanly -->
      <rect x="434" y="106" width="234" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="448" y="118" width="142" height="20" rx="6" fill="{pal["cream"]}"/>
      <rect x="434" y="178" width="234" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="448" y="190" width="102" height="20" rx="6" fill="{pal["accent_soft"]}"/>
      <rect x="434" y="250" width="234" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="448" y="262" width="176" height="20" rx="6" fill="{pal["accent"]}"/>
      <!-- Converging lines to calm final check -->
      <path d="M 668 128 L 708 200 M 668 200 L 708 200 M 668 272 L 708 200" stroke="{pal["accent"]}" stroke-width="3"/>
      {checkmark(718, 200, 22, pal["accent"], pal["cream"])}
    ''')


def _s213_05(pal: dict) -> str:
    """Crowd average beats anchor: loud megaphone bending arrows vs 5 sealed ballots."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 396, True)}
      <!-- Left: anchor megaphone forcing all listener dots in one slanted line -->
      <polygon points="88,162 152,130 152,214 88,182" fill="{pal["muted"]}"/>
      <rect x="74" y="160" width="18" height="24" rx="4" fill="{pal["muted"]}"/>
      <path d="M 164 148 Q 186 172 164 196" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <circle cx="222" cy="148" r="14" fill="{pal["muted"]}" opacity="0.72"/>
      <circle cx="268" cy="182" r="14" fill="{pal["muted"]}" opacity="0.72"/>
      <circle cx="314" cy="216" r="14" fill="{pal["muted"]}" opacity="0.72"/>
      <line x1="202" y1="132" x2="338" y2="232" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.45"/>
      <!-- Right: 5 independent sealed ballots sliding calmly into golden center -->
      <rect x="448" y="96" width="54" height="36" rx="6" fill="{pal["cream"]}"/>
      <rect x="526" y="76" width="54" height="36" rx="6" fill="{pal["cream"]}"/>
      <rect x="604" y="96" width="54" height="36" rx="6" fill="{pal["cream"]}"/>
      <rect x="478" y="152" width="54" height="36" rx="6" fill="{pal["cream"]}"/>
      <rect x="576" y="152" width="54" height="36" rx="6" fill="{pal["cream"]}"/>
      <path d="M 475 132 L 553 266 M 553 112 L 553 266 M 631 132 L 553 266 M 505 188 L 553 266 M 603 188 L 553 266" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.72"/>
      {halo(553, 290, 56, pal["accent"], 0.45, 0.16)}
      {checkmark(553, 290, 28, pal["accent"], pal["cream"])}
    ''')


def _s213_06(pal: dict) -> str:
    """Compare cases side-by-side instead of isolated floating scores."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Top: vague isolated card floating over ambiguous wave -->
      <g opacity="0.72">
        <rect x="336" y="54" width="128" height="72" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="364" y1="90" x2="436" y2="90" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="158" y1="154" x2="642" y2="154" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 8" opacity="0.5"/>
        <circle cx="300" cy="154" r="9" fill="{pal["muted"]}"/>
        <circle cx="516" cy="154" r="9" fill="{pal["muted"]}"/>
      </g>
      <!-- Bottom: 3 cards ranked clearly on shared baseline ascending -->
      <rect x="148" y="294" width="132" height="82" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="176" y="324" width="76" height="12" rx="5" fill="{pal["muted"]}"/>

      <rect x="334" y="246" width="132" height="130" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="362" y="284" width="76" height="12" rx="5" fill="{pal["cream"]}"/>

      {halo(586, 250, 74, pal["accent"], 0.4, 0.14)}
      <rect x="520" y="198" width="132" height="178" rx="12" fill="{pal["cream"]}"/>
      <rect x="548" y="242" width="76" height="14" rx="5" fill="{pal["accent"]}"/>
      {checkmark(586, 304, 20, pal["accent"], pal["cream"])}
    ''')


def _s213_07(pal: dict) -> str:
    """Decision hygiene: protective clean shield blocking ambient noise dots from pure core."""
    noise_dots = [(134, 134), (178, 224), (146, 312), (222, 96), (656, 128), (628, 246), (668, 308), (584, 98)]
    dots_svg = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{pal["muted"]}" opacity="0.68"/>' for x, y in noise_dots)
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {dots_svg}
      <!-- Protective outer hygiene checklist shield ring -->
      <circle cx="400" cy="212" r="144" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="10 8" opacity="0.5"/>
      <path d="M 400 94 L 516 140 L 516 232 Q 516 312 400 348 Q 284 312 284 232 L 284 140 Z"
            fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
      <!-- Clean inner droplet + checkmark hygiene emblem -->
      {halo(400, 214, 64, pal["accent"], 0.42, 0.16)}
      <path d="M 400 148 Q 446 206 446 238 A 46 46 0 0 1 354 238 Q 354 206 400 148 Z" fill="{pal["cream"]}"/>
      {checkmark(400, 236, 22, pal["accent"], pal["cream"])}
    ''')


# =============================================================================
# BOOK 214 — Charles T. Munger (Poor Charlie's Almanack)
# =============================================================================

def _s214_01(pal: dict) -> str:
    """Latticework of mental models: lone hammer vs rich multi-discipline woven lattice."""
    nodes = [(512, 128), (648, 128), (464, 226), (580, 226), (696, 226), (512, 318), (648, 318)]
    edges = [(0,1),(0,2),(0,3),(1,3),(1,4),(2,3),(3,4),(2,5),(3,5),(3,6),(4,6),(5,6)]
    lines = "".join(
        f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="{pal["accent"]}" stroke-width="3" opacity="0.65"/>'
        for a, b in edges
    )
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="{20 if i == 3 else 13}" fill="{pal["accent"] if i == 3 else pal["cream"]}"/>'
        for i, (x, y) in enumerate(nodes)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 388, True)}
      <!-- Left: lone hammer hovering over a lone nail -->
      <g transform="translate(196, 178) rotate(-32)" opacity="0.78">
        <rect x="-10" y="0" width="20" height="126" rx="6" fill="{pal["muted"]}"/>
        <rect x="-46" y="-22" width="92" height="32" rx="6" fill="{pal["cream"]}"/>
      </g>
      <rect x="206" y="294" width="12" height="82" fill="{pal["muted"]}"/>
      <rect x="192" y="286" width="40" height="10" rx="3" fill="{pal["muted"]}"/>
      <!-- Right: interconnected latticework of mental models -->
      {halo(580, 226, 134, pal["accent"], 0.35, 0.12)}
      {lines}
      {dots}
    ''')


def _s214_02(pal: dict) -> str:
    """Invert, always invert: clear golden path curving cleanly around highlighted pitfall traps."""
    return wrap_svg(f'''
      {floor_band(pal, 382)}
      <!-- Visible highlighted pitfall holes to avoid -->
      <ellipse cx="268" cy="244" rx="56" ry="26" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="248" y1="234" x2="288" y2="254" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="288" y1="234" x2="248" y2="254" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>

      <ellipse cx="486" cy="186" rx="52" ry="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="468" y1="176" x2="504" y2="196" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="504" y1="176" x2="468" y2="196" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>

      <ellipse cx="526" cy="306" rx="48" ry="22" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="510" y1="296" x2="542" y2="316" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="542" y1="296" x2="510" y2="316" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Graceful golden path threading effortlessly around every trap -->
      <path d="M 88 294 Q 168 158 294 146 Q 388 138 394 268 Q 400 338 564 246 Q 634 206 672 132"
            fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="88" cy="294" r="11" fill="{pal["cream"]}"/>
      {halo(682, 114, 48, pal["accent"], 0.45, 0.16)}
      {checkmark(682, 114, 24, pal["accent"], pal["cream"])}
    ''')


def _s214_03(pal: dict) -> str:
    """Incentives (FedEx night shift): cargo plane, boxes flying onto ramp once rewarded by shift."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Night moon -->
      <g transform="translate(114, 92)">
        <circle cx="0" cy="0" r="28" fill="{pal["cream"]}"/>
        <circle cx="11" cy="-9" r="24" fill="{pal["bg_mid"]}"/>
      </g>
      <!-- Cargo airplane silhouette on right -->
      <path d="M 412 246 L 656 246 L 728 196 L 748 196 L 718 256 L 718 286 L 412 286 Z" fill="{pal["cream"]}"/>
      <polygon points="516,246 574,174 614,174 584,246" fill="{pal["cream"]}" opacity="0.88"/>
      <circle cx="486" cy="298" r="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <circle cx="648" cy="298" r="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      <!-- Conveyor ramp speeding glowing golden packages straight inside -->
      <line x1="122" y1="344" x2="432" y2="274" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <rect x="164" y="286" width="40" height="34" rx="4" fill="{pal["accent"]}" transform="rotate(-12 184 303)"/>
      <rect x="252" y="266" width="40" height="34" rx="4" fill="{pal["accent"]}" transform="rotate(-12 272 283)"/>
      <rect x="336" y="246" width="40" height="34" rx="4" fill="{pal["cream"]}" transform="rotate(-12 356 263)"/>
      <!-- Glowing finish flag cue above plane -->
      <line x1="652" y1="126" x2="652" y2="210" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="652,126 704,142 652,158" fill="{pal["accent"]}"/>
    ''')


def _s214_04(pal: dict) -> str:
    """Circle of competence: bright clear inner domain boundary with warning dashed zone outside."""
    return wrap_svg(f'''
      <!-- Outer danger unknown territory dashed ring -->
      <circle cx="400" cy="224" r="176" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="10 10" opacity="0.5"/>
      <!-- Warning x markers safely outside circle -->
      <line x1="168" y1="118" x2="188" y2="138" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="188" y1="118" x2="168" y2="138" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="612" y1="306" x2="632" y2="326" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="632" y1="306" x2="612" y2="326" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Bright solid circle of competence boundary -->
      {halo(400, 224, 126, pal["accent"], 0.55, 0.16)}
      <circle cx="400" cy="224" r="112" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="6"/>
      <!-- Craftsman compass / steady square emblem inside -->
      <rect x="352" y="176" width="96" height="96" rx="14" fill="{pal["cream"]}"/>
      {checkmark(400, 224, 30, pal["accent"], pal["cream"])}
    ''')


def _s214_05(pal: dict) -> str:
    """Lollapalooza effect: four converging psychological forces combining into intense center."""
    return wrap_svg(f'''
      <!-- Four converging spotlight beams from corners -->
      <polygon points="86,62 144,44 400,224 358,246" fill="{pal["accent"]}" opacity="0.16"/>
      <polygon points="714,62 656,44 400,224 442,246" fill="{pal["cream"]}" opacity="0.14"/>
      <polygon points="86,388 144,406 400,224 358,202" fill="{pal["cream"]}" opacity="0.14"/>
      <polygon points="714,388 656,406 400,224 442,202" fill="{pal["accent"]}" opacity="0.16"/>
      <!-- 4 corner source icons -->
      <circle cx="112" cy="78" r="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="112" y1="68" x2="112" y2="82" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="688" cy="78" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="680" cy="78" r="5" fill="{pal["cream"]}"/>
      <circle cx="696" cy="78" r="5" fill="{pal["cream"]}"/>
      <circle cx="112" cy="372" r="24" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="112,358 124,382 100,382" fill="{pal["cream"]}"/>
      <circle cx="688" cy="372" r="24" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="688,358 702,372 688,386 674,372" fill="{pal["accent"]}"/>
      <!-- Central intense pulsing core -->
      {halo(400, 224, 96, pal["accent"], 0.65, 0.25)}
      <circle cx="400" cy="224" r="46" fill="{pal["accent"]}"/>
      {star4(400, 224, 28, pal["cream"])}
    ''')


def _s214_06(pal: dict) -> str:
    """Great gains are in waiting: uprooted tiny sapling vs lush mature fruit tree across seasons."""
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      {split_divider(pal, 388, True)}
      <!-- Left: impatiently uprooted tiny sapling with restless cycle arrows -->
      <g opacity="0.72">
        <line x1="196" y1="322" x2="196" y2="256" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <ellipse cx="182" cy="252" rx="14" ry="7" transform="rotate(-30 182 252)" fill="{pal["muted"]}"/>
        <ellipse cx="210" cy="252" rx="14" ry="7" transform="rotate(30 210 252)" fill="{pal["muted"]}"/>
        <!-- Exposed dangling roots above ground line -->
        <path d="M 196 322 Q 178 338 164 334 M 196 322 Q 214 342 228 332" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 142 246 A 56 56 0 0 1 250 246" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      </g>
      <!-- Right: tall thriving orchard tree heavy with golden fruit -->
      {halo(592, 168, 128, pal["accent"], 0.35, 0.14)}
      <rect x="574" y="218" width="36" height="138" rx="8" fill="{pal["cream"]}"/>
      <circle cx="592" cy="158" r="78" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="546" cy="176" r="48" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="638" cy="176" r="48" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Glowing golden ripe fruits -->
      <circle cx="562" cy="148" r="11" fill="{pal["accent"]}"/>
      <circle cx="622" cy="138" r="12" fill="{pal["accent"]}"/>
      <circle cx="594" cy="186" r="11" fill="{pal["accent"]}"/>
      <circle cx="544" cy="194" r="9" fill="{pal["accent"]}"/>
      <circle cx="642" cy="192" r="9" fill="{pal["accent"]}"/>
    ''')


def _s214_07(pal: dict) -> str:
    """Earn the right to hold an opinion: steelmanning both opposing sides evenly first."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Left pillar & balanced glowing crystal -->
      <rect x="148" y="246" width="128" height="122" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="212,134 252,188 212,226 172,188" fill="{pal["cream"]}"/>
      <!-- Right pillar & balanced glowing crystal -->
      <rect x="524" y="246" width="128" height="122" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <polygon points="588,134 628,188 588,226 548,188" fill="{pal["accent"]}"/>
      <!-- Shared luminous bridge arch uniting both viewpoints -->
      <path d="M 276 286 Q 400 186 524 286" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="256" y1="188" x2="544" y2="188" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.5"/>
      {halo(400, 118, 44, pal["accent"], 0.45, 0.16)}
      {checkmark(400, 118, 22, pal["accent"], pal["cream"])}
    ''')


# =============================================================================
# BOOK 215 — Julia Galef (The Scout Mindset)
# =============================================================================

def _s215_01(pal: dict) -> str:
    """Soldier vs Scout: shielded defensive stance vs calm binoculars spotting the bending road."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- Left: Soldier hiding behind thick shield blocking incoming data arrows -->
      <g opacity="0.82">
        {figure(164, 152, pal["muted"], 0.88)}
        <path d="M 232 152 L 268 172 L 268 272 Q 268 318 232 332 L 232 152 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="342" y1="188" x2="278" y2="210" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="346" y1="242" x2="278" y2="246" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Right: Scout lens / binoculars illuminating the true winding road ahead -->
      {halo(592, 198, 126, pal["accent"], 0.35, 0.12)}
      <!-- Binoculars circles -->
      <circle cx="514" cy="186" r="36" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <circle cx="586" cy="186" r="36" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <line x1="546" y1="186" x2="554" y2="186" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Clear illuminated horizon road curving safely ahead -->
      <path d="M 464 344 Q 558 292 606 266 T 720 124" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="720" cy="124" r="10" fill="{pal["cream"]}"/>
    ''')


def _s215_02(pal: dict) -> str:
    """The outsider test: fresh doorway perspective spotting declining track & exit pivot."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Left: downward declining graph inside cramped frame -->
      <rect x="86" y="106" width="292" height="224" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <polyline points="118,158 186,184 254,234 334,296" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="316" y1="296" x2="340" y2="296" stroke="{pal["muted"]}" stroke-width="5"/>
      <!-- Center doorway window framing outsider view -->
      <rect x="424" y="88" width="128" height="280" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      {figure(488, 168, pal["accent"], 0.85)}
      <!-- Decisive crisp upward exit pivot arrow pointing right -->
      {halo(662, 168, 66, pal["accent"], 0.45, 0.16)}
      <path d="M 558 228 Q 618 222 666 138" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="678,118 652,134 678,152" fill="{pal["accent"]}"/>
    ''')


def _s215_03(pal: dict) -> str:
    """Don't fuse ideas with identity: ego trapped inside plate vs calm learner adjusting dish."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- Left: figure fused tightly inside cracked bowl/plate halo -->
      <g opacity="0.78">
        <circle cx="204" cy="212" r="96" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="5"/>
        {figure(204, 152, pal["muted"], 0.68)}
        <polyline points="132,146 154,174 142,202" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <polyline points="274,158 256,188 268,214" fill="none" stroke="{pal["cream"]}" stroke-width="3.5"/>
      </g>
      <!-- Right: calm figure standing clearly separate from steaming risotto bowl -->
      {figure(508, 152, pal["cream"], 0.82)}
      {halo(632, 246, 56, pal["accent"], 0.4, 0.14)}
      <path d="M 578 242 L 686 242 Q 674 304 632 304 Q 590 304 578 242 Z" fill="{pal["accent"]}"/>
      <!-- Tiny gentle sparkle/salt droplet adjustment -->
      <circle cx="632" cy="192" r="5" fill="{pal["cream"]}"/>
      <circle cx="620" cy="212" r="4" fill="{pal["cream"]}" opacity="0.8"/>
      <circle cx="644" cy="214" r="4" fill="{pal["cream"]}" opacity="0.8"/>
    ''')


def _s215_04(pal: dict) -> str:
    """Saying 'I was wrong' is a map update: broken bridge detour drawn smoothly in gold."""
    return wrap_svg(f'''
      <!-- Overhead map sheet -->
      <rect x="86" y="68" width="628" height="314" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Winding river -->
      <path d="M 412 68 Q 376 168 424 228 T 396 382" fill="none" stroke="{pal["soft"]}" stroke-width="48" opacity="0.72"/>
      <!-- Old straight dashed path leading to broken gap -->
      <line x1="138" y1="224" x2="352" y2="224" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="10 8"/>
      <line x1="364" y1="204" x2="394" y2="244" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="394" y1="204" x2="364" y2="244" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Updated living golden detour across intact upper bridge -->
      <path d="M 224 224 Q 268 128 398 128 Q 528 128 584 224 L 664 224" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <rect x="374" y="114" width="48" height="28" rx="4" fill="{pal["cream"]}"/>
      {halo(664, 224, 42, pal["accent"], 0.45, 0.16)}
      {checkmark(664, 224, 20, pal["accent"], pal["cream"])}
    ''')


def _s215_05(pal: dict) -> str:
    """Think in probabilities: rigid brittle column cracking vs smooth bell curve gauge."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 396, True)}
      <!-- Left: brittle rigid 100% pillar cracking -->
      <g opacity="0.75">
        <rect x="158" y="106" width="84" height="264" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <polyline points="158,214 196,232 178,258 228,278 242,264" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
        <line x1="176" y1="138" x2="224" y2="138" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      </g>
      <!-- Right: smooth glowing probability distribution curve -->
      {halo(594, 242, 114, pal["accent"], 0.35, 0.12)}
      <path d="M 442 332 C 492 332 522 142 594 142 C 666 142 696 332 746 332" fill="{pal["accent"]}" opacity="0.22"/>
      <path d="M 442 332 C 492 332 522 142 594 142 C 666 142 696 332 746 332" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="442" y1="332" x2="746" y2="332" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Shaded confidence marker -->
      <line x1="594" y1="142" x2="594" y2="332" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      <circle cx="594" cy="142" r="10" fill="{pal["cream"]}"/>
    ''')


def _s215_06(pal: dict) -> str:
    """Listen to criticism: magnifying glass spotting jammed gear past a sharp bubble."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: sharp spiky criticism speech bubble -->
      <polygon points="88,128 242,128 242,202 184,202 148,242 152,202 88,202" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <polyline points="118,164 138,150 156,178 176,152 198,176 216,160" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Calm gaze arrow bypassing ego straight to root cause -->
      <path d="M 264 176 Q 348 164 416 202" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="6 7"/>
      <polygon points="426,208 402,210 412,188" fill="{pal["cream"]}"/>
      <!-- Right: magnifying glass revealing jammed receipt printer gear -->
      {halo(546, 214, 108, pal["accent"], 0.4, 0.14)}
      <circle cx="546" cy="214" r="88" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="6"/>
      <line x1="608" y1="276" x2="676" y2="344" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      {gear(534, 214, 42, 30, 8, pal["accent"], pal["shadow"], pal["cream"])}
      <circle cx="592" cy="186" r="14" fill="{pal["cream"]}"/>
    ''')


def _s215_07(pal: dict) -> str:
    """Double standard check: scale magnifying one newspaper heavily vs shielding its twin."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Balance beam -->
      <rect x="388" y="218" width="24" height="158" rx="6" fill="{pal["cream"]}"/>
      <rect x="328" y="362" width="144" height="14" rx="5" fill="{pal["cream"]}"/>
      <rect x="158" y="214" width="484" height="14" rx="6" fill="{pal["cream"]}"/>
      <!-- Left: card nodded through blindly (dim visor) -->
      <rect x="164" y="102" width="140" height="104" rx="10" fill="{pal["cream"]}" opacity="0.88"/>
      <line x1="188" y1="136" x2="280" y2="136" stroke="{pal["shadow"]}" stroke-width="5" opacity="0.4"/>
      <line x1="188" y1="162" x2="256" y2="162" stroke="{pal["shadow"]}" stroke-width="5" opacity="0.4"/>
      {checkmark(234, 72, 22, pal["muted"], pal["cream"])}
      <!-- Right: identical card scrutinized heavily by glowing magnifying glass -->
      <rect x="496" y="102" width="140" height="104" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="520" y1="136" x2="612" y2="136" stroke="{pal["cream"]}" stroke-width="5" opacity="0.5"/>
      <line x1="520" y1="162" x2="588" y2="162" stroke="{pal["cream"]}" stroke-width="5" opacity="0.5"/>
      {halo(598, 128, 56, pal["accent"], 0.45, 0.16)}
      <circle cx="598" cy="128" r="34" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <line x1="622" y1="152" x2="660" y2="190" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
    ''')


# =============================================================================
# BOOK 216 — Nassim Nicholas Taleb (Skin in the Game)
# =============================================================================

def _s216_01(pal: dict) -> str:
    """Bridge engineers: distant office lamp vs warm tent tucked beneath central arch."""
    return wrap_svg(f'''
      <!-- Distant faint engineer office on far top-left cliff -->
      <rect x="64" y="88" width="66" height="48" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.65"/>
      <circle cx="97" cy="112" r="9" fill="{pal["muted"]}" opacity="0.65"/>
      <!-- Water below bridge -->
      <rect x="0" y="346" width="800" height="104" fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Grand stone arched bridge -->
      <rect x="40" y="196" width="720" height="24" rx="4" fill="{pal["cream"]}"/>
      <path d="M 40 220 L 210 220 A 190 130 0 0 1 590 220 L 760 220 L 760 346 L 590 346 A 190 130 0 0 0 210 346 L 40 346 Z"
            fill="{pal["soft"]}" opacity="0.88"/>
      <!-- Heavy train cars silhouette crossing top -->
      <rect x="274" y="148" width="84" height="44" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="368" y="148" width="84" height="44" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="462" y="148" width="84" height="44" rx="6" fill="{pal["accent"]}"/>
      <!-- Glowing family tent directly under central arch -->
      {halo(400, 304, 68, pal["accent"], 0.48, 0.2)}
      <polygon points="354,344 400,278 446,344" fill="{pal["accent"]}"/>
      <polygon points="388,344 400,308 412,344" fill="{pal["cream"]}"/>
    ''')


def _s216_02(pal: dict) -> str:
    """Asymmetry creates toxic decisions: executive floating up with bonus vs crowd under block."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tilted seesaw beam -->
      <polygon points="382,376 418,376 400,318" fill="{pal["cream"]}"/>
      <g transform="translate(400, 318) rotate(-18)">
        <rect x="-268" y="-9" width="536" height="18" rx="6" fill="{pal["cream"]}"/>
        <!-- High right side: glowing coin balloon rising -->
        <circle cx="212" cy="-78" r="36" fill="{pal["accent"]}"/>
        <circle cx="212" cy="-78" r="14" fill="{pal["cream"]}"/>
        <line x1="212" y1="-42" x2="212" y2="-9" stroke="{pal["accent"]}" stroke-width="3"/>
      </g>
      <!-- Left low side: heavy shadow consequence block pressing on crowd -->
      <rect x="116" y="148" width="134" height="114" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <line x1="183" y1="262" x2="183" y2="306" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 5"/>
      <circle cx="136" cy="348" r="14" fill="{pal["muted"]}"/>
      <circle cx="182" cy="348" r="14" fill="{pal["muted"]}"/>
      <circle cx="228" cy="348" r="14" fill="{pal["muted"]}"/>
    ''')


def _s216_03(pal: dict) -> str:
    """Watch what they do, not what they say: grand podium vs quiet daily umbrella walk."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- Left: fancy podium & loud empty speech waves -->
      <g opacity="0.72">
        <rect x="148" y="246" width="108" height="122" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="132" y="232" width="140" height="18" rx="5" fill="{pal["muted"]}"/>
        <path d="M 154 148 Q 202 104 250 148" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="6 6" opacity="0.5"/>
        <path d="M 134 118 Q 202 68 270 118" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.35"/>
        <!-- Crumpled wrapper trash balls at base -->
        <circle cx="118" cy="356" r="11" fill="{pal["muted"]}" opacity="0.6"/>
        <circle cx="288" cy="354" r="13" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
      <!-- Right: quiet committed figure walking steadily under glowing umbrella in rain -->
      {halo(592, 188, 98, pal["accent"], 0.35, 0.12)}
      <path d="M 508 196 A 84 68 0 0 1 676 196 Z" fill="{pal["accent"]}"/>
      <line x1="592" y1="196" x2="592" y2="274" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      {figure(592, 214, pal["cream"], 0.65)}
      <!-- Gentle rain streaks -->
      <line x1="496" y1="96" x2="486" y2="122" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <line x1="572" y1="78" x2="562" y2="104" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <line x1="654" y1="92" x2="644" y2="118" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.45"/>
      <line x1="692" y1="214" x2="682" y2="240" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.35"/>
    ''')


def _s216_04(pal: dict) -> str:
    """Appearance vs craft: fragile straight blueprint line vs resilient buffered field path."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- Left: brittle straight schematic line cracking at storm cloud -->
      <g opacity="0.72">
        <rect x="86" y="138" width="240" height="162" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <line x1="112" y1="220" x2="298" y2="220" stroke="{pal["muted"]}" stroke-width="5"/>
        <polyline points="204,174 188,214 214,214 196,258" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
      </g>
      <!-- Right: sturdy field road framed by glowing safety margin buffer bands -->
      {halo(592, 224, 114, pal["accent"], 0.35, 0.12)}
      <path d="M 448 256 Q 536 168 616 232 T 736 196" fill="none" stroke="{pal["accent"]}" stroke-width="48" opacity="0.24" stroke-linecap="round"/>
      <path d="M 448 256 Q 536 168 616 232 T 736 196" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      {checkmark(592, 126, 22, pal["accent"], pal["cream"])}
    ''')


def _s216_05(pal: dict) -> str:
    """Courage at your own expense: quiet crowd pointing outward vs bold figure putting own badge forward."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Conference table centerpiece -->
      <rect x="136" y="254" width="528" height="22" rx="8" fill="{pal["cream"]}"/>
      <!-- Left passive pointing silhouettes -->
      <g opacity="0.58">
        {figure(188, 134, pal["muted"], 0.68)}
        {figure(278, 134, pal["muted"], 0.68)}
      </g>
      <!-- Right bold glowing figure placing skin-in-the-game badge onto center -->
      {halo(578, 174, 86, pal["accent"], 0.42, 0.14)}
      {figure(578, 124, pal["cream"], 0.85)}
      <!-- Glowing personal shield badge placed right at table center -->
      <path d="M 400 186 L 444 202 L 444 236 Q 444 252 400 254 Q 356 252 356 236 L 356 202 Z" fill="{pal["accent"]}"/>
      <circle cx="400" cy="222" r="10" fill="{pal["cream"]}"/>
    ''')


def _s216_06(pal: dict) -> str:
    """Avoid ruin first: row of golden coins protected by guardrail before a deep black abyss."""
    return wrap_svg(f'''
      <!-- Safe elevated track left, sudden cliff abyss right -->
      <rect x="40" y="254" width="498" height="196" fill="{pal["shadow"]}" opacity="0.88"/>
      <line x1="40" y1="254" x2="538" y2="254" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="538" y1="254" x2="538" y2="450" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Dark abyss pit on right -->
      <rect x="540" y="254" width="260" height="196" fill="{pal["bg_dark"]}"/>
      <!-- Repeating rising stack of golden winning coins -->
      <rect x="96" y="218" width="48" height="28" rx="6" fill="{pal["accent"]}"/>
      <rect x="168" y="196" width="48" height="50" rx="6" fill="{pal["accent"]}"/>
      <rect x="240" y="172" width="48" height="74" rx="6" fill="{pal["accent"]}"/>
      <rect x="312" y="148" width="48" height="98" rx="6" fill="{pal["accent"]}"/>
      <rect x="384" y="124" width="48" height="122" rx="6" fill="{pal["cream"]}"/>
      <!-- Protective guardrail barrier stopping before ruin -->
      {halo(520, 174, 58, pal["accent"], 0.45, 0.16)}
      <rect x="506" y="106" width="28" height="148" rx="8" fill="{pal["cream"]}"/>
      <rect x="498" y="106" width="44" height="24" rx="6" fill="{pal["accent"]}"/>
    ''')


def _s216_07(pal: dict) -> str:
    """The intransigent minority sets the rule: 9 flexible plates yielding to 1 firm glowing shield plate."""
    plates = []
    for i in range(10):
        ang = math.radians(i * 36 - 90)
        px = 400 + 148 * math.cos(ang)
        py = 224 + 148 * math.sin(ang)
        if i == 0:
            plates.append(
                f'{halo(px, py, 40, pal["accent"], 0.55, 0.22)}'
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="24" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
            )
        else:
            plates.append(
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="17" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>'
            )
    return wrap_svg(f'''
      <!-- Overhead round dining table -->
      <circle cx="400" cy="224" r="196" fill="{pal["shadow"]}" opacity="0.48" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {"".join(plates)}
      <!-- Center serving dish shaped entirely by the strict rule -->
      {halo(400, 224, 72, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="224" r="46" fill="{pal["cream"]}"/>
      {checkmark(400, 224, 24, pal["accent"], pal["cream"])}
    ''')


SCENES_BY_BOOK = {
    209: [_s209_01, _s209_02, _s209_03, _s209_04, _s209_05, _s209_06, _s209_07],
    210: [_s210_01, _s210_02, _s210_03, _s210_04, _s210_05, _s210_06, _s210_07],
    211: [_s211_01, _s211_02, _s211_03, _s211_04, _s211_05, _s211_06, _s211_07],
    212: [_s212_01, _s212_02, _s212_03, _s212_04, _s212_05, _s212_06, _s212_07],
    213: [_s213_01, _s213_02, _s213_03, _s213_04, _s213_05, _s213_06, _s213_07],
    214: [_s214_01, _s214_02, _s214_03, _s214_04, _s214_05, _s214_06, _s214_07],
    215: [_s215_01, _s215_02, _s215_03, _s215_04, _s215_05, _s215_06, _s215_07],
    216: [_s216_01, _s216_02, _s216_03, _s216_04, _s216_05, _s216_06, _s216_07],
}
