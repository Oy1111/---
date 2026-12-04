import React from "react";
import { rnd } from "../lib";

/** Huset i snit (dukkehus), x 0..1600. Gulve: tag 1000, loft 2100, stue 3200, køkken 4300, kælder 5400. */
export const ROOF = 1000;
export const F3 = 2100;
export const F2 = 3200;
export const F1 = 4300;
export const FB = 5400;
export const SLAB = 60;
export const XW = 1600;
export const STAIR = 420;

const Slab: React.FC<{ y: number; hole?: boolean; crack?: number }> = ({ y, hole = true, crack = 0 }) => (
  <g>
    <rect x={hole ? STAIR : -200} y={y} width={XW + 400 - (hole ? STAIR + 200 : 0)} height={SLAB} fill="#2a2420" />
    <rect x={hole ? STAIR : -200} y={y} width={XW + 400} height={8} fill="#5a4a3a" />
    <rect x={-200} y={y} width={hole ? 40 + 200 : 0} height={SLAB} fill="#2a2420" />
    {crack > 0 && <path d={`M${900},${y} l-20,${SLAB * 0.4} l30,${SLAB * 0.3} l-14,${SLAB * 0.3}`} stroke="#000" strokeWidth={4 * crack} fill="none" />}
  </g>
);

const Stairs: React.FC<{ floor: number; top: number; light: string }> = ({ floor, top, light }) => {
  const n = 14;
  const steps = Array.from({ length: n }).map((_, i) => {
    const x = 50 + (i / n) * (STAIR - 80);
    const y = floor - ((i + 1) / n) * (floor - top - SLAB * 0.2);
    return <rect key={i} x={x} y={y} width={(STAIR - 80) / n + 2} height={floor - y} fill={i % 2 ? "#3a2e24" : "#43352a"} />;
  });
  return (
    <g>
      {steps}
      <path d={`M60,${floor - 90} L${STAIR - 30},${top + 10}`} stroke={light} strokeWidth={6} opacity={0.7} />
      <path d={`M60,${floor - 90} L60,${floor}`} stroke={light} strokeWidth={6} opacity={0.7} />
    </g>
  );
};

export const Bulb: React.FC<{ x: number; y: number; len: number; t: number; col?: string; on?: number }> = ({ x, y, len, t, col = "#ffd28a", on = 1 }) => {
  const sw = Math.sin(t * 1.7) * 3;
  return (
    <g transform={`rotate(${sw} ${x} ${y})`}>
      <path d={`M${x},${y} L${x},${y + len}`} stroke="#111" strokeWidth={3} />
      <circle cx={x} cy={y + len + 18} r={180} fill="url(#rWarm)" opacity={0.7 * on} />
      <circle cx={x} cy={y + len + 18} r={16} fill={on > 0.3 ? "#fff3d0" : "#5a5040"} />
      <circle cx={x} cy={y + len + 18} r={40} fill={col} opacity={0.35 * on} />
    </g>
  );
};

/** Murstensfacade som ramme omkring snittet */
const Shell: React.FC = () => (
  <g>
    <rect x={-700} y={ROOF - 20} width={700} height={FB - ROOF + 300} fill="url(#pBrickDark)" />
    <rect x={XW} y={ROOF - 20} width={700} height={FB - ROOF + 300} fill="url(#pBrickDark)" />
    <rect x={-700} y={ROOF - 20} width={700} height={FB - ROOF + 300} fill="#05060c" opacity={0.55} />
    <rect x={XW} y={ROOF - 20} width={700} height={FB - ROOF + 300} fill="#05060c" opacity={0.55} />
    {/* jorden ved kælderen */}
    <rect x={-700} y={F1 + SLAB} width={3000} height={FB - F1 + 400} fill="#1a120c" opacity={0} />
  </g>
);

export const Building: React.FC<{ t: number; shake: number; disco: number; roofDoor: number }> = ({ t, shake, disco, roofDoor }) => {
  const jx = Math.sin(t * 61) * shake * 6, jy = Math.cos(t * 47) * shake * 6;
  return (
    <g>
      <Shell />
      {/* ---------- KÆLDER (klub) ---------- */}
      <g>
        <rect x={0} y={F1 + SLAB} width={XW} height={FB - F1 - SLAB} fill="url(#pBrickDark)" />
        <rect x={0} y={F1 + SLAB} width={XW} height={FB - F1 - SLAB} fill="#0a0414" opacity={0.72} />
        <rect x={0} y={FB} width={XW} height={300} fill="#120c14" />
        {/* gulv-refleks */}
        <rect x={0} y={FB} width={XW} height={40} fill="#ff3dc8" opacity={0.12} />
        <Stairs floor={FB} top={F1 + SLAB} light="#ff3dc8" />
      </g>
      {/* ---------- KØKKEN ---------- */}
      <g transform={`translate(${jx * 0.3},${jy * 0.3})`}>
        <rect x={0} y={F2 + SLAB} width={XW} height={F1 - F2 - SLAB} fill="#c9b38a" />
        <rect x={0} y={F2 + SLAB} width={XW} height={F1 - F2 - SLAB} fill="url(#pTiles)" opacity={0.25} />
        <rect x={0} y={F2 + SLAB} width={XW} height={F1 - F2 - SLAB} fill="url(#gShadowDown)" opacity={0.6} />
        <rect x={0} y={F1 - 30} width={XW} height={30} fill="#5a3a22" />
        <Stairs floor={F1} top={F2 + SLAB} light="#c9a26a" />
        {/* vindue med nat */}
        <rect x={980} y={F2 + 220} width={260} height={320} fill="url(#gNightSky)" />
        <rect x={980} y={F2 + 220} width={260} height={320} fill="none" stroke="#efe6d2" strokeWidth={16} />
        <rect x={1102} y={F2 + 220} width={14} height={320} fill="#efe6d2" />
        {/* køkkenskabe */}
        <rect x={520} y={F2 + 200} width={420} height={260} fill="#e8e0cc" />
        {[0, 1, 2].map((i) => <rect key={i} x={530 + i * 138} y={F2 + 210} width={128} height={240} fill="#f2ecdc" stroke="#b8a88a" strokeWidth={3} />)}
        {/* bordplade + underskabe */}
        <rect x={500} y={F1 - 380} width={760} height={30} fill="#3a2a20" />
        <rect x={510} y={F1 - 350} width={740} height={320} fill="#d8ceb6" />
        {[0, 1, 2, 3].map((i) => <rect key={i} x={520 + i * 184} y={F1 - 340} width={172} height={300} fill="#e8e0cc" stroke="#b8a88a" strokeWidth={3} />)}
        {/* køleskab */}
        <rect x={1320} y={F1 - 720} width={240} height={690} rx={18} fill="#e8ecf2" />
        <rect x={1320} y={F1 - 720} width={240} height={690} rx={18} fill="url(#gShadeR)" opacity={0.4} />
        <path d={`M1320,${F1 - 480} L1560,${F1 - 480}`} stroke="#a8b0c0" strokeWidth={4} />
        <rect x={1340} y={F1 - 640} width={10} height={100} rx={5} fill="#8a92a2" />
        <circle cx={1180} cy={F2 + 150} r={240} fill="url(#rWarm)" opacity={0.5} />
      </g>
      {/* ---------- STUE ---------- */}
      <g transform={`translate(${jx * 0.15},${jy * 0.15})`}>
        <rect x={0} y={F3 + SLAB} width={XW} height={F2 - F3 - SLAB} fill="url(#pWall)" />
        <rect x={0} y={F3 + SLAB} width={XW} height={F2 - F3 - SLAB} fill="#140a20" opacity={0.45} />
        <rect x={0} y={F2 - 30} width={XW} height={30} fill="url(#pWood)" />
        <Stairs floor={F2} top={F3 + SLAB} light="#b8a0ff" />
        {/* stort vindue */}
        <rect x={560} y={F3 + 200} width={460} height={480} fill="url(#gNightSky)" />
        {Array.from({ length: 12 }).map((_, i) => (
          <rect key={i} x={560 + i * 40} y={F3 + 520 - rnd("bw" + i) * 160} width={34} height={300} fill="#0a0f24" />
        ))}
        <rect x={560} y={F3 + 200} width={460} height={480} fill="none" stroke="#d8cfe8" strokeWidth={16} />
        <rect x={783} y={F3 + 200} width={14} height={480} fill="#d8cfe8" />
        {/* sofa */}
        <g>
          <rect x={950} y={F2 - 330} width={600} height={180} rx={40} fill="#3a2a6a" />
          <rect x={920} y={F2 - 220} width={660} height={150} rx={40} fill="#4a3a80" />
          <rect x={900} y={F2 - 280} width={90} height={250} rx={40} fill="#3a2a6a" />
          <rect x={1510} y={F2 - 280} width={90} height={250} rx={40} fill="#3a2a6a" />
          <rect x={940} y={F2 - 80} width={20} height={50} fill="#1a1020" />
          <rect x={1540} y={F2 - 80} width={20} height={50} fill="#1a1020" />
        </g>
        {/* diskokugle */}
        <g transform={`translate(1000,${F3 + 180})`}>
          <path d={`M0,${-120} L0,-60`} stroke="#999" strokeWidth={3} />
          <circle r={60} fill="#b8bccc" />
          {Array.from({ length: 30 }).map((_, i) => {
            const a = (i / 30) * Math.PI * 2 + t * 1.2;
            const rr = 20 + (i % 3) * 14;
            const v = (Math.sin(a * 3 + t * 4) + 1) / 2;
            return <rect key={i} x={Math.cos(a) * rr - 6} y={Math.sin(a * 2) * rr * 0.8 - 6} width={12} height={12} fill={v > 0.7 ? "#fff" : "#6a6e86"} />;
          })}
          {disco > 0 && Array.from({ length: 10 }).map((_, i) => {
            const a = (i / 10) * Math.PI * 2 + t * 0.9;
            return <path key={i} d={`M0,0 L${Math.cos(a) * 900},${Math.sin(a) * 600 + 500}`} stroke={i % 2 ? "#ff8ad8" : "#8ad8ff"} strokeWidth={6} opacity={0.25 * disco} />;
          })}
        </g>
      </g>
      {/* ---------- LOFTSGANG ---------- */}
      <g>
        <rect x={0} y={ROOF + SLAB} width={XW} height={F3 - ROOF - SLAB} fill="#2a2430" />
        <rect x={0} y={ROOF + SLAB} width={XW} height={F3 - ROOF - SLAB} fill="url(#pStucco)" opacity={0.25} />
        <rect x={0} y={F3 - 30} width={XW} height={30} fill="url(#pWood)" />
        <Stairs floor={F3} top={ROOF + SLAB} light="#c9a26a" />
        {/* tagdør */}
        <g>
          <rect x={STAIR + 40} y={ROOF + SLAB} width={260} height={120} fill="#1a1410" />
          <rect x={STAIR + 40} y={ROOF + SLAB} width={260 * (1 - roofDoor)} height={120} fill="#5a3a22" />
          {roofDoor > 0 && <rect x={STAIR + 40 + 260 * (1 - roofDoor)} y={ROOF + SLAB} width={260 * roofDoor} height={1000} fill="url(#gSunBeam)" opacity={roofDoor} />}
        </g>
        {/* skrå loft-bjælker */}
        {[0, 1, 2, 3].map((i) => <rect key={i} x={500 + i * 300} y={ROOF + SLAB} width={30} height={F3 - ROOF - SLAB} fill="#1a1410" opacity={0.5} />)}
        {/* plakat */}
        <rect x={1100} y={ROOF + 360} width={300} height={420} fill="#ff3d8b" />
        <text x={1250} y={ROOF + 520} textAnchor="middle" fontFamily="Anton" fontSize={70} fill="#fff">UDE AF</text>
        <text x={1250} y={ROOF + 610} textAnchor="middle" fontFamily="Anton" fontSize={70} fill="#111">KONTROL</text>
        <text x={1250} y={ROOF + 690} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={40} fill="#fff">live i kælderen</text>
      </g>
      {/* gulvplader mellem etager (over rummene) */}
      <Slab y={ROOF} hole={false} />
      <Slab y={F3} />
      <Slab y={F2} />
      <Slab y={F1} crack={shake} />
    </g>
  );
};
