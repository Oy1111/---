// ============ verden: bordet, arkene, lyset, kameraet ============
const PERIOD = 16384;            // bordet gentager sig hver 16 træ-fliser (1024) -> alle teksturer wrapper
const SHOFF = [18, 24];          // skygge-forskydning i skærm-px (solen står oppe til venstre)

function clearLayers() {
  for (const c of [pctx, objctx]) { c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; c.filter = 'none'; c.clearRect(0, 0, RW, RH); }
  mctx.setTransform(1, 0, 0, 1, 0, 0); mctx.globalCompositeOperation = 'source-over'; mctx.globalAlpha = 1; mctx.filter = 'none'; mctx.fillStyle = '#000'; mctx.fillRect(0, 0, RW, RH);
  shctx.setTransform(1, 0, 0, 1, 0, 0); shctx.globalCompositeOperation = 'source-over'; shctx.globalAlpha = 1; shctx.filter = 'none'; shctx.fillStyle = '#fff'; shctx.fillRect(0, 0, HW, HH);
  xctx.setTransform(1, 0, 0, 1, 0, 0); xctx.globalCompositeOperation = 'source-over'; xctx.globalAlpha = 1; xctx.filter = 'none'; xctx.fillStyle = '#000'; xctx.fillRect(0, 0, QW, QH);
}

// ---------- lokale koordinater: L = {cam, x, y, a, s, scr} ----------
// scr = true: skærmrum (tekst-strimler). off = skygge-forskydning i skærm-px.
function localT(c, L, q = 1, off = null) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  if (off) c.translate(off[0] * SCALE / q, off[1] * SCALE / q);
  if (L.scr) c.transform(SCALE / q, 0, 0, SCALE / q, 0, 0);
  else { const m = q === 1 ? camM(L.cam) : camMq(L.cam, q); c.transform(m[0], m[1], m[2], m[3], m[4], m[5]); }
  c.translate(L.x, L.y); if (L.a) c.rotate(L.a); if (L.s && L.s !== 1) c.scale(L.s, L.s); if (L.fx) c.scale(-1, 1);
}
const sub = (L, x, y, a = 0, s = 1) => ({ ...L, x: L.x + (Math.cos(L.a || 0) * x - Math.sin(L.a || 0) * y) * (L.s || 1), y: L.y + (Math.sin(L.a || 0) * x + Math.cos(L.a || 0) * y) * (L.s || 1), a: (L.a || 0) + a, s: (L.s || 1) * s });

// ---------- stier ----------
const circ = (x, y, r) => c => { c.moveTo(x + r, y); c.arc(x, y, r, 0, TAU); };
const ell = (x, y, rx, ry, rot = 0) => c => { c.ellipse(x, y, rx, ry, rot, 0, TAU); };
const rect = (x, y, w, h) => c => { c.rect(x, y, w, h); };
function poly(pts) { return c => { c.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) c.lineTo(pts[i], pts[i + 1]); c.closePath(); }; }
function rrectP(x, y, w, h, r) { return c => { c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }; }
function heartP(x, y, s) { return c => { c.moveTo(x, y + s * .9); c.bezierCurveTo(x - s * 1.3, y + s * .1, x - s * .9, y - s * .9, x, y - s * .35); c.bezierCurveTo(x + s * .9, y - s * .9, x + s * 1.3, y + s * .1, x, y + s * .9); c.closePath(); }; }
function starP(x, y, R, r, n = 5, rot = -Math.PI / 2) { return c => { for (let i = 0; i < n * 2; i++) { const a = rot + i * Math.PI / n, q = i % 2 ? r : R; i ? c.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q) : c.moveTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } c.closePath(); }; }
// bølget/revet papirkant (deckle) og penselstrøgs-kant
function deckleP(w, h, seed, amp = 5, step = 14) {
  const pts = [];
  const side = (x0, y0, x1, y1, k) => { const n = Math.max(2, Math.round(Math.hypot(x1 - x0, y1 - y0) / step)); for (let i = 0; i < n; i++) { const u = i / n, nx = -(y1 - y0), ny = x1 - x0, l = Math.hypot(nx, ny), j = (rnd(seed + k * 97 + i) - .5) * 2 * amp + Math.sin(i * .7 + seed) * amp * .4; pts.push(lerp(x0, x1, u) + nx / l * j, lerp(y0, y1, u) + ny / l * j); } };
  side(-w / 2, -h / 2, w / 2, -h / 2, 1); side(w / 2, -h / 2, w / 2, h / 2, 2); side(w / 2, h / 2, -w / 2, h / 2, 3); side(-w / 2, h / 2, -w / 2, -h / 2, 4);
  return poly(pts);
}
function deckleCirc(R, seed, amp = 4) { const n = Math.round(TAU * R / 12), pts = []; for (let i = 0; i < n; i++) { const a = i / n * TAU, r = R + (rnd(seed + i) - .5) * 2 * amp; pts.push(Math.cos(a) * r, Math.sin(a) * r); } return poly(pts); }
// blegning (cyanotypi i soda): eksponeringen trækkes tilbage -> printet forsvinder
function bleach(L, v, p) { if (v <= 0) return; xctx.save(); localT(xctx, L, 4); xctx.globalCompositeOperation = 'darken'; xctx.fillStyle = `rgb(${Math.round(255 * (1 - clamp(v)))},255,255)`; fillP(xctx, p); xctx.restore(); }
function bleachSweep(L, prog, p, x0, y0, x1, y1, soft = .3) {
  if (prog <= 0) return; xctx.save(); localT(xctx, L, 4); xctx.globalCompositeOperation = 'darken';
  const g = xctx.createLinearGradient(x0, y0, x1, y1), k = prog * (1 + soft);
  g.addColorStop(0, 'rgb(0,255,255)'); g.addColorStop(clamp(k - soft, 0, 1), 'rgb(0,255,255)'); g.addColorStop(clamp(k, .0001, 1), 'rgb(255,255,255)'); g.addColorStop(1, 'rgb(255,255,255)');
  xctx.fillStyle = g; fillP(xctx, p); xctx.restore();
}
function fillP(c, p) { c.beginPath(); p(c); c.fill(); }
function strokeP(c, p) { c.beginPath(); p(c); c.stroke(); }

// ---------- arket: papir + skygge + belægning + tilstand ----------
// S: {w, h, seed, tint, shape (sti, valgfri), lift (0..1 højde -> skygge), coat: {w, h, a, seed} | null, e, w_, wet}
function sheet(L, S) {
  const shape = S.shape || deckleP(S.w, S.h, S.seed || 1, S.amp || 4);
  const lift = S.lift == null ? .35 : S.lift;
  // skygge (halv opløsning, multiply, blød)
  shctx.save(); localT(shctx, L, 2, [SHOFF[0] * (.4 + lift), SHOFF[1] * (.4 + lift)]); shctx.globalCompositeOperation = 'multiply';
  shctx.filter = `blur(${(5 + 10 * lift) * SCALE}px)`; shctx.fillStyle = `rgba(30,20,12,${.55 + .2 * lift})`; fillP(shctx, shape); shctx.restore();
  shctx.save(); localT(shctx, L, 2); shctx.fillStyle = '#fff'; fillP(shctx, shape); shctx.restore();
  // papir
  pctx.save(); localT(pctx, L); pctx.fillStyle = S.tint || P.paper; fillP(pctx, shape); pctx.restore();
  // nulstil maske og skjul ting under arket
  mctx.save(); localT(mctx, L); mctx.globalCompositeOperation = 'source-over'; mctx.fillStyle = L.scr ? 'rgb(0,0,128)' : '#000'; fillP(mctx, shape); mctx.restore();
  objctx.save(); localT(objctx, L); objctx.globalCompositeOperation = 'destination-out'; fillP(objctx, shape); objctx.restore();
  // tilstand
  xctx.save(); localT(xctx, L, 4); xctx.fillStyle = `rgb(${Math.round(255 * (S.e || 0))},${Math.round(255 * (S.wash || 0))},${Math.round(255 * (S.wet || 0))})`; fillP(xctx, shape); xctx.restore();
  if (S.coat) coat(L, S.coat);
  return shape;
}
// penselstrøg af lysfølsom væske: vandrette strøg med flossede ender
function coat(L, C) {
  const { w, h } = C, seed = C.seed || 3, n = Math.max(3, Math.round(h / 70)), a = C.a == null ? 1 : C.a;
  mctx.save(); localT(mctx, L); mctx.globalCompositeOperation = 'lighten';
  for (let i = 0; i < n; i++) {
    const y0 = -h / 2 + h * i / n - 8, y1 = -h / 2 + h * (i + 1) / n + 8, xl = -w / 2 + (rnd(seed + i) - .5) * 26, xr = w / 2 + (rnd(seed + i + 50) - .5) * 26;
    mctx.globalAlpha = a; mctx.fillStyle = 'rgb(0,255,0)';
    mctx.beginPath(); mctx.moveTo(xl, y0);
    for (let k = 1; k <= 16; k++) mctx.lineTo(lerp(xl, xr, k / 16), y0 + (rnd(seed * 3 + i * 31 + k) - .5) * 6);
    for (let k = 0; k <= 8; k++) mctx.lineTo(xr + (rnd(seed + i * 7 + k) - .3) * 22, lerp(y0, y1, k / 8)); // flosset højre ende
    for (let k = 16; k >= 0; k--) mctx.lineTo(lerp(xl, xr, k / 16), y1 + (rnd(seed * 5 + i * 17 + k) - .5) * 6);
    for (let k = 8; k >= 0; k--) mctx.lineTo(xl - (rnd(seed + i * 11 + k) - .3) * 18, lerp(y0, y1, k / 8));
    mctx.closePath(); mctx.fill();
    // børstehår ud over enderne
    mctx.globalAlpha = .45 * a;
    for (let k = 0; k < 9; k++) { const yy = lerp(y0, y1, rnd(seed + i * 5 + k * 13)), L2 = 20 + rnd(seed + i + k) * 50; mctx.fillRect(xr, yy, L2, 2 + rnd(k + i) * 3); mctx.fillRect(xl - L2 * .7, yy + 4, L2 * .7, 2 + rnd(k + i + 3) * 2); }
  }
  mctx.restore();
}
// blokering (hvidt i printet): fn tegner stier i lokale koordinater; v = uigennemsigtighed (0..1, blonder/glas < 1)
function block(L, fn, v = 1) {
  mctx.save(); localT(mctx, L); mctx.globalCompositeOperation = 'lighten'; mctx.globalAlpha = v; mctx.fillStyle = 'rgb(255,0,0)'; mctx.strokeStyle = 'rgb(255,0,0)';
  mctx.lineCap = 'round'; mctx.lineJoin = 'round'; fn(mctx); mctx.restore();
}
const blockP = (L, p, v = 1) => block(L, c => fillP(c, p), v);
// tonebillede (R = tone) som blokering
function blockImg(L, img, x, y, w, h, v = 1) { mctx.save(); localT(mctx, L); mctx.globalCompositeOperation = 'lighten'; mctx.globalAlpha = v; mctx.drawImage(img, x, y, w, h); mctx.restore(); }
// tilstand: kanal 0 = eksponering, 1 = skyl, 2 = vådt (lighten -> kun opad)
function stateFill(L, ch, v, p) {
  if (v <= 0) return; xctx.save(); localT(xctx, L, 4); xctx.globalCompositeOperation = 'lighten';
  const c = [0, 0, 0]; c[ch] = Math.round(255 * clamp(v)); xctx.fillStyle = `rgb(${c})`; fillP(xctx, p); xctx.restore();
}
// fremkaldelses-front: en lineær front fejer hen over arket (prog 0..1), blød kant
function stateSweep(L, ch, prog, p, x0, y0, x1, y1, soft = .25) {
  if (prog <= 0) return; if (prog >= 1) return stateFill(L, ch, 1, p);
  xctx.save(); localT(xctx, L, 4); xctx.globalCompositeOperation = 'lighten';
  const g = xctx.createLinearGradient(x0, y0, x1, y1), c = [0, 0, 0]; c[ch] = 255; const k = prog * (1 + soft);
  g.addColorStop(0, `rgb(${c})`); g.addColorStop(clamp(k - soft, 0, 1), `rgb(${c})`); g.addColorStop(clamp(k, 0.0001, 1), 'rgb(0,0,0)'); g.addColorStop(1, 'rgb(0,0,0)');
  xctx.fillStyle = g; fillP(xctx, p); xctx.restore();
}
// ting i farver ovenpå + deres skygge
function obj(L, fn, lift = .3, shadowFn = null, shK = 1) {
  shctx.save(); localT(shctx, L, 2, [SHOFF[0] * (.3 + lift * 2), SHOFF[1] * (.3 + lift * 2)]); shctx.globalCompositeOperation = 'multiply';
  shctx.filter = `blur(${(3 + 14 * lift) * SCALE}px)`; shctx.fillStyle = `rgba(25,16,10,${clamp(.7 - lift * .35) * shK})`; shctx.strokeStyle = shctx.fillStyle; (shadowFn || fn)(shctx, true); shctx.restore();
  objctx.save(); localT(objctx, L); fn(objctx, false); objctx.restore();
}

// ---------- lys (1/4 opl., 128 = 1,0): dæmpet rum + solstreif gennem vinduet ----------
let SUN = { x: 560, y: 930, w: 1500, h: 1250, a: -.42, k: 1 };
function lightBegin(t) {
  kctx.setTransform(1, 0, 0, 1, 0, 0); kctx.globalCompositeOperation = 'source-over'; kctx.globalAlpha = 1; kctx.filter = 'none';
  kctx.fillStyle = 'rgb(78,74,70)'; kctx.fillRect(0, 0, QW, QH);
  // solstreif: et skævt vindue med sprossekors (4 ruder), bløde kanter
  const s = SUN, q = SCALE / 4;
  kctx.save(); kctx.setTransform(q, 0, 0, q, 0, 0); kctx.translate(s.x + 30 * per(t, 1), s.y + 40 * per(t + 9, 1)); kctx.rotate(s.a); kctx.transform(1, 0, .28, 1, 0, 0);
  kctx.globalCompositeOperation = 'lighter'; kctx.filter = `blur(${14 * q}px)`;
  const pw = s.w / 2, ph = s.h / 2, mul = 26;
  kctx.fillStyle = `rgba(${Math.round(98 * s.k)},${Math.round(86 * s.k)},${Math.round(62 * s.k)},1)`;
  for (const [ix, iy] of [[0, 0], [1, 0], [0, 1], [1, 1]]) kctx.fillRect(-pw + ix * (pw + mul / 2), -ph + iy * (ph + mul / 2), pw - mul / 2, ph - mul / 2);
  kctx.restore();
}
// solblus på et punkt (skærm eller lokalt): additivt varmt lys
function flare(L, x, y, R, a) {
  if (a <= 0) return; kctx.save(); localT(kctx, L, 4); kctx.globalCompositeOperation = 'lighter';
  const g = kctx.createRadialGradient(x, y, 0, x, y, R); g.addColorStop(0, `rgba(140,120,80,${a})`); g.addColorStop(.5, `rgba(90,70,40,${a * .5})`); g.addColorStop(1, 'rgba(0,0,0,0)');
  kctx.fillStyle = g; kctx.fillRect(x - R, y - R, 2 * R, 2 * R); kctx.restore();
}

// ---------- stationer (kopieret periodisk) ----------
const STATIONS = []; // {name, x, y, a, R (cull-radius), draw(L, tt)}
function drawStations(cam, t) {
  const vis = 1250 / cam.z;
  for (let n = -1; n <= 1; n++) {
    const tt = t - n * TOTAL;
    for (const S of STATIONS) {
      const y = S.y + n * PERIOD;
      if (Math.abs(y - cam.y) > vis + (S.R || 700) || Math.abs(S.x - cam.x) > vis + (S.R || 700)) continue;
      S.draw({ cam, x: S.x, y, a: S.a || 0, s: 1 }, tt, n);
    }
  }
}

// ---------- kamera: monoton kubisk (PCHIP) gennem nøgler, periodisk (y + PERIOD efter TOTAL) ----------
let CAMK = []; // [t, x, y, z, r]
function camAt(t) {
  const N = CAMK.length, k = CAMK;
  const get = i => { const c = Math.floor(i / N), j = pmod(i, N), e = k[j]; return [e[0] + c * TOTAL, e[1], e[2] + c * PERIOD, e[3], e[4] || 0]; };
  const cyc = Math.floor(t / TOTAL); t -= cyc * TOTAL; // tid uden for [0,TOTAL) = næste/forrige kopi af bordet
  let i = 0; while (i < N - 1 && k[i + 1][0] <= t) i++;
  const p0 = get(i - 1), p1 = get(i), p2 = get(i + 1), p3 = get(i + 2);
  const h0 = p1[0] - p0[0], h1 = p2[0] - p1[0], h2 = p3[0] - p2[0], u = (t - p1[0]) / h1;
  const tan = (da, db, ha, hb) => { if (da * db <= 0) return 0; const w1 = 2 * hb + ha, w2 = hb + 2 * ha; return (w1 + w2) / (w1 / da + w2 / db); };
  const out = [];
  for (let q = 1; q < 5; q++) {
    const d0 = (p1[q] - p0[q]) / h0, d1 = (p2[q] - p1[q]) / h1, d2 = (p3[q] - p2[q]) / h2;
    const m1 = tan(d0, d1, h0, h1) * h1, m2 = tan(d1, d2, h1, h2) * h1, uu = u * u, uuu = uu * u;
    out.push((2 * uuu - 3 * uu + 1) * p1[q] + (uuu - 2 * uu + u) * m1 + (-2 * uuu + 3 * uu) * p2[q] + (uuu - uu) * m2);
  }
  return { x: out[0], y: out[1] + cyc * PERIOD, z: out[2], r: out[3] };
}
