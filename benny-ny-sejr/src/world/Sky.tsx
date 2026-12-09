import React from "react";
import { rnd } from "../lib";

const mix = (a: string, b: string, k: number) => {
  const p = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const A = p(a), B = p(b);
  return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * k)).join(",")})`;
};
const ramp = (stops: string[], d: number) => {
  const x = Math.max(0, Math.min(0.9999, d)) * (stops.length - 1);
  const i = Math.floor(x);
  return mix(stops[i], stops[i + 1], x - i);
};

/** Himmel i skærm-rum: nat (d=0) → daggry (0.5) → solopgang (1). */
export const Sky: React.FC<{ d: number; t: number; px: number; py: number }> = ({ d, t, px, py }) => {
  const top = ramp(["#03050e", "#121638", "#2b2f6e", "#4a74b8"], d);
  const mid = ramp(["#0a1230", "#2a1f55", "#9a4a78", "#f2a46a"], d);
  const low = ramp(["#1e2350", "#4a2c5e", "#ff7a52", "#ffe0a0"], d);
  const stars = Math.max(0, 1 - d * 1.6);
  return (
    <g>
      <defs>
        <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={top} />
          <stop offset="0.55" stopColor={mid} />
          <stop offset="0.78" stopColor={low} />
          <stop offset="1" stopColor={low} />
        </linearGradient>
        <radialGradient id="skyGlow" cx="0.5" cy="1" r="0.7">
          <stop offset="0" stopColor="#ffd28a" stopOpacity={Math.min(1, d * 1.2)} />
          <stop offset="0.5" stopColor="#ff8a5a" stopOpacity={d * 0.5} />
          <stop offset="1" stopColor="#ff8a5a" stopOpacity={0} />
        </radialGradient>
      </defs>
      <rect x={-200} y={-200} width={1480} height={2400} fill="url(#skyG)" />
      <ellipse cx={540} cy={1380 + py * 0.3} rx={1100} ry={700} fill="url(#skyGlow)" />
      {stars > 0 &&
        Array.from({ length: 140 }).map((_, i) => {
          const x = rnd(`sx${i}`) * 1280 - 100 + px * 0.05;
          const y = rnd(`sy${i}`) * 1300 - 60 + py * 0.05;
          const tw = 0.5 + 0.5 * Math.sin(t * (1 + rnd(`st${i}`) * 3) + i);
          const r = 0.8 + rnd(`sr${i}`) * 2.2;
          return <circle key={i} cx={x} cy={y} r={r} fill="#eef2ff" opacity={stars * (0.25 + tw * 0.6) * (1 - y / 1500)} />;
        })}
      {/* drivende skybånd */}
      {Array.from({ length: 5 }).map((_, i) => {
        const y = 700 + i * 120 + py * 0.15;
        const x = ((t * (8 + i * 3) + i * 300) % 1800) - 400 + px * 0.1;
        const c = ramp(["#141a3a", "#3a2a5a", "#ff9a7a", "#fff0d0"], d);
        return <ellipse key={i} cx={x} cy={y} rx={420} ry={26 + i * 4} fill={c} opacity={0.22 + d * 0.2} filter="url(#fBlur12)" />;
      })}
    </g>
  );
};

/** Skyline set fra et højt tag. horizon = skærm-y for horisonten. swap 0..1 = "ny by". */
export const City: React.FC<{ d: number; t: number; px: number; horizon: number; swap: number; lightsOff?: number }> = ({ d, t, px, horizon, swap }) => {
  const layers = [
    { n: 26, hMin: 60, hMax: 220, par: 0.15, col: ramp(["#0b1028", "#2a2450", "#7a4a6a", "#b0849a"], d), win: 0.18, seed: "far" },
    { n: 16, hMin: 120, hMax: 380, par: 0.35, col: ramp(["#060a1c", "#18163a", "#4a2c48", "#6a5268"], d), win: 0.35, seed: "mid" },
    { n: 9, hMin: 200, hMax: 520, par: 0.6, col: ramp(["#03050f", "#0c0b20", "#2a1a2c", "#3a2c3c"], d), win: 0.5, seed: "near" },
  ];
  const winOn = Math.max(0, 1 - d * 0.9);
  return (
    <g>
      {/* horisont-dis */}
      <rect x={-200} y={horizon - 140} width={1480} height={260} fill={ramp(["#2a3060", "#6a3a6a", "#ff9a6a", "#fff0c0"], d)} opacity={0.35} filter="url(#fBlur24)" />
      {layers.map((L, li) => {
        const w = 1500 / L.n;
        const off = (px * L.par) % w;
        return (
          <g key={li}>
            {Array.from({ length: L.n + 2 }).map((_, i) => {
              const k = i - 1;
              const sd = `${L.seed}${k}${swap > 0.5 ? "b" : ""}`;
              const bw = w * (0.7 + rnd(sd + "w") * 0.5);
              const bh = L.hMin + rnd(sd + "h") * (L.hMax - L.hMin);
              const x = -210 + k * w + off;
              const y = horizon - bh + li * 60;
              const spire = rnd(sd + "s") > 0.82;
              const crane = rnd(sd + "c") > 0.9 && li === 1;
              const palm = swap > 0.5 && rnd(sd + "p") > 0.6 && li === 2;
              const cols = Math.max(2, Math.floor(bw / 18));
              const rows = Math.floor(bh / 22);
              return (
                <g key={i}>
                  <rect x={x} y={y} width={bw} height={bh + 800} fill={L.col} />
                  {/* kant-lys */}
                  <rect x={x + bw - 3} y={y} width={3} height={bh + 800} fill={ramp(["#3a4a8a", "#6a5aa0", "#ffb080", "#ffe8b0"], d)} opacity={0.35} />
                  {spire && <path d={`M${x + bw / 2 - 6},${y} L${x + bw / 2},${y - 90 - li * 30} L${x + bw / 2 + 6},${y}Z`} fill={L.col} />}
                  {spire && <circle cx={x + bw / 2} cy={y - 90 - li * 30} r={4} fill="#ff3a3a" opacity={0.5 + 0.5 * Math.sin(t * 3 + i)} />}
                  {crane && (
                    <g stroke={L.col} strokeWidth={5}>
                      <line x1={x + bw * 0.3} y1={y} x2={x + bw * 0.3} y2={y - 160} />
                      <line x1={x + bw * 0.3 - 60} y1={y - 150} x2={x + bw * 0.3 + 160} y2={y - 150} />
                      <line x1={x + bw * 0.3 + 140} y1={y - 150} x2={x + bw * 0.3 + 140} y2={y - 90} strokeWidth={2} />
                    </g>
                  )}
                  {palm && (
                    <g transform={`translate(${x + bw / 2},${y})`}>
                      <path d="M-3,0 C-6,-60 4,-120 0,-180" stroke={L.col} strokeWidth={8} fill="none" />
                      {[-1, 1].map((s2) => [0, 1, 2].map((j) => <path key={`${s2}${j}`} d={`M0,-180 q${s2 * 40},${-20 + j * 10} ${s2 * (70 + j * 10)},${20 + j * 18}`} stroke={L.col} strokeWidth={10 - j * 2} fill="none" />))}
                    </g>
                  )}
                  {winOn > 0 &&
                    Array.from({ length: Math.min(rows, 20) * cols }).map((_, j) => {
                      const c = j % cols, r = Math.floor(j / cols);
                      const on = rnd(sd + "w" + j) < L.win;
                      if (!on) return null;
                      return <rect key={j} x={x + 6 + c * (bw - 8) / cols} y={y + 12 + r * 22} width={(bw - 8) / cols - 7} height={10} fill={rnd(sd + "c" + j) > 0.75 ? "#bcd0ff" : "#ffcf7a"} opacity={winOn * (0.55 + li * 0.15)} />;
                    })}
                </g>
              );
            })}
          </g>
        );
      })}
    </g>
  );
};
