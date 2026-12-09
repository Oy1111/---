// HJØRNET: et hjørnehus i 2-punkts-perspektiv med kiosk, gadeur og lygtepæl. Vejret styres udefra.
import { Proj, V3 } from "../paint/g3";
import { P, glow, clouds, figure, wetReflect, fillGrad, breath } from "../paint/kit";
import { mixc, rgba, clamp, n1 } from "../paint/util";

export type Weather = { night: number; rain: number; sun: number; snow: number; warm: number };

export const skyCol = (w: Weather) => {
  // nat → dag-blæk; varm sol
  let top = w.sun > 0 ? mixc(P.night1, "#3f7fc0", w.sun) : P.night0;
  let hor = w.sun > 0 ? mixc("#2d4a6e", P.sky2, w.sun) : mixc("#2d4a6e", "#3b5f86", w.rain);
  if (w.warm > 0 && w.sun < 0.9) { top = mixc(top, "#4a2f6a", w.warm * 0.7); hor = mixc(hor, "#f08a4a", w.warm * 0.85); }
  if (w.snow > 0) { top = mixc(top, "#2a3550", w.snow * 0.4); hor = mixc(hor, "#8a9ab8", w.snow * 0.5); }
  return [top, hor];
};

export const cornerCam = (t: number, push: number, yaw = 0): Proj => {
  const k = push;
  const p: V3 = [11.5 - k * 7.2 + Math.sin(t * 0.4) * 0.08 + yaw, 1.45 + Math.sin(t * 0.7) * 0.03 - k * 0.35, -12.5 + k * 8.2];
  const tg: V3 = [-1.4 + yaw * 0.4 + k * 1.6, 5.8 - k * 3.4, 1.2 - k * 1.6];
  return new Proj({ p, t: tg, f: 1500, cx: 540, cy: 1060 });
};

const brickWall = (ctx: CanvasRenderingContext2D, pj: Proj, quad: V3[], c1: string, c2: string, light: number) => {
  pj.poly(ctx, quad);
  const a = pj.pt(quad[0]), b = pj.pt(quad[1]);
  ctx.fillStyle = fillGrad(ctx, a[0], a[1], b[0], b[1], [[0, c1], [1, c2]]);
  ctx.fill();
  if (light > 0) { ctx.fillStyle = `rgba(255,190,120,${light})`; ctx.fill(); }
};

export const drawCorner = (ctx: CanvasRenderingContext2D, t: number, pj: Proj, w: Weather, o: { figures?: boolean; t0?: number; breathAt?: number[]; clock?: number; windowLit?: number; tvGlow?: number } = {}) => {
  const [top, hor] = skyCol(w);
  ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1300, [[0, top], [1, hor]]);
  ctx.fillRect(0, 0, 1080, 1920);
  if (w.sun > 0.01) {
    glow(ctx, 960, 760, 1000, P.cadHot, 0.6 * w.sun);
    glow(ctx, 960, 760, 260, "#fff6da", 0.9 * w.sun);
    ctx.fillStyle = `rgba(255,250,230,${w.sun})`; ctx.beginPath(); ctx.arc(960, 760, 62, 0, 7); ctx.fill();
  }
  if (w.night > 0.3) {
    // måne bag skyerne
    glow(ctx, 230, 420, 240, "#cfdcff", 0.25 * w.night * (1 - w.rain * 0.6));
  }
  clouds(ctx, t, 200, 900, w.sun > 0.5 ? "#fff2dc" : "#3a5378", 0.55 + w.rain * 0.3, 11, 16, 10);
  clouds(ctx, t, 420, 1000, w.sun > 0.5 ? "#f6c98a" : "#22324f", 0.6, 12, 12, 16);

  // baggrundsbygninger (fjern plan) til højre og venstre
  const far = (x0: number, z0: number, x1: number, z1: number, h: number, col: string) => {
    pj.poly(ctx, [[x0, 0, z0], [x1, 0, z1], [x1, h, z1], [x0, h, z0]]);
    ctx.fillStyle = col; ctx.fill();
  };
  const farCol = w.sun > 0.5 ? mixc("#5b6f8f", "#b88f6a", w.sun) : mixc("#141d31", "#22304c", w.rain);
  far(14, 26, 30, 26, 16, farCol);
  far(-30, 32, -14, 32, 20, farCol);
  far(10, 40, 34, 40, 26, mixc(farCol, top, 0.3));
  // fjerne lyse vinduer
  if (w.night > 0.2) {
    for (let i = 0; i < 26; i++) {
      const xx = 14 + (i % 6) * 2.6, yy = 2 + Math.floor(i / 6) * 3.2;
      if ((i * 37) % 5 < 2) { const s = pj.pt([xx, yy, 26]); ctx.fillStyle = rgba(P.cad, 0.55 * w.night); ctx.fillRect(s[0] - 5, s[1] - 7, 10, 12); }
    }
  }

  // gade (asfalt) + fortov
  const wet = clamp(w.rain + w.night * 0.3);
  pj.poly(ctx, [[-60, 0, -40], [60, 0, -40], [60, 0, 80], [-60, 0, 80]]);
  ctx.fillStyle = mixc(mixc(P.asph, w.sun > 0.5 ? "#6a6258" : "#2a3145", 0.5 + w.sun * 0.3), "#c8d2e4", w.snow * 0.75);
  ctx.fill();
  // fortov langs begge facader
  pj.poly(ctx, [[-40, 0.12, -2.6], [2.6, 0.12, -2.6], [2.6, 0.12, 40], [0, 0.12, 40], [0, 0.12, 0], [-40, 0.12, 0]]);
  ctx.fillStyle = mixc(mixc("#2e3447", "#9a8f80", w.sun * 0.8), "#e8eef8", w.snow * 0.85); ctx.fill();
  // kantsten
  ctx.strokeStyle = mixc("#56607a", "#d8cdb8", w.sun); ctx.lineWidth = 3;
  ctx.beginPath(); let s0 = pj.pt([-40, 0.12, -2.6]); ctx.moveTo(s0[0], s0[1]); s0 = pj.pt([2.6, 0.12, -2.6]); ctx.lineTo(s0[0], s0[1]); s0 = pj.pt([2.6, 0.12, 40]); ctx.lineTo(s0[0], s0[1]); ctx.stroke();
  // vejstriber (vejkoden)
  ctx.fillStyle = rgba("#e8e2d0", 0.55);
  for (let i = 0; i < 8; i++) { pj.poly(ctx, [[-4 + i * -5, 0.02, -6.3], [-6.4 + i * -5, 0.02, -6.3], [-6.4 + i * -5, 0.02, -6.0], [-4 + i * -5, 0.02, -6.0]]); ctx.fill(); }
  // fodgængerfelt foran hjørnet
  for (let i = 0; i < 7; i++) { pj.poly(ctx, [[3.4 + i * 0.9, 0.02, -2.9], [3.9 + i * 0.9, 0.02, -2.9], [3.9 + i * 0.9, 0.02, -8], [3.4 + i * 0.9, 0.02, -8]]); ctx.fill(); }

  // ---- bygningen ----
  const H = 15.5;
  const night = w.night;
  const bc1 = mixc(P.brick2, P.brick3, w.sun * 0.8 + 0.1), bc2 = mixc("#2a1714", P.brick, w.sun * 0.7 + 0.15);
  // venstre facade (z=0, x fra -24 til 0) – vender mod kameraet/venstre
  brickWall(ctx, pj, [[-24, 0, 0], [0, 0, 0], [0, H, 0], [-24, H, 0]], bc2, bc1, 0);
  // højre facade (x=0, z fra 0 til 24) – i skygge
  brickWall(ctx, pj, [[0, 0, 0], [0, 0, 24], [0, H, 24], [0, H, 0]], mixc(mixc(bc2, "#120c10", 0.35), "#e0904f", w.sun * 0.75), mixc(mixc(bc2, "#000", 0.55), "#b8643a", w.sun * 0.6), 0);
  if (w.sun > 0.05) {
    // venstre facade i kølig skygge
    pj.poly(ctx, [[-24, 0, -0.005], [0, 0, -0.005], [0, H, -0.005], [-24, H, -0.005]]);
    ctx.fillStyle = `rgba(40,50,110,${0.28 * w.sun})`; ctx.fill();
  }
  // hjørnekant (lys)
  const ce0 = pj.pt([0, 0, 0]), ce1 = pj.pt([0, H, 0]);
  ctx.strokeStyle = rgba(w.sun > 0.5 ? "#ffe2b0" : "#8fa3c8", 0.35); ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(ce0[0], ce0[1]); ctx.lineTo(ce1[0], ce1[1]); ctx.stroke();
  // gesims + tag
  pj.poly(ctx, [[-24, H, 0], [0, H, 0], [0.6, H + 0.6, -0.6], [-24, H + 0.6, -0.6]]); ctx.fillStyle = mixc(mixc("#1a1015", "#d9b78a", w.sun * 0.7), "#f2f6ff", w.snow * 0.8); ctx.fill();
  pj.poly(ctx, [[0, H, 0], [0, H, 24], [0.6, H + 0.6, 24], [0.6, H + 0.6, -0.6]]); ctx.fillStyle = mixc("#120b10", "#8a6a50", w.sun * 0.7); ctx.fill();
  // etage-bånd
  for (const yy of [3.9, 7.6, 11.3]) {
    pj.poly(ctx, [[-24, yy, -0.02], [0, yy, -0.02], [0, yy + 0.25, -0.02], [-24, yy + 0.25, -0.02]]); ctx.fillStyle = "rgba(230,200,160,.18)"; ctx.fill();
  }
  // vinduer i etagerne
  const win = (fx: (u: number) => V3, u0: number, u1: number, y0: number, y1: number, lit: number, seed: number, shadowSide: boolean) => {
    const a = fx(u0), b = fx(u1);
    pj.poly(ctx, [[a[0], y0, a[2]], [b[0], y0, b[2]], [b[0], y1, b[2]], [a[0], y1, a[2]]]);
    if (lit > 0.01) {
      const s = pj.pt([(a[0] + b[0]) / 2, (y0 + y1) / 2, (a[2] + b[2]) / 2]);
      const g = ctx.createRadialGradient(s[0], s[1], 0, s[0], s[1], 60);
      g.addColorStop(0, mixc("#2a2030", P.cadHot, lit)); g.addColorStop(1, mixc("#1a1520", P.orange, lit * 0.8));
      ctx.fillStyle = g;
    } else {
      const sa = pj.pt([a[0], y1, a[2]]), sb = pj.pt([b[0], y0, b[2]]);
      ctx.fillStyle = fillGrad(ctx, sa[0], sa[1], sb[0], sb[1], [[0, w.sun > 0.5 ? "#8fb6dc" : shadowSide ? "#0c1220" : "#1d2c4a"], [1, w.sun > 0.5 ? "#3c5a7c" : "#0a0f1a"]]);
    }
    ctx.fill();
    // karm
    ctx.strokeStyle = mixc("#e9dcc4", "#fff", w.sun * 0.5); ctx.globalAlpha = 0.55; ctx.lineWidth = 2.5; ctx.stroke();
    const m0 = pj.pt([(a[0] + b[0]) / 2, y0, (a[2] + b[2]) / 2]), m1 = pj.pt([(a[0] + b[0]) / 2, y1, (a[2] + b[2]) / 2]);
    ctx.beginPath(); ctx.moveTo(m0[0], m0[1]); ctx.lineTo(m1[0], m1[1]); ctx.stroke();
    ctx.globalAlpha = 1;
    if (lit > 0.3) { const s = pj.pt([(a[0] + b[0]) / 2, (y0 + y1) / 2, (a[2] + b[2]) / 2 - 0.1]); glow(ctx, s[0], s[1], 90, P.cad, 0.35 * lit); }
    void seed;
  };
  const L = (u: number): V3 => [u, 0, -0.01];
  const R = (u: number): V3 => [0.01, 0, u];
  const litMap = [0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0];
  let k = 0;
  for (let fl = 0; fl < 3; fl++) {
    const y0 = 4.6 + fl * 3.7, y1 = y0 + 2.2;
    for (let i = 0; i < 6; i++) { const u0 = -1.6 - i * 3.6; const special = fl === 1 && i === 1; win(L, u0 - 1.4, u0, y0, y1, special ? (o.windowLit ?? 1) : litMap[k++ % litMap.length] * night, k, false); }
    for (let i = 0; i < 5; i++) { const u0 = 1.6 + i * 3.6; win(R, u0, u0 + 1.4, y0, y1, litMap[(k++ * 3) % litMap.length] * night * 0.8, k, true); }
  }
  // TV-skær i det særlige vindue (indenfor)
  if ((o.tvGlow ?? 0) > 0) {
    const s = pj.pt([-3.9, 9.4, -0.1]);
    glow(ctx, s[0], s[1], 80, "#7ec8ff", 0.5 * (o.tvGlow ?? 0) * (0.8 + Math.sin(t * 9) * 0.2));
  }

  // ---- stueetagen: kiosk med butiksrude og markise (venstre), port (højre) ----
  const shopLit = 0.55 + night * 0.45;
  pj.poly(ctx, [[-9.5, 0.5, -0.03], [-1.2, 0.5, -0.03], [-1.2, 3.1, -0.03], [-9.5, 3.1, -0.03]]);
  {
    const a = pj.pt([-9.5, 3.1, 0]), b = pj.pt([-1.2, 0.5, 0]);
    ctx.fillStyle = fillGrad(ctx, a[0], a[1], b[0], b[1], [[0, mixc("#5a3a1c", P.cadHot, shopLit)], [1, mixc("#3a2412", P.orange, shopLit)]]);
    ctx.fill();
  }
  // varer i ruden (hylder med farvede flasker/dåser)
  for (let sh = 0; sh < 3; sh++) {
    const yy = 1.0 + sh * 0.7;
    for (let i = 0; i < 22; i++) {
      const xx = -9.1 + i * 0.36;
      const s = pj.pt([xx, yy, 0.15]), s2 = pj.pt([xx + 0.22, yy + 0.42, 0.15]);
      const cols = [P.verm, P.vir, P.cream, P.ultra, P.cad, "#7b3fa0"];
      ctx.fillStyle = rgba(cols[(i * 7 + sh * 3) % cols.length], 0.75);
      ctx.fillRect(s[0], s2[1], s2[0] - s[0], s[1] - s2[1]);
    }
    const a = pj.pt([-9.3, yy - 0.05, 0.1]), b = pj.pt([-1.4, yy - 0.05, 0.1]);
    ctx.strokeStyle = "rgba(60,30,10,.7)"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
  }
  // markise (stribet vermillion/creme)
  for (let i = 0; i < 14; i++) {
    const x0 = -9.8 + i * 0.62, x1 = x0 + 0.62;
    pj.poly(ctx, [[x0, 3.5, 0], [x1, 3.5, 0], [x1, 2.9, -1.3], [x0, 2.9, -1.3]]);
    ctx.fillStyle = i % 2 ? mixc("#5a1c14", P.verm, 0.55 + w.sun * 0.45) : mixc("#6a6050", P.cream, 0.45 + w.sun * 0.55);
    ctx.fill();
  }
  // skilt over markisen
  pj.poly(ctx, [[-9.6, 3.55, -0.05], [-1.0, 3.55, -0.05], [-1.0, 4.25, -0.05], [-9.6, 4.25, -0.05]]);
  ctx.fillStyle = mixc("#0f2a22", P.vir, 0.6); ctx.fill();
  {
    const a = pj.pt([-9.2, 3.9, -0.06]), b = pj.pt([-1.4, 3.9, -0.06]);
    ctx.save(); ctx.translate(a[0], a[1]);
    ctx.transform(1, (b[1] - a[1]) / (b[0] - a[0]), 0, 1, 0, 0);
    ctx.fillStyle = P.cream; ctx.font = `${Math.round(pj.sc([-5, 3.9, 0]) * 0.5)}px Anton`; ctx.textBaseline = "middle";
    ctx.fillText("KIOSK · ÅBENT", 6, 0);
    ctx.restore();
  }
  // lys fra ruden ud på fortovet
  {
    const a = pj.pt([-9.5, 0.12, -0.05]), b = pj.pt([-1.2, 0.12, -0.05]), c = pj.pt([-1.0, 0.12, -2.6]), d = pj.pt([-10.5, 0.12, -2.6]);
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.lineTo(c[0], c[1]); ctx.lineTo(d[0], d[1]); ctx.closePath();
    ctx.fillStyle = fillGrad(ctx, 0, a[1], 0, d[1], [[0, rgba(P.cad, 0.35 * shopLit)], [1, rgba(P.cad, 0.05)]]);
    ctx.fill(); ctx.restore();
    const m = pj.pt([-5.3, 0.12, -1.0]);
    wetReflect(ctx, m[0], m[1], 380, 260 * wet, P.cad, 0.5 * wet, t);
  }
  // port i højre facade
  pj.poly(ctx, [[0.02, 0.12, 3], [0.02, 0.12, 5], [0.02, 3.2, 5], [0.02, 3.2, 3]]); ctx.fillStyle = "#0b0a0e"; ctx.fill();
  const lampOver = pj.pt([0.05, 3.5, 4]); glow(ctx, lampOver[0], lampOver[1], 70, P.cadHot, 0.5 * night);

  // ---- lygtepæl ----
  const lp: V3 = [-13, 0, -2.2];
  const l0 = pj.pt(lp), l1 = pj.pt([lp[0], 5.2, lp[2]]);
  ctx.strokeStyle = "#0e0f14"; ctx.lineWidth = Math.max(3, pj.sc(lp) * 0.16); ctx.beginPath(); ctx.moveTo(l0[0], l0[1]); ctx.lineTo(l1[0], l1[1]); ctx.stroke();
  const lh = pj.pt([lp[0] + 0.6, 5.0, lp[2]]);
  ctx.fillStyle = "#0e0f14"; ctx.beginPath(); ctx.ellipse(lh[0], lh[1], 26, 12, 0, 0, 7); ctx.fill();
  glow(ctx, lh[0], lh[1] + 8, 320, P.cad, 0.45 * night + 0.08);
  glow(ctx, lh[0], lh[1] + 8, 40, "#fff0c8", 0.9 * night + 0.1);
  { const g0 = pj.pt([lp[0] + 0.6, 0.05, lp[2]]); wetReflect(ctx, g0[0], g0[1], 160, 420 * wet, P.cad, 0.6 * wet, t); }

  // ---- gadeur på hjørnet ----
  const cp: V3 = [1.9, 0, -1.6];
  const c0 = pj.pt(cp), c1 = pj.pt([cp[0], 3.3, cp[2]]);
  const cs = pj.sc([cp[0], 3.6, cp[2]]);
  ctx.strokeStyle = "#101318"; ctx.lineWidth = cs * 0.14; ctx.beginPath(); ctx.moveTo(c0[0], c0[1]); ctx.lineTo(c1[0], c1[1]); ctx.stroke();
  const ch = pj.pt([cp[0], 3.75, cp[2]]);
  const R0 = cs * 0.55;
  ctx.fillStyle = "#14171d"; ctx.beginPath(); ctx.arc(ch[0], ch[1], R0 * 1.12, 0, 7); ctx.fill();
  const fg = ctx.createRadialGradient(ch[0] - R0 * 0.3, ch[1] - R0 * 0.3, 0, ch[0], ch[1], R0);
  fg.addColorStop(0, "#fff8e6"); fg.addColorStop(1, mixc("#cdbf9e", "#f3e6c4", night));
  ctx.fillStyle = fg; ctx.beginPath(); ctx.arc(ch[0], ch[1], R0, 0, 7); ctx.fill();
  glow(ctx, ch[0], ch[1], R0 * 2.4, "#fff1c8", 0.35 * night);
  const hour = o.clock ?? 22.25;
  ctx.strokeStyle = "#15161b"; ctx.lineCap = "round";
  for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; ctx.lineWidth = R0 * 0.06; ctx.beginPath(); ctx.moveTo(ch[0] + Math.sin(a) * R0 * 0.8, ch[1] - Math.cos(a) * R0 * 0.8); ctx.lineTo(ch[0] + Math.sin(a) * R0 * 0.92, ch[1] - Math.cos(a) * R0 * 0.92); ctx.stroke(); }
  const ha = ((hour % 12) / 12) * Math.PI * 2, ma = ((hour % 1) * Math.PI * 2);
  ctx.lineWidth = R0 * 0.1; ctx.beginPath(); ctx.moveTo(ch[0], ch[1]); ctx.lineTo(ch[0] + Math.sin(ha) * R0 * 0.5, ch[1] - Math.cos(ha) * R0 * 0.5); ctx.stroke();
  ctx.lineWidth = R0 * 0.07; ctx.beginPath(); ctx.moveTo(ch[0], ch[1]); ctx.lineTo(ch[0] + Math.sin(ma) * R0 * 0.75, ch[1] - Math.cos(ma) * R0 * 0.75); ctx.stroke();
  ctx.lineCap = "butt";

  // varmt modlys ved solnedgang
  if (w.warm > 0.05 && w.sun < 0.9) { glow(ctx, 900, 980, 700, "#ff9a4a", 0.35 * w.warm); }
  // ---- kastede skygger i solskin ----
  if (w.sun > 0.05) {
    ctx.save(); ctx.globalAlpha = 0.45 * w.sun; ctx.fillStyle = "#2a1c2a";
    const sh = (x: number, z: number, h: number, wd: number) => { pj.poly(ctx, [[x - wd, 0.13, z], [x + wd, 0.13, z], [x + wd - h * 0.9, 0.13, z - h * 0.5], [x - wd - h * 0.9, 0.13, z - h * 0.5]]); ctx.fill(); };
    sh(0.9, -1.0, 1.8, 0.3); sh(1.8, -0.35, 1.8, 0.3); sh(1.9, -1.6, 3.8, 0.06);
    ctx.restore();
  }
  // ---- brødrene på hjørnet ----
  if (o.figures !== false) {
    const f1 = pj.pt([0.9, 0.12, -1.0]), f2 = pj.pt([1.8, 0.12, -0.35]);
    const s1 = pj.sc([0.9, 0.9, -1.0]) * 1.85, s2 = pj.sc([1.8, 0.9, -0.35]) * 1.8;
    figure(ctx, f2[0], f2[1], s2, { t, coat: "#1d2436", coat2: "#323d5c", rim: P.cad, side: -1, rimA: 0.8, turn: -0.5 });
    figure(ctx, f1[0], f1[1], s1, { t: t + 1, coat: "#3a1d1a", coat2: "#6a2c22", rim: P.cadHot, side: -1, rimA: 0.9, turn: 0.4 });
    for (const bt of o.breathAt ?? []) {
      breath(ctx, f1[0] + s1 * 0.05, f1[1] - s1 * 0.88, t, bt, s1 / 260, 1);
    }
    void n1;
  }
};
