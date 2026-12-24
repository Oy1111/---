import React from "react";
import { staticFile } from "remotion";
import { clamp, rng } from "../lib";

/** Kamera i sæt-rum: punkt (x,y) lander på skærmens midte (540, cy0) med zoom s og rotation r. */
export type Cam = { x: number; y: number; s: number; r?: number; sx?: number; sy?: number };
export const camT = (c: Cam, p = 1, cy0 = 960) => {
  const s = 1 + (c.s - 1) * p;
  const x = 540 + (c.x - 540) * p;
  const y = cy0 + (c.y - cy0) * p;
  return `translate(${540 + (c.sx ?? 0)},${cy0 + (c.sy ?? 0)}) rotate(${(c.r ?? 0) * p}) scale(${s}) translate(${-x},${-y})`;
};
/** parallakse-lag: p<1 = fjernt, p>1 = forgrund */
export const Par: React.FC<{ c: Cam; p?: number; children: React.ReactNode; filter?: string; opacity?: number }> = ({ c, p = 1, children, filter, opacity }) => (
  <g transform={camT(c, p)} filter={filter} opacity={opacity}>
    {children}
  </g>
);

/** keyframe-kamera: [t, x, y, s] med blød interpolation (log-zoom) */
export type CK = [number, number, number, number, number?];
export const camKeys = (t: number, keys: CK[], hand = 1): Cam => {
  let i = 0;
  while (i < keys.length - 2 && keys[i + 1][0] <= t) i++;
  const a = keys[i];
  const b = keys[Math.min(i + 1, keys.length - 1)];
  const u0 = b[0] === a[0] ? 1 : clamp((t - a[0]) / (b[0] - a[0]));
  const u = u0 * u0 * (3 - 2 * u0);
  const s = Math.exp(Math.log(a[3]) + (Math.log(b[3]) - Math.log(a[3])) * u);
  const d = hand / Math.sqrt(s);
  return {
    x: a[1] + (b[1] - a[1]) * u + Math.sin(t * 0.83) * 6 * d + Math.sin(t * 2.1) * 2 * d,
    y: a[2] + (b[2] - a[2]) * u + Math.cos(t * 0.71) * 5 * d,
    s,
    r: (a[4] ?? 0) + ((b[4] ?? 0) - (a[4] ?? 0)) * u + Math.sin(t * 0.5) * 0.25 * hand,
  };
};

export const GlobalDefs: React.FC = () => (
  <defs>
    {[1, 2, 3, 5, 8, 12, 20, 40].map((b) => (
      <filter key={b} id={`b${b}`} x="-30%" y="-30%" width="160%" height="160%">
        <feGaussianBlur stdDeviation={b} />
      </filter>
    ))}
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation={14} />
    </filter>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation={6} result="b" />
      <feMerge>
        <feMergeNode in="b" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx={0} dy={14} stdDeviation={14} floodColor="#000" floodOpacity={0.55} />
    </filter>
    <pattern id="tBench" patternUnits="userSpaceOnUse" width={512} height={512}>
      <image href={staticFile("tex/bench.png")} width={512} height={512} />
    </pattern>
    <pattern id="tFloor" patternUnits="userSpaceOnUse" width={512} height={512}>
      <image href={staticFile("tex/floor.png")} width={512} height={512} />
    </pattern>
    <pattern id="tPanel" patternUnits="userSpaceOnUse" width={512} height={512}>
      <image href={staticFile("tex/panel.png")} width={512} height={512} />
    </pattern>
    <pattern id="tPlaster" patternUnits="userSpaceOnUse" width={512} height={512}>
      <image href={staticFile("tex/plaster.png")} width={512} height={512} />
    </pattern>
    <pattern id="tBrick" patternUnits="userSpaceOnUse" width={256} height={256}>
      <image href={staticFile("tex/brick.png")} width={256} height={256} />
    </pattern>
    <pattern id="tCobble" patternUnits="userSpaceOnUse" width={180} height={120}>
      <image href={staticFile("tex/cobble.png")} width={180} height={120} preserveAspectRatio="none" />
    </pattern>
    <pattern id="tCard" patternUnits="userSpaceOnUse" width={512} height={512}>
      <image href={staticFile("tex/cardboard.png")} width={512} height={512} />
    </pattern>
    <pattern id="tHide" patternUnits="userSpaceOnUse" width={512} height={512}>
      <image href={staticFile("tex/hide.png")} width={512} height={512} />
    </pattern>
    <pattern id="tSuede" patternUnits="userSpaceOnUse" width={256} height={256}>
      <image href={staticFile("tex/suede.png")} width={256} height={256} />
    </pattern>
    <radialGradient id="gLampPool" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#ffd38a" stopOpacity="0.55" />
      <stop offset="0.5" stopColor="#ffb35c" stopOpacity="0.18" />
      <stop offset="1" stopColor="#ff9a3c" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#fff3d0" stopOpacity="1" />
      <stop offset="0.25" stopColor="#ffd38a" stopOpacity="0.6" />
      <stop offset="1" stopColor="#ff9a3c" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gCool" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#bcd4ff" stopOpacity="0.55" />
      <stop offset="1" stopColor="#4a6aa8" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gAO" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#000" stopOpacity="0.75" />
      <stop offset="0.6" stopColor="#000" stopOpacity="0.3" />
      <stop offset="1" stopColor="#000" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="gCone" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#ffe2a8" stopOpacity="0.38" />
      <stop offset="0.7" stopColor="#ffc46b" stopOpacity="0.1" />
      <stop offset="1" stopColor="#ffb050" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="gEmber" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fff2b0" />
      <stop offset="0.4" stopColor="#ffb040" />
      <stop offset="1" stopColor="#ff4a10" />
    </linearGradient>
  </defs>
);

/** lyskegle fra en lampe (screen-blend) */
export const LightCone: React.FC<{ x: number; y: number; w0: number; y1: number; w1: number; k?: number; fill?: string }> = ({ x, y, w0, y1, w1, k = 1, fill = "url(#gCone)" }) => (
  <g style={{ mixBlendMode: "screen" }} opacity={k}>
    <path d={`M${x - w0 / 2} ${y} L${x + w0 / 2} ${y} L${x + w1 / 2} ${y1} L${x - w1 / 2} ${y1} Z`} fill={fill} filter="url(#b12)" />
    <path d={`M${x - w0 / 3} ${y} L${x + w0 / 3} ${y} L${x + w1 / 3} ${y1} L${x - w1 / 3} ${y1} Z`} fill={fill} opacity={0.6} filter="url(#b20)" />
  </g>
);

/** støv der svæver i lyset */
export const Dust: React.FC<{ t: number; x: number; y: number; w: number; h: number; n?: number; seed?: number; color?: string; k?: number }> = ({ t, x, y, w, h, n = 40, seed = 1, color = "#ffe6b0", k = 1 }) => {
  const r = rng(seed);
  return (
    <g style={{ mixBlendMode: "screen" }} opacity={k}>
      {Array.from({ length: n }).map((_, i) => {
        const px = r() * w,
          py = r() * h,
          sp = 6 + r() * 16,
          ph = r() * 6.28,
          sz = 1 + r() * 2.6;
        const xx = x + ((px + Math.sin(t * 0.6 + ph) * 26 + t * sp * 0.6) % w + w) % w;
        const yy = y + ((py - t * sp + Math.cos(t * 0.4 + ph) * 14) % h + h) % h;
        const tw = 0.35 + 0.65 * Math.abs(Math.sin(t * 1.3 + ph));
        return <circle key={i} cx={xx} cy={yy} r={sz} fill={color} opacity={tw * 0.8} />;
      })}
    </g>
  );
};

/** sne: lag med forskellig dybde */
export const Snow: React.FC<{ t: number; x?: number; y?: number; w?: number; h?: number; n?: number; seed?: number; size?: number; speed?: number; blur?: number; k?: number; wind?: number }> = ({
  t,
  x = -100,
  y = -100,
  w = 1280,
  h = 2120,
  n = 80,
  seed = 3,
  size = 4,
  speed = 120,
  blur = 0,
  k = 1,
  wind = 30,
}) => {
  const r = rng(seed);
  return (
    <g opacity={k} filter={blur ? `url(#b${blur})` : undefined}>
      {Array.from({ length: n }).map((_, i) => {
        const px = r() * w,
          py = r() * h,
          sp = speed * (0.6 + r() * 0.8),
          ph = r() * 6.28,
          sz = size * (0.5 + r() * 0.9);
        const yy = y + ((py + t * sp) % h);
        const xx = x + ((px + Math.sin(t * 0.9 + ph) * 22 + t * wind) % w + w) % w;
        return <circle key={i} cx={xx} cy={yy} r={sz} fill="#f4f6ff" opacity={0.55 + r() * 0.4} />;
      })}
    </g>
  );
};

/** røg/damp: bløde, stigende skyer */
export const Smoke: React.FC<{ t: number; x: number; y: number; n?: number; seed?: number; color?: string; spread?: number; rise?: number; size?: number; k?: number; t0?: number }> = ({
  t,
  x,
  y,
  n = 10,
  seed = 5,
  color = "#d8cbb8",
  spread = 60,
  rise = 220,
  size = 60,
  k = 1,
  t0 = -99,
}) => {
  const r = rng(seed);
  return (
    <g filter="url(#b20)" opacity={k}>
      {Array.from({ length: n }).map((_, i) => {
        const life = 2.2 + r() * 1.6;
        const off = r() * life;
        const ph = r() * 6.28;
        const age = ((t - t0 + off) % life) / life;
        if (t < t0) return null;
        const yy = y - age * rise;
        const xx = x + Math.sin(age * 5 + ph) * spread * age + (r() - 0.5) * spread;
        const s = size * (0.4 + age * 1.4);
        return <circle key={i} cx={xx} cy={yy} r={s} fill={color} opacity={0.32 * Math.sin(age * Math.PI)} />;
      })}
    </g>
  );
};

/** gnister fra et slag (t0) */
export const Sparks: React.FC<{ t: number; t0: number; x: number; y: number; n?: number; seed?: number; power?: number; color?: string }> = ({ t, t0, x, y, n = 18, seed = 9, power = 1, color = "#ffcf6a" }) => {
  const d = t - t0;
  if (d < 0 || d > 0.7) return null;
  const r = rng(seed);
  return (
    <g style={{ mixBlendMode: "screen" }}>
      {Array.from({ length: n }).map((_, i) => {
        const a = -Math.PI * (0.1 + r() * 0.8);
        const v = (300 + r() * 600) * power;
        const px = x + Math.cos(a) * v * d;
        const py = y + Math.sin(a) * v * d + 900 * d * d;
        const vx = Math.cos(a) * v,
          vy = Math.sin(a) * v + 1800 * d;
        const L = 0.025;
        return (
          <line key={i} x1={px} y1={py} x2={px - vx * L} y2={py - vy * L} stroke={color} strokeWidth={2.5} strokeLinecap="round" opacity={1 - d / 0.7} />
        );
      })}
    </g>
  );
};

/** støvsky/chokbølge ved et stomp */
export const DustBurst: React.FC<{ t: number; t0: number; x: number; y: number; w?: number; seed?: number; color?: string }> = ({ t, t0, x, y, w = 600, seed = 4, color = "#e8c99a" }) => {
  const d = t - t0;
  if (d < 0 || d > 1.6) return null;
  const r = rng(seed);
  const k = 1 - d / 1.6;
  return (
    <g filter="url(#b8)">
      {Array.from({ length: 22 }).map((_, i) => {
        const side = i % 2 ? 1 : -1;
        const sp = (0.4 + r() * 0.6) * w;
        const ee = 1 - Math.exp(-d * 4);
        const px = x + side * (r() * w * 0.2 + sp * ee);
        const py = y - r() * 40 - ee * (30 + r() * 80);
        return <circle key={i} cx={px} cy={py} r={20 + ee * 50 * (0.5 + r())} fill={color} opacity={0.35 * k} />;
      })}
    </g>
  );
};
