// ============ GLAS-PASS: flade farver -> blyindfattet, baglyst farveglas ============
// Verden gentager sig lodret med PERIOD. Voronoi-frø ligger i et gitter (CS) i "foldede" koordinater (y mod PERIOD),
// så glasstykkerne er de samme hver periode -> loopet holder. Sømmen (SEAM) ligger i stenbåndet over rosevinduet.
const PERIOD = 19968, CS = 96, NJ = PERIOD / CS, SEAM = -1010;
const NI0 = -26, NI = 52;
const LEAD = 4.2; // halv blybredde i verdensenheder
const SX = new Float32Array(NI * NJ), SY = new Float32Array(NI * NJ), SH = new Float32Array(NI * NJ * 6);
function buildSeeds() {
  for (let j = 0; j < NJ; j++) for (let i = 0; i < NI; i++) {
    const k = j * NI + i, gi = i + NI0;
    SX[k] = (gi + .1 + .8 * hash2(gi * 1.37 + 3, j * .71 + 9)) * CS;
    SY[k] = (j + .1 + .8 * hash2(gi * .93 + 17, j * 1.19 + 5)) * CS;
    for (let q = 0; q < 6; q++) SH[k * 6 + q] = hash2(gi * 3.1 + q * 17.3 + 1, j * 2.7 + q * 5.9 + 2);
  }
}
// ---------- tekstur-fliser (periodiske, 256 texels = 512 verdensenheder) ----------
const NT = 256, T1 = new Float32Array(NT * NT), T2 = new Float32Array(NT * NT), T3 = new Float32Array(NT * NT), T4 = new Float32Array(NT * NT);
function vnP(x, y, p) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const h = (a, b) => hash2(pmod(a, p), pmod(b, p));
  const a = h(xi, yi), b = h(xi + 1, yi), c = h(xi, yi + 1), d = h(xi + 1, yi + 1);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
}
function buildTiles() {
  for (let y = 0; y < NT; y++) for (let x = 0; x < NT; x++) {
    const k = y * NT + x;
    T1[k] = vnP(x / 32, y / 32, 8) * .5 + vnP(x / 16, y / 16, 16) * .3 + vnP(x / 8, y / 8, 32) * .2;          // marmorering
    T2[k] = vnP(x / 64, y / 4, 4 * 16) * .6 + vnP(x / 32, y / 2, 128) * .4;                                  // striber (katedralglas)
    T3[k] = hash2(x * 1.7 + 11, y * 2.3 + 7);                                                                // luftbobler
    const r = vnP(x / 16, y / 16, 16) * .6 + vnP(x / 6.4, y / 6.4, 40) * .4; T4[k] = 1 - Math.abs(r * 2 - 1);  // frost-krystaller
  }
}
// ---------- styrings-lærred: grundlys + måneskin bagved ----------
function ctrlBegin(cam, t) {
  const c = kctx; c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; c.filter = 'none';
  c.fillStyle = 'rgb(52,255,0)'; c.fillRect(0, 0, CW, CH);   // R: baglys ~0,43 · G: alt tændt · B: ingen frost
  // månen står langt væk bag vinduet -> skærm-fast, svag drift (periodisk)
  const mx = CW * (.68 + .04 * per(t, 1)), my = CH * (.36 + .03 * per(t, 2));
  const g = c.createRadialGradient(mx, my, 0, mx, my, CH * .62);
  g.addColorStop(0, 'rgba(70,0,0,1)'); g.addColorStop(.45, 'rgba(34,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,1)');
  c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(0, 0, CW, CH);
  // spot på medaljonen i fokus (skærmens nederste midte) – teksten øverst får mørkere glas bag sig
  const fx = CW * .5, fy = CH * .6, f = c.createRadialGradient(fx, fy, CH * .05, fx, fy, CH * .42);
  f.addColorStop(0, 'rgba(62,0,0,1)'); f.addColorStop(1, 'rgba(0,0,0,1)'); c.fillStyle = f; c.fillRect(0, 0, CW, CH);
  c.globalCompositeOperation = 'source-over';
}
// tegn i styrings-lærredet i verdenskoordinater: mode 'light' (+R), 'dark' (×R), 'unlit' (G->0), 'lit' (+G), 'frost' (+B)
function K(cam, fn, mode, a = 1) {
  const c = kctx; c.save(); camT(c, cam, 4);
  c.globalAlpha = 1;
  if (mode === 'light') { c.globalCompositeOperation = 'lighter'; c.fillStyle = c.strokeStyle = `rgb(${Math.round(255 * a)},0,0)`; }
  else if (mode === 'frost') { c.globalCompositeOperation = 'lighter'; c.fillStyle = c.strokeStyle = `rgb(0,0,${Math.round(255 * a)})`; }
  else if (mode === 'lit') { c.globalCompositeOperation = 'lighter'; c.fillStyle = c.strokeStyle = `rgb(0,${Math.round(255 * a)},0)`; }
  else if (mode === 'unlit') { c.globalCompositeOperation = 'multiply'; c.fillStyle = c.strokeStyle = `rgb(255,${Math.round(255 * (1 - a))},255)`; }
  else if (mode === 'dark') { c.globalCompositeOperation = 'multiply'; c.fillStyle = c.strokeStyle = `rgb(${Math.round(255 * (1 - a))},255,255)`; }
  fn(c); c.restore();
}
function modeCol(mode, a) {
  const v = Math.round(255 * clamp(a));
  return mode === 'light' ? `rgb(${v},0,0)` : mode === 'frost' ? `rgb(0,0,${v})` : mode === 'lit' ? `rgb(0,${v},0)` : mode === 'unlit' ? `rgb(255,${255 - v},255)` : `rgb(${255 - v},255,255)`;
}
// ---------- selve passet ----------
const NB = new Float64Array(18), NK = new Int32Array(9);
// tekst-pixels gemmes også for sig (skarpe oven på bevægelses-uskarphed)
const tC = mk(RW, RH), tctx = tC.getContext('2d'), tImg = tctx.createImageData(RW, RH);
function glassPass(cam) {
  const D = dctx.getImageData(0, 0, RW, RH).data, F = fctx.getImageData(0, 0, RW, RH).data, Kd = kctx.getImageData(0, 0, CW, CH).data, O = oImg.data, TX = tImg.data;
  TX.fill(0); let anyText = false;
  const z = cam.z * SCALE, co = Math.cos(cam.r || 0), si = Math.sin(cam.r || 0), cx = cam.x, cy = cam.y;
  const dwx = co / z, dwy = si / z, r = Math.max(1, Math.round(LEAD * z)), r2 = Math.max(1, Math.round(LEAD * z * .5));
  const lw = Math.max(LEAD, .75 / z);
  const ICE = [150, 196, 240];
  for (let py = 0; py < RH; py++) {
    const DY = py + .5 - RH / 2, DX0 = .5 - RW / 2;
    let wx = cx + (co * DX0 - si * DY) / z, wy = cy + (si * DX0 + co * DY) / z;
    const krow = (py >> 2) * CW;
    for (let px = 0; px < RW; px++, wx += dwx, wy += dwy) {
      const i = (py * RW + px) << 2;
      let wyP = wy - SEAM; wyP -= Math.floor(wyP / PERIOD) * PERIOD;
      if (D[i + 3] < 128) { // ---- sten ----
        const row = Math.floor(wyP / 64), fy = wyP - row * 64, off = (row & 1) * 64, col = Math.floor((wx + off) / 128), fx = wx + off - col * 128;
        const ti = ((wyP * .5) & 255) * NT + ((wx * .5) & 255);
        if (fy < 2.5 || fx < 2.5) { O[i] = 11; O[i + 1] = 9; O[i + 2] = 15; }
        else {
          const bh = hash2(col * 1.3 + 5, row * 2.1 + 3), m = (.72 + .3 * bh) * (.78 + .44 * T1[ti]);
          O[i] = 31 * m; O[i + 1] = 27 * m; O[i + 2] = 40 * m;
        }
        O[i + 3] = 255; continue;
      }
      const r0 = D[i], g0 = D[i + 1], b0 = D[i + 2];
      const nocut = F[i] > 127, text = F[i + 1] > 127;
      // ---- bly langs formkanter (og vinduets kant mod stenen) ----
      let lead = 0;
      for (let q = 0; q < 4 && !lead && !text; q++) {
        const qx = q === 0 ? px + r : q === 1 ? px - r : px, qy = q === 2 ? py + r : q === 3 ? py - r : py;
        if (qx < 0 || qx >= RW || qy < 0 || qy >= RH) continue;
        const j = (qy * RW + qx) << 2;
        if (D[j + 3] < 128) lead = 1;
        else if (Math.abs(D[j] - r0) + Math.abs(D[j + 1] - g0) + Math.abs(D[j + 2] - b0) > 54) {
          // kerne vs. kant af blyet: tjek også halv afstand
          const qx2 = q === 0 ? px + r2 : q === 1 ? px - r2 : px, qy2 = q === 2 ? py + r2 : q === 3 ? py - r2 : py, j2 = (qy2 * RW + qx2) << 2;
          lead = (Math.abs(D[j2] - r0) + Math.abs(D[j2 + 1] - g0) + Math.abs(D[j2 + 2] - b0) > 54) ? 2 : 1;
        }
      }
      // ---- Voronoi-snit ----
      let h1, h2, h3, h4, h5, h6, u, v, edgeK = 1;
      if (!nocut && !text) {
        const gx = Math.floor(wx / CS), gy = Math.floor(wyP / CS);
        let best = 1e18, bi = -1, n = 0;
        for (let dj = -1; dj <= 1; dj++) {
          let jj = gy + dj, off = 0; if (jj < 0) { jj += NJ; off = -PERIOD; } else if (jj >= NJ) { jj -= NJ; off = PERIOD; }
          for (let di = -1; di <= 1; di++) {
            const ii = gx + di - NI0; if (ii < 0 || ii >= NI) continue;
            const k = jj * NI + ii, X = SX[k], Y = SY[k] + off, ddx = X - wx, ddy = Y - wyP, d2 = ddx * ddx + ddy * ddy;
            NB[n * 2] = X; NB[n * 2 + 1] = Y; NK[n] = k;
            if (d2 < best) { best = d2; bi = n; }
            n++;
          }
        }
        const ax = NB[bi * 2], ay = NB[bi * 2 + 1], ak = NK[bi]; let bd = 1e9;
        for (let q = 0; q < n; q++) {
          if (q === bi) continue;
          const bx = NB[q * 2], by = NB[q * 2 + 1], ex = bx - ax, ey = by - ay;
          const d = (((bx + ax) * .5 - wx) * ex + ((by + ay) * .5 - wyP) * ey) / Math.sqrt(ex * ex + ey * ey);
          if (d < bd) bd = d;
        }
        if (bd < lw) lead = lead || (bd < lw * .5 ? 2 : 1);
        edgeK = .8 + .2 * Math.min(1, bd / (lw * 4));
        const s = ak * 6; h1 = SH[s]; h2 = SH[s + 1]; h3 = SH[s + 2]; h4 = SH[s + 3]; h5 = SH[s + 4]; h6 = SH[s + 5];
        const ang = h6 * 3.1416, ca = Math.cos(ang), sa = Math.sin(ang), rx = wx - ax, ry = wyP - ay;
        u = rx * ca + ry * sa + h4 * 400; v = -rx * sa + ry * ca + h5 * 400;
      } else {
        const hc = ((r0 * 7 + g0 * 13 + b0 * 29) % 97) / 97;
        h1 = hc; h2 = (hc * 7.3) % 1; h3 = (hc * 3.7) % 1; h4 = (hc * 5.1) % 1; h5 = (hc * 2.3) % 1;
        if (text) { u = px / SCALE; v = py / SCALE; } else { u = wx; v = wyP; }
      }
      if (lead) { // bly: næsten sort med et svagt glimt i kernen
        const hl = lead === 2 ? 9 : 0;
        O[i] = 13 + hl; O[i + 1] = 11 + hl; O[i + 2] = 16 + hl; O[i + 3] = 255; continue;
      }
      // ---- lys ----
      const ki = (krow + (px >> 2)) << 2;
      let L, G, Fr;
      if (text) { L = F[i + 2] / 255 * 2; G = 1; Fr = 0; } else { L = Kd[ki] / 255 * 2.1; G = Kd[ki + 1] / 255; Fr = Kd[ki + 2] / 255; }
      const lit = clamp((G - h1 * .88) / .12);
      const ti = ((v * .5) & 255) * NT + ((u * .5) & 255), ti2 = ((v * .21 + 37) & 255) * NT + ((u * .21 + 91) & 255);
      const tex = (.8 + .26 * T2[ti] + .22 * (T1[ti2] - .5)) * edgeK;
      const var0 = .86 + .3 * h3;
      let R = r0 * var0 * (1 + .1 * (h4 - .5)), Gc = g0 * var0 * (1 + .1 * (h5 - .5)), B = b0 * var0 * (1 + .1 * (h2 - .5));
      if (Fr > 0) {
        const fk = clamp((Fr - h2 * .8) / .2);
        if (fk > 0) { const cr = T4[ti] * fk * .5, mk2 = .72 * fk; R = lerp(R, ICE[0], mk2) + cr * 60; Gc = lerp(Gc, ICE[1], mk2) + cr * 60; B = lerp(B, ICE[2], mk2) + cr * 60; }
      }
      const br = L * (lit + (1 - lit) * .055) * tex;
      R *= br; Gc *= br; B *= br;
      if (T3[ti] > .993) { const bb = 70 * L * lit; R += bb; Gc += bb; B += bb; }
      // overeksponering bliver hvid (som rigtigt lys gennem glas)
      const mx = Math.max(R, Gc, B); if (mx > 255) { const sp = (mx - 255) * .45; R += sp; Gc += sp; B += sp; }
      O[i] = R > 255 ? 255 : R; O[i + 1] = Gc > 255 ? 255 : Gc; O[i + 2] = B > 255 ? 255 : B; O[i + 3] = 255;
      if (text) { TX[i] = O[i]; TX[i + 1] = O[i + 1]; TX[i + 2] = O[i + 2]; TX[i + 3] = 255; anyText = true; }
    }
  }
  octx.putImageData(oImg, 0, 0);
  tctx.clearRect(0, 0, RW, RH); if (anyText) tctx.putImageData(tImg, 0, 0);
  return anyText;
}
// ---------- bloom + farvet spild på stenen ----------
const BW1 = Math.ceil(RW / 8), BH1 = Math.ceil(RH / 8), bC1 = mk(BW1, BH1), bx1 = bC1.getContext('2d');
const BW2 = Math.ceil(RW / 24), BH2 = Math.ceil(RH / 24), bC2 = mk(BW2, BH2), bx2 = bC2.getContext('2d');
function bloom(dst, a1 = .42, a2 = .5) {
  bx1.setTransform(1, 0, 0, 1, 0, 0); bx1.clearRect(0, 0, BW1, BH1); bx1.filter = 'brightness(.85) contrast(1.7) blur(1.5px)'; bx1.drawImage(oC, 0, 0, BW1, BH1); bx1.filter = 'none';
  bx2.setTransform(1, 0, 0, 1, 0, 0); bx2.clearRect(0, 0, BW2, BH2); bx2.filter = 'blur(2.5px) saturate(1.4)'; bx2.drawImage(oC, 0, 0, BW2, BH2); bx2.filter = 'none';
  dst.save(); dst.setTransform(1, 0, 0, 1, 0, 0);
  dst.globalCompositeOperation = 'lighter'; dst.globalAlpha = a1; dst.drawImage(bC1, 0, 0, RW, RH);
  dst.globalCompositeOperation = 'screen'; dst.globalAlpha = a2; dst.drawImage(bC2, 0, 0, RW, RH);
  dst.restore();
}

// bevægelses-uskarphed langs kameraets skærm-hastighed (dx, dy i render-px over lukkertiden)
const smC = mk(RW, RH), smx = smC.getContext('2d');
function smear(dx, dy) {
  const n = Math.min(12, Math.ceil(Math.hypot(dx, dy) / 4)); if (n < 2) return;
  smx.setTransform(1, 0, 0, 1, 0, 0); smx.globalCompositeOperation = 'copy'; smx.globalAlpha = 1; smx.drawImage(oC, 0, 0);
  octx.save(); octx.setTransform(1, 0, 0, 1, 0, 0); octx.globalCompositeOperation = 'source-over';
  for (let k = 0; k < n; k++) { const u = k / (n - 1) - .5; octx.globalAlpha = 1 / (k + 1); octx.drawImage(smC, u * dx, u * dy); }
  octx.restore();
}
