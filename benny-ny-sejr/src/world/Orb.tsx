import React from "react";
import { clamp, easeOut, smooth } from "../lib";

/**
 * Gennemgående motiv: månen. Den bliver til GMT-uret, en guldmedalje, kloden – og til sidst solen.
 * mode-vægte (0..1) styres udefra. Tegnes i skærm-rum.
 */
export type OrbMix = { watch: number; medal: number; globe: number; spin: number; flip: number; twoTone: number; shine: number };

export const Orb: React.FC<{ t: number; x: number; y: number; r: number; m: OrbMix; dawn: number }> = ({ t, x, y, r, m, dawn }) => {
  const sx = Math.cos(m.flip * Math.PI); // flip om lodret akse
  const face = sx < 0; // bagsiden = medalje
  const moonA = 1 - Math.max(m.watch, m.globe);
  return (
    <g transform={`translate(${x},${y})`}>
      {/* glød */}
      <circle r={r * 2.6} fill={face || m.medal > 0.5 ? "url(#gGlowGold)" : "url(#gGlowBlue)"} opacity={0.55 * (1 - dawn * 0.7)} />
      <g transform={`scale(${Math.abs(sx) < 0.02 ? 0.02 : Math.abs(sx)},1)`}>
        {face ? (
          <Medal r={r} t={t} />
        ) : (
          <g>
            {moonA > 0 && <Moon r={r} a={moonA} />}
            {m.watch > 0 && <Watch r={r} t={t} a={m.watch} twoTone={m.twoTone} shine={m.shine} spin={m.spin} />}
            {m.globe > 0 && <Globe r={r} t={t} a={m.globe} spin={m.spin} />}
          </g>
        )}
      </g>
    </g>
  );
};

const Moon: React.FC<{ r: number; a: number }> = ({ r, a }) => (
  <g opacity={a}>
    <circle r={r} fill="url(#gMoon)" />
    {[
      [-0.3, -0.25, 0.22],
      [0.28, 0.1, 0.16],
      [-0.05, 0.38, 0.12],
      [0.4, -0.38, 0.09],
      [-0.48, 0.18, 0.08],
    ].map(([cx, cy, cr], i) => (
      <circle key={i} cx={cx * r} cy={cy * r} r={cr * r} fill="#b9b3a2" opacity={0.45} />
    ))}
    <circle r={r} fill="none" stroke="#fff" strokeWidth={3} opacity={0.4} />
  </g>
);

/** Stiliseret to-farvet GMT-ur: stål + rosé, to-farvet bezel, 24-timers viser. Intet logo. */
const Watch: React.FC<{ r: number; t: number; a: number; twoTone: number; shine: number; spin: number }> = ({ r, t, a, twoTone, shine, spin }) => {
  const R = r * 1.0;
  const gmt = t * 40 + spin * 720;
  const hr = 300 + t * 2;
  const min = 60 + t * 24;
  const sec = t * 360;
  const sweep = ((shine * 1.4) % 1.4) - 0.2;
  return (
    <g opacity={a}>
      {/* lænke op/ned (antydet) */}
      {[-1, 1].map((s) => (
        <g key={s}>
          {Array.from({ length: 4 }).map((_, i) => (
            <g key={i} transform={`translate(0,${s * (R * 1.08 + i * R * 0.26)})`}>
              <rect x={-R * 0.42} y={-R * 0.12} width={R * 0.26} height={R * 0.24} rx={6} fill="url(#gSteel)" />
              <rect x={-R * 0.14} y={-R * 0.12} width={R * 0.28} height={R * 0.24} rx={6} fill="url(#gRose)" />
              <rect x={R * 0.16} y={-R * 0.12} width={R * 0.26} height={R * 0.24} rx={6} fill="url(#gSteel)" />
            </g>
          ))}
        </g>
      ))}
      {/* kasse */}
      <circle r={R * 1.12} fill="url(#gSteel)" />
      {/* bezel: to farver (rosé/bordeaux top, sort/brun bund) */}
      <path d={`M${-R},0 A${R},${R} 0 0 1 ${R},0 L${R * 0.8},0 A${R * 0.8},${R * 0.8} 0 0 0 ${-R * 0.8},0Z`} fill={twoTone > 0.5 ? "#8a2a3a" : "#2a2a30"} />
      <path d={`M${-R},0 A${R},${R} 0 0 0 ${R},0 L${R * 0.8},0 A${R * 0.8},${R * 0.8} 0 0 1 ${-R * 0.8},0Z`} fill={twoTone > 0.5 ? "#3a2418" : "#2a2a30"} />
      <circle r={R} fill="none" stroke="url(#gRose)" strokeWidth={R * 0.05} />
      {Array.from({ length: 24 }).map((_, i) => (
        <rect key={i} x={-2} y={-R * 0.97} width={4} height={i % 3 === 0 ? R * 0.12 : R * 0.06} fill="#f2e6d8" transform={`rotate(${i * 15})`} />
      ))}
      {/* skive */}
      <circle r={R * 0.78} fill="#0c0d12" />
      <circle r={R * 0.78} fill="url(#gGlowW)" opacity={0.08} />
      {Array.from({ length: 12 }).map((_, i) => (
        <g key={i} transform={`rotate(${i * 30})`}>
          {i % 3 === 0 ? (
            <rect x={-R * 0.035} y={-R * 0.7} width={R * 0.07} height={R * 0.16} fill="url(#gRose)" />
          ) : (
            <circle cy={-R * 0.64} r={R * 0.04} fill="url(#gRose)" />
          )}
        </g>
      ))}
      {/* visere */}
      <rect x={-R * 0.03} y={-R * 0.42} width={R * 0.06} height={R * 0.46} rx={3} fill="url(#gRose)" transform={`rotate(${hr})`} />
      <rect x={-R * 0.022} y={-R * 0.62} width={R * 0.044} height={R * 0.66} rx={3} fill="url(#gRose)" transform={`rotate(${min})`} />
      <g transform={`rotate(${gmt})`}>
        <rect x={-2} y={-R * 0.72} width={4} height={R * 0.72} fill="#e0b03a" />
        <path d={`M0,${-R * 0.82} L${R * 0.06},${-R * 0.7} L${-R * 0.06},${-R * 0.7}Z`} fill="#e0b03a" />
      </g>
      <rect x={-1.2} y={-R * 0.72} width={2.4} height={R * 0.85} fill="#e8e2d6" transform={`rotate(${sec})`} />
      <circle r={R * 0.05} fill="url(#gRose)" />
      {/* krone */}
      <rect x={R * 1.1} y={-R * 0.1} width={R * 0.14} height={R * 0.2} rx={4} fill="url(#gRose)" />
      {/* glas-refleks + lys-sweep */}
      <path d={`M${-R * 0.6},${-R * 0.5} A${R * 0.78},${R * 0.78} 0 0 1 ${R * 0.4},${-R * 0.66}`} stroke="#fff" strokeWidth={R * 0.06} fill="none" opacity={0.25} strokeLinecap="round" />
      {shine > 0 && sweep > -0.2 && sweep < 1.2 && (
        <g opacity={0.6}>
          <clipPath id="wClip">
            <circle r={R * 1.12} />
          </clipPath>
          <rect x={-R * 1.2 + sweep * R * 2.4} y={-R * 1.4} width={R * 0.22} height={R * 2.8} fill="#fff" transform="rotate(25)" clipPath="url(#wClip)" filter="url(#fBlur6)" />
        </g>
      )}
    </g>
  );
};

export const Medal: React.FC<{ r: number; t: number }> = ({ r, t }) => (
  <g>
    <circle r={r * 1.02} fill="url(#gGoldR)" />
    <circle r={r * 0.82} fill="none" stroke="#7a5214" strokeWidth={r * 0.05} />
    <circle r={r * 0.9} fill="none" stroke="#fff3c4" strokeWidth={2} opacity={0.6} />
    {/* laurbær */}
    {[-1, 1].map((s) =>
      Array.from({ length: 7 }).map((_, i) => {
        const a = (200 + i * 18) * (Math.PI / 180);
        return <ellipse key={`${s}${i}`} cx={s * Math.cos(a) * r * 0.66} cy={-Math.sin(a) * r * 0.66} rx={r * 0.09} ry={r * 0.04} fill="#8a5e16" transform={`rotate(${s * (i * 18 + 110)},${s * Math.cos(a) * r * 0.66},${-Math.sin(a) * r * 0.66})`} />;
      }),
    )}
    <path
      d={`M0,${-r * 0.4} L${r * 0.12},${-r * 0.12} L${r * 0.4},${-r * 0.12} L${r * 0.17},${r * 0.06} L${r * 0.26},${r * 0.36} L0,${r * 0.18} L${-r * 0.26},${r * 0.36} L${-r * 0.17},${r * 0.06} L${-r * 0.4},${-r * 0.12} L${-r * 0.12},${-r * 0.12}Z`}
      fill="#8a5e16"
    />
    <ellipse cx={-r * 0.35} cy={-r * 0.45} rx={r * 0.25} ry={r * 0.12} fill="#fff" opacity={0.35 + 0.2 * Math.sin(t * 4)} transform={`rotate(-35,${-r * 0.35},${-r * 0.45})`} />
  </g>
);

const CONT = [
  "M-0.2,-0.5 C0,-0.6 0.25,-0.5 0.3,-0.3 C0.35,-0.1 0.15,0 0.1,0.2 C0.05,0.35 -0.1,0.3 -0.15,0.1 C-0.25,-0.1 -0.35,-0.35 -0.2,-0.5Z",
  "M0.5,-0.2 C0.7,-0.25 0.8,0 0.75,0.2 C0.7,0.4 0.5,0.45 0.45,0.25 C0.4,0.1 0.38,-0.1 0.5,-0.2Z",
  "M-0.1,0.45 C0.05,0.4 0.2,0.5 0.15,0.65 C0.1,0.75 -0.05,0.7 -0.1,0.6Z",
];
const Globe: React.FC<{ r: number; t: number; a: number; spin: number }> = ({ r, t, a, spin }) => {
  const rot = (t * 0.25 + spin * 2) % 2;
  return (
    <g opacity={a}>
      <clipPath id="gbClip">
        <circle r={r} />
      </clipPath>
      <circle r={r} fill="#1f5aa8" />
      <g clipPath="url(#gbClip)">
        {[-2, 0, 2].map((o) => (
          <g key={o} transform={`translate(${(o + rot - 1) * r},0) scale(${r})`}>
            {CONT.map((d, i) => (
              <path key={i} d={d} fill="#3aa86a" />
            ))}
          </g>
        ))}
        {/* breddegrader */}
        {[-0.6, -0.3, 0, 0.3, 0.6].map((k) => (
          <ellipse key={k} cy={k * r} rx={r * Math.sqrt(1 - k * k)} ry={r * 0.06} fill="none" stroke="#bfe0ff" strokeWidth={1.5} opacity={0.35} />
        ))}
        <circle cx={r * 0.45} cy={0} r={r * 1.1} fill="#000" opacity={0.35} filter="url(#fBlur24)" />
      </g>
      <circle r={r} fill="none" stroke="#bfe0ff" strokeWidth={5} opacity={0.6} />
      <ellipse cx={-r * 0.35} cy={-r * 0.4} rx={r * 0.25} ry={r * 0.12} fill="#fff" opacity={0.3} transform={`rotate(-35,${-r * 0.35},${-r * 0.4})`} />
    </g>
  );
};

/** Solen: stiger op bag ham; medal = hvor meget den er en guldmedalje (bånd + stjerne) */
export const Sun: React.FC<{ t: number; x: number; y: number; r: number; medal: number; rays: number }> = ({ t, x, y, r, medal, rays }) => (
  <g transform={`translate(${x},${y})`}>
    <circle r={r * 3} fill="url(#gGlowGold)" opacity={0.5} />
    {rays > 0 && (
      <g opacity={rays * 0.5} transform={`rotate(${t * 6})`}>
        {Array.from({ length: 16 }).map((_, i) => (
          <path key={i} d={`M0,0 L${-r * 0.35},${-r * 6} L${r * 0.35},${-r * 6}Z`} fill="#fff1c4" opacity={0.35} transform={`rotate(${i * 22.5})`} />
        ))}
      </g>
    )}
    {medal > 0 && (
      <g opacity={medal}>
        <path d={`M${-r * 0.55},${-r * 0.7} L${-r * 0.95},${-r * 3.2 - 400} L${-r * 0.2},${-r * 3.2 - 400} L${r * 0.05},${-r * 0.9}Z`} fill="#c8202e" />
        <path d={`M${r * 0.55},${-r * 0.7} L${r * 0.95},${-r * 3.2 - 400} L${r * 0.2},${-r * 3.2 - 400} L${-r * 0.05},${-r * 0.9}Z`} fill="#1f3fa8" />
      </g>
    )}
    <circle r={r} fill="#fff4cf" />
    <circle r={r} fill="url(#gGoldR)" opacity={smooth(medal)} />
    {medal > 0.3 && <g opacity={easeOut((medal - 0.3) / 0.7)}><Medal r={r} t={t} /></g>}
    <circle r={r * 1.15} fill="url(#gGlowW)" opacity={clamp(1 - medal) * 0.6} />
  </g>
);
