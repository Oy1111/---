// ============ Scenerne · hver scene: draw(c,t,lt) i verdens-enheder (1080x1920) ============
const ASSETS = { cover: 'assets/cover_clean.jpg', coverOrig: 'assets/cover.jpg', daveC: 'assets/dave_close.png', daveW: 'assets/dave_walk.png' };
const HITS = []; // [tid, styrke] kamera-ryk
let coverSoft;
function tintImg(img, col, a, mode = 'multiply') {
  const cv2 = mk(img.width, img.height), c = cv2.getContext('2d'); c.drawImage(img, 0, 0);
  c.globalCompositeOperation = mode; c.fillStyle = hexA(col, a); c.fillRect(0, 0, img.width, img.height);
  c.globalCompositeOperation = 'destination-in'; c.drawImage(img, 0, 0); return cv2;
}
function prepScenes() {
  IMG.daveWdark = tintImg(IMG.daveW, '#6a4a30', .85); IMG.daveCdark = tintImg(IMG.daveC, '#8a6440', .6);
  // coveret med fjeret kant (så det går i ét med den malede røg)
  coverSoft = mk(600, 600); const c = coverSoft.getContext('2d');
  c.drawImage(IMG.cover, 0, 0, 600, 600); c.globalCompositeOperation = 'destination-in';
  const g = c.createRadialGradient(300, 300, 170, 300, 300, 300); g.addColorStop(0, '#000'); g.addColorStop(1, 'rgba(0,0,0,0)');
  c.fillStyle = g; c.fillRect(0, 0, 600, 600);
  HITS.push([at(0, 'started'), .5], [at(9, 'red'), .8], [at(15, 'bless'), .7], [at(16, 'fallin'), .5], [at(22, 'love'), .6]);
}
function cam(c, cx, cy, z, rot = 0) { c.translate(540, 960); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy); }
function heartPath(c, x, y, s) {
  c.beginPath(); c.moveTo(x, y + s * .35);
  c.bezierCurveTo(x - s * .1, y + s * .2, x - s * .55, y + s * .05, x - s * .5, y - s * .25);
  c.bezierCurveTo(x - s * .45, y - s * .55, x - s * .05, y - s * .55, x, y - s * .25);
  c.bezierCurveTo(x + s * .05, y - s * .55, x + s * .45, y - s * .55, x + s * .5, y - s * .25);
  c.bezierCurveTo(x + s * .55, y + s * .05, x + s * .1, y + s * .2, x, y + s * .35); c.closePath();
}

// ---------------- coverets himmel (fælles for S0 og finalen S14 -> sømløst loop) ----------------
// z/cy = kamera; o: {pk (glød-puls), haloA, hs (glorie-skala), coverA, cs (cover-skala), tp (gnist-ord), under(c)}
function coverSky(c, t, z, cy, o = {}) {
  c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#2a2214'], [.5, '#4a3d22'], [1, '#1e180e']]); c.fillRect(0, 0, W, H);
  cam(c, 540, cy, z);
  smokeField(c, t, -200, -100, 1480, 2100, [P.ochre, P.bronze, P.olive, P.deep], 30, 4);
  if (o.under) o.under(c);
  const pk = o.pk || 0, cs = 1260 * (o.cs ?? 1), ca = o.coverA ?? 1;
  if (ca > 0) { c.save(); c.globalAlpha = ca; c.drawImage(coverSoft, 540 - cs / 2, 960 - cs / 2, cs, cs); c.restore(); }
  glow(c, 540, 980, 200 + pk * 160, '#fff6d8', (.08 + pk * .22) * ca);
  // glorie-ringen (videoens gennemgående motiv)
  const ha = o.haloA ?? .25, hs = o.hs ?? 1;
  if (ha > 0) { c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = hexA('#fff1c0', ha); c.lineWidth = 10;
    c.beginPath(); c.ellipse(540, 985, (150 + pk * 20) * hs, (205 + pk * 24) * hs, 0, 0, 7); c.stroke(); c.restore(); }
  // vingerne gnistrer
  if (o.tp != null) for (let i = 0; i < 40; i++) { const side = i % 2 ? 1 : -1, u = rnd(i * 3.3); const x = 540 + side * (120 + u * 300), y = 900 - u * 380 + rnd(i * 5.1) * 120 + pmod(t * 60 * rnd(i), 90);
    const a = after(t, o.tp - .2 + rnd(i) * .5, .3) * (.4 + .6 * Math.sin(t * 6 + i) ** 2); glow(c, x, y, 26, '#ffe7a0', a * .6); }
}
function coverSkyOver(c, t, n) { rain(c, t, { n, alpha: .9, ang: .1 }); motes(c, t, 50, [0, 300, W, 1500], '255,236,180', .7); }

// ---------------- S0 · COVERET (Let's get the party started) ----------------
const S0 = {
  t0: 0, draw(c, t, lt) {
    const tp = at(0, 'party'), ts = at(0, 'started');
    const pk = pulse(t, tp, .8) * .6 + after(t, ts, .6) * .9;
    coverSky(c, t, .92 + eio(lt / 2.2) * .38, 1000, { pk, haloA: .25 + after(t, ts, .4) * .55, tp });
  },
  over(c, t, lt) { coverSkyOver(c, t, Math.round(40 + 160 * after(t, .3, 1.4))); },
  bloom: .28, bloomThr: .72, detail: () => [[300, 650, 480, 700]]
};

// ---------------- S1 · BAREN (See you at the bar … your heart was scarrin') ----------------
function barRoom(c, t, lampOn) {
  c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#140e08'], [.45, '#3a2a16'], [1, '#140e08']]); c.fillRect(-300, -200, 1700, 2400);
  // regnvåde vindue til venstre med by-bokeh
  c.fillStyle = vgrad(c, 0, 560, 0, 1200, [[0, '#26302f'], [1, '#4b4a3a']]); c.fillRect(-140, 560, 400, 640);
  for (let i = 0; i < 24; i++) { const x = -120 + rnd(i * 2.7) * 370, y = 590 + rnd(i * 4.1) * 580; glow(c, x, y, rr(i, 18, 46), i % 4 ? '#ffd27a' : '#ff8a5a', .5); }
  for (let i = 0; i < 14; i++) { const x = -120 + rnd(i * 9.1) * 370, y0 = 560 + ((rnd(i * 3.3) * 640 + t * 90 * (.5 + rnd(i))) % 640); c.fillStyle = hexA('#e8e0c0', .35); c.fillRect(x, y0, 4, 40); }
  c.strokeStyle = '#100a05'; c.lineWidth = 24; c.strokeRect(-140, 560, 400, 640); c.beginPath(); c.moveTo(60, 560); c.lineTo(60, 1200); c.stroke();
  // flaskehylder med modlys
  for (let r = 0; r < 3; r++) {
    const y = 640 + r * 170; c.fillStyle = '#1e150b'; c.fillRect(300, y + 112, 1000, 16);
    for (let i = 0; i < 12; i++) {
      const x = 330 + i * 64 + rnd(i + r * 20) * 12, h = rr(i * 3 + r, 70, 112), col = ['#6e5220', '#8f6326', '#4a5228', '#7a3a1c', '#b8934a'][(i + r) % 5];
      c.fillStyle = col; c.fillRect(x, y + 112 - h, 30, h); c.fillRect(x + 10, y + 112 - h - 28, 10, 30);
      glow(c, x + 15, y + 112 - h * .5, 30, '#ffcf73', .22);
    }
  }
  glow(c, 760, 860, 420, '#e7b45a', .25);
  // pendellamper (den midterste tænder på BAR)
  [[330, 0], [700, 1], [1040, 2]].forEach(([x, i]) => {
    c.strokeStyle = '#0d0905'; c.lineWidth = 5; c.beginPath(); c.moveTo(x, -100); c.lineTo(x, 470); c.stroke();
    c.fillStyle = '#2a1d0e'; c.beginPath(); c.moveTo(x - 62, 522); c.lineTo(x + 62, 522); c.lineTo(x + 24, 465); c.lineTo(x - 24, 465); c.closePath(); c.fill();
    const on = i === 1 ? lampOn : .55;
    glow(c, x, 532, 100, '#fff1c4', .85 * on);
    const g = c.createLinearGradient(0, 522, 0, 1300); g.addColorStop(0, hexA('#ffdf9a', .3 * on)); g.addColorStop(1, hexA('#ffdf9a', 0));
    c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.beginPath(); c.moveTo(x - 52, 522); c.lineTo(x + 52, 522); c.lineTo(x + 270, 1300); c.lineTo(x - 270, 1300); c.closePath(); c.fill(); c.restore();
  });
  // bardisk: lakeret top (refleks) + front ned til gulvet
  c.fillStyle = vgrad(c, 0, 1130, 0, 1178, [[0, '#b07a3a'], [.35, '#6a4019'], [1, '#2a1708']]); c.fillRect(-300, 1130, 1700, 48);
  glow(c, 700, 1140, 220, '#ffd890', .35 * lampOn);
  c.fillStyle = vgrad(c, 0, 1178, 0, 1700, [[0, '#2e1c0c'], [1, '#160d05']]); c.fillRect(-300, 1178, 1700, 530);
  for (let i = 0; i < 9; i++) { c.fillStyle = hexA('#000', .35); c.fillRect(-260 + i * 190, 1200, 8, 480); }
  c.fillStyle = '#3a2410'; c.fillRect(-300, 1600, 1700, 14);
  // gulv med spejling
  c.fillStyle = vgrad(c, 0, 1700, 0, 2100, [[0, '#24170b'], [1, '#0a0603']]); c.fillRect(-300, 1700, 1700, 500);
  glow(c, 700, 1760, 260, '#c98f45', .18 * lampOn);
}
const S1 = {
  t0: 2.12, trans: { type: 'flare', d: .55, x: 540, y: 900 },
  draw(c, t, lt) {
    const tb = at(1, 'bar'), th = at(1, 'hardly'), tk = at(2, 'knew'), tH = at(2, 'heart'), tS = at(2, 'scarrin');
    const k = eio(lt / 4.6);
    cam(c, 600 + k * 80, 1130 - k * 40, 1.0 + k * .16);
    const lampOn = .3 + .7 * after(t, tb - .05, .25) * (1 - .35 * pulse(t, tb + .1, .15));
    barRoom(c, t, lampOn);
    // vinglas på disken
    const gx = 860, gy = 1136; c.fillStyle = hexA('#fff3c8', .3); c.beginPath(); c.moveTo(gx - 24, gy - 100); c.quadraticCurveTo(gx - 28, gy - 44, gx, gy - 40); c.quadraticCurveTo(gx + 28, gy - 44, gx + 24, gy - 100); c.closePath(); c.fill();
    c.fillStyle = hexA('#f3d77a', .85); c.beginPath(); c.ellipse(gx, gy - 62, 19, 8 + Math.sin(t * 4) * 2, 0, 0, 7); c.fill();
    c.strokeStyle = hexA('#fff3c8', .6); c.lineWidth = 4; c.beginPath(); c.moveTo(gx, gy - 40); c.lineTo(gx, gy); c.stroke();
    glow(c, gx + 6, gy - 74, 44, '#fff5d0', .5);
    // hende
    womanSeatBack(c, 640, 1460, .8, t, { turn: after(t, tk, .7) });
    // HARDLY: "…" der knap nok bliver sagt
    const hk = after(t, th, .25) * (1 - after(t, th + 1.0, .4));
    for (let i = 0; i < 3; i++) blob(c, 540 - i * 34, 870 - i * 8, 10, 10, hexA('#fff0c0', hk * (1 - i * .25) * (.6 + .4 * Math.sin(t * 6 - i))));
    // HEART: et lysende hjerte stiger op foran hende; SCARRIN': en guld-søm (kintsugi) revner hen over det
    const hk2 = eout(after(t, tH - .15, .8));
    if (hk2 > 0) {
      const hx = lerp(700, 870, hk2) + Math.sin(t * 1.3) * 8, hy = lerp(1080, 930, hk2), hs = 90 + hk2 * 90 + 5 * Math.sin(t * 5);
      glow(c, hx, hy, 230, '#e8a84a', .32 * hk2);
      heartPath(c, hx, hy, hs * 1.08); c.fillStyle = hexA('#3a1c08', .7 * hk2); c.fill();
      heartPath(c, hx, hy, hs); c.fillStyle = vgrad(c, hx, hy - hs * .5, hx, hy + hs * .4, [[0, hexA('#f6cf6e', hk2)], [.6, hexA('#d0782c', hk2)], [1, hexA('#8a3a14', hk2)]]); c.fill();
      blob(c, hx - hs * .22, hy - hs * .25, hs * .1, hs * .06, hexA('#fff6d8', .8 * hk2), -.6);
      const sk = after(t, tS - .05, .45);
      if (sk > 0) {
        c.strokeStyle = '#fffbe8'; c.lineWidth = 10; c.lineJoin = 'round'; c.beginPath();
        const pts = [[hx - 8, hy - hs * .3], [hx + 20, hy - hs * .1], [hx - 16, hy + 6], [hx + 12, hy + hs * .16], [hx - 2, hy + hs * .33]];
        const n = Math.min(pts.length - 1, Math.floor(sk * (pts.length - 1)) + 1); c.moveTo(...pts[0]); for (let i = 1; i <= n; i++) c.lineTo(...pts[i]); c.stroke();
        glow(c, hx, hy, 160, '#fff0c0', .35 * pulse(t, tS, .6));
      }
    }
    // forgrund: mørk flaske + glas, sløret, i venstre kant
    c.fillStyle = hexA('#0a0603', .95); c.beginPath(); c.roundRect(-40, 1250, 190, 900, 50); c.fill(); c.fillRect(30, 1090, 60, 190);
    glow(c, 130, 1400, 90, '#e8b25a', .22);
  },
  over(c, t, lt) { motes(c, t, 40, [200, 500, 800, 900], '255,226,160', .5); },
  detail: (t, lt) => [[420, 700, 560, 720]], bloom: .45
};

// ---------------- S2 · SCENEN (Friends to lovers, need a part to star in … pardon) ----------------
function starPath(c, x, y, R, r) { c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r : R; c.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } c.closePath(); }
const S2 = {
  t0: 6.72, trans: { type: 'ripple', d: .6, x: 860, y: 830 },
  draw(c, t, lt) {
    const tF = at(3, 'friends'), tL = at(3, 'lovers'), tSt = at(3, 'star'), tW = at(3, 'wait'), tB = at(3, 'babe'), tP = at(4, 'pardon');
    const k = eio(lt / 4.3); cam(c, 540, 1180 - k * 40, 1.0 + k * .1);
    // mørk scene-bagvæg
    c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#0e0a06'], [.6, '#22180c'], [1, '#0b0804']]); c.fillRect(-200, -200, 1500, 2400);
    // scenegulv (planker i perspektiv)
    c.fillStyle = vgrad(c, 0, 1330, 0, 1660, [[0, '#3a2610'], [1, '#6a4520']]); c.beginPath(); c.moveTo(120, 1330); c.lineTo(960, 1330); c.lineTo(1200, 1660); c.lineTo(-120, 1660); c.closePath(); c.fill();
    c.strokeStyle = hexA('#1a0f05', .6); c.lineWidth = 4; for (let i = 0; i <= 12; i++) { const u = i / 12; c.beginPath(); c.moveTo(lerp(120, 960, u), 1330); c.lineTo(lerp(-120, 1200, u), 1660); c.stroke(); }
    // spotlights: to adskilte kegler (FRIENDS) der smelter til én (LOVERS)
    const mrg = eio(after(t, tL - .1, .9));
    const spots = [[lerp(330, 540, mrg), 1.0], [lerp(750, 540, mrg), 1 - mrg * .6]];
    for (const [sx, a] of spots) {
      const g = c.createLinearGradient(0, 0, 0, 1600); g.addColorStop(0, hexA('#fff1c8', .05)); g.addColorStop(1, hexA('#ffe3a0', .38 * a));
      c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.beginPath(); c.moveTo(sx - 30, -100); c.lineTo(sx + 30, -100); c.lineTo(sx + 230, 1600); c.lineTo(sx - 230, 1600); c.closePath(); c.fill(); c.restore();
      c.fillStyle = hexA('#ffe6a8', .5 * a); c.beginPath(); c.ellipse(sx, 1560, 240, 54, 0, 0, 7); c.fill();
    }
    // STAR: en marquee-stjerne med pærer tænder over scenen
    const sk = backOut(after(t, tSt - .05, .5));
    if (sk > 0) {
      const sx = 540, sy = 790, R = 130 * sk;
      glow(c, sx, sy, 260 * sk, '#ffb84a', .35);
      starPath(c, sx, sy, R * 1.12, R * .5); c.fillStyle = '#3a2006'; c.fill();
      starPath(c, sx, sy, R, R * .45); c.fillStyle = vgrad(c, 0, sy - R, 0, sy + R, [[0, '#ffe9a8'], [1, '#c8882e']]); c.fill();
      for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = (i % 2 ? .45 : 1) * R * 1.12; const on = .5 + .5 * Math.sin(t * 10 + i * 1.3); blob(c, sx + Math.cos(a) * q, sy + Math.sin(a) * q, 11, 11, hexA('#fff6d8', .6 + .4 * on)); }
    }
    // figurerne: hun (venstre) og han (højre); de nærmer sig på LOVERS
    const xs = lerp(320, 440, mrg), xm = lerp(770, 645, mrg);
    figure(c, POSE.stand, { x: xs, y: 1580, s: .68, dress: P.mint, dressD: '#47604a', skin: '#5b3a22', skinL: '#a0703f', halter: true, scarf: true, t, lightDir: 1, shoes: '#2a1a0c', earring: true });
    // han: WAIT (hånd op) -> PARDON (bukker)
    let mp = POSE.stand;
    const wk = after(t, tW - .1, .25) * (1 - after(t, tP - .45, .3));
    mp = lerpPose(mp, POSE.wave, wk);
    const bw = eio(after(t, tP - .3, .45)); mp = lerpPose(mp, POSE.bow, bw);
    man(c, mp, { x: xm, y: 1580, s: .7, flip: true, lightDir: -1, shoes: '#0b0806', back: bw > .5 });
    // rampelys (fodlys) i scenekanten
    c.fillStyle = '#120b05'; c.fillRect(-200, 1655, 1500, 40);
    for (let i = 0; i < 11; i++) { const x = 40 + i * 100; glow(c, x, 1660, 60, '#ffd27a', .6); blob(c, x, 1662, 14, 8, '#fff2c8'); }
    // tæppet: guld-okker fløjl i siderne og en kappe foroven; lukker efter PARDON
    const cl = eio(after(t, tP - .12, .38));
    const cw = lerp(250, 640, cl);
    for (const side of [-1, 1]) {
      const x0 = side < 0 ? -200 : 1280; const xe = side < 0 ? -200 + cw : 1280 - cw;
      c.fillStyle = vgrad(c, x0, 0, xe, 0, [[0, '#3a2408'], [.6, '#8a5a1c'], [1, '#c08a3a']]);
      c.beginPath(); c.moveTo(x0, 300); c.lineTo(xe, 300); for (let y = 300; y <= 1720; y += 40) c.lineTo(xe + side * -Math.sin(y * .02) * 18, y); c.lineTo(x0, 1720); c.closePath(); c.fill();
      for (let f = 0; f < 6; f++) { const fx = lerp(x0, xe, (f + .5) / 6); c.strokeStyle = hexA('#2a1804', .45); c.lineWidth = 10; c.beginPath(); c.moveTo(fx, 320); c.lineTo(fx + Math.sin(f) * 10, 1700); c.stroke(); }
    }
    c.fillStyle = vgrad(c, 0, 280, 0, 560, [[0, '#2a1a06'], [1, '#9a6a24']]); c.beginPath(); c.moveTo(-200, 280);
    for (let x = -200; x <= 1280; x += 120) c.quadraticCurveTo(x + 60, 600, x + 120, 520); c.lineTo(1280, 280); c.closePath(); c.fill();
    // publikum i forgrunden (silhuetter af hoveder og stoleryg)
    for (let i = 0; i < 8; i++) { const x = -40 + i * 160 + (i % 2) * 30, y = 1830 + (i % 3) * 20; blob(c, x, y - 120, 64, 78, '#070503'); blob(c, x, y + 40, 120, 110, '#070503'); }
  },
  over(c, t, lt) { motes(c, t, 70, [100, 300, 880, 1300], '255,232,170', .55); },
  detail: (t, lt) => [[240, 980, 600, 640]], bloom: .5
};

// ---------------- S3 · BUTIKSVINDUET (This ain't Gucci, this is Prada … ask me, darlin') ----------------
function handbag(c, x, y, sc, glowA) {
  const S = v => v * sc;
  c.strokeStyle = '#2a1608'; c.lineWidth = S(14); c.beginPath(); c.moveTo(x - S(70), y - S(120)); c.quadraticCurveTo(x, y - S(250), x + S(70), y - S(120)); c.stroke();
  c.fillStyle = vgrad(c, x - S(140), 0, x + S(140), 0, [[0, '#3a1c0a'], [.6, '#7a3e18'], [1, '#b0682c']]);
  c.beginPath(); c.moveTo(x - S(110), y - S(130)); c.lineTo(x + S(110), y - S(130)); c.lineTo(x + S(140), y + S(60)); c.lineTo(x - S(140), y + S(60)); c.closePath(); c.fill();
  c.fillStyle = hexA('#2a1206', .5); c.fillRect(x - S(110), y - S(130), S(220), S(40));
  blob(c, x, y - S(80), S(22), S(14), '#f2d27a'); glow(c, x, y - S(80), S(60), '#fff0b0', glowA);
}
const S3 = {
  t0: 11.0, trans: { type: 'smoke', d: .55, x: 540, y: 1000 },
  draw(c, t, lt) {
    const tG = at(5, 'gucci'), tPr = at(5, 'prada'), tSo = at(6, 'somethin'), tA = at(6, 'ask'), tD = at(6, 'darlin');
    const k = eio(lt / 4.3); cam(c, 470 + k * 150, 1150, 1.04 + k * .08); c.translate(0, 170);
    // nattehimmel/facade
    c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#0f0b07'], [.5, '#231a10'], [1, '#0c0805']]); c.fillRect(-300, -200, 1800, 2400);
    c.fillStyle = '#2a1f14'; c.fillRect(-100, 560, 1300, 1060);
    for (let i = 0; i < 40; i++) { c.fillStyle = hexA('#120c07', .5); c.fillRect(-100 + (i % 10) * 130, 580 + Math.floor(i / 10) * 26, 120, 4); }
    // skiltet: navnet males om fra GUCCI til PRADA
    c.fillStyle = vgrad(c, 0, 640, 0, 780, [[0, '#120c06'], [1, '#2a1c0c']]); c.fillRect(60, 650, 980, 130);
    c.strokeStyle = '#8a6a32'; c.lineWidth = 6; c.strokeRect(70, 660, 960, 110);
    c.save(); c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = '600 92px CG';
    const g1 = after(t, tG - .1, .2), x1 = after(t, tG + .3, .35), g2 = after(t, tPr - .12, .35);
    if (g1 > 0 && g2 < 1) { c.globalAlpha = g1 * (1 - g2); c.fillStyle = '#d8b868'; c.fillText('G U C C I', 550, 718);
      if (x1 > 0) { c.strokeStyle = '#1a0f06'; c.lineWidth = 34; c.lineCap = 'round'; c.beginPath(); c.moveTo(200, 740); c.lineTo(200 + 700 * eout(x1), 700); c.stroke(); } }
    if (g2 > 0) { c.globalAlpha = 1; const cw = 900 * eout(g2); c.save(); c.beginPath(); c.rect(100, 640, cw, 150); c.clip(); c.fillStyle = '#f4dc8c'; c.fillText('P R A D A', 550, 718); c.restore(); glow(c, 550, 715, 380, '#ffd27a', .35 * g2); }
    c.restore();
    // vinduet: varmt interiør
    c.fillStyle = vgrad(c, 0, 840, 0, 1500, [[0, '#6a4a24'], [.5, '#a2763a'], [1, '#5a3a18']]); c.fillRect(110, 840, 860, 660);
    glow(c, 540, 1060, 420, '#ffe2a0', .45);
    // spot fra loftet ned på podiet
    c.save(); c.globalCompositeOperation = 'lighter'; const sg = c.createLinearGradient(0, 840, 0, 1340); sg.addColorStop(0, hexA('#fff3cc', .4)); sg.addColorStop(1, hexA('#fff3cc', 0)); c.fillStyle = sg;
    c.beginPath(); c.moveTo(500, 840); c.lineTo(580, 840); c.lineTo(700, 1340); c.lineTo(380, 1340); c.closePath(); c.fill(); c.restore();
    // podie + taske
    c.fillStyle = vgrad(c, 380, 0, 700, 0, [[0, '#3a2814'], [.5, '#e8d2a0'], [1, '#6a5030']]); c.fillRect(400, 1300, 280, 200); c.fillStyle = '#f2e2b8'; c.beginPath(); c.ellipse(540, 1300, 140, 26, 0, 0, 7); c.fill();
    handbag(c, 540, 1250, 1.0, .4 + .4 * pulse(t, tPr, .8));
    // mannequin i kjole til højre
    c.fillStyle = '#c9b48a'; blob(c, 840, 990, 34, 40, '#d8c49a'); c.fillRect(832, 1028, 16, 30);
    c.fillStyle = vgrad(c, 780, 0, 900, 0, [[0, '#3a3a1e'], [1, '#7e7a44']]); c.beginPath(); c.moveTo(790, 1060); c.lineTo(890, 1060); c.lineTo(930, 1420); c.lineTo(750, 1420); c.closePath(); c.fill();
    // vinduesrammen + reflekser og regnstriber på glasset
    c.strokeStyle = '#140d06'; c.lineWidth = 28; c.strokeRect(110, 840, 860, 660); c.beginPath(); c.moveTo(110, 1180); c.lineTo(250, 1180); c.stroke();
    c.save(); c.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 4; i++) { c.fillStyle = hexA('#fff6e0', .06); c.beginPath(); c.moveTo(160 + i * 220, 860); c.lineTo(240 + i * 220, 860); c.lineTo(120 + i * 220, 1480); c.lineTo(60 + i * 220, 1480); c.closePath(); c.fill(); }
    c.restore();
    for (let i = 0; i < 30; i++) { const x = 130 + rnd(i * 3.7) * 820, y0 = 850 + (rnd(i * 1.9) * 640 + t * 60 * (.4 + rnd(i * 2.2))) % 640; c.strokeStyle = hexA('#f6e8c4', .45); c.lineWidth = 3; c.beginPath(); c.moveTo(x, y0); c.lineTo(x + 2, y0 + 30 + rnd(i) * 40); c.stroke(); blob(c, x + 2, y0 + 70, 5, 6, hexA('#fff2d0', .6)); }
    // våd fortov med lange spejlinger
    c.fillStyle = vgrad(c, 0, 1500, 0, 2000, [[0, '#2a1d10'], [1, '#0c0804']]); c.fillRect(-300, 1500, 1800, 600);
    c.save(); c.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 26; i++) { const y = 1530 + i * 16 + Math.sin(t * 2 + i) * 3, w = 700 * (1 - i / 30); c.fillStyle = hexA('#ffd890', .16 * (1 - i / 26) * (.6 + .4 * Math.sin(i * 2.3 + t * 3))); c.fillRect(540 - w / 2 + Math.sin(i * 1.7 + t) * 30, y, w, 7); }
    c.restore();
    // hende foran vinduet (bagfra); peger på SOMETHIN'
    const pk = after(t, tSo - .1, .4);
    let pose = lerpPose(POSE.stand, POSE.reach, pk * .85);
    figure(c, pose, { x: 300, y: 1730, s: .9, back: true, dress: P.mint, dressD: '#3f5a45', skin: '#5b3a22', skinL: '#b07a44', t, lightDir: 1, shoes: '#2a1a0c', halter: true, rimA: .5 });
    // ASK: hans hånd med en indpakket gave kommer ind fra højre
    const ak = eout(after(t, tA - .15, .5));
    if (ak > 0) {
      const hx = lerp(1300, 880, ak), hy = 1420 + Math.sin(t * 2) * 6;
      capsule(c, [1400, hy + 60], [hx + 60, hy + 20], 34, 28, vgrad(c, 0, hy - 40, 0, hy + 80, [[0, '#2a2018'], [1, '#0e0a07']]));
      blob(c, hx + 40, hy + 10, 30, 24, '#5a3a22');
      c.fillStyle = vgrad(c, hx - 90, 0, hx + 60, 0, [[0, '#d9c39a'], [1, '#f4e6c4']]); c.fillRect(hx - 100, hy - 110, 160, 130);
      c.fillStyle = '#b8902e'; c.fillRect(hx - 30, hy - 110, 20, 130); c.fillRect(hx - 100, hy - 55, 160, 18);
      blob(c, hx - 30, hy - 116, 30, 16, '#d8ac40', -.5); blob(c, hx - 10, hy - 116, 30, 16, '#d8ac40', .5);
      glow(c, hx - 20, hy - 50, 140, '#ffe2a0', .3 * ak);
    }
  },
  over(c, t, lt) { rain(c, t, { n: 150, alpha: .85, ang: .14 }); splashes(c, t, [0, 1650, W, 1900], 22, .8); },
  detail: (t, lt) => [[200, 600, 760, 300], [380, 1050, 420, 380]], bloom: .45
};

// ---------------- S4 · GRINET (Then you started laughin' 'cause you think I'm jokin') ----------------
function bokehBg(c, t, n = 30, seed = 1) {
  c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#120c06'], [.5, '#2e2010'], [1, '#100a05']]); c.fillRect(-300, -200, 1800, 2400);
  for (let i = 0; i < n; i++) { const x = rnd(seed + i * 3.1) * 1300 - 100, y = 500 + rnd(seed + i * 5.7) * 1500, r = rr(seed + i * 7.3, 40, 130);
    glow(c, x + Math.sin(t * .3 + i) * 20, y, r, i % 5 ? '#e8b25a' : '#f0d898', .35 + .15 * Math.sin(t * 2 + i)); }
}
const S4 = {
  t0: 15.3, trans: { type: 'brush', d: .6 },
  draw(c, t, lt) {
    const tL = at(7, 'laughin'), tJ = at(7, 'jokin');
    const k = eio(lt / 2.3); cam(c, 560, 1180, 1.0 + k * .08);
    bokehBg(c, t, 34, 3);
    glow(c, 200, 1000, 500, '#ffcf8a', .25);
    const la = after(t, tL - .15, .3);
    const tilt = la * (.12 + .04 * Math.sin((t - tL) * 14) * (1 - after(t, tL + 1.2, .5)));
    profileHead(c, 650, 1200, 1.6, { laugh: la, tilt: tilt + .02 * Math.sin(t * 1.5), t });
    // JOKIN': små glitrende "ha"-gnister ved munden
    for (let i = 0; i < 8; i++) { const a = after(t, tJ - .1 + i * .05, .2) * (1 - after(t, tJ + .6 + i * .03, .3)); if (a <= 0) continue; const ang = -2.4 + i * .18, r = 160 + (t - tJ) * 160; glow(c, 300 + Math.cos(ang) * r, 1230 + Math.sin(ang) * r, 34, '#fff0c0', a * .8); }
  },
  over(c, t, lt) { motes(c, t, 40, [0, 600, W, 1300], '255,230,170', .45); },
  detail: (t, lt) => [[200, 700, 620, 700]], bloom: .45
};
// ---------------- S5 · ØJET (But lookin' in your eyes is the best thing) ----------------
const S5 = {
  t0: 17.52, trans: { type: 'ripple', d: .65, x: 300, y: 1000 },
  draw(c, t, lt) {
    const tE = at(8, 'eyes'), tB = at(8, 'best'), tT = at(8, 'thing');
    const k = eio(lt / 2.5); cam(c, 540, 1200, 1.0 + k * .12);
    const op = .25 + .75 * eout(after(t, tE - .35, .5)) - .9 * pulse(t, tT + .45, .22);
    bigEye(c, 540, 1330, 1.3, { open: clamp(op), t, reflect: true });
    // kindens lys og en hårlok i kanten
    glow(c, 300, 1700, 380, '#d89a5a', .25, 'source-over'); c.fillStyle = '#0e0906'; c.beginPath(); c.moveTo(1080, 700); c.quadraticCurveTo(900, 1000, 1000, 1500); c.quadraticCurveTo(1060, 1800, 1200, 1900); c.lineTo(1300, 700); c.closePath(); c.fill();
    // BEST: glimtet i øjet bliver til en stjerne-flare
    const bk = pulse(t, tB - .05, 1.1);
    if (bk > 0) { const x = 579, y = 1270; glow(c, x, y, 220 * bk, '#fff6d8', .7 * bk);
      c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = hexA('#fff6d8', .8 * bk); c.lineCap = 'round';
      for (let i = 0; i < 4; i++) { const a = i * Math.PI / 4, L = (i % 2 ? 160 : 360) * bk; c.lineWidth = i % 2 ? 5 : 9; c.beginPath(); c.moveTo(x - Math.cos(a) * L, y - Math.sin(a) * L); c.lineTo(x + Math.cos(a) * L, y + Math.sin(a) * L); c.stroke(); } c.restore(); }
  },
  over(c, t, lt) { motes(c, t, 30, [0, 700, W, 1100], '255,236,190', .4); },
  detail: (t, lt) => [[140, 1000, 800, 640]], bloom: .5
};

// ---------------- S6 · BREMSELYS (Brake lights giving you the red skin / bad mood … stepped in) ----------------
function streetNight(c, t, vy, warm = 1) {
  c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#0c0907'], [.45, '#1e1810'], [.56, '#2a1f12'], [1, '#0a0705']]); c.fillRect(-300, -200, 1800, 2400);
  glow(c, 560, vy - 40, 360, '#d8a050', .3 * warm);
  // facader i begge sider (perspektiv mod forsvindingspunktet)
  for (const side of [-1, 1]) for (let i = 0; i < 7; i++) {
    const u = i / 7, x0 = 560 + side * (110 + 900 * u * u + 40 * u), top = vy - 250 - 900 * u * u, bot = vy + 60 + 520 * u * u, w = side * (60 + 260 * u * u);
    c.fillStyle = i % 2 ? '#17110b' : '#1f170e'; c.fillRect(Math.min(x0, x0 + w), top, Math.abs(w), bot - top);
    for (let r = 0; r < 5; r++) for (let q = 0; q < 2; q++) if (rnd(i * 13 + r * 3 + q + side * 50) > .45) {
      const wx = Math.min(x0, x0 + w) + Math.abs(w) * (.2 + q * .45), wy = top + (bot - top) * (.12 + r * .16);
      c.fillStyle = hexA('#f0b862', .55 + .3 * rnd(r + i)); c.fillRect(wx, wy, Math.abs(w) * .22, (bot - top) * .08); }
  }
  // gadelygter med glorie
  for (let i = 0; i < 4; i++) { const u = (i + .5) / 4, side = i % 2 ? 1 : -1, x = 560 + side * (90 + 520 * u * u), y = vy - 120 - 520 * u * u, h = 120 + 700 * u * u;
    c.strokeStyle = '#0a0705'; c.lineWidth = 4 + 10 * u; c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + h); c.stroke(); glow(c, x, y, 40 + 140 * u, '#ffd890', .6); blob(c, x, y, 6 + 14 * u, 5 + 10 * u, '#fff2cc'); }
  // våd asfalt
  c.fillStyle = vgrad(c, 0, vy + 60, 0, H, [[0, '#2a2016'], [1, '#0d0906']]); c.beginPath(); c.moveTo(520, vy + 60); c.lineTo(600, vy + 60); c.lineTo(1500, 2000); c.lineTo(-400, 2000); c.closePath(); c.fill();
  c.fillStyle = '#16100a'; c.beginPath(); c.moveTo(500, vy + 60); c.lineTo(520, vy + 60); c.lineTo(-400, 2000); c.lineTo(-700, 2000); c.closePath(); c.fill();
}
function carRear(c, x, y, w, brake, t) {
  const h = w * .46, S = v => v * w / 640;
  blob(c, x, y + S(20), w * .62, S(30), hexA('#000', .7));
  // karrosseri
  c.fillStyle = vgrad(c, 0, y - h, 0, y, [[0, '#3a3024'], [.45, '#1e1912'], [1, '#0e0b08']]);
  c.beginPath(); c.moveTo(x - S(310), y - S(40)); c.lineTo(x - S(300), y - S(170)); c.quadraticCurveTo(x - S(240), y - S(300), x - S(120), y - S(300)); c.lineTo(x + S(120), y - S(300));
  c.quadraticCurveTo(x + S(240), y - S(300), x + S(300), y - S(170)); c.lineTo(x + S(310), y - S(40)); c.lineTo(x + S(300), y); c.lineTo(x - S(300), y); c.closePath(); c.fill();
  // bagrude med spejling af gadelys
  c.fillStyle = vgrad(c, 0, y - S(290), 0, y - S(190), [[0, '#5a4a32'], [1, '#1a140c']]); c.beginPath(); c.moveTo(x - S(220), y - S(190)); c.quadraticCurveTo(x - S(180), y - S(285), x - S(100), y - S(288)); c.lineTo(x + S(100), y - S(288)); c.quadraticCurveTo(x + S(180), y - S(285), x + S(220), y - S(190)); c.closePath(); c.fill();
  glow(c, x - S(60), y - S(250), S(60), '#ffd890', .4);
  // baglygter (lange bånd) + nummerplade uden tekst
  const on = brake, col = on > .05 ? '#ff4a30' : '#5a1a10';
  for (const sd of [-1, 1]) { c.fillStyle = col; c.beginPath(); c.roundRect(x + sd * S(200) - S(85), y - S(158), S(170), S(34), S(10)); c.fill();
    if (on > 0) { glow(c, x + sd * S(200), y - S(141), S(170), '#ff3a20', .85 * on); glow(c, x + sd * S(200), y - S(141), S(60), '#ffd0b0', .8 * on); } }
  c.fillStyle = '#8a7c62'; c.fillRect(x - S(60), y - S(96), S(120), S(32));
  c.fillStyle = '#0a0806'; c.fillRect(x - S(290), y - S(30), S(110), S(40)); c.fillRect(x + S(180), y - S(30), S(110), S(40));
  // udstødningsdamp
  for (let i = 0; i < 6; i++) { const k = ((t * .5 + i / 6) % 1); glow(c, x + S(200) + k * S(80), y - S(10) - k * S(120), S(40 + k * 60), on > 0 ? '#ff9a70' : '#c8b8a0', .18 * (1 - k)); }
}
const S6 = {
  t0: 19.94, trans: { type: 'smoke', d: .55, x: 560, y: 1000 },
  draw(c, t, lt) {
    const tB = at(9, 'brake'), tLi = at(9, 'lights'), tR = at(9, 'red'), tSk = at(9, 'skin'), tBa = at(10, 'bad'), tM = at(10, 'mood'), tSt = at(10, 'stepped');
    const k = eio(lt / 4.1); cam(c, 560 - k * 60, 1250, 1.0 + k * .1);
    streetNight(c, t, 1080);
    const br = after(t, tB - .05, .1) * (.85 + .15 * after(t, tLi, .2));
    // røde spejlinger på asfalten
    if (br > 0) { c.save(); c.globalCompositeOperation = 'lighter'; for (const sd of [-1, 1]) for (let i = 0; i < 22; i++) { const y = 1620 + i * 14, w = 90 + i * 4; c.fillStyle = hexA('#ff3a20', .24 * br * (1 - i / 24)); c.fillRect(560 + sd * 200 - w / 2 + Math.sin(i * 1.9 + t * 4) * 12, y, w, 9); } c.restore(); }
    // Dave går mod kameraet på fortovet til højre (malet fra pressefoto)
    carRear(c, 560, 1600, 640, br, t);
    const dz = lerp(.94, 1.06, k); daveImg(c, 'daveWdark', 975 - k * 20, 1680, 640 * dz, { a: 1 });
    if (br > 0) glow(c, 930, 1420, 240, '#ff3a20', .2 * br);
    // hende ved kantstenen, belyst rødt på SKIN
    const sk = after(t, tSk - .2, .4) * br;
    const stp = eio(after(t, tSt - .15, .3));
    const pose = lerpPose(POSE.stand, { ...POSE.stand, kn: [[-28, -300], [40, -250]], ft: [[-34, -40], [60, 0]] }, stp * (1 - after(t, tSt + .35, .3)));
    figure(c, pose, { x: 200, y: 1730, s: .64, dress: P.mint, dressD: '#3f5a45', skin: '#5b3a22', skinL: sk > .3 ? '#e06a4a' : '#a8733f', halter: true, scarf: true, t, lightDir: 1, shoes: '#2a1a0c', earring: true, rimCol: '#ff5a3a', rimA: .3 + .4 * br });
    if (sk > 0) glow(c, 240, 1450, 260, '#ff4a30', .35 * sk);
    // BAD MOOD: en lille mørk regnsky over hovedet
    const mk2 = eout(after(t, tBa - .1, .4)) * (1 - after(t, tSt + .2, .4));
    if (mk2 > 0) { const cx = 200, cy = 1010 + Math.sin(t * 3) * 6;
      glow(c, cx, cy, 200 * mk2, '#8a7a66', .35); for (let i = 0; i < 7; i++) blob(c, cx - 120 + i * 40, cy + Math.sin(i * 1.7) * 18, 66 * mk2, 50 * mk2, i % 2 ? '#5a5046' : '#6e6254'); for (let i = 0; i < 5; i++) blob(c, cx - 80 + i * 40, cy - 34, 44 * mk2, 36 * mk2, '#857664');
      c.strokeStyle = hexA('#b8b0a0', .6 * mk2); c.lineWidth = 4; for (let i = 0; i < 8; i++) { const yy = (cy + 40 + ((t * 600 + i * 47) % 160)); c.beginPath(); c.moveTo(cx - 90 + i * 26, yy); c.lineTo(cx - 96 + i * 26, yy + 26); c.stroke(); }
      const fl = pulse(t, tM + .05, .12); if (fl > 0) { c.strokeStyle = hexA('#fff6d0', fl); c.lineWidth = 7; c.beginPath(); c.moveTo(cx + 10, cy + 30); c.lineTo(cx - 14, cy + 90); c.lineTo(cx + 12, cy + 96); c.lineTo(cx - 10, cy + 160); c.stroke(); } }
    // STEPPED IN: plask og ringe i vandpytten
    const pk = after(t, tSt - .05, .8);
    blob(c, 250, 1745, 150, 30, hexA('#3a2c1e', .9)); glow(c, 250, 1745, 120, '#ffd0a0', .15);
    if (pk > 0 && pk < 1) { for (let r = 0; r < 3; r++) { const R = 20 + (pk * 160 - r * 40); if (R < 5) continue; c.strokeStyle = hexA('#ffe2b0', (1 - pk) * .8); c.lineWidth = 4; c.beginPath(); c.ellipse(250, 1745, R, R * .22, 0, 0, 7); c.stroke(); }
      for (let i = 0; i < 9; i++) { const a = -Math.PI * (i + 1) / 10, d = pk * 120; blob(c, 250 + Math.cos(a) * d, 1740 + Math.sin(a) * d * 1.2 + pk * pk * 140, 6, 8, hexA('#fff0d0', 1 - pk)); } }
    // RED: hele billedet farves rødt et øjeblik
    const rd = after(t, tR - .05, .1) * (1 - after(t, tR + .7, .8) * .6);
    if (rd > 0) { c.save(); c.setTransform(BK, 0, 0, BK, 0, 0); c.globalCompositeOperation = 'multiply'; c.fillStyle = hexA('#ff7a60', .7 * rd); c.fillRect(0, 0, W, H);
      c.globalCompositeOperation = 'lighter'; c.fillStyle = hexA('#c81e0a', .22 * rd); c.fillRect(0, 0, W, H); c.restore(); }
  },
  over(c, t, lt) { rain(c, t, { n: 190, alpha: .8, ang: .16, col: '255,220,190' }); splashes(c, t, [0, 1600, W, 1920], 28, .7); },
  detail: (t, lt) => [[100, 1050, 300, 700], [720, 1050, 330, 600]], bloom: .5
};

// ---------------- S7 · HOTELLET (Though you checked out 'fore we even checked in) ----------------
const S7 = {
  t0: 24.0, trans: { type: 'ripple', d: .55, x: 260, y: 1700 },
  draw(c, t, lt) {
    const tC1 = at(11, 'checked', 0), tO = at(11, 'out'), tC2 = at(11, 'checked', 1), tI = at(11, 'in');
    const k = eio(lt / 2.2); cam(c, 540 + k * 60, 1240 + k * 60, 1.0 + k * .16); c.translate(0, 230);
    c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#1a120a'], [.5, '#3e2c16'], [1, '#120c06']]); c.fillRect(-300, -200, 1800, 2400);
    // træpaneler + lysekrone-glød
    for (let i = 0; i < 9; i++) { c.fillStyle = hexA(i % 2 ? '#2a1c0e' : '#33230f', 1); c.fillRect(-200 + i * 170, 620, 160, 900); }
    glow(c, 540, 640, 380, '#ffd890', .4);
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; blob(c, 540 + Math.cos(a) * 120, 650 + Math.sin(a) * 26, 9, 12, '#fff0c0'); }
    // nøgletavle med messingnøgler
    c.fillStyle = '#1e140a'; c.fillRect(620, 760, 380, 330);
    for (let r = 0; r < 4; r++) for (let q = 0; q < 5; q++) { const x = 650 + q * 72, y = 790 + r * 76; c.fillStyle = '#120c06'; c.fillRect(x, y, 56, 60); const gone = (r === 1 && q === 2) ? after(t, tO - .1, .3) : 0;
      if (gone < 1) { c.strokeStyle = hexA('#d8b060', 1 - gone); c.lineWidth = 4; c.beginPath(); c.moveTo(x + 28, y + 8); c.lineTo(x + 28, y + 30 + gone * 40); c.stroke(); blob(c, x + 28, y + 42 + gone * 40, 10, 14, hexA('#c89a40', 1 - gone)); } }
    // vægur der spoler baglæns mellem OUT og IN
    const cx = 330, cy = 900, R = 120; c.fillStyle = '#e8d8b0'; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.fill(); c.strokeStyle = '#7a5a28'; c.lineWidth = 14; c.stroke();
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; c.strokeStyle = '#2a1a0a'; c.lineWidth = 5; c.beginPath(); c.moveTo(cx + Math.cos(a) * R * .8, cy + Math.sin(a) * R * .8); c.lineTo(cx + Math.cos(a) * R * .92, cy + Math.sin(a) * R * .92); c.stroke(); }
    const spin = -eio(clamp((t - tO) / (tC2 - tO))) * Math.PI * 6;
    const ha = -1.2 + spin * .083, ma = .4 + spin;
    c.lineCap = 'round'; c.strokeStyle = '#1a0f06'; c.lineWidth = 10; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + Math.cos(ha) * R * .5, cy + Math.sin(ha) * R * .5); c.stroke();
    c.lineWidth = 6; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + Math.cos(ma) * R * .78, cy + Math.sin(ma) * R * .78); c.stroke();
    if (t > tO && t < tC2 + .2) glow(c, cx, cy, 200, '#ffe2a0', .3);
    // drejedør til venstre: hun går ud (CHECKED OUT)
    c.fillStyle = vgrad(c, 0, 1000, 0, 1500, [[0, '#2a3030'], [1, '#3a3a30']]); c.fillRect(-60, 1040, 260, 470);
    for (let i = 0; i < 10; i++) c.fillRect(-50 + rnd(i) * 240, 1050 + ((rnd(i * 3) * 460 + t * 120) % 460), 3, 30);
    c.strokeStyle = '#8a6a32'; c.lineWidth = 10; c.strokeRect(-60, 1040, 260, 470); c.beginPath(); c.moveTo(70, 1040); c.lineTo(70, 1510); c.stroke();
    const go = after(t, tC1 - .2, 1.2);
    if (go < 1) figure(c, lerpPose(POSE.walk, POSE.stand, .2 + .3 * Math.sin(t * 6)), { x: lerp(220, 40, go), y: 1500, s: .44, back: true, flip: true, dress: P.mint, dressD: '#3f5a45', halter: true, t, rimA: .3 });
    // receptionsskranken
    c.fillStyle = vgrad(c, 0, 1380, 0, 1440, [[0, '#c08a40'], [1, '#5a3a18']]); c.fillRect(-100, 1380, 1300, 60);
    c.fillStyle = vgrad(c, 0, 1440, 0, 2000, [[0, '#3a2410'], [1, '#120a04']]); c.fillRect(-100, 1440, 1300, 600);
    for (let i = 0; i < 7; i++) { c.strokeStyle = hexA('#8a6a32', .5); c.lineWidth = 6; c.strokeRect(-60 + i * 190, 1490, 160, 380); }
    // messingklokken + hånd der slår på den (CHECKED IN)
    const bx = 640, by = 1378;
    c.save(); c.translate(bx, by); c.scale(1.45, 1.45); c.translate(-bx, -by);
    blob(c, bx, by, 90, 20, '#3a2410'); c.fillStyle = vgrad(c, bx - 80, 0, bx + 80, 0, [[0, '#6a4a1c'], [.4, '#f0d080'], [1, '#8a6224']]);
    c.beginPath(); c.moveTo(bx - 78, by - 4); c.quadraticCurveTo(bx - 76, by - 96, bx, by - 98); c.quadraticCurveTo(bx + 76, by - 96, bx + 78, by - 4); c.closePath(); c.fill(); blob(c, bx, by - 104, 12, 10, '#e8c870'); c.restore();
    const hit = after(t, tC2 - .25, .25), lift = 1 - after(t, tI + .1, .3);
    const hy = lerp(by - 420, by - 160, ein(hit)) * lift + (by - 420) * (1 - lift);
    capsule(c, [bx + 240, hy - 160], [bx + 20, hy], 44, 34, '#16110c'); blob(c, bx + 10, hy + 6, 46, 30, '#5a3a22');
    const ding = after(t, tC2 - .02, .9);
    if (ding > 0 && ding < 1) { glow(c, bx, by - 140, 260 * ding + 40, '#fff0b8', .7 * (1 - ding)); for (let r = 0; r < 3; r++) { const R2 = (ding * 380 - r * 70); if (R2 < 10) continue; c.strokeStyle = hexA('#ffe8a8', (1 - ding) * .8); c.lineWidth = 6; c.beginPath(); c.ellipse(bx, by - 140, R2, R2 * .6, 0, 0, 7); c.stroke(); } }
  },
  over(c, t, lt) { motes(c, t, 50, [0, 500, W, 1000], '255,232,170', .5); },
  detail: (t, lt) => [[400, 1250, 480, 420], [150, 850, 320, 380]], bloom: .5
};
// ---------------- S8 · TELEFONEN (On the phone you gon' vent to your best friend / the one who gave me the lecture) ----------------
const S8 = {
  t0: 26.18, trans: { type: 'brush', d: .55 },
  draw(c, t, lt) {
    const tPh = at(12, 'phone'), tV = at(12, 'vent'), tBf = at(12, 'best'), tLe = at(13, 'lecture');
    const k = eio(lt / 3.7); cam(c, 540, 1230, 1.02 + k * .1, -.03 + k * .04);
    bokehBg(c, t, 30, 9);
    // regnvåd rude-tekstur i baggrunden
    for (let i = 0; i < 40; i++) { const x = rnd(i * 2.1) * 1200 - 60, y0 = 500 + (rnd(i * 5.3) * 1500 + t * 80 * (.3 + rnd(i))) % 1500; blob(c, x, y0, 6, 9, hexA('#ffe8c0', .35)); }
    // hånd + telefon: håndflade og håndled BAG telefonen
    const px = 540, py = 1250, pw = 470, ph = 900;

    c.save(); c.translate(px, py); c.rotate(-.06 + Math.sin(t * 1.2) * .01);
    glow(c, 0, 0, 640, '#ffe8c0', .35);
    c.fillStyle = '#0c0907'; c.beginPath(); c.roundRect(-pw / 2 - 16, -ph / 2 - 16, pw + 32, ph + 32, 70); c.fill();
    c.fillStyle = vgrad(c, 0, -ph / 2, 0, ph / 2, [[0, '#b8986a'], [.45, '#e6cf9c'], [1, '#9a7a4e']]); c.beginPath(); c.roundRect(-pw / 2, -ph / 2, pw, ph, 56); c.fill();
    // opkaldsskærm
        // avatar
    const av = 1 + .1 * pulse(t, tBf, .7);
    c.save(); c.translate(0, -50); c.scale(av, av); blob(c, 0, 0, 120, 120, '#c8a870'); blob(c, 0, -14, 46, 54, '#4a2c18'); blob(c, 0, -46, 70, 48, '#120a06'); blob(c, 0, 90, 90, 60, '#4a2c18'); c.restore();
    if (t > tBf - .1) { glow(c, 0, -50, 220, '#ffd890', .5 * pulse(t, tBf, 1)); c.fillStyle = '#e0624a'; heartPath(c, 96, -140, 70 * after(t, tBf - .1, .3)); c.fill(); }
    // knapper
    for (let i = 0; i < 3; i++) { blob(c, -150 + i * 150, 330, 52, 52, i === 2 ? '#b0402a' : '#6a5436'); }
    // VENT: lydbølger fra højttaleren, der koger over
    const vk = after(t, tV - .1, .3);
    for (let i = 0; i < 5; i++) { const a = vk * (.4 + .6 * Math.sin(t * 9 + i)); c.strokeStyle = hexA('#fff4d8', a); c.lineWidth = 9; c.beginPath(); c.arc(0, -ph / 2 + 30, 60 + i * 38 + Math.sin(t * 7) * 6, Math.PI * 1.15, Math.PI * 1.85); c.stroke(); }
    c.restore();
    // damp/vent der stiger op fra telefonen
    for (let i = 0; i < 10; i++) { const kk = ((t - tV) * .6 + i / 10) % 1; if (t < tV - .1) break; glow(c, px + Math.sin(kk * 9 + i) * 90, py - ph / 2 - 20 - kk * 300, 70 + kk * 110, '#f4ead8', .55 * (1 - kk), 'source-over'); }
    // LECTURE: en mur af beskeder ruller op fra avataren
    const lk = after(t, tLe - .35, .25);
    if (lk > 0) for (let i = 0; i < 9; i++) { const y = py + 120 - ((t - tLe + .35) * 900 - i * 120), wdt = 240 + rnd(i * 7) * 170; if (y < 760 || y > py + 160) continue;
      c.fillStyle = hexA('#3a2614', .95); c.beginPath(); c.roundRect(px - 300 + (i % 2) * 40, y, wdt, 90, 34); c.fill();
      c.fillStyle = hexA('#f4e2b0', .8); for (let l = 0; l < 2; l++) c.fillRect(px - 270 + (i % 2) * 40, y + 24 + l * 28, wdt - 60 - l * 50, 10); }
  },
  over(c, t, lt) {
    // skarp skærmtekst efter malingen (samme kamera)
    const k = eio(lt / 3.7); c.save(); cam(c, 540, 1230, 1.02 + k * .1, -.03 + k * .04); c.translate(540, 1250); c.rotate(-.06 + Math.sin(t * 1.2) * .01);
    c.textAlign = 'center'; c.fillStyle = '#2a1a0c'; c.font = '600 70px CG'; c.fillText('Bestie', 0, -250);
    const secs = 134 + Math.floor(t - 26.2); c.font = '600 40px CG'; c.fillStyle = 'rgba(42,26,12,.7)'; c.fillText(`0${Math.floor(secs / 60)}:${String(secs % 60).padStart(2, '0')}`, 0, -195);
    c.restore(); motes(c, t, 30, [0, 600, W, 1300], '255,236,190', .4);
  },
  detail: (t, lt) => [[260, 720, 560, 560]], bloom: .45
};
// ---------------- S9 · DAVE (but I ain't gon' sweat you, babe) ----------------
const S9 = {
  t0: 29.9, trans: { type: 'flare', d: .45, x: 540, y: 900 },
  draw(c, t, lt) {
    const tSw = at(13, 'sweat'), tBa = at(13, 'babe');
    const k = eio(lt / 1.8); cam(c, 540, 1180, 1.0 + k * .08);
    c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#1c150c'], [.5, '#3a2c16'], [1, '#120c06']]); c.fillRect(-300, -200, 1800, 2400);
    smokeField(c, t, -200, 500, 1480, 1500, [P.ochre, P.bronze, P.olive], 22, 11);
    // glorie-ringen bag ham (motivet)
    glow(c, 600, 1000, 520, '#ffd27a', .35);
    c.strokeStyle = hexA('#ffe8b0', .55); c.lineWidth = 12; c.beginPath(); c.ellipse(600, 1000, 330, 330, 0, 0, 7); c.stroke();
    daveImg(c, 'daveC', 560, 1960, 1360, { a: 1 });
    // SWEAT: en regndråbe triller roligt ned ad tindingen
    const dk = after(t, tSw - .2, 1.2);
    if (dk > 0 && dk < 1) { const x = 760 - dk * 20, y = 820 + dk * 260; blob(c, x, y, 9, 13, hexA('#fff4d8', .9)); c.strokeStyle = hexA('#fff4d8', .35); c.lineWidth = 4; c.beginPath(); c.moveTo(x + 6, 800); c.lineTo(x, y - 10); c.stroke(); }
  },
  over(c, t, lt) { rain(c, t, { n: 170, alpha: .75, ang: .1 }); },
  detail: (t, lt) => [[300, 680, 560, 700]], bloom: .4
};

// ---------------- S10 · GAVEN (I'ma let you catch up with your boy, undress you / … why I'ma bless you) ----------------
function cup(c, x, y, sc, t, side = 1) {
  // kaffekop set lidt oppefra: underkop, høj krop, hank udad, latte-hjerte i skummet
  const S = v => v * sc, top = y - S(170), rw = S(86), bw2 = S(62);
  blob(c, x + S(18), y + S(30), S(170), S(52), hexA('#000', .5));
  blob(c, x, y + S(18), S(160), S(50), '#6e5a3c'); blob(c, x, y + S(10), S(146), S(42), '#b8a27a'); blob(c, x, y + S(8), S(96), S(26), '#8a7452');
  c.strokeStyle = '#c8b48a'; c.lineWidth = S(22); c.lineCap = 'round'; c.beginPath(); c.ellipse(x + side * (rw + S(10)), top + S(78), S(34), S(46), 0, -1.4, 1.4, side < 0); c.stroke();
  c.strokeStyle = '#7a6444'; c.lineWidth = S(8); c.beginPath(); c.ellipse(x + side * (rw + S(10)), top + S(78), S(34), S(46), 0, -1.2, 1.2, side < 0); c.stroke();
  c.fillStyle = vgrad(c, x - rw, 0, x + rw, 0, [[0, '#7a6648'], [.3, '#efe2c2'], [.55, '#d8c8a0'], [1, '#6a5638']]);
  c.beginPath(); c.moveTo(x - rw, top); c.bezierCurveTo(x - rw, top + S(110), x - bw2 - S(6), y - S(10), x - bw2, y); c.lineTo(x + bw2, y); c.bezierCurveTo(x + bw2 + S(6), y - S(10), x + rw, top + S(110), x + rw, top); c.closePath(); c.fill();
  blob(c, x, y, bw2, S(16), '#8a7452');
  blob(c, x, top, rw, S(26), '#f4ead0'); blob(c, x, top + S(3), rw - S(9), S(20), '#5a3216'); blob(c, x, top + S(4), rw - S(20), S(14), '#c89a62');
  c.fillStyle = hexA('#fff4dc', .9); heartPath(c, x, top + S(6), S(34)); c.fill();
  c.strokeStyle = hexA('#fffbe8', .6); c.lineWidth = S(6); c.beginPath(); c.moveTo(x - rw + S(16), top + S(30)); c.quadraticCurveTo(x - rw + S(12), top + S(100), x - bw2 + S(6), y - S(20)); c.stroke();
  for (let i = 0; i < 3; i++) { const k = (t * .4 + i / 3) % 1; glow(c, x + Math.sin(k * 6 + i) * S(30), top - S(20) - k * S(240), S(40 + k * 40), '#f4ead8', .22 * (1 - k), 'source-over'); }
}
const S10 = {
  t0: 31.55, trans: { type: 'ripple', d: .5, x: 760, y: 900 },
  draw(c, t, lt) {
    const tC = at(14, 'catch'), tBo = at(14, 'boy'), tU = at(14, 'undress'), tBl = at(15, 'bless');
    const k = eio(lt / 5.0); cam(c, 540, 1300 - k * 20, 1.0 + k * .28);
    // regnvindue øverst + bord
    c.fillStyle = vgrad(c, 0, 0, 0, 900, [[0, '#141a1a'], [1, '#2a2618']]); c.fillRect(-300, -200, 1800, 1100);
    for (let i = 0; i < 16; i++) glow(c, rnd(i * 2.3) * 1100, 500 + rnd(i * 4.4) * 360, rr(i, 30, 70), i % 3 ? '#ffc870' : '#ff9a60', .45);
    c.fillStyle = vgrad(c, 0, 900, 0, 2000, [[0, '#4a2c12'], [.4, '#2e1a0a'], [1, '#120a04']]); c.fillRect(-300, 900, 1800, 1200);
    for (let i = 0; i < 9; i++) { c.strokeStyle = hexA('#6a4220', .5); c.lineWidth = 3; c.beginPath(); c.moveTo(-300, 960 + i * 120 + Math.sin(i) * 20); c.quadraticCurveTo(540, 930 + i * 120, 1400, 970 + i * 120); c.stroke(); }
    glow(c, 540, 1100, 520, '#e8a850', .22);
    // CATCH UP: to kopper glider sammen og skåler
    const ck = eio(after(t, tC - .2, .5)), clink = pulse(t, tBo - .05, .4);
    const tiltC = .12 * ck - .1 * clink;
    c.save(); c.translate(lerp(250, 435, ck), 1180); c.rotate(tiltC); cup(c, 0, 0, .9, t, -1); c.restore();
    c.save(); c.translate(lerp(830, 645, ck), 1180); c.rotate(-tiltC); cup(c, 0, 0, .9, t + 1, 1); c.restore();
    if (clink > 0) { glow(c, 540, 1040, 170, '#fff2c8', .85 * clink); for (let i = 0; i < 8; i++) { const a = i / 8 * 6.28; c.strokeStyle = hexA('#fff2c8', .7 * clink); c.lineWidth = 6; c.beginPath(); c.moveTo(540 + Math.cos(a) * 60, 1030 + Math.sin(a) * 60); c.lineTo(540 + Math.cos(a) * (90 + 60 * (1 - clink)), 1030 + Math.sin(a) * (90 + 60 * (1 - clink))); c.stroke(); } }
    // gaven
    const bx = 540, by = 1560, bw = 400, bh = 230, dep = 120;
    const lidUp = eout(after(t, tBl - .08, .55));
    // lys fra æsken (BLESS)
    if (lidUp > 0) {
      c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createLinearGradient(0, by - bh, 0, by - bh - 900); g.addColorStop(0, hexA('#ffe7a8', .5 * lidUp)); g.addColorStop(1, hexA('#ffd27a', 0));
      c.fillStyle = g; c.beginPath(); c.moveTo(bx - bw / 2, by - bh); c.lineTo(bx + bw / 2, by - bh); c.lineTo(bx + 380, by - bh - 900); c.lineTo(bx - 380, by - bh - 900); c.closePath(); c.fill(); c.restore();
      // vinger af lys (coverets engel)
      for (const sd of [-1, 1]) for (let f = 0; f < 9; f++) { const a = -Math.PI / 2 + sd * (.35 + f * .12), L = (260 + f * 26) * lidUp;
        c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = hexA(f % 2 ? '#e8b048' : '#ffe39a', .55 * lidUp); c.lineWidth = 30 - f * 2; c.lineCap = 'round';
        c.beginPath(); c.moveTo(bx + sd * 40, by - bh - 120); c.quadraticCurveTo(bx + sd * (120 + f * 20), by - bh - 300 - f * 10, bx + Math.cos(a) * L * 1.2 + sd * 80, by - bh - 160 + Math.sin(a) * L); c.stroke(); c.restore(); }
      glow(c, bx, by - bh - 120, 300 * lidUp, '#fff2c8', .4 * lidUp);
    }
    // æsken: front + side + top (bladguld-papir)
    c.fillStyle = vgrad(c, bx - bw / 2, 0, bx + bw / 2, 0, [[0, '#8a6224'], [.5, '#d8ac52'], [1, '#7a5420']]); c.fillRect(bx - bw / 2, by - bh, bw, bh);
    c.fillStyle = '#5a3c14'; poly(c, [[bx + bw / 2, by - bh], [bx + bw / 2 + 60, by - bh - dep * .5], [bx + bw / 2 + 60, by - dep * .5], [bx + bw / 2, by]], '#5a3c14');
    blob(c, bx + 30, by + 14, bw * .7, 30, hexA('#000', .4));
    // bånd på fronten
    const ub = eio(after(t, tU - .1, .55));
    c.fillStyle = hexA('#f4e6c0', 1 - ub); c.fillRect(bx - 20, by - bh, 40, bh); c.fillRect(bx - bw / 2, by - bh / 2 - 18, bw, 36);
    // låget (løftes og vipper af på BLESS)
    c.save(); c.translate(bx, by - bh - lidUp * 420); c.rotate(-lidUp * .5);
    c.fillStyle = vgrad(c, -bw / 2, 0, bw / 2, 0, [[0, '#a87a30'], [.5, '#f0cc72'], [1, '#9a6c28']]); poly(c, [[-bw / 2 - 20, 0], [bw / 2 + 20, 0], [bw / 2 + 80, -dep * .5 - 40], [-bw / 2 + 40, -dep * .5 - 40]], c.fillStyle);
    c.fillStyle = '#7a5420'; c.fillRect(-bw / 2 - 20, 0, bw + 40, 46);
    c.fillStyle = hexA('#f4e6c0', 1 - ub); c.fillRect(-20, -dep * .5 - 30, 40, 76);
    c.restore();
    // sløjfen: løsnes og glider af til siderne (UNDRESS)
    if (ub < 1) for (const sd of [-1, 1]) { const x = bx + sd * (40 + ub * 340), y = by - bh - 40 + ub * ub * 500, rot = sd * (.6 + ub * 2);
      c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = 1 - ub * .6; blob(c, sd * 40, 0, 70, 34, '#f4e6c0'); blob(c, sd * 30, 0, 36, 16, '#c8b890');
      c.strokeStyle = '#f4e6c0'; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(sd * 30, 90, sd * 10 + Math.sin(t * 5) * 10, 170); c.stroke(); c.restore(); }
  },
  over(c, t, lt) { motes(c, t, 60, [100, 600, 880, 1100], '255,236,180', .55); },
  detail: (t, lt) => [[300, 1250, 480, 420]], bloom: .38
};

// ---------------- S11 · REGNDANSEN (It's the way my mind fallin' away / In my heart, I know) ----------------
function rooftops(c, y0, t) {
  for (let i = 0; i < 14; i++) { const x = -200 + i * 110, h = rr(i * 3.3, 120, 420), w = rr(i * 5.1, 90, 150);
    c.fillStyle = i % 2 ? '#1a130c' : '#22190f'; c.fillRect(x, y0 - h, w, h + 400);
    if (rnd(i * 9) > .4) { c.fillStyle = '#16100a'; c.fillRect(x + w * .3, y0 - h - 60, 18, 60); }
    for (let r = 0; r < 6; r++) for (let q = 0; q < 3; q++) if (rnd(i * 31 + r * 7 + q) > .55) { c.fillStyle = hexA('#f2b860', .6 + .3 * Math.sin(t + i + r)); c.fillRect(x + 14 + q * (w - 28) / 3, y0 - h + 26 + r * 50, (w - 40) / 3 * .7, 22); } }
}
const S11 = {
  t0: 36.52, trans: { type: 'flare', d: .7, x: 540, y: 1000 },
  draw(c, t, lt) {
    const tMi = at(16, 'mind'), tFa = at(16, 'fallin'), tAw = at(16, 'away'), tH = at(17, 'heart'), tK = at(17, 'know');
    const k = eio(lt / 6.3); cam(c, 600 - k * 120, 1150 + k * 30, 1.0 + k * .2, .02 - k * .04);
    // gylden røg-himmel med den store glorie-skive
    c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#2a2010'], [.5, '#6a5228'], [.62, '#3a2c16'], [1, '#120c06']]); c.fillRect(-400, -300, 1900, 2600);
    smokeField(c, t, -300, 300, 1700, 900, [P.ochre, P.gold, P.bronze, P.sand], 24, 21, 1.6);
    glow(c, 560, 980, 520, '#fff0c0', .55); blob(c, 560, 980, 210, 210, hexA('#fff4d0', .55));
    c.strokeStyle = hexA('#fff0c0', .35 + .5 * after(t, tK - .1, .4)); c.lineWidth = 12; c.beginPath(); c.arc(560, 980, 290 + 30 * pulse(t, tK, .8), 0, 7); c.stroke();
    rooftops(c, 1360, t);
    // våd tagterrasse med spejling
    c.fillStyle = vgrad(c, 0, 1360, 0, 2000, [[0, '#4a3a20'], [1, '#120c06']]); c.fillRect(-400, 1360, 1900, 800);
    glow(c, 560, 1500, 420, '#f6d48a', .3);
    // hun danser (skifter mellem to poser på beatet, kjolen svinger)
    const bp = (t * 1.2) % 2, ph = bp < 1 ? eio(bp) : 1 - eio(bp - 1);
    let pose = lerpPose(POSE.dance, POSE.danceB, ph);
    const flip = Math.floor((t - 36.5) / 1.67) % 2 === 1;
    const fo = { x: 560, y: 1690, s: .78, dress: P.mint, dressD: '#3f5a45', skin: '#5b3a22', skinL: '#b07a44', t, sway: Math.sin(t * 3.8) * 60, hem: 80, halter: true, scarf: true, lightDir: 1, flip, earring: true, rimA: .55, rimCol: '#fff0c0' };
    // spejling i vandet
    c.save(); c.translate(0, 1690 * 2); c.scale(1, -1); c.globalAlpha = .28; figure(c, pose, fo); c.restore();
    figure(c, pose, fo);
    // MIND: en gylden spiral om hovedet
    const mk2 = after(t, tMi - .1, .5) * (1 - after(t, tFa + .3, .5));
    if (mk2 > 0) { c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = hexA('#ffe7a0', .7 * mk2); c.lineWidth = 6; c.beginPath();
      for (let i = 0; i < 90; i++) { const a = i * .2 + t * 3, r = 20 + i * 2.2; const x = 560 + Math.cos(a) * r, y = 960 + Math.sin(a) * r * .5; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); c.restore(); }
    // FALLIN' AWAY: guld-blade/maling flager af og falder
    const fk = after(t, tFa - .1, 2.2);
    if (fk > 0) for (let i = 0; i < 46; i++) { const st = rnd(i * 3.1) * .5; const kk = clamp((fk - st) / .6); if (kk <= 0) continue; const x = 560 + (rnd(i * 5.3) - .5) * 260 + Math.sin(t * 2 + i) * 40 * kk + (rnd(i) - .5) * 300 * kk, y = 900 + rnd(i * 7.7) * 700 + kk * 500;
      c.save(); c.translate(x, y); c.rotate(t * 3 + i); blob(c, 0, 0, 18, 9, hexA(i % 3 ? '#e8b850' : '#a9c7a0', (1 - kk) * .95)); c.restore(); }
    // HEART: hjertet fra baren, nu helt, med guld-sømmen der gløder
    const hk = eout(after(t, tH - .15, .5));
    if (hk > 0) { const hx = 560, hy = 1130, hs = 110 * hk; glow(c, hx, hy, 260 * hk, '#ffcf6a', .6); heartPath(c, hx, hy, hs); c.fillStyle = vgrad(c, hx, hy - hs * .5, hx, hy + hs * .4, [[0, '#ffeab0'], [1, '#d0802e']]); c.fill();
      c.strokeStyle = '#fffbe8'; c.lineWidth = 6; c.beginPath(); c.moveTo(hx - 6, hy - hs * .3); c.lineTo(hx + 14, hy - hs * .1); c.lineTo(hx - 12, hy + 4); c.lineTo(hx + 8, hy + hs * .16); c.stroke(); }
    // KNOW: en ring af lys lægger sig om hende
    const kk2 = eout(after(t, tK - .1, .6));
    if (kk2 > 0) { c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = hexA('#fff0c0', .7 * kk2); c.lineWidth = 10; c.beginPath(); c.ellipse(560, 1690, 320 * kk2, 70 * kk2, 0, 0, 7); c.stroke(); c.restore(); }
  },
  over(c, t, lt) { rain(c, t, { n: 260, alpha: 1, ang: .08, speed: 1.1 }); splashes(c, t, [0, 1560, W, 1920], 40, 1); motes(c, t, 40, [0, 600, W, 900], '255,240,200', .6); },
  detail: (t, lt) => [[380, 820, 360, 520]], bloom: .55
};
// ---------------- S12 · PARAPLYEN (You feel the same when you're with me / You know I'm all you need) ----------------
const S12 = {
  t0: 42.78, trans: { type: 'smoke', d: .6, x: 540, y: 1100 },
  draw(c, t, lt) {
    const tF = at(18, 'feel'), tSa = at(18, 'same'), tW = at(18, 'with'), tA = at(19, 'all'), tN = at(19, 'need');
    const k = eio(lt / 6.1); cam(c, 540, 1180 - k * 30, 1.0 + k * .14);
    streetNight(c, t, 1100, 1.2);
    // brostensgade (vandrette buer)
    c.strokeStyle = hexA('#5a4428', .5); c.lineWidth = 3; for (let i = 0; i < 16; i++) { const y = 1180 + i * i * 3.4; c.beginPath(); c.moveTo(-300, y); c.quadraticCurveTo(540, y - 10, 1400, y); c.stroke(); }
    glow(c, 560, 1100, 300, '#ffd890', .4);
    const lean = eio(after(t, tF - .1, .6)), arm = eio(after(t, tW - .1, .5));
    const walk = Math.sin(t * 5.2) * .5 + .5;
    const sc = .74 - k * .04, gx = 540, gy = 1640;
    // spejlinger der smelter sammen til et hjerte (SAME)
    const sm = eio(after(t, tSa - .15, .7));
    c.save(); c.globalCompositeOperation = 'lighter';
    if (sm < 1) { blob(c, gx - 70 + sm * 50, gy + 120, 60, 150, hexA('#a9c7a0', .25 * (1 - sm))); blob(c, gx + 70 - sm * 50, gy + 120, 66, 150, hexA('#c8a060', .25 * (1 - sm))); }
    if (sm > 0) { heartPath(c, gx, gy + 150, 210 * sm); c.fillStyle = hexA('#ffd890', .35 * sm); c.fill(); }
    c.restore();
    // de to bagfra under én paraply
    const wp = lerpPose(POSE.walkBack, { ...POSE.walkBack, kn: [[-32, -280], [30, -260]], ft: [[-40, -14], [36, 0]] }, walk);
    figure(c, wp, { x: gx - 70 + lean * 18, y: gy, s: sc, back: true, dress: P.mint, dressD: '#3f5a45', skin: '#5b3a22', skinL: '#b07a44', halter: true, t, rimA: .45 });
    const mp = lerpPose(POSE.holdUp, { ...POSE.holdUp, el: [[-110, -700], [120, -760]], ha: [[-170, -650], [80, -900]] }, arm);
    man(c, mp, { x: gx + 80 - lean * 18, y: gy, s: sc * 1.04, back: true, rimA: .7, topL: '#5a4630' });
    // paraplyen (gløder indefra på ALL, regnen stopper under den på NEED)
    const ux = gx + 20, uy = gy - 1000 * sc, ur = 330;
    const gl = after(t, tA - .1, .4);
    c.strokeStyle = '#0e0a06'; c.lineWidth = 10; c.beginPath(); c.moveTo(gx + 80 + 80 * sc * 1.04 * 0 + 60 * sc, gy - 900 * sc); c.lineTo(ux, uy - 40); c.stroke();
    c.fillStyle = vgrad(c, 0, uy - 180, 0, uy + 40, [[0, gl > 0 ? '#e8b85a' : '#1e1610'], [1, gl > 0 ? '#7a5420' : '#0e0a06']]);
    c.beginPath(); c.moveTo(ux - ur, uy + 30); c.quadraticCurveTo(ux - ur * .8, uy - 170, ux, uy - 190); c.quadraticCurveTo(ux + ur * .8, uy - 170, ux + ur, uy + 30);
    for (let i = 6; i >= 0; i--) { const x = ux - ur + i * ur * 2 / 6; c.quadraticCurveTo(x + ur / 6, uy + 4, x, uy + 30); } c.closePath(); c.fill();
    if (gl > 0) { glow(c, ux, uy - 40, 380, '#ffd27a', .55 * gl); glow(c, ux, uy + 200, 300, '#ffe2a0', .3 * gl); }
    for (let i = 1; i < 6; i++) { c.strokeStyle = hexA('#000', .3); c.lineWidth = 4; c.beginPath(); c.moveTo(ux, uy - 188); c.lineTo(ux - ur + i * ur * 2 / 6, uy + 26); c.stroke(); }
  },
  over(c, t, lt) {
    const tN = at(19, 'need'); const ns = after(t, tN - .1, .3);
    rain(c, t, { n: 230, alpha: .9, ang: .1, stopBox: ns > 0 ? [180, 620, 920, 1700] : null }); splashes(c, t, [0, 1600, W, 1920], 34, .9);
  },
  detail: (t, lt) => [[300, 700, 520, 900]], bloom: .5
};
// ---------------- S13 · STRANDEN (You're where I wanna be) ----------------
const S13 = {
  t0: 48.85, trans: { type: 'brush', d: .6, dir: 'up' },
  draw(c, t, lt) {
    const tWh = at(20, 'where'), tBe = at(20, 'be');
    const k = eio(lt / 2.1); cam(c, 540, 1150 - k * 40, 1.0 + k * .08);
    c.fillStyle = vgrad(c, 0, 0, 0, 1250, [[0, '#3a2e1e'], [.45, '#8a6a40'], [.8, '#e2b878'], [1, '#f6d8a0']]); c.fillRect(-300, -200, 1800, 1460);
    smokeField(c, t, -200, 300, 1500, 800, ['#c8a070', '#8a6a48', '#e8c890'], 18, 41, .6);
    // solen = glorien, lavt over havet
    const sk = 1 + .25 * pulse(t, tBe, 1.0);
    glow(c, 540, 1180, 420 * sk, '#fff0c0', .7); blob(c, 540, 1180, 120, 120, '#fff6dc');
    c.strokeStyle = hexA('#fff4d8', .45 * sk); c.lineWidth = 8; c.beginPath(); c.arc(540, 1180, 190 * sk, 0, 7); c.stroke();
    // hav med guldglitter
    c.fillStyle = vgrad(c, 0, 1240, 0, 1520, [[0, '#7a6a52'], [1, '#3a3428']]); c.fillRect(-300, 1240, 1800, 300);
    c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 60; i++) { const y = 1250 + rnd(i * 2.1) * 260, w = 30 + rnd(i * 3.3) * 90 * (1 - (y - 1250) / 400); c.fillStyle = hexA('#ffe8b0', .3 + .3 * Math.sin(t * 3 + i)); c.fillRect(540 + (rnd(i * 5.5) - .5) * (200 + (y - 1240) * 2), y, w, 5); } c.restore();
    // bølge skyller ind på WHERE
    const wv = after(t, tWh - .1, 1.0);
    c.fillStyle = vgrad(c, 0, 1500, 0, 2000, [[0, '#b08a58'], [1, '#5a4024']]); c.fillRect(-300, 1520, 1800, 600);
    c.fillStyle = hexA('#f4e6c8', .55 * (1 - wv * .5)); c.beginPath(); c.moveTo(-300, 1520); for (let x = -300; x <= 1400; x += 60) c.lineTo(x, 1540 + Math.sin(x * .02 + t * 2) * 10 + wv * 140 * Math.sin(Math.PI * wv)); c.lineTo(1400, 1520); c.closePath(); c.fill();
    // parret sidder i sandet, set bagfra
    blob(c, 545, 1790, 260, 34, hexA('#2a1a0a', .5));
    figure(c, lerpPose(POSE.sitBack, { ...POSE.sitBack, head: [24, -470] }, after(t, at(20, 'be') - .2, .6)), { x: 455, y: 1790, s: .95, back: true, noLegs: true, dress: P.mint, dressD: '#3f5a45', skin: '#5b3a22', skinL: '#b07a44', halter: true, t, rimA: .7, rimCol: '#fff0c0', hem: 10 });
    man(c, lerpPose(POSE.sitBack, { ...POSE.sitBack, el: [[-120, -300], [94, -225]], ha: [[-190, -360], [82, -110]] }, after(t, at(20, 'where') - .2, .6)), { x: 640, y: 1790, s: 1.0, back: true, noLegs: true, rimA: .7, rimCol: '#fff0c0' });
  },
  over(c, t, lt) { rain(c, t, { n: 90, alpha: .6, ang: .06, speed: .8 }); motes(c, t, 40, [0, 800, W, 700], '255,240,200', .6); },
  detail: (t, lt) => [[300, 1100, 520, 640]], bloom: .5, bloomThr: .65
};

// ---------------- S14 · FINALE (My darling, / can't you see? / I love you) ----------------
// solen stiger op og bliver coverets lysfigur; glorien bliver en guldring på LOVE; titlen males i himlen
const titleCan = mk(1080, 320);
// LOOP: finalen tilter op i coverets himmel og ender PRÆCIS i S0's første billede (samme kamera, røg, regn og glorie),
// så TikTok-loopet glider fra outroen direkte ind i "Let's get the party started".
function s14cam(t) {
  const kT = eio(after(t, 50.85, 1.25)), zb = .035 * (1 - Math.cos(2 * Math.PI * after(t, 52.1, TOTAL - 52.1))) / 2;
  return [540, lerp(2140, 1000, kT), lerp(1.0, .92, kT) + zb, kT];
}
function goldRing(c, x, y, R, spin, a = 1) {
  const rx = R * (.28 + .72 * Math.abs(Math.cos(spin))), th = R * .2;
  c.save(); c.globalAlpha = a; c.lineCap = 'round';
  // mørk kontur så ringen står mod lyset
  c.lineWidth = th * 1.5; c.strokeStyle = 'rgba(40,24,6,.55)'; c.beginPath(); c.ellipse(x, y, rx, R, 0, 0, 7); c.stroke();
  // bagkant
  c.lineWidth = th; c.strokeStyle = '#6a4818'; c.beginPath(); c.ellipse(x, y, rx, R, 0, Math.PI * .5, Math.PI * 1.5, Math.cos(spin) < 0); c.stroke();
  // forkant med guldgradient
  const g = c.createLinearGradient(x - rx, y - R, x + rx, y + R); g.addColorStop(0, '#fff3c4'); g.addColorStop(.3, '#f0c45e'); g.addColorStop(.62, '#b07a2a'); g.addColorStop(1, '#ffe7a0');
  c.strokeStyle = g; c.beginPath(); c.ellipse(x, y, rx, R, 0, -Math.PI * .5, Math.PI * .5, Math.cos(spin) < 0); c.stroke();
  c.lineWidth = th * .22; c.strokeStyle = hexA('#fffbe8', .85); c.beginPath(); c.ellipse(x - th * .15, y, rx * .96, R * .96, 0, -2.2, -1.0); c.stroke();
  // fatning + diamant på toppen
  const dy = y - R - th * .55, d = R * .4;
  c.fillStyle = '#c8963e'; c.beginPath(); c.moveTo(x - d * .45, dy + d * .5); c.lineTo(x + d * .45, dy + d * .5); c.lineTo(x + d * .25, dy + d * .05); c.lineTo(x - d * .25, dy + d * .05); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(x - d * .7, dy); c.lineTo(x - d * .4, dy - d * .38); c.lineTo(x + d * .4, dy - d * .38); c.lineTo(x + d * .7, dy); c.lineTo(x, dy + d * .75); c.closePath();
  c.lineWidth = 7; c.strokeStyle = 'rgba(40,24,6,.75)'; c.lineJoin = 'round'; c.stroke();
  c.fillStyle = '#8fb8ac'; c.beginPath(); c.moveTo(x - d * .7, dy); c.lineTo(x + d * .7, dy); c.lineTo(x, dy + d * .75); c.closePath(); c.fill();
  c.fillStyle = '#d8efe6'; c.beginPath(); c.moveTo(x - d * .25, dy); c.lineTo(x + d * .2, dy); c.lineTo(x, dy + d * .75); c.closePath(); c.fill();
  c.fillStyle = '#f4fffb'; c.beginPath(); c.moveTo(x - d * .7, dy); c.lineTo(x - d * .4, dy - d * .38); c.lineTo(x + d * .4, dy - d * .38); c.lineTo(x + d * .7, dy); c.closePath(); c.fill();
  c.strokeStyle = hexA('#9fc0b4', .7); c.lineWidth = 2; c.beginPath(); c.moveTo(x - d * .4, dy - d * .38); c.lineTo(x - d * .15, dy); c.lineTo(x, dy + d * .75); c.moveTo(x + d * .4, dy - d * .38); c.lineTo(x + d * .15, dy); c.lineTo(x, dy + d * .75); c.stroke();
  c.restore();
  return [x, dy - d * .15];
}
function s14ring(t) {
  // glorie -> guldring (falder ned på LOVE) -> tilbage til glorie (stiger op i loopets sidste sekund)
  const tL = at(22, 'love'), k = eio(after(t, tL - .12, .7)), b = eio(after(t, TOTAL - .95, .85));
  const y = lerp(lerp(985, 1200, k), 985, b), R = lerp(lerp(205, 100, k), 205, b), rx0 = lerp(lerp(150, 100, k), 150, b);
  const spin = k * Math.PI * 2 + Math.sin((t - tL) * 1.6) * .35 * k * (1 - b);
  return { x: 540, y, R, rx0, spin, k, b, solid: clamp((k - .55) / .3) * (1 - clamp(b / .45)) };
}
const S14 = {
  t0: 50.85, trans: { type: 'flare', d: .5, x: 540, y: 1000 },
  draw(c, t, lt) {
    const tD = at(21, 'darling'), tS = at(21, 'see'), tL = at(22, 'love'), tt = t - TOTAL; // tt: loop-tid (= S0's tid efter loopet)
    const [cx, cy, z, kT] = s14cam(t);
    const fig = eio(after(t, this.t0 + .45, 1.0)), sunK = 1 - fig;
    const wing = eout(after(t, tD - .2, .9)), sk = pulse(t, tS, 1.1), r = s14ring(t);
    const dim = eio(after(t, tL - .1, .6)) * (1 - r.b);
    const haloA = fig * (.25 + .6 * sk) * (1 - r.k) + .25 * r.b;
    coverSky(c, tt, z, cy, {
      pk: sk * .5, haloA, coverA: fig * (1 - .3 * dim), cs: .86 + .14 * wing,
      under: c => {
        // strandens solnedgangslys forneden (toner væk, mens kameraet tilter op)
        const hz = 1 - kT;
        if (hz > 0) { c.save(); c.globalAlpha = hz; c.fillStyle = vgrad(c, 0, 1450, 0, 2260, [[0, 'rgba(242,212,154,0)'], [.6, '#c09a62'], [1, '#f2d49a']]); c.fillRect(-400, 1450, 1900, 810); c.restore(); }
        c.fillStyle = vgrad(c, 0, 2250, 0, 2520, [[0, '#7a6a52'], [1, '#3a3428']]); c.fillRect(-400, 2250, 1900, 280);
        c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 50; i++) { const y = 2260 + rnd(i * 2.1) * 240; c.fillStyle = hexA('#ffe8b0', .3 + .3 * Math.sin(t * 3 + i)); c.fillRect(540 + (rnd(i * 5.5) - .5) * (200 + (y - 2250) * 2), y, 40 + rnd(i * 3.3) * 70, 5); } c.restore();
        c.fillStyle = vgrad(c, 0, 2510, 0, 3000, [[0, '#b08a58'], [1, '#5a4024']]); c.fillRect(-400, 2510, 1900, 600);
        blob(c, 505, 2700, 34, 70, '#20150a'); blob(c, 505, 2615, 22, 24, '#20150a'); blob(c, 578, 2696, 40, 78, '#1a1108'); blob(c, 578, 2604, 24, 26, '#1a1108');
        // solen stiger op og bliver til lysfiguren
        const sy = lerp(2200, 990, eio(after(t, this.t0 + .05, 1.2)));
        if (sunK > 0) { glow(c, 540, sy, 360, '#fff0c0', .55 * sunK); blob(c, 540, sy, 110, 110, hexA('#fff6dc', sunK)); }
      }
    });
    // SEE: stråler fra glorien
    if (sk > 0) { c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2 + t * .2; c.strokeStyle = hexA('#ffe8b0', .22 * sk); c.lineWidth = 18; c.beginPath(); c.moveTo(540 + Math.cos(a) * 240, 965 + Math.sin(a) * 300); c.lineTo(540 + Math.cos(a) * (520 + 200 * sk), 965 + Math.sin(a) * (640 + 200 * sk)); c.stroke(); } c.restore(); }
    // LOVE: glorien falder ned og bliver en guldring; til sidst stiger den op og bliver glorie igen
    if (r.k > 0) {
      glow(c, r.x, r.y, 260, '#ffd27a', .45 * r.k * (1 - r.b));
      const ea = (r.b > 0 ? 0 : .6 * (1 - r.k)) + .5 * Math.sin(Math.PI * r.b);
      if (ea > 0) { c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = hexA('#fff1c0', ea); c.lineWidth = 12; c.beginPath(); c.ellipse(r.x, r.y, r.rx0, r.R, 0, 0, 7); c.stroke(); c.restore(); }
      if (r.solid > 0) goldRing(c, r.x, r.y, r.R, r.spin, r.solid);
    }
  },
  over(c, t, lt) {
    const tL = at(22, 'love'), tt = t - TOTAL; const [cx, cy, z] = s14cam(t);
    coverSkyOver(c, tt, Math.round(lerp(150, 40, after(t, tL - .2, .8))));
    c.save(); cam(c, cx, cy, z);
    // skarp ring + diamant-glimt (efter malingen)
    const r = s14ring(t);
    if (r.solid > 0) {
      const [gx, gy] = goldRing(c, r.x, r.y, r.R, r.spin, r.solid);
      const tw = .6 + .4 * Math.sin(t * 7) ** 2, fl = pulse(t, tL + .55, .9);
      c.globalCompositeOperation = 'lighter'; c.fillStyle = hexA('#ffffff', .9 * tw * r.solid);
      for (const [L, a] of [[90 + 120 * fl, 0], [60 + 80 * fl, Math.PI / 2], [40, Math.PI / 4], [40, -Math.PI / 4]]) { c.save(); c.translate(gx, gy); c.rotate(a + t * .3); c.beginPath(); c.moveTo(-L, 0); c.lineTo(0, -3.5); c.lineTo(L, 0); c.lineTo(0, 3.5); c.closePath(); c.fill(); c.restore(); }
      c.globalAlpha = r.solid; c.drawImage(sparkTex, gx - 50, gy - 50, 100, 100);
      for (let i = 0; i < 26; i++) { const ph = (t - tL + rnd(i * 4.4) * 2) % 2; if (t < tL) break; const x = r.x + (rnd(i * 7.7) - .5) * 260 + Math.sin(ph * 3 + i) * 12, y = r.y - 40 + ph * 230; const s = rr(i, 10, 26) * (1 - ph / 2); c.globalAlpha = (1 - ph / 2) * .8 * r.solid; c.drawImage(sparkTex, x - s / 2, y - s / 2, s, s); }
      c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
    }
    // TITLEN males i himlen med guldregn (bogstav for bogstav) · offscreen så glimtet kun rammer bogstaverne
    const T0 = 51.85, word = 'Raindance', by = 1455, tc = titleCan.getContext('2d');
    tc.setTransform(1, 0, 0, 1, 0, 0); tc.clearRect(0, 0, 1080, 320); tc.font = 'italic 700 176px CGI'; tc.textBaseline = 'alphabetic';
    const tw2 = tc.measureText(word).width, oy = 230; let x = 540 - tw2 / 2; const drops = [];
    const g = tc.createLinearGradient(0, oy - 130, 0, oy + 20); g.addColorStop(0, '#fffbe6'); g.addColorStop(.45, '#f6dc8e'); g.addColorStop(.8, '#d8a94e'); g.addColorStop(1, '#a87a30');
    for (let i = 0; i < word.length; i++) {
      const ch = word[i], w = tc.measureText(ch).width, k = eout(after(t, T0 + i * .07, .42));
      if (k > 0) { tc.save(); tc.beginPath(); tc.rect(x - 30, 0, w + 60, oy - 170 + 40 + 190 * k + 0); tc.clip(); tc.fillStyle = g; tc.fillText(ch, x, oy); tc.restore(); if (k < 1) drops.push([x + w / 2, 190 * k - 170, k]); }
      x += w;
    }
    const sh = after(t, 52.9, 1.3);
    if (sh > 0 && sh < 1) { const sx = 540 - tw2 / 2 + sh * tw2; const gg = tc.createLinearGradient(sx - 90, 0, sx + 90, 0); gg.addColorStop(0, 'rgba(255,255,240,0)'); gg.addColorStop(.5, 'rgba(255,255,245,.8)'); gg.addColorStop(1, 'rgba(255,255,240,0)');
      tc.globalCompositeOperation = 'source-atop'; tc.fillStyle = gg; tc.fillRect(0, 0, 1080, 320); tc.globalCompositeOperation = 'source-over'; }
    c.save(); c.shadowColor = 'rgba(30,18,4,.75)'; c.shadowBlur = 22; c.shadowOffsetY = 6; c.drawImage(titleCan, 0, by - oy); c.restore();
    c.save(); c.globalCompositeOperation = 'lighter';
    for (const [dx, dy, k] of drops) { c.globalAlpha = 1 - k; c.drawImage(sparkTex, dx - 25, by + dy - 25, 50, 50); c.strokeStyle = 'rgba(255,232,170,.7)'; c.lineWidth = 3; c.beginPath(); c.moveTo(dx, by - 420); c.lineTo(dx, by + dy); c.stroke(); }
    c.restore();
    c.restore();
  },
  detail: () => [[300, 650, 480, 700]], bloom: .28, bloomThr: .72
};

// ---------------- OUTRO-UI: kunstner + LIKE / FØLG / SKRIV (skarpt, over malingen) ----------------
function iconHeart(c, x, y, s) { heartPath(c, x, y, s); c.fill(); }
function iconCheck(c, x, y, s) { c.beginPath(); c.moveTo(x - s * .45, y); c.lineTo(x - s * .1, y + s * .35); c.lineTo(x + s * .5, y - s * .4); c.stroke(); }
function iconBubble(c, x, y, s) { c.beginPath(); c.ellipse(x, y - s * .05, s * .55, s * .42, 0, 0, 7); c.moveTo(x - s * .3, y + s * .28); c.lineTo(x - s * .45, y + s * .55); c.lineTo(x - s * .05, y + s * .35); c.fill(); }
function drawOutro(c, t) {
  const A = after(t, 52.3, .5); if (A <= 0) return;
  c.save();
  // blød mørk røg bag rækkerne
  const g = c.createLinearGradient(0, 1300, 0, 1920); g.addColorStop(0, 'rgba(14,9,4,0)'); g.addColorStop(.35, `rgba(14,9,4,${.5 * A})`); g.addColorStop(1, `rgba(14,9,4,${.62 * A})`);
  c.fillStyle = g; c.fillRect(0, 1300, W, 620);
  c.textAlign = 'center'; c.textBaseline = 'alphabetic';
  // kunstner i spærrede kapitæler + guldlinje med diamant
  c.globalAlpha = A; c.font = '600 46px CG'; c.fillStyle = '#f3e6bd'; c.shadowColor = 'rgba(20,12,3,.8)'; c.shadowBlur = 12;
  if ('letterSpacing' in c) c.letterSpacing = '12px';
  c.fillText('DAVE  &  TEMS', 546, 1528);
  if ('letterSpacing' in c) c.letterSpacing = '0px';
  const lw = 300 * eout(after(t, 52.4, .6));
  c.strokeStyle = 'rgba(230,190,110,.8)'; c.lineWidth = 2; c.beginPath(); c.moveTo(540 - lw, 1556); c.lineTo(540 - 14, 1556); c.moveTo(540 + 14, 1556); c.lineTo(540 + lw, 1556); c.stroke();
  c.fillStyle = '#f6dc8e'; c.beginPath(); c.moveTo(540, 1546); c.lineTo(550, 1556); c.lineTo(540, 1566); c.lineTo(530, 1556); c.closePath(); c.fill();
  // rækkerne
  const rows = [[52.75, 'LIKE', 'hvis den ramte', iconHeart], [53.25, 'FØLG', 'for mere', iconCheck], [53.75, 'SKRIV', 'hvad du synes', iconBubble]];
  rows.forEach(([t0, lab, sub, ic], i) => {
    const k = eout(after(t, t0, .45)); if (k <= 0) return;
    const y = 1640 + i * 74, dx = (1 - k) * -40;
    c.globalAlpha = k; c.save(); c.translate(dx, 0);
    c.font = '600 50px CG'; const lw1 = c.measureText(lab).width; c.font = 'italic 700 46px CGI'; const lw2 = c.measureText(sub).width;
    const tot = 52 + 18 + lw1 + 22 + lw2, x0 = 540 - tot / 2;
    c.fillStyle = '#f0c45e'; c.strokeStyle = '#f0c45e'; c.lineWidth = 7; c.lineCap = 'round'; c.lineJoin = 'round';
    const pk = 1 + .25 * pulse(t, t0 + .1, .4);
    c.save(); c.translate(x0 + 26, y - 17); c.scale(pk, pk); ic(c, 0, 0, 44); c.restore();
    c.textAlign = 'left'; c.font = '600 50px CG'; c.fillStyle = '#f3e6bd'; c.fillText(lab, x0 + 70, y);
    c.font = 'italic 700 46px CGI'; c.fillStyle = '#f0c45e'; c.fillText(sub, x0 + 70 + lw1 + 22, y);
    c.restore();
  });
  const k4 = after(t, 54.25, .45);
  if (k4 > 0) { c.globalAlpha = k4; c.textAlign = 'center'; c.font = 'italic 700 40px CGI'; c.fillStyle = '#e5d5a4'; c.fillText('og ønsk det næste nummer', 540, 1640 + 3 * 74 - 8); }
  c.restore();
}

const SC = [S0, S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14];
TEXT_OPT[3] = { ks: .78 };
