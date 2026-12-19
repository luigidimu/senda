"""Aggiunge a dati/libreria.json le categorie 10-18 e i loro 90 libri (senza copertina: hasCover=false).
I colori di categoria seguono l'angolo aureo (137,5°) come dati/palette-aurea.py. Si lancia una volta sola."""
import json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from importlib.machinery import SourceFileLoader
pa = SourceFileLoader('pa', os.path.join(os.path.dirname(__file__), 'palette-aurea.py')).load_module()
P = os.path.join(os.path.dirname(__file__), 'libreria.json')
L = json.load(open(P, encoding='utf-8'))
if any(c['slug'].startswith('10-') for c in L['categories']): sys.exit('già aggiunte')
CAT = [('10-leadership', 'Leadership'), ('11-business', 'Business'), ('12-creativita', 'Creatività'), ('13-salute', 'Salute'),
       ('14-filosofia', 'Filosofia'), ('15-storia', 'Storia e mondo'), ('16-scienza', 'Scienza'),
       ('17-scrittura', 'Scrittura e memoria'), ('18-biografie', 'Biografie')]
h = 20.0
for slug, nome in CAT:
    L['categories'].append({'slug': slug, 'folder': slug, 'name': nome,
        'bg': pa.oklch_hex(0.40, 0.085, h), 'accent': pa.oklch_hex(0.76, 0.13, (h + pa.GA) % 360),
        'text': pa.oklch_hex(0.965, 0.012, h)})
    h = (h + pa.GA) % 360
LIBRI = json.load(open(os.path.join(os.path.dirname(__file__), 'libri-nuovi.json'), encoding='utf-8'))
def slugify(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:48].strip('-')
nid = max(b['id'] for b in L['books']) + 1
for (slug, _), libri in zip(CAT, LIBRI):
    for titolo, autore, somm in libri:
        L['books'].append({'id': nid, 'category': slug, 'title': titolo, 'author': autore, 'summary': somm,
            'starterPack': False, 'hasCover': False, 'coverPath': f'covers/{slug}/{slugify(titolo)}.webp'})
        nid += 1
json.dump(L, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(len(L['categories']), 'categorie,', len(L['books']), 'libri')
