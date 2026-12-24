import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, ease, pop, wob, view, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_HAE = at(11, 'hælder'), T_OL = at(11, 'olietragt'), T_LEG = at(11, 'leger'), T_MOR = at(11, 'mor'), T_FAR = at(11, 'far');

function doll(F: F, x: number, y: number, s: number, woman: boolean, k: number) {
  if (k <= 0) return;
  const h = 1 - Math.pow(1 - k, 3); const yy = y + (1 - h) * 120; const sq = 1 + Math.sin(k * 9) * 0.08 * (1 - k);
  const {S, O} = F;
  S.save(); O.save(); for (const c of [S, O]) { c.translate(x, yy); c.scale(s, s * sq); }
  // krop: kjole eller jakke (træfigur)
  if (woman) poly(F, [[-34, 0], [-14, -110], [14, -110], [34, 0]], lg(F, -34, 0, 34, 0, [[0, 0.75], [1, 0.45]], 70), 2.2);
  else poly(F, [[-24, 0], [-24, -110], [24, -110], [24, 0]], lg(F, -24, 0, 24, 0, [[0, 0.5], [1, 0.25]], 90), 2.2);
  S.fillStyle = rg(F, -6, -140, 2, 30, [[0, 0.95], [1, 0.65]], 30, 3); S.beginPath(); S.arc(0, -138, 28, 0, 7); S.fill();
  O.strokeStyle = INK; O.lineWidth = 2.2; O.beginPath(); O.arc(0, -138, 28, 0, 7); O.stroke();
  O.fillStyle = INK; O.beginPath(); O.arc(-9, -140, 3, 0, 7); O.arc(9, -140, 3, 0, 7); O.fill();
  O.beginPath(); O.arc(0, -132, 9, 0.2, Math.PI - 0.2); O.lineWidth = 2; O.stroke();
  if (woman) { S.fillStyle = F.T(0.2, 60); S.beginPath(); S.arc(0, -172, 15, 0, 7); S.fill(); O.beginPath(); O.arc(0, -172, 15, 0, 7); O.stroke(); S.beginPath(); S.arc(0, -146, 30, Math.PI * 1.05, Math.PI * 1.95); S.fill(); }
  else { poly(F, [[-34, -160], [34, -160], [34, -152], [-34, -152]], F.T(0.15, 0), 2); poly(F, [[-20, -160], [-18, -192], [18, -192], [20, -160]], F.T(0.15, 0), 2); }
  O.save(); O.globalAlpha = 0.3; O.fillStyle = RED; O.beginPath(); O.arc(-16, -128, 6, 0, 7); O.arc(16, -128, 6, 0, 7); O.fill(); O.restore();
  S.restore(); O.restore();
  shade(F, (c) => { c.beginPath(); c.ellipse(x, y + 2, 40 * s, 8 * s, 0, 0, 7); c.fill(); }, 0.35);
}

export const s11: Scene = {
  id: 'tragt', ...span(11, 11), serial: serial(10),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s11.start;
    const push = eo((t - T_OL + 0.2) / 0.7) - eo((t - T_LEG + 0.3) / 0.6);
    const z = 1.0 + lt * 0.02 + push * 0.22, cx = WC.x + push * 40, cy = WC.y - push * 60;
    // værkstedsvæg med lampe
    view(F, 0, cx, cy, z, 0.5);
    S.fillStyle = lg(F, 0, 640, 0, 1400, [[0, 0.32], [1, 0.55]], 90, 1, 1); S.fillRect(-500, -400, 2080, 1860);
    light(F, 300, 760, 520, 0.35);
    // hylde med dåser
    poly(F, [[60, 900], [500, 900], [500, 918], [60, 918]], F.T(0.3, 0), 2);
    for (const [x, w, h] of [[90, 70, 110], [180, 90, 80], [300, 60, 130], [390, 80, 95]]) poly(F, [[x, 900], [x, 900 - h], [x + w, 900 - h], [x + w, 900]], lg(F, x, 0, x + w, 0, [[0, 0.7], [1, 0.3]], 90), 1.8);
    // bordplade
    view(F, 1, cx, cy, z, 1);
    S.fillStyle = lg(F, 0, 1460, 0, 1720, [[0, 0.62], [1, 0.3]], 4, 1, 5); S.fillRect(-500, 1460, 2080, 1240);
    stroke(F, [[0, 1460], [1080, 1460]], 2.6);
    // flasken (glas) med olie der stiger
    const bx = 560, bb = 1462, bw = 150;
    const fill = cl((t - T_HAE - 0.4) / 2.0);
    const bottle = (c: CanvasRenderingContext2D) => { c.beginPath(); c.moveTo(bx - bw / 2, bb); c.lineTo(bx - bw / 2, bb - 260); c.quadraticCurveTo(bx - bw / 2, bb - 330, bx - 26, bb - 350); c.lineTo(bx - 26, bb - 420); c.lineTo(bx + 26, bb - 420); c.lineTo(bx + 26, bb - 350); c.quadraticCurveTo(bx + bw / 2, bb - 330, bx + bw / 2, bb - 260); c.lineTo(bx + bw / 2, bb); c.closePath(); };
    bottle(S); S.fillStyle = lg(F, bx - bw / 2, 0, bx + bw / 2, 0, [[0, 0.78], [0.3, 0.95], [1, 0.7]], 90); S.fill();
    O.save(); bottle(O); O.clip(); const lvl = bb - 250 * fill;
    foil(F, (c) => c.fillRect(bx - bw / 2, lvl, bw, bb - lvl), t, bx - bw / 2, lvl, bx + bw / 2, bb, 0.9);
    O.restore();
    bottle(O); O.strokeStyle = INK; O.lineWidth = 2.6; O.stroke();
    stroke(F, [[bx - bw / 2 + 18, bb - 40], [bx - bw / 2 + 18, bb - 240]], 5, '#f4efe2');
    // tragten
    const fy = bb - 420;
    const fun = (c: CanvasRenderingContext2D) => { c.beginPath(); c.moveTo(bx - 130, fy - 170); c.lineTo(bx + 130, fy - 170); c.lineTo(bx + 18, fy - 30); c.lineTo(bx + 14, fy + 40); c.lineTo(bx - 14, fy + 40); c.lineTo(bx - 18, fy - 30); c.closePath(); };
    fun(S); S.fillStyle = lg(F, bx - 130, 0, bx + 130, 0, [[0, 0.75], [0.35, 0.95], [0.7, 0.5], [1, 0.3]], 70); S.fill();
    fun(O); O.strokeStyle = INK; O.lineWidth = 2.6; O.stroke();
    O.beginPath(); O.ellipse(bx, fy - 170, 130, 22, 0, 0, 7); O.stroke();
    // oliekanden tipper og hælder (stråle i guld)
    const tilt = eo((t - T_HAE + 0.15) / 0.5) * 0.65;
    const kx = bx + 300, ky = fy - 300;
    S.save(); O.save(); for (const c of [S, O]) { c.translate(kx, ky); c.rotate(-tilt); }
    poly(F, [[-80, -90], [80, -90], [90, 90], [-90, 90]], lg(F, -90, 0, 90, 0, [[0, 0.2], [0.35, 0.55], [1, 0.15]], 90), 2.6);
    poly(F, [[-80, -90], [-196, -128], [-200, -118], [-80, -60]], lg(F, 0, -130, 0, -60, [[0, 0.6], [1, 0.25]], 20), 2.2);
    O.lineWidth = 9; O.strokeStyle = INK; O.beginPath(); O.arc(0, -96, 56, Math.PI, 0); O.stroke();
    label(F, 'OLIE', 0, 10, 46, {font: 'Anton', col: '#efe7d2'});
    S.restore(); O.restore();
    // tudens spids efter rotation -> stråle ned i tragten
    const tx = -198, ty = -123, ca = Math.cos(-tilt), sa = Math.sin(-tilt);
    const px = kx + tx * ca - ty * sa, py = ky + tx * sa + ty * ca;
    if (tilt > 0.4) {
      const k = cl((tilt - 0.4) / 0.25);
      foil(F, (c) => { c.beginPath(); c.moveTo(px, py); c.quadraticCurveTo(px - 30, py + 40, bx + 10, fy - 150); c.lineTo(bx - 8, fy - 150); c.quadraticCurveTo(px - 44, py + 46, px - 6, py - 4); c.closePath(); c.globalAlpha = k; c.fill(); }, t, px - 100, py, px, fy);
      foil(F, (c) => { c.beginPath(); c.ellipse(bx, fy - 162, 70 * k, 12 * k, 0, 0, 7); c.fill(); }, t, bx - 70, fy - 175, bx + 70, fy - 150);
      foil(F, (c) => c.fillRect(bx - 5, fy + 40, 10, Math.max(0, lvl - fy - 40)), t, bx - 5, fy, bx + 5, bb);
      foilGlow(F, bx, fy - 160, 160, 0.3 + 0.3 * Math.exp(-Math.max(0, t - T_OL) * 2));
    }
    // MOR OG FAR: to legetøjsfigurer foran et lille legehus
    view(F, 2, cx, cy, z, 1.15);
    const kH = pop(t, T_LEG - 0.05, 0.3);
    if (kH > 0) {
      const hx = 230, hy = 1560 + (1 - kH) * 200;
      poly(F, [[hx - 110, hy], [hx - 110, hy - 140], [hx, hy - 230], [hx + 110, hy - 140], [hx + 110, hy]], lg(F, hx - 110, 0, hx + 110, 0, [[0, 0.85], [1, 0.55]], 0), 2.4);
      poly(F, [[hx - 30, hy], [hx - 30, hy - 80], [hx + 30, hy - 80], [hx + 30, hy]], F.T(0.25, 90), 2);
      foil(F, (c) => { c.beginPath(); c.arc(hx, hy - 160, 22, 0, 7); c.fill(); }, t, hx - 22, hy - 182, hx + 22, hy - 138);
    }
    doll(F, 390, 1640, 0.95, true, pop(t, T_MOR - 0.08, 0.35));
    doll(F, 900, 1640, 1.0, false, pop(t, T_FAR - 0.08, 0.35));
  },
};
