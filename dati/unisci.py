"""Costruisce libri-<lingua>.json unendo:
- dati/libreria.json  (pacchetto "Libreria visiva": titoli, autori, categorie, colori, copertine)
- dati/<lingua>/*.json (le schede, agganciate al pacchetto con "idLibreria")
Uso, dalla cartella senda:  python dati/unisci.py
Quando arrivano copertine nuove: copiale in covers/<categoria>/<slug>.webp, aggiorna dati/libreria.json e rilancia."""
import json, glob, os

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
lib = json.load(open(os.path.join(QUI, 'libreria.json'), encoding='utf-8'))
categorie = {c['slug']: c for c in lib['categories']}
libri_pack = {b['id']: b for b in lib['books']}

# controllo copertine: hasCover e file presente devono coincidere
for b in lib['books']:
    esiste = os.path.exists(os.path.join(RADICE, b['coverPath']))
    if b['hasCover'] and not esiste:
        print(f"ATTENZIONE: hasCover=true ma manca {b['coverPath']}")
    if esiste and not b['hasCover']:
        print(f"Nota: {b['coverPath']} c'è già ma hasCover è false (resta il placeholder)")

# illustrazioni delle schede: dati/immagini.json ("idLibreria|titolo" -> percorso). Sta fuori da dati/<lingua>/
# perché da_testo.py riscrive quei json e cancellerebbe il campo. Vince l'immagine scritta nella scheda, se c'è.
P_IMM = os.path.join(QUI, 'immagini.json')
immagini = json.load(open(P_IMM, encoding='utf-8')) if os.path.exists(P_IMM) else {}

for cartella in sorted(glob.glob(os.path.join(QUI, '*', ''))):
    lingua = os.path.basename(os.path.dirname(cartella))
    if len(lingua) != 2:  # solo cartelle lingua (it, en...); dati/testi/ contiene le bozze in testo
        continue
    usati, out = set(), []
    for f in sorted(glob.glob(os.path.join(cartella, '*.json'))):
        for l in json.load(open(f, encoding='utf-8')):
            p = libri_pack[l['idLibreria']]
            assert p['id'] not in usati, ('libro doppio', p['title'])
            assert l['schede'] and all(s.get('titolo') and s.get('testo') for s in l['schede']), p['title']
            usati.add(p['id'])
            for sc in l['schede']:
                im = sc.get('immagine') or immagini.get(f"{p['id']}|{sc['titolo']}", '')
                if im and os.path.exists(os.path.join(RADICE, im)): sc['immagine'] = im
                elif im: print(f"ATTENZIONE: manca l'immagine {im}"); sc.pop('immagine', None)
            c = categorie[p['category']]
            out.append({
                'id': p['id'], 'lingua': lingua,
                # per l'italiano titolo e autore vengono dal pacchetto; per le altre lingue restano quelli tradotti
                'libro': p['title'] if lingua == 'it' else l['libro'],
                'autore': p['author'] if lingua == 'it' else l['autore'],
                'sommario': p.get('summary', '') if lingua == 'it' else l.get('sommario', ''),
                'categoria': c['name'] if lingua == 'it' else l['categoria'], 'cat': c['slug'],
                'colori': {'bg': c['bg'], 'accent': c.get('uiAccent', c['accent']), 'coverAccent': c['accent'], 'text': c['text']},
                'starterPack': bool(p.get('starterPack', False)),
                'copertina': p['coverPath'] if p['hasCover'] else '',
                'schede': l['schede'],
            })
    out.sort(key=lambda l: l['id'])
    json.dump(out, open(os.path.join(RADICE, f'libri-{lingua}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    mancanti = [p['title'] for i, p in libri_pack.items() if i not in usati]
    print(f"{lingua}: {len(out)} libri, {sum(len(l['schede']) for l in out)} schede, "
          f"{sum(1 for l in out if l['copertina'])} con copertina, "
          f"{sum(1 for l in out for x in l['schede'] if x.get('immagine'))} schede illustrate" + (f"; senza schede: {mancanti}" if mancanti else ''))
