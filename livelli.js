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
function toggleAttivita(id) {
  const d = oggi(); const lista = (S.fatte[d] = S.fatte[d] || []); const prima = livelloDa(xpTotale());
  if (lista.includes(id)) { S.fatte[d] = lista.filter((x) => x !== id); togliEvento(d, 'att', id); }
  else { lista.push(id); S.eventi.push({ d, t: 'att', p: PUNTI.att, r: id }); }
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
  $('#testa-livello').innerHTML = `${esc(T('liv'))} ${l}` + (s ? `<span class="testa-serie">${ICONE.fiamma}${s}</span>` : '');
}

function sentieroSvg(l) {
  // 10 tappe su un sentiero a zig-zag che sale da sinistra in basso a destra in alto
  const p = Array.from({ length: 10 }, (_, i) => [Math.round(180 + 95 * Math.sin(i * 1.05)), 296 - i * 29]);
  // curva morbida: ogni tratto è una curva di Bézier con i controlli in verticale
  const curva = (pts) => pts.map((q, i) => i ? `C${pts[i - 1][0]} ${pts[i - 1][1] - 15} ${q[0]} ${q[1] + 15} ${q[0]} ${q[1]}` : `M${q[0]} ${q[1]}`).join(' ');
  const linea = curva(p); const fatta = curva(p.slice(0, l));
  const [qx, qy] = p[l - 1];
  const punti = p.map(([x, y], i) => `<circle cx="${x}" cy="${y}" r="${i === l - 1 ? 9 : 5}" class="${i < l ? 'su' : 'giu'}${i === l - 1 ? ' qui' : ''}"/>` +
    (i === l - 1 ? `<text x="${x > 180 ? x - 16 : x + 16}" y="${y + 5}" text-anchor="${x > 180 ? 'end' : 'start'}">${esc(T('tappe')[i])}</text>` : '')).join('');
  return `<svg viewBox="0 0 360 320" class="sentiero-svg"><path d="M150 320 L250 40 L340 320 Z" class="monte"/><path d="M200 320 L290 120 L360 320 Z" class="monte2"/>
    <path d="${linea}" class="traccia"/><path d="${fatta}" class="traccia-fatta"/><circle cx="${qx}" cy="${qy}" r="14" class="qui-alone"/>${punti}</svg>`;
}

function disegnaSentiero() {
  const xp = xpTotale(); const l = livelloDa(xp); const { n, riposoQuesta } = serie();
  const base = SOGLIE[l - 1]; const prossima = SOGLIE[l];
  const perc = prossima ? Math.round(((xp - base) / (prossima - base)) * 100) : 100;
  const box = $('#sentiero'); box.innerHTML = '';

  const top = el('div', 'pannello livello');
  top.innerHTML = `
    ${sentieroSvg(l)}
    <div class="liv-riga"><div><div class="liv-n">${T('liv')} ${l}</div><div class="liv-nome">${esc(T('tappe')[l - 1])}</div></div>
      <div class="liv-xp">${xp} ${T('punti')}</div></div>
    <div class="barra"><i style="width:${perc}%"></i></div>
    <p class="nota">${prossima ? T('mancano', prossima - xp, T('tappe')[l]) : T('vetta')}</p>
    <div class="serie"><b>${n}</b> ${T('giorniFila', n)} · ×${moltiplicatore(n).toFixed(1)} ${riposoQuesta ? '· ' + T('riposoUsato') : ''}</div>
    <p class="nota">${T('comePunti')}</p>`;
  box.append(top);
  const traccia = top.querySelector('.traccia-fatta');
  if (traccia && typeof traccia.getTotalLength === 'function' && !riduciMovimento()) {
    const len = traccia.getTotalLength();
    if (len > 0) {
      traccia.style.strokeDasharray = String(len);
      traccia.style.strokeDashoffset = String(len);
      requestAnimationFrame(() => requestAnimationFrame(() => { traccia.style.strokeDashoffset = '0'; }));
    }
  }

  // attività
  const att = el('div', 'pannello');
  att.innerHTML = `<h2>${T('attivitaTitolo')}</h2><p class="nota">${T('attivitaNota')}</p>`;
  const fatteOggi = S.fatte[oggi()] || [];
  for (const a of S.attivita) {
    const fatte = fatteSettimana(a.id); const ok = fatteOggi.includes(a.id);
    const r = el('div', 'att' + (ok ? ' fatta' : ''), `
      <button class="spunta" aria-label="${esc(a.nome)}">${ok ? ICONE.spunta : ''}</button>
      <div class="att-testo"><b>${esc(a.nome)}</b><span>${T('settimanaConta', fatte, a.obiettivo)}${fatte >= a.obiettivo ? ' ' + ICONE.spunta : ''}</span></div>
      <button class="x" title="${T('togli')}" aria-label="${T('togli')}">${ICONE.chiudi}</button>`);
    r.querySelector('.spunta').onclick = () => toggleAttivita(a.id);
    r.querySelector('.x').onclick = () => { if (confirm(T('togliAttivita', a.nome))) { S.attivita = S.attivita.filter((x) => x.id !== a.id); salva(); disegnaSentiero(); } };
    att.append(r);
  }
  const f = el('form', 'riga-att', `<input name="nome" placeholder="${T('phAttivita')}" required maxlength="40"><input name="ob" type="number" min="1" max="7" value="3" title="${T('volteSett')}"><button class="primario">+</button>`);
  f.onsubmit = (e) => { e.preventDefault(); S.attivita.push({ id: 'a' + Date.now().toString(36), nome: f.nome.value.trim(), obiettivo: +f.ob.value || 3 }); salva(); disegnaSentiero(); };
  att.append(f); box.append(att);

  // badge
  const bd = el('div', 'pannello');
  bd.innerHTML = `<h2>${T('badgeTitolo')}</h2>`;
  const griglia = el('div', 'badge-griglia');
  for (const [id] of BADGE) {
    const [nome, desc] = T('badge')[id]; const preso = S.badge[id];
    griglia.append(el('div', 'bdg' + (preso ? ' preso' : ''), `<div class="bdg-ico">${preso ? ICONE.stella : ICONE.stellaVuota}</div><b>${esc(nome)}</b><span>${esc(desc)}</span>`));
  }
  bd.append(griglia); box.append(bd);

  // statistiche: punti delle ultime 8 settimane
  const st = el('div', 'pannello');
  const sett = []; const lu = lunedi();
  for (let i = 7; i >= 0; i--) { const x = new Date(lu); x.setDate(lu.getDate() - 7 * i); sett.push(dataLocale(x)); }
  const perSett = sett.map((w) => S.eventi.filter((e) => chiaveSettimana(e.d) === w).reduce((a, e) => a + e.p, 0));
  const max = Math.max(50, ...perSett);
  const conta = (t) => S.eventi.filter((e) => e.t === t).length;
  st.innerHTML = `<h2>${T('statistiche')}</h2>
    <div class="grafico">${perSett.map((v, i) => `<div class="col"><span>${v || ''}</span><i style="height:${(v / max) * 100}%"></i><em>${new Date(sett[i] + 'T12:00').getDate()}/${new Date(sett[i] + 'T12:00').getMonth() + 1}</em></div>`).join('')}</div>
    <p class="nota">${T('puntiSettimana')}</p>
    <div class="numeri">
      <div><b>${conta('giorno')}</b><span>${T('stGiorni')}</span></div>
      <div><b>${Object.keys(S.visti).length}</b><span>${T('stSchede')}</span></div>
      <div><b>${conta('ripasso')}</b><span>${T('stRipassi')}</span></div>
      <div><b>${conta('att')}</b><span>${T('stAttivita')}</span></div>
    </div>`;
  box.append(st);
}
