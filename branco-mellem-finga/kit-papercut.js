/* kit-papercut.js – detaljerede papirklip-figurer og rekvisitter (stil: MusikFraFloor "Mellem Finga Muzik").
   Alle funktioner tegner RÅ former i lokale koordinater; pak dem ind i cut(g, id, g2 => …, {box}) for papirkant,
   skygge, fibre og stop-motion-rystelse. Farver fra P (engine.js). Lys kommer ovenfra/venstre.            */
'use strict';
const C2 = {
  skin: '#d9c6a2', skinS: '#b9a27e', skinD: '#8f7a5c', skinL: '#ece0c6',
  dark: '#3b2e27', darkS: '#241c18',               // mørk hud (fætter i profil)
  hair: '#151313', grey: '#6d6964', greyD: '#4a4743', greyL: '#9a958d',
  white: '#f2eee4', stripe: '#141212', plaid: '#3a3836', red: '#c9282b', redD: '#8e1c1d'
};
/* --- generelle hjælpere --- */
function poly(g, pts) { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); }
function capsule(g, x0, y0, x1, y1, r) { const a = Math.atan2(y1 - y0, x1 - x0), L = Math.hypot(x1 - x0, y1 - y0); g.save(); g.translate(x0, y0); g.rotate(a); rr(g, -r, -r, L + 2 * r, 2 * r, r); g.restore(); }
/* skygge-flade inde i en form: kald efter at formen er tegnet; clip til path-funktionen og læg en mørk form */
function shade(g, pathFn, shapeFn, col = 'rgba(0,0,0,.18)') { g.save(); pathFn(); g.clip(); g.fillStyle = col; shapeFn(); g.restore(); }
/* striber i et clip (vandrette) */
function hstripes(g, x, y, w, h, sh, col = C2.stripe, phase = 0) { g.fillStyle = col; for (let yy = y + phase; yy < y + h; yy += sh * 2) g.fillRect(x, yy, w, sh); }
/* ternet stof (plaid) i et clip */
function plaid(g, x, y, w, h, s = 1) {
  g.fillStyle = C2.plaid; g.fillRect(x, y, w, h);
  g.fillStyle = 'rgba(0,0,0,.35)'; for (let xx = x; xx < x + w; xx += 110 * s) g.fillRect(xx, y, 46 * s, h); for (let yy = y; yy < y + h; yy += 110 * s) g.fillRect(x, yy, w, 46 * s);
  g.fillStyle = 'rgba(240,236,226,.85)'; for (let xx = x + 70 * s; xx < x + w; xx += 110 * s) g.fillRect(xx, y, 9 * s, h); for (let yy = y + 70 * s; yy < y + h; yy += 110 * s) g.fillRect(x, yy, w, 9 * s);
  g.fillStyle = 'rgba(240,236,226,.25)'; for (let xx = x + 20 * s; xx < x + w; xx += 110 * s) g.fillRect(xx, y, 3 * s, h); for (let yy = y + 20 * s; yy < y + h; yy += 110 * s) g.fillRect(x, yy, w, 3 * s);
}

/* ================= HÆNDER =================
   hand2(g, pose, o): tegnet med håndleddet i (0,0), fingre opad (-y). Roter/skaler selv udenfor.
   pose: 'open' (håndflade mod os), 'fist' (knoer mod os), 'flat' (ovenfra på bord), 'grab' (holder om noget lodret),
         'point', 'give' (håndflade op, inviterende, set fra siden)
   o.sleeve: 'stripe' (sort/hvid stribe + rød manchet), 'skin' (bar arm), farve-streng; o.arm = ærmelængde; o.skin, o.dark */
function hand2(g, pose = 'open', o = {}) {
  const sk = o.skin || C2.skin, sd = o.skinS || C2.skinS, sdd = o.skinD || C2.skinD, nail = o.nail || C2.skinL;
  const arm = o.arm ?? 520;
  // ærme / arm (går nedad fra håndleddet)
  if (o.sleeve !== false) {
    const sw = o.armW || 150;
    if (o.sleeve === 'skin' || !o.sleeve) { g.fillStyle = sk; rr(g, -sw * .42, 20, sw * .84, arm, sw * .3); g.fill(); g.save(); rr(g, -sw * .42, 20, sw * .84, arm, sw * .3); g.clip(); g.fillStyle = 'rgba(0,0,0,.14)'; g.fillRect(sw * .1, 0, sw, arm + 40); g.restore(); }
    else { g.save(); rr(g, -sw / 2, 60, sw, arm, 18); g.clip(); g.fillStyle = o.sleeve === 'stripe' ? C2.white : o.sleeve; g.fillRect(-sw, 0, sw * 2, arm + 80); if (o.sleeve === 'stripe') hstripes(g, -sw, 120, sw * 2, arm, 34, C2.stripe); g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(sw * .18, 0, sw, arm + 80); g.restore();
      if (o.cuff !== false) { g.fillStyle = o.cuffCol || C2.red; rr(g, -sw / 2 - 4, 40, sw + 8, 62, 14); g.fill(); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(-sw / 2 - 4, 88, sw + 8, 12); } }
  }
  g.lineCap = 'round'; g.lineJoin = 'round';
  if (pose === 'fist') {
    // knytnæve forfra: håndryg + 4 rullede fingre + tommel på tværs
    g.fillStyle = sk; rr(g, -92, -150, 184, 200, 56); g.fill();
    for (let i = 0; i < 4; i++) { const fx = -70 + i * 47; g.fillStyle = sk; rr(g, fx - 24, -186 + Math.abs(i - 1.5) * 6, 48, 92, 22); g.fill(); g.fillStyle = sd; rr(g, fx - 24, -126 + Math.abs(i - 1.5) * 6, 48, 30, 12); g.fill(); g.fillStyle = 'rgba(255,255,255,.25)'; rr(g, fx - 14, -178 + Math.abs(i - 1.5) * 6, 18, 22, 9); g.fill(); }
    g.strokeStyle = sdd; g.lineWidth = 4; for (let i = 1; i < 4; i++) { const fx = -70 + i * 47 - 24; g.beginPath(); g.moveTo(fx, -180); g.lineTo(fx, -100); g.stroke(); }
    g.fillStyle = sk; g.beginPath(); g.moveTo(-104, -60); g.quadraticCurveTo(-110, -112, -40, -112); g.lineTo(30, -104); g.quadraticCurveTo(56, -96, 40, -76); g.lineTo(-60, -40); g.closePath(); g.fill();
    g.fillStyle = nail; rr(g, 8, -110, 30, 22, 8); g.fill(); g.strokeStyle = sdd; g.lineWidth = 3; g.beginPath(); g.moveTo(-100, -62); g.quadraticCurveTo(-40, -70, 40, -78); g.stroke();
    g.fillStyle = 'rgba(0,0,0,.13)'; rr(g, 20, -150, 72, 200, 40); g.fill();
    return;
  }
  if (pose === 'flat') {
    // hånd ovenfra liggende på bord, fingre fremad (-y)
    g.fillStyle = sk; rr(g, -88, -170, 176, 210, 60); g.fill();
    const L = [200, 230, 220, 180];
    for (let i = 0; i < 4; i++) { const fx = -66 + i * 44; g.save(); g.translate(fx, -150); g.rotate((i - 1.5) * .06); g.fillStyle = sk; rr(g, -19, -L[i], 38, L[i] + 30, 19); g.fill(); g.strokeStyle = sd; g.lineWidth = 3; g.beginPath(); g.moveTo(-12, -L[i] * .35); g.lineTo(12, -L[i] * .35); g.moveTo(-12, -L[i] * .68); g.lineTo(12, -L[i] * .68); g.stroke(); g.fillStyle = nail; rr(g, -12, -L[i] + 4, 24, 30, 10); g.fill(); g.restore(); }
    g.save(); g.translate(-90, -40); g.rotate(-.75); g.fillStyle = sk; rr(g, -22, -150, 44, 170, 22); g.fill(); g.fillStyle = nail; rr(g, -14, -146, 28, 32, 10); g.fill(); g.restore();
    g.strokeStyle = sd; g.lineWidth = 4; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(-60 + i * 42, -40); g.lineTo(-66 + i * 44, -140); g.stroke(); }
    g.fillStyle = 'rgba(0,0,0,.12)'; rr(g, 30, -170, 58, 210, 40); g.fill();
    return;
  }
  if (pose === 'give') {
    // åben hånd set fra siden, håndflade op (inviterende), fingre peger mod +x
    g.fillStyle = sk; g.beginPath(); g.moveTo(-60, 40); g.quadraticCurveTo(-70, -40, 0, -50); g.lineTo(210, -70); g.quadraticCurveTo(250, -66, 240, -44); g.lineTo(80, 10); g.quadraticCurveTo(40, 60, -60, 60); g.closePath(); g.fill();
    for (let i = 0; i < 4; i++) { g.save(); g.translate(150, -64 + i * 16); g.rotate(-.35 + i * .12); g.fillStyle = i % 2 ? sk : sd; rr(g, 0, -14, 140 - i * 16, 28, 14); g.fill(); g.restore(); }
    g.save(); g.translate(20, -40); g.rotate(-1.1); g.fillStyle = sk; rr(g, 0, -20, 130, 40, 20); g.fill(); g.fillStyle = nail; rr(g, 100, -14, 26, 26, 8); g.fill(); g.restore();
    g.fillStyle = 'rgba(0,0,0,.18)'; g.beginPath(); g.ellipse(60, -20, 90, 22, -.1, 0, 7); g.fill();
    return;
  }
  // 'open' / 'point' / 'grab': håndflade mod os
  g.fillStyle = sk; g.beginPath(); g.moveTo(-84, 30); g.quadraticCurveTo(-96, -90, -78, -160); g.lineTo(80, -168); g.quadraticCurveTo(96, -80, 76, 30); g.quadraticCurveTo(0, 60, -84, 30); g.fill();
  const Ls = [180, 214, 202, 160], up = pose === 'point' ? [1, 0, 0, 0] : pose === 'grab' ? [0, 0, 0, 0] : [1, 1, 1, 1];
  for (let i = 0; i < 4; i++) {
    const fx = -60 + i * 41, L = up[i] ? Ls[i] : 64, spread = pose === 'open' ? (i - 1.5) * .09 : 0;
    g.save(); g.translate(fx, -150); g.rotate(spread);
    g.fillStyle = sk; rr(g, -19, -L, 38, L + 24, 19); g.fill();
    if (up[i]) { g.strokeStyle = sd; g.lineWidth = 3; g.beginPath(); g.moveTo(-11, -L * .36); g.quadraticCurveTo(0, -L * .32, 11, -L * .36); g.moveTo(-11, -L * .7); g.quadraticCurveTo(0, -L * .66, 11, -L * .7); g.stroke(); g.fillStyle = 'rgba(255,255,255,.2)'; rr(g, -11, -L + 6, 9, L * .5, 5); g.fill(); }
    else { g.fillStyle = sd; rr(g, -19, -L * .45, 38, 22, 10); g.fill(); }
    g.restore();
  }
  // tommel
  g.save(); g.translate(-82, -30); g.rotate(pose === 'grab' ? -1.2 : -.65); g.fillStyle = sk; rr(g, -24, -150, 48, 170, 24); g.fill(); g.fillStyle = 'rgba(255,255,255,.2)'; rr(g, -14, -140, 12, 70, 6); g.fill(); g.restore();
  // håndfladelinjer + skygge
  g.strokeStyle = sd; g.lineWidth = 4; g.beginPath(); g.moveTo(-70, -60); g.quadraticCurveTo(-10, -90, 70, -110); g.moveTo(-60, -20); g.quadraticCurveTo(0, -30, 40, -80); g.moveTo(-30, 20); g.quadraticCurveTo(-40, -40, -20, -110); g.stroke();
  g.fillStyle = 'rgba(0,0,0,.12)'; g.beginPath(); g.ellipse(50, -40, 40, 90, .1, 0, 7); g.fill();
}

/* ================= DRENGEN (10 år) =================
   pottefrisure, store øjne, stribet trøje (sort/hvid), røde stropper, grå bukser, hvide sneakers. */
function kidHair(g, back = false) { // pottefrisure, hovedmidte (0,0), ansigt r≈80x100
  g.fillStyle = C2.hair;
  g.beginPath(); g.moveTo(-96, 20); g.quadraticCurveTo(-110, -128, 0, -132); g.quadraticCurveTo(110, -128, 96, 20);
  if (back) { g.quadraticCurveTo(80, 60, 0, 64); g.quadraticCurveTo(-80, 60, -96, 20); }
  else { g.lineTo(84, -6); for (let i = 0; i <= 8; i++) { const x = 84 - i * 21, y = -34 + (i % 2 ? 12 : 0) + Math.sin(i * 1.7) * 4; g.lineTo(x, y); } g.lineTo(-84, -6); }
  g.closePath(); g.fill();
  g.strokeStyle = 'rgba(255,255,255,.08)'; g.lineWidth = 4;
  if (back) { for (let i = 0; i < 14; i++) { const a = -2.9 + i * .2; g.beginPath(); g.moveTo(0, -60); g.lineTo(Math.cos(a) * 110, -60 + Math.sin(a) * 120 + 120); g.stroke(); } }
  else { for (let i = 0; i < 9; i++) { g.beginPath(); g.moveTo(-60 + i * 15, -120); g.quadraticCurveTo(-70 + i * 18, -70, -76 + i * 20, -30); g.stroke(); } g.fillStyle = 'rgba(255,255,255,.1)'; g.beginPath(); g.ellipse(-20, -100, 50, 14, -.2, 0, 7); g.fill(); }
}
/* drengens ansigt forfra (hovedmidte 0,0). o: blink, look [dx,dy], mouth 'closed'|'o'|'smile', brow */
function kidFace(g, o = {}) {
  g.fillStyle = C2.skinS; g.beginPath(); g.ellipse(-86, 4, 16, 24, 0, 0, 7); g.ellipse(86, 4, 16, 24, 0, 0, 7); g.fill();
  g.fillStyle = C2.skin; g.beginPath(); g.moveTo(-82, -40); g.quadraticCurveTo(-86, 70, -30, 100); g.quadraticCurveTo(0, 112, 30, 100); g.quadraticCurveTo(86, 70, 82, -40); g.quadraticCurveTo(0, -80, -82, -40); g.fill();
  shade(g, () => { g.beginPath(); g.ellipse(0, 10, 86, 104, 0, 0, 7); }, () => { g.beginPath(); g.ellipse(70, 20, 50, 110, 0, 0, 7); g.fill(); }, 'rgba(120,90,60,.16)');
  const bl = o.blink || 0, [lx, ly] = o.look || [0, 0];
  [-34, 34].forEach(ex => {
    if (bl > .6) { g.strokeStyle = C2.hair; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath(); g.arc(ex, 4, 18, .3, 2.84); g.stroke(); return; }
    g.fillStyle = '#fbf8ef'; g.beginPath(); g.ellipse(ex, 4, 23, 25, 0, 0, 7); g.fill();
    g.fillStyle = C2.hair; g.beginPath(); g.ellipse(ex + lx * 6, 6 + ly * 6, 15, 17, 0, 0, 7); g.fill();
    g.fillStyle = '#fff'; g.beginPath(); g.arc(ex + lx * 6 - 6, -1 + ly * 6, 5.5, 0, 7); g.fill(); g.beginPath(); g.arc(ex + lx * 6 + 5, 12 + ly * 6, 2.5, 0, 7); g.fill();
    g.strokeStyle = C2.hair; g.lineWidth = 3.5; g.beginPath(); g.ellipse(ex, 4, 23, 25, 0, 3.4, 6.0); g.stroke();
  });
  g.strokeStyle = C2.skinD; g.lineWidth = 3; g.beginPath(); g.moveTo(-6, 44); g.quadraticCurveTo(0, 50, 8, 44); g.stroke();
  if (o.mouth === 'o') { g.fillStyle = '#5a2c25'; g.beginPath(); g.ellipse(0, 72, 8, 10, 0, 0, 7); g.fill(); }
  else if (o.mouth === 'smile') { g.strokeStyle = '#8a4a3a'; g.lineWidth = 4; g.beginPath(); g.arc(0, 60, 16, .4, 2.74); g.stroke(); }
  else { g.fillStyle = '#9c5b48'; g.beginPath(); g.moveTo(-14, 70); g.quadraticCurveTo(0, 64, 14, 70); g.quadraticCurveTo(0, 78, -14, 70); g.fill(); }
  kidHair(g);
}
/* hel dreng forfra. (0,0) = mellem fødderne; højde ≈ 1000. o: arms 'down'|'shrug'|'out', walk (fase), + kidFace-opts */
function kid2(g, o = {}) {
  const ph = o.walk != null ? Math.sin(o.walk * 6.283) : 0;
  // sko
  [-1, 1].forEach(k => { const lift = o.walk != null ? Math.max(0, ph * k) * 18 : 0; g.fillStyle = C2.white; rr(g, k * 52 - 44, -40 - lift, 88, 42, 18); g.fill(); g.fillStyle = C2.greyL; g.fillRect(k * 52 - 44, -10 - lift, 88, 12); g.fillStyle = C2.red; g.fillRect(k * 52 - 30, -36 - lift, 18, 6); });
  // bukser
  [-1, 1].forEach(k => { const lift = o.walk != null ? Math.max(0, ph * k) * 18 : 0; g.fillStyle = C2.grey; rr(g, k * 52 - 38, -480, 76, 450 - lift, 10); g.fill(); g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(k > 0 ? k * 52 + 10 : k * 52 - 38, -470, 28, 430 - lift); g.fillStyle = 'rgba(255,255,255,.07)'; g.fillRect(k * 52 - 34, -300, 8, 240); });
  g.fillStyle = C2.greyD; g.fillRect(-92, -490, 184, 40);
  // arme
  const A = o.arms || 'down';
  const arm = (k) => { g.save(); g.translate(k * 104, -770);
    const rot = A === 'shrug' ? k * .55 : A === 'out' ? k * .9 : k * .1 + (o.walk != null ? -ph * k * .12 : 0);
    g.rotate(rot); g.save(); rr(g, -30, 0, 60, 290, 26); g.clip(); g.fillStyle = C2.white; g.fillRect(-40, 0, 80, 300); hstripes(g, -40, 6, 80, 300, 22); g.fillStyle = 'rgba(0,0,0,.16)'; g.fillRect(k > 0 ? 6 : -30, 0, 24, 300); g.restore();
    g.translate(0, 300);
    if (A === 'shrug') { g.rotate(-k * 1.3); g.fillStyle = C2.skin; g.beginPath(); g.ellipse(0, 20, 30, 40, 0, 0, 7); g.fill(); for (let i = 0; i < 4; i++) { g.fillStyle = C2.skin; rr(g, -26 + i * 14, 40, 13, 50 - Math.abs(i - 1.5) * 8, 6); g.fill(); } }
    else { g.fillStyle = C2.skin; g.beginPath(); g.ellipse(0, 26, 27, 38, 0, 0, 7); g.fill(); g.fillStyle = C2.skinS; g.beginPath(); g.ellipse(8, 34, 14, 26, 0, 0, 7); g.fill(); }
    g.restore(); };
  arm(-1); arm(1);
  // trøje
  g.save(); g.beginPath(); g.moveTo(-108, -760); g.quadraticCurveTo(-112, -800, -60, -810); g.lineTo(60, -810); g.quadraticCurveTo(112, -800, 108, -760); g.lineTo(100, -470); g.lineTo(-100, -470); g.closePath(); g.clip();
  g.fillStyle = C2.white; g.fillRect(-120, -820, 240, 360); hstripes(g, -120, -800, 240, 360, 26);
  g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(40, -820, 80, 360); g.restore();
  // røde stropper (rygsæk)
  g.fillStyle = C2.red; rr(g, -76, -812, 26, 220, 6); g.fill(); rr(g, 50, -812, 26, 220, 6); g.fill(); g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(-58, -812, 8, 220); g.fillRect(68, -812, 8, 220);
  // hals + hoved
  g.fillStyle = C2.skinS; g.fillRect(-30, -840, 60, 50);
  g.save(); g.translate(0, -950); g.scale(1.18, 1.18); kidFace(g, o); g.restore();
}
/* dreng bagfra (buste), (0,0) = nakken. o.bag = stor rød rygsæk */
function kidBack2(g, o = {}) {
  g.save(); g.beginPath(); g.moveTo(-250, 600); g.lineTo(-240, 110); g.quadraticCurveTo(-230, 40, -120, 24); g.lineTo(120, 24); g.quadraticCurveTo(230, 40, 240, 110); g.lineTo(250, 600); g.closePath(); g.clip();
  g.fillStyle = C2.white; g.fillRect(-260, 0, 520, 600); hstripes(g, -260, 50, 520, 600, 30); g.fillStyle = 'rgba(0,0,0,.15)'; g.fillRect(120, 0, 140, 600); g.restore();
  if (o.bag) { g.fillStyle = C2.redD; rr(g, -200, 110, 400, 520, 50); g.fill(); g.fillStyle = C2.red; rr(g, -192, 100, 384, 500, 46); g.fill(); g.fillStyle = 'rgba(0,0,0,.16)'; rr(g, -150, 300, 300, 260, 30); g.fill();
    g.fillStyle = C2.white; g.fillRect(-160, 230, 320, 30); g.fillStyle = C2.red; for (let i = 0; i < 16; i++) g.fillRect(-156 + i * 20, 236, 8, 18);
    [-1, 1].forEach(k => { g.fillStyle = C2.greyL; g.fillRect(k * 90 - 22, 330, 44, 54); g.fillStyle = C2.grey; g.fillRect(k * 90 - 14, 338, 28, 38); }); }
  else { g.fillStyle = C2.red; [-1, 1].forEach(k => { rr(g, k * 120 - 18, 20, 36, 600, 8); g.fill(); }); }
  g.fillStyle = C2.skinS; g.fillRect(-46, -50, 92, 80);
  g.fillStyle = C2.skinS; g.beginPath(); g.ellipse(-96, -110, 18, 28, 0, 0, 7); g.ellipse(96, -110, 18, 28, 0, 0, 7); g.fill();
  g.fillStyle = C2.skin; g.beginPath(); g.ellipse(0, -110, 92, 108, 0, 0, 7); g.fill();
  g.save(); g.translate(0, -150); g.scale(1.02, 1.02); kidHair(g, true); g.restore();
}
/* drengen i profil (vender mod højre ved dir=1), hovedmidte (0,0) */
function kidProfile2(g, o = {}) {
  g.fillStyle = C2.skinS; g.fillRect(-40, 80, 80, 90);
  g.fillStyle = C2.skin; g.beginPath(); g.moveTo(-90, -10); g.quadraticCurveTo(-96, -110, 0, -110); g.quadraticCurveTo(90, -110, 96, -20); g.lineTo(112, 20); g.quadraticCurveTo(116, 34, 98, 36); g.lineTo(96, 60); g.quadraticCurveTo(100, 78, 84, 84); g.quadraticCurveTo(40, 112, -10, 104); g.quadraticCurveTo(-80, 90, -90, -10); g.fill();
  g.fillStyle = C2.skinS; g.beginPath(); g.ellipse(-20, 6, 20, 28, 0, 0, 7); g.fill(); g.strokeStyle = C2.skinD; g.lineWidth = 3; g.beginPath(); g.arc(-20, 6, 11, -1.2, 1.6); g.stroke();
  if (o.blink) { g.strokeStyle = C2.hair; g.lineWidth = 4; g.beginPath(); g.moveTo(40, -2); g.lineTo(64, 0); g.stroke(); }
  else { g.fillStyle = '#fbf8ef'; g.beginPath(); g.ellipse(54, -2, 13, 16, 0, 0, 7); g.fill(); g.fillStyle = C2.hair; g.beginPath(); g.ellipse(60, 0, 8, 11, 0, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(57, -4, 3, 0, 7); g.fill(); }
  g.strokeStyle = C2.skinD; g.lineWidth = 3; g.beginPath(); g.moveTo(80, 70); g.lineTo(96, 68); g.stroke();
  g.fillStyle = C2.hair; g.beginPath(); g.moveTo(-100, 30); g.quadraticCurveTo(-120, -130, 10, -134); g.quadraticCurveTo(100, -132, 104, -40); g.lineTo(60, -30); g.quadraticCurveTo(20, -36, -10, -24); g.lineTo(-30, 30); g.closePath(); g.fill();
  if (o.cap) { g.fillStyle = o.capCol || '#cfc9bd'; g.beginPath(); g.moveTo(-104, -20); g.quadraticCurveTo(-110, -150, 10, -150); g.quadraticCurveTo(110, -146, 108, -40); g.closePath(); g.fill(); g.beginPath(); g.moveTo(96, -50); g.quadraticCurveTo(180, -56, 200, -36); g.lineTo(96, -30); g.closePath(); g.fill(); g.fillStyle = 'rgba(0,0,0,.15)'; g.fillRect(-106, -34, 214, 10); }
  // trøje/skulder
  if (o.body !== false) { g.save(); g.beginPath(); g.moveTo(-200, 600); g.quadraticCurveTo(-200, 170, -40, 150); g.lineTo(60, 150); g.quadraticCurveTo(200, 180, 210, 600); g.closePath(); g.clip(); g.fillStyle = o.top || C2.white; g.fillRect(-220, 140, 440, 480); if (!o.top) hstripes(g, -220, 160, 440, 480, 28); g.fillStyle = 'rgba(0,0,0,.15)'; g.fillRect(-220, 140, 120, 480); if (o.strap !== false) { g.fillStyle = C2.red; g.fillRect(-60, 140, 40, 480); } g.restore(); }
}
/* løbende dreng fra siden (vender mod højre). (0,0)=fødder, højde≈1000. ph = løbefase 0..1 */
function runner2(g, ph, o = {}) {
  const a = Math.sin(ph * 6.283);
  const leg = (s) => { g.save(); g.translate(0, -470); g.rotate(s * .75); g.fillStyle = o.pants || C2.grey; rr(g, -34, 0, 68, 250, 26); g.fill(); g.translate(0, 236); g.rotate(Math.max(0, -s) * 1.4 + .15); rr(g, -30, 0, 60, 230, 24); g.fill(); g.fillStyle = 'rgba(0,0,0,.15)'; g.fillRect(4, 0, 26, 220); g.fillStyle = C2.white; rr(g, -36, 214, 110, 40, 16); g.fill(); g.fillStyle = C2.greyL; g.fillRect(-36, 244, 110, 10); g.restore(); };
  const arm = (s, front) => { g.save(); g.translate(0, -780); g.rotate(-s * .9); g.save(); rr(g, -28, 0, 56, 180, 24); g.clip(); g.fillStyle = C2.white; g.fillRect(-30, 0, 60, 200); hstripes(g, -30, 10, 60, 200, 22); g.restore(); g.translate(0, 170); g.rotate(-1.3); g.save(); rr(g, -26, 0, 52, 160, 22); g.clip(); g.fillStyle = C2.white; g.fillRect(-30, 0, 60, 170); hstripes(g, -30, 4, 60, 170, 22); g.restore(); g.fillStyle = C2.skin; g.beginPath(); g.arc(0, 172, 26, 0, 7); g.fill(); g.restore(); };
  leg(-a); arm(a, false);
  g.save(); g.translate(0, -470); g.rotate(.22); g.beginPath(); rr(g, -84, -330, 168, 350, 50); g.save(); g.clip(); g.fillStyle = o.top || C2.white; g.fillRect(-90, -340, 180, 370); if (!o.top) hstripes(g, -90, -330, 180, 370, 26); g.fillStyle = 'rgba(0,0,0,.14)'; g.fillRect(30, -340, 60, 370); g.restore(); g.restore();
  leg(a); arm(-a, true);
  g.save(); g.translate(70, -900 + Math.abs(Math.cos(ph * 6.283)) * -12); g.scale(.95, .95); kidProfile2(g, { body: false, cap: o.cap, capCol: o.capCol }); g.restore();
}

/* ================= KUNSTNEREN =================
   forfra (halvtotal), (0,0) = brystmidte. Baglæns kasket (creme/grå), sorte solbriller, mikrofon, ternet overskjorte,
   sort T-shirt med hvidt græsk mønster, rødt hjerte-badge med nøglehul. o: mouth(0..1), heart(0..1 glød), noMic */
function artist2(g, o = {}) {
  // ternet overskjorte (to halvdele + ærmer)
  g.save(); g.beginPath(); g.moveTo(-330, 1100); g.lineTo(-320, 40); g.quadraticCurveTo(-290, -70, -150, -96); g.lineTo(150, -96); g.quadraticCurveTo(290, -70, 320, 40); g.lineTo(330, 1100); g.closePath(); g.clip();
  plaid(g, -340, -110, 680, 1220, 1); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(140, -110, 200, 1220); g.restore();
  // ærme-sømme
  g.strokeStyle = 'rgba(0,0,0,.5)'; g.lineWidth = 6; g.beginPath(); g.moveTo(-250, 40); g.lineTo(-262, 1100); g.moveTo(250, 40); g.lineTo(262, 1100); g.stroke();
  // T-shirt
  g.fillStyle = '#121111'; g.beginPath(); g.moveTo(-140, 1100); g.lineTo(-130, -60); g.quadraticCurveTo(0, -20, 130, -60); g.lineTo(140, 1100); g.closePath(); g.fill();
  g.fillStyle = C2.white; // græsk mønster-bånd
  for (let i = 0; i < 6; i++) { const x = -120 + i * 42, y = 200; g.fillRect(x, y, 34, 8); g.fillRect(x, y, 8, 34); g.fillRect(x, y + 26, 22, 8); g.fillRect(x + 14, y + 14, 8, 20); g.fillRect(x + 26, y, 8, 26); }
  g.fillRect(-120, 180, 250, 6); g.fillRect(-120, 250, 250, 6);
  for (let r = 0; r < 4; r++) for (let i = 0; i < 6; i++) { const x = -116 + i * 42, y = 420 + r * 70; g.fillRect(x, y, 8, 44); g.fillRect(x, y + 36, 26, 8); }
  // revers-kanter
  g.strokeStyle = C2.white; g.lineWidth = 5; g.beginPath(); g.moveTo(-132, -60); g.lineTo(-142, 1100); g.moveTo(132, -60); g.lineTo(142, 1100); g.stroke();
  // hjerte-badge
  { const hx = 190, hy = 170, k = 1 + (o.heart || 0) * .12; g.save(); g.translate(hx, hy); g.scale(k, k);
    if (o.heart > 0) { g.save(); g.globalCompositeOperation = 'screen'; g.fillStyle = rg(g, 0, 0, 0, 170, [[0, `rgba(224,74,59,${.75 * o.heart})`], [1, 'rgba(224,74,59,0)']]); g.fillRect(-170, -170, 340, 340); g.restore(); }
    heartPath(g, 0, 0, 74); g.fillStyle = C2.red; g.fill(); g.fillStyle = 'rgba(0,0,0,.18)'; g.beginPath(); g.ellipse(26, 20, 40, 50, 0, 0, 7); g.fill();
    g.fillStyle = '#e4dccb'; rr(g, -22, -36, 44, 70, 14); g.fill(); g.fillStyle = C2.hair; g.beginPath(); g.arc(0, -12, 8, 0, 7); g.fill(); g.fillRect(-4, -8, 8, 26);
    g.fillStyle = C2.hair; [-1, 1].forEach(s => { rr(g, s * 70 - 16, -14, 32, 12, 5); g.fill(); }); g.restore(); }
  // hals + hoved
  g.fillStyle = C2.skinS; g.fillRect(-62, -190, 124, 120);
  g.fillStyle = C2.skin; g.beginPath(); g.moveTo(-104, -300); g.quadraticCurveTo(-112, -170, -40, -130); g.quadraticCurveTo(0, -112, 40, -130); g.quadraticCurveTo(112, -170, 104, -300); g.quadraticCurveTo(0, -420, -104, -300); g.fill();
  shade(g, () => { g.beginPath(); g.ellipse(0, -250, 112, 150, 0, 0, 7); }, () => { g.beginPath(); g.moveTo(10, -400); g.lineTo(130, -400); g.lineTo(130, -100); g.lineTo(20, -110); g.quadraticCurveTo(40, -250, 10, -400); g.fill(); }, 'rgba(90,65,45,.32)');
  g.fillStyle = C2.skinS; g.beginPath(); g.ellipse(-110, -260, 18, 32, 0, 0, 7); g.ellipse(110, -260, 18, 32, 0, 0, 7); g.fill();
  // mund (synger)
  const m = o.mouth || 0; g.fillStyle = '#3c1d18'; g.beginPath(); g.ellipse(0, -168, 26, 6 + m * 22, 0, 0, 7); g.fill(); if (m > .3) { g.fillStyle = '#efe9dc'; g.fillRect(-20, -174 - m * 16, 40, 8); }
  g.strokeStyle = C2.skinD; g.lineWidth = 4; g.beginPath(); g.moveTo(4, -250); g.quadraticCurveTo(18, -214, -6, -208); g.stroke();
  // solbriller (wraparound)
  g.fillStyle = C2.hair; g.beginPath(); g.moveTo(-120, -292); g.lineTo(120, -292); g.lineTo(114, -244); g.quadraticCurveTo(60, -232, 14, -250); g.lineTo(0, -262); g.lineTo(-14, -250); g.quadraticCurveTo(-60, -232, -114, -244); g.closePath(); g.fill();
  g.strokeStyle = C2.white; g.lineWidth = 7; g.beginPath(); g.moveTo(-90, -248); g.lineTo(-66, -286); g.moveTo(-60, -248); g.lineTo(-48, -270); g.moveTo(40, -248); g.lineTo(64, -286); g.moveTo(70, -248); g.lineTo(82, -270); g.stroke();
  // baglæns kasket
  g.fillStyle = '#ddd6c8'; g.beginPath(); g.moveTo(-118, -296); g.quadraticCurveTo(-128, -440, 0, -446); g.quadraticCurveTo(128, -440, 118, -296); g.quadraticCurveTo(0, -320, -118, -296); g.fill();
  g.fillStyle = C2.greyL; g.beginPath(); g.moveTo(-118, -296); g.quadraticCurveTo(-128, -440, -30, -444); g.quadraticCurveTo(-70, -380, -70, -300); g.closePath(); g.fill();
  g.fillStyle = '#efeadf'; rr(g, -40, -350, 80, 40, 12); g.fill(); g.fillStyle = C2.hair; rr(g, -26, -342, 52, 18, 8); g.fill();
  g.fillStyle = C2.greyD; g.beginPath(); g.arc(0, -444, 10, 0, 7); g.fill();
  g.fillStyle = '#ccc4b4'; g.beginPath(); g.moveTo(110, -330); g.quadraticCurveTo(220, -330, 250, -300); g.lineTo(118, -296); g.closePath(); g.fill();
  // mikrofon i hånd
  if (!o.noMic) { g.save(); g.translate(-10, -100); g.fillStyle = '#1a1919'; rr(g, -24, -40, 48, 300, 18); g.fill(); g.fillStyle = '#2a2928'; g.beginPath(); g.ellipse(0, -60, 50, 46, 0, 0, 7); g.fill(); g.strokeStyle = '#6a6762'; g.lineWidth = 3; for (let i = -40; i <= 40; i += 11) { g.beginPath(); g.moveTo(i, -100); g.lineTo(i, -20); g.stroke(); g.beginPath(); g.moveTo(-48, -60 + i); g.lineTo(48, -60 + i); g.stroke(); }
    g.translate(0, 120); g.scale(.62, .62); g.rotate(.05); hand2(g, 'fist', { sleeve: false }); g.restore();
    g.save(); g.translate(-10, 60); g.fillStyle = C2.plaid; g.beginPath(); g.moveTo(-120, 0); g.quadraticCurveTo(-200, 300, -260, 900); g.lineTo(-120, 900); g.quadraticCurveTo(-60, 300, 30, 40); g.closePath(); g.save(); g.clip(); plaid(g, -300, -20, 400, 960, 1); g.restore(); g.restore(); }
}
/* kunstneren i stor profil (vender mod venstre), hovedmidte (0,0). o.capOpen (0..1) = kasketten åbner som et låg */
function artistProfile2(g, o = {}) {
  // skulder (ternet)
  g.save(); g.beginPath(); g.moveTo(-160, 900); g.quadraticCurveTo(-120, 330, 60, 300); g.quadraticCurveTo(380, 320, 420, 900); g.closePath(); g.clip(); plaid(g, -200, 280, 660, 640, 1.1); g.restore();
  g.fillStyle = C2.skinS; g.fillRect(-60, 150, 170, 200);
  // hoved: baghoved til højre, ansigt mod venstre
  g.fillStyle = C2.skin; g.beginPath(); g.moveTo(240, -40); g.quadraticCurveTo(250, 170, 120, 230); g.lineTo(-40, 250); g.quadraticCurveTo(-150, 240, -170, 170); g.lineTo(-176, 130); g.lineTo(-196, 110); g.lineTo(-180, 92); g.lineTo(-196, 70); g.quadraticCurveTo(-206, 50, -190, 34); g.lineTo(-220, -20); g.quadraticCurveTo(-226, -40, -200, -50); g.lineTo(-196, -120); g.quadraticCurveTo(-180, -220, 10, -230); g.quadraticCurveTo(230, -220, 240, -40); g.fill();
  // mørk skygge foran i ansigtet (som referencen)
  shade(g, () => { g.beginPath(); g.moveTo(240, -40); g.quadraticCurveTo(250, 170, 120, 230); g.lineTo(-40, 250); g.quadraticCurveTo(-150, 240, -170, 170); g.lineTo(-176, 130); g.lineTo(-196, 110); g.lineTo(-180, 92); g.lineTo(-196, 70); g.quadraticCurveTo(-206, 50, -190, 34); g.lineTo(-220, -20); g.quadraticCurveTo(-226, -40, -200, -50); g.lineTo(-196, -120); g.quadraticCurveTo(-180, -220, 10, -230); g.quadraticCurveTo(230, -220, 240, -40); },
    () => { g.beginPath(); g.moveTo(-240, -60); g.lineTo(-110, -60); g.quadraticCurveTo(-80, 80, -120, 260); g.lineTo(-240, 260); g.fill(); }, '#3a2a22');
  g.fillStyle = C2.skinS; g.beginPath(); g.ellipse(80, 20, 34, 52, 0, 0, 7); g.fill(); g.strokeStyle = C2.skinD; g.lineWidth = 5; g.beginPath(); g.arc(80, 20, 20, -1.4, 1.5); g.stroke();
  // solbriller
  g.fillStyle = C2.hair; g.beginPath(); g.moveTo(-230, -60); g.lineTo(-90, -70); g.lineTo(-96, 0); g.quadraticCurveTo(-160, 10, -224, -4); g.closePath(); g.fill(); g.fillRect(-100, -66, 210, 18);
  g.strokeStyle = C2.white; g.lineWidth = 9; g.beginPath(); g.moveTo(-200, -10); g.lineTo(-176, -56); g.moveTo(-168, -10); g.lineTo(-150, -44); g.stroke();
  // kasket (baglæns: skygge peger bagud = mod højre)
  const op = o.capOpen || 0;
  g.save(); g.translate(230, -110); g.rotate(-op * .9); g.translate(-230, 110);
  g.fillStyle = '#ddd6c8'; g.beginPath(); g.moveTo(-210, -80); g.quadraticCurveTo(-200, -300, 20, -310); g.quadraticCurveTo(230, -300, 240, -100); g.quadraticCurveTo(0, -60, -210, -80); g.fill();
  g.fillStyle = C2.greyL; g.beginPath(); g.moveTo(-60, -300); g.quadraticCurveTo(80, -320, 200, -220); g.quadraticCurveTo(80, -260, -40, -250); g.closePath(); g.fill();
  g.fillStyle = C2.greyD; g.beginPath(); g.arc(30, -312, 12, 0, 7); g.fill(); g.beginPath(); g.arc(100, -180, 9, 0, 7); g.fill();
  g.fillStyle = '#ccc4b4'; g.beginPath(); g.moveTo(200, -110); g.quadraticCurveTo(340, -120, 380, -40); g.quadraticCurveTo(300, -60, 220, -70); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = 5; g.beginPath(); g.moveTo(-210, -80); g.quadraticCurveTo(0, -60, 240, -100); g.stroke();
  g.restore();
}

/* ================= FÆTTEREN =================
   forfra bag disken: sort kasket lavt over øjnene, sort tanktop, perlekæde, muskuløse arme. (0,0)=brystmidte.
   o.look (0..1) = løfter hovedet så øjnene ses, o.mouth, o.noArms */
function cousin2(g, o = {}) {
  const sk = C2.skin;
  // skuldre/arme (skin)
  g.fillStyle = sk; g.beginPath(); g.moveTo(-300, 700); g.lineTo(-290, 40); g.quadraticCurveTo(-270, -70, -150, -90); g.lineTo(150, -90); g.quadraticCurveTo(270, -70, 290, 40); g.lineTo(300, 700); g.closePath(); g.fill();
  shade(g, () => { g.beginPath(); g.rect(-300, -100, 600, 820); }, () => { g.beginPath(); g.ellipse(-250, 160, 60, 160, .1, 0, 7); g.ellipse(250, 160, 60, 160, -.1, 0, 7); g.fill(); g.fillRect(120, -100, 200, 820); }, 'rgba(110,80,55,.25)');
  // tanktop
  g.fillStyle = '#121111'; g.beginPath(); g.moveTo(-200, 720); g.lineTo(-190, 60); g.quadraticCurveTo(-170, -80, -120, -90); g.quadraticCurveTo(-60, 40, 0, 50); g.quadraticCurveTo(60, 40, 120, -90); g.quadraticCurveTo(170, -80, 190, 60); g.lineTo(200, 720); g.closePath(); g.fill();
  g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(-180, 200, 120, 500);
  // perlekæde
  g.fillStyle = '#efe9dc'; for (let i = 0; i <= 18; i++) { const a = i / 18, x = lerp(-110, 110, a), y = -60 + Math.sin(a * Math.PI) * 120; g.beginPath(); g.arc(x, y, 9, 0, 7); g.fill(); }
  // hals + hoved
  g.fillStyle = C2.skinS; g.fillRect(-60, -200, 120, 130);
  g.fillStyle = sk; g.beginPath(); g.ellipse(0, -270, 104, 132, 0, 0, 7); g.fill();
  const lk = o.look || 0;
  // skygge fra kasketten over øjnene
  g.save(); g.beginPath(); g.ellipse(0, -270, 104, 132, 0, 0, 7); g.clip(); g.fillStyle = 'rgba(40,28,22,.75)'; g.fillRect(-120, -420, 240, 140 - lk * 50); g.fillStyle = 'rgba(90,65,45,.3)'; g.fillRect(20, -420, 100, 300); g.restore();
  if (lk > .3) { [-38, 38].forEach(k => { g.fillStyle = '#efe9dc'; g.beginPath(); g.ellipse(k, -270, 16, 9, 0, 0, 7); g.fill(); g.fillStyle = C2.hair; g.beginPath(); g.arc(k, -269, 7, 0, 7); g.fill(); }); }
  g.strokeStyle = C2.skinD; g.lineWidth = 4; g.beginPath(); g.moveTo(4, -250); g.quadraticCurveTo(16, -214, -6, -208); g.stroke();
  const m = o.mouth || 0; g.fillStyle = '#4a221c'; g.beginPath(); g.ellipse(0, -176, 24, 5 + m * 14, 0, 0, 7); g.fill();
  // kasket (forlæns, lav)
  g.fillStyle = '#151414'; g.beginPath(); g.moveTo(-112, -300 + lk * 20); g.quadraticCurveTo(-118, -430, 0, -436); g.quadraticCurveTo(118, -430, 112, -300 + lk * 20); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(255,255,255,.12)'; g.lineWidth = 4; for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(0, -434); g.quadraticCurveTo(i * 40, -380, i * 56, -300); g.stroke(); }
  g.fillStyle = '#0c0b0b'; g.beginPath(); g.moveTo(-112, -300 + lk * 20); g.quadraticCurveTo(0, -330 + lk * 20, 112, -300 + lk * 20); g.quadraticCurveTo(120, -262 + lk * 20, 0, -250 + lk * 26); g.quadraticCurveTo(-120, -262 + lk * 20, -112, -300 + lk * 20); g.fill();
}
/* fætteren i profil (vender mod højre): mørk hud, røde læber, sort kasket, perlekæde. hovedmidte (0,0) */
function cousinProfile2(g, o = {}) {
  g.fillStyle = '#141212'; g.beginPath(); g.moveTo(-300, 700); g.quadraticCurveTo(-280, 230, -60, 200); g.lineTo(80, 210); g.quadraticCurveTo(260, 260, 300, 700); g.fill();
  g.fillStyle = C2.darkS; g.fillRect(-60, 100, 140, 140);
  g.fillStyle = C2.dark; g.beginPath(); g.moveTo(-120, 0); g.quadraticCurveTo(-120, -190, 30, -190); g.quadraticCurveTo(150, -190, 150, -40); g.lineTo(178, 10); g.quadraticCurveTo(184, 24, 160, 30); g.lineTo(156, 64); g.lineTo(168, 82); g.lineTo(154, 94); g.lineTo(160, 106); g.quadraticCurveTo(150, 150, 90, 160); g.quadraticCurveTo(-60, 170, -110, 80); g.closePath(); g.fill();
  const m = o.mouth || 0; g.fillStyle = '#b8302b'; g.beginPath(); g.moveTo(150, 80); g.quadraticCurveTo(172, 84 + m * 10, 158, 100 + m * 14); g.quadraticCurveTo(146, 92, 150, 80); g.fill();
  g.fillStyle = C2.darkS; g.beginPath(); g.ellipse(-20, 0, 26, 36, 0, 0, 7); g.fill();
  g.fillStyle = '#efe9dc'; for (let i = 0; i < 12; i++) { const a = i / 11; g.beginPath(); g.arc(lerp(-70, 120, a), 250 + Math.sin(a * 3.14) * 60, 8, 0, 7); g.fill(); }
  g.fillStyle = '#151414'; g.beginPath(); g.moveTo(-128, -40); g.quadraticCurveTo(-130, -230, 30, -232); g.quadraticCurveTo(160, -228, 156, -60); g.closePath(); g.fill(); g.beginPath(); g.moveTo(140, -70); g.quadraticCurveTo(250, -80, 290, -50); g.lineTo(140, -44); g.closePath(); g.fill();
}
/* fætteren bagfra/skrå (forgrund, mørk): kasket med skygge mod højre, skulder. (0,0)=hovedmidte */
function cousinBack2(g) {
  g.fillStyle = '#1b1a19'; g.beginPath(); g.moveTo(-300, 900); g.quadraticCurveTo(-320, 260, -120, 200); g.lineTo(120, 200); g.quadraticCurveTo(300, 260, 320, 900); g.fill();
  g.fillStyle = '#3c3936'; g.fillRect(-70, 100, 140, 130);
  g.fillStyle = '#4a4643'; g.beginPath(); g.ellipse(0, 0, 120, 140, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(0,0,0,.2)'; g.beginPath(); g.ellipse(-50, 10, 60, 120, 0, 0, 7); g.fill();
  g.fillStyle = '#121111'; g.beginPath(); g.moveTo(-126, -10); g.quadraticCurveTo(-130, -170, 0, -176); g.quadraticCurveTo(130, -170, 126, -10); g.closePath(); g.fill(); g.beginPath(); g.moveTo(100, -40); g.quadraticCurveTo(230, -50, 270, -14); g.lineTo(100, -4); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(255,255,255,.1)'; g.lineWidth = 4; for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(0, -174); g.quadraticCurveTo(i * 40, -100, i * 60, -12); g.stroke(); }
}

/* ================= REKVISITTER ================= */
/* pistol fra siden, mundingen mod højre. (0,0) = midten, længde ≈ 760 */
function pistol(g) {
  // greb (hælder bagud)
  g.fillStyle = '#1d1c1b'; g.beginPath(); g.moveTo(-345, -50); g.lineTo(-175, -50); g.quadraticCurveTo(-180, 60, -215, 300); g.quadraticCurveTo(-222, 336, -262, 338); g.lineTo(-372, 336); g.quadraticCurveTo(-410, 330, -404, 290); g.lineTo(-372, 30); g.quadraticCurveTo(-370, -40, -345, -50); g.fill();
  g.fillStyle = 'rgba(255,255,255,.08)'; for (let i = 0; i < 300; i++) { const v = hash(i + 50), y = 20 + v * 290, x0 = lerp(-360, -395, v), x1 = lerp(-195, -225, v); g.fillRect(lerp(x0 + 18, x1 - 18, hash(i)), y, 3, 3); }
  g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(-380, 300, 150, 12);
  // ramme + aftrækkerbøjle
  g.fillStyle = '#1d1c1b'; g.beginPath(); g.moveTo(-340, -60); g.lineTo(330, -60); g.lineTo(330, 10); g.lineTo(-160, 10); g.closePath(); g.fill();
  g.strokeStyle = '#1d1c1b'; g.lineWidth = 26; g.beginPath(); g.moveTo(-150, 10); g.quadraticCurveTo(-140, 140, -20, 130); g.quadraticCurveTo(40, 120, 40, 10); g.stroke();
  g.fillStyle = '#2e2c2a'; g.beginPath(); g.moveTo(-70, 10); g.quadraticCurveTo(-60, 70, -40, 90); g.lineTo(-30, 86); g.quadraticCurveTo(-46, 50, -50, 10); g.fill();
  g.fillStyle = '#1d1c1b'; for (let i = 0; i < 3; i++) g.fillRect(150 + i * 50, 10, 30, 22);
  // slæde
  g.fillStyle = '#3f3d3a'; g.beginPath(); g.moveTo(-370, -70); g.lineTo(-360, -150); g.lineTo(370, -150); g.quadraticCurveTo(384, -150, 384, -130); g.lineTo(380, -64); g.closePath(); g.fill();
  g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(-350, -146, 720, 12);
  g.strokeStyle = 'rgba(0,0,0,.6)'; g.lineWidth = 6; for (let i = 0; i < 9; i++) { g.beginPath(); g.moveTo(-340 + i * 14, -140); g.lineTo(-344 + i * 14, -78); g.stroke(); }
  g.fillStyle = '#1a1918'; rr(g, -40, -136, 150, 40, 6); g.fill();
  g.fillStyle = '#2a2826'; g.fillRect(360, -170, 18, 22); g.fillRect(-340, -170, 30, 22);
  // slid/ridser
  g.fillStyle = 'rgba(220,214,200,.35)'; for (let i = 0; i < 40; i++) g.fillRect(-300 + hash(i * 3) * 640, -140 + hash(i * 7) * 70, 2 + hash(i) * 8, 2);
  g.fillStyle = '#6b6863'; g.font = '700 22px Osw'; g.fillText('9×19', 120, -94);
}
/* kniv (køkkenkniv), spidsen mod højre, (0,0) = mellem greb og blad */
function knife(g) {
  g.fillStyle = '#d9d6cf'; g.beginPath(); g.moveTo(0, -26); g.lineTo(260, -16); g.quadraticCurveTo(320, 0, 330, 14); g.lineTo(0, 30); g.closePath(); g.fill();
  g.fillStyle = 'rgba(0,0,0,.15)'; g.beginPath(); g.moveTo(0, 6); g.lineTo(330, 14); g.lineTo(0, 30); g.fill();
  g.fillStyle = 'rgba(255,255,255,.6)'; g.fillRect(10, -20, 220, 5);
  g.fillStyle = '#1a1918'; rr(g, -190, -30, 196, 60, 14); g.fill(); g.fillStyle = '#9a958d'; [-150, -90, -30].forEach(x => { g.beginPath(); g.arc(x, 0, 7, 0, 7); g.fill(); });
}
/* "plade" (brun blok) med n skårne stænger. (0,0) = øverste venstre hjørne, set skråt ovenfra */
function slab(g, w = 520, h = 150, cuts = 0, depth = 40) {
  const bars = 7, bw = w / bars;
  for (let i = bars - 1; i >= 0; i--) {
    const sep = i < cuts ? (cuts - i) * 0 : 0, gap = i < cuts ? 14 : 0;
    const x = i * bw + (i < cuts ? -gap * (cuts - i) * .3 : 0);
    g.fillStyle = '#3e2f24'; g.fillRect(x, depth, i < cuts ? bw - 8 : (i === cuts ? w - cuts * bw : bw), h);
    g.fillStyle = '#5d4636'; g.fillRect(x, 0, i < cuts ? bw - 8 : (i === cuts ? w - cuts * bw : bw), depth);
    if (i === cuts) break;
  }
  g.fillStyle = 'rgba(0,0,0,.12)'; for (let k = 0; k < 120; k++) g.fillRect(hash(k) * w, depth + hash(k + 9) * h, 3, 3);
}
/* Mercedes-stjerne i ring (logoet som i referencen), (0,0) = midte, radius r */
function benzStar(g, r = 300) {
  g.strokeStyle = '#8f8a83'; g.lineWidth = r * .1; g.beginPath(); g.arc(0, 0, r, 0, 7); g.stroke();
  g.strokeStyle = 'rgba(255,255,255,.25)'; g.lineWidth = r * .025; g.beginPath(); g.arc(0, 0, r * .97, 3.6, 5.6); g.stroke();
  for (let i = 0; i < 3; i++) { const a = -Math.PI / 2 + i * 2.094; g.save(); g.rotate(a);
    g.fillStyle = '#a9a49c'; g.beginPath(); g.moveTo(0, 0); g.lineTo(r * .95, 0); g.lineTo(0, -r * .11); g.closePath(); g.fill();
    g.fillStyle = '#6f6b65'; g.beginPath(); g.moveTo(0, 0); g.lineTo(r * .95, 0); g.lineTo(0, r * .11); g.closePath(); g.fill(); g.restore(); }
}
/* sort sedan (3/4 forfra, mod venstre), (0,0) = midt ved jorden, bredde ≈ 900 */
function sedan34(g, o = {}) {
  g.fillStyle = 'rgba(0,0,0,.55)'; g.beginPath(); g.ellipse(40, 10, 520, 40, 0, 0, 7); g.fill();
  g.fillStyle = '#121212'; g.beginPath(); g.moveTo(-420, -30); g.lineTo(-430, -170); g.quadraticCurveTo(-420, -230, -330, -250); g.lineTo(-120, -280); g.lineTo(20, -430); g.quadraticCurveTo(200, -470, 380, -430); g.lineTo(520, -300); g.lineTo(520, -60); g.lineTo(440, -20); g.closePath(); g.fill();
  // ruder
  g.fillStyle = '#3c3b3a'; g.beginPath(); g.moveTo(-90, -290); g.lineTo(40, -410); g.quadraticCurveTo(200, -440, 340, -410); g.lineTo(260, -300); g.closePath(); g.fill();
  g.fillStyle = 'rgba(255,255,255,.2)'; g.beginPath(); g.moveTo(-40, -300); g.lineTo(60, -400); g.lineTo(110, -404); g.lineTo(10, -300); g.fill();
  g.fillStyle = '#262626'; g.beginPath(); g.moveTo(280, -300); g.lineTo(360, -404); g.lineTo(470, -310); g.closePath(); g.fill();
  // kølerhjelm-højlys
  g.fillStyle = 'rgba(255,255,255,.14)'; g.beginPath(); g.moveTo(-400, -200); g.quadraticCurveTo(-250, -260, -100, -280); g.lineTo(-120, -260); g.quadraticCurveTo(-260, -240, -390, -180); g.fill();
  // grill
  g.fillStyle = '#9a958d'; rr(g, -360, -200, 170, 110, 14); g.fill(); g.fillStyle = '#121212'; for (let i = 0; i < 4; i++) g.fillRect(-350, -186 + i * 26, 150, 12);
  g.save(); g.translate(-275, -150); g.scale(.12, .12); benzStar(g, 300); g.restore();
  // lygter
  [[-450, -170], [-150, -190]].forEach(([x, y], i) => { g.fillStyle = '#d8d4ca'; g.beginPath(); g.ellipse(x + 40, y, 46, 36, -.2, 0, 7); g.fill(); g.beginPath(); g.ellipse(x + 100, y - 6, 38, 30, -.2, 0, 7); g.fill(); g.fillStyle = '#efeadf'; g.beginPath(); g.arc(x + 40, y, 18, 0, 7); g.arc(x + 100, y - 6, 15, 0, 7); g.fill(); if (o.on) { g.save(); g.globalCompositeOperation = 'screen'; g.fillStyle = rg(g, x + 70, y, 0, 220, [[0, 'rgba(255,244,214,.8)'], [1, 'rgba(255,244,214,0)']]); g.fillRect(x - 160, y - 220, 460, 440); g.restore(); } });
  // nummerplade + kofanger
  g.fillStyle = '#e9e4d8'; rr(g, -330, -70, 190, 46, 6); g.fill(); g.fillStyle = '#1f1f1f'; g.fillRect(-424, -90, 560, 10);
  // hjul
  [[-60, -10], [400, -20]].forEach(([x, y]) => { g.fillStyle = '#0a0a0a'; g.beginPath(); g.ellipse(x, y, 74, 84, 0, 0, 7); g.fill(); g.fillStyle = '#8f8a83'; g.beginPath(); g.ellipse(x, y, 44, 52, 0, 0, 7); g.fill(); g.fillStyle = '#4a4743'; for (let k = 0; k < 5; k++) { g.save(); g.translate(x, y); g.rotate(k * 1.257); g.fillRect(-5, 8, 10, 36); g.restore(); } });
}
/* dansk-agtig 1000-kr-seddel (stiliseret), (0,0) = midte, 600x300 */
function note1000(g) {
  g.fillStyle = '#ead3c7'; g.fillRect(-300, -150, 600, 300);
  g.fillStyle = '#c94b46'; g.fillRect(-300, -150, 600, 16); g.fillRect(-300, 134, 600, 16);
  for (let i = 0; i < 30; i++) { g.fillStyle = i % 2 ? '#d97a72' : '#f1e1d8'; g.fillRect(-296 + i * 20, -146, 12, 8); }
  g.strokeStyle = 'rgba(160,80,70,.45)'; g.lineWidth = 2; for (let i = 0; i < 26; i++) { g.beginPath(); g.moveTo(-20 + i * 10, -110); g.lineTo(-20 + i * 10, 110); g.stroke(); }
  g.strokeStyle = 'rgba(120,60,55,.6)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-10, 60); g.lineTo(260, 60); g.moveTo(20, 60); g.lineTo(60, -40); g.lineTo(220, -40); g.lineTo(240, 60); g.stroke();
  g.fillStyle = '#b6443f'; g.font = '700 120px Anton'; g.textAlign = 'left'; g.textBaseline = 'alphabetic'; g.fillText('1000', -280, 0);
  g.font = '700 28px Osw'; g.fillText('ET TUSINDE', -170, 40); g.fillText('KRONER', -170, 72);
  g.font = '700 26px Osw'; g.fillStyle = '#8f3a35'; g.fillText('DANMARKS NATIONALBANK', -280, 122);
  g.strokeStyle = 'rgba(140,70,60,.5)'; g.lineWidth = 3; g.beginPath(); g.arc(-220, 80, 34, 0, 7); g.stroke();
  g.fillStyle = '#7d2f2b'; g.font = '700 18px Osw'; g.fillText('C64648M', -280, -110);
}
/* seddelbundt fra siden med "10.000"-banderoler. (0,0) = bund-midte. n lag */
function bundle(g, w, n) {
  for (let i = 0; i < n; i++) { const y = -i * 22; g.fillStyle = i % 2 ? '#e6cbbf' : '#efdcd3'; g.fillRect(-w / 2, y - 22, w, 21); g.fillStyle = '#d9b3a6'; g.fillRect(-w / 2, y - 3, w, 3); g.fillStyle = '#f5efe6'; g.fillRect(-60, y - 21, 120, 20); g.fillStyle = C2.red; g.font = '700 15px Osw'; g.textAlign = 'center'; g.fillText('10.000', 0, y - 6); g.fillStyle = C2.red; g.fillRect(w / 2 - 14, y - 22, 6, 21); }
  if (n > 0) { g.save(); g.translate(0, -n * 22 - 4); g.scale(w / 600, .12); note1000(g); g.restore(); }
}
/* rødt S-tog forfra/skråt (til forgrunds-wipe), venstre kant x */
function strain(g, x, y0 = 120, h = 1700, L = 1500) {
  g.fillStyle = C2.red; rr(g, x, y0, L, h, 70); g.fill();
  g.fillStyle = C2.redD; g.fillRect(x, y0 + h * .55, L, 30); g.fillStyle = C2.white; g.fillRect(x, y0 + h * .6, L, 50); g.fillStyle = C2.red; g.fillRect(x, y0 + h * .6 + 18, L, 14);
  for (let i = 0; i < 3; i++) { g.fillStyle = '#1c1b1a'; rr(g, x + 110 + i * 470, y0 + 160, 300, 640, 40); g.fill(); g.fillStyle = 'rgba(255,255,255,.08)'; g.fillRect(x + 130 + i * 470, y0 + 180, 60, 600); }
  g.fillStyle = C2.white; g.beginPath(); g.arc(x + 330, y0 + h * .75, 70, 0, 7); g.fill(); g.fillStyle = C2.red; g.font = '110px Anton'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('S', x + 330, y0 + h * .75 + 6);
  g.fillStyle = C2.white; g.font = '90px Osw'; g.textAlign = 'left'; g.fillText('S-tog', x + 440, y0 + h * .75 + 6);
}
/* knallert (Puch-agtig, creme) fra siden, (0,0)=midt ved jorden */
function moped(g) {
  [-150, 150].forEach(x => { g.strokeStyle = '#1a1918'; g.lineWidth = 14; g.beginPath(); g.arc(x, -90, 90, 0, 7); g.stroke(); g.strokeStyle = '#8f8a83'; g.lineWidth = 2; for (let k = 0; k < 12; k++) { g.beginPath(); g.moveTo(x, -90); g.lineTo(x + Math.cos(k * .52) * 86, -90 + Math.sin(k * .52) * 86); g.stroke(); } });
  g.fillStyle = '#e5dfd2'; g.beginPath(); g.moveTo(-150, -150); g.quadraticCurveTo(-130, -260, -20, -250); g.lineTo(60, -150); g.lineTo(80, -150); g.lineTo(120, -360); g.lineTo(150, -360); g.lineTo(140, -100); g.lineTo(-60, -100); g.closePath(); g.fill();
  g.fillStyle = '#8f8a83'; rr(g, -40, -150, 110, 70, 14); g.fill(); g.fillStyle = '#1a1918'; rr(g, -200, -300, 150, 34, 14); g.fill(); g.fillRect(100, -390, 110, 14);
  g.fillStyle = '#efeadf'; g.beginPath(); g.ellipse(200, -330, 26, 30, 0, 0, 7); g.fill();
  g.fillStyle = '#6d6964'; g.font = '700 26px Osw'; g.fillText('PUCH', -10, -190);
}
/* rød cykel fra siden, (0,0) = midt ved jorden. rot = hjul-rotation */
function bike2(g, rot = 0) {
  [-170, 170].forEach(x => { g.strokeStyle = '#1a1918'; g.lineWidth = 12; g.beginPath(); g.arc(x, -110, 110, 0, 7); g.stroke(); g.strokeStyle = '#8f8a83'; g.lineWidth = 2; g.save(); g.translate(x, -110); g.rotate(rot); for (let k = 0; k < 12; k++) { g.rotate(.5236); g.beginPath(); g.moveTo(0, 0); g.lineTo(104, 0); g.stroke(); } g.restore(); });
  g.strokeStyle = C2.red; g.lineWidth = 16; g.lineJoin = 'round'; g.beginPath(); g.moveTo(-170, -110); g.lineTo(-20, -110); g.lineTo(100, -270); g.lineTo(-80, -270); g.lineTo(-20, -110); g.moveTo(-80, -270); g.lineTo(-170, -110); g.moveTo(100, -270); g.lineTo(170, -110); g.moveTo(100, -270); g.lineTo(84, -330); g.stroke();
  g.strokeStyle = '#1a1918'; g.lineWidth = 12; g.beginPath(); g.moveTo(50, -336); g.lineTo(130, -336); g.moveTo(-120, -300); g.lineTo(-50, -300); g.stroke(); g.fillStyle = '#1a1918'; rr(g, -130, -312, 90, 22, 10); g.fill();
}
/* hængende lampe (sort skærm) + creme lyskegle, (0,0) = skærmens top */
function lamp2(g, len = 1100, w1 = 420, on = 1) {
  if (on > 0) { g.fillStyle = `rgba(236,229,210,${.92 * on})`; g.beginPath(); g.moveTo(-80, 60); g.lineTo(80, 60); g.lineTo(w1, len); g.lineTo(-w1, len); g.closePath(); g.fill(); g.fillStyle = `rgba(255,255,255,${.25 * on})`; g.beginPath(); g.moveTo(-30, 60); g.lineTo(30, 60); g.lineTo(w1 * .3, len); g.lineTo(-w1 * .3, len); g.closePath(); g.fill(); }
  g.fillStyle = '#0e0d0d'; g.fillRect(-4, -1400, 8, 1400);
  g.beginPath(); g.moveTo(-26, -10); g.lineTo(26, -10); g.lineTo(110, 60); g.lineTo(-110, 60); g.closePath(); g.fill();
  g.fillStyle = '#f7f3e8'; g.beginPath(); g.ellipse(0, 60, 96, 13, 0, 0, 7); g.fill();
}
/* boligblok med vinduesbånd (som referencen): mørke bånd + lyse vinduer med sprosser. lit(r,c) → 0..1 */
function block2(g, x, y, w, h, rows, cols, lit = () => 0) {
  g.fillStyle = '#2a2826'; g.fillRect(x, y, w, h);
  const rh = h / rows, cw = w / cols;
  for (let r = 0; r < rows; r++) {
    g.fillStyle = '#3a3734'; g.fillRect(x, y + r * rh + rh * .74, w, rh * .26); g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(x, y + r * rh + rh * .74, w, 5);
    for (let c = 0; c < cols; c++) { const L = lit(r, c), wx = x + c * cw + 6, wy = y + r * rh + rh * .12, ww = cw - 12, wh = rh * .58;
      g.fillStyle = '#141313'; g.fillRect(wx, wy, ww, wh);
      if (L > 0) { g.fillStyle = `rgba(231,224,205,${.35 + .65 * L})`; g.fillRect(wx + 4, wy + 4, ww - 8, wh - 8); g.fillStyle = '#141313'; for (let k = 1; k < 3; k++) g.fillRect(wx + k * ww / 3 - 3, wy, 6, wh); } } }
}
/* tikke-streger/impact omkring et punkt, i stop-motion-stil (sorte eller røde streger) */
function ticks(g, x, y, r, k, col = '#141212', n = 10, seed = 1, len = 46, lw = 7) { if (k <= 0) return; g.save(); g.strokeStyle = col; g.lineWidth = lw; g.lineCap = 'round'; for (let i = 0; i < n; i++) { const a = i / n * 6.283 + hash(i + seed) * .4, d = r * (1 + (1 - k) * .25); g.beginPath(); g.moveTo(x + Math.cos(a) * d, y + Math.sin(a) * d); g.lineTo(x + Math.cos(a) * (d + len * k), y + Math.sin(a) * (d + len * k)); g.stroke(); } g.restore(); }
/* tandhjul */
function gear(g, r, teeth = 10, col = C2.red, rot = 0) { g.save(); g.rotate(rot); g.fillStyle = col; g.beginPath(); for (let i = 0; i < teeth * 2; i++) { const a = i / (teeth * 2) * 6.283, R = i % 2 ? r : r * 1.25; g.lineTo(Math.cos(a - .12) * R, Math.sin(a - .12) * R); g.lineTo(Math.cos(a + .12) * R, Math.sin(a + .12) * R); } g.closePath(); g.fill(); g.fillStyle = 'rgba(0,0,0,.25)'; g.beginPath(); g.arc(0, 0, r * .55, 0, 7); g.fill(); g.fillStyle = '#efe9dc'; g.beginPath(); g.arc(0, 0, r * .3, 0, 7); g.fill(); g.restore(); }
