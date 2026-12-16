// ============ Typografi: kobberstik-skrift + graverede nøgleord ============
// små ord: Pinyon Script (kobberstik) i grøn blæk med papir-halo.
// nøgleord: Cinzel Decorative 900 med linje-fyld (som en graveret valør), først BLINDPRÆGET (relief uden blæk),
// så TRYKT på ordet (presse-stød, blæk der spreder sig), og blækket skifter kobber -> grøn (farveskift-blæk).
const F_SMALL = '400 68px Pinyon', F_KEY = '900 112px CinzelD';
function fontPx(f, px) { return f.replace(/\d+px/, px + 'px'); }

const TEXT_OPT = {}; // pr. linje: {ks, y, maxW, x}
function layoutChunk(c, ch) {
  if (ch._lay) return ch._lay;
  Object.assign(ch, TEXT_OPT[ch.li] || {});
  const maxW = ch.maxW || 960, ks = ch.ks || 1;
  const items = ch.words.map(w => {
    const kp = Math.round(112 * ks * (w.ks || 1));
    const f = w.key ? fontPx(F_KEY, kp) : fontPx(F_SMALL, Math.round(68 * ks));
    c.font = f; const wd = c.measureText(w.key ? w.w.toUpperCase() : w.w).width;
    return { ...w, f, wd, px: w.key ? kp : 68 * ks, asc: w.key ? 88 * ks * (w.ks || 1) : 50 * ks };
  });
  const sp = 22 * ks, rows = []; let row = [], rw = 0;
  for (const it of items) {
    if (row.length && (rw + sp + it.wd > maxW || it.br)) { rows.push(row); row = []; rw = 0; }
    rw += (row.length ? sp : 0) + it.wd; row.push(it);
  }
  if (row.length) rows.push(row);
  let y = ch.y || 300; const out = [];
  for (const r of rows) {
    const asc = Math.max(...r.map(i => i.asc)); const tw = r.reduce((s, i) => s + i.wd, 0) + sp * (r.length - 1);
    let x = (ch.x || W / 2) - tw / 2; y += asc;
    for (const it of r) { out.push({ ...it, x, y }); x += it.wd + sp; }
    y += 44 * ks;
  }
  ch._lay = out; return out;
}

// linje-mønstre til nøgleord (cachet pr. farve-trin)
const PAT = {};
function linePat(c, col) {
  if (PAT[col]) return PAT[col];
  const tl = mk(12, 5), x = tl.getContext('2d'); x.fillStyle = col; x.fillRect(0, 0, 12, 3.1);
  return (PAT[col] = c.createPattern(tl, 'repeat'));
}
const wordCan = mk(1200, 300), wctx = wordCan.getContext('2d');
function drawKey(c, it, t, alphaAll, dk = 0) {
  const k = after(t, it.t - .03, .14);           // presse-stød
  const txt = it.w.toUpperCase();
  const x = it.x, y = it.y, w = it.wd, s = SCALE;
  c.save(); c.font = it.f; c.textBaseline = 'alphabetic';
  // papir-halo (læsbarhed oven på gravering)
  const HALO = dk > .5 ? 'rgba(6,14,10,.9)' : 'rgba(241,239,222,.95)', HALF = dk > .5 ? 'rgba(6,14,10,.5)' : 'rgba(241,239,222,.55)';
  c.globalAlpha = alphaAll * (.55 + .45 * k); c.shadowColor = HALO; c.shadowBlur = 26 * s; c.fillStyle = HALF;
  c.fillText(txt, x, y); c.fillText(txt, x, y); c.shadowColor = 'transparent';
  // blindpræg (relief uden blæk) før ordet synges
  if (k < 1) {
    c.globalAlpha = alphaAll * .55 * (1 - k);
    c.fillStyle = 'rgba(255,255,248,.9)'; c.fillText(txt, x - 2, y - 2);
    c.fillStyle = 'rgba(60,70,50,.45)'; c.fillText(txt, x + 2, y + 2);
    c.fillStyle = dk > .5 ? 'rgba(90,110,98,1)' : 'rgba(228,226,208,1)'; c.fillText(txt, x, y);
  }
  if (k > 0) {
    // trykt: blæk i linje-fyld + kontur, farveskift kobber -> grøn efter tryk
    const shift = after(t, it.t + .05, .7), col = dk > .5 ? mixHex('#f0b070', '#cfeedd', clamp(shift)) : shiftInk(shift);
    const glint = pulse(t, it.t + .1, .9);
    wctx.setTransform(1, 0, 0, 1, 0, 0); wctx.clearRect(0, 0, 1200, 300); wctx.font = it.f; wctx.textBaseline = 'alphabetic';
    if ('letterSpacing' in wctx) wctx.letterSpacing = '0px';
    const ox = 30, oy = 210;
    wctx.fillStyle = linePat(wctx, col); wctx.fillText(txt, ox, oy);
    wctx.strokeStyle = col; wctx.lineWidth = 2.6; wctx.strokeText(txt, ox, oy);
    // strejflys-glimt hen over (holdes i en vinkel mod lampen)
    if (glint > 0) {
      const gx = ox + (after(t, it.t + .1, .9) * 1.4 - .2) * w; const gg = wctx.createLinearGradient(gx - 70, 0, gx + 70, 0);
      gg.addColorStop(0, 'rgba(255,240,200,0)'); gg.addColorStop(.5, `rgba(255,236,190,${.85 * glint})`); gg.addColorStop(1, 'rgba(255,240,200,0)');
      wctx.globalCompositeOperation = 'source-atop'; wctx.fillStyle = gg; wctx.fillRect(0, 0, 1200, 300); wctx.globalCompositeOperation = 'source-over';
    }
    const pop = 1 + .22 * (1 - eout(k)), sp = (1 - k) * 5;
    c.globalAlpha = alphaAll * clamp(k * 1.6);
    if (sp > .3) c.filter = `blur(${sp * s}px)`;
    c.translate(x + w / 2, y - it.asc / 2); c.scale(pop, pop); c.translate(-(x + w / 2), -(y - it.asc / 2));
    // præget skygge (blækket står ophøjet)
    c.shadowColor = 'rgba(15,31,25,.35)'; c.shadowBlur = 3 * s; c.shadowOffsetX = 1.5 * s; c.shadowOffsetY = 2 * s;
    c.drawImage(wordCan, x - ox, y - oy);
    c.filter = 'none';
  }
  c.restore();
}
function drawSmall(c, it, t, alphaAll, dk = 0) {
  const k = after(t, it.t - .03, .16);
  c.save(); c.font = it.f; c.textBaseline = 'alphabetic';
  c.globalAlpha = alphaAll * (.25 + .75 * k);
  c.shadowColor = dk > .5 ? 'rgba(6,14,10,1)' : 'rgba(241,239,222,1)'; c.shadowBlur = 16 * SCALE;
  c.fillStyle = dk > .5 ? 'rgba(6,14,10,.6)' : 'rgba(241,239,222,.6)'; c.fillText(it.w, it.x, it.y); c.fillText(it.w, it.x, it.y);
  c.shadowColor = 'transparent';
  c.fillStyle = dk > .5 ? (k > 0 ? '#f3f0dc' : '#9fb3a6') : (k > 0 ? P.ink : '#55705f');
  c.fillText(it.w, it.x, it.y - 8 * (1 - eout(k)) * (k > 0 ? 1 : 0));
  c.restore();
}
// vinduer: næste bid må først tone ind, når den forrige er væk (ingen ord oven i hinanden)
function chunkWin(i) {
  const ch = CHUNKS[i]; if (ch._win) return ch._win;
  const nx = CHUNKS[i + 1], pv = i > 0 ? chunkWin(i - 1) : null;
  const lastW = ch.words[ch.words.length - 1].t;
  const outS = nx ? Math.max(Math.min(ch.t1 + .05, nx.t0 - .34), lastW + .16) : ch.t1 + .05, inS = pv ? Math.max(ch.t0 - .28, pv[2] + .01) : ch.t0 - .28;
  return (ch._win = [inS, clamp(ch.t0 - inS + .02, .08, .22), outS + .16, outS]);
}
// lyshed bag en tekst-blok (måles i den færdige frame) -> mørk eller lys typografi
function chunkL(c, lay) {
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
  for (const it of lay) { x0 = Math.min(x0, it.x); x1 = Math.max(x1, it.x + it.wd); y0 = Math.min(y0, it.y - it.asc); y1 = Math.max(y1, it.y); }
  const X = Math.max(0, Math.round(x0 * SCALE)), Y = Math.max(0, Math.round(y0 * SCALE)), Wd = Math.max(4, Math.round((x1 - x0) * SCALE)), Hd = Math.max(4, Math.round((y1 - y0) * SCALE));
  const d = c.getImageData(X, Y, Math.min(Wd, RW - X), Math.min(Hd, RH - Y)).data; let s = 0, n = 0;
  for (let i = 0; i < d.length; i += 4 * 7) { s += d[i] * .3 + d[i + 1] * .59 + d[i + 2] * .11; n++; }
  return n ? s / n / 255 : .8;
}
function drawLyrics(c, t) {
  c.save(); scrT(c);
  for (let i = 0; i < CHUNKS.length; i++) {
    const ch = CHUNKS[i], [inS, inD, outE, outS] = chunkWin(i);
    if (t < inS || t > outE) continue;
    const a = Math.min(after(t, inS, inD), 1 - after(t, outS, .16));
    if (a <= 0) continue;
    const lay = layoutChunk(c, ch), dk = 1 - clamp((chunkL(c, lay) - .36) / .2);
    for (const it of lay) (it.key ? drawKey : drawSmall)(c, it, t, a, dk);
  }
  c.restore();
}
