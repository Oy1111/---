// Vers-scener J–N.
import { Scene } from "./types";
import { drawCorner, cornerCam, Weather } from "./corner";
import { rain, flakes, glow, P, vignette, fillGrad, clouds } from "../paint/kit";
import { wt } from "../data/timing";
import { clamp, ease, easeOut, lin, mix, mixc, rgba, backOut } from "../paint/util";
import { rng } from "../paint/engine";

// ---------- fælles: kioskdisken om natten ----------
export const kiosk = (ctx: CanvasRenderingContext2D, t: number, camX: number, z: number, focusY = 1350) => {
  ctx.save();
  ctx.translate(540, focusY); ctx.scale(z, z); ctx.translate(-540 - camX, -focusY);
  // bagvæg med hylder (varmt lys), sløret/dæmpet
  ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1300, [[0, "#2a1a10"], [0.7, "#4a2c16"], [1, "#2a180c"]]);
  ctx.fillRect(-600, -200, 2400, 1600);
  const r = rng(12);
  for (let sh = 0; sh < 5; sh++) {
    const y = 140 + sh * 210;
    ctx.fillStyle = "rgba(20,10,4,.6)"; ctx.fillRect(-600, y + 150, 2400, 14);
    for (let i = 0; i < 40; i++) {
      const cols = [P.verm, P.vir, P.cream, P.ultra, P.cad, "#7b3fa0", "#e8792e"];
      ctx.fillStyle = rgba(cols[Math.floor(r() * cols.length)], 0.55);
      const w = 30 + r() * 40, h = 60 + r() * 80;
      ctx.fillRect(-560 + i * 62, y + 150 - h, w, h);
    }
  }
  glow(ctx, 300, 300, 600, "#ffcf80", 0.35);
  // vindue til natgaden (højre side)
  ctx.fillStyle = "#0c1424"; ctx.fillRect(1150, 120, 600, 1000);
  for (let i = 0; i < 10; i++) { ctx.fillStyle = rgba(P.cad, 0.5); ctx.fillRect(1200 + ((i * 71) % 500), 500 + ((i * 113) % 400), 14, 18); }
  ctx.strokeStyle = "#1a0e06"; ctx.lineWidth = 26; ctx.strokeRect(1150, 120, 600, 1000);
  // disken: træplade + forkant
  ctx.fillStyle = fillGrad(ctx, 0, 1250, 0, 1560, [[0, "#8a5a32"], [1, "#5a3418"]]);
  ctx.beginPath(); ctx.moveTo(-700, 1300); ctx.lineTo(1900, 1240); ctx.lineTo(1900, 1560); ctx.lineTo(-700, 1600); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = "rgba(40,20,8,.35)"; ctx.lineWidth = 3;
  for (let i = 0; i < 9; i++) { ctx.beginPath(); ctx.moveTo(-700, 1320 + i * 30); ctx.bezierCurveTo(0, 1300 + i * 30 + 10, 900, 1290 + i * 30 - 8, 1900, 1260 + i * 30); ctx.stroke(); }
  ctx.fillStyle = fillGrad(ctx, 0, 1560, 0, 1960, [[0, "#3a2010"], [1, "#160c06"]]);
  ctx.beginPath(); ctx.moveTo(-700, 1600); ctx.lineTo(1900, 1560); ctx.lineTo(1900, 2200); ctx.lineTo(-700, 2200); ctx.closePath(); ctx.fill();
  ctx.fillStyle = "rgba(255,200,140,.22)"; ctx.fillRect(-700, 1590, 2600, 8);
  ctx.restore();
};

// ---------- J: Det tyder på, de alle, de' sure – citroner med sure ansigter (L12) ----------
const J_ALLE = wt(12, "alle");
const J_SURE = wt(12, "sure");
const lemon = (ctx: CanvasRenderingContext2D, x: number, y: number, s: number, rot: number, face: number, sour: number, seed: number) => {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
  const g = ctx.createRadialGradient(-s * 0.3, -s * 0.35, s * 0.1, 0, 0, s * 1.1);
  g.addColorStop(0, "#fff3a0"); g.addColorStop(0.5, "#f2c82a"); g.addColorStop(1, "#9a7010");
  ctx.fillStyle = g;
  ctx.beginPath(); ctx.ellipse(0, 0, s, s * 0.74, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(s * 0.98, 0, s * 0.16, s * 0.12, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(-s * 0.98, 0, s * 0.14, s * 0.1, 0, 0, 7); ctx.fill();
  ctx.fillStyle = "rgba(255,255,240,.55)"; ctx.beginPath(); ctx.ellipse(-s * 0.35, -s * 0.38, s * 0.22, s * 0.1, -0.4, 0, 7); ctx.fill();
  if (face > 0.01) {
    ctx.globalAlpha = face;
    ctx.strokeStyle = "#2a1a08"; ctx.fillStyle = "#2a1a08"; ctx.lineCap = "round"; ctx.lineWidth = s * 0.07;
    const sq = sour; // 0 neutral → 1 surt (øjne knibes, mund krøller)
    const r = rng(seed);
    const ex = s * 0.28, ey = -s * 0.08;
    for (const sd of [-1, 1]) {
      if (sq > 0.4) { ctx.beginPath(); ctx.moveTo(sd * ex - s * 0.12, ey - s * 0.06 * sd * 0 - s * 0.05); ctx.lineTo(sd * ex + s * 0.02 * sd, ey + s * 0.02); ctx.lineTo(sd * ex - s * 0.12, ey + s * 0.08); ctx.stroke(); }
      else { ctx.beginPath(); ctx.ellipse(sd * ex, ey, s * 0.07, s * 0.1 * (1 - sq), 0, 0, 7); ctx.fill(); }
      // bryn
      ctx.beginPath(); ctx.moveTo(sd * ex - s * 0.12, ey - s * 0.2 - sq * s * 0.04 * sd * 0); ctx.lineTo(sd * ex + s * 0.12, ey - s * 0.2 + sd * sq * s * 0.08 * -1 + sq * s * 0.06); ctx.stroke();
    }
    // mund: lige → krøllet/sur
    ctx.beginPath(); ctx.moveTo(-s * 0.16, s * 0.3); ctx.quadraticCurveTo(0, s * (0.3 - 0.12 * sq) + (r() - 0.5) * s * 0.03, s * 0.16, s * 0.3); ctx.stroke();
    if (sq > 0.5) { ctx.beginPath(); ctx.moveTo(-s * 0.1, s * 0.36); ctx.quadraticCurveTo(0, s * 0.3, s * 0.1, s * 0.36); ctx.stroke(); }
    ctx.globalAlpha = 1;
  }
  ctx.restore();
};
export const sceneJ: Scene = {
  name: "sure", from: 27.4, to: 29.7, band: "#f2c82a", dir: -1, detail: 1.3,
  base: (ctx, t, lt) => {
    kiosk(ctx, t, lt * 30, 1.12 + lt * 0.03);
    const z = 1.0 + lt * 0.04;
    ctx.save(); ctx.translate(540, 1350); ctx.scale(z, z); ctx.translate(-540, -1350);
    // trækasse
    ctx.fillStyle = fillGrad(ctx, 0, 1080, 0, 1480, [[0, "#b8864a"], [1, "#6a4420"]]);
    ctx.beginPath(); ctx.moveTo(120, 1150); ctx.lineTo(960, 1130); ctx.lineTo(990, 1480); ctx.lineTo(90, 1500); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = "rgba(60,30,10,.5)"; ctx.lineWidth = 6; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(100, 1260 + i * 80); ctx.lineTo(975, 1240 + i * 80); ctx.stroke(); }
    // citroner (bagerste række først)
    const face = easeOut(lin(t, J_ALLE - 0.15, J_ALLE + 0.2));
    const sour = easeOut(lin(t, J_SURE - 0.08, J_SURE + 0.2));
    const pos: [number, number, number][] = [[230, 1110, 0.2], [400, 1095, -0.3], [570, 1100, 0.1], [740, 1092, -0.2], [880, 1105, 0.3], [300, 1185, -0.1], [480, 1175, 0.25], [660, 1180, -0.15], [830, 1190, 0.05]];
    pos.forEach(([x, y, rt], i) => {
      const jig = sour > 0 ? Math.sin(t * 30 + i) * 4 * (1 - clamp((t - J_SURE) / 0.6)) : 0;
      lemon(ctx, x + jig, y, 92, rt, face * clamp((t - J_ALLE + 0.15 - i * 0.025) / 0.12), sour, i + 3);
    });
    // prisskilt
    ctx.save(); ctx.translate(260, 1370); ctx.rotate(-0.05);
    ctx.fillStyle = "#f1e7d2"; ctx.fillRect(-120, -60, 300, 120);
    ctx.fillStyle = "#1a1612"; ctx.font = "54px Anton"; ctx.fillText("CITRONER", -100, -2);
    ctx.fillStyle = "#c8202a"; ctx.font = "italic 44px Playfair"; ctx.fillText("sure · 3 for 10,-", -100, 46);
    ctx.restore();
    // halveret citron foran med saft-dråbe på "sure"
    ctx.save(); ctx.translate(780, 1450);
    ctx.fillStyle = "#f2c82a"; ctx.beginPath(); ctx.ellipse(0, 0, 120, 52, 0, 0, 7); ctx.fill();
    ctx.fillStyle = "#fff6b8"; ctx.beginPath(); ctx.ellipse(0, -6, 104, 40, 0, 0, 7); ctx.fill();
    ctx.strokeStyle = "rgba(230,190,40,.8)"; ctx.lineWidth = 4;
    for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2; ctx.beginPath(); ctx.moveTo(0, -6); ctx.lineTo(Math.cos(a) * 96, -6 + Math.sin(a) * 36); ctx.stroke(); }
    const sp = lin(t, J_SURE, J_SURE + 0.7);
    if (sp > 0 && sp < 1) {
      for (let i = 0; i < 9; i++) { const a = -Math.PI / 2 + (i - 4) * 0.22; const d = easeOut(sp) * (160 + i * 12); ctx.fillStyle = `rgba(255,240,150,${1 - sp})`; ctx.beginPath(); ctx.arc(Math.cos(a) * d, -20 + Math.sin(a) * d + sp * sp * 160, 9 - i * 0.4, 0, 7); ctx.fill(); }
    }
    ctx.restore();
    ctx.restore();
    vignette(ctx, 0.5);
  },
};

// ---------- K: min tid altid – gadeuret (L13) ----------
const K_TID = wt(13, "tid");
const K_ALTID = wt(13, "altid");
const K_KLOK = wt(13, "klokken");
const K_URET = wt(13, "uret");
export const sceneK: Scene = {
  name: "uret", from: 29.7, to: 32.75, band: "#f1e7d2", dir: 1, detail: 1.5,
  base: (ctx, t, lt) => {
    const z = 1 + ease(lin(t, 29.7, 32.75)) * 0.22;
    ctx.save(); ctx.translate(540, 1180); ctx.scale(z, z); ctx.translate(-540, -1180);
    ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1920, [[0, "#0b1220"], [0.6, "#1b2a4a"], [1, "#2d4a6e"]]); ctx.fillRect(-300, -300, 1700, 2500);
    // stjerner + måne
    const r = rng(3);
    for (let i = 0; i < 70; i++) { ctx.fillStyle = `rgba(255,250,230,${0.3 + r() * 0.6})`; ctx.fillRect(r() * 1080, 600 + r() * 600, 3, 3); }
    glow(ctx, 860, 760, 260, "#cfdcff", 0.4); ctx.fillStyle = "#f2efe0"; ctx.beginPath(); ctx.arc(860, 760, 58, 0, 7); ctx.fill();
    clouds(ctx, t, 700, 1300, "#3a5378", 0.5, 71, 10, 14);
    // fjerne tage forneden
    ctx.fillStyle = "#0e1220"; ctx.beginPath(); ctx.moveTo(-300, 1800); for (let x = -300; x < 1400; x += 120) { ctx.lineTo(x, 1640 - ((x * 7) % 5) * 30); ctx.lineTo(x + 120, 1640 - ((x * 7) % 5) * 30); } ctx.lineTo(1400, 2300); ctx.lineTo(-300, 2300); ctx.fill();
    // urstolpe
    ctx.fillStyle = fillGrad(ctx, 500, 0, 580, 0, [[0, "#0a0c10"], [0.5, "#2a2e38"], [1, "#0a0c10"]]); ctx.fillRect(505, 1500, 70, 800);
    // urkasse (støbejern) + skive
    const cx = 540, cy = 1180, R = 330;
    ctx.fillStyle = "#14171d"; ctx.beginPath(); ctx.arc(cx, cy, R * 1.16, 0, 7); ctx.fill();
    ctx.strokeStyle = "#3a3f4a"; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(cx, cy, R * 1.1, 0, 7); ctx.stroke();
    ctx.fillStyle = "#1a1d24"; ctx.beginPath(); ctx.moveTo(cx - 60, cy - R * 1.15); ctx.lineTo(cx, cy - R * 1.42); ctx.lineTo(cx + 60, cy - R * 1.15); ctx.fill(); // top-ornament
    const bright = 0.75 + (t > K_URET ? Math.exp(-(t - K_URET) * 2) * 0.5 : 0) + (t > K_KLOK ? Math.exp(-(t - K_KLOK) * 3) * 0.3 : 0);
    const fg = ctx.createRadialGradient(cx - R * 0.3, cy - R * 0.3, 0, cx, cy, R);
    fg.addColorStop(0, "#fffaf0"); fg.addColorStop(1, mixc("#cdbf9e", "#f3e6c4", bright - 0.5));
    ctx.fillStyle = fg; ctx.beginPath(); ctx.arc(cx, cy, R, 0, 7); ctx.fill();
    // tal → "NU" på "tid"
    const nu = easeOut(lin(t, K_TID - 0.05, K_TID + 0.35));
    ctx.textAlign = "center"; ctx.textBaseline = "middle";
    for (let i = 1; i <= 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      const x = cx + Math.sin(a) * R * 0.78, y = cy - Math.cos(a) * R * 0.78;
      ctx.globalAlpha = 1 - nu; ctx.fillStyle = "#15161b"; ctx.font = "62px Anton"; ctx.fillText(String(i), x, y);
      ctx.globalAlpha = nu; ctx.fillStyle = i % 3 === 0 ? "#c8202a" : "#15161b"; ctx.font = "50px Anton"; ctx.fillText("NU", x, y);
    }
    ctx.globalAlpha = 1; ctx.textAlign = "left"; ctx.textBaseline = "alphabetic";
    // visere: drejer rundt fra "altid", sætter farten op på "klokken"
    const spin = t < K_ALTID ? 0 : (t - K_ALTID) * 1.4 + Math.max(0, t - K_KLOK) * 6;
    const ha = 0.9 + spin * 0.3, ma = 4.2 + spin * 3.2;
    ctx.strokeStyle = "#15161b"; ctx.lineCap = "round";
    ctx.lineWidth = 24; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.sin(ha) * R * 0.48, cy - Math.cos(ha) * R * 0.48); ctx.stroke();
    ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.sin(ma) * R * 0.72, cy - Math.cos(ma) * R * 0.72); ctx.stroke();
    ctx.fillStyle = "#c8202a"; ctx.beginPath(); ctx.arc(cx, cy, 22, 0, 7); ctx.fill();
    glow(ctx, cx, cy, R * 1.6, "#fff1c8", 0.25 * bright);
    // "uret": ringe af lys/klang
    const ring = lin(t, K_URET, K_URET + 0.9);
    if (ring > 0 && ring < 1) { ctx.strokeStyle = `rgba(255,236,190,${(1 - ring) * 0.7})`; ctx.lineWidth = 12; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.arc(cx, cy, R * (1.2 + ring * (0.5 + k * 0.35)), 0, 7); ctx.stroke(); } }
    ctx.restore();
    vignette(ctx, 0.5);
    void lt;
  },
};

// ---------- L: Sprite er mit hverdags-ur – grøn flaske med ur-etiket (L14) ----------
const L_SPR = wt(14, "sprite");
const L_UR = wt(14, "hverdags-ur");
const L_AY = wt(14, "ay");
export const sceneL: Scene = {
  name: "sprite", from: 32.75, to: 34.6, band: "#6fe0a8", dir: -1, detail: 1.4,
  base: (ctx, t, lt) => {
    kiosk(ctx, t, -lt * 20, 1.25);
    const slide = easeOut(lin(t, 32.75, L_SPR + 0.1));
    const bx = mix(-200, 540, slide), by = 1340;
    ctx.save(); ctx.translate(bx, by); ctx.rotate((1 - slide) * -0.2);
    // kontaktskygge
    ctx.fillStyle = "rgba(0,0,0,.45)"; ctx.beginPath(); ctx.ellipse(10, 6, 150, 26, 0, 0, 7); ctx.fill();
    // flaske (grønt glas, ingen logo)
    const g = ctx.createLinearGradient(-130, 0, 130, 0);
    g.addColorStop(0, "#0e4a2a"); g.addColorStop(0.3, "#3fae6a"); g.addColorStop(0.45, "#b8f0c8"); g.addColorStop(0.6, "#2f8a52"); g.addColorStop(1, "#0a3a20");
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.moveTo(-120, 0); ctx.lineTo(-125, -470); ctx.quadraticCurveTo(-120, -560, -55, -640); ctx.lineTo(-42, -790); ctx.lineTo(42, -790); ctx.lineTo(55, -640); ctx.quadraticCurveTo(120, -560, 125, -470); ctx.lineTo(120, 0); ctx.closePath(); ctx.fill();
    // væske-niveau + bobler
    ctx.save(); ctx.beginPath(); ctx.moveTo(-118, -4); ctx.lineTo(-122, -470); ctx.lineTo(122, -470); ctx.lineTo(118, -4); ctx.closePath(); ctx.clip();
    const r = rng(9);
    for (let i = 0; i < 40; i++) { const x = -100 + r() * 200, sp = 120 + r() * 220, y = -((r() * 470 + (t - 32.75) * sp) % 470); ctx.fillStyle = "rgba(220,255,230,.55)"; ctx.beginPath(); ctx.arc(x, y, 3 + r() * 5, 0, 7); ctx.fill(); }
    ctx.restore();
    // kapsel
    const pop = lin(t, L_SPR, L_SPR + 0.5);
    ctx.save(); ctx.translate(pop * 160, -800 - easeOut(pop) * 300); ctx.rotate(pop * 6);
    ctx.fillStyle = "#c8c2b4"; ctx.fillRect(-48, -30, 96, 36); ctx.restore();
    // etiket = urskive ("hverdags-ur")
    const lab = easeOut(lin(t, L_UR - 0.1, L_UR + 0.25));
    ctx.save(); ctx.translate(0, -260); ctx.scale(1, 1);
    ctx.fillStyle = "#f1e7d2"; ctx.beginPath(); ctx.ellipse(0, 0, 112 * lab + 0.01, 112, 0, 0, 7); ctx.fill();
    ctx.strokeStyle = "#1f5a45"; ctx.lineWidth = 10; ctx.beginPath(); ctx.ellipse(0, 0, 104 * lab + 0.01, 104, 0, 0, 7); ctx.stroke();
    if (lab > 0.5) {
      ctx.fillStyle = "#1f5a45";
      for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; ctx.beginPath(); ctx.arc(Math.sin(a) * 80 * lab, -Math.cos(a) * 80, i % 3 ? 4 : 8, 0, 7); ctx.fill(); }
      const tick = Math.floor((t - L_UR) * 2) * (Math.PI / 30);
      ctx.strokeStyle = "#0e2a20"; ctx.lineCap = "round";
      ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.sin(1.2) * 50, -Math.cos(1.2) * 50); ctx.stroke();
      ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.sin(tick) * 78, -Math.cos(tick) * 78); ctx.stroke();
      ctx.fillStyle = "#c8202a"; ctx.beginPath(); ctx.arc(0, 0, 9, 0, 7); ctx.fill();
    }
    ctx.restore();
    // glanslys
    ctx.fillStyle = "rgba(255,255,255,.35)"; ctx.fillRect(-70, -600, 16, 560);
    ctx.restore();
    vignette(ctx, 0.5);
  },
  top: (ctx, t) => {
    // brus fra halsen: på "Sprite" og større på "ay"
    const r = rng(17);
    for (const [t0, n] of [[L_SPR, 40], [L_AY, 80]] as [number, number][]) {
      const k = t - t0; if (k < 0 || k > 1.2) continue;
      for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + (r() - 0.5) * 1.4; const sp = 300 + r() * 700; const x = 540 + Math.cos(a) * sp * k, y = 1340 - 800 + Math.sin(a) * sp * k + 500 * k * k; ctx.fillStyle = `rgba(230,255,235,${(1 - k / 1.2) * 0.8})`; ctx.beginPath(); ctx.arc(x, y, 3 + r() * 6, 0, 7); ctx.fill(); }
    }
  },
};

// ---------- M: Ejendomme … tid til at mal' og mure (L15) ----------
const M_EJ = wt(15, "ejendomme");
const M_INV = wt(15, "investeringer");
const M_MAL = wt(15, "mal'");
const M_MUR = wt(15, "mure");
const DAY: Weather = { night: 0, rain: 0, sun: 1, snow: 0, warm: 0.6 };
export const sceneM: Scene = {
  name: "malmure", from: 34.6, to: 37.95, band: "#d9472b", dir: 1,
  base: (ctx, t, lt) => {
    const pj = cornerCam(t, 0.15 + lt * 0.06, -1.2);
    drawCorner(ctx, t, pj, DAY, { clock: 11.2 + lt * 0.2, figures: false });
    // stillads på venstre facade
    ctx.strokeStyle = "#c8c0b0"; ctx.lineWidth = 5;
    for (let i = 0; i <= 6; i++) { const a = pj.pt([-2 - i * 3, 0, -0.6]), b = pj.pt([-2 - i * 3, 15, -0.6]); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
    for (let fl = 1; fl <= 4; fl++) { const a = pj.pt([-2, fl * 3.6, -0.6]), b = pj.pt([-20, fl * 3.6, -0.6]); ctx.lineWidth = 9; ctx.strokeStyle = "#8a6a40"; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
    // "SOLGT"-banner ruller ned på "Ejendomme"
    const ban = easeOut(lin(t, M_EJ - 0.1, M_EJ + 0.4));
    if (ban > 0) {
      const y0 = 11.6, y1 = 11.6 - 3.8 * ban;
      pj.poly(ctx, [[0.05, y0, 1.0], [0.05, y0, 6.0], [0.05, y1, 6.0], [0.05, y1, 1.0]]);
      ctx.fillStyle = "#c8202a"; ctx.fill();
      if (ban > 0.7) {
        const c = pj.pt([0.06, y0 - 1.9, 3.5]); const sc = pj.sc([0.06, y0 - 1.9, 3.5]);
        ctx.save(); ctx.translate(c[0], c[1]); ctx.transform(1, 0.26, 0, 1, 0, 0); ctx.fillStyle = "#f1e7d2"; ctx.font = `${Math.round(sc * 1.7)}px Anton`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText("SOLGT", 0, 0); ctx.restore();
      }
    }
    // "investeringer": guld-pile op ad facaden
    const inv = lin(t, M_INV, M_INV + 1.0);
    if (inv > 0 && inv < 1) for (let i = 0; i < 3; i++) { const p = pj.pt([0.1, 2 + (inv + i * 0.3) % 1 * 12, 10 + i * 3]); ctx.fillStyle = rgba(P.cad, 0.9 * Math.sin(inv * Math.PI)); ctx.beginPath(); ctx.moveTo(p[0], p[1] - 40); ctx.lineTo(p[0] + 30, p[1]); ctx.lineTo(p[0] - 30, p[1]); ctx.fill(); ctx.fillRect(p[0] - 10, p[1], 20, 50); }
    // "mal'": malerrulle ruller ned ad venstre facade og efterlader frisk creme maling
    const mal = easeOut(lin(t, M_MAL - 0.15, M_MAL + 0.6));
    if (mal > 0) {
      const top = 14.6, cur = top - mal * 12.5;
      pj.poly(ctx, [[-14, top, -0.04], [-9, top, -0.04], [-9, cur, -0.04], [-14, cur, -0.04]]);
      ctx.fillStyle = "#efe2c2"; ctx.fill();
      const a = pj.pt([-14.3, cur, -0.3]), b = pj.pt([-8.7, cur, -0.3]);
      ctx.strokeStyle = "#d9cfa8"; ctx.lineWidth = 34; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
      ctx.strokeStyle = "#2a2a30"; ctx.lineWidth = 8; const m = pj.pt([-11.5, cur - 0.2, -0.6]), h = pj.pt([-11.5, cur - 3.5, -1.6]); ctx.beginPath(); ctx.moveTo(m[0], m[1]); ctx.lineTo(h[0], h[1]); ctx.stroke();
    }
    // "mure": mursten flyver ind og muren lukker porten
    const mur = lin(t, M_MUR - 0.1, M_MUR + 0.8);
    if (mur > 0) {
      for (let row = 0; row < 8; row++) for (let c = 0; c < 4; c++) {
        const k = easeOut(clamp((mur - (row * 4 + c) * 0.022) / 0.25));
        if (k <= 0) continue;
        const z0 = 3.05 + c * 0.5 + (row % 2) * 0.25, y0 = 0.15 + row * 0.38;
        const off = (1 - k) * 3;
        pj.poly(ctx, [[0.06 + off, y0, z0], [0.06 + off, y0, z0 + 0.46], [0.06 + off, y0 + 0.34, z0 + 0.46], [0.06 + off, y0 + 0.34, z0]]);
        ctx.fillStyle = (row + c) % 3 ? "#a5533a" : "#8a3b2a"; ctx.fill();
      }
    }
    vignette(ctx, 0.4);
  },
  top: (ctx, t) => flakes(ctx, t, 0.4, "#fff0c8", 29, 50, -15, 2),
};

// ---------- N: dyre tasker, glamour, bling – butiksvinduet om natten (L16) ----------
const N_TASK = wt(16, "tasker");
const N_LIV = wt(16, "liv");
const N_GLAM = wt(16, "glamour");
const N_BLING = wt(16, "bling");
export const star = (ctx: CanvasRenderingContext2D, x: number, y: number, s: number, a: number) => {
  if (a <= 0.01) return;
  ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = `rgba(255,248,220,${a})`; ctx.translate(x, y);
  ctx.beginPath(); for (let i = 0; i < 8; i++) { const ang = (i / 8) * Math.PI * 2; const rr = i % 2 ? s * 0.18 : s; ctx.lineTo(Math.cos(ang) * rr, Math.sin(ang) * rr); } ctx.closePath(); ctx.fill();
  ctx.restore(); glow(ctx, x, y, s * 1.4, "#fff0c0", a * 0.6);
};
const handbag = (ctx: CanvasRenderingContext2D, x: number, y: number, s: number, light: number) => {
  ctx.save(); ctx.translate(x, y);
  // kæde-hank
  ctx.strokeStyle = "#e8c060"; ctx.lineWidth = 10 * s; ctx.setLineDash([16 * s, 8 * s]);
  ctx.beginPath(); ctx.moveTo(-150 * s, -170 * s); ctx.quadraticCurveTo(0, -420 * s, 150 * s, -170 * s); ctx.stroke(); ctx.setLineDash([]);
  // taske (quiltet læder, sort/bordeaux)
  const g = ctx.createLinearGradient(-200 * s, -200 * s, 200 * s, 120 * s);
  g.addColorStop(0, mixc("#5a1a24", "#a03040", light)); g.addColorStop(1, "#1a0608");
  ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-210 * s, -190 * s, 420 * s, 300 * s, 30 * s); ctx.fill();
  ctx.strokeStyle = "rgba(0,0,0,.35)"; ctx.lineWidth = 3 * s;
  for (let i = -6; i <= 6; i++) { ctx.beginPath(); ctx.moveTo(i * 60 * s - 150 * s, -190 * s); ctx.lineTo(i * 60 * s + 150 * s, 110 * s); ctx.stroke(); ctx.beginPath(); ctx.moveTo(i * 60 * s + 150 * s, -190 * s); ctx.lineTo(i * 60 * s - 150 * s, 110 * s); ctx.stroke(); }
  ctx.fillStyle = mixc("#3a0e14", "#7a2030", light); ctx.beginPath(); ctx.moveTo(-210 * s, -190 * s); ctx.lineTo(210 * s, -190 * s); ctx.lineTo(180 * s, -40 * s); ctx.quadraticCurveTo(0, 0, -180 * s, -40 * s); ctx.closePath(); ctx.fill();
  // guld-lås
  ctx.fillStyle = "#f0cc6a"; ctx.beginPath(); ctx.roundRect(-34 * s, -60 * s, 68 * s, 44 * s, 10 * s); ctx.fill();
  ctx.restore();
};
export const sceneN: Scene = {
  name: "tasker", from: 37.95, to: 42.7, band: "#e8c060", dir: -1, detail: 1.2,
  base: (ctx, t, lt) => {
    const push = ease(lin(t, 37.95, 42.7));
    const z = 1 + push * 0.35;
    ctx.save(); ctx.translate(540, 1200); ctx.scale(z, z); ctx.translate(-540, -1200 + push * 80);
    // nat-facade
    ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 1920, [[0, "#0c1020"], [1, "#05060c"]]); ctx.fillRect(-300, -300, 1700, 2500);
    // øvre etage: stenfacade med to varme vinduer
    ctx.fillStyle = fillGrad(ctx, 0, 0, 0, 640, [[0, "#141826"], [1, "#221c22"]]); ctx.fillRect(-300, 0, 1700, 640);
    for (const wx0 of [150, 650]) { ctx.fillStyle = "#3a2414"; ctx.fillRect(wx0, 250, 280, 330); ctx.fillStyle = fillGrad(ctx, 0, 270, 0, 560, [[0, "#ffcf80"], [1, "#b8642a"]]); ctx.fillRect(wx0 + 18, 268, 244, 294); ctx.fillStyle = "#3a2414"; ctx.fillRect(wx0 + 132, 268, 16, 294); ctx.fillRect(wx0 + 18, 400, 244, 14); glow(ctx, wx0 + 140, 415, 260, "#ffb060", 0.25); }
    ctx.fillStyle = "#1a1410"; ctx.fillRect(-100, 640, 1280, 140);
    ctx.fillStyle = "#e8c060"; ctx.font = "70px Playfair"; ctx.font = "italic 700 76px Playfair"; ctx.textAlign = "center"; ctx.fillText("Maison Lumière", 540, 735); ctx.textAlign = "left";
    // vindue: dyb bordeaux fløjl
    ctx.fillStyle = fillGrad(ctx, 0, 800, 0, 1700, [[0, "#2a0a12"], [1, "#12040a"]]); ctx.fillRect(60, 800, 960, 900);
    for (let x = 80; x < 1000; x += 46) { ctx.fillStyle = "rgba(120,30,50,.22)"; ctx.fillRect(x, 800, 18, 900); }
    // spot fra oven på "tasker"
    const sp = easeOut(lin(t, N_TASK - 0.1, N_TASK + 0.2));
    const pulse = t > N_GLAM ? 1 + Math.exp(-(t - N_GLAM) * 3) * 0.4 : 1;
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    ctx.fillStyle = fillGrad(ctx, 0, 800, 0, 1500, [[0, `rgba(255,230,180,${0.45 * sp * pulse})`], [1, "rgba(255,230,180,0)"]]);
    ctx.beginPath(); ctx.moveTo(500, 800); ctx.lineTo(580, 800); ctx.lineTo(800, 1480); ctx.lineTo(280, 1480); ctx.fill(); ctx.restore();
    // podie (sokkel)
    ctx.fillStyle = fillGrad(ctx, 0, 1400, 0, 1700, [[0, "#e9dcc4"], [1, "#8a7c66"]]); ctx.beginPath(); ctx.ellipse(540, 1430, 230, 46, 0, 0, 7); ctx.fill(); ctx.fillRect(310, 1430, 460, 220);
    ctx.fillStyle = "#c8b89a"; ctx.beginPath(); ctx.ellipse(540, 1430, 230, 46, 0, 0, 7); ctx.fill();
    handbag(ctx, 540, 1400, 0.95, 0.3 + sp * 0.7);
    // flere tasker tænder på "liv"
    const lv = easeOut(lin(t, N_LIV - 0.1, N_LIV + 0.3));
    if (lv > 0) { handbag(ctx, 180, 1220, 0.42, lv); handbag(ctx, 900, 1220, 0.42, lv); glow(ctx, 180, 1160, 160, "#ffe0a0", 0.3 * lv); glow(ctx, 900, 1160, 160, "#ffe0a0", 0.3 * lv); }
    // rude-glans
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = "rgba(255,255,255,.05)"; ctx.beginPath(); ctx.moveTo(100, 800); ctx.lineTo(260, 800); ctx.lineTo(60, 1300); ctx.lineTo(60, 1000); ctx.fill(); ctx.restore();
    ctx.restore();
    // kvinden set bagfra foran ruden (langt hår, creoler) – forgrund, glider lidt til side
    const wx = 250 - push * 160, wy = 1920;
    ctx.save(); ctx.translate(wx, wy);
    ctx.fillStyle = "#0c0a10";
    ctx.beginPath(); ctx.moveTo(-230, 0); ctx.quadraticCurveTo(-240, -380, -150, -470); ctx.quadraticCurveTo(-60, -520, 0, -520); ctx.quadraticCurveTo(60, -520, 150, -470); ctx.quadraticCurveTo(240, -380, 230, 0); ctx.fill(); // skuldre/ryg
    ctx.fillStyle = "#16101a"; ctx.beginPath(); ctx.ellipse(0, -640, 110, 130, 0, 0, 7); ctx.fill(); // hoved
    // langt hår med volumen
    ctx.fillStyle = "#1e1418"; ctx.beginPath(); ctx.moveTo(-120, -680); ctx.quadraticCurveTo(-170, -500, -150, -300); ctx.quadraticCurveTo(0, -250, 150, -300); ctx.quadraticCurveTo(170, -500, 120, -680); ctx.quadraticCurveTo(0, -800, -120, -680); ctx.fill();
    // hår-glans fra vinduet (rim light i højre kant + strå)
    ctx.strokeStyle = "rgba(232,150,110,.75)"; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(105, -730); ctx.quadraticCurveTo(165, -520, 145, -310); ctx.stroke();
    ctx.strokeStyle = "rgba(255,200,150,.35)"; ctx.lineWidth = 3;
    for (let i = 0; i < 7; i++) { ctx.beginPath(); ctx.moveTo(-60 + i * 25, -760 + Math.abs(i - 3) * 8); ctx.quadraticCurveTo(-90 + i * 32, -520, -110 + i * 40, -300); ctx.stroke(); }
    ctx.strokeStyle = "rgba(232,150,110,.6)"; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(150, -470); ctx.quadraticCurveTo(235, -380, 228, -40); ctx.stroke();
    // creole
    ctx.strokeStyle = "#e8c060"; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(-118, -590, 30, 0, 7); ctx.stroke();
    ctx.restore();
    vignette(ctx, 0.5);
  },
  top: (ctx, t) => {
    const push = ease(lin(t, 37.95, 42.7)); const z = 1 + push * 0.35;
    const P2 = (x: number, y: number): [number, number] => [540 + (x - 540) * z, 1200 + (y - 1200 + push * 80) * z];
    // glamour: guldstøv + blitz
    const g = lin(t, N_GLAM - 0.05, N_GLAM + 1.6);
    if (g > 0 && g < 1) { const r = rng(5); for (let i = 0; i < 90; i++) { const [x, y] = P2(200 + r() * 680, 900 + ((r() * 600 + g * 500) % 600)); ctx.fillStyle = `rgba(255,220,120,${(1 - g) * (0.4 + r() * 0.6)})`; ctx.beginPath(); ctx.arc(x, y, 2 + r() * 4, 0, 7); ctx.fill(); } }
    for (const [dt, x, y] of [[0, 120, 600], [0.18, 960, 520], [0.33, 300, 1700]] as [number, number, number][]) { const k = t - N_GLAM - dt; if (k > 0 && k < 0.4) glow(ctx, x, y, 500, "#ffffff", 0.8 * Math.exp(-k * 9)); }
    // bling: stjerneglimt på kæde og lås
    const b = t - N_BLING;
    if (b > -0.02) { const a = Math.exp(-Math.max(0, b) * 2.2); const [x1, y1] = P2(540, 1360); const [x2, y2] = P2(430, 1050); const [x3, y3] = P2(660, 1080); star(ctx, x1, y1, 90 * z, a); star(ctx, x2, y2, 60 * z, a * 0.8); star(ctx, x3, y3, 50 * z, a * 0.7); }
  },
};

export const VERSE1: Scene[] = [sceneJ, sceneK, sceneL, sceneM, sceneN];
void rain; void backOut; void P;
