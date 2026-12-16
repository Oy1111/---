// ============ komposition: scener -> base -> maling -> lys -> lærred -> tekst ============
function sceneIndexAt(t) { let i = 0; for (let k = 0; k < SC.length; k++) if (t >= SC[k].t0) i = k; return i; }
function drawScene(i, c, t) {
  const s = SC[i]; c.setTransform(BK, 0, 0, BK, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  c.fillStyle = P.deep; c.fillRect(0, 0, W, H); c.save(); s.draw(c, t, t - s.t0); c.restore();
  c.setTransform(1, 0, 0, 1, 0, 0);
}
function composeBase(t) {
  const i = sceneIndexAt(t), s = SC[i], tr = s.trans || { type: 'cut' };
  const k = (t - s.t0) / (tr.d || .5);
  if (i === 0 || tr.type === 'cut' || k >= 1) { drawScene(i, bctx, t); return; }
  drawScene(i - 1, bctxB, t); drawScene(i, tctxA, t);
  const c = bctx; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  const cx = (tr.x ?? 540) * BK, cy = (tr.y ?? 960) * BK;
  if (tr.type === 'ripple') {
    const e = eio(k), R = e * 760;
    c.drawImage(baseB, 0, 0);
    c.save(); c.beginPath();
    for (let a = 0; a <= 64; a++) { const an = a / 64 * Math.PI * 2, rr2 = R * (1 + .05 * Math.sin(an * 7 + t * 9) * (1 - e)); a ? c.lineTo(cx + Math.cos(an) * rr2, cy + Math.sin(an) * rr2) : c.moveTo(cx + Math.cos(an) * rr2, cy + Math.sin(an) * rr2); }
    c.clip(); c.drawImage(tmpA, 0, 0); c.restore();
    c.save(); c.globalCompositeOperation = 'lighter';
    for (let r = 0; r < 4; r++) { const R2 = R * (1 - r * .16); if (R2 <= 2) continue; c.strokeStyle = `rgba(255,232,170,${(1 - e) * (.55 - r * .1)})`; c.lineWidth = 5 - r; c.beginPath(); c.ellipse(cx, cy, R2, R2, 0, 0, 7); c.stroke(); }
    c.restore();
  } else if (tr.type === 'flare') {
    if (k < .5) c.drawImage(baseB, 0, 0); else c.drawImage(tmpA, 0, 0);
    const f = Math.sin(clamp(k) * Math.PI); const g = c.createRadialGradient(cx, cy, 0, cx, cy, 40 + f * 520);
    g.addColorStop(0, `rgba(255,248,220,${f * .95})`); g.addColorStop(.35, `rgba(240,200,120,${f * .7})`); g.addColorStop(1, 'rgba(255,215,140,0)');
    c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(0, 0, BW, BH); c.globalCompositeOperation = 'source-over';
  } else if (tr.type === 'brush') {
    // et kæmpe penselstrøg maler den nye scene ind (diagonal S-bane)
    c.drawImage(baseB, 0, 0);
    const m = tctxA; m.save(); m.globalCompositeOperation = 'destination-in'; m.lineCap = 'round';
    const e = eio(k), N = 40, pts = [];
    for (let j = 0; j <= N * e; j++) { const u = j / N; pts.push([(-.2 + 1.4 * u) * BW + Math.sin(u * 9) * 30, (u * u * .2 + (tr.dir === 'up' ? 1 - u : u)) * BH + Math.sin(u * 5 + 1) * 40]); }
    m.beginPath(); pts.forEach((p, j) => j ? m.lineTo(p[0], p[1]) : m.moveTo(p[0], p[1]));
    m.lineWidth = 60 + e * 900; m.strokeStyle = '#000'; if (pts.length > 1) m.stroke(); m.restore();
    c.drawImage(tmpA, 0, 0);
  } else if (tr.type === 'smoke') {
    // røg-opløsning: fbm-tærskel
    const A = bctxB.getImageData(0, 0, BW, BH), B = tctxA.getImageData(0, 0, BW, BH), a = A.data, b = B.data;
    const e = eio(k);
    for (let y = 0, j = 0; y < BH; y++) for (let x = 0; x < BW; x++, j += 4) {
      const n = fbm(x * .018 + 7, y * .018 + t * .4) * .8 + (1 - Math.hypot(x - cx, y - cy) / 700) * .5;
      const m = clamp((e * 1.5 - (1 - n)) / .18);
      a[j] = a[j] + (b[j] - a[j]) * m; a[j + 1] = a[j + 1] + (b[j + 1] - a[j + 1]) * m; a[j + 2] = a[j + 2] + (b[j + 2] - a[j + 2]) * m;
    }
    c.putImageData(A, 0, 0);
  } else { c.drawImage(tmpA, 0, 0); }
}

let LAST_SEED = -1;
function renderAt(t) {
  const f = Math.round(t * FPS), i = sceneIndexAt(t), s = SC[i];
  composeBase(t);
  const seed = Math.floor(f / 3) * 13 + 1;
  const det = s.detail ? s.detail(t, t - s.t0) : [];
  paintPass(seed, { flow: s.flow, detail: det, big: s.big || 1 });
  bloom(paint, s.bloom ?? .5, s.bloomThr ?? .55);
  // skærm-rum overlays (regn, nedslag, støv) for scenen (+ forrige under overgang)
  pctx.setTransform(1, 0, 0, 1, 0, 0);
  if (s.over) { pctx.save(); s.over(pctx, t, t - s.t0); pctx.restore(); }
  // lærred + vignet
  pctx.save(); pctx.globalCompositeOperation = 'overlay'; pctx.globalAlpha = .28; pctx.drawImage(canvasTex, 0, 0);
  pctx.globalCompositeOperation = 'multiply'; pctx.globalAlpha = 1; pctx.drawImage(vign, 0, 0); pctx.restore();
  // endelig: kamera-ryk på slag
  ctx.setTransform(SCALE, 0, 0, SCALE, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  let sh = 0; for (const [ht, amp] of HITS) { const d = t - ht; if (d >= 0 && d < .35) sh += amp * (1 - d / .35); }
  const bob = sh * 14;
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(1 + sh * .02, 1 + sh * .02); ctx.translate(-W / 2 + Math.sin(t * 40) * bob * .3, -H / 2 + bob * Math.cos(t * 33) * .3);
  ctx.drawImage(paint, 0, 0); ctx.restore();
  // tekstzone: mørk røg øverst så guldet kan læses
  const tz = ctx.createLinearGradient(0, 80, 0, 820); tz.addColorStop(0, 'rgba(14,9,4,.0)'); tz.addColorStop(.25, 'rgba(14,9,4,.42)'); tz.addColorStop(.7, 'rgba(14,9,4,.3)'); tz.addColorStop(1, 'rgba(14,9,4,0)');
  ctx.fillStyle = tz; ctx.fillRect(0, 80, W, 740);
  if (typeof drawOutro === 'function') drawOutro(ctx, t);
  drawLyrics(ctx, t);
  // ind- og udtoning
  const fi = 1 - after(t, 0, .18), fo = after(t, TOTAL - .35, .35);
  if (fi + fo > 0) { ctx.fillStyle = `rgba(0,0,0,${Math.max(fi, fo)})`; ctx.fillRect(0, 0, W, H); }
}

(async () => {
  const fonts = [new FontFace('CG', 'url(fonts/cormorant-garamond-latin-600-normal.woff2)', { weight: '600' }),
    new FontFace('CGI', 'url(fonts/cormorant-garamond-latin-700-italic.woff2)', { weight: '700', style: 'italic' }),
    new FontFace('Anton', 'url(fonts/anton-latin-400-normal.woff2)')];
  for (const f of fonts) { await f.load(); document.fonts.add(f); }
  await Promise.all(Object.entries(ASSETS).map(([k, v]) => loadImg(k, v)));
  buildCanvasTex(); buildVignette();
  if (typeof prepScenes === 'function') prepScenes();
  window.TOTAL = TOTAL; window.ready = true;
})();
