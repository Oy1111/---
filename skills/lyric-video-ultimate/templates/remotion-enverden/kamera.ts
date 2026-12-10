/**
 * Én-verden-kamera (fra D1ma - Offline): ét take, keyframes [tid, x, y, zoom].
 * Verdenspunktet (x, y) lander på skærm (540, SY). Zoom interpoleres i log-rum; ved store zoom-spring
 * bruges 1/z-vægt, så fokuspunktet ikke "svinger ud" under push-in (føles som en rigtig dolly).
 * `speed` er skærm-px/s og bruges til retnings-smear på whip-pans.
 */
export const SY = 1180;
export type Key = [number, number, number, number];

const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (x: number) => {
  const c = clamp(x);
  return c * c * (3 - 2 * c);
};

export const makeCamera = (KEYS: Key[]) => (t: number) => {
  let i = 0;
  while (i < KEYS.length - 2 && KEYS[i + 1][0] <= t) i++;
  const [t0, x0, y0, z0] = KEYS[i];
  const [t1, x1, y1, z1] = KEYS[i + 1];
  const u = sm((t - t0) / (t1 - t0));
  const z = Math.exp(Math.log(z0) + (Math.log(z1) - Math.log(z0)) * u);
  let w = u;
  if (Math.abs(Math.log(z1 / z0)) > 0.5) w = (1 / z0 - 1 / z) / (1 / z0 - 1 / z1);
  const d = 1 / Math.sqrt(z); // håndholdt drift, mindre i nærbilleder
  const cx = x0 + (x1 - x0) * w + Math.sin(t * 0.7) * 7 * d + Math.sin(t * 1.9) * 2 * d;
  const cy = y0 + (y1 - y0) * w + Math.cos(t * 0.6) * 6 * d;
  const speed = ((Math.hypot(x1 - x0, y1 - y0) * Math.min(z0, z1)) / Math.max(0.2, t1 - t0)) * (u > 0.05 && u < 0.95 ? 1 : 0);
  return { cx, cy, z, speed };
};

/**
 * Lås kameraet til et objekt, der selv bevæger sig (båd der krænger, bil der hopper), når der zoomes ind.
 * `onObj(t, x, y)` = hvor verdenspunktet er nu efter objektets egen transform. Ved zoom ≥ z1 følger kameraet 100 %.
 * Uden det glider et nærbillede (zoom 12) flere hundrede px pr. grads krængning og ender bag teksten.
 */
export const lockTo = (
  c: { cx: number; cy: number; z: number; speed: number },
  t: number,
  onObj: (t: number, x: number, y: number) => number[],
  z0 = 2.2,
  z1 = 5.2,
) => {
  const w = clamp((c.z - z0) / (z1 - z0));
  const [x, y] = onObj(t, c.cx, c.cy);
  return { ...c, cx: c.cx + (x - c.cx) * w, cy: c.cy + (y - c.cy) * w };
};

/** Smear + dybdeskarphed til ét feGaussianBlur (stdDeviation "bx by"). */
export const blurFor = (c0: { cx: number; cy: number; z: number }, c1: { cx: number; cy: number; z: number }) => {
  const sdx = (c1.cx - c0.cx) * c0.z, sdy = (c1.cy - c0.cy) * c0.z;
  const zsp = Math.abs(Math.log(c1.z / c0.z)) * 900;
  const sp = Math.hypot(sdx, sdy) + zsp;
  const smear = clamp((sp - 30) / 160) * 12;
  const ang = Math.hypot(sdx, sdy) > zsp ? Math.abs(sdx) / (Math.abs(sdx) + Math.abs(sdy) + 1e-3) : 0.5;
  const dof = clamp((c0.z - 4.5) / 4) * 7; // nærbillede: verden sløres
  return { bx: smear * ang + dof, by: smear * (1 - ang) + dof, dof };
};
