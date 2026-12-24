import React from "react";
import { SceneProps } from "./types";
import { Cloud, Moon, Sparkle, Stars, camT } from "../ab/parts";
import { LaminPortrait } from "../ab/People";
import { Skyline } from "../ab/City";
import { at, ap, easeInOut, easeOut, kf, pulse } from "../lib";

/** 3 · PÅ SKYEN – "Jeg' allerede på skyen": Lamin stiger op af en kæmpe sky, månen som glorie, byen langt nede. */
export const S03Skyen: React.FC<SceneProps> = ({ t, lt }) => {
  const tAl = at("allerede", 3);
  const tSk = at("skyen", 3);
  const rise = easeOut(lt / 1.1);
  const puff = pulse(t, tSk, 0.35);
  const z = kf(lt, [[0, 1.12], [1.6, 1.0], [2.3, 1.04]]) * (1 + puff * 0.04);
  const cy = kf(lt, [[0, 1250], [1.4, 1000], [2.3, 980]]);
  return (
    <g>
      <defs>
        <linearGradient id="s3sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0a0620" />
          <stop offset="0.4" stopColor="#24195a" />
          <stop offset="0.7" stopColor="#5a2c8a" />
          <stop offset="0.86" stopColor="#c04a90" />
          <stop offset="1" stopColor="#ff9a9a" />
        </linearGradient>
      </defs>
      <g transform={camT(540, cy, z, 0.15)}>
        <rect x={-500} y={-600} width={2100} height={3200} fill="url(#s3sky)" />
        <Stars n={120} seed="s3" w={1600} h={1200} x0={-250} y0={-300} t={t} />
      </g>
      {/* byen langt nede (bag skyhavet) */}
      <g transform={camT(540, cy, z, 0.35)}>
        <g transform="translate(540,1900) scale(0.55) translate(-540,-1080)">
          <Skyline y={1080} t={t} lit={1} id="s3c" turb={false} />
        </g>
        <rect x={-500} y={1780} width={2100} height={200} fill="#ff9ab4" opacity={0.25} filter="url(#b24)" />
      </g>
      <g transform={camT(540, cy, z, 0.5)}>
        <Moon x={640} y={820} r={260} glow={1 + ap(t, tAl, 0.5) * 0.4 + puff * 0.5} />
        <Cloud n="cloud1" x={-60 - lt * 18} y={1250} w={900} o={0.85} />
        <Cloud n="cloud3" x={1150 + lt * 18} y={1230} w={900} o={0.85} flip />
      </g>
      <g transform={camT(540, cy, z, 1)}>
        <Cloud n="cloudT" x={540} y={1640} w={1500} />
        <g transform={`translate(0,${(1 - rise) * 420 - puff * 10})`}>
          <LaminPortrait x={540} y={1010} h={330} id="s3l" rim="#ffc6e0" />
        </g>
        {/* skyen han sidder i (foran kroppen) */}
        <g transform={`translate(540,1720) scale(${1 + puff * 0.06}) translate(-540,-1720)`}>
          <Cloud n="cloudW" x={540} y={1760} w={1700} />
          <Cloud n="cloudW" x={180} y={1820} w={1000} flip />
          <Cloud n="cloudW" x={930} y={1830} w={1000} />
        </g>
        {Array.from({ length: 12 }).map((_, i) => {
          const a = (i / 12) * Math.PI * 2;
          const k = easeOut((t - tSk) / 0.7);
          if (t < tSk) return null;
          return <Sparkle key={i} x={540 + Math.cos(a) * (300 + 380 * k)} y={1500 + Math.sin(a) * (120 + 200 * k)} s={34 * (1 - k * 0.5)} o={(1 - k) * 1.3} rot={i * 15} />;
        })}
      </g>
      {/* små skyer der suser forbi helt foran (dybde) */}
      <g transform={camT(540, cy, z, 1.4)}>
        <Cloud n="cloud0" x={-120 + easeInOut(lt / 2.3) * 300} y={2050} w={900} o={0.9} />
        <Cloud n="cloud2" x={1250 - easeInOut(lt / 2.3) * 300} y={2080} w={900} o={0.9} flip />
      </g>
    </g>
  );
};
