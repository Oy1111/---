// ============ komposition ============
// design/flag/grisaille/styring -> sten-maske -> tekst som glasbogstaver -> GLAS-PASS -> grisaille -> bloom -> støv -> outro -> note -> vandmærke
function clearLayers() {
  for (const c of [dctx, fctx, grctx]) { c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; c.filter = 'none'; c.clearRect(0, 0, RW, RH); }
  fctx.fillStyle = '#000'; fctx.fillRect(0, 0, RW, RH);
}
function renderWorld(t, cam) {
  clearLayers(); ctrlBegin(cam, t);
  for (let n = -1; n <= 1; n++) drawArchitecture(cam, n, t);
  drawPanels(cam, t);
  stoneMask(cam);
  if (typeof sceneCtrl === 'function') sceneCtrl(cam, t);
  drawLyricsGlass(t, cam);
  const anyText = glassPass(cam);
  grctx.setTransform(1, 0, 0, 1, 0, 0); grctx.globalCompositeOperation = 'destination-in'; grctx.drawImage(dC, 0, 0); grctx.globalCompositeOperation = 'source-over';
  octx.drawImage(gC, 0, 0);
  // bevægelses-uskarphed (halv frame lukker) – teksten lægges skarpt ovenpå igen
  const c0 = camAt(t - 1 / 120), c1 = camAt(t + 1 / 120), zz = cam.z * SCALE;
  smear(-(c1.x - c0.x) * zz, -(c1.y - c0.y) * zz);
  if (anyText) octx.drawImage(tC, 0, 0);
}
// støv i luften foran vinduet (skærm, periodisk i TOTAL)
function dust(c, t) {
  c.save(); scrT(c); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 70; i++) {
    const sp = 1 + (i % 3), y = pmod(rnd(i) * H + t * H * sp / TOTAL * (i % 2 ? 1 : -1), H), x = rnd(i + 9) * W + 30 * per(t + rnd(i + 3) * TOTAL, 2 + (i % 4));
    const a = .12 + .25 * rnd(i + 5) * (.6 + .4 * per(t, 7 + (i % 5)));
    c.fillStyle = `rgba(235,225,255,${a})`; c.beginPath(); c.arc(x, y, .8 + 2.2 * rnd(i + 7), 0, TAU); c.fill();
  }
  c.restore();
}
const vign = mk(270, 480);
function buildVignette() {
  const c = vign.getContext('2d'), g = c.createRadialGradient(135, 260, 60, 135, 260, 330);
  g.addColorStop(0, '#fff'); g.addColorStop(.6, '#d8d4e0'); g.addColorStop(1, '#3a3446'); c.fillStyle = g; c.fillRect(0, 0, 270, 480);
}
// ---------- NOTE + VANDMÆRKE (brugerens faste regler) ----------
const NOTE = { text: "POV: Pop Smoke flipped 50 Cent's \u201cMany Men\u201d", t0: .2, t1: 4.1, fadeIn: .4, fadeOut: .5, y: 1240, maxW: 820, px: 44 };
const WATERMARK = { text: 'MUSICFRAMES', y: 1310, px: 36, a: .32 };
function rrect(c, x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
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
let WM_L = .2;
function measureWM(c) {
  const x = Math.round((W / 2 - 180) * SCALE), y = Math.round((WATERMARK.y - 20) * SCALE), w = Math.round(360 * SCALE), h = Math.round(40 * SCALE);
  const d = c.getImageData(x, y, w, h).data; let s = 0, n = 0;
  for (let i = 0; i < d.length; i += 16) { s += d[i] * .3 + d[i + 1] * .59 + d[i + 2] * .11; n++; }
  WM_L = s / n / 255;
}
function drawWatermark(c) {
  const k = clamp((WM_L - .45) / .25);
  c.save(); scrT(c); c.font = `700 ${WATERMARK.px}px TTS`; c.textAlign = 'center'; c.textBaseline = 'middle';
  if ('letterSpacing' in c) c.letterSpacing = '4px';
  if (k < 1) { c.globalAlpha = 1 - k; c.shadowColor = 'rgba(0,0,0,.3)'; c.shadowBlur = 6 * SCALE; c.fillStyle = `rgba(255,255,255,${WATERMARK.a})`; c.fillText(WATERMARK.text, W / 2 + 2, WATERMARK.y); }
  if (k > 0) { c.globalAlpha = k; c.fillStyle = `rgba(10,12,18,${WATERMARK.a})`; c.fillText(WATERMARK.text, W / 2 + 2, WATERMARK.y); }
  c.restore();
}

function renderAt(t) {
  const cam = camAt(t); if (typeof camShake === 'function') camShake(cam, t);
  renderWorld(t, cam);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.drawImage(oC, 0, 0);
  bloom(ctx);
  dust(ctx, t);
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .7; ctx.drawImage(vign, 0, 0, RW, RH); ctx.restore();
  measureWM(ctx);
  if (typeof drawOutro === 'function') drawOutro(ctx, t);
  if (typeof drawLyricsOver === 'function') drawLyricsOver(ctx, t);
  drawNote(ctx, t);
  drawWatermark(ctx);
  window.CAM = cam;
}

(async () => {
  const fonts = [['GG', 'fonts/grenze-gotisch-latin-900-normal.woff2', '900'], ['GG8', 'fonts/grenze-gotisch-latin-800-normal.woff2', '800'], ['UF', 'fonts/unifrakturmaguntia-latin-400-normal.woff2', '400'], ['FE', 'fonts/im-fell-english-latin-400-italic.woff2', '400', 'italic'], ['TTS', 'fonts/tiktok-sans-latin-700-normal.woff2', '700'], ['UA', 'fonts/uncial-antiqua-latin-400-normal.woff2', '400']];
  for (const [n, u, w, st] of fonts) { const f = new FontFace(n, `url(${u})`, { weight: w, style: st || 'normal' }); await f.load(); document.fonts.add(f); }
  buildSeeds(); buildTiles(); buildVignette();
  if (typeof prepScenes === 'function') prepScenes();
  window.TOTAL = TOTAL; window.ready = true;
})();
