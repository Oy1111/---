import { T } from "./Light";
import { LINES, L, WT } from "../data/timing";
import { clamp } from "../lib";
import { Cast, CarState } from "./Car";
import { beatPulse, speed, zCar, carX } from "./Motion";

const sm = (x: number) => {
  const c = clamp(x);
  return c * c * (3 - 2 * c);
};
const on = (t: number, a: number, d = 0.3) => sm((t - a) / d);
const win = (t: number, a: number, b: number, d = 0.25) => on(t, a, d) * (1 - on(t, b, d));

/** mund-bevægelse synket til ordtider i bestemte linjer */
const talkLines = (t: number, lines: number[]) => {
  let v = 0;
  for (const li of lines) {
    const ws = LINES[li];
    if (!ws) continue;
    for (let i = 0; i < ws.length; i++) {
      const d = t - ws[i].t;
      const len = i + 1 < ws.length ? Math.min(0.35, ws[i + 1].t - ws[i].t) : 0.35;
      if (d >= -0.02 && d < len) v = Math.max(v, Math.sin(clamp(d / len) * Math.PI) * 0.8);
    }
  }
  return v;
};

export const castAt = (t: number): Cast => {
  const hisLines = [0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18];
  const laugh = win(t, L(8) + 0.1, L(9) - 0.1);
  const smileHer = Math.max(0.35, laugh * 0.9, win(t, T.smiler - 0.1, T.whip + 0.4) * 1.0, win(t, L(2), T.inCar) * 0.7, win(t, T.hook, 60) * 0.8);
  return {
    him: {
      smile: Math.max(0.3, laugh * 0.95, win(t, WT(2, "cool") - 0.1, L(3) + 0.6) * 0.9, win(t, WT(0, "drengesind"), L(1)) * 0.8),
      talk: talkLines(t, hisLines) * (1 - win(t, T.skrige, T.natten + 0.4)),
      shades: 1 - on(t, T.sol + 0.3, 0.5),
      look: t > L(2) && t < T.inCar ? -0.9 : t > L(7) && t < L(8) ? -0.8 : 0.15 * Math.sin(t * 0.7),
      tilt: Math.sin(t * 1.3) * 2 + (t > L(7) && t < L(8) + 0.5 ? -6 : 0),
      shout: win(t, T.skrige - 0.05, T.natten + 0.3, 0.12),
      leanOut: win(t, L(18) - 0.2, T.natten + 0.3),
    },
    her: {
      seat: t >= T.inCar ? 1 : 0,
      smile: smileHer,
      talk: talkLines(t, [2, 14]) * (t < T.inCar || (t > L(14) && t < T.whip + 0.6) ? 1 : 0),
      wind: on(t, WT(4, "ned"), 0.5) * (t < T.whip ? 1 : 0.35) + win(t, T.hook - 0.4, 60) * 0.6,
      glitter: win(t, WT(9, "glinser") - 0.05, L(11), 0.2) + win(t, T.sved, T.krop + 0.6) * 0.5,
      sweat: on(t, T.sved - 0.1, 0.4),
      lean: win(t, WT(7, "hende") - 0.1, L(8) + 0.6, 0.35) + win(t, T.ting, T.cruiser, 0.4) * 0.7,
      look: t > L(7) && t < L(9) ? 0.9 : t > T.smiler && t < T.whip ? 0.5 : 0,
      tilt: Math.sin(t * 1.1 + 1) * 3,
      armsUp: win(t, T.hook - 0.3, 60, 0.6) * (0.75 + 0.25 * Math.sin(t * 6.4)),
      sway: t > T.hook ? (t > T.side1 - 0.1 && t < T.side2 + 0.6 ? Math.sin((t - T.side1) * Math.PI * 2 * 1.02) : Math.sin(t * Math.PI * 2.05) * 0.4) : 0,
      roof: on(t, T.natten + 0.2, 0.6),
    },
  };
};

export const carStateAt = (t: number): CarState => {
  const v = speed(t);
  const bp = beatPulse(t);
  const burnShake = win(t, T.burn - 0.05, T.go + 0.9, 0.1);
  const hydro = t > T.hook ? Math.max(0, Math.sin((t - T.hook) * Math.PI * 2 * 1.025)) * 0.03 : 0;
  // "op og ned": hydraulik
  const opned = win(t, T.op - 0.05, T.ned + 0.5, 0.12);
  const opY = opned * (t < T.ned ? 0.35 * on(t, T.op - 0.05, 0.15) : 0.35 - 0.5 * on(t, T.ned - 0.05, 0.12));
  const hotBump = [...T.hots].reduce((m, h) => Math.max(m, t >= h && t < h + 0.3 ? Math.exp(-(t - h) * 12) : 0), 0);
  return {
    x: carX(t),
    z: zCar(t),
    bounce: bp * 0.012 * (t > T.volume ? 1 : 0.3) + hydro + Math.max(-0.15, opY) + hotBump * 0.06 + Math.sin(t * 47) * 0.006 * burnShake,
    roll: (t > T.side1 - 0.1 && t < T.side2 + 0.6 ? Math.sin((t - T.side1) * Math.PI * 2 * 1.02) * 0.06 : 0) + Math.sin(t * 31) * 0.01 * burnShake,
    pitch: -0.012 * on(t, T.go, 0.3) * (1 - on(t, T.go + 1.2, 0.8)) + opned * 0.02 * Math.sin((t - T.op) * 8),
    wheelRot: zCar(t) / 0.33 + (t > T.burn - 0.05 && t < T.go + 0.6 ? t * 40 : 0),
    windowDown: on(t, L(4) + 0.05, WT(4, "ned") - L(4) + 0.2),
    fog: win(t, WT(15, "dugger") - 0.35, T.smukt, 0.45),
    heart: on(t, T.ting - 0.15, 0.9),
    heads: on(t, T.whip, 0.2),
    recline: on(t, WT(3, "sædet"), 0.4) * (1 - on(t, T.hook - 0.5, 0.6)),
  };
  void v;
};
