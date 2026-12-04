import React from "react";
import { clamp, easeOut, rnd } from "../lib";
import { FB, F1, F2 } from "./Building";

/** Publikum i kælderen: silhuetter med farvet lyskant, hopper på beatet */
export const Crowd: React.FC<{ t: number; jump: number; beat: number; x0: number; x1: number; y: number; s?: number; seed: string; dark?: number }> = ({ t, jump, beat, x0, x1, y, s = 1, seed, dark = 0 }) => {
  const n = Math.floor((x1 - x0) / (110 * s));
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const x = x0 + i * 110 * s + rnd(seed + i) * 40;
        const h = (300 + rnd(seed + "h" + i) * 70) * s;
        const ph = rnd(seed + "p" + i);
        const up = (jump * Math.abs(Math.sin(t * 6.8 + ph * 3)) * 70 + beat * 18) * s;
        const armsUp = jump > 0.3 || ph > 0.6;
        const rim = i % 2 ? "#ff3dc8" : "#3de0ff";
        const longHair = ph > 0.55;
        return (
          <g key={i} transform={`translate(${x},${y - up})`}>
            <path d={`M${-34 * s},0 L${-40 * s},${-h * 0.55} Q0,${-h * 0.7} ${40 * s},${-h * 0.55} L${34 * s},0Z`} fill={dark ? "#05040a" : "#0c0a14"} />
            <circle cx={0} cy={-h * 0.78} r={30 * s} fill="#0c0a14" />
            {longHair && <path d={`M${-32 * s},${-h * 0.8} Q0,${-h * 0.95} ${32 * s},${-h * 0.8} L${36 * s},${-h * 0.58} L${-36 * s},${-h * 0.58}Z`} fill="#0c0a14" />}
            {armsUp ? (
              <g stroke="#0c0a14" strokeWidth={18 * s} strokeLinecap="round">
                <path d={`M${-34 * s},${-h * 0.6} L${-70 * s},${-h * 0.95 - Math.sin(t * 6.8 + ph) * 10}`} />
                <path d={`M${34 * s},${-h * 0.6} L${66 * s},${-h * 0.98 + Math.sin(t * 6.8 + ph) * 10}`} />
              </g>
            ) : null}
            <path d={`M${36 * s},${-h * 0.55} L${32 * s},0`} stroke={rim} strokeWidth={4} opacity={0.7} />
            <circle cx={0} cy={-h * 0.78} r={30 * s} fill="none" stroke={rim} strokeWidth={3} opacity={0.6} strokeDasharray={`${40 * s} 200`} />
          </g>
        );
      })}
    </g>
  );
};

/** Højttalerstabel med membraner der pumper */
export const Speaker: React.FC<{ x: number; y: number; t: number; pump: number; s?: number }> = ({ x, y, t, pump, s = 1 }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    {[0, 1].map((j) => (
      <g key={j} transform={`translate(0,${-j * 330})`}>
        <rect x={-140} y={-330} width={280} height={320} rx={10} fill="#111116" stroke="#2a2a34" strokeWidth={6} />
        <circle cx={0} cy={-200} r={100 + pump * 10} fill="#1d1d26" />
        <circle cx={0} cy={-200} r={80 + pump * 14} fill="#0a0a0e" stroke="#3a3a48" strokeWidth={5} />
        <circle cx={0} cy={-200} r={30 + pump * 8} fill="#2a2a36" />
        <circle cx={-12} cy={-212} r={8} fill="#fff" opacity={0.3} />
        <circle cx={0} cy={-60} r={34} fill="#1d1d26" />
        <circle cx={0} cy={-60} r={20} fill="#0a0a0e" />
      </g>
    ))}
    {/* trykbølger */}
    {pump > 0.05 && [0, 1, 2].map((i) => (
      <circle key={i} cx={0} cy={-530} r={120 + i * 90 + (1 - pump) * 200} fill="none" stroke="#ff3dc8" strokeWidth={8} opacity={pump * (0.6 - i * 0.18)} />
    ))}
  </g>
);

/** DJ-pult med neon-skilt (lyser bogstav for bogstav) */
export const DjBooth: React.FC<{ x: number; y: number; t: number; sign: number; wave: number }> = ({ x, y, t, sign, wave }) => {
  const txt = "MUNKEN & BALKEN";
  return (
    <g>
      {/* neon på væggen bag */}
      <g transform={`translate(${x},${y - 820})`}>
        {txt.split("").map((ch, i) => {
          const on = clamp(sign * txt.length - i) > 0.5;
          const fl = on ? 0.85 + 0.15 * Math.sin(t * 30 + i) : 0.15;
          return (
            <text key={i} x={-430 + i * 58} y={0} fontFamily="Anton" fontSize={96} fill={on ? "#ffe0f4" : "#3a2a40"} opacity={fl} filter={on ? "url(#fNeon)" : undefined} style={{ fill: on ? "#ffd6f2" : "#3a2a40" }}>
              {ch}
            </text>
          );
        })}
        <rect x={-460} y={-110} width={920} height={150} rx={20} fill="none" stroke="#ff3dc8" strokeWidth={6} opacity={sign > 0.95 ? 0.8 : 0.1} filter="url(#fNeon)" />
      </g>
      {/* pult */}
      <g transform={`translate(${x},${y})`}>
        <rect x={-380} y={-300} width={760} height={300} fill="#141018" />
        <rect x={-380} y={-300} width={760} height={18} fill="#ff3dc8" opacity={0.8} />
        <rect x={-360} y={-260} width={720} height={240} fill="#1d1824" />
        <text x={0} y={-110} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#3de0ff" opacity={0.85}>UDE AF KONTROL</text>
        {/* lydbølge */}
        <path d={Array.from({ length: 60 }).map((_, i) => `${i ? "L" : "M"}${-330 + i * 11},${-50 + Math.sin(i * 0.6 + t * 12) * 26 * wave * (0.4 + rnd("wv" + i))}`).join(" ")} stroke="#ff3dc8" strokeWidth={5} fill="none" opacity={0.3 + wave * 0.7} />
        {/* pladespillere oven på pulten */}
        {[-220, 220].map((dx, i) => (
          <g key={i} transform={`translate(${dx},-320)`}>
            <rect x={-130} y={-40} width={260} height={40} rx={6} fill="#2a2a34" />
            <ellipse cx={0} cy={-40} rx={110} ry={20} fill="#0a0a0e" />
            <ellipse cx={0} cy={-40} rx={40} ry={8} fill="#c8202e" />
            <path d={`M0,-40 L${Math.cos(t * 6 + i) * 100},${-40 + Math.sin(t * 6 + i) * 18}`} stroke="#fff" strokeWidth={3} opacity={0.5} />
          </g>
        ))}
        <rect x={-60} y={-350} width={120} height={50} rx={6} fill="#2a2a34" />
        {[0, 1, 2, 3].map((i) => <rect key={i} x={-48 + i * 26} y={-344 + (Math.sin(t * 9 + i) + 1) * 8} width={14} height={10} fill="#3de0ff" />)}
      </g>
    </g>
  );
};

export const Lasers: React.FC<{ t: number; x: number; y: number; k: number }> = ({ t, x, y, k }) => (
  <g opacity={k} style={{ mixBlendMode: "screen" }}>
    {Array.from({ length: 12 }).map((_, i) => {
      const a = Math.PI / 2 + Math.sin(t * 1.3 + i * 0.7) * 0.9;
      return <path key={i} d={`M${x},${y} L${x + Math.cos(a) * 2200},${y + Math.sin(a) * 2200}`} stroke={i % 3 ? "#3de0ff" : "#ff3dc8"} strokeWidth={4} opacity={0.55} />;
    })}
    <circle cx={x} cy={y} r={40} fill="url(#rCyan)" />
  </g>
);

/** Sneakers der tramper (gulvet ryster) */
export const Sneakers: React.FC<{ x: number; y: number; t: number; at: number; s?: number }> = ({ x, y, t, at, s = 1 }) => {
  const d = t - at;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      {[-1, 1].map((sd, i) => {
        const ph = Math.max(0, Math.sin(t * 6.8 * 2 + i * Math.PI));
        const lift = d > -0.4 ? ph * 70 : 0;
        return (
          <g key={sd} transform={`translate(${sd * 110},${-lift})`}>
            <path d="M-90,-10 C-92,-70 -30,-90 10,-80 C60,-70 80,-40 120,-30 C150,-24 160,-10 150,0 L-90,0Z" fill="#f2f0ea" />
            <path d="M-90,-10 L150,-10 L150,10 L-90,10Z" fill="#e0dcd2" />
            <path d="M-92,6 L152,6" stroke="#c8202e" strokeWidth={8} />
            <path d="M-20,-72 L40,-50 M-10,-80 L50,-56 M0,-86 L58,-62" stroke="#1a1a20" strokeWidth={5} />
            <path d="M-60,-40 Q20,-20 100,-26" stroke="#c8202e" strokeWidth={10} fill="none" />
            <rect x={-80} y={-200} width={70} height={130} fill="#1a2a4a" />
            {lift < 10 && d > -0.4 && <ellipse cx={30} cy={12} rx={180} ry={20} fill="#c9a26a" opacity={0.4} />}
          </g>
        );
      })}
      {/* støv-puf ved hvert tramp */}
      {d > -0.4 && Array.from({ length: 8 }).map((_, i) => {
        const ph = (t * 6.8 * 2 / Math.PI / 2 + i / 8) % 1;
        return <circle key={i} cx={-260 + i * 70 + ph * 30} cy={-ph * 80} r={20 + ph * 30} fill="#d8c8a8" opacity={(1 - ph) * 0.35} />;
      })}
    </g>
  );
};

/** Ølkasse-stabel; kapsler springer af én for én */
export const Crates: React.FC<{ x: number; y: number; t: number; at: number }> = ({ x, y, t, at }) => (
  <g transform={`translate(${x},${y})`}>
    {[0, 1, 2].map((r) =>
      [0, 1].map((c) => (
        <g key={`${r}${c}`} transform={`translate(${c * 300 - 150 + (r % 2) * 20},${-r * 190})`}>
          <rect x={-140} y={-190} width={280} height={190} rx={8} fill="#1d5a2a" />
          <rect x={-140} y={-190} width={280} height={190} rx={8} fill="url(#gShadeR)" opacity={0.5} />
          <rect x={-60} y={-150} width={120} height={40} rx={18} fill="#0d2a12" />
          <text x={0} y={-48} textAnchor="middle" fontFamily="Anton" fontSize={54} fill="#f2e6c8">BAJER</text>
          {r === 2 &&
            Array.from({ length: 5 }).map((_, i) => {
              const bx = -110 + i * 55;
              const popT = at + (c * 5 + i) * 0.09;
              const d = t - popT;
              return (
                <g key={i}>
                  <rect x={bx - 14} y={-300} width={28} height={110} rx={8} fill="#5a3410" />
                  <rect x={bx - 8} y={-340} width={16} height={50} fill="#5a3410" />
                  {d < 0 ? <rect x={bx - 10} y={-350} width={20} height={12} fill="url(#gGold)" /> : d < 1.2 && <rect x={bx - 10 + d * 80} y={-350 - d * 500 + d * d * 600} width={20} height={12} fill="url(#gGold)" transform={`rotate(${d * 700} ${bx + d * 80} ${-344 - d * 500 + d * d * 600})`} />}
                  {d > 0 && d < 0.8 && <ellipse cx={bx} cy={-360 - d * 60} rx={14 + d * 20} ry={10 + d * 14} fill="#fffbea" opacity={0.8 - d} />}
                </g>
              );
            })}
        </g>
      )),
    )}
  </g>
);

/** Cola-flaske og opvaskesvamp på bordpladen (dobbeltbetydning) */
export const ColaSponge: React.FC<{ x: number; y: number; t: number; colaAt: number; spongeAt: number }> = ({ x, y, t, colaAt, spongeAt }) => {
  const kc = easeOut((t - colaAt + 0.1) / 0.3), ks = easeOut((t - spongeAt + 0.1) / 0.3);
  const fizz = clamp((t - colaAt) / 1.5);
  return (
    <g transform={`translate(${x},${y})`}>
      <g transform={`translate(-120,0) scale(${0.6 + 0.4 * kc})`}>
        <path d="M-40,0 L-40,-180 C-40,-220 -16,-240 -14,-290 L-14,-320 L14,-320 L14,-290 C16,-240 40,-220 40,-180 L40,0Z" fill="#3a0a06" />
        <path d="M-34,-10 L-34,-170 L-24,-170 L-24,-10Z" fill="#fff" opacity={0.25} />
        <rect x={-40} y={-140} width={80} height={56} fill="#c8202e" />
        <text x={0} y={-100} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={30} fill="#fff">cola</text>
        <rect x={-16} y={-334} width={32} height={18} fill="#c8202e" />
        {fizz > 0 && fizz < 1 && Array.from({ length: 10 }).map((_, i) => <circle key={i} cx={Math.sin(i * 3 + t * 9) * 30} cy={-340 - ((t * 300 + i * 40) % 200)} r={4} fill="#fff" opacity={0.7} />)}
      </g>
      <g transform={`translate(140,0) scale(${0.6 + 0.4 * ks}) rotate(${Math.sin(t * 3) * 3})`}>
        <rect x={-90} y={-70} width={180} height={50} rx={8} fill="#ffd23d" />
        <rect x={-90} y={-30} width={180} height={30} rx={6} fill="#2a8a3a" />
        {Array.from({ length: 12 }).map((_, i) => <circle key={i} cx={-70 + (i % 6) * 28} cy={-56 + Math.floor(i / 6) * 20} r={5} fill="#d8a81a" />)}
        {ks > 0.5 && Array.from({ length: 6 }).map((_, i) => {
          const ph = (t * 0.8 + i / 6) % 1;
          return <circle key={i} cx={-60 + i * 24} cy={-80 - ph * 160} r={10 + ph * 10} fill="none" stroke="#cfe8ff" strokeWidth={3} opacity={1 - ph} />;
        })}
      </g>
    </g>
  );
};

/** "1. KLASSE"-skilt med VIP-snor */
export const FirstClass: React.FC<{ x: number; y: number; t: number; at: number }> = ({ x, y, t, at }) => {
  const k = easeOut((t - at + 0.15) / 0.35);
  return (
    <g transform={`translate(${x},${y})`}>
      {[-240, 240].map((dx) => (
        <g key={dx}>
          <rect x={dx - 10} y={-260} width={20} height={260} fill="url(#gGold)" />
          <circle cx={dx} cy={-270} r={22} fill="url(#gGold)" />
          <ellipse cx={dx} cy={0} rx={50} ry={12} fill="url(#gGold)" />
        </g>
      ))}
      <path d="M-240,-240 Q0,-120 240,-240" stroke="#a3182c" strokeWidth={22} fill="none" />
      <g transform={`translate(0,${-620 + (1 - k) * -300}) rotate(${Math.sin((t - at) * 6) * 6 * Math.exp(-Math.max(0, t - at) * 2)})`} opacity={clamp(k * 2)}>
        <path d="M0,-200 L0,-60" stroke="#c9b48a" strokeWidth={4} />
        <rect x={-240} y={-60} width={480} height={200} rx={16} fill="#121018" stroke="url(#gGold)" strokeWidth={10} />
        <text x={0} y={60} textAnchor="middle" fontFamily="Anton" fontSize={110} fill="#f6cf6a">1. KLASSE</text>
      </g>
    </g>
  );
};

/** Pengesedler der regner ned / tomme lommer */
export const Money: React.FC<{ t: number; at: number; x0: number; x1: number; y0: number; y1: number }> = ({ t, at, x0, x1, y0, y1 }) => {
  const d = t - at;
  if (d < 0 || d > 2.4) return null;
  return (
    <g opacity={clamp((2.4 - d) * 2)}>
      {Array.from({ length: 26 }).map((_, i) => {
        const x = x0 + rnd("mx" + i) * (x1 - x0) + Math.sin(t * 3 + i) * 40;
        const y = y0 + ((d * (300 + rnd("ms" + i) * 300) + rnd("my" + i) * 200) % (y1 - y0));
        return (
          <g key={i} transform={`translate(${x},${y}) rotate(${Math.sin(t * 4 + i) * 40}) scale(1,${Math.cos(t * 5 + i)})`}>
            <rect x={-60} y={-30} width={120} height={60} rx={4} fill="#9ac88a" />
            <rect x={-50} y={-20} width={100} height={40} rx={4} fill="none" stroke="#4a7a3a" strokeWidth={3} />
            <text x={0} y={12} textAnchor="middle" fontFamily="Anton" fontSize={30} fill="#3a6a2a">500</text>
          </g>
        );
      })}
    </g>
  );
};

/** Vægur der kører rundt og så stopper ("hvorfor stresse") */
export const Clock: React.FC<{ x: number; y: number; t: number; at: number; stopAt: number }> = ({ x, y, t, at, stopAt }) => {
  const spin = t < at ? t * 0.3 : t < stopAt ? at * 0.3 + (t - at) * 14 : at * 0.3 + (stopAt - at) * 14;
  const wob = t > stopAt && t < stopAt + 0.6 ? Math.sin((t - stopAt) * 30) * 6 * (1 - (t - stopAt) / 0.6) : 0;
  return (
    <g transform={`translate(${x},${y}) rotate(${wob})`}>
      <circle r={130} fill="#f6f1e6" stroke="#2a2420" strokeWidth={14} />
      {Array.from({ length: 12 }).map((_, i) => <rect key={i} x={-4} y={-118} width={8} height={22} fill="#2a2420" transform={`rotate(${i * 30})`} />)}
      <rect x={-6} y={-90} width={12} height={90} fill="#2a2420" transform={`rotate(${spin * 30})`} />
      <rect x={-4} y={-112} width={8} height={112} fill="#c8202e" transform={`rotate(${spin * 360})`} />
      <circle r={10} fill="#2a2420" />
    </g>
  );
};

/** Batteri på væggen der lader op (energi) */
export const Battery: React.FC<{ x: number; y: number; t: number; at: number }> = ({ x, y, t, at }) => {
  const k = clamp((t - at + 0.2) / 1.2);
  if (t < at - 0.6) return null;
  const bars = Math.floor(k * 5);
  return (
    <g transform={`translate(${x},${y}) scale(${easeOut((t - at + 0.6) / 0.4)})`}>
      <rect x={-170} y={-90} width={340} height={180} rx={24} fill="#0a0a12" stroke="#f4f1ea" strokeWidth={14} />
      <rect x={170} y={-40} width={30} height={80} rx={8} fill="#f4f1ea" />
      {Array.from({ length: 5 }).map((_, i) => <rect key={i} x={-150 + i * 62} y={-70} width={52} height={140} rx={8} fill={i < bars ? (bars >= 5 ? "#7aff6a" : "#ffd23d") : "#1a1a24"} />)}
      {k > 0.95 && <path d="M10,-160 L-50,10 L0,10 L-20,160 L60,-30 L10,-30 L40,-160Z" fill="#ffe14a" filter="url(#fNeon)" opacity={0.9} transform={`scale(${1 + Math.sin(t * 20) * 0.04})`} />}
    </g>
  );
};

/** Guldpokal */
export const Trophy: React.FC<{ s?: number; t: number }> = ({ s = 1, t }) => (
  <g transform={`scale(${s})`}>
    <circle cx={0} cy={-160} r={170} fill="url(#rHot)" opacity={0.5 + 0.2 * Math.sin(t * 6)} />
    <path d="M-80,-260 L80,-260 C80,-170 50,-120 0,-110 C-50,-120 -80,-170 -80,-260Z" fill="url(#gGold)" />
    <path d="M-80,-240 C-130,-240 -130,-170 -70,-160 M80,-240 C130,-240 130,-170 70,-160" stroke="url(#gGold)" strokeWidth={14} fill="none" />
    <rect x={-12} y={-112} width={24} height={60} fill="url(#gGold)" />
    <rect x={-50} y={-56} width={100} height={30} rx={6} fill="url(#gGold)" />
    <path d="M-50,-240 L-40,-160" stroke="#fff" strokeWidth={8} opacity={0.6} />
    <text x={0} y={-180} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#8a5a14">#1</text>
  </g>
);

/** Stjernekaster med gnister */
export const Sparkler: React.FC<{ t: number; on: number }> = ({ t, on }) => (
  <g>
    <path d="M0,0 L0,-170" stroke="#8a8a96" strokeWidth={5} />
    {on > 0 && (
      <g transform="translate(0,-170)">
        <circle r={160 * on} fill="url(#rHot)" />
        {Array.from({ length: 26 }).map((_, i) => {
          const a = rnd("sp" + i) * Math.PI * 2 + t * 3;
          const ph = (t * 3 + rnd("spp" + i)) % 1;
          const r = ph * (60 + rnd("spr" + i) * 120) * on;
          return <path key={i} d={`M${Math.cos(a) * r},${Math.sin(a) * r} l${Math.cos(a) * 22},${Math.sin(a) * 22}`} stroke="#fff2b0" strokeWidth={3} opacity={1 - ph} />;
        })}
        <circle r={10} fill="#fff" />
      </g>
    )}
  </g>
);

export const KITCHEN_Y = F1;
export const LIVING_Y = F2;
export const CLUB_Y = FB;
