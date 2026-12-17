// ============ TYPOGRAFI: sangteksten er GLASBOGSTAVER med bly om ============
// Ordene tegnes i design-lærredet (skærm-koordinater) med en tyk mørk blykant og glasfarve indeni og får tekst-flag,
// så glas-passet giver dem glastekstur. Lys pr. ord ligger i flag-lærredets B-kanal: et ord står som mørkt glas,
// indtil det synges, så tændes det med et lysglimt. Bag teksten dæmpes baglyset (læsbarhed).
// små ord: IM Fell English italic i rav · ord: Uncial Antiqua i creme · nøgleord: Uncial Antiqua stort i farvet glas (læselige middelalder-versaler)
const SMALL = new Set(['have', 'on', 'me', 'my', 'let', 'turn', 'i', 'the', 'to', 'no', 'mo', 'cause', 'it', 'can', 'if', 'you', 'want', 'its', 'is', 'or', 'then', 'up', 'a', 'im', 'some', 'this', 'be', 'when', 'like', 'yeah', 'dont', 'got', 'nggas', 'ngga', 'wish', 'pon', 'first', 'back', 'keep', 'catch', 'act', 'call', 'make']);
const KEYCOL = { mercy: '#e23a5c', soul: '#ffe9a8', heart: '#e0203f', cold: '#bfe3ff', me: '#f5c84c', many: '#b07cff', men: '#b07cff', death: '#d1203a', cry: '#9fd0ff', sky: '#7fb4ff', it: '#f5c84c', got: '#f5c84c', on: '#f5c84c', run: '#ffb347', up: '#ffb347', look: '#c9a7ff', pop: '#f5c84c', smoke: '#c8bfe0', two: '#b07cff', fours: '#f5c84c', kobe: '#f5c84c', ridin: '#e9e5f2', hidin: '#7fb4ff', slidin: '#f5c84c', owe: '#f5c84c', feet: '#bfe3ff', tough: '#f5c84c', police: '#5d9bff', friends: '#ffd9e0', bands: '#5ccf86', raybans: '#c9a7ff', og: '#f5c84c', trophy: '#f5c84c', shoot: '#ff8a3d', back: '#ff8a3d', '09': '#ffb347', woo: '#f5c84c', automatic: '#ff8a3d', clap: '#f5c84c', first: '#ff8a3d' };
const F_N = 76, F_S = 70, F_K = 136;
const keyN = w => w.toLowerCase().replace(/[^a-z0-9]/g, '');
function layoutChunk(c, ch) {
  if (ch._lay) return ch._lay;
  const maxW = 960;
  const items = ch.words.map(w => {
    const n = keyN(w.w), small = !w.key && SMALL.has(n);
    const disp = w.key ? w.w.toUpperCase().replace(/[",.?]/g, '') : small ? w.w.replace(/[",.?]/g, '') : w.w.toUpperCase().replace(/[",.?]/g, '');
    const nk = ch.words.filter(q => q.key).length, px = w.key ? Math.round((disp.length > 7 ? 112 : F_K) * (nk > 2 ? .74 : 1)) : small ? F_S : F_N;
    const font = w.key ? `400 ${px}px UA` : small ? `italic 400 ${px}px FE` : `400 ${px}px UA`;
    c.font = font; const wd = c.measureText(disp).width;
    return { ...w, disp, px, font, wd, small, asc: w.key ? px * .74 : small ? px * .62 : px * .7, col: w.key ? (KEYCOL[n] || '#f5c84c') : small ? '#f2c14e' : '#f3eee0' };
  });
  const sp = 22, rows = []; let row = [], rw = 0;
  for (const it of items) { if (row.length && rw + sp + it.wd > maxW) { rows.push(row); row = []; rw = 0; } rw += (row.length ? sp : 0) + it.wd; row.push(it); }
  if (row.length) rows.push(row);
  let y = 200; const out = [];
  for (const r of rows) {
    const asc = Math.max(...r.map(i => i.asc)), tw = r.reduce((s, i) => s + i.wd, 0) + sp * (r.length - 1);
    let x = W / 2 - tw / 2; y += asc;
    for (const it of r) { out.push({ ...it, x, y }); x += it.wd + sp; }
    y += 34;
  }
  ch._lay = out; ch._y1 = y; return out;
}
function chunkWin(i) {
  const ch = CHUNKS[i]; if (ch._win) return ch._win;
  const nx = CHUNKS[i + 1], pv = i > 0 ? chunkWin(i - 1) : null;
  const lastW = ch.words[ch.words.length - 1].t;
  const outS = nx ? Math.max(Math.min(ch.t1 + .05, nx.t0 - .3), lastW + .16) : ch.t1 + .05, inS = pv ? Math.max(ch.t0 - .22, pv[2] + .01) : ch.t0 - .22;
  return (ch._win = [inS, clamp(ch.t0 - inS + .02, .06, .2), outS + .18, outS]);
}
// tegn ét ord som glas (design + flag) · lys: 0 = mørkt glas, 1 = normalt tændt, >1 = glimt
function glassWord(it, x, y, light, a, scale = 1) {
  const v = Math.round(255 * clamp(light / 2));
  for (const c of [dctx, fctx]) { c.save(); scrT(c); c.translate(x + it.wd / 2, y - it.asc / 2); c.scale(scale, scale); c.translate(-(x + it.wd / 2), -(y - it.asc / 2)); c.font = it.font; c.textBaseline = 'alphabetic'; c.lineJoin = 'round'; c.miterLimit = 2; }
  const lw = it.small ? 12 : it.key ? 20 : 15;
  dctx.globalAlpha = a; dctx.lineWidth = lw; dctx.strokeStyle = P.lead; dctx.strokeText(it.disp, x, y); dctx.fillStyle = it.col; dctx.fillText(it.disp, x, y);
  if (a > .5) { fctx.lineWidth = lw; fctx.strokeStyle = fctx.fillStyle = `rgb(0,255,${v})`; fctx.strokeText(it.disp, x, y); fctx.fillText(it.disp, x, y); }
  dctx.restore(); fctx.restore();
}
function drawLyricsGlass(t, cam) {
  for (let i = 0; i < CHUNKS.length; i++) {
    const ch = CHUNKS[i], [inS, inD, outE, outS] = chunkWin(i);
    if (t < inS || t > outE) continue;
    const a = Math.min(after(t, inS, inD), 1 - after(t, outS, .18)); if (a <= 0) continue;
    const lay = layoutChunk(dctx, ch);
    // dæmp baglyset bag tekstblokken
    const y0 = 150, y1 = ch._y1 + 40;
    kctx.save(); scrT(kctx, 4); kctx.globalCompositeOperation = 'multiply'; kctx.filter = `blur(${10 * SCALE}px)`; kctx.fillStyle = modeCol('dark', .62 * a);
    kctx.fillRect(40, y0, W - 80, y1 - y0); kctx.restore();
    for (const it of lay) {
      const k = after(t, it.t - .04, .12);
      const flash = it.key ? 1.1 * pulse(t, it.t - .04, .45) : .6 * pulse(t, it.t - .04, .3);
      const light = .48 + .72 * k + flash;
      const pop = it.key ? 1 + .14 * (1 - eout(after(t, it.t - .04, .3))) * (k > 0 ? 1 : 0) : 1;
      glassWord(it, it.x, it.y, light, a, pop * (1 + .03 * after(t, outS, .18)));
    }
  }
  if (typeof outroGlass === 'function') outroGlass(t);
}

// ============ OUTRO: titel-ringen i rosen lyser (verdenen) -> blyindfattet plade med kunstner, titel og opfordringer ============
function iconHeart(c, x, y, s) { c.beginPath(); heartP(x, y, s)(c); }
function outroGlass(t) {
  const t0 = OUT_T0 + .55; if (t < t0) return;
  const k1 = after(t, t0, .35), k2 = after(t, t0 + .5, .3), k3 = (i) => after(t, t0 + .9 + i * .16, .25), k4 = after(t, t0 + 1.6, .3);
  // mørk plade (tekst-flag, lavt lys = næsten sort glas med blykant)
  const py0 = 1352, py1 = 1880;
  for (const c of [dctx, fctx]) { c.save(); scrT(c); }
  dctx.globalAlpha = k1; dctx.fillStyle = '#20182e'; rrect(dctx, 70, py0, W - 140, py1 - py0, 44); dctx.fill(); dctx.lineWidth = 18; dctx.strokeStyle = P.lead; dctx.stroke();
  dctx.lineWidth = 8; dctx.strokeStyle = P.gold; rrect(dctx, 92, py0 + 22, W - 184, py1 - py0 - 44, 30); dctx.stroke();
  if (k1 > .5) { fctx.fillStyle = 'rgb(0,255,70)'; rrect(fctx, 70, py0, W - 140, py1 - py0, 44); fctx.fill(); fctx.lineWidth = 18; fctx.strokeStyle = 'rgb(0,255,70)'; fctx.stroke(); fctx.lineWidth = 8; fctx.strokeStyle = 'rgb(0,255,230)'; rrect(fctx, 92, py0 + 22, W - 184, py1 - py0 - 44, 30); fctx.stroke(); }
  dctx.restore(); fctx.restore();
  const word = (txt, x, y, font, col, light, a, lw = 12, align = 'center') => {
    for (const c of [dctx, fctx]) { c.save(); scrT(c); c.font = font; c.textAlign = align; c.textBaseline = 'middle'; c.lineJoin = 'round'; }
    dctx.globalAlpha = a; dctx.lineWidth = lw; dctx.strokeStyle = P.lead; dctx.strokeText(txt, x, y); dctx.fillStyle = col; dctx.fillText(txt, x, y);
    if (a > .5) { const v = Math.round(255 * clamp(light / 2)); fctx.lineWidth = lw; fctx.strokeStyle = fctx.fillStyle = `rgb(0,255,${v})`; fctx.strokeText(txt, x, y); fctx.fillText(txt, x, y); }
    dctx.restore(); fctx.restore();
  };
  word('POP SMOKE', W / 2, 1430, '900 70px GG', P.amber, 1.2 + .8 * pulse(t, t0 + .1, .5), k1, 12);
  word('Got It On Me', W / 2, 1522, '400 104px UF', '#f6f1ff', 1.25 + .9 * pulse(t, t0 + .5, .5), k2, 14);
  const rows = [['LIKE', 'hvis den ramte', '#e23a5c'], ['FØLG', 'for mere', '#5ccf86'], ['SKRIV', 'hvad du synes', '#7fb4ff']];
  rows.forEach(([a, b, col], i) => {
    const y = 1628 + i * 62, k = k3(i); if (k <= 0) return;
    // ikoner som glasstykker
    for (const c of [dctx, fctx]) { c.save(); scrT(c); }
    dctx.globalAlpha = k; dctx.fillStyle = col; dctx.strokeStyle = P.lead; dctx.lineWidth = 8; dctx.lineJoin = 'round';
    const ix = 250;
    const path = c => { c.beginPath(); if (i === 0) heartP(ix, y + 2, 24)(c); else if (i === 1) { c.moveTo(ix - 22, y); c.lineTo(ix - 6, y + 18); c.lineTo(ix + 24, y - 18); c.lineTo(ix + 14, y - 26); c.lineTo(ix - 6, y + 2); c.lineTo(ix - 14, y - 8); c.closePath(); } else { c.moveTo(ix - 26, y - 20); c.lineTo(ix + 26, y - 20); c.lineTo(ix + 26, y + 10); c.lineTo(ix - 2, y + 10); c.lineTo(ix - 16, y + 24); c.lineTo(ix - 14, y + 10); c.lineTo(ix - 26, y + 10); c.closePath(); } };
    path(dctx); dctx.stroke(); dctx.fill();
    if (k > .5) { fctx.fillStyle = fctx.strokeStyle = 'rgb(0,255,230)'; fctx.lineWidth = 8; path(fctx); fctx.stroke(); fctx.fill(); }
    dctx.restore(); fctx.restore();
    word(a, 300, y, '900 50px GG', '#f3eee0', 1.25, k, 10, 'left');
    word(b, 300 + (a === 'SKRIV' ? 150 : a === 'FØLG' ? 128 : 112), y, 'italic 400 46px FE', P.amber, 1.2, k, 9, 'left');
  });
  word('og ønsk det næste nummer', W / 2, 1824, 'italic 400 48px FE', '#f3eee0', 1.15, k4, 9);
}
