import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, ease, pop, wob, view, figure, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_VEN = at(9, 'venner'), T_HAE = at(9, 'hæver'), T_BRU = at(9, 'bruger'), T_BAR = at(9, "bar'");

function note(F: F, x: number, y: number, w: number, rot: number, tone = 0.9) {
  const {S, O} = F; const h = w * 0.5;
  S.save(); O.save(); for (const c of [S, O]) { c.translate(x, y); c.rotate(rot); }
  S.fillStyle = F.T(tone, 0, 1, 2); S.fillRect(-w / 2, -h / 2, w, h);
  O.strokeStyle = INK; O.lineWidth = 1.6; O.strokeRect(-w / 2, -h / 2, w, h); O.strokeRect(-w / 2 + 5, -h / 2 + 5, w - 10, h - 10);
  O.beginPath(); O.ellipse(w * 0.2, 0, h * 0.3, h * 0.36, 0, 0, 7); O.stroke();
  O.fillStyle = INK; O.font = `${h * 0.34}px P900`; O.textAlign = 'center'; O.textBaseline = 'middle'; O.fillText('1000', -w * 0.18, 0);
  S.restore(); O.restore();
}

export const s09: Scene = {
  id: 'atm', ...span(9, 9), serial: serial(8),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s09.start;
    const z = 1.0 + lt * 0.05;
    // murstensvæg om natten
    view(F, 0, WC.x, WC.y, z, 0.8);
    S.fillStyle = lg(F, 0, 640, 0, 1720, [[0, 0.25], [0.5, 0.45], [1, 0.22]], 0); S.fillRect(-500, -400, 2080, 2160);
    O.save(); O.strokeStyle = INK; O.lineWidth = 1.1; O.globalAlpha = 0.55;
    for (let r = 0, y = -394; y < 2300; y += 34, r++) { O.beginPath(); O.moveTo(-500, y); O.lineTo(1580, y); O.stroke(); for (let x = (r % 2) * 50 - 500; x < 1580; x += 100) { O.beginPath(); O.moveTo(x, y); O.lineTo(x, y + 34); O.stroke(); } }
    O.restore();
    // automaten
    const ax = 540, ay = 1130;
    poly(F, [[ax - 260, ay - 330], [ax + 260, ay - 330], [ax + 260, ay + 420], [ax - 260, ay + 420]], lg(F, ax - 260, 0, ax + 260, 0, [[0, 0.55], [1, 0.32]], 90), 3);
    poly(F, [[ax - 220, ay - 290], [ax + 220, ay - 290], [ax + 220, ay - 250], [ax - 220, ay - 250]], F.T(0.15, 0), 2);
    label(F, 'KONTANTER  24 T', ax, ay - 270, 26, {font: 'SMono', col: '#f0e8d4'});
    // skærm (guld-lys)
    foil(F, (c) => c.fillRect(ax - 180, ay - 220, 360, 230), t, ax - 180, ay - 220, ax + 180, ay + 10);
    foilGlow(F, ax, ay - 105, 330, 0.4);
    O.strokeStyle = INK; O.lineWidth = 4; O.strokeRect(ax - 180, ay - 220, 360, 230);
    const kH = pop(t, T_HAE - 0.05, 0.2);
    label(F, kH > 0 ? 'HÆV' : 'VÆLG BELØB', ax, ay - 160, kH > 0 ? 70 : 40, {font: 'Anton'});
    label(F, kH > 0 ? '1.000.000 KR' : '_ _ _ _', ax, ay - 80, 36, {font: 'SMono', col: kH > 0 ? RED : INK});
    // tastatur
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) {
      const kx = ax - 120 + c * 70, ky = ay + 60 + r * 54;
      poly(F, [[kx, ky], [kx + 58, ky], [kx + 58, ky + 42], [kx, ky + 42]], F.T(0.8, 0), 1.6);
      label(F, String((r * 3 + c + 1) % 10), kx + 29, ky + 22, 24, {font: 'SMono'});
    }
    // pengesprækken
    poly(F, [[ax - 150, ay + 300], [ax + 150, ay + 300], [ax + 150, ay + 330], [ax - 150, ay + 330]], F.T(0.04, 0), 2);
    // HÆVER: sedler glider ud
    if (kH > 0) {
      const out = eo((t - T_HAE) / 0.45);
      S.save(); O.save(); for (const c of [S, O]) { c.beginPath(); c.rect(ax - 160, ay + 316, 320, 400); c.clip(); }
      for (let k = 0; k < 3; k++) note(F, ax - 10 + k * 8, ay + 316 + out * 70 - k * 6, 260, -0.02 + k * 0.03);
      S.restore(); O.restore();
    }
    // BRUGER: sedlerne kastes op i luften
    const kB = (t - T_BRU) / 1.0;
    if (kB > 0) {
      view(F, 1, WC.x, WC.y, z, 1.3);
      for (let k = 0; k < 14; k++) {
        const a = -Math.PI / 2 + (k / 13 - 0.5) * 2.2, v = 900 + (k % 4) * 180;
        const x = ax + Math.cos(a) * v * kB * 0.7, y = ay + 380 + Math.sin(a) * v * kB + 900 * kB * kB;
        note(F, x, y, 170, kB * (k % 2 ? 6 : -5) + k, 0.88);
      }
    }
    // to figurer ryg mod ryg (ikk' venner)
    const kV = pop(t, T_VEN - 0.05, 0.3);
    if (kV > 0) {
      view(F, 2, WC.x, WC.y, z, 1.15);
      figure(F, {x: 150 - (1 - kV) * 200, y: 1720, h: 420, side: -0.8, hood: true, tone: 0.12, rim: 1.3, face: 1});
      figure(F, {x: 930 + (1 - kV) * 200, y: 1720, h: 420, side: 0.8, cap: true, tone: 0.12, rim: 1.3});
    }
  },
};
