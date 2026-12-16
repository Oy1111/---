// ============ SCENER · "Den levende seddel" ============
// Hele videoen er én fantasi-pengeseddel (THE NORTHSIDE RESERVE · ONE HUNDRED), hvor rapperen er portrættet.
// Hver linje er en graveret vignet, der vågner. tone() tegner blødt lys/mørke (bliver til linjer), over() tegner skarpe ornamenter.
const ASSETS = { tone: 'assets/portrait_tone.png' };
const HITS = []; // [tid, styrke] presse-stød
const SC = [];

// ---------- SEDLEN (verden for åbning/slutning) ----------
const NOTE_R = { x: 80, y: 100, w: 920, h: 1720 };
const OVAL = { x: 540, y: 905, rx: 315, ry: 395 };
const PORT = { x: 156, y: 491, s: .86 };              // portræt-billedets placering (900x958 tone)
const LENS = { x: 522, y: 966, rx: 40, ry: 25, rot: -.18 }; // venstre brilleglas (over øjet) i verden
const pImg = (ix, iy) => [PORT.x + ix * PORT.s, PORT.y + iy * PORT.s];

function noteShape(c) { rrect(c, NOTE_R.x, NOTE_R.y, NOTE_R.w, NOTE_R.h, 26); }
function noteTone(c, t, o = {}) {
  // papiret: lyst (ingen linjer), med en svagt trykt kant-tone
  noteShape(c); c.fillStyle = '#f4f2e4'; c.fill();
  c.save(); noteShape(c); c.clip();
  c.lineWidth = 60; c.strokeStyle = '#dcd8c0'; noteShape(c); c.stroke();
  // tonet felt bag portrættet (tætte linjer, mørkere ud mod kanten)
  const g = c.createRadialGradient(OVAL.x, OVAL.y - 40, 60, OVAL.x, OVAL.y, OVAL.ry * 1.05);
  g.addColorStop(0, '#c9c9b4'); g.addColorStop(.6, '#9fa595'); g.addColorStop(1, '#6f7a6c');
  c.beginPath(); c.ellipse(OVAL.x, OVAL.y, OVAL.rx - 14, OVAL.ry - 14, 0, 0, 7); c.fillStyle = g; c.fill();
  // portrættet (tone-billede, klippet i ovalen)
  c.save(); c.beginPath(); c.ellipse(OVAL.x, OVAL.y, OVAL.rx - 16, OVAL.ry - 16, 0, 0, 7); c.clip();
  if (IMG.tone) { c.filter = 'brightness(1.12) contrast(1.06)'; c.drawImage(IMG.tone, PORT.x, PORT.y, 900 * PORT.s, 958 * PORT.s); c.filter = 'none'; }
  if (o.lens) o.lens(c);
  c.restore();
  // nederste vignet: Northside-skyline ved daggry (lys himmel, mørke blokke)
  const vy = 1545, vh = 170;
  c.save(); c.beginPath(); c.rect(210, vy, 660, vh); c.clip();
  const sk = c.createLinearGradient(0, vy, 0, vy + vh); sk.addColorStop(0, '#e9e7d6'); sk.addColorStop(.7, '#b9bda9'); sk.addColorStop(1, '#8d9887');
  c.fillStyle = sk; c.fillRect(210, vy, 660, vh);
  c.fillStyle = '#ece6c8'; c.beginPath(); c.arc(700, vy + 120, 46, 0, 7); c.fill();
  for (let i = 0; i < 22; i++) { const bx = 210 + i * 31, bh = rr(i * 4.1, 30, 110); const gb = c.createLinearGradient(bx, 0, bx + 30, 0);
    gb.addColorStop(0, '#4f5d50'); gb.addColorStop(1, '#2a352d'); c.fillStyle = gb; c.fillRect(bx, vy + vh - bh, 29, bh); }
  c.fillStyle = '#2e3a31'; c.fillRect(540, vy + 8, 7, vh); c.beginPath(); c.ellipse(543, vy + 52, 14, 9, 0, 0, 7); c.fill(); // tårn
  c.restore();
  c.restore();
}
// skarpe ornamenter på sedlen
function noteOver(c, t, o = {}) {
  const ink = P.ink;
  c.save(); noteShape(c); c.clip();
  // guilloche-kant hele vejen rundt
  guillocheBand(c, NOTE_R.x + 18, NOTE_R.y + 16, NOTE_R.w - 36, 26, { n: 9, lam: 38, lw: .8 });
  guillocheBand(c, NOTE_R.x + 18, NOTE_R.y + NOTE_R.h - 42, NOTE_R.w - 36, 26, { n: 9, lam: 38, lw: .8 });
  c.save(); c.translate(NOTE_R.x + 16, NOTE_R.y + 50); c.rotate(Math.PI / 2); guillocheBand(c, 0, -26, NOTE_R.h - 100, 26, { n: 9, lam: 38, lw: .8 }); c.restore();
  c.save(); c.translate(NOTE_R.x + NOTE_R.w - 16, NOTE_R.y + 50); c.rotate(Math.PI / 2); guillocheBand(c, 0, 0, NOTE_R.h - 100, 26, { n: 9, lam: 38, lw: .8 }); c.restore();
  c.strokeStyle = ink; c.lineWidth = 2.2; rrect(c, NOTE_R.x + 48, NOTE_R.y + 48, NOTE_R.w - 96, NOTE_R.h - 96, 14); c.stroke();
  c.lineWidth = .8; rrect(c, NOTE_R.x + 56, NOTE_R.y + 56, NOTE_R.w - 112, NOTE_R.h - 112, 10); c.stroke();
  microLine(c, NOTE_R.x + 70, NOTE_R.y + 66, NOTE_R.x + NOTE_R.w - 70, NOTE_R.y + 66, 'THE NORTHSIDE RESERVE · ONE HUNDRED · ', { px: 7 });
  microLine(c, NOTE_R.x + 70, NOTE_R.y + NOTE_R.h - 66, NOTE_R.x + NOTE_R.w - 70, NOTE_R.y + NOTE_R.h - 66, 'LEFT HOLLYWOOD · NORTHSIDEBENJI · ', { px: 7 });
  // svag guilloche-gitter i tekstfeltet øverst (trykt, men lyst – teksten skal kunne læses)
  c.save(); c.globalAlpha = .22; rosette(c, 540, 400, 250, { n: 14, m: 12, r0: 120, lw: .7, ring: false }); c.restore();
  // hoved-titel øverst
  c.save(); c.font = '700 38px Cinzel'; c.fillStyle = ink; c.textAlign = 'center'; if ('letterSpacing' in c) c.letterSpacing = '9px';
  c.fillText('THE NORTHSIDE RESERVE', 540, 196); c.restore();
  // hjørne-rosetter med 100
  for (const [x, y] of [[190, 240], [890, 240]]) { rosette(c, x, y, 62, { n: 12, m: 10, r0: 30, lw: .7 }); drawEngravedText(c, '100', x, y + 14, 40, { a: 1 }); }
  // portræt-ramme (reb) + sideløbende roset
  rosette(c, 868, 1215, 112, { n: 16, m: 11, r0: 52, lw: .7, a: .8 });
  rosette(c, 212, 1215, 112, { n: 16, m: 11, r0: 52, lw: .7, a: .8, rot: .3 });
  ropeOval(c, OVAL.x, OVAL.y, OVAL.rx, OVAL.ry, { w: 24, n: 5, f: 84, lw: .85 });
  // sikkerhedstråd (vinduer med metal) – lodret
  for (let y = NOTE_R.y + 90; y < NOTE_R.y + NOTE_R.h - 90; y += 64) {
    const g = c.createLinearGradient(300, 0, 312, 0); g.addColorStop(0, '#6f7f86'); g.addColorStop(.5, '#d8e2e2'); g.addColorStop(1, '#5b6a70');
    c.fillStyle = g; c.fillRect(300, y, 12, 34); c.save(); c.translate(306, y + 17); c.rotate(-Math.PI / 2); c.font = '700 7px Cinzel'; c.fillStyle = '#26323a'; c.textAlign = 'center'; c.fillText('NSB 100', 0, 2.5); c.restore();
  }
  // titel-bånd: LEFT HOLLYWOOD i farveskift-blæk (glimter når lyset rammer)
  const sh = o.titleShift ?? .15;
  drawEngravedText(c, 'LEFT HOLLYWOOD', 540, 1404, 62, { col: shiftInk(sh), col2: shiftInk(sh + .35), font: '900 62px Cinzel', ls: 6 });
  c.save(); c.font = '400 62px Pinyon'; c.fillStyle = ink; c.textAlign = 'center'; c.fillText('One Hundred', 540, 1482); c.restore();
  guillocheBand(c, 160, 1418, 160, 22, { n: 6, lam: 24, lw: .6 }); guillocheBand(c, 760, 1418, 160, 22, { n: 6, lam: 24, lw: .6 });
  // nederste vignet-ramme + bund-tal
  c.strokeStyle = ink; c.lineWidth = 2; c.strokeRect(210, 1545, 660, 170); c.lineWidth = .7; c.strokeRect(202, 1537, 676, 186);
  for (const [x, y] of [[178, 1640], [902, 1640]]) { rosette(c, x, y, 44, { n: 10, m: 9, r0: 22, lw: .6 }); drawEngravedText(c, '100', x, y + 12, 34, {}); }
  // serienumre i rødt
  serial(c, 335, 1522, 'NB 04 100 0001', { px: 24 });
  c.save(); c.translate(938, 1140); c.rotate(-Math.PI / 2); serial(c, 0, 0, 'NB 04 100 0001', { px: 24, align: 'center' }); c.restore();
  // signatur
  c.save(); c.font = '400 44px Pinyon'; c.fillStyle = ink; c.fillText('Benji', 640, 1530); c.fillRect(630, 1538, 210, 1.5);
  c.font = '600 11px Cinzel'; c.fillText('GOVERNOR OF THE NORTHSIDE', 650, 1554); c.restore();
  c.restore();
}

// ---------- S0 · åbning: sedlen -> "focal point" -> ind i brilleglasset ----------
const CAM0 = { x: 540, y: 960, z: .955 };
function s0cam(t) {
  const fT = at(0, 'focal');
  const k1 = eio((t - fT + .15) / 2.0);               // skub mod glasset på "focal point"
  const k2 = ein((t - 8.95) / 1.0);                    // dyk ind i glasset (til "Yeah")
  const z = lerp(CAM0.z, 2.7, k1) * (1 + .018 * ease(t / 2.1) * (1 - k1)) * (1 + Math.max(0, t - 4.1) * .1) * (1 + k2 * 9);
  const m = eio((t - fT + .1) / 1.8);
  return { x: lerp(CAM0.x, LENS.x + 6, m), y: lerp(CAM0.y, LENS.y + 40 * (1 - k2), m), z };
}
function lensDetail(c, t) {
  // brilleglasset: let tonet glas over øjet; på "want" spejler det han vil have (en glødende 100 + bylinjen)
  const wT = at(1, 'want'), sT = at(1, 'sight');
  c.save(); c.translate(LENS.x, LENS.y); c.rotate(LENS.rot);
  c.beginPath(); c.ellipse(0, 0, LENS.rx, LENS.ry, 0, 0, 7); c.clip();
  c.globalAlpha = .38; c.fillStyle = '#2b352e'; c.fillRect(-60, -40, 120, 80);
  const rk = after(t, wT - .1, .5);
  if (rk > 0) {
    c.globalAlpha = rk * .95; c.fillStyle = '#efead0'; c.font = '900 30px Cinzel'; c.textAlign = 'center'; c.fillText('100', -4, 4);
    c.fillStyle = '#d8d6bf'; for (let i = 0; i < 11; i++) c.fillRect(-36 + i * 6.6, 22 - rr(i * 3.3, 3, 12), 5.2, 16);
  }
  c.globalAlpha = .75; const sg = c.createLinearGradient(-40, -26, 10, 14); sg.addColorStop(0, 'rgba(245,242,226,.95)'); sg.addColorStop(.33, 'rgba(245,242,226,0)');
  c.fillStyle = sg; c.fillRect(-60, -40, 120, 80);
  c.restore();
  c.save(); c.translate(LENS.x, LENS.y); c.rotate(LENS.rot); c.globalAlpha = .55; c.strokeStyle = '#1b231e'; c.lineWidth = 1.6; c.beginPath(); c.ellipse(0, 0, LENS.rx, LENS.ry, 0, 0, 7); c.stroke(); c.restore();
}
function regMarks(c, t) {
  // trykkerens registreringsmærker (⊕) i cyan/magenta/sort – låser sig sammen på "point"
  const pT = at(0, 'point'), fT = at(0, 'focal');
  const a = after(t, fT - .2, .3) * (1 - after(t, 5.2, .6)); if (a <= 0) return;
  const k = eout((t - fT) / (pT - fT + .12));
  const cols = ['rgba(0,160,200,.85)', 'rgba(200,30,120,.8)', 'rgba(15,31,25,.95)'];
  const offs = [[-26, -14], [22, 18], [4, -24]];
  const R = 46 - 12 * k;
  for (let i = 0; i < 3; i++) {
    const ox = offs[i][0] * (1 - k), oy = offs[i][1] * (1 - k);
    c.save(); c.globalAlpha = a; c.strokeStyle = cols[i]; c.lineWidth = 1.6 / Math.max(1, s0cam(t).z * .5);
    c.beginPath(); c.arc(LENS.x + ox, LENS.y + oy, R, 0, 7); c.stroke();
    c.beginPath(); c.moveTo(LENS.x + ox - R * 1.5, LENS.y + oy); c.lineTo(LENS.x + ox + R * 1.5, LENS.y + oy);
    c.moveTo(LENS.x + ox, LENS.y + oy - R * 1.5); c.lineTo(LENS.x + ox, LENS.y + oy + R * 1.5); c.stroke(); c.restore();
  }
  const lock = pulse(t, pT, .5);
  if (lock > 0) { c.save(); c.globalAlpha = lock; c.strokeStyle = P.red; c.lineWidth = 2.4 / s0cam(t).z; c.beginPath(); c.arc(LENS.x, LENS.y, R * (1 + lock * .4), 0, 7); c.stroke(); c.restore(); }
}
SC.push({
  t0: 0, cam: (t) => s0cam(t),
  tone: (c, t) => { noteTone(c, t, { lens: c2 => lensDetail(c2, t) }); },
  lines: (t, lt, cam) => ({ px: 6.2 * (1 + .32 * Math.log2(Math.max(1, cam.z))), sW: 6.6, amp: 3, lam: 40, bow: .00035, bx: 540, hatch: .24, tmin: .07, tmax: .9, hi: .975 }),
  over: (c, t) => { noteOver(c, t); regMarks(c, t); },
  focus: (t) => { const sT = at(1, 'sight'); return t < sT ? 3.2 * ease((t - 5.7) / .9) : 3.2 * (1 - eout((t - sT) / .16)); },
});
TEXT_OPT[0] = { y: 250 };
HITS.push([at(0, 'point'), .6]);

// ---------- fælles: musefælde (dobbeltbetydning af "trap") ----------
// set skråt ovenfra: træbund, bøjle, fjedre, holde-arm og en 1-seddel som agn
function trapTone(c, x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  ell(c, 175, 118, 215, 30, 'rgba(30,34,28,.55)');                                                                 // skygge
  poly(c, [[0, 0], [300, 0], [346, 74], [46, 74]], lgrad(c, 0, 0, 330, 80, [[0, '#d7b386'], [.5, '#b98d5e'], [1, '#86603d']])); // træ (brun blæk)
  poly(c, [[46, 74], [346, 74], [346, 100], [46, 100]], '#5e4129');
  poly(c, [[0, 0], [46, 74], [46, 100], [0, 26]], '#6e4c30');
  c.restore();
}
function trapOver(c, x, y, s, a) { // a: 0 = spændt (åben), 1 = klappet
  c.save(); c.translate(x, y); c.scale(s, s); c.lineCap = 'round'; c.lineJoin = 'round';
  // årer i træet
  c.strokeStyle = 'rgba(70,45,25,.55)'; c.lineWidth = .9;
  for (let i = 0; i < 9; i++) { c.beginPath(); for (let u = 0; u <= 1; u += .05) { const px = 10 + u * 300 + i * 4, py = 6 + i * 7.6 + Math.sin(u * 9 + i) * 2.2; u ? c.lineTo(px + py * .62, py) : c.moveTo(px + py * .62, py); } c.stroke(); }
  // udløser-plade + agn (1-seddel)
  c.fillStyle = '#8f968c'; c.beginPath(); c.ellipse(196, 44, 30, 13, 0, 0, 7); c.fill(); c.strokeStyle = '#2b2f2c'; c.lineWidth = 1.4; c.stroke();
  c.save(); c.translate(196, 36); c.rotate(-.1 + .1 * a); c.fillStyle = '#dfe4cf'; c.fillRect(-40, -16, 80, 32); c.strokeStyle = P.ink; c.lineWidth = 1.3; c.strokeRect(-40, -16, 80, 32); c.strokeRect(-35, -11, 70, 22);
  c.font = '900 19px Cinzel'; c.fillStyle = P.ink; c.textAlign = 'center'; c.fillText('1', 0, 7); c.font = '700 6px Cinzel'; c.fillText('ONE', -24, 3); c.fillText('ONE', 24, 3); c.restore();
  // fjedre ved hængslet
  c.strokeStyle = '#262b28'; c.lineWidth = 3;
  for (const sx of [104, 268]) for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(sx + i * 5 - 10, 46, 4.5, 10, .2, 0, 7); c.stroke(); }
  // holde-armen (fra bagkant til udløseren) – løftes væk når fælden går
  c.lineWidth = 2.6; c.beginPath(); c.moveTo(186, 6); c.lineTo(lerp(196, 120, a), lerp(30, 0, a)); c.stroke();
  // bøjlen: fra hængslet bagud (spændt, rejst) eller fremad (klappet), med perspektiv
  const ey = lerp(-96, 70, a), sh = lerp(-14, 30, a);
  for (const [col, lw, o] of [['#1b201d', 5.2, 0], ['rgba(245,245,230,.8)', 1.4, -1.6]]) {
    c.strokeStyle = col; c.lineWidth = lw; c.beginPath(); c.moveTo(78 + o, 46 + o); c.lineTo(78 + sh + o, ey + o); c.lineTo(292 + sh + o, ey + o); c.lineTo(292 + o, 46 + o); c.stroke();
  }
  // klemmer
  c.fillStyle = '#262b28'; for (const sx of [70, 300]) c.fillRect(sx - 6, 40, 12, 10);
  c.restore();
}

// ---------- S1 · "Yeah / Said, forget the rap / and hit the trap around the way" ----------
{
  const T0 = at(2, 'yeah'), rT = at(3, 'rap'), tT = at(3, 'trap');
  const TRAP = [600, 1330, 1.15];
  const cam = t => { const lt = t - T0; const k = eio((t - tT + .55) / .8); return { x: 540 + 260 * k, y: 1040 + 360 * k, z: 1.1 + lt * .015 + 1.0 * k }; };
  SC.push({
    t0: T0, trans: { type: 'dive', d: .75, x: 540, y: 960 }, cam,
    tone: (c, t, lt) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      sky(c, VW, '#f3f1e3', '#c9ccb8');
      c.fillStyle = rgrad(c, 770, 930, 10, 420, [[0, 'rgba(250,246,226,1)'], [1, 'rgba(250,246,226,0)']]); c.fillRect(VW.x, VW.y, VW.w, VW.h);
      for (let i = 0; i < 7; i++) { const cx = 120 + i * 140 + lt * 8, cy = 740 + rr(i * 3.3, -30, 50); ell(c, cx, cy, rr(i, 90, 150), rr(i * 2, 22, 34), i % 2 ? '#d9dac9' : '#e6e5d6'); ell(c, cx + 10, cy + 14, rr(i, 80, 130), 12, '#c2c6b2'); }
      ell(c, 770, 930, 64, 64, '#f6f1d6');                                                        // aftensol
      for (let i = 0; i < 18; i++) box(c, 100 + i * 50, 1100 - rr(i * 2.7, 20, 90), 46, 120, '#aeb4a4'); // fjern by
      const hs = [[96, 930, 210, 240], [320, 970, 180, 200], [512, 905, 214, 266], [740, 955, 240, 215]];
      hs.forEach(([x, y, w, h], i) => { house(c, x, y, w, h, { lit: i % 2 === 0, wall: i % 2 ? '#d6d4bf' : '#bfc1ac' }); box(c, x + w * .7, y - h * .36, 18, 50, '#46524a'); });
      // træ til venstre (mørk krone, lys top)
      ell(c, 160, 1010, 120, 110, rgrad(c, 130, 960, 10, 140, [[0, '#9aa38f'], [.6, '#4d5a4e'], [1, '#2d3830']]));
      box(c, 152, 1080, 18, 110, '#3a463e');
      box(c, 90, 1160, 900, 64, '#e0dfcc'); box(c, 90, 1220, 900, 8, '#6f7867');                  // fortov + kantsten
      c.fillStyle = lgrad(c, 0, 1228, 0, 1550, [[0, '#a8ae9b'], [1, '#56614f']]); c.fillRect(90, 1228, 900, 330);
      for (let i = 0; i < 6; i++) box(c, 120 + i * 160, 1390, 90, 10, '#dfddc9');                 // vejstriber
      cyl(c, 268, 820, 18, 400, '#3b4740', '#c9cbb7'); ell(c, 277, 812, 34, 18, '#46524a');       // lygtepæl
      c.fillStyle = rgrad(c, 277, 840, 5, 170, [[0, 'rgba(250,246,220,.95)'], [1, 'rgba(250,246,220,0)']]); c.fillRect(90, 680, 380, 360);
      poly(c, [[262, 1226], [292, 1226], [470, 1300], [400, 1300]], 'rgba(40,46,40,.45)');          // lygtens skygge
      trapTone(c, ...TRAP);
      c.restore();
    },
    lines: () => ({ px: 6.2, amp: 4, lam: 46, hatch: .25 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'AROUND THE WAY', sub: 'Series One', micro: 'FORGET THE RAP · HIT THE TRAP · ' });
      // elledninger og fugle
      c.save(); c.strokeStyle = 'rgba(30,40,34,.75)'; c.lineWidth = 1.3;
      for (const dy of [0, 16]) { c.beginPath(); c.moveTo(90, 790 + dy); c.quadraticCurveTo(540, 860 + dy, 990, 800 + dy); c.stroke(); }
      for (let i = 0; i < 4; i++) { const bx = 420 + i * 70 + Math.sin(t * 3 + i) * 4, by = 760 - i * 14; c.beginPath(); c.moveTo(bx - 10, by - 4); c.quadraticCurveTo(bx - 4, by - 8, bx, by); c.quadraticCurveTo(bx + 4, by - 8, bx + 10, by - 4); c.stroke(); }
      c.restore();
      // mikrofonen (rap) – stemples VOID
      c.save(); c.strokeStyle = '#1d2320'; c.lineWidth = 5; c.lineCap = 'round';
      c.beginPath(); c.moveTo(180, 1530); c.lineTo(180, 1250); c.moveTo(130, 1535); c.lineTo(230, 1535); c.stroke();
      c.fillStyle = lgrad(c, 150, 0, 210, 0, [[0, '#2b322e'], [.4, '#d4d7ca'], [1, '#2b322e']]); rrect(c, 150, 1150, 60, 104, 28); c.fill();
      c.strokeStyle = 'rgba(20,25,22,.8)'; c.lineWidth = 1; for (let y = 1162; y < 1244; y += 6) { c.beginPath(); c.moveTo(154, y); c.lineTo(206, y); c.stroke(); }
      c.restore();
      stamp(c, 182, 1205, 'VOID', after(t, rT - .02, .16), { px: 50, rot: -.25 });
      trapOver(c, ...TRAP, eout((t - tT) / .09));
      // klap-støv når fælden går
      const sk = after(t, tT, .5); if (sk > 0 && sk < 1) for (let i = 0; i < 14; i++) { const an = rr(i, 3.4, 6.0), d = 40 + 140 * eout(sk);
        c.fillStyle = `rgba(60,50,35,${.6 * (1 - sk)})`; c.beginPath(); c.arc(TRAP[0] + 200 + Math.cos(an) * d * 1.5, TRAP[1] + 80 + Math.sin(an) * d * .4, 3, 0, 7); c.fill(); }
    },
  });
  HITS.push([tT, .9], [rT, .35]);
  TEXT_OPT[2] = { y: 330, ks: 1.25 };
}

// ---------- S2 · "Before I started rappin' / I was rackin' up the yay'" ----------
{
  const T0 = at(4, 'before'), rpT = at(4, 'rappin'), rkT = at(4, 'rackin'), yT = at(4, 'yay');
  const STACKS = [[560, 4, 9], [660, 3, 12], [760, 5, 10], [860, 2, 13]]; // x, før, efter
  const nAt = (t, i) => { const [x, n0, n1] = STACKS[i]; return n0 + (n1 - n0) * clamp((t - rkT - i * .07) / .55); };
  SC.push({
    t0: T0, trans: { type: 'press', d: .55 }, cam: t => ({ x: 560, y: 1080 - (t - T0) * 14, z: 1.12 + (t - T0) * .03 }),
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      c.fillStyle = lgrad(c, 0, VW.y, 0, VW.y + VW.h, [[0, '#6c786d'], [.7, '#3b463e'], [1, '#2a332d']]); c.fillRect(VW.x, VW.y, VW.w, VW.h);
      for (let i = 0; i < 9; i++) box(c, VW.x + i * 100, VW.y, 60, 760, 'rgba(255,255,240,.06)');     // gardin-folder
      poly(c, [[470, VW.y], [610, VW.y], [900, 1450], [180, 1450]], lgrad(c, 0, VW.y, 0, 1450, [[0, 'rgba(250,246,226,.85)'], [1, 'rgba(250,246,226,.15)']])); // spot
      ell(c, 540, 1460, 430, 70, '#9ea493');                                                        // gulv-lys
      // mikrofon på stativ (venstre)
      cyl(c, 318, 1150, 16, 330, '#2d3630', '#c8cbbc'); ell(c, 326, 1478, 70, 14, '#2a312c');
      c.fillStyle = lgrad(c, 268, 0, 384, 0, [[0, '#2f3732'], [.35, '#e7e8dc'], [.6, '#a7ad9f'], [1, '#262d29']]); rrect(c, 268, 930, 116, 210, 56); c.fill();
      // sedel-stakke
      STACKS.forEach(([x], i) => { const n = nAt(t, i); for (let k = 0; k < Math.floor(n); k++) bundle(c, x, 1440 - (k + 1) * 34, 88, 32); const fr = n - Math.floor(n);
        if (fr > 0) bundle(c, x, 1440 - (Math.floor(n) + 1) * 34 - (1 - eout(fr)) * 260, 88, 32); });
      c.restore();
    },
    lines: () => ({ px: 6.2, amp: 3, lam: 36, hatch: .27 }),
    over: (c, t) => {
      plateOver(c, t, { title: "RAPPIN' & RACKIN'", sub: 'Series Two', micro: 'BEFORE I STARTED RAPPIN · ' });
      // grill på mikrofonen
      c.save(); c.beginPath(); rrect(c, 272, 934, 108, 202, 52); c.clip(); c.strokeStyle = 'rgba(20,26,22,.7)'; c.lineWidth = 1;
      for (let x = 260; x < 400; x += 7) { c.beginPath(); c.moveTo(x, 920); c.lineTo(x + 40, 1150); c.stroke(); c.beginPath(); c.moveTo(x + 40, 920); c.lineTo(x, 1150); c.stroke(); } c.restore();
      c.strokeStyle = '#1d2320'; c.lineWidth = 3; rrect(c, 268, 930, 116, 210, 56); c.stroke(); c.fillStyle = '#1d2320'; c.fillRect(300, 1035, 52, 12);
      // lydbølger der bliver til guilloche og rammer stakkene
      const wk = after(t, rpT - .05, .1);
      if (wk > 0) for (let i = 0; i < 6; i++) { const r = 40 + ((t - rpT) * 260 + i * 70) % 420; const a = wk * (1 - r / 460);
        if (a > 0) { c.save(); c.globalAlpha = a; c.strokeStyle = shiftInk(r / 420); c.lineWidth = 2.2; c.beginPath(); for (let k = 0; k <= 80; k++) { const an = -.75 + k / 80 * 1.5, rr2 = r + 6 * Math.sin(k * .9 + t * 8);
          const px = 384 + Math.cos(an) * rr2, py = 1035 + Math.sin(an) * rr2; k ? c.lineTo(px, py) : c.moveTo(px, py); } c.stroke(); c.restore(); } }
      // banderoler med 100 + glimt på "yay'"
      STACKS.forEach(([x], i) => { const n = Math.floor(nAt(t, i)); c.fillStyle = P.ink; c.font = '700 9px Cinzel'; c.textAlign = 'center';
        for (let k = 0; k < n; k++) c.fillText('100', x + 44, 1440 - (k + 1) * 34 + 19);
        sparkle(c, x + 44 + rr(i, -30, 30), 1440 - n * 34 - 4, 34, pulse(t, yT + i * .06, .5)); });
    },
  });
  HITS.push([rkT, .45]);
  TEXT_OPT[4] = { y: 300 };
}

// ---------- S3 · "Made that one mistake" – fejltryk ----------
{
  const T0 = at(5, 'made'), oT = at(5, 'one'), mT = at(5, 'mistake');
  SC.push({
    t0: T0, trans: { type: 'flip', d: .5 }, cam: t => ({ x: 540, y: 1060, z: 1.08 + (t - T0) * .05 }),
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      sky(c, VW, '#e9e8d6', '#cfd1bf');
      ell(c, 540, 1080, 330, 380, rgrad(c, 540, 1040, 30, 380, [[0, '#e5e3cf'], [.7, '#a9b09f'], [1, '#6e7a6d']]));
      c.restore();
    },
    lines: () => ({ mode: 'rings', rx: 540, ry: 1080, amp: 2.5, px: 6, hatch: .2 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'ONE MISTAKE', sub: 'Error Series', num: '1', micro: 'MADE THAT ONE MISTAKE · ' });
      rosette(c, 540, 1080, 390, { n: 22, m: 16, r0: 336, lw: .7 });
      const k = after(t, oT - .03, .12), mk2 = after(t, mT, .08), shake = pulse(t, mT, .5);
      if (k > 0) {
        const off = 16 * mk2 + 6 * shake * Math.sin(t * 70);
        c.save(); c.globalAlpha = k;
        if (mk2 > 0) { c.globalCompositeOperation = 'multiply';
          drawEngravedText(c, '1', 540 - off, 1300 - off * .4, 560, { col: '#22a6c8', font: '900 560px Cinzel' });
          drawEngravedText(c, '1', 540 + off, 1300 + off * .3, 560, { col: '#c8327c', font: '900 560px Cinzel' }); c.globalCompositeOperation = 'source-over'; }
        drawEngravedText(c, '1', 540, 1300, 560, { col: P.ink, font: '900 560px Cinzel' });
        c.restore();
      }
      stamp(c, 560, 1250, 'MISPRINT', after(t, mT + .1, .15), { px: 70, rot: -.2 });
    },
  });
  HITS.push([oT, .5], [mT, .8]);
}

// ---------- S4 · "he started trappin' where I stay / If I open up the door" ----------
const DOOR = { x: 470, y: 1180, w: 140, h: 250 };
{
  const T0 = at(5, 'mistake') + .62, tpT = at(5, 'trappin'), sT = at(5, 'stay'), oT = at(6, 'open'), dT = at(6, 'door');
  const cam = t => { const k = ein((t - dT + .25) / 1.0); return { x: 540 + (DOOR.x + DOOR.w / 2 - 540) * eio((t - oT) / .8), y: 1100 + (DOOR.y + DOOR.h / 2 - 1100) * eio((t - oT) / .8), z: 1.06 + (t - T0) * .03 + k * 6 }; };
  const doorOpen = t => eio((t - oT + .05) / .45);
  SC.push({
    t0: T0, trans: { type: 'press', d: .5 }, cam,
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      sky(c, VW, '#efede0', '#c6cab6');
      ell(c, 820, 820, 140, 40, '#e2e2d2'); ell(c, 260, 760, 170, 34, '#dcdccb');
      // huset: stort, forfra, med veranda
      const hx = 250, hy = 880, hw = 580, hh = 560;
      c.fillStyle = lgrad(c, hx, 0, hx + hw, 0, [[0, '#d2d0bb'], [1, '#9fa693']]); c.fillRect(hx, hy, hw, hh);
      poly(c, [[hx - 40, hy], [540, hy - 230], [hx + hw + 40, hy]], lgrad(c, 0, hy - 230, 0, hy, [[0, '#5b685f'], [1, '#2f3b35']]));
      const lit = after(t, sT - .05, .3);
      for (const [wx, wy] of [[300, 950], [680, 950], [300, 1180], [680, 1180]]) { box(c, wx, wy, 110, 130, mixHex('#36423b', '#f4ecc4', lit)); box(c, wx - 6, wy + 130, 122, 8, '#ecead8'); box(c, wx + 52, wy, 6, 130, '#56635a'); box(c, wx, wy + 62, 110, 6, '#56635a'); }
      box(c, 440, 1150, 200, 14, '#3c4841'); poly(c, [[420, 1150], [660, 1150], [640, 1110], [440, 1110]], '#4b5850'); // veranda-tag
      // døren + lyset indenfor
      const o = doorOpen(t);
      box(c, DOOR.x, DOOR.y, DOOR.w, DOOR.h, mixHex('#2b3530', '#fbf6dc', o));
      if (o > 0) { c.fillStyle = rgrad(c, DOOR.x + 70, DOOR.y + 140, 10, 420, [[0, `rgba(252,248,226,${.9 * o})`], [1, 'rgba(252,248,226,0)']]); c.fillRect(DOOR.x - 300, DOOR.y - 300, 740, 800);
        poly(c, [[DOOR.x, DOOR.y + DOOR.h], [DOOR.x + DOOR.w, DOOR.y + DOOR.h], [DOOR.x + DOOR.w + 160 * o, 1560], [DOOR.x - 160 * o, 1560]], `rgba(250,246,222,${.7 * o})`); }
      const dw = DOOR.w * (1 - o * .82);
      poly(c, [[DOOR.x, DOOR.y], [DOOR.x + dw, DOOR.y + 18 * o], [DOOR.x + dw, DOOR.y + DOOR.h - 12 * o], [DOOR.x, DOOR.y + DOOR.h]], lgrad(c, DOOR.x, 0, DOOR.x + DOOR.w, 0, [[0, '#3d2c1e'], [1, '#6b4b30']]));
      // trappe + dørmåtte + fælden
      for (let i = 0; i < 3; i++) box(c, 400 - i * 30, 1430 + i * 34, 280 + i * 60, 34, i % 2 ? '#cfcdb9' : '#b7b9a5');
      c.fillStyle = lgrad(c, 0, 1520, 0, 1560, [[0, '#8d9483'], [1, '#5a6455']]); c.fillRect(VW.x, 1530, VW.w, 30);
      trapTone(c, 640, 1420, .6);
      c.restore();
    },
    lines: () => ({ px: 6.2, amp: 3.5, lam: 44, hatch: .25 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'WHERE I STAY', sub: 'Series Three', micro: 'IF I OPEN UP THE DOOR · ' });
      // husnummer-skilt
      c.save(); c.fillStyle = P.ink; c.font = '700 22px Cinzel'; c.textAlign = 'center'; if ('letterSpacing' in c) c.letterSpacing = '3px';
      c.fillText('NORTHSIDE', 540, 1134); c.restore();
      c.save(); c.globalAlpha = 1 - doorOpen(t) * .9; c.fillStyle = '#d9b24a'; c.beginPath(); c.arc(DOOR.x + DOOR.w - 20, DOOR.y + 135, 6, 0, 7); c.fill(); c.restore();
      // fælden spændes på "trappin'"
      trapOver(c, 640, 1420, .6, 1 - eout((t - tpT) / .25));
      // varmt lys-glimt fra døren
      const o = doorOpen(t); if (o > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glory(c, DOOR.x + 70, DOOR.y + 120, 90, 520, 28, { col: 'rgba(255,240,190,.5)', lw: 2, a: o * .7, rot: t * .2 }); c.restore(); }
    },
  });
  HITS.push([oT, .4]);
}

// ---------- S5 · "it's like I stay up in the bank / If you talkin' war, you best be comin' with a tank" ----------
{
  const T0 = at(6, 'door') + .6, bT = at(6, 'bank'), wT = at(7, 'war'), tkT = at(7, 'tank');
  const truckX = t => lerp(1500, 560, eout((t - tkT + .75) / .8));
  SC.push({
    t0: T0, trans: { type: 'dive', d: .6, x: 540, y: 960 }, cam: t => ({ x: 540, y: 1060 + (t - T0) * 8, z: 1.32 - eio((t - T0) / 3.6) * .22 }),
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      const st = after(t, wT - .2, .5);
      sky(c, VW, mixHex('#efeddf', '#5d675f', st), mixHex('#c7cbb7', '#8b948a', st));
      if (st > 0) for (let i = 0; i < 9; i++) ell(c, 100 + i * 110 + Math.sin(t + i) * 10, 720 + rr(i * 3, 0, 120), 150, 60, rgrad(c, 100 + i * 110, 700, 10, 160, [[0, mixHex('#9aa196', '#2e3832', st)], [1, 'rgba(60,70,60,0)']]));
      // bank-facade
      const fx = 150, fy = 930;
      poly(c, [[fx - 20, fy], [540, fy - 170], [930 + 20, fy]], lgrad(c, 0, fy - 170, 0, fy, [[0, '#c9c9b4'], [1, '#9aa190']]));   // gavl
      box(c, fx - 20, fy, 820, 46, '#d9d8c4'); box(c, fx - 20, fy + 46, 820, 10, '#7d8676');
      for (let i = 0; i < 6; i++) cyl(c, 180 + i * 136, fy + 56, 70, 360, '#66715f', '#ecebd9');                    // søjler
      box(c, fx, fy + 56, 780, 360, 'rgba(70,80,70,.35)');
      // midter-dør åben med boks-dør der gløder
      box(c, 470, 1140, 140, 276, '#2a332e');
      ell(c, 540, 1270, 58, 58, rgrad(c, 540, 1270, 4, 70, [[0, '#f9f3d2'], [1, '#8f8c6c']]));
      for (let i = 0; i < 5; i++) box(c, 120 - i * 22, 1416 + i * 26, 840 + i * 44, 26, i % 2 ? '#d3d1bd' : '#b9bba7');  // trapper
      c.fillStyle = lgrad(c, 0, 1540, 0, 1560, [[0, '#7d8574'], [1, '#55604f']]); c.fillRect(VW.x, 1540, VW.w, 20);
      // pansret pengebil (tank = dobbeltbetydning)
      const X = truckX(t);
      if (X < 1400) { c.save(); c.translate(X, 1388);
        ell(c, 0, 130, 300, 22, 'rgba(25,30,26,.6)');
        c.fillStyle = lgrad(c, 0, -120, 0, 110, [[0, '#dcdcc9'], [.5, '#a5ac98'], [1, '#4f5a4f']]); rrect(c, -280, -110, 380, 220, 18); c.fill();
        c.fillStyle = lgrad(c, 0, -60, 0, 110, [[0, '#c8c9b5'], [1, '#56604f']]); rrect(c, 100, -40, 170, 150, 20); c.fill();
        box(c, 130, -24, 100, 56, '#33403a');
        for (const wx of [-190, 160]) { ell(c, wx, 108, 46, 46, '#202723'); ell(c, wx, 108, 20, 20, '#9da393'); }
        c.restore(); }
      c.restore();
    },
    lines: () => ({ px: 6.2, amp: 3, lam: 40, hatch: .25 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'THE BANK', sub: 'Reserve Series', micro: 'IT’S LIKE I STAY UP IN THE BANK · ' });
      c.save(); c.fillStyle = P.ink; c.font = '700 34px Cinzel'; c.textAlign = 'center'; if ('letterSpacing' in c) c.letterSpacing = '6px'; c.fillText('NORTHSIDE RESERVE', 540, 970); c.restore();
      // glorie bag gavlen på "bank"
      const g = after(t, bT - .05, .3) * (1 - after(t, wT - .4, .4)); if (g > 0) glory(c, 540, 840, 70, 380, 40, { col: P.ink, lw: 1.1, a: g * .7, rot: t * .05 });
      // lyn på "war"
      const lk = pulse(t, wT, .35); if (lk > 0) { c.save(); c.strokeStyle = `rgba(255,250,225,${lk})`; c.lineWidth = 7; c.shadowColor = 'rgba(255,240,190,.9)'; c.shadowBlur = 30;
        c.beginPath(); let x = 760, y = 660; c.moveTo(x, y); for (let i = 0; i < 7; i++) { x += rr(i * 5.1, -50, 40); y += 50; c.lineTo(x, y); } c.stroke(); c.restore(); }
      // pengebilens detaljer: 100, ARMORED, ruder, nitter
      const X = truckX(t); if (X < 1400) { c.save(); c.translate(X, 1388);
        c.strokeStyle = '#1d2320'; c.lineWidth = 2.4; rrect(c, -280, -110, 380, 220, 18); c.stroke(); rrect(c, 100, -40, 170, 150, 20); c.stroke();
        c.fillStyle = '#1d2320'; for (let i = 0; i < 12; i++) { c.beginPath(); c.arc(-262 + i * 31, -96, 3, 0, 7); c.fill(); c.beginPath(); c.arc(-262 + i * 31, 96, 3, 0, 7); c.fill(); }
        drawEngravedText(c, '100', -90, 26, 96, { col: P.ink }); c.font = '700 22px Cinzel'; c.textAlign = 'center'; c.fillStyle = P.ink; if ('letterSpacing' in c) c.letterSpacing = '5px'; c.fillText('ARMORED · RESERVE', -90, 70);
        c.restore(); }
    },
  });
  HITS.push([bT, .3], [wT, .8], [tkT, .9]);
}

// ---------- S6 · "Paper in my pores / from putting hundreds in my face" – makro ud af papiret ----------
const MACRO = { x: 760, y: 690 };   // det tonede felt bag hovedet – linjer + fibre i makro
{
  const T0 = at(8, 'paper'), pT = at(8, 'pores'), hT = at(8, 'hundreds'), fT = at(8, 'face');
  const cam = t => { const k = eio((t - T0 - .15) / (fT - T0 + .2)); const z = Math.exp(lerp(Math.log(16), Math.log(1.45), k)) * (1 - .04 * after(t, fT, .4));
    return { x: lerp(MACRO.x, 560, k), y: lerp(MACRO.y, 960, k), z }; };
  SC.push({
    t0: T0, trans: { type: 'flip', d: .5 }, cam,
    tone: (c, t) => {
      noteTone(c, t, { lens: c2 => lensDetail(c2, 99) });
      // porer: små fordybninger i papiret der "ånder" på "pores"
      const pk = 1 + .6 * pulse(t, pT, .6);
      for (let i = 0; i < 70; i++) { const x = MACRO.x + rr(i * 3.1, -45, 45), y = MACRO.y + rr(i * 4.7, -80, 80); ell(c, x, y, rr(i, .5, 1.6) * pk, rr(i * 2, .4, 1.2) * pk, 'rgba(60,70,60,.55)'); }
    },
    lines: (t, lt, cam) => ({ px: 6.2 * (1 + .32 * Math.log2(Math.max(1, cam.z))), sW: 6.6, amp: 3, lam: 40, bow: .00035, bx: 540, hatch: .24, tmin: .07, tmax: .9, hi: .975 }),
    over: (c, t, lt, cam) => {
      noteOver(c, t);
      // sikkerhedsfibre i makro (rød/blå hår i papiret)
      c.save(); c.lineCap = 'round';
      for (let i = 0; i < 26; i++) { const x = MACRO.x + rr(i * 9.1, -50, 50), y = MACRO.y + rr(i * 5.9, -90, 90), L = rr(i * 2.2, 5, 16), a0 = rr(i * 1.3, 0, 6.28);
        c.strokeStyle = i % 3 ? 'rgba(184,50,44,.8)' : 'rgba(58,110,165,.8)'; c.lineWidth = .45;
        c.beginPath(); c.moveTo(x, y); c.bezierCurveTo(x + Math.cos(a0 + 1) * L * .5, y + Math.sin(a0 + 1) * L * .5, x + Math.cos(a0 - .6) * L * .8, y + Math.sin(a0 - .6) * L * .8, x + Math.cos(a0) * L, y + Math.sin(a0) * L); c.stroke(); }
      // "hundreds": mikrotekst 100 100 100 vokser ind over ansigtet, linje for linje
      const hk = after(t, hT - .1, .5);
      if (hk > 0) { c.globalAlpha = hk; for (let r = 0; r < 60; r++) { const y = MACRO.y - 150 + r * 5.2; const len = 220 * clamp(hk * 1.6 - r / 90);
        if (len > 2) microLine(c, MACRO.x - 110, y, MACRO.x - 110 + len, y, '100 · ', { px: 2.4, col: r % 2 ? P.ink : P.brown, a: .85 }); } }
      c.restore();
    },
  });
  HITS.push([fT, .5]);
  TEXT_OPT[8] = { y: 300 };
}

// ---------- S7 · "Benji, Robert Bordens, / I ain't f*ckin' with no Frank's" – tre sedler på bordet ----------
{
  const T0 = at(9, 'benji'), bT = at(9, 'benji'), rT = at(9, 'robert'), boT = at(9, 'bordens'), fT = at(9, 'franks');
  const slide = (t, t0) => eout((t - t0 + .2) / .45);
  const NA = t => ({ x: 360, y: 1180, r: -.16, k: slide(t, bT) }), NB = t => ({ x: 720, y: 1160, r: .14, k: slide(t, rT) }),
    NC = t => { const fly = ein((t - fT - .35) / .6); return { x: 540 + fly * 900, y: 1250 - fly * 500, r: .05 + fly * 1.4, k: slide(t, fT - .1) }; };
  function placed(c, n, fromX, draw) { if (n.k <= 0) return; c.save(); c.translate(lerp(fromX, n.x, n.k), n.y + (1 - n.k) * 120); c.rotate(n.r * n.k); draw(); c.restore(); }
  function miniNote(c, tone, col, inner) { // lille seddel 300x560, tegnet om centrum
    if (tone) { ell(c, 14, 300, 170, 26, 'rgba(10,14,12,.5)'); rrect(c, -150, -280, 300, 560, 12); c.fillStyle = '#f2efe0'; c.fill();
      c.lineWidth = 26; c.strokeStyle = col.edge; rrect(c, -150, -280, 300, 560, 12); c.stroke(); inner(); }
  }
  SC.push({
    t0: T0, trans: { type: 'press', d: .45 }, cam: t => ({ x: 540, y: 1150, z: 1.42 + (t - T0) * .04 }),
    bg: (c, t, cam) => drawTable(c, t, cam, { x: 540, y: 700 }),
    tone: (c, t) => {
      placed(c, NB(t), 1400, () => miniNote(c, true, { edge: '#c7a88a' }, () => { ell(c, 0, -40, 100, 128, rgrad(c, 0, -40, 10, 130, [[0, '#e4d2bd'], [1, '#9c7a5c']]));
        poly(c, [[0, -120], [22, -70], [60, -86], [44, -40], [76, -20], [30, -6], [36, 40], [0, 20], [-36, 40], [-30, -6], [-76, -20], [-44, -40], [-60, -86], [-22, -70]], '#7a4a2c'); box(c, -4, 20, 8, 50, '#7a4a2c'); }));
      placed(c, NA(t), -400, () => miniNote(c, true, { edge: '#b9c2ae' }, () => { ell(c, 0, -40, 100, 128, rgrad(c, 0, -60, 10, 130, [[0, '#c9c9b4'], [1, '#6f7a6c']]));
        c.save(); c.beginPath(); c.ellipse(0, -40, 94, 122, 0, 0, 7); c.clip(); if (IMG.tone) c.drawImage(IMG.tone, -150, -175, 900 * .3, 958 * .3); c.restore(); }));
      placed(c, NC(t), 1500, () => miniNote(c, true, { edge: '#b9a7c9' }, () => { ell(c, 0, -40, 100, 128, rgrad(c, 0, -40, 10, 130, [[0, '#ddd2e6'], [1, '#8d7aa0']])); }));
    },
    lines: () => ({ px: 5.4, amp: 2.5, lam: 30, hatch: .25 }),
    over: (c, t) => {
      placed(c, NB(t), 1400, () => { c.strokeStyle = P.brown; c.lineWidth = 1.6; rrect(c, -128, -258, 256, 516, 8); c.stroke(); ropeOval(c, 0, -40, 100, 128, { w: 12, n: 3, f: 60, lw: .6, col: P.brown });
        c.fillStyle = P.brown; c.textAlign = 'center'; c.font = '700 22px Cinzel'; c.fillText('ROBERT BORDEN', 0, -205); c.font = '900 64px Cinzel'; c.fillText('100', 0, 170); c.font = '400 30px Pinyon'; c.fillText('One Hundred', 0, 215);
        serial(c, 0, 248, 'RB 1917 0100', { px: 14, align: 'center' }); });
      placed(c, NA(t), -400, () => { c.strokeStyle = P.ink; c.lineWidth = 1.6; rrect(c, -128, -258, 256, 516, 8); c.stroke(); ropeOval(c, 0, -40, 100, 128, { w: 12, n: 3, f: 60, lw: .6 });
        c.fillStyle = P.ink; c.textAlign = 'center'; c.font = '700 26px Cinzel'; c.fillText('BENJI', 0, -205); c.font = '900 64px Cinzel'; c.fillText('100', 0, 170); c.font = '400 30px Pinyon'; c.fillText('One Hundred', 0, 215);
        serial(c, 0, 248, 'NB 04 100 0001', { px: 14, align: 'center' }); });
      placed(c, NC(t), 1500, () => { c.strokeStyle = '#5d4a73'; c.lineWidth = 1.6; rrect(c, -128, -258, 256, 516, 8); c.stroke(); ropeOval(c, 0, -40, 100, 128, { w: 12, n: 3, f: 60, lw: .6, col: '#5d4a73' });
        c.fillStyle = '#5d4a73'; c.textAlign = 'center'; c.font = '700 26px Cinzel'; c.fillText('FRANCS', 0, -205); c.font = '900 120px Cinzel'; c.fillText('F', 0, 0); c.font = '900 52px Cinzel'; c.fillText('10', 0, 170);
        stamp(c, 0, -20, 'NO', after(t, fT, .14), { px: 110, rot: -.3 }); });
      // spotlys på den der bliver nævnt
      const hl = [[NA, bT, 1.1], [NB, rT, .9]]; for (const [N, tt] of hl) { const p = pulse(t, tt + .1, .8); if (p > 0) { const n = N(t); sparkle(c, n.x + 110, n.y - 250, 60, p); } }
    },
  });
  HITS.push([fT, .7]);
  TEXT_OPT[9] = { y: 250 }; 
}

// ---------- S8 · "'Cause I'm from the Northside, / ... f*ck you think?" – kompasrosen ----------
{
  const T0 = at(10, 'cause'), nT = at(10, 'northside'), tT = at(10, 'think');
  const needle = t => { const k = eout((t - nT + .05) / .5); return lerp(2.3, 0, k) + .35 * Math.sin((t - nT) * 22) * Math.exp(-Math.max(0, t - nT) * 5) * k + .12 * pulse(t, tT, .4) * Math.sin(t * 60); };
  SC.push({
    t0: T0, trans: { type: 'press', d: .5 }, cam: t => ({ x: 540, y: 1090, z: 1.06 + (t - T0) * .03 + .06 * after(t, nT, .3) }),
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      sky(c, VW, '#e6e5d3', '#cdd0bd');
      // bykort: kvarterer, gader og en flod
      for (let i = 0; i < 12; i++) for (let j = 0; j < 12; j++) { if (rnd(i * 13 + j) < .18) continue; box(c, VW.x + i * 76 + 8, VW.y + j * 76 + 8, 60, 60, rnd(i * 7 + j * 3) < .3 ? '#9fa795' : '#c4c7b4'); }
      c.strokeStyle = '#7d8a83'; c.lineWidth = 46; c.beginPath(); c.moveTo(VW.x, 1450); c.bezierCurveTo(400, 1300, 600, 1560, VW.x + VW.w, 1380); c.stroke();
      ell(c, 540, 1090, 330, 330, rgrad(c, 540, 1090, 20, 330, [[0, 'rgba(240,238,224,1)'], [.8, 'rgba(240,238,224,.9)'], [1, 'rgba(240,238,224,0)']]));
      c.restore();
    },
    lines: () => ({ px: 6, amp: 3, lam: 40, hatch: .25 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'THE NORTHSIDE', sub: 'North Series', micro: 'NORTHSIDE · NORTHSIDE · ' });
      rosette(c, 540, 1090, 300, { n: 20, m: 16, r0: 240, lw: .7 });
      rosette(c, 540, 1090, 150, { n: 14, m: 8, r0: 90, lw: .6, rot: t * .2 });
      c.save(); c.translate(540, 1090); c.fillStyle = P.ink; c.textAlign = 'center'; c.textBaseline = 'middle';
      for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, L = i % 4 === 0 ? 236 : i % 2 ? 150 : 190;
        c.beginPath(); c.moveTo(Math.cos(a - .08) * 30, Math.sin(a - .08) * 30); c.lineTo(Math.cos(a) * L, Math.sin(a) * L); c.lineTo(Math.cos(a + .08) * 30, Math.sin(a + .08) * 30); c.closePath();
        c.fillStyle = i % 2 ? '#7f8c82' : P.ink; c.fill(); }
      const nk = after(t, nT - .05, .2);
      c.font = '900 64px Cinzel'; for (const [l, a] of [['N', -Math.PI / 2], ['E', 0], ['S', Math.PI / 2], ['W', Math.PI]]) {
        c.fillStyle = l === 'N' ? mixHex(P.ink, P.red, nk) : P.ink; const sc = l === 'N' ? 1 + .4 * pulse(t, nT, .5) : 1;
        c.save(); c.translate(Math.cos(a) * 275, Math.sin(a) * 275); c.scale(sc, sc); c.fillText(l, 0, 4); c.restore(); }
      // nålen
      c.rotate(needle(t)); c.fillStyle = P.red; c.beginPath(); c.moveTo(0, -250); c.lineTo(22, 0); c.lineTo(-22, 0); c.closePath(); c.fill();
      c.fillStyle = '#e8e6d4'; c.strokeStyle = P.ink; c.lineWidth = 2; c.beginPath(); c.moveTo(0, 250); c.lineTo(22, 0); c.lineTo(-22, 0); c.closePath(); c.fill(); c.stroke();
      c.fillStyle = P.ink; c.beginPath(); c.arc(0, 0, 16, 0, 7); c.fill(); c.restore();
    },
  });
  HITS.push([nT, .8], [tT, .5]);
}

// ---------- S9 · "Youngin' came from nothin' / and I'm comin' for the Wraith" ----------
{
  const T0 = at(11, 'youngin'), nT = at(11, 'nothin'), wT = at(11, 'wraith');
  const carX = t => lerp(1600, 540, eout((t - wT + .9) / 1.0));
  const blank = t => after(t, nT - .1, .3) * (1 - after(t, wT - 1.0, .4));
  SC.push({
    t0: T0, trans: { type: 'flip', d: .5, dir: -1 }, cam: t => ({ x: 540, y: 1100, z: 1.08 + (t - T0) * .025 }),
    tone: (c, t) => {
      platePaper(c); const bk = blank(t);
      c.save(); vClip(c); c.clip();
      sky(c, VW, '#2d3832', '#617064');                                                           // nat
      for (let i = 0; i < 40; i++) ell(c, VW.x + rr(i, 0, 900), VW.y + rr(i * 3, 0, 380), 2.2, 2.2, '#f2eed8');   // stjerner
      ell(c, 800, 800, 60, 60, '#efe9cc');                                                        // måne
      for (let i = 0; i < 14; i++) box(c, VW.x + i * 66, 1180 - rr(i * 2.3, 60, 260), 60, 400, '#1f2823');    // skyline
      c.fillStyle = lgrad(c, 0, 1300, 0, 1560, [[0, '#56635a'], [1, '#2a332e']]); c.fillRect(VW.x, 1300, VW.w, 260);
      // vejens lys-reflekser
      for (let i = 0; i < 8; i++) box(c, VW.x + i * 120 + 20, 1420, 70, 8, '#b9bda8');
      // bilen: lang motorhjelm, fastback-tag (ingen logo)
      const X = carX(t);
      if (X < 1500) { c.save(); c.translate(X, 1330);
        ell(c, 0, 92, 380, 26, 'rgba(10,14,12,.7)');
        c.beginPath(); c.moveTo(-360, 40); c.quadraticCurveTo(-370, -10, -300, -20); c.lineTo(-90, -34); c.quadraticCurveTo(10, -120, 150, -112); c.quadraticCurveTo(290, -96, 350, -20);
        c.quadraticCurveTo(380, 10, 370, 50); c.lineTo(-360, 60); c.closePath(); c.fillStyle = lgrad(c, 0, -120, 0, 60, [[0, '#d9dccb'], [.35, '#8e978a'], [.6, '#3d4740'], [1, '#1c231f']]); c.fill();
        c.beginPath(); c.moveTo(-60, -38); c.quadraticCurveTo(20, -104, 140, -100); c.quadraticCurveTo(250, -90, 300, -30); c.closePath(); c.fillStyle = '#26302b'; c.fill();
        for (const wx of [-240, 230]) { ell(c, wx, 54, 62, 62, '#141a17'); ell(c, wx, 54, 36, 36, rgrad(c, wx, 54, 4, 36, [[0, '#e6e6d6'], [1, '#7c8478']])); }
        c.restore(); }
      // "nothin'": alt bleges til tomt papir med et 0-vandmærke
      if (bk > 0) { c.globalAlpha = bk; c.fillStyle = '#f4f2e4'; c.fillRect(VW.x, VW.y, VW.w, VW.h);
        c.globalAlpha = bk * .9; c.fillStyle = rgrad(c, 540, 1100, 60, 300, [[0, '#e9e7d6'], [.55, '#d5d4c1'], [.72, '#e6e4d2'], [1, '#f4f2e4']]); c.beginPath(); c.ellipse(540, 1100, 200, 280, 0, 0, 7); c.fill(); c.globalAlpha = 1; }
      c.restore();
    },
    lines: () => ({ px: 6.2, amp: 3, lam: 46, hatch: .25 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'FROM NOTHIN’', sub: 'Series Zero', num: '0', micro: 'YOUNGIN CAME FROM NOTHIN · ' });
      const bk = blank(t);
      if (bk > 0) { c.save(); c.globalAlpha = bk * .5; drawEngravedText(c, '0', 540, 1290, 520, { font: '900 520px Cinzel', col: '#b9bba6' }); c.restore(); }
      const X = carX(t); if (X < 1500) { c.save(); c.translate(X, 1330); c.strokeStyle = '#121815'; c.lineWidth = 2.4;
        c.beginPath(); c.moveTo(-360, 40); c.quadraticCurveTo(-370, -10, -300, -20); c.lineTo(-90, -34); c.quadraticCurveTo(10, -120, 150, -112); c.quadraticCurveTo(290, -96, 350, -20); c.quadraticCurveTo(380, 10, 370, 50); c.stroke();
        c.beginPath(); c.moveTo(-20, -30); c.lineTo(-20, 50); c.moveTo(170, -100); c.lineTo(180, 50); c.stroke();
        c.strokeStyle = 'rgba(240,240,225,.8)'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(-300, -16); c.lineTo(-90, -30); c.quadraticCurveTo(10, -114, 150, -108); c.stroke();
        // forlygte-glimt
        const hl = .6 + .4 * pulse(t, wT, .6); c.globalCompositeOperation = 'lighter'; c.fillStyle = rgrad(c, -350, 10, 2, 160, [[0, `rgba(255,248,215,${hl})`], [1, 'rgba(255,248,215,0)']]); c.fillRect(-520, -150, 340, 320);
        sparkle(c, -352, 8, 50 * hl, 1); c.restore(); }
    },
  });
  HITS.push([wT, .6]);
}

// ---------- S10 · "Run up in your cousins' / and I'm gunnin' for the safe" – boksen ----------
{
  const T0 = at(12, 'run'), cT = at(12, 'cousins'), gT = at(12, 'gunnin'), sT = at(12, 'safe');
  const dial = t => (t - T0) * .6 + 9 * eio((t - gT + .1) / (sT - gT + .1)) - .5 * pulse(t, sT, .3);
  const open = t => eout((t - sT - .05) / .5);
  SC.push({
    t0: T0, trans: { type: 'dive', d: .55, x: 180, y: 1340 }, cam: t => ({ x: 540, y: 1090, z: 1.06 + (t - T0) * .04 + .1 * after(t, gT, .5) }),
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      c.fillStyle = lgrad(c, 0, VW.y, 0, VW.y + VW.h, [[0, '#7c877c'], [1, '#3e4a43']]); c.fillRect(VW.x, VW.y, VW.w, VW.h);
      for (let i = 0; i < 9; i++) box(c, VW.x, VW.y + i * 100, VW.w, 4, 'rgba(240,240,225,.2)');                       // stålplader
      const o = open(t);
      ell(c, 540, 1100, 380, 380, '#1f2823');                                                                          // åbning
      if (o > 0) ell(c, 540 + 40 * o, 1100, 360, 360, rgrad(c, 540, 1100, 10, 360, [[0, `rgba(250,244,214,${o})`], [1, 'rgba(250,244,214,0)']]));
      c.save(); c.translate(540 + o * 300, 1100); c.scale(1 - o * .55, 1);
      ell(c, 0, 0, 360, 360, rgrad(c, -120, -140, 30, 420, [[0, '#e3e4d4'], [.5, '#9aa294'], [1, '#4d5850']]));          // dør
      ell(c, 0, 0, 160, 160, rgrad(c, -50, -60, 10, 180, [[0, '#f0f0e2'], [1, '#6e786c']]));
      c.restore();
      c.restore();
    },
    lines: () => ({ mode: 'rings', rx: 540, ry: 1100, amp: 1.5, px: 6, hatch: .22 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'THE SAFE', sub: 'Vault Series', micro: 'GUNNIN FOR THE SAFE · ' });
      const o = open(t);
      c.save(); c.translate(540 + o * 300, 1100); c.scale(1 - o * .55, 1);
      // bolte rundt om
      for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, r = 330 - 40 * o; c.fillStyle = '#1d2320'; c.beginPath(); c.arc(Math.cos(a) * r, Math.sin(a) * r, 13, 0, 7); c.fill(); c.fillStyle = '#d7d9ca'; c.beginPath(); c.arc(Math.cos(a) * r - 4, Math.sin(a) * r - 4, 4, 0, 7); c.fill(); }
      rosette(c, 0, 0, 250, { n: 18, m: 12, r0: 175, lw: .7 });
      // drejeskive med tal
      c.rotate(dial(t)); rosette(c, 0, 0, 150, { n: 12, m: 9, r0: 70, lw: .7, ring: true });
      c.fillStyle = P.ink; c.font = '700 20px Cinzel'; c.textAlign = 'center'; for (let i = 0; i < 20; i++) { c.save(); c.rotate(i / 20 * Math.PI * 2); c.fillRect(-1.5, -158, 3, i % 5 ? 10 : 18); if (i % 5 === 0) c.fillText(String(i * 5), 0, -118); c.restore(); }
      c.beginPath(); c.arc(0, 0, 40, 0, 7); c.fillStyle = '#2a332e'; c.fill(); c.fillStyle = '#cfd2c2'; c.fillRect(-6, -40, 12, 30);
      c.restore();
      // pil øverst
      c.fillStyle = P.red; c.beginPath(); c.moveTo(540, 900); c.lineTo(528, 876); c.lineTo(552, 876); c.closePath(); c.fill();
      // fart-streger på "gunnin'"
      const gk = after(t, gT - .05, .1) * (1 - after(t, sT, .2)); if (gk > 0) { c.save(); c.strokeStyle = P.ink; c.lineWidth = 2; c.globalAlpha = gk * .8;
        for (let i = 0; i < 18; i++) { const y = 720 + i * 46, x = 100 + pmod(t * 2600 + i * 173, 1100); c.beginPath(); c.moveTo(x, y); c.lineTo(x - 180, y); c.stroke(); } c.restore(); }
    },
  });
  HITS.push([gT, .4], [sT, .9]);
}

// ---------- S11 · "Started with a dollar / then I turn that sh*t to eight" – nummerværket ----------
{
  const T0 = at(13, 'started'), dT = at(13, 'dollar'), eT = at(13, 'eight');
  const digit = t => { const k = eio((t - eT + .3) / .4); return 1 + 7 * k; };       // 1 -> 8 (rulle)
  const nFan = t => Math.round(1 + 7 * eout((t - eT + .05) / .45));
  SC.push({
    t0: T0, trans: { type: 'press', d: .5 }, cam: t => ({ x: 540, y: 1100, z: 1.08 + (t - T0) * .03 + .05 * pulse(t, eT, .5) }),
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      sky(c, VW, '#e9e8d7', '#c4c8b5');
      ell(c, 540, 1110, 410, 410, rgrad(c, 540, 1110, 40, 410, [[0, '#f0eedf'], [.7, '#c9cbb8'], [1, '#98a091']]));
      // sedler i vifte (1 -> 8) bag tælleværket
      const n = nFan(t);
      for (let i = 0; i < n; i++) { const a = (i - (n - 1) / 2) * .32; c.save(); c.translate(540, 1300); c.rotate(a); c.translate(0, -300);
        rrect(c, -95, -150, 190, 300, 8); c.fillStyle = lgrad(c, -95, 0, 95, 0, [[0, '#d4d8c3'], [1, '#a7b09c']]); c.fill(); c.restore(); }
      // tælleværkets hus (messing -> brun blæk)
      rrect(c, 330, 1010, 420, 260, 30); c.fillStyle = lgrad(c, 0, 1010, 0, 1270, [[0, '#d8bf8f'], [.5, '#a98656'], [1, '#6d5233']]); c.fill();
      rrect(c, 400, 1040, 280, 200, 14); c.fillStyle = '#2a2a22'; c.fill();
      c.fillStyle = lgrad(c, 0, 1040, 0, 1240, [[0, '#55554a'], [.45, '#f1efe0'], [.55, '#f1efe0'], [1, '#55554a']]); c.fillRect(410, 1046, 260, 188);
      c.restore();
    },
    lines: () => ({ px: 6, amp: 3, lam: 40, hatch: .25 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'ONE TO EIGHT', sub: 'Numbering Series', num: String(Math.round(digit(t)) === 8 ? 8 : 1), micro: 'STARTED WITH A DOLLAR · ' });
      const n = nFan(t);
      for (let i = 0; i < n; i++) { const a = (i - (n - 1) / 2) * .32; c.save(); c.translate(540, 1300); c.rotate(a); c.translate(0, -300);
        c.strokeStyle = P.ink; c.lineWidth = 1.3; rrect(c, -95, -150, 190, 300, 8); c.stroke(); rrect(c, -84, -139, 168, 278, 5); c.stroke();
        c.fillStyle = P.ink; c.font = '900 34px Cinzel'; c.textAlign = 'center'; c.fillText('1', -60, -104); c.restore(); }
      // rullende ciffer i vinduet
      const d = digit(t); c.save(); c.beginPath(); c.rect(410, 1046, 260, 188); c.clip();
      for (let k = Math.floor(d) - 1; k <= Math.floor(d) + 1; k++) { if (k < 0 || k > 9) continue; const y = 1222 - (k - d) * 190;
        drawEngravedText(c, String(k), 540, y, 190, { font: '900 190px Cinzel', col: k === 8 ? shiftInk(after(t, eT, .6)) : P.ink }); }
      c.restore();
      c.strokeStyle = '#2a2a22'; c.lineWidth = 3; rrect(c, 330, 1010, 420, 260, 30); c.stroke();
      c.fillStyle = P.ink; c.font = '700 16px Cinzel'; c.textAlign = 'center'; if ('letterSpacing' in c) c.letterSpacing = '4px'; c.fillText('NORTHSIDE NUMBERING CO.', 540, 1296);
      sparkle(c, 640, 1060, 70, pulse(t, eT + .1, .5));
    },
  });
  HITS.push([dT, .4], [eT, .9]);
}

// ---------- S12 · "And I pray I see a hundred / before I see 'em pearly gates" ----------
{
  const T0 = at(14, 'and'), pT = at(14, 'pray'), hT = at(14, 'hundred'), plT = at(14, 'pearly'), gT = at(14, 'gates');
  const gate = t => eio((t - plT + .05) / .45), open = t => eout((t - gT) / .5);
  SC.push({
    t0: T0, trans: { type: 'dive', d: .55, x: 540, y: 1140 }, cam: t => ({ x: 540, y: 1100 - (t - T0) * 18, z: 1.1 + (t - T0) * .03 }),
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      sky(c, VW, '#f6f3e2', '#c7cbb9');
      const pk = after(t, pT - .1, .4);
      c.fillStyle = rgrad(c, 540, 700, 10, 700, [[0, `rgba(253,250,232,${pk})`], [1, 'rgba(253,250,232,0)']]); c.fillRect(VW.x, VW.y, VW.w, VW.h);
      for (let i = 0; i < 12; i++) { const x = VW.x + i * 82 + Math.sin(t * .5 + i) * 10; ell(c, x, 1440 + rr(i, -30, 30), 120, 60, rgrad(c, x, 1420, 10, 130, [[0, '#f4f2e6'], [.7, '#c3c7b6'], [1, 'rgba(160,168,150,0)']])); }
      // lys bag porten når den åbner
      const o = open(t); if (o > 0) { ell(c, 540, 1150, 360 * o + 40, 360, rgrad(c, 540, 1150, 10, 380, [[0, `rgba(255,253,240,${o})`], [.6, `rgba(255,252,236,${o * .8})`], [1, 'rgba(255,252,236,0)']])); }
      c.restore();
    },
    lines: () => ({ px: 6, amp: 3, lam: 40, hatch: .25 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'PEARLY GATES', sub: 'Heaven Series', micro: 'AND I PRAY I SEE A HUNDRED · ' });
      const pk = after(t, pT - .1, .4); glory(c, 540, 650, 80, 700, 56, { col: P.ink, lw: 1, a: pk * .55, rot: t * .03 });
      const hk = after(t, hT - .03, .14), g = gate(t), o = open(t);
      // 100 -> 1 bliver søjle, 00 bliver to buede porte
      if (hk > 0 && g < 1) { c.save(); c.globalAlpha = hk * (1 - g); c.translate(540, 1130); const sc = 1 + .15 * (1 - eout(hk)); c.scale(sc, sc);
        drawEngravedText(c, '100', 0, 120, 340, { font: '900 340px Cinzel', col: P.ink }); c.restore(); }
      if (g > 0) { c.save(); c.globalAlpha = g; c.strokeStyle = P.ink; c.lineCap = 'round';
        for (const side of [-1, 1]) { // to portfløje hængslet ude i siderne, der svinger op mod beskueren
          const hx = 540 + side * 300, w = 290 * (1 - o * .75);
          c.save(); c.translate(hx, 0); c.scale(-side, 1);
          c.lineWidth = 7; c.beginPath(); c.moveTo(0, 1380); c.lineTo(0, 990); c.stroke();
          c.lineWidth = 3.4; c.beginPath(); c.moveTo(0, 1010); c.quadraticCurveTo(w * .55, 930 + o * 30, w, 900 + o * 60); c.lineTo(w, 1380); c.stroke();
          for (let k = 1; k < 8; k++) { const x = k / 8 * w, top = 1010 - (k / 8) * (110 - o * 60) - Math.sin(k / 8 * Math.PI) * 14; c.lineWidth = 2.2; c.beginPath(); c.moveTo(x, 1380); c.lineTo(x, top); c.stroke();
            c.beginPath(); c.arc(x, top - 12, 7, 0, 7); c.fillStyle = '#f7f4ea'; c.fill(); c.lineWidth = 1.5; c.stroke(); }
          for (const y of [1130, 1260]) { c.lineWidth = 2.6; c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); for (let k = 0; k < 4; k++) { c.beginPath(); c.arc(w * .14 + k * w * .24, y, Math.max(2, 18 * (1 - o * .5)), 0, 7); c.stroke(); } }
          c.restore(); }
        // perle-bue over porten + søjlen (1)
        for (let k = 0; k <= 24; k++) { const a = Math.PI + k / 24 * Math.PI, x = 540 + Math.cos(a) * 330, y = 1000 + Math.sin(a) * 170; c.fillStyle = '#f9f7ef'; c.beginPath(); c.arc(x, y, 11, 0, 7); c.fill(); c.lineWidth = 1.4; c.stroke();
          sparkle(c, x - 3, y - 3, 10, .7 * pulse(t, gT + k * .02, .4)); }
        c.restore(); }
    },
  });
  HITS.push([hT, .6], [gT, .7]);
}

// ---------- S13 · "All this ice up on my, boy, / I should have bought some skates" ----------
{
  const T0 = at(15, 'all'), iT = at(15, 'ice'), sT = at(15, 'skates');
  const skX = t => lerp(-200, 1250, eio((t - sT + .5) / 1.3));
  // frostkrystal: forgrenede linjer fra et punkt
  function frost(c, x, y, a0, L, depth, k, seed) {
    if (depth < 0 || k <= 0) return; const l = L * clamp(k * 1.4); const x2 = x + Math.cos(a0) * l, y2 = y + Math.sin(a0) * l;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x2, y2); c.stroke();
    for (let i = 1; i <= 3; i++) { const u = i / 4; if (k * 1.4 < u) break; const bx = x + Math.cos(a0) * L * u, by = y + Math.sin(a0) * L * u;
      for (const s of [-1, 1]) frost(c, bx, by, a0 + s * (.9 + rnd(seed + i) * .3), L * .38, depth - 1, (k - u * .5) * 1.2, seed * 3 + i + s); }
  }
  SC.push({
    t0: T0, trans: { type: 'flip', d: .5 }, cam: t => ({ x: 540, y: 1110, z: 1.1 + (t - T0) * .03 }),
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      sky(c, VW, '#e8e8dc', '#bfc6bd');
      poly(c, [[VW.x, 1080], [300, 960], [560, 1060], [800, 940], [VW.x + VW.w, 1040], [VW.x + VW.w, 1200], [VW.x, 1200]], lgrad(c, 0, 940, 0, 1200, [[0, '#f2f2ea'], [1, '#c7ccc1']])); // sneklædte bakker
      for (let i = 0; i < 9; i++) { const x = 130 + i * 100, h = rr(i * 4, 90, 170); poly(c, [[x, 1180 - h], [x + 36, 1180], [x - 36, 1180]], '#3b4741'); }          // grantræer
      ell(c, 540, 1360, 470, 160, lgrad(c, 0, 1200, 0, 1520, [[0, '#f3f4ec'], [.5, '#cfd6cf'], [1, '#a8b2a9']]));                                            // isen
      c.restore();
    },
    lines: () => ({ px: 6, amp: 2.5, lam: 50, hatch: .25 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'ON ICE', sub: 'Winter Series', micro: 'ALL THIS ICE · ' });
      // frost vokser ind fra hjørnerne på "ice"
      const fk = after(t, iT - .05, .9);
      if (fk > 0) { c.save(); c.strokeStyle = 'rgba(58,110,165,.85)'; c.lineWidth = 1.4;
        for (const [x, y, a] of [[VW.x, VW.y, .8], [VW.x + VW.w, VW.y, 2.35], [VW.x, VW.y + VW.h, -.8], [VW.x + VW.w, VW.y + VW.h, -2.35], [540, VW.y, 1.57]]) for (let j = 0; j < 3; j++) frost(c, x, y, a + (j - 1) * .35, 260, 3, fk - j * .1, x + y + j);
        c.restore();
        for (let i = 0; i < 9; i++) sparkle(c, rr(i * 5, 140, 940), rr(i * 7, 700, 1500), 40, .9 * pulse(t, iT + i * .08, .6), '#ffffff'); }
      // skøjtens spor + skøjten
      const X = skX(t);
      if (X > -150) { c.save(); c.strokeStyle = 'rgba(30,45,40,.7)'; c.lineWidth = 2; c.beginPath();
        for (let x = -100; x < Math.min(X, 1100); x += 8) { const y = 1380 + Math.sin(x / 140) * 40; x === -100 ? c.moveTo(x, y) : c.lineTo(x, y); } c.stroke();
        const y = 1380 + Math.sin(X / 140) * 40; c.translate(X, y - 10); c.rotate(Math.cos(X / 140) * .15); c.scale(1.7, 1.7);
        c.beginPath(); c.moveTo(-70, 0); c.lineTo(-74, -120); c.quadraticCurveTo(-66, -152, -24, -150); c.lineTo(12, -150); c.lineTo(16, -74); c.quadraticCurveTo(72, -64, 82, -24); c.lineTo(84, 0); c.closePath();
        c.fillStyle = lgrad(c, -70, 0, 84, 0, [[0, '#cfd0c2'], [.4, '#f7f6ee'], [1, '#bfc2b4']]); c.fill(); c.strokeStyle = '#1d2320'; c.lineWidth = 2.4; c.stroke();
        c.strokeStyle = '#1d2320'; c.lineWidth = 1.4; for (let k = 0; k < 7; k++) { c.beginPath(); c.moveTo(-8, -140 + k * 12); c.lineTo(16, -134 + k * 12); c.moveTo(16, -140 + k * 12); c.lineTo(-8, -134 + k * 12); c.stroke(); }
        c.fillStyle = '#4b3a2a'; c.fillRect(-74, -8, 158, 10);                                                    // sål
        c.strokeStyle = '#1d2320'; c.lineWidth = 2; for (const sx of [-56, 58]) { c.beginPath(); c.moveTo(sx, 2); c.lineTo(sx - 4, 22); c.lineTo(sx + 8, 22); c.closePath(); c.stroke(); }
        c.beginPath(); c.moveTo(-96, 24); c.lineTo(84, 24); c.quadraticCurveTo(118, 22, 112, 0); c.lineTo(104, 8); c.lineTo(96, 0); c.stroke();   // klinge + tå-tak
        c.fillStyle = '#e1e4da'; c.fillRect(-96, 21, 180, 5);
        sparkle(c, 80, 8, 40, .9); c.restore(); }
    },
  });
  HITS.push([iT, .5], [sT, .5]);
}

// ---------- S14 · "Quarter milli', / I might put a tat' up on my face" ----------
const TAT = { x: 600, y: 1010 };
{
  const T0 = at(16, 'quarter'), qT = at(16, 'quarter'), mT = at(16, 'milli'), tT = at(16, 'tat'), fT = at(16, 'face');
  const count = t => Math.round(250000 * eio((t - qT + .1) / (mT - qT + .4)) / 1000) * 1000;
  const cam = t => { const k = eio((t - mT - .3) / 1.1); return { x: lerp(540, TAT.x - 30, k), y: lerp(960, TAT.y - 40, k), z: lerp(1.15, 2.9, k) + (t - T0) * .02 }; };
  SC.push({
    t0: T0, trans: { type: 'press', d: .45 }, cam,
    tone: (c, t) => { noteTone(c, t, { lens: c2 => lensDetail(c2, 99) }); },
    lines: (t, lt, cam) => ({ px: 6.2 * (1 + .32 * Math.log2(Math.max(1, cam.z))), sW: 6.6, amp: 3, lam: 40, bow: .00035, bx: 540, hatch: .24, tmin: .07, tmax: .9, hi: .975 }),
    over: (c, t) => {
      noteOver(c, t);
      // tatoveringen tegnes ind under øjet: en lille stjerne og "NS"
      const k = after(t, tT - .05, .5);
      if (k > 0) { c.save(); c.translate(TAT.x, TAT.y); c.strokeStyle = '#0f1f19'; c.lineWidth = 1.4; c.lineJoin = 'round'; c.beginPath();
        const pts = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i / 10 * Math.PI * 2, r = i % 2 ? 4.5 : 11; pts.push([Math.cos(a) * r, Math.sin(a) * r]); } pts.push(pts[0]);
        const n = Math.floor(pts.length * k); pts.slice(0, Math.max(1, n)).forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
        if (k > .6) { c.globalAlpha = (k - .6) / .4; c.font = '700 9px Cinzel'; c.fillStyle = '#0f1f19'; c.fillText('NS', 14, 6); }
        const sp = pulse(t, tT, .4); if (sp > 0) sparkle(c, 0, 0, 22, sp); c.restore(); }
    },
    screen: (c, t) => {
      // tælleren: 0 -> 250,000 i graverede tal over sedlen
      const a = after(t, qT - .1, .15) * (1 - after(t, mT + .55, .3)); if (a <= 0) return;
      const n = count(t).toLocaleString('en-US');
      c.save(); c.globalAlpha = a; c.fillStyle = 'rgba(241,239,222,.9)'; rrect(c, 120, 1050, 840, 230, 24); c.fill(); c.strokeStyle = P.ink; c.lineWidth = 3; rrect(c, 120, 1050, 840, 230, 24); c.stroke();
      drawEngravedText(c, n, 540, 1222, 150, { font: '900 150px Cinzel', col: shiftInk(count(t) / 250000) }); c.restore();
    },
  });
  HITS.push([mT, .7], [tT, .5]);
}

// ---------- S15 · "Order me some Henny / while my h*e was on a chase" ----------
{
  const T0 = at(17, 'order'), hT = at(17, 'henny'), cT = at(17, 'chase');
  const pour = t => eio((t - hT + .1) / .9);
  const flyX = t => ein((t - cT + .1) / .6);
  SC.push({
    t0: T0, trans: { type: 'dive', d: .55, x: 600, y: 1010 }, cam: t => ({ x: 540 + 140 * eio((t - cT + .1) / .5), y: 1120, z: 1.12 + (t - T0) * .03 }),
    tone: (c, t) => {
      platePaper(c); c.save(); vClip(c); c.clip();
      c.fillStyle = lgrad(c, 0, VW.y, 0, VW.y + VW.h, [[0, '#4d5a52'], [.6, '#2d3832'], [1, '#1f2823']]); c.fillRect(VW.x, VW.y, VW.w, VW.h);
      for (let i = 0; i < 7; i++) { ell(c, 180 + i * 120, 800, 30, 30, 'rgba(250,240,200,.35)'); }                  // bar-lys i baggrunden
      c.fillStyle = lgrad(c, 0, 1330, 0, 1560, [[0, '#a9876a'], [.1, '#6e5238'], [1, '#3a2a1c']]); c.fillRect(VW.x, 1330, VW.w, 230);   // bardisk (brun)
      // flasken (generisk karaffel) – kun tekst, intet logo
      c.save(); c.translate(380, 1330);
      c.beginPath(); c.moveTo(-30, -420); c.lineTo(30, -420); c.lineTo(32, -330); c.quadraticCurveTo(140, -290, 140, -150); c.lineTo(140, 0); c.lineTo(-140, 0); c.lineTo(-140, -150); c.quadraticCurveTo(-140, -290, -32, -330); c.closePath();
      c.fillStyle = lgrad(c, -140, 0, 140, 0, [[0, '#3c2614'], [.3, '#b9874e'], [.45, '#e7c48d'], [.7, '#8a5a2e'], [1, '#2c1b0e']]); c.fill();
      box(c, -110, -210, 220, 120, '#efe6cc');
      c.restore();
      // glasset (cognac-glas) med væske der stiger
      c.save(); c.translate(690, 1330); const lv = pour(t);
      c.beginPath(); c.moveTo(-90, -230); c.quadraticCurveTo(-130, -120, -70, -60); c.quadraticCurveTo(0, -30, 70, -60); c.quadraticCurveTo(130, -120, 90, -230); c.closePath();
      c.fillStyle = 'rgba(225,230,218,.55)'; c.fill();
      if (lv > 0) { c.save(); c.clip(); c.fillStyle = lgrad(c, -100, 0, 100, 0, [[0, '#5a3618'], [.4, '#c68a46'], [1, '#4a2c12']]); c.fillRect(-140, -60 - 90 * lv, 280, 120); c.restore(); }
      box(c, -6, -60, 12, 56, '#c9cdc0'); ell(c, 0, -4, 60, 10, '#c9cdc0');
      c.restore();
      // sedlen på disken der flyver væk på "chase"
      const f = flyX(t); c.save(); c.translate(560 + f * 700, 1400 - f * 300); c.rotate(-.2 + f * 2.5); rrect(c, -90, -40, 180, 80, 6); c.fillStyle = '#d7dcc6'; c.fill(); c.restore();
      c.restore();
    },
    lines: () => ({ px: 6, amp: 3, lam: 40, hatch: .27 }),
    over: (c, t) => {
      plateOver(c, t, { title: 'ON A CHASE', sub: 'Night Series', micro: 'ORDER ME SOME HENNY · ' });
      c.save(); c.translate(380, 1330); c.fillStyle = P.brown; c.textAlign = 'center'; c.font = '900 40px Cinzel'; if ('letterSpacing' in c) c.letterSpacing = '4px'; c.fillText('HENNY', 0, -150);
      c.font = '400 22px Pinyon'; if ('letterSpacing' in c) c.letterSpacing = '0px'; c.fillText('fine cognac', 0, -118); c.strokeStyle = P.brown; c.lineWidth = 1.2; c.strokeRect(-104, -204, 208, 108); c.restore();
      // hældning: en tynd stråle fra flasken
      const pk = pulse(t, hT + .1, .9); if (pk > 0) { c.save(); c.strokeStyle = `rgba(170,110,50,${pk})`; c.lineWidth = 6; c.beginPath(); c.moveTo(420, 905); c.quadraticCurveTo(640, 860, 690, 1170); c.stroke(); c.restore(); }
      const f = flyX(t); c.save(); c.translate(560 + f * 700, 1400 - f * 300); c.rotate(-.2 + f * 2.5); c.strokeStyle = P.ink; c.lineWidth = 1.4; rrect(c, -90, -40, 180, 80, 6); c.stroke(); rrect(c, -82, -32, 164, 64, 4); c.stroke();
      c.fillStyle = P.ink; c.font = '900 30px Cinzel'; c.textAlign = 'center'; c.fillText('100', 0, 11); c.restore();
      // fart-streger når den jages
      if (f > 0 && f < 1) { c.save(); c.strokeStyle = P.ink; c.globalAlpha = .7 * (1 - f); c.lineWidth = 2; for (let i = 0; i < 8; i++) { const x = 560 + f * 700 - 120 - i * 20, y = 1400 - f * 300 + (i - 4) * 14; c.beginPath(); c.moveTo(x, y); c.lineTo(x - 160, y + 60); c.stroke(); } c.restore(); }
    },
  });
  HITS.push([cT, .6]);
}

// ---------- S16 · "She had me confused, / I wish I knew these n*ggas fake / But for now" -> tilbage til åbningen ----------
// moiré på "confused", UV-lampe (falskneri-test) på "fake", og så lander kameraet PRÆCIS i åbningsbilledet (loop).
{
  const T0 = at(18, 'she'), cT = at(18, 'confused'), fT = at(18, 'fake'), bT = at(19, 'but');
  const uvK = t => after(t, fT - .12, .35) * (1 - after(t, bT + .35, .6));
  const uvR = t => 300 + 1300 * eout((t - fT + .12) / .55);                        // lampens kegle vokser ud fra midten
  const cam = t => {
    const k = eio((t - bT + .1) / (TOTAL - bT + .1));                                // glider ind i CAM0 med nul fart
    const zA = 1.5 - .25 * eio((t - T0) / 2.2);
    return { x: lerp(560, CAM0.x, k), y: lerp(1000, CAM0.y, k), z: lerp(zA, CAM0.z, k) };
  };
  SC.push({
    t0: T0, trans: { type: 'flip', d: .5 }, cam,
    tone: (c, t) => { noteTone(c, t, { lens: c2 => lensDetail(c2, t - TOTAL) }); },
    lines: (t, lt, cam) => {
      const u = uvK(t), R = uvR(t);
      return { px: 6.2 * (1 + .32 * Math.log2(Math.max(1, cam.z))), sW: 6.6, amp: 3, lam: 40, bow: .00035, bx: 540, hatch: .24, tmin: .07, tmax: .9, hi: .975,
        uv: u > 0 ? (x, y) => { const d = Math.hypot(x - 540, y - 900); return u * clamp((R - d) / 220); } : null };
    },
    over: (c, t, lt, cam) => {
      // titlen glimter (farveskift) når lyset vender tilbage = titlen i verdenen
      const g = after(t, bT + .2, 1.2), sh = .15 + .7 * Math.sin(g * Math.PI);
      noteOver(c, t, { titleShift: sh });
      if (g > 0 && g < 1) { c.save(); c.globalCompositeOperation = 'lighter'; const gx = 120 + g * 840; const gg = c.createLinearGradient(gx - 90, 0, gx + 90, 0);
        gg.addColorStop(0, 'rgba(255,240,200,0)'); gg.addColorStop(.5, 'rgba(255,236,190,.55)'); gg.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = gg; c.fillRect(120, 1340, 840, 80); c.restore(); }
      // moiré: to store guilloche-rosetter drejer mod hinanden (forvirring)
      const m = after(t, cT - .15, .2) * (1 - after(t, fT - .35, .25));
      if (m > 0) { const sp = 1 + 3 * pulse(t, cT, .8); c.save(); c.globalAlpha = m * .75;
        rosette(c, 540, 905, 470, { n: 30, m: 20, r0: 40, lw: 1.1, rot: (t - T0) * .5 * sp, ring: false });
        rosette(c, 560, 925, 470, { n: 30, m: 21, r0: 40, lw: 1.1, rot: -(t - T0) * .6 * sp, ring: false }); c.restore(); }
      // UV: fluorescerende fibre, glødende 100 og skjult tekst i portrættet
      const u = uvK(t);
      if (u > 0) { const R = uvR(t); c.save(); c.globalCompositeOperation = 'lighter';
        for (let i = 0; i < 160; i++) { const x = rr(i * 3.7, 90, 990), y = rr(i * 5.3, 110, 1810), d = Math.hypot(x - 540, y - 900); const a = u * clamp((R - d) / 220); if (a <= 0) continue;
          const L = rr(i * 1.9, 8, 20), a0 = rr(i * 2.3, 0, 6.28); c.strokeStyle = i % 3 ? `rgba(184,255,90,${a})` : `rgba(255,90,120,${a})`; c.lineWidth = 1.6;
          c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + Math.cos(a0 + 1) * L * .6, y + Math.sin(a0 + 1) * L * .6, x + Math.cos(a0) * L, y + Math.sin(a0) * L); c.stroke(); }
        const ga = u * clamp((R - 200) / 220);
        c.shadowColor = 'rgba(184,255,90,.9)'; c.shadowBlur = 24; c.globalAlpha = ga;
        c.font = '900 120px Cinzel'; c.textAlign = 'center'; c.fillStyle = 'rgba(184,255,90,.85)'; c.fillText('100', 860, 300);
        c.font = '900 64px Cinzel'; c.fillStyle = 'rgba(200,107,255,.9)'; if ('letterSpacing' in c) c.letterSpacing = '14px'; c.fillText('REAL ONE', 540, 1232);
        c.fillStyle = 'rgba(184,255,90,.9)'; c.fillRect(300, 120, 12, 1690);
        c.restore(); }
    },
    screen: (c, t) => {
      // lampens violette skær
      const u = uvK(t); if (u <= 0) return; c.save(); c.globalCompositeOperation = 'lighter'; c.globalAlpha = u * .25;
      c.fillStyle = rgrad(c, 540, 900, 50, uvR(t), [[0, 'rgba(140,60,255,.7)'], [1, 'rgba(140,60,255,0)']]); c.fillRect(0, 0, W, H); c.restore();
    },
  });
  HITS.push([cT, .4], [fT, .8]);
  TEXT_OPT[18] = { y: 260 }; TEXT_OPT[19] = { y: 260, ks: 1.15 };
}

// ---------- OUTRO-rækker (efter titlen glimter på sedlen) ----------
function drawOutro(c, t) {
  const t0 = at(19, 'but') + .35; if (t < t0) return;
  c.save(); scrT(c);
  const pa = after(t, t0, .4);
  c.globalAlpha = pa * .86; c.fillStyle = '#0f1f19'; rrect(c, 110, 1455, 860, 395, 26); c.fill();
  c.globalAlpha = pa; c.strokeStyle = 'rgba(201,164,74,.8)'; c.lineWidth = 1.5; rrect(c, 122, 1467, 836, 371, 20); c.stroke();
  c.textAlign = 'center'; c.textBaseline = 'alphabetic';
  const ap = after(t, t0 + .15, .3); c.globalAlpha = ap; c.fillStyle = '#efe7c9'; c.font = '900 50px Cinzel'; if ('letterSpacing' in c) c.letterSpacing = '6px';
  c.fillText('NORTHSIDEBENJI', 540, 1532); c.font = '400 44px Pinyon'; if ('letterSpacing' in c) c.letterSpacing = '0px'; c.fillStyle = '#d8b46a'; c.fillText('Left Hollywood', 540, 1578);
  const rows = [['♥', 'LIKE', 'hvis den ramte'], ['✓', 'FØLG', 'for mere'], ['\u{1F4AC}', 'SKRIV', 'hvad du synes']];
  rows.forEach(([ic, w, s], i) => { const k = after(t, t0 + .55 + i * .35, .25); if (k <= 0) return; const y = 1652 + i * 62;
    c.globalAlpha = k; c.save(); c.translate((1 - eout(k)) * 40, 0);
    c.font = '700 40px TTS'; c.textAlign = 'right'; c.fillStyle = i === 0 ? '#e0646a' : '#efe7c9'; c.fillText(ic, 330, y);
    c.font = '900 40px Cinzel'; c.textAlign = 'left'; c.fillStyle = '#efe7c9'; if ('letterSpacing' in c) c.letterSpacing = '4px'; c.fillText(w, 352, y);
    const ww = c.measureText(w).width; c.font = '400 50px Pinyon'; if ('letterSpacing' in c) c.letterSpacing = '0px'; c.fillStyle = '#d8b46a'; c.fillText(s, 352 + ww + 22, y + 2); c.restore(); });
  const ok = after(t, t0 + 1.7, .3); if (ok > 0) { c.globalAlpha = ok; c.font = '400 46px Pinyon'; c.fillStyle = '#efe7c9'; c.textAlign = 'center'; c.fillText('og ønsk det næste nummer', 540, 1822); }
  c.restore();
}
