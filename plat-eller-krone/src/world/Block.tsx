import React from "react";
import { random } from "remotion";

/** Verden: én lang betonblok om natten, gården foran og et tværsnit ned i kælderen. */
export const GROUND = 1900; // facadens fod
export const FRONT = 2300; // asfaltens forkant (tværsnit herunder)
export const FH = 170;
export const FLOORS = 6;
export const TOP = GROUND - FLOORS * FH;
export const X0 = -1400, X1 = 10200;
export const COLW = 160;
export const COL0 = -1360;
export const NCOL = Math.floor((X1 - COL0) / COLW);

/** Ciffer "9" i 3x5 vinduer (række 0 = øverst etage) */
const NINE = ["###", "#.#", "###", "..#", "###"];
export const NINE_C0 = 21; // første kolonne
export const winX = (c: number) => COL0 + c * COLW + 30;
export const winY = (f: number) => GROUND - (f + 1) * FH + 34;
const isNine = (c: number, f: number) => {
  const cc = c - NINE_C0, rr = FLOORS - 1 - f;
  return cc >= 0 && cc < 3 && rr >= 0 && rr < 5 && NINE[rr][cc] === "#";
};
const balcony = (c: number, f: number) => f > 0 && (c % 4 === 1 || c % 4 === 2);

const FacadeStatic: React.FC = React.memo(() => (
  <g>
    {/* beton */}
    <rect x={X0} y={TOP} width={X1 - X0} height={GROUND - TOP} fill="#3b3f4a" />
    <rect x={X0} y={TOP} width={X1 - X0} height={GROUND - TOP} fill="url(#pStucco)" opacity={0.35} style={{ mixBlendMode: "multiply" }} />
    {/* elementfuger */}
    {Array.from({ length: FLOORS + 1 }).map((_, f) => (
      <g key={`h${f}`}>
        <rect x={X0} y={GROUND - f * FH - 6} width={X1 - X0} height={6} fill="#22252e" opacity={0.8} />
        <rect x={X0} y={GROUND - f * FH} width={X1 - X0} height={3} fill="#5a5f6e" opacity={0.5} />
      </g>
    ))}
    {Array.from({ length: Math.ceil(NCOL / 2) + 1 }).map((_, i) => (
      <rect key={`v${i}`} x={COL0 + i * COLW * 2 - 2} y={TOP} width={3} height={GROUND - TOP} fill="#22252e" opacity={0.55} />
    ))}
    {/* rust/vandstriber */}
    {Array.from({ length: 70 }).map((_, i) => {
      const x = X0 + random(`st${i}`) * (X1 - X0);
      const y = TOP + random(`sy${i}`) * (GROUND - TOP - 200);
      return <rect key={`s${i}`} x={x} y={y} width={4 + random(`sw${i}`) * 10} height={80 + random(`sh${i}`) * 260} fill="#14161c" opacity={0.18} />;
    })}
    {/* tagkant */}
    <rect x={X0} y={TOP - 34} width={X1 - X0} height={40} fill="#262a34" />
    <rect x={X0} y={TOP - 34} width={X1 - X0} height={5} fill="#7a8296" opacity={0.6} />
    {[200, 1700, 3100, 4600, 6100, 7400].map((x, i) => (
      <g key={`ant${i}`} stroke="#14161c" strokeWidth={5}>
        <line x1={x} y1={TOP - 34} x2={x} y2={TOP - 190} />
        <line x1={x - 50} y1={TOP - 150} x2={x + 50} y2={TOP - 150} />
        <line x1={x - 34} y1={TOP - 120} x2={x + 34} y2={TOP - 120} />
      </g>
    ))}
    {/* opgange i stueetagen */}
    {[2, 13, 30, 41, 52, 63, 70].map((c) => (
      <g key={`door${c}`}>
        <rect x={winX(c) - 10} y={GROUND - 150} width={120} height={150} fill="#0c0e14" />
        <rect x={winX(c) - 4} y={GROUND - 144} width={108} height={144} fill="url(#gWinLitCool)" opacity={0.25} />
        <rect x={winX(c) + 48} y={GROUND - 144} width={4} height={144} fill="#0c0e14" />
        <rect x={winX(c) - 24} y={GROUND - 170} width={148} height={16} fill="#1c1f28" />
        <circle cx={winX(c) + 50} cy={GROUND - 186} r={10} fill="#dfe8ff" />
        <circle cx={winX(c) + 50} cy={GROUND - 186} r={120} fill="url(#rBlue)" opacity={0.35} />
        <text x={winX(c) + 50} y={GROUND - 200} textAnchor="middle" fontFamily="Anton" fontSize={26} fill="#c8ccd8" opacity={0.7}>{`${(c % 9) + 11}`}</text>
      </g>
    ))}
  </g>
));

type WinCtl = { nine: number; dark: number; darkX: number; t: number; police: number };
const Windows: React.FC<WinCtl> = ({ nine, dark, darkX, t, police }) => {
  const out: React.ReactNode[] = [];
  for (let c = 0; c < NCOL; c++) {
    const x = winX(c);
    for (let f = 1; f < FLOORS; f++) {
      const y = winY(f);
      const r = random(`w${c}-${f}`);
      const baseLit = r < 0.3 ? 1 : r < 0.42 ? 0.6 : 0;
      const cool = random(`wc${c}-${f}`) < 0.3;
      const n9 = isNine(c, f);
      // "stoler ikk' på nogen": vinduerne slukker i en bølge ud fra darkX
      const dist = Math.abs(x - darkX) / 1400;
      const off = dark > 0 ? Math.min(1, Math.max(0, dark * 1.6 - dist)) : 0;
      let lit = baseLit * (1 - off);
      if (nine > 0) lit = n9 ? Math.max(lit * (1 - nine), nine) : lit * (1 - nine * 0.85);
      const tv = cool && lit > 0 ? 0.85 + Math.sin(t * 9 + c * 3 + f) * 0.15 : 1;
      const curtain = off; // gardinet trækkes for
      out.push(
        <g key={`${c}-${f}`}>
          <rect x={x - 6} y={y - 6} width={112} height={116} fill="#1a1c24" />
          <rect x={x} y={y} width={100} height={104} fill="url(#gWinDark)" />
          {lit > 0 && <rect x={x} y={y} width={100} height={104} fill={n9 && nine > 0 ? "url(#gWinNine)" : cool ? "url(#gWinLitCool)" : "url(#gWinLit)"} opacity={lit * tv} />}
          {lit > 0.05 && n9 && nine > 0 && <circle cx={x + 50} cy={y + 52} r={150} fill="url(#rWarm)" opacity={nine * 0.5} />}
          {/* gardin */}
          {curtain > 0 && (
            <g>
              <rect x={x} y={y} width={50 * curtain} height={104} fill="#3a1e18" opacity={0.95} />
              <rect x={x + 100 - 50 * curtain} y={y} width={50 * curtain} height={104} fill="#3a1e18" opacity={0.95} />
            </g>
          )}
          {/* sprosse + karm */}
          <rect x={x + 48} y={y} width={4} height={104} fill="#1a1c24" />
          <rect x={x} y={y + 98} width={100} height={8} fill="#5a6070" opacity={0.6} />
          {police > 0 && <rect x={x} y={y} width={100} height={104} fill={Math.sin(t * 14 + c * 0.4) > 0 ? "#3a6cff" : "#ff2a3c"} opacity={police * 0.18 * Math.max(0, Math.sin(t * 7 + c * 0.25))} />}
          {balcony(c, f) && (
            <g>
              <rect x={x - 32} y={y + 58} width={164} height={58} fill="url(#gRail)" />
              <rect x={x - 32} y={y + 58} width={164} height={4} fill="#9aa2b6" opacity={0.6} />
              <rect x={x - 36} y={y + 112} width={172} height={10} fill="#2a2d36" />
              {lit > 0 && <rect x={x - 32} y={y + 58} width={164} height={20} fill="#ffcf8a" opacity={0.12 * lit} />}
            </g>
          )}
        </g>,
      );
    }
  }
  return <g>{out}</g>;
};

export const Facade: React.FC<WinCtl> = (p) => (
  <g>
    <FacadeStatic />
    <Windows {...p} />
    {/* natte-gradient: mørkere opad */}
    <rect x={X0} y={TOP - 40} width={X1 - X0} height={GROUND - TOP + 40} fill="url(#gFacadeNight)" />
  </g>
);

/** Asfalt-gården foran blokken + fortov + tværsnit under (kælder). */
export const Ground: React.FC = React.memo(() => (
  <g>
    {/* fortov langs blokken */}
    <rect x={X0} y={GROUND} width={X1 - X0} height={50} fill="url(#pSlab)" />
    <rect x={X0} y={GROUND} width={X1 - X0} height={50} fill="#000" opacity={0.35} />
    {/* asfalt */}
    <rect x={X0} y={GROUND + 50} width={X1 - X0} height={FRONT - GROUND - 50} fill="#24262c" />
    <rect x={X0} y={GROUND + 50} width={X1 - X0} height={FRONT - GROUND - 50} fill="url(#pAsphalt)" opacity={0.7} />
    <rect x={X0} y={GROUND + 50} width={X1 - X0} height={FRONT - GROUND - 50} fill="url(#gAsphaltShade)" />
    {/* tværsnit: jord/beton under gården */}
    <rect x={X0} y={FRONT} width={X1 - X0} height={900} fill="#0c0b0e" />
    <rect x={X0} y={FRONT} width={X1 - X0} height={26} fill="#3a3c44" />
    <rect x={X0} y={FRONT + 26} width={X1 - X0} height={60} fill="#1c1a1e" />
  </g>
));

/** Malet cirkel på asfalten = "min zone" */
export const ZONE = { x: 900, y: 2110, rx: 400, ry: 92 };
export const Zone: React.FC<{ glow: number; t: number }> = ({ glow, t }) => (
  <g>
    <ellipse cx={ZONE.x} cy={ZONE.y} rx={ZONE.rx} ry={ZONE.ry} fill="none" stroke="#e8e4da" strokeWidth={9} opacity={0.45} strokeDasharray="60 8 120 14" />
    <line x1={ZONE.x - ZONE.rx - 300} y1={ZONE.y} x2={ZONE.x + ZONE.rx + 300} y2={ZONE.y} stroke="#e8e4da" strokeWidth={7} opacity={0.3} />
    {glow > 0 && (
      <g style={{ mixBlendMode: "screen" }}>
        <ellipse cx={ZONE.x} cy={ZONE.y} rx={ZONE.rx} ry={ZONE.ry} fill="none" stroke="#bfe0ff" strokeWidth={14} opacity={glow * (0.7 + Math.sin(t * 20) * 0.15)} filter="url(#fNeon)" />
        <ellipse cx={ZONE.x} cy={ZONE.y} rx={ZONE.rx} ry={ZONE.ry} fill="url(#rBlue)" opacity={glow * 0.35} />
      </g>
    )}
  </g>
);

/** Projektørmast (koldt lys) */
export const Flood: React.FC<{ x: number; on?: number }> = ({ x, on = 1 }) => {
  const y = FRONT - 120, h = 1250, hy = y - h;
  return (
    <g>
      <polygon points={`${x - 20},${hy + 30} ${x + 40},${hy + 30} ${x + 820},${y + 40} ${x - 380},${y + 40}`} fill="url(#gFloodCone)" opacity={0.5 * on} style={{ mixBlendMode: "screen" }} />
      <ellipse cx={x + 250} cy={ZONE.y} rx={620} ry={130} fill="url(#rCold)" opacity={0.7 * on} />
      <rect x={x - 9} y={hy} width={18} height={h} fill="#14161e" />
      <rect x={x - 3} y={hy} width={4} height={h} fill="#6a7288" opacity={0.4} />
      <rect x={x - 50} y={hy - 30} width={100} height={46} rx={6} fill="#14161e" />
      <rect x={x - 44} y={hy + 6} width={88} height={12} rx={4} fill="#f4f8ff" opacity={on} />
      <circle cx={x} cy={hy + 12} r={200} fill="url(#rCold)" opacity={0.8 * on} />
      <ellipse cx={x} cy={hy + 12} rx={300} ry={20} fill="#e8f2ff" opacity={0.25 * on} />
    </g>
  );
};

/** Gadelygte (varm natrium) */
export const StreetLamp: React.FC<{ x: number; y?: number; h?: number; on?: number; swing?: number }> = ({ x, y = GROUND + 40, h = 760, on = 1 }) => {
  const hy = y - h;
  return (
    <g>
      <polygon points={`${x + 110},${hy + 30} ${x + 170},${hy + 30} ${x + 520},${FRONT} ${x - 220},${FRONT}`} fill="url(#gLampCone)" opacity={0.5 * on} style={{ mixBlendMode: "screen" }} />
      <ellipse cx={x + 140} cy={GROUND + 180} rx={420} ry={110} fill="url(#rWarm)" opacity={0.8 * on} />
      <rect x={x - 10} y={hy} width={20} height={h} fill="#12141c" />
      <path d={`M${x},${hy + 6} Q${x + 20},${hy - 40} ${x + 140},${hy - 10}`} stroke="#12141c" strokeWidth={14} fill="none" />
      <path d={`M${x + 100},${hy - 10} L${x + 180},${hy - 10} L${x + 168},${hy + 26} L${x + 112},${hy + 26}Z`} fill="#12141c" />
      <rect x={x + 112} y={hy + 22} width={56} height={8} rx={3} fill="#ffe2a8" opacity={on} />
      <circle cx={x + 140} cy={hy + 30} r={230} fill="url(#rWarm)" opacity={0.75 * on} />
      <circle cx={x + 140} cy={hy + 30} r={60} fill="url(#rHot)" opacity={0.9 * on} />
    </g>
  );
};
