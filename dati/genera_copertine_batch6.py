import html
import json
import math
import queue
import shutil
import subprocess
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from PIL import Image

SENDA_DIR = Path(r"C:\claude\senda")
LIBRERIA_JSON = SENDA_DIR / "dati" / "libreria.json"
SCRATCH_DIR = Path(r"C:\Users\Utente\.gemini\antigravity\brain\3530aac3-3ca6-49ac-ba46-f73854084705\scratch")
HTML_DIR = SCRATCH_DIR / "batch6_html"
PNG_DIR = SCRATCH_DIR / "batch6_png"
CONTACT_SHEET = SCRATCH_DIR / "qa_covers_36.png"
EDGE_EXE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

TARGET_IDS = list(range(181, 217))

CATEGORY_LABELS = {
    "01-comunicazione": "COMUNICAZIONE",
    "02-relazioni": "RELAZIONI",
    "03-persuasione": "PERSUASIONE",
    "04-abitudini": "ABITUDINI",
    "05-psicologia": "PSICOLOGIA",
    "06-finanza": "FINANZA",
    "07-crescita-personale": "CRESCITA PERSONALE",
    "08-produttivita": "PRODUTTIVITÀ",
    "09-pensiero-critico": "PENSIERO CRITICO",
    "10-leadership": "LEADERSHIP",
    "11-business": "BUSINESS",
    "12-creativita": "CREATIVITÀ E DESIGN",
    "13-salute": "SALUTE E LONGEVITÀ",
    "14-filosofia": "FILOSOFIA PRATICA",
    "15-storia": "STORIA E GEOPOLITICA",
    "16-scienza": "SCIENZA E FUTURO",
    "17-scrittura": "SCRITTURA E MEMORIA",
    "18-biografie": "BIOGRAFIE",
}


def title_style(title: str) -> tuple[str, str]:
    n = len(title)
    max_word = max((len(w) for w in title.split()), default=0)
    if max_word >= 17:
        return "33px", "1.12"
    if max_word >= 15:
        return "39px", "1.1"
    if n <= 20:
        return "48px", "1.08"
    if n <= 32:
        return "42px", "1.1"
    if n <= 45:
        return "36px", "1.12"
    if n <= 60:
        return "32px", "1.14"
    return "28px", "1.16"


def author_style(author: str) -> tuple[str, str, str]:
    n = len(author)
    if n <= 22:
        return "16px", "0.28em", "1.3"
    if n <= 36:
        return "13.5px", "0.18em", "1.38"
    return "11.5px", "0.11em", "1.45"


def wrap_svg(body: str) -> str:
    return (
        '<svg viewBox="0 0 360 360" fill="none" xmlns="http://www.w3.org/2000/svg">'
        f"{body}"
        "</svg>"
    )


def get_icon_svg(book_id: int, a: str, t: str, b: str) -> str:
    """Return a bespoke minimalist geometric 360x360 SVG using only accent (a), text (t), bg (b)."""

    # 181 - Parlare in pubblico (Carmine Gallo): microphone + spotlight cone + sound waves
    if book_id == 181:
        return wrap_svg(f'''
          <polygon points="154,32 206,32 288,308 72,308" fill="{a}" opacity="0.16"/>
          <line x1="154" y1="32" x2="72" y2="308" stroke="{t}" stroke-width="1.2" opacity="0.28"/>
          <line x1="206" y1="32" x2="288" y2="308" stroke="{t}" stroke-width="1.2" opacity="0.28"/>
          <path d="M116 140 A66 66 0 0 0 116 200" stroke="{a}" stroke-width="2.6" stroke-linecap="round" opacity="0.72"/>
          <path d="M92 122 A96 96 0 0 0 92 218" stroke="{t}" stroke-width="1.8" stroke-linecap="round" opacity="0.4"/>
          <path d="M244 140 A66 66 0 0 1 244 200" stroke="{a}" stroke-width="2.6" stroke-linecap="round" opacity="0.72"/>
          <path d="M268 122 A96 96 0 0 1 268 218" stroke="{t}" stroke-width="1.8" stroke-linecap="round" opacity="0.4"/>
          <rect x="150" y="102" width="60" height="106" rx="30" fill="{b}" stroke="{t}" stroke-width="3.2"/>
          <line x1="152" y1="130" x2="208" y2="130" stroke="{a}" stroke-width="2" opacity="0.85"/>
          <line x1="150" y1="146" x2="210" y2="146" stroke="{t}" stroke-width="1.6" opacity="0.5"/>
          <line x1="150" y1="162" x2="210" y2="162" stroke="{a}" stroke-width="2" opacity="0.85"/>
          <line x1="152" y1="178" x2="208" y2="178" stroke="{t}" stroke-width="1.6" opacity="0.5"/>
          <path d="M132 170 V182 A48 48 0 0 0 228 182 V170" stroke="{t}" stroke-width="3" stroke-linecap="round"/>
          <line x1="180" y1="230" x2="180" y2="286" stroke="{t}" stroke-width="3.2" stroke-linecap="round"/>
          <line x1="136" y1="286" x2="224" y2="286" stroke="{a}" stroke-width="4" stroke-linecap="round"/>
          <circle cx="180" cy="40" r="6" fill="{a}"/>
        ''')

    # 182 - Simply Said (Jay Sullivan): tangle filtered into one crisp arrow
    if book_id == 182:
        return wrap_svg(f'''
          <circle cx="180" cy="180" r="136" stroke="{t}" stroke-width="1.2" opacity="0.18"/>
          <path d="M48 168 C68 112, 118 118, 110 176 C102 232, 64 218, 76 164 C88 110, 140 132, 148 182 C154 220, 118 238, 134 196 C142 176, 158 180, 174 180" stroke="{t}" stroke-width="2.6" stroke-linecap="round" opacity="0.72"/>
          <line x1="176" y1="78" x2="176" y2="282" stroke="{a}" stroke-width="3.2" stroke-linecap="round"/>
          <circle cx="176" cy="78" r="5" fill="{a}"/>
          <circle cx="176" cy="282" r="5" fill="{a}"/>
          <line x1="176" y1="180" x2="292" y2="180" stroke="{a}" stroke-width="4.5" stroke-linecap="round"/>
          <polyline points="274,160 298,180 274,200" stroke="{t}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="304" cy="180" r="6" fill="{t}"/>
        ''')

    # 183 - L'arte di comunicare (Thich Nhat Hanh): lotus + serene concentric ripple rings
    if book_id == 183:
        return wrap_svg(f'''
          <circle cx="180" cy="186" r="126" stroke="{t}" stroke-width="1.4" opacity="0.22"/>
          <circle cx="180" cy="186" r="96" stroke="{a}" stroke-width="1.6" stroke-dasharray="4 7" opacity="0.6"/>
          <path d="M180 86 C214 130, 214 196, 180 236 C146 196, 146 130, 180 86 Z" fill="{a}" opacity="0.24" stroke="{t}" stroke-width="2.6" stroke-linejoin="round"/>
          <path d="M180 236 C140 220, 108 176, 114 118 C154 132, 176 178, 180 236 Z" fill="{b}" fill-opacity="0.6" stroke="{t}" stroke-width="2.4" stroke-linejoin="round"/>
          <path d="M180 236 C220 220, 252 176, 246 118 C206 132, 184 178, 180 236 Z" fill="{b}" fill-opacity="0.6" stroke="{t}" stroke-width="2.4" stroke-linejoin="round"/>
          <path d="M180 236 C126 240, 78 216, 68 168 C116 170, 156 196, 180 236 Z" stroke="{a}" stroke-width="2.4" stroke-linejoin="round"/>
          <path d="M180 236 C234 240, 282 216, 292 168 C244 170, 204 196, 180 236 Z" stroke="{a}" stroke-width="2.4" stroke-linejoin="round"/>
          <ellipse cx="180" cy="260" rx="92" ry="16" stroke="{t}" stroke-width="1.8" opacity="0.5"/>
          <ellipse cx="180" cy="260" rx="48" ry="8" stroke="{a}" stroke-width="2" opacity="0.85"/>
          <circle cx="180" cy="176" r="8" fill="{a}"/>
        ''')

    # 184 - Smart Brevity (VandeHei, Allen, Schwartz): long verbose bars cut down to bold essence
    if book_id == 184:
        return wrap_svg(f'''
          <rect x="64" y="88" width="232" height="14" rx="7" fill="{t}" opacity="0.24"/>
          <rect x="64" y="120" width="212" height="14" rx="7" fill="{t}" opacity="0.32"/>
          <rect x="64" y="152" width="184" height="14" rx="7" fill="{t}" opacity="0.42"/>
          <rect x="64" y="184" width="144" height="14" rx="7" fill="{t}" opacity="0.56"/>
          <line x1="298" y1="76" x2="178" y2="274" stroke="{a}" stroke-width="3" stroke-dasharray="6 6" opacity="0.88"/>
          <circle cx="78" cy="242" r="14" fill="{a}"/>
          <rect x="106" y="229" width="84" height="26" rx="13" fill="{t}"/>
          <line x1="64" y1="276" x2="296" y2="276" stroke="{t}" stroke-width="1.2" opacity="0.24"/>
        ''')

    # 185 - I cinque linguaggi dell'amore (Gary Chapman): 5 interlocking circles around a heart-diamond core
    if book_id == 185:
        petals = []
        for i in range(5):
            ang = math.radians(-90 + i * 72)
            cx = 180 + 62 * math.cos(ang)
            cy = 180 + 62 * math.sin(ang)
            sw = 3.2 if i == 0 else 2.6
            op = "0.95" if i % 2 == 0 else "0.78"
            stroke = t if i % 2 == 0 else a
            petals.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="50" fill="{b}" fill-opacity="0.18" '
                f'stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'
            )
            dot_x = 180 + 106 * math.cos(ang)
            dot_y = 180 + 106 * math.sin(ang)
            petals.append(f'<circle cx="{dot_x:.1f}" cy="{dot_y:.1f}" r="5" fill="{a}"/>')
        return wrap_svg(
            "".join(petals)
            + f'''
          <circle cx="180" cy="180" r="134" stroke="{t}" stroke-width="1.2" opacity="0.22"/>
          <polygon points="180,154 206,180 180,206 154,180" fill="{a}" stroke="{t}" stroke-width="2.4" stroke-linejoin="round"/>
          <circle cx="180" cy="180" r="6" fill="{t}"/>
        '''
        )

    # 186 - Hold Me Tight (Sue Johnson): two embracing arcs clasping a glowing center orb
    if book_id == 186:
        return wrap_svg(f'''
          <circle cx="180" cy="180" r="128" stroke="{t}" stroke-width="1.2" opacity="0.2"/>
          <path d="M168 86 A94 94 0 0 0 168 274" stroke="{t}" stroke-width="10" stroke-linecap="round" fill="none"/>
          <path d="M192 274 A94 94 0 0 0 192 86" stroke="{a}" stroke-width="10" stroke-linecap="round" fill="none"/>
          <path d="M116 146 C140 120, 178 134, 180 180 C182 226, 220 240, 244 214" stroke="{t}" stroke-width="3" stroke-linecap="round" opacity="0.8"/>
          <path d="M244 146 C220 120, 182 134, 180 180 C178 226, 140 240, 116 214" stroke="{a}" stroke-width="3" stroke-linecap="round" opacity="0.9"/>
          <circle cx="180" cy="180" r="24" fill="{t}" opacity="0.95"/>
          <circle cx="180" cy="180" r="11" fill="{a}"/>
          <circle cx="180" cy="180" r="42" stroke="{t}" stroke-width="1.4" stroke-dasharray="3 6" opacity="0.5"/>
        ''')

    # 187 - The Like Switch (Schafer & Karlins): toggle switch turned ON with radiating warmth
    if book_id == 187:
        return wrap_svg(f'''
          <path d="M222 108 A78 78 0 0 1 286 154" stroke="{t}" stroke-width="2" stroke-linecap="round" opacity="0.48"/>
          <path d="M216 126 A56 56 0 0 1 268 158" stroke="{t}" stroke-width="2.2" stroke-linecap="round" opacity="0.72"/>
          <path d="M222 252 A78 78 0 0 0 286 206" stroke="{t}" stroke-width="2" stroke-linecap="round" opacity="0.48"/>
          <path d="M216 234 A56 56 0 0 0 268 202" stroke="{t}" stroke-width="2.2" stroke-linecap="round" opacity="0.72"/>
          <rect x="64" y="128" width="232" height="104" rx="52" fill="{a}" stroke="{t}" stroke-width="3.6"/>
          <circle cx="120" cy="180" r="12" stroke="{t}" stroke-width="2.6" opacity="0.55"/>
          <line x1="152" y1="180" x2="174" y2="180" stroke="{t}" stroke-width="2.4" stroke-linecap="round" opacity="0.45"/>
          <circle cx="242" cy="180" r="38" fill="{t}"/>
          <path d="M226 184 Q242 202 258 184" stroke="{a}" stroke-width="3.2" stroke-linecap="round" fill="none"/>
          <circle cx="231" cy="172" r="3.5" fill="{a}"/>
          <circle cx="253" cy="172" r="3.5" fill="{a}"/>
        ''')

    # 188 - I sette principi del matrimonio (Gottman & Silver): interlocking rings on 7 pillars
    if book_id == 188:
        pillars = []
        for i in range(7):
            x = 76 + i * 32
            pillars.append(f'<rect x="{x}" y="220" width="16" height="58" rx="3" fill="{t}" opacity="{0.48 + i*0.07:.2f}"/>')
        return wrap_svg(
            f'''
          <circle cx="152" cy="134" r="46" stroke="{t}" stroke-width="4.4" fill="none"/>
          <circle cx="208" cy="134" r="46" stroke="{a}" stroke-width="4.4" fill="none"/>
          <path d="M180 96 A46 46 0 0 1 198 134" stroke="{t}" stroke-width="4.4" fill="none"/>
          <line x1="58" y1="208" x2="302" y2="208" stroke="{t}" stroke-width="3.2" stroke-linecap="round"/>
          '''
            + "".join(pillars)
            + f'''
          <line x1="52" y1="286" x2="308" y2="286" stroke="{a}" stroke-width="4" stroke-linecap="round"/>
          <circle cx="180" cy="134" r="6" fill="{t}"/>
        '''
        )

    # 189 - Pre-Suasione (Robert Cialdini): spotlight beam preparing target before arrow
    if book_id == 189:
        return wrap_svg(f'''
          <polygon points="180,44 294,264 66,264" fill="{a}" opacity="0.18"/>
          <line x1="180" y1="44" x2="294" y2="264" stroke="{a}" stroke-width="1.8" opacity="0.72"/>
          <line x1="180" y1="44" x2="66" y2="264" stroke="{a}" stroke-width="1.8" opacity="0.72"/>
          <ellipse cx="180" cy="264" rx="114" ry="20" stroke="{t}" stroke-width="2" opacity="0.6"/>
          <ellipse cx="180" cy="264" rx="68" ry="12" fill="{a}" opacity="0.32" stroke="{a}" stroke-width="1.8"/>
          <line x1="180" y1="108" x2="180" y2="254" stroke="{t}" stroke-width="3.4" stroke-linecap="round"/>
          <polyline points="160,232 180,256 200,232" stroke="{t}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="180" cy="44" r="10" fill="{a}" stroke="{t}" stroke-width="2"/>
          <circle cx="180" cy="264" r="8" fill="{t}"/>
        ''')

    # 190 - Breakthrough Advertising (Eugene Schwartz): bold diagonal arrow breaking concentric rings
    if book_id == 190:
        return wrap_svg(f'''
          <path d="M98 258 A116 116 0 0 1 258 98" stroke="{t}" stroke-width="2" stroke-dasharray="6 6" opacity="0.45"/>
          <circle cx="180" cy="180" r="122" stroke="{t}" stroke-width="2" opacity="0.34"/>
          <circle cx="180" cy="180" r="84" stroke="{t}" stroke-width="2.6" opacity="0.62"/>
          <circle cx="180" cy="180" r="46" stroke="{a}" stroke-width="3" opacity="0.88"/>
          <line x1="72" y1="288" x2="278" y2="82" stroke="{a}" stroke-width="6.5" stroke-linecap="round"/>
          <polyline points="234,82 280,80 278,126" stroke="{t}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
          <line x1="286" y1="74" x2="306" y2="54" stroke="{a}" stroke-width="2.4" stroke-linecap="round"/>
          <line x1="262" y1="56" x2="272" y2="42" stroke="{t}" stroke-width="2" stroke-linecap="round" opacity="0.7"/>
          <line x1="304" y1="98" x2="318" y2="88" stroke="{t}" stroke-width="2" stroke-linecap="round" opacity="0.7"/>
          <circle cx="180" cy="180" r="10" fill="{t}"/>
        ''')

    # 191 - Contagioso (Jonah Berger): viral branching network constellation
    if book_id == 191:
        outer = [
            (180, 62), (282, 118), (282, 242), (180, 298), (78, 242), (78, 118),
        ]
        mid = [
            (180, 118), (236, 212), (124, 212),
        ]
        lines = []
        for mx, my in mid:
            lines.append(f'<line x1="180" y1="180" x2="{mx}" y2="{my}" stroke="{a}" stroke-width="3"/>')
        links = [(0, 0), (0, 1), (0, 5), (1, 1), (1, 2), (1, 3), (2, 3), (2, 4), (2, 5)]
        for mi, oi in links:
            mx, my = mid[mi]
            ox, oy = outer[oi]
            lines.append(f'<line x1="{mx}" y1="{my}" x2="{ox}" y2="{oy}" stroke="{t}" stroke-width="1.8" opacity="0.62"/>')
        nodes = [f'<circle cx="{ox}" cy="{oy}" r="9" fill="{b}" stroke="{t}" stroke-width="2.4"/>' for ox, oy in outer]
        nodes += [f'<circle cx="{mx}" cy="{my}" r="12" fill="{a}" stroke="{t}" stroke-width="2"/>' for mx, my in mid]
        return wrap_svg(
            f'<circle cx="180" cy="180" r="118" stroke="{t}" stroke-width="1" stroke-dasharray="3 7" opacity="0.28"/>'
            + "".join(lines)
            + "".join(nodes)
            + f'<circle cx="180" cy="180" r="18" fill="{t}"/>'
            + f'<circle cx="180" cy="180" r="8" fill="{a}"/>'
        )

    # 192 - The Copywriter's Handbook (Robert W. Bly): minimalist fountain pen nib + crisp lines
    if book_id == 192:
        return wrap_svg(f'''
          <line x1="76" y1="248" x2="284" y2="248" stroke="{t}" stroke-width="1.6" opacity="0.32"/>
          <line x1="96" y1="274" x2="264" y2="274" stroke="{a}" stroke-width="2" opacity="0.72"/>
          <line x1="126" y1="298" x2="234" y2="298" stroke="{t}" stroke-width="1.4" opacity="0.28"/>
          <rect x="148" y="64" width="64" height="28" rx="4" fill="{a}" stroke="{t}" stroke-width="2.4"/>
          <path d="M148 92 L120 176 L180 236 L240 176 L212 92 Z" fill="{b}" stroke="{t}" stroke-width="3.2" stroke-linejoin="round"/>
          <line x1="180" y1="158" x2="180" y2="236" stroke="{a}" stroke-width="2.8" stroke-linecap="round"/>
          <circle cx="180" cy="148" r="10" fill="{a}" stroke="{t}" stroke-width="2"/>
          <circle cx="180" cy="248" r="5" fill="{a}"/>
          <path d="M126 176 H146 M214 176 H234" stroke="{t}" stroke-width="1.6" opacity="0.45"/>
        ''')

    # 193 - The Miracle Morning (Hal Elrod): rising sun with rays + minimalist clock arc
    if book_id == 193:
        rays = []
        for deg in range(-165, -10, 22):
            rad = math.radians(deg)
            x1 = 180 + 78 * math.cos(rad)
            y1 = 218 + 78 * math.sin(rad)
            x2 = 180 + 114 * math.cos(rad)
            y2 = 218 + 114 * math.sin(rad)
            rays.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{a}" stroke-width="2.8" stroke-linecap="round"/>')
        return wrap_svg(
            f'<circle cx="180" cy="180" r="132" stroke="{t}" stroke-width="1.4" stroke-dasharray="2 9" opacity="0.34"/>'
            + "".join(rays)
            + f'''
          <path d="M120 218 A60 60 0 0 1 240 218 Z" fill="{a}" stroke="{t}" stroke-width="2.6"/>
          <line x1="56" y1="218" x2="304" y2="218" stroke="{t}" stroke-width="3.2" stroke-linecap="round"/>
          <line x1="92" y1="246" x2="268" y2="246" stroke="{t}" stroke-width="1.8" stroke-linecap="round" opacity="0.45"/>
          <line x1="130" y1="270" x2="230" y2="270" stroke="{a}" stroke-width="2" stroke-linecap="round" opacity="0.72"/>
          <line x1="180" y1="74" x2="180" y2="108" stroke="{t}" stroke-width="2.6" stroke-linecap="round"/>
        '''
        )

    # 194 - Mini Habits (Stephen Guise): tiny seed dot climbing uniform mini steps to monolith
    if book_id == 194:
        steps = []
        for i in range(6):
            x = 64 + i * 38
            h = 18 + i * 24
            y = 282 - h
            fill = a if i in (0, 5) else t
            op = "1" if i == 5 else (f"{0.35 + i*0.12:.2f}")
            steps.append(f'<rect x="{x}" y="{y}" width="26" height="{h}" rx="3" fill="{fill}" opacity="{op}"/>')
        return wrap_svg(
            "".join(steps)
            + f'''
          <line x1="50" y1="282" x2="310" y2="282" stroke="{t}" stroke-width="2.2" opacity="0.5"/>
          <circle cx="77" cy="242" r="9" fill="{a}"/>
          <path d="M77 228 Q170 112 267 110" stroke="{a}" stroke-width="2.2" stroke-dasharray="5 6" fill="none"/>
          <circle cx="267" cy="110" r="12" fill="{t}"/>
          <circle cx="267" cy="110" r="5" fill="{a}"/>
        '''
        )

    # 195 - The Slight Edge (Jeff Olson): gentle diverging upward solid & downward dashed curves
    if book_id == 195:
        return wrap_svg(f'''
          <line x1="56" y1="180" x2="304" y2="180" stroke="{t}" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.28"/>
          <line x1="78" y1="68" x2="78" y2="292" stroke="{t}" stroke-width="1.6" opacity="0.34"/>
          <path d="M78 180 C168 180, 232 212, 294 276" stroke="{t}" stroke-width="2.6" stroke-dasharray="6 7" stroke-linecap="round" opacity="0.55"/>
          <path d="M78 180 C168 180, 232 146, 294 74" stroke="{a}" stroke-width="5" stroke-linecap="round"/>
          <circle cx="78" cy="180" r="9" fill="{t}"/>
          <circle cx="294" cy="74" r="11" fill="{a}" stroke="{t}" stroke-width="2.4"/>
          <circle cx="294" cy="276" r="7" fill="{b}" stroke="{t}" stroke-width="2" opacity="0.65"/>
        ''')

    # 196 - Elastic Habits (Stephen Guise): 3 concentric expandable tiers linked by spring wave
    if book_id == 196:
        return wrap_svg(f'''
          <path d="M68 258 A112 112 0 0 1 292 258" stroke="{t}" stroke-width="2" opacity="0.38" fill="none"/>
          <path d="M98 258 A82 82 0 0 1 262 258" stroke="{a}" stroke-width="3" opacity="0.82" fill="none"/>
          <path d="M128 258 A52 52 0 0 1 232 258" stroke="{t}" stroke-width="2.4" opacity="0.88" fill="none"/>
          <path d="M74 202 Q102 152 130 202 T186 202 T242 202 T286 176" stroke="{a}" stroke-width="3.6" stroke-linecap="round" fill="none"/>
          <circle cx="180" cy="146" r="10" fill="{a}"/>
          <circle cx="180" cy="176" r="7" fill="{t}"/>
          <circle cx="180" cy="206" r="5" fill="{t}" opacity="0.72"/>
          <line x1="56" y1="258" x2="304" y2="258" stroke="{t}" stroke-width="2.2" stroke-linecap="round" opacity="0.5"/>
        ''')

    # 197 - Intelligenza sociale (Daniel Goleman): overlapping minds Venn + neural bridge
    if book_id == 197:
        return wrap_svg(f'''
          <circle cx="136" cy="180" r="84" fill="{t}" fill-opacity="0.06" stroke="{t}" stroke-width="3"/>
          <circle cx="224" cy="180" r="84" fill="{a}" fill-opacity="0.14" stroke="{a}" stroke-width="3"/>
          <path d="M180 107 A84 84 0 0 1 180 253 A84 84 0 0 1 180 107 Z" fill="{a}" opacity="0.28"/>
          <path d="M114 156 Q180 120 246 156" stroke="{t}" stroke-width="2" stroke-linecap="round" opacity="0.72"/>
          <path d="M114 204 Q180 240 246 204" stroke="{t}" stroke-width="2" stroke-linecap="round" opacity="0.72"/>
          <circle cx="114" cy="180" r="9" fill="{t}"/>
          <circle cx="246" cy="180" r="9" fill="{a}"/>
          <line x1="123" y1="180" x2="237" y2="180" stroke="{t}" stroke-width="2" stroke-dasharray="4 5" opacity="0.7"/>
          <polygon points="180,162 198,180 180,198 162,180" fill="{t}"/>
          <circle cx="180" cy="180" r="6" fill="{a}"/>
        ''')

    # 198 - L'effetto Lucifero (Philip Zimbardo): dramatic half-light / half-shadow split circle mask
    if book_id == 198:
        return wrap_svg(f'''
          <circle cx="180" cy="180" r="120" stroke="{t}" stroke-width="1.4" stroke-dasharray="3 7" opacity="0.34"/>
          <path d="M180 80 A100 100 0 0 0 180 280 Z" fill="{t}" opacity="0.92"/>
          <path d="M180 80 A100 100 0 0 1 180 280 Z" fill="{a}" opacity="0.88"/>
          <circle cx="144" cy="158" r="12" fill="{b}"/>
          <circle cx="216" cy="158" r="12" fill="{t}"/>
          <line x1="180" y1="60" x2="180" y2="300" stroke="{b}" stroke-width="4"/>
          <path d="M138 220 Q180 240 180 220" stroke="{b}" stroke-width="3" stroke-linecap="round" fill="none"/>
          <path d="M180 228 Q206 208 224 228" stroke="{t}" stroke-width="3" stroke-linecap="round" fill="none"/>
        ''')

    # 199 - Scarcity (Mullainathan & Shafir): constricting tunnel aperture focusing on one dot
    if book_id == 199:
        rects = []
        for i in range(6):
            pad = 44 + i * 21
            size = 360 - 2 * pad
            stroke = a if i >= 4 else t
            op = 0.24 + i * 0.14
            sw = 1.6 + i * 0.45
            rects.append(
                f'<rect x="{pad}" y="{pad}" width="{size}" height="{size}" rx="{8 + i*2}" '
                f'stroke="{stroke}" stroke-width="{sw:.2f}" opacity="{op:.2f}"/>'
            )
        return wrap_svg(
            "".join(rects)
            + f'''
          <line x1="44" y1="44" x2="149" y2="149" stroke="{t}" stroke-width="1.2" opacity="0.28"/>
          <line x1="316" y1="44" x2="211" y2="149" stroke="{t}" stroke-width="1.2" opacity="0.28"/>
          <line x1="44" y1="316" x2="149" y2="211" stroke="{t}" stroke-width="1.2" opacity="0.28"/>
          <line x1="316" y1="316" x2="211" y2="211" stroke="{t}" stroke-width="1.2" opacity="0.28"/>
          <circle cx="180" cy="180" r="14" fill="{a}"/>
          <circle cx="180" cy="180" r="5" fill="{t}"/>
        '''
        )

    # 200 - Daring Greatly (Brené Brown): arena from above with bold lone figure in center
    if book_id == 200:
        return wrap_svg(f'''
          <circle cx="180" cy="180" r="132" stroke="{t}" stroke-width="1.6" stroke-dasharray="10 8" opacity="0.34"/>
          <circle cx="180" cy="180" r="108" stroke="{t}" stroke-width="2" stroke-dasharray="6 7" opacity="0.48"/>
          <circle cx="180" cy="180" r="82" stroke="{a}" stroke-width="2.4" opacity="0.72"/>
          <circle cx="180" cy="180" r="54" fill="{a}" fill-opacity="0.18" stroke="{t}" stroke-width="2.8"/>
          <line x1="180" y1="40" x2="180" y2="122" stroke="{t}" stroke-width="1.4" opacity="0.36"/>
          <line x1="180" y1="238" x2="180" y2="320" stroke="{t}" stroke-width="1.4" opacity="0.36"/>
          <line x1="40" y1="180" x2="122" y2="180" stroke="{t}" stroke-width="1.4" opacity="0.36"/>
          <line x1="238" y1="180" x2="320" y2="180" stroke="{t}" stroke-width="1.4" opacity="0.36"/>
          <polygon points="180,148 212,180 180,212 148,180" fill="{t}"/>
          <circle cx="180" cy="180" r="10" fill="{a}"/>
        ''')

    # 201 - Die with Zero / I soldi fanno la felicità (Bill Perkins): hourglass + life curve to zero
    if book_id == 201:
        return wrap_svg(f'''
          <line x1="114" y1="68" x2="246" y2="68" stroke="{t}" stroke-width="4" stroke-linecap="round"/>
          <line x1="114" y1="292" x2="246" y2="292" stroke="{t}" stroke-width="4" stroke-linecap="round"/>
          <path d="M126 68 C126 138, 174 166, 180 180 C186 166, 234 138, 234 68" stroke="{t}" stroke-width="2.6" fill="none"/>
          <path d="M126 292 C126 222, 174 194, 180 180 C186 194, 234 222, 234 292" stroke="{t}" stroke-width="2.6" fill="none"/>
          <polygon points="146,108 214,108 180,166" fill="{a}" opacity="0.88"/>
          <line x1="180" y1="176" x2="180" y2="250" stroke="{a}" stroke-width="2.2" stroke-dasharray="3 6"/>
          <path d="M140 288 C154 242, 206 242, 220 288 Z" fill="{a}" opacity="0.45"/>
          <circle cx="180" cy="292" r="7" fill="{a}"/>
          <line x1="68" y1="180" x2="112" y2="180" stroke="{a}" stroke-width="1.6" opacity="0.5"/>
          <line x1="248" y1="180" x2="292" y2="180" stroke="{a}" stroke-width="1.6" opacity="0.5"/>
        ''')

    # 202 - Un passo avanti a Wall Street (Peter Lynch): magnifying glass over growth line
    if book_id == 202:
        return wrap_svg(f'''
          <circle cx="158" cy="158" r="88" fill="{a}" fill-opacity="0.1" stroke="{t}" stroke-width="4"/>
          <circle cx="158" cy="158" r="72" stroke="{a}" stroke-width="1.4" opacity="0.55"/>
          <polyline points="98,196 130,170 156,184 202,118" stroke="{a}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
          <polyline points="184,118 204,116 202,136" stroke="{t}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="98" cy="196" r="5" fill="{t}"/>
          <circle cx="130" cy="170" r="5" fill="{t}"/>
          <circle cx="156" cy="184" r="5" fill="{t}"/>
          <line x1="221" y1="221" x2="288" y2="288" stroke="{a}" stroke-width="12" stroke-linecap="round"/>
          <line x1="221" y1="221" x2="288" y2="288" stroke="{t}" stroke-width="3" stroke-linecap="round"/>
        ''')

    # 203 - The Millionaire Next Door (Stanley & Danko): humble house concealing golden diamond
    if book_id == 203:
        return wrap_svg(f'''
          <line x1="56" y1="278" x2="304" y2="278" stroke="{t}" stroke-width="2.2" opacity="0.48"/>
          <polygon points="180,76 74,162 286,162" fill="{b}" stroke="{t}" stroke-width="3.4" stroke-linejoin="round"/>
          <rect x="98" y="162" width="164" height="116" fill="{b}" stroke="{t}" stroke-width="3.2"/>
          <rect x="160" y="220" width="40" height="58" stroke="{t}" stroke-width="2.4" opacity="0.68"/>
          <polygon points="180,104 208,144 180,184 152,144" fill="{a}" stroke="{t}" stroke-width="2.2" stroke-linejoin="round"/>
          <polygon points="180,104 194,144 180,184 166,144" fill="{t}" opacity="0.22"/>
          <circle cx="128" cy="202" r="8" stroke="{a}" stroke-width="2"/>
          <circle cx="232" cy="202" r="8" stroke="{a}" stroke-width="2"/>
        ''')

    # 204 - Same as Ever (Morgan Housel): timeless compass rose over changing wave
    if book_id == 204:
        return wrap_svg(f'''
          <circle cx="180" cy="176" r="110" stroke="{t}" stroke-width="2.8"/>
          <circle cx="180" cy="176" r="94" stroke="{a}" stroke-width="1.4" stroke-dasharray="3 7" opacity="0.72"/>
          <line x1="180" y1="48" x2="180" y2="74" stroke="{a}" stroke-width="3" stroke-linecap="round"/>
          <line x1="180" y1="278" x2="180" y2="304" stroke="{t}" stroke-width="2" stroke-linecap="round" opacity="0.5"/>
          <line x1="52" y1="176" x2="78" y2="176" stroke="{t}" stroke-width="2" stroke-linecap="round" opacity="0.5"/>
          <line x1="282" y1="176" x2="308" y2="176" stroke="{t}" stroke-width="2" stroke-linecap="round" opacity="0.5"/>
          <polygon points="180,92 200,176 180,192 160,176" fill="{a}"/>
          <polygon points="180,260 200,176 180,160 160,176" fill="{t}" opacity="0.88"/>
          <circle cx="180" cy="176" r="10" fill="{b}" stroke="{t}" stroke-width="2.6"/>
          <path d="M52 296 Q98 274 144 296 T236 296 T308 296" stroke="{a}" stroke-width="2.2" fill="none" opacity="0.7"/>
        ''')

    # 205 - L'ego è il nemico (Ryan Holiday): shattered crown / mask above grounded column base
    if book_id == 205:
        return wrap_svg(f'''
          <rect x="116" y="254" width="128" height="24" rx="3" fill="{t}" opacity="0.88"/>
          <rect x="132" y="218" width="96" height="36" fill="{b}" stroke="{t}" stroke-width="2.8"/>
          <polygon points="122,196 170,136 176,196" fill="{t}" opacity="0.85"/>
          <polygon points="184,196 196,120 240,176 226,196" fill="{a}" opacity="0.9"/>
          <polygon points="154,118 182,76 192,108" fill="{a}" stroke="{t}" stroke-width="1.6"/>
          <polygon points="210,114 236,88 228,128" fill="{t}" opacity="0.65"/>
          <line x1="94" y1="208" x2="266" y2="146" stroke="{a}" stroke-width="2.4" stroke-dasharray="5 6" opacity="0.85"/>
          <circle cx="116" cy="126" r="5" fill="{t}" opacity="0.5"/>
          <circle cx="252" cy="108" r="6" fill="{a}"/>
        ''')

    # 206 - Mastery (Robert Greene): ascending geometric spiral converging on star center
    if book_id == 206:
        pts = []
        steps = 160
        for i in range(steps + 1):
            frac = i / steps
            ang = frac * 5.2 * math.pi - math.pi / 2
            r = 122 * (1 - frac * 0.88)
            x = 180 + r * math.cos(ang)
            y = 180 + r * math.sin(ang)
            pts.append(f"{x:.1f},{y:.1f}")
        return wrap_svg(f'''
          <circle cx="180" cy="180" r="126" stroke="{t}" stroke-width="1.2" opacity="0.22"/>
          <line x1="180" y1="44" x2="180" y2="316" stroke="{t}" stroke-width="1" opacity="0.18"/>
          <line x1="44" y1="180" x2="316" y2="180" stroke="{t}" stroke-width="1" opacity="0.18"/>
          <polyline points="{' '.join(pts)}" stroke="{t}" stroke-width="3" stroke-linecap="round" fill="none" opacity="0.88"/>
          <circle cx="180" cy="180" r="18" fill="{a}" opacity="0.28"/>
          <polygon points="180,158 186,174 202,180 186,186 180,202 174,186 158,180 174,174" fill="{a}" stroke="{t}" stroke-width="1.6"/>
          <circle cx="180" cy="58" r="6" fill="{t}"/>
        ''')

    # 207 - Come ottenere il meglio da sé e dagli altri (Anthony Robbins): soaring peak & inner flame
    if book_id == 207:
        return wrap_svg(f'''
          <circle cx="180" cy="186" r="122" stroke="{t}" stroke-width="1.4" opacity="0.22"/>
          <polyline points="68,266 140,148 180,200 220,148 292,266" stroke="{t}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
          <path d="M180 68 C214 114, 212 162, 180 190 C148 162, 146 114, 180 68 Z" fill="{a}" stroke="{t}" stroke-width="2.4" stroke-linejoin="round"/>
          <path d="M180 112 C196 138, 196 164, 180 180 C164 164, 164 138, 180 112 Z" fill="{t}"/>
          <line x1="60" y1="266" x2="300" y2="266" stroke="{a}" stroke-width="3.2" stroke-linecap="round"/>
          <circle cx="180" cy="236" r="7" fill="{a}"/>
        ''')

    # 208 - 12 regole per la vita (Jordan B. Peterson): 12 radial ticks balancing equilibrium bar
    if book_id == 208:
        ticks = []
        for i in range(12):
            ang = math.radians(i * 30 - 90)
            r1 = 100
            r2 = 122 if i % 3 == 0 else 114
            x1 = 180 + r1 * math.cos(ang)
            y1 = 180 + r1 * math.sin(ang)
            x2 = 180 + r2 * math.cos(ang)
            y2 = 180 + r2 * math.sin(ang)
            sw = 3.8 if i % 3 == 0 else 2.2
            col = a if i % 3 == 0 else t
            ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>')
        return wrap_svg(
            f'<circle cx="180" cy="180" r="88" stroke="{t}" stroke-width="2" opacity="0.5"/>'
            + "".join(ticks)
            + f'''
          <line x1="112" y1="180" x2="248" y2="180" stroke="{t}" stroke-width="4" stroke-linecap="round"/>
          <circle cx="112" cy="180" r="10" fill="{t}"/>
          <circle cx="248" cy="180" r="10" fill="{a}"/>
          <polygon points="180,152 198,180 180,208 162,180" fill="{a}" stroke="{t}" stroke-width="2"/>
          <line x1="180" y1="180" x2="180" y2="254" stroke="{t}" stroke-width="2.6" stroke-linecap="round"/>
          <line x1="148" y1="254" x2="212" y2="254" stroke="{a}" stroke-width="3.2" stroke-linecap="round"/>
        '''
        )

    # 209 - Slow Productivity (Cal Newport): calm mountain peaks + serene descending sun/drop
    if book_id == 209:
        return wrap_svg(f'''
          <circle cx="180" cy="180" r="126" stroke="{t}" stroke-width="1.4" opacity="0.22"/>
          <circle cx="180" cy="112" r="24" fill="{a}" stroke="{t}" stroke-width="2"/>
          <path d="M64 238 L142 142 L202 212 L242 162 L298 238 Z" fill="{b}" stroke="{t}" stroke-width="3" stroke-linejoin="round"/>
          <path d="M142 142 L170 238 L64 238 Z" fill="{t}" opacity="0.08"/>
          <line x1="56" y1="238" x2="304" y2="238" stroke="{a}" stroke-width="3" stroke-linecap="round"/>
          <line x1="96" y1="262" x2="264" y2="262" stroke="{t}" stroke-width="1.6" opacity="0.4" stroke-linecap="round"/>
          <line x1="136" y1="282" x2="224" y2="282" stroke="{t}" stroke-width="1.4" opacity="0.26" stroke-linecap="round"/>
          <circle cx="180" cy="162" r="5" fill="{a}"/>
        ''')

    # 210 - Il metodo Bullet Journal (Ryder Carroll): dot grid page + bullet glyphs + diagonal pen
    if book_id == 210:
        dots = []
        for r in range(6):
            for c in range(5):
                x = 104 + c * 28
                y = 100 + r * 30
                if c == 0 and r in (0, 2, 4):
                    continue
                dots.append(f'<circle cx="{x}" cy="{y}" r="2.1" fill="{t}" opacity="0.34"/>')
        return wrap_svg(
            f'<rect x="80" y="64" width="176" height="232" rx="8" fill="{b}" stroke="{t}" stroke-width="3"/>'
            + "".join(dots)
            + f'''
          <circle cx="104" cy="100" r="6" fill="{a}"/>
          <line x1="126" y1="100" x2="218" y2="100" stroke="{t}" stroke-width="3" stroke-linecap="round"/>
          <circle cx="104" cy="160" r="6" stroke="{t}" stroke-width="2.6"/>
          <line x1="126" y1="160" x2="206" y2="160" stroke="{t}" stroke-width="2.4" stroke-linecap="round" opacity="0.72"/>
          <line x1="98" y1="220" x2="110" y2="220" stroke="{a}" stroke-width="3" stroke-linecap="round"/>
          <line x1="126" y1="220" x2="196" y2="220" stroke="{a}" stroke-width="2.6" stroke-linecap="round"/>
          <g transform="rotate(28 274 188)">
            <rect x="266" y="88" width="16" height="176" rx="6" fill="{a}" stroke="{t}" stroke-width="2"/>
            <polygon points="266,264 282,264 274,288" fill="{t}"/>
          </g>
        '''
        )

    # 211 - A Mind for Numbers (Barbara Oakley): neural hexagon cube network
    if book_id == 211:
        pts = [(180, 74), (272, 128), (272, 232), (180, 286), (88, 232), (88, 128)]
        edges = [
            f'<line x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[(i+1)%6][0]}" y2="{pts[(i+1)%6][1]}" stroke="{t}" stroke-width="2.2" opacity="0.65"/>'
            for i in range(6)
        ]
        spokes = [
            f'<line x1="180" y1="180" x2="{px}" y2="{py}" stroke="{a if i % 2 == 0 else t}" stroke-width="2.4" opacity="0.82"/>'
            for i, (px, py) in enumerate(pts)
        ]
        chords = [
            f'<line x1="{pts[0][0]}" y1="{pts[0][1]}" x2="{pts[2][0]}" y2="{pts[2][1]}" stroke="{a}" stroke-width="1.6" opacity="0.45"/>',
            f'<line x1="{pts[2][0]}" y1="{pts[2][1]}" x2="{pts[4][0]}" y2="{pts[4][1]}" stroke="{a}" stroke-width="1.6" opacity="0.45"/>',
            f'<line x1="{pts[4][0]}" y1="{pts[4][1]}" x2="{pts[0][0]}" y2="{pts[0][1]}" stroke="{a}" stroke-width="1.6" opacity="0.45"/>',
        ]
        nodes = [
            f'<circle cx="{px}" cy="{py}" r="11" fill="{a if i % 2 == 0 else b}" stroke="{t}" stroke-width="2.6"/>'
            for i, (px, py) in enumerate(pts)
        ]
        return wrap_svg(
            "".join(chords)
            + "".join(edges)
            + "".join(spokes)
            + "".join(nodes)
            + f'<circle cx="180" cy="180" r="20" fill="{t}"/>'
            + f'<circle cx="180" cy="180" r="9" fill="{a}"/>'
        )

    # 212 - Scrum (Jeff Sutherland): triple sweeping sprint arrows around split dial
    if book_id == 212:
        return wrap_svg(f'''
          <circle cx="180" cy="180" r="126" stroke="{t}" stroke-width="1.2" opacity="0.22"/>
          <path d="M180 76 A104 104 0 0 1 278 144" stroke="{a}" stroke-width="10" stroke-linecap="round" fill="none"/>
          <polyline points="256,126 280,148 250,158" stroke="{t}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
          <path d="M270 232 A104 104 0 0 1 136 274" stroke="{t}" stroke-width="10" stroke-linecap="round" fill="none"/>
          <polyline points="160,264 134,274 148,298" stroke="{a}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
          <path d="M88 214 A104 104 0 0 1 138 86" stroke="{t}" stroke-width="10" stroke-linecap="round" fill="none" opacity="0.76"/>
          <polyline points="116,88 142,84 144,112" stroke="{a}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
          <circle cx="180" cy="180" r="46" stroke="{t}" stroke-width="2.4" stroke-dasharray="4 6"/>
          <path d="M180 134 A46 46 0 0 1 226 180 L180 180 Z" fill="{a}"/>
          <circle cx="180" cy="180" r="8" fill="{t}"/>
        ''')

    # 213 - Noise (Kahneman, Sibony, Sunstein): bullseye target with scattered high-variance dots
    if book_id == 213:
        shots = [
            (132, 108), (228, 98), (112, 198), (254, 174),
            (148, 256), (234, 248), (194, 134), (144, 166),
            (214, 206), (92, 146), (266, 224),
        ]
        dots = "".join(
            f'<circle cx="{sx}" cy="{sy}" r="{6.5 if i % 3 == 0 else 5.2}" fill="{a if i % 2 == 0 else t}" opacity="0.92"/>'
            for i, (sx, sy) in enumerate(shots)
        )
        return wrap_svg(f'''
          <circle cx="180" cy="180" r="126" stroke="{t}" stroke-width="1.8" opacity="0.34"/>
          <circle cx="180" cy="180" r="90" stroke="{t}" stroke-width="2" opacity="0.48"/>
          <circle cx="180" cy="180" r="54" stroke="{a}" stroke-width="2.2" opacity="0.72"/>
          <line x1="180" y1="44" x2="180" y2="316" stroke="{t}" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.28"/>
          <line x1="44" y1="180" x2="316" y2="180" stroke="{t}" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.28"/>
          <circle cx="180" cy="180" r="9" fill="none" stroke="{t}" stroke-width="2.2" opacity="0.8"/>
          {dots}
        ''')

    # 214 - Poor Charlie's Almanack (Charles T. Munger): latticework grid of mental models
    if book_id == 214:
        lines = []
        for i in range(4):
            pos = 108 + i * 48
            lines.append(f'<line x1="{pos}" y1="78" x2="{pos}" y2="282" stroke="{t}" stroke-width="2" opacity="0.62"/>')
            lines.append(f'<line x1="78" y1="{pos}" x2="282" y2="{pos}" stroke="{t}" stroke-width="2" opacity="0.62"/>')
        nodes = []
        for r in range(4):
            for c in range(4):
                x = 108 + c * 48
                y = 108 + r * 48
                col = a if (r + c) % 3 == 0 else t
                rad = 7.5 if (r + c) % 3 == 0 else 4.2
                nodes.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{col}"/>')
        return wrap_svg(
            f'<circle cx="180" cy="180" r="132" stroke="{a}" stroke-width="2.4" opacity="0.82"/>'
            + "".join(lines)
            + "".join(nodes)
            + f'<line x1="108" y1="108" x2="252" y2="252" stroke="{a}" stroke-width="2.4" stroke-dasharray="5 6" opacity="0.85"/>'
        )

    # 215 - The Scout Mindset (Julia Galef): binoculars revealing clear horizon mountain
    if book_id == 215:
        return wrap_svg(f'''
          <circle cx="122" cy="180" r="76" fill="{b}" stroke="{t}" stroke-width="3.6"/>
          <circle cx="238" cy="180" r="76" fill="{b}" stroke="{t}" stroke-width="3.6"/>
          <circle cx="122" cy="180" r="60" stroke="{a}" stroke-width="1.6" opacity="0.65"/>
          <circle cx="238" cy="180" r="60" stroke="{a}" stroke-width="1.6" opacity="0.65"/>
          <rect x="166" y="168" width="28" height="24" rx="4" fill="{a}"/>
          <path d="M74 202 L114 152 L148 190 L166 174 L178 202" stroke="{t}" stroke-width="2.4" fill="none" stroke-linejoin="round"/>
          <path d="M182 202 L212 162 L248 144 L286 202" stroke="{a}" stroke-width="2.6" fill="none" stroke-linejoin="round"/>
          <circle cx="246" cy="154" r="6" fill="{t}"/>
          <line x1="180" y1="84" x2="180" y2="112" stroke="{t}" stroke-width="2" opacity="0.45"/>
          <line x1="180" y1="248" x2="180" y2="276" stroke="{t}" stroke-width="2" opacity="0.45"/>
        ''')

    # 216 - Skin in the Game (Nassim Nicholas Taleb): balanced scales above bisected shield
    if book_id == 216:
        return wrap_svg(f'''
          <line x1="88" y1="108" x2="272" y2="108" stroke="{t}" stroke-width="3.6" stroke-linecap="round"/>
          <circle cx="180" cy="108" r="7" fill="{a}"/>
          <line x1="100" y1="108" x2="80" y2="154" stroke="{t}" stroke-width="1.8"/>
          <line x1="100" y1="108" x2="120" y2="154" stroke="{t}" stroke-width="1.8"/>
          <path d="M74 154 A26 16 0 0 0 126 154 Z" fill="{t}" opacity="0.88"/>
          <line x1="260" y1="108" x2="240" y2="154" stroke="{t}" stroke-width="1.8"/>
          <line x1="260" y1="108" x2="280" y2="154" stroke="{t}" stroke-width="1.8"/>
          <path d="M234 154 A26 16 0 0 0 286 154 Z" fill="{a}" opacity="0.92"/>
          <line x1="180" y1="68" x2="180" y2="108" stroke="{t}" stroke-width="3" stroke-linecap="round"/>
          <path d="M180 144 L238 164 V216 C238 258, 212 284, 180 300 C148 284, 122 258, 122 216 V164 Z" fill="{b}" stroke="{t}" stroke-width="3.2" stroke-linejoin="round"/>
          <path d="M180 144 L238 164 V216 C238 258, 212 284, 180 300 Z" fill="{a}" opacity="0.38"/>
          <line x1="180" y1="144" x2="180" y2="300" stroke="{t}" stroke-width="2.4"/>
          <circle cx="180" cy="212" r="9" fill="{a}" stroke="{t}" stroke-width="2"/>
        ''')

    raise ValueError(f"Missing bespoke SVG for book ID {book_id}")


def build_html(book: dict, cat: dict, svg_markup: str) -> str:
    cat_label = CATEGORY_LABELS.get(cat["slug"], cat["name"].upper())
    title_text = html.escape(book["title"])
    author_text = html.escape(book["author"])
    t_size, t_lh = title_style(book["title"])
    a_size, a_track, a_lh = author_style(book["author"])

    bg = cat["bg"]
    text = cat["text"]
    accent = cat["accent"]

    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8" />
<style>
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  html, body {{
    width: 600px;
    height: 900px;
    overflow: hidden;
    background: {bg};
    color: {text};
    font-family: "Bahnschrift", "Segoe UI", sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .canvas {{
    position: relative;
    width: 600px;
    height: 900px;
    background-color: {bg};
    background-image:
      radial-gradient(ellipse at 50% 34%, rgba(255,255,255,0.065) 0%, transparent 56%),
      radial-gradient(ellipse at 50% 100%, rgba(0,0,0,0.22) 0%, transparent 62%);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    padding: 58px 50px 56px;
  }}
  .grain {{
    position: absolute;
    inset: 0;
    width: 600px;
    height: 900px;
    pointer-events: none;
    opacity: 0.055;
    mix-blend-mode: overlay;
    z-index: 5;
  }}
  .inner-frame {{
    position: absolute;
    inset: 22px;
    border: 1px solid {text};
    opacity: 0.2;
    pointer-events: none;
    z-index: 4;
  }}
  .top-block {{
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    width: 100%;
  }}
  .category {{
    font-family: "Bahnschrift", "Segoe UI", sans-serif;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.34em;
    text-transform: uppercase;
    color: {text};
    opacity: 0.84;
    padding-left: 0.34em;
  }}
  .rule-top {{
    width: 70px;
    height: 1px;
    background: {accent};
    margin: 15px auto 30px;
    opacity: 0.92;
  }}
  .title {{
    font-family: "Garamond", "Georgia", serif;
    font-size: {t_size};
    font-weight: 700;
    line-height: {t_lh};
    letter-spacing: 0.03em;
    text-transform: uppercase;
    color: {text};
    max-width: 492px;
    text-wrap: balance;
  }}
  .art-wrap {{
    position: relative;
    z-index: 2;
    width: 392px;
    height: 392px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .art-wrap svg {{
    width: 100%;
    height: 100%;
    display: block;
  }}
  .bottom-block {{
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    width: 100%;
  }}
  .rule-bottom {{
    width: 44px;
    height: 1px;
    background: {accent};
    margin-bottom: 16px;
    opacity: 0.9;
  }}
  .author {{
    font-family: "Bahnschrift", "Segoe UI", sans-serif;
    font-size: {a_size};
    font-weight: 600;
    letter-spacing: {a_track};
    line-height: {a_lh};
    text-transform: uppercase;
    color: {text};
    max-width: 470px;
    text-wrap: balance;
    padding-left: {a_track};
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="inner-frame"></div>
    <svg class="grain" viewBox="0 0 600 900" xmlns="http://www.w3.org/2000/svg">
      <filter id="paperNoise">
        <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" stitchTiles="stitch" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="600" height="900" filter="url(#paperNoise)" />
    </svg>

    <div class="top-block">
      <div class="category">{cat_label}</div>
      <div class="rule-top"></div>
      <h1 class="title">{title_text}</h1>
    </div>

    <div class="art-wrap">
      {svg_markup}
    </div>

    <div class="bottom-block">
      <div class="rule-bottom"></div>
      <div class="author">{author_text}</div>
    </div>
  </div>
</body>
</html>
'''


def validate_svg(book_id: int, svg_markup: str) -> None:
    root = ET.fromstring(svg_markup)
    for elem in root.iter():
        tag = elem.tag.split("}")[-1].lower()
        if tag == "text":
            raise ValueError(f"Book {book_id}: <text> tag forbidden inside SVG")


def render_one(book: dict, html_path: Path, png_path: Path, webp_path: Path, profile_dir: Path) -> tuple[int, int]:
    profile_dir.mkdir(parents=True, exist_ok=True)
    webp_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(EDGE_EXE),
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--no-first-run",
        "--no-default-browser-check",
        "--window-size=600,900",
        "--force-device-scale-factor=2",
        "--virtual-time-budget=1000",
        f"--user-data-dir={profile_dir}",
        f"--screenshot={png_path}",
        html_path.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode != 0 or not png_path.exists():
        raise RuntimeError(f"Edge failed for book {book['id']}: rc={res.returncode} stderr={res.stderr[:300]}")

    with Image.open(png_path) as im:
        im = im.convert("RGB")
        if im.size != (600, 900):
            im = im.resize((600, 900), Image.Resampling.LANCZOS)
        im.save(webp_path, format="WEBP", quality=88, method=6)

    size_bytes = webp_path.stat().st_size
    if size_bytes <= 4000:
        raise ValueError(f"Book {book['id']}: WebP too small ({size_bytes} bytes)")
    return int(book["id"]), size_bytes


def build_contact_sheet(webp_paths: list[Path], out_path: Path) -> None:
    cols, rows = 6, 6
    tw, th = 240, 360
    pad = 8
    sheet_w = cols * tw + (cols + 1) * pad
    sheet_h = rows * th + (rows + 1) * pad
    sheet = Image.new("RGB", (sheet_w, sheet_h), (18, 18, 22))
    for idx, p in enumerate(webp_paths):
        r, c = divmod(idx, cols)
        with Image.open(p) as im:
            thumb = im.convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        x = pad + c * (tw + pad)
        y = pad + r * (th + pad)
        sheet.paste(thumb, (x, y))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, format="PNG")


def main() -> None:
    t0 = time.time()
    data = json.loads(LIBRERIA_JSON.read_text(encoding="utf-8"))
    cats = {c["slug"]: c for c in data["categories"]}
    books_by_id = {int(b["id"]): b for b in data["books"]}

    target_books = [books_by_id[i] for i in TARGET_IDS]
    assert len(target_books) == 36, f"Expected 36 books, got {len(target_books)}"

    HTML_DIR.mkdir(parents=True, exist_ok=True)
    PNG_DIR.mkdir(parents=True, exist_ok=True)

    jobs = []
    for book in target_books:
        bid = int(book["id"])
        cat = cats[book["category"]]
        svg_markup = get_icon_svg(bid, cat["accent"], cat["text"], cat["bg"])
        validate_svg(bid, svg_markup)
        html_str = build_html(book, cat, svg_markup)
        html_path = HTML_DIR / f"{bid}.html"
        png_path = PNG_DIR / f"{bid}.png"
        webp_path = SENDA_DIR / book["coverPath"]
        html_path.write_text(html_str, encoding="utf-8")
        jobs.append((book, html_path, png_path, webp_path))

    print(f"Validated all 36 SVGs and generated HTML files in {HTML_DIR}")

    worker_q: queue.Queue[int] = queue.Queue()
    for i in range(4):
        worker_q.put(i)

    def task(item):
        idx = worker_q.get()
        try:
            book, hp, pp, wp = item
            profile_dir = SCRATCH_DIR / f"cov-prof-{idx}"
            return render_one(book, hp, pp, wp, profile_dir)
        finally:
            worker_q.put(idx)

    results = {}
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(task, j) for j in jobs]
        for fut in as_completed(futs):
            bid, sz = fut.result()
            results[bid] = sz
            print(f"  Rendered ID {bid}: {sz:,} bytes")

    # Verify all 36 WebPs
    total_bytes = 0
    ordered_webps = []
    for book in target_books:
        bid = int(book["id"])
        wp = SENDA_DIR / book["coverPath"]
        assert wp.exists(), f"Missing {wp}"
        with Image.open(wp) as im:
            assert im.size == (600, 900), f"Bad size {im.size} for {wp}"
        sz = wp.stat().st_size
        assert sz > 4000, f"Too small {sz} for {wp}"
        total_bytes += sz
        ordered_webps.append(wp)

    # Flip hasCover=True ONLY for IDs 181..216
    target_set = set(TARGET_IDS)
    flipped = 0
    for b in data["books"]:
        if int(b["id"]) in target_set:
            b["hasCover"] = True
            flipped += 1
    assert flipped == 36, f"Expected 36 flipped, got {flipped}"
    LIBRERIA_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Contact sheet
    build_contact_sheet(ordered_webps, CONTACT_SHEET)

    elapsed = time.time() - t0
    print(f"DONE: 36 covers generated in {elapsed:.1f}s")
    print(f"Total WebP disk size: {total_bytes:,} bytes ({total_bytes / 1024:.1f} KB, {total_bytes / (1024*1024):.2f} MB)")
    print(f"Contact sheet: {CONTACT_SHEET} ({CONTACT_SHEET.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
