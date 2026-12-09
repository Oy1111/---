// CHICAGENHAGEN – motor. renderAt(ctx, t) tegner billede t (sekunder i videoen) på en 1080x1920-ctx.
import { W, H, PAL, clamp, lin, mix, ease, easeOut, easeIn } from "./lib.js";
import { loadAll } from "./assets.js";
import { NW, NH, buildFront, L } from "./note.js";
import { buildBack } from "./back.js";
import { holoStrip, serial, frieze, vignette, denomOne } from "./frontfx.js";
import * as FX from "./frontfx2.js";
import * as BFX from "./backfx.js";
import { drawLine } from "./captions.js";
import { LINES, SONG_OFFSET, TOTAL } from "./timeline.js";

export { TOTAL, SONG_OFFSET };
const S = {};

// ord-opslag: tidspunkt for ord nr. k (eller tekst) i linje li
export function at(li, k) {
  const l = LINES[li];
  if (typeof k === "number") return l.words[k].t;
  const i = l.words.findIndex((w) => w.w.toLowerCase().replace(/[^a-zæøåé'-]/g, "").startsWith(k.toLowerCase()));
  if (i < 0) throw new Error(`ord "${k}" ikke i linje ${li}`);
  return l.words[i].t;
}
const LS = (li) => LINES[li].from;
const CTX = { at, LS, LINES };

export async function init(url) {
  S.imgs = await loadAll(url);
  S.front = buildFront(S.imgs);
  S.back = buildBack(S.imgs);
  S.fake = FX.buildFake(S.front);
  S.uv = FX.buildUV(S.imgs);
}

// ---------- kamera ----------
function applyCam(ctx, c) {
  ctx.translate(W / 2, H / 2);
  ctx.rotate(c.r || 0);
  ctx.scale(c.z, c.z);
  ctx.translate(-c.x, -c.y);
}
// nøgle-baner: [[t, {x,y,z,r}], ...] – ease mellem nøglerne (lin: 1 = lineær drift); z interpoleres logaritmisk
function track(t, keys) {
  if (t <= keys[0][0]) return { ...keys[0][1] };
  for (let i = 0; i < keys.length - 1; i++) {
    const [t0, a] = keys[i], [t1, b] = keys[i + 1];
    if (t <= t1) {
      const k = b.lin ? lin(t, t0, t1) : ease(lin(t, t0, t1));
      return { x: mix(a.x, b.x, k), y: mix(a.y, b.y, k), z: Math.exp(mix(Math.log(a.z), Math.log(b.z), k)), r: mix(a.r || 0, b.r || 0, k) };
    }
  }
  return { ...keys[keys.length - 1][1] };
}
const FULL = { x: 500, y: 1075, z: 0.8, r: 0 };

function camFront(t) {
  return track(t, [
    [0, { x: 300, y: 560, z: 5.2, r: -0.05 }],
    [0.9, { x: 312, y: 572, z: 4.6, r: -0.04, lin: 1 }],
    [1.45, { x: 500, y: 1075, z: 0.78, r: 0.035 }],
    [LS(1) + 0.05, { x: 500, y: 1080, z: 0.82, r: 0.02, lin: 1 }],
    [LS(1) + 0.45, { x: 400, y: 1676, z: 4.2, r: 0 }],
    [LS(2) - 0.05, { x: 600, y: 1678, z: 4.4, r: 0.01, lin: 1 }],
    [LS(2) + 0.35, { x: 380, y: 1726, z: 3.7, r: 0 }],
    [LS(3) - 0.05, { x: 600, y: 1728, z: 3.9, r: 0, lin: 1 }],
    [LS(3) + 0.42, { x: 232, y: 1880, z: 3.0, r: -0.01 }],
    [LS(4) - 0.05, { x: 222, y: 1886, z: 3.45, r: 0.01, lin: 1 }],
    [LS(4) + 0.35, { x: 545, y: 1885, z: 3.0, r: 0 }],
    [LS(5) - 0.05, { x: 545, y: 1890, z: 3.25, r: 0, lin: 1 }],
    [LS(5) + 0.33, { x: 815, y: 1945, z: 2.7, r: 0.0 }],
    [LS(6) - 0.05, { x: 805, y: 1950, z: 3.05, r: 0, lin: 1 }],
    [LS(6) + 0.3, { x: 500, y: 1090, z: 0.84, r: -0.02 }],
    [12.4, { x: 500, y: 1075, z: 0.8, r: 0, lin: 1 }],
  ]);
}

// ---------- baggrund ----------
function desk(ctx, t, dim = 0) {
  const g = ctx.createRadialGradient(W * 0.35, H * 0.28, 100, W * 0.5, H * 0.55, H * 0.95);
  g.addColorStop(0, PAL.desk2); g.addColorStop(1, PAL.desk);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (dim) { ctx.fillStyle = `rgba(0,0,0,${dim})`; ctx.fillRect(0, 0, W, H); }
}

function noteShadow(ctx, cam) {
  ctx.save(); ctx.shadowColor = "rgba(0,0,0,0.6)"; ctx.shadowBlur = 50 * cam.z; ctx.shadowOffsetY = 22 * cam.z; ctx.shadowOffsetX = 12 * cam.z;
  ctx.fillStyle = PAL.paper; ctx.fillRect(6, 6, NW - 12, NH - 12); ctx.restore();
}

// ---------- forside ----------
const H3 = 40.95; // hook 3 = hook 2 + H3 (sang-tid)
function frontFX(x, t) {
  holoStrip(x, t * 0.22 + 0.1);
  const tl = t > 30 ? t - H3 : t; // hook 3 gentager hook 2's hændelser
  // serienumre: rul til 000001 på "ÉT"
  const roll = t > 30 ? 1 : lin(t, at(5, "ét") - 0.35, at(5, "ét") + 0.25);
  serial(x, L.serialA, roll);
  serial(x, L.serialB, roll);
  // frise: tog + løbere
  const k1 = lin(tl, LS(1), LS(2));
  const fast = lin(tl, at(1, "følg"), at(1, "følg") + 0.8);
  frieze(x, t, { train: 0.22 + k1 * 0.35 + easeIn(fast) * 0.6, runners: 5, lag: fast * 2 });
  // vignet: flaske hælder op / i
  const tilt = ease(lin(tl, at(4, "op") - 0.25, at(4, "op") + 0.2)) * 0.45 + ease(lin(tl, at(4, "hælder") + 0.5, at(4, "i"))) * 0.55;
  const back = lin(tl, LS(5) + 0.8, LS(5) + 1.5);
  const pour = lin(tl, at(4, "i") - 0.15, at(4, "i") + 0.05) * (1 - lin(tl, LS(5) + 0.7, LS(5) + 1.0));
  const fill = tl > at(4, "i") - 0.1 ? lin(tl, at(4, "i") - 0.05, LS(5) + 0.9) * 0.85 + 0.05 : 0.05;
  vignette(x, t, { tilt: tilt * (1 - back), pour, fill, glow: pour });
  // pålydende "1"
  const kOne = lin(tl, at(5, "nummer") - 0.05, at(5, "ét") + 0.5);
  const spin = tl > at(5, "nummer") - 0.05 ? easeOut(lin(tl, at(5, "nummer") - 0.05, at(5, "ét") + 1.2)) * Math.PI * 1.5 : 0;
  denomOne(x, t, kOne, spin);
  // lup over mikroteksten
  FX.loupe(x, t, LS(2), LINES[2].to, at(2, "gang"));
  // stol i vandmærket (modlys)
  FX.watermarkChair(x, t, wmLight(t));
}
// UV-pass: tog/løbere og den tomme stol er trykt med selvlysende blæk
function uvGlow(x, t, k) {
  const tl = t - H3;
  const k1 = lin(tl, LS(1), LS(2));
  const fast = lin(tl, at(1, "følg"), at(1, "følg") + 0.8);
  x.save(); x.globalAlpha = k;
  frieze(x, t, { train: 0.22 + k1 * 0.35 + easeIn(fast) * 0.6, runners: 5, lag: fast * 2, glow: "#7df9ff" });
  x.restore();
  const ch = lin(t, LS(27) - 0.2, at(27, "aldrig") + 0.05) * (1 - lin(t, LS(28) + 0.05, LS(28) + 0.4));
  FX.watermarkChair(x, t, ch * k, "#d8ff6a");
}
function wmLight(t) {
  const a = lin(t, LS(3) + 0.1, at(3, "aldrig") + 0.05) * (1 - lin(t, LS(4) + 0.05, LS(4) + 0.4));
  const b = lin(t, LS(27) + 0.1, at(27, "aldrig") + 0.05) * (1 - lin(t, LS(28) + 0.05, LS(28) + 0.4));
  return Math.max(a, b);
}

function drawFront(ctx, t, cam, o = {}) {
  ctx.save();
  applyCam(ctx, cam);
  if (o.flipX !== undefined) { ctx.translate(NW / 2, NH / 2); ctx.scale(o.flipX, 1); ctx.translate(-NW / 2, -NH / 2); }
  noteShadow(ctx, cam);
  ctx.imageSmoothingQuality = "high";
  ctx.drawImage(S.front, 0, 0, NW, NH);
  frontFX(ctx, t);
  const wl = wmLight(t);
  if (wl > 0) FX.backlight(ctx, wl, t);
  if (o.uv > 0) {
    FX.uvOverlay(ctx, S.uv, o.uv, t, { gang: lin(t, at(26, "gang") - 0.1, at(26, "gang") + 0.3) * (1 - lin(t, LS(27) - 0.1, LS(27) + 0.4)) });
    uvGlow(ctx, t, o.uv);
  }
  if (t > LS(6) - 0.4 && t < LS(7) + 0.2) FX.fakeNote(ctx, S.fake, t, { tin: LS(6) - 0.3, tstamp: at(6, "sympati"), tout: at(6, "enemies") });
  ctx.restore();
}

// ---------- bagside ----------
function camBack(t) {
  return track(t, [
    [12.5, { x: 500, y: 1075, z: 0.8, r: 0 }],
    [13.25, { x: 640, y: 770, z: 1.85, r: 0.0 }],
    [LS(8) - 0.05, { x: 610, y: 765, z: 1.95, r: 0, lin: 1 }],
    [LS(8) + 0.5, { x: 520, y: 700, z: 1.75, r: 0 }],
    [LS(9) - 0.1, { x: 330, y: 690, z: 1.85, r: 0, lin: 1 }],
    [LS(9) + 0.35, { x: 450, y: 575, z: 2.0, r: 0 }],
    [LS(10) - 0.05, { x: 450, y: 545, z: 2.3, r: 0, lin: 1 }],
    [LINES[10].to, { x: 450, y: 448, z: 6.2, r: 0.02 }],
    [LS(11) + 0.4, FULL],
    [LS(12) - 0.05, { x: 500, y: 1075, z: 0.84, r: 0, lin: 1 }],
    [LS(12) + 0.35, { x: 330, y: 1185, z: 1.95, r: 0 }],
    [LS(13) - 0.05, { x: 360, y: 1185, z: 2.1, r: 0, lin: 1 }],
    [LS(13) + 0.35, { x: 770, y: 1190, z: 2.35, r: 0 }],
    [LS(14) - 0.05, { x: 770, y: 1180, z: 2.6, r: 0, lin: 1 }],
    [LS(14) + 0.35, { x: 500, y: 1505, z: 1.2, r: 0 }],
    [LS(15) - 0.05, { x: 500, y: 1505, z: 1.26, r: 0, lin: 1 }],
    [LS(15) + 0.3, { x: 663, y: 1510, z: 2.3, r: 0 }],
    [LS(16) - 0.05, { x: 663, y: 1510, z: 2.5, r: 0, lin: 1 }],
    [LS(16) + 0.4, { x: 260, y: 1880, z: 1.5, r: -0.03 }],
    [LS(18) - 0.05, { x: 250, y: 1890, z: 1.7, r: -0.02, lin: 1 }],
    [LS(18) + 0.45, { x: 365, y: 1815, z: 1.85, r: 0 }],
    [LS(19) - 0.05, { x: 365, y: 1815, z: 1.95, r: 0, lin: 1 }],
    [LS(19) + 0.4, { x: 330, y: 1790, z: 2.3, r: 0 }],
    [LS(20) - 0.05, { x: 345, y: 1780, z: 2.5, r: 0, lin: 1 }],
    [LS(20) + 0.4, { x: 470, y: 1730, z: 3.0, r: 0 }],
    [LS(21) - 0.05, { x: 480, y: 1725, z: 3.3, r: 0, lin: 1 }],
    [LS(21) + 0.4, { x: 430, y: 1760, z: 2.6, r: 0 }],
    [LS(22) - 0.05, { x: 440, y: 1750, z: 2.9, r: 0, lin: 1 }],
    [LS(22) + 0.4, { x: 800, y: 1810, z: 2.5, r: 0 }],
    [LS(23) - 0.05, { x: 800, y: 1800, z: 2.65, r: 0, lin: 1 }],
    [41.3, { x: 800, y: 1760, z: 3.2, r: 0.02, lin: 1 }],
  ]);
}

function drawBack(ctx, t, cam, o = {}) {
  ctx.save();
  applyCam(ctx, cam);
  if (o.flipX !== undefined) { ctx.translate(NW / 2, NH / 2); ctx.scale(o.flipX, 1); ctx.translate(-NW / 2, -NH / 2); }
  noteShadow(ctx, cam);
  ctx.imageSmoothingQuality = "high";
  ctx.drawImage(S.back.canvas, 0, 0, NW, NH);
  BFX.all(ctx, t, S.back, CTX);
  ctx.restore();
}

function camHook3(t) {
  return track(t, [
    [41.3, { x: 500, y: 1075, z: 0.95, r: -0.03 }],
    [LS(24) + 0.9, { x: 500, y: 1075, z: 0.74, r: 0.02 }],
    [LS(25) - 0.05, { x: 500, y: 1075, z: 0.76, r: 0.02, lin: 1 }],
    [LS(25) + 0.4, { x: 400, y: 1676, z: 4.0, r: 0 }],
    [LS(26) - 0.05, { x: 600, y: 1678, z: 4.2, r: 0, lin: 1 }],
    [LS(26) + 0.4, { x: 500, y: 1500, z: 1.15, r: 0 }],
    [LS(27) - 0.05, { x: 500, y: 1520, z: 1.25, r: 0, lin: 1 }],
    [LS(27) + 0.4, { x: 232, y: 1880, z: 3.0, r: 0 }],
    [LS(28) - 0.05, { x: 222, y: 1886, z: 3.4, r: 0, lin: 1 }],
    [LS(28) + 0.35, { x: 545, y: 1885, z: 3.0, r: 0 }],
    [LS(29) - 0.05, { x: 545, y: 1890, z: 3.2, r: 0, lin: 1 }],
    [LS(29) + 0.9, { x: 500, y: 1180, z: 0.5, r: -0.06 }],
    [55, { x: 500, y: 1200, z: 0.47, r: -0.07, lin: 1 }],
  ]);
}

const FLIP0 = 12.3, FLIP1 = 12.85;

function captions(ctx, t) {
  for (const l of LINES) {
    if (t < l.from - 0.2 || t > l.to + 0.2) continue;
    const uv = l.id >= 24 && l.id <= 27;
    drawLine(ctx, t, l, { mode: uv ? "uv" : l.id === 5 || l.id === 29 ? "gold" : "ink", cy: 380 });
  }
}

export function renderAt(ctx, t) {
  ctx.save();
  if (t < FLIP0) {
    desk(ctx, t);
    drawFront(ctx, t, camFront(t));
  } else if (t < FLIP1) {
    desk(ctx, t);
    const k = ease(lin(t, FLIP0, FLIP1));
    const ang = k * Math.PI, c = Math.cos(ang);
    const cam = { x: 500, y: 1075, z: 0.8 * (1 - 0.12 * Math.sin(ang)), r: 0.05 * Math.sin(ang) };
    if (c > 0) drawFront(ctx, t, cam, { flipX: Math.max(0.02, c) });
    else drawBack(ctx, t, cam, { flipX: Math.max(0.02, -c) });
  } else if (t < 41.3) {
    desk(ctx, t);
    drawBack(ctx, t, camBack(t));
    BFX.screenFX(ctx, t, CTX);
  } else {
    const uvK = lin(t, 41.25, 41.5) * (1 - lin(t, at(28, "op") - 0.1, at(28, "i") + 0.1));
    desk(ctx, t, uvK * 0.6);
    const cam = camHook3(t);
    if (t > LS(29) - 0.2) FX.outroStack(ctx, S.front, t, cam, { tin: LS(29) - 0.1 });
    drawFront(ctx, t, cam, { uv: uvK });
    if (t > LS(29) - 0.2) FX.outroBand(ctx, t, cam, { tin: LS(29) + 0.25, tstamp: at(30, "sympati") });
    BFX.smokeOut(ctx, t);
  }
  ctx.restore();
  captions(ctx, t);
  if (t > LS(30) + 0.3) FX.outroCTA(ctx, t, LS(30) + 0.45);
  FX.grain(ctx, t);
}
