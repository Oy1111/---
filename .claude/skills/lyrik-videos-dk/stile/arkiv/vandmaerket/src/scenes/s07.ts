import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, stamp, cl, eo, ease, pop, wob, view, bundle, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_KON = at(7, 'kontant'), T_OV = at(7, 'overvægt'), T_AM = at(7, 'amin'), T_JE = at(7, 'jensen');

export const s07: Scene = {
  id: 'vaegt', ...span(7, 7), serial: serial(6),
  cam: (lt, t) => { const c = noteCam(lt); const k = t > T_OV ? Math.exp(-(t - T_OV) * 8) : 0; return {...c, y: c.y + Math.sin((t - T_OV) * 40) * 8 * k}; },
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s07.start;
    const z = 1.02 + lt * 0.03;
    // bagvæg: teaterskilt med pærer (Amin Jensen)
    view(F, 0, WC.x, WC.y - 150, z, 0.5);
    S.fillStyle = lg(F, 0, 640, 0, 1700, [[0, 0.35], [1, 0.55]], 90, 1, 1); S.fillRect(-500, -400, 2080, 2160);
    const kA = pop(t, T_AM - 0.08, 0.25);
    const mx = 540, my = 735, mw = 760, mh = 150;
    poly(F, [[mx - mw / 2, my - mh / 2], [mx + mw / 2, my - mh / 2], [mx + mw / 2, my + mh / 2], [mx - mw / 2, my + mh / 2]], F.T(0.12 + kA * 0.75, 0), 3);
    for (let k = 0; k < 34; k++) {
      const per = 2 * (mw + mh), d = ((k / 34) * per + t * 160 * kA) % per;
      let x = 0, y = 0;
      if (d < mw) { x = mx - mw / 2 + d; y = my - mh / 2; } else if (d < mw + mh) { x = mx + mw / 2; y = my - mh / 2 + d - mw; } else if (d < 2 * mw + mh) { x = mx + mw / 2 - (d - mw - mh); y = my + mh / 2; } else { x = mx - mw / 2; y = my + mh / 2 - (d - 2 * mw - mh); }
      const on = kA > 0 && (k + Math.floor(t * 8)) % 3 !== 0;
      if (on) { foilGlow(F, x, y, 26, 0.5); foil(F, (c) => { c.beginPath(); c.arc(x, y, 8, 0, 7); c.fill(); }, t, x - 8, y - 8, x + 8, y + 8); }
      else { O.strokeStyle = INK; O.lineWidth = 1.4; O.beginPath(); O.arc(x, y, 8, 0, 7); O.stroke(); }
    }
    O.save(); O.globalAlpha = 0.25 + 0.75 * kA; label(F, 'I AFTEN', mx, my - 42, 26, {font: 'SMono'}); O.restore();
    if (kA > 0) {
      O.save(); O.globalAlpha = kA; label(F, 'AMIN', mx - 130, my + 18, 84, {font: 'Anton'}); O.restore();
      const kJ = pop(t, T_JE - 0.05, 0.2); O.save(); O.globalAlpha = kJ; label(F, 'JENSEN', mx + 150, my + 18, 84, {font: 'Anton', col: RED}); O.restore();
    }
    // gulv
    S.fillStyle = lg(F, 0, 1500, 0, 1720, [[0, 0.6], [1, 0.3]], 0); S.fillRect(-500, 1500, 2080, 1200);
    stroke(F, [[-500, 1500], [1580, 1500]], 2);
    // vægten: stor skive på en søjle + platform
    view(F, 1, WC.x, WC.y - 120, z, 1);
    const dx = 540, dy = 1060, R = 215;
    const sink = eo((t - T_OV) / 0.2) * 18;
    poly(F, [[dx - 30, dy + R], [dx + 30, dy + R], [dx + 36, 1440 + sink], [dx - 36, 1440 + sink]], lg(F, dx - 36, 0, dx + 36, 0, [[0, 0.6], [1, 0.2]], 90), 2.4);
    F.center(3, dx, dy);
    S.fillStyle = rg(F, dx - 60, dy - 60, 20, R + 40, [[0, 0.3], [1, 0.08]], 0, 2, 3); S.beginPath(); S.arc(dx, dy, R + 26, 0, 7); S.fill();
    S.fillStyle = rg(F, dx - 50, dy - 60, 10, R, [[0, 0.98], [1, 0.82]], 0); S.beginPath(); S.arc(dx, dy, R, 0, 7); S.fill();
    O.strokeStyle = INK; O.lineWidth = 3; O.beginPath(); O.arc(dx, dy, R + 26, 0, 7); O.stroke(); O.lineWidth = 2; O.beginPath(); O.arc(dx, dy, R, 0, 7); O.stroke();
    const a0 = Math.PI * 0.8, a1 = Math.PI * 2.2;
    // rød zone
    O.save(); O.strokeStyle = RED; O.lineWidth = 26; O.beginPath(); O.arc(dx, dy, R - 30, a1 - 0.55, a1); O.stroke(); O.restore();
    for (let k = 0; k <= 40; k++) {
      const a = a0 + (a1 - a0) * (k / 40), r0 = R - (k % 5 ? 14 : 30);
      stroke(F, [[dx + Math.cos(a) * r0, dy + Math.sin(a) * r0], [dx + Math.cos(a) * (R - 4), dy + Math.sin(a) * (R - 4)]], k % 5 ? 1.2 : 2.4);
      if (k % 10 === 0) label(F, String(k * 25), dx + Math.cos(a) * (R - 62), dy + Math.sin(a) * (R - 62), 26, {font: 'SMono'});
    }
    label(F, 'KG', dx, dy + 70, 30, {font: 'P900'});
    label(F, 'OVERVÆGT', dx + 95, dy + 128, 22, {font: 'SMono', col: RED, rot: -0.6});
    // nålen: svinger op på KONTANT, slår i bund på OVERVÆGT
    const k1 = eo((t - T_KON) / 0.5), k2 = eo((t - T_OV) / 0.22);
    const osc = t > T_OV ? Math.exp(-(t - T_OV) * 4) * Math.sin((t - T_OV) * 22) * 0.12 : 0;
    const na = a0 + (a1 - a0) * (0.45 * k1 + 0.6 * k2) + osc + wob(t, 2) * 0.01;
    O.save(); O.translate(dx, dy); O.rotate(na); O.fillStyle = RED; O.strokeStyle = INK; O.lineWidth = 1.5;
    O.beginPath(); O.moveTo(-30, -6); O.lineTo(R - 24, 0); O.lineTo(-30, 6); O.closePath(); O.fill(); O.stroke(); O.restore();
    O.fillStyle = INK; O.beginPath(); O.arc(dx, dy, 14, 0, 7); O.fill();
    // glasrevne på OVERVÆGT
    if (k2 > 0.5) { O.save(); O.strokeStyle = '#f2ecdc'; O.lineWidth = 2.2; O.globalAlpha = 0.9; for (const [ax, ay] of [[1, -0.4], [0.6, 0.7], [-0.2, 1], [0.9, 0.2]]) { O.beginPath(); O.moveTo(dx + 120, dy - 60); O.lineTo(dx + 120 + ax * 90, dy - 60 + ay * 90); O.stroke(); } O.restore(); }
    // platform + bundter der lander
    box(F, dx - 260, 1440 + sink, 520, 40, 30, -26, 0.7);
    const nb = 7;
    for (let k = 0; k < nb; k++) {
      const tk = T_KON - 0.05 + k * ((T_OV - T_KON + 0.1) / nb);
      const kk = pop(t, tk, 0.18); if (kk <= 0) continue;
      const col = k % 3, row = Math.floor(k / 3);
      const bx = dx - 230 + col * 150 + row * 30, by = 1440 + sink - 50 - row * 50 - (1 - kk) * 500;
      bundle(F, bx, by, 140, 50, 22, -20, 0.88);
    }
    // støv på OVERVÆGT
    if (t > T_OV) particles(F, 24, 4, t, [dx - 300, 1440, 600, 20], (x, y, k) => { const e = t - T_OV; S.fillStyle = F.T(0.85, 0, 3); S.beginPath(); S.arc(x + (x - dx) * e * 0.8, y - e * 120 * k, 8 + k * 14, 0, 7); S.fill(); });
  },
};
function box(F: F, x: number, y: number, w: number, h: number, dx: number, dy: number, lit: number) {
  poly(F, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], F.T(lit - 0.3, 0), 2);
  poly(F, [[x, y], [x + dx, y + dy], [x + w + dx, y + dy], [x + w, y]], F.T(lit, 0, 1, 1), 2);
  poly(F, [[x + w, y], [x + w + dx, y + dy], [x + w + dx, y + h + dy], [x + w, y + h]], F.T(lit - 0.45, 90), 2);
}
