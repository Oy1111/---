// ============ 14 stof-scener: hver er et stykke voksprint med sit eget repeat og helte-motiv ============
// koordinater er STOF-koordinater; kameraet (u,v,s,a) bestemmer udsnittet. Ved s=1 er skærm-y = 960 + (y − v).
const WASH = 53.86; // alt farvet i portræt-stoffet vaskes tilbage til voks før loopet
// små reserve-motiver i portræt-stoffet
const miniHand = (x, y, s) => multi(ell(x, y + s * .25, s * .55, s * .5), ...[-.42, -.14, .14, .42].map((o, i) => rrectP(x + o * s - s * .12, y - s * (.95 - Math.abs(o) * .3), s * .24, s * .9, s * .12)), rrectP(x - s * .86, y - s * .05, s * .5, s * .22, s * .11));
const cherry = (x, y, s) => multi(circ(x - s * .34, y + s * .32, s * .38), circ(x + s * .34, y + s * .4, s * .38));
function patHearts(cam, gr, c1, c2, t, t0, cx, cy) {
  ground(cam, gr);
  repeat(cam, 150, 130, (x, y, i, j) => { const d = Math.hypot(x - cx, y - cy), k = t0 ? dyeK(t, t0 + d / 1400, .3) : 0, sz = 30 + 6 * Math.sin(i + j * 2);
    waxDye(heartP(x, y, sz), (i + j) & 1 ? c1 : c2, k, x, y, sz * 1.4, 4); dye(circ(x + 75, y + 65, 6), P.saffron); });
}
function patZig(cam, gr, cols, cell = 90) {
  ground(cam, gr); const [x0, y0, x1, y1] = viewRect(cam, 160);
  for (let j = Math.floor(y0 / cell); j <= Math.ceil(y1 / cell); j++) { const y = j * cell, col = cols[pmod(j, cols.length)], zz = x => y + 34 * (Math.abs(pmod(x, 120) - 60) / 60 - .5);
    D.save(); D.fillStyle = col; D.beginPath(); D.moveTo(x0, y + cell); for (let x = Math.floor(x0 / 60) * 60; x <= x1 + 120; x += 60) D.lineTo(x, zz(x)); D.lineTo(x1 + 120, y + cell); D.closePath(); D.fill(); D.restore();
    K.save(); K.strokeStyle = P.cocoa; K.lineWidth = 5; K.beginPath(); for (let x = Math.floor(x0 / 60) * 60; x <= x1 + 120; x += 60) K.lineTo(x, zz(x)); K.stroke(); K.restore(); }
}
function patTiles(cam, gr, c1, c2, cell = 200) {
  ground(cam, gr);
  repeat(cam, cell, cell, (x, y, i, j) => { motif(rrectP(x - cell * .42, y - cell * .42, cell * .84, cell * .84, 24), c1, 4); motif(circ(x, y, cell * .26), c2, 4); motif(starP(x, y, cell * .14, cell * .06, 4, 0), P.wax, 3); }, false);
}
function border(cam, y, h, col1, col2) { const [x0, , x1] = viewRect(cam, 100); dye(rect(x0, y - h / 2, x1 - x0, h), col1); for (let x = Math.floor(x0 / 60) * 60; x < x1; x += 60) motif(diamondP(x + 30, y, h * .36), col2, 3); keyS(lineP(x0, y - h / 2, x1, y - h / 2), 5); keyS(lineP(x0, y + h / 2, x1, y + h / 2), 5); }

const SCN = [
  // ---------- S0 · portræt-stoffet (åbning + loop-slut) ----------
  { acc: P.saffron, acc2: P.fuchsia,
    cam: t => camPath([[0, 0, -50, .965, 0], [3.95, 8, -32, 1.02, .01], [49.8, -12, -20, .99, -.012], [TOTAL, 0, -50, .965, 0]], t, 0),
    draw(t, cam) {
      const wash = 1 - after(t, WASH, .3);
      const TW = [T(0, 'bad'), T(0, 'like'), T(23, 'look'), T(23, 'touch'), T(23, 'taste')], CO = [P.saffron, P.fuchsia, P.turq, P.orange, P.red];
      ground(cam, P.indigo);
      repeat(cam, 250, 216, (x, y, i, j) => {
        for (let r = 92, q = 0; r > 14; r -= 19, q++) dye(circ(x, y, r), q % 2 ? P.indigoL : P.indigoD); keyS(circ(x, y, 96), 5); dye(circ(x, y, 12), P.turq);
        const mx = x, my = y + 144, ty = pmod(i + 2 * j, 5), d = Math.hypot(mx, my), k = (t > TW[ty] - .1 ? dyeK(t, TW[ty] + d / 2600) : 0) * wash;
        const p = [starP(mx, my, 42, 18), heartP(mx, my + 4, 36), almondP(mx, my, 44, 20), miniHand(mx, my + 6, 40), cherry(mx, my + 6, 40)][ty];
        waxDye(p, CO[ty], k, mx, my, 50, 5);
        if (ty === 2) { dye(circ(mx, my, 13), k > .5 ? P.indigoD : P.waxD); }
        if (ty === 4) keyS(c => { c.moveTo(mx - 14, my + 4); c.quadraticCurveTo(mx, my - 40, mx + 6, my - 44); c.moveTo(mx + 14, my + 6); c.quadraticCurveTo(mx + 8, my - 30, mx + 6, my - 44); }, 4);
      });
      // solstråler bag medaljonen
      const rot = .04 * per(t, 1);
      for (let i = 0; i < 36; i++) { const a0 = rot + i * TAU / 36, a1 = a0 + TAU / 72; dye(poly([0, 0, Math.cos(a0) * 560, Math.sin(a0) * 560 * 1.12, Math.cos(a1) * 560, Math.sin(a1) * 560 * 1.12]), i & 1 ? P.saffronD : P.saffron); }
      // takket ramme
      dye(ell(0, 0, 350, 420), P.fuchsia);
      for (let i = 0; i < 34; i++) { const a = i * TAU / 34, x = Math.cos(a) * 348, y = Math.sin(a) * 418; motif(circ(x, y, 34), P.fuchsia, 6); dye(circ(x, y, 10), P.saffron); }
      dye(ell(0, 0, 350, 420), P.fuchsia); for (let i = 0; i < 34; i++) { const a = (i + .5) * TAU / 34; dye(circ(Math.cos(a) * 340, Math.sin(a) * 410, 6), P.wax); }
      motif(ell(0, 0, 318, 388), P.saffron, 6); motif(ell(0, 0, 302, 372), P.indigo, 5);
      // portrættet
      const im = IMG.ndPost; if (im) { D.save(); D.beginPath(); ell(0, 0, 300, 370)(D); D.clip(); const sc = .64; D.drawImage(im, -720 * sc, -690 * sc, 1400 * sc, 1400 * sc); D.restore(); }
      keyS(ell(0, 0, 301, 371), 7);
      // to store hjerter: "Only you … and me"
      const kO = dyeK(t, T(24, 'only')) * wash, kY = dyeK(t, T(24, 'you')) * wash;
      for (const [sx, k, col] of [[-1, kO, P.fuchsia], [1, kY, P.red]]) tf(sx * 430, 140, sx * .12, 1 + .12 * pulse(t, T(24, 'me'), .6), () => { waxDye(heartP(0, 0, 92), col, k, 0, 0, 120, 8); waxDye(heartP(0, 0, 46), P.pink, k, 0, 0, 60, 4); });
      // banneret: NDOTZ → (outro) EMBRACE IT → NDOTZ
      const ban = (col, txt, fs) => { for (const sx of [-1, 1]) motif(poly([sx * 250, 380, sx * 400, 378, sx * 360, 430, sx * 404, 480, sx * 250, 482]), mixHex(col, P.cocoa, .3), 6);
        motif(c => { c.moveTo(-310, 352); c.quadraticCurveTo(0, 326, 310, 352); c.lineTo(310, 456); c.quadraticCurveTo(0, 430, -310, 456); c.closePath(); }, col, 7);
        dyeText(txt, 0, 398, `400 ${fs}px SHR`, col === P.saffron ? P.indigo : P.wax, P.cocoa, 5, 4); };
      ban(P.saffron, 'NDOTZ', 76);
      const kT = after(t, OUTRO.title, .45) * (1 - after(t, WASH - .05, .3));
      if (kT > 0) { D.save(); K.save(); for (const c of [D, K]) { c.beginPath(); c.arc(-320 + 640 * 0, 404, 760 * eout(kT), 0, TAU); c.clip(); } ban(P.fuchsia, 'EMBRACE IT', 60); D.restore(); K.restore(); }
      hit(t, T(0, 'bad'), 0, 0, 420, 20); hit(t, T(0, 'like'), 0, 0, 420, 16); hit(t, T(24, 'me'), 0, 0, 480, 26, .7); hit(t, OUTRO.title, 0, 404, 300, 18);
      for (const w of [T(23, 'look'), T(23, 'touch'), T(23, 'taste')]) hit(t, w, 0, 0, 500, 14);
    } },
  // ---------- S1 · cowgirl → face card → engel/djævel-mønt ----------
  { acc: P.fuchsia, acc2: P.leaf,
    cam: t => camPath([[3.9, 0, -1430, .95, -.025], [5.5, 12, -1400, .985, -.015], [5.97, 0, -170, .97, .02], [7.86, -12, -150, 1.0, .015], [8.2, 24, 780, .9, -.01], [10.2, 34, 800, .94, -.02]], t, 1),
    draw(t, cam) {
      patLeafFans(cam, P.saffron, P.leaf, P.leafD, P.fuchsia);
      tf(-150, -1540, -.06 + .04 * Math.sin(t * 2), 1.45, () => cowboyHat(dyeK(t, T(1, 'cowgirl')), dyeK(t, T(1, 'cowgirl') + .15)));
      const rk = after(t, T(1, 'ride') - .05, .01) ? Math.sin((t - T(1, 'ride')) * 6) * .16 * Math.exp(-Math.max(0, t - T(1, 'ride')) * .6) : 0;
      tf(90, -1080, rk, 1.35, () => rockingHorse(dyeK(t, T(1, 'cowgirl') + .2, .5), dyeK(t, T(1, 'ride'))));
      tf(-150, -10, -.08, 1.45, () => playingCard(dyeK(t, T(2, 'face')), 1 - eio(after(t, T(2, 'face') - .2, .3))));
      tf(0, 250, 0, 1.25, () => stamp(after(t, T(2, 'valid') - .02, .25), 'VALID'));
      tf(250, 420, .1, 1.5 * (1 + .1 * pulse(t, T(2, 'lips'), .4)), () => lips(dyeK(t, T(2, 'lips'))));
      tf(40, 1040, .05 * Math.sin(t * 2.3), 1.3, () => angelDevilCoin(dyeK(t, T(3, 'innocent')), dyeK(t, T(3, 'freak')), t));
      hit(t, T(1, 'cowgirl'), -170, -1520, 260, 22); hit(t, T(1, 'ride'), 110, -1090, 300, 24); hit(t, T(2, 'face'), -170, 0, 260, 18); hit(t, T(2, 'card'), -170, 0, 280, 22);
      hit(t, T(2, 'valid'), -60, 150, 200, 20); hit(t, T(2, 'lips'), 240, 340, 220, 26); hit(t, T(3, 'innocent'), 40, 1000, 300, 18); hit(t, T(3, 'freak'), 40, 1000, 320, 28);
    } },
  // ---------- S2 · 10 ud af 10 ----------
  { acc: P.saffron, acc2: P.turq,
    cam: t => camPath([[9.5, 0, -40, 1.02, .05], [12.6, 0, -110, .88, -.04]], t, 2),
    draw(t, cam) {
      patBands(cam, P.fuchsia, [P.fuchsiaD, P.pink, P.fuchsia, P.saffron, P.fuchsiaD]);
      const t1 = T(4, 'ten'), t2 = T(4, 'ten', 1);
      dye(circ(0, 130, 470), P.indigo); keyS(circ(0, 130, 470), 8); for (let i = 0; i < 48; i++) { const q = i * TAU / 48; dye(circ(Math.cos(q) * 440, 130 + Math.sin(q) * 440, 9), P.saffron); }
      for (let i = 0; i < 10; i++) { const q = -Math.PI / 2 + (i + .5) * TAU / 10, x = Math.cos(q) * 370, y = 130 + Math.sin(q) * 370, k = dyeK(t, t1 + (t2 - t1) * i / 9, .22);
        tf(x, y, q + Math.PI / 2, 1 + .3 * pulse(t, t1 + (t2 - t1) * i / 9, .3), () => waxDye(starP(0, 0, 46, 19), P.saffron, k, 0, 0, 50, 5)); }
      const ten = (x, y, s, col, k) => tf(x, y, -.06, s, () => { waxDye(poly([-120, -110, -70, -140, -40, -140, -40, 140, -100, 140, -100, -70, -130, -60]), col, k, -80, 0, 200, 8);
        waxDye(ringE(80, 0, 100, 140, 58), col, k, 80, 0, 200, 8); });
      ten(0, -40, 1, P.saffron, dyeK(t, t1)); ten(0, 300, 1, P.turq, dyeK(t, t2));
      waxDye(rrectP(-230, 118, 460, 26, 12), P.wax, 1, 0, 0, 1, 6);
      dyeText('OUT OF', 0, 131, '400 26px LIL', P.indigo);
      hit(t, t1, 0, -40, 300, 28); hit(t, t2, 0, 300, 300, 28);
    } },
  // ---------- S3 · vækkeur (TikTok) → øje bag blade (hide) ----------
  { acc: P.saffron, acc2: P.orange,
    cam: t => camPath([[12.0, 0, -200, .95, .03], [13.95, 10, -170, 1.0, 0], [14.4, 900, 40, .98, -.03], [17.1, 880, 60, 1.04, -.05]], t, 3),
    draw(t, cam) {
      patBubbles(cam, P.turq, P.sky, P.turqD, P.orange);
      const tr = T(5, 'ticktock');
      tf(0, 0, 0, 1.3 * (1 + .06 * pulse(t, T(5, 'tiktok'), .4)), () => alarmClock(dyeK(t, T(5, 'tiktok')), dyeK(t, tr), t, t > tr - .03 ? clamp((t - tr) / 1.2) : 0));
      const th = T(6, 'hide'), hk = eio(after(t, th - .06, .45));
      tf(900, 250, 0, 1.15, () => {
        const open = .08 + .92 * eout(after(t, T(6, 'know') - .1, .3));
        dye(circ(0, 0, 250), P.leafD); keyS(circ(0, 0, 250), 6);
        eyeMotif(dyeK(t, T(6, 'know')), open, P.indigo, P.turq, 170, 80);
        for (let i = 0; i < 7; i++) { const q = i * TAU / 7 + .3, r = lerp(340, 200, hk); bigLeaf(Math.cos(q) * r, Math.sin(q) * r, 260, 70, q + Math.PI + lerp(.5, .15, hk) * (i & 1 ? 1 : -1), i & 1 ? P.leaf : P.lime, dyeK(t, th + i * .03)); }
      });
      hit(t, T(5, 'tiktok'), 0, 0, 280, 22); hit(t, tr, 0, 0, 320, 30); hit(t, T(6, 'know'), 900, 250, 260, 24); hit(t, th, 900, 250, 340, 28);
    } },
  // ---------- S4 · talje-perler ----------
  { acc: P.saffron, acc2: P.fuchsia,
    cam: t => camPath([[16.5, 0, -120, 1.0, -.03], [18.5, 0, -90, 1.06, .03]], t, 4),
    draw(t, cam) {
      patWaves(cam, P.orange, [P.orange, P.saffron, P.fuchsia, P.red, P.saffronD], 110);
      const tw = T(7, 'waist'), BC = [P.saffron, P.fuchsia, P.turq, P.leaf, P.red, P.wax];
      for (let s = 0; s < 4; s++) { const y0 = -60 + s * 120, sag = 160 - s * 18, ph = s * .7, n = 26;
        const sw = 24 * Math.sin(t * 5.2 + ph) + 40 * pulse(t, tw, .8) * Math.sin(t * 9 + s), sx = 30 * Math.sin(t * 3.1 + ph);
        const pt = q => { const x = lerp(-560, 560, q) + sx * Math.sin(q * Math.PI), y = y0 + sag * Math.sin(q * Math.PI) + sw * Math.sin(q * Math.PI); return [x, y]; };
        keyS(c => { for (let i = 0; i <= 40; i++) { const [x, y] = pt(i / 40); i ? c.lineTo(x, y) : c.moveTo(x, y); } }, 4);
        for (let i = 0; i <= n; i++) { const q = i / n, [x, y] = pt(q), k = dyeK(t, tw + q * .35 + s * .06, .2), r = i % 5 === 2 ? 22 : 15;
          waxDye(i % 5 === 2 ? diamondP(x, y, r * 1.3) : circ(x, y, r), BC[(i + s * 2) % BC.length], k, x, y, r * 1.3, 4); }
        if (s === 2) { const [x, y] = pt(.5); tf(x, y + 30, .1 * Math.sin(t * 5.2), 1, () => { waxDye(ell(0, 30, 34, 50), P.wax, 1, 0, 0, 1, 6); keyS(lineP(0, -6, 0, 70), 4); for (let i = -3; i <= 3; i++) keyS(lineP(-8, 30 + i * 10, 8, 30 + i * 10), 2); }); }
      }
      hit(t, tw, 0, 160, 420, 26, .7);
    } },
  // ---------- S5 · krone, kulører og den perfekte sten ----------
  { acc: P.saffron, acc2: P.turq,
    cam: t => camPath([[18.0, 0, -40, 1.25, -.03], [21.5, 0, 0, 1.13, .03]], t, 5),
    draw(t, cam) {
      patSuits(cam, P.indigo, P.indigoL, P.indigoD);
      dye(ell(0, 110, 430, 520), P.indigoL); keyS(ell(0, 110, 430, 520), 6); dye(ell(0, 110, 380, 470), P.indigoD); keyS(ell(0, 110, 380, 470), 4); for (let i = 0; i < 44; i++) { const q = i * TAU / 44; motif(circ(Math.cos(q) * 405, 110 + Math.sin(q) * 495, 9), P.saffron, 3); }
      tf(0, -110, 0, 1 + .06 * pulse(t, T(8, 'face'), .4), () => crown(dyeK(t, T(8, 'face')), dyeK(t, T(8, 'valid'))));
      const tc = T(8, 'card'); [[spadeP, -300, -120, P.wax], [heartP, 300, -120, P.red], [diamondP, -300, 250, P.red], [clubP, 300, 250, P.wax]].forEach(([fn, x, y, col], i) =>
        tf(x, y, .2 * Math.sin(t * 2 + i), 1 + .25 * pulse(t, tc + i * .05, .35), () => waxDye(fn(0, 0, 60), col === P.wax ? P.leaf : col, dyeK(t, tc + i * .05), 0, 0, 80, 6)));
      const tp = T(8, 'perfect'); tf(0, 260, 0, 1 + .08 * pulse(t, tp, .5), () => gem(dyeK(t, tp), 1.1));
      for (const [x, y, d] of [[-120, 170, 0], [140, 210, .08], [60, 380, .14]]) { const k = pulse(t, tp + d, .7); if (k > 0) tf(x, y, 0, k, () => motif(sparkP(0, 0, 60), P.wax, 3)); }
      hit(t, T(8, 'face'), 0, -110, 300, 22); hit(t, tc, 0, 60, 400, 16); hit(t, T(8, 'valid'), 0, -200, 260, 18); hit(t, tp, 0, 260, 300, 30);
    } },
  // ---------- S6 · timeglas + vægt (patient / worth) → Birkin + flyvende mønter (earn) ----------
  { acc: P.saffron, acc2: P.fuchsia,
    cam: t => camPath([[20.9, 0, -200, .95, .02], [22.9, -10, -170, .98, -.01], [23.5, 0, 900, .95, .02], [25.6, 10, 920, 1.0, -.02]], t, 6),
    draw(t, cam) {
      patSpeckle(cam, P.leaf, P.lime, P.saffron);
      const tp = T(9, 'patient'), tw = T(9, 'worth');
      tf(-250, 0, 0, 1.15, () => hourglass(dyeK(t, tp), clamp((t - tp) / 3.2)));
      tf(250, 50, 0, 1.1, () => balance(dyeK(t, tw), eout(after(t, tw, .6)) * (1 + .3 * Math.exp(-(t - tw) * 3) * Math.sin((t - tw) * 18) * (t > tw))));
      const tb = T(10, 'birkin'), te = T(10, 'earn');
      tf(0, 1140, 0, 1.3 * (1 + .05 * pulse(t, tb, .4)), () => handbag(dyeK(t, tb), 'BIRKIN'));
      for (const [x, y, d] of [[-280, 820, 0], [0, 740, .08], [270, 830, .16]]) { const k = after(t, te + d - .05, 1.4); tf(x + 30 * Math.sin(t * 3 + x), y - 260 * eout(k), .1 * Math.sin(t * 4 + x), 1, () => wingedCoin(dyeK(t, te + d), Math.sin(t * 16 + x))); }
      hit(t, tp, -240, 0, 260, 20); hit(t, tw, 250, 40, 280, 24); hit(t, tb, 0, 1120, 320, 26); hit(t, te, 0, 800, 380, 20);
    } },
  // ---------- S7 · ild + ovn (fire / furnace) → bil om natten (pull up / night / purpose) ----------
  { acc: P.saffron, acc2: P.orange,
    cam: t => camPath([[25.0, 0, -220, .96, .02], [26.62, 0, -190, 1.0, -.01], [27.0, 0, 1130, .96, 0], [29.6, -20, 1150, 1.02, .03]], t, 7),
    draw(t, cam) {
      patScallop(cam, P.red, P.orange, 150);
      const nightY = 640; D.save(); K.save(); for (const c of [D, K]) { c.beginPath(); c.rect(-5000, nightY, 10000, 6000); c.clip(); }
      ground(cam, P.indigoD); const tn = T(12, 'night');
      repeat(cam, 130, 120, (x, y, i, j) => { const k = dyeK(t, tn + Math.abs(x) / 2400 + hash2(i, j) * .2); waxDye(starP(x, y, 14 + 8 * hash2(j, i), 6), P.saffron, k * (.6 + .4 * Math.sin(t * 6 + i * 3 + j)), x, y, 26, 3); });
      D.restore(); K.restore(); border(cam, nightY, 70, P.saffron, P.fuchsia);
      const tf_ = T(11, 'fire'), tu = T(11, 'furnace');
      tf(0, 190, 0, 1.15 * (1 + .05 * pulse(t, tu, .5)), () => furnace(dyeK(t, tu), dyeK(t, tu + .1) * (.85 + .15 * Math.sin(t * 17))));
      tf(0, -60, 0, 1.2, () => flames(dyeK(t, tf_), t, 1 + .25 * eout(after(t, tu, .4))));
      waxDye(crescentP(260, 930, 110), P.saffron, dyeK(t, tn), 260, 930, 150, 7);
      const tpu = T(12, 'pull'), tup = T(12, 'up'), drive = eout(after(t, tpu - .25, .5)), bnc = t > tup ? Math.sin((t - tup) * 22) * 10 * Math.exp(-(t - tup) * 5) : 0;
      const tpp = T(12, 'purpose'), kl = dyeK(t, tpp, .25);
      tf(lerp(-900, -40, drive), 1360 + bnc, 0, 1, () => {
        if (kl > 0) { D.save(); D.globalAlpha = .85 * kl; D.fillStyle = P.saffron; D.beginPath(); D.moveTo(258, -14); D.lineTo(760, -150); D.lineTo(760, 130); D.closePath(); D.fill(); D.restore(); keyS(c => { c.moveTo(258, -14); c.lineTo(760, -150); c.moveTo(258, 2); c.lineTo(760, 130); }, 4, P.cocoa, kl); }
        car(dyeK(t, tup), kl, -drive * 14);
      });
      hit(t, tf_, 0, -60, 320, 24); hit(t, tu, 0, 160, 360, 26); hit(t, tup, -40, 1360, 300, 24); hit(t, tn, 260, 930, 280, 18); hit(t, tpp, 300, 1360, 340, 22);
    } },
  // ---------- S8 · øjenkontakt (eye / contact / flirting) ----------
  { acc: P.fuchsia, acc2: P.indigo,
    cam: t => camPath([[29.0, 0, -200, .95, 0], [32.6, 0, -180, 1.08, -.03]], t, 8),
    draw(t, cam) {
      patStripes(cam, P.saffron, [P.saffron, P.saffronD, P.wax, P.orange], 64, .6);
      const te = T(13, 'eye'), tc = T(13, 'contact'), tf_ = T(13, 'flirting');
      dye(ell(0, 40, 520, 330), P.fuchsia); keyS(ell(0, 40, 520, 330), 7); for (let i = 0; i < 40; i++) { const q = i * TAU / 40; dye(circ(Math.cos(q) * 495, 40 + Math.sin(q) * 308, 8), P.saffron); }
      const wink = Math.max(pulse(t, tf_, .45), 0);
      for (const [sx, k] of [[-1, dyeK(t, te)], [1, dyeK(t, tc)]]) tf(sx * 235, 40, 0, 1, () => {
        keyS(c => { c.moveTo(-150, -150); c.quadraticCurveTo(0, -220 - (sx > 0 ? 30 * wink : 0), 150, -150); }, 16);
        eyeMotif(k, sx > 0 ? 1 - .94 * wink : 1, P.indigo, P.turq, 190, 86);
      });
      if (t > tc - .05) { const k = after(t, tc - .05, .25); for (let i = 0; i < 6; i++) { const x = lerp(-120, 120, i / 5); if (i / 5 <= k) motif(circ(x, 40, 9), P.wax, 3); } }
      for (const [x, y, d] of [[300, -180, 0], [390, -260, .1], [230, -300, .2]]) { const k = after(t, tf_ + d, .5); if (k > 0) tf(x, y - 60 * eout(k), .2, 1, () => waxDye(heartP(0, 0, 34), P.red, dyeK(t, tf_ + d), 0, 0, 40, 5)); }
      hit(t, te, -235, 40, 240, 24); hit(t, tc, 235, 40, 240, 24); hit(t, tf_, 235, 0, 280, 26);
    } },
  // ---------- S9 · bølger + surfbræt ----------
  { acc: P.saffron, acc2: P.turq,
    cam: t => camPath([[32.0, -60, -100, .98, -.04], [34.1, 60, -120, 1.04, .04]], t, 9),
    draw(t, cam) {
      const ts = T(14, 'surfing'), ks = dyeK(t, ts);
      ground(cam, P.turq); repeat(cam, 210, 170, (x, y, i, j) => { if (y < 40) keyS(c => { const s = 16 + 8 * hash2(i, j); c.moveTo(x - s, y - s * .2); c.quadraticCurveTo(x - s * .4, y - s * .7, x, y); c.quadraticCurveTo(x + s * .4, y - s * .7, x + s, y - s * .2); }, 5, P.wax); });
      waxDye(circ(260, -160, 150), P.saffron, ks, 260, -160, 200, 8); for (let i = 0; i < 16; i++) { const q = i * TAU / 16 + t * .3; keyS(lineP(260 + Math.cos(q) * 170, -160 + Math.sin(q) * 170, 260 + Math.cos(q) * 210, -160 + Math.sin(q) * 210), 6, P.cocoa, ks); }
      const [x0, , x1] = viewRect(cam, 200), C = [P.sky, P.turq, P.turqD, P.indigoL, P.indigo];
      for (let r = 0; r < 9; r++) { const y = 60 + r * 90, ph = t * (2.2 + r * .15) + r, col = C[r % C.length], kk = dyeK(t, ts + r * .04, .3);
        const yy = x => y + 26 * Math.sin(x / 90 + ph);
        D.save(); D.fillStyle = mixHex(P.wax, col, kk); D.beginPath(); D.moveTo(x0, 3000); for (let x = x0; x <= x1; x += 16) D.lineTo(x, yy(x)); D.lineTo(x1, 3000); D.closePath(); D.fill(); D.restore();
        keyS(c => { for (let x = x0; x <= x1; x += 16) x === x0 ? c.moveTo(x, yy(x)) : c.lineTo(x, yy(x)); }, 6);
        for (let x = Math.floor(x0 / 90) * 90; x < x1; x += 90) { const cx = x + 45 * (r & 1); keyS(arcP(cx, yy(cx) + 30, 20, Math.PI, TAU), 4, P.wax); } }
      const bx = lerp(-260, 240, eio(after(t, ts - .2, 1.3))), by = 60 + 26 * Math.sin(bx / 90 + t * 2.2) - 30;
      tf(bx, by, -.18 + .08 * Math.sin(t * 6), 1.5, () => { waxDye(ell(0, 0, 210, 34), P.fuchsia, ks, -100, 0, 260, 8); waxDye(rect(-200, -6, 400, 12), P.saffron, ks, 0, 0, 220, 0); keyS(lineP(-150, 34, -130, 60), 6); });
      hit(t, ts, 0, 100, 420, 28, .7);
    } },
  // ---------- S10 · radiobiler (bumper / twerk) → radiobil + shekere (bumper / shake) ----------
  { acc: P.lime, acc2: P.turq,
    cam: t => camPath([[33.4, 0, -160, .95, .03], [35.3, 10, -140, 1.0, -.01], [35.9, 0, 950, .95, .02], [37.8, 0, 970, 1.02, -.02]], t, 10),
    draw(t, cam) {
      patZig(cam, P.pink, [P.pink, P.fuchsia, P.saffron, P.fuchsiaD, P.wax]);
      const b1 = T(15, 'bumper'), tw = T(15, 'twerk'), b2 = T(16, 'bumper'), sh = T(16, 'shake');
      const slam = t < tw ? eio(after(t, tw - .3, .3)) : Math.exp(-(t - tw) * 4) * Math.cos((t - tw) * 14);
      tf(-280 + 110 * slam, 80, -.06 * slam, .85, () => bumperCar(P.turq, dyeK(t, b1)));
      tf(280 - 110 * slam, 80, .06 * slam, [-.85, .85], () => bumperCar(P.saffron, dyeK(t, tw)));
      for (let i = 0; i < 6; i++) { const k = pulse(t, tw + i * .03, .5); if (k > 0) { const q = i * TAU / 6; tf(Math.cos(q) * 120 * k, 40 + Math.sin(q) * 120 * k, q, k, () => motif(sparkP(0, 0, 50), P.wax, 3)); } }
      tf(-200, 1300, 0, .8 * (1 + .1 * pulse(t, b2, .4)), () => bumperCar(P.leaf, dyeK(t, b2)));
      tf(200, 1020, 0, .9, () => shekere(dyeK(t, sh), t, clamp(1 - Math.abs(t - sh - .4) / .7) * (t > sh - .05)));
      hit(t, b1, -280, 80, 300, 22); hit(t, tw, 0, 80, 380, 32); hit(t, b2, -200, 1300, 280, 22); hit(t, sh, 200, 1020, 320, 28);
    } },
  // ---------- S11 · telefonen vibrerer → omfavnelsen (titel-ordet) ----------
  { acc: P.pink, acc2: P.saffron,
    cam: t => camPath([[37.2, 0, -150, 1.0, 0], [38.4, 0, -170, 1.05, 0], [40.3, 0, -160, .92, .03]], t, 11),
    draw(t, cam) {
      const tv = T(17, 'vibrate'), te = T(17, 'embrace');
      patHearts(cam, P.indigoD, P.fuchsia, P.pink, t, te + .1, 0, 0);
      const close = eio(after(t, te - .12, .45));
      tf(0, 0, 0, 1 + .06 * pulse(t, te, .6), () => hug(dyeK(t, te), close));
      tf(0, -10 - 40 * close, 0, lerp(.62, .36, close), () => phone(dyeK(t, tv), t, clamp(1 - Math.abs(t - tv - .3) / .55) * (t > tv - .05)));
      hit(t, tv, 0, 0, 260, 22); hit(t, te, 0, 0, 520, 40, .8);
    } },
  // ---------- S12 · stork med bylt (baby / make) → fodspor (first step …) + slik (naked) → flaske + glas (Henny / wasted) ----------
  { acc: P.saffron, acc2: P.fuchsia,
    cam: t => camPath([[39.7, -40, -200, .95, -.02], [41.25, -20, -180, 1.0, 0], [41.58, 0, 1100, .95, .03], [43.6, 0, 1120, 1.0, 0], [44.15, 0, 2430, .96, -.02], [46.6, 10, 2450, 1.02, .02]], t, 12),
    draw(t, cam) {
      patTiles(cam, P.sky, P.turq, P.wax);
      const tb = T(18, 'baby'), tm = T(18, 'make');
      tf(-140, 0, 0, 1.2, () => stork(dyeK(t, tm), dyeK(t, tb), t));
      for (const [x, y, d] of [[60, -260, 0], [250, -300, .08], [380, -180, .16]]) { const k = after(t, tm + d - .05, .5); if (k > 0) tf(x, y, .15, .6 + .4 * backOut(k), () => waxDye(heartP(0, 0, 40), P.fuchsia, dyeK(t, tm + d), 0, 0, 50, 5)); }
      const steps = [T(19, 'first'), T(19, 'step'), T(19, 'next'), T(19, 'step', 1)];
      [0, 1, 2, 3].map(i => [-330 + 171 * i + (i & 1 ? 44 : -44) * .514, 1610 - 103 * i + (i & 1 ? 44 : -44) * .857, .98]).forEach(([x, y, a], i) => tf(x, y, a, 1.1 * (1 + .25 * pulse(t, steps[i], .3)), () => footprint(dyeK(t, steps[i], .2), i & 1 ? P.indigo : P.fuchsia, i & 1 ? -1 : 1)));
      const tn = T(19, 'naked'); tf(170, 1000, -.2, 1.4, () => sweet(dyeK(t, tn), eout(after(t, tn - .05, .4))));
      const th = T(20, 'henny'), tw = T(20, 'wasted'), wob = t > tw - .05 ? Math.sin((t - tw) * 9) * .14 * Math.exp(-(t - tw) * 1.2) : 0;
      tf(-170, 2640, wob * .5, 1.25, () => bottle(dyeK(t, th), 'HENNY'));
      const clink = t > tw - .15 ? pulse(t, tw - .15, .5) : 0;
      tf(150 - 30 * clink, 2720, 0, 1.2, () => glass(dyeK(t, tw), .25 * clink + wob));
      tf(350 + 30 * clink, 2710, 0, 1.2, () => glass(dyeK(t, tw + .05), -.25 * clink + wob));
      hit(t, tb, 200, -40, 260, 22); hit(t, tm, 0, -40, 380, 18); steps.forEach((s, i) => hit(t, s, -330 + 171 * i, 1610 - 103 * i, 180, 18));
      hit(t, tn, 170, 1000, 240, 24); hit(t, th, -170, 2650, 300, 24); hit(t, tw, 100, 2650, 520, 30, .9);
    } },
  // ---------- S13 · den varme tekande (handle / take) → fugle på en gren (friends / hate) ----------
  { acc: P.saffron, acc2: P.red,
    cam: t => camPath([[46.0, 0, -200, .95, .02], [47.75, 0, -180, 1.0, -.01], [48.25, 0, 1000, .95, 0], [50.4, 0, 1020, 1.02, .02]], t, 13),
    draw(t, cam) {
      patRecords(cam, P.leafD, P.leaf, P.lime, P.saffron, 230, 84);
      const th = T(21, 'handle'), tk = T(21, 'take'), lift = eout(after(t, tk - .05, .5));
      tf(0, 40 - 90 * lift, -.12 * lift, 1.2 * (1 + .12 * lift), () => teapot(dyeK(t, th - .25, .5), dyeK(t, th), clamp((t - th) * 2), t));
      const tfr = T(22, 'friends'), tha = T(22, 'hate');
      motif(c => { c.moveTo(-700, 1300); c.bezierCurveTo(-300, 1200, 200, 1320, 700, 1180); c.lineTo(700, 1210); c.bezierCurveTo(200, 1350, -300, 1232, -700, 1330); c.closePath(); }, P.cocoa, 0);
      for (let i = 0; i < 5; i++) bigLeaf(-480 + i * 240, 1250 + 20 * Math.sin(i), 120, 34, (i & 1 ? .4 : -.4) + Math.PI / 2, P.lime, 1, false);
      [[-280, 1150, P.sky], [0, 1150, P.pink], [280, 1110, P.lime]].forEach(([x, y, col], i) => { const ang = i === 1 ? eout(after(t, tha - .05, .3)) : 0;
        tf(x, y + 6 * Math.sin(t * 5 + i), 0, [i === 0 ? -1 : 1, 1], () => bird(dyeK(t, tfr + i * .1), ang > 0 ? mixHex(col, P.red, ang) : col, ang, t, i)); });
      hit(t, th, -200, 60, 260, 24); hit(t, tk, 0, 0, 380, 22); hit(t, tfr, 0, 1150, 420, 20); hit(t, tha, 0, 1150, 260, 30);
    } },
];
