// Små hjælpere til canvas-tegning
export type C = CanvasRenderingContext2D;
export const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const ease = (x: number) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
export const easeOut = (x: number) => 1 - Math.pow(1 - clamp(x), 3);
export const easeBack = (x: number) => {
  x = clamp(x);
  const c1 = 1.9, c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
};
/** 0→1 fra t0 over d sekunder */
export const prog = (t: number, t0: number, d = 0.3) => clamp((t - t0) / d);
/** puls der starter ved t0 og henfalder over d */
export const pulse = (t: number, t0: number, d = 0.4) => (t < t0 ? 0 : Math.exp(-(t - t0) / d * 3));

// deterministisk tilfældighed
export const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};

export const rr = (c: C, x: number, y: number, w: number, h: number, r: number) => {
  c.beginPath();
  c.moveTo(x + r, y);
  c.arcTo(x + w, y, x + w, y + h, r);
  c.arcTo(x + w, y + h, x, y + h, r);
  c.arcTo(x, y + h, x, y, r);
  c.arcTo(x, y, x + w, y, r);
  c.closePath();
};

export const lin = (c: C, x0: number, y0: number, x1: number, y1: number, stops: [number, string][]) => {
  const g = c.createLinearGradient(x0, y0, x1, y1);
  for (const [o, col] of stops) g.addColorStop(o, col);
  return g;
};
export const rad = (c: C, x: number, y: number, r0: number, r1: number, stops: [number, string][]) => {
  const g = c.createRadialGradient(x, y, r0, x, y, r1);
  for (const [o, col] of stops) g.addColorStop(o, col);
  return g;
};

/** blød glød (radial) med lighter-blend */
export const glow = (c: C, x: number, y: number, r: number, col: string, a = 1) => {
  if (a <= 0.003) return;
  c.save();
  c.globalCompositeOperation = "lighter";
  c.globalAlpha = clamp(a);
  c.fillStyle = rad(c, x, y, 0, r, [[0, col], [1, "rgba(0,0,0,0)"]]);
  c.fillRect(x - r, y - r, r * 2, r * 2);
  c.restore();
};

export const ellipse = (c: C, x: number, y: number, rx: number, ry: number, rot = 0) => {
  c.beginPath();
  c.ellipse(x, y, Math.max(0.1, rx), Math.max(0.1, ry), rot, 0, Math.PI * 2);
};

/** 8-takket stjerneglimt */
export const sparkle = (c: C, x: number, y: number, s: number, a: number, col = "#fff6dc") => {
  if (a <= 0.01) return;
  c.save();
  c.globalCompositeOperation = "lighter";
  c.globalAlpha = clamp(a);
  c.fillStyle = col;
  for (let k = 0; k < 2; k++) {
    c.beginPath();
    const L = k === 0 ? s : s * 0.55;
    const off = k === 0 ? 0 : Math.PI / 4;
    for (let i = 0; i < 4; i++) {
      const an = off + (i * Math.PI) / 2;
      c.moveTo(x, y);
      c.lineTo(x + Math.cos(an - 0.09) * L * 0.18, y + Math.sin(an - 0.09) * L * 0.18);
      c.lineTo(x + Math.cos(an) * L, y + Math.sin(an) * L);
      c.lineTo(x + Math.cos(an + 0.09) * L * 0.18, y + Math.sin(an + 0.09) * L * 0.18);
    }
    c.fill();
  }
  c.restore();
  glow(c, x, y, s * 0.6, col, a * 0.8);
};

/** lav-opløsnings-lag (blødt/sløret) – tegn i lille canvas, skaler op */
const softCache = new Map<number, HTMLCanvasElement>();
export const soft = (c: C, div: number, draw: (s: C) => void, alpha = 1) => {
  const W = c.canvas.width, H = c.canvas.height;
  const w = Math.ceil(W / div), h = Math.ceil(H / div);
  let cv = softCache.get(div);
  if (!cv) {
    cv = document.createElement("canvas");
    softCache.set(div, cv);
  }
  cv.width = w;
  cv.height = h;
  const s = cv.getContext("2d")!;
  const m = c.getTransform();
  s.setTransform(m.a / div, m.b / div, m.c / div, m.d / div, m.e / div, m.f / div);
  draw(s);
  c.save();
  c.setTransform(1, 0, 0, 1, 0, 0);
  c.globalAlpha = alpha;
  c.imageSmoothingEnabled = true;
  c.imageSmoothingQuality = "high";
  c.drawImage(cv, 0, 0, W, H);
  c.restore();
};

export const mkCanvas = (w: number, h: number) => {
  const cv = document.createElement("canvas");
  cv.width = w;
  cv.height = h;
  return cv;
};
