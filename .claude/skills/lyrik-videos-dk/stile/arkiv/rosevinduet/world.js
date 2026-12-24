// ============ VERDEN: rosevindue + to lancetter, gentaget hver PERIOD (rum) og TOTAL (tid) ============
// Panel-kopi n ligger på y - n*PERIOD og tegnes med tiden t - n*TOTAL. Kameraet stiger fra rosen (y=0) til
// næste rose (y=-PERIOD) på TOTAL s, så den sidste frame viser præcis det samme som den første.
const LX = 490, LWID = 860, LBOT = -1150, LTOP = -PERIOD + 1150; // lancetter: x = ±LX, bredde, nederste/øverste kant
const RR = 900; // rosevinduets radius

// ---------- maler: lag i verdenskoordinater ----------
function painter(cam, ox, oy, tt) {
  const L = { cam, ox, oy, t: tt };
  for (const [nm, c] of [['d', dctx], ['f', fctx], ['g', grctx]]) { c.save(); camT(c, cam); c.translate(ox, oy); L[nm] = c; }
  L.k = (fn, mode, a = 1) => { if (a <= 0) return; K(cam, c => { c.translate(ox, oy); fn(c); }, mode, a); };
  L.done = () => { dctx.restore(); fctx.restore(); grctx.restore(); };
  return L;
}
// glas: fyld en sti med en glasfarve (nocut = ét helt stykke, ingen Voronoi-snit)
function G(L, path, col, nocut = false) {
  const g0 = L.g; g0.save(); g0.globalCompositeOperation = 'destination-out'; g0.beginPath(); path(g0); g0.fill(); g0.restore(); // nyt glas dækker gammel maling
  const d = L.d; d.fillStyle = col; d.beginPath(); path(d); d.fill();
  const f = L.f; f.fillStyle = nocut ? '#ff0000' : '#000000'; f.beginPath(); path(f); f.fill();
}
// glas langs en streg (kæder, strimler)
function GS(L, path, col, w, nocut = false) {
  const d = L.d; d.strokeStyle = col; d.lineWidth = w; d.lineCap = 'round'; d.lineJoin = 'round'; d.beginPath(); path(d); d.stroke();
  const f = L.f; f.strokeStyle = nocut ? '#ff0000' : '#000000'; f.lineWidth = w; f.lineCap = 'round'; f.lineJoin = 'round'; f.beginPath(); path(f); f.stroke();
}
// ekstra blylinje (tegnet som næsten sort glas)
function LEADL(L, path, w = 7) { GS(L, path, P.lead, w, true); }
// sten (hul i glasset)
function STONE(L, path, stroke = 0) {
  const d = L.d; d.save(); d.globalCompositeOperation = 'destination-out'; d.beginPath(); path(d);
  if (stroke) { d.lineWidth = stroke; d.lineCap = 'butt'; d.stroke(); } else d.fill(); d.restore();
}
// grisaille: malede detaljer (mørk brun maling på glasset)
const GRI = (a = .85) => `rgba(26,14,9,${a})`;
function GR(L, fn) { const g = L.g; g.save(); g.strokeStyle = GRI(); g.fillStyle = GRI(); g.lineCap = 'round'; g.lineJoin = 'round'; fn(g); g.restore(); }
function inClip(L, path, fn) {
  for (const c of [L.d, L.f, L.g]) { c.save(); c.beginPath(); path(c); c.clip(); }
  fn(); for (const c of [L.d, L.f, L.g]) c.restore();
}
// ---------- stier ----------
const circ = (x, y, r) => c => c.arc(x, y, r, 0, TAU);
const ell = (x, y, rx, ry, rot = 0) => c => c.ellipse(x, y, rx, ry, rot, 0, TAU);
const rect = (x, y, w, h) => c => c.rect(x, y, w, h);
function rrectP(x, y, w, h, r) { return c => { c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }; }
const poly = pts => c => { c.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) c.lineTo(pts[i], pts[i + 1]); c.closePath(); };
function starP(x, y, R, r, n = 5, rot = -Math.PI / 2) { return c => { for (let i = 0; i < n * 2; i++) { const a = rot + i * Math.PI / n, q = i % 2 ? r : R; i ? c.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q) : c.moveTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } c.closePath(); }; }
// spidsbue (lancet): bund y1, top-spids y0
function archP(x, y0, w, y1) { return c => { const r = w; c.moveTo(x - w / 2, y1); c.lineTo(x - w / 2, y0 + w * .87); c.arc(x + w / 2, y0 + w * .87, r, Math.PI, Math.PI + Math.PI / 3); c.arc(x - w / 2, y0 + w * .87, r, -Math.PI / 3, 0); c.lineTo(x + w / 2, y1); c.closePath(); }; }
function quatreP(x, y, R) { const r = R * .5; return c => { for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2; c.moveTo(x + Math.cos(a) * r + r, y + Math.sin(a) * r); c.arc(x + Math.cos(a) * r, y + Math.sin(a) * r, r, 0, TAU); } }; }
function heartP(x, y, s) { return c => { c.moveTo(x, y + s * .9); c.bezierCurveTo(x - s * 1.3, y + s * .1, x - s * .9, y - s * .9, x, y - s * .35); c.bezierCurveTo(x + s * .9, y - s * .9, x + s * 1.3, y + s * .1, x, y + s * .9); c.closePath(); }; }
function lozP(x, y, w, h) { return poly([x, y - h, x + w, y, x, y + h, x - w, y]); }
function petalP(x, y, ang, r0, r1, wd) { // spids, radial kronblad
  return c => { const ca = Math.cos(ang), sa = Math.sin(ang), px = -sa, py = ca, m = (r0 + r1) / 2;
    c.moveTo(x + ca * r0, y + sa * r0);
    c.quadraticCurveTo(x + ca * m + px * wd, y + sa * m + py * wd, x + ca * r1, y + sa * r1);
    c.quadraticCurveTo(x + ca * m - px * wd, y + sa * m - py * wd, x + ca * r0, y + sa * r0); c.closePath(); };
}

// ---------- medaljon: perlekant + bund; indholdet tegnes i en klip ----------
function medallion(L, shape, x, y, R, field = P.cobalt, ring = P.ruby, fn) {
  const outer = shape === 'circle' ? circ(x, y, R + 46) : shape === 'quatre' ? quatreP(x, y, R + 46) : lozP(x, y, R + 46, R * 1.2 + 52);
  const mid = shape === 'circle' ? circ(x, y, R + 22) : shape === 'quatre' ? quatreP(x, y, R + 22) : lozP(x, y, R + 22, R * 1.2 + 26);
  const inner = shape === 'circle' ? circ(x, y, R) : shape === 'quatre' ? quatreP(x, y, R) : lozP(x, y, R, R * 1.2);
  G(L, outer, ring);
  G(L, mid, P.gold);
  // perler (hvide stykker) i guldbåndet
  const n = shape === 'circle' ? Math.round((R + 34) * TAU / 46) : 0;
  for (let i = 0; i < n; i++) { const a = i / n * TAU; G(L, circ(x + Math.cos(a) * (R + 34), y + Math.sin(a) * (R + 34), 9), P.pearl, true); }
  // smykke-kant: segmenter i skiftende farver mellem guldbåndet og bunden
  if (shape === 'circle') {
    G(L, circ(x, y, R), P.pale);
    const ns = Math.round(R * TAU / 70), cols = [P.ruby, P.green, P.blue, P.amber];
    for (let i = 0; i < ns; i++) { const a0 = i / ns * TAU, a1 = (i + 1) / ns * TAU; G(L, c => { c.arc(x, y, R - 4, a0, a1); c.arc(x, y, R - 26, a1, a0, true); c.closePath(); }, cols[i % 4], true); }
    const innerR = circ(x, y, R - 30); G(L, innerR, field); inClip(L, innerR, () => { diaper(L, x, y, R); if (fn) fn(); }); return;
  }
  G(L, inner, field);
  if (fn) inClip(L, inner, fn);
}

// malet "diaper"-mønster (grisaille) på medaljonens bund: små ringe + kors i et gitter
function diaper(L, x, y, R) {
  GR(L, g => { g.lineWidth = 3; g.strokeStyle = GRI(.3); g.beginPath();
    for (let gy = -R; gy <= R; gy += 52) for (let gx = -R; gx <= R; gx += 52) { const ox = x + gx + ((gy / 52) & 1) * 26, oy = y + gy; g.moveTo(ox + 9, oy); g.arc(ox, oy, 9, 0, TAU); g.moveTo(ox - 20, oy); g.lineTo(ox - 13, oy); g.moveTo(ox + 13, oy); g.lineTo(ox + 20, oy); }
    g.stroke(); });
}
// ---------- bunden i lancetterne: kobolt-mosaik med diagonalt rubin-gitter og guld-knuder ----------
// gitterlinjer: y - u = i*SP og y + u = j*SP (u = x - lancettens venstre kant); knuder hvor de krydser
const SP = 170;
function lancetGround(L, lx, y0, y1) {
  const x0 = lx - LWID / 2;
  G(L, rect(x0, y0, LWID, y1 - y0), '#1a3488');
  inClip(L, rect(x0 + 56, y0, LWID - 112, y1 - y0), () => {
    for (let i = Math.floor((y0 - LWID) / SP) - 1; i <= Math.ceil(y1 / SP) + 1; i++) {
      const b = i * SP;
      GS(L, c => { c.moveTo(x0, b); c.lineTo(x0 + LWID, b + LWID); }, P.rubyD, 15);
      GS(L, c => { c.moveTo(x0, b + LWID); c.lineTo(x0 + LWID, b); }, P.rubyD, 15);
    }
    for (let yy = Math.floor(y0 / (SP / 2)) * SP / 2; yy <= y1; yy += SP / 2) for (let uu = 0; uu <= LWID; uu += SP / 2) {
      if ((Math.round(uu / (SP / 2)) + Math.round(yy / (SP / 2))) % 2) continue;
      G(L, lozP(x0 + uu, yy, 15, 15), P.gold, true);
    }
  });
  // kant: rubin-bånd med perler + guld-strimmel
  for (const side of [0, 1]) {
    const ex = side ? x0 + LWID - 56 : x0;
    G(L, rect(ex, y0, 56, y1 - y0), P.ruby);
    G(L, rect(side ? ex : ex + 44, y0, 12, y1 - y0), P.gold);
    const ps = 46;
    for (let s = Math.ceil(y0 / ps); s <= Math.floor(y1 / ps); s++) G(L, circ(ex + (side ? 34 : 22), s * ps, 9), P.pearl, true);
  }
}

// ---------- ARKITEKTUR pr. etage (kopi n) ----------
function drawArchitecture(cam, n, t) {
  const oy = -n * PERIOD, L = painter(cam, 0, oy, t - n * TOTAL);
  const [, vy0] = s2w(cam, 0, 0), [, vy1] = s2w(cam, W, H);
  const ya = Math.min(vy0, vy1) - oy - 400, yb = Math.max(vy0, vy1) - oy + 400;
  // lancetter (kun det synlige stykke)
  for (const lx of [-LX, LX]) {
    const y0 = Math.max(LTOP + 700, ya), y1 = Math.min(LBOT, yb);
    if (y1 > y0) lancetGround(L, lx, y0, y1);
    // spidsbuen øverst (under næste rose) + lancettens fod (over denne rose) tegnes hvis synlige
    if (ya < LTOP + 900) inClip(L, archP(lx, LTOP, LWID, LTOP + 900), () => lancetGround(L, lx, LTOP - 10, LTOP + 910));
  }
  L.done();
}
// sten-maske: kun lancetter og roser er glas (alle synlige kopier i ÉN sti) – tegnes efter panelerne
function stoneMask(cam) {
  const d = dctx; d.save(); camT(d, cam); d.globalCompositeOperation = 'destination-in'; d.beginPath();
  for (let n = -1; n <= 1; n++) {
    const oy = -n * PERIOD;
    for (const lx of [-LX, LX]) archP(lx, LTOP + oy, LWID, LBOT + oy)(d);
    d.moveTo(RR, oy); d.arc(0, oy, RR, 0, TAU);
  }
  d.fillStyle = '#fff'; d.fill(); d.restore();
}

// ---------- paneler ----------
const PANELS = []; // {name, x, y, R, t0, t1, draw(L, tt, p)}
function drawPanels(cam, t) {
  const [, vy0] = s2w(cam, 0, 0), [, vy1] = s2w(cam, W, H), [, vy2] = s2w(cam, W, 0), [, vy3] = s2w(cam, 0, H);
  const ya = Math.min(vy0, vy1, vy2, vy3), yb = Math.max(vy0, vy1, vy2, vy3);
  for (let n = -1; n <= 1; n++) {
    const oy = -n * PERIOD;
    for (const p of PANELS) {
      const py = p.y + oy, ext = p.ext || (p.R + 120);
      if (py + ext < ya || py - ext > yb) continue;
      const L = painter(cam, 0, oy, t - n * TOTAL); p.draw(L, t - n * TOTAL, p); L.done();
    }
  }
}

// ---------- kamera: monoton kubisk (PCHIP) gennem nøgler, periodisk (y - PERIOD efter TOTAL) – intet overshoot ----------
let CAMK = []; // [t, x, y, z, r]
function camAt(t) {
  const N = CAMK.length, k = CAMK;
  const get = i => { const c = Math.floor(i / N), j = pmod(i, N), e = k[j]; return [e[0] + c * TOTAL, e[1], e[2] - c * PERIOD, e[3], e[4] || 0]; };
  const cyc = Math.floor(t / TOTAL); t -= cyc * TOTAL; // tid uden for [0,TOTAL) = næste/forrige kopi af verdenen
  let i = 0; while (i < N - 1 && k[i + 1][0] <= t) i++;
  const p0 = get(i - 1), p1 = get(i), p2 = get(i + 1), p3 = get(i + 2);
  const h0 = p1[0] - p0[0], h1 = p2[0] - p1[0], h2 = p3[0] - p2[0], u = (t - p1[0]) / h1;
  const tan = (da, db, ha, hb) => { if (da * db <= 0) return 0; const w1 = 2 * hb + ha, w2 = hb + 2 * ha; return (w1 + w2) / (w1 / da + w2 / db); };
  const out = [];
  for (let q = 1; q < 5; q++) {
    const d0 = (p1[q] - p0[q]) / h0, d1 = (p2[q] - p1[q]) / h1, d2 = (p3[q] - p2[q]) / h2;
    const m1 = tan(d0, d1, h0, h1) * h1, m2 = tan(d1, d2, h1, h2) * h1, uu = u * u, uuu = uu * u;
    out.push((2 * uuu - 3 * uu + 1) * p1[q] + (uuu - 2 * uu + u) * m1 + (-2 * uuu + 3 * uu) * p2[q] + (uuu - uu) * m2);
  }
  return { x: out[0], y: out[1] - cyc * PERIOD, z: out[2], r: out[3] };
}
