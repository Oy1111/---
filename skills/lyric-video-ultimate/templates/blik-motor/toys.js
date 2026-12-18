// ============ bliklegetøj (genbrugelige ting) ============
function prepToys() {
  const m = IMG.ndMask, c = mk(m.width, m.height), x = c.getContext('2d'); x.drawImage(m, 0, 0); const d = x.getImageData(0, 0, c.width, c.height), p = d.data;
  for (let i = 0; i < p.length; i += 4) { const a = p[i]; p[i] = 244; p[i + 1] = 231; p[i + 2] = 197; p[i + 3] = a; } x.putImageData(d, 0, 0); IMG.ndCream = c;
}
// karrusel-hest (sidebillede, galop), kigger mod højre
function horseP() { return c => {
  c.moveTo(-165, -30); c.bezierCurveTo(-165, -85, -110, -95, -40, -88); c.bezierCurveTo(30, -82, 80, -92, 105, -125);
  c.bezierCurveTo(125, -160, 140, -205, 180, -222); c.bezierCurveTo(200, -232, 222, -225, 238, -208); c.bezierCurveTo(258, -188, 276, -160, 284, -138);
  c.bezierCurveTo(290, -122, 278, -110, 260, -113); c.bezierCurveTo(240, -116, 222, -126, 208, -138); c.bezierCurveTo(196, -126, 188, -100, 180, -70);
  c.bezierCurveTo(172, -35, 150, 0, 115, 20); c.bezierCurveTo(80, 40, 20, 44, -40, 42); c.bezierCurveTo(-110, 40, -150, 20, -165, -30); c.closePath(); }; }
// ben som afsmalnende kapsel med knæ: (x,y) hofte, a1/a2 vinkler fra lodret (+ = fremad/højre)
function legJ(x, y, a1, a2, l1 = 80, l2 = 78) { const ex = x + Math.sin(a1) * l1, ey = y + Math.cos(a1) * l1, fx = ex + Math.sin(a2) * l2, fy = ey + Math.cos(a2) * l2; return { ex, ey, fx, fy }; }
function legP(x, y, a1, a2, l1 = 80, l2 = 78) { return c => { const { ex, ey, fx, fy } = legJ(x, y, a1, a2, l1, l2);
  const seg = (x0, y0, x1, y1, w0, w1) => { const d = Math.hypot(x1 - x0, y1 - y0), nx = -(y1 - y0) / d, ny = (x1 - x0) / d; c.moveTo(x0 + nx * w0, y0 + ny * w0); c.lineTo(x1 + nx * w1, y1 + ny * w1); c.arc(x1, y1, w1, Math.atan2(ny, nx), Math.atan2(ny, nx) + Math.PI); c.lineTo(x0 - nx * w0, y0 - ny * w0); c.arc(x0, y0, w0, Math.atan2(-ny, -nx), Math.atan2(-ny, -nx) + Math.PI); c.closePath(); };
  seg(x, y, ex, ey, 24, 15); seg(ex, ey, fx, fy, 14, 11); }; }
function hoof(L, x, y, a1, a2, l1, l2) { const { ex, ey, fx, fy } = legJ(x, y, a1, a2, l1, l2); const ang = Math.atan2(fy - ey, fx - ex) - Math.PI / 2; tin(sub(L, fx, fy, ang), rrectP(-14, -4, 28, 20, 6), { col: P.black, h: .6, bev: 4, gloss: .8 }); }
function horse(L, gal) {
  const k = Math.sin(gal), k2 = Math.sin(gal + 1.3);
  const FL = [125, 10, .95 + .25 * k, -.35 - .3 * k, 74, 74], FF = [105, 5, .55 + .2 * k2, .05, 78, 78];
  const HL = [-120, 5, -.3 - .15 * k, .3, 82, 80], HF = [-135, 0, -.65 - .15 * k2, -.15, 82, 80];
  // ben bagerst (lidt mørkere)
  for (const g of [FF, HF]) { tin(L, legP(...g), { col: '#e4d8c4', h: .45, bev: 8, sh: 8 }); hoof(L, ...g); }
  // hale
  tin(L, c => { c.moveTo(-158, -50); c.bezierCurveTo(-230, -60, -262, 10, -238, 90); c.bezierCurveTo(-215, 30, -190, 0, -150, -8); c.closePath(); }, { col: P.sun, h: .5, bev: 8, sh: 8 });
  ink(L, P.sunD, c => { c.lineWidth = 3; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(-170 - i * 6, -40 + i * 6); c.quadraticCurveTo(-225 + i * 4, -20 + i * 10, -228 + i * 6, 50 + i * 8); c.stroke(); } });
  tin(L, horseP(), { col: P.white, h: .6, bev: 16, dep: .4, gloss: .8, sh: 12 });
  // man langs nakken
  tin(L, c => { c.moveTo(100, -118); c.bezierCurveTo(118, -170, 140, -215, 182, -236); c.bezierCurveTo(198, -244, 214, -240, 222, -228); c.bezierCurveTo(196, -222, 170, -196, 156, -150); c.bezierCurveTo(146, -118, 132, -96, 112, -96); c.closePath(); }, { col: P.sun, h: .7, bev: 7, gloss: .85 });
  ink(L, P.sunD, c => { c.lineWidth = 3; for (let i = 0; i < 6; i++) { const u = i / 6; c.beginPath(); c.moveTo(112 + u * 90, -108 - u * 118); c.lineTo(132 + u * 80, -104 - u * 110); c.stroke(); } });
  // øre
  tin(L, poly([200, -226, 206, -266, 226, -224]), { col: P.white, h: .6, bev: 5 });
  ink(L, P.pink, c => fillP(c, poly([205, -230, 208, -254, 219, -228])));
  // forben foran
  for (const g of [HL, FL]) { tin(L, legP(...g), { col: P.white, h: .55, bev: 9, sh: 10 }); hoof(L, ...g); }
  // dækken, sadel, seletøj
  tin(L, c => { c.moveTo(-70, -92); c.bezierCurveTo(-45, -118, 45, -118, 70, -92); c.lineTo(80, -10); c.quadraticCurveTo(0, 8, -80, -10); c.closePath(); }, { col: P.red, h: .75, bev: 9, gloss: .85 });
  ink(L, P.sun, c => { c.lineWidth = 6; c.beginPath(); c.moveTo(-78, -20); c.quadraticCurveTo(0, -2, 78, -20); c.stroke(); for (let i = -2; i <= 2; i++) fillP(c, starP(i * 28, -55, 10, 4.2)); });
  tin(L, ell(0, -110, 58, 15), { col: P.brown, h: .85, bev: 6, gloss: .7 });
  ink(L, P.red, c => { c.lineWidth = 7; c.beginPath(); c.moveTo(270, -128); c.lineTo(232, -160); c.lineTo(196, -196); c.moveTo(232, -160); c.quadraticCurveTo(180, -120, 110, -104); c.stroke(); }, { gloss: .9 });
  tin(L, circ(232, -160, 7), { col: P.gold, metal: .7, gloss: 1, h: .8, bev: 4 });
  // øje med vipper, næsebor, kind
  ink(L, P.black, c => { fillP(c, ell(232, -194, 8, 10, .3)); fillP(c, ell(270, -128, 4, 5)); c.lineWidth = 3; c.lineCap = 'round'; c.beginPath(); c.moveTo(224, -206); c.lineTo(218, -214); c.moveTo(232, -207); c.lineTo(230, -216); c.moveTo(240, -204); c.lineTo(242, -213); c.stroke(); }, { gloss: .95 });
  ink(L, P.white, c => fillP(c, circ(234, -197, 2.5)), { gloss: 1 });
  ink(L, P.pink, c => { c.globalAlpha = .55; fillP(c, ell(244, -170, 13, 8)); });
}
// cowboyhat (forfra/let skrå), brun med pink bånd
function cowboyHat(L) {
  tin(L, c => { c.moveTo(-120, 10); c.bezierCurveTo(-110, -10, -70, 0, -60, -10); c.bezierCurveTo(-60, -60, -40, -90, 0, -80); c.bezierCurveTo(40, -90, 60, -60, 60, -10); c.bezierCurveTo(70, 0, 110, -10, 120, 10); c.bezierCurveTo(90, 35, -90, 35, -120, 10); c.closePath(); }, { col: '#b0703a', h: .7, bev: 10, dep: .4, gloss: .65, sh: 14 });
  ink(L, '#7a4520', c => { c.lineWidth = 3; c.beginPath(); c.moveTo(-8, -76); c.quadraticCurveTo(0, -50, 4, -30); c.stroke(); });
  tin(L, c => { c.moveTo(-60, -22); c.quadraticCurveTo(0, -10, 60, -22); c.lineTo(60, -8); c.quadraticCurveTo(0, 4, -60, -8); c.closePath(); }, { col: P.pink, h: .8, bev: 4, gloss: .8 });
  ink(L, P.white, c => { for (let i = -2; i <= 2; i++) fillP(c, starP(i * 22, -12, 6, 2.5)); });
}
// spillekort (dronning) med hjerter
function faceCard(L, flip, lips, valid, tt) {
  const sx = Math.cos(flip * Math.PI); const face = sx < 0; const Lc = { ...L, sx: Math.max(.03, Math.abs(sx)) };
  if (!face) {
    tin(Lc, rrectP(-150, -210, 300, 420, 22), { col: P.navy, h: .55, bev: 9, dep: .35, gloss: .8, sh: 16 });
    ink(Lc, P.cream, c => { c.lineWidth = 6; c.strokeRect(-128, -188, 256, 376); for (let i = -4; i <= 4; i++) for (let j = -6; j <= 6; j++) if ((i + j) % 2 === 0) fillP(c, starP(i * 28, j * 28, 8, 3.5)); });
    return;
  }
  tin(Lc, rrectP(-150, -210, 300, 420, 22), { col: P.white, h: .55, bev: 9, dep: .35, gloss: .8, sh: 16 });
  ink(Lc, P.red, c => {
    c.font = '400 62px RYE'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('Q', -112, -160); fillP(c, heartP(-112, -112, 20));
    c.save(); c.rotate(Math.PI); c.fillText('Q', -112, -160); fillP(c, heartP(-112, -112, 20)); c.restore();
    c.lineWidth = 4; c.strokeRect(-92, -150, 184, 300);
  });
  // krone + hjerte i midten
  tin(sub(Lc, 0, -70), poly([-70, 20, -80, -40, -40, -5, 0, -55, 40, -5, 80, -40, 70, 20]), { col: P.sun, h: .7, bev: 6, gloss: .9 });
  for (const x of [-80, 0, 80]) tin(sub(Lc, x, x === 0 ? -125 : -110), circ(0, 0, 9), { col: P.red, h: .85, bev: 5, gloss: 1 });
  tin(sub(Lc, 0, 40), heartP(0, 0, 70), { col: P.red, h: .7, bev: 10, gloss: .9 });
  // læbe-aftryk (kys) på "lips"
  if (lips > 0) { const Ll = { ...sub(Lc, 40, 110, -.2), s: (Lc.s || 1) * backOut(lips) }; tin(Ll, c => { c.moveTo(-50, 0); c.bezierCurveTo(-35, -28, -12, -26, 0, -14); c.bezierCurveTo(12, -26, 35, -28, 50, 0); c.bezierCurveTo(30, 30, -30, 30, -50, 0); c.closePath(); }, { col: '#c8102e', h: .8, bev: 8, gloss: 1 });
    ink(Ll, '#7a0a1c', c => { c.lineWidth = 3; c.beginPath(); c.moveTo(-46, 0); c.quadraticCurveTo(0, 8, 46, 0); c.stroke(); }); }
  // VALID-stempel
  if (valid > 0) { const k = backOut(valid, 2.2); const Lv = { ...sub(Lc, -10, -10, -.32), s: (Lc.s || 1) * (2.2 - 1.2 * k) }; ink(Lv, '#1f7a3a', c => { c.globalAlpha = clamp(valid * 2); c.lineWidth = 7; c.strokeRect(-110, -38, 220, 76); c.font = '400 58px ALFA'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('VALID', -18, 3); c.lineWidth = 9; c.beginPath(); c.moveTo(70, 0); c.lineTo(84, 16); c.lineTo(104, -18); c.stroke(); }, { gloss: .3 }); }
}
