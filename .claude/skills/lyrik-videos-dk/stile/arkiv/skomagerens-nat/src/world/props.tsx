import React from "react";
import { clamp, rng } from "../lib";

/** grøn emalje-pendel med pære; on 0..1, swing i grader */
export const Lamp: React.FC<{ x: number; y: number; s?: number; on?: number; swing?: number; cord?: number }> = ({ x, y, s = 1, on = 1, swing = 0, cord = 900 }) => (
  <g transform={`translate(${x},${y}) rotate(${swing}) scale(${s})`}>
    <defs>
      <linearGradient id="lampShade" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#0e2a1f" />
        <stop offset="0.35" stopColor="#2f6a4c" />
        <stop offset="0.55" stopColor="#4f8f6a" />
        <stop offset="1" stopColor="#0b2018" />
      </linearGradient>
      <radialGradient id="lampIn" cx="0.5" cy="0" r="1">
        <stop offset="0" stopColor="#fff6d8" />
        <stop offset="0.5" stopColor="#ffd690" />
        <stop offset="1" stopColor="#c98a3a" />
      </radialGradient>
    </defs>
    <line x1={0} y1={-cord} x2={0} y2={-60} stroke="#120a06" strokeWidth={5} />
    <rect x={-14} y={-74} width={28} height={30} rx={6} fill="#2a2018" />
    <rect x={-10} y={-72} width={6} height={26} fill="#6a5a48" opacity={0.6} />
    {/* skærm */}
    <path d="M-30 -48 C-34 -20 -110 10 -150 50 L150 50 C110 10 34 -20 30 -48 Z" fill="url(#lampShade)" />
    <path d="M-150 50 L150 50 C140 60 -140 60 -150 50 Z" fill="#e8e2c8" />
    {/* indersiden + pære */}
    <ellipse cx={0} cy={52} rx={146} ry={16} fill="url(#lampIn)" opacity={0.25 + 0.75 * on} />
    <ellipse cx={0} cy={60} rx={34} ry={22} fill="#fff8e0" opacity={on} />
    <ellipse cx={0} cy={56} rx={160 * on} ry={60 * on} fill="url(#gGlow)" opacity={0.85 * on} style={{ mixBlendMode: "screen" }} />
    <path d="M-20 -40 C-40 -10 -90 16 -120 42" stroke="#9fd0b0" strokeOpacity={0.35} strokeWidth={6} fill="none" strokeLinecap="round" />
  </g>
);

/** skomagerhammer (rundt hoved, træskaft) */
export const Hammer: React.FC<{ x: number; y: number; r?: number; s?: number }> = ({ x, y, r = 0, s = 1 }) => (
  <g transform={`translate(${x},${y}) rotate(${r}) scale(${s})`}>
    <defs>
      <linearGradient id="hamWood" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#d9a466" />
        <stop offset="0.5" stopColor="#a86a32" />
        <stop offset="1" stopColor="#5a3416" />
      </linearGradient>
      <linearGradient id="hamIron" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#c9ccd2" />
        <stop offset="0.35" stopColor="#6c7078" />
        <stop offset="1" stopColor="#24262b" />
      </linearGradient>
    </defs>
    <path d="M0 -12 L250 -16 C262 -16 268 -8 268 0 C268 8 262 16 250 16 L0 12 Z" fill="url(#hamWood)" />
    <path d="M10 -8 L240 -11" stroke="#fff0d0" strokeOpacity={0.35} strokeWidth={3} />
    <rect x={-36} y={-40} width={56} height={80} rx={8} fill="url(#hamIron)" />
    <ellipse cx={-36} cy={0} rx={12} ry={40} fill="#8a8e96" />
    <ellipse cx={-38} cy={-12} rx={4} ry={14} fill="#f2f4f8" opacity={0.7} />
    <path d="M20 -36 C60 -40 80 -30 92 -18 L20 -14 Z" fill="#3a3c42" />
  </g>
);

/** trådrulle */
export const Spool: React.FC<{ x: number; y: number; s?: number; color?: string }> = ({ x, y, s = 1, color = "#e8b23a" }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    <ellipse cx={0} cy={80} rx={70} ry={20} fill="#000" opacity={0.45} filter="url(#b5)" />
    <rect x={-56} y={-70} width={112} height={140} fill="#6a4426" />
    <rect x={-44} y={-60} width={88} height={120} fill={color} />
    {Array.from({ length: 14 }).map((_, i) => (
      <line key={i} x1={-44} y1={-56 + i * 8.6} x2={44} y2={-52 + i * 8.6} stroke="#000" strokeOpacity={0.16} strokeWidth={2} />
    ))}
    <rect x={-44} y={-60} width={30} height={120} fill="#fff" opacity={0.22} />
    <ellipse cx={0} cy={-70} rx={62} ry={16} fill="#8a5a32" />
    <ellipse cx={0} cy={-70} rx={14} ry={4} fill="#2a180c" />
    <ellipse cx={0} cy={70} rx={62} ry={16} fill="#5a3418" />
  </g>
);

/** søm / nitter strøet ud */
export const Nails: React.FC<{ x: number; y: number; n?: number; seed?: number; w?: number; jump?: number }> = ({ x, y, n = 14, seed = 2, w = 240, jump = 0 }) => {
  const r = rng(seed);
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const px = x + r() * w,
          py = y + r() * 60,
          a = r() * 180,
          L = 18 + r() * 14;
        const jy = -jump * (20 + r() * 60);
        const ja = jump * (r() - 0.5) * 140;
        return (
          <g key={i} transform={`translate(${px},${py + jy}) rotate(${a + ja})`}>
            <line x1={0} y1={0} x2={L} y2={0} stroke="#5c5a58" strokeWidth={3} strokeLinecap="round" />
            <line x1={0} y1={-1} x2={L} y2={-1} stroke="#d8d4cc" strokeWidth={1} opacity={0.7} />
            <circle cx={0} cy={0} r={4} fill="#8a8680" />
          </g>
        );
      })}
    </g>
  );
};

/** dåse med voks og pensel */
export const WaxTin: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    <ellipse cx={0} cy={58} rx={92} ry={20} fill="#000" opacity={0.5} filter="url(#b5)" />
    <path d="M-80 0 L-80 50 C-80 64 80 64 80 50 L80 0 Z" fill="#8a6a40" />
    <path d="M-80 0 L-80 50 C-80 64 -30 64 -30 50 L-30 0 Z" fill="#fff" opacity={0.15} />
    <rect x={-80} y={14} width={160} height={26} fill="#2a4a3a" />
    <text x={0} y={34} textAnchor="middle" fontFamily="Anton" fontSize={18} fill="#f2c14e" letterSpacing={3}>
      LÆDERVOKS
    </text>
    <ellipse cx={0} cy={0} rx={80} ry={18} fill="#b48a52" />
    <ellipse cx={0} cy={2} rx={70} ry={14} fill="#c28a3a" />
    <ellipse cx={-20} cy={-2} rx={30} ry={5} fill="#ffe2a0" opacity={0.6} />
    {/* pensel */}
    <g transform="translate(30,-4) rotate(-38)">
      <rect x={0} y={-8} width={150} height={16} rx={7} fill="#4a2a14" />
      <rect x={-34} y={-12} width={36} height={24} rx={3} fill="#c9a35a" />
      <path d="M-34 -12 L-70 -16 L-70 16 L-34 12 Z" fill="#2a1a0c" />
    </g>
  </g>
);

/** træ-læst (fodform) */
export const Last: React.FC<{ x: number; y: number; s?: number; flip?: boolean }> = ({ x, y, s = 1, flip }) => (
  <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>
    <path d="M0 0 C-10 -40 0 -110 30 -130 C60 -140 90 -120 96 -90 C110 -60 180 -44 220 -30 C250 -18 252 8 230 14 L20 14 C6 14 2 8 0 0 Z" fill="#b07a44" />
    <path d="M30 -124 C56 -132 80 -118 88 -96" stroke="#f2cf98" strokeOpacity={0.5} strokeWidth={5} fill="none" />
    <path d="M10 10 L230 10" stroke="#000" strokeOpacity={0.35} strokeWidth={6} />
    <circle cx={60} cy={-100} r={6} fill="#3a2414" />
  </g>
);

/** ophængt læderhud */
export const Hide: React.FC<{ x: number; y: number; s?: number; t?: number; tint?: string }> = ({ x, y, s = 1, t = 0, tint = "#8a4a1e" }) => (
  <g transform={`translate(${x},${y}) rotate(${Math.sin(t * 0.8) * 1.2}) scale(${s})`}>
    <line x1={0} y1={-40} x2={0} y2={0} stroke="#2a1a10" strokeWidth={4} />
    <circle cx={0} cy={0} r={8} fill="#6a6058" />
    <path d="M-120 10 C-60 0 60 0 120 10 C130 120 150 240 110 360 C90 420 40 440 0 430 C-50 440 -110 410 -120 330 C-150 220 -140 110 -120 10 Z" fill="url(#tHide)" />
    <path d="M-120 10 C-60 0 60 0 120 10 C130 120 150 240 110 360 C90 420 40 440 0 430 C-50 440 -110 410 -120 330 C-150 220 -140 110 -120 10 Z" fill={tint} opacity={0.45} />
    <path d="M-100 30 C-110 140 -100 260 -60 380" stroke="#fff" strokeOpacity={0.12} strokeWidth={18} fill="none" />
  </g>
);

/** værktøjsplade med silhuetter af værktøj */
export const Pegboard: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => {
  const holes = [];
  for (let i = 30; i < w; i += 46) for (let j = 30; j < h; j += 46) holes.push([i, j]);
  return (
    <g transform={`translate(${x},${y})`}>
      <rect width={w} height={h} fill="#5a3e26" />
      <rect width={w} height={h} fill="url(#tPanel)" opacity={0.35} />
      {holes.map(([i, j], k) => (
        <circle key={k} cx={i} cy={j} r={4} fill="#1e140c" opacity={0.7} />
      ))}
      {/* værktøj */}
      <g fill="#2a2420">
        <g transform="translate(70,70)">
          <rect x={-8} y={0} width={16} height={180} rx={6} fill="#7a4a24" />
          <rect x={-30} y={-10} width={60} height={30} rx={6} fill="#4a4c52" />
        </g>
        <g transform="translate(170,60)">
          <path d="M-6 0 L6 0 L4 160 L-4 160 Z" fill="#9aa0a8" />
          <rect x={-12} y={150} width={24} height={80} rx={8} fill="#5a3418" />
        </g>
        <g transform="translate(250,70) rotate(8)">
          <path d="M0 0 C30 0 40 40 20 70 L14 190 L-14 190 L-20 70 C-40 40 -30 0 0 0 Z" fill="#6c7078" />
        </g>
        <g transform="translate(340,60)">
          <path d="M-20 0 L20 0 L6 150 L-6 150 Z" fill="#8a8e96" />
          <rect x={-14} y={140} width={28} height={70} rx={6} fill="#3a2414" />
        </g>
        <g transform="translate(430,80)">
          <circle cx={0} cy={0} r={34} fill="none" stroke="#c9a35a" strokeWidth={10} />
          <circle cx={0} cy={0} r={16} fill="#2a1a10" />
        </g>
        <g transform="translate(520,60)">
          <rect x={-40} y={0} width={80} height={14} rx={4} fill="#9aa0a8" />
          <rect x={-6} y={10} width={12} height={150} fill="#7a4a24" />
        </g>
      </g>
    </g>
  );
};

/** kasseapparat i messing */
export const Register: React.FC<{ x: number; y: number; s?: number; drawer?: number; display?: string; flip?: number; t?: number }> = ({ x, y, s = 1, drawer = 0, display = "0,00", flip = 0 }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    <defs>
      <linearGradient id="brass" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#f6d88a" />
        <stop offset="0.3" stopColor="#c99a3a" />
        <stop offset="0.6" stopColor="#8a6420" />
        <stop offset="1" stopColor="#e8c66a" />
      </linearGradient>
      <linearGradient id="brassV" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#ffe9a8" />
        <stop offset="0.5" stopColor="#b8862e" />
        <stop offset="1" stopColor="#5a3e10" />
      </linearGradient>
    </defs>
    <ellipse cx={0} cy={250} rx={330} ry={40} fill="#000" opacity={0.6} filter="url(#b12)" />
    {/* skuffe */}
    <g transform={`translate(0,${drawer * 70})`}>
      <rect x={-290} y={170} width={580} height={90} rx={8} fill="#5a3a18" />
      <rect x={-290} y={170} width={580} height={90} rx={8} fill="url(#tPanel)" opacity={0.6} />
      <rect x={-40} y={200} width={80} height={16} rx={6} fill="url(#brass)" />
      {drawer > 0.1 && (
        <g>
          {[0, 1, 2, 3, 4].map((i) => (
            <g key={i} transform={`translate(${-230 + i * 110},${170 - drawer * 30 - (i % 2) * 8}) rotate(${(i - 2) * 4})`}>
              <rect x={-44} y={-26} width={88} height={52} rx={3} fill="#cfd8b0" stroke="#7a8a5a" strokeWidth={2} />
              <ellipse cx={0} cy={0} rx={14} ry={18} fill="none" stroke="#7a8a5a" strokeWidth={2} />
              <text x={-34} y={-10} fontFamily="Anton" fontSize={14} fill="#5a6a3a">
                1000
              </text>
            </g>
          ))}
        </g>
      )}
    </g>
    {/* krop */}
    <path d="M-260 170 L-230 -60 L230 -60 L260 170 Z" fill="url(#brassV)" />
    <path d="M-230 -60 L230 -60 L240 0 L-240 0 Z" fill="#fff" opacity={0.12} />
    {/* tangenter */}
    {Array.from({ length: 3 }).map((_, r) =>
      Array.from({ length: 7 }).map((_, c) => (
        <g key={`${r}-${c}`} transform={`translate(${-180 + c * 60 + r * 6},${40 + r * 40})`}>
          <ellipse cx={0} cy={6} rx={22} ry={12} fill="#2a1a08" />
          <ellipse cx={0} cy={0} rx={22} ry={12} fill="#f2ead8" />
          <text x={0} y={5} textAnchor="middle" fontFamily="Anton" fontSize={13} fill="#3a2a18">
            {(r * 7 + c + 1) % 10}
          </text>
        </g>
      )),
    )}
    {/* top med display */}
    <path d="M-200 -60 L-170 -230 L170 -230 L200 -60 Z" fill="url(#brass)" />
    <path d="M-170 -230 L170 -230 L180 -180 L-180 -180 Z" fill="#fff" opacity={0.15} />
    {[-140, -70, 0, 70, 140].map((xx, i) => (
      <path key={i} d={`M${xx - 18} -80 C${xx - 30} -140 ${xx + 30} -140 ${xx + 18} -80`} fill="none" stroke="#6a4a18" strokeWidth={4} opacity={0.6} />
    ))}
    <rect x={-150} y={-330} width={300} height={110} rx={10} fill="url(#brass)" />
    <rect x={-130} y={-316} width={260} height={82} rx={6} fill="#1a120a" />
    <g transform={`translate(0,-275) scale(1,${1 - Math.sin(flip * Math.PI) * 0.9})`}>
      <text x={0} y={22} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={58} fill="#ffd36a" filter="url(#glow)">
        {display}
      </text>
    </g>
  </g>
);

/** indkøbspose (generisk, ingen logo) */
export const Bag: React.FC<{ x: number; y: number; s?: number; color?: string; label?: string; r?: number }> = ({ x, y, s = 1, color = "#1a1a1a", label, r = 0 }) => (
  <g transform={`translate(${x},${y}) rotate(${r}) scale(${s})`}>
    <ellipse cx={0} cy={6} rx={120} ry={18} fill="#000" opacity={0.45} filter="url(#b5)" />
    <path d="M-50 -250 C-50 -330 50 -330 50 -250" fill="none" stroke="#c9a35a" strokeWidth={10} />
    <path d="M-100 -250 L100 -250 L110 0 L-110 0 Z" fill={color} />
    <path d="M-100 -250 L-40 -250 L-46 0 L-110 0 Z" fill="#fff" opacity={0.1} />
    <path d="M60 -250 L100 -250 L110 0 L70 0 Z" fill="#000" opacity={0.25} />
    {label && (
      <text x={0} y={-110} textAnchor="middle" fontFamily="Anton" fontSize={44} fill="#e8c66a" letterSpacing={6}>
        {label}
      </text>
    )}
  </g>
);

/** fugl (due/krage) i silhuet; flap 0..1, sidder eller flyver */
/** lille wheat-støvle til fuglefødder (lokalt: hæl ved 0,0) */
const TinyBoot: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x},${y})`}>
    <path d="M-7 -14 L5 -14 L6 -4 C12 -3 17 0 17 5 L17 8 L-8 8 Z" fill="#c9852f" />
    <path d="M-7 -14 L5 -14 L5 -10 L-7 -10 Z" fill="#6e3c12" />
    <rect x={-9} y={7} width={27} height={4} rx={1.5} fill="#3a2410" />
    <rect x={-6} y={-8} width={9} height={2} fill="#f0b866" />
  </g>
);
export const Bird: React.FC<{ x: number; y: number; s?: number; flap?: number; fly?: boolean; flip?: boolean; color?: string; boots?: boolean }> = ({ x, y, s = 1, flap = 0, fly, flip, color = "#0c0f18", boots }) => {
  const w = Math.sin(flap * Math.PI * 2);
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`} fill={color}>
      {fly ? (
        <g>
          <path d={`M-10 0 C-40 ${-30 * w - 10} -80 ${-50 * w - 10} -110 ${-40 * w}`} stroke={color} strokeWidth={14} fill="none" strokeLinecap="round" />
          <path d={`M10 0 C40 ${-30 * w - 10} 80 ${-50 * w - 10} 110 ${-40 * w}`} stroke={color} strokeWidth={14} fill="none" strokeLinecap="round" />
          <ellipse cx={0} cy={4} rx={34} ry={14} />
          <circle cx={30} cy={-2} r={11} />
          <path d="M40 -2 L52 2 L40 6 Z" fill="#c9a35a" />
          <path d="M-30 4 L-56 -6 L-56 16 Z" />
          {boots && (
            <g>
              <line x1={-4} y1={14} x2={-8} y2={30} stroke={color} strokeWidth={4} />
              <line x1={8} y1={14} x2={8} y2={30} stroke={color} strokeWidth={4} />
              <TinyBoot x={-8} y={38} />
              <TinyBoot x={8} y={40} />
            </g>
          )}
        </g>
      ) : (
        <g>
          <ellipse cx={0} cy={0} rx={44} ry={30} />
          <circle cx={36} cy={-30} r={18} />
          <path d="M52 -32 L68 -27 L52 -22 Z" fill="#c9a35a" />
          <path d="M-40 0 L-80 24 L-36 20 Z" />
          <path d="M-20 -10 C0 -26 20 -20 30 -6" stroke="#2a3040" strokeWidth={4} fill="none" />
          <circle cx={40} cy={-33} r={3} fill="#ffd36a" />
          <line x1={-6} y1={28} x2={-10} y2={44} stroke={color} strokeWidth={4} />
          <line x1={10} y1={28} x2={12} y2={44} stroke={color} strokeWidth={4} />
          {boots && (
            <g>
              <TinyBoot x={-10} y={46} />
              <TinyBoot x={12} y={46} />
            </g>
          )}
        </g>
      )}
    </g>
  );
};

/** fjer der daler */
export const Feathers: React.FC<{ t: number; t0: number; x: number; y: number; n?: number; seed?: number; color?: string; spread?: number }> = ({ t, t0, x, y, n = 10, seed = 7, color = "#e6b86c", spread = 500 }) => {
  const d = t - t0;
  if (d < 0) return null;
  const r = rng(seed);
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const vx = (r() - 0.5) * spread;
        const vy = -200 - r() * 300;
        const px = x + vx * (1 - Math.exp(-d * 2)) + Math.sin(d * 3 + i) * 30;
        const py = y + vy * (1 - Math.exp(-d * 2.5)) + d * 120;
        const a = Math.sin(d * 2.4 + i) * 50 + i * 30;
        return (
          <g key={i} transform={`translate(${px},${py}) rotate(${a})`} opacity={clamp(2.5 - d * 0.6)}>
            <path d="M0 -30 C14 -20 14 20 0 30 C-14 20 -14 -20 0 -30 Z" fill={color} />
            <line x1={0} y1={-30} x2={0} y2={36} stroke="#5a3214" strokeWidth={2} />
          </g>
        );
      })}
    </g>
  );
};

/** forfra-støvle (wheat) til figurer */
export const FrontBoot: React.FC<{ x: number; y: number; s?: number; flip?: boolean }> = ({ x, y, s = 1, flip }) => (
  <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>
    <path d="M-40 -110 L40 -110 L46 -30 C60 -20 70 0 66 18 L-66 18 C-70 0 -56 -20 -46 -30 Z" fill="#c9852f" />
    <path d="M-40 -110 L40 -110 L42 -92 L-42 -92 Z" fill="#5b351d" />
    <path d="M-10 -92 L10 -92 L12 -30 L-12 -30 Z" fill="#a86a2a" />
    {[-80, -64, -48].map((yy) => (
      <line key={yy} x1={-14} y1={yy} x2={14} y2={yy + 6} stroke="#e8c070" strokeWidth={4} />
    ))}
    <path d="M-66 18 L66 18 L68 34 L-68 34 Z" fill="#2e1a0c" />
    <path d="M-40 -100 C-44 -60 -40 -30 -46 -28" stroke="#f0c070" strokeOpacity={0.5} strokeWidth={5} fill="none" />
  </g>
);

/** person i dynejakke (silhuet med kantlys); skala 1 ≈ 900 px høj, fødder ved y */
export const Person: React.FC<{
  x: number;
  y: number;
  s?: number;
  hat?: "beanie" | "hood" | "cap";
  jacket?: string;
  rim?: string;
  rim2?: string;
  bagL?: React.ReactNode;
  bagR?: React.ReactNode;
  step?: number; // -1..1 vægtskifte
  look?: number; // hovedets drejning
  armUp?: number;
  t?: number;
}> = ({ x, y, s = 1, hat = "beanie", jacket = "#15161c", rim = "#ffb85c", rim2 = "#7fa6ff", bagL, bagR, step = 0, look = 0, armUp = 0 }) => {
  const sh = step * 8;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <ellipse cx={0} cy={6} rx={170} ry={22} fill="#000" opacity={0.5} filter="url(#b8)" />
      {/* ben */}
      <path d={`M-92 -470 L-8 -470 L-22 -110 L-86 -110 Z`} fill="#0d0e12" transform={`translate(0,${Math.max(0, sh)})`} />
      <path d={`M8 -470 L92 -470 L86 -110 L22 -110 Z`} fill="#101116" transform={`translate(0,${Math.max(0, -sh)})`} />
      <path d="M-90 -300 L-70 -300 L-72 -200 L-92 -200 Z" fill="#1c1e26" />
      <FrontBoot x={-56} y={-18 + Math.max(0, sh)} s={0.95} />
      <FrontBoot x={56} y={-18 + Math.max(0, -sh)} s={0.95} flip />
      {/* arme */}
      <g transform={`rotate(${-armUp * 40},-150,-720)`}>
        <path d="M-150 -740 C-200 -700 -210 -560 -200 -440 C-196 -400 -150 -400 -146 -440 C-140 -540 -130 -640 -110 -700 Z" fill={jacket} />
        {[-660, -600, -540].map((yy) => (
          <path key={yy} d={`M-200 ${yy} C-180 ${yy + 8} -150 ${yy + 8} -128 ${yy}`} stroke="#000" strokeOpacity={0.5} strokeWidth={4} fill="none" />
        ))}
        <ellipse cx={-172} cy={-430} rx={24} ry={30} fill="#2a1c14" />
        {bagL && <g transform="translate(-172,-410)">{bagL}</g>}
      </g>
      <g>
        <path d="M150 -740 C200 -700 210 -560 200 -440 C196 -400 150 -400 146 -440 C140 -540 130 -640 110 -700 Z" fill={jacket} />
        {[-660, -600, -540].map((yy) => (
          <path key={yy} d={`M200 ${yy} C180 ${yy + 8} 150 ${yy + 8} 128 ${yy}`} stroke="#000" strokeOpacity={0.5} strokeWidth={4} fill="none" />
        ))}
        <ellipse cx={172} cy={-430} rx={24} ry={30} fill="#2a1c14" />
        {bagR && <g transform="translate(172,-410)">{bagR}</g>}
      </g>
      {/* krop (dynejakke) */}
      <path d="M-160 -760 C-120 -800 120 -800 160 -760 C176 -640 170 -520 150 -440 C60 -420 -60 -420 -150 -440 C-170 -520 -176 -640 -160 -760 Z" fill={jacket} />
      {[-700, -630, -560, -490].map((yy) => (
        <path key={yy} d={`M-162 ${yy} C-60 ${yy + 16} 60 ${yy + 16} 162 ${yy}`} stroke="#000" strokeOpacity={0.55} strokeWidth={5} fill="none" />
      ))}
      <path d="M0 -780 L0 -440" stroke="#000" strokeOpacity={0.5} strokeWidth={4} />
      <path d="M-60 -790 C-40 -760 40 -760 60 -790" stroke="#000" strokeOpacity={0.4} strokeWidth={14} fill="none" />
      {/* hoved */}
      <g transform={`translate(${look * 10},0)`}>
        <rect x={-30} y={-830} width={60} height={50} fill="#1a120c" />
        <ellipse cx={0} cy={-880} rx={62} ry={74} fill="#1c130d" />
        <path d={`M${-62 + look * 40} -880 C${-50 + look * 40} -840 ${-30 + look * 40} -820 0 -812`} stroke={rim} strokeOpacity={0.5} strokeWidth={5} fill="none" />
        {hat === "beanie" && (
          <g>
            <path d="M-66 -890 C-70 -990 70 -990 66 -890 Z" fill="#2a2a30" />
            <rect x={-68} y={-905} width={136} height={30} rx={8} fill="#3a3a42" />
          </g>
        )}
        {hat === "hood" && <path d="M-90 -840 C-100 -990 100 -990 90 -840 C80 -800 60 -790 50 -800 C60 -900 -60 -900 -50 -800 C-60 -790 -80 -800 -90 -840 Z" fill={jacket} />}
        {hat === "cap" && (
          <g>
            <path d="M-64 -900 C-64 -970 64 -970 64 -900 Z" fill="#1a1a1f" />
            <path d="M-70 -902 L110 -902 L104 -888 L-70 -890 Z" fill="#101014" />
          </g>
        )}
      </g>
      {/* kantlys */}
      <path d="M-160 -760 C-176 -640 -170 -520 -150 -440" stroke={rim2} strokeOpacity={0.55} strokeWidth={6} fill="none" />
      <path d="M160 -760 C176 -640 170 -520 150 -440" stroke={rim} strokeOpacity={0.6} strokeWidth={6} fill="none" />
      <path d="M-120 -790 C-60 -810 60 -810 120 -790" stroke={rim} strokeOpacity={0.35} strokeWidth={5} fill="none" />
    </g>
  );
};
