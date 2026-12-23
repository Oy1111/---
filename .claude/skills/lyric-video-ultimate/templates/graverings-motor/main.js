// ============ komposition: scene -> tone -> gravering -> papir -> ornamenter -> tekst ============
function sceneIndexAt(t) { let i = 0; for (let k = 0; k < SC.length; k++) if (t >= SC[k].t0) i = k; return i; }
function renderScene(i, t, d) {
  const s = SC[i], lt = t - s.t0, cam = s.cam(t, lt);
  // 1) tone
  tctx.setTransform(1, 0, 0, 1, 0, 0); tctx.globalAlpha = 1; tctx.globalCompositeOperation = 'source-over'; tctx.filter = 'none';
  tctx.clearRect(0, 0, RW, RH); tctx.save(); camT(tctx, cam); s.tone(tctx, t, lt, cam); tctx.restore();
  // 2) gravering
  engravePass(cam, s.lines ? s.lines(t, lt, cam) : {});
  // 3) bord, gravering, papir, ornamenter
  d.setTransform(1, 0, 0, 1, 0, 0); d.globalAlpha = 1; d.globalCompositeOperation = 'source-over'; d.filter = 'none';
  d.save(); s.bg ? s.bg(d, t, cam, lt) : drawTable(d, t, cam); d.restore();
  d.setTransform(1, 0, 0, 1, 0, 0); d.drawImage(engC, 0, 0);
  paperOver(d, cam, (s.paperA ?? .85) * clamp(1.25 - cam.z * .25, .3, 1));
  if (s.over) { d.save(); camT(d, cam); s.over(d, t, lt, cam); d.restore(); }
  if (s.screen) { d.save(); scrT(d); s.screen(d, t, lt, cam); d.restore(); }
  const fb = s.focus ? s.focus(t, lt) : 0;
  if (fb > .2) { d.setTransform(1, 0, 0, 1, 0, 0); d.filter = `blur(${fb * SCALE}px)`; d.drawImage(d.canvas, 0, 0); d.filter = 'none'; }
  d.setTransform(1, 0, 0, 1, 0, 0);
  return cam;
}
const scC = mk(RW, RH), scctx = scC.getContext('2d');
function compose(t) { // returnerer det færdige scene-lærred
  const i = sceneIndexAt(t), s = SC[i], tr = s.trans || { type: 'cut' };
  const k = (t - s.t0) / (tr.d || .5);
  if (i === 0 || tr.type === 'cut' || k >= 1) { renderScene(i, t, sactx); return scA; }
  renderScene(i - 1, t, sbctx); renderScene(i, t, sactx);
  const c = sbctx; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  const cx = (tr.x ?? 540) * SCALE, cy = (tr.y ?? 960) * SCALE;
  if (tr.type === 'dive') {
    // ny plade åbner sig i en voksende guilloche-ring (fra et punkt i forrige scene)
    const e = eio(k), R = Math.pow(e, 1.6) * 1250 * SCALE;
    c.save(); c.beginPath(); c.arc(cx, cy, Math.max(R, .1), 0, 7); c.clip(); c.drawImage(scA, 0, 0); c.restore();
    const Rw = R / SCALE;
    if (Rw > 4) { c.save(); c.translate(cx, cy); c.scale(SCALE, SCALE); rosette(c, 0, 0, Rw + 26, { n: 10, m: 14, r0: Rw + 4, A: 6, lw: 1.3, col: P.ink, a: 1 - e * .5, rot: k * 2 }); c.restore(); }
    return scB;
  }
  if (tr.type === 'press') {
    // tryk-valse: en mørk cylinder ruller ned; over den står den nye plade
    const e = eio(k), Y = e * (RH + 220 * SCALE) - 110 * SCALE;
    c.save(); c.beginPath(); c.rect(0, 0, RW, Math.max(0, Y)); c.clip(); c.drawImage(scA, 0, 0); c.restore();
    const rh = 120 * SCALE, g = c.createLinearGradient(0, Y - rh / 2, 0, Y + rh / 2);
    g.addColorStop(0, '#0c1612'); g.addColorStop(.3, '#3e5a4c'); g.addColorStop(.45, '#a9bfb2'); g.addColorStop(.55, '#3e5a4c'); g.addColorStop(1, '#060b09');
    c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(0, Y + rh / 2, RW, 22 * SCALE);
    c.fillStyle = g; c.fillRect(0, Y - rh / 2, RW, rh);
    return scB;
  }
  if (tr.type === 'flip') {
    // sedlen vendes om sin lodrette akse: forrige klemmes sammen, ny folder sig ud
    const e = eio(k), sx = Math.cos(e * Math.PI), src = sx >= 0 ? scB : scA, ax = Math.max(Math.abs(sx), .002);
    const o = scctx; o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over';
    o.save(); drawTable(o, t, { x: 540, y: 960, z: 1 }); o.restore(); o.setTransform(1, 0, 0, 1, 0, 0);
    o.save(); o.translate(RW / 2, RH / 2); o.transform(ax, (1 - ax) * .1 * (tr.dir || 1), 0, 1 - (1 - ax) * .06, 0, 0);
    o.shadowColor = 'rgba(0,0,0,.5)'; o.shadowBlur = 40 * SCALE; o.drawImage(src, -RW / 2, -RH / 2); o.shadowColor = 'transparent';
    o.globalCompositeOperation = 'lighter'; o.fillStyle = `rgba(255,246,215,${(1 - ax) * .3})`; o.fillRect(-RW / 2, -RH / 2, RW, RH);
    o.restore();
    return scC;
  }
  if (tr.type === 'fade') { c.globalAlpha = eio(k); c.drawImage(scA, 0, 0); c.globalAlpha = 1; return scB; }
  return scA;
}

// ---------- NOTE + VANDMÆRKE (som brugerens referencer) ----------
// NOTE: SORT afrundet label med hvid fed TikTok Sans, KUN i starten – toner ind og ud (på sangens sprog).
// VANDMÆRKE: brugerens navn, svagt og gennemsigtigt, centreret lige under noten – på HELE videoen.
//   NYT: farven følger baggrunden (lys papir -> mørk blæk, mørk baggrund -> hvid), så det altid kan ses men aldrig larmer.
const NOTE = { text: 'POV: you started with a dollar and turned it to eight',  // skriv en ny note pr. sang (sangens sprog)
  t0: .2, t1: 4.1, fadeIn: .4, fadeOut: .5, y: 1240, maxW: 820, px: 44 };
const WATERMARK = { text: 'MUSICFRAMES', y: 1310, px: 36, a: .32 };
function drawNote(c, t) {
  if (!NOTE.text || t < NOTE.t0 || t >= NOTE.t1) return;
  const a = eio(Math.min(after(t, NOTE.t0, NOTE.fadeIn), 1 - after(t, NOTE.t1 - NOTE.fadeOut, NOTE.fadeOut)));
  c.save(); scrT(c); c.font = `700 ${NOTE.px}px TTS`; c.textAlign = 'center'; c.textBaseline = 'middle';
  const words = NOTE.text.split(' '), lines = []; let cur = '';
  for (const w of words) { const tr = cur ? cur + ' ' + w : w; if (c.measureText(tr).width > NOTE.maxW && cur) { lines.push(cur); cur = w; } else cur = tr; }
  if (cur) lines.push(cur);
  const lh = NOTE.px * 1.22, padX = 26, padY = 14, w = Math.max(...lines.map(l => c.measureText(l).width)) + padX * 2, h = lines.length * lh + padY * 2;
  c.globalAlpha = a; c.fillStyle = 'rgba(0,0,0,.88)'; rrect(c, W / 2 - w / 2, NOTE.y - h / 2, w, h, 20); c.fill();
  c.fillStyle = '#ffffff'; lines.forEach((l, i) => c.fillText(l, W / 2, NOTE.y - h / 2 + padY + lh * (i + .5) + 2));
  c.restore();
}
let WM_L = .8;
function measureWM(c) { // gennemsnitlig lyshed bag vandmærket
  const x = Math.round((W / 2 - 180) * SCALE), y = Math.round((WATERMARK.y - 20) * SCALE), w = Math.round(360 * SCALE), h = Math.round(40 * SCALE);
  const d = c.getImageData(x, y, w, h).data; let s = 0, n = 0;
  for (let i = 0; i < d.length; i += 16) { s += d[i] * .3 + d[i + 1] * .59 + d[i + 2] * .11; n++; }
  WM_L = s / n / 255;
}
function drawWatermark(c) {
  if (!WATERMARK.text) return;
  const k = clamp((WM_L - .38) / .25); // 0 = mørk baggrund (hvid tekst), 1 = lys (mørk blæk)
  c.save(); scrT(c); c.font = `700 ${WATERMARK.px}px TTS`; c.textAlign = 'center'; c.textBaseline = 'middle';
  if ('letterSpacing' in c) c.letterSpacing = '4px';
  if (k < 1) { c.globalAlpha = 1 - k; c.shadowColor = 'rgba(0,0,0,.25)'; c.shadowBlur = 6 * SCALE; c.fillStyle = `rgba(255,255,255,${WATERMARK.a})`; c.fillText(WATERMARK.text, W / 2 + 2, WATERMARK.y); }
  if (k > 0) { c.globalAlpha = k; c.shadowColor = 'rgba(255,255,245,.45)'; c.shadowBlur = 4 * SCALE; c.fillStyle = `rgba(15,31,25,${WATERMARK.a * .9})`; c.fillText(WATERMARK.text, W / 2 + 2, WATERMARK.y); }
  c.restore();
}

function renderAt(t) {
  const out = compose(t);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  // slag-puls: et lille presse-stød på stærke ord
  let sh = 0; for (const [ht, amp] of HITS) { const d = t - ht; if (d >= 0 && d < .3) sh += amp * (1 - d / .3); }
  ctx.fillStyle = '#060b08'; ctx.fillRect(0, 0, RW, RH);
  ctx.save(); ctx.translate(RW / 2, RH / 2); ctx.scale(1 + sh * .018, 1 + sh * .018); ctx.translate(-RW / 2, -RH / 2 + sh * 6 * SCALE);
  ctx.drawImage(out, 0, 0); ctx.restore();
  // lampe-vignet
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .55; ctx.drawImage(vign, 0, 0, RW, RH); ctx.restore();
  measureWM(ctx);
  if (typeof drawOutro === 'function') drawOutro(ctx, t);
  drawLyrics(ctx, t);
  drawNote(ctx, t);
  drawWatermark(ctx);
  // LOOP: ingen ind-/udtoning – sidste frame er åbningsbilledet
}

(async () => {
  const fonts = [new FontFace('Cinzel', 'url(fonts/cinzel-latin-600-normal.woff2)', { weight: '600' }),
    new FontFace('Cinzel', 'url(fonts/cinzel-latin-700-normal.woff2)', { weight: '700' }),
    new FontFace('Cinzel', 'url(fonts/cinzel-latin-900-normal.woff2)', { weight: '900' }),
    new FontFace('CinzelD', 'url(fonts/cinzel-decorative-latin-900-normal.woff2)', { weight: '900' }),
    new FontFace('Pinyon', 'url(fonts/pinyon-script-latin-400-normal.woff2)', { weight: '400' }),
    new FontFace('TTS', 'url(fonts/tiktok-sans-latin-700-normal.woff2)', { weight: '700' })];
  for (const f of fonts) { await f.load(); document.fonts.add(f); }
  await Promise.all(Object.entries(ASSETS).map(([k, v]) => loadImg(k, v)));
  buildPaper(); buildVignette();
  if (typeof prepScenes === 'function') prepScenes();
  window.TOTAL = TOTAL; window.ready = true;
})();
