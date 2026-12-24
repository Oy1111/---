import React from "react";
import { SceneProps } from "./types";
import { Cloud, Sparkle, Stars, camT } from "../ab/parts";
import { LaminPortrait } from "../ab/People";
import { Banknote } from "../ab/Props";
import { at, ap, clamp, kf, pulse, rnd } from "../lib";

/** 11 · PENGENE – "Laver stadig min' penge, og det føles godt": sedler daler som sne over Lamin; PENGE = skyen brister; GODT = varm glød. */
export const S11Pengene: React.FC<SceneProps> = ({ t, lt }) => {
  const tP = at("penge,", 11);
  const tG = at("godt", 11);
  const burst = clamp((t - tP + 0.1) / 0.4);
  const warm = ap(t, tG, 0.3);
  const z = kf(lt, [[0, 1.0], [2.45, 1.1]]) * (1 + pulse(t, tP, 0.4) * 0.03);
  const N = 46;
  return (
    <g>
      <defs>
        <linearGradient id="s11sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0c0820" />
          <stop offset="0.5" stopColor="#2a1650" />
          <stop offset="1" stopColor="#6a2a7a" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#s11sky)" />
      <rect width={1080} height={1920} fill="#ffb060" opacity={warm * 0.22} style={{ mixBlendMode: "screen" }} />
      <g transform={camT(540, 1100, z, 0.3)}>
        <Stars n={80} seed="s11" w={1300} h={1200} x0={-100} y0={0} t={t} />
        <Cloud n="cloudT" x={540} y={760 - burst * 20} w={1500 * (1 + burst * 0.06)} />
      </g>
      <g transform={camT(540, 1100, z, 1)}>
        <circle cx={540} cy={1500} r={700} fill="url(#rGlowA)" opacity={0.2 + warm * 0.6} />
        <LaminPortrait x={540} y={1430} h={360} id="s11l" rim={warm > 0.2 ? "#ffd27a" : "#7cc4ff"} />
        {/* sedler */}
        {Array.from({ length: N }).map((_, i) => {
          const st = tP - 0.6 + rnd("nt" + i) * 0.7 - (i < 12 ? 1.2 : 0);
          const age = t - st;
          if (age < 0) return null;
          const sp = 260 + rnd("ns" + i) * 240;
          const y = 640 + age * sp;
          if (y > 2100) return null;
          const x = rnd("nx" + i) * 1180 - 50 + Math.sin(age * (1.5 + rnd("nf" + i)) + i) * 80;
          return <Banknote key={i} x={x} y={y} w={120 + rnd("nw" + i) * 90} rot={Math.sin(age * 2 + i) * 40 + i * 13} flip={Math.cos(age * (3 + rnd("nr" + i) * 3) + i)} tint={i} o={clamp(age / 0.2)} />;
        })}
        {warm > 0 &&
          Array.from({ length: 12 }).map((_, i) => (
            <Sparkle key={i} x={540 + Math.cos(i * 0.52 + t) * (300 + i * 14)} y={1300 + Math.sin(i * 0.52 + t) * 380} s={22 + 16 * Math.abs(Math.sin(t * 5 + i))} o={warm} rot={i * 30} c="#ffe8b0" />
          ))}
      </g>
    </g>
  );
};
