// Sessione da 15 minuti, ascolto delle schede con la voce del telefono, percorsi a tema.
// Idee prese da 4books (durata fissa, audio, percorsi) e adattate alle schede brevi di Senda.

Object.assign(ICONE, {
  timer: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="13" r="8"/><polyline points="12 9 12 13 14.5 15"/><line x1="9.5" y1="2.5" x2="14.5" y2="2.5"/></svg>',
  audio: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5v14l-4.5-4.5H4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.3 5.8a9 9 0 0 1 0 12.4"/></svg>',
  stop: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="6.5" y="6.5" width="11" height="11" rx="2" fill="currentColor"/></svg>',
  percorso: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="6" cy="18" r="2.2"/><circle cx="18" cy="6" r="2.2"/><path d="M8.2 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.8"/></svg>',
});

// ================= SESSIONE DA 15 MINUTI =================
// Il tempo scorre solo con il Feed davanti e lo schermo acceso. A fine sessione il giorno conta come letto.
const DURATA_SESSIONE = 15 * 60 * 1000;
let tickSessione = 0, ultimoTick = 0;

const sessioneAttiva = () => !!S.sessione && S.sessione.d === oggi() && S.sessione.restante > 0;
const mmss = (ms) => { const s = Math.ceil(ms / 1000); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };

// libro da cui partire: l'ultimo iniziato e non finito, altrimenti nessuno (tutto il Feed)
function libroPerSessione() {
  const st = statoLibri().filter((s) => s.viste > 0 && s.viste < s.ids.length).sort((a, b) => b.ultima.localeCompare(a.ultima));
  return st[0]?.libro || null;
}

function avviaSessione(libro = undefined) {
  if (!sessioneAttiva()) {
    S.sessione = { d: oggi(), restante: DURATA_SESSIONE, libro: libro === undefined ? libroPerSessione() : libro };
    salva(); toast(T('sessioneAvviata'));
  }
  const l = S.sessione.libro;
  filtroCat = l ? metaDi(l).categoria || null : null; filtro = l || null;
  disegnaFiltri(); disegnaFeed(); mostra('feed');
  disegnaSessione(); partiTick();
}

function chiudiSessione(completata) {
  if (completata) {
    const d = oggi();
    S.lettura[d] = S.lettura[d] || { n: 0, man: false };
    S.lettura[d].man = true;
    S.sessioni = S.sessioni || {}; S.sessioni[d] = (S.sessioni[d] || 0) + 1;
    S.sessione = null; salva();
    aggiornaGiorno(); disegnaSettimana(); aggiornaBarraFeed(); homeDirty = true;
    vibra(30); festa(T('sessioneFatta'), 'libro');
  } else {
    S.sessione = null; salva();
  }
  clearInterval(tickSessione); tickSessione = 0;
  disegnaSessione();
}

function partiTick() {
  if (tickSessione || !sessioneAttiva()) return;
  ultimoTick = performance.now();
  tickSessione = setInterval(() => {
    const ora = performance.now(); const dt = ora - ultimoTick; ultimoTick = ora;
    if (!sessioneAttiva()) { chiudiSessione(false); return; }
    const corre = !document.hidden && $('#v-feed').classList.contains('attiva') && !document.querySelector('dialog[open]');
    if (corre) {
      S.sessione.restante -= Math.min(dt, 2000); // dopo una pausa lunga del telefono non si recupera tempo
      if (S.sessione.restante <= 0) { chiudiSessione(true); return; }
      if (Math.round(S.sessione.restante / 1000) % 10 === 0) salva();
    }
    disegnaSessione(corre);
  }, 500);
}

function disegnaSessione(corre = true) {
  let bar = $('#sessione');
  if (!sessioneAttiva()) { bar?.remove(); return; }
  if (!bar) {
    bar = el('div', '', `<span class="sess-ico">${ICONE.timer}</span><b class="sess-tempo"></b><span class="sess-libro"></span><button type="button" class="sess-fine"></button><i class="sess-prog"></i>`);
    bar.id = 'sessione';
    $('#feed-prog').before(bar);
    bar.querySelector('.sess-fine').onclick = () => { if (confirm(T('sessioneConferma'))) chiudiSessione(false); };
  }
  bar.querySelector('.sess-tempo').textContent = mmss(S.sessione.restante);
  bar.querySelector('.sess-libro').textContent = corre ? (S.sessione.libro || T('tutti')) : T('sessionePausa');
  bar.querySelector('.sess-fine').textContent = T('sessioneFine');
  bar.querySelector('.sess-prog').style.width = `${(1 - S.sessione.restante / DURATA_SESSIONE) * 100}%`;
  bar.classList.toggle('in-pausa', !corre);
}

// se si riapre l'app a metà sessione, si riprende da dove era
if (S.sessione && !sessioneAttiva()) { S.sessione = null; salva(); }
if (sessioneAttiva()) requestAnimationFrame(() => { disegnaSessione(false); partiTick(); });
document.addEventListener('visibilitychange', () => { ultimoTick = performance.now(); if (document.hidden) { if (sessioneAttiva()) salva(); fermaAscolto(); } });

// ================= ASCOLTO =================
// Legge la storia, gira la scheda, legge la lezione e passa alla scheda dopo, finché non lo fermi.
const puoParlare = 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window;
const Ascolto = { id: null, giro: 0, scorreDaSolo: false, w: null };

function voceDi(lingua) {
  const voci = speechSynthesis.getVoices().filter((v) => v.lang.replace('_', '-').toLowerCase().startsWith(lingua));
  const punti = (v) => (/natural|neural|enhanced|premium|online/i.test(v.name) ? 4 : 0) + (/google/i.test(v.name) ? 2 : 0) + (v.localService ? 0 : 1);
  return voci.sort((a, b) => punti(b) - punti(a))[0] || null;
}
if (puoParlare) speechSynthesis.getVoices(); // su Chrome le voci arrivano dopo la prima richiesta

// frasi brevi: su alcuni telefoni una frase lunga viene tagliata dopo 15 secondi
function pezzi(testi) {
  const out = [];
  for (const t of testi) for (const f of (t.match(/[^.!?…]+[.!?…»"”]*\s*/g) || [t])) if (f.trim()) out.push(f.trim());
  return out;
}

function parla(testi, lingua, giro, fine) {
  const lista = pezzi(testi); const voce = voceDi(lingua);
  const una = (i) => {
    if (giro !== Ascolto.giro) return;
    if (i >= lista.length) { fine(); return; }
    const u = new SpeechSynthesisUtterance(lista[i]);
    u.lang = voce?.lang || lingua; if (voce) u.voice = voce; u.rate = 1.02;
    u.onend = () => una(i + 1);
    u.onerror = (e) => { if (e.error !== 'interrupted' && e.error !== 'canceled') una(i + 1); };
    Ascolto.u = u; // tiene vivo l'oggetto: Chrome a volte perde l'evento di fine
    speechSynthesis.speak(u);
  };
  una(0);
}

function segnaBtnAscolto(w, on) {
  const b = w?.querySelector('.ascolta-btn'); if (!b) return;
  b.classList.toggle('on', on); b.innerHTML = on ? ICONE.stop : ICONE.audio;
  b.setAttribute('aria-label', T(on ? 'fermaAscolto' : 'ascolta'));
  w.classList.toggle('in-ascolto', on);
}

function fermaAscolto() {
  if (!puoParlare) return;
  Ascolto.giro++; speechSynthesis.cancel();
  segnaBtnAscolto(Ascolto.w, false); Ascolto.id = null; Ascolto.w = null;
}

function ascoltaCarta(w, c) {
  if (!puoParlare) return;
  if (Ascolto.id === c.id) { fermaAscolto(); return; }
  fermaAscolto();
  const lingua = (c.lingua || S.lingua).toLowerCase();
  if (!voceDi(lingua) && speechSynthesis.getVoices().length) toast(T('nienteVoce'));
  const giro = ++Ascolto.giro; Ascolto.id = c.id; Ascolto.w = w; segnaBtnAscolto(w, true);
  const lezione = [`${T('ideaLabel')}.`, c.testo, c.pratica ? `${T('praticaLabel')}: ${c.pratica}` : ''].filter(Boolean);
  const dopo = () => { if (giro === Ascolto.giro) prossimaInAscolto(w); };
  if (w.classList.contains('a-due-lati') && !w.classList.contains('girata')) {
    parla([c.titolo, c.storia], lingua, giro, () => {
      giraCarta(w, c, 1);
      setTimeout(() => parla(lezione, lingua, giro, dopo), 700);
    });
  } else {
    parla([c.titolo, ...(w.classList.contains('a-due-lati') ? [] : [c.storia || '']), ...lezione], lingua, giro, dopo);
  }
}

function prossimaInAscolto(w) {
  segnaBtnAscolto(w, false); Ascolto.id = null; Ascolto.w = null;
  const s = w.closest('.scheda')?.nextElementSibling;
  if (!s || !s.classList.contains('scheda')) return;
  Ascolto.scorreDaSolo = true;
  s.scrollIntoView({ behavior: riduciMovimento() ? 'instant' : 'smooth' });
  setTimeout(() => {
    Ascolto.scorreDaSolo = false;
    const c = perId(s.dataset.id); const w2 = s.querySelector('.carta');
    if (c && w2 && $('#v-feed').classList.contains('attiva')) ascoltaCarta(w2, c);
  }, 900);
}

// se scorri tu verso un'altra scheda, la voce si ferma
let timerScorriAscolto = 0;
$('#feed').addEventListener('scroll', () => {
  if (!Ascolto.id || Ascolto.scorreDaSolo) return;
  clearTimeout(timerScorriAscolto);
  timerScorriAscolto = setTimeout(() => {
    const feed = $('#feed'); const s = Ascolto.w?.closest('.scheda');
    if (!s || !s.isConnected || Math.abs(s.offsetTop - feed.scrollTop) > feed.clientHeight * 0.5) fermaAscolto();
  }, 180);
}, { passive: true });
document.querySelectorAll('#tabs button').forEach((b) => b.addEventListener('click', () => { if (b.dataset.v !== 'feed') fermaAscolto(); }));

// ================= PERCORSI =================
let PERCORSI = [];
async function caricaPercorsi() {
  try { PERCORSI = await (await fetch(`percorsi-${S.lingua}.json`, { cache: 'no-cache' })).json(); }
  catch { PERCORSI = []; }
  homeDirty = true;
  if ($('#v-home').classList.contains('attiva')) { disegnaHome(); homeDirty = false; }
}
caricaPercorsi();

function statoPercorso(p) {
  const per = new Map(statoLibri().map((s) => [s.libro, s]));
  const libri = p.libri.map((l) => per.get(l)).filter(Boolean);
  const finiti = libri.filter((s) => s.viste === s.ids.length).length;
  const viste = libri.reduce((a, s) => a + s.viste, 0), tot = libri.reduce((a, s) => a + s.ids.length, 0);
  return { libri, finiti, perc: tot ? Math.round((viste / tot) * 100) : 0, prossimo: libri.find((s) => s.viste < s.ids.length) || null };
}

function rigaPercorsi() {
  if (!PERCORSI.length) return null;
  const sez = el('section', 'home-riga entra');
  sez.innerHTML = `<h2><span class="ic-titolo">${ICONE.percorso}</span><span>${esc(T('percorsi'))}</span></h2>`;
  const scorre = el('div', 'home-scorre percorsi-scorre');
  PERCORSI.forEach((p, i) => {
    const st = statoPercorso(p); if (!st.libri.length) return;
    const t = el('button', 'percorso-tessera' + (st.finiti === st.libri.length ? ' fatto' : ''));
    t.style.setProperty('--i', i);
    const pila = el('div', 'percorso-pila');
    st.libri.slice(0, 3).forEach((s) => pila.append(copertina(s.libro, true)));
    t.append(pila, el('div', 'percorso-testo', `<b>${esc(p.titolo)}</b><small>${T('percorsoLibri', st.finiti, st.libri.length)}</small>
      <div class="barretta"><i data-perc="${st.perc}"></i></div>`));
    t.onclick = () => { vibra(10); apriPercorso(p); };
    scorre.append(t);
  });
  sez.append(scorre);
  return sez;
}

function apriPercorso(p) {
  const st = statoPercorso(p);
  const dlg = $('#dlg-libro'); dlg.innerHTML = ''; dlg.classList.remove('chiude');
  dlg.style.removeProperty('--bg'); dlg.style.removeProperty('--ac');
  dlg.append(el('div', 'libro-maniglia'));
  const chiudiBtn = el('button', 'libro-chiudi', ICONE.chiudi);
  chiudiBtn.type = 'button'; chiudiBtn.setAttribute('aria-label', T('riduci'));
  dlg.append(chiudiBtn, el('div', 'percorso-testa', `<span class="libro-cat">${ICONE.percorso}${esc(T('percorso'))}</span><h2>${esc(p.titolo)}</h2>
    <p>${esc(p.sottotitolo || '')}</p><div class="barra"><i data-perc="${st.perc}" style="width:0"></i></div><small>${T('percorsoLibri', st.finiti, st.libri.length)}</small>`));
  const lista = el('ol', 'libro-lista percorso-lista');
  st.libri.forEach((s, i) => {
    const fatto = s.viste === s.ids.length; const m = metaDi(s.libro);
    const li = el('li', fatto ? 'vista' : '', `<span>${fatto ? ICONE.spunta : i + 1}</span><div class="pl-cop"></div><b>${esc(s.libro)}<small>${esc(m.autore)} · ${s.viste}/${s.ids.length}</small></b><em>${ICONE.chevron}</em>`);
    li.querySelector('.pl-cop').append(copertina(s.libro, true));
    li.style.setProperty('--i', i);
    li.onclick = () => { vibra(10); chiudiLibro(dlg, () => apriLibro(s.libro)); };
    lista.append(li);
  });
  dlg.append(lista);
  if (st.prossimo) {
    const vai = el('button', 'primario libro-leggi', st.finiti || st.prossimo.viste ? T('percorsoContinua') : T('percorsoInizia'));
    vai.onclick = () => {
      vibra(12);
      chiudiLibro(dlg, () => { filtroCat = metaDi(st.prossimo.libro).categoria || null; filtro = st.prossimo.libro; disegnaFiltri(); disegnaFeed(); mostra('feed'); });
    };
    dlg.append(vai);
  } else dlg.append(el('p', 'percorso-fatto', `${ICONE.spunta} ${esc(T('percorsoFatto'))}`));
  chiudiBtn.onclick = () => chiudiLibro(dlg);
  dlg.onclick = (e) => { if (e.target === dlg) chiudiLibro(dlg); };
  dlg.oncancel = (e) => { e.preventDefault(); chiudiLibro(dlg); };
  dlg.showModal(); animaRiempimenti(dlg);
}
