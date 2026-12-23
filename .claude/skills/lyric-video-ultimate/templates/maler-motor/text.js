// ============ Typografi: coverets "The *Boy* Who *Played* the *Harp*" ============
// små ord: rank Cormorant roman i lys guld · nøgleord: stor Cormorant italic i bladguld,
// males frem med en pensel (blød kant, venstre->højre), glorie-lys bag og gnister.
const F_SMALL = '600 58px CG', F_KEY = 'italic 700 150px CGI';
function fontPx(f, px) { return f.replace(/\d+px/, px + 'px'); }

const TEXT_OPT = {}; // pr. linje: {ks, y, maxW}
function layoutChunk(c, ch) {
  if (ch._lay) return ch._lay;
  Object.assign(ch, TEXT_OPT[ch.li] || {});
  const maxW = ch.maxW || 960, ks = ch.ks || 1;
  const items = ch.words.map(w => {
    const f = w.key ? fontPx(F_KEY, Math.round(150 * ks * (w.ks || 1))) : fontPx(F_SMALL, Math.round(58 * ks));
    c.font = f; const wd = c.measureText(w.w).width;
    return { ...w, f, wd, asc: w.key ? 118 * ks * (w.ks || 1) : 44 * ks };
  });
  const sp = 22 * ks, rows = []; let row = [], rw = 0;
  for (const it of items) {
    if (row.length && (rw + sp + it.wd > maxW || it.br)) { rows.push(row); row = []; rw = 0; }
    rw += (row.length ? sp : 0) + it.wd; row.push(it);
  }
  if (row.length) rows.push(row);
  let y = ch.y || 330; const out = [];
  for (const r of rows) {
    const asc = Math.max(...r.map(i => i.asc)); const tw = r.reduce((s, i) => s + i.wd, 0) + sp * (r.length - 1);
    let x = (ch.x || W / 2) - tw / 2; y += asc;
    for (const it of r) { out.push({ ...it, x, y }); x += it.wd + sp; }
    y += 30 * ks;
  }
  ch._lay = out; return out;
}

const sparkTex = mk(64, 64);
(() => { const c = sparkTex.getContext('2d'); const g = c.createRadialGradient(32, 32, 0, 32, 32, 32);
  g.addColorStop(0, 'rgba(255,250,225,1)'); g.addColorStop(.25, 'rgba(255,225,150,.55)'); g.addColorStop(1, 'rgba(255,200,100,0)');
  c.fillStyle = g; c.fillRect(0, 0, 64, 64); })();

const wordCan = mk(1100, 330), wctx = wordCan.getContext('2d');
function drawKey(c, it, t, alphaAll) {
  const k = after(t, it.t - .04, .42); // pensel-afsløring
  const ghost = .2;
  c.save(); c.font = it.f; c.textBaseline = 'alphabetic';
  const x = it.x, y = it.y, w = it.wd;
  // spøgelse (ikke sunget endnu)
  if (k < 1) { c.globalAlpha = ghost * alphaAll; c.fillStyle = '#e9d9a6'; c.fillText(it.w, x, y); }
  if (k > 0) {
    // glorie bag ordet
    const gl = (.55 + .45 * pulse(t, it.t, .9)) * alphaAll * ease(k);
    c.globalCompositeOperation = 'lighter'; c.globalAlpha = gl * .55;
    c.drawImage(sparkTex, x - 60, y - it.asc * 1.25, w + 120, it.asc * 1.75);
    c.globalCompositeOperation = 'source-over';
    // ord tegnes i offscreen, maskeres af penslen
    wctx.setTransform(1, 0, 0, 1, 0, 0); wctx.clearRect(0, 0, 1100, 330); wctx.font = it.f; wctx.textBaseline = 'alphabetic';
    const oy = 250, ox = 30;
    const g = wctx.createLinearGradient(0, oy - it.asc, 0, oy + 20);
    g.addColorStop(0, '#fffbe6'); g.addColorStop(.42, '#f6dc8e'); g.addColorStop(.75, '#d8a94e'); g.addColorStop(1, '#a87a30');
    wctx.shadowColor = 'rgba(30,18,4,.65)'; wctx.shadowBlur = 18; wctx.shadowOffsetY = 6;
    wctx.fillStyle = g; wctx.fillText(it.w, ox, oy); wctx.shadowColor = 'transparent';
    // bladguld-glimt der glider hen over
    const sh = ((t - it.t) * .7) % 2.4; const sx = ox + (sh - .3) * w;
    const gg = wctx.createLinearGradient(sx - 90, 0, sx + 90, 0);
    gg.addColorStop(0, 'rgba(255,255,255,0)'); gg.addColorStop(.5, 'rgba(255,255,240,.75)'); gg.addColorStop(1, 'rgba(255,255,255,0)');
    wctx.globalCompositeOperation = 'source-atop'; wctx.fillStyle = gg; wctx.fillRect(0, 0, 1100, 330);
    // penslens maske: venstre->højre med ujævn, børstet kant
    wctx.globalCompositeOperation = 'destination-in';
    const edge = ox + (w + 80) * eout(k) - 40;
    wctx.beginPath(); wctx.moveTo(0, 0);
    for (let yy = 0; yy <= 330; yy += 10) wctx.lineTo(edge + (rnd(yy * .37 + it.t * 9) - .5) * 70 * (1 - k * .8), yy);
    wctx.lineTo(0, 330); wctx.closePath(); wctx.fillStyle = '#000'; wctx.fill();
    wctx.globalCompositeOperation = 'source-over';
    const pop = 1 + .08 * pulse(t, it.t, .35);
    c.globalAlpha = alphaAll;
    c.translate(x + w / 2, y - it.asc / 3); c.scale(pop, pop); c.translate(-(x + w / 2), -(y - it.asc / 3));
    c.drawImage(wordCan, x - ox, y - oy);
    // gnister ved penslens spids
    if (k < 1) {
      c.globalCompositeOperation = 'lighter';
      for (let i = 0; i < 7; i++) { const sx2 = x + w * eout(k) + rr(i * 3.1 + it.t, -20, 30), sy2 = y - rr(i * 7.7 + it.t, 0, it.asc); const s = rr(i * 1.9, 14, 40);
        c.globalAlpha = alphaAll * (1 - k) * .9; c.drawImage(sparkTex, sx2 - s / 2, sy2 - s / 2, s, s); }
    }
  }
  c.restore();
}
function drawSmall(c, it, t, alphaAll) {
  const k = after(t, it.t - .03, .16);
  c.save(); c.font = it.f; c.textBaseline = 'alphabetic';
  c.globalAlpha = alphaAll * (.2 + .8 * k);
  c.shadowColor = 'rgba(20,12,3,.75)'; c.shadowBlur = 14; c.shadowOffsetY = 4;
  c.fillStyle = k > 0 ? '#f3e6bd' : '#e5d5a4';
  c.fillText(it.w, it.x, it.y - 10 * (1 - eout(k)) * (k > 0 ? 1 : 0));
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
function drawLyrics(c, t) {
  for (let i = 0; i < CHUNKS.length; i++) {
    const ch = CHUNKS[i], [inS, inD, outE, outS] = chunkWin(i);
    if (t < inS || t > outE) continue;
    const a = Math.min(after(t, inS, inD), 1 - after(t, outS, .16));
    if (a <= 0) continue;
    for (const it of layoutChunk(c, ch)) (it.key ? drawKey : drawSmall)(c, it, t, a);
  }
}
