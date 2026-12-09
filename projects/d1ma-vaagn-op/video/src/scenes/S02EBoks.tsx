import React from "react";
import { C, PaperDefs, Paper, Layer, Glow, rough, rect, circle, lin, ease, easeOut, backOut, wob, smooth, mix } from "../lib/paper";
import { Moon } from "../lib/figures";
import { at, moonAt, SceneProps } from "../timeline";

/** Vægur i papir. */
export const Clock: React.FC<{ x: number; y: number; r: number; now: number; hh?: number }> = ({ x, y, r, now, hh = 23.75 }) => {
  const sec = now;
  const m = (hh % 1) * 60 + sec / 60;
  return (
    <g>
      <Paper d={rough(circle(x, y, r, r, 30), 501, 1)} fill={C.cream} edge={0.3} />
      {Array.from({ length: 12 }).map((_, i) => {
        const a = (i / 12) * Math.PI * 2;
        return <line key={i} x1={x + Math.cos(a) * r * 0.78} y1={y + Math.sin(a) * r * 0.78} x2={x + Math.cos(a) * r * 0.9} y2={y + Math.sin(a) * r * 0.9} stroke={C.black} strokeWidth={4} />;
      })}
      <line x1={x} y1={y} x2={x + Math.sin(((Math.floor(hh) % 12) / 12 + m / 720) * Math.PI * 2) * r * 0.5} y2={y - Math.cos(((Math.floor(hh) % 12) / 12 + m / 720) * Math.PI * 2) * r * 0.5} stroke={C.black} strokeWidth={7} strokeLinecap="round" />
      <line x1={x} y1={y} x2={x + Math.sin((m / 60) * Math.PI * 2) * r * 0.74} y2={y - Math.cos((m / 60) * Math.PI * 2) * r * 0.74} stroke={C.black} strokeWidth={5} strokeLinecap="round" />
      <line x1={x} y1={y} x2={x + Math.sin(Math.floor(sec) / 60 * Math.PI * 2 + 3) * r * 0.8} y2={y - Math.cos(Math.floor(sec) / 60 * Math.PI * 2 + 3) * r * 0.8} stroke={C.red} strokeWidth={2.5} />
      <circle cx={x} cy={y} r={6} fill={C.red} />
    </g>
  );
};

/** Damp der krøller op fra en kop (papirstrimler). */
export const Steam: React.FC<{ x: number; y: number; now: number; o?: number }> = ({ x, y, now, o = 1 }) => (
  <g opacity={o}>
    {[0, 1, 2].map((i) => {
      const ph = ((now * 0.35 + i / 3) % 1);
      const pts: [number, number][] = [];
      for (let k = 0; k <= 8; k++) pts.push([x + (i - 1) * 16 + Math.sin(k * 0.9 + now * 2 + i) * 14 * (k / 8), y - k * 22 - ph * 60]);
      return <path key={i} d={smooth(pts, false)} stroke={C.cream} strokeOpacity={0.45 * Math.sin(ph * Math.PI)} strokeWidth={7} fill="none" strokeLinecap="round" />;
    })}
  </g>
);

export const S02EBoks: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const k = lin(now, t0, t1);
  const cam = { x: wob(t, 0.09, 8) - k * 30, y: -k * 60, z: 1.04 + ease(k) * 0.16 };
  const notif = lin(now, at("E-Boks") - 0.05, at("E-Boks") + 0.25);
  const popup = backOut(lin(now, at("kommunen") - 0.1, at("kommunen") + 0.45));
  const hand = ease(lin(now, at("slukker") - 0.45, at("slukker")));
  const off = lin(now, at("slukker") + 0.05, at("slukker") + 0.2);
  const fold = ease(lin(now, at("telefonen"), at("telefonen") + 0.5));
  const screen = notif * (1 - off);
  const lampOn = 1 - off * 0.75;
  const moon = moonAt(now);
  const PX = 560, PY = 1430; // telefon-centrum på bordet
  const pop = Math.max(0, popup - fold);
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <defs>
        <linearGradient id="wall2" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={C.night2} />
          <stop offset="1" stopColor={C.blue2} />
        </linearGradient>
        <linearGradient id="table2" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3b4c68" />
          <stop offset="1" stopColor="#24324a" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#wall2)" />
      {/* væg: vindue med måne, flisebånd, ur */}
      <Layer depth={0.05} cam={cam} sh={2}>
        <Paper d={rough(rect(80, 640, 380, 440), 511, 1.4)} fill={C.night} />
        <Moon x={260 + (moon.x - 820) * 0.3} y={760 + (moon.y - 300) * 0.25} r={44} />
        <path d="M270 640 L270 1080 M80 850 L460 850" stroke={C.cream2} strokeWidth={10} />
        <Paper d={rough(rect(66, 626, 408, 468), 512, 1.4)} fill="none" />
        <path d={rough(rect(66, 626, 408, 468), 513, 1.2)} fill="none" stroke={C.cream2} strokeWidth={14} />
        {/* gardin */}
        <Paper d={smooth([[40, 600], [150, 600], [120, 800], [140, 1000], [100, 1120], [40, 1120]])} fill={C.blue3} edge={0.15} />
        {/* flisebånd */}
        {Array.from({ length: 9 }).map((_, i) => (
          <Paper key={i} d={rough(rect(i * 124 - 10, 1130, 116, 116), 520 + i, 1)} fill={C.blue3} edge={0.12} opacity={0.8} />
        ))}
        <Clock x={820} y={850} r={96} now={now} />
      </Layer>
      {/* lampe-lys fra oven */}
      <Layer depth={0.2} cam={cam} sh={0}>
        <Glow x={640} y={1200} r={620} o={0.55 * lampOn} sy={0.8} />
      </Layer>
      {/* bordplade */}
      <Layer depth={0.45} cam={cam} sh={3}>
        <Paper d={rough([[-80, 1210], [1160, 1210], [1180, 2000], [-100, 2000]], 531, 2.2, 26)} fill="url(#table2)" edge={0.25} />
        {/* træårer */}
        {Array.from({ length: 7 }).map((_, i) => (
          <path key={i} d={`M-40 ${1290 + i * 100} Q 540 ${1270 + i * 100 + (i % 2) * 30} 1120 ${1300 + i * 96}`} stroke="#000" strokeOpacity={0.12} strokeWidth={3} fill="none" />
        ))}
        {/* kop med te */}
        <g>
          <ellipse cx={220} cy={1560} rx={96} ry={30} fill="#000" opacity={0.35} />
          <Paper d={rough([[140, 1440], [300, 1440], [290, 1550], [150, 1550]], 541, 1)} fill={C.cream} edge={0.3} />
          <ellipse cx={220} cy={1440} rx={80} ry={20} fill="#6b3a24" />
          <path d="M298 1470 Q 350 1480 300 1530" stroke={C.cream} strokeWidth={14} fill="none" />
          <Steam x={220} y={1420} now={now} o={0.9} />
        </g>
        {/* regninger i bunke */}
        <g transform="rotate(-8 880 1650)">
          {[0, 1, 2].map((i) => (
            <Paper key={i} d={rough(rect(760 + i * 12, 1560 - i * 14, 240, 170), 550 + i, 1)} fill={i === 2 ? C.cream : C.cream2} edge={0.3} />
          ))}
          {Array.from({ length: 5 }).map((_, i) => (
            <rect key={i} x={800} y={1560 - 28 + 30 + i * 20} width={160 - i * 18} height={6} fill="#8a7f6c" />
          ))}
          <text x={790} y={1555} fontFamily="Anton" fontSize={26} fill={C.red}>BETALINGSPÅMINDELSE</text>
        </g>
        {/* telefon fladt på bordet */}
        <g transform={`translate(${PX} ${PY}) rotate(-10) scale(1.3 0.8)`}>
          <rect x={-150} y={-280} width={300} height={560} rx={44} fill="#000" opacity={0.45} transform="translate(10 26)" />
          <rect x={-150} y={-280} width={300} height={560} rx={44} fill="#0d0f14" stroke="#2c3038" strokeWidth={6} />
          <rect x={-134} y={-262} width={268} height={524} rx={32} fill={screen > 0 ? "#1d3256" : "#07080b"} />
          <g opacity={screen}>
            <rect x={-134} y={-262} width={268} height={524} rx={32} fill="#2a4a7c" />
            <text x={0} y={-150} textAnchor="middle" fontFamily="Anton" fontSize={84} fill={C.cream}>23:47</text>
            <g transform={`translate(0 ${-40 + (1 - easeOut(notif)) * -40})`}>
              <rect x={-120} y={-10} width={240} height={110} rx={20} fill={C.cream} opacity={0.94} />
              <rect x={-104} y={8} width={34} height={34} rx={8} fill={C.red} />
              <text x={-60} y={34} fontFamily="Anton" fontSize={26} fill={C.black}>e-Boks</text>
              <text x={-104} y={74} fontFamily="Georgia" fontSize={20} fill={C.black}>Ny post fra Kommunen</text>
            </g>
          </g>
        </g>
        <Glow x={PX} y={PY} r={340} id="glowTV" o={screen * 0.9} sy={0.6} />
      </Layer>
      {/* pop-up-brevet der folder sig op af telefonen */}
      <Layer depth={0.6} cam={cam} sh={4}>
        {pop > 0.01 ? (
          <g transform={`translate(${PX} ${PY - 40}) scale(1 ${pop}) translate(0 ${-300})`} style={{ transformOrigin: "0 0" }}>
            <Paper d={rough(rect(-200, -70, 400, 380), 561, 1.4)} fill={C.cream} edge={0.35} />
            <text x={-170} y={-10} fontFamily="Anton" fontSize={44} fill={C.black}>KOMMUNEN</text>
            <rect x={-170} y={6} width={340} height={5} fill={C.black} />
            {Array.from({ length: 7 }).map((_, i) => (
              <rect key={i} x={-170} y={36 + i * 30} width={300 - (i % 3) * 60} height={9} fill="#9b907c" />
            ))}
            <g transform={`rotate(-14 60 230) scale(${1 + (1 - lin(now, at("kommunen") + 0.25, at("kommunen") + 0.45)) * 0.8})`} style={{ transformOrigin: "60px 230px" }} opacity={lin(now, at("kommunen") + 0.2, at("kommunen") + 0.3)}>
              <rect x={-30} y={196} width={200} height={70} fill="none" stroke={C.red} strokeWidth={7} />
              <text x={70} y={250} textAnchor="middle" fontFamily="Anton" fontSize={46} fill={C.red}>AFGØRELSE</text>
            </g>
            {/* pop-up-fod */}
            <path d="M-120 310 L-160 350 M120 310 L160 350" stroke={C.cream2} strokeWidth={8} />
          </g>
        ) : null}
      </Layer>
      {/* hånden der slukker */}
      <Layer depth={0.85} cam={cam} sh={4}>
        {hand > 0 ? (
          <g transform={`translate(${mix(1250, PX + 70, hand)} ${mix(1700, PY - 20, hand)}) rotate(-30)`}>
            <Paper d={rough([[0, -30], [260, -60], [420, -50], [430, 50], [260, 60], [0, 40]], 571, 1.4)} fill="#9c6f78" edge={0.14} />
            <Paper d={smooth([[-110, -20], [-40, -44], [10, -30], [14, 30], [-60, 40], [-120, 14]])} fill={C.skin} edge={0.16} />
            <Paper d={smooth([[-170, -14], [-110, -26], [-100, -6], [-160, 4]])} fill={C.skin} edge={0.16} />
          </g>
        ) : null}
      </Layer>
      {/* rummet mørkner, når skærmen slukkes */}
      <rect width={1080} height={1920} fill="#05070c" opacity={off * 0.45} />
    </svg>
  );
};
