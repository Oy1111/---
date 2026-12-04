import React from "react";
import { rnd } from "../lib";
import { WindowView, ViewMode } from "./View";

/** Hotelsuiten set forfra (dukkehus-snit). Gulv y=1800, loft y=300. */
export const FLOOR = 1800;
export const DOOR = { x0: 250, x1: 750, y0: 600 };
export const BED = { x0: 1180, x1: 2330, top: 1440 };
export const STAND = { x0: 2380, x1: 2620, top: 1500 };
export const WIN = { x0: 2760, x1: 3960, y0: 470, y1: 1540 };
export const TABLE = { x0: 2930, x1: 3760, top: 1500 };
export const SEAM = 2250;

const Molding: React.FC<{ y: number; x0: number; x1: number; h?: number }> = ({ y, x0, x1, h = 26 }) => (
  <g>
    <rect x={x0} y={y} width={x1 - x0} height={h} fill="#c9b48a" />
    <rect x={x0} y={y} width={x1 - x0} height={h} fill="url(#gCornice)" />
    <rect x={x0} y={y + h} width={x1 - x0} height={10} fill="#000" opacity={0.35} />
  </g>
);

const Sconce: React.FC<{ x: number; y: number; on: number }> = ({ x, y, on }) => (
  <g>
    <circle cx={x} cy={y - 20} r={260} fill="url(#rWarm)" opacity={0.6 * on} />
    <rect x={x - 6} y={y} width={12} height={60} fill="url(#gGold)" />
    <path d={`M${x - 40},${y - 70} L${x + 40},${y - 70} L${x + 28},${y} L${x - 28},${y}Z`} fill={on > 0.3 ? "#ffe4b0" : "#8a7a60"} />
    <path d={`M${x - 40},${y - 70} L${x + 40},${y - 70} L${x + 28},${y} L${x - 28},${y}Z`} fill="url(#gShadeR)" opacity={0.5} />
  </g>
);

export const Chandelier: React.FC<{ x: number; t: number; glow: number }> = ({ x, t, glow }) => (
  <g>
    <circle cx={x} cy={470} r={420} fill="url(#rWarm)" opacity={0.45 * glow} />
    <rect x={x - 3} y={300} width={6} height={110} fill="url(#gGold)" />
    <path d={`M${x - 190},440 Q${x},540 ${x + 190},440`} stroke="url(#gGold)" strokeWidth={10} fill="none" />
    <path d={`M${x - 120},420 Q${x},490 ${x + 120},420`} stroke="url(#gGold)" strokeWidth={8} fill="none" />
    {Array.from({ length: 9 }).map((_, i) => {
      const k = i / 8;
      const px = x - 190 + k * 380;
      const py = 440 + Math.sin(k * Math.PI) * 50;
      return (
        <g key={i}>
          <path d={`M${px},${py} l0,${50 + (i % 2) * 30}`} stroke="#fff" strokeWidth={2} opacity={0.5} />
          <path d={`M${px},${py + 50 + (i % 2) * 30} l-9,16 l9,22 l9,-22Z`} fill="#eaf2ff" opacity={0.85} />
          <circle cx={px} cy={py + 66 + (i % 2) * 30} r={3 + 3 * Math.max(0, Math.sin(t * 5 + i * 1.7))} fill="#fff" />
          <path d={`M${px - 7},${py - 26} L${px + 7},${py - 26} L${px + 5},${py} L${px - 5},${py}Z`} fill="#fff7e0" />
          <circle cx={px} cy={py - 34} r={9} fill="#ffe7a0" />
          <circle cx={px} cy={py - 34} r={40} fill="url(#rHot)" opacity={0.5 * glow} />
        </g>
      );
    })}
  </g>
);

export const Room: React.FC<{
  t: number;
  doorOpen: number;
  view: ViewMode;
  morning: number;
  lamp: number;
}> = ({ t, doorOpen, view, morning, lamp }) => {
  const W0 = -600, W1 = 4900;
  const leafW = (DOOR.x1 - DOOR.x0) * (1 - doorOpen * 0.82);
  return (
    <g>
      {/* loft */}
      <rect x={W0} y={-400} width={W1 - W0} height={700} fill="#0d0c14" />
      {/* væg (damask) */}
      <rect x={W0} y={300} width={W1 - W0} height={FLOOR - 300} fill="url(#pWall)" />
      <rect x={W0} y={300} width={W1 - W0} height={FLOOR - 300} fill="url(#gShadowDown)" opacity={0.6} />
      <Molding y={300} x0={W0} x1={W1} h={34} />
      {/* panel nederst */}
      <rect x={W0} y={1420} width={W1 - W0} height={FLOOR - 1420} fill="#2a1a14" />
      {Array.from({ length: 22 }).map((_, i) => (
        <g key={i}>
          <rect x={W0 + 40 + i * 250} y={1460} width={210} height={290} fill="none" stroke="#5a3a26" strokeWidth={6} />
          <rect x={W0 + 46 + i * 250} y={1466} width={198} height={8} fill="#7a5a3a" opacity={0.6} />
        </g>
      ))}
      <Molding y={1404} x0={W0} x1={W1} h={18} />
      <rect x={W0} y={FLOOR - 40} width={W1 - W0} height={40} fill="#1a100a" />

      {/* gulv */}
      <rect x={W0} y={FLOOR} width={W1 - W0} height={900} fill="url(#pWood)" />
      <rect x={W0} y={FLOOR} width={W1 - W0} height={900} fill="url(#gFloorFade)" />
      {/* tæppe under sengen */}
      <path d={`M${BED.x0 - 140},${FLOOR + 40} L${BED.x1 + 140},${FLOOR + 40} L${BED.x1 + 260},${FLOOR + 330} L${BED.x0 - 260},${FLOOR + 330}Z`} fill="url(#pRug)" opacity={0.9} />
      <path d={`M${BED.x0 - 140},${FLOOR + 40} L${BED.x1 + 140},${FLOOR + 40} L${BED.x1 + 260},${FLOOR + 330} L${BED.x0 - 260},${FLOOR + 330}Z`} fill="#000" opacity={0.35} />

      {/* ---------- DØR ---------- */}
      <g>
        {/* korridor bag døren */}
        <rect x={DOOR.x0} y={DOOR.y0} width={DOOR.x1 - DOOR.x0} height={FLOOR - DOOR.y0} fill="url(#gCorridor)" />
        <path d={`M${DOOR.x0},${DOOR.y0} L${DOOR.x0 + 170},${DOOR.y0 + 260} L${DOOR.x1 - 170},${DOOR.y0 + 260} L${DOOR.x1},${DOOR.y0}Z`} fill="#2a1608" opacity={0.6} />
        <path d={`M${DOOR.x0},${FLOOR} L${DOOR.x0 + 170},${FLOOR - 340} L${DOOR.x1 - 170},${FLOOR - 340} L${DOOR.x1},${FLOOR}Z`} fill="#5a1a1a" />
        <rect x={DOOR.x0 + 170} y={DOOR.y0 + 260} width={DOOR.x1 - DOOR.x0 - 340} height={FLOOR - DOOR.y0 - 600} fill="#ffcf8a" opacity={0.7} />
        {[0, 1, 2].map((i) => (
          <circle key={i} cx={(DOOR.x0 + DOOR.x1) / 2} cy={DOOR.y0 + 60 + i * 90} r={30 - i * 8} fill="url(#rHot)" />
        ))}
        {/* dørblad (åbner indad mod venstre) */}
        <rect x={DOOR.x0} y={DOOR.y0} width={leafW} height={FLOOR - DOOR.y0} fill="#3a2216" />
        <rect x={DOOR.x0 + leafW * 0.1} y={DOOR.y0 + 60} width={leafW * 0.8} height={420} fill="none" stroke="#5a3a26" strokeWidth={8} />
        <rect x={DOOR.x0 + leafW * 0.1} y={DOOR.y0 + 560} width={leafW * 0.8} height={520} fill="none" stroke="#5a3a26" strokeWidth={8} />
        <rect x={DOOR.x0} y={DOOR.y0} width={leafW} height={FLOOR - DOOR.y0} fill="url(#gShadeL)" opacity={0.5} />
        {/* håndtag */}
        <rect x={DOOR.x0 + leafW - 60} y={1180} width={44} height={12} rx={6} fill="url(#gGold)" />
        {/* karm */}
        <rect x={DOOR.x0 - 40} y={DOOR.y0 - 40} width={DOOR.x1 - DOOR.x0 + 80} height={40} fill="#c9b48a" />
        <rect x={DOOR.x0 - 40} y={DOOR.y0} width={40} height={FLOOR - DOOR.y0} fill="#b8a27a" />
        <rect x={DOOR.x1} y={DOOR.y0} width={40} height={FLOOR - DOOR.y0} fill="#8a7656" />
        <text x={(DOOR.x0 + DOOR.x1) / 2} y={DOOR.y0 - 70} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={54} fill="#e8cf8a">Suite 1</text>
      </g>

      <Sconce x={980} y={900} on={lamp} />
      <Sconce x={2520} y={860} on={lamp} />
      <Sconce x={4250} y={900} on={lamp} />

      {/* ---------- SENG ---------- */}
      <g>
        {/* sengegavl i polstret creme med knapper */}
        <path d={`M${BED.x0},1520 L${BED.x0},1080 Q${(BED.x0 + BED.x1) / 2},960 ${BED.x1},1080 L${BED.x1},1520Z`} fill="url(#gHeadboard)" />
        {Array.from({ length: 5 }).map((_, r) =>
          Array.from({ length: 9 }).map((_, c) => (
            <g key={`${r}_${c}`}>
              <circle cx={BED.x0 + 80 + c * 124 + (r % 2) * 62} cy={1110 + r * 70} r={6} fill="#8a7450" />
              <circle cx={BED.x0 + 80 + c * 124 + (r % 2) * 62} cy={1110 + r * 70} r={40} fill="#fff" opacity={0.06} />
            </g>
          )),
        )}
        <path d={`M${BED.x0},1080 Q${(BED.x0 + BED.x1) / 2},960 ${BED.x1},1080`} stroke="#fff7e0" strokeWidth={6} fill="none" opacity={0.5} />
        <path d={`M${BED.x0},1520 L${BED.x0},1080 Q${(BED.x0 + BED.x1) / 2},960 ${BED.x1},1080 L${BED.x1},1520Z`} fill="none" stroke="url(#gGold)" strokeWidth={14} />
        {/* puder */}
        {[0, 1, 2, 3].map((i) => (
          <g key={i}>
            <ellipse cx={BED.x0 + 200 + i * 250} cy={1395} rx={140} ry={70} fill="url(#gSheet)" />
            <ellipse cx={BED.x0 + 170 + i * 250} cy={1370} rx={70} ry={22} fill="#fff" opacity={0.6} />
          </g>
        ))}
        <ellipse cx={BED.x0 + 575} cy={1420} rx={100} ry={50} fill="url(#gVelvet)" />
        {/* madras + dyne */}
        <rect x={BED.x0 - 30} y={BED.top} width={BED.x1 - BED.x0 + 60} height={190} rx={30} fill="url(#gSheet)" />
        <path d={`M${BED.x0 - 30},${BED.top + 60} Q${(BED.x0 + BED.x1) / 2},${BED.top + 30} ${BED.x1 + 30},${BED.top + 60} L${BED.x1 + 30},${BED.top + 190} L${BED.x0 - 30},${BED.top + 190}Z`} fill="#f4f2fa" />
        <path d={`M${BED.x0 - 30},${BED.top + 120} L${BED.x1 + 30},${BED.top + 120}`} stroke="url(#gVelvet)" strokeWidth={70} />
        <path d={`M${BED.x0 - 30},${BED.top + 100} L${BED.x1 + 30},${BED.top + 100}`} stroke="#ffcf8a" strokeWidth={4} opacity={0.6} />
        {/* ramme + ben */}
        <rect x={BED.x0 - 50} y={BED.top + 180} width={BED.x1 - BED.x0 + 100} height={90} fill="#2a1a12" />
        <rect x={BED.x0 - 50} y={BED.top + 180} width={BED.x1 - BED.x0 + 100} height={14} fill="url(#gGold)" opacity={0.7} />
        <rect x={BED.x0 - 30} y={BED.top + 270} width={40} height={FLOOR - BED.top - 270} fill="url(#gGold)" />
        <rect x={BED.x1 - 10} y={BED.top + 270} width={40} height={FLOOR - BED.top - 270} fill="url(#gGold)" />
        <rect x={BED.x0 - 80} y={FLOOR - 20} width={BED.x1 - BED.x0 + 160} height={30} fill="url(#rShadow)" opacity={0.8} />
      </g>

      {/* ---------- NATBORD + LAMPE ---------- */}
      <g>
        <rect x={STAND.x0} y={STAND.top} width={STAND.x1 - STAND.x0} height={FLOOR - STAND.top} fill="#3a2418" />
        <rect x={STAND.x0} y={STAND.top} width={STAND.x1 - STAND.x0} height={16} fill="#6a4a30" />
        <rect x={STAND.x0 + 20} y={STAND.top + 50} width={STAND.x1 - STAND.x0 - 40} height={100} fill="none" stroke="#5a3a26" strokeWidth={5} />
        <circle cx={(STAND.x0 + STAND.x1) / 2} cy={STAND.top + 100} r={7} fill="url(#gGold)" />
        {/* lampe */}
        <circle cx={2500} cy={1300} r={300} fill="url(#rWarm)" opacity={0.7 * lamp} />
        <path d="M2470,1500 L2530,1500 L2515,1420 L2485,1420Z" fill="url(#gGold)" />
        <rect x={2494} y={1340} width={12} height={90} fill="url(#gGold)" />
        <path d="M2420,1350 L2580,1350 L2550,1230 L2450,1230Z" fill={lamp > 0.3 ? "#ffe7b8" : "#7a6a50"} />
        <path d="M2420,1350 L2580,1350 L2550,1230 L2450,1230Z" fill="url(#gShadeR)" opacity={0.4} />
      </g>

      {/* ---------- VINDUE ---------- */}
      <g>
        <defs>
          <clipPath id="winClip"><rect x={WIN.x0} y={WIN.y0} width={WIN.x1 - WIN.x0} height={WIN.y1 - WIN.y0} /></clipPath>
        </defs>
        <g clipPath="url(#winClip)">
          <g transform={`translate(${WIN.x0},${WIN.y0})`}>
            <WindowView w={WIN.x1 - WIN.x0} h={WIN.y1 - WIN.y0} mode={view} t={t} />
          </g>
          <rect x={WIN.x0} y={WIN.y0} width={WIN.x1 - WIN.x0} height={WIN.y1 - WIN.y0} fill="url(#gGlass)" opacity={0.35} />
          {/* refleks af lysekronen i glasset */}
          <circle cx={WIN.x0 + 300} cy={WIN.y0 + 260} r={60} fill="#ffe7b0" opacity={0.12} />
        </g>
        {/* sprosser og karm */}
        {[1, 2].map((i) => (
          <rect key={i} x={WIN.x0 + ((WIN.x1 - WIN.x0) * i) / 3 - 10} y={WIN.y0} width={20} height={WIN.y1 - WIN.y0} fill="#e8dcc0" />
        ))}
        <rect x={WIN.x0} y={WIN.y0 + 300} width={WIN.x1 - WIN.x0} height={14} fill="#e8dcc0" />
        <rect x={WIN.x0 - 30} y={WIN.y0 - 30} width={WIN.x1 - WIN.x0 + 60} height={30} fill="#d8c8a8" />
        <rect x={WIN.x0 - 30} y={WIN.y1} width={WIN.x1 - WIN.x0 + 60} height={36} fill="#d8c8a8" />
        <rect x={WIN.x0 - 30} y={WIN.y0} width={30} height={WIN.y1 - WIN.y0} fill="#c8b898" />
        <rect x={WIN.x1} y={WIN.y0} width={30} height={WIN.y1 - WIN.y0} fill="#a89878" />
        {/* gardiner i fløjl */}
        {[WIN.x0 - 150, WIN.x1 + 10].map((cx, i) => (
          <g key={i}>
            <path d={`M${cx},${WIN.y0 - 80} L${cx + 160},${WIN.y0 - 80} C${cx + 150 + Math.sin(t * 0.8 + i) * 8},1000 ${cx + 180 - i * 60},1300 ${cx + 150 - i * 20},${FLOOR} L${cx - 10 + i * 20},${FLOOR} C${cx - 20},1300 ${cx + 20},1000 ${cx},${WIN.y0 - 80}Z`} fill="url(#gVelvet)" />
            <rect x={cx + 20} y={1180} width={120} height={20} rx={10} fill="url(#gGold)" />
          </g>
        ))}
        <rect x={WIN.x0 - 200} y={WIN.y0 - 100} width={WIN.x1 - WIN.x0 + 400} height={30} rx={15} fill="url(#gGold)" />
      </g>

      {/* morgensol: lysstriber ind over gulvet */}
      {morning > 0.01 && (
        <g opacity={morning} style={{ mixBlendMode: "screen" }}>
          {[0, 1, 2].map((i) => (
            <path key={i} d={`M${WIN.x0 + i * 400},${WIN.y0 + 200} L${WIN.x0 + i * 400 + 380},${WIN.y0 + 200} L${WIN.x0 + i * 400 - 600},${FLOOR + 300} L${WIN.x0 + i * 400 - 1200},${FLOOR + 300}Z`} fill="url(#gSunBeam)" />
          ))}
          {Array.from({ length: 30 }).map((_, i) => (
            <circle key={i} cx={WIN.x0 - 800 + rnd("d" + i) * 1600 + Math.sin(t * 0.5 + i) * 30} cy={900 + rnd("dy" + i) * 800 + Math.cos(t * 0.4 + i) * 30} r={3} fill="#fff6dc" opacity={0.6} />
          ))}
        </g>
      )}

      {/* ---------- BORD / ROOM-SERVICE ---------- */}
      <g>
        <rect x={TABLE.x0} y={TABLE.top} width={TABLE.x1 - TABLE.x0} height={FLOOR - TABLE.top} fill="#f2ece0" />
        <path d={`M${TABLE.x0},${TABLE.top} L${TABLE.x1},${TABLE.top} L${TABLE.x1},${FLOOR - 40} Q${(TABLE.x0 + TABLE.x1) / 2},${FLOOR - 10} ${TABLE.x0},${FLOOR - 40}Z`} fill="url(#gSheet)" />
        {Array.from({ length: 7 }).map((_, i) => (
          <path key={i} d={`M${TABLE.x0 + 60 + i * 115},${TABLE.top + 20} L${TABLE.x0 + 50 + i * 115},${FLOOR - 40}`} stroke="#b8b0c0" strokeWidth={6} opacity={0.4} />
        ))}
        <rect x={TABLE.x0} y={TABLE.top} width={TABLE.x1 - TABLE.x0} height={14} fill="#fff" />
      </g>
    </g>
  );
};
