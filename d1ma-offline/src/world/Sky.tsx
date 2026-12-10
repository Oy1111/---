import React from "react";
import { rnd, clamp, smooth, ramp, lerp } from "../lib";
import { TL } from "../data/events";

export const HORIZON = 1500;
export const MOON = { x: 1700, y: 560, r: 118 };
const X0 = -1400, X1 = 6600, Y0 = -1600;

const STARS = Array.from({ length: 320 }).map((_, i) => ({
  x: X0 + rnd(`sx${i}`) * (X1 - X0),
  y: Y0 + Math.pow(rnd(`sy${i}`), 0.8) * (HORIZON - 40 - Y0),
  r: 0.8 + Math.pow(rnd(`sr${i}`), 3) * 3.2,
  ph: rnd(`sp${i}`) * 6.28,
  sp: 1 + rnd(`ss${i}`) * 3,
}));

/** kystlinjen (Danmark) – bygninger og lys langs horisonten til venstre */
const COAST = (() => {
  const b: { x: number; w: number; h: number; kind: number }[] = [];
  let x = 3560;
  let i = 0;
  while (x < 6600) {
    const w = 18 + rnd(`cw${i}`) * 46;
    const near = 1 - clamp((x - 3600) / 2400) * 0.4;
    const h = (6 + rnd(`ch${i}`) * 26 + (rnd(`ct${i}`) < 0.12 ? 40 : 0)) * near;
    b.push({ x, w, h, kind: rnd(`ck${i}`) < 0.08 ? 1 : 0 });
    x += w + rnd(`cg${i}`) * 10;
    i++;
  }
  return b;
})();
const CLIGHTS = Array.from({ length: 340 }).map((_, i) => ({
  x: 3580 + rnd(`lx${i}`) * 3000,
  y: HORIZON - 2 - Math.pow(rnd(`ly${i}`), 2) * 24,
  r: 0.8 + rnd(`lr${i}`) * 1.8,
  warm: rnd(`lw${i}`) < 0.75,
}));

export const Sky: React.FC<{ t: number }> = ({ t }) => {
  // "landet": kysten slukker fra højre mod venstre og synker bag horisonten
  const land = smooth((t - TL.landet + 0.15) / 1.6);
  const sink = land * 22;
  // stjerneskud på "kradser af"
  const shoot = t - TL.kradser;
  // tåge kryber ind fra horisonten
  const fogK = smooth((t - TL.natten) / 3.5);
  return (
    <g>
      <rect x={X0} y={Y0} width={X1 - X0} height={HORIZON - Y0 + 4} fill="url(#gSky)" />
      {/* stjerner */}
      <g>
        {STARS.map((s, i) => {
          const tw = 0.55 + 0.45 * Math.sin(t * s.sp + s.ph);
          const hide = s.y > HORIZON - 420 ? fogK * 0.85 : fogK * 0.3;
          return <circle key={i} cx={s.x} cy={s.y} r={s.r} fill="#e8f0ff" opacity={(0.25 + 0.6 * tw) * (1 - hide)} />;
        })}
      </g>
      {/* månens halo og måne */}
      <circle cx={MOON.x} cy={MOON.y} r={980} fill="url(#gMoonHalo)" />
      <circle cx={MOON.x} cy={MOON.y} r={MOON.r * 1.5} fill="#e6eefa" opacity={0.18} />
      <circle cx={MOON.x} cy={MOON.y} r={MOON.r} fill="url(#gMoon)" />
      <g opacity={0.16} fill="#7d8894">
        <ellipse cx={MOON.x - 34} cy={MOON.y - 22} rx={30} ry={24} />
        <ellipse cx={MOON.x + 28} cy={MOON.y + 16} rx={40} ry={30} />
        <ellipse cx={MOON.x + 44} cy={MOON.y - 46} rx={16} ry={13} />
        <ellipse cx={MOON.x - 20} cy={MOON.y + 56} rx={22} ry={15} />
        <circle cx={MOON.x - 62} cy={MOON.y + 20} r={9} />
      </g>
      {/* tynde skystriber i måneskin */}
      <g>
        {[0, 1, 2, 3, 4, 5].map((i) => {
          const y = 760 + i * 110 + Math.sin(i * 2.1) * 40;
          const x = ((i * 913 + t * (14 + i * 4)) % 5200) - 1000;
          return (
            <g key={i} opacity={0.5 - i * 0.05}>
              <ellipse cx={x} cy={y} rx={520 + i * 60} ry={14 + i * 3} fill="#9db3d1" opacity={0.18} />
              <ellipse cx={x + 140} cy={y + 8} rx={300} ry={7} fill="#d2deed" opacity={0.16} />
              <ellipse cx={x + 2400} cy={y + 40} rx={460} ry={12} fill="#9db3d1" opacity={0.12} />
            </g>
          );
        })}
      </g>
      {/* stjerneskud */}
      {shoot > -0.05 && shoot < 2.2 &&
        [0, 1, 2, 3].map((i) => {
          const d = shoot - i * 0.32;
          if (d < 0 || d > 0.7) return null;
          const k = d / 0.7;
          const sx = 2300 + i * 520 - i * i * 80, sy = -200 + i * 140;
          const ex = sx - 900, ey = sy + 620;
          const hx = lerp(sx, ex, k), hy = lerp(sy, ey, k);
          const tx = lerp(sx, ex, Math.max(0, k - 0.35)), ty = lerp(sy, ey, Math.max(0, k - 0.35));
          return (
            <g key={i} opacity={Math.sin(k * Math.PI)}>
              <line x1={tx} y1={ty} x2={hx} y2={hy} stroke="#e9f3ff" strokeWidth={5} strokeLinecap="round" opacity={0.85} />
              <circle cx={hx} cy={hy} r={9} fill="#fff" />
              <circle cx={hx} cy={hy} r={40} fill="url(#gCoolGlow)" opacity={0.6} />
            </g>
          );
        })}
      {/* kysten (Danmark) – bag agterenden, båden sejler væk fra den */}
      <g transform={`translate(0,${sink})`}>
        <ellipse cx={5000} cy={HORIZON - 10} rx={1700} ry={120} fill="url(#gWarmGlow)" opacity={0.22 * (1 - land)} />
        {COAST.map((b, i) => {
          const off = clamp((land * 3200 - (b.x - 3560)) / 300);
          return (
            <g key={i}>
              <rect x={b.x} y={HORIZON - b.h} width={b.w} height={b.h + 4} fill="#03070f" />
              {b.kind === 1 && <rect x={b.x + b.w / 2 - 3} y={HORIZON - b.h - 34} width={6} height={34} fill="#03070f" />}
              {b.kind === 1 && <circle cx={b.x + b.w / 2} cy={HORIZON - b.h - 36} r={2.4} fill="#ff4a4a" opacity={(Math.sin(t * 3 + i) > 0 ? 0.9 : 0.25) * (1 - off)} />}
            </g>
          );
        })}
        {CLIGHTS.map((l, i) => {
          const off = clamp((land * 3200 - (l.x - 3580)) / 260);
          const op = (0.55 + 0.4 * Math.sin(t * 5 + i)) * (1 - off);
          return (
            <g key={i}>
              <circle cx={l.x} cy={l.y} r={l.r * 1.3} fill={l.warm ? "#ffc98a" : "#dfeaff"} opacity={op} />
              {i % 3 === 0 && <rect x={l.x - 1} y={HORIZON + 6} width={2.4} height={30 + (i % 7) * 6} fill={l.warm ? "#ffc98a" : "#dfeaff"} opacity={op * 0.35} />}
            </g>
          );
        })}
        {/* fyrtårn */}
        <g transform={`translate(3640,${HORIZON})`}>
          <path d="M-9,0 L-6,-66 L6,-66 L9,0Z" fill="#c8d3e2" opacity={0.8} />
          <rect x={-6} y={-46} width={12} height={8} fill="#c8202a" opacity={0.8} />
          <rect x={-7} y={-76} width={14} height={10} fill="#11192a" />
          {(() => {
            const a = t * 1.7;
            const on = 1 - clamp((land - 0.55) / 0.2);
            const dir = Math.cos(a);
            return (
              <g opacity={on}>
                <circle cx={0} cy={-71} r={30} fill="url(#gWarmGlow)" opacity={0.5 + 0.5 * Math.abs(dir)} />
                <path d={`M0,-71 L${dir * 900},${-71 - 40} L${dir * 900},${-71 + 30}Z`} transform="scale(1,0.6)" fill="#ffe2b0" opacity={0.1 * Math.abs(dir)} />
              </g>
            );
          })()}
        </g>
      </g>
      {/* horisont-dis */}
      <rect x={X0} y={HORIZON - 70} width={X1 - X0} height={110} fill="url(#gHorizonGlow)" />
      {/* tågebanker over horisonten */}
      {fogK > 0 &&
        [0, 1, 2, 3, 4, 5, 6].map((i) => {
          const x = -600 + i * 1000 + Math.sin(t * 0.2 + i) * 120 + t * 12;
          return <ellipse key={i} cx={x} cy={HORIZON - 30 + Math.sin(i * 3) * 30} rx={900} ry={220} fill="url(#gFog)" opacity={fogK * 0.9} />;
        })}
    </g>
  );
};

/** Tåge, der kryber ind over vandet og til sidst sluger båden (spøgelse) */
export const Fog: React.FC<{ t: number }> = ({ t }) => {
  const k = smooth((t - TL.natten) / 4.5);
  const ghost = smooth((t - TL.spoegelse + 0.6) / 2.2);
  if (k <= 0) return null;
  return (
    <g>
      {Array.from({ length: 12 }).map((_, i) => {
        const row = i % 4;
        const y = 1650 + row * 420 + lerp(-500, 0, k) * (1 - row / 4);
        const x = -800 + (i * 977) % 6200 + Math.sin(t * 0.3 + i) * 160 + t * (10 + row * 6);
        return <ellipse key={i} cx={x % 6400} cy={y} rx={1100 + row * 200} ry={180 + row * 50} fill="url(#gFog)" opacity={k * (0.5 + 0.35 * ghost) * (row === 3 ? 0.7 : 1)} />;
      })}
      {ghost > 0 && <rect x={-1400} y={-1600} width={8000} height={6000} fill="#9db3d1" opacity={ghost * 0.18} />}
      {ramp(t, TL.spoegelse, 1) > 0 && null}
    </g>
  );
};
