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
    eventi: [], fatte: {}, attivita: null, badge: {} };
}
let S;
try { S = Object.assign(statoVuoto(), JSON.parse(localStorage.getItem(CHIAVE) || '{}')); } catch { S = statoVuoto(); }
const salva = () => localStorage.setItem(CHIAVE, JSON.stringify(S));
const T = (k, ...a) => { const v = (TESTI[S.lingua] || TESTI.en)[k] ?? TESTI.en[k]; return typeof v === 'function' ? v(...a) : v; };
if (!S.attivita) { S.attivita = attivitaIniziali(); salva(); }
const raccolte = () => (S.raccolte.length ? S.raccolte : [T('raccoltaBase')]);

let LIBRERIA = []; // schede dal file libri-<lingua>.json
let filtro = null; // null = tutti
let filtroRaccolta = null;

// Dati di ogni libro (copertina, colori della categoria, sommario), per titolo.
const META = {};
const COLORI_BASE = { bg: '#172235', accent: '#D4B36B', text: '#EDEFE4' };
const metaDi = (libro) => META[libro] || { libro, autore: '', categoria: '', colori: COLORI_BASE, copertina: '' };

function normalizza(libri, origine, linguaDefault) {
  const out = [];
  for (const l of [].concat(libri)) {
    if (l.libro && !META[l.libro]) META[l.libro] = { libro: l.libro, autore: l.autore || '', categoria: l.categoria || '', cat: l.cat || '',
      colori: l.colori || COLORI_BASE, copertina: l.copertina || '', sommario: l.sommario || '' };
    for (const s of l.schede || []) {
      if (!s.titolo || !s.testo) continue;
      const lingua = l.lingua || linguaDefault;
      out.push({ id: hash(lingua + '|' + l.libro + '|' + s.titolo), lingua, categoria: l.categoria || '', libro: l.libro, autore: l.autore || '', titolo: s.titolo, testo: s.testo, tema: s.tema || '', origine });
    }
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
    b.onclick = () => { S.lingua = k; salva(); filtro = null; filtroCat = null; avvia(); mostra('io'); };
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
    box.append(el('div', 'sett', `${fatti}/5 ${fatti >= 5 ? '✓' : ''}`));
  }
  $('#ho-letto').textContent = S.lettura[oggi()]?.man ? T('oggiSegnato') : T('hoLetto');
}

function segnaVista(id) {
  const d = oggi();
  if (S.visti[id] === d) return;
  S.visti[id] = d;
  S.lettura[d] = S.lettura[d] || { n: 0, man: false };
  S.lettura[d].n++;
  premia('vista', id);
  if (S.lettura[d].n === SCHEDE_PER_GIORNO) { aggiornaGiorno(); disegnaSettimana(); toast(T('giornoFatto')); }
}

// ---------- feed ----------
function mescola(a) { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
const MIE = '__mie__';

let filtroCat = null; // null = tutte le categorie, MIE = solo le schede scritte da me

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
  const voci = [[null, T('tutti')], ...categorie.map((c) => [c, c])];
  if (tutteC.some((c) => c.origine === 'mia')) voci.push([MIE, T('leMie')]);
  const box = $('#filtri'); box.innerHTML = '';
  const prima = riga(voci, filtroCat, (v) => { filtroCat = v; filtro = null; });
  const lib = el('button', 'chip chip-lib', `▦ ${T('libreria')}`); lib.onclick = () => mostra('libreria');
  prima.prepend(lib);
  box.append(prima);
  // seconda riga: i libri della categoria scelta (o tutti, se i libri sono pochi e senza categoria)
  const libriDi = [...new Set(tutteC.filter((c) => filtroCat && filtroCat !== MIE ? c.categoria === filtroCat : !c.categoria && c.origine !== 'mia').map((c) => c.libro))];
  if (libriDi.length > 1 || (filtroCat && filtroCat !== MIE)) box.append(riga([[null, T('tutti')], ...libriDi.map((l) => [l, l])], filtro, (v) => { filtro = v; }));
  $('#elenco-libri').innerHTML = [...new Set(tutteC.map((c) => c.libro))].map((l) => `<option value="${esc(l)}">`).join('');
}

// ---------- copertine ----------
// Copertina vera se il pacchetto ha hasCover=true (coverPath), altrimenti una copertina tipografica
// con i colori della categoria. Se l'immagine non si carica, si torna al segnaposto.
function segnaposto(m, mini) {
  const d = el('div', 'copertina ph' + (mini ? ' mini' : ''));
  d.style.setProperty('--bg', m.colori.bg); d.style.setProperty('--ac', m.colori.accent); d.style.setProperty('--tx', m.colori.text);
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

function carta(c) {
  const s = S.salvati[c.id];
  const w = el('div', 'carta');
  w.innerHTML = `
    <div class="fonte"><span class="mini-cop"></span><div><b>${esc(c.libro)}</b>${c.autore ? '<br>' + esc(c.autore) : ''}</div></div>
    <h2>${esc(c.titolo)}</h2>
    <p>${esc(c.testo)}</p>
    <div class="spazio"></div>
    <div class="azioni">
      <span class="tema ${c.origine === 'mia' ? 'mia' : ''}">${c.origine === 'mia' ? T('tuaNota') : esc(c.tema)}</span>
      <button class="ico salva-btn ${s ? 'on' : ''}">${s ? T('salvata') : T('salva')}</button>
    </div>`;
  w.querySelector('.salva-btn').onclick = (e) => toggleSalva(c.id, e.currentTarget);
  w.querySelector('.mini-cop').replaceWith(copertina(c.libro, true));
  w.style.setProperty('--ac', metaDi(c.libro).colori.accent);
  return w;
}

// ---------- libreria: tutte le copertine per categoria ----------
function disegnaLibreria() {
  const box = $('#libreria'); box.innerHTML = '';
  const per = {};
  for (const c of tutte()) { const k = c.categoria || T('leMie'); (per[k] = per[k] || {}); (per[k][c.libro] = per[k][c.libro] || []).push(c.id); }
  for (const [cat, libri] of Object.entries(per)) {
    const m0 = metaDi(Object.keys(libri)[0]);
    const sez = el('section', 'lib-sez');
    sez.innerHTML = `<h2><i style="background:${esc(m0.colori.bg)};border-color:${esc(m0.colori.accent)}"></i>${esc(cat)}</h2>`;
    const griglia = el('div', 'lib-griglia');
    for (const [libro, ids] of Object.entries(libri)) {
      const viste = ids.filter((i) => S.visti[i]).length;
      const v = el('button', 'lib-voce');
      v.append(copertina(libro, false));
      v.append(el('div', 'lib-stato', `${viste}/${ids.length}${viste === ids.length ? ' ✓' : ''}`));
      v.onclick = () => { filtroCat = metaDi(libro).categoria || null; filtro = libro; mostra('feed'); disegnaFiltri(); disegnaFeed(); };
      griglia.append(v);
    }
    sez.append(griglia); box.append(sez);
  }
}

let osservatore;
function disegnaFeed() {
  let lista = tutte();
  if (filtroCat === MIE) lista = lista.filter((c) => c.origine === 'mia');
  else if (filtroCat) lista = lista.filter((c) => c.categoria === filtroCat);
  if (filtro) lista = lista.filter((c) => c.libro === filtro);
  const ordine = [...mescola(lista.filter((c) => !S.visti[c.id])), ...mescola(lista.filter((c) => S.visti[c.id]))];
  const feed = $('#feed'); feed.innerHTML = ''; feed.scrollTop = 0;
  osservatore?.disconnect();
  osservatore = new IntersectionObserver((voci) => {
    for (const v of voci) if (v.isIntersecting) segnaVista(v.target.dataset.id);
  }, { root: feed, threshold: 0.7 });
  // le schede si aggiungono a blocchi di 20 mentre scorri, così il feed resta leggero anche con centinaia di schede
  let fatte = 0;
  const fine = el('div', 'fine', `<div>${lista.length ? T('fineFeed', lista.length) : T('vuotoLingua')}</div>`);
  const altre = () => {
    for (const c of ordine.slice(fatte, fatte + 20)) {
      const s = el('div', 'scheda'); s.dataset.id = c.id; s.append(carta(c)); feed.insertBefore(s, fine); osservatore.observe(s);
    }
    fatte += 20;
  };
  feed.append(fine); altre();
  feed.onscroll = () => { if (fatte < ordine.length && feed.scrollTop + feed.clientHeight * 3 > feed.scrollHeight) altre(); };
}

// ---------- salvataggio ----------
function toggleSalva(id, bottone) {
  if (S.salvati[id]) {
    delete S.salvati[id]; salva();
    if (bottone) { bottone.classList.remove('on'); bottone.textContent = T('salva'); }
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
    if (bottone) { bottone.classList.add('on'); bottone.textContent = T('salvata'); }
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
  const w = carta(c); w.classList.add('nascosto');
  w.querySelector('.azioni').innerHTML = `<span class="tema">${esc(T('daRipassare', ids.length, s.raccolta))}</span>`;
  const sugg = el('div', 'suggerimento', T('prova'));
  w.onclick = () => {
    if (!w.classList.contains('nascosto')) return;
    w.classList.remove('nascosto'); sugg.remove();
    const az = el('div', 'riga');
    const no = el('button', '', T('nonRicordavo')); const si = el('button', 'primario', T('ricordavo'));
    no.onclick = (e) => { e.stopPropagation(); s.liv = 0; s.prossimo = piuGiorni(INTERVALLI[0]); premia('ripassoNo', id); fine(); };
    si.onclick = (e) => { e.stopPropagation(); s.liv = Math.min(s.liv + 1, INTERVALLI.length - 1); s.prossimo = piuGiorni(INTERVALLI[s.liv]); premia('ripasso', id); fine(); };
    az.append(no, si); box.append(az);
  };
  const fine = () => { segnaVista(id); salva(); aggiornaBadge(); disegnaRipasso(); };
  box.append(w, sugg);
}

// ---------- salvati ----------
function disegnaSalvati() {
  const miei = Object.entries(S.salvati).filter(([id]) => inLingua(id));
  const chips = $('#raccolte'); chips.innerHTML = '';
  const nomi = [...new Set(miei.map(([, s]) => s.raccolta))];
  for (const r of [null, ...nomi]) {
    const n = r === null ? miei.length : miei.filter(([, s]) => s.raccolta === r).length;
    const b = el('button', 'chip' + (r === filtroRaccolta ? ' attiva' : ''), `${esc(r ?? T('tutte'))} ${n}`);
    b.onclick = () => { filtroRaccolta = r; disegnaSalvati(); };
    chips.append(b);
  }
  const box = $('#salvati'); box.innerHTML = '';
  const voci = miei.filter(([, s]) => filtroRaccolta === null || s.raccolta === filtroRaccolta)
    .sort((a, b) => (b[1].quando || '').localeCompare(a[1].quando || ''));
  if (!voci.length) box.append(el('div', 'vuoto', T('nessunaSalvata')));
  for (const [id, s] of voci) {
    const c = perId(id);
    const v = el('div', 'voce', `
      <div class="meta"><span>${esc(c.libro)} · ${esc(s.raccolta)}</span><button>${T('togli')}</button></div>
      <h3>${esc(c.titolo)}</h3><p>${esc(c.testo)}</p>`);
    v.querySelector('button').onclick = () => { delete S.salvati[id]; salva(); aggiornaBadge(); disegnaSalvati(); };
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
  const c = { lingua: S.lingua, libro: f.get('libro').trim(), autore: '', titolo: f.get('titolo').trim(), testo: f.get('testo').trim(), tema: f.get('tema').trim(), origine: 'mia' };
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
function mostra(v) {
  document.querySelectorAll('.view').forEach((x) => x.classList.toggle('attiva', x.id === 'v-' + v));
  document.querySelectorAll('#tabs button').forEach((b) => b.classList.toggle('attiva', b.dataset.v === (v === 'libreria' ? 'feed' : v)));
  if (v === 'libreria') disegnaLibreria();
  if (v === 'ripasso') disegnaRipasso();
  if (v === 'salvati') disegnaSalvati();
  if (v === 'io') disegnaStorico();
  if (v === 'sentiero') disegnaSentiero();
}
document.querySelectorAll('#tabs button').forEach((b) => (b.onclick = () => mostra(b.dataset.v)));
$('#lib-indietro').onclick = () => mostra('feed');

let timerToast;
function toast(t) { const x = $('#toast'); x.textContent = t; x.classList.add('su'); clearTimeout(timerToast); timerToast = setTimeout(() => x.classList.remove('su'), 2200); }

async function avvia() {
  traduci();
  if (!S.attivita) { S.attivita = attivitaIniziali(); salva(); }
  try { LIBRERIA = normalizza(await (await fetch(`libri-${S.lingua}.json`, { cache: 'no-cache' })).json(), 'libreria', S.lingua); }
  catch { LIBRERIA = []; }
  disegnaFiltri(); disegnaFeed(); disegnaSettimana(); aggiornaBadge(); disegnaTesta();
}
avvia();

if ('serviceWorker' in navigator && location.protocol !== 'file:') navigator.serviceWorker.register('sw.js');
// chiede al browser di non cancellare i dati dell'app quando il telefono libera spazio
if (navigator.storage && navigator.storage.persist) navigator.storage.persist();
