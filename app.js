// Senda: idee brevi dai libri, salvate e ripassate. Tutti i dati restano in localStorage.
const NOME = 'Senda';
const CHIAVE = 'senda-v1';
const INTERVALLI = [1, 3, 7, 14, 30, 60, 120]; // giorni tra un ripasso e l'altro
const SCHEDE_PER_GIORNO = 8; // schede scorse che contano come "giorno di lettura"

const $ = (s) => document.querySelector(s);
const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function dataLocale(d = new Date()) {
  const z = (n) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`;
}
const oggi = () => dataLocale();
function piuGiorni(n) { const d = new Date(); d.setDate(d.getDate() + n); return dataLocale(d); }
function hash(s) { let h = 0; for (const c of s) h = (h * 31 + c.charCodeAt(0)) | 0; return (h >>> 0).toString(36); }

// ---------- stato ----------
function linguaIniziale() {
  for (const l of navigator.languages || [navigator.language]) { const c = (l || '').slice(0, 2); if (TESTI[c]) return c; }
  return 'en';
}
function statoVuoto() {
  return { lingua: linguaIniziale(), salvati: {}, raccolte: [], lettura: {}, visti: {}, mie: [], importate: [],
    note: {}, eventi: [], fatte: {}, attivita: null, badge: {} };
}
let S;
try { S = Object.assign(statoVuoto(), JSON.parse(localStorage.getItem(CHIAVE) || '{}')); } catch { S = statoVuoto(); }
if (!S.note || typeof S.note !== 'object') S.note = {};
const salva = () => localStorage.setItem(CHIAVE, JSON.stringify(S));
const T = (k, ...a) => { const v = (TESTI[S.lingua] || TESTI.en)[k] ?? TESTI.en[k]; return typeof v === 'function' ? v(...a) : v; };
if (!S.attivita) { S.attivita = attivitaIniziali(); salva(); }
const raccolte = () => (S.raccolte.length ? S.raccolte : [T('raccoltaBase')]);

let LIBRERIA = []; // schede dal file libri-<lingua>.json
let filtro = null; // null = tutti
let filtroRaccolta = null;

// Dati di ogni libro (copertina, colori della categoria, sommario), per titolo.
const META = {};
const COLORI_BASE = { bg: 'var(--navy-2)', accent: 'var(--oro)', coverAccent: 'var(--oro)', text: 'var(--crema)' }; // colori della palette in style.css
const metaDi = (libro) => META[libro] || { libro, autore: '', categoria: '', colori: COLORI_BASE, copertina: '', starterPack: false };
const vibra = (ms = 12) => { if (navigator.vibrate && !riduciMovimento()) navigator.vibrate(ms); };

function normalizza(libri, origine, linguaDefault) {
  const out = [];
  for (const l of [].concat(libri)) {
    if (l.libro && !META[l.libro]) META[l.libro] = { libro: l.libro, autore: l.autore || '', categoria: l.categoria || '', cat: l.cat || '',
      colori: l.colori || COLORI_BASE, copertina: l.copertina || '', sommario: l.sommario || '', starterPack: !!l.starterPack };
    const valide = (l.schede || []).filter((s) => s.titolo && s.testo);
    valide.forEach((s, idx) => {
      const lingua = l.lingua || linguaDefault;
      out.push({
        id: hash(lingua + '|' + l.libro + '|' + s.titolo),
        lingua, categoria: l.categoria || '', libro: l.libro, autore: l.autore || '',
        titolo: s.titolo, testo: s.testo, storia: s.storia || '', pratica: s.pratica || '',
        immagine: s.immagine || '',
        indice: idx + 1, totaleLibro: valide.length,
        tema: s.tema || '', origine,
      });
    });
  }
  return out;
}
const tutteLingue = () => [...LIBRERIA, ...S.importate, ...S.mie];
const tutte = () => tutteLingue().filter((c) => (c.lingua || S.lingua) === S.lingua);
const perId = (id) => tutteLingue().find((c) => c.id === id);

// ---------- testi statici ----------
function traduci() {
  document.documentElement.lang = S.lingua;
  $('#brand').textContent = NOME;
  document.querySelectorAll('[data-t]').forEach((e) => (e.textContent = T(e.dataset.t, SCHEDE_PER_GIORNO)));
  document.querySelectorAll('[data-tp]').forEach((e) => (e.placeholder = T(e.dataset.tp)));
  const box = $('#lingue'); box.innerHTML = '';
  for (const [k, v] of Object.entries(LINGUE)) {
    const b = el('button', 'chip' + (k === S.lingua ? ' attiva' : ''), esc(v.nome));
    b.onclick = () => { S.lingua = k; salva(); filtro = null; filtroCat = filtroBase(); avvia(); mostra('io'); };
    box.append(b);
  }
}

// ---------- lettura ----------
function giornoFatto(d) { const g = S.lettura[d]; return !!g && (g.man || (g.n || 0) >= SCHEDE_PER_GIORNO); }
function lunedi(d = new Date()) { const x = new Date(d); const w = (x.getDay() + 6) % 7; x.setDate(x.getDate() - w); return x; }

function disegnaSettimana() {
  const l = lunedi(); const box = $('#settimana'); box.innerHTML = '';
  let fatti = 0;
  for (let i = 0; i < 7; i++) {
    const d = new Date(l); d.setDate(l.getDate() + i); const k = dataLocale(d);
    const si = giornoFatto(k); if (si) fatti++;
    box.append(el('i', (si ? 'si ' : '') + (k === oggi() ? 'oggi' : '')));
  }
  box.prepend(el('span', '', `${fatti}/5`));
}

function disegnaStorico() {
  const box = $('#storico'); box.innerHTML = '';
  T('giorni').forEach((g) => box.append(el('div', '', g))); box.append(el('div'));
  const inizio = lunedi(); inizio.setDate(inizio.getDate() - 7 * 5);
  for (let s = 0; s < 6; s++) {
    let fatti = 0;
    for (let i = 0; i < 7; i++) {
      const d = new Date(inizio); d.setDate(inizio.getDate() + s * 7 + i); const k = dataLocale(d);
      const si = giornoFatto(k); if (si) fatti++;
      box.append(el('div', 'g' + (si ? ' si' : '') + (k > oggi() ? ' futuro' : ''), d.getDate()));
    }
    box.append(el('div', 'sett', `${fatti}/5 ${fatti >= 5 ? ICONE.spunta : ''}`));
  }
  $('#ho-letto').textContent = S.lettura[oggi()]?.man ? T('oggiSegnato') : T('hoLetto');
}

function aggiornaBarraFeed() {
  const bar = $('#feed-prog i'); if (!bar) return;
  const n = S.lettura[oggi()]?.n || 0;
  const fatto = giornoFatto(oggi());
  bar.style.width = `${Math.min(100, fatto ? 100 : (n / SCHEDE_PER_GIORNO) * 100)}%`;
  bar.classList.toggle('fatto', fatto);
}

function segnaVista(id) {
  const d = oggi();
  if (S.visti[id] === d) return;
  const primaVolta = !S.visti[id];
  S.visti[id] = d;
  S.lettura[d] = S.lettura[d] || { n: 0, man: false };
  S.lettura[d].n++;
  homeDirty = true; // oltre le 15 viste al giorno non arrivano punti, quindi la Home va segnata qui
  aggiornaBarraFeed();
  premia('vista', id);
  if (S.lettura[d].n === SCHEDE_PER_GIORNO) { aggiornaGiorno(); disegnaSettimana(); festa(T('giornoFatto'), 'libro'); }
  const c = perId(id);
  if (c && primaVolta) { const ids = tutte().filter((x) => x.libro === c.libro).map((x) => x.id); if (ids.length > 1 && ids.every((i) => S.visti[i])) festa(T('libroCompletato'), null, c.libro); }
}

// ---------- feed ----------
function mescola(a) { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
const MIE = '__mie__';
const PERTE = '__perte__'; // feed "Per te" (pertee.js): pesato sugli obiettivi e su cosa salvi

let filtroCat = null; // null = tutte le categorie, MIE = solo le schede scritte da me, PERTE = per te
// il filtro di partenza: "Per te" se gli obiettivi sono scelti
const filtroBase = () => (S.obiettivi && S.obiettivi.length ? PERTE : null);

function disegnaFiltri() {
  const tutteC = tutte();
  const categorie = [...new Set(tutteC.filter((c) => c.categoria).map((c) => c.categoria))];
  const riga = (voci, attivo, scegli) => {
    const r = el('div', 'chips');
    for (const [v, testo] of voci) {
      const b = el('button', 'chip' + (v === attivo ? ' attiva' : ''), esc(testo));
      b.onclick = () => { scegli(v); disegnaFiltri(); disegnaFeed(); };
      r.append(b);
    }
    return r;
  };
  const voci = [...(S.obiettivi && S.obiettivi.length ? [[PERTE, T('perTe')]] : []), [null, T('tutti')], ...categorie.map((c) => [c, c])];
  if (tutteC.some((c) => c.origine === 'mia')) voci.push([MIE, T('leMie')]);
  const box = $('#filtri'); box.innerHTML = '';
  box.append(riga(voci, filtroCat, (v) => { filtroCat = v; filtro = null; }));
  // seconda riga: i libri della categoria scelta (o tutti, se i libri sono pochi e senza categoria)
  const libriDi = [...new Set(tutteC.filter((c) => filtroCat && filtroCat !== MIE ? c.categoria === filtroCat : !c.categoria && c.origine !== 'mia').map((c) => c.libro))];
  if (filtroCat !== PERTE && (libriDi.length > 1 || (filtroCat && filtroCat !== MIE))) box.append(riga([[null, T('tutti')], ...libriDi.map((l) => [l, l])], filtro, (v) => { filtro = v; }));
  requestAnimationFrame(() => box.querySelectorAll('.chip.attiva').forEach((c) => c.scrollIntoView({ inline: 'center', block: 'nearest' })));
  $('#elenco-libri').innerHTML = [...new Set(tutteC.map((c) => c.libro))].map((l) => `<option value="${esc(l)}">`).join('');
}

// ---------- copertine ----------
// Copertina vera se il pacchetto ha hasCover=true (coverPath), altrimenti una copertina tipografica
// con i colori della categoria. Se l'immagine non si carica, si torna al segnaposto.
function segnaposto(m, mini) {
  const d = el('div', 'copertina ph' + (mini ? ' mini' : ''));
  d.style.setProperty('--bg', m.colori.bg); d.style.setProperty('--ac', m.colori.coverAccent || m.colori.accent); d.style.setProperty('--tx', m.colori.text);
  d.innerHTML = mini
    ? `<span class="iniziale">${esc((m.libro || '?').replace(/^(il|lo|la|le|gli|i|l'|un|una|the) /i, '').charAt(0))}</span>`
    : `<span class="cat">${esc(m.categoria)}</span><i></i><span class="tit">${esc(m.libro)}</span><span class="spazio"></span><i></i><span class="aut">${esc(m.autore)}</span>`;
  return d;
}
function copertina(libro, mini) {
  const m = metaDi(libro);
  if (!m.copertina) return segnaposto(m, mini);
  const img = el('img', 'copertina' + (mini ? ' mini' : ''));
  img.alt = m.libro; img.loading = 'lazy'; img.src = m.copertina;
  img.onerror = () => img.replaceWith(segnaposto(m, mini));
  return img;
}

const ICONE = {
  fiamma: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3c2.5 3.4 6 6.2 6 10.5a6 6 0 1 1-12 0c0-2.5 1.3-4.6 3-6.5.2 1.8 1.2 3 2.5 3C11 7.6 11.2 5 12 3z"/></svg>',
  spunta: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><polyline points="5 13 10 18 19 7"/></svg>',
  chiudi: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><line x1="6" y1="6" x2="18" y2="18"/><line x1="18" y1="6" x2="6" y2="18"/></svg>',
  gira: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.34-5.66"/><polyline points="20 4 20 9 15 9"/></svg>',
  freccia: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="13 6 19 12 13 18"/></svg>',
  chevron: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><polyline points="9 6 15 12 9 18"/></svg>',
  storia: '<svg class="ic ic-sm" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 5.5A2.5 2.5 0 0 1 4.5 3H10a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4.5A2.5 2.5 0 0 0 2 19.5z"/><path d="M22 5.5A2.5 2.5 0 0 0 19.5 3H14a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h5.5a2.5 2.5 0 0 1 2.5 2.5z"/></svg>',
  idea: '<svg class="ic ic-sm" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.3L19 10l-5.1 1.7L12 17l-1.9-5.3L5 10l5.1-1.7z"/></svg>',
  nota: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>',
  condividi: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7"/><polyline points="16 6 12 2 8 6"/><line x1="12" y1="2" x2="12" y2="15"/></svg>',
  libro: '<svg class="ic ic-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 5.5A2.5 2.5 0 0 1 4.5 3H10a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4.5A2.5 2.5 0 0 0 2 19.5z"/><path d="M22 5.5A2.5 2.5 0 0 0 19.5 3H14a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h5.5a2.5 2.5 0 0 1 2.5 2.5z"/></svg>',
  bandiera: '<svg class="ic ic-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 21V4"/><path d="M5 4h11l-2.5 4.5L16 13H5"/></svg>',
  vetta: '<svg class="ic ic-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="m3 20 6-11 4 6 3-4 5 9z"/><circle cx="16" cy="5.5" r="1.5"/></svg>',
  stella: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><polygon fill="currentColor" stroke="none" points="12 3 14.9 8.9 21.4 9.8 16.7 14.4 17.8 20.9 12 17.8 6.2 20.9 7.3 14.4 2.6 9.8 9.1 8.9"/></svg>',
  stellaVuota: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><polygon points="12 3 14.9 8.9 21.4 9.8 16.7 14.4 17.8 20.9 12 17.8 6.2 20.9 7.3 14.4 2.6 9.8 9.1 8.9"/></svg>',
  scintilla: '<svg class="ic ic-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.3L19 10l-5.1 1.7L12 17l-1.9-5.3L5 10l5.1-1.7z"/><path d="M19 16l.7 2 .3.3 2 .7-2 .7-.3.3-.7 2-.7-2-.3-.3-2-.7 2-.7.3-.3z"/></svg>',
};
const svgSegnalibro = (on) => `<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="${on ? 'currentColor' : 'none'}" d="M6 3h12v18l-6-4-6 4z"/></svg>`;
function aggiornaBtnSalva(btn, on) {
  btn.classList.toggle('on', !!on);
  btn.innerHTML = `${svgSegnalibro(on)}<span>${esc(on ? T('salvata') : T('salva'))}</span>`;
}
function aggiornaNotaCard(cardEl, c) {
  if (!cardEl) return;
  const testo = (S.note[c.id] || '').trim();
  const btn = cardEl.querySelector('.nota-btn');
  if (btn) btn.classList.toggle('has-nota', !!testo);
  const corpo = cardEl.querySelector('.lato-lezione') || cardEl.querySelector('.carta-corpo');
  if (!corpo) return;
  let box = corpo.querySelector('.mia-nota-box');
  if (testo) {
    if (!box) { box = el('div', 'mia-nota-box'); corpo.append(box); }
    box.innerHTML = `<span class="mia-nota-lab">${ICONE.nota}${esc(T('tuaNotaLabel'))}</span><p>${esc(testo)}</p>`;
  } else if (box) {
    box.remove();
  }
}
async function condividiScheda(c) {
  vibra(10);
  const righe = [`${c.titolo}`];
  if (c.storia) righe.push('', `${T('storiaLabel')}: ${c.storia}`);
  righe.push('', `${T('ideaLabel')}: ${c.testo}`);
  if (c.pratica) righe.push('', `${T('praticaLabel')}: ${c.pratica}`);
  const app = (S.note[c.id] || '').trim();
  if (app) righe.push('', `${T('tuaNotaLabel')}: ${app}`);
  righe.push('', `— ${c.libro}${c.autore ? ' (' + c.autore + ')' : ''}`);
  const testo = righe.join('\n');
  if (navigator.share) {
    try { await navigator.share({ title: c.titolo, text: testo }); return; }
    catch (e) { if (e && e.name === 'AbortError') return; }
  }
  try { await navigator.clipboard.writeText(testo); toast(T('copiata')); }
  catch { toast(T('copiaDalRiquadro')); }
}

function carta(c, inRipasso = false) {
  const s = S.salvati[c.id];
  const m = metaDi(c.libro);
  const nota = (S.note[c.id] || '').trim();
  const w = el('div', 'carta');
  w.style.setProperty('--bg', m.colori.bg);
  w.style.setProperty('--ac', m.colori.accent);
  const pos = c.totaleLibro > 1 && c.indice ? `<span class="scheda-pos">${c.indice}/${c.totaleLibro}</span>` : '';
  const illHtml = c.immagine ? `<div class="storia-ill"><img src="${esc(c.immagine)}" alt="${esc(c.titolo)}" loading="lazy" decoding="async" onerror="this.parentElement.remove()"></div>` : '';
  const storiaHtml = c.storia ? `<div class="storia"><div class="storia-lab">${ICONE.storia}${esc(T('storiaLabel'))}</div><p>${esc(c.storia)}</p></div>` : '';
  const ideaHtml = `<div class="idea"><div class="idea-lab">${ICONE.idea}${esc(T('ideaLabel'))}</div><p class="concetto">${esc(c.testo)}</p></div>`;
  const praticaHtml = c.pratica ? `<div class="pratica"><span class="pratica-ico">${ICONE.freccia}</span><div><b>${esc(T('praticaLabel'))}:</b> ${esc(c.pratica)}</div></div>` : '';
  const notaHtml = !inRipasso && nota ? `<div class="mia-nota-box"><span class="mia-nota-lab">${ICONE.nota}${esc(T('tuaNotaLabel'))}</span><p>${esc(nota)}</p></div>` : '';
  // nel Feed la scheda ha due lati, come su Deepstash: davanti la storia, girata l'idea chiave e la pratica
  const dueLati = !inRipasso && !!c.storia;
  const corpoHtml = dueLati ? `
      <div class="lato lato-storia">
        ${illHtml}
        <h2>${esc(c.titolo)}</h2>
        ${storiaHtml}
        <button type="button" class="gira-btn">${esc(T('giraScheda'))}${ICONE.gira}</button>
      </div>
      <div class="lato lato-lezione" aria-hidden="true">
        <h2>${esc(c.titolo)}</h2>
        ${ideaHtml}
        ${praticaHtml}
        ${notaHtml}
      </div>` : `
      <h2>${esc(c.titolo)}</h2>
      ${storiaHtml}
      ${ideaHtml}
      ${praticaHtml}
      ${notaHtml}`;
  if (dueLati) w.classList.add('a-due-lati');
  w.innerHTML = `
    <div class="fonte" ${!inRipasso && c.origine !== 'mia' ? 'role="button" tabindex="0"' : ''}>
      <span class="mini-cop"></span>
      <div class="fonte-testo"><b>${esc(c.libro)}</b>${c.autore ? '<br>' + esc(c.autore) : ''}</div>
      ${dueLati ? '<span class="lati" aria-hidden="true"><i></i><i></i></span>' : ''}
      ${pos}
    </div>
    <div class="carta-corpo">${corpoHtml}
    </div>
    <div class="azioni">
      <span class="tema ${c.origine === 'mia' ? 'mia' : ''}">${c.origine === 'mia' ? T('tuaNota') : esc(c.tema)}</span>
      <button type="button" class="ico nota-btn ${nota ? 'has-nota' : ''}" aria-label="${esc(T('appuntoBtn'))}" title="${esc(T('appuntoBtn'))}">${ICONE.nota}</button>
      ${!inRipasso && 'speechSynthesis' in window ? `<button type="button" class="ico ascolta-btn" aria-label="${esc(T('ascolta'))}" title="${esc(T('ascolta'))}">${ICONE.audio}</button>` : ''}
      <button type="button" class="ico copia-btn" aria-label="${esc(T('condividi'))}" title="${esc(T('condividi'))}">${ICONE.condividi}</button>
      <button type="button" class="ico salva-btn"></button>
    </div>`;
  const salvaBtn = w.querySelector('.salva-btn');
  aggiornaBtnSalva(salvaBtn, !!s);
  salvaBtn.onclick = (e) => { e.stopPropagation(); vibra(14); toggleSalva(c.id, salvaBtn); };
  w.querySelector('.nota-btn').onclick = (e) => { e.stopPropagation(); vibra(10); apriAppunto(c, w); };
  w.querySelector('.copia-btn').onclick = (e) => { e.stopPropagation(); condividiScheda(c); };
  const ascBtn = w.querySelector('.ascolta-btn');
  if (ascBtn) ascBtn.onclick = (e) => { e.stopPropagation(); vibra(10); ascoltaCarta(w, c); };
  const fonte = w.querySelector('.fonte');
  if (!inRipasso && c.origine !== 'mia') {
    fonte.classList.add('cliccabile');
    fonte.onclick = (e) => { e.stopPropagation(); vibra(10); apriLibro(c.libro); };
  }
  w.querySelector('.mini-cop').replaceWith(copertina(c.libro, true));
  if (!inRipasso) {
    // tocco singolo = gira la scheda; doppio tocco = salva (mai toglie, come il "mi piace").
    // Il giro aspetta un attimo per capire se arriva il secondo tocco.
    let attesaTap = 0, ultimoSalvaTap = 0;
    const corpo = w.querySelector('.carta-corpo');
    const salvaConTap = () => {
      const ora = Date.now(); if (ora - ultimoSalvaTap < 600) return; ultimoSalvaTap = ora;
      const pulse = el('div', 'cuore-tap', svgSegnalibro(true));
      w.append(pulse); setTimeout(() => pulse.remove(), 700);
      vibra(15);
      if (!S.salvati[c.id]) toggleSalva(c.id, salvaBtn);
    };
    corpo.addEventListener('click', (e) => {
      if (e.target.closest('.gira-btn')) { clearTimeout(attesaTap); attesaTap = 0; giraCarta(w, c); return; }
      if (attesaTap) { clearTimeout(attesaTap); attesaTap = 0; salvaConTap(); return; }
      attesaTap = setTimeout(() => { attesaTap = 0; if (dueLati) giraCarta(w, c); }, 250);
    });
    if (dueLati) {
      // scorrere di lato gira la scheda: verso sinistra si va alla lezione, verso destra si torna alla storia
      let x0 = null, y0 = 0;
      corpo.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
      corpo.addEventListener('touchend', (e) => {
        if (x0 === null) return;
        const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
        if (Math.abs(dx) < 50 || Math.abs(dy) > Math.abs(dx) * 0.7) return;
        const girata = w.classList.contains('girata');
        if ((dx < 0 && !girata) || (dx > 0 && girata)) { clearTimeout(attesaTap); attesaTap = 0; giraCarta(w, c, dx < 0 ? 1 : -1); }
      }, { passive: true });
    }
    // se il testo non sta nella carta (telefoni bassi), sfuma il fondo finché non si scorre fino in fondo
    corpo.addEventListener('scroll', () => segnaAltroTesto(corpo), { passive: true });
  }
  return w;
}

// gira la scheda tra storia e lezione con un mezzo giro in 3D; la vista conta quando si arriva alla lezione
function giraCarta(w, c, verso = 0) {
  if (!w.classList.contains('a-due-lati') || w.dataset.gira) return;
  const versoLezione = !w.classList.contains('girata');
  const dir = verso || (versoLezione ? 1 : -1);
  const corpo = w.querySelector('.carta-corpo');
  const cambia = () => {
    w.classList.toggle('girata', versoLezione);
    w.querySelector('.lato-storia').setAttribute('aria-hidden', versoLezione);
    w.querySelector('.lato-lezione').setAttribute('aria-hidden', !versoLezione);
    corpo.scrollTop = 0; segnaAltroTesto(corpo);
    if (versoLezione) { vibra(10); segnaVista(c.id); }
  };
  if (riduciMovimento() || !w.animate) { cambia(); return; }
  w.dataset.gira = '1';
  const opz = { composite: 'add' };
  w.animate([{ transform: 'perspective(1100px) rotateY(0deg)' }, { transform: `perspective(1100px) rotateY(${-90 * dir}deg)` }],
    { ...opz, duration: 170, easing: 'cubic-bezier(.5,0,.9,.6)' }).finished.then(() => {
    cambia();
    return w.animate([{ transform: `perspective(1100px) rotateY(${90 * dir}deg)` }, { transform: 'perspective(1100px) rotateY(0deg)' }],
      { ...opz, duration: 260, easing: 'cubic-bezier(.2,.8,.3,1)' }).finished;
  }).finally(() => { delete w.dataset.gira; });
}

function segnaAltroTesto(corpo) {
  if (!corpo) return;
  corpo.classList.toggle('continua', corpo.scrollHeight - corpo.clientHeight - corpo.scrollTop > 4);
}

let osservatore, feedRaf = 0;
function aggiornaProfonditaFeed() {
  feedRaf = 0;
  const feed = $('#feed'); if (!feed) return;
  const centro = feed.scrollTop + feed.clientHeight / 2;
  const h = Math.max(1, feed.clientHeight);
  const riduci = riduciMovimento();
  feed.querySelectorAll('.scheda').forEach((s) => {
    if (riduci) { s.style.setProperty('--p', '0'); s.style.setProperty('--dir', '0'); return; }
    const dist = (s.offsetTop + s.offsetHeight / 2 - centro) / h;
    const p = Math.min(1, Math.abs(dist));
    s.style.setProperty('--p', p.toFixed(3));
    s.style.setProperty('--dir', dist < 0 ? '-1' : '1');
  });
}
function disegnaFeed(vaiAId = null) {
  let lista = tutte();
  if (filtroCat === MIE) lista = lista.filter((c) => c.origine === 'mia');
  else if (filtroCat && filtroCat !== PERTE) lista = lista.filter((c) => c.categoria === filtroCat);
  if (filtro) lista = lista.filter((c) => c.libro === filtro);
  // se si salta a una scheda precisa di un libro, si mantiene l'ordine naturale del libro
  const ordine = (filtro && vaiAId)
    ? lista
    : filtroCat === PERTE && !filtro
    ? [...ordinaPerTe(lista.filter((c) => !S.visti[c.id])), ...mescola(lista.filter((c) => S.visti[c.id]))]
    : [...(filtro ? lista.filter((c) => !S.visti[c.id]) : mescola(lista.filter((c) => !S.visti[c.id]))),
       ...(filtro ? lista.filter((c) => S.visti[c.id]) : mescola(lista.filter((c) => S.visti[c.id])))];
  const feed = $('#feed'); feed.innerHTML = ''; feed.scrollTop = 0;
  aggiornaBarraFeed();
  osservatore?.disconnect();
  osservatore = new IntersectionObserver((voci) => {
    for (const v of voci) if (v.isIntersecting) {
      v.target.classList.add('dentro');
      // le schede a due lati contano come lette quando si gira sulla lezione (giraCarta)
      if (!v.target.querySelector('.a-due-lati')) segnaVista(v.target.dataset.id);
      const corpo = v.target.querySelector('.carta-corpo'); setTimeout(() => segnaAltroTesto(corpo), 350); // dopo l'entrata animata
    }
  }, { root: feed, threshold: 0.7 });
  let fatte = 0;
  const fine = el('div', 'fine', `<div>${lista.length ? T('fineFeed', lista.length) : T('vuotoLingua')}</div>`);
  const altre = (quanto = 20) => {
    for (const c of ordine.slice(fatte, fatte + quanto)) {
      const s = el('div', 'scheda'); s.dataset.id = c.id; s.append(carta(c)); feed.insertBefore(s, fine); osservatore.observe(s);
    }
    fatte += quanto;
  };
  feed.append(fine);
  const idxTarget = vaiAId ? ordine.findIndex((c) => c.id === vaiAId) : -1;
  altre(idxTarget >= 20 ? Math.min(ordine.length, idxTarget + 5) : 20);
  if (idxTarget >= 0) {
    requestAnimationFrame(() => {
      const target = feed.querySelector(`.scheda[data-id="${vaiAId}"]`);
      if (target) { target.classList.add('dentro'); target.scrollIntoView({ behavior: 'instant' }); }
      aggiornaProfonditaFeed();
    });
  } else {
    requestAnimationFrame(aggiornaProfonditaFeed);
  }
  feed.onscroll = () => {
    if (fatte < ordine.length && feed.scrollTop + feed.clientHeight * 3 > feed.scrollHeight) altre();
    if (!feedRaf) feedRaf = requestAnimationFrame(aggiornaProfonditaFeed);
  };
}

// ---------- salvataggio ----------
function toggleSalva(id, bottone) {
  if (S.salvati[id]) {
    delete S.salvati[id]; salva();
    if (bottone) aggiornaBtnSalva(bottone, false);
    toast(T('tolta')); aggiornaBadge(); return;
  }
  const dlg = $('#dlg-salva'); const box = $('#dlg-raccolte');
  let scelta = raccolte()[0];
  const disegna = () => {
    box.innerHTML = '';
    for (const r of raccolte()) {
      const b = el('button', 'chip' + (r === scelta ? ' attiva' : ''), esc(r)); b.type = 'button';
      b.onclick = () => { scelta = r; $('#nuova-raccolta').value = ''; disegna(); };
      box.append(b);
    }
  };
  disegna(); $('#nuova-raccolta').value = '';
  dlg.onclose = () => {
    if (dlg.returnValue !== 'ok') return;
    const nuova = $('#nuova-raccolta').value.trim();
    if (nuova) scelta = nuova;
    if (!S.raccolte.includes(scelta)) S.raccolte.push(scelta);
    S.salvati[id] = { raccolta: scelta, liv: 0, prossimo: piuGiorni(INTERVALLI[0]), quando: oggi() };
    salva(); aggiornaBadge();
    if (bottone) { aggiornaBtnSalva(bottone, true); bottone.classList.remove('pop'); void bottone.offsetWidth; bottone.classList.add('pop'); }
    toast(T('salvataIn', scelta));
  };
  dlg.showModal();
}

// ---------- ripasso ----------
const inLingua = (id) => { const c = perId(id); return c && (c.lingua || S.lingua) === S.lingua; };
const daRipassare = () => Object.entries(S.salvati).filter(([id, s]) => s.prossimo <= oggi() && inLingua(id)).map(([id]) => id);
function aggiornaBadge() { const n = daRipassare().length; $('#badge-ripasso').textContent = n || ''; }
const dataBreve = (d) => new Date(d + 'T12:00').toLocaleDateString(S.lingua, { day: 'numeric', month: 'short' });

function disegnaRipasso() {
  const box = $('#ripasso'); box.innerHTML = '';
  const ids = daRipassare();
  if (!ids.length) {
    const miei = Object.entries(S.salvati).filter(([id]) => inLingua(id)).map(([, s]) => s.prossimo).sort();
    box.append(el('div', 'vuoto', miei.length ? T('nienteOggi', dataBreve(miei[0])) : T('salvaQualcosa')));
    return;
  }
  const id = ids[0]; const c = perId(id); const s = S.salvati[id];
  const w = carta(c, true); w.classList.add('nascosto');
  w.querySelector('.azioni').innerHTML = `<span class="tema">${esc(T('daRipassare', ids.length, s.raccolta))}</span>`;
  const sugg = el('div', 'suggerimento', T('prova'));
  w.onclick = () => {
    if (!w.classList.contains('nascosto')) return;
    vibra(10);
    w.classList.remove('nascosto'); sugg.remove();
    const az = el('div', 'riga');
    const no = el('button', '', T('nonRicordavo')); const si = el('button', 'primario', T('ricordavo'));
    no.onclick = (e) => { e.stopPropagation(); vibra(10); s.liv = 0; s.prossimo = piuGiorni(INTERVALLI[0]); premia('ripassoNo', id); esci('esce-no'); };
    si.onclick = (e) => { e.stopPropagation(); vibra(18); s.liv = Math.min(s.liv + 1, INTERVALLI.length - 1); s.prossimo = piuGiorni(INTERVALLI[s.liv]); premia('ripasso', id); esci('esce-si'); };
    az.append(no, si); box.append(az);
  };
  const esci = (cls) => {
    if (riduciMovimento()) { fine(); return; }
    w.classList.add(cls); setTimeout(fine, 190);
  };
  const fine = () => { segnaVista(id); salva(); aggiornaBadge(); disegnaRipasso(); };
  box.append(w, sugg);
}

// ---------- appunti personali e note proprie ----------
function apriAppunto(c, cardEl = null) {
  const dlg = $('#dlg-nota');
  const ta = $('#dlg-nota-testo');
  const del = $('#dlg-nota-elimina');
  $('#dlg-nota-meta').textContent = `${c.libro} · ${c.titolo}`;
  const attuale = (S.note[c.id] || '').trim();
  ta.value = attuale;
  del.hidden = !attuale;
  del.onclick = () => {
    delete S.note[c.id]; salva();
    aggiornaNotaCard(cardEl, c);
    dlg.close('del');
    toast(T('appuntoTolto'));
    if ($('#v-salvati').classList.contains('attiva')) disegnaSalvati();
  };
  dlg.onclose = () => {
    if (dlg.returnValue !== 'ok') return;
    const v = ta.value.trim();
    if (v) { S.note[c.id] = v; toast(T('appuntoSalvato')); }
    else { delete S.note[c.id]; if (attuale) toast(T('appuntoTolto')); }
    salva();
    aggiornaNotaCard(cardEl, c);
    if ($('#v-salvati').classList.contains('attiva')) disegnaSalvati();
  };
  dlg.showModal();
  requestAnimationFrame(() => ta.focus());
}

let miaInModifica = null;
function apriMiaNota(esistente = null) {
  miaInModifica = esistente;
  const dlg = $('#dlg-mia');
  const form = $('#form-mia');
  $('#dlg-mia-titolo').textContent = esistente ? T('modificaNota') : T('aggiungi');
  form.libro.value = esistente?.libro || '';
  form.titolo.value = esistente?.titolo || '';
  form.storia.value = esistente?.storia || '';
  form.testo.value = esistente?.testo || '';
  form.pratica.value = esistente?.pratica || '';
  form.tema.value = esistente?.tema || '';
  const del = $('#dlg-mia-elimina');
  del.hidden = !esistente;
  del.onclick = () => {
    if (!esistente || !confirm(T('confermaElimina'))) return;
    S.mie = S.mie.filter((x) => x.id !== esistente.id);
    delete S.salvati[esistente.id];
    delete S.note[esistente.id];
    salva(); aggiornaBadge(); disegnaFiltri(); disegnaFeed(); disegnaSalvati();
    dlg.close(); toast(T('schedaEliminata'));
  };
  $('#dlg-mia-annulla').onclick = () => dlg.close();
  form.onsubmit = (e) => {
    e.preventDefault();
    const f = new FormData(form);
    const dati = {
      lingua: S.lingua,
      libro: f.get('libro').trim(),
      autore: '',
      titolo: f.get('titolo').trim(),
      storia: (f.get('storia') || '').trim(),
      testo: f.get('testo').trim(),
      pratica: (f.get('pratica') || '').trim(),
      tema: (f.get('tema') || '').trim(),
      origine: 'mia',
    };
    if (miaInModifica) {
      const idx = S.mie.findIndex((x) => x.id === miaInModifica.id);
      if (idx >= 0) S.mie[idx] = { ...S.mie[idx], ...dati };
      salva(); toast(T('schedaAggiornata'));
    } else {
      dati.id = 'm' + hash(dati.libro + '|' + dati.titolo + '|' + Date.now());
      S.mie.push(dati);
      premia('nota', dati.id);
      toast(T('aggiuntaFeed'));
    }
    disegnaFiltri(); disegnaFeed(); disegnaSalvati();
    dlg.close();
  };
  dlg.showModal();
  requestAnimationFrame(() => form.libro.focus());
}
$('#btn-nuova-nota').onclick = () => { vibra(10); apriMiaNota(null); };

// ---------- salvati ----------
const CON_APPUNTO = '__appunto__';
const MIE_SALVATI = '__mie__';
function disegnaSalvati() {
  const mieiSalvati = Object.entries(S.salvati).filter(([id]) => inLingua(id));
  const conAppunto = Object.keys(S.note).filter((id) => (S.note[id] || '').trim() && inLingua(id));
  const mieLista = tutte().filter((c) => c.origine === 'mia');
  const chips = $('#raccolte'); chips.innerHTML = '';
  const nomi = [...new Set(mieiSalvati.map(([, s]) => s.raccolta))];
  const vociChip = [[null, `${T('tutte')} ${mieiSalvati.length}`]];
  for (const r of nomi) vociChip.push([r, `${r} ${mieiSalvati.filter(([, s]) => s.raccolta === r).length}`]);
  if (conAppunto.length) vociChip.push([CON_APPUNTO, `${T('conAppunto')} ${conAppunto.length}`]);
  if (mieLista.length) vociChip.push([MIE_SALVATI, `${T('leMie')} ${mieLista.length}`]);
  if (filtroRaccolta && !vociChip.some(([v]) => v === filtroRaccolta)) filtroRaccolta = null;
  for (const [v, label] of vociChip) {
    const b = el('button', 'chip' + (v === filtroRaccolta ? ' attiva' : ''), esc(label));
    b.onclick = () => { filtroRaccolta = v; disegnaSalvati(); };
    chips.append(b);
  }
  requestAnimationFrame(() => chips.querySelector('.chip.attiva')?.scrollIntoView({ inline: 'center', block: 'nearest' }));
  const box = $('#salvati'); box.innerHTML = '';
  let items = [];
  if (filtroRaccolta === CON_APPUNTO) {
    items = conAppunto.map((id) => ({ c: perId(id), s: S.salvati[id] || null })).filter((x) => x.c);
  } else if (filtroRaccolta === MIE_SALVATI) {
    items = mieLista.slice().reverse().map((c) => ({ c, s: S.salvati[c.id] || null }));
  } else {
    items = mieiSalvati
      .filter(([, s]) => filtroRaccolta === null || s.raccolta === filtroRaccolta)
      .sort((a, b) => (b[1].quando || '').localeCompare(a[1].quando || ''))
      .map(([id, s]) => ({ c: perId(id), s }))
      .filter((x) => x.c);
  }
  if (!items.length) box.append(el('div', 'vuoto', T('nessunaSalvata')));
  for (const { c, s } of items) {
    const nota = (S.note[c.id] || '').trim();
    const metaLabel = c.origine === 'mia'
      ? `${c.libro} · ${T('tuaNota')}`
      : s ? `${c.libro} · ${s.raccolta}` : `${c.libro} · ${T('tuaNotaLabel')}`;
    const v = el('div', 'voce', `
      <div class="meta"><span>${esc(metaLabel)}</span>${s ? `<button type="button" class="voce-togli">${esc(T('togli'))}</button>` : ''}</div>
      <h3>${esc(c.titolo)}</h3>
      <p class="voce-idea">${esc(c.testo)}</p>
      ${c.storia ? `<p class="voce-storia">${esc(c.storia)}</p>` : ''}
      ${c.pratica ? `<div class="voce-pratica"><span class="voce-freccia">${ICONE.freccia}</span><span>${esc(c.pratica)}</span></div>` : ''}
      ${nota ? `<div class="voce-nota"><b>${esc(T('tuaNotaLabel'))}:</b> ${esc(nota)}</div>` : ''}
      <div class="voce-azioni">
        ${c.storia ? `<button type="button" class="voce-esp">${esc(T('espandi'))}</button>` : ''}
        <button type="button" class="voce-appunto">${esc(T('appuntoBtn'))}</button>
        ${c.origine === 'mia' ? `<button type="button" class="voce-mod">${esc(T('modifica'))}</button>` : ''}
        <button type="button" class="voce-share">${esc(T('condividi'))}</button>
      </div>`);
    v.style.setProperty('--ac', metaDi(c.libro).colori.accent);
    const togliBtn = v.querySelector('.voce-togli');
    if (togliBtn) togliBtn.onclick = () => { delete S.salvati[c.id]; salva(); aggiornaBadge(); disegnaSalvati(); };
    const espBtn = v.querySelector('.voce-esp');
    if (espBtn) {
      const stEl = v.querySelector('.voce-storia');
      espBtn.onclick = () => { const ap = stEl.classList.toggle('aperta'); espBtn.textContent = ap ? T('riduci') : T('espandi'); };
    }
    v.querySelector('.voce-appunto').onclick = () => apriAppunto(c);
    const modBtn = v.querySelector('.voce-mod');
    if (modBtn) modBtn.onclick = () => apriMiaNota(c);
    v.querySelector('.voce-share').onclick = () => condividiScheda(c);
    box.append(v);
  }
}

// ---------- io: note, import, backup ----------
$('#ho-letto').onclick = () => {
  const d = oggi(); S.lettura[d] = S.lettura[d] || { n: 0, man: false };
  S.lettura[d].man = !S.lettura[d].man; aggiornaGiorno(); disegnaStorico(); disegnaSettimana();
  if (S.lettura[d].man) toast(T('segnato'));
};

$('#form-nota').onsubmit = (e) => {
  e.preventDefault();
  const f = new FormData(e.target);
  const c = { lingua: S.lingua, libro: f.get('libro').trim(), autore: '', titolo: f.get('titolo').trim(), testo: f.get('testo').trim(),
    storia: (f.get('storia') || '').trim(), pratica: (f.get('pratica') || '').trim(), tema: f.get('tema').trim(), origine: 'mia' };
  c.id = 'm' + hash(c.libro + '|' + c.titolo + '|' + Date.now());
  S.mie.push(c); premia('nota', c.id); e.target.reset(); disegnaFiltri(); disegnaFeed(); toast(T('aggiuntaFeed'));
};

$('#copia-prompt').onclick = async () => {
  const p = promptLibro(S.lingua);
  try { await navigator.clipboard.writeText(p); toast(T('promptCopiato')); }
  catch { $('#import-testo').value = p; toast(T('copiaDalRiquadro')); }
};

$('#importa').onclick = () => {
  const t = $('#import-testo').value.trim().replace(/^```(json)?/i, '').replace(/```$/, '').trim();
  try {
    const nuove = normalizza(JSON.parse(t), 'importata', S.lingua);
    if (!nuove.length) throw new Error('vuoto');
    const esistenti = new Set(tutteLingue().map((c) => c.id));
    const da = nuove.filter((c) => !esistenti.has(c.id));
    S.importate.push(...da); salva(); $('#import-testo').value = '';
    disegnaFiltri(); disegnaFeed(); toast(T('importate', da.length));
  } catch { toast(T('nonLeggo')); }
};

$('#esporta').onclick = () => {
  const a = el('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(S, null, 1)], { type: 'application/json' }));
  a.download = `senda-backup-${oggi()}.json`; a.click();
};
$('#ripristina').onchange = async (e) => {
  const f = e.target.files[0]; if (!f) return;
  try { S = Object.assign(statoVuoto(), JSON.parse(await f.text())); salva(); avvia(); toast(T('backupOk')); }
  catch { toast(T('fileNonValido')); }
};

// ---------- navigazione ----------
let homeDirty = true;
let homeScrollY = 0;
function muoviIndicatoreTab() {
  const ind = $('#tab-ind');
  const att = $('#tabs button.attiva');
  if (!ind || !att) return;
  ind.style.width = `${att.offsetWidth * 0.42}px`;
  ind.style.transform = `translateX(${att.offsetLeft + att.offsetWidth * 0.29}px)`;
}
function mostra(v) {
  const primaHome = $('#v-home');
  if (primaHome.classList.contains('attiva') && v !== 'home') homeScrollY = primaHome.scrollTop;
  document.querySelectorAll('.view').forEach((x) => x.classList.toggle('attiva', x.id === 'v-' + v));
  document.querySelectorAll('#tabs button').forEach((b) => b.classList.toggle('attiva', b.dataset.v === v));
  muoviIndicatoreTab();
  if (v === 'home') {
    if (homeDirty || !$('#home').childElementCount) { disegnaHome(); homeDirty = false; }
    requestAnimationFrame(() => { $('#v-home').scrollTop = homeScrollY; });
  }
  if (v === 'feed') requestAnimationFrame(aggiornaProfonditaFeed);
  if (v === 'ripasso') disegnaRipasso();
  if (v === 'salvati') disegnaSalvati();
  if (v === 'io') disegnaStorico();
  if (v === 'sentiero') disegnaSentiero(true);
}
addEventListener('resize', () => { muoviIndicatoreTab(); if ($('#v-feed').classList.contains('attiva')) aggiornaProfonditaFeed(); });
document.querySelectorAll('#tabs button').forEach((b) => (b.onclick = () => mostra(b.dataset.v)));
$('#apri-io').onclick = () => mostra('io');

let timerToast;
function toast(t) { const x = $('#toast'); x.textContent = t; x.classList.add('su'); clearTimeout(timerToast); timerToast = setTimeout(() => x.classList.remove('su'), 2200); }

async function avvia() {
  traduci();
  if (!S.attivita) { S.attivita = attivitaIniziali(); salva(); }
  try { LIBRERIA = normalizza(await (await fetch(`libri-${S.lingua}.json`, { cache: 'no-cache' })).json(), 'libreria', S.lingua); }
  catch { LIBRERIA = []; }
  if (filtroCat === null && !filtro) filtroCat = filtroBase();
  disegnaFiltri(); disegnaFeed(); disegnaSettimana(); aggiornaBadge(); disegnaTesta(); aggiornaBarraFeed();
  requestAnimationFrame(muoviIndicatoreTab);
  xpMostrati = xpTotale();
  homeDirty = true;
  if ($('#v-home').classList.contains('attiva')) { disegnaHome(); homeDirty = false; }
}
avvia();

if ('serviceWorker' in navigator && location.protocol !== 'file:') navigator.serviceWorker.register('sw.js');
// chiede al browser di non cancellare i dati dell'app quando il telefono libera spazio
if (navigator.storage && navigator.storage.persist) navigator.storage.persist();
