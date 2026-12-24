import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, ease, pop, wob, view, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_KOM = at(8, 'komiker'), T_SKR = at(8, 'skriger'), T_OP = at(8, 'opera');

function mask(F: F, x: number, y: number, s: number, happy: boolean, rot: number) {
  const {S, O} = F;
  S.save(); O.save(); for (const c of [S, O]) { c.translate(x, y); c.rotate(rot); c.scale(s, s); }
  const m = (c: CanvasRenderingContext2D) => { c.beginPath(); c.moveTo(-50, -55); c.quadraticCurveTo(0, -75, 50, -55); c.quadraticCurveTo(58, 10, 30, 55); c.quadraticCurveTo(0, 75, -30, 55); c.quadraticCurveTo(-58, 10, -50, -55); c.closePath(); };
  m(S); S.fillStyle = lg(F, -50, 0, 50, 0, [[0, 0.95], [1, 0.62]], 20, 3); S.fill(); m(O); O.strokeStyle = INK; O.lineWidth = 2.6; O.stroke();
  O.fillStyle = INK;
  for (const sd of [-1, 1]) { O.beginPath(); O.ellipse(sd * 20, -18, 11, happy ? 6 : 8, sd * (happy ? -0.2 : 0.3), 0, 7); O.fill(); }
  O.lineWidth = 3; O.beginPath();
  if (happy) { O.moveTo(-26, 18); O.quadraticCurveTo(0, 46, 26, 18); O.quadraticCurveTo(0, 30, -26, 18); O.fill(); }
  else { O.moveTo(-24, 36); O.quadraticCurveTo(0, 14, 24, 36); O.stroke(); }
  S.restore(); O.restore();
}

export const s08: Scene = {
  id: 'opera', ...span(8, 8), serial: serial(7),
  cam: (lt, t) => { const c = noteCam(lt); const k = t > T_OP ? Math.exp(-(t - T_OP) * 6) : 0; return {...c, s: c.s + k * 0.03, x: c.x + Math.sin((t - T_OP) * 35) * 6 * k}; },
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s08.start;
    const z = 1.0 + lt * 0.04 + eo((t - T_SKR) / 0.6) * 0.05;
    // scenen bagved: mørk med spotlys
    view(F, 0, WC.x, WC.y, z, 0.5);
    S.fillStyle = lg(F, 0, 640, 0, 1500, [[0, 0.12], [1, 0.3]], 90, 1, 2); S.fillRect(-500, -400, 2080, 1960);
    S.fillStyle = lg(F, 0, 1430, 0, 1720, [[0, 0.62], [1, 0.3]], 0); S.fillRect(-500, 1430, 2080, 1270);
    stroke(F, [[0, 1430], [1080, 1430]], 2.4);
    // spotlys-kegle på sangerinden
    S.save(); S.globalCompositeOperation = 'screen'; const g = S.createLinearGradient(0, 640, 0, 1480); g.addColorStop(0, 'rgb(40,0,0)'); g.addColorStop(1, 'rgb(150,0,0)');
    S.fillStyle = g; S.beginPath(); S.moveTo(500, 640); S.lineTo(580, 640); S.lineTo(760, 1460); S.lineTo(320, 1460); S.closePath(); S.fill(); S.restore();
    light(F, 540, 1430, 260, 0.45);
    // sangerinden (kvinde: knold, bar skulder, stor kjole, armene ud)
    view(F, 1, WC.x, WC.y, z, 0.9);
    const sx = 540, sy = 1440, arm = eo((t - T_SKR + 0.2) / 0.4);
    const dress = (c: CanvasRenderingContext2D) => { c.beginPath(); c.moveTo(sx - 28, sy - 300); c.lineTo(sx + 28, sy - 300); c.quadraticCurveTo(sx + 40, sy - 240, sx + 26, sy - 205); c.quadraticCurveTo(sx + 140, sy - 60, sx + 170, sy); c.lineTo(sx - 170, sy); c.quadraticCurveTo(sx - 140, sy - 60, sx - 26, sy - 205); c.quadraticCurveTo(sx - 40, sy - 240, sx - 28, sy - 300); c.closePath(); };
    dress(S); S.fillStyle = lg(F, sx - 170, 0, sx + 170, 0, [[0, 0.1], [0.45, 0.45], [0.6, 0.3], [1, 0.06]], 80, 1, 2); S.fill(); dress(O); O.strokeStyle = INK; O.lineWidth = 2.4; O.stroke();
    for (const sd of [-1, 1]) {
      const ax = sx + sd * (120 + 50 * arm), ay = sy - 290 - 110 * arm;
      const mx = sx + sd * 70, my = sy - 296 - 20 * arm;
      // overarm + underarm som graverede former (hud, stipling)
      poly(F, [[sx + sd * 20, sy - 300], [mx, my - 9], [mx, my + 9], [sx + sd * 22, sy - 284]], F.T(0.62, 30, 3), 1.8);
      poly(F, [[mx, my - 8], [ax, ay - 6], [ax + sd * 4, ay + 6], [mx, my + 9]], F.T(0.7, 30, 3), 1.8);
      O.fillStyle = INK; O.beginPath(); O.arc(ax + sd * 4, ay, 7, 0, 7); O.fill();
    }
    // hoved med knold, løftet mod loftet
    S.fillStyle = rg(F, sx - 6, sy - 340, 2, 30, [[0, 0.85], [1, 0.4]], 30, 3); S.beginPath(); S.ellipse(sx, sy - 335, 24, 30, -0.15, 0, 7); S.fill();
    O.lineWidth = 2.2; O.strokeStyle = INK; O.beginPath(); O.ellipse(sx, sy - 335, 24, 30, -0.15, 0, 7); O.stroke();
    S.fillStyle = F.T(0.12, 60); S.beginPath(); S.arc(sx - 6, sy - 372, 20, 0, 7); S.fill(); O.beginPath(); O.arc(sx - 6, sy - 372, 20, 0, 7); O.stroke();
    S.beginPath(); S.ellipse(sx - 2, sy - 352, 26, 12, -0.1, Math.PI, 0); S.fill();
    O.fillStyle = INK; O.beginPath(); O.ellipse(sx + 8, sy - 318, 7, 9 * (0.4 + 0.6 * arm), 0, 0, 7); O.fill(); // åben mund
    // SKRIGER: lydringe fra munden
    if (t > T_SKR - 0.05) {
      for (let k = 0; k < 6; k++) {
        const e = ((t - T_SKR) * 1.6 + k / 6) % 1, r = 40 + e * 520;
        O.save(); O.globalAlpha = (1 - e) * 0.8; O.strokeStyle = INK; O.lineWidth = 3 * (1 - e) + 1; O.beginPath(); O.arc(sx + 8, sy - 318, r, -Math.PI * 0.95, -Math.PI * 0.05); O.stroke(); O.restore();
      }
    }
    // tæppet: tunge folder i forgrunden
    view(F, 2, WC.x, WC.y, z, 1.25);
    const open = 0.55 + eo((t - T_KOM) / 0.6) * 0.25;
    for (const sd of [-1, 1]) {
      const x0 = sd < 0 ? -300 : 1380, xe = sd < 0 ? 560 * (1 - open) : 1080 - 560 * (1 - open);
      const folds = 6;
      for (let k = 0; k < folds; k++) {
        const fx0 = x0 + (xe - x0) * (k / folds), fx1 = x0 + (xe - x0) * ((k + 1) / folds);
        const sway = wob(t, 0.4, k + sd) * 6 + (t > T_OP ? Math.exp(-(t - T_OP) * 3) * Math.sin((t - T_OP) * 12 + k) * 18 : 0);
        const cur = (c: CanvasRenderingContext2D) => { c.beginPath(); c.moveTo(fx0, -400); c.lineTo(fx1, -400); c.quadraticCurveTo(fx1 + sway, 1200, fx1 + sd * 40 + sway, 2300); c.lineTo(fx0 + sd * 40 + sway, 2300); c.quadraticCurveTo(fx0 + sway, 1200, fx0, -400); c.closePath(); };
        cur(S); S.fillStyle = lg(F, Math.min(fx0, fx1), 0, Math.max(fx0, fx1), 0, [[0, 0.08], [0.45, 0.42], [1, 0.1]], 90); S.fill();
        cur(O); O.strokeStyle = INK; O.lineWidth = 2; O.stroke();
      }
    }
    // proscenium-bue + masker (KOMIKER)
    poly(F, [[-300, -400], [1380, -400], [1380, 700], [540, 760], [-300, 700]], lg(F, 0, 300, 0, 760, [[0, 0.5], [1, 0.25]], 0, 1, 3), 3);
    const kK = pop(t, T_KOM - 0.05, 0.3);
    if (kK > 0) { mask(F, 470, 715, 0.75 * eo(kK), true, -0.3 + (1 - kK)); mask(F, 610, 718, 0.7 * eo(kK), false, 0.3 - (1 - kK)); }
    // lysekrone (guld) der ryster på OPERA
    const shake = t > T_OP ? Math.exp(-(t - T_OP) * 3) * Math.sin((t - T_OP) * 18) * 0.12 : 0;
    O.save(); O.translate(540, 760); O.rotate(shake);
    O.strokeStyle = INK; O.lineWidth = 2; O.beginPath(); O.moveTo(0, -900); O.lineTo(0, 70); O.stroke();
    for (let k = -3; k <= 3; k++) {
      const x = k * 34, y = 100 - Math.abs(k) * 6;
      O.beginPath(); O.moveTo(0, 74); O.quadraticCurveTo(x * 0.6, 110, x, y); O.stroke();
    }
    O.restore();
    foil(F, (c) => { c.save(); c.translate(540, 760); c.rotate(shake); for (let k = -3; k <= 3; k++) { c.beginPath(); c.ellipse(k * 34, 92 - Math.abs(k) * 6, 6, 12, 0, 0, 7); c.fill(); } c.beginPath(); c.arc(0, 78, 12, 0, 7); c.fill(); c.restore(); }, t, 430, 820, 650, 880);
    foilGlow(F, 540, 840, 150, 0.35 + (t > T_OP ? 0.4 * Math.exp(-(t - T_OP) * 2) : 0));
  },
};
