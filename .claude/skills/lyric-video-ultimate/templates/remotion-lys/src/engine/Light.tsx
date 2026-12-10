import React from "react";
import { C, P2, clamp, mix, ribbon, rng } from "../lib";

/** Fælles SVG-filtre og gradienter. Læg én gang pr. svg. */
export const LightDefs: React.FC = () => (
  <defs>
    <filter id="glow8" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="8" />
    </filter>
    <filter id="glow20" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="20" />
    </filter>
    <filter id="glow3" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="3" />
    </filter>
    <filter id="soft40" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="40" />
    </filter>
    <filter id="dof6" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="6" />
    </filter>
    <filter id="dof14" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="14" />
    </filter>
    <radialGradient id="gBokeh">
      <stop offset="0" stopColor="#fff" stopOpacity="0.35" />
      <stop offset="0.78" stopColor="#fff" stopOpacity="0.55" />
      <stop offset="0.92" stopColor="#fff" stopOpacity="0.95" />
      <stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gHalo">
      <stop offset="0" stopColor="#fff" stopOpacity="1" />
      <stop offset="0.25" stopColor="#fff" stopOpacity="0.45" />
      <stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gSpot">
      <stop offset="0" stopColor="#fff" stopOpacity="0.9" />
      <stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="gFadeDown" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#000" stopOpacity="0" />
      <stop offset="1" stopColor="#000" stopOpacity="1" />
    </linearGradient>
  </defs>
);

/** Lysstribe (lang lukketid): blødt glødebånd + mellemlag + hvid-agtig kerne. fn(u) giver skærmpunkt, w(u) bredde. */
export const Trail: React.FC<{
  fn: (u: number) => P2;
  u0?: number;
  u1: number;
  w: number | ((u: number) => number);
  color: string;
  core?: string;
  glow?: number;
  op?: number;
  n?: number;
  head?: boolean;
  dash?: number; // 0 = fuld; >0 = stiplet ("langsom")
}> = ({ fn, u0 = 0, u1, w, color, core, glow = 1, op = 1, n = 28, head = false, dash = 0 }) => {
  if (u1 <= u0 + 1e-4) return null;
  const wf = typeof w === "number" ? () => w : w;
  const coreC = core ?? mix(color, "#ffffff", 0.7);
  const segs: [number, number][] = [];
  if (dash > 0) {
    const step = 1 / dash;
    for (let a = Math.floor(u0 / step) * step; a < u1; a += step) {
      const s0 = Math.max(u0, a);
      const s1 = Math.min(u1, a + step * 0.45);
      if (s1 > s0) segs.push([s0, s1]);
    }
  } else segs.push([u0, u1]);
  const nn = Math.max(4, Math.round(n / Math.max(1, segs.length / 2)));
  const d = (k: number) => segs.map(([a, b]) => ribbon(fn, a, b, (u) => wf(u) * k, nn)).join("");
  const hp = fn(u1);
  const hw = wf(u1);
  return (
    <g opacity={op} style={{ mixBlendMode: "screen" }}>
      {glow > 0 && <path d={d(5)} fill={color} opacity={0.16 * glow} filter="url(#glow8)" />}
      <path d={d(2.2)} fill={color} opacity={0.45} />
      <path d={d(0.75)} fill={coreC} opacity={0.95} />
      {head && (
        <>
          <circle cx={hp[0]} cy={hp[1]} r={hw * 4} fill="url(#gHalo)" opacity={0.7} style={{ color }} />
          <circle cx={hp[0]} cy={hp[1]} r={hw * 1.1} fill="#fff" />
        </>
      )}
    </g>
  );
};

/** bokeh-kugle (uskarpt lys) */
export const Bokeh: React.FC<{ x: number; y: number; r: number; color: string; op?: number }> = ({ x, y, r, color, op = 0.5 }) => (
  <g opacity={op} style={{ mixBlendMode: "screen" }}>
    <circle cx={x} cy={y} r={r} fill={color} opacity={0.35} />
    <circle cx={x} cy={y} r={r} fill="none" stroke={color} strokeWidth={r * 0.12} opacity={0.6} />
  </g>
);

/** glorie/halo omkring en lyskilde */
export const Halo: React.FC<{ x: number; y: number; r: number; color: string; op?: number; core?: boolean }> = ({ x, y, r, color, op = 1, core }) => {
  const showCore = core ?? r <= 300;
  return (
    <g opacity={op} style={{ mixBlendMode: "screen" }}>
      <circle cx={x} cy={y} r={r} fill={color} opacity={0.18} filter="url(#soft40)" />
      <circle cx={x} cy={y} r={r * 0.28} fill={color} opacity={showCore ? 0.55 : 0.22} filter="url(#glow20)" />
      {showCore && <circle cx={x} cy={y} r={r * 0.07} fill="#fff" />}
    </g>
  );
};

/** stjerneglimt (4/8 takker) */
export const Glint: React.FC<{ x: number; y: number; s: number; color?: string; rot?: number; op?: number }> = ({ x, y, s, color = "#fff", rot = 0, op = 1 }) => {
  if (s <= 0.01 || op <= 0.01) return null;
  const a = s;
  const b = s * 0.09;
  const d = `M0,${-a} L${b},${-b} L${a},0 L${b},${b} L0,${a} L${-b},${b} L${-a},0 L${-b},${-b}Z`;
  return (
    <g transform={`translate(${x},${y}) rotate(${rot})`} opacity={op} style={{ mixBlendMode: "screen" }}>
      <circle r={s * 0.55} fill={color} opacity={0.35} filter="url(#glow8)" />
      <path d={d} fill={color} />
      <path d={d} fill={color} transform="rotate(45) scale(0.45)" />
      <circle r={s * 0.12} fill="#fff" />
    </g>
  );
};

/** Månen med blød glorie og kratere */
export const Moon: React.FC<{ x: number; y: number; r: number; op?: number }> = ({ x, y, r, op = 1 }) => (
  <g opacity={op}>
    <circle cx={x} cy={y} r={r * 5} fill="#cfe0ff" opacity={0.07} filter="url(#soft40)" />
    <circle cx={x} cy={y} r={r * 2} fill="#e8efff" opacity={0.12} filter="url(#glow20)" />
    <circle cx={x} cy={y} r={r} fill="#f4f1e6" />
    <circle cx={x - r * 0.3} cy={y - r * 0.2} r={r * 0.22} fill="#d9d4c4" opacity={0.7} />
    <circle cx={x + r * 0.28} cy={y + r * 0.25} r={r * 0.3} fill="#dcd6c6" opacity={0.6} />
    <circle cx={x + r * 0.1} cy={y - r * 0.45} r={r * 0.12} fill="#d6d0bf" opacity={0.6} />
    <circle cx={x} cy={y} r={r} fill="none" stroke="#fff" strokeOpacity={0.5} strokeWidth={r * 0.06} />
  </g>
);

/** Stjernespor: buer omkring en himmelpol, længde = eksponeringstid */
export const StarTrails: React.FC<{ px: number; py: number; t: number; n?: number; rMax?: number; seed?: number; op?: number; speed?: number }> = ({
  px,
  py,
  t,
  n = 110,
  rMax = 1500,
  seed = 3,
  op = 1,
  speed = 0.09,
}) => {
  const r = rng(seed);
  const arcs: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const rad = 40 + Math.pow(r(), 0.8) * rMax;
    const a0 = r() * Math.PI * 2;
    const len = Math.min(Math.PI * 1.6, speed * (t + 0.15) * (0.8 + r() * 0.4));
    const a1 = a0 + len;
    const x0 = px + Math.cos(a0) * rad;
    const y0 = py + Math.sin(a0) * rad;
    const x1 = px + Math.cos(a1) * rad;
    const y1 = py + Math.sin(a1) * rad;
    const br = r();
    const col = br > 0.85 ? "#ffd9a8" : br > 0.7 ? "#bcd8ff" : "#e9eefc";
    arcs.push(
      <path
        key={i}
        d={`M${x0.toFixed(1)},${y0.toFixed(1)} A${rad.toFixed(1)},${rad.toFixed(1)} 0 ${len > Math.PI ? 1 : 0} 1 ${x1.toFixed(1)},${y1.toFixed(1)}`}
        fill="none"
        stroke={col}
        strokeWidth={0.8 + br * 2.2}
        strokeLinecap="round"
        opacity={0.25 + br * 0.6}
      />,
    );
  }
  return (
    <g opacity={op} style={{ mixBlendMode: "screen" }}>
      {arcs}
    </g>
  );
};

/** Gnister (stålulds-lysmaleri): partikler i spiralbaner, med spor. */
export const Sparks: React.FC<{ cx: number; cy: number; t: number; n?: number; R?: number; seed?: number; color?: string; op?: number; burst?: number }> = ({
  cx,
  cy,
  t,
  n = 90,
  R = 420,
  seed = 7,
  color = C.amber,
  op = 1,
  burst = 0,
}) => {
  const r = rng(seed);
  const out: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const a = r() * Math.PI * 2;
    const sp = 0.4 + r() * 0.9;
    const life = 0.6 + r() * 0.8;
    const t0 = r() * 2;
    const k = (((t + t0) % life) / life);
    const dist = R * (0.15 + k * sp * (1 + burst * 0.8));
    const curveA = a + k * 0.6;
    const x = cx + Math.cos(curveA) * dist;
    const y = cy + Math.sin(curveA) * dist + k * k * 120;
    const tail = 0.18;
    const k2 = Math.max(0, k - tail);
    const d2 = R * (0.15 + k2 * sp * (1 + burst * 0.8));
    const a2 = a + k2 * 0.6;
    const x2 = cx + Math.cos(a2) * d2;
    const y2 = cy + Math.sin(a2) * d2 + k2 * k2 * 120;
    const fade = clamp(1 - k) * (0.5 + r() * 0.5);
    out.push(<line key={i} x1={x2} y1={y2} x2={x} y2={y} stroke={i % 5 === 0 ? "#fff3d0" : color} strokeWidth={1.5 + r() * 2.5} strokeLinecap="round" opacity={fade} />);
  }
  return (
    <g opacity={op} style={{ mixBlendMode: "screen" }}>
      {out}
    </g>
  );
};

/** Dis-lag: store bløde ellipser der driver */
export const Haze: React.FC<{ t: number; color?: string; op?: number; y?: number; seed?: number }> = ({ t, color = "#8fa9d8", op = 0.12, y = 1100, seed = 2 }) => {
  const r = rng(seed);
  return (
    <g opacity={op} style={{ mixBlendMode: "screen" }}>
      {[0, 1, 2, 3].map((i) => {
        const x = ((r() * 1400 + t * (12 + r() * 18)) % 1600) - 260;
        return <ellipse key={i} cx={x} cy={y + (r() - 0.5) * 500} rx={420 + r() * 300} ry={120 + r() * 120} fill={color} filter="url(#soft40)" />;
      })}
    </g>
  );
};

/** Svævende støv i lyset */
export const Dust: React.FC<{ t: number; n?: number; seed?: number; color?: string; op?: number; area?: [number, number, number, number] }> = ({
  t,
  n = 40,
  seed = 5,
  color = "#ffe3b0",
  op = 0.6,
  area = [0, 0, 1080, 1920],
}) => {
  const r = rng(seed);
  const [ax, ay, aw, ah] = area;
  return (
    <g opacity={op} style={{ mixBlendMode: "screen" }}>
      {Array.from({ length: n }).map((_, i) => {
        const x = ax + ((r() * aw + Math.sin(t * 0.5 + i) * 20 + t * 8) % aw);
        const y = ay + ((r() * ah - t * (6 + r() * 10) + ah * 4) % ah);
        const s = 1 + r() * 3;
        return <circle key={i} cx={x} cy={y} r={s} fill={color} opacity={0.3 + 0.5 * Math.abs(Math.sin(t * 2 + i))} />;
      })}
    </g>
  );
};
