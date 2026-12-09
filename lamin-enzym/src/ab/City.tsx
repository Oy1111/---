import React from "react";
import { rnd, clamp } from "../lib";

/** København-agtig skyline i airbrush: silhuetter med pink kant fra oven, vinduer der kan tænde i kæde. */
type B = { x: number; w: number; h: number; kind: "box" | "spire" | "dome" | "tower" | "crane" | "chimney" };
const mk = (): B[] => {
  const out: B[] = [];
  let x = -260;
  let i = 0;
  while (x < 1340) {
    const r = rnd("bld" + i);
    const w = 40 + rnd("bw" + i) * 90;
    let kind: B["kind"] = "box";
    let h = 40 + r ** 1.6 * 150;
    if (i === 9) { kind = "spire"; h = 300; }
    if (i === 15) { kind = "dome"; h = 150; }
    if (i === 12) { kind = "tower"; h = 250; }
    if (i === 5 || i === 19) { kind = "crane"; h = 230; }
    if (i === 22) { kind = "chimney"; h = 210; }
    out.push({ x, w, h, kind });
    x += w * (0.75 + rnd("bg" + i) * 0.35);
    i++;
  }
  return out;
};
const BUILDINGS = mk();

export const Skyline: React.FC<{ y: number; t: number; lit: number; id: string; turb?: boolean }> = ({ y, t, lit, id, turb = true }) => (
  <g>
    <defs>
      <linearGradient id={id + "bg"} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#6a3a8e" />
        <stop offset="0.08" stopColor="#3a2463" />
        <stop offset="0.5" stopColor="#1c1238" />
        <stop offset="1" stopColor="#0e0a1e" />
      </linearGradient>
      <linearGradient id={id + "rim"} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#ffb3d1" stopOpacity="0.9" />
        <stop offset="1" stopColor="#ffb3d1" stopOpacity="0" />
      </linearGradient>
    </defs>
    {/* vindmøller ude i vandet (Middelgrunden-agtigt) */}
    {turb &&
      [0, 1, 2, 3].map((k) => {
        const tx = 860 + k * 70;
        const ty = y - 4;
        const hh = 80 - k * 6;
        const a = t * 70 + k * 40;
        return (
          <g key={k} opacity={0.75}>
            <line x1={tx} y1={ty} x2={tx} y2={ty - hh} stroke="#3a2463" strokeWidth={3} />
            {[0, 120, 240].map((b) => (
              <line key={b} x1={tx} y1={ty - hh} x2={tx + Math.cos(((a + b) * Math.PI) / 180) * 34} y2={ty - hh + Math.sin(((a + b) * Math.PI) / 180) * 34} stroke="#4a2e74" strokeWidth={2.5} strokeLinecap="round" />
            ))}
            <circle cx={tx} cy={ty - hh} r={3} fill="#ff4a6a" opacity={0.5 + 0.5 * Math.sin(t * 4 + k)} />
          </g>
        );
      })}
    {BUILDINGS.map((b, i) => {
      const top = y - b.h;
      let shape: React.ReactNode;
      if (b.kind === "spire") {
        // snoet spir: smal stamme + zigzag-spiral
        const cx = b.x + b.w / 2;
        const pts: string[] = [];
        for (let k = 0; k <= 14; k++) {
          const yy = top + 40 + (k / 14) * 130;
          const ww = 6 + (k / 14) * 22;
          pts.push(`${cx + (k % 2 ? ww : -ww)},${yy}`);
        }
        shape = (
          <g>
            <rect x={cx - 34} y={top + 170} width={68} height={b.h - 170} fill={`url(#${id}bg)`} />
            <polygon points={`${cx},${top} ${cx + 30},${top + 175} ${cx - 30},${top + 175}`} fill={`url(#${id}bg)`} />
            <polyline points={pts.join(" ")} fill="none" stroke="#ffcf7a" strokeWidth={3} opacity={0.65} />
            <circle cx={cx} cy={top - 6} r={5} fill="#ffd27a" />
          </g>
        );
      } else if (b.kind === "dome") {
        const cx = b.x + b.w / 2;
        shape = (
          <g>
            <rect x={b.x} y={top + 70} width={b.w} height={b.h - 70} fill={`url(#${id}bg)`} />
            <ellipse cx={cx} cy={top + 72} rx={b.w * 0.42} ry={58} fill={`url(#${id}bg)`} />
            <rect x={cx - 4} y={top - 6} width={8} height={24} fill="#3a2463" />
          </g>
        );
      } else if (b.kind === "tower") {
        shape = (
          <g>
            <rect x={b.x + b.w * 0.2} y={top} width={b.w * 0.6} height={b.h} fill={`url(#${id}bg)`} />
            <line x1={b.x + b.w / 2} y1={top} x2={b.x + b.w / 2} y2={top - 40} stroke="#4a2e74" strokeWidth={3} />
            <circle cx={b.x + b.w / 2} cy={top - 40} r={3.5} fill="#ff4a6a" opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 2))} />
          </g>
        );
      } else if (b.kind === "crane") {
        const cx = b.x + b.w / 2;
        shape = (
          <g stroke="#3a2463" strokeWidth={4} fill="none">
            <line x1={cx} y1={y} x2={cx} y2={top} />
            <line x1={cx - 50} y1={top + 8} x2={cx + 140} y2={top + 8} />
            <line x1={cx} y1={top - 18} x2={cx + 140} y2={top + 8} strokeWidth={2} />
            <line x1={cx + 110} y1={top + 8} x2={cx + 110} y2={top + 60} strokeWidth={1.5} />
            <circle cx={cx} cy={top - 18} r={3.5} fill="#ff4a6a" stroke="none" opacity={0.5 + 0.5 * Math.sin(t * 3 + i)} />
          </g>
        );
      } else if (b.kind === "chimney") {
        shape = (
          <g>
            <rect x={b.x + 6} y={top + 80} width={b.w - 12} height={b.h - 80} fill={`url(#${id}bg)`} />
            <rect x={b.x + b.w / 2 - 10} y={top} width={20} height={90} fill={`url(#${id}bg)`} />
            <rect x={b.x + b.w / 2 + 16} y={top + 20} width={16} height={70} fill={`url(#${id}bg)`} />
          </g>
        );
      } else {
        shape = <rect x={b.x} y={top} width={b.w} height={b.h} fill={`url(#${id}bg)`} />;
      }
      // vinduer
      const wins: React.ReactNode[] = [];
      if (b.kind === "box" || b.kind === "tower") {
        const x0 = b.kind === "tower" ? b.x + b.w * 0.2 : b.x;
        const ww = b.kind === "tower" ? b.w * 0.6 : b.w;
        const cols = Math.max(1, Math.floor(ww / 16));
        const rows = Math.floor((b.h - 14) / 18);
        for (let r = 0; r < rows; r++)
          for (let c = 0; c < cols; c++) {
            const rr = rnd(`w${i}_${r}_${c}`);
            if (rr < 0.5) continue;
            const wx = x0 + 6 + c * ((ww - 12) / cols);
            const on = clamp((lit - (wx + 200) / 1500) * 6) * (rr > 0.62 ? 1 : 0.45);
            if (on <= 0.02) continue;
            const warm = rnd(`wc${i}_${r}_${c}`) > 0.3;
            wins.push(<rect key={`${r}_${c}`} x={wx} y={top + 10 + r * 18} width={6} height={8} fill={warm ? "#ffcf8a" : "#ff9ccc"} opacity={on * (0.75 + 0.25 * Math.sin(t * 2 + r + c))} />);
          }
      }
      return (
        <g key={i}>
          {shape}
          <rect x={b.x} y={top} width={b.w} height={Math.min(24, b.h)} fill={`url(#${id}rim)`} opacity={b.kind === "box" ? 0.45 : 0} />
          {wins}
        </g>
      );
    })}
  </g>
);
