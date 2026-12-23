// ============ FIGURER i glas (hvert led = ét stykke glas, bly imellem, grisaille ovenpå) ============
function capsule(x1, y1, x2, y2, r) { return c => { const a = Math.atan2(y2 - y1, x2 - x1); c.arc(x1, y1, r, a + Math.PI / 2, a - Math.PI / 2); c.arc(x2, y2, r, a - Math.PI / 2, a + Math.PI / 2); c.closePath(); }; }
// rotér/skalér et lokalt koordinatsystem: kør fn med (X,Y,S) der omregner
function frame(x, y, s, rot = 0) { const ca = Math.cos(rot), sa = Math.sin(rot); return { X: (px, py) => x + (px * ca - py * sa) * s, Y: (px, py) => y + (px * sa + py * ca) * s, s }; }
// ---------- hånd (håndflade + fire fingre + tommel) ----------
function hand(L, x, y, s, rot, pose = 'open', col = P.skin, mirror = 1) {
  const F = frame(x, y, s, rot), m = mirror;
  const P2 = (px, py) => [F.X(px * m, py), F.Y(px * m, py)];
  const cap = (a, b, r) => capsule(...P2(...a), ...P2(...b), r * s);
  const curl = pose === 'cup' ? .55 : pose === 'fist' ? 1 : 0;
  // fingre (fra håndfladens top op), krummet ved 'cup'
  const fx = [-27, -9, 9, 27], fl = [70, 84, 80, 62];
  for (let i = 0; i < 4; i++) {
    const bx = fx[i], by = -40, len = fl[i] * (1 - curl * .45), lean = (i - 1.5) * 4;
    G(L, cap([bx, by], [bx + lean + curl * 18, by - len], 9.5), i % 2 ? col : mixHex(col, '#000000', .12), true);
  }
  G(L, c => { const p = [[-38, -44], [38, -44], [42, 30], [20, 52], [-24, 52], [-40, 26]].map(q => P2(...q)); c.moveTo(...p[0]); for (const q of p.slice(1)) c.lineTo(...q); c.closePath(); }, mixHex(col, '#ffffff', .08), true);
  G(L, cap([-36, 18], [-70 + curl * 20, -26 - curl * 4], 11), mixHex(col, '#000000', .06), true);
  GR(L, g => { g.lineWidth = 2.5 * s; g.strokeStyle = GRI(.5); g.beginPath(); for (let i = 0; i < 4; i++) { const p = P2(fx[i] - 6, -64 * (1 - curl * .4)); g.moveTo(...p); g.lineTo(...P2(fx[i] + 6, -64 * (1 - curl * .4))); } g.stroke();
    g.lineWidth = 3 * s; g.beginPath(); g.moveTo(...P2(-30, 10)); g.quadraticCurveTo(...P2(0, 26), ...P2(28, 4)); g.stroke(); });
}
// ---------- bedende hænder (håndflader mod hinanden, set forfra) ----------
function prayHands(L, x, y, s, col = P.skin) {
  for (const m of [-1, 1]) {
    G(L, c => { c.moveTo(x, y - 150 * s); c.quadraticCurveTo(x + m * 46 * s, y - 120 * s, x + m * 50 * s, y - 20 * s); c.quadraticCurveTo(x + m * 54 * s, y + 60 * s, x + m * 36 * s, y + 95 * s); c.lineTo(x, y + 95 * s); c.closePath(); }, m < 0 ? col : mixHex(col, '#ffffff', .1), true);
  }
  GR(L, g => { g.lineWidth = 3 * s; g.strokeStyle = GRI(.55); for (const m of [-1, 1]) for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(x + m * 6 * s, y - (110 - i * 26) * s); g.lineTo(x + m * 40 * s, y - (96 - i * 26) * s); g.stroke(); } });
  // ærmer
  for (const m of [-1, 1]) G(L, c => { c.moveTo(x + m * 30 * s, y + 80 * s); c.lineTo(x + m * 70 * s, y + 70 * s); c.lineTo(x + m * 120 * s, y + 190 * s); c.lineTo(x + m * 40 * s, y + 200 * s); c.closePath(); }, P.violet);
  for (const m of [-1, 1]) G(L, c => { c.moveTo(x + m * 26 * s, y + 82 * s); c.lineTo(x + m * 72 * s, y + 72 * s); c.lineTo(x + m * 78 * s, y + 92 * s); c.lineTo(x + m * 30 * s, y + 104 * s); c.closePath(); }, P.gold, true);
}
// ---------- POP SMOKE som mindevindue-figur (stiliseret, ingen foto-lighed) ----------
// hoodie i violet med guldkant, fletninger, rolige lukkede øjne, stjernekrone i stedet for glorie
function popFigure(L, x, y, s, o = {}) {
  const S = v => v * s;
  // stjerne-nimbus bag hovedet
  if (o.nimbus !== false) { G(L, circ(x, y - S(150), S(172)), P.gold); G(L, circ(x, y - S(150), S(156)), P.night); }
  // hætte bag hovedet
  G(L, c => { c.moveTo(x - S(120), y + S(20)); c.quadraticCurveTo(x - S(140), y - S(250), x, y - S(262)); c.quadraticCurveTo(x + S(140), y - S(250), x + S(120), y + S(20)); c.closePath(); }, P.plum);
  // skuldre / hoodie
  G(L, c => { c.moveTo(x - S(70), y - S(10)); c.quadraticCurveTo(x - S(210), y + S(10), x - S(250), y + S(150)); c.lineTo(x - S(270), y + S(420)); c.lineTo(x + S(270), y + S(420)); c.lineTo(x + S(250), y + S(150)); c.quadraticCurveTo(x + S(210), y + S(10), x + S(70), y - S(10)); c.closePath(); }, o.robe || P.violet);
  // guldkant om halsåbningen + snore
  GS(L, c => { c.moveTo(x - S(80), y - S(8)); c.quadraticCurveTo(x, y + S(70), x + S(80), y - S(8)); }, P.gold, S(16), true);
  GS(L, c => { c.moveTo(x - S(36), y + S(40)); c.lineTo(x - S(42), y + S(150)); c.moveTo(x + S(36), y + S(40)); c.lineTo(x + S(42), y + S(150)); }, P.pale, S(8), true);
  // hals
  G(L, c => { c.moveTo(x - S(36), y - S(70)); c.lineTo(x + S(36), y - S(70)); c.lineTo(x + S(44), y + S(10)); c.quadraticCurveTo(x, y + S(40), x - S(44), y + S(10)); c.closePath(); }, mixHex(P.skin, '#000', .15), true);
  // hoved
  const hx = x, hy = y - S(150);
  G(L, ell(hx - S(72), hy + S(10), S(14), S(24)), P.skin, true); G(L, ell(hx + S(72), hy + S(10), S(14), S(24)), P.skin, true);
  G(L, c => { c.moveTo(hx - S(66), hy - S(20)); c.quadraticCurveTo(hx - S(70), hy + S(70), hx - S(34), hy + S(96)); c.quadraticCurveTo(hx, hy + S(118), hx + S(34), hy + S(96)); c.quadraticCurveTo(hx + S(70), hy + S(70), hx + S(66), hy - S(20)); c.quadraticCurveTo(hx, hy - S(110), hx - S(66), hy - S(20)); c.closePath(); }, P.skin, true);
  // hår: fletninger (mørkt stykke med grisaille-linjer bagud)
  G(L, c => { c.moveTo(hx - S(68), hy - S(8)); c.quadraticCurveTo(hx - S(74), hy - S(96), hx, hy - S(104)); c.quadraticCurveTo(hx + S(74), hy - S(96), hx + S(68), hy - S(8)); c.quadraticCurveTo(hx + S(52), hy - S(44), hx, hy - S(50)); c.quadraticCurveTo(hx - S(52), hy - S(44), hx - S(68), hy - S(8)); c.closePath(); }, P.hair, true);
  GR(L, g => {
    // fletninger
    g.lineWidth = S(3.2); g.strokeStyle = 'rgba(150,120,190,.55)';
    for (let i = -3; i <= 3; i++) { g.beginPath(); g.moveTo(hx + S(i * 16), hy - S(52 - Math.abs(i) * 3)); g.quadraticCurveTo(hx + S(i * 19), hy - S(92), hx + S(i * 10), hy - S(102)); g.stroke(); }
    g.strokeStyle = GRI(.85); g.lineWidth = S(4.5);
    // bryn
    g.beginPath(); g.moveTo(hx - S(44), hy - S(18)); g.quadraticCurveTo(hx - S(26), hy - S(28), hx - S(10), hy - S(20)); g.moveTo(hx + S(44), hy - S(18)); g.quadraticCurveTo(hx + S(26), hy - S(28), hx + S(10), hy - S(20)); g.stroke();
    // lukkede øjne (eller åbne)
    g.lineWidth = S(3.6);
    if (o.eyesOpen) { for (const m of [-1, 1]) { g.beginPath(); g.ellipse(hx + m * S(26), hy + S(2), S(12), S(6), 0, 0, TAU); g.stroke(); g.beginPath(); g.arc(hx + m * S(26), hy + S(2), S(4.5), 0, TAU); g.fill(); } }
    else { for (const m of [-1, 1]) { g.beginPath(); g.arc(hx + m * S(26), hy - S(6), S(14), .35, Math.PI - .35); g.stroke(); } }
    // næse, mund, skæg
    g.lineWidth = S(3.4); g.beginPath(); g.moveTo(hx - S(4), hy + S(6)); g.quadraticCurveTo(hx - S(12), hy + S(34), hx - S(14), hy + S(42)); g.quadraticCurveTo(hx, hy + S(50), hx + S(14), hy + S(42)); g.stroke();
    g.beginPath(); g.moveTo(hx - S(20), hy + S(66)); g.quadraticCurveTo(hx, hy + S(72 + (o.smile || 0) * 8), hx + S(20), hy + S(66)); g.stroke();
    g.lineWidth = S(5); g.strokeStyle = GRI(.6);
    g.beginPath(); g.moveTo(hx - S(22), hy + S(56)); g.quadraticCurveTo(hx, hy + S(50), hx + S(22), hy + S(56)); g.stroke();
    g.beginPath(); g.moveTo(hx - S(58), hy + S(30)); g.quadraticCurveTo(hx - S(52), hy + S(92), hx, hy + S(108)); g.quadraticCurveTo(hx + S(52), hy + S(92), hx + S(58), hy + S(30)); g.stroke();
    // skygge-mat på kinden (halvtone-wash)
    g.fillStyle = GRI(.18); g.beginPath(); g.ellipse(hx + S(44), hy + S(40), S(20), S(40), 0, 0, TAU); g.fill();
  });
  // kæde + stjerne-vedhæng
  if (o.chain !== false) {
    for (let i = 0; i <= 14; i++) { const a = Math.PI * (.15 + .7 * i / 14), cx2 = x + Math.cos(a) * S(96), cy2 = y - S(30) + Math.sin(a) * S(90); G(L, circ(cx2, cy2, S(7)), P.amber, true); }
    G(L, starP(x, y + S(84), S(30), S(13), 5), P.amber, true);
  }
  if (o.hands === 'pray') prayHands(L, x, y + S(260), s * 1.05, P.skin);
  // stjernekrone: 7 stjerner i en bue over hovedet (tændes én ad gangen)
  if (o.crown !== undefined) for (let i = 0; i < 7; i++) {
    const a = -Math.PI * (.12 + .76 * i / 6), sx = hx + Math.cos(a) * S(130), sy = hy - S(10) + Math.sin(a) * S(130);
    G(L, starP(sx, sy, S(24), S(10), 5), P.amber, true);
  }
}
function crownLight(L, x, y, s, k) { // k: 0..7 stjerner lyser
  const hx = x, hy = y - 150 * s;
  for (let i = 0; i < 7; i++) { const a = -Math.PI * (.12 + .76 * i / 6), sx = hx + Math.cos(a) * 130 * s, sy = hy - 10 * s + Math.sin(a) * 130 * s; L.k(circ(sx, sy, 34 * s), 'light', .9 * clamp(k - i)); }
}
// ---------- hættefigur (anonym, set fra siden, gående) ----------
function hooded(L, x, y, s, col = P.plum, face = '#1a1424', step = 0) {
  const S = v => v * s;
  G(L, c => { c.moveTo(x - S(40), y - S(120)); c.quadraticCurveTo(x - S(46), y - S(196), x + S(6), y - S(200)); c.quadraticCurveTo(x + S(52), y - S(190), x + S(44), y - S(120)); c.lineTo(x + S(60), y + S(40)); c.lineTo(x - S(60), y + S(40)); c.closePath(); }, col);
  // lys side af kappen (måneskin fra højre) + hættens kant
  G(L, c => { c.moveTo(x + S(6), y - S(196)); c.quadraticCurveTo(x + S(52), y - S(190), x + S(44), y - S(120)); c.lineTo(x + S(60), y + S(40)); c.lineTo(x + S(18), y + S(40)); c.quadraticCurveTo(x + S(30), y - S(60), x + S(6), y - S(196)); c.closePath(); }, mixHex(col, '#ffffff', .22));
  G(L, ell(x + S(14), y - S(150), S(22), S(30)), face, true);
  GS(L, c => { c.moveTo(x - S(14), y - S(176)); c.quadraticCurveTo(x + S(20), y - S(190), x + S(40), y - S(150)); }, mixHex(col, '#ffffff', .4), S(8), true);
  G(L, capsule(x - S(20), y + S(40), x - S(26 + step * 16), y + S(120), S(14)), mixHex(col, '#000', .3), true);
  G(L, capsule(x + S(20), y + S(40), x + S(26 + step * 16), y + S(120), S(14)), mixHex(col, '#000', .4), true);
  GR(L, g => { g.lineWidth = S(3); g.strokeStyle = GRI(.5); g.beginPath(); g.moveTo(x - S(10), y - S(100)); g.lineTo(x - S(20), y + S(30)); g.moveTo(x + S(22), y - S(100)); g.lineTo(x + S(30), y + S(30)); g.stroke(); });
}
// ---------- ravn ----------
function raven(L, x, y, s, flap = 0, dir = 1) {
  const S = v => v * s * dir, Sy = v => v * s;
  G(L, ell(x, y, Math.abs(S(46)), Sy(20), -.2 * dir), '#120e18', true);
  G(L, circ(x + S(44), y - Sy(14), Sy(16)), '#16111d', true);
  G(L, poly([x + S(58), y - Sy(18), x + S(84), y - Sy(10), x + S(58), y - Sy(6)]), '#3b3346', true);
  const wy = -Sy(60) * Math.cos(flap) - Sy(10);
  G(L, poly([x - S(14), y - Sy(10), x + S(20), y - Sy(14), x - S(10), y + wy, x - S(60), y + wy * 1.1 + Sy(6)]), '#1b1524', true);
  G(L, poly([x - S(40), y + Sy(4), x - S(92), y - Sy(10), x - S(86), y + Sy(14)]), '#140f1b', true);
  GR(L, g => { g.fillStyle = 'rgba(255,60,60,.9)'; g.beginPath(); g.arc(x + S(48), y - Sy(18), Sy(3.5), 0, TAU); g.fill(); });
}
// ---------- øje ----------
function eyeP(x, y, w, h) { return c => { c.moveTo(x - w, y); c.quadraticCurveTo(x, y - h * 2, x + w, y); c.quadraticCurveTo(x, y + h * 2, x - w, y); c.closePath(); }; }
function eye(L, x, y, w, open = 1, iris = P.violet) {
  const h = w * .45;
  G(L, eyeP(x, y, w + 30, h + 16), P.skin, true);
  G(L, eyeP(x, y, w, h), P.white, true);
  inClip(L, eyeP(x, y, w, h), () => {
    G(L, circ(x, y, h * 1.15), iris, true); G(L, circ(x, y, h * .62), mixHex(iris, '#000', .5), true); G(L, circ(x, y, h * .3), P.black, true);
    G(L, circ(x + h * .32, y - h * .32, h * .14), P.white, true);
    // øjenlåg (dækker ovenfra)
    const lid = (1 - open) * h * 2.4;
    if (lid > 1) G(L, c => { c.rect(x - w - 10, y - h * 1.3 - 10, 2 * w + 20, lid + 10); }, mixHex(P.skin, '#000', .12), true);
  });
  GR(L, g => { g.lineWidth = w * .05; g.beginPath(); for (let i = 0; i < 9; i++) { const a = Math.PI * (1.1 + i * .1); g.moveTo(x + Math.cos(a) * w * .9, y - h * .7 + Math.sin(a) * h * .25 - (1 - open) * -h); g.lineTo(x + Math.cos(a) * w * 1.05, y - h * 1.05 + Math.sin(a) * h * .5); } g.stroke();
    g.lineWidth = w * .035; g.beginPath(); g.moveTo(x - w * 1.05, y - h * 1.5); g.quadraticCurveTo(x, y - h * 2.6, x + w * 1.05, y - h * 1.5); g.stroke(); });
}
// ---------- vinger (engel) ----------
function wing(L, x, y, s, dir = 1, col = P.gold) {
  for (let i = 0; i < 5; i++) {
    let a = -1.35 + i * .3; if (dir < 0) a = Math.PI - a;
    G(L, petalP(x, y, a, 0, (180 - i * 20) * s, 30 * s), i % 2 ? col : mixHex(col, '#ffffff', .3), true);
  }
}
