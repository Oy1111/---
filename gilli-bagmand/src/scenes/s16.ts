import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, ease, pop, wob, view, bundle, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

function bedroom(F: F, s: Scene, li: number, v2: boolean) {
  const {t, S, O} = F;
  const T_PARA = at(li, 'para'), T_ST = at(li, 'stablet'), T_OP = at(li, 'op'), T_SK = at(li, 'sengekant');
  const lt = t - s.start;
  const z = 1.0 + lt * 0.03;
  view(F, 0, WC.x, WC.y, z, 0.6);
  // væg + vindue med måne
  S.fillStyle = lg(F, 0, 640, 0, 1450, [[0, 0.3], [1, 0.48]], 90, 1, 1); S.fillRect(-500, -400, 2080, 1860);
  poly(F, [[600, 700], [960, 700], [960, 1060], [600, 1060]], F.T(0.55, 0, 2, 7), 3);
  F.center(7, 860, 790);
  foil(F, (c) => { c.beginPath(); c.arc(860, 790, 40, 0, 7); c.fill(); }, t, 820, 750, 900, 830);
  stroke(F, [[780, 700], [780, 1060]], 4); stroke(F, [[600, 880], [960, 880]], 4);
  // gulv
  S.fillStyle = lg(F, 0, 1450, 0, 1720, [[0, 0.55], [1, 0.25]], 0, 1, 4); S.fillRect(-500, 1450, 2080, 1250);
  stroke(F, [[-100, 1450], [1180, 1450]], 2.4);
  // natlampe (guld) på et natbord
  view(F, 1, WC.x, WC.y, z, 1);
  poly(F, [[70, 1450], [70, 1290], [230, 1290], [230, 1450]], lg(F, 70, 0, 230, 0, [[0, 0.5], [1, 0.25]], 90), 2.4);
  poly(F, [[110, 1290], [190, 1290], [170, 1220], [130, 1220]], F.T(0.3, 90), 2);
  foil(F, (c) => { c.beginPath(); c.moveTo(95, 1220); c.lineTo(205, 1220); c.lineTo(180, 1140); c.lineTo(120, 1140); c.closePath(); c.fill(); }, t, 95, 1140, 205, 1220);
  foilGlow(F, 150, 1200, 260, 0.45);
  light(F, 150, 1220, 520, 0.3);
  // sengen
  const bedTop = 1260; // madrassens kant = SENGEKANTEN
  poly(F, [[300, 1450], [300, 1080], [340, 1060], [380, 1080], [380, 1450]], lg(F, 300, 0, 380, 0, [[0, 0.45], [1, 0.2]], 90), 2.4); // hovedgærde
  poly(F, [[380, 1330], [1040, 1330], [1040, 1450], [380, 1450]], F.T(0.18, 0), 2.4); // ramme
  poly(F, [[380, bedTop], [1040, bedTop], [1040, 1330], [380, 1330]], lg(F, 0, bedTop, 0, 1330, [[0, 0.85], [1, 0.6]], 0, 1, 2), 2.4); // madras
  const duv = (c: CanvasRenderingContext2D) => { c.beginPath(); c.moveTo(520, bedTop + 10); c.bezierCurveTo(600, bedTop - 80, 760, bedTop - 60, 860, bedTop - 50); c.bezierCurveTo(960, bedTop - 40, 1040, bedTop - 10, 1050, bedTop + 60); c.lineTo(520, bedTop + 60); c.closePath(); };
  duv(S); S.fillStyle = lg(F, 0, bedTop - 80, 0, bedTop + 60, [[0, 0.9], [1, 0.55]], 160, 1, 3); S.fill(); duv(O); O.strokeStyle = INK; O.lineWidth = 2.4; O.stroke();
  const pil = (c: CanvasRenderingContext2D) => { c.beginPath(); c.ellipse(450, bedTop - 22, 70, 32, -0.1, 0, 7); };
  pil(S); S.fillStyle = F.T(0.92, 0, 3); S.fill(); pil(O); O.stroke();
  // pengestakke vokser fra gulvet foran sengen
  view(F, 2, WC.x, WC.y, z, 1.12);
  const cols = [[420, 0], [600, 0.08], [780, 0.16], [960, 0.04]];
  const bh = 34, target = v2 ? 16 : 6; // antal bundter til sengekanten (v1) / til loftet (v2)
  for (const [x, d] of cols) {
    const g1 = eo((t - T_PARA + 0.1 - d) / 0.4) * 1.2 + eo((t - T_ST - d) / (T_SK - T_ST)) * (target - 1.2);
    const n = Math.floor(Math.max(0, g1));
    const over = v2 ? eo((t - T_SK) / 0.5) : 0;
    for (let k = 0; k < n; k++) {
      const yy = 1700 - (k + 1) * bh, sw = v2 ? Math.sin(k * 0.6 + t * 2) * k * 1.4 * (1 + over * 3) : 0;
      bundle(F, x - 80 + sw, yy, 160, bh - 4, 22, -18, 0.9 - (k % 2) * 0.04);
    }
    if (n > 0 && n < target) particles(F, 3, x, t, [x - 60, 1700 - n * bh - 40, 120, 30], (px, py, kk) => foil(F, (c) => { c.beginPath(); c.arc(px, py - ((t * 200 * (kk + 0.5)) % 60), 3, 0, 7); c.fill(); }, t, px - 3, py - 60, px + 3, py));
  }
  // SENGEKANT: niveaulinje + flueben
  const kS = pop(t, T_SK - 0.05, 0.25);
  if (kS > 0 && !v2) {
    O.save(); O.setLineDash([16, 10]); O.strokeStyle = RED; O.lineWidth = 4; O.globalAlpha = kS;
    O.beginPath(); O.moveTo(280, bedTop + 0); O.lineTo(280 + 800 * kS, bedTop + 0); O.stroke(); O.restore();
    label(F, 'SENGEKANT ✓', 980, bedTop - 40, 34, {font: 'Anton', col: RED, alpha: kS});
    foilGlow(F, 700, bedTop, 300, 0.4 * Math.exp(-(t - T_SK) * 2));
  }
  if (v2) { const kS2 = pop(t, T_SK - 0.05, 0.25); if (kS2 > 0) label(F, 'HELT TIL LOFTET', 700, 880, 56, {font: 'Anton', col: RED, alpha: kS2, rot: -0.05}); }
}

export const s16: Scene = {
  id: 'seng', ...span(17, 17), serial: serial(15),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => bedroom(F, s16, 17, false),
};
export const s19: Scene = {
  id: 'seng-uv', ...span(21, 21), serial: serial(19), uvText: true,
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    bedroom(F, s19, 21, true);
    // fluorescerende sedler i UV
    const Fl = F.Fl; Fl.save(); Fl.globalAlpha = 0.5; Fl.fillStyle = '#c9ff5c'; Fl.font = '40px P900'; Fl.textAlign = 'center';
    for (let k = 0; k < 10; k++) Fl.fillText('1000', 420 + (k % 4) * 180, 1680 - Math.floor(k / 4) * 140);
    Fl.restore();
  },
  mode: () => ({uv: 1}),
};
