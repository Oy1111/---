import React from "react";
import { SceneProps } from "./types";
import { Sparkle, camT } from "../ab/parts";
import { WORDS } from "../data/timing";
import { at, ap, kf, pulse, rnd } from "../lib";

const HD = "M 0,0.32 C -0.5,-0.05 -0.55,-0.42 -0.27,-0.48 C -0.1,-0.51 0,-0.38 0,-0.3 C 0,-0.38 0.1,-0.51 0.27,-0.48 C 0.55,-0.42 0.5,-0.05 0,0.32 Z";

/** Flamme i airbrush (lag af dråbeformer). (x,y) = bund-midte. */
const Flame: React.FC<{ x: number; y: number; s: number; t: number; hot: number }> = ({ x, y, s, t, hot }) => {
  const layers = [
    { c: "#d8407f", w: 1.0, h: 1.0, o: 0.85 },
    { c: "#ff7a5a", w: 0.75, h: 0.82, o: 0.9 },
    { c: "#ffad7a", w: 0.5, h: 0.62, o: 0.95 },
    { c: "#fff2c8", w: 0.26, h: 0.38, o: 1 },
  ];
  return (
    <g transform={`translate(${x},${y}) scale(${s * (1 + hot * 0.25)})`}>
      <ellipse cx={0} cy={-60} rx={260} ry={200} fill="url(#rGlowA)" opacity={0.7 + hot * 0.3} />
      {layers.map((l, i) => {
        const f = Math.sin(t * (9 + i * 2) + i) * 12;
        const f2 = Math.sin(t * (13 + i) + i * 2) * 10;
        const w = 120 * l.w;
        const h = 300 * l.h * (1 + 0.06 * Math.sin(t * 11 + i));
        return <path key={i} d={`M ${-w},0 C ${-w * 1.1},${-h * 0.4} ${-w * 0.3 + f},${-h * 0.6} ${f2},${-h} C ${w * 0.4 + f},${-h * 0.6} ${w * 1.1},${-h * 0.4} ${w},0 C ${w * 0.6},${w * 0.5} ${-w * 0.6},${w * 0.5} ${-w},0 Z`} fill={l.c} opacity={l.o} filter={i === 0 ? "url(#b8)" : "url(#b2)"} />;
      })}
    </g>
  );
};

/** 13 · ISHJERTET – "Stadig koldt hjerte, ka' ikk' tøes op, nah-nah": ishjerte over en flamme; TØES OP = varmebølger, det smelter ikke; NAH-NAH = hjertet ryster nej. */
export const S13Ishjertet: React.FC<SceneProps> = ({ t, lt }) => {
  const tK = at("koldt", 13);
  const tH = at("hjerte,", 13);
  const tT = at("tøes", 13);
  const tN = WORDS.filter((w) => w.l === 13).slice(-1)[0].t;
  const frost = ap(t, tK, 0.4);
  const beat = pulse(t, tH, 0.35);
  const heat = ap(t, tT - 0.1, 0.3) * (1 - ap(t, tN + 0.9, 0.5));
  // to "nej"-rystelser
  const shake = [tN, tN + 0.42].reduce((a, s) => a + (t > s && t < s + 0.4 ? Math.sin(((t - s) / 0.4) * Math.PI * 2) * 14 * (1 - (t - s) / 0.4) : 0), 0);
  const hy = 1190 + Math.sin(t * 2.2) * 12;
  const S = 560 * (1 + beat * 0.06);
  const z = kf(lt, [[0, 1.12], [1.5, 1.0], [3.45, 1.06]]);
  return (
    <g>
      <defs>
        <radialGradient id="s13bg" cx="0.5" cy="0.6" r="0.75">
          <stop offset="0" stopColor="#2a1a5a" />
          <stop offset="0.6" stopColor="#120a30" />
          <stop offset="1" stopColor="#05030c" />
        </radialGradient>
        <linearGradient id="s13ice" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#ffffff" />
          <stop offset="0.3" stopColor="#c8ecff" />
          <stop offset="0.6" stopColor="#6ab4ff" />
          <stop offset="1" stopColor="#2a4ab0" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#s13bg)" />
      <rect width={1080} height={1920} fill="#ff6a3a" opacity={heat * 0.12} style={{ mixBlendMode: "screen" }} />
      {/* frost-partikler */}
      {Array.from({ length: 40 }).map((_, i) => {
        const y = (rnd("fy" + i) * 2200 + t * (40 + rnd("fv" + i) * 60)) % 2000;
        return <circle key={i} cx={rnd("fx" + i) * 1080 + Math.sin(t + i) * 20} cy={y} r={2 + rnd("fr" + i) * 4} fill="#d8f1ff" opacity={0.3 + frost * 0.4} />;
      })}
      <g transform={camT(540, 1200, z, 1)}>
        <Flame x={540} y={1800} s={1.05} t={t} hot={heat} />
        {/* varmebølger */}
        {heat > 0 &&
          Array.from({ length: 5 }).map((_, i) => {
            const k = ((t * 0.9 + i / 5) % 1);
            const yy = 1600 - k * 380;
            return <path key={i} d={`M ${380 + i * 8},${yy} q 40,-26 80,0 t 80,0 t 80,0 t 80,0`} stroke="#ffad7a" strokeWidth={6} fill="none" opacity={heat * (1 - k) * 0.7} filter="url(#b2)" />;
          })}
        <g transform={`translate(540,${hy}) rotate(${shake})`}>
          <circle cx={0} cy={0} r={S * 0.75} fill="url(#rGlowB)" opacity={0.6 + beat * 0.4} />
          <g transform={`scale(${S})`}>
            <path d={HD} fill="url(#s13ice)" opacity={0.92} />
            {/* facetter */}
            {[
              [-0.27, -0.48], [0, -0.3], [0.27, -0.48], [0.46, -0.2], [0.3, 0.05], [0, 0.32], [-0.3, 0.05], [-0.46, -0.2],
            ].map(([px, py], i) => (
              <line key={i} x1={0.02} y1={-0.12} x2={px} y2={py} stroke="#fff" strokeWidth={0.006} opacity={0.55} />
            ))}
            <path d="M -0.27,-0.48 L -0.3,0.05 L 0,0.32 M 0.27,-0.48 L 0.3,0.05" stroke="#fff" strokeWidth={0.004} fill="none" opacity={0.35} />
            <path d="M -0.36,-0.36 L -0.18,-0.42 L -0.1,-0.24 Z" fill="#fff" opacity={0.6} />
            <path d="M 0.12,-0.36 L 0.26,-0.4 L 0.3,-0.26 L 0.18,-0.2 Z" fill="#fff" opacity={0.35} />
            {/* revner */}
            <path d="M -0.05,-0.05 L -0.12,0.06 L -0.08,0.14 M -0.12,0.06 L -0.2,0.1" stroke="#e8f8ff" strokeWidth={0.005} fill="none" opacity={0.7} />
            <path d={HD} fill="none" stroke="#e8f8ff" strokeWidth={0.008} />
            {/* frost på kanten */}
            <path d={HD} fill="none" stroke="#fff" strokeWidth={0.03} opacity={frost * 0.5} strokeDasharray="0.01 0.02" />
          </g>
          {/* istapper */}
          {[-110, -40, 30, 95].map((dx, i) => (
            <path key={i} d={`M ${dx - 14},${S * 0.25 - Math.abs(dx) * 0.55} L ${dx},${S * 0.25 - Math.abs(dx) * 0.55 + 50 + i * 8} L ${dx + 14},${S * 0.25 - Math.abs(dx) * 0.55} Z`} fill="#c8ecff" opacity={0.85 * frost} />
          ))}
          {Array.from({ length: 8 }).map((_, i) => (
            <Sparkle key={i} x={Math.cos(i * 0.8 + t) * S * 0.45} y={-S * 0.12 + Math.sin(i * 1.3 + t) * S * 0.25} s={14 + 12 * Math.abs(Math.sin(t * 3 + i))} o={0.5 + frost * 0.5} rot={i * 20} c="#e8f8ff" />
          ))}
        </g>
        {/* dråber der fordamper (smelter ikke) */}
        {heat > 0 &&
          Array.from({ length: 6 }).map((_, i) => {
            const k = (t * 1.3 + i / 6) % 1;
            return <circle key={i} cx={470 + i * 26} cy={1300 + k * 160} r={6 * (1 - k)} fill="#c8ecff" opacity={heat * (1 - k)} />;
          })}
        <circle cx={540} cy={hy} r={700 * pulse(t, tK, 0.4) + 1} fill="url(#rGlowB)" opacity={pulse(t, tK, 0.4) * 0.6} />
      </g>
    </g>
  );
};
