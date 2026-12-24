// ============ rigtige ting i farver (ligger på arkene / bordet, med skygge) ============
// stopur i krom: skive, streger, rød viser, krone
function stopwatchObj(L, x, y, R, ang, lift = 0) {
  obj(sub(L, x, y - lift * 30, 0, 1 + lift * .12), (c, sh) => {
    if (sh) { c.beginPath(); c.arc(0, 0, R, 0, TAU); c.rect(-R * .14, -R * 1.32, R * .28, R * .34); c.arc(0, -R * 1.4, R * .2, 0, TAU); c.fill(); return; }
    const g = c.createLinearGradient(-R, -R, R, R); g.addColorStop(0, '#f2f4f6'); g.addColorStop(.45, '#9aa1a8'); g.addColorStop(.7, '#e3e6ea'); g.addColorStop(1, '#6b7178');
    c.fillStyle = g; c.fillRect(-R * .14, -R * 1.32, R * .28, R * .34); c.beginPath(); c.arc(0, -R * 1.4, R * .2, 0, TAU); c.fill(); c.fillRect(R * .62, -R * 1.0, R * .2, R * .26);
    c.beginPath(); c.arc(0, 0, R, 0, TAU); c.fill();
    c.fillStyle = '#f6f3ea'; c.beginPath(); c.arc(0, 0, R * .86, 0, TAU); c.fill();
    c.strokeStyle = '#1b1712'; for (let k = 0; k < 60; k++) { const a = k / 60 * TAU, l = k % 5 ? .07 : .15; c.lineWidth = k % 5 ? 2 : 4.5; c.beginPath(); c.moveTo(Math.cos(a) * R * .8, Math.sin(a) * R * .8); c.lineTo(Math.cos(a) * R * (.8 - l), Math.sin(a) * R * (.8 - l)); c.stroke(); }
    c.fillStyle = '#1b1712'; c.font = `800 ${R * .2}px FR8`; c.textAlign = 'center'; c.textBaseline = 'middle';
    for (const [k, s] of [[0, '60'], [15, '15'], [30, '30'], [45, '45']]) { const a = k / 60 * TAU - Math.PI / 2; c.fillText(s, Math.cos(a) * R * .52, Math.sin(a) * R * .52); }
    c.strokeStyle = '#c0222e'; c.lineWidth = 5; c.beginPath(); c.moveTo(-Math.cos(ang - Math.PI / 2) * R * .16, -Math.sin(ang - Math.PI / 2) * R * .16); c.lineTo(Math.cos(ang - Math.PI / 2) * R * .74, Math.sin(ang - Math.PI / 2) * R * .74); c.stroke();
    c.fillStyle = '#c0222e'; c.beginPath(); c.arc(0, 0, 9, 0, TAU); c.fill();
    // glas-refleks
    const gl = c.createLinearGradient(-R * .6, -R * .8, R * .4, R * .3); gl.addColorStop(0, 'rgba(255,255,255,.55)'); gl.addColorStop(.35, 'rgba(255,255,255,0)'); c.fillStyle = gl; c.beginPath(); c.arc(0, 0, R * .86, 0, TAU); c.fill();
  }, .12 + lift);
}
// fnug der flyver hen over bordet (rigtige frø i farver)
function seedObj(L, x, y, s, a) {
  obj(sub(L, x, y, a, s), (c, sh) => {
    c.strokeStyle = sh ? 'rgba(25,16,10,.5)' : 'rgba(250,248,240,.95)'; c.lineWidth = 1.6;
    c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 34); c.stroke();
    c.lineWidth = 1; for (let k = -6; k <= 6; k++) { const b = -Math.PI / 2 + k * .2; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(b) * 20, Math.sin(b) * 20); c.stroke(); }
    if (!sh) { c.fillStyle = '#6b4a2a'; c.fillRect(-1.6, 30, 3.2, 8); }
  }, .9);
}
// stålkæde (led) på bordet
function chainObj(L, x0, y0, x1, y1, n) {
  for (let k = 0; k < n; k++) {
    const u = k / (n - 1), x = lerp(x0, x1, u) + Math.sin(u * 5) * 18, y = lerp(y0, y1, u), a = Math.atan2(y1 - y0, x1 - x0) + (k % 2 ? Math.PI / 2 : 0);
    obj(sub(L, x, y, a), (c, sh) => { c.lineWidth = 7; c.strokeStyle = sh ? '#000' : (k % 2 ? '#8b9097' : '#b4b9bf'); c.beginPath(); c.ellipse(0, 0, 19, 11, 0, 0, TAU); c.stroke(); if (!sh) { c.strokeStyle = 'rgba(255,255,255,.5)'; c.lineWidth = 2; c.beginPath(); c.ellipse(0, -2, 17, 8, 0, Math.PI * 1.1, Math.PI * 1.7); c.stroke(); } }, .05);
  }
}
// papirfly set ovenfra (hvidt foldet papir)
function planeObj(L, x, y, a, s = 1) {
  obj(sub(L, x, y, a, s), (c, sh) => {
    const p = poly([60, 0, -50, -46, -30, 0, -50, 46]);
    if (sh) { fillP(c, p); return; }
    c.fillStyle = '#f4f1ea'; fillP(c, poly([60, 0, -50, -46, -30, 0])); c.fillStyle = '#d9d4c8'; fillP(c, poly([60, 0, -30, 0, -50, 46]));
    c.strokeStyle = 'rgba(80,70,60,.5)'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(60, 0); c.lineTo(-30, 0); c.stroke();
  }, .7);
}
// skakbrik i træ (liggende profil)
function pieceObj(L, x, y, kind, s, a, dark, lift = 0) {
  obj(sub(L, x, y - lift * 40, a, s * (1 + lift * .15)), (c, sh) => {
    pieceProfile(c, kind, 1); if (sh) { c.fill(); return; }
    const g = c.createLinearGradient(0, -70, 0, 70); const base = dark ? ['#4a2c1a', '#1c100a', '#5c3a24'] : ['#f0dfbf', '#b8976a', '#f6e8cc'];
    g.addColorStop(0, base[0]); g.addColorStop(.55, base[1]); g.addColorStop(1, base[2]); c.fillStyle = g; c.fill();
    c.strokeStyle = dark ? 'rgba(255,220,180,.25)' : 'rgba(255,255,255,.6)'; c.lineWidth = 3; c.beginPath(); c.moveTo(50, -36); c.lineTo(120, -22); c.stroke();
    if (kind === 'queen') { c.fillStyle = g; c.beginPath(); c.arc(250, 0, 12, 0, TAU); c.fill(); }
  }, .25 + lift);
}
// laurbærblad (grønne) i en krans
function leafObj(L, px, py, a, len, wid, lift = 0, k = 0) {
  obj(sub(L, px + lift * 300 * Math.cos(k), py - lift * 260 + lift * 80 * Math.sin(k * 3), a + lift * 2 * (k % 2 ? 1 : -1), 1 + lift * .2), (c, sh) => {
    leafPath(c, len, wid); if (sh) { c.fill(); return; }
    const g = c.createLinearGradient(0, -wid, 0, wid); g.addColorStop(0, '#6f8a3f'); g.addColorStop(1, '#3b5524'); c.fillStyle = g; c.fill();
    c.strokeStyle = 'rgba(220,230,170,.55)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(4, 0); c.lineTo(len - 6, 0); c.stroke();
  }, .08 + lift);
}
// kompas i messing (nålen svinger)
function compassObj(L, x, y, R, needle, lift = 0) {
  obj(sub(L, x, y - lift * 40, 0, 1 + lift * .15), (c, sh) => {
    c.beginPath(); c.arc(0, 0, R, 0, TAU); if (sh) { c.fill(); return; }
    const g = c.createRadialGradient(-R * .3, -R * .3, R * .1, 0, 0, R); g.addColorStop(0, '#f3d98a'); g.addColorStop(.7, '#b98b34'); g.addColorStop(1, '#6e4f1c'); c.fillStyle = g; c.fill();
    c.fillStyle = '#efe6cf'; c.beginPath(); c.arc(0, 0, R * .8, 0, TAU); c.fill();
    c.strokeStyle = '#3a2a14'; c.lineWidth = 2; for (let k = 0; k < 32; k++) { const a = k / 32 * TAU; c.beginPath(); c.moveTo(Math.cos(a) * R * .7, Math.sin(a) * R * .7); c.lineTo(Math.cos(a) * R * (k % 4 ? .75 : .62), Math.sin(a) * R * (k % 4 ? .75 : .62)); c.stroke(); }
    c.fillStyle = '#3a2a14'; c.font = `800 ${R * .2}px FR8`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('N', 0, -R * .5);
    c.save(); c.rotate(needle); c.fillStyle = '#b3242c'; fillP(c, poly([0, -R * .66, R * .08, 0, -R * .08, 0])); c.fillStyle = '#e8e2d2'; fillP(c, poly([0, R * .66, R * .08, 0, -R * .08, 0])); c.restore();
    c.fillStyle = '#6e4f1c'; c.beginPath(); c.arc(0, 0, 6, 0, TAU); c.fill();
    const gl = c.createLinearGradient(-R * .6, -R * .8, R * .4, R * .3); gl.addColorStop(0, 'rgba(255,255,255,.5)'); gl.addColorStop(.35, 'rgba(255,255,255,0)'); c.fillStyle = gl; c.beginPath(); c.arc(0, 0, R * .8, 0, TAU); c.fill();
  }, .12 + lift);
}
// rød silkesløjfe (hendes)
function ribbonObj(L, x, y, a) {
  obj(sub(L, x, y, a), (c, sh) => {
    const loop = (sx) => { c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(sx * 60, -70, sx * 130, -40, sx * 110, 0); c.bezierCurveTo(sx * 130, 40, sx * 60, 70, 0, 0); c.closePath(); };
    const tail = (sx) => { c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(sx * 30, 60, sx * 50, 120, sx * 80, 190); c.lineTo(sx * 50, 175); c.lineTo(sx * 40, 200); c.bezierCurveTo(sx * 20, 130, sx * 10, 60, 0, 0); c.closePath(); };
    if (sh) { for (const sx of [-1, 1]) { loop(sx); c.fill(); tail(sx); c.fill(); } return; }
    for (const sx of [-1, 1]) { const g = c.createLinearGradient(0, -60, sx * 120, 60); g.addColorStop(0, '#d23a4c'); g.addColorStop(.5, '#8e1426'); g.addColorStop(1, '#c42a3e'); c.fillStyle = g; loop(sx); c.fill(); tail(sx); c.fill(); }
    c.fillStyle = '#7a1020'; c.beginPath(); c.ellipse(0, 0, 18, 22, 0, 0, TAU); c.fill();
    c.strokeStyle = 'rgba(255,190,200,.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-90, -14); c.quadraticCurveTo(-60, -40, -24, -12); c.stroke();
  }, .1);
}
// håndspejl: messing-ramme, spejlglas med vinduets refleks, håndtag
function mirrorObj(L, x, y, rx, ry, a, lift = 0) {
  obj(sub(L, x, y - lift * 40, a, 1 + lift * .1), (c, sh) => {
    const handle = () => { c.beginPath(); c.moveTo(-28, ry + 18); c.lineTo(-21, ry + 250); c.quadraticCurveTo(0, ry + 278, 21, ry + 250); c.lineTo(28, ry + 18); c.closePath(); };
    if (sh) { c.beginPath(); c.ellipse(0, 0, rx + 26, ry + 26, 0, 0, TAU); c.fill(); handle(); c.fill(); return; }
    const gb = c.createLinearGradient(-rx, -ry, rx, ry); gb.addColorStop(0, '#f1d48a'); gb.addColorStop(.4, '#9a7330'); gb.addColorStop(.65, '#e2bd6a'); gb.addColorStop(1, '#6e4f1d');
    c.fillStyle = gb; handle(); c.fill(); c.beginPath(); c.ellipse(0, 0, rx + 26, ry + 26, 0, 0, TAU); c.fill();
    const gg = c.createLinearGradient(-rx, -ry, rx * .6, ry); gg.addColorStop(0, '#d9dde0'); gg.addColorStop(.5, '#8d969d'); gg.addColorStop(1, '#4b5258');
    c.fillStyle = gg; c.beginPath(); c.ellipse(0, 0, rx, ry, 0, 0, TAU); c.fill();
    c.save(); c.clip(); c.rotate(-.42); c.filter = `blur(${10 * SCALE}px)`; c.fillStyle = 'rgba(255,248,225,.42)'; for (const [px, py] of [[-150, -190], [-20, -190], [-150, -40], [-20, -40]]) c.fillRect(px, py, 120, 135); c.filter = 'none';
    const gs = c.createLinearGradient(-rx, 0, rx, 0); gs.addColorStop(0, 'rgba(255,255,255,0)'); gs.addColorStop(.45, 'rgba(255,255,255,.22)'); gs.addColorStop(.55, 'rgba(255,255,255,0)'); c.fillStyle = gs; c.fillRect(-rx * 2, -ry * 2, rx * 4, ry * 4); c.restore();
    c.strokeStyle = 'rgba(255,240,200,.8)'; c.lineWidth = 3; c.beginPath(); c.ellipse(0, 0, rx + 8, ry + 8, 0, Math.PI * 1.05, Math.PI * 1.55); c.stroke();
  }, .14 + lift);
}
// solbriller (sorte, mørke glas)
function sunglassesObj(L, x, y, s, a, lift = 0) {
  obj(sub(L, x, y - lift * 30, a, s * (1 + lift * .1)), (c, sh) => {
    const lens = sx => { c.beginPath(); c.moveTo(sx * 18, -40); c.bezierCurveTo(sx * 70, -48, sx * 128, -46, sx * 132, -26); c.bezierCurveTo(sx * 136, 10, sx * 120, 44, sx * 80, 46); c.bezierCurveTo(sx * 40, 46, sx * 20, 20, sx * 18, -40); c.closePath(); };
    if (sh) { lens(-1); c.fill(); lens(1); c.fill(); c.fillRect(-20, -42, 40, 10); c.fillRect(-140, -36, 10, 8); c.fillRect(130, -36, 10, 8); return; }
    c.fillStyle = '#111'; c.fillRect(-22, -44, 44, 12); c.fillRect(-145, -38, 18, 10); c.fillRect(127, -38, 18, 10);
    for (const sx of [-1, 1]) { c.fillStyle = '#0d0d0d'; lens(sx); c.fill(); c.save(); lens(sx); c.clip(); const g = c.createLinearGradient(sx * 20, -45, sx * 130, 45); g.addColorStop(0, 'rgba(60,70,90,.95)'); g.addColorStop(.5, 'rgba(15,18,26,.95)'); g.addColorStop(1, 'rgba(70,55,40,.9)'); c.fillStyle = g; c.beginPath(); c.rect(-200, -60, 400, 120); c.fill(); c.fillStyle = 'rgba(255,250,235,.35)'; c.beginPath(); c.ellipse(sx * 60, -24, 30, 9, -.3, 0, TAU); c.fill(); c.restore(); c.strokeStyle = '#000'; c.lineWidth = 7; lens(sx); c.stroke(); }
  }, .1 + lift);
}
// en rigtig fjer (hvid/grå med fane og skaft)
function featherObj(L, px, py, a, len, wid, lift = 0, k = 0) {
  const fl = ein(lift), dx = (rnd(k * 1.3) - .5) * 900 * fl, dy = -fl * (700 + rnd(k * 2.7) * 500), spin = (rnd(k * 4.1) - .5) * 3 * fl;
  obj(sub(L, px + dx, py + dy, a + spin, 1 + fl * .15), (c, sh) => {
    if (sh) { c.beginPath(); featherPath(c, len, wid); c.fill(); return; }
    const g = c.createLinearGradient(0, -wid, 0, wid); g.addColorStop(0, '#ffffff'); g.addColorStop(.5, '#f1eee8'); g.addColorStop(1, '#cfcac0');
    c.fillStyle = g; c.beginPath(); featherPath(c, len, wid); c.fill();
    c.strokeStyle = 'rgba(150,140,125,.22)'; c.lineWidth = 1; for (let u = .1; u < .95; u += .09) { c.beginPath(); c.moveTo(len * u, -wid * .05); c.lineTo(len * (u + .09), -wid * .8 * Math.sin(Math.PI * u)); c.moveTo(len * u, 0); c.lineTo(len * (u + .07), wid * .6 * Math.sin(Math.PI * u)); c.stroke(); }
    c.strokeStyle = '#efe9da'; c.lineWidth = 3; c.beginPath(); c.moveTo(-14, 1); c.quadraticCurveTo(len * .5, -2, len * .97, -wid * .04); c.stroke();
  }, .05 + fl * .8, null, .3);
}
// fyldepen (sort lak, guldbånd)
function penObj(L, x, y, a, lift = 0) {
  obj(sub(L, x, y - lift * 30, a, 1 + lift * .1), (c, sh) => {
    const body = () => { c.beginPath(); c.moveTo(-230, -15); c.lineTo(150, -17); c.lineTo(205, -6); c.lineTo(250, 0); c.lineTo(205, 6); c.lineTo(150, 17); c.lineTo(-230, 15); c.quadraticCurveTo(-246, 0, -230, -15); c.closePath(); };
    if (sh) { body(); c.fill(); return; }
    const g = c.createLinearGradient(0, -17, 0, 17); g.addColorStop(0, '#3a3a40'); g.addColorStop(.3, '#0b0b0e'); g.addColorStop(1, '#1d1d22'); c.fillStyle = g; body(); c.fill();
    const gn = c.createLinearGradient(150, -10, 250, 10); gn.addColorStop(0, '#f2d58a'); gn.addColorStop(.5, '#a77d2e'); gn.addColorStop(1, '#f6e1a3'); c.fillStyle = gn; c.beginPath(); c.moveTo(150, -17); c.lineTo(205, -6); c.lineTo(250, 0); c.lineTo(205, 6); c.lineTo(150, 17); c.closePath(); c.fill();
    c.strokeStyle = '#2a1d0c'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(170, 0); c.lineTo(246, 0); c.stroke();
    c.fillStyle = '#d8b465'; c.fillRect(60, -17, 10, 34); c.fillRect(-120, -16, 6, 32); c.fillRect(-90, -24, 120, 6);
    c.fillStyle = 'rgba(255,255,255,.35)'; c.fillRect(-220, -11, 360, 3);
  }, .08 + lift);
}
// guldring
function ringObj(L, x, y, R, lift = 0, over = null) {
  obj(sub(L, x, y - lift * 40, 0, 1 + lift * .12), (c, sh) => {
    if (sh) { c.lineWidth = R * .26; c.beginPath(); c.arc(0, 0, R, 0, TAU); c.stroke(); return; }
    const g = c.createLinearGradient(-R, -R, R, R); g.addColorStop(0, '#fff0b8'); g.addColorStop(.3, '#c9952f'); g.addColorStop(.55, '#f3d27a'); g.addColorStop(.8, '#8a6114'); g.addColorStop(1, '#e8c060');
    c.strokeStyle = g; c.lineWidth = R * .24; c.beginPath(); c.arc(0, 0, R, 0, TAU); c.stroke();
    c.strokeStyle = 'rgba(255,250,225,.8)'; c.lineWidth = 3; c.beginPath(); c.arc(0, 0, R + R * .06, Math.PI * 1.1, Math.PI * 1.45); c.stroke();
    c.strokeStyle = 'rgba(80,50,0,.5)'; c.lineWidth = 2; c.beginPath(); c.arc(0, 0, R - R * .1, 0, TAU); c.stroke();
  }, .08 + lift);
}
// rosenblad
function petalObj(L, x, y, a, s, lift = 0, k = 0) {
  const fl = ein(lift), dx = (rnd(k * 5.3) - .3) * 700 * fl, dy = -fl * (300 + rnd(k * 2.2) * 600), spin = (rnd(k * 1.9) - .5) * 4 * fl;
  obj(sub(L, x + dx, y + dy, a + spin, s * (1 + fl * .2)), (c, sh) => {
    const p = () => { c.beginPath(); c.moveTo(0, 26); c.bezierCurveTo(-30, 10, -30, -22, -6, -28); c.quadraticCurveTo(0, -22, 6, -28); c.bezierCurveTo(30, -22, 30, 10, 0, 26); c.closePath(); };
    if (sh) { p(); c.fill(); return; }
    const g = c.createRadialGradient(-4, -8, 2, 0, 0, 32); g.addColorStop(0, '#ff7088'); g.addColorStop(.55, '#d02a48'); g.addColorStop(1, '#86142c'); c.fillStyle = g; p(); c.fill();
    c.strokeStyle = 'rgba(255,180,190,.35)'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(0, 22); c.quadraticCurveTo(-4, 0, -2, -20); c.stroke();
  }, .04 + fl * .7);
}
// disketten: grå plast, metal-lukker, limegrøn etiket med tusch
function floppyObj(L, x, y, s, a, lift = 0, label = 'UDEN DIG') {
  obj(sub(L, x, y - lift * 40, a, 1 + lift * .1), (c, sh) => {
    if (sh) { c.beginPath(); floppyShape(s)(c); c.fill(); return; }
    const g = c.createLinearGradient(-150 * s, -155 * s, 150 * s, 155 * s); g.addColorStop(0, '#d3d6d9'); g.addColorStop(.5, '#b2b6ba'); g.addColorStop(1, '#8f9398');
    c.fillStyle = g; c.beginPath(); floppyShape(s)(c); c.fill();
    c.strokeStyle = 'rgba(255,255,255,.5)'; c.lineWidth = 2; c.beginPath(); floppyShape(s * .985)(c); c.stroke();
    const gm = c.createLinearGradient(-98 * s, 0, 98 * s, 0); gm.addColorStop(0, '#9aa0a6'); gm.addColorStop(.35, '#eef1f3'); gm.addColorStop(.6, '#b9bec3'); gm.addColorStop(1, '#7d838a');
    c.fillStyle = gm; c.fillRect(-98 * s, -155 * s, 196 * s, 108 * s); c.fillStyle = '#4a4f55'; c.fillRect(30 * s, -140 * s, 40 * s, 80 * s); c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(-98 * s, -50 * s, 196 * s, 4 * s);
    c.fillStyle = '#b9e04c'; c.fillRect(-128 * s, 10 * s, 256 * s, 132 * s); c.fillStyle = 'rgba(80,110,20,.25)'; for (let k = 0; k < 5; k++) c.fillRect(-120 * s, (36 + k * 22) * s, 240 * s, 1.5 * s);
    c.fillStyle = '#121212'; c.font = `400 ${58 * s}px PM`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.save(); c.translate(0, 64 * s); c.rotate(-.04); c.fillText(label, 0, 0); c.restore();
    c.fillStyle = '#6f7378'; c.fillRect(-140 * s, 128 * s, 14 * s, 14 * s); c.fillRect(126 * s, 128 * s, 14 * s, 14 * s);
  }, .1 + lift);
}

// ---------- bordets rekvisitter (ligger mellem arkene) ----------
function bottleObj(L, x, y, a, label) {
  obj(sub(L, x, y, a), (c, sh) => {
    const body = () => { c.beginPath(); c.moveTo(-80, 150); c.lineTo(-80, -40); c.quadraticCurveTo(-80, -80, -34, -96); c.lineTo(-30, -150); c.lineTo(30, -150); c.lineTo(34, -96); c.quadraticCurveTo(80, -80, 80, -40); c.lineTo(80, 150); c.quadraticCurveTo(0, 166, -80, 150); c.closePath(); };
    if (sh) { body(); c.fill(); return; }
    const g = c.createLinearGradient(-80, 0, 80, 0); g.addColorStop(0, '#2a1305'); g.addColorStop(.3, '#7a3e10'); g.addColorStop(.45, '#b8692a'); g.addColorStop(.6, '#5a2a08'); g.addColorStop(1, '#1d0c03');
    c.fillStyle = g; body(); c.fill();
    c.fillStyle = '#1a1a1a'; c.fillRect(-34, -176, 68, 34);
    c.fillStyle = '#efe8d6'; c.fillRect(-62, -10, 124, 110); c.fillStyle = '#1b1712'; c.font = `800 64px FR8`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(label, 0, 34);
    c.font = `italic 400 16px FR4I`; c.fillText(label === 'A' ? 'jernammonium' : 'kaliumferricyanid', 0, 82);
    c.fillStyle = 'rgba(255,240,210,.35)'; c.fillRect(-50, -60, 8, 190);
  }, .05);
}
function brushObj(L, x, y, a) {
  obj(sub(L, x, y, a), (c, sh) => {
    if (sh) { c.fillRect(-60, -300, 120, 210); c.fillRect(-70, -96, 140, 60); c.beginPath(); c.ellipse(0, 60, 30, 190, 0, 0, TAU); c.fill(); return; }
    const gw = c.createLinearGradient(-30, 0, 30, 0); gw.addColorStop(0, '#6b4322'); gw.addColorStop(.5, '#c08a55'); gw.addColorStop(1, '#5a3519'); c.fillStyle = gw; c.beginPath(); c.ellipse(0, 60, 26, 186, 0, 0, TAU); c.fill();
    const gm = c.createLinearGradient(-70, 0, 70, 0); gm.addColorStop(0, '#8d8f92'); gm.addColorStop(.4, '#eef0f2'); gm.addColorStop(1, '#6e7175'); c.fillStyle = gm; c.fillRect(-70, -96, 140, 60);
    for (let k = 0; k < 70; k++) { const u = k / 69, x0 = -60 + u * 120; c.strokeStyle = k % 3 ? '#d8c9a2' : '#b9ae8a'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(x0, -98); c.lineTo(x0 + Math.sin(k) * 4, -250 - Math.sin(k * 1.7) * 14); c.stroke(); }
    const gc = c.createLinearGradient(0, -300, 0, -200); gc.addColorStop(0, 'rgba(182,188,108,.95)'); gc.addColorStop(1, 'rgba(182,188,108,0)'); c.fillStyle = gc; c.fillRect(-62, -300, 124, 110);
  }, .06);
}
function jarObj(L, x, y, R) {
  obj(sub(L, x, y), (c, sh) => {
    if (sh) { c.beginPath(); c.arc(0, 0, R, 0, TAU); c.fill(); return; }
    const g = c.createRadialGradient(-R * .2, -R * .2, R * .1, 0, 0, R); g.addColorStop(0, 'rgba(235,245,245,.35)'); g.addColorStop(.8, 'rgba(200,220,222,.3)'); g.addColorStop(1, 'rgba(245,252,252,.9)');
    c.fillStyle = g; c.beginPath(); c.arc(0, 0, R, 0, TAU); c.fill();
    c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 7; c.beginPath(); c.arc(0, 0, R - 4, 0, TAU); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 4; c.beginPath(); c.arc(0, 0, R * .8, Math.PI * 1.1, Math.PI * 1.45); c.stroke();
    c.fillStyle = 'rgba(16,48,106,.18)'; c.beginPath(); c.arc(R * .08, R * .08, R * .7, 0, TAU); c.fill(); // blå skyllevand
    c.fillStyle = 'rgba(255,255,240,.5)'; c.beginPath(); c.ellipse(R * .35, R * .3, R * .22, R * .1, .7, 0, TAU); c.fill(); // kaustik
  }, .02, null, .3);
}
function pegObj(L, x, y, a) {
  obj(sub(L, x, y, a), (c, sh) => {
    if (sh) { c.fillRect(-120, -16, 240, 32); return; }
    const g = c.createLinearGradient(0, -16, 0, 16); g.addColorStop(0, '#e9cf9e'); g.addColorStop(.5, '#c9a46a'); g.addColorStop(1, '#9c7a48');
    c.fillStyle = g; c.fillRect(-120, -16, 240, 14); c.fillRect(-120, 2, 240, 14);
    c.fillStyle = '#a7abb0'; c.fillRect(-20, -18, 30, 36); c.strokeStyle = '#6d7277'; c.lineWidth = 3; c.beginPath(); c.arc(-5, 0, 12, 0, TAU); c.stroke();
  }, .04);
}
function pencilObj(L, x, y, a) {
  obj(sub(L, x, y, a), (c, sh) => {
    const b = () => { c.beginPath(); c.moveTo(-230, -12); c.lineTo(170, -12); c.lineTo(230, 0); c.lineTo(170, 12); c.lineTo(-230, 12); c.closePath(); };
    if (sh) { b(); c.fill(); return; }
    const g = c.createLinearGradient(0, -12, 0, 12); g.addColorStop(0, '#3f6b4a'); g.addColorStop(.5, '#2a4b33'); g.addColorStop(1, '#1b3022'); c.fillStyle = g; c.fillRect(-230, -12, 400, 24);
    c.fillStyle = '#e8c79a'; c.beginPath(); c.moveTo(170, -12); c.lineTo(230, 0); c.lineTo(170, 12); c.fill(); c.fillStyle = '#222'; c.beginPath(); c.moveTo(214, -4); c.lineTo(230, 0); c.lineTo(214, 4); c.fill();
    c.fillStyle = '#d9b75f'; c.font = `800 13px FR8`; c.fillText('HB', -150, 5);
  }, .04);
}
function cupObj(L, x, y, R, t) {
  obj(sub(L, x, y), (c, sh) => {
    if (sh) { c.beginPath(); c.arc(0, 0, R * 1.45, 0, TAU); c.fill(); return; }
    const gs = c.createRadialGradient(0, 0, R, 0, 0, R * 1.45); gs.addColorStop(0, '#d9d2c2'); gs.addColorStop(1, '#f4efe3'); c.fillStyle = gs; c.beginPath(); c.arc(0, 0, R * 1.45, 0, TAU); c.fill();
    c.fillStyle = '#f7f3ea'; c.beginPath(); c.arc(0, 0, R, 0, TAU); c.fill(); c.beginPath(); c.ellipse(R * 1.05, R * .2, R * .28, R * .18, .3, 0, TAU); c.lineWidth = R * .1; c.strokeStyle = '#efe9dc'; c.stroke();
    const gt = c.createRadialGradient(-R * .2, -R * .2, 2, 0, 0, R * .85); gt.addColorStop(0, '#b0702a'); gt.addColorStop(1, '#5a2e0c'); c.fillStyle = gt; c.beginPath(); c.arc(0, 0, R * .84, 0, TAU); c.fill();
    c.fillStyle = 'rgba(255,240,210,.5)'; c.beginPath(); c.ellipse(-R * .3, -R * .35, R * .25, R * .08, -.6, 0, TAU); c.fill();
    c.strokeStyle = '#3a6fb0'; c.lineWidth = 3; c.beginPath(); c.arc(0, 0, R * 1.3, 0, TAU); c.stroke();
  }, .03);
}
