// Bagsiden af sedlen: graverede vignetter, som kameraet rejser igennem i verset.
import { PAL, mkCanvas, hatch, rosette, guillocheBand, paperTexture, spaced, textOnArc, rng, clamp, mix } from "./lib.js";
import { NW, NH, RES, roundRect, drawRibbon, seal } from "./note.js";

export const BK = {
  pano: { x0: 80, x1: 920, y0: 330, y1: 960 },
  map: { x0: 80, x1: 590, y0: 1000, y1: 1380 },
  niche: { x0: 620, x1: 920, y0: 1000, y1: 1380 },
  coins: { y: 1510, r: 70, xs: [175, 337, 500, 663, 825] },
  roof: { x0: 80, x1: 650, y0: 1640, y1: 1990 },
  phone: { x0: 680, x1: 920, y0: 1640, y1: 1990 },
};
export const CITY = { CHI: { x: 150, y: 1190 }, CPH: { x: 520, y: 1090 } };
const INK = "#173a34";

function sky(x, B, dens = 0.35) {
  hatch(x, null, { angle: 0, spacing: 3.4, step: 3, color: INK, bbox: [B.x0, B.y0, B.x1, B.y1], weight: (px, py) => 0.08 + dens * Math.pow(1 - (py - B.y0) / (B.y1 - B.y0), 1.6) });
}

function building(x, X, Y, w, h, o = {}) {
  // graveret skyskraber: lys forside, mørk side, vinduesgitter
  const side = o.side ?? w * 0.22;
  const front = (c) => c.rect(X, Y, w, h);
  x.save(); x.beginPath(); front(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, front, { angle: 90, spacing: 2.6, step: 3, color: INK, bbox: [X, Y, X + w, Y + h], weight: () => o.tone ?? 0.32 });
  const sd = (c) => { c.moveTo(X + w, Y); c.lineTo(X + w + side, Y + side * 0.35); c.lineTo(X + w + side, Y + h); c.lineTo(X + w, Y + h); c.closePath(); };
  if (side > 0) {
    x.save(); x.beginPath(); sd(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
    hatch(x, sd, { angle: 90, spacing: 2.2, step: 3, color: INK, bbox: [X + w, Y, X + w + side, Y + h], weight: () => 0.78 });
    hatch(x, sd, { angle: 20, spacing: 2.6, step: 3, color: INK, bbox: [X + w, Y, X + w + side, Y + h], weight: () => 0.35 });
  }
  // vinduer
  x.fillStyle = PAL.paper;
  const ww = o.win ?? 4;
  for (let wy = Y + 8; wy < Y + h - 6; wy += ww * 2.2) for (let wx = X + 4; wx < X + w - 4; wx += ww * 1.9) { x.fillRect(wx, wy, ww, ww * 1.2); WINDOWS.push([wx, wy, ww, ww * 1.2]); }
  x.save(); x.strokeStyle = INK; x.lineWidth = 1.1; x.beginPath(); front(x); x.stroke(); if (side > 0) { x.beginPath(); sd(x); x.stroke(); } x.restore();
  return { X, Y, w, h, ww };
}

export const WINDOWS = []; // vinduer der kan tænde om natten [x,y,w,h]

function spire(x, cx, base, w, h, o = {}) {
  // kirkespir: tårn + kobberspir med snoet linje (Vor Frelsers-agtigt)
  const tw = w, th = h * 0.42;
  const tower = (c) => c.rect(cx - tw / 2, base - th, tw, th);
  x.save(); x.beginPath(); tower(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, tower, { angle: 90, spacing: 2.4, step: 3, color: INK, bbox: [cx - tw / 2, base - th, cx + tw / 2, base], weight: (px) => 0.3 + 0.5 * clamp((px - cx) / tw + 0.5) });
  x.save(); x.strokeStyle = INK; x.lineWidth = 1; x.beginPath(); tower(x); x.stroke(); x.restore();
  // ur
  x.save(); x.beginPath(); x.arc(cx, base - th * 0.7, tw * 0.26, 0, 6.3); x.fillStyle = PAL.paper; x.fill(); x.strokeStyle = INK; x.stroke(); x.restore();
  const top = base - h;
  const cone = (c) => { c.moveTo(cx - tw * 0.48, base - th); c.lineTo(cx, top); c.lineTo(cx + tw * 0.48, base - th); c.closePath(); };
  x.save(); x.beginPath(); cone(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, cone, { angle: 90, spacing: 2.2, step: 2, color: INK, bbox: [cx - tw, top, cx + tw, base - th], weight: (px) => 0.25 + 0.6 * clamp((px - cx) / tw + 0.5) });
  if (o.spiral) {
    x.save(); x.strokeStyle = INK; x.lineWidth = 1.6; x.beginPath();
    for (let i = 0; i <= 200; i++) { const k = i / 200; const yy = base - th - k * (h - th); const r = tw * 0.48 * (1 - k); const xx = cx + r * Math.sin(k * Math.PI * 8); i ? x.lineTo(xx, yy) : x.moveTo(xx, yy); }
    x.stroke(); x.restore();
  }
  x.save(); x.strokeStyle = INK; x.lineWidth = 1; x.beginPath(); cone(x); x.stroke(); x.beginPath(); x.moveTo(cx, top); x.lineTo(cx, top - 14); x.stroke(); x.beginPath(); x.arc(cx, top - 16, 2.4, 0, 6.3); x.fill(); x.restore();
}

function dome(x, cx, base, r) {
  const drum = (c) => c.rect(cx - r * 0.8, base - r * 0.7, r * 1.6, r * 0.7);
  x.save(); x.beginPath(); drum(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, drum, { angle: 90, spacing: 2.4, step: 3, color: INK, bbox: [cx - r, base - r, cx + r, base], weight: (px) => 0.25 + 0.55 * clamp((px - cx) / r * 0.5 + 0.5) });
  for (let i = -3; i <= 3; i++) { x.fillStyle = INK; x.fillRect(cx + i * r * 0.22 - 1, base - r * 0.65, 2, r * 0.6); }
  const dm = (c) => { c.moveTo(cx - r * 0.85, base - r * 0.7); c.bezierCurveTo(cx - r * 0.85, base - r * 1.9, cx + r * 0.85, base - r * 1.9, cx + r * 0.85, base - r * 0.7); c.closePath(); };
  x.save(); x.beginPath(); dm(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, dm, { angle: 0, spacing: 2.4, step: 2, color: INK, bbox: [cx - r, base - r * 2, cx + r, base], weight: (px, py) => 0.2 + 0.6 * clamp((px - cx) / r * 0.5 + 0.5) });
  x.save(); x.strokeStyle = INK; x.lineWidth = 1; x.beginPath(); dm(x); x.stroke();
  for (let i = -2; i <= 2; i++) { x.beginPath(); x.moveTo(cx + i * r * 0.32, base - r * 0.7); x.quadraticCurveTo(cx + i * r * 0.18, base - r * 1.5, cx, base - r * 1.66); x.stroke(); }
  x.beginPath(); x.rect(cx - 5, base - r * 1.95, 10, r * 0.3); x.stroke(); x.restore();
}

function gables(x, X0, X1, base, seed) {
  const r = rng(seed); let gx = X0;
  while (gx < X1) {
    const bw = 26 + r() * 16, bh = 50 + r() * 34, top = base - bh;
    const stepped = r() < 0.5;
    const path = (c) => { c.moveTo(gx, base); c.lineTo(gx, top + 14); if (stepped) { c.lineTo(gx + bw * 0.2, top + 14); c.lineTo(gx + bw * 0.2, top + 6); c.lineTo(gx + bw * 0.4, top + 6); c.lineTo(gx + bw * 0.4, top); c.lineTo(gx + bw * 0.6, top); c.lineTo(gx + bw * 0.6, top + 6); c.lineTo(gx + bw * 0.8, top + 6); c.lineTo(gx + bw * 0.8, top + 14); } else { c.lineTo(gx + bw / 2, top - 4); } c.lineTo(gx + bw, top + 14); c.lineTo(gx + bw, base); c.closePath(); };
    x.save(); x.beginPath(); path(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
    const tone = 0.15 + r() * 0.45;
    hatch(x, path, { angle: 90, spacing: 2.4, step: 3, color: INK, bbox: [gx, top - 6, gx + bw, base], weight: () => tone });
    x.save(); x.beginPath(); path(x); x.strokeStyle = INK; x.lineWidth = 1; x.stroke(); x.restore();
    for (let wy = top + 20; wy < base - 12; wy += 13) for (let wx = gx + 5; wx < gx + bw - 6; wx += 9) {
      x.fillStyle = PAL.paper; x.fillRect(wx - 1, wy - 1, 7, 9); x.strokeStyle = INK; x.lineWidth = 0.8; x.strokeRect(wx, wy, 5, 7);
      WINDOWS.push([wx, wy, 5, 7]);
    }
    gx += bw + 2;
  }
}

function trestle(x, X0, X1, y, h) {
  // højbane på stålbukke (Chicago "L")
  x.save(); x.strokeStyle = INK; x.lineWidth = 1.4;
  for (let bx = X0; bx <= X1; bx += 46) {
    x.beginPath(); x.moveTo(bx, y); x.lineTo(bx - 8, y + h); x.moveTo(bx + 4, y); x.lineTo(bx + 12, y + h); x.stroke();
    x.lineWidth = 0.7; x.beginPath(); x.moveTo(bx - 6, y + h * 0.3); x.lineTo(bx + 40, y + 6); x.moveTo(bx + 4, y + 6); x.lineTo(bx + 44, y + h * 0.3); x.stroke(); x.lineWidth = 1.4;
  }
  x.fillStyle = INK; x.fillRect(X0 - 10, y - 4, X1 - X0 + 50, 5); x.fillRect(X0 - 10, y + 3, X1 - X0 + 50, 2);
  x.restore();
}

function cloud(x, cx, cy, w, h, seed) {
  const r = rng(seed);
  const blobs = []; for (let i = 0; i < 7; i++) blobs.push([cx + (r() - 0.5) * w, cy + (r() - 0.5) * h * 0.5, h * (0.35 + r() * 0.3)]);
  const path = (c) => { for (const [bx, by, br] of blobs) { c.moveTo(bx + br, by); c.arc(bx, by, br, 0, Math.PI * 2); } };
  x.save(); x.beginPath(); path(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, path, { angle: 0, spacing: 3.2, step: 3, color: INK, bbox: [cx - w, cy - h, cx + w, cy + h], weight: (px, py) => 0.05 + 0.4 * clamp((py - cy) / h + 0.4) });
  x.save(); x.strokeStyle = INK; x.lineWidth = 0.9;
  for (const [bx, by, br] of blobs) { x.beginPath(); x.arc(bx, by, br, Math.PI * 1.05, Math.PI * 1.95); x.stroke(); }
  x.restore();
}

export function buildPano(x) {
  const B = BK.pano;
  const water = B.y0 + (B.y1 - B.y0) * 0.75;
  x.save();
  x.beginPath(); archPath2(x, B); x.clip();
  x.fillStyle = PAL.paper; x.fillRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0);
  sky(x, B, 0.42);
  // glorie-stråler bag byen
  x.save(); x.globalAlpha = 0.55; x.strokeStyle = INK; x.lineWidth = 0.7;
  const cx = (B.x0 + B.x1) / 2;
  for (let i = 0; i < 70; i++) { const a = Math.PI + (i / 69) * Math.PI; x.beginPath(); x.moveTo(cx + Math.cos(a) * 120, water - 120 + Math.sin(a) * 120); x.lineTo(cx + Math.cos(a) * 700, water - 120 + Math.sin(a) * 700); x.stroke(); }
  x.restore();
  cloud(x, 230, B.y0 + 130, 150, 60, 3); cloud(x, 760, B.y0 + 170, 170, 55, 8);
  // fjern skyline (Chicago) til højre
  building(x, 560, water - 300, 46, 300, { tone: 0.42, side: 12 });
  // tårn med to antenner
  const tx = 640; building(x, tx, water - 400, 60, 400, { tone: 0.36, side: 16 }); building(x, tx + 8, water - 440, 40, 44, { tone: 0.5, side: 8 });
  x.save(); x.strokeStyle = INK; x.lineWidth = 2.2; x.beginPath(); x.moveTo(tx + 16, water - 440); x.lineTo(tx + 16, water - 500); x.moveTo(tx + 40, water - 440); x.lineTo(tx + 40, water - 492); x.stroke(); x.restore();
  // tilspidset tårn med kryds-afstivning
  const hx = 735, hw = 62, hh = 340;
  const tap = (c) => { c.moveTo(hx, water); c.lineTo(hx + 8, water - hh); c.lineTo(hx + hw - 8, water - hh); c.lineTo(hx + hw, water); c.closePath(); };
  x.save(); x.beginPath(); tap(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, tap, { angle: 90, spacing: 2.2, step: 3, color: INK, bbox: [hx, water - hh, hx + hw, water], weight: () => 0.7 });
  x.save(); x.strokeStyle = PAL.paper; x.lineWidth = 1.6;
  for (let yy = water; yy > water - hh + 40; yy -= 56) { x.beginPath(); x.moveTo(hx + 4, yy); x.lineTo(hx + hw - 6, yy - 56); x.moveTo(hx + hw - 4, yy); x.lineTo(hx + 6, yy - 56); x.stroke(); }
  x.strokeStyle = INK; x.lineWidth = 2; x.beginPath(); x.moveTo(hx + 20, water - hh); x.lineTo(hx + 20, water - hh - 60); x.moveTo(hx + 42, water - hh); x.lineTo(hx + 42, water - hh - 60); x.stroke(); x.restore();
  building(x, 810, water - 250, 50, 250, { tone: 0.3, side: 12 });
  building(x, 865, water - 190, 50, 190, { tone: 0.45, side: 0 });
  building(x, 520, water - 200, 40, 200, { tone: 0.28, side: 10 });
  // København til venstre: kuppel + spir + gavle
  dome(x, 210, water - 90, 70);
  spire(x, 140, water - 64, 34, 330, { spiral: true });
  spire(x, 345, water - 70, 26, 250, {});
  gables(x, 82, 470, water, 12);
  // vand
  const wt = (c) => c.rect(B.x0, water, B.x1 - B.x0, B.y1 - water);
  x.save(); x.beginPath(); wt(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, wt, { angle: 0, spacing: 2.5, step: 3, color: INK, bbox: [B.x0, water, B.x1, B.y1], weight: (px, py) => 0.25 + 0.35 * (0.5 + 0.5 * Math.sin(px * 0.09 + py * 0.6)) * clamp((py - water) / 120 + 0.3), wave: (px, py) => 1.6 * Math.sin(px * 0.05 + py * 0.2) });
  // spejlinger af tårnene
  x.save(); x.globalAlpha = 0.5;
  x.globalAlpha = 0.35;
  for (const [rx, rw] of [[640, 60], [735, 62], [560, 46], [810, 50], [123, 34], [140, 140]]) hatch(x, (c) => c.rect(rx, water + 3, rw, 90), { angle: 0, spacing: 2.6, step: 2, color: INK, bbox: [rx, water, rx + rw, water + 100], weight: (px, py) => 0.7 * (1 - (py - water) / 95) * (0.5 + 0.5 * Math.sin(px * 0.5 + py * 1.3)), wave: (px, py) => 2 * Math.sin(py * 0.8) });
  x.restore();
  // højbane over vandet
  trestle(x, 500, 900, water - 46, 60);
  // kaj i forgrunden
  const quay = (c) => c.rect(B.x0, B.y1 - 26, B.x1 - B.x0, 26);
  x.save(); x.beginPath(); quay(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, quay, { angle: 0, spacing: 2.4, step: 3, color: INK, bbox: [B.x0, B.y1 - 26, B.x1, B.y1], weight: () => 0.85 });
  hatch(x, quay, { angle: 60, spacing: 3, step: 3, color: INK, bbox: [B.x0, B.y1 - 26, B.x1, B.y1], weight: () => 0.4 });
  x.fillStyle = PAL.paper; x.fillRect(B.x0, B.y1 - 27, B.x1 - B.x0, 3);
  for (const bx of [140, 300, 700, 860]) { x.fillStyle = INK; x.beginPath(); x.ellipse(bx, B.y1 - 30, 8, 3.5, 0, 0, 6.3); x.fill(); x.fillRect(bx - 6, B.y1 - 40, 12, 10); }
  // lygtepæl
  x.save(); x.strokeStyle = INK; x.lineWidth = 4; x.beginPath(); x.moveTo(470, B.y1 - 26); x.lineTo(470, B.y1 - 150); x.stroke(); x.lineWidth = 2; x.beginPath(); x.moveTo(470, B.y1 - 150); x.quadraticCurveTo(470, B.y1 - 165, 490, B.y1 - 160); x.stroke();
  x.fillStyle = INK; x.beginPath(); x.moveTo(482, B.y1 - 160); x.lineTo(500, B.y1 - 160); x.lineTo(496, B.y1 - 146); x.lineTo(486, B.y1 - 146); x.closePath(); x.fill(); x.restore();
  x.restore();
  x.save(); x.beginPath(); archPath2(x, B); x.strokeStyle = INK; x.lineWidth = 2.6; x.stroke(); x.restore();
  return { water };
}

export function archPath2(x, B) {
  const w = B.x1 - B.x0, r = w / 2;
  x.moveTo(B.x0, B.y1); x.lineTo(B.x0, B.y0 + 90); x.quadraticCurveTo(B.x0, B.y0, B.x0 + 90, B.y0); x.lineTo(B.x1 - 90, B.y0); x.quadraticCurveTo(B.x1, B.y0, B.x1, B.y0 + 90); x.lineTo(B.x1, B.y1); x.closePath();
}

// ---------- kort: Atlanterhavet ----------
function buildMap(x) {
  const B = BK.map;
  x.save(); x.beginPath(); x.rect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0); x.clip();
  x.fillStyle = PAL.paper; x.fillRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0);
  // hav: bølgelinjer
  hatch(x, null, { angle: 0, spacing: 4.2, step: 3, color: INK, bbox: [B.x0, B.y0, B.x1, B.y1], weight: () => 0.16, wave: (px, py) => 2 * Math.sin(px * 0.06) });
  // længde/breddegrader
  x.save(); x.strokeStyle = INK; x.globalAlpha = 0.5; x.lineWidth = 0.6; x.setLineDash([4, 4]);
  for (let gx = B.x0; gx < B.x1; gx += 64) { x.beginPath(); x.moveTo(gx, B.y0); x.quadraticCurveTo(gx + 20, (B.y0 + B.y1) / 2, gx, B.y1); x.stroke(); }
  for (let gy = B.y0 + 40; gy < B.y1; gy += 64) { x.beginPath(); x.moveTo(B.x0, gy); x.quadraticCurveTo((B.x0 + B.x1) / 2, gy - 18, B.x1, gy); x.stroke(); }
  x.restore();
  // Nordamerika (venstre) og Europa (højre) – stiliserede kyster
  const na = (c) => { c.moveTo(B.x0 - 10, B.y0 + 30); c.bezierCurveTo(B.x0 + 90, B.y0 + 10, B.x0 + 140, B.y0 + 70, B.x0 + 160, B.y0 + 110); c.bezierCurveTo(B.x0 + 190, B.y0 + 150, B.x0 + 150, B.y0 + 190, B.x0 + 175, B.y0 + 230); c.bezierCurveTo(B.x0 + 190, B.y0 + 270, B.x0 + 120, B.y0 + 300, B.x0 + 110, B.y1 + 10); c.lineTo(B.x0 - 10, B.y1 + 10); c.closePath(); };
  const eu = (c) => { c.moveTo(B.x1 + 10, B.y0 - 10); c.lineTo(B.x1 - 130, B.y0 - 10); c.bezierCurveTo(B.x1 - 150, B.y0 + 40, B.x1 - 110, B.y0 + 60, B.x1 - 120, B.y0 + 85); c.bezierCurveTo(B.x1 - 150, B.y0 + 95, B.x1 - 170, B.y0 + 120, B.x1 - 140, B.y0 + 150); c.bezierCurveTo(B.x1 - 175, B.y0 + 190, B.x1 - 150, B.y0 + 250, B.x1 - 120, B.y0 + 280); c.bezierCurveTo(B.x1 - 140, B.y0 + 320, B.x1 - 90, B.y1, B.x1 - 60, B.y1 + 10); c.lineTo(B.x1 + 10, B.y1 + 10); c.closePath(); };
  for (const land of [na, eu]) {
    x.save(); x.beginPath(); land(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
    hatch(x, land, { angle: 45, spacing: 3, step: 3, color: INK, bbox: [B.x0, B.y0 - 20, B.x1, B.y1 + 20], weight: () => 0.42 });
    x.save(); x.beginPath(); land(x); x.strokeStyle = INK; x.lineWidth = 1.6; x.stroke();
    // kystlinje-ekko
    x.lineWidth = 0.6; x.globalAlpha = 0.6; for (let k = 1; k <= 3; k++) { x.save(); x.translate(0, 0); x.beginPath(); land(x); x.lineWidth = 0.5; x.setLineDash([2, 3 + k]); x.stroke(); x.restore(); }
    x.restore();
  }
  // kompasrose
  rosette(x, (B.x0 + B.x1) / 2 + 10, B.y1 - 70, { R: 46, r: 17, d: 26, copies: 10, color: INK, lw: 0.6, steps: 500 });
  x.save(); x.fillStyle = INK; x.translate((B.x0 + B.x1) / 2 + 10, B.y1 - 70);
  for (let i = 0; i < 4; i++) { x.rotate(Math.PI / 2); x.beginPath(); x.moveTo(0, -52); x.lineTo(7, 0); x.lineTo(-7, 0); x.closePath(); x.fill(); }
  x.font = "700 14px Cinzel"; x.textAlign = "center"; x.fillText("N", 0, -58); x.restore();
  // bynavne
  x.save(); x.fillStyle = INK; x.font = "700 17px Cinzel"; x.textAlign = "center";
  x.fillText("CHICAGO", CITY.CHI.x, CITY.CHI.y + 30); x.fillText("KØBENHAVN", CITY.CPH.x, CITY.CPH.y - 18);
  x.font = "italic 700 18px 'Playfair Display'"; x.fillText("Atlanterhavet", (B.x0 + B.x1) / 2, B.y0 + 60);
  for (const c of [CITY.CHI, CITY.CPH]) { x.beginPath(); x.arc(c.x, c.y, 6, 0, 6.3); x.fill(); x.beginPath(); x.arc(c.x, c.y, 11, 0, 6.3); x.lineWidth = 1.2; x.strokeStyle = INK; x.stroke(); }
  x.restore();
  x.restore();
  x.save(); x.strokeStyle = INK; x.lineWidth = 2.4; x.strokeRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0); x.lineWidth = 0.8; x.strokeRect(B.x0 + 6, B.y0 + 6, B.x1 - B.x0 - 12, B.y1 - B.y0 - 12); x.restore();
}

// ---------- niche med sokkel (statuen tegnes dynamisk) ----------
function buildNiche(x) {
  const B = BK.niche, cx = (B.x0 + B.x1) / 2;
  const arch = (c) => { c.moveTo(B.x0, B.y1); c.lineTo(B.x0, B.y0 + 150); c.arc(cx, B.y0 + 150, (B.x1 - B.x0) / 2, Math.PI, 0); c.lineTo(B.x1, B.y1); c.closePath(); };
  x.save(); x.beginPath(); arch(x); x.fillStyle = PAL.paper; x.fill(); x.clip();
  hatch(x, null, { angle: 0, spacing: 2.8, step: 3, color: INK, bbox: [B.x0, B.y0, B.x1, B.y1], weight: (px) => 0.3 + 0.5 * Math.pow(Math.abs(px - cx) / ((B.x1 - B.x0) / 2), 1.5) });
  // sokkel
  const pl = (c) => c.rect(cx - 70, B.y1 - 80, 140, 80);
  x.beginPath(); pl(x); x.fillStyle = PAL.paper; x.fill();
  hatch(x, pl, { angle: 90, spacing: 2.4, step: 3, color: INK, bbox: [cx - 70, B.y1 - 80, cx + 70, B.y1], weight: (px) => 0.2 + 0.6 * clamp((px - cx) / 140 + 0.5) });
  x.strokeStyle = INK; x.lineWidth = 1.4; x.beginPath(); pl(x); x.stroke();
  x.fillStyle = PAL.paper; x.fillRect(cx - 82, B.y1 - 92, 164, 14); x.strokeRect(cx - 82, B.y1 - 92, 164, 14);
  x.fillStyle = INK; x.font = "700 15px Cinzel"; x.textAlign = "center"; x.fillText("STADIG STÅENDE", cx, B.y1 - 40);
  x.restore();
  x.save(); x.beginPath(); arch(x); x.strokeStyle = INK; x.lineWidth = 2.4; x.stroke(); x.restore();
}

// ---------- tagtop om natten (teleskop tegnes dynamisk) ----------
function buildRoof(x) {
  const B = BK.roof;
  x.save(); x.beginPath(); roundRect(x, B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0, 30); x.clip();
  x.fillStyle = PAL.paper; x.fillRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0);
  hatch(x, null, { angle: 0, spacing: 2.6, step: 3, color: INK, bbox: [B.x0, B.y0, B.x1, B.y1], weight: (px, py) => 0.5 + 0.35 * (1 - (py - B.y0) / (B.y1 - B.y0)) });
  // stjerner (huller i graveringen)
  const r = rng(21);
  for (let i = 0; i < 70; i++) { const sx = B.x0 + r() * (B.x1 - B.x0), sy = B.y0 + r() * (B.y1 - B.y0) * 0.65, s = 0.8 + r() * 2.2; x.fillStyle = PAL.paper; x.beginPath(); x.arc(sx, sy, s, 0, 6.3); x.fill(); }
  // tagryg og skorstene
  const roof = (c) => { c.moveTo(B.x0, B.y1); c.lineTo(B.x0, B.y1 - 90); c.lineTo(B.x0 + 200, B.y1 - 120); c.lineTo(B.x1, B.y1 - 100); c.lineTo(B.x1, B.y1); c.closePath(); };
  x.beginPath(); roof(x); x.fillStyle = PAL.paper; x.fill();
  hatch(x, roof, { angle: -8, spacing: 2.2, step: 3, color: INK, bbox: [B.x0, B.y1 - 130, B.x1, B.y1], weight: () => 0.85 });
  hatch(x, roof, { angle: 70, spacing: 6, step: 3, color: INK, bbox: [B.x0, B.y1 - 130, B.x1, B.y1], weight: () => 0.25 });
  for (const [cxx, h] of [[150, 60], [520, 48]]) { const ch = (c) => c.rect(cxx, B.y1 - 110 - h, 30, h + 20); x.beginPath(); ch(x); x.fillStyle = PAL.paper; x.fill(); hatch(x, ch, { angle: 90, spacing: 2.4, step: 3, color: INK, bbox: [cxx, B.y1 - 140 - h, cxx + 30, B.y1], weight: () => 0.6 }); x.strokeStyle = INK; x.lineWidth = 1.2; x.beginPath(); ch(x); x.stroke(); }
  x.restore();
  x.save(); x.beginPath(); roundRect(x, B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0, 30); x.strokeStyle = INK; x.lineWidth = 2.4; x.stroke(); x.restore();
}

function buildPhoneFrame(x) {
  const B = BK.phone;
  x.save(); x.beginPath(); roundRect(x, B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0, 30); x.clip();
  x.fillStyle = PAL.paper; x.fillRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0);
  hatch(x, null, { angle: 0, spacing: 3, step: 3, color: INK, bbox: [B.x0, B.y0, B.x1, B.y1], weight: (px, py) => 0.12 + 0.3 * ((py - B.y0) / (B.y1 - B.y0)) });
  x.restore();
  x.save(); x.beginPath(); roundRect(x, B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0, 30); x.strokeStyle = INK; x.lineWidth = 2.4; x.stroke(); x.restore();
}

export function buildBack(imgs) {
  WINDOWS.length = 0;
  const c = mkCanvas(NW * RES, NH * RES), x = c.getContext("2d");
  x.scale(RES, RES);
  const paper = paperTexture(NW * 2, NH * 2, 29);
  x.save(); x.beginPath(); roundRect(x, 0, 0, NW, NH, 22); x.clip();
  x.drawImage(paper, 0, 0, NW, NH);
  // under-tryk
  x.save(); x.globalAlpha = 0.5; x.strokeStyle = PAL.inkLight; x.lineWidth = 0.55;
  for (let y = 40; y < NH; y += 6.5) { x.beginPath(); for (let xx = 0; xx <= NW; xx += 5) { const yy = y + 4 * Math.sin(xx * 0.017 - y * 0.011) + 3 * Math.cos(xx * 0.009 + y * 0.006); xx ? x.lineTo(xx, yy) : x.moveTo(xx, yy); } x.stroke(); }
  x.restore();
  rosette(x, 500, 1500, { R: 460, r: 171, d: 260, copies: 24, color: PAL.inkLight, lw: 0.6, alpha: 0.7, steps: 1400 });
  // ramme
  const Bd = 30, BW = 40, m = Bd + BW / 2;
  x.save(); x.strokeStyle = INK; x.lineWidth = 2.2; x.beginPath(); roundRect(x, Bd, Bd, NW - 2 * Bd, NH - 2 * Bd, 14); x.stroke(); x.beginPath(); roundRect(x, Bd + BW, Bd + BW, NW - 2 * (Bd + BW), NH - 2 * (Bd + BW), 8); x.stroke(); x.restore();
  guillocheBand(x, m + 40, m, NW - m - 40, m, { amp: 13, waves: 40, lines: 6, lw: 0.7, color: INK });
  guillocheBand(x, m + 40, NH - m, NW - m - 40, NH - m, { amp: 13, waves: 40, lines: 6, lw: 0.7, color: INK });
  guillocheBand(x, m, m + 40, m, NH - m - 40, { amp: 13, waves: 90, lines: 6, lw: 0.7, color: INK });
  guillocheBand(x, NW - m, m + 40, NW - m, NH - m - 40, { amp: 13, waves: 90, lines: 6, lw: 0.7, color: INK });
  // overskrift
  x.save(); x.fillStyle = INK; x.textAlign = "center";
  x.font = "700 26px Cinzel"; spaced(x, "KØBENHAVN  ·  1  ·  CHICAGO", NW / 2, 150, 6);
  x.font = "900 64px Cinzel"; spaced(x, "CHICAGENHAGEN", NW / 2, 232, 4);
  x.font = "italic 700 26px 'Playfair Display'"; x.fillText("ingen sympati · kun loyalitet", NW / 2, 284);
  x.restore();
  const pano = buildPano(x);
  buildMap(x); buildNiche(x); buildRoof(x); buildPhoneFrame(x);
  // mønt-række: tomme rammer
  for (const cx of BK.coins.xs) { x.save(); x.beginPath(); x.arc(cx, BK.coins.y, BK.coins.r + 10, 0, 6.3); x.setLineDash([3, 4]); x.strokeStyle = INK; x.lineWidth = 1; x.stroke(); x.restore(); }
  x.save(); x.fillStyle = INK; x.font = "700 22px Cinzel"; x.textAlign = "center"; spaced(x, "DE FEM DU HÆNGER MEST MED", NW / 2, 1428, 4); x.restore();
  x.save(); x.fillStyle = INK; x.font = "700 22px Cinzel"; x.textAlign = "center"; spaced(x, "HOLD DIT MÅL I SIGTE", NW / 2, 2050, 6); x.restore();
  x.restore();
  x.save(); x.strokeStyle = "rgba(60,70,50,0.6)"; x.lineWidth = 1.5; x.beginPath(); roundRect(x, 0.5, 0.5, NW - 1, NH - 1, 22); x.stroke(); x.restore();
  return { canvas: c, pano };
}
