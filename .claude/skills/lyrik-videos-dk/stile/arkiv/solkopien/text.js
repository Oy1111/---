// ============ tekst: hvert ord er en papirstrimmel med lysfølsom belægning ============
// Før ordet synges: grøngul strimmel med svagt latent ord. På ordet: solen eksponerer strimlen fra venstre mod højre,
// den bliver blå med HVIDE bogstaver (bogstaverne har blokeret lyset), og et skyl gør den dyb preussisk blå.
// Småord (SMALL) er ikke strimler, men Instrument Serif italic i belægningens grøngule farve direkte på bordet.
const SMALL = new Set(['jeg', 'du', 'det', 'en', 'i', 'på', 'om', 'til', 'for', 'mig', 'har', 'at', 'da', 'som', 'der', 'og', 'men', 'så', 'hvis',
  'ikk', 'sku', 'hva', 'dog', 'mine', 'mit', 'vi', 'når', 'ja', 'ka', 'ha', 'må', 'havd', 'ku', 'den', 'troed', 'gir', 'altid', 'været', 'selv', 'lige']);
const isSmall = w => !w.key && SMALL.has(w.w.toLowerCase().replace(/[^a-zæøå]/g, ''));
const F_N = 74, F_K = 118, F_S = 66;
const PADX = 20, PADY = 12;
function fontOf(w, big) { return w.key ? `italic 900 ${big}px FR9I` : `800 ${F_N}px FR8`; }
const LAYOUT = new Map();
function layoutChunk(ch) {
  if (LAYOUT.has(ch)) return LAYOUT.get(ch);
  const c = ctx; c.save();
  const nk = ch.words.filter(w => w.key).length;
  const items = ch.words.map(w => {
    const small = isSmall(w), big = w.w.replace(/[^\wæøåÆØÅ]/g, '').length > 8 ? F_K * .82 : F_K * (nk > 2 ? .84 : 1);
    if (small) { c.font = `italic 400 ${F_S}px IS`; return { w, small, font: c.font, fs: F_S, wd: c.measureText(w.w).width + 8, h: F_S }; }
    c.font = fontOf(w, big); const fs = w.key ? big : F_N;
    return { w, small, font: c.font, fs, wd: c.measureText(w.w).width + PADX * 2, h: fs * 1.08 + PADY * 2 };
  });
  c.restore();
  const maxW = 960, gap = 12, rows = []; let row = [], rw = 0;
  for (const it of items) { if (row.length && rw + gap + it.wd > maxW) { rows.push(row); row = []; rw = 0; } rw += (row.length ? gap : 0) + it.wd; row.push(it); }
  if (row.length) rows.push(row);
  let y = 214;
  rows.forEach((r, ri) => {
    const rh = Math.max(...r.map(it => it.h)), tw = r.reduce((s, it) => s + it.wd, 0) + gap * (r.length - 1);
    let x = W / 2 - tw / 2;
    r.forEach((it, k) => { it.x = x + it.wd / 2; it.y = y + rh / 2; it.rot = (rnd(it.w.t * 13 + k) - .5) * .06; it.dy = (rnd(it.w.t * 7 + k) - .5) * 8; x += it.wd + gap; });
    y += rh + 14;
  });
  LAYOUT.set(ch, items); return items;
}
// ingen overlap: en bid er helt væk, før den næste lander (sidste ord står mindst 0,16 s)
function chunkEnd(ch) { const i = CHUNKS.indexOf(ch), nx = CHUNKS[i + 1]; const lw = ch.words[ch.words.length - 1].t + .16; return Math.max(lw, nx ? Math.min(ch.t1, nx.t0 - .22) : ch.t1); }
// næste bid begynder først, når den forrige er helt væk (aldrig to bidder oven i hinanden)
function chunkStart(ch) { const i = CHUNKS.indexOf(ch); return i > 0 ? Math.max(ch.t0 - .2, chunkEnd(CHUNKS[i - 1]) + .01) : ch.t0 - .2; }
const chunkVis = (ch, t) => win(t, chunkStart(ch), chunkEnd(ch), .14, .14);
function activeChunks(t) { return CHUNKS.filter(ch => t > chunkStart(ch) && t < chunkEnd(ch)); }
// strimlerne tegnes ind i lagene (før pass'et), så de får papir, belægning, eksponering og skygge som resten
function drawLyricStrips(t) {
  for (const ch of activeChunks(t)) {
    const v = chunkVis(ch, t); if (v <= 0) continue;
    for (const it of layoutChunk(ch)) {
      if (it.small) continue;
      const w = it.w, land = eout(after(t, chunkStart(ch), .24)), lift = (1 - land) * .9 + (1 - v) * .6;
      const L = { scr: true, x: it.x + (1 - land) * 18, y: it.y + it.dy - (1 - land) * 26, a: it.rot * (1 + (1 - land) * 3), s: 1 + (1 - land) * .06 };
      const sw = it.wd, sh = it.h;
      const wash = after(t, w.t + .22, .3), wet = (1 - after(t, w.t + .5, 1.4)) * after(t, w.t + .2, .1);
      pctx.globalAlpha = v; shctx.globalAlpha = v;
      sheet(L, { w: sw, h: sh, seed: w.t * 100, amp: 1.6, tint: P.paperW, lift: .15 + lift, coat: { w: sw - 10, h: sh - 6, seed: Math.round(w.t * 37), a: 1 }, e: 0, wash: 0, wet: 0 });
      pctx.globalAlpha = 1; shctx.globalAlpha = 1;
      // eksponering fejer fra venstre mod højre på ordet
      const shp = rect(-sw / 2, -sh / 2, sw, sh);
      stateFill(L, 0, .62, shp);
      stateSweep(L, 0, after(t, w.t - .03, .18), shp, -sw / 2, 0, sw / 2, 0, .35);
      stateSweep(L, 1, wash, shp, -sw / 2, 0, sw / 2, 0, .4);
      stateFill(L, 2, wet * .8, shp);
      block(L, c => { c.font = it.font; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(w.w, 0, it.fs * .04); });
      if (w.key) flare(L, 0, 0, sw * .7, pulse(t, w.t - .05, .5) * .9);
    }
  }
}
// småord efter pass'et (skarpe, grøngul italic med mørk glorie)
function drawLyricsOver(c, t) {
  for (const ch of activeChunks(t)) {
    const v = chunkVis(ch, t); if (v <= 0) continue;
    for (const it of layoutChunk(ch)) {
      if (!it.small) continue;
      const sung = after(t, it.w.t - .03, .12), land = eout(after(t, chunkStart(ch), .24));
      c.save(); scrT(c); c.translate(it.x, it.y + it.dy - (1 - land) * 20); c.rotate(it.rot * .5);
      c.font = it.font; c.textAlign = 'center'; c.textBaseline = 'middle';
      c.globalAlpha = v * (.5 + .5 * sung);
      c.shadowColor = 'rgba(10,8,4,.85)'; c.shadowBlur = 10 * SCALE; c.fillStyle = mixHex('#b9b56a', '#e6e29a', sung);
      c.fillText(it.w.w, 0, 0); c.shadowBlur = 0; c.fillText(it.w.w, 0, 0);
      c.restore();
    }
  }
}
