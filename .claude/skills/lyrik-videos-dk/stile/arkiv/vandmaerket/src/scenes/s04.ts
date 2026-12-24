import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, stamp, cl, eo, pop, wob, carSide, bundle, view, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_F = at(4, 'f*ck'), T_BI = at(4, 'bimmer'), T_BE = at(4, 'benz'), T_BT = at(4, 'bentley'), T_VIL = at(4, 'vil');
const T_PE = at(4, "peng'"), T_PA = at(4, 'para'), T_FL = at(4, 'flous');

export const s04: Scene = {
  id: 'biler', ...span(4, 4), serial: serial(3),
  cam: (lt, t) => { const c = noteCam(lt); const k = Math.exp(-Math.max(0, t - T_F) * 7) * (t > T_F ? 1 : 0); return {...c, s: c.s + k * 0.03}; },
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s04.start;
    const z = 1.0 + lt * 0.03;
    const on = pop(t, T_F - 0.05, 0.15);
    // showroom: væg + gulv
    view(F, 0, WC.x, WC.y, z, 0.4);
    S.fillStyle = lg(F, 0, 640, 0, 1150, [[0, 0.3 + on * 0.25], [1, 0.45 + on * 0.25]], 0); S.fillRect(-500, -400, 2080, 1560);
    S.fillStyle = lg(F, 0, 1150, 0, 1720, [[0, 0.75], [1, 0.4]], 90); S.fillRect(-500, 1150, 2080, 1550);
    stroke(F, [[0, 1150], [1080, 1150]], 2.2);
    // fliser i perspektiv
    for (let k = -8; k <= 8; k++) stroke(F, [[540 + k * 70, 1150], [540 + k * 70 + k * 190 * 1.9, 2300]], 1);
    for (const y of [1200, 1280, 1390, 1540]) stroke(F, [[0, y], [1080, y]], 1);
    // loftlamper (guld) med lyskegler
    view(F, 1, WC.x, WC.y, z, 0.7);
    for (const [x, d] of [[220, 0], [540, 0.06], [860, 0.12]]) {
      const k = pop(t, T_F - 0.05 + d, 0.12);
      stroke(F, [[x, 600], [x, 700]], 1.6);
      if (k > 0) {
        S.save(); S.globalCompositeOperation = 'screen';
        const g = S.createLinearGradient(0, 720, 0, 1500); g.addColorStop(0, `rgb(${Math.round(110 * k)},0,0)`); g.addColorStop(1, 'rgb(0,0,0)');
        S.fillStyle = g; S.beginPath(); S.moveTo(x - 40, 720); S.lineTo(x + 40, 720); S.lineTo(x + 230, 1500); S.lineTo(x - 230, 1500); S.closePath(); S.fill(); S.restore();
        foilGlow(F, x, 715, 120, 0.4 * k);
      }
      poly(F, [[x - 60, 720], [x - 30, 696], [x + 30, 696], [x + 60, 720]], F.T(0.2, 0), 2);
      foil(F, (c) => { c.beginPath(); c.ellipse(x, 721, 58, 9, 0, 0, 7); c.globalAlpha = 0.3 + 0.7 * k; c.fill(); }, t, x - 60, 712, x + 60, 730);
    }
    // tre biler, kører ind på navnene
    view(F, 2, WC.x, WC.y, z, 1);
    const cars = [[T_BI, 'BIMMER', 985, 0.42, 430], [T_BE, 'BENZ', 1215, 0.5, 500], [T_BT, 'BENTLEY', 1455, 0.38, 580]] as const;
    cars.forEach(([tc, name, y, tone, w], i) => {
      const k = pop(t, tc - 0.12, 0.35); if (k <= 0) return;
      const x = 540 - w / 2 + (1 - k) * (i % 2 ? -900 : 900);
      carSide(F, x, y, w, tone, 0);
      // reflektion på gulvet
      shade(F, (c) => { c.beginPath(); c.ellipse(x + w / 2, y + 12, w * 0.5, 10, 0, 0, 7); c.fill(); }, 0.25);
      // navneskilt
      const ky = pop(t, tc, 0.2);
      poly(F, [[x + w / 2 - 95, y - w * 0.42 - 54], [x + w / 2 + 95, y - w * 0.42 - 54], [x + w / 2 + 95, y - w * 0.42 - 6], [x + w / 2 - 95, y - w * 0.42 - 6]], F.T(0.97, 0), 2);
      O.save(); O.globalAlpha = ky; label(F, name, x + w / 2, y - w * 0.42 - 29, 34, {font: 'SMono'}); O.restore();
      stroke(F, [[x + w / 2, y - w * 0.42 - 6], [x + w / 2, y - w * 0.33]], 1.4);
    });
    // VIL HA': stort rødt kryds-stempel over bilerne
    const kX = pop(t, T_VIL - 0.02, 0.18);
    if (kX > 0) { stamp(F, 'NEJ TAK', 540, 1240, 120, -0.16, kX); }
    // PENG' / PARA / FLOUS: tre bundter falder ned foran
    view(F, 3, WC.x, WC.y, z, 1.25);
    ([[T_PE, 'PENGE', 250], [T_PA, 'PARA', 540], [T_FL, 'FLOUS', 830]] as const).forEach(([tb, name, x], i) => {
      const k = pop(t, tb - 0.1, 0.25); if (k <= 0) return;
      const y = 1580 - (1 - k) * 700, bounce = Math.exp(-(t - tb - 0.15) * 9) * Math.sin((t - tb) * 30) * 10 * (t > tb + 0.15 ? 1 : 0);
      bundle(F, x - 110, y - 70 + bounce, 220, 70, 30, -36, 0.88);
      poly(F, [[x - 70, y + 6], [x + 70, y + 6], [x + 70, y + 50], [x - 70, y + 50]], F.T(1, 0), 1.6);
      label(F, name, x, y + 28, 30, {font: 'Anton', col: name === 'PARA' ? RED : INK});
      if (name === 'PARA') foilGlow(F, x, y - 40, 180, 0.5 * Math.exp(-(t - tb) * 2));
    });
  },
};
