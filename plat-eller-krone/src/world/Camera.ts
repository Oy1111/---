import { clamp } from "../lib";
import { T } from "./T";

/** Ét take: [tid, x, y, zoom] – verdenspunktet lander på skærm (540, SY). */
export const SY = 1180;
type K = [number, number, number, number];
const k = (t: number, x: number, y: number, z: number): K => [t, x, y, z];
export const KEYS: K[] = [
  // intro: højt oppe ved mønt-månen, sænker sig ned mod gården
  k(0, 900, 760, 0.95),
  k(T.plat1 - 0.2, 900, 760, 1.05),
  k(T.kron1 + 0.1, 880, 880, 1.0),
  // dig eller mig i zonen
  k(T.dig1 - 0.35, 930, 1760, 1.15),
  k(T.mig1 + 0.4, 950, 1800, 1.35),
  k(T.zone1, 920, 1900, 0.95),
  // whip op til mønten: plata o plomo
  k(T.plata1 - 0.15, 1000, 780, 1.25),
  k(T.plomo1 + 0.6, 1020, 760, 1.55),
  // panorer til ni-facaden + løberne
  k(T.render1 - 0.25, 2190, 1560, 0.8),
  k(T.nine1 + 0.4, 2190, 1420, 0.68),
  k(T.nogen1 - 0.1, 2240, 1480, 0.75),
  // omkvæd 2: mønten igen
  k(T.plat2 + 0.05, 2700, 820, 1.1),
  k(T.kron2 + 0.3, 2760, 800, 1.25),
  // dig eller mig: skygger på muren
  k(T.dig2 - 0.4, 3030, 1520, 0.85),
  k(T.zone2 - 0.3, 3040, 1600, 1.0),
  k(T.plata2 - 0.12, 3100, 800, 1.2),
  k(T.plomo2 + 0.6, 3110, 780, 1.5),
  k(T.render2 - 0.25, 2240, 1500, 0.72),
  k(T.nogen2 + 0.1, 2300, 1460, 0.72),
  // vers: Escobar + sedler
  k(T.prover - 0.1, 3550, 1620, 1.0),
  k(T.escobar + 0.3, 3620, 1640, 1.2),
  // grinder → vejskilt
  k(T.grinder, 3950, 1700, 1.15),
  k(T.herfra + 0.2, 4520, 1440, 0.95),
  // snakker stort
  k(T.snakker - 0.4, 5000, 1640, 1.15),
  k(T.eksempler + 0.4, 5040, 1600, 1.25),
  // samme gade / kiosk
  k(T.samme - 0.3, 5450, 1560, 0.85),
  k(T.forandret + 0.4, 5440, 1580, 1.05),
  // plakater
  k(T.folks - 0.2, 6040, 1680, 1.15),
  k(T.aendret + 0.4, 6060, 1680, 1.4),
  // bilen kører videre → ned i kælderen
  k(T.nogenkom - 0.2, 6600, 1760, 0.9),
  k(T.videre + 0.3, 6700, 1800, 0.85),
  k(T.fast, 6900, 2600, 1.05),
  k(T.kaelder + 0.5, 6900, 2700, 1.3),
  // stress / juu'en / willy
  k(T.stress, 7100, 2700, 1.4),
  k(T.hjaelp + 0.3, 6850, 2700, 1.6),
  k(T.willy + 1.2, 6950, 2700, 1.3),
  // politi → op på gaden
  k(T.snak, 6950, 2680, 1.35),
  k(T.politi + 0.5, 8100, 1800, 0.85),
  // stash i kloakken
  k(T.hurtig, 7850, 1880, 1.15),
  k(T.forbi + 0.2, 7900, 1880, 1.25),
  // politiet kører
  k(T.ingen - 0.3, 8300, 1760, 0.85),
  k(T.gor + 0.2, 8500, 1760, 0.9),
  // legepladsen: mønten lander
  k(T.og, 9150, 1700, 0.95),
  k(T.born, 9050, 1980, 1.25),
  k(55, 9050, 1980, 1.3),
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
  const u = sm((t - t0) / Math.max(0.01, t1 - t0));
  const z = Math.exp(Math.log(z0) + (Math.log(z1) - Math.log(z0)) * u);
  const d = 1 / Math.sqrt(z);
  const cx = x0 + (x1 - x0) * u + Math.sin(tt * 0.7) * 8 * d + Math.sin(tt * 1.9) * 2 * d;
  const cy = y0 + (y1 - y0) * u + Math.cos(tt * 0.6) * 7 * d;
  return { cx, cy, z };
};
