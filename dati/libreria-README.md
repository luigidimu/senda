# Libreria Visiva — Starter Pack per App

Pacchetto leggero pronto per l'integrazione in app (Web, React/Next.js, Mobile, Flutter, ecc.).

## Contenuto dell'archivio
- `books.json` — metadati completi delle **9 categorie** e dei **90 libri** (`5` con copertina già generata, `85` in arrivo negli stessi percorsi `coverPath`).
- `covers/<categoria>/<slug>.webp` — copertine editoriali ottimizzate (`600×900` px, rapporto **2:3**, formato WebP leggero).

## Schema di `books.json`
```json
{
  "categories": [
    {
      "slug": "04-abitudini",
      "folder": "04-abitudini",
      "name": "Abitudini",
      "bg": "#1F4E46",
      "accent": "#E09F3E",
      "text": "#F5F2EB"
    }
  ],
  "books": [
    {
      "id": 31,
      "category": "04-abitudini",
      "title": "Piccole abitudini per grandi cambiamenti",
      "author": "James Clear",
      "summary": "...",
      "starterPack": true,
      "hasCover": true,
      "coverPath": "covers/04-abitudini/atomic-habits.webp"
    }
  ]
}
```

## Note per l'integrazione UI
- Usa `hasCover` per decidere se renderizzare `<img src="{book.coverPath}">` oppure una card placeholder tipografica con i colori `bg`, `accent` e `text` della categoria corrispondente.
- Rapporto consigliato per i contenitori copertina: `aspect-ratio: 2 / 3`.
- Quando verranno generate le restanti 85 copertine, manterranno esattamente la stessa struttura `covers/<categoria>/<slug>.webp` e lo stesso schema JSON.

## Palette categorie
- `01-comunicazione` — **Comunicazione** (`bg: #1E3A5F`, `accent: #D96B43`, `text: #F6F2EA`)
- `02-relazioni` — **Come trattare gli altri** (`bg: #B8503A`, `accent: #1E242B`, `text: #F7F3EC`)
- `03-persuasione` — **Persuasione** (`bg: #6E1F2D`, `accent: #C89B3C`, `text: #F4EFE6`)
- `04-abitudini` — **Abitudini** (`bg: #1F4E46`, `accent: #E09F3E`, `text: #F5F2EB`)
- `05-psicologia` — **Psicologia** (`bg: #2D2A4A`, `accent: #E07A5F`, `text: #F5F3EE`)
- `06-finanza` — **Finanza** (`bg: #162A3A`, `accent: #C59B43`, `text: #F6F3EB`)
- `07-crescita-personale` — **Crescita personale** (`bg: #3E5641`, `accent: #D4A03D`, `text: #F6F3EC`)
- `08-produttivita` — **Produttività e Focus** (`bg: #252A30`, `accent: #D95D39`, `text: #F4F4F0`)
- `09-pensiero-critico` — **Pensiero Critico e Strategia** (`bg: #1A4B5C`, `accent: #D9A441`, `text: #F5F3EC`)
