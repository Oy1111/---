// Penselstrøgs-overgang: en skrå, flosset kant fejer hen over billedet, og den nye scene males ind bag den.
import { rng } from "../paint/engine";
import { rgba } from "../paint/util";

export const brushPath = (ctx: CanvasRenderingContext2D, k: number, dir: number, seed: number) => {
  // kanten bevæger sig fra -300 til 1380 (skrå), området bag kanten = ny scene
  const r = rng(seed);
  const x0 = -420 + k * 1920;
  const slope = 0.32;
  ctx.beginPath();
  const pts: [number, number][] = [];
  for (let y = -40; y <= 1960; y += 40) {
    const jag = (r() - 0.5) * 22 + Math.sin(y * 0.006 + seed) * 16;
    pts.push([x0 - (y - 960) * slope + jag, y]);
  }
  const X = (x: number) => (dir > 0 ? x : 1080 - x);
  ctx.moveTo(X(-600), -40);
  for (const [x, y] of pts) ctx.lineTo(X(x), y);
  ctx.lineTo(X(-600), 1960);
  ctx.closePath();
  return pts.map(([x, y]) => [X(x), y] as [number, number]);
};

/** våd malingskant: tyk farvebane langs kanten */
export const wetEdge = (ctx: CanvasRenderingContext2D, pts: [number, number][], col: string, a = 0.9) => {
  ctx.save();
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  // bred børstebane: mange parallelle hår med lidt forskellig lysstyrke
  for (let pass = 0; pass < 14; pass++) {
    const off = -70 + pass * 10;
    const f = 0.8 + ((pass * 37) % 11) / 25;
    ctx.strokeStyle = pass % 5 === 2 ? "rgba(255,245,225,.32)" : rgba(col, a * f);
    ctx.lineWidth = pass % 5 === 2 ? 4 : 14;
    ctx.beginPath();
    pts.forEach(([x, y], i) => { if (i) ctx.lineTo(x + off, y); else ctx.moveTo(x + off, y); });
    ctx.stroke();
  }
  ctx.restore();
};
