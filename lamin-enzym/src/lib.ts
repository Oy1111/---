import { random } from "remotion";
import { BEATS, HITS, WORDS } from "./data/timing";

export const W = 1080;
export const H = 1920;
export const FPS = 30;

export const clamp = (x: number, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
export const smooth = (k: number) => {
  const x = clamp(k);
  return x * x * (3 - 2 * x);
};
export const easeOut = (k: number) => 1 - Math.pow(1 - clamp(k), 3);
export const easeIn = (k: number) => Math.pow(clamp(k), 3);
export const easeInOut = (k: number) => {
  const x = clamp(k);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};
export const rnd = (seed: string | number) => random(seed);
/** 0→1 fra a til a+d (easeOut) */
export const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
/** blød puls der stiger til 1 ved a og falder over d */
export const pulse = (t: number, a: number, d = 0.4) => (t < a ? 0 : Math.exp(-(t - a) / d));
/** keyframes [tid, værdi] med smooth mellem */
export const kf = (t: number, keys: [number, number][], ease = easeInOut) => {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [t1, v1] = keys[i];
    const [t0, v0] = keys[i - 1];
    if (t <= t1) return lerp(v0, v1, ease((t - t0) / Math.max(1e-6, t1 - t0)));
  }
  return keys[keys.length - 1][1];
};

/** ordtid (video-tid) for ord nr. n (0-baseret) der matcher `w` i linje `line` */
export const at = (w: string, line: number, n = 0) => {
  const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9]/g, "");
  const hits = WORDS.filter((x) => x.l === line && norm(x.w) === norm(w));
  if (!hits.length) throw new Error(`ord ikke fundet: ${w} @${line}`);
  return hits[Math.min(n, hits.length - 1)].t;
};
export const lineStart = (line: number) => WORDS.find((x) => x.l === line)!.t;

export const beatPulse = (t: number, decay = 9) => {
  let v = 0;
  for (const b of BEATS) {
    const d = t - b;
    if (d >= 0 && d < 0.5) v = Math.max(v, Math.exp(-d * decay));
  }
  return v;
};
export const hitAmt = (t: number) => {
  let v = 0;
  for (const [h, s] of HITS) {
    const d = t - h;
    if (d >= -0.02 && d < 0.6) v = Math.max(v, s * Math.exp(-Math.max(0, d) * 7));
  }
  return v;
};

export const PAL = {
  fabric: "#0b0910",
  ink: "#120d22",
  indigo: "#1d1645",
  violet: "#5a2c8a",
  plum: "#8a3a9a",
  magenta: "#d8407f",
  pink: "#ff6fae",
  peach: "#ffad7a",
  cream: "#fff1e6",
  blue: "#63b4ff",
  ice: "#bfe6ff",
  red: "#ff2d4a",
  gold: "#ffd27a",
};
