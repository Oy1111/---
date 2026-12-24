// ============ tegne-API: alt tegnes i STOFKOORDINATER på det aktive stof (farve-lag D + kontur-lag K) ============
let D = null, K = null, CUR = 0;
// kamera for et stof: skærm = midte + s·R(a)·(p − (cu,cv))
function camMat(cam) { const s = cam.s * SCALE, c = Math.cos(cam.a), n = Math.sin(cam.a); const A = s * c, B = s * n, C = -s * n, Dd = s * c;
  return [A, B, C, Dd, SCALE * W / 2 - (A * cam.u + C * cam.v), SCALE * H / 2 - (B * cam.u + Dd * cam.v)]; }
function setCloth(i, cam) { CUR = i; D = DYE[i].x; K = KEY[i].x; const m = camMat(cam);
  for (const c of [D, K]) { c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.filter = 'none'; c.clearRect(0, 0, RW, RH); c.setTransform(...m); c.lineJoin = 'round'; c.lineCap = 'round'; } }
// synligt område i stofkoordinater (til gentagelses-mønstre)
function viewRect(cam, pad = 200) { const r = Math.hypot(W, H) / 2 / cam.s + pad; return [cam.u - r, cam.v - r, cam.u + r, cam.v + r]; }
// transform-blok for begge lag
function tf(x, y, a, s, fn) { for (const c of [D, K]) { c.save(); c.translate(x, y); if (a) c.rotate(a); if (s !== 1 && s !== undefined) { if (Array.isArray(s)) c.scale(s[0], s[1]); else c.scale(s, s); } } try { fn(); } finally { D.restore(); K.restore(); } }
// stier
const circ = (x, y, r) => c => { c.moveTo(x + r, y); c.arc(x, y, r, 0, TAU); };
const ell = (x, y, rx, ry, rot = 0) => c => { c.moveTo(x + rx * Math.cos(rot), y + rx * Math.sin(rot)); c.ellipse(x, y, rx, ry, rot, 0, TAU); };
const rect = (x, y, w, h) => c => { c.rect(x, y, w, h); };
const rrectP = (x, y, w, h, r) => c => { c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); };
const poly = a => c => { c.moveTo(a[0], a[1]); for (let i = 2; i < a.length; i += 2) c.lineTo(a[i], a[i + 1]); c.closePath(); };
const starP = (x, y, R, r, n = 5, rot = -Math.PI / 2) => c => { for (let i = 0; i < n * 2; i++) { const a = rot + i * Math.PI / n, q = i % 2 ? r : R; i ? c.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q) : c.moveTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } c.closePath(); };
const heartP = (x, y, s) => c => { c.moveTo(x, y + s * .9); c.bezierCurveTo(x - s * 1.25, y + s * .05, x - s * .85, y - s * .95, x, y - s * .38); c.bezierCurveTo(x + s * .85, y - s * .95, x + s * 1.25, y + s * .05, x, y + s * .9); c.closePath(); };
const fillP = (c, p) => { c.beginPath(); p(c); c.fill(); };
const strokeP = (c, p) => { c.beginPath(); p(c); c.stroke(); };
// farve, kontur, motiv
// fyld i farvelaget visker også konturer UNDER formen ud (ellers skinner baggrundens tryk-streger igennem)
function dye(p, col, a = 1) { D.save(); D.globalAlpha = a; D.fillStyle = col; fillP(D, p); D.restore(); if (a >= .99) { K.save(); K.globalCompositeOperation = 'destination-out'; fillP(K, p); K.restore(); } }
function keyS(p, w = 6, col = P.cocoa, a = 1) { K.save(); K.globalAlpha = a; K.strokeStyle = col; K.lineWidth = w; strokeP(K, p); K.restore(); }
function keyF(p, col = P.cocoa, a = 1) { K.save(); K.globalAlpha = a; K.fillStyle = col; fillP(K, p); K.restore(); }
function motif(p, col, w = 6, kc = P.cocoa) { dye(p, col); if (w > 0) keyS(p, w, kc); }
// VOKS → FARVE: formen står som voks (lys reserve), og farven flyder ud fra (cx,cy) med radius R·k
function waxDye(p, col, k, cx = 0, cy = 0, R = 400, w = 6, kc = P.cocoa) {
  if (k >= .999) dye(p, col); else {
    dye(p, P.wax);
    if (k > 0) { D.save(); D.beginPath(); p(D); D.clip(); D.fillStyle = col; D.beginPath(); D.arc(cx, cy, Math.max(.1, R * 1.1 * eout(k)), 0, TAU); D.fill();
      D.globalAlpha = .45 * (1 - k); D.beginPath(); D.arc(cx, cy, R * 1.1 * eout(k) * 1.14, 0, TAU); D.fill();
      if (k > .8) { D.globalAlpha = (k - .8) / .2; D.beginPath(); p(D); D.fill(); } D.restore(); }
  }
  if (w > 0) keyS(p, w, kc);
}
// tekst i stoffet (trykt)
function dyeText(str, x, y, font, col, kc = P.cocoa, kw = 0, sp = 0) { for (const [c, f] of [[D, 1], [K, 0]]) { c.save(); c.font = font; c.textAlign = 'center'; c.textBaseline = 'middle'; if (sp && 'letterSpacing' in c) c.letterSpacing = sp + 'px';
  if (f) { c.fillStyle = col; c.fillText(str, x, y); } else if (kw) { c.strokeStyle = kc; c.lineWidth = kw; c.strokeText(str, x, y); } c.restore(); } }
// gentagelses-mønster over det synlige område (fn(x, y, i, j) tegner én enhed)
function repeat(cam, dx, dy, fn, half = true) { const [x0, y0, x1, y1] = viewRect(cam, Math.max(dx, dy)); const j0 = Math.floor(y0 / dy), j1 = Math.ceil(y1 / dy);
  for (let j = j0; j <= j1; j++) { const off = half && (j & 1) ? dx / 2 : 0, i0 = Math.floor((x0 - off) / dx), i1 = Math.ceil((x1 - off) / dx); for (let i = i0; i <= i1; i++) fn(i * dx + off, j * dy, i, j); } }
function ground(cam, col) { const [x0, y0, x1, y1] = viewRect(cam, 100); D.fillStyle = col; D.fillRect(x0, y0, x1 - x0, y1 - y0); }
