// ============ hjulets 12 paneler (hver = 2 takter = 2 linjer; P0 = jackpot-plakaten, åbning og loop) ============
// L = panelets midte (ruden er 960 × 1216; panelet 960 × 1280). tt = lokal tid (t − cyklus·TOTAL).
const T = (li, w, n = 0) => at(li, w, n);
const PW = 960, PHH = 640;
// fælles bagtæppe: trykt blikplade + søm-bånd mellem panelerne (creme med røde stjerner)
function panelBack(L, idx, tt) {
  const th = THEME[idx];
  tin(L, rect(-PW / 2 - 20, -PHH, PW + 40, PH), { col: th.bg, h: .3, bev: 0, gloss: .6 });
  th.pat(L, tt);
  for (const sy of [-1, 1]) {
    const Ls = sub(L, 0, sy * (PHH - 18));
    tin(Ls, rect(-PW / 2 - 20, -18, PW + 40, 36), { col: P.cream, h: .5, bev: 5, dep: .25, gloss: .7, sh: 4 });
    ink(Ls, P.red, c => { for (let x = -PW / 2; x <= PW / 2; x += 60) fillP(c, starP(x, 0, 11, 4.5)); });
  }
}
// mønstre
const sunburst = (c1, c2, cx = 0, cy = 0, n = 28) => (L, tt) => ink(L, c2, c => { c.save(); c.beginPath(); c.rect(-PW / 2 - 20, -PHH, PW + 40, PH); c.clip(); const r0 = tt * .03; for (let k = 0; k < n; k++) { const a = r0 + k / n * TAU, a2 = a + Math.PI / n; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + Math.cos(a) * 1600, cy + Math.sin(a) * 1600); c.lineTo(cx + Math.cos(a2) * 1600, cy + Math.sin(a2) * 1600); c.fill(); } c.restore(); }, { gloss: .6 });
const stripes = (c2, w = 70) => (L, tt) => ink(L, c2, c => { for (let x = -PW / 2 - 20; x < PW / 2 + 20; x += w * 2) c.fillRect(x, -PHH, w, PH); });
const dotsPat = (c2, s = 70) => (L, tt) => ink(L, c2, c => { for (let y = -PHH + 40; y < PHH; y += s) for (let x = -PW / 2 + ((y / s) % 2 ? s / 2 : 0); x < PW / 2 + 20; x += s) fillP(c, circ(x, y, s * .16)); });
const starsPat = (c2, s = 90) => (L, tt) => ink(L, c2, c => { for (let y = -PHH + 50; y < PHH; y += s) for (let x = -PW / 2 + ((Math.round(y / s)) % 2 ? s / 2 : 0); x < PW / 2 + 20; x += s) fillP(c, starP(x, y, s * .16, s * .07)); });
const THEME = [
  { bg: P.red, pat: sunburst(P.red, P.cream, 0, -90, 32) },     // P0 jackpot
  { bg: P.teal, pat: stripes(P.tealD, 60) },                    // P1 karrusel
  { bg: P.navy, pat: starsPat('#2c3a72', 90) },                 // P2
  { bg: P.sun, pat: sunburst(P.sun, '#f9cf55', 0, 0, 24) },     // P3
  { bg: P.pink, pat: dotsPat('#f59bb9', 70) },                  // P4
  { bg: P.cream, pat: stripes('#efdcae', 50) },                 // P5
  { bg: P.navyD, pat: starsPat('#26306a', 80) },                // P6
  { bg: P.sky, pat: dotsPat('#9fd6ec', 80) },                   // P7
  { bg: P.red, pat: stripes(P.redD, 60) },                      // P8
  { bg: P.teal, pat: sunburst(P.teal, '#33b3ae', 0, 0, 24) },   // P9
  { bg: P.purple, pat: starsPat('#7d50a3', 90) },               // P10
  { bg: P.sun, pat: dotsPat('#f9cf55', 64) },                   // P11
];
const PANELS = [];
// ---- P0 · JACKPOT: Ndotz som halvtone-tryk på en blikplakat ("She BAD, mm-mm, I LIKE this") + loop-slut (L23–L24) ----
PANELS[0] = (L, tt) => {
  const Lp = sub(L, 0, -70);
  // plakat
  tin(Lp, rrectP(-330, -380, 660, 760, 26), { col: P.cream, h: .6, bev: 12, dep: .35, gloss: .7, sh: 18 });
  tin(Lp, rrectP(-300, -350, 600, 700, 14), { col: P.sky, h: .5, bev: 5, dep: .2, gloss: .7 });
  ink(Lp, '#9bd3ea', c => { c.save(); c.beginPath(); c.rect(-300, -350, 600, 700); c.clip(); for (let k = 0; k < 20; k++) { const a = k / 20 * TAU, a2 = a + Math.PI / 20; c.beginPath(); c.moveTo(0, -80); c.lineTo(Math.cos(a) * 900, -80 + Math.sin(a) * 900); c.lineTo(Math.cos(a2) * 900, -80 + Math.sin(a2) * 900); c.fill(); } c.restore(); });
  ink(Lp, P.sun, c => fillP(c, circ(30, -120, 220)), { gloss: .7 });
  ink(Lp, P.cream, c => { c.save(); c.beginPath(); c.rect(-300, -350, 600, 700); c.clip(); c.drawImage(IMG.ndCream, -330, -330, 680, 680); c.restore(); }, { gloss: .6 });
  ink(Lp, P.navy, c => { c.save(); c.beginPath(); c.rect(-300, -350, 600, 700); c.clip(); c.drawImage(IMG.ndHT, -330, -330, 680, 680); c.restore(); }, { gloss: .6 });
  ink(Lp, P.red, c => { c.lineWidth = 8; c.strokeRect(-300, -350, 600, 700); });
  for (const [x, y] of [[-306, -356], [306, -356], [-306, 356], [306, 356]]) rivet(Lp, x, y, 9);
  // bånd med navnet
  const Lb = sub(L, 0, 378);
  tin(Lb, poly([-400, -60, 400, -60, 360, 0, 400, 60, -400, 60, -360, 0]), { col: P.red, h: .55, bev: 9, dep: .3, gloss: .8, sh: 12 });
  tin(Lb, rrectP(-340, -48, 680, 96, 10), { col: P.redD, h: .6, bev: 5, gloss: .8 });
  const e0 = tt < 0 ? tt + TOTAL : -1, fl = e0 < 0 ? 0 : clamp(after(e0, OUTRO.title, .35) - after(e0, OUTRO.back, .3)), fsy = Math.abs(Math.cos(fl * Math.PI));
  if (fl < .5) tinText({ ...Lb, sy: Math.max(.04, fsy) }, 'NDOTZ', '400 92px RYE', P.cream, { dh: .18, sh: 4, sp: 10 });
  else tinText({ ...Lb, sy: Math.max(.04, fsy) }, 'EMBRACE IT', '400 76px RYE', P.sun, { dh: .18, sh: 4, sp: 4, emis: .25 });
  for (const sx of [-1, 1]) tin(sub(Lb, sx * 290, 0), starP(0, 0, 26, 11), { col: P.sun, h: .8, bev: 5, gloss: .9 });
  // "bad": to stjerner springer ud; "like": hjerte-mærke vipper op
  const tB = T(0, 'bad'), tL = T(0, 'like');
  const sb = spring(after(tt, tB - .05, 1.0)) * (1 - after(tt, 3.9, .3));
  if (sb > 0) for (const [x, y, s] of [[-330, -440, 1], [330, -440, -1]]) tin({ ...sub(Lp, x, y, s * .3 * sb), s: sb }, starP(0, 0, 54, 23), { col: P.sun, h: .75, bev: 9, gloss: .95, sh: 12, emis: pulse(tt, tB, .4) * .3 });
  // loop-slut: "look, not TOUCH" -> fløjlssnor foran; "Only you, and me" -> to hjerter, der vipper ned igen før loopet
  const e = tt + TOTAL; // tid i forrige cyklus' sidste takter (tt < 0)
  if (tt < 0) {
    const tLk = T(23, 'look'), tTo = T(23, 'touch'), tTa = T(23, 'taste'), tO = T(24, 'only'), tY = T(24, 'you'), tM = T(24, 'me');
    const rope = eout(after(e, tLk - .1, .35)) * (1 - ein(after(e, tO - .1, .35)));
    if (rope > 0) { const Lr = sub(L, 0, -90 + (1 - rope) * 800);
      for (const sx of [-1, 1]) { tin(sub(Lr, sx * 380, 0), rrectP(-16, -160, 32, 300, 12), { col: P.gold, metal: .7, gloss: 1, h: .75, bev: 9, sh: 14 }); tin(sub(Lr, sx * 380, -170), circ(0, 0, 26), { col: P.gold, metal: .7, gloss: 1, h: .9, bev: 14 }); }
      tin(Lr, c => { c.moveTo(-370, -140); c.quadraticCurveTo(0, -20, 370, -140); c.lineTo(370, -120); c.quadraticCurveTo(0, 0, -370, -120); c.closePath(); }, { col: P.redD, h: .7, bev: 8, gloss: .5, sh: 12 });
      const sg = spring(after(e, tTo - .05, .9)); if (sg > 0) { const Ls = { ...sub(Lr, 0, -40, .06 * Math.sin(e * 6)), s: sg }; tin(Ls, rrectP(-170, -40, 340, 80, 12), { col: P.cream, h: .6, bev: 7, gloss: .8, sh: 10 }); tinText(Ls, 'NO TOUCH', '400 46px ALFA', P.red, { dh: .12 }); }
    }
    const ta = spring(after(e, tTa - .05, .8)) * (1 - after(e, tO - .1, .3));
    if (ta > 0) { const Lc = { ...sub(Lp, 0, -420), s: ta }; tin(Lc, circ(-26, 0, 34), { col: '#c8102e', h: .85, bev: 16, gloss: 1, sh: 10 }); tin(Lc, circ(26, 6, 34), { col: '#c8102e', h: .85, bev: 16, gloss: 1, sh: 10 }); ink(Lc, P.grass, c => { c.lineWidth = 6; c.beginPath(); c.moveTo(-26, -30); c.quadraticCurveTo(0, -90, 30, -100); c.moveTo(26, -26); c.quadraticCurveTo(20, -70, 30, -100); c.stroke(); }); }
    const end = 1 - after(e, TOTAL - .32, .2);
    const hy = spring(after(e, tY - .05, 1)) * end, hm = spring(after(e, tM - .05, 1)) * end, mg = eio(after(e, tM, .5));
    if (hy > 0) tin({ ...sub(Lp, lerp(-360, -120, mg), lerp(-80, -430, mg), -.2), s: hy * .9 }, heartP(0, 0, 70), { col: P.red, h: .8, bev: 12, gloss: 1, sh: 14 });
    if (hm > 0) tin({ ...sub(Lp, lerp(360, 120, mg), lerp(-80, -430, mg), .2), s: hm * .9 }, heartP(0, 0, 70), { col: P.teal, h: .8, bev: 12, gloss: 1, sh: 14 });
  }
};
// ---- P1 · "COWGIRL, now she wanna RIDE it" + "FACE CARD VALID and she got nice LIPS": karrusel-hest + spillekort ----
PANELS[1] = (L, tt) => {
  const tC = T(1, 'cowgirl'), tR = T(1, 'ride'), tF = T(2, 'face'), tCa = T(2, 'card'), tV = T(2, 'valid'), tLi = T(2, 'lips');
  // karrusel-tag (stribet, takket kant) + stang
  const spin = after(tt, tR - .1, 3) * 3 + tt * .25;
  const Lt = sub(L, 0, -520);
  tin(Lt, c => { c.moveTo(-460, 40); c.lineTo(0, -90); c.lineTo(460, 40); c.closePath(); }, { col: P.red, h: .55, bev: 8, gloss: .75, sh: 14 });
  ink(Lt, P.cream, c => { c.save(); c.beginPath(); c.moveTo(-460, 40); c.lineTo(0, -90); c.lineTo(460, 40); c.closePath(); c.clip(); for (let k = -6; k <= 6; k++) { const x = (k + pmod(spin, 2)) * 80; c.beginPath(); c.moveTo(0, -90); c.lineTo(x - 30, 60); c.lineTo(x + 10, 60); c.closePath(); if (k % 2 === 0) c.fill(); } c.restore(); });
  tin(Lt, c => { for (let i = 0; i < 12; i++) { const x = -460 + i * 80; c.moveTo(x, 36); c.arc(x + 40, 36, 40, Math.PI, 0, true); } c.lineTo(-460, 36); }, { col: P.sun, h: .6, bev: 6, gloss: .8, sh: 10 });
  for (let i = 0; i < 12; i++) bulb(sub(Lt, -420 + i * 80, 70), 0, 0, 8, .4 + .6 * (.5 + .5 * Math.sin(tt * 9 - i)));
  // hesten op/ned på stangen (galop fra "ride")
  const gal = after(tt, tR - .15, .3), bob = Math.sin((tt - tR) * 6.5) * 55 * gal, galPh = tt * 9 * gal;
  const Lh = sub(L, -60, -10 + bob);
  tin(sub(L, -60, 0), rrectP(-13, -470, 26, 1000, 13), { col: P.gold, metal: .75, gloss: 1, h: .7, bev: 8, sh: 10 });
  ink(sub(L, -60, 0), P.red, c => { c.lineWidth = 6; for (let y = -460; y < 520; y += 40) { c.beginPath(); c.moveTo(-12, y + pmod(tt * 60, 40)); c.lineTo(12, y + 20 + pmod(tt * 60, 40)); c.stroke(); } }, { metal: .3, gloss: .9 });
  horse({ ...Lh, s: 1.2 }, galPh);
  tin(sub(Lh, 0, -110 * 1.2 - 14), rrectP(-24, -10, 48, 20, 8), { col: P.gold, metal: .75, gloss: 1, h: .8, bev: 6 });
  // hatten falder ned på hestens hoved på "cowgirl"
  const hp = after(tt, tC - .35, .38), land = eout(hp), sq = pulse(tt, tC + .02, .25);
  const hx = -60 + 205 * 1.2, hy = -10 + bob - 250 * 1.2;
  if (hp > 0) cowboyHat({ x: L.x + hx, y: L.y + lerp(-760, hy, land), a: lerp(-.8, -.18, land), s: .95 * (1 + sq * .08), sy: 1 - sq * .12 });
  // spillekortet vipper ind på "face card", stemples "VALID", får et kys på "lips"
  const ci = eout(after(tt, tF - .25, .3));
  if (ci > 0) faceCard({ x: L.x + lerp(700, 285, ci), y: L.y + 390, a: .12, s: 1.0 }, after(tt, tCa - .1, .3), 0, after(tt, tV - .04, .22), tt);
};
// ---- P2 · "INNOCENT and a FREAK" (mønt: engel → djævel) + "TEN out of TEN" (høj-stryger med klokke) ----
function coinFace(L, devil, glow) {
  tin(L, circ(0, 0, 200), { col: P.gold, metal: .75, gloss: 1, h: .7, bev: 16, dep: .45, sh: 16 });
  ink(L, P.sunD, c => { c.lineWidth = 5; for (let i = 0; i < 72; i++) { const a = i / 72 * TAU; c.beginPath(); c.moveTo(Math.cos(a) * 186, Math.sin(a) * 186); c.lineTo(Math.cos(a) * 198, Math.sin(a) * 198); c.stroke(); } }, { metal: .6, gloss: .9 });
  tin(L, circ(0, 0, 170), { col: devil ? P.red : P.sky, h: .55, bev: 8, dep: .3, gloss: .8 });
  ink(L, devil ? P.redD : '#bfe6f5', c => { for (let i = 0; i < 16; i++) { const a = i / 16 * TAU, a2 = a + TAU / 32; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * 170, Math.sin(a) * 170); c.lineTo(Math.cos(a2) * 170, Math.sin(a2) * 170); c.fill(); } });
  if (!devil) {
    for (const s of [-1, 1]) tin({ ...sub(L, s * 70, -5), fx: s < 0 }, c => { c.moveTo(0, -20); c.bezierCurveTo(40, -90, 110, -80, 120, -40); c.bezierCurveTo(100, -40, 105, -15, 85, -10); c.bezierCurveTo(95, 10, 70, 25, 55, 18); c.bezierCurveTo(50, 40, 20, 40, 0, 25); c.closePath(); }, { col: P.white, h: .7, bev: 8, gloss: .9 });
    tin(sub(L, 0, 10), heartP(0, 0, 72), { col: P.pink, h: .75, bev: 12, gloss: 1 });
    ink(L, P.navy, c => { c.lineWidth = 5; c.lineCap = 'round'; for (const s of [-1, 1]) { c.beginPath(); c.arc(s * 22, 0, 11, Math.PI + .3, -.3); c.stroke(); } c.beginPath(); c.arc(0, 18, 12, .3, Math.PI - .3); c.stroke(); });
    tin(L, c => { c.ellipse(0, -96, 66, 18, 0, 0, TAU); c.ellipse(0, -96, 48, 9, 0, 0, TAU, true); }, { col: P.sun, h: .8, bev: 5, gloss: 1, emis: .25 + glow * .6 });
  } else {
    for (const s of [-1, 1]) tin(sub(L, s * 40, -40), c => { c.moveTo(-20 * s, 10); c.quadraticCurveTo(s * 6, -46, s * 34, -74); c.quadraticCurveTo(s * 30, -24, s * 24, 10); c.closePath(); }, { col: P.black, h: .8, bev: 6, gloss: 1 });
    tin(sub(L, 0, 10), heartP(0, 0, 72), { col: P.black, h: .75, bev: 12, gloss: 1 });
    ink(L, '#ffd25e', c => { for (const s of [-1, 1]) fillP(c, poly([s * 8, -6, s * 38, -14, s * 34, 6])); c.lineWidth = 5; c.strokeStyle = '#ffd25e'; c.beginPath(); c.moveTo(-20, 22); c.quadraticCurveTo(0, 34, 20, 22); c.stroke(); }, { emis: .3 + glow * .6, gloss: 1 });
    tin(L, c => { c.moveTo(40, 70); c.quadraticCurveTo(120, 110, 110, 30); c.lineTo(132, 40); c.lineTo(118, 8); c.lineTo(96, 30); c.lineTo(104, 32); c.quadraticCurveTo(108, 90, 46, 58); c.closePath(); }, { col: P.black, h: .7, bev: 5, gloss: 1 });
  }
}
PANELS[2] = (L, tt) => {
  const tI = T(3, 'innocent'), tF = T(3, 'freak'), tTy = T(3, 'type'), tT1 = T(4, 'ten'), tT2 = T(4, 'ten', 1);
  // mønten: popper op på INNOCENT, slår plat og krone på FREAK
  const pop = spring(after(tt, tI - .1, 1)), fl = after(tt, tF - .16, .42), sx = Math.cos(fl * Math.PI), hop = Math.sin(fl * Math.PI) * 90;
  const Lc = { ...sub(L, -200, -230 - hop, .04 * Math.sin(tt * 2)), s: (.3 + .7 * pop) * 1.12, sx: Math.max(.04, Math.abs(sx)) };
  coinFace(Lc, sx < 0, sx < 0 ? pulse(tt, tF + .1, .6) : pulse(tt, tI, .6));
  // "MY TYPE"-mærke
  const ty = spring(after(tt, tTy - .08, .9));
  if (ty > 0) { const Lt = { ...sub(L, -200, 250, -.12 + .05 * Math.sin(tt * 3)), s: ty * 1.25 }; ink(sub(L, -200, 80), P.cream, c => { c.lineWidth = 4; c.beginPath(); c.moveTo(0, -60); c.lineTo(0, 60); c.stroke(); }, { metal: .5 });
    tin(Lt, heartP(0, 0, 150), { col: P.red, h: .7, bev: 14, gloss: .95, sh: 14 }); tin(Lt, heartP(0, -4, 124), { col: P.cream, h: .75, bev: 5, gloss: .8 });
    tinText(sub(Lt, 0, -22), 'MY', '400 50px ALFA', P.red, { dh: .1 }); tinText(sub(Lt, 0, 30), 'TYPE', '400 56px RYE', P.red, { dh: .12 }); }
  // høj-stryger
  const Ls = sub(L, 250, 0);
  tin(Ls, rrectP(-70, -470, 140, 880, 18), { col: P.cream, h: .55, bev: 10, dep: .3, gloss: .75, sh: 14 });
  ink(Ls, P.red, c => { for (let i = 0; i < 11; i++) { c.fillRect(-70, 360 - i * 80, 140, 12); } });
  tin(Ls, rrectP(-14, -440, 28, 820, 14), { col: P.navy, h: .3, bev: 6, dep: .5, gloss: .6 });
  const sw = after(tt, tT1 - .5, .5), smash = after(tt, tT1 - .06, .08);
  const up = tt < tT1 ? 0 : tt < tT2 ? eout((tt - tT1) / (tT2 - tT1)) * .9 + .1 * Math.pow((tt - tT1) / (tT2 - tT1), 6) : 1 - ein(after(tt, tT2 + .9, .8)) * .97;
  const py = lerp(360, -430, clamp(up)), passed = i => (360 - i * 80) >= py - 10;
  for (let i = 1; i <= 10; i++) { const y = 360 - i * 80; ink(Ls, P.navy, c => { c.font = '400 40px ALFA'; c.textAlign = 'right'; c.textBaseline = 'middle'; c.fillText(String(i), -24, y); });
    bulb(Ls, 44, y, 11, passed(i) && tt > tT1 ? 1 : .15, i === 10 ? '#ff6b5e' : '#ffd25e'); }
  tin(sub(Ls, 0, py), rrectP(-26, -18, 52, 36, 10), { col: P.red, h: .85, bev: 8, gloss: 1, sh: 6 });
  // klokken
  const ding = pulse(tt, tT2, .7), Lb = sub(Ls, 0, -520, .25 * ding * Math.sin(tt * 45));
  tin(Lb, c => { c.moveTo(-70, 40); c.bezierCurveTo(-70, -30, -50, -70, 0, -70); c.bezierCurveTo(50, -70, 70, -30, 70, 40); c.lineTo(84, 52); c.lineTo(-84, 52); c.closePath(); }, { col: P.gold, metal: .35, gloss: 1, h: .75, bev: 16, dep: .45, sh: 12, emis: ding * .7 });
  if (ding > 0) for (let i = 0; i < 10; i++) { const a = i / 10 * TAU; tin(sub(Ls, Math.cos(a) * (110 + 90 * (1 - ding)), -520 + Math.sin(a) * (90 + 70 * (1 - ding)), a, ding), starP(0, 0, 18, 8), { col: i % 2 ? P.sun : P.cream, h: .8, bev: 4, gloss: 1, emis: .4 }); }
  // 10/10-vimpel
  const fg = spring(after(tt, tT2 + .05, 1));
  if (fg > 0) { const Lf = { ...sub(Ls, -110, -600, -.15), s: fg }; tin(Lf, rrectP(-90, -40, 180, 80, 12), { col: P.red, h: .65, bev: 8, gloss: .9, sh: 10 }); tinText(Lf, '10/10', '400 52px RYE', P.cream, { dh: .12 }); }
  // basen med puden + hammeren
  tin(sub(Ls, 0, 450), rrectP(-120, -40, 240, 80, 16), { col: P.red, h: .6, bev: 9, gloss: .8, sh: 12 });
  tin(sub(Ls, 0, 404), ell(0, 0, 56, 14), { col: P.black, h: .8 - smash * .1, bev: 8, gloss: .7 });
  const ang = tt < tT1 - .06 ? lerp(0, -1.5, eio(sw)) : lerp(-1.5, 0, ein(clamp((tt - tT1 + .06) / .08)));
  const La = sub(L, -10, 330, ang);
  tin(La, rrectP(0, -15, 250, 30, 12), { col: P.brown, h: .6, bev: 8, gloss: .6, sh: 12 });
  tin(sub(La, 260, 0), rrectP(-58, -78, 116, 156, 22), { col: '#b36a35', h: .75, bev: 14, gloss: .7, sh: 14 });
  ink(sub(La, 260, 0), P.red, c => { c.fillRect(-58, -58, 116, 18); c.fillRect(-58, 40, 116, 18); });
  if (smash > 0 && tt < tT1 + .4) { const k = after(tt, tT1, .4); tin(sub(Ls, -80, 380, 0, .6 + k), starP(0, 0, 70, 30), { col: P.sun, h: .7, bev: 6, gloss: 1, alpha: 1 - k }); }
};
// ---- P3 · "TIKTOK, TICKTOCK" (vækkeur) + "I KNOW what you're on, don't try HIDE it" (muldvarpe-spil) ----
PANELS[3] = (L, tt) => {
  const tTk = T(5, 'tiktok'), tTt = T(5, 'ticktock'), tK = T(6, 'know'), tH = T(6, 'hide');
  const ring = after(tt, tTt - .05, .1) * (1 - after(tt, tTt + 1.2, .3)), shake = ring * Math.sin(tt * 70);
  const pop = spring(after(tt, tTk - .12, 1));
  const Lk = { ...sub(L, 0, -230 - pop * 10, shake * .06), s: .85 + .15 * pop };
  for (const s of [-1, 1]) { tin(sub(Lk, s * 110, -230, s * -.5), rrectP(-12, -10, 24, 60, 8), { col: P.steel, metal: .9, gloss: 1, h: .6, bev: 6 });
    tin(sub(Lk, s * 150, -250, s * .55 + shake * .2), c => { c.arc(0, 0, 80, Math.PI, 0); c.lineTo(84, 8); c.lineTo(-84, 8); c.closePath(); }, { col: P.gold, metal: .8, gloss: 1, h: .75, bev: 14, sh: 12 }); }
  tin(sub(Lk, shake * 12, -310), rrectP(-8, -30, 16, 50, 6), { col: P.steel, metal: .9, gloss: 1, h: .7, bev: 5 });
  tin(sub(Lk, shake * 22, -335), circ(0, 0, 16), { col: P.steel, metal: .9, gloss: 1, h: .9, bev: 10 });
  for (const s of [-1, 1]) tin(sub(Lk, s * 150, 200, s * .4), rrectP(-14, -10, 28, 70, 10), { col: P.redD, h: .6, bev: 7, sh: 10 });
  tin(Lk, circ(0, 0, 240), { col: P.red, h: .7, bev: 22, dep: .45, gloss: .95, sh: 18 });
  tin(Lk, circ(0, 0, 196), { col: P.gold, metal: .7, gloss: 1, h: .75, bev: 8 });
  tin(Lk, circ(0, 0, 180), { col: P.cream, h: .65, bev: 6, gloss: .8 });
  ink(Lk, P.navy, c => { for (let i = 0; i < 60; i++) { const a = i / 60 * TAU, r0 = i % 5 ? 162 : 148; c.lineWidth = i % 5 ? 3 : 7; c.beginPath(); c.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); c.lineTo(Math.cos(a) * 172, Math.sin(a) * 172); c.stroke(); }
    c.font = '400 52px ALFA'; c.textAlign = 'center'; c.textBaseline = 'middle'; [['12', 0, -118], ['3', 120, 0], ['6', 0, 120], ['9', -120, 0]].forEach(([s, x, y]) => c.fillText(s, x, y));
    c.font = '400 30px LOB'; c.fillStyle = P.red; c.fillText('tick tock', 0, 62); });
  const sp = (tt - tTk) * (tt > tTk ? 9 : .6) + ring * 3, hm = -1.0 + sp * .25, mn = sp * 1.6;
  ink(Lk, P.navy, c => { c.lineCap = 'round'; c.lineWidth = 12; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(hm) * 90, -Math.cos(hm) * 90); c.stroke(); c.lineWidth = 8; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(mn) * 140, -Math.cos(mn) * 140); c.stroke(); }, { gloss: .9 });
  tin(Lk, circ(0, 0, 16), { col: P.red, h: .9, bev: 8, gloss: 1 });
  if (ring > 0) { ink(Lk, P.navy, c => { c.lineWidth = 7; c.lineCap = 'round'; for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(0, -60, 290 + i * 34, s > 0 ? -.5 : Math.PI - .2, s > 0 ? .2 : Math.PI + .5); c.stroke(); } }, { alpha: ring });
    for (const [i, w] of [[0, 'TICK'], [1, 'TOCK']]) { const k = pulse(tt, tTt + i * .22, .7); if (k > 0) { const Lw = { ...sub(L, i ? 330 : -330, -470 + i * 30, i ? .2 : -.2), s: k }; tin(Lw, starP(0, 0, 120, 70, 10), { col: P.sun, h: .7, bev: 8, gloss: .9, sh: 10 }); tinText(Lw, w, '400 50px RYE', P.red, { dh: .12 }); } } }
  // muldvarpe-spil
  const Lm = sub(L, 0, 300), HX = [-270, 0, 270];
  tin(Lm, rrectP(-430, -80, 860, 60, 20), { col: P.teal, h: .5, bev: 8, gloss: .8, sh: 12 });
  for (const x of HX) tin(Lm, ell(x, -50, 95, 24), { col: P.black, h: .1, bev: 6, dep: .7, gloss: .3 });
  const up = eout(after(tt, tK - .2, .25)) * (1 - ein(after(tt, tH - .1, .12))), look = Math.sin((tt - tK) * 4) * (tt > tK ? 1 : 0);
  if (up > 0) { const My = -50 + (1 - up) * 200, Lmo = sub(Lm, 0, My);
    tin(Lmo, c => { c.moveTo(-80, 60); c.bezierCurveTo(-85, -80, -60, -150, 0, -150); c.bezierCurveTo(60, -150, 85, -80, 80, 60); c.closePath(); }, { col: P.brown, h: .7, bev: 16, gloss: .7, sh: 8 });
    tin(sub(Lmo, 0, -60), ell(0, 0, 46, 30), { col: '#d9a77a', h: .75, bev: 8 }); tin(sub(Lmo, 0, -82), ell(0, 0, 18, 13), { col: P.pink, h: .9, bev: 7, gloss: 1 });
    for (const s of [-1, 1]) { tin(sub(Lmo, s * 30, -112), circ(0, 0, 20), { col: P.white, h: .8, bev: 6, gloss: 1 }); ink(Lmo, P.black, c => fillP(c, circ(s * 30 + look * 9, -112, 9)), { gloss: 1 }); }
    for (const s of [-1, 1]) tin(sub(Lmo, s * 80, -10, s * -.4), ell(0, 0, 22, 14), { col: '#d9a77a', h: .7, bev: 5 }); }
  tin(Lm, c => { c.moveTo(-430, -50); for (const x of HX) { c.lineTo(x - 95, -50); c.ellipse(x, -50, 95, 24, 0, Math.PI, 0, true); } c.lineTo(430, -50); c.lineTo(430, 230); c.lineTo(-430, 230); c.closePath(); }, { col: P.red, h: .55, bev: 10, dep: .35, gloss: .85, sh: 14 });
  ink(Lm, P.cream, c => { c.font = '400 58px RYE'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('WHACK-A-MOLE', 0, 120); for (const x of [-380, 380]) fillP(c, starP(x, 120, 22, 9)); });
  for (const x of [-400, -130, 130, 400]) rivet(Lm, x, 200, 8);
  // hammeren slår på det tomme hul efter HIDE
  const hs = after(tt, tH - .05, .18), hb = after(tt, tH + .25, .3);
  const ha = tt < tH - .05 ? .35 : lerp(.35, -.07, ein(hs)) + .2 * eout(hb);
  if (tt > tK + .3) { const Lha = sub(L, 440, 200, ha); tin(Lha, rrectP(-441, -13, 441, 26, 10), { col: P.brown, h: .6, bev: 6, sh: 10 }); tin(sub(Lha, -441, 0), rrectP(-56, -70, 112, 140, 28), { col: P.red, h: .8, bev: 14, gloss: 1, sh: 12 }); ink(sub(Lha, -441, 0), P.cream, c => { c.fillRect(-56, -12, 112, 24); }); }
  if (hs >= 1 && tt < tH + .6) { const k = after(tt, tH + .13, .45); tin(sub(Lm, 0, -110, 0, .6 + k * .6), starP(0, 0, 110, 50, 9), { col: P.sun, h: .7, bev: 8, gloss: 1, alpha: 1 - k }); tinText(sub(Lm, 0, -110, -.1, .6 + k * .6), 'POW!', '400 60px RYE', P.red, { dh: .1 }); }
};
// ---- P4 · "move your WAIST" (snurretop) + "FACE CARD VALID … PERFECT" (korthånd + dommerskilte 10 10 10) ----
PANELS[4] = (L, tt) => {
  const tW = T(7, 'waist'), tF = T(8, 'face'), tC = T(8, 'card'), tV = T(8, 'valid'), tP = T(8, 'perfect');
  const go = after(tt, tW - .1, .3), sway = Math.sin((tt - tW) * 5) * .22 * go, spin = tt * (2 + 10 * go);
  const Lt = sub(L, -190, -200 + Math.abs(Math.sin((tt - tW) * 5)) * -20 * go, sway);
  tin(sub(L, -190, 110), ell(0, 0, 150 + 30 * go, 22), { col: P.pinkD, h: .2, bev: 10, alpha: .5 });
  tin(sub(Lt, 0, -250), rrectP(-14, -90, 28, 100, 10), { col: P.steel, metal: .9, gloss: 1, h: .7, bev: 7, sh: 10 });
  tin(sub(Lt, 0, -350), circ(0, 0, 26), { col: P.red, h: .9, bev: 14, gloss: 1 });
  const topP = c => { c.moveTo(-230, -60); c.bezierCurveTo(-230, -180, 230, -180, 230, -60); c.bezierCurveTo(230, 40, 60, 160, 0, 300); c.bezierCurveTo(-60, 160, -230, 40, -230, -60); c.closePath(); };
  tin(Lt, topP, { col: P.teal, h: .7, bev: 26, dep: .5, gloss: 1, sh: 16 });
  ink(Lt, P.sun, c => { c.save(); topP(c); c.clip(); for (let k = -8; k < 8; k++) { const x = k * 70 + pmod(spin * 70, 140); c.beginPath(); c.moveTo(x, -200); c.lineTo(x + 35, -200); c.lineTo(x + 5, 320); c.lineTo(x - 30, 320); c.closePath(); if (k % 2 === 0) c.fill(); } c.restore(); });
  ink(Lt, P.red, c => { c.save(); topP(c); c.clip(); c.fillRect(-240, -70, 480, 40); c.restore(); });
  ink(Lt, P.cream, c => { for (let i = -3; i <= 3; i++) fillP(c, starP(i * 62 + pmod(spin * 40, 62) - 31, -50, 13, 5.5)); });
  if (go > 0) ink(L, P.navy, c => { c.lineWidth = 6; c.lineCap = 'round'; c.globalAlpha = go * .8; for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(-190, -200, 270 + i * 28, s > 0 ? -.35 : Math.PI - .35, s > 0 ? .35 : Math.PI + .35); c.stroke(); } });
  // korthånden
  const f1 = eout(after(tt, tF - .2, .3)), f2 = eout(after(tt, tC - .1, .3));
  if (f1 > 0) { const base = sub(L, 215, -150 + (1 - f1) * 700);
    for (const [i, a] of [[0, -.42], [1, .42]]) { faceCard({ ...sub(base, 0, 160, a * (.4 + .6 * f2)), x: sub(sub(base, 0, 160, a * (.4 + .6 * f2)), 0, -160).x, y: sub(sub(base, 0, 160, a * (.4 + .6 * f2)), 0, -160).y, s: .82 }, 1, 0, 0, tt); }
    faceCard({ ...base, s: .9 }, 1, 0, after(tt, tV - .04, .22), tt); }
  // dommerskilte 10 10 10
  for (let i = 0; i < 3; i++) { const k = spring(after(tt, tP - .1 + i * .1, .9)); if (k <= 0) continue; const Lj = sub(L, -300 + i * 300, 520 - 330 * k, (i - 1) * .12);
    tin(Lj, rrectP(-14, 0, 28, 260, 10), { col: P.brown, h: .55, bev: 6, sh: 10 });
    tin(Lj, rrectP(-110, -130, 220, 150, 18), { col: P.white, h: .65, bev: 10, gloss: .9, sh: 14 });
    tinText(sub(Lj, 0, -54), '10', '400 108px RYE', P.red, { dh: .14 }); }
  const Ld = sub(L, 0, 470); tin(Ld, rrectP(-470, -90, 940, 200, 16), { col: P.red, h: .6, bev: 12, gloss: .85, sh: 16 });
  tin(sub(Ld, 0, -90), rrectP(-490, -18, 980, 36, 10), { col: P.cream, h: .7, bev: 6, gloss: .8 });
  ink(Ld, P.cream, c => { c.font = '400 54px RYE'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('THE JUDGES', 0, 10); for (const x of [-380, 380]) fillP(c, starP(x, 10, 24, 10)); });
  if (tt > tP) for (let i = 0; i < 18; i++) { const k = after(tt, tP + i * .02, 1.1), a = hash2(i, 4) * TAU; if (k <= 0 || k >= 1) continue; tin(sub(L, Math.cos(a) * 420 * eout(k), 200 - Math.sin(a) * 300 * eout(k) + k * k * 300, k * 6, 1 - k * .5), starP(0, 0, 16, 7), { col: [P.sun, P.red, P.teal, P.cream][i % 4], h: .7, bev: 4, gloss: 1 }); }
};
// ---- P5 · "PATIENT if it's WORTH it" + "BIRKIN, then EARN it" (gribemaskine) ----
PANELS[5] = (L, tt) => {
  const tPa = T(9, 'patient'), tWo = T(9, 'worth'), tB = T(10, 'birkin'), tE = T(10, 'earn');
  const M = sub(L, 0, -40);
  tin(M, rrectP(-400, -560, 800, 1120, 30), { col: P.red, h: .55, bev: 14, dep: .35, gloss: .85, sh: 18 });
  tin(M, rrectP(-300, -540, 600, 92, 18), { col: P.navy, h: .6, bev: 8, gloss: .8 });
  tinText(sub(M, 0, -494), 'PRIZE CLAW', '400 62px RYE', P.sun, { dh: .14, sp: 4 });
  for (let i = 0; i < 9; i++) bulb(M, -360 + i * 90, -420, 10, bulbOn(i, tt) > .5 ? 1 : .2);
  tin(M, rrectP(-360, -390, 720, 720, 16), { col: '#26306a', h: .25, bev: 8, dep: .6, gloss: .5 });
  ink(M, '#2f3b80', c => { for (let i = 0; i < 8; i++) fillP(c, starP(-300 + i * 86, -330 + (i % 2) * 60, 14, 6)); });
  // præmiebunken
  const balls = [[-300, 270, 58, P.teal], [-200, 290, 62, P.sun], [-90, 280, 58, P.pink], [180, 290, 60, P.teal], [290, 270, 56, P.sun], [-250, 200, 52, P.red], [-140, 215, 50, P.cream], [230, 210, 52, P.pink], [120, 280, 56, P.red], [310, 190, 44, P.cream]];
  for (const [x, y, r, col] of balls) { tin(sub(M, x, y), circ(0, 0, r), { col, h: .75, bev: r * .6, dep: .5, gloss: 1, sh: 8 }); ink(sub(M, x, y), P.white, c => { c.globalAlpha = .5; fillP(c, starP(0, 0, r * .4, r * .17)); }); }
  // klo-bane
  const down = eio(after(tt, tPa - .1, .75)), grab = eout(after(tt, tWo - .1, .2)), lift = eio(after(tt, tWo + .25, tB - tWo - .3)), out = eio(after(tt, tB + .1, .5));
  const cx = lerp(-120, 40, eio(after(tt, -1, tPa))) + lerp(0, 140, out), cy = -330 + 420 * down - 470 * lift;
  tin(sub(M, 0, -372), rrectP(-350, -8, 700, 16, 6), { col: P.steel, metal: .9, gloss: 1, h: .6, bev: 4 });
  tin(sub(M, cx, -372), rrectP(-36, -16, 72, 32, 8), { col: P.steel, metal: .9, gloss: 1, h: .7, bev: 6 });
  ink(M, '#9ea3ab', c => { c.lineWidth = 5; c.beginPath(); c.moveTo(cx, -360); c.lineTo(cx, cy - 40); c.stroke(); }, { metal: .9, gloss: 1 });
  // tasken (hænger i kloen efter WORTH)
  const bagX = lift > 0 || grab >= 1 ? cx : 40, bagY = lift > 0 || grab >= 1 ? cy + 150 : 240 - 40 + 150 - 150 + 100;
  const Lbag = sub(M, bagX, Math.min(bagY, 240), (lift > 0 ? Math.sin(tt * 6) * .08 : 0));
  tin(Lbag, c => { c.moveTo(-50, -80); c.bezierCurveTo(-50, -140, 50, -140, 50, -80); c.lineTo(36, -80); c.bezierCurveTo(36, -122, -36, -122, -36, -80); c.closePath(); }, { col: '#7a3d18', h: .7, bev: 6, gloss: .7 });
  tin(Lbag, c => { c.moveTo(-110, -80); c.lineTo(110, -80); c.lineTo(130, 70); c.quadraticCurveTo(0, 82, -130, 70); c.closePath(); }, { col: P.orange, h: .65, bev: 14, dep: .4, gloss: .85, sh: 14 });
  tin(Lbag, c => { c.moveTo(-112, -80); c.lineTo(112, -80); c.lineTo(100, -20); c.lineTo(-100, -20); c.closePath(); }, { col: '#c76a1c', h: .75, bev: 6, gloss: .85 });
  tin(sub(Lbag, 0, -20), rrectP(-22, -16, 44, 32, 6), { col: P.gold, metal: .8, gloss: 1, h: .85, bev: 6 });
  const tag = spring(after(tt, tB - .06, .9));
  if (tag > 0) { const Lg = { ...sub(Lbag, -120, 40, -.3 + .12 * Math.sin(tt * 4)), s: tag, fx: true }; ink(Lbag, P.cream, c => { c.lineWidth = 3; c.beginPath(); c.moveTo(-70, -40); c.lineTo(-120, 40); c.stroke(); });
    tin(Lg, poly([-10, -40, 190, -40, 190, 40, -10, 40, -40, 0]), { col: P.cream, h: .6, bev: 6, gloss: .8, sh: 10 }); tinText({ ...sub(Lg, 82, 2), fx: false }, 'BIRKIN', '400 44px ALFA', P.red, { dh: .1 }); }
  // kloen
  const Lcl = sub(M, cx, cy);
  tin(Lcl, rrectP(-40, -50, 80, 50, 14), { col: P.steel, metal: .9, gloss: 1, h: .75, bev: 10, sh: 10 });
  for (const s of [-1, 1]) { const op = lerp(.55, .05, grab); tin(sub(Lcl, s * 30, -4, s * op), c => { c.moveTo(-10 * s, 0); c.lineTo(10 * s, 0); c.quadraticCurveTo(s * 60, 60, s * 22, 110); c.lineTo(s * 8, 100); c.quadraticCurveTo(s * 34, 60, -10 * s, 14); c.closePath(); }, { col: P.steel, metal: .9, gloss: 1, h: .75, bev: 6, sh: 10 }); }
  // front: rude-kant, udløb og billetter
  tin(M, c => { c.rect(-400, 330, 800, 230); }, { col: P.red, h: .6, bev: 10, gloss: .85 });
  tin(sub(M, -200, 440), rrectP(-110, -60, 220, 120, 14), { col: P.black, h: .2, bev: 8, dep: .6 });
  tinText(sub(M, -200, 365), 'PRIZE', '400 34px ALFA', P.cream, { dh: .1 });
  tin(sub(M, 200, 400), rrectP(-120, -14, 240, 28, 8), { col: P.black, h: .2, bev: 5, dep: .6 });
  const tk = after(tt, tE - .05, .6);
  if (tk > 0) { const n = Math.floor(tk * 7); for (let i = 0; i <= n; i++) { const Lk = sub(M, 200 + Math.sin(i * 1.3) * 14, 440 + i * 58, Math.sin(i * 1.7) * .12);
    tin(Lk, rrectP(-130, -26, 260, 54, 8), { col: P.sun, h: .55, bev: 5, gloss: .8, sh: 6 }); ink(Lk, P.red, c => { c.font = '400 34px ALFA'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('★ EARN IT ★', 0, 2); }); } }
  for (const [x, y] of [[-380, -540], [380, -540], [-380, 540], [380, 540]]) rivet(M, x, y, 9);
};
// fælles småting
function crescentP(R, cx, cy, r) { return c => { const d = Math.hypot(cx, cy), a = (R * R - r * r + d * d) / (2 * d), al = Math.atan2(cy, cx), be = Math.acos(clamp(a / R, -1, 1));
  c.arc(0, 0, R, al + be, al + TAU - be); const p1 = [Math.cos(al + be) * R - cx, Math.sin(al + be) * R - cy], p2 = [Math.cos(al - be) * R - cx, Math.sin(al - be) * R - cy];
  const f1 = Math.atan2(p1[1], p1[0]), f2 = Math.atan2(p2[1], p2[0]); let dlt = f1 - f2; while (dlt <= -Math.PI) dlt += TAU; while (dlt > Math.PI) dlt -= TAU;
  const mid = f2 + dlt / 2; if (Math.cos(mid - (al + Math.PI)) < 0) dlt -= Math.sign(dlt) * TAU;
  for (let i = 0; i <= 24; i++) { const f = f2 + dlt * i / 24; c.lineTo(cx + Math.cos(f) * r, cy + Math.sin(f) * r); } c.closePath(); }; }
const flameP = (x, y, w, h, ph) => c => { c.moveTo(x - w, y); c.bezierCurveTo(x - w * 1.1, y - h * .45, x - w * .2 + Math.sin(ph) * w * .3, y - h * .6, x + Math.sin(ph * 1.3) * w * .35, y - h); c.bezierCurveTo(x + w * .3 + Math.sin(ph) * w * .2, y - h * .55, x + w * 1.1, y - h * .45, x + w, y); c.quadraticCurveTo(x, y + w * .5, x - w, y); c.closePath(); };
function burst(L, x, y, k, word, col = P.sun, tc = P.red, R = 120) { if (k <= 0) return; const Lb = { ...sub(L, x, y, -.12), s: k }; tin(Lb, starP(0, 0, R, R * .6, 10), { col, h: .7, bev: 8, gloss: .9, sh: 10 }); tinText(Lb, word, `400 ${Math.round(R * .42)}px RYE`, tc, { dh: .12 }); }
// ---- P6 · "make FIRE, like FURNACE" (bugovn) + "PULL UP … NIGHT with a PURPOSE" (blikbil med lygter) ----
PANELS[6] = (L, tt) => {
  const tFi = T(11, 'fire'), tFu = T(11, 'furnace'), tPu = T(12, 'pull'), tN = T(12, 'night'), tPp = T(12, 'purpose');
  // måne og stjerner (NIGHT)
  const mo = spring(after(tt, tN - .1, 1));
  for (let i = 0; i < 9; i++) { const tw = .5 + .5 * Math.sin(tt * 3 + i * 2.1); tin(sub(L, -420 + hash2(i, 1) * 840, -560 + hash2(i, 2) * 260, 0, .5 + .6 * tw * (tt > tN ? 1 : .4)), starP(0, 0, 14, 6), { col: P.cream, h: .7, bev: 3, gloss: 1, emis: tt > tN ? .6 * tw : 0 }); }
  if (mo > 0) { const Lm = { ...sub(L, 300, -430, -.2), s: mo }; tin(Lm, crescentP(110, 60, -34, 96), { col: P.cream, h: .7, bev: 14, gloss: .9, sh: 12, emis: .35 }); }
  // ovnen
  const Lo = sub(L, -175, -120, 0, .92), open_ = eout(after(tt, tFi - .12, .25)), roar = after(tt, tFu - .1, .3), heat = clamp(open_ * .4 + roar * .6);
  tin(sub(Lo, 0, -330), rrectP(-34, -260, 68, 300, 10), { col: '#3a3634', metal: .5, gloss: .8, h: .6, bev: 10, sh: 12 });
  tin(sub(Lo, 0, -560), rrectP(-50, -16, 100, 32, 8), { col: '#3a3634', metal: .5, gloss: .8, h: .7, bev: 6 });
  for (const s of [-1, 1]) tin(sub(Lo, s * 110, 300, s * .25), rrectP(-18, -20, 36, 110, 10), { col: P.black, h: .6, bev: 7, sh: 10 });
  tin(Lo, c => { c.moveTo(-120, -300); c.lineTo(120, -300); c.bezierCurveTo(240, -200, 250, 200, 140, 300); c.lineTo(-140, 300); c.bezierCurveTo(-250, 200, -240, -200, -120, -300); c.closePath(); }, { col: mixHex('#2b2727', '#8f1c14', heat * .45), metal: .3, gloss: .85, h: .7, bev: 28, dep: .5, sh: 18, emis: heat * .35 });
  for (const y of [-240, 250]) tin(sub(Lo, 0, y), rrectP(-200, -16, 400, 32, 10), { col: P.gold, metal: .7, gloss: 1, h: .75, bev: 6 });
  tin(Lo, ell(0, 30, 110, 120), { col: '#120c0a', h: .2, bev: 10, dep: .6 });
  // flammer i ovnen (+ op af skorstenen på FURNACE)
  const ph = tt * 9, fh = 80 + 120 * open_ + 160 * roar;
  if (open_ > 0) { for (const [dx, w, col, e] of [[-40, 50, P.red, .5], [30, 44, P.orange, .7], [0, 36, P.sun, .9], [-5, 18, P.cream, 1]]) tin(sub(Lo, dx, 120), flameP(0, 0, w * (1 + roar * .4), fh * (w / 50), ph + dx), { col, h: .6, bev: 6, gloss: .6, emis: e }); }
  if (roar > 0) for (let i = 0; i < 4; i++) { const k = pmod(tt * 1.6 + i * .25, 1); tin(sub(Lo, Math.sin(i * 2 + tt * 3) * 20, -620 - k * 140, 0, (1 - k) * roar), flameP(0, 0, 40, 120, ph + i), { col: [P.orange, P.sun, P.red, P.sun][i], h: .6, bev: 5, emis: .8 }); }
  // ovnlågen svinger op
  const Ld = sub(Lo, -110, 30); const dsx = Math.cos(open_ * 1.35);
  tin({ ...Ld, sx: Math.max(.05, dsx) }, c => { c.ellipse(110, 0, 110, 120, 0, 0, TAU); }, { col: '#3a3634', metal: .5, gloss: .9, h: .65, bev: 12, sh: 12 });
  ink({ ...Ld, sx: Math.max(.05, dsx) }, P.black, c => { for (let i = -2; i <= 2; i++) fillP(c, rrectP(110 + i * 30 - 8, -60, 16, 120, 8)); });
  if (roar > 0) for (let i = 0; i < 14; i++) { const k = pmod(tt * .9 + hash2(i, 3), 1); tin(sub(Lo, (hash2(i, 5) - .5) * 300, -300 - k * 300), circ(0, 0, 6 * (1 - k)), { col: P.sun, h: .8, bev: 3, emis: 1 }); }
  // bilen kører ind (PULL UP) og tænder lygterne (PURPOSE)
  const drive = eout(after(tt, tPu - .25, .6)), bump = Math.sin(after(tt, tPu + .35, .6) * Math.PI * 3) * (1 - after(tt, tPu + .35, .6)) * 12;
  if (drive > 0) { const Lc = sub(L, lerp(760, 200, drive), 380 + bump);
    const beam = after(tt, tPp - .05, .12);
    if (beam > 0) ink(Lc, '#fff3b0', c => { c.globalAlpha = .55 * beam; c.beginPath(); c.moveTo(-240, -20); c.lineTo(-900, -200); c.lineTo(-900, 160); c.closePath(); c.fill(); }, { emis: .7 * beam, gloss: 0 });
    for (const x of [-150, 150]) { tin(sub(Lc, x, 110), circ(0, 0, 56), { col: P.black, h: .7, bev: 18, gloss: .7, sh: 10 }); tin(sub(Lc, x, 110, tt * -8 * (1 - drive)), c => { c.arc(0, 0, 26, 0, TAU); }, { col: P.steel, metal: .9, gloss: 1, h: .85, bev: 10 }); }
    tin(Lc, c => { c.moveTo(-260, 90); c.lineTo(-250, 0); c.quadraticCurveTo(-240, -40, -160, -50); c.lineTo(-90, -130); c.quadraticCurveTo(0, -160, 90, -130); c.lineTo(150, -50); c.quadraticCurveTo(250, -40, 260, 20); c.lineTo(260, 90); c.closePath(); }, { col: P.teal, h: .65, bev: 22, dep: .45, gloss: 1, sh: 16 });
    tin(Lc, c => { c.moveTo(-80, -112); c.quadraticCurveTo(0, -136, 80, -112); c.lineTo(120, -56); c.lineTo(-120, -56); c.closePath(); }, { col: '#bfe6f5', h: .6, bev: 6, gloss: 1, metal: .3 });
    ink(Lc, P.cream, c => { c.fillRect(-255, 20, 515, 18); }, { gloss: .9 });
    tin(sub(Lc, 0, 70), rrectP(-70, -24, 140, 48, 8), { col: P.cream, h: .6, bev: 5, gloss: .8 }); ink(sub(Lc, 0, 70), P.red, c => { fillP(c, heartP(-38, 2, 20)); c.font = '400 30px ALFA'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('ND', 18, 2); });
    tin(sub(Lc, -238, 0), ell(0, 0, 20, 28), { col: '#fff3c4', h: .85, bev: 10, gloss: 1, emis: beam > 0 ? .95 : 0 });
    tin(sub(Lc, 250, 30), rrectP(-10, -16, 20, 32, 6), { col: P.red, h: .8, bev: 5, gloss: 1, emis: .3 });
    if (drive < 1) ink(Lc, P.cream, c => { c.lineWidth = 6; c.lineCap = 'round'; c.globalAlpha = 1 - drive; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(290, -40 + i * 50); c.lineTo(390 + i * 30, -40 + i * 50); c.stroke(); } }); }
};
// ---- P7 · "EYE CONTACT is FLIRTING" (blik-øjne med vipper) + "I'm SURFING" (surfer på litho-bølger) ----
PANELS[7] = (L, tt) => {
  const tE = T(13, 'eye'), tC = T(13, 'contact'), tF = T(13, 'flirting'), tS = T(14, 'surfing');
  const op = eout(after(tt, tE - .15, .25)), stare = eio(after(tt, tC - .05, .25)), wink = Math.sin(clamp(after(tt, tF - .05, .4)) * Math.PI);
  const Le = sub(L, 0, -280, 0, 1 + .06 * stare);
  tin(Le, rrectP(-430, -190, 860, 380, 190), { col: P.pink, h: .55, bev: 14, gloss: .85, sh: 16 });
  for (const s of [-1, 1]) { const E = sub(Le, s * 200, 0), lid = s < 0 ? Math.max(1 - op, wink) : 1 - op;
    tin(E, ell(0, 0, 160, 140), { col: P.white, h: .7, bev: 16, gloss: 1 });
    const lx = lerp(Math.sin(tt * 1.3) * 50, 0, stare), ly = lerp(20, 0, stare);
    tin(sub(E, lx, ly), circ(0, 0, 74), { col: P.teal, h: .8, bev: 12, gloss: 1 }); tin(sub(E, lx, ly), circ(0, 0, 40 + 8 * stare), { col: P.black, h: .85, bev: 10, gloss: 1 });
    ink(E, P.white, c => { fillP(c, circ(lx - 22, ly - 26, 14)); fillP(c, circ(lx + 18, ly + 18, 6)); }, { gloss: 1, emis: .2 });
    if (lid > .01) tin(E, c => { c.ellipse(0, 0, 164, 144, 0, Math.PI, 0); c.lineTo(164, -144 + 288 * lid); c.bezierCurveTo(80, -144 + 300 * lid, -80, -144 + 300 * lid, -164, -144 + 288 * lid); c.closePath(); }, { col: P.pinkD, h: .8, bev: 10, gloss: .9 });
    const ly2 = -144 + 288 * lid; ink(E, P.black, c => { c.lineWidth = 9; c.lineCap = 'round'; for (let i = 0; i < 5; i++) { const x = -120 + i * 60, y = ly2 + (lid > .5 ? 10 : -Math.cos((x / 164) * 1.3) * 30 + 34); c.beginPath(); c.moveTo(x, y); c.lineTo(x * 1.15, y - 46); c.stroke(); } }, { gloss: .9 }); }
  const hk = after(tt, tF + .05, 1.1);
  if (hk > 0 && hk < 1) for (let i = 0; i < 3; i++) { const k = clamp(hk * 1.4 - i * .15); if (k <= 0) continue; tin(sub(Le, -200 - 140 * k + i * 40, -170 - 220 * k, (i - 1) * .3, (1 - k * .3) * (1 - Math.pow(k, 6))), heartP(0, 0, 60 - i * 12), { col: P.red, h: .8, bev: 10, gloss: 1, sh: 10 }); }
  // bølgerne
  const wv = (y, amp, ph, col, colD) => { const P2 = c => { c.moveTo(-520, 640); c.lineTo(-520, y); for (let x = -520; x <= 520; x += 20) c.lineTo(x, y + Math.sin(x / 90 + ph) * amp); c.lineTo(520, 640); c.closePath(); }; tin(L, P2, { col, h: .5, bev: 12, gloss: .9, sh: 10 }); ink(L, colD, c => { c.lineWidth = 6; for (let x = -520; x <= 520; x += 180) { const yy = y + Math.sin(x / 90 + ph) * amp; c.beginPath(); c.arc(x + 30, yy + 34, 24, Math.PI, TAU * .9); c.stroke(); } }); };
  const sw = tt * 1.6;
  wv(150, 26, sw, '#39b6d8', '#1f86a8');
  // surferen
  const ride = after(tt, tS - .6, 1.6), sx = lerp(-700, 520, eio(ride)), sy = 210 + Math.sin(sx / 90 + sw * 1.3) * 28 - Math.sin(ride * Math.PI) * 70;
  if (ride > 0 && ride < 1) { const Lsu = sub(L, sx, sy, -.08 + Math.sin(tt * 4) * .06);
    tin(Lsu, ell(0, 60, 170, 22, 0), { col: P.red, h: .7, bev: 10, gloss: 1, sh: 10 }); ink(sub(Lsu, 0, 60), P.cream, c => c.fillRect(-160, -4, 320, 8));
    for (const s of [-1, 1]) tin(Lsu, legP(s * 30, -40, s * .5, -s * .3, 50, 50), { col: '#8a5a3a', h: .6, bev: 6 });
    tin(sub(Lsu, 0, -60), rrectP(-40, -30, 80, 46, 14), { col: P.sun, h: .7, bev: 8, gloss: .9 });
    tin(sub(Lsu, 0, -120), rrectP(-34, -60, 68, 76, 20), { col: P.white, h: .7, bev: 8, gloss: .9 });
    for (const s of [-1, 1]) tin(sub(Lsu, s * 34, -150, s * -1.2), rrectP(-12, 0, 24, 90, 12), { col: '#8a5a3a', h: .65, bev: 6 });
    tin(sub(Lsu, 0, -215), circ(0, 0, 40), { col: '#8a5a3a', h: .75, bev: 14, gloss: .8 });
    tin(sub(Lsu, 0, -238), c => { c.arc(0, 0, 42, Math.PI, 0); c.lineTo(70, 4); c.lineTo(-42, 4); c.closePath(); }, { col: P.red, h: .8, bev: 8, gloss: 1 });
    ink(sub(Lsu, 0, -215), P.black, c => { fillP(c, circ(14, -4, 5)); c.lineWidth = 3; c.beginPath(); c.arc(8, 8, 12, .2, Math.PI - .4); c.stroke(); }); }
  wv(290, 30, sw * 1.3 + 2, '#1f9e9a', '#167a77');
  wv(430, 34, sw * 1.1 + 4, P.navy, '#2c3a72');
  if (ride > .3 && ride < 1) for (let i = 0; i < 10; i++) { const k = pmod(tt * 2 + i * .1, 1); tin(sub(L, sx - 160 - k * 120, sy + 40 - Math.sin(k * Math.PI) * 80, 0, 1 - k), circ(0, 0, 10), { col: P.white, h: .8, bev: 4, gloss: 1 }); }
};
// ---- P8 · "BUMPER, then TWERK it" / "BUMPER, then SHAKE it" (radiobiler) ----
function bumperCar(L, col, num, tilt = 0, spark = 0, tt = 0) {
  tin(sub(L, 60, -60), rrectP(-8, -940, 16, 940, 8), { col: P.steel, metal: .9, gloss: 1, h: .6, bev: 5, sh: 8 });
  tin(L, rrectP(-200, -40, 400, 130, 60), { col: P.black, h: .6, bev: 22, dep: .5, gloss: .5, sh: 14 });
  const Lb = sub(L, 0, -20, tilt);
  tin(Lb, c => { c.moveTo(-180, 60); c.lineTo(-170, -60); c.quadraticCurveTo(-160, -120, -60, -120); c.lineTo(-20, -60); c.lineTo(120, -60); c.quadraticCurveTo(190, -60, 185, 60); c.closePath(); }, { col, h: .65, bev: 20, dep: .45, gloss: 1, sh: 10 });
  tin(sub(Lb, -100, -40), rrectP(-50, -60, 100, 70, 20), { col: P.redD, h: .6, bev: 8, gloss: .8 });
  tin(sub(Lb, 60, -10), circ(0, 0, 44), { col: P.cream, h: .7, bev: 8, gloss: .9 }); tinText({ ...sub(Lb, 60, -8), fx: false }, num, '400 50px RYE', P.red, { dh: .1 });
  ink(Lb, P.cream, c => { c.fillRect(-170, 20, 350, 10); });
  if (spark > 0) for (let i = 0; i < 8; i++) { const a = i / 8 * TAU + tt * 3; tin(sub(L, 60 + Math.cos(a) * 40 * (1 + spark), -990 + Math.sin(a) * 30 * (1 + spark), a, spark), starP(0, 0, 16, 5, 4), { col: '#fff3b0', h: .8, bev: 3, emis: 1 }); }
}
PANELS[8] = (L, tt) => {
  const tB1 = T(15, 'bumper'), tTw = T(15, 'twerk'), tB2 = T(16, 'bumper'), tSh = T(16, 'shake');
  tin(sub(L, 0, -600), rrectP(-520, -20, 1040, 40, 8), { col: '#555a62', metal: .8, gloss: .9, h: .5, bev: 6 });
  ink(L, '#3c4047', c => { c.lineWidth = 3; for (let x = -500; x <= 500; x += 40) { c.beginPath(); c.moveTo(x, -620); c.lineTo(x + 20, -580); c.stroke(); } });
  tin(L, c => { c.moveTo(-520, 40); c.lineTo(520, 40); c.lineTo(520, 640); c.lineTo(-520, 640); c.closePath(); }, { col: '#2b3a4a', h: .3, bev: 0, gloss: .9 });
  ink(L, '#34495e', c => { for (let i = 0; i < 12; i++) { c.fillRect(-520 + i * 100, 40, 50, 600); } });
  // bil A kører ind i bil B på BUMPER; B hopper bagi på TWERK; anden runde; alle ryster på SHAKE
  const hit = t0 => eout(after(tt, t0 - .35, .35)) - eout(after(tt, t0 + .05, .5)) * .6;
  const a1 = hit(tB1), a2 = hit(tB2);
  const tw = after(tt, tTw - .05, .9), twk = Math.abs(Math.sin(tw * Math.PI * 4)) * (1 - tw) * (tw > 0 ? 1 : 0);
  const sh = after(tt, tSh - .05, .8), shk = Math.sin(tt * 60) * (1 - sh) * (sh > 0 && sh < 1 ? 1 : 0);
  const Ax = -250 + 110 * a1 + 40 * a2, Bx = 240 - 30 * a1 + (tt > tB2 - .4 ? -80 * a2 : 0);
  bumperCar({ ...sub(L, Bx + shk * 10, 330 - twk * 40, -twk * .12 + shk * .03, 1.25), fx: true }, P.sun, '2', 0, Math.max(pulse(tt, tB1, .5), pulse(tt, tSh, .8)), tt);
  bumperCar(sub(L, Ax + shk * 10, 420, shk * .03, 1.25), P.teal, '7', 0, Math.max(pulse(tt, tB2, .5), pulse(tt, tSh, .8)), tt);
  burst(L, 0, 120, spring(after(tt, tB1, .8)) * (1 - after(tt, tB1 + .55, .2)), 'BUMP!');
  burst(L, 0, 120, spring(after(tt, tB2, .8)) * (1 - after(tt, tB2 + .55, .2)), 'BUMP!', P.cream);
  if (tw > 0 && tw < 1) ink(L, P.cream, c => { c.lineWidth = 7; c.lineCap = 'round'; for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(Bx + 220, 330, 50 + i * 26, -.8, .8); c.stroke(); } }, { alpha: 1 - tw });
  if (sh > 0 && sh < 1) for (let i = 0; i < 16; i++) { const k = pmod(tt * 1.4 + hash2(i, 7), 1); tin(sub(L, (hash2(i, 9) - .5) * 900, -560 + k * 700, k * 5), starP(0, 0, 12, 5, 4), { col: '#fff3b0', h: .8, bev: 3, emis: 1, alpha: 1 - sh }); }
};
// ---- P9 · "VIBRATE it, EMBRACE it" (blik-telefon) + "BABY … MAKE it" (stork med bylt) ----
PANELS[9] = (L, tt) => {
  const tV = T(17, 'vibrate'), tEm = T(17, 'embrace'), tB = T(18, 'baby');
  const vib = after(tt, tV - .05, .1) * (1 - after(tt, tEm + 1.2, .3)), jit = vib * Math.sin(tt * 80) * 10;
  const Lp = sub(L, jit, -230 + Math.cos(tt * 77) * vib * 4, jit * .004);
  tin(Lp, rrectP(-180, -300, 360, 600, 50), { col: P.black, h: .65, bev: 18, dep: .45, gloss: 1, sh: 18 });
  tin(Lp, rrectP(-150, -250, 300, 430, 24), { col: '#1a2a3a', h: .45, bev: 6, dep: .5, gloss: 1, metal: .2 });
  const lit = eout(after(tt, tEm - .1, .2));
  ink(Lp, mixHex('#0d1a2a', '#e8f6ff', lit * .25), c => { c.fillRect(-140, -240, 280, 410); }, { emis: lit * .3 });
  ink(Lp, P.sun, c => { c.font = '400 54px RYE'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.globalAlpha = .25 + .75 * lit; c.fillText('EMBRACE', 0, -60); c.fillText('IT', 0, 10); }, { emis: lit * .9, gloss: 1 });
  tin(sub(Lp, 0, 240), circ(0, 0, 30), { col: '#333', metal: .6, gloss: 1, h: .7, bev: 10 });
  if (vib > 0) ink(L, P.cream, c => { c.lineWidth = 8; c.lineCap = 'round'; for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(0, -230, 240 + i * 30, s > 0 ? -.4 : Math.PI - .4, s > 0 ? .4 : Math.PI + .4); c.stroke(); } }, { alpha: vib });
  // EMBRACE: to hjerter med arme krammer foran telefonen
  const hg = eout(after(tt, tEm - .2, .4)) * (1 - ein(after(tt, tB - 1.1, .35))), squeeze = pulse(tt, tEm + .25, .8);
  if (hg > 0) for (const s of [-1, 1]) { const Lh = sub(L, s * lerp(600, 80 - squeeze * 10, hg), 190, -s * .15, 1.3 + squeeze * .08);
    tin(Lh, heartP(0, 0, 110), { col: s < 0 ? P.red : P.pink, h: .75, bev: 14, gloss: 1, sh: 14 });
    ink(Lh, P.black, c => { c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.arc(-s * 6 - 18, -10, 9, Math.PI + .3, -.3); c.arc(-s * 6 + 18, -10, 9, Math.PI + .3, -.3); c.stroke(); });
    tin(Lh, c => { c.moveTo(-s * 60, 10); c.quadraticCurveTo(-s * 140, -10, -s * 160, -60); c.lineTo(-s * 140, -72); c.quadraticCurveTo(-s * 120, -30, -s * 50, -10); c.closePath(); }, { col: s < 0 ? P.red : P.pink, h: .7, bev: 6, gloss: 1 }); }
  // storken med bylten (BABY)
  const fly = after(tt, tB - .9, 2.2), fx = lerp(760, -760, eio(fly)), fy = 330 + Math.sin(fly * TAU) * 30, flap = Math.sin(tt * 10);
  if (fly > 0 && fly < 1) { const Ls = sub(L, fx, fy);
    tin(sub(Ls, 60, 40, -.4), rrectP(-6, 0, 12, 160, 6), { col: P.orange, h: .5, bev: 4 }); tin(sub(Ls, 80, 40, -.6), rrectP(-6, 0, 12, 160, 6), { col: P.orange, h: .5, bev: 4 });
    tin(Ls, ell(40, 0, 140, 60, -.1), { col: P.white, h: .7, bev: 16, gloss: .9, sh: 14 });
    tin(sub(Ls, 60, -30, -.3 - flap * .6), c => { c.moveTo(0, 0); c.bezierCurveTo(40, -140, 160, -200, 220, -160); c.bezierCurveTo(150, -110, 90, -40, 60, 10); c.closePath(); }, { col: P.white, h: .75, bev: 8, gloss: .9 });
    ink(sub(Ls, 60, -30, -.3 - flap * .6), P.black, c => { c.beginPath(); c.moveTo(150, -170); c.quadraticCurveTo(190, -180, 220, -160); c.quadraticCurveTo(190, -140, 160, -130); c.closePath(); c.fill(); });
    tin(Ls, c => { c.moveTo(-70, -20); c.quadraticCurveTo(-130, -60, -150, -140); c.lineTo(-120, -150); c.quadraticCurveTo(-110, -80, -50, -40); c.closePath(); }, { col: P.white, h: .7, bev: 8 });
    tin(sub(Ls, -150, -160), circ(0, 0, 36), { col: P.white, h: .75, bev: 12, gloss: .9 });
    tin(sub(Ls, -180, -160), poly([0, -10, -110, 20, 0, 12]), { col: P.orange, h: .8, bev: 5, gloss: 1 });
    ink(Ls, P.black, c => fillP(c, circ(-155, -170, 6)));
    const Lby = sub(Ls, -260, -60, Math.sin(tt * 5) * .15); ink(Ls, P.cream, c => { c.lineWidth = 4; c.beginPath(); c.moveTo(-250, -150); c.lineTo(-260, -110); c.stroke(); });
    tin(Lby, c => { c.moveTo(-70, -60); c.quadraticCurveTo(0, -20, 70, -60); c.quadraticCurveTo(80, 50, 0, 70); c.quadraticCurveTo(-80, 50, -70, -60); c.closePath(); }, { col: P.pink, h: .7, bev: 14, gloss: .9, sh: 12 });
    tin(sub(Lby, 0, 10), heartP(0, 0, 40), { col: P.red, h: .85, bev: 7, gloss: 1 }); }
};
// ---- P10 · "FIRST STEP … NEXT STEP, get NAKED" (slinky på trapper + slik uden papir) + "HENNY … WASTED" (flaske + skål) ----
function slinky(L, k, dx = 140, dy = 80) { // k: 0 = står på trinnet, 1 = står på næste trin (fjederen slår en bue)
  const n = 16, f = eio(clamp(k * 1.6)), b = eio(clamp(k * 1.6 - .6)), spread = f - b;
  for (let i = 0; i < n; i++) { const u = i / (n - 1), s = lerp(b, f, u), x = dx * s, y = dy * s - Math.sin(Math.PI * s) * 170 * Math.min(1, spread * 3) - (1 - Math.min(1, spread * 3)) * u * 70 - 14;
    tin(sub(L, x, y), ell(0, 0, 74, 18), { col: [P.red, P.orange, P.sun, P.grass, P.sky, P.pink][i % 6], gloss: 1, h: .55 + u * .3, bev: 6 }); } }
PANELS[10] = (L, tt) => {
  const tF = T(19, 'first'), tS1 = T(19, 'step'), tN = T(19, 'next'), tS2 = T(19, 'step', 1), tNa = T(19, 'naked'), tH = T(20, 'henny'), tW = T(20, 'wasted');
  // trappen
  for (let i = 0; i < 4; i++) { const x = -450 + i * 140, y = -420 + i * 80; tin(L, c => { c.rect(x, y, 600, 80); }, { col: [P.cream, P.sun, P.pink, P.sky][i], h: .5 + i * .03, bev: 8, gloss: .8, sh: 10 }); ink(L, P.navy, c => { c.font = '400 40px ALFA'; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText(String(i + 1), x + 20, y + 40); }); }
  const st = clamp(after(tt, tS1 - .3, .35) + after(tt, tS2 - .3, .35));
  const k1 = eio(after(tt, tS1 - .3, .35)), k2 = eio(after(tt, tS2 - .3, .35)), step = k1 + k2;
  const si = Math.min(2, Math.floor(step)); slinky(sub(L, -370 + 140 * si, -420 + 80 * si), step - si);
  // slikket smider papiret (NAKED)
  const un = after(tt, tNa - .08, .7), Lc = sub(L, -220, 120, .05 * Math.sin(tt * 2));
  tin(sub(Lc, 0, 140), rrectP(-12, 0, 24, 220, 10), { col: P.white, h: .55, bev: 6, sh: 8 });
  tin(Lc, circ(0, 0, 150), { col: P.pink, h: .75, bev: 22, gloss: 1, sh: 14 });
  ink(Lc, P.cream, c => { c.lineWidth = 26; c.beginPath(); for (let a = 0; a < 18; a += .2) { const r = a * 8; c.lineTo(Math.cos(a + tt) * r, Math.sin(a + tt) * r); } c.stroke(); }, { gloss: 1 });
  if (un < 1) { const fl = eout(un); for (const s of [-1, 1]) { const Lw = sub(Lc, s * (130 + fl * 300), -fl * 260, s * fl * 3, 1 - fl * .5);
    tin(Lw, poly([0, -50, s * 80, -90, s * 60, 0, s * 80, 90, 0, 50]), { col: '#d8f0f5', h: .4, bev: 6, gloss: 1, metal: .3, alpha: .8 * (1 - fl * .8) }); }
    if (un <= 0) tin(Lc, circ(0, 0, 158), { col: '#d8f0f5', h: .5, bev: 10, gloss: 1, metal: .3, alpha: .75 }); }
  burst(L, -220, -90, spring(after(tt, tNa, .8)) * (1 - after(tt, tNa + .7, .2)), 'POP!', P.cream, P.purple, 90);
  // HENNY: flaske glider ind; WASTED: glassene skåler
  const bi = eout(after(tt, tH - .3, .4)), Lb = sub(L, lerp(700, 240, bi), 230, Math.sin(after(tt, tW, .8) * Math.PI * 3) * (1 - after(tt, tW, .8)) * .12);
  tin(sub(Lb, 0, -260), rrectP(-26, -80, 52, 110, 10), { col: '#6b3a1a', h: .6, bev: 8, gloss: 1 }); tin(sub(Lb, 0, -350), rrectP(-32, -20, 64, 34, 8), { col: P.gold, metal: .7, gloss: 1, h: .8, bev: 6 });
  tin(Lb, c => { c.moveTo(-26, -230); c.quadraticCurveTo(-120, -190, -120, -80); c.lineTo(-120, 220); c.quadraticCurveTo(0, 240, 120, 220); c.lineTo(120, -80); c.quadraticCurveTo(120, -190, 26, -230); c.closePath(); }, { col: '#7a3d10', h: .7, bev: 22, dep: .4, gloss: 1, metal: .2, sh: 16 });
  tin(sub(Lb, 0, 40), rrectP(-100, -70, 200, 140, 14), { col: P.cream, h: .75, bev: 6, gloss: .7 });
  ink(sub(Lb, 0, 40), P.redD, c => { c.font = '400 46px RYE'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('HENNY', 0, -10); c.font = '400 22px LOB'; c.fillText('very special', 0, 34); });
  const cl = eout(after(tt, tW - .3, .3)), back = eout(after(tt, tW + .2, .4));
  const gin = eout(after(tt, tH + .1, .45)); if (gin > 0) for (const s of [-1, 1]) { const Lg = sub(L, s * lerp(lerp(760, 300, gin), 120 - back * 60, cl) - 40, 480, s * lerp(.3, -.25, cl) * (1 - back * .5));
    tin(Lg, c => { c.moveTo(-70, -110); c.lineTo(70, -110); c.lineTo(56, 80); c.lineTo(-56, 80); c.closePath(); }, { col: '#cfe8ee', h: .55, bev: 10, gloss: 1, metal: .3, alpha: .9, sh: 10 });
    tin(Lg, c => { c.moveTo(-62, -20); c.lineTo(62, -20); c.lineTo(56, 70); c.lineTo(-56, 70); c.closePath(); }, { col: P.orange, h: .6, bev: 6, gloss: 1, alpha: .85 }); }
  burst(L, -40, 300, spring(after(tt, tW, .8)) * (1 - after(tt, tW + .6, .2)), 'CLINK!', P.sun, P.red, 100);
};
// ---- P11 · "can't HANDLE, come TAKE it" (kasse + fjeder-hjerte) + "FRIENDS like me, and you HATE it" (fugle på en ledning) ----
PANELS[11] = (L, tt) => {
  const tHa = T(21, 'handle'), tTa = T(21, 'take'), tFr = T(22, 'friends'), tHt = T(22, 'hate');
  const wob = after(tt, tHa - .05, .8), wa = Math.sin(wob * Math.PI * 5) * (1 - wob) * .1 * (wob > 0 ? 1 : 0);
  const Lx = sub(L, -60, -40, wa);
  const lid = eout(after(tt, tTa - .1, .2));
  const pop = spring(after(tt, tTa - .05, 1.1));
  if (pop > 0) { const h = 230 * pop; ink(Lx, P.steel, c => { c.lineWidth = 10; c.beginPath(); for (let i = 0; i <= 40; i++) { const y = -120 - (i / 40) * h; c.lineTo(Math.sin(i * 1.2) * 30, y); } c.stroke(); }, { metal: .9, gloss: 1 });
    const Lh = sub(Lx, 0, -120 - h - 80, Math.sin(tt * 5) * .1); tin(Lh, heartP(0, 0, 130), { col: P.red, h: .8, bev: 18, gloss: 1, sh: 16 });
    tin(sub(Lh, 150, 30, .3), poly([-10, -34, 150, -34, 150, 34, -10, 34, -36, 0]), { col: P.cream, h: .6, bev: 5, gloss: .8, sh: 8 }); tinText(sub(Lh, 216, 30, .3), 'TAKE IT', '400 36px ALFA', P.red, { dh: .1 }); }
  tin(Lx, rrectP(-240, -120, 480, 300, 10), { col: '#c68a4a', h: .6, bev: 12, gloss: .6, sh: 16 });
  ink(Lx, '#9a6430', c => { c.lineWidth = 8; for (let y = -60; y < 180; y += 60) { c.beginPath(); c.moveTo(-240, y); c.lineTo(240, y); c.stroke(); } });
  tin(sub(Lx, 0, 30), rrectP(-200, -60, 400, 120, 8), { col: P.cream, h: .7, bev: 5, gloss: .7 });
  ink(sub(Lx, 0, 30), P.red, c => { c.font = '400 44px RYE'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('HANDLE', 0, -22); c.font = '400 30px ALFA'; c.fillText('WITH CARE', 0, 26); for (const s of [-1, 1]) { c.beginPath(); c.moveTo(s * 170, -40); c.lineTo(s * 150, -10); c.lineTo(s * 190, -10); c.closePath(); c.fill(); c.fillRect(s * 170 - 6, -12, 12, 40); } });
  tin(sub(Lx, -250, -130, -lid * 1.9), rrectP(0, -24, 500, 30, 6), { col: '#b07a3e', h: .65, bev: 8, gloss: .6, sh: 12 });
  // ledning med fugle
  const wy = 330; ink(L, P.black, c => { c.lineWidth = 7; c.beginPath(); c.moveTo(-520, wy - 40); c.quadraticCurveTo(0, wy + 40, 520, wy - 40); c.stroke(); });
  const bird = (x, col, mad, hop) => { const Lb = sub(L, x, wy - 4 + (x * x) / 520 / 520 * -40 + 40 * (1 - (x * x) / (520 * 520)) * 0 - hop, 0, 1 + mad * .15);
    tin(sub(Lb, 0, -70), ell(0, 0, 66, 58), { col: mad > 0 ? mixHex(col, P.red, mad) : col, h: .7, bev: 18, gloss: 1, sh: 12 });
    tin(sub(Lb, -60, -60), poly([0, -16, -50, -40, -30, 10]), { col: mad > 0 ? mixHex(col, P.redD, mad) : col, h: .65, bev: 6 });
    tin(sub(Lb, 64, -86), poly([0, -12, 34, 0, 0, 12]), { col: P.orange, h: .8, bev: 5, gloss: 1 });
    ink(Lb, P.black, c => { fillP(c, circ(36, -96, 7)); if (mad > 0) { c.lineWidth = 5; c.beginPath(); c.moveTo(22, -116); c.lineTo(48, -108); c.stroke(); } });
    ink(Lb, P.orange, c => { c.lineWidth = 5; for (const s of [-1, 1]) { c.beginPath(); c.moveTo(s * 14, -16); c.lineTo(s * 14, 2); c.stroke(); } }); return Lb; };
  for (let i = 0; i < 3; i++) { const x = 0 + i * 160, hop = Math.abs(Math.sin((tt - tFr) * 8 + i)) * 16 * (tt > tFr ? 1 : 0) * (1 - after(tt, tFr + 1.5, .4)); bird(x, [P.sky, P.pink, P.teal][i], 0, hop);
    const hk = spring(after(tt, tFr - .05 + i * .08, .9)); if (hk > 0) tin(sub(L, x + 10, wy - 210 - Math.sin(tt * 3 + i) * 8, (i - 1) * .2, hk), heartP(0, 0, 44), { col: P.red, h: .8, bev: 8, gloss: 1, sh: 8 }); }
  const mad = eout(after(tt, tHt - .1, .25)), Lm = bird(-300, P.cream, mad, 0);
  if (mad > 0) for (let i = 0; i < 4; i++) { const k = pmod(tt * 1.5 + i * .25, 1); tin(sub(Lm, (i % 2 ? 1 : -1) * (30 + k * 50), -150 - k * 120, 0, mad * (1 - k * .5)), c => { c.arc(0, 0, 24, 0, TAU); c.moveTo(40, 10); c.arc(22, 10, 18, 0, TAU); }, { col: P.white, h: .5, bev: 10, gloss: .6, alpha: 1 - k }); }
};
