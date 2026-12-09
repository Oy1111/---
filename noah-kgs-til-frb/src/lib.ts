import { random } from "remotion";
import { BEATS } from "./data/timing";

export const W = 1080;
export const H = 1920;
export const FPS = 30;

export const clamp = (x: number, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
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
export const back = (t: number) => {
  const x = clamp(t);
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
};
export const rnd = (seed: string | number) => random(seed);
/** 0..1 i vinduet [a,b] */
export const win = (t: number, a: number, b: number) => clamp((t - a) / (b - a));
/** puls der falder efter tidspunkt h */
export const pulse = (t: number, h: number, decay = 8) => (t >= h ? Math.exp(-(t - h) * decay) : 0);

export const beatPulse = (t: number, decay = 9) => {
  let v = 0;
  for (const b of BEATS) {
    const d = t - b;
    if (d >= 0 && d < 0.5) v = Math.max(v, Math.exp(-d * decay));
  }
  return v;
};

export const PAL = {
  sky0: "#04060f",
  sky1: "#0b1430",
  sky2: "#1b2c57",
  snow: "#e8f1ff",
  ice: "#8fd8ff",
  amber: "#ffb347",
  sodium: "#ffcf86",
  pink: "#ff4f9a",
  violet: "#7b5cff",
  ink: "#05070d",
  white: "#f4f1ea",
  skin: "#6e4128",
  skinD: "#4a2816",
  skinL: "#8e5a3a",
  jacket: "#121318",
  jacketL: "#2a2c36",
};
