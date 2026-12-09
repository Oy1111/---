import React from "react";
import { C, PaperDefs, Paper, Layer, Glow, rough, rect, circle, lin, ease, easeOut, wob, smooth, mix } from "../lib/paper";
import { at, SceneProps } from "../timeline";

/** Dansk krone i papir (med hul i midten). */
const Coin: React.FC<{ x: number; y: number; r: number; spin?: number; seed: number }> = ({ x, y, r, spin = 0, seed }) => {
  const sx = Math.max(0.08, Math.abs(Math.cos(spin)));
  return (
    <g transform={`translate(${x} ${y}) scale(${sx} 1)`}>
      <Paper d={rough(circle(0, 0, r, r, 24), seed, 0.8, 8)} fill="#c9b27a" edge={0.4} />
      <circle cx={0} cy={0} r={r * 0.78} fill="none" stroke="#9d8550" strokeWidth={r * 0.06} />
      <circle cx={0} cy={0} r={r * 0.22} fill={C.night2} />
      {Array.from({ length: 8 }).map((_, i) => {
        const a = (i / 8) * Math.PI * 2;
        return <path key={i} d={`M${Math.cos(a) * r * 0.36} ${Math.sin(a) * r * 0.36} L${Math.cos(a + 0.2) * r * 0.62} ${Math.sin(a + 0.2) * r * 0.62}`} stroke="#9d8550" strokeWidth={r * 0.05} />;
      })}
    </g>
  );
};

export const S07Mad: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const k = lin(now, t0, t1);
  const cam = { x: wob(t, 0.1, 8) + k * 40, y: wob(t, 0.08, 6), z: 1.05 + k * 0.1 };
  const big = easeOut(lin(now, at("krone") - 0.1, at("krone") + 0.25));
  const sweep = ease(lin(now, at("opkrævet") - 0.15, at("opkrævet") + 0.45));
  const SW = at("Dage,") - 0.2;
  const phaseB = now >= SW;
  const door = easeOut(lin(now, SW, SW + 0.6));
  const foodOff = lin(now, at("mad") + 0.05, at("mad") + 0.12) * (1 - lin(now, at("mad") + 0.16, at("mad") + 0.2)) + lin(now, at("mad") + 0.28, at("mad") + 0.4);
  const fl = 1 - Math.min(1, foodOff);
  if (!phaseB) {
    return (
      <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
        <PaperDefs />
        <rect width={1080} height={1920} fill={C.blue1} />
        <Layer depth={0.1} cam={cam} sh={0}>
          <Glow x={540} y={1100} r={700} o={0.45} />
          {Array.from({ length: 9 }).map((_, i) => <Paper key={i} d={rough(rect(i * 124 - 10, 760, 116, 116), 2400 + i, 1)} fill={C.blue3} edge={0.1} opacity={0.6} />)}
        </Layer>
        <Layer depth={0.4} cam={cam} sh={3}>
          <Paper d={rough([[-80, 1150], [1160, 1150], [1180, 2000], [-100, 2000]], 2410, 2, 26)} fill="#3b4c68" edge={0.25} />
          {/* mønt-stakke, der fejes væk */}
          {[0, 1, 2, 3].map((s) => (
            <g key={s} transform={`translate(${-sweep * (900 + s * 120)} ${-sweep * s * 40}) rotate(${-sweep * (40 + s * 20)} ${300 + s * 160} 1400)`}>
              {Array.from({ length: 3 + s }).map((_, i) => (
                <ellipse key={i} cx={300 + s * 160} cy={1420 - i * 14} rx={58} ry={20} fill={i % 2 ? "#b39d66" : "#c9b27a"} stroke="#8a7444" strokeWidth={2} />
              ))}
            </g>
          ))}
        </Layer>
        {/* den store krone, der snurrer */}
        <Layer depth={0.6} cam={cam} sh={4}>
          {big > 0 ? <Coin x={540 - sweep * 1100} y={1150 - sweep * 200} r={190 * big} spin={(now - at("krone")) * 9} seed={2420} /> : null}
        </Layer>
        {/* hånden med "KOMMUNEN"-manchet */}
        <Layer depth={0.85} cam={cam} sh={4}>
          <g transform={`translate(${mix(1500, -300, sweep)} ${1420 - Math.sin(sweep * Math.PI) * 60}) rotate(${-6})`} opacity={sweep > 0 && sweep < 1 ? 1 : 0}>
            <Paper d={rough([[0, -90], [520, -110], [540, 110], [0, 90]], 2430, 1.6)} fill="#4c5465" edge={0.2} />
            <Paper d={rough([[0, -96], [90, -98], [96, 98], [0, 96]], 2431, 1)} fill={C.cream} edge={0.3} />
            <text x={48} y={14} textAnchor="middle" fontFamily="Anton" fontSize={22} fill={C.red} transform="rotate(-90 48 0)">KOMMUNEN</text>
            <Paper d={smooth([[-220, -70], [-80, -100], [10, -70], [10, 70], [-90, 90], [-230, 50], [-260, -10]])} fill={C.skin2} edge={0.2} />
          </g>
        </Layer>
      </svg>
    );
  }
  // fase B: køleskabet
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <rect width={1080} height={1920} fill={C.night} />
      <Layer depth={0.15} cam={cam} sh={3}>
        <Paper d={rough(rect(200, 700, 680, 1180), 2500, 2)} fill="#cfd6e0" edge={0.3} />
        <rect x={230} y={730} width={620} height={1120} fill={fl > 0.5 ? "#eef6ff" : "#26303f"} />
        {/* hylder */}
        {[960, 1200, 1440, 1660].map((y, i) => <Paper key={i} d={rough(rect(240, y, 600, 16), 2510 + i, 0.8)} fill="#b8c6d8" edge={0.4} />)}
        {/* en mælk, en halv citron */}
        <Paper d={rough([[300, 1200], [380, 1200], [380, 1060], [360, 1030], [320, 1030], [300, 1060]], 2520, 1)} fill={C.cream} edge={0.3} />
        <rect x={300} y={1100} width={80} height={36} fill="#5f7fa8" />
        <Paper d={rough(circle(690, 1420, 44, 30, 16, Math.PI, Math.PI * 2), 2521, 1)} fill={C.lamp} edge={0.3} />
        {/* kulde-lys der vælter ud */}
        <ellipse cx={540} cy={1300} rx={700} ry={800} fill="#dff0ff" opacity={0.35 * fl * door} style={{ mixBlendMode: "screen" }} />
      </Layer>
      {/* døren svinger op (papir-hængsel) */}
      <Layer depth={0.45} cam={cam} sh={4}>
        <g transform={`translate(880 0) scale(${1 - door * 1.35} 1) translate(-880 0)`}>
          <Paper d={rough(rect(200, 700, 680, 1180), 2530, 2)} fill="#dbe1ea" edge={0.3} />
          <rect x={250} y={1000} width={20} height={240} rx={8} fill="#9aa6b8" />
        </g>
      </Layer>
      {/* tomme tallerkner forrest */}
      <Layer depth={0.85} cam={cam} sh={4}>
        <Paper d={rough([[-100, 1720], [1180, 1720], [1180, 2000], [-100, 2000]], 2540, 2)} fill="#3b4c68" edge={0.2} />
        {[220, 540, 860].map((x, i) => (
          <g key={i}>
            <ellipse cx={x} cy={1800} rx={130} ry={44} fill={C.cream} />
            <ellipse cx={x} cy={1800} rx={86} ry={28} fill="none" stroke={C.cream2} strokeWidth={5} />
          </g>
        ))}
      </Layer>
    </svg>
  );
};
