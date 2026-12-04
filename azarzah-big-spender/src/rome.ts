// Udsigten: Rom om natten med Colosseum (tegnes i verdens-koordinater, parallakse styres udefra)
import { C, clamp, ellipse, glow, lin, mkCanvas, rad, rnd, prog, pulse, easeOut } from "./lib";

// Udsigtens koordinater: x 0..2400, horisont ~ y 1230, Colosseum center x 1200
export const COL = { x: 1200, base: 1262, w: 760, h: 330 };

let sky: HTMLCanvasElement | null = null;
let city: HTMLCanvasElement | null = null;

// forudtegnet by-silhuet med kupler, tårne, cypresser og varme vinduer
const buildCity = () => {
  const W = 2800, H = 700; // tegnes x -200..2600, y 800..1500
  const cv = mkCanvas(W, H);
  const c = cv.getContext("2d")!;
  c.translate(200, -800);
  // fjerne lag
  const layer = (seed: number, baseY: number, hMin: number, hMax: number, col: string, win: number) => {
    c.fillStyle = col;
    c.beginPath();
    c.moveTo(-200, 1500);
    let x = -200;
    let i = 0;
    while (x < 2600) {
      const w = 50 + rnd(seed + i) * 110;
      const h = hMin + rnd(seed + i * 3.1) * (hMax - hMin);
      c.lineTo(x, baseY - h);
      // tagform: fladt, sadeltag eller kuppel
      const r = rnd(seed + i * 7.7);
      if (r < 0.12) {
        c.lineTo(x + w * 0.2, baseY - h);
        c.arc(x + w / 2, baseY - h, w * 0.3, Math.PI, 0);
        c.lineTo(x + w, baseY - h);
      } else if (r < 0.4) {
        c.lineTo(x + w / 2, baseY - h - 18);
        c.lineTo(x + w, baseY - h);
      } else if (r < 0.48) {
        // klokketårn
        c.lineTo(x + w * 0.35, baseY - h);
        c.lineTo(x + w * 0.35, baseY - h - 90);
        c.lineTo(x + w * 0.5, baseY - h - 120);
        c.lineTo(x + w * 0.65, baseY - h - 90);
        c.lineTo(x + w * 0.65, baseY - h);
        c.lineTo(x + w, baseY - h);
      } else c.lineTo(x + w, baseY - h);
      x += w;
      i++;
    }
    c.lineTo(2600, 1500);
    c.closePath();
    c.fill();
    // vinduer
    for (let k = 0; k < win; k++) {
      const wx = -200 + rnd(seed * 3 + k) * 2800;
      const wy = baseY - rnd(seed * 5 + k * 1.3) * hMin * 0.95;
      const a = 0.35 + rnd(k + seed) * 0.6;
      c.fillStyle = `rgba(255,${170 + Math.floor(rnd(k * 2) * 60)},${90 + Math.floor(rnd(k * 9) * 50)},${a})`;
      c.fillRect(wx, wy, 4 + rnd(k * 4) * 3, 5 + rnd(k * 6) * 4);
    }
  };
  layer(11, 1225, 40, 110, "#141b33", 260);
  // stor kuppel (generisk barok-kuppel) til venstre
  const dome = (x: number, y: number, r: number, col: string) => {
    c.fillStyle = col;
    c.fillRect(x - r * 1.15, y, r * 2.3, 120);
    c.fillRect(x - r * 0.95, y - r * 0.35, r * 1.9, r * 0.4);
    c.beginPath();
    c.ellipse(x, y - r * 0.35, r, r * 1.05, 0, Math.PI, 0);
    c.fill();
    c.fillRect(x - r * 0.12, y - r * 1.55, r * 0.24, r * 0.25);
    c.beginPath();
    c.moveTo(x - r * 0.05, y - r * 1.55);
    c.lineTo(x, y - r * 1.85);
    c.lineTo(x + r * 0.05, y - r * 1.55);
    c.fill();
  };
  dome(330, 1130, 120, "#10172c");
  dome(2060, 1160, 70, "#121a30");
  layer(23, 1262, 20, 70, "#0c1124", 200);
  // cypresser
  for (let k = 0; k < 40; k++) {
    const x = -200 + rnd(k * 13.3) * 2800;
    if (Math.abs(x - 1200) < 430) continue;
    const h = 60 + rnd(k * 5) * 70;
    c.fillStyle = "#070b18";
    c.beginPath();
    c.ellipse(x, 1270 - h / 2, 10 + rnd(k) * 6, h / 2, 0, 0, Math.PI * 2);
    c.fill();
  }
  return cv;
};

const buildSky = () => {
  const cv = mkCanvas(600, 400);
  const c = cv.getContext("2d")!;
  c.fillStyle = lin(c, 0, 0, 0, 400, [
    [0, "#040714"],
    [0.45, "#0a1430"],
    [0.75, "#1d2347"],
    [0.9, "#53334a"],
    [1, "#a2573b"],
  ]);
  c.fillRect(0, 0, 600, 400);
  for (let i = 0; i < 160; i++) {
    const x = rnd(i * 1.7) * 600, y = rnd(i * 2.9) * 260;
    c.fillStyle = `rgba(230,235,255,${0.2 + rnd(i) * 0.6})`;
    c.fillRect(x, y, rnd(i * 4) < 0.85 ? 0.7 : 1.4, rnd(i * 4) < 0.85 ? 0.7 : 1.4);
  }
  return cv;
};

/** Colosseum: oplyst amfiteater set lidt fra oven/forfra */
const colosseum = (c: C, t: number, lit: number, beams: number) => {
  const { x: X, base: B, w: Wd, h: Ht } = COL;
  const L = X - Wd / 2;
  const tiers = [0.0, 0.27, 0.53, 0.78, 1.0];
  // indre skål (bagvæg set over forkanten)
  c.save();
  c.fillStyle = lin(c, 0, B - Ht * 1.1, 0, B, [
    [0, "#3a2414"],
    [1, "#150b06"],
  ]);
  c.beginPath();
  c.ellipse(X, B - Ht * 0.82, Wd * 0.47, Ht * 0.3, 0, Math.PI, 0);
  c.lineTo(X + Wd * 0.47, B - Ht * 0.55);
  c.lineTo(X - Wd * 0.47, B - Ht * 0.55);
  c.fill();
  // bagerste rækker af buer (mørkere, lyset indefra)
  for (let i = 0; i < 26; i++) {
    const a = Math.PI + (i + 0.5) / 26 * Math.PI;
    const ax = X + Math.cos(a) * Wd * 0.44;
    const ay = B - Ht * 0.82 + Math.sin(a) * Ht * 0.27;
    c.fillStyle = `rgba(255,190,110,${0.25 + 0.35 * lit})`;
    c.fillRect(ax - 5, ay, 10, 16);
  }
  c.restore();

  // forvæg: en flade med kurve (venstre del fuld højde, højre del brudt i toppen)
  const topY = (u: number) => {
    // u 0..1 hen over facaden; højre side brudt trinvis
    let h = Ht;
    if (u > 0.68) h = Ht * (u > 0.86 ? 0.55 : u > 0.77 ? 0.72 : 0.86);
    return B - h - Math.sin(u * Math.PI) * 14;
  };
  const N = 60;
  c.beginPath();
  c.moveTo(L, B);
  for (let i = 0; i <= N; i++) {
    const u = i / N;
    c.lineTo(L + u * Wd, topY(u));
  }
  c.lineTo(L + Wd, B);
  c.closePath();
  const stone = lin(c, 0, B - Ht, 0, B, [
    [0, `rgba(${200 + 55 * lit},${140 + 60 * lit},${80 + 40 * lit},1)`],
    [0.6, `rgba(${150 + 60 * lit},${95 + 45 * lit},${50 + 20 * lit},1)`],
    [1, `rgba(${70 + 30 * lit},${42 + 20 * lit},${24 + 6 * lit},1)`],
  ]);
  c.fillStyle = stone;
  c.fill();
  // side-skygge (rundingen)
  c.save();
  c.clip();
  c.fillStyle = lin(c, L, 0, L + Wd, 0, [
    [0, "rgba(10,5,15,.65)"],
    [0.18, "rgba(10,5,15,.1)"],
    [0.5, "rgba(0,0,0,0)"],
    [0.82, "rgba(10,5,15,.1)"],
    [1, "rgba(10,5,15,.7)"],
  ]);
  c.fillRect(L, B - Ht - 30, Wd, Ht + 40);
  // buer pr. etage – tættere mod kanterne (perspektiv af en ellipse)
  const cols = 22;
  for (let ti = 0; ti < 3; ti++) {
    const y0 = B - tiers[ti + 1] * Ht + 8, y1 = B - tiers[ti] * Ht - 6;
    for (let k = 0; k < cols; k++) {
      const u0 = (1 - Math.cos(((k + 0.18) / cols) * Math.PI)) / 2;
      const u1 = (1 - Math.cos(((k + 0.82) / cols) * Math.PI)) / 2;
      const ax0 = L + u0 * Wd, ax1 = L + u1 * Wd;
      const um = (u0 + u1) / 2;
      if (topY(um) > y0 - 4) continue;
      const aw = ax1 - ax0;
      const top = y0 + aw * 0.5;
      c.beginPath();
      c.moveTo(ax0, y1);
      c.lineTo(ax0, top);
      c.arc((ax0 + ax1) / 2, top, aw / 2, Math.PI, 0);
      c.lineTo(ax1, y1);
      c.closePath();
      const inner = c.createLinearGradient(0, y0, 0, y1);
      inner.addColorStop(0, `rgba(${40 + 200 * lit},${20 + 120 * lit},${10 + 40 * lit},1)`);
      inner.addColorStop(1, `rgba(${90 + 165 * lit},${50 + 160 * lit},${20 + 100 * lit},1)`);
      c.fillStyle = inner;
      c.fill();
    }
    // gesims
    c.fillStyle = `rgba(255,${200 + 40 * lit},${140 + 60 * lit},${0.25 + 0.3 * lit})`;
    c.fillRect(L, B - tiers[ti + 1] * Ht + 2, Wd, 5);
  }
  // øverste etage: små vinduer
  for (let k = 0; k < 40; k++) {
    const u = (1 - Math.cos(((k + 0.5) / 40) * Math.PI)) / 2;
    const y = B - Ht * 0.9;
    if (topY(u) > y - 10) continue;
    c.fillStyle = `rgba(${60 + 190 * lit},${30 + 140 * lit},10,1)`;
    c.fillRect(L + u * Wd - 4, y, 8, 14);
  }
  c.restore();
  // varm glød omkring
  glow(c, X, B - Ht * 0.5, Wd * 0.8, "rgba(255,170,80,0.55)", 0.35 + 0.5 * lit);
  // projektørstråler
  if (beams > 0.01) {
    c.save();
    c.globalCompositeOperation = "lighter";
    for (let k = 0; k < 6; k++) {
      const bx = X - Wd * 0.4 + (k / 5) * Wd * 0.8;
      const an = -Math.PI / 2 + Math.sin(t * 0.9 + k * 1.7) * 0.45;
      const len = 1400;
      const ex = bx + Math.cos(an) * len, ey = B - Ht + Math.sin(an) * len;
      const nx = -Math.sin(an) * 90, ny = Math.cos(an) * 90;
      const g = c.createLinearGradient(bx, B - Ht, ex, ey);
      g.addColorStop(0, `rgba(255,220,150,${0.5 * beams})`);
      g.addColorStop(1, "rgba(255,220,150,0)");
      c.fillStyle = g;
      c.beginPath();
      c.moveTo(bx - 6, B - Ht);
      c.lineTo(ex + nx, ey + ny);
      c.lineTo(ex - nx, ey - ny);
      c.lineTo(bx + 6, B - Ht);
      c.fill();
    }
    c.restore();
  }
};

export type ViewState = {
  t: number;
  lit: number; // Colosseum-lys 0..1
  beams: number; // projektører
  speed: number; // fart på vejen
  fireworks: number; // tid siden fyrværkeri startede (<0 = ingen)
  flash: number;
};

const fwBursts = Array.from({ length: 34 }, (_, i) => ({
  t0: i < 6 ? i * 0.12 : 0.5 + rnd(i * 3.3) * 7.5,
  x: 1200 + (rnd(i * 5.1) - 0.5) * (i < 6 ? 700 : 1500),
  y: 520 + rnd(i * 7.7) * 380,
  r: (i < 6 ? 260 : 140) + rnd(i * 2.2) * 160,
  hue: [45, 38, 30, 50, 15, 0][i % 6],
  n: 36 + Math.floor(rnd(i) * 20),
}));

const fireworks = (c: C, T: number) => {
  if (T < 0) return;
  c.save();
  c.globalCompositeOperation = "lighter";
  for (const b of fwBursts) {
    const dt = T - b.t0;
    if (dt < -0.6 || dt > 2.4) continue;
    if (dt < 0) {
      // raket på vej op
      const p = (dt + 0.6) / 0.6;
      const ry = 1250 - (1250 - b.y) * easeOut(p);
      c.fillStyle = "rgba(255,230,180,.9)";
      c.fillRect(b.x - 2, ry, 4, 30);
      glow(c, b.x, ry, 20, "rgba(255,200,120,1)", 0.6);
      continue;
    }
    const p = easeOut(dt / 1.4);
    const fade = clamp(1 - dt / 2.4);
    glow(c, b.x, b.y, b.r * 1.3, `hsla(${b.hue},100%,70%,1)`, 0.5 * Math.exp(-dt * 3));
    for (let k = 0; k < b.n; k++) {
      const an = (k / b.n) * Math.PI * 2 + rnd(k + b.x) * 0.2;
      const rr = b.r * p * (0.85 + rnd(k * 3 + b.y) * 0.3);
      const px = b.x + Math.cos(an) * rr, py = b.y + Math.sin(an) * rr + dt * dt * 45;
      const px0 = b.x + Math.cos(an) * rr * 0.82, py0 = b.y + Math.sin(an) * rr * 0.82 + dt * dt * 40;
      c.strokeStyle = `hsla(${b.hue + rnd(k) * 15},100%,${70 + rnd(k * 2) * 20}%,${fade})`;
      c.lineWidth = 3.2;
      c.beginPath();
      c.moveTo(px0, py0);
      c.lineTo(px, py);
      c.stroke();
      if (rnd(k * 7 + Math.floor(T * 12)) > 0.6) {
        c.fillStyle = `rgba(255,250,230,${fade})`;
        c.fillRect(px - 2, py - 2, 4, 4);
      }
    }
  }
  c.restore();
};

export const drawRome = (c: C, s: ViewState) => {
  if (!sky) sky = buildSky();
  if (!city) city = buildCity();
  // himmel
  c.drawImage(sky, -900, -1200, 4200, 2460);
  // måne
  glow(c, 1900, 280, 260, "rgba(200,215,255,0.5)", 0.6);
  c.fillStyle = rad(c, 1885, 270, 5, 52, [
    [0, "#fffdf2"],
    [1, "#d9dcd0"],
  ]);
  ellipse(c, 1900, 280, 48, 48);
  c.fill();
  // horisont-dis
  c.fillStyle = lin(c, 0, 1050, 0, 1260, [
    [0, "rgba(180,90,60,0)"],
    [1, "rgba(200,110,70,0.35)"],
  ]);
  c.fillRect(-400, 1050, 3200, 220);
  c.drawImage(city, -200, 800);
  colosseum(c, s.t, s.lit, s.beams);
  // vej med lysstriber foran
  c.fillStyle = "#07080f";
  c.fillRect(-400, 1262, 3200, 300);
  c.fillStyle = "rgba(255,190,120,.08)";
  c.fillRect(-400, 1262, 3200, 6);
  const sp = s.speed;
  c.save();
  c.globalCompositeOperation = "lighter";
  for (let i = 0; i < 16; i++) {
    const dir = i % 2 ? 1 : -1;
    const v = (160 + rnd(i) * 140) * (1 + sp * 6);
    const len = 30 + sp * 340;
    const xx = ((rnd(i * 3) * 3000 + dir * s.t * v) % 3000 + 3000) % 3000 - 300;
    const yy = 1285 + (i % 2) * 22 + rnd(i * 5) * 8;
    const col = dir > 0 ? "rgba(255,60,40," : "rgba(255,240,210,";
    const g = c.createLinearGradient(xx, 0, xx - dir * len, 0);
    g.addColorStop(0, col + "0.95)");
    g.addColorStop(1, col + "0)");
    c.fillStyle = g;
    c.fillRect(Math.min(xx, xx - dir * len), yy, len, 4);
  }
  c.restore();
  fireworks(c, s.fireworks);
  if (s.flash > 0) {
    c.fillStyle = `rgba(255,230,180,${s.flash * 0.5})`;
    c.fillRect(-400, -900, 3200, 2500);
  }
};

export { prog, pulse };
