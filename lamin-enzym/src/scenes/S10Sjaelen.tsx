import React from "react";
import { SceneProps } from "./types";
import { Cloud, Sparkle, camT } from "../ab/parts";
import { Heart } from "../ab/People";
import { CashStack, Wing } from "../ab/Props";
import { at, ap, clamp, easeInOut, easeOut, kf, pulse } from "../lib";

/** 10 · SJÆLEN – "Født med en ren sjæl, nu' vi' stablet": et hvidt hjerte med vinger fødes; SJÆL = glorien tænder; STABLET = pengestakke vokser op under det. */
export const S10Sjaelen: React.FC<SceneProps> = ({ t, lt }) => {
  const tF = at("født", 10);
  const tS = at("sjæl,", 10);
  const tSt = at("stablet", 10);
  const born = easeOut(clamp((t - tF + 0.05) / 0.5));
  const halo = ap(t, tS, 0.25);
  const flap = (Math.sin(t * 7) + 1) / 2;
  const stack = easeOut(clamp((t - tSt + 0.25) / 0.55)) * 14;
  const top = 1800 - stack * 380 * 0.11 - 53;
  const hy = Math.min(1100 + Math.sin(t * 3) * 10, top - 108);
  const z = kf(lt, [[0, 1.15], [1.0, 1.0], [2.35, 0.96]], easeInOut);
  return (
    <g>
      <defs>
        <linearGradient id="s10sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2a1a5a" />
          <stop offset="0.45" stopColor="#8a4ab0" />
          <stop offset="0.75" stopColor="#ff9fc0" />
          <stop offset="1" stopColor="#ffd0a8" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#s10sky)" />
      <g transform={camT(540, 1150, z, 0.4)}>
        <circle cx={540} cy={1050} r={700} fill="url(#rGlowW)" opacity={0.35 + halo * 0.25} />
        <Cloud n="cloudW" x={150} y={1500} w={1000} o={0.9} />
        <Cloud n="cloudW" x={950} y={1480} w={1000} o={0.9} flip />
      </g>
      <g transform={camT(540, 1150, z, 1)}>
        {/* stakkene */}
        <CashStack x={230} y={1730} w={250} n={Math.min(stack, 8)} />
        <CashStack x={850} y={1730} w={250} n={Math.min(stack * 0.85, 7)} />
        <CashStack x={540} y={1800} w={380} n={stack} />
        <g opacity={born} transform={`translate(540,${hy}) scale(${0.4 + 0.6 * born}) translate(-540,${-hy})`}>
          <Wing x={480} y={hy - 30} s={1.15} side={-1} flap={flap} id="s10wl" />
          <Wing x={600} y={hy - 30} s={1.15} side={1} flap={flap} id="s10wr" />
          <Heart x={540} y={hy} s={330} id="s10h" c0="#ffffff" c1="#f0c8e0" />
          {/* glorie */}
          <g opacity={0.25 + halo * 0.75}>
            <ellipse cx={540} cy={hy - 230} rx={130} ry={30} fill="none" stroke="#ffe08a" strokeWidth={16} />
            <ellipse cx={540} cy={hy - 230} rx={130} ry={30} fill="none" stroke="#fff6d0" strokeWidth={5} />
            <ellipse cx={540} cy={hy - 230} rx={170} ry={60} fill="url(#rGlowA)" opacity={halo} />
          </g>
        </g>
        <Cloud n="cloudW" x={120} y={2060} w={900} />
        <Cloud n="cloudW" x={980} y={2070} w={900} flip />
        {/* fødsels-lysglimt */}
        <circle cx={540} cy={1100} r={500 * pulse(t, tF, 0.5) + 1} fill="url(#rGlowW)" opacity={pulse(t, tF, 0.5)} />
        {Array.from({ length: 10 }).map((_, i) => {
          const a = (i / 10) * Math.PI * 2 + t * 0.6;
          return <Sparkle key={i} x={540 + Math.cos(a) * 380} y={hy + Math.sin(a) * 300} s={18 + 14 * Math.sin(t * 4 + i)} o={born * 0.8} rot={i * 30} />;
        })}
      </g>
    </g>
  );
};
