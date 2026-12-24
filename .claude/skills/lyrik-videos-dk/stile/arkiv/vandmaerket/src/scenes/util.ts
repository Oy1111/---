import {LINES, TOTAL} from '../data/timing';
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå]/g, '');
export const L = (li: number) => LINES[li].start;
export const at = (li: number, w: string, nth = 0) => {
  const m = LINES[li].words.filter(([ww]) => norm(ww) === norm(w));
  if (!m.length) throw new Error(`ord ikke fundet: ${w} i linje ${li}`);
  return m[Math.min(nth, m.length - 1)][1];
};
export const span = (a: number, b: number) => ({start: a === 0 ? 0 : L(a) - 0.12, end: b + 1 < LINES.length ? L(b + 1) - 0.12 : TOTAL});
let n = 0;
export const serial = (k: number) => `BM ${String(17 + k * 3).padStart(3, '0')} ${String(400 + k * 37).padStart(3, '0')}`;
export const noteCam = (lt: number, dx = 0) => ({x: 540 + Math.sin(lt * 0.7) * 4 + dx, y: 960 + Math.sin(lt * 0.5 + 1) * 5, s: 1.0 + Math.min(lt, 4) * 0.008, r: Math.sin(lt * 0.4) * 0.004});
export {n};
