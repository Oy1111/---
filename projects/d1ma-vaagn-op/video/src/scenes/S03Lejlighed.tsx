import React from "react";
import { C, PaperDefs, Paper, Layer, Glow, rough, rect, circle, lin, ease, wob, smooth, rng, clamp } from "../lib/paper";
import { MotherLying, KidBack, D1maFront, Moon } from "../lib/figures";
import { at, moonAt, SceneProps } from "../timeline";

/** Tårer: små papirdråber der falder fra (x,y). */
export const Tears: React.FC<{ x: number; y: number; now: number; t0: number; n?: number }> = ({ x, y, now, t0, n = 5 }) => (
  <g>
    {Array.from({ length: n }).map((_, i) => {
      const st = t0 + i * 0.32;
      const k = (now - st) / 0.9;
      if (k < 0 || k > 1) return null;
      const yy = y + k * k * 120;
      return <path key={i} d={`M${x + i * 3} ${yy - 14} Q ${x + 8 + i * 3} ${yy} ${x + i * 3} ${yy + 6} Q ${x - 8 + i * 3} ${yy} ${x + i * 3} ${yy - 14}Z`} fill="#bfe0ff" opacity={1 - k * 0.6} />;
    })}
  </g>
);

/** Vægtapet: lodrette striber i papir. */
const Stripes: React.FC<{ x: number; y: number; w: number; h: number; c: string; seed: number }> = ({ x, y, w, h, c, seed }) => (
  <g opacity={0.35}>
    {Array.from({ length: Math.floor(w / 46) }).map((_, i) => (
      <path key={i} d={rough(rect(x + i * 46 + 8, y, 14, h), seed + i, 0.8, 30)} fill={c} />
    ))}
  </g>
);

export const S03Lejlighed: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const k = lin(now, t0, t1);
  const pan = ease(clamp((now - (at("imens") - 0.5)) / (at("stuen") - at("imens") + 0.6)));
  const cam = { x: wob(t, 0.08, 6), y: wob(t, 0.06, 5), z: 1.0 + k * 0.06 };
  const WX = -pan * 760 + 40; // verdens-forskydning (panorering)
  const cry = lin(now, at("græder") - 0.05, at("græder") + 0.3);
  const tv = 0.65 + 0.25 * Math.sin(t * 17) * Math.sin(t * 5.3) + lin(now, at("stuen") - 0.05, at("stuen") + 0.1) * (1 - lin(now, at("stuen") + 0.15, at("stuen") + 0.6)) * 0.6;
  const moon = moonAt(now);
  const r = rng(9);
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <defs>
        <linearGradient id="bedwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={C.blue1} /><stop offset="1" stopColor={C.blue2} /></linearGradient>
        <linearGradient id="livwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1f3350" /><stop offset="1" stopColor={C.blue3} /></linearGradient>
      </defs>
      <rect width={1080} height={1920} fill={C.night} />
      <g transform={`translate(${WX} 0)`}>
        {/* bagvægge */}
        <Layer depth={0.1} cam={cam} sh={0}>
          <rect x={0} y={700} width={880} height={1000} fill="url(#bedwall)" />
          <Stripes x={0} y={700} w={880} h={1000} c={C.blue3} seed={600} />
          <rect x={880} y={700} width={300} height={1000} fill="#141f33" />
          <rect x={1180} y={700} width={900} height={1000} fill="url(#livwall)" />
          {/* soveværelsesvindue med månen */}
          <Paper d={rough(rect(120, 790, 260, 300), 611, 1)} fill={C.night} />
          <Moon x={250 + (moon.x - 820) * 0.2} y={880 + (moon.y - 300) * 0.25} r={34} />
          <path d={rough(rect(110, 780, 280, 320), 612, 1)} fill="none" stroke={C.cream2} strokeWidth={12} />
          <path d="M250 780 L250 1100" stroke={C.cream2} strokeWidth={8} />
          {/* billede på væggen i stuen: familiefoto */}
          <Paper d={rough(rect(1560, 820, 170, 130), 613, 1)} fill={C.cream2} edge={0.3} />
          <rect x={1574} y={834} width={142} height={102} fill={C.blue2} />
          {[0, 1, 2].map((i) => <circle key={i} cx={1610 + i * 36} cy={880} r={14} fill={C.cream} opacity={0.7} />)}
        </Layer>
        {/* gulve, loft, skillevægge (papirkasse-snit) */}
        <Layer depth={0.35} cam={cam} sh={3}>
          <Paper d={rough(rect(-60, 1690, 2200, 300), 621, 2, 30)} fill="#1a2438" edge={0.2} />
          {Array.from({ length: 22 }).map((_, i) => <path key={i} d={`M${-60 + i * 100} 1696 L${-60 + i * 100 + 6} 1990`} stroke="#000" strokeOpacity={0.2} strokeWidth={3} />)}
          <Paper d={rough(rect(-60, 640, 2200, 64), 622, 2, 30)} fill={C.night2} edge={0.2} />
          <Paper d={rough(rect(860, 700, 34, 1000), 623, 1.2)} fill={C.night2} edge={0.15} />
          <Paper d={rough(rect(1166, 700, 34, 1000), 624, 1.2)} fill={C.night2} edge={0.15} />
          {/* lysstribe fra stuedøren ind i gangen */}
          <path d={`M1166 1200 L1166 1690 L${1030} 1690 Z`} fill={C.lamp} opacity={0.12} />
        </Layer>
        {/* soveværelse: seng, natbord, lampe (dæmpet) */}
        <Layer depth={0.55} cam={cam} sh={3}>
          <Paper d={rough(rect(60, 1240, 70, 430), 631, 1.2)} fill="#5a3f3a" edge={0.2} />
          <Paper d={rough(rect(60, 1450, 720, 160), 632, 1.6)} fill="#4a3330" edge={0.15} />
          <Paper d={rough(rect(80, 1400, 680, 70), 633, 1.6)} fill={C.cream2} edge={0.2} />
          <Paper d={smooth([[110, 1410], [230, 1380], [280, 1412], [240, 1440], [120, 1442]])} fill={C.cream} edge={0.3} />
          <MotherLying x={360} y={1430} s={1.05} sob={cry} t={t} />
          <Tears x={190} y={1390} now={now} t0={at("græder")} n={6} />
          {/* natbord + lampe */}
          <Paper d={rough(rect(790 - 40, 1500, 90, 190), 634, 1)} fill="#3d2c2a" />
          <Paper d={rough([[760, 1440], [780, 1400], [840, 1400], [860, 1440]], 635, 1)} fill={C.lamp} opacity={0.5} />
          <rect x={806} y={1440} width={8} height={60} fill="#111" />
          <Glow x={810} y={1430} r={200} o={0.35} />
        </Layer>
        {/* gangen: den voksne D1MA ser på */}
        <Layer depth={0.6} cam={cam} sh={4}>
          <D1maFront x={1030} y={1440} s={0.42} full glint={0.25 + lin(now, at("børnene") - 0.1, at("børnene") + 0.3) * 0.6} breathe={Math.sin(t * 2.2)} />
          <ellipse cx={1030} cy={1645} rx={90} ry={14} fill="#000" opacity={0.5} />
        </Layer>
        {/* stuen: sofa, tv, børn */}
        <Layer depth={0.55} cam={cam} sh={3}>
          <Paper d={rough(rect(1240, 1380, 470, 200), 641, 1.6)} fill="#3e4f6e" edge={0.18} />
          <Paper d={rough(rect(1240, 1320, 470, 90), 642, 1.6)} fill="#4a5d80" edge={0.18} />
          {/* tv */}
          <Paper d={rough(rect(1830, 1420, 60, 270), 643, 1)} fill="#232a36" />
          <Paper d={rough(rect(1760, 1250, 260, 180), 644, 1)} fill="#0b0d12" />
          <rect x={1772} y={1262} width={236} height={156} fill="#8ec4ff" opacity={tv} />
          {/* tegnefilm-silhuet på tv */}
          <circle cx={1860 + Math.sin(t * 4) * 30} cy={1350} r={24} fill="#fff" opacity={0.6 * tv} />
          <Glow x={1880} y={1360} r={560} id="glowTV" o={tv} sy={0.8} />
          {/* legetøj på gulvet */}
          <Paper d={rough(rect(1300, 1640, 50, 50), 645, 1)} fill={C.red} />
          <Paper d={rough(circle(1420, 1664, 24, 24, 16), 646, 1)} fill={C.lamp} />
          {/* børnene (bagfra) */}
          <KidBack x={1560} y={1650} s={1.0} hood />
          <KidBack x={1700} y={1660} s={0.86} hair="#2a1d1a" />
          {/* tv-lyskant på børnene */}
          <ellipse cx={1640} cy={1520} rx={220} ry={150} fill="#9fd0ff" opacity={0.12 * tv} style={{ mixBlendMode: "screen" }} />
        </Layer>
        {/* forgrund: dørkarm-kant og støv */}
        <Layer depth={0.95} cam={cam} sh={4}>
          <Paper d={rough(rect(-200, 1760, 2400, 260), 651, 3, 40)} fill={C.night} edge={0.15} />
          {Array.from({ length: 24 }).map((_, i) => {
            const x = r() * 2000, y = 900 + r() * 700, ph = r() * 6;
            return <circle key={i} cx={x + Math.sin(t * 0.6 + ph) * 20} cy={y + Math.cos(t * 0.4 + ph) * 16} r={2 + r() * 2} fill={C.lampHot} opacity={0.25} />;
          })}
        </Layer>
      </g>
    </svg>
  );
};
