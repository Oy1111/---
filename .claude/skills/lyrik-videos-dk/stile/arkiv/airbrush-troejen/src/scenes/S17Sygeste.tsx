import React from "react";
import { SceneProps } from "./types";
import { Sparkle, camT } from "../ab/parts";
import { SuvRear } from "../ab/Car";
import { Person } from "../ab/Props";
import { at, clamp, easeOut, kf, lerp, pulse, rnd } from "../lib";

/** 17 · SYGESTE – "Folk har det sygt, når vi kommer, dét' det sygeste": mængden foran klubben; SYGT = alle hopper; KOMMER = bilen ruller op; SYGESTE = eksplosion af glimt og konfetti. */
export const S17Sygeste: React.FC<SceneProps> = ({ t, lt }) => {
  const tS = at("sygt,", 17);
  const tK = at("kommer,", 17);
  const tX = at("sygeste", 17);
  const jump = t > tS - 0.05;
  const arrive = easeOut(clamp((t - tK + 0.3) / 0.7));
  const boom = clamp((t - tX) / 0.9);
  const neon = 0.75 + 0.25 * (Math.sin(t * 23) > -0.7 ? 1 : 0.2);
  const z = kf(lt, [[0, 1.1], [2.85, 1.0]]) * (1 + pulse(t, tX, 0.4) * 0.06);
  return (
    <g>
      <defs>
        <linearGradient id="s17wall" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#120a22" />
          <stop offset="1" stopColor="#2a1440" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="#07040c" />
      <g transform={camT(540, 1150, z, 0.5)}>
        {/* klubfacade */}
        <rect x={-200} y={300} width={1480} height={1300} fill="url(#s17wall)" />
        {Array.from({ length: 12 }).map((_, i) => (
          <line key={i} x1={-200} y1={360 + i * 100} x2={1280} y2={360 + i * 100} stroke="#000" strokeWidth={3} opacity={0.4} />
        ))}
        <rect x={360} y={900} width={360} height={560} fill="#050308" />
        <rect x={360} y={900} width={360} height={560} fill="#ff6fae" opacity={0.12 + pulse(t, tK, 0.6) * 0.4} />
        {/* neon-skilt */}
        <g opacity={neon}>
          <text x={540} y={800} textAnchor="middle" fontFamily="Yellowtail" fontSize={180} fill="none" stroke="#ff6fae" strokeWidth={14} opacity={0.5} filter="url(#b8)">Enzym</text>
          <text x={540} y={800} textAnchor="middle" fontFamily="Yellowtail" fontSize={180} fill="none" stroke="#ffd6ea" strokeWidth={5}>Enzym</text>
        </g>
        {/* rødt reb + søjler */}
        {[260, 820].map((x) => (
          <g key={x}>
            <rect x={x - 8} y={1360} width={16} height={130} fill="#ffd27a" />
            <circle cx={x} cy={1355} r={16} fill="#ffd27a" />
          </g>
        ))}
        <path d="M 260,1380 Q 540,1460 820,1380" stroke="#d8407f" strokeWidth={14} fill="none" />
      </g>
      <g transform={camT(540, 1150, z, 1)}>
        <SuvRear x={540} y={lerp(2300, 1700, arrive)} w={lerp(700, 480, arrive)} brake={arrive > 0.95 ? 1 : 0.3} t={t} id="s17car" />
        {/* mængden */}
        {[
          { y: 1520, s: 40, n: 9, c: "#120a1e" },
          { y: 1660, s: 54, n: 7, c: "#0a0612" },
          { y: 1820, s: 70, n: 6, c: "#050308" },
        ].map((r, ri) =>
          Array.from({ length: r.n }).map((_, i) => {
            const x = (i + 0.5) * (1080 / r.n) + (ri % 2 ? 50 : -20) + (rnd(`c${ri}${i}`) - 0.5) * 50;
            if (ri === 2 && Math.abs(x - 540) < 160 && arrive > 0.3) return null;
            const jy = jump ? -Math.abs(Math.sin((t - tS) * 9 + i * 1.7 + ri)) * (24 + ri * 10) : 0;
            const fl = Math.max(0, Math.sin(t * 6 + i * 2.1 + ri * 4) - 0.9) * 10;
            return (
              <g key={`${ri}-${i}`}>
                {/* løftede arme */}
                {jump && <path d={`M ${x - r.s * 1.2},${r.y + jy + r.s * 1.8} L ${x - r.s * 1.9},${r.y + jy - r.s * 1.6} M ${x + r.s * 1.2},${r.y + jy + r.s * 1.8} L ${x + r.s * 1.9},${r.y + jy - r.s * 1.6}`} stroke={r.c} strokeWidth={r.s * 0.55} strokeLinecap="round" />}
                <Person x={x} y={r.y + jy} s={r.s} fill={r.c} rim={i % 2 ? "#ff8fc8" : "#7cc4ff"} phone={!jump || i % 3 === 0 ? 1 : 0} flash={clamp(fl)} side={i % 2 ? 1 : -1} />
              </g>
            );
          }),
        )}
        {/* SYGESTE: eksplosion */}
        {boom > 0 && boom < 1 && (
          <g>
            <circle cx={540} cy={1000} r={900 * easeOut(boom)} fill="url(#rGlowP)" opacity={(1 - boom) * 0.8} />
            {Array.from({ length: 36 }).map((_, i) => {
              const a = (i / 36) * Math.PI * 2 + rnd("ea" + i) * 0.3;
              const r = 120 + 760 * easeOut(boom) * (0.5 + rnd("er" + i) * 0.6);
              return <Sparkle key={i} x={540 + Math.cos(a) * r} y={1000 + Math.sin(a) * r * 1.2} s={(30 + rnd("es" + i) * 40) * (1 - boom)} o={1.4 * (1 - boom)} rot={i * 13} c={["#fff", "#ffd27a", "#ff8fc8", "#7cc4ff"][i % 4]} />;
            })}
          </g>
        )}
        {/* konfetti */}
        {t > tX &&
          Array.from({ length: 40 }).map((_, i) => {
            const age = t - tX;
            const x = rnd("kx" + i) * 1080 + Math.sin(age * 3 + i) * 40;
            const y = 300 + age * (300 + rnd("ky" + i) * 400) + rnd("k0" + i) * 300;
            return <rect key={i} x={x} y={y} width={16} height={8} fill={["#ff6fae", "#ffd27a", "#7cc4ff", "#c58cff", "#fff"][i % 5]} transform={`rotate(${age * 400 + i * 40} ${x} ${y})`} opacity={0.9} />;
          })}
      </g>
    </g>
  );
};
