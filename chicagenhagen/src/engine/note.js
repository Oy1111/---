// Forsiden af sedlen "CHICAGENHAGEN" (lodret seddel, 1000 x 2150 enheder), forhåndstegnet i RES px/enhed.
import { PAL, mkCanvas, hatch, rosette, guillocheBand, guillocheOval, paperTexture, spaced, textOnArc, rng, clamp } from "./lib.js";

export const NW = 1000, NH = 2150, RES = 3;
export const L = {
  benny: { cx: 385, cy: 690, rx: 250, ry: 315 },
  gilli: { cx: 615, cy: 1295, rx: 250, ry: 315 },
  strip: { x0: 884, x1: 926, y0: 330, y1: 1700 },
  frieze: { x0: 80, x1: 920, y0: 1640, y1: 1712 },
  micro: { x0: 90, x1: 910, y: 1728 },
  water: { cx: 215, cy: 1890, rx: 122, ry: 142 },
  vign: { x0: 375, x1: 715, y0: 1752, y1: 2042 },
  denom: { cx: 835, cy: 1900, R: 92 },
  seal: { cx: 770, cy: 520, R: 78 },
  serialA: { x: 770, y: 345 },
  serialB: { x: 790, y: 2034 },
  title: { y: 228 },
};

function roundRect(x, X, Y, w, h, r) {
  x.moveTo(X + r, Y); x.arcTo(X + w, Y, X + w, Y + h, r); x.arcTo(X + w, Y + h, X, Y + h, r); x.arcTo(X, Y + h, X, Y, r); x.arcTo(X, Y, X + w, Y, r); x.closePath();
}
export { roundRect };

export function drawRibbon(x, cx, cy, w, txt, o = {}) {
  const h = o.h || 46, fold = 34;
  x.save();
  // bagerste foldede ender
  for (const s of [-1, 1]) {
    x.beginPath();
    const ex = cx + s * (w / 2 - 6);
    x.moveTo(ex, cy - h / 2 + 12); x.lineTo(ex + s * (fold + 26), cy - h / 2 + 12); x.lineTo(ex + s * (fold + 8), cy + 6); x.lineTo(ex + s * (fold + 26), cy + h / 2 + 12); x.lineTo(ex, cy + h / 2 + 12); x.closePath();
    x.fillStyle = PAL.paper2; x.fill();
    hatch(x, (c) => { c.moveTo(ex, cy - h / 2 + 12); c.lineTo(ex + s * (fold + 26), cy - h / 2 + 12); c.lineTo(ex + s * (fold + 8), cy + 6); c.lineTo(ex + s * (fold + 26), cy + h / 2 + 12); c.lineTo(ex, cy + h / 2 + 12); c.closePath(); },
      { angle: 0, spacing: 3.2, weight: () => 0.5, color: PAL.ink, bbox: [ex - 80, cy - 40, ex + 80, cy + 50], step: 3 });
    x.strokeStyle = PAL.ink; x.lineWidth = 1.2; x.stroke();
  }
  // forside
  x.beginPath();
  x.moveTo(cx - w / 2, cy - h / 2); x.quadraticCurveTo(cx, cy - h / 2 - 10, cx + w / 2, cy - h / 2); x.lineTo(cx + w / 2, cy + h / 2); x.quadraticCurveTo(cx, cy + h / 2 - 10, cx - w / 2, cy + h / 2); x.closePath();
  x.fillStyle = PAL.paper; x.fill(); x.strokeStyle = PAL.ink; x.lineWidth = 1.6; x.stroke();
  hatch(x, (c) => { c.moveTo(cx - w / 2, cy + h / 2 - 9); c.lineTo(cx + w / 2, cy + h / 2 - 9); c.lineTo(cx + w / 2, cy + h / 2); c.lineTo(cx - w / 2, cy + h / 2); c.closePath(); },
    { angle: 0, spacing: 2.6, weight: () => 0.45, color: PAL.ink, bbox: [cx - w / 2, cy, cx + w / 2, cy + h], step: 3 });
  x.fillStyle = PAL.ink; x.font = `700 ${o.size || 30}px Cinzel`; x.textBaseline = "middle"; x.textAlign = "center";
  spaced(x, txt, cx, cy + 1, o.track ?? 5);
  x.restore();
}

function portrait(x, img, P, fx, fy, wUnits) {
  const { cx, cy, rx, ry } = P;
  x.save();
  x.beginPath(); x.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); x.clip();
  // lys baggrund med fine vandrette linjer, mørkere ud mod kanten
  x.fillStyle = PAL.paper; x.fillRect(cx - rx, cy - ry, rx * 2, ry * 2);
  hatch(x, null, {
    angle: 0, spacing: 4.2, step: 4, color: PAL.inkMid, bbox: [cx - rx, cy - ry, cx + rx, cy + ry],
    weight: (px, py) => { const d = Math.hypot((px - cx) / rx, (py - cy) / ry); return 0.10 + clamp((d - 0.6) / 0.4) ** 1.8 * 0.45; },
  });
  // portræt
  const s = wUnits / img.width, hh = img.height * s;
  x.drawImage(img, cx - fx * wUnits, cy - 60 - fy * hh, wUnits, hh);
  x.restore();
  guillocheOval(x, cx, cy, rx + 16, ry + 16, { band: 26, waves: 96, lines: 7, color: PAL.ink2, lw: 0.9 });
  x.save(); x.strokeStyle = PAL.ink; x.lineWidth = 2.4; x.beginPath(); x.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); x.stroke(); x.restore();
}

export function buildFront(imgs) {
  const c = mkCanvas(NW * RES, NH * RES), x = c.getContext("2d");
  x.scale(RES, RES);
  // papir
  const paper = paperTexture(NW * 2, NH * 2, 11);
  x.save(); x.beginPath(); roundRect(x, 0, 0, NW, NH, 22); x.clip();
  x.drawImage(paper, 0, 0, NW, NH);
  // under-tryk: fine bølgelinjer over hele sedlen
  x.save(); x.globalAlpha = 0.55;
  x.strokeStyle = PAL.inkLight; x.lineWidth = 0.55;
  for (let y = 40; y < NH; y += 6.5) {
    x.beginPath();
    for (let xx = 0; xx <= NW; xx += 5) {
      const yy = y + 4 * Math.sin(xx * 0.021 + y * 0.013) + 3 * Math.sin(xx * 0.007 - y * 0.004);
      xx ? x.lineTo(xx, yy) : x.moveTo(xx, yy);
    }
    x.stroke();
  }
  x.restore();
  // store lyse rosetter bag portrætterne
  rosette(x, 500, 1000, { R: 420, r: 157, d: 250, copies: 26, color: PAL.inkLight, lw: 0.6, alpha: 0.75, steps: 1400 });
  rosette(x, 500, 1000, { R: 300, r: 113, d: 160, copies: 20, color: PAL.inkMid, lw: 0.5, alpha: 0.5, steps: 1200 });
  // ramme
  const B = 30, BW = 40;
  x.save();
  x.strokeStyle = PAL.ink; x.lineWidth = 2.2;
  x.beginPath(); roundRect(x, B, B, NW - 2 * B, NH - 2 * B, 14); x.stroke();
  x.beginPath(); roundRect(x, B + BW, B + BW, NW - 2 * (B + BW), NH - 2 * (B + BW), 8); x.stroke();
  x.lineWidth = 0.8;
  x.beginPath(); roundRect(x, B + 5, B + 5, NW - 2 * (B + 5), NH - 2 * (B + 5), 12); x.stroke();
  x.restore();
  const m = B + BW / 2;
  guillocheBand(x, m + 40, m, NW - m - 40, m, { amp: 13, waves: 46, lines: 6, lw: 0.7 });
  guillocheBand(x, m + 40, NH - m, NW - m - 40, NH - m, { amp: 13, waves: 46, lines: 6, lw: 0.7 });
  guillocheBand(x, m, m + 40, m, NH - m - 40, { amp: 13, waves: 100, lines: 6, lw: 0.7 });
  guillocheBand(x, NW - m, m + 40, NW - m, NH - m - 40, { amp: 13, waves: 100, lines: 6, lw: 0.7 });
  // hjørne-rosetter med "1"
  for (const [cx, cy] of [[m, m], [NW - m, m], [m, NH - m], [NW - m, NH - m]]) {
    x.save(); x.beginPath(); x.arc(cx, cy, 44, 0, Math.PI * 2); x.fillStyle = PAL.paper; x.fill(); x.restore();
    rosette(x, cx, cy, { R: 40, r: 15, d: 24, copies: 10, color: PAL.ink2, lw: 0.6, steps: 400 });
    x.save(); x.beginPath(); x.arc(cx, cy, 22, 0, Math.PI * 2); x.fillStyle = PAL.paper; x.fill(); x.strokeStyle = PAL.ink; x.lineWidth = 1.4; x.stroke();
    x.fillStyle = PAL.ink; x.font = "900 34px 'Playfair Display'"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("1", cx, cy + 2); x.restore();
  }
  // overskrift
  x.save();
  x.fillStyle = PAL.ink; x.textAlign = "center"; x.textBaseline = "alphabetic";
  x.font = "700 27px Cinzel"; spaced(x, "B·O·C  RESERVE  ·  SERIE C'EST LA VIE", NW / 2, 140, 4);
  x.font = "900 80px Cinzel";
  // skygge-gravering under titlen (indgraveret look)
  x.save(); x.globalAlpha = 0.35; x.fillStyle = PAL.ink2; spaced(x, "CHICAGENHAGEN", NW / 2 + 3, L.title.y + 4, 3); x.restore();
  spaced(x, "CHICAGENHAGEN", NW / 2, L.title.y, 3);
  x.font = "italic 700 30px 'Playfair Display'"; x.fillStyle = PAL.ink2;
  x.fillText("én seddel · to byer · nummer ét", NW / 2, 282);
  x.restore();
  // dekorlinje
  x.save(); x.strokeStyle = PAL.ink; x.lineWidth = 1.2; x.beginPath(); x.moveTo(150, 160); x.lineTo(850, 160); x.stroke(); x.beginPath(); x.moveTo(170, 300); x.lineTo(830, 300); x.stroke(); x.restore();
  // portrætter
  portrait(x, imgs.benny, L.benny, 0.47, 0.30, 640);
  portrait(x, imgs.gilli, L.gilli, 0.42, 0.29, 650);
  drawRibbon(x, 245, 1078, 270, "BENNY JAMZ", { size: 28 });
  drawRibbon(x, 760, 935, 230, "GILLI", { size: 32, track: 10 });
  // segl
  seal(x, L.seal.cx, L.seal.cy, L.seal.R);
  // frise-felt (tegnes dynamisk), ramme
  const F = L.frieze;
  x.save(); x.fillStyle = PAL.paper; x.fillRect(F.x0, F.y0, F.x1 - F.x0, F.y1 - F.y0); x.strokeStyle = PAL.ink; x.lineWidth = 1.6; x.strokeRect(F.x0, F.y0, F.x1 - F.x0, F.y1 - F.y0); x.restore();
  // mikrotekst-linje
  x.save(); x.fillStyle = PAL.ink; x.font = "700 6.2px 'Space Mono'"; x.textBaseline = "middle";
  let mx = L.micro.x0; const mt = "SMÅ RAPPERE RÅBER GANG-GANG · ";
  while (mx < L.micro.x1) { x.fillText(mt, mx, L.micro.y); mx += x.measureText(mt).width; }
  x.restore();
  // vandmærke-vindue: ingen tryk (lysere papir) + tynd ramme
  const Wm = L.water;
  x.save(); x.beginPath(); x.ellipse(Wm.cx, Wm.cy, Wm.rx, Wm.ry, 0, 0, Math.PI * 2); x.clip(); x.drawImage(paper, Wm.cx - Wm.rx, Wm.cy - Wm.ry, Wm.rx * 2, Wm.ry * 2, Wm.cx - Wm.rx, Wm.cy - Wm.ry, Wm.rx * 2, Wm.ry * 2);
  x.fillStyle = "rgba(255,252,238,0.55)"; x.fillRect(Wm.cx - Wm.rx, Wm.cy - Wm.ry, Wm.rx * 2, Wm.ry * 2); x.restore();
  x.save(); x.setLineDash([3, 4]); x.strokeStyle = PAL.ink2; x.lineWidth = 1; x.beginPath(); x.ellipse(Wm.cx, Wm.cy, Wm.rx + 8, Wm.ry + 8, 0, 0, Math.PI * 2); x.stroke(); x.restore();
  // vignet-ramme (stilleben tegnes dynamisk)
  const V = L.vign;
  x.save(); x.beginPath(); archPath(x, V); x.fillStyle = PAL.paper; x.fill(); x.strokeStyle = PAL.ink; x.lineWidth = 2; x.stroke(); x.restore();
  // pålydende-rosette
  const D = L.denom;
  rosette(x, D.cx, D.cy, { R: D.R, r: 34, d: 52, copies: 16, color: PAL.ink2, lw: 0.7, steps: 700 });
  x.save(); x.beginPath(); x.arc(D.cx, D.cy, 50, 0, Math.PI * 2); x.fillStyle = PAL.paper; x.fill(); x.strokeStyle = PAL.ink; x.lineWidth = 2; x.stroke(); x.restore();
  // tekst nederst
  x.save(); x.fillStyle = PAL.ink; x.textAlign = "center"; x.font = "700 22px Cinzel"; spaced(x, "NUMMER ÉT", V.x0 + (V.x1 - V.x0) / 2, NH - 72, 6); x.restore();
  x.restore(); // clip
  // kant
  x.save(); x.strokeStyle = "rgba(60,70,50,0.6)"; x.lineWidth = 1.5; x.beginPath(); roundRect(x, 0.5, 0.5, NW - 1, NH - 1, 22); x.stroke(); x.restore();
  return c;
}

export function archPath(x, V) {
  const w = V.x1 - V.x0, r = w / 2;
  x.moveTo(V.x0, V.y1); x.lineTo(V.x0, V.y0 + r * 0.55); x.ellipse(V.x0 + r, V.y0 + r * 0.55, r, r * 0.55, 0, Math.PI, 0); x.lineTo(V.x1, V.y1); x.closePath();
}

export function seal(x, cx, cy, R, color = PAL.ink2) {
  x.save();
  x.beginPath();
  for (let i = 0; i <= 72; i++) { const a = (i / 72) * Math.PI * 2; const r = i % 2 ? R : R * 0.9; i ? x.lineTo(cx + r * Math.cos(a), cy + r * Math.sin(a)) : x.moveTo(cx + r * Math.cos(a), cy + r * Math.sin(a)); }
  x.closePath(); x.fillStyle = color; x.globalAlpha = 0.9; x.fill(); x.globalAlpha = 1;
  x.beginPath(); x.arc(cx, cy, R * 0.78, 0, Math.PI * 2); x.fillStyle = PAL.paper; x.fill();
  x.strokeStyle = color; x.lineWidth = 1.5; x.stroke();
  x.beginPath(); x.arc(cx, cy, R * 0.5, 0, Math.PI * 2); x.stroke();
  x.fillStyle = color; x.font = "700 13px Cinzel";
  textOnArc(x, "· CHICAGENHAGEN · KØBENHAVN · CHICAGO ", cx, cy, R * 0.6, -Math.PI / 2, 1.5);
  x.font = "900 26px Cinzel"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("B·O·C", cx, cy + 2);
  x.restore();
}
