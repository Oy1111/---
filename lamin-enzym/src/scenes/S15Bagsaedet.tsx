import React from "react";
import { SceneProps } from "./types";
import { Sparkle, camT } from "../ab/parts";
import { at, clamp, easeInOut, easeOut, kf, lerp, rnd } from "../lib";

/** Glas med is og væske. (x,y) = bundens midte, w = bredde, fill 0..1. */
const Glass: React.FC<{ x: number; y: number; w: number; fill: number; t: number; id: string }> = ({ x, y, w, fill, t, id }) => {
  const h = w * 1.15;
  const lv = y - 14 - (h - 30) * fill;
  const wob = Math.sin(t * 9) * 4 * fill;
  return (
    <g>
      <defs>
        <linearGradient id={id + "liq"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ff9fd0" />
          <stop offset="0.5" stopColor="#c04ab0" />
          <stop offset="1" stopColor="#5a1a7a" />
        </linearGradient>
        <clipPath id={id + "c"}>
          <path d={`M ${x - w / 2},${y - h} L ${x + w / 2},${y - h} L ${x + w * 0.42},${y} L ${x - w * 0.42},${y} Z`} />
        </clipPath>
      </defs>
      <ellipse cx={x} cy={y + 6} rx={w * 0.6} ry={w * 0.1} fill="#000" opacity={0.45} filter="url(#b8)" />
      <g clipPath={`url(#${id}c)`}>
        <rect x={x - w} y={y - h} width={w * 2} height={h} fill="#fff" opacity={0.06} />
        {fill > 0 && <path d={`M ${x - w},${lv + wob} Q ${x},${lv - wob} ${x + w},${lv + wob} L ${x + w},${y + 10} L ${x - w},${y + 10} Z`} fill={`url(#${id}liq)`} opacity={0.9} />}
        {/* isterninger */}
        {[0, 1, 2].map((i) => {
          const iy = Math.min(y - 40 - i * w * 0.28, lv + 30 + i * 8) + Math.sin(t * 3 + i) * 3;
          return (
            <g key={i} transform={`translate(${x + (i - 1) * w * 0.22},${iy}) rotate(${i * 17 - 12})`}>
              <rect x={-w * 0.15} y={-w * 0.15} width={w * 0.3} height={w * 0.3} rx={w * 0.05} fill="#e8f6ff" opacity={0.55} stroke="#fff" strokeWidth={2} />
              <rect x={-w * 0.1} y={-w * 0.1} width={w * 0.08} height={w * 0.12} fill="#fff" opacity={0.7} />
            </g>
          );
        })}
        {/* bobler */}
        {fill > 0.1 &&
          Array.from({ length: 8 }).map((_, i) => {
            const k = (t * 0.8 + rnd("b" + i)) % 1;
            return <circle key={i} cx={x + (rnd("bx" + i) - 0.5) * w * 0.7} cy={y - 10 - k * (y - lv - 10)} r={2 + rnd("br" + i) * 3} fill="#fff" opacity={0.5 * (1 - k)} />;
          })}
      </g>
      <path d={`M ${x - w / 2},${y - h} L ${x - w * 0.42},${y} L ${x + w * 0.42},${y} L ${x + w / 2},${y - h}`} stroke="#fff" strokeWidth={4} fill="none" opacity={0.6} />
      <ellipse cx={x} cy={y - h} rx={w / 2} ry={w * 0.08} fill="none" stroke="#fff" strokeWidth={3} opacity={0.7} />
      <path d={`M ${x - w * 0.36},${y - h + 20} L ${x - w * 0.3},${y - 20}`} stroke="#fff" strokeWidth={8} opacity={0.35} strokeLinecap="round" />
    </g>
  );
};

/** 15 · BAGSÆDET – "Bare i bilen, hæld op en ny en": bagsædet, byens lys glider forbi; HÆLD = strålen; NY EN = glas nr. 2 fyldes. */
export const S15Bagsaedet: React.FC<SceneProps> = ({ t, lt }) => {
  const tB = at("bilen,", 15);
  const tH = at("hæld", 15);
  const tN = at("ny", 15);
  const pourA = clamp((t - tH) / 0.5);
  const toB = easeInOut(clamp((t - tN + 0.15) / 0.2));
  const pourB = clamp((t - tN) / 0.4);
  const fillA = Math.min(pourA, 0.72);
  const glassB = easeOut(clamp((t - tN + 0.35) / 0.3));
  const bx = lerp(660, 800, toB);
  const tilt = lerp(-10, -62, easeOut(clamp((t - tH + 0.25) / 0.25)));
  const pouring = t > tH - 0.05 && t < tN + 0.45;
  const z = kf(lt, [[0, 1.08], [1.95, 1.0]]);
  const ga = { x: 390, y: 1720, w: 330 };
  const gb = { x: 780, y: 1740, w: 280 };
  const sx = toB > 0.5 ? gb.x : ga.x;
  return (
    <g>
      <defs>
        <linearGradient id="s15seat" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2a1a3a" />
          <stop offset="1" stopColor="#07040c" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="#0a0614" />
      {/* bagruden: byens lys der glider forbi */}
      <g transform={camT(540, 1100, z, 0.4)}>
        <path d="M 60,420 L 1020,420 L 1080,1180 L 0,1180 Z" fill="#1a0e34" />
        {Array.from({ length: 30 }).map((_, i) => {
          const x = 1200 - ((t * (300 + rnd("wv" + i) * 500) + rnd("wx" + i) * 1400) % 1400);
          return <circle key={i} cx={x} cy={500 + rnd("wy" + i) * 600} r={18 + rnd("wr" + i) * 50} fill={["#ff8fc8", "#ffcf8a", "#7cc4ff", "#c58cff"][i % 4]} opacity={0.3} filter="url(#b8)" />;
        })}
        <path d="M 60,420 L 1020,420 L 1080,1180 L 0,1180 Z" fill="none" stroke="#3a2a4a" strokeWidth={30} />
        <path d="M 120,460 L 420,460 L 260,1140 L 60,1140 Z" fill="#fff" opacity={0.05} />
      </g>
      <g transform={camT(540, 1100, z, 1)}>
        {/* sæderyg + armlæn */}
        <path d="M -100,1160 C 200,1120 880,1120 1180,1160 L 1180,2100 L -100,2100 Z" fill="url(#s15seat)" />
        {[200, 540, 880].map((x) => (
          <path key={x} d={`M ${x},1180 L ${x},2000`} stroke="#000" strokeWidth={10} opacity={0.5} />
        ))}
        <path d="M -100,1160 C 200,1120 880,1120 1180,1160" stroke="#ff8fc8" strokeWidth={5} fill="none" opacity={0.5} />
        <rect x={100} y={1720} width={900} height={100} rx={30} fill="#1a1222" stroke="#3a2a48" strokeWidth={4} />
        <Glass x={ga.x} y={ga.y} w={ga.w} fill={fillA} t={t} id="s15a" />
        {glassB > 0 && (
          <g transform={`translate(${(1 - glassB) * 300},0)`} opacity={glassB}>
            <Glass x={gb.x} y={gb.y} w={gb.w} fill={Math.min(pourB, 0.7)} t={t} id="s15b" />
          </g>
        )}
        {/* stråle */}
        {pouring && (
          <g>
            <path d={`M ${bx - 150},1000 C ${bx - 170},1080 ${sx + 20},1200 ${sx},1500`} stroke="#ff9fd0" strokeWidth={16} fill="none" opacity={0.85} strokeLinecap="round" />
            <path d={`M ${bx - 150},1000 C ${bx - 170},1080 ${sx + 20},1200 ${sx},1500`} stroke="#fff" strokeWidth={5} fill="none" opacity={0.6} strokeLinecap="round" />
            {Array.from({ length: 6 }).map((_, i) => (
              <circle key={i} cx={sx + Math.sin(t * 20 + i) * 30} cy={1510 + (i % 3) * 8} r={5} fill="#ffc6e8" opacity={0.7} />
            ))}
          </g>
        )}
        {/* flasken (uden mærke) */}
        <g transform={`translate(${bx},920) rotate(${tilt}) scale(1.15)`}>
          <path d="M -60,-40 L 60,-40 L 60,240 C 60,270 -60,270 -60,240 Z" fill="#1a0a24" stroke="#ff8fc8" strokeWidth={4} />
          <path d="M -24,-40 L -24,-150 L 24,-150 L 24,-40 Z" fill="#1a0a24" stroke="#ff8fc8" strokeWidth={4} />
          <rect x={-46} y={40} width={92} height={120} rx={8} fill="#ffd6ea" opacity={0.85} />
          <circle cx={0} cy={100} r={30} fill="#d8407f" opacity={0.6} />
          <rect x={-40} y={-20} width={14} height={240} fill="#fff" opacity={0.15} />
        </g>
        {t > tB - 0.05 && t < tB + 0.5 && Array.from({ length: 6 }).map((_, i) => <Sparkle key={i} x={300 + i * 100} y={1380 + Math.sin(i * 2) * 40} s={24 * (1 - (t - tB) / 0.5)} rot={i * 30} />)}
      </g>
    </g>
  );
};
