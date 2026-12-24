export const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const ease = (x: number) => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
export const easeOut = (x: number) => 1 - Math.pow(1 - clamp(x), 3);
export const back = (x: number) => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
// 0 før t0, 1 efter t0+d
export const ramp = (t: number, t0: number, d = 0.3) => clamp((t - t0) / d);
export const env = (t: number, t0: number, a = 0.05, decay = 0.4) => (t < t0 ? 0 : t < t0 + a ? (t - t0) / a : Math.exp(-(t - t0 - a) / decay));
export const lerp = (a: number, b: number, x: number) => a + (b - a) * x;
export const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
// guilloche-rosette: lukket kurve
export const rosette = (cx: number, cy: number, R: number, a: number, k: number, ph = 0, n = 360, sx = 1, sy = 1) => {
  let d = "";
  for (let i = 0; i <= n; i++) {
    const th = (i / n) * Math.PI * 2;
    const r = R + a * Math.sin(k * th + ph);
    d += (i ? "L" : "M") + (cx + Math.cos(th) * r * sx).toFixed(1) + " " + (cy + Math.sin(th) * r * sy).toFixed(1);
  }
  return d + "Z";
};
// guilloche-bånd langs en lige linje
export const waveBand = (x0: number, x1: number, y: number, amp: number, per: number, ph: number) => {
  let d = "";
  for (let x = x0; x <= x1; x += 4) d += (x === x0 ? "M" : "L") + x + " " + (y + amp * Math.sin((x / per) * Math.PI * 2 + ph)).toFixed(1);
  return d;
};
