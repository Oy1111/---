import React from "react";
import { random, staticFile } from "remotion";
import { beatPulse, clamp } from "../lib";

/**
 * Halloween-festen (world units). Loft y≈40, væg til FLOOR, gulv i perspektiv nedad.
 * A: hoveddør (x 260–680) · B: bar (x 960–2080) · C: stort vindue mod Halloween-gaden (x 2250–3350) · D: lounge (x 3500–4800)
 */
export const FLOOR = 1900;
export const RW = 4900;
export const DOOR = { x: 260, y: 820, w: 420, h: 1080 };
export const BAR = { x0: 960, x1: 2080, top: 1440 };
export const WIN = { x: 2250, y: 270, w: 1100, h: 1110 };
export const CAL = { x: 3640, y: 430, w: 300, h: 420 };
export const SOFA = { x0: 3700, x1: 4620, seat: 1600, base: 1940 };
export const CT = { x0: 3760, x1: 4520, y: 2000 }; // sofabordets bordplade (forkant)

export const RoomDefs: React.FC = () => (
  <defs>
    <pattern id="pWall" patternUnits="userSpaceOnUse" width={220} height={220}>
      <image href={staticFile("tex/wallpaper.png")} width={220} height={220} />
    </pattern>
    <pattern id="pWood" patternUnits="userSpaceOnUse" width={700} height={260}>
      <image href={staticFile("tex/wood.png")} width={700} height={260} preserveAspectRatio="none" />
    </pattern>
    <pattern id="pBrickH" patternUnits="userSpaceOnUse" width={128} height={128}>
      <image href={staticFile("tex/brick.png")} width={128} height={128} />
    </pattern>
    <linearGradient id="gWallShade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#05020a" stopOpacity="0.85" />
      <stop offset="0.45" stopColor="#0a0414" stopOpacity="0.45" />
      <stop offset="0.85" stopColor="#05020a" stopOpacity="0.55" />
      <stop offset="1" stopColor="#000" stopOpacity="0.8" />
    </linearGradient>
    <linearGradient id="gFloorShade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#000" stopOpacity="0.7" />
      <stop offset="0.5" stopColor="#000" stopOpacity="0.35" />
      <stop offset="1" stopColor="#000" stopOpacity="0.85" />
    </linearGradient>
    <linearGradient id="gHalSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#0a0618" />
      <stop offset="0.5" stopColor="#24123a" />
      <stop offset="0.8" stopColor="#5a2a3a" />
      <stop offset="1" stopColor="#a8502a" />
    </linearGradient>
    <linearGradient id="gBlood" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#1a0408" />
      <stop offset="0.6" stopColor="#5a0a14" />
      <stop offset="1" stopColor="#d84a14" />
    </linearGradient>
    <radialGradient id="rMoonO" cx="0.42" cy="0.4" r="0.6">
      <stop offset="0" stopColor="#fff2d0" />
      <stop offset="0.55" stopColor="#ffd08a" />
      <stop offset="1" stopColor="#e08a3a" />
    </radialGradient>
    <radialGradient id="rMoonGlow">
      <stop offset="0" stopColor="#ffc078" stopOpacity="0.55" />
      <stop offset="0.4" stopColor="#ff9a4a" stopOpacity="0.18" />
      <stop offset="1" stopColor="#ff9a4a" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rPump">
      <stop offset="0" stopColor="#ffcf6a" stopOpacity="0.85" />
      <stop offset="0.35" stopColor="#ff8a1a" stopOpacity="0.35" />
      <stop offset="1" stopColor="#ff6a00" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rPink">
      <stop offset="0" stopColor="#ff4aa0" stopOpacity="0.55" />
      <stop offset="1" stopColor="#ff4aa0" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rFog">
      <stop offset="0" stopColor="#b8a8d8" stopOpacity="0.4" />
      <stop offset="1" stopColor="#b8a8d8" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rRedEye">
      <stop offset="0" stopColor="#fff0e0" />
      <stop offset="0.25" stopColor="#ff2a1a" />
      <stop offset="1" stopColor="#ff0000" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="gPumpkin" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#ffa84a" />
      <stop offset="0.5" stopColor="#e86a12" />
      <stop offset="1" stopColor="#7a2a06" />
    </linearGradient>
    <linearGradient id="gBarTop" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#8a5a34" />
      <stop offset="1" stopColor="#3a2212" />
    </linearGradient>
    <linearGradient id="gGlassBottle" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#000" stopOpacity="0.6" />
      <stop offset="0.3" stopColor="#fff" stopOpacity="0.15" />
      <stop offset="0.42" stopColor="#fff" stopOpacity="0.55" />
      <stop offset="0.55" stopColor="#fff" stopOpacity="0.05" />
      <stop offset="1" stopColor="#000" stopOpacity="0.65" />
    </linearGradient>
    <linearGradient id="gSofa" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#5a1e2a" />
      <stop offset="1" stopColor="#24080e" />
    </linearGradient>
  </defs>
);

/* ---------- græskarlygte ---------- */
export const Pumpkin: React.FC<{ x: number; y: number; s?: number; lit?: number; t: number; wink?: number; grin?: number; id: string }> = ({ x, y, s = 1, lit = 1, t, wink = 0, grin = 0, id }) => {
  const fl = lit * (0.82 + Math.sin(t * 19 + x) * 0.08 + Math.sin(t * 7.3 + x) * 0.1);
  const fill = lit > 0.05 ? `rgb(255,${Math.round(150 + 80 * fl)},${Math.round(40 + 60 * fl)})` : "#1a0a04";
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      {lit > 0.05 && <ellipse cx={0} cy={-80} rx={300} ry={260} fill="url(#rPump)" opacity={fl * 0.9} style={{ mixBlendMode: "screen" }} />}
      <ellipse cx={0} cy={4} rx={150} ry={22} fill="#000" opacity={0.5} />
      {[-90, -45, 45, 90, 0].map((dx, i) => (
        <ellipse key={i} cx={dx * 0.9} cy={-90} rx={dx === 0 ? 70 : 62} ry={92} fill="url(#gPumpkin)" stroke="#5a1e04" strokeWidth={3} />
      ))}
      <ellipse cx={-40} cy={-130} rx={20} ry={40} fill="#ffd8a0" opacity={0.25} />
      <path d="M-6,-178 C-10,-206 6,-222 22,-228 L28,-216 C16,-208 10,-196 12,-178Z" fill="#3a4a1a" />
      {/* ansigt */}
      <g fill={fill}>
        {wink > 0.5 ? <path d="M-74,-120 Q-50,-134 -26,-120" stroke={fill} strokeWidth={10} fill="none" strokeLinecap="round" /> : <path d="M-74,-108 L-48,-146 L-24,-108Z" />}
        <path d="M26,-108 L50,-146 L74,-108Z" />
        <path d="M-10,-92 L0,-74 L10,-92Z" />
        <path d={`M-92,${-60 - grin * 14} Q0,${-8 + grin * 10} 92,${-60 - grin * 14} Q60,${-34} 40,-42 L30,-28 L14,-42 Q0,-36 -14,-42 L-30,-28 L-40,-42 Q-60,-34 -92,${-60 - grin * 14}Z`} />
      </g>
      {lit > 0.05 && <ellipse cx={0} cy={-90} rx={110} ry={80} fill="#ff9a2a" opacity={fl * 0.12} style={{ mixBlendMode: "screen" }} />}
      <title>{id}</title>
    </g>
  );
};

/* ---------- vægge, gulv, lyskæde ---------- */
export const Walls: React.FC<{ t: number }> = ({ t }) => (
  <g>
    <rect x={-900} y={-700} width={RW + 1800} height={FLOOR + 700} fill="url(#pWall)" />
    <rect x={-900} y={-700} width={RW + 1800} height={FLOOR + 700} fill="#1c0e2c" opacity={0.55} />
    <rect x={-900} y={-700} width={RW + 1800} height={FLOOR + 700} fill="url(#gWallShade)" />
    {/* panel */}
    <rect x={-900} y={FLOOR - 470} width={RW + 1800} height={470} fill="#160d1c" />
    {Array.from({ length: 26 }).map((_, i) => (
      <rect key={i} x={-860 + i * 280} y={FLOOR - 430} width={240} height={350} fill="none" stroke="#0a060e" strokeWidth={6} />
    ))}
    <rect x={-900} y={FLOOR - 484} width={RW + 1800} height={16} fill="#2a1a30" />
    <rect x={-900} y={FLOOR - 60} width={RW + 1800} height={60} fill="#2a2030" />
    {/* loft */}
    <rect x={-900} y={-700} width={RW + 1800} height={740} fill="#0a0610" />
    <rect x={-900} y={40} width={RW + 1800} height={26} fill="#2a2030" />
    <rect x={-900} y={66} width={RW + 1800} height={60} fill="url(#gShadowDown)" />
    {/* gulv */}
    <rect x={-900} y={FLOOR} width={RW + 1800} height={1100} fill="url(#pWood)" />
    <rect x={-900} y={FLOOR} width={RW + 1800} height={1100} fill="#140a18" opacity={0.45} />
    <rect x={-900} y={FLOOR} width={RW + 1800} height={1100} fill="url(#gFloorShade)" />
    {/* spindelvæv i hjørnerne */}
    {[[-40, 66, 1], [RW + 40, 66, -1]].map(([cx, cy, d], i) => (
      <g key={i} stroke="#cfc8e0" strokeWidth={2} opacity={0.35} fill="none">
        {[0, 1, 2, 3, 4].map((k) => (
          <path key={k} d={`M${cx},${cy} L${cx + d * 260 * Math.cos((k * Math.PI) / 8)},${cy + 260 * Math.sin((k * Math.PI) / 8)}`} />
        ))}
        {[80, 150, 220].map((r) => (
          <path key={r} d={`M${cx + d * r},${cy} Q${cx + d * r * 0.8},${cy + r * 0.25} ${cx + d * r * 0.92 * Math.cos(Math.PI / 4)},${cy + r * Math.sin(Math.PI / 4)} Q${cx + d * r * 0.5},${cy + r * 0.75} ${cx},${cy + r}`} />
        ))}
      </g>
    ))}
  </g>
);

export const StringLights: React.FC<{ t: number; boost?: number }> = ({ t, boost = 0 }) => {
  const pts: [number, number][] = [];
  for (let x = -600; x <= RW + 600; x += 70) {
    const seg = ((x + 600) % 700) / 700;
    pts.push([x, 120 + Math.sin(seg * Math.PI) * 90 + Math.sin(t * 1.2 + x * 0.01) * 3]);
  }
  const bp = beatPulse(t) * 0.25;
  return (
    <g>
      <path d={`M${pts.map((p) => p.join(",")).join(" L")}`} stroke="#0a0608" strokeWidth={4} fill="none" />
      {pts.map(([x, y], i) => {
        const c = ["#ff9a2a", "#ffcf6a", "#ff5a1a", "#b06aff"][i % 4];
        const on = 0.75 + 0.25 * Math.sin(t * 3 + i * 1.7) + bp + boost;
        return (
          <g key={i}>
            <circle cx={x} cy={y + 22} r={46} fill={c} opacity={0.16 * on} />
            <ellipse cx={x} cy={y + 20} rx={9} ry={13} fill={c} opacity={Math.min(1, 0.7 + 0.3 * on)} />
            <circle cx={x - 3} cy={y + 15} r={3} fill="#fff" opacity={0.8} />
          </g>
        );
      })}
    </g>
  );
};

/* ---------- A: hoveddør ud mod den tågede gade ---------- */
export const Door: React.FC<{ t: number; open: number }> = ({ t, open }) => {
  const { x, y, w, h } = DOOR;
  const leafW = w * (1 - open * 0.82);
  return (
    <g>
      <clipPath id="doorClip"><rect x={x} y={y} width={w} height={h} /></clipPath>
      <g clipPath="url(#doorClip)">
        <rect x={x} y={y} width={w} height={h} fill="url(#gHalSky)" />
        <circle cx={x + 300} cy={y + 180} r={70} fill="url(#rMoonO)" />
        <circle cx={x + 300} cy={y + 180} r={220} fill="url(#rMoonGlow)" />
        <path d={`M${x - 20},${y + 640} L${x + 80},${y + 520} L${x + 180},${y + 600} L${x + 260},${y + 480} L${x + 440},${y + 620} L${x + 440},${y + h} L${x - 20},${y + h}Z`} fill="#0a0612" />
        <rect x={x + 330} y={y + 360} width={10} height={720} fill="#08060c" />
        <circle cx={x + 335} cy={y + 360} r={60} fill="url(#rWarm)" opacity={0.8} />
        <rect x={x} y={y + h - 160} width={w} height={160} fill="#1a1424" />
        {Array.from({ length: 5 }).map((_, i) => (
          <ellipse key={i} cx={x + ((i * 130 + t * 30) % (w + 300)) - 150} cy={y + h - 140 + i * 18} rx={260} ry={60} fill="url(#rFog)" />
        ))}
      </g>
      {/* dørblad (svinger ind mod venstre hængsel) */}
      <path d={`M${x},${y} L${x + leafW},${y + open * 40} L${x + leafW},${y + h - open * 40} L${x},${y + h}Z`} fill="#2a1410" />
      <path d={`M${x + leafW * 0.12},${y + 60} L${x + leafW * 0.88},${y + 60 + open * 30} L${x + leafW * 0.88},${y + h * 0.45} L${x + leafW * 0.12},${y + h * 0.45}Z`} fill="#3a1e16" stroke="#1a0a08" strokeWidth={6} />
      <path d={`M${x + leafW * 0.12},${y + h * 0.52} L${x + leafW * 0.88},${y + h * 0.52} L${x + leafW * 0.88},${y + h - 60 - open * 30} L${x + leafW * 0.12},${y + h - 60}Z`} fill="#3a1e16" stroke="#1a0a08" strokeWidth={6} />
      <circle cx={x + leafW * 0.85} cy={y + h * 0.5} r={12} fill="#d8b45a" />
      {/* karm */}
      <rect x={x - 40} y={y - 40} width={w + 80} height={40} fill="#3a2a30" />
      <rect x={x - 40} y={y} width={40} height={h} fill="#3a2a30" />
      <rect x={x + w} y={y} width={40} height={h} fill="#3a2a30" />
      {/* koldt måneskin ind over gulvet */}
      <polygon points={`${x + leafW},${FLOOR} ${x + w},${FLOOR} ${x + w + 700},${FLOOR + 900} ${x + leafW + 100},${FLOOR + 900}`} fill="#8aa0ff" opacity={open * 0.12} style={{ mixBlendMode: "screen" }} />
      {/* krans */}
      <g transform={`translate(${x + w / 2},${y - 120})`}>
        <text x={0} y={0} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#ff8a2a" letterSpacing={10} opacity={0.85}>BOO</text>
      </g>
    </g>
  );
};

/* ---------- B: bar med hylder og neon ---------- */
export const Neon: React.FC<{ text: string; x: number; y: number; size: number; col: string; on: number[]; t: number; font?: string; spacing?: number }> = ({ text, x, y, size, col, on, t, font = "Anton", spacing = 8 }) => {
  // on[i] = 0..1 pr. bogstav (flimrer når den tænder)
  const chars = text.split("");
  const cw = size * 0.52 + spacing;
  const x0 = x - (chars.length * cw) / 2 + cw / 2;
  return (
    <g>
      {chars.map((ch, i) => {
        const k = on[Math.min(i, on.length - 1)] ?? 0;
        const fl = k > 0 && k < 1 ? (Math.sin(t * 90 + i * 7) > 0 ? 1 : 0.2) : k;
        return (
          <g key={i}>
            <text x={x0 + i * cw} y={y} textAnchor="middle" fontFamily={font} fontSize={size} fill="none" stroke="#2a1a2a" strokeWidth={8} opacity={0.9}>{ch}</text>
            {fl > 0 && (
              <g opacity={fl}>
                <text x={x0 + i * cw} y={y} textAnchor="middle" fontFamily={font} fontSize={size} fill="none" stroke={col} strokeWidth={18} opacity={0.35} filter="url(#fBlur14)">{ch}</text>
                <text x={x0 + i * cw} y={y} textAnchor="middle" fontFamily={font} fontSize={size} fill="none" stroke={col} strokeWidth={8}>{ch}</text>
                <text x={x0 + i * cw} y={y} textAnchor="middle" fontFamily={font} fontSize={size} fill="none" stroke="#fff" strokeWidth={2.5} opacity={0.85}>{ch}</text>
              </g>
            )}
          </g>
        );
      })}
    </g>
  );
};

const Bottle: React.FC<{ x: number; y: number; h?: number; c: string; label?: string; sub?: string; lc?: string; rot?: number }> = ({ x, y, h = 300, c, label, sub, lc = "#f2ead6", rot = 0 }) => (
  <g transform={`translate(${x},${y}) rotate(${rot})`}>
    <path d={`M-40,0 L-40,${-h * 0.62} C-40,${-h * 0.72} -14,${-h * 0.76} -14,${-h * 0.84} L-14,${-h} L14,${-h} L14,${-h * 0.84} C14,${-h * 0.76} 40,${-h * 0.72} 40,${-h * 0.62} L40,0Z`} fill={c} />
    <path d={`M-40,0 L-40,${-h * 0.62} C-40,${-h * 0.72} -14,${-h * 0.76} -14,${-h * 0.84} L-14,${-h} L14,${-h} L14,${-h * 0.84} C14,${-h * 0.76} 40,${-h * 0.72} 40,${-h * 0.62} L40,0Z`} fill="url(#gGlassBottle)" />
    <rect x={-15} y={-h - 18} width={30} height={22} rx={3} fill="#1a1a1a" />
    {label && (
      <g>
        <rect x={-36} y={-h * 0.5} width={72} height={h * 0.3} fill={lc} />
        <text x={0} y={-h * 0.36} textAnchor="middle" fontFamily="Anton" fontSize={h * 0.085} fill="#141010">{label}</text>
        {sub && <text x={0} y={-h * 0.26} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={h * 0.05} fill="#8a5a10">{sub}</text>}
      </g>
    )}
  </g>
);
export { Bottle };

export const Bar: React.FC<{ t: number; neonOn: number[]; s1On: number; s1Flash: number }> = ({ t, neonOn, s1On, s1Flash }) => {
  const { x0, x1, top } = BAR;
  return (
    <g>
      {/* murstensvæg bag baren */}
      <rect x={x0 - 40} y={200} width={x1 - x0 + 80} height={top - 200} fill="url(#pBrickH)" />
      <rect x={x0 - 40} y={200} width={x1 - x0 + 80} height={top - 200} fill="#1a0818" opacity={0.62} />
      {/* hylder med bagbelyste flasker */}
      {[760, 960, 1160].map((sy, r) => (
        <g key={sy}>
          <rect x={x0 + 20} y={sy - 170} width={x1 - x0 - 40} height={170} fill="#ff8a2a" opacity={0.08} />
          {Array.from({ length: 10 }).map((_, i) => {
            const bx = x0 + 80 + i * 100 + random(`bo${r}${i}`) * 20;
            const bh = 110 + random(`bh${r}${i}`) * 50;
            const c = ["#3a1a08", "#0e2a14", "#2a0a10", "#3a2a08", "#10182a"][Math.floor(random(`bc${r}${i}`) * 5)];
            return <Bottle key={i} x={bx} y={sy} h={bh} c={c} />;
          })}
          <rect x={x0} y={sy} width={x1 - x0} height={20} fill="#2a1a12" />
          <rect x={x0} y={sy} width={x1 - x0} height={5} fill="#ffb060" opacity={0.6} />
        </g>
      ))}
      {/* neon */}
      <Neon text="THE ONE N ONLY" x={(x0 + x1) / 2} y={470} size={112} col="#ff3a9a" on={neonOn} t={t} spacing={4} />
      <g opacity={s1On}>
        <ellipse cx={(x0 + x1) / 2} cy={560} rx={500} ry={220} fill="url(#rPink)" opacity={0.6} style={{ mixBlendMode: "screen" }} />
      </g>
      {s1On > 0 && (
        <g transform={`translate(${(x0 + x1) / 2},${640}) scale(${1 + s1Flash * 0.15})`}>
          <Neon text="S1" x={0} y={0} size={150} col="#ff9a2a" on={[s1On, s1On]} t={t} spacing={10} />
        </g>
      )}
      {/* disk */}
      <rect x={x0 - 60} y={top} width={x1 - x0 + 120} height={34} fill="url(#gBarTop)" />
      <rect x={x0 - 60} y={top} width={x1 - x0 + 120} height={6} fill="#d8a070" opacity={0.7} />
      <rect x={x0 - 40} y={top + 34} width={x1 - x0 + 80} height={FLOOR - top - 34} fill="#1e1018" />
      {Array.from({ length: 12 }).map((_, i) => (
        <rect key={i} x={x0 - 20 + i * 96} y={top + 60} width={70} height={FLOOR - top - 110} fill="#28161e" />
      ))}
      <rect x={x0 - 40} y={FLOOR - 30} width={x1 - x0 + 80} height={10} fill="#ff8a2a" opacity={0.9} />
      <rect x={x0 - 40} y={FLOOR - 50} width={x1 - x0 + 80} height={60} fill="#ff8a2a" opacity={0.18} filter="url(#fBlur14)" />
    </g>
  );
};

/* ---------- C: vinduet mod Halloween-gaden ---------- */
export const Window: React.FC<{ t: number; chain: number; blood: number; bolt: number; bats: number }> = ({ t, chain, blood, bolt, bats }) => {
  const { x, y, w, h } = WIN;
  const houses = 6;
  return (
    <g>
      <clipPath id="winClip"><rect x={x} y={y} width={w} height={h} /></clipPath>
      <g clipPath="url(#winClip)">
        <rect x={x} y={y} width={w} height={h} fill="url(#gHalSky)" />
        <rect x={x} y={y} width={w} height={h} fill="url(#gBlood)" opacity={blood * 0.85} />
        {/* stjerner */}
        {Array.from({ length: 40 }).map((_, i) => (
          <circle key={i} cx={x + random(`st${i}`) * w} cy={y + random(`sy${i}`) * h * 0.45} r={1.5 + random(`sr${i}`) * 2} fill="#fff" opacity={0.3 + 0.4 * Math.abs(Math.sin(t * 2 + i))} />
        ))}
        {/* månen */}
        <circle cx={x + 330} cy={y + 270} r={520} fill="url(#rMoonGlow)" />
        <circle cx={x + 330} cy={y + 270} r={160} fill="url(#rMoonO)" />
        <circle cx={x + 330} cy={y + 270} r={160} fill="#c81a14" opacity={blood * 0.55} style={{ mixBlendMode: "multiply" }} />
        {[[-50, -30, 26], [40, 40, 18], [-20, 70, 14], [60, -60, 12]].map(([dx, dy, r], i) => (
          <circle key={i} cx={x + 330 + dx} cy={y + 270 + dy} r={r} fill="#c8884a" opacity={0.35} />
        ))}
        {/* flagermus */}
        {Array.from({ length: 6 }).map((_, i) => {
          const bx = x + ((i * 230 + t * (90 + i * 20)) % (w + 400)) - 200;
          const byy = y + 180 + Math.sin(t * 2 + i) * 60 + i * 30;
          const fl = Math.sin(t * 18 + i) * 14;
          return <path key={i} d={`M${bx - 30},${byy - fl} Q${bx - 15},${byy - 6} ${bx},${byy} Q${bx + 15},${byy - 6} ${bx + 30},${byy - fl} Q${bx + 15},${byy + 4} ${bx},${byy + 8} Q${bx - 15},${byy + 4} ${bx - 30},${byy - fl}Z`} fill="#06040a" opacity={0.6 + bats * 0.4} transform={`scale(1)`} />;
        })}
        {/* lyn */}
        {bolt > 0 && <path d={`M${x + 820},${y} L${x + 760},${y + 200} L${x + 820},${y + 210} L${x + 720},${y + 470}`} stroke="#f4eaff" strokeWidth={8} fill="none" opacity={bolt} />}
        {/* rækkehuse overfor */}
        {Array.from({ length: houses }).map((_, i) => {
          const hx = x - 60 + i * 220;
          const ht = y + 560 + (i % 2) * 50;
          const lit = clamp(chain * (houses + 1) - i);
          return (
            <g key={i}>
              <path d={`M${hx},${ht} L${hx + 110},${ht - 110} L${hx + 220},${ht} L${hx + 220},${y + h} L${hx},${y + h}Z`} fill={i % 2 ? "#120c1a" : "#160e20"} />
              <path d={`M${hx},${ht} L${hx + 110},${ht - 110} L${hx + 220},${ht}`} stroke="#3a2a4a" strokeWidth={4} fill="none" />
              {[0, 1].map((r) =>
                [0, 1].map((c) => {
                  const on = random(`hw${i}${r}${c}`) < 0.5 || lit > 0.5;
                  return <rect key={`${r}${c}`} x={hx + 40 + c * 90} y={ht + 60 + r * 170} width={50} height={80} fill={on ? "#ffb44a" : "#1e1630"} opacity={on ? 0.75 : 1} />;
                }),
              )}
              <rect x={hx + 85} y={y + h - 230} width={50} height={110} fill="#0a060c" />
              <rect x={hx + 70} y={y + h - 120} width={80} height={20} fill="#2a2030" />
              <Pumpkin id={`hp${i}`} x={hx + 50} y={y + h - 100} s={0.28} lit={lit} t={t} />
              <Pumpkin id={`hq${i}`} x={hx + 170} y={y + h - 100} s={0.22} lit={clamp(lit * 1.2 - 0.2)} t={t} grin={1} />
            </g>
          );
        })}
        {/* gadelygte */}
        <rect x={x + 700} y={y + 520} width={12} height={h - 520} fill="#06040a" />
        <path d={`M${x + 690},${y + 520} L${x + 722},${y + 520} L${x + 740},${y + 560} L${x + 672},${y + 560}Z`} fill="#06040a" />
        <circle cx={x + 706} cy={y + 560} r={80} fill="url(#rWarm)" opacity={0.6} />
        {/* tåge */}
        {Array.from({ length: 7 }).map((_, i) => (
          <ellipse key={i} cx={x + ((i * 260 + t * (25 + i * 6)) % (w + 600)) - 300} cy={y + h - 120 + (i % 3) * 30} rx={340} ry={90} fill="url(#rFog)" />
        ))}
      </g>
      {/* karm, sprosser */}
      <rect x={x - 30} y={y - 30} width={w + 60} height={h + 60} fill="none" stroke="#2a2030" strokeWidth={30} />
      <rect x={x + w / 2 - 10} y={y} width={20} height={h} fill="#2a2030" />
      <rect x={x} y={y + h * 0.4} width={w} height={18} fill="#2a2030" />
      <rect x={x - 80} y={y + h + 20} width={w + 160} height={36} fill="#3a2e3a" />
      {/* spindelvæv i vindueshjørne */}
      <g stroke="#e0d8f0" strokeWidth={2} opacity={0.3} fill="none">
        {[0, 1, 2, 3].map((k) => (
          <path key={k} d={`M${x + w},${y} L${x + w - 200 * Math.cos((k * Math.PI) / 6)},${y + 200 * Math.sin((k * Math.PI) / 6)}`} />
        ))}
        {[60, 120, 180].map((r) => (
          <path key={r} d={`M${x + w - r},${y} Q${x + w - r * 0.8},${y + r * 0.4} ${x + w - r * 0.5},${y + r * 0.86} Q${x + w - r * 0.2},${y + r * 0.9} ${x + w},${y + r}`} />
        ))}
      </g>
      {/* koldt+varmt lys ind i rummet */}
      <ellipse cx={x + w / 2} cy={y + h * 0.7} rx={w * 1.1} ry={h * 0.9} fill="url(#rWinLight)" opacity={0.9} style={{ mixBlendMode: "screen" }} />
    </g>
  );
};

/* ---------- D: lounge: kalender, lampe, sofa, sofabord, spøgelse ---------- */
export const Calendar: React.FC<{ t: number; day: number; flip: number }> = ({ day, flip }) => {
  const { x, y, w, h } = CAL;
  const d = Math.max(1, Math.min(31, Math.round(day)));
  return (
    <g>
      <rect x={x + 10} y={y + 14} width={w} height={h} fill="#000" opacity={0.45} filter="url(#fBlur6)" />
      <rect x={x} y={y} width={w} height={h} fill="#efe6d4" />
      <rect x={x} y={y} width={w} height={110} fill="#d8621a" />
      <text x={x + w / 2} y={y + 82} textAnchor="middle" fontFamily="Anton" fontSize={70} fill="#fff6e6" letterSpacing={4}>OKTOBER</text>
      <text x={x + w / 2} y={y + 330} textAnchor="middle" fontFamily="Anton" fontSize={220} fill={d === 31 ? "#c8181a" : "#1a1214"}>{d}</text>
      {d === 31 && <text x={x + w / 2} y={y + 394} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={40} fill="#c8181a">halloween</text>}
      {/* blad der rives af */}
      {flip > 0 && flip < 1 && (
        <g transform={`translate(${x + w / 2 + flip * 200},${y + 110 + flip * 300}) rotate(${flip * 70})`} opacity={1 - flip}>
          <rect x={-w / 2} y={0} width={w} height={h - 110} fill="#f6eedd" />
          <text x={0} y={220} textAnchor="middle" fontFamily="Anton" fontSize={200} fill="#1a1214">{Math.max(1, d - 1)}</text>
        </g>
      )}
      <rect x={x + w / 2 - 8} y={y - 30} width={16} height={36} fill="#6a6a70" />
    </g>
  );
};

export const FloorLamp: React.FC<{ x: number; t: number }> = ({ x }) => (
  <g>
    <rect x={x - 6} y={900} width={12} height={FLOOR - 900} fill="#1a1416" />
    <ellipse cx={x} cy={FLOOR} rx={70} ry={14} fill="#1a1416" />
    <path d={`M${x - 120},${900} L${x + 120},${900} L${x + 80},${740} L${x - 80},${740}Z`} fill="#e8b878" />
    <path d={`M${x - 120},${900} L${x + 120},${900} L${x + 80},${740} L${x - 80},${740}Z`} fill="url(#gGlassBottle)" opacity={0.3} />
    <ellipse cx={x} cy={900} rx={400} ry={500} fill="url(#rWarm)" opacity={0.55} style={{ mixBlendMode: "screen" }} />
  </g>
);

export const Sofa: React.FC<{ part: "back" | "front" }> = ({ part }) => {
  const { x0, x1, seat, base } = SOFA;
  if (part === "back")
    return (
      <g>
        <ellipse cx={(x0 + x1) / 2} cy={base} rx={(x1 - x0) * 0.6} ry={40} fill="#000" opacity={0.5} />
        <rect x={x0} y={seat - 360} width={x1 - x0} height={380} rx={60} fill="url(#gSofa)" />
        {[0, 1, 2].map((i) => (
          <rect key={i} x={x0 + 40 + i * ((x1 - x0 - 80) / 3)} y={seat - 330} width={(x1 - x0 - 80) / 3 - 16} height={300} rx={40} fill="#4a1622" stroke="#2a0810" strokeWidth={4} />
        ))}
        <rect x={x0 + 40} y={seat - 40} width={x1 - x0 - 80} height={100} rx={30} fill="#5a1e2a" />
      </g>
    );
  return (
    <g>
      <rect x={x0 + 20} y={seat + 40} width={x1 - x0 - 40} height={base - seat - 60} rx={24} fill="#3a0e18" />
      <rect x={x0 - 60} y={seat - 160} width={110} height={base - seat + 140} rx={40} fill="#4a1420" />
      <rect x={x1 - 50} y={seat - 160} width={110} height={base - seat + 140} rx={40} fill="#4a1420" />
      <rect x={x0 - 60} y={seat - 160} width={110} height={30} rx={15} fill="#7a2a3a" opacity={0.6} />
      <rect x={x1 - 50} y={seat - 160} width={110} height={30} rx={15} fill="#7a2a3a" opacity={0.6} />
    </g>
  );
};

export const CoffeeTable: React.FC = () => {
  const { x0, x1, y } = CT;
  return (
    <g>
      {[x0 + 40, x1 - 60].map((lx) => (
        <rect key={lx} x={lx} y={y + 20} width={24} height={200} fill="#1a1010" />
      ))}
      <path d={`M${x0 + 60},${y - 150} L${x1 - 60},${y - 150} L${x1},${y} L${x0},${y}Z`} fill="#2a1a14" />
      <path d={`M${x0 + 60},${y - 150} L${x1 - 60},${y - 150} L${x1},${y} L${x0},${y}Z`} fill="url(#gGlassBottle)" opacity={0.12} />
      <rect x={x0} y={y} width={x1 - x0} height={26} fill="#120a08" />
    </g>
  );
};

export const Ghost: React.FC<{ x: number; t: number; sad: number; alone: number }> = ({ x, t, sad, alone }) => {
  const sw = Math.sin(t * 1.4) * 5 * (1 - sad * 0.5);
  return (
    <g transform={`translate(${x},120) rotate(${sw})`}>
      <line x1={0} y1={-80} x2={0} y2={60} stroke="#cfc8d8" strokeWidth={2} opacity={0.6} />
      <path d={`M-110,${200} C-120,60 -70,40 0,40 C70,40 120,60 110,200 L130,${520 + Math.sin(t * 3) * 10} Q90,${480} 60,${530} Q20,${490} -10,${535} Q-50,${490} -80,${530} Q-110,${485} -135,${520 + Math.cos(t * 3) * 10}Z`} fill="#ece8f2" />
      <path d={`M-110,200 C-120,60 -70,40 0,40 C70,40 120,60 110,200 L130,520 Q90,480 60,530 Q20,490 -10,535 Q-50,490 -80,530 Q-110,485 -135,520Z`} fill="url(#gShadeR)" opacity={0.5} />
      <ellipse cx={-36} cy={150 + sad * 6} rx={14} ry={22 - sad * 6} fill="#0a0810" />
      <ellipse cx={34} cy={150 + sad * 6} rx={14} ry={22 - sad * 6} fill="#0a0810" />
      <path d={sad > 0.3 ? "M-24,240 Q0,220 24,240" : "M-16,226 Q0,250 16,226"} stroke="#0a0810" strokeWidth={8} fill="none" strokeLinecap="round" />
      {sad > 0.3 && <ellipse cx={-36} cy={196 + ((t * 120) % 80)} rx={6} ry={9} fill="#8ac8ff" opacity={sad * 0.8} />}
      <ellipse cx={0} cy={320} rx={400} ry={460} fill="#6a8aff" opacity={alone * 0.12} style={{ mixBlendMode: "screen" }} />
    </g>
  );
};
