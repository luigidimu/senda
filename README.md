# Senda

Idee brevi dai libri, da leggere in metro e ripassare quando serve. È un'app web che si installa sul telefono: niente registrazione, niente server, i dati restano sul dispositivo.

**[Apri Senda](https://luigidimu.github.io/senda/)**

<p>
  <img src="schermate/senda-storia.webp" width="240" alt="Il lato della storia: un'illustrazione e un breve racconto">
  <img src="schermate/senda-idea.webp" width="240" alt="La stessa scheda girata: l'idea chiave e come usarla">
  <img src="schermate/senda-sentiero.webp" width="240" alt="Il sentiero dei livelli disegnato su una montagna">
</p>

## Cosa c'è dentro

- 216 libri, 1.745 schede illustrate e 14 percorsi a tema, in italiano
- ogni scheda ha due lati: davanti una storia, dietro l'idea e come metterla in pratica
- ripasso a distanza di 1, 3, 7, 14 e 30 giorni
- sessioni da 15 minuti, ascolto a voce, livelli e riepilogo della settimana

## Com'è fatta

HTML, CSS e JavaScript senza framework. Un service worker la fa funzionare anche senza rete, i progressi stanno in `localStorage`. Le schede si scrivono in file di testo e uno script Python le unisce in `libri-it.json`.

| Dove | Cosa |
|---|---|
| `app.js`, `home.js`, `pertee.js` | schermate, Home e feed personalizzato |
| `livelli.js`, `riepilogo.js` | sentiero, punti e riepilogo settimanale |
| `strumenti.js`, `scene.js`, `effetti.js` | sessioni e ascolto, illustrazioni animate, suoni |
| `dati/` | schede, copertine e script che generano i JSON |

Per provarla in locale: `python -m http.server` nella cartella, poi `http://localhost:8000`.

## Chi ha fatto cosa

L'ho costruita con due agenti AI. Claude ha scritto codice e testi delle schede, Antigravity copertine, illustrazioni e alcune versioni dell'interfaccia. Io ho deciso obiettivo e priorità, provato ogni versione e detto diversi no. La sto usando per quattro settimane prima di proporla ad altri.

## Diritti

© 2026 Luigi Di Muzio. **Tutti i diritti riservati.** Il codice è pubblico per essere letto: per copiarlo o riusare schede e illustrazioni serve il mio permesso. Dettagli e materiali di terzi in [LICENSE](LICENSE).
