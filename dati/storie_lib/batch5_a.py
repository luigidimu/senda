import math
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
# Book 90: Il mondo infestato dai demoni (Carl Sagan) — 13 scenes
# ---------------------------------------------------------------------------

def _s090_01(pal: dict) -> str:
    """Kepler's Mars orbit: dashed ideal circle vs true elliptical path."""
    stars = [
        (82, 74, 2.2), (144, 118, 1.5), (218, 60, 1.8), (694, 86, 2.4),
        (730, 178, 1.6), (112, 342, 2.0), (654, 348, 2.1), (566, 62, 1.5),
        (296, 392, 1.7), (512, 396, 1.4), (708, 294, 1.8), (94, 240, 1.5),
    ]
    star_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pal["cream"]}" opacity="0.55"/>'
        for x, y, r in stars
    )
    return wrap_svg(f'''
      {star_svg}
      <!-- Subtle orbital backdrop grid -->
      <line x1="120" y1="225" x2="680" y2="225" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 8" opacity="0.22"/>
      <line x1="400" y1="54" x2="400" y2="396" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 8" opacity="0.22"/>
      <!-- Ideal dashed circle (abandoned dogma) -->
      <circle cx="400" cy="225" r="142" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="9 9" opacity="0.55"/>
      <!-- True luminous elliptical orbit -->
      <ellipse cx="400" cy="225" rx="232" ry="118" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" opacity="0.88"/>
      <ellipse cx="400" cy="225" rx="232" ry="118" fill="none" stroke="{pal["accent"]}" stroke-width="1.5" opacity="0.45" transform="rotate(-10 400 225)"/>
      <!-- Sun at one focus -->
      {halo(324, 225, 58, pal["accent"], 0.45, 0.22)}
      <circle cx="324" cy="225" r="26" fill="{pal["accent"]}"/>
      <circle cx="324" cy="225" r="14" fill="{pal["cream"]}" opacity="0.65"/>
      <!-- Secondary focus marker -->
      <circle cx="476" cy="225" r="5" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.7"/>
      <!-- Gap measurement bracket showing tiny discrepancy -->
      <line x1="542" y1="154" x2="588" y2="142" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="3 4"/>
      <circle cx="542" cy="154" r="5" fill="{pal["muted"]}" opacity="0.8"/>
      <!-- Mars planet on true ellipse -->
      {halo(588, 142, 34, pal["accent"], 0.52, 0.18)}
      <circle cx="588" cy="142" r="16" fill="{pal["cream"]}"/>
      <path d="M 580 132 A 16 16 0 0 1 598 152 A 18 18 0 0 0 580 132 Z" fill="{pal["accent"]}" opacity="0.65"/>
      <!-- Kepler's compass arc accent -->
      <path d="M 192 225 A 208 208 0 0 1 256 106" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2" opacity="0.5"/>
      {star4(648, 76, 12, pal["accent"])}
      {star4(176, 86, 9, pal["cream"])}
    ''')


def _s090_02(pal: dict) -> str:
    """Skeptic's toolkit: open case with 3 lenses pushing back alarmist rumor waves."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Left: dim alarmist megaphone wave cloud -->
      <g opacity="0.72">
        <circle cx="152" cy="176" r="56" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 6"/>
        <path d="M 118 164 L 154 146 L 154 206 L 118 188 Z" fill="{pal["muted"]}" opacity="0.75"/>
        <rect x="108" y="166" width="12" height="20" rx="3" fill="{pal["muted"]}"/>
        <path d="M 168 154 Q 186 176 168 198" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <path d="M 184 140 Q 212 176 184 212" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>
        <path d="M 200 128 Q 238 176 200 224" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-linecap="round" opacity="0.45"/>
        <!-- Deflection barrier line -->
        <line x1="254" y1="88" x2="254" y2="274" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.65"/>
      </g>
      <!-- Right: open skeptic's toolkit case -->
      <rect x="308" y="242" width="408" height="126" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="326" y="260" width="372" height="90" rx="8" fill="{pal["bg_mid"]}" opacity="0.75"/>
      <!-- Lid open behind -->
      <path d="M 308 242 L 328 192 L 696 192 L 716 242 Z" fill="{pal["soft"]}" opacity="0.35" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Case handle -->
      <path d="M 476 242 L 476 226 Q 476 216 488 216 L 536 216 Q 548 216 548 226 L 548 242" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Three calm verification emblems floating above case -->
      <!-- 1: Source silhouette -->
      {halo(392, 134, 48, pal["accent"], 0.4, 0.14)}
      <circle cx="392" cy="134" r="34" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="392" cy="124" r="10" fill="{pal["cream"]}"/>
      <path d="M 374 152 Q 392 136 410 152" fill="{pal["cream"]}"/>
      <!-- 2: Independent check / magnifying glass -->
      {halo(512, 114, 52, pal["accent"], 0.48, 0.16)}
      <circle cx="512" cy="114" r="36" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      {checkmark(512, 114, 19, pal["accent"], pal["bg_dark"])}
      <!-- 3: Balanced scale / interest check -->
      {halo(632, 134, 48, pal["accent"], 0.4, 0.14)}
      <circle cx="632" cy="134" r="34" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="632" y1="114" x2="632" y2="152" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="610" y1="124" x2="654" y2="124" stroke="{pal["cream"]}" stroke-width="3"/>
      <polygon points="610,124 602,140 618,140" fill="{pal["accent"]}"/>
      <polygon points="654,124 646,140 662,140" fill="{pal["accent"]}"/>
      <!-- Small tools tucked inside case -->
      <rect x="358" y="286" width="76" height="44" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="462" y="280" width="98" height="54" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2"/>
      <circle cx="511" cy="307" r="14" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
      <rect x="588" y="286" width="76" height="44" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
    ''')


def _s090_03(pal: dict) -> str:
    """Rainy morning car stalling: testing multiple hypotheses systematically."""
    rain = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 14}" y2="{y + 38}" stroke="{pal["soft"]}" stroke-width="1.8" opacity="0.32" stroke-linecap="round"/>'
        for x, y in [
            (92, 52), (168, 84), (242, 46), (336, 72), (464, 54),
            (558, 78), (642, 48), (718, 92), (124, 152), (684, 168),
            (74, 232), (736, 248), (192, 198), (618, 192),
        ]
    )
    return wrap_svg(f'''
      {rain}
      {floor_band(pal, 366)}
      <!-- Car silhouette with raised hood -->
      <g transform="translate(152, 232)">
        <!-- Hood lifted -->
        <path d="M 308 58 L 388 -6 L 408 8 L 332 66 Z" fill="{pal["cream"]}" opacity="0.9"/>
        <!-- Body -->
        <path d="M 24 88 L 46 38 L 116 38 L 154 -8 L 282 -8 L 316 42 L 424 42 Q 446 42 446 66 L 446 98 L 24 98 Z"
              fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3" stroke-linejoin="round"/>
        <!-- Windows -->
        <polygon points="164,4 222,4 222,38 134,38" fill="{pal["bg_mid"]}" opacity="0.8"/>
        <polygon points="234,4 276,4 300,38 234,38" fill="{pal["bg_mid"]}" opacity="0.8"/>
        <!-- Wheels -->
        <circle cx="116" cy="104" r="30" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="116" cy="104" r="12" fill="{pal["muted"]}"/>
        <circle cx="364" cy="104" r="30" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <circle cx="364" cy="104" r="12" fill="{pal["muted"]}"/>
        <!-- Engine steam curl -->
        <path d="M 382 32 Q 396 14 384 -4" fill="none" stroke="{pal["accent"]}" stroke-width="2.5" opacity="0.65" stroke-linecap="round"/>
      </g>
      <!-- Three hypothesis bubbles laid out above engine -->
      <!-- Hypothesis 1: Battery (active verified) -->
      {halo(534, 114, 52, pal["accent"], 0.5, 0.18)}
      <circle cx="534" cy="114" r="38" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <rect x="514" y="102" width="40" height="28" rx="4" fill="none" stroke="{pal["cream"]}" stroke-width="2.8"/>
      <rect x="520" y="96" width="8" height="6" fill="{pal["cream"]}"/>
      <rect x="540" y="96" width="8" height="6" fill="{pal["cream"]}"/>
      <polygon points="536,107 528,118 534,118 531,126 542,114 535,114" fill="{pal["accent"]}"/>
      {checkmark(564, 86, 13, pal["accent"], pal["bg_dark"])}
      <!-- Hypothesis 2: Fuse (checked/dimmed) -->
      <circle cx="408" cy="96" r="34" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.78"/>
      <line x1="386" y1="96" x2="430" y2="96" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="394" y="88" width="28" height="16" rx="4" fill="{pal["bg_mid"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Hypothesis 3: Fuel drop (checked/dimmed) -->
      <circle cx="654" cy="118" r="34" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.78"/>
      <path d="M 654 96 C 670 118 670 134 654 134 C 638 134 638 118 654 96 Z" fill="{pal["muted"]}" opacity="0.8"/>
      <!-- Connector lines from open hood to hypotheses -->
      <line x1="534" y1="224" x2="534" y2="156" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <line x1="514" y1="224" x2="424" y2="128" stroke="{pal["muted"]}" stroke-width="1.8" stroke-dasharray="4 6" opacity="0.55"/>
      <line x1="554" y1="224" x2="638" y2="150" stroke="{pal["muted"]}" stroke-width="1.8" stroke-dasharray="4 6" opacity="0.55"/>
    ''')


def _s090_04(pal: dict) -> str:
    """Quantify: endless vague opinion bubbles vs measured stopwatch & bar metrics."""
    bars = [
        (518, 286, 36, 48, pal["muted"]),
        (566, 250, 36, 84, pal["soft"]),
        (614, 198, 36, 136, pal["accent"]),
        (662, 228, 36, 106, pal["cream"]),
    ]
    bar_svg = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{col}" opacity="0.9"/>'
        for x, y, w, h, col in bars
    )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Subjective endless debate -->
      <g opacity="0.72">
        <rect x="74" y="106" width="166" height="74" rx="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <path d="M 102 143 Q 118 128 134 143 T 166 143 T 198 143" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <rect x="164" y="212" width="166" height="74" rx="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <path d="M 192 249 Q 214 264 236 249 T 280 249" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Circular looping arrow (going nowhere) -->
        <path d="M 118 228 A 42 42 0 0 1 118 190" fill="none" stroke="{pal["soft"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
        <path d="M 284 164 A 42 42 0 0 1 284 202" fill="none" stroke="{pal["soft"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
        <circle cx="116" cy="322" r="18" fill="{pal["muted"]}" opacity="0.5"/>
        <circle cx="282" cy="322" r="18" fill="{pal["muted"]}" opacity="0.5"/>
      </g>
      <!-- RIGHT: Real measurement — stopwatch + crisp bar chart -->
      {halo(504, 128, 56, pal["accent"], 0.42, 0.14)}
      <!-- Stopwatch -->
      <rect x="492" y="68" width="24" height="10" rx="3" fill="{pal["cream"]}"/>
      <circle cx="504" cy="128" r="44" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="504" y1="128" x2="504" y2="98" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="504" y1="128" x2="528" y2="140" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <circle cx="504" cy="128" r="5" fill="{pal["accent"]}"/>
      <!-- Dashboard chart panel -->
      <rect x="486" y="182" width="240" height="168" rx="12" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="506" y1="334" x2="708" y2="334" stroke="{pal["cream"]}" stroke-width="2" opacity="0.7"/>
      <line x1="506" y1="262" x2="708" y2="262" stroke="{pal["accent"]}" stroke-width="1.5" stroke-dasharray="5 5" opacity="0.55"/>
      {bar_svg}
      {checkmark(688, 128, 22, pal["accent"], pal["bg_dark"])}
    ''')


def _s090_05(pal: dict) -> str:
    """Occam's razor: shattered glass & paw prints leading to innocent dog vs absurd burglar arc."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Upper left: faint absurd acrobatic burglar parabola crossed out -->
      <g opacity="0.38">
        <path d="M 88 186 Q 210 42 356 178" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="7 7"/>
        <circle cx="222" cy="108" r="24" fill="none" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <line x1="204" y1="90" x2="240" y2="126" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <rect x="64" y="148" width="44" height="72" rx="4" fill="none" stroke="{pal["muted"]}" stroke-width="2"/>
      </g>
      <!-- Left floor: shattered glass shards -->
      <g transform="translate(152, 344)">
        <polygon points="-46,-4 -26,-36 -10,-4" fill="{pal["cream"]}" opacity="0.88"/>
        <polygon points="-8,-4 8,-44 26,-16 14,-4" fill="{pal["soft"]}"/>
        <polygon points="32,-4 48,-24 62,-4" fill="{pal["cream"]}" opacity="0.78"/>
        <polygon points="-64,0 -52,-14 -42,0" fill="{pal["accent"]}" opacity="0.7"/>
        <polygon points="66,0 78,-12 88,0" fill="{pal["cream"]}" opacity="0.65"/>
      </g>
      <!-- Muddy paw prints leading right toward sofa -->
      {"".join(
          f'<g transform="translate({x}, {y}) rotate({r})" opacity="0.78">'
          f'<circle cx="0" cy="0" r="6" fill="{pal["accent"]}"/>'
          f'<circle cx="-7" cy="-8" r="2.6" fill="{pal["accent"]}"/>'
          f'<circle cx="0" cy="-11" r="2.6" fill="{pal["accent"]}"/>'
          f'<circle cx="7" cy="-8" r="2.6" fill="{pal["accent"]}"/>'
          f'</g>'
          for x, y, r in [(274, 366, 75), (326, 356, 72), (378, 368, 78), (430, 356, 70)]
      )}
      <!-- Sofa silhouette on right -->
      <rect x="466" y="232" width="248" height="92" rx="18" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="452" y="266" width="26" height="72" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="702" y="266" width="26" height="72" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="478" y="302" width="224" height="42" rx="8" fill="{pal["bg_mid"]}"/>
      <!-- Innocent glowing dog silhouette sitting on sofa -->
      {halo(590, 212, 82, pal["accent"], 0.42, 0.16)}
      <g transform="translate(590, 246)">
        <!-- Body -->
        <ellipse cx="0" cy="26" rx="46" ry="38" fill="{pal["cream"]}"/>
        <!-- Head -->
        <circle cx="-12" cy="-36" r="30" fill="{pal["cream"]}"/>
        <!-- Floppy ears -->
        <ellipse cx="-38" cy="-28" rx="11" ry="22" transform="rotate(14 -38 -28)" fill="{pal["accent"]}"/>
        <ellipse cx="14" cy="-28" rx="11" ry="22" transform="rotate(-14 14 -28)" fill="{pal["accent"]}"/>
        <!-- Innocent eyes & nose -->
        <circle cx="-22" cy="-40" r="4" fill="{pal["bg_dark"]}"/>
        <circle cx="-2" cy="-40" r="4" fill="{pal["bg_dark"]}"/>
        <ellipse cx="-12" cy="-28" rx="6" ry="4" fill="{pal["bg_dark"]}"/>
        <!-- Wagging tail -->
        <path d="M 42 28 Q 74 4 64 -18" fill="none" stroke="{pal["cream"]}" stroke-width="9" stroke-linecap="round"/>
      </g>
    ''')


def _s090_06(pal: dict) -> str:
    """Dragon in the garage: empty space tested with flour & thermal beam."""
    flour_dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="2.6" fill="{pal["cream"]}" opacity="0.52"/>'
        for x in range(218, 592, 24)
        for y in (362, 372)
    )
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <!-- Garage frame -->
      <path d="M 148 356 L 148 118 L 400 54 L 652 118 L 652 356" fill="{pal["shadow"]}" opacity="0.55" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <rect x="184" y="138" width="432" height="218" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Open rolled garage door slats -->
      <rect x="184" y="138" width="432" height="28" fill="{pal["soft"]}" opacity="0.4"/>
      <line x1="184" y1="152" x2="616" y2="152" stroke="{pal["bg_dark"]}" stroke-width="2"/>
      <!-- Faint dashed outline of "invisible" dragon floating above untouched floor -->
      <g opacity="0.46">
        <path d="M 294 282 Q 308 212 368 216 Q 388 184 428 190 Q 416 218 456 226 Q 496 206 516 244 Q 486 248 468 268 Q 416 306 346 286 Z"
              fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      </g>
      <!-- Thermal camera beam passing cleanly through empty space -->
      <polygon points="82,232 616,174 616,320" fill="{pal["accent"]}" opacity="0.16"/>
      <line x1="82" y1="232" x2="616" y2="246" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="8 6" opacity="0.7"/>
      <!-- Minimalist thermal scanner device on left tripod -->
      <rect x="52" y="210" width="42" height="44" rx="8" fill="{pal["cream"]}"/>
      <circle cx="88" cy="232" r="11" fill="{pal["accent"]}"/>
      <line x1="72" y1="254" x2="54" y2="356" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <line x1="74" y1="254" x2="92" y2="356" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Untouched flour on garage floor -->
      {flour_dots}
      <!-- Floating question indicator / null check on right -->
      {halo(696, 224, 42, pal["accent"], 0.45, 0.14)}
      <circle cx="696" cy="224" r="24" fill="none" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="678" y1="242" x2="714" y2="206" stroke="{pal["accent"]}" stroke-width="3.5"/>
    ''')


def _s090_07(pal: dict) -> str:
    """Logical fallacies: shield deflecting ad-hominem & burden-shifting arrows from data."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Left: attacking sharp fallacy arrows -->
      <g opacity="0.82">
        <line x1="86" y1="126" x2="292" y2="178" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="304,182 280,164 274,188" fill="{pal["muted"]}"/>
        <line x1="74" y1="224" x2="284" y2="224" stroke="{pal["soft"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="298,224 274,210 274,238" fill="{pal["soft"]}"/>
        <line x1="92" y1="316" x2="292" y2="264" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <polygon points="304,260 276,254 282,278" fill="{pal["muted"]}"/>
        <!-- Distracting loop shadow on far left -->
        <path d="M 118 76 A 26 26 0 1 1 94 102" fill="none" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="4 5"/>
      </g>
      <!-- Center: radiant skeptic shield deflecting attacks -->
      {halo(354, 224, 118, pal["accent"], 0.42, 0.16)}
      <path d="M 354 114 L 440 144 L 424 258 Q 402 316 354 342 Q 306 316 284 258 L 268 144 Z"
            fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M 354 136 L 418 158 L 406 250 Q 388 296 354 318 Q 320 296 302 250 L 290 158 Z"
            fill="{pal["shadow"]}" opacity="0.7"/>
      {star4(354, 222, 30, pal["accent"])}
      <!-- Right: protected clean data table/stack -->
      <g transform="translate(496, 134)">
        <rect x="0" y="0" width="212" height="196" rx="12" fill="{pal["cream"]}"/>
        <rect x="24" y="28" width="104" height="14" rx="5" fill="{pal["accent"]}"/>
        <rect x="24" y="64" width="164" height="10" rx="4" fill="{pal["bg_dark"]}" opacity="0.45"/>
        <rect x="24" y="88" width="138" height="10" rx="4" fill="{pal["bg_dark"]}" opacity="0.45"/>
        <rect x="24" y="122" width="34" height="50" rx="4" fill="{pal["muted"]}"/>
        <rect x="72" y="106" width="34" height="66" rx="4" fill="{pal["bg_mid"]}"/>
        <rect x="120" y="114" width="34" height="58" rx="4" fill="{pal["accent"]}"/>
        {checkmark(174, 152, 20, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s090_08(pal: dict) -> str:
    """Humility of science: elder and young researcher collaboratively updating a theory."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Stepped classical archive pedestals -->
      <rect x="116" y="302" width="208" height="66" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <rect x="476" y="262" width="208" height="106" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Elder figure nodding in respect -->
      {figure(220, 142, pal["soft"], 0.9)}
      <!-- Younger researcher holding luminous updated prism/theory -->
      {figure(580, 112, pal["cream"], 0.9)}
      <!-- Old manual block floating left -->
      <rect x="292" y="178" width="68" height="86" rx="6" fill="{pal["muted"]}" opacity="0.58" stroke="{pal["cream"]}" stroke-width="2"/>
      <line x1="306" y1="202" x2="346" y2="202" stroke="{pal["bg_dark"]}" stroke-width="4" opacity="0.5"/>
      <line x1="306" y1="220" x2="338" y2="220" stroke="{pal["bg_dark"]}" stroke-width="4" opacity="0.5"/>
      <!-- Rising graceful correction arc connecting old to refined -->
      <path d="M 332 168 Q 400 72 468 134" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <polygon points="476,142 454,138 468,120" fill="{pal["accent"]}"/>
      <!-- Glowing crystal/prism centerpiece -->
      {halo(400, 174, 58, pal["accent"], 0.45, 0.16)}
      <polygon points="400,126 446,204 354,204" fill="{pal["accent"]}"/>
      <polygon points="400,126 400,204 446,204" fill="{pal["cream"]}" opacity="0.3"/>
      {star4(400, 96, 14, pal["cream"])}
    ''')


def _s090_09(pal: dict) -> str:
    """Correlation vs causation: summer sun driving both ice cream sales and beach waves."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Top central true common cause: radiant summer sun -->
      {halo(400, 108, 86, pal["accent"], 0.48, 0.2)}
      <circle cx="400" cy="108" r="44" fill="{pal["accent"]}"/>
      {"".join(
          f'<line x1="{400 + 56 * math.cos(math.radians(a)):.1f}" y1="{108 + 56 * math.sin(math.radians(a)):.1f}" '
          f'x2="{400 + 74 * math.cos(math.radians(a)):.1f}" y2="{108 + 74 * math.sin(math.radians(a)):.1f}" '
          f'stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>'
          for a in range(0, 360, 45)
      )}
      <!-- Causal rays branching left & right -->
      <line x1="354" y1="146" x2="218" y2="226" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <polygon points="208,232 232,230 222,212" fill="{pal["accent"]}"/>
      <line x1="446" y1="146" x2="582" y2="226" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <polygon points="592,232 578,212 568,230" fill="{pal["accent"]}"/>
      <!-- Left effect: ice cream cone -->
      <g transform="translate(186, 286)">
        <circle cx="0" cy="-34" r="32" fill="{pal["cream"]}"/>
        <circle cx="-18" cy="-14" r="22" fill="{pal["soft"]}"/>
        <circle cx="18" cy="-14" r="22" fill="{pal["soft"]}"/>
        <polygon points="-28,-2 28,-2 0,80" fill="{pal["accent"]}"/>
      </g>
      <!-- Right effect: beach wave & umbrella -->
      <g transform="translate(614, 294)">
        <path d="M -58 58 Q -28 28 0 58 T 58 58" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
        <path d="M -42 36 Q -14 10 14 36 T 52 36" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <line x1="0" y1="30" x2="0" y2="-36" stroke="{pal["cream"]}" stroke-width="4"/>
        <path d="M -54 -16 A 54 44 0 0 1 54 -16 Z" fill="{pal["accent"]}"/>
        <path d="M -26 -16 A 26 44 0 0 1 26 -16 Z" fill="{pal["cream"]}" opacity="0.88"/>
      </g>
      <!-- Crossed-out false horizontal arrow between the two -->
      <line x1="274" y1="302" x2="526" y2="302" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.65"/>
      <circle cx="400" cy="302" r="24" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="386" y1="288" x2="414" y2="316" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="414" y1="288" x2="386" y2="316" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
    ''')


def _s090_10(pal: dict) -> str:
    """Candle in the dark: warm luminous flame illuminating a starry night sky."""
    stars = [
        (118, 86, 2.8), (192, 146, 1.8), (274, 72, 2.2), (690, 92, 2.6),
        (612, 134, 1.9), (534, 68, 2.1), (104, 244, 1.6), (722, 224, 1.8),
        (338, 108, 1.5), (478, 114, 1.6),
    ]
    star_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pal["cream"]}" opacity="0.72"/>'
        for x, y, r in stars
    )
    return wrap_svg(f'''
      <!-- Deep cosmic shadow arch -->
      <rect x="0" y="0" width="800" height="450" fill="{pal["shadow"]}" opacity="0.45"/>
      {star_svg}
      {star4(174, 92, 13, pal["cream"])}
      {star4(648, 78, 11, pal["accent"])}
      <!-- Wide concentric candle glow pushing back darkness -->
      <circle cx="400" cy="236" r="196" fill="{pal["accent"]}" opacity="0.08"/>
      <circle cx="400" cy="236" r="142" fill="{pal["accent"]}" opacity="0.12"/>
      <circle cx="400" cy="236" r="94" fill="none" stroke="{pal["accent"]}" stroke-width="1.8" opacity="0.34"/>
      {halo(400, 220, 56, pal["accent"], 0.55, 0.24)}
      <!-- Candle flame -->
      <path d="M 400 172 C 424 202 426 238 400 246 C 374 238 376 202 400 172 Z" fill="{pal["accent"]}"/>
      <path d="M 400 198 C 412 214 412 236 400 240 C 388 236 388 214 400 198 Z" fill="{pal["cream"]}"/>
      <!-- Wick & wax body -->
      <line x1="400" y1="244" x2="400" y2="256" stroke="{pal["bg_dark"]}" stroke-width="3"/>
      <rect x="372" y="256" width="56" height="106" rx="8" fill="{pal["cream"]}"/>
      <path d="M 372 268 Q 386 286 394 268 Q 406 292 414 272 Q 422 280 428 268 L 428 256 L 372 256 Z" fill="{pal["soft"]}" opacity="0.55"/>
      <!-- Saucer holder -->
      <path d="M 326 362 L 474 362 L 456 382 L 344 382 Z" fill="{pal["accent"]}" opacity="0.88"/>
      <path d="M 472 362 Q 504 350 492 374 Q 486 384 460 378" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      {floor_band(pal, 382)}
      <!-- Child silhouette gazing in wonder on left -->
      {figure(208, 250, pal["cream"], 0.62, 0.85)}
    ''')


def _s090_11(pal: dict) -> str:
    """Pareidolia / coincidences: fluffy clouds with dashed imaginary pattern above meadow."""
    return wrap_svg(f'''
      <!-- Rolling meadow ground -->
      <path d="M 0 342 Q 210 296 420 338 T 800 326 L 800 450 L 0 450 Z" fill="{pal["shadow"]}" opacity="0.72"/>
      <path d="M 0 364 Q 260 328 520 360 T 800 350 L 800 450 L 0 450 Z" fill="{pal["bg_dark"]}" opacity="0.6"/>
      <!-- Left cloud bank (plain organic puffs) -->
      <g opacity="0.85">
        <circle cx="152" cy="148" r="36" fill="{pal["soft"]}"/>
        <circle cx="196" cy="134" r="46" fill="{pal["soft"]}"/>
        <circle cx="242" cy="152" r="34" fill="{pal["soft"]}"/>
        <rect x="150" y="148" width="94" height="36" rx="18" fill="{pal["soft"]}"/>
      </g>
      <!-- Right cloud bank with imaginary dashed constellation / face outline overlaid -->
      <g>
        <circle cx="468" cy="156" r="44" fill="{pal["cream"]}" opacity="0.85"/>
        <circle cx="526" cy="128" r="56" fill="{pal["cream"]}" opacity="0.9"/>
        <circle cx="592" cy="148" r="46" fill="{pal["cream"]}" opacity="0.85"/>
        <circle cx="642" cy="168" r="32" fill="{pal["cream"]}" opacity="0.78"/>
        <rect x="466" y="156" width="178" height="44" rx="22" fill="{pal["cream"]}" opacity="0.85"/>
        <!-- Dashed projected pattern (pareidolia) -->
        <circle cx="524" cy="148" r="52" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
        <circle cx="508" cy="136" r="5.5" fill="{pal["accent"]}"/>
        <circle cx="542" cy="136" r="5.5" fill="{pal["accent"]}"/>
        <path d="M 504 162 Q 525 182 546 162" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- Observing eye / lens line from meadow figure upward -->
      {figure(302, 266, pal["cream"], 0.65)}
      <line x1="330" y1="262" x2="494" y2="174" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="6 8" opacity="0.65"/>
      <!-- Magnifying lens emblem floating along gaze -->
      {halo(420, 214, 30, pal["accent"], 0.45, 0.14)}
      <circle cx="420" cy="214" r="18" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="434" y1="228" x2="448" y2="242" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
    ''')


def _s090_12(pal: dict) -> str:
    """Skepticism and openness together: balanced scale of curiosity and evidence."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Base pedestal & vertical pillar -->
      <rect x="330" y="358" width="140" height="18" rx="6" fill="{pal["cream"]}"/>
      <rect x="392" y="138" width="16" height="222" rx="5" fill="{pal["cream"]}"/>
      <!-- Fulcrum halo -->
      {halo(400, 138, 44, pal["accent"], 0.5, 0.18)}
      <circle cx="400" cy="138" r="18" fill="{pal["accent"]}"/>
      <circle cx="400" cy="138" r="7" fill="{pal["bg_dark"]}"/>
      <!-- Perfectly balanced horizontal beam -->
      <rect x="148" y="131" width="504" height="14" rx="7" fill="{pal["cream"]}"/>
      <!-- Left suspension & pan: Openness / Curiosity star -->
      <line x1="196" y1="145" x2="150" y2="258" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <line x1="196" y1="145" x2="242" y2="258" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <path d="M 134 258 L 258 258 Q 242 292 196 292 Q 150 292 134 258 Z" fill="{pal["accent"]}"/>
      {halo(196, 224, 42, pal["accent"], 0.4, 0.16)}
      {star4(196, 224, 26, pal["cream"])}
      <!-- Right suspension & pan: Skepticism / Evidence lens -->
      <line x1="604" y1="145" x2="558" y2="258" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <line x1="604" y1="145" x2="650" y2="258" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <path d="M 542 258 L 666 258 Q 650 292 604 292 Q 558 292 542 258 Z" fill="{pal["cream"]}"/>
      {halo(604, 224, 42, pal["accent"], 0.4, 0.14)}
      <circle cx="600" cy="220" r="20" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <line x1="615" y1="235" x2="630" y2="250" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Subtle dotted arc showing equilibrium -->
      <path d="M 278 106 A 140 140 0 0 1 522 106" fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="5 8" opacity="0.45"/>
    ''')


def _s090_13(pal: dict) -> str:
    """Good thinking protects freedom: beacon illuminating connected citizens vs slogans."""
    nodes = [(196, 292), (318, 256), (482, 256), (604, 292), (400, 326)]
    links = [(0, 1), (1, 4), (4, 2), (2, 3), (1, 2)]
    link_svg = "".join(
        f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="{pal["accent"]}" stroke-width="2.8" opacity="0.58"/>'
        for a, b in links
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Radiating light dome from central beacon -->
      <polygon points="400,114 96,376 704,376" fill="{pal["accent"]}" opacity="0.1"/>
      <circle cx="400" cy="114" r="102" fill="{pal["accent"]}" opacity="0.12"/>
      {halo(400, 114, 58, pal["accent"], 0.55, 0.22)}
      <!-- Central lighthouse / beacon tower -->
      <polygon points="376,256 424,256 414,132 386,132" fill="{pal["cream"]}"/>
      <rect x="380" y="102" width="40" height="30" rx="4" fill="{pal["accent"]}"/>
      <polygon points="372,102 428,102 400,72" fill="{pal["cream"]}"/>
      <!-- Connected citizens holding calm verification glow -->
      {link_svg}
      {"".join(
          f'<g><circle cx="{x}" cy="{y}" r="22" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>'
          f'<circle cx="{x}" cy="{y - 5}" r="6.5" fill="{pal["accent"]}"/>'
          f'<path d="M {x - 11} {y + 12} Q {x} {y + 2} {x + 11} {y + 12}" fill="{pal["cream"]}"/></g>'
          for x, y in nodes
      )}
      <!-- Dim chaotic slogan waves deflected on far left & right -->
      <g opacity="0.38">
        <path d="M 78 148 Q 112 184 78 220" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 98 128 Q 144 184 98 240" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
        <path d="M 722 148 Q 688 184 722 220" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 702 128 Q 656 184 702 240" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 107: The E-Myth Revisited (Michael E. Gerber) — 7 scenes
# ---------------------------------------------------------------------------

def _s107_01(pal: dict) -> str:
    """The technician's seizure: talented baker overwhelmed by gears, invoices, and clocks."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      <!-- Swirling background burden gears -->
      <g opacity="0.48">
        {gear(174, 152, 56, 40, 10, pal["muted"], pal["bg_dark"], pal["shadow"])}
        {gear(628, 158, 62, 46, 12, pal["muted"], pal["bg_dark"], pal["shadow"])}
        {gear(268, 88, 34, 24, 8, pal["soft"], pal["bg_dark"])}
      </g>
      <!-- Flying invoice sheets & clock -->
      <rect x="116" y="232" width="66" height="84" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" transform="rotate(-14 149 274)"/>
      <line x1="130" y1="256" x2="168" y2="248" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="134" y1="276" x2="168" y2="268" stroke="{pal["muted"]}" stroke-width="3"/>
      <rect x="614" y="238" width="66" height="84" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" transform="rotate(14 647 280)"/>
      <circle cx="536" cy="96" r="34" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="536" y1="96" x2="536" y2="76" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="536" y1="96" x2="554" y2="104" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Baker figure trapped in the middle under chef hat -->
      {halo(400, 206, 94, pal["accent"], 0.35, 0.12)}
      {figure(400, 174, pal["cream"], 0.96)}
      <!-- Chef toque hat -->
      <path d="M 378 154 L 378 134 A 16 16 0 0 1 390 112 A 18 18 0 0 1 416 112 A 16 16 0 0 1 422 134 L 422 154 Z" fill="{pal["cream"]}"/>
      <!-- Tiered cake on counter in front -->
      <rect x="312" y="314" width="176" height="60" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="352" y="280" width="96" height="34" rx="5" fill="{pal["accent"]}"/>
      <rect x="368" y="256" width="64" height="24" rx="4" fill="{pal["cream"]}"/>
      <circle cx="400" cy="248" r="7" fill="{pal["accent"]}"/>
    ''')


def _s107_02(pal: dict) -> str:
    """Three personalities: Entrepreneur (vision), Manager (order), Technician (oversized hands-on)."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Three stepped pedestals -->
      <rect x="92" y="314" width="166" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <rect x="317" y="314" width="166" height="58" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <rect x="542" y="294" width="166" height="78" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- 1: Entrepreneur (smaller, luminous star & telescope) -->
      {halo(175, 118, 44, pal["accent"], 0.45, 0.16)}
      {star4(175, 118, 22, pal["accent"])}
      {figure(175, 198, pal["accent"], 0.62)}
      <!-- 2: Manager (structured grid/clipboard) -->
      <rect x="368" y="88" width="64" height="76" rx="8" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="382" y1="112" x2="418" y2="112" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="382" y1="130" x2="418" y2="130" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="382" y1="148" x2="408" y2="148" stroke="{pal["muted"]}" stroke-width="3"/>
      {figure(400, 198, pal["cream"], 0.62)}
      <!-- 3: Technician (oversized dominant gear/wrench) -->
      {gear(625, 102, 42, 30, 8, pal["soft"], pal["bg_dark"], pal["cream"])}
      {figure(625, 152, pal["muted"], 0.88)}
      <!-- Subtle dotted balance arcs connecting the trio -->
      <path d="M 224 226 Q 288 186 352 226" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
      <path d="M 448 226 Q 496 186 552 214" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 6" opacity="0.45"/>
    ''')


def _s107_03(pal: dict) -> str:
    """Working ON the business vs IN the business: trapped gear vs elevated blueprint."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Trapped INSIDE the box turning gears -->
      <g opacity="0.82">
        <rect x="86" y="106" width="228" height="240" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5" stroke-dasharray="8 6"/>
        {gear(144, 168, 42, 30, 9, pal["muted"], pal["shadow"])}
        {gear(260, 294, 36, 26, 8, pal["muted"], pal["shadow"])}
        {figure(200, 192, pal["soft"], 0.78)}
      </g>
      <!-- RIGHT: Working ON the business — elevated architect looking at system -->
      {halo(600, 128, 72, pal["accent"], 0.42, 0.14)}
      {figure(600, 98, pal["cream"], 0.62)}
      <!-- Blueprint table with clean system diagram -->
      <polygon points="462,256 738,256 704,332 496,332" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <rect x="506" y="274" width="44" height="24" rx="4" fill="{pal["cream"]}"/>
      <rect x="578" y="274" width="44" height="24" rx="4" fill="{pal["accent"]}"/>
      <rect x="650" y="274" width="44" height="24" rx="4" fill="{pal["cream"]}"/>
      <line x1="550" y1="286" x2="578" y2="286" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="622" y1="286" x2="650" y2="286" stroke="{pal["accent"]}" stroke-width="3"/>
      <rect x="578" y="308" width="44" height="16" rx="3" fill="{pal["soft"]}"/>
      <line x1="600" y1="298" x2="600" y2="308" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {checkmark(702, 118, 22, pal["accent"], pal["bg_dark"])}
    ''')


def _s107_04(pal: dict) -> str:
    """The franchise prototype: one perfected model replicating cleanly across many units."""
    copies = [(466, 98), (582, 98), (698, 98), (466, 226), (582, 226), (698, 226)]
    links = "".join(
        f'<path d="M 326 210 C 378 210 388 {y + 36} 428 {y + 36}" fill="none" stroke="{pal["accent"]}" stroke-width="2.2" opacity="0.52"/>'
        for x, y in copies
    )
    copy_svg = "".join(
        f'<g transform="translate({x}, {y})">'
        f'<polygon points="-38,24 0,-8 38,24" fill="{pal["accent"]}" opacity="0.88"/>'
        f'<rect x="-32" y="24" width="64" height="48" rx="4" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.2"/>'
        f'<rect x="-12" y="42" width="24" height="30" rx="2" fill="{pal["bg_mid"]}"/>'
        f'{checkmark(28, 6, 10, pal["cream"], pal["bg_dark"])}'
        f'</g>'
        for x, y in copies
    )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {links}
      <!-- Master prototype storefront on left -->
      {halo(206, 212, 118, pal["accent"], 0.45, 0.16)}
      <g transform="translate(206, 112)">
        <polygon points="-108,82 0,0 108,82" fill="{pal["accent"]}"/>
        <rect x="-92" y="82" width="184" height="174" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Striped awning -->
        <rect x="-96" y="122" width="192" height="22" rx="4" fill="{pal["cream"]}"/>
        <rect x="-74" y="122" width="24" height="22" fill="{pal["accent"]}"/>
        <rect x="-26" y="122" width="24" height="22" fill="{pal["accent"]}"/>
        <rect x="22" y="122" width="24" height="22" fill="{pal["accent"]}"/>
        <rect x="70" y="122" width="24" height="22" fill="{pal["accent"]}"/>
        <!-- Door & window -->
        <rect x="-66" y="168" width="52" height="88" rx="4" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <rect x="8" y="168" width="58" height="54" rx="4" fill="{pal["bg_mid"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        {star4(0, 48, 16, pal["cream"])}
      </g>
      <!-- Grid of replicated shops on right -->
      {copy_svg}
    ''')


def _s107_05(pal: dict) -> str:
    """The hotel that remembered: steaming favorite coffee & preference ledger card."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Hotel room window/door arch in backdrop -->
      <path d="M 104 368 L 104 128 A 118 82 0 0 1 340 128 L 340 368 Z" fill="{pal["shadow"]}" opacity="0.58" stroke="{pal["muted"]}" stroke-width="2.5"/>
      <!-- Bedside table with steaming coffee cup -->
      <rect x="134" y="264" width="176" height="104" rx="8" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="162" y="286" width="120" height="24" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <circle cx="222" cy="298" r="5" fill="{pal["accent"]}"/>
      {halo(222, 200, 62, pal["accent"], 0.42, 0.14)}
      <path d="M 182 212 L 262 212 L 252 260 Q 248 264 238 264 L 206 264 Q 196 264 192 260 Z" fill="{pal["cream"]}"/>
      <path d="M 260 222 Q 284 222 284 238 Q 284 254 256 254" fill="none" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 206 196 Q 216 178 206 162" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <path d="M 232 194 Q 242 176 232 158" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- Keycard tag connecting to system ledger -->
      <line x1="316" y1="224" x2="414" y2="224" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <!-- Preference ledger card on right -->
      <g transform="translate(422, 100)">
        <rect x="0" y="0" width="276" height="236" rx="14" fill="{pal["cream"]}"/>
        <rect x="0" y="0" width="276" height="46" rx="14" fill="{pal["accent"]}"/>
        <rect x="0" y="32" width="276" height="14" fill="{pal["accent"]}"/>
        {star4(34, 23, 12, pal["cream"])}
        {checkmark(46, 92, 16, pal["accent"], pal["cream"])}
        <rect x="78" y="84" width="160" height="14" rx="5" fill="{pal["bg_dark"]}" opacity="0.55"/>
        {checkmark(46, 144, 16, pal["accent"], pal["cream"])}
        <rect x="78" y="136" width="140" height="14" rx="5" fill="{pal["bg_dark"]}" opacity="0.55"/>
        {checkmark(46, 196, 16, pal["accent"], pal["cream"])}
        <rect x="78" y="188" width="152" height="14" rx="5" fill="{pal["bg_dark"]}" opacity="0.55"/>
      </g>
    ''')


def _s107_06(pal: dict) -> str:
    """Primary aim: compass & life goal glowing above the supporting business gear."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Supporting gear foundation at bottom -->
      {gear(400, 344, 58, 44, 12, pal["shadow"], pal["bg_dark"], pal["muted"])}
      {gear(304, 356, 38, 28, 9, pal["muted"], pal["bg_dark"])}
      {gear(496, 356, 38, 28, 9, pal["muted"], pal["bg_dark"])}
      <!-- Elevated golden life platform resting on gears -->
      <rect x="196" y="280" width="408" height="18" rx="8" fill="{pal["cream"]}"/>
      <!-- Three life-aim emblems supported by the business -->
      <!-- Home -->
      <g transform="translate(268, 224)">
        <polygon points="-38,8 0,-28 38,8" fill="{pal["accent"]}"/>
        <rect x="-28" y="8" width="56" height="48" rx="4" fill="{pal["cream"]}"/>
        <rect x="-10" y="28" width="20" height="28" rx="2" fill="{pal["bg_dark"]}"/>
      </g>
      <!-- Freedom / Horizon Sun -->
      <g transform="translate(400, 226)">
        {halo(0, -14, 52, pal["accent"], 0.45, 0.18)}
        <circle cx="0" cy="-14" r="28" fill="{pal["accent"]}"/>
        <path d="M -46 34 Q -22 14 0 34 T 46 34" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Time / Calm Clock -->
      <g transform="translate(532, 228)">
        <circle cx="0" cy="0" r="36" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <line x1="0" y1="0" x2="0" y2="-20" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="18" y2="8" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="0" cy="0" r="4.5" fill="{pal["accent"]}"/>
      </g>
      <!-- North star compass floating above -->
      {halo(400, 88, 42, pal["accent"], 0.48, 0.16)}
      {star4(400, 88, 26, pal["cream"])}
      <line x1="400" y1="126" x2="400" y2="164" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
    ''')


def _s107_07(pal: dict) -> str:
    """Infancy, adolescence, maturity: three-stage growth into a designed enduring structure."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Stage 1: Infancy (solo owner carrying everything) -->
      <g opacity="0.78">
        <rect x="78" y="330" width="166" height="46" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        {figure(161, 214, pal["soft"], 0.62)}
        <rect x="98" y="266" width="28" height="28" rx="4" fill="{pal["muted"]}"/>
        <rect x="196" y="260" width="28" height="34" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Arrow 1 -> 2 -->
      <line x1="256" y1="274" x2="294" y2="274" stroke="{pal["soft"]}" stroke-width="3" stroke-dasharray="5 5"/>
      <!-- Stage 2: Adolescence (chaotic tangled growth) -->
      <g opacity="0.88">
        <rect x="308" y="274" width="184" height="102" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 5"/>
        <circle cx="358" cy="198" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="436" cy="176" r="28" fill="none" stroke="{pal["accent"]}" stroke-width="3"/>
        <path d="M 332 246 Q 388 186 456 238" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="4 5"/>
        <path d="M 358 222 L 436 204" stroke="{pal["accent"]}" stroke-width="2.5"/>
        {figure(398, 208, pal["cream"], 0.56)}
      </g>
      <!-- Arrow 2 -> 3 -->
      <line x1="504" y1="232" x2="544" y2="212" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <polygon points="552,208 532,206 540,224" fill="{pal["accent"]}"/>
      <!-- Stage 3: Maturity (symmetrical glowing temple/system) -->
      {halo(640, 146, 92, pal["accent"], 0.48, 0.16)}
      <polygon points="554,198 640,118 726,198" fill="{pal["accent"]}"/>
      <rect x="564" y="198" width="152" height="178" rx="6" fill="{pal["cream"]}"/>
      <rect x="586" y="224" width="32" height="152" fill="{pal["bg_dark"]}" opacity="0.2"/>
      <rect x="624" y="224" width="32" height="152" fill="{pal["bg_dark"]}" opacity="0.2"/>
      <rect x="662" y="224" width="32" height="152" fill="{pal["bg_dark"]}" opacity="0.2"/>
      {star4(640, 168, 16, pal["cream"])}
      {checkmark(712, 118, 20, pal["accent"], pal["bg_dark"])}
    ''')


# ---------------------------------------------------------------------------
# Book 126: Cibo ultraprocessato (Chris van Tulleken) — 7 scenes
# ---------------------------------------------------------------------------

def _s126_01(pal: dict) -> str:
    """A month of ultra-processed food: 30-day grid, low battery, restless moon, empty bowl."""
    cells = []
    for r in range(5):
        for c in range(6):
            x = 92 + c * 42
            y = 114 + r * 42
            col = pal["accent"] if (r * 6 + c) % 5 != 0 else pal["muted"]
            op = 0.78 if (r * 6 + c) % 5 != 0 else 0.42
            cells.append(f'<rect x="{x}" y="{y}" width="32" height="32" rx="5" fill="{col}" opacity="{op}"/>')
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- 30-day calendar board -->
      <rect x="74" y="84" width="280" height="258" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="74" y="84" width="280" height="22" rx="10" fill="{pal["muted"]}" opacity="0.6"/>
      {"".join(cells)}
      <!-- Right: physiological impact icons -->
      <!-- Low draining battery -->
      <g transform="translate(432, 98)">
        <rect x="0" y="0" width="142" height="58" rx="10" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
        <rect x="142" y="16" width="12" height="26" rx="4" fill="{pal["cream"]}"/>
        <rect x="12" y="12" width="32" height="34" rx="4" fill="{pal["accent"]}"/>
        <rect x="52" y="12" width="76" height="34" rx="4" fill="{pal["muted"]}" opacity="0.22"/>
      </g>
      <!-- Restless sleep crescent moon -->
      <g transform="translate(658, 128)">
        <circle cx="0" cy="0" r="32" fill="{pal["soft"]}"/>
        <circle cx="14" cy="-8" r="28" fill="{pal["bg_mid"]}"/>
        <path d="M -52 24 L -38 14 L -24 24 L -10 14" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      <!-- Empty unsatiated bowl below -->
      <g transform="translate(566, 286)">
        {halo(0, -14, 72, pal["accent"], 0.35, 0.12)}
        <path d="M -92 -10 L 92 -10 A 92 78 0 0 1 -92 -10 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <ellipse cx="0" cy="-10" rx="92" ry="18" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      </g>
    ''')


def _s126_02(pal: dict) -> str:
    """NOVA classification: 4 stepped columns from whole apple to industrial flask carton."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Step 1: Whole natural apple -->
      <g transform="translate(148, 368)">
        <rect x="-56" y="-88" width="112" height="88" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
        <circle cx="0" cy="-126" r="28" fill="{pal["cream"]}"/>
        <path d="M 0 -154 Q 16 -172 28 -164" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Step 2: Culinary ingredient jar -->
      <g transform="translate(316, 368)">
        <rect x="-56" y="-134" width="112" height="134" rx="8" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
        {jar(-32, -214, 64, 74, pal["cream"], pal["soft"])}
      </g>
      <!-- Step 3: Processed bread loaf -->
      <g transform="translate(484, 368)">
        <rect x="-56" y="-184" width="112" height="184" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <path d="M -38 -192 L -38 -226 Q -38 -254 0 -254 Q 38 -254 38 -226 L 38 -192 Z" fill="{pal["soft"]}"/>
        <line x1="-22" y1="-224" x2="-8" y2="-238" stroke="{pal["bg_dark"]}" stroke-width="3" opacity="0.5"/>
        <line x1="8" y1="-224" x2="22" y2="-238" stroke="{pal["bg_dark"]}" stroke-width="3" opacity="0.5"/>
      </g>
      <!-- Step 4: Ultra-processed glowing carton + chemical flask -->
      <g transform="translate(652, 368)">
        {halo(0, -288, 68, pal["accent"], 0.45, 0.16)}
        <rect x="-56" y="-238" width="112" height="238" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
        <rect x="-36" y="-330" width="72" height="84" rx="8" fill="{pal["accent"]}"/>
        <!-- Flask emblem on box -->
        <path d="M -8 -314 L 8 -314 L 8 -296 L 22 -268 L -22 -268 L -8 -296 Z" fill="{pal["bg_dark"]}"/>
        <circle cx="-4" cy="-278" r="3" fill="{pal["cream"]}"/>
        <circle cx="8" cy="-282" r="2.5" fill="{pal["cream"]}"/>
      </g>
      <!-- Rising diagonal processing curve -->
      <path d="M 96 254 Q 380 186 588 86" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="7 7" opacity="0.55"/>
    ''')


def _s126_03(pal: dict) -> str:
    """Kevin Hall's 2019 NIH study: whole-food plate vs overflowing UPF calorie bar."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Unprocessed whole food plate + lower balanced bar -->
      <circle cx="198" cy="284" r="68" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <circle cx="198" cy="284" r="46" fill="none" stroke="{pal["soft"]}" stroke-width="1.5"/>
      <ellipse cx="182" cy="276" rx="22" ry="12" transform="rotate(-24 182 276)" fill="{pal["cream"]}"/>
      <ellipse cx="216" cy="296" rx="18" ry="10" transform="rotate(20 216 296)" fill="{pal["soft"]}"/>
      <circle cx="216" cy="268" r="11" fill="{pal["accent"]}"/>
      <!-- Moderate energy bar -->
      <rect x="158" y="136" width="80" height="58" rx="8" fill="{pal["cream"]}" opacity="0.9"/>
      <line x1="124" y1="136" x2="274" y2="136" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 5"/>
      <!-- RIGHT: Ultra-processed tray + towering calorie surplus bar -->
      <rect x="498" y="246" width="204" height="94" rx="12" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <circle cx="556" cy="294" r="24" fill="{pal["accent"]}"/>
      <circle cx="556" cy="294" r="9" fill="{pal["shadow"]}"/>
      <rect x="602" y="264" width="38" height="60" rx="6" fill="{pal["cream"]}"/>
      <rect x="652" y="276" width="32" height="48" rx="6" fill="{pal["soft"]}"/>
      <!-- Towering overflowing calorie bar -->
      {halo(600, 128, 86, pal["accent"], 0.42, 0.14)}
      <rect x="560" y="66" width="80" height="162" rx="8" fill="{pal["accent"]}"/>
      <rect x="560" y="136" width="80" height="92" rx="8" fill="{pal["cream"]}" opacity="0.28"/>
      <line x1="518" y1="136" x2="682" y2="136" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="5 5"/>
      <!-- Upward delta arrow -->
      <line x1="668" y1="130" x2="668" y2="74" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="668,60 656,82 680,82" fill="{pal["accent"]}"/>
    ''')


def _s126_04(pal: dict) -> str:
    """Identical twins in different food environments (whole kitchen vs fast-food neon)."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Calm tree / whole-food environment -->
      <circle cx="146" cy="144" r="46" fill="{pal["soft"]}" opacity="0.35"/>
      <rect x="140" y="182" width="12" height="186" rx="4" fill="{pal["soft"]}" opacity="0.45"/>
      <circle cx="198" cy="116" r="24" fill="{pal["cream"]}" opacity="0.25"/>
      {figure(238, 152, pal["cream"], 0.88)}
      <!-- RIGHT: Fast-food environment with striped neon sign -->
      <rect x="616" y="96" width="102" height="62" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <line x1="636" y1="118" x2="698" y2="118" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="646" y1="138" x2="688" y2="138" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <rect x="662" y="158" width="10" height="210" fill="{pal["muted"]}" opacity="0.6"/>
      {halo(562, 224, 92, pal["accent"], 0.35, 0.12)}
      <!-- Slightly wider silhouette scale to depict environmental weight divergence -->
      <g transform="translate(562, 152) scale(1.18, 0.96) translate(-562, -152)">
        {figure(562, 152, pal["accent"], 0.9)}
      </g>
      <!-- Mirrored DNA dots connecting the two twins -->
      <circle cx="378" cy="112" r="6" fill="{pal["cream"]}"/>
      <circle cx="422" cy="112" r="6" fill="{pal["accent"]}"/>
      <line x1="384" y1="112" x2="416" y2="112" stroke="{pal["cream"]}" stroke-width="2" opacity="0.5"/>
    ''')


def _s126_05(pal: dict) -> str:
    """Soft and fast food: rapid funnel melting ahead of the lagging brain satiety signal."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Fast dissolving funnel with soft rounded drops -->
      <polygon points="122,126 322,126 254,234 190,234" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <!-- Soft bread/pastry shapes melting into funnel -->
      <rect x="164" y="88" width="116" height="34" rx="17" fill="{pal["cream"]}"/>
      <circle cx="222" cy="258" r="10" fill="{pal["accent"]}"/>
      <circle cx="222" cy="294" r="13" fill="{pal["accent"]}"/>
      <circle cx="222" cy="336" r="16" fill="{pal["accent"]}" opacity="0.88"/>
      <!-- Speed lines along funnel -->
      <line x1="114" y1="248" x2="114" y2="332" stroke="{pal["soft"]}" stroke-width="3" stroke-dasharray="10 8" stroke-linecap="round"/>
      <line x1="330" y1="248" x2="330" y2="332" stroke="{pal["soft"]}" stroke-width="3" stroke-dasharray="10 8" stroke-linecap="round"/>
      <!-- Lagging dashed connection across -->
      <line x1="358" y1="210" x2="508" y2="210" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="6 9"/>
      <polygon points="520,210 498,196 498,224" fill="{pal["muted"]}"/>
      <!-- Right: Brain/mind satiety dome with slow clock -->
      {halo(608, 198, 86, pal["soft"], 0.35, 0.12)}
      <path d="M 550 226 A 56 56 0 0 1 608 136 A 58 56 0 0 1 666 226 Q 666 266 608 266 Q 550 266 550 226 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Slow clock centered inside brain -->
      <circle cx="608" cy="204" r="32" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <line x1="608" y1="204" x2="608" y2="182" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      <line x1="608" y1="204" x2="626" y2="212" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


def _s126_06(pal: dict) -> str:
    """Advertising and health claims: glossy box with sparkles diverting spotlight away."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: flashy food box crowned with health badges -->
      {halo(248, 224, 126, pal["accent"], 0.42, 0.15)}
      <rect x="158" y="138" width="180" height="232" rx="14" fill="{pal["cream"]}"/>
      <rect x="180" y="168" width="136" height="44" rx="8" fill="{pal["accent"]}"/>
      <rect x="180" y="232" width="108" height="14" rx="4" fill="{pal["bg_dark"]}" opacity="0.3"/>
      <rect x="180" y="260" width="84" height="14" rx="4" fill="{pal["bg_dark"]}" opacity="0.3"/>
      <!-- Sparkling badge stickers -->
      {star4(152, 124, 22, pal["accent"])}
      {star4(344, 152, 18, pal["accent"])}
      <circle cx="316" cy="306" r="28" fill="{pal["accent"]}"/>
      {checkmark(316, 306, 28, pal["accent"], pal["cream"])}
      <!-- Spotlight beam distracting rightward -->
      <polygon points="338,186 732,96 732,334" fill="{pal["cream"]}" opacity="0.08"/>
      <!-- Right: spotlighted treadmill / distraction symbol -->
      <circle cx="604" cy="216" r="74" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="7 7"/>
      <!-- Minimalist running wheel / shoe distraction -->
      <path d="M 556 238 L 622 238 Q 648 238 648 220 Q 630 212 608 192 L 568 192 L 556 218 Z"
            fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <line x1="546" y1="252" x2="658" y2="252" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s126_07(pal: dict) -> str:
    """Cook simple: warm wooden cutting board with whole vegetables & simmering pot."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Warm halo behind pot -->
      {halo(496, 212, 118, pal["accent"], 0.38, 0.14)}
      <!-- Left: cutting board with whole ingredients -->
      <rect x="88" y="294" width="296" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="64" y="308" width="28" height="16" rx="6" fill="{pal["cream"]}"/>
      <!-- Whole tomato -->
      <circle cx="152" cy="264" r="30" fill="{pal["accent"]}"/>
      <path d="M 142 234 Q 152 220 162 234" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Leafy greens -->
      <ellipse cx="238" cy="268" rx="34" ry="18" transform="rotate(-24 238 268)" fill="{pal["cream"]}"/>
      <ellipse cx="258" cy="256" rx="28" ry="14" transform="rotate(18 258 256)" fill="{pal["soft"]}"/>
      <!-- Garlic / onion bulb -->
      <path d="M 326 294 C 296 294 298 256 326 242 C 354 256 356 294 326 294 Z" fill="{pal["cream"]}"/>
      <!-- Minimalist knife leaning gently above -->
      <polygon points="104,196 232,196 218,218 104,218" fill="{pal["cream"]}"/>
      <rect x="232" y="196" width="54" height="16" rx="4" fill="{pal["accent"]}"/>
      <!-- Right: simmering cooking pot with rising steam -->
      <rect x="442" y="218" width="184" height="118" rx="18" fill="{pal["cream"]}"/>
      <rect x="420" y="238" width="24" height="14" rx="5" fill="{pal["accent"]}"/>
      <rect x="624" y="238" width="24" height="14" rx="5" fill="{pal["accent"]}"/>
      <path d="M 452 218 A 82 28 0 0 1 616 218 Z" fill="{pal["shadow"]}"/>
      <circle cx="534" cy="184" r="10" fill="{pal["accent"]}"/>
      <path d="M 488 164 Q 502 138 488 112" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 534 156 Q 548 126 534 96" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>
      <path d="M 580 164 Q 594 138 580 112" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


# ---------------------------------------------------------------------------
# Book 145: Lezioni dalla storia (Will & Ariel Durant) — 7 scenes
# ---------------------------------------------------------------------------

def _s145_01(pal: dict) -> str:
    """100 pages after 10,000: 11 heavy volumes distilling into one radiant slim book."""
    vols = "".join(
        f'<rect x="{96 + (i % 2) * 8}" y="{346 - i * 24}" width="176" height="20" rx="4" '
        f'fill="{pal["shadow"] if i % 2 == 0 else pal["muted"]}" stroke="{pal["cream"]}" stroke-width="1.5" opacity="0.86"/>'
        for i in range(11)
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: towering stack of 11 volumes -->
      {vols}
      <!-- Distilling arrow funnel -->
      <path d="M 308 162 L 424 224 L 308 286 Z" fill="{pal["accent"]}" opacity="0.18"/>
      <line x1="312" y1="224" x2="438" y2="224" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="452,224 428,208 428,240" fill="{pal["accent"]}"/>
      <!-- Right: single radiant slim book on pedestal -->
      <rect x="498" y="330" width="184" height="42" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      {halo(590, 214, 108, pal["accent"], 0.45, 0.16)}
      <rect x="520" y="114" width="140" height="196" rx="10" fill="{pal["cream"]}"/>
      <rect x="520" y="114" width="22" height="196" rx="6" fill="{pal["accent"]}"/>
      <line x1="564" y1="168" x2="634" y2="168" stroke="{pal["bg_dark"]}" stroke-width="4" opacity="0.45"/>
      <line x1="564" y1="194" x2="622" y2="194" stroke="{pal["bg_dark"]}" stroke-width="4" opacity="0.45"/>
      {star4(598, 252, 22, pal["accent"])}
    ''')


def _s145_02(pal: dict) -> str:
    """History is biology: double helix curve rising into organic tree & classical column."""
    pts1 = []
    pts2 = []
    for i in range(25):
        t = i / 24
        y = 376 - t * 296
        dx = math.sin(t * math.pi * 2.5) * 44
        pts1.append(f"{226 + dx:.1f},{y:.1f}")
        pts2.append(f"{226 - dx:.1f},{y:.1f}")
    rungs = "".join(
        f'<line x1="{226 + math.sin((i / 12) * math.pi * 2.5) * 44:.1f}" y1="{376 - (i / 12) * 296:.1f}" '
        f'x2="{226 - math.sin((i / 12) * math.pi * 2.5) * 44:.1f}" y2="{376 - (i / 12) * 296:.1f}" '
        f'stroke="{pal["muted"]}" stroke-width="2.5" opacity="0.55"/>'
        for i in range(1, 12)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: DNA biological helix -->
      {rungs}
      <polyline points="{" ".join(pts1)}" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <polyline points="{" ".join(pts2)}" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Center bridging wave -->
      <path d="M 304 224 Q 368 184 432 224" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="6 6"/>
      <!-- Right: growing branching tree morphing into classical temple roof -->
      {halo(576, 174, 114, pal["accent"], 0.35, 0.12)}
      <rect x="478" y="346" width="196" height="30" rx="4" fill="{pal["cream"]}"/>
      <rect x="502" y="218" width="24" height="128" fill="{pal["soft"]}"/>
      <rect x="564" y="218" width="24" height="128" fill="{pal["cream"]}"/>
      <rect x="626" y="218" width="24" height="128" fill="{pal["soft"]}"/>
      <polygon points="468,218 576,126 684,218" fill="{pal["accent"]}"/>
      <circle cx="576" cy="182" r="14" fill="{pal["cream"]}"/>
      <!-- Organic sprouting leaves rising from pediment -->
      <ellipse cx="554" cy="112" rx="18" ry="9" transform="rotate(-38 554 112)" fill="{pal["cream"]}"/>
      <ellipse cx="598" cy="112" rx="18" ry="9" transform="rotate(38 598 112)" fill="{pal["cream"]}"/>
    ''')


def _s145_03(pal: dict) -> str:
    """Solon and the debts: broken iron chain beneath classical Athenian pediment & scales."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Athenian pediment silhouette backdrop -->
      <g opacity="0.28">
        <polygon points="164,132 400,54 636,132" fill="{pal["cream"]}"/>
        <rect x="196" y="132" width="26" height="244" fill="{pal["soft"]}"/>
        <rect x="578" y="132" width="26" height="244" fill="{pal["soft"]}"/>
      </g>
      <!-- Broken debt chain halves opening wide -->
      <g transform="translate(0, 20)">
        <ellipse cx="186" cy="242" rx="34" ry="18" fill="none" stroke="{pal["muted"]}" stroke-width="8"/>
        <ellipse cx="242" cy="242" rx="34" ry="18" fill="none" stroke="{pal["muted"]}" stroke-width="8"/>
        <ellipse cx="298" cy="242" rx="34" ry="18" fill="none" stroke="{pal["cream"]}" stroke-width="8" transform="rotate(-14 298 242)"/>
        <ellipse cx="502" cy="242" rx="34" ry="18" fill="none" stroke="{pal["cream"]}" stroke-width="8" transform="rotate(14 502 242)"/>
        <ellipse cx="558" cy="242" rx="34" ry="18" fill="none" stroke="{pal["muted"]}" stroke-width="8"/>
        <ellipse cx="614" cy="242" rx="34" ry="18" fill="none" stroke="{pal["muted"]}" stroke-width="8"/>
      </g>
      <!-- Radiant golden seal breaking the chain in the center -->
      {halo(400, 262, 68, pal["accent"], 0.52, 0.2)}
      <circle cx="400" cy="262" r="34" fill="{pal["accent"]}"/>
      {star4(400, 262, 20, pal["cream"])}
      <!-- Sparks radiating out -->
      <line x1="364" y1="204" x2="348" y2="178" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="400" y1="194" x2="400" y2="164" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="436" y1="204" x2="452" y2="178" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
    ''')


def _s145_04(pal: dict) -> str:
    """Few years without war: vast grid of conflict years with rare glowing peace slivers."""
    blocks = []
    peace_indices = {14, 37, 52, 76, 91, 108, 125}
    idx = 0
    for r in range(8):
        for c in range(16):
            x = 88 + c * 39
            y = 104 + r * 28
            is_peace = idx in peace_indices
            col = pal["accent"] if is_peace else pal["muted"]
            op = 0.98 if is_peace else 0.3
            h = 20 if is_peace else 16
            blocks.append(f'<rect x="{x}" y="{y}" width="31" height="{h}" rx="4" fill="{col}" opacity="{op}"/>')
            idx += 1
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Timeline matrix container -->
      <rect x="64" y="80" width="672" height="264" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
      {"".join(blocks)}
      <!-- Subtle olive/peace beacon halo over bottom row highlight -->
      {halo(400, 356, 36, pal["accent"], 0.45, 0.16)}
      <circle cx="400" cy="356" r="14" fill="{pal["accent"]}"/>
      <!-- Faint diagonal tension cross behind matrix -->
      <line x1="94" y1="96" x2="706" y2="328" stroke="{pal["cream"]}" stroke-width="1.2" opacity="0.1"/>
      <line x1="706" y1="96" x2="94" y2="328" stroke="{pal["cream"]}" stroke-width="1.2" opacity="0.1"/>
    ''')


def _s145_05(pal: dict) -> str:
    """Innovators and conservatives: anchored stone wall on left + measured blooming arch on right."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: sturdy anchored conservative stone blocks -->
      <rect x="86" y="294" width="224" height="78" rx="6" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <rect x="86" y="218" width="184" height="76" rx="6" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="3"/>
      <rect x="86" y="142" width="144" height="76" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <!-- Anchor shield emblem on wall -->
      <path d="M 192 224 L 228 236 L 222 276 Q 210 296 192 306 Q 174 296 162 276 L 156 236 Z" fill="{pal["cream"]}" opacity="0.88"/>
      <!-- Center bridging arch -->
      <path d="M 274 294 A 126 126 0 0 1 526 294" fill="none" stroke="{pal["cream"]}" stroke-width="14" stroke-linecap="round"/>
      <!-- Right: innovator glowing sprout pushing one new arc forward -->
      {halo(592, 198, 92, pal["accent"], 0.45, 0.16)}
      <line x1="592" y1="372" x2="592" y2="162" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <ellipse cx="556" cy="242" rx="34" ry="16" transform="rotate(-32 556 242)" fill="{pal["accent"]}"/>
      <ellipse cx="628" cy="222" rx="34" ry="16" transform="rotate(32 628 222)" fill="{pal["cream"]}"/>
      <circle cx="592" cy="146" r="20" fill="{pal["accent"]}"/>
      {star4(592, 96, 14, pal["cream"])}
    ''')


def _s145_06(pal: dict) -> str:
    """Human nature: ancient king & modern figure sharing the exact same glowing heart/flame."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- Left: Ancient king silhouette with crown -->
      {figure(208, 166, pal["soft"], 0.94)}
      <polygon points="182,146 186,112 200,130 208,104 216,130 230,112 234,146" fill="{pal["accent"]}"/>
      <!-- Right: Modern silhouette -->
      {figure(592, 166, pal["cream"], 0.94)}
      <rect x="570" y="136" width="44" height="8" rx="4" fill="{pal["accent"]}" opacity="0.8"/>
      <!-- Center: timeless shared heart/flame emblem bridging millennia -->
      {halo(400, 214, 78, pal["accent"], 0.52, 0.2)}
      <circle cx="400" cy="214" r="46" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3.5"/>
      <path d="M 400 240 C 370 218 368 192 386 188 C 395 186 398 192 400 198 C 402 192 405 186 414 188 C 432 192 430 218 400 240 Z"
            fill="{pal["accent"]}"/>
      <!-- Horizontal connecting lines -->
      <line x1="258" y1="214" x2="348" y2="214" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
      <line x1="452" y1="214" x2="542" y2="214" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 6" opacity="0.6"/>
    ''')


def _s145_07(pal: dict) -> str:
    """Civilization is learned: generational relay passing a glowing torch up a staircase."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Ascending generational staircase -->
      <rect x="86" y="326" width="168" height="50" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <rect x="254" y="276" width="168" height="100" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2"/>
      <rect x="422" y="226" width="168" height="150" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <rect x="590" y="176" width="136" height="200" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <!-- Elder figure on lower step -->
      {figure(178, 174, pal["soft"], 0.72)}
      <!-- Middle generation handing torch upward -->
      {figure(342, 134, pal["cream"], 0.72)}
      <!-- Youngest generation reaching higher -->
      {figure(504, 96, pal["accent"], 0.68)}
      <!-- Radiant torch floating at relay peak -->
      {halo(422, 118, 62, pal["accent"], 0.5, 0.2)}
      <line x1="422" y1="168" x2="422" y2="122" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 422 76 C 442 98 442 122 422 128 C 402 122 402 98 422 76 Z" fill="{pal["accent"]}"/>
      <!-- Open book & science star resting on top step -->
      <path d="M 616 168 L 656 156 L 696 168 L 696 138 L 656 126 L 616 138 Z" fill="{pal["cream"]}"/>
      <line x1="656" y1="126" x2="656" y2="156" stroke="{pal["accent"]}" stroke-width="3"/>
      {star4(656, 86, 16, pal["accent"])}
    ''')


# ---------------------------------------------------------------------------
# Book 159: Scala (Geoffrey West) — 7 scenes
# ---------------------------------------------------------------------------

def _s159_01(pal: dict) -> str:
    """Mouse and elephant: 3/4 power law sublinear scaling curve."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Subtle coordinate axes -->
      <line x1="94" y1="368" x2="94" y2="72" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <line x1="94" y1="368" x2="724" y2="368" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>
      <!-- Dashed linear slope (1.0) vs luminous sublinear 3/4 power curve -->
      <line x1="94" y1="368" x2="684" y2="66" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="7 8" opacity="0.5"/>
      <path d="M 94 368 Q 302 222 694 148" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Tiny mouse silhouette on left -->
      <g transform="translate(178, 348)">
        <ellipse cx="0" cy="0" rx="22" ry="13" fill="{pal["cream"]}"/>
        <circle cx="14" cy="-12" r="9" fill="{pal["cream"]}"/>
        <path d="M -22 2 Q -46 6 -48 -10" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
      </g>
      {halo(178, 316, 20, pal["accent"], 0.45, 0.2)}
      <circle cx="178" cy="316" r="6" fill="{pal["accent"]}"/>
      <!-- Monumental stylized elephant silhouette on right -->
      <g transform="translate(556, 238)">
        <rect x="-86" y="42" width="32" height="88" rx="10" fill="{pal["cream"]}"/>
        <rect x="-32" y="54" width="32" height="76" rx="10" fill="{pal["cream"]}"/>
        <rect x="24" y="48" width="32" height="82" rx="10" fill="{pal["cream"]}"/>
        <ellipse cx="-8" cy="6" rx="96" ry="68" fill="{pal["cream"]}"/>
        <!-- Head, ear & trunk -->
        <circle cx="88" cy="-18" r="46" fill="{pal["cream"]}"/>
        <ellipse cx="64" cy="-22" rx="24" ry="36" fill="{pal["soft"]}"/>
        <path d="M 122 -14 Q 146 38 128 84 Q 118 98 104 86" fill="none" stroke="{pal["cream"]}" stroke-width="20" stroke-linecap="round"/>
      </g>
      {halo(556, 174, 34, pal["accent"], 0.5, 0.2)}
      <circle cx="556" cy="174" r="10" fill="{pal["accent"]}"/>
    ''')


def _s159_02(pal: dict) -> str:
    """1.5 billion heartbeats: fast mouse pulse vs slow elephant pulse around one heart."""
    fast_wave = " ".join(
        f"{x},{226 + (34 if i % 4 == 1 else -34 if i % 4 == 3 else 0)}"
        for i, x in enumerate(range(74, 286, 14))
    )
    slow_wave = "M 514 226 L 548 226 L 568 174 L 592 278 L 614 226 L 672 226 L 692 174 L 714 278 L 728 226"
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: Fast dense mouse pulse wave -->
      <rect x="64" y="138" width="234" height="176" rx="14" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.5"/>
      <polyline points="{fast_wave}" fill="none" stroke="{pal["cream"]}" stroke-width="3.2" stroke-linejoin="round"/>
      <!-- Right: Slow wide elephant pulse wave -->
      <rect x="502" y="138" width="234" height="176" rx="14" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.5"/>
      <path d="{slow_wave}" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
      <!-- Center shared glowing heart emblem -->
      {halo(400, 226, 78, pal["accent"], 0.52, 0.2)}
      <circle cx="400" cy="226" r="52" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <path d="M 400 256 C 364 232 362 198 384 192 C 394 189 398 197 400 204 C 402 197 406 189 416 192 C 438 198 436 232 400 256 Z"
            fill="{pal["accent"]}"/>
      <!-- Equalizing links -->
      <line x1="298" y1="226" x2="346" y2="226" stroke="{pal["cream"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
      <line x1="454" y1="226" x2="502" y2="226" stroke="{pal["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>
    ''')


def _s159_03(pal: dict) -> str:
    """Cities scale better: efficient sublinear pipe network under glowing superlinear skyline."""
    buildings = [
        (146, 212, 52, 94, pal["soft"]),
        (210, 174, 62, 132, pal["cream"]),
        (286, 134, 74, 172, pal["accent"]),
        (374, 96, 86, 210, pal["cream"]),
        (474, 146, 68, 160, pal["accent"]),
        (556, 186, 58, 120, pal["soft"]),
        (628, 224, 48, 82, pal["cream"]),
    ]
    b_svg = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{col}" opacity="0.92"/>'
        for x, y, w, h, col in buildings
    )
    return wrap_svg(f'''
      <!-- Horizon ground dividing city above from shared infrastructure below -->
      <rect x="0" y="306" width="800" height="144" fill="{pal["shadow"]}" opacity="0.68"/>
      <line x1="0" y1="306" x2="800" y2="306" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Superlinear innovation sparks above skyline -->
      {halo(417, 94, 68, pal["accent"], 0.42, 0.14)}
      {star4(322, 96, 12, pal["accent"])}
      {star4(508, 108, 14, pal["cream"])}
      {star4(417, 56, 16, pal["accent"])}
      <!-- City skyline -->
      {b_svg}
      <!-- Sublinear efficient branching pipes underneath -->
      <path d="M 400 306 L 400 348 M 400 348 L 220 388 M 400 348 L 580 388 M 220 388 L 146 306 M 220 388 L 298 306 M 580 388 L 504 306 M 580 388 L 652 306"
            fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="400" cy="348" r="10" fill="{pal["cream"]}"/>
      <circle cx="220" cy="388" r="7" fill="{pal["accent"]}"/>
      <circle cx="580" cy="388" r="7" fill="{pal["accent"]}"/>
    ''')


def _s159_04(pal: dict) -> str:
    """Linear extrapolation danger (Tusko case): straight naive ramp into warning triangle."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- Small cat-scale silhouette & single dot on left -->
      <circle cx="152" cy="336" r="24" fill="{pal["cream"]}"/>
      <polygon points="134,316 140,298 152,314" fill="{pal["cream"]}"/>
      <polygon points="154,314 166,298 172,316" fill="{pal["cream"]}"/>
      <circle cx="152" cy="272" r="8" fill="{pal["accent"]}"/>
      <!-- Naive straight dashed linear scaling line shooting straight up -->
      <line x1="152" y1="272" x2="554" y2="108" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="10 8"/>
      <!-- Right: Towering heavy mass block & clear warning triangle -->
      <rect x="466" y="198" width="218" height="170" rx="28" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      {halo(574, 128, 74, pal["accent"], 0.48, 0.18)}
      <polygon points="574,74 636,178 512,178" fill="{pal["accent"]}" stroke="{pal["bg_dark"]}" stroke-width="4" stroke-linejoin="round"/>
      <line x1="574" y1="108" x2="574" y2="146" stroke="{pal["bg_dark"]}" stroke-width="8" stroke-linecap="round"/>
      <circle cx="574" cy="162" r="5" fill="{pal["bg_dark"]}"/>
    ''')


def _s159_05(pal: dict) -> str:
    """Galileo's giants: proportional bone pillar vs oversized giant legs cracking under volume."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- Left: proportional sturdy small column/figure -->
      <rect x="164" y="218" width="72" height="72" rx="8" fill="{pal["cream"]}"/>
      <rect x="176" y="290" width="20" height="86" rx="5" fill="{pal["accent"]}"/>
      <rect x="204" y="290" width="20" height="86" rx="5" fill="{pal["accent"]}"/>
      {checkmark(200, 174, 20, pal["accent"], pal["bg_dark"])}
      <!-- Right: massive oversized cubic volume crushing thin legs -->
      <rect x="498" y="88" width="204" height="168" rx="18" fill="{pal["cream"]}"/>
      <rect x="526" y="116" width="148" height="112" rx="10" fill="{pal["bg_dark"]}" opacity="0.16"/>
      <!-- Downward weight arrows -->
      <line x1="600" y1="126" x2="600" y2="218" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <polygon points="600,232 584,206 616,206" fill="{pal["accent"]}"/>
      <!-- Thin legs showing stress fracture cracks -->
      <rect x="556" y="256" width="24" height="120" rx="5" fill="{pal["muted"]}"/>
      <rect x="620" y="256" width="24" height="120" rx="5" fill="{pal["muted"]}"/>
      <polyline points="552,312 568,322 558,334 576,342" fill="none" stroke="{pal["bg_dark"]}" stroke-width="4"/>
      <polyline points="616,304 632,316 622,328 640,338" fill="none" stroke="{pal["bg_dark"]}" stroke-width="4"/>
    ''')


def _s159_06(pal: dict) -> str:
    """Companies die, cities endure: fading bell-curve tower vs resilient diverse city hub."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- Left: single corporate tower with finite bell-curve arc -->
      <path d="M 86 346 Q 200 72 314 346" fill="none" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="7 7"/>
      <rect x="166" y="182" width="68" height="190" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="184" y1="212" x2="216" y2="212" stroke="{pal["muted"]}" stroke-width="4"/>
      <line x1="184" y1="242" x2="216" y2="242" stroke="{pal["muted"]}" stroke-width="4"/>
      <circle cx="314" cy="346" r="10" fill="{pal["muted"]}"/>
      <!-- Right: resilient living circular city network -->
      {halo(600, 224, 128, pal["accent"], 0.35, 0.12)}
      <circle cx="600" cy="224" r="96" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 6"/>
      <circle cx="600" cy="224" r="56" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Diverse mini symbols orbiting city core -->
      <rect x="580" y="206" width="18" height="36" fill="{pal["cream"]}"/>
      <rect x="602" y="196" width="18" height="46" fill="{pal["accent"]}"/>
      <circle cx="600" cy="128" r="18" fill="{pal["cream"]}"/>
      <circle cx="686" cy="212" r="16" fill="{pal["accent"]}"/>
      <circle cx="514" cy="212" r="16" fill="{pal["soft"]}"/>
      <circle cx="546" cy="302" r="15" fill="{pal["cream"]}"/>
      <circle cx="654" cy="302" r="15" fill="{pal["accent"]}"/>
    ''')


def _s159_07(pal: dict) -> str:
    """Life accelerates: tilted treadmill belt with escalating motion lines and clock vortex."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tilted accelerating treadmill deck -->
      <polygon points="116,326 672,188 684,234 128,372" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <!-- Rollers -->
      <circle cx="132" cy="348" r="24" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <circle cx="670" cy="212" r="24" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Speed dashes moving backward -->
      <line x1="168" y1="226" x2="296" y2="194" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="12 10" stroke-linecap="round"/>
      <line x1="204" y1="264" x2="352" y2="228" stroke="{pal["soft"]}" stroke-width="2.5" stroke-dasharray="10 10" stroke-linecap="round"/>
      <!-- Running leaning silhouettes accelerating upward -->
      {figure(324, 152, pal["soft"], 0.68, 0.72)}
      {figure(476, 114, pal["cream"], 0.74)}
      <!-- Clock gear ahead driving the pace -->
      {halo(646, 112, 58, pal["accent"], 0.48, 0.16)}
      {gear(646, 112, 46, 36, 10, pal["accent"], pal["bg_dark"])}
      <line x1="646" y1="112" x2="646" y2="90" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="646" y1="112" x2="664" y2="118" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round"/>
    ''')


# ---------------------------------------------------------------------------
# Book 179: Titan (Ron Chernow) — 7 scenes
# ---------------------------------------------------------------------------

def _s179_01(pal: dict) -> str:
    """Job Day: clerk's accounting ledger, desk lamp, quill & starred calendar tile."""
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Desk surface -->
      <rect x="76" y="328" width="648" height="24" rx="6" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Warm desk lamp casting halo on left -->
      {halo(178, 178, 92, pal["accent"], 0.42, 0.16)}
      <rect x="148" y="316" width="60" height="12" rx="4" fill="{pal["accent"]}"/>
      <line x1="178" y1="316" x2="178" y2="212" stroke="{pal["cream"]}" stroke-width="6"/>
      <path d="M 134 212 L 222 212 L 204 166 L 152 166 Z" fill="{pal["accent"]}"/>
      <!-- Open double-page accounting ledger -->
      <g transform="translate(274, 152)">
        <rect x="0" y="0" width="328" height="176" rx="8" fill="{pal["cream"]}"/>
        <line x1="164" y1="0" x2="164" y2="176" stroke="{pal["bg_dark"]}" stroke-width="4" opacity="0.35"/>
        {"".join(
            f'<line x1="22" y1="{y}" x2="144" y2="{y}" stroke="{pal["bg_dark"]}" stroke-width="2.5" opacity="0.3"/>'
            f'<line x1="184" y1="{y}" x2="306" y2="{y}" stroke="{pal["bg_dark"]}" stroke-width="2.5" opacity="0.3"/>'
            for y in range(34, 156, 26)
        )}
        <!-- Highlighted balance line -->
        <rect x="184" y="132" width="122" height="14" rx="4" fill="{pal["accent"]}"/>
      </g>
      <!-- Inkwell & angled quill -->
      <rect x="628" y="294" width="42" height="34" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <line x1="650" y1="294" x2="704" y2="196" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 672 254 Q 716 238 712 186 Q 680 212 672 254 Z" fill="{pal["accent"]}"/>
      <!-- Starred calendar badge above right -->
      <rect x="614" y="76" width="84" height="86" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <rect x="614" y="76" width="84" height="22" rx="8" fill="{pal["accent"]}"/>
      {star4(656, 130, 18, pal["cream"])}
    ''')


def _s179_02(pal: dict) -> str:
    """One drop less: solder droplets along kerosene tin rim, 40th drop saved inside halo."""
    drops = "".join(
        f'<circle cx="{154 + i * 52}" cy="242" r="14" fill="{pal["cream"]}"/>'
        for i in range(8)
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Kerosene tin body silhouette -->
      <rect x="96" y="242" width="608" height="134" rx="10" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="96" y="242" width="608" height="24" rx="6" fill="{pal["soft"]}" opacity="0.5"/>
      <!-- Precision row of solder drops along seam -->
      {drops}
      <!-- The one saved final drop glowing inside radiant halo above -->
      {halo(618, 128, 72, pal["accent"], 0.55, 0.22)}
      <path d="M 618 76 C 652 126 652 164 618 164 C 584 164 584 126 618 76 Z" fill="{pal["accent"]}"/>
      <circle cx="608" cy="134" r="6" fill="{pal["cream"]}" opacity="0.65"/>
      <!-- Subtle dotted gap arrow showing 1 drop saved -->
      <line x1="618" y1="176" x2="618" y2="232" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="5 6"/>
      <circle cx="618" cy="242" r="14" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="4 4"/>
    ''')


def _s179_03(pal: dict) -> str:
    """Standard Oil monopoly: towering refinery tanks & railroads overshadowing tiny rivals."""
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <!-- Dominant central refinery tanks -->
      {halo(400, 178, 128, pal["accent"], 0.35, 0.12)}
      <rect x="236" y="138" width="44" height="218" rx="4" fill="{pal["muted"]}"/>
      <rect x="520" y="114" width="44" height="242" rx="4" fill="{pal["muted"]}"/>
      <!-- Giant central storage silos -->
      <rect x="278" y="182" width="128" height="174" rx="16" fill="{pal["cream"]}"/>
      <rect x="382" y="148" width="146" height="208" rx="18" fill="{pal["accent"]}"/>
      <path d="M 278 198 Q 342 162 406 198" fill="none" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.4"/>
      <path d="M 382 168 Q 455 128 528 168" fill="none" stroke="{pal["shadow"]}" stroke-width="4" opacity="0.4"/>
      <!-- Converging railroad tracks at bottom -->
      <line x1="56" y1="418" x2="296" y2="356" stroke="{pal["cream"]}" stroke-width="4"/>
      <line x1="744" y1="418" x2="504" y2="356" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Tiny dim rival huts on far edges -->
      <g opacity="0.48">
        <rect x="92" y="302" width="66" height="54" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
        <rect x="642" y="308" width="66" height="48" rx="4" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      </g>
    ''')


def _s179_04(pal: dict) -> str:
    """Ida Tarbell: investigative magnifying glass shining across newspaper columns."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Stacked investigative newspaper broadsheets -->
      <rect x="138" y="96" width="388" height="256" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5" transform="rotate(-4 332 224)"/>
      <rect x="172" y="88" width="388" height="266" rx="10" fill="{pal["cream"]}"/>
      <!-- Newspaper header bar & columns -->
      <rect x="206" y="114" width="320" height="24" rx="4" fill="{pal["bg_dark"]}"/>
      {"".join(
          f'<rect x="206" y="{y}" width="144" height="10" rx="3" fill="{pal["bg_dark"]}" opacity="0.32"/>'
          f'<rect x="378" y="{y}" width="148" height="10" rx="3" fill="{pal["bg_dark"]}" opacity="0.32"/>'
          for y in range(162, 316, 26)
      )}
      <!-- Revealing magnifying glass highlighting hidden accent bars -->
      {halo(464, 232, 92, pal["accent"], 0.55, 0.2)}
      <circle cx="464" cy="232" r="68" fill="{pal["bg_dark"]}" fill-opacity="0.22" stroke="{pal["accent"]}" stroke-width="10"/>
      <rect x="424" y="210" width="80" height="12" rx="4" fill="{pal["accent"]}"/>
      <rect x="424" y="236" width="66" height="12" rx="4" fill="{pal["accent"]}"/>
      <line x1="514" y1="282" x2="604" y2="368" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
      {star4(618, 128, 16, pal["accent"])}
    ''')


def _s179_05(pal: dict) -> str:
    """The breakup (1911): one cracked monolith expanding into many brighter independent orbs."""
    orbs = [
        (492, 118, 30, pal["accent"]),
        (604, 102, 36, pal["cream"]),
        (694, 162, 26, pal["accent"]),
        (542, 212, 32, pal["cream"]),
        (652, 256, 38, pal["accent"]),
        (518, 316, 28, pal["accent"]),
        (626, 342, 24, pal["cream"]),
    ]
    orb_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
        f'<circle cx="{x}" cy="{y}" r="{r * 0.45:.1f}" fill="{pal["bg_dark"]}" opacity="0.2"/>'
        for x, y, r, col in orbs
    )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: single cracked monolith -->
      <rect x="98" y="138" width="186" height="238" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.5"/>
      <polyline points="196,138 176,196 208,246 182,304 198,376" fill="none" stroke="{pal["accent"]}" stroke-width="5" stroke-linejoin="round"/>
      <!-- Expanding split arrow -->
      <line x1="316" y1="246" x2="418" y2="246" stroke="{pal["accent"]}" stroke-width="5" stroke-dasharray="7 6"/>
      <polygon points="432,246 408,230 408,262" fill="{pal["accent"]}"/>
      <!-- Right: thriving constellation of independent companies worth even more -->
      {halo(598, 224, 152, pal["accent"], 0.32, 0.1)}
      {orb_svg}
    ''')


def _s179_06(pal: dict) -> str:
    """The philanthropist: arcs of wealth nourishing university dome & medical science flask."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Left: generous radiating golden vault / hand -->
      <rect x="96" y="256" width="144" height="120" rx="14" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="168" cy="316" r="30" fill="{pal["accent"]}"/>
      <circle cx="168" cy="316" r="12" fill="{pal["cream"]}"/>
      <!-- Flowing arcs from wealth to institutions -->
      <path d="M 196 254 Q 312 104 432 198" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="7 6"/>
      <path d="M 224 268 Q 392 142 608 214" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-dasharray="6 7" opacity="0.72"/>
      <!-- Center: University dome -->
      <g transform="translate(432, 376)">
        <path d="M -72 -114 A 72 68 0 0 1 72 -114 Z" fill="{pal["accent"]}"/>
        <rect x="-82" y="-114" width="164" height="114" rx="4" fill="{pal["cream"]}"/>
        <rect x="-56" y="-88" width="22" height="88" fill="{pal["bg_dark"]}" opacity="0.22"/>
        <rect x="-11" y="-88" width="22" height="88" fill="{pal["bg_dark"]}" opacity="0.22"/>
        <rect x="34" y="-88" width="22" height="88" fill="{pal["bg_dark"]}" opacity="0.22"/>
      </g>
      <!-- Right: medical science flask with cross -->
      {halo(646, 266, 68, pal["accent"], 0.42, 0.14)}
      <path d="M 628 218 L 664 218 L 664 258 L 702 346 Q 708 368 682 368 L 610 368 Q 584 368 590 346 L 628 258 Z"
            fill="{pal["cream"]}"/>
      <rect x="636" y="294" width="20" height="52" rx="4" fill="{pal["accent"]}"/>
      <rect x="620" y="310" width="52" height="20" rx="4" fill="{pal["accent"]}"/>
    ''')


def _s179_07(pal: dict) -> str:
    """A man full of contrasts: split diamond bust — industrial gears vs luminous calm arch."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 400, True)}
      <!-- Left half: ruthless industrial gears & derrick -->
      <g opacity="0.82">
        {gear(186, 174, 58, 42, 10, pal["muted"], pal["bg_dark"], pal["shadow"])}
        <polygon points="104,368 134,242 158,242 188,368" fill="none" stroke="{pal["muted"]}" stroke-width="5"/>
        <line x1="118" y1="306" x2="174" y2="306" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <!-- Right half: calm serene arch & halo -->
      {halo(614, 184, 78, pal["accent"], 0.45, 0.16)}
      <path d="M 556 368 L 556 202 A 58 58 0 0 1 672 202 L 672 368 Z" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
      {star4(614, 184, 24, pal["cream"])}
      <!-- Central split silhouette medallion -->
      <clipPath id="leftHalf179">
        <rect x="260" y="60" width="140" height="320"/>
      </clipPath>
      <clipPath id="rightHalf179">
        <rect x="400" y="60" width="140" height="320"/>
      </clipPath>
      <g clip-path="url(#leftHalf179)">
        <circle cx="400" cy="176" r="56" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <path d="M 308 368 L 308 286 A 92 64 0 0 1 492 286 L 492 368 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="4"/>
      </g>
      <g clip-path="url(#rightHalf179)">
        <circle cx="400" cy="176" r="56" fill="{pal["cream"]}"/>
        <path d="M 308 368 L 308 286 A 92 64 0 0 1 492 286 L 492 368 Z" fill="{pal["accent"]}"/>
      </g>
    ''')


SCENES_BY_BOOK = {
    90: [
        _s090_01, _s090_02, _s090_03, _s090_04, _s090_05, _s090_06, _s090_07,
        _s090_08, _s090_09, _s090_10, _s090_11, _s090_12, _s090_13,
    ],
    107: [
        _s107_01, _s107_02, _s107_03, _s107_04, _s107_05, _s107_06, _s107_07,
    ],
    126: [
        _s126_01, _s126_02, _s126_03, _s126_04, _s126_05, _s126_06, _s126_07,
    ],
    145: [
        _s145_01, _s145_02, _s145_03, _s145_04, _s145_05, _s145_06, _s145_07,
    ],
    159: [
        _s159_01, _s159_02, _s159_03, _s159_04, _s159_05, _s159_06, _s159_07,
    ],
    179: [
        _s179_01, _s179_02, _s179_03, _s179_04, _s179_05, _s179_06, _s179_07,
    ],
}
