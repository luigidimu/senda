// v24: feed "Per te" con gli obiettivi, domanda del giorno, scheda come immagine per le storie.
// Si appoggia ai globali di app.js (S, T, $, el, esc, salva, tutte, perId, metaDi, mescola, PERTE...).

// ---------- obiettivi e feed "Per te" ----------
// ogni obiettivo pesa alcune categorie (codice cartella di libri-it.json)
const OBIETTIVI = [
  { k: 'lavoro', cats: ['10-leadership', '11-business', '08-produttivita', '03-persuasione', '01-comunicazione'] },
  { k: 'calma', cats: ['05-psicologia', '14-filosofia', '07-crescita-personale', '13-salute'] },
  { k: 'soldi', cats: ['06-finanza', '11-business'] },
  { k: 'relazioni', cats: ['02-relazioni', '01-comunicazione'] },
  { k: 'abitudini', cats: ['04-abitudini', '08-produttivita', '13-salute'] },
  { k: 'decidere', cats: ['09-pensiero-critico', '05-psicologia'] },
  { k: 'creare', cats: ['12-creativita', '17-scrittura'] },
  { k: 'curiosita', cats: ['15-storia', '16-scienza', '18-biografie', '14-filosofia'] },
];
const MAX_OBIETTIVI = 3;
const catsObiettivi = () => new Set(OBIETTIVI.filter((o) => (S.obiettivi || []).includes(o.k)).flatMap((o) => o.cats));

// Ordine pesato: obiettivi ×4, categorie che salvi di più fino a ×3, libri iniziati ×2.5.
// Estrazione pesata (chiave esponenziale), così resta varia ma tira verso ciò che ti interessa.
function ordinaPerTe(lista) {
  const mie = catsObiettivi();
  const salvPerCat = {}; let nSalv = 0;
  for (const id of Object.keys(S.salvati)) { const c = perId(id); if (!c) continue; const k = metaDi(c.libro).cat; salvPerCat[k] = (salvPerCat[k] || 0) + 1; nSalv++; }
  const iniziati = new Set(); const finiti = {};
  for (const c of tutte()) { if (S.visti[c.id]) iniziati.add(c.libro); }
  for (const c of tutte()) { finiti[c.libro] = (finiti[c.libro] ?? true) && !!S.visti[c.id]; }
  const peso = (c) => {
    const k = metaDi(c.libro).cat;
    let w = 1;
    if (mie.has(k)) w *= 4;
    if (nSalv) w *= 1 + 2 * ((salvPerCat[k] || 0) / nSalv);
    if (iniziati.has(c.libro) && !finiti[c.libro]) w *= 2.5;
    return w;
  };
  return lista.map((c) => [c, -Math.log(1 - Math.random()) / peso(c)]).sort((a, b) => a[1] - b[1]).map(([c]) => c);
}

function apriObiettivi() {
  let dlg = $('#dlg-obiettivi');
  if (!dlg) { dlg = el('dialog'); dlg.id = 'dlg-obiettivi'; document.body.append(dlg); }
  const scelti = new Set(S.obiettivi || []);
  const disegna = () => {
    dlg.innerHTML = `<h3>${esc(T('obTitolo'))}</h3><p class="nota">${esc(T('obNota'))}</p>
      <div class="ob-griglia"></div>
      <div class="riga"><button type="button" class="primario ob-fatto">${esc(T('obFatto'))}</button></div>`;
    const g = dlg.querySelector('.ob-griglia');
    for (const o of OBIETTIVI) {
      const on = scelti.has(o.k);
      const b = el('button', 'ob-voce' + (on ? ' on' : ''), esc(T('ob_' + o.k)));
      b.type = 'button'; b.setAttribute('aria-pressed', on);
      b.disabled = !on && scelti.size >= MAX_OBIETTIVI;
      b.onclick = () => { vibra(8); on ? scelti.delete(o.k) : scelti.add(o.k); disegna(); };
      g.append(b);
    }
    const f = dlg.querySelector('.ob-fatto');
    f.disabled = !scelti.size;
    f.onclick = () => {
      S.obiettivi = [...scelti]; S.obiettiviChiesti = true; salva();
      dlg.close(); filtroCat = PERTE; filtro = null; disegnaFiltri(); disegnaFeed();
      homeDirty = true; if ($('#v-home').classList.contains('attiva')) { disegnaHome(); homeDirty = false; }
      disegnaPannelloObiettivi();
    };
  };
  dlg.onclose = () => { if (!S.obiettiviChiesti) { S.obiettiviChiesti = true; salva(); } };
  disegna(); dlg.showModal();
}

function disegnaPannelloObiettivi() {
  let p = $('#pannello-obiettivi');
  if (!p) { p = el('div', 'pannello'); p.id = 'pannello-obiettivi'; $('#v-io .pannello').after(p); }
  const nomi = (S.obiettivi || []).map((k) => T('ob_' + k));
  p.innerHTML = `<h2>${esc(T('obPannello'))}</h2><p class="nota">${esc(nomi.length ? nomi.join(' · ') : T('obNessuno'))}</p>
    <button type="button" class="ob-cambia">${esc(nomi.length ? T('obCambia') : T('obScegli'))}</button>`;
  p.querySelector('.ob-cambia').onclick = () => { vibra(10); apriObiettivi(); };
}

// ---------- domanda del giorno ----------
// Ogni giorno una scheda letta nei giorni scorsi: ricordi l'idea chiave? Se no, entra nel ripasso.
function domandaDiOggi() {
  if (S.domanda && S.domanda.d === oggi() && perId(S.domanda.id)) return S.domanda;
  const fatte = S.domande || {};
  const limite = piuGiorni(-30);
  const cand = tutte().filter((c) => c.origine !== 'mia' && S.visti[c.id] && S.visti[c.id] < oggi() && !(fatte[c.id] > limite));
  if (!cand.length) return null;
  // meglio le schede lette tra 1 e 7 giorni fa: lì la memoria comincia a sbiadire
  const recenti = cand.filter((c) => S.visti[c.id] >= piuGiorni(-7));
  const pool = recenti.length ? recenti : cand;
  S.domanda = { d: oggi(), id: pool[Math.floor(Math.random() * pool.length)].id, esito: null };
  salva();
  return S.domanda;
}

function cartaDomanda() {
  const q = domandaDiOggi(); if (!q) return null;
  const c = perId(q.id);
  const box = el('section', 'domanda entra' + (q.esito ? ' chiusa' : ''));
  box.style.setProperty('--ac', metaDi(c.libro).colori.accent);
  const disegna = (aperta = false) => {
    if (q.esito) {
      box.className = 'domanda chiusa';
      box.innerHTML = `<div class="dm-lab">${ICONE.spunta}<span>${esc(T('dmLab'))}</span></div>
        <p class="dm-fatta">${esc(q.esito === 'si' ? T('dmFattaSi') : T('dmFattaNo'))}</p>`;
      return;
    }
    box.innerHTML = `<div class="dm-lab">${ICONE.idea}<span>${esc(T('dmLab'))}</span></div>
      <h3>${esc(c.titolo)}</h3><p class="dm-libro">${esc(c.libro)}</p>
      ${aperta ? `<p class="dm-risposta">${esc(c.testo)}</p>
        <div class="dm-azioni"><button type="button" class="dm-no">${esc(T('dmNo'))}</button><button type="button" class="primario dm-si">${esc(T('dmSi'))}</button></div>`
      : `<p class="dm-chiedi">${esc(T('dmChiedi'))}</p><button type="button" class="dm-mostra">${esc(T('dmMostra'))}</button>`}`;
    const mostraBtn = box.querySelector('.dm-mostra');
    if (mostraBtn) mostraBtn.onclick = () => { vibra(10); if (typeof suona === 'function') suona('gira'); disegna(true); };
    const chiudi = (esito) => {
      q.esito = esito; S.domande = S.domande || {}; S.domande[c.id] = oggi();
      if (esito === 'si') { premia('ripasso', c.id); if (typeof suona === 'function') suona('festa', { vol: 0.7 }); }
      else {
        premia('ripassoNo', c.id);
        // entra nel ripasso da oggi, senza chiedere la raccolta
        if (!S.salvati[c.id]) S.salvati[c.id] = { raccolta: raccolte()[0], liv: 0, prossimo: oggi(), quando: oggi() };
        else S.salvati[c.id].prossimo = oggi();
        aggiornaBadge();
      }
      salva(); vibra(14); disegna();
    };
    const si = box.querySelector('.dm-si'), no = box.querySelector('.dm-no');
    if (si) si.onclick = () => chiudi('si');
    if (no) no.onclick = () => chiudi('no');
  };
  disegna();
  return box;
}

// ---------- scheda come immagine (storie 9:16) ----------
function righeTesto(ctx, testo, larg) {
  const parole = testo.split(/\s+/); const righe = []; let r = '';
  for (const p of parole) { const prova = r ? r + ' ' + p : p; if (ctx.measureText(prova).width > larg && r) { righe.push(r); r = p; } else r = prova; }
  if (r) righe.push(r);
  return righe;
}
function caricaImg(src) {
  return new Promise((ok) => { if (!src) return ok(null); const i = new Image(); i.onload = () => ok(i); i.onerror = () => ok(null); i.src = src; });
}
function tracciaArrotondato(ctx, x, y, w, h, r) {
  ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
}

async function disegnaImmagineScheda(c) {
  const W = 1080, H = 1920, M = 84, L = W - 2 * M;
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const ctx = cv.getContext('2d');
  const css = getComputedStyle(document.documentElement);
  const col = (v, f) => css.getPropertyValue(v).trim() || f;
  const fondo = col('--navy', '#191f23'), crema = col('--crema', '#e9edf0'), grigio = col('--grigio', '#a7b4bd'), oro = col('--oro', '#f2d935');
  const serif = '"Lora", Georgia, serif', sans = '"Source Sans 3", system-ui, sans-serif';
  await Promise.all([document.fonts.load(`700 72px ${serif}`), document.fonts.load(`400 44px ${sans}`), document.fonts.load(`600 34px ${sans}`)]).catch(() => {});
  ctx.fillStyle = fondo; ctx.fillRect(0, 0, W, H);

  // prima si misura il blocco (immagine, libro, titolo, idea), poi lo si centra tra il bordo alto e la firma
  const img = await caricaImg(c.immagine);
  const hImg = img ? Math.round(L * 9 / 16) : 0;
  const accento = String(metaDi(c.libro).colori.accent || '');
  ctx.textBaseline = 'top';
  ctx.font = `600 36px ${sans}`;
  const fonte = righeTesto(ctx, c.libro + (c.autore ? ' · ' + c.autore : ''), L).slice(0, 2);
  ctx.font = `700 84px ${serif}`;
  const tit = righeTesto(ctx, c.titolo, L).slice(0, 3);
  const alto = 120, basso = H - 230;
  const fisso = (img ? hImg + 80 : 0) + fonte.length * 48 + 26 + tit.length * 100 + 40;
  let fs = 56, righe;
  for (; fs >= 34; fs -= 2) { ctx.font = `400 ${fs}px ${sans}`; righe = righeTesto(ctx, c.testo, L); if (fisso + righe.length * fs * 1.42 <= basso - alto) break; }
  const maxRighe = Math.floor((basso - alto - fisso) / (fs * 1.42));
  if (righe.length > maxRighe) { righe = righe.slice(0, maxRighe); righe[maxRighe - 1] = righe[maxRighe - 1].replace(/\s*\S*$/, '…'); }
  const totale = fisso + righe.length * fs * 1.42;
  let y = alto + Math.max(0, (basso - alto - totale) / 2);

  if (img) {
    ctx.save(); tracciaArrotondato(ctx, M, y, L, hImg, 34); ctx.clip(); ctx.drawImage(img, M, y, L, hImg); ctx.restore();
    y += hImg + 80;
  }
  ctx.fillStyle = accento && !accento.startsWith('var') ? accento : oro;
  ctx.font = `600 36px ${sans}`;
  for (const r of fonte) { ctx.fillText(r, M, y); y += 48; }
  y += 26;
  ctx.fillStyle = crema; ctx.font = `700 84px ${serif}`;
  for (const r of tit) { ctx.fillText(r, M, y); y += 100; }
  y += 40;
  ctx.fillStyle = crema; ctx.font = `400 ${fs}px ${sans}`;
  for (const r of righe) { ctx.fillText(r, M, y); y += fs * 1.42; }

  // firma
  ctx.fillStyle = oro; ctx.fillRect(M, H - 150, 64, 8);
  ctx.font = `700 50px ${serif}`; ctx.fillText('Senda', M, H - 122);
  ctx.fillStyle = grigio; ctx.font = `400 30px ${sans}`;
  ctx.textAlign = 'right'; ctx.fillText(T('imgFirma'), W - M, H - 108); ctx.textAlign = 'left';
  return new Promise((ok) => cv.toBlob(ok, 'image/png'));
}

async function condividiImmagine(c) {
  toast(T('imgPrepara'));
  const blob = await disegnaImmagineScheda(c);
  if (!blob) { toast(T('imgErrore')); return; }
  const nome = 'senda-' + (c.titolo || 'scheda').toLowerCase().normalize('NFD').replace(/[^\w]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) + '.png';
  const file = new File([blob], nome, { type: 'image/png' });
  if (navigator.canShare && navigator.canShare({ files: [file] })) {
    try { await navigator.share({ files: [file], title: c.titolo }); return; } catch (e) { if (e && e.name === 'AbortError') return; }
  }
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = nome;
  document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  toast(T('imgScaricata'));
}

// il tasto Condividi ora chiede come: immagine per le storie o testo
const condividiTesto = condividiScheda;
condividiScheda = function (c) {
  let dlg = $('#dlg-condividi');
  if (!dlg) { dlg = el('dialog'); dlg.id = 'dlg-condividi'; document.body.append(dlg); }
  dlg.innerHTML = `<h3>${esc(T('condTitolo'))}</h3>
    <div class="cond-scelte">
      <button type="button" class="cond-img"><b>${esc(T('condImg'))}</b><span>${esc(T('condImgNota'))}</span></button>
      <button type="button" class="cond-txt"><b>${esc(T('condTxt'))}</b><span>${esc(T('condTxtNota'))}</span></button>
    </div>
    <div class="riga"><button type="button" class="cond-annulla">${esc(T('annulla'))}</button></div>`;
  dlg.querySelector('.cond-img').onclick = () => { dlg.close(); condividiImmagine(c); };
  dlg.querySelector('.cond-txt').onclick = () => { dlg.close(); condividiTesto(c); };
  dlg.querySelector('.cond-annulla').onclick = () => dlg.close();
  vibra(10); dlg.showModal();
};

// ---------- avvio ----------
disegnaPannelloObiettivi();
$('#lingue').addEventListener('click', () => setTimeout(disegnaPannelloObiettivi, 0));
// la prima volta (anche per chi aveva già l'app) chiede gli obiettivi
if (!S.obiettiviChiesti) setTimeout(() => { if (!document.querySelector('dialog[open]')) apriObiettivi(); }, 900);
