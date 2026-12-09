import type {Scene, F} from '../engine/frame';
import {rg, lg, poly, stroke, foil, foilGlow, label, cl, eo, pop, view, engrText, WC} from '../engine/lib';
import {INK, RED, FONT} from '../engine/note';
import {watermark} from './s15';
import {at, span, serial} from './util';

// OUTRO: kameraet trækker sig tilbage, og hele sedlen ses for første gang. Titlen er trykt i vinduet,
// og LIKE / FØLG / SKRIV stemples på, mens sidste linjer kører.
const LA = 22, LB = 23;
const T0 = at(LA, 'hvis'), T_PE = at(LA, 'penge'), T_KAN = at(LB, 'kan');
const T_LIKE = 52.0, T_FOLG = 52.75, T_SKRIV = 53.5, T_ONSK = 54.15;

function heart(c: CanvasRenderingContext2D, x: number, y: number, s: number) {
  c.beginPath(); c.moveTo(x, y + s * 0.9);
  c.bezierCurveTo(x - s * 1.3, y - s * 0.1, x - s * 0.7, y - s * 1.1, x, y - s * 0.35);
  c.bezierCurveTo(x + s * 0.7, y - s * 1.1, x + s * 1.3, y - s * 0.1, x, y + s * 0.9); c.closePath();
}
function check(c: CanvasRenderingContext2D, x: number, y: number, s: number) {
  c.beginPath(); c.moveTo(x - s * 0.9, y); c.lineTo(x - s * 0.25, y + s * 0.65); c.lineTo(x + s, y - s * 0.75);
}
function bubble(c: CanvasRenderingContext2D, x: number, y: number, s: number) {
  c.beginPath(); c.ellipse(x, y - s * 0.1, s * 1.05, s * 0.8, 0, 0, 7); c.moveTo(x - s * 0.5, y + s * 0.55); c.lineTo(x - s * 0.8, y + s * 1.05); c.lineTo(x - s * 0.05, y + s * 0.66);
}

function row(F: F, t: number, t0: number, y: number, word: string, sub: string, icon: 'heart' | 'check' | 'bubble', rot: number) {
  const k = cl((t - t0) / 0.16);
  if (k <= 0) return;
  const O = F.O;
  const s = 1 + (1 - eo(k)) * 0.9;
  O.save(); O.translate(540, y); O.rotate(rot); O.scale(s, s); O.globalAlpha = cl(k * 2);
  // stempel-ramme
  O.strokeStyle = RED; O.lineWidth = 6; O.strokeRect(-410, -78, 820, 156); O.lineWidth = 2; O.strokeRect(-424, -92, 848, 184);
  // ikon
  O.fillStyle = RED; O.strokeStyle = RED; O.lineWidth = 12; O.lineCap = 'round'; O.lineJoin = 'round';
  if (icon === 'heart') { heart(O, -320, -4, 46); O.fill(); }
  if (icon === 'check') { check(O, -320, 0, 44); O.stroke(); }
  if (icon === 'bubble') { O.lineWidth = 9; bubble(O, -320, -6, 46); O.stroke(); for (let q = -1; q <= 1; q++) { O.beginPath(); O.arc(-320 + q * 20, -10, 5, 0, 7); O.fill(); } }
  O.font = FONT.anton(104); O.textAlign = 'left'; O.textBaseline = 'middle'; O.fillText(word, -240, 4);
  O.font = FONT.ital(44); O.fillStyle = INK; O.textAlign = 'right'; O.fillText(sub, 390, 22);
  // slidt blæk
  O.globalCompositeOperation = 'destination-out';
  for (let i = 0; i < 90; i++) { const a = Math.sin(i * 12.9898 + y) * 43758.5453, b = Math.sin(i * 78.233 + y) * 12543.13; O.beginPath(); O.arc(((a - Math.floor(a)) - 0.5) * 840, ((b - Math.floor(b)) - 0.5) * 180, 1 + (i % 4), 0, 7); O.fill(); }
  O.restore();
}

export const s20: Scene = {
  id: 'outro', ...span(LA, LB), serial: 'BM 000 001', deco: true, denom: '1000',
  // trækker sig tilbage fra vinduet, så hele sedlen ses
  cam: (lt) => { const e = eo(lt / 1.4); return {x: 540, y: 960 + (1 - e) * 40, s: 1.07 - 0.07 * e, r: (1 - e) * -0.015}; },
  draw: (F: F) => {
    const {t, S, O} = F;
    const lt = t - s20.start;
    view(F, 0, WC.x, WC.y, 1 + lt * 0.01, 0.5);
    F.center(0, 540, 1000);
    S.fillStyle = rg(F, 540, 1000, 60, 760, [[0, 0.96], [0.5, 0.8], [1, 0.6]], 0, 2, 0); S.fillRect(0, 600, 1080, 1150);
    watermark(F.M, 540, 1040, 1.25);
    view(F, 1, WC.x, WC.y, 1 + lt * 0.01, 1);
    // titlen trykkes fra venstre mod højre
    const kT = cl((t - s20.start - 0.15) / 0.5);
    if (kT > 0) {
      S.save(); O.save(); for (const c of [S, O]) { c.beginPath(); c.rect(52, 640, 976 * kT, 600); c.clip(); }
      F.center(1, 540, 820);
      engrText(F, 'BAGMAND', 540, 820, 230, 0.08, 'Anton', 1, 1);
      F.U.save(); F.U.font = '230px Anton'; F.U.textAlign = 'center'; F.U.textBaseline = 'middle'; F.U.globalAlpha = 0.7; F.U.fillStyle = RED; F.U.fillText('BAGMAND', 552, 832); F.U.restore();
      S.restore(); O.restore();
    }
    const kA = pop(t, s20.start + 0.6, 0.3);
    if (kA > 0) {
      O.save(); O.globalAlpha = kA; label(F, 'GILLI  ·  KIMBO', 540, 975, 64, {font: 'Anton', col: RED}); O.restore();
      stroke(F, [[220 + (1 - kA) * 300, 1030], [860 - (1 - kA) * 300, 1030]], 2.4);
    }
    // guld-glimt på PENGE
    const kP = Math.exp(-Math.max(0, t - T_PE) * 2.5) * (t > T_PE - 0.05 ? 1 : 0);
    if (kP > 0.02) foilGlow(F, 540, 820, 520, 0.4 * kP);
    row(F, t, T_LIKE, 1150, 'LIKE', 'hvis den ramte', 'heart', -0.03);
    row(F, t, T_FOLG, 1345, 'FØLG', 'for mere', 'check', 0.02);
    row(F, t, T_SKRIV, 1540, 'SKRIV', 'hvad du synes', 'bubble', -0.015);
    const kO = pop(t, T_ONSK, 0.3);
    if (kO > 0) { O.save(); O.globalAlpha = kO; label(F, 'og ønsk det næste nummer', 540, 1665, 46, {font: 'PlayfairI', col: INK}); O.restore(); }
    void T0; void lg; void poly; void foil;
  },
  // sidste KAN: lys bagfra – vandmærket i sedlen viser sig
  mode: (lt, t) => ({back: 0.75 * eo((t - T_KAN + 0.1) / 0.3)}),
};
