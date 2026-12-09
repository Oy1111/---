// Hook-scener (A–I): hjørnet i alt slags vejr.
import { Scene } from "./types";
import { drawCorner, cornerCam, Weather } from "./corner";
import { rain, flakes, glow, P, vignette } from "../paint/kit";
import { brushPath, wetEdge } from "./wipe";
import { wt } from "../data/timing";
import { clamp, ease, easeOut, lin, mix } from "../paint/util";

const NIGHT_RAIN: Weather = { night: 1, rain: 0.35, sun: 0, snow: 0, warm: 0 };
const mixW = (a: Weather, b: Weather, k: number): Weather => ({
  night: mix(a.night, b.night, k), rain: mix(a.rain, b.rain, k), sun: mix(a.sun, b.sun, k), snow: mix(a.snow, b.snow, k), warm: mix(a.warm, b.warm, k),
});

// ---------- A: Hjørnet (L0–L2) ----------
const A_RUL = wt(0, "rul'");
const A_HJ = wt(1, "hjørn'");
const A_LAE = wt(1, "længe");
const A_REG = wt(2, "regnvejr");
const A_SOL = wt(2, "solskin");
const SUN: Weather = { night: 0, rain: 0, sun: 1, snow: 0, warm: 1 };

const aWeather = (t: number): Weather => {
  const k = lin(t, A_REG - 0.25, A_REG + 0.2);
  return { ...NIGHT_RAIN, rain: mix(0.35, 1, k) };
};
const aCam = (t: number) => cornerCam(t, mix(0.95, 0.0, ease(lin(t, 0, A_HJ + 0.3))) + lin(t, A_SOL, 6.8) * 0.35);
const aClock = (t: number) => 21.6 + easeOut(lin(t, A_LAE - 0.1, A_LAE + 0.9)) * 7.5 + t * 0.02;
const aSolK = (t: number) => ease(lin(t, A_SOL - 0.12, A_SOL + 0.55));

export const sceneA: Scene = {
  name: "hjornet",
  from: 0,
  to: 6.8,
  inT: "cut",
  base: (ctx, t) => {
    const pj = aCam(t);
    const flick = t > A_LAE - 0.1 && t < A_LAE + 0.9 ? (Math.sin(t * 40) > 0 ? 1 : 0.2) : 1;
    drawCorner(ctx, t, pj, aWeather(t), { breathAt: [A_RUL - 0.05, A_RUL + 1.6], clock: aClock(t), windowLit: flick });
    const k = aSolK(t);
    if (k > 0 && k < 1) {
      ctx.save();
      const pts = brushPath(ctx, k, 1, 5);
      ctx.clip();
      drawCorner(ctx, t, pj, SUN, { clock: 15.2, windowLit: 0.3 });
      ctx.restore();
      wetEdge(ctx, pts, P.cad, 0.85);
    } else if (k >= 1) {
      drawCorner(ctx, t, pj, SUN, { clock: 15.2 + (t - A_SOL) * 0.05, windowLit: 0.3 });
      // yeah: solen pulserer
      for (const y of [wt(2, "yeah"), wt(2, "yeah", 1)]) {
        const p = Math.exp(-Math.max(0, t - y) * 5) * (t >= y ? 1 : 0);
        glow(ctx, 900, 520, 500, "#fff1c4", 0.35 * p);
      }
    }
    vignette(ctx, 0.45);
  },
  top: (ctx, t) => {
    const k = aSolK(t);
    if (k >= 1) { flakes(ctx, t, 0.5, "#fff3d0", 9, 70, 25, 2.5); return; }
    ctx.save();
    if (k > 0) { brushPath(ctx, k, 1, 5); ctx.rect(0, 0, 1080, 1920); ctx.clip("evenodd"); }
    rain(ctx, t, aWeather(t).rain);
    ctx.restore();
  },
};

void clamp;

// ---------- B: Dukkerne i vinduet (L3–L4) ----------
import { mannequin, qmark, spot, dummyHead } from "./props";
import { fillGrad, clouds } from "../paint/kit";
import { mixc } from "../paint/util";

const B_HVOR = wt(3, "hvor'");
const B_HJ = wt(3, "hjern'");
const B_HOV = wt(3, "hoved");
const B_HVOR2 = wt(3, "hvor?");
const B_SV = wt(4, "svært");
const B_FOR = wt(4, "forstå");
const B_TING = wt(4, "ting");

const shopWindow = (ctx: CanvasRenderingContext2D, t: number, lt: number) => {
  const push = 1 + lt * 0.018;
  ctx.save();
  ctx.translate(540, 1150); ctx.scale(push, push); ctx.translate(-540 - lt * 6, -1150);
  // facade (mørkegrøn træ-butiksfront) i skumring
  ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1920, [[0, "#1b2a3e"], [0.3, "#24344c"], [1, "#0e141f"]]);
  ctx.fillRect(-200, -200, 1500, 2400);
  clouds(ctx, t, 60, 500, "#4a5f80", 0.4, 21, 10, 10);
  // murværk over vinduet
  ctx.fillStyle = fillGrad(ctx, 0, 560, 0, 760, [[0, "#5a2a22"], [1, "#3a1c18"]]);
  ctx.fillRect(-200, 520, 1500, 260);
  // skiltebånd
  ctx.fillStyle = "#123326"; ctx.fillRect(-60, 690, 1200, 130);
  ctx.fillStyle = "#d9b25a"; ctx.font = "88px Anton"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.fillText("HOVEDSTADEN · TØJ", 540, 757);
  ctx.textAlign = "left";
  // vinduesrammen
  ctx.fillStyle = "#0f261d"; ctx.fillRect(40, 820, 1000, 960);
  // indre: varm butik
  const lit = clamp((lt - 0.0) / 0.3);
  ctx.fillStyle = fillGrad(ctx, 0, 860, 0, 1740, [[0, mixc("#3a2616", "#d58a3c", lit)], [0.55, mixc("#2a1a10", "#9a5a2a", lit)], [1, "#24140c"]]);
  ctx.fillRect(80, 860, 920, 880);
  // bagvæg: hylder med foldet tøj
  for (let r = 0; r < 3; r++) {
    ctx.fillStyle = "rgba(40,20,10,.55)"; ctx.fillRect(100, 930 + r * 120, 880, 10);
    for (let i = 0; i < 12; i++) {
      const cols = ["#2b3f78", "#7a2a22", "#d9ccb2", "#1f5a45", "#e0a040", "#3a3a48"];
      ctx.fillStyle = cols[(i * 5 + r) % cols.length]; ctx.globalAlpha = 0.7;
      ctx.fillRect(110 + i * 72, 890 + r * 120, 60, 38); ctx.globalAlpha = 1;
    }
  }
  // gulv-podie
  ctx.fillStyle = "#5a3418"; ctx.fillRect(80, 1600, 920, 140);
  ctx.fillStyle = "rgba(255,200,140,.18)"; ctx.fillRect(80, 1600, 920, 8);
  // spotlights tænder én ad gangen på "Hvor'"
  const spots = [220, 540, 860];
  spots.forEach((x, i) => {
    const a = clamp((t - B_HVOR - i * 0.12) / 0.15) * (0.85 + Math.sin(t * 13 + i) * 0.04);
    spot(ctx, x, 860, 1620, 30, 160, "#ffe2a8", a);
  });
  ctx.fillStyle = "rgba(20,8,4,.35)";
  for (const x of [250, 575, 890]) { ctx.beginPath(); ctx.ellipse(x, 1180, 120, 260, 0, 0, 7); ctx.fill(); }
  // dukkerne – skuldertræk på "forstå"
  const shrug = clamp((t - B_FOR + 0.05) / 0.25) * (1 - clamp((t - B_TING - 0.4) / 0.4) * 0.3);
  mannequin(ctx, 220, 1640, 640, "#2b3f78", "#1a1a22", shrug, 1);
  mannequin(ctx, 540, 1660, 680, "#8a2a20", "#22202a", shrug * 1.1, 1);
  mannequin(ctx, 860, 1640, 640, "#1f5a45", "#1a1a22", shrug * 0.9, 1);
  // "hjern'": lys på de tomme halse
  const neck = clamp((t - B_HJ) / 0.2) * (1 - clamp((t - B_HJ - 0.9) / 0.4));
  for (const [x, y, s] of [[220, 1640, 640], [540, 1660, 680], [860, 1640, 640]]) glow(ctx, x, y - s * 0.9, 70, "#fff4d8", 0.7 * neck);
  // "hoved": hovedet ligger væltet på podiet foran
  const hk = clamp((t - B_HOV) / 0.25);
  ctx.save(); ctx.translate(390, 1712); ctx.rotate(-1.3 + hk * 0.15); dummyHead(ctx, 0, 0, 110, hk); ctx.restore();
  glow(ctx, 390, 1700, 170, "#fff0c0", 0.7 * hk * (1 - clamp((t - B_HOV - 1.4) / 0.5)));
  // spørgsmålstegn over hver dukke fra "svært"
  [[220, 1000], [540, 960], [860, 1000]].forEach(([x, y], i) => {
    const a = clamp((t - B_SV - i * 0.1) / 0.18);
    const wob = Math.sin(t * 6 + i * 2) * 0.12;
    qmark(ctx, x, y - (1 - a) * 40, 150, "#e8452b", a, wob);
  });
  // glasrude: spejling af gaden + skrå lysstreg
  ctx.save(); ctx.globalCompositeOperation = "lighter";
  ctx.fillStyle = "rgba(120,150,200,.07)"; ctx.fillRect(80, 860, 920, 880);
  ctx.fillStyle = "rgba(255,255,255,.06)";
  ctx.beginPath(); ctx.moveTo(150, 860); ctx.lineTo(300, 860); ctx.lineTo(80, 1300); ctx.lineTo(80, 1080); ctx.fill();
  ctx.beginPath(); ctx.moveTo(700, 860); ctx.lineTo(760, 860); ctx.lineTo(420, 1740); ctx.lineTo(360, 1740); ctx.fill();
  ctx.restore();
  // sprosser
  ctx.fillStyle = "#0f261d"; ctx.fillRect(530, 820, 20, 960); ctx.fillRect(40, 1240, 1000, 14);
  // fortov + brødrenes spejling i ruden (silhuetter, svage)
  ctx.fillStyle = fillGrad(ctx, 0, 1780, 0, 1920, [[0, "#2a2a34"], [1, "#14141a"]]); ctx.fillRect(-100, 1780, 1300, 300);
  ctx.restore();
};

export const sceneB: Scene = {
  name: "dukker", from: 6.8, to: 9.85, band: "#d58a3c", dir: -1,
  base: (ctx, t, lt) => {
    shopWindow(ctx, t, lt);
    // "Hvor?": lommelygtekegle fejer hen over ruden
    const fk = lin(t, B_HVOR2 - 0.05, B_HVOR2 + 0.6);
    if (fk > 0 && fk < 1) {
      const x = 100 + fk * 900;
      glow(ctx, x, 1250, 260, "#fff8e0", 0.55 * Math.sin(fk * Math.PI));
    }
    vignette(ctx, 0.5);
  },
  top: (ctx, t) => { flakes(ctx, t, 0.4, "#ffe6b0", 33, 60, -12, 2); },
};


// ---------- C: Indenfor – fodlænken (L5) ----------
import { Proj } from "../paint/g3";
const C_UDE = wt(5, "udenfor");
const C_INDE = wt(5, "indenfor");
const C_FOD = wt(5, "fodlænk'");
const C_YEAH = wt(5, "yeah");
const C_SWITCH = C_INDE + 0.12;
const WIN: [number, number, number] = [-5.9, 9.4, 0];

const interior = (ctx: CanvasRenderingContext2D, t: number, k: number) => {
  // k: 0 = total af stuen, 1 = helt tæt på anklen
  const tv = 0.75 + Math.sin(t * 17) * 0.08 + Math.sin(t * 5.3) * 0.08;
  const z = 1 + ease(k) * 1.7;
  const fx = 720, fy = 1560; // anklens position
  ctx.save();
  ctx.translate(fx, fy); ctx.scale(z, z); ctx.translate(-fx + (1 - k) * 0, -fy);
  // bagvæg (mørk, kølig) + tapet-striber
  ctx.fillStyle = fillGrad(ctx, 0, 0, 1080, 0, [[0, "#1d3a3a"], [1, "#0c1416"]]);
  ctx.fillRect(-300, -300, 1700, 2500);
  ctx.fillStyle = "rgba(255,255,255,.025)";
  for (let x = -300; x < 1400; x += 70) ctx.fillRect(x, -300, 24, 2500);
  // vinduet i bagvæggen: regn og byens lys udenfor
  ctx.fillStyle = "#0b1426"; ctx.fillRect(600, 520, 360, 520);
  for (let i = 0; i < 14; i++) { ctx.fillStyle = `rgba(244,181,46,${0.3 + ((i * 7) % 5) / 10})`; ctx.fillRect(630 + ((i * 53) % 300), 760 + ((i * 97) % 240), 10, 14); }
  ctx.strokeStyle = "#2a2018"; ctx.lineWidth = 18; ctx.strokeRect(600, 520, 360, 520); ctx.fillStyle = "#2a2018"; ctx.fillRect(772, 520, 14, 520);
  // TV-skær fra venstre (blågrønt)
  glow(ctx, -60, 1100, 900, "#6fd0e0", 0.55 * tv);
  // sofa
  ctx.fillStyle = fillGrad(ctx, 0, 1080, 0, 1500, [[0, "#5a2c24"], [1, "#2a120e"]]);
  ctx.beginPath(); ctx.roundRect(60, 1080, 900, 220, 40); ctx.fill();
  ctx.fillStyle = fillGrad(ctx, 0, 1260, 0, 1480, [[0, "#6a3428"], [1, "#2a120e"]]);
  ctx.beginPath(); ctx.roundRect(40, 1260, 940, 220, 30); ctx.fill();
  ctx.fillStyle = "#3a1a14"; ctx.beginPath(); ctx.roundRect(20, 1140, 110, 360, 30); ctx.fill(); ctx.beginPath(); ctx.roundRect(900, 1140, 110, 360, 30); ctx.fill();
  // personen i sofaen (set fra siden, TV-lys på ansigtet), benene strakt ud mod skammel
  ctx.fillStyle = "#1c2230"; // hættetrøje
  ctx.beginPath(); ctx.ellipse(330, 1170, 120, 150, -0.25, 0, 7); ctx.fill();
  ctx.fillStyle = "#7a5038"; ctx.beginPath(); ctx.ellipse(260, 1010, 70, 82, -0.15, 0, 7); ctx.fill(); // hoved
  ctx.fillStyle = "#1a1210"; ctx.beginPath(); ctx.ellipse(275, 975, 76, 60, -0.2, Math.PI * 1.0, Math.PI * 2.1); ctx.fill(); // hår
  glow(ctx, 210, 1020, 90, "#8fe0f0", 0.45 * tv);
  // ben (jogging) strakt ud til skamlen
  ctx.strokeStyle = "#2b2f3c"; ctx.lineCap = "round"; ctx.lineWidth = 92;
  ctx.beginPath(); ctx.moveTo(400, 1300); ctx.quadraticCurveTo(560, 1360, 700, 1500); ctx.stroke();
  ctx.lineWidth = 84; ctx.strokeStyle = "#23263a";
  ctx.beginPath(); ctx.moveTo(380, 1340); ctx.quadraticCurveTo(540, 1440, 640, 1600); ctx.stroke();
  // skammel
  ctx.fillStyle = fillGrad(ctx, 0, 1620, 0, 1860, [[0, "#6a5a3a"], [1, "#2a2216"]]);
  ctx.beginPath(); ctx.roundRect(560, 1640, 420, 220, 30); ctx.fill();
  // sokker + sko
  ctx.fillStyle = "#e9e4da"; ctx.beginPath(); ctx.ellipse(770, 1560, 70, 40, 0.6, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(700, 1665, 66, 38, 0.8, 0, 7); ctx.fill();
  // FODLÆNKEN på anklen
  ctx.save(); ctx.translate(fx, fy); ctx.rotate(0.55);
  ctx.fillStyle = "#121214"; ctx.beginPath(); ctx.roundRect(-58, -30, 116, 60, 14); ctx.fill();
  ctx.fillStyle = "#1e1f24"; ctx.beginPath(); ctx.roundRect(-34, -40, 68, 80, 12); ctx.fill();
  ctx.strokeStyle = "rgba(255,255,255,.18)"; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-34, -40, 68, 80, 12); ctx.stroke();
  ctx.restore();
  const blink = (t > C_FOD - 0.02 ? Math.max(Math.exp(-(t - C_FOD) * 4), Math.exp(-Math.max(0, t - C_YEAH) * 4) * (t > C_YEAH ? 1 : 0)) : 0) + (Math.sin(t * 6) > 0.6 ? 0.5 : 0.1);
  glow(ctx, fx + 8, fy - 6, 90, "#6fe0a8", 0.9 * clamp(blink));
  glow(ctx, fx + 8, fy - 6, 14, "#eaffef", clamp(blink));
  ctx.restore();
};

export const sceneC: Scene = {
  name: "indenfor", from: 9.85, to: 13.3, band: "#2b3f78", dir: 1,
  base: (ctx, t, lt) => {
    if (t < C_SWITCH) {
      // udefra: kameraet kigger op på det oplyste vindue og flyver ind på "indenfor"
      const fly = easeIn01(lin(t, C_INDE - 0.35, C_SWITCH));
      const p0: [number, number, number] = [4.5, 1.5, -11], p1: [number, number, number] = [WIN[0], WIN[1], -1.4];
      const pos: [number, number, number] = [mix(p0[0], p1[0], fly), mix(p0[1], p1[1], fly), mix(p0[2], p1[2], fly)];
      const tg: [number, number, number] = [mix(-2.5, WIN[0], fly), mix(6.4, WIN[1], fly), mix(0.5, 0, fly)];
      const pj = new Proj({ p: pos, t: tg, f: 1500, cx: 540, cy: 1150 });
      drawCorner(ctx, t, pj, { night: 1, rain: 0.8, sun: 0, snow: 0, warm: 0 }, { breathAt: [C_UDE - 0.1], clock: 22.6, tvGlow: 1, windowLit: 1 });
      vignette(ctx, 0.5);
    } else if (t < C_FOD - 0.12) {
      const k = lin(t, C_SWITCH, C_FOD - 0.12);
      interior(ctx, t, ease(k) * 0.25);
      // vindueskarmen glider ud af billedet lige efter skiftet
      const wk = lin(t, C_SWITCH, C_SWITCH + 0.35);
      if (wk < 1) {
        ctx.save(); ctx.translate(540, 960); ctx.scale(1 + ease(wk) * 3, 1 + ease(wk) * 3); ctx.translate(-540, -960);
        ctx.fillStyle = "#e9dcc4"; ctx.globalAlpha = 1 - wk;
        ctx.fillRect(520, -200, 40, 2400); ctx.fillRect(-200, 940, 1480, 34);
        ctx.restore();
      }
      vignette(ctx, 0.55);
    } else {
      ankleClose(ctx, t, lin(t, C_FOD - 0.12, 13.3));
      vignette(ctx, 0.55);
    }
  },
  top: (ctx, t) => {
    if (t < C_SWITCH) rain(ctx, t, 0.8);
    else if (t >= C_FOD - 0.12) {
      // LED'en blinker grønt (skarpt lag oven på malingen)
      const k = lin(t, C_FOD - 0.12, 13.3); const z = 1 + k * 0.12;
      const a = -0.62, lx = 600 + Math.cos(a) * 40 - Math.sin(a) * -20, ly = 1250 + Math.sin(a) * 40 + Math.cos(a) * -20;
      const x = 540 + (lx - 540) * z, y = 1250 + (ly - 1250) * z;
      const b = ankleLed(t);
      glow(ctx, x, y, 220, "#6fe0a8", 0.8 * b);
      glow(ctx, x, y, 22, "#eaffef", b);
    }
  },
};

/** Nærbillede: ankel med fodlænke på en skammel, TV-lys fra venstre. */
const ankleClose = (ctx: CanvasRenderingContext2D, t: number, k: number) => {
  const tv = 0.75 + Math.sin(t * 17) * 0.08 + Math.sin(t * 5.3) * 0.08;
  const z = 1 + k * 0.12;
  ctx.save(); ctx.translate(540, 1250); ctx.scale(z, z); ctx.rotate(-0.03 + k * 0.03); ctx.translate(-540, -1250);
  // baggrund: mørk stue, sløret sofa
  ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1920, [[0, "#0e1a1c"], [0.5, "#1a2a2c"], [1, "#0a0f10"]]); ctx.fillRect(-100, -100, 1300, 2200);
  ctx.fillStyle = "rgba(90,40,30,.6)"; ctx.beginPath(); ctx.ellipse(300, 820, 520, 160, -0.1, 0, 7); ctx.fill();
  glow(ctx, -100, 900, 1100, "#6fd0e0", 0.45 * tv);
  // skammel (stofpolstret, set skråt fra oven)
  ctx.fillStyle = fillGrad(ctx, 0, 1380, 0, 1920, [[0, "#7a6440"], [1, "#2a2016"]]);
  ctx.beginPath(); ctx.moveTo(-80, 1420); ctx.lineTo(1180, 1340); ctx.lineTo(1180, 2000); ctx.lineTo(-80, 2000); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = "rgba(255,230,180,.12)"; ctx.lineWidth = 3;
  for (let i = 0; i < 9; i++) { ctx.beginPath(); ctx.moveTo(-80, 1470 + i * 55); ctx.lineTo(1180, 1390 + i * 55); ctx.stroke(); }
  // underben i joggingbukser kommer ind fra øverst til venstre
  ctx.fillStyle = fillGrad(ctx, 200, 700, 700, 1100, [[0, "#3a4052"], [1, "#22252f"]]);
  ctx.beginPath(); ctx.moveTo(-120, 560); ctx.lineTo(260, 470); ctx.lineTo(640, 1050); ctx.lineTo(430, 1200); ctx.closePath(); ctx.fill();
  // ribkant på buksen
  ctx.fillStyle = "#2a2e3a"; ctx.beginPath(); ctx.moveTo(430, 1200); ctx.lineTo(640, 1050); ctx.lineTo(690, 1120); ctx.lineTo(480, 1270); ctx.closePath(); ctx.fill();
  // ankel (hud) + hvid sok
  ctx.fillStyle = fillGrad(ctx, 480, 1200, 700, 1150, [[0, "#8a5a3e"], [1, "#b07650"]]);
  ctx.beginPath(); ctx.moveTo(480, 1270); ctx.lineTo(690, 1120); ctx.lineTo(760, 1210); ctx.lineTo(560, 1350); ctx.closePath(); ctx.fill();
  ctx.fillStyle = fillGrad(ctx, 560, 1350, 800, 1250, [[0, "#d8d2c6"], [1, "#f4efe6"]]);
  ctx.beginPath(); ctx.moveTo(560, 1350); ctx.lineTo(760, 1210); ctx.lineTo(830, 1300); ctx.lineTo(630, 1440); ctx.closePath(); ctx.fill();
  // sneaker
  ctx.fillStyle = fillGrad(ctx, 600, 1400, 1000, 1300, [[0, "#cfc9bd"], [1, "#fbf7ef"]]);
  ctx.beginPath(); ctx.moveTo(600, 1430); ctx.quadraticCurveTo(700, 1300, 840, 1280); ctx.quadraticCurveTo(1010, 1290, 1060, 1420); ctx.quadraticCurveTo(1000, 1520, 820, 1540); ctx.quadraticCurveTo(660, 1540, 600, 1430); ctx.fill();
  ctx.fillStyle = "#3a3a40"; ctx.beginPath(); ctx.moveTo(610, 1470); ctx.quadraticCurveTo(820, 1580, 1060, 1440); ctx.lineTo(1066, 1470); ctx.quadraticCurveTo(820, 1610, 606, 1500); ctx.fill();
  ctx.strokeStyle = "rgba(60,60,70,.5)"; ctx.lineWidth = 5;
  for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(740 + i * 34, 1310 + i * 8); ctx.lineTo(780 + i * 34, 1360 + i * 6); ctx.stroke(); }
  // FODLÆNKEN: gummirem om anklen + boks
  ctx.save(); ctx.translate(600, 1250); ctx.rotate(-0.62);
  ctx.fillStyle = "#151518"; ctx.beginPath(); ctx.roundRect(-30, -150, 60, 300, 18); ctx.fill();
  ctx.strokeStyle = "rgba(255,255,255,.12)"; ctx.lineWidth = 3;
  for (let i = -130; i < 140; i += 26) { ctx.beginPath(); ctx.moveTo(-26, i); ctx.lineTo(26, i); ctx.stroke(); }
  ctx.fillStyle = fillGrad(ctx, -90, -80, 90, 80, [[0, "#3a3c44"], [1, "#121318"]]);
  ctx.beginPath(); ctx.roundRect(-95, -70, 190, 140, 26); ctx.fill();
  ctx.strokeStyle = "rgba(200,220,230,.35)"; ctx.lineWidth = 4; ctx.beginPath(); ctx.roundRect(-95, -70, 190, 140, 26); ctx.stroke();
  ctx.fillStyle = "#0a0a0c"; ctx.beginPath(); ctx.arc(40, -20, 13, 0, 7); ctx.fill();
  ctx.restore();
  ctx.restore();
};
export const ankleLed = (t: number) => {
  if (t < C_FOD - 0.12) return 0;
  const b = Math.max(Math.exp(-Math.max(0, t - C_FOD) * 3), t > C_YEAH ? Math.exp(-(t - C_YEAH) * 3) : 0);
  return clamp(b + (Math.sin(t * 5) > 0.7 ? 0.45 : 0.08));
};
const easeIn01 = (k: number) => k * k * (3 - 2 * k);

// ---------- D: OUTSIDE – kameraet trækker ud gennem vinduet og op over byen (L6) ----------
const D_O1 = wt(6, "outside");
const D_O2 = wt(6, "outside", 1);
export const sceneD: Scene = {
  name: "outside", from: 13.3, to: 15.55, inT: "flash", band: "#f4b52e",
  base: (ctx, t, lt) => {
    const k = ease(lin(t, 13.3, 15.4));
    const pos: [number, number, number] = [mix(WIN[0] + 0.6, 14, k), mix(WIN[1] - 0.3, 21, k), mix(-4.2, -24, k)];
    const tg: [number, number, number] = [mix(WIN[0], -1.5, k), mix(WIN[1] - 0.2, 2.5, k), mix(0, 1.5, k)];
    const pj = new Proj({ p: pos, t: tg, f: 1500, cx: 540, cy: 1150, roll: (1 - k) * 0.08 });
    const lamp = t > D_O2 ? 1 : 0.6;
    drawCorner(ctx, t, pj, { night: 1, rain: 0.7, sun: 0, snow: 0, warm: 0 }, { clock: 22.7, tvGlow: 1, windowLit: 1 });
    // brødrene får et varmt lys på andet "outside"
    if (t > D_O2 - 0.05) { const s = pj.pt([1.3, 1.2, -0.7]); glow(ctx, s[0], s[1], 260 * lamp, "#ffd36b", 0.6 * Math.exp(-(t - D_O2) * 1.2)); }
    vignette(ctx, 0.5);
    void lt; void D_O1;
  },
  top: (ctx, t) => rain(ctx, t, 0.7),
};

export const HOOK: Scene[] = [sceneA, sceneB, sceneC, sceneD];
