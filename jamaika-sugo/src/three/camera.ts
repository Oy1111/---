import { EV } from "../data/events";

type V3 = [number, number, number];
export type Shot = { pos: V3; look: V3; fov: number };
type Key = { t: number; dur: number; s: Shot; drift?: number };

/** Kamera i bane om et mål: afstand, højde-vinkel og azimut i grader. */
export const orbit = (look: V3, dist: number, elev: number, az: number, fov = 32): Shot => {
  const e = (elev * Math.PI) / 180;
  const a = (az * Math.PI) / 180;
  return {
    pos: [look[0] + Math.sin(a) * Math.cos(e) * dist, look[1] + Math.sin(e) * dist, look[2] + Math.cos(a) * Math.cos(e) * dist],
    look,
    fov,
  };
};

const ease = (x: number) => (x <= 0 ? 0 : x >= 1 ? 1 : x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);

/** Nøglebilleder: kameraet ANKOMMER til shot s ved tiden t (bevægelse over dur sek før). */
const K = (t: number, dur: number, s: Shot, drift = 0): Key => ({ t, dur, s, drift });

const E = EV;
const DICE: V3 = [6.85, 0.5, 5.25];
const KEYS: Key[] = [
  K(0, 0, orbit([0, 0, 0.5], 30, 86, 0, 30)),
  K(E.fordobler1 - 0.05, 1.0, orbit([0, 1.0, 0], 21, 44, 22, 32), 0.6),
  K(E.peng1, 0.55, orbit([6.4, 1.6, -1.4], 9, 34, 115, 32), 0.5),
  K(E.hen1 - 0.1, 0.5, orbit([0, 0.5, 4.1], 4.6, 16, -24, 34), 0.8),
  K(E.kontakt1 - 0.15, 0.45, orbit([-6.4, 0.2, 4.0], 11, 52, 22, 32), 0.3),
  K(E.skjuta1 - 1.0, 0.45, orbit([10.5, 1.6, 1.0], 14, 20, 30, 34), 0.6),
  K(E.skjuta1 + 0.15, 0.45, orbit([9.5, 4.2, 0.6], 12.5, 14, 60, 38), 0.4),
  K(E.liv3 - 0.1, 0.5, orbit([0, 1.0, 0.8], 15, 56, 8, 34), 0.8),
  K(E.liv4 - 0.1, 0.5, orbit([-4.0, 1.6, 6.0], 8.5, 24, -32, 32), 0.4),
  K(E.walaal - 0.25, 0.4, orbit([-1.6, 0.45, 2.6], 2.3, 18, 12, 32), 0.2),
  K(E.walaal + 1.4, 1.0, orbit([0, 1.0, 0.3], 17, 34, 10, 32), 0),
  K(E.fordobler2 - 0.35, 2.4, orbit([0, 1.0, 0.3], 17, 34, -60, 32), 0),
  K(E.fordobler2 + 0.1, 0.4, orbit(DICE, 7.5, 36, 28, 32), 0.4),
  K(E.kontakt2 - 0.15, 0.45, orbit([-6.4, 0.2, 4.0], 10, 60, -14, 32), 0.3),
  K(E.skjuta2 - 1.0, 0.45, orbit([10.5, 1.8, 1.0], 13, 14, 50, 36), 0.6),
  K(E.skjuta2 + 0.15, 0.5, orbit([8.5, 4.5, 0.2], 17, 12, 58, 40), 0.5),
  K(E.liv7 - 0.1, 0.5, orbit([1.5, 0.8, 4.5], 11, 40, 0, 34), 0.5),
  K(E.lacag2 - 0.1, 0.5, orbit([-4.0, 1.6, 6.0], 9.5, 36, -18, 34), 0.4),
  K(E.hen7, 0.9, orbit([0, 0, 0], 31, 82, 30, 34), 0.3),
  // vers 1
  K(E.satset - 0.1, 0.7, orbit([0, 1.9, -2.8], 6.5, 10, 0, 34), 0.5),
  K(E.casino - 0.15, 0.45, orbit([0, 0.4, 0.6], 3.8, 58, 12, 34), 0.5),
  K(E.allin - 0.1, 0.45, orbit([0, 0.8, 0], 16, 40, -12, 36), 0.5),
  K(E.taskforce - 0.15, 0.45, orbit([0, 0.45, 4.2], 5.2, 26, -8, 34), 0.3),
  K(E.goremal - 0.1, 0.5, orbit([0, 0.5, 4.3], 5.5, 22, 30, 34), 0.3),
  K(E.stadig1 - 0.1, 0.5, orbit([3.2, 0.5, 3.2], 7.0, 15, 45, 34), 0.6),
  K(E.sirener - 0.1, 0.4, orbit([3.2, 0.5, 3.2], 5.0, 20, 25, 38), 0.6),
  K(E.fart1 - 0.05, 0.3, orbit([3.2, 0.5, 3.2], 4.0, 12, 70, 44), 0.6),
  K(E.bagved - 0.1, 0.45, orbit([0, 0.3, 0], 13, 80, 0, 34), 0.5),
  K(E.orhoh, 1.5, orbit([0, 0.3, 0], 13, 74, -50, 34), 0),
  K(E.champagne - 0.4, 0.5, orbit([5.6, 3.0, -5.6], 11, 14, 42, 34), 0.3),
  K(E.champagne + 1.3, 0.8, orbit([1.0, 1.6, -1.0], 15, 34, 35, 38), 0.4),
  K(E.dobblet - 0.3, 0.45, orbit(DICE, 6.5, 40, -10, 32), 0.3),
  K(E.sugo - 0.12, 0.4, orbit([2.9, 5.4, 1.6], 6.5, 6, 12, 34), 0.4),
  K(E.udenfor1 - 0.25, 0.7, orbit([0, 1.2, 0], 19, 24, 30, 34), 0.5),
  K(E.habez - 1.4, 0.6, orbit([-6.9, 1.0, -6.4], 9.5, 28, -20, 32), 0.3),
  K(E.udenfor2 + 0.3, 0.5, orbit([-6.0, 1.2, -5.6], 12, 32, -6, 34), 0.3),
];

const lerp3 = (a: V3, b: V3, k: number): V3 => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];

export const camAt = (t: number): Shot => {
  let cur = KEYS[0].s;
  let since = t;
  let drift = 0;
  for (let i = 1; i < KEYS.length; i++) {
    const k = KEYS[i];
    const st = k.t - k.dur;
    if (t < st) break;
    const p = k.dur > 0 ? ease((t - st) / k.dur) : 1;
    cur = {
      pos: lerp3(cur.pos, k.s.pos, p),
      look: lerp3(cur.look, k.s.look, p),
      fov: cur.fov + (k.s.fov - cur.fov) * p,
    };
    since = t - k.t;
    drift = k.drift ?? 0;
  }
  // langsom drift/push-in mens et shot holdes
  if (since > 0 && drift > 0) {
    const d = Math.min(since, 4) * drift * 0.06;
    const dir = [cur.look[0] - cur.pos[0], cur.look[1] - cur.pos[1], cur.look[2] - cur.pos[2]];
    cur = { ...cur, pos: [cur.pos[0] + dir[0] * d * 0.5, cur.pos[1] + dir[1] * d * 0.5 + Math.sin(t * 0.7) * 0.03, cur.pos[2] + dir[2] * d * 0.5] };
  }
  return cur;
};
