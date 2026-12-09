import React from "react";
import { C, PaperDefs, Paper, Layer, Glow, rough, rect, circle, lin, ease, easeOut, easeIn, backOut, wob, rng, smooth } from "../lib/paper";
import { at, SceneProps } from "../timeline";

/** Én papirdukke (forfra), bredde ~200. kind: man/woman/kid */
const Doll: React.FC<{ x: number; y: number; kind: "man" | "woman" | "kid"; fill?: string; glow?: number }> = ({ x, y, kind, fill = C.cream, glow = 0 }) => {
  const s = kind === "kid" ? 0.7 : 1;
  const head = kind === "woman" ? smooth([[-36, -300], [-34, -350], [0, -372], [34, -350], [36, -300], [44, -286], [0, -270], [-44, -286]]) : smooth(circle(0, -320, 40, 44, 12));
  const body = kind === "woman"
    ? [[-50, -268], [50, -268], [70, -200], [100, -170], [100, -150], [70, -160], [110, 0], [20, 0], [10, 140], [-10, 140], [-20, 0], [-110, 0], [-70, -160], [-100, -150], [-100, -170], [-70, -200]]
    : [[-50, -272], [50, -272], [80, -210], [100, -170], [100, -150], [70, -160], [64, 0], [56, 140], [12, 140], [0, 20], [-12, 140], [-56, 140], [-64, 0], [-70, -160], [-100, -150], [-100, -170], [-80, -210]];
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      {glow > 0 ? <ellipse cx={0} cy={-120} rx={160} ry={260} fill="url(#glowLamp)" opacity={glow} style={{ mixBlendMode: "screen" }} /> : null}
      <Paper d={rough(body as [number, number][], 1000 + (kind === "man" ? 1 : kind === "woman" ? 2 : 3), 1.2, 12)} fill={fill} edge={0.3} />
      <Paper d={head} fill={fill} edge={0.3} />
      {kind === "woman" ? <circle cx={0} cy={-380} r={20} fill={fill} /> : null}
      {/* hænder rækker ud til siderne og holder i hinanden */}
      <path d="M-100 -160 L-110 -160 M100 -160 L110 -160" stroke={fill} strokeWidth={18} />
    </g>
  );
};

/** Labyrint (rekursiv backtracker), deterministisk. Returnerer vægsegmenter. */
const maze = (cols: number, rows: number, seed: number) => {
  const r = rng(seed);
  const vis = Array.from({ length: rows }, () => Array(cols).fill(false));
  const right = Array.from({ length: rows }, () => Array(cols).fill(true));
  const down = Array.from({ length: rows }, () => Array(cols).fill(true));
  const st: [number, number][] = [[Math.floor(cols / 2), Math.floor(rows / 2)]];
  vis[st[0][1]][st[0][0]] = true;
  while (st.length) {
    const [x, y] = st[st.length - 1];
    const nb: [number, number, number][] = [];
    if (x > 0 && !vis[y][x - 1]) nb.push([x - 1, y, 0]);
    if (x < cols - 1 && !vis[y][x + 1]) nb.push([x + 1, y, 1]);
    if (y > 0 && !vis[y - 1][x]) nb.push([x, y - 1, 2]);
    if (y < rows - 1 && !vis[y + 1][x]) nb.push([x, y + 1, 3]);
    if (!nb.length) { st.pop(); continue; }
    const [nx, ny, d] = nb[Math.floor(r() * nb.length)];
    if (d === 0) right[y][x - 1] = false;
    if (d === 1) right[y][x] = false;
    if (d === 2) down[y - 1][x] = false;
    if (d === 3) down[y][x] = false;
    vis[ny][nx] = true;
    st.push([nx, ny]);
  }
  return { right, down };
};
const MZ = maze(9, 13, 77);

export const S06Labyrint: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const SW = at("udveje") - 0.55; // skift fra dukker til labyrint
  const phaseB = now >= SW;
  // --- fase A: papirdukkekæden ---
  const tear = easeIn(lin(now, at("far") - 0.05, at("far") + 0.8));
  const kids = lin(now, at("børn,") - 0.1, at("børn,") + 0.25);
  const camA = { x: wob(t, 0.1, 8), y: wob(t, 0.07, 6), z: 1.02 + lin(now, t0, SW) * 0.08 };
  // --- fase B: labyrint set fra oven ---
  const kb = lin(now, SW, t1);
  const pull = ease(lin(now, SW, SW + 1.4));
  const camB = { x: wob(t, 0.06, 6), y: wob(t, 0.05, 6), z: 2.1 - pull * 1.08 + kb * 0.05 };
  const close = easeOut(lin(now, at("udveje") - 0.05, at("udveje") + 0.35));
  const dad = lin(now, at("dig,") - 0.4, at("dig,") + 1.2);
  const bill = backOut(lin(now, at("huslejen\"") - 0.25, at("huslejen\"") + 0.2));
  const stamp = lin(now, at("huslejen\"") + 0.15, at("huslejen\"") + 0.25);
  const cell = 104, MX = 540 - (9 * cell) / 2, MY = 1180 - (13 * cell) / 2;
  if (!phaseB) {
    return (
      <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
        <PaperDefs />
        <rect width={1080} height={1920} fill={C.blue1} />
        <Layer depth={0.1} cam={camA} sh={0}>
          {Array.from({ length: 12 }).map((_, i) => <path key={i} d={rough(rect(i * 96 + 10, 600, 30, 1400), 1100 + i, 0.6, 40)} fill={C.blue2} opacity={0.6} />)}
          <Glow x={540} y={1150} r={700} o={0.4} />
        </Layer>
        <Layer depth={0.5} cam={camA} sh={3}>
          {/* snor kæden hænger i */}
          <path d={`M-20 830 Q 540 ${860 + Math.sin(t * 1.3) * 10} 1100 830`} stroke={C.cream2} strokeWidth={4} fill="none" />
          {/* faren rives af og falder */}
          <g transform={`translate(${-tear * 160} ${tear * tear * 900}) rotate(${-tear * 50} 210 1200)`} opacity={1 - lin(tear, 0.8, 1)}>
            <Doll x={210} y={1300} kind="man" />
          </g>
          {/* revet kant */}
          <path d={rough([[310, 1120], [322, 1180], [306, 1240]], 1201, 6, 10, false)} stroke={C.cream2} strokeWidth={tear > 0 ? 6 : 0} fill="none" />
          <Doll x={420} y={1300} kind="woman" />
          <Doll x={600} y={1300} kind="kid" glow={kids * 0.9} />
          <Doll x={740} y={1300} kind="kid" glow={kids * 0.9} />
          {/* folde-linjer */}
          {[315, 510, 670].map((x, i) => <path key={i} d={`M${x} 1000 L${x} 1440`} stroke="#000" strokeOpacity={0.12} strokeWidth={3} strokeDasharray="10 8" />)}
        </Layer>
      </svg>
    );
  }
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <rect width={1080} height={1920} fill={C.night} />
      <Layer depth={0.2} cam={camB} sh={0}>
        <Paper d={rough(rect(MX - 40, MY - 40, 9 * cell + 80, 13 * cell + 80), 1300, 2, 30)} fill={C.blue2} edge={0.1} />
        {/* faren går væk udenfor labyrinten */}
        <g transform={`translate(${MX + 9 * cell + 120 + dad * 160} ${MY + 200 - dad * 260})`} opacity={dad > 0 ? 1 - lin(dad, 0.7, 1) : 0}>
          <circle cx={0} cy={0} r={22} fill={C.black2} />
          <ellipse cx={0} cy={6} rx={34} ry={20} fill={C.black2} opacity={0.6} />
        </g>
      </Layer>
      <Layer depth={0.35} cam={camB} sh={3}>
        {/* vægge (hævede papirstrimler) */}
        {MZ.right.map((row, y) => row.map((w, x) => (w ? <Paper key={"r" + x + "-" + y} d={rough(rect(MX + (x + 1) * cell - 7, MY + y * cell - 7, 14, cell + 14), 1400 + x * 31 + y, 0.8, 20)} fill={C.cream} edge={0.3} /> : null)))}
        {MZ.down.map((row, y) => row.map((w, x) => (w ? <Paper key={"d" + x + "-" + y} d={rough(rect(MX + x * cell - 7, MY + (y + 1) * cell - 7, cell + 14, 14), 1800 + x * 31 + y, 0.8, 20)} fill={C.cream} edge={0.3} /> : null)))}
        {/* ydre ramme med én udgang, der lukker */}
        <Paper d={rough(rect(MX - 7, MY - 7, 9 * cell + 14, 14), 2201, 0.8, 20)} fill={C.cream} edge={0.3} />
        <Paper d={rough(rect(MX - 7, MY - 7, 14, 13 * cell + 14), 2202, 0.8, 20)} fill={C.cream} edge={0.3} />
        <Paper d={rough(rect(MX + 9 * cell - 7, MY - 7, 14, 13 * cell + 14), 2203, 0.8, 20)} fill={C.cream} edge={0.3} />
        <Paper d={rough(rect(MX - 7, MY + 13 * cell - 7, 4 * cell, 14), 2204, 0.8, 20)} fill={C.cream} edge={0.3} />
        <Paper d={rough(rect(MX + 5 * cell - 7, MY + 13 * cell - 7, 4 * cell + 14, 14), 2205, 0.8, 20)} fill={C.cream} edge={0.3} />
        <Paper d={rough(rect(MX + 4 * cell - 7 - (1 - close) * cell, MY + 13 * cell - 7, cell + 14, 14), 2206, 0.8, 20)} fill={C.red} edge={0.3} />
        {/* familien i midten (oppefra): mor + to børn */}
        <g transform={`translate(${MX + 4.5 * cell} ${MY + 6.5 * cell})`}>
          <circle cx={-18} cy={0} r={22} fill="#1d1513" />
          <circle cx={-18} cy={-26} r={12} fill="#1d1513" />
          <circle cx={20} cy={-16} r={14} fill={C.black2} />
          <circle cx={22} cy={18} r={13} fill="#2a1d1a" />
          <ellipse cx={0} cy={0} rx={70} ry={70} fill="url(#glowLamp)" opacity={0.6} style={{ mixBlendMode: "screen" }} />
        </g>
      </Layer>
      {/* huslejeregningen falder ned over labyrinten */}
      {bill > 0 ? (
        <Layer depth={0.7} cam={camB} sh={4}>
          <g transform={`translate(540 1240) rotate(${-8 + (1 - bill) * 20}) scale(${2.2 - bill * 1.2})`} opacity={Math.min(1, bill * 3)}>
            <Paper d={rough(rect(-260, -320, 520, 640), 2300, 1.6)} fill={C.cream} edge={0.35} />
            <text x={-220} y={-240} fontFamily="Anton" fontSize={64} fill={C.black}>HUSLEJE</text>
            <rect x={-220} y={-222} width={440} height={6} fill={C.black} />
            {Array.from({ length: 6 }).map((_, i) => <rect key={i} x={-220} y={-190 + i * 34} width={300 - (i % 3) * 70} height={10} fill="#9b907c" />)}
            <text x={-220} y={110} fontFamily="Anton" fontSize={40} fill={C.black}>AT BETALE</text>
            <text x={220} y={180} textAnchor="end" fontFamily="Anton" fontSize={92} fill={C.black}>8.450 KR.</text>
            <g opacity={stamp} transform={`rotate(-16) scale(${1 + (1 - stamp) * 0.6})`}>
              <rect x={-200} y={210} width={400} height={84} fill="none" stroke={C.red} strokeWidth={8} />
              <text x={0} y={272} textAnchor="middle" fontFamily="Anton" fontSize={58} fill={C.red}>FORFALDEN</text>
            </g>
          </g>
        </Layer>
      ) : null}
    </svg>
  );
};
