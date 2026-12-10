import React from "react";
import { at } from "../data/timing";
import { backOut, clamp, easeIn, easeOut, pulseAt, rng } from "../lib";
import { camKeys, CK, DustBurst, Par, Snow } from "../world/fx";

/** stor forfra-støvle (wheat) – origo = sålens bund-midte; ca. 200 × 270 */
const BigBoot: React.FC<{ x: number; y: number; s?: number; lift?: number; flip?: boolean; jeans?: string }> = ({ x, y, s = 1, lift = 0, flip, jeans = "#1a1d26" }) => (
  <g transform={`translate(${x},${y - lift}) scale(${flip ? -s : s},${s})`}>
    {/* bukseben med stak */}
    <g mask="url(#legFade)">
      <path d="M-74 -232 L-84 -760 L84 -760 L74 -232 Z" fill={jeans} />
      <path d="M-74 -232 L-84 -760 L-54 -760 L-46 -232 Z" fill="#9cb4ff" opacity={0.08} />
      <path d="M50 -232 L54 -760 L84 -760 L74 -232 Z" fill="#ffb85c" opacity={0.1} />
    </g>
    <path d="M-78 -300 C-40 -290 40 -310 78 -296 M-80 -360 C-30 -348 30 -372 80 -356 M-79 -250 C-30 -262 30 -242 78 -252" stroke="#0a0b10" strokeWidth={6} fill="none" opacity={0.7} />
    {/* skaft og forfod */}
    <path d="M-64 -248 L64 -248 L68 -118 C94 -98 104 -58 100 -22 L100 0 L-100 0 L-100 -22 C-104 -58 -94 -98 -68 -118 Z" fill="#c9852f" />
    <path d="M-64 -248 L-20 -248 L-30 -118 C-60 -98 -80 -58 -78 0 L-100 0 L-100 -22 C-104 -58 -94 -98 -68 -118 Z" fill="#f0b866" opacity={0.45} />
    <path d="M40 -248 L64 -248 L68 -118 C94 -98 104 -58 100 -22 L100 0 L70 0 C78 -50 66 -100 50 -118 Z" fill="#6e3c12" opacity={0.45} />
    {/* tåkappe-søm */}
    <path d="M-86 -60 C-60 -100 60 -100 86 -60" stroke="#f2c14e" strokeWidth={3} strokeDasharray="7 5" fill="none" />
    {/* krave */}
    <rect x={-70} y={-266} width={140} height={34} rx={14} fill="#4a2a12" />
    <rect x={-64} y={-262} width={128} height={8} rx={4} fill="#7a4a24" />
    {/* tunge + snørebånd */}
    <path d="M-26 -240 L26 -240 L30 -112 L-30 -112 Z" fill="#b8762a" />
    {Array.from({ length: 5 }).map((_, i) => {
      const yy = -226 + i * 24;
      return (
        <g key={i}>
          <circle cx={-34} cy={yy} r={5} fill="#d9a43a" />
          <circle cx={34} cy={yy} r={5} fill="#d9a43a" />
          <path d={`M-34 ${yy} L34 ${yy + 12} M34 ${yy} L-34 ${yy + 12}`} stroke="#e8c28a" strokeWidth={5} />
        </g>
      );
    })}
    <path d="M-10 -240 C-30 -270 -48 -262 -40 -246 M10 -240 C30 -272 50 -262 42 -246" stroke="#e8c28a" strokeWidth={5} fill="none" />
    {/* sål */}
    <rect x={-106} y={-6} width={212} height={30} rx={8} fill="#3a2410" />
    <rect x={-106} y={-6} width={212} height={7} rx={3} fill="#7a4a24" />
    {Array.from({ length: 7 }).map((_, i) => (
      <rect key={i} x={-98 + i * 29} y={16} width={18} height={10} fill="#1a0e06" />
    ))}
    {/* sne på tåen */}
    <path d="M-60 -80 C-30 -96 30 -96 60 -80 C40 -74 -40 -74 -60 -80 Z" fill="#eef2fa" opacity={0.75} />
  </g>
);

/** pengesæk med "KR" */
const Sack: React.FC<{ x: number; y: number; s?: number; k: number }> = ({ x, y, s = 1, k }) => {
  if (k <= 0) return null;
  const drop = (1 - easeIn(Math.min(1, k * 1.4))) * -900;
  const squash = k > 0.7 ? 1 + Math.sin((k - 0.7) * 20) * 0.12 * (1 - k) * 3 : 1;
  return (
    <g transform={`translate(${x},${y + drop}) scale(${s * (2 - squash)},${s * squash})`}>
      <ellipse cx={0} cy={4} rx={110} ry={16} fill="#000" opacity={0.5} filter="url(#b5)" />
      <path d="M-90 0 C-120 -60 -100 -150 -40 -170 L40 -170 C100 -150 120 -60 90 0 Z" fill="#9a7444" />
      <path d="M-90 0 C-120 -60 -100 -150 -40 -170 L-10 -170 C-60 -140 -80 -60 -60 0 Z" fill="#d8b47a" opacity={0.5} />
      <path d="M-40 -170 C-60 -200 -30 -230 0 -210 C30 -230 60 -200 40 -170 Z" fill="#a08254" />
      <rect x={-46} y={-182} width={92} height={16} rx={6} fill="#6a4a22" />
      <text x={0} y={-60} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#5a3a18">
        KR
      </text>
    </g>
  );
};

/** pæreskilt "100" */
const BulbSign: React.FC<{ t: number; on: number; t0: number }> = ({ t, on, t0 }) => {
  const bulbs: [number, number][] = [];
  // "1"
  for (let i = 0; i < 8; i++) bulbs.push([-230, -150 + i * 43]);
  bulbs.push([-262, -118], [-290, -90]);
  // to "0"
  for (const cx of [-30, 210]) for (let i = 0; i < 16; i++) {
    const a = (i / 16) * Math.PI * 2;
    bulbs.push([cx + Math.cos(a) * 82, Math.sin(a) * 150]);
  }
  return (
    <g>
      <rect x={-360} y={-220} width={720} height={440} rx={24} fill="#120a06" />
      <rect x={-360} y={-220} width={720} height={440} rx={24} fill="none" stroke="#5a3418" strokeWidth={10} />
      {on > 0 && <ellipse cx={0} cy={0} rx={520} ry={330} fill="url(#gGlow)" opacity={0.35 * on} />}
      {bulbs.map(([x, y], i) => {
        const lit = on > 0 && t - t0 > i * 0.008;
        const chase = 0.75 + 0.25 * Math.sin(t * 14 - i * 0.7);
        return (
          <g key={i}>
            <circle cx={x} cy={y} r={18} fill="#2a1a10" />
            {lit && <circle cx={x} cy={y} r={38} fill="#ffcf6a" opacity={0.55 * chase * on} filter="url(#b8)" />}
            <circle cx={x} cy={y} r={14} fill={lit ? "#fff6d8" : "#5a4630"} opacity={lit ? 0.7 + 0.3 * chase : 1} />
          </g>
        );
      })}
    </g>
  );
};

/** rullende tæller */
const Tally: React.FC<{ n: number; k: number }> = ({ n, k }) => (
  <g transform={`scale(${backOut(clamp(k), 2)})`}>
    <rect x={-150} y={-60} width={300} height={120} rx={14} fill="#1a1410" stroke="#c9a35a" strokeWidth={5} />
    <text x={-130} y={-70} fontFamily="SpaceMonoB" fontSize={22} fill="#f2c14e">
      SÆKKE
    </text>
    {[0, 1, 2].map((i) => (
      <g key={i}>
        <rect x={-126 + i * 86} y={-44} width={74} height={88} rx={6} fill="#f2ead8" />
        <text x={-89 + i * 86} y={26} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#1a1008">
          {String(n).padStart(3, "0")[i]}
        </text>
      </g>
    ))}
  </g>
);

/** S10: "Hold det 100, mig og gang sammen, ryg dank sammen, tæl bag sammen" */
export const S10Crew: React.FC<{ t: number }> = ({ t }) => {
  const t100 = at(11, "100");
  const tMig = at(11, "mig");
  const tGang = at(11, "gang");
  const tS1 = at(11, "sammen");
  const tRyg = at(11, "ryg");
  const tDank = at(11, "dank");
  const tS2 = at(11, "sammen", 1);
  const tTael = at(11, "tæl");
  const tBag = at(11, "bag");
  const tS3 = at(11, "sammen", 2);
  const keys: CK[] = [
    [42.4, 540, 1000, 1.0],
    [t100 + 0.1, 540, 960, 0.96],
    [tMig + 0.05, 540, 1180, 1.08],
    [tS1 + 0.1, 540, 1160, 1.0],
    [tDank, 540, 1150, 1.08],
    [tTael, 540, 1170, 1.0],
    [tBag + 0.1, 540, 1200, 1.04],
    [46.0, 540, 1190, 1.12],
  ];
  const c = camKeys(t, keys, 0.8);
  const stomps = [tS1, tS2, tS3];
  let shake = 0;
  for (const s of stomps) {
    const d = t - s;
    if (d > 0 && d < 0.4) shake += Math.exp(-d * 9) * 20;
  }
  const db = t - tBag;
  if (db > 0.1 && db < 0.5) shake += Math.exp(-(db - 0.1) * 9) * 14;
  c.sx = Math.sin(t * 87) * shake;
  c.sy = Math.cos(t * 69) * shake;
  const on = t >= t100 - 0.03 ? 1 : 0;
  // trin: løft og slå ned
  const stepK = (t0: number) => {
    const d = t - (t0 - 0.2);
    return d > 0 && d < 0.32 ? Math.sin((d / 0.32) * Math.PI) * 70 : 0;
  };
  // [x, y, skala, hvem] – bagerst først; 0 = "mig" i midten
  const pairs: [number, number, number, number][] = [
    [90, 1420, 0.72, 4],
    [990, 1420, 0.72, 3],
    [235, 1540, 0.98, 1],
    [845, 1540, 0.98, 2],
    [540, 1700, 1.3, 0],
  ];
  const fog = easeOut(clamp((t - tRyg + 0.1) / 0.5)) * (1 - easeIn(clamp((t - tTael) / 0.6)) * 0.7);
  const fogPulse = pulseAt(t, tDank, 3);
  const sackN = [0, 1, 2, 3, 4].filter((i) => t > tBag - 0.05 + i * 0.06 + 0.2).length;
  return (
    <g>
      <defs>
        <linearGradient id="legGrad" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#000" />
          <stop offset="0.55" stopColor="#fff" />
        </linearGradient>
        <mask id="legFade" maskContentUnits="objectBoundingBox">
          <rect width={1} height={1} fill="url(#legGrad)" />
        </mask>
      </defs>
      {/* mur + skilt */}
      <Par c={c} p={0.6}>
        <rect x={-800} y={-600} width={2700} height={2200} fill="url(#tBrick)" />
        <rect x={-800} y={-600} width={2700} height={2200} fill="#0e0907" opacity={0.7} />
        <ellipse cx={540} cy={760} rx={800} ry={520} fill="url(#gLampPool)" opacity={0.35 + on * 0.4} style={{ mixBlendMode: "screen" }} />
        {/* butiksvindue til venstre (varmt) */}
        <rect x={-560} y={620} width={420} height={640} fill="#3a2414" />
        <rect x={-540} y={640} width={380} height={600} fill="#ffb85c" opacity={0.55} />
        <rect x={-540} y={640} width={380} height={600} fill="url(#gGlow)" opacity={0.5} />
        {/* dør til højre */}
        <rect x={1240} y={560} width={360} height={760} fill="#2a1a10" />
        <rect x={1270} y={600} width={300} height={300} fill="#ffb85c" opacity={0.35} />
        <g transform="translate(540,800)">
          <BulbSign t={t} on={on} t0={t100 - 0.03} />
        </g>
        <rect x={-800} y={1300} width={2700} height={40} fill="#2a1a10" />
      </Par>
      {/* fortov i sne */}
      <Par c={c} p={0.85}>
        <path d="M-900 1320 L1980 1320 L2600 2400 L-1500 2400 Z" fill="#8a96b4" />
        <path d="M-900 1320 L1980 1320 L2600 2400 L-1500 2400 Z" fill="url(#tCobble)" opacity={0.08} />
        <ellipse cx={540} cy={1480} rx={900} ry={260} fill="#ffcf8a" opacity={0.18 + on * 0.12} filter="url(#b40)" />
        <ellipse cx={-200} cy={1420} rx={500} ry={160} fill="#ffb85c" opacity={0.25} filter="url(#b40)" />
      </Par>
      <Par c={c} p={1}>
        {pairs.map(([x, y, s, who]) => {
          const isMig = who === 0;
          const tStep = isMig ? tMig : tGang + (who - 1) * 0.04;
          const liftL = stepK(tStep) + stomps.reduce((a, st) => a + stepK(st), 0);
          const liftR = stepK(tStep + 0.12) * 0.6 + stomps.reduce((a, st) => a + stepK(st) * 0.4, 0);
          const sackK = clamp((t - tBag + 0.05 - who * 0.06) / 0.3);
          const jeans = ["#1a1d26", "#22252e", "#15171d", "#1e1a22", "#181c22"][who];
          return (
            <g key={who}>
              <ellipse cx={x} cy={y + 20} rx={260 * s} ry={34 * s} fill="#000" opacity={0.4} filter="url(#b12)" />
              <BigBoot x={x - 92 * s} y={y} s={s * 0.8} lift={liftL * s} jeans={jeans} />
              <BigBoot x={x + 92 * s} y={y + 8 * s} s={s * 0.8} lift={liftR * s} flip jeans={jeans} />
              <Sack x={x + (who === 0 ? 300 : who % 2 ? -1 : 1) * (who === 0 ? 1 : 220 * s)} y={y + 40 * s} s={s * 0.95} k={sackK} />
              {stomps.map((st, i) => (
                <DustBurst key={i} t={t} t0={st} x={x} y={y + 10} w={360 * s} seed={who * 3 + i} color="#eef2fa" />
              ))}
              {isMig && <DustBurst t={t} t0={tMig} x={x} y={y + 10} w={300} seed={40} color="#eef2fa" />}
            </g>
          );
        })}
      </Par>
      {/* tåge der ruller ind langs jorden */}
      {fog > 0 && (
        <Par c={c} p={1.05}>
          <g filter="url(#b40)" opacity={fog * (0.55 + fogPulse * 0.25)}>
            {Array.from({ length: 14 }).map((_, i) => {
              const r = rng(300 + i);
              const side = i % 2 ? 1 : -1;
              const k = easeOut(clamp((t - tRyg + 0.1 - r() * 0.3) / 0.9));
              const x = 540 + side * (1500 - k * (900 + r() * 700)) + Math.sin(t * 0.8 + i) * 60;
              const y = 1560 + r() * 300 - fogPulse * 40;
              return <ellipse key={i} cx={x} cy={y} rx={260 + r() * 200} ry={90 + r() * 60} fill="#c8d0dc" opacity={0.45} />;
            })}
          </g>
        </Par>
      )}
      <Par c={c} p={1.15}>
        <Snow t={t} x={-300} y={-200} w={1700} h={2400} n={50} seed={81} size={5} speed={160} blur={1} />
      </Par>
      {/* tæller */}
      {t > tTael - 0.05 && (
        <g transform="translate(820,720) rotate(-4)">
          <Tally n={sackN} k={(t - tTael + 0.05) / 0.25} />
        </g>
      )}
      {pulseAt(t, t100, 6) > 0.01 && <rect width={1080} height={1920} fill="#ffe2a8" opacity={pulseAt(t, t100, 6) * 0.3} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};
