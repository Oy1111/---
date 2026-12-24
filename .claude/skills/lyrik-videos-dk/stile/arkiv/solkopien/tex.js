// ============ teksturer (periodiske fliser i verdenskoordinater) ============
// træ: 1024² (1 verdensenhed pr. texel), brædder langs y. papir: 512² (koldpresset korn + fibre). pensel: 512² striber langs x.
// vand: 256² blød glans. Alle fliser wrapper, så de går op i PERIOD (bordet gentager sig).
function vnP(x, y, p, q = p) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const h = (a, b) => hash2(pmod(a, p), pmod(b, q));
  const a = h(xi, yi), b = h(xi + 1, yi), c = h(xi, yi + 1), d = h(xi + 1, yi + 1);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
}
const WT = 1024, WOOD = new Uint8ClampedArray(WT * WT * 3);
const PT = 512, PAP = new Float32Array(PT * PT), BRU = new Float32Array(PT * PT);
const ST = 256, SHEEN = new Float32Array(ST * ST);
const PLANK = WT / 6;
function buildTiles() {
  // træ: valnød-brædder med åretegning, knaster og mørke fuger
  const base = hexRGB(P.wood), dark = hexRGB(P.woodD), light = hexRGB(P.woodL);
  for (let y = 0; y < WT; y++) for (let x = 0; x < WT; x++) {
    const pl = Math.floor(x / PLANK), px = x - pl * PLANK, k = (y * WT + x) * 3;
    const tone = rnd(pl * 7.1 + 3) * .5 + .25;
    const wob = vnP(x / 64, y / 128, WT / 64, WT / 128) * 22 + vnP(x / 16, y / 32, WT / 16, WT / 32) * 4;
    const ring = .5 + .5 * Math.sin((px + wob + rnd(pl) * 40) * .42 + vnP(x / 128, y / 256, WT / 128, WT / 256) * 8);
    const fine = vnP(x / 2, y / 32, WT / 2, WT / 32);
    let g = .55 + .25 * Math.pow(ring, 3) + .12 * fine + .18 * (tone - .5);
    const gap = Math.min(px, PLANK - px); if (gap < 2.2) g *= .25 + .75 * gap / 2.2;
    // knast
    const ky = rnd(pl * 3.3 + 9) * WT, kx = PLANK * (pl + .3 + .4 * rnd(pl * 5.1)), dk = Math.hypot(x - kx, (pmod(y - ky + WT / 2, WT) - WT / 2) * .55);
    if (dk < 26) g *= .62 + .38 * (dk / 26) + .12 * Math.sin(dk * .9);
    const m = clamp(g);
    for (let c = 0; c < 3; c++) WOOD[k + c] = m < .55 ? lerp(dark[c], base[c], m / .55) : lerp(base[c], light[c], (m - .55) / .45);
  }
  // papir: koldpresset korn (0,9–1,06) + enkelte fibre
  for (let y = 0; y < PT; y++) for (let x = 0; x < PT; x++) {
    const k = y * PT + x;
    const n = vnP(x / 4, y / 4, 128) * .5 + vnP(x / 2, y / 2, 256) * .3 + vnP(x / 16, y / 16, 32) * .2;
    PAP[k] = .92 + .14 * n;
    BRU[k] = .82 + .36 * (vnP(x / 128, y / 4, 4, 128) * .55 + vnP(x / 32, y / 2, 16, 256) * .3 + vnP(x / 8, y / 8, 64) * .15);
  }
  for (let f = 0; f < 260; f++) { // fibre
    let x = rnd(f * 3.1) * PT, y = rnd(f * 5.7) * PT, a = rnd(f * 2.2) * TAU; const L = 8 + rnd(f) * 22, s = rnd(f * 9.9) > .5 ? .05 : -.05;
    for (let i = 0; i < L; i++) { a += (rnd(f * 31 + i) - .5) * .4; x += Math.cos(a); y += Math.sin(a); PAP[pmod(Math.round(y), PT) * PT + pmod(Math.round(x), PT)] += s; }
  }
  for (let y = 0; y < ST; y++) for (let x = 0; x < ST; x++) {
    const r = vnP(x / 64, y / 64, 4) * .7 + vnP(x / 32, y / 32, 8) * .3;
    SHEEN[y * ST + x] = clamp((r - .35) * 2.2);
  }
}
