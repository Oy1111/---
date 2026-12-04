import React from "react";
import { clamp, easeOut, rnd, smooth } from "../lib";
import { ROOF, XW } from "./Building";
import { Polaroid } from "./Props";

const mix = (a: string, b: string, k: number) => {
  const pa = parseInt(a.slice(1), 16), pb = parseInt(b.slice(1), 16);
  const c = (s: number) => Math.round(((pa >> s) & 255) * (1 - k) + ((pb >> s) & 255) * k);
  return `rgb(${c(16)},${c(8)},${c(0)})`;
};

const City: React.FC<{ y: number; seed: string; col: string; lit: number; tall: number; x0: number; x1: number; litCol: string }> = ({ y, seed, col, lit, tall, x0, x1, litCol }) => {
  const out: React.ReactNode[] = [];
  let x = x0, i = 0;
  while (x < x1) {
    const bw = 90 + rnd(seed + "w" + i) * 160;
    const bh = 120 + rnd(seed + "h" + i) * tall;
    out.push(<rect key={"b" + i} x={x} y={y - bh} width={bw} height={bh + 600} fill={col} />);
    if (rnd(seed + "s" + i) > 0.7) out.push(<path key={"r" + i} d={`M${x + bw / 2},${y - bh - 90} L${x + bw / 2 - 20},${y - bh} L${x + bw / 2 + 20},${y - bh}Z`} fill={col} />);
    for (let wy = y - bh + 24; wy < y; wy += 40)
      for (let wx = x + 14; wx < x + bw - 20; wx += 28)
        if (rnd(seed + wx + "_" + wy) < lit) out.push(<rect key={`w${wx}_${wy}`} x={wx} y={wy} width={12} height={18} fill={litCol} />);
    x += bw + 6;
    i++;
  }
  return <g>{out}</g>;
};

/** Himmel + by + tagterrasse. sun = 0 (nat) .. 1 (solopgang), clouds = 1 (mørke skyer) .. 0 */
export const Roof: React.FC<{
  t: number;
  sun: number;
  clouds: number;
  photos: number;
  chest: number; // 0 lukket .. 1 åben (konfetti)
  chestAt: number;
  sign: number; // KENDT-skiltet tændt 0..1
  glemt: number; // 0 KENDT .. 1 GLEMT
  calendar: number; // sider der flyver (0..1)
  rain: number;
}> = ({ t, sun, clouds, photos, chest, chestAt, sign, glemt, calendar, rain }) => {
  const top = mix("#05071a", "#3a6ab8", sun);
  const mid = mix("#141a44", "#ff9a6a", sun);
  const low = mix("#2a1e48", "#ffe0a0", sun);
  const sunY = ROOF - 300 - sun * 900;
  return (
    <g>
      <defs>
        <linearGradient id="gSkyRoof" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={top} />
          <stop offset="0.6" stopColor={mid} />
          <stop offset="1" stopColor={low} />
        </linearGradient>
      </defs>
      <rect x={-1200} y={-2400} width={XW + 2400} height={ROOF + 2400 + 40} fill="url(#gSkyRoof)" />
      {/* stjerner forsvinder */}
      {Array.from({ length: 60 }).map((_, i) => (
        <circle key={i} cx={-800 + rnd("s" + i) * 3200} cy={-2200 + rnd("sy" + i) * 2400} r={2 + rnd("sr" + i) * 2} fill="#fff" opacity={(1 - sun) * (0.5 + 0.5 * Math.sin(t * 2 + i))} />
      ))}
      {/* sol */}
      <circle cx={1150} cy={sunY} r={900} fill="url(#rWarm)" opacity={sun} />
      <circle cx={1150} cy={sunY} r={170} fill="#fff4c8" opacity={clamp(sun * 1.5)} />
      <circle cx={1150} cy={sunY} r={300} fill="url(#rHot)" opacity={sun * 0.8} />
      {/* solstråler (gudestråler) */}
      {sun > 0.4 && Array.from({ length: 14 }).map((_, i) => {
        const a = (i / 14) * Math.PI * 2 + t * 0.12;
        return <path key={i} d={`M1150,${sunY} L${1150 + Math.cos(a) * 2600},${sunY + Math.sin(a) * 2600} L${1150 + Math.cos(a + 0.09) * 2600},${sunY + Math.sin(a + 0.09) * 2600}Z`} fill="#fff2c8" opacity={(sun - 0.4) * 0.22} />;
      })}
      {/* mørke skyer der opløses */}
      {clouds > 0.01 && Array.from({ length: 9 }).map((_, i) => {
        const cx = -500 + i * 330 + Math.sin(t * 0.3 + i) * 40 + (1 - clouds) * (i % 2 ? 900 : -900);
        const cy = -900 + (i % 3) * 220;
        return (
          <g key={i} opacity={clouds}>
            {[0, 1, 2, 3].map((j) => <circle key={j} cx={cx + j * 90 - 135} cy={cy - (j % 2) * 50} r={120 - Math.abs(j - 1.5) * 20} fill="#1c1a2a" />)}
            <rect x={cx - 230} y={cy} width={460} height={90} rx={45} fill="#1c1a2a" />
          </g>
        );
      })}
      {/* byen */}
      <City y={ROOF - 60} seed="far" col={mix("#0e1430", "#b88aa8", sun * 0.8)} lit={0.25 * (1 - sun)} tall={600} x0={-1200} x1={XW + 1200} litCol="#ffcf7a" />
      <City y={ROOF + 20} seed="near" col={mix("#070a1c", "#5a3a5a", sun * 0.8)} lit={0.3 * (1 - sun * 0.7)} tall={300} x0={-1200} x1={XW + 1200} litCol="#ffb85a" />
      {/* tagterrassens rækværk + gulv */}
      <rect x={-50} y={ROOF - 40} width={XW + 100} height={40} fill="#5a3a22" />
      <rect x={-50} y={ROOF - 200} width={XW + 100} height={10} fill="#2a2a30" />
      {Array.from({ length: 18 }).map((_, i) => <rect key={i} x={-40 + i * 96} y={ROOF - 200} width={8} height={160} fill="#2a2a30" />)}
      {/* lyskæde med polaroids (minder) */}
      {(() => {
        const pts = Array.from({ length: 9 }).map((_, i) => [80 + i * 180, ROOF - 640 + Math.sin((i / 8) * Math.PI) * 120] as [number, number]);
        return (
          <g>
            <path d={"M" + pts.map((p) => p.join(",")).join(" L")} stroke="#2a1e12" strokeWidth={4} fill="none" />
            {pts.map(([x, y], i) => (
              <g key={i}>
                <circle cx={x} cy={y + 10} r={44} fill="url(#rHot)" opacity={0.4 * (1 - sun * 0.5)} />
                <circle cx={x} cy={y + 10} r={9} fill="#fff2c0" />
              </g>
            ))}
            {pts.slice(0, 8).map(([x, y], i) => {
              const k = clamp(photos * 8 - i);
              if (k <= 0) return null;
              const flut = Math.sin(t * 4 + i) * 8;
              return <Polaroid key={i} x={x + 30} y={y + 30 - (1 - easeOut(k)) * 200} rot={(i % 2 ? 6 : -6) + flut} motif={i + 7} k={1} s={0.9} />;
            })}
          </g>
        );
      })()}
      {/* KENDT/GLEMT-skilt på stillads */}
      <g transform={`translate(800,${ROOF - 1020}) scale(0.62)`}>
        <path d="M-560,0 L-560,700 M560,0 L560,700 M-560,350 L560,350" stroke="#2a2a30" strokeWidth={14} />
        {"KENDT".split("").map((ch, i) => {
          const g = "GLEMT"[i];
          const fl = clamp(glemt * 5 - i);
          const sx = Math.cos(fl * Math.PI);
          const c = fl > 0.5 ? g : ch;
          const lit = sign * (fl > 0.5 ? 0.15 + 0.85 * clamp((glemt - 0.85) / 0.15) * 0 : 1);
          return (
            <g key={i} transform={`translate(${-440 + i * 220},120) scale(${Math.max(0.05, Math.abs(sx))},1)`}>
              <rect x={-95} y={-10} width={190} height={250} rx={10} fill="#1a1a22" />
              <text x={0} y={210} textAnchor="middle" fontFamily="Anton" fontSize={230} fill={lit > 0.5 ? "#fff4d0" : "#4a4a56"}>{c}</text>
              {lit > 0.5 && <circle cx={0} cy={110} r={170} fill="url(#rWarm)" opacity={0.6 * lit} />}
              {Array.from({ length: 6 }).map((_, j) => <circle key={j} cx={-80 + j * 32} cy={0} r={8} fill={lit > 0.5 && (Math.floor(t * 8) + j) % 2 ? "#ffe7a0" : "#5a5040"} />)}
            </g>
          );
        })}
      </g>
      {/* kalender der mister sider */}
      <g transform={`translate(1380,${ROOF - 470})`}>
        <rect x={-90} y={-20} width={180} height={220} fill="#f6f1e6" />
        <rect x={-90} y={-20} width={180} height={56} fill="#c8202e" />
        <text x={0} y={22} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#fff">LØRDAG</text>
        <text x={0} y={160} textAnchor="middle" fontFamily="Anton" fontSize={110} fill="#1a1814">{1 + Math.floor(calendar * 24) % 31}</text>
        {calendar > 0 && calendar < 1 && Array.from({ length: 8 }).map((_, i) => {
          const ph = (calendar * 6 + i / 8) % 1;
          return (
            <g key={i} transform={`translate(${-200 - ph * 900 + i * 30},${-ph * 700 + Math.sin(ph * 9 + i) * 60}) rotate(${ph * 400 + i * 40})`} opacity={1 - ph}>
              <rect x={-70} y={-80} width={140} height={160} fill="#f6f1e6" />
              <rect x={-70} y={-80} width={140} height={36} fill="#c8202e" />
            </g>
          );
        })}
      </g>
      {/* kisten (skattekiste) der springer op med konfetti */}
      <g transform={`translate(1200,${ROOF})`}>
        <ellipse cx={0} cy={0} rx={190} ry={22} fill="#000" opacity={0.4} />
        <rect x={-160} y={-170} width={320} height={170} rx={12} fill="#6a3a1a" />
        {[-100, 0, 100].map((dx) => <rect key={dx} x={dx - 10} y={-170} width={20} height={170} fill="url(#gGold)" />)}
        <g transform={`translate(0,-170) rotate(${-chest * 110} -160 0)`}>
          <path d="M-160,0 L-160,-60 Q0,-150 160,-60 L160,0Z" fill="#7a4a22" />
          <path d="M-160,0 L160,0" stroke="url(#gGold)" strokeWidth={14} />
        </g>
        <rect x={-18} y={-150} width={36} height={44} rx={6} fill="url(#gGold)" />
        {chest > 0.05 && <circle cx={0} cy={-170} r={300} fill="url(#rHot)" opacity={0.6 * clamp(1 - (t - chestAt) / 1.5)} />}
        {chest > 0.05 && Array.from({ length: 70 }).map((_, i) => {
          const d = t - chestAt;
          const a = -Math.PI / 2 + (rnd("ca" + i) - 0.5) * 1.6;
          const sp = 900 + rnd("cs" + i) * 1200;
          const x = Math.cos(a) * sp * d + Math.sin(d * 4 + i) * 30 * d;
          const y = -170 + Math.sin(a) * sp * d + 700 * d * d;
          const cols = ["#ff3d8b", "#ffd23d", "#3dd8ff", "#7aff6a", "#ffffff", "#ff8a3d"];
          return <rect key={i} x={x} y={y} width={18} height={10} fill={cols[i % 6]} transform={`rotate(${d * 500 + i * 37} ${x} ${y})`} opacity={clamp(2.5 - d)} />;
        })}
      </g>
      {/* lille regnsky ("ikke så nemt") */}
      {rain > 0.01 && (
        <g opacity={rain} transform={`translate(${520 + Math.sin(t * 0.8) * 30},${ROOF - 1000})`}>
          {[0, 1, 2].map((j) => <circle key={j} cx={j * 90 - 90} cy={-(j % 2) * 40} r={80} fill="#4a4a5a" />)}
          <rect x={-170} y={0} width={340} height={70} rx={35} fill="#4a4a5a" />
          {Array.from({ length: 14 }).map((_, i) => {
            const ph = (t * 2.2 + i / 14) % 1;
            return <path key={i} d={`M${-150 + i * 22},${70 + ph * 400} l-6,26`} stroke="#9ab0e0" strokeWidth={4} opacity={1 - ph} />;
          })}
        </g>
      )}
      {/* stole */}
      {[300, 560].map((x, i) => (
        <g key={i} transform={`translate(${x},${ROOF})`}>
          <path d="M-60,0 L-40,-120 L60,-120 L70,0" stroke="#e8e0cc" strokeWidth={10} fill="none" />
          <rect x={-60} y={-140} width={130} height={22} rx={8} fill="#e86a3a" />
          <path d="M60,-120 L70,-260 L-30,-260" stroke="#e8e0cc" strokeWidth={10} fill="none" />
        </g>
      ))}
      {/* varmt morgenlys over terrassen */}
      <rect x={-1200} y={ROOF - 1400} width={XW + 2400} height={1500} fill="url(#gSunBeam)" opacity={sun * 0.5} style={{ mixBlendMode: "screen" }} />
      <rect x={-1200} y={ROOF - 40} width={XW + 2400} height={50} fill={mix("#000000", "#ffcf8a", sun)} opacity={0.4} />
    </g>
  );
};

export const sunAt = (t: number, a: number, b: number) => smooth((t - a) / (b - a));
