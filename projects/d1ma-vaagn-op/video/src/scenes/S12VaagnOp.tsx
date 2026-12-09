import React from "react";
import { C, PaperDefs, Paper, Layer, rough, lin, ease, easeOut, backOut, wob, rng, mix, hexMix } from "../lib/paper";
import { D1maFront, Moon } from "../lib/figures";
import { at, SceneProps } from "../timeline";

/** VÅGN OP: natte-arket rives op fra midten, morgensolen bag, D1MA træder igennem. */
export const S12VaagnOp: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const V = at("Vågn");
  const tear = easeOut(lin(now, V - 0.1, V + 1.0));
  const sun = ease(lin(now, V + 0.1, V + 0.9));
  const step = backOut(lin(now, V + 0.35, V + 1.3));
  const shake = (1 - lin(now, V, V + 0.4)) * (now > V ? 14 : 0);
  const cam = { x: wob(t, 3, shake) , y: wob(t, 2.5, shake, 1) , z: 1.12 - ease(lin(now, t0, t1)) * 0.1 };
  const r = rng(1201);
  // revnens form: zigzag gennem midten
  const edge = (side: number): [number, number][] => {
    const pts: [number, number][] = [];
    const rr = rng(1210);
    for (let y = -200; y <= 2120; y += 80) pts.push([540 + (rr() - 0.5) * 90 + side * tear * 640, y]);
    return pts;
  };
  const left = [[-300, -200] as [number, number], ...edge(-1), [-300, 2120] as [number, number]];
  const right = [[1380, -200] as [number, number], ...edge(1), [1380, 2120] as [number, number]];
  const burn = lin(now, V + 0.2, V + 1.4);
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      {/* morgen bag arket */}
      <Layer depth={0.05} cam={cam} sh={1}>
        <rect x={-100} y={-100} width={1280} height={2120} fill={hexMix(C.morning1, C.morning2, sun)} />
        {Array.from({ length: 14 }).map((_, i) => {
          const a = (i / 14) * Math.PI * 2 + t * 0.15;
          return <path key={i} d={`M540 820 L${540 + Math.cos(a) * 1600} ${820 + Math.sin(a) * 1600} L${540 + Math.cos(a + 0.12) * 1600} ${820 + Math.sin(a + 0.12) * 1600}Z`} fill="#fff4d6" opacity={0.25 * sun} />;
        })}
        <Moon x={540} y={820 - sun * 60} r={150 + sun * 40} sun={sun} />
        {/* bølger af papirbakker */}
        {[0, 1, 2].map((i) => (
          <Paper key={i} d={rough([[-100, 1250 + i * 120], [300, 1180 + i * 120], [700, 1230 + i * 120], [1180, 1170 + i * 120], [1180, 2100], [-100, 2100]], 1220 + i, 3, 40)} fill={hexMix(C.morning1, "#b85a3a", 0.3 + i * 0.25)} edge={0.15} />
        ))}
      </Layer>
      <Layer depth={0.6} cam={cam} sh={4}>
        <g transform={`translate(0 ${mix(320, 0, step)})`} opacity={Math.min(1, step * 2)}>
          <D1maFront x={540} y={1900} s={1.0} full glint={0.6 + sun * 0.4} breathe={Math.sin(t * 3) * 0.5 + 0.5} />
        </g>
      </Layer>
      {/* nattens ark der rives op */}
      <Layer depth={0.9} cam={cam} sh={4}>
        {[left, right].map((pts, i) => (
          <g key={i}>
            <path d={rough(pts, 1230 + i, 2, 20)} fill={C.night2} />
            <path d={rough(pts.slice(1, -1), 1230 + i, 2, 20, false)} stroke={C.cream} strokeWidth={10} fill="none" opacity={0.85} />
            {/* brændende kant (djævlens skygge brænder væk) */}
            <path d={rough(pts.slice(1, -1), 1240 + i, 4, 20, false)} stroke={C.red} strokeWidth={18} fill="none" opacity={(1 - burn) * Math.min(1, tear * 3) * 0.8} />
          </g>
        ))}
        {/* gløder der flyver */}
        {Array.from({ length: 30 }).map((_, i) => {
          const x = 540 + (r() - 0.5) * 1100 * tear, y = 1920 - r() * 1920 - burn * 400 * (0.5 + r());
          return <circle key={i} cx={x} cy={y} r={3 + r() * 6} fill={r() > 0.5 ? C.lamp : C.red} opacity={tear * (1 - burn) * 0.9} />;
        })}
      </Layer>
      <rect width={1080} height={1920} fill="#fff" opacity={(1 - lin(now, V, V + 0.25)) * (now > V ? 0.7 : 0)} />
    </svg>
  );
};
