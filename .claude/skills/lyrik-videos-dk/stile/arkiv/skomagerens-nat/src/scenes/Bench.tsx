import React from "react";
import { Boot, BootOpts } from "../world/Boot";
import { Cam, Dust, DustBurst, LightCone, Par, Snow, Sparks } from "../world/fx";
import { Hammer, Hide, Lamp, Last, Nails, Spool, WaxTin } from "../world/props";

/** Skomagerbænken: baggrundsvæg med vindue, hylde og huder; bænkplade; lampe; støvlen i midten. */
export type BenchState = {
  t: number;
  cam: Cam;
  boot: Omit<BootOpts, "id">;
  bootY?: number; // løft (negativ = op)
  bootR?: number; // rotation
  bootX?: number;
  stomp?: number; // tidspunkt for stomp (støv, søm hopper)
  lampOn?: number;
  swing?: number;
  hits?: number[]; // hammerslag (gnister ved tåen)
  hammerLift?: number; // 0..1 hånd med hammer i billedet
  showTin?: boolean;
  extra?: React.ReactNode; // ekstra ting i bænk-rum
  front?: React.ReactNode; // ekstra forgrund
  warm?: number; // ekstra varme i lyset 0..1
  noHammer?: boolean;
};

export const BOOT_X = 230;
export const BOOT_Y = 910; // sålens bund = BOOT_Y + 646

export const BenchSet: React.FC<BenchState> = (st) => {
  const { t, cam } = st;
  const sd = st.stomp !== undefined ? t - st.stomp : 99;
  const jump = sd >= 0 && sd < 0.6 ? Math.sin((sd / 0.6) * Math.PI) : 0;
  const lampOn = st.lampOn ?? 1;
  const warm = st.warm ?? 0;
  return (
    <g>
      {/* ---------- baggrundsvæg (fjern, sløret) ---------- */}
      <Par c={cam} p={0.45} filter="url(#b3)">
        <rect x={-700} y={-600} width={2480} height={2000} fill="url(#tPlaster)" />
        <rect x={-700} y={-600} width={2480} height={2000} fill="#1c1009" opacity={0.72} />
        {/* panel forneden */}
        <rect x={-700} y={1020} width={2480} height={420} fill="url(#tPanel)" />
        <rect x={-700} y={1020} width={2480} height={14} fill="#8a5a32" opacity={0.6} />
        <rect x={-700} y={1020} width={2480} height={420} fill="#000" opacity={0.35} />
        {/* varmt lys på væggen bag lampen */}
        <ellipse cx={560} cy={980} rx={620} ry={520} fill="url(#gLampPool)" opacity={0.9 * lampOn + warm * 0.4} style={{ mixBlendMode: "screen" }} />
        {/* vindue til venstre */}
        <g transform="translate(-260,260)">
          <rect x={0} y={0} width={420} height={640} fill="#3a2414" />
          <rect x={24} y={24} width={372} height={592} fill="#0f1a2e" />
          <rect x={24} y={24} width={372} height={592} fill="url(#gCool)" opacity={0.8} />
          <circle cx={300} cy={140} r={70} fill="url(#gGlow)" opacity={0.5} />
          <Snow t={t} x={24} y={24} w={372} h={592} n={26} seed={11} size={3} speed={70} />
          <rect x={200} y={24} width={18} height={592} fill="#3a2414" />
          <rect x={24} y={310} width={372} height={18} fill="#3a2414" />
          <path d="M24 616 C80 560 140 590 200 560 C260 600 330 560 396 600 L396 616 Z" fill="#e8eef8" opacity={0.55} />
        </g>
        {/* hylde til højre med læster og en gammel støvle */}
        <g transform="translate(820,560)">
          <rect x={0} y={0} width={520} height={20} fill="#6a4224" />
          <rect x={0} y={20} width={520} height={10} fill="#000" opacity={0.4} />
          <Last x={30} y={0} s={0.8} />
          <Last x={230} y={0} s={0.8} flip />
          <Spool x={420} y={-56} s={0.6} color="#c84a2a" />
          <rect x={0} y={300} width={520} height={20} fill="#6a4224" />
          <g transform="translate(30,40) scale(0.4)">
            <Boot id="shelfA" lod={1} dark={0.35} />
          </g>
          <g transform="translate(230,40) scale(0.4)">
            <Boot id="shelfB" lod={1} dark={0.45} tone={0.6} />
          </g>
        </g>
        <Hide x={1240} y={300} s={1.1} t={t} />
      </Par>

      {/* ---------- lyskegle + støv (mellem væg og bænk) ---------- */}
      <Par c={cam} p={0.8}>
        <LightCone x={560} y={760} w0={250} y1={1640} w1={1250} k={0.9 * lampOn + warm * 0.3} />
        <Dust t={t} x={260} y={760} w={620} h={760} n={46} seed={3} k={lampOn} />
      </Par>

      {/* ---------- lampe ---------- */}
      <Par c={cam} p={0.9}>
        <Lamp x={560} y={700} s={0.95} on={lampOn} swing={st.swing ?? 0} cord={1400} />
      </Par>
      {/* ---------- bænk ---------- */}
      <Par c={cam} p={1}>
        <defs>
          <radialGradient id="benchPool" cx="0.5" cy="0.4" r="0.6">
            <stop offset="0" stopColor="#ffcf8a" stopOpacity={0.55} />
            <stop offset="0.6" stopColor="#ff9a3c" stopOpacity={0.12} />
            <stop offset="1" stopColor="#000" stopOpacity={0} />
          </radialGradient>
          <linearGradient id="benchDepth" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#000" stopOpacity={0.65} />
            <stop offset="0.35" stopColor="#000" stopOpacity={0.15} />
            <stop offset="1" stopColor="#000" stopOpacity={0.45} />
          </linearGradient>
        </defs>
        <g transform={`translate(0,${jump * -6})`}>
          <path d="M-400 1330 L1480 1330 L1700 1820 L-620 1820 Z" fill="url(#tBench)" />
          <path d="M-400 1330 L1480 1330 L1700 1820 L-620 1820 Z" fill="url(#benchDepth)" />
          <ellipse cx={560} cy={1560} rx={760} ry={300} fill="url(#benchPool)" opacity={lampOn + warm * 0.5} style={{ mixBlendMode: "screen" }} />
          <path d="M-620 1820 L1700 1820 L1700 2300 L-620 2300 Z" fill="#2a170b" />
          <path d="M-620 1820 L1700 1820" stroke="#d9a466" strokeOpacity={0.55} strokeWidth={5} />
          <path d="M-620 1832 L1700 1832" stroke="#000" strokeOpacity={0.5} strokeWidth={10} />
          {/* ting på bænken */}
          <Last x={760} y={1420} s={0.75} />
          <Spool x={70} y={1440} s={0.85} />
          {st.showTin !== false && <WaxTin x={150} y={1650} s={1.05} />}
          <Nails x={380} y={1640} n={16} jump={jump} />
          <Nails x={820} y={1520} n={8} seed={5} w={160} jump={jump} />
          <path d="M620 1700 C700 1690 760 1720 800 1700 L820 1740 C760 1760 680 1740 610 1745 Z" fill="#b06a2a" opacity={0.9} />
          <path d="M300 1760 C360 1740 420 1770 470 1750 L480 1790 C420 1800 360 1790 300 1795 Z" fill="#d39a4c" opacity={0.85} />
          {!st.noHammer && <Hammer x={760} y={1660} r={-10 - jump * 25} s={1} />}
          {st.extra}
          {/* kontaktskygge under støvlen */}
          <ellipse cx={BOOT_X + 310 + (st.bootX ?? 0)} cy={BOOT_Y + 640} rx={340 - Math.min(0, st.bootY ?? 0) * -0.6} ry={34} fill="#000" opacity={0.7 - Math.min(0.5, Math.abs(Math.min(0, st.bootY ?? 0)) / 400)} filter="url(#b8)" />
        </g>
        {/* støvlen */}
        <g transform={`translate(${BOOT_X + (st.bootX ?? 0)},${BOOT_Y + (st.bootY ?? 0)}) rotate(${st.bootR ?? 0},310,646)`}>
          <Boot id="hero" {...st.boot} />
        </g>
        {st.stomp !== undefined && <DustBurst t={t} t0={st.stomp} x={BOOT_X + 310} y={BOOT_Y + 640} w={700} />}
        {(st.hits ?? []).map((h, i) => (
          <Sparks key={i} t={t} t0={h} x={BOOT_X + 560} y={BOOT_Y + 470} seed={i + 3} power={0.8} />
        ))}
      </Par>


      {/* ---------- forgrund (sløret) ---------- */}
      <Par c={cam} p={1.3} filter="url(#b8)">
        <Spool x={-40} y={1880} s={2.1} color="#b8442a" />
        <path d="M900 2000 C960 1860 1080 1840 1200 1880 L1200 2100 Z" fill="#1a0e06" />
        {st.front}
      </Par>
    </g>
  );
};
