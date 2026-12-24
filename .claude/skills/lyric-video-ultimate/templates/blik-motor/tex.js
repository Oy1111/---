// ============ teksturer (periodiske fliser) ============
// STL: børstet stål (striber langs x) · SCR: ridser (korte tynde streger) · WAV: blød bule i blikket (to kanaler: nx, ny)
function vnP(x, y, p, q = p) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const h = (a, b) => hash2(pmod(a, p), pmod(b, q));
  const a = h(xi, yi), b = h(xi + 1, yi), c = h(xi, yi + 1), d = h(xi + 1, yi + 1);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
}
const TT = 512, STL = new Float32Array(TT * TT), SCR = new Float32Array(TT * TT), WVX = new Float32Array(TT * TT), WVY = new Float32Array(TT * TT), MOT = new Float32Array(TT * TT);
function buildTiles() {
  for (let y = 0; y < TT; y++) for (let x = 0; x < TT; x++) {
    const k = y * TT + x;
    STL[k] = .55 * vnP(x / 64, y / 1, 8, 512) + .3 * vnP(x / 16, y / .5, 32, 1024 > 512 ? 512 : 512) + .15 * vnP(x / 4, y / 4, 128);
    const a = vnP(x / 128, y / 128, 4), b = vnP(x / 128 + 7.3, y / 128 + 2.1, 4);
    WVX[k] = (a - .5) * 2; WVY[k] = (b - .5) * 2;
    MOT[k] = .5 * vnP(x / 32, y / 32, 16) + .3 * vnP(x / 8, y / 8, 64) + .2 * vnP(x / 2, y / 2, 256);
  }
  // ridser: korte, næsten lige streger i tilfældige retninger
  for (let s = 0; s < 900; s++) {
    let x = rnd(s * 1.7) * TT, y = rnd(s * 3.9) * TT; const a = rnd(s * 2.3) * Math.PI, L = 6 + rnd(s * 5.1) * 40, st = rnd(s * 7.7) * .7 + .3;
    for (let i = 0; i < L; i++) { const xi = pmod(Math.round(x + Math.cos(a) * i), TT), yi = pmod(Math.round(y + Math.sin(a) * i), TT); SCR[yi * TT + xi] = Math.max(SCR[yi * TT + xi], st * (1 - Math.abs(i / L - .5) * 1.4)); }
  }
}
