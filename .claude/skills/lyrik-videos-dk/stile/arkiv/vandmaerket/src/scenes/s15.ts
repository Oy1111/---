import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, ease, pop, wob, view, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

// buste i en oval: hat = 'fedora' | 'cap' | 'hood'
export function bust(F: F, cx: number, cy: number, s: number, kind: 'fedora' | 'cap' | 'hood', side = 0, t = 0) {
  const {S, O} = F;
  S.save(); O.save(); for (const c of [S, O]) { c.translate(cx, cy); c.scale(s, s); }
  O.strokeStyle = INK; O.lineJoin = 'round';
  // skuldre / jakke med revers
  const jacket = (c: CanvasRenderingContext2D) => { c.beginPath(); c.moveTo(-150, 220); c.bezierCurveTo(-150, 120, -110, 90, -40, 80); c.lineTo(40, 80); c.bezierCurveTo(110, 90, 150, 120, 150, 220); c.closePath(); };
  jacket(S); S.fillStyle = lg(F, -150, 0, 150, 0, [[0, 0.14], [0.6, 0.32], [1, 0.12]], 70); S.fill(); jacket(O); O.lineWidth = 2.4; O.stroke();
  if (kind === 'fedora') {
    poly(F, [[-40, 80], [0, 150], [40, 80], [22, 76], [0, 110], [-22, 76]], F.T(0.95, 0), 1.6); // skjorte
    poly(F, [[-9, 92], [9, 92], [14, 170], [0, 186], [-14, 170]], F.T(0.2, 45), 1.6); // slips
    stroke(F, [[-40, 80], [-70, 150], [-30, 220]], 2); stroke(F, [[40, 80], [70, 150], [30, 220]], 2);
  } else {
    poly(F, [[-46, 82], [0, 110], [46, 82], [40, 60], [-40, 60]], F.T(0.22, 0), 2); // krave/hals-tørklæde
  }
  // hals + hoved
  poly(F, [[-24, 40], [24, 40], [28, 84], [-28, 84]], F.T(0.45, 20, 3), 1.8);
  const hx = side * 8;
  S.fillStyle = rg(F, hx - 18, -28, 4, 80, [[0, 0.88], [1, 0.42]], 30, 3); S.beginPath(); S.ellipse(hx, -10, 52, 64, 0, 0, 7); S.fill();
  O.lineWidth = 2.4; O.beginPath(); O.ellipse(hx, -10, 52, 64, 0, 0, 7); O.stroke();
  // næse, mund (anonymt)
  O.lineWidth = 2; O.beginPath(); O.moveTo(hx + 6 + side * 10, -4); O.lineTo(hx + 10 + side * 14, 18); O.lineTo(hx + side * 8, 20); O.stroke();
  O.beginPath(); O.moveTo(hx - 14, 36); O.quadraticCurveTo(hx, 40, hx + 14, 35); O.stroke();
  if (kind === 'fedora') {
    shade(F, (c) => { c.beginPath(); c.ellipse(hx, -26, 54, 26, 0, 0, 7); c.fill(); }, 0.6); // skygge over øjnene
    poly(F, [[-96, -40], [96, -40], [80, -26], [-80, -26]], F.T(0.12, 0), 2.2);
    poly(F, [[-56, -40], [-50, -110], [-10, -122], [10, -104], [50, -118], [56, -40]], lg(F, -56, 0, 56, 0, [[0, 0.35], [1, 0.1]], 80), 2.2);
    poly(F, [[-54, -56], [54, -56], [55, -42], [-55, -42]], F.T(0.05, 0), 1.6);
  } else if (kind === 'cap') {
    poly(F, [[-54, -30], [-50, -78], [0, -96], [50, -78], [54, -30]], lg(F, -54, 0, 54, 0, [[0, 0.3], [1, 0.08]], 100), 2.2);
    poly(F, [[side >= 0 ? 20 : -20, -36], [side >= 0 ? 110 : -110, -30], [side >= 0 ? 100 : -100, -20], [side >= 0 ? 10 : -10, -26]], F.T(0.1, 0), 2);
    shade(F, (c) => { c.beginPath(); c.ellipse(hx + side * 10, -18, 50, 20, 0, 0, 7); c.fill(); }, 0.55);
  } else {
    const hood = (c: CanvasRenderingContext2D) => { c.beginPath(); c.moveTo(-90, 90); c.bezierCurveTo(-96, -60, -70, -112, 0, -116); c.bezierCurveTo(70, -112, 96, -60, 90, 90); c.lineTo(56, 70); c.bezierCurveTo(70, -30, 50, -80, 0, -82); c.bezierCurveTo(-50, -80, -70, -30, -56, 70); c.closePath(); };
    hood(S); S.fillStyle = lg(F, -90, 0, 90, 0, [[0, 0.3], [1, 0.08]], 60); S.fill(); hood(O); O.lineWidth = 2.4; O.stroke();
    shade(F, (c) => { c.beginPath(); c.ellipse(0, -10, 54, 66, 0, 0, 7); c.fill(); }, 0.75);
  }
  S.restore(); O.restore();
}
// vandmærke: blød tonal buste (tegnes i M – mørkere = mere synligt mod lyset)
export function watermark(c: CanvasRenderingContext2D, cx: number, cy: number, s: number, col = '120,108,92', a = 1) {
  c.save(); c.translate(cx, cy); c.scale(s, s); c.globalAlpha = a;
  const g = c.createRadialGradient(0, -10, 10, 0, -10, 90); g.addColorStop(0, `rgba(${col},0.95)`); g.addColorStop(1, `rgba(${col},0)`);
  c.fillStyle = g; c.beginPath(); c.ellipse(0, -14, 95, 120, 0, 0, 7); c.fill();
  const g2 = c.createRadialGradient(0, 200, 20, 0, 200, 210); g2.addColorStop(0, `rgba(${col},0.85)`); g2.addColorStop(1, `rgba(${col},0)`);
  c.fillStyle = g2; c.beginPath(); c.ellipse(0, 200, 210, 150, 0, 0, 7); c.fill();
  // ansigtet lysere (tyndere papir) i hætten
  c.globalCompositeOperation = 'lighter'; const g3 = c.createRadialGradient(0, 0, 4, 0, 0, 56); g3.addColorStop(0, 'rgba(90,80,60,0.5)'); g3.addColorStop(1, 'rgba(0,0,0,0)');
  c.fillStyle = g3; c.beginPath(); c.ellipse(0, 0, 50, 62, 0, 0, 7); c.fill();
  c.restore();
}

export function portraits(F: F, s: Scene, li: number, uv: boolean) {
  const {t, S, O} = F;
  const T_FOR = at(li, 'formand'), T_BAG = at(li, 'bagmand'), T_MEL = at(li, 'mellemmand');
  const lt = t - s.start;
  const z = 1.0 + lt * 0.025;
  view(F, 0, WC.x, WC.y, z, 0.5);
  // guilloche-baggrund: ringe om midten
  F.center(0, 540, 1120);
  S.fillStyle = rg(F, 540, 1120, 100, 700, [[0, 0.9], [1, 0.62]], 0, 2, 0); S.fillRect(-500, -400, 2080, 2160);
  view(F, 1, WC.x, WC.y, z, 1);
  const ovals = [[T_FOR, 'FORMAND', 250, 1290, 0.62, 'fedora', 0.2], [T_MEL, 'MELLEMMAND', 830, 1290, 0.62, 'cap', 0.6], [T_BAG, 'BAGMAND', 540, 1000, 0.9, 'hood', 0]] as const;
  for (const [tw, name, x, y, sc, kind, side] of ovals) {
    const k = pop(t, tw - 0.1, 0.35);
    const rx = 230 * sc, ry = 290 * sc;
    const bag = name === 'BAGMAND';
    // oval ramme (altid der, tom indtil ordet)
    S.fillStyle = rg(F, x, y, 10, ry, [[0, 0.97], [1, 0.85]], 0); S.beginPath(); S.ellipse(x, y, rx, ry, 0, 0, 7); S.fill();
    if (!bag && k > 0) {
      S.save(); O.save(); for (const c of [S, O]) { c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, 7); c.clip(); }
      bust(F, x, y + ry * 0.12 + (1 - eo(k)) * 200, sc * 0.95, kind as any, side, t);
      S.restore(); O.restore();
    }
    if (bag) {
      // tom oval med vandmærket (ses kun i modlys) + ? før ordet
      watermark(F.M, x, y + 10, sc * 1.05);
      if (uv) { const Fl = F.Fl; Fl.save(); Fl.globalAlpha = k; watermark(Fl, x, y + 10, sc * 1.05, '200,255,90'); Fl.restore(); }
      O.save(); O.globalAlpha = 0.5 * (1 - k); label(F, '?', x, y, 200, {font: 'P900'}); O.restore();
    }
    O.strokeStyle = INK; O.lineWidth = 5; O.beginPath(); O.ellipse(x, y, rx + 4, ry + 4, 0, 0, 7); O.stroke();
    O.lineWidth = 1.4; O.beginPath(); O.ellipse(x, y, rx + 16, ry + 16, 0, 0, 7); O.stroke();
    for (let q = 0; q < 48; q++) { const a = (q / 48) * Math.PI * 2; O.fillStyle = INK; O.beginPath(); O.arc(x + Math.cos(a) * (rx + 10), y + Math.sin(a) * (ry + 10), 2, 0, 7); O.fill(); }
    // navnebånd
    const by = y + ry + 44, bw = Math.max(150, rx * 0.95);
    poly(F, [[x - bw, by - 26], [x + bw, by - 26], [x + bw + 24, by], [x + bw, by + 26], [x - bw, by + 26], [x - bw - 24, by]], F.T(0.95, 0), 2.2);
    O.save(); O.globalAlpha = 0.25 + 0.75 * k; label(F, name, x, by + 1, bag ? 40 : 30, {font: 'Anton', col: bag ? RED : INK}); O.restore();
    if (uv) { const Fl = F.Fl; Fl.save(); Fl.globalAlpha = k; Fl.font = `${bag ? 40 : 30}px Anton`; Fl.textAlign = 'center'; Fl.textBaseline = 'middle'; Fl.fillStyle = bag ? '#ff5a8a' : '#9fe8ff'; Fl.fillText(name, x, by + 1); Fl.restore(); }
  }
}

const L16 = 16;
export const s15: Scene = {
  id: 'portraetter', ...span(16, 16), serial: serial(14), denom: '1000',
  cam: (lt) => noteCam(lt),
  draw: (F: F) => portraits(F, s15, L16, false),
  // BAGMAND: lys bagfra – vandmærket viser sig
  mode: (lt, t) => { const T = at(L16, 'bagmand'); return {back: eo((t - T + 0.12) / 0.35)}; },
};
export const s18: Scene = {
  id: 'portraetter-uv', ...span(20, 20), serial: serial(18), uvText: true,
  cam: (lt) => noteCam(lt),
  draw: (F: F) => portraits(F, s18, 20, true),
  mode: (lt) => ({uv: eo(lt / 0.25)}),
};
