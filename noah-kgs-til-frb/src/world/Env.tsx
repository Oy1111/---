import React from "react";
import { PAL, rnd } from "../lib";

/** Nattehimmel (skærm-rum) */
export const Sky: React.FC<{ top?: string; mid?: string; bot?: string }> = ({ top = PAL.sky0, mid = PAL.sky1, bot = PAL.sky2 }) => (
  <>
    <defs>
      <linearGradient id={`sky${top}${bot}`.replace(/#/g, "")} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={top} />
        <stop offset=".6" stopColor={mid} />
        <stop offset="1" stopColor={bot} />
      </linearGradient>
    </defs>
    <rect x={-3000} y={-3000} width={7080} height={7920} fill={`url(#${`sky${top}${bot}`.replace(/#/g, "")})`} />
  </>
);

/** Sne der falder – i skærm-rum, dybde-lag */
export const Snow: React.FC<{ t: number; n?: number; wind?: number; op?: number }> = ({ t, n = 90, wind = 30, op = 1 }) => (
  <g opacity={op}>
    {Array.from({ length: n }).map((_, i) => {
      const z = 0.3 + rnd(`z${i}`) * 1.2;
      const sp = 60 + z * 110;
      const x0 = rnd(`x${i}`) * 1300 - 110;
      const y = ((rnd(`y${i}`) * 2100 + t * sp) % 2100) - 90;
      const x = ((((x0 + 110 + t * wind * z) % 1300) + 1300) % 1300) - 110 + Math.sin(t * 0.9 + i) * 20;
      return <circle key={i} cx={x} cy={y} r={2 + z * 4} fill="#eef5ff" opacity={0.35 + z * 0.4} />;
    })}
  </g>
);

/** Ånde/røg-puf */
export const Puff: React.FC<{ x: number; y: number; t: number; t0: number; s?: number; col?: string }> = ({ x, y, t, t0, s = 1, col = "#dfe8f5" }) => {
  const d = t - t0;
  if (d < 0 || d > 2.2) return null;
  return (
    <g transform={`translate(${x},${y})`} opacity={Math.max(0, 0.55 * (1 - d / 2.2))}>
      {[0, 1, 2, 3].map((i) => (
        <circle key={i} cx={d * (30 + i * 25) * s} cy={-d * (50 + i * 20) * s} r={(20 + d * 40 + i * 10) * s} fill={col} filter="url(#soft14)" />
      ))}
    </g>
  );
};

/** Boligblok-facade (Nørrebro-agtig) */
export const Block: React.FC<{ x: number; y: number; w: number; h: number; t: number; seed: string; col?: string; party?: number; partyWin?: [number, number] }> = ({ x, y, w, h, t, seed, col = "#1a1f33", party = 0, partyWin }) => {
  const cols = Math.max(3, Math.floor(w / 110));
  const rows = Math.max(3, Math.floor(h / 150));
  const cw = w / cols, rh = h / rows;
  return (
    <g transform={`translate(${x},${y})`}>
      <rect x={0} y={-h} width={w} height={h} fill={col} />
      <rect x={0} y={-h} width={w} height={h} fill="url(#brick)" opacity=".35" />
      <rect x={-10} y={-h - 18} width={w + 20} height={22} fill="#0d1120" />
      {Array.from({ length: rows }).map((_, r) =>
        Array.from({ length: cols }).map((_, c) => {
          const lit = rnd(`${seed}${r}${c}`) > 0.45;
          const isParty = partyWin && partyWin[0] === r && partyWin[1] === c;
          const hue = isParty ? (Math.sin(t * 9) > 0 ? PAL.pink : PAL.violet) : lit ? (rnd(`${seed}h${r}${c}`) > 0.7 ? "#9fc4ff" : PAL.sodium) : "#0a0d18";
          const wx = c * cw + cw * 0.22, wy = -h + r * rh + rh * 0.22;
          return (
            <g key={`${r}${c}`}>
              {(lit || isParty) && <rect x={wx - 20} y={wy - 20} width={cw * 0.56 + 40} height={rh * 0.56 + 40} fill={hue} opacity={isParty ? 0.35 + party * 0.4 : 0.12} filter="url(#soft14)" />}
              <rect x={wx} y={wy} width={cw * 0.56} height={rh * 0.56} fill={hue} opacity={lit || isParty ? 0.9 : 1} />
              <line x1={wx + cw * 0.28} y1={wy} x2={wx + cw * 0.28} y2={wy + rh * 0.56} stroke="#0d1120" strokeWidth="5" />
              <rect x={wx - 6} y={wy + rh * 0.56} width={cw * 0.56 + 12} height={8} fill="#cfd8ea" opacity=".5" />
            </g>
          );
        }),
      )}
      {/* sne på kanten */}
      <path d={`M-10,${-h - 18} Q${w / 2},${-h - 30} ${w + 10},${-h - 18} L${w + 10},${-h - 10} L-10,${-h - 10}Z`} fill="#e8f1ff" opacity=".85" />
    </g>
  );
};

export const BrickDefs: React.FC = () => (
  <defs>
    <pattern id="brick" width="40" height="22" patternUnits="userSpaceOnUse">
      <rect width="40" height="22" fill="none" />
      <path d="M0,11 H40 M20,0 V11 M0,11 V22 M40,11 V22" stroke="#000" strokeWidth="1.5" opacity=".6" />
    </pattern>
    <linearGradient id="carBody" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#4a4f5e" />
      <stop offset=".25" stopColor="#14161d" />
      <stop offset=".7" stopColor="#07080b" />
      <stop offset="1" stopColor="#020203" />
    </linearGradient>
    <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#5d7aa8" />
      <stop offset=".5" stopColor="#141c2c" />
      <stop offset="1" stopColor="#0a0e18" />
    </linearGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#fff6dc" stopOpacity=".55" />
      <stop offset="1" stopColor="#fff6dc" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="floorG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#3a2a20" />
      <stop offset="1" stopColor="#140d09" />
    </linearGradient>
  </defs>
);

/** Sort sedan (Benz-agtig) set fra siden, venstre = front. Origo = midt under bilen. */
export const Benz: React.FC<{ t: number; door?: number; lights?: number; wheelRot?: number }> = ({ t, door = 0, lights = 1, wheelRot = 0 }) => (
  <g>
    <ellipse cx={0} cy={4} rx={560} ry={40} fill="url(#shadowE)" />
    {lights > 0 && <path d="M-520,-150 L-1500,-330 L-1500,60 Z" fill="url(#beam)" opacity={lights * 0.8} transform="scale(1,1)" />}
    {/* karosseri */}
    <path d="M-540,-60 C-546,-140 -520,-180 -430,-196 L-260,-214 C-200,-300 -120,-330 40,-332 C180,-332 260,-300 330,-226 L470,-206 C530,-196 552,-160 548,-60 Z" fill="url(#carBody)" />
    {/* ruder */}
    <path d="M-230,-222 C-180,-290 -110,-314 -10,-316 L-10,-222 Z" fill="url(#glass)" />
    <path d="M10,-316 C140,-316 220,-290 290,-224 L10,-222 Z" fill="url(#glass)" />
    {/* fordør (åbner) */}
    <g transform={`translate(-10,-60) skewY(${door * -8}) scale(${1 - door * 0.55},1)`}>
      <path d="M0,0 L0,-162 L270,-162 L270,0 Z" fill="none" stroke="#000" strokeWidth="4" opacity=".7" />
      {door > 0.1 && <path d="M0,0 L0,-262 L270,-262 L270,0Z" fill="#0a0b0f" opacity={door} />}
    </g>
    <path d="M-520,-150 C-380,-170 380,-170 540,-140" stroke="#9aa6c0" strokeWidth="3" opacity=".5" fill="none" />
    <rect x={-60} y={-150} width={40} height={8} rx={4} fill="#9aa6c0" />
    <rect x={220} y={-150} width={40} height={8} rx={4} fill="#9aa6c0" />
    {/* lygter */}
    <path d="M-544,-120 L-480,-136 L-476,-112 L-544,-100Z" fill="#fff4d6" opacity={0.4 + lights * 0.6} />
    <circle cx={-520} cy={-118} r={60} fill="url(#glowW)" opacity={lights * 0.7} />
    <path d="M548,-130 L500,-140 L500,-112 L548,-104Z" fill="#ff2a3c" />
    <circle cx={530} cy={-120} r={50} fill="#ff2a3c" opacity=".25" filter="url(#soft14)" />
    {/* grill-emblem (generisk) */}
    <circle cx={-536} cy={-160} r={12} fill="none" stroke="#c9cfdb" strokeWidth="3" />
    {/* hjul */}
    {[-340, 330].map((x) => (
      <g key={x} transform={`translate(${x},-40)`}>
        <circle r={92} fill="#050506" />
        <circle r={60} fill="#3a3e48" />
        <g transform={`rotate(${wheelRot})`}>
          {[0, 72, 144, 216, 288].map((a) => (
            <rect key={a} x={-6} y={-56} width={12} height={50} rx={4} fill="#8d94a3" transform={`rotate(${a})`} />
          ))}
        </g>
        <circle r={14} fill="#c9cfdb" />
      </g>
    ))}
    {/* sne på taget */}
    <path d="M-120,-330 C-40,-346 120,-346 200,-326 L180,-318 L-110,-320Z" fill="#eef5ff" opacity=".9" />
  </g>
);

/** Stue-interiør (bag-væg, gulv, lampe) – w x h fra (0,0) top-venstre */
export const Room: React.FC<{ t: number; wall?: string; lamp?: string; party?: number; dull?: number }> = ({ t, wall = "#2a2438", lamp = "#ffcf86", party = 0, dull = 0 }) => (
  <g>
    <rect x={-1000} y={-600} width={3080} height={2200} fill={wall} />
    <rect x={-1000} y={-600} width={3080} height={2200} fill="url(#brick)" opacity=".08" />
    {/* vindue med sne */}
    <rect x={640} y={420} width={300} height={420} fill="#0b1430" stroke="#d9d2c2" strokeWidth="14" />
    <line x1={790} y1={420} x2={790} y2={840} stroke="#d9d2c2" strokeWidth="10" />
    {/* plakat */}
    <rect x={130} y={460} width={230} height={320} fill="#11131c" stroke="#3b3f52" strokeWidth="6" />
    <path d="M160,740 L245,520 L330,740Z" fill="none" stroke={PAL.amber} strokeWidth="6" opacity=".6" />
    {/* gulv */}
    <path d="M-1000,1500 L2080,1500 L2080,2600 L-1000,2600Z" fill="url(#floorG)" />
    {Array.from({ length: 14 }).map((_, i) => (
      <line key={i} x1={-400 + i * 140} y1={1500} x2={-1400 + i * 300} y2={2600} stroke="#000" strokeWidth="3" opacity=".3" />
    ))}
    {/* loftslampe */}
    <line x1={540} y1={-600} x2={540} y2={140} stroke="#111" strokeWidth="5" />
    <path d="M470,140 L610,140 L580,90 L500,90Z" fill="#1a1a1f" />
    <path d="M470,140 L40,1500 L1040,1500 L610,140Z" fill={lamp} opacity={0.06 * (1 - dull * 0.6)} />
    <circle cx={540} cy={150} r={70} fill={lamp} opacity={0.6 * (1 - dull * 0.5)} filter="url(#soft14)" />
    {/* fest-lys */}
    {party > 0 &&
      [0, 1, 2].map((i) => {
        const a = Math.sin(t * (2 + i) + i * 2) * 35;
        return <path key={i} d="M0,0 L-120,1500 L120,1500Z" transform={`translate(${200 + i * 340},-100) rotate(${a})`} fill={[PAL.pink, PAL.violet, PAL.ice][i]} opacity={0.12 * party} />;
      })}
  </g>
);

/** Telefon (forfra), origo = center, 520x1000 */
export const Phone: React.FC<{ children?: React.ReactNode; glow?: number }> = ({ children, glow = 1 }) => (
  <g>
    <rect x={-300} y={-560} width={600} height={1120} rx={70} fill="url(#glowB)" opacity={0.35 * glow} filter="url(#soft30)" />
    <rect x={-270} y={-530} width={540} height={1060} rx={64} fill="#0b0c10" stroke="#5a5e6a" strokeWidth="6" />
    <clipPath id="phoneClip">
      <rect x={-246} y={-506} width={492} height={1012} rx={46} />
    </clipPath>
    <g clipPath="url(#phoneClip)">
      <rect x={-246} y={-506} width={492} height={1012} fill="#0f121a" />
      {children}
    </g>
    <rect x={-60} y={-494} width={120} height={30} rx={15} fill="#000" />
  </g>
);
