import { clamp } from "../lib";
import { ev, L, lineStart } from "./ev";

/** Én tagning gennem studiet: [tid, x, y, zoom] – verdenspunktet lander på skærm (540, SY). */
export const SY = 1180;
type K = [number, number, number, number];

const build = (): K[] => {
  const k: K[] = [];
  const add = (t: number, x: number, y: number, z: number) => k.push([t, x, y, z]);
  const tKlog = ev(L.penge, "klog");
  add(0, 2330, 1150, 2.7); // tæt på pengene under lampen
  add(tKlog - 0.3, 2300, 1120, 2.2);
  add(lineStart(L.blaest) - 0.35, 2290, 1110, 2.0);
  add(lineStart(L.blaest) + 0.25, 2960, 1240, 1.15); // sofaen
  add(ev(L.blaest, "pengene") - 0.25, 2960, 1240, 1.25);
  add(ev(L.blaest, "grunden") - 0.05, 2380, 1150, 2.2); // stakkene
  add(lineStart(L.kaster) - 0.35, 2380, 1150, 2.3);
  add(lineStart(L.kaster) + 0.1, 2700, 1150, 1.0); // kastet
  add(lineStart(L.kaster) + 1.6, 2600, 1050, 0.95);
  add(lineStart(L.kaster) + 2.4, 1760, 430, 1.35); // op til gadevinduet: pengeregn udenfor
  add(lineStart(L.stabler) - 0.45, 1760, 410, 1.45);
  add(lineStart(L.stabler) + 0.05, 2420, 1150, 2.3); // stakkene vokser
  add(lineStart(L.haelder) - 0.6, 2400, 1140, 2.5);
  add(lineStart(L.haelder) - 0.1, 1930, 1090, 1.85); // flaske + glas
  add(lineStart(L.molotov) - 0.3, 1960, 1090, 1.95);
  add(lineStart(L.molotov) + 0.15, 2990, 1120, 1.8); // Molotov drikker
  add(lineStart(L.studie1) - 0.3, 2990, 1110, 1.9);
  add(lineStart(L.studie1) + 0.1, 1180, 640, 1.55); // REC + ur
  add(lineStart(L.gadeplan) - 0.3, 1180, 620, 1.65);
  add(lineStart(L.gadeplan) + 0.1, 1760, 420, 1.55); // gadeplan
  add(lineStart(L.okay) + 0.4, 1760, 430, 1.65);
  add(lineStart(L.okay) + 2.6, 1950, 1000, 0.66); // hele rummet
  add(lineStart(L.okay) + 5.4, 1500, 1050, 0.7);
  add(lineStart(L.studie2) - 0.4, 600, 1060, 1.7); // båsen
  add(ev(L.uafh, "uafhængig") - 0.4, 610, 1050, 1.95);
  add(ev(L.uafh, "uafhængig") + 0.05, 1330, 1170, 2.5); // kontrakten
  add(lineStart(L.snakker) - 0.3, 1360, 1170, 2.6);
  add(lineStart(L.snakker) + 0.1, 1590, 1180, 2.3); // telefonen
  add(ev(L.snakker, "fuck") + 0.5, 1600, 1150, 2.0);
  add(lineStart(L.wahsh) + 0.05, 420, 980, 1.05); // skyggen på væggen
  add(ev(L.wahsh, "wahsh") + 0.3, 400, 900, 1.35);
  add(lineStart(L.drabt) - 0.5, 480, 960, 1.25);
  add(lineStart(L.drabt), 560, 900, 1.6);
  add(lineStart(L.tomt) - 0.2, 600, 920, 1.7);
  add(lineStart(L.tomt) + 0.25, 1590, 1180, 2.4); // telefonen igen
  add(lineStart(L.bums) - 0.15, 1600, 1170, 2.5);
  add(lineStart(L.bums) + 0.3, 3470, 1020, 1.9); // dartskive
  add(ev(L.bums, "ramt") + 0.1, 3490, 1000, 2.2);
  add(ev(L.peng, "peeeeng") - 0.05, 2240, 1080, 2.0); // maskinen
  add(ev(L.peng, "peeeeng") + 1.2, 2100, 1000, 0.72); // sedler over hele rummet
  add(lineStart(L.sej1) - 0.2, 2200, 950, 0.8);
  add(lineStart(L.sej1) + 0.2, 2560, 400, 1.75); // polaroid
  add(lineStart(L.sej2) - 0.25, 2570, 390, 1.85);
  add(lineStart(L.sej2) + 0.05, 3030, 700, 1.25); // guldpladerne
  add(ev(L.sej2, "dum") - 0.1, 3030, 680, 1.3);
  add(ev(L.sej2, "dum") + 0.35, 3030, 560, 0.95); // neon
  add(56, 3030, 600, 0.88);
  return k.sort((a, b) => a[0] - b[0]);
};
export const KEYS = build();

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
  const u = sm((t - t0) / Math.max(0.001, t1 - t0));
  const z = Math.exp(Math.log(z0) + (Math.log(z1) - Math.log(z0)) * u);
  let w = u;
  if (Math.abs(Math.log(z1 / z0)) > 0.5) w = (1 / z0 - 1 / z) / (1 / z0 - 1 / z1);
  const d = 1 / Math.sqrt(z);
  const cx = x0 + (x1 - x0) * w + Math.sin(tt * 0.7) * 7 * d + Math.sin(tt * 1.9) * 2 * d;
  const cy = y0 + (y1 - y0) * w + Math.cos(tt * 0.6) * 6 * d;
  return { cx, cy, z };
};
