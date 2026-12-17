// ============ komposition ============
// asfalt -> detaljer -> KRIDT (pass) -> pytter -> ting på jorden -> lys (multiply) -> vådt skær + glimt
// -> ting over jorden (stolper, regn, kridtstøv, flyvende avis) -> vignet -> outro -> tekst -> note -> vandmærke
function near(cam, x, y, R) { const [sx, sy] = w2s(cam, x, y); const m = R * cam.z; return sx > -m && sx < W + m && sy > -m && sy < H + m; }
function stationsVis(cam) { return ST.filter(s => near(cam, s.x, s.y, s.R || 1400)); }
function stT(c, cam, st) { camT(c, cam); c.translate(st.x, st.y); c.rotate(st.ang); }
function hitShake(t) { let sh = 0; for (const [ht, amp] of HITS) { const d = t - ht; if (d >= 0 && d < .35) sh += amp * (1 - d / .35) * (1 - d / .35); } return sh; }

function renderWorld(t, cam) {
  const g = gctx; g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.filter = 'none';
  g.fillStyle = P.asph; g.fillRect(0, 0, RW, RH);
  drawAsphalt(g, cam);
  drawGroundDetails(g, cam, t);
  const vis = stationsVis(cam);
  // kridt
  cctx.setTransform(1, 0, 0, 1, 0, 0); cctx.globalAlpha = 1; cctx.globalCompositeOperation = 'source-over'; cctx.filter = 'none'; cctx.clearRect(0, 0, RW, RH);
  TIPS.length = 0;
  for (const s of vis) if (s.chalk) { cctx.save(); stT(cctx, cam, s); if (s.s > 0 && typeof doodles === 'function') doodles(cctx, Math.round(s.s / 7), s.r > -400 ? 'R' : 'L'); s.chalk(cctx, t, cam, s); cctx.restore(); }
  chalkPass(cam, { wet: .12 });
  g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(chalkOut, 0, 0);
  drawPuddles(g, cam, t);
  for (const s of vis) if (s.props) { g.save(); stT(g, cam, s); s.props(g, t, cam, s); g.restore(); }
  // kridtstykker ved spidserne (en usynlig hånd tegner)
  for (const tp of TIPS) chalkTip(g, tp, t, cam);
  // lys
  lightBegin(); lampLights(cam, t);
  for (const s of vis) if (s.light) s.light(cam, t, s);
  if (typeof globalLight === 'function') globalLight(cam, t);
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'multiply'; g.drawImage(lightC, 0, 0, RW, RH); g.restore();
  // vådt skær
  specBegin(); lampSpec(cam, t); for (const s of vis) if (s.spec) s.spec(cam, t, s);
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'lighter'; g.drawImage(specC, 0, 0, RW, RH); g.restore();
  glints(g, cam, t, LAMPS.filter(L => near(cam, L.x, L.y, 1300)).map(L => [L.x, L.y, 820, .75]));
  // over jorden
  drawPoles(g, cam, t);
  for (const s of vis) if (s.above) { g.save(); s.above(g, t, cam, s); g.restore(); }
  if (typeof globalAbove === 'function') globalAbove(g, cam, t);
  drawRain(g, cam, t, 1);
}
// et lille stykke kridt ved spidsen af en streg, der tegnes lige nu + støv
function chalkTip(g, tp, t, cam) {
  const sc = SCALE * cam.z; g.save(); g.setTransform(sc, 0, 0, sc, tp.dx, tp.dy); g.rotate(-.7 + .2 * Math.sin(t * 20));
  g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 10; g.shadowOffsetX = 6; g.shadowOffsetY = 8;
  const L = 74, R = 15; g.fillStyle = tp.col; g.beginPath(); g.moveTo(0, -R * .7); g.lineTo(L, -R); g.lineTo(L + 6, 0); g.lineTo(L, R); g.lineTo(0, R * .7); g.closePath(); g.fill();
  g.shadowColor = 'transparent'; g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(0, 2, L, R * .7);
  g.restore();
  g.save(); g.setTransform(sc, 0, 0, sc, tp.dx, tp.dy); dustPuff(g, 0, 0, 26, t, .9, Math.round(tp.dx)); g.restore();
}

// ---------- NOTE + VANDMÆRKE (brugerens faste regler) ----------
const NOTE = { text: 'King Von told his whole childhood in one verse', t0: .2, t1: 4.1, fadeIn: .4, fadeOut: .5, y: 1240, maxW: 820, px: 44 };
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
  const cam0 = camAt(t), sh = hitShake(t);
  const cam = { ...cam0, z: cam0.z * (1 + sh * .02), x: cam0.x + sh * 5 * Math.sin(t * 90), y: cam0.y + sh * 4 * Math.cos(t * 77) };
  renderWorld(t, cam);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.drawImage(groundC, 0, 0);
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .6; ctx.drawImage(vign, 0, 0, RW, RH); ctx.restore();
  if (typeof globalScreen === 'function') globalScreen(ctx, t, cam);
  measureWM(ctx);
  if (typeof drawOutro === 'function') drawOutro(ctx, t);
  drawLyrics(ctx, t);
  drawNote(ctx, t);
  drawWatermark(ctx);
  window.CAM = cam;
}

(async () => {
  const fonts = [['LG', 'fonts/luckiest-guy-latin-400-normal.woff2'], ['GH', 'fonts/gochi-hand-latin-400-normal.woff2'], ['CB', 'fonts/caveat-brush-latin-400-normal.woff2'], ['TTS', 'fonts/tiktok-sans-latin-700-normal.woff2']];
  for (const [n, u] of fonts) { const f = new FontFace(n, `url(${u})`, n === 'TTS' ? { weight: '700' } : {}); await f.load(); document.fonts.add(f); }
  buildAsphalt(); buildPowder(); buildVignette(); buildRoute();
  if (typeof prepStations === 'function') prepStations();
  buildWorld();
  window.TOTAL = TOTAL; window.ready = true;
})();
