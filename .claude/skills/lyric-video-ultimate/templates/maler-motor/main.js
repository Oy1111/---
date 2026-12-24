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

// ---------- NOTE + VANDMÆRKE (som brugerens referencer) ----------
// NOTE: SORT afrundet label med hvid fed TikTok Sans, centreret ved y≈0,645 H, KUN i starten – toner ind og ud (på sangens sprog).
// VANDMÆRKE: brugerens navn, svagt og gennemsigtigt, centreret lige under noten – på HELE videoen.
const NOTE = { text: 'POV: you went from friends to lovers', t0: .2, t1: 4.1, fadeIn: .4, fadeOut: .5, y: 1240, maxW: 820, px: 44 };
const WATERMARK = { text: 'MUSICFRAMES', y: 1310, px: 36, a: .32 };
function rrect(c, x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
function drawNote(c, t) {
  if (!NOTE.text || t < NOTE.t0 || t >= NOTE.t1) return;
  const a = eio(Math.min(after(t, NOTE.t0, NOTE.fadeIn), 1 - after(t, NOTE.t1 - NOTE.fadeOut, NOTE.fadeOut)));
  c.save(); c.font = `700 ${NOTE.px}px TTS`; c.textAlign = 'center'; c.textBaseline = 'middle';
  const words = NOTE.text.split(' '), lines = []; let cur = '';
  for (const w of words) { const tr = cur ? cur + ' ' + w : w; if (c.measureText(tr).width > NOTE.maxW && cur) { lines.push(cur); cur = w; } else cur = tr; }
  if (cur) lines.push(cur);
  const lh = NOTE.px * 1.22, padX = 26, padY = 14, w = Math.max(...lines.map(l => c.measureText(l).width)) + padX * 2, h = lines.length * lh + padY * 2;
  c.globalAlpha = a; c.fillStyle = 'rgba(0,0,0,.88)'; rrect(c, W / 2 - w / 2, NOTE.y - h / 2, w, h, 20); c.fill();
  c.fillStyle = '#ffffff'; lines.forEach((l, i) => c.fillText(l, W / 2, NOTE.y - h / 2 + padY + lh * (i + .5) + 2));
  c.restore();
}
let WM_L = .3;
function measureWM(c) { // lysheden bag vandmærket (lærredet har SCALE-størrelse)
  const S = c.canvas.width / W, x = Math.round((W / 2 - 180) * S), y = Math.round((WATERMARK.y - 20) * S), w = Math.round(360 * S), h = Math.round(40 * S);
  const d = c.getImageData(x, y, w, h).data; let s = 0, n = 0;
  for (let i = 0; i < d.length; i += 16) { s += d[i] * .3 + d[i + 1] * .59 + d[i + 2] * .11; n++; }
  WM_L = s / n / 255;
}
function drawWatermark(c) {
  if (!WATERMARK.text) return;
  const k = clamp((WM_L - .38) / .25); // farven følger baggrunden: 0 = mørk (hvid tekst), 1 = lys (mørk blæk)
  c.save(); c.font = `700 ${WATERMARK.px}px TTS`; c.textAlign = 'center'; c.textBaseline = 'middle';
  if ('letterSpacing' in c) c.letterSpacing = '4px';
  if (k < 1) { c.globalAlpha = 1 - k; c.shadowColor = 'rgba(0,0,0,.25)'; c.shadowBlur = 6; c.fillStyle = `rgba(255,255,255,${WATERMARK.a})`; c.fillText(WATERMARK.text, W / 2 + 2, WATERMARK.y); }
  if (k > 0) { c.globalAlpha = k; c.shadowColor = 'rgba(255,255,245,.45)'; c.shadowBlur = 4; c.fillStyle = `rgba(20,20,20,${WATERMARK.a * .9})`; c.fillText(WATERMARK.text, W / 2 + 2, WATERMARK.y); }
  c.restore();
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
  measureWM(ctx); // før tekst/outro/note, så kun baggrunden måles
  if (typeof drawOutro === 'function') drawOutro(ctx, t);
  drawLyrics(ctx, t);
  drawNote(ctx, t);
  drawWatermark(ctx);
  // LOOP: ingen ind-/udtoning – sidste frame glider direkte over i første (S14 ender i S0's åbningsbillede)
}

(async () => {
  const fonts = [new FontFace('CG', 'url(fonts/cormorant-garamond-latin-600-normal.woff2)', { weight: '600' }),
    new FontFace('CGI', 'url(fonts/cormorant-garamond-latin-700-italic.woff2)', { weight: '700', style: 'italic' }),
    new FontFace('Anton', 'url(fonts/anton-latin-400-normal.woff2)'),
    new FontFace('TTS', 'url(fonts/tiktok-sans-latin-700-normal.woff2)', { weight: '700' })];
  for (const f of fonts) { await f.load(); document.fonts.add(f); }
  await Promise.all(Object.entries(ASSETS).map(([k, v]) => loadImg(k, v)));
  buildCanvasTex(); buildVignette();
  if (typeof prepScenes === 'function') prepScenes();
  window.TOTAL = TOTAL; window.ready = true;
})();
