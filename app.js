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
const COLORI_BASE = { bg: '#172235', accent: '#D4B36B', coverAccent: '#D4B36B', text: '#EDEFE4' };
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
  aggiornaBarraFeed();
  premia('vista', id);
  if (S.lettura[d].n === SCHEDE_PER_GIORNO) { aggiornaGiorno(); disegnaSettimana(); festa(T('giornoFatto'), '📖'); }
  const c = perId(id);
  if (c && primaVolta) { const ids = tutte().filter((x) => x.libro === c.libro).map((x) => x.id); if (ids.length > 1 && ids.every((i) => S.visti[i])) festa(T('libroCompletato'), null, c.libro); }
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
  box.append(riga(voci, filtroCat, (v) => { filtroCat = v; filtro = null; }));
  // seconda riga: i libri della categoria scelta (o tutti, se i libri sono pochi e senza categoria)
  const libriDi = [...new Set(tutteC.filter((c) => filtroCat && filtroCat !== MIE ? c.categoria === filtroCat : !c.categoria && c.origine !== 'mia').map((c) => c.libro))];
  if (libriDi.length > 1 || (filtroCat && filtroCat !== MIE)) box.append(riga([[null, T('tutti')], ...libriDi.map((l) => [l, l])], filtro, (v) => { filtro = v; }));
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

const SVG_SHARE = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7"/><polyline points="16 6 12 2 8 6"/><line x1="12" y1="2" x2="12" y2="15"/></svg>';
const svgSegnalibro = (on) => `<svg viewBox="0 0 24 24" width="16" height="16" fill="${on ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"/></svg>`;
function aggiornaBtnSalva(btn, on) {
  btn.classList.toggle('on', !!on);
  btn.innerHTML = `${svgSegnalibro(on)}<span>${esc(on ? T('salvata') : T('salva'))}</span>`;
}
async function condividiScheda(c) {
  vibra(10);
  const righe = [`${c.titolo}`, '', c.testo];
  if (c.storia) righe.push('', `${T('storiaLabel')}: ${c.storia}`);
  if (c.pratica) righe.push('', `${T('praticaLabel')}: ${c.pratica}`);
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
  const w = el('div', 'carta');
  w.style.setProperty('--bg', m.colori.bg);
  w.style.setProperty('--ac', m.colori.accent);
  const pos = c.totaleLibro > 1 && c.indice ? `<span class="scheda-pos">${c.indice}/${c.totaleLibro}</span>` : '';
  const storiaHtml = c.storia ? `<div class="storia"><div class="storia-lab">${esc(T('storiaLabel'))}</div><p>${esc(c.storia)}</p></div>` : '';
  const praticaHtml = c.pratica ? `<div class="pratica"><span class="pratica-ico">→</span><div><b>${esc(T('praticaLabel'))}:</b> ${esc(c.pratica)}</div></div>` : '';
  w.innerHTML = `
    <div class="fonte" ${!inRipasso && c.origine !== 'mia' ? 'role="button" tabindex="0"' : ''}>
      <span class="mini-cop"></span>
      <div class="fonte-testo"><b>${esc(c.libro)}</b>${c.autore ? '<br>' + esc(c.autore) : ''}</div>
      ${pos}
    </div>
    <div class="carta-corpo">
      <h2>${esc(c.titolo)}</h2>
      <p class="concetto">${esc(c.testo)}</p>
      ${storiaHtml}
      ${praticaHtml}
    </div>
    <div class="azioni">
      <span class="tema ${c.origine === 'mia' ? 'mia' : ''}">${c.origine === 'mia' ? T('tuaNota') : esc(c.tema)}</span>
      <button type="button" class="ico copia-btn" aria-label="${esc(T('condividi'))}" title="${esc(T('condividi'))}">${SVG_SHARE}</button>
      <button type="button" class="ico salva-btn"></button>
    </div>`;
  const salvaBtn = w.querySelector('.salva-btn');
  aggiornaBtnSalva(salvaBtn, !!s);
  salvaBtn.onclick = (e) => { e.stopPropagation(); vibra(14); toggleSalva(c.id, salvaBtn); };
  w.querySelector('.copia-btn').onclick = (e) => { e.stopPropagation(); condividiScheda(c); };
  const fonte = w.querySelector('.fonte');
  if (!inRipasso && c.origine !== 'mia') {
    fonte.classList.add('cliccabile');
    fonte.onclick = (e) => { e.stopPropagation(); vibra(10); apriLibro(c.libro); };
  }
  w.querySelector('.mini-cop').replaceWith(copertina(c.libro, true));
  if (!inRipasso) {
    let ultimoTap = 0;
    const corpo = w.querySelector('.carta-corpo');
    corpo.addEventListener('touchend', (e) => {
      const ora = Date.now();
      if (ora - ultimoTap < 310 && ora - ultimoTap > 40) {
        const pulse = el('div', 'cuore-tap', svgSegnalibro(true));
        w.append(pulse); setTimeout(() => pulse.remove(), 700);
        vibra(15);
        toggleSalva(c.id, salvaBtn);
      }
      ultimoTap = ora;
    }, { passive: true });
    corpo.addEventListener('dblclick', () => {
      const pulse = el('div', 'cuore-tap', svgSegnalibro(true));
      w.append(pulse); setTimeout(() => pulse.remove(), 700);
      vibra(15);
      toggleSalva(c.id, salvaBtn);
    });
  }
  return w;
}

let osservatore;
function disegnaFeed(vaiAId = null) {
  let lista = tutte();
  if (filtroCat === MIE) lista = lista.filter((c) => c.origine === 'mia');
  else if (filtroCat) lista = lista.filter((c) => c.categoria === filtroCat);
  if (filtro) lista = lista.filter((c) => c.libro === filtro);
  // se si salta a una scheda precisa di un libro, si mantiene l'ordine naturale del libro
  const ordine = (filtro && vaiAId)
    ? lista
    : [...(filtro ? lista.filter((c) => !S.visti[c.id]) : mescola(lista.filter((c) => !S.visti[c.id]))),
       ...(filtro ? lista.filter((c) => S.visti[c.id]) : mescola(lista.filter((c) => S.visti[c.id])))];
  const feed = $('#feed'); feed.innerHTML = ''; feed.scrollTop = 0;
  aggiornaBarraFeed();
  osservatore?.disconnect();
  osservatore = new IntersectionObserver((voci) => {
    for (const v of voci) if (v.isIntersecting) { v.target.classList.add('dentro'); segnaVista(v.target.dataset.id); }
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
    });
  }
  feed.onscroll = () => { if (fatte < ordine.length && feed.scrollTop + feed.clientHeight * 3 > feed.scrollHeight) altre(); };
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
    no.onclick = (e) => { e.stopPropagation(); vibra(10); s.liv = 0; s.prossimo = piuGiorni(INTERVALLI[0]); premia('ripassoNo', id); fine(); };
    si.onclick = (e) => { e.stopPropagation(); vibra(18); s.liv = Math.min(s.liv + 1, INTERVALLI.length - 1); s.prossimo = piuGiorni(INTERVALLI[s.liv]); premia('ripasso', id); fine(); };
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
      <h3>${esc(c.titolo)}</h3><p>${esc(c.testo)}</p>
      ${c.storia ? `<p class="voce-storia">${esc(c.storia)}</p>` : ''}
      ${c.pratica ? `<div class="voce-pratica">→ ${esc(c.pratica)}</div>` : ''}`);
    v.style.setProperty('--ac', metaDi(c.libro).colori.accent);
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
function mostra(v) {
  const primaHome = $('#v-home');
  if (primaHome.classList.contains('attiva') && v !== 'home') homeScrollY = primaHome.scrollTop;
  document.querySelectorAll('.view').forEach((x) => x.classList.toggle('attiva', x.id === 'v-' + v));
  document.querySelectorAll('#tabs button').forEach((b) => b.classList.toggle('attiva', b.dataset.v === v));
  if (v === 'home') {
    if (homeDirty || !$('#home').childElementCount) { disegnaHome(); homeDirty = false; }
    requestAnimationFrame(() => { $('#v-home').scrollTop = homeScrollY; });
  }
  if (v === 'ripasso') disegnaRipasso();
  if (v === 'salvati') disegnaSalvati();
  if (v === 'io') disegnaStorico();
  if (v === 'sentiero') disegnaSentiero();
}
document.querySelectorAll('#tabs button').forEach((b) => (b.onclick = () => mostra(b.dataset.v)));
$('#apri-io').onclick = () => mostra('io');

let timerToast;
function toast(t) { const x = $('#toast'); x.textContent = t; x.classList.add('su'); clearTimeout(timerToast); timerToast = setTimeout(() => x.classList.remove('su'), 2200); }

async function avvia() {
  traduci();
  if (!S.attivita) { S.attivita = attivitaIniziali(); salva(); }
  try { LIBRERIA = normalizza(await (await fetch(`libri-${S.lingua}.json`, { cache: 'no-cache' })).json(), 'libreria', S.lingua); }
  catch { LIBRERIA = []; }
  disegnaFiltri(); disegnaFeed(); disegnaSettimana(); aggiornaBadge(); disegnaTesta(); aggiornaBarraFeed();
  xpMostrati = xpTotale();
  homeDirty = true;
  if ($('#v-home').classList.contains('attiva')) { disegnaHome(); homeDirty = false; }
}
avvia();

if ('serviceWorker' in navigator && location.protocol !== 'file:') navigator.serviceWorker.register('sw.js');
// chiede al browser di non cancellare i dati dell'app quando il telefono libera spazio
if (navigator.storage && navigator.storage.persist) navigator.storage.persist();
