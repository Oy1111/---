import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, stamp, cl, eo, ease, pop, wob, view, bundle, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_ING = at(6, 'ingen'), T_KORT = at(6, 'kort'), T_CH = at(6, 'check'), T_PARA = at(6, 'para'), T_BENZ = at(6, 'benz');

export const s06: Scene = {
  id: 'kort', ...span(6, 6), serial: serial(5),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const pan = ease((t - T_PARA + 0.25) / 0.6); // kameraet glider ned til bilen
    const cy = WC.y + pan * 760, z = 1.0 + (t - s06.start) * 0.02 - pan * 0.1;
    view(F, 0, WC.x, cy, z, 1);
    // bordplade (træ) øverst
    S.fillStyle = lg(F, 0, 640, 0, 1600, [[0, 0.5], [1, 0.32]], 8, 1, 6); S.fillRect(-500, -400, 2080, 2060);
    // kortet
    const cx = 330, cyy = 1050, cw = 380, ch = 240;
    const cut = pop(t, T_KORT - 0.02, 0.5);
    for (const sd of [-1, 1]) {
      S.save(); O.save();
      const dx = cut * sd * 60, dy = cut * (sd > 0 ? 70 : 30), rot = cut * sd * 0.25;
      for (const c of [S, O]) { c.translate(cx + dx, cyy + dy); c.rotate(-0.12 + rot); c.beginPath(); c.rect(sd < 0 ? -cw / 2 - 5 : 0, -ch / 2 - 5, cw / 2 + 5, ch + 10); c.clip(); }
      poly(F, [[-cw / 2, -ch / 2], [cw / 2, -ch / 2], [cw / 2, ch / 2], [-cw / 2, ch / 2]], lg(F, -cw / 2, -ch / 2, cw / 2, ch / 2, [[0, 0.35], [1, 0.15]], 30, 1, 3), 2.4);
      foil(F, (c) => c.fillRect(-cw / 2 + 40, -30, 60, 46), t, -cw / 2 + 40, -30, -cw / 2 + 100, 16);
      O.strokeStyle = INK; O.lineWidth = 1.5; O.strokeRect(-cw / 2 + 40, -30, 60, 46);
      label(F, '0000  0000  0000  0000', 0, 50, 26, {font: 'SMono', col: '#efe8d6'});
      label(F, 'KORT', cw / 2 - 70, -ch / 2 + 36, 30, {font: 'Anton', col: '#efe8d6'});
      S.restore(); O.restore();
    }
    // saks der klipper
    const ks = cl((t - T_KORT + 0.45) / 0.5);
    if (ks > 0 && ks < 1.4) {
      const sx = cx + 10, sy = cyy - 210 + ks * 120, open = Math.abs(Math.sin(ks * 9)) * 0.35;
      for (const sd of [-1, 1]) {
        O.save(); O.translate(sx, sy); O.rotate(sd * open + 0.1);
        O.fillStyle = '#d9d3c0'; O.strokeStyle = INK; O.lineWidth = 2.4;
        O.beginPath(); O.moveTo(-6, 0); O.lineTo(0, 170); O.lineTo(6, 0); O.closePath(); O.fill(); O.stroke();
        O.beginPath(); O.ellipse(sd * 26, -46, 22, 30, 0, 0, 7); O.lineWidth = 9; O.stroke(); O.lineWidth = 2.4; O.restore();
      }
    }
    // checken + AFVIST
    const kc = pop(t, T_CH - 0.04, 0.3);
    const chx = 760, chy = 1260;
    S.save(); O.save(); for (const c of [S, O]) { c.translate(chx, chy); c.rotate(0.1); }
    poly(F, [[-230, -100], [230, -100], [230, 100], [-230, 100]], lg(F, 0, -100, 0, 100, [[0, 0.93], [1, 0.82]], 0, 1, 1), 2);
    label(F, 'CHECK', -150, -66, 30, {font: 'Fraktur'});
    label(F, 'Betal til ____________', -60, -10, 22, {font: 'SMono'});
    label(F, 'kr. 1.000.000,-', 40, 40, 30, {font: 'PlayfairI', col: INK});
    S.restore(); O.restore();
    if (kc > 0) stamp(F, 'AFVIST', chx + 20, chy - 10, 74, -0.22, kc);
    // under bordet: bilens bagende (kameraet panorerer ned)
    const by = 1880, bx = 540;
    S.fillStyle = lg(F, 0, 1640, 0, 2400, [[0, 0.2], [1, 0.45]], 0); S.fillRect(-500, 1600, 2080, 1100);
    stroke(F, [[0, 1612], [1080, 1612]], 3);
    S.save(); O.save(); for (const c of [S, O]) { c.translate(bx, by + 60); c.scale(0.74, 0.74); c.translate(-bx, -by - 60); }
    // hjul
    for (const sd of [-1, 1]) poly(F, [[bx + sd * 380, by + 260], [bx + sd * 260, by + 260], [bx + sd * 260, by + 380], [bx + sd * 380, by + 380]], F.T(0.05, 0), 2);
    // karosseri bagfra
    poly(F, [[bx - 420, by + 300], [bx - 430, by + 40], [bx - 300, by - 130], [bx + 300, by - 130], [bx + 430, by + 40], [bx + 420, by + 300]], lg(F, bx - 430, 0, bx + 430, 0, [[0, 0.22], [0.5, 0.5], [1, 0.2]], 0), 2.6);
    poly(F, [[bx - 300, by - 130], [bx - 230, by - 260], [bx + 230, by - 260], [bx + 300, by - 130]], lg(F, 0, by - 260, 0, by - 130, [[0, 0.7], [1, 0.4]], 35), 2.4);
    poly(F, [[bx - 210, by - 245], [bx + 210, by - 245], [bx + 270, by - 140], [bx - 270, by - 140]], lg(F, 0, by - 245, 0, by - 140, [[0, 0.85], [1, 0.6]], 35, 1, 2), 2);
    // baglygter (rødt blæk)
    for (const sd of [-1, 1]) { O.fillStyle = RED; O.beginPath(); O.moveTo(bx + sd * 410, by + 10); O.lineTo(bx + sd * 300, by + 10); O.lineTo(bx + sd * 300, by + 80); O.lineTo(bx + sd * 415, by + 90); O.closePath(); O.fill(); O.strokeStyle = INK; O.lineWidth = 2; O.stroke(); }
    // nummerplade
    poly(F, [[bx - 110, by + 170], [bx + 110, by + 170], [bx + 110, by + 230], [bx - 110, by + 230]], F.T(1, 0), 2.2);
    label(F, 'BAGI 1000', bx, by + 201, 36, {font: 'SMono'});
    // bagklappen åbner på BENZ: bundter i guldlys
    const kb = pop(t, T_BENZ - 0.12, 0.5);
    const lidTop = by - 130 - kb * 260;
    if (kb > 0) {
      poly(F, [[bx - 290, by - 120], [bx + 290, by - 120], [bx + 300, by + 150], [bx - 300, by + 150]], F.T(0.08, 0), 2);
      foilGlow(F, bx, by + 20, 420, 0.55 * kb);
      for (let r = 0; r < 3; r++) for (let k = 0; k < 4 - (r % 2); k++) bundle(F, bx - 250 + k * 130 + (r % 2) * 65, by + 110 - r * 60, 110, 48, 18, -22, 0.9);
    }
    poly(F, [[bx - 300, by - 130], [bx + 300, by - 130], [bx + 300 - kb * 10, lidTop + (1 - kb) * 220 + 40], [bx - 300 + kb * 10, lidTop + (1 - kb) * 220 + 40]], lg(F, 0, lidTop, 0, by, [[0, 0.55], [1, 0.3]], 0), 2.4);
    S.restore(); O.restore();
  },
};
