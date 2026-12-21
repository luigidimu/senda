// Rete prima, cache come riserva: in metro senza campo l'app funziona lo stesso.
const CACHE = 'senda-v25';
const FILE = [
  './', 'index.html', 'style.css', 'strumenti.css', 'scene.css', 'riepilogo.css', 'effetti.css', 'pertee.css', 'app.js', 'i18n.js', 'livelli.js', 'home.js', 'strumenti.js', 'scene.js', 'riepilogo.js', 'effetti.js', 'pertee.js', 'libri-it.json', 'percorsi-it.json', 'manifest.json', 'icon-192.png', 'icon-512.png',
  'assets/fonts/lora-italic-latin-ext.woff2', 'assets/fonts/lora-italic-latin.woff2',
  'assets/fonts/lora-latin-ext.woff2', 'assets/fonts/lora-latin.woff2',
  'assets/fonts/source-sans-3-latin-ext.woff2', 'assets/fonts/source-sans-3-latin.woff2',
  ...['gira', 'tocco', 'salva', 'sessione', 'festa', 'livello', 'passo', 'brillio'].map((n) => `assets/suoni/${n}.mp3`),
];

self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILE))); self.skipWaiting(); });
self.addEventListener('activate', (e) => e.waitUntil(
  caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim())
));
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    fetch(e.request)
      .then((r) => { const copia = r.clone(); caches.open(CACHE).then((c) => c.put(e.request, copia)); return r; })
      .catch(() => caches.match(e.request, { ignoreSearch: true }))
  );
});
