// ============ PANELER (én pr. linje/billede) ============
// Hvert panel tegner i lokale verdenskoordinater (kopi-forskudt) med tiden tt (kan være negativ for næste kopi).
// Hjælpere: G (glas), GS (glas-streg), LEADL (bly), STONE, GR (grisaille), inClip, medallion, L.k(sti, mode, a)
const wt = (li, k) => LINES[li][k].t;      // ordtid via indeks
const T = (li, w, n = 0) => at(li, w, n);   // ordtid via ord

// ---------- ROSEVINDUET (coverets hvide rose i midten) ----------
const ROSE_TXT = '✦ GOT IT ON ME ✦ POP SMOKE ✦ SHOOT FOR THE STARS ';
function drawRose(L, tt) {
  // grundskive + ydre bånd
  G(L, circ(0, 0, RR), P.rubyD);
  G(L, circ(0, 0, 772), P.violetD);
  // 12 kronblade
  for (let i = 0; i < 12; i++) {
    const a = i / 12 * TAU - Math.PI / 2, odd = i % 2;
    G(L, petalP(0, 0, a, 300, 748, 118), odd ? P.violet : P.cobalt);
    G(L, petalP(0, 0, a, 360, 690, 74), odd ? P.ruby : P.blue);
    const sx = Math.cos(a) * 600, sy = Math.sin(a) * 600;
    G(L, starP(sx, sy, 40, 17, 5, a), P.amber, true);
    G(L, ell(Math.cos(a) * 440, Math.sin(a) * 440, 34, 22, a), P.pearl, true);
    // små trepas mellem kronbladene
    const b = a + TAU / 24; G(L, circ(Math.cos(b) * 712, Math.sin(b) * 712, 30), P.gold, true);
  }
  // 16 oculi i yderringen
  for (let i = 0; i < 16; i++) {
    const a = i / 16 * TAU, x = Math.cos(a) * 836, y = Math.sin(a) * 836;
    G(L, circ(x, y, 56), P.cobalt); G(L, starP(x, y, 40, 16, 5, a - Math.PI / 2), P.amber, true);
  }
  // indskrift-ring (titlen i verdenen) + centrum: den hvide rose på næsten sort
  G(L, circ(0, 0, 318), P.pale);
  G(L, circ(0, 0, 250), '#1a1030');
  whiteRose(L, 0, 0, 1);
  // sten-tracery
  STONE(L, circ(0, 0, 772), 30); STONE(L, circ(0, 0, 322), 22); STONE(L, circ(0, 0, 248), 18);
  for (let i = 0; i < 12; i++) { const a = (i + .5) / 12 * TAU - Math.PI / 2; STONE(L, c => { c.moveTo(Math.cos(a) * 322, Math.sin(a) * 322); c.lineTo(Math.cos(a) * 772, Math.sin(a) * 772); }, 24); }
  for (let i = 0; i < 16; i++) { const a = i / 16 * TAU; STONE(L, circ(Math.cos(a) * 836, Math.sin(a) * 836, 62), 16); }
  STONE(L, circ(0, 0, RR), 46);
  // indskriften: grisaille-bogstaver rundt i ringen
  GR(L, g => {
    g.font = '900 46px GG'; g.textAlign = 'center'; g.textBaseline = 'middle';
    const r = 284, chars = [...ROSE_TXT], tw = chars.map(ch => g.measureText(ch).width + 6), tot = tw.reduce((a, b) => a + b, 0);
    let a = -Math.PI / 2 - (tot / r) / 2 + per(tt, 0) * 0;
    const k = r * TAU / tot; // stræk så teksten går hele vejen rundt
    for (let i = 0; i < chars.length; i++) {
      const da = tw[i] * k / r; g.save(); g.rotate(a + da / 2 + Math.PI / 2); g.translate(0, -r); g.fillText(chars[i], 0, 0); g.restore(); a += da;
    }
  });
  // ---- lys ----
  // "mercy": en lysbølge løber rundt om kronbladene
  for (let i = 0; i < 12; i++) {
    const a = i / 12 * TAU - Math.PI / 2, k = pulse(tt, wt(0, 1) - .1 + i * .07, .7);
    L.k(petalP(0, 0, a, 300, 748, 118), 'light', .45 * k);
  }
  // "soul" (begge gange) + slutningen: centrum gløder
  const soul = pulse(tt, wt(0, 8) - .15, 1.3) + .6 * pulse(tt, wt(2, 8) - .1, 1.1);
  const ring = Math.max(1 - after(tt, 1.2, 1.4), after(tt, -TOTAL + OUT_T0, .7)); // titel-ringen lyser i outroen og stadig ved t=0 (loop)
  L.k(circ(0, 0, 250), 'light', .12 + .4 * soul + .5 * BALL_FLARE(tt));
  L.k(c => { c.arc(0, 0, 318, 0, TAU); c.arc(0, 0, 250, 0, TAU, true); }, 'light', .55 * ring);
  // basketbolden fra sidste skud lander i rosen (kun i "næste" kopi, dvs. tt ≈ -TOTAL + …)
  drawBall(L, tt);
}
// coverets rose som glasstykker (hvid/perle/lavendel) med grisaille-konturer
function whiteRose(L, x, y, s) {
  const pet = (px, py, rx, ry, rot, col) => G(L, ell(x + px * s, y + py * s, rx * s, ry * s, rot), col, true);
  // blade
  G(L, c => { c.moveTo(x + 40 * s, y + 150 * s); c.quadraticCurveTo(x + 150 * s, y + 140 * s, x + 200 * s, y + 200 * s); c.quadraticCurveTo(x + 110 * s, y + 215 * s, x + 40 * s, y + 150 * s); }, '#6f7f9e', true);
  G(L, c => { c.moveTo(x - 30 * s, y + 160 * s); c.quadraticCurveTo(x - 140 * s, y + 175 * s, x - 190 * s, y + 225 * s); c.quadraticCurveTo(x - 100 * s, y + 230 * s, x - 30 * s, y + 160 * s); }, '#5d6c8c', true);
  for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + .3; pet(Math.cos(a) * 118, Math.sin(a) * 104, 92, 66, a + Math.PI / 2, i % 2 ? '#ece7f6' : '#d9d1ec'); }
  for (let i = 0; i < 5; i++) { const a = i / 5 * TAU + .9; pet(Math.cos(a) * 62, Math.sin(a) * 56, 66, 48, a + Math.PI / 2, i % 2 ? '#f7f4fd' : '#e2dbf1'); }
  pet(0, 0, 50, 44, .4, '#fbf9ff');
  GR(L, g => {
    g.lineWidth = 4.5 * s; g.strokeStyle = GRI(.8);
    g.beginPath(); for (let k = 0; k < 120; k++) { const a = k * .19, r = 6 + k * .36; k ? g.lineTo(x + Math.cos(a) * r * s, y + Math.sin(a) * r * s) : g.moveTo(x, y); } g.stroke();
    g.lineWidth = 3 * s; g.strokeStyle = GRI(.55);
    for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + .3; g.beginPath(); g.arc(x + Math.cos(a) * 118 * s, y + Math.sin(a) * 104 * s, 70 * s, a - 1.6, a - .2); g.stroke(); }
    g.lineWidth = 2.5 * s; g.beginPath(); g.moveTo(x + 50 * s, y + 160 * s); g.quadraticCurveTo(x + 120 * s, y + 160 * s, x + 190 * s, y + 198 * s); g.moveTo(x - 40 * s, y + 168 * s); g.quadraticCurveTo(x - 110 * s, y + 182 * s, x - 182 * s, y + 222 * s); g.stroke();
  });
}

// ---------- slut-bolden: flyver fra lancetterne op i rosens midte ----------
const BALL_T0 = -TOTAL + 49.92, BALL_T1 = -TOTAL + 50.95;
const BALL_FLARE = tt => pulse(tt, BALL_T1 - .1, 1.3);
function drawBall(L, tt) {
  if (tt < BALL_T0 || tt > BALL_T1) return;
  const k = eio((tt - BALL_T0) / (BALL_T1 - BALL_T0));
  const x = lerp(LX, 0, k) + Math.sin(k * Math.PI) * -380, y = lerp(3300, 0, k), s = lerp(1.1, .3, k), rot = k * 9;
  basketball(L, x, y, 120 * s, rot);
  L.k(circ(x, y, 170 * s), 'light', .5);
}
function basketball(L, x, y, r, rot = 0) {
  G(L, circ(x, y, r), P.orange, true);
  const ca = Math.cos(rot), sa = Math.sin(rot);
  const R = (px, py) => [x + px * ca - py * sa, y + px * sa + py * ca];
  LEADL(L, c => { const a = R(-r, 0), b = R(r, 0); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); }, r * .09);
  LEADL(L, c => { const a = R(0, -r), b = R(0, r); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); }, r * .09);
  LEADL(L, c => { c.ellipse(...R(-r * .95, 0), r * .55, r * .98, rot, -1.2, 1.2); }, r * .08);
  LEADL(L, c => { c.ellipse(...R(r * .95, 0), r * .55, r * .98, rot, Math.PI - 1.2, Math.PI + 1.2); }, r * .08);
}
