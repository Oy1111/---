// ============ KRIDT-INTENTION: streger, skravering, boble-bogstaver, figurer ============
// Alt her tegnes på cctx (intentions-laget) i verdens-koordinater. Farve = kridtets farve, alpha = tryk.
// Kridt-passet i engine.js laver det om til korn på asfalten.

// polyline -> jævnt resamplede punkter med håndrystelse (seed-styret, stabil fra frame til frame)
function wob(pts, seed = 1, jit = 2.2, step = 5, closed = false) {
  const P0 = closed ? [...pts, pts[0]] : pts, out = [];
  let acc = 0;
  for (let i = 0; i < P0.length - 1; i++) {
    const [x0, y0] = P0[i], [x1, y1] = P0[i + 1], L = Math.hypot(x1 - x0, y1 - y0), n = Math.max(1, Math.ceil(L / step));
    const nx = -(y1 - y0) / (L || 1), ny = (x1 - x0) / (L || 1);
    for (let k = 0; k < n; k++) {
      const f = k / n, s = acc + f * L, j = (vnoise(seed * 3.7 + s / 38, seed) - .5) * 2 * jit + (vnoise(seed + s / 9, 7) - .5) * jit * .5;
      out.push([x0 + (x1 - x0) * f + nx * j, y0 + (y1 - y0) * f + ny * j]);
    }
    acc += L;
  }
  const l = P0[P0.length - 1]; out.push([l[0], l[1]]);
  return out;
}
function plen(p) { let L = 0; for (let i = 1; i < p.length; i++) L += Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); return L; }
// klip en punktliste ved andel k af længden -> [punkter, spids]
function pcut(p, k) {
  if (k >= 1) return [p, p[p.length - 1]]; if (k <= 0) return [[], p[0]];
  const T = plen(p) * k; let L = 0; const out = [p[0]];
  for (let i = 1; i < p.length; i++) {
    const d = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]);
    if (L + d >= T) { const f = (T - L) / (d || 1), q = [lerp(p[i - 1][0], p[i][0], f), lerp(p[i - 1][1], p[i][1], f)]; out.push(q); return [out, q]; }
    L += d; out.push(p[i]);
  }
  return [out, p[p.length - 1]];
}
function strokePts(c, p) { c.beginPath(); c.moveTo(p[0][0], p[0][1]); for (let i = 1; i < p.length; i++) c.lineTo(p[i][0], p[i][1]); c.stroke(); }
const TIPS = []; // kridt-spidser denne frame (device-koordinater) til støv + kridtstykke
function tipPush(c, x, y, col, w) { const m = c.getTransform(); TIPS.push({ dx: m.a * x + m.c * y + m.e, dy: m.b * x + m.d * y + m.f, col, w }); }
// kridtstreg: o = {col, w, p (tryk), seed, jit, prog, closed, tip}
function cline(c, pts, o = {}) {
  const w = o.w || 9, p = o.p ?? .95, col = o.col || P.chalk, seed = o.seed || 1;
  let q = wob(pts, seed, o.jit ?? 2.2, 5, o.closed);
  let tip = null;
  if (o.prog !== undefined && o.prog < 1) { if (o.prog <= 0) return null; [q, tip] = pcut(q, o.prog); if (q.length < 2) return null; }
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = col;
  c.globalAlpha = p * .3; c.lineWidth = w * 1.45; strokePts(c, q);          // flosset kant
  c.globalAlpha = p; c.lineWidth = w; strokePts(c, q);                      // hovedstreg
  c.globalAlpha = p * .5; c.lineWidth = w * .45;                            // ekstra tryk i midten (ujævnt)
  c.translate(w * .18, -w * .12); strokePts(c, q);
  c.restore();
  if (tip && o.tip !== false) tipPush(c, tip[0], tip[1], col, w);
  return tip;
}
// former som punktlister
function circPts(x, y, r, n = 0, a0 = -Math.PI / 2, ry = r) { n = n || Math.max(16, Math.round(r / 4)); const o = []; for (let i = 0; i <= n; i++) { const a = a0 + i / n * Math.PI * 2; o.push([x + Math.cos(a) * r, y + Math.sin(a) * ry]); } return o; }
function rectPts(x, y, w, h) { return [[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]]; }
function ccirc(c, x, y, r, o = {}) { return cline(c, circPts(x, y, r, 0, o.a0 ?? -1.4, o.ry ?? r), { ...o, jit: o.jit ?? 1.6 }); }
function crect(c, x, y, w, h, o = {}) { return cline(c, rectPts(x, y, w, h), o); }

// børne-skravering: zigzag i en vinkel, klippet til formen (pathFn bygger stien i c)
function cfill(c, pathFn, o = {}) {
  const col = o.col || P.chalk, p = o.p ?? .7, gap = o.gap || 13, ang = o.ang ?? -.6, seed = o.seed || 3, prog = o.prog ?? 1;
  if (prog <= 0) return;
  c.save(); c.beginPath(); pathFn(c); c.clip();
  const bb = o.bb || [-2000, -2000, 4000, 4000]; // [x, y, w, h]
  const cx = bb[0] + bb[2] / 2, cy = bb[1] + bb[3] / 2, R = Math.hypot(bb[2], bb[3]) / 2 + 20;
  c.translate(cx, cy); c.rotate(ang);
  c.strokeStyle = col; c.lineCap = 'round'; c.lineJoin = 'round'; c.lineWidth = gap * (o.wk || 1.05); c.globalAlpha = p;
  c.beginPath(); let first = true; const ymax = -R + 2 * R * prog;
  for (let y = -R, i = 0; y <= ymax; y += gap, i++) {
    const j = (rnd(seed * 31 + i) - .5) * gap * .5, x0 = -R - 10, x1 = R + 10;
    if (first) { c.moveTo(i % 2 ? x1 : x0, y + j); first = false; }
    c.lineTo(i % 2 ? x0 : x1, y + j + gap * .5);
  }
  c.stroke(); c.restore();
}
// blød, blendet flade (gadekunst-kridt: gnedet ud med hånden)
function csmear(c, pathFn, fill, p = .9) { c.save(); c.globalAlpha = p; c.fillStyle = fill; c.beginPath(); pathFn(c); c.fill(); c.restore(); }

// ---------- kridt-tekst på jorden ----------
const LETTER = {}; // cache af boble-bogstav-lærreder
function bubbleCan(txt, px, colO, colI, font = 'LG') {
  const key = [txt, px, colO, colI, font].join('|'); if (LETTER[key]) return LETTER[key];
  const m = mk(10, 10).getContext('2d'); m.font = `400 ${px}px ${font}`; const tw = m.measureText(txt).width;
  const pad = px * .35, cw = Math.ceil(tw + pad * 2), ch = Math.ceil(px * 1.5), can = mk(cw, ch), x = can.getContext('2d');
  x.font = `400 ${px}px ${font}`; x.textBaseline = 'middle'; x.lineJoin = 'round';
  // indre skravering
  const hatch = mk(cw, ch), hx = hatch.getContext('2d');
  hx.font = x.font; hx.textBaseline = 'middle'; hx.fillStyle = '#fff'; hx.fillText(txt, pad, ch / 2);
  hx.globalCompositeOperation = 'source-in'; hx.strokeStyle = colI; hx.lineWidth = px * .075; hx.lineCap = 'round';
  hx.beginPath(); for (let i = -ch; i < cw + ch; i += px * .1) { hx.moveTo(i, ch); hx.lineTo(i + ch * .7, 0); } hx.stroke();
  x.globalAlpha = .5; x.drawImage(hatch, 0, 0); x.globalAlpha = 1;
  x.strokeStyle = colO; x.lineWidth = px * .085; x.strokeText(txt, pad, ch / 2);
  x.globalAlpha = .25; x.lineWidth = px * .14; x.strokeText(txt, pad, ch / 2);
  return (LETTER[key] = { can, w: cw, h: ch, tw, pad });
}
// boble-ord på jorden: centreret i (x,y), prog = afsløring (venstre->højre, som kridt der trækkes)
function cbubble(c, txt, x, y, px, o = {}) {
  const b = bubbleCan(txt, px, o.col || P.chalk, o.fill || P.gold, o.font || 'LG');
  const prog = o.prog ?? 1; if (prog <= 0) return;
  c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.globalAlpha = o.p ?? .95;
  const vw = b.pad + b.tw * prog + (prog >= 1 ? b.pad : 0);
  c.drawImage(b.can, 0, 0, vw, b.h, -b.w / 2, -b.h / 2, vw, b.h);
  c.restore();
  if (prog < 1) { const co = Math.cos(o.rot || 0), si = Math.sin(o.rot || 0), lx = -b.w / 2 + vw, ly = 0; tipPush(c, x + lx * co - ly * si, y + lx * si + ly * co, o.col || P.chalk, px * .08); }
}
// håndskrift med kridt (Gochi Hand) – til små ord og etiketter i verden
function chand(c, txt, x, y, px, o = {}) {
  const prog0 = o.prog ?? 1;
  if (prog0 > 0 && prog0 < 1) { c.save(); c.font = `400 ${px}px ${o.font || 'GH'}`; const tw = c.measureText(txt).width, x0 = o.align === 'left' ? 0 : -tw / 2, d = x0 + tw * prog0; tipPush(c, x + Math.cos(o.rot || 0) * d, y + Math.sin(o.rot || 0) * d, o.col || P.chalk, px * .06); c.restore(); }
  c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.font = `400 ${px}px ${o.font || 'GH'}`; c.textAlign = o.align || 'center'; c.textBaseline = 'middle';
  c.globalAlpha = o.p ?? .92; c.fillStyle = o.col || P.chalk;
  const prog = o.prog ?? 1;
  if (prog < 1) { const tw = c.measureText(txt).width, x0 = o.align === 'left' ? 0 : -tw / 2; c.beginPath(); c.rect(x0 - 10, -px, tw * prog + 10, px * 2); c.clip(); }
  if (prog > 0) { c.fillText(txt, 0, 0); c.globalAlpha *= .35; c.lineWidth = px * .05; c.strokeStyle = o.col || P.chalk; c.strokeText(txt, 0, 0); }
  c.restore();
}

// ---------- børnetegnet figur (lille Von): rundt hoved, dreads som krøller, trøje 64 ----------
// o: {s, pose:'stand'|'up'|'sleep'|'walk'|'fists'|'hop', col, shirt, crown, prog, seed, face:'smile'|'sad'|'o'|'mad'}
function kid(c, x, y, o = {}) {
  const s = o.s || 1, col = o.col || P.chalk, seed = o.seed || 11, prog = o.prog ?? 1, pose = o.pose || 'stand';
  const wl = (o.w || 7) * Math.max(.7, s), pr = (k0, k1) => clamp((prog - k0) / (k1 - k0));
  c.save(); c.translate(x, y); if (o.rot) c.rotate(o.rot); c.scale(s, s);
  const hr = 34, hy = -150;
  // hoved
  ccirc(c, 0, hy, hr, { col, w: wl, seed, prog: pr(0, .2) });
  // dreads: lange locs, der falder ned over siderne af hovedet (varm brun), som en lille moppe
  if (o.dreads !== false) {
    const hc = o.hair || '#c8905e', n = 9;
    for (let i = 0; i < n; i++) {
      const u = i / (n - 1), a = -Math.PI + .15 + u * (Math.PI - .3), sx = Math.cos(a) * hr * .92, sy = hy + Math.sin(a) * hr * .92;
      const sd = sx < 0 ? -1 : 1, ca = Math.abs(Math.cos(a)), xo = sd * (hr + 12 + ca * 26 + (i % 2) * 8), ye = hy + 26 + (1 - ca) * 8 + (i % 3) * 16;
      const pts = []; for (let k = 0; k <= 7; k++) { const v = k / 7; pts.push([lerp(sx, xo, Math.sin(v * Math.PI / 2)) + Math.sin(v * 7 + i * 2) * 3, lerp(sy - (1 - ca) * 6 * Math.sin(v * Math.PI), ye, v * v)]); }
      cline(c, pts, { col: hc, w: wl * .62, seed: seed + i, prog: pr(.12, .3), tip: false, jit: 1 });
      if (pr(.12, .3) >= 1) ccirc(c, xo, ye + 3, 4.5, { col: hc, w: wl * .55, seed: seed + 40 + i, tip: false });
    }
  }
  // ansigt
  const fp = pr(.2, .3);
  if (fp > 0) {
    cline(c, [[-12, hy - 6], [-12, hy - 2]], { col, w: wl * .9, seed: seed + 20, prog: fp, tip: false });
    cline(c, [[12, hy - 6], [12, hy - 2]], { col, w: wl * .9, seed: seed + 21, prog: fp, tip: false });
    const f = o.face || 'smile';
    if (f === 'smile') cline(c, [[-14, hy + 12], [-6, hy + 18], [6, hy + 18], [14, hy + 12]], { col, w: wl * .7, seed: seed + 22, prog: fp, tip: false });
    if (f === 'sad') cline(c, [[-13, hy + 18], [-5, hy + 13], [5, hy + 13], [13, hy + 18]], { col, w: wl * .7, seed: seed + 22, prog: fp, tip: false });
    if (f === 'o') ccirc(c, 0, hy + 14, 6, { col, w: wl * .6, seed: seed + 22, prog: fp, tip: false });
    if (f === 'mad') { cline(c, [[-20, hy - 16], [-6, hy - 10]], { col, w: wl * .7, seed: seed + 23, prog: fp, tip: false }); cline(c, [[20, hy - 16], [6, hy - 10]], { col, w: wl * .7, seed: seed + 24, prog: fp, tip: false }); cline(c, [[-10, hy + 16], [10, hy + 16]], { col, w: wl * .7, seed: seed + 22, prog: fp, tip: false }); }
    if (f === 'sleep') { cline(c, [[-18, hy - 3], [-7, hy - 1]], { col, w: wl * .6, seed: seed + 25, prog: fp, tip: false }); cline(c, [[18, hy - 3], [7, hy - 1]], { col, w: wl * .6, seed: seed + 26, prog: fp, tip: false }); }
  }
  // krone
  if (o.crown) {
    const cp = pr(.3, .42), cy = hy - hr - 8;
    cline(c, [[-26, cy], [-30, cy - 34], [-14, cy - 16], [0, cy - 42], [14, cy - 16], [30, cy - 34], [26, cy], [-26, cy]], { col: P.gold, w: wl * .9, seed: seed + 30, prog: cp });
  }
  // trøje (trapez) + 64
  const sp = pr(.3, .6), shirt = o.shirt || P.gold;
  const body = [[-34, -112], [34, -112], [40, -30], [-40, -30], [-34, -112]];
  if (pose !== 'sleep') {
    if (sp > 0) cfill(c, cc => { cc.moveTo(-34, -112); cc.lineTo(34, -112); cc.lineTo(40, -30); cc.lineTo(-40, -30); cc.closePath(); }, { col: shirt, p: .55 * sp, gap: 9, bb: [-40, -112, 80, 82], seed: seed + 40 });
    cline(c, body, { col: shirt, w: wl, seed: seed + 41, prog: sp });
    if (o.num !== false && sp > .6) chand(c, '64', 0, -72, 40, { col: P.purple, p: .95 * clamp((sp - .6) / .4), font: 'LG' });
    // arme
    const ap = pr(.55, .78), aw = { col, w: wl, seed: seed + 50, prog: ap };
    if (pose === 'up') { cline(c, [[-32, -104], [-58, -160], [-66, -205]], aw); cline(c, [[32, -104], [58, -160], [66, -205]], { ...aw, seed: seed + 51 }); }
    else if (pose === 'fists') { cline(c, [[-32, -104], [-62, -96], [-52, -132]], aw); cline(c, [[32, -104], [62, -96], [52, -132]], { ...aw, seed: seed + 51 }); if (ap > .9) { ccirc(c, -52, -140, 11, { col, w: wl, seed: seed + 52, tip: false }); ccirc(c, 52, -140, 11, { col, w: wl, seed: seed + 53, tip: false }); } }
    else if (pose === 'walk') { cline(c, [[-32, -104], [-52, -64], [-40, -30]], aw); cline(c, [[32, -104], [56, -70], [70, -48]], { ...aw, seed: seed + 51 }); }
    else { cline(c, [[-32, -104], [-54, -60], [-58, -24]], aw); cline(c, [[32, -104], [54, -60], [58, -24]], { ...aw, seed: seed + 51 }); }
    // ben
    const lp = pr(.75, 1), lw = { col, w: wl, seed: seed + 60, prog: lp };
    if (pose === 'walk') { cline(c, [[-14, -30], [-34, 30], [-52, 30]], lw); cline(c, [[14, -30], [26, 30], [44, 30]], { ...lw, seed: seed + 61 }); }
    else if (pose === 'hop') { cline(c, [[-14, -30], [-18, 30], [-36, 32]], lw); cline(c, [[14, -30], [30, -4], [20, 14]], { ...lw, seed: seed + 61 }); }
    else { cline(c, [[-14, -30], [-18, 30], [-36, 32]], lw); cline(c, [[14, -30], [18, 30], [36, 32]], { ...lw, seed: seed + 61 }); }
    if (o.shoes) { const sk = clamp((lp - .7) / .3); cfill(c, cc => { cc.ellipse(-30, 34, 20, 9, 0, 0, 7); cc.moveTo(50, 34); cc.ellipse(30, 34, 20, 9, 0, 0, 7); }, { col: o.shoes, p: .9 * sk, gap: 6, bb: [-60, 20, 120, 30] }); }
  } else {
    // sovende: liggende krop (vandret) under et tæppe
    cline(c, [[38, hy + 8], [190, hy + 4]], { col, w: wl, seed: seed + 70, prog: sp });
    cfill(c, cc => { cc.moveTo(40, hy - 30); cc.quadraticCurveTo(120, hy - 52, 220, hy - 26); cc.lineTo(220, hy + 30); cc.lineTo(40, hy + 30); cc.closePath(); }, { col: o.blanket || P.sky, p: .6 * sp, gap: 10, bb: [40, hy - 56, 190, 90] });
    cline(c, [[40, hy - 30], [130, hy - 46], [220, hy - 26], [220, hy + 30]], { col: o.blanket || P.sky, w: wl, seed: seed + 71, prog: sp });
  }
  c.restore();
}

// enkel voksen-figur (mor, bedstemor, stedfar…): o = {s, col, hat, bun, glasses, skirt, cap, prog, seed}
function adult(c, x, y, o = {}) {
  const s = o.s || 1, col = o.col || P.chalk, seed = o.seed || 71, prog = o.prog ?? 1, wl = 7;
  const pr = (k0, k1) => clamp((prog - k0) / (k1 - k0));
  c.save(); c.translate(x, y); c.scale(s, s);
  const hy = -250, hr = 30;
  ccirc(c, 0, hy, hr, { col, w: wl, seed, prog: pr(0, .2) });
  if (o.bun) ccirc(c, 0, hy - hr - 12, 14, { col, w: wl, seed: seed + 1, prog: pr(.1, .25), tip: false });
  if (o.glasses) { ccirc(c, -12, hy - 3, 9, { col, w: 5, seed: seed + 2, prog: pr(.15, .3), tip: false }); ccirc(c, 12, hy - 3, 9, { col, w: 5, seed: seed + 3, prog: pr(.15, .3), tip: false }); }
  else if (pr(.15, .3) > 0) { cline(c, [[-10, hy - 5], [-10, hy]], { col, w: 6, seed: seed + 4, prog: pr(.15, .3), tip: false }); cline(c, [[10, hy - 5], [10, hy]], { col, w: 6, seed: seed + 5, prog: pr(.15, .3), tip: false }); }
  if (o.cap) cline(c, [[-32, hy - 12], [-26, hy - 36], [24, hy - 36], [30, hy - 14], [62, hy - 12]], { col: o.cap, w: wl, seed: seed + 6, prog: pr(.2, .35) });
  const bp = pr(.3, .65), bc = o.dress || col;
  if (o.jacket) { const jp = cc => { cc.moveTo(-34, hy + hr + 14); cc.lineTo(34, hy + hr + 14); cc.lineTo(42, -70); cc.lineTo(-42, -70); cc.closePath(); }; cfill(c, jp, { col: o.jacket, p: .6 * bp, gap: 9, bb: [-42, hy + hr, 84, 200], seed: seed + 12 }); cline(c, [[-34, hy + hr + 14], [34, hy + hr + 14], [42, -70], [-42, -70], [-34, hy + hr + 14]], { col: o.jacket, w: wl, seed: seed + 13, prog: bp }); }
  if (o.skirt) { cline(c, [[0, hy + hr], [-46, -60], [46, -60], [0, hy + hr]], { col: bc, w: wl, seed: seed + 7, prog: bp }); cfill(c, cc => { cc.moveTo(0, hy + hr); cc.lineTo(-46, -60); cc.lineTo(46, -60); cc.closePath(); }, { col: bc, p: .45 * bp, gap: 10, bb: [-46, hy, 92, 200], seed }); }
  else cline(c, [[0, hy + hr], [0, -70]], { col: bc, w: wl, seed: seed + 7, prog: bp });
  const ap = pr(.55, .8);
  const arms = o.arms || [[[-46, -120]], [[46, -120]]];
  cline(c, [[0, hy + 60], ...arms[0]], { col, w: wl, seed: seed + 8, prog: ap }); cline(c, [[0, hy + 60], ...arms[1]], { col, w: wl, seed: seed + 9, prog: ap });
  const lp = pr(.75, 1);
  cline(c, [[0, -70], [-22, 0], [-40, 2]], { col, w: wl, seed: seed + 10, prog: lp }); cline(c, [[0, -70], [22, 0], [40, 2]], { col, w: wl, seed: seed + 11, prog: lp });
  c.restore();
}

// hus med kælder (snit): o = {s, prog, col, roofCol, basement:true, light}
function house(c, x, y, o = {}) {
  const s = o.s || 1, col = o.col || P.chalk, prog = o.prog ?? 1, seed = o.seed || 101;
  const pr = (k0, k1) => clamp((prog - k0) / (k1 - k0));
  c.save(); c.translate(x, y); c.scale(s, s);
  // tag
  cline(c, [[-230, -260], [0, -430], [230, -260]], { col: o.roofCol || P.red, w: 10, seed, prog: pr(0, .2) });
  if (pr(.15, .3) > 0) cfill(c, cc => { cc.moveTo(-230, -260); cc.lineTo(0, -430); cc.lineTo(230, -260); cc.closePath(); }, { col: o.roofCol || P.red, p: .45 * pr(.15, .3), gap: 12, bb: [-230, -430, 460, 170], seed });
  // vægge
  cline(c, [[-200, -260], [-200, 0], [200, 0], [200, -260]], { col, w: 10, seed: seed + 1, prog: pr(.15, .4) });
  // dør + vinduer
  crect(c, -40, -130, 80, 130, { col: o.doorCol || P.sky, w: 8, seed: seed + 2, prog: pr(.35, .5) });
  crect(c, -160, -220, 80, 70, { col, w: 7, seed: seed + 3, prog: pr(.4, .55) });
  crect(c, 80, -220, 80, 70, { col, w: 7, seed: seed + 4, prog: pr(.45, .6) });
  if (o.light) { cfill(c, cc => { cc.rect(-160, -220, 80, 70); cc.rect(80, -220, 80, 70); }, { col: P.gold, p: .65 * o.light, gap: 8, bb: [-160, -220, 320, 70] }); }
  // jordlinje + kælder
  if (o.basement !== false) {
    cline(c, [[-300, 0], [300, 0]], { col: '#c9a27a', w: 9, seed: seed + 5, prog: pr(.5, .65) });
    cline(c, [[-200, 0], [-200, 190], [200, 190], [200, 0]], { col, w: 9, seed: seed + 6, prog: pr(.6, .8) });
    // trappe ned
    cline(c, [[120, 0], [120, 40], [150, 40], [150, 80], [180, 80], [180, 120]], { col, w: 6, seed: seed + 7, prog: pr(.7, .85) });
  }
  c.restore();
}

// lejlighedsblok: o = {floors, cols, s, prog (bygges nedefra og op), lit (0..1), col}
function block(c, x, y, o = {}) {
  const fl = o.floors || 3, cols = o.cols || 4, fw = o.fw || 64, fh = o.fh || 70, s = o.s || 1, col = o.col || P.chalk, prog = o.prog ?? 1, seed = o.seed || 201;
  const bw = cols * fw + 40, bh = fl * fh + 20;
  c.save(); c.translate(x, y); c.scale(s, s);
  const hp = clamp(prog * 1.15); const vis = bh * hp;
  cline(c, [[-bw / 2, 0], [-bw / 2, -vis]], { col, w: 9, seed, tip: hp < 1 });
  cline(c, [[bw / 2, 0], [bw / 2, -vis]], { col, w: 9, seed: seed + 1, tip: hp < 1 });
  if (hp >= 1) cline(c, [[-bw / 2 - 8, -bh], [bw / 2 + 8, -bh]], { col, w: 9, seed: seed + 2, prog: clamp((prog * 1.15 - 1) / .15 + .3) });
  for (let f = 0; f < fl; f++) {
    const y0 = -20 - (f + 1) * fh + 14; if (-y0 > vis) break;
    for (let k = 0; k < cols; k++) {
      const wx = -bw / 2 + 20 + k * fw + 10, lit = o.lit ? clamp(o.lit * 3 - rnd(seed + f * 9 + k) * 2) : 0;
      crect(c, wx, y0, fw - 20, fh - 24, { col, w: 5, seed: seed + 10 + f * 7 + k, tip: false });
      if (lit > 0) cfill(c, cc => cc.rect(wx, y0, fw - 20, fh - 24), { col: (f * 3 + k) % 4 ? P.gold : P.orange, p: .7 * lit, gap: 7, bb: [wx, y0, fw - 20, fh - 24] });
    }
  }
  c.restore();
  return { w: bw * s, h: bh * s };
}

// ---------- små baggrunds-doodles (andre børns kridt): stjerne, hjerte, spiral, smiley, sol, kryds-og-bolle, blomst, pil ----------
function doodle(c, kind, x, y, sz, col, seed, p = .5) {
  const o = { col, w: 6, p, seed, tip: false, jit: 1.2 };
  c.save(); c.translate(x, y); c.rotate((rnd(seed) - .5) * .8);
  if (kind === 0) { const pts = []; for (let i = 0; i <= 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? sz * .42 : sz; pts.push([Math.cos(a) * r, Math.sin(a) * r]); } cline(c, pts, o); }
  else if (kind === 1) cline(c, [[0, sz * .8], [-sz, -sz * .1], [-sz * .7, -sz * .7], [0, -sz * .35], [sz * .7, -sz * .7], [sz, -sz * .1], [0, sz * .8]], o);
  else if (kind === 2) { const pts = []; for (let i = 0; i <= 40; i++) { const a = i * .45, r = sz * i / 40; pts.push([Math.cos(a) * r, Math.sin(a) * r]); } cline(c, pts, o); }
  else if (kind === 3) { ccirc(c, 0, 0, sz, o); cline(c, [[-sz * .35, -sz * .2], [-sz * .35, -sz * .05]], o); cline(c, [[sz * .35, -sz * .2], [sz * .35, -sz * .05]], o); cline(c, [[-sz * .45, sz * .3], [0, sz * .5], [sz * .45, sz * .3]], o); }
  else if (kind === 4) { ccirc(c, 0, 0, sz * .5, o); for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283; cline(c, [[Math.cos(a) * sz * .7, Math.sin(a) * sz * .7], [Math.cos(a) * sz, Math.sin(a) * sz]], o); } }
  else if (kind === 5) { for (const k of [-1, 1]) { cline(c, [[k * sz / 3, -sz], [k * sz / 3, sz]], o); cline(c, [[-sz, k * sz / 3], [sz, k * sz / 3]], o); } ccirc(c, -sz * .66, -sz * .66, sz * .2, o); cline(c, [[-sz * .15, -sz * .15], [sz * .15, sz * .15]], o); cline(c, [[sz * .15, -sz * .15], [-sz * .15, sz * .15]], o); }
  else if (kind === 6) { for (let i = 0; i < 5; i++) { const a = i / 5 * 6.283; ccirc(c, Math.cos(a) * sz * .5, Math.sin(a) * sz * .5, sz * .32, o); } ccirc(c, 0, 0, sz * .2, { ...o, col: P.gold }); cline(c, [[0, sz * .7], [0, sz * 1.8]], { ...o, col: P.mint }); }
  else { cline(c, [[-sz, 0], [sz, 0]], o); cline(c, [[sz * .5, -sz * .4], [sz, 0], [sz * .5, sz * .4]], o); }
  c.restore();
}
function doodles(c, seed, lane) {
  const cols = [P.pink, P.sky, P.mint, P.gold, P.chalk, P.orange, P.purple];
  for (let i = 0; i < 7; i++) {
    const sd = lane === 'R' ? -1 : (rnd(seed * 3 + i) < .5 ? -1 : 1), x = sd * rr(seed * 5 + i, 390, 470), y = rr(seed * 7 + i, -380, 420);
    doodle(c, Math.floor(rnd(seed * 11 + i) * 8), x, y, rr(seed * 13 + i, 26, 48), cols[(seed + i) % cols.length], seed * 17 + i, .42);
  }
}
