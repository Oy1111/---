// Genbrugelige malede objekter.
import { P, glow, fillGrad } from "../paint/kit";
import { rgba, mixc, clamp } from "../paint/util";

/** Udstillingsdukke uden hoved i pufferjakke. (x,y)=fod på stativ, s=højde px. shrug 0..1 løfter skuldre/arme. */
export const mannequin = (ctx: CanvasRenderingContext2D, x: number, y: number, s: number, jacket: string, pants: string, shrug = 0, light = 1) => {
  const u = s / 100;
  ctx.save();
  ctx.translate(x, y);
  // stativ
  ctx.fillStyle = "#1a1612";
  ctx.beginPath(); ctx.ellipse(0, 0, 16 * u, 3.5 * u, 0, 0, 7); ctx.fill();
  ctx.fillRect(-1.2 * u, -44 * u, 2.4 * u, 44 * u);
  // bukser
  ctx.fillStyle = pants;
  ctx.beginPath(); ctx.moveTo(-10 * u, -46 * u); ctx.lineTo(-9 * u, -8 * u); ctx.lineTo(-2 * u, -8 * u); ctx.lineTo(0, -38 * u); ctx.lineTo(2 * u, -8 * u); ctx.lineTo(9 * u, -8 * u); ctx.lineTo(10 * u, -46 * u); ctx.closePath(); ctx.fill();
  // jakke
  const jg = ctx.createLinearGradient(-18 * u, 0, 18 * u, 0);
  jg.addColorStop(0, mixc(jacket, "#ffffff", 0.18 * light)); jg.addColorStop(0.6, jacket); jg.addColorStop(1, mixc(jacket, "#000000", 0.4));
  ctx.fillStyle = jg;
  const sh = shrug * 4 * u;
  ctx.beginPath();
  ctx.moveTo(-15 * u, -44 * u);
  ctx.quadraticCurveTo(-18 * u, -64 * u, -16 * u, -76 * u - sh);
  ctx.quadraticCurveTo(-11 * u, -82 * u - sh, -4 * u, -83 * u);
  ctx.lineTo(4 * u, -83 * u);
  ctx.quadraticCurveTo(11 * u, -82 * u - sh, 16 * u, -76 * u - sh);
  ctx.quadraticCurveTo(18 * u, -64 * u, 15 * u, -44 * u);
  ctx.closePath(); ctx.fill();
  ctx.strokeStyle = "rgba(0,0,0,.25)"; ctx.lineWidth = 1.2 * u;
  for (const yy of [-52, -60, -68, -75]) { ctx.beginPath(); ctx.moveTo(-16 * u, yy * u); ctx.quadraticCurveTo(0, (yy + 2) * u, 16 * u, yy * u); ctx.stroke(); }
  ctx.strokeStyle = "rgba(255,255,255,.25)"; ctx.beginPath(); ctx.moveTo(0, -82 * u); ctx.lineTo(0, -46 * u); ctx.stroke();
  // arme (løftes ved shrug: underarme ud til siden, håndflader op)
  ctx.fillStyle = mixc(jacket, "#000000", 0.15);
  for (const sd of [-1, 1]) {
    ctx.save(); ctx.translate(sd * 15 * u, -74 * u - sh);
    ctx.rotate(sd * (0.12 + shrug * 0.5));
    ctx.beginPath(); ctx.ellipse(0, 14 * u, 4.6 * u, 14 * u, 0, 0, 7); ctx.fill();
    ctx.translate(0, 26 * u); ctx.rotate(sd * shrug * -1.6);
    ctx.fillStyle = "#e9dcc6"; ctx.beginPath(); ctx.ellipse(0, 3 * u, 2.6 * u, 3.6 * u, 0, 0, 7); ctx.fill();
    ctx.restore(); ctx.fillStyle = mixc(jacket, "#000000", 0.15);
  }
  // halsstump (creme, ingen hoved)
  const ng = ctx.createLinearGradient(-4 * u, 0, 4 * u, 0);
  ng.addColorStop(0, "#f3e8d4"); ng.addColorStop(1, "#b8a888");
  ctx.fillStyle = ng;
  ctx.beginPath(); ctx.moveTo(-3.6 * u, -82 * u); ctx.lineTo(-3 * u, -89 * u); ctx.quadraticCurveTo(0, -91 * u, 3 * u, -89 * u); ctx.lineTo(3.6 * u, -82 * u); ctx.closePath(); ctx.fill();
  ctx.fillStyle = "#d9ccb2"; ctx.beginPath(); ctx.ellipse(0, -89.2 * u, 3 * u, 1.1 * u, 0, 0, 7); ctx.fill();
  ctx.restore();
};

/** Malet spørgsmålstegn (tyk pensel). */
export const qmark = (ctx: CanvasRenderingContext2D, x: number, y: number, s: number, col: string, a = 1, rot = 0) => {
  if (a <= 0.01) return;
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha = a;
  ctx.strokeStyle = col; ctx.lineCap = "round"; ctx.lineWidth = s * 0.16;
  ctx.beginPath(); ctx.arc(0, -s * 0.28, s * 0.26, Math.PI * 1.05, Math.PI * 2.35); ctx.quadraticCurveTo(0, -s * 0.05, 0, s * 0.1); ctx.stroke();
  ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, s * 0.36, s * 0.09, 0, 7); ctx.fill();
  ctx.restore();
};

/** Spotlys-kegle oppefra (additiv). */
export const spot = (ctx: CanvasRenderingContext2D, x: number, y0: number, y1: number, w0: number, w1: number, col: string, a: number) => {
  if (a <= 0.01) return;
  ctx.save(); ctx.globalCompositeOperation = "lighter";
  ctx.beginPath(); ctx.moveTo(x - w0, y0); ctx.lineTo(x + w0, y0); ctx.lineTo(x + w1, y1); ctx.lineTo(x - w1, y1); ctx.closePath();
  ctx.fillStyle = fillGrad(ctx, 0, y0, 0, y1, [[0, rgba(col, 0.55 * a)], [1, rgba(col, 0.05 * a)]]);
  ctx.fill();
  ctx.restore();
  glow(ctx, x, y1, w1 * 1.1, col, 0.35 * a, 1, 0.3);
};

/** Udstillingsdukke-hoved på en hylde (det manglende hoved). */
export const dummyHead = (ctx: CanvasRenderingContext2D, x: number, y: number, s: number, light: number) => {
  ctx.save(); ctx.translate(x, y);
  const g = ctx.createRadialGradient(-s * 0.2, -s * 0.3, 0, 0, 0, s);
  g.addColorStop(0, mixc("#cbbfa8", "#fff6e6", light)); g.addColorStop(1, "#7a6e5c");
  ctx.fillStyle = g;
  ctx.beginPath(); ctx.ellipse(0, -s * 0.55, s * 0.42, s * 0.55, 0, 0, 7); ctx.fill();
  ctx.fillRect(-s * 0.16, -s * 0.1, s * 0.32, s * 0.2);
  ctx.fillStyle = "rgba(60,50,40,.35)";
  ctx.beginPath(); ctx.ellipse(-s * 0.14, -s * 0.6, s * 0.07, s * 0.035, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(s * 0.14, -s * 0.6, s * 0.07, s * 0.035, 0, 0, 7); ctx.fill();
  ctx.restore();
  void clamp; void P;
};
