import React from "react";
import { staticFile } from "remotion";
import { clamp, rnd } from "../lib";

const CLOUD_AR: Record<string, number> = { cloudT: 1100 / 1600, cloudL: 700 / 2000 };
/** Airbrush-sky (PNG). (x,y) = bund-midte, w = bredde. */
export const Cloud: React.FC<{ n: string; x: number; y: number; w: number; o?: number; flip?: boolean; f?: string }> = ({ n, x, y, w, o = 1, flip, f }) => {
  const h = w * (CLOUD_AR[n] ?? 900 / 1600);
  // basislinjen ligger ved 80 % af billedets højde
  const top = y - h * 0.84;
  return (
    <image
      href={staticFile(`ab/${n}.png`)}
      x={flip ? -x - w / 2 : x - w / 2}
      y={top}
      width={w}
      height={h}
      opacity={o}
      transform={flip ? "scale(-1,1)" : undefined}
      preserveAspectRatio="none"
      filter={f ? `url(#${f})` : undefined}
    />
  );
};

/** Røg-slør (PNG), centreret. */
export const Smoke: React.FC<{ n?: string; x: number; y: number; s: number; o?: number; rot?: number }> = ({ n = "smoke0", x, y, s, o = 1, rot = 0 }) => (
  <image href={staticFile(`ab/${n}.png`)} x={-s / 2} y={-s / 2} width={s} height={s} opacity={o} transform={`translate(${x},${y}) rotate(${rot})`} />
);

/** Airbrush-glimt: 4-takket stjerne med glød (klassisk "bling"). */
export const Sparkle: React.FC<{ x: number; y: number; s: number; o?: number; rot?: number; c?: string }> = ({ x, y, s, o = 1, rot = 0, c = "#fff" }) => {
  if (o <= 0.01 || s <= 0) return null;
  const a = s * 0.09;
  const d = `M0,${-s} C${a},${-a} ${a},${-a} ${s},0 C${a},${a} ${a},${a} 0,${s} C${-a},${a} ${-a},${a} ${-s},0 C${-a},${-a} ${-a},${-a} 0,${-s} Z`;
  return (
    <g transform={`translate(${x},${y}) rotate(${rot})`} opacity={o}>
      <circle r={s * 0.55} fill="url(#rGlowW)" opacity={0.8} />
      <path d={d} fill={c} />
      <path d={d} fill={c} transform={`rotate(45) scale(0.45)`} opacity={0.8} />
      <circle r={s * 0.08} fill="#fff" />
    </g>
  );
};

/** Stjernehimmel der blinker. */
export const Stars: React.FC<{ n: number; seed: string; w: number; h: number; t: number; x0?: number; y0?: number; o?: number }> = ({ n, seed, w, h, t, x0 = 0, y0 = 0, o = 1 }) => (
  <g opacity={o}>
    {Array.from({ length: n }).map((_, i) => {
      const x = x0 + rnd(seed + "x" + i) * w;
      const y = y0 + rnd(seed + "y" + i) * h;
      const r = 0.8 + rnd(seed + "r" + i) ** 3 * 3.2;
      const tw = 0.55 + 0.45 * Math.sin(t * (1.5 + rnd(seed + "f" + i) * 3) + i);
      return r > 3 ? (
        <Sparkle key={i} x={x} y={y} s={r * 4.5} o={tw} rot={rnd(seed + "a" + i) * 20} />
      ) : (
        <circle key={i} cx={x} cy={y} r={r} fill="#fff4fb" opacity={0.35 + 0.6 * tw} />
      );
    })}
  </g>
);

/** Fuldmåne i airbrush (glød, bløde kratere). */
export const Moon: React.FC<{ x: number; y: number; r: number; o?: number; glow?: number }> = ({ x, y, r, o = 1, glow = 1 }) => (
  <g opacity={o}>
    <defs>
      <radialGradient id="moonG" cx="0.42" cy="0.38" r="0.7">
        <stop offset="0" stopColor="#fffaf2" />
        <stop offset="0.55" stopColor="#ffe1d2" />
        <stop offset="0.9" stopColor="#f6a9c4" />
        <stop offset="1" stopColor="#d77bb0" />
      </radialGradient>
    </defs>
    <circle cx={x} cy={y} r={r * 3.2} fill="url(#rGlowP)" opacity={0.55 * glow} />
    <circle cx={x} cy={y} r={r * 1.7} fill="url(#rGlowW)" opacity={0.35 * glow} />
    <circle cx={x} cy={y} r={r} fill="url(#moonG)" />
    <g filter="url(#b8)" opacity={0.28}>
      <circle cx={x - r * 0.3} cy={y - r * 0.15} r={r * 0.22} fill="#c98bb0" />
      <circle cx={x + r * 0.28} cy={y + r * 0.25} r={r * 0.16} fill="#c98bb0" />
      <circle cx={x + r * 0.05} cy={y - r * 0.45} r={r * 0.1} fill="#c98bb0" />
      <circle cx={x - r * 0.1} cy={y + r * 0.45} r={r * 0.12} fill="#c98bb0" />
    </g>
  </g>
);

/** Airbrush-sprøjte-afsløring: maske der vokser fra (cx,cy). k = 0..1 */
export const SprayMask: React.FC<{ id: string; cx: number; cy: number; k: number; R?: number }> = ({ id, cx, cy, k, R = 2400 }) => {
  const r = Math.max(1, R * clamp(k));
  return (
    <defs>
      <radialGradient id={id + "g"} gradientUnits="userSpaceOnUse" cx={cx} cy={cy} r={r}>
        <stop offset="0" stopColor="#fff" />
        <stop offset="0.7" stopColor="#fff" />
        <stop offset="1" stopColor="#fff" stopOpacity="0" />
      </radialGradient>
      <mask id={id} maskUnits="userSpaceOnUse" x={-4000} y={-4000} width={9000} height={9000}>
        <rect x={-4000} y={-4000} width={9000} height={9000} fill={k >= 1 ? "#fff" : `url(#${id}g)`} />
      </mask>
    </defs>
  );
};

/** Kamera: zoom z omkring (cx,cy) → skærmcentrum, med dybde d (parallakse). */
export const camT = (cx: number, cy: number, z: number, d = 1, rot = 0) => {
  const zz = 1 + (z - 1) * d;
  const x = 540 + (cx - 540) * d;
  const y = 960 + (cy - 960) * d;
  return `translate(540,960) rotate(${rot}) scale(${zz}) translate(${-x},${-y})`;
};
