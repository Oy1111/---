// ============ komposition ============
// lag (bord, ark, tekst-strimler) -> cyanotypi-pass -> bloom -> småord -> outro -> note -> vandmærke
function renderWorld(t, cam) {
  clearLayers(); lightBegin(t);
  drawStations(cam, t);
  if (typeof drawOutroSheet === 'function') drawOutroSheet(t);
  drawLyricStrips(t);
  cyanPass(cam);
}
const vign = mk(270, 480);
function buildVignette() {
  const c = vign.getContext('2d'), g = c.createRadialGradient(135, 250, 70, 135, 250, 330);
  g.addColorStop(0, '#fff'); g.addColorStop(.6, '#e6ddd2'); g.addColorStop(1, '#4a3b30'); c.fillStyle = g; c.fillRect(0, 0, 270, 480);
}
// støv i solstrålen (periodisk i TOTAL)
function dust(c, t) {
  c.save(); scrT(c); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 60; i++) {
    const sp = 1 + (i % 3), y = pmod(rnd(i) * H + t * H * sp / TOTAL * (i % 2 ? 1 : -1), H), x = rnd(i + 9) * W + 30 * per(t + rnd(i + 3) * TOTAL, 2 + (i % 4));
    const a = .1 + .22 * rnd(i + 5) * (.6 + .4 * per(t, 7 + (i % 5)));
    c.fillStyle = `rgba(255,236,200,${a})`; c.beginPath(); c.arc(x, y, .8 + 2 * rnd(i + 7), 0, TAU); c.fill();
  }
  c.restore();
}
// ---------- NOTE + VANDMÆRKE (brugerens faste regler) ----------
const NOTE = { text: "Send den til den, du ikk' ku' undvære", t0: .2, t1: 4.1, fadeIn: .4, fadeOut: .5, y: 1240, maxW: 820, px: 44 };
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
  const cam = camAt(t);
  renderWorld(t, cam);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.drawImage(oC, 0, 0);
  bloom(ctx);
  dust(ctx, t);
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .65; ctx.drawImage(vign, 0, 0, RW, RH); ctx.restore();
  measureWM(ctx);
  drawLyricsOver(ctx, t);
  if (typeof drawOutroOver === 'function') drawOutroOver(ctx, t);
  drawNote(ctx, t);
  drawWatermark(ctx);
  window.CAM = cam;
}

(async () => {
  const fonts = [['FR8', 'fonts/fraunces-latin-800-normal.woff2', '800'], ['FR9I', 'fonts/fraunces-latin-900-italic.woff2', '900', 'italic'], ['FR4I', 'fonts/fraunces-latin-400-italic.woff2', '400', 'italic'],
    ['IS', 'fonts/instrument-serif-latin-400-italic.woff2', '400', 'italic'], ['PM', 'fonts/permanent-marker-latin-400-normal.woff2', '400'], ['TTS', 'fonts/tiktok-sans-latin-700-normal.woff2', '700']];
  for (const [n, u, w, st] of fonts) { const f = new FontFace(n, `url(${u})`, { weight: w, style: st || 'normal' }); await f.load(); document.fonts.add(f); }
  await Promise.all([loadImg('hpFull', 'refs/hp_tone_full.png'), loadImg('hpCut', 'refs/hp_cut_tone.png')]);
  // skabelon: mangler kunstnerens tonebilleder (refs/), tegnes en neutral pladsholder-silhuet
  for (const [k, w, h] of [['hpFull', 790, 1000], ['hpCut', 1076, 1400]]) if (!IMG[k]) {
    const c = mk(w, h), x = c.getContext('2d'); if (k === 'hpFull') { x.fillStyle = '#9a9a9a'; x.fillRect(0, 0, w, h); }
    const g = x.createRadialGradient(w * .5, h * .32, 10, w * .5, h * .32, w * .3); g.addColorStop(0, '#e8e8e8'); g.addColorStop(1, '#707070');
    x.fillStyle = g; x.beginPath(); x.ellipse(w * .5, h * .32, w * .19, h * .17, 0, 0, TAU); x.fill(); x.beginPath(); x.ellipse(w * .5, h * .95, w * .42, h * .38, 0, 0, TAU); x.fill(); IMG[k] = c;
  }
  buildTiles(); buildVignette();
  prepScenes(); buildCam();
  window.TOTAL = TOTAL; window.ready = true;
})();
