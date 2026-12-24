// Beat-kamera: zoom-puls på hvert beat, ryst på downbeats og nøgleord. Alt er deterministisk (kun t).
import {BEATS, DOWNBEATS, LINES} from '../data/timing';

export const HOOK_T = LINES[16].start - 0.15; // hooket starter (BAGMAND)
export const KEYS: number[] = LINES.flatMap((l) => l.words.filter((w) => w[2] === 'k').map((w) => w[1]));
const last = (arr: number[], t: number) => {
  let r = -99;
  for (const b of arr) { if (b <= t + 0.001) r = b; else break; }
  return r;
};
export const nearest = (arr: number[], t: number) => arr.reduce((a, b) => (Math.abs(b - t) < Math.abs(a - t) ? b : a), arr[0]);
const n1 = (x: number) => Math.sin(x * 1.7) * 0.5 + Math.sin(x * 3.1 + 1.3) * 0.3 + Math.sin(x * 5.9 + 2.1) * 0.2;

export type BeatCam = {z: number; x: number; y: number; r: number; hit: number; kick: number};
export function beatCam(t: number): BeatCam {
  const hook = t >= HOOK_T ? 1 : 0;
  let z = 0, sh = 0, r = 0, hit = 0;
  const b = last(BEATS, t);
  const eb = Math.exp(-(t - b) / 0.09);
  z += (0.012 + 0.01 * hook) * eb;
  const d = last(DOWNBEATS, t);
  const ed = Math.exp(-(t - d) / 0.13);
  z += (0.016 + 0.014 * hook) * ed; sh += (5 + 7 * hook) * ed;
  const k = last(KEYS, t);
  const ek = Math.exp(-(t - k) / 0.16);
  z += 0.05 * ek; sh += 18 * ek; hit = ek;
  r += 0.014 * ek * (Math.floor(k * 7) % 2 ? 1 : -1);
  // håndholdt drift
  const x = sh * n1(t * 41) + Math.sin(t * 0.9) * 3;
  const y = sh * n1(t * 37 + 5) + Math.sin(t * 0.7 + 2) * 3;
  r += sh * 0.0009 * n1(t * 29 + 9) + Math.sin(t * 0.5) * 0.002;
  return {z, x, y, r, hit, kick: Math.max(eb, ed)};
}
