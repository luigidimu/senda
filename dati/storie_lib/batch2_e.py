"""Editorial 16:9 SVG story scenes — Batch 2E (Books 74, 60, 55, 53, 59)."""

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
# Book 74 — Quattromila settimane (Oliver Burkeman) — 9 scenes
# ---------------------------------------------------------------------------

def _s074_01(pal: dict) -> str:
    """Circa quattromila settimane: entire life grid on one luminous held sheet."""
    cells = []
    cols, rows = 26, 16
    x0, y0, dx, dy, sz = 198, 76, 15.6, 15.4, 10.6
    past_cut = 148
    now_idx = past_cut
    idx = 0
    for r in range(rows):
        for c in range(cols):
            cx = x0 + c * dx
            cy = y0 + r * dy
            if idx < past_cut:
                cells.append(
                    f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{sz}" height="{sz}" rx="2" '
                    f'fill="{pal["cream"]}" opacity="0.62"/>'
                )
            elif idx == now_idx:
                cells.append(
                    f'<circle cx="{cx + sz / 2:.1f}" cy="{cy + sz / 2:.1f}" r="18" '
                    f'fill="{pal["accent"]}" opacity="0.22"/>'
                    f'<rect x="{cx - 1.5:.1f}" y="{cy - 1.5:.1f}" width="{sz + 3}" height="{sz + 3}" rx="2.5" '
                    f'fill="{pal["accent"]}"/>'
                )
            else:
                cells.append(
                    f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{sz}" height="{sz}" rx="2" '
                    f'fill="none" stroke="{pal["muted"]}" stroke-width="1.3" opacity="0.55"/>'
                )
            idx += 1
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      {halo(400, 198, 224, pal["accent"], 0.22, 0.08)}
      <circle cx="400" cy="198" r="184" fill="none" stroke="{pal["cream"]}" stroke-width="1" stroke-dasharray="4 8" opacity="0.16"/>
      <!-- Sheet shadow -->
      <rect x="180" y="58" width="452" height="296" rx="14" fill="{pal["shadow"]}" opacity="0.62"/>
      <!-- Crisp single page holding a lifetime -->
      <rect x="172" y="50" width="456" height="296" rx="14" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="2.6"/>
      {"".join(cells)}
      <!-- Minimalist hands cradling the lower corners -->
      <path d="M 142 332 Q 168 358 228 356 L 236 334 Q 186 334 166 312 Z" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="1.6"/>
      <path d="M 658 332 Q 632 358 572 356 L 564 334 Q 614 334 634 312 Z" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="1.6"/>
      <!-- Warm Sunday sparkle beside current week -->
      {star4(648, 86, 13, pal["accent"])}
      {star4(150, 96, 10, pal["cream"])}
    ''')


def _s074_02(pal: dict) -> str:
    """Non finirai mai tutto: shoveling inbox pit while replies arc straight back."""
    envelopes_out = []
    for i, (ex, ey, rot) in enumerate([(262, 166, -18), (308, 120, 12), (382, 92, -8)]):
        envelopes_out.append(
            f'<g transform="translate({ex},{ey}) rotate({rot})">'
            f'<rect x="-20" y="-13" width="40" height="26" rx="4" fill="{pal["cream"]}"/>'
            f'<polyline points="-18,-10 0,3 18,-10" fill="none" stroke="{pal["shadow"]}" stroke-width="2.2"/>'
            f'</g>'
        )
    envelopes_in = []
    for i, (ex, ey, rot) in enumerate([(482, 98, 14), (558, 124, 24), (596, 184, -12), (566, 248, 18)]):
        envelopes_in.append(
            f'<g transform="translate({ex},{ey}) rotate({rot})">'
            f'<rect x="-22" y="-14" width="44" height="28" rx="4" fill="{pal["accent"]}"/>'
            f'<polyline points="-20,-11 0,4 20,-11" fill="none" stroke="{pal["cream"]}" stroke-width="2.2"/>'
            f'</g>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 344)}
      <!-- Calm acceptance orbit behind -->
      <circle cx="428" cy="222" r="168" fill="none" stroke="{pal["muted"]}" stroke-width="1.6" stroke-dasharray="6 9" opacity="0.28"/>
      {halo(430, 342, 128, pal["accent"], 0.24, 0.10)}
      <!-- Deep dark inbox pit -->
      <ellipse cx="430" cy="346" rx="146" ry="26" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.4" opacity="0.92"/>
      <ellipse cx="430" cy="350" rx="118" ry="18" fill="{pal["bg_dark"]}"/>
      <!-- Stacked envelopes inside pit -->
      <rect x="352" y="334" width="42" height="16" rx="2" fill="{pal["muted"]}" opacity="0.7" transform="rotate(-9 373 342)"/>
      <rect x="412" y="332" width="46" height="18" rx="2" fill="{pal["soft"]}" opacity="0.8" transform="rotate(6 435 341)"/>
      <rect x="462" y="336" width="38" height="15" rx="2" fill="{pal["accent_soft"]}" opacity="0.85" transform="rotate(-6 481 343)"/>
      <!-- Figure holding shovel on left -->
      {figure(184, 152, pal["cream"], 0.94)}
      <line x1="214" y1="226" x2="318" y2="306" stroke="{pal["cream"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 310 294 L 352 324 L 328 346 L 292 316 Z" fill="{pal["accent"]}"/>
      <!-- Return loop arrow from top right back into pit -->
      <path d="M 328 118 Q 440 52 544 114 Q 636 168 584 268 Q 558 312 512 324"
            fill="none" stroke="{pal["accent"]}" stroke-width="3.6" stroke-dasharray="8 8" stroke-linecap="round"/>
      <polygon points="502,327 526,312 528,336" fill="{pal["accent"]}"/>
      <!-- Outgoing swoosh from shovel -->
      <path d="M 278 262 Q 254 196 312 132" fill="none" stroke="{pal["cream"]}" stroke-width="2.4" stroke-dasharray="5 7" opacity="0.55"/>
      {"".join(envelopes_out)}
      {"".join(envelopes_in)}
    ''')


def _s074_03(pal: dict) -> str:
    """Scegli cosa trascurare: cluttered guilt items vs calm intentional focus."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Guilt clutter pulling attention -->
      <g opacity="0.86">
        <!-- Acoustic guitar silhouette with tension arcs -->
        <g transform="translate(152, 238) rotate(-18)">
          <rect x="-8" y="-118" width="16" height="84" rx="4" fill="{pal["muted"]}"/>
          <rect x="-13" y="-134" width="26" height="22" rx="4" fill="{pal["soft"]}"/>
          <circle cx="0" cy="-12" r="32" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
          <circle cx="0" cy="34" r="42" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
          <circle cx="0" cy="14" r="14" fill="{pal["bg_dark"]}"/>
        </g>
        <!-- Blinking stacked message cards -->
        <g transform="translate(238, 108)">
          <rect x="0" y="0" width="114" height="50" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.4"/>
          <line x1="18" y1="20" x2="78" y2="20" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
          <line x1="18" y1="34" x2="62" y2="34" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round" opacity="0.6"/>
          <circle cx="106" cy="4" r="10" fill="{pal["accent"]}"/>
        </g>
        <g transform="translate(254, 182)">
          <rect x="0" y="0" width="104" height="44" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.2"/>
          <line x1="16" y1="22" x2="74" y2="22" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>
          <circle cx="98" cy="4" r="9" fill="{pal["accent"]}" opacity="0.85"/>
        </g>
        <!-- TV screen box pulling left -->
        <rect x="242" y="264" width="110" height="72" rx="8" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.6"/>
        <polygon points="286,288 286,312 310,300" fill="{pal["muted"]}"/>
        <line x1="297" y1="336" x2="297" y2="366" stroke="{pal["muted"]}" stroke-width="5"/>
        <!-- Heavy guilt cloud arc over left side -->
        <path d="M 96 108 Q 140 62 204 82" fill="none" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="5 6" opacity="0.6"/>
      </g>
      <!-- RIGHT: Serene intentional neglect -->
      <g transform="translate(466, 0)">
        {halo(166, 206, 134, pal["accent"], 0.36, 0.14)}
        <!-- Muted guitar calmly resting behind gentle diagonal veil -->
        <g transform="translate(42, 260) rotate(-12)" opacity="0.28">
          <rect x="-6" y="-82" width="12" height="58" rx="3" fill="{pal["cream"]}"/>
          <circle cx="0" cy="-8" r="22" fill="{pal["cream"]}"/>
          <circle cx="0" cy="24" r="28" fill="{pal["cream"]}"/>
        </g>
        <line x1="10" y1="202" x2="86" y2="296" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 6" opacity="0.5"/>
        <!-- Calm open chair & luminous cup in clear space -->
        <rect x="114" y="232" width="106" height="14" rx="5" fill="{pal["cream"]}"/>
        <rect x="116" y="160" width="14" height="82" rx="5" fill="{pal["cream"]}"/>
        <rect x="122" y="246" width="10" height="122" fill="{pal["cream"]}" opacity="0.88"/>
        <rect x="202" y="246" width="10" height="122" fill="{pal["cream"]}" opacity="0.88"/>
        <!-- Warm glowing book / cup hovering serenely -->
        <rect x="148" y="182" width="44" height="40" rx="6" fill="{pal["accent"]}"/>
        <path d="M 192 192 Q 208 192 208 202 Q 208 212 192 212" fill="none" stroke="{pal["accent"]}" stroke-width="4"/>
        <path d="M 162 170 Q 156 156 164 144" fill="none" stroke="{pal["cream"]}" stroke-width="2.4" stroke-linecap="round" opacity="0.7"/>
        <path d="M 178 168 Q 174 152 182 140" fill="none" stroke="{pal["cream"]}" stroke-width="2.4" stroke-linecap="round" opacity="0.7"/>
        {checkmark(242, 114, 24, pal["accent"], pal["cream"])}
        {star4(82, 108, 11, pal["cream"])}
      </g>
    ''')


def _s074_04(pal: dict) -> str:
    """Pochi progetti alla volta: 9 crowded simmering pots vs 2 focused boiling pots."""
    tiny_pots = []
    for r in range(3):
        for c in range(3):
            bx = 104 + c * 84
            by = 136 + r * 78
            tiny_pots.append(
                f'<circle cx="{bx}" cy="{by}" r="28" fill="none" stroke="{pal["muted"]}" stroke-width="2" opacity="0.5"/>'
                f'<circle cx="{bx}" cy="{by}" r="20" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.4"/>'
                f'<circle cx="{bx - 5}" cy="{by - 6}" r="3" fill="{pal["muted"]}" opacity="0.55"/>'
                f'<circle cx="{bx + 6}" cy="{by + 4}" r="2.2" fill="{pal["muted"]}" opacity="0.45"/>'
            )
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Crowded 9-burner stovetop -->
      <rect x="48" y="82" width="280" height="264" rx="18" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2.6"/>
      {"".join(tiny_pots)}
      <!-- Frantic swirling ladle path -->
      <path d="M 104 136 Q 188 110 272 136 Q 214 202 104 214 Q 204 260 272 292"
            fill="none" stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.55"/>
      <!-- Tiny ladle handle -->
      <line x1="258" y1="278" x2="318" y2="232" stroke="{pal["cream"]}" stroke-width="4.5" stroke-linecap="round" opacity="0.72"/>
      <!-- RIGHT: Focused 2-pot stovetop + finished glowing plate -->
      <rect x="442" y="82" width="308" height="264" rx="18" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="2.8"/>
      <!-- Active glowing pot 1 -->
      {halo(534, 176, 72, pal["accent"], 0.48, 0.16)}
      <circle cx="534" cy="176" r="52" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <rect x="466" y="168" width="18" height="16" rx="5" fill="{pal["cream"]}"/>
      <rect x="584" y="168" width="18" height="16" rx="5" fill="{pal["cream"]}"/>
      <circle cx="520" cy="164" r="7" fill="{pal["cream"]}" opacity="0.75"/>
      <circle cx="548" cy="184" r="9" fill="{pal["cream"]}" opacity="0.65"/>
      <circle cx="538" cy="158" r="5" fill="{pal["cream"]}" opacity="0.82"/>
      <!-- Active glowing pot 2 -->
      {halo(662, 260, 62, pal["accent"], 0.44, 0.14)}
      <circle cx="662" cy="260" r="44" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <rect x="602" y="254" width="16" height="12" rx="4" fill="{pal["accent"]}"/>
      <rect x="706" y="254" width="16" height="12" rx="4" fill="{pal["accent"]}"/>
      <circle cx="654" cy="248" r="6" fill="{pal["accent"]}" opacity="0.7"/>
      <circle cx="672" cy="268" r="8" fill="{pal["accent"]}" opacity="0.6"/>
      <!-- Finished calm plate with checkmark in top-right burner -->
      <circle cx="666" cy="152" r="34" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.4" opacity="0.78"/>
      {checkmark(666, 152, 20, pal["accent"], pal["cream"])}
      <!-- Subtle warm corner glow -->
      {star4(520, 276, 14, pal["cream"])}
    ''')


def _s074_05(pal: dict) -> str:
    """Il valore della pazienza: museum viewer observing one painting for hours."""
    return wrap_svg(f'''
      {floor_band(pal, 356)}
      <!-- Overhead museum spotlight cone -->
      <rect x="366" y="34" width="68" height="12" rx="4" fill="{pal["cream"]}"/>
      <polygon points="376,46 424,46 614,356 186,356" fill="{pal["cream"]}" opacity="0.08"/>
      <!-- Sweeping calm time arc overhead -->
      <path d="M 164 196 A 236 164 0 0 1 636 196" fill="none" stroke="{pal["accent"]}" stroke-width="2.2" stroke-dasharray="6 9" opacity="0.38"/>
      <circle cx="238" cy="96" r="5" fill="{pal["cream"]}" opacity="0.5"/>
      <circle cx="400" cy="64" r="7" fill="{pal["accent"]}"/>
      <circle cx="562" cy="96" r="5" fill="{pal["cream"]}" opacity="0.5"/>
      <!-- Grand framed painting -->
      <rect x="244" y="88" width="312" height="186" rx="8" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="8"/>
      <rect x="256" y="100" width="288" height="162" rx="3" fill="{pal["bg_dark"]}"/>
      <!-- Abstract sunlit painting revealing hidden golden geometry -->
      {halo(422, 168, 72, pal["accent"], 0.45, 0.22)}
      <circle cx="422" cy="168" r="36" fill="{pal["accent"]}"/>
      <path d="M 256 226 Q 324 170 398 206 T 544 196 L 544 262 L 256 262 Z" fill="{pal["soft"]}"/>
      <path d="M 256 244 Q 340 212 430 238 T 544 228 L 544 262 L 256 262 Z" fill="{pal["cream"]}" opacity="0.78"/>
      <!-- Subtle radiating discovery sparks emerging from canvas -->
      {star4(328, 134, 10, pal["cream"])}
      {star4(498, 138, 12, pal["accent"])}
      {star4(356, 198, 7, pal["accent"])}
      <!-- Gallery bench & calm observer silhouette -->
      <rect x="292" y="324" width="216" height="14" rx="5" fill="{pal["cream"]}"/>
      <rect x="316" y="338" width="14" height="24" fill="{pal["shadow"]}"/>
      <rect x="470" y="338" width="14" height="24" fill="{pal["shadow"]}"/>
      <!-- Seated viewer silhouette seen from back -->
      <circle cx="400" cy="244" r="20" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="2.6"/>
      <path d="M 366 324 L 366 290 A 34 34 0 0 1 434 290 L 434 324 Z" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="2.6"/>
      <!-- Phone placed face-down off to the side of bench -->
      <rect x="466" y="315" width="28" height="8" rx="3" fill="{pal["muted"]}" opacity="0.65"/>
      <line x1="468" y1="312" x2="492" y2="312" stroke="{pal["accent"]}" stroke-width="1.6" stroke-dasharray="3 4" opacity="0.6"/>
    ''')


def _s074_06(pal: dict) -> str:
    """Il tempo condiviso: empty solitary calendar vs warm dinner table glow."""
    blank_grid = []
    for r in range(3):
        for c in range(4):
            blank_grid.append(
                f'<rect x="{94 + c * 46}" y="{104 + r * 36}" width="36" height="26" rx="4" '
                f'fill="none" stroke="{pal["muted"]}" stroke-width="1.8" opacity="0.5"/>'
            )
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Empty solitary calendar & lonely figure -->
      <rect x="80" y="88" width="206" height="142" rx="12" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.4" opacity="0.72"/>
      {"".join(blank_grid)}
      {figure(184, 248, pal["muted"], 0.72, 0.78)}
      <!-- RIGHT: Warm shared pendant dinner table -->
      <line x1="604" y1="26" x2="604" y2="96" stroke="{pal["cream"]}" stroke-width="2.6"/>
      <path d="M 558 118 Q 604 78 650 118 Z" fill="{pal["accent"]}"/>
      <polygon points="562,118 646,118 756,368 452,368" fill="{pal["accent"]}" opacity="0.11"/>
      {halo(604, 224, 134, pal["accent"], 0.34, 0.14)}
      <!-- Interwoven connection arcs uniting friends -->
      <path d="M 498 186 Q 604 114 710 186" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" stroke-dasharray="5 6" opacity="0.62"/>
      <path d="M 548 166 Q 604 134 660 166" fill="none" stroke="{pal["accent"]}" stroke-width="2.4" opacity="0.72"/>
      <!-- Shared figures gathered around table -->
      {figure(494, 196, pal["cream"], 0.76)}
      {figure(604, 174, pal["accent"], 0.80)}
      {figure(714, 196, pal["cream"], 0.76)}
      <!-- Dinner table top & warm plates/glow -->
      <rect x="456" y="276" width="296" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="494" y="292" width="14" height="76" fill="{pal["shadow"]}"/>
      <rect x="700" y="292" width="14" height="76" fill="{pal["shadow"]}"/>
      <!-- Glowing plates & candle centerpiece -->
      <ellipse cx="526" cy="272" rx="22" ry="5" fill="{pal["accent_soft"]}"/>
      <ellipse cx="682" cy="272" rx="22" ry="5" fill="{pal["accent_soft"]}"/>
      <rect x="598" y="254" width="12" height="22" rx="3" fill="{pal["cream"]}"/>
      <circle cx="604" cy="244" r="9" fill="{pal["accent"]}"/>
      {star4(604, 244, 13, pal["cream"])}
    ''')


def _s074_07(pal: dict) -> str:
    """Pagati per primo con il tempo: locked golden first block ahead of incoming requests."""
    requests = []
    for i in range(4):
        bx = 398 + i * 82
        requests.append(
            f'<rect x="{bx}" y="176" width="66" height="92" rx="10" '
            f'fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.2" opacity="{0.9 - i * 0.16:.2f}"/>'
            f'<line x1="{bx + 14}" y1="208" x2="{bx + 52}" y2="208" stroke="{pal["muted"]}" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="{bx + 14}" y1="228" x2="{bx + 42}" y2="228" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round" opacity="0.65"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle timeline track rail spanning the week -->
      <rect x="64" y="156" width="672" height="132" rx="20" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.88"/>
      <!-- Glowing FIRST block protected by shield -->
      {halo(206, 222, 118, pal["accent"], 0.45, 0.18)}
      <rect x="82" y="170" width="248" height="104" rx="14" fill="{pal["accent"]}"/>
      <!-- Minimalist clock/sun emblem inside reserved block -->
      <circle cx="150" cy="222" r="28" fill="{pal["cream"]}"/>
      <polyline points="150,204 150,222 164,228" fill="none" stroke="{pal["bg_dark"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Clean padlock / protected shield glyph -->
      <path d="M 244 202 V 192 A 16 16 0 0 1 276 192 V 202" fill="none" stroke="{pal["cream"]}" stroke-width="5.5" stroke-linecap="round"/>
      <rect x="234" y="202" width="52" height="40" rx="8" fill="{pal["cream"]}"/>
      <circle cx="260" cy="220" r="6" fill="{pal["accent"]}"/>
      <rect x="257" y="224" width="6" height="9" rx="2" fill="{pal["accent"]}"/>
      <!-- Vertical golden barrier separating protected time from requests -->
      <line x1="358" y1="112" x2="358" y2="332" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      {star4(358, 108, 14, pal["accent"])}
      <!-- Remaining muted request blocks neatly queuing afterward -->
      {"".join(requests)}
      <!-- Gentle arrow showing requests wait behind the priority block -->
      <path d="M 684 128 L 414 128" fill="none" stroke="{pal["muted"]}" stroke-width="2.4" stroke-dasharray="6 6"/>
      <polygon points="400,128 422,118 422,138" fill="{pal["muted"]}"/>
      <!-- Golden crown/spark marking first priority -->
      {checkmark(206, 114, 22, pal["accent"], pal["cream"])}
    ''')


def _s074_08(pal: dict) -> str:
    """Coltiva un hobby senza scopo: watercolor oasis shielded from metrics & price tags."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Outer dashed boundary keeping hustle outside -->
      <circle cx="400" cy="212" r="168" fill="none" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="7 9" opacity="0.34"/>
      {halo(400, 212, 134, pal["accent"], 0.34, 0.14)}
      <!-- Wooden easel legs -->
      <line x1="336" y1="268" x2="296" y2="372" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="464" y1="268" x2="504" y2="372" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <line x1="400" y1="108" x2="400" y2="372" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Open watercolor canvas bursting with organic joy -->
      <rect x="292" y="108" width="216" height="172" rx="10" fill="{pal["cream"]}" stroke="{pal["bg_dark"]}" stroke-width="3"/>
      <circle cx="358" cy="176" r="44" fill="{pal["accent"]}" opacity="0.72"/>
      <circle cx="432" cy="198" r="52" fill="{pal["accent_soft"]}" opacity="0.75"/>
      <circle cx="394" cy="158" r="28" fill="{pal["soft"]}" opacity="0.6"/>
      <path d="M 326 238 Q 378 192 434 226 T 484 196" fill="none" stroke="{pal["bg_dark"]}" stroke-width="5" stroke-linecap="round" opacity="0.4"/>
      <!-- Paintbrush & jar beside easel -->
      {jar(518, 286, 44, 82, pal["cream"], pal["bg_dark"], False)}
      <line x1="534" y1="322" x2="564" y2="218" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 564 218 Q 572 196 584 194 Q 580 212 568 224 Z" fill="{pal["cream"]}"/>
      <!-- Outside boundary: dim monetization icons gently pushed away -->
      <!-- Price tag left-top -->
      <g transform="translate(128, 128) rotate(-18)" opacity="0.45">
        <polygon points="-32,-18 16,-18 38,0 16,18 -32,18" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <circle cx="-18" cy="0" r="5" fill="{pal["muted"]}"/>
        <line x1="-42" y1="-32" x2="42" y2="32" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Upward metric chart left-bottom -->
      <g transform="translate(124, 286)" opacity="0.42">
        <rect x="-32" y="-26" width="64" height="52" rx="8" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="-18,12 -4,0 6,6 20,-12" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="-40" y1="-34" x2="40" y2="34" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Shopping bag right-top -->
      <g transform="translate(674, 134)" opacity="0.42">
        <rect x="-24" y="-12" width="48" height="46" rx="6" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M -12 -12 V -22 A 12 12 0 0 1 12 -22 V -12" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-34" y1="-28" x2="34" y2="36" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      {star4(284, 96, 11, pal["accent"])}
      {star4(548, 128, 10, pal["cream"])}
    ''')


def _s074_09(pal: dict) -> str:
    """La terapia della piccola irrilevanza: vast starry cosmos over serene tiny hill figure."""
    stars = [
        (108, 92, 9), (192, 64, 6), (294, 118, 10), (412, 66, 13),
        (542, 82, 8), (648, 104, 12), (718, 168, 7), (146, 198, 6),
        (676, 232, 9), (264, 212, 5), (496, 196, 6), (348, 168, 7),
    ]
    star_svg = "".join(
        star4(x, y, r, pal["accent"] if i % 3 == 0 else pal["cream"])
        for i, (x, y, r) in enumerate(stars)
    )
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="2.2" fill="{pal["cream"]}" opacity="0.45"/>'
        for x, y in [(78, 144), (242, 94), (366, 86), (464, 134), (602, 152), (732, 96), (174, 148), (568, 224), (318, 252)]
    )
    return wrap_svg(f'''
      <!-- Vast peaceful cosmic swirl rings -->
      <ellipse cx="400" cy="176" rx="318" ry="128" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" opacity="0.14" transform="rotate(-8 400 176)"/>
      <ellipse cx="400" cy="176" rx="236" ry="92" fill="none" stroke="{pal["accent"]}" stroke-width="1.4" stroke-dasharray="6 10" opacity="0.28" transform="rotate(-8 400 176)"/>
      {halo(526, 148, 92, pal["accent"], 0.28, 0.12)}
      <!-- Radiant crescent moon -->
      <path d="M 526 98 A 48 48 0 1 0 568 172 A 38 38 0 1 1 526 98 Z" fill="{pal["cream"]}"/>
      <!-- Dotted constellation line -->
      <polyline points="108,92 192,64 294,118 412,66" fill="none" stroke="{pal["cream"]}" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.34"/>
      {star_svg}
      {dots}
      <!-- Soft distant horizon hill -->
      <path d="M 0 368 Q 200 326 400 348 T 800 332 L 800 450 L 0 450 Z" fill="{pal["shadow"]}" opacity="0.72"/>
      <!-- Foreground serene hill crest -->
      <path d="M 0 404 Q 240 318 400 330 Q 590 344 800 412 L 800 450 L 0 450 Z" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="1.6" stroke-opacity="0.25"/>
      <!-- Tiny calm figure gazing upward with relaxed shoulders -->
      {halo(398, 296, 46, pal["accent"], 0.35, 0.14)}
      {figure(398, 286, pal["cream"], 0.34)}
    ''')


# ---------------------------------------------------------------------------
# Book 60 — L'uomo più ricco di Babilonia (George S. Clason) — 7 scenes
# ---------------------------------------------------------------------------

def _s060_01(pal: dict) -> str:
    """Paga prima te stesso: 1st golden coin of 10 kept first in personal jar."""
    rest_coins = []
    for i in range(9):
        col = i % 3
        row = i // 3
        cx = 508 + col * 42
        cy = 186 + row * 40
        rest_coins.append(
            f'<circle cx="{cx}" cy="{cy}" r="16" fill="{pal["cream"]}" stroke="{pal["bg_dark"]}" stroke-width="2.2" opacity="0.86"/>'
            f'<circle cx="{cx}" cy="{cy}" r="9" fill="none" stroke="{pal["shadow"]}" stroke-width="1.6" opacity="0.5"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      <!-- Subtle Babylonian stepped arch backdrop -->
      <path d="M 120 370 V 146 A 280 112 0 0 1 680 146 V 370" fill="none" stroke="{pal["cream"]}" stroke-width="1.4" opacity="0.14"/>
      <!-- Left: Personal treasured jar receiving coin #1 FIRST -->
      {halo(222, 238, 120, pal["accent"], 0.42, 0.16)}
      {jar(156, 178, 132, 188, pal["accent"], pal["shadow"], True)}
      <!-- Stacked golden coins accumulating safely inside -->
      <ellipse cx="222" cy="340" rx="44" ry="12" fill="{pal["accent"]}"/>
      <ellipse cx="222" cy="322" rx="44" ry="12" fill="{pal["accent_soft"]}"/>
      <ellipse cx="222" cy="304" rx="44" ry="12" fill="{pal["accent"]}"/>
      <!-- The 1-of-10 glowing hero coin dropping straight into personal jar -->
      <path d="M 392 108 Q 278 66 226 144" fill="none" stroke="{pal["accent"]}" stroke-width="3.6" stroke-dasharray="6 7"/>
      <polygon points="222,154 218,130 240,138" fill="{pal["accent"]}"/>
      <circle cx="298" cy="96" r="28" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3.5"/>
      <circle cx="298" cy="96" r="16" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.78"/>
      {star4(298, 96, 10, pal["cream"])}
      <!-- Right: Remaining 9 coins flowing out to merchants -->
      <path d="M 412 126 Q 488 122 528 158" fill="none" stroke="{pal["muted"]}" stroke-width="2.6" stroke-dasharray="5 6"/>
      {"".join(rest_coins)}
      <!-- Small merchant icons along bottom right (bread loaf, cloth roll, amphora) -->
      <path d="M 476 356 Q 476 330 508 330 Q 540 330 540 356 Z" fill="{pal["muted"]}" opacity="0.72"/>
      <rect x="556" y="330" width="44" height="26" rx="10" fill="{pal["soft"]}" opacity="0.72"/>
      <ellipse cx="638" cy="344" rx="16" ry="20" fill="{pal["muted"]}" opacity="0.72"/>
      <rect x="630" y="318" width="16" height="8" rx="2" fill="{pal["soft"]}" opacity="0.78"/>
      <!-- Top origin coin purse -->
      <circle cx="400" cy="112" r="22" fill="{pal["cream"]}"/>
      <polygon points="386,92 414,92 406,76 394,76" fill="{pal["cream"]}"/>
      {checkmark(222, 232, 22, pal["accent"], pal["cream"])}
    ''')


def _s060_02(pal: dict) -> str:
    """Controlla le spese: clear glowing boundary line separating needs from desire overflow."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Tall carved Babylonian arched vessel / budget basin -->
      <rect x="214" y="130" width="372" height="238" rx="22" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3.2"/>
      <!-- Lower solid area: essential needs -->
      <rect x="226" y="246" width="348" height="110" rx="12" fill="{pal["accent_soft"]}" opacity="0.34"/>
      <!-- Need block 1: shelter arch -->
      <g transform="translate(292, 306)">
        <polygon points="-34,-10 0,-36 34,-10" fill="{pal["cream"]}"/>
        <rect x="-26" y="-10" width="52" height="44" rx="3" fill="{pal["cream"]}"/>
        <path d="M -9 34 V 14 A 9 9 0 0 1 9 14 V 34 Z" fill="{pal["bg_dark"]}"/>
      </g>
      <!-- Need block 2: grain / food bowl -->
      <g transform="translate(400, 310)">
        <path d="M -32 0 A 32 28 0 0 0 32 0 Z" fill="{pal["cream"]}"/>
        <circle cx="-12" cy="-6" r="10" fill="{pal["accent"]}"/>
        <circle cx="10" cy="-10" r="11" fill="{pal["accent"]}"/>
        <circle cx="2" cy="-2" r="9" fill="{pal["cream"]}"/>
      </g>
      <!-- Need block 3: water amphora -->
      <g transform="translate(508, 306)">
        <ellipse cx="0" cy="10" rx="20" ry="26" fill="{pal["cream"]}"/>
        <rect x="-9" y="-26" width="18" height="14" rx="3" fill="{pal["cream"]}"/>
      </g>
      <!-- Crisp luminous golden boundary line -->
      {halo(400, 232, 68, pal["accent"], 0.28, 0.08)}
      <line x1="120" y1="232" x2="680" y2="232" stroke="{pal["accent"]}" stroke-width="5.5" stroke-linecap="round"/>
      <polygon points="128,232 108,220 108,244" fill="{pal["accent"]}"/>
      <polygon points="672,232 692,220 692,244" fill="{pal["accent"]}"/>
      <!-- Above line: fading optional desire trinkets -->
      <g opacity="0.54">
        <!-- Diamond jewel -->
        <polygon points="292,148 318,148 332,168 305,204 278,168" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="278" y1="168" x2="332" y2="168" stroke="{pal["muted"]}" stroke-width="2.2"/>
        <!-- Ornate goblet -->
        <path d="M 380 144 H 420 L 414 178 Q 400 192 386 178 Z" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="400" y1="186" x2="400" y2="206" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="382" y1="206" x2="418" y2="206" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Extra floating crown/trinket -->
        <polygon points="480,196 484,158 500,174 510,152 520,174 536,158 540,196" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
      </g>
      <!-- Overflowing dashed arc pushed gently back -->
      <path d="M 284 114 Q 400 54 516 114" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="5 7" opacity="0.36"/>
      {star4(400, 74, 11, pal["accent"])}
    ''')


def _s060_03(pal: dict) -> str:
    """Fai lavorare i soldi: stagnant chest vs multiplying branching stream of working coins."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 252, True)}
      <!-- LEFT: Stagnant locked chest with idle dust -->
      <g transform="translate(66, 232)" opacity="0.65">
        <rect x="0" y="34" width="128" height="86" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <path d="M 0 38 A 64 36 0 0 1 128 38" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="52" y="54" width="24" height="30" rx="5" fill="{pal["muted"]}"/>
        <circle cx="64" cy="67" r="4" fill="{pal["bg_dark"]}"/>
        <line x1="16" y1="-8" x2="112" y2="-8" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 7"/>
      </g>
      <!-- RIGHT: Branching tree/network of tirelessly multiplying golden coins -->
      {halo(526, 206, 168, pal["accent"], 0.28, 0.11)}
      <!-- Curved flowing branch paths -->
      <path d="M 332 340 Q 382 276 426 244 T 536 168 T 658 98" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
      <path d="M 426 244 Q 492 256 566 242 T 694 218" fill="none" stroke="{pal["cream"]}" stroke-width="3" stroke-linecap="round" opacity="0.82"/>
      <path d="M 480 206 Q 486 146 440 108" fill="none" stroke="{pal["accent_soft"]}" stroke-width="2.8" stroke-linecap="round"/>
      <path d="M 566 242 Q 618 286 678 296" fill="none" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round" opacity="0.85"/>
      <!-- Origin large coin node -->
      <circle cx="332" cy="340" r="28" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Tier 2 coin workers -->
      <circle cx="426" cy="244" r="22" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="536" cy="168" r="20" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <circle cx="566" cy="242" r="18" fill="{pal["cream"]}"/>
      <!-- Tier 3 proliferating coin droplets -->
      <circle cx="440" cy="108" r="16" fill="{pal["accent_soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
      <circle cx="658" cy="98" r="24" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="694" cy="218" r="16" fill="{pal["accent"]}"/>
      <circle cx="678" cy="296" r="14" fill="{pal["cream"]}" opacity="0.9"/>
      <!-- Sparkles marking continuous yield -->
      {star4(658, 98, 10, pal["cream"])}
      {star4(584, 114, 12, pal["accent"])}
      {star4(494, 304, 10, pal["cream"])}
      <!-- Subtle gears symbolizing automated labor -->
      {gear(390, 326, 22, 16, 8, pal["accent_soft"], pal["bg_dark"], pal["accent"])}
    ''')


def _s060_04(pal: dict) -> str:
    """Proteggi il capitale: cracked fake brickmaker gem vs authentic shielded jewel column."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Fragile stacked bricks & cracked fake jewel -->
      <g transform="translate(88, 108)" opacity="0.78">
        <!-- Broken pouch/jar spilling -->
        <rect x="34" y="198" width="66" height="44" rx="5" fill="{pal["muted"]}" opacity="0.55"/>
        <rect x="110" y="216" width="66" height="44" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="68" y="152" width="66" height="44" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <!-- Cracked fake diamond -->
        <polygon points="104,42 152,42 174,78 128,136 82,78" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.2"/>
        <polyline points="128,44 118,74 136,92 124,132" fill="none" stroke="{pal["accent"]}" stroke-width="3.2"/>
        <!-- Warning X badge -->
        <circle cx="188" cy="48" r="18" fill="{pal["accent"]}" opacity="0.72"/>
        <line x1="181" y1="41" x2="195" y2="55" stroke="{pal["cream"]}" stroke-width="3.2" stroke-linecap="round"/>
        <line x1="195" y1="41" x2="181" y2="55" stroke="{pal["cream"]}" stroke-width="3.2" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Solid Babylonian column supporting shielded real gem & wise lens -->
      <g transform="translate(454, 0)">
        {halo(152, 168, 118, pal["accent"], 0.4, 0.16)}
        <!-- Stepped stone pedestal -->
        <rect x="62" y="340" width="180" height="32" rx="4" fill="{pal["cream"]}"/>
        <rect x="86" y="294" width="132" height="46" rx="4" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2"/>
        <!-- Protective shield behind real gem -->
        <path d="M 152 82 L 222 108 V 184 Q 222 248 152 278 Q 82 248 82 184 V 108 Z"
              fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="5"/>
        <!-- Authentic glowing gem facet -->
        <polygon points="152,118 190,152 174,218 130,218 114,152" fill="{pal["accent"]}"/>
        <polygon points="152,118 174,156 152,202 130,156" fill="{pal["cream"]}" opacity="0.65"/>
        <!-- Expert magnifying glass verifying value -->
        <circle cx="212" cy="198" r="32" fill="{pal["cream"]}" fill-opacity="0.16" stroke="{pal["cream"]}" stroke-width="5"/>
        <line x1="234" y1="222" x2="264" y2="256" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
        {checkmark(152, 317, 16, pal["accent"], pal["cream"])}
      </g>
    ''')


def _s060_05(pal: dict) -> str:
    """Assicura il futuro: sunny harvest granary shielding home through coming storm."""
    rain = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 16}" y2="{y + 34}" stroke="{pal["muted"]}" stroke-width="2.2" stroke-linecap="round" opacity="0.52"/>'
        for x, y in [(478, 128), (528, 148), (584, 122), (636, 152), (688, 134), (508, 206), (618, 212), (674, 224), (558, 256)]
    )
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- LEFT: Sunny abundant harvest feeding stone granary -->
      <circle cx="158" cy="108" r="56" fill="{pal["accent"]}" opacity="0.18"/>
      <circle cx="158" cy="108" r="34" fill="{pal["accent"]}"/>
      <!-- Wheat stalks bowing richly -->
      <g transform="translate(132, 372)">
        <path d="M 0 0 Q -12 -64 -26 -112" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <ellipse cx="-28" cy="-118" rx="7" ry="16" transform="rotate(-18 -28 -118)" fill="{pal["accent"]}"/>
        <path d="M 28 0 Q 24 -72 18 -126" fill="none" stroke="{pal["cream"]}" stroke-width="3.5" stroke-linecap="round"/>
        <ellipse cx="18" cy="-132" rx="7" ry="16" fill="{pal["cream"]}"/>
        <path d="M 56 0 Q 68 -58 76 -98" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-linecap="round"/>
        <ellipse cx="78" cy="-104" rx="7" ry="15" transform="rotate(14 78 -104)" fill="{pal["accent"]}"/>
      </g>
      <!-- Transfer arrow into central stone granary -->
      <path d="M 224 226 Q 274 202 316 218" fill="none" stroke="{pal["accent"]}" stroke-width="3.5" stroke-dasharray="6 6"/>
      <polygon points="326,222 304,206 302,228" fill="{pal["accent"]}"/>
      <!-- CENTER: Sturdy arched reserve granary tower -->
      {halo(400, 268, 128, pal["accent"], 0.3, 0.12)}
      <path d="M 326 372 V 206 A 74 68 0 0 1 474 206 V 372 Z" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="5"/>
      <!-- Stacked golden reserve strata inside granary -->
      <rect x="342" y="324" width="116" height="32" rx="6" fill="{pal["accent"]}"/>
      <rect x="342" y="284" width="116" height="32" rx="6" fill="{pal["accent_soft"]}"/>
      <rect x="342" y="244" width="116" height="32" rx="6" fill="{pal["accent"]}"/>
      <!-- Tiny glowing protected home door inside lower crest -->
      <path d="M 382 372 V 342 A 18 18 0 0 1 418 342 V 372 Z" fill="{pal["bg_dark"]}"/>
      <!-- RIGHT: Storm cloud, slanting rain, and unshielded drooping reed -->
      <path d="M 484 116 Q 484 82 522 82 Q 548 52 598 62 Q 642 48 676 80 Q 716 86 704 122 H 494 Z"
            fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.6"/>
      <polygon points="596,120 578,164 598,164 584,202 622,150 598,150" fill="{pal["accent"]}"/>
      {rain}
      <!-- Bent unshielded little tent/pavilion -->
      <polygon points="576,372 624,296 672,372" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.4" opacity="0.65" transform="skewX(-12) translate(68,0)"/>
    ''')


def _s060_06(pal: dict) -> str:
    """Aumenta la tua capacità di guadagnare: idle apprentice vs mastering artisan growing value."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 314, True)}
      <!-- LEFT: Uninterested apprentice watching hourglass -->
      <g opacity="0.72">
        {figure(124, 174, pal["muted"], 0.84)}
        <!-- Floating hourglass holding his gaze -->
        <g transform="translate(232, 168)">
          <line x1="-24" y1="-38" x2="24" y2="-38" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
          <line x1="-24" y1="38" x2="24" y2="38" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
          <polygon points="-20,-34 20,-34 4,0 -4,0" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
          <polygon points="-4,0 4,0 20,34 -20,34" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
          <polygon points="-14,34 14,34 0,14" fill="{pal["muted"]}"/>
        </g>
        <!-- Single small coin -->
        <circle cx="124" cy="340" r="14" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
      <!-- RIGHT: Master workshop arch, active apprentice perfecting craft, rising coins -->
      <path d="M 358 370 V 148 A 188 92 0 0 1 734 148 V 370" fill="none" stroke="{pal["cream"]}" stroke-width="1.6" opacity="0.18"/>
      {halo(562, 186, 126, pal["accent"], 0.34, 0.14)}
      <!-- Workbench -->
      <rect x="378" y="274" width="326" height="16" rx="5" fill="{pal["cream"]}"/>
      <rect x="404" y="290" width="14" height="80" fill="{pal["shadow"]}"/>
      <rect x="664" y="290" width="14" height="80" fill="{pal["shadow"]}"/>
      <!-- Artisan figure leaning toward craft -->
      {figure(434, 152, pal["cream"], 0.88)}
      <!-- Perfected glowing amphorae stepping upward in skill -->
      <g transform="translate(524, 274)">
        <ellipse cx="0" cy="-24" rx="16" ry="22" fill="{pal["soft"]}"/>
        <rect x="-7" y="-52" width="14" height="10" rx="2" fill="{pal["soft"]}"/>
      </g>
      <g transform="translate(578, 274)">
        <ellipse cx="0" cy="-32" rx="20" ry="30" fill="{pal["cream"]}"/>
        <rect x="-9" y="-70" width="18" height="12" rx="3" fill="{pal["cream"]}"/>
      </g>
      <g transform="translate(642, 274)">
        <ellipse cx="0" cy="-42" rx="24" ry="40" fill="{pal["accent"]}"/>
        <rect x="-11" y="-92" width="22" height="14" rx="4" fill="{pal["cream"]}"/>
        {star4(0, -44, 10, pal["cream"])}
      </g>
      <!-- Rising column of earned coins soaring upward -->
      <path d="M 526 178 Q 584 128 656 100" fill="none" stroke="{pal["accent"]}" stroke-width="3.6" stroke-linecap="round"/>
      <polygon points="670,95 646,88 654,114" fill="{pal["accent"]}"/>
      <circle cx="546" cy="144" r="12" fill="{pal["cream"]}"/>
      <circle cx="590" cy="118" r="15" fill="{pal["accent"]}"/>
      <circle cx="642" cy="88" r="18" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.6"/>
    ''')


def _s060_07(pal: dict) -> str:
    """Rendi la tua casa un porto sicuro: oversized crushing tower vs right-sized warm courtyard home."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 360, True)}
      <!-- LEFT: Tiny figure burdened by oversized towering palace stone -->
      <g opacity="0.78">
        <polygon points="104,76 266,76 266,246 104,246" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.2"/>
        <rect x="132" y="106" width="26" height="36" fill="{pal["bg_dark"]}"/>
        <rect x="172" y="106" width="26" height="36" fill="{pal["bg_dark"]}"/>
        <rect x="212" y="106" width="26" height="36" fill="{pal["bg_dark"]}"/>
        <rect x="132" y="164" width="106" height="22" fill="{pal["muted"]}" opacity="0.4"/>
        <!-- Heavy downward pressure arrows -->
        <line x1="185" y1="246" x2="185" y2="274" stroke="{pal["accent"]}" stroke-width="4" opacity="0.7"/>
        <polygon points="185,284 173,266 197,266" fill="{pal["accent"]}" opacity="0.7"/>
        <!-- Small crouched figure beneath -->
        {figure(185, 290, pal["muted"], 0.48)}
      </g>
      <!-- RIGHT: Warm right-sized Babylonian flat-roof sanctuary home -->
      {halo(576, 224, 152, pal["accent"], 0.36, 0.14)}
      <!-- Minimalist palm tree beside home -->
      <path d="M 456 372 Q 446 286 468 206" fill="none" stroke="{pal["soft"]}" stroke-width="9" stroke-linecap="round"/>
      <path d="M 468 206 Q 426 184 404 214" fill="none" stroke="{pal["accent_soft"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 468 206 Q 444 164 494 162" fill="none" stroke="{pal["accent_soft"]}" stroke-width="7" stroke-linecap="round"/>
      <path d="M 468 206 Q 512 184 522 220" fill="none" stroke="{pal["accent_soft"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Stepped flat-roof sunlit home -->
      <rect x="492" y="216" width="194" height="156" rx="8" fill="{pal["cream"]}"/>
      <rect x="478" y="204" width="222" height="18" rx="4" fill="{pal["accent"]}"/>
      <rect x="524" y="168" width="130" height="36" rx="6" fill="{pal["soft"]}"/>
      <!-- Glowing warm arched doorway -->
      <path d="M 558 372 V 300 A 31 31 0 0 1 620 300 V 372 Z" fill="{pal["bg_dark"]}"/>
      <path d="M 566 372 V 304 A 23 23 0 0 1 612 304 V 372 Z" fill="{pal["accent"]}"/>
      <!-- Soft terrace windows -->
      <rect x="518" y="246" width="32" height="28" rx="4" fill="{pal["bg_dark"]}" opacity="0.82"/>
      <rect x="628" y="246" width="32" height="28" rx="4" fill="{pal["bg_dark"]}" opacity="0.82"/>
      <!-- Calm checkmark badge above rooftop -->
      {checkmark(589, 128, 22, pal["accent"], pal["cream"])}
    ''')


# ---------------------------------------------------------------------------
# Book 55 — I Will Teach You to Be Rich (Ramit Sethi) — 10 scenes
# ---------------------------------------------------------------------------

def _s055_01(pal: dict) -> str:
    """Spendi tanto su ciò che ami: unused gym leaks vs radiant travel & joy priorities."""
    return wrap_svg(f'''
      {floor_band(pal, 370)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Unused gym card leaking steady coins + guilt -->
      <g transform="translate(88, 126)" opacity="0.72">
        <!-- Barbell / unused dumbbell -->
        <rect x="18" y="54" width="188" height="14" rx="5" fill="{pal["muted"]}"/>
        <rect x="34" y="26" width="22" height="70" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="168" y="26" width="22" height="70" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <!-- Diagonal dust slash -->
        <line x1="18" y1="12" x2="206" y2="112" stroke="{pal["muted"]}" stroke-width="3" opacity="0.6"/>
        <!-- Steady coin leaks dripping down -->
        <circle cx="112" cy="146" r="10" fill="{pal["muted"]}"/>
        <circle cx="112" cy="184" r="10" fill="{pal["muted"]}" opacity="0.72"/>
        <circle cx="112" cy="222" r="10" fill="{pal["muted"]}" opacity="0.45"/>
        <!-- Dim small cupcake crossed out -->
        <circle cx="232" cy="184" r="24" fill="none" stroke="{pal["muted"]}" stroke-width="2.4" stroke-dasharray="4 5"/>
      </g>
      <!-- RIGHT: Simple compact car + joyful huge glowing airplane/globe -->
      <g transform="translate(462, 0)">
        {halo(144, 152, 118, pal["accent"], 0.42, 0.16)}
        <!-- Radiant travel globe -->
        <circle cx="144" cy="152" r="68" fill="{pal["accent"]}"/>
        <ellipse cx="144" cy="152" rx="30" ry="68" fill="none" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.7"/>
        <line x1="76" y1="152" x2="212" y2="152" stroke="{pal["cream"]}" stroke-width="2.5" opacity="0.7"/>
        <path d="M 90 116 Q 144 134 198 116" fill="none" stroke="{pal["cream"]}" stroke-width="2.2" opacity="0.7"/>
        <!-- Soaring sleek airplane curving around globe -->
        <g transform="translate(216, 108) rotate(-28)">
          <polygon points="-24,-4 26,0 -24,4 -16,0" fill="{pal["cream"]}"/>
          <polygon points="-4,-20 12,0 -4,20 -8,0" fill="{pal["cream"]}"/>
        </g>
        <!-- Modest clean car silhouette below -->
        <g transform="translate(26, 294)">
          <path d="M 10 46 H 126 L 118 22 H 92 L 76 4 H 34 L 18 22 Z" fill="{pal["cream"]}" opacity="0.88"/>
          <circle cx="34" cy="48" r="13" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
          <circle cx="102" cy="48" r="13" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        </g>
        <!-- Warm celebratory dinner plate -->
        <circle cx="218" cy="322" r="36" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="4"/>
        <circle cx="218" cy="322" r="22" fill="{pal["cream"]}"/>
        {star4(42, 92, 12, pal["cream"])}
      </g>
    ''')


def _s055_02(pal: dict) -> str:
    """Contano le grandi voci: tiny coffee cup dwarfed by monumental rent/auto pillars."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Balance beam fulcrum far below -->
      <polygon points="400,322 368,376 432,376" fill="{pal["cream"]}"/>
      <!-- Tilted dramatic balance bar -->
      <g transform="rotate(9 400 322)">
        <rect x="96" y="310" width="608" height="16" rx="6" fill="{pal["cream"]}"/>
        <!-- LEFT elevated pan: tiny coffee cup -->
        <g transform="translate(178, 252)">
          <rect x="-18" y="0" width="36" height="44" rx="5" fill="{pal["muted"]}" opacity="0.85"/>
          <rect x="-22" y="-8" width="44" height="10" rx="3" fill="{pal["soft"]}"/>
          <circle cx="0" cy="-26" r="14" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 4"/>
        </g>
        <!-- RIGHT weighted pan: monumental rent block + car block -->
        <g transform="translate(596, 310)">
          {halo(0, -148, 126, pal["accent"], 0.34, 0.14)}
          <!-- Towering housing/rent monolith -->
          <rect x="-92" y="-228" width="116" height="228" rx="10" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3.2"/>
          <!-- Sliced savings chunk lighting up inside monolith -->
          <rect x="-80" y="-216" width="92" height="58" rx="6" fill="{pal["accent"]}"/>
          <rect x="-72" y="-140" width="28" height="28" rx="3" fill="{pal["soft"]}"/>
          <rect x="-32" y="-140" width="28" height="28" rx="3" fill="{pal["soft"]}"/>
          <rect x="-72" y="-96" width="28" height="28" rx="3" fill="{pal["soft"]}"/>
          <rect x="-32" y="-96" width="28" height="28" rx="3" fill="{pal["soft"]}"/>
          <!-- Secondary big auto pillar -->
          <rect x="38" y="-148" width="84" height="148" rx="10" fill="{pal["accent_soft"]}" stroke="{pal["accent"]}" stroke-width="3"/>
          <circle cx="80" cy="-86" r="22" fill="{pal["bg_dark"]}"/>
          <circle cx="80" cy="-86" r="10" fill="{pal["accent"]}"/>
        </g>
      </g>
      <!-- Tiny highlight indicator on big savings block -->
      {star4(548, 108, 14, pal["accent"])}
    ''')


def _s055_03(pal: dict) -> str:
    """Automatizza tutto: mechanical paycheck hub auto-routing via gears into jars."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Main routing pipes -->
      <path d="M 224 224 H 322 V 136 H 504" fill="none" stroke="{pal["accent"]}" stroke-width="10" stroke-linejoin="round"/>
      <path d="M 322 224 H 504" fill="none" stroke="{pal["cream"]}" stroke-width="10" stroke-linecap="round"/>
      <path d="M 322 224 V 304 H 504" fill="none" stroke="{pal["muted"]}" stroke-width="6" stroke-linejoin="round" opacity="0.65"/>
      <!-- Interlocking automation gears on hub -->
      {gear(322, 180, 38, 28, 10, pal["accent"], pal["bg_dark"], pal["cream"])}
      {gear(378, 232, 28, 20, 8, pal["cream"], pal["bg_dark"], pal["accent"])}
      <!-- Origin paycheck cylinder on left -->
      {halo(146, 224, 96, pal["accent"], 0.34, 0.14)}
      <rect x="78" y="160" width="136" height="128" rx="16" fill="{pal["cream"]}"/>
      <ellipse cx="146" cy="160" rx="68" ry="18" fill="{pal["accent"]}"/>
      <rect x="110" y="206" width="72" height="14" rx="5" fill="{pal["bg_dark"]}"/>
      <rect x="110" y="232" width="48" height="10" rx="5" fill="{pal["shadow"]}" opacity="0.5"/>
      <!-- Flowing coins pulsing along automated top & middle pipes -->
      <circle cx="436" cy="136" r="11" fill="{pal["accent"]}"/>
      <circle cx="474" cy="136" r="9" fill="{pal["cream"]}"/>
      <circle cx="452" cy="224" r="10" fill="{pal["cream"]}"/>
      <!-- Right destinations: Investment Jar (top), Savings Jar (mid), Bills Box (low) -->
      {jar(518, 92, 120, 92, pal["accent"], pal["shadow"], True)}
      <rect x="536" y="138" width="84" height="34" rx="8" fill="{pal["accent"]}"/>
      {checkmark(676, 136, 19, pal["accent"], pal["cream"])}
      {jar(518, 198, 120, 74, pal["cream"], pal["shadow"], False)}
      <rect x="536" y="236" width="84" height="24" rx="6" fill="{pal["cream"]}" opacity="0.72"/>
      <rect x="518" y="286" width="120" height="58" rx="12" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3"/>
      <line x1="544" y1="316" x2="612" y2="316" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Tiny resting check mark -->
      {star4(688, 224, 11, pal["cream"])}
    ''')


def _s055_04(pal: dict) -> str:
    """Un piano di spesa consapevole: 4 balanced clear spending buckets in 2×2 harmony."""
    return wrap_svg(f'''
      <!-- Background outer blueprint card -->
      <rect x="116" y="48" width="568" height="354" rx="22" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="2" opacity="0.88"/>
      <!-- Bucket 1 (top-left): Fixed Bills foundation pillar -->
      <g transform="translate(148, 78)">
        <rect x="0" y="0" width="236" height="136" rx="16" fill="{pal["shadow"]}" stroke="{pal["soft"]}" stroke-width="2.6"/>
        <rect x="34" y="46" width="32" height="58" rx="4" fill="{pal["cream"]}"/>
        <rect x="78" y="34" width="32" height="70" rx="4" fill="{pal["soft"]}"/>
        <rect x="122" y="54" width="32" height="50" rx="4" fill="{pal["cream"]}"/>
        <line x1="24" y1="104" x2="168" y2="104" stroke="{pal["cream"]}" stroke-width="3"/>
        {checkmark(202, 34, 15, pal["soft"], pal["bg_dark"])}
      </g>
      <!-- Bucket 2 (top-right): Future Investments rising curve -->
      <g transform="translate(416, 78)">
        <rect x="0" y="0" width="236" height="136" rx="16" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <polyline points="32,102 82,78 124,84 184,38" fill="none" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="184" cy="38" r="10" fill="{pal["accent"]}"/>
        <circle cx="32" cy="102" r="6" fill="{pal["cream"]}"/>
        <circle cx="82" cy="78" r="6" fill="{pal["cream"]}"/>
        <circle cx="124" cy="84" r="6" fill="{pal["cream"]}"/>
      </g>
      <!-- Bucket 3 (bottom-left): Savings Goals umbrella/shield -->
      <g transform="translate(148, 238)">
        <rect x="0" y="0" width="236" height="136" rx="16" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.6"/>
        <path d="M 118 32 A 54 44 0 0 1 172 76 H 64 A 54 44 0 0 1 118 32 Z" fill="{pal["cream"]}"/>
        <line x1="118" y1="76" x2="118" y2="108" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
        <path d="M 118 108 A 10 10 0 0 1 98 108" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      </g>
      <!-- Bucket 4 (bottom-right): Guilt-free radiant spending -->
      <g transform="translate(416, 238)">
        {halo(118, 68, 86, pal["accent"], 0.34, 0.14)}
        <rect x="0" y="0" width="236" height="136" rx="16" fill="{pal["accent"]}"/>
        <!-- Celebration star + ticket silhouette -->
        <rect x="52" y="42" width="132" height="52" rx="10" fill="{pal["cream"]}"/>
        <circle cx="52" cy="68" r="10" fill="{pal["accent"]}"/>
        <circle cx="184" cy="68" r="10" fill="{pal["accent"]}"/>
        {star4(118, 68, 17, pal["accent"])}
      </g>
    ''')


def _s055_05(pal: dict) -> str:
    """Inizia ora, anche con poco: procrastinator stalled vs small seed compounding early."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Subtle shared growth grid -->
      <line x1="92" y1="306" x2="718" y2="306" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 7" opacity="0.24"/>
      <line x1="92" y1="226" x2="718" y2="226" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 7" opacity="0.24"/>
      <line x1="92" y1="146" x2="718" y2="146" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 7" opacity="0.24"/>
      <!-- Starting-early curve (soaring high in glowing accent) -->
      {halo(646, 98, 92, pal["accent"], 0.38, 0.15)}
      <path d="M 118 370 Q 332 362 468 258 T 662 84" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Small early seed coin planted right at t=0 -->
      <circle cx="118" cy="364" r="14" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.5"/>
      <!-- Late procrastinator starting much further right, staying low -->
      <path d="M 412 370 Q 546 362 664 294" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-dasharray="8 7" stroke-linecap="round"/>
      <!-- Waiting figure next to drifting clock -->
      <g transform="translate(268, 250)" opacity="0.76">
        <circle cx="0" cy="0" r="32" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <polyline points="0,-16 0,0 14,8" fill="none" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="44" y1="118" x2="118" y2="118" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="4 5"/>
      </g>
      {figure(396, 260, pal["muted"], 0.56, 0.78)}
      <!-- Tall glowing milestone marker gap between early vs late -->
      <line x1="662" y1="98" x2="662" y2="282" stroke="{pal["cream"]}" stroke-width="2.2" stroke-dasharray="5 6" opacity="0.7"/>
      <circle cx="662" cy="84" r="18" fill="{pal["accent"]}"/>
      {star4(662, 84, 10, pal["cream"])}
      <circle cx="664" cy="294" r="11" fill="{pal["muted"]}"/>
    ''')


def _s055_06(pal: dict) -> str:
    """Negozia: calm phone call slicing tall fee tower down & returning freed coins."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Left: Tall intimidating fee stack being sliced cleanly -->
      <rect x="116" y="256" width="136" height="116" rx="8" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2.6"/>
      <!-- Upper excess slices lifted/sliced away -->
      <rect x="122" y="182" width="136" height="54" rx="8" fill="{pal["muted"]}" opacity="0.52" transform="translate(18,-10) rotate(5 190 209)"/>
      <rect x="128" y="114" width="136" height="50" rx="8" fill="{pal["muted"]}" opacity="0.34" transform="translate(34,-24) rotate(11 196 139)"/>
      <!-- Freed golden coins returning downward to caller -->
      <path d="M 278 168 Q 376 116 456 172" fill="none" stroke="{pal["accent"]}" stroke-width="3.6" stroke-dasharray="6 6"/>
      <circle cx="348" cy="144" r="13" fill="{pal["accent"]}"/>
      <circle cx="394" cy="142" r="11" fill="{pal["cream"]}"/>
      <circle cx="434" cy="156" r="10" fill="{pal["accent"]}"/>
      <!-- Center crisp radiating soundwave arcs from caller -->
      <path d="M 484 222 A 54 54 0 0 0 484 292" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 454 202 A 84 84 0 0 0 454 312" fill="none" stroke="{pal["cream"]}" stroke-width="2.8" stroke-linecap="round" opacity="0.72"/>
      <!-- Right: Minimalist handset & prepared data clipboard -->
      {halo(576, 232, 118, pal["accent"], 0.34, 0.14)}
      <!-- Sculptural classic handset -->
      <path d="M 520 144 C 504 160 502 224 534 268 C 566 312 618 326 638 310 L 620 278 L 592 288 C 574 282 550 250 546 226 L 560 198 Z"
            fill="{pal["cream"]}"/>
      <!-- Crisp data checklist card resting beside handset -->
      <rect x="614" y="138" width="92" height="118" rx="10" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <rect x="640" y="128" width="40" height="18" rx="5" fill="{pal["accent"]}"/>
      <line x1="634" y1="176" x2="686" y2="176" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="634" y1="202" x2="674" y2="202" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <line x1="634" y1="228" x2="680" y2="228" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
    ''')


def _s055_07(pal: dict) -> str:
    """La regola dell'85%: stalled analysis maze vs confident 85%-full ring surging ahead."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 356, True)}
      <!-- LEFT: Hesitation swirl of stacked tabs & magnifying glasses -->
      <g transform="translate(174, 212)" opacity="0.72">
        <circle cx="0" cy="0" r="106" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="6 8"/>
        <circle cx="0" cy="0" r="72" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="4 6"/>
        <rect x="-82" y="-58" width="76" height="46" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.2"/>
        <rect x="12" y="-42" width="74" height="46" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.2"/>
        <rect x="-52" y="22" width="84" height="48" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.2"/>
        <!-- Tiny magnifying glass stuck circling -->
        <circle cx="38" cy="44" r="22" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3.6" opacity="0.72"/>
        <line x1="54" y1="60" x2="74" y2="80" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round" opacity="0.72"/>
      </g>
      <!-- RIGHT: Bold ~85% filled progress ring portal opening onto ascending stairs -->
      {halo(562, 198, 138, pal["accent"], 0.34, 0.14)}
      <!-- Background full ring track -->
      <circle cx="562" cy="198" r="104" fill="none" stroke="{pal["muted"]}" stroke-width="18" opacity="0.28"/>
      <!-- 85% glowing completed arc (leaving a crisp honest ~15% gap) -->
      <path d="M 562 94 A 104 104 0 1 1 478 136" fill="none" stroke="{pal["accent"]}" stroke-width="18" stroke-linecap="round"/>
      <!-- Checkmark stamped cleanly inside the ring opening -->
      {checkmark(478, 136, 18, pal["cream"], pal["bg_dark"])}
      <!-- Ascending golden steps cutting right through the 85% portal -->
      <polygon points="484,264 524,264 524,234 568,234 568,200 612,200 612,164 648,164 648,264" fill="{pal["cream"]}" opacity="0.92"/>
      <polygon points="612,164 648,164 648,264 612,264" fill="{pal["accent"]}"/>
      {star4(628, 132, 14, pal["cream"])}
    ''')


def _s055_08(pal: dict) -> str:
    """Definisci la tua vita ricca: personal vision board lit warmly vs dimmed borrowed trophies."""
    return wrap_svg(f'''
      <!-- Hanging spotlight over personal blank-sheet board -->
      <polygon points="338,0 462,0 606,396 194,396" fill="{pal["accent"]}" opacity="0.09"/>
      <!-- Dim borrowed luxury icons pushed outside edges -->
      <g transform="translate(96, 152)" opacity="0.34">
        <path d="M -26 -24 H 26 L 18 14 Q 0 28 -18 14 Z" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="0" y1="22" x2="0" y2="42" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-22" y1="42" x2="22" y2="42" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-36" y1="-34" x2="36" y2="50" stroke="{pal["muted"]}" stroke-width="2.6"/>
      </g>
      <g transform="translate(706, 266)" opacity="0.34">
        <polygon points="0,-30 28,-8 18,26 -18,26 -28,-8" fill="none" stroke="{pal["muted"]}" stroke-width="3"/>
        <line x1="-36" y1="-34" x2="36" y2="34" stroke="{pal["muted"]}" stroke-width="2.6"/>
      </g>
      <!-- Center crisp cream drafting sheet -->
      <rect x="200" y="62" width="400" height="326" rx="16" fill="{pal["shadow"]}" opacity="0.58" transform="translate(8,10)"/>
      <rect x="192" y="54" width="416" height="332" rx="16" fill="{pal["cream"]}"/>
      <!-- Vignette 1: mountain / travel freedom -->
      <rect x="224" y="88" width="164" height="118" rx="10" fill="{pal["bg_dark"]}"/>
      <polygon points="244,186 286,122 326,186" fill="{pal["soft"]}"/>
      <polygon points="292,186 334,132 374,186" fill="{pal["accent"]}"/>
      <circle cx="352" cy="116" r="13" fill="{pal["cream"]}"/>
      <!-- Vignette 2: calm home arch -->
      <rect x="412" y="88" width="164" height="118" rx="10" fill="{pal["bg_dark"]}"/>
      <polygon points="444,142 494,104 544,142" fill="{pal["accent"]}"/>
      <rect x="456" y="142" width="76" height="46" rx="4" fill="{pal["cream"]}"/>
      <rect x="482" y="160" width="24" height="28" rx="3" fill="{pal["bg_dark"]}"/>
      <!-- Vignette 3: generous clock of free time -->
      <rect x="224" y="228" width="352" height="124" rx="10" fill="{pal["bg_dark"]}"/>
      <circle cx="306" cy="290" r="36" fill="none" stroke="{pal["accent"]}" stroke-width="6"/>
      <polyline points="306,270 306,290 322,298" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-linecap="round"/>
      <!-- Clean sketched heart/compass lines beside clock -->
      <path d="M 412 290 H 532" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 412 314 H 496" stroke="{pal["accent"]}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="536" cy="264" r="12" fill="{pal["accent"]}"/>
      <!-- Minimalist angled pencil adding final highlight -->
      <g transform="translate(572, 232) rotate(-32)">
        <polygon points="0,0 20,-9 20,9" fill="{pal["bg_dark"]}"/>
        <rect x="20" y="-9" width="84" height="18" fill="{pal["accent"]}"/>
      </g>
    ''')


def _s055_09(pal: dict) -> str:
    """Le banche devono lavorare per te: leaky old column vs radiant upward modern vault."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Dusty old bank column leaking tiny fees downward -->
      <g transform="translate(106, 118)" opacity="0.7">
        <polygon points="0,42 94,0 188,42" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="18" y="42" width="26" height="156" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="81" y="42" width="26" height="156" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="144" y="42" width="26" height="156" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.5"/>
        <rect x="0" y="198" width="188" height="22" rx="4" fill="{pal["muted"]}"/>
        <!-- Steady downward coin drips -->
        <circle cx="94" cy="236" r="8" fill="{pal["muted"]}"/>
        <circle cx="68" cy="252" r="6" fill="{pal["muted"]}" opacity="0.6"/>
        <circle cx="122" cy="250" r="6" fill="{pal["muted"]}" opacity="0.6"/>
      </g>
      <!-- RIGHT: Sleek modern luminous bank channeling growth straight upward -->
      <g transform="translate(468, 0)">
        {halo(132, 198, 134, pal["accent"], 0.36, 0.14)}
        <rect x="34" y="176" width="196" height="196" rx="18" fill="{pal["cream"]}"/>
        <!-- Clean vault dial -->
        <circle cx="132" cy="274" r="46" fill="{pal["bg_dark"]}"/>
        <circle cx="132" cy="274" r="30" fill="none" stroke="{pal["accent"]}" stroke-width="5"/>
        <line x1="132" y1="248" x2="132" y2="300" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="106" y1="274" x2="158" y2="274" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <!-- Upward shimmering interest sparks lifting out of roof -->
        <line x1="94" y1="158" x2="94" y2="92" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="94,76 80,100 108,100" fill="{pal["accent"]}"/>
        <line x1="132" y1="154" x2="132" y2="66" stroke="{pal["accent"]}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="132,48 116,74 148,74" fill="{pal["accent"]}"/>
        <line x1="170" y1="158" x2="170" y2="98" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <polygon points="170,82 156,106 184,106" fill="{pal["cream"]}"/>
        {star4(222, 118, 12, pal["accent"])}
      </g>
    ''')


def _s055_10(pal: dict) -> str:
    """Il debito si attacca con metodo: tangled dark drawer vs orderly stepping payoff bars."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 344, True)}
      <!-- LEFT: Closed drawer overflowing with tangled overdue envelopes -->
      <g transform="translate(68, 152)" opacity="0.78">
        <rect x="0" y="72" width="212" height="118" rx="10" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3"/>
        <rect x="76" y="122" width="60" height="14" rx="6" fill="{pal["muted"]}"/>
        <!-- Chaotic angled bills bursting up -->
        <rect x="18" y="20" width="74" height="48" rx="4" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2.4" transform="rotate(-18 55 44)"/>
        <rect x="86" y="12" width="76" height="50" rx="4" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="2.4" transform="rotate(14 124 37)"/>
        <rect x="128" y="26" width="68" height="46" rx="4" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="2.4" transform="rotate(-8 162 49)"/>
        <!-- Tangled anxiety squiggle -->
        <path d="M 46 -18 Q 74 -44 102 -12 T 164 -26" fill="none" stroke="{pal["accent"]}" stroke-width="3" opacity="0.72"/>
      </g>
      <!-- RIGHT: Crisp payoff plan sheet stepping neatly to zero -->
      <rect x="394" y="64" width="332" height="278" rx="16" fill="{pal["cream"]}"/>
      <!-- Shrinking payoff bars -->
      <rect x="428" y="102" width="244" height="28" rx="8" fill="{pal["bg_dark"]}"/>
      <rect x="428" y="148" width="192" height="28" rx="8" fill="{pal["bg_dark"]}" opacity="0.88"/>
      <rect x="428" y="194" width="136" height="28" rx="8" fill="{pal["accent_soft"]}"/>
      <rect x="428" y="240" width="76" height="28" rx="8" fill="{pal["accent"]}"/>
      <!-- Final zero line + glowing checkmark medal -->
      <line x1="428" y1="302" x2="672" y2="302" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 6"/>
      {halo(662, 294, 48, pal["accent"], 0.45, 0.18)}
      {checkmark(662, 294, 24, pal["accent"], pal["cream"])}
      <!-- Subtle vertical guide lines showing shrinking timeline -->
      <line x1="672" y1="102" x2="672" y2="262" stroke="{pal["bg_dark"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.24"/>
    ''')


# ---------------------------------------------------------------------------
# Book 53 — Il piccolo libro dell'investimento (John C. Bogle) — 8 scenes
# ---------------------------------------------------------------------------

def _s053_01(pal: dict) -> str:
    """Non cercare l'ago, compra il pagliaio: wide embrace capturing whole golden haystack."""
    blades = []
    for i in range(28):
        ang = -80 + i * 5.9
        x1 = 400 + (i - 14) * 14
        y1 = 356
        x2 = x1 + (ang * 0.42)
        y2 = 166 + abs(i - 14) * 6.5
        col = pal["accent"] if i % 2 == 0 else pal["accent_soft"]
        blades.append(
            f'<line x1="{x1:.1f}" y1="{y1}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{col}" stroke-width="4" stroke-linecap="round" opacity="0.72"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 366)}
      {halo(400, 248, 198, pal["accent"], 0.26, 0.12)}
      <!-- Expansive geometric haystack mound -->
      <path d="M 148 366 Q 178 134 400 116 Q 622 134 652 366 Z" fill="{pal["shadow"]}" stroke="{pal["cream"]}" stroke-width="2.6"/>
      {"".join(blades)}
      <!-- Golden rounded rim embracing the ENTIRE haystack -->
      <path d="M 122 366 Q 152 104 400 84 Q 648 104 678 366" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="12 10" stroke-linecap="round"/>
      <!-- Left tiny dim magnifying glass hunting hopelessly for one needle -->
      <g transform="translate(132, 168)" opacity="0.65">
        <circle cx="0" cy="0" r="32" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="4"/>
        <line x1="22" y1="22" x2="48" y2="48" stroke="{pal["muted"]}" stroke-width="6" stroke-linecap="round"/>
        <line x1="-12" y1="12" x2="12" y2="-12" stroke="{pal["cream"]}" stroke-width="2"/>
      </g>
      <!-- Winning calm checkmark halo hovering at apex of the whole haystack -->
      {checkmark(400, 84, 28, pal["accent"], pal["cream"])}
      {star4(662, 118, 14, pal["accent"])}
      {star4(584, 72, 10, pal["cream"])}
    ''')


def _s053_02(pal: dict) -> str:
    """I costi si mangiano il rendimento: compounding gross cream peak vs fee-eroded curve."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Background baseline grid -->
      <line x1="92" y1="304" x2="720" y2="304" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 7" opacity="0.22"/>
      <line x1="92" y1="224" x2="720" y2="224" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 7" opacity="0.22"/>
      <line x1="92" y1="144" x2="720" y2="144" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4 7" opacity="0.22"/>
      <!-- Eroded compounding wedge between gross curve and fee-dragged curve -->
      <path d="M 104 366 Q 380 342 688 76 L 688 228 Q 396 352 104 366 Z" fill="{pal["accent"]}" opacity="0.28"/>
      <!-- Upper magic compounding curve (cream) -->
      <path d="M 104 366 Q 380 342 688 76" fill="none" stroke="{pal["cream"]}" stroke-width="6.5" stroke-linecap="round"/>
      <circle cx="688" cy="76" r="14" fill="{pal["cream"]}"/>
      <!-- Lower fee-dragged curve (muted) -->
      <path d="M 104 366 Q 396 352 688 228" fill="none" stroke="{pal["muted"]}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="688" cy="228" r="12" fill="{pal["muted"]}"/>
      <!-- Compounding drip droplets peeling away downward across time -->
      <circle cx="386" cy="296" r="6" fill="{pal["accent"]}"/>
      <circle cx="484" cy="248" r="8" fill="{pal["accent"]}"/>
      <circle cx="578" cy="202" r="10" fill="{pal["accent"]}"/>
      <circle cx="642" cy="176" r="11" fill="{pal["accent"]}"/>
      <!-- Vertical double-headed bracket measuring massive lost gap -->
      <line x1="688" y1="98" x2="688" y2="208" stroke="{pal["accent"]}" stroke-width="4" stroke-dasharray="6 5"/>
      <circle cx="104" cy="366" r="9" fill="{pal["cream"]}"/>
      {star4(688, 76, 12, pal["accent"])}
    ''')


def _s053_03(pal: dict) -> str:
    """La matematica è semplice: Gotrocks shared dividend pie trimmed by trading middlemen."""
    return wrap_svg(f'''
      {floor_band(pal, 386)}
      <!-- Outer trading churn ring -->
      <circle cx="400" cy="212" r="158" fill="none" stroke="{pal["muted"]}" stroke-width="2" stroke-dasharray="8 9" opacity="0.34"/>
      <!-- Whole corporate profit pie centered -->
      <circle cx="400" cy="212" r="104" fill="{pal["cream"]}"/>
      <!-- Sliced-out fee wedge siphoned off to middlemen -->
      <path d="M 400 212 L 400 108 A 104 104 0 0 1 498 248 Z" fill="{pal["accent"]}" transform="translate(18,-10)"/>
      <!-- Subtle pie dividing lines -->
      <line x1="400" y1="212" x2="400" y2="316" stroke="{pal["bg_dark"]}" stroke-width="3"/>
      <line x1="400" y1="212" x2="310" y2="160" stroke="{pal["bg_dark"]}" stroke-width="3"/>
      <!-- Spinning exchange arrows around perimeter -->
      <path d="M 248 164 A 158 158 0 0 1 322 72" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4.5" stroke-linecap="round"/>
      <polygon points="334,66 310,64 322,86" fill="{pal["accent_soft"]}"/>
      <path d="M 552 258 A 158 158 0 0 1 478 350" fill="none" stroke="{pal["accent_soft"]}" stroke-width="4.5" stroke-linecap="round"/>
      <polygon points="466,356 490,358 478,336" fill="{pal["accent_soft"]}"/>
      <!-- Family silhouettes keeping steady on left -->
      {figure(142, 186, pal["cream"], 0.62)}
      {figure(194, 198, pal["soft"], 0.56)}
      <!-- Middleman funnel skimming off the lifted slice on right -->
      <path d="M 604 148 H 704 L 668 228 H 640 Z" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      <circle cx="654" cy="264" r="10" fill="{pal["accent"]}"/>
      <circle cx="654" cy="296" r="12" fill="{pal["accent"]}"/>
      <circle cx="654" cy="334" r="14" fill="{pal["accent_soft"]}"/>
      <!-- Tiny gear showing churn -->
      {gear(654, 108, 22, 15, 8, pal["muted"], pal["bg_dark"], pal["accent"])}
    ''')


def _s053_04(pal: dict) -> str:
    """Il tempo lavora per te: panic phone exit vs calm steady monthly buyer riding rebound."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 356, True)}
      <!-- LEFT: Anxious panic chart & figure stepping out into cash flatline -->
      <g opacity="0.82">
        <polyline points="68,176 112,216 144,186 196,288 238,266" fill="none" stroke="{pal["muted"]}" stroke-width="4.5" stroke-linecap="round"/>
        <line x1="238" y1="266" x2="322" y2="266" stroke="{pal["muted"]}" stroke-width="4" stroke-dasharray="6 6"/>
        <!-- Blinking smartphone overhead -->
        <rect x="116" y="76" width="50" height="80" rx="8" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <polyline points="126,118 136,106 144,126 156,104" fill="none" stroke="{pal["accent"]}" stroke-width="2.6"/>
        {figure(274, 240, pal["muted"], 0.62)}
      </g>
      <!-- RIGHT: Calm steady wave dipping and surging far higher while monthly bars march on -->
      {halo(656, 118, 92, pal["accent"], 0.36, 0.14)}
      <path d="M 386 244 Q 444 334 504 282 T 658 118" fill="none" stroke="{pal["cream"]}" stroke-width="6.5" stroke-linecap="round"/>
      <!-- Rhythmic steady monthly purchase dots/bars right through dip and surge -->
      <circle cx="404" cy="264" r="10" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.2"/>
      <circle cx="458" cy="306" r="12" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.2"/>
      <circle cx="512" cy="276" r="12" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.2"/>
      <circle cx="566" cy="224" r="12" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.2"/>
      <circle cx="620" cy="158" r="12" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="2.2"/>
      <circle cx="658" cy="118" r="16" fill="{pal["accent"]}"/>
      <!-- Calm sun/horizon emblem -->
      <circle cx="658" cy="118" r="6" fill="{pal["cream"]}"/>
      <!-- Tiny tranquil bench figure smiling at horizon -->
      <rect x="404" y="346" width="66" height="8" rx="3" fill="{pal["cream"]}" opacity="0.65"/>
      {star4(582, 92, 12, pal["cream"])}
    ''')


def _s053_05(pal: dict) -> str:
    """Chi ha vinto ieri non vince domani: flashy past billboard cresting back to average."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Long horizontal mean/average dashed horizon -->
      <line x1="68" y1="262" x2="732" y2="262" stroke="{pal["cream"]}" stroke-width="2.6" stroke-dasharray="9 9" opacity="0.5"/>
      <!-- Left: Flashy bank storefront billboard advertising past rocket peak -->
      <rect x="92" y="88" width="272" height="236" rx="14" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4.5"/>
      <rect x="108" y="104" width="240" height="196" rx="8" fill="{pal["shadow"]}"/>
      <!-- Hype rocket curve shooting inside billboard -->
      <path d="M 134 268 Q 222 256 296 132" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="304,116 280,132 304,148" fill="{pal["accent"]}"/>
      {star4(314, 118, 16, pal["cream"])}
      <!-- Right: Real trajectory exiting billboard & curving straight back down to average -->
      <path d="M 364 132 Q 446 96 492 198 T 658 262" fill="none" stroke="{pal["muted"]}" stroke-width="6.5" stroke-dasharray="10 8" stroke-linecap="round"/>
      <circle cx="436" cy="130" r="11" fill="{pal["accent"]}"/>
      <circle cx="658" cy="262" r="12" fill="{pal["cream"]}"/>
      <!-- Tiny latecomer figure standing nervously near the top crest -->
      {figure(434, 62, pal["cream"], 0.42)}
      <!-- Small descending gravity arrows -->
      <line x1="540" y1="184" x2="540" y2="226" stroke="{pal["accent"]}" stroke-width="3.2" opacity="0.72"/>
      <polygon points="540,236 530,218 550,218" fill="{pal["accent"]}" opacity="0.72"/>
    ''')


def _s053_06(pal: dict) -> str:
    """Guarda il rendimento reale: shiny statement card vs rising groceries, energy & tax clip."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Kitchen table top -->
      <rect x="76" y="294" width="648" height="16" rx="6" fill="{pal["cream"]}"/>
      <rect x="116" y="310" width="16" height="62" fill="{pal["shadow"]}"/>
      <rect x="668" y="310" width="16" height="62" fill="{pal["shadow"]}"/>
      <!-- LEFT: Cheerful nominal bank statement card pointing upward -->
      {halo(222, 186, 108, pal["accent"], 0.28, 0.10)}
      <rect x="132" y="102" width="180" height="190" rx="14" fill="{pal["cream"]}"/>
      <polyline points="164,224 202,188 228,198 272,138" fill="none" stroke="{pal["accent"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="282,126 258,136 276,154" fill="{pal["accent"]}"/>
      <rect x="160" y="246" width="124" height="10" rx="4" fill="{pal["shadow"]}" opacity="0.35"/>
      <rect x="160" y="266" width="84" height="8" rx="4" fill="{pal["shadow"]}" opacity="0.28"/>
      <!-- Subtraction dash symbol -->
      <rect x="364" y="192" width="44" height="10" rx="5" fill="{pal["accent"]}"/>
      <!-- RIGHT: Real costs eating nominal gain (grocery basket, energy bolt, tax scissors) -->
      <!-- Grocery basket -->
      <g transform="translate(524, 232)">
        <path d="M -56 0 H 56 L 44 60 H -44 Z" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
        <path d="M -28 0 Q 0 -38 28 0" fill="none" stroke="{pal["cream"]}" stroke-width="4"/>
        <!-- Bread baguette & apple peeking out -->
        <rect x="-32" y="-34" width="22" height="44" rx="10" fill="{pal["accent"]}" transform="rotate(-14 -21 -12)"/>
        <circle cx="16" cy="-16" r="18" fill="{pal["soft"]}"/>
      </g>
      <!-- Energy lightning bill card -->
      <g transform="translate(646, 174)">
        <rect x="-36" y="-48" width="72" height="96" rx="10" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="3"/>
        <polygon points="6,-26 -14,6 2,6 -6,28 16,-4 0,-4" fill="{pal["accent"]}"/>
      </g>
      <!-- Small tax scissor badge overhead -->
      <g transform="translate(526, 114)" opacity="0.88">
        <circle cx="-18" cy="14" r="10" fill="none" stroke="{pal["muted"]}" stroke-width="3.2"/>
        <circle cx="18" cy="14" r="10" fill="none" stroke="{pal["muted"]}" stroke-width="3.2"/>
        <line x1="-10" y1="6" x2="18" y2="-22" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
        <line x1="10" y1="6" x2="-18" y2="-22" stroke="{pal["muted"]}" stroke-width="3.5" stroke-linecap="round"/>
      </g>
    ''')


def _s053_07(pal: dict) -> str:
    """Gli utili battono la speculazione: choppy surface waves vs deep luminous profit current."""
    return wrap_svg(f'''
      <!-- Sky above waterline -->
      <!-- Erratic wild surface mood waves (speculation) -->
      <path d="M 0 184 Q 52 108 106 184 Q 160 226 214 148 Q 268 106 326 196 Q 386 226 444 114 Q 502 108 558 198 Q 618 222 684 134 Q 742 112 800 182 L 800 450 L 0 450 Z"
            fill="{pal["shadow"]}" opacity="0.72"/>
      <path d="M 0 184 Q 52 108 106 184 Q 160 226 214 148 Q 268 106 326 196 Q 386 226 444 114 Q 502 108 558 198 Q 618 222 684 134 Q 742 112 800 182"
            fill="none" stroke="{pal["cream"]}" stroke-width="4" opacity="0.82"/>
      <!-- Tiny fragile paper boat tossing on top waves -->
      <g transform="translate(442, 118) rotate(-14)">
        <polygon points="-24,0 24,0 14,14 -14,14" fill="{pal["cream"]}"/>
        <polygon points="0,-24 0,0 18,0" fill="{pal["muted"]}"/>
      </g>
      <!-- Deep ocean calm steady current of real earnings & dividends -->
      {halo(560, 298, 128, pal["accent"], 0.25, 0.12)}
      <path d="M 64 388 Q 280 356 468 314 T 736 254" fill="none" stroke="{pal["accent"]}" stroke-width="26" stroke-linecap="round" opacity="0.34"/>
      <path d="M 64 388 Q 280 356 468 314 T 736 254" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      <polygon points="756,248 726,236 734,268" fill="{pal["accent"]}"/>
      <!-- Solid growing enterprise pillars riding the deep steady current -->
      <rect x="148" y="346" width="38" height="44" rx="4" fill="{pal["cream"]}" opacity="0.82"/>
      <rect x="276" y="318" width="44" height="62" rx="4" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="414" y="286" width="48" height="82" rx="4" fill="{pal["cream"]}"/>
      <rect x="556" y="246" width="54" height="106" rx="4" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {star4(583, 218, 12, pal["cream"])}
    ''')


def _s053_08(pal: dict) -> str:
    """Attento agli ETF usati come scommesse: same broad prism tool used wisely vs gambled."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Center glowing ETF prism-basket source tool -->
      {halo(400, 128, 72, pal["accent"], 0.36, 0.14)}
      <rect x="352" y="88" width="96" height="72" rx="12" fill="{pal["cream"]}"/>
      <rect x="368" y="104" width="28" height="40" rx="4" fill="{pal["accent"]}"/>
      <rect x="404" y="104" width="28" height="18" rx="4" fill="{pal["bg_dark"]}"/>
      <rect x="404" y="128" width="28" height="16" rx="4" fill="{pal["soft"]}"/>
      <!-- Forking path arrows -->
      <path d="M 352 132 Q 256 140 218 206" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
      <path d="M 448 132 Q 544 140 582 206" fill="none" stroke="{pal["muted"]}" stroke-width="3.6" stroke-dasharray="6 6" stroke-linecap="round"/>
      <!-- LEFT: Steady pedestal holding diversified whole-market basket -->
      <rect x="128" y="330" width="180" height="46" rx="6" fill="{pal["cream"]}"/>
      <rect x="148" y="216" width="140" height="106" rx="12" fill="{pal["bg_dark"]}" stroke="{pal["accent"]}" stroke-width="4"/>
      <!-- Neat balanced grid inside diversified basket -->
      <rect x="166" y="234" width="30" height="30" rx="4" fill="{pal["accent"]}"/>
      <rect x="203" y="234" width="30" height="30" rx="4" fill="{pal["cream"]}"/>
      <rect x="240" y="234" width="30" height="30" rx="4" fill="{pal["soft"]}"/>
      <rect x="166" y="272" width="30" height="30" rx="4" fill="{pal["soft"]}"/>
      <rect x="203" y="272" width="30" height="30" rx="4" fill="{pal["accent_soft"]}"/>
      <rect x="240" y="272" width="30" height="30" rx="4" fill="{pal["cream"]}"/>
      {checkmark(218, 353, 18, pal["accent"], pal["cream"])}
      <!-- RIGHT: Frantic churning circle of narrow sector tiles like roulette bets -->
      <g transform="translate(584, 272)">
        <circle cx="0" cy="0" r="82" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="8 8"/>
        <rect x="-56" y="-58" width="44" height="34" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.4" transform="rotate(-14 -34 -41)"/>
        <rect x="14" y="-52" width="44" height="34" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.4" transform="rotate(18 36 -35)"/>
        <rect x="-50" y="22" width="44" height="34" rx="6" fill="{pal["shadow"]}" stroke="{pal["accent"]}" stroke-width="2.4" transform="rotate(12 -28 39)"/>
        <rect x="16" y="20" width="44" height="34" rx="6" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.4" transform="rotate(-16 38 37)"/>
        <!-- Swap arrows spinning furiously -->
        <path d="M -18 -14 L 18 14 M 18 -14 L -18 14" stroke="{pal["accent"]}" stroke-width="3.6" stroke-linecap="round"/>
      </g>
    ''')


# ---------------------------------------------------------------------------
# Book 59 — Just Keep Buying (Nick Maggiulli) — 10 scenes
# ---------------------------------------------------------------------------

def _s059_01(pal: dict) -> str:
    """Risparmiare o investire?: Stage 1 big savings jar vs Stage 2 huge market wave."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      {split_divider(pal, 400, True)}
      <!-- LEFT: Early stage — massive glowing savings jar dwarfs tiny market ripple -->
      {halo(186, 232, 118, pal["accent"], 0.34, 0.14)}
      {jar(122, 152, 128, 206, pal["accent"], pal["shadow"], True)}
      <rect x="142" y="294" width="88" height="44" rx="8" fill="{pal["accent"]}"/>
      <rect x="142" y="242" width="88" height="42" rx="8" fill="{pal["accent_soft"]}"/>
      <circle cx="186" cy="116" r="14" fill="{pal["cream"]}"/>
      <!-- Tiny gentle market ripple far right of left half -->
      <path d="M 272 328 Q 298 312 324 328 T 366 322" fill="none" stroke="{pal["muted"]}" stroke-width="3" stroke-linecap="round"/>
      <!-- RIGHT: Wealthy stage — giant swinging market wave dwarfs tiny coin drop -->
      <path d="M 432 258 Q 496 122 560 226 Q 624 316 696 146 Q 730 108 758 196" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 432 258 Q 496 122 560 226 Q 624 316 696 146 L 696 372 L 432 372 Z" fill="{pal["accent"]}" opacity="0.16"/>
      <!-- Tiny monthly saving coin dropping gently into massive ocean -->
      <circle cx="604" cy="86" r="11" fill="{pal["accent"]}"/>
      <line x1="604" y1="104" x2="604" y2="152" stroke="{pal["accent"]}" stroke-width="2.4" stroke-dasharray="4 5"/>
      {star4(696, 146, 14, pal["accent"])}
      {star4(496, 134, 10, pal["cream"])}
    ''')


def _s059_02(pal: dict) -> str:
    """La regola del doppio: tempting shoe mirrored into equal twin investment coin stack."""
    return wrap_svg(f'''
      {floor_band(pal, 372)}
      <!-- Mirror symmetry axis -->
      <line x1="400" y1="54" x2="400" y2="372" stroke="{pal["accent"]}" stroke-width="3" stroke-dasharray="8 8"/>
      <!-- LEFT: Shopfront window framing crisp minimalist shoe -->
      <rect x="92" y="102" width="246" height="222" rx="16" fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <!-- Spotlight -->
      <polygon points="168,102 262,102 316,324 114,324" fill="{pal["cream"]}" opacity="0.06"/>
      <!-- Minimalist sneaker silhouette -->
      <g transform="translate(148, 198)">
        <path d="M 0 58 Q 10 22 44 18 L 62 0 Q 82 28 118 32 Q 140 34 140 58 Z" fill="{pal["cream"]}"/>
        <rect x="0" y="58" width="144" height="16" rx="6" fill="{pal["accent"]}"/>
        <line x1="68" y1="14" x2="88" y2="28" stroke="{pal["bg_dark"]}" stroke-width="3"/>
        <line x1="78" y1="10" x2="98" y2="24" stroke="{pal["bg_dark"]}" stroke-width="3"/>
      </g>
      <!-- Price tag dot -->
      <polygon points="274,142 308,142 320,156 308,170 274,170" fill="{pal["accent"]}"/>
      <!-- Equal / mirror bridge arrow -->
      <circle cx="400" cy="212" r="24" fill="{pal["accent"]}"/>
      <line x1="390" y1="206" x2="410" y2="206" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <line x1="390" y1="218" x2="410" y2="218" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      <!-- RIGHT: Twin matched investment coin jar mirroring same exact amount -->
      {halo(584, 214, 122, pal["accent"], 0.36, 0.14)}
      {jar(512, 144, 144, 194, pal["accent"], pal["shadow"], True)}
      <ellipse cx="584" cy="308" rx="48" ry="12" fill="{pal["accent"]}"/>
      <ellipse cx="584" cy="288" rx="48" ry="12" fill="{pal["cream"]}"/>
      <ellipse cx="584" cy="268" rx="48" ry="12" fill="{pal["accent"]}"/>
      <ellipse cx="584" cy="248" rx="48" ry="12" fill="{pal["cream"]}"/>
      <ellipse cx="584" cy="228" rx="48" ry="12" fill="{pal["accent"]}"/>
      {checkmark(584, 192, 18, pal["cream"], pal["bg_dark"])}
    ''')


def _s059_03(pal: dict) -> str:
    """Tutto subito o un po' alla volta: fast lump-sum ramp vs steady DCA stepping stones."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Long rising market terrace backdrop -->
      <path d="M 96 368 Q 368 334 714 96" fill="none" stroke="{pal["cream"]}" stroke-width="3" opacity="0.22"/>
      <!-- Upper fast path: lump-sum large golden sphere soaring early -->
      {halo(644, 114, 78, pal["accent"], 0.42, 0.16)}
      <path d="M 118 278 Q 364 242 644 114" fill="none" stroke="{pal["accent"]}" stroke-width="6.5" stroke-linecap="round"/>
      <circle cx="118" cy="278" r="24" fill="{pal["accent"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      <circle cx="644" cy="114" r="30" fill="{pal["accent"]}"/>
      {star4(644, 114, 14, pal["cream"])}
      <!-- Lower calm path: 4 neat evenly-spaced stepping-stone deposits moving forward -->
      <path d="M 118 336 Q 388 320 658 214" fill="none" stroke="{pal["cream"]}" stroke-width="4" stroke-dasharray="8 7" stroke-linecap="round"/>
      <circle cx="198" cy="330" r="14" fill="{pal["cream"]}"/>
      <circle cx="318" cy="314" r="14" fill="{pal["cream"]}"/>
      <circle cx="438" cy="288" r="14" fill="{pal["cream"]}"/>
      <circle cx="558" cy="250" r="14" fill="{pal["cream"]}"/>
      <circle cx="658" cy="214" r="20" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="3"/>
      {checkmark(658, 214, 13, pal["cream"], pal["bg_dark"])}
      <!-- Starting gate pole -->
      <line x1="118" y1="226" x2="118" y2="376" stroke="{pal["muted"]}" stroke-width="3" stroke-dasharray="5 5"/>
    ''')


def _s059_04(pal: dict) -> str:
    """Aspettare il calo non conviene: soaring climb dwarfs shallow future dip waited for."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      <!-- Secular soaring climb followed by modest future dip STILL far higher than start -->
      <path d="M 96 346 L 234 274 L 352 214 L 468 122 L 542 184 L 704 86"
            fill="none" stroke="{pal["cream"]}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Dashed baseline comparing starting cash vs higher future bottom! -->
      <line x1="96" y1="346" x2="542" y2="346" stroke="{pal["muted"]}" stroke-width="2.5" stroke-dasharray="6 7"/>
      <!-- Gap vertical line proving the future bottom sits far ABOVE the waiting cash -->
      <line x1="542" y1="196" x2="542" y2="334" stroke="{pal["accent"]}" stroke-width="3.6" stroke-dasharray="6 5"/>
      <!-- Crystal-ball waiter sitting idle on cash line -->
      <g transform="translate(216, 314)" opacity="0.78">
        <circle cx="0" cy="-2" r="26" fill="{pal["bg_dark"]}" stroke="{pal["muted"]}" stroke-width="3.2"/>
        <circle cx="-8" cy="-10" r="6" fill="{pal["cream"]}" opacity="0.35"/>
        <rect x="-18" y="24" width="36" height="10" rx="4" fill="{pal["muted"]}"/>
      </g>
      <!-- Steady monthly dot buyers accumulating every single step of the way -->
      <circle cx="96" cy="346" r="10" fill="{pal["accent"]}"/>
      <circle cx="234" cy="274" r="10" fill="{pal["accent"]}"/>
      <circle cx="352" cy="214" r="10" fill="{pal["accent"]}"/>
      <circle cx="468" cy="122" r="10" fill="{pal["accent"]}"/>
      <circle cx="542" cy="184" r="13" fill="{pal["cream"]}" stroke="{pal["accent"]}" stroke-width="3"/>
      {halo(704, 86, 68, pal["accent"], 0.42, 0.16)}
      <circle cx="704" cy="86" r="16" fill="{pal["accent"]}"/>
      {star4(704, 86, 10, pal["cream"])}
    ''')


def _s059_05(pal: dict) -> str:
    """Continua a comprare: 4 rhythmic weather panels — steady basket gathering extra on rainy days."""
    panels = []
    specs = [
        (76, "sun", 3),
        (250, "cloud", 4),
        (424, "rain", 6),
        (598, "sun", 3),
    ]
    for x, kind, coins in specs:
        weather = ""
        if kind == "sun":
            weather = (
                f'<circle cx="{x + 64}" cy="108" r="28" fill="{pal["accent"]}"/>'
                f'{star4(x + 64, 108, 38, pal["accent_soft"])}'
            )
        elif kind == "cloud":
            weather = f'<path d="M {x + 28} 122 Q {x + 28} 96 {x + 54} 96 Q {x + 76} 78 {x + 98} 98 Q {x + 114} 102 {x + 108} 122 Z" fill="{pal["soft"]}"/>'
        else:
            weather = (
                f'<path d="M {x + 28} 118 Q {x + 28} 92 {x + 54} 92 Q {x + 76} 74 {x + 98} 94 Q {x + 114} 98 {x + 108} 118 Z" fill="{pal["muted"]}"/>'
                f'<line x1="{x + 44}" y1="128" x2="{x + 36}" y2="148" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>'
                f'<line x1="{x + 68}" y1="128" x2="{x + 60}" y2="148" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>'
                f'<line x1="{x + 92}" y1="128" x2="{x + 84}" y2="148" stroke="{pal["accent"]}" stroke-width="3" stroke-linecap="round"/>'
            )
        # Stacked bargain coins inside basket
        coin_dots = ""
        for ci in range(coins):
            cc = ci % 3
            cr = ci // 3
            coin_dots += f'<circle cx="{x + 42 + cc * 22}" cy="{302 - cr * 20}" r="9" fill="{pal["accent"] if kind == "rain" else pal["cream"]}"/>'
        stroke_col = pal["accent"] if kind == "rain" else pal["cream"]
        panels.append(
            f'<rect x="{x}" y="58" width="128" height="302" rx="16" fill="{pal["bg_dark"]}" stroke="{stroke_col}" stroke-width="{"3.2" if kind == "rain" else "2"}"/>'
            f'{weather}'
            f'{coin_dots}'
            f'<path d="M {x + 22} 312 H {x + 106} L {x + 96} 344 H {x + 32} Z" fill="{pal["cream"]}"/>'
        )
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {"".join(panels)}
      <!-- Steady rhythmic connecting arrows along bottom -->
      <line x1="204" y1="210" x2="250" y2="210" stroke="{pal["cream"]}" stroke-width="2.4" stroke-dasharray="4 5" opacity="0.5"/>
      <line x1="378" y1="210" x2="424" y2="210" stroke="{pal["cream"]}" stroke-width="2.4" stroke-dasharray="4 5" opacity="0.5"/>
      <line x1="552" y1="210" x2="598" y2="210" stroke="{pal["cream"]}" stroke-width="2.4" stroke-dasharray="4 5" opacity="0.5"/>
    ''')


def _s059_06(pal: dict) -> str:
    """Quando la spesa è giusta: carefree sunset vacation backed by filled savings jars."""
    return wrap_svg(f'''
      {floor_band(pal, 368)}
      <!-- LEFT: Filled, secured, checkmark-stamped savings & investment jars -->
      <g transform="translate(86, 0)">
        <rect x="-12" y="294" width="232" height="12" rx="4" fill="{pal["cream"]}" opacity="0.82"/>
        {jar(12, 174, 86, 118, pal["accent"], pal["shadow"], True)}
        <rect x="26" y="218" width="58" height="62" rx="6" fill="{pal["accent"]}"/>
        {checkmark(55, 146, 18, pal["accent"], pal["cream"])}
        {jar(114, 194, 84, 98, pal["cream"], pal["shadow"], False)}
        <rect x="128" y="232" width="56" height="48" rx="6" fill="{pal["cream"]}" opacity="0.78"/>
        {checkmark(156, 166, 18, pal["cream"], pal["bg_dark"])}
      </g>
      <!-- RIGHT: Radiant sunset vacation window -->
      {halo(562, 192, 148, pal["accent"], 0.34, 0.14)}
      <circle cx="562" cy="186" r="96" fill="{pal["accent"]}"/>
      <!-- Sea horizon inside sun disc -->
      <path d="M 468 206 H 656 A 96 96 0 0 1 468 206 Z" fill="{pal["bg_dark"]}" opacity="0.65"/>
      <line x1="504" y1="226" x2="620" y2="226" stroke="{pal["cream"]}" stroke-width="3" opacity="0.6"/>
      <line x1="528" y1="244" x2="596" y2="244" stroke="{pal["cream"]}" stroke-width="2.4" opacity="0.5"/>
      <!-- Graceful palm curving in foreground -->
      <path d="M 462 368 Q 456 264 494 188" fill="none" stroke="{pal["cream"]}" stroke-width="8" stroke-linecap="round"/>
      <path d="M 494 188 Q 448 164 426 196" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 494 188 Q 486 138 532 142" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <path d="M 494 188 Q 538 166 552 204" fill="none" stroke="{pal["cream"]}" stroke-width="6" stroke-linecap="round"/>
      <!-- Minimalist suitcase ready to go -->
      <rect x="572" y="294" width="104" height="74" rx="12" fill="{pal["cream"]}"/>
      <path d="M 604 294 V 278 A 8 8 0 0 1 612 270 H 636 A 8 8 0 0 1 644 278 V 294" fill="none" stroke="{pal["cream"]}" stroke-width="5"/>
      <rect x="596" y="294" width="10" height="74" fill="{pal["accent"]}"/>
      <rect x="642" y="294" width="10" height="74" fill="{pal["accent"]}"/>
    ''')


def _s059_07(pal: dict) -> str:
    """C'è un limite a quanto puoi tagliare: squeezed hard floor vs open soaring income stairs."""
    return wrap_svg(f'''
      {floor_band(pal, 376)}
      {split_divider(pal, 356, True)}
      <!-- LEFT: Squeezed cutting scissors hitting solid hard floor limit -->
      <g transform="translate(88, 126)" opacity="0.82">
        <!-- Rigid horizontal floor barrier -->
        <rect x="-12" y="184" width="222" height="16" rx="4" fill="{pal["muted"]}"/>
        <!-- Tiny remaining sliver bar -->
        <rect x="34" y="156" width="130" height="24" rx="5" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2.4"/>
        <!-- Downward arrow hitting brick wall -->
        <line x1="99" y1="74" x2="99" y2="140" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
        <polygon points="99,150 86,130 112,130" fill="{pal["accent"]}"/>
        <!-- Scissors trying to shave thinner -->
        <circle cx="52" cy="40" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="3.6"/>
        <circle cx="52" cy="72" r="14" fill="none" stroke="{pal["cream"]}" stroke-width="3.6"/>
        <line x1="66" y1="46" x2="112" y2="68" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
        <line x1="66" y1="66" x2="112" y2="44" stroke="{pal["cream"]}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <!-- RIGHT: Limitless soaring staircase of skills, books & rising income sun -->
      {halo(646, 114, 98, pal["accent"], 0.36, 0.14)}
      <circle cx="646" cy="114" r="38" fill="{pal["accent"]}"/>
      {star4(646, 114, 18, pal["cream"])}
      <!-- Bold ascending stair blocks opening upward -->
      <rect x="412" y="332" width="66" height="44" rx="6" fill="{pal["soft"]}"/>
      <rect x="478" y="286" width="66" height="90" rx="6" fill="{pal["cream"]}" opacity="0.88"/>
      <rect x="544" y="232" width="66" height="144" rx="6" fill="{pal["cream"]}"/>
      <rect x="610" y="176" width="84" height="200" rx="6" fill="{pal["accent"]}"/>
      <!-- Small stacked book & upward arrow climbing steps -->
      <path d="M 432 292 L 598 142" fill="none" stroke="{pal["cream"]}" stroke-width="5" stroke-dasharray="7 7" stroke-linecap="round"/>
      <polygon points="612,130 584,138 602,158" fill="{pal["cream"]}"/>
    ''')


def _s059_08(pal: dict) -> str:
    """Quando ha senso vendere davvero: noisy alarm phone vs calm lighthouse guiding life goal."""
    return wrap_svg(f'''
      {floor_band(pal, 374)}
      {split_divider(pal, 356, True)}
      <!-- LEFT: Frantic panic headline smartphone blasting alarm rings -->
      <g transform="translate(174, 214)" opacity="0.82">
        <path d="M -86 -48 A 96 96 0 0 0 -86 48" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <path d="M 86 -48 A 96 96 0 0 1 86 48" fill="none" stroke="{pal["accent"]}" stroke-width="4" stroke-linecap="round"/>
        <rect x="-46" y="-84" width="92" height="168" rx="14" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="3.6"/>
        <rect x="-32" y="-58" width="64" height="92" rx="6" fill="{pal["bg_dark"]}"/>
        <!-- Jagged panic headline bars -->
        <polyline points="-22,6 -8,-18 4,12 20,-24" fill="none" stroke="{pal["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
        <circle cx="0" cy="60" r="7" fill="{pal["muted"]}"/>
      </g>
      <!-- RIGHT: Calm lighthouse beam illuminating real personal life milestone -->
      {halo(506, 134, 72, pal["accent"], 0.42, 0.16)}
      <!-- Wide serene golden lighthouse beam -->
      <polygon points="506,126 738,242 738,374 506,154" fill="{pal["accent"]}" opacity="0.14"/>
      <!-- Minimalist lighthouse tower -->
      <polygon points="482,374 494,162 518,162 530,374" fill="{pal["cream"]}"/>
      <rect x="490" y="128" width="32" height="34" rx="4" fill="{pal["accent"]}"/>
      <polygon points="486,128 506,104 526,128" fill="{pal["cream"]}"/>
      <rect x="488" y="232" width="36" height="24" fill="{pal["accent"]}"/>
      <rect x="485" y="302" width="42" height="24" fill="{pal["accent"]}"/>
      <!-- Calm home milestone lit gently inside the beam -->
      <g transform="translate(658, 308)">
        <polygon points="-44,0 0,-36 44,0" fill="{pal["accent"]}"/>
        <rect x="-32" y="0" width="64" height="66" rx="4" fill="{pal["cream"]}"/>
        <path d="M -12 66 V 36 A 12 12 0 0 1 12 36 V 66 Z" fill="{pal["bg_dark"]}"/>
      </g>
      {star4(506, 144, 14, pal["cream"])}
    ''')


def _s059_09(pal: dict) -> str:
    """Anche chi fa tutto bene può avere sfortuna: identical steady savers on different terrains."""
    return wrap_svg(f'''
      <!-- Shared starting baseline on left -->
      <line x1="68" y1="224" x2="148" y2="224" stroke="{pal["cream"]}" stroke-width="2" stroke-dasharray="4 6" opacity="0.4"/>
      <!-- UPPER TERRAIN: Favorable sunlit golden decade -->
      <path d="M 104 202 Q 268 182 424 142 T 712 88" fill="none" stroke="{pal["accent"]}" stroke-width="8" stroke-linecap="round"/>
      {halo(712, 88, 66, pal["accent"], 0.42, 0.16)}
      <circle cx="712" cy="88" r="16" fill="{pal["accent"]}"/>
      {star4(712, 88, 10, pal["cream"])}
      <!-- Twin steady monthly coin dots along top road -->
      <circle cx="242" cy="182" r="9" fill="{pal["cream"]}"/>
      <circle cx="382" cy="152" r="9" fill="{pal["cream"]}"/>
      <circle cx="524" cy="116" r="9" fill="{pal["cream"]}"/>
      <!-- Saver A pushing identical coin forward -->
      {figure(132, 128, pal["cream"], 0.56)}
      <circle cx="178" cy="186" r="14" fill="{pal["accent"]}"/>
      <!-- LOWER TERRAIN: Rocky storm sequence despite identical effort -->
      <path d="M 104 268 Q 222 366 364 336 T 558 314 T 712 246" fill="none" stroke="{pal["muted"]}" stroke-width="7" stroke-linecap="round"/>
      <!-- Storm cloud hovering over early dip -->
      <path d="M 218 272 Q 218 250 242 250 Q 262 234 286 252 Q 304 256 298 272 Z" fill="{pal["shadow"]}" stroke="{pal["muted"]}" stroke-width="2"/>
      <!-- Twin identical steady monthly coin dots along tough road -->
      <circle cx="242" cy="342" r="9" fill="{pal["cream"]}"/>
      <circle cx="382" cy="332" r="9" fill="{pal["cream"]}"/>
      <circle cx="524" cy="316" r="9" fill="{pal["cream"]}"/>
      <circle cx="712" cy="246" r="15" fill="{pal["soft"]}" stroke="{pal["cream"]}" stroke-width="2.6"/>
      <!-- Saver B pushing identical coin forward -->
      {figure(132, 266, pal["soft"], 0.56)}
      <circle cx="178" cy="322" r="14" fill="{pal["accent_soft"]}"/>
      <!-- Vertical altitude gap showing pure sequence luck -->
      <line x1="712" y1="114" x2="712" y2="224" stroke="{pal["cream"]}" stroke-width="2.2" stroke-dasharray="5 6" opacity="0.55"/>
    ''')


def _s059_10(pal: dict) -> str:
    """Il bene più raro resta il tempo: immense golden hourglass above scattered extra coins."""
    return wrap_svg(f'''
      {floor_band(pal, 378)}
      <!-- Expansive serene golden halo centering the hourglass -->
      {halo(400, 212, 184, pal["accent"], 0.28, 0.12)}
      <!-- Hourglass caps -->
      <rect x="292" y="54" width="216" height="20" rx="10" fill="{pal["cream"]}"/>
      <rect x="292" y="346" width="216" height="20" rx="10" fill="{pal["cream"]}"/>
      <!-- Side pillars -->
      <line x1="316" y1="74" x2="316" y2="346" stroke="{pal["muted"]}" stroke-width="4" opacity="0.45"/>
      <line x1="484" y1="74" x2="484" y2="346" stroke="{pal["muted"]}" stroke-width="4" opacity="0.45"/>
      <!-- Glass bulbs -->
      <path d="M 326 74 H 474 Q 474 168 412 206 L 412 214 Q 474 252 474 346 H 326 Q 326 252 388 214 L 388 206 Q 326 168 326 74 Z"
            fill="{pal["bg_dark"]}" stroke="{pal["cream"]}" stroke-width="4"/>
      <!-- Top bulb: irreplaceable warm golden sands & tiny radiant life stars -->
      <path d="M 342 126 Q 400 144 458 126 Q 446 176 406 202 H 394 Q 354 176 342 126 Z" fill="{pal["accent"]}"/>
      {star4(378, 106, 9, pal["cream"])}
      {star4(426, 98, 11, pal["accent"])}
      {star4(400, 154, 12, pal["cream"])}
      <!-- Irreversible falling stream through neck -->
      <line x1="400" y1="202" x2="400" y2="306" stroke="{pal["accent"]}" stroke-width="4.5" stroke-dasharray="6 5"/>
      <!-- Bottom bulb: lived golden dune mound -->
      <path d="M 336 342 Q 400 284 464 342 Z" fill="{pal["accent_soft"]}"/>
      <!-- Quiet twin silhouettes standing peacefully beside base -->
      <g opacity="0.72">
        {figure(178, 258, pal["cream"], 0.56)}
        {figure(226, 266, pal["accent_soft"], 0.52)}
      </g>
      <!-- Extra muted coins piled ignored off to the right -->
      <g opacity="0.54">
        <ellipse cx="614" cy="364" rx="28" ry="8" fill="{pal["muted"]}"/>
        <ellipse cx="614" cy="350" rx="28" ry="8" fill="{pal["soft"]}"/>
        <ellipse cx="614" cy="336" rx="28" ry="8" fill="{pal["muted"]}"/>
        <ellipse cx="668" cy="366" rx="24" ry="7" fill="{pal["muted"]}"/>
        <ellipse cx="668" cy="354" rx="24" ry="7" fill="{pal["soft"]}"/>
      </g>
      {star4(628, 142, 10, pal["cream"])}
      {star4(178, 152, 12, pal["accent"])}
    ''')


SCENES_BY_BOOK = {
    74: [
        _s074_01, _s074_02, _s074_03, _s074_04, _s074_05,
        _s074_06, _s074_07, _s074_08, _s074_09,
    ],
    60: [
        _s060_01, _s060_02, _s060_03, _s060_04, _s060_05,
        _s060_06, _s060_07,
    ],
    55: [
        _s055_01, _s055_02, _s055_03, _s055_04, _s055_05,
        _s055_06, _s055_07, _s055_08, _s055_09, _s055_10,
    ],
    53: [
        _s053_01, _s053_02, _s053_03, _s053_04, _s053_05,
        _s053_06, _s053_07, _s053_08,
    ],
    59: [
        _s059_01, _s059_02, _s059_03, _s059_04, _s059_05,
        _s059_06, _s059_07, _s059_08, _s059_09, _s059_10,
    ],
}
