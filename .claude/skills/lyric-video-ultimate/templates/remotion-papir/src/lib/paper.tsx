import React from "react";

// ---------- palet ----------
export const C = {
  night: "#0b1322",
  night2: "#111c31",
  blue1: "#1a2942",
  blue2: "#24385a",
  blue3: "#33507a",
  blue4: "#4a6c98",
  cream: "#efe6d4",
  cream2: "#ddd1b9",
  paper: "#e8dcc4",
  lamp: "#f2c46d",
  lampHot: "#ffe2a3",
  red: "#c8202a",
  red2: "#8f1219",
  black: "#121214",
  black2: "#1c1c20",
  skin: "#c98f6b",
  skin2: "#a8714f",
  morning1: "#f7b26a",
  morning2: "#f6d9a0",
};

// ---------- seeded random ----------
export const rng = (seed: number) => {
  let a = seed >>> 0;
  return () => {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
};

type P = [number, number];
const cache = new Map<string, string>();

/** Klippet papir-kant: underdel polygonens kanter og ryst punkterne vinkelret (deterministisk). */
export const rough = (pts: P[], seed = 1, amp = 1.6, seg = 16, closed = true): string => {
  const key = seed + "|" + amp + "|" + seg + "|" + closed + "|" + pts.map((p) => p[0].toFixed(1) + "," + p[1].toFixed(1)).join(" ");
  const hit = cache.get(key);
  if (hit) return hit;
  const r = rng(seed * 9973 + pts.length);
  const out: P[] = [];
  const n = closed ? pts.length : pts.length - 1;
  for (let i = 0; i < n; i++) {
    const a = pts[i];
    const b = pts[(i + 1) % pts.length];
    const dx = b[0] - a[0];
    const dy = b[1] - a[1];
    const L = Math.hypot(dx, dy);
    const k = Math.max(1, Math.round(L / seg));
    const nx = -dy / (L || 1);
    const ny = dx / (L || 1);
    for (let j = 0; j < k; j++) {
      const f = j / k;
      const o = j === 0 ? 0 : (r() - 0.5) * 2 * amp;
      out.push([a[0] + dx * f + nx * o, a[1] + dy * f + ny * o]);
    }
  }
  if (!closed) out.push(pts[pts.length - 1]);
  const d = "M" + out.map((p) => p[0].toFixed(1) + " " + p[1].toFixed(1)).join("L") + (closed ? "Z" : "");
  if (cache.size > 20000) cache.clear();
  cache.set(key, d);
  return d;
};

export const rect = (x: number, y: number, w: number, h: number): P[] => [
  [x, y],
  [x + w, y],
  [x + w, y + h],
  [x, y + h],
];
export const circle = (cx: number, cy: number, rx: number, ry = rx, n = 40, a0 = 0, a1 = Math.PI * 2): P[] => {
  const o: P[] = [];
  for (let i = 0; i < n; i++) {
    const a = a0 + ((a1 - a0) * i) / (n - (a1 - a0 >= Math.PI * 2 - 1e-6 ? 0 : 1));
    o.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]);
  }
  return o;
};
/** Glat kurve gennem punkter (catmull-rom → bezier) til hår, stof, røg. */
export const smooth = (pts: P[], closed = true): string => {
  const n = pts.length;
  const g = (i: number) => pts[closed ? (i + n) % n : Math.max(0, Math.min(n - 1, i))];
  let d = `M${pts[0][0].toFixed(1)} ${pts[0][1].toFixed(1)}`;
  const m = closed ? n : n - 1;
  for (let i = 0; i < m; i++) {
    const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
    const c1: P = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2: P = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += `C${c1[0].toFixed(1)} ${c1[1].toFixed(1)} ${c2[0].toFixed(1)} ${c2[1].toFixed(1)} ${p2[0].toFixed(1)} ${p2[1].toFixed(1)}`;
  }
  return d + (closed ? "Z" : "");
};

// ---------- tween-hjælpere ----------
export const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lin = (t: number, t0: number, t1: number) => clamp((t - t0) / (t1 - t0));
export const ease = (x: number) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
export const easeOut = (x: number) => 1 - Math.pow(1 - x, 3);
export const easeIn = (x: number) => x * x * x;
export const backOut = (x: number) => {
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
};
export const mix = (a: number, b: number, f: number) => a + (b - a) * f;
export const hexMix = (a: string, b: string, f: number) => {
  const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16));
  const pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
  return "#" + pa.map((v, i) => Math.round(mix(v, pb[i], clamp(f))).toString(16).padStart(2, "0")).join("");
};
/** let papir-vuggen: små sinus-bevægelser */
export const wob = (t: number, f = 1, a = 1, ph = 0) => Math.sin(t * f * Math.PI * 2 + ph) * a;

// ---------- SVG defs: skygger mellem papirlag ----------
export const PaperDefs: React.FC = () => (
  <defs>
    {[1, 2, 3, 4].map((k) => (
      <filter key={k} id={`sh${k}`} x="-20%" y="-20%" width="140%" height="140%">
        <feDropShadow dx={0} dy={2 + k * 3} stdDeviation={2 + k * 3.2} floodColor="#000" floodOpacity={0.38 + k * 0.06} />
      </filter>
    ))}
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation={18} />
    </filter>
    <filter id="soft6" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation={6} />
    </filter>
    <radialGradient id="glowLamp">
      <stop offset="0" stopColor={C.lampHot} stopOpacity={0.95} />
      <stop offset="0.35" stopColor={C.lamp} stopOpacity={0.45} />
      <stop offset="1" stopColor={C.lamp} stopOpacity={0} />
    </radialGradient>
    <radialGradient id="glowMoon">
      <stop offset="0" stopColor="#fff8e6" stopOpacity={0.7} />
      <stop offset="0.4" stopColor="#c9d6ee" stopOpacity={0.18} />
      <stop offset="1" stopColor="#c9d6ee" stopOpacity={0} />
    </radialGradient>
    <radialGradient id="glowRed">
      <stop offset="0" stopColor="#ff5a3c" stopOpacity={0.8} />
      <stop offset="0.4" stopColor={C.red} stopOpacity={0.3} />
      <stop offset="1" stopColor={C.red} stopOpacity={0} />
    </radialGradient>
    <radialGradient id="glowTV">
      <stop offset="0" stopColor="#bfe0ff" stopOpacity={0.75} />
      <stop offset="0.45" stopColor="#6f9fd8" stopOpacity={0.22} />
      <stop offset="1" stopColor="#6f9fd8" stopOpacity={0} />
    </radialGradient>
    <radialGradient id="glowSun">
      <stop offset="0" stopColor="#fff3c4" stopOpacity={1} />
      <stop offset="0.3" stopColor={C.morning1} stopOpacity={0.6} />
      <stop offset="1" stopColor={C.morning1} stopOpacity={0} />
    </radialGradient>
    <pattern id="camo" width={240} height={240} patternUnits="userSpaceOnUse" patternTransform="rotate(-18)">
      <rect width={240} height={240} fill={C.red} />
      <path d="M0 18 L46 4 L88 22 L120 12 L134 40 L96 58 L60 50 L22 64 L0 52Z" fill={C.red2} />
      <path d="M150 0 L210 14 L240 6 L240 46 L204 58 L176 44 L140 30Z" fill={C.black} />
      <path d="M20 96 L70 82 L104 100 L92 128 L52 136 L12 126Z" fill={C.cream} />
      <path d="M120 86 L176 74 L226 96 L240 92 L240 140 L196 150 L150 132 L130 112Z" fill={C.red2} />
      <path d="M0 160 L40 150 L76 170 L64 198 L20 206 L0 196Z" fill={C.black} />
      <path d="M92 168 L146 156 L180 178 L168 214 L118 224 L86 200Z" fill={C.cream} />
      <path d="M190 186 L240 176 L240 228 L206 240 L180 220Z" fill={C.red2} />
      <path d="M60 220 L100 236 L60 240 L30 240Z" fill={C.cream} />
      <path d="M150 52 L172 60 L166 80 L144 72Z" fill={C.cream} />
      <path d="M24 64 L52 70 L46 88 L20 84Z" fill={C.black} />
      <path d="M200 110 L222 118 L214 136 L194 128Z" fill={C.black} />
    </pattern>
    <pattern id="knit" width={8} height={8} patternUnits="userSpaceOnUse">
      <rect width={8} height={8} fill={C.black} />
      <path d="M0 4 L4 0 L8 4" stroke="#2a2a30" strokeWidth={1.4} fill="none" />
    </pattern>
  </defs>
);

/** Papirstykke: fyld + svag lys kant øverst (skåret papir fanger lys). */
export const Paper: React.FC<{ d: string; fill: string; edge?: number; opacity?: number; style?: React.CSSProperties }> = ({ d, fill, edge = 0.1, opacity = 1, style }) => (
  <g opacity={opacity} style={style}>
    <path d={d} fill={fill} />
    {edge > 0 ? <path d={d} fill="none" stroke="#fff" strokeOpacity={edge} strokeWidth={1.6} /> : null}
  </g>
);

/** Et dybdelag: parallakse ud fra kamera + skygge der kastes på laget bagved. */
export const Layer: React.FC<{
  depth: number; // 0 = bagerst, 1 = forreste
  cam: { x: number; y: number; z: number };
  sh?: 0 | 1 | 2 | 3 | 4;
  children: React.ReactNode;
  opacity?: number;
}> = ({ depth, cam, sh = 2, children, opacity = 1 }) => {
  const p = 0.25 + depth * 1.1;
  const s = 1 + (cam.z - 1) * (0.4 + depth * 0.9);
  const tx = -cam.x * p;
  const ty = -cam.y * p;
  return (
    <g opacity={opacity} transform={`translate(${540 + tx} ${960 + ty}) scale(${s}) translate(-540 -960)`}>
      <g filter={sh ? `url(#sh${sh})` : undefined}>{children}</g>
    </g>
  );
};

export const Glow: React.FC<{ x: number; y: number; r: number; id?: string; o?: number; sy?: number }> = ({ x, y, r, id = "glowLamp", o = 1, sy = 1 }) => (
  <ellipse cx={x} cy={y} rx={r} ry={r * sy} fill={`url(#${id})`} opacity={o} style={{ mixBlendMode: "screen" }} />
);
