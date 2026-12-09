import React from "react";
import { SceneProps } from "./types";
import { Cloud, Moon, Smoke, Stars, camT } from "../ab/parts";
import { SuvRear } from "../ab/Car";
import { Skyline } from "../ab/City";
import { WORDS } from "../data/timing";
import { clamp, easeInOut, easeOut, kf, lerp, pulse, rnd } from "../lib";

const SYNS = WORDS.filter((w) => w.l === 5 && w.w.toLowerCase().startsWith("syn")).map((w) => w.t);
const VX = 540;
const VY = 1060;

/** 5 · TÅGEN – gentaget "Røgskyer slører mit syn": forlygter skærer gennem tæt sky; hvert SYN = fjernlys; bilen bryder ud over et skyhav. */
export const S05Taagen: React.FC<SceneProps> = ({ t, lt, d }) => {
  let hb = 0;
  let rot = 0;
  SYNS.forEach((s, i) => {
    hb = Math.max(hb, pulse(t, s, 0.35));
    rot += pulse(t, s, 0.5) * (i % 2 ? 2.2 : -2.2);
  });
  const out = easeInOut((lt - 4.3) / 1.3); // bryder ud af skyen
  const fog = 1 - out;
  const z = kf(lt, [[0, 1.25], [1.0, 1.08], [4.3, 1.12], [d, 1.0]]) * (1 + hb * 0.05);
  const cy = kf(lt, [[0, 1150], [4.3, 1100], [d, 1060]]);
  const road = lt * 2.6;
  const fade = clamp(lt / 0.5);
  return (
    <g>
      <defs>
        <linearGradient id="s5sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#090620" />
          <stop offset="0.4" stopColor="#1d1645" />
          <stop offset="0.53" stopColor="#4a2a7a" />
          <stop offset="0.56" stopColor="#ff9fc0" />
          <stop offset="0.6" stopColor="#3a2260" />
          <stop offset="1" stopColor="#120c22" />
        </linearGradient>
        <linearGradient id="s5beam" x1="0" y1="1" x2="0" y2="0">
          <stop offset="0" stopColor="#fff6e6" stopOpacity="0.9" />
          <stop offset="1" stopColor="#fff6e6" stopOpacity="0" />
        </linearGradient>
      </defs>
      {/* over skyhavet: himmel, måne, stjerner (ses når tågen letter) */}
      <g transform={camT(540, cy, z, 0.2)}>
        <rect x={-500} y={-600} width={2100} height={3200} fill="url(#s5sky)" />
        <Stars n={110} seed="s5" w={1600} h={900} x0={-250} y0={-100} t={t} o={out} />
        <Moon x={540} y={760} r={190} o={0.25 + out * 0.75} />
      </g>
      <g transform={camT(540, cy, z, 0.6, rot * 0.6)}>
        {/* skyhavet med byens lys der gløder igennem */}
        <g opacity={0.45 + out * 0.55}>
          <g transform="translate(540,1080) scale(0.5) translate(-540,-1080)">
            <Skyline y={1080} t={t} lit={1} id="s5c" turb={false} />
          </g>
          <Cloud n="cloudL" x={200 - lt * 10} y={1120} w={1500} />
          <Cloud n="cloudL" x={900 + lt * 10} y={1130} w={1500} />
          <Cloud n="cloudW" x={-100} y={1180} w={900} o={0.9} />
          <Cloud n="cloudW" x={1180} y={1190} w={900} o={0.9} flip />
        </g>
      </g>
      <g transform={camT(540, cy, z, 1, rot)}>
        {/* vejen (bliver til en vej oven på skyerne) */}
        <polygon points={`${VX - 26},${VY} ${VX + 26},${VY} ${VX + 1300},2100 ${VX - 1300},2100`} fill="#1a1230" />
        <polygon points={`${VX - 26},${VY} ${VX + 26},${VY} ${VX + 1300},2100 ${VX - 1300},2100`} fill="#ffb3d1" opacity={0.06} />
        {Array.from({ length: 10 }).map((_, i) => {
          const u = (i + (road % 1)) / 10;
          const s0 = u ** 2.2;
          const s1 = Math.min(1, (u + 0.035) ** 2.2);
          return <line key={i} x1={VX} y1={VY + (2100 - VY) * s0} x2={VX} y2={VY + (2100 - VY) * s1} stroke="#fff3f8" strokeWidth={2 + 20 * s0} opacity={0.6} strokeLinecap="round" />;
        })}
        {/* skyer langs vejkanten når vi er over skyhavet */}
        <Cloud n="cloudW" x={-40} y={1640} w={1100} o={out} />
        <Cloud n="cloudW" x={1120} y={1650} w={1100} o={out} flip />
        {/* lyskegler fra forlygterne frem i tågen */}
        <g style={{ mixBlendMode: "screen" }} opacity={0.35 + hb * 0.55}>
          <polygon points={`${VX - 160},1330 ${VX - 30},1080 ${VX + 30},1080 ${VX + 160},1330`} fill="url(#s5beam)" filter="url(#b14)" />
          <circle cx={VX} cy={1110} r={180 + hb * 160} fill="url(#rGlowW)" opacity={0.6 * fog + 0.2} />
        </g>
        <SuvRear x={540} y={1560 + Math.sin(lt * 8) * 2} w={400} brake={0.3 + hb * 0.4} t={t} id="s5car" />
      </g>
      {/* tæt tåge foran – lyser op på hvert SYN */}
      <g opacity={fog * fade}>
        {Array.from({ length: 12 }).map((_, i) => {
          const k = (lt * (0.25 + (i % 4) * 0.06) + i / 12) % 1;
          const side = i % 2 ? 1 : -1;
          const ox = out * side * 900;
          return (
            <Smoke key={i} n={i % 3 === 0 ? "smokeV" : i % 2 ? "smoke0" : "smoke1"} x={540 + side * (40 + k * 520) + ox + (rnd("f" + i) - 0.5) * 200} y={1100 + k * 700 - (i % 3) * 120} s={500 + k * 900} o={(0.3 + hb * 0.25) * (1 - Math.abs(k - 0.5) * 1.6)} rot={i * 33 + lt * 10} />
          );
        })}
        <rect width={1080} height={1920} fill="#c8a8e0" opacity={0.12 + hb * 0.12} />
      </g>
      {/* fjernlys-blink */}
      {hb > 0.02 && <circle cx={540} cy={1150} r={900} fill="url(#rGlowW)" opacity={hb * 0.35 * fog + hb * 0.1} />}
      {/* overgang ind fra pupillen */}
      <rect width={1080} height={1920} fill="#050208" opacity={1 - easeOut(lt / 0.45)} />
      {/* luftlommer der flyver forbi når vi bryder ud */}
      {out > 0 && out < 1 &&
        Array.from({ length: 6 }).map((_, i) => (
          <Smoke key={i} n="smoke0" x={lerp(540, i % 2 ? 1400 : -300, out)} y={lerp(1200, 300 + i * 260, out)} s={900} o={(1 - out) * 0.5} rot={i * 60} />
        ))}
    </g>
  );
};
