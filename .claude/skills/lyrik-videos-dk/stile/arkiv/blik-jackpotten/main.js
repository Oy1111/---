// ============ komposition ============
const PH = 1280, NP = 12, PERIOD = PH * NP;     // hjulet: 12 paneler à 1280 (= 30 tekstur-fliser) -> periodisk
const REEL_OFF = 300;                            // hjul-lærrederne forskydes op, så tromle-warpet kan læse over/under ruden
const SPIN_D = .5;
// spin k lander lige før første ord i par k (linje 2k-1), dog senest på takten
const SPIN_END = [];
// spinnet ligger i pausen mellem parrets sidste nøgleord og næste pars første nøgleord (aldrig oven i et nøgleord, når der er plads)
const SPIN_S = [];
const firstKey = li => (LINES[li].find(w => w.key) || LINES[li][0]).t;
const lastKey = li => { let t = LINES[li][0].t; for (const w of LINES[li]) if (w.key) t = w.t; return t; };
function buildSpins() { SPIN_END.length = 0; SPIN_S.length = 0; for (let k = 1; k <= 12; k++) { const e = (k < 12 ? firstKey(2 * k - 1) : firstKey(23)) - .14; const d = clamp(e - (lastKey(2 * k - 2) + .3), .32, SPIN_D); SPIN_END.push(e); SPIN_S.push(e - d); } }
// til scripts/overgang_check.mjs: alle overgange som [start, slut]
const TRANSITIONS = () => SPIN_S.map((s, i) => [s, SPIN_END[i]]);
function reelPos(t) {
  let pos = 0;
  for (let k = 0; k < SPIN_END.length; k++) { const e = SPIN_END[k], s = SPIN_S[k]; if (t >= e) pos = (k + 1) * PH; else if (t > s) { pos = (k + backOut((t - s) / (e - s), 1.2)) * PH; break; } else break; }
  return pos;
}
function renderReel(t) {
  const pos = reelPos(t), v = Math.abs(pos - reelPos(t - 1 / FPS));
  clearLayers(); SPACE.oy = -REEL_OFF; SPACE.ty = pos;
  const n0 = Math.floor(pos / PH) - 1;
  for (let n = n0; n <= n0 + 3; n++) {
    const cy = WIN.yc + n * PH - pos; if (Math.abs(cy - WIN.yc) > PH + 200) continue;
    const idx = pmod(n, NP), cyc = Math.floor(n / NP), tt = t - cyc * TOTAL;
    const L = { x: WIN.xc, y: cy };
    panelBack(L, idx, tt);
    PANELS[idx](L, tt);
  }
  readLayers();
  tinPass(WIN.x0, WIN.y0, WIN.x1, WIN.y1, { yc: WIN.yc, R: 1150, oy: -REEL_OFF, blur: v * .85 });
  SPACE.oy = 0; SPACE.ty = 0;
}
function renderCabinet(t) {
  clearLayers();
  drawCabinet(t);
  if (typeof outroActive === 'function' && outroActive(t)) for (const [x, q] of [[colx, 1], [matx, 1], [hx, 2]]) { x.save(); x.setTransform(SCALE / q, 0, 0, SCALE / q, 0, 0); x.clearRect(WIN.x0, WIN.y0, WIN.w, WIN.h); x.restore(); }
  drawLyrics(t);
  if (typeof drawOutro === 'function') drawOutro(t);
  readLayers();
  tinPassMasked(t);
}
// kabinet-pass: alt uden for ruden + det i ruden, der ligger foran glasset (outro-plade)
function tinPassMasked(t) {
  tinPass(0, 0, W, WIN.y0); tinPass(0, WIN.y1, W, H); tinPass(0, WIN.y0, WIN.x0, WIN.y1); tinPass(WIN.x1, WIN.y0, W, WIN.y1);
  if (typeof outroActive === 'function' && outroActive(t)) tinPass(WIN.x0, WIN.y0, WIN.x1, WIN.y1, null, true);
}
// glas foran hjulet: blød refleks + indre skygge fra rammen
function glass(c, t) {
  c.save(); c.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  c.beginPath(); c.rect(WIN.x0, WIN.y0, WIN.w, WIN.h); c.clip();
  const g = c.createLinearGradient(WIN.x0, WIN.y0, WIN.x0 + 500, WIN.y0 + 900); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.42, 'rgba(255,255,255,0)'); g.addColorStop(.47, 'rgba(255,255,255,.10)'); g.addColorStop(.55, 'rgba(255,255,255,.03)'); g.addColorStop(.6, 'rgba(255,255,255,0)');
  c.fillStyle = g; c.fillRect(WIN.x0, WIN.y0, WIN.w, WIN.h);
  glassDecals(c, t);
  for (const [y, h, d] of [[WIN.y0, 70, 1], [WIN.y1 - 70, 70, -1]]) { const gg = c.createLinearGradient(0, d > 0 ? y : y + h, 0, d > 0 ? y + h : y); gg.addColorStop(0, 'rgba(10,4,8,.55)'); gg.addColorStop(1, 'rgba(10,4,8,0)'); c.fillStyle = gg; c.fillRect(WIN.x0, y, WIN.w, h); }
  c.restore();
}
// mærker PÅ glasset (overlever hjulets spin): LIKE-hjerte-sticker og et læbestift-kys
function heart2(c, x, y, s) { c.beginPath(); c.moveTo(x, y + s * .9); c.bezierCurveTo(x - s * 1.25, y + s * .05, x - s * .85, y - s * .95, x, y - s * .38); c.bezierCurveTo(x + s * .85, y - s * .95, x + s * 1.25, y + s * .05, x, y + s * .9); c.closePath(); }
function glassDecals(c, t) {
  const tL = at(0, 'like'), tLi = at(2, 'lips');
  const a1 = spring(after(t, tL - .05, 1.0)), peel = eio(after(t, 4.6, .45));
  if (a1 > 0 && peel < 1) { c.save(); c.translate(770, 1470); c.rotate(.18 + peel * .9); c.scale(a1 * (1 - peel), a1 * (1 - peel));
    c.shadowColor = 'rgba(40,10,10,.45)'; c.shadowBlur = 14 * SCALE; c.shadowOffsetY = 6 * SCALE;
    heart2(c, 0, 0, 118); c.fillStyle = '#fbf6ea'; c.fill(); c.shadowColor = 'transparent';
    heart2(c, 0, 4, 100); const g = c.createLinearGradient(-90, -90, 90, 100); g.addColorStop(0, '#f2454c'); g.addColorStop(1, '#a8141c'); c.fillStyle = g; c.fill();
    c.fillStyle = 'rgba(255,255,255,.55)'; c.beginPath(); c.ellipse(-46, -38, 26, 12, -.6, 0, TAU); c.fill();
    c.font = '400 52px ALFA'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#fbf6ea'; c.fillText('LIKE', 0, 12); c.restore(); }
  const k = after(t, tLi - .04, .12), fade = after(t, 9.3, .7);
  if (k > 0 && fade < 1) { c.save(); c.translate(760, 1560); c.rotate(-.22); const s = 1.35 - .35 * eout(k); c.scale(s, s); c.globalAlpha = clamp(k * 3) * (1 - fade) * .92;
    const lip = (top) => { c.beginPath(); if (top) { c.moveTo(-95, 4); c.bezierCurveTo(-70, -40, -30, -52, 0, -22); c.bezierCurveTo(30, -52, 70, -40, 95, 4); c.quadraticCurveTo(0, -6, -95, 4); } else { c.moveTo(-95, 10); c.quadraticCurveTo(0, 4, 95, 10); c.bezierCurveTo(70, 62, -70, 62, -95, 10); } c.closePath(); };
    for (const top of [true, false]) { lip(top); const g = c.createLinearGradient(0, -50, 0, 60); g.addColorStop(0, '#d6143a'); g.addColorStop(1, '#9e0a26'); c.fillStyle = g; c.fill();
      c.save(); lip(top); c.clip(); c.strokeStyle = 'rgba(255,220,225,.35)'; c.lineWidth = 2; for (let x = -90; x <= 90; x += 9) { c.beginPath(); c.moveTo(x, top ? -50 : 8); c.lineTo(x + (x * .06), top ? 4 : 60); c.stroke(); } c.restore(); }
    c.fillStyle = 'rgba(255,255,255,.4)'; c.beginPath(); c.ellipse(-30, 32, 22, 6, -.1, 0, TAU); c.fill(); c.restore(); }
}
const bl1 = mk(Math.ceil(RW / 4), Math.ceil(RH / 4)), bl1x = bl1.getContext('2d'), bl2 = mk(Math.ceil(RW / 10), Math.ceil(RH / 10)), bl2x = bl2.getContext('2d');
function bloom(dst, a1 = .35, a2 = .45) {
  for (const [c, x] of [[bl1, bl1x], [bl2, bl2x]]) { x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = 'copy'; x.filter = 'brightness(1.0) contrast(3.4) brightness(.5)'; x.drawImage(oC, 0, 0, c.width, c.height); x.filter = 'none'; }
  dst.save(); dst.setTransform(1, 0, 0, 1, 0, 0); dst.globalCompositeOperation = 'screen';
  dst.globalAlpha = a1; dst.filter = `blur(${4 * SCALE}px)`; dst.drawImage(bl1, 0, 0, RW, RH);
  dst.globalAlpha = a2; dst.filter = `blur(${12 * SCALE}px)`; dst.drawImage(bl2, 0, 0, RW, RH);
  dst.restore();
}
// ---------- NOTE + VANDMÆRKE ----------
const NOTE = { text: 'POV: this hook lives in your head', t0: .2, t1: 4.1, fadeIn: .4, fadeOut: .5, y: 1240, maxW: 820, px: 44 };
const WATERMARK = { text: 'MUSICFRAMES', y: 1310, px: 36, a: .32 };
const scrT = c => c.setTransform(SCALE, 0, 0, SCALE, 0, 0);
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
  renderReel(t);
  renderCabinet(t);
  octx.putImageData(oImg, 0, 0);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.drawImage(oC, 0, 0);
  glass(ctx, t);
  bloom(ctx);
  measureWM(ctx);
  drawNote(ctx, t);
  drawWatermark(ctx);
}
(async () => {
  const fonts = [['RYE', 'fonts/rye-latin-400-normal.woff2', '400'], ['ALFA', 'fonts/alfa-slab-one-latin-400-normal.woff2', '400'], ['LOB', 'fonts/lobster-latin-400-normal.woff2', '400'], ['TTS', 'fonts/tiktok-sans-latin-700-normal.woff2', '700']];
  for (const [n, u, w] of fonts) { const f = new FontFace(n, `url(${u})`, { weight: w }); await f.load(); document.fonts.add(f); }
  await Promise.all([loadImg('ndHT', 'refs/nd_halftone.png'), loadImg('ndTone', 'refs/nd_tone.png'), loadImg('ndMask', 'refs/nd_mask.png')]);
  buildTiles(); buildSpins(); prepToys();
  window.TOTAL = TOTAL; window.renderAt = renderAt; window.ready = true;
})();
