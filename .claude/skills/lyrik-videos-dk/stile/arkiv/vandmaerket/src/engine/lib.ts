import type {F} from './frame';
import {WIN} from './paper';
import {INK, RED} from './note';

export const WC = {x: WIN.x + WIN.w / 2, y: WIN.y + WIN.h / 2}; // vinduets centrum (540, 1174)
export const cl = (x: number, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const ease = (x: number) => { x = cl(x); return x * x * (3 - 2 * x); };
export const eo = (x: number) => 1 - Math.pow(1 - cl(x), 3); // ease-out
export const ei = (x: number) => Math.pow(cl(x), 2.2);
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
export const pop = (t: number, t0: number, d = 0.25) => eo((t - t0) / d); // 0 -> 1 fra ordtiden
export const back = (x: number) => { x = cl(x); const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
export const wob = (t: number, f = 1, s = 0) => Math.sin(t * f * 6.283 + s) * 0.6 + Math.sin(t * f * 3.91 + s * 1.7) * 0.4;

// Kamera inde i vinduet: verdenspunkt (cx,cy) i vinduets midte, zoom z, dybde d (1 = hovedplan, <1 fjernt, >1 nært)
export function view(F: F, layer: number, cx: number, cy: number, z: number, d = 1, period = 7) {
  cx += F.mv.x * d; cy += F.mv.y * d; z += F.mv.z; // scenens kamerabevægelse med parallakse
  const zd = 1 + (z - 1) * d;
  const m = new DOMMatrix().translate(WC.x, WC.y).scale(zd).translate(-(WC.x + (cx - WC.x) * d), -(WC.y + (cy - WC.y) * d));
  F.layer(layer, m, period);
}

// ---------- tone-gradienter (kun R-kanalen varierer, så vinkel/mønster bevares) ----------
export function lg(F: F, x0: number, y0: number, x1: number, y1: number, stops: [number, number][], ang: number, pat = 0, prm = 0) {
  const g = F.S.createLinearGradient(x0, y0, x1, y1);
  for (const [p, tn] of stops) g.addColorStop(p, F.T(tn, ang, pat, prm));
  return g;
}
export function rg(F: F, x: number, y: number, r0: number, r1: number, stops: [number, number][], ang: number, pat = 0, prm = 0) {
  const g = F.S.createRadialGradient(x, y, r0, x, y, r1);
  for (const [p, tn] of stops) g.addColorStop(p, F.T(tn, ang, pat, prm));
  return g;
}
export const path = (c: CanvasRenderingContext2D, pts: number[][], close = true) => {
  c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); if (close) c.closePath();
};
export function poly(F: F, pts: number[][], fill: string | CanvasGradient, lw = 2.2) {
  path(F.S, pts); F.S.fillStyle = fill; F.S.fill();
  if (lw > 0) { path(F.O, pts); F.O.strokeStyle = INK; F.O.lineWidth = lw; F.O.lineJoin = 'round'; F.O.stroke(); }
}
export function stroke(F: F, pts: number[][], lw = 2, col = INK, close = false) {
  path(F.O, pts, close); F.O.strokeStyle = col; F.O.lineWidth = lw; F.O.lineJoin = 'round'; F.O.lineCap = 'round'; F.O.stroke();
}
// mørkere (skygge) uden at ødelægge vinkel/mønster: multiply med rgb(k,255,255)
export function shade(F: F, draw: (c: CanvasRenderingContext2D) => void, k: number) {
  const S = F.S; S.save(); S.globalCompositeOperation = 'multiply';
  S.fillStyle = `rgb(${Math.round(255 * (1 - k))},255,255)`; draw(S); S.restore();
}
export function shadeG(F: F, draw: (c: CanvasRenderingContext2D, g: (stops: [number, number][], x0: number, y0: number, x1: number, y1: number, rad?: number) => CanvasGradient) => void) {
  const S = F.S; S.save(); S.globalCompositeOperation = 'multiply';
  const g = (stops: [number, number][], x0: number, y0: number, x1: number, y1: number, rad?: number) => {
    const gr = rad ? S.createRadialGradient(x0, y0, 0, x0, y0, rad) : S.createLinearGradient(x0, y0, x1, y1);
    for (const [p, k] of stops) gr.addColorStop(p, `rgb(${Math.round(255 * (1 - k))},255,255)`);
    return gr;
  };
  draw(S, g); S.restore();
}
// lysere: screen med rgb(k,0,0)
export function light(F: F, x: number, y: number, r: number, k: number) {
  const S = F.S; S.save(); S.globalCompositeOperation = 'screen';
  const g = S.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, `rgb(${Math.round(255 * k)},0,0)`); g.addColorStop(1, 'rgb(0,0,0)');
  S.fillStyle = g; S.fillRect(x - r, y - r, r * 2, r * 2); S.restore();
}

// ---------- guld-folie: alt der lyser (vinduer, lamper, sol, glimt) ----------
export function foil(F: F, draw: (c: CanvasRenderingContext2D) => void, t: number, x0 = 0, y0 = 0, x1 = 300, y1 = 300, alpha = 1) {
  const O = F.O; O.save();
  const g = O.createLinearGradient(x0, y0, x1, y1);
  const sh = (t * 0.35) % 1;
  g.addColorStop(0, '#9c7430'); g.addColorStop(cl(sh - 0.12), '#c99c4a'); g.addColorStop(cl(sh), '#fbe9b0'); g.addColorStop(cl(sh + 0.12), '#c99c4a'); g.addColorStop(1, '#8a6528');
  O.fillStyle = g; O.globalAlpha = alpha; draw(O); O.restore();
}
export function foilGlow(F: F, x: number, y: number, r: number, a = 0.5) {
  const O = F.O; O.save(); O.globalCompositeOperation = 'source-over';
  const g = O.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, `rgba(255,226,150,${a})`); g.addColorStop(1, 'rgba(255,210,120,0)');
  O.fillStyle = g; O.fillRect(x - r, y - r, r * 2, r * 2); O.restore();
}

// ---------- stempel i rødt blæk ----------
export function stamp(F: F, txt: string, x: number, y: number, size: number, rot: number, k: number, font = 'Anton', col = RED) {
  if (k <= 0) return;
  const O = F.O; O.save(); O.translate(x, y); O.rotate(rot);
  const s = 1 + (1 - eo(k)) * 0.8; O.scale(s, s);
  O.globalAlpha = cl(k * 3) * 0.92;
  O.font = `${size}px ${font}`; O.textAlign = 'center'; O.textBaseline = 'middle';
  const w = O.measureText(txt).width;
  O.strokeStyle = col; O.lineWidth = size * 0.07; O.fillStyle = col;
  O.strokeRect(-w / 2 - size * 0.25, -size * 0.62, w + size * 0.5, size * 1.24);
  O.lineWidth = size * 0.025; O.strokeRect(-w / 2 - size * 0.34, -size * 0.72, w + size * 0.68, size * 1.44);
  O.fillText(txt, 0, size * 0.04);
  // slidt blæk: huller i stemplet
  O.globalCompositeOperation = 'destination-out';
  for (let i = 0; i < 70; i++) {
    const a = Math.sin(i * 12.9898 + size) * 43758.5453, b = Math.sin(i * 78.233 + size) * 12543.13;
    const px = ((a - Math.floor(a)) - 0.5) * (w + size * 0.6), py = ((b - Math.floor(b)) - 0.5) * size * 1.4;
    O.beginPath(); O.arc(px, py, 1 + (i % 4), 0, 7); O.fill();
  }
  O.restore();
}

// ---------- seddelbundt / pengestak (3D kasse med bånd) ----------
export function box(F: F, x: number, y: number, w: number, h: number, dx: number, dy: number, tones: {top: number; front: number; side: number}, angs = {top: 20, front: 90, side: 45}, lw = 2) {
  // forside (x,y)-(x+w,y+h); top bagud med forskydning (dx,dy) (dy negativ = opad)
  poly(F, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], lg(F, x, y, x, y + h, [[0, tones.front], [1, Math.max(0, tones.front - 0.18)]], angs.front), lw);
  poly(F, [[x, y], [x + dx, y + dy], [x + w + dx, y + dy], [x + w, y]], F.T(tones.top, angs.top), lw);
  if (dx > 0) poly(F, [[x + w, y], [x + w + dx, y + dy], [x + w + dx, y + h + dy], [x + w, y + h]], lg(F, x + w, y, x + w + dx, y, [[0, tones.side], [1, tones.side - 0.1]], angs.side), lw);
  else poly(F, [[x, y], [x + dx, y + dy], [x + dx, y + h + dy], [x, y + h]], lg(F, x + dx, y, x, y, [[0, tones.side - 0.1], [1, tones.side]], angs.side), lw);
}
export function bundle(F: F, x: number, y: number, w: number, h: number, dx: number, dy: number, lit = 0.85) {
  // en bundt sedler set skråt ovenfra, med papirbånd
  box(F, x, y, w, h, dx, dy, {top: lit, front: lit - 0.25, side: lit - 0.4}, {top: 0, front: 0, side: 90}, 1.6);
  // sedlernes kanter på forsiden
  const O = F.O; O.save(); O.strokeStyle = INK; O.lineWidth = 0.8; O.globalAlpha = 0.7;
  for (let k = 4; k < h; k += 4) { O.beginPath(); O.moveTo(x + 2, y + k); O.lineTo(x + w - 2, y + k); O.stroke(); }
  O.restore();
  // båndet
  const bx = x + w * 0.42, bw = w * 0.16;
  poly(F, [[bx, y], [bx + bw, y], [bx + bw, y + h], [bx, y + h]], F.T(0.95, 0), 1.2);
  poly(F, [[bx, y], [bx + dx, y + dy], [bx + bw + dx, y + dy], [bx + bw, y]], F.T(0.97, 0), 1.2);
  // pålydende-mærke på toppen
  O.save(); O.fillStyle = INK; O.globalAlpha = 0.55; O.font = `${Math.max(8, h * 0.6)}px P900`; O.textAlign = 'center'; O.textBaseline = 'middle';
  O.setTransform(O.getTransform().translate(x + dx * 0.5 + w * 0.2, y + dy * 0.5).scale(1, 0.5));
  O.fillText('1000', 0, 0); O.restore();
}

// ---------- figur (hætte/kasket), set forfra/bagfra eller i profil ----------
export type Fig = {x: number; y: number; h: number; side?: number; cap?: boolean; hood?: boolean; tone?: number; rim?: number; face?: number; arm?: number; woman?: boolean};
export function figure(F: F, o: Fig) {
  const {x, y, h} = o; const s = h / 100; const tone = o.tone ?? 0.22; const rim = o.rim ?? 1;
  const S = F.S; const sd = o.side ?? 0; // -1..1 drejning
  const P = (pts: number[][]) => pts.map(([a, b]) => [x + a * s, y + b * s]);
  // krop (jakke/hættetrøje) fra skuldre til hofte, ben
  const body = P([[-17 + sd * 3, -66], [17 + sd * 3, -66], [22, -48], [20, -12], [11, -10], [10, 0], [2, 0], [0, -26], [-2, 0], [-10, 0], [-11, -10], [-20, -12], [-22, -48]]);
  poly(F, body, lg(F, x - 22 * s, 0, x + 22 * s, 0, [[0, tone + 0.15 * rim], [0.5, tone], [1, tone - 0.1]], 75), 2);
  // ærmer
  poly(F, P([[-20, -60], [-26, -34], [-24, -18], [-19, -19], [-18, -40]]), F.T(tone - 0.05, 80), 1.6);
  poly(F, P([[20, -60], [26, -34], [24, -18], [19, -19], [18, -40]]), F.T(tone - 0.08, 100), 1.6);
  // hoved
  const hx = x + sd * 4 * s, hy = y - 76 * s;
  S.fillStyle = rg(F, hx - 3 * s, hy - 3 * s, 1, 10 * s, [[0, Math.min(0.9, tone + 0.35 * rim)], [1, tone]], 30, 3);
  S.beginPath(); S.ellipse(hx, hy, 8.5 * s, 10 * s, 0, 0, 7); S.fill();
  const O = F.O; O.strokeStyle = INK; O.lineWidth = 2; O.beginPath(); O.ellipse(hx, hy, 8.5 * s, 10 * s, 0, 0, 7); O.stroke();
  if (o.hood) {
    poly(F, P([[-13 + sd * 4, -74], [-11 + sd * 4, -88], [0 + sd * 4, -93], [11 + sd * 4, -88], [13 + sd * 4, -74], [12 + sd * 4, -64], [-12 + sd * 4, -64]]), lg(F, x - 13 * s, 0, x + 13 * s, 0, [[0, tone + 0.1], [1, tone - 0.08]], 60), 2);
    if (o.face !== undefined) { S.fillStyle = F.T(0.05, 0); S.beginPath(); S.ellipse(hx + sd * 2 * s, hy + 2 * s, 6 * s, 7.5 * s, 0, 0, 7); S.fill(); }
  }
  if (o.cap) {
    poly(F, P([[-9 + sd * 4, -82], [-7 + sd * 4, -89], [3 + sd * 4, -91], [10 + sd * 4, -86], [10 + sd * 4, -81]]), F.T(tone - 0.05, 10), 1.6);
    poly(F, P([[sd >= 0 ? 6 : -6, -82], [sd >= 0 ? 20 : -20, -80], [sd >= 0 ? 18 : -18, -78], [sd >= 0 ? 5 : -5, -79]].map(([a, b]) => [a + sd * 4, b])), F.T(tone - 0.08, 10), 1.4);
  }
  // kontaktskygge
  shade(F, (c) => { c.beginPath(); c.ellipse(x, y + 1 * s, 24 * s, 4 * s, 0, 0, 7); c.fill(); }, 0.35);
}

// ---------- konkurrence-fri bil (ingen logoer): side- eller bagfra ----------
export function carSide(F: F, x: number, y: number, w: number, tone = 0.45, ang = 0) {
  const s = w / 100;
  const P = (pts: number[][]) => pts.map(([a, b]) => [x + a * s, y + b * s]);
  poly(F, P([[0, -10], [3, -18], [20, -21], [33, -33], [62, -33], [78, -21], [97, -18], [100, -10], [98, -4], [2, -4]]), lg(F, 0, y - 33 * s, 0, y, [[0, tone + 0.3], [0.5, tone], [1, tone - 0.2]], ang), 2.2);
  poly(F, P([[24, -21], [35, -31], [48, -31], [48, -21]]), lg(F, x + 24 * s, 0, x + 48 * s, 0, [[0, 0.75], [1, 0.55]], 35), 1.6);
  poly(F, P([[51, -21], [51, -31], [61, -31], [74, -21]]), lg(F, x + 51 * s, 0, x + 74 * s, 0, [[0, 0.7], [1, 0.5]], 35), 1.6);
  for (const wx of [20, 80]) {
    F.S.fillStyle = rg(F, x + wx * s, y - 4 * s, 1, 9 * s, [[0, 0.5], [0.6, 0.15], [1, 0.05]], 0, 2, 9);
    F.center(9, x + wx * s, y - 4 * s);
    F.S.beginPath(); F.S.arc(x + wx * s, y - 4 * s, 9 * s, 0, 7); F.S.fill();
    F.O.beginPath(); F.O.arc(x + wx * s, y - 4 * s, 9 * s, 0, 7); F.O.lineWidth = 2; F.O.strokeStyle = INK; F.O.stroke();
    F.O.beginPath(); F.O.arc(x + wx * s, y - 4 * s, 4.5 * s, 0, 7); F.O.stroke();
  }
  shade(F, (c) => { c.beginPath(); c.ellipse(x + 50 * s, y + 4 * s, 52 * s, 4 * s, 0, 0, 7); c.fill(); }, 0.4);
}

// ---------- tekst inde i verdenen (skilte, sedler) ----------
export function label(F: F, txt: string, x: number, y: number, size: number, opt: {font?: string; col?: string; align?: CanvasTextAlign; rot?: number; alpha?: number; sx?: number} = {}) {
  const O = F.O; O.save(); O.translate(x, y); if (opt.rot) O.rotate(opt.rot); if (opt.sx) O.scale(opt.sx, 1);
  O.font = `${size}px ${opt.font || 'Anton'}`; O.textAlign = opt.align || 'center'; O.textBaseline = 'middle';
  O.fillStyle = opt.col || INK; O.globalAlpha = opt.alpha ?? 1; O.fillText(txt, 0, 0); O.restore();
}
// graveret skrift i S (linjefyldt) + kontur
export function engrText(F: F, txt: string, x: number, y: number, size: number, tone = 0.1, font = 'Anton', pat = 1, prm = 2, ang = 0) {
  F.S.save(); F.S.font = `${size}px ${font}`; F.S.textAlign = 'center'; F.S.textBaseline = 'middle'; F.S.fillStyle = F.T(tone, ang, pat, prm); F.S.fillText(txt, x, y); F.S.restore();
  F.O.save(); F.O.font = `${size}px ${font}`; F.O.textAlign = 'center'; F.O.textBaseline = 'middle'; F.O.strokeStyle = INK; F.O.lineWidth = Math.max(1.5, size * 0.018); F.O.strokeText(txt, x, y); F.O.restore();
}
// partikler (støv/sne) deterministisk
export function particles(F: F, n: number, seed: number, t: number, area: number[], draw: (x: number, y: number, k: number, i: number) => void) {
  const [x0, y0, w, h] = area;
  for (let i = 0; i < n; i++) {
    const a = Math.sin(i * 12.9898 + seed) * 43758.5453, b = Math.sin(i * 78.233 + seed * 3.1) * 12543.13, c = Math.sin(i * 39.425 + seed) * 2341.7;
    const fa = a - Math.floor(a), fb = b - Math.floor(b), fc = c - Math.floor(c);
    draw(x0 + fa * w, y0 + fb * h, fc, i);
  }
}
