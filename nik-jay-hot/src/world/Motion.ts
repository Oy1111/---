import { T } from "./Light";
import { clamp } from "../lib";
import { BEATS } from "../data/timing";

/** Bilens fart (m/s) over tid – integreres til position z(t) */
const vAt = (t: number) => {
  const ramp = (a: number, b: number) => clamp((t - a) / (b - a));
  if (t < T.go) return 0;
  if (t < T.pige - 0.7) return 14 * ramp(T.go, T.go + 1.6);
  if (t < T.drive2) return 14 * (1 - ramp(T.pige - 0.7, T.liftStop));
  if (t < T.whip) return 15 * ramp(T.drive2, T.drive2 + 1.6);
  if (t < T.hook) return 12;
  return 9.5;
};

const DT = 1 / 120;
const N = Math.ceil(60 / DT);
const ZS = new Float64Array(N + 1);
for (let i = 1; i <= N; i++) ZS[i] = ZS[i - 1] + vAt((i - 0.5) * DT) * DT;
export const zCar = (t: number) => {
  const i = clamp(t / DT, 0, N - 1);
  const i0 = Math.floor(i);
  return ZS[i0] + (ZS[i0 + 1] - ZS[i0]) * (i - i0);
};
export const speed = vAt;

/** vejbredde pr. segment (halv bredde) og bilens bane */
export const RW = { cityDay: 9, coast: 4.2, beach: 4.2, cityNight: 8 };

export const carX = (t: number) => {
  if (t < T.coast) {
    // venstre spor; trækker ind til kantstenen ved pigen
    const k = clamp((t - (T.pige - 0.8)) / 1.0) * (1 - clamp((t - T.drive2) / 1.4));
    return -4.4 + k * -3.3;
  }
  if (t < T.whip) return -1.9;
  return -4.2;
};

export const beatPulse = (t: number, decay = 9) => {
  let v = 0;
  for (const b of BEATS) {
    const d = t - b;
    if (d >= 0 && d < 0.4) v = Math.max(v, Math.exp(-d * decay));
    if (b > t) break;
  }
  return v;
};
