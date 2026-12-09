import React from "react";
import { useCurrentFrame } from "remotion";
import { NodeBust, NodeRunner, Watch } from "./NodeChar";
import { LINES } from "../data/timing";
import { FPS, W, H, clamp, lerp, keys, linKeys, ap, win, rnd, wt, ls, beatPulse, easeOut, smooth } from "../lib";

/* ================= tider ================= */
export const T = {
  skg1: wt(0, 2), gro1: wt(0, 3), sup1: wt(0, 6), mar1: wt(0, 7),
  la1: wt(1, 2), var1: wt(1, 3), bred1: wt(1, 6), saa1: wt(1, 7), paa1: wt(1, 10),
  alt1: wt(2, 0), likes1: wt(2, 3), ure1: wt(2, 6), skejs1: wt(2, 9),
  fald1: wt(3, 0), ned1: wt(3, 2), rejs1: wt(3, 5), ja1: wt(4, 0), rejsB1: wt(4, 2),
  skg2: wt(5, 2), gro2: wt(5, 3), sup2: wt(5, 6), mar2: wt(5, 7),
  la2: wt(6, 2), var2: wt(6, 3), bred2: wt(6, 6), saa2: wt(6, 7), paa2: wt(6, 10),
  alt2: wt(7, 0), likes2: wt(7, 3), ure2: wt(7, 6), skejs2: wt(7, 9),
  fald2: wt(8, 0), ned2: wt(8, 2), rejs2: wt(8, 5), ja2: wt(9, 0), rejsB2: wt(9, 2),
  n19: wt(10, 0), besk1: wt(10, 2), dit: wt(11, 2), mit: wt(11, 6), giz: wt(12, 3), intet: wt(13, 2), bevis: wt(13, 4),
  ring: wt(14, 2), police: wt(14, 4), lever: ls(15), fri1: wt(15, 3), besk2: wt(15, 6),
  n25: wt(16, 0), to1: wt(16, 2), nuller: wt(16, 3), blokke: wt(16, 6), fri2: wt(16, 10), papito: wt(17, 0), ni: wt(17, 3),
  outro: 52.1,
};

/* ================= løberens bane ================= */
const GROUND = 1600;
const GAP1: [number, number] = [720, 1060];
const HOLE1 = 2330;
const GAP2: [number, number] = [3700, 4200];
const HOLE2 = 5550;

const RXK: [number, number][] = [
  [0, -40], [4.6, -40], [T.saa1, 650], [T.paa1, 1160], [T.ned1 - 0.05, HOLE1 - 10], [T.ned1 + 0.3, HOLE1 + 20], [T.rejsB1 + 0.25, HOLE1 + 40], [16.2, 2640], [19.5, 2660],
  [T.saa2, 3610], [T.paa2, 4290], [T.ned2 - 0.05, HOLE2 - 10], [T.ned2 + 0.3, HOLE2 + 20], [T.rejsB2 + 0.25, HOLE2 + 40],
  [T.lever, 8120], [T.besk2 + 0.3, 9520], [T.fri2, 10570], [T.outro, 11120], [55, 11270],
];
export const RX = (t: number) => linKeys(t, RXK);

const JUMPS: [number, number, number][] = [[T.saa1, T.paa1, 380], [T.saa2, T.paa2, 460]];
const FALLS: [number, number][] = [[T.ned1, T.rejs1], [T.ned2, T.rejs2]];
const BOUNCE = (t0: number) => [t0, t0 + 0.23, t0 + 0.46];

export const runner = (t: number) => {
  const x = RX(t);
  let y = 0;
  let rot = 0;
  let inHole = false;
  let arms: "swing" | "up" | "cheer" = "swing";
  for (const [a, b, h] of JUMPS) if (t >= a && t <= b) {
    const u = (t - a) / (b - a);
    y = h * 4 * u * (1 - u);
    arms = "up";
  }
  for (const [a, b] of FALLS) {
    if (t >= a && t < b) {
      const u = clamp((t - a) / 0.3);
      y = -u * u * 520;
      rot = u * 25;
      inHole = true;
    }
    if (t >= b && t < b + 0.45) {
      const u = (t - b) / 0.45;
      y = -520 * (1 - u) + 360 * Math.sin(u * Math.PI) * 1.2 + 0;
      y = u < 0.55 ? lerp(-520, 330, easeOut(u / 0.55)) : 330 * (1 - smooth((u - 0.55) / 0.45));
      arms = "up";
      inHole = y < 0;
    }
  }
  for (const j0 of [T.ja1, T.ja2]) {
    for (const b of BOUNCE(j0)) if (t >= b && t < b + 0.22) {
      const u = (t - b) / 0.22;
      y = Math.max(y, 150 * 4 * u * (1 - u));
      arms = "cheer";
    }
    if (t >= j0 + 0.7 && t < j0 + 1.9) arms = "cheer";
  }
  // tempo: bevægelse i x
  const dx = RX(t + 0.05) - RX(t - 0.05);
  const run = clamp(Math.abs(dx) / 30);
  const phase = x / 30;
  return { x, y, rot, inHole, arms, run, phase };
};

/* ================= kamera ================= */
const BILL = { x: 0, y: 440 };
const MIRROR = { x: 2900, y: 1250 };
export const camera = (t: number) => {
  const r = RX(t);
  const fx = r + 130 + keys(t, [[T.papito - 0.6, 0], [T.papito + 0.2, 230]]);
  const fy = 960 + clamp(runner(t).y / 3, -60, 120) * -0.3;
  // nærbilleder (0 = følg, 1 = nær)
  const c1 = keys(t, [[0, 1], [4.3, 1], [5.4, 0]]);
  const c2 = keys(t, [[16.0, 0], [16.6, 1], [19.25, 1], [20.1, 0]]);
  let cx = fx, cy = fy, z = 1;
  // bred: zoom ud så hullet ses
  z *= keys(t, [[T.bred1 - 0.2, 1], [T.bred1 + 0.25, 0.86], [T.paa1 + 0.3, 0.86], [T.paa1 + 0.9, 1]]);
  z *= keys(t, [[T.bred2 - 0.2, 1], [T.bred2 + 0.25, 0.8], [T.paa2 + 0.3, 0.8], [T.paa2 + 0.9, 1]]);
  z *= keys(t, [[T.n25 - 0.2, 1], [T.n25 + 0.3, 0.92], [T.fri2 + 0.5, 0.92], [T.fri2 + 1.2, 1]]);
  cx = lerp(cx, BILL.x, c1);
  cy = lerp(cy, BILL.y - 80, c1);
  z = lerp(z, 2.3, c1);
  cx = lerp(cx, MIRROR.x, c2);
  cy = lerp(cy, MIRROR.y - 60, c2);
  z = lerp(z, 3.1, c2);
  // intro: langsom push-in
  z *= 1 + keys(t, [[0, 0.06], [1.6, 0]]);
  // outro: kameraet tipper op mod himlen
  cy -= keys(t, [[T.outro - 0.4, 0], [T.outro + 1.6, 900]]);
  z *= 1 + beatPulse(t, 10) * 0.012;
  // fald: ryst
  let sh = 0;
  for (const tt of [T.ned1, T.ned2, T.rejs1, T.rejs2, T.n25, T.blokke]) sh = Math.max(sh, clamp(1 - (t - tt) / 0.35) * (t >= tt ? 1 : 0));
  cx += Math.sin(t * 90) * 10 * sh;
  cy += Math.cos(t * 77) * 10 * sh;
  return { cx, cy, z };
};

/* ================= baggrunds-byggerier ================= */
type Bld = { x: number; w: number; h: number; col: string; seed: number; balc: boolean; kind: number };
const BLDS: Bld[] = (() => {
  const out: Bld[] = [];
  let x = -1400;
  let i = 0;
  while (x < 12600) {
    const w = 380 + Math.floor(rnd(`bw${i}`) * 260);
    const h = 650 + Math.floor(rnd(`bh${i}`) * 650);
    const cols = ["#232647", "#2b2340", "#1d2b3f", "#33243a", "#262a3a", "#2e2a46"];
    out.push({ x, w, h, col: cols[i % cols.length], seed: i, balc: rnd(`bb${i}`) > 0.45, kind: Math.floor(rnd(`bk${i}`) * 3) });
    x += w + 14;
    i++;
  }
  return out;
})();

const Building: React.FC<{ b: Bld; t: number; litAll?: number; heartT?: number }> = ({ b, t, litAll = 0, heartT = -9 }) => {
  const top = GROUND - b.h;
  const cols = Math.max(3, Math.floor((b.w - 60) / 78));
  const rows = Math.floor((b.h - 220) / 96);
  const ww = 40, wh = 56;
  const gx = (b.w - cols * 78) / 2 + 19;
  const win: React.ReactNode[] = [];
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const lit = rnd(`w${b.seed}-${r}-${c}`) > 0.55 || litAll > rnd(`wl${b.seed}-${r}-${c}`);
    const wx = b.x + gx + c * 78;
    const wy = top + 70 + r * 96;
    const warm = rnd(`wc${b.seed}-${r}-${c}`) > 0.25;
    win.push(
      <g key={`${r}-${c}`}>
        <rect x={wx - 4} y={wy - 4} width={ww + 8} height={wh + 8} fill="#0c0e1c" />
        <rect x={wx} y={wy} width={ww} height={wh} fill={lit ? (warm ? "#ffc46a" : "#9fd0ff") : "#141a33"} opacity={lit ? 0.92 : 1} />
        {lit && <rect x={wx} y={wy} width={ww} height={wh * 0.45} fill="#fff3c8" opacity={0.35} />}
        {lit && rnd(`sil${b.seed}-${r}-${c}`) > 0.8 && <ellipse cx={wx + ww / 2} cy={wy + wh} rx={11} ry={22} fill="#2a1a10" opacity={0.7} />}
        <line x1={wx + ww / 2} y1={wy} x2={wx + ww / 2} y2={wy + wh} stroke="#0c0e1c" strokeWidth={3} />
        {b.balc && r % 2 === 1 && c % 2 === 0 && (
          <g>
            <rect x={wx - 14} y={wy + wh + 6} width={ww + 28 + 78} height={8} fill="#5a5f78" />
            {Array.from({ length: 9 }).map((_, k) => <line key={k} x1={wx - 12 + k * 15} y1={wy + wh + 6} x2={wx - 12 + k * 15} y2={wy + wh - 26} stroke="#4a4f68" strokeWidth={2} />)}
            <line x1={wx - 14} y1={wy + wh - 26} x2={wx + ww + 92} y2={wy + wh - 26} stroke="#5a5f78" strokeWidth={4} />
          </g>
        )}
      </g>,
    );
  }
  const hearts = heartT > 0 && t > heartT && t < heartT + 2.2;
  return (
    <g>
      <rect x={b.x} y={top} width={b.w} height={b.h} fill={b.col} />
      {/* puds-tekstur: vandrette fuger */}
      {Array.from({ length: Math.floor(b.h / 32) }).map((_, k) => (
        <line key={k} x1={b.x} y1={top + k * 32} x2={b.x + b.w} y2={top + k * 32} stroke="#000" strokeWidth={1} opacity={0.12} />
      ))}
      <rect x={b.x} y={top} width={b.w} height={16} fill="#11132a" />
      <rect x={b.x + b.w - 30} y={top} width={30} height={b.h} fill="#000" opacity={0.25} />
      {b.kind === 1 && <rect x={b.x + 40} y={top - 60} width={50} height={60} fill="#1a1c30" />}
      {b.kind === 2 && (
        <g>
          <line x1={b.x + b.w * 0.6} y1={top} x2={b.x + b.w * 0.6} y2={top - 90} stroke="#3a3f58" strokeWidth={4} />
          <circle cx={b.x + b.w * 0.6} cy={top - 92} r={5} fill="#ff3a3a" opacity={0.5 + 0.5 * Math.sin(t * 4 + b.seed)} />
        </g>
      )}
      {win}
      {/* indgang */}
      <rect x={b.x + b.w / 2 - 50} y={GROUND - 150} width={100} height={150} fill="#0a0c18" />
      <rect x={b.x + b.w / 2 - 44} y={GROUND - 144} width={88} height={60} fill="#ffd28a" opacity={0.35} />
      <rect x={b.x + b.w / 2 - 70} y={GROUND - 170} width={140} height={20} fill="#3a3550" />
      {hearts &&
        Array.from({ length: 14 }).map((_, k) => {
          const u = (t - heartT - k * 0.06) / 1.6;
          if (u < 0 || u > 1) return null;
          const hx = b.x + 60 + rnd(`hx${k}`) * (b.w - 120) + Math.sin(u * 8 + k) * 20;
          const hy = top + 200 + rnd(`hy${k}`) * (b.h - 400) - u * 700;
          return <path key={k} d="M 0 10 C -30 -12, -14 -34, 0 -18 C 14 -34, 30 -12, 0 10 Z" transform={`translate(${hx},${hy}) scale(${1.3 + rnd(`hs${k}`)})`} fill="#ff3d6e" opacity={1 - u} />;
        })}
    </g>
  );
};

const Lamp: React.FC<{ x: number; t: number }> = ({ x, t }) => (
  <g>
    <path d={`M ${x - 160} ${GROUND + 40} L ${x - 30} ${GROUND - 430} L ${x + 30} ${GROUND - 430} L ${x + 160} ${GROUND + 40} Z`} fill="url(#cone)" opacity={0.5 + 0.04 * Math.sin(t * 13 + x)} />
    <rect x={x - 6} y={GROUND - 440} width={12} height={440} fill="#2a2d3a" />
    <path d={`M ${x} ${GROUND - 440} q 0 -40 40 -40 l 20 0`} stroke="#2a2d3a" strokeWidth={10} fill="none" />
    <ellipse cx={x + 60} cy={GROUND - 474} rx={28} ry={10} fill="#3a3d4a" />
    <ellipse cx={x + 60} cy={GROUND - 466} rx={22} ry={6} fill="#fff2c8" />
    <circle cx={x + 60} cy={GROUND - 460} r={70} fill="url(#glowW)" />
  </g>
);

/* ================= sæt-stykker ================= */
const Billboard: React.FC<{ t: number; beard: number }> = ({ t, beard }) => {
  const sup = ap(t, T.sup1, 0.15);
  const flick = sup > 0 ? (Math.sin(t * 60) > -0.6 || t > T.sup1 + 0.4 ? 1 : 0.3) : 0;
  const talk = mouth(t);
  return (
    <g>
      {/* bygning under */}
      <rect x={-420} y={950} width={840} height={650} fill="#241f3a" />
      {/* stillads */}
      {[-300, -100, 100, 300].map((x) => <rect key={x} x={x - 8} y={900} width={16} height={60} fill="#3a3550" />)}
      <path d="M -320 960 L -100 900 M -100 960 L 100 900 M 100 960 L 300 900" stroke="#3a3550" strokeWidth={6} />
      {/* ramme */}
      <rect x={-372} y={92} width={744} height={836} rx={10} fill="#111" />
      <clipPath id="billClip"><rect x={-350} y={114} width={700} height={792} /></clipPath>
      <g clipPath="url(#billClip)">
        <rect x={-350} y={114} width={700} height={792} fill="url(#billBg)" />
        {Array.from({ length: 16 }).map((_, i) => (
          <path key={i} d={`M 0 440 L ${Math.cos((i / 16) * Math.PI * 2 + t * 0.2) * 900} ${440 + Math.sin((i / 16) * Math.PI * 2 + t * 0.2) * 900} L ${Math.cos(((i + 0.5) / 16) * Math.PI * 2 + t * 0.2) * 900} ${440 + Math.sin(((i + 0.5) / 16) * Math.PI * 2 + t * 0.2) * 900} Z`} fill="#ffd66b" opacity={0.06 + sup * 0.06} />
        ))}
        <g transform={`translate(0,${BILL.y}) scale(1.0)`}>
          <NodeBust beard={beard} talk={talk} blink={blinkAt(t)} smile={0.55} look={Math.sin(t * 0.8) * 0.3} id="bill" tilt={Math.sin(t * 1.3) * 2} />
        </g>
        {/* glas-refleks */}
        <path d="M -350 114 L -150 114 L -350 500 Z" fill="#fff" opacity={0.06} />
      </g>
      {/* lyspærer rundt om rammen */}
      {Array.from({ length: 36 }).map((_, i) => {
        const per = 2 * (744 + 836);
        let d = (i / 36) * per;
        let x = -372, y = 92;
        if (d < 744) x += d; else if ((d -= 744) < 836) { x = 372; y += d; } else if ((d -= 836) < 744) { x = 372 - d; y = 928; } else { d -= 744; y = 928 - d; }
        const on = (Math.floor(t * 8) + i) % 3 !== 0 || sup === 0;
        return <circle key={i} cx={x} cy={y} r={9} fill={on ? "#ffe9a8" : "#6a5530"} />;
      })}
      {/* neon SUPER */}
      <g transform="translate(0,40)" opacity={(0.25 + 0.75 * flick) * clamp((t - 4.5) / 0.4)}>
        <text x={0} y={0} textAnchor="middle" fontFamily="Anton" fontSize={130} fill="none" stroke="#ff3d8b" strokeWidth={14} opacity={0.35 * sup} filter="url(#blur8)">SUPER</text>
        <text x={0} y={0} textAnchor="middle" fontFamily="Anton" fontSize={130} fill={sup > 0 ? "#ffd1e6" : "#3a2030"} stroke={sup > 0 ? "#ff3d8b" : "#5a3040"} strokeWidth={4}>SUPER</text>
      </g>
      {/* navneskilt */}
      <rect x={-130} y={880} width={260} height={70} rx={8} fill="#c8a040" stroke="#6e4a0c" strokeWidth={4} />
      <text x={0} y={932} textAnchor="middle" fontFamily="Anton" fontSize={52} fill="#2a1a08">NODE</text>
      {/* stjerner på Super Mario */}
      {Sparkles(t, T.sup1, 0, 400, 520, 12)}
      {Sparkles(t, T.mar1, 0, 420, 480, 12)}
    </g>
  );
};

const Sparkles = (t: number, t0: number, x: number, y: number, r: number, n: number) => {
  if (t < t0 || t > t0 + 1.2) return null;
  const u = (t - t0) / 1.2;
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const a = (i / n) * Math.PI * 2 + rnd(`sp${t0}${i}`);
        const d = r * (0.4 + 0.6 * easeOut(u)) * (0.7 + rnd(`spd${i}`) * 0.5);
        const s = (1 - u) * (18 + rnd(`sps${i}`) * 18);
        return <path key={i} d={`M 0 ${-s} L ${s * 0.25} ${-s * 0.25} L ${s} 0 L ${s * 0.25} ${s * 0.25} L 0 ${s} L ${-s * 0.25} ${s * 0.25} L ${-s} 0 L ${-s * 0.25} ${-s * 0.25} Z`} transform={`translate(${x + Math.cos(a) * d},${y + Math.sin(a) * d})`} fill="#fff6c8" />;
      })}
    </g>
  );
};

/** mund bevæger sig efter ordtiderne i omkvæddet */
const mouth = (t: number) => {
  let v = 0;
  for (const l of [0, 5]) for (const w of LINES[l]) {
    const d = t - w.t;
    if (d > -0.02 && d < 0.25) v = Math.max(v, Math.sin((d / 0.25) * Math.PI));
  }
  return v * 0.8;
};
const blinkAt = (t: number) => {
  const p = t % 3.1;
  return p < 0.12 ? Math.sin((p / 0.12) * Math.PI) : 0;
};

export const beardAt = (t: number) => keys(t, [[0, 0.15], [T.skg1, 0.15], [T.gro1 + 0.5, 0.65], [T.skg2, 0.65], [T.gro2 + 0.5, 1]]);

const Arch: React.FC<{ x: number; t: number }> = ({ x, t }) => {
  const txt = "LA VARRIO";
  return (
    <g>
      <rect x={x - 230} y={GROUND - 600} width={18} height={600} fill="#2a2d3a" />
      <rect x={x + 212} y={GROUND - 600} width={18} height={600} fill="#2a2d3a" />
      <rect x={x - 250} y={GROUND - 690} width={500} height={110} rx={12} fill="#120f22" stroke="#3a3550" strokeWidth={6} />
      {txt.split("").map((ch, i) => {
        const on = t > (i < 3 ? T.la1 : T.var1) + (i < 3 ? i : i - 3) * 0.05;
        const fl = on && (t > (i < 3 ? T.la1 : T.var1) + 0.35 || Math.sin(t * 70 + i) > -0.3);
        return (
          <g key={i}>
            {fl && <text x={x - 205 + i * 52} y={GROUND - 610} textAnchor="middle" fontFamily="Anton" fontSize={80} fill="#3de0ff" filter="url(#blur8)" opacity={0.9}>{ch}</text>}
            <text x={x - 205 + i * 52} y={GROUND - 610} textAnchor="middle" fontFamily="Anton" fontSize={80} fill={fl ? "#dff9ff" : "#26354a"}>{ch}</text>
          </g>
        );
      })}
    </g>
  );
};

const Gap: React.FC<{ a: number; b: number; open: number; water?: boolean; t: number }> = ({ a, b, open, water, t }) => {
  const m = (a + b) / 2;
  const hw = ((b - a) / 2) * open;
  if (hw < 2) return null;
  return (
    <g>
      <path d={`M ${m - hw} ${GROUND} L ${m + hw} ${GROUND} L ${m + hw} ${H + 400} L ${m - hw} ${H + 400} Z`} fill={water ? "#0a1a33" : "#030308"} />
      {water && Array.from({ length: 10 }).map((_, i) => (
        <rect key={i} x={m - hw + 20 + ((i * 97 + t * 40) % (hw * 2 - 60))} y={GROUND + 120 + (i % 4) * 50} width={60} height={4} fill="#4fd8ff" opacity={0.35} />
      ))}
      {water && <rect x={m - hw} y={GROUND + 90} width={hw * 2} height={8} fill="#6ad0ff" opacity={0.3} />}
      {/* kanter med revner */}
      <path d={`M ${m - hw - 30} ${GROUND} L ${m - hw} ${GROUND} L ${m - hw + 6} ${GROUND + 60} L ${m - hw - 10} ${GROUND + 140}`} stroke="#5a5a6a" strokeWidth={6} fill="none" />
      <path d={`M ${m + hw + 30} ${GROUND} L ${m + hw} ${GROUND} L ${m + hw - 6} ${GROUND + 60} L ${m + hw + 10} ${GROUND + 140}`} stroke="#5a5a6a" strokeWidth={6} fill="none" />
      {Array.from({ length: 6 }).map((_, i) => (
        <rect key={i} x={m - hw - 20 + rnd(`gr${a}${i}`) * 40 + (i % 2 ? hw * 2 : 0)} y={GROUND + 10 + i * 30} width={14} height={10} fill="#4a4a58" transform={`rotate(${i * 30})`} />
      ))}
    </g>
  );
};

const Hole: React.FC<{ x: number; t: number; open: number; spring: number }> = ({ x, open, spring }) => (
  <g>
    <ellipse cx={x} cy={GROUND + 30} rx={90 * open + 2} ry={26 * open + 1} fill="#020205" />
    {/* låg skubbet til side */}
    <g transform={`translate(${x + 120 * open},${GROUND + 34})`}>
      <ellipse rx={92} ry={26} fill="#3a3a44" />
      <ellipse rx={70} ry={18} fill="none" stroke="#24242c" strokeWidth={4} />
      <line x1={-60} y1={0} x2={60} y2={0} stroke="#24242c" strokeWidth={3} />
    </g>
    {spring > 0 && (
      <g>
        {Array.from({ length: 7 }).map((_, i) => (
          <ellipse key={i} cx={x} cy={GROUND + 20 - i * 22 * spring} rx={40} ry={10} fill="none" stroke="#c8ccd8" strokeWidth={6} />
        ))}
        <rect x={x - 60} y={GROUND + 6 - 7 * 22 * spring} width={120} height={18} rx={6} fill="#ff3d6e" />
      </g>
    )}
  </g>
);

const Kiosk: React.FC<{ x: number; t: number; t0: number; label: string; kind: "watch" | "atm" | "jewel" }> = ({ x, t, t0, label, kind }) => (
  <g>
    <rect x={x - 180} y={GROUND - 420} width={360} height={420} fill="#2a2036" />
    <path d={`M ${x - 200} ${GROUND - 420} L ${x + 200} ${GROUND - 420} L ${x + 220} ${GROUND - 350} L ${x - 220} ${GROUND - 350} Z`} fill="#b8283c" />
    {Array.from({ length: 8 }).map((_, i) => <path key={i} d={`M ${x - 200 + i * 50} ${GROUND - 420} L ${x - 175 + i * 50} ${GROUND - 420} L ${x - 170 + i * 55} ${GROUND - 350} L ${x - 195 + i * 55} ${GROUND - 350} Z`} fill="#f4f1ea" opacity={0.9} />)}
    <rect x={x - 150} y={GROUND - 520} width={300} height={90} rx={10} fill="#120f22" stroke="#ffd66b" strokeWidth={4} />
    <text x={x} y={GROUND - 450} textAnchor="middle" fontFamily="Anton" fontSize={70} fill="#ffe6a0">{label}</text>
    <rect x={x - 150} y={GROUND - 330} width={300} height={200} fill={kind === "atm" ? "#1a2a3a" : "#ffe7b0"} opacity={0.95} />
    {kind !== "atm" && [0, 1, 2].map((i) => <Watch key={i} x={x - 90 + i * 90} y={GROUND - 240} s={0.7} t={t + i} />)}
    {kind === "atm" && (
      <g>
        <rect x={x - 110} y={GROUND - 310} width={220} height={110} fill="#3de0ff" opacity={0.5} />
        <text x={x} y={GROUND - 240} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={40} fill="#fff">KR ∞</text>
        <rect x={x - 80} y={GROUND - 170} width={160} height={14} fill="#000" />
      </g>
    )}
    <rect x={x - 180} y={GROUND - 120} width={360} height={120} fill="#1a1626" />
    {Sparkles(t, t0, x, GROUND - 240, 260, 10)}
  </g>
);

const FlyWatches: React.FC<{ t: number; t0: number; x: number }> = ({ t, t0, x }) => {
  if (t < t0 || t > t0 + 1.6) return null;
  return (
    <g>
      {Array.from({ length: 5 }).map((_, i) => {
        const u = clamp((t - t0 - i * 0.07) / 1.1);
        if (u <= 0 || u >= 1) return null;
        const px = lerp(x - 90 + (i % 3) * 90, x + 400, u * u);
        const py = lerp(GROUND - 240, GROUND - 1400, easeOut(u)) - Math.sin(u * Math.PI) * 200;
        return <Watch key={i} x={px} y={py} s={0.8 + Math.sin(u * Math.PI) * 0.6} t={t * 3} r={u * 360} />;
      })}
    </g>
  );
};

const Barber: React.FC<{ t: number; beard: number }> = ({ t, beard }) => {
  const x = MIRROR.x;
  const sup = ap(t, T.sup2, 0.15);
  return (
    <g>
      <rect x={x - 330} y={GROUND - 1150} width={660} height={1150} fill="#2b2340" />
      <rect x={x - 300} y={GROUND - 830} width={600} height={90} rx={8} fill="#120f22" stroke="#4fd8ff" strokeWidth={4} />
      <text x={x} y={GROUND - 765} textAnchor="middle" fontFamily="Anton" fontSize={72} fill="#c8f4ff" letterSpacing={12}>BARBER · LA VARRIO</text>
      {/* barber-stang */}
      <g transform={`translate(${x + 300},${GROUND - 420})`}>
        <rect x={-22} y={-160} width={44} height={320} rx={22} fill="#f4f1ea" />
        <clipPath id="poleClip"><rect x={-22} y={-160} width={44} height={320} rx={22} /></clipPath>
        <g clipPath="url(#poleClip)">
          {Array.from({ length: 10 }).map((_, i) => (
            <path key={i} d={`M -30 ${-200 + i * 50 + ((t * (60 + sup * 200)) % 50)} l 60 -40 l 0 18 l -60 40 Z`} fill={i % 2 ? "#c62828" : "#1e4fa8"} />
          ))}
        </g>
        <ellipse cx={0} cy={-162} rx={28} ry={10} fill="#c8a040" />
        <ellipse cx={0} cy={162} rx={28} ry={10} fill="#c8a040" />
      </g>
      {/* spejl / vindue */}
      <rect x={x - 230} y={MIRROR.y - 200} width={460} height={460} rx={20} fill="#3a2a1a" stroke="#c8a040" strokeWidth={14} />
      <clipPath id="mirClip"><rect x={x - 216} y={MIRROR.y - 186} width={432} height={432} rx={14} /></clipPath>
      <g clipPath="url(#mirClip)">
        <rect x={x - 216} y={MIRROR.y - 186} width={432} height={432} fill="url(#mirBg)" />
        {/* barberstol + lys i spejlet */}
        {[-150, -50, 50, 150].map((lx) => <circle key={lx} cx={x + lx} cy={MIRROR.y - 170} r={14} fill="#fff6d8" />)}
        <g transform={`translate(${x},${MIRROR.y - 10}) scale(0.62)`}>
          <NodeBust beard={beard} talk={mouth(t)} blink={blinkAt(t + 1)} smile={0.6} look={-0.3} id="mir" rimL="#ffd66b" rimR="#ff3d8b" tilt={Math.sin(t * 1.1) * 3} />
        </g>
        <path d={`M ${x - 216} ${MIRROR.y - 186} L ${x - 60} ${MIRROR.y - 186} L ${x - 216} ${MIRROR.y + 60} Z`} fill="#fff" opacity={0.1} />
        {/* SUPER i spejlets top */}
        <text x={x} y={MIRROR.y - 120} textAnchor="middle" fontFamily="Anton" fontSize={60} fill="#ffd1e6" stroke="#ff3d8b" strokeWidth={2} opacity={sup}>SUPER</text>
      </g>
      {Sparkles(t, T.sup2, x, MIRROR.y, 260, 12)}
      {Sparkles(t, T.mar2, x, MIRROR.y - 40, 240, 12)}
      {/* saks + kam flyver på skæg-groning */}
      {t > T.skg2 && t < T.gro2 + 1 && (
        <g transform={`translate(${x + 160 + Math.sin(t * 9) * 30},${MIRROR.y + 120}) rotate(${Math.sin(t * 14) * 20})`}>
          <path d="M 0 0 L 70 -14 M 0 0 L 70 14" stroke="#d8dce6" strokeWidth={8} strokeLinecap="round" />
          <circle cx={-14} cy={-10} r={12} fill="none" stroke="#c8a040" strokeWidth={6} />
          <circle cx={-14} cy={10} r={12} fill="none" stroke="#c8a040" strokeWidth={6} />
        </g>
      )}
      <rect x={x - 300} y={GROUND - 140} width={180} height={140} fill="#0a0c18" />
    </g>
  );
};

const Graffiti: React.FC<{ x: number; t: number }> = ({ x, t }) => {
  const txt = "LA VARRIO";
  return (
    <g>
      <rect x={x - 300} y={GROUND - 520} width={600} height={520} fill="#3a2a30" />
      {Array.from({ length: 16 }).map((_, r) => Array.from({ length: 9 }).map((__, c) => (
        <rect key={`${r}-${c}`} x={x - 300 + c * 68 + (r % 2) * 34} y={GROUND - 520 + r * 32} width={64} height={28} fill="#4a3038" opacity={0.6} />
      )))}
      {txt.split("").map((ch, i) => {
        const on = ap(t, (i < 3 ? T.la2 : T.var2) + (i < 3 ? i : i - 3) * 0.06, 0.12);
        return (
          <g key={i} opacity={on}>
            <text x={x - 255 + i * 64} y={GROUND - 250} textAnchor="middle" fontFamily="Anton" fontSize={130} fill="#ff3d8b" stroke="#120818" strokeWidth={10} paintOrder="stroke" transform={`rotate(${(i % 2 ? 4 : -5)},${x - 255 + i * 64},${GROUND - 250})`}>{ch}</text>
            {i % 3 === 0 && <rect x={x - 260 + i * 64} y={GROUND - 240} width={6} height={60 * on} fill="#ff3d8b" />}
          </g>
        );
      })}
      <text x={x + 40} y={GROUND - 110} fontFamily="Playfair" fontStyle="italic" fontSize={46} fill="#3de0ff" opacity={ap(t, T.var2 + 0.3)}>est. blokken</text>
    </g>
  );
};

const PhoneBoard: React.FC<{ x: number; t: number; t0: number }> = ({ x, t, t0 }) => {
  const n = Math.floor(clamp((t - t0) / 1.4) * 1200000);
  return (
    <g>
      <rect x={x - 240} y={GROUND - 1300} width={480} height={1300} fill="#1d2b3f" />
      <rect x={x - 170} y={GROUND - 1180} width={340} height={640} rx={40} fill="#0c0c10" stroke="#3a3f58" strokeWidth={6} />
      <rect x={x - 150} y={GROUND - 1150} width={300} height={580} rx={26} fill="url(#phoneBg)" />
      <path d="M 0 30 C -90 -40, -50 -120, 0 -60 C 50 -120, 90 -40, 0 30 Z" transform={`translate(${x},${GROUND - 880}) scale(${1 + (t > t0 ? beatPulse(t, 7) * 0.25 + clamp(1 - (t - t0) / 0.3) * 0.5 : 0)})`} fill="#ff3d6e" />
      <text x={x} y={GROUND - 720} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={44} fill="#fff">{n.toLocaleString("da-DK")}</text>
      <text x={x} y={GROUND - 670} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={26} fill="#ffb8c8">LIKES</text>
    </g>
  );
};

const MoneyRain: React.FC<{ t: number; t0: number; cx: number; cy: number; z: number }> = ({ t, t0 }) => {
  if (t < t0 || t > t0 + 1.5) return null;
  return (
    <g>
      {Array.from({ length: 28 }).map((_, i) => {
        const d = t - t0 - rnd(`md${i}`) * 0.5;
        if (d < 0) return null;
        const x = rnd(`mx${i}`) * W + Math.sin(d * 4 + i) * 40;
        const y = -100 + d * (700 + rnd(`mv${i}`) * 500);
        return (
          <g key={i} transform={`translate(${x},${y}) rotate(${d * 200 * (i % 2 ? 1 : -1) + i * 30}) scale(1,${0.6 + 0.4 * Math.cos(d * 9 + i)})`}>
            <rect x={-70} y={-34} width={140} height={68} rx={4} fill="#7fc79a" stroke="#2e6a48" strokeWidth={3} />
            <circle cx={-30} cy={0} r={20} fill="#2e6a48" opacity={0.5} />
            <text x={26} y={14} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#1e4a30">1000</text>
          </g>
        );
      })}
    </g>
  );
};

const Neon: React.FC<{ x: number; y: number; txt: string; t: number; t0: number; size?: number; col?: string }> = ({ x, y, txt, t, t0, size = 260, col = "#3de0ff" }) => {
  const on = t > t0 && (t > t0 + 0.3 || Math.sin(t * 80) > -0.2);
  const s = t > t0 ? 1 + clamp(1 - (t - t0) / 0.3) * 0.3 : 1;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      {on && <text x={0} y={0} textAnchor="middle" fontFamily="Anton" fontSize={size} fill="none" stroke={col} strokeWidth={22} filter="url(#blur8)" opacity={0.8}>{txt}</text>}
      <text x={0} y={0} textAnchor="middle" fontFamily="Anton" fontSize={size} fill="none" stroke={on ? "#f4fdff" : "#2a3448"} strokeWidth={8}>{txt}</text>
    </g>
  );
};

const Splash: React.FC<{ x: number; t: number; t0: number }> = ({ x, t, t0 }) => {
  if (t < t0 - 0.6 || t > t0 + 1.2) return null;
  const u = clamp((t - t0) / 0.8);
  return (
    <g>
      <ellipse cx={x} cy={GROUND + 18} rx={120} ry={22} fill="#3a2a1a" opacity={0.9} />
      <ellipse cx={x - 20} cy={GROUND + 14} rx={60} ry={8} fill="#7a6a5a" opacity={0.4} />
      {t >= t0 && Array.from({ length: 16 }).map((_, i) => {
        const a = Math.PI * (0.1 + 0.8 * rnd(`spa${t0}${i}`));
        const v = 300 + rnd(`spv${i}`) * 400;
        const px = x + Math.cos(a) * v * u * (i % 2 ? 1 : -1);
        const py = GROUND - Math.sin(a) * v * u + 900 * u * u * 0.6;
        return <circle key={i} cx={px} cy={py} r={10 + rnd(`spr${i}`) * 12} fill="#5a4028" opacity={1 - u} />;
      })}
    </g>
  );
};

const P2: React.FC<{ t: number; x: number }> = ({ t, x }) => (
  <g transform={`translate(${x},${GROUND})`}>
    <g opacity={0.95}>
      <NodeRunnerSil phase={t * 9} />
    </g>
  </g>
);
const NodeRunnerSil: React.FC<{ phase: number }> = ({ phase }) => (
  <g transform="scale(-1,1)">
    <g style={{ filter: "brightness(0.35) saturate(0.2)" }}>
      <NodeRunner phase={phase} beard={0} />
    </g>
  </g>
);

const Box: React.FC<{ x: number; t: number }> = ({ x, t }) => {
  const o = ap(t, T.intet, 0.3);
  const q = ap(t, T.bevis, 0.25);
  return (
    <g>
      <rect x={x - 130} y={GROUND - 200} width={260} height={200} fill="#b8864a" stroke="#6a4a20" strokeWidth={5} />
      <rect x={x - 130} y={GROUND - 200} width={260} height={50} fill="#a87a40" />
      <text x={x} y={GROUND - 70} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#3a2008">BEVIS</text>
      <rect x={x - 20} y={GROUND - 200} width={40} height={200} fill="#d8c8a0" opacity={0.5} />
      <path d={`M ${x - 130} ${GROUND - 200} L ${x - 130 - 120 * o} ${GROUND - 200 - 90 * o} L ${x - 10 - 120 * o} ${GROUND - 200 - 90 * o} L ${x} ${GROUND - 200} Z`} fill="#c8965a" stroke="#6a4a20" strokeWidth={4} />
      <path d={`M ${x + 130} ${GROUND - 200} L ${x + 130 + 120 * o} ${GROUND - 200 - 90 * o} L ${x + 10 + 120 * o} ${GROUND - 200 - 90 * o} L ${x} ${GROUND - 200} Z`} fill="#c8965a" stroke="#6a4a20" strokeWidth={4} />
      {o > 0.5 && <ellipse cx={x} cy={GROUND - 200} rx={120} ry={12} fill="#1a1008" />}
      {/* støv der flyver ud – den er tom */}
      {o > 0 && t < T.intet + 1.2 && Array.from({ length: 8 }).map((_, i) => (
        <circle key={i} cx={x - 60 + i * 17} cy={GROUND - 210 - (t - T.intet) * 160 * (0.5 + rnd(`d${i}`))} r={6} fill="#d8c8a0" opacity={clamp(1 - (t - T.intet))} />
      ))}
      <text x={x} y={GROUND - 300 - q * 40} textAnchor="middle" fontFamily="Anton" fontSize={160} fill="#ffd66b" opacity={q} stroke="#3a2008" strokeWidth={6} paintOrder="stroke">?</text>
    </g>
  );
};

const Shelf: React.FC<{ x: number; t: number }> = ({ x, t }) => {
  // ni flasker tømmes én pr. beat frem til "ni"
  const t0 = T.papito + 0.2;
  const step = (T.ni - t0) / 8;
  return (
    <g>
      <rect x={x - 370} y={GROUND - 760} width={740} height={760} fill="#2a1d2e" />
      <rect x={x - 360} y={GROUND - 520} width={720} height={16} fill="#6a4a3a" />
      <rect x={x - 360} y={GROUND - 300} width={720} height={16} fill="#6a4a3a" />
      {Array.from({ length: 9 }).map((_, i) => {
        const row = i < 5 ? 0 : 1;
        const bx = row === 0 ? x - 300 + i * 150 : x - 225 + (i - 5) * 150;
        const by = row === 0 ? GROUND - 520 : GROUND - 300;
        const te = t0 + i * step;
        const e = ap(t, te, 0.25);
        const tilt = t > te && t < te + 0.5 ? Math.sin(((t - te) / 0.5) * Math.PI) * 50 : 0;
        return (
          <g key={i} transform={`rotate(${tilt},${bx},${by})`}>
            <path d={`M ${bx - 24} ${by} L ${bx - 24} ${by - 120} C ${bx - 24} ${by - 150}, ${bx - 10} ${by - 160}, ${bx - 10} ${by - 190} L ${bx + 10} ${by - 190} C ${bx + 10} ${by - 160}, ${bx + 24} ${by - 150}, ${bx + 24} ${by - 120} L ${bx + 24} ${by} Z`} fill="#1a3a22" stroke="#0a1a10" strokeWidth={3} />
            <rect x={bx - 22} y={by - 110 + 108 * e} width={44} height={Math.max(0, 108 * (1 - e))} fill="#ffd66b" opacity={0.85} />
            <rect x={bx - 20} y={by - 90} width={40} height={40} fill="#f4f1ea" />
            <text x={bx} y={by - 60} textAnchor="middle" fontFamily="Anton" fontSize={26} fill="#1a3a22">{i + 1}</text>
            <rect x={bx - 11} y={by - 200} width={22} height={14} fill="#c8a040" />
            <path d={`M ${bx - 14} ${by - 140} L ${bx - 6} ${by - 40}`} stroke="#fff" strokeWidth={4} opacity={0.3} />
            {e > 0 && e < 1 && Array.from({ length: 6 }).map((_, k) => (
              <circle key={k} cx={bx + 40 + k * 8} cy={by - 190 + k * 18} r={7} fill="#fff6c8" opacity={0.8} />
            ))}
          </g>
        );
      })}
      <text x={x} y={GROUND - 600} textAnchor="middle" fontFamily="Anton" fontSize={90} fill="#ffd66b">{Math.min(9, Math.max(0, Math.floor((t - t0) / step) + 1))}/9</text>
    </g>
  );
};

/* ================= hele verdenen ================= */
export const World: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const { cx, cy, z } = camera(t);
  const rn = runner(t);
  const beard = beardAt(t);
  const vx0 = cx - W / 2 / z - 100, vx1 = cx + W / 2 / z + 100;
  const vis = (a: number, b: number) => b > vx0 && a < vx1;
  const at = (tt: number, dx = 280) => RX(tt) + dx;
  const dirty = t > T.besk1;
  // positioner af sæt-stykker
  const X = {
    arch: 470, kiosk1: at(T.ure1, 360), likesB: at(T.likes1, 300), kiosk2: at(T.ure2, 340), phone: at(T.likes2, 330), atm: at(T.skejs2, 330),
    graf: 3480, n19: at(T.n19, 320), box: at(T.intet - 0.3, 330), n25: at(T.n25, 260), blk1: at(T.blokke, 120), gate: at(T.fri2, 250), shelf: at(T.papito, 540),
  };
  const holeOpen1 = clamp((t - (T.fald1 - 0.2)) / 0.4);
  const holeOpen2 = clamp((t - (T.fald2 - 0.2)) / 0.4);
  const spring1 = t > T.rejs1 ? 1 - clamp((t - T.rejsB1 - 0.6) / 0.4) : 0;
  const spring2 = t > T.rejs2 ? 1 - clamp((t - T.rejsB2 - 0.6) / 0.4) : 0;
  const gap1 = clamp((t - (T.bred1 - 0.35)) / 0.45);
  // hvilke bygninger har hjerter / lys
  const heartB = BLDS.find((b) => X.likesB >= b.x && X.likesB < b.x + b.w + 14);
  const blkLit = clamp((t - T.blokke) / 0.8);
  const police = win(t, T.ring - 0.3, T.lever - 0.4, 0.3, 0.6);
  const skyShift = keys(t, [[0, 0], [16, 0.2], [30.7, 0.5], [44, 0.8], [55, 1]]);
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={lerpCol("#070a1f", "#0a0618", skyShift)} />
          <stop offset="0.55" stopColor={lerpCol("#1c1a4a", "#2a1240", skyShift)} />
          <stop offset="1" stopColor={lerpCol("#6a2f62", "#a8402e", skyShift)} />
        </linearGradient>
        <radialGradient id="glowW"><stop offset="0" stopColor="#ffe6a8" stopOpacity={0.6} /><stop offset="1" stopColor="#ffe6a8" stopOpacity={0} /></radialGradient>
        <linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffe6a8" stopOpacity={0.35} /><stop offset="1" stopColor="#ffe6a8" stopOpacity={0} /></linearGradient>
        <radialGradient id="billBg" cx="0.5" cy="0.45" r="0.7"><stop offset="0" stopColor="#ff8a3d" /><stop offset="0.6" stopColor="#b02a5a" /><stop offset="1" stopColor="#2a0f3a" /></radialGradient>
        <radialGradient id="mirBg" cx="0.5" cy="0.4" r="0.8"><stop offset="0" stopColor="#5a4a6a" /><stop offset="1" stopColor="#1a1426" /></radialGradient>
        <linearGradient id="phoneBg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#3a1a5a" /><stop offset="1" stopColor="#1a0a2a" /></linearGradient>
        <linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#24222e" /><stop offset="1" stopColor="#0c0b12" /></linearGradient>
        <filter id="blur8" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="8" /></filter>
        <filter id="blur3"><feGaussianBlur stdDeviation="3" /></filter>
        <clipPath id="aboveGround"><rect x={-5000} y={-5000} width={30000} height={5000 + GROUND + 10} /></clipPath>
      </defs>
      <rect width={W} height={H} fill="url(#sky)" />
      {/* stjerner + måne */}
      {Array.from({ length: 60 }).map((_, i) => (
        <circle key={i} cx={(rnd(`sx${i}`) * W * 1.5 - cx * 0.02) % W} cy={rnd(`sy${i}`) * 1100} r={1 + rnd(`sr${i}`) * 2} fill="#fff" opacity={0.3 + 0.5 * Math.abs(Math.sin(t * 1.5 + i))} />
      ))}
      <g transform={`translate(${860 - cx * 0.01},${760 - (cy - 960) * 0.05})`}>
        <circle r={150} fill="url(#glowW)" />
        <circle r={70} fill="#f6ead0" />
        <circle cx={-20} cy={-14} r={12} fill="#e0d2b0" />
        <circle cx={22} cy={18} r={8} fill="#e0d2b0" />
      </g>
      {/* fjern skyline (parallakse) */}
      <g transform={`translate(${-((cx * 0.25) % 1600)},${-(cy - 960) * 0.25 * z})`}>
        {Array.from({ length: 30 }).map((_, i) => {
          const bx = i * 110 - 400;
          const bh = 300 + rnd(`fs${i % 15}`) * 400;
          return (
            <g key={i}>
              <rect x={bx} y={1400 - bh} width={104} height={bh + 600} fill="#161634" />
              {Array.from({ length: 8 }).map((_, k) => (rnd(`fw${i % 15}${k}`) > 0.5 ? <rect key={k} x={bx + 14 + (k % 3) * 28} y={1400 - bh + 30 + Math.floor(k / 3) * 40} width={10} height={16} fill="#ffcf7a" opacity={0.5} /> : null))}
            </g>
          );
        })}
      </g>
      {/* dis */}
      <rect x={0} y={1100} width={W} height={500} fill="#ff6a8a" opacity={0.06} />
      {/* ---------- verden ---------- */}
      <g transform={`translate(${W / 2},${H / 2}) scale(${z}) translate(${-cx},${-cy})`}>
        {BLDS.filter((b) => vis(b.x, b.x + b.w) && !(b.x < 500 && b.x + b.w > -500) && !(b.x < MIRROR.x + 380 && b.x + b.w > MIRROR.x - 380)).map((b) => (
          <Building key={b.seed} b={b} t={t} heartT={heartB && b.seed === heartB.seed ? T.likes1 : -9} litAll={b.x < X.blk1 + 900 && b.x + b.w > X.blk1 - 100 ? blkLit : 0} />
        ))}
        {vis(-500, 500) && <Billboard t={t} beard={beard} />}
        {vis(MIRROR.x - 400, MIRROR.x + 400) && <Barber t={t} beard={beard} />}
        {vis(X.graf - 400, X.graf + 400) && <Graffiti x={X.graf} t={t} />}
        {vis(X.phone - 300, X.phone + 300) && <PhoneBoard x={X.phone} t={t} t0={T.likes2} />}
        {vis(X.n19 - 300, X.n19 + 300) && <Neon x={X.n19} y={GROUND - 650} txt="19" t={t} t0={T.n19} size={380} col="#ff3d8b" />}
        {/* lygtepæle */}
        {Array.from({ length: 30 }).map((_, i) => {
          const lx = -600 + i * 560;
          return vis(lx - 200, lx + 200) && Math.abs(lx - MIRROR.x) > 420 ? <Lamp key={i} x={lx} t={t} /> : null;
        })}
        {vis(X.arch - 300, X.arch + 300) && <Arch x={X.arch} t={t} />}
        {vis(X.kiosk1 - 300, X.kiosk1 + 300) && <Kiosk x={X.kiosk1} t={t} t0={T.ure1} label="URE" kind="watch" />}
        {vis(X.kiosk2 - 300, X.kiosk2 + 300) && <Kiosk x={X.kiosk2} t={t} t0={T.ure2} label="GULD" kind="jewel" />}
        {vis(X.atm - 300, X.atm + 300) && <Kiosk x={X.atm} t={t} t0={T.skejs2} label="KONTANT" kind="atm" />}
        <FlyWatches t={t} t0={T.ure1} x={X.kiosk1} />
        <FlyWatches t={t} t0={T.ure2} x={X.kiosk2} />
        {vis(X.box - 300, X.box + 300) && <Box x={X.box} t={t} />}
        {/* port der åbner på "fri" */}
        {vis(X.gate - 400, X.gate + 400) && (
          <g>
            <rect x={X.gate - 260} y={GROUND - 620} width={520} height={620} fill="#1a1626" />
            <rect x={X.gate - 220} y={GROUND - 580} width={440} height={580} fill="#fff1c8" opacity={ap(t, T.fri2, 0.3)} />
            {ap(t, T.fri2, 0.3) > 0 && Array.from({ length: 7 }).map((_, i) => (
              <path key={i} d={`M ${X.gate} ${GROUND - 300} L ${X.gate - 900 + i * 300} ${GROUND + 400} L ${X.gate - 860 + i * 300} ${GROUND + 400} Z`} fill="#fff1c8" opacity={0.15 * ap(t, T.fri2, 0.3)} />
            ))}
            <rect x={X.gate - 220 - 200 * ap(t, T.fri2, 0.6)} y={GROUND - 580} width={220} height={580} fill="#3a3550" stroke="#5a5570" strokeWidth={6} />
            <rect x={X.gate + 200 * ap(t, T.fri2, 0.6)} y={GROUND - 580} width={220} height={580} fill="#3a3550" stroke="#5a5570" strokeWidth={6} />
            {/* kæder der falder */}
            {[-1, 1].map((s) => (
              <g key={s} transform={`translate(${X.gate + s * 40},${GROUND - 320 + Math.pow(clamp(t - T.fri2), 2) * 900}) rotate(${s * 40 * clamp(t - T.fri2)})`}>
                {Array.from({ length: 6 }).map((_, k) => <ellipse key={k} cx={0} cy={k * 26} rx={10} ry={16} fill="none" stroke="#b8bcc8" strokeWidth={6} />)}
              </g>
            ))}
            <text x={X.gate} y={GROUND - 650} textAnchor="middle" fontFamily="Anton" fontSize={70} fill="#ffd66b" opacity={ap(t, T.fri2, 0.3)}>FRI</text>
          </g>
        )}
        {vis(X.shelf - 450, X.shelf + 450) && <Shelf x={X.shelf} t={t} />}
        {/* vej */}
        <rect x={vx0} y={GROUND} width={vx1 - vx0} height={60} fill="#3a3848" />
        <rect x={vx0} y={GROUND} width={vx1 - vx0} height={6} fill="#6a6878" />
        <rect x={vx0} y={GROUND + 60} width={vx1 - vx0} height={900} fill="url(#road)" />
        {Array.from({ length: 80 }).map((_, i) => {
          const dx = -800 + i * 180;
          return vis(dx, dx + 100) ? <rect key={i} x={dx} y={GROUND + 200} width={100} height={12} fill="#c8c4b0" opacity={0.6} /> : null;
        })}
        {/* våd vej: spejlinger af lygter */}
        {Array.from({ length: 30 }).map((_, i) => {
          const lx = -600 + i * 560 + 60;
          return vis(lx - 100, lx + 100) ? <rect key={i} x={lx - 30} y={GROUND + 70} width={60} height={260} fill="#ffd28a" opacity={0.12} filter="url(#blur3)" /> : null;
        })}
        {vis(GAP1[0] - 100, GAP1[1] + 100) && <Gap a={GAP1[0]} b={GAP1[1]} open={gap1} t={t} />}
        {vis(GAP2[0] - 100, GAP2[1] + 100) && <Gap a={GAP2[0]} b={GAP2[1]} open={1} water t={t} />}
        {vis(HOLE1 - 300, HOLE1 + 300) && <Hole x={HOLE1 + 40} t={t} open={holeOpen1} spring={spring1} />}
        {vis(HOLE2 - 300, HOLE2 + 300) && <Hole x={HOLE2 + 40} t={t} open={holeOpen2} spring={spring2} />}
        {vis(at(T.besk1, 0) - 300, at(T.besk1, 0) + 300) && <Splash x={RX(T.besk1)} t={t} t0={T.besk1} />}
        {vis(at(T.besk2, 0) - 300, at(T.besk2, 0) + 300) && <Splash x={RX(T.besk2)} t={t} t0={T.besk2} />}
        {/* P2 går den anden vej */}
        {t > T.dit - 1.5 && t < T.mit + 1.5 && <P2 t={t} x={RX(t) + 320 - (t - T.dit) * 520} />}
        {/* duer der letter på "fri" */}
        {t > T.fri1 - 0.1 && t < T.fri1 + 2 && Array.from({ length: 10 }).map((_, i) => {
          const u = t - T.fri1;
          const bx = RX(T.fri1) + 250 + i * 40 + u * (300 + i * 30);
          const by = GROUND - 10 - Math.max(0, u) * (400 + i * 40) + Math.sin(u * 20 + i) * 10;
          const fl = Math.sin(t * 30 + i) * 14;
          return <path key={i} d={`M -24 ${fl} Q -10 -4, 0 4 Q 10 -4, 24 ${fl}`} transform={`translate(${bx},${by})`} stroke="#d8dce8" strokeWidth={6} fill="none" strokeLinecap="round" />;
        })}
        {/* løberen */}
        {t > 4.3 && (
          <g clipPath={rn.inHole ? "url(#aboveGround)" : undefined}>
            <g transform={`translate(${rn.x},${GROUND - rn.y}) scale(1.35)`}>
              <NodeRunner phase={rn.phase} run={rn.run} beard={beard} jump={0} fallRot={rn.rot} arms={rn.arms} />
              {dirty && <rect x={-18} y={-12} width={50} height={12} fill="#5a4028" opacity={0.7} />}
            </g>
          </g>
        )}
        {/* DIT / MIT mærker */}
        {t > T.dit && t < T.mit + 1.2 && (
          <g>
            <text x={RX(t) + 320 - (t - T.dit) * 520} y={GROUND - 460} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#3de0ff" opacity={ap(t, T.dit, 0.15)}>DIT ▾</text>
            <text x={rn.x} y={GROUND - 480} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#ffd66b" opacity={ap(t, T.mit, 0.15)}>MIT ▾</text>
          </g>
        )}
        {/* tomme lommer */}
        {t > T.giz - 0.2 && t < T.giz + 1.6 && (
          <g transform={`translate(${rn.x},${GROUND - 200})`} opacity={win(t, T.giz - 0.2, T.giz + 1.2)}>
            <path d="M -60 0 C -90 30, -80 70, -55 70 C -40 60, -40 20, -40 0 Z" fill="#e8e4d8" stroke="#8a8478" strokeWidth={3} />
            <path d="M 70 0 C 100 30, 90 70, 65 70 C 50 60, 50 20, 50 0 Z" fill="#e8e4d8" stroke="#8a8478" strokeWidth={3} />
            <g transform={`translate(${20 + (t - T.giz) * 80},${-80 - (t - T.giz) * 120})`}>
              <ellipse rx={18} ry={10} fill="#c8c0b0" transform={`rotate(${Math.sin(t * 30) * 30})`} />
              <ellipse cx={0} cy={0} rx={6} ry={12} fill="#8a8070" />
            </g>
          </g>
        )}
        {/* opkald 112 */}
        {t > T.ring - 0.1 && t < T.lever - 0.3 && (
          <g transform={`translate(${rn.x + 120},${GROUND - 520}) rotate(${Math.sin(t * 40) * 6})`} opacity={win(t, T.ring - 0.1, T.lever - 0.8)}>
            <rect x={-70} y={-120} width={140} height={240} rx={20} fill="#0c0c10" stroke="#5a5f78" strokeWidth={4} />
            <rect x={-60} y={-106} width={120} height={212} rx={12} fill="#1a2a5a" />
            <text x={0} y={-30} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={40} fill="#fff">112</text>
            <text x={0} y={10} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={18} fill="#9fb0d0">ringer…</text>
            <circle cx={-30} cy={70} r={18} fill="#ff3b30" />
            <circle cx={30} cy={70} r={18} fill="#34c759" />
            {[1, 2, 3].map((k) => <path key={k} d={`M ${80 + k * 18} -60 q 20 60 0 120`} stroke="#fff" strokeWidth={4} fill="none" opacity={0.5 * Math.abs(Math.sin(t * 8 + k))} />)}
          </g>
        )}
      </g>
      {/* ---------- skærm-rum effekter ---------- */}
      <MoneyRain t={t} t0={T.skejs1} cx={cx} cy={cy} z={z} />
      <MoneyRain t={t} t0={T.skejs2 + 0.1} cx={cx} cy={cy} z={z} />
      {t > T.n25 - 0.1 && t < T.fri2 && (
        <g opacity={1 - clamp((t - T.blokke - 0.6) / 0.4)}>
          <Neon x={310} y={1060} txt="25" t={t} t0={T.n25} size={300} col="#ffd66b" />
          <Neon x={585} y={1060} txt="0" t={t} t0={T.to1} size={300} col="#ffd66b" />
          <Neon x={775} y={1060} txt="0" t={t} t0={T.nuller} size={300} col="#ffd66b" />
        </g>
      )}
      {/* fartstriber */}
      {t > T.lever && t < T.besk2 + 0.3 && Array.from({ length: 14 }).map((_, i) => (
        <rect key={i} x={((rnd(`fx${i}`) * W * 2 - t * 2600) % (W + 400)) + W} y={700 + rnd(`fy${i}`) * 1000} width={200 + rnd(`fl${i}`) * 200} height={4} fill="#fff" opacity={0.25} />
      ))}
      {/* politilys */}
      {police > 0 && (
        <g>
          <rect width={W} height={H} fill={Math.sin(t * 14) > 0 ? "#ff1a3a" : "#1a5aff"} opacity={0.16 * police} style={{ mixBlendMode: "screen" }} />
          <ellipse cx={Math.sin(t * 14) > 0 ? 1080 : 0} cy={1300} rx={500} ry={800} fill={Math.sin(t * 14) > 0 ? "#ff1a3a" : "#1a5aff"} opacity={0.25 * police} filter="url(#blur8)" />
        </g>
      )}
      {/* GAME OVER? */}
      {[T.ned1, T.ned2].map((tt, i) => (t > tt + 0.15 && t < (i === 0 ? T.rejs1 : T.rejs2) + 0.1 ? (
        <g key={i}>
          <rect width={W} height={H} fill="#000" opacity={0.45} />
          <text x={W / 2} y={1040} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={86} fill="#ff3d5a" opacity={Math.sin(t * 30) > -0.3 ? 1 : 0.3}>GAME OVER?</text>
          <text x={W / 2} y={1110} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={36} fill="#f4f1ea">CONTINUE ▸ 1</text>
        </g>
      ) : null))}
      {/* "CONTINUE ✓" */}
      {[T.rejs1, T.rejs2].map((tt, i) => (t > tt && t < tt + 0.8 ? (
        <text key={i} x={W / 2} y={1080} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={70} fill="#7dff9a" opacity={1 - clamp((t - tt - 0.5) / 0.3)}>CONTINUE ✓</text>
      ) : null))}
    </svg>
  );
};

const lerpCol = (a: string, b: string, k: number) => {
  const p = (s: string) => [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16));
  const A = p(a), B = p(b);
  return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], k))).join(",")})`;
};
