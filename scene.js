// Illustrazioni animate: quando una scheda con immagine si avvicina, il WebP lascia il posto allo stesso disegno in SVG
// (storie/<categoria>/<nome>.svg, da dati/esporta_svg.py). I pezzi entrano uno dopo l'altro, le linee si disegnano,
// poi qualche elemento galleggia o respira finché la scheda resta davanti. Con «riduci movimento» resta il WebP fermo.
(() => {
  const feed = $('#feed'); if (!feed) return;
  const cache = new Map();
  const svgDi = (src) => {
    if (!cache.has(src)) cache.set(src, fetch(src).then((r) => (r.ok ? r.text() : null)).catch(() => null));
    return cache.get(src);
  };
  const NS = 'http://www.w3.org/2000/svg';
  const SALTA = new Set(['defs', 'style', 'title', 'desc', 'filter', 'lineargradient', 'radialgradient', 'clippath', 'mask', 'pattern']);

  function prepara(box, testo) {
    const t = document.createElement('template'); t.innerHTML = testo.trim();
    const svg = t.content.firstElementChild;
    if (!svg || svg.tagName.toLowerCase() !== 'svg') return;
    svg.setAttribute('aria-hidden', 'true');
    const opera = svg.querySelector('.opera') || svg;
    const pezzi = [...opera.children].filter((e) => !SALTA.has(e.tagName.toLowerCase()));
    const n = pezzi.length;
    // ogni pezzo va in un gruppo nuovo: così l'animazione non tocca opacità e trasformazioni scritte nel disegno
    pezzi.forEach((e, i) => {
      // due gruppi: .pz per l'entrata e i movimenti, .pl per la profondità quando inclini il telefono
      const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'pz');
      const pl = document.createElementNS(NS, 'g'); pl.setAttribute('class', 'pl');
      e.before(g); g.append(pl); pl.append(e);
      g.style.setProperty('--k', n > 32 ? Math.floor((i / n) * 32) : i);
    });
    box.querySelector('img')?.remove();
    box.prepend(svg);
    box.classList.add('viva');
    // dopo l'inserimento si possono misurare lunghezze e ingombri
    svg.querySelectorAll('.pz').forEach((g, i) => {
      const e = g.firstElementChild?.firstElementChild; if (!e) return;
      let bb; try { bb = e.getBBox(); } catch { return; }
      const tag = e.tagName.toLowerCase();
      const stile = getComputedStyle(e);
      const soloLinea = (tag === 'line' || tag === 'polyline' || ((tag === 'path' || tag === 'circle' || tag === 'ellipse' || tag === 'rect') && (e.getAttribute('fill') === 'none')))
        && stile.stroke !== 'none' && !e.getAttribute('stroke-dasharray');
      if (soloLinea && e.getTotalLength) {
        const L = Math.ceil(e.getTotalLength());
        if (L > 12) { e.style.setProperty('--L', L); e.classList.add('traccia'); }
      }
      const grande = bb.width > 560 || bb.height > 330;
      const op = parseFloat(e.getAttribute('opacity') ?? e.getAttribute('fill-opacity') ?? '1');
      if (grande) return; // fasce di pavimento e sfondi restano fermi
      g.firstElementChild.style.setProperty('--d', (0.3 + 0.7 * (i / Math.max(1, n - 1))).toFixed(2)); // dietro poco, davanti di più
      if (tag === 'circle' && op < 0.5 && bb.width > 40) g.classList.add('respira');
      else if (n <= 32 && i % 3 === 1 && bb.width < 300) g.classList.add('galleggia');
      g.style.setProperty('--r', ((i * 137.508) % 360).toFixed(0)); // sfasa i movimenti con l'angolo aureo
    });
  }

  const davanti = new IntersectionObserver((voci) => {
    for (const v of voci) {
      const box = v.target;
      box.classList.toggle('visibile', v.isIntersecting);
      if (v.isIntersecting) box.classList.add('gioca');
    }
  }, { root: feed, threshold: 0.45 });

  const vicino = new IntersectionObserver((voci) => {
    for (const v of voci) {
      if (!v.isIntersecting) continue;
      const box = v.target; vicino.unobserve(box);
      const img = box.querySelector('img'); if (!img) continue;
      const src = img.getAttribute('src').replace(/\.webp$/, '.svg');
      svgDi(src).then((testo) => { if (testo && box.isConnected) { prepara(box, testo); davanti.observe(box); } });
    }
  }, { root: feed, rootMargin: '120% 0px' });

  const guarda = (radice) => {
    if (riduciMovimento()) return;
    radice.querySelectorAll?.('.storia-ill:not(.viva)').forEach((b) => vicino.observe(b));
  };
  // profondità: inclinando il telefono i pezzi davanti si spostano più di quelli dietro. Il centro segue piano
  // l'inclinazione con cui tieni il telefono, così funziona sdraiati come in piedi.
  let base = null; let meta = { x: 0, y: 0 }; let ora = { x: 0, y: 0 }; let giro = 0;
  const lim = (v) => Math.max(-1, Math.min(1, v));
  const anima = () => {
    ora.x += (meta.x - ora.x) * 0.12; ora.y += (meta.y - ora.y) * 0.12;
    feed.style.setProperty('--tx', ora.x.toFixed(3)); feed.style.setProperty('--ty', ora.y.toFixed(3));
    giro = Math.abs(meta.x - ora.x) + Math.abs(meta.y - ora.y) > 0.002 ? requestAnimationFrame(anima) : 0;
  };
  const muovi = (x, y) => { meta = { x: lim(x), y: lim(y) }; if (!giro) giro = requestAnimationFrame(anima); };
  addEventListener('deviceorientation', (e) => {
    if (e.gamma == null || riduciMovimento() || !$('#v-feed').classList.contains('attiva')) return;
    if (!base) base = { g: e.gamma, b: e.beta };
    base.g += (e.gamma - base.g) * 0.015; base.b += (e.beta - base.b) * 0.015;
    muovi((e.gamma - base.g) / 18, (e.beta - base.b) / 18);
  });
  // su iPhone il giroscopio va chiesto con un tocco
  if (typeof DeviceOrientationEvent !== 'undefined' && typeof DeviceOrientationEvent.requestPermission === 'function') {
    feed.addEventListener('click', () => DeviceOrientationEvent.requestPermission().catch(() => {}), { once: true });
  }
  // al computer: segue il mouse sopra l'illustrazione
  feed.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse' || riduciMovimento()) return;
    const b = e.target.closest?.('.storia-ill'); if (!b) return;
    const r = b.getBoundingClientRect();
    muovi(((e.clientX - r.left) / r.width - 0.5) * 2, ((e.clientY - r.top) / r.height - 0.5) * 2);
  });
  feed.addEventListener('pointerleave', () => muovi(0, 0));

  new MutationObserver((m) => m.forEach((x) => x.addedNodes.forEach((nodo) => nodo.nodeType === 1 && guarda(nodo)))).observe(feed, { childList: true });
  guarda(feed);
})();
