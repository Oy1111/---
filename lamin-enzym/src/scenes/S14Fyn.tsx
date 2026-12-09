import React from "react";
import { SceneProps } from "./types";
import { Sparkle, camT } from "../ab/parts";
import { at, ap, clamp, easeInOut, kf, lerp, pulse, rnd } from "../lib";

/* Kortprojektion: lon/lat → billedkoordinater (centrum Fyn). */
const K = 1374;
const C0 = [10.25, 55.33];
const P = (lon: number, lat: number): [number, number] => [540 + (lon - C0[0]) * 0.569 * K, 1150 + (C0[1] - lat) * K];
const poly = (pts: number[][]) => pts.map(([a, b]) => P(a, b).map((v) => v.toFixed(1)).join(",")).join(" ");
/** Lukket, blød kystlinje (Catmull-Rom → kubiske Bézier). */
const smooth = (pts: number[][], closed = true) => {
  const q = pts.map(([a, b]) => P(a, b));
  const n = q.length;
  const g = (i: number) => q[closed ? (i + n) % n : Math.max(0, Math.min(n - 1, i))];
  let d = `M ${q[0][0].toFixed(1)},${q[0][1].toFixed(1)}`;
  for (let i = 0; i < (closed ? n : n - 1); i++) {
    const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += ` C ${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`;
  }
  return d + (closed ? " Z" : "");
};

const FYN = [
  [9.73, 55.52], [9.85, 55.55], [10.0, 55.58], [10.15, 55.6], [10.3, 55.57], [10.42, 55.5], [10.47, 55.47], [10.52, 55.55], [10.58, 55.62], [10.65, 55.6],
  [10.68, 55.48], [10.75, 55.42], [10.8, 55.32], [10.79, 55.22], [10.72, 55.12], [10.62, 55.06], [10.45, 55.04], [10.28, 55.07], [10.15, 55.1], [10.02, 55.12],
  [9.95, 55.2], [9.9, 55.27], [9.8, 55.36], [9.7, 55.45],
];
const JYL = [[9.2, 55.9], [9.75, 55.62], [9.72, 55.56], [9.62, 55.5], [9.68, 55.4], [9.6, 55.2], [9.5, 55.0], [9.2, 54.8]];
const SJ = [[11.6, 55.9], [11.15, 55.55], [11.1, 55.4], [11.15, 55.32], [11.2, 55.2], [11.25, 55.05], [11.6, 54.9]];
const SPROGO = [[10.94, 55.34], [10.98, 55.345], [10.99, 55.33], [10.95, 55.325]];
const E20 = [[9.76, 55.5], [9.95, 55.44], [10.2, 55.405], [10.4, 55.38], [10.6, 55.35], [10.8, 55.315], [10.96, 55.335], [11.13, 55.335]];

const pathLen = (pts: [number, number][]) => pts.slice(1).reduce((a, p, i) => a + Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]), 0);
const E20P = E20.map(([a, b]) => P(a, b));
const E20L = pathLen(E20P);
const along = (k: number): [number, number] => {
  let d = k * E20L;
  for (let i = 1; i < E20P.length; i++) {
    const s = Math.hypot(E20P[i][0] - E20P[i - 1][0], E20P[i][1] - E20P[i - 1][1]);
    if (d <= s) return [lerp(E20P[i - 1][0], E20P[i][0], d / s), lerp(E20P[i - 1][1], E20P[i][1], d / s)];
    d -= s;
  }
  return E20P[E20P.length - 1];
};

/** 14 · FYN – "Har det forrygende, tværs over Fyn med bagsædet": natkort over Fyn; lysspor ad motorvejen; FYN = navnet lyser; BAGSÆDET = over Storebæltsbroen. */
export const S14Fyn: React.FC<SceneProps> = ({ t, lt }) => {
  const tF = at("fyn", 14);
  const tB = at("bagsædet", 14);
  const tH = at("har", 14);
  const prog = easeInOut(clamp((t - tH) / (tB - tH + 0.15)));
  const [cxp, cyp] = along(prog);
  const label = ap(t, tF, 0.3);
  const z = kf(t, [[tH - 0.2, 1.55], [tF, 1.2], [tB + 0.2, 1.6]], easeInOut);
  const cx = lerp(lerp(P(9.95, 55.4)[0], 540, clamp((t - tH) / 1.6)), cxp, clamp((t - tF) / 0.8));
  const cy = lerp(1150, cyp, clamp((t - tF) / 0.8));
  const [ox, oy] = P(10.39, 55.4);
  const [bx, by] = P(10.97, 55.335);
  const dash = prog * E20L;
  return (
    <g>
      <defs>
        <radialGradient id="s14sea" cx="0.5" cy="0.45" r="0.8">
          <stop offset="0" stopColor="#140e3a" />
          <stop offset="1" stopColor="#05030f" />
        </radialGradient>
        <linearGradient id="s14land" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#6a3a9a" />
          <stop offset="0.6" stopColor="#3a2068" />
          <stop offset="1" stopColor="#24124a" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#s14sea)" />
      <g transform={camT(cx, cy, z, 1, -8)}>
        {/* havets airbrush-glimmer */}
        {Array.from({ length: 30 }).map((_, i) => (
          <ellipse key={i} cx={-400 + rnd("sx" + i) * 1900} cy={300 + rnd("sy" + i) * 1700} rx={60 + rnd("sr" + i) * 120} ry={6} fill="#7cc4ff" opacity={0.08 + 0.06 * Math.sin(t * 2 + i)} />
        ))}
        <path d={smooth(JYL, false)} fill="url(#s14land)" stroke="#c58cff" strokeWidth={3} opacity={0.75} />
        <path d={smooth(SJ, false)} fill="url(#s14land)" stroke="#c58cff" strokeWidth={3} opacity={0.75} />
        <polygon points={poly(SPROGO)} fill="url(#s14land)" stroke="#c58cff" strokeWidth={2} />
        <path d={smooth(FYN)} fill="#ff6fae" opacity={0.35 + label * 0.35} filter="url(#b24)" />
        <path d={smooth(FYN)} fill="url(#s14land)" stroke="#ff9fc8" strokeWidth={5} />
        {/* marker og skove som bløde airbrush-pletter */}
        {Array.from({ length: 22 }).map((_, i) => {
          const [px, py] = P(9.85 + rnd("mx" + i) * 0.85, 55.12 + rnd("my" + i) * 0.4);
          return <ellipse key={i} cx={px} cy={py} rx={30 + rnd("mr" + i) * 50} ry={18 + rnd("mq" + i) * 30} fill={i % 3 ? "#7a4aa8" : "#2a1650"} opacity={0.35} filter="url(#b8)" />;
        })}
        {/* byernes lys */}
        <circle cx={ox} cy={oy} r={70} fill="url(#rGlowA)" opacity={0.85} />
        {Array.from({ length: 40 }).map((_, i) => (
          <circle key={i} cx={ox + (rnd("ox" + i) - 0.5) * 90} cy={oy + (rnd("oy" + i) - 0.5) * 70} r={1.5 + rnd("or" + i) * 2.5} fill="#ffe8b0" opacity={0.6 + 0.4 * Math.sin(t * 5 + i)} />
        ))}
        {[[10.79, 55.31], [9.74, 55.5], [10.61, 55.06], [10.24, 55.1], [10.66, 55.45], [10.09, 55.56]].map(([a, b], i) => {
          const [px, py] = P(a, b);
          return <circle key={i} cx={px} cy={py} r={22} fill="url(#rGlowA)" opacity={0.7} />;
        })}
        <text x={ox} y={oy + 62} textAnchor="middle" fontFamily="Anton" fontSize={24} letterSpacing={4} fill="#ffe8b0" opacity={0.75}>ODENSE</text>
        {/* FYN-navnet */}
        <text x={P(10.25, 55.25)[0]} y={P(10.25, 55.25)[1]} textAnchor="middle" fontFamily="Anton" fontSize={120} letterSpacing={30} fill="#ffd6ea" opacity={0.18 + label * 0.82}>
          FYN
        </text>
        {label > 0 && <text x={P(10.25, 55.25)[0]} y={P(10.25, 55.25)[1]} textAnchor="middle" fontFamily="Anton" fontSize={120} letterSpacing={30} fill="#ff6fae" opacity={label * 0.6} filter="url(#b8)">FYN</text>}
        {/* motorvejen + lysspor */}
        <polyline points={E20P.map((p) => p.join(",")).join(" ")} stroke="#c58cff" strokeWidth={4} fill="none" opacity={0.5} />
        <polyline points={E20P.map((p) => p.join(",")).join(" ")} stroke="#ff4f8a" strokeWidth={22} fill="none" strokeDasharray={`${dash} 99999`} opacity={0.5} filter="url(#b8)" strokeLinecap="round" />
        <polyline points={E20P.map((p) => p.join(",")).join(" ")} stroke="#fff0f6" strokeWidth={6} fill="none" strokeDasharray={`${dash} 99999`} strokeLinecap="round" />
        {/* Storebæltsbroen: to pyloner og kabler */}
        <g transform={`translate(${bx},${by})`}>
          <line x1={-60} y1={-4} x2={60} y2={-4} stroke="#fff" strokeWidth={5} opacity={0.8} />
          {[-28, 28].map((dx) => (
            <g key={dx}>
              <rect x={dx - 4} y={-46} width={8} height={44} fill="#ffe8b0" />
              <circle cx={dx} cy={-46} r={4} fill="#ff4f8a" opacity={0.6 + 0.4 * Math.sin(t * 6 + dx)} />
            </g>
          ))}
          <path d="M -60,-4 Q -44,-30 -28,-46 Q 0,-10 28,-46 Q 44,-30 60,-4" stroke="#ffe8b0" strokeWidth={2} fill="none" opacity={0.8} />
          <circle cx={0} cy={-20} r={90} fill="url(#rGlowA)" opacity={0.25 + pulse(t, tB, 0.5) * 0.6} />
        </g>
        {/* bilen = lysende prik */}
        <circle cx={cxp} cy={cyp} r={34} fill="url(#rGlowW)" opacity={0.9} />
        <circle cx={cxp} cy={cyp} r={9} fill="#fff" />
        {pulse(t, tF, 0.5) > 0 && Array.from({ length: 8 }).map((_, i) => <Sparkle key={i} x={P(10.25, 55.25)[0] + Math.cos(i) * 160} y={P(10.25, 55.25)[1] - 40 + Math.sin(i * 2) * 60} s={26 * pulse(t, tF, 0.5)} rot={i * 25} />)}
      </g>
    </g>
  );
};
