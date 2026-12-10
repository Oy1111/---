import React from "react";
import { staticFile } from "remotion";
import { C, Banner, leaf } from "../glass/kit";
import { POS } from "./camera";
import { PDrama, PBroedre, PStum, PLoeve } from "../panels/Hook";
import { PHeart } from "../panels/Heart";
import { PUnge, PInsta, PRamme, PSedler, NaBand } from "../panels/Verse1";
import { PSagt, PGivet, PPlejede, PLigetil, PNi, PFamilie, Rose } from "../panels/Verse2";
import { clamp, easeOut } from "../lib";
import { bounce } from "../fin";

const WX = 1110; // vinduets halve bredde
const WB = 1000; // bund (y)
const WS = -10000; // hvor spidsbuen starter
const APEX = WS - Math.sqrt((2 * WX) ** 2 - WX ** 2);
export const WINDOW_PATH = `M${-WX},${WB} L${-WX},${WS} A${2 * WX},${2 * WX} 0 0 1 0,${APEX} A${2 * WX},${2 * WX} 0 0 1 ${WX},${WS} L${WX},${WB} Z`;

/** felter med position og radius (til culling og fokus-lys) */
type PanelDef = { key: keyof typeof POS; r: number; C: React.FC<{ t: number }> };
const PANELS: PanelDef[] = [
  { key: "drama", r: 470, C: PDrama },
  { key: "broedre", r: 470, C: PBroedre },
  { key: "stum", r: 470, C: PStum },
  { key: "loeve", r: 470, C: PLoeve },
  { key: "heart", r: 780, C: PHeart },
  { key: "unge", r: 470, C: PUnge },
  { key: "insta", r: 500, C: PInsta },
  { key: "ramme", r: 470, C: PRamme },
  { key: "sedler", r: 470, C: PSedler },
  { key: "nana", r: 960, C: NaBand },
  { key: "sagt", r: 470, C: PSagt },
  { key: "givet", r: 470, C: PGivet },
  { key: "plejede", r: 470, C: PPlejede },
  { key: "ligetil", r: 470, C: PLigetil },
  { key: "ni", r: 470, C: PNi },
  { key: "familie", r: 470, C: PFamilie },
];

const BARS = [575, -575, -1746, -3555, -4725, -5806, -6194, -7275, -8425, -9590];
const MULLION: [number, number][] = [
  [575, -1860],
  [-3440, -5840],
  [-6160, -9690],
];

export const WorldDefs: React.FC = () => (
  <defs>
    {/* mosaik-baggrund (blå med røde ruder og perler) */}
    <pattern id="mosaic" width={200} height={200} patternUnits="userSpaceOnUse">
      <rect width={200} height={200} fill="#163a86" />
      <path d="M100,18 L182,100 L100,182 L18,100 Z" fill="#8e1226" stroke={C.LEAD} strokeWidth={8} strokeLinejoin="round" />
      <path d="M100,62 L138,100 L100,138 L62,100 Z" fill="#c9a23a" stroke={C.LEAD} strokeWidth={6} />
      <path d="M0,0 L100,18 M200,0 L100,18 M0,200 L100,182 M200,200 L100,182" stroke={C.LEAD} strokeWidth={6} />
      {[
        [0, 0],
        [200, 0],
        [0, 200],
        [200, 200],
      ].map(([x, y], i) => (
        <circle key={i} cx={x} cy={y} r={20} fill="#e4dcc6" stroke={C.LEAD} strokeWidth={6} />
      ))}
      <rect width={200} height={200} fill="none" stroke={C.LEAD} strokeWidth={4} />
    </pattern>
    {/* slyngplante-bort (junglen) */}
    <pattern id="vine" width={110} height={220} patternUnits="userSpaceOnUse">
      <rect width={110} height={220} fill="#7a0e20" />
      <path d="M55,0 C20,55 90,110 55,165 C35,200 55,220 55,220" fill="none" stroke="#2f7d3a" strokeWidth={16} />
      <path d={leaf(52, 50, -0.4, 52)} fill="#3d9a45" stroke={C.LEAD} strokeWidth={6} />
      <path d={leaf(60, 140, Math.PI + 0.4, 52)} fill="#2e7f3a" stroke={C.LEAD} strokeWidth={6} />
      <circle cx={84} cy={96} r={13} fill="#d9a531" stroke={C.LEAD} strokeWidth={5} />
      <circle cx={24} cy={190} r={13} fill="#d9a531" stroke={C.LEAD} strokeWidth={5} />
      <path d="M55,0 C20,55 90,110 55,165 C35,200 55,220 55,220" fill="none" stroke={C.LEAD} strokeWidth={4} strokeOpacity={0.6} />
    </pattern>
    <pattern id="glasstex" width={1024} height={1024} patternUnits="userSpaceOnUse">
      <image href={staticFile("tex/glass.png")} width={1024} height={1024} />
    </pattern>
    <pattern id="glasstex-fine" width={560} height={560} patternUnits="userSpaceOnUse">
      <image href={staticFile("tex/glass.png")} width={560} height={560} />
    </pattern>
    <pattern id="stone" width={1024} height={1024} patternUnits="userSpaceOnUse">
      <image href={staticFile("tex/stone.jpg")} width={1024} height={1024} />
    </pattern>
    <clipPath id="winclip">
      <path d={WINDOW_PATH} />
    </clipPath>
    <radialGradient id="pool" cx={0.5} cy={0.5} r={0.5}>
      <stop offset="0" stopColor="#fff" stopOpacity={1} />
      <stop offset="1" stopColor="#fff" stopOpacity={0} />
    </radialGradient>
  </defs>
);

export type View = { x0: number; x1: number; y0: number; y1: number; cx: number; cy: number };

export const World: React.FC<{ t: number; view: View; dawn: number; intro: number }> = ({ t, view, dawn, intro }) => {
  const vis = (x: number, y: number, r: number) => x + r > view.x0 && x - r < view.x1 && y + r > view.y0 && y - r < view.y1;
  // fokus: felter tæt på kameraets mål er tændt, resten dæmpet (lyset følger læseren)
  const focusDim = (x: number, y: number) => {
    const d = Math.hypot(x - view.cx, y - view.cy);
    const z = 1080 / (view.x1 - view.x0);
    return clamp((d - 420) / 700) * 0.55 * (1 - dawn) * clamp((z - 0.4) / 0.4);
  };
  const titleK = easeOut((t - 0.9) / 0.8);
  const namesK = easeOut((t - 1.5) / 0.8);
  return (
    <g>
      {/* stenvæg */}
      <rect x={-4000} y={-14500} width={8000} height={18500} fill="url(#stone)" />
      <rect x={-4000} y={-14500} width={8000} height={18500} fill="#000" fillOpacity={0.45 - dawn * 0.1} />
      {/* vinduesnichens skrå lysning */}
      <path d={WINDOW_PATH} fill="none" stroke="#2a2621" strokeWidth={260} />
      <path d={WINDOW_PATH} fill="none" stroke="#000" strokeOpacity={0.5} strokeWidth={90} />
      {/* selve glasset */}
      <g clipPath="url(#winclip)">
        <rect x={-WX} y={APEX} width={WX * 2} height={WB - APEX} fill="url(#mosaic)" />
        {/* bort langs kanten */}
        <rect x={-WX} y={APEX} width={110} height={WB - APEX} fill="url(#vine)" />
        <rect x={WX - 110} y={APEX} width={110} height={WB - APEX} fill="url(#vine)" />
        <path d={WINDOW_PATH} fill="none" stroke="url(#vine)" strokeWidth={220} />
        <rect x={-WX} y={APEX} width={WX * 2} height={WB - APEX} fill="url(#glasstex)" opacity={0.4} style={{ mixBlendMode: "overlay" }} />
        <rect x={-WX} y={APEX} width={WX * 2} height={WB - APEX} fill="#050812" fillOpacity={0.45 * (1 - dawn)} />
        {/* jernstænger */}
        {BARS.map((y) => (
          <rect key={y} x={-WX} y={y - 9} width={WX * 2} height={18} fill="#0b0a09" />
        ))}
        {/* felter */}
        {PANELS.map(({ key, r, C: P }) => {
          const [x, y] = POS[key];
          if (!vis(x, y, r + 60)) return null;
          const dim = focusDim(x, y);
          const near = clamp(1 - (Math.hypot(x - view.cx, y - view.cy) - 300) / 400);
          const bo = bounce(t, 0.02 * near * (1 - dawn));
          return (
            <g key={key} transform={`translate(${x},${y}) scale(${bo.sx},${bo.sy})`}>
              <P t={t} />
              {dim > 0.01 && <circle cx={0} cy={0} r={r} fill="#04050b" fillOpacity={dim} />}
            </g>
          );
        })}
        {vis(POS.rose[0], POS.rose[1], 1000) && (
          <g transform={`translate(${POS.rose[0]},${POS.rose[1]})`}>
            <Rose t={t} dawn={dawn} />
          </g>
        )}
        {/* banderoler i bunden: titel og kunstnere */}
        {vis(0, 780, 900) && (
          <g>
            <Banner x={0} y={700} w={1300} h={150} text="KÆRLIGHED" c={C.GOLD} size={110} curl={34} reveal={Math.max(titleK, dawn)} />
            <Banner x={0} y={880} w={1500} h={104} text="GILLI · ATYPISK · KESI" c={C.CREAM} size={66} curl={24} reveal={Math.max(namesK, dawn)} />
          </g>
        )}
        {/* daggry: lys strømmer igennem */}
        {dawn > 0 && <rect x={-WX} y={APEX} width={WX * 2} height={WB - APEX} fill="#ffd79a" fillOpacity={0.12 * dawn} style={{ mixBlendMode: "screen" }} />}
      </g>
      {/* stenpost i midten */}
      {MULLION.map(([a, b], i) => (
        <g key={i}>
          <rect x={-30} y={b} width={60} height={a - b} fill="url(#stone)" />
          <rect x={-30} y={b} width={60} height={a - b} fill="#1b1814" fillOpacity={0.55} />
          <rect x={-30} y={b} width={10} height={a - b} fill="#6b6050" fillOpacity={0.5} />
        </g>
      ))}
      {/* vindueskarm */}
      <rect x={-WX - 160} y={WB} width={WX * 2 + 320} height={140} fill="url(#stone)" />
      <rect x={-WX - 160} y={WB} width={WX * 2 + 320} height={30} fill="#7a6e5e" fillOpacity={0.5} />
      {/* farvede lys-pøler på gulvet ved daggry */}
      {dawn > 0 &&
        [
          ["#ff5a5a", -700, 2100, 700],
          ["#5a8cff", 0, 2600, 900],
          ["#ffd25a", 700, 2100, 700],
          ["#5aff9a", -300, 3300, 600],
          ["#ff9a3a", 400, 3400, 600],
        ].map(([c, x, y, r], i) => (
          <ellipse key={i} cx={x as number} cy={y as number} rx={r as number} ry={(r as number) * 0.35} fill={c as string} fillOpacity={0.35 * dawn} style={{ mixBlendMode: "screen" }} />
        ))}
      {/* nat-intro: alt er mørkere i starten */}
      {intro > 0 && <rect x={-4000} y={-14500} width={8000} height={18500} fill="#000" fillOpacity={0.12 * intro} />}
    </g>
  );
};
