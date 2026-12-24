import { random } from "remotion";

export const W = 1080;
export const H = 1920;
export const FPS = 30;
export const TOTAL = 55;

export type P2 = [number, number];

export const clamp = (x: number, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const inv = (a: number, b: number, x: number) => clamp((x - a) / (b - a));
export const smooth = (t: number) => {
  const x = clamp(t);
  return x * x * (3 - 2 * x);
};
export const easeOut = (t: number) => 1 - Math.pow(1 - clamp(t), 3);
export const easeIn = (t: number) => Math.pow(clamp(t), 3);
export const easeInOut = (t: number) => {
  const x = clamp(t);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};
export const backOut = (t: number) => {
  const x = clamp(t);
  const c1 = 1.70158;
  const c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
};
/** deterministisk tilfældigt tal 0..1 */
export const rnd = (seed: string | number) => random(seed);
/** lille pseudo-tilfældig generator til mange tal i træk */
export const rng = (seed: number) => {
  let s = Math.floor(seed * 9301 + 49297) % 233280;
  return () => {
    s = (s * 9301 + 49297) % 233280;
    return s / 233280;
  };
};

/** pulser 0..1 der falder efter en tid (fx et ord) */
export const pulse = (t: number, at: number, decay = 6) => (t < at ? 0 : Math.exp(-(t - at) * decay));
/** blød "tænd" omkring et tidspunkt */
export const on = (t: number, at: number, dur = 0.18) => easeOut((t - at) / dur);

/** Paletten: lang lukketid om natten */
export const C = {
  ink: "#04060c",
  night0: "#03050b",
  night1: "#0a1428",
  night2: "#14284a",
  dusk: "#2c3f6b",
  cream: "#f3ecdf",
  amber: "#ffb347",
  sodium: "#ffcf86",
  gold: "#ffd772",
  red: "#ff2e43",
  redDeep: "#b3122a",
  white: "#fff8ee",
  head: "#dff3ff",
  cyan: "#7fd8ff",
  ghost: "#a9c3e6",
  steel: "#2a2f3a",
};

/** pathstreng fra punkter */
export const poly = (pts: P2[], close = false) =>
  pts.length ? "M" + pts.map((p) => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join("L") + (close ? "Z" : "") : "";

/** glat kurve (Catmull-Rom → bezier) gennem punkter */
export const curve = (pts: P2[]) => {
  if (pts.length < 3) return poly(pts);
  let d = `M${pts[0][0].toFixed(1)},${pts[0][1].toFixed(1)}`;
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[i - 1] || pts[i];
    const p1 = pts[i];
    const p2 = pts[i + 1];
    const p3 = pts[i + 2] || p2;
    const c1: P2 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2: P2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += `C${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`;
  }
  return d;
};

/** Simpel 3D-projektion (kamera ser ned ad +Z). Y op. */
export type Cam3 = { x: number; y: number; z: number; f: number; cx: number; cy: number; roll?: number; yaw?: number; pitch?: number };
export const proj = (c: Cam3) => (X: number, Y: number, Z: number): [number, number, number] => {
  let x = X - c.x;
  let y = Y - c.y;
  let z = Z - c.z;
  if (c.yaw) {
    const cs = Math.cos(c.yaw), sn = Math.sin(c.yaw);
    const nx = x * cs - z * sn;
    z = x * sn + z * cs;
    x = nx;
  }
  if (c.pitch) {
    const cs = Math.cos(c.pitch), sn = Math.sin(c.pitch);
    const ny = y * cs - z * sn;
    z = y * sn + z * cs;
    y = ny;
  }
  const zz = Math.max(z, 0.05);
  let sx = (c.f * x) / zz;
  let sy = (-c.f * y) / zz;
  if (c.roll) {
    const cs = Math.cos(c.roll), sn = Math.sin(c.roll);
    const nx = sx * cs - sy * sn;
    sy = sx * sn + sy * cs;
    sx = nx;
  }
  return [c.cx + sx, c.cy + sy, zz];
};

/** Bånd (polygon) langs en parametrisk kurve fn(u) med bredde w(u) – bruges til lysstriber i perspektiv. */
export const ribbon = (fn: (u: number) => P2, u0: number, u1: number, w: (u: number) => number, n = 28) => {
  if (u1 - u0 < 1e-4) return "";
  const L: P2[] = [];
  const R: P2[] = [];
  for (let i = 0; i <= n; i++) {
    const u = u0 + ((u1 - u0) * i) / n;
    const p = fn(u);
    const e = (u1 - u0) / n / 2 || 1e-3;
    const a = fn(Math.max(0, u - e));
    const b = fn(Math.min(1, u + e));
    let dx = b[0] - a[0];
    let dy = b[1] - a[1];
    const l = Math.hypot(dx, dy) || 1;
    dx /= l;
    dy /= l;
    const hw = w(u) / 2;
    L.push([p[0] - dy * hw, p[1] + dx * hw]);
    R.push([p[0] + dy * hw, p[1] - dx * hw]);
  }
  return poly([...L, ...R.reverse()], true);
};

/** farve-mix #rrggbb */
export const mix = (a: string, b: string, t: number) => {
  const pa = parseInt(a.slice(1), 16);
  const pb = parseInt(b.slice(1), 16);
  const r = Math.round(lerp((pa >> 16) & 255, (pb >> 16) & 255, t));
  const g = Math.round(lerp((pa >> 8) & 255, (pb >> 8) & 255, t));
  const bl = Math.round(lerp(pa & 255, pb & 255, t));
  return `#${((1 << 24) | (r << 16) | (g << 8) | bl).toString(16).slice(1)}`;
};
