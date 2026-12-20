// Riepilogo della settimana, a storie come lo «Wrapped» di fine anno: la domenica (e il lunedì per la settimana appena chiusa)
// compare in Home; dalla pagina Io si apre quando vuoi. Conta anche i minuti passati nel Feed, da oggi in poi.

// ---------- minuti di lettura: il Feed davanti, schermo acceso, nessuna finestra aperta ----------
setInterval(() => {
  if (document.hidden || !$('#v-feed').classList.contains('attiva') || document.querySelector('dialog[open]')) return;
  const d = oggi(); S.tempo = S.tempo || {}; S.tempo[d] = (S.tempo[d] || 0) + 5;
  if (S.tempo[d] % 30 === 0) salva();
}, 5000);

function giorniSettimana(lun) {
  const out = []; const d = new Date(lun + 'T12:00');
  for (let i = 0; i < 7; i++) { const x = new Date(d); x.setDate(d.getDate() + i); out.push(dataLocale(x)); }
  return out;
}

function datiSettimana(lun) {
  const giorni = giorniSettimana(lun); const nel = (d) => d >= giorni[0] && d <= giorni[6];
  const letti = giorni.map((d) => giornoFatto(d));
  const schede = giorni.reduce((a, d) => a + (S.lettura[d]?.n || 0), 0);
  const minuti = Math.round(giorni.reduce((a, d) => a + (S.tempo?.[d] || 0), 0) / 60);
  const sessioni = giorni.reduce((a, d) => a + (S.sessioni?.[d] || 0), 0);
  const perLibro = new Map();
  for (const [id, d] of Object.entries(S.visti)) {
    if (!nel(d)) continue; const c = perId(id); if (!c || c.origine === 'mia') continue;
    perLibro.set(c.libro, (perLibro.get(c.libro) || 0) + 1);
  }
  const libroTop = [...perLibro.entries()].sort((a, b) => b[1] - a[1])[0] || null;
  const salvate = Object.entries(S.salvati).filter(([, s]) => nel(s.quando || '')).map(([id]) => perId(id)).filter(Boolean);
  const eventi = S.eventi.filter((e) => nel(e.d));
  const punti = eventi.reduce((a, e) => a + e.p, 0);
  const ripassi = eventi.filter((e) => e.t === 'ripasso' || e.t === 'ripassoNo').length;
  // l'idea da portarsi via: l'ultima salvata, altrimenti una delle schede lette
  const viste = Object.entries(S.visti).filter(([, d]) => nel(d)).map(([id]) => perId(id)).filter((c) => c && c.testo);
  const idea = salvate[salvate.length - 1] || viste[Math.floor(viste.length / 2)] || null;
  return { lun, giorni, letti, nLetti: letti.filter(Boolean).length, schede, minuti, sessioni, libroTop, nLibri: perLibro.size, salvate: salvate.length, punti, ripassi, idea };
}

// settimana da mostrare: la domenica quella in corso, il lunedì quella appena chiusa
function settimanaDelRiepilogo() {
  const g = new Date().getDay(); const lun = dataLocale(lunedi());
  if (g === 1) { const d = new Date(lun + 'T12:00'); d.setDate(d.getDate() - 7); return dataLocale(d); }
  return lun;
}

function cartaRiepilogo() {
  const g = new Date().getDay(); if (g !== 0 && g !== 1) return null;
  const lun = settimanaDelRiepilogo(); if (S.riepiloghi?.[lun]) return null;
  const dati = datiSettimana(lun); if (!dati.schede && !dati.nLetti) return null;
  const b = el('button', 'carta-riepilogo entra', `<span class="cr-luce"></span><span class="cr-ico">${ICONE.scintilla}</span>
    <span class="cr-testi"><b>${esc(T('rpPronto'))}</b><small>${esc(T('rpProntoSub', dati.nLetti, dati.schede))}</small></span><span class="cr-vai">${ICONE.chevron}</span>`);
  b.onclick = () => { vibra(12); apriRiepilogo(lun); };
  return b;
}

// ---------- le storie ----------
const DURATA_STORIA = 5600;
let rp = null;

function schermateRiepilogo(d) {
  const fmt = (x) => new Date(x + 'T12:00').toLocaleDateString(S.lingua, { day: 'numeric', month: 'long' });
  const s = [];
  s.push({ tema: 'a', html: `<div class="rp-su">${esc(fmt(d.giorni[0]))} – ${esc(fmt(d.giorni[6]))}</div>
    <h1 class="rp-titolo">${T('rpIntro')}</h1><svg class="rp-sentiero" viewBox="0 0 300 120"><path d="M10 100 C 70 100, 80 30, 150 50 S 240 20, 290 18"/><circle cx="290" cy="18" r="6"/></svg>` });
  if (!d.schede && !d.nLetti) {
    s.push({ tema: 'c', html: `<h1 class="rp-titolo">${T('rpPausa')}</h1><p class="rp-p">${esc(T('rpPausaSub'))}</p>`, fine: true });
    return s;
  }
  const lettere = d.giorni.map((x) => new Date(x + 'T12:00').toLocaleDateString(S.lingua, { weekday: 'narrow' }));
  s.push({ tema: 'b', html: `<div class="rp-su">${esc(T('rpGiorniSu'))}</div>
    <div class="rp-grande"><b data-n="${d.nLetti}">0</b><small>/7</small></div>
    <div class="rp-giorni">${d.letti.map((x, i) => `<span class="${x ? 'si' : ''}" style="--i:${i}"><i></i>${esc(lettere[i])}</span>`).join('')}</div>
    <p class="rp-p">${esc(d.nLetti >= 5 ? T('rpObiettivo') : T('rpMancano', 5 - d.nLetti))}</p>` });
  const righe = [[d.schede, T('rpSchede')], [d.minuti, T('rpMinuti')], [d.sessioni, T('rpSessioni')], [d.salvate, T('rpSalvate')], [d.ripassi, T('rpRipassi')]].filter(([n]) => n > 0);
  s.push({ tema: 'c', html: `<div class="rp-su">${esc(T('rpNumeriSu'))}</div>
    <div class="rp-numeri">${righe.map(([n, t], i) => `<div style="--i:${i}"><b data-n="${n}">0</b><span>${esc(t)}</span></div>`).join('')}</div>` });
  if (d.libroTop) {
    const m = metaDi(d.libroTop[0]);
    s.push({ tema: 'd', ac: m.colori.accent, bg: m.colori.bg, libro: d.libroTop[0], html: `<div class="rp-su">${esc(T('rpLibroSu'))}</div>
      <div class="rp-cop"></div><h2 class="rp-libro">${esc(d.libroTop[0])}</h2><p class="rp-p">${esc(m.autore)}</p>
      <p class="rp-p rp-forte">${esc(T('rpLibroN', d.libroTop[1], d.nLibri))}</p>` });
  }
  if (d.idea) {
    s.push({ tema: 'e', ac: metaDi(d.idea.libro).colori.accent, html: `<div class="rp-su">${esc(T('rpIdeaSu'))}</div>
      <blockquote class="rp-idea"><h2>${esc(d.idea.titolo)}</h2><p>${esc(d.idea.testo)}</p><cite>${esc(d.idea.libro)}</cite></blockquote>` });
  }
  const xp = xpTotale(); const l = livelloDa(xp); const ser = serie().n;
  s.push({ tema: 'f', fine: true, html: `<div class="rp-su">${esc(T('rpPuntiSu'))}</div>
    <div class="rp-grande"><b data-n="${d.punti}" data-pre="+">+0</b><small>${esc(T('rpPunti'))}</small></div>
    <div class="rp-livello"><span>${esc(T('liv'))} ${l}</span><b>${esc(T('tappe')[l - 1])}</b></div>
    ${ser ? `<div class="rp-serie">${ICONE.fiamma}<span>${esc(T('rpSerie', ser))}</span></div>` : ''}
    <p class="rp-p">${esc(T('rpProssima'))}</p>` });
  return s;
}

function apriRiepilogo(lun = settimanaDelRiepilogo()) {
  fermaAscolto();
  const dati = datiSettimana(lun);
  const lista = schermateRiepilogo(dati);
  let dlg = $('#dlg-riepilogo');
  if (!dlg) { dlg = el('dialog'); dlg.id = 'dlg-riepilogo'; document.body.append(dlg); }
  dlg.innerHTML = `<div class="rp-barre">${lista.map(() => '<i><b></b></i>').join('')}</div>
    <button type="button" class="rp-chiudi" aria-label="${esc(T('riduci'))}">${ICONE.chiudi}</button><div class="rp-palco"></div>`;
  rp = { dlg, lista, i: -1, t0: 0, fermo: false, resto: DURATA_STORIA, timer: 0, lun };
  dlg.querySelector('.rp-chiudi').onclick = (e) => { e.stopPropagation(); chiudiRiepilogo(); };
  const palco = dlg.querySelector('.rp-palco');
  // tocco a sinistra = indietro, a destra = avanti, tenere premuto = pausa
  let giu = 0;
  palco.onpointerdown = () => { giu = Date.now(); pausaRiepilogo(true); };
  palco.onpointerup = (e) => {
    const lungo = Date.now() - giu > 350; pausaRiepilogo(false);
    if (lungo || e.target.closest('button')) return;
    const x = e.clientX / innerWidth; vaiRiepilogo(rp.i + (x < 0.3 ? -1 : 1));
  };
  dlg.oncancel = (e) => { e.preventDefault(); chiudiRiepilogo(); };
  dlg.showModal();
  S.riepiloghi = S.riepiloghi || {}; S.riepiloghi[lun] = true; salva(); homeDirty = true;
  vaiRiepilogo(0);
}

function vaiRiepilogo(i) {
  if (!rp) return;
  if (i >= rp.lista.length) { chiudiRiepilogo(); return; }
  i = Math.max(0, i);
  rp.i = i; rp.resto = DURATA_STORIA; rp.t0 = performance.now();
  const s = rp.lista[i]; const palco = rp.dlg.querySelector('.rp-palco');
  const sch = el('div', `rp-schermo rp-${s.tema}`, s.html);
  if (s.ac) sch.style.setProperty('--ac', s.ac); if (s.bg) sch.style.setProperty('--bg', s.bg);
  if (s.libro) sch.querySelector('.rp-cop')?.append(copertina(s.libro, false));
  if (s.fine) {
    const az = el('div', 'rp-azioni');
    const leggi = el('button', 'primario', esc(T('leggiOra'))); leggi.onclick = (e) => { e.stopPropagation(); chiudiRiepilogo(); avviaSessione(); };
    const chiudi = el('button', '', esc(T('rpChiudi'))); chiudi.onclick = (e) => { e.stopPropagation(); chiudiRiepilogo(); };
    az.append(leggi, chiudi); sch.append(az);
    // il dialog sta sopra a tutto: per vedere i coriandoli la loro tela entra nel dialog finché resta aperto
    if (!riduciMovimento() && $('#coriandoli')) setTimeout(() => { if (!rp) return; rp.dlg.append($('#coriandoli')); coriandoli(); }, 500);
  }
  palco.querySelector('.rp-schermo')?.remove(); palco.append(sch);
  contaSu(sch);
  rp.dlg.querySelectorAll('.rp-barre i').forEach((b, k) => { b.className = k < i ? 'fatta' : k === i ? 'ora' : ''; b.querySelector('b').style.animationDuration = `${DURATA_STORIA}ms`; });
  vibra(6);
  clearTimeout(rp.timer);
  if (!s.fine) rp.timer = setTimeout(() => vaiRiepilogo(rp.i + 1), DURATA_STORIA);
}

function pausaRiepilogo(on) {
  if (!rp || rp.lista[rp.i]?.fine) return;
  rp.dlg.classList.toggle('in-pausa', on);
  if (on) { clearTimeout(rp.timer); rp.resto -= performance.now() - rp.t0; }
  else { rp.t0 = performance.now(); clearTimeout(rp.timer); rp.timer = setTimeout(() => vaiRiepilogo(rp.i + 1), Math.max(300, rp.resto)); }
}

function chiudiRiepilogo() {
  if (!rp) return; clearTimeout(rp.timer);
  const dlg = rp.dlg; rp = null; dlg.classList.add('chiude');
  const tela = dlg.querySelector('#coriandoli'); if (tela) document.body.append(tela);
  setTimeout(() => { dlg.classList.remove('chiude'); dlg.close(); if ($('#v-home').classList.contains('attiva')) { disegnaHome(); homeDirty = false; } }, riduciMovimento() ? 0 : 200);
}

function contaSu(box) {
  box.querySelectorAll('[data-n]').forEach((e, k) => {
    const fine = Number(e.dataset.n) || 0; const pre = e.dataset.pre || '';
    if (riduciMovimento() || !fine) { e.textContent = pre + fine; return; }
    const t0 = performance.now() + 250 + k * 120;
    const passo = (t) => {
      const q = Math.min(1, Math.max(0, (t - t0) / 900));
      e.textContent = pre + Math.round(fine * (1 - Math.pow(1 - q, 3)));
      if (q < 1) requestAnimationFrame(passo);
    };
    requestAnimationFrame(passo);
  });
}

// pulsante nella pagina Io, sotto la lettura
{
  const b = el('button', 'rp-apri'); b.type = 'button';
  b.onclick = () => { vibra(10); apriRiepilogo(); };
  $('#ho-letto').after(b);
  const testo = () => { b.innerHTML = `${ICONE.scintilla}<span>${esc(T('rpApri'))}</span>`; };
  testo(); $('#lingue').addEventListener('click', () => setTimeout(testo, 0));
}
