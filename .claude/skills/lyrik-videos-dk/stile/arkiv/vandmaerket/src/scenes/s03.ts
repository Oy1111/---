import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, pop, wob, particles, box, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

const T_FOLK = at(3, 'fo-fo-folk'), T_PAK = at(3, 'pakker'), T_JUL = at(3, 'julemanden'), T_DEC = at(3, 'december');

// skyformet (fluffy) kontur: buer udad mellem punkterne
function fluff(c: CanvasRenderingContext2D, pts0: number[][], amp: number) {
  // del lange stykker op, så buerne bliver små og mange
  const pts: number[][] = [pts0[0]];
  const all = [...pts0, pts0[0]];
  for (let i = 1; i < all.length; i++) {
    const [x0, y0] = all[i - 1], [x1, y1] = all[i]; const n = Math.max(1, Math.round(Math.hypot(x1 - x0, y1 - y0) / (amp * 2.6)));
    for (let k = 1; k <= n; k++) pts.push([x0 + ((x1 - x0) * k) / n, y0 + ((y1 - y0) * k) / n]);
  }
  c.beginPath(); c.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) {
    const [x0, y0] = pts[i - 1], [x1, y1] = pts[i];
    const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1;
    c.quadraticCurveTo(mx + (dy / L) * amp, my - (dx / L) * amp, x1, y1);
  }
  c.closePath();
}
function santa(F: F, cx: number, cy: number, t: number) {
  const {S, O} = F;
  const R = (pts: number[][]) => pts.map(([x, y]) => [cx + x, cy + y]);
  O.strokeStyle = INK; O.lineCap = 'round'; O.lineJoin = 'round';
  // jakke + skuldre
  poly(F, R([[-190, 330], [-150, 190], [-60, 150], [70, 170], [150, 330]]), lg(F, cx - 190, 0, cx + 150, 0, [[0, 0.12], [0.7, 0.3], [1, 0.42]], 60), 2.2);
  // ansigt (hud, stipling) – kun det der ses mellem hue og skæg
  const face = (c: CanvasRenderingContext2D) => {
    c.beginPath(); c.moveTo(cx - 62, cy - 50); c.lineTo(cx + 44, cy - 66); c.quadraticCurveTo(cx + 58, cy - 40, cx + 54, cy - 22);
    c.lineTo(cx + 66, cy - 6); c.lineTo(cx + 40, cy + 18); c.lineTo(cx - 60, cy + 30); c.closePath();
  };
  face(S); S.fillStyle = lg(F, cx - 60, 0, cx + 60, 0, [[0, 0.5], [0.55, 0.86], [1, 0.76]], 25, 3); S.fill();
  face(O); O.lineWidth = 2.2; O.stroke();
  // øre
  S.fillStyle = F.T(0.55, 40, 3); S.beginPath(); S.ellipse(cx - 44, cy - 8, 13, 19, 0.15, 0, 7); S.fill();
  O.beginPath(); O.ellipse(cx - 44, cy - 8, 13, 19, 0.15, 0, 7); O.stroke();
  // skæg: stor sky fra øret ned over brystet og frem til næsen
  const bp = R([[-40, 6], [-72, 40], [-92, 100], [-92, 165], [-66, 222], [-20, 258], [30, 262], [72, 236], [100, 180], [108, 120], [100, 66], [88, 34], [60, 26], [30, 30], [4, 22], [-20, 18]]);
  fluff(S, bp, 13); S.fillStyle = lg(F, cx - 90, cy, cx + 100, cy + 120, [[0, 0.62], [0.45, 0.9], [1, 0.82]], 98, 1, 4); S.fill();
  fluff(O, bp, 13); O.lineWidth = 2.4; O.stroke();
  // skæglokker (konturstreger)
  O.lineWidth = 1.5;
  for (const [x0, y0, x1, y1] of [[-50, 70, -40, 170], [-20, 60, -10, 200], [15, 70, 20, 220], [50, 70, 55, 190], [75, 60, 80, 140]]) {
    O.beginPath(); O.moveTo(cx + x0, cy + y0); O.quadraticCurveTo(cx + x0 + 14, cy + (y0 + y1) / 2, cx + x1, cy + y1); O.stroke();
  }
  // overskæg: to lokker under næsen
  const mp = R([[22, 14], [52, 4], [84, 12], [104, 34], [82, 40], [58, 32], [36, 38], [14, 30]]);
  fluff(S, mp, 7); S.fillStyle = F.T(0.9, 10, 1, 3); S.fill(); fluff(O, mp, 7); O.lineWidth = 2.2; O.stroke();
  // næse (rund kartoffelnæse)
  S.fillStyle = rg(F, cx + 58, cy - 10, 2, 22, [[0, 0.9], [1, 0.5]], 30, 3); S.beginPath(); S.arc(cx + 60, cy - 6, 18, 0, 7); S.fill();
  O.beginPath(); O.arc(cx + 60, cy - 6, 18, -2.2, 2.0); O.lineWidth = 2.2; O.stroke();
  O.save(); O.globalAlpha = 0.28; O.fillStyle = RED; O.beginPath(); O.arc(cx + 62, cy - 6, 14, 0, 7); O.fill();
  O.beginPath(); O.ellipse(cx + 22, cy + 4, 16, 10, 0, 0, 7); O.fill(); O.restore();
  // lukket smilende øje + hvidt bryn
  O.lineWidth = 2.6; O.beginPath(); O.moveTo(cx + 14, cy - 26); O.quadraticCurveTo(cx + 26, cy - 16, cx + 38, cy - 26); O.stroke();
  const br = R([[4, -40], [20, -50], [40, -50], [50, -40], [30, -36]]);
  fluff(S, br, 5); S.fillStyle = F.T(0.92, 0, 3); S.fill(); fluff(O, br, 5); O.lineWidth = 1.6; O.stroke();
  // hue: hænger bagud til venstre
  const sw = wob(t, 0.35) * 8;
  const hat = (c: CanvasRenderingContext2D) => {
    c.beginPath(); c.moveTo(cx - 80, cy - 60); c.bezierCurveTo(cx - 70, cy - 190, cx + 40, cy - 205, cx + 64, cy - 86);
    c.bezierCurveTo(cx + 10, cy - 150, cx - 90, cy - 150, cx - 160 + sw, cy - 40); c.lineTo(cx - 182 + sw, cy - 56);
    c.bezierCurveTo(cx - 168, cy - 130, cx - 120, cy - 120, cx - 80, cy - 60); c.closePath();
  };
  hat(S); S.fillStyle = lg(F, cx - 180, cy - 200, cx + 70, cy - 60, [[0, 0.18], [0.55, 0.34], [1, 0.1]], 135); S.fill();
  hat(O); O.lineWidth = 2.4; O.stroke();
  // pelskant (sky) over panden
  const tp = R([[-92, -52], [-60, -82], [-20, -98], [20, -100], [56, -92], [76, -76], [70, -52], [40, -62], [0, -66], [-40, -58], [-80, -30]]);
  fluff(S, tp, 9); S.fillStyle = F.T(0.86, 30, 3); S.fill(); fluff(O, tp, 9); O.lineWidth = 2.2; O.stroke();
  // kvast
  const pp: number[][] = []; for (let k = 0; k < 11; k++) { const a = (k / 11) * Math.PI * 2; pp.push([cx - 174 + sw + Math.cos(a) * 30, cy - 42 + Math.sin(a) * 30]); }
  fluff(S, pp, 6); S.fillStyle = F.T(0.88, 30, 3); S.fill(); fluff(O, pp, 6); O.lineWidth = 2; O.stroke();
}

export const s03: Scene = {
  id: 'december', ...span(3, 3), serial: serial(2),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s03.start;
    const z = 1.02 + lt * 0.025;
    const m = (d: number) => new DOMMatrix().translate(WC.x, WC.y).scale(1 + (z - 1) * d).translate(-WC.x, -WC.y - lt * 6 * d);
    // baggrund: guilloche-felt med lodrette linjer + rosetstråler
    F.layer(0, m(0.4), 7);
    S.fillStyle = lg(F, 0, 640, 0, 1708, [[0, 0.78], [1, 0.6]], 90); S.fillRect(-500, -400, 2080, 3100);
    F.center(1, 540, 1010);
    S.fillStyle = rg(F, 540, 1010, 200, 520, [[0, 0.92], [1, 0.7]], 0, 2, 1); S.beginPath(); S.ellipse(540, 1010, 360, 330, 0, 0, 7); S.fill();
    // portræt-oval
    F.layer(1, m(1), 6.5);
    const ox = 540, oy = 1010;
    const stut = [T_FOLK, T_FOLK + 0.18, T_FOLK + 0.36];
    stut.forEach((ts, i) => { // fo-fo-folk: ekko-aftryk af ovalen
      const k = (t - ts) / 0.35; if (k < 0 || k > 1) return;
      O.save(); O.globalAlpha = 0.5 * (1 - k); O.strokeStyle = INK; O.lineWidth = 3; O.beginPath(); O.ellipse(ox, oy, 250 + k * 90, 300 + k * 90, 0, 0, 7); O.stroke(); O.restore();
    });
    S.fillStyle = rg(F, ox + 40, oy - 60, 20, 320, [[0, 0.93], [0.7, 0.8], [1, 0.55]], 160); S.beginPath(); S.ellipse(ox, oy, 240, 290, 0, 0, 7); S.fill();
    S.save(); S.beginPath(); S.ellipse(ox, oy, 240, 290, 0, 0, 7); S.clip();
    O.save(); O.beginPath(); O.ellipse(ox, oy, 240, 290, 0, 0, 7); O.clip();
    santa(F, ox - 6, oy - 30, t);
    S.restore(); O.restore();
    O.strokeStyle = INK; O.lineWidth = 6; O.beginPath(); O.ellipse(ox, oy, 244, 294, 0, 0, 7); O.stroke();
    O.lineWidth = 1.5; O.beginPath(); O.ellipse(ox, oy, 258, 308, 0, 0, 7); O.stroke();
    for (let k = 0; k < 64; k++) { const a = (k / 64) * Math.PI * 2; O.beginPath(); O.arc(ox + Math.cos(a) * 251, oy + Math.sin(a) * 301, 2.2, 0, 7); O.fillStyle = INK; O.fill(); }
    // navnebånd
    const kJ = pop(t, T_JUL - 0.05, 0.3);
    poly(F, [[ox - 200, oy + 300], [ox + 200, oy + 300], [ox + 230, oy + 330], [ox + 200, oy + 360], [ox - 200, oy + 360], [ox - 230, oy + 330]], F.T(0.95, 0), 2);
    O.save(); O.globalAlpha = kJ; label(F, 'JULEMANDEN', ox, oy + 331, 34, {font: 'SMono'}); O.restore();
    // pakker i seddelpapir stables på PAKKER
    F.layer(2, m(1.3), 7);
    const boxes = [[150, 1600, 210, 120, 0], [380, 1610, 170, 110, 0.12], [800, 1600, 220, 130, 0.24], [600, 1630, 150, 90, 0.36], [230, 1480, 150, 110, 0.48], [860, 1470, 150, 120, 0.6]];
    boxes.forEach(([x, y, w, h, d], i) => {
      const k = pop(t, T_PAK - 0.05 + d, 0.35); if (k <= 0) return;
      const yy = y - (1 - k) * 500;
      box(F, x - w / 2, yy - h, w, h, 34, -26, {top: 0.85, front: 0.66, side: 0.4}, {top: 0, front: 70, side: 110}, 2);
      // sløjfebånd (rødt blæk) + seddel-mønster
      O.save(); O.fillStyle = RED; O.fillRect(x - 8, yy - h, 16, h); O.globalAlpha = 0.9;
      O.beginPath(); O.moveTo(x - 8 + 17, yy - h - 13); O.lineTo(x + 8 + 17, yy - h - 13); O.lineTo(x + 8, yy - h); O.lineTo(x - 8, yy - h); O.fill();
      O.beginPath(); O.ellipse(x + 10, yy - h - 18, 22, 11, -0.4, 0, 7); O.ellipse(x + 30, yy - h - 16, 20, 10, 0.5, 0, 7); O.strokeStyle = RED; O.lineWidth = 5; O.stroke(); O.restore();
      label(F, '1000', x - w / 4, yy - h / 2, h * 0.28, {font: 'P900', alpha: 0.5});
      shade(F, (c) => { c.beginPath(); c.ellipse(x + 10, y + 4, w * 0.65, 12, 0, 0, 7); c.fill(); }, 0.3);
    });
    // DECEMBER: rivekalender + sne
    const kD = pop(t, T_DEC - 0.08, 0.3);
    if (kD > 0) {
      F.layer(3, m(1.6), 7);
      const cx = 880, cy = 760 + (1 - kD) * -300;
      poly(F, [[cx - 95, cy - 20], [cx + 95, cy - 20], [cx + 95, cy + 190], [cx - 95, cy + 190]], F.T(0.98, 0), 2.4);
      O.fillStyle = RED; O.fillRect(cx - 95, cy - 20, 190, 52); O.strokeRect(cx - 95, cy - 20, 190, 52);
      label(F, 'DECEMBER', cx, cy + 7, 30, {font: 'Anton', col: '#f3ecd8'});
      label(F, '24', cx, cy + 112, 120, {font: 'P900'});
      for (const dx of [-50, 50]) { O.beginPath(); O.arc(cx + dx, cy - 20, 8, 0, 7); O.fillStyle = '#e9e2cc'; O.fill(); O.stroke(); }
    }
    const snow = cl((t - T_DEC + 0.3) / 0.4);
    if (snow > 0) {
      F.layer(3, m(1.2), 7);
      particles(F, 70, 5, t, [40, 560, 1000, 1200], (x, y, k, i) => {
        const yy = ((y - 560 + (t - T_DEC) * (90 + k * 120)) % 1200) + 560, xx = x + Math.sin(t * 1.5 + i) * 14;
        const r = 3 + k * 6;
        O.save(); O.globalAlpha = snow; O.fillStyle = '#f4efe0'; O.strokeStyle = INK; O.lineWidth = 1.2; O.beginPath(); O.arc(xx, yy, r, 0, 7); O.fill(); O.stroke(); O.restore();
      });
    }
  },
};
