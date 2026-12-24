import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, ease, pop, wob, view, WC} from '../engine/lib';
import {INK} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_SOL = at(10, 'soleklart'), T_KLAR = at(10, 'klar');

export function skyline(F: F, yb: number, seed: number, tone: number, lit: number, t: number) {
  const blocks = [[60, 120, 330], [190, 90, 250], [290, 150, 420], [450, 110, 300], [570, 140, 470], [720, 100, 280], [830, 160, 380], [980, 90, 240]];
  blocks.forEach(([x, w, h], i) => {
    poly(F, [[x, yb], [x, yb - h], [x + w, yb - h], [x + w, yb]], lg(F, x, 0, x + w, 0, [[0, tone + 0.08], [1, tone - 0.08]], 90), 2);
    for (let y = yb - h + 16, r = 0; y < yb - 14; y += 26, r++) for (let xx = x + 10, c = 0; xx < x + w - 14; xx += 22, c++) {
      const on = Math.sin((i * 31 + r * 7 + c * 13 + seed) * 12.9898) > 0.55 - lit;
      if (on && lit > 0) foil(F, (cc) => cc.fillRect(xx, y, 10, 13), t, xx, y, xx + 10, y + 13, Math.min(1, lit * 2));
      else { F.O.fillStyle = INK; F.O.globalAlpha = 0.75; F.O.fillRect(xx, y, 10, 13); F.O.globalAlpha = 1; }
    }
  });
}

export const s10: Scene = {
  id: 'sol', ...span(10, 10), serial: serial(9),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s10.start;
    const z = 1.0 + lt * 0.05;
    const kS = eo((t - T_SOL + 0.1) / 0.55);
    const sx = 540, sy = 1420 - kS * 420;
    view(F, 0, WC.x, WC.y, z, 0.4);
    F.center(0, sx, sy);
    S.fillStyle = rg(F, sx, sy, 60, 900, [[0, 0.95], [0.5, 0.75], [1, 0.45]], 0, 2, 0); S.fillRect(-500, -400, 2080, 2160);
    // stråler: kiler med skiftende skraveringsvinkel
    const rot = lt * 0.15;
    for (let k = 0; k < 24; k++) {
      const a0 = rot + (k / 24) * Math.PI * 2, a1 = a0 + Math.PI / 24;
      const L = 1300 * (0.4 + 0.6 * kS);
      poly(F, [[sx, sy], [sx + Math.cos(a0) * L, sy + Math.sin(a0) * L], [sx + Math.cos(a1) * L, sy + Math.sin(a1) * L]], F.T(0.55 + 0.25 * (1 - kS), ((a0 * 180) / Math.PI + 90) % 180), 0);
    }
    // solen (guld) med ring-kant
    foilGlow(F, sx, sy, 420, 0.5 * kS + 0.1);
    foil(F, (c) => { c.beginPath(); c.arc(sx, sy, 150, 0, 7); c.fill(); }, t, sx - 150, sy - 150, sx + 150, sy + 150);
    O.strokeStyle = INK; O.lineWidth = 3; O.beginPath(); O.arc(sx, sy, 150, 0, 7); O.stroke(); O.lineWidth = 1.2; O.beginPath(); O.arc(sx, sy, 166, 0, 7); O.stroke();
    // KLAR: stjerneglimt
    const kK = pop(t, T_KLAR - 0.05, 0.15);
    if (kK > 0) { const r = 120 * kK; foil(F, (c) => { c.beginPath(); for (let k = 0; k < 16; k++) { const a = (k / 16) * Math.PI * 2, rr = k % 2 ? r * 0.2 : r; c.lineTo(sx + 100 + Math.cos(a) * rr, sy - 100 + Math.sin(a) * rr); } c.closePath(); c.fill(); }, t, sx, sy - 200, sx + 200, sy); }
    // Vestegnens blokke foran
    view(F, 1, WC.x, WC.y, z, 1);
    skyline(F, 1500, 3, 0.2, kS * 0.25, t);
    S.fillStyle = lg(F, 0, 1500, 0, 1720, [[0, 0.3], [1, 0.1]], 0); S.fillRect(-500, 1500, 2080, 1200);
    stroke(F, [[0, 1500], [1080, 1500]], 2.4);
    // fugle
    for (let k = 0; k < 5; k++) { const bx = 200 + k * 140 + lt * 60, by = 900 + Math.sin(k * 2.3) * 60 + Math.sin(t * 3 + k) * 6, w = 18 + (k % 2) * 6, fl = Math.sin(t * 9 + k) * 6; stroke(F, [[bx - w, by - fl], [bx, by + 4], [bx + w, by - fl]], 2); }
  },
};
