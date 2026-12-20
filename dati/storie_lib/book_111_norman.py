from .base import wrap_svg, floor_band, split_divider, halo, checkmark


def s01_norman_doors(p: dict) -> str:
    """Ambiguous glass door with identical handles vs intuitive push-plate & pull-handle."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Confusing twin-handle door -->
      <rect x="116" y="76" width="168" height="290" rx="8" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="4"/>
      <rect x="192" y="168" width="16" height="92" rx="4" fill="{p["muted"]}"/>
      <circle cx="200" cy="118" r="18" fill="none" stroke="{p["muted"]}" stroke-width="3"/>
      <!-- RIGHT: Clear flat push plate -->
      <rect x="516" y="76" width="168" height="290" rx="8" fill="{p["bg_mid"]}" stroke="{p["cream"]}" stroke-width="4"/>
      <rect x="546" y="158" width="108" height="108" rx="6" fill="{p["accent"]}"/>
      {checkmark(600, 212, 24, p["cream"], p["bg_dark"])}
    ''')


def s02_signifiers(p: dict) -> str:
    """Invisible flat tile vs raised 3D tactile button inviting a clear press."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: Invisible flat dashed outline -->
      <rect x="116" y="176" width="168" height="92" rx="18" fill="none" stroke="{p["muted"]}" stroke-width="3" stroke-dasharray="7 7"/>
      <!-- RIGHT: Raised tactile glowing button -->
      <rect x="516" y="192" width="168" height="92" rx="18" fill="{p["shadow"]}"/>
      <rect x="516" y="170" width="168" height="92" rx="18" fill="{p["accent"]}"/>
      <circle cx="600" cy="216" r="22" fill="{p["cream"]}"/>
    ''')


def s03_stove(p: dict) -> str:
    """Confusing inline stove knobs vs natural 2x2 spatial mapping matching burners."""
    burners_l = [(152, 134), (248, 134), (152, 222), (248, 222)]
    b_l = "".join(f'<circle cx="{x}" cy="{y}" r="28" fill="none" stroke="{p["muted"]}" stroke-width="5"/>' for x, y in burners_l)
    k_l = "".join(f'<circle cx="{130 + i * 46}" cy="316" r="14" fill="{p["muted"]}" opacity="0.6"/>' for i in range(4))
    burners_r = [(544, 134), (644, 134), (544, 222), (644, 222)]
    b_r = "".join(f'<circle cx="{x}" cy="{y}" r="28" fill="none" stroke="{p["accent"] if i == 0 else p["cream"]}" stroke-width="5"/>' for i, (x, y) in enumerate(burners_r))
    k_r = "".join(f'<circle cx="{568 if i % 2 == 0 else 620}" cy="{296 if i < 2 else 338}" r="14" fill="{p["accent"] if i == 0 else p["cream"]}"/>' for i in range(4))
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      {b_l}{k_l}
      {b_r}{k_r}
    ''')


def s04_thermostat(p: dict) -> str:
    """Maxed thermostat dial vs constant steady linear heating slope."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Dial left maxed out -->
      <circle cx="216" cy="212" r="96" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="5"/>
      <path d="M 142 256 A 84 84 0 1 1 290 256" fill="none" stroke="{p["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <line x1="216" y1="212" x2="278" y2="246" stroke="{p["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="216" cy="212" r="14" fill="{p["accent"]}"/>
      <!-- Steady constant heating slope right -->
      <line x1="406" y1="308" x2="722" y2="308" stroke="{p["muted"]}" stroke-width="2.5"/>
      <line x1="422" y1="308" x2="692" y2="118" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <line x1="422" y1="168" x2="722" y2="168" stroke="{p["cream"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.6"/>
    ''')


def s05_control_panel(p: dict) -> str:
    """Wall of confusing identical dials vs clean grouped ergonomic control zones."""
    bad = "".join(f'<circle cx="{120 + (i % 4) * 52}" cy="{142 + (i // 4) * 54}" r="16" fill="{p["muted"]}" opacity="0.45"/>' for i in range(12))
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      {bad}
      <!-- Right: Cleanly grouped zones -->
      <rect x="466" y="114" width="246" height="92" rx="14" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <circle cx="534" cy="160" r="24" fill="{p["accent"]}"/>
      <circle cx="644" cy="160" r="24" fill="{p["cream"]}"/>
      <rect x="466" y="232" width="246" height="84" rx="14" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="3"/>
      <rect x="504" y="264" width="170" height="20" rx="10" fill="{p["accent"]}"/>
    ''')


def s06_feedback(p: dict) -> str:
    """Unlit elevator button vs instant glowing confirmation feedback ring."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <circle cx="200" cy="212" r="64" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="5"/>
      <polygon points="200,186 222,226 178,226" fill="{p["muted"]}" opacity="0.45"/>
      <!-- Right glowing confirmation ripple -->
      {halo(600, 212, 128, p["accent"], 0.65, 0.22)}
      <circle cx="600" cy="212" r="64" fill="{p["accent"]}"/>
      <polygon points="600,182 626,226 574,226" fill="{p["cream"]}"/>
    ''')


def s07_constraints(p: dict) -> str:
    """Geometric puzzle/Lego moto pieces snapping naturally together with zero ambiguity."""
    return wrap_svg(f'''
      {floor_band(p, 356)}
      <!-- Interlocking geometric bike bricks -->
      <circle cx="256" cy="274" r="56" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="8"/>
      <circle cx="544" cy="274" r="56" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="8"/>
      <rect x="256" y="184" width="288" height="62" rx="14" fill="{p["accent"]}"/>
      <rect x="336" y="142" width="128" height="42" rx="10" fill="{p["cream"]}"/>
      <circle cx="256" cy="274" r="18" fill="{p["accent"]}"/>
      <circle cx="544" cy="274" r="18" fill="{p["accent"]}"/>
    ''')


SCENES = [
    s01_norman_doors, s02_signifiers, s03_stove, s04_thermostat,
    s05_control_panel, s06_feedback, s07_constraints,
]
