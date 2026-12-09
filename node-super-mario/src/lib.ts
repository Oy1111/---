import { random } from "remotion";
import { BEATS, LINES } from "./data/timing";

export const W = 1080;
export const H = 1920;
export const FPS = 30;
export const DUR = 55;

export const clamp = (x: number, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const smooth = (t: number) => {
  const x = clamp(t);
  return x * x * (3 - 2 * x);
};
export const easeOut = (t: number) => 1 - Math.pow(1 - clamp(t), 3);
export const easeIO = (t: number) => {
  const x = clamp(t);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};
export const rnd = (seed: string | number) => random(seed);
/** 0→1 fra tid a over d sekunder */
export const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
/** synlig i [a,b] med fade ind/ud */
export const win = (t: number, a: number, b: number, fi = 0.25, fo = 0.3) => clamp((t - a) / fi) * (1 - clamp((t - b) / fo));
/** spring-bump: 0 → overshoot → 1 */
export const pop = (t: number, a: number, d = 0.35) => {
  const x = clamp((t - a) / d);
  if (x <= 0) return 0;
  return 1 + Math.sin(x * Math.PI * 1.5) * (1 - x) * 0.35 - (1 - x) * (1 - x) * 0.0;
};

/** ordtid: linje l, ord nr i (video-tid) */
export const wt = (l: number, i: number) => LINES[l][i].t;
export const ls = (l: number) => LINES[l][0].t;
export const le = (l: number) => LINES[l][LINES[l].length - 1].t;

export const beatPulse = (t: number, decay = 9) => {
  let v = 0;
  for (const b of BEATS) {
    const d = t - b;
    if (d >= 0 && d < 0.4) v = Math.max(v, Math.exp(-d * decay));
  }
  return v;
};

/** stykvis lineær interpolation over [t, v]-nøgler med blød overgang */
export const keys = (t: number, k: [number, number][], ease = smooth) => {
  if (t <= k[0][0]) return k[0][1];
  for (let i = 1; i < k.length; i++) {
    if (t <= k[i][0]) {
      const [t0, v0] = k[i - 1];
      const [t1, v1] = k[i];
      return lerp(v0, v1, ease((t - t0) / (t1 - t0)));
    }
  }
  return k[k.length - 1][1];
};
export const linKeys = (t: number, k: [number, number][]) => keys(t, k, (x) => clamp(x));
