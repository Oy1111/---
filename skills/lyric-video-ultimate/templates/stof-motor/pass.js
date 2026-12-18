// ============ stof-pass: højdefelt (vind + buler + kastekant) -> forskudte farvelag, crackle, vævning, glans ============
const GS = 8, GW = Math.ceil(W / GS) + 2, GH = Math.ceil(H / GS) + 2;
const HG = new Float32Array(GW * GH), GXa = new Float32Array(GW * GH), GYa = new Float32Array(GW * GH), DG = new Float32Array(GW * GH);
// vind: bølger i stofkoordinater, periodiske i TOTAL (loop)
// overvejende lodrette folder (stof der hænger og blafrer), lidt diagonal variation
const WAVES = [[.0105, .0018, 9, 3, 0], [.0068, -.0024, 6.5, 4, 1.7], [.0029, .0074, 4, 5, 4.1], [.0185, .0042, 2.2, -7, 2.3]];
let BUMPS = [];
function clothUV(cam, X, Y) { const dx = X - W / 2, dy = Y - H / 2, c = Math.cos(cam.a), n = Math.sin(cam.a); return [cam.u + (c * dx + n * dy) / cam.s, cam.v + (-n * dx + c * dy) / cam.s]; }
function buildField(t, camA, camB, toss) {
  for (let j = 0; j < GH; j++) for (let i = 0; i < GW; i++) {
    const X = i * GS, Y = j * GS, k = j * GW + i;
    let d = 1e6;
    if (toss) { const ox = X - W / 2, oy = Y - H / 2, tg = -ox * toss.ny + oy * toss.nx; d = ox * toss.nx + oy * toss.ny - toss.pos + toss.wob * Math.sin(tg / 150 + t * 7) + toss.wob * .5 * Math.sin(tg / 63 - t * 11); }
    DG[k] = d;
    const cam = d < 0 ? camB : camA, [u, v] = clothUV(cam, X, Y), ph = cam.ph || 0;
    let h = 0; for (const [ku, kv, a, n, p] of WAVES) h += a * cam.s * Math.sin(ku * u + kv * v + TAU * n * t / TOTAL + p + ph);
    for (const b of BUMPS) { const dx = X - b.x, dy = Y - b.y; h += b.a * Math.exp(-(dx * dx + dy * dy) / (b.r * b.r)); }
    if (toss && d < 0 && d > -160) { const q = (d + 34) / 30; h += 30 * Math.exp(-q * q); }
    HG[k] = h;
  }
  for (let j = 0; j < GH; j++) for (let i = 0; i < GW; i++) { const k = j * GW + i, l = i > 0 ? k - 1 : k, r = i < GW - 1 ? k + 1 : k, u = j > 0 ? k - GW : k, dn = j < GH - 1 ? k + GW : k;
    GXa[k] = (HG[r] - HG[l]) / (GS * ((i > 0) + (i < GW - 1))); GYa[k] = (HG[dn] - HG[u]) / (GS * ((j > 0) + (j < GH - 1))); }
}
const LX = -.45, LY = -.6, LZ = .66, HVn = Math.hypot(LX, LY, LZ + 1), HVX = LX / HVn, HVY = LY / HVn, HVZ = (LZ + 1) / HVn;
const CRK_RGB = hexRGB(P.indigoD), SHEEN = [255, 246, 226];
function clothPass(t, camA, camB, toss) {
  const dA = DYE[0].x.getImageData(0, 0, RW, RH).data, kA = KEY[0].x.getImageData(0, 0, RW, RH).data;
  const dB = camB ? DYE[1].x.getImageData(0, 0, RW, RH).data : dA, kB = camB ? KEY[1].x.getImageData(0, 0, RW, RH).data : kA;
  const out = oImg.data, inv = 1 / SCALE, DISP = 36 * SCALE, MRX = Math.round(3 * SCALE), MRY = Math.round(2 * SCALE), S = 3.2;
  const cams = [camA, camB || camA].map(c => ({ c: Math.cos(c.a), n: Math.sin(c.a), s: c.s, u: c.u, v: c.v }));
  for (let py = 0; py < RH; py++) {
    const Y = py * inv, gy = Y / GS, j0 = Math.min(GH - 2, gy | 0), fy = gy - j0;
    for (let px = 0; px < RW; px++) {
      const X = px * inv, gx = X / GS, i0 = Math.min(GW - 2, gx | 0), fx = gx - i0, k00 = j0 * GW + i0, k10 = k00 + 1, k01 = k00 + GW, k11 = k01 + 1;
      const w00 = (1 - fx) * (1 - fy), w10 = fx * (1 - fy), w01 = (1 - fx) * fy, w11 = fx * fy;
      const gxv = GXa[k00] * w00 + GXa[k10] * w10 + GXa[k01] * w01 + GXa[k11] * w11, gyv = GYa[k00] * w00 + GYa[k10] * w10 + GYa[k01] * w01 + GYa[k11] * w11;
      const d = toss ? DG[k00] * w00 + DG[k10] * w10 + DG[k01] * w01 + DG[k11] * w11 : 1e6, side = d < 0 ? 1 : 0;
      const dd = side ? dB : dA, kk = side ? kB : kA;
      let sx = (px + gxv * DISP) | 0, sy = (py + gyv * DISP) | 0; if (sx < 0) sx = 0; else if (sx >= RW) sx = RW - 1; if (sy < 0) sy = 0; else if (sy >= RH) sy = RH - 1;
      let fxp = sx + MRX, fyp = sy + MRY; if (fxp >= RW) fxp = RW - 1; if (fyp >= RH) fyp = RH - 1;
      const fi = (fyp * RW + fxp) * 4, ki = (sy * RW + sx) * 4;
      let r = dd[fi], g = dd[fi + 1], b = dd[fi + 2]; const fa = dd[fi + 3];
      if (fa < 250) { const q = fa / 255; r = r * q + 244 * (1 - q); g = g * q + 234 * (1 - q); b = b * q + 210 * (1 - q); }
      const ka = kk[ki + 3] / 255; if (ka > 0) { r += (kk[ki] - r) * ka; g += (kk[ki + 1] - g) * ka; b += (kk[ki + 2] - b) * ka; }
      // stofkoordinater for teksturer
      const cm = cams[side], ox = X - W / 2, oy = Y - H / 2, u = cm.u + (cm.c * ox + cm.n * oy) / cm.s, v = cm.v + (-cm.n * ox + cm.c * oy) / cm.s;
      const ui = u | 0, vi = v | 0;
      const cr = CRK[((vi & (CT - 1)) * CT) + (ui & (CT - 1))] / 255;
      const lum = (r * .3 + g * .59 + b * .11) / 255;
      if (cr > 0) { const kq = cr * (.1 + .4 * clamp((lum - .42) / .25)); r += (CRK_RGB[0] - r) * kq; g += (CRK_RGB[1] - g) * kq; b += (CRK_RGB[2] - b) * kq; }
      const wv = 1 + WEAVE[((vi & (WT - 1)) * WT) + (ui & (WT - 1))] * .0008 + GRAIN[((py & 255) << 8) | (px & 255)] * .0004;
      // folder: lys + voksglans
      const nx = -gxv * S, ny = -gyv * S, nl = 1 / Math.sqrt(nx * nx + ny * ny + 1);
      const ndl = (nx * LX + ny * LY + LZ) * nl, ndh = (nx * HVX + ny * HVY + HVZ) * nl;
      let sh = (.76 + .38 * (ndl > 0 ? ndl : 0)) * wv;
      if (toss) { if (d >= 0 && d < 200) sh *= 1 - .55 * Math.exp(-d / 48); else if (d < 0 && d > -7) sh *= .55; }
      const sp = ndh > .9 ? Math.pow(ndh, 26) * .3 : 0;
      out[(py * RW + px) * 4] = r * sh + (SHEEN[0] - r * sh) * sp; out[(py * RW + px) * 4 + 1] = g * sh + (SHEEN[1] - g * sh) * sp; out[(py * RW + px) * 4 + 2] = b * sh + (SHEEN[2] - b * sh) * sp; out[(py * RW + px) * 4 + 3] = 255;
    }
  }
}
