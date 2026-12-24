// FIN – finish-laget fra lyrik-videos-dk / stil-overgange (template/fin.js), porteret til Remotion.
// Kirkevinduet er "glat" 2,5D (twos ≤ 0,08): kamera og objekter på 1'ere, men bob på hver ottendedel,
// punch på nøgleord, drop-shake på landinger, gate-weave og langsom drift, så der sker noget i ~70 % af frames.
import { BEATS } from "./data/timing";

/** mulberry32 – samme som FIN.R */
export const R = (s: number) => () => {
  s |= 0;
  s = (s + 0x6d2b79f5) | 0;
  let t = Math.imul(s ^ (s >>> 15), 1 | s);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};

/** kamera-bob: nyt lille spring (2-4 px) på hvert beat (ottendedel), punch på nøgleord (acc) */
export function bob(t: number, acc: number[], amp = 1) {
  let i = -1;
  for (let k = 0; k < BEATS.length; k++) if (BEATS[k] <= t + 1e-4) i = k;
  const r = R(i * 977 + 3);
  let dy = (r() - 0.5) * 7 * amp,
    dx = (r() - 0.5) * 4 * amp,
    rot = (r() - 0.5) * 0.0018 * amp,
    s = 1;
  if (i >= 0 && (t - BEATS[i]) * 30 < 1) dy += 4 * amp;
  for (const a of acc) {
    const d = (t - a) * 30;
    if (d >= 0 && d < 7) {
      const q = [1, 0.72, 0.48, 0.3, 0.16, 0.07, 0.02][Math.floor(d)];
      s += 0.03 * q;
      dy -= 12 * q;
      rot += 0.004 * q * (i % 2 ? 1 : -1);
    }
  }
  return { dx, dy, rot, s };
}

/** gate weave: filmen ryster en smule i projektoren (1'ere) */
export function weave(t: number, amp = 1) {
  const r = R(Math.round(t * 30) * 421 + 7);
  return { dx: (r() - 0.5) * 2.4 * amp, dy: (r() - 0.5) * 3.4 * amp };
}

/** drop-shake: ev = [[tid, amplitude px]] */
export function shake(t: number, ev: [number, number][]) {
  let dx = 0,
    dy = 0,
    ro = 0;
  for (const [te, a] of ev) {
    const d = t - te;
    if (d >= 0 && d < 0.5) {
      const e = Math.exp(-d * 8);
      dy += a * e * Math.cos(d * 58);
      dx += a * 0.45 * e * Math.sin(d * 43);
      ro += a * 0.0007 * e * Math.sin(d * 37);
    }
  }
  return { dx, dy, rot: ro };
}

/** beat-bounce (squash/stretch) toppet på hvert slag */
export function bounce(t: number, amt = 0.03) {
  let p = 9;
  for (const b of BEATS) if (b <= t) p = t - b;
  const e = Math.exp(-p * 9);
  return { sx: 1 - amt * 0.6 * e, sy: 1 + amt * e };
}

/** langsom drift: kameraet står aldrig helt stille */
export function drift(t: number) {
  return {
    dx: Math.sin(t * 0.37) * 9 + Math.sin(t * 0.91 + 1) * 4,
    dy: Math.cos(t * 0.29) * 7,
    s: 1.018 + 0.012 * Math.sin(t * 0.43),
  };
}
