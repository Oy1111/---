import React from "react";
import { PAL } from "../lib";

/**
 * Noah – tegnet karakter efter pressefoto: mørk hud, kort buzzcut, sort hættejakke
 * med hvid lynlås/snore, mørke joggers, sorte sko med sølv-trekant ("Prada").
 * Origo = mellem fødderne. Højde ca. 1000 enheder.
 */

export type Arm = { a: number; b: number; item?: "cig" | "phone" | "lighter" | "none"; open?: boolean };
export type NoahProps = {
  t: number;
  armL?: Arm;
  armR?: Arm;
  hood?: number; // 0 = nede, 1 = oppe
  look?: number; // -1..1 hoved/øjne til siden
  blink?: boolean;
  mouth?: "closed" | "talk" | "smirk" | "o";
  eyes?: "normal" | "wide" | "lid";
  walk?: number; // gang-fase (radianer), undefined = står
  tint?: string; // rim-light farve
  ember?: number; // cigaret-glød
  phoneGlow?: number;
  phoneFlip?: number; // cigaret vendt (0..1)
};

const D = (deg: number) => (deg * Math.PI) / 180;

export const Defs: React.FC = () => (
  <defs>
    <radialGradient id="skinG" cx="40%" cy="35%" r="75%">
      <stop offset="0" stopColor={PAL.skinL} />
      <stop offset=".55" stopColor={PAL.skin} />
      <stop offset="1" stopColor={PAL.skinD} />
    </radialGradient>
    <linearGradient id="jacketG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#07080b" />
      <stop offset=".35" stopColor={PAL.jacketL} />
      <stop offset=".6" stopColor={PAL.jacket} />
      <stop offset="1" stopColor="#040406" />
    </linearGradient>
    <linearGradient id="pantsG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#101014" />
      <stop offset=".45" stopColor="#2c2d33" />
      <stop offset="1" stopColor="#0b0b0e" />
    </linearGradient>
    <linearGradient id="shoeG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#3a3b42" />
      <stop offset=".5" stopColor="#111115" />
      <stop offset="1" stopColor="#050506" />
    </linearGradient>
    <pattern id="buzz" width="6" height="6" patternUnits="userSpaceOnUse">
      <rect width="6" height="6" fill="#16100c" />
      <circle cx="2" cy="2" r="1.1" fill="#2b2019" />
      <circle cx="5" cy="4.5" r=".8" fill="#0a0705" />
    </pattern>
    <radialGradient id="glowA">
      <stop offset="0" stopColor="#ffd28a" stopOpacity="1" />
      <stop offset=".3" stopColor="#ff8a3c" stopOpacity=".6" />
      <stop offset="1" stopColor="#ff5a1c" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="glowW">
      <stop offset="0" stopColor="#fff" stopOpacity=".9" />
      <stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="glowB">
      <stop offset="0" stopColor="#bfe6ff" stopOpacity=".9" />
      <stop offset="1" stopColor="#5fb8ff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="shadowE">
      <stop offset="0" stopColor="#000" stopOpacity=".7" />
      <stop offset="1" stopColor="#000" stopOpacity="0" />
    </radialGradient>
    <filter id="soft6"><feGaussianBlur stdDeviation="6" /></filter>
    <filter id="soft14"><feGaussianBlur stdDeviation="14" /></filter>
    <filter id="soft30"><feGaussianBlur stdDeviation="30" /></filter>
  </defs>
);

/** Ansigt – center (0,0), rx≈72 ry≈90 */
export const Face: React.FC<{ look?: number; blink?: boolean; mouth?: NoahProps["mouth"]; eyes?: NoahProps["eyes"]; t: number }> = ({ look = 0, blink, mouth = "closed", eyes = "normal", t }) => {
  const lx = look * 10;
  const eyeH = blink ? 1 : eyes === "wide" ? 15 : eyes === "lid" ? 6 : 10;
  const talk = mouth === "talk" ? 6 + Math.abs(Math.sin(t * 19)) * 10 : 0;
  return (
    <g>
      {/* ører */}
      <ellipse cx={-74} cy={8} rx={14} ry={22} fill={PAL.skinD} />
      <ellipse cx={74} cy={8} rx={14} ry={22} fill={PAL.skinD} />
      {/* hoved */}
      <path d="M-70,-30 C-72,-95 72,-95 70,-30 L68,30 C62,82 28,102 0,104 C-28,102 -62,82 -68,30 Z" fill="url(#skinG)" />
      {/* skægstubbe */}
      <path d="M-62,40 C-50,88 -20,100 0,102 C20,100 50,88 62,40 C48,70 24,80 0,80 C-24,80 -48,70 -62,40 Z" fill="#1c100a" opacity=".45" />
      <path d="M-26,58 Q0,50 26,58 Q0,64 -26,58Z" fill="#1c100a" opacity=".55" />
      {/* buzzcut + hårgrænse */}
      <path d="M-71,-26 C-74,-96 74,-96 71,-26 C66,-46 58,-56 40,-58 C14,-62 -14,-62 -40,-58 C-58,-56 -66,-46 -71,-26 Z" fill="url(#buzz)" />
      <path d="M-40,-58 C-14,-62 14,-62 40,-58" stroke="#0b0705" strokeWidth="3" fill="none" opacity=".6" />
      {/* øjenbryn */}
      <path d={`M${-50 + lx},-26 Q${-32 + lx},-36 ${-14 + lx},-27`} stroke="#120a06" strokeWidth="7" strokeLinecap="round" fill="none" />
      <path d={`M${14 + lx},-27 Q${32 + lx},-36 ${50 + lx},-26`} stroke="#120a06" strokeWidth="7" strokeLinecap="round" fill="none" />
      {/* øjne */}
      {[-31, 31].map((ex, i) => (
        <g key={i} transform={`translate(${ex + lx * 0.6},-6)`}>
          <ellipse rx={15} ry={eyeH} fill="#f1e6d8" />
          {!blink && <circle cx={look * 5} cy={eyes === "lid" ? 2 : 0} r={Math.min(8, eyeH)} fill="#1a0e08" />}
          {!blink && <circle cx={look * 5 + 3} cy={-3} r={2.2} fill="#fff" opacity=".9" />}
          <path d={`M-17,${-eyeH + (eyes === "lid" ? 2 : 0)} Q0,${-eyeH - 6} 17,${-eyeH + (eyes === "lid" ? 2 : 0)}`} stroke="#1a0d07" strokeWidth="4" fill="none" />
        </g>
      ))}
      {/* næse */}
      <path d={`M${-4 + lx * 0.4},0 L${-10 + lx * 0.4},32 Q${0 + lx * 0.4},42 ${12 + lx * 0.4},32`} stroke="#3a1e10" strokeWidth="4" fill="none" strokeLinecap="round" />
      <ellipse cx={-14 + lx * 0.4} cy={36} rx={7} ry={4} fill="#2e170c" />
      <ellipse cx={14 + lx * 0.4} cy={36} rx={7} ry={4} fill="#2e170c" />
      {/* mund */}
      <g transform={`translate(${lx * 0.4},62)`}>
        {mouth === "o" ? (
          <ellipse rx={12} ry={14} fill="#1a0806" stroke="#4a2418" strokeWidth="5" />
        ) : talk > 0 ? (
          <>
            <path d={`M-22,0 Q0,${-6} 22,0 Q0,${talk + 6} -22,0Z`} fill="#1a0806" />
            <path d={`M-22,0 Q0,-8 22,0`} stroke="#4a2418" strokeWidth="6" fill="none" />
          </>
        ) : (
          <>
            <path d={mouth === "smirk" ? "M-22,2 Q0,6 24,-6" : "M-22,0 Q0,4 22,0"} stroke="#2a110a" strokeWidth="5" fill="none" strokeLinecap="round" />
            <path d={mouth === "smirk" ? "M-18,5 Q0,16 20,0" : "M-18,4 Q0,15 18,4"} fill="#4a2418" opacity=".85" />
          </>
        )}
      </g>
      {/* lys-kant på kind */}
      <path d="M56,-20 C66,10 62,50 44,78" stroke="#c88a60" strokeWidth="4" fill="none" opacity=".35" />
    </g>
  );
};

const Hand: React.FC<{ open?: boolean }> = ({ open }) =>
  open ? (
    <g>
      <ellipse rx={26} ry={30} fill="url(#skinG)" />
      {[-18, -6, 6, 18].map((x, i) => (
        <rect key={i} x={x - 5} y={-58 + Math.abs(x) * 0.4} width={11} height={34} rx={5} fill={PAL.skin} />
      ))}
      <rect x={-36} y={-20} width={12} height={28} rx={6} fill={PAL.skin} transform="rotate(-35 -30 -6)" />
    </g>
  ) : (
    <g>
      <ellipse rx={25} ry={27} fill="url(#skinG)" />
      <path d="M-18,-10 Q0,-18 18,-10" stroke="#3a1e10" strokeWidth="3" fill="none" />
    </g>
  );

const Item: React.FC<{ item?: Arm["item"]; ember?: number; flip?: number; glow?: number }> = ({ item, ember = 0, flip = 0, glow = 0 }) => {
  if (item === "cig") {
    const r = flip * 180;
    return (
      <g transform={`rotate(${-70 + r})`}>
        <rect x={-4} y={-8} width={78} height={10} rx={4} fill="#f3eee4" />
        <rect x={-4} y={-8} width={22} height={10} rx={3} fill="#d9a35c" />
        <circle cx={76} cy={-3} r={6 + ember * 4} fill="#ff6a2a" />
        <circle cx={76} cy={-3} r={30 + ember * 40} fill="url(#glowA)" opacity={0.5 + ember * 0.5} />
      </g>
    );
  }
  if (item === "lighter") {
    return (
      <g>
        <rect x={-14} y={-50} width={28} height={46} rx={6} fill="#c22a2a" />
        <rect x={-12} y={-60} width={24} height={12} rx={3} fill="#bbb" />
        {ember > 0.05 && (
          <g transform={`translate(0,-64) scale(${0.6 + ember * 0.8})`}>
            <circle r={60} fill="url(#glowA)" opacity={ember} />
            <path d="M0,0 C-12,-14 -8,-34 0,-48 C8,-34 12,-14 0,0Z" fill="#ffd27a" />
            <path d="M0,0 C-6,-8 -4,-20 0,-28 C4,-20 6,-8 0,0Z" fill="#fff6d0" />
          </g>
        )}
      </g>
    );
  }
  if (item === "phone") {
    return (
      <g transform="translate(-6,-40) rotate(-8)">
        {glow > 0 && <circle cx={0} cy={0} r={220} fill="url(#glowB)" opacity={glow * 0.55} />}
        <rect x={-36} y={-70} width={72} height={140} rx={12} fill="#0c0d12" stroke="#4a4c55" strokeWidth="3" />
        <rect x={-30} y={-62} width={60} height={124} rx={8} fill={glow > 0 ? "#bfe3ff" : "#1a1d26"} opacity={0.4 + glow * 0.6} />
      </g>
    );
  }
  return null;
};

const ArmG: React.FC<{ arm: Arm; side: 1 | -1; ember?: number; flip?: number; glow?: number }> = ({ arm, side, ember, flip, glow }) => {
  const L1 = 210, L2 = 190;
  const a = D(arm.a) * side, b = D(arm.b) * side;
  const ex = Math.sin(a) * L1, ey = Math.cos(a) * L1;
  const hx = ex + Math.sin(a + b) * L2, hy = ey + Math.cos(a + b) * L2;
  return (
    <g>
      <line x1={0} y1={0} x2={ex} y2={ey} stroke="url(#jacketG)" strokeWidth={78} strokeLinecap="round" />
      <line x1={0} y1={0} x2={ex} y2={ey} stroke="#000" strokeWidth={78} strokeLinecap="round" opacity=".25" />
      <line x1={ex} y1={ey} x2={hx} y2={hy} stroke={PAL.jacket} strokeWidth={66} strokeLinecap="round" />
      <line x1={ex} y1={ey} x2={hx * 0.98 + ex * 0.02} y2={hy} stroke="#2e3039" strokeWidth={8} strokeLinecap="round" opacity=".6" transform={`translate(${side * -18},0)`} />
      <circle cx={hx} cy={hy} r={34} fill="#0b0b0f" />
      <g transform={`translate(${hx},${hy + 22})`}>
        <Item item={arm.item} ember={ember} flip={flip} glow={glow} />
        <Hand open={arm.open} />
      </g>
    </g>
  );
};

export const Noah: React.FC<NoahProps> = ({ t, armL = { a: 8, b: 4 }, armR = { a: 8, b: 4 }, hood = 0, look = 0, blink, mouth = "closed", eyes = "normal", walk, tint = "#7fb6ff", ember = 0, phoneGlow = 0, phoneFlip = 0 }) => {
  const bob = walk !== undefined ? Math.abs(Math.sin(walk)) * -14 : Math.sin(t * 2.2) * 3;
  const lg = walk !== undefined ? Math.sin(walk) * 22 : 0;
  const isBlink = blink ?? ((t * 0.7) % 3.1 < 0.09);
  return (
    <g>
      <ellipse cx={0} cy={6} rx={230} ry={36} fill="url(#shadowE)" />
      {/* ben */}
      {[-1, 1].map((s) => (
        <g key={s} transform={`rotate(${s * lg} ${s * 60} -470)`}>
          <path d={`M${s * 60 - 62},-470 L${s * 60 + 62},-470 L${s * 64 + 50},-60 L${s * 64 - 50},-60 Z`} fill="url(#pantsG)" />
          <path d={`M${s * 60 - 40},-300 Q${s * 60},-290 ${s * 60 + 40},-305`} stroke="#000" strokeWidth="4" fill="none" opacity=".4" />
          {/* sko */}
          <g transform={`translate(${s * 70},-10)`}>
            <path d={`M${-62 + s * 8},0 Q${-64 + s * 8},-56 ${-20},-62 L${30},-62 Q${78 * s > 0 ? 82 : 58},-40 ${s > 0 ? 86 : 60},0 Z`} fill="url(#shoeG)" transform={s < 0 ? "scale(-1,1)" : ""} />
            <rect x={-66} y={-8} width={150} height={12} rx={6} fill="#e9e6df" transform={s < 0 ? "scale(-1,1)" : ""} />
            <path d="M-4,-44 L10,-44 L3,-32Z" fill="#cfd3dc" stroke="#fff" strokeWidth="1" transform={s < 0 ? "scale(-1,1)" : ""} />
          </g>
        </g>
      ))}
      <g transform={`translate(0,${bob})`}>
        {/* bagerste arm */}
        <g transform="translate(-150,-780)">
          <ArmG arm={armL} side={-1} ember={ember} flip={phoneFlip} glow={phoneGlow} />
        </g>
        {/* krop / jakke */}
        <path d="M-150,-800 C-170,-760 -176,-560 -168,-420 L168,-420 C176,-560 170,-760 150,-800 C100,-830 -100,-830 -150,-800 Z" fill="url(#jacketG)" />
        <path d="M-168,-440 L168,-440 L166,-404 L-166,-404Z" fill="#08080b" />
        {/* lynlås + snore */}
        <line x1={0} y1={-800} x2={0} y2={-410} stroke="#e8e8ee" strokeWidth="7" />
        <line x1={-3} y1={-800} x2={-3} y2={-410} stroke="#9ca0aa" strokeWidth="2" />
        <path d="M-32,-806 C-36,-760 -40,-720 -36,-680" stroke="#f2f2f2" strokeWidth="5" fill="none" />
        <path d="M32,-806 C36,-760 40,-722 34,-690" stroke="#f2f2f2" strokeWidth="5" fill="none" />
        <rect x={-42} y={-684} width={10} height={16} rx={3} fill="#bbb" />
        <rect x={28} y={-694} width={10} height={16} rx={3} fill="#bbb" />
        {/* lomme-sømme */}
        <path d="M-130,-560 L-60,-470" stroke="#000" strokeWidth="4" opacity=".5" />
        <path d="M130,-560 L60,-470" stroke="#000" strokeWidth="4" opacity=".5" />
        {/* rim light */}
        <path d="M152,-790 C168,-720 172,-560 166,-430" stroke={tint} strokeWidth="5" fill="none" opacity=".55" />
        {/* hals */}
        <rect x={-34} y={-860} width={68} height={70} fill={PAL.skinD} />
        {/* hætte nede (krave) */}
        {hood < 0.5 && <path d="M-110,-800 C-120,-860 -70,-880 -40,-850 L40,-850 C70,-880 120,-860 110,-800 C70,-820 -70,-820 -110,-800Z" fill="#0d0e12" />}
        {/* hoved */}
        <g transform={`translate(${look * 12},-930) rotate(${look * 4}) scale(1.22)`}>
          <Face t={t} look={look} blink={isBlink} mouth={mouth} eyes={eyes} />
          {hood > 0 && (
            <g opacity={Math.min(1, hood * 2)} transform={`translate(0,${(1 - hood) * -60})`}>
              <path d="M-108,140 C-130,40 -120,-120 0,-130 C120,-120 130,40 108,140 L84,140 C92,40 84,-70 0,-82 C-84,-70 -92,40 -84,140 Z" fill="#0f1015" />
              <path d="M-84,140 C-92,40 -84,-70 0,-82 C84,-70 92,40 84,140" stroke="#2c2e38" strokeWidth="6" fill="none" />
              <path d={`M116,0 C124,60 116,110 108,140`} stroke={tint} strokeWidth="4" fill="none" opacity=".5" />
            </g>
          )}
        </g>
        {/* forreste arm */}
        <g transform="translate(150,-780)">
          <ArmG arm={armR} side={1} ember={ember} flip={phoneFlip} glow={phoneGlow} />
        </g>
      </g>
    </g>
  );
};

/** Noah set bagfra (hætte/jakke) */
export const NoahBack: React.FC<{ t: number; hood?: number; walk?: number; tint?: string }> = ({ t, hood = 0, walk, tint = "#ffb347" }) => {
  const lg = walk !== undefined ? Math.sin(walk) * 20 : 0;
  const bob = walk !== undefined ? Math.abs(Math.sin(walk)) * -12 : Math.sin(t * 2) * 2;
  return (
    <g>
      <ellipse cx={0} cy={6} rx={220} ry={34} fill="url(#shadowE)" />
      {[-1, 1].map((s) => (
        <g key={s} transform={`rotate(${s * lg} ${s * 60} -470)`}>
          <path d={`M${s * 60 - 62},-470 L${s * 60 + 62},-470 L${s * 64 + 50},-50 L${s * 64 - 50},-50 Z`} fill="url(#pantsG)" />
          <path d={`M${s * 64 - 58},-56 L${s * 64 + 58},-56 L${s * 64 + 60},0 L${s * 64 - 60},0Z`} fill="#0b0b0e" />
          <rect x={s * 64 - 62} y={-8} width={124} height={10} rx={5} fill="#e9e6df" />
        </g>
      ))}
      <g transform={`translate(0,${bob})`}>
        {[-1, 1].map((s) => (
          <path key={s} d={`M${s * 150},-790 C${s * 190},-700 ${s * 196},-560 ${s * 186},-430`} stroke={PAL.jacket} strokeWidth="74" strokeLinecap="round" fill="none" />
        ))}
        <path d="M-150,-800 C-170,-760 -176,-560 -168,-420 L168,-420 C176,-560 170,-760 150,-800 C100,-830 -100,-830 -150,-800 Z" fill="url(#jacketG)" />
        <path d="M-160,-700 C-60,-690 60,-690 160,-700" stroke="#000" strokeWidth="4" opacity=".4" fill="none" />
        <path d="M152,-790 C168,-720 172,-560 166,-430" stroke={tint} strokeWidth="6" fill="none" opacity=".6" />
        <path d="M-152,-790 C-168,-720 -172,-560 -166,-430" stroke={tint} strokeWidth="6" fill="none" opacity=".4" />
        <rect x={-34} y={-860} width={68} height={70} fill={PAL.skinD} />
        <g transform="translate(0,-930) scale(1.22)">
          <ellipse cx={-74} cy={8} rx={14} ry={22} fill={PAL.skinD} />
          <ellipse cx={74} cy={8} rx={14} ry={22} fill={PAL.skinD} />
          <path d="M-70,-30 C-72,-95 72,-95 70,-30 L68,40 C60,90 -60,90 -68,40 Z" fill="url(#buzz)" />
          <path d="M-60,60 C-30,84 30,84 60,60 L60,96 L-60,96Z" fill={PAL.skinD} />
        </g>
        {hood > 0 ? (
          <path transform={`translate(0,${-930 + (1 - hood) * 140}) scale(1.22)`} d="M-112,150 C-134,40 -120,-128 0,-136 C120,-128 134,40 112,150 Z" fill="#101116" stroke={tint} strokeOpacity=".4" strokeWidth="5" />
        ) : (
          <path d="M-120,-790 C-130,-880 130,-880 120,-790 C90,-760 -90,-760 -120,-790Z" fill="#0d0e12" stroke="#262832" strokeWidth="4" />
        )}
      </g>
    </g>
  );
};

/** Brormand – beige puffer, kasket */
export const Bro: React.FC<{ t: number; walk?: number; armUp?: number; color?: string }> = ({ t, walk, armUp = 0, color = "#b59a6e" }) => {
  const lg = walk !== undefined ? Math.sin(walk) * 20 : 0;
  const bob = walk !== undefined ? Math.abs(Math.sin(walk)) * -12 : Math.sin(t * 2.4 + 1) * 3;
  return (
    <g>
      <ellipse cx={0} cy={6} rx={220} ry={34} fill="url(#shadowE)" />
      {[-1, 1].map((s) => (
        <g key={s} transform={`rotate(${s * lg} ${s * 60} -460)`}>
          <path d={`M${s * 60 - 60},-460 L${s * 60 + 60},-460 L${s * 62 + 48},-50 L${s * 62 - 48},-50 Z`} fill="#1d2230" />
          <path d={`M${s * 64 - 60},-56 L${s * 64 + 62},-56 L${s * 64 + 66},0 L${s * 64 - 60},0Z`} fill="#eeeae2" />
        </g>
      ))}
      <g transform={`translate(0,${bob})`}>
        <path d={`M-160,-770 C-200,-680 -214,-560 -200,-470`} stroke={color} strokeWidth="86" strokeLinecap="round" fill="none" />
        <path d={`M160,-770 C${200 + armUp * 40},${-680 - armUp * 240} ${210 + armUp * 10},${-560 - armUp * 420} ${200 - armUp * 10},${-470 - armUp * 520}`} stroke={color} strokeWidth="86" strokeLinecap="round" fill="none" />
        <circle cx={200 - armUp * 10} cy={-450 - armUp * 540} r={28} fill="#c8946a" />
        <circle cx={-200} cy={-450} r={28} fill="#c8946a" />
        <path d="M-166,-790 C-190,-700 -190,-540 -176,-420 L176,-420 C190,-540 190,-700 166,-790 C110,-830 -110,-830 -166,-790Z" fill={color} />
        {[-700, -620, -540, -470].map((y) => (
          <path key={y} d={`M-176,${y} Q0,${y + 22} 176,${y}`} stroke="#7d6644" strokeWidth="5" fill="none" />
        ))}
        <line x1={0} y1={-800} x2={0} y2={-420} stroke="#6e5a3c" strokeWidth="5" />
        <rect x={-34} y={-860} width={68} height={70} fill="#b07a52" />
        <g transform="translate(0,-950)">
          <path d="M-68,-30 C-70,-92 70,-92 68,-30 L66,30 C60,80 28,100 0,102 C-28,100 -60,80 -66,30 Z" fill="#c08a60" />
          <path d="M-58,40 C-48,86 -20,98 0,100 C20,98 48,86 58,40 C40,74 -40,74 -58,40Z" fill="#2a1a10" opacity=".7" />
          <circle cx={-26} cy={-4} r={7} fill="#1a0e08" />
          <circle cx={26} cy={-4} r={7} fill="#1a0e08" />
          <path d="M-18,56 Q0,66 18,56" stroke="#3a1c10" strokeWidth="5" fill="none" />
          {/* kasket */}
          <path d="M-76,-30 C-80,-110 80,-110 76,-30 Z" fill="#14161d" />
          <path d="M-76,-32 C-40,-44 70,-44 130,-26 C80,-14 -40,-18 -76,-24Z" fill="#0b0c10" />
          <circle cx={0} cy={-76} r={8} fill="#2b2e38" />
        </g>
      </g>
    </g>
  );
};

/** Silhuet af festgæst */
export const Guest: React.FC<{ x: number; y: number; s?: number; t: number; seed: number; cap?: boolean; col?: string; dance?: number }> = ({ x, y, s = 1, t, seed, cap, col = "#0a0c14", dance = 0 }) => {
  const sw = Math.sin(t * (2 + (seed % 3)) + seed) * (4 + dance * 18);
  const hop = dance > 0 ? Math.abs(Math.sin(t * 6 + seed)) * -30 * dance : 0;
  return (
    <g transform={`translate(${x},${y + hop}) scale(${s}) rotate(${sw * 0.3})`}>
      <path d="M-120,0 C-130,-160 -110,-300 -80,-330 C-40,-350 40,-350 80,-330 C110,-300 130,-160 120,0Z" fill={col} />
      <circle cx={0} cy={-400} r={62} fill={col} />
      {cap && <path d="M-64,-410 C-66,-480 66,-480 64,-410 Z M-64,-414 L110,-408 L-60,-398Z" fill={col} />}
      <path d="M80,-320 C110,-300 128,-160 120,0" stroke="#7fb6ff" strokeWidth="4" opacity=".25" fill="none" />
    </g>
  );
};
