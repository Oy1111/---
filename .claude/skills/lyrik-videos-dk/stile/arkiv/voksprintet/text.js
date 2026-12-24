// ============ sangteksten: skrædderkridt → trykte voks-bogstaver ============
// før ordet synges: stiplet kridt-omrids (som en skrædders markering på stoffet). På ordet: trykfarven fylder bogstavet
// nedefra (1.12 → 1.0), med kakao-kontur og et forskudt under-tryk. Nøgleord: Shrikhand i scenens accent + crackle.
// Småord: Caveat-kridt i hvidt.
const SMALL = new Set(['i', 'a', 'and', 'the', 'my', "that's", 'if', 'you', 'your', 'me', 'on', 'in', 'with', 'is', 'it', "it's", 'can', 'be', 'then', 'now', 'she', 'her', 'like', 'this', 'of', 'yeah', 'mm-mm', 'ay', 'what', "you're", "don't", 'try', "let's", 'get', 'are', 'come', 'not', 'that', 'got', 'want', 'wanna', 'we', "i'm", 'tryna', 'somewhere', 'out', 'to', "can't", 'know']);
const isSmall = w => !w.key && SMALL.has(w.w.toLowerCase().replace(/[,.?!]/g, ''));
const F_N = 84, F_K = 108, F_S = 78, TZ = { y0: 190, y1: 610 };
const LAYOUT = new Map();
let CRKPAT = null;
function prepText() {
  const c = mk(CT, CT), x = c.getContext('2d'), im = x.createImageData(CT, CT), [r, g, b] = hexRGB(P.indigoD);
  for (let i = 0; i < CT * CT; i++) { im.data[i * 4] = r; im.data[i * 4 + 1] = g; im.data[i * 4 + 2] = b; im.data[i * 4 + 3] = CRK[i]; }
  x.putImageData(im, 0, 0); CRKPAT = ctx.createPattern(c, 'repeat');
}
function layoutChunk(ch) {
  if (LAYOUT.has(ch)) return LAYOUT.get(ch);
  const c = ctx; c.save();
  const items = ch.words.map(w => {
    const small = isSmall(w), txt = w.w.replace(/[,.]$/, '');
    if (small) { c.font = `700 ${F_S}px CAV`; return { w, txt: txt.toLowerCase(), small, font: c.font, wd: c.measureText(txt).width + 8, h: F_S * .95 }; }
    const up = txt.toUpperCase(); c.font = w.key ? `400 ${F_K}px SHR` : `400 ${F_N}px LIL`;
    return { w, txt: up, small, font: c.font, wd: c.measureText(up).width + 14, h: (w.key ? F_K * 1.1 : F_N * 1.02) };
  });
  c.restore();
  const maxW = 950, gap = 18; let rows, sc = 1;
  for (let it = 0; it < 8; it++) {
    rows = []; let row = [], rw = 0;
    for (const x of items) { const wd = x.wd * sc; if (row.length && rw + gap + wd > maxW) { rows.push(row); row = []; rw = 0; } rw += (row.length ? gap : 0) + wd; row.push(x); }
    if (row.length) rows.push(row);
    const th = rows.reduce((s, r) => s + Math.max(...r.map(x => x.h)) * sc + 10, -10);
    if (th <= TZ.y1 - TZ.y0) break; sc *= .92;
  }
  const th = rows.reduce((s, r) => s + Math.max(...r.map(x => x.h)) * sc + 10, -10);
  let y = (TZ.y0 + TZ.y1) / 2 - th / 2;
  rows.forEach((r, ri) => {
    const rh = Math.max(...r.map(x => x.h)) * sc, tw = r.reduce((s, x) => s + x.wd * sc, 0) + gap * (r.length - 1);
    let x = 540 - tw / 2;
    r.forEach((it, k) => { it.sc = sc; it.x = x + it.wd * sc / 2; it.y = y + rh / 2 + (it.small ? 6 : 0); it.rot = (rnd(it.w.t * 13 + k) - .5) * .05; x += it.wd * sc + gap; });
    y += rh + 10;
  });
  LAYOUT.set(ch, items); return items;
}
function chunkEnd(ch) { const i = CHUNKS.indexOf(ch), nx = CHUNKS[i + 1]; const lw = ch.words[ch.words.length - 1].t + .2; return Math.max(lw, nx ? nx.t0 - .3 : ch.t1); }
function chunkStart(ch) { const i = CHUNKS.indexOf(ch); return i > 0 ? Math.max(ch.t0 - .3, chunkEnd(CHUNKS[i - 1]) + .02) : ch.t0 - .3; }
function activeChunks(t) { return CHUNKS.filter(ch => t > chunkStart(ch) && t < (ch === CHUNKS[CHUNKS.length - 1] ? TOTAL - .08 : chunkEnd(ch))); }
function drawLyrics(c, t) {
  for (const ch of activeChunks(t)) {
    const S = SCN[sceneAt(ch.words[0].t + .02)], cs = chunkStart(ch), ce = ch === CHUNKS[CHUNKS.length - 1] ? TOTAL - .08 : chunkEnd(ch);
    layoutChunk(ch).forEach((it, k) => {
      const w = it.w, land = eout(after(t, cs + k * .03, .18)), leave = after(t, ce - .16 + k * .012, .14), vis = land * (1 - leave);
      if (vis <= 0) return;
      const u = after(t, w.t - .06, .16), hit = w.key ? pulse(t, w.t, .32) : 0;
      c.save(); scrT(c); c.translate(it.x, it.y - 12 * leave); c.rotate(it.rot); c.scale(it.sc, it.sc);
      c.font = it.font; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
      if (it.small) {
        const a = (.38 + .62 * u) * vis, s = 1 + .14 * (1 - eout(u)) * (u > 0);
        c.scale(s, s); c.globalAlpha = a; c.shadowColor = 'rgba(20,10,4,.75)'; c.shadowBlur = 10; c.fillStyle = P.white; c.fillText(it.txt, 0, 2);
        c.restore(); return;
      }
      // kridt-omrids (før ordet / over det ikke-trykte stykke)
      const hh = it.h * .62;
      if (u < 1) { c.save(); c.globalAlpha = .62 * vis; c.setLineDash([9, 7]); c.lineWidth = 3.2; c.strokeStyle = P.white; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 6;
        if (u > 0) { c.beginPath(); c.rect(-2000, -2000, 4000, 2000 + hh - 2 * hh * eout(u)); c.clip(); } c.strokeText(it.txt, 0, 4); c.restore(); }
      if (u > 0) {
        const s = (1.12 - .12 * eout(u)) * (1 + .08 * hit); c.save(); c.globalAlpha = vis; c.scale(s, s);
        c.beginPath(); c.rect(-2000, hh - 2 * hh * eout(u) - 10, 4000, 4000); c.clip();
        c.lineWidth = w.key ? 13 : 10; c.strokeStyle = P.cocoa; c.strokeText(it.txt, 0, 4);
        c.fillStyle = w.key ? S.acc2 : P.indigo; c.fillText(it.txt, 5, 9);
        c.fillStyle = w.key ? S.acc : P.wax; c.fillText(it.txt, 0, 4);
        if (CRKPAT) { c.globalAlpha = vis * (w.key ? .55 : .3); c.fillStyle = CRKPAT; c.fillText(it.txt, 0, 4); }
        if (hit > 0) { c.globalAlpha = vis * hit * .5; c.fillStyle = P.white; c.fillText(it.txt, 0, 4); }
        c.restore();
      }
      c.restore();
    });
  }
}
