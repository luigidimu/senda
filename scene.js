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
      const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'pz');
      e.before(g); g.append(e);
      g.style.setProperty('--k', n > 32 ? Math.floor((i / n) * 32) : i);
    });
    box.querySelector('img')?.remove();
    box.prepend(svg);
    box.classList.add('viva');
    // dopo l'inserimento si possono misurare lunghezze e ingombri
    svg.querySelectorAll('.pz').forEach((g, i) => {
      const e = g.firstElementChild; if (!e) return;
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
  new MutationObserver((m) => m.forEach((x) => x.addedNodes.forEach((nodo) => nodo.nodeType === 1 && guarda(nodo)))).observe(feed, { childList: true });
  guarda(feed);
})();
