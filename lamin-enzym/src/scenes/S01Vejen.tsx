import React from "react";
import { SceneProps } from "./types";
import { Cloud, Moon, Stars, Smoke, camT } from "../ab/parts";
import { Skyline } from "../ab/City";
import { SuvRear } from "../ab/Car";
import { AirbrushGun } from "../ab/Gun";
import { at, ap, clamp, easeOut, kf, lerp, pulse } from "../lib";

const VX = 540;
const VY = 1080; // forsvindingspunkt / horisont

/** 1 · VEJEN – "Kører tilbage ind til byen" */
export const S01Vejen: React.FC<SceneProps> = ({ t, lt }) => {
  const tKor = at("Kører", 0);
  const tBy = at("byen", 0);
  const z = kf(lt, [[0, 1.0], [1.5, 1.06], [2.6, 1.2]]);
  const cy = kf(lt, [[0, 1080], [2.6, 1040]]);
  const brake = pulse(t, tKor, 0.6) * 0.8 + 0.2;
  const lit = clamp((t - tBy + 0.1) / 0.5);
  // sprøjte-intro: billedet sprøjtes frem fra bilen og ud
  const rv = easeOut((lt + 0.25) / 1.0);
  const R = 140 + rv * 2300;
  const gun = 1 - clamp((lt - 0.7) / 0.6);
  const road = lt * 2.4; // vej-fart
  return (
    <g>
      <defs>
        <linearGradient id="s1sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0b0720" />
          <stop offset="0.3" stopColor="#1d1645" />
          <stop offset="0.48" stopColor="#4a2a7a" />
          <stop offset="0.56" stopColor="#a63a8a" />
          <stop offset="0.6" stopColor="#ff7aa0" />
          <stop offset="0.63" stopColor="#ffb98a" />
          <stop offset="0.66" stopColor="#2a1a44" />
          <stop offset="1" stopColor="#0c0816" />
        </linearGradient>
        <linearGradient id="s1road" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#5a2e6e" />
          <stop offset="0.25" stopColor="#24163a" />
          <stop offset="1" stopColor="#0b0812" />
        </linearGradient>
        <linearGradient id="s1ground" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#6a2f72" />
          <stop offset="0.12" stopColor="#2a173f" />
          <stop offset="0.5" stopColor="#130c22" />
          <stop offset="1" stopColor="#09060f" />
        </linearGradient>
        <radialGradient id="s1spray" gradientUnits="userSpaceOnUse" cx={540} cy={1500} r={R}>
          <stop offset="0" stopColor="#fff" />
          <stop offset="0.82" stopColor="#fff" />
          <stop offset="1" stopColor="#fff" stopOpacity="0" />
        </radialGradient>
        <mask id="s1m" maskUnits="userSpaceOnUse" x={-2000} y={-2000} width={5000} height={6000}>
          <rect x={-2000} y={-2000} width={5000} height={6000} fill={rv >= 1 ? "#fff" : "url(#s1spray)"} />
        </mask>
      </defs>
      <g mask="url(#s1m)">
        {/* himmel (skærm-rum, svag parallakse) */}
        <g transform={camT(540, cy, z, 0.15)}>
          <rect x={-400} y={-400} width={1880} height={2800} fill="url(#s1sky)" />
          <Stars n={70} seed="s1" w={1300} h={700} x0={-110} y0={-40} t={t} />
        </g>
        <g transform={camT(540, cy, z, 0.3)}>
          <Moon x={540} y={760} r={175} glow={1 + pulse(t, tBy, 0.5) * 0.6} />
        </g>
        <g transform={camT(540, cy, z, 0.45)}>
          <Cloud n="cloudL" x={540 + lt * 8} y={700} w={1900} o={0.75} />
          <Cloud n="cloudT" x={70 - lt * 6} y={1080} w={900} o={0.95} />
          <Cloud n="cloud2" x={1040 + lt * 6} y={1075} w={820} o={0.95} flip />
          <Cloud n="cloudL" x={560} y={1090} w={2100} o={0.9} />
        </g>
        <g transform={camT(540, cy, z, 0.65)}>
          <Skyline y={VY} t={t} lit={lit} id="s1" />
          <rect x={-300} y={VY - 40} width={1700} height={60} fill="#ff9ec0" opacity={0.18} filter="url(#b14)" />
        </g>
        {/* vej i perspektiv */}
        <g transform={camT(540, cy, z, 1)}>
          {/* terræn: mørke marker med pink dis mod horisonten */}
          <rect x={-1200} y={VY - 4} width={3480} height={1400} fill="url(#s1ground)" />
          {Array.from({ length: 9 }).map((_, i) => (
            <line key={i} x1={-1200} y1={VY + 8 + i * i * 9} x2={2280} y2={VY + 8 + i * i * 9} stroke="#ff9ec0" strokeWidth={1 + i * 0.6} opacity={0.08} />
          ))}
          <rect x={-1200} y={VY - 30} width={3480} height={90} fill="#ff8fb8" opacity={0.3} filter="url(#b24)" />
          <polygon points={`${VX - 30},${VY} ${VX + 30},${VY} ${VX + 1500},2100 ${VX - 1500},2100`} fill="url(#s1road)" />
          {/* månens spejling i asfalten */}
          <ellipse cx={540} cy={1290} rx={140} ry={260} fill="#ffb3d1" opacity={0.16} filter="url(#b24)" />
          {/* kantlinjer */}
          <line x1={VX - 24} y1={VY} x2={VX - 1180} y2={2100} stroke="#ffd1e4" strokeWidth={6} opacity={0.35} />
          <line x1={VX + 24} y1={VY} x2={VX + 1180} y2={2100} stroke="#ffd1e4" strokeWidth={6} opacity={0.35} />
          {/* midterstriber der strømmer mod os */}
          {[-1, 1].map((lane) =>
            Array.from({ length: 10 }).map((_, i) => {
              const u = (i + (road % 1)) / 10; // 0..1 fjern→nær
              const s0 = u ** 2.2;
              const s1 = Math.min(1, (u + 0.035) ** 2.2);
              const y0 = VY + (2100 - VY) * s0;
              const y1 = VY + (2100 - VY) * s1;
              const x0 = VX + lane * 390 * s0;
              const x1 = VX + lane * 390 * s1;
              const wd = 2 + 22 * s0;
              return <line key={`${lane}-${i}`} x1={x0} y1={y0} x2={x1} y2={y1} stroke="#fff3f8" strokeWidth={wd} opacity={0.75} strokeLinecap="round" />;
            }),
          )}
          {/* gadelygter langs vejen */}
          {[-1, 1].map((sd) =>
            Array.from({ length: 7 }).map((_, i) => {
              const u = (i + ((road * 0.5) % 1)) / 7;
              const s = u ** 2.4;
              if (s > 0.9) return null;
              const bx = VX + sd * (110 + 1300 * s);
              const by = VY + (2100 - VY) * s;
              const hh = 40 + 1000 * s;
              return (
                <g key={`${sd}-${i}`} opacity={clamp(s * 10)}>
                  <line x1={bx} y1={by} x2={bx} y2={by - hh} stroke="#1a1228" strokeWidth={2 + 14 * s} />
                  <line x1={bx} y1={by - hh} x2={bx - sd * 120 * s} y2={by - hh - 20 * s} stroke="#1a1228" strokeWidth={2 + 10 * s} />
                  <circle cx={bx - sd * 120 * s} cy={by - hh - 14 * s} r={40 + 260 * s} fill="url(#rGlowA)" opacity={0.55} />
                  <circle cx={bx - sd * 120 * s} cy={by - hh - 14 * s} r={3 + 16 * s} fill="#fff3dc" />
                </g>
              );
            }),
          )}
          {/* udstødnings-røg (røgskyerne starter her) */}
          {[0, 1, 2, 3, 4, 5].map((i) => {
            const k = (lt * 0.7 + i / 6) % 1;
            return <Smoke key={i} n={i % 2 ? "smoke0" : "smoke1"} x={540 + (i % 2 ? 1 : -1) * (150 + k * 160)} y={1640 - k * 260} s={200 + k * 520} o={(1 - k) * 0.35} rot={i * 50 + lt * 20} />;
          })}
          <SuvRear x={540} y={1700 + Math.sin(lt * 9) * 2} w={560} brake={brake} t={t} id="s1car" />
        </g>
      </g>
      {/* airbrush-pistolen der maler billedet frem */}
      {gun > 0 && (
        <g opacity={gun} transform={`translate(${lerp(0, 360, easeOut((lt - 0.7) / 0.6))},${lerp(0, -260, easeOut((lt - 0.7) / 0.6))})`}>
          <AirbrushGun x={lerp(760, 680, clamp(lt / 0.9))} y={lerp(1150, 1260, clamp(lt / 0.9))} rot={160} s={1.6} spray={clamp(1 - lt / 0.9) * 0.9 + 0.1} t={t} />
        </g>
      )}
      {ap(t, tBy, 0.2) > 0 && <rect x={0} y={0} width={1080} height={1920} fill="#ffd0e4" opacity={pulse(t, tBy, 0.25) * 0.12} />}
    </g>
  );
};
