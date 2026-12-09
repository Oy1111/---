import React from "react";
import { C, PaperDefs, Paper, Layer, rough, rect, lin, ease, easeOut, wob, rng, smooth, mix, hexMix } from "../lib/paper";
import { MotherBack, KidBack, Moon, Lamp } from "../lib/figures";
import { atL, moonAt, SceneProps } from "../timeline";
import { Stars } from "./S01Facade";

/** Moren ved vinduet. Lampen går ud på "ende", hun bliver til papirflager på "væk",
 *  hendes skygge får horn på "Djævlen", gemmer sig på "skjult," og gløder rødt på "hævnen,". */
export const S11Vindue: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const k = lin(now, t0, t1);
  const ende = atL("ende", 29), vaek = atL("væk", 29), dj = atL("Djævlen", 30), skj = atL("skjult,", 30), hv = atL("hævnen,", 30);
  const lampOff = lin(now, ende, ende + 0.12);
  const flick = now > ende - 0.2 && now < ende ? (Math.sin(now * 90) > 0 ? 1 : 0.3) : 1;
  const fade = easeOut(lin(now, vaek - 0.25, vaek + 0.45));
  const horns = easeOut(lin(now, dj - 0.08, dj + 0.35));
  const hide = ease(lin(now, skj - 0.15, skj + 0.4));
  const red = lin(now, hv - 0.1, hv + 0.5);
  const pulse = red * (0.75 + 0.25 * Math.sin(now * 14));
  const cam = { x: wob(t, 0.07, 6) - ease(k) * 40, y: wob(t, 0.05, 5) - ease(k) * 60, z: 1.0 + ease(k) * 0.22 };
  const m = moonAt(now);
  const r = rng(1101);
  const wall = hexMix(C.blue1, "#2a0d12", red * 0.8);
  // skyggen på væggen: fra moren (lampen bag hende kaster den op ad væggen)
  const shX = 300 + hide * 520, shO = (1 - fade * 0.2) * (0.55 + horns * 0.35);
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <rect width={1080} height={1920} fill={C.night} />
      {/* nattehimmel i vinduet */}
      <Layer depth={0.05} cam={cam} sh={1}>
        <rect x={0} y={0} width={1080} height={1300} fill={hexMix(C.night2, "#1d0a10", red * 0.6)} />
        <Stars now={now} seed={1102} n={30} h={1100} o={1 - red * 0.6} />
        <Moon x={m.x - 140} y={m.y + 120} r={90} />
        {/* bybyggeri i det fjerne */}
        {Array.from({ length: 9 }).map((_, i) => (
          <Paper key={i} d={rough(rect(i * 130 - 20, 980 - r() * 220, 120, 600), 1110 + i, 1.4)} fill={C.blue2} edge={0.1} />
        ))}
      </Layer>
      {/* væggen med vindueshul */}
      <Layer depth={0.3} cam={cam} sh={3}>
        <path d={`M-200 -200 H1280 V2200 H-200Z M180 380 V1260 H900 V380Z`} fill={wall} fillRule="evenodd" />
        <Paper d={rough(rect(160, 360, 760, 30), 1120, 1.2)} fill={C.cream2} edge={0.2} />
        <Paper d={rough(rect(140, 1250, 800, 46), 1121, 1.2)} fill={C.cream2} edge={0.2} />
        <rect x={528} y={380} width={24} height={880} fill={C.cream2} />
        <rect x={180} y={808} width={720} height={20} fill={C.cream2} />
        {/* gardiner */}
        <Paper d={smooth([[120, 340], [250, 340], [230 + wob(t, 0.3, 10), 900], [270, 1300], [110, 1300]])} fill={C.blue3} edge={0.15} />
        <Paper d={smooth([[830, 340], [960, 340], [970, 1300], [810, 1300], [850 + wob(t, 0.3, 10, 1), 900]])} fill={C.blue3} edge={0.15} />
        {/* skyggen på væggen (horn vokser) */}
        <g transform={`translate(${shX} 1560) scale(${1.5 + red * 0.3})`} opacity={shO}>
          <path d={smooth([[-62, -250], [-150, -210], [-182, -80], [-190, 200], [190, 200], [182, -80], [150, -210], [62, -250]])} fill="#05070c" />
          <circle cx={0} cy={-330} r={80} fill="#05070c" />
          {horns > 0.01 ? <g opacity={horns}><path d={`M-50 -380 Q -90 ${-430 - horns * 60} ${-60 - horns * 40} ${-460 - horns * 110} Q -50 -420 -20 -400Z`} fill="#05070c" />
          <path d={`M50 -380 Q 90 ${-430 - horns * 60} ${60 + horns * 40} ${-460 - horns * 110} Q 50 -420 20 -400Z`} fill="#05070c" /></g> : null}
          {/* øjne gløder */}
          <circle cx={-26} cy={-330} r={9} fill={C.red} opacity={horns * (0.4 + pulse)} />
          <circle cx={26} cy={-330} r={9} fill={C.red} opacity={horns * (0.4 + pulse)} />
        </g>
        <ellipse cx={shX} cy={1300} rx={500} ry={520} fill="url(#glowRed)" opacity={pulse * 0.9} style={{ mixBlendMode: "screen" }} />
      </Layer>
      {/* gulv med sovende børn */}
      <Layer depth={0.55} cam={cam} sh={3}>
        <Paper d={rough(rect(-100, 1580, 1280, 500), 1130, 2, 40)} fill={C.blue2} edge={0.1} />
        <Paper d={rough([[600, 1640], [1040, 1640], [1060, 1760], [580, 1760]], 1131, 1.4)} fill={C.cream2} edge={0.2} />
        <KidBack x={720} y={1700} s={0.6} hood opacity={0.95} />
        <KidBack x={900} y={1700} s={0.55} hair="#3a2420" opacity={0.95} />
        <Paper d={smooth([[620, 1700], [1040, 1690], [1050, 1760], [600, 1770]])} fill="#5f7fa8" edge={0.2} />
        <Lamp x={140} y={1560} s={0.8} on={(1 - lampOff) * flick} />
      </Layer>
      {/* moren bagfra, opløses i papirflager */}
      <Layer depth={0.8} cam={cam} sh={4}>
        <g transform={`translate(${mix(420, 380, k)} 0)`}>
          <MotherBack x={0} y={1640} s={1.05} fade={fade} />
        </g>
        {fade > 0
          ? Array.from({ length: 40 }).map((_, i) => {
              const rr = rng(1140 + i);
              const sx = mix(420, 380, k) + (rr() - 0.5) * 360, sy = 1200 + rr() * 900;
              const d = fade * (1 + rr());
              const x = sx + d * (120 + rr() * 220), y = sy - d * (260 + rr() * 360);
              const s = 10 + rr() * 20;
              return (
                <path key={i} d={rough(rect(-s / 2, -s / 3, s, s * 0.66), 1150 + i, 0.8, 6)} fill={rr() > 0.5 ? C.cream : "#7d6a8a"} transform={`translate(${x} ${y}) rotate(${d * 400 * (rr() - 0.5)})`} opacity={Math.min(1, fade * 3) * (1 - lin(fade, 0.7, 1) * 0.6)} />
              );
            })
          : null}
      </Layer>
      <rect width={1080} height={1920} fill="#000" opacity={lampOff * 0.25} />
    </svg>
  );
};
