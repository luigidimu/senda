from .base import wrap_svg, floor_band, split_divider, halo, figure, checkmark


def s01_bollingen(p: dict) -> str:
    """Jung's stone Bollingen tower by calm lake shielded from distant noise waves."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Calm moon & lake -->
      <circle cx="626" cy="112" r="32" fill="{p["accent"]}"/>
      <line x1="48" y1="356" x2="752" y2="356" stroke="{p["cream"]}" stroke-width="2.5"/>
      <!-- Distant faint signal waves blocked -->
      <path d="M 134 152 A 76 76 0 0 1 134 252" fill="none" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="5 6" opacity="0.45"/>
      <path d="M 102 126 A 110 110 0 0 1 102 278" fill="none" stroke="{p["muted"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.3"/>
      <!-- Stone Bollingen tower -->
      <rect x="332" y="138" width="136" height="218" fill="{p["cream"]}"/>
      <polygon points="316,138 400,72 484,138" fill="{p["accent"]}"/>
      <rect x="382" y="198" width="36" height="52" rx="18" fill="{p["accent"]}"/>
      <rect x="372" y="294" width="56" height="62" rx="28" fill="{p["shadow"]}"/>
    ''')


def s02_residue(p: dict) -> str:
    """Trailing ghost threads from unfinished Task A tugging backward on Task B."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Task A unfinished on left -->
      <rect x="116" y="148" width="146" height="146" rx="14" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4" stroke-dasharray="8 6"/>
      <rect x="148" y="188" width="82" height="14" rx="4" fill="{p["muted"]}"/>
      <!-- Pulling attention residue threads -->
      <path d="M 262 184 Q 396 146 522 188" fill="none" stroke="{p["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <path d="M 262 224 Q 400 264 522 224" fill="none" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="7 6" opacity="0.72"/>
      <!-- Task B dragged backward on right -->
      <rect x="522" y="148" width="146" height="146" rx="14" fill="{p["cream"]}"/>
      <circle cx="595" cy="221" r="28" fill="{p["accent"]}"/>
    ''')


def s03_rhythms(p: dict) -> str:
    """Four clean rhythmic calendar patterns showing distinct deep-work styles."""
    panels = []
    patterns = [
        [1, 1, 1, 1, 1, 0],
        [0, 1, 0, 1, 0, 1],
        [1, 0, 0, 1, 1, 0],
        [1, 1, 0, 0, 1, 1],
    ]
    for i, pat in enumerate(patterns):
        x0 = 88 + i * 162
        cells = "".join(
            f'<rect x="{x0 + 18 + (k % 2) * 52}" y="{134 + (k // 2) * 52}" width="38" height="38" rx="6" fill="{p["accent"] if v else p["shadow"]}" stroke="{p["cream"] if v else p["muted"]}" stroke-width="2" opacity="{1 if v else 0.45}"/>'
            for k, v in enumerate(pat)
        )
        panels.append(f'<rect x="{x0}" y="112" width="138" height="196" rx="12" fill="none" stroke="{p["cream"]}" stroke-width="2" opacity="0.35"/>{cells}')
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {"".join(panels)}
    ''')


def s04_boredom(p: dict) -> str:
    """Calm waiting figure with phone tucked out of sight in peaceful open space."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {halo(400, 178, 128, p["cream"], 0.25, 0.08)}
      {figure(400, 152, p["cream"], 1.05)}
      <!-- Subtle glowing phone resting quiet & dark off to the side -->
      <rect x="606" y="294" width="44" height="72" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3" opacity="0.55"/>
      <line x1="614" y1="306" x2="642" y2="354" stroke="{p["accent"]}" stroke-width="2.5" opacity="0.5"/>
    ''')


def s05_time_blocks(p: dict) -> str:
    """Crisp time-blocked notebook page deflecting scattered floating chat bubbles."""
    return wrap_svg(f'''
      {floor_band(p, 370)}
      <!-- Structured time-block notebook center -->
      <rect x="276" y="76" width="248" height="278" rx="14" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
      <rect x="304" y="106" width="192" height="62" rx="8" fill="{p["accent"]}"/>
      <rect x="304" y="182" width="192" height="78" rx="8" fill="{p["cream"]}" opacity="0.88"/>
      <rect x="304" y="274" width="192" height="50" rx="8" fill="{p["muted"]}" opacity="0.6"/>
      <!-- Bounced/deflected chat bubbles outside -->
      <circle cx="152" cy="148" r="28" fill="none" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="5 5" opacity="0.5"/>
      <circle cx="652" cy="248" r="32" fill="none" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="5 5" opacity="0.5"/>
      <circle cx="176" cy="286" r="20" fill="none" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="5 5" opacity="0.4"/>
    ''')


def s06_shutdown(p: dict) -> str:
    """Closing laptop with golden checkmark lock & warm evening dinner lamp glowing on."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Closed laptop with golden check -->
      <rect x="108" y="264" width="196" height="16" rx="4" fill="{p["cream"]}"/>
      <rect x="122" y="246" width="168" height="18" rx="4" fill="{p["muted"]}"/>
      {checkmark(206, 178, 36, p["accent"], p["cream"])}
      <!-- RIGHT: Warm evening pendant lamp -->
      <line x1="600" y1="0" x2="600" y2="124" stroke="{p["cream"]}" stroke-width="3"/>
      <polygon points="596,124 604,124 726,356 474,356" fill="{p["accent"]}" opacity="0.16"/>
      <path d="M 526 176 A 74 58 0 0 1 674 176 Z" fill="{p["cream"]}"/>
      <circle cx="600" cy="180" r="18" fill="{p["accent"]}"/>
    ''')


def s07_craftsman(p: dict) -> str:
    """Neat workbench with 3 select craftsman tools vs noisy heap of unused tiles."""
    heap = "".join(f'<rect x="{506 + (i % 4) * 44}" y="{256 - (i // 4) * 44}" width="32" height="32" rx="6" fill="{p["muted"]}" opacity="0.32" transform="rotate({(i * 17) % 30 - 15} {522 + (i % 4) * 44} {272 - (i // 4) * 44})"/>' for i in range(9))
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {split_divider(p, 400, True)}
      <!-- LEFT: 3 prized essential tools hanging straight -->
      <line x1="92" y1="118" x2="316" y2="118" stroke="{p["cream"]}" stroke-width="4"/>
      <rect x="122" y="138" width="24" height="148" rx="6" fill="{p["cream"]}"/>
      <rect x="192" y="138" width="24" height="148" rx="6" fill="{p["accent"]}"/>
      <rect x="262" y="138" width="24" height="148" rx="6" fill="{p["cream"]}"/>
      <circle cx="134" cy="138" r="14" fill="{p["accent"]}"/>
      <circle cx="204" cy="138" r="14" fill="{p["cream"]}"/>
      <circle cx="274" cy="138" r="14" fill="{p["accent"]}"/>
      <!-- RIGHT: Cluttered scattered app heap -->
      {heap}
    ''')


def s08_scoreboard(p: dict) -> str:
    """Desk monitor beside physical rising tally scoreboard marking deep hours."""
    marks = "".join(
        f'<rect x="{466 + (i % 5) * 38}" y="{134 + (i // 5) * 54}" width="20" height="36" rx="4" fill="{p["accent"] if i >= 8 else p["cream"]}"/>'
        for i in range(13)
    )
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Monitor left -->
      <rect x="92" y="148" width="248" height="156" rx="12" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4"/>
      <rect x="184" y="304" width="64" height="42" fill="{p["muted"]}"/>
      <!-- Physical tally scoreboard right -->
      <rect x="424" y="92" width="268" height="248" rx="14" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="4"/>
      {marks}
    ''')


def s09_fixed_schedule(p: dict) -> str:
    """Crisp 5:30 fixed clock funneling tasks sharply without spillover."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <circle cx="400" cy="212" r="126" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="5"/>
      <!-- 9-to-5:30 bright wedge -->
      <path d="M 400 212 L 400 100 A 112 112 0 1 1 288 212 Z" fill="{p["accent"]}" opacity="0.28"/>
      <line x1="400" y1="212" x2="400" y2="112" stroke="{p["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <line x1="400" y1="212" x2="482" y2="212" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <circle cx="400" cy="212" r="14" fill="{p["cream"]}"/>
      <!-- Hard stop barrier line on right -->
      <line x1="592" y1="74" x2="592" y2="352" stroke="{p["accent"]}" stroke-width="6"/>
      <rect x="598" y="196" width="84" height="32" rx="6" fill="{p["accent"]}"/>
    ''')


def s10_hard_to_reach(p: dict) -> str:
    """One crisp direct appointment pin cutting through five tangled email envelopes."""
    envs = "".join(
        f'<rect x="{88 + i * 28}" y="{112 + (i % 2) * 148}" width="78" height="48" rx="6" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="2.5" opacity="0.45"/>'
        for i in range(5)
    )
    return wrap_svg(f'''
      {envs}
      <!-- Single direct decisive arrow cutting cleanly across -->
      <line x1="126" y1="224" x2="644" y2="224" stroke="{p["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="678,224 632,196 632,252" fill="{p["accent"]}"/>
      {halo(126, 224, 38, p["cream"], 0.45, 0.14)}
      <circle cx="126" cy="224" r="16" fill="{p["cream"]}"/>
    ''')


SCENES = [
    s01_bollingen, s02_residue, s03_rhythms, s04_boredom, s05_time_blocks,
    s06_shutdown, s07_craftsman, s08_scoreboard, s09_fixed_schedule, s10_hard_to_reach,
]
