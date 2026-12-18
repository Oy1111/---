// ============ scener, stof-kast, kamera, render ============
const T = (li, w, n = 0) => at(li, w, n);
const firstKey = li => (LINES[li].find(w => w.key) || LINES[li][0]).t;
const lastKey = li => { let t = LINES[li][0].t; for (const w of LINES[li]) if (w.key) t = w.t; return t; };
// klip efter disse linjer (valgt hvor der er pause mellem sidste og næste nøgleord)
const CUTS = [0, 3, 4, 6, 7, 8, 10, 12, 13, 14, 16, 17, 20, 22];
const DIRS = [200, 70, -20, 250, 160, 20, 110, -70, 190, 45, 290, 135, 0, 225].map(d => d * Math.PI / 180);
const TOSS = [];
function buildTosses() { TOSS.length = 0; CUTS.forEach((li, k) => { const e = firstKey(li + 1) - .12; let s = Math.max(lastKey(li) + .22, e - .55); if (e - s < .32) s = e - .32; TOSS.push({ s, e, a: DIRS[k], from: k, to: (k + 1) % 14 }); }); }
const TRANSITIONS = () => TOSS.map(o => [o.s, o.e]);
function sceneAt(t) { let k = 0; for (const o of TOSS) if (t >= o.e) k++; return k % 14; }
function activeToss(t) { return TOSS.find(o => t >= o.s && t < o.e) || null; }
// kamera: stationer [t, u, v, s, a] med blød overgang + vind-drift
function camPath(st, t, ph = 0) {
  let i = 0; while (i < st.length - 1 && t > st[i + 1][0]) i++;
  const A = st[i], B = st[Math.min(i + 1, st.length - 1)], k = B === A ? 0 : eio((t - A[0]) / Math.max(.01, B[0] - A[0]));
  return { u: lerp(A[1], B[1], k) + 14 * per(t, 3, ph), v: lerp(A[2], B[2], k) + 12 * per(t, 2, ph + 1), s: lerp(A[3], B[3], k) * (1 + .012 * per(t, 5, ph)), a: lerp(A[4], B[4], k) + .012 * per(t, 2, ph + 2), ph };
}
function slideCam(cam, dx, dy) { const c = Math.cos(cam.a), n = Math.sin(cam.a); return { ...cam, u: cam.u - (c * dx + n * dy) / cam.s, v: cam.v - (-n * dx + c * dy) / cam.s }; }
let CAMC = null;
function bump(x, y, r, a) { const cm = CAMC, c = Math.cos(cm.a), n = Math.sin(cm.a), dx = x - cm.u, dy = y - cm.v; BUMPS.push({ x: W / 2 + cm.s * (c * dx - n * dy), y: H / 2 + cm.s * (n * dx + c * dy), r: r * cm.s, a: a * cm.s }); }
function renderAt(t) {
  BUMPS = [];
  const o = activeToss(t), A = o ? o.from : sceneAt(t);
  const camA = SCN[A].cam(t); CAMC = camA; setCloth(0, camA); SCN[A].draw(t, camA);
  let camB = null, toss = null;
  if (o) {
    const k = eio((t - o.s) / (o.e - o.s)), nx = Math.cos(o.a), ny = Math.sin(o.a), R = (Math.abs(nx) * W + Math.abs(ny) * H) / 2 + 180;
    toss = { nx, ny, pos: lerp(-R, R, k), wob: 46 * (1 - k * .5) };
    camB = slideCam(SCN[o.to].cam(t), nx * (1 - k) * 160, ny * (1 - k) * 160); CAMC = camB; setCloth(1, camB); SCN[o.to].draw(t, camB);
  }
  buildField(t, camA, camB, toss);
  clothPass(t, camA, camB, toss);
  octx.putImageData(oImg, 0, 0);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.drawImage(oC, 0, 0);
  topShade(ctx);
  drawLyrics(ctx, t);
  if (typeof drawOutro === 'function') drawOutro(ctx, t);
  measureWM(ctx);
  drawNote(ctx, t);
  drawWatermark(ctx);
}
// blød mørk zone bag teksten øverst (læsbarhed)
function topShade(c) { c.save(); c.setTransform(SCALE, 0, 0, SCALE, 0, 0); const g = c.createLinearGradient(0, 80, 0, 760); g.addColorStop(0, 'rgba(18,10,6,.0)'); g.addColorStop(.25, 'rgba(18,10,6,.30)'); g.addColorStop(.7, 'rgba(18,10,6,.22)'); g.addColorStop(1, 'rgba(18,10,6,0)'); c.fillStyle = g; c.fillRect(0, 80, W, 680); c.restore(); }
// ---------- NOTE + VANDMÆRKE ----------
const NOTE = { text: 'POV: she bad and you like this', t0: .2, t1: 4.1, fadeIn: .4, fadeOut: .5, y: 1240, maxW: 820, px: 44 };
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
(async () => {
  const fonts = [['SHR', 'fonts/shrikhand-latin-400-normal.woff2', '400'], ['LIL', 'fonts/lilita-one-latin-400-normal.woff2', '400'], ['CAV', 'fonts/caveat-latin-700-normal.woff2', '700'], ['TTS', 'fonts/tiktok-sans-latin-700-normal.woff2', '700']];
  for (const [n, u, w] of fonts) { const f = new FontFace(n, `url(${u})`, { weight: w }); await f.load(); document.fonts.add(f); }
  await Promise.all([loadImg('ndPost', 'refs/nd_post.png')]);
  buildTiles(); buildTosses(); prepText();
  window.TOTAL = TOTAL; window.renderAt = renderAt; window.ready = true;
})();
