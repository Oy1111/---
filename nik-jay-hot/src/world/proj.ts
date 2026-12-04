/**
 * Simpel 3D: kameraet kører FORAN bilen og kigger baglæns på den (tracking-shot).
 * Verden i meter: x = sideværts (+ = skærm-højre), y = op, z = langs vejen (bilen kører mod +z, mod kameraet).
 */
export type Cam = { x: number; y: number; z: number; f: number; hy: number; yaw?: number };
export type Pt = { X: number; Y: number; d: number; s: number };

export const NEAR = 0.25;

export const proj = (c: Cam, x: number, y: number, z: number): Pt => {
  const a = c.yaw ?? 0;
  const rx = x - c.x, dz = c.z - z;
  const ca = Math.cos(a), sa = Math.sin(a);
  const x2 = rx * ca - dz * sa;
  const d = Math.max(NEAR, rx * sa + dz * ca);
  return { X: 540 + (c.f * x2) / d, Y: c.hy - (c.f * (y - c.y)) / d, d, s: c.f / d };
};

export const poly = (c: Cam, pts: [number, number, number][]) =>
  pts
    .map((p, i) => {
      const q = proj(c, p[0], p[1], p[2]);
      return `${i ? "L" : "M"}${q.X.toFixed(1)},${q.Y.toFixed(1)}`;
    })
    .join(" ") + "Z";

/** klip en firkant i et lodret plan (x fast) mod near-planet, så facader tæt på kameraet ikke flipper */
export const clipZ = (c: Cam, z0: number, z1: number): [number, number] | null => {
  const zmax = c.z - NEAR * 1.2;
  const a = Math.min(z0, z1), b = Math.min(Math.max(z0, z1), zmax);
  if (b <= a) return null;
  return [a, b];
};

/** farve-hjælpere */
export const hex = (h: string): [number, number, number] => {
  const n = parseInt(h.slice(1), 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
};
export const mix = (a: string, b: string, k: number) => {
  const A = hex(a), B = hex(b);
  const kk = Math.max(0, Math.min(1, k));
  const r = A.map((v, i) => Math.round(v + (B[i] - v) * kk));
  return `#${r.map((v) => v.toString(16).padStart(2, "0")).join("")}`;
};
export const shade = (a: string, k: number) => (k >= 0 ? mix(a, "#ffffff", k) : mix(a, "#000000", -k));

/** forsvindingspunktets skærm-x (vejens retning) */
export const vpX = (c: Cam) => 540 - c.f * Math.tan(c.yaw ?? 0);
