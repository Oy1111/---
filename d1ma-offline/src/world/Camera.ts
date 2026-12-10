import { clamp } from "../lib";
import { TL } from "../data/events";

/** Ét take rundt om yachten: [tid, x, y, zoom] – verdenspunktet lander på skærm (540, SY). */
export const SY = 1180;
type K = [number, number, number, number];
const PH: [number, number] = [3872, 2526]; // telefonen på bordet
const HT: [number, number] = [2945, 2470]; // lugen over køjen (ansigtet)

export const KEYS: K[] = [
  [0, 1700, 620, 1.25],
  [1.9, 1720, 690, 1.38],
  [2.75, 3300, 2100, 0.55],
  [3.55, PH[0], PH[1], 11.0],
  [5.4, PH[0], PH[1], 13.0],
  [6.05, 4430, 1900, 1.0],
  [7.9, 4470, 1880, 1.12],
  [8.5, PH[0], PH[1], 12.0],
  [11.2, PH[0], PH[1], 13.5],
  [11.75, 3792, 2532, 16.0],
  [13.5, 3792, 2532, 18.0],
  [14.3, 3300, 2150, 1.0],
  [15.2, 3200, 1500, 0.8],
  [16.7, 2150, 700, 0.62],
  [17.45, PH[0], PH[1], 12.0],
  [19.3, PH[0], PH[1], 13.5],
  [20.4, 3980, 2470, 2.2],
  [21.9, 3700, 2400, 1.5],
  [22.6, 3000, 2350, 0.55],
  [24.9, 2950, 2300, 0.55],
  [25.6, 3300, 2640, 0.95],
  [26.4, 3330, 2640, 1.02],
  [26.95, PH[0], PH[1], 12.0],
  [27.9, PH[0], PH[1], 13.0],
  [28.6, HT[0], HT[1], 2.6],
  [29.4, HT[0], HT[1], 5.0],
  [30.9, 2942, 2466, 6.8],
  [32.0, 3046, 2462, 8.0],
  [33.3, 3046, 2510, 8.4],
  [34.0, 3044, 2510, 8.6],
  [34.7, 2350, 2520, 0.85],
  [36.0, 2300, 2560, 0.8],
  [36.55, PH[0], PH[1], 12.5],
  [39.2, PH[0], PH[1], 14.0],
  [39.9, PH[0], PH[1], 14.4],
  [40.8, 1760, 2690, 2.0],
  [41.6, 1740, 2720, 2.3],
  [42.3, 1715, 2880, 2.6],
  [44.3, 1730, 2850, 2.2],
  [45.2, 1500, 1650, 0.9],
  [46.4, 1600, 1620, 1.0],
  [47.2, 4140, 2520, 3.2],
  [48.0, 4150, 2515, 3.5],
  [48.7, 4210, 2330, 3.4],
  [49.3, 4210, 2330, 3.7],
  [49.9, 2600, 300, 0.7],
  [50.85, 2500, 350, 0.75],
  [51.7, 3860, 2720, 1.5],
  [55.0, 3860, 2700, 1.25],
];

const sm = (x: number) => {
  const c = clamp(x);
  return c * c * (3 - 2 * c);
};

export const camAt = (t: number) => {
  let i = 0;
  while (i < KEYS.length - 2 && KEYS[i + 1][0] <= t) i++;
  const [t0, x0, y0, z0] = KEYS[i];
  const [t1, x1, y1, z1] = KEYS[i + 1];
  const u = sm((t - t0) / (t1 - t0));
  const z = Math.exp(Math.log(z0) + (Math.log(z1) - Math.log(z0)) * u);
  let w = u;
  if (Math.abs(Math.log(z1 / z0)) > 0.5) w = (1 / z0 - 1 / z) / (1 / z0 - 1 / z1);
  const d = 1 / Math.sqrt(z);
  const cx = x0 + (x1 - x0) * w + Math.sin(t * 0.7) * 7 * d + Math.sin(t * 1.9) * 2 * d;
  const cy = y0 + (y1 - y0) * w + Math.cos(t * 0.6) * 6 * d;
  // fart (til smear på whip-pans): skærm-pixels pr. sekund
  const speed = (Math.hypot(x1 - x0, y1 - y0) * Math.min(z0, z1)) / Math.max(0.2, t1 - t0) * (u > 0.05 && u < 0.95 ? 1 : 0);
  return { cx, cy, z, speed };
};

export const _unused = TL;
