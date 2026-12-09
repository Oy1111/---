import React from "react";
import { C, PaperDefs, Paper, Layer, Glow, rough, rect, lin, ease, wob, smooth, rng } from "../lib/paper";
import { MotherPray, Moon } from "../lib/figures";
import { Clock } from "./S02EBoks";
import { at, moonAt, SceneProps } from "../timeline";

/** Et rum-element, der river sig løs og blæser væk på "alt". */
const Fly: React.FC<{ now: number; at0: number; i: number; cx: number; cy: number; children: React.ReactNode }> = ({ now, at0, i, cx, cy, children }) => {
  const r = rng(700 + i);
  const d0 = at0 - 0.05 + r() * 0.25;
  const shake = lin(now, d0 - 0.25, d0) * (1 - lin(now, d0, d0 + 0.05));
  const k = ease(lin(now, d0, d0 + 0.75 + r() * 0.35));
  const dx = k * (900 + r() * 500);
  const dy = -k * (100 + r() * 500) + Math.sin(k * 6) * 40;
  const rot = k * (200 + r() * 500) * (r() > 0.5 ? 1 : -1) + Math.sin(now * 40) * 3 * shake;
  return (
    <g transform={`translate(${dx} ${dy}) rotate(${rot} ${cx} ${cy})`} opacity={1 - lin(k, 0.7, 1)}>
      {children}
    </g>
  );
};

export const S04Troen: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const k = lin(now, t0, t1);
  const cam = { x: wob(t, 0.07, 8), y: ease(k) * 80, z: 1.0 + ease(k) * 0.18 };
  const ALT = at("alt,");
  const god = lin(now, at("Gud") - 0.1, at("Gud") + 0.4);
  const lost = lin(now, at("troen") - 0.05, at("troen") + 0.35);
  const beam = (0.55 + god * 0.45) * (1 - lost);
  const look = god * (1 - lin(now, at("Hun", 4) - 0.1, at("Hun", 4) + 0.3)) + lin(now, at("mister", 2), at("troen")) * 0.6 * (1 - lost);
  const phoneLit = lin(now, at("siger") - 0.1, at("siger") + 0.1) * (1 - lin(now, at("nogen") - 0.05, at("nogen") + 0.15));
  const flip = lin(now, at("nogen") - 0.05, at("nogen") + 0.25);
  const cloud = ease(lin(now, at("troen") - 0.3, at("troen") + 0.4));
  const moon = moonAt(now);
  const BX0 = 400, BX1 = 680; // vinduets bund
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <defs>
        <linearGradient id="w4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={C.night2} /><stop offset="1" stopColor={C.blue2} /></linearGradient>
        <linearGradient id="beam4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fff6dc" stopOpacity={0.55} /><stop offset="1" stopColor="#fff6dc" stopOpacity={0} /></linearGradient>
        <clipPath id="win4"><rect x={BX0} y={700} width={BX1 - BX0} height={380} /></clipPath>
      </defs>
      <rect width={1080} height={1920} fill="url(#w4)" />
      <Layer depth={0.1} cam={cam} sh={0}>
        {/* vindue med måne og sky */}
        <g clipPath="url(#win4)">
          <rect x={BX0} y={700} width={BX1 - BX0} height={380} fill={C.night} />
          <Moon x={540 + (moon.x - 820) * 0.25} y={830 + (moon.y - 300) * 0.2} r={52} />
          <Paper d={smooth([[260, 820], [360, 770], [470, 790], [560, 760], [640, 800], [600, 860], [300, 870]])} fill={C.blue2} style={{ transform: `translateX(${-220 + cloud * 330}px)` }} />
        </g>
        <path d={rough(rect(BX0 - 14, 686, BX1 - BX0 + 28, 408), 801, 1.2)} fill="none" stroke={C.cream2} strokeWidth={16} />
        <path d={`M540 700 L540 1080 M${BX0} 880 L${BX1} 880`} stroke={C.cream2} strokeWidth={9} />
      </Layer>
      {/* væg-ting der blæser væk på "alt" */}
      <Layer depth={0.25} cam={cam} sh={3}>
        <Fly now={now} at0={ALT} i={1} cx={190} cy={900}>
          <Paper d={rough(rect(110, 820, 170, 210), 811, 1)} fill={C.cream2} edge={0.3} />
          <rect x={128} y={840} width={134} height={170} fill={C.blue3} />
          <circle cx={170} cy={900} r={22} fill={C.cream} opacity={0.6} /><circle cx={220} cy={910} r={18} fill={C.cream} opacity={0.6} />
        </Fly>
        <Fly now={now} at0={ALT} i={2} cx={880} cy={880}>
          <Clock x={880} y={880} r={78} now={now} hh={0.1} />
        </Fly>
        <Fly now={now} at0={ALT} i={3} cx={300} cy={800}>
          <Paper d={smooth([[310, 680], [390, 680], [370, 900], [390, 1120], [320, 1140], [300, 900]])} fill={C.blue3} edge={0.15} />
        </Fly>
        <Fly now={now} at0={ALT} i={4} cx={740} cy={800}>
          <Paper d={smooth([[690, 680], [770, 680], [780, 900], [760, 1140], [700, 1120], [710, 900]])} fill={C.blue3} edge={0.15} />
        </Fly>
        <Fly now={now} at0={ALT} i={5} cx={860} cy={1100}>
          <Paper d={rough(rect(800, 1060, 130, 90), 812, 1)} fill={C.cream2} edge={0.3} />
          <path d="M815 1090 L915 1090 M815 1115 L890 1115" stroke="#8a7f6c" strokeWidth={6} />
        </Fly>
      </Layer>
      {/* lysstråle fra vinduet */}
      <Layer depth={0.3} cam={cam} sh={0}>
        <path d={`M${BX0 + 10} 1080 L${BX1 - 10} 1080 L${820 - lost * 160} 1800 L${260 + lost * 160} 1800 Z`} fill="url(#beam4)" opacity={beam} style={{ mixBlendMode: "screen" }} />
        {Array.from({ length: 30 }).map((_, i) => {
          const r = rng(820 + i);
          const yy = 1100 + ((r() * 700 + t * (20 + r() * 30)) % 700);
          const xx = 320 + r() * 440 + Math.sin(t + i) * 10;
          return <circle key={i} cx={xx} cy={yy} r={2 + r() * 2.5} fill="#fff6dc" opacity={beam * 0.6} />;
        })}
      </Layer>
      {/* seng, moren, natbord */}
      <Layer depth={0.55} cam={cam} sh={3}>
        <Fly now={now} at0={ALT + 0.1} i={6} cx={160} cy={1500}>
          <Paper d={rough(rect(60, 1460, 200, 260), 831, 1.2)} fill="#3d2c2a" edge={0.15} />
          <Paper d={rough([[90, 1400], [120, 1340], [200, 1340], [230, 1400]], 832, 1)} fill={C.lamp} opacity={0.6} />
          <rect x={156} y={1400} width={8} height={60} fill="#111" />
        </Fly>
        <Paper d={rough(rect(140, 1560, 800, 260), 833, 2)} fill={C.cream} edge={0.25} />
        <path d="M160 1620 Q 540 1600 920 1630 M180 1700 Q 540 1680 900 1710" stroke="#000" strokeOpacity={0.1} strokeWidth={6} fill="none" />
        <MotherPray x={540} y={1640} s={1.05} look={look} />
        {/* telefon på dynen: lyser op, vendes på "nogen" */}
        <g transform={`translate(800 1700) rotate(-14) scale(1 ${0.5 * (1 - flip * 2) || 0.02})`}>
          <rect x={-46} y={-80} width={92} height={160} rx={14} fill={flip > 0.5 ? "#2a2f3a" : "#0d0f14"} />
          {flip < 0.5 ? (
            <g opacity={phoneLit}>
              <rect x={-40} y={-74} width={80} height={148} rx={10} fill="#2a4a7c" />
              <text x={0} y={-20} textAnchor="middle" fontFamily="Anton" fontSize={20} fill={C.cream}>3 UBESVAREDE</text>
              <text x={0} y={6} textAnchor="middle" fontFamily="Anton" fontSize={20} fill={C.cream}>OPKALD</text>
            </g>
          ) : null}
        </g>
        <Glow x={800} y={1700} r={160} id="glowTV" o={phoneLit * 0.8} sy={0.6} />
      </Layer>
      {/* forgrund: sengegavl-kant */}
      <Layer depth={0.9} cam={cam} sh={4}>
        <Paper d={rough(rect(-60, 1810, 1200, 200), 841, 2.4, 30)} fill="#2b1f1d" edge={0.2} />
      </Layer>
      {/* tabet tro: rummet bliver koldt */}
      <rect width={1080} height={1920} fill="#04060b" opacity={lost * 0.35} />
    </svg>
  );
};
