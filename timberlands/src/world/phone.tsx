import React from "react";
import { clamp, rng } from "../lib";
import { Bird } from "./props";

/** Generisk smartphone (ingen mærke) – lokalt 0..440 × 0..900; skærm 20..420 × 20..880 */
export const PW = 440;
export const PH = 900;
export const SX = 20;
export const SY = 20;
export const SW = 400;
export const SH = 860;

/** feed-foto: fugle i wheat-støvler på en snedækket karm (variant v) */
export const BirdPhoto: React.FC<{ v?: number; t?: number; pop?: number; w?: number; id: string }> = ({ v = 0, t = 0, pop = 0, w = 400, id }) => {
  const s = w / 400;
  const r = rng(90 + v);
  const n = [3, 1, 4, 2, 5][v % 5];
  return (
    <g transform={`scale(${s})`}>
      <defs>
        <linearGradient id={`sky${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={["#1c2a4a", "#2a1c3a", "#18304a", "#30243a", "#1c2a4a"][v % 5]} />
          <stop offset="1" stopColor={["#6a7fa8", "#8a6a88", "#5a8aa8", "#a8806a", "#7a8fb8"][v % 5]} />
        </linearGradient>
        <clipPath id={`pc${id}`}>
          <rect width={400} height={400} />
        </clipPath>
      </defs>
      <g clipPath={`url(#pc${id})`}>
        <rect width={400} height={400} fill={`url(#sky${id})`} />
        <circle cx={300 - v * 30} cy={90} r={36} fill="#fff4d8" opacity={0.9} />
        <circle cx={300 - v * 30} cy={90} r={80} fill="#fff4d8" opacity={0.12} />
        {Array.from({ length: 24 }).map((_, i) => (
          <circle key={i} cx={r() * 400} cy={((r() * 400 + t * 40 * (0.5 + r())) % 400)} r={1.5 + r() * 2} fill="#fff" opacity={0.7} />
        ))}
        {/* karm */}
        <rect x={0} y={300} width={400} height={100} fill="#3a2c24" />
        <rect x={0} y={292} width={400} height={16} rx={6} fill="#eef2fa" />
        <g transform={`translate(0,${300}) scale(1,${1})`}>
          {Array.from({ length: n }).map((_, i) => {
            const bx = n === 1 ? 200 : 70 + (i * 260) / Math.max(1, n - 1);
            const sc = n === 1 ? 1.6 : 0.9;
            const bob = Math.sin(t * 5 + i) * 2 + (pop > 0 ? -Math.sin(clamp(pop * 1.4 - i * 0.12) * Math.PI) * 30 : 0);
            return <Bird key={i} x={bx} y={-46 * sc + bob} s={sc} color="#4c5266" flip={i % 2 === 1} boots />;
          })}
        </g>
      </g>
    </g>
  );
};

/** hjerte-sti centreret i 0,0 (ca. 40 bred) */
export const HEART = "M0 14 C-22 0 -22 -16 -10 -18 C-4 -19 0 -14 0 -10 C0 -14 4 -19 10 -18 C22 -16 22 0 0 14 Z";

/** ét opslag i feedet; højde 600 */
export const Post: React.FC<{ y: number; v: number; t: number; likes: string; liked?: number; pop?: number; id: string; text?: string }> = ({ y, v, t, likes, liked = 0, pop = 0, id, text }) => (
  <g transform={`translate(0,${y})`}>
    <circle cx={36} cy={36} r={20} fill="#c9852f" />
    <g transform="translate(36,44) scale(0.32)">
      <Bird x={0} y={0} color="#2a1a0c" />
    </g>
    <text x={66} y={44} fontFamily="SpaceMonoB" fontSize={19} fill="#f2ead8">
      @usl.fuglene
    </text>
    <rect x={300} y={20} width={84} height={32} rx={16} fill="#f2c14e" />
    <text x={342} y={42} textAnchor="middle" fontFamily="Anton" fontSize={18} fill="#1a1008">
      FØLG
    </text>
    <g transform={`translate(0,72)`}>
      <BirdPhoto v={v} t={t} pop={pop} id={id} />
    </g>
    <g transform="translate(36,510)">
      <path d={HEART} transform={`scale(${1 + liked * 0.25})`} fill={liked > 0 ? "#ff4a5a" : "none"} stroke={liked > 0 ? "#ff4a5a" : "#f2ead8"} strokeWidth={3} />
    </g>
    <path d="M74 498 C74 488 108 488 108 500 C108 512 92 514 84 512 L76 520 L78 510 C74 508 74 504 74 498 Z" fill="none" stroke="#f2ead8" strokeWidth={3} />
    <path d="M126 498 L156 508 L126 520 L132 508 Z" fill="none" stroke="#f2ead8" strokeWidth={3} />
    <text x={20} y={560} fontFamily="SpaceMonoB" fontSize={18} fill="#f2ead8">
      {likes} likes
    </text>
    <text x={20} y={586} fontFamily="SpaceMonoB" fontSize={15} fill="#b8ab90">
      {text ?? "drip fra næb til tå"}
    </text>
  </g>
);

/** telefon med læderhandske; children = skærmindhold (lokale skærmkoordinater 0..400 × 0..860) */
export const Phone: React.FC<{ id: string; children?: React.ReactNode; thumb?: number; glare?: number; glow?: number; dim?: number }> = ({ id, children, thumb = 0, glare = -1, glow = 1, dim = 0 }) => (
  <g>
    <defs>
      <clipPath id={`scr${id}`}>
        <rect x={0} y={0} width={SW} height={SH} rx={34} />
      </clipPath>
      <linearGradient id={`glare${id}`} x1="0" y1="0" x2="1" y2="1">
        <stop offset={Math.max(0, glare - 0.1)} stopColor="#fff" stopOpacity="0" />
        <stop offset={clamp(glare)} stopColor="#fff" stopOpacity="0.35" />
        <stop offset={Math.min(1, glare + 0.1)} stopColor="#fff" stopOpacity="0" />
      </linearGradient>
    </defs>
    {/* skærmlys på omgivelserne */}
    <ellipse cx={PW / 2} cy={PH / 2} rx={520} ry={700} fill="url(#gCool)" opacity={0.55 * glow} />
    {/* ærme + håndflade bag telefonen */}
    <path d="M30 600 C10 760 40 980 120 1500 L460 1500 C470 1100 470 820 440 600 Z" fill="#14161c" />
    <path d="M-10 520 C-30 640 -10 800 60 880 L420 900 C470 780 480 640 460 520 Z" fill="#2a1a10" />
    {/* telefon */}
    <rect x={-4} y={-4} width={PW + 8} height={PH + 8} rx={62} fill="#000" opacity={0.6} filter="url(#b8)" />
    <rect x={0} y={0} width={PW} height={PH} rx={58} fill="#0b0c10" />
    <rect x={2} y={2} width={PW - 4} height={PH - 4} rx={56} fill="none" stroke="#3a3e4a" strokeWidth={3} />
    <g transform={`translate(${SX},${SY})`}>
      <g clipPath={`url(#scr${id})`}>
        <rect width={SW} height={SH} fill="#0e0f14" />
        {children}
        {dim > 0 && <rect width={SW} height={SH} fill="#000" opacity={dim} />}
        {glare >= 0 && <rect width={SW} height={SH} fill={`url(#glare${id})`} />}
      </g>
      <rect x={150} y={12} width={100} height={26} rx={13} fill="#000" />
    </g>
    {/* fingre der griber om højre kant */}
    {[0, 1, 2, 3].map((i) => (
      <g key={i} transform={`translate(${PW - 6},${560 + i * 74}) rotate(${-8 + i * 4})`}>
        <rect x={-22} y={-26} width={62} height={52} rx={26} fill="#2a1a10" />
        <rect x={-16} y={-22} width={34} height={10} rx={5} fill="#5a3a22" opacity={0.7} />
        <path d="M-10 18 C4 24 20 24 34 16" stroke="#110a05" strokeWidth={3} fill="none" />
      </g>
    ))}
    {/* tommelfinger (swiper) */}
    <g transform={`translate(${-24 + thumb * 50},${800 - thumb * 190}) rotate(${-62 + thumb * 18})`}>
      <rect x={-30} y={-30} width={150} height={60} rx={30} fill="#2e1d12" />
      <rect x={-20} y={-24} width={120} height={12} rx={6} fill="#6a4628" opacity={0.6} />
      <path d="M86 -26 C104 -24 116 -12 118 0" stroke="#5a3a22" strokeWidth={4} fill="none" />
    </g>
  </g>
);

/** taleboble med kommentar */
export const Bubble: React.FC<{ x: number; y: number; k: number; text: string; flip?: boolean }> = ({ x, y, k, text, flip }) => {
  if (k <= 0 || k >= 1) return null;
  const w = text.length * 15 + 60;
  return (
    <g transform={`translate(${x},${y - k * 30}) scale(${Math.min(1, k * 4)})`} opacity={k > 0.8 ? (1 - k) * 5 : 1}>
      <rect x={flip ? -w : 0} y={-34} width={w} height={68} rx={34} fill="#f2ead8" />
      <path d={flip ? "M-30 30 L-10 56 L-50 30 Z" : "M30 30 L10 56 L50 30 Z"} fill="#f2ead8" />
      <text x={flip ? -w / 2 : w / 2} y={10} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={24} fill="#1a1008">
        {text}
      </text>
    </g>
  );
};
