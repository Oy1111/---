// ============ Typografi: kridt skrevet på asfalten ============
// små ord: Gochi Hand (barnehåndskrift) i hvidt kridt · nøgleord: Luckiest Guy som BOBLE-BOGSTAVER
// (hvid kridt-kontur + skraveret fyld i nøgleordets farve), skrevet frem venstre->højre med kridtstøv.
// Hele teksten køres gennem kridt-passet med en skærm-forankret asfalt-tekstur, så den ser kridtet ud.
// Ud: tørres af (smøres ned og falmer).
const txtC = mk(RW, RH), txctx = txtC.getContext('2d', { willReadFrequently: true });
const txtOut = mk(RW, RH), txoctx = txtOut.getContext('2d'), txtImg = txoctx.createImageData(RW, RH);
const TXT_CAM = { x: 3000, y: 7000, z: 1.6, r: .3 };
const F_SMALL = 74, F_KEY = 124;
const KEYCOL = {}; // pr. linje: farve på nøgleord (fx {3: P.purple})
const TEXT_OPT = {}; // pr. linje: {ks, y, maxW}
function wordKeyCol(ch, it) { return it.col || KEYCOL[ch.li] || P.gold; }
function layoutChunk(c, ch) {
  if (ch._lay) return ch._lay;
  Object.assign(ch, TEXT_OPT[ch.li] || {});
  const maxW = ch.maxW || 940, ks = ch.ks || 1;
  const items = ch.words.map(w => {
    const disp = w.key ? w.w.toUpperCase().replace(/[",.?]/g, '') : w.w;
    const px = Math.round((w.key ? F_KEY : F_SMALL) * ks * (w.ks || 1));
    c.font = `400 ${px}px ${w.key ? 'LG' : 'GH'}`; const wd = c.measureText(disp).width + (w.key ? px * .1 : 0);
    return { ...w, disp, px, wd, asc: w.key ? px * .78 : px * .62 };
  });
  const sp = 20 * ks, rows = []; let row = [], rw = 0;
  for (const it of items) {
    if (row.length && rw + sp + it.wd > maxW) { rows.push(row); row = []; rw = 0; }
    rw += (row.length ? sp : 0) + it.wd; row.push(it);
  }
  if (row.length) rows.push(row);
  let y = ch.y || 210; const out = [];
  for (const r of rows) {
    const asc = Math.max(...r.map(i => i.asc)); const tw = r.reduce((s, i) => s + i.wd, 0) + sp * (r.length - 1);
    let x = W / 2 - tw / 2; y += asc;
    for (const it of r) { out.push({ ...it, x, y }); x += it.wd + sp; }
    y += 30 * ks;
  }
  ch._lay = out; return out;
}
// vinduer: næste bid toner først ind, når den forrige er væk (ingen ord oven i hinanden)
function chunkWin(i) {
  const ch = CHUNKS[i]; if (ch._win) return ch._win;
  const nx = CHUNKS[i + 1], pv = i > 0 ? chunkWin(i - 1) : null;
  const lastW = ch.words[ch.words.length - 1].t;
  const outS = nx ? Math.max(Math.min(ch.t1 + .05, nx.t0 - .3), lastW + .16) : ch.t1 + .05, inS = pv ? Math.max(ch.t0 - .22, pv[2] + .01) : ch.t0 - .22;
  return (ch._win = [inS, clamp(ch.t0 - inS + .02, .06, .2), outS + .18, outS]);
}
const TXT_TIPS = [];
function drawWordIntent(c, ch, it, t, a) {
  const k = after(t, it.t - .05, it.key ? .2 : .14); if (k <= 0) return;
  c.save(); c.globalAlpha = a;
  if (it.key) {
    const pop = 1 + .12 * (1 - eout(after(t, it.t + .1, .3)));
    c.translate(it.x + it.wd / 2, it.y - it.asc / 2); c.scale(pop, pop); c.translate(-(it.x + it.wd / 2), -(it.y - it.asc / 2));
    const b = bubbleCan(it.disp, it.px, P.chalk, wordKeyCol(ch, it), 'LG');
    const vw = b.pad + b.tw * k + (k >= 1 ? b.pad : 0);
    const x0 = it.x + it.wd / 2 - b.w / 2, y0 = it.y - it.asc / 2 - b.h / 2 + it.px * .02;
    c.drawImage(b.can, 0, 0, vw, b.h, x0, y0, vw, b.h);
    if (k < 1) TXT_TIPS.push({ x: x0 + vw, y: it.y - it.asc * .5, w: it.px * .08, col: P.chalk });
  } else {
    c.font = `400 ${it.px}px GH`; c.textBaseline = 'alphabetic'; c.fillStyle = P.chalk;
    if (k < 1) { c.beginPath(); c.rect(it.x - 6, it.y - it.px, it.wd * k + 6, it.px * 1.5); c.clip(); TXT_TIPS.push({ x: it.x + it.wd * k, y: it.y - it.asc * .4, w: it.px * .05, col: P.chalk }); }
    c.fillText(it.disp, it.x, it.y); c.globalAlpha = a * .4; c.lineWidth = 2.2; c.strokeStyle = P.chalk; c.strokeText(it.disp, it.x, it.y);
  }
  c.restore();
}
function drawLyrics(c, t) {
  const x = txctx; x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, RW, RH); scrT(x);
  TXT_TIPS.length = 0; let any = false, smear = 0, y0 = 2000, y1 = 0;
  for (let i = 0; i < CHUNKS.length; i++) {
    const ch = CHUNKS[i], [inS, inD, outE, outS] = chunkWin(i);
    if (t < inS || t > outE) continue;
    const a = Math.min(after(t, inS, inD), 1 - after(t, outS, .18)); if (a <= 0) continue;
    const lay = layoutChunk(x, ch); any = true; smear = Math.max(smear, after(t, outS, .18));
    for (const it of lay) { drawWordIntent(x, ch, it, t, a); y0 = Math.min(y0, it.y - it.asc - 60); y1 = Math.max(y1, it.y + 40); }
  }
  if (!any) return;
  chalkPassOn(txctx, txtImg, txoctx, TXT_CAM, { y0, y1, soft: 6.5 });
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
  // mørk, våd halo bag teksten (læsbarhed oven på kridttegninger)
  c.globalAlpha = .62; c.filter = `blur(${18 * SCALE}px) brightness(0)`; c.drawImage(txtC, 0, 0); c.filter = 'none';
  c.globalAlpha = 1;
  if (smear > 0) { c.filter = `blur(${smear * 3 * SCALE}px)`; c.translate(0, smear * 10 * SCALE); }
  c.drawImage(txtOut, 0, 0); c.filter = 'none';
  c.restore();
  // kridtstøv ved spidsen, mens der skrives
  c.save(); scrT(c);
  for (const tp of TXT_TIPS) dustPuff(c, tp.x, tp.y, tp.w * 2.2, t, 1);
  c.restore();
}
// lille sky af kridtstøv (skærm- eller verdenskoordinater afhængigt af transform)
function dustPuff(c, x, y, r, t, a = 1, seed = 0) {
  c.save(); c.globalCompositeOperation = 'source-over';
  for (let i = 0; i < 14; i++) {
    const s = seed * 31 + i * 7.3 + Math.floor(t * FPS / 2) * 1.7, ang = rnd(s) * 6.28, d = rnd(s + 1) * r * 1.6;
    c.globalAlpha = a * (.25 + rnd(s + 2) * .45); c.fillStyle = '#f4f2ec';
    c.beginPath(); c.arc(x + Math.cos(ang) * d, y + Math.sin(ang) * d * .7, .8 + rnd(s + 3) * 2.2, 0, 7); c.fill();
  }
  c.restore();
}
