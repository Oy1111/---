import React from "react";
import { SceneProps } from "./types";
import { Smoke, Sparkle, camT } from "../ab/parts";
import { LaminPortrait } from "../ab/People";
import { Person } from "../ab/Props";
import { at, clamp, easeInOut, easeOut, kf, lerp, pulse, rnd } from "../lib";

/** 9 · DECOY – "For mange mennesker, lad os lave en decoy": mængden filmer en papfigur af Lamin; de to sniger sig ud ad UDGANG. */
export const S09Decoy: React.FC<SceneProps> = ({ t, lt }) => {
  const tM = at("mennesker", 9);
  const tL = at("lad", 9);
  const tD = at("decoy", 9);
  const wob = t > tD ? Math.sin((t - tD) * 16) * Math.exp(-(t - tD) * 4) * 7 : 0;
  const tag = easeOut(clamp((t - tD) / 0.18));
  const walk = easeInOut(clamp((t - tL) / 1.3));
  const door = easeOut(clamp((t - tL - 0.3) / 0.4));
  const z = kf(lt, [[0, 1.12], [1.2, 1.0], [2.35, 1.04]]);
  const rows = [
    { y: 1560, s: 46, n: 7, c: "#140c22" },
    { y: 1700, s: 58, n: 6, c: "#0c0816" },
    { y: 1860, s: 74, n: 5, c: "#05030a" },
  ];
  return (
    <g>
      <defs>
        <linearGradient id="s9bg" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0a0618" />
          <stop offset="0.5" stopColor="#2a1650" />
          <stop offset="1" stopColor="#120a22" />
        </linearGradient>
      </defs>
      <g transform={camT(540, 1150, z, 0.3)}>
        <rect x={-300} y={-300} width={1680} height={2520} fill="url(#s9bg)" />
        {/* spotlys */}
        {[-1, 1].map((sd) => (
          <polygon key={sd} points={`${540 + sd * 420},150 ${540 + sd * 470},150 ${540 + sd * 60},1500 ${540 - sd * 220},1500`} fill="#ffc6e0" opacity={0.08 + 0.04 * Math.sin(t * 3 + sd)} filter="url(#b14)" />
        ))}
        <Smoke n="smokeV" x={300} y={1100} s={1000} o={0.35} rot={lt * 8} />
        <Smoke n="smokeP" x={800} y={1000} s={900} o={0.28} rot={-lt * 8} />
      </g>
      <g transform={camT(540, 1150, z, 1)}>
        {/* UDGANG-dør til højre */}
        <g transform="translate(930,860)">
          <rect x={-90} y={0} width={180} height={340} fill="#07040c" stroke="#2a2038" strokeWidth={6} />
          <polygon points={`-90,0 ${-90 + 180 * (1 - door * 0.7)},${-door * 20} ${-90 + 180 * (1 - door * 0.7)},${340 + door * 20} -90,340`} fill="#1a1424" />
          {door > 0 && <polygon points={`${-90 + 180 * (1 - door * 0.7)},0 90,0 90,340 ${-90 + 180 * (1 - door * 0.7)},340`} fill="#bff0d8" opacity={0.85 * door} />}
          {door > 0 && <polygon points={`-90,340 90,340 220,560 -200,560`} fill="#bff0d8" opacity={0.2 * door} filter="url(#b14)" />}
          <rect x={-95} y={-90} width={190} height={64} rx={8} fill="#0a3a22" stroke="#3ae09a" strokeWidth={3} />
          <text x={0} y={-44} textAnchor="middle" fontFamily="Anton" fontSize={40} fill="#8affc8" letterSpacing={3}>UDGANG</text>
          <rect x={-95} y={-90} width={190} height={64} rx={8} fill="#3ae09a" opacity={0.25} filter="url(#b14)" />
        </g>
        {/* papfiguren */}
        <g transform={`translate(0,130) translate(470,1420) rotate(${wob}) scale(0.92) translate(-470,-1420)`}>
          {/* papfigurens tykkelse + støttefod */}
          <rect x={262} y={652} width={440} height={790} rx={20} fill="#6a4426" />
          <polygon points="560,1430 640,1430 600,1250" fill="#8a5a3a" />
          <rect x={250} y={640} width={440} height={790} rx={20} fill="#c8955e" />
          <rect x={262} y={652} width={416} height={766} rx={14} fill="#1d1645" />
          <g clipPath="url(#s9clip)">
            <LaminPortrait x={470} y={880} h={300} id="s9l" rim="#ff9ccc" />
          </g>
          <clipPath id="s9clip">
            <rect x={262} y={652} width={416} height={766} rx={14} />
          </clipPath>
          <rect x={250} y={640} width={440} height={790} rx={20} fill="none" stroke="#e8b47a" strokeWidth={4} opacity={0.7} />
          {/* DECOY-mærkat */}
          {tag > 0 && (
            <g transform={`translate(470,${1180}) rotate(-9) scale(${1.8 - 0.8 * tag})`} opacity={tag}>
              <rect x={-170} y={-55} width={340} height={110} rx={14} fill="#ff4f8a" stroke="#fff" strokeWidth={8} />
              <text x={0} y={30} textAnchor="middle" fontFamily="Bagel" fontSize={84} fill="#fff">DECOY</text>
            </g>
          )}
        </g>
        {/* de to der sniger sig ud */}
        {walk > 0 && walk < 1 && (
          <g opacity={1 - clamp((walk - 0.85) / 0.15)}>
            <Person x={lerp(720, 905, walk)} y={1040 + Math.abs(Math.sin(walk * 18)) * -6} s={40} fill="#06040a" rim="#7cc4ff" />
            <Person x={lerp(660, 868, walk)} y={1056 + Math.abs(Math.sin(walk * 18 + 1)) * -6} s={35} fill="#06040a" rim="#ff6fae" />
          </g>
        )}
        {/* publikum med telefoner */}
        {rows.map((r, ri) =>
          Array.from({ length: r.n }).map((_, i) => {
            const x = (i + 0.5) * (1080 / r.n) + (ri % 2 ? 40 : -30) + (rnd(`p${ri}${i}`) - 0.5) * 40;
            const pop = easeOut(clamp((t - tM + 0.15 - (i * 0.03 + ri * 0.05)) / 0.25));
            const fl = Math.max(0, Math.sin(t * 7 + i * 3 + ri * 5) - 0.92) * 12;
            return <Person key={`${ri}-${i}`} x={x} y={r.y + (1 - pop) * 180} s={r.s} fill={r.c} phone={pop} flash={clamp(fl)} side={i % 2 ? 1 : -1} rim={ri === 0 ? "#c58cff" : "#ff8fc8"} />;
          }),
        )}
        {pulse(t, tD, 0.4) > 0 &&
          Array.from({ length: 8 }).map((_, i) => <Sparkle key={i} x={470 + Math.cos(i) * 260} y={1300 + Math.sin(i * 1.7) * 200} s={40 * pulse(t, tD, 0.5)} rot={i * 20} />)}
      </g>
    </g>
  );
};
