import { clamp } from "../lib";
import { T, POS } from "./World";
import { LINES, lineStart } from "../data/timing";

/** Ét take gennem festen: [tid, x, y, zoom] – verdenspunktet lander på skærm (540, SY). */
export const SY = 1180;
type K = [number, number, number, number];
const L = (i: number) => lineStart(i);
const E = (i: number) => LINES[i][LINES[i].length - 1].t;

export const KEYS: K[] = [
  // intro: tæt på græskarlygten, træk ud til døren på "ayy"
  [0, 830, 1830, 3.3],
  [T.ayy - 0.1, 830, 1820, 3.7],
  [T.ayy + 0.9, 760, 1480, 1.25],
  // L1: følg ham ind, sving mod hende på "brækker nakken"
  [L(1), 900, 1440, 1.2],
  [T.braek - 0.25, 1480, 1330, 1.12],
  [E(1) + 0.2, 1560, 1320, 1.4],
  // L2: to-skud, hun peger
  [L(2) + 0.2, 1540, 1300, 1.5],
  [E(2) + 0.1, 1600, 1290, 1.7],
  // L3: helt tæt på hendes ansigt
  [L(3) + 0.15, POS.witchBar - 14, 1205, 3.8],
  [E(3) + 0.3, POS.witchBar - 14, 1200, 4.3],
  // L4: ham med kortet
  [L(4) + 0.05, 1225, 1300, 2.3],
  [E(4) + 0.3, 1235, 1300, 2.6],
  // L5: pan til publikum ved vinduet
  [L(5) + 0.15, 2800, 1360, 1.2],
  [E(5) + 0.2, 2800, 1340, 1.32],
  // L6: drinks på baren
  [L(6) - 0.05, 1500, 1330, 2.5],
  [E(6) + 0.2, 1520, 1320, 2.8],
  // L7: flaskerne langs baren
  [L(7) + 0.1, 1860, 1300, 2.2],
  [E(7) + 0.15, 1800, 1300, 2.0],
  // L8: hende ved vinduet (fuld)
  [L(8) + 0.1, 2700, 1320, 1.6],
  [E(8) + 0.2, 2770, 1230, 2.5],
  // L9-L10: neon over baren
  [L(9) - 0.05, 1520, 560, 1.15],
  [E(9) + 0.1, 1520, 560, 1.25],
  [T.s1 - 0.1, 1520, 590, 1.4],
  [E(10) + 0.1, 1520, 600, 1.55],
  // L11: slowdance ved vinduet, så spøgelset på "lonely"
  [L(11) + 0.05, 2720, 1360, 1.7],
  [T.lonely - 0.35, 2720, 1340, 1.95],
  [T.lonely + 0.05, 4700, 560, 1.5],
  [L(12) - 0.1, 4700, 580, 1.55],
  // L12: telefonen på bordet (profil)
  [L(12) + 0.35, 3990, 1915, 4.0],
  [E(12) + 0.2, 3990, 1910, 4.4],
  // L13-14: slikposer med penge
  [L(13) + 0.05, 4290, 1840, 2.6],
  [E(13) + 0.2, 4290, 1840, 2.8],
  [L(14) + 0.05, 4270, 1840, 2.4],
  [E(14) + 0.3, 4270, 1840, 2.7],
  // L15-17: chat på telefonen
  [L(15) + 0.1, 3990, 1915, 4.2],
  [E(16) + 0.2, 3990, 1912, 4.6],
  [E(17) + 0.05, 3990, 1910, 4.8],
  // L18: træk ud: han sidder i sofaen med to Bad B's
  [E(17) + 0.75, 4150, 1560, 1.3],
  [E(18) + 0.2, 4150, 1530, 1.45],
  // L19: tæt på ham (shh / lighter)
  [L(19) + 0.1, 4170, 1330, 2.4],
  [E(19) + 0.2, 4170, 1300, 2.7],
  // L20: røg → dæmoner, kalenderen, sving til vinduet på HALLOWEEN
  [L(20) + 0.2, 4100, 1150, 1.45],
  [T.start - 0.1, 3790, 700, 2.0],
  [T.halloween - 0.2, 3790, 690, 2.15],
  [T.halloween + 0.15, 2800, 640, 1.06],
  [55, 2800, 590, 1.12],
];

const sm = (x: number) => {
  const c = clamp(x);
  return c * c * (3 - 2 * c);
};

export const camAt = (tt: number) => {
  const t = tt;
  let i = 0;
  while (i < KEYS.length - 2 && KEYS[i + 1][0] <= t) i++;
  const [t0, x0, y0, z0] = KEYS[i];
  const [t1, x1, y1, z1] = KEYS[i + 1];
  const u = sm((t - t0) / (t1 - t0));
  const z = Math.exp(Math.log(z0) + (Math.log(z1) - Math.log(z0)) * u);
  let w = u;
  if (Math.abs(Math.log(z1 / z0)) > 0.5) w = (1 / z0 - 1 / z) / (1 / z0 - 1 / z1);
  const d = 1 / Math.sqrt(z);
  const cx = x0 + (x1 - x0) * w + Math.sin(tt * 0.7) * 7 * d + Math.sin(tt * 1.9) * 2 * d;
  const cy = y0 + (y1 - y0) * w + Math.cos(tt * 0.6) * 6 * d;
  return { cx, cy, z };
};
