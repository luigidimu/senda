"""Converte dati/testi/<N-categoria>.txt nel JSON delle schede dati/it/<N-categoria>.json.
Formato:  '@ <id libreria>' apre un libro; 'tema | titolo' apre una scheda; righe 'S ' storia, 'I ' idea chiave, 'P ' in pratica."""
import json, os, sys, glob
QUI = os.path.dirname(os.path.abspath(__file__))
lib = json.load(open(os.path.join(QUI, 'libreria.json'), encoding='utf-8'))
libri = {b['id']: b for b in lib['books']}; cat = {c['slug']: c['name'] for c in lib['categories']}
for f in sys.argv[1:] or sorted(glob.glob(os.path.join(QUI, 'testi', '*.txt'))):
    out, s = [], None
    for n, riga in enumerate(open(f, encoding='utf-8'), 1):
        riga = riga.strip()
        if not riga: continue
        if riga.startswith('@'):
            b = libri[int(riga[1:])]
            out.append({'idLibreria': b['id'], 'categoria': cat[b['category']], 'libro': b['title'], 'autore': b['author'], 'schede': []})
        elif riga[:2] in ('S ', 'I ', 'P '):
            s[{'S ': 'storia', 'I ': 'testo', 'P ': 'pratica'}[riga[:2]]] = riga[2:].strip()
        elif '|' in riga:
            tema, tit = [x.strip() for x in riga.split('|', 1)]
            s = {'tema': tema, 'titolo': tit}; out[-1]['schede'].append(s)
        else: sys.exit(f'{f}:{n} riga non riconosciuta: {riga[:60]}')
    for l in out:
        for s in l['schede']:
            assert all(s.get(k) for k in ('storia', 'testo', 'pratica')), (l['libro'], s['titolo'])
            assert '—' not in s['storia'] + s['testo'] + s['pratica'], ('lineetta', s['titolo'])
    dest = os.path.join(QUI, 'it', os.path.basename(f)[:-4] + '.json')
    json.dump(out, open(dest, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(os.path.basename(dest), len(out), 'libri', sum(len(l['schede']) for l in out), 'schede')
