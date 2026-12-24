// ============ stof-teksturer: crackle i voksen (Voronoi-revner), vævning, korn ============
const CT = 512, WT = 64;
const CRK = new Uint8Array(CT * CT), WEAVE = new Int8Array(WT * WT), GRAIN = new Int8Array(256 * 256);
function buildTiles() {
  // crackle: to skalaer af periodiske Voronoi-celler; revne = hvor afstand til 2. nærmeste ≈ nærmeste
  const layers = [[70, 1.0, 2.2], [26, .55, 1.4]];
  const acc = new Float32Array(CT * CT);
  layers.forEach(([cell, amp, wdt], li) => {
    const n = Math.round(CT / cell), pts = [];
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) pts.push([(i + .15 + .7 * hash2(i + li * 91, j)) * cell, (j + .15 + .7 * hash2(j + li * 37, i + 7)) * cell]);
    for (let y = 0; y < CT; y++) for (let x = 0; x < CT; x++) {
      const ci = Math.floor(x / cell), cj = Math.floor(y / cell); let d1 = 1e9, d2 = 1e9;
      for (let dj = -1; dj <= 1; dj++) for (let di = -1; di <= 1; di++) {
        const ii = pmod(ci + di, n), jj = pmod(cj + dj, n), p = pts[jj * n + ii];
        const px = p[0] + (ci + di - ii) * cell, py = p[1] + (cj + dj - jj) * cell, d = Math.hypot(px - x, py - y);
        if (d < d1) { d2 = d1; d1 = d; } else if (d < d2) d2 = d;
      }
      const e = d2 - d1, brk = .5 + .5 * Math.sin(x * .07 + y * .05 + li * 3) * Math.sin(x * .031 - y * .043);
      const v = clamp(1 - e / wdt) * (brk > .25 ? 1 : brk * 4) * amp; acc[y * CT + x] = Math.max(acc[y * CT + x], v);
    }
  });
  for (let i = 0; i < CT * CT; i++) CRK[i] = Math.round(clamp(acc[i]) * 255);
  // lærredsvævning: over/under hver 4. px, lys midt på tråden
  for (let y = 0; y < WT; y++) for (let x = 0; x < WT; x++) {
    const top = ((x >> 2) + (y >> 2)) & 1, a = top ? (x & 3) : (y & 3);
    const v = Math.cos((a + .5) / 4 * Math.PI * 2 - Math.PI) * .5 + (top ? .25 : -.25) + (hash2(x, y) - .5) * .5;
    WEAVE[y * WT + x] = Math.round(clamp(v, -1, 1) * 100);
  }
  for (let i = 0; i < GRAIN.length; i++) GRAIN[i] = Math.round((rnd(i * 1.7) - .5) * 2 * 100);
}
