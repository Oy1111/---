import { clamp } from "../lib";
import { C } from "./cues";

/** Ét take: [tid, x, y, zoom] – verdenspunktet lander på skærm (540, SY). Nøgler hænger på ordtider. */
export const SY = 1180;
type K = [number, number, number, number];

const keys = (): K[] => [
  [0, 1000, 1520, 3.3],
  [C.indsat + 0.5, 1010, 1500, 2.9],
  [C.sort - 0.25, 1320, 1150, 1.55],
  [C.mor + 0.5, 1345, 1110, 1.85],
  [C.telefon - 0.15, 1180, 1550, 3.4],
  [C.fly + 1.1, 1185, 1550, 3.8],
  [C.uden - 0.35, 900, 1290, 1.65],
  [C.ham + 0.15, 900, 1300, 1.8],
  [C.bordet - 0.1, 1150, 1260, 0.95],
  [C.blikket + 0.2, 1160, 1250, 1.0],
  [C.oje - 0.15, 1326, 1050, 5.0],
  [C.kan - 0.15, 1326, 1050, 5.4],
  [C.tom1 - 0.3, 380, 1450, 1.15],
  [C.hun - 0.3, 410, 1430, 1.25],
  [C.logn - 0.35, 920, 760, 2.8],
  [C.tom2 + 0.5, 920, 760, 3.1],
  [C.min - 0.2, 1880, 1260, 0.95],
  [C.jeg - 0.25, 1960, 1230, 1.3],
  [C.men - 0.1, 1955, 1210, 1.35],
  [C.solen - 0.1, 1930, 1010, 1.9],
  [C.somre + 0.9, 1930, 990, 2.1],
  [C.din - 0.15, 650, 1520, 1.2],
  [C.sporg - 0.15, 700, 1450, 1.3],
  [C.henn + 0.35, 980, 1350, 0.9],
  [C.jeg2 - 0.15, 1810, 1320, 1.4],
  [C.kaemper + 0.5, 1810, 1320, 1.75],
  [C.ind - 0.15, 1930, 1060, 2.1],
  [C.ind + 0.4, 2350, 950, 1.0],
  [C.lille - 0.2, 2860, 1380, 1.05],
  [C.mand + 0.3, 2880, 1320, 0.95],
  [C.stramt - 0.3, 2960, 600, 1.6],
  [C.stramt + 0.45, 3120, 640, 1.4],
  [C.en - 0.05, 4010, 1460, 1.4],
  [C.satser + 0.2, 4050, 1440, 1.6],
  [C.varmen, 4000, 1260, 1.0],
  [C.jeg3 - 0.2, 3330, 1360, 0.8],
  [C.fuck + 0.2, 3335, 1340, 0.85],
  [C.start - 0.3, 3500, 1060, 1.1],
  [C.du - 0.25, 3335, 1310, 1.4],
  [C.kod, 3335, 1295, 2.3],
  [C.knogler + 0.4, 3335, 1295, 2.6],
  [C.til - 0.2, 3335, 1260, 1.3],
  [C.doden2 + 0.2, 3335, 1250, 1.0],
  [C.skiller, 3335, 1220, 0.8],
  [C.ad + 0.4, 3335, 1220, 0.62],
  [52.5, 2450, 1260, 0.33],
  [55.5, 2450, 1260, 0.3],
];

let KEYS: K[] | null = null;
const sm = (x: number) => {
  const c = clamp(x);
  return c * c * (3 - 2 * c);
};

export const camAt = (tt: number) => {
  if (!KEYS) KEYS = keys();
  const t = tt;
  let i = 0;
  while (i < KEYS.length - 2 && KEYS[i + 1][0] <= t) i++;
  const [t0, x0, y0, z0] = KEYS[i];
  const [t1, x1, y1, z1] = KEYS[i + 1];
  const u = sm((t - t0) / Math.max(0.01, t1 - t0));
  const z = Math.exp(Math.log(z0) + (Math.log(z1) - Math.log(z0)) * u);
  let w = u;
  if (Math.abs(Math.log(z1 / z0)) > 0.5) w = (1 / z0 - 1 / z) / (1 / z0 - 1 / z1);
  const d = 1 / Math.sqrt(z);
  const cx = x0 + (x1 - x0) * w + Math.sin(tt * 0.7) * 7 * d + Math.sin(tt * 1.9) * 2 * d;
  const cy = y0 + (y1 - y0) * w + Math.cos(tt * 0.6) * 6 * d;
  return { cx, cy, z };
};
