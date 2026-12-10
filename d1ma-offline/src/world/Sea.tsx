import React from "react";
import { rnd, clamp, smooth } from "../lib";
import { TL } from "../data/events";
import { HORIZON, MOON } from "./Sky";

const X0 = -1400, X1 = 6600, Y1 = 5200;

/** perspektiv: hvor "tæt" en vandlinje er (0 ved horisonten, 1 ved båden) */


const WAVES = Array.from({ length: 260 }).map((_, i) => {
  const d = Math.pow(rnd(`wd${i}`), 1.6) * 2.4;
  return {
    y: HORIZON + 6 + d * 1500,
    x: X0 + rnd(`wx${i}`) * (X1 - X0),
    len: 60 + d * 260 + rnd(`wl${i}`) * 120,
    ph: rnd(`wp${i}`) * 6.28,
    d,
  };
});

const GLIT = Array.from({ length: 520 }).map((_, i) => {
  const d = Math.pow(rnd(`gd${i}`), 1.25) * 2.3;
  return { d, u: rnd(`gu${i}`) * 2 - 1, s: rnd(`gs${i}`), ph: rnd(`gp${i}`) * 6.28 };
});

export const Sea: React.FC<{ t: number; frame: number }> = ({ t, frame }) => {
  // "Uhh-ahh": månens spejling splintres og samles igen
  const sh = t - TL.uhh;
  const shatter = sh > 0 && sh < 2.6 ? Math.sin(Math.min(1, sh / 0.25) * Math.PI * 0.5) * Math.exp(-sh * 1.3) : 0;
  const off = smooth((t - TL.offline) / 0.4);
  const fr = Math.floor(frame / 2);
  return (
    <g>
      <rect x={X0} y={HORIZON} width={X1 - X0} height={Y1 - HORIZON} fill="url(#gSea)" />
      {/* bred blank stribe under månen */}
      <path d={`M${MOON.x - 40},${HORIZON} L${MOON.x + 40},${HORIZON} L${MOON.x + 900},${Y1} L${MOON.x - 900},${Y1}Z`} fill="url(#gGlitter)" opacity={0.75} />
      {/* bølgelinjer */}
      <g>
        {WAVES.map((w, i) => {
          const dx = Math.sin(t * (0.6 + w.d * 0.2) + w.ph) * 30 * (0.3 + w.d);
          const wob = Math.sin(t * 1.3 + w.ph) * (2 + w.d * 5);
          return (
            <path
              key={i}
              d={`M${w.x + dx},${w.y} q${w.len * 0.5},${-6 - w.d * 7 + wob} ${w.len},0`}
              stroke={w.d > 1.2 ? "#28466e" : "#1f3a60"}
              strokeWidth={1 + w.d * 2.4}
              fill="none"
              opacity={0.25 + 0.25 * Math.sin(t * 0.8 + w.ph)}
            />
          );
        })}
      </g>
      {/* månens glitrende sti */}
      <g>
        {GLIT.map((g, i) => {
          const y = HORIZON + 4 + g.d * 1500;
          const half = 26 + g.d * 520;
          const xx = MOON.x + g.u * half * (0.4 + 0.6 * Math.abs(g.u)) + Math.sin(t * 2 + g.ph) * 10 * g.d + shatter * Math.sin(g.ph * 3 + sh * 6) * 260 * (0.3 + g.d);
          const on = rnd(`gl${i}-${fr}`) < 0.55 + 0.35 * (1 - Math.abs(g.u));
          if (!on) return null;
          const len = 5 + g.d * 44 * (0.5 + g.s);
          const th = 1.2 + g.d * 3.6 * (0.4 + g.s * 0.6);
          return <rect key={i} x={xx - len / 2} y={y - th / 2} width={len} height={th} rx={th / 2} fill={g.s > 0.85 ? "#ffffff" : "#c7d9ef"} opacity={(0.35 + 0.6 * (1 - Math.abs(g.u))) * (1 - shatter * 0.3)} />;
        })}
      </g>
      {/* kølvand bag agterenden (højre) */}
      <Wake t={t} off={off} />
    </g>
  );
};

const Wake: React.FC<{ t: number; off: number }> = ({ t }) => {
  const sp = 1 + smooth((t - TL.sejl) / 1.2) * 1.2 + smooth((t - TL.stride) / 0.8) * 0.8 - smooth((t - TL.hold) / 1.5) * 1.6;
  return (
    <g>
      {Array.from({ length: 16 }).map((_, i) => {
        const k = ((i / 16 + t * 0.09 * sp) % 1);
        const x = 4290 + k * 2200;
        const spread = 30 + k * 520;
        const op = (1 - k) * 0.55 * clamp(sp, 0, 2) * 0.6;
        return (
          <g key={i} opacity={op}>
            <path d={`M${x},${2935 - spread * 0.5} q60,-8 130,4`} stroke="#c9d8ea" strokeWidth={4 + k * 6} fill="none" strokeLinecap="round" />
            <path d={`M${x},${2935 + spread * 0.6} q60,8 130,-4`} stroke="#c9d8ea" strokeWidth={4 + k * 8} fill="none" strokeLinecap="round" />
            <ellipse cx={x + 40} cy={2935 + Math.sin(i * 5) * spread * 0.3} rx={50 + k * 70} ry={5 + k * 8} fill="#9fb6d4" opacity={0.35} />
          </g>
        );
      })}
    </g>
  );
};
