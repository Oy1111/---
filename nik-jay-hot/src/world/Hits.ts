import { T } from "./Light";
import { L, WT } from "../data/timing";

/** Flash-tabel [tid, farve, styrke, henfald] – lys-blink på nøgleord og ved skift */
export const FLASHES: [number, string, number, number][] = [
  [T.green, "#3aff9a", 0.18, 0.4],
  [T.burn, "#ffffff", 0.35, 0.3],
  [T.inCar - 0.12, "#fff2d0", 1.0, 0.45],
  [T.volume, "#ffffff", 0.85, 0.4],
  [WT(10, "hot"), "#ff7a3a", 0.5, 0.45],
  [T.bellevue, "#ffe2a0", 0.95, 0.5],
  [T.syn, "#ffb060", 0.4, 0.6],
  [T.whip, "#ffffff", 0.9, 0.35],
  [T.skrige, "#ffd0a0", 0.3, 0.3],
  [T.hook, "#ff3a8a", 0.45, 0.4],
  [T.op, "#ffffff", 0.25, 0.25],
  [T.ned, "#ffffff", 0.3, 0.25],
  [T.stop, "#3aff9a", 0.35, 0.4],
  ...T.hots.map((h, i): [number, string, number, number] => [h, i === 4 ? "#ffffff" : "#ff5a2a", 0.35 + i * 0.12, 0.3 + (i === 4 ? 0.4 : 0)]),
];

/** kamera-punch (zoom-stød) + rystelse [tid, styrke] */
export const HITS: [number, number][] = [
  [WT(0, "21"), 0.5],
  [T.burn, 1],
  [WT(1, "boulevard"), 0.5],
  [WT(2, "cool"), 0.4],
  [T.volume, 0.9],
  [WT(10, "hot"), 0.8],
  [T.bellevue, 0.5],
  [T.deja, 0.6],
  [T.whip, 0.6],
  [T.skrige, 1],
  [T.hook, 0.6],
  [T.frem, 0.6],
  [T.op, 0.7],
  [T.ned, 0.9],
  [T.ved, 0.6],
  [T.stop, 0.7],
  [T.stiger, 0.6],
  ...T.hots.map((h, i): [number, number] => [h, 0.6 + i * 0.12]),
];
void L;

export const hitAmt = (t: number) => {
  let v = 0;
  for (const [h, s] of HITS) {
    const d = t - h;
    if (d >= -0.02 && d < 0.45) v = Math.max(v, s * Math.exp(-Math.max(0, d) * 8));
  }
  return v;
};
