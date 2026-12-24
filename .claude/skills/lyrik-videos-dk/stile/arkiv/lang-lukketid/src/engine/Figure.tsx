import React from "react";
import { P2 } from "../lib";

/**
 * Parametrisk figur (Mas): puffer-jakke, kasket, baggy bukser, sneakers.
 * Lokale enheder: højde ~1000, (0,0) = mellem fødderne på jorden. Vinkler i grader (0 = lige ned).
 */
export type Pose = {
  armL?: [number, number]; // skulder, albue (relativ)
  armR?: [number, number];
  legL?: [number, number]; // hofte, knæ (relativ)
  legR?: [number, number];
  lean?: number; // grader
  head?: number; // grader
  side?: boolean; // profil (vendt mod højre)
  crouch?: number; // 0..1 sænker hoften
};

export const POSES: Record<string, Pose> = {
  stand: { armL: [8, 4], armR: [8, 4], legL: [4, 0], legR: [4, 0] },
  pockets: { armL: [16, -38], armR: [16, -38], legL: [5, 0], legR: [5, 0] },
  wide: { armL: [22, 10], armR: [22, 10], legL: [9, 0], legR: [9, 0] },
  armsUp: { armL: [150, 10], armR: [150, 10], legL: [8, 0], legR: [8, 0], head: -6 },
  point: { armL: [8, 4], armR: [95, 0], legL: [6, 0], legR: [6, 0] },
};

/** gang-cyklus i profil, ph 0..1 */
export const walkPose = (ph: number, kid = false): Pose => {
  const s = Math.sin(ph * Math.PI * 2);
  const c = Math.cos(ph * Math.PI * 2);
  const a = kid ? 34 : 28;
  return {
    side: true,
    legL: [s * a, Math.max(0, -c) * 40 + 4],
    legR: [-s * a, Math.max(0, c) * 40 + 4],
    armL: [-s * 26, 22],
    armR: [s * 26, 22],
    lean: 4,
  };
};

const rad = (d: number) => (d * Math.PI) / 180;
const step = (p: P2, ang: number, len: number): P2 => [p[0] + Math.sin(rad(ang)) * len, p[1] + Math.cos(rad(ang)) * len];

type Built = { els: (col: string) => React.ReactNode; bbox: [number, number, number, number]; details: React.ReactNode };

const build = (pose: Pose, kid: boolean): Built => {
  const crouch = pose.crouch ?? 0;
  const k = kid ? 0.62 : 1;
  const hipY = -500 * k + crouch * 180 * k;
  const lean = pose.lean ?? 0;
  const side = !!pose.side;
  const hipW = side ? 18 : 62 * k;
  const shW = side ? 30 : 118 * k;
  const torsoLen = 290 * k;
  const hip: P2 = [0, hipY];
  const neck: P2 = step(hip, 180 + lean, torsoLen);
  const shY = neck[1] + 28 * k;
  const head: P2 = step(neck, 180 + lean + (pose.head ?? 0), 82 * k);
  const legs: [P2, P2, P2][] = [];
  const arms: [P2, P2, P2][] = [];
  const thigh = 250 * k;
  const shin = 235 * k;
  for (const [L, sgn] of [
    [pose.legL ?? [4, 0], -1],
    [pose.legR ?? [4, 0], 1],
  ] as [[number, number], number][]) {
    const h0: P2 = [hip[0] + sgn * hipW, hip[1]];
    const a1 = side ? L[0] : sgn * L[0];
    const a2 = side ? L[0] - L[1] : sgn * (L[0] - L[1]);
    const knee = step(h0, a1, thigh);
    const ank = step(knee, a2, shin);
    legs.push([h0, knee, ank]);
  }
  for (const [A, sgn] of [
    [pose.armL ?? [8, 4], -1],
    [pose.armR ?? [8, 4], 1],
  ] as [[number, number], number][]) {
    const s0: P2 = [neck[0] + sgn * shW, shY];
    const a1 = side ? A[0] : sgn * A[0];
    const a2 = side ? A[0] + A[1] : sgn * (A[0] + A[1]);
    const elb = step(s0, a1, 175 * k);
    const hand = step(elb, a2, 165 * k);
    arms.push([s0, elb, hand]);
  }
  const hw = 34 * k; // halvt hoved
  const els = (col: string) => (
    <g fill={col} stroke={col} strokeLinecap="round" strokeLinejoin="round">
      {/* ben (baggy bukser) */}
      {legs.map(([a, b, c], i) => (
        <g key={"l" + i}>
          <path d={`M${a[0]},${a[1]}L${b[0]},${b[1]}`} strokeWidth={86 * k} fill="none" />
          <path d={`M${b[0]},${b[1]}L${c[0]},${c[1]}`} strokeWidth={70 * k} fill="none" />
          {/* sneaker */}
          <ellipse cx={c[0] + (side ? 30 * k : (i ? 14 : -14) * k)} cy={c[1] + 10 * k} rx={(side ? 70 : 46) * k} ry={30 * k} />
        </g>
      ))}
      {/* hofte/bukselinning */}
      <ellipse cx={hip[0]} cy={hip[1] + 10} rx={(side ? 55 : 92) * k} ry={56 * k} />
      {/* torso: puffer */}
      <path
        d={`M${neck[0] - shW - 22 * k},${shY + 20 * k}
            Q${neck[0] - shW - 10 * k},${shY - 40 * k} ${neck[0]},${shY - 46 * k}
            Q${neck[0] + shW + 10 * k},${shY - 40 * k} ${neck[0] + shW + 22 * k},${shY + 20 * k}
            L${hip[0] + (side ? 70 : 108) * k},${hip[1] + 20 * k}
            Q${hip[0]},${hip[1] + 52 * k} ${hip[0] - (side ? 70 : 108) * k},${hip[1] + 20 * k}Z`}
        strokeWidth={10}
      />
      {/* arme */}
      {arms.map(([a, b, c], i) => (
        <g key={"a" + i}>
          <path d={`M${a[0]},${a[1]}L${b[0]},${b[1]}`} strokeWidth={74 * k} fill="none" />
          <path d={`M${b[0]},${b[1]}L${c[0]},${c[1]}`} strokeWidth={62 * k} fill="none" />
          <circle cx={c[0]} cy={c[1]} r={27 * k} />
        </g>
      ))}
      {/* hals + hoved */}
      <path d={`M${neck[0]},${neck[1] + 20}L${head[0]},${head[1]}`} strokeWidth={46 * k} fill="none" />
      <ellipse cx={head[0]} cy={head[1] - 40 * k} rx={hw * 1.75} ry={hw * 2.05} />
      {/* kasket */}
      <path
        d={`M${head[0] - hw * 1.9},${head[1] - 52 * k} Q${head[0] - hw * 1.8},${head[1] - 125 * k} ${head[0]},${head[1] - 128 * k} Q${head[0] + hw * 1.8},${head[1] - 125 * k} ${head[0] + hw * 1.9},${head[1] - 52 * k}Z`}
        strokeWidth={6}
      />
      {side ? (
        <path d={`M${head[0] + hw * 1.2},${head[1] - 62 * k} L${head[0] + hw * 3.4},${head[1] - 50 * k} L${head[0] + hw * 3.3},${head[1] - 40 * k} L${head[0] + hw * 1.0},${head[1] - 48 * k}Z`} strokeWidth={4} />
      ) : (
        <ellipse cx={head[0]} cy={head[1] - 56 * k} rx={hw * 2.15} ry={12 * k} />
      )}
    </g>
  );
  const details = (
    <g fill="none" strokeLinecap="round">
      {[0.2, 0.4, 0.6, 0.8].map((q, i) => {
        const y = shY + (hip[1] - shY) * q;
        const w = (side ? 60 : 100) * k;
        return <path key={i} d={`M${neck[0] - w},${y} Q${neck[0]},${y + 16 * k} ${neck[0] + w},${y}`} stroke="#1b2540" strokeWidth={5 * k} />;
      })}
      {arms.map(([a, b], i) => (
        <path key={"q" + i} d={`M${(a[0] + b[0]) / 2 - 30 * k},${(a[1] + b[1]) / 2} l${60 * k},${8 * k}`} stroke="#1b2540" strokeWidth={5 * k} />
      ))}
      {legs.map(([a, b, c], i) => (
        <g key={"s" + i}>
          <path d={`M${a[0]},${a[1] + 30 * k}L${b[0]},${b[1]}L${c[0]},${c[1] - 20 * k}`} stroke="#141b2e" strokeWidth={4 * k} />
          <path d={`M${c[0] + (side ? 30 * k : (i ? 14 : -14) * k) - (side ? 66 : 44) * k},${c[1] + 34 * k} l${(side ? 132 : 88) * k},0`} stroke="#d8d2c4" strokeWidth={9 * k} opacity={0.75} />
        </g>
      ))}
    </g>
  );
  return { els, bbox: [-200 * k, -1060 * k, 400 * k, 1100 * k], details };
};

/** Figur med rim light (lys fra striberne bag ham). */
export const Figure: React.FC<{
  x: number;
  y: number;
  s: number;
  pose?: Pose;
  kid?: boolean;
  rim?: string;
  rim2?: string; // rim light fra den anden side
  rimSide?: 1 | -1;
  extra?: React.ReactNode; // ekstra detaljer i figurens lokale koordinater (tegnes øverst)
  body?: string;
  op?: number;
  flip?: boolean;
  chain?: number; // 0..1 lys i kæden
  ghost?: string; // tegnes som spøgelse i denne farve
  blur?: boolean;
}> = ({ x, y, s, pose = POSES.stand, kid = false, rim = "#ffb347", rim2, rimSide = 1, body = "#06080f", op = 1, flip = false, chain = 0, ghost, blur, extra }) => {
  const B = build(pose, kid);
  const sx = flip ? -s : s;
  if (ghost) {
    return (
      <g transform={`translate(${x},${y}) scale(${sx},${s})`} opacity={op} style={{ mixBlendMode: "screen" }}>
        <g filter={blur ? "url(#glow8)" : undefined}>{B.els(ghost)}</g>
      </g>
    );
  }
  const dx = (rimSide * 5.5) / Math.max(0.2, s);
  return (
    <g transform={`translate(${x},${y}) scale(${sx},${s})`} opacity={op}>
      <g transform={`translate(${dx * 1.6},${-dx * 0.3})`} opacity={0.55} filter="url(#glow8)">
        {B.els(rim)}
      </g>
      <g transform={`translate(${dx},0)`}>{B.els(rim)}</g>
      {rim2 && (
        <>
          <g transform={`translate(${-dx * 1.6},${-dx * 0.3})`} opacity={0.5} filter="url(#glow8)">
            {B.els(rim2)}
          </g>
          <g transform={`translate(${-dx},0)`}>{B.els(rim2)}</g>
        </>
      )}
      {B.els(body)}
      {B.details}
      {chain > 0 && !pose.side && (
        <g style={{ mixBlendMode: "screen" }}>
          <path d="M-62,-752 Q0,-640 62,-752" fill="none" stroke="#ffd772" strokeWidth={9} opacity={0.35 + chain * 0.6} />
          <circle cx={0} cy={-668} r={14} fill="#ffe7a8" opacity={0.5 + chain * 0.5} />
        </g>
      )}
      {extra}
    </g>
  );
};
