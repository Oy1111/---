// Hook-scener E–I.
import { Scene } from "./types";
import { drawCorner, cornerCam, Weather } from "./corner";
import { rain, flakes, glow, P, vignette, fillGrad, figure, breath, clouds } from "../paint/kit";
import { brushPath, wetEdge } from "./wipe";
import { wt } from "../data/timing";
import { clamp, ease, easeOut, lin, mix, mixc, rgba } from "../paint/util";
import { Proj } from "../paint/g3";
import { rng } from "../paint/engine";

// ---------- E: Vejkoden – krydset set lige oppefra (L7) ----------
const E_BROR = wt(7, "bror");
const E_UDE = wt(7, "udenfor");
const E_VEJ = wt(7, "vejkoden");
const E_OP = wt(7, "op");

const topDown = (ctx: CanvasRenderingContext2D, t: number, lt: number) => {
  const z = mix(1.25, 1.0, ease(lin(t, 15.55, 17.6))) * (1 - ease(lin(t, E_OP - 0.05, 18.4)) * 0.28);
  const rot = -0.35 + lt * 0.06;
  const S = 46 * z; // px pr. meter
  ctx.save();
  ctx.fillStyle = "#151a26"; ctx.fillRect(0, 0, 1080, 1920);
  ctx.translate(540, 1250); ctx.rotate(rot); ctx.scale(S, S); ctx.translate(-4.5, -3.5);
  // asfalt med våd glans
  ctx.fillStyle = "#1e2433"; ctx.fillRect(-40, -40, 80, 80);
  const r = rng(4);
  for (let i = 0; i < 40; i++) { ctx.fillStyle = `rgba(${90 + r() * 40},${100 + r() * 40},${140 + r() * 40},${0.05 + r() * 0.06})`; ctx.beginPath(); ctx.ellipse(-30 + r() * 60, -30 + r() * 60, 0.6 + r() * 2, 0.3 + r() * 1, r() * 3, 0, 7); ctx.fill(); }
  // fire hjørne-karréer: fortov + tage
  const W2 = 5.5; // halv vejbredde
  const block = (sx: number, sy: number) => {
    ctx.fillStyle = "#3a4256"; ctx.fillRect(sx > 0 ? W2 : -40, sy > 0 ? W2 : -40, 40 - W2, 40 - W2);
    ctx.fillStyle = "#4a5266"; ctx.fillRect(sx > 0 ? W2 : -40, sy > 0 ? W2 : -40, 40 - W2, 0.15);
    // tagflader
    const x0 = sx > 0 ? W2 + 3 : -40, y0 = sy > 0 ? W2 + 3 : -40;
    ctx.fillStyle = sx * sy > 0 ? "#3a1c18" : "#2a1814"; ctx.fillRect(x0, y0, 37 - W2, 37 - W2);
    ctx.fillStyle = "rgba(255,255,255,.05)";
    for (let k = 0; k < 8; k++) ctx.fillRect(x0 + 1 + k * 4, y0 + 1, 0.3, 30);
    // skylights / ventilation
    ctx.fillStyle = "#5a5a66"; ctx.fillRect(x0 + (sx > 0 ? 4 : 26), y0 + (sy > 0 ? 6 : 22), 2.2, 1.6);
    ctx.fillStyle = rgba(P.cad, 0.5); ctx.fillRect(x0 + (sx > 0 ? 10 : 20), y0 + (sy > 0 ? 12 : 14), 2.4, 1.4);
  };
  block(1, 1); block(-1, 1); block(1, -1); block(-1, -1);
  // kantsten
  ctx.strokeStyle = "#8a92a6"; ctx.lineWidth = 0.18;
  for (const [sx, sy] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) {
    ctx.beginPath(); ctx.moveTo(sx * W2, sy * 40); ctx.lineTo(sx * W2, sy * W2); ctx.lineTo(sx * 40, sy * W2); ctx.stroke();
  }
  // vejmarkeringer – gløder i en bølge ud fra brødrene på "vejkoden"
  const ox = 6.2, oy = 6.4; // brødrenes plads
  const mark = (x: number, y: number, w: number, h: number) => {
    const d = Math.hypot(x + w / 2 - ox, y + h / 2 - oy);
    const g = clamp((t - E_VEJ + 0.05 - d * 0.012) / 0.1) * (0.8 + 0.2 * Math.sin(t * 8 - d * 0.6));
    ctx.fillStyle = mixc("#d8d4c8", P.cadHot, g);
    ctx.fillRect(x, y, w, h);
    if (g > 0.05) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = rgba(P.cad, 0.4 * g); ctx.fillRect(x - 0.5, y - 0.5, w + 1, h + 1); ctx.fillStyle = rgba("#ffe9a8", 0.25 * g); ctx.fillRect(x - 1.2, y - 1.2, w + 2.4, h + 2.4); ctx.restore(); }
  };
  // fodgængerfelter
  for (let i = 0; i < 8; i++) { mark(-W2 + 0.4 + i * 1.35, W2 + 0.8, 0.75, 3.2); mark(-W2 + 0.4 + i * 1.35, -W2 - 4.0, 0.75, 3.2); mark(W2 + 0.8, -W2 + 0.4 + i * 1.35, 3.2, 0.75); mark(-W2 - 4.0, -W2 + 0.4 + i * 1.35, 3.2, 0.75); }
  // midterstriber
  for (let i = 0; i < 9; i++) { mark(-0.12, 9.5 + i * 3.4, 0.24, 1.8); mark(-0.12, -11.3 - i * 3.4, 0.24, 1.8); mark(9.5 + i * 3.4, -0.12, 1.8, 0.24); mark(-11.3 - i * 3.4, -0.12, 1.8, 0.24); }
  // stoplinjer
  mark(0.2, 4.4 + 4.6, W2 - 0.4, 0.35); mark(-W2 + 0.2, -9.4, W2 - 0.4, 0.35); mark(9.0, -W2 + 0.2, 0.35, W2 - 0.4); mark(-9.4, 0.2, 0.35, W2 - 0.4);
  // pile
  const arrow = (x: number, y: number, a: number) => { ctx.save(); ctx.translate(x, y); ctx.rotate(a); const d = Math.hypot(x - ox, y - oy); const g = clamp((t - E_VEJ + 0.05 - d * 0.012) / 0.1); ctx.fillStyle = mixc("#d8d4c8", P.cadHot, g); ctx.beginPath(); ctx.moveTo(0, -2); ctx.lineTo(0.9, -0.6); ctx.lineTo(0.3, -0.6); ctx.lineTo(0.3, 1.6); ctx.lineTo(-0.3, 1.6); ctx.lineTo(-0.3, -0.6); ctx.lineTo(-0.9, -0.6); ctx.closePath(); ctx.fill(); ctx.restore(); };
  arrow(2.7, 13, 0); arrow(-2.7, -13, Math.PI); arrow(13, -2.7, Math.PI / 2); arrow(-13, 2.7, -Math.PI / 2);
  // kloakdæksler + pytter
  ctx.fillStyle = "#2c3344"; ctx.beginPath(); ctx.arc(-2.5, 8, 0.6, 0, 7); ctx.fill(); ctx.beginPath(); ctx.arc(8, 2.5, 0.6, 0, 7); ctx.fill();
  // gadelamper (oppefra: lyspøler)
  for (const [lx, ly] of [[W2 + 1.2, -12], [-W2 - 1.2, 12], [W2 + 1.2, 18], [-14, -W2 - 1.2]]) {
    ctx.save(); ctx.scale(1 / S, 1 / S); glow(ctx, lx * S, ly * S, 9 * S, P.cad, 0.5); ctx.restore();
    ctx.fillStyle = "#111"; ctx.beginPath(); ctx.arc(lx, ly, 0.35, 0, 7); ctx.fill();
  }
  // bil der passerer med forlygter (kommer fra venstre)
  const cx = -34 + (t - 15.55) * 14, cy = 2.6;
  ctx.save(); ctx.translate(cx, cy);
  ctx.save(); ctx.scale(1 / S, 1 / S); ctx.globalCompositeOperation = "lighter";
  const hb = ctx.createLinearGradient(2.2 * S, 0, 12 * S, 0); hb.addColorStop(0, "rgba(255,240,200,.5)"); hb.addColorStop(1, "rgba(255,240,200,0)");
  ctx.fillStyle = hb; ctx.beginPath(); ctx.moveTo(2.2 * S, -0.7 * S); ctx.lineTo(12 * S, -2.6 * S); ctx.lineTo(12 * S, 2.6 * S); ctx.lineTo(2.2 * S, 0.7 * S); ctx.fill(); ctx.restore();
  ctx.fillStyle = "#6a1a1a"; ctx.beginPath(); ctx.roundRect(-2.2, -0.95, 4.4, 1.9, 0.5); ctx.fill();
  ctx.fillStyle = "#1a1c22"; ctx.fillRect(-0.9, -0.8, 1.9, 1.6);
  ctx.fillStyle = "rgba(255,60,40,.8)"; ctx.fillRect(-2.25, -0.8, 0.2, 0.4); ctx.fillRect(-2.25, 0.4, 0.2, 0.4);
  ctx.restore();
  // brødrene oppefra: træder ud på fodgængerfeltet på "udenfor"
  const step = easeOut(lin(t, E_UDE - 0.1, E_UDE + 0.6)) * 2.4;
  const hug = easeOut(lin(t, E_BROR - 0.1, E_BROR + 0.3));
  const bro = (x: number, y: number, col: string, hood: string, arm: number) => {
    // skygge fra lampen (lang, mod sydøst)
    ctx.fillStyle = "rgba(0,0,0,.35)"; ctx.beginPath(); ctx.ellipse(x + 1.4, y + 1.1, 1.8, 0.55, 0.65, 0, 7); ctx.fill();
    ctx.fillStyle = col; ctx.beginPath(); ctx.ellipse(x, y, 0.72, 0.5, 0.2, 0, 7); ctx.fill(); // skuldre
    ctx.fillStyle = hood; ctx.beginPath(); ctx.arc(x - 0.05, y - 0.05, 0.3, 0, 7); ctx.fill(); // hætte
    ctx.strokeStyle = "rgba(255,210,140,.6)"; ctx.lineWidth = 0.06; ctx.beginPath(); ctx.arc(x - 0.05, y - 0.05, 0.3, 3.6, 5.4); ctx.stroke();
    if (arm > 0) { ctx.strokeStyle = col; ctx.lineWidth = 0.28; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(x + 0.5, y); ctx.lineTo(x + 0.5 + arm * 0.9, y - arm * 0.15); ctx.stroke(); }
  };
  ctx.save(); ctx.translate(ox, oy - step); ctx.scale(1.9, 1.9);
  bro(-0.55, 0, "#8a3426", "#5a241c", hug);
  bro(0.75, 0.15, "#2c3a60", "#1d2436", 0);
  ctx.restore();
  ctx.restore();
};

export const sceneE: Scene = {
  name: "vejkoden", from: 15.55, to: 18.35, band: "#d8d4c8", dir: -1,
  base: (ctx, t, lt) => { topDown(ctx, t, lt); vignette(ctx, 0.55); },
  top: (ctx, t) => rain(ctx, t, 0.45, "#cfe0ff", 8, 0.05, 200),
};

// ---------- F: Lyn op – lynlåsen og lynet (L8) ----------
const F_KOLDT = wt(8, "koldt");
const F_LYN = wt(8, "lyn");
const F_OP = wt(8, "op");
export const lightning = (ctx: CanvasRenderingContext2D, x0: number, y0: number, x1: number, y1: number, seed: number, a: number) => {
  if (a <= 0.01) return;
  const r = rng(seed);
  const pts: [number, number][] = [[x0, y0]];
  const n = 14;
  for (let i = 1; i <= n; i++) { const k = i / n; pts.push([x0 + (x1 - x0) * k + (r() - 0.5) * 120 * (i < n ? 1 : 0), y0 + (y1 - y0) * k]); }
  ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round";
  for (const [w, c] of [[38, "rgba(140,170,255,.25)"], [14, "rgba(200,220,255,.6)"], [5, "rgba(255,255,255,1)"]] as [number, string][]) {
    ctx.strokeStyle = c; ctx.lineWidth = w; ctx.globalAlpha = a;
    ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke();
    // grene
    ctx.beginPath(); for (let i = 3; i < n; i += 4) { const [x, y] = pts[i]; ctx.moveTo(x, y); ctx.lineTo(x + (r() - 0.5) * 260, y + 90 + r() * 120); } ctx.stroke();
  }
  ctx.restore();
};
const zipperScene = (ctx: CanvasRenderingContext2D, t: number, lt: number) => {
  const cold = easeOut(lin(t, F_KOLDT - 0.1, F_KOLDT + 0.4));
  const flash = t > F_LYN - 0.03 ? Math.exp(-(t - F_LYN) * 5) : 0;
  const zip = easeOut(lin(t, F_LYN - 0.05, F_OP + 0.15)); // 0 åben → 1 lukket
  const z = 1 + lt * 0.035;
  ctx.save(); ctx.translate(540, 1200); ctx.scale(z, z); ctx.translate(-540, -1200);
  // stormhimmel
  ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1920, [[0, mixc("#141c30", "#0e1424", cold)], [0.6, mixc("#2a3450", "#3a4a6a", cold)], [1, "#10141e"]]);
  ctx.fillRect(-200, -200, 1500, 2400);
  clouds(ctx, t, 100, 900, mixc("#3a4a6a", "#6a7a9a", cold), 0.6, 51, 18, 30);
  lightning(ctx, 820, -40, 700, 1000, 7, flash * 1.0);
  if (flash > 0) { ctx.fillStyle = `rgba(220,230,255,${0.35 * flash})`; ctx.fillRect(-200, -200, 1500, 2400); }
  // kroppen: pufferjakke forfra, fra hagen og ned
  const jx = 540, top = 660;
  const jg = ctx.createLinearGradient(150, 0, 930, 0);
  jg.addColorStop(0, "#5a241c"); jg.addColorStop(0.45, "#8a3426"); jg.addColorStop(1, "#3a140f");
  ctx.fillStyle = jg;
  ctx.beginPath(); ctx.moveTo(-80, 1960); ctx.lineTo(-60, 1000); ctx.quadraticCurveTo(-20, 840, 200, 800); ctx.quadraticCurveTo(330, 780, 400, top + 30); ctx.lineTo(680, top + 30); ctx.quadraticCurveTo(750, 780, 880, 800); ctx.quadraticCurveTo(1100, 840, 1140, 1000); ctx.lineTo(1160, 1960); ctx.closePath(); ctx.fill();
  // høj krave (stand-up) der rejser sig når lynlåsen lukkes
  const col = mix(0.4, 1, zip);
  ctx.fillStyle = "#6a281e"; ctx.beginPath(); ctx.moveTo(390, top + 40); ctx.lineTo(400, top + 40 - 120 * col); ctx.quadraticCurveTo(540, top - 60 - 120 * col, 680, top + 40 - 120 * col); ctx.lineTo(690, top + 40); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = "rgba(255,190,150,.25)"; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(400, top + 40 - 120 * col); ctx.quadraticCurveTo(540, top - 60 - 120 * col, 680, top + 40 - 120 * col); ctx.stroke();
  // vulster
  ctx.strokeStyle = "rgba(0,0,0,.28)"; ctx.lineWidth = 6;
  for (let i = 0; i < 7; i++) { const y = 940 + i * 150; ctx.beginPath(); ctx.moveTo(130, y + 40); ctx.quadraticCurveTo(540, y + 90, 950, y + 40); ctx.stroke(); }
  ctx.strokeStyle = "rgba(255,200,170,.12)"; ctx.lineWidth = 10;
  for (let i = 0; i < 7; i++) { const y = 900 + i * 150; ctx.beginPath(); ctx.moveTo(200, y + 40); ctx.quadraticCurveTo(540, y + 80, 880, y + 40); ctx.stroke(); }
  // åbning: mørk hættetrøje indenunder, lukkes ovenfra og ned... (lynlåsen går op)
  const zy = mix(1500, top + 80, zip); // lynlåsens position
  ctx.fillStyle = "#1a1c24";
  ctx.beginPath(); ctx.moveTo(jx - 8, 1960); ctx.lineTo(jx - 8, zy + 20); ctx.lineTo(jx - 8 - mix(120, 0, zip) * 0.9, top + 40); ctx.lineTo(jx + 8 + mix(120, 0, zip) * 0.9, top + 40); ctx.lineTo(jx + 8, zy + 20); ctx.lineTo(jx + 8, 1960); ctx.closePath(); ctx.fill();
  // tænder på lynlåsen (lukket del under skyderen)
  ctx.fillStyle = "#c8c2b4";
  for (let y = zy + 30; y < 1960; y += 14) { ctx.fillRect(jx - 7, y, 6, 6); ctx.fillRect(jx + 1, y + 7, 6, 6); }
  // skyder + trækker (blinker i lynet)
  ctx.fillStyle = "#d8d2c4"; ctx.beginPath(); ctx.roundRect(jx - 18, zy, 36, 46, 6); ctx.fill();
  ctx.fillStyle = "#b8b2a4"; ctx.beginPath(); ctx.roundRect(jx - 9, zy + 40, 18, 70, 5); ctx.fill();
  // hånd der griber trækkeren
  ctx.fillStyle = fillGrad(ctx, jx - 60, zy + 60, jx + 80, zy + 160, [[0, "#9a6648"], [1, "#6a4230"]]);
  ctx.beginPath(); ctx.ellipse(jx + 10, zy + 110, 62, 48, -0.3, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(jx - 30, zy + 86, 22, 16, -0.6, 0, 7); ctx.fill();
  ctx.fillStyle = "#3a140f"; ctx.beginPath(); ctx.ellipse(jx + 70, zy + 170, 70, 52, -0.5, 0, 7); ctx.fill(); // ærmet
  // hage (antydet) øverst
  ctx.fillStyle = "#7a5038"; ctx.beginPath(); ctx.ellipse(jx, top - 40 - 90 * mix(0.4, 1, zip) * 0, 120, 70, 0, 0, Math.PI); ctx.fill();
  // rim light fra lynet
  if (flash > 0.02) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = `rgba(200,220,255,${0.8 * flash})`; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(-60, 1000); ctx.quadraticCurveTo(-20, 840, 200, 800); ctx.quadraticCurveTo(330, 780, 400, top + 30); ctx.moveTo(680, top + 30); ctx.quadraticCurveTo(750, 780, 880, 800); ctx.quadraticCurveTo(1100, 840, 1140, 1000); ctx.stroke(); ctx.restore(); }
  // frost kryber ind fra kanterne på "koldt"
  if (cold > 0) {
    const fg = ctx.createRadialGradient(540, 1200, 400 + (1 - cold) * 600, 540, 1200, 1300);
    fg.addColorStop(0, "rgba(220,235,255,0)"); fg.addColorStop(1, `rgba(220,235,255,${0.55 * cold})`);
    ctx.fillStyle = fg; ctx.fillRect(-200, -200, 1500, 2400);
  }
  ctx.restore();
};
export const sceneF: Scene = {
  name: "lynop", from: 18.35, to: 20.15, band: "#8fa3bf", dir: 1, detail: 1.4,
  base: (ctx, t, lt) => { zipperScene(ctx, t, lt); vignette(ctx, 0.5); },
  top: (ctx, t) => {
    flakes(ctx, t, easeOut(lin(t, F_KOLDT - 0.1, F_KOLDT + 0.5)), "#ffffff", 13, 220, 160, 4);
    breath(ctx, 520, 640, t, F_KOLDT, 1.4, -1);
    // gnist på skyderen i lynet
    const flash = t > F_LYN - 0.03 ? Math.exp(-(t - F_LYN) * 5) : 0;
    const zip = easeOut(lin(t, F_LYN - 0.05, F_OP + 0.15));
    const z = 1 + (t - 18.35) * 0.035;
    const zy = 1200 + (mix(1500, 740, zip) + 20 - 1200) * z;
    glow(ctx, 540, zy, 120, "#ffffff", 0.7 * flash + 0.15 * (t > F_OP ? Math.exp(-(t - F_OP) * 4) : 0));
  },
};

// ---------- G: Outside, out–, outside – vejret males om på hvert ord (L9) ----------
const G_O1 = wt(9, "outside");
const G_O2 = wt(9, "out–");
const G_O3 = wt(9, "outside", 1);
const W_SNOW: Weather = { night: 1, rain: 0, sun: 0, snow: 1, warm: 0 };
const W_RAIN: Weather = { night: 0.7, rain: 0.9, sun: 0, snow: 0, warm: 0.15 };
const W_SET: Weather = { night: 0.35, rain: 0, sun: 0, snow: 0, warm: 1 };
const gCam = (t: number) => {
  const k = lin(t, 20.15, 23.65);
  const p: [number, number, number] = [mix(13.5, 11.5, k), 0.7, mix(-9.5, -8.0, k)];
  return new Proj({ p, t: [-2.0, 7.5, 3.5], f: 1350, cx: 540, cy: 1180 });
};
const gStage = (t: number) => {
  // [vejr A, vejr B, k, retning]
  const k1 = ease(lin(t, G_O1 - 0.1, G_O1 + 0.3));
  const k3 = ease(lin(t, G_O3 - 0.1, G_O3 + 0.35));
  if (t < G_O2 - 0.1) return { a: W_SNOW, b: W_RAIN, k: k1, dir: 1 };
  // "out–": stammer – strøget når halvvejs og trækker sig
  if (t < G_O3 - 0.1) { const s = lin(t, G_O2 - 0.1, G_O3 - 0.1); return { a: W_RAIN, b: W_SET, k: Math.sin(s * Math.PI) * 0.45, dir: -1 }; }
  return { a: W_RAIN, b: W_SET, k: k3, dir: -1 };
};
const figOpts = { breathAt: [] as number[] };
export const sceneG: Scene = {
  name: "outside3", from: 20.15, to: 23.65, band: "#e8792e", dir: -1,
  base: (ctx, t) => {
    const pj = gCam(t);
    const st = gStage(t);
    drawCorner(ctx, t, pj, st.a, { clock: 23.1, ...figOpts });
    if (st.k > 0.001) {
      ctx.save(); const pts = brushPath(ctx, st.k, st.dir, 77 + (st.dir > 0 ? 0 : 5)); ctx.clip();
      drawCorner(ctx, t, pj, st.b, { clock: 23.1, ...figOpts }); ctx.restore();
      if (st.k < 0.999) wetEdge(ctx, pts, st.b === W_SET ? "#e8792e" : "#5b6f8f", 0.9);
    }
    vignette(ctx, 0.45);
  },
  top: (ctx, t) => {
    const st = gStage(t);
    const wA = st.a, wB = st.b;
    ctx.save();
    if (st.k > 0.001) { brushPath(ctx, st.k, st.dir, 77 + (st.dir > 0 ? 0 : 5)); ctx.rect(-10, -10, 1100, 1940); ctx.clip("evenodd"); }
    flakes(ctx, t, wA.snow, "#ffffff", 5, 200, 120, 4); rain(ctx, t, wA.rain);
    ctx.restore();
    if (st.k > 0.001) { ctx.save(); brushPath(ctx, st.k, st.dir, 77 + (st.dir > 0 ? 0 : 5)); ctx.clip(); flakes(ctx, t, wB.snow, "#fff", 5, 200, 120, 4); rain(ctx, t, wB.rain); if (wB === W_SET) flakes(ctx, t, 0.6, "#ffd9a0", 19, 60, -15, 2.2); ctx.restore(); }
  },
};

// ---------- H: Varmt eller koldt – diptykon (L10) ----------
const H_VARMT = wt(10, "varmt");
const H_KOLDT = wt(10, "koldt");
const SUMMER: Weather = { night: 0, rain: 0, sun: 1, snow: 0, warm: 1 };
const WINTER: Weather = { night: 0.6, rain: 0, sun: 0, snow: 1, warm: 0 };
const splitX = (t: number) => 540 + Math.sin(t * 1.3) * 10 - easeOut(lin(t, H_KOLDT - 0.05, H_KOLDT + 0.3)) * 60 + easeOut(lin(t, H_VARMT - 0.05, H_VARMT + 0.3)) * 60;
export const sceneH: Scene = {
  name: "varmtkoldt", from: 23.65, to: 25.3, band: "#f4b52e", dir: 1,
  base: (ctx, t, lt) => {
    const pj = cornerCam(t, 0.05 + lt * 0.05);
    const sx = splitX(t);
    ctx.save(); ctx.beginPath(); ctx.rect(-10, -10, sx + 10, 1940); ctx.clip();
    drawCorner(ctx, t, pj, SUMMER, { clock: 14.5 });
    const hv = t > H_VARMT ? Math.exp(-(t - H_VARMT) * 2.5) : 0;
    glow(ctx, 200, 900, 900, "#ff9a3a", 0.5 * hv);
    ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.rect(sx, -10, 1100 - sx, 1940); ctx.clip();
    drawCorner(ctx, t, pj, WINTER, { clock: 22.5 });
    const hk = t > H_KOLDT ? Math.exp(-(t - H_KOLDT) * 2.5) : 0;
    glow(ctx, 880, 900, 900, "#cfe6ff", 0.45 * hk);
    ctx.restore();
    // skillelinje: lodret penselstrøg
    const pts: [number, number][] = []; for (let y = -40; y <= 1960; y += 40) pts.push([sx + Math.sin(y * 0.01) * 6, y]);
    ctx.save(); ctx.translate(0, 0); ctx.scale(1, 1);
    ctx.strokeStyle = "rgba(241,231,210,.9)"; ctx.lineWidth = 16; ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke();
    ctx.strokeStyle = "rgba(0,0,0,.35)"; ctx.lineWidth = 5; ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x + 10, y) : ctx.moveTo(x + 10, y))); ctx.stroke();
    ctx.restore();
    vignette(ctx, 0.45);
  },
  top: (ctx, t) => {
    const sx = splitX(t);
    ctx.save(); ctx.beginPath(); ctx.rect(sx + 30, -10, 1100, 1940); ctx.clip();
    flakes(ctx, t, 0.6 + (t > H_KOLDT ? 0.4 : 0), "#ffffff", 3, 240, 140, 4); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.rect(-10, -10, sx - 30, 1940); ctx.clip();
    flakes(ctx, t, 0.6, "#ffe0a0", 23, 70, -20, 2.4); ctx.restore();
  },
};

// ---------- I: Ja, min bror er udenfor – brødrene bagfra, gaden tænder (L11) ----------
const I_BROR = wt(11, "bror");
const I_UDE = wt(11, "udenfor");
const streetBehind = (ctx: CanvasRenderingContext2D, t: number, lt: number) => {
  const VX = 540, VY = 1080;
  const crane = ease(lin(t, 25.3, 27.4));
  ctx.save(); ctx.translate(0, crane * 90);
  // solnedgangshimmel
  ctx.fillStyle = fillGrad(ctx, 0, -200, 0, VY, [[0, "#2a1f4a"], [0.45, "#7a3a6a"], [0.8, "#e8794a"], [1, "#ffcf7a"]]);
  ctx.fillRect(-100, -300, 1300, VY + 300);
  glow(ctx, VX, VY - 30, 520, "#ffd08a", 0.75);
  ctx.fillStyle = "#fff2cf"; ctx.beginPath(); ctx.arc(VX, VY - 20, 70, 0, 7); ctx.fill();
  clouds(ctx, t, 300, 900, "#f0a070", 0.45, 61, 12, 12);
  // vej + fortove i perspektiv
  ctx.fillStyle = fillGrad(ctx, 0, VY, 0, 2000, [[0, "#6a4a5a"], [1, "#1a141e"]]);
  ctx.beginPath(); ctx.moveTo(VX - 6, VY); ctx.lineTo(VX + 6, VY); ctx.lineTo(1400, 2100); ctx.lineTo(-320, 2100); ctx.closePath(); ctx.fill();
  ctx.fillStyle = "#4a3a4a";
  ctx.beginPath(); ctx.moveTo(VX - 6, VY); ctx.lineTo(-320, 2100); ctx.lineTo(-600, 2100); ctx.lineTo(VX - 14, VY); ctx.fill();
  ctx.beginPath(); ctx.moveTo(VX + 6, VY); ctx.lineTo(1400, 2100); ctx.lineTo(1700, 2100); ctx.lineTo(VX + 14, VY); ctx.fill();
  // facaderækker på begge sider
  for (const sd of [-1, 1]) {
    ctx.fillStyle = sd < 0 ? "#2a1a24" : "#22161e";
    ctx.beginPath(); ctx.moveTo(VX + sd * 14, VY); ctx.lineTo(VX + sd * 14, VY - 60); ctx.lineTo(VX + sd * 1400, 260); ctx.lineTo(VX + sd * 1400, 2100); ctx.closePath(); ctx.fill();
    // vinduer i perspektiv
    for (let i = 0; i < 16; i++) {
      const d = Math.pow(0.82, i); // 1 tæt på, → 0 langt væk
      const x = VX + sd * (14 + 900 * d);
      const wd = 70 * d, ht = 110 * d;
      for (let fl = 0; fl < 4; fl++) {
        const y = VY - (40 + fl * 190) * d - 120 * d;
        const lit = ((i * 7 + fl * 3) % 5) < 2;
        ctx.fillStyle = lit ? rgba(P.cad, 0.75) : "rgba(20,14,24,.9)";
        ctx.fillRect(x - wd / 2, y, wd, ht);
      }
    }
  }
  // gadelamper der tænder én for én mod horisonten på "udenfor"
  for (let i = 0; i < 9; i++) {
    const d = Math.pow(0.78, i);
    for (const sd of [-1, 1]) {
      const x = VX + sd * 700 * d, yb = VY + 900 * d, yt = yb - 900 * d;
      ctx.strokeStyle = "#141018"; ctx.lineWidth = Math.max(2, 12 * d); ctx.beginPath(); ctx.moveTo(x, yb); ctx.lineTo(x, yt); ctx.stroke();
      const on = clamp((t - I_UDE - i * 0.07) / 0.1);
      glow(ctx, x, yt, 160 * d + 20, P.cad, (0.2 + on * 0.6));
      ctx.fillStyle = on > 0.5 ? "#fff2c8" : "#5a4a3a"; ctx.beginPath(); ctx.arc(x, yt, Math.max(3, 14 * d), 0, 7); ctx.fill();
    }
  }
  ctx.restore();
  // brødrene bagfra i forgrunden – armen om skulderen på "bror"
  const arm = easeOut(lin(t, I_BROR - 0.15, I_BROR + 0.3));
  const bob = Math.sin(lt * 5) * 4;
  figure(ctx, 380, 1820 + bob, 760, { back: true, t, coat: "#2a1210", coat2: "#5a241c", rim: "#ffb36b", side: 1, rimA: 0.9 });
  figure(ctx, 700, 1830 - bob, 740, { back: true, t: t + 1, coat: "#141a2a", coat2: "#2c3550", rim: "#ffb36b", side: -1, rimA: 0.9, armUp: 0 });
  // armen om skulderen (fra venstre bror til højre bror)
  if (arm > 0) {
    ctx.save(); ctx.strokeStyle = "#4a1e18"; ctx.lineCap = "round"; ctx.lineWidth = 64;
    ctx.beginPath(); ctx.moveTo(500, 1225); ctx.quadraticCurveTo(560, 1180 - arm * 20, 520 + arm * 220, 1210 - arm * 10); ctx.stroke();
    ctx.strokeStyle = "rgba(255,180,110,.5)"; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(500, 1196); ctx.quadraticCurveTo(560, 1150 - arm * 20, 520 + arm * 220, 1182 - arm * 10); ctx.stroke();
    ctx.restore();
  }
};
export const sceneI: Scene = {
  name: "minbror", from: 25.3, to: 27.4, band: "#e8794a", dir: 1,
  base: (ctx, t, lt) => { streetBehind(ctx, t, lt); vignette(ctx, 0.45); },
  top: (ctx, t) => flakes(ctx, t, 0.7, "#ffd9a0", 41, 80, -10, 2.2),
};

export const HOOK2: Scene[] = [sceneE, sceneF, sceneG, sceneH, sceneI];
void rgba;
