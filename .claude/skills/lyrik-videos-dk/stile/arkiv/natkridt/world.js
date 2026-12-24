// ============ VERDEN: én karré i Chicago om natten · ruten rundt om den · kameraet ============
// Ruten er et afrundet kvadrat: A(0,0) -> B(0,-S) -> C(S,-S) -> D(S,0) -> A. Kantstenen ligger 420 px inde (til højre
// for kørselsretningen), så gaden (asfalten, hvor barnet tegner) fylder billedet og kantsten/fortov ses i højre kant.
// Kameraet kører med uret; rotationen følger retningen, så vejen altid går "op" på skærmen. Ved A er rotationen 2π = 0.
const BW = 2000, BH = 4400, RC = 520, CURB = 420;
const ROUTE = []; let PERIM = 0;
function buildRoute() {
  // hjørnecentre for de afrundede hjørner (indenfor ruten)
  const pts = [];
  const seg = (x0, y0, x1, y1) => { const L = Math.hypot(x1 - x0, y1 - y0), n = Math.ceil(L / 8); for (let i = 0; i < n; i++) pts.push([lerp(x0, x1, i / n), lerp(y0, y1, i / n)]); };
  const arc = (cx, cy, a0, a1) => { const n = 60; for (let i = 0; i < n; i++) { const a = lerp(a0, a1, i / n); pts.push([cx + Math.cos(a) * RC, cy + Math.sin(a) * RC]); } };
  // start lige efter hjørne A, kører nordpå
  seg(0, -RC, 0, -BH + RC); arc(RC, -BH + RC, Math.PI, Math.PI * 1.5);
  seg(RC, -BH, BW - RC, -BH); arc(BW - RC, -BH + RC, -Math.PI / 2, 0);
  seg(BW, -BH + RC, BW, -RC); arc(BW - RC, -RC, 0, Math.PI / 2);
  seg(BW - RC, 0, RC, 0); arc(RC, -RC, Math.PI / 2, Math.PI);
  pts.push([0, -RC]);
  let L = 0, ang = 0;
  for (let i = 0; i < pts.length; i++) {
    if (i > 0) L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    const j = Math.min(i + 1, pts.length - 1), k = Math.max(0, i - 1);
    const a = Math.atan2(pts[j][1] - pts[k][1], pts[j][0] - pts[k][0]) + Math.PI / 2; // retning -> skærm op
    let ra = a; while (ra < ang - Math.PI) ra += Math.PI * 2; while (ra > ang + Math.PI) ra -= Math.PI * 2; ang = ra;
    ROUTE.push({ s: L, x: pts[i][0], y: pts[i][1], r: ra });
  }
  PERIM = L;
}
function routeAt(s) {
  s = pmod(s, PERIM); let lo = 0, hi = ROUTE.length - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (ROUTE[m].s <= s) lo = m; else hi = m; }
  const a = ROUTE[lo], b = ROUTE[hi], f = (s - a.s) / ((b.s - a.s) || 1);
  return { x: lerp(a.x, b.x, f), y: lerp(a.y, b.y, f), r: lerp(a.r, b.r, f) };
}
// lokal ramme i et rutepunkt: (fremad, højre) -> verden
function frame(s) { const p = routeAt(s), co = Math.cos(p.r), si = Math.sin(p.r); return { ...p, fx: si, fy: -co, rx: co, ry: si }; }
function local(s, right, fwd = 0) { const f = frame(s); return [f.x + f.rx * right + f.fx * fwd, f.y + f.ry * right + f.fy * fwd]; }
const SIDE_S = () => [0, PERIM / 4, PERIM / 2, PERIM * 3 / 4]; // ca. hvor siderne starter (efter hjørnerne)

// ---------- kamera-nøgler: [t, s, z, ox (højre), oy (frem), rot-ekstra] ----------
let CAMK = [];
function monoInterp(ts, vs, t, mono) {
  const n = ts.length; if (t <= ts[0]) return vs[0]; if (t >= ts[n - 1]) return vs[n - 1];
  let i = 0; while (i < n - 2 && t > ts[i + 1]) i++;
  const h = ts[i + 1] - ts[i], d = k => (vs[k + 1] - vs[k]) / (ts[k + 1] - ts[k]);
  const tan = k => {
    if (k === 0 || k === n - 1) return 0;
    const a = d(k - 1), b = d(k);
    if (mono && a * b <= 0) return 0;
    return mono ? 3 * (ts[k + 1] - ts[k - 1]) / ((2 * (ts[k + 1] - ts[k]) + (ts[k] - ts[k - 1])) / a + ((ts[k + 1] - ts[k]) + 2 * (ts[k] - ts[k - 1])) / b) : (vs[k + 1] - vs[k - 1]) / (ts[k + 1] - ts[k - 1]);
  };
  const m0 = tan(i), m1 = tan(i + 1), u = (t - ts[i]) / h, u2 = u * u, u3 = u2 * u;
  return (2 * u3 - 3 * u2 + 1) * vs[i] + (u3 - 2 * u2 + u) * h * m0 + (-2 * u3 + 3 * u2) * vs[i + 1] + (u3 - u2) * h * m1;
}
function camAt(t) {
  const T = CAMK.map(k => k[0]), ch = j => CAMK.map(k => k[j] ?? 0);
  const s = monoInterp(T, ch(1), t, true), z = monoInterp(T, ch(2), t, false), ox = monoInterp(T, ch(3), t, false), oy = monoInterp(T, ch(4), t, false), rx = monoInterp(T, ch(5), t, false);
  const f = frame(s);
  // let hånd-uro (perioder der går op i TOTAL -> sømløst loop)
  const w = k => Math.sin(2 * Math.PI * k * t / TOTAL);
  const hx = 6 * w(7) + 3 * w(13), hy = 5 * Math.cos(2 * Math.PI * 9 * t / TOTAL) + 2 * w(17), hr = .006 * w(5);
  const X = ox + hx, Y = oy + hy;
  return { x: f.x + f.rx * X + f.fx * Y, y: f.y + f.ry * X + f.fy * Y, z, r: f.r + rx + hr, s };
}

// ---------- statiske ting i verden ----------
const LAMPS = [];   // {x, y, px, py, r}: lampe-hoved (lyskeglens centrum) + stolpens fod
const PUDDLES = []; // {x, y, pts}
const CRACKS = [], PATCHES = [], STAINS = [], MANHOLES = [], DRAINS = [];
function blobPts(x, y, rx, ry, seed, n = 22, ang = 0) {
  const o = [], co = Math.cos(ang), si = Math.sin(ang);
  for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, r = 1 + (vnoise(seed + Math.cos(a) * 1.3, seed + Math.sin(a) * 1.3) - .5) * .6; const lx = Math.cos(a) * rx * r, ly = Math.sin(a) * ry * r; o.push([x + lx * co - ly * si, y + lx * si + ly * co]); }
  return o;
}
function addLamp(s, right = CURB + 30, reach = 300) {
  const [px, py] = local(s, right), [x, y] = local(s, right - reach);
  LAMPS.push({ x, y, px, py, s });
}
const KEEP = []; // fri-zoner omkring stationerne: ingen revner/pletter/dæksler dér
const kept = (x, y) => KEEP.some(k => Math.hypot(x - k[0], y - k[1]) < k[2]);
function buildWorld() {
  if (typeof keepZones === 'function') keepZones();
  // gadelamper langs kantstenen (sat ved stationerne i stations.js via LAMP_S)
  for (const L of LAMP_S) Array.isArray(L) ? addLamp(...L) : addLamp(L);
  for (const L of (typeof EXTRA_LAMPS !== 'undefined' ? EXTRA_LAMPS : [])) LAMPS.push({ ...L, s: L.x + L.y });
  // pytter i rendestenen og et par huller
  const pud = typeof PUDDLE_S !== 'undefined' ? PUDDLE_S : [];
  pud.forEach(([s, r, a, b], i) => { if (s > PERIM) return; const f = frame(s), [x, y] = local(s, r); if (kept(x, y)) return; PUDDLES.push({ x, y, pts: blobPts(x, y, a, b, 40 + i * 7, 26, f.r + Math.PI / 2), seed: i }); });
  // revner (forgrenede), lappede felter, oliepletter, kloakdæksler, riste
  for (let i = 0; i < 46; i++) {
    const s = rnd(500 + i) * PERIM, r = rr(600 + i, -650, CURB - 60), [x, y] = local(s, r); const pts = [[x, y]]; let a = rnd(700 + i) * 6.28;
    for (let k = 0; k < 14; k++) { a += (rnd(800 + i * 20 + k) - .5) * 1.1; const l = rr(900 + i * 20 + k, 14, 46); pts.push([pts[k][0] + Math.cos(a) * l, pts[k][1] + Math.sin(a) * l]); }
    if (!kept(x, y)) CRACKS.push(pts);
  }
  for (let i = 0; i < 12; i++) { const s = rnd(1000 + i) * PERIM, f = frame(s), [x, y] = local(s, rr(1100 + i, -700, 0)); if (!kept(x, y)) PATCHES.push({ x, y, w: rr(1200 + i, 260, 620), h: rr(1300 + i, 200, 420), r: f.r + rr(1400 + i, -.08, .08) }); }
  for (let i = 0; i < 16; i++) { const s = rnd(1500 + i) * PERIM, [x, y] = local(s, rr(1600 + i, -600, CURB - 120)); if (!kept(x, y)) STAINS.push({ x, y, rx: rr(1700 + i, 40, 130), ry: rr(1800 + i, 30, 90), a: rnd(1900 + i) * 3, pts: blobPts(x, y, 1, 1, 50 + i) }); }
  for (const [s, r] of (typeof MANHOLE_S !== 'undefined' ? MANHOLE_S : [])) { const [x, y] = local(s, r); if (!KEEP.some(k => Math.hypot(x - k[0], y - k[1]) < k[2] - 150)) MANHOLES.push({ x, y, s }); }
  for (const s of (typeof DRAIN_S !== 'undefined' ? DRAIN_S : [])) { const f = frame(s), [x, y] = local(s, CURB - 40); if (!kept(x, y)) DRAINS.push({ x, y, r: f.r }); }
}

// ---------- tegning af jorden (asfalt-detaljer, maling, kantsten, fortov) ----------
function drawGroundDetails(g, cam, t) {
  g.save(); camT(g, cam);
  // lappede felter (glattere, mørkere asfalt)
  for (const p of PATCHES) { g.save(); g.translate(p.x, p.y); g.rotate(p.r); g.globalAlpha = .45; g.fillStyle = '#0c0f14'; g.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); g.globalAlpha = .5; g.strokeStyle = '#06080b'; g.lineWidth = 6; g.strokeRect(-p.w / 2, -p.h / 2, p.w, p.h); g.restore(); }
  // oliepletter (regnbue-skær i vådt lys tegnes i spec)
  for (const st of STAINS) { g.save(); g.translate(st.x, st.y); g.rotate(st.a); g.scale(st.rx, st.ry); g.globalAlpha = .55; const gr = g.createRadialGradient(0, 0, 0, 0, 0, 1); gr.addColorStop(0, '#07090c'); gr.addColorStop(.7, 'rgba(7,9,12,.6)'); gr.addColorStop(1, 'rgba(7,9,12,0)'); g.fillStyle = gr; g.beginPath(); g.arc(0, 0, 1, 0, 7); g.fill(); g.restore(); }
  // revner
  g.lineCap = 'round'; g.lineJoin = 'round';
  for (const c of CRACKS) { g.strokeStyle = 'rgba(4,5,7,.85)'; g.lineWidth = 3.2; strokePts(g, c); g.strokeStyle = 'rgba(120,125,135,.18)'; g.lineWidth = 1; g.save(); g.translate(-1.5, -1.5); strokePts(g, c); g.restore(); }
  // kantsten + fortov + forhave (indre afrundet kvadrat)
  const ins = (d) => { const x0 = d, x1 = BW - d, y0 = -(BH - d), y1 = -d, rr_ = Math.max(10, RC - d); g.beginPath(); g.moveTo(x0 + rr_, y0); g.lineTo(x1 - rr_, y0); g.arcTo(x1, y0, x1, y0 + rr_, rr_); g.lineTo(x1, y1 - rr_); g.arcTo(x1, y1, x1 - rr_, y1, rr_); g.lineTo(x0 + rr_, y1); g.arcTo(x0, y1, x0, y1 - rr_, rr_); g.lineTo(x0, y0 + rr_); g.arcTo(x0, y0, x0 + rr_, y0, rr_); g.closePath(); };
  // rendesten (mørk, våd)
  g.fillStyle = '#0a0c10'; g.globalAlpha = .7; ins(CURB - 70); g.fill(); g.globalAlpha = 1;
  g.fillStyle = '#121419'; ins(CURB - 14); g.fill();
  // kantsten
  g.fillStyle = '#6e7178'; ins(CURB); g.fill();
  g.fillStyle = '#8a8d93'; ins(CURB + 10); g.fill();
  // fortov (beton-fliser)
  g.fillStyle = '#4b4e55'; ins(CURB + 44); g.fill();
  g.save(); ins(CURB + 44); g.clip();
  g.strokeStyle = 'rgba(20,22,26,.8)'; g.lineWidth = 4;
  for (let x = 0; x <= Math.max(BW, BH); x += 210) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, -BH); g.stroke(); g.beginPath(); g.moveTo(0, -x); g.lineTo(BW, -x); g.stroke(); }
  g.restore();
  // forhave/græs bag fortovet
  g.fillStyle = '#141a14'; ins(CURB + 420); g.fill();
  g.fillStyle = '#0d110d'; ins(CURB + 470); g.fill();
  // midterlinje (gul, dobbelt, slidt) langs ruten, 640 px ude i gaden
  g.strokeStyle = 'rgba(214,170,60,.5)'; g.lineWidth = 12; g.setLineDash([]);
  for (const d of [1350, 1380]) { g.beginPath(); g.moveTo(RC, -BH - d); g.lineTo(BW - RC, -BH - d); g.stroke(); g.beginPath(); g.moveTo(BW + d, -BH + RC); g.lineTo(BW + d, -RC); g.stroke(); g.beginPath(); g.moveTo(BW - RC, d); g.lineTo(RC, d); g.stroke(); g.beginPath(); g.moveTo(-d, -RC); g.lineTo(-d, -BH + RC); g.stroke(); }
  // kloakdæksler og riste
  for (const m of MANHOLES) manhole(g, m.x, m.y);
  for (const d of DRAINS) drain(g, d.x, d.y, d.r);
  g.restore();
}
function manhole(g, x, y) {
  g.save(); g.translate(x, y);
  g.fillStyle = '#0f1115'; g.beginPath(); g.arc(0, 0, 118, 0, 7); g.fill();
  g.fillStyle = '#2a2c31'; g.beginPath(); g.arc(0, 0, 104, 0, 7); g.fill();
  g.strokeStyle = '#17191d'; g.lineWidth = 5;
  for (let r = 24; r < 100; r += 20) { g.beginPath(); g.arc(0, 0, r, 0, 7); g.stroke(); }
  for (let a = 0; a < 12; a++) { g.beginPath(); g.moveTo(Math.cos(a / 12 * 6.283) * 24, Math.sin(a / 12 * 6.283) * 24); g.lineTo(Math.cos(a / 12 * 6.283) * 100, Math.sin(a / 12 * 6.283) * 100); g.stroke(); }
  g.fillStyle = '#3a3c42'; g.font = '700 26px TTS'; g.textAlign = 'center'; g.fillText('SEWER', 0, 9);
  g.restore();
}
function drain(g, x, y, r) {
  g.save(); g.translate(x, y); g.rotate(r);
  g.fillStyle = '#07080a'; g.fillRect(-70, -30, 140, 60);
  g.fillStyle = '#34363b'; for (let k = 0; k < 9; k++) g.fillRect(-66 + k * 15.5, -28, 6, 56);
  g.strokeStyle = '#4a4c52'; g.lineWidth = 6; g.strokeRect(-72, -32, 144, 64);
  g.restore();
}
// pytter: mørkt spejl med lampens refleks og regnringe
function drawPuddles(g, cam, t) {
  g.save(); camT(g, cam);
  for (const p of PUDDLES) {
    const [sx, sy] = w2s(cam, p.x, p.y); if (sx < -400 || sx > W + 400 || sy < -400 || sy > H + 400) continue;
    g.save(); g.beginPath(); g.moveTo(p.pts[0][0], p.pts[0][1]); for (const q of p.pts) g.lineTo(q[0], q[1]); g.closePath();
    g.fillStyle = 'rgba(5,7,12,.82)'; g.fill(); g.strokeStyle = 'rgba(3,4,6,.6)'; g.lineWidth = 14; g.stroke(); g.clip();
    // himmel-refleks (dyb navy) + regnringe
    const gr = g.createLinearGradient(p.x - 200, p.y - 200, p.x + 200, p.y + 200); gr.addColorStop(0, 'rgba(40,58,100,.35)'); gr.addColorStop(1, 'rgba(10,14,26,.1)'); g.fillStyle = gr; g.fillRect(p.x - 400, p.y - 400, 800, 800);
    for (let k = 0; k < 7; k++) {
      const per = TOTAL / 80, ph = pmod(t / per + rnd(p.seed * 9 + k), 1), slot = Math.floor(t / per + rnd(p.seed * 9 + k));
      const rx = p.x + (rnd(slot * 3.1 + k + p.seed) - .5) * 260, ry = p.y + (rnd(slot * 5.7 + k + p.seed) - .5) * 90;
      g.strokeStyle = `rgba(190,210,255,${.35 * (1 - ph)})`; g.lineWidth = 2.2; g.beginPath(); g.ellipse(rx, ry, 4 + ph * 34, 3 + ph * 26, 0, 0, 7); g.stroke();
    }
    g.restore();
  }
  g.restore();
}
// lys fra lamperne (multiply-laget) + vådt skær (spec-laget)
function lampLights(cam, t) {
  for (const L of LAMPS) {
    const [sx, sy] = w2s(cam, L.x, L.y); if (sx < -1400 || sx > W + 1400 || sy < -1400 || sy > H + 1400) continue;
    const fl = 1 + .025 * Math.sin(2 * Math.PI * 272 * t / TOTAL + L.s) * Math.sin(2 * Math.PI * 62 * t / TOTAL + L.s * .3);
    lampPool(cam, L.x, L.y, 1150, .95 * fl);
  }
}
function lampSpec(cam, t) {
  for (const L of LAMPS) {
    const [sx, sy] = w2s(cam, L.x, L.y); if (sx < -1200 || sx > W + 1200 || sy < -1200 || sy > H + 1200) continue;
    // spejling af lampehovedet i den våde asfalt: mellem lampen og kameraets nadir
    const [cx, cy] = s2w(cam, W / 2, H * .55), mx = lerp(L.x, cx, .35), my = lerp(L.y, cy, .35);
    wetSheen(cam, mx, my, 360 / Math.max(.6, cam.z) * .8, .16);
    wetSheen(cam, L.x, L.y, 520, .07);
  }
}
// stolper: lodrette linjer fra foden ud mod billedkanten (perspektiv – kameraet hænger lavere end lampehovederne)
function drawPoles(g, cam, t) {
  g.save(); scrT(g);
  for (const L of LAMPS) {
    const [bx, by] = w2s(cam, L.px, L.py); if (bx < -900 || bx > W + 900 || by < -900 || by > H + 900) continue;
    const dx = bx - W / 2, dy = by - H / 2, k1 = 1 / (1 - .42), k2 = 1 / (1 - .9);
    const x1 = W / 2 + dx * k1, y1 = H / 2 + dy * k1, x2 = W / 2 + dx * k2, y2 = H / 2 + dy * k2;
    const gr = g.createLinearGradient(bx, by, x2, y2); gr.addColorStop(0, '#202327'); gr.addColorStop(1, '#050607');
    g.strokeStyle = gr; g.lineCap = 'round';
    g.lineWidth = 26 * cam.z; g.beginPath(); g.moveTo(bx, by); g.lineTo(x2, y2); g.stroke();
    g.strokeStyle = 'rgba(160,180,220,.18)'; g.lineWidth = 4 * cam.z; g.beginPath(); g.moveTo(bx - 8 * cam.z, by); g.lineTo(x2 - 8 * cam.z * k2, y2); g.stroke();
    // fod-plade
    g.fillStyle = '#2a2d32'; g.beginPath(); g.arc(bx, by, 26 * cam.z, 0, 7); g.fill();
  }
  g.restore();
}
// regn: dråber falder mod kameraet-retningen ned mod jorden (stråler ud fra midten) + nedslag
function drawRain(g, cam, t, amt = 1) {
  g.save(); scrT(g); g.lineCap = 'round';
  const N = Math.round(90 * amt), per = TOTAL / 157;
  for (let i = 0; i < N; i++) {
    const ph = pmod(t / per + rnd(i * 1.7), 1), slot = Math.floor(t / per + rnd(i * 1.7));
    const ax = rnd(i * 3.3 + slot * .37) * W, ay = rnd(i * 5.1 + slot * .73) * H;
    const dx = ax - W / 2, dy = ay - H / 2, k0 = .35 + ph * .65, k1 = k0 + .1;
    const x0 = W / 2 + dx * k0, y0 = H / 2 + dy * k0, x1 = W / 2 + dx * k1, y1 = H / 2 + dy * k1;
    g.strokeStyle = `rgba(200,215,255,${.16 * (1 - ph * .5)})`; g.lineWidth = 1.6 + ph * 1.4;
    g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke();
  }
  // nedslag på jorden
  const per2 = TOTAL / 220;
  for (let i = 0; i < Math.round(40 * amt); i++) {
    const ph = pmod(t / per2 + rnd(i * 2.9), 1), slot = Math.floor(t / per2 + rnd(i * 2.9));
    const x = rnd(i * 7.7 + slot * .91) * W, y = rnd(i * 4.4 + slot * .53) * H;
    g.strokeStyle = `rgba(210,225,255,${.22 * (1 - ph)})`; g.lineWidth = 1.5;
    g.beginPath(); g.ellipse(x, y, 3 + ph * 14 * cam.z, 2 + ph * 10 * cam.z, 0, 0, 7); g.stroke();
  }
  g.restore();
}
