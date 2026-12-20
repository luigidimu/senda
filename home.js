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
  if (riduciMovimento()) return;
  box.querySelectorAll('[data-count]').forEach((e) => {
    const fine = Number(e.dataset.count) || 0;
    const suff = e.dataset.suff || '';
    if (fine <= 0) return;
    const inizio = performance.now();
    const passo = (t) => {
      const k = Math.min(1, (t - inizio) / 420);
      const val = Math.round(fine * (1 - Math.pow(1 - k, 3)));
      e.textContent = `${val}${suff}`;
      if (k < 1) requestAnimationFrame(passo);
    };
    e.textContent = `0${suff}`;
    requestAnimationFrame(passo);
  });
}

function tessera(s, i) {
  const perc = Math.round((s.viste / s.ids.length) * 100); const fatto = s.viste === s.ids.length;
  const t = el('button', 'tessera' + (fatto ? ' fatto' : ''));
  t.style.setProperty('--i', i); t.style.setProperty('--ac', metaDi(s.libro).colori.accent);
  const c = el('div', 'tessera-cop'); c.append(copertina(s.libro, false));
  if (fatto) c.append(el('span', 'timbro', ICONE.spunta));
  const barra = s.viste > 0 ? `<div class="barretta"><i data-perc="${perc}"></i></div>` : '';
  const num = s.viste > 0 ? `${s.viste}/${s.ids.length}` : T('idee', s.ids.length);
  t.append(c);
  if (barra) t.insertAdjacentHTML('beforeend', barra);
  t.append(el('div', 'tessera-num', esc(num)));
  t.onclick = () => { vibra(10); apriLibro(s.libro); };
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
    <div class="anello-num"><span>${fatto ? ICONE.spunta : `<span data-count="${Math.min(n, SCHEDE_PER_GIORNO)}">${Math.min(n, SCHEDE_PER_GIORNO)}</span><small>/${SCHEDE_PER_GIORNO}</small>`}</span></div>
    <div class="hero-testo">
      <div class="hero-giorno">${esc(new Date().toLocaleDateString(S.lingua, { weekday: 'long', day: 'numeric', month: 'long' }))}</div>
      <b>${fatto ? T('oggiFatto') : T('oggiMancano', Math.max(0, SCHEDE_PER_GIORNO - n))}</b>
      <span class="hero-meta"><span class="hero-sett">${puntiniSettimana()}</span>${T('liv')} ${l} · ${esc(T('tappe')[l - 1])}</span>
    </div>`;
  const vai = el('button', 'primario', T('leggiOra'));
  vai.onclick = () => { vibra(12); filtroCat = filtroBase(); filtro = null; disegnaFiltri(); disegnaFeed(); mostra('feed'); };
  // sessione da 15 minuti (strumenti.js): se è in corso, il bottone la riprende
  const attiva = sessioneAttiva();
  const sess = el('button', 'hero-sessione' + (attiva ? ' attiva' : ''), `${ICONE.timer}<span>${attiva ? mmss(S.sessione.restante) : T('sessioneBtn')}</span>`);
  sess.setAttribute('aria-label', T('sessioneTitolo'));
  sess.onclick = () => { vibra(12); avviaSessione(); };
  const azioni = el('div', 'hero-vai'); azioni.append(vai, sess);
  hero.append(azioni); box.append(hero);
  // domenica e lunedì: il riepilogo della settimana (riepilogo.js)
  const rpCarta = typeof cartaRiepilogo === 'function' ? cartaRiepilogo() : null; if (rpCarta) box.append(rpCarta);
  // domanda del giorno (pertee.js)
  const dm = typeof cartaDomanda === 'function' ? cartaDomanda() : null; if (dm) box.append(dm);
  const perc = totali ? Math.round((viste / totali) * 100) : 0;

  // continua a leggere: iniziati più recenti; altrimenti starterPack + 1 per categoria (evitando il primo della prima riga sotto)
  const primaCat = libri[0]?.categoria;
  const primoDellaPrimaCat = libri.find((s) => s.categoria === primaCat)?.libro;
  let continua = libri.filter((s) => s.viste > 0 && s.viste < s.ids.length).sort((a, b) => b.ultima.localeCompare(a.ultima));
  let titolo = T('continua');
  if (!continua.length) {
    titolo = T('iniziaQui');
    const scelti = new Set();
    const starters = libri.filter((s) => s.viste === 0 && metaDi(s.libro).starterPack);
    for (const s of starters) { continua.push(s); scelti.add(s.libro); }
    const catViste = new Set(continua.map((s) => s.categoria));
    for (const s of libri) {
      if (s.viste === 0 && !scelti.has(s.libro) && !catViste.has(s.categoria) && s.libro !== primoDellaPrimaCat) {
        continua.push(s); scelti.add(s.libro); catViste.add(s.categoria);
      }
    }
  }
  if (continua.length) box.append(riga(titolo, null, continua, null, true));
  const percorsi = rigaPercorsi(); if (percorsi) box.append(percorsi);

  // una riga di libri solo per le categorie dei tuoi obiettivi (al massimo 3); le altre stanno nella griglia "Esplora"
  const perCat = new Map();
  for (const s of libri) { if (!perCat.has(s.categoria)) perCat.set(s.categoria, []); perCat.get(s.categoria).push(s); }
  const percDi = (lista) => { const v = lista.reduce((a, s) => a + s.viste, 0), t = lista.reduce((a, s) => a + s.ids.length, 0); return t ? Math.round((v / t) * 100) : 0; };
  // una riga per obiettivo: la prima categoria di ciascuno (OBIETTIVI in pertee.js), senza doppioni
  const codiciRighe = [];
  if (typeof OBIETTIVI !== 'undefined') for (const k of S.obiettivi || []) {
    const o = OBIETTIVI.find((x) => x.k === k); const cod = o && o.cats.find((c) => !codiciRighe.includes(c)); if (cod) codiciRighe.push(cod);
  }
  for (const cod of codiciRighe) {
    const voce = [...perCat].find(([, lista]) => metaDi(lista[0].libro).cat === cod);
    if (voce) box.append(riga(voce[0], percDi(voce[1]), voce[1], metaDi(voce[1][0].libro).colori));
  }
  const esplora = el('section', 'home-esplora entra');
  esplora.innerHTML = `<h2><span>${esc(T('esplora'))}</span><em>${viste}/${totali} · ${perc}%</em></h2><div class="temi"></div>`;
  const griglia = esplora.querySelector('.temi');
  for (const [cat, lista] of perCat) {
    const col = metaDi(lista[0].libro).colori; const p = percDi(lista);
    const b = el('button', 'tema-btn', `<i style="background:${esc(col.accent)}"></i><span>${esc(cat)}</span>${p ? `<em>${p}%</em>` : ''}`);
    b.type = 'button';
    b.onclick = () => { vibra(10); filtroCat = cat; filtro = null; disegnaFiltri(); disegnaFeed(); mostra('feed'); };
    griglia.append(b);
  }
  box.append(esplora);
  animaRiempimenti(box);
}

// i 7 giorni della settimana come puntini (prima stavano nella testata)
function puntiniSettimana() {
  const l = lunedi(); let h = '';
  for (let i = 0; i < 7; i++) {
    const d = new Date(l); d.setDate(l.getDate() + i); const k = dataLocale(d);
    h += `<i class="${giornoFatto(k) ? 'si' : ''}${k === oggi() ? ' oggi' : ''}"></i>`;
  }
  return h;
}

function riga(titolo, perc, lista, colori, inEvidenza = false) {
  const sez = el('section', 'home-riga entra' + (inEvidenza ? ' in-evidenza' : ''));
  sez.innerHTML = `<h2>${colori ? `<i style="background:${esc(colori.bg)};border-color:${esc(colori.accent)}"></i>` : ''}<span>${esc(titolo)}</span>${perc != null ? `<em>${perc}%</em>` : ''}</h2>`;
  const scorre = el('div', 'home-scorre');
  lista.forEach((s, i) => scorre.append(tessera(s, i)));
  sez.append(scorre);
  return sez;
}

// ---------- scheda del libro ----------
let chiudendoLibro = false;
function chiudiLibro(dlg, dopo = null) {
  if (!dlg.open || chiudendoLibro) return;
  if (riduciMovimento()) { dlg.close(); if (dopo) dopo(); return; }
  chiudendoLibro = true;
  dlg.classList.add('chiude');
  setTimeout(() => {
    dlg.classList.remove('chiude');
    dlg.close();
    chiudendoLibro = false;
    if (dopo) dopo();
  }, 210);
}

function apriLibro(libro) {
  const m = metaDi(libro); const ids = tutte().filter((c) => c.libro === libro);
  const viste = ids.filter((c) => S.visti[c.id]).length;
  const dlg = $('#dlg-libro'); dlg.innerHTML = ''; dlg.classList.remove('chiude');
  dlg.style.setProperty('--bg', m.colori.bg); dlg.style.setProperty('--ac', m.colori.accent);
  dlg.append(el('div', 'libro-maniglia'));
  const testa = el('div', 'libro-testa');
  const cop = el('div', 'libro-cop'); cop.append(copertina(libro, false));
  testa.append(cop, el('div', 'libro-info', `<span class="libro-cat">${esc(m.categoria)}</span><h2>${esc(libro)}</h2><p>${esc(m.autore)}</p>
    <div class="barra"><i data-perc="${Math.round((viste / ids.length) * 100)}" style="width:0"></i></div><small>${T('schedeDi', viste, ids.length)}</small>`));
  const chiudiBtn = el('button', 'libro-chiudi', ICONE.chiudi);
  chiudiBtn.type = 'button'; chiudiBtn.setAttribute('aria-label', T('riduci'));
  dlg.append(chiudiBtn, testa);
  if (m.sommario) dlg.append(el('p', 'libro-somm', esc(m.sommario)));
  const lista = el('ol', 'libro-lista');
  ids.forEach((c, i) => {
    const li = el('li', S.visti[c.id] ? 'vista' : '', `<span>${S.visti[c.id] ? ICONE.spunta : i + 1}</span><b>${esc(c.titolo)}</b><em>${ICONE.chevron}</em>`);
    li.style.setProperty('--i', i);
    li.onclick = () => {
      vibra(10);
      chiudiLibro(dlg, () => {
        filtroCat = m.categoria || null; filtro = libro;
        disegnaFiltri(); disegnaFeed(c.id); mostra('feed');
      });
    };
    lista.append(li);
  });
  dlg.append(lista);
  const leggi = el('button', 'primario libro-leggi', viste === ids.length ? T('rileggi') : viste ? T('continuaLibro') : T('leggi'));
  leggi.onclick = () => {
    vibra(12);
    chiudiLibro(dlg, () => {
      filtroCat = m.categoria || null; filtro = libro;
      disegnaFiltri(); disegnaFeed(); mostra('feed');
    });
  };
  dlg.append(leggi);
  chiudiBtn.onclick = () => chiudiLibro(dlg);
  dlg.onclick = (e) => { if (e.target === dlg) chiudiLibro(dlg); };
  dlg.oncancel = (e) => { e.preventDefault(); chiudiLibro(dlg); };
  dlg.onclose = null;
  dlg.showModal(); animaRiempimenti(dlg);
}

// ---------- festeggiamenti ----------
const codaFeste = []; let festaInCorso = false;
function festa(testo, icona, libro) {
  codaFeste.push({ testo, icona, libro });
  if (!festaInCorso) prossimaFesta();
}
function prossimaFesta() {
  const f = codaFeste.shift(); if (!f) { festaInCorso = false; return; }
  festaInCorso = true;
  const box = $('#festa'); box.innerHTML = '';
  const card = el('div', 'festa-card');
  if (f.libro) {
    const c = el('div', 'festa-cop'); c.append(copertina(f.libro, false)); card.append(c);
  } else {
    const ic = ICONE[f.icona] || ICONE.scintilla;
    card.append(el('div', 'festa-medaglia', ic));
  }
  card.append(el('div', 'festa-testo', esc(f.testo)));
  box.append(card); box.classList.add('su');
  coriandoli(f.libro ? metaDi(f.libro).colori.accent : null);
  vibra(30);
  const chiudi = () => { box.classList.remove('su'); box.onclick = null; clearTimeout(timer); setTimeout(prossimaFesta, 320); };
  const timer = setTimeout(chiudi, f.libro ? 2600 : 2000);
  box.onclick = chiudi;
}

function coriandoli(extra) {
  if (riduciMovimento()) return;
  const cv = $('#coriandoli'); const ctx = cv.getContext('2d');
  const dpr = devicePixelRatio || 1; cv.width = innerWidth * dpr; cv.height = innerHeight * dpr; ctx.scale(dpr, dpr);
  const css = getComputedStyle(document.documentElement); const v = (n) => css.getPropertyValue(n).trim();
  const colori = [v('--oro'), v('--accento'), v('--crema'), extra && !extra.startsWith('var') ? extra : null].filter(Boolean);
  const pezzi = Array.from({ length: 48 }, () => ({
    x: innerWidth / 2 + (Math.random() - 0.5) * 60, y: innerHeight * 0.42,
    vx: (Math.random() - 0.5) * 10, vy: -Math.random() * 11 - 4, r: Math.random() * Math.PI,
    vr: (Math.random() - 0.5) * 0.28, w: 5 + Math.random() * 4, h: 7 + Math.random() * 5, c: colori[(Math.random() * colori.length) | 0],
  }));
  const inizio = performance.now();
  const passo = (t) => {
    ctx.clearRect(0, 0, innerWidth, innerHeight);
    for (const p of pezzi) {
      p.vy += 0.30; p.vx *= 0.99; p.x += p.vx; p.y += p.vy; p.r += p.vr;
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.c; ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h * Math.cos(p.r * 2)); ctx.restore();
    }
    if (t - inizio < 2200) requestAnimationFrame(passo); else ctx.clearRect(0, 0, innerWidth, innerHeight);
  };
  requestAnimationFrame(passo);
}

// "+N" che compare vicino al livello in alto senza coprire i filtri del Feed
let xpMostrati = null;
function puntiVolanti() {
  const xp = xpTotale();
  if (xpMostrati === null) { xpMostrati = xp; return; }
  const d = xp - xpMostrati; xpMostrati = xp;
  if (d <= 0) return;
  if (typeof homeDirty !== 'undefined') homeDirty = true;
  if (riduciMovimento()) return;
  const chip = $('#testa-livello'); if (!chip) return;
  const r = chip.getBoundingClientRect();
  const v = el('div', 'punti-volano', `+${d}`);
  v.style.left = r.right + 14 + 'px'; v.style.top = Math.max(10, r.top + r.height / 2 - 8) + 'px';
  document.body.append(v); setTimeout(() => v.remove(), 950);
  chip.classList.remove('pulsa'); void chip.offsetWidth; chip.classList.add('pulsa');
}
