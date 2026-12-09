// Lille 3D-projektion til 2,5D-scener: kamera med position/mål, punkter → skærm (1080x1920).
export type V3 = [number, number, number];
export type Cam = { p: V3; t: V3; f: number; cx: number; cy: number; roll?: number };
type Basis = { r: V3; u: V3; fw: V3 };
const sub = (a: V3, b: V3): V3 => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const dot = (a: V3, b: V3) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const norm = (a: V3): V3 => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
const cross = (a: V3, b: V3): V3 => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const basis = (c: Cam): Basis => {
  const fw = norm(sub(c.t, c.p));
  let r = norm(cross([0, 1, 0], fw));
  let u = cross(fw, r);
  if (c.roll) {
    const cr = Math.cos(c.roll), sr = Math.sin(c.roll);
    const r2: V3 = [r[0] * cr + u[0] * sr, r[1] * cr + u[1] * sr, r[2] * cr + u[2] * sr];
    const u2: V3 = [u[0] * cr - r[0] * sr, u[1] * cr - r[1] * sr, u[2] * cr - r[2] * sr];
    r = r2; u = u2;
  }
  return { r, u, fw };
};
export class Proj {
  c: Cam; b: Basis;
  constructor(c: Cam) { this.c = c; this.b = basis(c); }
  /** → [sx, sy, dybde] */
  pt(p: V3): [number, number, number] {
    const d = sub(p, this.c.p);
    const z = Math.max(0.05, dot(d, this.b.fw));
    return [this.c.cx + (this.c.f * dot(d, this.b.r)) / z, this.c.cy - (this.c.f * dot(d, this.b.u)) / z, z];
  }
  /** kamera-rum (x højre, y op, z frem) */
  cs(p: V3): V3 { const d = sub(p, this.c.p); return [dot(d, this.b.r), dot(d, this.b.u), dot(d, this.b.fw)]; }
  /** polygon med klipning mod nærplanet, så flader bag kameraet ikke folder ud */
  poly(ctx: CanvasRenderingContext2D, pts: V3[]) {
    const N = 0.3;
    const c = pts.map((p) => this.cs(p));
    const out: V3[] = [];
    for (let i = 0; i < c.length; i++) {
      const a = c[i], b = c[(i + 1) % c.length];
      if (a[2] >= N) out.push(a);
      if ((a[2] >= N) !== (b[2] >= N)) { const k = (N - a[2]) / (b[2] - a[2]); out.push([a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, N]); }
    }
    ctx.beginPath();
    out.forEach((q, i) => { const sx = this.c.cx + (this.c.f * q[0]) / q[2], sy = this.c.cy - (this.c.f * q[1]) / q[2]; if (i) ctx.lineTo(sx, sy); else ctx.moveTo(sx, sy); });
    ctx.closePath();
  }
  /** skala (px pr. verdensenhed) ved et punkt */
  sc(p: V3) { return this.c.f / this.pt(p)[2]; }
}
export const lerp3 = (a: V3, b: V3, k: number): V3 => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
