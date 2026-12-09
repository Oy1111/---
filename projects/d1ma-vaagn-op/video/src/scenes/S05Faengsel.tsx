import React from "react";
import { C, PaperDefs, Paper, Layer, Glow, rough, rect, lin, ease, easeOut, wob, rng } from "../lib/paper";
import { ManProfile, MotherBack } from "../lib/figures";
import { at, SceneProps } from "../timeline";

const Bottle: React.FC<{ x: number; y: number; s: number; rot: number; seed: number; c?: string }> = ({ x, y, s, rot, seed, c = "#2f5a3c" }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <Paper d={rough([[-20, 0], [20, 0], [20, -86], [9, -108], [9, -140], [-9, -140], [-9, -108], [-20, -86]], seed, 0.8, 10)} fill={c} edge={0.4} />
    <rect x={-20} y={-66} width={40} height={30} fill={C.cream2} opacity={0.85} />
    <path d="M-12 -80 L-12 -10" stroke="#fff" strokeOpacity={0.35} strokeWidth={4} />
  </g>
);

export const S05Faengsel: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const k = lin(now, t0, t1);
  const cam = { x: -120 + ease(k) * 240 + wob(t, 0.1, 6), y: wob(t, 0.07, 6), z: 1.06 + k * 0.08 };
  const bars = easeOut(lin(now, at("indespærret") - 0.1, at("indespærret") + 0.35));
  const slam = lin(now, at("indespærret") + 0.25, at("indespærret") + 0.32) * (1 - lin(now, at("indespærret") + 0.32, at("indespærret") + 0.6));
  const worse = lin(now, at("værre") - 0.1, at("værre") + 0.3);
  const flick = worse * (0.5 + 0.5 * Math.sign(Math.sin(t * 23) + Math.sin(t * 7.1)));
  const bz = at("boozer,");
  const nB = Math.floor(lin(now, bz - 0.1, bz + 0.9) * 7);
  const blank = ease(lin(now, at("glemmer,") - 0.05, at("glemmer,") + 0.9));
  const saw1 = lin(now, at("så,") - 0.1, at("så,") + 0.2);
  const r = rng(905);
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <defs>
        <linearGradient id="cell" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1b2536" /><stop offset="1" stopColor="#2c3a52" /></linearGradient>
      </defs>
      <rect width={1080} height={1920} fill={C.night} />
      {/* cellen */}
      <Layer depth={0.1} cam={cam} sh={0}>
        <rect x={-200} y={640} width={1480} height={1300} fill="url(#cell)" />
        {/* murstens-rækker */}
        {Array.from({ length: 16 }).map((_, row) =>
          Array.from({ length: 9 }).map((_, col) => (
            <path key={row + "-" + col} d={rough(rect(-200 + col * 170 + (row % 2) * 85, 660 + row * 80, 160, 70), 900 + row * 20 + col, 0.8, 30)} fill="#24324a" opacity={0.6} />
          )),
        )}
        {/* højt vindue med tremmer og måne-lys */}
        <Paper d={rough(rect(700, 760, 180, 120), 911, 1)} fill="#0b1220" />
        {[0, 1, 2, 3].map((i) => <rect key={i} x={716 + i * 46} y={760} width={8} height={120} fill={C.night2} />)}
        <path d="M700 880 L880 880 L760 1500 L420 1500 Z" fill="#cfe0ff" opacity={0.08} style={{ mixBlendMode: "screen" }} />
        {/* tællestreger på væggen */}
        {Array.from({ length: 4 }).map((_, g) => (
          <g key={g} stroke={C.cream2} strokeWidth={4} opacity={0.5}>
            {[0, 1, 2, 3].map((i) => <line key={i} x1={160 + g * 70 + i * 12} y1={980} x2={160 + g * 70 + i * 12} y2={1040} />)}
            <line x1={152 + g * 70} y1={1030} x2={206 + g * 70} y2={990} />
          </g>
        ))}
        {/* navneskilt, der bliver blankt */}
        <Paper d={rough(rect(560, 960, 220, 70), 912, 1)} fill={C.cream2} edge={0.3} />
        <text x={670} y={1006} textAnchor="middle" fontFamily="Anton" fontSize={34} fill={C.black} opacity={1 - blank}>INDSAT 4471</text>
      </Layer>
      {/* manden på briksen */}
      <Layer depth={0.4} cam={cam} sh={3}>
        <Paper d={rough(rect(80, 1500, 700, 60), 921, 1.4)} fill="#4b5263" edge={0.2} />
        <Paper d={rough(rect(100, 1560, 30, 180), 922, 1)} fill="#2d3340" />
        <Paper d={rough(rect(730, 1560, 30, 180), 923, 1)} fill="#2d3340" />
        <ManProfile x={440} y={1500} s={1.12} blank={blank} bottle={nB > 0 ? 1 : 0} />
        {/* flasker der hober sig op */}
        {Array.from({ length: nB }).map((_, i) => {
          const rr = rng(930 + i);
          return <Bottle key={i} x={180 + i * 90 + rr() * 30} y={1740 - (i % 2) * 20} s={0.9} rot={(rr() - 0.5) * 40 + (i === nB - 1 ? (1 - easeOut(lin(now, bz + i * 0.13, bz + i * 0.13 + 0.2))) * 30 : 0)} seed={940 + i} c={i % 3 === 0 ? "#5a3b22" : "#2f5a3c"} />;
        })}
        <Glow x={430} y={1300} r={520} id="glowRed" o={flick * 0.9} />
      </Layer>
      {/* tremmer falder ned foran */}
      <Layer depth={0.75} cam={cam} sh={4}>
        <g transform={`translate(0 ${(1 - bars) * -1300})`}>
          <Paper d={rough(rect(-200, 640, 1480, 40), 951, 1.2)} fill="#2a2e36" edge={0.3} />
          {Array.from({ length: 7 }).map((_, i) => (
            <Paper key={i} d={rough(rect(-120 + i * 215, 660, 24, 1300), 960 + i, 0.8, 40)} fill="#30353f" edge={0.35} />
          ))}
          <Paper d={rough(rect(-200, 1280, 1480, 34), 952, 1.2)} fill="#2a2e36" edge={0.3} />
        </g>
      </Layer>
      {/* moren i forgrunden (bagfra), der ser på */}
      <Layer depth={1} cam={cam} sh={4}>
        <MotherBack x={150} y={1960} s={1.3 + saw1 * 0.04} />
        {/* besøgsrude: refleks-striber */}
        <path d="M-100 700 L80 700 L-200 1900 L-380 1900Z" fill="#fff" opacity={0.05} />
        <path d="M200 700 L260 700 L-20 1900 L-80 1900Z" fill="#fff" opacity={0.04} />
      </Layer>
      {/* støv i lyset */}
      <Layer depth={0.6} cam={cam} sh={0}>
        {Array.from({ length: 18 }).map((_, i) => (
          <circle key={i} cx={460 + r() * 300 + Math.sin(t + i) * 12} cy={900 + ((r() * 600 + t * 18) % 600)} r={2.5} fill="#dde8ff" opacity={0.35} />
        ))}
      </Layer>
      <rect width={1080} height={1920} fill="#fff" opacity={slam * 0.25} />
    </svg>
  );
};
