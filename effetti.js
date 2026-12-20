// Suoni ed effetti (v21). I suoni vengono dalla banca di earshot (assets/suoni/*.mp3, ~90 KB in tutto), portati allo
// stesso volume percepito; si suonano con Web Audio, così partono subito e si possono sovrapporre.
// Gli effetti visivi: scintille quando salvi, il momento del livello nuovo, la profondità delle illustrazioni (scene.js).

const Suoni = (() => {
  const NOMI = ['gira', 'tocco', 'salva', 'sessione', 'festa', 'livello', 'passo', 'brillio'];
  const grezzi = {}; const buf = {};
  let ctx = null; let master = null;
  // i file si scaricano subito (sono piccoli), si decodificano al primo tocco: prima il browser non lascia suonare
  NOMI.forEach((n) => fetch(`assets/suoni/${n}.mp3`).then((r) => (r.ok ? r.arrayBuffer() : null)).then((a) => { if (a) { grezzi[n] = a; if (ctx) decodifica(n); } }).catch(() => {}));
  function decodifica(n) {
    const a = grezzi[n]; if (!a || buf[n]) return; delete grezzi[n];
    ctx.decodeAudioData(a).then((b) => { buf[n] = b; }).catch(() => {});
  }
  function sveglia() {
    if (!ctx) {
      const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
      ctx = new AC(); master = ctx.createGain(); master.gain.value = 1; master.connect(ctx.destination);
      Object.keys(grezzi).forEach(decodifica);
    }
    if (ctx.state === 'suspended') ctx.resume();
  }
  addEventListener('pointerdown', sveglia, { capture: true, passive: true });
  addEventListener('keydown', sveglia, { capture: true });
  const acceso = () => S.suoni !== false;
  function suona(n, { vol = 1, ritardo = 0, tono = 0 } = {}) {
    if (!acceso() || !ctx || ctx.state !== 'running' || !buf[n] || document.hidden) return;
    const s = ctx.createBufferSource(); s.buffer = buf[n];
    if (tono) s.playbackRate.value = Math.pow(2, tono / 12);
    const g = ctx.createGain(); g.gain.value = vol;
    s.connect(g); g.connect(master); s.start(ctx.currentTime + ritardo);
  }
  return { suona, acceso };
})();
const suona = Suoni.suona;
const aCaso = (x) => (Math.random() - 0.5) * 2 * x; // piccole variazioni di tono: lo stesso suono non sembra un disco rotto
const inAscolto = () => typeof Ascolto !== 'undefined' && !!Ascolto.id;

// ---------- dove suonano ----------
{
  const gira0 = giraCarta;
  giraCarta = function (w, c, verso) {
    const parte = w.classList.contains('a-due-lati') && !w.dataset.gira;
    const r = gira0.apply(this, arguments);
    if (parte && !inAscolto()) suona('gira', { tono: aCaso(0.8) });
    return r;
  };

  const salvaBtn0 = aggiornaBtnSalva;
  aggiornaBtnSalva = function (btn, on) {
    const prima = btn.classList.contains('on');
    salvaBtn0.apply(this, arguments);
    if (!btn.isConnected || !!on === prima) return; // al disegno della scheda non suona niente
    if (on) { suona('salva', { tono: aCaso(0.4) }); scintille(btn); } else suona('tocco', { tono: -2, vol: 0.8 });
  };

  const sessione0 = avviaSessione;
  avviaSessione = function () { const r = sessione0.apply(this, arguments); suona('sessione'); return r; };

  const vai0 = vaiRiepilogo;
  vaiRiepilogo = function (i) {
    const prima = rp ? rp.i : -1;
    const r = vai0.apply(this, arguments);
    if (rp && rp.i !== prima) {
      if (rp.lista[rp.i]?.fine) { suona('passo', { vol: 0.8 }); suona('brillio', { ritardo: 0.45 }); }
      else suona('passo', { tono: rp.i * 0.5 }); // ogni schermata un po' più su
    }
    return r;
  };

  document.querySelectorAll('#tabs button').forEach((b) => b.addEventListener('click', () => suona('tocco', { tono: aCaso(0.5), vol: 0.8 })));
}

// ---------- scintille sul segnalibro ----------
function scintille(btn) {
  if (riduciMovimento()) return;
  const r = btn.getBoundingClientRect(); const ic = btn.querySelector('svg')?.getBoundingClientRect() || r;
  const x = ic.left + ic.width / 2; const y = ic.top + ic.height / 2;
  const n = 9;
  for (let i = 0; i < n; i++) {
    const s = el('i', 'scintilla' + (i % 3 === 0 ? ' blu' : ''));
    const ang = (i / n) * Math.PI * 2 + aCaso(0.25); const dist = 22 + Math.random() * 16;
    s.style.left = x + 'px'; s.style.top = y + 'px';
    s.style.setProperty('--dx', (Math.cos(ang) * dist).toFixed(1) + 'px');
    s.style.setProperty('--dy', (Math.sin(ang) * dist).toFixed(1) + 'px');
    s.style.setProperty('--s', (0.6 + Math.random() * 0.6).toFixed(2));
    document.body.append(s); setTimeout(() => s.remove(), 700);
  }
  const anello = el('i', 'scintilla-anello'); anello.style.left = x + 'px'; anello.style.top = y + 'px';
  document.body.append(anello); setTimeout(() => anello.remove(), 600);
}

// ---------- feste con il suono, e il livello nuovo come momento a sé ----------
prossimaFesta = function () {
  const f = codaFeste.shift(); if (!f) { festaInCorso = false; return; }
  festaInCorso = true;
  const box = $('#festa'); box.innerHTML = ''; box.classList.remove('livello-nuovo');
  const card = el('div', 'festa-card');
  let durata = f.libro ? 2600 : 2000;
  if (f.icona === 'vetta') {
    const l = livelloDa(xpTotale());
    box.classList.add('livello-nuovo'); durata = 3400;
    card.innerHTML = `<div class="lv-sole"><i class="lv-raggi"></i><i class="lv-alone"></i>
        <div class="lv-num"><b class="vecchio">${l - 1}</b><b class="nuovo">${l}</b></div></div>
      <div class="lv-su">${esc(T('livelloNuovo'))}</div>
      <div class="festa-testo">${esc(T('tappe')[l - 1] || f.testo)}</div>`;
    suona('livello');
    if (navigator.vibrate && !riduciMovimento()) navigator.vibrate([18, 70, 18, 70, 45]);
  } else {
    if (f.libro) { const c = el('div', 'festa-cop'); c.append(copertina(f.libro, false)); card.append(c); }
    else card.append(el('div', 'festa-medaglia', ICONE[f.icona] || ICONE.scintilla));
    card.append(el('div', 'festa-testo', esc(f.testo)));
    suona('festa');
    vibra(30);
  }
  box.append(card); box.classList.add('su');
  coriandoli(f.libro ? metaDi(f.libro).colori.accent : null);
  if (f.icona === 'vetta') setTimeout(() => { if (box.classList.contains('su')) coriandoli(); }, 900);
  const chiudi = () => { box.classList.remove('su'); box.onclick = null; clearTimeout(timer); setTimeout(prossimaFesta, 320); };
  const timer = setTimeout(chiudi, durata);
  box.onclick = chiudi;
};

// ---------- interruttore nella pagina Io ----------
function disegnaInterruttoreSuoni() {
  let p = $('#pannello-suoni');
  if (!p) {
    p = el('div', 'pannello'); p.id = 'pannello-suoni';
    const dopo = $('#pannello-promemoria') || $('#v-io .pannello');
    dopo.after(p);
  }
  const on = Suoni.acceso();
  p.innerHTML = `<div class="riga-suoni"><div><h2>${esc(T('suoni'))}</h2><p class="nota">${esc(T('suoniNota'))}</p></div>
    <button type="button" class="interruttore${on ? ' on' : ''}" role="switch" aria-checked="${on}" aria-label="${esc(T('suoni'))}"><i></i></button></div>`;
  p.querySelector('.interruttore').onclick = () => {
    S.suoni = !Suoni.acceso(); salva(); disegnaInterruttoreSuoni();
    vibra(10); suona('salva');
  };
}
disegnaInterruttoreSuoni();
$('#lingue').addEventListener('click', () => setTimeout(disegnaInterruttoreSuoni, 0));
