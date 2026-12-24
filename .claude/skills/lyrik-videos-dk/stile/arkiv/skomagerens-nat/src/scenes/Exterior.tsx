import React from "react";
import { at, DROP } from "../data/timing";
import { clamp, easeOut, lin, pulseAt, rng } from "../lib";
import { Boot } from "../world/Boot";
import { camKeys, CK, Dust, LightCone, Par, Snow } from "../world/fx";
import { Lamp, Last } from "../world/props";

/** S0: butikken udefra en snevejrsnat. Lyset tænder på droppet, U·S·L lyser op bogstav for bogstav. */
export const Exterior: React.FC<{ t: number }> = ({ t }) => {
  const tU = at(0, "USL");
  const letters = [tU, tU + 0.24, tU + 0.52];
  const on = DROP - 0.04 < t ? 1 : 0.12 + 0.05 * Math.sin(t * 9) * (t > 1.6 ? 1 : 0);
  const flick = t > DROP - 0.04 && t < DROP + 0.35 ? (Math.sin((t - DROP) * 90) > 0 ? 1 : 0.5) : 1;
  const light = on * flick;
  const keys: CK[] = [
    [0, 540, 1060, 1.0],
    [DROP, 540, 1080, 1.06],
    [tU - 0.2, 540, 1120, 1.12],
    [tU + 0.9, 540, 1180, 1.22],
    [5.75, 560, 1330, 2.2],
    [6.3, 560, 1330, 3.4],
  ];
  const cam = camKeys(t, keys, 0.7);
  const wind = Math.sin(t * 1.1) * 6;
  return (
    <g>
      {/* himmel */}
      <defs>
        <linearGradient id="exSky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#060a16" />
          <stop offset="0.6" stopColor="#101c36" />
          <stop offset="1" stopColor="#24304e" />
        </linearGradient>
        <linearGradient id="exWin" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ffe6b0" />
          <stop offset="0.6" stopColor="#ffb85c" />
          <stop offset="1" stopColor="#b8642a" />
        </linearGradient>
        <linearGradient id="exGold" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#fff2b8" />
          <stop offset="0.45" stopColor="#e8b23a" />
          <stop offset="0.55" stopColor="#a8741a" />
          <stop offset="1" stopColor="#f2cf6a" />
        </linearGradient>
        <linearGradient id="exSnowGround" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#7c88a8" />
          <stop offset="1" stopColor="#2a3452" />
        </linearGradient>
        <clipPath id="exWinClip">
          <rect x={150} y={1040} width={780} height={520} />
        </clipPath>
      </defs>
      <rect x={-200} y={-200} width={1480} height={2400} fill="url(#exSky)" />
      <Par c={cam} p={0.3}>
        <Snow t={t} n={70} seed={21} size={2} speed={60} k={0.7} />
      </Par>

      {/* facade */}
      <Par c={cam} p={1}>
        <rect x={-300} y={-200} width={1680} height={1780} fill="url(#tBrick)" />
        <rect x={-300} y={-200} width={1680} height={1780} fill="#0a1020" opacity={0.62} />
        {/* varm spill på muren fra butikken */}
        <ellipse cx={540} cy={1200} rx={760} ry={520} fill="url(#gLampPool)" opacity={0.75 * light} style={{ mixBlendMode: "screen" }} />
        {/* øvre vinduer */}
        {[
          [80, 120, 0],
          [430, 120, 1],
          [780, 120, 0],
          [80, 520, 0],
          [430, 520, 0],
          [780, 520, 1],
        ].map(([x, y, lit], i) => (
          <g key={i} transform={`translate(${x},${y})`}>
            <rect x={-14} y={-14} width={248} height={318} fill="#2a2a30" />
            <rect x={0} y={0} width={220} height={290} fill={lit ? "url(#exWin)" : "#0c1426"} opacity={lit ? 0.85 : 1} />
            {!lit && <rect x={0} y={0} width={220} height={290} fill="url(#gCool)" opacity={0.35} />}
            <rect x={104} y={0} width={12} height={290} fill="#2a2a30" />
            <rect x={0} y={140} width={220} height={12} fill="#2a2a30" />
            <path d="M-20 290 L240 290 L232 316 L-12 316 Z" fill="#dfe6f4" />
            <path d="M-20 288 C40 276 120 282 240 288" stroke="#fff" strokeWidth={6} />
          </g>
        ))}
        {/* butiksfront */}
        <rect x={60} y={880} width={960} height={720} fill="#16301f" />
        <rect x={60} y={880} width={960} height={720} fill="url(#tPanel)" opacity={0.25} />
        {/* skiltebræt */}
        <rect x={90} y={900} width={900} height={120} fill="#0e2016" stroke="url(#exGold)" strokeWidth={6} />
        <text x={540} y={992} textAnchor="middle" fontFamily="Anton" fontSize={92} letterSpacing={22} fill="url(#exGold)" filter={light > 0.5 ? "url(#glow)" : undefined} opacity={0.55 + 0.45 * light}>
          SKOMAGER
        </text>
        {/* butiksvindue */}
        <rect x={130} y={1028} width={820} height={548} fill="#0e2016" />
        <g clipPath="url(#exWinClip)">
          <rect x={150} y={1040} width={780} height={520} fill="#2a160a" />
          <rect x={150} y={1040} width={780} height={520} fill="url(#exWin)" opacity={0.85 * light} />
          {/* indre: hylder, lampe, støvle på podie */}
          <g opacity={0.55 + 0.45 * light}>
            <rect x={150} y={1150} width={780} height={10} fill="#5a3418" />
            <Last x={190} y={1150} s={0.45} />
            <Last x={760} y={1150} s={0.45} flip />
            <rect x={150} y={1300} width={780} height={10} fill="#5a3418" opacity={0.6} />
            <Lamp x={540} y={1110} s={0.4} on={light} cord={300} />
            <LightCone x={540} y={1130} w0={110} y1={1500} w1={480} k={light} />
            <ellipse cx={540} cy={1505} rx={230} ry={36} fill="#3a2010" />
            <rect x={330} y={1490} width={420} height={70} fill="#4a2a14" />
            <g transform="translate(400,1308) scale(0.32)">
              <Boot id="exBoot" tone={1} />
            </g>
          </g>
          <Dust t={t} x={300} y={1140} w={480} h={380} n={18} seed={8} k={light} />
          {/* rudeglans og dug */}
          <path d="M150 1040 L420 1040 L250 1560 L150 1560 Z" fill="#fff" opacity={0.06} />
          <path d="M150 1560 C260 1500 380 1530 540 1500 C700 1530 820 1490 930 1530 L930 1560 Z" fill="#e6eef8" opacity={0.35} />
        </g>
        {/* U·S·L i bladguld på ruden */}
        {["U", "S", "L"].map((ch, i) => {
          const k = easeOut((t - letters[i]) / 0.18);
          const p = pulseAt(t, letters[i], 3);
          return (
            <g key={ch} transform={`translate(${330 + i * 210},1270)`}>
              <text x={0} y={0} textAnchor="middle" fontFamily="Anton" fontSize={150} fill="none" stroke="#3a2a10" strokeWidth={8} opacity={0.5} />
              <text x={0} y={0} textAnchor="middle" fontFamily="Anton" fontSize={150} fill="url(#exGold)" stroke="#2a1a06" strokeWidth={4} opacity={0.18 + 0.82 * k} transform={`scale(${1 + p * 0.12})`} filter={k > 0.5 ? "url(#glow)" : undefined}>
                {ch}
              </text>
              {i < 2 && (
                <circle cx={105} cy={-55} r={10} fill="url(#exGold)" opacity={0.3 + 0.7 * k} />
              )}
            </g>
          );
        })}
        <text x={540} y={1100} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={40} fill="#f2cf6a" opacity={0.5 + 0.4 * light}>
          håndsyede støvler · reparation
        </text>
        {/* gadedør til højre (delvist) */}
        <rect x={960} y={1060} width={200} height={540} fill="#0e2016" />
        <rect x={985} y={1090} width={150} height={240} fill="url(#exWin)" opacity={0.7 * light} />
        <circle cx={985} cy={1360} r={10} fill="url(#exGold)" />
        {/* fortov + sne */}
        <rect x={-300} y={1600} width={1680} height={700} fill="url(#tCobble)" />
        <rect x={-300} y={1600} width={1680} height={700} fill="url(#exSnowGround)" opacity={0.9} />
        <path d="M60 1600 L1020 1600 L1300 2000 L-220 2000 Z" fill="#ffc46b" opacity={0.55 * light} filter="url(#b12)" style={{ mixBlendMode: "screen" }} />
        {/* fodspor med knopsål mod døren */}
        {Array.from({ length: 6 }).map((_, i) => (
          <g key={i} transform={`translate(${200 + i * 140 + (i % 2) * 20},${1960 - i * 60}) rotate(-28) scale(${1 - i * 0.08},${0.42 - i * 0.03})`} opacity={0.6}>
            <rect x={-26} y={-70} width={52} height={140} rx={24} fill="#1e2640" opacity={0.7} />
            {Array.from({ length: 5 }).map((_, j) => (
              <rect key={j} x={-18} y={-58 + j * 26} width={36} height={12} rx={4} fill="#0e1428" opacity={0.8} />
            ))}
          </g>
        ))}
        <rect x={60} y={1580} width={960} height={26} fill="#e8eef8" />
        <path d="M60 1582 C200 1566 400 1576 540 1568 C700 1576 880 1562 1020 1582" stroke="#fff" strokeWidth={10} fill="none" />
        {/* sne på skiltet */}
        <path d="M86 902 C200 884 400 892 540 886 C700 892 860 882 994 902 L994 912 L86 912 Z" fill="#eef2fa" />
      </Par>

      {/* udhængsskilt (støvleform) og gadelygte i forgrunden */}
      <Par c={cam} p={1.12}>
        <g transform={`translate(20,820)`}>
          <path d="M0 0 L220 0" stroke="#111" strokeWidth={12} />
          <path d="M20 0 C60 -40 120 -40 160 0" stroke="#111" strokeWidth={6} fill="none" />
          <g transform={`translate(150,0) rotate(${wind})`}>
            <line x1={-40} y1={0} x2={-40} y2={40} stroke="#111" strokeWidth={4} />
            <line x1={40} y1={0} x2={40} y2={40} stroke="#111" strokeWidth={4} />
            <g transform="translate(-95,36) scale(0.3)">
              <Boot id="exSign" tone={1} />
            </g>
            <path d="M-95 34 L90 34" stroke="#eef2fa" strokeWidth={8} />
          </g>
        </g>
      </Par>
      <Par c={cam} p={1.35}>
        <g transform="translate(1010,640)">
          <rect x={-10} y={0} width={20} height={1600} fill="#0a0c12" />
          <path d="M-46 -10 L46 -10 L36 -120 L-36 -120 Z" fill="#0a0c12" />
          <path d="M-30 -20 L30 -20 L24 -110 L-24 -110 Z" fill="#ffe2a0" />
          <circle cx={0} cy={-64} r={220} fill="url(#gGlow)" opacity={0.6} style={{ mixBlendMode: "screen" }} />
          <path d="M-60 -122 L60 -122 L0 -170 Z" fill="#0a0c12" />
          <path d="M-60 -124 L60 -124 L44 -134 L-44 -134 Z" fill="#eef2fa" />
        </g>
      </Par>

      {/* nær sne (stor, sløret) */}
      <Par c={cam} p={0.9}>
        <Snow t={t} n={90} seed={23} size={4} speed={110} k={0.9} />
      </Par>
      <Snow t={t} n={22} seed={29} size={12} speed={260} blur={3} k={0.75} wind={80} />
      {/* når kameraet kører ind i ruden: varm hvid */}
      <rect x={0} y={0} width={1080} height={1920} fill="#fff2d6" opacity={lin(t, 5.95, 6.3) * 0.95} />
      <rect x={0} y={0} width={1080} height={1920} fill="#000" opacity={clamp(0.35 - (t > DROP ? 0.35 : 0))} />
      {rng(1) && null}
    </g>
  );
};
