// Livelli, serie, attività, badge e statistiche di Senda.
// I punti sono eventi in S.eventi = [{d: 'AAAA-MM-GG', t: tipo, p: punti, r: riferimento}].
const PUNTI = { giorno: 20, ripasso: 5, ripassoNo: 2, nota: 10, vista: 1, att: 10, settimana: 50 };
const VISTE_MAX = 15; // punti massimi al giorno dallo scorrere le schede

// Soglie: livello 2 il primo giorno, 3 nella prima settimana, poi +75% a gradino. Il 10 arriva in circa un anno.
const SOGLIE = (() => { const s = [0, 25]; let passo = 150; for (let i = 2; i < 10; i++) { s.push(s[i - 1] + Math.round(passo)); passo *= 1.75; } return s; })();

const xpTotale = () => S.eventi.reduce((a, e) => a + e.p, 0);
function livelloDa(xp) { let l = 1; SOGLIE.forEach((s, i) => { if (xp >= s) l = i + 1; }); return l; }

// ---------- serie ----------
function chiaveSettimana(k) { return dataLocale(lunedi(new Date(k + 'T12:00'))); }
function giornoPrima(k) { const d = new Date(k + 'T12:00'); d.setDate(d.getDate() - 1); return dataLocale(d); }

// Giorni di lettura di fila. Un giorno saltato a settimana è "riposo" e non rompe la serie.
function serie() {
  let k = oggi(); if (!giornoFatto(k)) k = giornoPrima(k);
  const riposi = {}; let n = 0; let riposoQuesta = false;
  for (let i = 0; i < 800; i++) {
    if (giornoFatto(k)) n++;
    else {
      // il riposo vale solo se la serie continua il giorno prima
      const w = chiaveSettimana(k);
      if (riposi[w] || n === 0 || !giornoFatto(giornoPrima(k))) break;
      riposi[w] = true;
      if (w === chiaveSettimana(oggi())) riposoQuesta = true;
    }
    k = giornoPrima(k);
  }
  return { n, riposoQuesta };
}
const moltiplicatore = (n) => 1 + 0.1 * Math.min(n, 10); // fino a ×2 con 10 giorni di fila

// ---------- assegnazione punti ----------
function togliEvento(d, t, r) { S.eventi = S.eventi.filter((e) => !(e.d === d && e.t === t && (r == null || e.r === r))); }
function haEvento(d, t, r) { return S.eventi.some((e) => e.d === d && e.t === t && (r == null || e.r === r)); }

function premia(t, r) {
  const d = oggi(); const prima = livelloDa(xpTotale());
  if (t === 'vista' && S.eventi.filter((e) => e.d === d && e.t === 'vista').length >= VISTE_MAX) return;
  S.eventi.push({ d, t, p: PUNTI[t], r });
  dopoPunti(prima);
}

// Da chiamare ogni volta che cambia lo stato di lettura di oggi.
function aggiornaGiorno() {
  const d = oggi(); const prima = livelloDa(xpTotale());
  const fatto = giornoFatto(d); const ha = haEvento(d, 'giorno');
  if (fatto && !ha) S.eventi.push({ d, t: 'giorno', p: Math.round(PUNTI.giorno * moltiplicatore(serie().n)) });
  if (!fatto && ha) togliEvento(d, 'giorno');
  // bonus settimana: 5 giorni di lettura su 7
  const w = chiaveSettimana(d); const lu = new Date(w + 'T12:00'); let giorni = 0;
  for (let i = 0; i < 7; i++) { const x = new Date(lu); x.setDate(lu.getDate() + i); if (giornoFatto(dataLocale(x))) giorni++; }
  const bonus = S.eventi.some((e) => e.t === 'settimana' && e.r === w);
  if (giorni >= 5 && !bonus) { S.eventi.push({ d, t: 'settimana', p: PUNTI.settimana, r: w }); setTimeout(() => festa(T('settimanaChiusa'), 'bandiera'), 900); }
  if (giorni < 5 && bonus) S.eventi = S.eventi.filter((e) => !(e.t === 'settimana' && e.r === w));
  dopoPunti(prima);
}

function dopoPunti(livelloPrima) {
  const l = livelloDa(xpTotale());
  if (l > livelloPrima) setTimeout(() => festa(T('nuovoLivello', l, T('tappe')[l - 1]), 'vetta'), 400);
  puntiVolanti();
  controllaBadge(); salva(); disegnaTesta();
}

// ---------- attività ----------
function attivitaIniziali() {
  return T('attivitaBase').map(([nome, obiettivo], i) => ({ id: 'a' + i, nome, obiettivo }));
}
let appenaSpuntata = null; // la spunta appena messa si disegna, le altre restano ferme
function toggleAttivita(id) {
  const d = oggi(); const lista = (S.fatte[d] = S.fatte[d] || []); const prima = livelloDa(xpTotale());
  if (lista.includes(id)) { S.fatte[d] = lista.filter((x) => x !== id); togliEvento(d, 'att', id); }
  else { lista.push(id); S.eventi.push({ d, t: 'att', p: PUNTI.att, r: id }); appenaSpuntata = id; }
  dopoPunti(prima); disegnaSentiero();
}
function fatteSettimana(id) {
  const lu = lunedi(); let n = 0;
  for (let i = 0; i < 7; i++) { const x = new Date(lu); x.setDate(lu.getDate() + i); if ((S.fatte[dataLocale(x)] || []).includes(id)) n++; }
  return n;
}

// ---------- badge ----------
const BADGE = [
  ['primaNota', () => S.mie.length >= 1],
  ['libroFinito', () => { const per = {}; for (const c of tutteLingue()) { per[c.libro] = per[c.libro] || []; per[c.libro].push(c.id); } return Object.values(per).some((ids) => ids.length >= 5 && ids.every((i) => S.visti[i])); }],
  ['serie7', () => serie().n >= 7],
  ['serie30', () => serie().n >= 30],
  ['ripassi50', () => S.eventi.filter((e) => e.t === 'ripasso').length >= 50],
  ['note10', () => S.mie.length >= 10],
  ['settimane4', () => S.eventi.filter((e) => e.t === 'settimana').length >= 4],
  ['attivita30', () => S.eventi.filter((e) => e.t === 'att').length >= 30],
  ['livello5', () => livelloDa(xpTotale()) >= 5],
];
function controllaBadge() {
  for (const [id, prova] of BADGE) {
    if (!S.badge[id] && prova()) { S.badge[id] = oggi(); setTimeout(() => festa(T('badgeNuovo', T('badge')[id][0]), 'stella'), 1400); }
  }
}

// ---------- disegno ----------
function disegnaTesta() {
  const l = livelloDa(xpTotale()); const s = serie().n;
  // in testata solo la serie, piccola: livello e settimana stanno nella Home
  const t = $('#testa-livello'); t.innerHTML = s ? `${ICONE.fiamma}<span>${s}</span>` : '';
  t.setAttribute('aria-label', `${T('liv')} ${l}`); t.title = `${T('liv')} ${l}`;
}

// ---------- la montagna ----------
// Profilo della montagna (viewBox 360×300): il sentiero sale a tornanti sul suo fianco e la tappa 10 è la vetta.
const MONTE = [[0, 300], [0, 268], [34, 256], [66, 232], [100, 200], [128, 180], [152, 134], [176, 98], [198, 40],
  [212, 60], [228, 52], [256, 110], [286, 148], [316, 202], [344, 228], [360, 240], [360, 300]];
const CRESTA = [[0, 300], [0, 214], [40, 190], [78, 160], [104, 172], [134, 118], [160, 132], [188, 104], [250, 70],
  [286, 102], [314, 96], [360, 150], [360, 300]];
const VETTA = [198, 44];

// larghezza della montagna all'altezza y: il bordo sinistro e destro del profilo
function bordiMonte(y) {
  const xs = [];
  for (let i = 0; i < MONTE.length - 1; i++) {
    const [x1, y1] = MONTE[i], [x2, y2] = MONTE[i + 1];
    if ((y1 - y) * (y2 - y) <= 0 && y1 !== y2) xs.push(x1 + ((y - y1) / (y2 - y1)) * (x2 - x1));
  }
  return [Math.min(...xs), Math.max(...xs)];
}
function tappeMonte() {
  const pts = [];
  for (let i = 0; i < 9; i++) {
    const y = 282 - i * ((282 - VETTA[1]) / 9);
    const [xl, xr] = bordiMonte(y); const w = xr - xl;
    const quota = 0.24 + Math.min(0.1, i * 0.012); // più in alto i tornanti si stringono verso il centro
    pts.push([Math.round(i % 2 ? xr - w * quota : xl + w * quota), Math.round(y)]);
  }
  pts.push(VETTA);
  return pts;
}
// tratto a tornante: parte e arriva in orizzontale, come un sentiero che taglia il pendio
const tornanti = (pts) => pts.map((q, i) => {
  if (!i) return `M${q[0]} ${q[1]}`;
  const [px, py] = pts[i - 1]; const dx = (q[0] - px) * 0.55;
  return `C${(px + dx).toFixed(1)} ${py} ${(q[0] - dx).toFixed(1)} ${q[1]} ${q[0]} ${q[1]}`;
}).join(' ');

function sentieroSvg(l) {
  const p = tappeMonte();
  const poli = (pts) => pts.map(([x, y]) => `${x},${y}`).join(' ');
  const [qx, qy] = p[l - 1];
  const lab = T('tappe')[l - 1];
  const destra = qx > 200;
  const tappe = p.map(([x, y], i) => `<circle cx="${x}" cy="${y}" r="${i === 9 ? 6 : 4.5}" class="tappa ${i < l ? 'su' : 'giu'}" style="--i:${i}"/>`).join('');
  return `<svg viewBox="0 0 360 300" class="sentiero-svg" role="img" aria-label="${esc(T('liv'))} ${l}: ${esc(lab)}">
    <polygon points="${poli(CRESTA)}" class="cresta"/>
    <g class="nuvola"><ellipse cx="0" cy="0" rx="34" ry="7"/><ellipse cx="18" cy="-5" rx="18" ry="6"/></g>
    <polygon points="${poli(MONTE)}" class="monte"/>
    <polygon points="176,98 198,40 212,60 228,52 244,84 232,80 222,92 210,78 198,94 188,86" class="neve"/>
    <path d="${tornanti(p)}" class="traccia"/>
    <path d="${tornanti(p.slice(0, l))}" class="traccia-fatta"/>
    ${tappe}
    <g class="escursionista" transform="translate(${qx} ${qy})"><circle r="9" class="esc-anello"/><circle r="5" class="esc-punto"/></g>
    <text x="${destra ? qx - 16 : qx + 16}" y="${qy + 5}" text-anchor="${destra ? 'end' : 'start'}" class="qui-testo">${esc(lab)}</text>
  </svg>`;
}

// Il segnalino sale lungo il tratto fatto fino alla tappa di oggi; la traccia si disegna con lui.
function animaSentiero(svg, l) {
  if (riduciMovimento() || l < 2) return;
  const fatta = svg.querySelector('.traccia-fatta'); const omino = svg.querySelector('.escursionista');
  const len = fatta.getTotalLength(); if (!len) return;
  const dur = 700 + l * 140;
  fatta.style.transition = 'none'; fatta.style.strokeDasharray = len; fatta.style.strokeDashoffset = len;
  const ease = (t) => 1 - Math.pow(1 - t, 3);
  const inizio = performance.now() + 250;
  const passo = (ora) => {
    const k = Math.max(0, Math.min(1, (ora - inizio) / dur)); const e = ease(k);
    const pt = fatta.getPointAtLength(len * e);
    omino.setAttribute('transform', `translate(${pt.x.toFixed(1)} ${pt.y.toFixed(1)})`);
    fatta.style.strokeDashoffset = String(len * (1 - e));
    if (k < 1) requestAnimationFrame(passo); else svg.classList.add('arrivato');
  };
  svg.classList.add('in-salita');
  requestAnimationFrame(passo);
}

function disegnaSentiero(anima = false) {
  const xp = xpTotale(); const l = livelloDa(xp); const { n, riposoQuesta } = serie();
  const base = SOGLIE[l - 1]; const prossima = SOGLIE[l];
  const perc = prossima ? Math.round(((xp - base) / (prossima - base)) * 100) : 100;
  const box = $('#sentiero'); box.innerHTML = ''; box.classList.toggle('anima', anima && !riduciMovimento());

  const top = el('div', 'pannello livello');
  top.innerHTML = `
    ${sentieroSvg(l)}
    <div class="liv-riga"><div><div class="liv-n">${T('liv')} ${l}</div><div class="liv-nome">${esc(T('tappe')[l - 1])}</div></div>
      <div class="liv-xp">${xp} ${T('punti')}</div></div>
    <div class="barra"><i data-perc="${perc}" style="width:${anima ? 0 : perc}%"></i></div>
    <p class="nota">${prossima ? T('mancano', prossima - xp, T('tappe')[l]) : T('vetta')}</p>
    <div class="serie"><b>${n}</b> ${T('giorniFila', n)} · ×${moltiplicatore(n).toFixed(1)} ${riposoQuesta ? '· ' + T('riposoUsato') : ''}</div>
    <p class="nota">${T('comePunti')}</p>`;
  box.append(top);
  if (anima) animaSentiero(top.querySelector('.sentiero-svg'), l);
  animaRiempimenti(top);

  // attività
  const att = el('div', 'pannello');
  att.innerHTML = `<h2>${T('attivitaTitolo')}</h2><p class="nota">${T('attivitaNota')}</p>`;
  const fatteOggi = S.fatte[oggi()] || [];
  for (const a of S.attivita) {
    const fatte = fatteSettimana(a.id); const ok = fatteOggi.includes(a.id);
    const r = el('div', 'att' + (ok ? ' fatta' : '') + (ok && a.id === appenaSpuntata ? ' appena' : ''), `
      <button class="spunta" aria-label="${esc(a.nome)}">${ok ? ICONE.spunta : ''}</button>
      <div class="att-testo"><b>${esc(a.nome)}</b><span>${T('settimanaConta', fatte, a.obiettivo)}${fatte >= a.obiettivo ? ' ' + ICONE.spunta : ''}</span></div>
      <button class="x" title="${T('togli')}" aria-label="${T('togli')}">${ICONE.chiudi}</button>`);
    r.querySelector('.spunta').onclick = () => toggleAttivita(a.id);
    r.querySelector('.x').onclick = () => { if (confirm(T('togliAttivita', a.nome))) { S.attivita = S.attivita.filter((x) => x.id !== a.id); salva(); disegnaSentiero(); } };
    att.append(r);
  }
  const f = el('form', 'riga-att', `<input name="nome" placeholder="${T('phAttivita')}" required maxlength="40"><input name="ob" type="number" min="1" max="7" value="3" title="${T('volteSett')}"><button class="primario">+</button>`);
  appenaSpuntata = null;
  f.onsubmit = (e) => { e.preventDefault(); S.attivita.push({ id: 'a' + Date.now().toString(36), nome: f.nome.value.trim(), obiettivo: +f.ob.value || 3 }); salva(); disegnaSentiero(); };
  att.append(f); box.append(att);

  // badge
  const bd = el('div', 'pannello');
  bd.innerHTML = `<h2>${T('badgeTitolo')}</h2>`;
  const griglia = el('div', 'badge-griglia');
  BADGE.forEach(([id], i) => {
    const [nome, desc] = T('badge')[id]; const preso = S.badge[id];
    const b = el('div', 'bdg' + (preso ? ' preso' : ''), `<div class="bdg-ico">${preso ? ICONE.stella : ICONE.stellaVuota}</div><b>${esc(nome)}</b><span>${esc(desc)}</span>`);
    b.style.setProperty('--i', i); griglia.append(b);
  });
  bd.append(griglia); box.append(bd);

  // statistiche: punti delle ultime 8 settimane
  const st = el('div', 'pannello');
  const sett = []; const lu = lunedi();
  for (let i = 7; i >= 0; i--) { const x = new Date(lu); x.setDate(lu.getDate() - 7 * i); sett.push(dataLocale(x)); }
  const perSett = sett.map((w) => S.eventi.filter((e) => chiaveSettimana(e.d) === w).reduce((a, e) => a + e.p, 0));
  const max = Math.max(50, ...perSett);
  const conta = (t) => S.eventi.filter((e) => e.t === t).length;
  st.innerHTML = `<h2>${T('statistiche')}</h2>
    <div class="grafico">${perSett.map((v, i) => `<div class="col" style="--i:${i}"><span>${v || ''}</span><i style="height:${(v / max) * 100}%"></i><em>${new Date(sett[i] + 'T12:00').getDate()}/${new Date(sett[i] + 'T12:00').getMonth() + 1}</em></div>`).join('')}</div>
    <p class="nota">${T('puntiSettimana')}</p>
    <div class="numeri">
      <div><b>${conta('giorno')}</b><span>${T('stGiorni')}</span></div>
      <div><b>${Object.keys(S.visti).length}</b><span>${T('stSchede')}</span></div>
      <div><b>${conta('ripasso')}</b><span>${T('stRipassi')}</span></div>
      <div><b>${conta('att')}</b><span>${T('stAttivita')}</span></div>
    </div>`;
  box.append(st);
}
