from .base import wrap_svg, floor_band, split_divider, halo, figure, checkmark


def s01_iceberg(p: dict) -> str:
    """Meeting iceberg: small calendar facts on top, deep heart & mirror layers underneath."""
    return wrap_svg(f'''
      <rect x="0" y="182" width="800" height="268" fill="{p["shadow"]}" opacity="0.62"/>
      <line x1="48" y1="182" x2="752" y2="182" stroke="{p["accent"]}" stroke-width="3.5"/>
      <!-- Surface tip: calendar fact -->
      <polygon points="326,182 400,72 474,182" fill="{p["cream"]}"/>
      <!-- Submerged vast layers (feelings + identity) -->
      <polygon points="298,188 502,188 594,284 400,398 206,284" fill="{p["bg_mid"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <line x1="216" y1="284" x2="584" y2="284" stroke="{p["cream"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.5"/>
      <!-- Layer 2: feelings heart -->
      <path d="M 400 264 C 378 248 376 226 390 222 C 396 220 399 225 400 229 C 401 225 404 220 410 222 C 424 226 422 248 400 264 Z" fill="{p["accent"]}"/>
      <!-- Layer 3: identity mirror circle -->
      <circle cx="400" cy="336" r="24" fill="none" stroke="{p["cream"]}" stroke-width="3.5"/>
      <circle cx="400" cy="336" r="9" fill="{p["accent"]}"/>
    ''')


def s02_two_frames(p: dict) -> str:
    """Two different picture frames uniting into one harmonious toast."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Two angled frames tilting inward -->
      <g transform="translate(186, 118) rotate(-8)">
        <rect x="0" y="0" width="168" height="196" rx="10" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="4"/>
        <circle cx="84" cy="86" r="34" fill="{p["cream"]}" opacity="0.82"/>
        <rect x="34" y="138" width="100" height="18" rx="4" fill="{p["muted"]}"/>
      </g>
      <g transform="translate(446, 118) rotate(8)">
        <rect x="0" y="0" width="168" height="196" rx="10" fill="{p["shadow"]}" stroke="{p["accent"]}" stroke-width="4"/>
        <polygon points="84,48 128,118 40,118" fill="{p["accent"]}"/>
        <rect x="34" y="138" width="100" height="18" rx="4" fill="{p["muted"]}"/>
      </g>
      <!-- Shared glowing bridge dot uniting both -->
      {halo(400, 214, 48, p["accent"], 0.55, 0.2)}
      <circle cx="400" cy="214" r="20" fill="{p["cream"]}"/>
      <circle cx="400" cy="214" r="8" fill="{p["accent"]}"/>
    ''')


def s03_intent_impact(p: dict) -> str:
    """Hurried clock inside speaker bubble vs sharp impact arrow hitting listener."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {figure(192, 168, p["cream"], 0.9)}
      <!-- Innocent hurried clock thought bubble -->
      <circle cx="192" cy="82" r="38" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="3"/>
      <line x1="192" y1="82" x2="192" y2="56" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="192" y1="82" x2="212" y2="92" stroke="{p["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- Sharp impact arrow between them -->
      <line x1="286" y1="224" x2="508" y2="224" stroke="{p["accent"]}" stroke-width="7"/>
      <polygon points="528,224 494,202 494,246" fill="{p["accent"]}"/>
      <!-- Shock ripple on listener -->
      {figure(608, 168, p["cream"], 0.9)}
      <path d="M 548 184 A 56 56 0 0 0 548 264" fill="none" stroke="{p["accent"]}" stroke-width="4"/>
    ''')


def s04_contribution(p: dict) -> str:
    """Three nodes inspecting a broken link around a central checklist instead of pointing fingers."""
    pts = [(228, 134), (572, 134), (400, 326)]
    links = "".join(f'<line x1="400" y1="210" x2="{x}" y2="{y}" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0.55"/>' for x, y in pts)
    nodes = "".join(f'<circle cx="{x}" cy="{y}" r="34" fill="{p["shadow"]}" stroke="{p["cream"] if i < 2 else p["accent"]}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="12" fill="{p["accent"] if i == 2 else p["cream"]}"/>' for i, (x, y) in enumerate(pts))
    return wrap_svg(f'''
      <circle cx="400" cy="210" r="168" fill="none" stroke="{p["muted"]}" stroke-width="1.5" stroke-dasharray="4 6" opacity="0.35"/>
      {links}
      {nodes}
      <!-- Broken link repaired at center -->
      {halo(400, 210, 56, p["accent"], 0.5, 0.16)}
      <circle cx="400" cy="210" r="32" fill="{p["accent"]}"/>
      {checkmark(400, 210, 32, p["accent"], p["cream"])}
    ''')


def s05_third_story(p: dict) -> str:
    """Midnight apartment wall music notes softening into calm headphones."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Wall divider -->
      <rect x="388" y="64" width="24" height="302" fill="{p["shadow"]}" stroke="{p["cream"]}" stroke-width="2"/>
      <!-- Left: harsh jagged midnight sound waves -->
      <polyline points="116,204 162,152 204,254 252,144 294,242 356,204" fill="none" stroke="{p["accent"]}" stroke-width="6" stroke-linejoin="miter"/>
      <circle cx="102" cy="108" r="24" fill="{p["cream"]}" opacity="0.85"/>
      <circle cx="114" cy="100" r="20" fill="{p["bg_dark"]}"/>
      <!-- Right: peaceful headphones & neutral circle -->
      {halo(596, 212, 92, p["cream"], 0.35, 0.1)}
      <path d="M 526 226 A 70 70 0 0 1 666 226" fill="none" stroke="{p["cream"]}" stroke-width="10"/>
      <rect x="508" y="218" width="28" height="62" rx="12" fill="{p["accent"]}"/>
      <rect x="656" y="218" width="28" height="62" rx="12" fill="{p["accent"]}"/>
    ''')


def s06_and_not_but(p: dict) -> str:
    """Brick wall 'ma' divider replaced by open golden bridge arc 'e'."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      {split_divider(p, 400, True)}
      <!-- LEFT: solid brick wall -->
      {"".join(f'<rect x="{126 + (r % 2) * 16}" y="{142 + r * 36}" width="132" height="26" fill="{p["muted"]}" opacity="0.45"/>' for r in range(6))}
      <!-- RIGHT: luminous golden open arc joining both circles -->
      <circle cx="516" cy="252" r="46" fill="{p["cream"]}"/>
      <circle cx="684" cy="252" r="46" fill="{p["accent"]}"/>
      <path d="M 516 206 Q 600 106 684 206" fill="none" stroke="{p["accent"]}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="600" cy="156" r="14" fill="{p["cream"]}"/>
    ''')


def s07_kettle(p: dict) -> str:
    """Simmering kettle venting sharp steam spikes under calm desk mask."""
    return wrap_svg(f'''
      {floor_band(p, 366)}
      <!-- Minimalist desk top hiding kettle below -->
      <rect x="132" y="138" width="536" height="18" rx="6" fill="{p["cream"]}"/>
      <line x1="168" y1="156" x2="168" y2="366" stroke="{p["cream"]}" stroke-width="6"/>
      <line x1="632" y1="156" x2="632" y2="366" stroke="{p["cream"]}" stroke-width="6"/>
      <!-- Glowing pressure kettle underneath -->
      {halo(400, 294, 96, p["accent"], 0.45, 0.2)}
      <path d="M 326 362 A 74 74 0 0 1 474 362 Z" fill="{p["accent"]}"/>
      <rect x="372" y="274" width="56" height="18" rx="6" fill="{p["cream"]}"/>
      <!-- Sharp rising steam spikes piercing upward -->
      <path d="M 400 264 Q 368 228 400 202 Q 432 178 400 156" fill="none" stroke="{p["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <line x1="346" y1="244" x2="316" y2="188" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
      <line x1="454" y1="244" x2="484" y2="188" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.65"/>
    ''')


def s08_kintsugi(p: dict) -> str:
    """Harsh black/white split mirror vs unified sphere healed by golden kintsugi seam."""
    return wrap_svg(f'''
      {split_divider(p, 400, True)}
      <!-- LEFT: stark split black/white halves -->
      <path d="M 200 124 A 100 100 0 0 0 200 324 Z" fill="{p["cream"]}"/>
      <path d="M 200 124 A 100 100 0 0 1 200 324 Z" fill="{p["shadow"]}" stroke="{p["muted"]}" stroke-width="3"/>
      <!-- RIGHT: whole luminous sphere with delicate golden kintsugi seam -->
      {halo(600, 224, 132, p["accent"], 0.4, 0.14)}
      <circle cx="600" cy="224" r="100" fill="{p["cream"]}"/>
      <polyline points="552,138 588,202 566,246 626,312" fill="none" stroke="{p["accent"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
    ''')


def s09_feather(p: dict) -> str:
    """Tiny feather floating peacefully away into calm night sky."""
    return wrap_svg(f'''
      <circle cx="192" cy="112" r="4" fill="{p["cream"]}" opacity="0.5"/>
      <circle cx="614" cy="96" r="5" fill="{p["accent"]}" opacity="0.7"/>
      <circle cx="668" cy="196" r="3" fill="{p["cream"]}" opacity="0.4"/>
      <!-- Gentle wind breeze drifting upward -->
      <path d="M 118 318 Q 272 286 416 226 T 668 128" fill="none" stroke="{p["cream"]}" stroke-width="3" stroke-dasharray="8 9" opacity="0.45"/>
      <!-- Minimalist golden feather -->
      <g transform="translate(416, 214) rotate(-32)">
        <path d="M -92 0 C -36 -48 48 -42 104 0 C 48 42 -36 48 -92 0 Z" fill="{p["accent"]}"/>
        <line x1="-116" y1="0" x2="104" y2="0" stroke="{p["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
    ''')


SCENES = [
    s01_iceberg, s02_two_frames, s03_intent_impact, s04_contribution,
    s05_third_story, s06_and_not_but, s07_kettle, s08_kintsugi, s09_feather,
]
