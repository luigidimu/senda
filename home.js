// Home (completamento dei libri), scheda del libro, festeggiamenti e punti che volano.
const riduciMovimento = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

// Stato di ogni libro: schede totali, viste, ultima lettura.
function statoLibri() {
  const per = new Map();
  for (const c of tutte()) {
    if (c.origine === 'mia') continue;
    const s = per.get(c.libro) || { libro: c.libro, categoria: c.categoria, ids: [], viste: 0, ultima: '' };
    s.ids.push(c.id);
    if (S.visti[c.id]) { s.viste++; if (S.visti[c.id] > s.ultima) s.ultima = S.visti[c.id]; }
    per.set(c.libro, s);
  }
  return [...per.values()];
}

// Riempie barre e anelli dopo che sono entrati nella pagina, così si vedono crescere.
function animaRiempimenti(box) {
  requestAnimationFrame(() => requestAnimationFrame(() => {
    box.querySelectorAll('[data-perc]').forEach((e) => (e.style.width = e.dataset.perc + '%'));
    box.querySelectorAll('[data-offset]').forEach((e) => (e.style.strokeDashoffset = e.dataset.offset));
  }));
}

function tessera(s, i) {
  const perc = Math.round((s.viste / s.ids.length) * 100); const fatto = s.viste === s.ids.length;
  const t = el('button', 'tessera' + (fatto ? ' fatto' : ''));
  t.style.setProperty('--i', i); t.style.setProperty('--ac', metaDi(s.libro).colori.accent);
  const c = el('div', 'tessera-cop'); c.append(copertina(s.libro, false));
  if (fatto) c.append(el('span', 'timbro', '✓'));
  t.append(c, el('div', 'barretta', `<i data-perc="${perc}"></i>`), el('div', 'tessera-num', `${s.viste}/${s.ids.length}`));
  t.onclick = () => apriLibro(s.libro);
  return t;
}

function disegnaHome() {
  const box = $('#home'); box.innerHTML = '';
  const libri = statoLibri();
  const n = S.lettura[oggi()]?.n || 0; const fatto = giornoFatto(oggi());
  const viste = libri.reduce((a, s) => a + s.viste, 0); const totali = libri.reduce((a, s) => a + s.ids.length, 0);
  const finiti = libri.filter((s) => s.viste === s.ids.length).length;
  const xp = xpTotale(); const l = livelloDa(xp); const ser = serie().n;
  const R = 34, C = 2 * Math.PI * R; const quota = Math.min(1, fatto ? 1 : n / SCHEDE_PER_GIORNO);

  const hero = el('div', 'home-hero entra');
  hero.innerHTML = `
    <svg class="anello" viewBox="0 0 80 80"><circle cx="40" cy="40" r="${R}" class="fondo"/>
      <circle cx="40" cy="40" r="${R}" class="pieno${fatto ? ' fatto' : ''}" stroke-dasharray="${C}" style="stroke-dashoffset:${C}" data-offset="${C * (1 - quota)}"/></svg>
    <div class="anello-num">${fatto ? '✓' : `${Math.min(n, SCHEDE_PER_GIORNO)}<small>/${SCHEDE_PER_GIORNO}</small>`}</div>
    <div class="hero-testo">
      <div class="hero-giorno">${esc(new Date().toLocaleDateString(S.lingua, { weekday: 'long', day: 'numeric', month: 'long' }))}</div>
      <b>${fatto ? T('oggiFatto') : T('oggiMancano', Math.max(0, SCHEDE_PER_GIORNO - n))}</b>
      <span>${T('liv')} ${l} · ${esc(T('tappe')[l - 1])}${ser ? ` · ${ser}🔥` : ''}</span>
    </div>`;
  const vai = el('button', 'primario hero-vai', T('leggiOra'));
  vai.onclick = () => { filtroCat = null; filtro = null; disegnaFiltri(); disegnaFeed(); mostra('feed'); };
  hero.append(vai); box.append(hero);

  const perc = totali ? Math.round((viste / totali) * 100) : 0;
  box.append(el('div', 'home-numeri entra', `
    <div><b>${finiti}</b><span>${T('libriFatti')} / ${libri.length}</span></div>
    <div><b>${viste}</b><span>${T('schedeViste')} / ${totali}</span></div>
    <div><b>${perc}%</b><span>${T('delPercorso')}</span><div class="barra"><i data-perc="${perc}" style="width:0"></i></div></div>`));

  // continua a leggere: libri iniziati, il più recente per primo; se non ce ne sono, uno per categoria
  let continua = libri.filter((s) => s.viste > 0 && s.viste < s.ids.length).sort((a, b) => b.ultima.localeCompare(a.ultima));
  let titolo = T('continua');
  if (!continua.length) {
    titolo = T('iniziaQui'); const visti = new Set();
    continua = libri.filter((s) => s.viste === 0 && !visti.has(s.categoria) && visti.add(s.categoria));
  }
  if (continua.length) box.append(riga(titolo, null, continua));

  // una riga per categoria, con la percentuale completata
  const perCat = new Map();
  for (const s of libri) { if (!perCat.has(s.categoria)) perCat.set(s.categoria, []); perCat.get(s.categoria).push(s); }
  for (const [cat, lista] of perCat) {
    const v = lista.reduce((a, s) => a + s.viste, 0), t = lista.reduce((a, s) => a + s.ids.length, 0);
    box.append(riga(cat, Math.round((v / t) * 100), lista, metaDi(lista[0].libro).colori));
  }
  animaRiempimenti(box);
}

function riga(titolo, perc, lista, colori) {
  const sez = el('section', 'home-riga entra');
  sez.innerHTML = `<h2>${colori ? `<i style="background:${esc(colori.bg)};border-color:${esc(colori.accent)}"></i>` : ''}<span>${esc(titolo)}</span>${perc != null ? `<em>${perc}%</em>` : ''}</h2>`;
  const scorre = el('div', 'home-scorre');
  lista.forEach((s, i) => scorre.append(tessera(s, i)));
  sez.append(scorre);
  return sez;
}

// ---------- scheda del libro ----------
function apriLibro(libro) {
  const m = metaDi(libro); const ids = tutte().filter((c) => c.libro === libro);
  const viste = ids.filter((c) => S.visti[c.id]).length;
  const dlg = $('#dlg-libro'); dlg.innerHTML = '';
  dlg.style.setProperty('--bg', m.colori.bg); dlg.style.setProperty('--ac', m.colori.accent);
  const testa = el('div', 'libro-testa');
  const cop = el('div', 'libro-cop'); cop.append(copertina(libro, false));
  testa.append(cop, el('div', 'libro-info', `<span class="libro-cat">${esc(m.categoria)}</span><h2>${esc(libro)}</h2><p>${esc(m.autore)}</p>
    <div class="barra"><i data-perc="${Math.round((viste / ids.length) * 100)}" style="width:0"></i></div><small>${T('schedeDi', viste, ids.length)}</small>`));
  dlg.append(el('button', 'libro-chiudi', '×'), testa);
  if (m.sommario) dlg.append(el('p', 'libro-somm', esc(m.sommario)));
  const lista = el('ol', 'libro-lista');
  ids.forEach((c, i) => {
    const li = el('li', S.visti[c.id] ? 'vista' : '', `<span>${S.visti[c.id] ? '✓' : i + 1}</span>${esc(c.titolo)}`);
    li.style.setProperty('--i', i); lista.append(li);
  });
  dlg.append(lista);
  const leggi = el('button', 'primario libro-leggi', viste === ids.length ? T('rileggi') : viste ? T('continuaLibro') : T('leggi'));
  leggi.onclick = () => { dlg.close(); filtroCat = m.categoria || null; filtro = libro; disegnaFiltri(); disegnaFeed(); mostra('feed'); };
  dlg.append(leggi);
  dlg.querySelector('.libro-chiudi').onclick = () => dlg.close();
  dlg.onclick = (e) => { if (e.target === dlg) dlg.close(); };
  dlg.onclose = () => { if ($('#v-home').classList.contains('attiva')) disegnaHome(); };
  dlg.showModal(); animaRiempimenti(dlg);
}

// ---------- festeggiamenti ----------
const codaFeste = []; let festaInCorso = false;
function festa(testo, emoji, libro) {
  codaFeste.push({ testo, emoji, libro });
  if (!festaInCorso) prossimaFesta();
}
function prossimaFesta() {
  const f = codaFeste.shift(); if (!f) { festaInCorso = false; return; }
  festaInCorso = true;
  const box = $('#festa'); box.innerHTML = '';
  const card = el('div', 'festa-card');
  if (f.libro) { const c = el('div', 'festa-cop'); c.append(copertina(f.libro, false)); card.append(c); }
  else card.append(el('div', 'festa-emoji', f.emoji || '✨'));
  card.append(el('div', 'festa-testo', esc(f.testo)));
  box.append(card); box.classList.add('su');
  coriandoli(f.libro ? metaDi(f.libro).colori.accent : null);
  if (navigator.vibrate) navigator.vibrate(30);
  const chiudi = () => { box.classList.remove('su'); box.onclick = null; clearTimeout(timer); setTimeout(prossimaFesta, 350); };
  const timer = setTimeout(chiudi, f.libro ? 2600 : 2000);
  box.onclick = chiudi;
}

function coriandoli(extra) {
  if (riduciMovimento()) return;
  const cv = $('#coriandoli'); const ctx = cv.getContext('2d');
  const dpr = devicePixelRatio || 1; cv.width = innerWidth * dpr; cv.height = innerHeight * dpr; ctx.scale(dpr, dpr);
  const colori = ['#D4B36B', '#EDEFE4', '#8FB2E8', '#E07A86', '#f0d79a', extra].filter(Boolean);
  const pezzi = Array.from({ length: 110 }, () => ({
    x: innerWidth / 2 + (Math.random() - 0.5) * 60, y: innerHeight * 0.42,
    vx: (Math.random() - 0.5) * 11, vy: -Math.random() * 12 - 4, r: Math.random() * Math.PI,
    vr: (Math.random() - 0.5) * 0.3, w: 5 + Math.random() * 5, h: 8 + Math.random() * 6, c: colori[(Math.random() * colori.length) | 0],
  }));
  const inizio = performance.now();
  const passo = (t) => {
    ctx.clearRect(0, 0, innerWidth, innerHeight);
    for (const p of pezzi) {
      p.vy += 0.32; p.vx *= 0.99; p.x += p.vx; p.y += p.vy; p.r += p.vr;
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.c; ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h * Math.cos(p.r * 2)); ctx.restore();
    }
    if (t - inizio < 2400) requestAnimationFrame(passo); else ctx.clearRect(0, 0, innerWidth, innerHeight);
  };
  requestAnimationFrame(passo);
}

// "+N" che sale dal livello in alto quando guadagni punti
let xpMostrati = null;
function puntiVolanti() {
  const xp = xpTotale();
  if (xpMostrati === null) { xpMostrati = xp; return; }
  const d = xp - xpMostrati; xpMostrati = xp;
  if (d <= 0 || riduciMovimento()) return;
  const chip = $('#testa-livello'); if (!chip) return;
  const r = chip.getBoundingClientRect();
  const v = el('div', 'punti-volano', `+${d}`);
  v.style.left = r.left + r.width / 2 + 'px'; v.style.top = r.bottom + 'px';
  document.body.append(v); setTimeout(() => v.remove(), 1100);
  chip.classList.remove('pulsa'); void chip.offsetWidth; chip.classList.add('pulsa');
}
