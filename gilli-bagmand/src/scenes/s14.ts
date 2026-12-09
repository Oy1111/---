import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, stamp, cl, eo, ease, pop, wob, view, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_SAM = at(15, 'samtaler'), T_POL = at(15, 'politiet'), T_NAE = at(15, 'nægter'), T_BARE = at(15, 'bare');

export const s14: Scene = {
  id: 'forhoer', ...span(15, 15), serial: serial(13),
  cam: (lt, t) => { const c = noteCam(lt); const k = t > T_NAE ? Math.exp(-(t - T_NAE) * 7) : 0; return {...c, s: c.s + k * 0.04, y: c.y + Math.sin((t - T_NAE) * 45) * 7 * k}; },
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s14.start;
    const z = 1.02 + lt * 0.04;
    const swing = 0.06 * Math.sin(t * 2.2) + (t > T_NAE ? Math.exp(-(t - T_NAE) * 1.6) * Math.sin((t - T_NAE) * 6) * 0.35 : 0);
    const lx = 540 + Math.sin(swing) * 300, ly = 640 + Math.cos(swing) * 300;
    view(F, 0, WC.x, WC.y, z, 0.6);
    // mørkt rum; lyset fra lampen tegnes som lysere tone
    S.fillStyle = F.T(0.12, 90, 1, 1); S.fillRect(-500, -400, 2080, 2160);
    S.save(); S.globalCompositeOperation = 'screen';
    const g = S.createRadialGradient(lx, ly + 700, 40, lx, ly + 700, 620); g.addColorStop(0, 'rgb(170,0,0)'); g.addColorStop(1, 'rgb(0,0,0)');
    S.fillStyle = g; S.beginPath(); S.moveTo(lx - 50, ly + 40); S.lineTo(lx + 50, ly + 40); S.lineTo(lx + 900, 2300); S.lineTo(lx - 900, 2300); S.closePath(); S.fill(); S.restore();
    // bord
    view(F, 1, WC.x, WC.y, z, 1);
    const ty = 1330;
    poly(F, [[120, ty], [960, ty], [1060, ty + 200], [20, ty + 200]], lg(F, 0, ty, 0, ty + 200, [[0, 0.75], [1, 0.45]], 0, 1, 3), 2.6);
    poly(F, [[20, ty + 200], [1060, ty + 200], [1060, ty + 230], [20, ty + 230]], F.T(0.15, 0), 2);
    for (const x of [60, 1010]) poly(F, [[x, ty + 230], [x + 22, ty + 230], [x + 22, 2300], [x, 2300]], F.T(0.1, 90), 2);
    // båndoptager med spolerne der drejer
    const bx = 300, by = ty + 90;
    poly(F, [[bx - 140, by - 50], [bx + 140, by - 50], [bx + 160, by + 40], [bx - 160, by + 40]], lg(F, 0, by - 50, 0, by + 40, [[0, 0.5], [1, 0.25]], 0), 2.2);
    for (const sd of [-1, 1]) {
      const rx = bx + sd * 70, ry = by - 6;
      F.center(5 + (sd > 0 ? 1 : 0), rx, ry);
      S.fillStyle = F.T(0.2, 0, 2, 5 + (sd > 0 ? 1 : 0)); S.beginPath(); S.ellipse(rx, ry, 52, 22, 0, 0, 7); S.fill();
      O.strokeStyle = INK; O.lineWidth = 2; O.beginPath(); O.ellipse(rx, ry, 52, 22, 0, 0, 7); O.stroke();
      for (let k = 0; k < 3; k++) { const a = t * 6 + (k * Math.PI * 2) / 3; O.beginPath(); O.moveTo(rx, ry); O.lineTo(rx + Math.cos(a) * 46, ry + Math.sin(a) * 19); O.stroke(); }
    }
    O.fillStyle = RED; O.beginPath(); O.arc(bx + 130, by + 20, 8, 0, 7); O.fill();
    label(F, 'REC', bx + 100, by + 21, 16, {font: 'SMono', col: RED});
    // forklaringen (papir)
    const px = 690, py = ty + 100;
    S.save(); O.save(); for (const c of [S, O]) { c.translate(px, py); c.transform(1, 0, -0.35, 0.42, 0, 0); c.rotate(0.06); }
    poly(F, [[-170, -200], [170, -200], [170, 200], [-170, 200]], F.T(0.97, 0), 2.4);
    label(F, 'FORKLARING', 0, -160, 40, {font: 'Anton'});
    for (let k = 0; k < 9; k++) stroke(F, [[-140, -100 + k * 30], [140 - (k % 3) * 40, -100 + k * 30]], 2);
    S.restore(); O.restore();
    // politikasket på POLITIET
    const kP = pop(t, T_POL - 0.05, 0.3);
    if (kP > 0) {
      const cx = 880, cy = ty + 40 - (1 - kP) * 200;
      poly(F, [[cx - 90, cy], [cx + 90, cy], [cx + 120, cy + 26], [cx - 120, cy + 26]], F.T(0.08, 0), 2.2);
      poly(F, [[cx - 80, cy], [cx - 96, cy - 66], [cx + 96, cy - 66], [cx + 80, cy]], lg(F, 0, cy - 66, 0, cy, [[0, 0.6], [1, 0.3]], 0), 2.2);
      poly(F, [[cx - 96, cy - 66], [cx - 70, cy - 90], [cx + 70, cy - 90], [cx + 96, cy - 66]], F.T(0.25, 0), 2.2);
      foil(F, (c) => { c.beginPath(); c.arc(cx, cy - 42, 18, 0, 7); c.fill(); }, t, cx - 18, cy - 60, cx + 18, cy - 24);
    }
    // NÆGTER: stempel på forklaringen
    stamp(F, 'NÆGTER', px - 20, py - 10, 96, -0.18, pop(t, T_NAE - 0.03, 0.18));
    if (t > T_NAE) particles(F, 20, 6, t, [px - 200, py - 20, 400, 40], (x, y, k) => { const e = t - T_NAE; S.fillStyle = F.T(0.9, 0, 3); S.beginPath(); S.arc(x, y - e * 140 * k, 6 + k * 10, 0, 7); S.fill(); });
    // lampen (svinger) – guldpære
    view(F, 2, WC.x, WC.y, z, 1.1);
    stroke(F, [[540, 560], [lx, ly]], 2);
    poly(F, [[lx - 20, ly - 10], [lx + 20, ly - 10], [lx + 80, ly + 50], [lx - 80, ly + 50]], lg(F, lx - 80, 0, lx + 80, 0, [[0, 0.5], [1, 0.15]], 90), 2.4);
    foil(F, (c) => { c.beginPath(); c.ellipse(lx, ly + 52, 34, 12, 0, 0, 7); c.fill(); }, t, lx - 34, ly + 40, lx + 34, ly + 64);
    foilGlow(F, lx, ly + 60, 160, 0.55);
  },
};
