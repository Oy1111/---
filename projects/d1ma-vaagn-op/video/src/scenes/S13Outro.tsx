import React from "react";
import { C, PaperDefs, Paper, Layer, rough, rect, lin, ease, easeOut, backOut, wob, mix } from "../lib/paper";
import { Moon } from "../lib/figures";
import { SceneProps } from "../timeline";
import { Block } from "./S01Facade";

const Strip: React.FC<{ y: number; k: number; icon: string; big: string; small: string; seed: number; tilt: number }> = ({ y, k, icon, big, small, seed, tilt }) => (
  <g transform={`translate(${mix(-700, 540, backOut(k))} ${y}) rotate(${tilt})`} opacity={k > 0 ? 1 : 0}>
    <g filter="url(#sh3)">
      <Paper d={rough(rect(-400, -62, 800, 124), seed, 2, 20)} fill={C.cream} edge={0.2} />
    </g>
    <text x={-330} y={26} textAnchor="middle" fontFamily="Anton" fontSize={70} fill={C.red}>{icon}</text>
    <text x={-260} y={26} fontFamily="Anton" fontSize={76} fill={C.night}>{big}</text>
    <text x={-260 + big.length * 40 + 30} y={22} fontFamily="Playfair Display" fontStyle="italic" fontSize={46} fill={C.blue2}>{small}</text>
  </g>
);

/** Outro: morgen over blokken; titlen klippet i papir, derefter LIKE/FØLG/SKRIV. */
export const S13Outro: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const k = lin(now, t0, t1);
  const cam = { x: wob(t, 0.08, 5), y: wob(t, 0.06, 4) + ease(k) * 30, z: 1.05 - ease(k) * 0.05 };
  const title = backOut(lin(now, t0 + 0.05, t0 + 0.55));
  const name = backOut(lin(now, t0 + 0.3, t0 + 0.8));
  const s = (i: number) => lin(now, t0 + 0.9 + i * 0.35, t0 + 1.4 + i * 0.35);
  const wish = easeOut(lin(now, t0 + 2.0, t0 + 2.5));
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <rect width={1080} height={1920} fill={C.morning2} />
      <Layer depth={0.05} cam={cam} sh={1}>
        <rect x={-100} y={-100} width={1280} height={2200} fill={C.morning2} />
        <Moon x={760} y={1000} r={170} sun={1} />
      </Layer>
      <Layer depth={0.3} cam={cam} sh={3}>
        <Block x={60} y={1180} w={560} h={900} cols={4} rows={5} fill="#c98a5e" win="#7b4a36" seed={1301} lit={[[1, 1, 1], [2, 3, 1]]} />
        <Block x={640} y={1360} w={460} h={720} cols={3} rows={4} fill="#b06a4a" win="#6b3a2a" seed={1302} lit={[[0, 2, 1]]} />
      </Layer>
      <Layer depth={0.5} cam={cam} sh={4}>
        <g transform={`translate(540 420) scale(${title}) rotate(-3)`}>
          <Paper d={rough(rect(-460, -140, 920, 280), 1310, 3, 24)} fill={C.night} edge={0.15} />
          <text x={0} y={70} textAnchor="middle" fontFamily="Anton" fontSize={220} fill={C.cream} letterSpacing={8}>VÅGN OP</text>
        </g>
        <g transform={`translate(540 640) scale(${name}) rotate(2)`}>
          <Paper d={rough(rect(-170, -64, 340, 128), 1311, 2, 16)} fill={C.red} edge={0.2} />
          <text x={0} y={40} textAnchor="middle" fontFamily="Anton" fontSize={110} fill={C.cream} letterSpacing={10}>D1MA</text>
        </g>
      </Layer>
      <Layer depth={0.75} cam={cam} sh={4}>
        <Strip y={860} k={s(0)} icon="♥" big="LIKE" small="hvis den ramte" seed={1320} tilt={-2} />
        <Strip y={1010} k={s(1)} icon="✓" big="FØLG" small="for mere" seed={1321} tilt={1.5} />
        <Strip y={1160} k={s(2)} icon="✎" big="SKRIV" small="hvad du synes" seed={1322} tilt={-1} />
        <g opacity={wish}><Paper d={rough(rect(250, 1250, 580, 76), 1330, 2, 14)} fill={C.night} edge={0.2} /></g>
        <text x={540} y={1302} textAnchor="middle" fontFamily="Playfair Display" fontStyle="italic" fontSize={48} fill={C.cream} opacity={wish}>og ønsk det næste nummer</text>
      </Layer>
    </svg>
  );
};
