import type {Scene, F} from '../engine/frame';
import {lg, rg, poly, stroke, shade, light, foil, foilGlow, label, cl, eo, pop, view, bundle, particles, WC} from '../engine/lib';
import {INK, RED} from '../engine/note';
import {at, span, serial, noteCam} from './util';

// JOBBET: en bankboks-dør. Håndtaget sidder fast (KLARE), en seddel rulles til en nøgle (PENGE), døren går op (KAN).
const LA = 18, LB = 19;
const T_JOB = at(LA, 'job'), T_KL = at(LA, 'klare'), T_PE = at(LA, 'penge'), T_KAN = at(LA, 'kan');
const T_JOB2 = at(LB, 'job'), T_KL2 = at(LB, 'klare'), T_PE2 = at(LB, 'penge'), T_KAN2 = at(LB, 'kan');
const DX = 560, DY = 1150, R = 380;

function interior(F: F, t: number, glow: number) {
  const {S, O} = F;
  S.fillStyle = rg(F, DX, DY, 20, R, [[0, 0.22 + 0.4 * glow], [1, 0.05]], 90, 0); S.fillRect(DX - R, DY - R, 2 * R, 2 * R);
  // hylder med bundter
  for (let r = 0; r < 4; r++) {
    const y = DY - 230 + r * 150;
    poly(F, [[DX - R, y + 20], [DX + R, y + 20], [DX + R, y + 34], [DX - R, y + 34]], F.T(0.35, 0), 1.6);
    for (let c = 0; c < 7; c++) {
      const x = DX - R + 30 + c * 104 + (r % 2) * 30;
      for (let h = 0; h < 2 + ((r + c) % 2); h++) bundle(F, x, y - 4 - h * 24, 80, 20, 14, -10, 0.78 + 0.15 * glow);
    }
  }
  if (glow > 0) {
    foilGlow(F, DX, DY, R * 1.3, 0.55 * glow);
    particles(F, 26, 21, t, [DX - R, DY - R, 2 * R, 2 * R], (x, y, k) => {
      const tw = Math.max(0, Math.sin(t * 9 + k * 40)); if (tw < 0.6) return;
      foil(F, (c) => { c.beginPath(); for (let q = 0; q < 8; q++) { const a = (q / 8) * Math.PI * 2, rr = q % 2 ? 3 : 14 * tw; c.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } c.closePath(); c.fill(); }, t, x - 14, y - 14, x + 14, y + 14);
    });
  }
}

function door(F: F, t: number, a: number, wheel: number, shake: number) {
  const {S, O} = F;
  const hinge = DX - R, ca = Math.cos(a), sa = Math.sin(a);
  const cx = hinge + R * ca + shake, cy = DY;
  const rx = R * ca;
  // dørens tykkelse (stål-kant) bag forsiden
  if (sa > 0.02) {
    const th = 110 * sa;
    O.save(); O.globalCompositeOperation = 'destination-out'; O.beginPath(); O.ellipse(cx + th, cy, Math.max(1, rx), R, 0, 0, 7); O.fill(); O.restore();
    S.fillStyle = lg(F, cx, 0, cx + rx + th, 0, [[0, 0.2], [1, 0.55]], 90, 0); S.beginPath(); S.ellipse(cx + th, cy, Math.max(1, rx), R, 0, 0, 7); S.fill();
    O.strokeStyle = INK; O.lineWidth = 2.4; O.beginPath(); O.ellipse(cx + th, cy, Math.max(1, rx), R, 0, 0, 7); O.stroke();
    for (let k = 0; k < 9; k++) { const yy = cy - R * 0.8 + k * R * 0.2; stroke(F, [[cx + rx * Math.sqrt(1 - Math.pow((yy - cy) / R, 2)), yy], [cx + th + rx * Math.sqrt(1 - Math.pow((yy - cy) / R, 2)), yy]], 1.4); }
  }
  if (rx < 2) return;
  // forsiden: guilloche-ringe om dørens midte
  S.save(); O.save();
  for (const c of [S, O]) { c.translate(cx, cy); c.scale(Math.max(0.01, ca), 1); c.translate(-cx, -cy); }
  F.center(1, cx, cy);
  O.save(); O.globalCompositeOperation = 'destination-out'; O.beginPath(); O.arc(cx, cy, R + 2, 0, 7); O.fill(); O.restore();
  S.fillStyle = rg(F, cx - 120, cy - 140, 20, R, [[0, 0.85], [0.6, 0.55], [1, 0.3]], 0, 2, 1); S.beginPath(); S.arc(cx, cy, R, 0, 7); S.fill();
  O.strokeStyle = INK; O.lineWidth = 5; O.beginPath(); O.arc(cx, cy, R, 0, 7); O.stroke();
  O.lineWidth = 1.6; O.beginPath(); O.arc(cx, cy, R - 26, 0, 7); O.stroke();
  for (let k = 0; k < 24; k++) { const q = (k / 24) * Math.PI * 2; S.fillStyle = rg(F, cx + Math.cos(q) * (R - 13) - 3, cy + Math.sin(q) * (R - 13) - 3, 1, 10, [[0, 0.95], [1, 0.3]], 0, 3); S.beginPath(); S.arc(cx + Math.cos(q) * (R - 13), cy + Math.sin(q) * (R - 13), 9, 0, 7); S.fill(); O.lineWidth = 1.4; O.beginPath(); O.arc(cx + Math.cos(q) * (R - 13), cy + Math.sin(q) * (R - 13), 9, 0, 7); O.stroke(); }
  // JOB-plade
  const kJ = pop(t, T_JOB - 0.08, 0.3);
  poly(F, [[cx - 120, cy - 290], [cx + 120, cy - 290], [cx + 120, cy - 200], [cx - 120, cy - 200]], F.T(0.92, 0), 3);
  if (kJ > 0) foil(F, (c) => { c.globalAlpha = kJ; c.fillRect(cx - 112, cy - 282, 224, 74); }, t, cx - 120, cy - 290, cx + 120, cy - 200);
  label(F, 'JOB', cx, cy - 244, 66, {font: 'Anton', col: INK});
  // hjulet (rat med 6 eger)
  const wr = 130;
  O.lineWidth = 3; O.strokeStyle = INK;
  for (let k = 0; k < 6; k++) {
    const q = wheel + (k / 6) * Math.PI * 2, ex = cx + Math.cos(q) * wr, ey = cy + Math.sin(q) * wr;
    const nx = -Math.sin(q) * 9, ny = Math.cos(q) * 9;
    poly(F, [[cx + nx, cy + ny], [ex + nx, ey + ny], [ex - nx, ey - ny], [cx - nx, cy - ny]], lg(F, cx, cy, ex, ey, [[0, 0.8], [1, 0.4]], 0, 0), 2);
    S.fillStyle = F.T(0.25, 0, 3); S.beginPath(); S.arc(ex, ey, 20, 0, 7); S.fill(); O.beginPath(); O.arc(ex, ey, 20, 0, 7); O.stroke();
  }
  O.lineWidth = 16; O.strokeStyle = INK; O.beginPath(); O.arc(cx, cy, wr, 0, 7); O.stroke();
  O.lineWidth = 6; O.strokeStyle = '#cdbf9f'; O.beginPath(); O.arc(cx, cy, wr, -1.2 + wheel, -0.4 + wheel); O.stroke();
  S.fillStyle = rg(F, cx - 10, cy - 10, 2, 46, [[0, 0.95], [1, 0.25]], 0, 2, 1); S.beginPath(); S.arc(cx, cy, 44, 0, 7); S.fill(); O.lineWidth = 2.4; O.strokeStyle = INK; O.beginPath(); O.arc(cx, cy, 44, 0, 7); O.stroke();
  // nøglehul
  poly(F, [[cx - 10, cy + 215], [cx + 10, cy + 215], [cx + 16, cy + 260], [cx - 16, cy + 260]], F.T(0.04, 0), 2);
  S.fillStyle = F.T(0.04, 0); S.beginPath(); S.arc(cx, cy + 210, 18, 0, 7); S.fill(); O.lineWidth = 2; O.beginPath(); O.arc(cx, cy + 210, 18, 0, 7); O.stroke();
  S.restore(); O.restore();
}

export const s17: Scene = {
  id: 'boks', ...span(LA, LB), serial: serial(16),
  cam: (lt) => noteCam(lt),
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s17.start;
    // kameraet kører ind mod døren, og ind i boksen på andet KAN
    const z = 1.0 + lt * 0.02 + eo((t - T_KAN) / 2.2) * 0.12 + Math.pow(cl((t - T_KAN2 + 0.1) / 0.4), 2) * 0.9;
    const cy = WC.y + (DY - WC.y) * eo(lt / 2);
    view(F, 0, DX, cy, z, 0.5);
    // stålvæg med paneler og nitter
    S.fillStyle = lg(F, 0, 300, 0, 1640, [[0, 0.62], [1, 0.42]], 90, 0); S.fillRect(-500, -400, 2080, 2040);
    O.save(); O.strokeStyle = INK; O.lineWidth = 1.6;
    for (let x = -420; x < 1600; x += 250) { O.beginPath(); O.moveTo(x, -400); O.lineTo(x, 1640); O.stroke(); for (let y = -380; y < 1640; y += 90) { O.beginPath(); O.arc(x + 18, y, 4, 0, 7); O.arc(x - 18, y, 4, 0, 7); O.fillStyle = INK; O.fill(); } }
    O.restore();
    // gulv
    S.fillStyle = lg(F, 0, 1640, 0, 2100, [[0, 0.5], [1, 0.18]], 0, 1, 3); S.fillRect(-500, 1640, 2080, 1100);
    stroke(F, [[-500, 1640], [1580, 1640]], 2.6);
    for (let k = -8; k <= 8; k++) stroke(F, [[DX + k * 80, 1640], [DX + k * 260, 2400]], 1);
    view(F, 1, DX, cy, z, 1);
    // dørkarm: tyk ring
    F.center(2, DX, DY);
    S.fillStyle = rg(F, DX, DY, R, R + 90, [[0, 0.2], [1, 0.5]], 0, 2, 2); S.beginPath(); S.arc(DX, DY, R + 90, 0, 7); S.fill();
    O.strokeStyle = INK; O.lineWidth = 3; O.beginPath(); O.arc(DX, DY, R + 90, 0, 7); O.stroke();
    // døren åbner (lidt på KAN, helt i andet led)
    const open = 0.22 * eo((t - T_KAN) / 0.35) + 1.15 * eo((t - T_JOB2 + 0.2) / 1.3);
    const glow = eo((t - T_KAN) / 0.5) * 0.5 + eo((t - T_PE2) / 0.3) * 0.3 + Math.exp(-Math.max(0, t - T_KAN2) * 2.5) * (t > T_KAN2 - 0.05 ? 0.6 : 0);
    S.save(); O.save(); for (const c of [S, O]) { c.beginPath(); c.arc(DX, DY, R, 0, 7); c.clip(); }
    interior(F, t, cl(glow));
    S.restore(); O.restore();
    O.strokeStyle = INK; O.lineWidth = 4; O.beginPath(); O.arc(DX, DY, R, 0, 7); O.stroke();
    // lys der vælter ud af sprækken
    if (open > 0.05) {
      S.save(); S.globalCompositeOperation = 'screen'; const g = S.createRadialGradient(DX + 100, 1640, 20, DX + 100, 1640, 700); g.addColorStop(0, `rgb(${Math.round(150 * cl(glow + 0.3))},0,0)`); g.addColorStop(1, 'rgb(0,0,0)');
      S.fillStyle = g; S.beginPath(); S.moveTo(DX - R * 0.3, DY + R); S.lineTo(DX + R, DY + R * 0.6); S.lineTo(DX + R + 500, 2300); S.lineTo(DX - 500, 2300); S.closePath(); S.fill(); S.restore();
    }
    // hjulet: sidder fast på KLARE, snurrer på KAN
    const jig = t > T_KL - 0.05 ? Math.exp(-(t - T_KL) * 4) * Math.sin((t - T_KL) * 38) * 0.18 : 0;
    const wheel = jig + eo((t - T_KAN + 0.05) / 0.5) * 4.2 + eo((t - T_KL2) / 0.5) * 1.5;
    const shake = jig * 30;
    door(F, t, open, wheel, shake);
    const kL = pop(t, T_KL, 0.2) * (1 - pop(t, T_PE - 0.2, 0.2));
    if (kL > 0) label(F, 'LÅST', DX + 270, DY - R - 40, 46, {font: 'Anton', col: RED, alpha: kL, rot: 0.08});
    // PENGE: en seddel ruller sig sammen til en nøgle og glider i låsen
    const kP = cl((t - T_PE + 0.25) / 0.45);
    if (kP > 0 && t < T_KAN + 0.4) {
      const kx = DX + 40 + (1 - eo(kP)) * 380, ky = DY + 210 + (1 - eo(kP)) * 260;
      const w = 200 * (1 - eo(kP)) + 26, h = 100 * (1 - eo(kP)) + 26;
      const rot = (1 - eo(kP)) * 0.6;
      S.save(); O.save(); for (const c of [S, O]) { c.translate(kx, ky); c.rotate(rot); }
      poly(F, [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], F.T(0.85, 0, 1, 3), 2);
      if (kP < 0.6) label(F, '1000', 0, 0, 40 * (1 - kP), {font: 'P900'});
      if (kP > 0.5) foil(F, (c) => { c.fillRect(-w / 2 - 70, -7, 70, 14); c.fillRect(-w / 2 - 70, 0, 14, 26); c.fillRect(-w / 2 - 44, 0, 12, 18); }, t, -w / 2 - 70, -10, -w / 2, 26, cl((kP - 0.5) * 3));
      S.restore(); O.restore();
      if (kP > 0.95) foilGlow(F, kx, ky, 120, 0.5 * Math.exp(-(t - T_PE - 0.2) * 3));
    }
  },
};
