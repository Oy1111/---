import { clamp } from "../lib";
import { T, L0, L1 } from "../data/timing";
import { FB, F1, F2, F3, ROOF } from "./Building";

/** Én lodret tagning op gennem huset: [tid, x, y, zoom] – verdenspunktet lander på skærm (540, SY). */
export const SY = 1150;
type K = [number, number, number, number];

const build = (): K[] => {
  const k: K[] = [
    [0, 900, FB - 560, 0.82],
    [L0(0) - 0.2, 950, FB - 520, 0.92],
    [T(0, "ben"), 900, FB - 430, 1.1],
    [L0(1) + 0.1, 330, FB - 420, 1.15],
    [T(1, "problem"), 300, F1 + 420, 1.2],
    [L0(2) + 0.15, 600, FB - 480, 1.2],
    [T(2, "pumper"), 600, FB - 500, 1.45],
    [L0(3) + 0.05, 1150, FB - 640, 0.98],
    [T(3, "stop"), 1150, FB - 660, 1.08],
    [L0(4) + 0.2, 1150, FB - 380, 1.6],
    [L1(4), 1150, FB - 400, 1.7],
    [L0(5) + 0.1, 900, FB - 560, 0.85],
    [T(5, "nok") - 0.35, 900, FB - 760, 0.9],
    [T(5, "nok") + 0.3, 820, F1 - 380, 0.95],
    [T(6, "sko"), 720, F1 - 170, 1.6],
    [T(6, "trampe") + 0.3, 740, F1 - 200, 1.45],
    [L0(7) + 0.25, 880, F1 - 420, 1.6],
    [T(7, "svampe") + 0.4, 900, F1 - 420, 1.7],
    [L0(8) + 0.15, 820, F1 - 520, 0.98],
    [L0(9) + 0.1, 1000, F1 - 500, 0.86],
    [L0(10) + 0.05, 1120, F1 - 420, 1.05],
    [T(10, "kasse") + 0.3, 1150, F1 - 460, 1.15],
    [L0(11) + 0.1, 1420, F2 + 300, 1.55],
    [T(11, "stresse") + 0.3, 1400, F2 + 320, 1.6],
    [L0(12) + 0.05, 950, F2 - 420, 0.86],
    [T(12, "energi"), 1250, F3 + 520, 1.25],
    [L0(13) + 0.1, 780, F2 - 500, 1.55],
    [L1(13), 790, F2 - 480, 1.6],
    [L0(14) + 0.1, 1220, F2 - 560, 1.2],
    [L0(15), 1350, F2 - 520, 1.0],
    [T(15, "kant") + 0.6, 1000, F2 - 480, 0.92],
    [L1(15) + 1.3, 320, F3 - 420, 1.05],
    [L0(16) - 1.6, 400, F3 - 600, 1.05],
    [L0(16) - 0.9, 560, ROOF + 200, 1.0],
    [T(16, "hoved"), 600, ROOF - 360, 1.45],
    [L0(17) + 0.1, 640, ROOF - 300, 1.1],
    [T(17, "varmen"), 700, ROOF - 340, 1.0],
    [T(18, "solen") - 0.2, 950, ROOF - 700, 0.7],
    [T(18, "forsvinder") + 0.2, 950, ROOF - 800, 0.62],
    [L0(19) + 0.05, 800, ROOF - 480, 0.95],
    [L0(20) + 0.1, 1300, ROOF - 360, 1.3],
    [L0(21) + 0.1, 1180, ROOF - 240, 1.1],
    [T(21, "kiste") + 0.5, 1100, ROOF - 340, 0.85],
    [L0(22) + 0.1, 620, ROOF - 450, 0.95],
    [L0(23) + 0.1, 800, ROOF - 620, 0.78],
    [L0(24) + 0.1, 680, ROOF - 600, 1.1],
    [L1(24), 700, ROOF - 620, 1.05],
    [L0(25) + 0.1, 800, ROOF - 650, 0.78],
    [54.2, 800, ROOF - 700, 0.68],
    [55.2, 800, ROOF - 760, 0.62],
  ];
  k.sort((a, b) => a[0] - b[0]);
  return k;
};
export const KEYS = build();
void F3;

const sm = (x: number) => {
  const c = clamp(x);
  return c * c * (3 - 2 * c);
};

export const camAt = (t: number) => {
  let i = 0;
  while (i < KEYS.length - 2 && KEYS[i + 1][0] <= t) i++;
  const [t0, x0, y0, z0] = KEYS[i];
  const [t1, x1, y1, z1] = KEYS[i + 1];
  const u = sm((t - t0) / Math.max(0.001, t1 - t0));
  const z = Math.exp(Math.log(z0) + (Math.log(z1) - Math.log(z0)) * u);
  const d = 1 / Math.sqrt(z);
  const cx = x0 + (x1 - x0) * u + Math.sin(t * 0.7) * 8 * d + Math.sin(t * 1.9) * 2.5 * d;
  const cy = y0 + (y1 - y0) * u + Math.cos(t * 0.6) * 7 * d;
  return { cx, cy, z };
};
