import React from "react";
import { C, PaperDefs, Paper, Layer, Glow, rough, rect, circle, lin, ease, wob, rng, smooth, clamp } from "../lib/paper";
import { D1maBack, SilWoman, SilMan, Moon } from "../lib/figures";
import { at, moonAt, SceneProps } from "../timeline";

/** Stjerner som små udklippede papirstjerner. */
export const Stars: React.FC<{ now: number; seed?: number; n?: number; h?: number; o?: number }> = ({ now, seed = 5, n = 40, h = 900, o = 1 }) => {
  const r = rng(seed);
  return (
    <g opacity={o}>
      {Array.from({ length: n }).map((_, i) => {
        const x = r() * 1080, y = r() * h, s = 3 + r() * 6, ph = r() * 6;
        const tw = 0.55 + 0.45 * Math.sin(now * (1 + r() * 2) + ph);
        return <path key={i} d={`M${x} ${y - s * 2}L${x + s * 0.5} ${y - s * 0.5}L${x + s * 2} ${y}L${x + s * 0.5} ${y + s * 0.5}L${x} ${y + s * 2}L${x - s * 0.5} ${y + s * 0.5}L${x - s * 2} ${y}L${x - s * 0.5} ${y - s * 0.5}Z`} fill={C.cream} opacity={tw * 0.8} />;
      })}
    </g>
  );
};

/** Boligblok med vinduesgitter. lit: liste af [kol, række, styrke]. */
export const Block: React.FC<{ x: number; y: number; w: number; h: number; cols: number; rows: number; fill: string; win: string; lit?: [number, number, number][]; seed: number; skip?: [number, number][]; balcony?: boolean }> = ({ x, y, w, h, cols, rows, fill, win, lit = [], seed, skip = [], balcony }) => {
  const mx = w * 0.09, my = 60;
  const cw = (w - mx * 2) / cols, ch = Math.min(170, (h - my) / rows);
  const r = rng(seed);
  return (
    <g>
      <Paper d={rough(rect(x, y, w, h), seed, 2, 24)} fill={fill} edge={0.12} />
      {/* tagkant */}
      <Paper d={rough(rect(x - 14, y - 16, w + 28, 26), seed + 1, 1.4)} fill={C.blue1} />
      {Array.from({ length: rows }).map((_, ry) =>
        Array.from({ length: cols }).map((_, cx) => {
          if (skip.some(([a, b]) => a === cx && b === ry)) return null;
          const wx = x + mx + cx * cw + cw * 0.18, wy = y + my + ry * ch + ch * 0.12;
          const ww = cw * 0.64, wh = ch * 0.62;
          const l = lit.find(([a, b]) => a === cx && b === ry);
          const curtain = r() > 0.5;
          return (
            <g key={cx + "-" + ry}>
              <Paper d={rough(rect(wx - 6, wy - 6, ww + 12, wh + 12), seed * 7 + cx * 13 + ry, 1, 14)} fill={C.cream2} edge={0} opacity={0.5} />
              <Paper d={rough(rect(wx, wy, ww, wh), seed * 11 + cx * 17 + ry, 1, 14)} fill={l ? C.lamp : win} edge={0} opacity={l ? 0.35 + 0.65 * l[2] : 1} />
              {l ? <Glow x={wx + ww / 2} y={wy + wh / 2} r={ww * 1.1} o={0.5 * l[2]} /> : null}
              {curtain && !l ? <path d={rough([[wx, wy], [wx + ww * 0.3, wy], [wx + ww * 0.18, wy + wh], [wx, wy + wh]], seed + cx + ry * 3, 1)} fill={C.blue1} opacity={0.6} /> : null}
              {balcony && ry > 0 ? <Paper d={rough(rect(wx - 16, wy + wh + 2, ww + 32, 34), seed + 50 + cx * 3 + ry, 1.2)} fill={C.blue1} /> : null}
            </g>
          );
        }),
      )}
    </g>
  );
};

export const S01Facade: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const k = lin(now, t0, t1);
  const cam = { x: wob(t, 0.07, 10), y: ease(k) * 170 + wob(t, 0.05, 6), z: 1 + ease(k) * 0.34 };
  // ord-hændelser i vinduet
  const pak = lin(now, at("pakke"), at("pakke") + 0.5);
  const skr = lin(now, at("skride"), at("skride") + 0.4);
  const hvad = lin(now, at("snakker"), at("snakker") + 0.3);
  const fiks = lin(now, at("fiks'"), at("fiks'") + 0.4);
  const her = lin(now, at("her"), at("her") + 0.4);
  const argue = Math.sin(t * 9) * 0.5 + 0.5;
  const moon = moonAt(now);
  const WX = 410, WY = 1120, WW = 260, WH = 230; // det oplyste vindue
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <defs>
        <linearGradient id="sky1" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={C.night} />
          <stop offset="0.6" stopColor={C.night2} />
          <stop offset="1" stopColor={C.blue1} />
        </linearGradient>
        <clipPath id="win1"><rect x={WX} y={WY} width={WW} height={WH} /></clipPath>
      </defs>
      <rect width={1080} height={1920} fill="url(#sky1)" />
      <Layer depth={0} cam={cam} sh={0}>
        <Stars now={now} n={46} h={1000} />
        <Moon x={moon.x} y={moon.y} r={64} />
      </Layer>
      {/* fjerne blokke */}
      <Layer depth={0.12} cam={cam} sh={1}>
        <Block x={-60} y={900} w={300} h={1100} cols={3} rows={8} fill={C.blue1} win={C.night2} seed={11} lit={[[1, 2, 0.5], [2, 5, 0.3]]} />
        <Block x={840} y={860} w={320} h={1100} cols={3} rows={8} fill={C.blue1} win={C.night2} seed={12} lit={[[0, 1, 0.4], [1, 4, 0.6]]} />
      </Layer>
      {/* hovedblokken */}
      <Layer depth={0.4} cam={cam} sh={3}>
        <Block x={150} y={760} w={780} h={1300} cols={4} rows={7} fill={C.blue2} win={C.blue1} seed={21} balcony skip={[[1, 2], [2, 2]]} lit={[[3, 0, 0.35], [0, 4, 0.25]]} />
        {/* det store oplyste vindue med skyggeteater */}
        <Paper d={rough(rect(WX - 14, WY - 14, WW + 28, WH + 28), 301, 1.2)} fill={C.cream2} edge={0.3} />
        <g clipPath="url(#win1)">
          <rect x={WX} y={WY} width={WW} height={WH} fill={C.lampHot} />
          <rect x={WX} y={WY} width={WW} height={WH} fill={C.lamp} opacity={0.6 + 0.1 * Math.sin(t * 13)} />
          <g transform={`translate(${WX + WW / 2} ${WY + WH + 6}) scale(0.5)`}>
            <SilWoman x={-130 - skr * 20} y={0} rot={-pak * 6 + skr * 4} />
            <SilMan x={140 + skr * 50 - fiks * 30} y={0} flip arm={Math.max(hvad, fiks) + argue * 0.15} rot={skr * 6} />
          </g>
          {/* kuffert flyver på "pakke" */}
          {pak > 0 ? (
            <g transform={`translate(${WX + 60 + pak * 150} ${WY + 150 - Math.sin(pak * Math.PI) * 70}) rotate(${pak * 120})`}>
              <rect x={-22} y={-15} width={44} height={30} rx={4} fill="#000" />
            </g>
          ) : null}
          {/* gardin-halvdele (gennemsigtigt papir) */}
          <path d={rough([[WX, WY], [WX + 70, WY], [WX + 50, WY + WH], [WX, WY + WH]], 302, 1)} fill={C.cream} opacity={0.35} />
          <path d={rough([[WX + WW, WY], [WX + WW - 64, WY], [WX + WW - 48, WY + WH], [WX + WW, WY + WH]], 303, 1)} fill={C.cream} opacity={0.35} />
        </g>
        <path d={`M${WX + WW / 2} ${WY} L${WX + WW / 2} ${WY + WH} M${WX} ${WY + WH * 0.42} L${WX + WW} ${WY + WH * 0.42}`} stroke={C.cream2} strokeWidth={8} />
        <Glow x={WX + WW / 2} y={WY + WH / 2} r={340} o={0.75 + 0.1 * Math.sin(t * 11)} sy={0.9} />
        {/* altan under vinduet */}
        <Paper d={rough(rect(WX - 40, WY + WH + 14, WW + 80, 54), 304, 1.4)} fill={C.blue1} />
        {Array.from({ length: 9 }).map((_, i) => (
          <rect key={i} x={WX - 30 + i * 41} y={WY + WH + 22} width={6} height={40} fill={C.night2} />
        ))}
      </Layer>
      {/* gade + forgrund */}
      <Layer depth={0.75} cam={cam} sh={3}>
        <Paper d={rough([[-100, 1730], [1180, 1700], [1180, 2100], [-100, 2100]], 401, 3, 30)} fill={C.night2} edge={0.12} />
        {/* lygtepæl */}
        <rect x={110} y={1180} width={14} height={560} fill={C.black2} />
        <Paper d={rough([[86, 1170], [150, 1170], [140, 1196], [96, 1196]], 402, 1)} fill={C.black2} />
        <Glow x={118} y={1210} r={300} o={0.85} />
        <ellipse cx={118} cy={1735} rx={190} ry={36} fill={C.lamp} opacity={0.18} style={{ mixBlendMode: "screen" }} />
        {/* buske */}
        <Paper d={smooth([[-40, 1760], [30, 1650], [120, 1640], [200, 1700], [260, 1690], [320, 1760], [300, 1820], [-40, 1830]])} fill={C.blue1} edge={0.18} />
        <Paper d={smooth([[880, 1740], [940, 1660], [1030, 1650], [1110, 1720], [1120, 1820], [860, 1820]])} fill={C.blue1} edge={0.18} />
      </Layer>
      {/* D1MA bagfra på gaden, kigger op */}
      <Layer depth={1} cam={cam} sh={4}>
        <D1maBack x={800} y={1600 - her * 6} s={0.38} look={clamp(-0.6 + k * 0.6)} />
        <ellipse cx={800} cy={1784} rx={124} ry={20} fill="#000" opacity={0.4} />
      </Layer>
      {/* blæst: forgrunds-blade der driver */}
      <Layer depth={1.2} cam={cam} sh={2}>
        {Array.from({ length: 6 }).map((_, i) => {
          const r = rng(70 + i);
          const x = ((r() * 1300 + t * (40 + r() * 50)) % 1300) - 100;
          const y = 1500 + r() * 400 + Math.sin(t * 2 + i) * 20;
          return <Paper key={i} d={rough(circle(x, y, 14, 7, 10), 80 + i, 1)} fill={C.blue2} style={{ transform: `rotate(${t * 60 + i * 40}deg)`, transformOrigin: `${x}px ${y}px` }} />;
        })}
      </Layer>
    </svg>
  );
};
