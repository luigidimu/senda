"""Bespoke editorial 16:9 SVG story scenes for books 38, 39, 82, 89, 42 (43 scenes total)."""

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


# ---------------------------------------------------------------------------
# BOOK 38 — Indistraibile (Nir Eyal) — 9 scenes
# ---------------------------------------------------------------------------


def _s038_01(pal: dict) -> str:
    """La distrazione nasce dentro: internal discomfort waves pull hand to phone beside waiting laptop."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <circle cx="400" cy="200" r="196" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="5 8" opacity="0.14"/>
      <!-- Laptop with waiting envelope (left desk) -->
      <g transform="translate(106, 212)">
        <rect x="0" y="0" width="188" height="122" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="14" y="14" width="160" height="94" rx="5" fill="{pal["bg_dark"]}"/>
        <!-- Waiting email icon -->
        <rect x="52" y="36" width="84" height="50" rx="5" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="54,38 94,65 134,38" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linejoin="round"/>
        <path d="M -18 122 L 206 122 L 194 138 L -6 138 Z" fill="{pal["cream"]}" opacity="0.82"/>
      </g>
      <!-- Center figure with glowing internal discomfort ripple in chest -->
      {halo(400, 214, 92, pal["accent"], 0.42, 0.16)}
      {figure(400, 134, pal["cream"], 1.0)}
      <circle cx="400" cy="218" r="34" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
      <circle cx="400" cy="218" r="16" fill="{pal["accent"]}"/>
      <!-- Internal pull wave curving directly toward silent phone (no notification!) -->
      <path d="M 434 218 Q 512 186 588 228" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>
      <polygon points="598,233 576,216 580,238" fill="{pal["accent"]}"/>
      <!-- Silent glowing phone on right (no badges, pure pull) -->
      <g transform="translate(604, 186)">
        <rect x="0" y="0" width="86" height="156" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <rect x="10" y="18" width="66" height="114" rx="6" fill="{pal["bg_dark"]}"/>
        <rect x="20" y="34" width="46" height="18" rx="4" fill="{pal["accent"]}" opacity="0.7"/>
        <rect x="20" y="64" width="46" height="10" rx="3" fill="{pal["muted"]}" opacity="0.5"/>
        <rect x="20" y="84" width="34" height="10" rx="3" fill="{pal["muted"]}" opacity="0.4"/>
        <circle cx="43" cy="144" r="4" fill="{pal["cream"]}" opacity="0.55"/>
      </g>
    ''')


def _s038_02(pal: dict) -> str:
    """Trazione e distrazione: looping folder shuffle vs bold golden traction arrow."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Distraction disguised as tidy busywork loop -->
      <g transform="translate(106, 118)" opacity="0.72">
        <path d="M 94 28 A 88 88 0 1 1 28 158" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="7 7" stroke-linecap="round"/>
        <polygon points="22,148 16,172 38,162" fill="{pal["muted"]}"/>
        <!-- Stacked folders spinning in place -->
        <path d="M 38 112 L 38 78 L 78 78 L 88 90 L 146 90 L 146 154 L 38 154 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-linejoin="round"/>
        <path d="M 76 128 L 76 96 L 112 96 L 122 108 L 176 108 L 176 168 L 76 168 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2.5" stroke-linejoin="round" opacity="0.65"/>
        <!-- Email icon circling top -->
        <rect x="116" y="34" width="58" height="36" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <polyline points="118,36 145,56 172,36" fill="none" stroke="{pal["muted"]}" stroke-width="2.2"/>
      </g>
      <!-- RIGHT: Clear golden traction vector hitting single target -->
      <g transform="translate(466, 94)">
        {halo(206, 108, 92, pal["accent"], 0.45, 0.16)}
        <!-- Single high-value target block -->
        <rect x="150" y="54" width="112" height="112" rx="18" fill="{pal["accent"]}"/>
        <circle cx="206" cy="110" r="34" fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.88"/>
        <circle cx="206" cy="110" r="14" fill="{pal["cream"]}"/>
        <!-- Straight traction arrow from origin -->
        <line x1="-18" y1="226" x2="146" y2="132" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
        <polygon points="164,122 128,124 144,152" fill="{pal["cream"]}"/>
        <circle cx="-18" cy="226" r="12" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        {star4(268, 42, 14, pal["accent"])}
        {star4(134, 46, 10, pal["cream"])}
      </g>
    ''')


def _s038_03(pal: dict) -> str:
    """Metti tutto in agenda: time-boxed calendar grid holding deep work, play, rest, and social dots."""
    cols = []
    for c in range(5):
        x = 132 + c * 112
        cols.append(f'<line x1="{x}" y1="92" x2="{x}" y2="366" stroke="{pal["muted"]}" stroke-width="1.2" opacity="0.24"/>')
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- Calendar frame -->
      <rect x="110" y="58" width="580" height="314" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="110" y="58" width="580" height="44" rx="16" fill="{pal["bg_mid"]}"/>
      <rect x="110" y="86" width="580" height="16" fill="{pal["bg_mid"]}"/>
      <!-- Header binding rings -->
      {"".join(f'<rect x="{x}" y="44" width="12" height="28" rx="6" fill="{pal["accent"]}"/>' for x in (188, 298, 408, 518, 608))}
      {"".join(cols)}
      {"".join(f'<line x1="126" y1="{y}" x2="674" y2="{y}" stroke="{pal["muted"]}" stroke-width="1" opacity="0.2"/>' for y in (154, 210, 266, 322))}
      <!-- Time-boxed blocks: Work (cream), Play/Child (accent glow), Rest (soft), Social (small dot block) -->
      <rect x="142" y="114" width="90" height="84" rx="10" fill="{pal["cream"]}" opacity="0.9"/>
      <rect x="254" y="114" width="90" height="46" rx="10" fill="{pal["soft"]}"/>
      <rect x="254" y="172" width="90" height="84" rx="10" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Highlighted family/play block with heart -->
      {halo(411, 240, 62, pal["accent"], 0.48, 0.2)}
      <rect x="366" y="172" width="90" height="134" rx="12" fill="{pal["accent"]}"/>
      <path d="M 411 258 C 390 242 388 224 402 220 C 407 219 410 223 411 227 C 412 223 415 219 420 220 C 434 224 432 242 411 258 Z" fill="{pal["cream"]}"/>
      <!-- Rest block with crescent moon -->
      <rect x="478" y="220" width="90" height="86" rx="10" fill="{pal["accent_soft"]}"/>
      <path d="M 526 244 A 20 20 0 1 0 546 272 A 15 15 0 1 1 526 244 Z" fill="{pal["cream"]}"/>
      <!-- Scheduled social mini-block -->
      <rect x="590" y="122" width="82" height="58" rx="10" fill="{pal["bg_mid"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <circle cx="614" cy="151" r="7" fill="{pal["accent"]}"/>
      <circle cx="634" cy="151" r="7" fill="{pal["cream"]}" opacity="0.8"/>
      <circle cx="654" cy="151" r="7" fill="{pal["soft"]}"/>
      <!-- Bottom row balance blocks -->
      <rect x="142" y="222" width="90" height="122" rx="10" fill="{pal["soft"]}" opacity="0.85"/>
      <rect x="590" y="202" width="82" height="138" rx="10" fill="{pal["cream"]}" opacity="0.86"/>
      <rect x="366" y="114" width="90" height="44" rx="10" fill="{pal["soft"]}" opacity="0.72"/>
      {checkmark(631, 271, 20, pal["accent"], pal["cream"])}
    ''')


def _s038_04(pal: dict) -> str:
    """La regola dei 10 minuti: calm analog dial with glowing 10-min wedge flattening an impulse wave."""
    ticks = []
    for i in range(12):
        ang = math.radians(i * 30 - 90)
        r1 = 104 if i % 3 == 0 else 112
        r2 = 124
        ticks.append(
            f'<line x1="{400 + r1 * math.cos(ang):.1f}" y1="{206 + r1 * math.sin(ang):.1f}" '
            f'x2="{400 + r2 * math.cos(ang):.1f}" y2="{206 + r2 * math.sin(ang):.1f}" '
            f'stroke="{pal["cream"]}" stroke-width="{4 if i % 3 == 0 else 2}" opacity="0.7"/>'
        )
    # 10-minute wedge (60 deg from 12 o'clock to 2 o'clock)
    x_end = 400 + 100 * math.cos(math.radians(-30))
    y_end = 206 + 100 * math.sin(math.radians(-30))
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 206, 166, pal["accent"], 0.34, 0.12)}
      <!-- Spiky impulse wave entering from left, flattening smoothly right -->
      <path d="M 48 292 L 96 292 L 120 220 L 146 330 L 174 186 L 204 316 L 234 252 L 266 292" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
      <path d="M 534 292 Q 590 278 646 292 Q 702 292 752 292" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.82"/>
      <!-- Analog stopwatch body -->
      <rect x="380" y="42" width="40" height="20" rx="6" fill="{pal["cream"]}"/>
      <rect x="394" y="60" width="12" height="16" fill="{pal["cream"]}"/>
      <circle cx="400" cy="206" r="142" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="6"/>
      <circle cx="400" cy="206" r="128" fill="{pal["bg_dark"]}"/>
      <!-- Glowing 10-minute wedge sector -->
      <path d="M 400 206 L 400 106 A 100 100 0 0 1 {x_end:.1f} {y_end:.1f} Z" fill="{pal["accent"]}" opacity="0.9"/>
      {"".join(ticks)}
      <!-- Hands -->
      <line x1="400" y1="206" x2="400" y2="112" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="400" y1="206" x2="{x_end - 8:.1f}" y2="{y_end + 4:.1f}" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="400" cy="206" r="11" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {star4(482, 118, 12, pal["accent"])}
    ''')


def _s038_05(pal: dict) -> str:
    """Taglia i segnali esterni: protective focus shield blocking noisy pings while one family wave passes."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 212, 178, pal["accent"], 0.28, 0.1)}
      <!-- Outer muted notification pings bouncing off shield -->
      <g opacity="0.58">
        <circle cx="146" cy="126" r="24" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="136" y1="116" x2="156" y2="136" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="156" y1="116" x2="136" y2="136" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
        <rect x="96" y="236" width="58" height="40" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="98,238 125,258 152,238" fill="none" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <circle cx="164" cy="316" r="18" fill="{pal["muted"]}" opacity="0.65"/>
        <rect x="646" y="232" width="58" height="40" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="658" y1="252" x2="692" y2="252" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <circle cx="644" cy="322" r="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Protective semicircular dome ring -->
      <circle cx="400" cy="212" r="134" fill="{pal["bg_dark"]}" fill-opacity="0.55" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="14 8"/>
      <!-- Center serene monitor -->
      <rect x="314" y="150" width="172" height="114" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="344" y1="186" x2="456" y2="186" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="344" y1="210" x2="432" y2="210" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="344" y1="234" x2="412" y2="234" stroke="{pal["soft"]}" stroke-width="6" stroke-linecap="round"/>
      <rect x="382" y="264" width="36" height="32" fill="{pal["cream"]}" opacity="0.85"/>
      <rect x="352" y="296" width="96" height="12" rx="5" fill="{pal["cream"]}" opacity="0.85"/>
      <!-- Single golden family call passing cleanly through shield top-right -->
      <path d="M 650 112 Q 556 96 472 158" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <circle cx="660" cy="112" r="30" fill="{pal["accent"]}"/>
      <path d="M 660 128 C 642 115 640 99 652 96 C 656 95 659 98 660 101 C 661 98 664 95 668 96 C 680 99 678 115 660 128 Z" fill="{pal["cream"]}"/>
      {star4(548, 92, 11, pal["accent"])}
    ''')


def _s038_06(pal: dict) -> str:
    """Gli impegni presi in anticipo: Ulysses tied to the ship mast while siren waves ripple afar."""
    return wrap_svg(f'''
      <!-- Distant rocky cliff & siren sound waves (right) -->
      <path d="M 608 310 L 656 176 L 708 148 L 762 212 L 800 310 Z" fill="{pal["shadow"]}"/>
      {halo(688, 148, 56, pal["accent"], 0.48, 0.14)}
      <path d="M 632 134 Q 596 154 632 174" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.78"/>
      <path d="M 602 118 Q 556 154 602 190" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" opacity="0.52"/>
      <path d="M 572 104 Q 518 154 572 204" fill="none" stroke="{pal["accent"]}" stroke-width="2.2" stroke-linecap="round" opacity="0.32"/>
      <!-- Ship hull on ocean waves -->
      <rect x="0" y="314" width="800" height="136" fill="{pal["shadow"]}" opacity="0.72"/>
      <path d="M 164 274 L 466 274 L 432 340 L 198 340 Z" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- Mast & sail -->
      <rect x="304" y="84" width="22" height="196" rx="6" fill="{pal["cream"]}"/>
      <path d="M 326 98 Q 418 138 398 206 L 326 196 Z" fill="{pal["soft"]}" opacity="0.4"/>
      <!-- Ulysses bound safely to mast with crisp golden ropes -->
      <circle cx="290" cy="192" r="18" fill="{pal["cream"]}"/>
      <rect x="274" y="212" width="32" height="62" rx="10" fill="{pal["cream"]}"/>
      <!-- Golden commitment ropes wrapping figure + mast -->
      <line x1="266" y1="226" x2="332" y2="226" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <line x1="266" y1="244" x2="332" y2="244" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <line x1="266" y1="262" x2="332" y2="262" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Small oarsmen silhouettes -->
      <circle cx="222" cy="256" r="10" fill="{pal["soft"]}"/>
      <circle cx="386" cy="256" r="10" fill="{pal["soft"]}"/>
      <!-- Rolling waves foreground -->
      <path d="M 0 338 Q 80 318 160 338 T 320 338 T 480 338 T 640 338 T 800 338" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.65"/>
      <path d="M 0 374 Q 100 356 200 374 T 400 374 T 600 374 T 800 374" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.4"/>
    ''')


def _s038_07(pal: dict) -> str:
    """Reimmagina il compito noioso: dull spreadsheet refracted through prism lens into sparkling play."""
    grid = []
    for r in range(4):
        for c in range(3):
            grid.append(f'<rect x="{112 + c * 52}" y="{134 + r * 44}" width="44" height="34" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- LEFT: Dull grey spreadsheet sheet -->
      <rect x="96" y="114" width="182" height="212" rx="12" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      {"".join(grid)}
      <!-- Center refracting lens / prism -->
      {halo(400, 220, 108, pal["accent"], 0.42, 0.16)}
      <polygon points="400,118 476,304 324,304" fill="{pal["bg_mid"]}" fill-opacity="0.72" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      <polygon points="400,152 446,278 354,278" fill="{pal["accent"]}" opacity="0.22"/>
      <!-- Incoming dull beam -->
      <line x1="278" y1="220" x2="358" y2="220" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Outgoing refracted playful geometric beams & sparkles -->
      <line x1="442" y1="196" x2="626" y2="128" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="448" y1="222" x2="664" y2="218" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <line x1="444" y1="248" x2="618" y2="306" stroke="{pal["accent_soft"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Playful discovery shapes on right -->
      {star4(646, 122, 24, pal["accent"])}
      <circle cx="678" cy="218" r="22" fill="{pal["cream"]}"/>
      <circle cx="678" cy="218" r="9" fill="{pal["accent"]}"/>
      <polygon points="632,286 658,312 632,338 606,312" fill="{pal["accent"]}"/>
      {star4(564, 152, 11, pal["cream"])}
      {star4(578, 286, 12, pal["accent"])}
    ''')


def _s038_08(pal: dict) -> str:
    """Usa un segnale visivo per proteggere il focus: office monitor crowned by glowing signal badge."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Side colleague silhouettes gently stopped -->
      {figure(124, 166, pal["muted"], 0.78, 0.58)}
      {figure(676, 166, pal["muted"], 0.78, 0.58)}
      <!-- Dashed interruption lines deflected cleanly by invisible dome -->
      <line x1="168" y1="208" x2="228" y2="208" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.65"/>
      <line x1="228" y1="190" x2="228" y2="226" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.55"/>
      <line x1="632" y1="208" x2="572" y2="208" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.65"/>
      <line x1="572" y1="190" x2="572" y2="226" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round" opacity="0.55"/>
      <!-- Protective focus halo arch -->
      <path d="M 244 368 A 156 156 0 0 1 556 368" fill="{pal["accent"]}" fill-opacity="0.09" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="10 8"/>
      <!-- Central monitor -->
      <rect x="292" y="182" width="216" height="136" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="310" y="200" width="180" height="100" rx="6" fill="{pal["bg_dark"]}"/>
      <rect x="332" y="222" width="136" height="10" rx="4" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="332" y="244" width="104" height="10" rx="4" fill="{pal["accent"]}"/>
      <rect x="332" y="266" width="122" height="10" rx="4" fill="{pal["soft"]}"/>
      <rect x="380" y="318" width="40" height="36" fill="{pal["cream"]}"/>
      <rect x="342" y="354" width="116" height="14" rx="6" fill="{pal["cream"]}"/>
      <!-- Iconic glowing visual focus crown perched on top of monitor -->
      {halo(400, 128, 72, pal["accent"], 0.5, 0.2)}
      <polygon points="342,172 354,116 382,146 400,98 418,146 446,116 458,172" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
      <circle cx="400" cy="96" r="8" fill="{pal["cream"]}"/>
    ''')


def _s038_09(pal: dict) -> str:
    """L'urgenza finta nasce dalla scarsa fiducia: night moon & tense always-on phone alerts over broken bridge."""
    xs = [184, 400, 616]
    figs = []
    for x in xs:
        figs.append(
            f'<g>'
            f'<circle cx="{x}" cy="176" r="18" fill="{pal["cream"]}" opacity="0.88"/>'
            f'<rect x="{x - 24}" y="200" width="48" height="68" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>'
            f'<rect x="{x - 14}" y="216" width="28" height="44" rx="5" fill="{pal["accent"]}"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Night sky crescent moon -->
      <path d="M 678 68 A 32 32 0 1 0 714 114 A 24 24 0 1 1 678 68 Z" fill="{pal["cream"]}" opacity="0.72"/>
      {star4(142, 82, 10, pal["cream"])}
      {star4(582, 96, 8, pal["soft"])}
      <!-- Taut anxious ping lines linking all three glowing phones -->
      <line x1="210" y1="234" x2="374" y2="234" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 5"/>
      <line x1="426" y1="234" x2="590" y2="234" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 5"/>
      {halo(292, 234, 26, pal["accent"], 0.6, 0.2)}
      {halo(508, 234, 26, pal["accent"], 0.6, 0.2)}
      <circle cx="292" cy="234" r="9" fill="{pal["accent"]}"/>
      <circle cx="508" cy="234" r="9" fill="{pal["accent"]}"/>
      {"".join(figs)}
      <!-- Cracked/broken trust foundation bridge underneath -->
      <path d="M 140 318 L 366 318 L 382 338" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round" opacity="0.62"/>
      <path d="M 660 318 L 434 318 L 418 338" fill="none" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round" opacity="0.62"/>
      <line x1="392" y1="312" x2="408" y2="346" stroke="{pal["accent"]}" stroke-width="3" opacity="0.65"/>
    ''')


# ---------------------------------------------------------------------------
# BOOK 39 — Una cosa sola (Gary Keller & Jay Papasan) — 7 scenes
# ---------------------------------------------------------------------------


def _s039_01(pal: dict) -> str:
    """La domanda che focalizza: funnel narrowing 14 noisy checklist bars into one glowing priority."""
    bars = []
    for i in range(9):
        y = 92 + i * 30
        w = 110 + (i % 3) * 28
        bars.append(f'<rect x="{96}" y="{y}" width="{w}" height="16" rx="5" fill="{pal["muted"]}" opacity="{0.36 + (i % 2) * 0.16:.2f}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Left scattered task bars -->
      {"".join(bars)}
      <!-- Focusing funnel / lens -->
      <polygon points="292,78 468,184 468,266 292,372" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <line x1="364" y1="122" x2="364" y2="328" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.45"/>
      <!-- Emerging ONE luminous focal block -->
      {halo(608, 225, 114, pal["accent"], 0.48, 0.18)}
      <line x1="468" y1="225" x2="538" y2="225" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <rect x="538" y="168" width="142" height="114" rx="20" fill="{pal["accent"]}"/>
      {star4(609, 225, 34, pal["cream"])}
      {star4(686, 134, 13, pal["cream"])}
    ''')


def _s039_02(pal: dict) -> str:
    """L'effetto domino: escalating chain reaction from tiny glowing first tile to monumental final block."""
    tiles = [
        (114, 342, 16, 42, -16, pal["accent"]),
        (168, 336, 22, 64, -14, pal["cream"]),
        (236, 326, 30, 96, -12, pal["cream"]),
        (322, 314, 40, 138, -8, pal["cream"]),
        (430, 298, 52, 194, -3, pal["cream"]),
        (564, 276, 72, 266, 0, pal["accent_soft"]),
    ]
    doms = []
    for i, (x, cy, w, h, rot, col) in enumerate(tiles):
        y_top = cy - h / 2 + 24
        is_first = i == 0
        stroke = pal["cream"] if not is_first else pal["accent"]
        doms.append(
            f'<g transform="rotate({rot} {x + w / 2:.1f} {y_top + h:.1f})">'
            f'<rect x="{x}" y="{y_top}" width="{w}" height="{h}" rx="{max(4, w // 6)}" fill="{col}" stroke="{stroke}" stroke-width="2.5"/>'
            f'<line x1="{x + w * 0.22:.1f}" y1="{y_top + h * 0.5:.1f}" x2="{x + w * 0.78:.1f}" y2="{y_top + h * 0.5:.1f}" stroke="{pal["shadow"]}" stroke-width="2" opacity="0.45"/>'
            f'<circle cx="{x + w / 2:.1f}" cy="{y_top + h * 0.25:.1f}" r="{max(2.5, w * 0.12):.1f}" fill="{pal["shadow"]}" opacity="0.55"/>'
            f'<circle cx="{x + w / 2:.1f}" cy="{y_top + h * 0.75:.1f}" r="{max(2.5, w * 0.12):.1f}" fill="{pal["shadow"]}" opacity="0.55"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {halo(122, 318, 56, pal["accent"], 0.52, 0.22)}
      <!-- Subtle escalating arc showing exponential growth -->
      <path d="M 118 278 Q 340 242 598 76" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 8" opacity="0.52"/>
      {"".join(doms)}
      {star4(600, 62, 16, pal["accent"])}
    ''')


def _s039_03(pal: dict) -> str:
    """Il multitasking è un mito: two competing work streams crossing and shattering into wasted time."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Crossing broken tracks -->
      <path d="M 96 146 L 348 214" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round" opacity="0.72"/>
      <path d="M 96 294 L 348 226" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linecap="round" opacity="0.82"/>
      <!-- Shattered collision core -->
      {halo(400, 220, 92, pal["accent"], 0.45, 0.18)}
      <polygon points="366,184 402,202 438,180 420,218 446,254 404,238 364,262 380,222" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- Fragmented exiting dashed lines -->
      <path d="M 454 202 L 548 164 L 628 192" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="10 8" stroke-linecap="round"/>
      <path d="M 454 242 L 552 280 L 634 250" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-dasharray="10 8" stroke-linecap="round"/>
      <!-- Left meeting icon -->
      <rect x="74" y="114" width="66" height="46" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="107" cy="137" r="10" fill="{pal["cream"]}"/>
      <!-- Left chat bubble -->
      <rect x="74" y="272" width="66" height="42" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="90" y1="293" x2="124" y2="293" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Right heavy hourglass (double time lost) -->
      <g transform="translate(650, 152)">
        <rect x="0" y="0" width="76" height="12" rx="4" fill="{pal["cream"]}"/>
        <rect x="0" y="124" width="76" height="12" rx="4" fill="{pal["cream"]}"/>
        <polygon points="10,12 66,12 38,68" fill="{pal["accent"]}" opacity="0.72"/>
        <polygon points="38,68 66,124 10,124" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
    ''')


def _s039_04(pal: dict) -> str:
    """Blocca il tempo per la cosa importante: sacred vaulted time-block fortress deflecting knocks."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Flanking dim calendar slots -->
      <rect x="72" y="174" width="124" height="198" rx="12" fill="{pal["shadow"]}" opacity="0.55" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="604" y="174" width="124" height="198" rx="12" fill="{pal["shadow"]}" opacity="0.55" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Incoming knock lines bouncing off fortress walls -->
      <path d="M 164 218 L 222 218" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="5 5"/>
      <path d="M 222 198 L 222 238" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 636 218 L 578 218" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="5 5"/>
      <path d="M 578 198 L 578 238" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Sacred protected fortress time-block -->
      {halo(400, 198, 152, pal["accent"], 0.42, 0.16)}
      <rect x="242" y="88" width="316" height="284" rx="20" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <rect x="262" y="108" width="276" height="244" rx="12" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.88"/>
      <!-- Glowing sun/focus emblem locked safely inside -->
      <circle cx="400" cy="218" r="64" fill="{pal["accent"]}"/>
      <circle cx="400" cy="218" r="42" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="400" cy="218" r="16" fill="{pal["cream"]}"/>
      <!-- Small brass shield clasp at top -->
      <rect x="366" y="70" width="68" height="34" rx="10" fill="{pal["cream"]}"/>
      <circle cx="400" cy="87" r="7" fill="{pal["accent"]}"/>
    ''')


def _s039_05(pal: dict) -> str:
    """Dire sì a una cosa è dire no alle altre: scale beam where a small extra block lowers the main pillar."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Central fulcrum -->
      <polygon points="400,264 358,376 442,376" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- Tilted balance beam (heavy on left dragging right up/down) -->
      <g transform="rotate(11 400 264)">
        <rect x="136" y="254" width="528" height="20" rx="8" fill="{pal["cream"]}"/>
        <!-- Left plate: small tempting invitation block adding hidden weight -->
        <rect x="176" y="196" width="110" height="58" rx="12" fill="{pal["muted"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="231" cy="225" r="13" fill="{pal["shadow"]}"/>
        <!-- Extra small drop arrow showing weight -->
        <line x1="231" y1="126" x2="231" y2="178" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="5 5"/>
        <polygon points="231,188 219,170 243,170" fill="{pal["cream"]}"/>
        <!-- Right plate: tall glowing main priority pillar losing height -->
        <rect x="514" y="138" width="110" height="116" rx="14" fill="{pal["accent"]}"/>
        <rect x="514" y="88" width="110" height="36" rx="10" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 6" opacity="0.72"/>
        {star4(569, 196, 22, pal["cream"])}
      </g>
      <circle cx="400" cy="264" r="16" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
    ''')


def _s039_06(pal: dict) -> str:
    """Dal grande obiettivo al passo di oggi: staircase rising from glowing first step to distant mountain peak."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Distant misty peak (right) -->
      <polygon points="446,376 624,104 786,376" fill="{pal["shadow"]}" opacity="0.65"/>
      <polygon points="564,196 624,104 684,196 646,184 624,202 602,184" fill="{pal["cream"]}" opacity="0.32"/>
      {halo(624, 96, 56, pal["accent"], 0.45, 0.16)}
      {star4(624, 96, 22, pal["accent"])}
      <!-- Ascending staircase blocks: today → week → month → year -->
      <rect x="92" y="320" width="112" height="56" rx="8" fill="{pal["accent"]}"/>
      <rect x="204" y="268" width="112" height="108" rx="8" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="316" y="216" width="112" height="160" rx="8" fill="{pal["soft"]}"/>
      <rect x="428" y="164" width="112" height="212" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Glowing first step spotlight / dot underfoot -->
      {halo(148, 294, 48, pal["accent"], 0.52, 0.22)}
      <circle cx="148" cy="296" r="14" fill="{pal["cream"]}"/>
      <!-- Dotted ascending arc guiding eye smoothly to peak -->
      <path d="M 148 278 Q 340 160 598 112" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.72"/>
    ''')


def _s039_07(pal: dict) -> str:
    """L'equilibrio perfetto non esiste: serve il contrappeso: graceful dynamic figure striding along balance arc."""
    return wrap_svg(f'''
      <!-- Wide sweeping curved balance horizon -->
      <path d="M 48 338 Q 400 264 752 338" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.55"/>
      <path d="M 48 356 Q 400 282 752 356" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="8 8" opacity="0.35"/>
      <!-- Pendulum counterweight arc above -->
      <path d="M 196 146 A 204 204 0 0 1 604 146" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="8 8" opacity="0.58"/>
      <!-- Left & right orbiting counterweight spheres -->
      {halo(196, 174, 46, pal["cream"], 0.35, 0.12)}
      <circle cx="196" cy="174" r="24" fill="{pal["cream"]}"/>
      {halo(604, 128, 56, pal["accent"], 0.45, 0.18)}
      <circle cx="604" cy="128" r="32" fill="{pal["accent"]}"/>
      <!-- Dynamic tilted balancing figure in center stride -->
      <g transform="translate(400, 198) rotate(8)">
        <circle cx="0" cy="-64" r="22" fill="{pal["cream"]}"/>
        <path d="M -24 -32 L 24 -32 L 32 52 L -16 52 Z" fill="{pal["cream"]}"/>
        <!-- Outstretched arms holding balance rod -->
        <line x1="-186" y1="-8" x2="186" y2="-48" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
        <!-- Striding legs -->
        <line x1="-4" y1="50" x2="-46" y2="112" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
        <line x1="16" y1="50" x2="62" y2="106" stroke="{pal["cream"]}" stroke-width="18" stroke-linecap="round"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# BOOK 82 — Thinking in Bets (Annie Duke) — 9 scenes
# ---------------------------------------------------------------------------


def _s082_01(pal: dict) -> str:
    """Non giudicare dal risultato: decision node shines golden even when an interception deflects the ball."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Subtle yard lines perspective -->
      {"".join(f'<line x1="{x}" y1="376" x2="{x + (x - 400) * 0.35:.1f}" y2="450" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.18"/>' for x in range(120, 720, 100))}
      <!-- Goalpost arch right -->
      <line x1="696" y1="376" x2="696" y2="232" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round" opacity="0.5"/>
      <line x1="646" y1="232" x2="746" y2="232" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round" opacity="0.5"/>
      <line x1="646" y1="232" x2="646" y2="96" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.5"/>
      <line x1="746" y1="232" x2="746" y2="96" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.5"/>
      <!-- Starting glowing GOOD DECISION node -->
      {halo(172, 276, 72, pal["accent"], 0.55, 0.22)}
      <circle cx="172" cy="276" r="28" fill="{pal["accent"]}"/>
      {checkmark(172, 276, 28, pal["accent"], pal["cream"])}
      <!-- Strong intended pass arc (high probability) -->
      <path d="M 198 260 Q 396 86 626 168" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="10 8" stroke-linecap="round"/>
      <!-- Deflected unexpected interception arc -->
      <path d="M 426 168 Q 496 254 552 332" fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linecap="round"/>
      <circle cx="426" cy="168" r="14" fill="{pal["cream"]}"/>
      <ellipse cx="556" cy="336" rx="22" ry="12" transform="rotate(-18 556 336)" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Shield icon on decision emphasizing process > outcome -->
      <circle cx="172" cy="276" r="52" fill="none" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      {star4(298, 128, 13, pal["accent"])}
    ''')


def _s082_02(pal: dict) -> str:
    """Ogni decisione è una scommessa: open deterministic chessboard vs hidden-card poker fan."""
    squares = []
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                squares.append(f'<rect x="{108 + c * 46}" y="{134 + r * 46}" width="46" height="46" fill="{pal["cream"]}" opacity="0.82"/>')
            else:
                squares.append(f'<rect x="{108 + c * 46}" y="{134 + r * 46}" width="46" height="46" fill="{pal["bg_dark"]}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Chessboard (everything visible) -->
      <rect x="104" y="130" width="192" height="192" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      {"".join(squares)}
      <!-- Minimal chess pawn silhouettes -->
      <circle cx="154" cy="202" r="11" fill="{pal["accent"]}"/>
      <polygon points="142,248 166,248 158,214 150,214" fill="{pal["accent"]}"/>
      <circle cx="246" cy="156" r="11" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <!-- RIGHT: Poker cards fan (hidden information + bet chip) -->
      <g transform="translate(602, 224)">
        {halo(0, -14, 122, pal["accent"], 0.4, 0.14)}
        <!-- Hidden back cards -->
        <rect x="-112" y="-76" width="96" height="144" rx="12" transform="rotate(-18 -64 -4)" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <rect x="-98" y="-62" width="68" height="116" rx="6" transform="rotate(-18 -64 -4)" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 5"/>
        <rect x="16" y="-76" width="96" height="144" rx="12" transform="rotate(18 64 -4)" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <!-- Front face-up glowing card -->
        <rect x="-48" y="-88" width="96" height="148" rx="12" fill="{pal["cream"]}"/>
        <polygon points="0,-48 26,-14 0,20 -26,-14" fill="{pal["accent"]}"/>
        <!-- Bet chip in front -->
        <circle cx="48" cy="72" r="32" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="10 6"/>
        <circle cx="48" cy="72" r="18" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
      </g>
    ''')


def _s082_03(pal: dict) -> str:
    """Quanto ne sei sicuro?: curved probability gauge dial resting confidently at ~70%."""
    ticks = []
    for i in range(11):
        ang = math.radians(180 + i * 18)
        x1 = 400 + 150 * math.cos(ang)
        y1 = 308 + 150 * math.sin(ang)
        x2 = 400 + 174 * math.cos(ang)
        y2 = 308 + 174 * math.sin(ang)
        col = pal["accent"] if i == 7 else pal["cream"]
        w = 5 if i % 5 == 0 or i == 7 else 2.5
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="0.82"/>')
    # Needle pointing at 70% (180 + 7*18 = 306 deg)
    ang70 = math.radians(306)
    nx = 400 + 132 * math.cos(ang70)
    ny = 308 + 132 * math.sin(ang70)
    # Soft uncertainty band around 70% (55% to 85%)
    ax1, ay1 = 400 + 162 * math.cos(math.radians(279)), 308 + 162 * math.sin(math.radians(279))
    ax2, ay2 = 400 + 162 * math.cos(math.radians(333)), 308 + 162 * math.sin(math.radians(333))
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {halo(400, 308, 198, pal["accent"], 0.25, 0.08)}
      <!-- Base semicircular track -->
      <path d="M 238 308 A 162 162 0 0 1 562 308" fill="none" stroke="{pal["shadow"]}" stroke-width="26" stroke-linecap="round"/>
      <!-- Shaded calibrated confidence band (55%-85%) -->
      <path d="M {ax1:.1f} {ay1:.1f} A 162 162 0 0 1 {ax2:.1f} {ay2:.1f}" fill="none" stroke="{pal["accent"]}" stroke-width="26" stroke-linecap="round" opacity="0.9"/>
      <!-- Remaining space for unknowns -->
      <path d="M {ax2:.1f} {ay2:.1f} A 162 162 0 0 1 562 308" fill="none" stroke="{pal["muted"]}" stroke-width="10" stroke-dasharray="6 8" opacity="0.55"/>
      {"".join(ticks)}
      <!-- Needle -->
      <line x1="400" y1="308" x2="{nx:.1f}" y2="{ny:.1f}" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
      <circle cx="400" cy="308" r="22" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Floating small warning dot in unknown zone -->
      <circle cx="624" cy="212" r="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="624" cy="212" r="5" fill="{pal["accent"]}"/>
    ''')


def _s082_04(pal: dict) -> str:
    """Fortuna o abilità?: interlocking gear (skill) and faceted die (luck) blending into shared outcome."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: Crafted skill gear -->
      {halo(286, 204, 108, pal["cream"], 0.28, 0.08)}
      {gear(286, 204, 88, 68, 12, pal["cream"], pal["bg_dark"], pal["accent"])}
      <!-- Right: Tumbling luck die -->
      {halo(514, 204, 108, pal["accent"], 0.38, 0.14)}
      <g transform="translate(514, 204) rotate(18)">
        <rect x="-64" y="-64" width="128" height="128" rx="24" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="-30" cy="-30" r="11" fill="{pal["cream"]}"/>
        <circle cx="30" cy="-30" r="11" fill="{pal["cream"]}"/>
        <circle cx="0" cy="0" r="11" fill="{pal["cream"]}"/>
        <circle cx="-30" cy="30" r="11" fill="{pal["cream"]}"/>
        <circle cx="30" cy="30" r="11" fill="{pal["cream"]}"/>
      </g>
      <!-- Center overlapping outcome ring -->
      <circle cx="400" cy="204" r="42" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.92"/>
      {star4(400, 204, 20, pal["accent"])}
      <!-- Bottom combined foundation bar -->
      <rect x="220" y="332" width="176" height="18" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="404" y="332" width="176" height="18" rx="6" fill="{pal["accent"]}"/>
    ''')


def _s082_05(pal: dict) -> str:
    """Un gruppo che cerca la verità: round table of peers with reciprocal lines around glowing truth gem."""
    pts = []
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        pts.append((400 + 162 * math.cos(ang), 226 + 132 * math.sin(ang)))
    lines = "".join(
        f'<line x1="{x:.1f}" y1="{y:.1f}" x2="400" y2="226" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.65"/>'
        for x, y in pts
    )
    nodes = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="30" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>'
        f'<circle cx="{x:.1f}" cy="{y - 6:.1f}" r="9" fill="{pal["cream"]}"/>'
        f'<path d="M {x - 15:.1f} {y + 18:.1f} Q {x:.1f} {y + 4:.1f} {x + 15:.1f} {y + 18:.1f}" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>'
        for x, y in pts
    )
    return wrap_svg(f'''
      <ellipse cx="400" cy="226" rx="224" ry="170" fill="none" stroke="{pal["cream"]}" stroke-width="1.5" stroke-dasharray="5 9" opacity="0.18"/>
      <ellipse cx="400" cy="226" rx="124" ry="96" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      {lines}
      {halo(400, 226, 62, pal["accent"], 0.5, 0.2)}
      <!-- Central truth diamond -->
      <polygon points="400,188 432,226 400,264 368,226" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {star4(400, 226, 14, pal["cream"])}
      {nodes}
    ''')


def _s082_06(pal: dict) -> str:
    """Viaggia nel tempo: angry draft email paused as 3 expanding time horizons cool sharp spikes into calm."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Hot spiky draft email held before sending -->
      <g transform="translate(88, 174)">
        {halo(58, 42, 62, pal["accent"], 0.45, 0.16)}
        <rect x="0" y="0" width="116" height="82" rx="10" fill="{pal["accent"]}"/>
        <polyline points="4,4 58,48 112,4" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linejoin="round"/>
      </g>
      <!-- Three expanding time horizon gates (10 min / 10 months / 10 years) -->
      <path d="M 288 376 L 288 124" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.5"/>
      <path d="M 468 376 L 468 96" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.5"/>
      <path d="M 648 376 L 648 68" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.5"/>
      <!-- Emotional temperature line cooling dramatically rightward -->
      <polyline points="204,214 236,162 262,256 288,186" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 288 186 Q 378 134 468 232" fill="none" stroke="{pal["accent_soft"]}" stroke-width="5.5" stroke-linecap="round"/>
      <path d="M 468 232 Q 558 278 648 286 L 736 286" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Horizon orb markers -->
      <circle cx="288" cy="186" r="13" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="468" cy="232" r="15" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="648" cy="286" r="17" fill="{pal["cream"]}"/>
      {star4(706, 128, 18, pal["cream"])}
    ''')


def _s082_07(pal: dict) -> str:
    """Scommetti per fare chiarezza: bold claim cloud met by a crisp bet chip on dinner table."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Dinner table top -->
      <rect x="118" y="256" width="564" height="20" rx="8" fill="{pal["cream"]}"/>
      <rect x="182" y="276" width="18" height="90" fill="{pal["shadow"]}"/>
      <rect x="600" y="276" width="18" height="90" fill="{pal["shadow"]}"/>
      <!-- Left: giant exaggerated empty certainty cloud -->
      <g transform="translate(154, 108)" opacity="0.62">
        <path d="M 26 92 A 34 34 0 0 1 48 32 A 44 44 0 0 1 130 22 A 36 36 0 0 1 168 62 A 28 28 0 0 1 152 104 L 34 104 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
        <line x1="62" y1="68" x2="128" y2="68" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" opacity="0.45"/>
      </g>
      <!-- Center glowing bet chip slid across the table -->
      {halo(400, 224, 68, pal["accent"], 0.52, 0.2)}
      <circle cx="400" cy="224" r="38" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="10 6"/>
      <circle cx="400" cy="224" r="20" fill="none" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Right: crisp grounded balanced facts bar chart -->
      <g transform="translate(508, 126)">
        <rect x="0" y="0" width="144" height="114" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="26" y="64" width="20" height="32" rx="4" fill="{pal["muted"]}"/>
        <rect x="62" y="34" width="20" height="62" rx="4" fill="{pal["accent"]}"/>
        <rect x="98" y="48" width="20" height="48" rx="4" fill="{pal["cream"]}"/>
      </g>
    ''')


def _s082_08(pal: dict) -> str:
    """L'intelligenza non evita gli errori: smart lens projecting polished chart while blind-spot filter hides red dots."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Polished eye/brain prism beaming clean golden rays -->
      <g transform="translate(132, 146)">
        <circle cx="62" cy="74" r="56" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <polygon points="62,36 96,74 62,112 28,74" fill="{pal["cream"]}"/>
        <circle cx="62" cy="74" r="14" fill="{pal["accent"]}"/>
      </g>
      <!-- Projection rays passing through tilted confirmation-bias filter -->
      <line x1="254" y1="202" x2="366" y2="168" stroke="{pal["cream"]}" stroke-width="4" opacity="0.7"/>
      <line x1="254" y1="238" x2="366" y2="272" stroke="{pal["cream"]}" stroke-width="4" opacity="0.7"/>
      <!-- Tilted filter pane blocking unfavorable warning dots -->
      <polygon points="366,104 398,104 398,326 366,326" fill="{pal["accent"]}" opacity="0.34" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- Warning dots bouncing away underneath -->
      <circle cx="334" cy="296" r="10" fill="{pal["accent"]}"/>
      <circle cx="312" cy="322" r="8" fill="{pal["accent"]}" opacity="0.75"/>
      <circle cx="350" cy="340" r="7" fill="{pal["accent"]}" opacity="0.6"/>
      <!-- Right: Impeccably curated rosy chart -->
      <g transform="translate(466, 118)">
        {halo(112, 102, 106, pal["accent"], 0.3, 0.1)}
        <rect x="0" y="0" width="218" height="206" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <polyline points="28,162 84,126 132,96 190,46" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="190" cy="46" r="11" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s082_09(pal: dict) -> str:
    """I contratti di Ulisse: golden padlock binding ship wheel onto steady straight course line."""
    spokes = []
    for i in range(8):
        ang = math.radians(i * 45)
        x1 = 400 + 36 * math.cos(ang)
        y1 = 218 + 36 * math.sin(ang)
        x2 = 400 + 116 * math.cos(ang)
        y2 = 218 + 116 * math.sin(ang)
        spokes.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>')
    return wrap_svg(f'''
      <!-- Distant wavy siren currents left & right -->
      <path d="M 48 164 Q 112 128 176 164 T 244 164" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" opacity="0.45"/>
      <path d="M 48 272 Q 112 236 176 272 T 244 272" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" opacity="0.45"/>
      <path d="M 556 164 Q 620 128 684 164 T 752 164" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" opacity="0.45"/>
      <path d="M 556 272 Q 620 236 684 272 T 752 272" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" opacity="0.45"/>
      <!-- Straight locked course arrow bottom -->
      <line x1="120" y1="384" x2="660" y2="384" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="682,384 650,368 650,400" fill="{pal["accent"]}"/>
      <!-- Ship helm wheel -->
      {halo(400, 218, 148, pal["accent"], 0.36, 0.12)}
      {"".join(spokes)}
      <circle cx="400" cy="218" r="88" fill="none" stroke="{pal["cream"]}" stroke-width="14"/>
      <circle cx="400" cy="218" r="36" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="5"/>
      <!-- Glowing Ulysses contract padlock holding helm steady -->
      <g transform="translate(366, 178)">
        <path d="M 14 26 L 14 8 A 20 20 0 0 1 54 8 L 54 26" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        <rect x="0" y="24" width="68" height="54" rx="12" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="34" cy="48" r="8" fill="{pal["shadow"]}"/>
        <rect x="30" y="50" width="8" height="16" rx="3" fill="{pal["shadow"]}"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# BOOK 89 — Decisive (Chip Heath & Dan Heath) — 10 scenes
# ---------------------------------------------------------------------------


def _s089_01(pal: dict) -> str:
    """Quattro nemici delle decisioni: single candidate card boxed in by 4 distinct shadow bias wedges."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Four enclosing dark bias blocks pressing inward from 4 corners -->
      <polygon points="84,58 312,58 268,142 84,186" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="716,58 488,58 532,142 716,186" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="84,368 84,238 268,284 312,368" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <polygon points="716,368 716,238 532,284 488,368" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Inward bias warning arrows -->
      <line x1="252" y1="126" x2="318" y2="174" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="548" y1="126" x2="482" y2="174" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="252" y1="304" x2="318" y2="256" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="548" y1="304" x2="482" y2="256" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Single narrow cramped candidate card trapped in center -->
      {halo(400, 214, 96, pal["accent"], 0.35, 0.14)}
      <rect x="336" y="138" width="128" height="152" rx="14" fill="{pal["cream"]}"/>
      <circle cx="400" cy="186" r="24" fill="{pal["shadow"]}"/>
      <rect x="366" y="226" width="68" height="10" rx="4" fill="{pal["muted"]}"/>
      <rect x="378" y="248" width="44" height="10" rx="4" fill="{pal["accent"]}"/>
    ''')


def _s089_02(pal: dict) -> str:
    """Allarga le opzioni: vanishing binary doors revealing 4 radiant open pathways arcing upward."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Dim vanished binary doors left & right -->
      <rect x="82" y="182" width="76" height="186" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 7" opacity="0.5"/>
      <rect x="642" y="182" width="76" height="186" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 7" opacity="0.5"/>
      <!-- Four expanding golden & cream alternative paths from center origin -->
      <path d="M 400 368 Q 332 232 216 112" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 400 368 Q 368 206 346 86" fill="none" stroke="{pal["accent"]}" stroke-width="9" stroke-linecap="round"/>
      <path d="M 400 368 Q 432 206 454 86" fill="none" stroke="{pal["accent_soft"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 400 368 Q 468 232 584 112" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Open sky destination stars -->
      {halo(346, 86, 42, pal["accent"], 0.48, 0.2)}
      <circle cx="216" cy="112" r="14" fill="{pal["cream"]}"/>
      <circle cx="346" cy="86" r="18" fill="{pal["accent"]}"/>
      <circle cx="454" cy="86" r="14" fill="{pal["accent_soft"]}"/>
      <circle cx="584" cy="112" r="14" fill="{pal["cream"]}"/>
      <!-- Origin standing figure -->
      <circle cx="400" cy="340" r="16" fill="{pal["cream"]}"/>
    ''')


def _s089_03(pal: dict) -> str:
    """Metti alla prova le idee: small market stall testing pastry trays with coins while big shop fades behind."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Faded huge bakery building outline behind (not committed yet) -->
      <rect x="448" y="88" width="248" height="280" rx="10" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="10 8" opacity="0.42"/>
      <rect x="524" y="256" width="96" height="112" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="7 7" opacity="0.38"/>
      <!-- Small agile market stall in foreground left -->
      <g transform="translate(116, 128)">
        <!-- Striped awning -->
        <rect x="0" y="0" width="276" height="44" rx="10" fill="{pal["accent"]}"/>
        <rect x="46" y="0" width="46" height="44" fill="{pal["cream"]}"/>
        <rect x="138" y="0" width="46" height="44" fill="{pal["cream"]}"/>
        <rect x="230" y="0" width="46" height="44" rx="6" fill="{pal["cream"]}"/>
        <!-- Poles -->
        <rect x="16" y="44" width="12" height="104" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="248" y="44" width="12" height="104" fill="{pal["cream"]}" opacity="0.88"/>
        <!-- Counter -->
        <rect x="-8" y="148" width="292" height="92" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
        <!-- Pastry sample domes/trays -->
        <circle cx="62" cy="134" r="20" fill="{pal["accent"]}"/>
        <circle cx="138" cy="134" r="20" fill="{pal["cream"]}"/>
        <circle cx="214" cy="134" r="20" fill="{pal["muted"]}" opacity="0.55"/>
        <!-- Real customer coins hovering over winning trays -->
        {halo(62, 86, 26, pal["accent"], 0.45, 0.2)}
        <circle cx="62" cy="86" r="10" fill="{pal["accent"]}"/>
        <circle cx="138" cy="96" r="10" fill="{pal["cream"]}"/>
      </g>
      {star4(254, 90, 12, pal["accent"])}
    ''')


def _s089_04(pal: dict) -> str:
    """Prendi le distanze: zooming out from tight maze box to clear elevated balcony vantage point."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Bottom-center tight maze box (inside view) -->
      <rect x="148" y="156" width="278" height="220" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <path d="M 192 204 L 322 204 L 322 288 L 236 288 L 236 332 L 382 332" fill="none" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round" opacity="0.65"/>
      <circle cx="274" cy="246" r="12" fill="{pal["muted"]}"/>
      <!-- Elevated outside figure looking down with crystal-clear golden sightline -->
      {halo(608, 128, 72, pal["accent"], 0.45, 0.16)}
      {figure(608, 92, pal["cream"], 0.92)}
      <!-- Wide sweeping perspective lines seeing straight to exit -->
      <path d="M 556 122 L 426 244" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <path d="M 564 136 L 444 332" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="7 6"/>
      <!-- Glowing clear exit beacon outside maze -->
      <rect x="422" y="294" width="24" height="82" rx="6" fill="{pal["accent"]}"/>
      {star4(468, 256, 16, pal["accent"])}
    ''')


def _s089_05(pal: dict) -> str:
    """Preparati a sbagliare: premortem timeline looking forward to fallen pillar and patching foundation early."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Curved future look-ahead arc -->
      <path d="M 188 264 Q 400 72 608 214" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <!-- Right: Future fallen pillar (premortem scenario) -->
      <g transform="translate(556, 208)" opacity="0.72">
        <rect x="0" y="102" width="128" height="58" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="22" y="12" width="44" height="106" rx="6" transform="rotate(34 44 118)" fill="{pal["muted"]}"/>
        <line x1="16" y1="-16" x2="54" y2="22" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="54" y1="-16" x2="16" y2="22" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Left: Present strong foundation being reinforced with golden patch -->
      {halo(188, 294, 78, pal["accent"], 0.42, 0.16)}
      <rect x="116" y="256" width="144" height="112" rx="12" fill="{pal["cream"]}"/>
      <rect x="136" y="286" width="104" height="54" rx="8" fill="{pal["accent"]}"/>
      {checkmark(188, 313, 20, pal["cream"], pal["accent"])}
      <!-- Subtle dotted feedback arrows returning from future failure to present fix -->
      <path d="M 548 286 Q 400 358 274 316" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 7"/>
      <polygon points="264,313 284,306 280,326" fill="{pal["cream"]}"/>
    ''')


def _s089_06(pal: dict) -> str:
    """Piccoli passi di prova: flat phone house photo vs real door ajar with warm light and stepping stones."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Phone screen showing tiny flat house photo -->
      <g transform="translate(136, 98)" opacity="0.72">
        <rect x="0" y="0" width="136" height="232" rx="22" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <rect x="14" y="26" width="108" height="172" rx="8" fill="{pal["bg_dark"]}"/>
        <!-- Tiny house icon -->
        <polygon points="68,78 34,108 102,108" fill="{pal["muted"]}"/>
        <rect x="44" y="108" width="48" height="40" fill="{pal["muted"]}"/>
        <circle cx="68" cy="214" r="7" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Real door slightly ajar radiating warm light + stepping stones -->
      <g transform="translate(502, 82)">
        {halo(96, 152, 134, pal["accent"], 0.36, 0.16)}
        <!-- Warm light spill onto floor -->
        <polygon points="104,286 154,286 204,334 54,334" fill="{pal["accent"]}" opacity="0.28"/>
        <!-- Door frame -->
        <rect x="24" y="12" width="144" height="274" rx="10" fill="{pal["accent"]}"/>
        <!-- Door panel swung ajar -->
        <polygon points="24,12 104,28 104,270 24,286" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linejoin="round"/>
        <circle cx="88" cy="154" r="7" fill="{pal["cream"]}"/>
        <!-- Stepping stones leading inside -->
        <ellipse cx="128" cy="306" rx="18" ry="8" fill="{pal["cream"]}"/>
        <ellipse cx="98" cy="328" rx="15" ry="7" fill="{pal["cream"]}" opacity="0.72"/>
      </g>
    ''')


def _s089_07(pal: dict) -> str:
    """Scegli più strade insieme: 3 distinct parallel drafting boards fanned harmoniously side-by-side."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left board -->
      <g transform="translate(96, 118) rotate(-5)">
        <rect x="0" y="0" width="176" height="224" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <circle cx="88" cy="96" r="38" fill="{pal["soft"]}"/>
        <rect x="34" y="158" width="108" height="12" rx="5" fill="{pal["muted"]}"/>
        <rect x="52" y="182" width="72" height="10" rx="5" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
      <!-- Center featured board -->
      <g transform="translate(312, 86)">
        {halo(88, 124, 126, pal["accent"], 0.42, 0.14)}
        <rect x="0" y="0" width="176" height="248" rx="14" fill="{pal["cream"]}"/>
        <polygon points="88,46 134,126 42,126" fill="{pal["accent"]}"/>
        <rect x="34" y="156" width="108" height="14" rx="5" fill="{pal["shadow"]}" opacity="0.65"/>
        <rect x="46" y="182" width="84" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.4"/>
        {checkmark(142, 34, 20, pal["accent"], pal["cream"])}
      </g>
      <!-- Right board -->
      <g transform="translate(528, 118) rotate(5)">
        <rect x="0" y="0" width="176" height="224" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="48" y="60" width="80" height="72" rx="12" fill="{pal["accent_soft"]}"/>
        <rect x="34" y="158" width="108" height="12" rx="5" fill="{pal["muted"]}"/>
        <rect x="52" y="182" width="72" height="10" rx="5" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
    ''')


def _s089_08(pal: dict) -> str:
    """Chiedi a chi ci è già passato: two coffee cups across table sharing a winding practical route map."""
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      <!-- Round café table -->
      <rect x="132" y="268" width="536" height="18" rx="8" fill="{pal["cream"]}"/>
      <rect x="208" y="286" width="18" height="80" fill="{pal["shadow"]}"/>
      <rect x="574" y="286" width="18" height="80" fill="{pal["shadow"]}"/>
      <!-- Left coffee cup -->
      <path d="M 164 204 L 240 204 L 230 264 L 174 264 Z" fill="{pal["cream"]}"/>
      <path d="M 238 216 Q 262 216 262 232 Q 262 248 234 248" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Right coffee cup -->
      <path d="M 560 204 L 636 204 L 626 264 L 570 264 Z" fill="{pal["accent"]}"/>
      <path d="M 562 216 Q 538 216 538 232 Q 538 248 566 248" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Shared floating map of real obstacles & stepping stones -->
      {halo(400, 146, 118, pal["accent"], 0.34, 0.12)}
      <rect x="284" y="76" width="232" height="132" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 314 176 Q 368 176 392 134 T 484 106" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="7 6" stroke-linecap="round"/>
      <circle cx="314" cy="176" r="9" fill="{pal["cream"]}"/>
      <circle cx="392" cy="134" r="9" fill="{pal["accent"]}"/>
      <circle cx="484" cy="106" r="11" fill="{pal["accent"]}"/>
    ''')


def _s089_09(pal: dict) -> str:
    """Fissa un filo d'inciampo: crisp taut tripwire stretched across progress line linked to alarm bell."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Progress track horizontal -->
      <line x1="92" y1="292" x2="708" y2="292" stroke="{pal["muted"]}" stroke-width="8" stroke-linecap="round" opacity="0.5"/>
      <line x1="92" y1="292" x2="432" y2="292" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <!-- Checkpoint marker posts -->
      <rect x="424" y="136" width="16" height="236" rx="6" fill="{pal["cream"]}"/>
      <rect x="424" y="256" width="16" height="36" fill="{pal["accent"]}"/>
      <!-- Taut golden tripwire running straight up to wake-up bell -->
      <line x1="432" y1="136" x2="432" y2="96" stroke="{pal["accent"]}" stroke-width="4"/>
      {halo(432, 92, 62, pal["accent"], 0.48, 0.2)}
      <!-- Minimal ringing alarm bell -->
      <path d="M 398 118 A 34 34 0 0 1 466 118 L 474 134 L 390 134 Z" fill="{pal["accent"]}"/>
      <circle cx="432" cy="142" r="9" fill="{pal["cream"]}"/>
      <!-- Sound wave arcs ringing out -->
      <path d="M 374 88 Q 354 114 374 138" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 490 88 Q 510 114 490 138" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <!-- Moving traveler node approaching the tripwire -->
      <circle cx="298" cy="292" r="22" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
    ''')


def _s089_10(pal: dict) -> str:
    """Chiarisci le tue priorità: compass & heart pedestal rising clearly above faded spreadsheet & coins."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Faded background spreadsheet & coin stack (lower priority) -->
      <g opacity="0.46">
        <rect x="92" y="138" width="154" height="196" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="114" y1="176" x2="224" y2="176" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="114" y1="208" x2="206" y2="208" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="114" y1="240" x2="224" y2="240" stroke="{pal["muted"]}" stroke-width="5"/>
        <!-- Coins stack right -->
        <ellipse cx="642" cy="340" rx="52" ry="14" fill="{pal["muted"]}"/>
        <ellipse cx="642" cy="316" rx="52" ry="14" fill="{pal["muted"]}"/>
        <ellipse cx="642" cy="292" rx="52" ry="14" fill="{pal["muted"]}"/>
      </g>
      <!-- Central golden pedestal lifting luminous core priority compass -->
      {halo(400, 174, 134, pal["accent"], 0.45, 0.16)}
      <rect x="316" y="294" width="168" height="78" rx="12" fill="{pal["cream"]}"/>
      <circle cx="400" cy="174" r="96" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="6"/>
      <polygon points="400,98 424,174 400,250 376,174" fill="{pal["cream"]}"/>
      <polygon points="400,98 424,174 400,174" fill="{pal["accent"]}"/>
      <circle cx="400" cy="174" r="14" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {star4(400, 56, 16, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# BOOK 42 — L'uomo alla ricerca di un senso (Viktor E. Frankl) — 8 scenes
# ---------------------------------------------------------------------------


def _s042_01(pal: dict) -> str:
    """L'ultima libertà: austere barrack lines framing two caring hands breaking one warm loaf of bread."""
    return wrap_svg(f'''
      <!-- Stark horizontal timber lines in deep shadow -->
      {"".join(f'<line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{pal["shadow"]}" stroke-width="6" opacity="0.55"/>' for y in (84, 146, 304, 366))}
      <line x1="158" y1="0" x2="158" y2="450" stroke="{pal["shadow"]}" stroke-width="10" opacity="0.55"/>
      <line x1="642" y1="0" x2="642" y2="450" stroke="{pal["shadow"]}" stroke-width="10" opacity="0.55"/>
      <!-- Warm radiant halo of human dignity inside darkness -->
      {halo(400, 224, 152, pal["accent"], 0.44, 0.18)}
      <!-- Two halves of a warm loaf of bread being shared -->
      <path d="M 388 184 Q 306 184 294 252 Q 294 274 322 274 L 388 274 Z" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <path d="M 412 184 Q 494 184 506 252 Q 506 274 478 274 L 412 274 Z" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Warm golden crumb glow rising between the two halves -->
      <circle cx="400" cy="212" r="7" fill="{pal["cream"]}"/>
      <circle cx="400" cy="242" r="5" fill="{pal["cream"]}"/>
      {star4(400, 142, 16, pal["cream"])}
      <!-- Minimal reaching arms from left and right -->
      <rect x="192" y="254" width="122" height="28" rx="14" fill="{pal["cream"]}"/>
      <rect x="486" y="254" width="122" height="28" rx="14" fill="{pal["cream"]}"/>
    ''')


def _s042_02(pal: dict) -> str:
    """Chi ha un perché: fading calendar date vs steady glowing lantern illuminating a long winding path."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Fading hollow calendar date sheet -->
      <g transform="translate(106, 98)" opacity="0.48">
        <rect x="0" y="0" width="142" height="162" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 6"/>
        <line x1="0" y1="38" x2="142" y2="38" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="71" cy="100" r="28" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 5"/>
      </g>
      <!-- Winding path from lantern going forward into the distance -->
      <path d="M 332 376 Q 442 296 520 278 Q 612 256 678 148" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="10 8" opacity="0.65"/>
      <!-- Center steady glowing lantern -->
      {halo(400, 224, 152, pal["accent"], 0.42, 0.16)}
      <path d="M 374 148 Q 400 112 426 148" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <rect x="358" y="148" width="84" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="348" y="164" width="104" height="126" rx="16" fill="{pal["bg_dark"]}" fill-opacity="0.6" stroke="{pal["cream"]}" stroke-width="4"/>
      <path d="M 400 192 C 378 228 378 258 400 264 C 422 258 422 228 400 192 Z" fill="{pal["accent"]}"/>
      <path d="M 400 218 C 390 236 390 250 400 254 C 410 250 410 236 400 218 Z" fill="{pal["cream"]}"/>
      <rect x="358" y="290" width="84" height="18" rx="6" fill="{pal["cream"]}"/>
      <!-- Distant bright star goal -->
      {star4(686, 134, 22, pal["accent"])}
    ''')


def _s042_03(pal: dict) -> str:
    """Tre fonti di senso: quiet study arch window with 3 radiant glowing orbs illuminating two facing figures."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Arched Vienna study window -->
      <path d="M 222 368 L 222 204 A 178 178 0 0 1 578 204 L 578 368" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.68"/>
      <!-- Constellation of 3 glowing sources of meaning inside the arch -->
      <line x1="400" y1="108" x2="318" y2="196" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      <line x1="400" y1="108" x2="482" y2="196" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      <line x1="318" y1="196" x2="482" y2="196" stroke="{pal["cream"]}" stroke-width="2" opacity="0.45"/>
      <!-- Top orb: Love / sacrifice heart -->
      {halo(400, 108, 46, pal["accent"], 0.45, 0.2)}
      <circle cx="400" cy="108" r="24" fill="{pal["accent"]}"/>
      <path d="M 400 121 C 387 111 386 99 394 97 C 397 96 399 99 400 101 C 401 99 403 96 406 97 C 414 99 413 111 400 121 Z" fill="{pal["cream"]}"/>
      <!-- Left orb: Meaningful work star -->
      <circle cx="318" cy="196" r="22" fill="{pal["cream"]}"/>
      {star4(318, 196, 11, pal["shadow"])}
      <!-- Right orb: Courageous attitude flame -->
      <circle cx="482" cy="196" r="22" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="482" cy="196" r="8" fill="{pal["cream"]}"/>
      <!-- Two calm silhouettes facing each other in dialogue -->
      {figure(278, 224, pal["cream"], 0.78)}
      {figure(522, 224, pal["cream"], 0.78)}
    ''')


def _s042_04(pal: dict) -> str:
    """La felicità non si insegue: calm moonlit book & drifting golden bird descending gently unforced."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Night window moon upper left -->
      <path d="M 148 76 A 38 38 0 1 0 192 132 A 28 28 0 1 1 148 76 Z" fill="{pal["cream"]}" opacity="0.78"/>
      {star4(268, 92, 10, pal["soft"])}
      {star4(664, 116, 12, pal["cream"])}
      <!-- Open peaceful book resting calmly at bottom -->
      <g transform="translate(262, 286)">
        <path d="M 0 18 Q 70 -10 138 18 L 138 82 Q 70 54 0 82 Z" fill="{pal["cream"]}"/>
        <path d="M 276 18 Q 206 -10 138 18 L 138 82 Q 206 54 276 82 Z" fill="{pal["cream"]}" opacity="0.9"/>
        <line x1="138" y1="18" x2="138" y2="82" stroke="{pal["shadow"]}" stroke-width="3"/>
      </g>
      <!-- Gentle dotted spiral floating down unforced -->
      <path d="M 604 102 Q 524 146 474 176 Q 416 208 400 264" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 8" stroke-linecap="round"/>
      <!-- Delicate golden dove/bird landing calmly on the book -->
      {halo(432, 186, 62, pal["accent"], 0.44, 0.16)}
      <path d="M 382 192 Q 418 158 468 176 Q 438 198 462 216 Q 416 226 382 192 Z" fill="{pal["accent"]}"/>
      <circle cx="404" cy="186" r="4" fill="{pal["cream"]}"/>
    ''')


def _s042_05(pal: dict) -> str:
    """La vita ci fa domande: passive figure scrolling on couch vs active figure placing golden keystone."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Passive waiting silhouette slumped on couch staring at dim scroll -->
      <g transform="translate(88, 178)" opacity="0.62">
        <rect x="0" y="128" width="218" height="62" rx="16" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="72" cy="96" r="22" fill="{pal["muted"]}"/>
        <rect x="52" y="122" width="112" height="32" rx="14" fill="{pal["muted"]}"/>
        <!-- Glowing dim screen rectangle floating in front -->
        <rect x="172" y="28" width="44" height="72" rx="8" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- RIGHT: Active figure placing glowing golden keystone into arch -->
      <g transform="translate(468, 92)">
        {halo(134, 96, 86, pal["accent"], 0.44, 0.16)}
        <!-- Structural arch blocks waiting for keystone -->
        <rect x="28" y="148" width="44" height="128" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="196" y="148" width="44" height="128" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
        <path d="M 48 152 A 86 86 0 0 1 102 82" fill="none" stroke="{pal["cream"]}" stroke-width="26" stroke-linecap="round"/>
        <path d="M 220 152 A 86 86 0 0 0 166 82" fill="none" stroke="{pal["cream"]}" stroke-width="26" stroke-linecap="round"/>
        <!-- Radiant golden keystone snapping into place -->
        <polygon points="104,58 164,58 156,104 112,104" fill="{pal["accent"]}"/>
        {star4(134, 34, 14, pal["accent"])}
      </g>
    ''')


def _s042_06(pal: dict) -> str:
    """Il vuoto di senso: Sunday silence hollow circle surrounded by tiny pulsing distracting icons."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Central serene existential hollow circle (quiet emptiness) -->
      <circle cx="400" cy="218" r="118" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5" stroke-dasharray="10 8" opacity="0.72"/>
      <circle cx="400" cy="218" r="68" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <!-- Small lonely calm chair inside the vast ring -->
      <path d="M 374 232 L 374 256 L 426 256 L 426 232" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" opacity="0.75"/>
      <line x1="382" y1="256" x2="382" y2="278" stroke="{pal["cream"]}" stroke-width="5" opacity="0.75"/>
      <line x1="418" y1="256" x2="418" y2="278" stroke="{pal["cream"]}" stroke-width="5" opacity="0.75"/>
      <!-- Small loud distractions orbiting outer rim trying to fill the void -->
      <g>
        <rect x="192" y="132" width="42" height="68" rx="8" fill="{pal["accent"]}"/>
        <circle cx="213" cy="186" r="4" fill="{pal["cream"]}"/>
        <rect x="556" y="128" width="60" height="48" rx="8" fill="{pal["cream"]}"/>
        <path d="M 572 128 A 14 14 0 0 1 600 128" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <polygon points="592,292 612,324 572,324" fill="{pal["accent"]}"/>
        <circle cx="214" cy="296" r="20" fill="{pal["muted"]}" opacity="0.72"/>
      </g>
    ''')


def _s042_07(pal: dict) -> str:
    """L'intenzione paradossa: tight anxiety spiral unraveling playfully into light rising buoyant bubbles."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Tight knotted worry spiral -->
      <g transform="translate(226, 218)">
        <path d="M 0 0 C 0 -22 26 -22 26 0 C 26 38 -36 38 -36 0 C -36 -56 54 -56 54 0 C 54 74 -72 74 -72 0 C -72 -90 88 -90 88 0" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Unraveling curve leading gracefully upward right -->
      <path d="M 314 218 Q 396 218 446 178 Q 510 128 574 118" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="9 7" stroke-linecap="round"/>
      <!-- Playful buoyant bubbles floating freely -->
      {halo(576, 152, 86, pal["accent"], 0.35, 0.14)}
      <circle cx="526" cy="186" r="32" fill="{pal["accent"]}" opacity="0.88"/>
      <circle cx="598" cy="118" r="42" fill="{pal["cream"]}"/>
      <circle cx="628" cy="212" r="24" fill="{pal["accent_soft"]}"/>
      <circle cx="486" cy="122" r="14" fill="{pal["cream"]}" opacity="0.8"/>
      {star4(662, 108, 14, pal["accent"])}
      {star4(456, 232, 11, pal["cream"])}
    ''')


def _s042_08(pal: dict) -> str:
    """La forza dell'umorismo: elegant soup bowl & ladle where golden peas float upward like laughing stars."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Warm candlelit glow dome behind table -->
      {halo(400, 198, 166, pal["accent"], 0.34, 0.14)}
      <!-- Dinner table top -->
      <rect x="148" y="318" width="504" height="18" rx="8" fill="{pal["cream"]}"/>
      <!-- Elegant soup bowl -->
      <path d="M 278 242 L 522 242 C 516 306 468 318 400 318 C 332 318 284 306 278 242 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <ellipse cx="400" cy="242" rx="122" ry="18" fill="{pal["accent"]}" opacity="0.45" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Graceful silver ladle dipping inside -->
      <line x1="400" y1="242" x2="544" y2="118" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="548" cy="114" r="10" fill="{pal["cream"]}"/>
      <!-- Golden peas floating merrily upward like tiny warm stars/smiles -->
      <circle cx="348" cy="186" r="11" fill="{pal["accent"]}"/>
      <circle cx="394" cy="152" r="13" fill="{pal["accent"]}"/>
      <circle cx="446" cy="176" r="10" fill="{pal["cream"]}"/>
      <circle cx="364" cy="118" r="8" fill="{pal["cream"]}"/>
      <circle cx="432" cy="108" r="9" fill="{pal["accent"]}"/>
      {star4(322, 134, 13, pal["accent"])}
      {star4(474, 136, 12, pal["cream"])}
      <!-- Subtle warm smiling arc above bowl -->
      <path d="M 358 274 Q 400 296 442 274" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
    ''')


SCENES_BY_BOOK: dict[int, list] = {
    38: [
        _s038_01,
        _s038_02,
        _s038_03,
        _s038_04,
        _s038_05,
        _s038_06,
        _s038_07,
        _s038_08,
        _s038_09,
    ],
    39: [
        _s039_01,
        _s039_02,
        _s039_03,
        _s039_04,
        _s039_05,
        _s039_06,
        _s039_07,
    ],
    82: [
        _s082_01,
        _s082_02,
        _s082_03,
        _s082_04,
        _s082_05,
        _s082_06,
        _s082_07,
        _s082_08,
        _s082_09,
    ],
    89: [
        _s089_01,
        _s089_02,
        _s089_03,
        _s089_04,
        _s089_05,
        _s089_06,
        _s089_07,
        _s089_08,
        _s089_09,
        _s089_10,
    ],
    42: [
        _s042_01,
        _s042_02,
        _s042_03,
        _s042_04,
        _s042_05,
        _s042_06,
        _s042_07,
        _s042_08,
    ],
}
