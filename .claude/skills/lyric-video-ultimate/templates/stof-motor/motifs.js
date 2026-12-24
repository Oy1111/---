// ============ motiv-bibliotek: stier og trykte figurer (lokale koordinater, tegnes inde i tf()) ============
const multi = (...ps) => c => ps.forEach(p => p(c));
const ringE = (x, y, rx, ry, w) => c => { c.moveTo(x + rx, y); c.ellipse(x, y, rx, ry, 0, 0, TAU); c.moveTo(x + rx - w, y); c.ellipse(x, y, rx - w, ry - w, 0, TAU, 0, true); };
const leafP = (x, y, L, w, a) => c => { const ca = Math.cos(a), sa = Math.sin(a), T_ = (px, py) => [x + px * ca - py * sa, y + px * sa + py * ca];
  const p0 = T_(0, 0), p1 = T_(L * .3, -w), p2 = T_(L * .75, -w * .8), p3 = T_(L, 0), p4 = T_(L * .75, w * .8), p5 = T_(L * .3, w);
  c.moveTo(...p0); c.bezierCurveTo(...p1, ...p2, ...p3); c.bezierCurveTo(...p4, ...p5, ...p0); c.closePath(); };
const lineP = (x0, y0, x1, y1) => c => { c.moveTo(x0, y0); c.lineTo(x1, y1); };
const arcP = (x, y, r, a0, a1) => c => { c.moveTo(x + r * Math.cos(a0), y + r * Math.sin(a0)); c.arc(x, y, r, a0, a1); };
const almondP = (x, y, w, h) => c => { c.moveTo(x - w, y); c.quadraticCurveTo(x, y - h * 2, x + w, y); c.quadraticCurveTo(x, y + h * 2, x - w, y); c.closePath(); };
const crescentP = (x, y, r, off = .38) => c => { c.moveTo(x + r, y); c.arc(x, y, r, 0, TAU); c.moveTo(x + r * off + r * .86, y - r * .2); c.arc(x + r * off, y - r * .2, r * .86, 0, TAU, true); };
const spadeP = (x, y, s) => c => { c.moveTo(x, y - s); c.bezierCurveTo(x + s * 1.2, y - s * .1, x + s * .7, y + s * .75, x + s * .1, y + s * .35); c.lineTo(x + s * .35, y + s); c.lineTo(x - s * .35, y + s); c.lineTo(x - s * .1, y + s * .35); c.bezierCurveTo(x - s * .7, y + s * .75, x - s * 1.2, y - s * .1, x, y - s); c.closePath(); };
const diamondP = (x, y, s) => poly([x, y - s, x + s * .72, y, x, y + s, x - s * .72, y]);
const clubP = (x, y, s) => multi(circ(x, y - s * .45, s * .42), circ(x - s * .45, y + s * .08, s * .42), circ(x + s * .45, y + s * .08, s * .42), poly([x - s * .12, y, x + s * .12, y, x + s * .3, y + s, x - s * .3, y + s]));
const sparkP = (x, y, R) => c => { c.moveTo(x, y - R); for (let i = 1; i <= 8; i++) { const a = -Math.PI / 2 + i * Math.PI / 4, q = i % 2 ? R * .22 : R; c.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } c.closePath(); };
const flameP = (x, y, s, lean = 0) => c => { c.moveTo(x, y); c.bezierCurveTo(x - s * .75, y - s * .05, x - s * .55 + lean * s, y - s * .9, x + lean * s * 1.2, y - s * 1.6); c.bezierCurveTo(x + s * .15 + lean * s, y - s, x + s * .9, y - s * .7, x + s * .5, y - s * .1); c.quadraticCurveTo(x + s * .3, y + s * .08, x, y); c.closePath(); };
const fishP = (x, y, s) => c => { c.moveTo(x - s, y); c.quadraticCurveTo(x, y - s * .7, x + s * .7, y); c.quadraticCurveTo(x, y + s * .7, x - s, y); c.moveTo(x + s * .6, y); c.lineTo(x + s * 1.1, y - s * .4); c.lineTo(x + s * 1.1, y + s * .4); c.closePath(); };
// tilfældige trykfejl: et motiv der er trykt lidt skævt (forskudt farve) kommer fra stof-passet; her kun data
const dyeK = (t, tk, d = .34) => after(t, tk - .05, d);
// slag på ordet: stoffet buler lokalt (stofkoordinater)
function hit(t, tk, x, y, r = 240, a = 26, d = .55) { const p = pulse(t, tk - .04, d); if (p > 0) bump(x, y, r, a * p); }
// ---------------- baggrunds-mønstre (klassiske voksprint-repeats) ----------------
function patRecords(cam, gr, c1, c2, dot, cell = 270, rr = 104) {
  ground(cam, gr);
  repeat(cam, cell, cell * .866, (x, y) => { for (let r = rr, q = 0; r > 14; r -= 20, q++) dye(circ(x, y, r), q % 2 ? c1 : c2); keyS(circ(x, y, rr + 4), 5); dye(circ(x, y, 13), dot); keyS(circ(x, y, 13), 3); });
}
function patLeafFans(cam, gr, c1, c2, dot, cell = 230) {
  ground(cam, gr);
  repeat(cam, cell, cell * .9, (x, y, i, j) => { const r0 = (i + j) & 1 ? 0 : Math.PI;
    for (let k = -2; k <= 2; k++) motif(leafP(x, y + 40 * Math.cos(r0), 105, 24, r0 - Math.PI / 2 + k * .38), k & 1 ? c1 : c2, 4);
    dye(circ(x + cell / 2, y + cell * .45, 14), dot); keyS(circ(x + cell / 2, y + cell * .45, 14), 3); });
}
function patBands(cam, gr, cols, cell = 190) {
  ground(cam, gr);
  repeat(cam, cell, cell, (x, y, i, j) => { for (let q = 0; q < cols.length; q++) { const s = cell * .48 * (1 - q / cols.length); dye(diamondP(x, y, s * 1.35), cols[q]); }
    keyS(diamondP(x, y, cell * .48 * 1.35), 4); }, false);
}
function patBubbles(cam, gr, c1, c2, c3, cell = 210) {
  ground(cam, gr);
  repeat(cam, cell, cell * .87, (x, y, i, j) => { const r = 58 + 26 * hash2(i, j), ox = (hash2(j, i) - .5) * 40;
    dye(circ(x + ox, y, r), c1); dye(circ(x + ox, y, r * .62), c2); keyS(circ(x + ox, y, r), 5);
    for (let k = 0; k < 6; k++) { const a = k * TAU / 6; dye(circ(x + ox + Math.cos(a) * r * .8, y + Math.sin(a) * r * .8, 6), c3); }
    dye(circ(x + ox + cell * .5, y + cell * .4, 18), c3); keyS(circ(x + ox + cell * .5, y + cell * .4, 18), 3); });
}
function patWaves(cam, gr, cols, cell = 120) {
  ground(cam, gr); const [x0, y0, x1, y1] = viewRect(cam, 160);
  for (let j = Math.floor(y0 / cell); j <= Math.ceil(y1 / cell); j++) { const y = j * cell, col = cols[pmod(j, cols.length)];
    D.save(); D.fillStyle = col; D.beginPath(); D.moveTo(x0, y + cell); for (let x = x0; x <= x1 + 40; x += 20) D.lineTo(x, y + 30 * Math.sin(x / 70 + j)); D.lineTo(x1 + 40, y + cell); D.closePath(); D.fill(); D.restore();
    K.save(); K.strokeStyle = P.cocoa; K.lineWidth = 5; K.beginPath(); for (let x = x0; x <= x1 + 40; x += 20) x === x0 ? K.moveTo(x, y + 30 * Math.sin(x / 70 + j)) : K.lineTo(x, y + 30 * Math.sin(x / 70 + j)); K.stroke(); K.restore(); }
}
function patSuits(cam, gr, c1, c2, cell = 170) {
  ground(cam, gr);
  repeat(cam, cell, cell, (x, y, i, j) => { const k = pmod(i + j * 2, 4), p = [spadeP, heartP, diamondP, clubP][k](x, y, k === 1 ? 34 : 38); motif(p, k % 3 === 0 ? c1 : c2, 4); });
}
function patScallop(cam, gr, c1, c2, cell = 150) {
  ground(cam, gr);
  repeat(cam, cell, cell * .5, (x, y, i, j) => { for (let r = cell * .5, q = 0; r > 10; r -= 16, q++) dye(c => { c.moveTo(x + r, y); c.arc(x, y, r, 0, Math.PI, true); c.closePath(); }, q % 2 ? c1 : c2); keyS(c => { c.moveTo(x + cell * .5, y); c.arc(x, y, cell * .5, 0, Math.PI, true); }, 4); });
}
function patSpeckle(cam, gr, c1, c2, cell = 160) {
  ground(cam, gr);
  repeat(cam, cell, cell * .87, (x, y, i, j) => { const r = 44 + 20 * hash2(i, j); dye(circ(x, y, r), c1); keyS(circ(x, y, r), 4);
    for (let k = 0; k < 7; k++) { const a = hash2(i * 7 + k, j) * TAU, q = r * .25 + r * .6 * hash2(j, i * 7 + k); dye(circ(x + Math.cos(a) * q, y + Math.sin(a) * q, 5 + 4 * hash2(k, i)), c2); } });
}
function patStripes(cam, gr, cols, w = 70, ang = .5) {
  ground(cam, gr); const [x0, y0, x1, y1] = viewRect(cam, 300), ca = Math.cos(ang), sa = Math.sin(ang), R = Math.max(x1 - x0, y1 - y0);
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  for (let k = Math.floor(-R / w) - 2; k <= R / w + 2; k++) { const o = (Math.round((cx * ca + cy * sa) / w) + k) * w, col = cols[pmod(Math.round(o / w), cols.length)];
    const px = ca * o, py = sa * o; dye(poly([px - sa * R * 2, py + ca * R * 2, px + sa * R * 2, py - ca * R * 2, px + sa * R * 2 + ca * w, py - ca * R * 2 + sa * w, px - sa * R * 2 + ca * w, py + ca * R * 2 + sa * w]), col);
    keyS(lineP(px - sa * R * 2, py + ca * R * 2, px + sa * R * 2, py - ca * R * 2), 4); }
}
// ---------------- helte-motiver ----------------
function cowboyHat(k, kBand) {
  const crown = c => { c.moveTo(-95, 6); c.bezierCurveTo(-118, -128, -40, -118, 0, -92); c.bezierCurveTo(40, -118, 118, -128, 95, 6); c.closePath(); };
  const brim = c => { c.moveTo(-235, -8); c.bezierCurveTo(-205, 64, 205, 64, 235, -8); c.bezierCurveTo(245, -40, 180, -14, 120, 16); c.bezierCurveTo(60, 38, -60, 38, -120, 16); c.bezierCurveTo(-180, -14, -245, -40, -235, -8); c.closePath(); };
  waxDye(crown, P.fuchsia, k, 0, -40, 180, 8); waxDye(brim, P.fuchsiaD, k, 0, 20, 260, 8);
  waxDye(poly([-98, -22, 98, -22, 96, 6, -96, 6]), P.turq, kBand, -98, -8, 220, 5);
  for (let i = -3; i <= 3; i++) motif(starP(i * 26, -8, 9, 4), P.wax, 2);
  keyS(c => { c.moveTo(-10, -92); c.quadraticCurveTo(0, -60, 8, -30); }, 4);
}
function rockingHorse(k, kMane) {
  const body = ell(0, 0, 140, 58), rocker = c => { c.moveTo(-230, 128); c.quadraticCurveTo(0, 222, 230, 128); c.lineTo(222, 150); c.quadraticCurveTo(0, 246, -222, 150); c.closePath(); };
  const legs = [[-100, 30, -150, 150], [-60, 40, -78, 172], [60, 40, 78, 172], [100, 30, 150, 150]];
  waxDye(rocker, P.saffronD, k, 0, 170, 260, 7);
  for (const [a, b, cx, cy] of legs) waxDye(poly([a - 14, b, a + 14, b, cx + 12, cy, cx - 12, cy]), P.turq, k, 0, 0, 260, 6);
  const neck = poly([92, -30, 150, -130, 196, -112, 140, 8]), head = ell(200, -128, 66, 34, .45);
  waxDye(body, P.turq, k, -40, 0, 260, 8); waxDye(neck, P.turq, k, 140, -80, 200, 8); waxDye(head, P.turq, k, 200, -128, 200, 8);
  waxDye(poly([150, -160, 165, -205, 182, -150]), P.turqD, k, 165, -180, 80, 5);
  for (let i = 0; i < 6; i++) waxDye(leafP(98 + i * 10, -36 - i * 22, 58, 13, Math.PI * 1.05 - i * .05), P.fuchsia, kMane, 120, -90, 160, 4);
  for (let i = 0; i < 4; i++) waxDye(leafP(-132, -10 + i * 8, 90 - i * 8, 12, Math.PI * .92 + i * .14), P.fuchsia, kMane, -150, 10, 140, 4);
  waxDye(rrectP(-40, -70, 90, 40, 10), P.red, kMane, 0, -50, 120, 5);
  for (let i = 0; i < 5; i++) dye(circ(-60 + i * 28, 0, 7), P.saffron, k);
  keyF(circ(222, -138, 7)); keyS(lineP(250, -120, 262, -112), 4);
}
function playingCard(kFace, flip) {
  tf(0, 0, 0, [Math.max(.02, Math.abs(Math.cos(flip * Math.PI))), 1], () => {
    motif(rrectP(-150, -212, 300, 424, 24), P.wax, 8); keyS(rrectP(-132, -194, 264, 388, 16), 3);
    if (Math.cos(flip * Math.PI) < 0) { repeatLocal(-132, -194, 264, 388, 44, (x, y) => motif(diamondP(x, y, 16), P.indigo, 2)); return; }
    waxDye(rrectP(-100, -130, 200, 260, 14), P.fuchsia, kFace, 0, 0, 220, 5);
    waxDye(crownP(0, -16, 1.05), P.saffron, kFace, 0, -20, 160, 5);
    motif(heartP(0, 76, 30), P.red, 4);
    dyeText('Q', -112, -168, '400 46px SHR', P.red, P.cocoa, 0); dyeText('Q', 112, 168, '400 46px SHR', P.red, P.cocoa, 0);
    motif(heartP(-112, -128, 14), P.red, 3); motif(heartP(112, 128, 14), P.red, 3);
  });
}
function repeatLocal(x0, y0, w, h, cell, fn) { D.save(); K.save(); for (const c of [D, K]) { c.beginPath(); c.rect(x0, y0, w, h); c.clip(); } for (let y = y0; y < y0 + h + cell; y += cell) for (let x = x0; x < x0 + w + cell; x += cell) fn(x, y); D.restore(); K.restore(); }
function crownP(x, y, s) { return poly([x - 90 * s, y + 50 * s, x - 100 * s, y - 50 * s, x - 50 * s, y, x, y - 70 * s, x + 50 * s, y, x + 100 * s, y - 50 * s, x + 90 * s, y + 50 * s]); }
function stamp(k, txt, col = P.red) {
  if (k <= 0) return; const s = 1.6 - .6 * backOut(k, 2.2);
  tf(0, 0, -.28, s, () => { const a = clamp(k * 3); D.save(); D.globalAlpha = a; K.save(); K.globalAlpha = a;
    keyS(ringE(0, 0, 112, 112, 0), 9, col); keyS(circ(0, 0, 92), 4, col);
    for (let i = 0; i < 18; i++) { const q = i * TAU / 18; keyF(circ(Math.cos(q) * 102, Math.sin(q) * 102, 3.5), col); }
    dyeText(txt, 0, 4, '400 52px SHR', P.wax, col, 0); K.font = '400 52px SHR'; K.textAlign = 'center'; K.textBaseline = 'middle'; K.fillStyle = col; K.fillText(txt, 0, 4);
    D.restore(); K.restore(); });
}
function lips(k) {
  const up = c => { c.moveTo(-130, 0); c.bezierCurveTo(-86, -64, -36, -58, 0, -30); c.bezierCurveTo(36, -58, 86, -64, 130, 0); c.bezierCurveTo(64, 10, -64, 10, -130, 0); c.closePath(); };
  const lo = c => { c.moveTo(-130, 0); c.bezierCurveTo(-74, 82, 74, 82, 130, 0); c.bezierCurveTo(64, 16, -64, 16, -130, 0); c.closePath(); };
  waxDye(up, P.fuchsia, k, -60, -20, 240, 8); waxDye(lo, P.red, k, 60, 30, 240, 8);
  if (k > .5) { dye(ell(-40, 34, 26, 8, -.1), P.pink, (k - .5) * 2); }
}
function angelDevilCoin(kHalo, kHorn, t) {
  const wing = sx => c => { c.moveTo(sx * 100, -20); c.bezierCurveTo(sx * 200, -130, sx * 290, -90, sx * 300, -40); c.bezierCurveTo(sx * 260, -40, sx * 270, 0, sx * 240, 10); c.bezierCurveTo(sx * 210, 10, sx * 220, 50, sx * 180, 50); c.bezierCurveTo(sx * 150, 60, sx * 120, 40, sx * 100, 30); c.closePath(); };
  for (const sx of [-1, 1]) { waxDye(wing(sx), P.sky, kHalo, sx * 150, -20, 220, 7); for (let i = 0; i < 3; i++) keyS(arcP(sx * (170 + i * 40), -10 + i * 10, 40, sx > 0 ? -2.2 : -1, sx > 0 ? -.9 : .1), 3); }
  // hale (djævel)
  waxDye(c => { c.moveTo(60, 110); c.bezierCurveTo(170, 160, 210, 90, 250, 130); c.lineTo(244, 140); c.bezierCurveTo(200, 110, 170, 186, 54, 128); c.closePath(); }, P.red, kHorn, 100, 120, 200, 5);
  waxDye(poly([236, 116, 290, 112, 262, 160]), P.red, kHorn, 262, 130, 90, 5);
  waxDye(circ(0, 0, 128), P.saffron, Math.max(kHalo, kHorn) > 0 ? 1 : 0, 0, 0, 10, 9);
  dye(circ(0, 0, 128), P.saffron, Math.max(kHalo, kHorn));
  keyS(circ(0, 0, 104), 4); for (let i = 0; i < 24; i++) { const q = i * TAU / 24; keyF(circ(Math.cos(q) * 116, Math.sin(q) * 116, 3.5)); }
  motif(heartP(0, 12, 46), P.fuchsia, 5);
  // horn
  for (const sx of [-1, 1]) waxDye(c => { c.moveTo(sx * 56, -112); c.bezierCurveTo(sx * 70, -170, sx * 110, -186, sx * 120, -200); c.bezierCurveTo(sx * 118, -160, sx * 108, -130, sx * 96, -96); c.closePath(); }, P.red, kHorn, sx * 90, -150, 120, 5);
  // glorie
  const tilt = .1 * kHorn; tf(0, -178, tilt, 1, () => waxDye(ringE(0, 0, 96, 24, 13), P.saffron, kHalo, 0, 0, 120, 5));
}
function alarmClock(kFace, kBell, t, tRing) {
  const sh = tRing > 0 ? Math.sin(t * 70) * .05 * tRing : 0;
  tf(0, 0, sh, 1, () => {
    for (const sx of [-1, 1]) { waxDye(poly([sx * 110, 150, sx * 150, 225, sx * 122, 232, sx * 84, 160]), P.cocoa, 1, 0, 0, 1, 4); }
    for (const sx of [-1, 1]) tf(sx * 118, -150, sx * .55, 1, () => { waxDye(c => { c.moveTo(-70, 20); c.arc(0, 20, 70, Math.PI, 0); c.closePath(); }, P.saffron, kBell, 0, 0, 120, 7); motif(circ(0, -56, 12), P.saffronD, 4); });
    waxDye(c => { c.moveTo(-14, -190); c.lineTo(14, -190); c.lineTo(10, -160); c.lineTo(-10, -160); c.closePath(); }, P.cocoa, 1, 0, 0, 1, 4);
    waxDye(circ(0, 20, 200), P.red, kFace, -80, -40, 320, 9); waxDye(circ(0, 20, 164), P.turq, kFace, 0, 20, 260, 6);
    dye(circ(0, 20, 132), P.wax);
    for (let i = 0; i < 12; i++) { const q = i * TAU / 12; keyS(lineP(Math.cos(q) * 118, 20 + Math.sin(q) * 118, Math.cos(q) * (i % 3 ? 132 : 140), 20 + Math.sin(q) * (i % 3 ? 132 : 140)), i % 3 ? 4 : 8); }
    for (let i = 0; i < 4; i++) { const q = i * TAU / 4 - Math.PI / 2; dyeText(['12', '3', '6', '9'][i], Math.cos(q) * 96, 22 + Math.sin(q) * 96, '400 34px LIL', P.indigo); }
    const spin = tRing; const ah = -Math.PI / 2 + .9 + spin * TAU * 1.0, am = -Math.PI / 2 + 2.2 + spin * TAU * 4;
    keyS(lineP(0, 20, Math.cos(ah) * 62, 20 + Math.sin(ah) * 62), 11); keyS(lineP(0, 20, Math.cos(am) * 96, 20 + Math.sin(am) * 96), 7);
    keyF(circ(0, 20, 12)); dye(circ(0, 20, 5), P.red);
  });
}
function eyeMotif(kIris, open = 1, col = P.indigo, col2 = P.turq, w = 170, h = 82, lash = true) {
  const hh = Math.max(4, h * open);
  waxDye(almondP(0, 0, w, hh), P.wax, 1, 0, 0, 1, 9);
  D.save(); K.save(); for (const c of [D, K]) { c.beginPath(); almondP(0, 0, w, hh)(c); c.clip(); }
  waxDye(circ(0, 0, h * 1.05), col2, kIris, 0, 0, h * 1.2, 6); dye(circ(0, 0, h * .62), col, kIris); keyF(circ(0, 0, h * .34));
  dye(circ(-h * .32, -h * .3, h * .17), P.white);
  D.restore(); K.restore();
  keyS(almondP(0, 0, w, hh), 9);
  if (lash) for (let i = -3; i <= 3; i++) { const x = i * w * .24, y = -hh * 1.5 * (1 - (i * i) / 16) - 6; keyS(lineP(x, y + 6, x + i * 9, y - 30), 6); }
}
function bigLeaf(x, y, L, wdt, a, col, k, vein = true) {
  tf(x, y, a, 1, () => { waxDye(leafP(0, 0, L, wdt, 0), col, k, L * .2, 0, L * 1.1, 7); if (vein) { keyS(lineP(6, 0, L * .92, 0), 4); for (let i = 1; i < 6; i++) { const px = L * i / 6.3; keyS(lineP(px, 0, px + L * .1, -wdt * .62 * Math.sin(Math.PI * i / 6.3)), 3); keyS(lineP(px, 0, px + L * .1, wdt * .62 * Math.sin(Math.PI * i / 6.3)), 3); } } });
}
function crown(k, kJ) {
  waxDye(crownP(0, 0, 1.9), P.saffron, k, 0, 40, 260, 9);
  waxDye(rrectP(-178, 78, 356, 50, 12), P.saffronD, k, 0, 100, 220, 7);
  for (let i = -2; i <= 2; i++) motif(i % 2 ? circ(i * 66, 103, 13) : diamondP(i * 66, 103, 18), [P.red, P.turq, P.fuchsia, P.turq, P.red][i + 2], 4);
  for (const [x, y] of [[-190, -95], [0, -133], [190, -95]]) waxDye(circ(x, y, 22), P.fuchsia, kJ, x, y, 30, 5);
  keyS(c => { c.moveTo(-120, 40); c.quadraticCurveTo(0, 0, 120, 40); }, 4);
}
function gem(k, s = 1) {
  const o = poly([-120 * s, -40 * s, -70 * s, -100 * s, 70 * s, -100 * s, 120 * s, -40 * s, 0, 120 * s]);
  waxDye(o, P.turq, k, 0, 0, 180 * s, 8);
  dye(poly([-70 * s, -100 * s, -30 * s, -40 * s, -120 * s, -40 * s]), P.sky, k); dye(poly([70 * s, -100 * s, 30 * s, -40 * s, 120 * s, -40 * s]), P.turqD, k);
  dye(poly([-30 * s, -40 * s, 30 * s, -40 * s, 0, 120 * s]), P.sky, k * .8);
  keyS(c => { c.moveTo(-120 * s, -40 * s); c.lineTo(120 * s, -40 * s); c.moveTo(-70 * s, -100 * s); c.lineTo(-30 * s, -40 * s); c.lineTo(0, 120 * s); c.lineTo(30 * s, -40 * s); c.lineTo(70 * s, -100 * s); c.moveTo(-30 * s, -40 * s); c.lineTo(0, -100 * s); c.lineTo(30 * s, -40 * s); }, 4);
}
function hourglass(k, fill) {
  for (const y of [-200, 182]) waxDye(rrectP(-130, y, 260, 22, 8), P.cocoa, 1, 0, 0, 1, 4);
  for (const sx of [-1, 1]) waxDye(rrectP(sx * 112 - 9, -180, 18, 362, 6), P.saffronD, 1, 0, 0, 1, 4);
  const glass = c => { c.moveTo(-90, -178); c.lineTo(90, -178); c.bezierCurveTo(90, -70, 16, -30, 14, 0); c.bezierCurveTo(16, 30, 90, 70, 90, 180); c.lineTo(-90, 180); c.bezierCurveTo(-90, 70, -16, 30, -14, 0); c.bezierCurveTo(-16, -30, -90, -70, -90, -178); c.closePath(); };
  dye(glass, P.white); D.save(); K.save(); for (const c of [D, K]) { c.beginPath(); glass(c); c.clip(); }
  const topY = -150 + 140 * fill, botY = 178 - 150 * fill;
  waxDye(poly([-100, topY, 100, topY, 0, 0]), P.saffron, k, 0, -80, 200, 4);
  waxDye(c => { c.moveTo(-100, 182); c.lineTo(-100, botY + 40); c.quadraticCurveTo(0, botY - 40, 100, botY + 40); c.lineTo(100, 182); c.closePath(); }, P.saffron, k, 0, 120, 200, 4);
  if (k > 0 && fill < .98) dye(rect(-3, 0, 6, botY - 0), P.saffronD, k);
  D.restore(); K.restore(); keyS(glass, 7);
}
function balance(k, tip) {
  waxDye(poly([-14, -150, 14, -150, 18, 170, -18, 170]), P.saffronD, 1, 0, 0, 1, 6); waxDye(rrectP(-90, 160, 180, 30, 10), P.saffronD, 1, 0, 0, 1, 6);
  tf(0, -140, -tip * .22, 1, () => {
    waxDye(rrectP(-170, -10, 340, 20, 8), P.saffron, k, 0, 0, 200, 6);
    for (const sx of [-1, 1]) tf(sx * 160, 0, tip * .22, 1, () => { keyS(lineP(0, 0, -60, 110), 3); keyS(lineP(0, 0, 60, 110), 3);
      waxDye(c => { c.moveTo(-72, 110); c.quadraticCurveTo(0, 150, 72, 110); c.closePath(); }, P.saffron, k, 0, 110, 90, 6);
      if (sx < 0) waxDye(heartP(0, 74, 40), P.fuchsia, k, 0, 74, 60, 5); else for (let i = 0; i < 3; i++) waxDye(ell(0, 98 - i * 14, 40, 11), P.saffronD, k, 0, 90, 60, 4); });
  });
  keyF(circ(0, -140, 12));
}
function handbag(k, label) {
  waxDye(c => { c.moveTo(-110, -70); c.bezierCurveTo(-110, -190, 110, -190, 110, -70); c.lineTo(84, -70); c.bezierCurveTo(84, -156, -84, -156, -84, -70); c.closePath(); }, P.saffronD, k, 0, -120, 160, 7);
  waxDye(c => { c.moveTo(-200, -70); c.lineTo(200, -70); c.lineTo(230, 170); c.quadraticCurveTo(230, 190, 210, 190); c.lineTo(-210, 190); c.quadraticCurveTo(-230, 190, -230, 170); c.closePath(); }, P.fuchsia, k, -100, 0, 360, 9);
  waxDye(c => { c.moveTo(-204, -70); c.lineTo(204, -70); c.lineTo(190, 20); c.lineTo(-190, 20); c.closePath(); }, P.fuchsiaD, k, 0, -30, 260, 7);
  waxDye(rrectP(-34, -6, 68, 50, 8), P.saffron, k, 0, 20, 60, 5); keyF(circ(0, 22, 7));
  for (let i = -6; i <= 6; i++) keyF(circ(i * 30, 160, 3));
  if (label) { tf(140, 70, .16, 1, () => { motif(rrectP(-70, -30, 140, 60, 10), P.wax, 4); dyeText(label, 0, 2, '400 30px LIL', P.indigo); }); keyS(c => { c.moveTo(150, 36); c.quadraticCurveTo(170, 0, 176, -40); }, 3); }
}
function wingedCoin(k, flap) {
  for (const sx of [-1, 1]) tf(sx * 40, -6, sx * flap * .5, 1, () => { for (let i = 0; i < 3; i++) waxDye(leafP(0, -i * 14, 80 - i * 14, 18, sx > 0 ? -.35 - i * .2 : Math.PI + .35 + i * .2), P.white, k, 0, 0, 60, 4); });
  waxDye(circ(0, 0, 50), P.saffron, k, 0, 0, 60, 6); keyS(circ(0, 0, 38), 3); dyeText('$', 0, 3, '400 46px SHR', P.saffronD);
}
function flames(k, t, big = 1) {
  const fl = i => 1 + .08 * Math.sin(t * 13 + i * 2) + .05 * Math.sin(t * 21 + i);
  [[-150, 30, 150, P.red, -.15], [150, 40, 160, P.red, .12], [0, 60, 240, P.orange, 0], [-70, 70, 150, P.saffron, -.08], [80, 70, 140, P.saffron, .1], [0, 90, 110, P.wax, 0]].forEach(([x, y, s, col, l], i) =>
    waxDye(flameP(x, y, s * big * fl(i), l + .05 * Math.sin(t * 9 + i)), col, k, x, y - 80, 300, 7));
}
function furnace(k, glow) {
  waxDye(c => { c.moveTo(-230, 160); c.lineTo(-230, -20); c.bezierCurveTo(-230, -230, 230, -230, 230, -20); c.lineTo(230, 160); c.closePath(); }, P.orange, k, 0, 0, 340, 9);
  for (let j = 0; j < 5; j++) for (let i = -3; i <= 3; i++) { const y = 140 - j * 46, x = i * 70 + (j & 1) * 35; if (Math.abs(x) < 210 - j * 8) keyS(rrectP(x - 30, y - 18, 60, 36, 6), 3); }
  waxDye(c => { c.moveTo(-110, 160); c.lineTo(-110, 40); c.arc(0, 40, 110, Math.PI, 0); c.lineTo(110, 160); c.closePath(); }, mixHex(P.saffron, P.red, .3), glow, 0, 120, 200, 7);
  waxDye(rrectP(-260, 150, 520, 34, 8), P.cocoa, 1, 0, 0, 1, 4);
}
function car(k, kLight, wheel) {
  const body = c => { c.moveTo(-250, 60); c.lineTo(-250, 0); c.quadraticCurveTo(-246, -30, -200, -36); c.lineTo(-120, -44); c.quadraticCurveTo(-80, -120, 0, -124); c.lineTo(80, -124); c.quadraticCurveTo(140, -120, 170, -44); c.lineTo(230, -34); c.quadraticCurveTo(262, -20, 262, 20); c.lineTo(262, 60); c.closePath(); };
  waxDye(body, P.fuchsia, k, -60, -20, 380, 9);
  waxDye(poly([-100, -46, -66, -106, -4, -110, -4, -46]), P.sky, k, -50, -80, 120, 6); waxDye(poly([16, -46, 16, -110, 80, -110, 140, -46]), P.sky, k, 70, -80, 120, 6);
  keyS(lineP(-240, 6, 250, 6), 4); dye(rect(-240, 20, 490, 12), P.saffron, k);
  for (const x of [-150, 160]) { tf(x, 64, wheel, 1, () => { motif(circ(0, 0, 54), P.cocoa, 0); dye(circ(0, 0, 30), P.waxD); for (let i = 0; i < 6; i++) keyS(lineP(0, 0, Math.cos(i) * 28, Math.sin(i) * 28), 4); }); }
  waxDye(circ(250, -6, 16), P.saffron, kLight, 250, -6, 20, 4);
}
function bumperCar(col, k, s = 1) {
  tf(0, 0, 0, s, () => {
    keyS(lineP(-60, -40, -60, -330), 7); motif(circ(-60, -340, 12), P.red, 4);
    waxDye(rrectP(-210, -10, 420, 150, 70), P.cocoa, 1, 0, 0, 1, 4);
    waxDye(c => { c.moveTo(-180, 20); c.bezierCurveTo(-190, -110, -60, -110, -40, -40); c.lineTo(150, -40); c.quadraticCurveTo(200, -30, 190, 40); c.lineTo(160, 110); c.lineTo(-170, 110); c.closePath(); }, col, k, 0, 0, 300, 8);
    waxDye(ell(-110, -50, 60, 26), P.white, 1, 0, 0, 1, 5); keyS(c => { c.moveTo(60, -40); c.lineTo(96, -96); }, 8); motif(ell(100, -104, 34, 12, -.4), P.cocoa, 0);
    for (let i = -4; i <= 4; i++) dye(circ(i * 40, 70, 9), P.saffron, k);
  });
}
function shekere(k, t, shake) {
  tf(0, 0, shake * .22 * Math.sin(t * 34), 1, () => {
    waxDye(rrectP(-34, -260, 68, 130, 26), P.saffronD, k, 0, -200, 120, 7);
    const g = c => { c.moveTo(0, -150); c.bezierCurveTo(200, -140, 230, 160, 0, 200); c.bezierCurveTo(-230, 160, -200, -140, 0, -150); c.closePath(); };
    waxDye(g, P.orange, k, -40, 0, 300, 9);
    D.save(); K.save(); for (const c of [D, K]) { c.beginPath(); g(c); c.clip(); }
    for (let j = -4; j <= 5; j++) for (let i = -5; i <= 5; i++) { const x = i * 42 + (j & 1) * 21 + Math.sin(t * 40) * shake * 4, y = j * 36; keyS(lineP(x, y, x + 21, y + 36), 2.5); keyS(lineP(x, y, x - 21, y + 36), 2.5); motif(circ(x, y, 8), [P.wax, P.turq, P.saffron][pmod(i + j, 3)], 3); }
    D.restore(); K.restore();
  });
}
function phone(k, t, vib) {
  tf(vib * 7 * Math.sin(t * 90), 0, vib * .04 * Math.sin(t * 71), 1, () => {
    waxDye(rrectP(-130, -250, 260, 500, 40), P.cocoa, 1, 0, 0, 1, 5); waxDye(rrectP(-110, -220, 220, 440, 22), P.indigo, k, 0, -40, 320, 4);
    waxDye(heartP(0, -30, 56), P.fuchsia, k, 0, -30, 90, 5);
    for (let i = 0; i < 3; i++) motif(rrectP(-80, 70 + i * 40, 160 - i * 30, 22, 10), P.indigoL, 3);
    keyF(rrectP(-30, -236, 60, 8, 4), P.waxD);
  });
  if (vib > 0) for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) keyS(arcP(sx * 120, 0, 60 + i * 34, sx > 0 ? -.55 : Math.PI - .55, sx > 0 ? .55 : Math.PI + .55), 7, P.cocoa, clamp(vib * 2));
}
function hug(k, close) {
  waxDye(heartP(0, 0, 210), P.fuchsia, k, 0, 0, 330, 10); waxDye(heartP(0, 6, 150), P.red, k, 0, 0, 240, 5); dye(ell(-80, -70, 40, 22, -.6), P.pink, k * .9);
  for (const sx of [-1, 1]) tf(sx * lerp(150, 0, close), 0, 0, [sx, 1], () => {
    const sleeve = c => { c.moveTo(-560, 760); c.bezierCurveTo(-520, 420, -420, 200, -330, 120); c.lineTo(-250, 190); c.bezierCurveTo(-330, 280, -400, 470, -420, 760); c.closePath(); };
    waxDye(sleeve, P.saffron, k, -400, 400, 420, 8);
    for (let i = 0; i < 4; i++) { const y = 470 + i * 60, x0 = -540 + i * 8; dye(poly([x0 + 4, y, x0 + 128 - i * 4, y - 14, x0 + 124 - i * 4, y + 12, x0 + 2, y + 26]), [P.leaf, P.wax, P.red, P.indigo][i], k); }
    tf(-262, 70, -.62, 1, () => { waxDye(c => { c.moveTo(-70, 60); c.bezierCurveTo(-90, -40, -60, -130, 0, -132); c.bezierCurveTo(60, -130, 84, -40, 66, 60); c.quadraticCurveTo(0, 96, -70, 60); c.closePath(); }, P.saffronD, k, 0, 0, 160, 8);
      waxDye(ell(70, 20, 26, 56, .55), P.saffronD, k, 70, 20, 70, 7);
      for (const x of [-34, 0, 34]) keyS(lineP(x, -128 + Math.abs(x) * .3, x * .9, -70), 4); });
    keyS(c => { c.moveTo(-330, 120); c.lineTo(-250, 190); }, 6);
  });
}
function stork(k, kBundle, t) {
  const fl = Math.sin(t * 9) * .3;
  tf(0, 0, 0, 1, () => {
    for (const sx of [-1, 1]) tf(-20, -30, (sx < 0 ? -1 : 1) * (.2 + fl), 1, () => waxDye(c => { c.moveTo(0, 0); c.bezierCurveTo(sx * 100, -160, sx * 260, -150, sx * 300, -120); c.bezierCurveTo(sx * 230, -70, sx * 140, -20, 0, 20); c.closePath(); }, sx < 0 ? P.waxD : P.white, k, 0, -60, 260, 7));
    waxDye(ell(-20, 0, 150, 60, -.12), P.white, k, 0, 0, 200, 8);
    waxDye(poly([-170, 10, -250, 50, -160, 40]), P.cocoa, 1, 0, 0, 1, 4);
    waxDye(c => { c.moveTo(100, -30); c.bezierCurveTo(170, -60, 150, -150, 200, -170); c.lineTo(214, -150); c.bezierCurveTo(176, -130, 196, -50, 116, 0); c.closePath(); }, P.white, k, 150, -100, 160, 7);
    waxDye(circ(210, -170, 30), P.white, k, 210, -170, 40, 7); keyF(circ(220, -178, 5));
    waxDye(poly([230, -178, 330, -150, 232, -160]), P.orange, k, 260, -160, 80, 5);
  });
  // bylt i næbbet
  const sw = .14 * Math.sin(t * 4.2);
  tf(318, -152, sw, 1, () => { keyS(lineP(0, 0, -10, 60), 4); keyS(lineP(0, 0, 20, 60), 4);
    waxDye(c => { c.moveTo(-60, 60); c.lineTo(70, 60); c.bezierCurveTo(80, 170, -70, 170, -60, 60); c.closePath(); }, P.pink, kBundle, 0, 110, 130, 7);
    waxDye(circ(4, 88, 26), P.wax, 1, 0, 0, 1, 5); for (let i = 0; i < 3; i++) dye(circ(-30 + i * 30, 140, 6), P.fuchsia, kBundle); });
}
function footprint(k, col, flip = 1) {
  tf(0, 0, 0, [flip, 1], () => { waxDye(c => { c.moveTo(2, -74); c.bezierCurveTo(42, -76, 52, -22, 38, 8); c.bezierCurveTo(28, 30, 30, 48, 26, 66); c.bezierCurveTo(20, 94, -26, 94, -28, 64); c.bezierCurveTo(-30, 40, -14, 22, -24, 0); c.bezierCurveTo(-38, -30, -38, -72, 2, -74); c.closePath(); }, col, k, 0, 0, 100, 6);
    [[-20, -100, 12], [2, -110, 10], [21, -106, 8.5], [36, -96, 7], [46, -82, 6]].forEach(([x, y, r]) => waxDye(circ(x, y, r), col, k, 0, -60, 100, 4)); });
}
function sweet(k, open) {
  const sp = open * 26;
  for (const sx of [-1, 1]) tf(sx * sp, 0, sx * open * .3, 1, () => waxDye(c => { c.moveTo(sx * 60, -10); c.lineTo(sx * 150, -60); c.quadraticCurveTo(sx * 130, 0, sx * 150, 60); c.lineTo(sx * 60, 10); c.closePath(); }, P.turq, k, sx * 100, 0, 120, 7));
  waxDye(ell(0, 0, 90, 66), open > .3 ? P.red : P.turq, k, 0, 0, 120, 8);
  if (open > .3) { for (let i = 0; i < 4; i++) keyS(arcP(0, 0, 40 + i * 10, i, i + 1.6), 4, P.wax); dye(ell(-30, -24, 18, 9, -.4), P.white, (open - .3) / .7); }
  else for (let i = -2; i <= 2; i++) keyS(lineP(i * 26 - 14, -60, i * 26 + 14, 60), 4);
}
function bottle(k, label) {
  const b = c => { c.moveTo(-26, -260); c.lineTo(26, -260); c.lineTo(26, -140); c.bezierCurveTo(90, -120, 100, -60, 100, 0); c.lineTo(100, 200); c.quadraticCurveTo(100, 220, 80, 220); c.lineTo(-80, 220); c.quadraticCurveTo(-100, 220, -100, 200); c.lineTo(-100, 0); c.bezierCurveTo(-100, -60, -90, -120, -26, -140); c.closePath(); };
  waxDye(b, P.saffronD, k, 0, 60, 300, 9);
  dye(rect(-100, -10, 200, 200), mixHex(P.saffronD, P.orange, .45), k * .5);
  waxDye(rrectP(-28, -290, 56, 40, 8), P.red, k, 0, -270, 50, 5);
  motif(rrectP(-80, 40, 160, 110, 12), P.wax, 5); if (label) dyeText(label, 0, 96, '400 40px LIL', P.indigo); keyS(rrectP(-70, 50, 140, 90, 8), 2);
  dye(rect(-70, -100, 14, 280), P.white, .35 * k);
}
function glass(k, tilt, fill = .55) {
  tf(0, 0, tilt, 1, () => { const g = poly([-60, -120, 60, -120, 44, 110, -44, 110]);
    dye(g, P.white); D.save(); D.beginPath(); g(D); D.clip(); waxDye(rect(-70, 110 - 230 * fill, 140, 240), P.saffron, k, 0, 60, 160, 0); for (let i = 0; i < 5; i++) dye(circ(-26 + i * 13, 60 - i * 22, 5), P.white, k); D.restore(); keyS(g, 7); keyS(lineP(-46, 90, 46, 90), 3); });
}
function teapot(k, kHandle, steam, t) {
  waxDye(c => { c.moveTo(150, 0); c.bezierCurveTo(200, 10, 230, -60, 290, -110); c.lineTo(304, -96); c.bezierCurveTo(260, -40, 240, 70, 150, 80); c.closePath(); }, P.turq, k, 200, -30, 180, 7);
  waxDye(c => { c.moveTo(-150, -40); c.bezierCurveTo(-260, -60, -280, 100, -150, 110); c.lineTo(-150, 80); c.bezierCurveTo(-240, 70, -230, -20, -150, -10); c.closePath(); }, P.red, kHandle, -230, 30, 160, 7);
  waxDye(ell(0, 30, 180, 130), P.turq, k, -40, 0, 260, 9);
  waxDye(c => { c.moveTo(-110, -70); c.quadraticCurveTo(0, -170, 110, -70); c.closePath(); }, P.turqD, k, 0, -90, 140, 7); motif(circ(0, -140, 18), P.saffron, 5);
  repeatLocal(-180, -20, 360, 120, 60, (x, y) => motif(circ(x + ((y / 60) & 1) * 30, y, 12), P.wax, 3));
  keyS(c => { c.moveTo(-170, 60); c.quadraticCurveTo(0, 110, 170, 60); }, 4); keyS(c => { c.moveTo(-176, -10); c.quadraticCurveTo(0, 40, 176, -10); }, 4);
  if (steam > 0) for (let i = 0; i < 3; i++) keyS(c => { const x0 = 290 + i * 26, y0 = -130; c.moveTo(x0, y0); for (let y = 0; y < 150; y += 10) c.lineTo(x0 + 16 * Math.sin(y / 24 + t * 8 + i), y0 - y); }, 5, P.wax, steam);
}
function bird(k, col, angry, t, i = 0) {
  const puff = 1 + .18 * angry;
  tf(0, 0, 0, puff, () => {
    waxDye(poly([-80, 10, -150, -20, -140, 30]), col, k, -110, 10, 80, 5);
    waxDye(ell(0, 0, 90, 64), col, k, -20, 0, 140, 8);
    waxDye(circ(70, -50, 48), col, k, 70, -50, 60, 8);
    waxDye(c => { c.moveTo(-40, -10); c.quadraticCurveTo(10, 60, 60, 0); c.quadraticCurveTo(10, 20, -40, -10); c.closePath(); }, mixHex(col, P.cocoa, .25), k, 0, 10, 90, 5);
    waxDye(poly([112, -56, 150, -44, 112, -36]), P.saffron, 1, 0, 0, 1, 4);
    keyF(circ(82, -58, 8));
    if (angry > 0) { keyS(lineP(62, -84, 100, -70), 7, P.cocoa, angry); for (let q = 0; q < 3; q++) keyS(c => { const x0 = 60 + q * 22, y0 = -110; c.moveTo(x0, y0); c.quadraticCurveTo(x0 + 12, y0 - 20, x0, y0 - 40); }, 4, P.cocoa, angry * (.5 + .5 * Math.sin(t * 20 + q))); }
    keyS(lineP(-10, 60, -16, 96), 5); keyS(lineP(20, 60, 24, 96), 5);
  });
}
