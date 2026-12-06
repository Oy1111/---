import React from "react";
import { rnd } from "../lib";
import { ev, L } from "./ev";
import { BASE } from "./Room";
import { COUNTER } from "./Desk";

/** En flyvende seddel (1000-lap-agtig, rødbrun/orange) */
const Note: React.FC<{ x: number; y: number; r: number; flip: number; c: string; s?: number }> = ({ x, y, r, flip, c, s = 1 }) => (
  <g transform={`translate(${x},${y}) rotate(${r}) scale(${s},${s * (0.25 + 0.75 * Math.abs(flip))})`}>
    <rect x={-70} y={-32} width={140} height={64} rx={4} fill={c} />
    <rect x={-62} y={-24} width={124} height={48} rx={3} fill="none" stroke="#3a1a08" strokeWidth={2} opacity={0.45} />
    <circle cx={30} cy={0} r={16} fill="#fff" opacity={0.25} />
    <text x={-50} y={10} fontFamily="Anton" fontSize={24} fill="#3a1a08" opacity={0.55}>
      1000
    </text>
    <rect x={-70} y={-32} width={140} height={10} fill="#fff" opacity={flip > 0 ? 0.25 : 0.05} />
  </g>
);

type Burst = { t0: number; x: number; y: number; n: number; vx: number; vy: number; spread: number; id: string; g?: number; life?: number };

export const Money: React.FC<{ t: number }> = ({ t }) => {
  const tK = ev(L.kaster, "kaster");
  const tS = ev(L.kaster, "sedler");
  const tPeng = ev(L.peng, "peeeeng");
  const bursts: Burst[] = [
    { t0: tK, x: 2780, y: BASE - 760, n: 26, vx: -200, vy: -1300, spread: 700, id: "k1" },
    { t0: tS, x: 2760, y: BASE - 780, n: 22, vx: -500, vy: -1200, spread: 800, id: "k2" },
    // PENG: maskinen spytter sedler op over hele rummet
    { t0: tPeng, x: COUNTER.x, y: COUNTER.y - 140, n: 70, vx: 0, vy: -2300, spread: 1800, id: "p1", g: 1100, life: 3.4 },
    { t0: tPeng + 0.25, x: COUNTER.x, y: COUNTER.y - 140, n: 40, vx: 200, vy: -2000, spread: 1500, id: "p2", g: 1100, life: 3.2 },
  ];
  const out: React.ReactNode[] = [];
  for (const b of bursts) {
    const d = t - b.t0;
    const life = b.life ?? 2.6;
    if (d < 0 || d > life) continue;
    for (let i = 0; i < b.n; i++) {
      const key = `${b.id}${i}`;
      const vx = b.vx + (rnd(key + "x") - 0.5) * b.spread;
      const vy = b.vy * (0.6 + rnd(key + "y") * 0.6);
      const g = b.g ?? 1500;
      // luftmodstand: når faldhastigheden er nået, daler sedlerne langsomt og vugger
      const tau = 0.35;
      const vt = 260 + rnd(key + "v") * 120;
      const k = 1 - Math.exp(-d / tau);
      let x = b.x + vx * tau * k + Math.sin(d * 3 + i) * 60 * Math.min(1, d);
      let y = b.y + vy * tau * k + vt * Math.max(0, d - tau) + g * 0.02 * d * d;
      if (y > BASE + 140) y = BASE + 140;
      const r = rnd(key + "r") * 360 + d * (120 + rnd(key + "rs") * 200) * (i % 2 ? 1 : -1);
      const flip = Math.sin(d * (5 + rnd(key + "f") * 6) + i);
      const c = i % 4 === 0 ? "#6f9a5c" : i % 3 === 0 ? "#d9a046" : "#c47a34";
      out.push(<Note key={key} x={x} y={y} r={r} flip={flip} c={c} s={0.9 + rnd(key + "s") * 0.5} />);
      x = 0;
    }
  }
  // sedler der ligger på gulvet efter kastet
  const floor: React.ReactNode[] = [];
  const nFloor = t > tK + 1.5 ? 18 : 0;
  for (let i = 0; i < nFloor; i++) {
    floor.push(
      <g key={i} transform={`translate(${2300 + rnd(`fl${i}`) * 1200},${BASE + 100 + rnd(`fy${i}`) * 220}) rotate(${rnd(`fr${i}`) * 180}) scale(1,0.35)`}>
        <rect x={-70} y={-32} width={140} height={64} rx={4} fill={i % 3 ? "#c47a34" : "#6f9a5c"} />
      </g>,
    );
  }
  return (
    <g>
      {floor}
      {out}
    </g>
  );
};
