import React from "react";
import { SceneProps } from "./types";
import { Moon, Smoke, Sparkle, Stars, camT } from "../ab/parts";
import { SuvRear } from "../ab/Car";
import { Skyline } from "../ab/City";
import { at, ap, clamp, easeIn, easeOut, kf, lerp, pulse, rnd } from "../lib";

const VX = 540;
const VY = 1080;

/** 16 · TOUCHDOWN – "Touchdown KBH City, helt flyvende": bilen lander på en landingsbane af lys foran København; KBH = byskilt; CITY = byen tænder; FLYVENDE = den letter igen. */
export const S16Touchdown: React.FC<SceneProps> = ({ t, lt }) => {
  const tT = at("touchdown", 16);
  const tK = at("kbh", 16);
  const tC = at("city,", 16);
  const tF = at("flyvende", 16);
  const land = easeIn(clamp((t - (tT - 0.45)) / 0.45));
  const up = easeIn(clamp((t - tF + 0.1) / 0.6));
  const impact = pulse(t, tT, 0.3);
  const carY = lerp(900, 1600, land) - up * 900 + impact * 18;
  const carW = lerp(300, 470, land) * (1 - up * 0.5);
  const sign = easeOut(clamp((t - tK) / 0.3));
  const lit = clamp((t - tC + 0.1) / 0.5);
  const road = lt * 4;
  const z = kf(lt, [[0, 1.15], [tT - (t - lt), 1.05], [2.3, 1.12]]) * (1 + impact * 0.05);
  return (
    <g>
      <defs>
        <linearGradient id="s16sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0a0620" />
          <stop offset="0.45" stopColor="#3a1f6a" />
          <stop offset="0.56" stopColor="#ff9fb0" />
          <stop offset="0.57" stopColor="#1a1030" />
          <stop offset="1" stopColor="#0c0818" />
        </linearGradient>
      </defs>
      <g transform={camT(540, 1150, z, 0.25)}>
        <rect x={-500} y={-500} width={2100} height={3000} fill="url(#s16sky)" />
        <Stars n={90} seed="s16" w={1500} h={800} x0={-200} y0={-100} t={t} />
        <Moon x={820} y={640} r={120} />
      </g>
      <g transform={camT(540, 1150, z, 0.5)}>
        <g transform={`translate(540,${VY}) scale(0.8) translate(-540,-1080)`}>
          <Skyline y={1080} t={t} lit={lit} id="s16c" turb={true} />
        </g>
      </g>
      <g transform={camT(540, 1150, z, 1)}>
        {/* landingsbane */}
        <polygon points={`${VX - 40},${VY} ${VX + 40},${VY} ${VX + 900},2100 ${VX - 900},2100`} fill="#120c1e" />
        {/* lysrækker der strømmer mod os */}
        {[-1, 1].map((sd) =>
          Array.from({ length: 14 }).map((_, i) => {
            const u = (i + (road % 1)) / 14;
            const s = u ** 2.2;
            const x = VX + sd * (40 + 860 * s);
            const y = VY + (2100 - VY) * s;
            return <circle key={`${sd}-${i}`} cx={x} cy={y} r={3 + 18 * s} fill={i % 3 === 0 ? "#7cc4ff" : "#ffe8b0"} opacity={0.9} />;
          }),
        )}
        {Array.from({ length: 10 }).map((_, i) => {
          const u = (i + (road % 1)) / 10;
          const s0 = u ** 2.2;
          const s1 = Math.min(1, (u + 0.04) ** 2.2);
          return <line key={i} x1={VX} y1={VY + (2100 - VY) * s0} x2={VX} y2={VY + (2100 - VY) * s1} stroke="#fff" strokeWidth={3 + 26 * s0} opacity={0.7} />;
        })}
        {/* byskilt */}
        {sign > 0 && (
          <g transform={`translate(840,${1130 + (1 - sign) * 300}) rotate(${(1 - sign) * 20})`}>
            <rect x={-8} y={40} width={16} height={260} fill="#c8c0d8" />
            <rect x={-190} y={-60} width={380} height={110} rx={12} fill="#fff" stroke="#1a1030" strokeWidth={6} />
            <rect x={-178} y={-48} width={356} height={86} rx={6} fill="none" stroke="#1a1030" strokeWidth={4} />
            <text x={0} y={14} textAnchor="middle" fontFamily="Anton" fontSize={60} fill="#1a1030" letterSpacing={2}>KØBENHAVN</text>
            <rect x={-200} y={-70} width={400} height={130} rx={16} fill="#ff6fae" opacity={0.25 * sign} filter="url(#b14)" />
          </g>
        )}
        {/* skygge under bilen */}
        <ellipse cx={540} cy={1650} rx={260 * (0.4 + 0.6 * land) * (1 - up)} ry={34} fill="#000" opacity={0.5 * land * (1 - up)} filter="url(#b8)" />
        <SuvRear x={540} y={carY} w={carW} brake={0.4 + impact * 0.6} t={t} id="s16car" />
        {/* gnister og røg ved touchdown */}
        {t > tT &&
          Array.from({ length: 22 }).map((_, i) => {
            const k = (t - tT) / 0.6;
            if (k > 1) return null;
            const a = -Math.PI * (0.15 + rnd("sp" + i) * 0.7);
            const r = 80 + 420 * k * (0.5 + rnd("sr" + i));
            const sx = 540 + (i % 2 ? 180 : -180) + Math.cos(a) * r * (i % 2 ? 1 : -1);
            return <line key={i} x1={sx} y1={1640 + Math.sin(a) * r} x2={sx + (i % 2 ? 1 : -1) * 20} y2={1640 + Math.sin(a) * r + 14} stroke="#ffcf8a" strokeWidth={5} opacity={1 - k} strokeLinecap="round" />;
          })}
        {t > tT && t < tT + 1.2 && (
          <g opacity={1 - (t - tT) / 1.2}>
            <Smoke n="smoke0" x={330} y={1660} s={500 + (t - tT) * 400} o={0.6} />
            <Smoke n="smoke1" x={750} y={1660} s={500 + (t - tT) * 400} o={0.6} />
          </g>
        )}
        {/* fart-streger når den letter */}
        {up > 0 &&
          Array.from({ length: 8 }).map((_, i) => (
            <line key={i} x1={300 + i * 70} y1={carY + 80 + i * 6} x2={300 + i * 70} y2={carY + 300 + i * 30} stroke="#fff" strokeWidth={5} opacity={0.5 * (1 - up)} strokeLinecap="round" />
          ))}
        {ap(t, tF, 0.2) > 0 && Array.from({ length: 6 }).map((_, i) => <Sparkle key={i} x={540 + (i - 2.5) * 120} y={carY - 120 + Math.sin(i * 2) * 50} s={30 * (1 - up)} rot={i * 30} />)}
      </g>
    </g>
  );
};
