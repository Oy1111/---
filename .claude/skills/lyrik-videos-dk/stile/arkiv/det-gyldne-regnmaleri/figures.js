// ============ Figurer og malede genstande (tegnes groft i base; penslen gør resten) ============
function glow(c, x, y, r, col, a = 1, mode = 'lighter') {
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, hexA(col, a)); g.addColorStop(.4, hexA(col, a * .45)); g.addColorStop(1, hexA(col, 0));
  c.save(); c.globalCompositeOperation = mode; c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
}
function vgrad(c, x0, y0, x1, y1, stops) { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, col]) => g.addColorStop(o, col)); return g; }
function blob(c, x, y, rx, ry, col, rot = 0) { c.fillStyle = col; c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, 7); c.fill(); }
function poly(c, pts, fill) { c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.closePath(); c.fillStyle = fill; c.fill(); }
function capsule(c, a, b, r1, r2, fill) {
  const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
  c.fillStyle = fill; c.beginPath();
  c.moveTo(a[0] + nx * r1, a[1] + ny * r1); c.lineTo(b[0] + nx * r2, b[1] + ny * r2);
  c.arc(b[0], b[1], r2, Math.atan2(ny, nx), Math.atan2(ny, nx) + Math.PI, false);
  c.lineTo(a[0] - nx * r1, a[1] - ny * r1);
  c.arc(a[0], a[1], r1, Math.atan2(-ny, -nx), Math.atan2(-ny, -nx) + Math.PI, false);
  c.fill();
}
// røget, malet baggrund i coverets ånd
function smokeField(c, t, x0, y0, w, h, cols, n = 26, seed = 1, drift = 1) {
  for (let i = 0; i < n; i++) {
    const x = x0 + rnd(seed + i * 3.1) * w + Math.sin(t * .25 * drift + i) * 40, y = y0 + rnd(seed + i * 5.3) * h + Math.cos(t * .2 * drift + i * 1.7) * 30;
    const r = rr(seed + i * 7.9, w * .12, w * .34), col = cols[i % cols.length];
    const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, hexA(col, .5)); g.addColorStop(1, hexA(col, 0));
    c.fillStyle = g; c.fillRect(x - r, y - r, 2 * r, 2 * r);
  }
}
// ----- menneskefigur ud fra led-punkter -----
// pose: {head, neck, sh:[l,r], el:[l,r], ha:[l,r], hip, kn:[l,r], ft:[l,r]} i lokale enheder (højde ~ 1000)
function limb(c, a, b, d, ra, rb, rd, fill) { capsule(c, a, b, ra, rb, fill); capsule(c, b, d, rb, rd, fill); }
function figure(c, pose, o) {
  const s = o.s || 1, X = o.x || 0, Y = o.y || 0, fl = o.flip ? -1 : 1;
  const p = q => [X + q[0] * s * fl, Y + q[1] * s];
  const man = o.kind === 'man', back = !!o.back, L = (o.lightDir || 1) * fl;
  const skin = o.skin || '#4e301c', skinL = o.skinL || '#9a6a3c';
  const dress = o.dress || P.mint, dressD = o.dressD || P.mintD, hair = o.hair || '#0e0906';
  const suit = o.top || '#16110d', suitL = o.topL || '#4a3a28';
  const gx = (a, b2) => vgrad(c, X - 160 * s * L, 0, X + 160 * s * L, 0, [[0, a], [.55, a], [1, b2]]);
  const SK = gx(skin, skinL), CL = man ? gx(suit, suitL) : gx(dressD, dress);
  const sh0 = p(pose.sh[0]), sh1 = p(pose.sh[1]), hp = p(pose.hip), nk = p(pose.neck), hd = p(pose.head);
  const kn = pose.kn.map(p), ft = pose.ft.map(p), el = pose.el.map(p), ha = pose.ha.map(p);
  const arm = i => { limb(c, i ? sh1 : sh0, el[i], ha[i], 15 * s * (man ? 1.35 : 1), 12 * s * (man ? 1.3 : 1), 9 * s * (man ? 1.2 : 1), man || o.sleeves ? CL : SK); blob(c, ha[i][0], ha[i][1] + 6 * s, 10 * s, 14 * s, SK); };
  // ben
  if (!o.noLegs) for (const i of [0, 1]) {
    const hpi = [hp[0] + (i ? 22 : -22) * s * fl, hp[1]];
    if (man) limb(c, hpi, kn[i], ft[i], 30 * s, 25 * s, 21 * s, gx('#0f0c0a', '#3a2e22'));
    else limb(c, hpi, kn[i], ft[i], 24 * s, 16 * s, 9 * s, SK);
    if (o.shoes) blob(c, ft[i][0] + 12 * s * fl, ft[i][1] + 4 * s, 22 * s, 9 * s, o.shoes);
  }
  arm(0);
  capsule(c, nk, [hd[0], hd[1] + 30 * s], 14 * s, 14 * s, SK);
  if (man) {
    // jakke: brede skuldre, smal talje, revers med lys skjorte
    c.beginPath(); c.moveTo(sh0[0] - 10 * s * fl, sh0[1] - 2 * s); c.quadraticCurveTo(nk[0], nk[1] + 10 * s, sh1[0] + 10 * s * fl, sh1[1] - 2 * s);
    c.lineTo(hp[0] + 58 * s * fl, hp[1] - 70 * s); c.lineTo(hp[0] + 66 * s * fl, hp[1] + 40 * s); c.lineTo(hp[0] - 66 * s * fl, hp[1] + 40 * s); c.lineTo(hp[0] - 58 * s * fl, hp[1] - 70 * s); c.closePath();
    c.fillStyle = CL; c.fill();
    if (!back) { poly(c, [[nk[0] - 20 * s, nk[1] + 14 * s], [nk[0] + 20 * s, nk[1] + 14 * s], [nk[0] + 3 * s, nk[1] + 190 * s], [nk[0] - 3 * s, nk[1] + 190 * s]], '#cbbd9a'); }
  } else {
    const kY = Math.max(kn[0][1], kn[1][1]), hemY = kY + (o.hem ?? 70) * s, sway = (o.sway || 0) * s;
    const hl = Math.min(kn[0][0], kn[1][0]) - 60 * s + sway, hr = Math.max(kn[0][0], kn[1][0]) + 60 * s + sway;
    c.beginPath(); c.moveTo(sh0[0], sh0[1] + 6 * s);
    if (o.halter) { c.lineTo(nk[0] - 8 * s, nk[1]); c.lineTo(nk[0] + 8 * s, nk[1]); } else c.quadraticCurveTo(nk[0], nk[1] + 36 * s, sh1[0], sh1[1] + 6 * s);
    c.lineTo(sh1[0], sh1[1] + 6 * s);
    c.quadraticCurveTo(hp[0] + 40 * s * fl, hp[1] - 150 * s, hp[0] + 46 * s * fl, hp[1] - 40 * s);
    c.quadraticCurveTo(hr - 20 * s, hemY - 160 * s, hr, hemY);
    for (let k = 0; k <= 8; k++) { const u = k / 8; c.lineTo(lerp(hr, hl, u), hemY + Math.sin(u * 9 + (o.t || 0) * 2.4) * 8 * s); }
    c.quadraticCurveTo(hl + 20 * s, hemY - 160 * s, hp[0] - 46 * s * fl, hp[1] - 40 * s);
    c.quadraticCurveTo(hp[0] - 40 * s * fl, hp[1] - 150 * s, sh0[0], sh0[1] + 6 * s); c.closePath();
    c.fillStyle = CL; c.fill();
    // fold-lys i skørtet
    c.strokeStyle = hexA('#eef6e6', .28); c.lineWidth = 8 * s; c.beginPath(); c.moveTo(hp[0] + 20 * s * L, hp[1] - 30 * s); c.quadraticCurveTo(hp[0] + 40 * s * L, hp[1] + 120 * s, hr - 40 * s, hemY - 10 * s); c.stroke();
    if (o.scarf) { c.strokeStyle = hexA(dress, .95); c.lineWidth = 12 * s; c.lineCap = 'round'; c.beginPath(); c.moveTo(nk[0], nk[1] + 4 * s); c.quadraticCurveTo(nk[0] - 50 * s * fl, nk[1] + 120 * s, nk[0] - (80 + Math.sin((o.t || 0) * 3) * 22) * s * fl, nk[1] + 250 * s); c.stroke(); }
  }
  arm(1);
  // hoved
  const R = 44 * s;
  c.fillStyle = SK; c.beginPath(); c.ellipse(hd[0], hd[1], R * .86, R * 1.06, 0, 0, 7); c.fill();
  if (!back) {
    // ansigtsskygge på skyggesiden + let skæg/kæbelinje
    c.fillStyle = hexA('#1a0e06', .35); c.beginPath(); c.ellipse(hd[0] - R * .3 * L, hd[1] + R * .1, R * .5, R * .95, 0, 0, 7); c.fill();
    c.fillStyle = hexA('#1a0e06', .4); c.fillRect(hd[0] - R * .45, hd[1] - R * .12, R * .9, R * .12); // øjenpartiet
    if (man) { c.fillStyle = hexA('#0e0805', .55); c.beginPath(); c.ellipse(hd[0], hd[1] + R * .55, R * .62, R * .45, 0, 0, Math.PI); c.fill(); }
  }
  c.fillStyle = hair;
  if (man) { c.beginPath(); c.ellipse(hd[0], hd[1] - R * .35, R * .9, R * .74, 0, Math.PI * 1.02, Math.PI * 1.98); c.fill(); if (back) { c.globalAlpha = .7; blob(c, hd[0], hd[1] - R * .05, R * .84, R * .9, hair); c.globalAlpha = 1; } }
  else {
    c.beginPath(); c.ellipse(hd[0], hd[1] - R * .22, R * .96, R * .9, 0, Math.PI * 1.0, Math.PI * 2.0); c.fill();
    if (back) blob(c, hd[0], hd[1], R * .9, R * 1.02, hair);
    const bx = hd[0] - (o.bunSide ?? 6) * s * fl, by = hd[1] - R * 1.12;
    blob(c, bx, by, R * .66, R * .54, hair);
    for (let k = 0; k < 8; k++) blob(c, bx + Math.cos(k * 1.3) * R * .6, by + Math.sin(k * 1.9) * R * .42, 9 * s, 11 * s, hair);
    if (o.earring) blob(c, hd[0] + R * .8 * fl, hd[1] + R * .5, 5 * s, 7 * s, P.pale);
  }
  // rim light fra lyskilden
  if (o.rim !== false) {
    c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = hexA(o.rimCol || '#ffd890', o.rimA ?? .35); c.lineWidth = 5 * s;
    c.beginPath(); c.ellipse(hd[0], hd[1], R * .9, R * 1.08, 0, L > 0 ? -1.3 : Math.PI - .5, L > 0 ? .5 : Math.PI + 1.3); c.stroke();
    c.beginPath(); c.moveTo((L > 0 ? sh1 : sh0)[0], (L > 0 ? sh1 : sh0)[1]); c.lineTo(hp[0] + 50 * s * L, hp[1]); c.stroke(); c.restore();
  }
}
// standard-poser (lokale enheder, fødder ved y=0, hoved ved ~ -1000)
const POSE = {
  stand: { head: [0, -930], neck: [0, -850], sh: [[-62, -820], [62, -820]], el: [[-84, -650], [84, -650]], ha: [[-80, -500], [86, -495]], hip: [0, -520], kn: [[-28, -270], [28, -270]], ft: [[-34, 0], [34, 0]] },
  seatBar: { head: [0, -930], neck: [-4, -850], sh: [[-62, -815], [60, -818]], el: [[-96, -660], [108, -650]], ha: [[-30, -600], [150, -610]], hip: [0, -520], kn: [[50, -480], [80, -470]], ft: [[40, -230], [80, -240]] },
  dance: { head: [10, -940], neck: [6, -860], sh: [[-58, -830], [66, -834]], el: [[-150, -950], [150, -930]], ha: [[-120, -1090], [200, -1060]], hip: [0, -520], kn: [[-50, -270], [60, -280]], ft: [[-90, 0], [90, -30]] },
  walk: { head: [10, -930], neck: [6, -850], sh: [[-56, -820], [66, -822]], el: [[-90, -660], [110, -660]], ha: [[-80, -510], [120, -520]], hip: [0, -520], kn: [[-60, -270], [70, -280]], ft: [[-120, 0], [110, -10]] },
  sit: { head: [0, -640], neck: [0, -560], sh: [[-62, -530], [62, -530]], el: [[-90, -380], [92, -380]], ha: [[-60, -250], [70, -250]], hip: [0, -230], kn: [[-60, -330], [60, -330]], ft: [[-80, -30], [80, -30]] },
};
function lerpPose(a, b, k) {
  const L = (u, v) => Array.isArray(u[0]) ? u.map((q, i) => L(q, v[i])) : [lerp(u[0], v[0], k), lerp(u[1], v[1], k)];
  const o = {}; for (const key in a) o[key] = L(a[key], b[key]); return o;
}
// Dave (malet fra foto): udklip + rim light
function daveImg(c, key, x, y, h, o = {}) {
  const im = IMG[key]; if (!im) return; const w = h * im.width / im.height;
  c.save(); if (o.flip) { c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0); }
  c.globalAlpha = o.a ?? 1; c.drawImage(im, x - w / 2, y - h, w, h); c.restore();
}

// Hende siddende på en barstol, set bagfra (halterneck-kjole med åben ryg). (x,y)=sædets midte, s=skala (1 => ~900 px høj)
function womanSeatBack(c, x, y, s, t, o = {}) {
  const turn = o.turn || 0, dress = o.dress || P.mint, dressD = o.dressD || '#3f5a45', skin = '#5a3820', skinL = '#a8733f', hair = '#0f0a06';
  const S = v => v * s;
  // stol: sæde, stang, fodring
  c.fillStyle = '#0b0805'; c.fillRect(x - S(9), y, S(18), S(470));
  c.strokeStyle = '#3a2a16'; c.lineWidth = S(8); c.beginPath(); c.ellipse(x, y + S(300), S(70), S(16), 0, 0, 7); c.stroke();
  blob(c, x, y + S(470), S(95), S(18), '#0b0805');
  // ben: ét synligt underben med sko på fodringen
  capsule(c, [x + S(60), y + S(40)], [x + S(78), y + S(290)], S(30), S(20), vgrad(c, x, 0, x + S(120), 0, [[0, skin], [1, skinL]]));
  blob(c, x + S(92), y + S(298), S(34), S(12), '#1a120a');
  // kjolen over sædet (draperet)
  c.fillStyle = vgrad(c, x - S(140), 0, x + S(160), 0, [[0, dressD], [.65, dress], [1, '#d6ead0']]);
  c.beginPath(); c.moveTo(x - S(58), y - S(300));
  c.quadraticCurveTo(x - S(78), y - S(120), x - S(118), y + S(20));
  for (let k = 0; k <= 8; k++) { const u = k / 8; c.lineTo(x - S(124) + u * S(262), y + S(64) + Math.sin(u * 8 + t * 2.2) * S(7)); }
  c.quadraticCurveTo(x + S(96), y - S(120), x + S(62), y - S(300)); c.closePath(); c.fill();
  // fold-lys
  c.strokeStyle = hexA('#e8f4e0', .35); c.lineWidth = S(10); c.beginPath(); c.moveTo(x + S(30), y - S(250)); c.quadraticCurveTo(x + S(50), y - S(80), x + S(70), y + S(50)); c.stroke();
  // ryg (hud) med V-formet åben ryg
  const backG = vgrad(c, x - S(100), 0, x + S(110), 0, [[0, skin], [.6, '#7a4f2e'], [1, skinL]]);
  c.fillStyle = backG; c.beginPath(); c.moveTo(x - S(92), y - S(560)); c.quadraticCurveTo(x, y - S(585), x + S(94), y - S(562));
  c.quadraticCurveTo(x + S(84), y - S(430), x + S(36), y - S(300)); c.lineTo(x - S(34), y - S(300)); c.quadraticCurveTo(x - S(84), y - S(430), x - S(92), y - S(560)); c.fill();
  // kjolens sider op over ryggen (halter)
  c.fillStyle = vgrad(c, x - S(100), 0, x + S(110), 0, [[0, dressD], [1, dress]]);
  poly(c, [[x - S(96), y - S(520)], [x - S(40), y - S(300)], [x - S(64), y - S(300)], [x - S(104), y - S(470)]], c.fillStyle);
  poly(c, [[x + S(98), y - S(520)], [x + S(42), y - S(300)], [x + S(66), y - S(300)], [x + S(106), y - S(470)]], c.fillStyle);
  // rygsøjle-skygge og skulderblade
  c.strokeStyle = hexA('#2a170a', .55); c.lineWidth = S(7); c.beginPath(); c.moveTo(x, y - S(560)); c.quadraticCurveTo(x + S(4), y - S(430), x, y - S(310)); c.stroke();
  blob(c, x + S(46), y - S(500), S(26), S(36), hexA('#c78b52', .35), .3);
  // overarme (underarmene hviler på disken, skjult)
  const armG = vgrad(c, x - S(140), 0, x + S(150), 0, [[0, skin], [1, skinL]]);
  capsule(c, [x - S(100), y - S(548)], [x - S(126), y - S(380)], S(26), S(21), armG);
  capsule(c, [x + S(102), y - S(548)], [x + S(130), y - S(384)], S(26), S(21), armG);
  // nakke + hoved (drejer mod venstre/vindue)
  capsule(c, [x, y - S(570)], [x - S(4) - turn * S(8), y - S(640)], S(24), S(23), vgrad(c, x - S(30), 0, x + S(30), 0, [[0, skin], [1, skinL]]));
  const hx = x - turn * S(14), hy = y - S(700);
  blob(c, hx, hy, S(50), S(60), skin);
  if (turn > 0) blob(c, hx - S(36) * turn, hy + S(14), S(18) * turn, S(30), hexA('#b07a46', turn)); // kind i profil
  c.fillStyle = hair; c.beginPath(); c.ellipse(hx, hy - S(8), S(54), S(60), 0, 0, 7); c.fill();
  blob(c, hx + S(4), hy - S(70), S(44), S(36), hair);
  for (let k = 0; k < 9; k++) blob(c, hx + S(4) + Math.cos(k * 1.4) * S(40), hy - S(74) + Math.sin(k * 2.1) * S(28), S(11), S(13), hair);
  blob(c, hx + S(40), hy + S(14), S(7), S(10), '#c9a85a'); // ørering (lys)
  // halter-bånd: to bånd fra nakken ned ad ryggen
  c.strokeStyle = dress; c.lineCap = 'round'; c.lineWidth = S(13);
  for (const d of [-1, 1]) { c.beginPath(); c.moveTo(x + d * S(6), y - S(600)); c.quadraticCurveTo(x + d * S(26), y - S(470), x + d * S(18) + Math.sin(t * 2.5 + d) * S(14), y - S(380)); c.stroke(); }
  // rim light fra lampen (højre side)
  c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = hexA('#ffd890', .35); c.lineWidth = S(8);
  c.beginPath(); c.moveTo(x + S(100), y - S(560)); c.quadraticCurveTo(x + S(88), y - S(430), x + S(40), y - S(300)); c.stroke();
  c.beginPath(); c.arc(hx, hy - S(8), S(55), -1.2, .4); c.stroke(); c.restore();
}
Object.assign(POSE, {
  wave: { head: [0, -930], neck: [0, -850], sh: [[-62, -820], [62, -820]], el: [[-84, -650], [150, -900]], ha: [[-80, -500], [190, -1050]], hip: [0, -520], kn: [[-28, -270], [28, -270]], ft: [[-34, 0], [34, 0]] },
  bow: { head: [4, -770], neck: [2, -800], sh: [[-66, -770], [66, -772]], el: [[-150, -700], [40, -690]], ha: [[-230, -650], [-10, -720]], hip: [0, -520], kn: [[-28, -270], [28, -270]], ft: [[-34, 0], [34, 0]] },
  reach: { head: [6, -930], neck: [4, -850], sh: [[-62, -820], [62, -820]], el: [[-84, -650], [140, -720]], ha: [[-80, -500], [230, -700]], hip: [0, -520], kn: [[-28, -270], [28, -270]], ft: [[-34, 0], [34, 0]] },
});
// mand i mørkt jakkesæt (generisk silhuet, ingen ansigtstræk)
function man(c, pose, o) { figure(c, pose, { kind: 'man', top: '#15100c', topL: '#4a3a28', skin: '#4a2e1c', skinL: '#8a5a34', hair: '#0b0806', ...o }); }

// Hendes profil (vender mod venstre), lokale koordinater med øret i (0,0). laugh 0..1, eyeOpen 0..1
function profileHead(c, x, y, s, o = {}) {
  const laugh = o.laugh || 0, tilt = o.tilt || 0;
  c.save(); c.translate(x, y); c.scale(s, s);
  // hals/skuldre (står stille)
  c.fillStyle = vgrad(c, -200, 0, 200, 0, [[0, '#b27a44'], [.5, '#7a4e2c'], [1, '#3e2414']]);
  c.beginPath(); c.moveTo(-95, 250); c.lineTo(-110, 430); c.quadraticCurveTo(-250, 470, -300, 640); c.lineTo(320, 640); c.quadraticCurveTo(250, 470, 75, 430); c.lineTo(70, 220); c.closePath(); c.fill();
  c.strokeStyle = P.mint; c.lineWidth = 26; c.beginPath(); c.moveTo(-60, 300); c.quadraticCurveTo(-140, 470, -220, 640); c.stroke(); c.beginPath(); c.moveTo(40, 290); c.quadraticCurveTo(120, 460, 200, 640); c.stroke();
  // hovedet (vipper bagover når hun griner)
  c.translate(0, 200); c.rotate(-tilt); c.translate(0, -200);
  const mo = laugh * 22;
  const skin = vgrad(c, -250, 0, 120, 0, [[0, '#c48a50'], [.35, '#9a6638'], [1, '#4a2c18']]);
  c.fillStyle = skin; c.beginPath();
  c.moveTo(-60, -252); c.quadraticCurveTo(-150, -215, -182, -130); c.quadraticCurveTo(-196, -88, -190, -70);
  c.quadraticCurveTo(-200, -45, -214, -18); c.quadraticCurveTo(-246, 12, -240, 22); c.quadraticCurveTo(-232, 34, -212, 34);
  c.quadraticCurveTo(-206, 46, -214, 58); c.quadraticCurveTo(-218, 66, -206, 72);
  c.lineTo(-200, 76 + mo * .3); c.quadraticCurveTo(-214, 90 + mo, -206, 100 + mo);
  c.quadraticCurveTo(-190, 112 + mo, -196, 128 + mo); c.quadraticCurveTo(-204, 160 + mo, -168, 182 + mo * .6);
  c.quadraticCurveTo(-110, 196, -70, 176); c.lineTo(-95, 260); c.lineTo(70, 240);
  c.quadraticCurveTo(140, 100, 130, -40); c.quadraticCurveTo(110, -200, -60, -252); c.fill();
  // mund (åben ved grin: mørk spalte + tænder)
  if (laugh > .05) { c.fillStyle = '#2a0f08'; c.beginPath(); c.moveTo(-208, 74); c.quadraticCurveTo(-190, 80 + mo * .7, -170, 78 + mo * .4); c.quadraticCurveTo(-190, 92 + mo, -204, 96 + mo * .9); c.closePath(); c.fill();
    c.fillStyle = hexA('#f2e6cc', .9); c.beginPath(); c.moveTo(-206, 75); c.quadraticCurveTo(-190, 80, -176, 79); c.lineTo(-178, 85); c.quadraticCurveTo(-192, 86, -205, 81); c.closePath(); c.fill(); }
  // læber
  c.fillStyle = '#7a3a26'; c.beginPath(); c.ellipse(-208, 66, 10, 7, -.3, 0, 7); c.fill(); c.beginPath(); c.ellipse(-204, 98 + mo, 10, 8, .3, 0, 7); c.fill();
  // kind-lys + kæbeskygge
  glow(c, -150, 20, 70, '#ffcf96', .35, 'source-over');
  { const jg = c.createRadialGradient(-30, 150, 10, -30, 150, 120); jg.addColorStop(0, hexA('#2a160a', .35)); jg.addColorStop(1, hexA('#2a160a', 0)); c.fillStyle = jg; c.fillRect(-150, 30, 240, 240); }
  // øje: grinende halvmåne eller åbent
  c.strokeStyle = '#1a0c06'; c.lineWidth = 6; c.lineCap = 'round';
  if (laugh > .4) { c.beginPath(); c.arc(-160, -48, 22, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(-178 + i * 6, -58 - i * 2); c.lineTo(-188 + i * 6, -70 - i * 2); c.stroke(); } }
  else { c.fillStyle = '#f0e2c8'; c.beginPath(); c.moveTo(-182, -52); c.quadraticCurveTo(-166, -66, -146, -54); c.quadraticCurveTo(-164, -42, -182, -52); c.fill(); blob(c, -174, -53, 8, 9, '#2a160a'); c.beginPath(); c.moveTo(-186, -54); c.quadraticCurveTo(-166, -72, -140, -56); c.stroke(); }
  c.strokeStyle = '#140a05'; c.lineWidth = 11; c.beginPath(); c.moveTo(-190, -92); c.quadraticCurveTo(-160, -108, -120, -98); c.stroke();
  // hår: dækker baghovedet, hårgrænse ved tindingen, knold
  c.fillStyle = '#0e0906'; c.beginPath(); c.moveTo(-70, -256); c.quadraticCurveTo(-140, -230, -150, -180); c.quadraticCurveTo(-100, -170, -60, -120); c.quadraticCurveTo(-30, -80, -20, -30);
  c.quadraticCurveTo(10, 60, 60, 200); c.quadraticCurveTo(150, 90, 140, -60); c.quadraticCurveTo(120, -220, -70, -256); c.fill();
  blob(c, 110, -230, 96, 84, '#0e0906'); for (let i = 0; i < 12; i++) blob(c, 110 + Math.cos(i * 1.1) * 88, -230 + Math.sin(i * 1.7) * 70, 18, 22, '#120b07');
  // øre + ørering
  c.fillStyle = '#7a4a28'; c.beginPath(); c.ellipse(10, 10, 24, 40, .1, 0, 7); c.fill(); c.fillStyle = '#4a2a16'; c.beginPath(); c.ellipse(14, 12, 11, 22, .1, 0, 7); c.fill();
  blob(c, 14, 66 + Math.sin((o.t || 0) * 4) * 4, 10, 16, '#e2c060'); glow(c, 14, 66, 40, '#fff0b0', .5);
  // rim light langs profilen (lys fra venstre)
  c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = hexA('#ffe2a8', .5); c.lineWidth = 7;
  c.beginPath(); c.moveTo(-60, -252); c.quadraticCurveTo(-150, -215, -182, -130); c.quadraticCurveTo(-196, -88, -190, -70); c.quadraticCurveTo(-200, -45, -214, -18); c.quadraticCurveTo(-246, 12, -240, 22); c.stroke(); c.restore();
  c.restore();
}
// Et øje set forfra i ekstremt nærbillede. open 0..1
function bigEye(c, x, y, s, o = {}) {
  const op = o.open ?? 1, t = o.t || 0;
  c.save(); c.translate(x, y); c.scale(s, s);
  c.fillStyle = vgrad(c, 0, -500, 0, 500, [[0, '#7a4c2a'], [.5, '#a2683a'], [1, '#5a341c']]); c.fillRect(-700, -700, 1400, 1400);
  glow(c, -200, -260, 420, '#d8a066', .3, 'source-over');
  // bryn
  c.strokeStyle = '#120a05'; c.lineCap = 'round';
  for (let i = 0; i < 26; i++) { const u = i / 25; c.lineWidth = 16 - u * 8; c.beginPath(); const bx = lerp(-420, 400, u), by = -330 - Math.sin(u * Math.PI) * 70; c.moveTo(bx, by + 18); c.lineTo(bx + 30, by - 14); c.stroke(); }
  // øjenlåg-fold
  c.strokeStyle = hexA('#3a1e0e', .7); c.lineWidth = 12; c.beginPath(); c.moveTo(-400, -60); c.quadraticCurveTo(0, -300, 400, -70); c.stroke();
  // øjets form (mandel)
  const up = lerp(0, 190, op), lo = lerp(0, 120, op);
  c.save(); c.beginPath(); c.moveTo(-390, 0); c.quadraticCurveTo(-60, -up * 1.6, 390, -20); c.quadraticCurveTo(60, lo * 1.5, -390, 0); c.closePath(); c.clip();
  c.fillStyle = vgrad(c, 0, -200, 0, 150, [[0, '#a8906a'], [.45, '#dccaa4'], [1, '#a89070']]); c.fillRect(-400, -300, 800, 500);
  // iris
  const ir = 150; const g = c.createRadialGradient(0, -10, 20, 0, -10, ir);
  g.addColorStop(0, '#1a0c04'); g.addColorStop(.38, '#2a1408'); g.addColorStop(.42, '#7a4a1c'); g.addColorStop(.75, '#b07a32'); g.addColorStop(.93, '#5a3412'); g.addColorStop(1, '#1e0e05');
  c.fillStyle = g; c.beginPath(); c.arc(0, -10, ir, 0, 7); c.fill();
  c.strokeStyle = hexA('#e2b060', .35); c.lineWidth = 3; for (let i = 0; i < 70; i++) { const a = i / 70 * Math.PI * 2 + rnd(i) * .05; c.beginPath(); c.moveTo(Math.cos(a) * 64, -10 + Math.sin(a) * 64); c.lineTo(Math.cos(a) * (120 + rnd(i * 3) * 24), -10 + Math.sin(a) * (120 + rnd(i * 3) * 24)); c.stroke(); }
  blob(c, 0, -10, 62, 62, '#080402');
  // spejling i hornhinden: lampe-lys og hans lille silhuet
  if (o.reflect) { glow(c, 30, -40, 60, '#ffe2a0', .8); c.fillStyle = hexA('#2a1a0a', .9); blob(c, 30, -48, 9, 11, '#0e0805'); c.beginPath(); c.moveTo(18, -36); c.lineTo(42, -36); c.lineTo(46, 0); c.lineTo(14, 0); c.closePath(); c.fill(); }
  // skygge fra øvre låg
  c.fillStyle = hexA('#2a1408', .45); c.beginPath(); c.moveTo(-400, -60); c.quadraticCurveTo(0, -up * 1.6 - 40, 400, -80); c.lineTo(400, -300); c.lineTo(-400, -300); c.closePath(); c.fill();
  c.restore();
  // vipper
  c.strokeStyle = '#0c0603'; c.lineWidth = 9; c.beginPath(); c.moveTo(-390, 0); c.quadraticCurveTo(-60, -up * 1.6, 390, -20); c.stroke();
  for (let i = 0; i < 22; i++) { const u = i / 21, px = lerp(-370, 370, u), py = -(up * 1.6) * 2 * u * (1 - u) * 1.0 - 10 * (1 - u) - 4; c.lineWidth = 5; c.beginPath(); c.moveTo(px, py); c.quadraticCurveTo(px + 14 * (u - .5) * 4, py - 40, px + 30 * (u - .4), py - 70 * op - 6); c.stroke(); }
  c.restore();
}

Object.assign(POSE, {
  sitBack: { head: [0, -480], neck: [0, -405], sh: [[-62, -375], [62, -375]], el: [[-92, -225], [94, -225]], ha: [[-74, -110], [82, -110]], hip: [0, -60], kn: [[-50, -40], [50, -40]], ft: [[-50, -20], [50, -20]] },
  danceB: { head: [-12, -935], neck: [-6, -858], sh: [[-64, -828], [58, -830]], el: [[-170, -760], [120, -980]], ha: [[-260, -800], [60, -1120]], hip: [10, -520], kn: [[-40, -280], [70, -250]], ft: [[-60, 0], [150, -60]] },
  walkBack: { head: [0, -930], neck: [0, -850], sh: [[-62, -820], [62, -820]], el: [[-80, -660], [86, -660]], ha: [[-70, -520], [90, -515]], hip: [0, -520], kn: [[-30, -260], [32, -280]], ft: [[-36, 0], [40, -14]] },
  holdUp: { head: [0, -930], neck: [0, -850], sh: [[-62, -820], [62, -820]], el: [[-80, -660], [120, -760]], ha: [[-60, -520], [80, -900]], hip: [0, -520], kn: [[-30, -260], [32, -280]], ft: [[-36, 0], [40, -14]] },
});
