import math
from .base import wrap_svg, floor_band, halo, star4


def s01_contrarian(p: dict) -> str:
    """Lone luminous contrarian prism facing a row of uniform gray cubes."""
    cubes = "".join(f'<rect x="{88 + i * 74}" y="226" width="52" height="52" rx="6" fill="{p["muted"]}" opacity="0.45"/>' for i in range(4))
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {cubes}
      {halo(584, 212, 118, p["accent"], 0.55, 0.18)}
      <polygon points="584,112 664,212 584,312 504,212" fill="{p["accent"]}"/>
      <polygon points="584,152 628,212 584,272 540,212" fill="{p["cream"]}"/>
    ''')


def s02_monopoly(p: dict) -> str:
    """Crowded warring identical shops vs serene towering R&D spire."""
    shops = "".join(f'<rect x="{86 + i * 68}" y="274" width="50" height="92" rx="4" fill="{p["muted"]}" opacity="0.48"/>' for i in range(4))
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {shops}
      {halo(576, 178, 128, p["accent"], 0.45, 0.14)}
      <rect x="524" y="122" width="104" height="244" rx="8" fill="{p["cream"]}"/>
      <polygon points="524,122 576,58 628,122" fill="{p["accent"]}"/>
      <rect x="556" y="176" width="40" height="40" rx="6" fill="{p["accent"]}"/>
      <rect x="556" y="236" width="40" height="40" rx="6" fill="{p["bg_dark"]}"/>
    ''')


def s03_start_small(p: dict) -> str:
    """Tight glowing campus core expanding cleanly into concentric market rings."""
    return wrap_svg(f'''
      <circle cx="400" cy="224" r="176" fill="none" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.28"/>
      <circle cx="400" cy="224" r="126" fill="none" stroke="{p["accent"]}" stroke-width="3" opacity="0.58"/>
      <circle cx="400" cy="224" r="76" fill="{p["cream"]}" fill-opacity="0.16" stroke="{p["cream"]}" stroke-width="3"/>
      {halo(400, 224, 48, p["accent"], 0.65, 0.25)}
      <circle cx="400" cy="224" r="28" fill="{p["accent"]}"/>
    ''')


def s04_power_law(p: dict) -> str:
    """Portfolio chart dominated by one sky-high power-law bar dwarfing all others."""
    bars = "".join(
        f'<rect x="{126 + i * 68}" y="{356 - h}" width="46" height="{h}" rx="4" fill="{p["accent"] if i == 6 else p["muted"]}" opacity="{1 if i == 6 else 0.48}"/>'
        for i, h in enumerate([16, 22, 18, 28, 36, 48, 276])
    )
    return wrap_svg(f'''
      {floor_band(p, 356)}
      {bars}
      {star4(557, 56, 18, p["cream"])}
    ''')


def s05_secrets(p: dict) -> str:
    """Three doors: open obvious, bricked impossible, glowing secret keyhole revealing hidden home."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Door 1: open simple -->
      <rect x="114" y="136" width="128" height="230" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      <!-- Door 2: solid impossible -->
      <rect x="336" y="136" width="128" height="230" rx="8" fill="{p["muted"]}" opacity="0.45"/>
      <line x1="364" y1="214" x2="436" y2="286" stroke="{p["bg_dark"]}" stroke-width="8"/>
      <line x1="436" y1="214" x2="364" y2="286" stroke="{p["bg_dark"]}" stroke-width="8"/>
      <!-- Door 3: glowing secret keyhole -->
      {halo(622, 248, 108, p["accent"], 0.55, 0.18)}
      <rect x="558" y="136" width="128" height="230" rx="8" fill="{p["accent"]}"/>
      <circle cx="622" cy="226" r="24" fill="{p["cream"]}"/>
      <polygon points="610,236 634,236 644,296 600,296" fill="{p["cream"]}"/>
    ''')


def s06_last_mover(p: dict) -> str:
    """Early sprinter fading behind vs enduring fortress crowning the finish."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Fading early sprinter bar -->
      <rect x="138" y="216" width="104" height="150" rx="6" fill="{p["muted"]}" opacity="0.35" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <line x1="274" y1="264" x2="412" y2="264" stroke="{p["accent"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <!-- Enduring fortress monument -->
      <rect x="444" y="146" width="212" height="220" rx="10" fill="{p["cream"]}"/>
      <rect x="444" y="114" width="44" height="32" fill="{p["accent"]}"/>
      <rect x="528" y="114" width="44" height="32" fill="{p["accent"]}"/>
      <rect x="612" y="114" width="44" height="32" fill="{p["accent"]}"/>
      <circle cx="550" cy="242" r="36" fill="{p["accent"]}"/>
    ''')


def s07_definite_optimism(p: dict) -> str:
    """Definite plan: bold suspension bridge & ascending rocket arc."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Suspension bridge towers & cables -->
      <rect x="196" y="176" width="24" height="180" fill="{p["cream"]}"/>
      <rect x="580" y="176" width="24" height="180" fill="{p["cream"]}"/>
      <path d="M 68 316 Q 136 286 208 182 Q 400 286 592 182 Q 664 286 732 316" fill="none" stroke="{p["accent"]}" stroke-width="5"/>
      <line x1="68" y1="316" x2="732" y2="316" stroke="{p["cream"]}" stroke-width="7"/>
      <!-- Rocket trajectory overhead -->
      <path d="M 152 146 Q 400 26 648 96" fill="none" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="6 8" opacity="0.6"/>
      {star4(658, 98, 22, p["accent"])}
    ''')


SCENES = [
    s01_contrarian, s02_monopoly, s03_start_small, s04_power_law,
    s05_secrets, s06_last_mover, s07_definite_optimism,
]
