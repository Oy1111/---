// ============ SCENER: 25 medaljoner i de to lancetter + kamera ============
// Slot k: lancet skifter (k lige = højre, ulige = venstre), 640 verdensenheder op pr. slot.
const OUT_T0 = 50.1; // outro: titel-ringen i rosen lyser -> kortet
const SLOT = k => ({ x: k % 2 ? -LX : LX, y: -1550 - 640 * k });
// radial styrings-gradient (lys/frost/tænd) – v0 i midten, v1 ved r
function KR(L, x, y, r, mode, v0 = 1, v1 = 0, r0 = 0) {
  if (r <= 0) return;
  L.k(c => { const g = c.createRadialGradient(x, y, r0, x, y, r); g.addColorStop(0, modeCol(mode, v0)); g.addColorStop(1, modeCol(mode, v1)); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); }, mode, 1);
}
// glas-bogstaver i verdenen (tal på trøjer, OG, IOU …)
function GT(L, txt, x, y, px, col, font = 'GG', nocut = true, stroke = 0) {
  for (const c of [L.d, L.f]) { c.font = `900 ${px}px ${font}`; c.textAlign = 'center'; c.textBaseline = 'middle'; }
  if (stroke) { L.d.lineWidth = stroke; L.d.strokeStyle = P.lead; L.d.strokeText(txt, x, y); }
  L.d.fillStyle = col; L.d.fillText(txt, x, y); L.f.fillStyle = nocut ? '#ff0000' : '#000'; L.f.fillText(txt, x, y);
}
const medP = (shape, x, y, R) => shape === 'circle' ? circ(x, y, R) : shape === 'quatre' ? quatreP(x, y, R) : lozP(x, y, R, R * 1.2);
function flameP(x, y, w, h) { return c => { c.moveTo(x, y - h); c.bezierCurveTo(x + w * .2, y - h * .5, x + w, y - h * .2, x + w * .6, y + h * .15); c.quadraticCurveTo(x, y + h * .45, x - w * .6, y + h * .15); c.bezierCurveTo(x - w, y - h * .2, x - w * .2, y - h * .5, x, y - h); c.closePath(); }; }
function addPanel(k, name, shape, R, field, ring, content) {
  const s = SLOT(k);
  PANELS.push({ name, k, x: s.x, y: s.y, R, ext: R * (shape === 'loz' ? 1.25 : 1) + 160, draw: (L, tt) => medallion(L, shape, s.x, s.y, R, field, ring, () => content(L, tt, s.x, s.y, R)) });
}
// tænd panelet stykke for stykke (bølge fra (ox,oy)) – før t0 er det mørkt glas
function revealWave(L, tt, t0, x, y, R, shape = 'circle', dur = .7, ox = 0, oy = 0) {
  const k = after(tt, t0, dur); if (k >= 1) return;
  L.k(medP(shape, x, y, R + 50), 'unlit', 1);
  if (k > 0) KR(L, x + ox, y + oy, (R * 2.4) * k + 1, 'lit', 1, Math.max(0, 1 - 1 / (k * 3 + .01)) * 0 + 0, 0);
}

PANELS.push({ name: 'rose', x: 0, y: 0, R: RR, ext: RR + 200, draw: (L, tt) => drawRose(L, tt) });

// ---- k0 · L1 "Don't let my heart turn cold": hjerte i hænder, flammerne går ud, frost ----
addPanel(0, 'heart', 'circle', 330, P.night, P.ruby, (L, tt, x, y, R) => {
  const tH = wt(1, 3), tC = wt(1, 5), cold = after(tt, tC - .05, .9);
  for (let i = 0; i < 16; i++) { const a = i / 16 * TAU; G(L, petalP(x, y - 20, a, 150, 330, 30), i % 2 ? P.amber : P.gold); }
  for (const [dx, h, col] of [[-42, 70, P.orange], [42, 70, P.orange], [0, 110, P.amber]]) G(L, flameP(x + dx, y - 130 - h * .3, 34, h), col, true);
  G(L, heartP(x, y - 10, 140), P.ruby, true);
  G(L, ell(x - 46, y - 52, 30, 17, -.6), '#e8506a', true);
  G(L, c => { c.moveTo(x - 30, y + 70); c.quadraticCurveTo(x, y + 30, x + 30, y + 70); c.lineTo(x, y + 112); c.closePath(); }, P.rubyD, true);
  hand(L, x - 112, y + 168, 1.35, .75, 'cup', P.skin, 1);
  hand(L, x + 112, y + 168, 1.35, -.75, 'cup', P.skinL, -1);
  GR(L, g => { g.lineWidth = 5; g.strokeStyle = GRI(.5); g.beginPath(); g.arc(x + 20, y + 10, 90, -.4, 1.2); g.stroke(); g.fillStyle = GRI(.22); g.beginPath(); g.ellipse(x + 48, y + 26, 38, 60, .4, 0, TAU); g.fill(); });
  // lys: hjertet banker på "heart", flammerne slukkes og frosten kryber ud fra hjertet på "cold"
  L.k(heartP(x, y - 10, 150), 'light', .25 + .55 * pulse(tt, tH - .08, .55) + .2 * pulse(tt, tH + .35, .4));
  L.k(c => c.rect(x - 90, y - 270, 180, 170), 'unlit', cold);
  if (cold > 0) KR(L, x, y - 10, 60 + 520 * cold, 'frost', 1, 0, 40 + 300 * cold);
  if (cold > 0) L.k(heartP(x, y - 10, 150), 'light', .3 * cold);
});

// ---- k1 · L2 "Have mercy on me, have mercy on my soul": mindevindue, stjernekronen tændes ----
addPanel(1, 'portrait', 'circle', 380, P.cobalt, P.violetD, (L, tt, x, y, R) => {
  for (let i = 0; i < 24; i++) { const a = i / 24 * TAU; G(L, petalP(x, y - 130, a, 175, 420, 22), i % 2 ? P.blue : P.cobalt); }
  popFigure(L, x, y + 60, .88, { hands: 'pray', crown: 1, chain: false });
  crownLight(L, x, y + 60, .88, 7 * after(tt, wt(2, 8) - .45, 1.1) + 1.5 * after(tt, wt(2, 3) - .1, .4));
  L.k(circ(x, y - 72, 175), 'light', .3 * pulse(tt, wt(2, 3) - .1, .8) + .35 * pulse(tt, wt(2, 8) - .1, 1.2));
  revealWave(L, tt, wt(2, 0) - .35, x, y, R, 'circle', .8, 0, -150);
});

// ---- k2 · L3 "Don't let my heart turn cold": Brooklyn-vinternat, sne, frost fra kanten ----
addPanel(2, 'winter', 'circle', 330, P.night, P.cobalt, (L, tt, x, y, R) => {
  G(L, circ(x + 150, y - 190, 52), P.pearl, true);
  // rækkehuse (brownstones)
  const hs = [[-330, 20, 150], [-190, -20, 150], [-50, 10, 140], [80, -40, 160], [230, 0, 160]];
  hs.forEach(([hx, top, w], i) => {
    G(L, rect(x + hx, y + top, w, 400), i % 2 ? '#6b3a2a' : '#7c4632');
    G(L, rect(x + hx - 6, y + top - 16, w + 12, 18), P.pale, true); // sne på taget
    for (let r = 0; r < 3; r++) for (let q = 0; q < 2; q++) G(L, rect(x + hx + 24 + q * (w / 2 - 6), y + top + 34 + r * 80, w / 2 - 40, 46), rnd(i * 7 + r * 3 + q) > .35 ? P.amber : '#2a2140', true);
  });
  G(L, rect(x - 400, y + 250, 800, 120), P.pale); // sne på gaden
  // lygtepæl
  GS(L, c => { c.moveTo(x - 260, y + 260); c.lineTo(x - 260, y + 40); }, P.black, 14, true); G(L, circ(x - 260, y + 34, 22), P.amber, true);
  // faldende sne (stykker der falder)
  for (let i = 0; i < 26; i++) { const fy = pmod(rnd(i) * 700 + tt * (60 + 40 * rnd(i + 3)), 700) - 350, fx = (rnd(i + 9) - .5) * 640 + 18 * Math.sin(tt * 2 + i); G(L, circ(x + fx, y + fy, 7 + 5 * rnd(i + 4)), P.white, true); }
  const cold = after(tt, wt(3, 5) - .1, 1.0);
  if (cold > 0) L.k(c => { const g = c.createRadialGradient(x, y, R * (1.25 - 1.1 * cold), x, y, R * 1.25); g.addColorStop(0, modeCol('frost', 0)); g.addColorStop(1, modeCol('frost', 1)); c.fillStyle = g; c.beginPath(); c.arc(x, y, R * 1.3, 0, TAU); c.fill(); }, 'frost', 1);
  L.k(circ(x - 260, y + 34, 90), 'light', .35);
  revealWave(L, tt, wt(3, 0) - .45, x, y, R, 'circle', .8, 150, -190);
});

// ---- k3 · L4 "Have mercy on many men": procession af hættefigurer (Many Men) ----
addPanel(3, 'manymen', 'circle', 330, P.ruby, P.gold, (L, tt, x, y, R) => {
  G(L, rect(x - 340, y + 130, 680, 220), P.greenD);
  for (let i = 0; i < 5; i++) {
    const fx = x - 250 + i * 125, st = Math.sin(tt * 5 + i * 1.3);
    hooded(L, fx, y + 60 + (i % 2) * 10, .95, i % 2 ? P.plum : P.violetD, '#120d1a', st);
    const tl = T(4, 'many') - .15 + i * .07;
    L.k(c => c.rect(fx - 70, y - 160, 140, 340), 'unlit', 1 - after(tt, tl, .25));
  }
  L.k(circ(x, y, R), 'light', .35 * pulse(tt, T(4, 'men') - .05, .6));
});

// ---- k4 · L5 "Many, many, many, many men": rækker af hoveder tændes én række pr. "many" ----
addPanel(4, 'crowd', 'circle', 330, P.cobalt, P.violetD, (L, tt, x, y, R) => {
  for (let r = 0; r < 4; r++) {
    const ry = y - 200 + r * 120, n = 4 + r, sp = 560 / (n);
    for (let q = 0; q < n; q++) {
      const hx = x - 280 + sp * (q + .5);
      G(L, c => { c.moveTo(hx - 40, ry + 70); c.quadraticCurveTo(hx - 46, ry - 40, hx, ry - 44); c.quadraticCurveTo(hx + 46, ry - 40, hx + 40, ry + 70); c.closePath(); }, (q + r) % 2 ? P.plum : P.violetD);
      G(L, ell(hx, ry + 4, 20, 26), '#120d1a', true);
      for (const m of [-1, 1]) G(L, circ(hx + m * 8, ry, 4.5), P.amber, true);
    }
    L.k(c => c.rect(x - 340, ry - 60, 680, 128), 'unlit', 1 - after(tt, wt(5, 3 - r) - .12, .25));
  }
  // "men": øjnene gløder
  const e = after(tt, wt(5, 4) - .05, .3);
  L.k(circ(x, y, R), 'light', .25 * e + .4 * pulse(tt, wt(5, 4) - .05, .7));
});

// ---- k5 · L6 "Wish death 'pon me": ravne om månen, månen bliver blodrød, lyset dør ----
addPanel(5, 'ravens', 'circle', 330, P.night, P.violetD, (L, tt, x, y, R) => {
  const d = after(tt, wt(6, 1) - .1, .6);
  G(L, circ(x, y - 40, 150), mixHex(P.pearl, P.ruby, d), true);
  G(L, circ(x + 50, y - 80, 34), mixHex('#cfc8e0', '#8c0f26', d), true); G(L, circ(x - 60, y + 10, 22), mixHex('#d6d0e6', '#8c0f26', d), true);
  for (let i = 0; i < 5; i++) { const a = tt * (.7 + i * .08) + i * 1.25; raven(L, x + Math.cos(a) * (190 + i * 12), y - 40 + Math.sin(a) * 130, 1.35 - i * .1, tt * 9 + i, Math.cos(a + Math.PI / 2) > 0 ? 1 : -1); }
  // gravsten-bakke
  G(L, c => { c.moveTo(x - 340, y + 330); c.quadraticCurveTo(x, y + 140, x + 340, y + 330); c.closePath(); }, P.greenD);
  L.k(circ(x, y, R + 40), 'dark', .45 * d);
  L.k(circ(x, y - 40, 170), 'light', .4 * d + .3 * pulse(tt, wt(6, 1) - .1, .8));
});

// ---- k6 · L7 "Yeah, I don't cry no mo'": tåren bliver til en diamant ----
addPanel(6, 'tear', 'circle', 330, P.violetD, P.gold, (L, tt, x, y, R) => {
  eye(L, x, y - 90, 200, 1, '#6a3f22');
  const tc = wt(7, 3), k = after(tt, tc - .05, .45), ty = y + 40 + 110 * eout(k);
  if (k < .75) G(L, c => { c.moveTo(x + 60, ty - 60); c.quadraticCurveTo(x + 100, ty, x + 60, ty + 26); c.quadraticCurveTo(x + 20, ty, x + 60, ty - 60); c.closePath(); }, P.ice, true);
  const dk = after(tt, tc + .25, .35);
  if (dk > 0) { // diamant (facetter)
    const s = 70 * backOut(dk), dx = x + 60, dy = ty + 10;
    G(L, poly([dx - s, dy - s * .3, dx - s * .5, dy - s * .75, dx, dy - s * .3]), '#e9f4ff', true);
    G(L, poly([dx + s, dy - s * .3, dx + s * .5, dy - s * .75, dx, dy - s * .3]), '#bfe0ff', true);
    G(L, poly([dx - s * .5, dy - s * .75, dx + s * .5, dy - s * .75, dx, dy - s * .3]), '#ffffff', true);
    G(L, poly([dx - s, dy - s * .3, dx, dy - s * .3, dx, dy + s]), '#a9d2ff', true);
    G(L, poly([dx + s, dy - s * .3, dx, dy - s * .3, dx, dy + s]), '#d8ecff', true);
    L.k(circ(dx, dy, s * 2.2), 'light', .5 * dk + .6 * pulse(tt, wt(7, 5) - .1, .6));
  }
  for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI; G(L, petalP(x, y + 200, Math.PI + a, 60, 160, 16), i % 2 ? P.ruby : P.rubyD); }
});

// ---- k7 · L8 "I don't look to the sky no mo'": stjernehimmel der slukkes (rombe) ----
addPanel(7, 'sky', 'loz', 300, P.night, P.ruby, (L, tt, x, y, R) => {
  G(L, circ(x + 60, y - 160, 80), P.gold, true); G(L, circ(x + 95, y - 185, 70), P.night);
  const st = [[-120, -230], [-40, -120], [-170, -20], [120, 20], [10, 60], [-80, 150], [90, 170], [-150, 260], [40, 280], [150, -60], [-10, -260]];
  st.forEach(([sx, sy], i) => G(L, starP(x + sx, y + sy, 26 - (i % 3) * 5, 10, 5, rnd(i) * 3), i % 2 ? P.amber : P.white, true));
  const tS = wt(8, 5), tN = wt(8, 6);
  st.forEach(([sx, sy], i) => { L.k(circ(x + sx, y + sy, 50), 'light', .6 * pulse(tt, tS - .1 + i * .02, .5)); L.k(circ(x + sx, y + sy, 44), 'unlit', after(tt, tN + (sy + 300) / 600 * .45, .2)); });
  L.k(lozP(x, y, R + 30, R * 1.2 + 30), 'dark', .4 * after(tt, tN, .8));
});

// ---- k8 · L9 "'Cause I got it on me": brystet + kæde med stjerne-vedhæng ----
addPanel(8, 'pendant', 'circle', 360, P.cobalt, P.gold, (L, tt, x, y, R) => {
  popFigure(L, x, y - 10, 1.25, { chain: true, crown: undefined, nimbus: false, eyesOpen: true, smile: .4 });
  const ti = wt(9, 3), k = after(tt, ti - .1, .3);
  L.k(starP(x, y - 10 + 84 * 1.25, 60, 30, 5), 'light', .35 + .6 * k + .5 * pulse(tt, ti - .1, .7));
  if (k > 0) for (let i = 0; i < 10; i++) { const a = i / 10 * TAU + tt * .4; L.k(petalP(x, y + 95, a, 40, 40 + 260 * k, 16), 'light', .3 * k); }
});

// ---- k9 · L10 "I got it on me": åben hånd med en lysende stjerne ----
addPanel(9, 'handstar', 'circle', 330, P.violetD, P.ruby, (L, tt, x, y, R) => {
  for (let i = 0; i < 12; i++) { const a = i / 12 * TAU + .13; G(L, petalP(x, y - 70, a, 110, 340, 34), i % 2 ? P.plum : P.violet); }
  hand(L, x, y + 190, 2.6, 0, 'open', P.skin, 1);
  G(L, starP(x, y - 150, 100, 42, 5), P.amber, true); G(L, starP(x, y - 150, 48, 20, 5), P.white, true);
  const tg = wt(10, 1);
  L.k(starP(x, y - 150, 130, 60, 5), 'light', .4 + .6 * pulse(tt, tg - .1, .8) + .3 * after(tt, tg, .4));
  revealWave(L, tt, wt(10, 0) - .35, x, y, R, 'circle', .6, 0, -150);
});

// ---- k10 · L11 "I got it on me": stjerne-udbrud, lyset løber ud i begge lancetter ----
addPanel(10, 'radiance', 'circle', 330, P.night, P.gold, (L, tt, x, y, R) => {
  for (let i = 0; i < 16; i++) { const a = i / 16 * TAU; G(L, petalP(x, y, a, 30, i % 2 ? 250 : 330, i % 2 ? 40 : 56), i % 2 ? P.amber : P.gold, true); }
  G(L, circ(x, y, 74), P.white, true); G(L, starP(x, y, 60, 26, 8), P.amber, true);
  const ton = wt(11, 3), k = after(tt, ton - .1, 1.3);
  L.k(circ(x, y, 120), 'light', .5 + .5 * pulse(tt, ton - .1, .8));
  if (k > 0) L.k(c => { const r = 2600 * eout(k), g = c.createRadialGradient(x, y, r * .7, x, y, r); g.addColorStop(0, modeCol('light', .05)); g.addColorStop(.85, modeCol('light', .55 * (1 - k * .6))); g.addColorStop(1, modeCol('light', 0)); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); }, 'light', 1);
});

// ---- k11 · L12 "You can run up if you want": trappe der tændes nedefra og op, figur løber ----
addPanel(11, 'stairs', 'circle', 330, P.night, P.violetD, (L, tt, x, y, R) => {
  const n = 8, sw = 82, sh = 70;
  for (let i = 0; i < n; i++) { const sx = x - 330 + i * sw, sy = y + 250 - i * sh; G(L, rect(sx, sy + 26, sw, 420), i % 2 ? P.plum : P.violet); G(L, rect(sx, sy, sw, 28), i % 2 ? P.gold : P.amber, true); }
  G(L, starP(x + 230, y - 230, 56, 22), P.white, true);
  const tr = wt(12, 2), k = clamp((tt - tr + .25) / 1.3), fi = k * (n - 1.6), fx = x - 300 + fi * sw, fy = y + 240 - fi * sh;
  hooded(L, fx + 30, fy - 6, .8, P.ruby, '#140d18', Math.sin(tt * 14));
  for (let i = 0; i < n; i++) L.k(rect(x - 330 + i * sw, y + 250 - i * sh, sw, 60), 'light', .8 * after(tt, tr - .1 + i * .07, .15));
  L.k(circ(x + 230, y - 230, 110), 'light', .3 + .7 * after(tt, wt(12, 3), .3));
});

// ---- k12 · L13 "Look": et kæmpe øje åbner sig ----
addPanel(12, 'look', 'circle', 340, P.night, P.gold, (L, tt, x, y, R) => {
  for (let i = 0; i < 20; i++) { const a = i / 20 * TAU; G(L, petalP(x, y, a, 250, 360, 30), i % 2 ? P.ruby : P.rubyD); }
  const tl = wt(13, 0), o = clamp(eout(after(tt, tl - .12, .22)));
  eye(L, x, y, 250, o, P.violet);
  L.k(circ(x, y, 260), 'light', .2 + .7 * pulse(tt, tl - .1, .5));
});

// ---- k13 · L14 "It's Pop Smoke": POP-stjerne + røgspiraler ----
addPanel(13, 'smoke', 'circle', 330, P.violetD, P.gold, (L, tt, x, y, R) => {
  const tp = wt(14, 1), ts = wt(14, 2);
  for (let i = 0; i < 7; i++) {
    const sx = x + (i - 3) * 90, sy = y + 120 - Math.abs(i - 3) * 20;
    for (let j = 0; j < 4; j++) { const r = 70 - j * 12, cy2 = sy - j * 95 - (tt - ts) * 40 * after(tt, ts, .1); G(L, c => { c.arc(sx + Math.sin(j * 1.7 + i) * 30, cy2, r, 0, TAU); c.moveTo(sx + Math.sin(j * 1.7 + i) * 30 + r * .45, cy2); c.arc(sx + Math.sin(j * 1.7 + i) * 30, cy2, r * .45, 0, TAU, true); }, (i + j) % 2 ? P.smoke : '#a79fbf'); }
    L.k(c => c.rect(sx - 60, y - 340, 120, 680), 'light', .4 * after(tt, ts + Math.abs(i - 3) * .06, .3));
  }
  const pk = after(tt, tp - .08, .2);
  if (pk > 0) { G(L, starP(x, y - 40, 230 * backOut(pk), 120 * backOut(pk), 12), P.amber, true); G(L, starP(x, y - 40, 120 * pk, 70 * pk, 12), P.white, true); }
  L.k(circ(x, y - 40, 260), 'light', .7 * pulse(tt, tp - .08, .5));
});

// ---- k14 · L15 "Keep two fours like I'm Kobe": to trøjer med 24 (lilla/guld, ingen logoer) ----
function jersey(L, x, y, s, col, trim, num) {
  const S = v => v * s;
  G(L, c => { c.moveTo(x - S(70), y - S(170)); c.quadraticCurveTo(x, y - S(110), x + S(70), y - S(170)); c.lineTo(x + S(120), y - S(160)); c.quadraticCurveTo(x + S(110), y - S(80), x + S(130), y - S(40)); c.lineTo(x + S(130), y + S(180)); c.lineTo(x - S(130), y + S(180)); c.lineTo(x - S(130), y - S(40)); c.quadraticCurveTo(x - S(110), y - S(80), x - S(120), y - S(160)); c.closePath(); }, col);
  GS(L, c => { c.moveTo(x - S(70), y - S(168)); c.quadraticCurveTo(x, y - S(108), x + S(70), y - S(168)); }, trim, S(16), true);
  GS(L, c => { c.moveTo(x - S(120), y - S(160)); c.quadraticCurveTo(x - S(110), y - S(80), x - S(130), y - S(40)); c.moveTo(x + S(120), y - S(160)); c.quadraticCurveTo(x + S(110), y - S(80), x + S(130), y - S(40)); }, trim, S(14), true);
  GT(L, num, x, y + S(40), S(150), trim, 'GG', true);
}
addPanel(14, 'jerseys', 'circle', 330, P.night, P.gold, (L, tt, x, y, R) => {
  jersey(L, x - 140, y + 10, .95, P.jersey, P.jerseyG, '24');
  jersey(L, x + 140, y + 10, .95, P.jerseyG, P.jersey, '24');
  L.k(c => c.rect(x - 290, y - 200, 290, 400), 'unlit', 1 - after(tt, wt(15, 1) - .1, .2));
  L.k(c => c.rect(x, y - 200, 290, 400), 'unlit', 1 - after(tt, wt(15, 2) - .1, .2));
  L.k(circ(x, y + 40, 330), 'light', .55 * pulse(tt, wt(15, 5) - .08, .7));
});

// ---- k15 · L16 "Is you ridin' or you hidin'?": rytter med vimpel / figur bag et skjold ----
addPanel(15, 'knight', 'circle', 330, P.ruby, P.gold, (L, tt, x, y, R) => {
  const tr = wt(16, 2), th = wt(16, 5), gal = Math.sin(tt * 10) * after(tt, tr - .2, .2);
  const hx = x - 110, hy = y + 40;
  // hest (springer)
  G(L, c => { c.moveTo(hx - 110, hy + 10); c.quadraticCurveTo(hx - 170, hy + 30, hx - 160, hy + 110); c.quadraticCurveTo(hx - 140, hy + 60, hx - 106, hy + 46); c.closePath(); }, '#3a2c44', true); // hale
  for (const [lx, ph, col] of [[-80, 0, '#cfc8de'], [-50, 1.5, '#e4dff0'], [60, .7, '#cfc8de'], [90, 2.2, '#e4dff0']]) { const sw = 22 * Math.sin(tt * 10 + ph) * gal; G(L, capsule(hx + lx, hy + 40, hx + lx + sw, hy + 160, 13), col, true); G(L, rect(hx + lx + sw - 14, hy + 160, 28, 16), P.black, true); }
  G(L, ell(hx, hy + 20, 125, 60), P.pearl, true);
  G(L, c => { c.moveTo(hx + 70, hy - 20); c.quadraticCurveTo(hx + 110, hy - 110, hx + 150, hy - 130); c.lineTo(hx + 190, hy - 96); c.quadraticCurveTo(hx + 150, hy - 50, hx + 120, hy + 40); c.closePath(); }, '#e9e5f2', true);
  G(L, c => { c.moveTo(hx + 146, hy - 134); c.quadraticCurveTo(hx + 210, hy - 120, hx + 236, hy - 70); c.quadraticCurveTo(hx + 222, hy - 56, hx + 196, hy - 70); c.lineTo(hx + 176, hy - 92); c.closePath(); }, '#f3f0fa', true);
  G(L, poly([hx + 150, hy - 132, hx + 156, hy - 168, hx + 170, hy - 132]), '#d7d2e4', true);
  G(L, c => { c.moveTo(hx + 80, hy - 30); c.quadraticCurveTo(hx + 110, hy - 120, hx + 152, hy - 136); c.lineTo(hx + 140, hy - 110); c.quadraticCurveTo(hx + 112, hy - 70, hx + 100, hy - 10); c.closePath(); }, '#3a2c44', true); // man
  GR(L, g => { g.lineWidth = 4; g.beginPath(); g.arc(hx + 196, hy - 104, 5, 0, TAU); g.fill(); g.beginPath(); g.moveTo(hx - 60, hy + 4); g.quadraticCurveTo(hx, hy + 30, hx + 60, hy + 4); g.stroke(); });
  // rytter
  G(L, c => { c.moveTo(hx - 30, hy - 10); c.lineTo(hx - 70, hy - 150); c.lineTo(hx - 130, hy - 40); c.closePath(); }, P.violet); // kappe
  G(L, rrectP(hx - 40, hy - 150, 70, 130, 20), P.silver, true);
  G(L, circ(hx - 5, hy - 185, 34), '#cfd6e6', true); G(L, rect(hx - 10, hy - 196, 30, 8), P.black, true);
  // vimpel med stjerne (ikke et våben)
  GS(L, c => { c.moveTo(hx + 30, hy - 70); c.lineTo(hx + 60, hy - 300); }, P.gold, 10, true);
  G(L, poly([hx + 58, hy - 300, hx + 160, hy - 270, hx + 54, hy - 240]), P.pale, true); G(L, starP(hx + 92, hy - 270, 16, 7), P.ruby, true);
  // figur bag skjold
  const sx = x + 190, sy = y + 40;
  G(L, circ(sx - 26, sy - 150, 32), P.skin, true); G(L, rect(sx - 60, sy - 120, 70, 220), P.plum);
  G(L, c => { c.moveTo(sx - 30, sy - 140); c.lineTo(sx + 70, sy - 140); c.lineTo(sx + 70, sy + 20); c.quadraticCurveTo(sx + 20, sy + 140, sx - 30, sy + 140); c.quadraticCurveTo(sx - 80, sy + 140, sx - 130 + 100, sy + 20); c.closePath(); }, P.cobalt, true);
  G(L, starP(sx + 20, sy - 30, 50, 20), P.gold, true);
  G(L, rect(x - 340, y + 210, 680, 140), P.greenD);
  L.k(c => c.rect(x - 340, y - 340, 330, 680), 'unlit', (1 - after(tt, tr - .12, .2)) * 1);
  L.k(c => c.rect(x - 340, y - 340, 330, 680), 'dark', .5 * after(tt, th - .1, .25));
  L.k(c => c.rect(x + 20, y - 340, 330, 680), 'unlit', 1 - after(tt, th - .12, .2));
});

// ---- k16 · L17 "If you slidin', then you owe me": mønter glider, hånd griber, IOU-rulle ----
addPanel(16, 'coins', 'circle', 330, P.greenD, P.ruby, (L, tt, x, y, R) => {
  const ts = wt(17, 2), to = wt(17, 5);
  GS(L, c => { c.moveTo(x - 330, y - 160); c.lineTo(x + 330, y + 120); }, '#6b3a2a', 40);
  for (let i = 0; i < 5; i++) {
    const k = clamp((tt - ts + .1 - i * .1) / .8), d = -260 + i * 60 + 340 * eio(k), cx2 = x + d * .92, cy2 = y - 40 + d * .39 - 46;
    G(L, ell(cx2, cy2, 40, 40), P.gold, true); G(L, ell(cx2, cy2, 28, 28), P.amber, true);
    GR(L, g => { g.font = '900 30px GG'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('$', cx2, cy2 + 2); });
  }
  G(L, rrectP(x - 260, y + 120, 260, 150, 30), P.pale, true);
  GR(L, g => { g.font = '900 86px GG'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('IOU', x - 130, y + 196); g.lineWidth = 5; g.beginPath(); g.moveTo(x - 240, y + 136); g.lineTo(x - 20, y + 136); g.stroke(); });
  hand(L, x + 230, y + 220, 1.4, -.4, 'cup', P.skin, -1);
  L.k(c => c.rect(x - 280, y + 100, 300, 190), 'light', .55 * pulse(tt, to - .1, .7));
  L.k(c => c.rect(x - 340, y - 340, 680, 680), 'unlit', 1 - after(tt, wt(17, 0) - .3, .3));
});

// ---- k17 · L18 "Run up, catch cold feet": sneakers frosset fast i is ----
function sneaker(L, x, y, s, dir = 1) {
  const S = v => v * s, X = v => x + v * s * dir;
  G(L, c => { c.moveTo(X(-110), y + S(30)); c.lineTo(X(-110), y - S(50)); c.quadraticCurveTo(X(-90), y - S(92), X(-40), y - S(90)); c.lineTo(X(10), y - S(40)); c.quadraticCurveTo(X(90), y - S(30), X(120), y + S(10)); c.lineTo(X(120), y + S(30)); c.closePath(); }, P.white, true);
  G(L, c => { c.moveTo(X(-120), y + S(30)); c.lineTo(X(126), y + S(30)); c.quadraticCurveTo(X(130), y + S(56), X(100), y + S(58)); c.lineTo(X(-110), y + S(58)); c.closePath(); }, P.gold, true);
  G(L, c => { c.moveTo(X(-60), y - S(10)); c.quadraticCurveTo(X(10), y - S(4), X(70), y - S(28)); c.lineTo(X(84), y - S(12)); c.quadraticCurveTo(X(10), y + S(14), X(-60), y + S(12)); c.closePath(); }, P.violet, true);
  GR(L, g => { g.lineWidth = S(4); for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(X(-36 + i * 14), y - S(80 - i * 12)); g.lineTo(X(-20 + i * 14), y - S(72 - i * 12)); g.stroke(); } });
}
addPanel(17, 'icefeet', 'circle', 330, P.night, P.cobalt, (L, tt, x, y, R) => {
  G(L, rect(x - 330, y + 160, 660, 200), P.blue);
  G(L, rrectP(x - 280, y - 150, 560, 330, 40), '#bcd9f2', true);
  sneaker(L, x - 110, y + 70, 1.05, 1); sneaker(L, x + 110, y + 90, 1.05, -1);
  GR(L, g => { g.lineWidth = 3; g.strokeStyle = 'rgba(30,40,70,.45)'; g.beginPath(); g.moveTo(x - 200, y - 140); g.lineTo(x - 120, y - 40); g.lineTo(x - 150, y + 60); g.moveTo(x + 150, y - 150); g.lineTo(x + 90, y - 60); g.lineTo(x + 180, y + 20); g.stroke(); });
  const tc = wt(18, 3), k = after(tt, tc - .1, .6);
  if (k > 0) KR(L, x, y, 80 + 400 * k, 'frost', 1, 0, 40 + 200 * k);
  L.k(rrectP(x - 280, y - 150, 560, 330, 40), 'light', .25 + .4 * pulse(tt, wt(18, 4) - .05, .5));
  revealWave(L, tt, wt(18, 0) - .3, x, y, R, 'circle', .5, 0, 200);
});

// ---- k18 · L19 "act tough then call police": løve + blå/røde blink ----
addPanel(18, 'police', 'circle', 330, P.night, P.gold, (L, tt, x, y, R) => {
  const tp = wt(19, 5), pk = after(tt, tp - .1, .1), ph = Math.floor((tt - tp) * 8) % 2;
  G(L, c => c.rect(x - 340, y - 340, 340, 680), P.ruby); G(L, c => c.rect(x, y - 340, 340, 680), P.blue);
  for (let i = 0; i < 18; i++) { const a = i / 18 * TAU; G(L, petalP(x, y + 20, a, 90, 240, 42), i % 2 ? P.gold : P.amber, true); }
  G(L, circ(x, y + 20, 118), P.amber, true);
  const roar = after(tt, wt(19, 2) - .1, .2);
  GR(L, g => { g.lineWidth = 6; g.beginPath(); for (const m of [-1, 1]) { g.moveTo(x + m * 60, y - 10); g.quadraticCurveTo(x + m * 40, y - 30, x + m * 18, y - 8); } g.stroke();
    g.beginPath(); g.moveTo(x - 20, y + 30); g.lineTo(x + 20, y + 30); g.lineTo(x, y + 52); g.closePath(); g.fill();
    g.beginPath(); g.ellipse(x, y + 82 + roar * 8, 40, 8 + roar * 24, 0, 0, TAU); g.fill(); });
  G(L, rrectP(x - 60, y - 330, 120, 70, 30), P.pale, true);
  if (pk > 0) { L.k(c => c.rect(x - 340, y - 340, 340, 680), ph ? 'dark' : 'light', ph ? .55 : .6); L.k(c => c.rect(x, y - 340, 340, 680), ph ? 'light' : 'dark', ph ? .6 : .55); }
  else L.k(circ(x, y, R + 40), 'dark', .35);
  L.k(circ(x, y + 20, 140), 'light', .45 * pulse(tt, wt(19, 2) - .1, .6));
});

// ---- k19 · L20 "I don't make friends, I make bands": engle-orkester (et "band") + pengebundter ----
function angel(L, x, y, s, dir) {
  const S = v => v * s, X = v => x + v * s * dir;
  for (let i = 0; i < 6; i++) { let a = -1.55 + i * .22; if (dir > 0) a = Math.PI - a; G(L, petalP(X(-30), y - S(70), a, 0, S(190 - i * 18), S(26)), i % 2 ? P.gold : P.amber, true); }
  G(L, c => { c.moveTo(X(-40), y - S(90)); c.quadraticCurveTo(X(-70), y + S(60), X(-110), y + S(200)); c.lineTo(X(110), y + S(200)); c.quadraticCurveTo(X(60), y + S(40), X(40), y - S(90)); c.closePath(); }, P.pale);
  G(L, rect(Math.min(X(-112), X(112)), y + S(176), S(224), S(26)), P.gold, true);
  GR(L, g => { g.lineWidth = S(4); g.strokeStyle = GRI(.45); g.beginPath(); for (let i = 0; i < 4; i++) { g.moveTo(X(-20 + i * 22), y - S(60)); g.quadraticCurveTo(X(-34 + i * 26), y + S(80), X(-60 + i * 40), y + S(176)); } g.stroke(); });
  GS(L, c => { c.moveTo(X(10), y - S(40)); c.lineTo(X(70), y - S(110)); }, P.pale, S(30), true);
  GS(L, circ(x, y - S(130), S(48)), P.gold, S(9), true);
  G(L, circ(x, y - S(130), S(36)), dir > 0 ? P.skinL : P.skin, true);
  G(L, c => { c.arc(x, y - S(136), S(38), Math.PI, 0); c.closePath(); }, P.hair, true);
  GS(L, c => { c.moveTo(X(30), y - S(124)); c.lineTo(X(170), y - S(210)); }, P.gold, S(13), true);
  G(L, poly([X(160), y - S(228), X(210), y - S(250), X(196), y - S(186)]), P.amber, true);
}
addPanel(19, 'band', 'circle', 330, P.cobalt, P.ruby, (L, tt, x, y, R) => {
  angel(L, x - 175, y + 10, 1, 1); angel(L, x + 175, y + 10, 1, -1);
  const tb = wt(20, 7);
  for (let i = 0; i < 4; i++) { const by = y + 210 - i * 46; G(L, rect(x - 80, by, 160, 42), i % 2 ? '#3f8f5a' : '#2f7a4c', true); G(L, rect(x - 16, by, 32, 42), P.violet, true); }
  for (let i = 0; i < 7; i++) { const k = clamp((tt - tb - i * .05) / 1.2); if (k <= 0) continue; const a = -Math.PI / 2 + (i - 3) * .3; G(L, rect(x + Math.cos(a) * 340 * k - 22, y + 100 + Math.sin(a) * 300 * k - 12, 44, 24), '#4aa36a', true); }
  L.k(c => c.rect(x - 340, y - 340, 680, 680), 'unlit', 1 - after(tt, wt(20, 3) - .2, .3));
  L.k(c => c.rect(x - 90, y + 60, 180, 200), 'light', .6 * pulse(tt, tb - .1, .7));
  for (const m of [-1, 1]) L.k(circ(x + m * 10, y - 210, 70), 'light', .5 * pulse(tt, wt(20, 3) - .1, .6));
});

// ---- k20 · L21 "Want some Ray-Bans 'cause I'm a OG": solbriller der spejler månen + OG-plade ----
addPanel(20, 'shades', 'circle', 330, P.violetD, P.gold, (L, tt, x, y, R) => {
  for (const m of [-1, 1]) {
    const lx = x + m * 130, ly = y - 60;
    G(L, rrectP(lx - 120, ly - 80, 240, 160, 70), P.gold, true);
    G(L, rrectP(lx - 104, ly - 66, 208, 132, 58), '#1a1230', true);
    G(L, circ(lx - 30, ly - 20, 24), P.pearl, true); G(L, circ(lx - 22, ly - 26, 20), '#1a1230', true);
    G(L, starP(lx + 40, ly + 20, 16, 7), P.amber, true);
  }
  GS(L, c => { c.moveTo(x - 20, y - 90); c.quadraticCurveTo(x, y - 110, x + 20, y - 90); }, P.gold, 14, true);
  G(L, rrectP(x - 120, y + 100, 240, 140, 24), P.ruby, true);
  GT(L, 'OG', x, y + 172, 120, P.amber, 'UF', true);
  const tr = wt(21, 2);
  for (const m of [-1, 1]) L.k(c => { const sx = x + m * 130 - 140 + 380 * clamp((tt - tr + .1) / .5); c.beginPath(); c.moveTo(sx, y - 160); c.lineTo(sx + 50, y - 160); c.lineTo(sx - 10, y + 40); c.lineTo(sx - 60, y + 40); c.closePath(); c.fill(); }, 'light', .7);
  L.k(rrectP(x - 120, y + 100, 240, 140, 24), 'light', .3 + .6 * pulse(tt, wt(21, 6) - .1, .6));
});

// ---- k21 · L22 "This AR be my trophy": pokal med glans der fejer hen over ----
addPanel(21, 'trophy', 'circle', 330, P.ruby, P.gold, (L, tt, x, y, R) => {
  G(L, c => { c.moveTo(x - 150, y - 210); c.lineTo(x + 150, y - 210); c.quadraticCurveTo(x + 150, y + 10, x, y + 50); c.quadraticCurveTo(x - 150, y + 10, x - 150, y - 210); c.closePath(); }, P.gold, true);
  G(L, c => { c.moveTo(x - 110, y - 190); c.quadraticCurveTo(x - 100, y - 20, x - 20, y + 20); c.quadraticCurveTo(x - 80, y - 40, x - 70, y - 190); c.closePath(); }, P.amber, true);
  for (const m of [-1, 1]) GS(L, c => { c.moveTo(x + m * 150, y - 170); c.bezierCurveTo(x + m * 260, y - 170, x + m * 250, y - 40, x + m * 110, y - 30); }, P.gold, 22, true);
  G(L, rect(x - 22, y + 46, 44, 90), P.amber, true);
  G(L, rrectP(x - 120, y + 130, 240, 60, 10), P.violetD, true); G(L, rrectP(x - 150, y + 186, 300, 70, 10), P.violet, true);
  G(L, rect(x - 70, y + 200, 140, 40), P.gold, true);
  G(L, starP(x, y - 100, 56, 24), P.white, true);
  const tt0 = wt(22, 4);
  L.k(c => { const sx = x - 260 + 520 * clamp((tt - tt0 + .15) / .6); c.beginPath(); c.moveTo(sx, y - 240); c.lineTo(sx + 70, y - 240); c.lineTo(sx - 30, y + 260); c.lineTo(sx - 100, y + 260); c.closePath(); c.fill(); }, 'light', .8);
  L.k(starP(x, y - 100, 90, 40), 'light', .3 + .5 * pulse(tt, tt0, .6));
});

// ---- k22 · L23 "Shoot first, shoot back": basketball-skud i kurven og retur ----
addPanel(22, 'hoop', 'circle', 330, P.night, P.ruby, (L, tt, x, y, R) => {
  G(L, rrectP(x - 120, y - 310, 380, 230, 12), P.pale); G(L, rect(x + 6, y - 240, 140, 110), P.orange); G(L, rect(x + 24, y - 222, 104, 74), P.pale);
  G(L, rect(x + 64, y - 112, 24, 26), '#9aa3b8', true);
  const rx = x + 76, ry = y - 70;
  for (let i = 0; i < 7; i++) GS(L, c => { c.moveTo(rx - 96 + i * 32, ry + 4); c.lineTo(rx - 60 + i * 20, ry + 140); }, P.white, 8, true);
  for (let j = 1; j < 4; j++) GS(L, c => { c.moveTo(rx - 96 + j * 10, ry + j * 36); c.lineTo(rx + 96 - j * 10, ry + j * 36); }, P.white, 6, true);
  GS(L, c => { c.ellipse(rx, ry, 104, 20, 0, 0, TAU); }, P.orange, 16, true);
  const ts = wt(23, 0), tb = wt(23, 4);
  let bx = x - 190, by = y + 230, k = clamp((tt - ts + .05) / .55);
  if (k > 0 && tt < tb - .05) { bx = lerp(x - 190, rx, k); by = lerp(y + 230, ry - 30, k) - Math.sin(k * Math.PI) * 280; if (k >= 1) by = ry - 30 + (tt - ts - .5) * 420; }
  const k2 = clamp((tt - tb + .05) / .5);
  if (k2 > 0) { bx = lerp(rx, x - 190, k2); by = lerp(y + 90, y + 230, k2) - Math.sin(k2 * Math.PI) * 260; }
  basketball(L, bx, by, 84, tt * 6);
  L.k(c => { c.ellipse(rx, ry + 60, 150, 90, 0, 0, TAU); }, 'light', .6 * pulse(tt, ts + .5, .4));
  L.k(circ(bx, by, 120), 'light', .3);
});

// ---- k23 · L24 "09, woo back": resultattavle 09 + WOO-ekko-ringe ----
addPanel(23, 'board', 'circle', 330, P.violetD, P.gold, (L, tt, x, y, R) => {
  const t9 = wt(24, 0), tw = wt(24, 2);
  for (let i = 0; i < 3; i++) { const k = clamp((tt - tw - i * .12) / .7); if (k <= 0 || k >= 1) continue; const r = 250 + 160 * k; GS(L, circ(x, y, r), P.amber, 26 * (1 - k) + 5, true); L.k(circ(x, y, r + 30), 'light', .35 * (1 - k)); }
  G(L, rrectP(x - 250, y - 160, 500, 320, 26), '#120d16', true);
  const dig = { '0': ['01110', '10001', '10011', '10101', '11001', '10001', '01110'], '9': ['01110', '10001', '10001', '01111', '00001', '00010', '01100'] };
  const on = after(tt, t9 - .1, .15);
  ['0', '9'].forEach((d, di) => dig[d].forEach((row, r) => [...row].forEach((b, q) => {
    const dx = x - 190 + di * 214 + q * 34, dy = y - 108 + r * 36;
    G(L, circ(dx, dy, 13), b === '1' && on > 0 ? P.amber : '#1d1420', true);
  })));
  L.k(rrectP(x - 240, y - 150, 480, 300, 26), 'light', .45 * on + .4 * pulse(tt, t9 - .1, .5));
});

// ---- k24 · L25 "automatic when the woo clap": hænder der klapper ----
addPanel(24, 'clap', 'circle', 330, P.cobalt, P.gold, (L, tt, x, y, R) => {
  const ta = wt(25, 1), tc = wt(25, 5);
  // små hænder i ring, der klapper automatisk
  for (let i = 0; i < 10; i++) { const a = i / 10 * TAU, hx = x + Math.cos(a) * 250, hy = y + Math.sin(a) * 250; G(L, circ(hx, hy, 34), i % 2 ? P.skin : P.skinL, true); L.k(circ(hx, hy, 50), 'light', .7 * pulse(tt, ta + i * .06, .18)); }
  const claps = [ta, ta + .18, ta + .36, tc - .05];
  let gap = 70; for (const c0 of claps) gap = Math.min(gap, 70 * Math.min(1, Math.abs(tt - c0) / .12));
  hand(L, x - 30 - gap, y + 60, 1.9, -.15, 'open', P.skin, 1);
  hand(L, x + 30 + gap, y + 60, 1.9, .15, 'open', P.skinL, -1);
  for (const c0 of claps) L.k(circ(x, y - 40, 250), 'light', .5 * pulse(tt, c0, .25));
  L.k(circ(x, y, R + 60), 'light', .5 * pulse(tt, tc - .05, .5));
});

// ---- spidsbuerne øverst: stjerne (venstre) og måne (højre) – "Shoot for the Stars, Aim for the Moon" ----
PANELS.push({ name: 'archheads', x: 0, y: LTOP + 520, R: 600, ext: 900, draw: (L, tt) => {
  const yA = LTOP + 520;
  G(L, starP(-LX, yA, 230, 96, 8), P.amber, true); G(L, starP(-LX, yA, 120, 52, 8), P.white, true);
  G(L, circ(LX, yA, 210), P.pearl, true); G(L, circ(LX + 80, yA - 50, 180), P.cobalt);
  GR(L, g => { g.fillStyle = GRI(.2); for (let i = 0; i < 5; i++) { g.beginPath(); g.arc(LX - 110 + i * 22, yA + 40 - i * 30, 18 - i * 2, 0, TAU); g.fill(); } });
  L.k(starP(-LX, yA, 260, 110, 8), 'light', .35); L.k(circ(LX, yA, 230), 'light', .3);
} });

// ---------- kamera ----------
function vis(t, k, z = 1.05, dx = 0, dy = 0) { z *= 1.17; const p = SLOT(k); return [t, p.x * .9 + dx, p.y - 190 / z + dy, z]; }
CAMK = [
  [0, 0, -226, .62],
  [2.7, 0, -330, .7],
  vis(4.0, 0, 1.0), vis(5.55, 0, 1.12, 0, -30),
  vis(6.35, 1, .92), vis(8.95, 1, 1.1, 0, -60),
  vis(9.75, 2, 1.0), vis(10.95, 2, 1.1),
  vis(11.6, 3, 1.0), vis(12.9, 3, 1.08),
  [14.3, 0, SLOT(3).y - 380, .6], vis(16.2, 4, .92),
  vis(17.0, 5, 1.05), vis(18.0, 5, 1.15),
  vis(18.65, 6, 1.1), vis(19.7, 6, 1.25, 0, 40),
  vis(20.5, 7, .95), vis(21.35, 7, .98, 0, -60), vis(22.0, 7, 1.02, 0, 70),
  vis(22.9, 8, 1.1), vis(24.6, 8, 1.3, 0, 60),
  vis(25.4, 9, 1.05), vis(27.25, 9, 1.18),
  vis(28.05, 10, 1.0), [29.85, 0, SLOT(10).y - 260, .55],
  vis(30.75, 11, .95), vis(32.25, 11, 1.0, 0, -420),
  vis(32.85, 12, 1.2), vis(33.55, 12, 1.42),
  vis(34.15, 13, 1.02), vis(35.0, 13, 1.1, 0, -40),
  vis(35.55, 14, 1.02), vis(36.25, 14, 1.1),
  vis(36.85, 15, 1.02), vis(37.7, 15, 1.08),
  vis(38.25, 16, 1.02), vis(39.0, 16, 1.08),
  vis(39.6, 17, 1.02), vis(40.45, 17, 1.12),
  vis(40.95, 18, 1.02), vis(41.7, 18, 1.08),
  vis(42.25, 19, .98), vis(43.1, 19, 1.06),
  vis(43.65, 20, 1.02), vis(44.35, 20, 1.1),
  vis(44.95, 21, 1.02), vis(46.0, 21, 1.08),
  vis(46.45, 22, .98), vis(47.2, 22, 1.04),
  vis(47.8, 23, 1.02), vis(48.55, 23, 1.08),
  vis(49.1, 24, .98), vis(49.75, 24, 1.04),
  [51.0, 0, -PERIOD - 226 + 90, .6],
];
