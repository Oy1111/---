// ============ fotogram-silhuetter (tegnes i maskens R-kanal = hvidt i printet) ============
// unblock: huller i en silhuet (R -> 0, belægning/tekst-flag bevares)
function unblock(L, fn) { mctx.save(); localT(mctx, L); mctx.globalCompositeOperation = 'darken'; mctx.fillStyle = 'rgb(0,255,255)'; mctx.strokeStyle = 'rgb(0,255,255)'; mctx.lineCap = 'round'; mctx.lineJoin = 'round'; fn(mctx); mctx.restore(); }
// mælkebøtte-fnug: frø med næb + skærm af fine hår. off(i) -> [dx, dy, a] forskydning pr. frø (vind)
function dandelion(L, x, y, R, off = () => [0, 0, 0], v = 1) {
  block(L, c => {
    c.lineWidth = 7; c.beginPath(); c.moveTo(x, y + 18); c.bezierCurveTo(x - 10, y + 160, x - 60, y + 260, x - 40, y + 420); c.stroke(); // stilk
    c.beginPath(); c.arc(x, y, 16, 0, TAU); c.fill();
  }, v);
  const N = 70;
  for (let i = 0; i < N; i++) {
    const a = i / N * TAU + rnd(i) * .08, r0 = 16, r1 = R * (.82 + .18 * rnd(i + 3)), [dx, dy, da] = off(i);
    if (dx === null) continue;
    const bx = x + Math.cos(a) * r0 + dx, by = y + Math.sin(a) * r0 + dy, a2 = a + da, tx = bx + Math.cos(a2) * (r1 - r0), ty = by + Math.sin(a2) * (r1 - r0);
    block(L, c => {
      c.lineWidth = 2.2; c.beginPath(); c.moveTo(bx, by); c.lineTo(tx, ty); c.stroke();
      c.lineWidth = 1.2; for (let k = -5; k <= 5; k++) { const b2 = a2 + k * .17; c.beginPath(); c.moveTo(tx, ty); c.lineTo(tx + Math.cos(b2) * R * .2, ty + Math.sin(b2) * R * .2); c.stroke(); }
    }, .85 * v);
  }
}
// græsstrå
function grass(L, x, y, h, bend, w = 16, v = .95) {
  block(L, c => { c.beginPath(); c.moveTo(x - w / 2, y); c.quadraticCurveTo(x + bend * .5, y - h * .55, x + bend, y - h); c.quadraticCurveTo(x + bend * .5 + w * .2, y - h * .5, x + w / 2, y); c.closePath(); c.fill(); }, v);
}
// skosål (sneaker) med mønster: fyldt sål, mønster-huller via unblock
function sole(L, x, y, s, a) {
  const Ls = sub(L, x, y, a, s);
  const out = c => { c.beginPath(); c.moveTo(0, -150); c.bezierCurveTo(62, -150, 74, -60, 62, 0); c.bezierCurveTo(52, 50, 52, 90, 56, 120); c.bezierCurveTo(60, 165, 30, 175, 0, 175); c.bezierCurveTo(-34, 175, -54, 160, -50, 120); c.bezierCurveTo(-46, 80, -60, 40, -62, -10); c.bezierCurveTo(-66, -90, -52, -150, 0, -150); c.closePath(); };
  block(Ls, c => { out(c); c.fill(); });
  unblock(Ls, c => { c.lineWidth = 5; for (let k = -6; k <= 6; k++) { const yy = k * 22; c.beginPath(); c.moveTo(-44, yy - 6); c.lineTo(0, yy + 6); c.lineTo(44, yy - 6); c.stroke(); } c.beginPath(); c.ellipse(0, 128, 26, 26, 0, 0, TAU); c.stroke(); });
}
// saksefælde (stiliseret): to kæber med tænder (open 0..1), bundplade, fjedre, kæde
function trap(L, x, y, R, open) {
  const Lt = sub(L, x, y);
  block(Lt, c => {
    c.lineWidth = 16; c.beginPath(); c.moveTo(-R * 1.55, 0); c.lineTo(R * 1.55, 0); c.stroke(); // akse/fjedre
    for (const sx of [-1, 1]) { c.lineWidth = 14; c.beginPath(); c.moveTo(sx * R * 1.0, 0); c.bezierCurveTo(sx * R * 1.5, -R * .25, sx * R * 1.75, R * .25, sx * R * 1.55, 0); c.stroke(); c.beginPath(); c.arc(sx * R * 1.6, 0, 18, 0, TAU); c.fill(); }
    c.beginPath(); c.arc(0, 0, R * .26, 0, TAU); c.fill(); // pedal
    c.lineWidth = 9; for (let k = 0; k < 7; k++) { c.beginPath(); c.ellipse(0, R * .3 + k * 30, 11, 17, 0, 0, TAU); c.stroke(); } // kæde
  });
  // kæberne: halvcirkler der folder sammen (open=1 fladt åben, 0 = lukket -> smal ellipse)
  const ry = R * (.16 + .84 * open);
  block(Lt, c => {
    c.lineWidth = 15; c.beginPath(); c.ellipse(0, 0, R, ry, 0, Math.PI, TAU); c.stroke(); c.beginPath(); c.ellipse(0, 0, R, ry, 0, 0, Math.PI); c.stroke();
    for (let k = 1; k < 12; k++) { const a = Math.PI + k / 12 * Math.PI, px = Math.cos(a) * R, py = Math.sin(a) * ry, nx = -Math.cos(a), ny = -Math.sin(a) * ry / R; c.beginPath(); c.moveTo(px + ny * 9, py - nx * 9); c.lineTo(px + nx * 34, py + ny * 34); c.lineTo(px - ny * 9, py + nx * 9); c.fill(); }
    for (let k = 1; k < 12; k++) { const a = k / 12 * Math.PI, px = Math.cos(a) * R, py = Math.sin(a) * ry, nx = -Math.cos(a), ny = -Math.sin(a) * ry / R; c.beginPath(); c.moveTo(px + ny * 9, py - nx * 9); c.lineTo(px + nx * 34, py + ny * 34); c.lineTo(px - ny * 9, py + nx * 9); c.fill(); }
  });
}
// roset-medalje med bånd og "1"
function rosette(L, x, y, R) {
  const Lr = sub(L, x, y);
  block(Lr, c => {
    for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * R * .18, R * .4); c.lineTo(sx * R * .62, R * 2.1); c.lineTo(sx * R * .42, R * 1.92); c.lineTo(sx * R * .3, R * 2.16); c.lineTo(-sx * R * .12, R * .5); c.closePath(); c.fill(); }
    c.beginPath(); for (let k = 0; k <= 48; k++) { const a = k / 48 * TAU, rr2 = R * (1 + .1 * (k % 2)); k ? c.lineTo(Math.cos(a) * rr2, Math.sin(a) * rr2) : c.moveTo(Math.cos(a) * rr2, Math.sin(a) * rr2); } c.fill();
  }, .9);
  unblock(Lr, c => { c.lineWidth = 4; c.beginPath(); c.arc(0, 0, R * .78, 0, TAU); c.stroke(); for (let k = 0; k < 24; k++) { const a = k / 24 * TAU; c.beginPath(); c.moveTo(Math.cos(a) * R * .82, Math.sin(a) * R * .82); c.lineTo(Math.cos(a) * R * .97, Math.sin(a) * R * .97); c.stroke(); } });
  unblock(Lr, c => { c.font = `italic 900 ${R * 1.1}px FR9I`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('1', 0, R * .06); });
}
// stopur (fotogram): kasse, krone, skive med streger, viser i vinkel ang
function stopwatchPrint(L, x, y, R, ang) {
  const Ls = sub(L, x, y);
  block(Ls, c => { c.beginPath(); c.arc(0, 0, R, 0, TAU); c.fill(); c.fillRect(-R * .14, -R * 1.32, R * .28, R * .34); c.beginPath(); c.arc(0, -R * 1.4, R * .2, 0, TAU); c.fill(); c.fillRect(R * .62, -R * 1.0, R * .2, R * .26); });
  unblock(Ls, c => { c.lineWidth = 5; c.beginPath(); c.arc(0, 0, R * .86, 0, TAU); c.stroke(); for (let k = 0; k < 60; k++) { const a = k / 60 * TAU, l = k % 5 ? .08 : .17; c.lineWidth = k % 5 ? 3 : 6; c.beginPath(); c.moveTo(Math.cos(a) * R * .8, Math.sin(a) * R * .8); c.lineTo(Math.cos(a) * R * (.8 - l), Math.sin(a) * R * (.8 - l)); c.stroke(); }
    c.lineWidth = 8; c.beginPath(); c.moveTo(-Math.cos(ang - Math.PI / 2) * R * .14, -Math.sin(ang - Math.PI / 2) * R * .14); c.lineTo(Math.cos(ang - Math.PI / 2) * R * .7, Math.sin(ang - Math.PI / 2) * R * .7); c.stroke(); c.beginPath(); c.arc(0, 0, 12, 0, TAU); c.fill(); });
}
// ---------- globus (ortografisk) med kontinenter + gradnet ----------
const CONT = {
  africa: [-17, 21, -16, 12, -8, 4, 6, 4, 9, -1, 12, -6, 13, -17, 18, -34, 26, -34, 33, -26, 40, -15, 40, -4, 51, 11, 43, 12, 33, 28, 30, 31, 20, 32, 10, 37, -6, 36, -10, 29],
  europe: [-9, 37, -9, 43, -1, 46, -4, 48, 2, 51, 8, 54, 8, 57, 12, 56, 10, 59, 5, 62, 14, 67, 25, 71, 31, 70, 40, 67, 60, 68, 60, 55, 50, 45, 40, 41, 28, 41, 26, 38, 22, 37, 15, 40, 12, 44, 8, 44, 3, 43, -1, 37],
  britain: [-5, 50, 1, 51, 2, 53, -3, 56, -5, 58, -6, 55, -3, 54, -5, 52],
  asia: [40, 41, 50, 45, 60, 55, 60, 68, 90, 75, 140, 72, 180, 66, 170, 55, 140, 45, 122, 30, 110, 20, 100, 8, 95, 20, 88, 22, 80, 10, 73, 20, 62, 25, 52, 25, 48, 30, 36, 35],
  arabia: [35, 28, 43, 13, 52, 16, 57, 22, 52, 25, 48, 30, 36, 33],
  samerica: [-80, 10, -60, 10, -50, 0, -35, -7, -40, -22, -48, -28, -58, -38, -65, -55, -72, -50, -75, -40, -72, -20, -81, -5],
  namerica: [-168, 66, -140, 70, -95, 72, -80, 63, -60, 55, -55, 47, -70, 43, -76, 35, -81, 25, -97, 26, -97, 19, -87, 15, -80, 8, -92, 14, -105, 20, -110, 23, -117, 33, -124, 40, -125, 49, -135, 58, -150, 60],
  greenland: [-45, 60, -20, 70, -20, 82, -60, 82, -73, 77, -55, 70],
  australia: [114, -22, 122, -18, 132, -12, 142, -11, 146, -19, 153, -28, 150, -37, 140, -38, 130, -32, 115, -34],
  madagascar: [44, -25, 47, -25, 50, -15, 49, -12, 44, -17],
  iceland: [-24, 64, -14, 64, -13, 66, -22, 66.5],
};
function ortho(lon, lat, lon0, lat0, R) {
  const d = Math.PI / 180, l = (lon - lon0) * d, p = lat * d, p0 = lat0 * d;
  const x = Math.cos(p) * Math.sin(l), y = Math.cos(p0) * Math.sin(p) - Math.sin(p0) * Math.cos(p) * Math.cos(l), c = Math.sin(p0) * Math.sin(p) + Math.cos(p0) * Math.cos(p) * Math.cos(l);
  if (c < 0) { const k = 1 / Math.hypot(x, y); return [x * k * R, -y * k * R, c]; }
  return [x * R, -y * R, c];
}
function globePrint(L, x, y, R, lon0, lat0) {
  const Lg = sub(L, x, y);
  block(Lg, c => { c.lineWidth = 6; c.beginPath(); c.arc(0, 0, R, 0, TAU); c.stroke(); });
  block(Lg, c => { // gradnet
    c.lineWidth = 2.2;
    for (let lo = -180; lo < 180; lo += 30) { c.beginPath(); let st = false; for (let la = -90; la <= 90; la += 5) { const [px, py, cc] = ortho(lo, la, lon0, lat0, R); if (cc < 0) { st = false; continue; } st ? c.lineTo(px, py) : c.moveTo(px, py); st = true; } c.stroke(); }
    for (let la = -60; la <= 60; la += 30) { c.beginPath(); let st = false; for (let lo = -180; lo <= 180; lo += 5) { const [px, py, cc] = ortho(lo, la, lon0, lat0, R); if (cc < 0) { st = false; continue; } st ? c.lineTo(px, py) : c.moveTo(px, py); st = true; } c.stroke(); }
  }, .45);
  block(Lg, c => {
    for (const k in CONT) { const a = CONT[k]; c.beginPath(); for (let i = 0; i < a.length; i += 2) { const [px, py] = ortho(a[i], a[i + 1], lon0, lat0, R); i ? c.lineTo(px, py) : c.moveTo(px, py); } c.closePath(); c.fill(); }
  }, .95);
  // Danmark: en lille stjerne (hjem) - hul i Europa
  const [dx, dy, dc] = ortho(10, 56, lon0, lat0, R); if (dc > 0) unblock(Lg, c => fillP(c, starP(dx, dy, 22, 9)));
}
// stiplet rute (ellipse om globussen) frem til vinkel a1
function routePrint(L, x, y, rx, ry, rot, a0, a1, v = 1) {
  block(sub(L, x, y, rot), c => { c.lineWidth = 7; c.setLineDash([22, 16]); c.beginPath(); c.ellipse(0, 0, rx, ry, 0, a0, a1); c.stroke(); c.setLineDash([]); }, v);
}
// ---------- fuglebur med lille fugl; dør 0 = åben, 1 = lukket ----------
function cagePrint(L, x, y, w, h, door) {
  const Lc = sub(L, x, y);
  block(Lc, c => {
    c.lineWidth = 10; c.beginPath(); c.arc(0, -h / 2 - 30, 26, 0, TAU); c.stroke(); // krog
    c.fillRect(-w / 2 - 20, h / 2 - 10, w + 40, 34); c.fillRect(-w / 2 + 10, h / 2 + 24, w - 20, 16); // fod
    c.lineWidth = 6; const n = 11;
    for (let i = 0; i < n; i++) { const u = i / (n - 1) * 2 - 1, bx = u * w / 2; c.beginPath(); c.moveTo(bx, h / 2); c.lineTo(bx, -h * .12); c.quadraticCurveTo(bx * .98, -h / 2 + 4 - (1 - u * u) * 0, u * w * .05, -h / 2 + 4); c.stroke(); }
    c.lineWidth = 8; for (const yy of [-h * .12, h * .2, h / 2]) { c.beginPath(); c.moveTo(-w / 2, yy); c.lineTo(w / 2, yy); c.stroke(); }
    c.beginPath(); c.ellipse(0, -h * .12, w / 2, 26, 0, Math.PI, TAU); c.stroke();
    c.lineWidth = 7; c.beginPath(); c.moveTo(-w * .32, h * .08); c.lineTo(w * .25, h * .08); c.stroke(); // pind
  });
  // fugl på pinden
  block(sub(Lc, -20, h * .08 - 4), c => { c.beginPath(); c.moveTo(-60, -20); c.bezierCurveTo(-40, -70, 20, -80, 40, -48); c.lineTo(70, -46); c.lineTo(44, -34); c.bezierCurveTo(46, -10, 20, 4, -6, 2); c.lineTo(-60, 30); c.lineTo(-48, 0); c.closePath(); c.fill(); c.fillRect(-4, 0, 5, 14); c.fillRect(10, 0, 5, 14); });
  unblock(sub(Lc, -20, h * .08 - 4), c => { c.beginPath(); c.arc(28, -52, 5, 0, TAU); c.fill(); });
  // døren (svinger ind foran)
  const dw = w * .34, dh = h * .3, ang = (1 - door) * 1.3;
  block(sub(Lc, -dw / 2, h * .2), c => { c.rotate(-ang); c.lineWidth = 6; c.strokeRect(0, 0, dw, dh); for (let i = 1; i < 4; i++) { c.beginPath(); c.moveTo(dw * i / 4, 0); c.lineTo(dw * i / 4, dh); c.stroke(); } });
}
// ---------- skakbrikker (profil, liggende) ----------
function pieceProfile(c, kind, s) {
  // halv-profil (x = højde langs brikken, y = radius), spejles om aksen
  const P_ = kind === 'king'
    ? [[0, 70], [14, 70], [18, 58], [40, 52], [46, 40], [120, 26], [150, 34], [158, 30], [166, 40], [190, 44], [200, 30], [212, 12], [230, 12], [232, 26], [252, 26], [254, 12], [270, 0]]
    : [[0, 70], [14, 70], [18, 58], [40, 52], [46, 40], [118, 24], [146, 32], [154, 28], [162, 40], [186, 46], [200, 36], [204, 46], [212, 30], [216, 42], [224, 24], [232, 20], [242, 0]];
  c.beginPath(); P_.forEach(([a, b], i) => i ? c.lineTo(a * s, -b * s) : c.moveTo(a * s, -b * s)); for (let i = P_.length - 1; i >= 0; i--) c.lineTo(P_[i][0] * s, P_[i][1] * s); c.closePath();
}
function piecePrint(L, x, y, kind, s, a) { block(sub(L, x, y, a), c => { pieceProfile(c, kind, s); c.fill(); if (kind === 'queen') { c.beginPath(); c.arc(250 * s, 0, 12 * s, 0, TAU); c.fill(); } }); }
function boardPrint(L, x, y, n, sq) {
  block(sub(L, x, y), c => { for (let i = 0; i < n; i++) for (let j = 0; j < 2; j++) if ((i + j) % 2) c.fillRect(-n * sq / 2 + i * sq, -sq + j * sq, sq, sq); }, .55);
  block(sub(L, x, y), c => { c.lineWidth = 4; c.strokeRect(-n * sq / 2, -sq, n * sq, sq * 2); });
}
// ---------- laurbærkrans: blade med midterribbe ----------
function leafPath(c, len, wid) { c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(len * .3, -wid, len * .75, -wid * .9, len, 0); c.bezierCurveTo(len * .75, wid * .9, len * .3, wid, 0, 0); c.closePath(); }
function wreathLeaves(R) { const out = []; for (const sd of [-1, 1]) for (let i = 0; i < 9; i++) { const a = Math.PI / 2 + sd * (.35 + i * .26), px = Math.cos(a) * R, py = Math.sin(a) * R, tang = a + sd * Math.PI / 2; for (const o of [-1, 1]) out.push([px, py, tang + o * .55 * sd + (sd < 0 ? Math.PI : 0) * 0, 70 - i * 2.5, 24 - i * .6]); } return out; }
function wreathPrint(L, x, y, R) {
  const Lw = sub(L, x, y);
  block(Lw, c => { c.lineWidth = 6; for (const sd of [-1, 1]) { c.beginPath(); c.arc(0, 0, R, Math.PI / 2 + sd * .25, Math.PI / 2 + sd * 2.6, sd < 0); c.stroke(); } });
  for (const [px, py, a, len, wid] of wreathLeaves(R)) {
    const Ll = sub(Lw, px, py, a);
    block(Ll, c => { leafPath(c, len, wid); c.fill(); }, .92);
    unblock(Ll, c => { c.lineWidth = 2.5; c.beginPath(); c.moveTo(4, 0); c.lineTo(len - 6, 0); c.stroke(); c.lineWidth = 1.4; for (let k = 1; k < 5; k++) { c.beginPath(); c.moveTo(len * k / 5.5, 0); c.lineTo(len * k / 5.5 + 10, -wid * .5); c.moveTo(len * k / 5.5, 0); c.lineTo(len * k / 5.5 + 10, wid * .5); c.stroke(); } });
  }
}
// ---------- hendes profil (silhuet) med hårknude, løse lokker og blondekrave ----------
function womanProfile(c) {
  c.beginPath();
  c.moveTo(40, 260); c.bezierCurveTo(30, 200, 20, 160, 26, 120); // nakke bag
  c.bezierCurveTo(-10, 90, -40, 20, -30, -60); c.bezierCurveTo(-24, -140, 30, -190, 100, -186); // baghoved
  c.bezierCurveTo(150, -184, 186, -150, 196, -100); // isse/pande
  c.bezierCurveTo(200, -78, 196, -60, 204, -44); c.bezierCurveTo(214, -26, 232, -8, 226, 4); c.bezierCurveTo(220, 12, 208, 12, 210, 22); // næse
  c.bezierCurveTo(214, 30, 220, 34, 214, 42); c.bezierCurveTo(208, 48, 212, 54, 214, 60); c.bezierCurveTo(212, 70, 200, 72, 200, 80); // læber
  c.bezierCurveTo(198, 100, 186, 116, 160, 118); c.bezierCurveTo(140, 120, 130, 150, 128, 190); // hage/hals
  c.bezierCurveTo(126, 220, 140, 250, 160, 262); c.closePath();
}
function womanPrint(L, x, y, s, v = 1, lace = true) {
  const Lw = sub(L, x, y, 0, s);
  block(Lw, c => { womanProfile(c); c.fill(); c.beginPath(); c.arc(-10, -150, 62, 0, TAU); c.fill(); /* knude */ c.lineWidth = 3; for (let k = 0; k < 7; k++) { c.beginPath(); c.moveTo(-30 + k * 6, -100); c.bezierCurveTo(-60 - k * 4, -40 + k * 8, -40 - k * 3, 30, -70 - k * 5, 90 + k * 6); c.stroke(); } }, v);
  if (!lace) return;
  // blondekrave: halvbue med buede kanter og huller
  block(Lw, c => { c.beginPath(); c.moveTo(-60, 250); c.quadraticCurveTo(80, 180, 240, 250); for (let k = 0; k <= 12; k++) { const u = k / 12; c.quadraticCurveTo(lerp(240, -60, u) + 8, 300 + (k % 2) * 18, lerp(240, -60, u + 1 / 24), 290); } c.closePath(); c.fill(); }, .9);
  unblock(Lw, c => { for (let k = 0; k < 26; k++) { const u = k / 26, px = lerp(-40, 220, u), py = 262 + Math.sin(u * Math.PI) * -18 + (k % 2) * 12; c.beginPath(); c.arc(px, py, 5 + (k % 3), 0, TAU); c.fill(); } for (let k = 0; k < 9; k++) { const px = -30 + k * 30; c.beginPath(); c.arc(px, 284, 7, 0, TAU); c.fill(); } });
}
// ---------- fingeraftryk (kendetegnet): løkke-riller ----------
function fingerprintPrint(L, x, y, s, a) {
  block(sub(L, x, y, a, s), c => {
    c.save(); c.beginPath(); c.ellipse(0, 0, 100, 132, 0, 0, TAU); c.clip();
    c.lineWidth = 4.2; c.lineCap = 'round';
    for (let k = 0; k < 24; k++) {
      const rx = 7 + k * 6.4, ry = 10 + k * 7.6, cy = 18 - k * 1.2, gap = rnd(k * 7.1) * TAU, gl = .25 + rnd(k * 3.3) * .3;
      c.beginPath(); let first = true;
      for (let i = 0; i <= 90; i++) { const t = gap + gl + i / 90 * (TAU - gl), w = 1 + Math.sin(t * 5 + k) * .025 + (rnd(k * 50 + i) - .5) * .01;
        const px = Math.cos(t) * rx * w, py = cy + Math.sin(t) * ry * w * (Math.sin(t) > 0 ? 1.15 : 1);
        if (first) { c.moveTo(px, py); first = false; } else c.lineTo(px, py); }
      c.stroke();
    }
    c.restore();
  }, .92);
}
// ---------- bykort: gader, kanal, stiplet rute til et hjerte, kompasrose ----------
function mapPrint(L, w, h) {
  // byggeblokke (svag tone), gader (fri), en diagonal boulevard, en park og en kanal
  block(L, c => {
    for (let i = -7; i < 7; i++) for (let j = -7; j < 7; j++) {
      const x0 = j * 64 + 6 + (i % 2) * 8, y0 = i * 70 + 6;
      if (x0 < -w / 2 || x0 + 52 > w / 2 || y0 < -h / 2 || y0 + 58 > h / 2) continue;
      const r = rnd(i * 31 + j * 7);
      if (r < .1) continue; // pladser
      const nb = 2 + Math.floor(r * 3);
      for (let k = 0; k < nb; k++) { const bx = x0 + rnd(i * 5 + j * 11 + k) * 26, by = y0 + rnd(i * 13 + j * 3 + k * 7) * 30; c.fillRect(bx, by, 22 + rnd(k + i) * 20, 18 + rnd(k + j) * 22); }
    }
  }, .38);
  unblock(L, c => { c.lineWidth = 26; c.beginPath(); c.moveTo(-w / 2, h / 2 - 40); c.lineTo(w / 2, -h / 2 + 120); c.stroke(); c.beginPath(); c.arc(-150, -190, 70, 0, TAU); c.fill(); });
  block(L, c => { for (let k = 0; k < 26; k++) { c.beginPath(); c.arc(-150 + (rnd(k) - .5) * 110, -190 + (rnd(k + 9) - .5) * 110, 9 + rnd(k + 4) * 9, 0, TAU); c.fill(); } }, .55); // park: trækroner
  block(L, c => { c.lineWidth = 58; c.lineCap = 'butt'; c.beginPath(); c.moveTo(-w / 2, 60); c.bezierCurveTo(-100, -40, 60, 180, w / 2, 40); c.stroke(); }, .62); // kanal
  unblock(L, c => { c.lineWidth = 8; for (const bx of [-180, 120]) { c.beginPath(); c.moveTo(bx, -60); c.lineTo(bx + 10, 200); c.stroke(); } }); // broer
}
function compassRosePrint(L, x, y, R) {
  block(sub(L, x, y), c => { c.lineWidth = 4; c.beginPath(); c.arc(0, 0, R, 0, TAU); c.stroke(); fillP(c, starP(0, 0, R * .95, R * .2, 4, -Math.PI / 2)); fillP(c, starP(0, 0, R * .6, R * .14, 4, -Math.PI / 4)); c.font = `800 ${R * .45}px FR8`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('N', 0, -R * 1.3); });
}
const ROUTE = [[-260, 330], [-200, 250], [-120, 230], [-90, 150], [-10, 120], [40, 40], [20, -40], [90, -90], [170, -110], [190, -190], [150, -260]];
function routeDots(L, prog) {
  const pts = []; for (let i = 0; i < ROUTE.length - 1; i++) for (let k = 0; k < 6; k++) { const u = k / 6; pts.push([lerp(ROUTE[i][0], ROUTE[i + 1][0], u), lerp(ROUTE[i][1], ROUTE[i + 1][1], u)]); }
  const n = Math.floor(pts.length * clamp(prog));
  block(L, c => { for (let i = 0; i < n; i++) { c.beginPath(); c.arc(pts[i][0], pts[i][1], 7, 0, TAU); c.fill(); } });
}

// ---------- S9 · håndspejl: ovalt glas med ham selv (spejlvendt) ----------
function mirrorPrint(L, x, y, rx, ry) {
  block(sub(L, x, y), c => { c.lineWidth = 26; c.beginPath(); c.ellipse(0, 0, rx + 13, ry + 13, 0, 0, TAU); c.stroke();
    c.beginPath(); c.moveTo(-26, ry + 20); c.lineTo(-20, ry + 250); c.quadraticCurveTo(0, ry + 275, 20, ry + 250); c.lineTo(26, ry + 20); c.closePath(); c.fill(); });
  mctx.save(); localT(mctx, sub(L, x, y)); mctx.beginPath(); mctx.ellipse(0, 0, rx, ry, 0, 0, TAU); mctx.clip();
  mctx.globalCompositeOperation = 'lighten'; mctx.scale(-1, 1); const w = rx * 2.35, h = w * 1400 / 1076; mctx.drawImage(TONE.cut, -w * .52, -ry * 1.05, w, h); mctx.restore();
}
// ---------- S10 · to silhuetter, der ser på hinanden ----------
function silhouetteImg(L, x, y, w, v = 1) { blockImg(L, TONE.cut, x, y, w, w * 1400 / 1076, v); }
// ---------- S11 · vinger af fjer + en fletning ----------
function featherPath(c, len, wid) { c.moveTo(0, 0); c.bezierCurveTo(len * .15, -wid * 1.1, len * .75, -wid * .9, len, -wid * .05); c.bezierCurveTo(len * .8, wid * .55, len * .2, wid * .75, 0, 0); }
function wingFeathers(sd) {
  const out = [];
  for (let i = 0; i < 11; i++) { const a = -Math.PI / 2 + sd * (.22 + i * .115); out.push([sd * (46 + i * 6), 24 - i * 2, a, 165 + i * 15 - (i > 8 ? (i - 8) * 22 : 0), 22 + i * .6, 0]); }
  for (let i = 0; i < 8; i++) { const a = -Math.PI / 2 + sd * (.3 + i * .14); out.push([sd * 40, 30, a, 82 + i * 7, 20, 1]); }
  return out;
}
function wingPrint(L, x, y, s) {
  for (const sd of [-1, 1]) for (const [px, py, a, len, wid] of wingFeathers(sd)) {
    const Lf = sub(L, x + px * s, y + py * s, a, s);
    block(Lf, c => { c.beginPath(); featherPath(c, len, wid); c.fill(); }, .95);
    unblock(Lf, c => { c.lineWidth = 2.2; for (let k = 0; k < 3; k++) { const u = .35 + k * .2 + rnd(px + k) * .08; c.beginPath(); c.moveTo(len * u, -wid * .2); c.lineTo(len * (u + .07), -wid * .9); c.stroke(); } });
  }
}
function braidPrint(L, x, y, n, sp, prog) {
  const m = Math.floor(n * clamp(prog) + .001);
  for (let i = 0; i < m; i++) { const sd = i % 2 ? 1 : -1, Li = sub(L, x + sd * 7, y + i * sp, sd * .62);
    block(Li, c => { c.beginPath(); c.ellipse(0, 0, 21, sp * .95, 0, 0, TAU); c.fill(); });
    unblock(Li, c => { c.lineWidth = 3; c.beginPath(); c.ellipse(0, 0, 21, sp * .95, 0, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); }); }
}
// ---------- S12 · sol med smil + tre slemme minder ----------
function sunSmilePrint(L, x, y, R, v = 1) {
  block(sub(L, x, y), c => { c.beginPath(); c.arc(0, 0, R * .56, 0, TAU); c.fill();
    for (let k = 0; k < 14; k++) { const a = k / 14 * TAU; c.beginPath(); c.moveTo(Math.cos(a - .08) * R * .68, Math.sin(a - .08) * R * .68); c.lineTo(Math.cos(a) * R * (k % 2 ? .92 : 1.05), Math.sin(a) * R * (k % 2 ? .92 : 1.05)); c.lineTo(Math.cos(a + .08) * R * .68, Math.sin(a + .08) * R * .68); c.fill(); } }, v);
  unblock(sub(L, x, y), c => { c.beginPath(); c.arc(-R * .2, -R * .12, R * .065, 0, TAU); c.arc(R * .2, -R * .12, R * .065, 0, TAU); c.fill(); c.lineWidth = R * .07; c.beginPath(); c.arc(0, R * .02, R * .3, .35, Math.PI - .35); c.stroke(); });
}
function memoryFrame(L, x, y, S, kind) {
  const Lm = sub(L, x, y);
  block(Lm, c => { c.lineWidth = 10; c.strokeRect(-S / 2, -S / 2, S, S); });
  if (kind === 0) block(Lm, c => { c.beginPath(); c.arc(-22, -12, 26, 0, TAU); c.arc(12, -24, 32, 0, TAU); c.arc(36, -6, 22, 0, TAU); c.rect(-48, -8, 106, 22); c.fill(); c.lineWidth = 5; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(-40 + k * 17, 26); c.lineTo(-48 + k * 17, 46 + (k % 2) * 12); c.stroke(); } });
  if (kind === 1) blockP(Lm, poly([12, -60, -30, 6, -4, 6, -18, 60, 34, -12, 6, -12, 22, -60]));
  if (kind === 2) { blockP(Lm, heartP(0, 0, 42)); unblock(Lm, c => { c.lineWidth = 8; c.beginPath(); c.moveTo(2, -40); c.lineTo(-8, -14); c.lineTo(8, 4); c.lineTo(-4, 26); c.lineTo(2, 40); c.stroke(); }); }
}
// ---------- S13 · brevet: håndskrift, overstregninger, tre prikker ----------
function letterPrint(L, w, h, nLines, cross) {
  block(L, c => {
    c.lineWidth = 3.6;
    for (let j = 0; j < nLines; j++) {
      const y0 = -h / 2 + 90 + j * 52; let x = -w / 2 + 50 + (j === 0 ? 0 : rnd(j) * 30), end = w / 2 - 50 - (j === nLines - 1 ? 230 : rnd(j + 40) * 80);
      while (x < end) { const wl = 50 + rnd(x * .37 + j) * 90; c.beginPath();
        for (let u = 0; u <= wl; u += 3) { const px = x + u, py = y0 + Math.sin(u * .42 + j) * 7 * (.6 + .4 * Math.sin(u * .07)) - Math.max(0, Math.sin(u * .19 + x)) * 9; u ? c.lineTo(px, py) : c.moveTo(px, py); }
        c.stroke(); x += wl + 18; }
    }
    c.font = `italic 400 42px FR4I`; c.textAlign = 'left'; c.fillText('Kære dig,', -w / 2 + 50, -h / 2 + 50);
  }, .95);
  unblock(L, c => { c.lineWidth = 7;
    for (let j = 0; j < cross.length; j++) { const p = cross[j]; if (p <= 0) continue; const y0 = -h / 2 + 90 + (j + 2) * 52, x0 = -w / 2 + 40, x1 = x0 + (w - 100) * clamp(p);
      c.beginPath(); c.moveTo(x0, y0); for (let x = x0; x < x1; x += 22) c.lineTo(x + 11, y0 + ((x / 22) % 2 ? -9 : 9)); c.stroke(); } });
}
// ---------- S14 · to ringe i hinanden ----------
function ringsPrint(L, x, y, R) {
  block(sub(L, x, y), c => { c.lineWidth = R * .22; c.beginPath(); c.arc(-R * .52, 0, R, 0, TAU); c.stroke(); c.beginPath(); c.arc(R * .52, 0, R, 0, TAU); c.stroke(); });
  unblock(sub(L, x, y), c => { c.lineWidth = 6; c.beginPath(); c.arc(R * .52, 0, R + R * .13, Math.PI * .78, Math.PI * .9); c.stroke(); c.beginPath(); c.arc(-R * .52, 0, R + R * .13, -Math.PI * .1, Math.PI * .02); c.stroke(); });
}
// hjerte-kurve (klassisk): punkter til rosenblade
function heartPt(t, s) { return [s * 16 * Math.pow(Math.sin(t), 3) / 16, -s * (13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t)) / 16]; }
function heartPetals(s) { const out = []; let k = 0; for (const [f, n] of [[1, 16], [.66, 10], [.33, 5]]) for (let i = 0; i < n; i++) { const t = i / n * TAU + f, [px, py] = heartPt(t, s * f); out.push([px, py - s * .05, rnd(k * 3.1) * TAU, .8 + rnd(k * 1.7) * .4, k++]); } out.push([0, -s * .05, 0, 1, k]); return out; }
// ---------- S15 · disketten (titlen i verdenen) ----------
function floppyShape(s) { return c => { const w = 300 * s, h = 310 * s, r = 10 * s, n = 26 * s; c.moveTo(-w / 2 + r, -h / 2); c.lineTo(w / 2 - n, -h / 2); c.lineTo(w / 2, -h / 2 + n); c.lineTo(w / 2, h / 2 - r); c.arcTo(w / 2, h / 2, w / 2 - r, h / 2, r); c.lineTo(-w / 2 + r, h / 2); c.arcTo(-w / 2, h / 2, -w / 2, h / 2 - r, r); c.lineTo(-w / 2, -h / 2 + r); c.arcTo(-w / 2, -h / 2, -w / 2 + r, -h / 2, r); c.closePath(); }; }
function floppyPrint(L, x, y, s, label) {
  const Lf = sub(L, x, y); blockP(Lf, floppyShape(s), 1);
  unblock(Lf, c => { c.font = `400 ${58 * s}px PM`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(label, 0, 62 * s); c.lineWidth = 3 * s; c.strokeRect(-128 * s, 10 * s, 256 * s, 132 * s); c.fillRect(-98 * s, -155 * s, 196 * s, 6 * s); c.fillRect(30 * s, -140 * s, 40 * s, 92 * s); });
}
