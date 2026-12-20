import math
from .base import wrap_svg, floor_band, halo, checkmark


def s01_seal_boats(p: dict) -> str:
    """Two surf boats on waves — golden helm leader lifting Boat VI to first."""
    return wrap_svg(f'''
      <rect x="0" y="294" width="800" height="156" fill="{p["shadow"]}" opacity="0.6"/>
      <path d="M 0 294 Q 100 272 200 294 T 400 294 T 600 294 T 800 294" fill="none" stroke="{p["cream"]}" stroke-width="3.5" opacity="0.5"/>
      <!-- Trailing boat -->
      <ellipse cx="222" cy="286" rx="92" ry="26" fill="{p["muted"]}"/>
      <circle cx="176" cy="242" r="14" fill="{p["muted"]}"/>
      <circle cx="222" cy="242" r="14" fill="{p["muted"]}"/>
      <circle cx="268" cy="242" r="14" fill="{p["muted"]}"/>
      <!-- Leading boat driven by bright accent leader -->
      {halo(576, 206, 98, p["accent"], 0.45, 0.14)}
      <ellipse cx="576" cy="264" rx="108" ry="30" fill="{p["cream"]}"/>
      <circle cx="522" cy="214" r="16" fill="{p["cream"]}"/>
      <circle cx="576" cy="214" r="16" fill="{p["cream"]}"/>
      <circle cx="634" cy="202" r="22" fill="{p["accent"]}"/>
    ''')


def s02_take_blame(p: dict) -> str:
    """Commander stepping forward absorbing arrows into one resolute shield."""
    arrows = "".join(
        f'<line x1="{x}" y1="{y}" x2="346" y2="{y + 34}" stroke="{p["cream"]}" stroke-width="4" opacity="0.55"/>'
        for x, y in [(94, 134), (82, 202), (104, 266)]
    )
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {arrows}
      {halo(400, 212, 128, p["accent"], 0.45, 0.16)}
      <polygon points="400,88 518,136 498,274 400,342 302,274 282,136" fill="{p["accent"]}"/>
      <polygon points="400,122 486,158 470,256 400,308 330,256 314,158" fill="{p["bg_dark"]}"/>
      <circle cx="400" cy="214" r="28" fill="{p["cream"]}"/>
    ''')


def s03_believe_why(p: dict) -> str:
    """Leader's internal compass projecting clear beacon across aligned squad dots."""
    dots = "".join(f'<circle cx="{518 + i * 54}" cy="224" r="18" fill="{p["cream"]}"/>' for i in range(4))
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <polygon points="228,224 734,116 734,332" fill="{p["accent"]}" opacity="0.16"/>
      {halo(204, 224, 92, p["accent"], 0.5, 0.18)}
      <circle cx="204" cy="224" r="56" fill="{p["accent"]}"/>
      <polygon points="204,186 220,224 204,262 188,224" fill="{p["cream"]}"/>
      {dots}
    ''')


def s04_cover_move(p: dict) -> str:
    """Pod A protective shield arc covering Pod B's forward advance."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Team A shield arc -->
      <path d="M 244 114 A 118 118 0 0 1 244 334" fill="none" stroke="{p["accent"]}" stroke-width="18" stroke-linecap="round"/>
      <circle cx="192" cy="224" r="32" fill="{p["accent"]}"/>
      <!-- Team B advancing cleanly forward -->
      <line x1="358" y1="224" x2="626" y2="224" stroke="{p["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <polygon points="658,224 612,194 612,254" fill="{p["cream"]}"/>
      <circle cx="436" cy="224" r="24" fill="{p["cream"]}"/>
    ''')


def s05_keep_simple(p: dict) -> str:
    """Tangled 10-node chart crossed out beside crisp 3-bar order card."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Left tangled knot -->
      <g opacity="0.42">
        <rect x="88" y="108" width="242" height="214" rx="12" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
        <polyline points="122,148 268,162 142,218 286,262 196,292" fill="none" stroke="{p["cream"]}" stroke-width="4"/>
        <line x1="112" y1="132" x2="306" y2="298" stroke="{p["accent"]}" stroke-width="5"/>
      </g>
      <!-- Right crisp 3-bar card -->
      <rect x="466" y="108" width="242" height="214" rx="14" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="4"/>
      <rect x="504" y="156" width="166" height="18" rx="6" fill="{p["accent"]}"/>
      <rect x="504" y="202" width="136" height="18" rx="6" fill="{p["cream"]}"/>
      <rect x="504" y="248" width="104" height="18" rx="6" fill="{p["cream"]}" opacity="0.8"/>
    ''')


def s06_prioritize(p: dict) -> str:
    """Six chaotic alerts paused while crisp radar locks solely onto Target #1."""
    alerts = [(146, 134), (654, 138), (126, 294), (674, 292), (242, 336), (558, 334)]
    a_svg = "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="none" stroke="{p["muted"]}" stroke-width="2.5" stroke-dasharray="4 5" opacity="0.45"/>' for x, y in alerts)
    return wrap_svg(f'''
      {a_svg}
      {halo(400, 212, 128, p["accent"], 0.6, 0.16)}
      <circle cx="400" cy="212" r="76" fill="none" stroke="{p["cream"]}" stroke-width="4"/>
      <line x1="400" y1="108" x2="400" y2="316" stroke="{p["accent"]}" stroke-width="3"/>
      <line x1="296" y1="212" x2="504" y2="212" stroke="{p["accent"]}" stroke-width="3"/>
      <circle cx="400" cy="212" r="24" fill="{p["accent"]}"/>
      <circle cx="400" cy="212" r="9" fill="{p["cream"]}"/>
    ''')


def s07_decentralized(p: dict) -> str:
    """Three autonomous 4-dot pods moving cleanly inside one shared mission ring."""
    pods = [(400, 126), (254, 292), (546, 292)]
    pod_svg = []
    for cx, cy in pods:
        pod_svg.append(f'<circle cx="{cx}" cy="{cy}" r="52" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="3.5"/>')
        pod_svg.append(f'<circle cx="{cx - 16}" cy="{cy - 14}" r="9" fill="{p["cream"]}"/>')
        pod_svg.append(f'<circle cx="{cx + 16}" cy="{cy - 14}" r="9" fill="{p["cream"]}"/>')
        pod_svg.append(f'<circle cx="{cx - 16}" cy="{cy + 14}" r="9" fill="{p["cream"]}"/>')
        pod_svg.append(f'<circle cx="{cx + 16}" cy="{cy + 14}" r="11" fill="{p["accent"]}"/>')
    return wrap_svg(f'''
      <circle cx="400" cy="228" r="168" fill="none" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="6 8" opacity="0.35"/>
      {"".join(pod_svg)}
    ''')


SCENES = [
    s01_seal_boats, s02_take_blame, s03_believe_why, s04_cover_move,
    s05_keep_simple, s06_prioritize, s07_decentralized,
]
