// ============ stationer: én solkopi pr. linje ============
// hjælpere
const T = (li, w, n = 0) => at(li, w, n);
// rødt tonebillede (R = tone, G = B = 0) til blokering
function redTone(img, sx = 0, sy = 0, sw = img.width, sh = img.height, maxW = 900) {
  const k = Math.min(1, maxW / sw), c = mk(Math.round(sw * k), Math.round(sh * k)), x = c.getContext('2d');
  x.drawImage(img, sx, sy, sw, sh, 0, 0, c.width, c.height);
  const d = x.getImageData(0, 0, c.width, c.height), a = d.data;
  for (let i = 0; i < a.length; i += 4) { a[i + 1] = 0; a[i + 2] = 0; }
  x.putImageData(d, 0, 0); return c;
}
let TONE = {};
function prepScenes() {
  TONE.full = redTone(IMG.hpFull, 0, 0, 790, 1000);
  TONE.cut = redTone(IMG.hpCut);
  buildStations();
}
// standard fremkaldelse af et helt ark: eksponering fejer fra solsiden, skyl ovenfra, vådt der tørrer
function develop(L, tt, shp, S, tE, tW = tE + .45, dE = .45, dW = .7) {
  stateSweep(L, 0, after(tt, tE, dE), shp, -S.w / 2, -S.h / 2, S.w / 2, S.h / 2, .3);
  stateSweep(L, 1, after(tt, tW, dW), shp, 0, -S.h / 2, 0, S.h / 2, .35);
  stateFill(L, 2, after(tt, tW, .2) * (1 - after(tt, tW + .6, 2.4)) * .9, shp);
}

function addSt(name, tk, x, a, R, draw, z = 1, r = 0, dy = 0) { STATIONS.push({ name, x, y: SY(tk) + dy, a, R, draw }); CAMX.push([tk, x * .55, z, r]); }
function buildStations() {
  STATIONS.length = 0; CAMX.length = 0;
  // ---- S0 · portrættet ved vinduet (åbning + loop) · "uden SOLSKIN" fremkalder det ----
  STATIONS.push({ name: 'portræt', x: 0, y: 0, a: -.03, R: 900, draw(L, tt) {
    const S = { w: 780, h: 980, seed: 11, tint: P.paper, lift: .25, coat: { w: 700, h: 900, seed: 5 } };
    const shp = sheet(L, S), ph = rect(-330, -420, 660, 836);
    blockImg(L, TONE.full, -330, -420, 660, 836);
    const tS = T(0, 'solskin');
    // solen har allerede tegnet et svagt "printing-out"-billede (samme tilstand før og efter loopet: tt < 0 -> konstant)
    stateFill(L, 0, .34 + .22 * clamp(tt / 4), rect(-S.w / 2, -S.h / 2, S.w, S.h));
    develop(L, tt, rect(-S.w / 2, -S.h / 2, S.w, S.h), S, tS - .12, tS + .55);
    flare(L, -120, -200, 900, pulse(tt, tS - .25, 1.1) * 1.1);
  } });

  // ---- S1 · "rimede på MODVIND": mælkebøtte-fnug, vinden river frøene af under eksponeringen ----
  addSt('modvind', T(1, 'modvind'), -170, .05, 700, (L, tt) => {
    const S = { w: 860, h: 640, seed: 21, tint: P.paper, lift: .3, coat: { w: 780, h: 560, seed: 9 } };
    const shp = sheet(L, S);
    const tR = T(1, 'rimede'), tM = T(1, 'modvind'), blow = k => eio(after(tt, tM - .15, 1.1 + k * .6));
    for (let i = 0; i < 6; i++) grass(L, -330 + i * 34 + rnd(i) * 20, 270, 230 + rnd(i + 4) * 200, 60 + rnd(i + 8) * 90, 14 + rnd(i) * 10);
    dandelion(L, -150, -40, 180, i => {
      const go = i % 3 !== 0 ? blow(rnd(i * 7)) : 0; if (go >= 1) return [null];
      return [go * (620 + rnd(i) * 300), go * (-120 + rnd(i + 2) * 200), go * (rnd(i + 5) - .5) * 1.4];
    });
    // spor af frø, der fløj under eksponeringen (svage striber)
    block(L, c => { c.lineWidth = 6; for (let i = 0; i < 70; i++) if (i % 3) { const k = blow(rnd(i * 7)); if (k <= 0 || k >= 1) continue; const a = i / 70 * TAU, x0 = -150 + Math.cos(a) * 150, y0 = -40 + Math.sin(a) * 150; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x0 + k * (620 + rnd(i) * 300) * .9, y0 + k * (-120 + rnd(i + 2) * 200) * .9); c.stroke(); } }, .22);
    develop(L, tt, rect(-S.w / 2, -S.h / 2, S.w, S.h), S, tR - .05, tM + .55, .9);
    flare(L, -150, -40, 700, pulse(tt, tR - .1, .9) * .9);
    // rigtige frø der flyver hen over bordet
    for (let i = 0; i < 14; i++) { const k = after(tt, tM - .1 + i * .05, 2.4); if (k <= 0 || k >= 1) continue; seedObj(L, -100 + k * (1500 + rnd(i) * 500), -80 + (rnd(i + 3) - .5) * 300 - k * 200 + Math.sin(k * 6 + i) * 40, 1.3 + rnd(i) * .6, -.5 + k * 1.5); }
  }, 1.0, .035);

  // ---- S2 · "en FOD i FÆLDEN": sneakersål træder ned i en saksefælde, der klapper i ----
  addSt('fælden', T(2, 'fælden'), 190, -.05, 700, (L, tt) => {
    const S = { w: 660, h: 880, seed: 31, tint: P.paperW, lift: .3, coat: { w: 580, h: 800, seed: 13 } };
    const shp = sheet(L, S);
    const tF = T(2, 'fod'), tL = T(2, 'fælden');
    const step = eout(after(tt, tF - .35, .4));
    trap(L, 0, 150, 170, 1 - eout(after(tt, tL - .02, .1)));
    sole(L, 20, -120 + step * 120, 1.05, -.12);
    develop(L, tt, rect(-S.w / 2, -S.h / 2, S.w, S.h), S, tF - .1, tL + .45, .5);
    flare(L, 0, 150, 600, pulse(tt, tL - .05, .7) * 1.2);
    chainObj(L, 0, 470, 260, 760, 9);
  }, 1.0, -.03);

  // ---- S3 · "VUNDET LØBET, men jeg stod STILLE": roset med 1-tal + stopur, der stopper ----
  addSt('stille', T(3, 'stille') - .4, -180, .04, 700, (L, tt) => {
    const S = { w: 640, h: 900, seed: 41, tint: P.paper, lift: .3, coat: { w: 560, h: 820, seed: 17 } };
    const shp = sheet(L, S);
    const tV = T(3, 'vundet'), tL = T(3, 'løbet'), tS = T(3, 'stille');
    const ang = TAU * Math.min(tt, tS) * .9; // viseren går, indtil han står stille
    rosette(L, -60, -230, 120);
    stopwatchPrint(L, 20, 220, 170, ang);
    // medaljen fremkaldes på "vundet", stopuret efter "stille" (når det rigtige ur er løftet af)
    stateSweep(L, 0, after(tt, tV - .1, .5), rect(-S.w / 2, -S.h / 2, S.w, S.h * .45), -S.w / 2, -S.h / 2, S.w / 2, 0, .3);
    stateSweep(L, 0, after(tt, tS + .1, .45), rect(-S.w / 2, -S.h * .05, S.w, S.h * .55), -S.w / 2, 0, S.w / 2, S.h / 2, .3);
    stateSweep(L, 1, after(tt, tS + .55, .8), rect(-S.w / 2, -S.h / 2, S.w, S.h), 0, -S.h / 2, 0, S.h / 2, .35);
    stateFill(L, 2, after(tt, tS + .55, .2) * (1 - after(tt, tS + 1.2, 2.4)) * .9, rect(-S.w / 2, -S.h / 2, S.w, S.h));
    flare(L, -60, -230, 500, pulse(tt, tV - .1, .7)); flare(L, 20, 220, 600, pulse(tt, tS, .8));
    const lift = eio(after(tt, tS + .05, .7));
    if (lift < 1) stopwatchObj(L, 20 + lift * 700, 220 - lift * 300, 170, ang, lift);
  }, 1.0, .03);

  // ---- S4 · "Typisk mig ... rundt om KLODEN": rundt ark med globus (Danmark = stjerne) + papirfly der flyver rundt ----
  addSt('kloden', T(4, 'kloden'), 190, .02, 650, (L, tt) => {
    const R = 400, shp = deckleCirc(R, 51, 3.5);
    sheet(L, { w: 2 * R, h: 2 * R, shape: shp, tint: P.paper, lift: .3 });
    coat(L, { w: 2 * R - 70, h: 2 * R - 70, seed: 23 }); // (klippes af arkets form via masken nedenfor)
    mctx.save(); localT(mctx, L); mctx.globalCompositeOperation = 'darken'; mctx.fillStyle = 'rgb(255,0,255)'; mctx.beginPath(); mctx.rect(-600, -600, 1200, 1200); mctx.arc(0, 0, R - 30, 0, TAU, true); mctx.fill(); mctx.restore();
    const tY = T(4, 'typisk'), tK = T(4, 'kloden');
    const lon0 = 10 + 40 * (1 - eio(after(tt, tY - .4, tK - .2 - (tY - .4))));
    globePrint(L, 0, 0, 250, lon0, 32);
    const ang = k => -Math.PI * .8 + TAU * 1.15 * k, kf = clamp((Math.min(tt, tK) - (tY - .3)) / (tK - tY + .3));
    if (kf > 0) routePrint(L, 0, 0, 330, 150, -.35, ang(0), ang(kf), .9);
    develop(L, tt, circ(0, 0, R), { w: 2 * R, h: 2 * R }, tK - .12, tK + .4);
    flare(L, 0, 0, 650, pulse(tt, tK - .15, .8) * 1.1);
    // papirflyet: flyver rundt, fortsætter ud af billedet efter "kloden"
    const kp = clamp((tt - (tY - .3)) / (tK - tY + .3)), a = ang(Math.min(kp, 1) + Math.max(0, tt - tK) * .35);
    if (tt > tY - .6 && tt < tK + 2.5) { const rot = -.35, ex = Math.cos(a) * 330, ey = Math.sin(a) * 150, px = Math.cos(rot) * ex - Math.sin(rot) * ey, py = Math.sin(rot) * ex + Math.cos(rot) * ey; const fly = after(tt, tK + .2, 2.2);
      planeObj(L, px + fly * 900, py - fly * 500, a + Math.PI / 2 - .35 - fly * .8, 1.25); }
  }, 1.0, -.03);

  // ---- S5 · "Uden HENDE ... BURET inde": fuglebur, døren smækker; hendes røde sløjfe trækkes væk fra bordet ----
  addSt('buret', T(5, 'buret') - .3, -190, -.04, 700, (L, tt) => {
    const S = { w: 640, h: 860, seed: 61, tint: P.paperW, lift: .3, coat: { w: 560, h: 780, seed: 29 } };
    const shp = sheet(L, S);
    const tH = T(5, 'hende'), tB = T(5, 'buret');
    cagePrint(L, 0, 40, 380, 520, eout(after(tt, tB - .12, .16)));
    develop(L, tt, rect(-S.w / 2, -S.h / 2, S.w, S.h), S, tH - .1, tB + .35, 1.3);
    flare(L, 0, 40, 650, pulse(tt, tB - .1, .7) * 1.1);
    // sløjfen (hende) ligger ved arket og trækkes ud af billedet på "hende"
    const gone = ein(after(tt, tH - .1, .9));
    if (gone < 1) ribbonObj(L, 380 + gone * 900, -260 - gone * 120, .5 + gone * 1.2);
  }, 1.02, .03);

  // ---- S6 · "En god VEN ... MODSPIL" + "Især det SIDSTE ... GOD til": skakbrikker (ham og hende) + laurbærkrans ----
  { const tc = 22.7, yA = SY(21.2) - SY(tc), yB = SY(24.3) - SY(tc);
  addSt('skak', tc, 180, .03, 1000, (L, tt) => {
    const S = { w: 720, h: 1320, seed: 71, tint: P.paper, lift: .3, coat: { w: 640, h: 1240, seed: 31 } };
    const shp = sheet(L, S);
    const tV = T(6, 'ven'), tM = T(6, 'modspil'), tS = T(7, 'sidste'), tG = T(7, 'god');
    const LA = sub(L, 0, yA), LB = sub(L, 0, yB);
    boardPrint(LA, 0, 150, 8, 68);
    const slide = eout(after(tt, tM - .2, .35)) * 60;
    piecePrint(LA, -300, -30, 'king', 1, 0); piecePrint(LA, 300 - slide, -30, 'queen', 1, Math.PI);
    wreathPrint(LB, 0, 20, 190);
    // øverste halvdel fremkaldes på "ven", nederste på "sidste"
    stateSweep(L, 0, after(tt, tV - .1, .5), rect(-S.w / 2, -S.h / 2, S.w, S.h / 2 + yA + 260), -S.w / 2, yA - 200, S.w / 2, yA + 200, .3);
    stateSweep(L, 1, after(tt, tM + .45, .7), rect(-S.w / 2, -S.h / 2, S.w, S.h / 2 + yA + 260), 0, yA - 300, 0, yA + 300, .3);
    stateSweep(L, 0, after(tt, tS - .1, .5), rect(-S.w / 2, yA + 260, S.w, S.h), -S.w / 2, yB - 200, S.w / 2, yB + 200, .3);
    stateSweep(L, 1, after(tt, tG + .4, .7), rect(-S.w / 2, yA + 260, S.w, S.h), 0, yB - 300, 0, yB + 300, .3);
    stateFill(L, 2, (after(tt, tM + .45, .2) * (1 - after(tt, tM + 1, 2)) + after(tt, tG + .4, .2) * (1 - after(tt, tG + 1, 2))) * .9, shp);
    flare(LA, 0, -30, 650, pulse(tt, tV - .1, .7)); flare(LA, 200, -30, 500, pulse(tt, tM - .1, .7) * .9); flare(LB, 0, 20, 600, pulse(tt, tS - .1, .7)); flare(LB, 0, 20, 700, pulse(tt, tG - .1, .8) * 1.1);
    // rigtige brikker og blade, løftes af
    const lp = eio(after(tt, tM + .1, .6));
    if (lp < 1) { pieceObj(LA, -300 - lp * 500, -30 - lp * 200, 'king', 1, 0, true, lp); pieceObj(LA, 300 - slide + lp * 500, -30 - lp * 260, 'queen', 1, Math.PI, false, lp); }
    const ll = after(tt, tG - .1, 1.1);
    if (ll < 1) wreathLeaves(190).forEach(([px, py, a, len, wid], k) => leafObj(sub(LB, 0, 20), px, py, a, len, wid, ein(clamp(ll * 1.4 - rnd(k) * .4)), k));
  }, .98, -.025); }

  // ---- S7 · "KENDETEGNET for en MODIG KVINDE" -> "... UDEN DIG?": hendes profil i blonder + fingeraftryk; på "uden dig" bleges printet væk ----
  { const tc = 28.7;
  addSt('kvinde', tc, -170, -.02, 1000, (L, tt) => {
    const S = { w: 740, h: 1260, seed: 81, tint: P.paperW, lift: .3, coat: { w: 660, h: 1180, seed: 37 } };
    const shp = sheet(L, S), all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
    const tK = T(8, 'kendetegnet'), tM = T(8, 'modig'), tQ = T(8, 'kvinde'), tU = T(9, 'uden'), tD = T(9, 'dig');
    const yW = SY(27.2) - SY(tc);
    womanPrint(L, -90, yW - 40, 1.3);
    fingerprintPrint(L, 210, yW + 470, .95, .3);
    stateFill(L, 0, after(tt, tK - .1, .4), circ(210, yW + 470, 170));
    develop(L, tt, all, S, tM - .12, tQ + .3, .5);
    flare(L, 210, yW + 470, 380, pulse(tt, tK - .1, .6)); flare(L, -40, yW - 40, 750, pulse(tt, tQ - .15, .9) * 1.1);
    // uden dig: printet bleges væk ovenfra
    bleachSweep(L, after(tt, tU - .15, 1.0), all, 0, -S.h / 2, 0, S.h / 2);
    stateFill(L, 2, after(tt, tU - .1, .3) * (1 - after(tt, tD + .3, 1.8)) * .8, all);
  }, 1.0, .02); }

  // ---- S8 · "Havd' jeg ikk' FUNDET dig, havd' jeg aldrig fundet VEJ": bykort, prikket rute til et hjerte, kompas ----
  addSt('vej', T(10, 'vej') - .6, 190, .03, 700, (L, tt) => {
    const S = { w: 760, h: 880, seed: 91, tint: P.paper, lift: .3, coat: { w: 680, h: 800, seed: 41 } };
    const shp = sheet(L, S), all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
    const tF = T(10, 'fundet'), tV = T(10, 'vej');
    mapPrint(L, S.w - 80, S.h - 80);
    compassRosePrint(L, 230, 290, 70);
    routeDots(L, clamp((tt - tF + .1) / (tV - tF + .1)));
    const hp = backOut(after(tt, tV - .08, .3)); if (hp > 0) blockP(L, heartP(150, -270, 52 * hp));
    develop(L, tt, all, S, tF - .12, tV + .3, .5);
    flare(L, 150, -270, 500, pulse(tt, tV - .1, .7) * 1.2);
    const sw = Math.exp(-Math.max(0, tt - (tF - 1.5)) * 1.2) * Math.sin(tt * 9) * 1.2, needle = -.6 + sw * (1 - after(tt, tF, .3));
    const lp = eio(after(tt, tF + .25, .6)); if (lp < 1) compassObj(L, -170 - lp * 600, 60 - lp * 300, 120, needle, lp);
  }, 1.0, -.03);

  // ---- S9 · "da jeg så mig selv i SPEJLET": håndspejl ligger på arket; det løftes, og under det står han selv, spejlvendt ----
  addSt('spejlet', T(11, 'spejlet') - .45, -180, -.04, 700, (L, tt) => {
    const S = { w: 680, h: 920, seed: 101, tint: P.paperW, lift: .3, coat: { w: 600, h: 840, seed: 43 } };
    const shp = sheet(L, S), all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
    const tS = T(11, 'så'), tSp = T(11, 'spejlet');
    mirrorPrint(L, 0, -110, 190, 240);
    develop(L, tt, all, S, tS - .2, tSp + .3, .6);
    flare(L, 0, -110, 700, pulse(tt, tSp - .12, .8) * 1.15);
    const lp = eio(after(tt, tSp - .15, .7)); if (lp < 1) mirrorObj(L, lp * 520, -110 - lp * 420, 190, 240, lp * .6, lp);
  }, 1.0, .03);

  // ---- S10 · "Jeg må ha' været BLIND ... så mig selv MED DIG": solbriller over hans øjne; de løftes, lyset fejer over ham og når hende på "med dig" ----
  addSt('blind', T(12, 'så'), 190, .03, 700, (L, tt) => {
    const S = { w: 780, h: 820, seed: 111, tint: P.paper, lift: .3, coat: { w: 700, h: 740, seed: 47 } };
    const shp = sheet(L, S), all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
    const tB = T(12, 'blind'), tS = T(12, 'så'), tM = T(12, 'med'), tD = T(12, 'dig');
    silhouetteImg(L, -400, -330, 420);
    womanPrint({ ...sub(L, 205, -40), fx: 1 }, 0, 0, .95);
    const hp = backOut(after(tt, tD - .05, .3)); if (hp > 0) blockP(L, heartP(40, -250, 30 * hp));
    stateSweep(L, 0, after(tt, tS - .1, tM + .05 - (tS - .1)), all, -S.w / 2, 0, S.w / 2, 0, .25);
    stateSweep(L, 1, after(tt, tD + .3, .7), all, 0, -S.h / 2, 0, S.h / 2, .35);
    stateFill(L, 2, after(tt, tD + .3, .2) * (1 - after(tt, tD + .9, 2.4)) * .9, all);
    flare(L, 200, -100, 600, pulse(tt, tM - .1, .8)); flare(L, 40, -250, 300, pulse(tt, tD - .05, .6) * 1.2);
    const drop = eout(after(tt, tB - .3, .3)), lp = eio(after(tt, tS - .25, .6));
    if (drop > 0 && lp < 1) sunglassesObj(L, -170 - lp * 500, -235 - lp * 260 - (1 - drop) * 60, .85, -.06 + lp * .5, lp + (1 - drop) * .5);
  }, .98, -.03);

  // ---- S11 · "Får LETTE VINGER, når vi FLETTER FINGER": rigtige fjer i vinge-form letter og flyver; vingerne står hvide tilbage; en fletning vokser ----
  addSt('vinger', T(13, 'vinger') + .25, -190, -.03, 760, (L, tt) => {
    const S = { w: 780, h: 880, seed: 121, tint: P.paperW, lift: .3, coat: { w: 700, h: 800, seed: 53 } };
    const shp = sheet(L, S), all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
    const tF = T(13, 'får'), tL = T(13, 'lette'), tV = T(13, 'vinger'), tFl = T(13, 'fletter'), tFi = T(13, 'finger');
    wingPrint(L, 0, -40, 1.05);
    braidPrint(L, 0, -10, 9, 34, clamp((tt - tFl + .05) / (tFi + .2 - tFl)));
    develop(L, tt, all, S, tF - .3, tV + .3, .55);
    flare(L, 0, -120, 800, pulse(tt, tL - .1, .9) * 1.1); flare(L, 0, 140, 400, pulse(tt, tFi - .05, .7));
    if (tt < tV + 2.5) for (const sd of [-1, 1]) wingFeathers(sd).forEach(([px, py, a, len, wid], k) => {
      const lift = clamp((tt - tL + .05 - rnd(k + sd * 20) * .35) / 1.6); if (lift < 1) featherObj(sub(L, 0, -40, 0, 1.05), px, py, a, len, wid, lift, k + (sd > 0 ? 40 : 0)); });
  }, 1.0, .03);

  // ---- S12 · "Det gør jeg SMILER, til jeg GLEMMER mine SLEMME MINDER": sol med smil fremkaldes; tre mørke minder bleges væk ét for ét ----
  addSt('minder', T(14, 'glemmer'), 180, .04, 720, (L, tt) => {
    const S = { w: 700, h: 960, seed: 131, tint: P.paper, lift: .3, coat: { w: 620, h: 880, seed: 59 } };
    const shp = sheet(L, S), all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
    const tSm = T(14, 'smiler'), tG = T(14, 'glemmer'), tS = T(14, 'slemme'), tM = T(14, 'minder');
    const top = rect(-S.w / 2, -S.h / 2, S.w, S.h * .55), bot = rect(-S.w / 2, -S.h / 2 + S.h * .55, S.w, S.h * .45);
    sunSmilePrint(L, 0, -210, 190);
    [[-200, 0], [0, 1], [200, 2]].forEach(([x, k]) => memoryFrame(L, x, 260, 170, k));
    stateFill(L, 0, 1, bot); stateFill(L, 1, 1, bot); // minderne er fremkaldt for længst
    stateSweep(L, 0, after(tt, tSm - .25, .45), top, 0, -S.h / 2, 0, S.h * .05, .3);
    stateSweep(L, 1, after(tt, tSm + .3, .6), top, 0, -S.h / 2, 0, S.h * .05, .35);
    stateFill(L, 2, after(tt, tSm + .3, .2) * (1 - after(tt, tSm + .9, 2)) * .9, top);
    [[-200, tG], [0, tS], [200, tM]].forEach(([x, tk]) => bleachSweep(L, after(tt, tk - .08, .45), rect(x - 95, 165, 190, 190), 0, 165, 0, 355, .5));
    flare(L, 0, -210, 700, pulse(tt, tSm - .12, .9) * 1.2);
    [[-200, tG], [0, tS], [200, tM]].forEach(([x, tk]) => flare(L, x, 260, 260, pulse(tt, tk - .05, .5) * .7));
  }, 1.0, -.02);

  // ---- S13 · "Jeg ka' ikk' FORKLARE det, behøver jeg at sige MER'?": brev med håndskrift; linjer streges over; pennen løftes; tre prikker ----
  addSt('brev', T(15, 'forklare') + .5, -180, -.05, 720, (L, tt) => {
    const S = { w: 720, h: 920, seed: 141, tint: P.paperW, lift: .3, coat: { w: 650, h: 850, seed: 61 } };
    const shp = sheet(L, S), all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
    const tMe = T(15, 'mener'), tFo = T(15, 'forklare'), tB = T(15, 'behøver'), tMr = T(15, 'mer');
    letterPrint(L, S.w - 40, S.h - 40, 10, [0, 1, 2, 3, 4].map(j => after(tt, tFo - .1 + j * .12, .3)));
    const dp = [0, 1, 2].map(k => backOut(after(tt, tMr - .1 + k * .12, .28)));
    dp.forEach((v, k) => { if (v > 0) blockP(L, circ(-120 + k * 120, 330, 30 * v)); });
    develop(L, tt, all, S, tMe - .3, tFo - .45, .5, .6);
    flare(L, 0, 330, 600, pulse(tt, tMr - .08, .8) * 1.1);
    const lp = eio(after(tt, tB - .1, .7)); if (lp < 1) penObj(L, 140 + lp * 600, 250 - lp * 300, -.55 + lp * .4, lp);
  }, 1.0, .03);

  // ---- S14 · "Det' for ALTID, ja, du har mit HJERTE lige HER": to guldringe; rosenblade som hjerte på hans bryst ----
  { const tc = T(16, 'hjerte');
  addSt('hjerte', tc, 190, .03, 1000, (L, tt) => {
    const S = { w: 760, h: 1280, seed: 151, tint: P.paper, lift: .3, coat: { w: 680, h: 1200, seed: 67 } };
    const shp = sheet(L, S), all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
    const tF = T(16, 'for'), tA = T(16, 'altid'), tH = T(16, 'hjerte'), tHr = T(16, 'her');
    ringsPrint(L, 0, -430, 95);
    silhouetteImg(L, -300, -260, 600);
    blockP(L, heartP(-40, 390, 105));
    stateSweep(L, 0, after(tt, tF - .5, 1.3), all, 0, -S.h / 2, 0, S.h / 2, .25);
    stateSweep(L, 1, after(tt, tHr + .2, .8), all, 0, -S.h / 2, 0, S.h / 2, .35);
    stateFill(L, 2, after(tt, tHr + .2, .2) * (1 - after(tt, tHr + .8, 2.4)) * .9, all);
    flare(L, 0, -430, 600, pulse(tt, tA - .1, .8)); flare(L, -40, 390, 500, pulse(tt, tH - .1, .7) * 1.1); flare(L, -40, 390, 700, pulse(tt, tHr - .05, .9) * 1.3);
    const rl = eio(after(tt, tA - .05, .8));
    if (rl < 1) { ringObj(L, -49 - rl * 520, -430 - rl * 300, 95, rl); ringObj(L, 49 + rl * 560, -430 - rl * 340, 95, rl); }
    if (tt < tH + 2.5) heartPetals(105).forEach(([px, py, a, s, k]) => { const lf = clamp((tt - tH + .05 - rnd(k * 9) * .3) / 1.4); if (lf < 1) petalObj(L, -40 + px, 390 + py, a, s * .72, lf, k); });
  }, .98, -.02); }

  // ---- S15 · "Åh, hva' sku' jeg dog gøre UDEN DIG?": disketten med titlen ligger på det sidste ark; den løftes, og titlen står i printet ----
  addSt('diskette', T(17, 'åh') + .5, -150, .06, 650, (L, tt) => {
    const S = { w: 640, h: 660, seed: 161, tint: P.paperW, lift: .3, coat: { w: 570, h: 590, seed: 71 } };
    const shp = sheet(L, S), all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
    const tAh = T(17, 'åh'), tU = T(17, 'uden');
    floppyPrint(L, 0, 0, 1.45, 'UDEN DIG');
    develop(L, tt, all, S, tAh - .3, tU + .1, .6, .7);
    flare(L, 0, 0, 700, pulse(tt, tAh - .1, 1.0) * 1.1);
    const lp = eio(after(tt, tU - .7, .8)); if (lp < 1) floppyObj(L, -lp * 600, lp * 60, 1.45, -.04 - lp * .5, lp);
  }, 1.0, .02, 0, 300);

  // ---- bordets rekvisitter på den tomme side af udvalgte stationer ----
  const st = n => STATIONS.find(o => o.name === n);
  const deco = (n, dx, dy, draw) => { const o = st(n); STATIONS.push({ name: 'deko-' + n, x: o.x < 0 ? dx : -dx, y: o.y + dy, a: 0, R: 450, draw }); };
  deco('modvind', 470, -60, L => { bottleObj(L, -40, 0, .12, 'A'); bottleObj(L, 120, 150, -.1, 'B'); });
  deco('fælden', 470, 40, L => brushObj(L, 0, 0, .5));
  deco('kloden', 470, 60, L => jarObj(L, 0, 0, 150));
  deco('buret', 450, -40, L => { pegObj(L, 0, 0, .7); pegObj(L, 60, 140, -.3); });
  deco('kvinde', 460, 380, L => cupObj(L, 0, 0, 105));
  deco('spejlet', 460, 120, L => pencilObj(L, 0, 0, -1.1));
  deco('vinger', 470, -80, L => { bottleObj(L, 0, 0, -.15, 'B'); });
  deco('minder', 470, 200, L => brushObj(L, 0, 0, -2.6));
  deco('hjerte', 460, 420, L => jarObj(L, 0, 0, 140));
}
// ---------- kamera: roligt glid ned ad bordet. Y(t) = basis-højde; hver station ligger dér, hvor kameraet er på dens nøgleord ----------
// fart-profil: langsommere ved de lange stationer (skak, hendes profil), hurtigere ellers; Y(TOTAL) = PERIOD - 140 (loop)
const HOLD_T = 4.8, SLOW = [[19.7, 25.5, .5], [25.6, 31.4, .5]];
function vfac(t) { let f = 1; for (const [a, b, k] of SLOW) { const w = Math.min(after(t, a - .5, 1), 1 - after(t, b - .5, 1)); f = Math.min(f, lerp(1, k, w)); } return f; }
const YI = (() => { const dt = .01, n = Math.ceil((TOTAL - HOLD_T) / dt), a = new Float64Array(n + 2); for (let i = 1; i <= n + 1; i++) a[i] = a[i - 1] + vfac(HOLD_T + (i - .5) * dt) * dt; return a; })();
const Y = t => { if (t < HOLD_T) return -140 + 140 * t / HOLD_T; const u = (t - HOLD_T) / .01, i = Math.min(YI.length - 2, Math.floor(u)); return lerp(YI[i], YI[i + 1], u - i) / YI[YI.length - 2] * (PERIOD - 140); };
const SY = t => Y(t) + 80;                 // stationens centrum lidt under skærmens midte på nøgleordet
const CAMX = [];                           // [tk, x, z, r] pr. station
function buildCam() {
  const keys = [[0, 0, -140, .98, 0], [2.4, 0, Y(2.4), .99, -.006], [HOLD_T, 0, Y(HOLD_T), 1.02, -.012]];
  for (const [tk, x, z, r] of CAMX) if (tk > HOLD_T + .6 && tk < TOTAL - .8) keys.push([tk, x, Y(tk), z, r]);
  keys.sort((a, b) => a[0] - b[0]); CAMK = keys;
}
