import { wordTimes, LINES } from "../data/timing";
import { clamp, easeOut } from "../lib";

/** Tid for et ord (linje-indeks, ord i små bogstaver, n'te forekomst). 99 hvis det ikke findes. */
export const ev = (li: number, word: string, n = 0) => wordTimes(li, word)[n] ?? 99;
/** første ord i en linje */
export const lineStart = (li: number) => LINES[li]?.[0]?.t ?? 99;
export const lineEnd = (li: number) => {
  const l = LINES[li];
  return l && l.length ? l[l.length - 1].t : 99;
};
/** 0..1 fra t0 over d sekunder */
export const on = (t: number, t0: number, d = 0.3) => clamp((t - t0) / d);
export const onE = (t: number, t0: number, d = 0.3) => easeOut((t - t0) / d);
/** kort puls (0..1..0) omkring t0 */
export const pulse = (t: number, t0: number, d = 0.5) => {
  const x = t - t0;
  return x < 0 || x > d ? 0 : Math.exp(-x * (6 / d)) * (1 - Math.exp(-x * 60));
};

/** Faste linje-indekser (rækkefølge i timing-tools/words.txt) */
export const L = {
  penge: 0,
  blaest: 1,
  kaster: 2,
  stabler: 3,
  haelder: 4,
  molotov: 5,
  studie1: 6,
  gadeplan: 7,
  okay: 8,
  studie2: 9,
  uafh: 10,
  snakker: 11,
  wahsh: 12,
  drabt: 13,
  tomt: 14,
  bums: 15,
  peng: 16,
  sej1: 17,
  sej2: 18,
};
