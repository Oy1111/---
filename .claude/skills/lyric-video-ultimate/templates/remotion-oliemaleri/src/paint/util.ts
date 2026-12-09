export const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lin = (t: number, a: number, b: number) => clamp((t - a) / (b - a));
export const ease = (k: number) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
export const easeOut = (k: number) => 1 - Math.pow(1 - clamp(k), 3);
export const easeIn = (k: number) => clamp(k) * clamp(k) * clamp(k);
export const backOut = (k: number) => { const c1 = 1.70158, c3 = c1 + 1; const x = clamp(k); return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
export const mix = (a: number, b: number, k: number) => a + (b - a) * k;
export const hex = (h: string): [number, number, number] => {
  if (h.startsWith("rgb")) { const m = h.match(/[\d.]+/g)!; return [+m[0], +m[1], +m[2]]; }
  if (h.length === 4) return [parseInt(h[1] + h[1], 16), parseInt(h[2] + h[2], 16), parseInt(h[3] + h[3], 16)];
  return [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
};
export const mixc = (a: string, b: string, k: number) => { const A = hex(a), B = hex(b); return `rgb(${Math.round(mix(A[0], B[0], k))},${Math.round(mix(A[1], B[1], k))},${Math.round(mix(A[2], B[2], k))})`; };
export const rgba = (h: string, a: number) => { const A = hex(h); return `rgba(${A[0]},${A[1]},${A[2]},${a})`; };
/** glat værdi-støj 1D */
export const n1 = (x: number, s = 0) => { const i = Math.floor(x), f = x - i; const h = (k: number) => { const v = Math.sin((k + s * 131.7) * 127.1) * 43758.5453; return v - Math.floor(v); }; const u = f * f * (3 - 2 * f); return h(i) * (1 - u) + h(i + 1) * u; };
