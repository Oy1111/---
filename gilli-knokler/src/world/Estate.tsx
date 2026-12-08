import React from "react";
import { random } from "remotion";
import { GROUND } from "./Building";
import { clamp } from "../lib";

/** Betonblokke (almennyttig bebyggelse om natten). 1 m ≈ 130 world units. */
export const BGF = 460; // stueetage
export const BFH = 360; // etage
const r = (s: string) => random(s);

export type BlockSpec = {
  id: string;
  x: number;
  w: number;
  floors: number;
  lit: number;
  tone: string; // betonfarve
  stair?: number[]; // x-offsets for opgange (glasstribe + dør)
  /** vinduer der tænder i kaskade fra dette tidspunkt (sek) */
  cascade?: number;
  skipGF?: [number, number][]; // stueetage-intervaller uden vinduer (relative x)
  sign?: string; // husnummer
};
export const blockTop = (b: BlockSpec) => GROUND - BGF - b.floors * BFH;

const mix = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16);
  const f = (v: number) => Math.max(0, Math.min(255, Math.round(k >= 0 ? v + (255 - v) * k : v * (1 + k))));
  return `rgb(${f((n >> 16) & 255)},${f((n >> 8) & 255)},${f(n & 255)})`;
};

const Window: React.FC<{ x: number; y: number; w: number; h: number; s: string; on: number; tv: boolean; t: number }> = ({ x, y, w, h, s, on, tv, t }) => {
  const kind = Math.floor(r(`${s}k`) * 5);
  const curtain = r(`${s}c`) < 0.5;
  const flick = tv ? 0.75 + 0.25 * Math.sin(t * 13 + r(s) * 20) * Math.sin(t * 5.3 + r(s) * 9) : 1;
  return (
    <g>
      <rect x={x} y={y} width={w} height={h} fill="url(#gWinDark)" />
      {on > 0 && (
        <g opacity={on}>
          <rect x={x} y={y} width={w} height={h} fill={tv ? "url(#gWinTV)" : "url(#gWinLit)"} opacity={flick} />
          {kind === 0 && <path d={`M${x + w * 0.25},${y + h} q${w * 0.05},-${h * 0.45} ${w * 0.2},-${h * 0.5} q${w * 0.15},${h * 0.05} ${w * 0.2},${h * 0.5}Z`} fill="#3a1a08" opacity={0.7} />}
          {kind === 1 && <rect x={x + w * 0.1} y={y + h * 0.6} width={w * 0.8} height={h * 0.4} fill="#4a2410" opacity={0.55} />}
          {kind === 2 && <circle cx={x + w * 0.5} cy={y + h * 0.18} r={w * 0.12} fill="#fff6d8" />}
          {curtain && <rect x={x} y={y} width={w * 0.22} height={h} fill="url(#gCurtain)" opacity={0.85} />}
          {curtain && <rect x={x + w * 0.78} y={y} width={w * 0.22} height={h} fill="url(#gCurtain)" opacity={0.85} />}
        </g>
      )}
      {/* karm + sprosse */}
      <rect x={x} y={y} width={w} height={h} fill="none" stroke="#1a1c22" strokeWidth={7} />
      <rect x={x + w / 2 - 3} y={y} width={6} height={h} fill="#1a1c22" />
      <rect x={x - 8} y={y + h} width={w + 16} height={10} fill="#7a7870" />
      <rect x={x - 8} y={y + h + 10} width={w + 16} height={6} fill="#000" opacity={0.4} />
    </g>
  );
};

const BlockInner: React.FC<{ b: BlockSpec; t: number }> = ({ b, t }) => {
  const { x, w, floors, id, tone } = b;
  const top = blockTop(b);
  const els: React.ReactNode[] = [];
  const front: React.ReactNode[] = [];
  // facade: betonelementer
  els.push(<rect key="f" x={x} y={top} width={w} height={GROUND - top} fill={tone} />);
  els.push(<rect key="ft" x={x} y={top} width={w} height={GROUND - top} fill="url(#pStucco)" style={{ mixBlendMode: "multiply" }} opacity={0.9} />);
  const bays = Math.max(2, Math.round(w / 250));
  const bw = w / bays;
  // elementfuger
  for (let f = 0; f <= floors; f++) els.push(<rect key={`fu${f}`} x={x} y={top + f * BFH} width={w} height={4} fill="#000" opacity={0.28} />);
  for (let i = 1; i < bays; i++) els.push(<rect key={`fv${i}`} x={x + i * bw - 2} y={top} width={4} height={GROUND - top - BGF} fill="#000" opacity={0.18} />);
  // regnstriber
  for (let i = 0; i < bays * 2; i++) {
    const sx = x + r(`${id}rs${i}`) * w;
    els.push(<rect key={`rs${i}`} x={sx} y={top + 20} width={10 + r(`${id}rw${i}`) * 14} height={(GROUND - top) * (0.3 + r(`${id}rh${i}`) * 0.5)} fill="url(#gStreak)" opacity={0.35} />);
  }
  // tagkant
  els.push(<rect key="tk" x={x - 14} y={top - 30} width={w + 28} height={34} fill={mix(tone, -0.45)} />);
  els.push(<rect key="tk2" x={x - 14} y={top - 30} width={w + 28} height={6} fill={mix(tone, 0.1)} />);
  // vinduer + altaner
  for (let f = 0; f < floors; f++) {
    const fy = top + f * BFH;
    for (let i = 0; i < bays; i++) {
      const s = `${id}-${f}-${i}`;
      const isStair = b.stair?.some((sx) => Math.abs(x + sx - (x + i * bw + bw / 2)) < bw / 2);
      if (isStair) continue;
      const ww = bw * 0.5, wh = BFH * 0.5;
      const wx = x + i * bw + (bw - ww) / 2, wy = fy + BFH * 0.2;
      let on = r(s) < b.lit ? 1 : 0;
      if (b.cascade !== undefined && !on) {
        const ct = b.cascade + (floors - f) * 0.07 + Math.abs(i - bays / 2) * 0.05 + r(`${s}cd`) * 0.25;
        on = clamp((t - ct) / 0.08);
      }
      const tv = r(`${s}tv`) < 0.18;
      els.push(<Window key={`w${f}${i}`} x={wx} y={wy} w={ww} h={wh} s={s} on={on} tv={tv} t={t} />);
      if (on > 0) front.push(<rect key={`wg${f}${i}`} x={wx - ww * 0.6} y={wy - wh * 0.3} width={ww * 2.2} height={wh * 1.8} fill={tv ? "url(#rTV)" : "url(#rWarm)"} opacity={0.35 * on} />);
      // altan på hver anden bay
      if ((i + f) % 2 === 0) {
        const by = fy + BFH * 0.78;
        const bx = x + i * bw + 16, bww = bw - 32;
        front.push(
          <g key={`b${f}${i}`}>
            <rect x={bx} y={by} width={bww} height={22} fill={mix(tone, 0.12)} />
            <rect x={bx} y={by + 22} width={bww} height={28} fill="#000" opacity={0.35} />
            <rect x={bx} y={by - 96} width={bww} height={96} fill={r(`${s}bc`) < 0.5 ? "#3a4258" : "#5a4a3a"} opacity={0.55} />
            <rect x={bx} y={by - 100} width={bww} height={7} fill="#20232c" />
            {Array.from({ length: 7 }).map((_, k) => <rect key={k} x={bx + (bww / 6) * k - 2} y={by - 96} width={4} height={96} fill="#20232c" opacity={0.8} />)}
            {r(`${s}pa`) < 0.3 && <ellipse cx={bx + bww * 0.7} cy={by - 110} rx={34} ry={18} fill="#ddd" opacity={0.5} />}
            {r(`${s}fl`) < 0.25 && <rect x={bx + 12} y={by - 40} width={bww * 0.5} height={40} fill={["#a22", "#2a5", "#226", "#c80"][Math.floor(r(`${s}fc`) * 4)]} opacity={0.6} />}
          </g>,
        );
      }
    }
  }
  // opgange: lodret glasstribe
  for (const sx of b.stair ?? []) {
    const gx = x + sx - 60;
    els.push(<rect key={`st${sx}`} x={gx} y={top + 30} width={120} height={GROUND - top - BGF - 30} fill="url(#gStairGlass)" />);
    for (let f = 0; f < floors; f++) els.push(<rect key={`stf${sx}${f}`} x={gx} y={top + f * BFH + BFH * 0.62} width={120} height={14} fill="#2a2c34" />);
    els.push(<rect key={`stg${sx}`} x={gx - 80} y={top} width={280} height={GROUND - top - BGF} fill="url(#rCool)" opacity={0.35} />);
  }
  // stueetage
  const gy = GROUND - BGF;
  els.push(<rect key="gf" x={x} y={gy} width={w} height={BGF} fill={mix(tone, -0.3)} />);
  els.push(<rect key="gft" x={x} y={gy} width={w} height={BGF} fill="url(#pBrickDark)" opacity={0.6} />);
  els.push(<rect key="gfl" x={x} y={gy - 8} width={w} height={14} fill={mix(tone, 0.15)} />);
  els.push(<rect key="night" x={x - 20} y={top - 40} width={w + 40} height={GROUND - top + 40} fill="url(#gFacadeNight)" />);
  // kant-skygge
  els.push(<rect key="eL" x={x} y={top} width={18} height={GROUND - top} fill="#000" opacity={0.35} />);
  els.push(<rect key="eR" x={x + w - 18} y={top} width={18} height={GROUND - top} fill="#000" opacity={0.25} />);
  return (
    <g>
      {els}
      {front}
    </g>
  );
};
export const Block = BlockInner;

export const EstateDefs: React.FC = () => (
  <defs>
    <pattern id="pFence" patternUnits="userSpaceOnUse" width={40} height={40}>
      <path d="M0,0 L40,40 M40,0 L0,40" stroke="#8a90a0" strokeWidth={2.5} opacity={0.55} />
    </pattern>
    <linearGradient id="gWinTV" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#bfe0ff" />
      <stop offset="1" stopColor="#3a6ad8" />
    </linearGradient>
    <radialGradient id="rTV">
      <stop offset="0" stopColor="#6aa8ff" stopOpacity="0.7" />
      <stop offset="1" stopColor="#6aa8ff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rCool">
      <stop offset="0" stopColor="#cfe2ff" stopOpacity="0.6" />
      <stop offset="1" stopColor="#cfe2ff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rGreen">
      <stop offset="0" stopColor="#7dffb0" stopOpacity="0.8" />
      <stop offset="1" stopColor="#7dffb0" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rWhite">
      <stop offset="0" stopColor="#ffffff" stopOpacity="1" />
      <stop offset="0.3" stopColor="#fff6e0" stopOpacity="0.6" />
      <stop offset="1" stopColor="#fff6e0" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="gStairGlass" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#8ea8c8" />
      <stop offset="0.5" stopColor="#dfeaf8" />
      <stop offset="1" stopColor="#7a94b8" />
    </linearGradient>
    <linearGradient id="gStreak" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#000" stopOpacity="0.5" />
      <stop offset="1" stopColor="#000" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="gFlood" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#f2f8ff" stopOpacity="0.55" />
      <stop offset="1" stopColor="#f2f8ff" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="gSpot" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fff3d0" stopOpacity="0.75" />
      <stop offset="1" stopColor="#ffd28a" stopOpacity="0.05" />
    </linearGradient>
    <linearGradient id="gGodRay" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#e8eeff" stopOpacity="0.5" />
      <stop offset="1" stopColor="#e8eeff" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="gNote" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#d8e4c8" />
      <stop offset="0.5" stopColor="#a8c09a" />
      <stop offset="1" stopColor="#7a9a72" />
    </linearGradient>
    <linearGradient id="gNoteBlack" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#3a3a40" />
      <stop offset="0.5" stopColor="#141418" />
      <stop offset="1" stopColor="#0a0a0c" />
    </linearGradient>
    <linearGradient id="gCarBlack" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#4a4e5a" />
      <stop offset="0.35" stopColor="#14161c" />
      <stop offset="1" stopColor="#050507" />
    </linearGradient>
    <linearGradient id="gWood" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#8a5a34" />
      <stop offset="1" stopColor="#4a2a14" />
    </linearGradient>
  </defs>
);
