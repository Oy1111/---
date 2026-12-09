// Én vignette pr. linje. eng = gråtoner (graveres), over = farve/guld (ovenpå, uden filter).
import React from "react";
import { clamp, ease, easeOut, back, env, lerp, rnd } from "../lib";
import { LarryPhoto } from "./Larry";
import { MiniNote, Coin, Phone, Hand, Shadow } from "./Props";

export type Ctx = { t: number; lt: number; dur: number; W: (w: string, k?: number) => number; on: (w: string, d?: number, k?: number) => number; talk: number };
export type SceneOut = { bg?: React.ReactNode; eng: React.ReactNode; over?: React.ReactNode };

const gold = "url(#goldFoil)";

// ---------- VERS ----------
const s16: (c: Ctx) => SceneOut = ({ t, lt, on, talk }) => {
  const lay = on("læg'", 0.6);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e9e9e9" />,
    eng: (
      <g>
        {/* stråleglorie bag portrættet */}
        {Array.from({ length: 36 }, (_, i) => (
          <path key={i} d={`M540 1180 L${540 + Math.cos((i / 36) * 6.283 + lt * 0.1) * 1400} ${1180 + Math.sin((i / 36) * 6.283 + lt * 0.1) * 1400} L${540 + Math.cos(((i + 0.5) / 36) * 6.283 + lt * 0.1) * 1400} ${1180 + Math.sin(((i + 0.5) / 36) * 6.283 + lt * 0.1) * 1400} Z`} fill="#cfcfcf" />
        ))}
        
        <clipPath id="oval16x"><ellipse cx={540} cy={1180} rx={322} ry={392} /></clipPath>
        <g>
          <LarryPhoto x={600} y={1120} s={1.0} t={t} />
        </g>
        {/* 16 sedler lægges ud i en vifte */}
        {Array.from({ length: 16 }, (_, i) => {
          const a = ease(clamp(lay * 1.4 - i * 0.03));
          const ang = lerp(0, -80 + i * (160 / 15), a);
          return a > 0 ? (
            <g key={i} transform={`translate(540 1760) rotate(${ang})`}>
              <MiniNote x={0} y={-260} s={0.85} tone={0.55 + (i % 4) * 0.1} r={0} />
            </g>
          ) : null;
        })}
      </g>
    ),
  };
};

const sLean: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const lean = ease(on("tilbage", 0.6));
  const cnt = on("tæller", 0.1);
  const n = Math.floor(clamp((t - W("tæller")) / 1.2) * 16000);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e4e4e4" />,
    eng: (
      <g>
        {/* vindue med persienner */}
        <rect x={620} y={780} width={330} height={420} fill="#fff" stroke="#111" strokeWidth={6} />
        {Array.from({ length: 12 }, (_, i) => <rect key={i} x={620} y={790 + i * 34} width={330} height={14} fill="#9a9a9a" />)}
        <rect x={0} y={1500} width={1080} height={300} fill="url(#floor)" />
        {/* lænestol */}
        <g transform={`translate(380 1420) rotate(${-lean * 12})`}>
          <path d="M-200 -380 Q-210 -420 -150 -430 L140 -430 Q200 -420 190 -380 L190 60 L-200 60 Z" fill="#3a3a3a" stroke="#111" strokeWidth={5} />
          {Array.from({ length: 4 }, (_, i) => Array.from({ length: 3 }, (_, j) => <circle key={i + "-" + j} cx={-120 + j * 120} cy={-340 + i * 90} r={8} fill="#111" />))}
          <path d="M-240 20 L230 20 L240 140 L-250 140 Z" fill="#2a2a2a" />
          <LarryPhoto x={10} y={-270} s={0.6} t={t} tilt={lean * 4} />
        </g>
        {/* tællemaskine */}
        <g transform="translate(760 1460)">
          <path d="M-150 0 L150 0 L130 -170 L-130 -170 Z" fill="url(#metalH)" stroke="#111" strokeWidth={5} />
          <rect x={-110} y={-150} width={220} height={60} fill="#111" />
          <text x={0} y={-105} textAnchor="middle" fontFamily="Mono" fontSize={44} fill="#fff">{String(n).padStart(5, "0")}</text>
          {cnt > 0 && Array.from({ length: 5 }, (_, i) => {
            const p = ((lt * 3 + i / 5) % 1);
            return <MiniNote key={i} x={-20 + p * 40} y={-200 - p * 80} s={0.5} r={-10 + p * 20} tone={0.7} />;
          })}
        </g>
      </g>
    ),
  };
};

const sStudio: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const lamp = on("studiet", 0.15);
  const spark = t - W("gejsten");
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#5a5a5a" />,
    eng: (
      <g>
        {/* akustikpaneler */}
        {Array.from({ length: 6 }, (_, i) => Array.from({ length: 4 }, (_, j) => (
          <path key={i + "_" + j} d={`M${80 + j * 240} ${760 + i * 170} l220 0 l0 150 l-220 0 Z`} fill={(i + j) % 2 ? "#4a4a4a" : "#6a6a6a"} />
        )))}
        <ellipse cx={540} cy={1250} rx={420} ry={420} fill="url(#glow)" opacity={0.25 + lamp * 0.4} />
        {/* mikrofon på stativ */}
        <path d="M540 1300 L540 1800" stroke="url(#metalV)" strokeWidth={22} />
        <rect x={470} y={1000} width={140} height={300} rx={70} fill="url(#metalV)" stroke="#111" strokeWidth={5} />
        {Array.from({ length: 9 }, (_, i) => <path key={i} d={`M476 ${1040 + i * 26} L604 ${1040 + i * 26}`} stroke="#222" strokeWidth={3} />)}
        <path d="M455 1180 Q455 1330 540 1340 Q625 1330 625 1180" fill="none" stroke="#111" strokeWidth={10} />
        {/* popfilter */}
        <circle cx={380} cy={1120} r={120} fill="#bbb" opacity={0.35} stroke="#111" strokeWidth={6} />
        <path d="M470 1170 Q420 1260 380 1240" stroke="#111" strokeWidth={6} fill="none" />
        {/* ON AIR-lampe */}
        <rect x={360} y={760} width={360} height={110} rx={14} fill={lamp > 0.5 ? "#fff" : "#2a2a2a"} stroke="#111" strokeWidth={6} />
        <text x={540} y={838} textAnchor="middle" fontFamily="CinzelDeco" fontSize={60} fill={lamp > 0.5 ? "#222" : "#777"}>ON AIR</text>
      </g>
    ),
    over: spark > 0 ? (
      <g>
        {Array.from({ length: 28 }, (_, i) => {
          const a = rnd(i) * 6.283, v = 300 + rnd(i + 9) * 500, p = spark;
          const x = 540 + Math.cos(a) * v * p, y = 1100 + Math.sin(a) * v * p + 400 * p * p;
          return <circle key={i} cx={x} cy={y} r={7 * Math.max(0, 1 - p)} fill={gold} />;
        })}
      </g>
    ) : null,
  };
};

const sBag: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const zip = ease(on("pakket", 0.5));
  const snake = clamp((t - W("slanger") + 0.8) / 0.8);
  const stamp = on("ingen", 0.12);
  const fly = ease(on("rejsen", 0.8));
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e9e9e9" />,
    eng: (
      <g>
        <rect x={0} y={1520} width={1080} height={300} fill="url(#floor)" />
        {/* fly */}
        <g transform={`translate(${lerp(-200, 1300, clamp((lt) / 2.4))} ${860 - lt * 30}) rotate(-8)`}>
          <path d="M-120 0 L120 -10 Q150 0 120 10 L-120 14 Z" fill="#555" />
          <path d="M-10 0 L-60 -70 L-30 -70 L40 0 Z M-10 6 L-60 70 L-30 70 L40 6 Z M-110 0 L-140 -40 L-120 -40 L-90 2 Z" fill="#333" />
        </g>
        <Shadow x={540 + fly * 600} y={1580} rx={300} ry={40} />
        <g transform={`translate(${540 + fly * 600} 1400)`}>
          {/* duffeltaske */}
          <path d="M-300 -150 Q-320 150 -250 170 L250 170 Q320 150 300 -150 Q0 -200 -300 -150 Z" fill="#3a3a3a" stroke="#111" strokeWidth={6} />
          <path d="M-300 -150 Q0 -120 300 -150" stroke="#888" strokeWidth={10} fill="none" />
          <path d="M-280 -40 Q0 -10 280 -40" stroke="#1a1a1a" strokeWidth={3} fill="none" />
          <path d={`M-280 -140 L${-280 + zip * 560} -140`} stroke="#ddd" strokeWidth={8} strokeDasharray="6 4" />
          <rect x={-290 + zip * 560} y={-160} width={22} height={40} rx={4} fill="url(#metalV)" />
          <path d="M-150 -160 Q-140 -300 0 -300 Q140 -300 150 -160" stroke="#222" strokeWidth={28} fill="none" />
          <rect x={-90} y={20} width={180} height={90} rx={10} fill="#bbb" stroke="#111" strokeWidth={4} />
        </g>
        {/* slangen der bliver afvist */}
        {snake > 0 && (
          <g transform={`translate(${lerp(1100, 760, snake) + stamp * 400} 1560)`} opacity={1 - stamp * 0.6}>
            <path d={`M0 0 ${Array.from({ length: 10 }, (_, i) => `Q${i * 40 + 20} ${Math.sin(i + lt * 8) * 30} ${i * 40 + 40} 0`).join(" ")}`} stroke="#2a2a2a" strokeWidth={30} fill="none" strokeLinecap="round" />
            <ellipse cx={-10} cy={0} rx={36} ry={24} fill="#2a2a2a" />
            <circle cx={-22} cy={-8} r={5} fill="#fff" />
          </g>
        )}
      </g>
    ),
    over: stamp > 0 ? (
      <g transform={`translate(760 1440) rotate(-14) scale(${lerp(1.6, 1, easeOut(stamp))})`} opacity={stamp * (1 - clamp((t - W("rejsen")) / 0.3))}>
        <rect x={-220} y={-70} width={440} height={140} rx={12} fill="none" stroke="#c4202c" strokeWidth={12} />
        <text x={0} y={30} textAnchor="middle" fontFamily="CinzelDeco" fontSize={84} fill="#c4202c">AFVIST</text>
      </g>
    ) : null,
  };
};

// ---------- HOOK ----------
const EUROC = ["#9a9a9a", "#c84040", "#3a6ad0", "#e08a30", "#3a9a5a", "#d8b040", "#8a4ab0"];
const sEuros: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const sm = on("smarties", 0.3);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e9e9e9" />,
    eng: (
      <g>
        {Array.from({ length: 7 }, (_, i) => {
          const a = ease(clamp((lt - i * 0.08) / 0.5));
          return <MiniNote key={i} x={540 + (i - 3) * 60} y={1250 - a * (i - 3) * 0} r={lerp(0, (i - 3) * 14, a)} s={1.25 * (1 - sm * 0.85)} tone={0.35 + i * 0.09} label={["5", "10", "20", "50", "100", "200", "500"][i]} />;
        })}
        <Shadow x={540} y={1620} rx={380} ry={50} />
      </g>
    ),
    over: sm > 0 ? (
      <g>
        {Array.from({ length: 40 }, (_, i) => {
          const tt = t - W("smarties") - rnd(i) * 0.4;
          if (tt < 0) return null;
          const x = 120 + rnd(i + 3) * 840;
          const y = Math.min(1700, 800 + tt * tt * 1600) - (tt > 0.8 ? Math.abs(Math.sin(tt * 9)) * 80 * Math.exp(-(tt - 0.8) * 3) : 0);
          return (
            <g key={i}>
              <ellipse cx={x} cy={y} rx={34} ry={24} fill={EUROC[i % 7]} stroke="#222" strokeWidth={2} />
              <ellipse cx={x - 8} cy={y - 8} rx={12} ry={6} fill="#fff" opacity={0.6} />
            </g>
          );
        })}
      </g>
    ) : null,
  };
};

const sCarties: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const g = ease(on("hvid", 0.4));
  const glint = env(t, W("carties"), 0.05, 0.35) + env(t, W("carties", 1), 0.05, 0.35);
  const rise = easeOut(clamp(lt / 0.8));
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#cfcfcf" />,
    eng: (
      <g>
        {Array.from({ length: 20 }, (_, i) => <circle key={i} cx={540} cy={1200} r={80 + i * 40} fill="none" stroke="#aaa" strokeWidth={8} />)}
        {/* smykkeskrin i fløjl */}
        <path d="M120 1500 L960 1500 L1000 1820 L80 1820 Z" fill="#2a2a2a" stroke="#111" strokeWidth={6} />
        <path d="M120 1500 L960 1500 L900 1080 L180 1080 Z" fill="#3c3c3c" stroke="#111" strokeWidth={6} />
        <ellipse cx={540} cy={1530} rx={340} ry={40} fill="#111" />
        <g transform={`translate(540 ${1380 - rise * 80}) rotate(${Math.sin(lt * 1.5) * 4}) scale(1.9)`}>
          {[-1, 1].map((sd) => (
            <g key={sd} transform={`translate(${sd * 92} 0)`}>
              <rect x={-80} y={-52} width={160} height={104} rx={20} fill={g > 0.5 ? "#fbfbfb" : "#555"} stroke="#111" strokeWidth={9} />
              <rect x={-74} y={-46} width={148} height={92} rx={16} fill="none" stroke="#d0d0d0" strokeWidth={3} />
              <path d="M-60 -30 L-20 -38" stroke="#fff" strokeWidth={8} opacity={0.8} />
            </g>
          ))}
          <path d="M-14 -10 Q0 -24 14 -10" stroke="#111" strokeWidth={9} fill="none" />
          {[-1, 1].map((sd) => <path key={"a" + sd} d={`M${sd * 172} -30 L${sd * 230} -20 L${sd * 236} 40`} stroke="#111" strokeWidth={9} fill="none" />)}
          {[-1, 1].map((sd) => <circle key={"c" + sd} cx={sd * 176} cy={-30} r={9} fill="url(#metalV)" />)}
        </g>
      </g>
    ),
    over: (
      <g>
        <text x={540} y={1480} textAnchor="middle" fontFamily="Cinzel" fontSize={30} fill="#d8b46a" letterSpacing={8}>CARTIES · PARIS</text>
        {glint > 0.02 && [[-170, -40], [175, -40]].map(([dx, dy], i) => (
          <g key={i} transform={`translate(${540 + dx * 1.9 * 0.6} ${1300 + dy}) scale(${glint})`}>
            <path d="M0 -90 L12 -12 L90 0 L12 12 L0 90 L-12 12 L-90 0 L-12 -12 Z" fill="#fff" />
            <circle r={20} fill="#fff" />
          </g>
        ))}
      </g>
    ),
  };
};

const sYaris: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const tre = W("tre");
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e9e9e9" />,
    eng: (
      <g>
        {/* gade */}
        <rect x={0} y={1500} width={1080} height={340} fill="url(#floor)" />
        {Array.from({ length: 8 }, (_, i) => <rect key={i} x={((i * 200 - lt * 300) % 1600) - 200} y={1640} width={110} height={14} fill="#fff" />)}
        {/* bybaggrund */}
        {Array.from({ length: 9 }, (_, i) => <rect key={i} x={i * 130 - 20} y={1000 + rnd(i) * 200} width={120} height={600} fill="#b5b5b5" stroke="#777" strokeWidth={3} />)}
        <Shadow x={540} y={1600} rx={360} ry={30} />
        {/* lille hatchback set fra siden */}
        <g transform={`translate(540 1480) translate(0 ${Math.sin(lt * 20) * 2})`}>
          <path d="M-330 60 L-330 -10 Q-320 -40 -260 -50 L-180 -150 Q-150 -175 -60 -175 L120 -175 Q190 -170 230 -110 L300 -40 Q340 -30 340 20 L340 60 Z" fill="url(#carBody)" stroke="#111" strokeWidth={6} />
          <path d="M-170 -60 L-110 -150 L-10 -150 L-10 -60 Z" fill="#e8e8e8" stroke="#111" strokeWidth={5} />
          <path d="M10 -60 L10 -150 L110 -150 Q160 -148 200 -60 Z" fill="#e8e8e8" stroke="#111" strokeWidth={5} />
          <text x={250} y={34} fontFamily="Mono" fontSize={26} fill="#111">YARIS</text>
          {[-200, 210].map((x) => (
            <g key={x} transform={`translate(${x} 60) rotate(${lt * 400})`}>
              <circle r={62} fill="#111" /><circle r={36} fill="url(#metalH)" />
              {[0, 72, 144, 216, 288].map((a) => <rect key={a} x={-4} y={-34} width={8} height={30} fill="#333" transform={`rotate(${a})`} />)}
            </g>
          ))}
          {/* tre telefoner i ruderne */}
          {[0, 1, 2].map((i) => {
            const on3 = t > tre + i * 0.32;
            return <Phone key={i} x={-110 + i * 105} y={-110} s={0.45} lit={on3 ? 1 : 0} ring={on3 ? 0.5 + 0.5 * Math.sin(t * 30) : 0} />;
          })}
        </g>
      </g>
    ),
  };
};

const sPig: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const tip = ease(on("tømmer", 0.5));
  const pour = t - W("sparegris");
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e9e9e9" />,
    eng: (
      <g>
        <rect x={0} y={1560} width={1080} height={280} fill="url(#floor)" />
        <Shadow x={540} y={1600} rx={300} ry={36} />
        {/* mønter i bunke */}
        {Array.from({ length: Math.floor(clamp(pour / 1.2) * 30) }, (_, i) => <Coin key={i} x={500 + (rnd(i) - 0.5) * 300} y={1590 - rnd(i + 4) * 60} r={rnd(i) * 40} s={0.8} face={0.4 + rnd(i) * 0.6} />)}
        <g transform={`translate(540 1330) rotate(${tip * 150})`}>
          <ellipse cx={0} cy={0} rx={250} ry={190} fill="url(#ball)" stroke="#111" strokeWidth={6} />
          <ellipse cx={230} cy={-10} rx={50} ry={60} fill="#999" stroke="#111" strokeWidth={5} />
          <circle cx={240} cy={-20} r={9} fill="#111" /><circle cx={240} cy={10} r={9} fill="#111" />
          <path d="M120 -170 L170 -240 L190 -150 Z M-20 -185 L10 -250 L50 -175 Z" fill="#888" stroke="#111" strokeWidth={5} />
          <circle cx={150} cy={-80} r={12} fill="#111" />
          <rect x={-60} y={-195} width={120} height={14} rx={7} fill="#111" />
          {[-150, -60, 60, 150].map((x) => <rect key={x} x={x - 22} y={160} width={44} height={70} rx={10} fill="#777" stroke="#111" strokeWidth={4} />)}
        </g>
        {/* mønter der falder ud af sprækken */}
        {pour > 0 && Array.from({ length: 14 }, (_, i) => {
          const p = (pour * 1.4 + i / 14) % 1;
          return <Coin key={i} x={540 + Math.sin(i) * 30} y={1480 + p * 120} s={0.7} face={Math.cos(p * 9 + i)} />;
        })}
      </g>
    ),
  };
};

const sParadise: (c: Ctx) => SceneOut = ({ t, lt }) => ({
  bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e2e2e2" />,
    eng: (
    <g>
      {Array.from({ length: 16 }, (_, i) => <circle key={i} cx={540} cy={1360} r={60 + i * 34} fill="none" stroke="#bbb" strokeWidth={10} opacity={0.7} />)}
      <circle cx={540} cy={1360} r={200} fill="#fff" stroke="#999" strokeWidth={4} />
      <rect x={0} y={1360} width={1080} height={480} fill="#8a8a8a" />
      {Array.from({ length: 12 }, (_, i) => <path key={i} d={`M0 ${1390 + i * 34} ${Array.from({ length: 28 }, (_, j) => `Q${j * 40 + 20} ${1390 + i * 34 + Math.sin(j + lt * 3 + i) * 8} ${j * 40 + 40} ${1390 + i * 34}`).join(" ")}`} stroke="#ccc" strokeWidth={4} fill="none" />)}
      {[[200, 1.0, -1], [880, 0.85, 1]].map(([x, s, d], k) => (
        <g key={k} transform={`translate(${x} 1400) scale(${s})`}>
          <path d={`M0 0 Q${d * 40} -300 ${d * 20} -560`} stroke="#222" strokeWidth={34} fill="none" />
          {Array.from({ length: 7 }, (_, i) => {
            const a = -150 + i * 40 + Math.sin(lt * 2 + i) * 5;
            return <path key={i} d="M0 0 Q120 -60 260 30 Q130 -20 0 12 Z" fill="#1a1a1a" transform={`translate(${d * 20} -560) rotate(${a + 90})`} />;
          })}
        </g>
      ))}
    </g>
  ),
});

const sShort: (c: Ctx) => SceneOut = ({ t, lt, on }) => {
  const run = clamp(lt / 1.6);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#cfcfcf" />,
    eng: (
      <g>
        <g transform={`translate(540 1250) rotate(${on("short", 0.4) * 180})`}>
          <rect x={-200} y={-380} width={400} height={40} rx={10} fill="#2a2a2a" />
          <rect x={-200} y={340} width={400} height={40} rx={10} fill="#2a2a2a" />
          <path d="M-160 -340 Q-160 -60 -14 0 Q-160 60 -160 340 L160 340 Q160 60 14 0 Q160 -60 160 -340 Z" fill="#f4f4f4" stroke="#111" strokeWidth={6} />
          <path d={`M${-150 + run * 130} ${-330 + run * 300} Q0 ${-200 + run * 190} ${150 - run * 130} ${-330 + run * 300} L14 -4 L-14 -4 Z`} fill="#555" />
          <path d={`M-150 330 Q0 ${330 - run * 260} 150 330 Z`} fill="#555" />
          <path d="M0 0 L0 330" stroke="#555" strokeWidth={6} strokeDasharray="10 10" strokeDashoffset={-lt * 80} />
        </g>
      </g>
    ),
  };
};

const sEar: (c: Ctx) => SceneOut = ({ t, lt, on }) => {
  const stick = on("stick", 0.1);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e0e0e0" />,
    eng: (
      <g>
        {/* stort øre (profil-close-up) */}
        <g transform="translate(330 1250) scale(1.6)">
          <path d="M-160 -300 L120 -300 L120 300 L-160 300 Z" fill="url(#skin)" />
          <path d="M-20 -180 Q120 -200 130 -40 Q135 80 60 130 Q20 160 30 210 Q10 240 -30 210 Q-60 120 -30 60 Q-80 -60 -20 -180 Z" fill="#9a9a9a" stroke="#111" strokeWidth={5} />
          <path d="M0 -130 Q90 -140 90 -30 Q90 50 40 80" fill="none" stroke="#333" strokeWidth={10} />
          <ellipse cx={30} cy={10} rx={26} ry={40} fill="#222" />
          <path d="M-160 -300 Q-60 -330 0 -260 L-160 -200 Z" fill="url(#fade)" />
        </g>
        {/* lydbølger der kommer ind */}
        {Array.from({ length: 6 }, (_, i) => {
          const p = (lt * 0.8 + i / 6) % 1;
          const x = 1000 - p * 500;
          return stick > 0 ? (
            <path key={i} d={`M${x} 1050 L${x - 30} 1110 L${x + 10} 1150 L${x - 40} 1220 L${x + 10} 1280 L${x - 30} 1340 L${x} 1440`} stroke="#111" strokeWidth={10} fill="none" opacity={1 - p} />
          ) : (
            <path key={i} d={`M${x} 1050 Q${x - 80} 1250 ${x} 1440`} stroke="#333" strokeWidth={8} fill="none" opacity={1 - p} />
          );
        })}
      </g>
    ),
  };
};

const sDoor: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const close = ease(on("lukker", 0.5));
  const her = ease(on("mærker", 0.6));
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#8a8a8a" />,
    eng: (
      <g>
        {/* hvælvingsdør som lukker */}
        <g transform={`translate(540 1250)`}>
          <circle r={440} fill="#3a3a3a" />
          <g transform={`scale(${lerp(0.15, 1, close)} 1)`}>
            <circle r={400} fill="url(#metalV)" stroke="#111" strokeWidth={8} />
            {Array.from({ length: 12 }, (_, i) => <circle key={i} cx={Math.cos(i * 0.5236) * 350} cy={Math.sin(i * 0.5236) * 350} r={18} fill="#222" />)}
            <g transform={`rotate(${close * 180 + her * 90})`}>
              <circle r={90} fill="none" stroke="#111" strokeWidth={22} />
              {[0, 60, 120].map((a) => <rect key={a} x={-180} y={-10} width={360} height={20} rx={10} fill="#222" transform={`rotate(${a})`} />)}
            </g>
          </g>
        </g>
        {/* hendes silhuet bag frostet glas */}
        {her > 0 && (
          <g opacity={her}>
            <rect x={140} y={720} width={800} height={1060} fill="#f2f2f2" />
            <path d="M540 820 Q600 820 605 890 Q610 960 570 980 Q640 1010 650 1120 Q640 1200 600 1240 Q700 1320 690 1450 Q680 1600 620 1780 L460 1780 Q400 1600 390 1450 Q380 1320 480 1240 Q440 1200 430 1120 Q440 1010 510 980 Q470 960 475 890 Q480 820 540 820 Z" fill="#555" />
            <path d="M540 820 Q470 800 460 900 Q440 1000 420 1060 Q470 1000 500 960 Z" fill="#333" />
            {/* hans hånd på hendes hofte */}
            <path d="M920 1500 Q760 1440 690 1420" stroke="#2a2a2a" strokeWidth={60} strokeLinecap="round" fill="none" />
          </g>
        )}
      </g>
    ),
  };
};

const sMoon: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const pour = on("potten", 0.3);
  const mw = on("moonwalk", 0.3);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#2e2e2e" />,
    eng: (
      <g>
        {Array.from({ length: 40 }, (_, i) => <circle key={i} cx={rnd(i) * 1080} cy={660 + rnd(i + 7) * 700} r={3 + rnd(i + 2) * 4} fill="#fff" />)}
        {/* månen */}
        <g transform={`translate(540 ${lerp(1900, 1400, ease(mw))})`}>
          <circle r={420} fill="#f0f0f0" />
          {[[-150, -120, 70], [120, -60, 50], [-40, 140, 90], [200, 160, 40]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill="#bbb" stroke="#999" strokeWidth={4} />)}
          {/* moonwalker: glider baglæns */}
          {mw > 0 && (
            <g transform={`translate(${160 - (t - W("moonwalk")) * 180} -470)`}>
              <circle cx={0} cy={-150} r={34} fill="#111" />
              <path d="M-28 -184 L28 -184 L40 -200 L-40 -200 Z" fill="#111" />
              <path d="M-36 -110 L36 -110 L30 20 L-30 20 Z" fill="#111" />
              <path d={`M-14 20 L${-40 + Math.sin(t * 12) * 20} 120 M14 20 L${30 - Math.sin(t * 12) * 20} 112 L${50 - Math.sin(t * 12) * 20} 118`} stroke="#111" strokeWidth={22} strokeLinecap="round" fill="none" />
              <path d="M-30 -100 L-70 -10 M30 -100 L60 -20" stroke="#111" strokeWidth={18} strokeLinecap="round" />
            </g>
          )}
        </g>
        {/* cola-flaske hælder i en gryde */}
        <g opacity={1 - mw}>
          <g transform="translate(560 1480)">
            <path d="M-220 -60 L220 -60 L200 160 Q0 200 -200 160 Z" fill="url(#metalV)" stroke="#111" strokeWidth={6} />
            <ellipse cx={0} cy={-60} rx={220} ry={40} fill="#222" stroke="#111" strokeWidth={6} />
            <path d="M-260 -40 L-220 -40 M220 -40 L260 -40" stroke="#111" strokeWidth={20} strokeLinecap="round" />
          </g>
          <g transform={`translate(700 1180) rotate(${100 + pour * 30})`}>
            <path d="M-50 -170 L50 -170 Q60 -60 40 0 Q70 60 70 140 Q70 200 0 200 Q-70 200 -70 140 Q-70 60 -40 0 Q-60 -60 -50 -170 Z" fill="#3a3a3a" stroke="#111" strokeWidth={5} />
            <rect x={-70} y={50} width={140} height={60} fill="#ddd" />
            <ellipse cx={-20} cy={0} rx={10} ry={60} fill="#fff" opacity={0.5} />
          </g>
          {pour > 0 && <path d={`M${545} ${1150} Q${530} ${1300} ${540} ${1420}`} stroke="#222" strokeWidth={16} fill="none" />}
        </g>
      </g>
    ),
  };
};

// ---------- EFTER-HOOK ----------
const sBags: (c: Ctx) => SceneOut = ({ t, lt, W }) => {
  const drops = [W("cali"), W("packs"), W("kvali'"), W("bags")];
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e9e9e9" />,
    eng: (
      <g>
        {Array.from({ length: 14 }, (_, i) => <circle key={"r" + i} cx={540} cy={1250} r={90 + i * 40} fill="none" stroke="#c4c4c4" strokeWidth={14} />)}
        <circle cx={540} cy={1250} r={150} fill="#fff" stroke="#888" strokeWidth={4} />
        <rect x={0} y={1250} width={1080} height={600} fill="#9a9a9a" />
        {[[-1, 0], [1, 0], [-1, 1], [1, 1], [-1, 2], [1, 2]].map(([d, k], i) => {
          const z = 1 / (1 + k * 0.9 + ((lt * 0.5) % 0.9));
          const x = 540 + d * 520 * z, y = 1250 + 260 * z, sc = z * 1.1;
          return (
            <g key={"p" + i} transform={`translate(${x} ${y}) scale(${sc})`}>
              <path d={`M0 0 Q${d * -20} -300 0 -560`} stroke="#222" strokeWidth={26} fill="none" />
              {Array.from({ length: 7 }, (_, j) => <path key={j} d="M0 0 Q120 -60 260 30 Q130 -20 0 12 Z" fill="#1a1a1a" transform={`translate(0 -560) rotate(${-60 + j * 40 + 90})`} />)}
            </g>
          );
        })}
        <rect x={0} y={1560} width={1080} height={280} fill="url(#floor)" />
        {drops.map((d, i) => {
          const p = clamp((t - d + 0.05) / 0.35);
          if (p <= 0) return null;
          const x = 200 + i * 227, y = lerp(700, 1560, back(p));
          return (
            <g key={i} transform={`translate(${x} ${y}) rotate(${(i - 1.5) * 5})`}>
              <Shadow x={0} y={100 + (1480 - y) * 0} rx={110} ry={16} />
              <path d="M-100 -120 L100 -120 L115 100 L-115 100 Z" fill={i % 2 ? "#d8d8d8" : "#9a9a9a"} stroke="#111" strokeWidth={5} />
              <path d="M-50 -120 Q-50 -190 0 -190 Q50 -190 50 -120" stroke="#111" strokeWidth={10} fill="none" />
              {/* palme-print */}
              <path d="M0 60 Q5 0 0 -40" stroke="#111" strokeWidth={8} fill="none" />
              {[-60, -20, 20, 60].map((a) => <path key={a} d="M0 0 Q30 -14 55 6 Q28 -4 0 4 Z" fill="#111" transform={`translate(0 -40) rotate(${a - 90})`} />)}
              <text x={0} y={90} textAnchor="middle" fontFamily="Cinzel" fontSize={30} fill="#111">{i < 2 ? "CALI" : "KVALI"}</text>
            </g>
          );
        })}
      </g>
    ),
  };
};

const sHands: (c: Ctx) => SceneOut = ({ t, lt }) => {
  const flip = Math.floor(lt * 7);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#d4d4d4" />,
    eng: (
      <g>
        <rect x={0} y={1500} width={1080} height={340} fill="#6a6a6a" />
        {/* bunken */}
        {Array.from({ length: 14 }, (_, i) => <MiniNote key={i} x={540} y={1480 - i * 16} s={1.1} tone={0.6 + (i % 2) * 0.12} />)}
        {Array.from({ length: 4 }, (_, i) => <MiniNote key={"f" + i} x={540 + (i - 1.5) * 40} y={1220 - ((lt * 5 + i * 0.3) % 1) * 160} r={-30 + ((flip + i) % 4) * 18} s={0.9} tone={0.8} />)}
        {/* fire arme/hænder */}
        {[[-330, 1200, 35, false], [-300, 1460, 70, false], [330, 1200, -35, true], [300, 1460, -70, true]].map(([dx, y, r, f], i) => (
          <Hand key={i} x={540 + (dx as number) + Math.sin(lt * 14 + i) * 10} y={y as number} r={r as number} s={1.1} flip={f as boolean} />
        ))}
      </g>
    ),
  };
};

const sProfile: (c: Ctx) => SceneOut = ({ t, lt, on, W, talk }) => {
  const flash = env(t, W("flash"), 0.03, 0.25);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill={flash > 0.3 ? "#fff" : "#1a1a1a"} />,
    eng: (
      <g>
        <ellipse cx={700} cy={1100} rx={380} ry={500} fill="url(#glow)" opacity={0.35} />
        <LarryPhoto x={500} y={1080} s={1.15} t={t} />
        {/* kamera med blitz */}
        <g transform="translate(860 860) rotate(-12)">
          <rect x={-90} y={-55} width={180} height={110} rx={12} fill="#3a3a3a" stroke="#111" strokeWidth={4} />
          <circle cx={0} cy={0} r={38} fill="url(#ball)" stroke="#111" strokeWidth={6} />
          <rect x={40} y={-80} width={44} height={26} fill={flash > 0.1 ? "#fff" : "#888"} />
        </g>
      </g>
    ),
    over: t > W("fuck") - 0.05 ? (
      <g transform="translate(860 860)" opacity={clamp((t - W("fuck") + 0.05) / 0.1)}>
        <circle r={130} fill="none" stroke="#c4202c" strokeWidth={18} />
        <path d="M-92 -92 L92 92" stroke="#c4202c" strokeWidth={18} />
      </g>
    ) : null,
  };
};

const sS63: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const arrive = easeOut(clamp((t - W("s63") + 0.3) / 1.0));
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e9e9e9" />,
    eng: (
      <g>
        {/* rød løber / indgang */}
        <rect x={0} y={1520} width={1080} height={320} fill="url(#floor)" />
        <rect x={720} y={820} width={260} height={700} fill="#5a5a5a" stroke="#111" strokeWidth={5} />
        <rect x={700} y={790} width={300} height={40} fill="#222" />
        {Array.from({ length: 6 }, (_, i) => <rect key={i} x={730 + i * 40} y={840} width={10} height={680} fill="#777" />)}
        <Shadow x={lerp(-400, 470, arrive)} y={1610} rx={420} ry={34} />
        {/* S63-coupé set fra siden */}
        <g transform={`translate(${lerp(-400, 470, arrive)} 1500) scale(1.05)`}>
          <path d="M-420 80 L-420 0 Q-410 -40 -330 -50 L-170 -120 Q-100 -150 20 -150 Q150 -150 230 -80 L380 -50 Q440 -36 440 20 L440 80 Z" fill="url(#carBody)" stroke="#111" strokeWidth={6} />
          <path d="M-150 -60 L-80 -125 Q-20 -138 20 -138 L20 -60 Z" fill="#e6e6e6" stroke="#111" strokeWidth={5} />
          <path d="M40 -60 L40 -138 Q140 -136 200 -70 Z" fill="#e6e6e6" stroke="#111" strokeWidth={5} />
          <path d="M-410 -6 L430 -6" stroke="#fff" strokeWidth={4} opacity={0.8} />
          <rect x={360} y={10} width={70} height={30} rx={4} fill="#fff" stroke="#111" strokeWidth={3} />
          {[-270, 280].map((x) => (
            <g key={x} transform={`translate(${x} 80) rotate(${(1 - arrive) * 900})`}>
              <circle r={74} fill="#111" /><circle r={50} fill="url(#metalH)" />
              {Array.from({ length: 10 }, (_, k) => <rect key={k} x={-3} y={-48} width={6} height={44} fill="#222" transform={`rotate(${k * 36})`} />)}
            </g>
          ))}
        </g>
      </g>
    ),
    over: (
      <g>
        <text x={lerp(-400, 470, arrive) + 0} y={1586} textAnchor="middle" fontFamily="Mono" fontSize={34} fill="#111" opacity={arrive}>S 63</text>
        {arrive > 0.95 && (() => {
          const p = clamp((t - W("frisk")) / 0.5);
          return p > 0 && p < 1 ? <rect x={lerp(-100, 1000, p)} y={1360} width={60} height={240} fill="#fff" opacity={0.7} transform={`skewX(-20)`} /> : null;
        })()}
      </g>
    ),
  };
};

const sDayNight: (c: Ctx) => SceneOut = ({ t, lt, on, dur }) => {
  const n = ease(on("nat", 0.6));
  const rot = lerp(-35, 180, ease(clamp(lt / (dur * 0.6))));
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill={rot > 90 ? "#2e2e2e" : "#e9e9e9"} />,
    eng: (
      <g>
        <g transform={`translate(540 1900) rotate(${rot})`}>
          <g transform="translate(0 -760)">
            <circle r={110} fill="#fff" stroke="#999" strokeWidth={6} />
            {Array.from({ length: 16 }, (_, i) => <rect key={i} x={-8} y={-190} width={16} height={60} fill="#999" transform={`rotate(${i * 22.5})`} />)}
          </g>
          <g transform="translate(0 760) rotate(180)">
            <circle r={100} fill="#eee" />
            <circle cx={40} cy={-20} r={90} fill="#2a2a2a" />
          </g>
        </g>
        {/* byen med vinduer der tænder */}
        {Array.from({ length: 8 }, (_, i) => (
          <g key={i}>
            <rect x={i * 140 - 20} y={1300 + rnd(i) * 150} width={130} height={600} fill="#2e2e2e" />
            {Array.from({ length: 12 }, (_, j) => <rect key={j} x={i * 140 + (j % 3) * 36} y={1330 + rnd(i) * 150 + Math.floor(j / 3) * 60} width={20} height={30} fill={rot > 90 && rnd(i * 12 + j) > 0.4 - n * 0.3 ? "#fff" : "#555"} />)}
          </g>
        ))}
      </g>
    ),
  };
};

const sGoods: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const tally = Math.floor(clamp((t - W("tæller")) / 1.2) * 12);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#cfcfcf" />,
    eng: (
      <g>
        <rect x={0} y={1560} width={1080} height={280} fill="url(#floor)" />
        {/* kasser */}
        {[[300, 1420, 1], [560, 1460, 0], [800, 1410, 1], [430, 1220, 0], [690, 1240, 1]].map(([x, y, k], i) => {
          const p = back(clamp((lt - i * 0.12) / 0.4));
          return (
            <g key={i} transform={`translate(${x} ${y + (1 - p) * -600})`}>
              <rect x={-120} y={-100} width={240} height={200} fill={k ? "#9a9a9a" : "#bdbdbd"} stroke="#111" strokeWidth={5} />
              <path d="M-120 -100 L-90 -140 L150 -140 L120 -100 M120 -100 L150 -140 L150 60 L120 100" fill="#6a6a6a" stroke="#111" strokeWidth={5} />
              <rect x={-30} y={-100} width={60} height={200} fill="#777" />
              {i === 1 && <g transform="translate(0 0)"><circle r={50} fill="#fff" stroke="#111" strokeWidth={8} /><path d="M0 0 L0 -36 M0 0 L26 10" stroke="#111" strokeWidth={6} /></g>}
            </g>
          );
        })}
        {/* streg-tælling */}
        <g transform="translate(160 820)">
          {Array.from({ length: tally }, (_, i) => {
            const g5 = Math.floor(i / 5), k = i % 5;
            return k < 4 ? <rect key={i} x={g5 * 150 + k * 26} y={0} width={10} height={100} fill="#111" /> : <path key={i} d={`M${g5 * 150 - 14} 80 L${g5 * 150 + 100} 20`} stroke="#111" strokeWidth={10} />;
          })}
        </g>
      </g>
    ),
  };
};

const sSwitch: (c: Ctx) => SceneOut = ({ t, lt, on, W }) => {
  const sw = on("tænder", 0.08);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill={sw > 0.5 ? "#f4f4f4" : "#2a2a2a"} />,
    eng: (
      <g>
        {sw > 0.5 && <circle cx={540} cy={980} r={420} fill="url(#glow)" />}
        {/* pære */}
        <path d="M540 640 L540 820" stroke="#111" strokeWidth={6} />
        <g transform={`translate(540 940) rotate(${Math.sin(lt * 3) * 4})`}>
          <rect x={-40} y={-120} width={80} height={60} fill="url(#metalV)" />
          <path d="M-40 -60 Q-110 -20 -100 60 Q-80 140 0 150 Q80 140 100 60 Q110 -20 40 -60 Z" fill={sw > 0.5 ? "#fff" : "#555"} stroke="#111" strokeWidth={5} />
          <path d="M-20 -50 L-10 60 L10 20 L20 60 L28 -50" stroke={sw > 0.5 ? "#888" : "#222"} strokeWidth={5} fill="none" />
        </g>
        {/* kontakt + hendes hånd med negle */}
        <g transform="translate(540 1480)">
          <rect x={-120} y={-170} width={240} height={340} rx={20} fill="#ddd" stroke="#111" strokeWidth={6} />
          <rect x={-40} y={-80} width={80} height={160} rx={10} fill="#999" stroke="#111" strokeWidth={5} />
          <rect x={-30} y={sw > 0.5 ? -74 : 4} width={60} height={70} rx={8} fill="#f6f6f6" stroke="#111" strokeWidth={4} />
          <g transform={`translate(${lerp(260, 50, ease(clamp((t - W("tænder") + 0.6) / 0.6)))} ${sw > 0.5 ? -40 : 30}) rotate(-80)`}>
            <path d="M-30 0 Q-20 -120 0 -150 Q20 -120 30 0 Z" fill="url(#skin)" stroke="#111" strokeWidth={4} />
            <path d="M-10 -130 Q0 -170 10 -130 Z" fill="#111" />
            <path d="M-40 0 L40 0 L60 300 L-60 300 Z" fill="url(#skin)" stroke="#111" strokeWidth={4} />
            <rect x={-60} y={240} width={120} height={30} fill="#eee" stroke="#111" strokeWidth={3} />
          </g>
        </g>
      </g>
    ),
  };
};

const sPodcast: (c: Ctx) => SceneOut = ({ t, lt, on, talk }) => {
  const chill = ease(on("mertah", 0.6));
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#bdbdbd" />,
    eng: (
      <g>
        {/* to podcast-mikrofoner (snakkerne) */}
        {[-1, 1].map((d) => (
          <g key={d} transform={`translate(${540 + d * 340} 900) rotate(${d * -25 + Math.sin(lt * 9 + d) * (1 - chill) * 6})`} opacity={1 - chill * 0.6}>
            <rect x={-60} y={-110} width={120} height={220} rx={60} fill="url(#metalV)" stroke="#111" strokeWidth={5} />
            <path d="M0 110 L0 260" stroke="#222" strokeWidth={18} />
            {[0, 1, 2].map((k) => <path key={k} d={`M${-d * (80 + k * 30)} -40 Q${-d * (95 + k * 30)} 0 ${-d * (80 + k * 30)} 40`} stroke="#111" strokeWidth={6} fill="none" opacity={(1 - chill) * (0.5 + 0.5 * Math.sin(t * 12 + k))} />)}
          </g>
        ))}
        {/* Larry helt rolig */}
        <LarryPhoto x={540} y={1260} s={0.85} t={t} tilt={-chill * 5} />
      </g>
    ),
  };
};

const sTwoFace: (c: Ctx) => SceneOut = ({ t, lt }) => {
  const spin = lt * 3.2;
  const face = Math.cos(spin * Math.PI);
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#d8d8d8" />,
    eng: (
      <g>
        {Array.from({ length: 24 }, (_, i) => <path key={i} d={`M540 1250 L${540 + Math.cos(i * 0.2618) * 900} ${1250 + Math.sin(i * 0.2618) * 900}`} stroke="#bbb" strokeWidth={30} />)}
        <Shadow x={540} y={1700} rx={300 * Math.abs(face) + 80} ry={30} />
        <g transform={`translate(540 1250) scale(${Math.max(0.04, Math.abs(face))} 1)`}>
          <circle r={400} fill="url(#ball)" stroke="#111" strokeWidth={10} />
          <circle r={360} fill="#e0e0e0" stroke="#111" strokeWidth={4} />
          <clipPath id="coinC"><circle r={356} /></clipPath>
          <g clipPath="url(#coinC)" transform={face < 0 ? "scale(-1 1)" : ""}>
            {/* Janus: to profiler ryg mod ryg */}
            <LarryPhoto x={-90} y={-120} s={0.55} t={t} />
            <LarryPhoto x={90} y={-120} s={0.55} t={t} flip />
          </g>
        </g>
      </g>
    ),
  };
};

const sExpect: (c: Ctx) => SceneOut = ({ t, lt, on, talk }) => {
  const q = ease(on("dig", 0.5));
  return {
    bg: <rect x={-200} y={-200} width={1480} height={2200} fill="#e9e9e9" />,
    eng: (
      <g>
        {Array.from({ length: 36 }, (_, i) => (<path key={i} d={`M540 1100 L${540 + Math.cos((i / 36) * 6.283 - lt * 0.1) * 1400} ${1100 + Math.sin((i / 36) * 6.283 - lt * 0.1) * 1400} L${540 + Math.cos(((i + 0.5) / 36) * 6.283 - lt * 0.1) * 1400} ${1100 + Math.sin(((i + 0.5) / 36) * 6.283 - lt * 0.1) * 1400} Z`} fill="#d6d6d6" />))}
        <clipPath id="ovalEx"><ellipse cx={540} cy={1200} rx={322} ry={392} /></clipPath>
        <g>
          <LarryPhoto x={600} y={1130} s={1.0} t={t} />
        </g>
      </g>
    ),
    over: q > 0 ? (
      <text x={860} y={980} textAnchor="middle" fontFamily="CinzelDeco" fontSize={260 * q} fill="url(#goldText)" stroke="#5a3a10" strokeWidth={3} opacity={q}>?</text>
    ) : null,
  };
};

export const SCENE_FNS: Record<string, (c: Ctx) => SceneOut> = {
  s16, sLean, sStudio, sBag, sEuros, sCarties, sYaris, sPig, sParadise, sShort, sEar, sDoor, sMoon,
  sBags, sHands, sProfile, sS63, sDayNight, sGoods, sSwitch, sPodcast, sTwoFace, sExpect,
};
