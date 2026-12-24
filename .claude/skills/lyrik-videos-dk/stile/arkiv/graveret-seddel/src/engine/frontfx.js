// Dynamiske lag på forsiden (tegnes i note-koordinater hvert billede).
import { PAL, clamp, lin, mix, ease, easeOut, easeOutBack, rng, mkCanvas, foilFill, hatch, rosette, spaced } from "./lib.js";
import { L, archPath } from "./note.js";

// ---------- hologram-stribe ----------
export function holoStrip(x, ph, o = {}) {
  const S = L.strip;
  const w = S.x1 - S.x0, h = S.y1 - S.y0;
  x.save();
  const g = x.createLinearGradient(S.x0, S.y0, S.x1 + 200, S.y1);
  const cols = ["#ff7ad9", "#ffe66b", "#7cffb2", "#6fd8ff", "#b48bff"];
  for (let i = 0; i <= 14; i++) {
    let p = (i / 14 + ph) % 1; if (p < 0) p += 1;
    g.addColorStop(p, cols[i % cols.length]);
  }
  x.fillStyle = g; x.fillRect(S.x0, S.y0, w, h);
  // metal-mørke + emblemer
  x.globalAlpha = 0.35; x.fillStyle = "#3a3f5a";
  x.font = "900 34px 'Playfair Display'"; x.textAlign = "center"; x.textBaseline = "middle";
  for (let y = S.y0 + 40, i = 0; y < S.y1 - 20; y += 92, i++) {
    x.save(); x.translate((S.x0 + S.x1) / 2, y); x.rotate(-Math.PI / 2);
    x.fillText(i % 2 ? "B·O·C" : "1", 0, 0); x.restore();
  }
  // diffraktionslinjer
  x.globalAlpha = 0.28; x.strokeStyle = "#fff"; x.lineWidth = 1;
  for (let y = S.y0; y < S.y1; y += 5) { x.beginPath(); x.moveTo(S.x0, y); x.lineTo(S.x1, y + 4); x.stroke(); }
  // glans
  const gy = S.y0 + ((ph * 2.3) % 1) * (h + 400) - 200;
  const s = x.createLinearGradient(0, gy - 140, 0, gy + 140);
  s.addColorStop(0, "rgba(255,255,255,0)"); s.addColorStop(0.5, "rgba(255,255,255,0.85)"); s.addColorStop(1, "rgba(255,255,255,0)");
  x.globalAlpha = 1; x.fillStyle = s; x.fillRect(S.x0, S.y0, w, h);
  x.strokeStyle = "rgba(40,50,60,0.6)"; x.lineWidth = 1.2; x.strokeRect(S.x0, S.y0, w, h);
  x.restore();
}

// ---------- serienummer (rullende cifre) ----------
// roll: 0..1 – rul fra startværdi til 000001
export function serial(x, P, roll, o = {}) {
  const start = o.start ?? 482913;
  const val = Math.round(mix(start, 1, ease(roll)));
  const txt = "CH " + String(val).padStart(6, "0") + " KH";
  x.save();
  x.font = `700 ${o.size || 30}px 'Space Mono'`; x.textAlign = "center"; x.textBaseline = "middle";
  x.fillStyle = PAL.red; x.globalAlpha = 0.95;
  if (o.uv) { x.shadowColor = "#ff5ad1"; x.shadowBlur = 18; x.fillStyle = "#ff8be0"; }
  x.fillText(txt, P.x, P.y);
  x.restore();
}

// ---------- frise: L-tog på bukke over københavnske gavlhuse; små figurer løber efter ----------
let friezeBG = null;
function buildFrieze() {
  const F = L.frieze, R = 4;
  const w = F.x1 - F.x0, h = F.y1 - F.y0;
  const c = mkCanvas(w * R, h * R), x = c.getContext("2d");
  x.scale(R, R);
  x.fillStyle = PAL.paper; x.fillRect(0, 0, w, h);
  // himmel-skravering
  hatch(x, null, { angle: 0, spacing: 2.6, step: 3, color: PAL.inkMid, bbox: [0, 0, w, h], weight: (px, py) => 0.12 + (1 - py / h) * 0.25 });
  // gavlhuse (Nyhavn-agtige) i bunden
  const r = rng(5);
  let gx = 0;
  while (gx < w) {
    const bw = 22 + r() * 18, bh = 26 + r() * 20, top = h - bh;
    const path = (c2) => { c2.moveTo(gx, h); c2.lineTo(gx, top + 8); if (r() < 0.6) { c2.lineTo(gx + bw * 0.25, top + 8); c2.lineTo(gx + bw * 0.25, top); c2.lineTo(gx + bw * 0.75, top); c2.lineTo(gx + bw * 0.75, top + 8); } else { c2.lineTo(gx + bw / 2, top - 6); } c2.lineTo(gx + bw, top + 8); c2.lineTo(gx + bw, h); c2.closePath(); };
    x.save(); x.beginPath(); path(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
    hatch(x, path, { angle: 0, spacing: 2.4, step: 2, color: PAL.ink, bbox: [gx, top - 8, gx + bw, h], weight: () => 0.25 + r() * 0.3 });
    x.save(); x.beginPath(); path(x); x.strokeStyle = PAL.ink; x.lineWidth = 0.9; x.stroke(); x.restore();
    // vinduer
    x.fillStyle = PAL.ink;
    for (let wy = top + 12; wy < h - 6; wy += 8) for (let wx = gx + 4; wx < gx + bw - 5; wx += 7) x.fillRect(wx, wy, 3, 4);
    gx += bw + 1;
  }
  // højbane-bukke
  const ty = h * 0.42;
  x.strokeStyle = PAL.ink; x.lineWidth = 1.2;
  for (let bx = 4; bx < w; bx += 30) {
    x.beginPath(); x.moveTo(bx, ty); x.lineTo(bx - 6, h); x.moveTo(bx, ty); x.lineTo(bx + 6, h); x.stroke();
    x.lineWidth = 0.6; x.beginPath(); x.moveTo(bx - 4, ty + 14); x.lineTo(bx + 26, ty + 2); x.moveTo(bx + 4, ty + 2); x.lineTo(bx + 26, ty + 14); x.stroke(); x.lineWidth = 1.2;
  }
  x.fillStyle = PAL.ink; x.fillRect(0, ty - 3, w, 4); x.fillRect(0, ty + 2, w, 1.2);
  return c;
}

export function frieze(x, t, o = {}) {
  const F = L.frieze, w = F.x1 - F.x0, h = F.y1 - F.y0;
  if (!friezeBG) friezeBG = buildFrieze();
  x.save();
  x.beginPath(); x.rect(F.x0, F.y0, w, h); x.clip();
  const G = o.glow; // UV-pass: kun tog + løbere i selvlysende blæk
  if (G) { x.globalCompositeOperation = "lighter"; x.shadowColor = G; x.shadowBlur = 10; }
  else x.drawImage(friezeBG, F.x0, F.y0, w, h);
  const ty = F.y0 + h * 0.42;
  // tog
  const tx = F.x0 + (o.train ?? 0.5) * (w + 260) - 130;
  for (let k = 0; k < 3; k++) {
    const cx = tx - k * 58;
    if (G) { x.strokeStyle = G; x.lineWidth = 1.6; x.strokeRect(cx - 26, ty - 26, 54, 22); x.fillStyle = G; for (let wx = cx - 22; wx < cx + 22; wx += 9) x.fillRect(wx, ty - 22, 6, 7); continue; }
    x.save();
    x.beginPath(); x.rect(cx - 26, ty - 26, 54, 22);
    x.fillStyle = PAL.paper; x.fill();
    hatch(x, (c) => c.rect(cx - 26, ty - 26, 54, 22), { angle: 0, spacing: 2.2, step: 2, color: PAL.ink, bbox: [cx - 26, ty - 26, cx + 28, ty - 4], weight: () => 0.55 });
    x.strokeStyle = PAL.ink; x.lineWidth = 1; x.strokeRect(cx - 26, ty - 26, 54, 22);
    x.fillStyle = PAL.paper; for (let wx = cx - 22; wx < cx + 22; wx += 9) x.fillRect(wx, ty - 22, 6, 7);
    x.restore();
  }
  // løbere
  const n = o.runners ?? 0;
  for (let i = 0; i < n; i++) {
    const px = tx - 200 - i * 30 - (o.lag ?? 0) * (40 + i * 34);
    const ph = t * 14 + i * 1.7;
    x.save(); if (!G) { x.shadowColor = PAL.paper; x.shadowBlur = 3; }
    runner(x, px, ty - 3, 24, ph, G || PAL.ink);
    x.restore();
  }
  x.restore();
}

export function runner(x, px, py, s, ph, col = PAL.ink) {
  // lille gravets-silhuet der løber (hætte)
  x.save(); x.translate(px, py); x.scale(s / 20, s / 20);
  x.strokeStyle = col; x.fillStyle = col; x.lineCap = "round"; x.lineWidth = 3.2;
  const a = Math.sin(ph), b = Math.cos(ph);
  x.beginPath(); x.arc(2, -30, 4.2, 0, Math.PI * 2); x.fill();
  x.beginPath(); x.moveTo(1, -25); x.lineTo(-1, -12); x.stroke();
  x.beginPath(); x.moveTo(-1, -12); x.lineTo(-1 + a * 6, -5); x.lineTo(-1 + a * 8, 0); x.moveTo(-1, -12); x.lineTo(-1 - a * 6, -5); x.lineTo(-1 - a * 4, 0); x.stroke();
  x.beginPath(); x.moveTo(0, -22); x.lineTo(5 + b * 4, -16); x.moveTo(0, -22); x.lineTo(-5 - b * 4, -17); x.stroke();
  x.restore();
}

// ---------- stilleben-vignet: flaske hælder guld i glas ----------
export function vignette(x, t, o = {}) {
  const V = L.vign;
  const cx = (V.x0 + V.x1) / 2, by = V.y1 - 22;
  x.save();
  x.beginPath(); archPath(x, V); x.clip();
  x.fillStyle = PAL.paper; x.fillRect(V.x0, V.y0, V.x1 - V.x0, V.y1 - V.y0);
  hatch(x, null, { angle: 0, spacing: 3, step: 3, color: PAL.inkMid, bbox: [V.x0, V.y0, V.x1, V.y1], weight: (px, py) => 0.15 + 0.45 * Math.pow(Math.abs(px - cx) / ((V.x1 - V.x0) / 2), 2) });
  // stråler bag
  x.save(); x.globalAlpha = 0.35 + 0.4 * (o.glow ?? 0); x.strokeStyle = PAL.ink2; x.lineWidth = 0.8;
  for (let i = 0; i < 40; i++) { const a = Math.PI + (i / 39) * Math.PI; x.beginPath(); x.moveTo(cx, by - 40); x.lineTo(cx + Math.cos(a) * 400, by - 40 + Math.sin(a) * 400); x.stroke(); }
  x.restore();
  // bord
  x.fillStyle = PAL.ink; x.fillRect(V.x0, by, V.x1 - V.x0, 3);
  hatch(x, (c) => c.rect(V.x0, by + 3, V.x1 - V.x0, 30), { angle: 0, spacing: 2.6, step: 3, color: PAL.ink, bbox: [V.x0, by, V.x1, by + 40], weight: () => 0.6 });
  // glas (vores) til højre
  const gx = cx + 62, gy = by;
  const fill = clamp(o.fill ?? 0);
  glass(x, gx, gy, fill, t);
  // flaske: tipper fra lodret (op) til hældning
  const tilt = o.tilt ?? 0; // 0 = står, 1 = hælder
  const bx = mix(cx - 70, cx - 52, tilt), byy = mix(by, by - 146, ease(tilt));
  x.save(); x.translate(bx, byy); x.rotate(mix(0, 2.05, ease(tilt)));
  bottle(x);
  x.restore();
  // stråle af guld fra flaskehals ned i glasset
  if (o.pour > 0) {
    const neckX = bx + Math.sin(mix(0, 2.05, ease(tilt))) * 118, neckY = byy - Math.cos(mix(0, 2.05, ease(tilt))) * 118;
    x.save();
    x.strokeStyle = PAL.gold; x.lineWidth = 6 * o.pour; x.lineCap = "round";
    x.shadowColor = PAL.goldHi; x.shadowBlur = 10;
    x.beginPath(); x.moveTo(neckX, neckY); x.quadraticCurveTo(neckX + 14, (neckY + gy - 50) / 2, gx - 2, gy - 50 + 70 * (1 - fill) * 0.6); x.stroke();
    x.restore();
  }
  x.restore();
  x.save(); x.beginPath(); archPath(x, V); x.strokeStyle = PAL.ink; x.lineWidth = 2.4; x.stroke(); x.restore();
}

function bottle(x) {
  // champagneflaske (bund i 0,0, hals opad -y), graveret
  const p = (c) => { c.moveTo(-22, 0); c.lineTo(-22, -70); c.quadraticCurveTo(-22, -92, -8, -100); c.lineTo(-7, -124); c.lineTo(7, -124); c.lineTo(8, -100); c.quadraticCurveTo(22, -92, 22, -70); c.lineTo(22, 0); c.closePath(); };
  x.save(); x.beginPath(); p(x); x.fillStyle = PAL.paper; x.fill(); x.restore();
  hatch(x, p, { angle: 90, spacing: 2.6, step: 2, color: PAL.ink, bbox: [-24, -126, 24, 2], weight: (px) => 0.35 + 0.6 * Math.abs(px + 6) / 22 });
  x.save(); x.beginPath(); p(x); x.strokeStyle = PAL.ink; x.lineWidth = 1.4; x.stroke();
  // etiket + folie
  x.fillStyle = PAL.paper; x.fillRect(-18, -58, 36, 30); x.strokeRect(-18, -58, 36, 30);
  x.fillStyle = PAL.gold; x.fillRect(-8, -124, 16, 26);
  x.fillStyle = PAL.ink; x.font = "700 9px Cinzel"; x.textAlign = "center"; x.fillText("B·O·C", 0, -40);
  x.restore();
}

function glass(x, gx, gy, fill, t) {
  // champagneskål på fod
  const bowl = (c) => { c.moveTo(gx - 30, gy - 78); c.quadraticCurveTo(gx - 30, gy - 40, gx, gy - 38); c.quadraticCurveTo(gx + 30, gy - 40, gx + 30, gy - 78); c.closePath(); };
  if (fill > 0) {
    x.save(); x.beginPath(); bowl(x); x.clip();
    const top = gy - 40 - 38 * fill;
    const g = x.createLinearGradient(0, top, 0, gy - 38);
    g.addColorStop(0, PAL.goldHi); g.addColorStop(1, PAL.gold);
    x.fillStyle = g; x.fillRect(gx - 32, top, 64, 60);
    // bobler
    const r = rng(9);
    x.fillStyle = "rgba(255,250,220,0.9)";
    for (let i = 0; i < 10; i++) { const bxx = gx - 20 + r() * 40, ph = (t * 0.8 + r()) % 1; const byy = mix(gy - 40, top, ph); if (byy > top) { x.beginPath(); x.arc(bxx, byy, 1.4, 0, 6.3); x.fill(); } }
    x.restore();
  }
  x.save(); x.strokeStyle = PAL.ink; x.lineWidth = 1.4;
  x.beginPath(); bowl(x); x.stroke();
  x.beginPath(); x.moveTo(gx, gy - 38); x.lineTo(gx, gy - 6); x.moveTo(gx - 16, gy); x.quadraticCurveTo(gx, gy - 8, gx + 16, gy); x.stroke();
  x.restore();
}

// ---------- pålydende "1" i folie ----------
export function denomOne(x, t, k, spin) {
  const D = L.denom;
  x.save();
  if (spin) { x.save(); x.translate(D.cx, D.cy); x.rotate(spin); x.translate(-D.cx, -D.cy); rosette(x, D.cx, D.cy, { R: D.R, r: 34, d: 52, copies: 16, color: PAL.gold, lw: 1.1, steps: 700, alpha: clamp(k * 1.4) }); x.restore(); }
  x.beginPath(); x.arc(D.cx, D.cy, 50, 0, Math.PI * 2); x.fillStyle = PAL.paper; x.fill(); x.strokeStyle = PAL.ink; x.lineWidth = 2; x.stroke();
  const size = 82;
  const c = mkCanvas(120, 130), cx = c.getContext("2d");
  cx.font = `900 ${size}px 'Playfair Display'`; cx.textAlign = "center"; cx.textBaseline = "middle"; cx.fillStyle = "#000"; cx.fillText("1", 60, 70);
  foilFill(cx, 120, 130, t * 0.4, { gold: k < 0.5 });
  x.globalAlpha = 1;
  const s = 1 + 0.35 * (1 - easeOutBack(clamp(k * 1.5), 2.4)) * (k > 0 ? 1 : 0);
  x.translate(D.cx, D.cy); x.scale(s, s);
  x.fillStyle = PAL.ink; x.font = `900 ${size}px 'Playfair Display'`; x.textAlign = "center"; x.textBaseline = "middle";
  if (k <= 0) { x.fillText("1", 0, 6); }
  else { x.fillText("1", 2, 9); x.drawImage(c, -60, -64); }
  x.restore();
}

// ---------- rødt stempel ----------
export function stamp(x, cx, cy, txt, k, o = {}) {
  if (k <= 0) return;
  const s = mix(2.6, 1, easeOut(clamp(k / 0.35)));
  const a = clamp(k / 0.2);
  x.save(); x.translate(cx, cy); x.rotate(o.rot ?? -0.18); x.scale(s, s); x.globalAlpha = a * 0.9;
  x.strokeStyle = PAL.red; x.fillStyle = PAL.red; x.lineWidth = 6;
  x.font = `900 ${o.size || 64}px Cinzel`; x.textAlign = "center"; x.textBaseline = "middle";
  const w = x.measureText(txt).width + 50, h = (o.size || 64) * 1.5;
  x.strokeRect(-w / 2, -h / 2, w, h); x.lineWidth = 2; x.strokeRect(-w / 2 + 8, -h / 2 + 8, w - 16, h - 16);
  x.fillText(txt, 0, 4);
  // blæk-ujævnhed: slet små pletter
  x.globalCompositeOperation = "destination-out";
  const r = rng(o.seed || 4);
  for (let i = 0; i < 120; i++) { x.beginPath(); x.arc((r() - 0.5) * w, (r() - 0.5) * h, r() * 3.2, 0, 6.3); x.fill(); }
  x.restore();
}
