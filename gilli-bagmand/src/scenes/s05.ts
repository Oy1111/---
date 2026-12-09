import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, pop, wob, view, figure, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {WIN} from '../engine/paper';
import {at, span, serial, noteCam} from './util';

const T_SORT = at(5, 'sort'), T_ARB = at(5, 'arbejde'), T_HJ = at(5, 'hjemme'), T_HUS = at(5, 'hus');

export const s05: Scene = {
  id: 'sort', ...span(5, 5), serial: serial(4),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s05.start;
    const z = 1.04 + lt * 0.035, cy = WC.y + 40 - lt * 10;
    // nattehimmel + måne (fjernt)
    view(F, 0, WC.x, cy, z, 0.3);
    S.fillStyle = lg(F, 0, 600, 0, 1100, [[0, 0.3], [1, 0.5]], 0); S.fillRect(-500, -400, 2080, 1520);
    F.center(2, 860, 760);
    S.fillStyle = rg(F, 860, 760, 40, 260, [[0, 0.9], [1, 0.45]], 0, 2, 2); S.beginPath(); S.arc(860, 760, 260, 0, 7); S.fill();
    foil(F, (c) => { c.beginPath(); c.arc(860, 760, 46, 0, 7); c.fill(); }, t, 810, 710, 910, 810);
    // husrække (mellem)
    view(F, 1, WC.x, cy, z, 0.85);
    const house = (x: number, w: number, roofH: number, tone: number) => {
      const yb = 1440;
      poly(F, [[x, yb], [x, 1080], [x + w / 2, 1080 - roofH], [x + w, 1080], [x + w, yb]], lg(F, x, 0, x + w, 0, [[0, tone + 0.1], [1, tone - 0.08]], 0), 2);
      poly(F, [[x - 16, 1090], [x + w / 2, 1080 - roofH - 12], [x + w + 16, 1090], [x + w + 16, 1072], [x + w / 2, 1080 - roofH - 30], [x - 16, 1072]], F.T(0.15, 30), 2);
      // murstensfuger
      O.save(); O.strokeStyle = INK; O.globalAlpha = 0.35; O.lineWidth = 0.8;
      for (let y = 1100; y < yb; y += 16) { O.beginPath(); O.moveTo(x, y); O.lineTo(x + w, y); O.stroke(); }
      O.restore();
    };
    house(-60, 300, 140, 0.42); house(770, 330, 150, 0.4);
    // hovedhuset: dør på klem med varmt lys
    const hx = 250, hw = 560, yb = 1500;
    poly(F, [[hx, yb], [hx, 1030], [hx + hw / 2, 850], [hx + hw, 1030], [hx + hw, yb]], lg(F, hx, 0, hx + hw, 0, [[0, 0.56], [1, 0.36]], 0), 2.4);
    poly(F, [[hx - 24, 1044], [hx + hw / 2, 832], [hx + hw + 24, 1044], [hx + hw + 24, 1020], [hx + hw / 2, 806], [hx - 24, 1020]], F.T(0.1, 25), 2.4);
    O.save(); O.strokeStyle = INK; O.globalAlpha = 0.35; O.lineWidth = 0.8;
    for (let y = 1046; y < yb; y += 16) { O.beginPath(); O.moveTo(hx, y); O.lineTo(hx + hw, y); O.stroke(); }
    O.restore();
    // vinduer tænder én for én på "hjemme fra dit hus"
    const wins = [[hx + 60, 1110], [hx + hw - 190, 1110], [hx + hw / 2 - 45, 930]];
    wins.forEach(([x, y], i) => {
      const k = pop(t, T_HJ + i * 0.22, 0.2);
      poly(F, [[x, y], [x + 130, y], [x + 130, y + 110], [x, y + 110]], F.T(0.18, 90), 2.2);
      if (k > 0) { foil(F, (c) => { c.globalAlpha = k; c.fillRect(x + 6, y + 6, 118, 98); }, t, x, y, x + 130, y + 110); foilGlow(F, x + 65, y + 55, 150, 0.35 * k); }
      stroke(F, [[x + 65, y], [x + 65, y + 110]], 2.4); stroke(F, [[x, y + 55], [x + 130, y + 55]], 2.4);
      O.strokeStyle = INK; O.lineWidth = 2.4; O.strokeRect(x, y, 130, 110);
    });
    // døren, åben med lyskile ud på trappen
    const dx = hx + hw / 2 - 70, dy = 1270;
    foil(F, (c) => { c.fillRect(dx, dy, 140, 230); }, t, dx, dy, dx + 140, dy + 230);
    poly(F, [[dx, dy], [dx + 46, dy + 14], [dx + 46, dy + 236], [dx, dy + 230]], F.T(0.22, 90), 2);
    O.strokeStyle = INK; O.lineWidth = 3; O.strokeRect(dx, dy, 140, 230);
    S.save(); S.globalCompositeOperation = 'screen'; S.fillStyle = 'rgb(90,0,0)'; S.beginPath(); S.moveTo(dx, yb); S.lineTo(dx + 140, yb); S.lineTo(dx + 560, 2300); S.lineTo(dx - 420, 2300); S.closePath(); S.fill(); S.restore();
    // jorden foran
    S.fillStyle = lg(F, 0, yb, 0, 1900, [[0, 0.4], [1, 0.12]], 0); S.fillRect(-500, yb, 2080, 1200);
    stroke(F, [[-500, yb], [1580, yb]], 2);
    // arbejderen (kasket) ved døren; en hånd rækker en kuvert ud
    view(F, 2, WC.x, cy, z, 1.05);
    figure(F, {x: dx - 70, y: 1650, h: 330, side: 0.6, cap: true, tone: 0.16, rim: 1.2});
    const kA = pop(t, T_ARB - 0.1, 0.4);
    const ex = dx + 60 - kA * 120, ey = 1440 - kA * 20;
    poly(F, [[dx + 140, ey - 20], [ex + 40, ey - 16], [ex + 40, ey + 14], [dx + 140, ey + 18]], F.T(0.3, 0), 1.8); // ærme
    poly(F, [[ex - 50, ey - 26], [ex + 30, ey - 26], [ex + 30, ey + 26], [ex - 50, ey + 26]], F.T(0.95, 0), 2);
    stroke(F, [[ex - 50, ey - 26], [ex - 10, ey + 2], [ex + 30, ey - 26]], 1.6);
    label(F, 'KONTANT', ex - 10, ey + 14, 13, {font: 'SMono', col: RED});
    // forgrund: hæk-silhuet
    view(F, 3, WC.x, cy, z, 1.4);
    particles(F, 30, 7, t, [-160, 1700, 1400, 60], (x, y, k) => { S.fillStyle = F.T(0.08, 60, 3); S.beginPath(); S.ellipse(x, y + 40, 50 + k * 30, 40 + k * 20, 0, 0, 7); S.fill(); });
  },
  // SORT: hele vinduet bliver et negativt tryk (hvide linjer på sort), bølger ind fra toppen
  preO: (c, camM, t) => {
    const k = cl((t - T_SORT + 0.06) / 0.35);
    if (k <= 0) return;
    // kun under teksten (teksten skal stå læseligt), bølger nedad fra en dobbelt trykkant
    const y0 = 640, H = 1920 - y0;
    c.setTransform(1, 0, 0, 1, 0, 0);
    c.save(); c.beginPath(); c.rect(0, y0, 1080, H * k + 4); c.clip();
    c.globalCompositeOperation = 'difference'; c.fillStyle = '#fff'; c.fillRect(0, y0, 1080, H);
    c.globalCompositeOperation = 'multiply'; c.fillStyle = 'rgb(200,226,214)'; c.fillRect(0, y0, 1080, H);
    c.restore();
    c.globalCompositeOperation = 'source-over'; c.fillStyle = INK; c.globalAlpha = k;
    c.fillRect(0, y0 - 9, 1080, 5); c.fillRect(0, y0 - 1, 1080, 2);
  },
};
