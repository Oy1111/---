import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, ease, pop, wob, view, figure, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_SK = at(12, "skarpskytter'"), T_RAP = at(12, 'rapspytter'), T_KL = at(12, 'kloshold');

export const s12: Scene = {
  id: 'sigte', ...span(12, 12), serial: serial(11),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s12.start;
    const lock = eo((t - T_SK + 0.1) / 0.5);
    const zoom = 1 + eo((t - T_KL + 0.05) / 0.4) * 1.1;
    const aimX = 540 + (1 - lock) * 260 + wob(t, 0.8) * 6 * (1 - 0.6 * lock), aimY = 1150 + (1 - lock) * -180 + wob(t, 0.6, 2) * 5;
    // verdenen i kikkerten: scene med mikrofon
    view(F, 0, aimX, aimY, 1.05 * zoom, 0.6);
    S.fillStyle = lg(F, 0, 600, 0, 1700, [[0, 0.22], [1, 0.4]], 90, 1, 2); S.fillRect(-500, -400, 2080, 2300);
    light(F, 540, 900, 500, 0.35);
    for (let k = 0; k < 7; k++) figure(F, {x: 120 + k * 150, y: 1620, h: 260 + (k % 3) * 30, side: 0, hood: k % 2 === 0, cap: k % 2 === 1, tone: 0.08, rim: 0.6});
    view(F, 1, aimX, aimY, 1.05 * zoom, 1);
    const mx = 540, my = 1150;
    // stativ
    poly(F, [[mx - 6, my + 120], [mx + 6, my + 120], [mx + 8, 2300], [mx - 8, 2300]], lg(F, mx - 8, 0, mx + 8, 0, [[0, 0.7], [1, 0.2]], 90), 2);
    poly(F, [[mx - 18, my + 40], [mx + 18, my + 40], [mx + 12, my + 130], [mx - 12, my + 130]], F.T(0.2, 90), 2);
    // mikrofonhoved: gitter (ringmønster) med glans
    F.center(4, mx - 25, my - 30);
    S.fillStyle = rg(F, mx - 25, my - 30, 4, 110, [[0, 0.95], [0.5, 0.6], [1, 0.15]], 0, 2, 4); S.beginPath(); S.ellipse(mx, my, 70, 90, 0, 0, 7); S.fill();
    O.strokeStyle = INK; O.lineWidth = 2.6; O.beginPath(); O.ellipse(mx, my, 70, 90, 0, 0, 7); O.stroke();
    for (let k = -3; k <= 3; k++) { O.lineWidth = 1; O.beginPath(); O.ellipse(mx, my, Math.abs(k) * 10 + 0.1, 90, 0, 0, 7); O.stroke(); }
    poly(F, [[mx - 72, my + 10], [mx + 72, my + 10], [mx + 72, my + 30], [mx - 72, my + 30]], F.T(0.55, 0), 2);
    // RAPSPYTTER: lydringe + gnister (guld)
    if (t > T_RAP - 0.05) {
      for (let k = 0; k < 5; k++) { const e = ((t - T_RAP) * 1.8 + k / 5) % 1; O.save(); O.globalAlpha = 1 - e; O.strokeStyle = INK; O.lineWidth = 3; O.beginPath(); O.arc(mx, my, 100 + e * 360, 0, 7); O.stroke(); O.restore(); }
      particles(F, 22, 11, t, [0, 0, 1, 1], (fx, fy, k, i) => {
        const e = ((t - T_RAP) * (1.2 + k) + fx) % 1, a = fy * Math.PI * 2, r = 90 + e * 320;
        foil(F, (c) => { c.beginPath(); c.arc(mx + Math.cos(a) * r, my + Math.sin(a) * r, 5 * (1 - e) + 2, 0, 7); c.fill(); }, t, mx - 400, my - 400, mx + 400, my + 400, 1 - e);
      });
    }
  },
  // kikkertsigtet lægges oven på hele vinduet
  free: (F: F) => {
    const {t, O} = F;
    const lock = eo((t - T_SK + 0.1) / 0.5);
    const cx = 540, cy = 1174, R = 440;
    O.save();
    F.S.save(); F.S.beginPath(); F.S.rect(-700, -600, 2480, 3200); F.S.arc(cx, cy, R, 0, Math.PI * 2, true); F.S.fillStyle = F.T(0.03, 45); F.S.fill('evenodd'); F.S.restore();
    O.strokeStyle = INK; O.lineWidth = 10; O.beginPath(); O.arc(cx, cy, R, 0, 7); O.stroke();
    O.strokeStyle = 'rgba(10,18,15,0.9)'; O.lineWidth = 3;
    O.beginPath(); O.moveTo(cx - R, cy); O.lineTo(cx - 40, cy); O.moveTo(cx + 40, cy); O.lineTo(cx + R, cy); O.moveTo(cx, cy - R); O.lineTo(cx, cy - 40); O.moveTo(cx, cy + 40); O.lineTo(cx, cy + R); O.stroke();
    O.lineWidth = 9; O.beginPath(); O.moveTo(cx - R, cy); O.lineTo(cx - 220, cy); O.moveTo(cx + 220, cy); O.lineTo(cx + R, cy); O.moveTo(cx, cy + 220); O.lineTo(cx, cy + R); O.stroke();
    for (let k = 1; k < 8; k++) for (const sd of [-1, 1]) { O.beginPath(); O.arc(cx + sd * k * 26, cy, 3, 0, 7); O.arc(cx, cy + sd * k * 26, 3, 0, 7); O.fillStyle = 'rgba(10,18,15,0.9)'; O.fill(); }
    O.strokeStyle = `rgba(128,36,26,${0.4 + 0.6 * lock})`; O.lineWidth = 3; O.beginPath(); O.arc(cx, cy, 34, 0, 7); O.stroke();
    O.fillStyle = '#e9e1cb'; O.font = '22px SMono'; O.textAlign = 'left'; O.fillText(`AFSTAND ${Math.round(40 - 38 * eo((t - T_SK - 1.6) / 0.5))} M`, cx - 120, cy + R + 70);
    O.restore();
  },
};
