// Hele billedet: penthouse i Rom om natten, én tagning. renderAt(ctx, t)
import { C, clamp, ease, easeOut, ellipse, glow, lerp, lin, mkCanvas, prog, pulse, rad, rnd, sparkle } from "./lib";
import { CHUNKS, EV, BEATS } from "./timing";
import { drawRome } from "./rome";
import { agenda, blender, bubble, chess, globe, note, phone, photo, stack, standard } from "./props";
import { hero, rival } from "./people";

const TAU = Math.PI * 2;
const DROP = 8.83; // beatet sætter ind
const last = (t: number, ...ts: number[]) => ts.filter((x) => x <= t).reduce((a, b) => Math.max(a, b), -99);
const pul = (t: number, d: number, ...ts: number[]) => Math.max(0, ...ts.map((x) => pulse(t, x, d)));

// ---------- kamera ----------
type Key = [number, number, number, number, number?];
const E = EV;
const KEYS: Key[] = [
  [0, 480, 1150, 2.3, 0],
  [7.7, 820, 1060, 0.95, 0],
  [E.bigA - 0.05, 880, 1060, 0.9, 0],
  [E.spA + 0.45, 1250, 1060, 0.72, 0],
  [E.blA - 0.3, 1200, 1060, 0.74, 0],
  [E.blA + 0.05, 500, 1180, 1.5, 0],
  [E.defA - 0.3, 530, 1180, 1.58, 0],
  [E.defA + 0.02, 2430, 1170, 1.12, 0],
  [E.monA - 0.35, 2450, 1150, 1.22, 0],
  [E.monA + 0.1, 810, 1395, 2.5, 0],
  [E.agA - 0.3, 850, 1395, 2.8, 0],
  [E.agA + 0.02, 1080, 1385, 2.45, 0],
  [E.rotA - 0.1, 1070, 1385, 2.55, 0],
  [E.bl2A + 0.1, 520, 1170, 1.35, TAU],
  [E.stdA - 0.3, 560, 1160, 1.3, TAU],
  [E.stdA + 0.15, 1250, 800, 1.2, TAU],
  [E.fartA - 0.15, 1260, 780, 1.28, TAU],
  [E.fartA + 0.15, 1180, 1190, 1.45, TAU],
  [E.normA - 0.3, 1170, 1195, 1.52, TAU],
  [E.normA + 0.05, 1600, 1010, 1.65, TAU],
  [E.std2A, 1600, 960, 2.15, TAU],
  [E.brutA - 0.12, 1600, 980, 2.05, TAU],
  [E.brutA + 0.05, 1580, 1150, 1.12, TAU],
  [E.lokA - 0.35, 1600, 1150, 1.18, TAU],
  [E.lokA + 0.02, 2740, 990, 1.85, TAU],
  [E.genA - 0.3, 2740, 995, 1.95, TAU],
  [E.genA + 0.05, 1960, 1260, 1.75, TAU],
  [E.optA + 0.25, 1990, 1330, 2.2, TAU],
  // omkvæd 2: bredere og vildere
  [E.bigB - 0.05, 1990, 1330, 2.3, TAU],
  [E.bigB + 0.25, 1300, 1020, 0.6, TAU],
  [E.spB + 0.7, 1260, 1030, 0.66, TAU],
  [E.blB - 0.28, 1200, 1040, 0.7, TAU],
  [E.blB + 0.05, 500, 1060, 1.2, TAU],
  [E.defB - 0.3, 520, 1060, 1.28, TAU],
  [E.defB + 0.02, 2465, 1190, 1.45, TAU],
  [E.surB + 0.5, 2470, 1110, 1.6, TAU],
  [E.monB - 0.3, 2470, 1110, 1.62, TAU],
  [E.monB + 0.1, 800, 1390, 2.2, TAU],
  [E.sendB + 0.3, 800, 1400, 3.0, TAU],
  [E.agB - 0.3, 810, 1400, 3.1, TAU],
  [E.agB + 0.02, 1085, 1380, 2.75, TAU],
  [E.rotB - 0.1, 1080, 1380, 2.8, TAU],
  [E.bl2B + 0.1, 1560, 1060, 1.05, TAU * 2],
  [E.stdB - 0.3, 1540, 1060, 1.08, TAU * 2],
  [E.stdB + 0.15, 1250, 700, 1.6, TAU * 2],
  [E.fartB - 0.15, 1255, 690, 1.65, TAU * 2],
  [E.fartB + 0.15, 1200, 1150, 1.2, TAU * 2],
  [E.normB - 0.3, 1200, 1150, 1.25, TAU * 2],
  [E.normB + 0.05, 1600, 1060, 1.35, TAU * 2],
  [E.std2B, 1610, 965, 2.3, TAU * 2],
  [E.brutB - 0.12, 1610, 975, 2.2, TAU * 2],
  [E.brutB + 0.05, 1560, 1150, 1.0, TAU * 2],
  [E.lokB - 0.35, 1570, 1150, 1.05, TAU * 2],
  [E.lokB + 0.02, 2760, 960, 2.25, TAU * 2],
  [E.genB - 0.3, 2760, 965, 2.35, TAU * 2],
  [E.genB + 0.05, 1960, 1200, 1.5, TAU * 2],
  [E.optB + 0.25, 1975, 1300, 2.25, TAU * 2],
  // snakker til mig
  [E.snak1 - 0.1, 2000, 1080, 0.82, TAU * 2],
  [E.vend - 0.3, 1920, 1070, 0.88, TAU * 2],
  [E.vend + 0.3, 1620, 1000, 1.08, TAU * 2],
  [E.mon1 - 0.2, 1480, 1010, 1.0, TAU * 2],
  [E.mon1 + 0.6, 1230, 1050, 1.12, TAU * 2],
  [E.glob1 - 0.25, 1240, 1050, 1.18, TAU * 2],
  [E.glob1 + 0.02, 2120, 1250, 2.25, TAU * 2],
  [E.stack - 0.3, 2110, 1255, 2.3, TAU * 2],
  [E.stack + 0.1, 1560, 1340, 1.3, TAU * 2],
  [E.hor + 0.4, 1600, 1340, 1.22, TAU * 2],
  [E.mon2 - 0.25, 1600, 1300, 1.2, TAU * 2],
  [E.mon2 + 0.05, 1240, 1010, 1.05, TAU * 2],
  [E.glob2 - 0.3, 1220, 1020, 1.12, TAU * 2],
  [E.glob2 + 0.02, 2120, 1245, 2.0, TAU * 2],
  [E.destroy - 0.3, 2115, 1245, 2.1, TAU * 2],
  [E.destroy + 0.2, 1200, 1030, 1.3, TAU * 2],
];
const DIVE0 = E.destroy + 0.2, DIVE1 = E.kolo;

const camAt = (t: number) => {
  let i = 0;
  while (i < KEYS.length - 2 && KEYS[i + 1][0] <= t) i++;
  const a = KEYS[i], b = KEYS[i + 1];
  const u = t <= a[0] ? 0 : t >= b[0] ? 1 : ease((t - a[0]) / (b[0] - a[0]));
  // zoom i log-rum, center så vi kører lige mod målet
  const za = a[3], zb = b[3];
  const z = Math.exp(lerp(Math.log(za), Math.log(zb), u));
  const w = Math.abs(1 / za - 1 / zb) < 1e-4 ? u : (1 / za - 1 / z) / (1 / za - 1 / zb);
  let x = lerp(a[1], b[1], w), y = lerp(a[2], b[2], w);
  const r = lerp(a[4] ?? 0, b[4] ?? 0, u);
  let zz = z;
  // dyk ud gennem vinduet
  const dv = ease(prog(t, DIVE0, DIVE1 - DIVE0));
  if (t > DIVE0) {
    zz = z * Math.exp(Math.log(6.5 / z) * dv);
    x = lerp(x, 1200, dv);
    y = lerp(y, 1020, dv);
  }
  return { x, y, z: zz, r, dive: dv };
};

// ---------- tekstur-cache ----------
let marble: HTMLCanvasElement | null = null;
let grains: HTMLCanvasElement[] = [];
const buildMarble = () => {
  const cv = mkCanvas(1200, 120);
  const c = cv.getContext("2d")!;
  c.fillStyle = lin(c, 0, 0, 0, 120, [
    [0, "#24232a"],
    [1, "#0c0b10"],
  ]);
  c.fillRect(0, 0, 1200, 120);
  for (let k = 0; k < 26; k++) {
    c.strokeStyle = `rgba(${200 + rnd(k) * 55},${170 + rnd(k * 2) * 50},${110 + rnd(k * 3) * 60},${0.12 + rnd(k * 4) * 0.3})`;
    c.lineWidth = 0.6 + rnd(k * 5) * 1.6;
    c.beginPath();
    let x = rnd(k * 7) * 1200, y = rnd(k * 9) * 120;
    c.moveTo(x, y);
    for (let s = 0; s < 14; s++) {
      x += 20 + rnd(k * 11 + s) * 60;
      y += (rnd(k * 13 + s) - 0.5) * 30;
      c.lineTo(x, y);
    }
    c.stroke();
  }
  return cv;
};
const buildGrain = () => {
  const out: HTMLCanvasElement[] = [];
  for (let g = 0; g < 4; g++) {
    const cv = mkCanvas(540, 960);
    const c = cv.getContext("2d")!;
    const im = c.createImageData(540, 960);
    for (let i = 0; i < im.data.length; i += 4) {
      const v = 128 + (rnd(i * 0.37 + g * 999.1) - 0.5) * 255;
      im.data[i] = im.data[i + 1] = im.data[i + 2] = v;
      im.data[i + 3] = 255;
    }
    c.putImageData(im, 0, 0);
    out.push(cv);
  }
  return out;
};

// ---------- rummet ----------
const WIN = { x0: 250, x1: 2150, y0: 0, y1: 1350 };
const MULL = [880, 1520];
const PEND = [650, 1250, 1850];
const TOP0 = 1395, TOP1 = 1462; // bordpladens bag- og forkant

const wallPath = (c: C) => {
  c.beginPath();
  c.rect(-1400, -1400, 5200, 3200);
  c.rect(WIN.x0, WIN.y0, WIN.x1 - WIN.x0, WIN.y1 - WIN.y0);
};

const drawRoomBack = (c: C, t: number, L: number, door: number) => {
  // væg
  c.save();
  wallPath(c);
  c.fillStyle = lin(c, 0, -700, 0, 1800, [
    [0, "#060506"],
    [0.4, "#1b1411"],
    [1, "#0d0a09"],
  ]);
  c.fill("evenodd");
  c.restore();
  // lodrette træpaneler til højre
  for (let k = 0; k < 14; k++) {
    const x = 2180 + k * 70;
    if (x > 2300 && x < 2630) continue;
    c.fillStyle = k % 2 ? "rgba(255,200,150,.025)" : "rgba(0,0,0,.18)";
    c.fillRect(x, -200, 34, 1900);
  }
  for (let k = 0; k < 4; k++) {
    c.fillStyle = k % 2 ? "rgba(255,200,150,.025)" : "rgba(0,0,0,.18)";
    c.fillRect(-200 + k * 110, -200, 50, 1900);
  }
  // loft
  c.fillStyle = "#040304";
  c.fillRect(-1400, -1400, 5200, 1340);
  c.fillStyle = "rgba(255,200,140,.08)";
  c.fillRect(-1400, -64, 5200, 6);
  // døråbning
  const dx0 = 2330, dx1 = 2600, dy0 = 520, dy1 = 1700;
  c.fillStyle = "#050608";
  c.fillRect(dx0, dy0, dx1 - dx0, dy1 - dy0);
  if (door > 0) {
    c.fillStyle = lin(c, 0, dy0, 0, dy1, [
      [0, `rgba(120,150,210,${0.55 * door})`],
      [1, `rgba(40,50,80,${0.8 * door})`],
    ]);
    c.fillRect(dx0, dy0, dx1 - dx0, dy1 - dy0);
    // gang med perspektiv
    c.fillStyle = `rgba(200,220,255,${0.35 * door})`;
    c.fillRect(dx0 + 90, dy0 + 140, 90, 520);
    glow(c, (dx0 + dx1) / 2, dy0 + 300, 400, "rgba(150,180,255,1)", 0.35 * door);
  }
  c.strokeStyle = "#2a201a";
  c.lineWidth = 16;
  c.strokeRect(dx0, dy0, dx1 - dx0, dy1 - dy0);
  // gulv til højre for øen
  c.fillStyle = lin(c, 0, 1700, 0, 2400, [
    [0, "#140e0b"],
    [1, "#060404"],
  ]);
  c.fillRect(2150, 1700, 1700, 800);
  if (door > 0) {
    c.fillStyle = `rgba(150,180,255,${0.15 * door})`;
    c.beginPath();
    c.moveTo(dx0, 1700);
    c.lineTo(dx1, 1700);
    c.lineTo(dx1 + 200, 2100);
    c.lineTo(dx0 - 120, 2100);
    c.fill();
  }
  // sokkel-lys
  c.fillStyle = `rgba(255,180,100,${0.25 * L})`;
  c.fillRect(2150, 1694, 1700, 5);
};

const drawWindowFrame = (c: C, t: number, L: number) => {
  c.fillStyle = "#0a0a0c";
  const fw = 26;
  c.fillRect(WIN.x0 - fw, WIN.y0 - fw, WIN.x1 - WIN.x0 + fw * 2, fw);
  c.fillRect(WIN.x0 - fw, WIN.y1, WIN.x1 - WIN.x0 + fw * 2, fw);
  c.fillRect(WIN.x0 - fw, WIN.y0, fw, WIN.y1 - WIN.y0);
  c.fillRect(WIN.x1, WIN.y0, fw, WIN.y1 - WIN.y0);
  for (const m of MULL) c.fillRect(m - 9, WIN.y0, 18, WIN.y1 - WIN.y0);
  c.fillRect(WIN.x0, 430, WIN.x1 - WIN.x0, 12);
  // kant-lys på rammen
  c.fillStyle = "rgba(255,190,130,.12)";
  for (const m of MULL) c.fillRect(m - 9, WIN.y0, 3, WIN.y1 - WIN.y0);
  // spejlinger af lamperne i glasset
  for (const px of PEND) {
    glow(c, px + 30, 330, 90, "rgba(255,200,140,1)", 0.18 * L);
  }
  c.save();
  c.globalCompositeOperation = "lighter";
  c.fillStyle = "rgba(160,180,255,.035)";
  for (let k = 0; k < 5; k++) {
    const x = WIN.x0 + 150 + k * 420;
    c.beginPath();
    c.moveTo(x, WIN.y0);
    c.lineTo(x + 90, WIN.y0);
    c.lineTo(x - 260, WIN.y1);
    c.lineTo(x - 350, WIN.y1);
    c.fill();
  }
  c.restore();
};

const drawPendants = (c: C, t: number, L: number) => {
  for (let i = 0; i < PEND.length; i++) {
    const x = PEND[i] + Math.sin(t * 0.7 + i) * 3;
    const y = 180;
    c.strokeStyle = "#0b0b0b";
    c.lineWidth = 4;
    c.beginPath();
    c.moveTo(PEND[i], -400);
    c.lineTo(x, y - 60);
    c.stroke();
    // messing-skærm
    c.fillStyle = lin(c, x - 80, 0, x + 80, 0, [
      [0, "#3a2508"],
      [0.35, "#d9a441"],
      [0.5, "#fff0b8"],
      [0.65, "#b8862c"],
      [1, "#2a1a06"],
    ]);
    c.beginPath();
    c.moveTo(x - 14, y - 62);
    c.quadraticCurveTo(x - 80, y - 40, x - 86, y + 18);
    c.lineTo(x + 86, y + 18);
    c.quadraticCurveTo(x + 80, y - 40, x + 14, y - 62);
    c.fill();
    c.fillStyle = L > 0.05 ? `rgba(255,244,215,${0.4 + 0.6 * L})` : "#2a2418";
    ellipse(c, x, y + 18, 84, 12);
    c.fill();
    glow(c, x, y + 30, 170, "rgba(255,210,140,1)", 0.75 * L);
  }
};

const drawCones = (c: C, t: number, L: number) => {
  if (L <= 0.02) return;
  c.save();
  c.globalCompositeOperation = "lighter";
  for (const x of PEND) {
    const g = c.createLinearGradient(0, 200, 0, 1440);
    g.addColorStop(0, `rgba(255,205,140,${0.16 * L})`);
    g.addColorStop(1, "rgba(255,205,140,0)");
    c.fillStyle = g;
    c.beginPath();
    c.moveTo(x - 80, 205);
    c.lineTo(x + 80, 205);
    c.lineTo(x + 330, 1440);
    c.lineTo(x - 330, 1440);
    c.fill();
    // lyspøl på bordet
    c.fillStyle = rad(c, x, 1430, 10, 360, [
      [0, `rgba(255,210,150,${0.3 * L})`],
      [1, "rgba(255,210,150,0)"],
    ]);
    c.fillRect(x - 360, 1380, 720, 100);
    // støv i lyset
    for (let k = 0; k < 26; k++) {
      const yy = 260 + ((rnd(k * 3 + x) * 1150 + t * (12 + rnd(k) * 18)) % 1150);
      const spread = 80 + (yy - 205) / 1235 * 250;
      const xx = x + (rnd(k * 7 + x) - 0.5) * 2 * spread + Math.sin(t * 0.8 + k) * 12;
      c.fillStyle = `rgba(255,235,200,${(0.25 + 0.5 * rnd(k * 5)) * L})`;
      ellipse(c, xx, yy, 2.2, 2.2);
      c.fill();
    }
  }
  c.restore();
};

const drawCounter = (c: C, t: number, L: number) => {
  if (!marble) marble = buildMarble();
  const x0 = 60, x1 = 2230;
  // bordplade (perspektiv: bagkant smallere)
  c.save();
  c.beginPath();
  c.moveTo(x0 + 30, TOP0);
  c.lineTo(x1 - 30, TOP0);
  c.lineTo(x1, TOP1);
  c.lineTo(x0, TOP1);
  c.closePath();
  c.clip();
  c.drawImage(marble, x0, TOP0, x1 - x0, TOP1 - TOP0);
  c.drawImage(marble, x0 + 1100, TOP0, x1 - x0, TOP1 - TOP0);
  c.fillStyle = lin(c, 0, TOP0, 0, TOP1, [
    [0, "rgba(0,0,0,.35)"],
    [1, "rgba(255,230,200,.05)"],
  ]);
  c.fillRect(x0, TOP0, x1 - x0, TOP1 - TOP0);
  c.restore();
  // forkant (tykkelse)
  c.fillStyle = lin(c, 0, TOP1, 0, TOP1 + 30, [
    [0, "#3a3640"],
    [1, "#0d0c10"],
  ]);
  c.fillRect(x0, TOP1, x1 - x0, 30);
  c.fillStyle = `rgba(255,235,200,${0.25 + 0.3 * L})`;
  c.fillRect(x0, TOP1, x1 - x0, 2.5);
  // front: sort riflet træ
  c.fillStyle = lin(c, 0, TOP1 + 30, 0, 2100, [
    [0, "#0c0a0a"],
    [1, "#040303"],
  ]);
  c.fillRect(x0, TOP1 + 30, x1 - x0, 2100 - TOP1);
  for (let x = x0 + 10; x < x1; x += 34) {
    c.fillStyle = "rgba(255,210,160,.035)";
    c.fillRect(x, TOP1 + 40, 12, 2000 - TOP1);
  }
  // messinglist
  c.fillStyle = lin(c, 0, TOP1 + 40, 0, TOP1 + 52, [
    [0, "#f2d27a"],
    [1, "#6a4612"],
  ]);
  c.fillRect(x0, TOP1 + 40, x1 - x0, 10);
  // LED under
  glow(c, (x0 + x1) / 2, 2090, 1200, "rgba(255,170,80,1)", 0.12 * L);
};

// ---------- tekst ----------
const textLayer = (c: C, t: number) => {
  const ch = CHUNKS.find((k) => t >= k.t0 - 0.15 && t < k.t1);
  // mørk bånd bag teksten
  c.fillStyle = lin(c, 0, 0, 0, 820, [
    [0, "rgba(0,0,0,.6)"],
    [0.6, "rgba(0,0,0,.28)"],
    [1, "rgba(0,0,0,0)"],
  ]);
  c.fillRect(0, 0, 1080, 820);
  if (!ch) return;
  const fade = clamp((ch.t1 - t) / 0.12) * clamp((t - ch.t0 + 0.15) / 0.12);
  const small = ch.words.filter((w) => !w.key);
  const keys = ch.words.filter((w) => w.key);
  const LEAD = 0.04;
  const wordA = (wt: number) => (t >= wt - LEAD ? 1 : 0.2);
  const pop = (wt: number) => 1 + 0.15 * (1 - easeOut((t - wt + LEAD) / 0.12)) * (t >= wt - LEAD ? 1 : 0);
  c.save();
  c.globalAlpha = fade;
  c.textBaseline = "alphabetic";
  // lille linje
  let y = keys.length ? 360 : 470;
  if (small.length) {
    const fs = keys.length ? 88 : 120;
    const parts = small.map((w) => ({ w, font: w.it ? `italic ${fs * 0.95}px Playfair` : `${fs}px Anton`, txt: w.it ? w.w.toLowerCase() : w.w.toUpperCase() }));
    const gap = fs * 0.28;
    const widths = parts.map((p) => {
      c.font = p.font;
      return c.measureText(p.txt).width;
    });
    let total = widths.reduce((a, b) => a + b, 0) + gap * (parts.length - 1);
    const sc = Math.min(1, 980 / total);
    total *= sc;
    let x = 540 - total / 2;
    parts.forEach((p, i) => {
      const a = wordA(p.w.t);
      const s = pop(p.w.t) * sc;
      c.save();
      c.translate(x + (widths[i] * sc) / 2, y);
      c.scale(s, s);
      c.font = p.font;
      c.textAlign = "center";
      c.fillStyle = "rgba(0,0,0,.6)";
      c.fillText(p.txt, 3, 6);
      c.globalAlpha = fade * a;
      c.fillStyle = p.w.it ? "#ffbf73" : "#f6f1e8";
      c.fillText(p.txt, 0, 0);
      c.restore();
      x += widths[i] * sc + gap * sc;
    });
    y += keys.length ? 200 : 0;
  } else y = 520;
  // nøgleord: stor Anton med guld-gradient + glød
  for (const k of keys) {
    const txt = k.it ? k.w.toLowerCase() : k.w.toUpperCase();
    let fs = 210;
    c.font = `${fs}px Anton`;
    let w = c.measureText(txt).width;
    if (w > 1000) {
      fs = (fs * 1000) / w;
      w = 1000;
    }
    const a = wordA(k.t);
    const s = pop(k.t);
    c.save();
    c.translate(540, y);
    c.scale(s, s);
    c.font = `${fs}px Anton`;
    c.textAlign = "center";
    c.globalAlpha = fade * (a < 1 ? 0.18 : 1);
    if (a >= 1) {
      c.shadowColor = "rgba(255,170,60,.65)";
      c.shadowBlur = 40;
    }
    if (a >= 1) {
      const g = c.createLinearGradient(0, -fs * 0.8, 0, 0);
      g.addColorStop(0, "#fff3d6");
      g.addColorStop(0.5, "#ffd28a");
      g.addColorStop(1, "#e59a43");
      c.fillStyle = g;
    } else c.fillStyle = "#d8d2c6";
    c.fillText(txt, 0, 0);
    c.shadowBlur = 0;
    // lys-sweep over ordet (vandret gradient-stribe, kun på bogstaverne)
    const sw = clamp((t - k.t) / 0.55);
    if (a >= 1 && sw < 1) {
      const sx = -w / 2 - 120 + sw * (w + 240);
      const g2 = c.createLinearGradient(sx - 90, 0, sx + 90, 0);
      g2.addColorStop(0, "rgba(255,255,255,0)");
      g2.addColorStop(0.5, "rgba(255,255,255,.75)");
      g2.addColorStop(1, "rgba(255,255,255,0)");
      c.fillStyle = g2;
      c.globalCompositeOperation = "lighter";
      c.globalAlpha = fade * 0.6;
      c.fillText(txt, 0, 0);
    }
    c.restore();
    y += fs * 0.95;
  }
  c.restore();
};

// ---------- intro-titel og outro ----------
const titleCard = (c: C, t: number) => {
  // intro: AZARZAH / Big Spender
  const op = clamp((t - 2.2) / 0.6) * (1 - clamp((t - 7.4) / 0.5));
  const draw = (o: number, y: number, size: number) => {
    if (o <= 0) return;
    c.save();
    c.globalAlpha = o;
    c.textAlign = "center";
    c.font = `${size}px Anton`;
    c.fillStyle = "#f4f1ea";
    c.shadowColor = "rgba(0,0,0,.8)";
    c.shadowBlur = 24;
    const name = "AZARZAH";
    // spatieret
    const sp = size * 0.32;
    let w = 0;
    for (const ch of name) w += c.measureText(ch).width + sp;
    w -= sp;
    let x = 540 - w / 2;
    c.textAlign = "left";
    for (const ch of name) {
      c.fillText(ch, x, y);
      x += c.measureText(ch).width + sp;
    }
    c.shadowBlur = 0;
    c.fillStyle = "#ff9a3c";
    c.fillRect(540 - 70, y + 34, 140, 5);
    c.textAlign = "center";
    c.font = `italic ${size * 0.78}px Playfair`;
    c.fillStyle = lin(c, 0, y + 60, 0, y + 60 + size * 0.8, [
      [0, "#fff3d6"],
      [1, "#e59a43"],
    ]);
    c.shadowColor = "rgba(255,170,60,.6)";
    c.shadowBlur = 30;
    c.fillText("Big Spender", 540, y + 60 + size * 0.75);
    c.restore();
  };
  draw(op, 430, 120);
  // outro
  const ot = t - (EV.kolo + 1.6);
  if (ot > 0) {
    const fadeAll = 1 - clamp((t - 54.2) / 0.7);
    draw(clamp(ot / 0.6) * fadeAll * (1 - 0.0), 420, 132);
    const lt = ot - 2.2;
    if (lt > 0) {
      c.fillStyle = `rgba(6,6,10,${0.82 * easeOut(lt / 0.6) * fadeAll})`;
      c.fillRect(0, 760, 1080, 1160);
      const rows: [string, string, string][] = [
        ["♥", "LIKE", "hvis den ramte"],
        ["✓", "FØLG", "for mere"],
        ["✎", "SKRIV", "hvad du synes"],
      ];
      rows.forEach(([ic, a, b], i) => {
        const k = easeOut((lt - 0.3 - i * 0.22) / 0.4) * fadeAll;
        if (k <= 0) return;
        c.save();
        c.globalAlpha = k;
        const x = 230 - (1 - k) * 40, y = 1080 + i * 140;
        c.fillStyle = i === 0 ? "#ffb347" : "#f4f1ea";
        ellipse(c, x + 30, y - 28, 30, 30);
        c.fill();
        c.fillStyle = "#0b0b10";
        c.font = "34px sans-serif";
        c.textAlign = "center";
        c.fillText(ic, x + 30, y - 16);
        c.textAlign = "left";
        c.font = "84px Anton";
        c.fillStyle = "#f4f1ea";
        c.fillText(a, x + 84, y);
        const aw = c.measureText(a).width;
        c.font = "italic 36px Playfair";
        c.fillStyle = "#d9d2c2";
        c.fillText(b, x + 84 + aw + 22, y - 8);
        c.restore();
      });
    }
  }
};

// ---------- hovedfunktion ----------
export const renderAt = (c: C, t: number) => {
  if (!grains.length) grains = buildGrain();
  const W = 1080, H = 1920;
  c.setTransform(1, 0, 0, 1, 0, 0);
  c.globalAlpha = 1;
  c.globalCompositeOperation = "source-over";
  c.fillStyle = "#030305";
  c.fillRect(0, 0, W, H);

  // tilstande
  const L = t < EV.azar ? 0.05 : clamp((t - EV.azar) / 0.25) * (t - EV.azar < 0.4 ? (Math.sin((t - EV.azar) * 60) > -0.3 ? 1 : 0.3) : 1);
  const hits = [EV.bigA, EV.spA, EV.blA, EV.surA, EV.sendA, EV.sp2A, EV.bl2A, EV.stdA, EV.fartA, EV.brutA, EV.optA, EV.bigB, EV.spB, EV.blB, EV.surB, EV.sendB, EV.sp2B, EV.bl2B, EV.stdB, EV.fartB, EV.brutB, EV.optB, EV.kend, EV.vend, EV.mon1, EV.glob1, EV.hor, EV.mon2, EV.glob2, EV.destroy, EV.rom];
  const hit = pul(t, 0.35, ...hits);
  const big = pul(t, 0.5, EV.bigA, EV.bigB, EV.brutA, EV.brutB, EV.kolo);
  let beat = 0;
  if (t > DROP && t < EV.kolo + 1) for (const b of BEATS) if (b <= t && t - b < 0.3) beat = Math.max(beat, pulse(t, b, 0.18));
  const cam = camAt(t);
  const shakeAmt = big * 16 + hit * 4 + pul(t, 0.6, EV.kolo) * 20;
  const z = cam.z * (1 + beat * 0.012 + hit * 0.035 + big * 0.05);
  const hx = Math.sin(t * 0.9) * 6 + Math.sin(t * 2.3) * 3 + Math.sin(t * 47) * shakeAmt;
  const hy = Math.cos(t * 0.7) * 5 + Math.cos(t * 41) * shakeAmt;

  const door = clamp((t - EV.defA + 0.3) / 0.3);
  const view = {
    t,
    lit: 0.5 + 0.5 * clamp((t - EV.mon1) / 0.4),
    beams: clamp((t - EV.mon1) / 0.5) * (0.6 + 0.4 * clamp((t - EV.mon2) / 0.4)),
    speed: 0.08 + pul(t, 1.2, EV.fartA, EV.fartB) * 1.2,
    fireworks: t > EV.kolo - 0.7 ? t - EV.kolo + 0.25 : -1,
    flash: pul(t, 0.6, EV.kolo),
  };

  c.save();
  c.translate(540 + hx, 960 + hy);
  c.rotate(cam.r);
  c.scale(z, z);
  c.translate(-cam.x, -cam.y);

  // --- udsigt gennem vinduet ---
  c.save();
  c.beginPath();
  c.rect(WIN.x0, WIN.y0, WIN.x1 - WIN.x0, WIN.y1 - WIN.y0);
  if (cam.dive < 0.98) c.clip();
  const Veff = lerp(1.35, 2.05, ease(clamp((t - DIVE0) / (DIVE1 - DIVE0)))) * (1 + 0.04 * clamp((t - EV.kolo) / 6));
  const kDepth = Math.pow(1.0 / z, 0.45);
  const k = lerp(kDepth, Veff / z, cam.dive);
  c.translate(cam.x, cam.y);
  c.scale(k, k);
  c.translate(-cam.x, -cam.y);
  c.translate((cam.x - 1200) * 0.35 * (1 - cam.dive), (cam.y - 1000) * 0.22 * (1 - cam.dive));
  drawRome(c, view);
  c.restore();

  if (cam.dive < 0.995) {
    drawRoomBack(c, t, L, door);
    // rivaler i døren
    const rp = (x: number) => clamp((t - x + 0.1) / 0.25);
    const pose = t < EV.defB ? rp(EV.surA) * (1 - clamp((t - EV.surA - 1.6) / 0.3)) : rp(EV.surB);
    rival(c, 2395, 1700, 1000, t, pose, 1, door);
    rival(c, 2555, 1700, 960, t + 0.4, pose, -1, door * 0.95);
    photo(c, 2760, 960, t, Math.max(clamp((t - EV.lokA) / 0.3), 0) * (0.7 + 0.3 * pul(t, 0.8, EV.lokA, EV.lokB) + 0.3));
    drawWindowFrame(c, t, L);
    // standarten bag disken
    standard(c, 1250, t, clamp((t - EV.stdA + 0.05) / 0.5), pul(t, 1, EV.stdA, EV.stdB, EV.std2A, EV.std2B));
    drawCounter(c, t, L);
    // helten (kun over bordets bagkant + næverne)
    c.save();
    c.beginPath();
    c.rect(-2000, -3000, 6000, 3000 + TOP0 + 3);
    c.rect(1380, TOP0 + 3, 440, 70);
    c.clip();
    hero(c, 1600, 1080, {
      t,
      turn: clamp((t - EV.vend + 0.1) / 0.45),
      smile: 0.25 + 0.75 * pul(t, 1.3, EV.spA, EV.sp2A, EV.spB, EV.sp2B, EV.normA, EV.normB, EV.optA, EV.optB),
      glint: pul(t, 0.9, EV.normA, EV.std2A, EV.normB, EV.std2B, EV.bigB),
      slam: Math.max(clamp((t - EV.brutA + 0.15) / 0.3) * (t < EV.brutA + 0.2 ? 1 : 0), clamp((t - EV.brutB + 0.15) / 0.3) * (t < EV.brutB + 0.2 && t > EV.brutB - 0.2 ? 1 : 0)),
      talk: 0,
      lift: 0,
    });
    c.restore();
    // ting på bordet
    const spin = t < DROP ? 0.02 : 0.3 + 0.7 * pul(t, 1.4, EV.blA, EV.bl2A, EV.blB, EV.bl2B, EV.rotA, EV.rotB);
    const fill = t < EV.blA - 0.1 ? 0.05 : 0.1 + 0.8 * easeOut((t - EV.blA + 0.1) / 0.8);
    blender(c, 480, t, { on: L, spin, fill, over: t > EV.blB - 0.1 ? clamp((t - EV.blB + 0.1) / 0.2) * (1 - clamp((t - EV.blB - 3) / 0.6)) : 0, led: t < DROP ? 0.2 : 1 });
    // sedler der falder i blenderen
    for (const tb of [EV.blA, EV.blB]) {
      const dt = t - tb + 0.25;
      if (dt > 0 && dt < 1.1)
        for (let i = 0; i < 12; i++) {
          const p = clamp((dt - i * 0.04) / 0.6);
          if (p <= 0 || p >= 1) continue;
          note(c, 480 + (rnd(i) - 0.5) * 140 * (1 - p), lerp(500, 980, p * p), 70, i + p * 5, Math.cos(p * 9 + i), 1);
        }
    }
    const sendT = last(t, EV.sendA, EV.sendB);
    const callT = last(t, EV.callA, EV.callB);
    const sent = sendT > 0 && t - sendT < 3.5 && callT < sendT ? clamp((t - sendT + 0.05) / 0.25) : 0;
    const call = callT > 0 && t - callT < 2.2 ? clamp((t - callT + 0.05) / 0.2) * (1 - clamp((t - callT - 1.9) / 0.3)) : 0;
    phone(c, 800, 1430, t, { sent, call, ring: call, amount: t < EV.bigB ? "250.000 KR" : "1.000.000 KR" });
    const agT = last(t, EV.agA, EV.agB);
    const agOpen = agT > 0 ? clamp((t - agT + 0.45) / 0.4) * (1 - clamp((t - agT - 1.6) / 0.4)) : 0;
    const agT2 = Math.max(agT, t < EV.agA - 0.45 ? -99 : t < EV.agB - 0.45 ? EV.agA : EV.agB);
    agenda(c, 1080, 1428, t, {
      open: agT2 > 0 ? clamp((t - agT2 + 0.45) / 0.4) * (1 - clamp((t - agT2 - 1.6) / 0.4)) : agOpen,
      flip: agT2 > 0 && t > agT2 - 0.2 && t < agT2 + 0.7 ? 1 : 0,
      stamp: agT2 > 0 && t > agT2 + 0.05 ? clamp((t - agT2 - 0.05) / 1) * (1 - clamp((t - agT2 - 1.5) / 0.3)) + (t - agT2 - 0.05 > 1 && t - agT2 < 1.5 ? 0 : 0) : 0,
    });
    const genT = t < EV.bigB ? EV.genA : EV.genB;
    const optT = t < EV.bigB ? EV.optA : EV.optB;
    chess(c, 1930, 1440, t, {
      holo: clamp((t - genT + 0.1) / 0.6) * (1 - clamp((t - optT - 1.4) / 0.5)),
      fall: clamp((t - optT) / 0.4),
    });
    const gT = last(t, EV.glob1, EV.glob2);
    globe(c, 2125, 1250, t, {
      spin: t * 0.4 + (t > EV.glob1 ? 7 * easeOut((t - EV.glob1) / 1.4) : 0) + (t > EV.glob2 ? 7 * easeOut((t - EV.glob2) / 1.4) : 0),
      net: gT > 0 ? clamp((t - gT) / 0.3) * (0.6 + 0.4 * pulse(t, gT, 1)) : 0,
    });
    // pengebundter i en vandret række
    for (let i = 0; i < 8; i++) {
      const ti = EV.stack - 0.1 + i * 0.16;
      const p = easeOut((t - ti) / 0.3);
      if (p <= 0) continue;
      stack(c, 1180 + i * 125 + (1 - p) * 220, 1452, 1, p);
    }
    drawPendants(c, t, L);
    drawCones(c, t, L);
    // taleobler
    const pop = (tt: number) => (t < tt ? 0 : clamp((t - tt) / 0.25)) * (1 - clamp((t - EV.vend - 0.05) / 0.15));
    bubble(c, 2210, 730, "BROR!", pop(EV.snak1), 1);
    bubble(c, 2020, 890, "HUSKER DU MIG?", pop(EV.snak1 + 0.45), -1);
    bubble(c, 2240, 1060, "MIN MAND!", pop(EV.kend), 1);
    bubble(c, 1990, 1220, "VI ER JO VENNER", pop(EV.snak2), -1);
    bubble(c, 2330, 1250, "HEY!", pop(EV.snak2 + 0.4), 1);
    // ord-glimt ved "pop"
    if (t > EV.vend && t < EV.vend + 0.35) {
      for (const [bx, by] of [[2210, 730], [2020, 890], [2240, 1060], [1990, 1220], [2330, 1250]]) sparkle(c, bx, by, 120, 1 - (t - EV.vend) / 0.35);
    }
    // penge-regn (omkvæd 2)
    const rt = t - EV.bigB + 0.1;
    if (rt > 0 && rt < 6) {
      const ra = clamp(rt / 0.2) * (1 - clamp((rt - 4.8) / 1.2));
      for (let i = 0; i < 70; i++) {
        const sp = 380 + rnd(i * 3) * 300;
        const yy = -500 + ((rt * sp + rnd(i * 5) * 2600) % 2600);
        const xx = -100 + rnd(i * 7) * 2800 + Math.sin(rt * 2 + i) * 60;
        note(c, xx, yy, 80, rt * (1 + rnd(i)) * 3 + i, Math.cos(rt * 5 + i), ra * 0.95);
      }
    }
    // mørke før lyset tændes (vinduet undtaget)
    if (L < 1) {
      c.save();
      wallPath(c);
      c.fillStyle = `rgba(2,2,6,${0.6 * (1 - L)})`;
      c.fill("evenodd");
      c.restore();
    }
  }
  c.restore();

  // --- skærm-rum: glimt, efterbehandling ---
  const flashes: [number, string, number, number][] = [
    [EV.bigA, "255,240,210", 0.45, 0.35],
    [EV.surA, "255,255,255", 0.3, 0.3],
    [EV.stdA, "255,210,120", 0.45, 0.5],
    [EV.brutA, "255,255,255", 0.25, 0.25],
    [EV.bigB, "255,220,140", 0.6, 0.5],
    [EV.surB, "255,255,255", 0.3, 0.3],
    [EV.stdB, "255,210,120", 0.4, 0.5],
    [EV.brutB, "255,255,255", 0.25, 0.25],
    [EV.mon1, "255,210,140", 0.4, 0.6],
    [EV.mon2, "255,210,140", 0.4, 0.6],
    [EV.kolo, "255,235,190", 0.9, 0.7],
  ];
  c.save();
  c.globalCompositeOperation = "lighter";
  for (const [ft, col, s, d] of flashes) {
    const a = pulse(t, ft, d) * s;
    if (a > 0.005) {
      c.fillStyle = `rgba(${col},${a})`;
      c.fillRect(0, 0, W, H);
    }
  }
  c.restore();
  // RGB-split på hits
  const rgb = hit * 0.9 + big;
  if (rgb > 0.08) {
    c.save();
    c.globalCompositeOperation = "lighter";
    c.globalAlpha = Math.min(0.28, rgb * 0.22);
    const off = 6 + rgb * 10;
    c.drawImage(c.canvas, off, 0);
    c.drawImage(c.canvas, -off, 0);
    c.restore();
  }
  textLayer(c, t);
  titleCard(c, t);
  // vignet
  c.fillStyle = rad(c, 540, 1000, 520, 1250, [
    [0, "rgba(0,0,0,0)"],
    [1, "rgba(0,0,0,.6)"],
  ]);
  c.fillRect(0, 0, W, H);
  // korn
  c.save();
  c.globalCompositeOperation = "overlay";
  c.globalAlpha = 0.09;
  c.drawImage(grains[Math.floor(t * 24) % 4], 0, 0, W, H);
  c.restore();
  // start/slut-fade
  const black = Math.max(1 - clamp(t / 0.8), clamp((t - 54.3) / 0.6));
  if (black > 0) {
    c.fillStyle = `rgba(0,0,0,${black})`;
    c.fillRect(0, 0, W, H);
  }
};
