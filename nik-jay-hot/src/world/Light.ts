import { L, WT } from "../data/timing";
import { mix } from "./proj";
import { clamp } from "../lib";

/** Tidspunkter (videotid) der styrer historien – alt hænger på teksten */
export const T = {
  green: L(0) - 0.12, // lyskurven skifter til grønt på "21"
  burn: WT(1, "benzin"),
  go: WT(1, "benzin") + 0.2,
  pige: L(2),
  liftStop: L(2) + 0.35,
  inCar: WT(2, "mig") + 0.05,
  drive2: L(3) + 0.1,
  window: L(4),
  volume: WT(5, "op"),
  coast: WT(5, "op"), // by → kystvej (bas-flash)
  bellevue: WT(11, "bellevue"),
  sol: WT(12, "solnedgangen"),
  syn: WT(12, "syn"),
  deja: WT(13, "deja-vu"),
  smiler: WT(14, "smiler"),
  whip: WT(14, "tilbage"), // vending → tilbage til byen om natten
  byen: WT(14, "byen"),
  dugger: WT(15, "dugger"),
  ting: WT(16, "ting"),
  cruiser: WT(16, "cruiser"),
  smukt: WT(17, "smukt"),
  skrige: WT(18, "skrige"),
  natten: WT(18, "natten"),
  hook: L(19),
  frem: WT(19, "frem"),
  tilbage: WT(19, "tilbage"),
  side1: WT(20, "side", 0),
  side2: WT(20, "side", 1),
  op: WT(21, "op"),
  ned: WT(21, "ned"),
  kom: L(22),
  ved: WT(22, "ved"),
  sved: WT(23, "sved"),
  krop: WT(23, "krop"),
  baby: L(24),
  stop: WT(24, "stop"),
  temp: L(25),
  stiger: WT(25, "stiger"),
  hots: [0, 1, 2, 3, 4].map((n) => WT(26, "hot", n)),
};

export type Seg = "cityDay" | "coast" | "beach" | "cityNight";
export const segAt = (t: number): Seg => (t < T.coast ? "cityDay" : t < T.bellevue ? "coast" : t < T.whip ? "beach" : "cityNight");

type Pal = { top: string; mid: string; hor: string; ground: string; rim: string; amb: string; ambK: number; night: number; sunY: number; sunR: number; sunC: string; haze: string; paint: string; carSky: string };

const P0: Pal = { top: "#2f6fb8", mid: "#7fb2dc", hor: "#ffe2b0", ground: "#6a6258", rim: "#fff0c8", amb: "#ffffff", ambK: 0, night: 0, sunY: 1.6, sunR: 0.05, sunC: "#fff6dc", haze: "#ffe0b0", paint: "#c8162e", carSky: "#cfe2f2" };
const P1: Pal = { top: "#3a62a8", mid: "#e0a070", hor: "#ffcf7a", ground: "#6a5a48", rim: "#ffd27a", amb: "#ffe8c8", ambK: 0.08, night: 0, sunY: 0.32, sunR: 0.07, sunC: "#fff0b0", haze: "#ffc070", paint: "#cc1a2a", carSky: "#f0c890" };
const P2: Pal = { top: "#2a2a6a", mid: "#c8456a", hor: "#ffa040", ground: "#4a3238", rim: "#ffb050", amb: "#ffc8a0", ambK: 0.18, night: 0.15, sunY: 0.035, sunR: 0.09, sunC: "#ffd070", haze: "#ff8a50", paint: "#c41a2a", carSky: "#f09060" };
const P3: Pal = { top: "#05071a", mid: "#141a44", hor: "#5a2a5a", ground: "#14121c", rim: "#ffb060", amb: "#4a4a8a", ambK: 0.42, night: 1, sunY: -0.2, sunR: 0.06, sunC: "#ff7040", haze: "#3a2a6a", paint: "#a8142a", carSky: "#3a3a6a" };
const P4: Pal = { top: "#1a0410", mid: "#5a0a2a", hor: "#ff3a2a", ground: "#1c0c10", rim: "#ff6a3a", amb: "#8a2a3a", ambK: 0.32, night: 1, sunY: -0.2, sunR: 0.06, sunC: "#ff7040", haze: "#ff3a2a", paint: "#d0102a", carSky: "#8a2a4a" };

const lerpPal = (a: Pal, b: Pal, k: number): Pal => {
  const o = {} as Pal;
  (Object.keys(a) as (keyof Pal)[]).forEach((key) => {
    const va = a[key], vb = b[key];
    // @ts-expect-error blandet type
    o[key] = typeof va === "number" ? va + ((vb as number) - va) * k : mix(va as string, vb as string, k);
  });
  return o;
};

export const pal = (t: number): Pal => {
  const stops: [number, Pal][] = [
    [0, P0],
    [T.coast, P0],
    [T.bellevue - 0.3, P1],
    [T.sol + 0.4, P2],
    [T.whip - 0.05, P2],
    [T.whip + 0.05, lerpPal(P2, P3, 0.6)],
    [T.dugger, P3],
    [T.temp - 0.2, P3],
    [T.hots[4] + 0.3, P4],
  ];
  if (t <= stops[0][0]) return stops[0][1];
  for (let i = 0; i < stops.length - 1; i++) {
    const [ta, pa] = stops[i], [tb, pb] = stops[i + 1];
    if (t <= tb) return lerpPal(pa, pb, clamp((t - ta) / Math.max(0.001, tb - ta)));
  }
  return stops[stops.length - 1][1];
};

/** temperaturen på motor-termometeret (motivet) */
export const tempAt = (t: number) => {
  const k: [number, number][] = [
    [0, 21],
    [T.go + 0.6, 23],
    [T.volume, 25],
    [WT(10, "hot"), 30],
    [T.syn, 33],
    [T.dugger, 35],
    [T.smukt, 36],
    [T.hook, 37],
    [T.stop, 39],
    [T.temp, 40],
    [T.stiger + 0.6, 47],
    [T.hots[4], 60],
  ];
  for (let i = 0; i < k.length - 1; i++) if (t <= k[i + 1][0]) return k[i][1] + (k[i + 1][1] - k[i][1]) * clamp((t - k[i][0]) / (k[i + 1][0] - k[i][0]));
  return 60;
};
