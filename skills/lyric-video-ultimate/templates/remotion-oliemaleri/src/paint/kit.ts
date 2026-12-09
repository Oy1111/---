// Fælles malerkasse: palet, himmel, lys, regn, figurer.
import { rng } from "./engine";
import { clamp, n1, rgba } from "./util";

export const P = {
  night0: "#0b1220", night1: "#121d33", night2: "#1b2a4a", ultra: "#2b3f78", steel: "#5b6f8f", haze: "#8fa3bf",
  cream: "#f1e7d2", cream2: "#d9ccb2",
  cad: "#f4b52e", cadHot: "#ffd36b", orange: "#e8792e", verm: "#d9472b", ochre: "#b8803a",
  brick: "#7d3a2b", brick2: "#5a2620", brick3: "#a5533a",
  vir: "#2f7a5e", virHot: "#6fe0a8", lime: "#b9e86a",
  skin: "#b07650", skin2: "#7d4f33", ink: "#0d0c10", asph: "#1a1c24",
  sky1: "#f3a35a", sky2: "#f6d08a", rose: "#d97b6a", sea: "#1e8c96", sea2: "#55c4c0",
};

export const fillGrad = (ctx: CanvasRenderingContext2D, x0: number, y0: number, x1: number, y1: number, stops: [number, string][]) => {
  const g = ctx.createLinearGradient(x0, y0, x1, y1);
  for (const [k, c] of stops) g.addColorStop(k, c);
  return g;
};

export const glow = (ctx: CanvasRenderingContext2D, x: number, y: number, r: number, col: string, a: number, sx = 1, sy = 1) => {
  if (a <= 0.003 || r <= 0) return;
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(sx, sy);
  const g = ctx.createRadialGradient(0, 0, 0, 0, 0, r);
  g.addColorStop(0, rgba(col, a));
  g.addColorStop(0.35, rgba(col, a * 0.45));
  g.addColorStop(1, rgba(col, 0));
  ctx.globalCompositeOperation = "lighter";
  ctx.fillStyle = g;
  ctx.fillRect(-r, -r, r * 2, r * 2);
  ctx.restore();
};

/** skyer som bløde penselklatter, driver langsomt */
export const clouds = (ctx: CanvasRenderingContext2D, t: number, y0: number, y1: number, col: string, a: number, seed = 1, n = 14, drift = 8) => {
  const r = rng(seed);
  ctx.save();
  for (let i = 0; i < n; i++) {
    const x = ((r() * 1500 + t * drift * (0.6 + r())) % 1500) - 210;
    const y = y0 + r() * (y1 - y0);
    const w = 180 + r() * 340, h = 40 + r() * 70;
    const g = ctx.createRadialGradient(x, y, 0, x, y, w);
    g.addColorStop(0, rgba(col, a * (0.5 + r() * 0.5)));
    g.addColorStop(1, rgba(col, 0));
    ctx.fillStyle = g;
    ctx.save(); ctx.translate(x, y); ctx.scale(1, h / w); ctx.translate(-x, -y);
    ctx.fillRect(x - w, y - w, w * 2, w * 2);
    ctx.restore();
  }
  ctx.restore();
};

/** regn som skrå, skarpe streger (tegnes i top-laget) */
export const rain = (ctx: CanvasRenderingContext2D, t: number, amt: number, col = "#cfe0ff", seed = 3, angle = 0.18, n = 260) => {
  if (amt <= 0.01) return;
  const r = rng(seed);
  ctx.save();
  ctx.strokeStyle = col;
  ctx.lineCap = "round";
  for (let i = 0; i < n * amt; i++) {
    const sp = 1900 + r() * 900;
    const len = 40 + r() * 70;
    const x0 = r() * 1400 - 160;
    const ph = r();
    const y = ((ph * 2200 + t * sp) % 2200) - 140;
    const x = x0 - y * angle;
    ctx.globalAlpha = (0.12 + r() * 0.22) * clamp(amt * 1.4);
    ctx.lineWidth = 1.2 + r() * 1.8;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - len * angle, y + len); ctx.stroke();
  }
  ctx.restore();
};

/** sne/støv: bløde prikker der driver */
export const flakes = (ctx: CanvasRenderingContext2D, t: number, amt: number, col = "#ffffff", seed = 7, n = 160, fall = 90, size = 4) => {
  if (amt <= 0.01) return;
  const r = rng(seed);
  ctx.save();
  ctx.fillStyle = col;
  for (let i = 0; i < n * amt; i++) {
    const x0 = r() * 1080, ph = r() * 2000, s = size * (0.4 + r());
    const y = ((ph + t * fall * (0.6 + r() * 0.8)) % 2000) - 40;
    const x = x0 + Math.sin(t * (0.6 + r()) + i) * 26;
    ctx.globalAlpha = (0.35 + r() * 0.5) * amt;
    ctx.beginPath(); ctx.arc(x, y, s, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
};

export type FigOpt = {
  coat?: string; coat2?: string; pants?: string; hood?: boolean; cap?: boolean; rim?: string; rimA?: number; side?: number; // side: -1 lys fra venstre, 1 fra højre
  back?: boolean; breathe?: number; t?: number; armUp?: number; turn?: number; skin?: string;
};

/** Stående figur (bror). (x,y) = fødder, s = højde i px. back = set bagfra. Malet silhuet med rim light. */
export const figure = (ctx: CanvasRenderingContext2D, x: number, y: number, s: number, o: FigOpt = {}) => {
  const coat = o.coat ?? "#1c2233", coat2 = o.coat2 ?? "#2c3550", pants = o.pants ?? "#15161c";
  const rim = o.rim ?? P.cad, rimA = o.rimA ?? 0.9, side = o.side ?? -1;
  const t = o.t ?? 0;
  const br = 1 + Math.sin(t * 2.2 + x) * 0.006 * (o.breathe ?? 1);
  const u = s / 100; // 1 enhed = 1 % af højden
  ctx.save();
  ctx.translate(x, y);
  // kontaktskygge
  const sg = ctx.createRadialGradient(0, 0, 0, 0, 0, 26 * u);
  sg.addColorStop(0, "rgba(0,0,0,.55)"); sg.addColorStop(1, "rgba(0,0,0,0)");
  ctx.save(); ctx.scale(1.6, 0.28); ctx.fillStyle = sg; ctx.beginPath(); ctx.arc(0, 0, 26 * u, 0, 7); ctx.fill(); ctx.restore();
  ctx.scale(1, br);
  // ben
  ctx.fillStyle = pants;
  ctx.beginPath();
  ctx.moveTo(-11 * u, -47 * u); ctx.lineTo(-9.5 * u, -3 * u); ctx.lineTo(-2.2 * u, -3 * u); ctx.lineTo(-0.5 * u, -40 * u);
  ctx.lineTo(0.5 * u, -40 * u); ctx.lineTo(2.4 * u, -3 * u); ctx.lineTo(9.8 * u, -3 * u); ctx.lineTo(11 * u, -47 * u); ctx.closePath(); ctx.fill();
  // sko
  ctx.fillStyle = "#e9e4da";
  ctx.beginPath(); ctx.ellipse(-6.5 * u, -2 * u, 6.2 * u, 2.6 * u, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(6.2 * u, -2 * u, 6.2 * u, 2.6 * u, 0, 0, 7); ctx.fill();
  ctx.fillStyle = "rgba(0,0,0,.35)"; ctx.fillRect(-12.6 * u, -1.6 * u, 25 * u, 1.4 * u);
  // jakke (puffer) med vulster
  const jg = ctx.createLinearGradient(-20 * u * -side, 0, 20 * u * -side, 0);
  jg.addColorStop(0, coat2); jg.addColorStop(1, coat);
  ctx.fillStyle = jg;
  ctx.beginPath();
  ctx.moveTo(-15 * u, -46 * u);
  ctx.quadraticCurveTo(-18 * u, -66 * u, -17 * u, -76 * u);
  ctx.quadraticCurveTo(-14 * u, -83 * u, -6 * u, -84 * u);
  ctx.lineTo(6 * u, -84 * u);
  ctx.quadraticCurveTo(14 * u, -83 * u, 17 * u, -76 * u);
  ctx.quadraticCurveTo(18 * u, -66 * u, 15 * u, -46 * u);
  ctx.quadraticCurveTo(0, -43 * u, -15 * u, -46 * u);
  ctx.fill();
  ctx.strokeStyle = "rgba(0,0,0,.28)"; ctx.lineWidth = 1.1 * u;
  for (const yy of [-54, -62, -70, -77]) { ctx.beginPath(); ctx.moveTo(-16 * u, yy * u); ctx.quadraticCurveTo(0, (yy + 2) * u, 16 * u, yy * u); ctx.stroke(); }
  // arme
  const armUp = o.armUp ?? 0;
  ctx.fillStyle = coat;
  ctx.beginPath(); ctx.ellipse(-17 * u, -63 * u, 5 * u, 15 * u, 0.12, 0, 7); ctx.fill();
  ctx.save(); ctx.translate(17 * u, -75 * u); ctx.rotate(-armUp * 2.2);
  ctx.beginPath(); ctx.ellipse(0, 12 * u, 5 * u, 15 * u, -0.12, 0, 7); ctx.fill(); ctx.restore();
  // hoved / hætte
  ctx.fillStyle = o.hood !== false ? coat2 : (o.skin ?? P.skin2);
  ctx.beginPath(); ctx.ellipse(0, -91 * u, 8.4 * u, 9.6 * u, 0, 0, 7); ctx.fill();
  if (!o.back) {
    // ansigt i hætteåbningen (mørkt, varmt glimt)
    ctx.fillStyle = o.skin ?? P.skin2;
    ctx.beginPath(); ctx.ellipse((o.turn ?? 0) * 2 * u, -89.5 * u, 5 * u, 6.4 * u, 0, 0, 7); ctx.fill();
    ctx.fillStyle = "rgba(0,0,0,.35)";
    ctx.beginPath(); ctx.ellipse((o.turn ?? 0) * 2 * u, -93 * u, 5.2 * u, 2.4 * u, 0, 0, 7); ctx.fill();
  }
  if (o.cap) { ctx.fillStyle = coat2; ctx.beginPath(); ctx.ellipse(0, -96 * u, 8.8 * u, 4 * u, 0, Math.PI, 0); ctx.fill(); }
  // rim light på den belyste side
  ctx.globalCompositeOperation = "lighter";
  ctx.strokeStyle = rgba(rim, rimA);
  ctx.lineWidth = 2.2 * u;
  ctx.lineCap = "round";
  const sx = side;
  ctx.beginPath();
  ctx.moveTo(sx * 7 * u, -99 * u); ctx.quadraticCurveTo(sx * 9.5 * u, -91 * u, sx * 7.5 * u, -84 * u);
  ctx.quadraticCurveTo(sx * 15 * u, -82 * u, sx * 17.5 * u, -74 * u);
  ctx.quadraticCurveTo(sx * 19 * u, -64 * u, sx * 21 * u, -52 * u);
  ctx.stroke();
  ctx.lineWidth = 1.4 * u;
  ctx.beginPath(); ctx.moveTo(sx * 11 * u, -46 * u); ctx.lineTo(sx * 10 * u, -6 * u); ctx.stroke();
  ctx.restore();
};

/** ånde/røg-sky (kold luft) */
export const breath = (ctx: CanvasRenderingContext2D, x: number, y: number, t: number, t0: number, s: number, dir = 1) => {
  const k = t - t0;
  if (k < 0 || k > 2.2) return;
  ctx.save();
  ctx.globalCompositeOperation = "lighter";
  for (let i = 0; i < 7; i++) {
    const kk = k - i * 0.05;
    if (kk < 0) continue;
    const px = x + dir * (kk * 60 + i * 8) * s, py = y - kk * 40 * s - Math.sin(kk * 3 + i) * 6 * s;
    const r = (10 + kk * 34 + i * 3) * s;
    const a = 0.22 * clamp(1 - kk / 2.2) * clamp(kk * 6);
    const g = ctx.createRadialGradient(px, py, 0, px, py, r);
    g.addColorStop(0, `rgba(220,228,240,${a})`); g.addColorStop(1, "rgba(220,228,240,0)");
    ctx.fillStyle = g; ctx.fillRect(px - r, py - r, r * 2, r * 2);
  }
  ctx.restore();
};

/** lodret våd-asfalt-spejling under en lyskilde */
export const wetReflect = (ctx: CanvasRenderingContext2D, x: number, y: number, w: number, h: number, col: string, a: number, t = 0) => {
  ctx.save();
  ctx.globalCompositeOperation = "lighter";
  for (let i = 0; i < 6; i++) {
    const yy = y + (i / 6) * h;
    const ww = w * (1 + i * 0.12) * (0.8 + n1(t * 2 + i, 3) * 0.4);
    const g = ctx.createLinearGradient(x - ww / 2, 0, x + ww / 2, 0);
    const aa = a * (1 - i / 6) * 0.6;
    g.addColorStop(0, rgba(col, 0)); g.addColorStop(0.5, rgba(col, aa)); g.addColorStop(1, rgba(col, 0));
    ctx.fillStyle = g; ctx.fillRect(x - ww / 2, yy, ww, h / 6 + 1);
  }
  ctx.restore();
};

export const vignette = (ctx: CanvasRenderingContext2D, a = 0.6) => {
  const g = ctx.createRadialGradient(540, 1000, 300, 540, 1000, 1250);
  g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, `rgba(0,0,0,${a})`);
  ctx.fillStyle = g; ctx.fillRect(0, 0, 1080, 1920);
};
