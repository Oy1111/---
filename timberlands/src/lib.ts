import { random } from "remotion";

export const W = 1080;
export const H = 1920;
export const FPS = 30;

export const clamp = (x: number, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
/** lineær 0..1 mellem a og b */
export const lin = (x: number, a: number, b: number) => clamp((x - a) / (b - a));
export const smooth = (t: number) => {
  const x = clamp(t);
  return x * x * (3 - 2 * x);
};
export const easeOut = (t: number) => 1 - Math.pow(1 - clamp(t), 3);
export const easeIn = (t: number) => Math.pow(clamp(t), 3);
export const backOut = (t: number, s = 1.7) => {
  const x = clamp(t) - 1;
  return 1 + (s + 1) * x * x * x + s * x * x;
};
export const rnd = (seed: string | number) => random(seed);
/** deterministisk talgenerator */
export const rng = (seed: number) => {
  let s = seed * 9301 + 49297;
  return () => {
    s = (s * 9301 + 49297) % 233280;
    return s / 233280;
  };
};
/** henfald efter et tidspunkt: 0 før, 1 ved t0, falder med rate */
export const pulseAt = (t: number, t0: number, rate = 8) => (t < t0 ? 0 : Math.exp(-(t - t0) * rate));
/** blød fremkomst omkring et tidspunkt */
export const appear = (t: number, t0: number, d = 0.25) => easeOut((t - t0) / d);

export const PAL = {
  night: "#0e1626",
  night2: "#1b2a44",
  walnut: "#140c07",
  walnut2: "#24160d",
  wheat: "#d39a4c",
  wheatHi: "#ecbf73",
  wheatLo: "#9a6127",
  lamp: "#ffc46b",
  lampHi: "#ffe2a8",
  ember: "#ff6a1f",
  stitch: "#f2c14e",
  cream: "#f4ead8",
  brass: "#d8a640",
  rubber: "#3a2216",
  ink: "#0a0604",
};
