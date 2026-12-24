import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, shadeG, light, foil, foilGlow, cl, eo, pop, wob, WC} from '../engine/lib';
import {INK} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_HATER = at(2, 'hater'), T_TRAP = at(2, 'trapperne'), T_GEL = at(2, 'gelænder');
const C = WC; // trappeskaktens centrum
// spiral: vinkel a (rad) -> radius (yderst = øverste etage)
const R0 = 480, R1 = 95, TURNS = 3.2;
const rad = (u: number) => R0 + (R1 - R0) * u; // u 0..1 ned gennem trappen
const ptA = (u: number, off = 0) => { const a = u * TURNS * Math.PI * 2; const r = rad(u) + off; return [C.x + Math.cos(a) * r, C.y + Math.sin(a) * r]; };

export const s02: Scene = {
  id: 'trappe', ...span(2, 2), serial: serial(1),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s02.start;
    const spin = lt * 9 + eo((t - T_TRAP) / 0.8) * 50; // grader
    const z = 1.0 + lt * 0.04 + eo((t - T_TRAP) / 0.8) * 0.12;
    const m = new DOMMatrix().translate(C.x, C.y).rotate(spin).scale(z).translate(-C.x, -C.y);
    F.layer(0, m, 7);
    F.center(0, C.x, C.y);
    // vægge (firkantet skakt) med diagonale skraveringer, mørkere mod hjørnerne
    S.fillStyle = rg(F, C.x, C.y, R0 * 0.9, R0 * 1.9, [[0, 0.62], [1, 0.22]], 45); S.fillRect(C.x - 1400, C.y - 1400, 2800, 2800);
    // dybden: hele spiralen mørkner mod midten (lyset kommer fra et ovenlys)
    for (let k = 0; k < 220; k++) {
      const u0 = k / 220, u1 = (k + 1.15) / 220;
      const tone = 0.86 - u0 * 0.78;
      const a0 = ptA(u0, -46), a1 = ptA(u0, 46), b1 = ptA(u1, 46), b0 = ptA(u1, -46);
      poly(F, [a0, a1, b1, b0], F.T(tone - (k % 2) * 0.05, 0, 2, 0), 0);
    }
    // trinkanter (radiale streger) + ydre kant
    for (let k = 0; k <= 160; k++) {
      const u = k / 160; const lw = 2.2 - u * 1.5;
      stroke(F, [ptA(u, -46), ptA(u, 46)], lw);
    }
    const edge = (off: number, lw: number) => { const pts: number[][] = []; for (let k = 0; k <= 400; k++) pts.push(ptA(k / 400, off)); stroke(F, pts, lw); };
    edge(46, 2.4); edge(-46, 2);
    // bunden af skakten
    S.fillStyle = rg(F, C.x, C.y, 0, R1, [[0, 0.04], [1, 0.12]], 0, 2, 0); S.beginPath(); S.arc(C.x, C.y, R1 - 46, 0, 7); S.fill();
    // gelænder: håndliste på indersiden + balustre
    const rail = (u: number) => ptA(u, -58);
    const rp: number[][] = []; for (let k = 0; k <= 500; k++) rp.push(rail(k / 500));
    stroke(F, rp, 5.5); stroke(F, rp, 2.2, '#e9e2cc');
    for (let k = 0; k <= 130; k++) { const u = k / 130; stroke(F, [rail(u), ptA(u, -40)], 1.6); }
    // HATER: tre hætte-hoveder kigger ned over rækværket (set fra oven)
    const heads = [[0.08, 0], [0.33, 0.18], [0.6, 0.36]];
    heads.forEach(([u, d], i) => {
      const k = pop(t, T_HATER - 0.1 + d, 0.3);
      if (k <= 0) return;
      const [hx, hy] = ptA(u, -30 + (1 - k) * 60);
      const sc = (1.25 - u * 0.9) * (0.6 + 0.4 * k);
      const a = Math.atan2(hy - C.y, hx - C.x);
      S.save(); O.save();
      for (const c of [S, O]) { c.translate(hx, hy); c.rotate(a + Math.PI / 2); c.scale(sc, sc); }
      // skuldre + hætte set ovenfra
      S.fillStyle = F.T(0.2, 40); S.beginPath(); S.ellipse(0, 26, 46, 22, 0, 0, 7); S.fill();
      S.fillStyle = lg(F, -30, 0, 30, 0, [[0, 0.45], [1, 0.1]], 120); S.beginPath(); S.ellipse(0, 0, 26, 30, 0, 0, 7); S.fill();
      O.strokeStyle = INK; O.lineWidth = 2; O.beginPath(); O.ellipse(0, 26, 46, 22, 0, 0, 7); O.stroke(); O.beginPath(); O.ellipse(0, 0, 26, 30, 0, 0, 7); O.stroke();
      O.beginPath(); O.moveTo(-14, -26); O.quadraticCurveTo(0, -10, 14, -26); O.stroke();
      S.restore(); O.restore();
      shade(F, (c) => { c.beginPath(); c.ellipse(hx + 18, hy + 22, 40 * sc, 26 * sc, 0, 0, 7); c.fill(); }, 0.25);
    });
    // ovenlys: lyst felt øverst til venstre i skaftet
    light(F, C.x - 260, C.y - 300, 520, 0.3);
    // GELÆNDER: guldglimt der løber nedad på håndlisten
    const kg = (t - T_GEL + 0.12) / 0.9;
    if (kg > 0 && kg < 1.6) {
      const u0 = cl(kg * 0.7), seg: number[][] = [];
      for (let k = 0; k <= 30; k++) seg.push(rail(Math.max(0, u0 - 0.12 + k * 0.004)));
      foil(F, (c) => { c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); seg.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.strokeStyle = c.fillStyle; c.stroke(); }, t, C.x - 400, C.y - 400, C.x + 400, C.y + 400);
      const [gx, gy] = seg[seg.length - 1];
      foilGlow(F, gx, gy, 70, 0.6);
    }
  },
};
