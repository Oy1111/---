import { random } from "remotion";
import { BEATS, HITS } from "./data/timing";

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
export const backOut = (t: number) => {
  const x = clamp(t), c = 1.70158;
  return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2);
};
export const rnd = (seed: string | number) => random(seed);
/** 0..1 ramp fra a til a+d */
export const ramp = (t: number, a: number, d = 0.3) => clamp((t - a) / d);
/** puls 0..1..0 omkring a */
export const pulse = (t: number, a: number, up = 0.08, down = 0.5) => (t < a ? clamp(1 - (a - t) / up) : Math.exp(-(t - a) / down * 3)) * (t > a - up ? 1 : 0);

/** 0..1 puls der falder efter hvert beat (sekunder, video-tid) */
export const beatPulse = (t: number, decay = 9) => {
  let v = 0;
  for (const b of BEATS) {
    const d = t - b;
    if (d >= 0 && d < 0.4) v = Math.max(v, Math.exp(-d * decay));
  }
  return v;
};

/** kraftige hits (nøgleord) – 0..styrke, hurtigt henfald */
export const hitAmt = (t: number) => {
  let v = 0;
  for (const [h, s] of HITS) {
    const d = t - h;
    if (d >= -0.02 && d < 0.45) v = Math.max(v, s * Math.exp(-Math.max(0, d) * 8));
  }
  return v;
};

/** Måneskins-palet */
export const PAL = {
  sky0: "#02040a",
  sky1: "#071022",
  sky2: "#13284a",
  haze: "#2b4a72",
  moon: "#f4f6f0",
  silver: "#cfdcec",
  steel: "#8fa6c4",
  mist: "#5d7698",
  sea0: "#0a1a31",
  sea1: "#040a15",
  ink: "#03060d",
  glow: "#e8f7ff",
  red: "#ff3b47",
  warm: "#ffb766",
  white: "#f3f5f7",
};

export const hexMix = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16);
  const f = (v: number) => Math.max(0, Math.min(255, Math.round(k >= 0 ? v + (255 - v) * k : v * (1 + k))));
  return `rgb(${f((n >> 16) & 255)},${f((n >> 8) & 255)},${f(n & 255)})`;
};
