import React from "react";
import { rnd } from "../lib";

/** Udsigten i det store vindue (lokale koordinater 0..w × 0..h). mode: nat · rio · chicago */
export type ViewMode = "night" | "rio" | "chicago" | "gold";

const Skyline: React.FC<{ w: number; h: number; base: number; seed: string; lit: number; col: string; litCol: string; t: number; tall?: boolean }> = ({ w, h, base, seed, lit, col, litCol, t, tall }) => {
  const out: React.ReactNode[] = [];
  let x = -20, i = 0;
  while (x < w + 20) {
    const bw = 50 + rnd(seed + "w" + i) * 90;
    const bh = (tall ? 160 : 90) + rnd(seed + "h" + i) * (tall ? 360 : 200);
    out.push(<rect key={"b" + i} x={x} y={base - bh} width={bw} height={bh + 400} fill={col} />);
    for (let wy = base - bh + 14; wy < base - 10; wy += 22)
      for (let wx = x + 8; wx < x + bw - 12; wx += 16) {
        const r = rnd(seed + wx + "_" + wy);
        if (r < lit) out.push(<rect key={`w${wx}_${wy}`} x={wx} y={wy} width={7} height={10} fill={litCol} opacity={0.5 + 0.5 * Math.sin(t * 0.7 + r * 40) * (r < 0.03 ? 1 : 0.15)} />);
      }
    x += bw + 4;
    i++;
  }
  return <g>{out}</g>;
};

export const WindowView: React.FC<{ w: number; h: number; mode: ViewMode; t: number }> = ({ w, h, mode, t }) => {
  if (mode === "rio") {
    const car = (t * 0.06) % 1;
    return (
      <g>
        <rect width={w} height={h} fill="url(#gRioSky)" />
        <circle cx={w * 0.72} cy={h * 0.5} r={70} fill="#ffd08a" />
        <circle cx={w * 0.72} cy={h * 0.5} r={260} fill="url(#rWarm)" />
        {/* Sukkertoppen + nabotoppe */}
        <path d={`M${w * 0.05},${h * 0.72} C${w * 0.12},${h * 0.5} ${w * 0.2},${h * 0.48} ${w * 0.27},${h * 0.72}Z`} fill="#4a2a4a" />
        <path d={`M${w * 0.42},${h * 0.72} C${w * 0.45},${h * 0.3} ${w * 0.5},${h * 0.18} ${w * 0.56},${h * 0.2} C${w * 0.62},${h * 0.24} ${w * 0.64},${h * 0.5} ${w * 0.68},${h * 0.72}Z`} fill="#3a1e3c" />
        <path d={`M${w * 0.5},${h * 0.2} C${w * 0.54},${h * 0.19} ${w * 0.6},${h * 0.26} ${w * 0.62},${h * 0.5}`} stroke="#ff9a6a" strokeWidth={5} fill="none" opacity={0.5} />
        <path d={`M${w * 0.25},${h * 0.62} C${w * 0.3},${h * 0.52} ${w * 0.36},${h * 0.5} ${w * 0.42},${h * 0.62}Z`} fill="#55304e" />
        {/* svævebane */}
        <path d={`M${w * 0.18},${h * 0.52} L${w * 0.55},${h * 0.21}`} stroke="#1a0c18" strokeWidth={2} />
        <g transform={`translate(${w * (0.18 + 0.37 * car)},${h * (0.52 - 0.31 * car)})`}>
          <rect x={-12} y={4} width={24} height={16} rx={3} fill="#ffcf7a" />
          <path d="M0,0 L0,4" stroke="#1a0c18" strokeWidth={2} />
        </g>
        {/* hav med spejling */}
        <rect y={h * 0.72} width={w} height={h * 0.28} fill="url(#gRioSea)" />
        {Array.from({ length: 14 }).map((_, i) => (
          <rect key={i} x={w * 0.72 - 60 + Math.sin(t * 2 + i) * 20 - i * 3} y={h * 0.74 + i * 14} width={120 - i * 4} height={4} fill="#ffd9a0" opacity={0.55 - i * 0.03} />
        ))}
        {/* strand-lys + palmer */}
        {Array.from({ length: 26 }).map((_, i) => (
          <circle key={i} cx={(i / 25) * w} cy={h * 0.86 + Math.sin(i) * 6} r={3} fill="#ffe1a0" />
        ))}
        {[0.08, 0.86, 0.94].map((px, i) => (
          <g key={i} transform={`translate(${w * px},${h}) rotate(${Math.sin(t * 1.2 + i) * 2})`}>
            <path d="M0,0 Q8,-120 -6,-260" stroke="#120812" strokeWidth={12} fill="none" />
            {[-60, -20, 20, 60, 100, 140].map((a, j) => (
              <path key={j} d={`M-6,-260 q${Math.cos((a * Math.PI) / 180) * 60},${-40 + Math.sin((a * Math.PI) / 180) * 30} ${Math.cos((a * Math.PI) / 180) * 120},${20}`} stroke="#120812" strokeWidth={10} fill="none" />
            ))}
          </g>
        ))}
      </g>
    );
  }
  if (mode === "chicago") {
    return (
      <g>
        <rect width={w} height={h} fill="url(#gMorningSky)" />
        <circle cx={w * 0.22} cy={h * 0.62} r={60} fill="#fff2c8" />
        <circle cx={w * 0.22} cy={h * 0.62} r={300} fill="url(#rWarm)" />
        <Skyline w={w} h={h} base={h * 0.82} seed="chiF" lit={0.04} col="#7a7a96" litCol="#fff" t={t} />
        {/* høje tårne – det mørke med to antenner */}
        <g>
          <rect x={w * 0.55} y={h * 0.16} width={90} height={h} fill="#2a2a36" />
          <rect x={w * 0.55 + 18} y={h * 0.1} width={60} height={60} fill="#2a2a36" />
          <path d={`M${w * 0.55 + 30},${h * 0.1} L${w * 0.55 + 30},${h * 0.0} M${w * 0.55 + 62},${h * 0.1} L${w * 0.55 + 62},${h * 0.01}`} stroke="#2a2a36" strokeWidth={6} />
          <rect x={w * 0.55} y={h * 0.16} width={20} height={h} fill="#fff" opacity={0.12} />
          <rect x={w * 0.75} y={h * 0.3} width={70} height={h} fill="#3a3a4a" />
          <path d={`M${w * 0.75},${h * 0.3} L${w * 0.75 + 35},${h * 0.22} L${w * 0.75 + 70},${h * 0.3}Z`} fill="#3a3a4a" />
          <rect x={w * 0.34} y={h * 0.4} width={80} height={h} fill="#4a4a5c" />
        </g>
        <Skyline w={w} h={h} base={h * 0.9} seed="chiN" lit={0.02} col="#3a3a4c" litCol="#ffe8b0" t={t} tall />
        {/* sø */}
        <rect y={h * 0.9} width={w} height={h * 0.1} fill="#8aa0c0" />
        <rect y={h * 0.9} width={w} height={4} fill="#fff" opacity={0.5} />
      </g>
    );
  }
  // nat (og guld-variant)
  const gold = mode === "gold";
  return (
    <g>
      <rect width={w} height={h} fill={gold ? "url(#gGoldSky)" : "url(#gNightSky)"} />
      {!gold && Array.from({ length: 40 }).map((_, i) => (
        <circle key={i} cx={rnd("st" + i) * w} cy={rnd("sty" + i) * h * 0.4} r={1.4 + rnd("sr" + i) * 1.5} fill="#fff" opacity={0.4 + 0.4 * Math.sin(t * 2 + i)} />
      ))}
      <circle cx={w * 0.78} cy={h * 0.18} r={44} fill={gold ? "#fff4c8" : "#f4f0e0"} />
      <circle cx={w * 0.78} cy={h * 0.18} r={180} fill="url(#rMoon)" />
      <Skyline w={w} h={h} base={h * 0.78} seed="nF" lit={0.25} col={gold ? "#5a3a14" : "#121a34"} litCol="#ffcf7a" t={t} />
      <Skyline w={w} h={h} base={h * 0.95} seed="nN" lit={0.32} col={gold ? "#2a1a08" : "#070b1c"} litCol="#ffbf5a" t={t} tall />
      {/* bokeh-lys fra gaden */}
      {Array.from({ length: 16 }).map((_, i) => (
        <circle key={i} cx={rnd("bk" + i) * w} cy={h * 0.86 + rnd("bky" + i) * h * 0.14} r={10 + rnd("bkr" + i) * 22} fill={i % 3 ? "#ffb85a" : "#ff6a5a"} opacity={0.25} />
      ))}
    </g>
  );
};
