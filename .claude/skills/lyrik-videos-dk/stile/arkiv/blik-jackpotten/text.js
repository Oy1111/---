// ============ sangteksten på marqueen: blikplader, der vipper op på ordet ============
// normale ord: creme plade med røde Alfa Slab-bogstaver · nøgleord: solgul skydeskive-plade med Rye + nitter ·
// småord: creme Lobster-script trykt direkte på det navy felt. Før ordet synges, vender pladen stål-bagsiden ud.
const SMALL = new Set(['i', 'a', 'and', 'the', 'my', 'that\'s', 'if', 'you', 'your', 'me', 'on', 'in', 'with', 'is', 'it', 'it\'s', 'can', 'be', 'then', 'now', 'she', 'her', 'like', 'this', 'of', 'yeah', 'mm-mm', 'ay', 'what', 'you\'re', 'don\'t', 'try', 'let\'s', 'get', 'are', 'come', 'not', 'that', 'got', 'want', 'wanna', 'we', 'i\'m', 'tryna', 'somewhere', 'out', 'to', 'can\'t', 'know']);
const isSmall = w => !w.key && SMALL.has(w.w.toLowerCase().replace(/[,.?!]/g, ''));
const F_N = 82, F_K = 114, F_S = 72, PADX = 16, PADY = 10;
const LAYOUT = new Map();
function layoutChunk(ch) {
  if (LAYOUT.has(ch)) return LAYOUT.get(ch);
  const c = ctx; c.save();
  const items = ch.words.map(w => {
    const small = isSmall(w), txt = w.w.replace(/[,.?!]$/, '') + (/[?!]$/.test(w.w) ? w.w.slice(-1) : '');
    if (small) { c.font = `400 ${F_S}px LOB`; return { w, txt: w.w, small, font: c.font, fs: F_S, wd: c.measureText(w.w).width + 6, h: F_S * 1.1 }; }
    const up = txt.toUpperCase(); c.font = w.key ? `400 ${F_K}px RYE` : `400 ${F_N}px ALFA`; const fs = w.key ? F_K : F_N;
    return { w, txt: up, small, font: c.font, fs, wd: c.measureText(up).width + PADX * 2 + (w.key ? 16 : 0), h: fs * 1.02 + PADY * 2 };
  });
  c.restore();
  const maxW = 900, gap = 12; let rows, sc = 1;
  for (let it = 0; it < 6; it++) {
    rows = []; let row = [], rw = 0;
    for (const x of items) { const wd = x.wd * sc; if (row.length && rw + gap + wd > maxW) { rows.push(row); row = []; rw = 0; } rw += (row.length ? gap : 0) + wd; row.push(x); }
    if (row.length) rows.push(row);
    const th = rows.reduce((s, r) => s + Math.max(...r.map(x => x.h)) * sc + 16, -16);
    if (th <= 400) break; sc *= .9;
  }
  const th = rows.reduce((s, r) => s + Math.max(...r.map(x => x.h)) * sc + 16, -16);
  let y = (MQ.y0 + MQ.y1) / 2 - th / 2;
  rows.forEach(r => {
    const rh = Math.max(...r.map(x => x.h)) * sc, tw = r.reduce((s, x) => s + x.wd * sc, 0) + gap * (r.length - 1);
    let x = 540 - tw / 2;
    r.forEach((it, k) => { it.sc = sc; it.x = x + it.wd * sc / 2; it.y = y + rh / 2 + (it.small ? 4 : 0); it.rot = (rnd(it.w.t * 13 + k) - .5) * .035; x += it.wd * sc + gap; });
    y += rh + 16;
  });
  LAYOUT.set(ch, items); return items;
}
function chunkEnd(ch) { const i = CHUNKS.indexOf(ch), nx = CHUNKS[i + 1]; const lw = ch.words[ch.words.length - 1].t + .2; return Math.max(lw, nx ? nx.t0 - .3 : ch.t1); }
function chunkStart(ch) { const i = CHUNKS.indexOf(ch); return i > 0 ? Math.max(ch.t0 - .25, chunkEnd(CHUNKS[i - 1]) + .02) : ch.t0 - .25; }
// sidste bid (L24) bliver stående til loopet
function activeChunks(t) { return CHUNKS.filter(ch => t > chunkStart(ch) && (t < chunkEnd(ch) || ch === CHUNKS[CHUNKS.length - 1])); }
function drawLyrics(t) {
  for (const ch of activeChunks(t)) {
    const cs = chunkStart(ch), ce = ch === CHUNKS[CHUNKS.length - 1] ? 1e9 : chunkEnd(ch);
    layoutChunk(ch).forEach((it, k) => {
      const w = it.w, land = eout(after(t, cs + k * .025, .14)), leave = after(t, ce - .14 + k * .012, .12);
      const vis = land * (1 - leave); if (vis <= 0) return;
      if (it.small) { // trykt script: tones op på ordet
        const v = after(t, w.t - .05, .12) * (1 - leave);
        if (v > 0) ink({ x: it.x, y: it.y, a: it.rot, s: it.sc }, P.cream, c => { c.font = it.font; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(it.txt, 0, 0); }, { alpha: v, gloss: .5 });
        return;
      }
      // vip: bagside (stål) -> forside på ordet (hængsel i bunden)
      const u = after(t, w.t - .07, .16), face = u > .5, fl = Math.abs(Math.cos(Math.PI * u)) * vis;
      const L = { x: it.x, y: it.y + it.h * it.sc / 2, a: it.rot, s: it.sc, sy: Math.max(.02, fl) };
      const wd = it.wd, h = it.h, dark = 1 - fl;
      if (!face) {
        tin(L, rrectP(-wd / 2, -h, wd, h, 10), { col: mixHex('#c9ccd1', '#55575c', dark * .6), metal: .9, gloss: .85, h: .5, bev: 6, dep: .3, sh: 6 * fl });
        ink(L, '#9fa3a9', c => { c.globalAlpha = .5; c.fillRect(-wd / 2 + 10, -h * .55, wd - 20, 3); });
        return;
      }
      const hit = pulse(t, w.t, .35);
      if (w.key) {
        tin(L, rrectP(-wd / 2, -h, wd, h, 14), { col: mixHex(P.sun, '#6b4a10', dark * .6), h: .55, bev: 8, dep: .35, gloss: .8, sh: 8 * fl, emis: hit * .25 });
        ink(L, P.red, c => { c.lineWidth = 4; c.strokeRect(-wd / 2 + 9, -h + 9, wd - 18, h - 18); }, { gloss: .7 });
        for (const sx of [-1, 1]) rivet(L, sx * (wd / 2 - 16), -h / 2, 5);
        tinText(sub(L, 0, -h / 2 + 2), it.txt, it.font, mixHex(P.red, '#3a0a0a', dark * .5), { dh: .16, blur: 2.5 });
      } else {
        tin(L, rrectP(-wd / 2, -h, wd, h, 10), { col: mixHex(P.cream, '#5a5040', dark * .6), h: .5, bev: 6, dep: .3, gloss: .7, sh: 6 * fl });
        tinText(sub(L, 0, -h / 2 + 2), it.txt, it.font, mixHex(P.red, '#3a0a0a', dark * .5), { dh: .12, blur: 2 });
      }
    });
  }
}
// nøgleord giver pære-blitz
HIT = t => { let v = SPIN_END.length ? pulse(t, SPIN_END[11], 1.3) : 0; for (const ch of CHUNKS) for (const w of ch.words) if (w.key) v = Math.max(v, pulse(t, w.t - .02, .3) * .8); return v; };
