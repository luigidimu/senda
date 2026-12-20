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
  filtroCat = l ? metaDi(l).categoria || null : filtroBase(); filtro = l || null;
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
    u.lang = voce?.lang || lingua; if (voce) u.voice = voce; u.rate = velocitaVoce(); // la velocità nuova vale dalla frase dopo
    u.onend = () => una(i + 1);
    u.onerror = (e) => { if (e.error !== 'interrupted' && e.error !== 'canceled') una(i + 1); };
    Ascolto.u = u; // tiene vivo l'oggetto: Chrome a volte perde l'evento di fine
    speechSynthesis.speak(u);
  };
  una(0);
}

function segnaBtnAscolto(w, on) {
  if (on) mostraPlayer(); 
  const b = w?.querySelector('.ascolta-btn'); if (!b) return;
  b.classList.toggle('on', on); b.innerHTML = on ? ICONE.stop : ICONE.audio;
  b.setAttribute('aria-label', T(on ? 'fermaAscolto' : 'ascolta'));
  w.classList.toggle('in-ascolto', on);
}

function fermaAscolto() {
  if (!puoParlare) return;
  Ascolto.giro++; speechSynthesis.cancel();
  segnaBtnAscolto(Ascolto.w, false); Ascolto.id = null; Ascolto.w = null; nascondiPlayer();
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
  if (!s || !s.classList.contains('scheda')) { nascondiPlayer(); return; }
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

// ---------- barra dell'ascolto: velocità e stop ----------
const VELOCITA = [1, 1.25, 1.5, 1.75];
const velocitaVoce = () => (VELOCITA.includes(S.velocita) ? S.velocita : 1);
const fmtVel = (v) => `${String(v).replace('.', S.lingua === 'en' ? '.' : ',')}×`;
function mostraPlayer() {
  let p = $('#player');
  if (!p) {
    p = el('div', '', `<span class="pl-onda" aria-hidden="true"><i></i><i></i><i></i></span><span class="pl-testo"></span>
      <button type="button" class="pl-vel"></button><button type="button" class="pl-stop">${ICONE.stop}</button>`);
    p.id = 'player';
    $('#feed').after(p);
    p.querySelector('.pl-vel').onclick = () => {
      vibra(8); S.velocita = VELOCITA[(VELOCITA.indexOf(velocitaVoce()) + 1) % VELOCITA.length]; salva();
      p.querySelector('.pl-vel').textContent = fmtVel(velocitaVoce());
    };
    p.querySelector('.pl-stop').onclick = () => { vibra(8); fermaAscolto(); };
  }
  p.querySelector('.pl-testo').textContent = T('inAscolto');
  p.querySelector('.pl-vel').textContent = fmtVel(velocitaVoce());
  p.querySelector('.pl-vel').setAttribute('aria-label', T('velocitaVoce'));
  p.querySelector('.pl-stop').setAttribute('aria-label', T('fermaAscolto'));
  p.hidden = false;
}
function nascondiPlayer() { const p = $('#player'); if (p) p.hidden = true; }

// ================= RICERCA =================
// Cerca in titolo, storia, idea, pratica, libro, autore, tema e nei tuoi appunti. Senza accenti e maiuscole.
const piano = (t) => String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

function cerca(q) {
  const parole = piano(q).split(/\s+/).filter((p) => p.length > 1);
  if (!parole.length) return [];
  const out = [];
  for (const c of tutte()) {
    const campi = { titolo: piano(c.titolo), libro: piano(c.libro + ' ' + c.autore), tema: piano(c.tema),
      testo: piano(c.testo), storia: piano(c.storia), pratica: piano(c.pratica), nota: piano(S.note[c.id]) };
    let punti = 0, ok = true;
    for (const p of parole) {
      const pp = (campi.titolo.includes(p) ? 6 : 0) + (campi.libro.includes(p) ? 4 : 0) + (campi.tema.includes(p) ? 3 : 0)
        + (campi.testo.includes(p) ? 2 : 0) + (campi.nota.includes(p) ? 2 : 0) + (campi.storia.includes(p) || campi.pratica.includes(p) ? 1 : 0);
      if (!pp) { ok = false; break; }
      punti += pp;
    }
    if (ok) out.push({ c, punti });
  }
  return out.sort((a, b) => b.punti - a.punti).slice(0, 60).map((x) => x.c);
}

// estratto attorno alla prima parola trovata, con la parola evidenziata
function estratto(c, q) {
  const parole = piano(q).split(/\s+/).filter((p) => p.length > 1);
  const testi = [c.testo, c.storia, c.pratica, S.note[c.id] || ''];
  let t = c.testo, i = -1, p0 = '';
  for (const x of testi) { const px = piano(x); const p = parole.find((w) => px.includes(w)); if (p) { t = x; i = px.indexOf(p); p0 = p; break; } }
  let da = Math.max(0, i - 50); if (i < 0) da = 0;
  let pezzo = t.slice(da, da + 150);
  if (da > 0) pezzo = '…' + pezzo; if (da + 150 < t.length) pezzo += '…';
  let html = esc(pezzo);
  for (const w of parole) {
    // evidenzia anche le forme con accenti: confronto sul testo senza accenti, carattere per carattere
    const pz = piano(pezzo); let k = pz.indexOf(w);
    if (k >= 0 && w === p0) { const vero = pezzo.slice(k, k + w.length); html = html.replace(esc(vero), `<mark>${esc(vero)}</mark>`); }
  }
  return html;
}

function apriRicerca() {
  let dlg = $('#dlg-cerca');
  if (!dlg) {
    dlg = el('dialog', '', `<div class="cerca-testa"><span class="cerca-ico">${ICONE.cerca}</span>
      <input type="search" enterkeyhint="search" autocomplete="off"><button type="button" class="cerca-chiudi">${ICONE.chiudi}</button></div>
      <div class="cerca-info"></div><ol class="cerca-lista"></ol>`);
    dlg.id = 'dlg-cerca'; document.body.append(dlg);
    const input = dlg.querySelector('input'); let timer = 0;
    input.oninput = () => { clearTimeout(timer); timer = setTimeout(() => disegnaRisultati(input.value), 140); };
    dlg.querySelector('.cerca-chiudi').onclick = () => dlg.close();
    dlg.onclick = (e) => { if (e.target === dlg) dlg.close(); };
  }
  const input = dlg.querySelector('input');
  input.placeholder = T('cercaPh'); dlg.querySelector('.cerca-chiudi').setAttribute('aria-label', T('riduci'));
  disegnaRisultati(input.value);
  dlg.showModal(); setTimeout(() => { input.focus(); input.select(); }, 60);
}

function disegnaRisultati(q) {
  const dlg = $('#dlg-cerca'); const lista = dlg.querySelector('.cerca-lista'); const info = dlg.querySelector('.cerca-info');
  lista.innerHTML = '';
  if (piano(q).replace(/\s/g, '').length < 2) { info.textContent = T('cercaVuoto'); return; }
  const ris = cerca(q);
  info.textContent = ris.length ? T('cercaTrovate', ris.length) : T('cercaNiente');
  ris.forEach((c, i) => {
    const li = el('li', S.visti[c.id] ? 'vista' : '');
    li.style.setProperty('--ac', metaDi(c.libro).colori.accent); li.style.setProperty('--i', Math.min(i, 12));
    li.innerHTML = `<div class="cr-cop"></div><div class="cr-testo"><b>${esc(c.titolo)}</b><span class="cr-libro">${esc(c.libro)}${c.tema ? ' · ' + esc(c.tema) : ''}</span><p>${estratto(c, q)}</p></div>`;
    li.querySelector('.cr-cop').append(copertina(c.libro, true));
    li.onclick = () => {
      vibra(10); dlg.close();
      filtroCat = c.origine === 'mia' ? MIE : (c.categoria || null); filtro = c.origine === 'mia' ? null : c.libro;
      disegnaFiltri(); disegnaFeed(c.id); mostra('feed');
    };
    lista.append(li);
  });
}

ICONE.cerca = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><line x1="16" y1="16" x2="20.5" y2="20.5"/></svg>';
ICONE.campana = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/></svg>';
{
  const b = el('button', '', ICONE.cerca); b.id = 'apri-cerca'; b.type = 'button'; b.setAttribute('aria-label', T('cercaPh'));
  $('#apri-io').before(b);
  b.onclick = () => { vibra(8); fermaAscolto(); apriRicerca(); };
}

// ================= PROMEMORIA =================
// Una web app non può suonare a un'ora fissa senza un server: il promemoria lo fa il calendario del telefono,
// con un evento che si ripete e porta dritto a Senda.
const URL_SENDA = 'https://luigidimu.github.io/senda/';
function eventoPromemoria(ora, giorni) {
  const [h, m] = ora.split(':').map(Number);
  const d = new Date(); d.setHours(h, m, 0, 0); if (d < new Date()) d.setDate(d.getDate() + 1);
  if (giorni === 'feriali') while ([0, 6].includes(d.getDay())) d.setDate(d.getDate() + 1);
  const fine = new Date(d.getTime() + 15 * 60000);
  const f = (x) => `${x.getFullYear()}${String(x.getMonth() + 1).padStart(2, '0')}${String(x.getDate()).padStart(2, '0')}T${String(x.getHours()).padStart(2, '0')}${String(x.getMinutes()).padStart(2, '0')}00`;
  const rrule = giorni === 'feriali' ? 'RRULE:FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR' : 'RRULE:FREQ=DAILY';
  return { inizio: f(d), fine: f(fine), rrule, titolo: T('promTitoloEvento'), testo: `${T('promTestoEvento')} ${URL_SENDA}` };
}
function linkGoogle(e) {
  const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || 'Europe/Rome';
  const q = new URLSearchParams({ action: 'TEMPLATE', text: e.titolo, dates: `${e.inizio}/${e.fine}`, details: e.testo, recur: e.rrule, ctz: tz });
  return `https://calendar.google.com/calendar/render?${q}`;
}
function fileIcs(e) {
  const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || 'Europe/Rome';
  const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Senda//IT', 'BEGIN:VEVENT', `UID:senda-${Date.now()}@senda`,
    `DTSTAMP:${new Date().toISOString().replace(/[-:]/g, '').slice(0, 15)}Z`, `DTSTART;TZID=${tz}:${e.inizio}`, `DTEND;TZID=${tz}:${e.fine}`,
    e.rrule, `SUMMARY:${e.titolo}`, `DESCRIPTION:${e.testo}`, `URL:${URL_SENDA}`,
    'BEGIN:VALARM', 'ACTION:DISPLAY', `DESCRIPTION:${e.titolo}`, 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
  const a = el('a'); a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar' })); a.download = 'senda-promemoria.ics';
  document.body.append(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
}
function disegnaPromemoria() {
  let p = $('#pannello-promemoria');
  if (!p) { p = el('div', 'pannello'); p.id = 'pannello-promemoria'; $('#v-io .pannello:nth-of-type(2)').after(p); }
  const pr = S.promemoria || { ora: '09:10', giorni: 'feriali' };
  p.innerHTML = `<h2>${ICONE.campana}${esc(T('promTitolo'))}</h2><p class="nota">${esc(T('promNota'))}</p>
    <div class="prom-riga"><label>${esc(T('promOra'))}<input type="time" class="prom-ora" value="${esc(pr.ora)}"></label>
      <div class="chips prom-giorni"><button type="button" class="chip" data-g="feriali">${esc(T('promFeriali'))}</button><button type="button" class="chip" data-g="tutti">${esc(T('promTutti'))}</button></div></div>
    <div class="prom-azioni"><a class="primario bottone prom-google" target="_blank" rel="noopener">${esc(T('promGoogle'))}</a><button type="button" class="prom-ics">${esc(T('promIcs'))}</button></div>`;
  const stato = () => ({ ora: p.querySelector('.prom-ora').value || '09:10', giorni: p.querySelector('.chip.attiva')?.dataset.g || 'feriali' });
  const aggiorna = () => { S.promemoria = stato(); salva(); p.querySelector('.prom-google').href = linkGoogle(eventoPromemoria(S.promemoria.ora, S.promemoria.giorni)); };
  p.querySelectorAll('.prom-giorni .chip').forEach((b) => { b.classList.toggle('attiva', b.dataset.g === pr.giorni); b.onclick = () => { p.querySelectorAll('.prom-giorni .chip').forEach((x) => x.classList.toggle('attiva', x === b)); aggiorna(); }; });
  p.querySelector('.prom-ora').onchange = aggiorna;
  p.querySelector('.prom-google').onclick = () => { aggiorna(); toast(T('promFatto')); };
  p.querySelector('.prom-ics').onclick = () => { aggiorna(); fileIcs(eventoPromemoria(S.promemoria.ora, S.promemoria.giorni)); toast(T('promFatto')); };
  aggiorna();
}
disegnaPromemoria();
// cambio lingua: avvia() ridisegna l'app, qui si rifanno i testi del pannello e della ricerca
$('#lingue').addEventListener('click', () => setTimeout(() => { disegnaPromemoria(); caricaPercorsi(); }, 0));
