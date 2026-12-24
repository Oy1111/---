import React from "react";
import { staticFile } from "remotion";
import { hr, shade, mix } from "../lib";

/** Glas-paletten (middelalder-glas + kvarterets grå) */
export const C = {
  LEAD: "#15100c",
  BLUE: "#1d4fb0",
  DBLUE: "#12306e",
  SKY: "#5f9ad8",
  ICE: "#a9c9e8",
  RUBY: "#a8142c",
  DRUBY: "#6e0c1d",
  ROSE: "#d45a6e",
  AMBER: "#e0a02a",
  GOLD: "#f2c84c",
  ORANGE: "#d8641c",
  GREEN: "#1f7a45",
  LGREEN: "#62a44a",
  OLIVE: "#6f7a2a",
  FLESH: "#e7b59a",
  DFLESH: "#b97a5a",
  CLEAR: "#e9e1cb",
  CREAM: "#f3e6c4",
  VIOLET: "#5a3488",
  PURPLE: "#7b2b6f",
  BROWN: "#7e4f26",
  GREY: "#8b9198",
  DGREY: "#4a4f58",
  SLATE: "#2b3140",
  NIGHT: "#0e1a3a",
  INK: "#2a170c",
};

const hashStr = (s: string) => {
  let h = 0;
  for (let i = 0; i < s.length; i += 3) h = (h * 31 + s.charCodeAt(i)) % 100003;
  return h;
};

/** Ét stykke glas med blyindfatning: fyld (let farve-variation) + mørk kant-halo + bly + bly-højlys */
export const Gp: React.FC<{ d: string; c: string; lw?: number; j?: number; o?: number; noHalo?: boolean; style?: React.CSSProperties }> = ({ d, c, lw = 9, j = 0.1, o = 1, noHalo, style }) => {
  const h = hr(hashStr(d) * 0.37 + d.length);
  const fill = shade(c, (h - 0.55) * 2 * j);
  return (
    <g opacity={o} style={style}>
      <path d={d} fill={fill} />
      {!noHalo && <path d={d} fill="none" stroke="#000" strokeOpacity={0.2} strokeWidth={lw * 2.8} strokeLinejoin="round" />}
      <path d={d} fill="none" stroke={C.LEAD} strokeWidth={lw} strokeLinejoin="round" strokeLinecap="round" />
      <path d={d} fill="none" stroke="#9a8a78" strokeOpacity={0.28} strokeWidth={lw * 0.22} transform="translate(-1.2,-1.4)" strokeLinejoin="round" />
    </g>
  );
};

/** Bly-linje uden fyld (deler et stykke glas i flere) */
export const Lead: React.FC<{ d: string; lw?: number; o?: number }> = ({ d, lw = 8, o = 1 }) => (
  <g opacity={o}>
    <path d={d} fill="none" stroke="#000" strokeOpacity={0.18} strokeWidth={lw * 2.6} strokeLinecap="round" strokeLinejoin="round" />
    <path d={d} fill="none" stroke={C.LEAD} strokeWidth={lw} strokeLinecap="round" strokeLinejoin="round" />
    <path d={d} fill="none" stroke="#9a8a78" strokeOpacity={0.25} strokeWidth={lw * 0.22} transform="translate(-1.2,-1.4)" strokeLinecap="round" />
  </g>
);

/** Grisaille-maling (mørkebrun streg på glasset) */
export const Pt: React.FC<{ d: string; w?: number; o?: number; c?: string }> = ({ d, w = 4, o = 0.85, c = C.INK }) => (
  <path d={d} fill="none" stroke={c} strokeOpacity={o} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" />
);
/** Grisaille-skygge (mat flade) */
export const Matte: React.FC<{ d: string; o?: number; c?: string }> = ({ d, o = 0.3, c = "#3a1d0c" }) => <path d={d} fill={c} fillOpacity={o} />;

// ---------- former ----------
export const circ = (cx: number, cy: number, r: number) => `M${cx - r},${cy} a${r},${r} 0 1,0 ${r * 2},0 a${r},${r} 0 1,0 ${-r * 2},0 Z`;
export const ell = (cx: number, cy: number, rx: number, ry: number) => `M${cx - rx},${cy} a${rx},${ry} 0 1,0 ${rx * 2},0 a${rx},${ry} 0 1,0 ${-rx * 2},0 Z`;
export const rect = (x: number, y: number, w: number, h: number) => `M${x},${y} h${w} v${h} h${-w} Z`;
export const poly = (pts: number[][]) => "M" + pts.map((p) => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(" L") + " Z";
export const line = (pts: number[][]) => "M" + pts.map((p) => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(" L");
export const rrect = (x: number, y: number, w: number, h: number, r: number) =>
  `M${x + r},${y} h${w - 2 * r} a${r},${r} 0 0 1 ${r},${r} v${h - 2 * r} a${r},${r} 0 0 1 ${-r},${r} h${-(w - 2 * r)} a${r},${r} 0 0 1 ${-r},${-r} v${-(h - 2 * r)} a${r},${r} 0 0 1 ${r},${-r} Z`;
/** firpas (quatrefoil) med radius R */
export const quatrefoil = (cx: number, cy: number, R: number) => {
  const r = R * 0.5;
  const o = R * 0.5;
  return `M${cx},${cy - o - r} A${r},${r} 0 0 1 ${cx + o + r * 0.0},${cy - o} A${r},${r} 0 0 1 ${cx + o + r},${cy} A${r},${r} 0 0 1 ${cx + o},${cy + o} A${r},${r} 0 0 1 ${cx},${cy + o + r} A${r},${r} 0 0 1 ${cx - o},${cy + o} A${r},${r} 0 0 1 ${cx - o - r},${cy} A${r},${r} 0 0 1 ${cx - o},${cy - o} A${r},${r} 0 0 1 ${cx},${cy - o - r} Z`;
};
/** hjerte centreret i (cx,cy), bredde ~2s */
export const heart = (cx: number, cy: number, s: number) =>
  `M${cx},${cy + s * 0.95} C${cx - s * 0.2},${cy + s * 0.7} ${cx - s * 1.05},${cy + s * 0.15} ${cx - s},${cy - s * 0.35} C${cx - s * 0.95},${cy - s * 0.95} ${cx - s * 0.2},${cy - s * 1.05} ${cx},${cy - s * 0.45} C${cx + s * 0.2},${cy - s * 1.05} ${cx + s * 0.95},${cy - s * 0.95} ${cx + s},${cy - s * 0.35} C${cx + s * 1.05},${cy + s * 0.15} ${cx + s * 0.2},${cy + s * 0.7} ${cx},${cy + s * 0.95} Z`;
/** blad (spids oval) fra (x,y) i vinkel a, længde l */
export const leaf = (x: number, y: number, a: number, l: number, w = 0.32) => {
  const ca = Math.cos(a),
    sa = Math.sin(a);
  const P = (u: number, v: number) => `${(x + ca * u - sa * v).toFixed(1)},${(y + sa * u + ca * v).toFixed(1)}`;
  return `M${P(0, 0)} Q${P(l * 0.45, -l * w)} ${P(l, 0)} Q${P(l * 0.45, l * w)} ${P(0, 0)} Z`;
};
/** stjerne */
export const star = (cx: number, cy: number, r1: number, r2: number, n = 5, rot = -Math.PI / 2) => {
  const p: number[][] = [];
  for (let i = 0; i < n * 2; i++) {
    const r = i % 2 ? r2 : r1;
    const a = rot + (i * Math.PI) / n;
    p.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]);
  }
  return poly(p);
};

/** Felt: en grundfarve delt i uregelmæssige glasstykker (jittered gitter), klippet til en form */
export const Field: React.FC<{ id: string; clip: string; x: number; y: number; w: number; h: number; c: string; c2?: string; cell?: number; seed?: number; j?: number; lw?: number }> = ({
  id,
  clip,
  x,
  y,
  w,
  h,
  c,
  c2,
  cell = 170,
  seed = 1,
  j = 0.16,
  lw = 7,
}) => {
  const nx = Math.ceil(w / cell) + 1,
    ny = Math.ceil(h / cell) + 1;
  const P: number[][][] = [];
  for (let iy = 0; iy <= ny; iy++) {
    P.push([]);
    for (let ix = 0; ix <= nx; ix++) {
      const jx = ix === 0 || ix === nx ? 0 : (hr(seed * 13.1 + ix * 7.3 + iy * 3.1) - 0.5) * cell * 0.6;
      const jy = iy === 0 || iy === ny ? 0 : (hr(seed * 5.7 + ix * 2.9 + iy * 11.3) - 0.5) * cell * 0.6;
      P[iy].push([x + (ix * w) / nx + jx, y + (iy * h) / ny + jy]);
    }
  }
  const cells: React.ReactNode[] = [];
  for (let iy = 0; iy < ny; iy++)
    for (let ix = 0; ix < nx; ix++) {
      const k = hr(seed * 3.3 + ix * 1.7 + iy * 8.9);
      const col = shade(c2 && k > 0.62 ? c2 : c, (hr(seed + ix * 4.1 + iy * 6.7) - 0.5) * 2 * j);
      cells.push(<path key={`${ix}-${iy}`} d={poly([P[iy][ix], P[iy][ix + 1], P[iy + 1][ix + 1], P[iy + 1][ix]])} fill={col} stroke={C.LEAD} strokeWidth={lw} strokeLinejoin="round" />);
    }
  return (
    <g>
      <defs>
        <clipPath id={id}>
          <path d={clip} clipRule="evenodd" />
        </clipPath>
      </defs>
      <g clipPath={`url(#${id})`}>{cells}</g>
    </g>
  );
};

/** Perle-ring rundt om en medaljon */
export const Pearls: React.FC<{ cx: number; cy: number; r: number; n?: number; size?: number; c?: string }> = ({ cx, cy, r, n = 48, size = 11, c = C.CLEAR }) => (
  <g>
    {Array.from({ length: n }).map((_, i) => {
      const a = (i / n) * Math.PI * 2;
      return <circle key={i} cx={cx + Math.cos(a) * r} cy={cy + Math.sin(a) * r} r={size} fill={mix(c, "#ffffff", hr(i) * 0.3)} stroke={C.LEAD} strokeWidth={4.5} />;
    })}
  </g>
);

/** Glas-tekstur (frø, striber, skyer) + baglys-falloff, klippet til formen */
export const GlassSheen: React.FC<{ id: string; clip: string; x: number; y: number; w: number; h: number; tex?: number; glowColor?: string; glow?: number; gx?: number; gy?: number }> = ({
  id,
  clip,
  x,
  y,
  w,
  h,
  tex = 0.3,
  glowColor = "#fff2d0",
  glow = 0.35,
  gx = 0.5,
  gy = 0.4,
}) => (
  <g>
    <defs>
      <clipPath id={`${id}-c`}>
        <path d={clip} />
      </clipPath>
      <radialGradient id={`${id}-g`} cx={gx} cy={gy} r={0.65}>
        <stop offset="0" stopColor={glowColor} stopOpacity={glow} />
        <stop offset="0.5" stopColor={glowColor} stopOpacity={glow * 0.15} />
        <stop offset="0.8" stopColor="#000" stopOpacity={0.25} />
        <stop offset="1" stopColor="#000" stopOpacity={0.6} />
      </radialGradient>
    </defs>
    <g clipPath={`url(#${id}-c)`}>
      {/* fast verdens-skala (mønster), så teksturen ikke strækkes til "tåge" på store felter */}
      <rect x={x} y={y} width={w} height={h} fill="url(#glasstex-fine)" opacity={tex} style={{ mixBlendMode: "overlay" }} />
      <rect x={x} y={y} width={w} height={h} fill={`url(#${id}-g)`} style={{ mixBlendMode: "soft-light" }} />
    </g>
  </g>
);

/** Banderole (skriftbånd) med påmalede bogstaver */
export const Banner: React.FC<{ x: number; y: number; w: number; h?: number; text: string; c?: string; size?: number; curl?: number; reveal?: number; font?: string }> = ({
  x,
  y,
  w,
  h = 120,
  text,
  c = C.CREAM,
  size = 76,
  curl = 40,
  reveal = 1,
  font = "Cinzel",
}) => {
  const ww = w * reveal;
  const x0 = x - ww / 2,
    x1 = x + ww / 2;
  const sag = curl;
  const body = `M${x0},${y - h / 2} Q${x},${y - h / 2 + sag} ${x1},${y - h / 2} L${x1},${y + h / 2} Q${x},${y + h / 2 + sag} ${x0},${y + h / 2} Z`;
  const endL = poly([
    [x0 + 6, y - h / 2 + 22],
    [x0 - 70, y - h / 2 + 10],
    [x0 - 40, y + 14],
    [x0 - 80, y + h / 2 + 34],
    [x0 + 6, y + h / 2 + 22],
  ]);
  const endR = poly([
    [x1 - 6, y - h / 2 + 22],
    [x1 + 70, y - h / 2 + 10],
    [x1 + 40, y + 14],
    [x1 + 80, y + h / 2 + 34],
    [x1 - 6, y + h / 2 + 22],
  ]);
  const pid = `bn${Math.round(x)}_${Math.round(y)}`;
  return (
    <g>
      <Gp d={endL} c={shade(c, -0.25)} />
      <Gp d={endR} c={shade(c, -0.25)} />
      <Gp d={body} c={c} />
      <defs>
        <path id={pid} d={`M${x0 + 20},${y + size * 0.36 + sag * 0.5} Q${x},${y + size * 0.36 + sag * 1.5} ${x1 - 20},${y + size * 0.36 + sag * 0.5}`} />
      </defs>
      {reveal > 0.25 && (
        <text fontFamily={font} fontWeight={900} fontSize={size} fill={C.INK} fillOpacity={0.9} letterSpacing={size * 0.06} opacity={Math.min(1, (reveal - 0.25) * 3)}>
          <textPath href={`#${pid}`} startOffset="50%" textAnchor="middle">
            {text}
          </textPath>
        </text>
      )}
    </g>
  );
};
