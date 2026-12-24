import type {F} from './frame';
import {NW, NH, WIN, PAL} from './paper';
import {LINES} from '../data/timing';

export const INK = `rgb(${PAL.ink.join(',')})`;
export const RED = `rgb(${PAL.red.join(',')})`;
export const FONT = {
  anton: (s: number) => `${s}px Anton`,
  ital: (s: number) => `italic 400 ${s}px PlayfairI`,
  heavy: (s: number) => `900 ${s}px P900`,
  frak: (s: number) => `${s}px Fraktur`,
  mono: (s: number) => `700 ${s}px SMono`,
};
const cl = (x: number) => (x < 0 ? 0 : x > 1 ? 1 : x);

// ---------- seddel-dekoration (rammer, pålydende, serienumre) ----------
export function drawNoteDeco(F: F) {
  const {O, S, U} = F;
  const sc = F.sc;
  O.save();
  O.strokeStyle = INK; O.fillStyle = INK;
  // yderramme: dobbelt streg + perlekæde
  O.lineWidth = 3; O.strokeRect(26, 26, NW - 52, NH - 52);
  O.lineWidth = 1.2; O.strokeRect(36, 36, NW - 72, NH - 72);
  for (let x = 46; x < NW - 40; x += 13) { O.beginPath(); O.arc(x, 31, 2.2, 0, 7); O.fill(); O.beginPath(); O.arc(x, NH - 31, 2.2, 0, 7); O.fill(); }
  for (let y = 46; y < NH - 40; y += 13) { O.beginPath(); O.arc(31, y, 2.2, 0, 7); O.fill(); O.beginPath(); O.arc(NW - 31, y, 2.2, 0, 7); O.fill(); }
  // vignet-vinduets ramme
  const {x, y, w, h} = WIN;
  O.lineWidth = 4; O.strokeRect(x - 6, y - 6, w + 12, h + 12);
  O.lineWidth = 1.2; O.strokeRect(x - 14, y - 14, w + 28, h + 28);
  O.lineWidth = 1; O.strokeRect(x, y, w, h);
  // mikrotekst langs vinduet
  O.font = FONT.mono(9); O.globalAlpha = 0.8;
  const micro = 'BAGMANDS BANK · FORMAND · BAGMAND · MELLEMMAND · ';
  O.textBaseline = 'middle';
  let s = ''; while (O.measureText(s).width < w + 20) s += micro;
  O.save(); O.beginPath(); O.rect(x - 14, y - 14, w + 28, 9); O.clip(); O.fillText(s, x - 14, y - 10); O.restore();
  O.globalAlpha = 1;
  // hjørne-roser på vinduet
  for (const [cx, cy] of [[x - 10, y - 10], [x + w + 10, y - 10], [x - 10, y + h + 10], [x + w + 10, y + h + 10]]) {
    O.beginPath(); O.arc(cx, cy, 14, 0, 7); O.fillStyle = '#ece6d3'; O.fill(); O.stroke();
    for (let k = 0; k < 8; k++) { const a = (k / 8) * Math.PI * 2; O.beginPath(); O.ellipse(cx + Math.cos(a) * 7, cy + Math.sin(a) * 7, 5, 2.2, a, 0, 7); O.stroke(); }
    O.beginPath(); O.arc(cx, cy, 3, 0, 7); O.fillStyle = INK; O.fill();
  }
  // banknavn
  O.textAlign = 'center'; O.textBaseline = 'alphabetic'; O.fillStyle = INK;
  O.font = FONT.frak(46); O.fillText('Bagmands Bank', NW / 2, 98);
  O.font = FONT.mono(13); O.fillText('KØBENHAVN · VESTEGNEN', NW / 2, 120);
  // små pålydende i tophjørnerne
  const den = sc.denom || '1000';
  O.font = FONT.heavy(44); O.textAlign = 'left'; O.fillText(den, 62, 106); O.textAlign = 'right'; O.fillText(den, NW - 62, 106);
  // bundbånd: serienumre (rødt) + stort graveret pålydende
  O.font = FONT.mono(34); O.fillStyle = RED; O.textAlign = 'left';
  const ser = sc.serial || 'BM 000 001';
  O.fillText(ser, 66, 1795);
  O.save(); O.translate(NW - 66, 1795); O.textAlign = 'right'; O.fillText(ser, 0, 0); O.restore();
  O.font = FONT.mono(13); O.fillStyle = INK; O.textAlign = 'left';
  O.fillText('PARA · PENGE · FLOUS · KONTANT', 66, 1822);
  O.textAlign = 'right'; O.fillText('INGEN KORT · INGEN CHECK', NW - 66, 1822);
  // stort pålydende graveret med ringmønster
  F.center(15, NW / 2, 1790);
  S.font = FONT.heavy(132); S.textAlign = 'center'; S.textBaseline = 'middle';
  S.fillStyle = F.T(0.2, 0, 2, 15); S.fillText(den, NW / 2, 1792);
  O.font = FONT.heavy(132); O.textAlign = 'center'; O.textBaseline = 'middle'; O.lineWidth = 2; O.strokeStyle = INK;
  O.strokeText(den, NW / 2, 1792);
  O.restore();
  U.save(); U.globalAlpha = 0.5; U.font = FONT.heavy(132); U.textAlign = 'center'; U.textBaseline = 'middle';
  U.fillStyle = PAL.tintR; U.fillText(den, NW / 2 + 9, 1800); U.restore();
}

// ---------- sangtekst trykt på sedlen ----------
type W = {w: string; t: number; k: string; x: number; y: number; size: number; font: string; wd: number};
const layCache: Record<number, {words: W[]; h: number}> = {};
const MAXW = 930;
function layout(ctx: CanvasRenderingContext2D, li: number) {
  if (layCache[li]) return layCache[li];
  const L = LINES[li];
  const rows: {ws: W[]; w: number; h: number}[] = [];
  let row: {ws: W[]; w: number; h: number} = {ws: [], w: 0, h: 0};
  const SP = 26;
  for (const [w, t, k] of L.words) {
    let size = k === 'k' ? 190 : k === 'i' ? 92 : 108;
    const font = k === 'i' ? FONT.ital(size) : FONT.anton(size);
    ctx.font = font;
    const txt = k === 'i' ? w : w.toUpperCase();
    let wd = ctx.measureText(txt).width;
    if (k === 'k' && wd > MAXW) { size = Math.floor((size * MAXW) / wd); wd = MAXW; }
    const it: W = {w: txt, t, k, x: 0, y: 0, size, font: k === 'i' ? FONT.ital(size) : FONT.anton(size), wd};
    const lh = k === 'k' ? size * 0.96 : k === 'i' ? 104 : 110;
    if (k === 'k') {
      if (row.ws.length) rows.push(row);
      rows.push({ws: [it], w: wd, h: lh});
      row = {ws: [], w: 0, h: 0};
      continue;
    }
    if (row.ws.length && row.w + SP + wd > MAXW) { rows.push(row); row = {ws: [], w: 0, h: 0}; }
    row.w += (row.ws.length ? SP : 0) + wd; row.h = Math.max(row.h, lh); row.ws.push(it);
  }
  if (row.ws.length) rows.push(row);
  const H = rows.reduce((a, r) => a + r.h, 0);
  let y = 0;
  const words: W[] = [];
  for (const r of rows) {
    let x = NW / 2 - r.w / 2;
    for (const it of r.ws) { it.x = x; it.y = y + r.h * 0.86; x += it.wd + SP; words.push(it); }
    y += r.h;
  }
  layCache[li] = {words, h: H};
  return layCache[li];
}

export function activeLine(sc: {start: number; end: number}, t: number) {
  const cand = LINES.map((l, i) => ({l, i})).filter(({l}) => l.start >= sc.start - 0.35 && l.start < sc.end - 0.05);
  if (!cand.length) return -1;
  let a = cand[0].i;
  for (const c of cand) if (c.l.start <= t + 0.04) a = c.i;
  return a;
}

export function drawLineText(F: F) {
  const li = activeLine(F.sc, F.t);
  if (li < 0) return;
  const {O, S, U, t} = F;
  const lay = layout(O, li);
  const ZH = 462, zs = Math.min(1, ZH / lay.h);
  const top = 372 - (lay.h * zs) / 2; // blokken centreres om y≈372 (zonen 141-603) oven på scenen
  O.save(); S.save(); U.save(); F.Fl.save();
  for (const c of [O, S, U, F.Fl]) { c.translate(NW / 2, top); c.scale(zs, zs); c.translate(-NW / 2, -top); }
  O.textBaseline = 'alphabetic'; O.textAlign = 'left'; S.textBaseline = 'alphabetic'; S.textAlign = 'left'; U.textBaseline = 'alphabetic';
  for (const it of lay.words) {
    const p = cl((t - it.t) / 0.14);
    const y = top + it.y;
    const pop = 1 + 0.15 * (1 - p) * (p > 0 ? 1 : 0);
    const cx = it.x + it.wd / 2, cy = y - it.size * 0.35;
    const tr = (c: CanvasRenderingContext2D) => { c.translate(cx, cy); c.scale(pop, pop); c.translate(-cx, -cy); };
    // papir-knockout: skraveringen bag ordet ryddes, så teksten står rent oven på scenen
    if (p > 0) {
      S.save(); tr(S); S.font = it.font; S.lineJoin = 'round'; S.strokeStyle = F.T(1, 0); S.fillStyle = F.T(1, 0);
      S.lineWidth = (it.k === 'k' ? 30 : 24) * Math.min(1, p * 2.5); S.strokeText(it.w, it.x, y); S.fillText(it.w, it.x, y); S.restore();
    }
    if (it.k === 'k') {
      O.save(); tr(O); O.font = it.font; O.strokeStyle = INK; O.lineWidth = 3;
      if (p <= 0) { O.globalAlpha = 0.16; O.strokeText(it.w, it.x, y); O.restore(); continue; }
      // trykket fra venstre mod højre
      const rv = cl((t - it.t) / 0.22);
      O.beginPath(); O.rect(it.x - 20, y - it.size, (it.wd + 40) * rv, it.size * 1.3); O.clip();
      O.strokeText(it.w, it.x, y); O.restore();
      S.save(); tr(S); S.beginPath(); S.rect(it.x - 20, y - it.size, (it.wd + 40) * rv, it.size * 1.3); S.clip();
      S.font = it.font; S.fillStyle = F.T(0.06, 0, 1, 2); S.fillText(it.w, it.x, y); S.restore();
      U.save(); tr(U); U.font = it.font; U.globalAlpha = 0.75 * rv; U.fillStyle = RED; U.fillText(it.w, it.x + 10, y + 9); U.restore();
      if (F.sc.uvText) { const Fl = F.Fl; Fl.save(); tr(Fl); Fl.font = it.font; Fl.fillStyle = '#ffe14a'; Fl.globalAlpha = rv; Fl.fillText(it.w, it.x, y); Fl.restore(); }
    } else {
      if (F.sc.uvText && p > 0) { const Fl = F.Fl; Fl.save(); tr(Fl); Fl.font = it.font; Fl.fillStyle = it.k === 'i' ? '#ff6f9a' : '#c9ff5c'; Fl.globalAlpha = 0.35 + 0.65 * p; Fl.fillText(it.w, it.x, y); Fl.restore(); }
      O.save(); tr(O); O.font = it.font;
      O.fillStyle = it.k === 'i' ? RED : INK;
      O.globalAlpha = p <= 0 ? 0.13 : 0.35 + 0.65 * p;
      O.fillText(it.w, it.x, y);
      O.restore();
    }
  }
  O.restore(); S.restore(); U.restore(); F.Fl.restore();
}
