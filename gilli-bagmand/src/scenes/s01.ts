import type {Scene, F} from '../engine/frame';
import {view, lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, ease, eo, pop, wob, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_END = at(0, 'ender'), T_HAJ = at(1, 'hajtænder'), T_HOLD = at(1, "hold'"), T_G = at(1, 'G');
const VP = {x: 540, y: 990};
// vejens bredde ved dybde z (0 = horisont, 1 = forrest ved y=1708)
const roadY = (z: number) => VP.y + (1760 - VP.y) * z;
const roadX = (z: number, side: number) => VP.x + side * (20 + 430 * z);

export const s01: Scene = {
  id: 'vej', ...span(0, 1), serial: serial(0),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const drive = t < T_END ? t : T_END + eo((t - T_END) / 0.5) * 0.25; // kører, bremser på ENDER
    const brake = t > T_END ? Math.exp(-(t - T_END) * 6) * Math.sin((t - T_END) * 30) * 6 : 0;
    const z = 1 + Math.min(drive, 0.8) * 0.06 + Math.max(0, t - T_HOLD) * 0.03;
    const cy = WC.y + 30 + Math.max(0, t - T_HOLD) * 18 + brake;
    // --- himmel (fjernt lag)
    view(F, 0, WC.x, cy, z, 0.25);
    S.fillStyle = lg(F, 0, 640, 0, VP.y + 10, [[0, 0.93], [0.7, 0.8], [1, 0.7]], 0); S.fillRect(-500, -400, 2080, VP.y + 410);
    light(F, 700, VP.y - 40, 260, 0.35);
    // skystriber (guilloche-bølger)
    for (const [x, y, w, tn] of [[120, 720, 420, 0.72], [560, 770, 380, 0.76], [300, 850, 520, 0.8], [760, 690, 300, 0.78]]) {
      S.fillStyle = F.T(tn, 0, 1, 4); S.beginPath(); S.ellipse(x + w / 2 + Math.sin(t * 0.2) * 10, y, w / 2, 18, 0, 0, 7); S.fill();
    }
    // lav sol i guldfolie
    F.center(1, 330, VP.y);
    S.fillStyle = rg(F, 330, VP.y, 60, 330, [[0, 0.95], [1, 0.82]], 0, 2, 1); S.beginPath(); S.arc(330, VP.y, 330, Math.PI, 0); S.fill();
    foilGlow(F, 330, VP.y - 10, 200, 0.35);
    foil(F, (c) => { c.beginPath(); c.arc(330, VP.y, 58, Math.PI, 0); c.fill(); }, t, 270, VP.y - 60, 390, VP.y);
    stroke(F, [[272, VP.y], [388, VP.y]], 1.5);
    O.save(); O.strokeStyle = INK; O.lineWidth = 1.6; O.beginPath(); O.arc(330, VP.y, 58, Math.PI, 0); O.stroke(); O.restore();
    // horisont: fjerne blokke (Vestegnen) + træer
    view(F, 1, WC.x, cy, z, 0.5);
    for (const [x, w, h] of [[640, 60, 120], [712, 46, 92], [770, 70, 140], [860, 40, 70], [150, 50, 60]]) {
      poly(F, [[x, VP.y], [x, VP.y - h], [x + w, VP.y - h], [x + w, VP.y]], lg(F, x, 0, x + w, 0, [[0, 0.62], [1, 0.48]], 90), 1.4);
      O.save(); O.fillStyle = INK; O.globalAlpha = 0.6;
      for (let yy = VP.y - h + 8; yy < VP.y - 6; yy += 12) for (let xx = x + 6; xx < x + w - 6; xx += 10) O.fillRect(xx, yy, 4, 5);
      O.restore();
    }
    particles(F, 26, 3, t, [60, VP.y - 30, 520, 10], (x, y, k) => {
      S.fillStyle = F.T(0.32 + k * 0.1, 30, 3); S.beginPath(); S.ellipse(x, VP.y - 12 - k * 14, 14 + k * 12, 12 + k * 10, 0, 0, 7); S.fill();
    });
    // marker
    view(F, 2, WC.x, cy, z, 1);
    poly(F, [[-500, VP.y], [VP.x, VP.y], [VP.x, 2400], [-500, 2400]], lg(F, 0, VP.y, 0, 1500, [[0, 0.66], [1, 0.34]], 172), 0);
    poly(F, [[1580, VP.y], [VP.x, VP.y], [VP.x, 2400], [1580, 2400]], lg(F, 0, VP.y, 0, 1500, [[0, 0.64], [1, 0.32]], 8), 0);
    poly(F, [[-500, 1300], [roadX(0.4, -1) - 60, 1300], [roadX(1.7, -1) - 200, roadY(1.7)], [-500, roadY(1.7)]], F.T(0.38, 100), 0);
    poly(F, [[1580, 1300], [roadX(0.4, 1) + 60, 1300], [roadX(1.7, 1) + 200, roadY(1.7)], [1580, roadY(1.7)]], F.T(0.36, 80), 0);
    // markfurer (kontur)
    for (let k = 1; k < 9; k++) {
      const yy = VP.y + Math.pow(k / 9, 2) * 330;
      stroke(F, [[-500, yy + 80 * (k / 9)], [VP.x - 30 - k * 10, yy]], 0.9);
      stroke(F, [[1580, yy + 80 * (k / 9)], [VP.x + 30 + k * 10, yy]], 0.9);
    }
    // vejen
    const road: number[][] = [[roadX(0, -1), VP.y], [roadX(0, 1), VP.y], [roadX(1.7, 1), roadY(1.7)], [roadX(1.7, -1), roadY(1.7)]];
    poly(F, road, lg(F, 0, VP.y, 0, 1900, [[0, 0.6], [1, 0.16]], 0), 2);
    // kantstriber + midterstriber der kører mod kameraet
    for (const sd of [-1, 1]) stroke(F, [[roadX(0, sd) - sd * 3, VP.y], [roadX(1.7, sd) - sd * 44, roadY(1.7)]], 3, '#ece6d3');
    for (let k = 0; k < 18; k++) {
      const zz = ((k / 18 + drive * 0.55) % 1);
      const z0 = Math.pow(zz, 2.2) * 1.7, z1 = Math.pow(Math.min(1, zz + 0.03), 2.2) * 1.7;
      const w0 = 2 + 9 * z0, w1 = 2 + 9 * z1;
      const p = [[VP.x - w0, roadY(z0)], [VP.x + w0, roadY(z0)], [VP.x + w1, roadY(z1)], [VP.x - w1, roadY(z1)]];
      poly(F, p, F.T(1, 0), 0);
      stroke(F, p, 1, INK, true);
    }
    // telefonpæle langs højre side
    for (let k = 0; k < 6; k++) {
      const zz = ((k / 6 + drive * 0.55) % 1), zp = Math.pow(zz, 2.2);
      const x = roadX(zp, 1) + 30 + 140 * zp, yb = roadY(zp), h = 30 + 520 * zp;
      if (yb > 2000) continue;
      poly(F, [[x - 1 - 4 * zp, yb], [x - 1 - 4 * zp, yb - h], [x + 1 + 4 * zp, yb - h], [x + 1 + 4 * zp, yb]], F.T(0.15, 90), 1);
      stroke(F, [[x - 8 - 40 * zp, yb - h * 0.92], [x + 8 + 40 * zp, yb - h * 0.92]], 1 + 2 * zp);
    }
    // ledninger
    stroke(F, [[roadX(0, 1) + 30, VP.y - 30], [1580, 600]], 1);
    // --- ENDER: bom + "BLIND VEJ"-skilt
    const kE = pop(t, T_END - 0.05, 0.3);
    if (kE > 0) {
      const zb = 0.36, yb = roadY(zb), x0 = roadX(zb, -1) - 10, x1 = roadX(zb, 1) + 10;
      const lift = t > T_HOLD ? eo((t - T_HOLD) / 0.6) * 0 : 0;
      const ang = (1 - kE) * -1.2 + lift;
      O.save(); S.save();
      for (const c of [O, S]) { c.translate(x0, yb - 70); c.rotate(ang); }
      const L0 = x1 - x0;
      poly(F, [[0, -9], [L0, -9], [L0, 9], [0, 9]], F.T(1, 0), 2);
      for (let k = 0; k < 7; k++) { O.fillStyle = RED; O.fillRect(k * (L0 / 7) + 4, -7, L0 / 14, 14); }
      O.restore(); S.restore();
      poly(F, [[x0 - 8, yb], [x0 - 8, yb - 82], [x0 + 8, yb - 82], [x0 + 8, yb]], F.T(0.2, 90), 1.6);
      // skiltet
      const sx = roadX(0.62, 1) + 70, sy = roadY(0.62), sh = 360 * back2(kE);
      poly(F, [[sx - 5, sy], [sx - 5, sy - sh], [sx + 5, sy - sh], [sx + 5, sy]], lg(F, sx - 5, 0, sx + 5, 0, [[0, 0.55], [1, 0.2]], 90), 1.6);
      const bw = 150, by = sy - sh - bw;
      poly(F, [[sx - bw / 2, by], [sx + bw / 2, by], [sx + bw / 2, by + bw], [sx - bw / 2, by + bw]], lg(F, sx - 75, by, sx + 75, by + bw, [[0, 0.5], [1, 0.25]], 45), 3);
      poly(F, [[sx - 14, by + 45], [sx + 14, by + 45], [sx + 14, by + bw - 18], [sx - 14, by + bw - 18]], F.T(1, 0), 1.5);
      O.fillStyle = RED; O.fillRect(sx - 48, by + 22, 96, 26); O.strokeStyle = INK; O.lineWidth = 1.5; O.strokeRect(sx - 48, by + 22, 96, 26);
      label(F, 'BLIND VEJ', sx, by + bw + 26, 30, {font: 'SMono', col: INK});
      shade(F, (c) => { c.beginPath(); c.ellipse(sx + 40, sy + 4, 60, 8, 0, 0, 7); c.fill(); }, 0.4);
    }
    // --- HAJTÆNDER: vigepligt-trekanter males én for én, hajfinne skærer igennem
    const zt = 0.78, yt = roadY(zt), xl = roadX(zt, -1) + 30, xr = roadX(zt, 1) - 30;
    const N = 8, tw = (xr - xl) / N;
    for (let k = 0; k < N; k++) {
      const tk = T_HOLD + 0.05 + k * ((T_G + 0.25 - T_HOLD) / N);
      const kk = pop(t, tk, 0.15);
      if (kk <= 0) continue;
      const x = xl + k * tw + tw * 0.08, w = tw * 0.84;
      const bump = t > T_HAJ ? 1 + 0.35 * Math.exp(-(t - T_HAJ) * 5) * Math.abs(Math.sin((t - T_HAJ) * 14 + k)) : 1;
      const tri = [[x, yt - 40], [x + w, yt - 40], [x + w / 2, yt - 40 + 74 * kk * bump]];
      poly(F, tri, F.T(0.97, 0), 1.6);
    }
    const kF = (t - (T_HAJ - 0.55)) / 1.3;
    if (kF > 0 && kF < 1.4) {
      const fx = lerp2(xl - 140, xr + 200, kF * 0.75 + eo(kF) * 0.25), fy = yt - 8;
      const fh = 230 * Math.sin(Math.min(1, kF) * Math.PI * 0.5) * (kF > 1 ? Math.max(0, 1 - (kF - 1) * 2.5) : 1);
      // kølvand: bølgelinjer bag finnen
      S.fillStyle = F.T(0.22, 0, 1, 6); S.beginPath(); S.ellipse(fx - 90, fy + 6, 140, 16, 0, 0, 7); S.fill();
      const fin = (c: CanvasRenderingContext2D) => { c.beginPath(); c.moveTo(fx - 80, fy); c.quadraticCurveTo(fx - 30, fy - fh * 0.85, fx + 34, fy - fh); c.quadraticCurveTo(fx + 8, fy - fh * 0.45, fx + 38, fy); c.closePath(); };
      S.fillStyle = lg(F, fx - 80, 0, fx + 40, 0, [[0, 0.42], [0.55, 0.12], [1, 0.04]], 70); fin(S); S.fill();
      O.strokeStyle = INK; O.lineWidth = 2.6; fin(O); O.stroke();
      stroke(F, [[fx - 160, fy + 2], [fx - 60, fy - 4], [fx + 40, fy + 2]], 2);
      particles(F, 18, 9, t, [fx - 40, fy - 30, 120, 30], (x, y, k) => { S.fillStyle = F.T(0.9, 0); S.beginPath(); S.arc(x, y - k * 40 * kF, 3 + k * 4, 0, 7); S.fill(); O.strokeStyle = INK; O.lineWidth = 1; O.beginPath(); O.arc(x, y - k * 40 * kF, 3 + k * 4, 0, 7); O.stroke(); });
    }
    // forgrund: sløret græs i hjørnerne (nært lag)
    view(F, 3, WC.x, cy, z, 1.5);
    for (const [x0, sd] of [[-30, 1], [1110, -1]]) {
      for (let k = 0; k < 16; k++) {
        const bx = x0 + sd * (k * 9), h = 90 + ((k * 37) % 60);
        const sway = wob(t, 0.3, k) * 6;
        stroke(F, [[bx, 1960], [bx + sd * 6 + sway, 1960 - h * 0.5], [bx + sd * 14 + sway * 1.6, 1960 - h]], 2.2);
      }
    }
  },
};
function back2(x: number) { x = cl(x); const c = 2.2; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); }
function lerp2(a: number, b: number, k: number) { return a + (b - a) * k; }
