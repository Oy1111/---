import { random, staticFile } from "remotion";
import { BEATS, LINES } from "./data/timing";

export const W = 1080;
export const H = 1920;
export const FPS = 30;
export const clamp = (x: number, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const smooth = (t: number) => { const x = clamp(t); return x * x * (3 - 2 * x); };
export const easeOut = (t: number) => 1 - Math.pow(1 - clamp(t), 3);
export const easeIn = (t: number) => Math.pow(clamp(t), 3);
export const back = (t: number) => { const x = clamp(t), c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
export const rnd = (s: string | number) => random(s);
export const img = (n: string) => staticFile(`img/${n}`);

/** ordtid: linje li, ord nr. i (negativ = fra enden) */
export const wt = (li: number, i = 0) => { const L = LINES[li].words; return L[i < 0 ? L.length + i : i].t; };
/** ordtid ud fra ordet selv (første forekomst efter `from`) */
export const wf = (li: number, word: string, nth = 0) => {
  const L = LINES[li].words.filter((w) => w.w.toLowerCase().replace(/[^a-zæøå0-9-]/g, "").startsWith(word));
  return (L[nth] ?? L[0] ?? LINES[li].words[0]).t;
};
/** 0..1 der starter på tidspunkt a og tager d sek */
export const at = (t: number, a: number, d = 0.3) => clamp((t - a) / d);

export const beatPulse = (t: number, decay = 9) => {
  let v = 0;
  for (const b of BEATS) { const d = t - b; if (d >= 0 && d < 0.45) v = Math.max(v, Math.exp(-d * decay)); }
  return v;
};
export const beatIndex = (t: number) => { let i = 0; for (const b of BEATS) if (b <= t) i++; return i; };

export const C = {
  felt0: "#0d5a3c", felt1: "#063524", felt2: "#021a11",
  gold: "#e9c46a", goldD: "#a8741f", cream: "#f6ecd2", red: "#c8102e", redD: "#7a0a1c", ink: "#0a0a0c",
};
export const GOLD = "linear-gradient(180deg,#fff6d6 0%,#f3d27a 30%,#c99434 62%,#8c5c16 82%,#e8c56a 100%)";
/** guldfolie med et lys-sweep der kører hen over (sweep 0..1) */
export const foil = (sweep: number, ang = 115) => {
  const s = -40 + sweep * 180;
  return `linear-gradient(${ang}deg,#8c5c16 ${s - 40}%,#e2b85a ${s - 18}%,#fffbe8 ${s}%,#f0cd72 ${s + 10}%,#a8741f ${s + 34}%,#d9ae55 ${s + 60}%)`;
};
