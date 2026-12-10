import React from "react";
import { C, Cam3, P2, mix, poly, proj, rng } from "../lib";
import { Halo, Trail } from "./Light";

/** Himmel: blå time-gradient i skærm-rum */
export const Sky: React.FC<{ top?: string; mid?: string; bot?: string; horizon?: number }> = ({ top = C.night0, mid = C.night1, bot = "#26365c", horizon = 1100 }) => (
  <>
    <defs>
      <linearGradient id="gSky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={top} />
        <stop offset={String(Math.max(0.05, horizon / 1920 - 0.25))} stopColor={mid} />
        <stop offset={String(horizon / 1920)} stopColor={bot} />
        <stop offset="1" stopColor={C.ink} />
      </linearGradient>
    </defs>
    <rect x={-200} y={-200} width={1480} height={2320} fill="url(#gSky)" />
  </>
);

type Bld = { side: -1 | 1; z0: number; z1: number; h: number; tone: number; seed: number; set: number };

/** Gade i ægte perspektiv: facader begge sider med vinduer, lygtepæle, vej med lysstriber (lang lukketid). */
export const Street3D: React.FC<{
  cam: Cam3;
  t: number; // eksponeringstid i scenen (s)
  seed?: number;
  halfW?: number; // afstand fra midten til facaden
  zMax?: number;
  trails?: boolean;
  trailSpeed?: number;
  litBoost?: number; // 0..1 ekstra lyse vinduer
  dashOthers?: number;
  lanes?: { x: number; dir: 1 | -1; color: string; w?: number; t0?: number; speed?: number; dash?: number; head?: boolean }[];
  lamps?: boolean;
  wet?: boolean;
  gap?: [number, number]; // tværvej: ingen bygninger mellem z0 og z1
}> = ({ cam, t, seed = 11, halfW = 11, zMax = 260, trails = true, trailSpeed = 1, litBoost = 0, lanes, lamps = true, wet = true, gap }) => {
  const P = proj(cam);
  const r = rng(seed);
  const blds: Bld[] = [];
  for (const side of [-1, 1] as const) {
    let z = 2;
    while (z < zMax) {
      const len = 8 + r() * 14;
      const bl = { side, z0: z, z1: z + len, h: 11 + r() * 16, tone: r(), seed: Math.floor(r() * 1e6), set: r() < 0.25 ? 1.2 + r() * 1.5 : 0 };
      if (gap && bl.z1 > gap[0] && bl.z0 < gap[1]) {
        if (bl.z0 < gap[0]) blds.push({ ...bl, z1: gap[0] });
        if (bl.z1 > gap[1]) blds.push({ ...bl, z0: gap[1], seed: bl.seed + 1 });
      } else blds.push(bl);
      z += len + (r() < 0.12 ? 4 : 0);
    }
  }
  const zNear = cam.z + 0.6;
  const vis = blds.filter((b) => b.z1 > zNear).sort((a, b) => b.z0 - a.z0);
  const P2d = (X: number, Y: number, Z: number): P2 => {
    const p = P(X, Y, Math.max(Z, zNear));
    return [p[0], p[1]];
  };
  const fog = (z: number) => Math.min(1, Math.max(0, (z - cam.z) / (zMax * 0.85)));
  const out: React.ReactNode[] = [];
  // vej + fortov
  out.push(
    <path key="road" d={poly([P2d(-halfW, 0, zNear), P2d(halfW, 0, zNear), P2d(halfW, 0, zMax), P2d(-halfW, 0, zMax)], true)} fill="#0b0f18" />,
    <path key="kerbL" d={poly([P2d(-halfW, 0, zNear), P2d(-7.2, 0, zNear), P2d(-7.2, 0, zMax), P2d(-halfW, 0, zMax)], true)} fill="#121826" />,
    <path key="kerbR" d={poly([P2d(7.2, 0, zNear), P2d(halfW, 0, zNear), P2d(halfW, 0, zMax), P2d(7.2, 0, zMax)], true)} fill="#121826" />,
  );
  // vejstriber
  for (let z = Math.floor(zNear / 6) * 6; z < zMax; z += 6) {
    if (z < zNear) continue;
    out.push(<path key={"lm" + z} d={poly([P2d(-0.08, 0, z), P2d(0.08, 0, z), P2d(0.08, 0, z + 3), P2d(-0.08, 0, z + 3)], true)} fill="#c9c2b0" opacity={0.35 * (1 - fog(z))} />);
  }
  // facader (fjern → nær)
  for (const b of vis) {
    const X = b.side * (halfW + b.set);
    const z0 = Math.max(b.z0, zNear);
    const q = [P2d(X, 0, z0), P2d(X, b.h, z0), P2d(X, b.h, b.z1), P2d(X, 0, b.z1)];
    const f = fog((z0 + b.z1) / 2);
    const base = mix(mix("#141a28", "#1d2333", b.tone), "#2a3654", f * 0.85);
    out.push(<path key={"f" + b.seed} d={poly(q, true)} fill={base} />);
    // tag-kant / gesims
    out.push(<path key={"c" + b.seed} d={poly([P2d(X, b.h, z0), P2d(X, b.h + 0.5, z0), P2d(X, b.h + 0.5, b.z1), P2d(X, b.h, b.z1)], true)} fill={mix("#0a0d16", "#1e2944", f)} />);
    // gavlende (front mod kameraet) når der er spring
    const front = [P2d(X, 0, b.z0), P2d(X, b.h, b.z0), P2d(b.side * (halfW + 14), b.h, b.z0), P2d(b.side * (halfW + 14), 0, b.z0)];
    if (b.z0 > zNear) out.push(<path key={"g" + b.seed} d={poly(front, true)} fill={mix("#080b12", "#26314c", f)} />);
    // vinduer
    const wr = rng(b.seed);
    const cols = Math.max(1, Math.floor((b.z1 - b.z0) / 2.6));
    const rows = Math.floor((b.h - 3.5) / 3.1);
    for (let ci = 0; ci < cols; ci++) {
      const wz0 = b.z0 + 0.8 + ci * ((b.z1 - b.z0 - 1.2) / cols);
      const wz1 = wz0 + ((b.z1 - b.z0 - 1.2) / cols) * 0.55;
      if (wz1 < zNear) continue;
      for (let ri = 0; ri < rows; ri++) {
        const y0 = 3.6 + ri * 3.1;
        const lit = wr() < 0.32 + litBoost * 0.4;
        const warm = wr();
        const wq = [P2d(X, y0, wz0), P2d(X, y0 + 1.7, wz0), P2d(X, y0 + 1.7, wz1), P2d(X, y0, wz1)];
        const col = lit ? (warm < 0.7 ? "#ffc274" : warm < 0.88 ? "#ffe3b8" : "#a9d4ff") : "#0b0f19";
        out.push(<path key={`w${b.seed}-${ci}-${ri}`} d={poly(wq, true)} fill={col} opacity={lit ? 0.92 * (1 - f * 0.55) : 0.8} />);
      }
      // butiksvindue i stueetagen
      if (wr() < 0.55) {
        const sq = [P2d(X, 0.4, wz0), P2d(X, 2.8, wz0), P2d(X, 2.8, wz1 + 0.4), P2d(X, 0.4, wz1 + 0.4)];
        out.push(<path key={`s${b.seed}-${ci}`} d={poly(sq, true)} fill={wr() < 0.5 ? "#ffd59a" : "#ffeccc"} opacity={0.85 * (1 - f * 0.5)} />);
      }
    }
  }
  // lysstriber (biler i lang eksponering)
  const L = lanes ?? [
    { x: -5.3, dir: -1 as const, color: "#e8f4ff" },
    { x: -1.8, dir: -1 as const, color: "#ffe9c8" },
    { x: 1.8, dir: 1 as const, color: C.red },
    { x: 5.3, dir: 1 as const, color: "#ff4a2e" },
  ];
  const zA = zNear + 1.5;
  const zB = zMax - 8;
  const trailNodes: React.ReactNode[] = [];
  if (trails) {
    L.forEach((ln, i) => {
      const sp = (ln.speed ?? 1) * trailSpeed;
      const prog = Math.min(1, Math.max(0, (t - (ln.t0 ?? 0)) * 0.55 * sp + 0.25));
      const u0 = ln.dir === 1 ? 0 : 1 - prog;
      const u1 = ln.dir === 1 ? prog : 1;
      const fn = (u: number): P2 => {
        const z = zA + (zB - zA) * Math.pow(u, 1.6);
        return P2d(ln.x, 0.75, z);
      };
      const wfn = (u: number) => {
        const z = zA + (zB - zA) * Math.pow(u, 1.6);
        return Math.min(16, ((ln.w ?? 0.13) * cam.f) / Math.max(1, z - cam.z));
      };
      // dobbelt lygte (to spor pr. bil)
      for (const off of [-0.55, 0.55]) {
        trailNodes.push(
          <Trail
            key={`tr${i}${off}`}
            fn={(u) => {
              const z = zA + (zB - zA) * Math.pow(u, 1.6);
              return P2d(ln.x + off, 0.75, z);
            }}
            u0={u0}
            u1={u1}
            w={(u) => wfn(u) * 0.55}
            color={ln.color}
            dash={ln.dash ?? 0}
            glow={1}
          />,
        );
      }
      void fn;
      if (wet) {
        // genskin i våd asfalt
        trailNodes.push(
          <g key={`rf${i}`} opacity={0.22}>
            <Trail fn={(u) => P2d(ln.x, -0.75, zA + (zB - zA) * Math.pow(u, 1.6))} u0={u0} u1={u1} w={(u) => wfn(u) * 2.4} color={ln.color} glow={0.6} dash={ln.dash ?? 0} />
          </g>,
        );
      }
    });
  }
  // lygtepæle
  const lampNodes: React.ReactNode[] = [];
  if (lamps) {
    for (let z = 10; z < zMax * 0.7; z += 22) {
      if (z < zNear + 1) continue;
      for (const s of [-1, 1]) {
        const base = P2d(s * 8.6, 0, z);
        const top = P2d(s * 8.6, 7.5, z);
        const arm = P2d(s * 6.8, 7.6, z);
        const wd = Math.max(1, (0.18 * cam.f) / (z - cam.z));
        const f = fog(z);
        lampNodes.push(
          <g key={`lp${z}${s}`}>
            <path d={`M${base[0]},${base[1]}L${top[0]},${top[1]}L${arm[0]},${arm[1]}`} stroke={mix("#0a0d14", "#2a3550", f)} strokeWidth={wd} fill="none" />
            <Halo x={arm[0]} y={arm[1] + wd} r={Math.max(30, (5.5 * cam.f) / (z - cam.z))} color={C.sodium} op={0.9 - f * 0.5} />
          </g>,
        );
      }
    }
  }
  return (
    <g>
      {out}
      {trailNodes}
      {lampNodes}
    </g>
  );
};
