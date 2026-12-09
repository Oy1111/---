// Bagside-effekter (verset): hver linje får sin hændelse i den graverede verden.
import { W, H, PAL, clamp, lin, mix, ease, easeOut, easeIn, easeOutBack, smooth, rng, noise1, mkCanvas, hatch, rosette, foilFill } from "./lib.js";
import { NW, NH } from "./note.js";
import { BK, CITY, WINDOWS, archPath2 } from "./back.js";

const INK = "#173a34";
let C; // { at, LS, LINES }

export function all(x, t, back, ctx) {
  C = ctx;
  const { at, LS } = C;
  if (t < LS(12)) pano(x, t, back.pano);
  else pano(x, t, back.pano, true);
  snakes(x, t);
  route(x, t);
  statue(x, t);
  coins(x, t);
  roof(x, t);
  phone(x, t);
  burn(x, t);
}

// ---------- panorama: kog, nat, øje ----------
function pano(x, t, P, still) {
  const { at, LS } = C;
  const B = BK.pano, water = P.water;
  x.save();
  x.beginPath(); archPath2(x, B); x.clip();
  // termokrom: blækket bliver rødglødende på "KOGENDE"
  const hot = lin(t, at(7, "kogende") - 0.1, at(7, "kogende") + 0.35) * (1 - lin(t, LS(8) + 0.3, LS(8) + 1.2));
  if (hot > 0) {
    x.save(); x.globalCompositeOperation = "multiply";
    const g = x.createLinearGradient(0, B.y1, 0, B.y0);
    g.addColorStop(0, `rgba(230,70,20,${0.85 * hot})`); g.addColorStop(0.5, `rgba(240,140,40,${0.55 * hot})`); g.addColorStop(1, `rgba(250,200,120,${0.15 * hot})`);
    x.fillStyle = g; x.fillRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0); x.restore();
  }
  // kog: bobler + damp fra vandet
  const boil = lin(t, at(7, "varme") - 0.1, at(7, "kogende") + 0.2) * (1 - lin(t, LS(9), LS(9) + 0.8));
  if (boil > 0 && !still) {
    const r = rng(3);
    for (let i = 0; i < 70; i++) {
      const bx = B.x0 + 20 + r() * (B.x1 - B.x0 - 40), by = water + 8 + r() * (B.y1 - water - 40);
      const ph = (t * (1.2 + r()) + r()) % 1;
      const rad = (1.5 + r() * 4) * Math.sin(ph * Math.PI) * boil;
      x.strokeStyle = INK; x.lineWidth = 1; x.fillStyle = PAL.paper;
      x.beginPath(); x.arc(bx, by - ph * 6, rad, 0, 6.3); x.fill(); x.stroke();
    }
    x.save(); x.strokeStyle = INK; x.lineWidth = 1.3; x.lineCap = "round";
    for (let i = 0; i < 16; i++) {
      const sx = B.x0 + 40 + i * 52 + r() * 20, ph = (t * 0.6 + r()) % 1;
      x.globalAlpha = boil * Math.sin(ph * Math.PI) * 0.85;
      x.beginPath();
      for (let k = 0; k <= 30; k++) { const yy = water - k * 7 - ph * 60; const xx = sx + Math.sin(k * 0.45 + t * 3 + i) * (4 + k * 0.6); k ? x.lineTo(xx, yy) : x.moveTo(xx, yy); }
      x.stroke();
    }
    x.restore();
  }
  // nat: himlen bliver mørk, vinduerne tænder
  const night = lin(t, LS(8) - 0.1, at(8, "vågne") + 0.1);
  if (night > 0) {
    x.save(); x.globalCompositeOperation = "multiply";
    x.fillStyle = `rgba(28,46,70,${0.72 * night})`; x.fillRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0); x.restore();
    const on = lin(t, LS(8), at(8, "vågne") + 0.15);
    const r = rng(17);
    x.save(); x.globalCompositeOperation = "lighter";
    for (const [wx, wy, ww, wh] of WINDOWS) {
      const th = r();
      if (th > on) continue;
      const fl = 0.75 + 0.25 * noise1(t * 3 + wx);
      x.fillStyle = `rgba(255,196,90,${0.85 * fl})`; x.fillRect(wx, wy, ww, wh);
      x.fillStyle = `rgba(255,170,60,${0.12 * fl})`; x.fillRect(wx - 4, wy - 4, ww + 8, wh + 8);
    }
    // gadelygte
    const lamp = lin(t, at(8, "vågne") - 0.05, at(8, "vågne") + 0.1);
    if (lamp > 0) {
      const g = x.createRadialGradient(491, B.y1 - 145, 2, 491, B.y1 - 120, 120);
      g.addColorStop(0, `rgba(255,210,120,${0.9 * lamp})`); g.addColorStop(1, "rgba(255,180,80,0)");
      x.fillStyle = g; x.beginPath(); x.moveTo(486, B.y1 - 146); x.lineTo(420, B.y1 - 26); x.lineTo(570, B.y1 - 26); x.closePath(); x.fill();
      x.beginPath(); x.arc(491, B.y1 - 148, 30, 0, 6.3); x.fill();
    }
    x.restore();
  }
  // øjet i himlen
  eye(x, t);
  x.restore();
}

const EYE = { x: 450, y: 445, w: 150, h: 62 };
function eye(x, t) {
  const { at, LS } = C;
  const app = lin(t, LS(9) - 0.25, LS(9) + 0.3) * (1 - lin(t, LS(11) + 0.1, LS(11) + 0.6));
  if (app <= 0) return;
  const open = easeOutBack(lin(t, at(9, "åbne") - 0.1, at(9, "åbne") + 0.3), 1.6) * (1 - 0.92 * lin(t, at(10, "det") - 0.02, at(10, "det") + 0.08) * (1 - lin(t, at(10, "det") + 0.12, at(10, "det") + 0.24)));
  const { x: ex, y: ey, w, h } = EYE;
  x.save(); x.globalAlpha = app;
  // glorie
  x.save(); x.strokeStyle = PAL.goldLo; x.lineWidth = 1.2;
  for (let i = 0; i < 72; i++) { const a = (i / 72) * Math.PI * 2 + t * 0.05; const r0 = w * 0.95, r1 = w * (1.35 + 0.15 * (i % 2)); x.beginPath(); x.moveTo(ex + Math.cos(a) * r0, ey + Math.sin(a) * r0 * 0.8); x.lineTo(ex + Math.cos(a) * r1, ey + Math.sin(a) * r1 * 0.8); x.stroke(); }
  x.restore();
  // papir-baggrund (lys sky)
  const g = x.createRadialGradient(ex, ey, 10, ex, ey, w * 1.2);
  g.addColorStop(0, "rgba(255,240,200,0.95)"); g.addColorStop(0.7, "rgba(240,225,180,0.6)"); g.addColorStop(1, "rgba(240,225,180,0)");
  x.fillStyle = g; x.beginPath(); x.ellipse(ex, ey, w * 1.25, w * 1.0, 0, 0, 6.3); x.fill();
  // trekant (som på gamle sedler)
  x.save(); x.strokeStyle = INK; x.lineWidth = 2.2; x.beginPath(); x.moveTo(ex, ey - w * 0.95); x.lineTo(ex + w * 1.05, ey + w * 0.62); x.lineTo(ex - w * 1.05, ey + w * 0.62); x.closePath(); x.stroke(); x.restore();
  // øjenlåg (mandelform)
  const almond = (c, k) => { c.moveTo(ex - w, ey); c.bezierCurveTo(ex - w * 0.45, ey - h * 1.6 * k, ex + w * 0.45, ey - h * 1.6 * k, ex + w, ey); c.bezierCurveTo(ex + w * 0.45, ey + h * 1.3 * k, ex - w * 0.45, ey + h * 1.3 * k, ex - w, ey); c.closePath(); };
  const k = Math.max(0.03, open);
  x.save(); x.beginPath(); almond(x, k); x.clip();
  x.fillStyle = "#f5efdd"; x.fillRect(ex - w, ey - h * 2, w * 2, h * 4);
  hatch(x, null, { angle: 0, spacing: 3, step: 3, color: INK, bbox: [ex - w, ey - h * 2, ex + w, ey + h * 2], weight: (px, py) => 0.1 + 0.5 * Math.pow(Math.abs(px - ex) / w, 2) });
  // iris = guilloche-rosette
  const R = h * 0.95;
  x.beginPath(); x.arc(ex, ey, R, 0, 6.3); x.fillStyle = "#e9dfc2"; x.fill();
  rosette(x, ex, ey, { R: R * 0.95, r: R * 0.34, d: R * 0.55, copies: 14, color: INK, lw: 0.9, steps: 500, rot: t * 0.3 });
  x.lineWidth = 3; x.strokeStyle = INK; x.beginPath(); x.arc(ex, ey, R, 0, 6.3); x.stroke();
  // ting i iris (linje 10)
  irisThings(x, t, ex, ey, R * 0.62);
  x.restore();
  x.save(); x.beginPath(); almond(x, k); x.strokeStyle = INK; x.lineWidth = 3; x.stroke();
  // øvre låg + vipper
  x.lineWidth = 1.4;
  for (let i = 0; i < 16; i++) { const u = i / 15; const px = mix(ex - w * 0.8, ex + w * 0.8, u); const py = ey - h * 1.2 * k * Math.sin(u * Math.PI) - 2; x.beginPath(); x.moveTo(px, py); x.lineTo(px + (u - 0.5) * 18, py - 14); x.stroke(); }
  x.beginPath(); x.moveTo(ex - w * 1.02, ey - 6); x.bezierCurveTo(ex - w * 0.45, ey - h * 2.0 * k - 12, ex + w * 0.45, ey - h * 2.0 * k - 12, ex + w * 1.02, ey - 6); x.stroke();
  x.restore();
  x.restore();
}

function irisThings(x, t, cx, cy, R) {
  const { at } = C;
  const ts = [at(10, 1), at(10, 3), at(10, "så"), at(10, "det") + 0.25];
  let idx = -1; for (let i = 0; i < 3; i++) if (t >= ts[i] - 0.03 && t < ts[i + 1] - 0.03) idx = i;
  x.save();
  // pupil
  x.beginPath(); x.arc(cx, cy, R, 0, 6.3); x.fillStyle = "#0c1f1b"; x.fill();
  if (idx >= 0) {
    const k = easeOut(lin(t, ts[idx] - 0.03, ts[idx] + 0.12));
    x.save(); x.beginPath(); x.arc(cx, cy, R * 0.94, 0, 6.3); x.clip();
    x.globalAlpha = k; x.translate(cx, cy); x.scale(R / 40 * (0.8 + 0.2 * k), R / 40 * (0.8 + 0.2 * k));
    x.strokeStyle = "#f3dc95"; x.fillStyle = "#f3dc95"; x.lineWidth = 2.2; x.lineCap = "round"; x.lineJoin = "round";
    if (idx === 0) { // bil
      x.beginPath(); x.moveTo(-36, 8); x.lineTo(-34, -2); x.lineTo(-18, -6); x.lineTo(-8, -18); x.lineTo(14, -18); x.lineTo(24, -6); x.lineTo(36, -3); x.lineTo(37, 8); x.closePath(); x.stroke();
      for (const wx of [-20, 22]) { x.beginPath(); x.arc(wx, 9, 7, 0, 6.3); x.stroke(); }
      x.beginPath(); x.moveTo(-6, -15); x.lineTo(-6, -6); x.moveTo(12, -15); x.lineTo(19, -6); x.stroke();
    } else if (idx === 1) { // sedler i bundt
      for (let i = 0; i < 4; i++) { x.strokeRect(-30 + i * 3, -14 - i * 5, 56, 26); }
      x.beginPath(); x.arc(-2 + 9, -14 - 15 + 13, 7, 0, 6.3); x.stroke();
    } else { // tremmer
      for (let i = -3; i <= 3; i++) { x.beginPath(); x.moveTo(i * 10, -34); x.lineTo(i * 10, 34); x.stroke(); }
      x.beginPath(); x.moveTo(-34, -20); x.lineTo(34, -20); x.moveTo(-34, 20); x.lineTo(34, 20); x.stroke();
    }
    x.restore();
  }
  // refleks
  x.fillStyle = "rgba(255,255,255,0.85)"; x.beginPath(); x.ellipse(cx - R * 0.35, cy - R * 0.4, R * 0.2, R * 0.13, -0.5, 0, 6.3); x.fill();
  x.restore();
}

// ---------- slanger i hjørnerne ----------
function snakes(x, t) {
  const { at, LS } = C;
  const k = lin(t, at(11, "slanger") - 0.3, at(11, "slanger") + 0.9);
  const fade = 1 - lin(t, LS(12) + 0.2, LS(12) + 0.7);
  if (k <= 0 || fade <= 0) return;
  const m = 50;
  const paths = [
    [[m, m], [1, 0]], [[NW - m, m], [0, 1]], [[NW - m, NH - m], [-1, 0]], [[m, NH - m], [0, -1]],
  ];
  x.save(); x.globalAlpha = fade;
  paths.forEach(([[sx, sy], [dx, dy]], i) => {
    const len = easeOut(k) * 420;
    const pts = [];
    for (let s = 0; s <= len; s += 4) {
      const w = Math.sin(s * 0.045 - t * 9 + i) * 16 * Math.min(1, s / 60);
      pts.push([sx + dx * s - dy * w, sy + dy * s + dx * w]);
    }
    if (pts.length < 3) return;
    // krop: tyk mørk linje med lyse skæl-streger
    x.lineCap = "round"; x.lineJoin = "round";
    x.strokeStyle = PAL.paper; x.lineWidth = 22; strokePts(x, pts);
    x.strokeStyle = INK; x.lineWidth = 17; strokePts(x, pts);
    x.strokeStyle = PAL.paper; x.lineWidth = 1.1;
    for (let j = 2; j < pts.length - 1; j += 2) {
      const [ax, ay] = pts[j], [bx, by] = pts[j + 1]; const nx = -(by - ay), ny = bx - ax; const L = Math.hypot(nx, ny) || 1;
      x.beginPath(); x.moveTo(ax + nx / L * 7, ay + ny / L * 7); x.lineTo(ax - nx / L * 7, ay - ny / L * 7); x.stroke();
    }
    // hoved
    const [hx, hy] = pts[pts.length - 1], [px, py] = pts[pts.length - 4];
    const a = Math.atan2(hy - py, hx - px);
    x.save(); x.translate(hx, hy); x.rotate(a);
    x.fillStyle = INK; x.beginPath(); x.ellipse(6, 0, 18, 12, 0, 0, 6.3); x.fill();
    x.fillStyle = "#f3dc95"; x.beginPath(); x.arc(12, -5, 3.2, 0, 6.3); x.fill(); x.beginPath(); x.arc(12, 5, 3.2, 0, 6.3); x.fill();
    const tong = (Math.sin(t * 20 + i) > 0) ? 1 : 0;
    if (tong) { x.strokeStyle = PAL.red; x.lineWidth = 2; x.beginPath(); x.moveTo(22, 0); x.lineTo(36, 0); x.lineTo(42, -5); x.moveTo(36, 0); x.lineTo(42, 5); x.stroke(); }
    x.restore();
  });
  // hvisken i krogene
  const wk = lin(t, at(11, "krogene") - 0.15, at(11, "krogene") + 0.2);
  if (wk > 0) {
    x.fillStyle = PAL.red; x.font = "italic 700 40px 'Playfair Display'"; x.textAlign = "center";
    const sp = [[170, 160, -0.2], [NW - 170, 200, 0.2], [NW - 180, NH - 150, -0.15], [180, NH - 190, 0.15]];
    sp.forEach(([wx, wy, r], i) => { x.save(); x.globalAlpha = wk * fade; x.translate(wx, wy); x.rotate(r); x.scale(easeOutBack(wk), easeOutBack(wk)); x.fillText(i % 2 ? "pssst…" : "hør her…", 0, 0); x.restore(); });
  }
  x.restore();
}
function strokePts(x, pts) { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.stroke(); }

// ---------- rute Chicago -> København ----------
function route(x, t) {
  const { at, LS } = C;
  const k = lin(t, LS(12) + 0.1, at(12, "distance") + 0.1);
  if (t < LS(12) - 0.2) return;
  const A = CITY.CHI, Bc = CITY.CPH, cp = { x: 330, y: 960 };
  const q = (u) => ({ x: (1 - u) * (1 - u) * A.x + 2 * (1 - u) * u * cp.x + u * u * Bc.x, y: (1 - u) * (1 - u) * A.y + 2 * (1 - u) * u * cp.y + u * u * Bc.y });
  x.save();
  x.beginPath(); x.rect(BK.map.x0, BK.map.y0, BK.map.x1 - BK.map.x0, BK.map.y1 - BK.map.y0); x.clip();
  // fodspor langs ruten
  const n = 26;
  for (let i = 0; i < n; i++) {
    const u = i / n;
    if (u > k) break;
    const p = q(u), p2 = q(u + 0.01), a = Math.atan2(p2.y - p.y, p2.x - p.x);
    x.save(); x.translate(p.x, p.y); x.rotate(a); x.translate(0, i % 2 ? 6 : -6);
    x.fillStyle = PAL.red; x.beginPath(); x.ellipse(0, 0, 6, 3.4, 0, 0, 6.3); x.fill(); x.beginPath(); x.ellipse(7, 0, 2.6, 2.6, 0, 0, 6.3); x.fill();
    x.restore();
  }
  // stiplet linje
  x.setLineDash([7, 6]); x.strokeStyle = PAL.red; x.lineWidth = 2.2; x.beginPath();
  for (let u = 0; u <= k; u += 0.01) { const p = q(u); u ? x.lineTo(p.x, p.y) : x.moveTo(p.x, p.y); }
  x.stroke(); x.setLineDash([]);
  // vandrer-prik
  if (k > 0 && k < 1) { const p = q(k); x.fillStyle = PAL.red; x.beginPath(); x.arc(p.x, p.y, 7, 0, 6.3); x.fill(); }
  if (k >= 1) { const pk = easeOutBack(lin(t, at(12, "distance") + 0.1, at(12, "distance") + 0.4)); x.strokeStyle = PAL.red; x.lineWidth = 3; x.beginPath(); x.arc(Bc.x, Bc.y, 20 * pk, 0, 6.3); x.stroke(); }
  // kartouche med afstand
  const ck = easeOut(lin(t, LS(12), LS(12) + 0.4));
  x.save(); x.globalAlpha = ck;
  x.fillStyle = PAL.paper; x.strokeStyle = INK; x.lineWidth = 2;
  const cx = 335, cy = 1300;
  x.beginPath(); x.rect(cx - 95, cy - 30, 190, 60); x.fill(); x.stroke(); x.strokeRect(cx - 89, cy - 24, 178, 48);
  const km = Math.round(6900 * ease(k));
  x.fillStyle = INK; x.font = "900 30px Cinzel"; x.textAlign = "center"; x.textBaseline = "middle";
  x.fillText(km.toLocaleString("da-DK") + " KM", cx, cy + 2);
  x.restore();
  x.restore();
}

// ---------- statue i nichen ----------
function statue(x, t) {
  const { at, LS } = C;
  const rise = easeOut(lin(t, LS(13) - 0.1, at(13, "mirakel") + 0.25));
  if (rise <= 0) return;
  const B = BK.niche, cx = (B.x0 + B.x1) / 2, foot = B.y1 - 92;
  const glow = lin(t, at(13, "mirakel") - 0.05, at(13, "mirakel") + 0.2);
  const settle = lin(t, at(13, "stående") - 0.05, at(13, "stående") + 0.25);
  x.save();
  x.beginPath(); x.moveTo(B.x0, B.y1); x.lineTo(B.x0, B.y0 + 150); x.arc(cx, B.y0 + 150, (B.x1 - B.x0) / 2, Math.PI, 0); x.lineTo(B.x1, B.y1); x.closePath(); x.clip();
  // stråler (mirakel)
  if (glow > 0) {
    x.save(); x.globalCompositeOperation = "lighter";
    const g = x.createRadialGradient(cx, B.y0 + 140, 5, cx, B.y0 + 140, 230);
    g.addColorStop(0, `rgba(255,220,140,${0.75 * glow})`); g.addColorStop(1, "rgba(255,200,120,0)");
    x.fillStyle = g; x.fillRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0); x.restore();
    x.save(); x.strokeStyle = PAL.goldLo; x.globalAlpha = glow; x.lineWidth = 1.4;
    for (let i = 0; i < 40; i++) { const a = (i / 40) * Math.PI * 2 + t * 0.2; x.beginPath(); x.moveTo(cx + Math.cos(a) * 60, B.y0 + 140 + Math.sin(a) * 60); x.lineTo(cx + Math.cos(a) * 260, B.y0 + 140 + Math.sin(a) * 260); x.stroke(); }
    x.restore();
  }
  x.restore();
  // figur (rejser sig op af soklen)
  x.save();
  x.beginPath(); x.rect(B.x0, B.y0 - 50, B.x1 - B.x0, foot - B.y0 + 50); x.clip();
  const dy = (1 - rise) * 230 + Math.sin(settle * Math.PI) * -6;
  x.translate(cx, foot + dy);
  figure(x, 1.0, t);
  x.restore();
  if (settle > 0 && settle < 1) { x.save(); x.globalAlpha = (1 - settle) * 0.7; x.fillStyle = PAL.paperShade; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI; x.beginPath(); x.arc(cx + Math.cos(a) * (40 + settle * 50), foot - Math.sin(a) * 10 * settle, 4 * (1 - settle) + 1, 0, 6.3); x.fill(); } x.restore(); }
}

// graveret hættefigur (fødder i 0,0), højde ~215, lys fra venstre
export function figure(x, s, t, o = {}) {
  const ink = o.color || INK;
  x.save(); x.scale(s, s);
  const breathe = Math.sin(t * 2.2) * 0.8;
  const shade = (path, bb, base, cross = true) => {
    x.save(); x.beginPath(); path(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
    hatch(x, path, { angle: 90, spacing: 2.3, step: 2, color: ink, bbox: bb, weight: (px) => base + 0.5 * clamp((px + 6) / 46) });
    if (cross) hatch(x, path, { angle: 35, spacing: 2.8, step: 2, color: ink, bbox: bb, weight: (px) => clamp((px - 6) / 36) * 0.75 });
    x.save(); x.beginPath(); path(x); x.strokeStyle = ink; x.lineWidth = 1.7; x.lineJoin = "round"; x.stroke(); x.restore();
  };
  // ben (bukser) med mellemrum
  const legL = (c) => { c.moveTo(-26, -88); c.lineTo(-3, -88); c.lineTo(-5, -4); c.lineTo(-24, -4); c.closePath(); };
  const legR = (c) => { c.moveTo(3, -88); c.lineTo(26, -88); c.lineTo(24, -4); c.lineTo(5, -4); c.closePath(); };
  shade(legL, [-30, -90, 0, 0], 0.35); shade(legR, [0, -90, 30, 0], 0.45);
  // sko
  x.fillStyle = ink; x.beginPath(); x.ellipse(-16, -2, 15, 6, 0, 0, 6.3); x.fill(); x.beginPath(); x.ellipse(16, -2, 15, 6, 0, 0, 6.3); x.fill();
  x.fillStyle = PAL.paper; x.fillRect(-29, -3, 26, 2); x.fillRect(3, -3, 26, 2);
  // hættetrøje (krop)
  const torso = (c) => { c.moveTo(-24, -170 + breathe); c.quadraticCurveTo(-44, -166, -46, -146); c.lineTo(-40, -84); c.quadraticCurveTo(0, -76, 40, -84); c.lineTo(46, -146); c.quadraticCurveTo(44, -166, 24, -170 + breathe); c.closePath(); };
  shade(torso, [-48, -172, 48, -76], 0.25);
  // arme langs siden
  const armL = (c) => { c.moveTo(-44, -150); c.quadraticCurveTo(-58, -120, -54, -92); c.lineTo(-42, -90); c.quadraticCurveTo(-44, -120, -36, -140); c.closePath(); };
  const armR = (c) => { c.moveTo(44, -150); c.quadraticCurveTo(58, -120, 54, -92); c.lineTo(42, -90); c.quadraticCurveTo(44, -120, 36, -140); c.closePath(); };
  shade(armL, [-60, -152, -34, -88], 0.3, false); shade(armR, [34, -152, 60, -88], 0.7);
  // hænder
  x.fillStyle = ink; x.beginPath(); x.ellipse(-48, -86, 6, 7, 0, 0, 6.3); x.fill(); x.beginPath(); x.ellipse(48, -86, 6, 7, 0, 0, 6.3); x.fill();
  // mavelomme + snore
  x.strokeStyle = ink; x.lineWidth = 1.3;
  x.beginPath(); x.moveTo(-22, -112); x.lineTo(22, -112); x.lineTo(26, -92); x.lineTo(-26, -92); x.closePath(); x.stroke();
  x.beginPath(); x.moveTo(-7, -168); x.lineTo(-9, -146); x.moveTo(7, -168); x.lineTo(9, -146); x.stroke();
  // hætte + ansigtsåbning
  const hood = (c) => { c.moveTo(-26, -166 + breathe); c.quadraticCurveTo(-34, -196, -22, -214); c.quadraticCurveTo(-4, -232, 16, -220); c.quadraticCurveTo(32, -206, 26, -166 + breathe); c.quadraticCurveTo(0, -158, -26, -166 + breathe); c.closePath(); };
  shade(hood, [-36, -232, 34, -156], 0.3);
  x.fillStyle = "#0c1f1b"; x.beginPath(); x.ellipse(-1, -190, 13, 17, 0, 0, 6.3); x.fill();
  // svag kontur af kind/næse i lyset
  x.strokeStyle = "rgba(236,229,204,0.55)"; x.lineWidth = 1; x.beginPath(); x.moveTo(-8, -196); x.quadraticCurveTo(-11, -186, -6, -178); x.stroke();
  x.restore();
}

// ---------- fem mønter ----------
function coins(x, t) {
  const { at, LS } = C;
  if (t < LS(14) - 0.1) return;
  const Cn = BK.coins;
  Cn.xs.forEach((cx, i) => {
    const t0 = LS(14) + 0.05 + i * 0.17;
    const k = lin(t, t0, t0 + 0.55);
    if (k <= 0) return;
    let y = Cn.y - (1 - easeOutBack(k, 2.2)) * 260;
    let spin = Math.cos((1 - easeOut(k)) * Math.PI * 5);
    let rot = 0, dx = 0, alpha = 1;
    const bums = i === 3;
    if (bums) {
      const fly = easeIn(lin(t, at(15, "bumser") + 0.25, at(15, "bumser") + 0.85));
      dx = fly * 520; y -= fly * 420 - fly * fly * 200; rot = fly * 6; spin = Math.cos(fly * 14) || 0.1; alpha = 1 - lin(t, at(15, "bumser") + 0.7, at(15, "bumser") + 0.9);
    }
    const ring = lin(t, at(14, "fem") - 0.05, at(14, "fem") + 0.15) * (1 - lin(t, at(14, "fem") + 0.3, at(14, "fem") + 0.7));
    x.save(); x.globalAlpha = alpha; x.translate(cx + dx, y); x.rotate(rot); x.scale(Math.max(0.06, Math.abs(spin)), 1);
    coin(x, Cn.r, i, bums, t, bums ? lin(t, at(15, "bumser") - 0.08, at(15, "bumser") + 0.12) : 0);
    x.restore();
    if (ring > 0 && !bums) { x.save(); x.globalCompositeOperation = "lighter"; x.globalAlpha = ring; const g = x.createRadialGradient(cx, Cn.y, Cn.r * 0.5, cx, Cn.y, Cn.r * 1.6); g.addColorStop(0, "rgba(255,230,150,0.6)"); g.addColorStop(1, "rgba(255,230,150,0)"); x.fillStyle = g; x.fillRect(cx - Cn.r * 2, Cn.y - Cn.r * 2, Cn.r * 4, Cn.r * 4); x.restore(); }
  });
}

function coin(x, R, i, bums, t, crack) {
  const g = x.createLinearGradient(-R, -R, R, R);
  if (bums) { g.addColorStop(0, "#7b6a4a"); g.addColorStop(1, "#3f3524"); }
  else { g.addColorStop(0, "#f3dc95"); g.addColorStop(0.5, "#c8a24e"); g.addColorStop(1, "#7d5d1f"); }
  x.save();
  x.shadowColor = "rgba(0,0,0,0.4)"; x.shadowBlur = 10; x.shadowOffsetY = 5;
  x.fillStyle = g; x.beginPath(); x.arc(0, 0, R, 0, 6.3); x.fill();
  x.restore();
  // riflet kant
  x.strokeStyle = bums ? "#2a2318" : "#6b4f18"; x.lineWidth = 1.2;
  for (let a = 0; a < 6.28; a += 0.08) { x.beginPath(); x.moveTo(Math.cos(a) * (R - 1), Math.sin(a) * (R - 1)); x.lineTo(Math.cos(a) * (R - 7), Math.sin(a) * (R - 7)); x.stroke(); }
  x.lineWidth = 2; x.beginPath(); x.arc(0, 0, R - 9, 0, 6.3); x.stroke();
  // profil-silhuet (fem forskellige frisurer)
  x.fillStyle = bums ? "#2a2318" : "#6b4f18";
  x.save(); x.translate(4, 6);
  x.beginPath();
  x.moveTo(-10, 30); x.quadraticCurveTo(-24, 10, -22, -10); x.quadraticCurveTo(-20, -32, 0, -36); x.quadraticCurveTo(20, -36, 24, -16);
  x.lineTo(30, -4); x.lineTo(24, 0); x.quadraticCurveTo(26, 8, 20, 12); x.quadraticCurveTo(20, 22, 8, 22); x.lineTo(10, 34); x.closePath(); x.fill();
  if (i === 0) { x.beginPath(); x.arc(-4, -34, 12, 0, 6.3); x.fill(); }
  if (i === 1) { x.fillRect(-22, -44, 40, 10); x.fillRect(-6, -38, 34, 6); }
  if (i === 2) { for (let k = 0; k < 6; k++) { x.beginPath(); x.moveTo(-20 + k * 6, -30); x.quadraticCurveTo(-26 + k * 6, -6, -22 + k * 4, 14); x.lineWidth = 3; x.strokeStyle = x.fillStyle; x.stroke(); } }
  if (i === 4) { x.beginPath(); x.ellipse(0, -36, 24, 10, -0.2, 0, 6.3); x.fill(); }
  x.restore();
  x.fillStyle = bums ? "#2a2318" : "#6b4f18"; x.font = "700 11px Cinzel"; x.textAlign = "center";
  x.fillText(bums ? "BUMS" : "VEN", 0, R - 14);
  if (bums) {
    // buler + revner
    x.strokeStyle = "#1a150e"; x.lineWidth = 1.4;
    x.beginPath(); x.moveTo(-R * 0.6, -R * 0.2); x.lineTo(-R * 0.2, -R * 0.1); x.lineTo(0, -R * 0.4); x.lineTo(R * 0.3, -R * 0.3); x.stroke();
    if (crack > 0) {
      x.lineWidth = 3; x.strokeStyle = "#0d0b07";
      x.beginPath(); x.moveTo(-R * 0.8, R * 0.5 * crack); x.lineTo(-R * 0.1, 0); x.lineTo(R * 0.2 * crack, R * 0.4); x.lineTo(R * 0.85, R * 0.1 * crack); x.stroke();
      x.save(); x.rotate(-0.3); x.globalAlpha = crack; x.strokeStyle = PAL.red; x.lineWidth = 3; x.strokeRect(-46, -16, 92, 32); x.fillStyle = PAL.red; x.font = "900 24px Cinzel"; x.textBaseline = "middle"; x.fillText("FALSK", 0, 2); x.restore();
    }
  }
}

// ---------- brand i hjørnet (linje 16-18) ----------
function burnRadius(a, R, seed) { return R * (1 + 0.28 * noise1(a * 3 + seed) + 0.12 * noise1(a * 9 + seed * 2)); }
function burn(x, t) {
  const { at, LS } = C;
  if (t < LS(16) - 0.1) return;
  const cx = 0, cy = NH;
  const R = easeOut(lin(t, at(16, "få") - 0.1, at(16, "få") + 0.6)) * 70 + easeOut(lin(t, at(17, "lidt") - 0.15, at(17, "lidt") + 0.5)) * 85;
  const live = 1 - lin(t, at(18, "hjælp") - 0.2, LINES18to(t) );
  // gnist der falder
  const sk = lin(t, LS(16) - 0.05, at(16, "få") - 0.05);
  if (sk > 0 && sk < 1) {
    const sx = mix(260, 70, easeIn(sk)), sy = mix(1640, NH - 60, easeIn(sk));
    x.save(); x.globalCompositeOperation = "lighter";
    const g = x.createRadialGradient(sx, sy, 1, sx, sy, 26); g.addColorStop(0, "rgba(255,230,160,1)"); g.addColorStop(0.3, "rgba(255,140,40,0.8)"); g.addColorStop(1, "rgba(255,80,0,0)");
    x.fillStyle = g; x.beginPath(); x.arc(sx, sy, 26, 0, 6.3); x.fill();
    x.strokeStyle = "rgba(255,160,60,0.6)"; x.lineWidth = 2; x.beginPath(); x.moveTo(sx, sy); x.lineTo(sx + 30, sy - 60); x.stroke();
    x.restore();
  }
  if (R <= 1) return;
  const poly = (c, rr) => { for (let i = 0; i <= 60; i++) { const a = -Math.PI / 2 + (i / 60) * (Math.PI / 2); const r = burnRadius(a, rr, 3); const px = cx + Math.cos(a) * r, py = cy + Math.sin(a) * r; i ? c.lineTo(px, py) : c.moveTo(cx, cy), c.lineTo(px, py); } c.closePath(); };
  x.save();
  // forkullet rand
  x.beginPath(); poly(x, R * 1.35); x.fillStyle = "rgba(60,35,15,0.55)"; x.fill();
  x.beginPath(); poly(x, R * 1.15); x.fillStyle = "rgba(35,20,8,0.85)"; x.fill();
  // hul (bordet ses)
  x.beginPath(); poly(x, R); x.fillStyle = "#0b1411"; x.fill();
  // glødende kant
  x.globalCompositeOperation = "lighter";
  x.lineWidth = 5; x.strokeStyle = `rgba(255,120,30,${0.9 * live})`; x.shadowColor = "rgba(255,120,30,1)"; x.shadowBlur = 18;
  x.beginPath(); for (let i = 0; i <= 60; i++) { const a = -Math.PI / 2 + (i / 60) * (Math.PI / 2); const r = burnRadius(a, R * 1.06, 3); const px = cx + Math.cos(a) * r, py = cy + Math.sin(a) * r; i ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke();
  // gløder
  const r = rng(9);
  for (let i = 0; i < 30; i++) { const a = -Math.PI / 2 + r() * Math.PI / 2; const rr = burnRadius(a, R * 1.1, 3) + r() * 20; const ph = (t * (0.6 + r()) + r()) % 1; const px = cx + Math.cos(a) * rr + ph * 20, py = cy + Math.sin(a) * rr - ph * 90; x.fillStyle = `rgba(255,${150 + r() * 80},60,${(1 - ph) * live})`; x.beginPath(); x.arc(px, py, 1.5 + r() * 2.5, 0, 6.3); x.fill(); }
  x.restore();
  // flænge (på "LIDT")
  const tear = easeOut(lin(t, at(17, "lidt") - 0.05, at(17, "lidt") + 0.35));
  if (tear > 0) {
    x.save();
    x.globalAlpha = 1 - lin(t, LS(18) - 0.2, LS(18) + 0.4);
    const pts = [[R * 0.8, NH - R * 0.9]]; const rr = rng(4);
    for (let i = 1; i <= 7; i++) pts.push([R * 0.8 + i * 13 * tear + (rr() - 0.5) * 8, NH - R * 0.9 - i * 15 * tear + (rr() - 0.5) * 8]);
    x.strokeStyle = "#0b1411"; x.lineWidth = 3.5; x.lineJoin = "miter"; strokePts(x, pts);
    x.strokeStyle = "rgba(255,255,255,0.7)"; x.lineWidth = 1; x.translate(3, 2); strokePts(x, pts);
    x.restore();
  }
  // røg
  x.save();
  for (let i = 0; i < 10; i++) { const ph = (t * 0.35 + i / 10) % 1; const sx = R * 0.5 + i * 8 + Math.sin(t + i) * 20, sy = NH - R - ph * 300; x.globalAlpha = 0.25 * (1 - ph) * clamp(R / 60); x.fillStyle = "#8f9a90"; x.beginPath(); x.arc(sx, sy, 20 + ph * 40, 0, 6.3); x.fill(); }
  x.restore();
}
function LINES18to(t) { return C.LINES[18].to; }

// ---------- tagtop: figur, stjerne, teleskop ----------
const STAR = { x: 480, y: 1715 };
function roof(x, t) {
  const { at, LS } = C;
  if (t < LS(18) - 0.3) return;
  const B = BK.roof;
  x.save();
  x.beginPath(); x.rect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0); x.clip();
  // stjernen (målet)
  const sk = easeOutBack(lin(t, at(19, "mål") - 0.1, at(19, "mål") + 0.25));
  if (sk > 0) {
    const flare = lin(t, at(20, "målet") - 0.05, at(20, "målet") + 0.15) * (1 - lin(t, at(20, "målet") + 0.4, LS(21) + 0.3));
    x.save(); x.globalCompositeOperation = "lighter";
    const g = x.createRadialGradient(STAR.x, STAR.y, 2, STAR.x, STAR.y, 70 + flare * 80);
    g.addColorStop(0, "rgba(255,235,170,0.95)"); g.addColorStop(1, "rgba(255,200,90,0)");
    x.fillStyle = g; x.beginPath(); x.arc(STAR.x, STAR.y, 150, 0, 6.3); x.fill(); x.restore();
    x.save(); x.translate(STAR.x, STAR.y); x.scale(sk, sk); x.rotate(t * 0.4);
    x.fillStyle = PAL.goldHi; x.beginPath();
    for (let i = 0; i < 16; i++) { const r = i % 2 ? 6 : 22 + flare * 14; const a = (i / 16) * Math.PI * 2; i ? x.lineTo(Math.cos(a) * r, Math.sin(a) * r) : x.moveTo(Math.cos(a) * r, Math.sin(a) * r); } x.closePath(); x.fill();
    x.restore();
    // sigte-ring (guilloche) strammer på "SIGTE"
    const ring = lin(t, at(19, "sigte") - 0.1, at(19, "sigte") + 0.4);
    if (ring > 0) rosette(x, STAR.x, STAR.y, { R: mix(120, 44, easeOut(ring)), r: mix(45, 16, easeOut(ring)), d: mix(70, 26, easeOut(ring)), copies: 10, color: PAL.gold, lw: 1.2, steps: 500, rot: t * 0.5, alpha: ring * (1 - lin(t, LS(21), LS(21) + 0.4)) });
    // øjenlåg om stjernen på "ØJE"
    const ek = lin(t, at(20, "øje") - 0.08, at(20, "øje") + 0.15) * (1 - lin(t, at(20, "målet") - 0.1, at(20, "målet") + 0.1));
    if (ek > 0) { x.save(); x.globalAlpha = ek; x.strokeStyle = PAL.goldHi; x.lineWidth = 3; x.beginPath(); x.moveTo(STAR.x - 80, STAR.y); x.quadraticCurveTo(STAR.x, STAR.y - 60, STAR.x + 80, STAR.y); x.quadraticCurveTo(STAR.x, STAR.y + 55, STAR.x - 80, STAR.y); x.stroke(); x.restore(); }
  }
  // figuren på taget
  const fk = easeOut(lin(t, LS(18) + 0.2, LS(18) + 0.8));
  x.save(); x.translate(300, 1874 + (1 - fk) * 60); figure(x, 0.6, t); x.restore();
  // teleskop på stativ
  const tk = easeOut(lin(t, LS(21) - 0.2, LS(21) + 0.3));
  if (tk > 0) {
    const ang = mix(-0.15, -0.72, ease(lin(t, at(21, "højt") - 0.2, at(21, "højt") + 0.25)));
    x.save(); x.translate(360, 1866); x.globalAlpha = tk;
    x.strokeStyle = INK; x.lineWidth = 3; x.beginPath(); x.moveTo(0, -60); x.lineTo(-24, 0); x.moveTo(0, -60); x.lineTo(22, 0); x.moveTo(0, -60); x.lineTo(2, 4); x.stroke();
    x.translate(0, -62); x.rotate(ang);
    const tube = (c) => { c.moveTo(-40, -9); c.lineTo(90, -14); c.lineTo(90, 14); c.lineTo(-40, 9); c.closePath(); };
    x.beginPath(); tube(x); x.fillStyle = PAL.gold; x.fill();
    hatch(x, tube, { angle: 0, spacing: 2.2, step: 2, color: PAL.goldLo, bbox: [-42, -16, 92, 16], weight: (px, py) => 0.2 + 0.6 * clamp((py + 14) / 28) });
    x.strokeStyle = INK; x.lineWidth = 1.6; x.beginPath(); tube(x); x.stroke();
    x.fillStyle = INK; x.fillRect(84, -16, 10, 32); x.fillRect(-48, -7, 10, 14);
    x.restore();
  }
  x.restore();
}

// ---------- telefon + pokal der går op i røg ----------
function phone(x, t) {
  const { at, LS } = C;
  if (t < LS(22) - 0.6) return;
  const B = BK.phone, cx = (B.x0 + B.x1) / 2, cy = 1880;
  const ringK = lin(t, at(22, "telefonen") - 0.05, at(22, "telefonen") + 0.6);
  const shake = ringK > 0 && ringK < 1 ? Math.sin(t * 70) * 3 * (1 - ringK) : 0;
  x.save();
  x.beginPath(); x.rect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0); x.clip();
  // pokal (ambitionen) over telefonen
  const dis = lin(t, at(23, "røg") - 0.05, at(23, "ambitionen") + 0.6);
  const cupIn = easeOut(lin(t, LS(23) - 0.2, LS(23) + 0.25));
  if (cupIn > 0) { x.save(); x.translate(cx, 1752); x.scale(1.35, 1.35); trophy(x, 0, 0, cupIn, dis, t); x.restore(); }
  // telefon
  x.save(); x.translate(cx + shake, cy);
  const base = (c) => { c.moveTo(-80, 40); c.lineTo(-62, -30); c.quadraticCurveTo(0, -46, 62, -30); c.lineTo(80, 40); c.closePath(); };
  x.beginPath(); base(x); x.fillStyle = PAL.paper; x.fill();
  hatch(x, base, { angle: 0, spacing: 2.2, step: 2, color: INK, bbox: [-82, -48, 82, 42], weight: (px, py) => 0.45 + 0.45 * clamp((py + 30) / 70) + 0.15 * clamp(px / 80) });
  x.strokeStyle = INK; x.lineWidth = 2; x.beginPath(); base(x); x.stroke();
  // drejeskive
  x.beginPath(); x.arc(0, 2, 30, 0, 6.3); x.fillStyle = PAL.paper; x.fill(); x.stroke();
  for (let i = 0; i < 10; i++) { const a = -0.9 + i * 0.5; x.beginPath(); x.arc(Math.cos(a) * 21, 2 + Math.sin(a) * 21, 4.5, 0, 6.3); x.stroke(); }
  x.beginPath(); x.arc(0, 2, 9, 0, 6.3); x.fillStyle = INK; x.fill();
  // rør (løftes lidt på "SÆLGER")
  const lift = easeOut(lin(t, LS(22) - 0.05, LS(22) + 0.3)) * 18;
  x.save(); x.translate(0, -44 - lift); x.rotate(-0.08 * lift / 18);
  const hs = (c) => { c.moveTo(-86, 6); c.quadraticCurveTo(-90, -16, -70, -18); c.lineTo(70, -18); c.quadraticCurveTo(90, -16, 86, 6); c.quadraticCurveTo(70, 10, 58, 0); c.lineTo(-58, 0); c.quadraticCurveTo(-70, 10, -86, 6); c.closePath(); };
  x.beginPath(); hs(x); x.fillStyle = PAL.paper; x.fill();
  hatch(x, hs, { angle: 0, spacing: 2.2, step: 2, color: INK, bbox: [-92, -20, 92, 12], weight: () => 0.75 });
  x.strokeStyle = INK; x.lineWidth = 2; x.beginPath(); hs(x); x.stroke();
  x.restore();
  // snoet ledning
  x.strokeStyle = INK; x.lineWidth = 1.6; x.beginPath(); for (let i = 0; i <= 40; i++) { const px = 80 + i * 1.2, py = 20 + i * 2 + Math.sin(i * 1.3) * 5; i ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke();
  x.restore();
  // røg fra røret på "RØG"
  const sm = lin(t, at(22, "røg") - 0.1, at(22, "røg") + 0.4);
  if (sm > 0) smokeCurls(x, cx - 80, cy - 52, t, sm * (1 - lin(t, LS(23) + 0.6, LS(23) + 1.2)), 5);
  x.restore();
}

function trophy(x, cx, cy, k, dis, t) {
  // guldpokal der opløses til røg-partikler (dis 0..1)
  const cup = (c) => { c.moveTo(-40, -50); c.lineTo(40, -50); c.quadraticCurveTo(40, 0, 8, 10); c.lineTo(8, 30); c.lineTo(26, 40); c.lineTo(-26, 40); c.lineTo(-8, 30); c.lineTo(-8, 10); c.quadraticCurveTo(-40, 0, -40, -50); c.closePath(); };
  const off = mkCanvas(240, 200), o = off.getContext("2d");
  o.translate(120, 110);
  o.beginPath(); cup(o); o.fillStyle = "#000"; o.fill();
  o.lineWidth = 6; o.strokeStyle = "#000"; o.beginPath(); o.arc(-46, -30, 16, Math.PI * 0.5, Math.PI * 1.5, false); o.stroke(); o.beginPath(); o.arc(46, -30, 16, -Math.PI * 0.5, Math.PI * 0.5, false); o.stroke();
  o.setTransform(1, 0, 0, 1, 0, 0);
  foilFill(o, 240, 200, t * 0.3, { gold: true });
  // opløsning: slet med støj nedefra og op
  if (dis > 0) {
    o.globalCompositeOperation = "destination-out";
    const r = rng(12);
    for (let i = 0; i < 900 * dis; i++) { const px = r() * 240, py = 200 - r() * 200 * (dis * 1.3); o.beginPath(); o.arc(px, py, 3 + r() * 6, 0, 6.3); o.fill(); }
  }
  x.save(); x.globalAlpha = k;
  x.drawImage(off, cx - 120, cy - 110);
  x.restore();
  if (dis > 0) {
    // partikler der stiger op
    const r = rng(5);
    x.save();
    for (let i = 0; i < 140; i++) {
      const sx = cx + (r() - 0.5) * 90, sy = cy + (r() - 0.3) * 80;
      const ph = clamp(dis * 1.4 - r() * 0.5);
      if (ph <= 0) continue;
      const px = sx + Math.sin(t * 2 + i) * 30 * ph + ph * 20, py = sy - ph * 260;
      x.globalAlpha = (1 - ph) * 0.9;
      x.fillStyle = i % 3 ? "#c8a24e" : "#9aa59b";
      x.beginPath(); x.arc(px, py, 1.5 + ph * 5, 0, 6.3); x.fill();
    }
    x.restore();
    smokeCurls(x, cx, cy - 40, t, dis, 7);
  }
}

function smokeCurls(x, sx, sy, t, k, n) {
  x.save(); x.strokeStyle = INK; x.lineCap = "round";
  for (let i = 0; i < n; i++) {
    const ph = (t * 0.5 + i / n) % 1;
    x.globalAlpha = k * Math.sin(ph * Math.PI) * 0.9; x.lineWidth = 1.4;
    x.beginPath();
    for (let j = 0; j <= 40; j++) { const yy = sy - j * 5 - ph * 80; const xx = sx + Math.sin(j * 0.3 + t * 2.5 + i * 2) * (3 + j * 0.7) + (i - n / 2) * 6; j ? x.lineTo(xx, yy) : x.moveTo(xx, yy); }
    x.stroke();
  }
  x.restore();
}

// ---------- skærm-effekter: teleskop-udsyn og røg ----------
export function screenFX(ctx, t, Cx) {
  C = Cx;
  const { at, LS } = C;
  // teleskop-udsyn på "TELESKOPET"
  const tv = lin(t, at(21, "teleskopet") - 0.08, at(21, "teleskopet") + 0.2) * (1 - lin(t, LS(22) - 0.1, LS(22) + 0.2));
  if (tv > 0) {
    ctx.save();
    const R = mix(80, 470, easeOut(tv));
    ctx.fillStyle = `rgba(5,10,9,${tv})`;
    ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.arc(W / 2, H / 2 + 120, R, 0, Math.PI * 2, true); ctx.fill("evenodd");
    ctx.beginPath(); ctx.arc(W / 2, H / 2 + 120, R, 0, 6.3); ctx.clip();
    ctx.fillStyle = `rgba(10,20,30,${tv})`; ctx.fillRect(0, 0, W, H);
    const r = rng(31);
    for (let i = 0; i < 120; i++) { ctx.fillStyle = `rgba(255,250,230,${r() * tv})`; ctx.beginPath(); ctx.arc(r() * W, r() * H, r() * 2.2, 0, 6.3); ctx.fill(); }
    // nummer ét som stjerne
    const off = mkCanvas(500, 520), o = off.getContext("2d");
    o.font = "900 460px 'Playfair Display'"; o.textAlign = "center"; o.textBaseline = "middle"; o.fillStyle = "#000"; o.fillText("1", 250, 280);
    foilFill(o, 500, 520, t * 0.4, { gold: true });
    ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createRadialGradient(W / 2, H / 2 + 120, 20, W / 2, H / 2 + 120, 360); g.addColorStop(0, `rgba(255,220,140,${0.5 * tv})`); g.addColorStop(1, "rgba(255,200,100,0)"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
    ctx.globalAlpha = tv; const s = 1.05 + 0.2 * easeOut(tv);
    ctx.drawImage(off, W / 2 - 250 * s, H / 2 + 120 - 270 * s, 500 * s, 520 * s);
    // trådkors-fri reticle: fine cirkler
    ctx.strokeStyle = `rgba(243,220,149,${0.6 * tv})`; ctx.lineWidth = 1.5;
    for (const rr of [R * 0.97, R * 0.9]) { ctx.beginPath(); ctx.arc(W / 2, H / 2 + 120, rr, 0, 6.3); ctx.stroke(); }
    ctx.restore();
  }
  // røg fylder skærmen til sidst (overgang til UV-forsiden)
  const sk = lin(t, at(23, "ambitionen") + 0.2, 41.3);
  if (sk > 0) smokeScreen(ctx, t, smooth(sk));
}

function smokeScreen(ctx, t, k) {
  const r = rng(44);
  ctx.save();
  for (let i = 0; i < 46; i++) {
    const bx = r() * W, by = H * (0.2 + r() * 0.9) - t * 60 * (0.5 + r()), rad = 180 + r() * 320;
    const y = ((by % (H + 600)) + H + 600) % (H + 600) - 300;
    const g = ctx.createRadialGradient(bx, y, 10, bx, y, rad);
    const c = 150 + Math.round(r() * 60);
    g.addColorStop(0, `rgba(${c},${c + 8},${c},${0.75 * k})`); g.addColorStop(1, `rgba(${c},${c},${c},0)`);
    ctx.fillStyle = g; ctx.fillRect(bx - rad, y - rad, rad * 2, rad * 2);
  }
  ctx.fillStyle = `rgba(160,170,165,${0.85 * k * k})`; ctx.fillRect(0, 0, W, H);
  ctx.restore();
}

export function smokeOut(ctx, t) {
  const k = 1 - lin(t, 41.3, 42.0);
  if (k > 0) smokeScreen(ctx, t, k);
}
