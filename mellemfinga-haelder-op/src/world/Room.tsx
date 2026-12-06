import React from "react";
import { clamp, rnd, beatPulse } from "../lib";
import { ev, L, on, onE } from "./ev";

/** Kælderstudiet. Bagvæg y 0..BASE, gulv BASE..2900, loft -900..0. */
export const BASE = 1650;
export const RW = 3700;
export const WIN = { x: 1380, y: 110, w: 760, h: 360 }; // gadeplan-vinduet højt oppe
export const BOOTH_X = 1020; // glasvæg mellem bås og kontrolrum


/** Pyramide-skum i båsen */
const Foam: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => {
  const cells: React.ReactNode[] = [];
  const s = 90;
  for (let i = 0; i < w / s; i++)
    for (let j = 0; j < h / s; j++) {
      const cx = x + i * s, cy = y + j * s;
      const rot = (i + j) % 2 === 0;
      cells.push(
        <g key={`${i}-${j}`}>
          <rect x={cx} y={cy} width={s} height={s} fill="#14131a" />
          {rot ? (
            <>
              <path d={`M${cx},${cy} L${cx + s / 2},${cy + s / 2} L${cx + s},${cy}Z`} fill="#25232e" />
              <path d={`M${cx},${cy + s} L${cx + s / 2},${cy + s / 2} L${cx + s},${cy + s}Z`} fill="#0b0a10" />
              <path d={`M${cx},${cy} L${cx + s / 2},${cy + s / 2} L${cx},${cy + s}Z`} fill="#1c1a24" />
            </>
          ) : (
            <>
              <path d={`M${cx},${cy} L${cx + s / 2},${cy + s / 2} L${cx},${cy + s}Z`} fill="#25232e" />
              <path d={`M${cx + s},${cy} L${cx + s / 2},${cy + s / 2} L${cx + s},${cy + s}Z`} fill="#0b0a10" />
              <path d={`M${cx},${cy} L${cx + s / 2},${cy + s / 2} L${cx + s},${cy}Z`} fill="#1c1a24" />
            </>
          )}
        </g>,
      );
    }
  return <g>{cells}</g>;
};

export const Shell: React.FC<{ t: number; dark: number }> = ({ t, dark }) => {
  return (
    <g>
      {/* loft */}
      <rect x={-1200} y={-1400} width={RW + 2400} height={1400} fill="#0b0a0e" />
      <rect x={-1200} y={-60} width={RW + 2400} height={60} fill="#16141a" />
      {[-300, -180].map((y, i) => (
        <g key={i}>
          <rect x={-1200} y={y} width={RW + 2400} height={34} fill="#2a2a30" />
          <rect x={-1200} y={y} width={RW + 2400} height={8} fill="#55555e" opacity={0.6} />
          {[200, 1100, 2000, 2900].map((x) => (
            <rect key={x} x={x + i * 160} y={y - 10} width={22} height={54} fill="#1d1d22" />
          ))}
        </g>
      ))}
      {/* bagvæg: rå mursten, mørk */}
      <rect x={-1200} y={0} width={RW + 2400} height={BASE} fill="url(#pBrickDark)" />
      <rect x={-1200} y={0} width={RW + 2400} height={BASE} fill="#0a0810" opacity={0.55} />
      {/* bås */}
      <rect x={-1200} y={0} width={BOOTH_X + 1200} height={BASE} fill="#100f15" />
      <Foam x={60} y={180} w={900} h={1260} />
      {/* bås-lampe glød */}
      <ellipse cx={900} cy={420} rx={600} ry={700} fill="url(#rWarm)" opacity={0.35 * (1 - dark)} />
      {/* glasvæg */}
      <rect x={BOOTH_X - 26} y={0} width={52} height={BASE} fill="#1a1a20" />
      <rect x={BOOTH_X - 26} y={0} width={10} height={BASE} fill="#3a3a44" />
      <rect x={BOOTH_X + 26} y={60} width={46} height={BASE - 60} fill="#0e0e14" />
      {/* gulv */}
      <path d={`M-1200,${BASE} L${RW + 1200},${BASE} L${RW + 2400},2900 L-2400,2900Z`} fill="#1a1714" />
      <path d={`M-1200,${BASE} L${RW + 1200},${BASE} L${RW + 2400},2900 L-2400,2900Z`} fill="url(#pAsphalt)" opacity={0.25} />
      <rect x={-1200} y={BASE} width={RW + 2400} height={30} fill="#000" opacity={0.6} />
      {/* tæppe under sofaen */}
      <path d={`M2380,${BASE + 90} L3560,${BASE + 90} L3720,${BASE + 380} L2240,${BASE + 380}Z`} fill="#3a1418" />
      <path d={`M2410,${BASE + 110} L3530,${BASE + 110} L3680,${BASE + 360} L2280,${BASE + 360}Z`} fill="none" stroke="#a8823a" strokeWidth={6} opacity={0.5} />
      {/* kabler på gulvet */}
      <path d={`M700,${BASE + 60} C900,${BASE + 160} 1200,${BASE + 40} 1500,${BASE + 120}`} stroke="#050505" strokeWidth={10} fill="none" />
      <path d={`M640,${BASE + 40} C800,${BASE + 230} 1100,${BASE + 220} 1300,${BASE + 260}`} stroke="#0a0a0a" strokeWidth={8} fill="none" />
      {/* pulsering af lyset på beat */}
      <rect x={-1200} y={0} width={RW + 2400} height={BASE} fill="#ff7a2a" opacity={beatPulse(t) * 0.03} />
    </g>
  );
};

/** Sedler/ben/biler set gennem kældervinduet i gadeplan. rain = pengeregn 0..1, gold = guld-glimt */
export const StreetWindow: React.FC<{ t: number; rain: number; gold: number }> = ({ t, rain, gold }) => {
  const { x, y, w, h } = WIN;
  const ground = y + h * 0.62;
  const legs: React.ReactNode[] = [];
  for (let i = 0; i < 3; i++) {
    const per = 7 + i * 2.3;
    const ph = ((t + i * 3.1) % per) / per;
    const dir = i % 2 ? -1 : 1;
    const lx = dir > 0 ? x - 200 + ph * (w + 400) : x + w + 200 - ph * (w + 400);
    const sw = Math.sin(t * 7 + i);
    legs.push(
      <g key={i} transform={`translate(${lx},${ground})`}>
        <path d={`M-12,-160 L${-14 + sw * 26},-8`} stroke="#07070a" strokeWidth={30} strokeLinecap="round" />
        <path d={`M12,-160 L${14 - sw * 26},-8`} stroke="#0c0c12" strokeWidth={30} strokeLinecap="round" />
        <ellipse cx={-14 + sw * 26 + dir * 10} cy={-2} rx={26} ry={11} fill="#e8e4da" />
        <ellipse cx={14 - sw * 26 + dir * 10} cy={-2} rx={26} ry={11} fill="#cfcac0" />
      </g>,
    );
  }
  // bil der kører forbi (kun hjul + bund)
  const cp = ((t + 2) % 9) / 9;
  const carX = x + w + 700 - cp * (w + 1600);
  const notes: React.ReactNode[] = [];
  const N = Math.round(40 * rain);
  for (let i = 0; i < N; i++) {
    const sp = 0.6 + rnd(`wn${i}`) * 0.7;
    const yy = ((t * 220 * sp + rnd(`wy${i}`) * 900) % 700) - 200;
    const xx = x + rnd(`wx${i}`) * w + Math.sin(t * 2 + i) * 30;
    const rot = Math.sin(t * 3 + i) * 50 + i * 37;
    const g = gold > 0 && i % 2 === 0;
    notes.push(
      <g key={i} transform={`translate(${xx},${y + yy}) rotate(${rot}) scale(1,${0.4 + 0.6 * Math.abs(Math.sin(t * 4 + i))})`}>
        <rect x={-34} y={-15} width={68} height={30} rx={3} fill={g ? "#ffd56a" : i % 3 ? "#c9843a" : "#6f9a5c"} />
        <rect x={-28} y={-10} width={56} height={20} rx={2} fill="none" stroke="#3a2410" strokeWidth={2} opacity={0.5} />
      </g>,
    );
  }
  return (
    <g>
      <defs>
        <clipPath id="winClip">
          <rect x={x} y={y} width={w} height={h} />
        </clipPath>
        <linearGradient id="gStreetSky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#1b2448" />
          <stop offset="1" stopColor="#4a3a5a" />
        </linearGradient>
      </defs>
      {/* lysniche */}
      <rect x={x - 40} y={y - 30} width={w + 80} height={h + 70} fill="#0c0a0e" />
      <g clipPath="url(#winClip)">
        <rect x={x} y={y} width={w} height={h} fill="url(#gStreetSky)" />
        {/* gadelygte-glød */}
        <ellipse cx={x + w * 0.7} cy={y - 40} rx={420} ry={300} fill="url(#rWarm)" />
        {/* fortov + kantsten */}
        <rect x={x} y={ground} width={w} height={h} fill="#2c2632" />
        <rect x={x} y={ground} width={w} height={8} fill="#8a7a6a" opacity={0.6} />
        <rect x={x} y={ground + 10} width={w} height={h} fill="url(#pAsphalt)" opacity={0.3} />
        {/* våd spejling */}
        <rect x={x + w * 0.55} y={ground + 12} width={180} height={h} fill="#ffcf8a" opacity={0.12} />
        {/* bil */}
        <g transform={`translate(${carX},${ground - 30})`}>
          <rect x={-300} y={-120} width={600} height={100} rx={30} fill="#0a0c14" />
          <rect x={-300} y={-120} width={600} height={14} rx={7} fill="#3a4466" opacity={0.6} />
          <circle cx={-190} cy={-20} r={52} fill="#050507" />
          <circle cx={190} cy={-20} r={52} fill="#050507" />
          <circle cx={-190} cy={-20} r={26} fill="#5a5f6e" />
          <circle cx={190} cy={-20} r={26} fill="#5a5f6e" />
          <ellipse cx={-300} cy={-80} rx={30} ry={14} fill="#ff2a3c" />
          <ellipse cx={-320} cy={-80} rx={120} ry={40} fill="url(#rRed)" opacity={0.6} />
        </g>
        {legs}
        {notes}
        {/* regn */}
        {Array.from({ length: 26 }).map((_, i) => {
          const xx = x + rnd(`rx${i}`) * w;
          const yy = y + ((t * 900 + rnd(`ry${i}`) * 600) % (h + 100)) - 50;
          return <path key={i} d={`M${xx},${yy} l-8,40`} stroke="#b9c6ff" strokeWidth={2} opacity={0.35} />;
        })}
        {gold > 0 && <rect x={x} y={y} width={w} height={h} fill="#ffd56a" opacity={gold * 0.35} style={{ mixBlendMode: "screen" }} />}
        {/* dug på ruden */}
        <rect x={x} y={y} width={w} height={h} fill="#9aa4c8" opacity={0.07} />
      </g>
      {/* sprosser + tremmer */}
      <rect x={x - 14} y={y - 14} width={w + 28} height={h + 28} fill="none" stroke="#2a2a30" strokeWidth={22} />
      <rect x={x + w / 2 - 8} y={y} width={16} height={h} fill="#2a2a30" />
      {Array.from({ length: 9 }).map((_, i) => (
        <g key={i}>
          <rect x={x + 30 + i * ((w - 60) / 8) - 5} y={y - 10} width={10} height={h + 20} fill="#0e0e12" />
          <rect x={x + 30 + i * ((w - 60) / 8) - 5} y={y - 10} width={3} height={h + 20} fill="#5a5a66" opacity={0.6} />
        </g>
      ))}
      {/* lyskegle ind i rummet */}
      <path d={`M${x},${y + h} L${x + w},${y + h} L${x + w + 300},${BASE} L${x - 500},${BASE}Z`} fill="url(#gWinCone)" opacity={0.5 + gold * 0.5} style={{ mixBlendMode: "screen" }} />
    </g>
  );
};

/** REC-skilt, ur, guldplader, polaroid, dartskive, neon */
export const WallStuff: React.FC<{ t: number }> = ({ t }) => {
  const rec = on(t, ev(L.studie1, "studie"), 0.08) * (t > ev(L.drabt, "drabt") && t < ev(L.drabt, "drabt") + 0.6 ? 0.2 : 1);
  const recFl = rec * (0.85 + 0.15 * Math.sin(t * 30));
  // ur: race på TID, stopper på ALIBI
  const tTid = ev(L.studie1, "tid");
  const tAl = ev(L.studie1, "alibi");
  const spin = clamp((t - tTid) / Math.max(0.3, tAl - tTid));
  const minA = 3 * 6 * 5 + spin * 360 * 4 + (t > tAl ? 0 : 0);
  const hrA = 90 + spin * 30;
  // guldplader
  const sej = [ev(L.sej2, "sej", 0), ev(L.sej2, "sej", 1), ev(L.sej2, "sej", 2)];
  const neon = on(t, ev(L.sej2, "dum"), 0.05);
  const neonFl = neon * (t - ev(L.sej2, "dum") < 0.4 ? (Math.sin(t * 80) > 0 ? 1 : 0.2) : 1);
  const pola = onE(t, ev(L.sej1, "sej"), 0.5);
  const dart = ev(L.bums, "ramt");
  const dIn = clamp((t - dart + 0.12) / 0.12);
  const wob = t > dart ? Math.sin((t - dart) * 60) * Math.exp(-(t - dart) * 6) * 8 : 0;
  return (
    <g>
      {/* REC / ON AIR */}
      <g transform="translate(1180,640)">
        <rect x={-120} y={-46} width={240} height={92} rx={10} fill="#1a0a0c" stroke="#3a3a40" strokeWidth={6} />
        <text x={0} y={22} textAnchor="middle" fontFamily="Anton" fontSize={64} fill={rec > 0.5 ? "#ff3044" : "#3a1a1e"} style={{ letterSpacing: 8 }}>
          ● REC
        </text>
        {rec > 0 && <ellipse cx={0} cy={0} rx={300} ry={190} fill="url(#rRed)" opacity={0.55 * recFl} />}
      </g>
      {/* ur */}
      <g transform="translate(1180,330)">
        <circle r={96} fill="#e9e2d2" stroke="#1a1a1e" strokeWidth={14} />
        <circle r={96} fill="url(#gShadowDown)" opacity={0.5} />
        {Array.from({ length: 12 }).map((_, i) => (
          <rect key={i} x={-3} y={-84} width={6} height={i % 3 ? 12 : 22} fill="#1a1a1e" transform={`rotate(${i * 30})`} />
        ))}
        <rect x={-5} y={-50} width={10} height={56} fill="#111" transform={`rotate(${hrA})`} rx={4} />
        <rect x={-3.5} y={-78} width={7} height={84} fill="#111" transform={`rotate(${minA})`} rx={3} />
        <rect x={-1.5} y={-82} width={3} height={92} fill="#d22" transform={`rotate(${t * 360})`} />
        <circle r={8} fill="#111" />
        {spin > 0 && spin < 1 && <circle r={110} fill="none" stroke="#ffd28a" strokeWidth={4} opacity={0.5} />}
      </g>
      {/* polaroid: drengene før */}
      <g transform={`translate(2560,420) rotate(${-6 + pola * 4}) scale(${0.85 + pola * 0.15})`}>
        <rect x={-130} y={-150} width={260} height={300} fill="#efeadf" />
        <rect x={-112} y={-132} width={224} height={210} fill="#5a6a7a" />
        <rect x={-112} y={-20} width={224} height={98} fill="#6a6058" />
        {/* blok i baggrunden */}
        <rect x={-100} y={-120} width={90} height={100} fill="#8a7a6a" />
        {Array.from({ length: 6 }).map((_, i) => (
          <rect key={i} x={-92 + (i % 3) * 28} y={-110 + Math.floor(i / 3) * 40} width={16} height={22} fill="#e8d09a" opacity={0.8} />
        ))}
        {[-70, -25, 20, 65].map((px, i) => (
          <g key={i} transform={`translate(${px},70)`}>
            <rect x={-14} y={-56} width={28} height={50} rx={10} fill={["#2a3a5a", "#7a2a2a", "#222", "#3a4a3a"][i]} />
            <circle cx={0} cy={-68} r={12} fill={["#7a4e34", "#c48c66", "#5a3a28", "#9a6a4a"][i]} />
            <rect x={-12} y={-8} width={9} height={18} fill="#1a1a22" />
            <rect x={3} y={-8} width={9} height={18} fill="#1a1a22" />
          </g>
        ))}
        <text x={0} y={122} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={30} fill="#2a2a30">
          blokken '09
        </text>
        <rect x={-130} y={-150} width={260} height={300} fill="#ffd28a" opacity={pola * 0.15} />
      </g>
      {pola > 0 && <ellipse cx={2560} cy={420} rx={380} ry={380} fill="url(#rWarm)" opacity={pola * 0.5} />}
      {/* guldplader */}
      {[2760, 3030, 3300].map((x, i) => {
        const k = on(t, sej[i], 0.08);
        return (
          <g key={i} transform={`translate(${x},640)`}>
            <rect x={-118} y={-150} width={236} height={300} fill="#0d0c10" stroke="#3a3328" strokeWidth={10} />
            <circle cx={0} cy={-20} r={88} fill={k > 0.5 ? "url(#gGold)" : "#4a4030"} />
            {[70, 56, 42].map((r) => (
              <circle key={r} cx={0} cy={-20} r={r} fill="none" stroke="#000" strokeWidth={1.5} opacity={0.3} />
            ))}
            <circle cx={0} cy={-20} r={22} fill="#1a1612" />
            <rect x={-80} y={94} width={160} height={30} fill="#d8cfbd" opacity={0.8} />
            <text x={0} y={116} textAnchor="middle" fontFamily="Anton" fontSize={20} fill="#2a241c">
              {["GULD", "PLATIN", "2× PLATIN"][i]}
            </text>
            {k > 0 && (
              <>
                <ellipse cx={0} cy={-20} rx={260} ry={260} fill="url(#rWarm)" opacity={k * 0.8} />
                <path d={`M-70,-80 L70,40`} stroke="#fff" strokeWidth={10} opacity={0.5 * (1 - clamp((t - sej[i]) / 0.5))} transform={`translate(${(t - sej[i]) * 200},0)`} />
              </>
            )}
          </g>
        );
      })}
      {/* neon HÆLDER OP */}
      <g transform="translate(3030,300)">
        <rect x={-430} y={-110} width={860} height={220} rx={20} fill="#0a080c" opacity={0.6} />
        <text x={0} y={46} textAnchor="middle" fontFamily="Anton" fontSize={140} fill="none" stroke={neonFl > 0.5 ? "#ffe6c0" : "#3a2a2a"} strokeWidth={8} filter={neonFl > 0.5 ? "url(#fNeon)" : undefined} style={{ letterSpacing: 10 }}>
          HÆLDER OP
        </text>
        {neonFl > 0.5 && <ellipse cx={0} cy={0} rx={700} ry={360} fill="url(#rWarm)" opacity={0.6} />}
      </g>
      {/* dartskive */}
      <g transform={`translate(3500,980) rotate(${wob})`}>
        <circle r={120} fill="#111" />
        {Array.from({ length: 20 }).map((_, i) => (
          <path key={i} d={`M0,0 L${Math.cos((i * 18 - 9) * (Math.PI / 180)) * 104},${Math.sin((i * 18 - 9) * (Math.PI / 180)) * 104} A104,104 0 0 1 ${Math.cos((i * 18 + 9) * (Math.PI / 180)) * 104},${Math.sin((i * 18 + 9) * (Math.PI / 180)) * 104}Z`} fill={i % 2 ? "#e8dcc0" : "#1a1a1a"} />
        ))}
        <circle r={104} fill="none" stroke="#b82a2a" strokeWidth={12} />
        <circle r={64} fill="none" stroke="#2a7a3a" strokeWidth={9} />
        <circle r={14} fill="#2a7a3a" />
        <circle r={6} fill="#b82a2a" />
        {t > dart && <circle r={60} fill="#fff" opacity={Math.max(0, 1 - (t - dart) / 0.25) * 0.6} />}
      </g>
      {/* dart flyver ind */}
      {t > dart - 0.12 && (
        <g transform={`translate(${3500 + (1 - dIn) * -700},${980 + (1 - dIn) * 80}) rotate(${-8 + (1 - dIn) * 10})`}>
          <rect x={-130} y={-5} width={120} height={10} fill="#c9c9d2" />
          <path d="M-130,0 L-175,-26 L-160,0 L-175,26Z" fill="#d23a2a" />
          <rect x={-12} y={-3} width={14} height={6} fill="#888" />
        </g>
      )}
    </g>
  );
};
