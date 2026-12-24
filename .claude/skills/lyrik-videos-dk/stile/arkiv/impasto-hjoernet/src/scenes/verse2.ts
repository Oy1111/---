// Vers-scener O–U (kage → creme → magiske ord → 20-pak → flyvespark → maraton → Jamaica + outro-verden).
import { Scene } from "./types";
import { glow, P, vignette, fillGrad, figure, flakes, rain, clouds } from "../paint/kit";
import { wt } from "../data/timing";
import { clamp, ease, easeOut, easeIn, lin, mix, mixc, rgba, backOut } from "../paint/util";
import { rng } from "../paint/engine";
import { star } from "./verse";
import { Proj } from "../paint/g3";

type C2 = CanvasRenderingContext2D;
const ell = (ctx: C2, x: number, y: number, rx: number, ry: number) => { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); };

// ---------- O: Hun får ikk' et styk af kagen, kun ren glasur (L17) ----------
const O_KAGE = wt(17, "kagen");
const O_GLAS = wt(17, "glasur");
const CK = { cx: 540, cy: 1080, rx: 280, ry: 66, h: 300 };
const A1 = 0.9, A2 = 1.78; // kilen der skæres ud (forfra, lidt mod højre)
const rimPt = (a: number, dy = 0): [number, number] => [CK.cx + CK.rx * Math.cos(a), CK.cy + CK.ry * Math.sin(a) + dy];
const LAYERS: [number, number, string][] = [[0, 0.1, "#f6e4dc"], [0.1, 0.34, "#e2b878"], [0.34, 0.42, "#fff4e4"], [0.42, 0.46, "#b8323a"], [0.46, 0.7, "#e2b878"], [0.7, 0.78, "#fff4e4"], [0.78, 1, "#d9a868"]];
const cutFace = (ctx: C2, a: number, shade: number) => {
  const [px, py] = rimPt(a);
  for (const [f0, f1, col] of LAYERS) {
    ctx.beginPath();
    ctx.moveTo(CK.cx, CK.cy + f0 * CK.h); ctx.lineTo(px, py + f0 * CK.h); ctx.lineTo(px, py + f1 * CK.h); ctx.lineTo(CK.cx, CK.cy + f1 * CK.h); ctx.closePath();
    ctx.fillStyle = mixc(col, "#2a1010", shade); ctx.fill();
  }
};
export const sceneO: Scene = {
  name: "kagen", from: 42.7, to: 44.95, band: "#f6e4dc", dir: 1, detail: 1.35,
  base: (ctx, t, lt) => {
    const z = 1.03 + lt * 0.045;
    ctx.save(); ctx.translate(540, 1250); ctx.scale(z, z); ctx.translate(-540 - lt * 12, -1250);
    // væg: bordeaux/creme striber (konditori)
    ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1500, [[0, "#1c0a10"], [0.6, "#3a1420"], [1, "#24090f"]]); ctx.fillRect(-200, -200, 1480, 2400);
    for (let x = -200; x < 1300; x += 130) { ctx.fillStyle = "rgba(241,231,210,.07)"; ctx.fillRect(x, -200, 62, 1700); }
    // pendel-lampe (messing) med lyskegle
    ctx.strokeStyle = "#0a0508"; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(540, -50); ctx.lineTo(540, 640); ctx.stroke();
    ctx.fillStyle = fillGrad(ctx, 420, 0, 660, 0, [[0, "#5a3a10"], [0.45, "#e8c060"], [1, "#4a2a08"]]);
    ctx.beginPath(); ctx.moveTo(500, 640); ctx.quadraticCurveTo(540, 600, 580, 640); ctx.lineTo(650, 720); ctx.lineTo(430, 720); ctx.closePath(); ctx.fill();
    glow(ctx, 540, 730, 120, "#fff2c8", 0.9);
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    ctx.fillStyle = fillGrad(ctx, 0, 720, 0, 1450, [[0, "rgba(255,225,170,.28)"], [1, "rgba(255,225,170,0)"]]);
    ctx.beginPath(); ctx.moveTo(450, 720); ctx.lineTo(630, 720); ctx.lineTo(940, 1450); ctx.lineTo(140, 1450); ctx.fill(); ctx.restore();
    // marmorbord
    ctx.fillStyle = fillGrad(ctx, 0, 1430, 0, 1920, [[0, "#d9cfc0"], [1, "#8a8070"]]); ctx.fillRect(-200, 1430, 1480, 700);
    ctx.strokeStyle = "rgba(90,80,70,.35)"; ctx.lineWidth = 3;
    for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.moveTo(-100, 1480 + i * 80); ctx.bezierCurveTo(200, 1450 + i * 90, 600, 1560 + i * 60, 1200, 1500 + i * 85); ctx.stroke(); }
    // kagefad på fod
    ctx.fillStyle = "rgba(0,0,0,.35)"; ell(ctx, 540, 1520, 250, 40); ctx.fill();
    ctx.fillStyle = fillGrad(ctx, 480, 0, 600, 0, [[0, "#b8b0a0"], [0.5, "#fffaf0"], [1, "#9a9284"]]); ctx.fillRect(505, 1400, 70, 110);
    ell(ctx, 540, 1510, 150, 30); ctx.fill();
    ctx.fillStyle = fillGrad(ctx, 0, 1360, 0, 1420, [[0, "#fffaf2"], [1, "#c8c0b4"]]); ell(ctx, 540, 1392, 360, 72); ctx.fill();
    ctx.fillStyle = "#e9e2d6"; ell(ctx, 540, 1384, 340, 62); ctx.fill();
    // ---- kagen ----
    const sl = lin(t, O_KAGE - 0.12, O_KAGE + 0.5); // stykket glider ud
    const cutLine = lin(t, O_KAGE - 0.45, O_KAGE - 0.2);
    const { cx, cy, rx, ry, h } = CK;
    // side (cylinder)
    ctx.fillStyle = fillGrad(ctx, cx - rx, 0, cx + rx, 0, [[0, "#b88a80"], [0.45, "#f6e0d8"], [0.7, "#f0d0c6"], [1, "#9a6a62"]]);
    ctx.beginPath(); ctx.moveTo(cx - rx, cy); ctx.lineTo(cx - rx, cy + h); ctx.ellipse(cx, cy + h, rx, ry, 0, Math.PI, 0, true); ctx.lineTo(cx + rx, cy); ctx.closePath(); ctx.fill();
    // sprøjte-kant forneden
    for (let i = 0; i <= 18; i++) { const a = (i / 18) * Math.PI; const [x, y] = [cx + rx * Math.cos(a), cy + h + ry * Math.sin(a)]; ctx.fillStyle = "#fff4ec"; ell(ctx, x, y - 6, 20, 13); ctx.fill(); }
    if (sl > 0) {
      // hul: fadet ses, så de to snitflader
      const [p1x, p1y] = rimPt(A1), [p2x, p2y] = rimPt(A2);
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(p1x, p1y); ctx.lineTo(p1x, p1y + h); ctx.ellipse(cx, cy + h, rx, ry, 0, A1, A2); ctx.lineTo(p2x, p2y); ctx.closePath();
      ctx.fillStyle = "#e9e2d6"; ctx.fill();
      cutFace(ctx, A1, 0.18); cutFace(ctx, A2, 0.05);
    }
    // top
    ctx.fillStyle = fillGrad(ctx, 0, cy - ry, 0, cy + ry, [[0, "#fff6f0"], [1, "#efcfc4"]]);
    ctx.beginPath();
    if (sl > 0) { ctx.moveTo(cx, cy); ctx.lineTo(...rimPt(A1)); ctx.ellipse(cx, cy, rx, ry, 0, A1, A2 - Math.PI * 2, true); ctx.closePath(); }
    else ell(ctx, cx, cy, rx, ry);
    ctx.fill();
    // snit-linjer før stykket tages
    if (cutLine > 0 && sl <= 0) { ctx.strokeStyle = "rgba(120,60,50,.7)"; ctx.lineWidth = 4; for (const a of [A1, A2]) { const [x, y] = rimPt(a); ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(mix(cx, x, cutLine), mix(cy, y, cutLine)); ctx.stroke(); } }
    // glasur: hældes ned fra oven og løber ud over kanten
    const gl = lin(t, O_GLAS - 0.35, O_GLAS + 0.5);
    if (gl > 0) {
      const sp = easeOut(lin(t, O_GLAS - 0.2, O_GLAS + 0.3));
      ctx.save();
      ctx.beginPath(); if (sl > 0) { ctx.moveTo(cx, cy); ctx.lineTo(...rimPt(A1)); ctx.ellipse(cx, cy, rx, ry, 0, A1, A2 - Math.PI * 2, true); ctx.closePath(); } else ell(ctx, cx, cy, rx, ry);
      ctx.clip();
      ctx.fillStyle = "#fffdf8"; ell(ctx, cx - 30, cy - 4, rx * 1.1 * sp, ry * 1.1 * sp); ctx.fill();
      ctx.restore();
      // dryp ned ad siden (ikke i det udskårne hul)
      const r = rng(41);
      for (let i = 0; i < 16; i++) {
        const a = 0.08 + (i / 15) * (Math.PI - 0.16);
        if (sl > 0 && a > A1 - 0.05 && a < A2 + 0.05) continue;
        const [x, y] = rimPt(a);
        const len = h * (0.18 + r() * 0.55) * easeOut(clamp((sp - 0.35 - r() * 0.2) / 0.6));
        if (len <= 1) continue;
        ctx.fillStyle = "#fffdf8"; ctx.beginPath(); ctx.roundRect(x - 13, y - 4, 26, len, 13); ctx.fill();
        ell(ctx, x, y + len - 6, 15, 15); ctx.fill();
        ctx.fillStyle = "rgba(255,255,255,.9)"; ctx.fillRect(x - 6, y + 4, 5, len * 0.6);
      }
      // strålen fra oven
      const st = clamp(1 - lin(t, O_GLAS + 0.35, O_GLAS + 0.7));
      if (st > 0) { ctx.fillStyle = "#fffdf8"; ctx.fillRect(cx - 30 - 16 * st, 600, 32 * st, cy - 600); ctx.fillStyle = "rgba(255,255,255,.9)"; ctx.fillRect(cx - 38, 600, 6 * st, cy - 600); }
    }
    // pynt: bær langs kanten (bag hullet springes over)
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2 + 0.2;
      if (sl > 0 && a % (Math.PI * 2) > A1 - 0.1 && a % (Math.PI * 2) < A2 + 0.1) continue;
      const [x, y] = rimPt(a, -16); const front = Math.sin(a) > 0;
      ctx.fillStyle = fillGrad(ctx, x - 16, y - 16, x + 16, y + 16, [[0, "#ff6a6a"], [1, "#7a0a16"]]); ell(ctx, x, y, 18, 18); ctx.fill();
      ctx.fillStyle = "rgba(255,255,255,.8)"; ell(ctx, x - 6, y - 7, 5, 4); ctx.fill();
      void front;
    }
    // stykket der glider ud mod højre (en anden får det)
    if (sl > 0 && sl < 1) {
      const k = easeIn(sl);
      ctx.save(); ctx.globalAlpha = 1 - k * 0.3; ctx.translate(k * 760, 80 * k);
      const [p1x, p1y] = rimPt(A1), [p2x, p2y] = rimPt(A2);
      ctx.fillStyle = "#f0d0c6"; ctx.beginPath(); ctx.moveTo(p1x, p1y); ctx.ellipse(cx, cy, rx, ry, 0, A1, A2); ctx.lineTo(p2x, p2y + h); ctx.ellipse(cx, cy + h, rx, ry, 0, A2, A1, true); ctx.closePath(); ctx.fill();
      cutFace(ctx, A2, 0.0);
      ctx.fillStyle = "#fff6f0"; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(p1x, p1y); ctx.ellipse(cx, cy, rx, ry, 0, A1, A2); ctx.closePath(); ctx.fill();
      ctx.restore();
    }
    // forgrund: hendes tomme dessert-tallerken med gaffel
    ctx.fillStyle = "rgba(0,0,0,.3)"; ell(ctx, 250, 1790, 230, 50); ctx.fill();
    ctx.fillStyle = fillGrad(ctx, 0, 1700, 0, 1800, [[0, "#ffffff"], [1, "#cfc8bc"]]); ell(ctx, 240, 1760, 230, 62); ctx.fill();
    ctx.strokeStyle = "rgba(200,160,80,.8)"; ctx.lineWidth = 4; ell(ctx, 240, 1760, 200, 52); ctx.stroke();
    ctx.fillStyle = "#c8a050"; ctx.save(); ctx.translate(250, 1745); ctx.rotate(-0.25); ctx.fillRect(-150, -6, 230, 12); for (let i = 0; i < 4; i++) ctx.fillRect(80, -14 + i * 8, 60, 4); ctx.restore();
    for (let i = 0; i < 5; i++) { ctx.fillStyle = "#d9a868"; ell(ctx, 180 + i * 37, 1772 + (i % 2) * 8, 5, 4); ctx.fill(); }
    ctx.restore();
    vignette(ctx, 0.55);
  },
  top: (ctx, t) => {
    // sukker-støv i lyskeglen + glans på glasuren
    const r = rng(9);
    for (let i = 0; i < 40; i++) { const x = 200 + r() * 680, y = 760 + ((r() * 700 + t * 30 * (0.5 + r())) % 700); ctx.fillStyle = `rgba(255,240,210,${0.25 + r() * 0.4})`; ell(ctx, x + Math.sin(t + i) * 10, y, 2 + r() * 2.5, 2 + r() * 2.5); ctx.fill(); }
    const g = t - O_GLAS;
    if (g > 0.2) star(ctx, 470, 1060, 50, Math.exp(-(g - 0.2) * 2.5) * 0.9);
  },
};

// ---------- P: På hendes ansigt, som den creme, hun bruger (L18) ----------
const P_ANS = wt(18, "ansigt");
const P_CREME = wt(18, "creme");
const BULBS: [number, number][] = [
  ...[0, 1, 2, 3, 4, 5].map((i) => [235 + i * 122, 650] as [number, number]),
  ...[0, 1, 2, 3, 4, 5].map((i) => [175, 770 + i * 125] as [number, number]),
  ...[0, 1, 2, 3, 4, 5].map((i) => [905, 770 + i * 125] as [number, number]),
];
const profile = (ctx: C2, lit: number, cream: number, t: number) => {
  // lokal: hovedets centrum (0,0), kigger mod højre
  const skin = fillGrad(ctx, -120, 0, 140, 0, [[0, mixc("#120a0e", "#5a3424", lit)], [0.6, mixc("#1a0e12", "#a8694a", lit)], [1, mixc("#24141a", "#d49a72", lit)]]);
  // hår bagved
  ctx.fillStyle = mixc("#0c070a", "#2a1610", lit);
  const sw = Math.sin(t * 1.7) * 6;
  ctx.beginPath(); ctx.moveTo(-10, -190); ctx.bezierCurveTo(-150, -205, -240, -80, -222, 60); ctx.bezierCurveTo(-205, 200, -245 + sw, 330, -185 + sw, 470); ctx.lineTo(-40, 470); ctx.bezierCurveTo(-60, 300, -40, 150, -20, 60); ctx.closePath(); ctx.fill();
  // hud: hoved, hals, skuldre
  ctx.fillStyle = skin;
  ctx.beginPath();
  ctx.moveTo(10, -185);
  ctx.bezierCurveTo(70, -170, 95, -110, 100, -60);
  ctx.bezierCurveTo(102, -45, 95, -38, 98, -30);
  ctx.lineTo(135, 25);
  ctx.bezierCurveTo(140, 35, 132, 45, 118, 46);
  ctx.lineTo(108, 50);
  ctx.bezierCurveTo(116, 56, 118, 64, 112, 68);
  ctx.bezierCurveTo(108, 71, 106, 72, 110, 76);
  ctx.bezierCurveTo(116, 82, 112, 92, 100, 94);
  ctx.bezierCurveTo(98, 100, 100, 108, 104, 118);
  ctx.bezierCurveTo(106, 140, 80, 158, 55, 160);
  ctx.bezierCurveTo(45, 175, 42, 250, 45, 300);
  ctx.bezierCurveTo(80, 330, 140, 370, 170, 470);
  ctx.lineTo(-200, 470);
  ctx.bezierCurveTo(-180, 380, -120, 320, -80, 290);
  ctx.bezierCurveTo(-75, 220, -75, 180, -70, 150);
  ctx.bezierCurveTo(-150, 60, -150, -150, 10, -185);
  ctx.closePath(); ctx.fill();
  // top-strop (creme)
  ctx.strokeStyle = mixc("#3a3028", "#f1e7d2", lit); ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(20, 340); ctx.lineTo(-10, 470); ctx.stroke();
  // øre + creole
  ctx.fillStyle = skin; ctx.beginPath(); ctx.ellipse(-12, 55, 20, 38, 0.15, 0, 7); ctx.fill();
  ctx.strokeStyle = mixc("#5a4010", "#f0cc6a", 0.4 + lit * 0.6); ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(-10, 122, 26, 0, 7); ctx.stroke();
  // hår foran (tucked bag øret, volumen på toppen)
  ctx.fillStyle = mixc("#0e080b", "#3a2016", lit);
  ctx.beginPath(); ctx.moveTo(30, -182); ctx.bezierCurveTo(60, -205, 30, -245, -50, -242); ctx.bezierCurveTo(-180, -236, -242, -100, -222, 60);
  ctx.bezierCurveTo(-208, 200, -248 + sw, 330, -188 + sw, 470); ctx.lineTo(-70, 470); ctx.bezierCurveTo(-80, 380, -50, 300, -55, 200);
  ctx.bezierCurveTo(-60, 120, -45, 20, -40, -40); ctx.bezierCurveTo(-30, -110, -5, -150, 30, -182); ctx.closePath(); ctx.fill();
  // hårglans
  ctx.strokeStyle = rgba("#ffcf9a", 0.15 + lit * 0.45); ctx.lineWidth = 6;
  for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(-10 - i * 30, -225 + i * 6); ctx.bezierCurveTo(-120 - i * 20, -200, -190 - i * 6, -60, -180 - i * 10 + sw, 120 + i * 40); ctx.stroke(); }
  // øje, bryn, vipper
  ctx.fillStyle = "#1a0e0a"; ctx.beginPath(); ctx.moveTo(60, -22); ctx.quadraticCurveTo(72, -31, 85, -21); ctx.quadraticCurveTo(72, -14, 60, -22); ctx.fill();
  ctx.strokeStyle = "#140a08"; ctx.lineWidth = 3; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(72 + i * 4, -27); ctx.lineTo(80 + i * 6, -38 + i); ctx.stroke(); }
  ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(52, -50); ctx.quadraticCurveTo(74, -60, 94, -47); ctx.stroke();
  // læber med glans (glansen sidder INDE i underlæben)
  ctx.fillStyle = mixc("#3a0e14", "#a8323e", lit);
  ctx.beginPath(); ctx.moveTo(104, 52); ctx.bezierCurveTo(114, 55, 117, 63, 112, 68); ctx.bezierCurveTo(108, 71, 106, 72, 110, 76); ctx.bezierCurveTo(116, 82, 112, 92, 100, 94); ctx.bezierCurveTo(96, 86, 96, 60, 104, 52); ctx.closePath(); ctx.fill();
  ctx.fillStyle = rgba("#ffffff", 0.25 + lit * 0.6); ctx.beginPath(); ctx.ellipse(106, 84, 4, 2.5, -0.4, 0, 7); ctx.fill();
  // rim light langs profilen
  ctx.strokeStyle = rgba("#ffd9a8", 0.35 + lit * 0.4); ctx.lineWidth = 4;
  ctx.beginPath(); ctx.moveTo(10, -185); ctx.bezierCurveTo(70, -170, 95, -110, 100, -60); ctx.bezierCurveTo(102, -45, 95, -38, 98, -30); ctx.lineTo(135, 25); ctx.stroke();
  // creme-klat på kinden på "creme"
  if (cream > 0) {
    ctx.strokeStyle = rgba("#fffaf0", 0.95); ctx.lineCap = "round"; ctx.lineWidth = 12;
    ctx.beginPath(); ctx.moveTo(30, 8); ctx.quadraticCurveTo(48, -4, 30 + 38 * cream, 14 - 8 * cream); ctx.stroke(); ctx.lineCap = "butt";
  }
};
export const sceneP: Scene = {
  name: "creme", from: 44.95, to: 46.5, band: "#f4b52e", dir: -1, detail: 1.6,
  base: (ctx, t, lt) => {
    const z = 1.0 + lt * 0.05;
    ctx.save(); ctx.translate(540, 1150); ctx.scale(z, z); ctx.translate(-540 + lt * 10, -1150);
    ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1920, [[0, "#140c12"], [0.5, "#261620"], [1, "#120a0e"]]); ctx.fillRect(-200, -200, 1480, 2400);
    // tapet-mønster (diskret)
    ctx.strokeStyle = "rgba(232,192,96,.06)"; ctx.lineWidth = 2; for (let y = -100; y < 2000; y += 90) for (let x = -100; x < 1200; x += 90) { ctx.beginPath(); ctx.arc(x + ((y / 90) % 2) * 45, y, 22, 0, 7); ctx.stroke(); }
    const lit = easeOut(lin(t, P_ANS - 0.15, P_ANS + 0.35));
    // spejl-ramme
    ctx.fillStyle = fillGrad(ctx, 150, 0, 930, 0, [[0, "#4a300c"], [0.5, "#c8a050"], [1, "#3a2408"]]);
    ctx.beginPath(); ctx.roundRect(140, 610, 800, 880, 30); ctx.fill();
    // spejlglas + refleksion
    ctx.save(); ctx.beginPath(); ctx.roundRect(210, 690, 660, 740, 12); ctx.clip();
    ctx.fillStyle = fillGrad(ctx, 0, 690, 0, 1430, [[0, mixc("#0e1018", "#3a2830", lit)], [1, mixc("#080a10", "#1e1418", lit)]]); ctx.fillRect(210, 690, 660, 740);
    glow(ctx, 760, 1000, 500, "#ffcf9a", 0.25 * lit);
    ctx.save(); ctx.translate(480, 1070); ctx.scale(1.5, 1.5);
    profile(ctx, lit, easeOut(lin(t, P_CREME + 0.05, P_CREME + 0.35)), t);
    ctx.restore();
    // spejl-glans
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = "rgba(255,255,255,.05)"; ctx.beginPath(); ctx.moveTo(230, 690); ctx.lineTo(380, 690); ctx.lineTo(210, 1100); ctx.lineTo(210, 900); ctx.fill(); ctx.restore();
    ctx.restore();
    // pærer rundt om spejlet: tænder én efter én på "ansigt"
    BULBS.forEach(([x, y], i) => {
      const on = easeOut(clamp((t - P_ANS + 0.12 - (i % 6) * 0.03 - Math.floor(i / 6) * 0.015) / 0.1));
      const fl = i === 9 ? 0.75 + 0.25 * Math.sin(t * 37) : 1;
      ctx.fillStyle = mixc("#4a3a2c", "#fff4d0", on * fl); ell(ctx, x, y, 24, 24); ctx.fill();
      ctx.fillStyle = rgba("#ffffff", 0.3 + on * 0.6); ell(ctx, x - 7, y - 8, 7, 6); ctx.fill();
      if (on > 0) glow(ctx, x, y, 90, "#ffe2a8", 0.45 * on * fl);
    });
    // bord
    ctx.fillStyle = fillGrad(ctx, 0, 1480, 0, 1920, [[0, "#5a3420"], [1, "#24120a"]]); ctx.fillRect(-200, 1480, 1480, 600);
    ctx.fillStyle = "rgba(255,210,150,.18)"; ctx.fillRect(-200, 1480, 1480, 10);
    glow(ctx, 540, 1520, 500, "#ffcf9a", 0.18 * lit);
    // parfumeflaske (umærket)
    ctx.fillStyle = "rgba(0,0,0,.35)"; ell(ctx, 300, 1700, 110, 22); ctx.fill();
    ctx.fillStyle = fillGrad(ctx, 210, 0, 390, 0, [[0, "rgba(200,120,140,.75)"], [0.5, "rgba(255,210,220,.85)"], [1, "rgba(150,70,90,.75)"]]);
    ctx.beginPath(); ctx.roundRect(215, 1520, 170, 180, 24); ctx.fill();
    ctx.fillStyle = "#e8c060"; ctx.fillRect(270, 1470, 60, 52); ctx.fillStyle = "rgba(255,255,255,.6)"; ctx.fillRect(232, 1540, 14, 130);
    // creme-krukke: låget løftes på "creme", cremen topper op
    const cr = lin(t, P_CREME - 0.1, P_CREME + 0.4);
    const jx = 740, jy = 1600;
    ctx.fillStyle = "rgba(0,0,0,.4)"; ell(ctx, jx, jy + 115, 150, 26); ctx.fill();
    ctx.fillStyle = fillGrad(ctx, jx - 140, 0, jx + 140, 0, [[0, "#b8b0a8"], [0.5, "#fffaf2"], [1, "#9a928a"]]);
    ctx.beginPath(); ctx.moveTo(jx - 140, jy); ctx.lineTo(jx - 140, jy + 110); ctx.ellipse(jx, jy + 110, 140, 26, 0, Math.PI, 0, true); ctx.lineTo(jx + 140, jy); ctx.closePath(); ctx.fill();
    ctx.fillStyle = "#2a1a1a"; ctx.font = "italic 700 40px Playfair"; ctx.textAlign = "center"; ctx.fillText("crème", jx, jy + 78); ctx.textAlign = "left";
    ctx.fillStyle = "#f6efe4"; ell(ctx, jx, jy, 140, 26); ctx.fill();
    if (cr > 0) {
      const pk = backOut(clamp(cr * 1.4));
      ctx.fillStyle = "#fffdf8"; ctx.beginPath(); ctx.moveTo(jx - 110, jy); ctx.bezierCurveTo(jx - 80, jy - 60 * pk, jx - 10, jy - 40 * pk, jx + 5, jy - 110 * pk); ctx.bezierCurveTo(jx + 20, jy - 50 * pk, jx + 90, jy - 50 * pk, jx + 110, jy); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = "rgba(220,205,190,.9)"; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(jx - 60, jy - 20 * pk); ctx.quadraticCurveTo(jx, jy - 50 * pk, jx + 50, jy - 25 * pk); ctx.stroke();
    }
    // låg (guld) – løftes og vippes
    const lid = easeOut(cr);
    ctx.save(); ctx.translate(jx + lid * 170, jy - 18 - lid * 150); ctx.rotate(lid * 0.6);
    ctx.fillStyle = fillGrad(ctx, -146, 0, 146, 0, [[0, "#6a4a10"], [0.5, "#f0cc6a"], [1, "#5a3a08"]]);
    ctx.beginPath(); ctx.moveTo(-146, 0); ctx.lineTo(-146, 30); ctx.ellipse(0, 30, 146, 28, 0, Math.PI, 0, true); ctx.lineTo(146, 0); ctx.closePath(); ctx.fill();
    ctx.fillStyle = "#f6d88a"; ell(ctx, 0, 0, 146, 28); ctx.fill();
    ctx.restore();
    ctx.restore();
    vignette(ctx, 0.5);
  },
  top: (ctx, t) => {
    const lit = lin(t, P_ANS, P_ANS + 0.4);
    const r = rng(17);
    for (let i = 0; i < 30; i++) { const x = 220 + r() * 640, y = 700 + ((r() * 700 - t * 20 * (0.5 + r())) % 700 + 700) % 700; ctx.fillStyle = `rgba(255,230,190,${(0.15 + r() * 0.35) * lit})`; ell(ctx, x, y, 2 + r() * 2, 2 + r() * 2); ctx.fill(); }
    const c = t - P_CREME;
    if (c > 0.15) star(ctx, 745, 1500, 46, Math.exp(-(c - 0.15) * 2.5) * 0.8);
  },
};

// ---------- Q: Siger ikk' andet, end to magisk' ord – kasseapparatet (L19) ----------
const Q_TO = wt(19, "to");
const Q_MAG = wt(19, "magisk'");
const Q_ORD = wt(19, "ord");
export const sceneQ: Scene = {
  name: "magisk", from: 46.5, to: 48.6, band: "#e8c060", dir: 1, detail: 1.4,
  base: (ctx, t, lt) => {
    const z = 1.02 + lt * 0.05;
    ctx.save(); ctx.translate(540, 1250); ctx.scale(z, z); ctx.translate(-540, -1250);
    // bordeaux fløjlsvæg + guldlister (Maison Lumière indefra)
    ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1500, [[0, "#1a060c"], [1, "#3a0e18"]]); ctx.fillRect(-200, -200, 1480, 2400);
    for (let x = -160; x < 1300; x += 54) { ctx.fillStyle = "rgba(140,40,60,.18)"; ctx.fillRect(x, -200, 22, 1700); }
    // fløjlsgardiner i siderne + spot ovenfra
    for (const sd of [-1, 1]) for (let i = 0; i < 6; i++) {
      const x0 = sd < 0 ? -40 + i * 34 : 1120 - i * 34;
      ctx.fillStyle = fillGrad(ctx, x0 - 20, 0, x0 + 20, 0, [[0, "#2a0610"], [0.5, i % 2 ? "#8a1e30" : "#6a1424"], [1, "#2a0610"]]);
      ctx.beginPath(); ctx.moveTo(x0 - 24, 620); ctx.quadraticCurveTo(x0 + sd * 30, 1100, x0 - 24 + sd * (40 + i * 8), 1600); ctx.lineTo(x0 + 24 + sd * (40 + i * 8), 1600); ctx.quadraticCurveTo(x0 + sd * 30 + 48, 1100, x0 + 24, 620); ctx.fill();
    }
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    ctx.fillStyle = fillGrad(ctx, 0, 620, 0, 1600, [[0, "rgba(255,225,170,.22)"], [1, "rgba(255,225,170,0)"]]);
    ctx.beginPath(); ctx.moveTo(470, 620); ctx.lineTo(610, 620); ctx.lineTo(900, 1600); ctx.lineTo(180, 1600); ctx.fill(); ctx.restore();
    const mg = lin(t, Q_MAG - 0.1, Q_MAG + 1.2);
    glow(ctx, 540, 1000, 700, "#ffcf80", 0.2 + 0.35 * Math.sin(mg * Math.PI));
    // disk (marmor)
    ctx.fillStyle = fillGrad(ctx, 0, 1560, 0, 1920, [[0, "#e6ddd0"], [1, "#8a8070"]]); ctx.fillRect(-200, 1560, 1480, 600);
    ctx.fillStyle = "rgba(0,0,0,.4)"; ell(ctx, 540, 1580, 420, 40); ctx.fill();
    // kasseapparat (messing)
    const brass = (x0: number, x1: number) => fillGrad(ctx, x0, 0, x1, 0, [[0, "#5a3a10"], [0.3, "#c89a48"], [0.55, "#f6d88a"], [1, "#4a2c08"]]);
    // underdel + skuffe
    const dr = easeOut(lin(t, Q_ORD - 0.05, Q_ORD + 0.25));
    ctx.fillStyle = brass(200, 880); ctx.beginPath(); ctx.roundRect(200, 1400, 680, 170, 14); ctx.fill();
    if (dr > 0) {
      // skuffen glider frem: guldlys strømmer op
      ctx.save(); ctx.globalCompositeOperation = "lighter";
      ctx.fillStyle = fillGrad(ctx, 0, 900, 0, 1560, [[0, "rgba(255,220,140,0)"], [1, `rgba(255,220,140,${0.6 * dr})`]]);
      ctx.beginPath(); ctx.moveTo(250, 1560); ctx.lineTo(830, 1560); ctx.lineTo(1000, 800); ctx.lineTo(80, 800); ctx.fill(); ctx.restore();
      ctx.fillStyle = "#1a0e06"; ctx.fillRect(230, 1500, 620, 70 + dr * 40);
      for (let i = 0; i < 5; i++) { ctx.fillStyle = i % 2 ? "#e9e2c8" : "#cfe0c0"; ctx.fillRect(250 + i * 120, 1510 + dr * 10, 100, 40 + dr * 30); }
      ctx.fillStyle = brass(190 - dr * 30, 890 + dr * 30); ctx.beginPath(); ctx.roundRect(190 - dr * 30, 1570 + dr * 30, 700 + dr * 60, 120 + dr * 30, 12); ctx.fill();
    } else { ctx.fillStyle = brass(190, 890); ctx.beginPath(); ctx.roundRect(190, 1570, 700, 120, 12); ctx.fill(); }
    ctx.fillStyle = "#3a2008"; ctx.fillRect(500, 1610 + dr * 45, 80, 18);
    // skrå tastatur-panel
    ctx.fillStyle = brass(230, 850); ctx.beginPath(); ctx.moveTo(250, 1400); ctx.lineTo(830, 1400); ctx.lineTo(780, 1130); ctx.lineTo(300, 1130); ctx.closePath(); ctx.fill();
    for (let row = 0; row < 4; row++) for (let c = 0; c < 6; c++) {
      const y = 1170 + row * 62, w = mix(440, 540, row / 3), x = 540 - w / 2 + (c + 0.5) * (w / 6);
      const isTwo = row === 2 && (c === 1 || c === 4);
      const pr = isTwo ? Math.exp(-Math.max(0, t - Q_TO - (c === 4 ? 0.1 : 0)) * 6) * (t > Q_TO + (c === 4 ? 0.1 : 0) ? 1 : 0) : 0;
      ctx.fillStyle = "#2a1606"; ell(ctx, x, y + 8, 30, 20); ctx.fill();
      ctx.fillStyle = pr > 0.05 ? mixc("#f1e7d2", "#ffe08a", pr) : "#f1e7d2"; ell(ctx, x, y + pr * 7, 27, 18); ctx.fill();
      ctx.fillStyle = "#3a2008"; ctx.font = "26px Anton"; ctx.textAlign = "center"; ctx.fillText(isTwo ? "2" : String((row * 6 + c) % 10), x, y + 9 + pr * 7);
      if (pr > 0.05) glow(ctx, x, y, 80, "#ffd36b", pr * 0.8);
    }
    // display-hus med pop-up-flag
    ctx.fillStyle = brass(320, 760); ctx.beginPath(); ctx.roundRect(320, 900, 440, 230, 18); ctx.fill();
    ctx.fillStyle = "#120a06"; ctx.fillRect(360, 940, 360, 140);
    ctx.fillStyle = brass(300, 780); ctx.beginPath(); ctx.moveTo(300, 905); ctx.quadraticCurveTo(540, 830, 780, 905); ctx.lineTo(780, 925); ctx.lineTo(300, 925); ctx.fill();
    // flag: "2" springer op på "to"
    const fl = backOut(clamp((t - Q_TO) / 0.22));
    const fl2 = backOut(clamp((t - Q_TO - 0.1) / 0.22));
    ctx.save(); ctx.beginPath(); ctx.rect(330, 600, 420, 480); ctx.clip();
    for (const [k, x] of [[fl, 450], [fl2, 630]] as [number, number][]) {
      const y = 1190 - k * 250;
      ctx.fillStyle = "#f1e7d2"; ctx.fillRect(x - 55, y - 80, 110, 110);
      ctx.fillStyle = "#c8202a"; ctx.font = "96px Anton"; ctx.textAlign = "center"; ctx.fillText("2", x, y + 18);
    }
    ctx.restore();
    ctx.fillStyle = "#120a06"; ctx.fillRect(330, 1080, 420, 50); // forkant skjuler flagenes bund
    ctx.fillStyle = brass(320, 760); ctx.fillRect(320, 1080, 440, 50);
    // kvittering der krøller ud på "ord"
    const rc = easeOut(lin(t, Q_ORD, Q_ORD + 0.5));
    if (rc > 0) {
      ctx.fillStyle = "#fbf6ea"; ctx.beginPath(); ctx.moveTo(800, 1150); ctx.lineTo(860, 1150); ctx.quadraticCurveTo(880 + rc * 30, 1150 - rc * 160, 840 + rc * 60, 1150 - rc * 260); ctx.lineTo(780 + rc * 60, 1150 - rc * 250); ctx.quadraticCurveTo(820 + rc * 30, 1150 - rc * 150, 800, 1150); ctx.fill();
      ctx.strokeStyle = "rgba(60,40,30,.5)"; ctx.lineWidth = 3; for (let i = 1; i < 6; i++) { const yy = 1150 - rc * 45 * i; ctx.beginPath(); ctx.moveTo(812 + rc * 10 * i, yy); ctx.lineTo(840 + rc * 10 * i, yy); ctx.stroke(); }
    }
    ctx.restore();
    vignette(ctx, 0.5);
  },
  top: (ctx, t) => {
    // magisk': guldgnister i en spiral rundt om kasseapparatet
    const m = t - Q_MAG;
    if (m > -0.05 && m < 1.6) {
      const r = rng(23);
      for (let i = 0; i < 70; i++) {
        const ph = r() * Math.PI * 2, sp = 2 + r() * 2, rad = 260 + r() * 240;
        const a = ph + m * sp;
        const k = clamp(m / 0.25) * (1 - clamp((m - 0.9) / 0.7));
        const x = 540 + Math.cos(a) * rad, y = 1200 + Math.sin(a) * rad * 0.55 - m * 120 * r();
        ctx.fillStyle = `rgba(255,225,140,${k * (0.5 + r() * 0.5)})`; ell(ctx, x, y, 3 + r() * 4, 3 + r() * 4); ctx.fill();
      }
      star(ctx, 540, 1000, 120, Math.exp(-Math.max(0, m) * 3) * 0.9);
    }
    // ord: klokke-ring (lyd-buer) når skuffen åbner
    const o = t - Q_ORD;
    if (o > 0 && o < 0.8) { ctx.strokeStyle = `rgba(255,236,190,${0.8 * (1 - o / 0.8)})`; ctx.lineWidth = 6; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc(540, 1640, 120 + o * 500 + i * 50, Math.PI * 1.15, Math.PI * 1.85); ctx.stroke(); } }
  },
};


// ---------- R: Har ti smøger tilbage i min 20-pak' (L20) ----------
const R_TI = wt(20, "ti");
const R_SM = wt(20, "smøger");
const R_PAK = wt(20, "20-pak'");
// 3 rækker (7-6-7); de 10, der er tilbage
const TIPS: { x: number; y: number; full: boolean; n: number }[] = (() => {
  const out: { x: number; y: number; full: boolean; n: number }[] = [];
  const rows = [[7, 0.82], [6, 0.5], [7, 0.18]] as [number, number][]; // bagerst først
  const keep = [[0, 1, 2, 3], [0, 1, 2], [0, 1, 2]];
  let n = 0;
  rows.forEach(([cnt, f], ri) => {
    for (let i = 0; i < cnt; i++) {
      const x0 = 350 + f * 40 + (cnt === 6 ? 31 : 0), y = 1020 - f * 120;
      const full = keep[ri].includes(i);
      out.push({ x: x0 + i * 62, y, full, n: full ? n++ : -1 });
    }
  });
  return out;
})();
export const sceneR: Scene = {
  name: "20-pak", from: 48.6, to: 50.45, band: "#f1e7d2", dir: -1, detail: 1.45,
  base: (ctx, t, lt) => {
    const pb = ease(lin(t, R_PAK - 0.35, R_PAK + 0.35));
    const z = 1.1 + lt * 0.03 - pb * 0.2;
    ctx.save(); ctx.translate(540, 1250); ctx.rotate(-0.04 + lt * 0.02); ctx.scale(z, z); ctx.translate(-540, -1250);
    // våde trappesten om natten foran kiosken
    ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1920, [[0, "#151b2a"], [1, "#0a0d16"]]); ctx.fillRect(-500, -400, 2080, 2800);
    ctx.strokeStyle = "rgba(0,0,0,.5)"; ctx.lineWidth = 7;
    for (let y = 420; y < 2300; y += 190) { ctx.beginPath(); ctx.moveTo(-500, y); ctx.lineTo(1600, y - 60); ctx.stroke(); }
    for (let x = -500; x < 1700; x += 260) { ctx.beginPath(); ctx.moveTo(x, -400); ctx.lineTo(x - 120, 2400); ctx.stroke(); }
    glow(ctx, 980, 520, 900, "#ffcf80", 0.32);
    glow(ctx, 200, 1500, 500, "#6fe0a8", 0.08);
    // vandpyt med refleks af gadelygten
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = "rgba(255,200,120,.12)"; ell(ctx, 880, 1760, 260, 60); ctx.fill(); ctx.restore();
    // skygge
    ctx.fillStyle = "rgba(0,0,0,.5)"; ctx.beginPath(); ctx.moveTo(320, 1640); ctx.lineTo(760, 1640); ctx.lineTo(560, 1760); ctx.lineTo(120, 1760); ctx.fill();
    // låg (vippet tilbage, indersiden ses)
    ctx.fillStyle = fillGrad(ctx, 0, 690, 0, 900, [[0, "#cfc6b6"], [1, "#efe7d8"]]);
    ctx.beginPath(); ctx.moveTo(360, 900); ctx.lineTo(800, 900); ctx.lineTo(830, 700); ctx.lineTo(390, 700); ctx.closePath(); ctx.fill();
    ctx.fillStyle = "rgba(200,205,215,.7)"; ctx.beginPath(); ctx.moveTo(375, 890); ctx.lineTo(785, 890); ctx.lineTo(800, 790); ctx.lineTo(390, 790); ctx.fill();
    // højre side
    ctx.fillStyle = fillGrad(ctx, 760, 0, 800, 0, [[0, "#bdb4a4"], [1, "#8a8274"]]);
    ctx.beginPath(); ctx.moveTo(760, 1020); ctx.lineTo(800, 900); ctx.lineTo(800, 1520); ctx.lineTo(760, 1640); ctx.closePath(); ctx.fill();
    // åbningen
    ctx.fillStyle = "#1a120c"; ctx.beginPath(); ctx.moveTo(320, 1020); ctx.lineTo(760, 1020); ctx.lineTo(800, 900); ctx.lineTo(360, 900); ctx.closePath(); ctx.fill();
    const pop = (n: number) => (n < 0 ? 0 : Math.exp(-Math.max(0, t - R_TI - n * 0.045) * 7) * (t > R_TI + n * 0.045 ? 1 : 0));
    for (const tp of TIPS) {
      if (!tp.full) { ctx.fillStyle = "#0c0806"; ell(ctx, tp.x, tp.y, 27, 11); ctx.fill(); ctx.fillStyle = "rgba(200,205,215,.25)"; ell(ctx, tp.x - 6, tp.y - 3, 10, 3); ctx.fill(); continue; }
      const k = pop(tp.n);
      ctx.fillStyle = "#3a2414"; ell(ctx, tp.x, tp.y + 4, 28, 12); ctx.fill();
      ctx.fillStyle = mixc("#d98a4a", "#ffd08a", k); ell(ctx, tp.x, tp.y - k * 10, 27, 11); ctx.fill();
      ctx.fillStyle = "rgba(255,240,220,.85)"; ell(ctx, tp.x, tp.y - k * 10, 18, 6); ctx.fill();
      ctx.fillStyle = "rgba(120,60,20,.6)"; for (let j = 0; j < 4; j++) { ell(ctx, tp.x - 10 + j * 7, tp.y - 2 - k * 10 + (j % 2) * 3, 2, 1.5); ctx.fill(); }
    }
    // sølvpapir-krave
    ctx.fillStyle = fillGrad(ctx, 320, 0, 760, 0, [[0, "#8a8e98"], [0.4, "#e8ecf2"], [1, "#7a7e88"]]);
    ctx.beginPath(); ctx.moveTo(320, 1020); ctx.lineTo(760, 1020); ctx.lineTo(764, 1046); ctx.lineTo(316, 1046); ctx.fill();
    // forside: umærket, kun "20"
    ctx.fillStyle = fillGrad(ctx, 320, 0, 760, 0, [[0, "#e6ddcc"], [0.6, "#fbf6ec"], [1, "#d6ccb8"]]); ctx.fillRect(320, 1040, 440, 600);
    ctx.fillStyle = "#c8302a"; ctx.fillRect(320, 1110, 440, 120);
    ctx.fillStyle = "#1a1612"; ctx.font = "260px Anton"; ctx.textAlign = "center"; ctx.fillText("20", 540, 1500);
    ctx.fillStyle = "#f1e7d2"; ctx.font = "italic 700 56px Playfair"; ctx.fillText("ti tilbage", 540, 1190); ctx.textAlign = "left";
    // "20-pak'": malet ring rundt om 20-tallet
    const ring = easeOut(lin(t, R_PAK - 0.05, R_PAK + 0.35));
    if (ring > 0) { ctx.strokeStyle = "#f4b52e"; ctx.lineWidth = 16; ctx.lineCap = "round"; ctx.beginPath(); ctx.ellipse(540, 1412, 200, 130, -0.08, -1.9, -1.9 + ring * Math.PI * 2.1); ctx.stroke(); ctx.lineCap = "butt"; }
    // regndråber på pakken
    const r = rng(77); for (let i = 0; i < 14; i++) { const x = 340 + r() * 400, y = 1060 + r() * 560; ctx.fillStyle = "rgba(255,255,255,.5)"; ell(ctx, x, y, 5, 7); ctx.fill(); }
    ctx.restore();
    vignette(ctx, 0.55);
  },
  top: (ctx, t) => {
    rain(ctx, t, 0.45, "#cfe0ff", 13, 0.12, 120);
    // ti: glimt på hver af de ti
    for (const tp of TIPS) if (tp.full) { const k = t - R_TI - tp.n * 0.045; if (k > 0 && k < 0.5) star(ctx, tp.x * 1.1 - 54 + 0, tp.y * 1.1 - 125 - 10, 28, Math.exp(-k * 6) * 0.9); }
    // smøger: kold damp krøller op af pakken (symbol, ingen glød)
    const m = t - R_SM + 0.1;
    if (m > 0) {
      for (let i = 0; i < 5; i++) {
        const k = clamp((m - i * 0.12) / 1.6); if (k <= 0) continue;
        const a = 0.28 * Math.sin(k * Math.PI);
        ctx.strokeStyle = `rgba(230,240,255,${a})`; ctx.lineWidth = 30 - i * 3; ctx.lineCap = "round";
        const x0 = 420 + i * 70, y0 = 960;
        ctx.beginPath(); ctx.moveTo(x0, y0); ctx.bezierCurveTo(x0 - 60, y0 - 200 * k, x0 + 80, y0 - 320 * k, x0 + Math.sin(t * 2 + i) * 60, y0 - 460 * k); ctx.stroke(); ctx.lineCap = "butt";
      }
    }
  },
};

// ---------- S: Plus den squeeze, hvor jeg' ramt' som flyvespark (L21) ----------
const S_SQ = wt(21, "squeeze");
const S_FLY = wt(21, "flyvespark");
const womanBack = (ctx: C2, x: number, y: number, s: number, lean: number, t: number) => {
  const u = s / 100;
  ctx.save(); ctx.translate(x, y); ctx.rotate(lean * 0.06);
  ctx.fillStyle = "rgba(0,0,0,.5)"; ctx.save(); ctx.scale(1.6, 0.28); ell(ctx, 0, 0, 20 * u, 20 * u); ctx.fill(); ctx.restore();
  // ben + støvler
  ctx.fillStyle = "#14121a"; ctx.fillRect(-7 * u, -42 * u, 5 * u, 40 * u); ctx.fillRect(2 * u, -42 * u, 5 * u, 40 * u);
  ctx.fillStyle = "#0a0a0e"; ctx.beginPath(); ctx.roundRect(-8 * u, -16 * u, 7 * u, 16 * u, 2 * u); ctx.roundRect(1 * u, -16 * u, 7 * u, 16 * u, 2 * u); ctx.fill();
  // lang kamel-frakke
  ctx.fillStyle = fillGrad(ctx, -15 * u, 0, 15 * u, 0, [[0, "#6a4a30"], [0.5, "#b08458"], [1, "#5a3a22"]]);
  ctx.beginPath(); ctx.moveTo(-13 * u, -82 * u); ctx.quadraticCurveTo(-15 * u, -60 * u, -16 * u, -36 * u); ctx.lineTo(16 * u, -36 * u); ctx.quadraticCurveTo(15 * u, -60 * u, 13 * u, -82 * u); ctx.quadraticCurveTo(0, -85 * u, -13 * u, -82 * u); ctx.fill();
  ctx.fillStyle = "#4a301c"; ctx.fillRect(-14 * u, -56 * u, 28 * u, 2.5 * u);
  // arm om ham på "squeeze"
  ctx.strokeStyle = "#9a7048"; ctx.lineWidth = 6 * u; ctx.lineCap = "round";
  ctx.beginPath(); ctx.moveTo(11 * u, -78 * u); ctx.quadraticCurveTo((14 + lean * 10) * u, -70 * u, (12 + lean * 22) * u, (-62 - lean * 6) * u); ctx.stroke(); ctx.lineCap = "butt";
  // hoved (bagfra) + langt hår med volumen
  ctx.fillStyle = "#1a1014"; ell(ctx, lean * 2 * u, -90 * u, 7.2 * u, 8.2 * u); ctx.fill();
  const sw = Math.sin(t * 1.8) * 0.8 * u;
  ctx.fillStyle = "#24161a"; ctx.beginPath(); ctx.moveTo((-8 + lean * 2) * u, -96 * u); ctx.quadraticCurveTo((lean * 2) * u, -102 * u, (8 + lean * 2) * u, -96 * u);
  ctx.quadraticCurveTo(12 * u, -80 * u, 11 * u + sw, -62 * u); ctx.quadraticCurveTo(0, -58 * u, -11 * u + sw, -62 * u); ctx.quadraticCurveTo(-12 * u, -80 * u, (-8 + lean * 2) * u, -96 * u); ctx.fill();
  ctx.strokeStyle = "rgba(255,190,150,.45)"; ctx.lineWidth = 1.2 * u;
  for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo((-4 + i * 3) * u, -98 * u); ctx.quadraticCurveTo((-7 + i * 4) * u, -80 * u, (-8 + i * 5) * u + sw, -63 * u); ctx.stroke(); }
  // creole
  ctx.strokeStyle = "#f0cc6a"; ctx.lineWidth = 0.9 * u; ctx.beginPath(); ctx.arc((-7.5 + lean * 2) * u, -84 * u, 2.2 * u, 0, 7); ctx.stroke();
  ctx.restore();
};
const kicker = (ctx: C2, x: number, y: number, s: number, rim: number) => {
  // silhuet i flyvespark mod højre: puffer-jakke, hætte, posede bukser, hvide sneakers (lokal enhed = s/100)
  const u = s / 100;
  ctx.save(); ctx.translate(x, y); ctx.lineCap = "round"; ctx.lineJoin = "round";
  const limb = (pts: [number, number][], w: number) => { ctx.lineWidth = w * u; ctx.beginPath(); pts.forEach(([a, b], i) => (i ? ctx.lineTo(a * u, b * u) : ctx.moveTo(a * u, b * u))); ctx.stroke(); };
  const body = (o: number) => {
    limb([[-30, -112], [-92, -82], [-146, -108]], 27 + o); // bagerste arm
    limb([[0, 0], [54, 60], [-14, 96]], 34 + o); // tucked ben
    limb([[0, 0], [100, -20], [182, -36]], 38 + o); // sparkende ben
    limb([[-4, -10], [-28, -112]], 74 + o); // krop (puffer)
    limb([[-22, -112], [24, -150], [62, -134]], 25 + o); // forreste arm (guard)
  };
  ctx.save(); ctx.translate(-3 * u, -3 * u); ctx.strokeStyle = rgba("#ffd36b", rim); body(4); ctx.fillStyle = rgba("#ffd36b", rim); ell(ctx, -48 * u, -168 * u, 38 * u, 41 * u); ctx.fill(); ctx.restore();
  ctx.strokeStyle = "#140c10"; body(0);
  ctx.fillStyle = "#140c10"; ell(ctx, -48 * u, -168 * u, 36 * u, 39 * u); ctx.fill(); // hætte
  ell(ctx, 64 * u, -134 * u, 15 * u, 15 * u); ctx.fill(); ell(ctx, -148 * u, -108 * u, 14 * u, 14 * u); ctx.fill(); // næver
  // puffer-vulster
  ctx.strokeStyle = "rgba(80,90,120,.55)"; ctx.lineWidth = 3 * u;
  for (let i = 0; i < 4; i++) { const k = 0.2 + i * 0.2; const cx = mix(-4, -28, k) * u, cy = mix(-10, -112, k) * u; ctx.beginPath(); ctx.moveTo(cx - 34 * u, cy + 6 * u); ctx.quadraticCurveTo(cx, cy + 12 * u, cx + 34 * u, cy - 2 * u); ctx.stroke(); }
  // sneakers (hvide såler)
  ctx.fillStyle = "#efe9de";
  ctx.save(); ctx.translate(196 * u, -40 * u); ctx.rotate(-1.35); ctx.beginPath(); ctx.roundRect(-18 * u, -26 * u, 36 * u, 52 * u, 12 * u); ctx.fill(); ctx.fillStyle = "#140c10"; ctx.fillRect(-18 * u, -26 * u, 12 * u, 52 * u); ctx.restore();
  ctx.save(); ctx.translate(-22 * u, 104 * u); ctx.rotate(0.15); ctx.fillStyle = "#efe9de"; ctx.beginPath(); ctx.roundRect(-30 * u, -12 * u, 50 * u, 22 * u, 9 * u); ctx.fill(); ctx.restore();
  ctx.restore();
};
export const sceneS: Scene = {
  name: "flyvespark", from: 50.45, to: 52.15, band: "#d9472b", dir: 1, detail: 1.3,
  base: (ctx, t, lt) => {
    if (t < S_FLY - 0.04) {
      // nat-gade, lygte, de to set bagfra
      const z = 1.02 + lt * 0.06;
      ctx.save(); ctx.translate(540, 1300); ctx.scale(z, z); ctx.translate(-540, -1300);
      ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1250, [[0, "#0b1220"], [1, "#2b3f78"]]); ctx.fillRect(-200, -200, 1480, 1500);
      // bygninger i silhuet med varme vinduer
      const r = rng(31);
      for (let i = 0; i < 7; i++) { const bx = -100 + i * 190, bh = 380 + r() * 300; ctx.fillStyle = i % 2 ? "#121a2c" : "#0e1524"; ctx.fillRect(bx, 1250 - bh, 180, bh); for (let w = 0; w < 10; w++) { if (r() < 0.4) { ctx.fillStyle = rgba(P.cad, 0.65); ctx.fillRect(bx + 20 + (w % 3) * 52, 1250 - bh + 40 + Math.floor(w / 3) * 80, 28, 40); } } }
      // fortov
      ctx.fillStyle = fillGrad(ctx, 0, 1250, 0, 1920, [[0, "#22283a"], [1, "#0c0e16"]]); ctx.fillRect(-200, 1250, 1480, 800);
      // lygte
      ctx.fillStyle = "#0a0c12"; ctx.fillRect(842, 640, 16, 620); ctx.fillRect(800, 640, 70, 14);
      glow(ctx, 810, 670, 420, "#ffcf80", 0.55);
      ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = fillGrad(ctx, 0, 660, 0, 1500, [[0, "rgba(255,210,140,.3)"], [1, "rgba(255,210,140,0)"]]);
      ctx.beginPath(); ctx.moveTo(780, 670); ctx.lineTo(840, 670); ctx.lineTo(1050, 1500); ctx.lineTo(300, 1500); ctx.fill(); ctx.restore();
      const sq = easeOut(lin(t, S_SQ - 0.1, S_SQ + 0.25));
      // hjerte-puls mellem dem
      glow(ctx, 545, 1350, 260 + sq * 120, "#ff6a7a", 0.35 * sq);
      figure(ctx, 625, 1800, 720, { back: true, t, rim: "#ffcf80", side: 1, coat: "#1c2233", coat2: "#2c3550" });
      womanBack(ctx, 470 + sq * 26, 1806, 660, sq, t);
      ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = "rgba(255,200,140,.08)"; ell(ctx, 560, 1830, 300, 40); ctx.fill(); ctx.restore();
      ctx.restore();
      vignette(ctx, 0.5);
    } else {
      // FLYVESPARK: hårdt klip til en kæmpe vermillion sol og en silhuet i spark
      const k = clamp((t - S_FLY + 0.04) / 0.7);
      ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1920, [[0, "#f6d08a"], [0.6, "#f3a35a"], [1, "#d9472b"]]); ctx.fillRect(-200, -200, 1480, 2400);
      const sz = 1 + k * 0.08;
      ctx.fillStyle = "#d9472b"; ell(ctx, 540, 1180, 430 * sz, 430 * sz); ctx.fill();
      ctx.fillStyle = "#b8321f"; ell(ctx, 560, 1200, 400 * sz, 400 * sz); ctx.fill();
      ctx.fillStyle = "#d9472b"; ell(ctx, 540, 1180, 380 * sz, 380 * sz); ctx.fill();
      // fartstriber
      ctx.strokeStyle = "rgba(241,231,210,.7)"; ctx.lineCap = "round";
      const r = rng(5); for (let i = 0; i < 16; i++) { const y = 900 + r() * 600, len = 160 + r() * 280; const x = 120 + r() * 300 + k * 200; ctx.lineWidth = 4 + r() * 8; ctx.beginPath(); ctx.moveTo(x - len, y); ctx.lineTo(x, y); ctx.stroke(); } ctx.lineCap = "butt";
      // jordlinje
      ctx.fillStyle = "#120a0e"; ctx.fillRect(-200, 1640, 1480, 400);
      kicker(ctx, 220 + easeOut(k) * 200, 1250 - Math.sin(k * Math.PI) * 60, 260, 0.9);
      // blæk-sprøjt ved fodens nedslag
      const sp = easeOut(clamp((t - S_FLY) / 0.25));
      if (sp > 0) { const fx = 220 + easeOut(k) * 200 + 510, fy = 1250 - Math.sin(k * Math.PI) * 60 - 104; const rr = rng(8); ctx.fillStyle = "#120a0e"; for (let i = 0; i < 22; i++) { const a = rr() * Math.PI * 2, d = sp * (40 + rr() * 200); ell(ctx, fx + Math.cos(a) * d, fy + Math.sin(a) * d, 4 + rr() * 14 * (1 - sp * 0.5), 4 + rr() * 14 * (1 - sp * 0.5)); ctx.fill(); } }
      vignette(ctx, 0.35);
    }
  },
  top: (ctx, t) => {
    if (t < S_FLY - 0.04) { flakes(ctx, t, 0.35, "#fff0d8", 61, 50, 25, 3); return; }
    const k = t - S_FLY;
    if (k > -0.05 && k < 0.5) {
      const fx = 220 + easeOut(clamp((t - S_FLY + 0.04) / 0.7)) * 200 + 510;
      ctx.strokeStyle = `rgba(255,250,235,${Math.max(0, 0.9 - k * 1.8)})`; ctx.lineWidth = 10;
      for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc(fx, 1090, 60 + Math.max(0, k) * 700 + i * 40, 0, 7); ctx.stroke(); }
      glow(ctx, fx, 1090, 500, "#ffffff", Math.max(0, 0.9 - k * 2));
    }
  },
};

// ---------- T: Det' et maraton, men de ræs blev tyvestart (L22) ----------
const T_MAR = wt(22, "maraton");
const T_RAES = wt(22, "ræs");
const T_TYV = wt(22, "tyvestart");
const runnerBack = (ctx: C2, x: number, y: number, s: number, ph: number) => {
  const u = s / 100; ctx.save(); ctx.translate(x, y); ctx.lineCap = "round";
  const l = (Math.sin(ph) + 1) / 2;
  ctx.strokeStyle = "#15161c";
  for (const [sd, lift] of [[-1, l], [1, 1 - l]] as [number, number][]) { ctx.lineWidth = 8 * u; ctx.beginPath(); ctx.moveTo(sd * 5 * u, -46 * u); ctx.lineTo(sd * 6 * u, (-24 - lift * 10) * u); ctx.lineTo(sd * 6 * u, (-3 - lift * 22) * u); ctx.stroke(); ctx.fillStyle = "#e9e4da"; ell(ctx, sd * 6 * u, (-2 - lift * 22) * u, 5 * u, 3 * u); ctx.fill(); }
  ctx.fillStyle = "#2c3550"; ctx.beginPath(); ctx.ellipse(0, -66 * u, 16 * u, 21 * u, 0, 0, 7); ctx.fill();
  ctx.strokeStyle = "#1c2233"; ctx.lineWidth = 9 * u;
  for (const [sd, sw] of [[-1, l], [1, 1 - l]] as [number, number][]) { ctx.beginPath(); ctx.moveTo(sd * 14 * u, -76 * u); ctx.lineTo(sd * (18 + sw * 4) * u, (-58 - sw * 14) * u); ctx.stroke(); }
  ctx.fillStyle = "#2c3550"; ell(ctx, 0, -91 * u, 8.4 * u, 9.6 * u); ctx.fill();
  ctx.strokeStyle = "rgba(255,200,120,.8)"; ctx.lineWidth = 2 * u; ctx.beginPath(); ctx.moveTo(7 * u, -99 * u); ctx.quadraticCurveTo(17 * u, -82 * u, 16 * u, -55 * u); ctx.stroke();
  ctx.restore();
};
export const sceneT: Scene = {
  name: "maraton", from: 52.15, to: 53.85, inT: "flash", band: "#f4b52e", detail: 1.3,
  base: (ctx, t, lt) => {
    const pj = new Proj({ p: [0, 1.35, 0.6 + lt * 0.4], t: [0, 1.7, 60], f: 1250, cx: 540, cy: 1000 });
    // morgenhimmel
    ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1000, [[0, "#2b3f78"], [0.55, "#d97b6a"], [0.85, "#f3a35a"], [1, "#f6d08a"]]); ctx.fillRect(-100, -100, 1280, 1120);
    const vp = pj.pt([0, 0, 400]);
    glow(ctx, vp[0], vp[1] - 30, 520, "#fff0c0", 0.6);
    clouds(ctx, t, 500, 850, "#ffd9b0", 0.25, 12, 8, 14);
    // vej, fortove
    ctx.fillStyle = fillGrad(ctx, 0, 1000, 0, 1920, [[0, "#6a6070"], [1, "#24222c"]]); pj.poly(ctx, [[-5, 0, 0.5], [5, 0, 0.5], [5, 0, 500], [-5, 0, 500]]); ctx.fill();
    ctx.fillStyle = "#8a7a78"; pj.poly(ctx, [[-9, 0.15, 0.5], [-5, 0.15, 0.5], [-5, 0.15, 500], [-9, 0.15, 500]]); ctx.fill();
    pj.poly(ctx, [[5, 0.15, 0.5], [9, 0.15, 0.5], [9, 0.15, 500], [5, 0.15, 500]]); ctx.fill();
    // bygninger (mursten) i begge sider
    for (const sd of [-1, 1]) for (let i = 0; i < 14; i++) {
      const z0 = 2 + i * 14, z1 = z0 + 13.5, hgt = 12 + ((i * 7) % 5) * 2.2, x = sd * 9;
      pj.poly(ctx, [[x, 0, z0], [x, 0, z1], [x, hgt, z1], [x, hgt, z0]]);
      ctx.fillStyle = mixc(i % 2 ? "#7d3a2b" : "#a5533a", "#f3a35a", clamp(i / 14) * 0.5 + (sd > 0 ? 0.08 : 0)); ctx.fill();
      for (let fl = 1; fl < hgt / 3; fl++) for (let w = 0; w < 3; w++) { pj.poly(ctx, [[x - sd * 0.02, fl * 3, z0 + 1.5 + w * 4], [x - sd * 0.02, fl * 3, z0 + 3.5 + w * 4], [x - sd * 0.02, fl * 3 + 1.6, z0 + 3.5 + w * 4], [x - sd * 0.02, fl * 3 + 1.6, z0 + 1.5 + w * 4]]); ctx.fillStyle = (i + fl + w) % 4 === 0 ? "#ffcf80" : "#3a2a3a"; ctx.fill(); }
    }
    // vognbaner + startlinje + banenumre
    ctx.fillStyle = "rgba(241,231,210,.85)";
    for (const x of [-3.3, -1.1, 1.1, 3.3]) pj.poly(ctx, [[x - 0.06, 0.01, 2], [x + 0.06, 0.01, 2], [x + 0.06, 0.01, 400], [x - 0.06, 0.01, 400]]), ctx.fill();
    pj.poly(ctx, [[-5, 0.012, 7.4], [5, 0.012, 7.4], [5, 0.012, 7.85], [-5, 0.012, 7.85]]); ctx.fillStyle = "#f1e7d2"; ctx.fill();
    ["1", "2", "3", "4", "5"].forEach((n, i) => { const c = pj.pt([-4.4 + i * 2.2, 0.01, 6.2]); const sc = pj.sc([-4.4 + i * 2.2, 0.01, 6.2]); ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(1, 0.32); ctx.fillStyle = "rgba(241,231,210,.8)"; ctx.font = `${Math.round(sc * 1.4)}px Anton`; ctx.textAlign = "center"; ctx.fillText(n, 0, 0); ctx.restore(); });
    // "maraton": målportalen glider langt væk, km-skilte popper op
    const mk = ease(lin(t, T_MAR - 0.05, T_MAR + 0.8));
    const fz = mix(38, 230, mk);
    ctx.fillStyle = "#1a1418"; for (const x of [-5.2, 5.0]) { pj.poly(ctx, [[x, 0, fz], [x + 0.25, 0, fz], [x + 0.25, 6.2, fz], [x, 6.2, fz]]); ctx.fill(); }
    pj.poly(ctx, [[-5.2, 4.6, fz], [5.25, 4.6, fz], [5.25, 6.6, fz], [-5.2, 6.6, fz]]); ctx.fillStyle = "#f1e7d2"; ctx.fill();
    { const c = pj.pt([0, 5.6, fz]); const sc = pj.sc([0, 5.6, fz]); ctx.fillStyle = "#c8302a"; ctx.font = `${Math.max(6, Math.round(sc * 1.5))}px Anton`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText("MÅL · 42,195 KM", c[0], c[1]); ctx.textBaseline = "alphabetic"; ctx.textAlign = "left"; }
    ["5 KM", "10 KM", "21 KM"].forEach((lab, i) => {
      const k = backOut(clamp((t - T_MAR - 0.15 - i * 0.12) / 0.25)); if (k <= 0) return;
      const z = [14, 30, 60][i]; const b = pj.pt([7.2, 0.15, z]), tp = pj.pt([7.2, 2.6 * k, z]); const sc = pj.sc([7.2, 2.4, z]);
      ctx.strokeStyle = "#1a1418"; ctx.lineWidth = Math.max(2, sc * 0.12); ctx.beginPath(); ctx.moveTo(b[0], b[1]); ctx.lineTo(tp[0], tp[1]); ctx.stroke();
      ctx.fillStyle = "#f4b52e"; ctx.fillRect(tp[0] - sc * 1.2, tp[1] - sc * 0.5, sc * 2.4, sc * 0.9);
      ctx.fillStyle = "#1a1418"; ctx.font = `${Math.round(sc * 0.6)}px Anton`; ctx.textAlign = "center"; ctx.fillText(lab, tp[0], tp[1] + sc * 0.18); ctx.textAlign = "left";
    });
    // gadeuret (motivet) på højre fortov
    { const b = pj.pt([4.3, 0.15, 15]), c = pj.pt([4.3, 3.5, 15]); const sc = pj.sc([4.3, 3.5, 15]);
      ctx.strokeStyle = "#1a1418"; ctx.lineWidth = sc * 0.14; ctx.beginPath(); ctx.moveTo(b[0], b[1]); ctx.lineTo(c[0], c[1]); ctx.stroke();
      ctx.fillStyle = "#1a1418"; ell(ctx, c[0], c[1], sc * 0.52, sc * 0.52); ctx.fill(); ctx.fillStyle = "#f6eedc"; ell(ctx, c[0], c[1], sc * 0.44, sc * 0.44); ctx.fill();
      ctx.strokeStyle = "#1a1418"; ctx.lineWidth = sc * 0.05; const hh = 6.9 + (t - 52) * 0.4; ctx.beginPath(); ctx.moveTo(c[0], c[1]); ctx.lineTo(c[0] + Math.sin(hh / 12 * Math.PI * 2) * sc * 0.25, c[1] - Math.cos(hh / 12 * Math.PI * 2) * sc * 0.25); ctx.moveTo(c[0], c[1]); ctx.lineTo(c[0] + Math.sin(hh * Math.PI * 2) * sc * 0.36, c[1] - Math.cos(hh * Math.PI * 2) * sc * 0.36); ctx.stroke(); }
    // startlys-stander (venstre): tre lamper bliver røde på "ræs"
    { const b = pj.pt([-3.0, 0.15, 12]), tp = pj.pt([-3.0, 4.4, 12]); const sc = pj.sc([-3.0, 3.4, 12]);
      ctx.strokeStyle = "#1a1418"; ctx.lineWidth = sc * 0.16; ctx.beginPath(); ctx.moveTo(b[0], b[1]); ctx.lineTo(tp[0], tp[1]); ctx.stroke();
      ctx.fillStyle = "#121014"; ctx.beginPath(); ctx.roundRect(tp[0] - sc * 0.45, tp[1] - sc * 0.2, sc * 0.9, sc * 2.0, sc * 0.15); ctx.fill();
      for (let i = 0; i < 3; i++) {
        const on = t > T_RAES - 0.03 + i * 0.12 ? 1 : 0;
        const blink = t > T_TYV ? (Math.floor((t - T_TYV) * 10) % 2 ? 1 : 0.35) : 1;
        const cy = tp[1] + sc * (0.25 + i * 0.6);
        ctx.fillStyle = on ? mixc("#5a1010", "#ff4a3a", blink) : "#3a1414"; ell(ctx, tp[0], cy, sc * 0.24, sc * 0.24); ctx.fill();
        if (on) glow(ctx, tp[0], cy, sc * 1.4, "#ff4a3a", 0.6 * blink);
      } }
    // løberne ved startlinjen (bagfra); den midterste tyvstarter
    const ty = t - T_TYV + 0.06;
    for (const x of [-2.2, 2.2]) { const f = pj.pt([x, 0, 8.2]); figure(ctx, f[0], f[1], pj.sc([x, 0, 8.2]) * 1.8, { back: true, t, rim: "#ffd9a0", side: x < 0 ? -1 : 1 }); }
    if (ty < 0) { const f = pj.pt([0, 0, 8.2]); figure(ctx, f[0], f[1], pj.sc([0, 0, 8.2]) * 1.8, { back: true, t, rim: "#ffd9a0", side: 1, coat: "#3a1a1a", coat2: "#5a2a2a" }); }
    else {
      const z = 8.2 + easeIn(clamp(ty / 0.9)) * 26 + ty * 4;
      const f = pj.pt([0, 0, z]);
      // støvsky ved startlinjen
      const d = pj.pt([0, 0.3, 8.0]); const dk = clamp(ty / 0.8);
      ctx.fillStyle = `rgba(230,200,170,${0.45 * (1 - dk)})`; ell(ctx, d[0], d[1], 120 + dk * 260, 40 + dk * 60); ctx.fill();
      runnerBack(ctx, f[0], f[1], pj.sc([0, 0, z]) * 1.8, ty * 22);
    }
    vignette(ctx, 0.45);
  },
  top: (ctx, t) => {
    const ty = t - T_TYV;
    if (ty > 0 && ty < 0.7) { ctx.fillStyle = `rgba(255,60,40,${0.2 * Math.exp(-ty * 4) * (Math.floor(ty * 10) % 2 ? 1 : 0.4)})`; ctx.fillRect(0, 0, 1080, 1920); }
    // fartstriber mod forsvindingspunktet bag tyvstarteren
    if (ty > 0 && ty < 1.2) { const r = rng(4); ctx.strokeStyle = `rgba(255,240,220,${0.5 * (1 - ty / 1.2)})`; ctx.lineWidth = 4; for (let i = 0; i < 18; i++) { const a = r() * Math.PI * 2, d0 = 120 + r() * 200; ctx.beginPath(); ctx.moveTo(540 + Math.cos(a) * d0, 1000 + Math.sin(a) * d0 * 0.6); ctx.lineTo(540 + Math.cos(a) * (d0 + 200 + ty * 300), 1000 + Math.sin(a) * (d0 + 200 + ty * 300) * 0.6); ctx.stroke(); } }
  },
};

// ---------- U: Ska' til' tilbage til Jamaica, ska' flyve snart (L23) + outro-verden ----------
const U_JAM = wt(23, "jamaica");
const U_FLY = wt(23, "flyve");
const U_SNART = wt(23, "snart");
export const OUTRO_AT = 56.7;
const palm = (ctx: C2, bx: number, by: number, cx: number, cy: number, s: number, t: number, col: string, rim: string, seed: number) => {
  // stamme som buet, ringet strøg
  ctx.strokeStyle = col; ctx.lineCap = "round";
  const N = 14;
  for (let i = 0; i < N; i++) {
    const k0 = i / N, k1 = (i + 1) / N;
    const p = (k: number): [number, number] => [mix(bx, cx, k) + Math.sin(k * Math.PI) * 60 * s, mix(by, cy, k)];
    const [x0, y0] = p(k0), [x1, y1] = p(k1);
    ctx.lineWidth = mix(46, 22, k0) * s; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    ctx.strokeStyle = rgba(rim, 0.35); ctx.lineWidth = 3 * s; ctx.beginPath(); ctx.moveTo(x1 - 18 * s, y1); ctx.lineTo(x1 + 16 * s, y1 - 4 * s); ctx.stroke(); ctx.strokeStyle = col;
  }
  // blade
  const r = rng(seed);
  for (let i = 0; i < 9; i++) {
    const a = -Math.PI / 2 + (i - 4) * 0.42 + (r() - 0.5) * 0.2;
    const len = (240 + r() * 120) * s;
    const sway = Math.sin(t * 1.3 + i) * 0.05;
    const ex = cx + Math.cos(a + sway) * len, ey = cy + Math.sin(a + sway) * len * 0.5 + len * 0.55;
    const mx = cx + Math.cos(a) * len * 0.55, my = cy + Math.sin(a) * len * 0.55 - 40 * s;
    ctx.strokeStyle = col; ctx.lineWidth = 12 * s; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.quadraticCurveTo(mx, my, ex, ey); ctx.stroke();
    ctx.lineWidth = 5 * s;
    for (let j = 1; j < 12; j++) {
      const k = j / 12; const qx = (1 - k) * (1 - k) * cx + 2 * (1 - k) * k * mx + k * k * ex, qy = (1 - k) * (1 - k) * cy + 2 * (1 - k) * k * my + k * k * ey;
      const ll = (1 - k * 0.6) * 70 * s;
      ctx.beginPath(); ctx.moveTo(qx, qy); ctx.lineTo(qx + Math.cos(a + 1.9) * ll, qy + Math.sin(a + 1.9) * ll + 30 * s); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(qx, qy); ctx.lineTo(qx + Math.cos(a - 1.9) * ll, qy + Math.sin(a - 1.9) * ll + 30 * s); ctx.stroke();
    }
    ctx.strokeStyle = rgba(rim, 0.55); ctx.lineWidth = 3 * s; ctx.beginPath(); ctx.moveTo(cx, cy - 4 * s); ctx.quadraticCurveTo(mx, my - 6 * s, ex, ey - 4 * s); ctx.stroke();
  }
  ctx.lineCap = "butt";
};
const jet = (ctx: C2, x: number, y: number, s: number, ang: number) => {
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s);
  ctx.fillStyle = "#1a1220";
  ctx.beginPath(); ctx.ellipse(0, 0, 120, 16, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-10, 0); ctx.lineTo(30, 0); ctx.lineTo(-40, 70); ctx.lineTo(-62, 70); ctx.fill(); // vinge (mod os)
  ctx.beginPath(); ctx.moveTo(-10, -4); ctx.lineTo(20, -4); ctx.lineTo(-30, -44); ctx.lineTo(-46, -44); ctx.fill();
  ctx.beginPath(); ctx.moveTo(85, -4); ctx.lineTo(118, -62); ctx.lineTo(128, -62); ctx.lineTo(118, 0); ctx.fill(); // hale
  ctx.restore();
};
let bannerCache: HTMLCanvasElement | null = null;
const bannerTex = () => {
  if (bannerCache) return bannerCache;
  const c = document.createElement("canvas"); c.width = 640; c.height = 150;
  const g = c.getContext("2d")!;
  g.fillStyle = "#f1e7d2"; g.fillRect(0, 0, 640, 150);
  g.fillStyle = "#d9472b"; g.fillRect(0, 0, 640, 12); g.fillRect(0, 138, 640, 12);
  g.fillStyle = "#121014"; g.font = "118px Anton"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("OUTSIDE", 320, 80);
  bannerCache = c; return c;
};
export const sceneU: Scene = {
  name: "jamaica", from: 53.85, to: 59.0, band: "#6fe0a8", dir: -1, detail: 1.4,
  base: (ctx, t, lt) => {
    const jam = easeOut(lin(t, U_JAM - 0.1, U_JAM + 0.5));
    const pull = ease(lin(t, 55.6, 58.6));
    const z = 1.12 - lt * 0.02 - pull * 0.08;
    ctx.save(); ctx.translate(540, 1200); ctx.scale(z, z); ctx.translate(-540, -1200 + pull * 30);
    // solnedgangshimmel
    ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1160, [[0, "#1b2a4a"], [0.35, "#6a4a78"], [0.62, mixc("#d97b6a", "#f08a5a", jam)], [0.85, "#f3a35a"], [1, "#f6d08a"]]); ctx.fillRect(-300, -300, 1680, 1470);
    clouds(ctx, t, 640, 1050, "#ffcfa0", 0.3, 44, 9, 10);
    // sol
    const sy = 1135 + pull * 40;
    glow(ctx, 540, sy, 760, "#ffd890", 0.35 + jam * 0.25 * (1 + Math.exp(-Math.max(0, t - U_JAM) * 3)));
    ctx.fillStyle = fillGrad(ctx, 0, sy - 170, 0, sy + 170, [[0, "#fff4c8"], [1, "#ffae4a"]]); ell(ctx, 540, sy, 170, 170); ctx.fill();
    // hav
    ctx.fillStyle = fillGrad(ctx, 0, 1160, 0, 1530, [[0, "#e8a070"], [0.25, "#2a9a9e"], [1, "#0e4a5a"]]); ctx.fillRect(-300, 1160, 1680, 380);
    // solens vej på vandet
    const r = rng(51);
    for (let i = 0; i < 40; i++) { const y = 1170 + Math.pow(r(), 1.4) * 340; const w = 30 + (y - 1160) * 0.9 * r(); const x = 540 + (r() - 0.5) * (y - 1140) * 0.9 + Math.sin(t * 2 + i) * 8; ctx.fillStyle = `rgba(255,${200 + r() * 50},140,${0.5 + r() * 0.4})`; ctx.fillRect(x - w / 2, y, w, 4 + r() * 4); }
    // sejlbåd med guld/grønt sejl
    { const bx = 820 - lt * 8, by = 1265; ctx.fillStyle = "#1a1220"; ctx.beginPath(); ctx.moveTo(bx - 60, by); ctx.lineTo(bx + 60, by); ctx.lineTo(bx + 44, by + 18); ctx.lineTo(bx - 44, by + 18); ctx.fill(); ctx.fillRect(bx - 2, by - 120, 5, 120);
      ctx.fillStyle = mixc("#3a2a20", "#f4b52e", 0.4 + jam * 0.6); ctx.beginPath(); ctx.moveTo(bx + 4, by - 118); ctx.lineTo(bx + 56, by - 10); ctx.lineTo(bx + 4, by - 10); ctx.fill();
      ctx.fillStyle = mixc("#2a2a20", "#2f7a5e", 0.4 + jam * 0.6); ctx.beginPath(); ctx.moveTo(bx - 4, by - 100); ctx.lineTo(bx - 44, by - 10); ctx.lineTo(bx - 4, by - 10); ctx.fill(); }
    // skum + sand
    ctx.fillStyle = fillGrad(ctx, 0, 1520, 0, 1920, [[0, "#e6b878"], [1, "#9a6a36"]]); ctx.fillRect(-300, 1520, 1680, 700);
    ctx.strokeStyle = "rgba(255,250,235,.75)"; ctx.lineWidth = 8; ctx.beginPath(); for (let x = -300; x <= 1400; x += 20) { const y = 1528 + Math.sin(x * 0.02 + t * 2) * 6; if (x === -300) ctx.moveTo(x, y); else ctx.lineTo(x, y); } ctx.stroke();
    ctx.fillStyle = "rgba(80,50,20,.25)"; for (let i = 0; i < 8; i++) { ell(ctx, 420 + i * 22 + (i % 2) * 14, 1900 - i * 44, 9, 5); ctx.fill(); }
    // palmer: silhuetter, der får farve på "Jamaica"
    const pc = mixc("#140c10", "#1f5a45", jam * 0.75), prim = mixc("#ffcf80", "#ffd36b", jam);
    palm(ctx, 1150, 1760, 950, 1000, 0.75, t, pc, prim, 3);
    palm(ctx, -40, 2000, 190, 800, 1.05, t, pc, prim, 7);
    // brødrene bagfra, armen om hinanden – de er stadig udenfor
    figure(ctx, 480, 1790, 380, { back: true, t, rim: "#ffcf80", side: -1, armUp: 0.15 });
    figure(ctx, 625, 1800, 395, { back: true, t, rim: "#ffcf80", side: 1, coat: "#3a2a20", coat2: "#5a4030" });
    // fugle letter på "Jamaica"
    const fb = lin(t, U_JAM, U_JAM + 2.5);
    if (fb > 0) { ctx.strokeStyle = "#1a1220"; ctx.lineWidth = 5; for (let i = 0; i < 5; i++) { const x = 300 + i * 70 + fb * 300, y = 1000 - fb * 260 - i * 30; const f = Math.sin(t * 14 + i) * 10; ctx.beginPath(); ctx.moveTo(x - 22, y - f); ctx.quadraticCurveTo(x - 8, y - 10, x, y); ctx.quadraticCurveTo(x + 8, y - 10, x + 22, y - f); ctx.stroke(); } }
    // jetfly letter på "flyve" (fra højre, op mod venstre) med kondensstribe
    const pf = lin(t, U_FLY - 0.3, U_FLY + 1.8);
    if (pf > 0 && pf < 1) {
      const px = mix(1250, -260, pf), py = mix(1080, 560, Math.pow(pf, 0.8)), ps = mix(0.45, 1.0, pf);
      ctx.strokeStyle = "rgba(255,245,225,.7)"; ctx.lineCap = "round";
      ctx.lineWidth = 10 * ps; ctx.beginPath(); ctx.moveTo(1250, 1080); ctx.quadraticCurveTo(mix(1250, px, 0.5), mix(1080, py, 0.4), px + 100 * ps, py + 8); ctx.stroke(); ctx.lineCap = "butt";
      jet(ctx, px, py, ps, -0.28);
    }
    // banner-fly med titlen inde i verdenen
    const bk = easeOut(lin(t, 56.1, 57.9));
    if (bk > 0) {
      const bx = mix(1320, 160, bk) - Math.max(0, t - 57.9) * 18, by = 845 + Math.sin(t * 1.6) * 8;
      // lille propelfly
      ctx.save(); ctx.translate(bx, by); ctx.fillStyle = "#1a1220";
      ctx.beginPath(); ctx.ellipse(0, 0, 70, 14, 0, 0, 7); ctx.fill(); ctx.fillRect(-14, -46, 22, 92); ctx.beginPath(); ctx.moveTo(48, -2); ctx.lineTo(70, -34); ctx.lineTo(78, -34); ctx.lineTo(70, 2); ctx.fill();
      ctx.strokeStyle = "rgba(26,18,32,.5)"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-74, -24 + Math.sin(t * 60) * 20); ctx.lineTo(-74, 24 - Math.sin(t * 60) * 20); ctx.stroke(); ctx.restore();
      // line + vajende banner
      const tex = bannerTex(); const x0 = bx + 110;
      ctx.strokeStyle = "#1a1220"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(bx + 60, by); ctx.lineTo(x0, by - 4); ctx.lineTo(x0, by + 4); ctx.stroke();
      const SL = 32;
      for (let i = 0; i < SL; i++) {
        const sw = tex.width / SL; const off = Math.sin(t * 5 - i * 0.45) * 10 * (i / SL);
        ctx.drawImage(tex, i * sw, 0, sw + 1, tex.height, x0 + i * sw, by - 75 + off, sw + 1, tex.height);
        ctx.fillStyle = `rgba(0,0,0,${0.1 + 0.1 * Math.sin(t * 5 - i * 0.45)})`; ctx.fillRect(x0 + i * sw, by - 75 + off, sw + 1, tex.height);
      }
    }
    ctx.restore();
    vignette(ctx, 0.45);
  },
  top: (ctx, t) => {
    const s = t - U_SNART;
    if (s > 0 && s < 1.2) { const pf = lin(t, U_FLY - 0.3, U_FLY + 1.8); const z = 1.12 - (t - 53.85) * 0.02; const px = mix(1250, -260, pf), py = mix(1080, 560, Math.pow(pf, 0.8)); star(ctx, 540 + (px - 540) * z, 1200 + (py - 1200) * z, 60, Math.exp(-s * 3)); }
  },
};

export const VERSE2: Scene[] = [sceneO, sceneP, sceneQ, sceneR, sceneS, sceneT, sceneU];
void backOut;
