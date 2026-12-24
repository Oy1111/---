// Flere forside-effekter: lup, vandmærke-stol i modlys, falsk seddel, UV-lag, outro.
import { W, H, PAL, clamp, lin, mix, ease, easeOut, easeIn, easeOutBack, rng, noise1, mkCanvas, hatch, rosette, spaced, foilFill } from "./lib.js";
import { NW, NH, RES, L, roundRect } from "./note.js";
import { stamp, runner } from "./frontfx.js";

// ---------- lup over mikroteksten ----------
export function loupe(x, t, t0, t1, tGang) {
  const k = lin(t, t0 - 0.1, t0 + 0.35) * (1 - lin(t, t1 - 0.15, t1 + 0.15));
  if (k <= 0) return;
  const M = L.micro;
  const lx = mix(390, 590, lin(t, t0, t1)) + (1 - easeOut(k)) * -220, ly = M.y - 2;
  const R = 62, mag = 3.2;
  x.save();
  // skygge af luppen på papiret
  x.save(); x.globalAlpha = 0.25 * k; x.fillStyle = "#000"; x.beginPath(); x.ellipse(lx + 14, ly + 22, R, R * 0.9, 0, 0, 6.3); x.fill(); x.restore();
  // glas: forstørret mikrotekst
  x.save();
  x.beginPath(); x.arc(lx, ly, R, 0, Math.PI * 2); x.clip();
  x.fillStyle = "#f3eed8"; x.fillRect(lx - R, ly - R, R * 2, R * 2);
  // fine bølgelinjer (forstørret undertryk)
  x.strokeStyle = PAL.inkLight; x.lineWidth = 1.2;
  for (let yy = ly - R; yy < ly + R; yy += 6.5 * mag / 1.6) { x.beginPath(); for (let xx = lx - R; xx <= lx + R; xx += 4) { const y2 = yy + 6 * Math.sin(xx * 0.05); xx === lx - R ? x.moveTo(xx, y2) : x.lineTo(xx, y2); } x.stroke(); }
  x.fillStyle = PAL.ink; x.font = `700 ${6.2 * mag}px 'Space Mono'`; x.textBaseline = "middle";
  const mt = "SMÅ RAPPERE RÅBER GANG-GANG · ";
  const mw = x.measureText(mt).width;
  // samme tekst som på sedlen, forstørret omkring luppens centrum
  const unit = mw / mag; // bredde i note-enheder af én gentagelse
  const rel = (lx - M.x0) % unit;
  let sx = lx - rel * mag;
  while (sx > lx - R - mw) sx -= mw;
  const g = lin(t, tGang - 0.05, tGang + 0.15);
  for (let xx = sx; xx < lx + R; xx += mw) {
    x.fillText(mt, xx, ly + 6);
  }
  // "GANG-GANG" blinker rødt i glasset på ordet
  if (g > 0) {
    x.save(); x.globalAlpha = g * (0.75 + 0.25 * Math.sin(t * 40));
    x.fillStyle = PAL.red; x.font = `700 ${6.2 * mag * 1.0}px 'Space Mono'`;
    for (let xx = sx; xx < lx + R; xx += mw) {
      const pre = x.measureText("SMÅ RAPPERE RÅBER ").width;
      x.fillText("GANG-GANG", xx + pre, ly + 6);
    }
    x.restore();
  }
  // glas-refleks
  const gr = x.createLinearGradient(lx - R, ly - R, lx + R, ly + R);
  gr.addColorStop(0, "rgba(255,255,255,0.45)"); gr.addColorStop(0.4, "rgba(255,255,255,0)"); gr.addColorStop(0.8, "rgba(120,150,140,0.12)");
  x.fillStyle = gr; x.fillRect(lx - R, ly - R, R * 2, R * 2);
  x.restore();
  // messingring (graveret)
  x.save(); x.globalAlpha = k;
  x.lineWidth = 9; x.strokeStyle = PAL.gold; x.beginPath(); x.arc(lx, ly, R + 4, 0, 6.3); x.stroke();
  x.lineWidth = 1.2; x.strokeStyle = PAL.goldLo; x.beginPath(); x.arc(lx, ly, R, 0, 6.3); x.stroke(); x.beginPath(); x.arc(lx, ly, R + 8.5, 0, 6.3); x.stroke();
  for (let a = 0; a < 6.28; a += 0.12) { x.beginPath(); x.moveTo(lx + Math.cos(a) * (R + 1), ly + Math.sin(a) * (R + 1)); x.lineTo(lx + Math.cos(a) * (R + 7), ly + Math.sin(a) * (R + 7)); x.stroke(); }
  // skaft
  x.save(); x.translate(lx, ly); x.rotate(0.85);
  x.fillStyle = PAL.ink; x.beginPath(); roundRect(x, R + 6, -9, 120, 18, 8); x.fill();
  hatch(x, (c) => roundRect(c, R + 6, -9, 120, 18, 8), { angle: 0, spacing: 2.4, step: 3, color: PAL.paper, bbox: [R + 6, -9, R + 126, 9], weight: (px, py) => 0.15 + 0.3 * (py < -2 ? 1 : 0) });
  x.fillStyle = PAL.gold; x.fillRect(R + 4, -11, 12, 22);
  x.restore();
  x.restore();
  x.restore();
}

// ---------- modlys + vandmærke-stol ----------
export function backlight(x, k, t) {
  // gør papiret mørkere (som når sedlen holdes op mod en lampe) undtagen vandmærket
  const Wm = L.water;
  x.save();
  x.globalAlpha = 0.6 * k;
  x.fillStyle = "#1e1608";
  x.beginPath(); x.rect(-50, -50, NW + 100, NH + 100); x.ellipse(Wm.cx, Wm.cy, Wm.rx + 30, Wm.ry + 30, 0, 0, Math.PI * 2, true); x.fill("evenodd");
  x.restore();
  x.save();
  x.globalCompositeOperation = "lighter";
  const g = x.createRadialGradient(Wm.cx, Wm.cy, 10, Wm.cx, Wm.cy, Wm.ry * 2.2);
  g.addColorStop(0, `rgba(255,214,140,${0.55 * k})`); g.addColorStop(0.5, `rgba(255,170,80,${0.22 * k})`); g.addColorStop(1, "rgba(255,150,60,0)");
  x.fillStyle = g; x.fillRect(Wm.cx - Wm.ry * 2.3, Wm.cy - Wm.ry * 2.3, Wm.ry * 4.6, Wm.ry * 4.6);
  x.restore();
}

export function watermarkChair(x, t, k, glow) {
  if (k <= 0) return;
  const Wm = L.water;
  const flick = 0.9 + 0.1 * noise1(t * 9);
  x.save();
  x.beginPath(); x.ellipse(Wm.cx, Wm.cy, Wm.rx, Wm.ry, 0, 0, Math.PI * 2); x.clip();
  x.globalAlpha = k * flick;
  // vandmærke = bløde toner: tegn stolen sløret i varm brun (UV: selvlysende blæk)
  x.filter = glow ? "blur(1.2px)" : "blur(2.4px)";
  const c = Wm.cx, b = Wm.cy + 95;
  if (glow) { x.globalCompositeOperation = "lighter"; x.shadowColor = glow; x.shadowBlur = 16; }
  x.fillStyle = glow || "rgba(70,45,22,0.42)";
  x.strokeStyle = glow || "rgba(70,45,22,0.5)"; x.lineWidth = 7; x.lineCap = "round";
  // ryglæn
  x.beginPath(); x.moveTo(c - 34, b - 70); x.lineTo(c - 38, b - 175); x.moveTo(c + 34, b - 70); x.lineTo(c + 38, b - 175); x.stroke();
  x.lineWidth = 5; for (let i = 0; i < 4; i++) { x.beginPath(); x.moveTo(c - 37, b - 160 + i * 22); x.lineTo(c + 37, b - 160 + i * 22); x.stroke(); }
  // sæde
  x.beginPath(); x.moveTo(c - 48, b - 70); x.lineTo(c + 48, b - 70); x.lineTo(c + 40, b - 56); x.lineTo(c - 40, b - 56); x.closePath(); x.fill();
  // ben
  x.lineWidth = 6; x.beginPath(); x.moveTo(c - 40, b - 58); x.lineTo(c - 44, b); x.moveTo(c + 40, b - 58); x.lineTo(c + 44, b); x.moveTo(c - 20, b - 58); x.lineTo(c - 18, b - 8); x.moveTo(c + 20, b - 58); x.lineTo(c + 18, b - 8); x.stroke();
  // skygge på gulvet
  if (!glow) { x.fillStyle = "rgba(90,59,34,0.25)"; x.beginPath(); x.ellipse(c + 10, b + 4, 70, 9, 0, 0, 6.3); x.fill(); }
  x.filter = "none";
  // ingen sidder der: tom stiplet kontur af en person
  x.globalAlpha = k * (glow ? 0.8 : 0.55);
  x.setLineDash([3, 5]); x.strokeStyle = glow || "rgba(90,59,34,0.8)"; x.lineWidth = glow ? 2.2 : 1.6;
  x.beginPath(); x.arc(c, b - 200, 22, 0, 6.3); x.stroke();
  x.beginPath(); x.moveTo(c - 40, b - 150); x.quadraticCurveTo(c, b - 185, c + 40, b - 150); x.lineTo(c + 44, b - 76); x.lineTo(c - 44, b - 76); x.closePath(); x.stroke();
  x.restore();
}

// ---------- falsk seddel (fjendernes) ----------
export function buildFake(front) {
  const w = NW, h = NH;
  const c = mkCanvas(w, h), x = c.getContext("2d");
  // forkert registrering: to forskudte tryk
  x.drawImage(front, 0, 0, w, h);
  x.globalCompositeOperation = "multiply";
  x.globalAlpha = 0.5; x.drawImage(front, 7, -5, w, h);
  x.globalCompositeOperation = "source-over"; x.globalAlpha = 1;
  // forkert farve: gulligt, falmet
  x.fillStyle = "rgba(200,170,90,0.28)"; x.fillRect(0, 0, w, h);
  // ansigtsløse portrætter
  for (const P of [L.benny, L.gilli]) {
    x.save(); x.beginPath(); x.ellipse(P.cx, P.cy, P.rx, P.ry, 0, 0, Math.PI * 2); x.clip();
    x.fillStyle = "#e8ddb9"; x.fillRect(P.cx - P.rx, P.cy - P.ry, P.rx * 2, P.ry * 2);
    hatch(x, null, { angle: 0, spacing: 5, step: 5, color: "#9b9070", bbox: [P.cx - P.rx, P.cy - P.ry, P.cx + P.rx, P.cy + P.ry], weight: () => 0.25 });
    // silhuet
    x.fillStyle = "#5d5640";
    x.beginPath(); x.ellipse(P.cx, P.cy - 70, 80, 98, 0, 0, 6.3); x.fill();
    x.beginPath(); x.moveTo(P.cx - 210, P.cy + P.ry); x.quadraticCurveTo(P.cx - 190, P.cy + 60, P.cx, P.cy + 50); x.quadraticCurveTo(P.cx + 190, P.cy + 60, P.cx + 210, P.cy + P.ry); x.fill();
    x.fillStyle = "#e8ddb9"; x.font = "900 120px 'Playfair Display'"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("?", P.cx, P.cy - 60);
    x.restore();
  }
  // forkert titel
  x.fillStyle = "#e8ddb9"; x.fillRect(80, 170, 840, 80);
  x.fillStyle = "#6b5f3e"; x.font = "900 64px Cinzel"; x.textAlign = "center"; x.fillText("CHICAGOHAGEN?", 500, 232);
  x.fillStyle = "#e8ddb9"; x.fillRect(110, 1050, 270, 60); x.fillRect(640, 905, 240, 60);
  x.fillStyle = "#6b5f3e"; x.font = "700 30px Cinzel"; x.fillText("SMÅ RAPPERE", 245, 1090); x.fillText("FALSK", 760, 945);
  return c;
}

export function fakeNote(ctx, fake, t, o) {
  const kin = easeOut(lin(t, o.tin, o.tin + 0.45));
  const kout = easeIn(lin(t, o.tout + 0.1, o.tout + 0.55));
  if (kin <= 0 || kout >= 1) return;
  ctx.save();
  const dx = mix(-1300, 60, kin) + kout * 1500, dy = mix(-200, 40, kin) - kout * 400;
  ctx.translate(NW / 2 + dx, NH / 2 + dy);
  ctx.rotate(mix(-0.35, -0.09, kin) + kout * 0.6);
  ctx.scale(0.92, 0.92);
  ctx.translate(-NW / 2, -NH / 2);
  ctx.save(); ctx.shadowColor = "rgba(0,0,0,0.55)"; ctx.shadowBlur = 50; ctx.shadowOffsetY = 25;
  ctx.drawImage(fake, 0, 0, NW, NH); ctx.restore();
  // stempel
  const ks = lin(t, o.tstamp - 0.12, o.tstamp + 0.25);
  stamp(ctx, NW / 2, NH * 0.46, "INGEN SYMPATI", ks, { size: 92, rot: -0.22, seed: 7 });
  if (t > o.tout - 0.05) stamp(ctx, NW / 2, NH * 0.7, "FALSK", lin(t, o.tout - 0.05, o.tout + 0.2), { size: 120, rot: 0.12, seed: 11 });
  ctx.restore();
}

// ---------- UV-lag ----------
export function buildUV(imgs) {
  const R = 1;
  const c = mkCanvas(NW * R, NH * R), x = c.getContext("2d");
  x.scale(R, R);
  const r = rng(77);
  // fluorescerende fibre
  for (let i = 0; i < 900; i++) {
    const fx = r() * NW, fy = r() * NH, Lf = 8 + r() * 18, a = r() * 6.3;
    x.strokeStyle = ["#7ff5ff", "#fff04a", "#ff5ad1"][i % 3]; x.lineWidth = 1.1; x.globalAlpha = 0.85;
    x.beginPath(); x.moveTo(fx, fy); x.quadraticCurveTo(fx + Math.cos(a + 0.5) * Lf * 0.5, fy + Math.sin(a + 0.5) * Lf * 0.5, fx + Math.cos(a) * Lf, fy + Math.sin(a) * Lf); x.stroke();
  }
  x.globalAlpha = 1;
  // skjult UV-tryk: stort "1" og B·O·C-rosette
  x.save(); x.globalAlpha = 0.55;
  rosette(x, 500, 1000, { R: 380, r: 141, d: 220, copies: 14, color: "#7ff5ff", lw: 1.2, steps: 1200 });
  x.restore();
  x.save(); x.fillStyle = "rgba(255,240,74,0.55)"; x.font = "900 900px 'Playfair Display'"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("1", 500, 1050); x.restore();
  x.save(); x.fillStyle = "rgba(255,90,209,0.7)"; x.font = "900 74px Cinzel"; x.textAlign = "center"; spaced(x, "B·O·C", 500, 1860, 18); x.restore();
  return c;
}

export function uvOverlay(x, uv, k, t, o = {}) {
  x.save();
  // mørk violet "black light"-stemning over sedlen
  x.globalCompositeOperation = "multiply";
  x.fillStyle = `rgba(58,30,128,${0.84 * k})`;
  x.fillRect(-60, -60, NW + 120, NH + 120);
  x.globalCompositeOperation = "lighter";
  x.globalAlpha = k * (0.85 + 0.15 * noise1(t * 6));
  x.drawImage(uv, 0, 0, NW, NH);
  // skjult GANG-GANG (UV-blæk) på ordet
  if (o.gang > 0) {
    x.globalAlpha = k * o.gang;
    x.save(); x.translate(500, 1450); x.rotate(-0.35);
    x.fillStyle = "#c6ff4a"; x.shadowColor = "#c6ff4a"; x.shadowBlur = 30;
    x.font = "900 150px Cinzel"; x.textAlign = "center"; x.textBaseline = "middle";
    x.fillText("GANG-GANG", 0, 0);
    x.font = "700 18px 'Space Mono'";
    for (let i = -6; i <= 6; i++) x.fillText("SMÅ RAPPERE RÅBER GANG-GANG · SMÅ RAPPERE RÅBER GANG-GANG", 0, i * 34 + (i > 0 ? 70 : -70));
    x.restore();
  }
  x.restore();
}

// ---------- outro ----------
export function outroStack(ctx, front, t, cam, o) {
  // bunke af sedler under den øverste (forskudte kanter)
  const k = easeOut(lin(t, o.tin, o.tin + 0.8));
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.rotate(cam.r || 0); ctx.scale(cam.z, cam.z); ctx.translate(-cam.x, -cam.y);
  const r = rng(5);
  for (let i = 7; i >= 1; i--) {
    ctx.save();
    ctx.translate(NW / 2 + (r() - 0.5) * 50 * k, NH / 2 + i * 7 * k + (r() - 0.5) * 30 * k);
    ctx.rotate((r() - 0.5) * 0.12 * k);
    ctx.translate(-NW / 2, -NH / 2);
    ctx.shadowColor = "rgba(0,0,0,0.5)"; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10;
    ctx.globalAlpha = k;
    ctx.drawImage(front, 0, 0, NW, NH);
    ctx.restore();
  }
  ctx.restore();
}

export function outroBand(ctx, t, cam, o) {
  const k = easeOut(lin(t, o.tin, o.tin + 0.55));
  if (k <= 0) return;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.rotate(cam.r || 0); ctx.scale(cam.z, cam.z); ctx.translate(-cam.x, -cam.y);
  // banderole om bundtet
  const y = 1240, h = 330;
  const w = (NW + 140) * k;
  ctx.save();
  ctx.shadowColor = "rgba(0,0,0,0.45)"; ctx.shadowBlur = 25; ctx.shadowOffsetY = 8;
  ctx.fillStyle = "#d9c79a"; ctx.fillRect(-70, y - h / 2, w, h);
  ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(-70, y - h / 2, w, h); ctx.clip();
  hatch(ctx, null, { angle: 0, spacing: 4, step: 4, color: "#8a6a2c", bbox: [-70, y - h / 2, NW + 70, y + h / 2], weight: () => 0.12 });
  ctx.strokeStyle = PAL.ink; ctx.lineWidth = 3; ctx.strokeRect(-60, y - h / 2 + 14, NW + 120, h - 28);
  ctx.fillStyle = PAL.ink; ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.font = "700 40px Cinzel"; spaced(ctx, "BENNY JAMZ  ·  GILLI", NW / 2, y - 92, 8);
  // titlen i guldfolie
  const off = mkCanvas(1100, 180), ox = off.getContext("2d");
  ox.font = "900 108px Cinzel"; ox.textAlign = "center"; ox.textBaseline = "middle"; ox.fillStyle = "#000";
  spaced(ox, "CHICAGENHAGEN", 550, 96, 2);
  foilFill(ox, 1100, 180, t * 0.3, { gold: true });
  ctx.fillStyle = "#3a2a0c"; ctx.font = "900 108px Cinzel"; spaced(ctx, "CHICAGENHAGEN", NW / 2 + 4, y + 13, 2);
  ctx.drawImage(off, NW / 2 - 550, y - 83);
  ctx.font = "italic 700 34px 'Playfair Display'"; ctx.fillStyle = PAL.red; ctx.fillText("nummer ét siden c'est la vie", NW / 2 - 130, y + 112);
  ctx.restore();
  // stempel på banderolen
  const ks = lin(t, o.tstamp - 0.12, o.tstamp + 0.25);
  stamp(ctx, NW / 2 + 270, y + 150, "INGEN SYMPATI", ks, { size: 50, rot: -0.12, seed: 3 });
  ctx.restore();
}

export function outroCTA(ctx, t, t0) {
  const rows = [["♥", "LIKE", "hvis den ramte"], ["✓", "FØLG", "for mere"], ["✎", "SKRIV", "hvad du synes"]];
  const y0 = 1430;
  ctx.save();
  rows.forEach((r, i) => {
    const k = easeOutBack(lin(t, t0 + i * 0.32, t0 + i * 0.32 + 0.3), 1.8);
    if (k <= 0) return;
    const y = y0 + i * 118;
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); ctx.rotate((i - 1) * 0.02);
    // kupon
    ctx.shadowColor = "rgba(0,0,0,0.5)"; ctx.shadowBlur = 18; ctx.shadowOffsetY = 6;
    ctx.fillStyle = PAL.paper; ctx.beginPath(); roundRect(ctx, -330, -46, 660, 92, 10); ctx.fill();
    ctx.shadowColor = "transparent";
    ctx.setLineDash([6, 5]); ctx.strokeStyle = PAL.ink2; ctx.lineWidth = 2; ctx.beginPath(); roundRect(ctx, -320, -36, 640, 72, 8); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = PAL.red; ctx.font = "900 46px 'Playfair Display'"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(r[0], -265, 2);
    ctx.fillStyle = PAL.ink; ctx.font = "900 50px Cinzel"; ctx.textAlign = "left"; ctx.fillText(r[1], -215, 4);
    ctx.font = "italic 700 34px 'Playfair Display'"; ctx.fillStyle = PAL.red; ctx.fillText(r[2], ctx.measureText(r[1]).width - 215 + 70, 4);
    ctx.restore();
  });
  const k4 = lin(t, t0 + 1.1, t0 + 1.4);
  if (k4 > 0) {
    ctx.globalAlpha = k4; ctx.fillStyle = PAL.paper; ctx.font = "italic 700 36px 'Playfair Display'"; ctx.textAlign = "center";
    ctx.shadowColor = "rgba(0,0,0,0.8)"; ctx.shadowBlur = 12;
    ctx.fillText("og ønsk det næste nummer", W / 2, y0 + 3 * 118 + 6);
  }
  ctx.restore();
}

// ---------- korn + vignet ----------
let grainC = null;
export function grain(ctx, t) {
  if (!grainC) {
    grainC = [];
    for (let s = 0; s < 4; s++) {
      const c = mkCanvas(540, 960), x = c.getContext("2d"), id = x.createImageData(540, 960), r = rng(s + 1);
      for (let i = 0; i < id.data.length; i += 4) { const v = r() * 255; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 18; }
      x.putImageData(id, 0, 0); grainC.push(c);
    }
  }
  ctx.save();
  ctx.globalCompositeOperation = "overlay";
  ctx.drawImage(grainC[Math.floor(t * 24) % 4], 0, 0, W, H);
  ctx.globalCompositeOperation = "source-over";
  const g = ctx.createRadialGradient(W / 2, H / 2, H * 0.32, W / 2, H / 2, H * 0.75);
  g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(0,0,0,0.42)");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.restore();
}
