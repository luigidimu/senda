# Senda

Idee brevi dai libri, da scorrere, salvare e ripassare, con livelli e tracker delle attività.
App web installabile (PWA): nessun server, i dati di chi la usa restano sul suo telefono.

- `index.html`, `app.js`, `livelli.js`, `i18n.js`, `style.css`: l'app
- `libri-<lingua>.json`: le schede, generate da `python dati/unisci.py`
- `dati/libreria.json` + `covers/`: titoli, categorie, colori e copertine
- `dati/<lingua>/*.json`: le schede scritte per ogni libro
