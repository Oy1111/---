import React from "react";

/** Silhuet af en person (hoved + skuldre) set bagfra/forfra. (x,y) = hovedets centrum, s = hovedradius. */
export const Person: React.FC<{ x: number; y: number; s: number; fill?: string; rim?: string; phone?: number; flash?: number; side?: number }> = ({
  x, y, s, fill = "#0a0612", rim = "#ff8fc8", phone = 0, flash = 0, side = 1,
}) => (
  <g>
    <path d={`M ${x - s * 2.6},${y + s * 5} C ${x - s * 2.5},${y + s * 2.2} ${x - s * 1.6},${y + s * 1.6} ${x},${y + s * 1.5} C ${x + s * 1.6},${y + s * 1.6} ${x + s * 2.5},${y + s * 2.2} ${x + s * 2.6},${y + s * 5} Z`} fill={fill} />
    <circle cx={x} cy={y} r={s} fill={fill} />
    <path d={`M ${x - s * 0.95},${y - s * 0.3} A ${s},${s} 0 0 1 ${x + s * 0.5},${y - s * 0.86}`} stroke={rim} strokeWidth={Math.max(2, s * 0.08)} fill="none" opacity={0.7} />
    {phone > 0 && (
      <g transform={`translate(${x + side * s * 1.1},${y - s * (0.4 + phone * 1.2)}) rotate(${side * 8})`}>
        <path d={`M ${-side * s * 0.6},${s * 2.2} L 0,${s * 0.5}`} stroke={fill} strokeWidth={s * 0.5} strokeLinecap="round" />
        <rect x={-s * 0.45} y={-s * 0.8} width={s * 0.9} height={s * 1.6} rx={s * 0.15} fill="#1a1424" stroke="#3a3048" strokeWidth={2} />
        <rect x={-s * 0.36} y={-s * 0.7} width={s * 0.72} height={s * 1.4} rx={s * 0.1} fill="#c8e4ff" opacity={0.85} />
        <circle cx={0} cy={0} r={s * 1.4} fill="url(#rGlowB)" opacity={0.35} />
        {flash > 0 && <circle cx={0} cy={-s * 0.6} r={s * 3 * flash} fill="url(#rGlowW)" opacity={flash} />}
      </g>
    )}
  </g>
);

/** Pengeseddel i pastel (ingen rigtig valuta): bånd, medaljon, tal. (x,y) = centrum, w = bredde. flip 0..1 = 3D-vend. */
export const Banknote: React.FC<{ x: number; y: number; w: number; rot?: number; flip?: number; o?: number; tint?: number }> = ({ x, y, w, rot = 0, flip = 1, o = 1, tint = 0 }) => {
  const h = w * 0.48;
  const c = tint % 2 ? ["#ffe2c2", "#f3a96a", "#c86a3a"] : ["#d8f5e0", "#8ad0a8", "#3a8a6a"];
  return (
    <g transform={`translate(${x},${y}) rotate(${rot}) scale(${flip},1)`} opacity={o}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={w * 0.03} fill={c[0]} stroke={c[2]} strokeWidth={w * 0.012} />
      <rect x={-w / 2 + w * 0.05} y={-h / 2 + h * 0.1} width={w * 0.9} height={h * 0.8} rx={w * 0.02} fill="none" stroke={c[1]} strokeWidth={w * 0.01} />
      <ellipse cx={w * 0.18} cy={0} rx={w * 0.14} ry={h * 0.3} fill={c[1]} />
      <ellipse cx={w * 0.18} cy={0} rx={w * 0.09} ry={h * 0.2} fill={c[0]} opacity={0.7} />
      <text x={-w * 0.3} y={h * 0.2} fontFamily="Anton" fontSize={h * 0.5} fill={c[2]} textAnchor="middle">500</text>
      <rect x={-w * 0.06} y={-h / 2} width={w * 0.04} height={h} fill="#ff6fae" opacity={0.6} />
      <path d={`M ${-w / 2},${-h / 2} L ${w / 2},${-h / 2} L ${w / 2},${-h * 0.1} Z`} fill="#fff" opacity={0.18} />
    </g>
  );
};

/** Stak af bundtede sedler set skråt forfra. (x,y) = bundens midte, n = antal lag (kan være brøk), w = bredde. */
export const CashStack: React.FC<{ x: number; y: number; w: number; n: number }> = ({ x, y, w, n }) => {
  const lh = w * 0.11;
  const full = Math.floor(n);
  const frac = n - full;
  if (n < 0.05) return null;
  return (
    <g>
      <ellipse cx={x} cy={y + lh * 0.2} rx={w * 0.62} ry={w * 0.12} fill="#000" opacity={0.35 * Math.min(1, n)} filter="url(#b8)" />
      {Array.from({ length: full + (frac > 0 ? 1 : 0) }).map((_, i) => {
        const yy = y - i * lh - (i === full ? (1 - frac) * -lh * 2 : 0);
        const op = i === full ? frac : 1;
        const jx = Math.sin(i * 2.3) * w * 0.03;
        return (
          <g key={i} opacity={op}>
            <path d={`M ${x - w / 2 + jx},${yy} L ${x + w / 2 + jx},${yy} L ${x + w / 2 + jx},${yy - lh} L ${x - w / 2 + jx},${yy - lh} Z`} fill={i % 2 ? "#8ad0a8" : "#7ac49a"} />
            <path d={`M ${x - w / 2 + jx},${yy - lh} L ${x + w / 2 + jx},${yy - lh} L ${x + w * 0.42 + jx},${yy - lh - w * 0.14} L ${x - w * 0.42 + jx},${yy - lh - w * 0.14} Z`} fill="#d8f5e0" />
            {[0.25, 0.5, 0.75].map((k) => (
              <line key={k} x1={x - w / 2 + jx} y1={yy - lh * k} x2={x + w / 2 + jx} y2={yy - lh * k} stroke="#3a8a6a" strokeWidth={1.5} opacity={0.5} />
            ))}
            <rect x={x - w * 0.08 + jx} y={yy - lh - w * 0.14} width={w * 0.16} height={lh + w * 0.14} fill="#ff6fae" opacity={0.85} />
          </g>
        );
      })}
    </g>
  );
};

/** Hvide vinger af fjer-lag. side = 1 (højre) / -1 (venstre). (x,y) = skulderled, s = skala, flap 0..1. */
export const Wing: React.FC<{ x: number; y: number; s: number; side: number; flap?: number; id: string }> = ({ x, y, s, side, flap = 0, id }) => {
  const rows = [
    { n: 7, len: 260, r0: 40, w: 46, a0: -70, a1: 20 },
    { n: 6, len: 190, r0: 30, w: 50, a0: -60, a1: 30 },
    { n: 5, len: 120, r0: 20, w: 54, a0: -50, a1: 40 },
  ];
  return (
    <g transform={`translate(${x},${y}) scale(${side * s},${s}) rotate(${-flap * 22})`}>
      <defs>
        <linearGradient id={id + "f"} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#e6d4f0" />
          <stop offset="0.6" stopColor="#ffffff" />
          <stop offset="1" stopColor="#ffd6ea" />
        </linearGradient>
      </defs>
      {rows.map((r, ri) =>
        Array.from({ length: r.n }).map((_, i) => {
          const a = r.a0 + ((r.a1 - r.a0) * i) / (r.n - 1);
          const len = r.len * (1 - i * 0.06);
          return (
            <g key={`${ri}-${i}`} transform={`rotate(${a})`}>
              <ellipse cx={r.r0 + len / 2} cy={0} rx={len / 2} ry={r.w / 2} fill={`url(#${id}f)`} stroke="#c8a8e0" strokeWidth={2} />
              <line x1={r.r0 + 6} y1={0} x2={r.r0 + len - 10} y2={0} stroke="#c8a8e0" strokeWidth={2} opacity={0.6} />
            </g>
          );
        }),
      )}
    </g>
  );
};
