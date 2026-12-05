import React from "react";
import { random } from "remotion";
import { Building, BuildingSpec, GROUND } from "./Building";
import { StreetLamp, Car, Bin, Bike } from "./Props";
import { Person, LOOKS } from "./Person";
import { beatPulse, clamp, easeOut, lerp, smooth } from "../lib";
import { wordTimes } from "../data/timing";

/**
 * "BLOKKEN" – én tagning gennem en blok om natten → daggry.
 * Koncept: Et papirfly (hilsenen "den her går ud til …") flyver fra person til person.
 * Ved "gråt" falmer alt, ved "solen skinne" står solen op. Til sidst sidder han alene på taget,
 * og vægmaleriet LOVE OVER MONEY dukker op.
 */

export const BUILDINGS: BuildingSpec[] = [
  { id: "A", x: -200, w: 1100, floors: 7, style: "stucco", color: "#b9a27e", bays: 4, roof: "flat", lit: 0.45, shop: { name: "", kind: "none" }, balconies: "french", skip: [[5, 1], [4, 2]], entrance: 1 },
  { id: "B", x: 900, w: 1000, floors: 5, style: "brick", color: "#7a4030", bays: 4, roof: "flat", lit: 0.5, shop: { name: "Frisør", kind: "boutique" }, balconies: "deep", entrance: 3 },
  { id: "C", x: 1900, w: 1000, floors: 6, style: "stucco", color: "#8e9aa6", bays: 4, roof: "mansard", lit: 0.45, shop: { name: "Kiosk", kind: "kiosk" }, balconies: "french" },
  { id: "D", x: 4300, w: 1100, floors: 6, style: "brick", color: "#5a3428", bays: 3, roof: "flat", lit: 0.5, shop: { name: "", kind: "none" }, balconies: "none", skip: [[0, 1]], entrance: 2 },
  { id: "E", x: 5400, w: 1400, floors: 8, style: "stucco", color: "#a39e92", bays: 5, roof: "flat", lit: 0.5, shop: { name: "", kind: "none" }, balconies: "french", skip: [[1, 3]], entrance: 2 },
];
export const LAMPS = [700, 2150, 3000, 4200, 5250, 6600];

const f0 = (line: number, w: string, i = 0, fb = 0) => wordTimes(line, w)[i] ?? fb;
const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
const pulse = (t: number, a: number, d = 0.5) => (t >= a ? Math.exp(-(t - a) / d) : 0);

/* ---------------- tider (fra timing.ts, med fallback) ---------------- */
export const TT = () => ({
  dromer: f0(0, "drømmer", 0, 12.2),
  ikk1: f0(1, "gør", 0, 13.4),
  laenge: f0(2, "længe", 0, 15.2),
  toer: f0(3, "tør", 0, 16.6),
  gaden: f0(4, "gaden", 0, 18.6),
  ni: f0(5, "ni", 0, 19.6),
  fem: f0(5, "fem", 0, 20.1),
  ro: f0(6, "ro", 0, 22.0),
  brodre: f0(7, "brødre", 0, 23.4),
  faengslet: f0(7, "fængslet", 0, 24.8),
  roret: f0(8, "røret", 0, 25.8),
  fort: f0(8, "fortælle", 0, 27.0),
  graede: f0(9, "græde", 0, 28.3),
  forsvinde: f0(9, "forsvinde", 0, 29.3),
  tvivl: f0(10, "tvivl", 0, 30.6),
  dem: f0(10, "dem", 0, 32.0),
  youngin: f0(11, "youngin", 0, 32.9),
  blok: f0(11, "blok", 0, 33.4),
  alt: f0(11, "alt", 0, 33.9),
  nok: f0(11, "nok", 0, 34.6),
  valg: f0(12, "valg", 0, 35.3),
  forstaar: f0(12, "forstår", 0, 36.8),
  gravid: f0(13, "gravid", 0, 39.0),
  bekym: f0(14, "bekymringer", 0, 40.3),
  foede: f0(14, "føde", 0, 41.6),
  galt: f0(15, "galt", 0, 42.7),
  brutal: f0(15, "brutal", 0, 43.6),
  bedste: f0(16, "bedste", 0, 44.6),
  ka: f0(16, "ka", 0, 45.8),
  graat: f0(17, "gråt", 0, 47.0),
  solen: f0(17, "solen", 0, 47.8),
  skinne: f0(17, "skinne", 0, 48.3),
  brodre2: f0(18, "brødre", 0, 49.6),
  vinde: f0(18, "vinde", 0, 50.7),
  finde: 99,
  alene: f0(18, "vinde", 0, 51.4) + 0.5,
});
export type Times = ReturnType<typeof TT>;

/* dagslys-faktorer */
export const greyAt = (t: number, T: Times) => ap(t, T.graat - 0.12, 0.35) * (1 - ap(t, T.solen - 0.05, 0.6));
export const dawnAt = (t: number, T: Times) => smooth((t - (T.solen - 0.1)) / 2.2);

/* ---------------- himmel ---------------- */
const Sky: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const dawn = dawnAt(t, T);
  const sunY = lerp(700, -420, smooth((t - (T.solen - 0.2)) / 2.6)) - Math.max(0, t - T.solen - 2.6) * 30;
  const shoot = clamp((t - (T.dromer - 0.05)) / 0.7);
  return (
    <g>
      <rect x={-2500} y={-3000} width={13000} height={5800} fill="url(#gNightSky)" />
      <rect x={-2500} y={-3000} width={13000} height={5800} fill="url(#gDawnSky)" opacity={dawn} />
      {Array.from({ length: 260 }).map((_, i) => (
        <circle key={i} cx={-2500 + random(`sx${i}`) * 13000} cy={-3000 + random(`sy${i}`) * 3800} r={1.5 + random(`sr${i}`) * 2.8} fill="#e6ecff" opacity={(1 - dawn) * (0.25 + 0.5 * Math.abs(Math.sin(t * (0.5 + random(`st${i}`)) + i)))} />
      ))}
      {/* stjerneskud på "drømmer" */}
      {shoot > 0 && shoot < 1 && (
        <g opacity={Math.sin(shoot * Math.PI)}>
          <line x1={lerp(-300, 900, shoot)} y1={lerp(-900, -520, shoot)} x2={lerp(-300, 900, shoot) - 420} y2={lerp(-900, -520, shoot) - 130} stroke="#fff6d8" strokeWidth={6} strokeLinecap="round" opacity={0.7} />
          <circle cx={lerp(-300, 900, shoot)} cy={lerp(-900, -520, shoot)} r={60} fill="url(#rHot)" />
        </g>
      )}
      {/* måne */}
      <g opacity={1 - dawn * 0.8}>
        <circle cx={300} cy={-1100} r={650} fill="url(#rMoon)" />
        <circle cx={300} cy={-1100} r={110} fill="#f5f1e4" />
        <circle cx={262} cy={-1130} r={20} fill="#dcd6c6" opacity={0.7} />
        <circle cx={336} cy={-1060} r={14} fill="#dcd6c6" opacity={0.6} />
      </g>
      {/* sol */}
      {dawn > 0 && (
        <g>
          <circle cx={7350} cy={sunY} r={2400} fill="url(#rSun)" opacity={dawn} />
          <circle cx={7350} cy={sunY} r={200} fill="#fff4d6" opacity={dawn} />
        </g>
      )}
      {/* fjern by i dis */}
      {Array.from({ length: 72 }).map((_, i) => {
        const x = -2500 + i * 180 + random(`fx${i}`) * 60;
        const h = 500 + random(`fh${i}`) * 1000;
        return (
          <g key={i}>
            <rect x={x} y={GROUND - 200 - h} width={170} height={h + 200} fill={dawn > 0 ? "#2a2440" : "#141a33"} />
            {Array.from({ length: 10 }).map((__, j) => (random(`fw${i}${j}`) < 0.35 ? <rect key={j} x={x + 20 + (j % 4) * 36} y={GROUND - 160 - h + Math.floor(j / 4) * 60 + 40} width={14} height={20} fill="#ffcf86" opacity={0.5 * (1 - dawn * 0.7)} /> : null))}
          </g>
        );
      })}
      <rect x={-2500} y={600} width={13000} height={1900} fill={dawn > 0.5 ? "#c87a6a" : "#3a3060"} opacity={0.22} />
    </g>
  );
};

/* ---------------- fængslet i tværgaden (langt væk) ---------------- */
const Prison: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const bars = ap(t, T.faengslet, 0.22);
  const sweep = Math.sin(t * 0.9) * 22 - 10;
  const lit = ap(t, T.brodre - 0.3, 0.4);
  const talk = t > T.roret - 0.2 && t < T.graede;
  const dawn = dawnAt(t, T);
  return (
    <g>
      {/* hovedbygning */}
      <rect x={3080} y={1700} width={980} height={800} fill="#262a3c" />
      <rect x={3080} y={1700} width={980} height={800} fill="#05060c" opacity={0.35 * (1 - dawn)} />
      <rect x={3060} y={1680} width={1020} height={30} fill="#1a1d2a" />
      {Array.from({ length: 3 }).map((_, r) =>
        Array.from({ length: 7 }).map((__, c) => {
          const x = 3130 + c * 130, y = 1760 + r * 150;
          const main = r === 1 && c === 2;
          const on = main ? lit : random(`pw${r}${c}`) < 0.3 ? 0.6 : 0;
          return (
            <g key={`${r}${c}`}>
              <rect x={x} y={y} width={70} height={95} fill={on ? "url(#gWinLitCool)" : "#0c0f1c"} opacity={on ? 0.4 + on * 0.6 : 1} />
              {main && on > 0 && (
                <g>
                  {/* indsat med telefonrør */}
                  <clipPath id="pcl"><rect x={x} y={y} width={70} height={95} /></clipPath>
                  <g clipPath="url(#pcl)">
                    <Person id="inmate" x={x + 36} y={y + 150} s={0.5} pose="phone" look={LOOKS.c3} t={t} light={-1} rim="#cfe0ff" />
                  </g>
                  {talk && <circle cx={x + 35} cy={y + 40} r={60 + beatPulse(t) * 25} fill="url(#rBlue)" opacity={0.6} />}
                </g>
              )}
              {/* tremmer – falder ned på "fængslet" for hovedvinduet */}
              {Array.from({ length: 5 }).map((___, k) => (
                <rect key={k} x={x + 6 + k * 14} y={main ? y - 95 * (1 - bars) : y} width={4} height={95} fill="#0a0b12" />
              ))}
              {main && <rect x={x} y={y + 44} width={70} height={4} fill="#0a0b12" opacity={bars} />}
            </g>
          );
        }),
      )}
      {/* tårn */}
      <rect x={3920} y={1260} width={120} height={1240} fill="#20243a" />
      <path d="M3890,1260 L4070,1260 L4050,1180 L3910,1180Z" fill="#161a28" />
      <rect x={3930} y={1190} width={100} height={50} fill="#eaf2ff" opacity={0.75 * (1 - dawn)} />
      {/* søgelys */}
      <g transform={`translate(3980,1215) rotate(${100 + sweep})`} opacity={0.55 * (1 - dawn)} style={{ mixBlendMode: "screen" }}>
        <polygon points="0,-12 1600,-260 1600,260 0,12" fill="url(#gSearch)" />
      </g>
      {/* mur med pigtråd */}
      <rect x={2900} y={2180} width={1400} height={320} fill="#3a3a48" />
      <rect x={2900} y={2180} width={1400} height={320} fill="#000" opacity={0.25} />
      {Array.from({ length: 14 }).map((_, i) => (
        <rect key={i} x={2900 + i * 100} y={2180} width={3} height={320} fill="#000" opacity={0.3} />
      ))}
      {Array.from({ length: 70 }).map((_, i) => (
        <circle key={i} cx={2905 + i * 20} cy={2168} r={9} fill="none" stroke="#7a7a88" strokeWidth={2} />
      ))}
      {/* stemme-bølger gennem luften fra telefonboksen til vinduet */}
      {talk &&
        Array.from({ length: 6 }).map((_, i) => {
          const u = ((t * 0.9 + i / 6) % 1);
          const x = lerp(3520, 3445, u), y = lerp(2330, 1960, u);
          return <circle key={i} cx={x} cy={y} r={14 + u * 30} fill="none" stroke="#bcd4ff" strokeWidth={4} opacity={Math.sin(u * Math.PI) * 0.7} />;
        })}
    </g>
  );
};

/* ---------------- telefonboks ---------------- */
const Booth: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const ring = pulse(t, T.roret, 0.6);
  return (
    <g>
      <rect x={3430} y={2230} width={190} height={420} fill="#6a1a1a" />
      <rect x={3445} y={2280} width={160} height={350} fill="#a8c8e8" opacity={0.18} />
      <rect x={3430} y={2230} width={190} height={46} fill="#2a0c0c" />
      <text x={3525} y={2263} textAnchor="middle" fontFamily="Anton" fontSize={26} fill="#fff2c4" letterSpacing={4}>TELEFON</text>
      <rect x={3445} y={2276} width={160} height={10} fill="#fff6d8" opacity={0.9} />
      <ellipse cx={3525} cy={2300} rx={180} ry={120} fill="url(#rWarm)" opacity={0.6} />
      <Person id="hero-b" x={3520} y={GROUND + 40} s={1.15} pose="phone" look={LOOKS.hero} t={t} light={-1} rim="#ffd28a" />
      {/* apparat + ledning */}
      <rect x={3580} y={2380} width={30} height={60} rx={4} fill="#1a1a20" />
      <path d={`M3595,2440 Q3570,2480 3545,2390`} stroke="#111" strokeWidth={3} fill="none" />
      <circle cx={3545} cy={2390} r={70} fill="url(#rHot)" opacity={ring * 0.8} />
      {[0, 1, 2].map((i) => (
        <rect key={i} x={3430 + i * 63} y={2280} width={4} height={360} fill="#4a1010" />
      ))}
      <rect x={3430} y={2440} width={190} height={6} fill="#4a1010" />
    </g>
  );
};

/* ---------------- papirflyet ---------------- */
type WP = [number, number, number, number]; // t, x, y, skala
const catmull = (pts: WP[], t: number) => {
  let i = 0;
  while (i < pts.length - 2 && pts[i + 1][0] <= t) i++;
  const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
  const u = clamp((t - p1[0]) / (p2[0] - p1[0]));
  const cr = (a: number, b: number, c: number, d: number) => 0.5 * (2 * b + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u * u * u);
  return [cr(p0[1], p1[1], p2[1], p3[1]), cr(p0[2], p1[2], p2[2], p3[2]), lerp(p1[3], p2[3], u)];
};

export const planeFlights = (T: Times): WP[][] => [
  [
    [T.dromer - 1.9, 640, -60, 1],
    [T.dromer - 1.2, 520, 120, 1],
    [T.dromer - 0.2, 280, 470, 1],
    [T.ikk1 - 0.1, 470, 760, 1],
    [T.laenge - 0.9, 900, 1700, 1.1],
    [T.laenge - 0.1, 1220, 2330, 1.2],
    [T.toer - 0.2, 1900, 2390, 1.2],
    [T.gaden - 0.5, 2150, 2480, 1.25],
    [T.gaden, 2260, 2600, 1.25],
    [T.brodre - 0.6, 2268, 2604, 1.25],
    [T.brodre + 0.2, 2600, 2300, 1.1],
    [T.faengslet + 0.2, 3300, 1900, 0.45],
    [T.faengslet + 0.8, 3430, 1830, 0.0],
  ],
  [
    [T.graede - 1.2, 3600, 2300, 0.0],
    [T.graede - 0.8, 3700, 2200, 1.1],
    [T.graede + 0.4, 4300, 1900, 1.2],
    [T.tvivl, 4700, 1980, 1.2],
    [T.dem - 0.3, 4840, 2120, 1.1],
    [T.youngin - 0.8, 4850, 2132, 1.1],
  ],
  [
    [T.youngin - 0.8, 4850, 2132, 1.1],
    [T.youngin - 0.2, 5300, 2250, 1.2],
    [T.blok, 5640, 2440, 1.2],
    [T.alt - 0.05, 5660, 2462, 1.2],
    [T.forstaar, 5720, 2470, 1.2],
    [T.gravid - 0.8, 6050, 2050, 1.2],
    [T.gravid - 0.1, 6380, 1840, 1.15],
    [T.graat, 6384, 1842, 1.15],
  ],
];

const Plane: React.FC<{ x: number; y: number; s: number; a: number }> = ({ x, y, s, a }) => (
  <g transform={`translate(${x},${y}) rotate(${a}) scale(${s})`}>
    <circle r={60} fill="url(#rHot)" opacity={0.35} />
    <path d="M-34,-4 L36,0 L-26,14Z" fill="#c9c3b4" />
    <path d="M-34,-4 L36,0 L-30,-18Z" fill="#fbf8f0" />
    <path d="M-34,-4 L36,0" stroke="#9a9488" strokeWidth={1.4} />
    <path d="M-30,4 L30,1" stroke="#fff" strokeWidth={1} opacity={0.6} />
  </g>
);

const Planes: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const els: React.ReactNode[] = [];
  planeFlights(T).forEach((pts, fi) => {
    if (t < pts[0][0] || t > pts[pts.length - 1][0]) return;
    const [x, y, s] = catmull(pts, t);
    const [x2, y2] = catmull(pts, t + 0.04);
    const resting = Math.hypot(x2 - x, y2 - y) < 0.5;
    const a = resting ? -8 : (Math.atan2(y2 - y, x2 - x) * 180) / Math.PI;
    // lysende spor
    for (let k = 1; k <= 10; k++) {
      const [tx, ty, ts] = catmull(pts, t - k * 0.035);
      if (t - k * 0.035 < pts[0][0] || resting) break;
      els.push(<circle key={`tr${fi}-${k}`} cx={tx} cy={ty} r={(9 - k * 0.7) * ts} fill="#fff1c8" opacity={0.5 * (1 - k / 11)} />);
    }
    els.push(<Plane key={`p${fi}`} x={x} y={y + (resting ? Math.sin(t * 3) * 1.5 : 0)} s={s} a={a} />);
  });
  // "vinde": mange fly over taget
  if (t > T.vinde - 0.3) {
    const d = t - (T.vinde - 0.3);
    for (let i = 0; i < 36; i++) {
      const st = random(`vp${i}`) * 0.9;
      const dd = d - st;
      if (dd < 0) continue;
      const x0 = 6300 + (random(`vx${i}`) - 0.5) * 500;
      const y0 = -380;
      const vx = 260 + random(`vv${i}`) * 520;
      const vy = -180 - random(`vu${i}`) * 320;
      const x = x0 + vx * dd + Math.sin(dd * 2 + i) * 40;
      const y = y0 + vy * dd + dd * dd * 40;
      els.push(<Plane key={`v${i}`} x={x} y={y} s={0.8 + random(`vs${i}`) * 0.7} a={(Math.atan2(vy + dd * 80, vx) * 180) / Math.PI} />);
    }
  }
  return <g>{els}</g>;
};

/* ---------------- tag A: helten kaster flyet ---------------- */
const RoofHero: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const throwT = T.dromer - 1.9;
  const k = clamp((t - (throwT - 0.35)) / 0.35);
  const back = t < throwT - 0.35;
  return (
    <g>
      <Person id="hero-r" x={700} y={100} s={1.15} pose={back ? "throw" : k < 1 ? "throw" : "stand"} k={back ? 0 : k} look={LOOKS.hero} t={t} light={-1} rim="#c8d4ff" />
      {/* tagkant, antenne, skorsten */}
      <rect x={-210} y={92} width={1120} height={16} fill="#2a2a34" />
      <rect x={60} y={-60} width={70} height={160} fill="#3a2e2a" />
      <rect x={50} y={-72} width={90} height={16} fill="#2a2420" />
      <path d="M380,100 L380,-160 M340,-120 L420,-120 M350,-90 L410,-90" stroke="#1a1c26" strokeWidth={6} />
    </g>
  );
};

/* ---------------- vindue: drømmer (A, 5. sal) og "dem der ikke gør" (A, 4. sal) ---------------- */
const winRect = (b: BuildingSpec, f: number, i: number) => {
  const bw = b.w / b.bays;
  const ww = bw * 0.46;
  const fy = GROUND - 400 - (f + 1) * 300;
  return { x: b.x + bw * i + (bw - ww) / 2, y: fy + 46, w: ww, h: 190 };
};
const Frame: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => (
  <g>
    <rect x={x - 10} y={y - 10} width={w + 20} height={h + 20} fill="none" stroke="#2a1e14" strokeWidth={12} />
    <rect x={x + w / 2 - 3} y={y} width={6} height={h} fill="#2a1e14" />
    <rect x={x} y={y + h * 0.36} width={w} height={6} fill="#2a1e14" />
    <rect x={x - 22} y={y + h + 8} width={w + 44} height={16} fill="#c8c0b0" />
    <rect x={x - 22} y={y + h + 24} width={w + 44} height={14} fill="url(#gShadowDown)" />
  </g>
);

const DreamWindow: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const r = winRect(BUILDINGS[0], 5, 1);
  const d = ap(t, T.dromer, 0.5);
  return (
    <g>
      <clipPath id="dwc"><rect x={r.x} y={r.y} width={r.w} height={r.h} /></clipPath>
      <rect x={r.x} y={r.y} width={r.w} height={r.h} fill="#1a2550" />
      <g clipPath="url(#dwc)">
        <rect x={r.x} y={r.y} width={r.w} height={r.h} fill="url(#gWinLitCool)" opacity={0.35} />
        {/* pige ved vinduet, kigger op */}
        <g transform={`translate(${r.x + r.w * 0.55},${r.y + r.h + 60}) scale(0.62)`}>
          <path d="M-60,0 C-58,-80 -40,-120 0,-124 C40,-120 58,-80 60,0Z" fill="#2a1a3a" />
          <path d="M-22,-128 C-30,-180 30,-196 28,-140 C26,-120 10,-112 0,-112 C-12,-112 -20,-118 -22,-128Z" fill="#3a2016" />
          <path d="M-26,-150 C-40,-210 40,-220 34,-150 C40,-110 30,-80 24,-60 L18,-120 C10,-160 -14,-160 -20,-130 L-30,-70Z" fill="#140a08" />
          <circle cx={14} cy={-150} r={3} fill="#fff" opacity={0.8} />
        </g>
        {/* drømmebobler: stjerner */}
        {d > 0 &&
          Array.from({ length: 7 }).map((_, i) => {
            const u = (t * 0.4 + i / 7) % 1;
            return (
              <g key={i} transform={`translate(${r.x + 20 + random(`ds${i}`) * (r.w - 40)},${r.y + r.h * 0.8 - u * r.h * 0.8}) rotate(${t * 60 + i * 40}) scale(${(0.6 + random(`dz${i}`) * 0.6) * d})`} opacity={Math.sin(u * Math.PI)}>
                <path d="M0,-10 L2.5,-2.5 L10,0 L2.5,2.5 L0,10 L-2.5,2.5 L-10,0 L-2.5,-2.5Z" fill="#ffe6a3" />
              </g>
            );
          })}
      </g>
      <Frame {...r} />
      <circle cx={r.x + r.w / 2} cy={r.y + r.h / 2} r={180} fill="url(#rBlue)" opacity={0.35 + d * 0.4} style={{ mixBlendMode: "screen" }} />
    </g>
  );
};

const SleepWindow: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const r = winRect(BUILDINGS[0], 4, 2);
  const off = t > T.ikk1 ? 1 : 0;
  const flick = t > T.ikk1 - 0.15 && t < T.ikk1 ? (Math.floor(t * 30) % 2) : 0;
  const curtain = smooth((t - (T.ikk1 - 0.6)) / 0.5);
  return (
    <g>
      <rect x={r.x} y={r.y} width={r.w} height={r.h} fill={off || flick ? "#0b1026" : "url(#gWinLit)"} />
      {!off && <ellipse cx={r.x + r.w / 2} cy={r.y + r.h * 0.4} rx={r.w * 0.6} ry={r.h * 0.4} fill="url(#rHot)" opacity={0.4} />}
      {/* gardin trækkes for */}
      <rect x={r.x} y={r.y} width={(r.w / 2) * curtain} height={r.h} fill="url(#gCurtain)" opacity={0.9} />
      <rect x={r.x + r.w - (r.w / 2) * curtain} y={r.y} width={(r.w / 2) * curtain} height={r.h} fill="url(#gCurtain)" opacity={0.9} />
      <Frame {...r} />
      {!off && <circle cx={r.x + r.w / 2} cy={r.y + r.h / 2} r={200} fill="url(#rWarm)" opacity={0.6} />}
      {off > 0 && t < T.ikk1 + 1.5 &&
        ["z", "z", "Z"].map((z, i) => {
          const u = clamp((t - T.ikk1 - i * 0.25) / 1.0);
          return u > 0 && u < 1 ? (
            <text key={i} x={r.x + r.w + 10 + u * 50 + i * 16} y={r.y + 40 - u * 90} fontFamily="Playfair" fontStyle="italic" fontSize={34 + i * 8} fill="#cfd8f0" opacity={Math.sin(u * Math.PI)}>{z}</text>
          ) : null;
        })}
    </g>
  );
};

/* ---------------- busstoppested (B) ---------------- */
const BusStop: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const x = 1150;
  const L = T.laenge;
  // uret ræser frem på "længe"
  const mins = 23 * 60 + 41 + clamp((t - (L - 0.5)) / 1.4) * 140 + t / 60;
  const ma = (mins % 60) * 6, ha = ((mins / 60) % 12) * 30;
  const late = t > L ? (Math.floor(t * 3) % 2 ? 1 : 0.35) : 0;
  return (
    <g>
      {/* læskur */}
      <rect x={x - 30} y={2240} width={360} height={14} fill="#2a2e3a" />
      <rect x={x - 20} y={2254} width={10} height={360} fill="#3a3e4a" />
      <rect x={x + 310} y={2254} width={10} height={360} fill="#3a3e4a" />
      <rect x={x} y={2260} width={300} height={290} fill="#a8c8e8" opacity={0.12} />
      <path d={`M${x + 20},${2540} L${x + 110},${2270} L${x + 130},${2270} L${x + 40},${2540}Z`} fill="#fff" opacity={0.06} />
      {/* bænk */}
      <rect x={x + 40} y={2470} width={220} height={14} fill="#3a2a1e" />
      {/* skilt med ur og "FORSINKET" */}
      <rect x={x + 330} y={2050} width={8} height={560} fill="#2a2e3a" />
      <rect x={x + 270} y={1960} width={130} height={110} rx={10} fill="#ffd23a" />
      <text x={x + 335} y={2042} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#1a1a1a">5A</text>
      <g transform={`translate(${x + 334},${2140})`}>
        <circle r={56} fill="#eee8d8" stroke="#1a1a1a" strokeWidth={6} />
        {Array.from({ length: 12 }).map((_, i) => <rect key={i} x={-2} y={-50} width={4} height={10} fill="#1a1a1a" transform={`rotate(${i * 30})`} />)}
        <path d="M-4,6 L0,-30 L4,6Z" fill="#111" transform={`rotate(${ha})`} />
        <path d="M-3,8 L0,-46 L3,8Z" fill="#c21d2a" transform={`rotate(${ma})`} />
        <circle r={5} fill="#111" />
      </g>
      <rect x={x + 250} y={2210} width={170} height={40} fill="#0a0a0e" />
      <text x={x + 335} y={2240} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={22} fill="#ff7a3a" opacity={late}>FORSINKET</text>
      <Person id="waiter" x={x + 150} y={GROUND + 60} s={1.12} pose={t > L ? "crossed" : "pocket"} look={LOOKS.waiter} t={t} light={1} rim="#ffd28a" />
    </g>
  );
};

/* ---------------- dør + ringeklokke (B, opgang) ---------------- */
const DoorGuy: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const reach = smooth((t - (T.toer - 1.3)) / 0.6) * (1 - smooth((t - (T.toer - 0.05)) / 0.25));
  return (
    <g>
      <Person id="door" x={2030} y={GROUND + 70} s={1.12} pose="dap" k={reach} look={LOOKS.door} t={t} flip light={1} rim="#ffd28a" />
      {/* knappen lyser når fingeren er tæt på */}
      <circle cx={1912} cy={2420} r={40} fill="url(#rHot)" opacity={reach * 0.7} />
    </g>
  );
};

/* ---------------- hjørnet: ham på gaden + ni-til-fem ---------------- */
const Corner: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const look = ap(t, T.gaden, 0.3);
  const ni = t > T.ni ? 1 : 0;
  const fem = t > T.fem ? 1 : 0;
  const walk = clamp((t - (T.ni - 1.4)) / 2.2);
  const wx = lerp(3050, 2580, walk);
  const ro = ap(t, T.ro, 0.8);
  const bp = beatPulse(t);
  return (
    <g>
      {/* "ÅBENT 9–17"-neon over kiosken */}
      <rect x={2520} y={2215} width={300} height={70} rx={10} fill="#07060b" />
      <g filter="url(#fNeon)">
        <text x={2560} y={2272} fontFamily="Anton" fontSize={52} fill="none" stroke={ni ? "#7ae8ff" : "#1e3038"} strokeWidth={3}>ÅBENT</text>
        <text x={2700} y={2272} fontFamily="Anton" fontSize={52} fill="none" stroke={ni ? "#ff7ad8" : "#3a2034"} strokeWidth={3}>9</text>
        <text x={2732} y={2272} fontFamily="Anton" fontSize={52} fill="none" stroke={fem ? "#ff7ad8" : "#3a2034"} strokeWidth={3}>–17</text>
      </g>
      {ni > 0 && <ellipse cx={2670} cy={2250} rx={240} ry={110} fill="url(#rCyan)" opacity={0.3 + bp * 0.1} style={{ mixBlendMode: "screen" }} />}
      <Person id="street" x={2260} y={GROUND + 70} s={1.15} pose="pocket" look={LOOKS.street} t={t} light={-1} rim="#ffd28a" />
      {/* han kigger ned på flyet: lille nik */}
      <circle cx={2262} cy={GROUND + 20} r={70} fill="url(#rHot)" opacity={look * 0.4 * (1 - ap(t, T.brodre, 0.4))} />
      <Person id="worker" x={wx} y={GROUND + 90} s={1.15} pose={walk > 0 && walk < 1 ? "walk" : "bags"} look={LOOKS.worker} t={t} flip light={1} rim="#ffd28a" />
      {/* madkasse / taske */}
      <rect x={wx - 60} y={GROUND - 20} width={44} height={34} rx={6} fill="#3a2a1a" />
      {/* "ro i det": blød varm ring mellem dem */}
      {ro > 0 && t < T.brodre + 0.5 && <ellipse cx={2420} cy={GROUND - 120} rx={420 * ro} ry={260 * ro} fill="url(#rWarm)" opacity={0.7 * (1 - ap(t, T.brodre, 0.5))} />}
    </g>
  );
};

/* ---------------- mors køkkenvindue (D, stue) + bror der forsvinder ---------------- */
const MamaWindow: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const r = winRect(BUILDINGS[3], 0, 1);
  const cry = ap(t, T.graede - 0.1, 0.3);
  const warm = ap(t, T.dem - 0.2, 0.6);
  const tears: React.ReactNode[] = [];
  if (cry > 0) {
    for (let i = 0; i < 4; i++) {
      const u = ((t - T.graede) * 0.9 + i * 0.25) % 1;
      if (u < 0) continue;
      const ex = r.x + r.w * 0.47 + 7, ey = r.y + 96;
      tears.push(<ellipse key={i} cx={ex + (i % 2 ? 3 : -3) * 0} cy={ey + u * 34} rx={2.2} ry={3} fill="#e8f4ff" opacity={(1 - u) * cry} />);
    }
  }
  return (
    <g>
      <clipPath id="mwc"><rect x={r.x} y={r.y} width={r.w} height={r.h} /></clipPath>
      <rect x={r.x} y={r.y} width={r.w} height={r.h} fill="url(#gWinLit)" />
      <g clipPath="url(#mwc)">
        {/* køkken: fliser, lampe, billede af broren */}
        <rect x={r.x} y={r.y} width={r.w} height={r.h * 0.5} fill="#e8d6b0" opacity={0.4} />
        <rect x={r.x + r.w * 0.68} y={r.y + 24} width={36} height={46} fill="#3a2414" />
        <rect x={r.x + r.w * 0.68 + 4} y={r.y + 28} width={28} height={38} fill="#c58a4a" opacity={1 - ap(t, T.forsvinde, 0.8) * 0.85} />
        <circle cx={r.x + r.w * 0.68 + 18} cy={r.y + 42} r={6} fill="#3a2010" opacity={1 - ap(t, T.forsvinde, 0.8)} />
        <path d={`M${r.x + r.w * 0.68 + 8},${r.y + 66} q10,-16 20,0`} fill="#3a2010" opacity={1 - ap(t, T.forsvinde, 0.8)} />
        {/* mor: tørklæde, bøjet hoved */}
        <g transform={`translate(${r.x + r.w * 0.42},${r.y + r.h + 10}) scale(0.95)`}>
          <path d="M-62,0 C-60,-70 -40,-100 0,-104 C40,-100 60,-70 62,0Z" fill="#5a2a3a" />
          <g transform={`rotate(${cry * 14},0,-104)`}>
            <path d="M-20,-112 C-26,-150 24,-160 26,-120 C26,-104 14,-96 2,-96 C-10,-96 -18,-102 -20,-112Z" fill="#b07a58" />
            <path d="M-28,-118 C-36,-170 38,-180 34,-124 L30,-100 C24,-130 -2,-148 -22,-130 L-34,-96Z" fill="#2a1a2a" />
            <path d="M6,-122 q6,3 12,0" stroke="#3a1a10" strokeWidth={2.2} fill="none" />
            <path d="M8,-106 q5,-2 9,1" stroke="#5a2a1a" strokeWidth={2} fill="none" />
          </g>
          {/* hånd mod kinden (ikke over ansigtet) */}
          <ellipse cx={-30} cy={-100 + (1 - cry) * 40} rx={9} ry={11} fill="#b07a58" />
        </g>
        {tears}
        <rect x={r.x} y={r.y + r.h - 26} width={r.w} height={26} fill="#5a3a22" />
        <rect x={r.x + 20} y={r.y + r.h - 40} width={24} height={16} fill="#eee" />
      </g>
      <Frame {...r} />
      <circle cx={r.x + r.w / 2} cy={r.y + r.h / 2} r={220} fill="url(#rWarm)" opacity={0.5 + warm * 0.4} />
      {warm > 0 && <circle cx={r.x + r.w / 2} cy={r.y + r.h + 10} r={120} fill="url(#rHot)" opacity={warm * 0.5 * (1 - ap(t, T.youngin, 0.6))} />}
    </g>
  );
};

const Brother: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const F = T.forsvinde;
  if (t > F + 1.6 || t < T.graede - 2.5) return null;
  const walk = clamp((t - (T.graede - 0.4)) / 2.0);
  const x = lerp(4980, 5160, walk);
  const gone = ap(t, F - 0.05, 0.7);
  const parts: React.ReactNode[] = [];
  if (gone > 0) {
    for (let i = 0; i < 60; i++) {
      const d = t - F;
      const px = x + (random(`bx${i}`) - 0.5) * 70 + d * (80 + random(`bv${i}`) * 160);
      const py = GROUND + 60 - random(`by${i}`) * 260 - d * (40 + random(`bu${i}`) * 120);
      parts.push(<rect key={i} x={px} y={py} width={6} height={6} fill="#e8dcc8" opacity={clamp(gone * 2) * (1 - clamp(d / 1.4))} transform={`rotate(${d * 200 + i * 30},${px},${py})`} />);
    }
  }
  return (
    <g>
      <g opacity={1 - gone}>
        <Person id="brother" x={x} y={GROUND + 70} s={1.12} pose={walk > 0 && walk < 1 ? "walk" : "pocket"} look={LOOKS.brother} t={t} light={-1} rim="#ffd28a" />
      </g>
      {parts}
      {gone > 0 && <ellipse cx={x + 60} cy={GROUND - 100} rx={260} ry={200} fill="#9aa6c8" opacity={0.25 * (1 - clamp((t - F) / 1.4))} filter="url(#fBlur30)" />}
    </g>
  );
};

/* ---------------- blokken (E): youngin, vejskilt, storebror ---------------- */
const Youngin: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const altK = ap(t, T.alt, 0.2);
  const nokK = t > T.nok ? 1 : 0;
  const stand = t > T.valg - 0.9;
  const walk = clamp((t - (T.valg - 0.9)) / 1.0);
  const yx = stand ? lerp(5660, 6020, walk) : 5660;
  const sh = ap(t, T.forstaar - 0.5, 0.6);
  const ox = lerp(5400, 5960, clamp((t - (T.valg + 0.1)) / 1.0));
  const red = t > T.valg ? (Math.floor(t * 6) % 2 ? 1 : 0.6) : 0;
  return (
    <g>
      {/* bænk + basketball */}
      <rect x={5560} y={2560} width={240} height={14} fill="#4a3424" />
      <rect x={5570} y={2574} width={10} height={60} fill="#2a2a30" />
      <rect x={5780} y={2574} width={10} height={60} fill="#2a2a30" />
      <g transform={`translate(${5830 + (stand ? walk * 60 : 0)},${GROUND + 52})`}>
        <circle r={24} fill="#d86a2a" />
        <path d="M-24,0 L24,0 M0,-24 L0,24 M-16,-17 Q0,0 -16,17 M16,-17 Q0,0 16,17" stroke="#3a1a0a" strokeWidth={2} fill="none" />
      </g>
      {/* vejskilt: HJEM ← / → GADEN */}
      <g transform="translate(6140,0)">
        <rect x={-6} y={2120} width={12} height={500} fill="#3a3e4a" />
        <path d="M-190,2160 L-10,2160 L-10,2230 L-190,2230 L-220,2195Z" fill="#2a5a3a" />
        <text x={-100} y={2214} textAnchor="middle" fontFamily="Anton" fontSize={44} fill="#f4f1ea">HJEM</text>
        <path d="M10,2250 L190,2250 L220,2285 L190,2320 L10,2320Z" fill={red ? "#c21d2a" : "#5a1a1e"} opacity={red ? 1 : 0.8} />
        <text x={100} y={2303} textAnchor="middle" fontFamily="Anton" fontSize={44} fill="#f4f1ea">GADEN</text>
        {red > 0 && <ellipse cx={110} cy={2285} rx={220} ry={120} fill="url(#rRed)" opacity={0.5 * red} style={{ mixBlendMode: "screen" }} />}
      </g>
      <Person id="young" x={yx} y={GROUND + (stand ? 74 : 40)} s={1.0} pose={stand ? (walk < 1 ? "walk" : "pocket") : "sit"} look={LOOKS.young} t={t} light={-1} rim="#ffd28a" />
      {/* tomme lommer på "alt" */}
      {altK > 0 && !stand && (
        <g opacity={altK}>
          <path d={`M${yx - 22},${GROUND - 70} l-10,22 l16,-4Z`} fill="#f4f1ea" />
          <path d={`M${yx + 20},${GROUND - 70} l14,20 l-16,-2Z`} fill="#f4f1ea" />
        </g>
      )}
      {/* en mønt der triller væk på "nok" */}
      {nokK > 0 && (
        <g transform={`translate(${yx + 40 + (t - T.nok) * 160},${GROUND + 60 - Math.abs(Math.sin((t - T.nok) * 9)) * 40 * Math.exp(-(t - T.nok) * 2)})`} opacity={1 - clamp((t - T.nok - 1) / 0.4)}>
          <ellipse rx={10} ry={10} fill="url(#gGold)" />
          <circle r={30} fill="url(#rHot)" opacity={0.5} />
        </g>
      )}
      {/* storebror kommer og lægger hånden på skulderen */}
      {t > T.valg && (
        <Person id="older" x={ox} y={GROUND + 80} s={1.12} pose={sh > 0.5 ? "shoulder" : "walk"} look={LOOKS.older} t={t} light={-1} rim="#ffd28a" />
      )}
      {sh > 0 && <circle cx={6010} cy={GROUND - 170} r={150} fill="url(#rHot)" opacity={sh * 0.35 * (1 - ap(t, T.gravid - 0.6, 0.5))} />}
    </g>
  );
};

/* ---------------- den gravide kvinde (E, 2. sal) ---------------- */
const MotherToBe: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const r = winRect(BUILDINGS[4], 1, 3);
  const g = ap(t, T.gravid - 0.1, 0.4);
  const worry = ap(t, T.bekym - 0.1, 0.4) * (1 - ap(t, T.bedste, 0.6));
  const mobile = ap(t, T.foede - 0.1, 0.5);
  const hb = Math.max(0, Math.sin(t * Math.PI * (107.7 / 60))) ** 8;
  const kaH = ap(t, T.ka - 0.05, 0.4);
  const rainOn = worry;
  return (
    <g>
      <clipPath id="gwc"><rect x={r.x} y={r.y} width={r.w} height={r.h} /></clipPath>
      <rect x={r.x} y={r.y} width={r.w} height={r.h} fill="url(#gWinLit)" />
      <g clipPath="url(#gwc)">
        <rect x={r.x} y={r.y} width={r.w} height={r.h} fill="#ffcf8a" opacity={0.25} />
        {/* uro med stjerner (barneværelse) */}
        {mobile > 0 && (
          <g transform={`translate(${r.x + 28},${r.y}) rotate(${Math.sin(t * 1.4) * 8})`} opacity={mobile}>
            <line x1={0} y1={0} x2={0} y2={40 * mobile} stroke="#5a3a22" strokeWidth={1.5} />
            <line x1={-20} y1={40 * mobile} x2={20} y2={40 * mobile} stroke="#5a3a22" strokeWidth={1.5} />
            {[-20, 0, 20].map((dx, i) => (
              <g key={i} transform={`translate(${dx},${40 * mobile + 16 + i * 4}) rotate(${t * 40 + i * 50})`}>
                <path d="M0,-7 L2,-2 L7,0 L2,2 L0,7 L-2,2 L-7,0 L-2,-2Z" fill={["#ffe6a3", "#a8d8ff", "#ffb0c8"][i]} />
              </g>
            ))}
          </g>
        )}
        {/* kvinde i profil: knold, lang hals, mave, hånd på maven */}
        <g transform={`translate(${r.x + r.w * 0.56},${r.y + r.h + 4}) scale(0.82) rotate(${worry * 4},0,-150)`}>
          <path d="M-26,0 C-30,-60 -32,-110 -26,-150 C-20,-178 16,-180 22,-152 C26,-130 20,-118 22,-104 C40,-96 58,-70 56,-40 C54,-18 40,-4 30,0Z" fill="#2a1622" />
          {/* hoved + knold + creol */}
          <path d="M-10,-182 C-16,-212 20,-222 28,-196 C32,-186 34,-178 30,-174 L32,-168 L26,-166 C22,-160 10,-158 2,-162 L-4,-156 L-14,-160Z" fill="#2a1622" />
          <circle cx={-10} cy={-212} r={15} fill="#1a0c14" />
          <circle cx={6} cy={-178} r={5} fill="none" stroke="#f6cf6a" strokeWidth={1.6} />
          {/* hånd på maven */}
          <path d="M-8,-130 C6,-110 24,-80 34,-66" stroke="#2a1622" strokeWidth={13} strokeLinecap="round" fill="none" />
          <ellipse cx={38} cy={-62} rx={11} ry={8} fill="#3a2030" />
          {/* glød i maven: hjerteslag */}
          <circle cx={36} cy={-60} r={30 + hb * 10} fill="url(#rHot)" opacity={g * (0.45 + hb * 0.5) + kaH * 0.3} />
          {/* rim light */}
          <path d="M22,-104 C40,-96 58,-70 56,-40" stroke="#ffe0b0" strokeWidth={3} fill="none" opacity={0.7} />
        </g>
      </g>
      {/* regn på ruden (bekymringer) */}
      {rainOn > 0 &&
        Array.from({ length: 10 }).map((_, i) => {
          const u = (t * 0.6 + random(`rr${i}`)) % 1;
          return <line key={i} x1={r.x + 8 + random(`rx${i}`) * (r.w - 16)} y1={r.y + u * r.h} x2={r.x + 8 + random(`rx${i}`) * (r.w - 16)} y2={r.y + u * r.h + 16} stroke="#dfe8ff" strokeWidth={2} opacity={rainOn * 0.6} />;
        })}
      <Frame {...r} />
      <circle cx={r.x + r.w / 2} cy={r.y + r.h / 2} r={220} fill="url(#rWarm)" opacity={0.55 + kaH * 0.3} />
    </g>
  );
};

/* ---------------- politilys (galt / brutal) ---------------- */
const Police: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const a = T.galt - 0.3, b = T.bedste - 0.2;
  if (t < a - 1.5 || t > b + 1.5) return null;
  const on = clamp((t - a) / 0.15) * (1 - clamp((t - b) / 0.5));
  const x = lerp(7400, 5200, clamp((t - (a - 1.0)) / 3.2));
  const ph = Math.floor(t * 8) % 2;
  return (
    <g>
      <g style={{ mixBlendMode: "screen" }} opacity={on}>
        <ellipse cx={x + 60} cy={2000} rx={900} ry={700} fill={ph ? "url(#rBlue)" : "url(#rRed)"} opacity={0.55} />
        <ellipse cx={x - 300} cy={1700} rx={600} ry={500} fill={ph ? "url(#rRed)" : "url(#rBlue)"} opacity={0.35} />
      </g>
      <Car x={x} y={2900} s={1.0} dir={-1} lights={1} color="#e8e8ee" />
      <rect x={x - 60} y={2650} width={120} height={20} rx={6} fill={ph ? "#3a6aff" : "#ff2a3c"} opacity={on} />
      <circle cx={x} cy={2660} r={120} fill={ph ? "url(#rBlue)" : "url(#rRed)"} opacity={on} />
    </g>
  );
};

/* ---------------- taget på blokken: crewet, vinde, alene ---------------- */
const RoofE: React.FC<{ t: number; T: Times }> = ({ t, T }) => {
  const top = -200;
  const crewIn = ap(t, T.brodre2 - 0.6, 0.6);
  const up = ap(t, T.vinde - 0.15, 0.25);
  const fade = ap(t, T.finde, 0.9);
  const sit = t > T.finde + 0.3;
  const crew: [string, number, number][] = [["c1", 6280, 0.3], ["c2", 6460, 0.9], ["c3", 6820, 1.4]];
  return (
    <g>
      <rect x={5390} y={top - 8} width={1420} height={16} fill="#2a2a34" />
      <rect x={5600} y={top - 160} width={160} height={160} fill="#3a3a44" />
      <rect x={5590} y={top - 172} width={180} height={16} fill="#2a2a34" />
      <path d={`M5900,${top} L5900,${top - 300} M5860,${top - 260} L5940,${top - 260}`} stroke="#1a1c26" strokeWidth={7} />
      {crew.map(([l, x, ph]) => (
        <g key={l} opacity={crewIn * (1 - fade)}>
          <Person id={`cr${l}`} x={x} y={top + 4} s={1.12} pose={up > 0 ? "up" : "stand"} k={up} look={LOOKS[l]} t={t + ph} flip={x > 6600} light={-1} rim="#ffcf86" />
        </g>
      ))}
      <Person id="hero-e" x={6640} y={top + (sit ? 30 : 4)} s={1.15} pose={sit ? "sit" : up > 0 ? "up" : "stand"} k={up * (1 - fade)} look={LOOKS.hero} t={t} light={-1} rim="#ffd28a" />
      {up > 0 && t < T.finde + 0.5 && <circle cx={6550} cy={top - 300} r={500} fill="url(#rHot)" opacity={0.35 * Math.exp(-(t - T.vinde) * 1.5) * (1 - fade)} />}
    </g>
  );
};

/* ---------------- vægmaleri: LOVE OVER MONEY ---------------- */
export const MURAL = { x: 6900, y: 200, w: 900 };
const Mural: React.FC<{ t: number; reveal: number }> = ({ t, reveal }) => {
  const { x, y, w } = MURAL;
  return (
    <g>
      <rect x={x} y={y} width={w} height={GROUND - y} fill="url(#pBrick)" />
      <rect x={x} y={y} width={w} height={GROUND - y} fill="#1a0e10" opacity={0.25} />
      <rect x={x} y={y} width={30} height={GROUND - y} fill="#000" opacity={0.35} />
      <rect x={x - 10} y={y - 20} width={w + 20} height={24} fill="#3a2a24" />
      <clipPath id="murc"><rect x={x} y={y + 160} width={w} height={(GROUND - y) * reveal} /></clipPath>
      <g clipPath="url(#murc)">
        <text x={x + w / 2} y={y + 560} textAnchor="middle" fontFamily="Anton" fontSize={400} fill="#f4f1ea" opacity={0.92}>LOVE</text>
        <text x={x + w / 2} y={y + 820} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={240} fill="#ff9a5a">over</text>
        <text x={x + w / 2} y={y + 1240} textAnchor="middle" fontFamily="Anton" fontSize={330} fill="#f6cf6a" opacity={0.95}>MONEY</text>
        <path d={`M${x + 120},${y + 1300} l0,60 M${x + 330},${y + 1290} l0,90 M${x + 620},${y + 1300} l0,50`} stroke="#f6cf6a" strokeWidth={10} opacity={0.6} />
        <text x={x + w / 2} y={y + 1500} textAnchor="middle" fontFamily="Anton" fontSize={120} fill="#f4f1ea" letterSpacing={30} opacity={0.85}>MERRO8</text>
      </g>
      <rect x={x} y={y} width={w} height={GROUND - y} fill="#ffb06a" opacity={0.06 + Math.sin(t) * 0.01} />
    </g>
  );
};

/* ---------------- gade ---------------- */
const Street: React.FC<{ dawn: number }> = ({ dawn }) => (
  <g>
    <rect x={-2500} y={GROUND} width={13000} height={170} fill="url(#pSlab)" />
    <rect x={-2500} y={GROUND} width={13000} height={170} fill="#0a0812" opacity={0.45 * (1 - dawn * 0.5)} />
    <rect x={-2500} y={GROUND + 160} width={13000} height={22} fill="#6a6670" />
    <rect x={-2500} y={GROUND + 182} width={13000} height={12} fill="#000" opacity={0.6} />
    <rect x={-2500} y={GROUND + 194} width={13000} height={400} fill="url(#pAsphalt)" />
    <rect x={-2500} y={GROUND + 194} width={13000} height={400} fill="#0a0c18" opacity={0.35} />
    {Array.from({ length: 60 }).map((_, i) => (
      <rect key={i} x={-2500 + i * 220} y={GROUND + 390} width={120} height={10} fill="#d8d4c8" opacity={0.6} />
    ))}
    <g filter="url(#fBlur14)" opacity={0.5 * (1 - dawn)}>
      {LAMPS.map((x, i) => (
        <rect key={i} x={x - 60} y={GROUND + 200} width={130} height={340} fill="#ffb867" opacity={0.35} />
      ))}
    </g>
    <rect x={-2500} y={GROUND + 594} width={13000} height={800} fill="#06050a" />
  </g>
);

const LampWash: React.FC<{ on: number }> = ({ on }) => (
  <g style={{ mixBlendMode: "screen" }} opacity={0.6 * on}>
    {LAMPS.map((x) => (
      <ellipse key={x} cx={x} cy={GROUND - 520} rx={480} ry={520} fill="url(#rWarm)" />
    ))}
  </g>
);

const Rain: React.FC<{ t: number; amt: number; view: [number, number, number, number] }> = ({ t, amt, view }) => {
  if (amt <= 0.01) return null;
  const [x0, y0, x1, y1] = view;
  const w = x1 - x0, h = y1 - y0;
  return (
    <g opacity={amt * 0.5}>
      {Array.from({ length: 90 }).map((_, i) => {
        const u = (t * (1.3 + random(`ra${i}`)) + random(`rb${i}`)) % 1;
        const x = x0 + random(`rc${i}`) * w;
        const y = y0 + u * h;
        return <line key={i} x1={x} y1={y} x2={x - h * 0.01} y2={y + h * 0.04} stroke="#cfd8e8" strokeWidth={w * 0.0022} />;
      })}
    </g>
  );
};

const inView = (x0: number, x1: number, vx0: number, vx1: number) => x1 > vx0 - 200 && x0 < vx1 + 200;

export const World: React.FC<{ t: number; view: [number, number, number, number] }> = ({ t, view }) => {
  const T = TT();
  const [vx0, , vx1] = view;
  const near = (a: number, b: number) => inView(a, b, vx0, vx1);
  const dawn = dawnAt(t, T);
  const grey = greyAt(t, T);
  const lampsOn = 1 - ap(t, T.skinne + 0.3, 1.0);
  const muralReveal = smooth((t - (T.alene + 0.4)) / 1.2);
  return (
    <g>
      <Sky t={t} T={T} />
      {near(2900, 4300) && <Prison t={t} T={T} />}
      {BUILDINGS.filter((b) => near(b.x - 300, b.x + b.w + 300)).map((b) => (
        <Building key={b.id} b={b} />
      ))}
      {near(6800, 7900) && <Mural t={t} reveal={muralReveal} />}
      {/* morgenlys på facaderne */}
      {dawn > 0 && <rect x={-2500} y={-1000} width={13000} height={3800} fill="#ffb47a" opacity={dawn * 0.2} style={{ mixBlendMode: "screen" }} />}
      {dawn > 0 && (
        <g style={{ mixBlendMode: "screen" }} opacity={dawn * 0.8}>
          {Array.from({ length: 9 }).map((_, i) => {
            const sy = lerp(700, -420, smooth((t - (T.solen - 0.2)) / 2.6));
            const a = 150 + i * 9 + Math.sin(t * 0.4 + i) * 2;
            const r = 5200;
            const a1 = ((a - 1.6) * Math.PI) / 180, a2 = ((a + 1.6) * Math.PI) / 180;
            return <polygon key={i} points={`7350,${sy} ${7350 + Math.cos(a1) * r},${sy + Math.sin(a1) * r} ${7350 + Math.cos(a2) * r},${sy + Math.sin(a2) * r}`} fill="#ffd9a0" opacity={0.06 + (i % 3) * 0.03} />;
          })}
        </g>
      )}
      <LampWash on={lampsOn} />
      <rect x={-2500} y={GROUND - 260} width={13000} height={520} fill="url(#gHaze)" />
      {near(-200, 900) && <DreamWindow t={t} T={T} />}
      {near(-200, 900) && <SleepWindow t={t} T={T} />}
      {near(-300, 1000) && t < T.ni && <RoofHero t={t} T={T} />}
      {near(4300, 5400) && <MamaWindow t={t} T={T} />}
      {near(5400, 6800) && <MotherToBe t={t} T={T} />}
      {near(5300, 7000) && t > T.gravid && <RoofE t={t} T={T} />}
      <Street dawn={dawn} />
      {LAMPS.filter((x) => near(x - 400, x + 400)).map((x) => (
        <StreetLamp key={x} x={x} y={GROUND + 150} on={lampsOn} />
      ))}
      {near(900, 1700) && <BusStop t={t} T={T} />}
      {near(1700, 2300) && <DoorGuy t={t} T={T} />}
      {near(2000, 3200) && <Corner t={t} T={T} />}
      {near(3300, 3700) && <Booth t={t} T={T} />}
      {near(4700, 5400) && <Brother t={t} T={T} />}
      {near(5300, 6500) && <Youngin t={t} T={T} />}
      {near(400, 800) && <Bike x={420} />}
      {near(3700, 4100) && <Bin x={3900} />}
      {near(-200, 1000) && <Car x={300} y={2860} s={1.0} dir={1} />}
      {near(4800, 7600) && <Police t={t} T={T} />}
      <Planes t={t} T={T} />
      <Rain t={t} amt={grey} view={view} />
      {/* dis + grå */}
      <rect x={-2500} y={-3000} width={13000} height={6400} fill="#2a3060" opacity={0.06 * (1 - dawn)} />
      {grey > 0 && <rect x={-2500} y={-3000} width={13000} height={6400} fill="#6a6e78" opacity={grey * 0.35} />}
    </g>
  );
};
