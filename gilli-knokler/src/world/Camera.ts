import { clamp } from "../lib";
import { wordTimes } from "../data/timing";

/** Ét take gennem bebyggelsen: [tid, x, y, zoom] – verdenspunktet lander på skærm (540, SY). */
export const SY = 1180;
type K = [number, number, number, number];
const w = (l: number, s: string, fb: number, i = 0) => wordTimes(l, s)[i] ?? fb;

export const keys = (): K[] => {
  const sorte = w(0, "sorte", 3.3), gjort = w(1, "gjort", 5.1), fuck = w(2, "fuck", 6.8), gor = w(3, "gør", 8.65), ghetto = w(3, "ghetto", 9.9);
  const stadig = w(4, "stadig", 10.4), og = w(5, "og", 12.2), deA = w(6, "de", 14.05), det = w(7, "det", 15.9), skud = w(8, "skud", 17.7);
  const menn = w(9, "mennesker", 19.6), gud = w(9, "gud", 20.5), imens = w(10, "imens", 21.45), saa = w(11, "så", 23.2), aeldre = w(12, "de", 25.06);
  const om = w(13, "om", 26.2), sedler = w(14, "sedler", 27.67), taenk = w(15, "tænk", 28.85), selvom = w(17, "selvom", 31.7), at = w(18, "at", 34.76);
  const kn = w(19, "knokler", 36.5), taenker = w(20, "tænker", 38.46), jeg = w(21, "jeg", 41.87), falsk = w(21, "falsk", 44.87), ogj = w(22, "og", 45.8);
  const forv = w(23, "for", 49.07), omkr = w(23, "omkring", 52.0);
  return [
    [0, 900, 1500, 0.4],
    [sorte - 1.3, 900, 1700, 0.5],
    [sorte - 0.25, 440, 2342, 3.1],
    [gjort - 0.35, 450, 2345, 3.3],
    [gjort - 0.05, 870, 2380, 3.0],
    [fuck - 0.35, 880, 2380, 3.2],
    [fuck - 0.05, 1205, 2350, 1.95],
    [gor - 0.35, 1210, 2350, 2.1],
    [gor - 0.05, 1480, 1980, 1.15],
    [ghetto - 0.1, 1480, 1960, 1.05],
    [stadig - 0.35, 1400, 1700, 0.55],
    [stadig + 0.05, 1820, 2560, 1.55],
    [og - 0.3, 2080, 2580, 1.65],
    [og, 2250, 2620, 0.85],
    [deA - 0.3, 2350, 2600, 0.95],
    [deA, 2690, 2560, 1.25],
    [det - 0.35, 2700, 2420, 1.35],
    [det, 3430, 2430, 1.65],
    [skud - 0.35, 3440, 2430, 1.85],
    [skud - 0.05, 4260, 2330, 1.45],
    [menn - 0.2, 4270, 2330, 1.6],
    [gud - 0.1, 4300, -420, 0.62],
    [imens - 0.35, 4300, -380, 0.66],
    [imens + 0.05, 5320, 2260, 0.98],
    [saa - 0.3, 5340, 2250, 1.08],
    [saa + 0.05, 6300, 2520, 1.3],
    [aeldre - 0.3, 6310, 2520, 1.45],
    [aeldre, 6980, 2530, 1.6],
    [om - 0.3, 7000, 2500, 1.7],
    [om + 0.05, 7300, 2150, 1.15],
    [sedler - 0.35, 7330, 2150, 1.2],
    [sedler, 8310, 2410, 1.75],
    [taenk - 0.35, 8310, 2410, 2.0],
    [taenk, 8950, 2390, 2.35],
    [selvom - 0.35, 8950, 2390, 2.7],
    [selvom, 9620, 2420, 0.95],
    [at - 0.35, 9820, 2440, 1.05],
    [at, 10400, 2470, 1.45],
    [kn - 0.25, 10400, 2420, 1.85],
    [kn, 11800, 2260, 0.62],
    [taenker - 0.3, 11800, 2250, 0.68],
    [taenker + 0.1, 11800, 2050, 0.78],
    [jeg - 0.35, 11780, 2100, 0.85],
    [jeg + 0.1, 11520, 2560, 1.25],
    [falsk - 0.2, 11450, 2560, 1.3],
    [falsk + 0.2, 11250, 2540, 1.2],
    [ogj - 0.3, 11300, 2540, 1.2],
    [ogj + 0.1, 12500, 2420, 1.3],
    [forv - 0.35, 12480, 2420, 1.4],
    [forv + 0.1, 12440, 2500, 1.95],
    [omkr - 0.3, 12440, 2500, 2.2],
    [omkr + 0.5, 11850, 1150, 0.4],
    [55, 11850, 1100, 0.37],
  ];
};

const sm = (x: number) => {
  const c = clamp(x);
  return c * c * (3 - 2 * c);
};

let CACHE: K[] | null = null;
export const camAt = (t: number) => {
  const KEYS = CACHE ?? (CACHE = keys());
  let i = 0;
  while (i < KEYS.length - 2 && KEYS[i + 1][0] <= t) i++;
  const [t0, x0, y0, z0] = KEYS[i];
  const [t1, x1, y1, z1] = KEYS[i + 1];
  const u = sm((t - t0) / Math.max(0.01, t1 - t0));
  const z = Math.exp(Math.log(z0) + (Math.log(z1) - Math.log(z0)) * u);
  let wgt = u;
  if (Math.abs(Math.log(z1 / z0)) > 0.5) wgt = (1 / z0 - 1 / z) / (1 / z0 - 1 / z1);
  const d = 1 / Math.sqrt(z);
  const cx = x0 + (x1 - x0) * wgt + Math.sin(t * 0.9) * 6 * d + Math.sin(t * 2.3) * 2 * d;
  const cy = y0 + (y1 - y0) * wgt + Math.cos(t * 0.7) * 5 * d;
  return { cx, cy, z };
};
