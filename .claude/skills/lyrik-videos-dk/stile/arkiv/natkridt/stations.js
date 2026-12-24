// ============ STATIONER langs ruten (hver linje = en kridttegning med hændelser på ordene) ============
// Hver station ligger ved rute-afstand s og r til højre for midten (kantsten ved +420). Den tegnes i LOKALE
// koordinater (x højre, y ned ad skærmen): kameraet drejer med ruten, så tegningerne står op, når vi kommer forbi.
const EXTRA_LAMPS = [{ x: 230, y: -230, px: 500, py: -500 }, { x: 260, y: 1420, px: 760, py: 1560 }];
// lamper: [s, højre-fod, rækkevidde] – højre side ved kantstenen, venstre side (fod uden for billedet) ved venstre bane
const LAMP_S = [[1420, CURB + 30, 300], [1965, -1560, -390], [2510, CURB + 30, 300], [3055, -1560, -390], [3600, CURB + 30, 300], [4145, -1560, -390], [4690, CURB + 30, 300], [5235, -1560, -390], [5780, CURB + 30, 300], [6325, -1560, -390], [6870, CURB + 30, 300], [7415, -1560, -390], [7960, CURB + 30, 300], [8505, -1560, -390], [9050, CURB + 30, 300], [9595, -1560, -390], [10140, CURB + 30, 300], [10685, -1560, -390]];
const PUDDLE_S = [[1572, CURB - 85, 150, 55], [2662, CURB - 85, 190, 55], [4297, CURB - 85, 190, 55], [5932, CURB - 85, 190, 55], [7567, CURB - 85, 190, 55], [9202, CURB - 85, 190, 55], [10292, CURB - 85, 170, 55], [3207, -1250, 160, 70], [8112, -1250, 170, 60]];
const MANHOLE_S = [[2117, -440], [4842, -440], [7022, -440], [9747, -440]];
const DRAIN_S = [1572, 3752, 5932, 8112, 10292];
const HITS = [];
const ST = [];
const wt = (li, k) => LINES[li][k].t;
const T = (li, w, n) => at(li, w, n);
const pr = (t, t0, d = .35) => clamp((t - t0) / d);
function keepZones() {
  KEEP.push([-40, -100, 760], [-40, 900, 720], [-40, 1700, 520]);
  for (const s of ST) if (s.keep !== 0) KEEP.push([s.x, s.y, s.keep || 480]);
}
function station(o) { const [x, y] = local(o.s, o.r || 0, o.f || 0); ST.push({ ...o, x, y, ang: frame(o.s).r }); return ST[ST.length - 1]; }
// station-lokal -> verden
function wl(st, lx, ly) { const co = Math.cos(st.ang), si = Math.sin(st.ang); return [st.x + lx * co - ly * si, st.y + lx * si + ly * co]; }
function w2l(st, x, y) { const co = Math.cos(st.ang), si = Math.sin(st.ang), dx = x - st.x, dy = y - st.y; return [dx * co + dy * si, -dx * si + dy * co]; }
function arrowHead(c, x, y, ang, L, o) { const a1 = ang + 2.6, a2 = ang - 2.6; cline(c, [[x + Math.cos(a1) * L, y + Math.sin(a1) * L], [x, y], [x + Math.cos(a2) * L, y + Math.sin(a2) * L]], { ...o, tip: false }); }

// ---------- ordtider (videotid) ----------
const W_HARD1 = T(4, 'hard'), W_STREETS = T(4, 'streets');
const BOOMS = [30.84, 31.13, 31.37];
const OUT_T0 = 51.35;

function prepStations() {
  // ===== S0 · A: kongen + hinkeruden + lille Von (åbning og loop) =====
  const hopT = [wt(2, 1), wt(2, 4), wt(3, 0), wt(3, 1), wt(3, 3), wt(3, 5)];
  station({ s: 0, r: 0, R: 2400, keep: 0,
    chalk(c, t) {
      c.save(); c.translate(-40, 40); c.scale(1, .62); chalkCloud(c, 0, 0, 1.0, t, .48); c.restore();
      kingFig(c, -40, 710, 1.1, t);
      // krone over kongens hoved på det sidste "ME" i hooket (står, til den er ude af billedet)
      const cr = pr(t, T(3, 'me') - .08, .35) * (1 - pr(t, 49.0, .5));
      if (cr > 0) { c.save(); c.translate(-40, 62); cline(c, [[-80, 0], [-96, -86], [-46, -34], [0, -108], [46, -34], [96, -86], [80, 0], [-80, 0]], { col: P.gold, w: 15, p: .95, seed: 501, prog: Math.min(1, cr * 1.4) }); if (cr > .7) cfill(c, cc => { cc.moveTo(-80, 0); cc.lineTo(-96, -86); cc.lineTo(-46, -34); cc.lineTo(0, -108); cc.lineTo(46, -34); cc.lineTo(96, -86); cc.lineTo(80, 0); cc.closePath(); }, { col: P.gold, p: .45, gap: 11, bb: [-100, -110, 200, 112] }); c.restore(); }
      const rowOf = n => [0, 1, 2, 3, 3, 4, 5, 5][n - 1];
      hopscotch(c, -40, 1920, t, { lit: n => { const k = rowOf(n); return t > hopT[k] - .05 && t < 9 ? Math.max(.35, 1 - (t - hopT[k]) * .8) * pr(t, hopT[k] - .05, .12) : 0; } });
      // lille Von tegnes, mens kameraet kommer ned til ham; kronen på "me"
      kid(c, 210, 1990, { s: 1.6, pose: t > T(1, 'me') ? 'up' : 'stand', seed: 21, prog: pr(t, 1.75, 1.1), crown: t > T(1, 'me') - .05, face: 'smile', shoes: P.gold });
      // titlen skrives i kridt på asfalten i outroen (vaskes væk af regnen lige før loopet)
      const tk = pr(t, OUT_T0 + .1, .9), wash = 1 - pr(t, 54.72, .3);
      if (tk > 0 && wash > 0) {
        const b1 = bubbleCan("DON'T WANT", 84, P.chalk, P.gold, 'LG'), b2 = bubbleCan('TO BE ME', 84, P.chalk, P.purple, 'LG'), gap = 26, tw = b1.tw + gap + b2.tw;
        const x1 = -40 - tw / 2 + b1.tw / 2, x2 = x1 + b1.tw / 2 + gap + b2.tw / 2;
        cbubble(c, "DON'T WANT", x1, 790, 84, { fill: P.gold, prog: clamp(tk * 1.8), p: .95 * wash });
        cbubble(c, 'TO BE ME', x2, 790, 84, { fill: P.purple, prog: clamp(tk * 1.8 - .8), p: .95 * wash });
      }
    },
    props(g, t) { chalkSticks(g, -330, 1860, 4, t); },
    above(g, t, cam, st) { const [x, y] = wl(st, -40, 20); airDust(g, cam, x, y, 760, 420, t, 110, .85); },
  });

  // ===== S1 · resultattavle HIM / ME (L5: him -> 6, me -> 24) =====
  const himT = T(5, 'him'), meT = T(5, 'me');
  station({ s: 1300, r: -100,
    chalk(c, t) {
      crect(c, -330, -200, 660, 380, { w: 12, seed: 601 });
      crect(c, -120, -300, 240, 100, { w: 10, seed: 602 });
      chand(c, '64:00', 0, -248, 66, { font: 'LG', col: P.red });
      cline(c, [[0, -200], [0, 180]], { w: 9, seed: 603 });
      chand(c, 'HIM', -165, -135, 70, { font: 'LG', col: P.purple });
      chand(c, 'ME', 165, -135, 70, { font: 'LG', col: P.gold });
      chand(c, '6', -165, 50, 200, { font: 'LG', col: P.red, prog: pr(t, himT - .06, .25) });
      chand(c, '24', 165, 50, 200, { font: 'LG', col: P.red, prog: pr(t, meT - .06, .3) });
      // pil op på vinderen
      const wk = pr(t, meT + .25, .3);
      if (wk > 0) { cline(c, [[165, 300], [165, 200]], { col: P.gold, w: 12, seed: 604, prog: wk }); if (wk >= 1) arrowHead(c, 165, 200, -Math.PI / 2, 34, { col: P.gold, w: 12, seed: 605 }); }
      // skudhuller i tavlen (som på coverets resultattavle) – kridt-prikker
      for (let i = 0; i < 6; i++) ccirc(c, -290 + rnd(i * 7 + 1) * 580, -180 + rnd(i * 5 + 2) * 60, 7, { w: 6, seed: 610 + i, tip: false, p: .7 });
    },
  });
  HITS.push([W_HARD1, .5], [meT, .45]);

  // ===== S2 · mønten (L6-L7): kastes på "hard", snurrer, viser HIM på "him", vælter over på ME på "me" =====
  const c0 = T(6, 'hard'), cHim = T(7, 'him'), cMe = T(7, 'me');
  station({ s: 1845, r: -780,
    chalk(c, t) {
      ccirc(c, 0, 40, 270, { w: 12, seed: 701 });
      cline(c, [[0, -230], [0, 310]], { w: 10, seed: 702 });
      cbubble(c, 'HIM', -135, -100, 88, { fill: P.purple });
      cbubble(c, 'ME', 135, -100, 100, { fill: P.gold });
      if (t > cMe) { const k = pr(t, cMe, .4); ccirc(c, 135, 70, 92 + 26 * pulse(t, cMe, .5), { w: 9, col: P.gold, seed: 703, prog: k }); }
      chand(c, 'EITHER', 0, -300, 54, { col: P.chalk, p: .85 });
    },
    props(g, t) {
      let x = -135, y = 70, lift = 0, flip = 1;
      if (t >= c0 && t < c0 + .66) { const u = (t - c0) / .66; lift = Math.sin(u * Math.PI); x = lerp(-135, -40, u); y = 70 - lift * 60; flip = 1 + 3 * u; }
      else if (t >= c0 + .66 && t < cHim) { const u = (t - c0 - .66) / (cHim - c0 - .66); x = lerp(-40, -95, ease(u)) + Math.sin(u * 9) * 8; flip = 4 + 3 * (1 - (1 - u) * (1 - u)); }
      else if (t >= cHim && t < cMe) { const u = (t - cHim) / (cMe - cHim); x = lerp(-95, 135, eio(u)); lift = .25 * Math.sin(u * Math.PI); y = 70 - lift * 40; flip = 7 + eio(u); }
      else if (t >= cMe) { const k = pr(t, cMe, .6); x = 135; flip = 8 + (1 - eout(k)) * .09 * Math.sin(k * 22); }
      coin(g, x, y, 78, flip, 'me', lift);
    },
  });
  HITS.push([cMe, 1], [cMe + .28, .35]);

  // ===== S3 · kridtet knækker på "hard", målstreg på "make it" (L8) =====
  const snapT = T(8, 'hard'), makeT = T(8, 'make'), itT = T(8, 'it');
  const P3 = [[-250, 430], [170, 330], [-190, 190], [200, 50], [-150, -90], [130, -180], [10, -270]], D0 = 15.45;
  const p3k = t => clamp((t - D0) / (makeT - D0));
  station({ s: 2390, r: -100,
    chalk(c, t) {
      // forhindringer langs vejen (tegnet på forhånd): huller, kryds, en lille mur
      for (const [x, y, k] of [[-300, 300, 0], [280, 210, 1], [-290, 60, 2], [300, -60, 0], [-260, -200, 1]]) {
        if (k === 0) ccirc(c, x, y, 30, { w: 8, seed: 820 + x, tip: false, col: '#9aa3b8' });
        if (k === 1) { cline(c, [[x - 24, y - 24], [x + 24, y + 24]], { w: 9, col: P.red, seed: 830 + x, tip: false }); cline(c, [[x + 24, y - 24], [x - 24, y + 24]], { w: 9, col: P.red, seed: 840 + x, tip: false }); }
        if (k === 2) { crect(c, x - 40, y - 20, 80, 40, { w: 7, seed: 850, tip: false }); cline(c, [[x, y - 20], [x, y + 20]], { w: 6, seed: 851, tip: false }); }
      }
      kid(c, -330, 520, { s: .55, pose: 'walk', seed: 860, face: 'mad' });
      cline(c, P3, { w: 17, col: P.sky, seed: 801, prog: p3k(t), tip: false });
      const fk = pr(t, makeT - .06, .28);
      if (fk > 0) {
        cline(c, [[-300, -290], [320, -290]], { w: 13, seed: 802, prog: fk });
        for (let i = 0; i < 9; i++) if (fk > i / 9) cfill(c, cc => cc.rect(-300 + i * 70, (i % 2) * 34 - 334, 35, 34), { col: P.chalk, p: .8, gap: 8, bb: [-300 + i * 70, -334, 35, 68] });
        cline(c, [[-320, -290], [-320, -440]], { w: 8, seed: 803, prog: fk, tip: false });
        cfill(c, cc => { cc.moveTo(-320, -440); cc.lineTo(-210, -410); cc.lineTo(-320, -380); cc.closePath(); }, { col: P.red, p: .75 * fk, gap: 9, bb: [-320, -440, 110, 60] });
        cline(c, [[340, -290], [340, -440]], { w: 8, seed: 804, prog: fk, tip: false });
        cfill(c, cc => { cc.moveTo(340, -440); cc.lineTo(450, -410); cc.lineTo(340, -380); cc.closePath(); }, { col: P.gold, p: .75 * fk, gap: 9, bb: [340, -440, 110, 60] });
        cbubble(c, 'MAKE IT', 10, -410, 92, { fill: P.mint, prog: pr(t, itT - .08, .3) });
      }
    },
    props(g, t) {
      const q = wob(P3, 801, 2.2, 5), tipAt = k => pcut(q, Math.max(.001, k))[1];
      const [tx, ty] = tipAt(p3k(t)), [sx, sy] = tipAt(p3k(snapT));
      if (t < snapT) chalkPiece(g, tx + 38, ty + 26, 120, -.95, P.sky, 0);
      else if (t < snapT + .45) { chalkPiece(g, sx + 38, sy + 26, 120, -.95, P.sky, pr(t, snapT, .3)); dustPuff(g, sx, sy, 46, t, 1 - pr(t, snapT, .45), 3); }
      else if (t < makeT + .35) chalkPiece(g, tx + 20, ty + 14, 56, -.95, P.sky, 0);
      if (t >= snapT + .3) chalkPiece(g, sx + 110, sy + 70, 54, .7, P.sky, 0); // det afbrækkede stykke ligger tilbage
    },
  });
  HITS.push([snapT, .9]);

  // ===== S4 · REAL (100 + hjerte) / FAKE (maske streges over) (L9) =====
  const realT = T(9, 'real'), fakeT = T(9, 'fake');
  station({ s: 2935, r: -780,
    chalk(c, t) {
      const rk = pr(t, realT - .12, .35);
      cbubble(c, '100', -165, -170, 150, { fill: P.gold, prog: rk });
      const hp = pr(t, realT + .25, .35);
      if (hp > 0) { const hpth = cc => { cc.moveTo(-165, 140); cc.bezierCurveTo(-310, 30, -230, -80, -165, -10); cc.bezierCurveTo(-100, -80, -20, 30, -165, 140); }; cfill(c, hpth, { col: P.red, p: .65 * hp, gap: 9, bb: [-280, -70, 230, 215] }); cline(c, [[-165, 140], [-250, 60], [-240, -10], [-205, -35], [-165, -10], [-125, -35], [-90, -10], [-80, 60], [-165, 140]], { col: P.red, w: 12, seed: 901, prog: hp }); }
      const mk_ = pr(t, fakeT - .75, .5);
      c.save(); c.translate(165, -20);
      cline(c, [[-100, -110], [100, -110], [112, 20], [0, 130], [-112, 20], [-100, -110]], { w: 11, seed: 902, prog: mk_ });
      if (mk_ > .6) { ccirc(c, -44, -36, 22, { w: 8, seed: 903, tip: false }); ccirc(c, 44, -36, 22, { w: 8, seed: 904, tip: false }); cline(c, [[-44, 60], [0, 40], [44, 60]], { w: 8, seed: 905, tip: false }); chand(c, 'FAKE', 0, 200, 60, { font: 'LG', col: P.chalk, p: .85 }); }
      cline(c, [[-150, -160], [150, 170]], { col: P.red, w: 20, seed: 906, prog: pr(t, fakeT - .02, .2) });
      cline(c, [[150, -160], [-150, 170]], { col: P.red, w: 20, seed: 907, prog: pr(t, fakeT + .14, .2) });
      c.restore();
    },
  });
  HITS.push([fakeT, .6]);

  // ===== S5 · hjørne B: 78TH (gadeskilt over jorden) + bedstemors hus med kælder (L10) =====
  const t78 = wt(10, 2), gmT = wt(10, 3), bsT = wt(10, 4);
  const S5 = station({ s: 3480, r: -100, R: 1600,
    chalk(c, t) {
      cbubble(c, '78TH', -60, -440, 150, { fill: P.sky, prog: pr(t, t78 - .12, .3) });
      const ak = pr(t, t78 + .12, .22);
      if (ak > 0) { cline(c, [[110, -380], [150, -320], [140, -250]], { w: 11, seed: 1001, prog: ak }); if (ak >= 1) arrowHead(c, 140, -250, 1.7, 30, { w: 11, seed: 1002 }); }
      house(c, 20, 240, { s: .74, seed: 1101, prog: pr(t, 19.45, .8), light: pr(t, gmT, .35), basement: true });
      adult(c, 290, 240, { s: .66, bun: true, glasses: true, skirt: true, dress: P.pink, prog: pr(t, gmT - .1, .45), seed: 1102 });
      const bk = pr(t, bsT - .05, .3);
      if (bk > 0) cfill(c, cc => cc.rect(-125, 248, 290, 128), { col: P.gold, p: .4 * bk, gap: 12, bb: [-125, 248, 290, 128], seed: 1103 });
      if (bk > 0) { kid(c, -60, 368, { s: .44, seed: 1104, prog: pr(t, bsT, .35) }); cline(c, [[0, 362], [120, 362]], { col: P.sky, w: 12, seed: 1105, prog: pr(t, bsT + .15, .2) }); chand(c, 'BASEMENT', 20, 420, 40, { font: 'LG', col: P.gold, prog: pr(t, bsT + .1, .3) }); }
    },
  });
  HITS.push([t78, .35]);

  // ===== S6 · flyttede til PARKWAY, der var lukket (L11: moved -> pil, Parkway, gated -> låge + tremmeskygger) =====
  const mvT = wt(11, 2), pkT = wt(11, 4), gtT = wt(11, 7);
  station({ s: 4025, r: -780, R: 1600,
    chalk(c, t) {
      // stiplet pil bagfra (fra bedstemors hus) frem til Parkway – tegnes, mens kameraet kører
      const st = ST[6], S5_ = ST[5], pts = [];
      for (let i = 0; i <= 24; i++) { const u = i / 24, [wx, wy] = local(lerp(S5_.s + 130, st.s - 340, u), lerp(S5_.r + 40, st.r, u) + Math.sin(u * Math.PI) * 120); pts.push(w2l(st, wx, wy)); }
      const ak = pr(t, mvT - .5, .6);
      for (let i = 0; i < pts.length - 1; i += 2) if (ak > i / pts.length) cline(c, [pts[i], pts[i + 1]], { w: 13, seed: 1200 + i, tip: false, col: P.gold });
      if (ak >= 1) { const [a, b] = [pts[pts.length - 2], pts[pts.length - 1]]; arrowHead(c, b[0], b[1], Math.atan2(b[1] - a[1], b[0] - a[0]), 38, { w: 13, seed: 1220, col: P.gold }); }
      cbubble(c, 'PARKWAY', 0, -450, 118, { fill: P.mint, prog: pr(t, pkT - .06, .32) });
      block(c, 0, 80, { floors: 4, cols: 6, fw: 70, fh: 60, prog: pr(t, pkT - .1, .45), lit: pr(t, pkT + .25, .5) * .6, seed: 1230 });
      // låge: yderste tremmer står, de midterste glider ind på "gated"
      const bars = 10;
      for (let i = 0; i < bars; i++) {
        const x = -300 + i * 600 / (bars - 1), inner = Math.abs(i - (bars - 1) / 2), k = inner > 3 ? 1 : pr(t, gtT - .1 + (3.5 - inner) * .04, .12);
        if (k > 0) { cline(c, [[x, 270], [x, 270 - 150 * k]], { w: 10, seed: 1300 + i, col: '#d6dbe6', tip: false }); if (k >= 1) arrowHead(c, x, 112, -Math.PI / 2, 16, { w: 7, seed: 1320 + i, col: '#d6dbe6' }); }
      }
      cline(c, [[-320, 150], [320, 150]], { w: 10, seed: 1310 }); cline(c, [[-320, 250], [320, 250]], { w: 10, seed: 1311 });
      const gk = pr(t, gtT, .2);
      if (gk > 0) { ccirc(c, 0, 200, 26, { w: 9, seed: 1330, col: P.gold, prog: gk }); chand(c, 'GATED', 0, 330, 64, { font: 'LG', col: P.red, prog: pr(t, gtT + .08, .25) }); }
    },
    light(cam, t, st) {
      const k = pr(t, gtT - .05, .35); if (k <= 0) return;
      const [lx, ly] = wl(st, 120, 900), p0 = wl(st, -300, 150), p1 = wl(st, 300, 150);
      barShadows(cam, lx, ly, p0, p1, 9, 560 * eout(k), .8);
    },
  });
  HITS.push([gtT, .7]);

  // ===== S7 · "Damn, where we stayin'?" (L12) =====
  const dmT = wt(12, 2), syT = wt(12, 5);
  station({ s: 4570, r: -100,
    chalk(c, t) {
      adult(c, -170, 230, { s: 1.0, skirt: true, dress: P.purple, seed: 1401, arms: [[[-50, -140]], [[60, -130], [92, -110]]] });
      kid(c, 50, 240, { s: 1.05, seed: 1402, face: t > dmT ? 'o' : 'smile', shirt: P.gold });
      crect(c, 110, 120, 130, 84, { w: 9, col: P.orange, seed: 1403 }); cline(c, [[150, 120], [158, 92], [192, 92], [200, 120]], { w: 8, col: P.orange, seed: 1404, tip: false });
      cbubble(c, '!', -90, -260, 240, { fill: P.red, prog: pr(t, dmT - .05, .12) });
      cbubble(c, '?', 150, -300, 290, { fill: P.gold, prog: pr(t, syT - .1, .3) });
    },
  });

  // ===== S8 · første nat: måne + stjerner, skud = hvide blink, bolden ruller væk på "playin'" (L13) =====
  const ngT = wt(13, 1), gsT = wt(13, 2), plT = wt(13, 5);
  const GUNS = [gsT, gsT + .25, gsT + .48];
  station({ s: 5115, r: -780,
    chalk(c, t) {
      const mk2 = pr(t, ngT - .15, .35);
      const moon = cc => { cc.arc(-170, -200, 125, 0, 7); cc.moveTo(-60, -250); cc.arc(-115, -250, 115, 0, 7, true); };
      if (mk2 > 0) cfill(c, moon, { col: P.gold, p: .7 * mk2, gap: 11, bb: [-300, -330, 260, 260], seed: 1501 });
      for (let i = 0; i < 9; i++) {
        const sx = -10 + rnd(i * 3 + 1) * 330, sy = -400 + rnd(i * 5 + 2) * 300, k = pr(t, ngT + i * .05, .12); if (k <= 0) continue;
        const j = 1 + pulse(t, GUNS[i % 3], .25) * .8, L = 18 * j;
        cline(c, [[sx - L, sy], [sx + L, sy]], { w: 7, seed: 1510 + i, tip: false, col: P.chalk }); cline(c, [[sx, sy - L], [sx, sy + L]], { w: 7, seed: 1520 + i, tip: false, col: P.chalk });
      }
      for (let r = 0; r < 3; r++) crect(c, 60, 40 + r * 110, 110, 110, { w: 8, seed: 1530 + r, tip: false });
      chand(c, '1st NIGHT', -150, 60, 58, { font: 'LG', col: P.sky, prog: pr(t, ngT - .05, .3) });
    },
    props(g, t) {
      if (t < plT - .08) ball(g, 115, 200, 46, 0);
      else { const k = clamp((t - plT + .08) / 1.3); ball(g, 115 + k * k * 1100, 200 + k * k * 300, 46, k * k * 16); }
    },
    light(cam, t, st) { GUNS.forEach((g0, i) => { if (t < g0) return; const a = Math.max(0, 1 - (t - g0) / .16); const [x, y] = wl(st, -950 + i * 150, -150 + i * 160); flash(cam, x, y, 1500, 1.7 * a); }); },
  });
  GUNS.forEach((g0, i) => HITS.push([g0, 1 - i * .15]));

  // ===== S9 · sov på gulvet – første sal (L14) =====
  const flT = wt(14, 5), fsT = wt(14, 10);
  station({ s: 5660, r: -100,
    chalk(c, t) {
      cline(c, [[-300, 220], [-300, -420], [300, -420], [300, 220], [-300, 220]], { w: 11, seed: 1601 });
      cline(c, [[-300, 10], [300, 10]], { w: 9, seed: 1602 }); cline(c, [[-300, -205], [300, -205]], { w: 9, seed: 1603 });
      for (let f = 0; f < 2; f++) for (let k = 0; k < 3; k++) crect(c, -240 + k * 180, -380 + f * 215, 110, 110, { w: 6, seed: 1610 + f * 3 + k, tip: false });
      const mk3 = pr(t, flT - .15, .3);
      if (mk3 > 0) { crect(c, -250, 150, 330, 54, { w: 9, col: P.sky, seed: 1620, prog: mk3 }); }
      if (mk3 > .5) kid(c, -205, 300, { s: .62, pose: 'sleep', seed: 1621, face: 'sleep', blanket: P.pink, prog: clamp((mk3 - .5) * 2) });
      if (mk3 > .9) chand(c, 'z z Z', 160, 80, 62, { font: 'LG', col: P.chalk, prog: pr(t, flT + .2, .35) });
      const fk = pr(t, fsT - .1, .25);
      if (fk > 0) { cfill(c, cc => cc.rect(-292, 18, 584, 196), { col: P.gold, p: .22 * fk, gap: 14, bb: [-300, 10, 600, 210] }); cbubble(c, '1ST', 205, 105, 96, { fill: P.gold, prog: pr(t, fsT, .25) }); }
    },
  });

  // ===== S10 · "stay away from that window" + boom boom boom (L15) =====
  const wnT = wt(15, 5);
  station({ s: 6205, r: -780,
    chalk(c, t) {
      const k = pr(t, wnT - .3, .4);
      crect(c, -240, -360, 480, 440, { w: 14, seed: 1701, prog: k });
      cline(c, [[0, -360], [0, 80]], { w: 10, seed: 1702, prog: k }); cline(c, [[-240, -140], [240, -140]], { w: 10, seed: 1703, prog: k });
      if (k > .6) for (const sd of [-1, 1]) cfill(c, cc => { cc.moveTo(sd * 240, -360); cc.quadraticCurveTo(sd * 150, -200, sd * 205, 80); cc.lineTo(sd * 240, 80); cc.closePath(); }, { col: P.pink, p: .55, gap: 9, bb: [sd < 0 ? -240 : 140, -360, 100, 440] });
      cline(c, [[-275, 80], [275, 80]], { w: 13, seed: 1704 });
      // drengen dukker sig under karmen (kun issen + øjne + dreads)
      const dk = pr(t, BOOMS[0] - .1, .2);
      const hy = 150 + (1 - dk) * -40;
      ccirc(c, 60, hy, 42, { w: 8, seed: 1705 });
      for (let i = 0; i < 6; i++) cline(c, [[24 + i * 14, hy - 38], [16 + i * 15, hy - 2]], { w: 7, col: '#c28a5a', seed: 1706 + i, tip: false });
      cline(c, [[44, hy - 6], [44, hy + 2]], { w: 7, seed: 1712, tip: false }); cline(c, [[76, hy - 6], [76, hy + 2]], { w: 7, seed: 1713, tip: false });
      BOOMS.forEach((b, i) => { const bk = pr(t, b - .03, .1); if (bk > 0) chand(c, 'BOOM', [-170, 170, 0][i], [-250, -40, -270][i] + (i === 2 ? 0 : 0), 66 + i * 8, { font: 'LG', col: [P.chalk, P.gold, P.red][i], prog: bk, rot: [-.2, .15, -.05][i] }); });
    },
    light(cam, t, st) {
      BOOMS.forEach((b, i) => {
        const a = t > b ? Math.max(0, 1 - (t - b) / .24) : 0; if (a <= 0) return;
        const [x, y] = wl(st, 0, -700); flash(cam, x, y, 1100, 1.1 * a);
        const c = lctx; lightCam(cam); c.save(); const [ox, oy] = wl(st, 0, 0); c.translate(ox, oy); c.rotate(st.ang); c.globalCompositeOperation = 'lighter'; c.fillStyle = `rgba(255,246,226,${.55 * a})`;
        const off = 380 + i * 50; for (const [px, py, pw, ph] of [[-225, -345, 210, 195], [15, -345, 210, 195], [-225, -125, 210, 190], [15, -125, 210, 190]]) c.fillRect(px + off * .2, py + off, pw, ph);
        c.restore(); c.globalCompositeOperation = 'source-over';
      });
    },
  });
  BOOMS.forEach(b => HITS.push([b, .8]));

  // ===== S11 · "this where it started" (START-streg) + tre etager, otte etager, lejligheder (L16-L17) =====
  const stT0 = wt(16, 4), thT = wt(17, 0), eiT = wt(17, 2), apT = wt(17, 5);
  station({ s: 6750, r: -100, R: 1500,
    chalk(c, t) {
      const sk = pr(t, stT0 - .15, .3);
      cline(c, [[-330, 170], [330, 170]], { w: 15, seed: 1801, prog: sk });
      cbubble(c, 'START', 0, 270, 112, { fill: P.red, prog: pr(t, stT0 - .05, .3) });
      block(c, -180, 140, { floors: 3, cols: 3, fw: 70, fh: 78, prog: pr(t, thT - .12, .45), lit: pr(t, apT, .5), seed: 1901 });
      block(c, 165, 140, { floors: 8, cols: 3, fw: 64, fh: 56, prog: pr(t, eiT - .12, .55), lit: pr(t, apT + .08, .5), seed: 1902 });
      chand(c, '3', -180, -170, 96, { font: 'LG', col: P.gold, prog: pr(t, thT + .25, .25) });
      chand(c, '8', 165, -400, 110, { font: 'LG', col: P.gold, prog: pr(t, eiT + .35, .25) });
    },
  });
  HITS.push([stT0, .4]);

  // ===== S12 · SECTION 8, mødre og småbørn (L18) + skyggerne af dem, man skal passe på (L19) =====
  const scT = wt(18, 0), s8T = wt(18, 1), mmT = wt(18, 3), tdT = wt(18, 5);
  const shT = [wt(19, 0), wt(19, 1), wt(19, 3)];
  station({ s: 7295, r: -780, R: 1600,
    chalk(c, t) {
      crect(c, -120, -440, 240, 230, { w: 12, seed: 2001, prog: pr(t, scT - .15, .3) });
      cbubble(c, '8', 0, -322, 190, { fill: P.gold, prog: pr(t, s8T - .08, .22) });
      chand(c, 'SECTION', 0, -486, 74, { font: 'LG', col: P.chalk, prog: pr(t, scT - .08, .3) });
      const fk = pr(t, mmT - .4, .5);
      adult(c, -240, 220, { s: .72, skirt: true, dress: P.pink, seed: 2010, prog: fk, arms: [[[-46, -120]], [[50, -130], [80, -118]]] });
      adult(c, 220, 220, { s: .72, skirt: true, dress: P.mint, seed: 2011, prog: fk, arms: [[[-56, -128], [-80, -116]], [[46, -120]]] });
      if (fk > .5) { crect(c, -175, 105, 90, 58, { w: 7, seed: 2012, tip: false, col: P.sky }); ccirc(c, -160, 178, 14, { w: 6, seed: 2013, tip: false }); ccirc(c, -100, 178, 14, { w: 6, seed: 2014, tip: false }); cline(c, [[-85, 105], [-70, 80]], { w: 7, seed: 2017, tip: false }); }
      const tk = pr(t, tdT - .12, .35);
      kid(c, 30, 225, { s: .46, seed: 2015, prog: tk, dreads: false, shirt: P.sky, num: false });
      kid(c, 105, 225, { s: .42, seed: 2016, prog: tk, dreads: false, shirt: P.pink, num: false });
    },
    light(cam, t, st) {
      // dræbere, voldtægtsmænd og røvere = kun anonyme, lange skygger, der glider ind over tegningen
      shT.forEach((s0, i) => { const k = pr(t, s0 - .1, .45); if (k <= 0) return; const fade = 1 - pr(t, 39.15, .4);
        const [x, y] = wl(st, -250 + i * 250, 700); personShadow(cam, x, y, st.ang + (i - 1) * .16, 1050 * eout(k), .95 * fade, i + 1); });
    },
  });
  shT.forEach(s0 => HITS.push([s0, .4]));

  // ===== S13 · "I adapt" – drengen tager gadens farve og hætte på (L20) =====
  const adT = wt(20, 2);
  station({ s: 7840, r: -100,
    chalk(c, t) {
      const k = pr(t, adT - .1, .5);
      kid(c, 0, 230, { s: 1.15, seed: 2101, shirt: mixHex(P.pink, '#6b7284', k), face: k > .5 ? 'mad' : 'smile', num: false, hair: '#c28a5a', shoes: mixHex(P.sky, '#6b7284', k) });
      if (k > .25) { const hp = []; for (let i = 0; i <= 18; i++) { const a = Math.PI * .92 + i / 18 * Math.PI * 1.16; hp.push([Math.cos(a) * 56 * 1.15, 230 + (-150 + Math.sin(a) * 56) * 1.15]); } hp.unshift([-40 * 1.15, 230 - 108 * 1.15]); hp.push([40 * 1.15, 230 - 108 * 1.15]); cline(c, hp, { w: 13, col: '#8b93a6', seed: 2102, prog: pr(t, adT + .1, .35) }); }
      for (let i = 0; i < 2; i++) { const sd = i ? 1 : -1; cline(c, [[sd * 330, 30], [sd * 170, 30]], { w: 11, col: '#8b93a6', seed: 2103 + i, prog: k }); if (k >= 1) arrowHead(c, sd * 170, 30, i ? Math.PI : 0, 30, { w: 11, col: '#8b93a6', seed: 2105 + i }); }
      // farverne før (små kridtprikker i pastel), der bliver grå
      for (let i = 0; i < 10; i++) ccirc(c, -300 + rnd(i * 4 + 9) * 600, -300 + rnd(i * 6 + 3) * 160, 12, { w: 8, seed: 2110 + i, tip: false, col: mixHex([P.pink, P.sky, P.mint, P.gold][i % 4], '#596070', k) });
    },
  });

  // ===== S14 · kæmpe hver dag (POW + tællestreger), stadig NEW (L21) =====
  const fgT = wt(21, 3), dyT = wt(21, 5), nwT = wt(21, 9);
  station({ s: 8385, r: -780,
    chalk(c, t) {
      const fk = pr(t, fgT - .08, .25);
      for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283, r1 = (i % 2 ? 120 : 190) * eout(fk); if (fk > 0) cline(c, [[Math.cos(a) * 60 - 150, Math.sin(a) * 60 - 250], [Math.cos(a) * r1 - 150, Math.sin(a) * r1 - 250]], { w: 11, col: i % 2 ? P.gold : P.red, seed: 2200 + i, tip: false }); }
      if (fk > .5) cbubble(c, 'POW', -150, -250, 80, { fill: P.red });
      for (let gI = 0; gI < 8; gI++) { const k = pr(t, dyT - .3 + gI * .06, .1); if (k <= 0) continue; const gx = -300 + (gI % 4) * 140, gy = 60 + Math.floor(gI / 4) * 150;
        for (let i = 0; i < 4; i++) cline(c, [[gx + i * 24, gy], [gx + i * 24, gy + 100]], { w: 8, seed: 2210 + gI * 5 + i, tip: false, prog: k }); cline(c, [[gx - 14, gy + 80], [gx + 92, gy + 20]], { w: 8, seed: 2250 + gI, tip: false, prog: k }); }
      kid(c, 210, -40, { s: .8, pose: 'fists', seed: 2260, face: 'mad', num: false, shirt: '#6b7284', hair: '#c28a5a' });
      const nk = pr(t, nwT - .1, .25);
      if (nk > 0) { cbubble(c, 'NEW', 210, -380, 96, { fill: P.mint, prog: nk }); cline(c, [[210, -330], [210, -265]], { w: 9, seed: 2270, prog: nk, tip: false }); }
    },
  });
  HITS.push([fgT, .8], [dyT, .3]);

  // ===== S15 · "we ain't go to the same school" – to skoler ≠ + rigtig rygsæk (L22) =====
  const smT = wt(22, 9), shlT = wt(22, 10);
  function school(c, x, y, roof, seed, k) {
    cline(c, [[x - 150, y], [x - 150, y - 200], [x + 150, y - 200], [x + 150, y], [x - 150, y]], { w: 10, seed, prog: k });
    cline(c, [[x - 175, y - 200], [x, y - 310], [x + 175, y - 200]], { w: 10, col: roof, seed: seed + 1, prog: k });
    if (k >= 1) { ccirc(c, x, y - 250, 22, { w: 7, col: P.gold, seed: seed + 2, tip: false }); crect(c, x - 30, y - 90, 60, 90, { w: 7, col: P.sky, seed: seed + 3, tip: false }); for (const sd of [-1, 1]) crect(c, x + sd * 95 - 25, y - 170, 50, 46, { w: 6, seed: seed + 4 + sd, tip: false }); }
  }
  station({ s: 8930, r: -100,
    chalk(c, t) {
      school(c, -175, 120, P.red, 2301, pr(t, 43.2, .5));
      school(c, 175, 120, P.purple, 2311, pr(t, 43.45, .5));
      const k = pr(t, smT - .06, .2);
      if (k > 0) { cline(c, [[-35, -80], [35, -80]], { w: 13, col: P.gold, seed: 2320, prog: k }); cline(c, [[-35, -40], [35, -40]], { w: 13, col: P.gold, seed: 2321, prog: k }); cline(c, [[22, -120], [-22, 0]], { w: 13, col: P.red, seed: 2322, prog: pr(t, smT + .06, .15) }); }
      chand(c, 'SCHOOL', -175, 190, 60, { font: 'LG', col: P.chalk, prog: pr(t, shlT - .05, .25) });
      chand(c, 'SCHOOL', 175, 190, 60, { font: 'LG', col: P.chalk, prog: pr(t, shlT + .05, .25) });
      chand(c, 'they ain\'t know me', 0, -390, 58, { col: P.sky, prog: pr(t, wt(22, 1), .5) });
    },
    props(g, t) { backpack(g, -150, 330, .5, -.5); },
  });

  // ===== S16 · sure ansigter (mad) + NYE SKO i POV (L23) =====
  const mdT = wt(23, 1), nsT = wt(23, 7), shoT = wt(23, 8);
  station({ s: 9475, r: -780,
    chalk(c, t) {
      for (let i = 0; i < 3; i++) { const k = pr(t, mdT - .12 + i * .07, .25); if (k <= 0) continue; const fx = -250 + i * 250, fy = -330 + (i % 2) * 70, col = [P.pink, P.sky, P.mint][i];
        ccirc(c, fx, fy, 76, { w: 10, seed: 2400 + i, prog: k, col });
        if (k >= 1) { cline(c, [[fx - 44, fy - 34], [fx - 12, fy - 18]], { w: 9, seed: 2410 + i, tip: false, col }); cline(c, [[fx + 44, fy - 34], [fx + 12, fy - 18]], { w: 9, seed: 2420 + i, tip: false, col }); cline(c, [[fx - 28, fy + 38], [fx, fy + 26], [fx + 28, fy + 38]], { w: 9, seed: 2430 + i, tip: false, col }); }
      }
      chand(c, 'MAD', 0, -160, 70, { font: 'LG', col: P.red, prog: pr(t, mdT + .1, .25) });
      const k2 = pr(t, nsT - .05, .25);
      for (let i = 0; i < 10; i++) if (k2 > 0) { const a = i / 10 * 6.283; cline(c, [[Math.cos(a) * 300, 260 + Math.sin(a) * 170], [Math.cos(a) * (300 + 80 * k2), 260 + Math.sin(a) * (170 + 50 * k2)]], { w: 9, col: P.gold, seed: 2440 + i, tip: false }); }
    },
    above(g, t, cam) { const k = pr(t, nsT - .3, .45) * (1 - pr(t, 47.15, .3)); if (k > 0) povShoes(g, t, k, pr(t, shoT - .05, .5)); },
  });
  HITS.push([shoT, .45]);

  // ===== S17 · "that's what that crack do" – en rigtig revne flækker familietegningen (L24) =====
  const ckT = wt(24, 4);
  station({ s: 10020, r: -100,
    chalk(c, t) {
      house(c, 0, -230, { s: .45, basement: false, seed: 2506 });
      adult(c, -230, 230, { s: .85, bun: true, glasses: true, skirt: true, dress: P.purple, seed: 2501, arms: [[[-46, -120]], [[50, -150], [90, -150]]] });
      adult(c, -20, 230, { s: .9, skirt: true, dress: P.pink, seed: 2502, arms: [[[-56, -150], [-90, -150]], [[50, -150], [90, -150]]] });
      kid(c, 180, 240, { s: .8, seed: 2503, face: t > ckT + .1 ? 'sad' : 'smile' });
      cbubble(c, 'FAMILY', 0, -470, 80, { fill: P.pink });
    },
    props(g, t) { crackGrow(g, t, ckT); },
  });
  HITS.push([ckT, 1.15]);

  // ===== S18 · stedfar med kasket + TRAP-døren (L25) =====
  const sdT = wt(25, 0), trT = wt(25, 5);
  station({ s: 10565, r: -780,
    chalk(c, t) {
      adult(c, -170, 250, { s: 1.0, cap: P.red, jacket: P.orange, seed: 2601, prog: pr(t, sdT - .3, .5), arms: [[[-55, -150]], [[60, -170], [100, -150]]] });
      chand(c, 'STEPDAD', -170, 320, 54, { font: 'LG', col: P.chalk, prog: pr(t, sdT, .3) });
      const k = pr(t, trT - .2, .3);
      crect(c, 40, -110, 260, 330, { w: 12, seed: 2602, prog: k });
      if (k > .5) { cfill(c, cc => cc.rect(62, -88, 216, 286), { col: '#3a3f4c', p: .9, gap: 7, bb: [62, -88, 216, 286] }); ccirc(c, 250, 60, 12, { w: 8, col: P.gold, seed: 2603, tip: false }); }
      cbubble(c, 'TRAP', 170, -190, 96, { fill: P.red, prog: pr(t, trT - .05, .25) });
    },
  });

  // ---------- kamera ----------
  const K = [], key = (t, s, z, ox, oy) => K.push([t, s, z, ox, oy]);
  // en station: ankomst (stationen ved skærm-y Ys) og afgang (kameraet er gledet lidt frem)
  const visit = (st, tA, tL, z = 1, Ys = 1130, dz = .05, fwd = 50) => { const ox = st.r * .95 + 20 + (st.cx || 0); key(tA, st.s, z, ox, (Ys - 960) / z); key(tL, st.s + fwd, z + dz, ox, (Ys - 960) / z); };
  key(0, 0, .92, -40, -260);
  key(1.45, 0, .93, -40, -300);
  key(2.7, 0, 1.2, 80, -1700);
  key(4.35, 0, 1.18, 70, -1650);
  key(5.4, 0, 1.0, 20, -1200);
  key(6.45, 0, .95, -20, -640);
  key(7.35, 0, .92, -40, -290);
  key(8.35, 40, .9, -40, -170);
  key(9.35, 230, .5, -200, -100);           // "streets": zoom ud – hele gaden, kantsten og lamper
  visit(ST[1], 10.05, 11.6, 1.12);
  visit(ST[2], 12.15, 15.35, 1.1, 1060, .12, 60);
  visit(ST[3], 15.75, 17.3, 1.15, 1100);
  visit(ST[4], 17.6, 19.3, 1.2);
  visit(ST[5], 19.75, 21.45, 1.0, 1060);
  visit(ST[6], 22.0, 23.45, 1.0, 1000);
  visit(ST[7], 23.8, 25.3, 1.12);
  visit(ST[8], 25.6, 27.2, 1.1);
  visit(ST[9], 27.55, 29.35, 1.08);
  visit(ST[10], 29.75, 31.65, 1.1, 1080, .1);
  visit(ST[11], 31.95, 34.9, 1.0, 1100, .06, 70);
  visit(ST[12], 35.05, 39.25, 1.0, 1080, .1, 90);
  visit(ST[13], 39.6, 41.0, 1.15);
  visit(ST[14], 41.3, 43.0, 1.1);
  visit(ST[15], 43.35, 45.0, 1.1);
  visit(ST[16], 45.3, 47.25, 1.1);
  visit(ST[17], 47.6, 49.0, 1.05);
  visit(ST[18], 49.2, 50.75, 1.1);
  key(OUT_T0, PERIM, .92, -40, -260);     // pisk hjem til kongen (åbningsbilledet)
  key(TOTAL, PERIM, .92, -40, -260);
  CAMK = K;
}

// rigtige sko i POV (man kigger ned på sine egne nye sko: buksebenene kommer ind fra underkanten). Ingen logoer.
function povShoes(g, t, k, shine) {
  g.save(); scrT(g);
  const e = eout(k), yoff = (1 - e) * 760;
  for (const sd of [-1, 1]) {
    const fx = 540 + sd * 165, fy = 1420 + yoff, bob = Math.sin(t * 2.1 + sd) * 4;
    // skoen set ovenfra: snuden op, snørebånd i midten, hælen skjult under bukserne
    g.save(); g.translate(fx + sd * 6, fy - 120 + bob); g.rotate(sd * .06);
    shadowOn(g, 34, 14, 26, .75); g.fillStyle = P.gold; g.beginPath(); g.ellipse(0, 4, 106, 206, 0, 0, 7); g.fill(); shadowOff(g);   // mellemsål (guld)
    g.fillStyle = '#b98f2c'; g.beginPath(); g.ellipse(0, 10, 106, 204, 0, 0, Math.PI); g.fill();
    const sg = g.createLinearGradient(-100, 0, 100, 0); sg.addColorStop(0, '#d7d4cc'); sg.addColorStop(.45, '#fbfaf6'); sg.addColorStop(1, '#cbc8c0');
    g.fillStyle = sg; g.beginPath(); g.ellipse(0, -4, 96, 194, 0, 0, 7); g.fill();
    g.fillStyle = '#ebe8e0'; g.beginPath(); g.ellipse(0, -112, 80, 80, 0, 0, 7); g.fill();               // tåkappe
    g.strokeStyle = 'rgba(140,135,125,.55)'; g.lineWidth = 3; g.setLineDash([7, 6]); g.beginPath(); g.ellipse(0, -112, 80, 80, 0, Math.PI * 1.05, Math.PI * 1.95, true); g.stroke(); g.setLineDash([]);
    g.fillStyle = '#e2dfd7'; rrect(g, -44, -70, 88, 190, 30); g.fill();                                   // tunge
    g.strokeStyle = P.purple; g.lineWidth = 9; g.lineCap = 'round';
    for (let i = 0; i < 5; i++) { const y = -52 + i * 30; g.beginPath(); g.moveTo(-40, y); g.lineTo(40, y + 16); g.stroke(); g.beginPath(); g.moveTo(40, y); g.lineTo(-40, y + 16); g.stroke(); }
    g.fillStyle = '#c9c5bc'; for (let i = 0; i < 5; i++) for (const x of [-46, 46]) { g.beginPath(); g.arc(x, -48 + i * 30, 5, 0, 7); g.fill(); }
    g.restore();
    // bukseben (jeans) over hælen og anklen
    const jy = fy - 30 + bob;
    const jg = g.createLinearGradient(fx - 150, 0, fx + 150, 0); jg.addColorStop(0, '#17233a'); jg.addColorStop(.5, '#36527f'); jg.addColorStop(1, '#141d33');
    shadowOn(g, 30, 0, -12, .6); g.fillStyle = jg; g.beginPath(); g.moveTo(fx - 128, jy); g.quadraticCurveTo(fx, jy - 26, fx + 128, jy); g.lineTo(fx + 235, 1990); g.lineTo(fx - 235, 1990); g.closePath(); g.fill(); shadowOff(g);
    g.strokeStyle = 'rgba(210,175,95,.55)'; g.lineWidth = 3; g.setLineDash([9, 7]); g.beginPath(); g.moveTo(fx - 118, jy + 16); g.quadraticCurveTo(fx, jy - 8, fx + 118, jy + 16); g.stroke(); g.setLineDash([]);
    g.strokeStyle = 'rgba(255,255,255,.08)'; g.lineWidth = 2; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(fx - 60 + i * 40, jy + 30); g.lineTo(fx - 90 + i * 60, 1990); g.stroke(); }
    if (shine > 0 && shine < 1) { g.globalAlpha = Math.sin(shine * Math.PI); g.fillStyle = '#fff'; const sx = fx + sd * 40, sy = fy - 290; g.beginPath(); g.moveTo(sx, sy - 44); g.lineTo(sx + 10, sy - 10); g.lineTo(sx + 44, sy); g.lineTo(sx + 10, sy + 10); g.lineTo(sx, sy + 44); g.lineTo(sx - 10, sy + 10); g.lineTo(sx - 44, sy); g.lineTo(sx - 10, sy - 10); g.closePath(); g.fill(); g.globalAlpha = 1; }
  }
  g.restore();
}
// revnen gror op gennem tegningen på ordet (rigtig revne i asfalten, ikke kridt)
function crackGrow(g, t, t0) {
  const k = pr(t, t0 - .04, .28); if (k <= 0) return;
  const pts = []; for (let i = 0; i <= 20; i++) pts.push([70 + Math.sin(i * 1.7) * 26 + (rnd(i + 3) - .5) * 34, 560 - i * 55]);
  const [q] = pcut(pts, eout(k)); if (q.length < 2) return;
  g.save(); g.lineCap = 'round'; g.lineJoin = 'round';
  g.strokeStyle = 'rgba(0,0,0,.92)'; g.lineWidth = 9 + 20 * eout(pr(t, t0, .5)); strokePts(g, q);
  g.strokeStyle = 'rgba(150,155,165,.35)'; g.lineWidth = 3; g.save(); g.translate(-9, -3); strokePts(g, q); g.restore();
  for (let b = 0; b < 6; b++) { const i = 3 + b * 3; if (q.length <= i) break; const [x, y] = q[i], sd = b % 2 ? 1 : -1; const bp = [[x, y], [x + sd * 70, y - 26], [x + sd * 130, y - 10]]; const [bq] = pcut(bp, pr(t, t0 + .08 + b * .04, .2)); if (bq.length > 1) { g.strokeStyle = 'rgba(0,0,0,.85)'; g.lineWidth = 6; strokePts(g, bq); } }
  for (let i = 0; i < 10; i++) { const [x, y] = q[Math.min(q.length - 1, 1 + i * 2)]; g.fillStyle = '#2c2f35'; g.beginPath(); g.arc(x + (rnd(i * 5) - .5) * 70, y + (rnd(i * 7) - .5) * 40, 4 + rnd(i) * 7, 0, 7); g.fill(); }
  if (t < t0 + .5) dustPuff(g, q[q.length - 1][0], q[q.length - 1][1], 60, t, 1 - pr(t, t0, .5), 7);
  g.restore();
}

// ---------- bedstemors avis "BAD NEWS" blæser gennem billedet på "bad news" (skal være ude før loopet) ----------
function globalAbove(g, cam, t) {
  const t0 = 53.95, t1 = 54.98; if (t < t0 || t > t1) return;
  const u = (t - t0) / (t1 - t0), m = u < .5 ? .5 * eout(u * 2) : .5 + .5 * ein((u - .5) * 2);
  const x = lerp(1500, -520, m), y = 860 + Math.sin(u * 5) * 50, k = .5 + .5 * Math.sin(t * 11);
  g.save(); scrT(g); newspaper(g, x, y, .95, -.12 + Math.sin(u * 4) * .12, k); g.restore();
}

// ---------- outro: kridt-titel på asfalten (i S0) -> kort med kunstner + LIKE/FØLG/SKRIV ----------
function drawOutro(c, t) {
  if (t < OUT_T0 + .9) return;
  c.save(); scrT(c);
  const t1 = OUT_T0 + 1.0, pa = after(t, t1, .35);
  const Y = 1532;
  c.globalAlpha = pa * .84; c.fillStyle = '#0b0e15'; rrect(c, 140, Y, 800, 330, 26); c.fill();
  c.globalAlpha = pa; c.strokeStyle = 'rgba(245,200,76,.65)'; c.lineWidth = 2; rrect(c, 152, Y + 12, 776, 306, 20); c.stroke();
  c.textAlign = 'center'; c.textBaseline = 'alphabetic';
  const ap = after(t, t1 + .08, .3); c.globalAlpha = ap;
  c.font = '400 50px LG'; if ('letterSpacing' in c) c.letterSpacing = '4px'; c.fillStyle = P.chalk; c.fillText('KING VON', 540, Y + 64);
  if ('letterSpacing' in c) c.letterSpacing = '0px'; c.font = '400 38px GH'; c.fillStyle = P.gold; c.fillText("Don't Want to Be Me", 540, Y + 104);
  const rows = [['♥', 'LIKE', 'hvis den ramte', P.red], ['✓', 'FØLG', 'for mere', P.mint], ['\u{1F4AC}', 'SKRIV', 'hvad du synes', P.sky]];
  rows.forEach(([ic, w, s, icol], i) => {
    const k = after(t, t1 + .4 + i * .28, .25); if (k <= 0) return; const y = Y + 160 + i * 48;
    c.save(); c.globalAlpha = k; c.translate((1 - eout(k)) * 40, 0);
    c.font = '700 34px TTS'; c.textAlign = 'right'; c.fillStyle = icol; c.fillText(ic, 330, y);
    c.font = '400 38px LG'; c.textAlign = 'left'; c.fillStyle = P.chalk; if ('letterSpacing' in c) c.letterSpacing = '3px'; c.fillText(w, 350, y);
    const ww = c.measureText(w).width; if ('letterSpacing' in c) c.letterSpacing = '0px'; c.font = '400 40px GH'; c.fillStyle = P.gold; c.fillText(s, 350 + ww + 20, y + 2);
    c.restore();
  });
  const ok = after(t, t1 + 1.35, .3); if (ok > 0) { c.globalAlpha = ok; c.font = '400 36px GH'; c.fillStyle = P.chalk; c.textAlign = 'center'; c.fillText('og ønsk det næste nummer', 540, Y + 306); }
  c.restore();
}
