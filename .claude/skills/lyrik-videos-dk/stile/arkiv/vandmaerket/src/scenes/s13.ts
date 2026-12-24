import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, stamp, cl, eo, ease, pop, wob, view, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_DU = at(13, 'du'), T_RES = at(13, 'resultatet'), T_BV = at(13, 'blokvold'), T_BLOK = at(14, 'blok'), T_KOLD = at(14, 'kold'), T_MIN = at(14, 'min'), T_AE = at(14, 'ægte'), T_VARE = at(14, 'vare');

function block(F: F, x: number, yb: number, w: number, h: number, t: number, o: {red?: number; frost?: number; gold?: number; seed: number}) {
  const {S, O} = F;
  poly(F, [[x, yb], [x, yb - h], [x + w, yb - h], [x + w, yb]], lg(F, x, 0, x + w, 0, [[0, 0.5], [1, 0.3]], 90), 2.6);
  poly(F, [[x, yb - h], [x + 30, yb - h - 26], [x + w + 30, yb - h - 26], [x + w, yb - h]], F.T(0.7, 0), 2.2);
  poly(F, [[x + w, yb - h], [x + w + 30, yb - h - 26], [x + w + 30, yb - 26], [x + w, yb]], F.T(0.15, 90), 2.2);
  const rows = 12, cols = 5, cw = w / cols, rh = h / rows;
  for (let r = 0; r < rows; r++) {
    // altangang
    stroke(F, [[x, yb - h + r * rh + rh * 0.86], [x + w, yb - h + r * rh + rh * 0.86]], 1.4);
    for (let c = 0; c < cols; c++) {
      const wx = x + c * cw + cw * 0.22, wy = yb - h + r * rh + rh * 0.2, ww = cw * 0.56, wh = rh * 0.52;
      const n = Math.sin((r * 17 + c * 7 + o.seed) * 12.9898) * 43758.5; const fr = n - Math.floor(n);
      const red = (o.red || 0) > 0 && fr > 0.45 && Math.sin(t * 30 + r + c) > -0.2 ? o.red! : 0;
      const gold = (o.gold || 0) > fr ? 1 : 0;
      if (gold) foil(F, (cc) => cc.fillRect(wx, wy, ww, wh), t, wx, wy, wx + ww, wy + wh);
      else if (red) { O.fillStyle = RED; O.globalAlpha = red; O.fillRect(wx, wy, ww, wh); O.globalAlpha = 1; }
      else { O.fillStyle = INK; O.globalAlpha = 0.8; O.fillRect(wx, wy, ww, wh); O.globalAlpha = 1; }
    }
  }
  // frost: lys stipling + istapper fra altanerne
  const fz = o.frost || 0;
  if (fz > 0) {
    S.save(); S.globalCompositeOperation = 'screen'; S.fillStyle = `rgb(${Math.round(120 * fz)},0,0)`; S.fillRect(x, yb - h - 30, w + 30, h * fz + 30); S.restore();
    for (let r = 0; r < rows; r++) for (let k = 0; k < 9; k++) {
      const ix = x + 8 + k * (w / 9), iy = yb - h + r * rh + rh * 0.86;
      const L = (8 + ((k * 7 + r * 3) % 5) * 7) * cl(fz * 1.5 - (r / rows) * 0.5);
      if (L <= 1) continue;
      poly(F, [[ix - 4, iy], [ix + 4, iy], [ix, iy + L]], F.T(0.95, 0), 1.2);
    }
    O.save(); O.globalAlpha = 0.5 * fz; O.fillStyle = '#dfe9ec'; O.fillRect(x - 6, yb - h - 30, w + 42, 22); O.restore();
  }
}

export const s13: Scene = {
  id: 'blokke', ...span(13, 14), serial: serial(12),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s13.start;
    const pan = ease((t - T_MIN + 0.3) / 0.7);
    const cx = WC.x - 170 + pan * 340 + (t > T_BV ? Math.exp(-(t - T_BV) * 6) * Math.sin((t - T_BV) * 50) * 10 : 0);
    const z = 1.12 + lt * 0.012;
    // nattehimmel
    view(F, 0, cx, WC.y, z, 0.3);
    S.fillStyle = lg(F, 0, 600, 0, 1500, [[0, 0.28], [1, 0.5]], 0, 1, 2); S.fillRect(-500, -400, 2080, 2200);
    particles(F, 40, 2, t, [-200, 620, 1500, 500], (x, y, k) => { O.fillStyle = '#efe7d2'; O.globalAlpha = 0.5 + 0.5 * Math.sin(t * 3 + k * 9); O.beginPath(); O.arc(x, y, 1.5 + k * 2, 0, 7); O.fill(); O.globalAlpha = 1; });
    // to blokke
    view(F, 1, cx, WC.y, z, 1);
    S.fillStyle = lg(F, 0, 1560, 0, 1760, [[0, 0.45], [1, 0.15]], 0); S.fillRect(-500, 1560, 2080, 1140);
    const red = t > T_BV - 0.05 && t < T_KOLD ? 1 : 0;
    const frost = eo((t - T_KOLD + 0.15) / 0.8);
    const gold = eo((t - T_AE + 0.2) / 0.6);
    block(F, 80, 1580, 380, 860, t, {red, frost, seed: 1});
    block(F, 650, 1580, 400, 900, t, {gold, seed: 5});
    label(F, 'DIN BLOK', 270, 1630, 40, {font: 'Anton', col: '#ede5cf'});
    label(F, 'MIN BLOK', 850, 1630, 40, {font: 'Anton', col: '#ede5cf'});
    if (frost > 0) particles(F, 40, 8, t, [40, 600, 480, 1000], (x, y, k, i) => { const yy = 600 + ((y - 600 + (t - T_KOLD) * (60 + k * 90)) % 1000); O.fillStyle = '#f3efe2'; O.strokeStyle = INK; O.lineWidth = 1; O.beginPath(); O.arc(x + Math.sin(t + i) * 10, yy, 3 + k * 4, 0, 7); O.fill(); O.stroke(); });
    if (gold > 0) foilGlow(F, 850, 1150, 520, 0.35 * gold);
    // ÆGTE VARE: segl-stempel på min blok
    stamp(F, 'ÆGTE VARE', 850, 1040, 70, -0.12, pop(t, T_AE - 0.03, 0.2));
    // BLOKVOLD: røde blink + rystelse, "!!"
    if (red) { O.save(); O.globalAlpha = 0.5 + 0.5 * Math.sin(t * 40); label(F, '!!', 300, 700, 120, {font: 'Anton', col: RED}); O.restore(); }
  },
};
