import React from "react";
import { C, PaperDefs, Paper, Layer, rough, rect, lin, ease, wob, rng, smooth, mix } from "../lib/paper";
import { at, atL, SceneProps } from "../timeline";

/** Frostkrystal (6 grene med sidegrene). */
const Frost: React.FC<{ x: number; y: number; s: number; g: number; rot: number }> = ({ x, y, s, g, rot }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s * g})`} stroke="#e8f4ff" strokeWidth={3 / Math.max(0.3, s)} strokeLinecap="round" opacity={0.75 * Math.min(1, g * 2)}>
    {Array.from({ length: 6 }).map((_, i) => (
      <g key={i} transform={`rotate(${i * 60})`}>
        <line x1={0} y1={0} x2={0} y2={-40} />
        <line x1={0} y1={-16} x2={-10} y2={-26} />
        <line x1={0} y1={-16} x2={10} y2={-26} />
        <line x1={0} y1={-28} x2={-7} y2={-35} />
        <line x1={0} y1={-28} x2={7} y2={-35} />
      </g>
    ))}
  </g>
);

export const S08Kulde: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const QUIET = atL("og", 23) - 0.15; // "og dengang …"
  const k2 = lin(now, QUIET, t1);
  const move = ease(lin(now, QUIET - 0.2, QUIET + 0.8));
  const cam = { x: mix(0, 260, move) + wob(t, 0.08, 6), y: mix(0, -420, move) + wob(t, 0.06, 5), z: 1.02 + move * 0.75 + k2 * 0.08 };
  const cold = ease(lin(now, at("kolde") - 0.15, at("kolde") + 1.4));
  const tearP = ease(lin(now, QUIET + 0.5, t1 + 0.1));
  const dim = lin(now, QUIET, t1) * 0.35;
  const r = rng(2600);
  const frosts = Array.from({ length: 34 }).map(() => ({ x: r() * 1080, y: 700 + r() * 1200, s: 0.4 + r() * 1.1, d: r(), rot: r() * 60 }));
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <rect width={1080} height={1920} fill="#0d1a2a" />
      {/* fliser */}
      <Layer depth={0.1} cam={cam} sh={0}>
        {Array.from({ length: 12 }).map((_, row) =>
          Array.from({ length: 8 }).map((_, col) => (
            <Paper key={row + "-" + col} d={rough(rect(col * 140 - 20, 640 + row * 140, 132, 132), 2610 + row * 9 + col, 0.8, 30)} fill={mix(0, 1, cold) > 0.5 ? "#3f5f86" : "#2c4566"} edge={0.15} opacity={0.9} />
          )),
        )}
        {/* hylde med fotoet */}
        <Paper d={rough(rect(620, 900, 340, 20), 2620, 1)} fill={C.cream2} edge={0.3} />
        <g transform="translate(790 790) rotate(4)">
          {/* fotoet af hende som lille: revner langsomt */}
          <g transform={`translate(${-tearP * 14} ${tearP * 6}) rotate(${-tearP * 5})`}>
            <path d={rough([[-90, -110], [0, -110], [6, -40], [-4, 20], [4, 110], [-90, 110]], 2630, 0.6, 10)} fill={C.cream} />
            <path d={rough([[-78, -96], [0, -96], [5, -40], [-4, 20], [3, 96], [-78, 96]], 2631, 0.6, 10)} fill="#8fa6c2" />
            <circle cx={-10} cy={-30} r={30} fill={C.skin} />
            <path d={smooth([[-42, -36], [-38, -66], [0, -72], [0, -40], [-20, -52]])} fill="#1d1513" />
            <path d="M-42 -30 Q -60 10 -50 40" stroke="#1d1513" strokeWidth={10} fill="none" />
            <Paper d={rough([[-60, 10], [0, 4], [4, 96], [-70, 96]], 2632, 0.8)} fill={C.lamp} />
          </g>
          <g transform={`translate(${tearP * 14} ${-tearP * 4}) rotate(${tearP * 6})`}>
            <path d={rough([[0, -110], [90, -110], [90, 110], [4, 110], [-4, 20], [6, -40]], 2633, 0.6, 10)} fill={C.cream} />
            <path d={rough([[0, -96], [78, -96], [78, 96], [3, 96], [-4, 20], [5, -40]], 2634, 0.6, 10)} fill="#8fa6c2" />
            <circle cx={-10} cy={-30} r={30} fill={C.skin} />
            <path d="M10 -30 Q 30 10 20 40" stroke="#1d1513" strokeWidth={10} fill="none" />
            <Paper d={rough([[0, 4], [60, 10], [70, 96], [4, 96]], 2635, 0.8)} fill={C.lamp} />
          </g>
          <Frost x={-50} y={80} s={0.9} g={lin(now, QUIET + 0.3, t1)} rot={10} />
        </g>
      </Layer>
      {/* badekarret med koldt vand */}
      <Layer depth={0.45} cam={cam} sh={3}>
        <Paper d={rough([[60, 1420], [1020, 1420], [980, 1760], [100, 1760]], 2640, 2)} fill="#d8e2ee" edge={0.35} />
        {[0, 1, 2].map((i) => {
          const pts: [number, number][] = [];
          for (let x = 80; x <= 1000; x += 40) pts.push([x, 1440 + i * 26 + Math.sin(x * 0.02 + t * (1.4 + i * 0.4)) * 6]);
          pts.push([980, 1540], [100, 1540]);
          return <path key={i} d={smooth(pts, true)} fill={["#9ec3e6", "#7aa6d4", "#5c8cc0"][i]} opacity={0.85} />;
        })}
        <Paper d={rough(rect(40, 1400, 1000, 36), 2641, 1.4)} fill="#eef3f8" edge={0.4} />
        {/* vandhane */}
        <Paper d={rough([[860, 1300], [900, 1300], [900, 1360], [960, 1360], [960, 1400], [860, 1400]], 2642, 1)} fill="#aab6c4" edge={0.4} />
        {/* dryp */}
        {[0, 1].map((i) => {
          const ph = ((now * 0.9 + i * 0.5) % 1);
          return <circle key={i} cx={940} cy={1404 + ph * 50} r={6} fill="#cfe6ff" opacity={1 - ph} />;
        })}
      </Layer>
      {/* frost der kryber ud over det hele på "kolde" */}
      <Layer depth={0.7} cam={cam} sh={0}>
        {frosts.map((f, i) => <Frost key={i} x={f.x} y={f.y} s={f.s} g={lin(cold, f.d * 0.6, f.d * 0.6 + 0.4)} rot={f.rot + t * 3} />)}
        {/* ånde-damp */}
        {[0, 1, 2].map((i) => {
          const ph = (now * 0.4 + i / 3) % 1;
          return <ellipse key={i} cx={300 + i * 200 + ph * 60} cy={1300 - ph * 200} rx={60 + ph * 80} ry={30 + ph * 30} fill="#e8f4ff" opacity={0.12 * Math.sin(ph * Math.PI) * cold} />;
        })}
      </Layer>
      <rect width={1080} height={1920} fill="#9fc7ff" opacity={cold * 0.08} style={{ mixBlendMode: "screen" }} />
      <rect width={1080} height={1920} fill="#000" opacity={dim} />
    </svg>
  );
};
