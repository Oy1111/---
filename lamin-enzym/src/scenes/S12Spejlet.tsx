import React from "react";
import { SceneProps } from "./types";
import { Smoke, Stars, camT } from "../ab/parts";
import { at, clamp, easeIn, easeOut, kf, lerp, pulse, rnd } from "../lib";

const MX = 540;
const MY = 1150;
const MW = 940;
const MH = 600;

/** Lille løbende silhuet med ben i bevægelse. (x,y) = hoftens højde, s = højde. */
const Runner: React.FC<{ x: number; y: number; s: number; ph: number; fall?: number; c?: string }> = ({ x, y, s, ph, fall = 0, c = "#0a0612" }) => {
  const a = Math.sin(ph) * 0.6;
  return (
    <g transform={`translate(${x},${y}) rotate(${fall * 80}) scale(${s / 100})`}>
      <circle cx={6} cy={-82} r={14} fill={c} />
      <path d="M -4,-66 L 12,-66 L 10,-10 L -6,-10 Z" fill={c} />
      <path d={`M 2,-60 L ${2 + Math.sin(-a) * 34},${-36} M 4,-60 L ${4 + Math.sin(a) * 34},${-30}`} stroke={c} strokeWidth={9} strokeLinecap="round" />
      <path d={`M 2,-12 L ${2 + Math.sin(a) * 30},${26} L ${Math.sin(a) * 30 - 8},${48} M 2,-12 L ${2 - Math.sin(a) * 30},${28} L ${-Math.sin(a) * 30 + 10},${48}`} stroke={c} strokeWidth={10} strokeLinecap="round" fill="none" />
    </g>
  );
};

/** 12 · SPEJLET – "Folk ka' ikk' følg' med, ka' ikk' følg' trop": i sidespejlet løber små folk efter bilen; MED = de falder bagud; TROP = de forsvinder i røg. */
export const S12Spejlet: React.FC<SceneProps> = ({ t, lt }) => {
  const tM = at("med,", 12);
  const tT = at("trop", 12);
  const behind = easeIn(clamp((t - tM + 0.1) / 1.2));
  const gone = easeOut(clamp((t - tT) / 0.35));
  const z = kf(lt, [[0, 1.2], [0.8, 1.02], [2.2, 1.08]]);
  const N = 9;
  return (
    <g>
      <defs>
        <linearGradient id="s12glass" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#140c30" />
          <stop offset="0.45" stopColor="#4a2a7a" />
          <stop offset="0.55" stopColor="#ff9fc0" />
          <stop offset="0.58" stopColor="#2a1a40" />
          <stop offset="1" stopColor="#120a1e" />
        </linearGradient>
        <linearGradient id="s12house" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#4a4458" />
          <stop offset="0.12" stopColor="#1a1622" />
          <stop offset="0.85" stopColor="#07050a" />
          <stop offset="1" stopColor="#2a2436" />
        </linearGradient>
        <clipPath id="s12clip">
          <rect x={MX - MW / 2 + 30} y={MY - MH / 2 + 30} width={MW - 60} height={MH - 60} rx={110} />
        </clipPath>
      </defs>
      {/* fartstriber udenfor */}
      <rect width={1080} height={1920} fill="#0b0716" />
      {Array.from({ length: 26 }).map((_, i) => {
        const y = 200 + rnd("ly" + i) * 1650;
        const len = 200 + rnd("ll" + i) * 600;
        const x = 1300 - (((t * (1400 + rnd("lv" + i) * 1200) + rnd("lx" + i) * 2400) % 2600));
        return <line key={i} x1={x} y1={y} x2={x + len} y2={y} stroke={["#ff8fc8", "#ffcf8a", "#7cc4ff", "#c58cff"][i % 4]} strokeWidth={3 + rnd("lw" + i) * 8} opacity={0.35} strokeLinecap="round" filter="url(#b4)" />;
      })}
      <g transform={camT(MX, MY, z, 1, -4)}>
        {/* bildør nederst */}
        <path d="M -200,1560 C 300,1500 800,1480 1300,1520 L 1300,2200 L -200,2200 Z" fill="#0a0810" />
        <path d="M -200,1560 C 300,1500 800,1480 1300,1520" stroke="#ff8fc8" strokeWidth={6} fill="none" opacity={0.6} />
        {/* lys der glider hen over døren */}
        {Array.from({ length: 4 }).map((_, i) => {
          const x = 1400 - ((t * 900 + i * 520) % 2000);
          return <ellipse key={i} cx={x} cy={1700 + i * 40} rx={260} ry={26} fill={i % 2 ? "#ff8fc8" : "#7cc4ff"} opacity={0.22} filter="url(#b14)" />;
        })}
        <path d="M -200,1640 C 300,1590 800,1575 1300,1610" stroke="#3a3048" strokeWidth={3} fill="none" />
        {/* spejlarmen */}
        <path d={`M ${MX + MW / 2 - 60},${MY + 120} C ${MX + MW / 2 + 60},${MY + 200} ${MX + MW / 2 + 80},1440 ${MX + MW / 2 + 40},1540 L ${MX + MW / 2 - 60},1540 C ${MX + MW / 2 - 40},1460 ${MX + MW / 2 - 60},${MY + 260} ${MX + MW / 2 - 140},${MY + 200} Z`} fill="#141018" />
        {/* hus */}
        <rect x={MX - MW / 2} y={MY - MH / 2} width={MW} height={MH} rx={140} fill="url(#s12house)" />
        <rect x={MX - MW / 2} y={MY - MH / 2} width={MW} height={MH} rx={140} fill="none" stroke="#ff9fc8" strokeWidth={4} opacity={0.5} />
        {/* glasset */}
        <g clipPath="url(#s12clip)">
          <rect x={MX - MW / 2} y={MY - MH / 2} width={MW} height={MH} fill="url(#s12glass)" />
          <g transform={`translate(${MX},${MY - 20})`}>
            <Stars n={40} seed="s12" w={MW} h={200} x0={-MW / 2} y0={-MH / 2 + 20} t={t} />
            {/* vejen bagud */}
            <polygon points={`-14,30 14,30 ${MW * 0.7},${MH / 2 + 40} ${-MW * 0.7},${MH / 2 + 40}`} fill="#1a1230" />
            <polyline points={`-14,30 ${-MW * 0.7},${MH / 2 + 40}`} stroke="#ff9fc8" strokeWidth={4} opacity={0.6} />
            <polyline points={`14,30 ${MW * 0.7},${MH / 2 + 40}`} stroke="#ff9fc8" strokeWidth={4} opacity={0.6} />
            {/* gadelamper bagud */}
            {Array.from({ length: 5 }).map((_, i) => {
              const u = ((i + lt * 1.6) % 5) / 5;
              const sx = 20 + u * u * MW * 0.75;
              return (
                <g key={i}>
                  <line x1={sx} y1={30 - 4 - u * u * 220} x2={sx} y2={30 + u * u * 280} stroke="#2a2038" strokeWidth={2 + u * 6} />
                  <circle cx={sx} cy={30 - 4 - u * u * 220} r={4 + u * 22} fill="url(#rGlowA)" />
                </g>
              );
            })}
            {Array.from({ length: 6 }).map((_, i) => {
              const u = ((i + lt * 2.2) % 6) / 6;
              const s0 = u ** 2;
              return <line key={i} x1={0} y1={30 + 250 * s0} x2={0} y2={30 + 250 * Math.min(1, (u + 0.05) ** 2)} stroke="#fff" strokeWidth={2 + 8 * s0} opacity={0.6} />;
            })}
            {/* løbende folk */}
            {Array.from({ length: N }).map((_, i) => {
              const base = 0.55 + rnd("rd" + i) * 0.45;
              const d = lerp(base, 0.05, behind * (0.7 + rnd("rb" + i) * 0.3));
              const sc = d * 210;
              const yy = 30 + 290 * d * d;
              const xx = (rnd("rx" + i) - 0.5) * 560 * d;
              const fall = behind > 0.3 && rnd("rf" + i) > 0.6 ? clamp((behind - 0.3) * 3) : 0;
              return <g key={i} opacity={1 - gone}><Runner x={xx} y={yy} s={sc} ph={t * 14 + i} fall={fall} c={i % 3 ? "#0a0612" : "#1a0e22"} /></g>;
            })}
            {gone > 0 && gone < 1 && (
              <g opacity={1 - gone}>
                <Smoke n="smoke0" x={0} y={80} s={500 * (0.5 + gone)} o={0.8} rot={t * 40} />
                <Smoke n="smokeP" x={-120} y={110} s={400 * (0.5 + gone)} o={0.6} rot={-t * 40} />
              </g>
            )}
          </g>
          {/* glasrefleks */}
          <path d={`M ${MX - MW / 2 + 80},${MY - MH / 2 + 60} L ${MX - MW / 2 + 260},${MY - MH / 2 + 60} L ${MX - MW / 2 + 120},${MY + MH / 2 - 60} L ${MX - MW / 2 + 40},${MY + MH / 2 - 60} Z`} fill="#fff" opacity={0.08} />
        </g>
        <text x={MX} y={MY + MH / 2 - 52} textAnchor="middle" fontFamily="Anton" fontSize={22} letterSpacing={2} fill="#fff" opacity={0.35}>
          GENSTANDE I SPEJLET ER TÆTTERE PÅ END DE SER UD
        </text>
        <rect x={MX - MW / 2} y={MY - MH / 2} width={MW} height={MH} rx={140} fill="#fff" opacity={pulse(t, tT, 0.3) * 0.25} />
      </g>
    </g>
  );
};
