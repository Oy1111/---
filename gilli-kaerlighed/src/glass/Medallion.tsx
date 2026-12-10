import React from "react";
import { C, Gp, Field, Pearls, GlassSheen, circ, quatrefoil, rrect, poly } from "./kit";
import { shade } from "../lib";

export type Shape = "circle" | "quatre" | "square" | "lobed" | "phone";

export const innerPath = (shape: Shape, r: number) => {
  switch (shape) {
    case "circle":
      return circ(0, 0, r);
    case "quatre":
      return quatrefoil(0, 0, r * 1.02);
    case "square":
      return rrect(-r * 0.92, -r * 0.92, r * 1.84, r * 1.84, 30);
    case "phone":
      return rrect(-r * 0.62, -r * 1.0, r * 1.24, r * 2.0, 70);
    case "lobed": {
      // 8-buet medaljon
      const n = 8;
      let d = "";
      for (let i = 0; i < n; i++) {
        const a0 = (i / n) * Math.PI * 2 - Math.PI / 2;
        const a1 = ((i + 1) / n) * Math.PI * 2 - Math.PI / 2;
        const p0 = [Math.cos(a0) * r * 0.93, Math.sin(a0) * r * 0.93];
        const p1 = [Math.cos(a1) * r * 0.93, Math.sin(a1) * r * 0.93];
        d += (i === 0 ? `M${p0[0]},${p0[1]}` : "") + ` A${r * 0.4},${r * 0.4} 0 0 1 ${p1[0]},${p1[1]}`;
      }
      return d + " Z";
    }
  }
};

/**
 * Medaljon: farvet ramme-bånd + perler + felt + indhold (klippet) + glas-tekstur + lys.
 * lit: 0 = slukket (mørkt glas), 1 = normalt baglys, >1 = ekstra lys.
 */
export const Medallion: React.FC<{
  id: string;
  r?: number;
  shape?: Shape;
  band?: string;
  field?: string;
  field2?: string;
  lit?: number;
  glow?: string;
  gx?: number;
  gy?: number;
  children?: React.ReactNode;
  over?: React.ReactNode; // tegnes over glas-tekstur (fx lys)
  grey?: number; // 0..1 afmætning
  seed?: number;
}> = ({ id, r = 400, shape = "circle", band = C.RUBY, field = C.BLUE, field2, lit = 1, glow = "#fff2d0", gx = 0.5, gy = 0.42, children, over, grey = 0, seed = 3 }) => {
  const inner = innerPath(shape, r);
  const R = r + 52;
  const outer = shape === "circle" ? circ(0, 0, R) : shape === "phone" ? rrect(-r * 0.62 - 52, -r - 52, r * 1.24 + 104, r * 2 + 104, 100) : shape === "square" ? rrect(-r * 0.92 - 52, -r * 0.92 - 52, r * 1.84 + 104, r * 1.84 + 104, 50) : innerPathScaled(shape, r, R / r);
  const box = shape === "phone" ? { x: -r * 0.7 - 60, y: -r - 60, w: r * 1.4 + 120, h: r * 2 + 120 } : { x: -R - 10, y: -R - 10, w: R * 2 + 20, h: R * 2 + 20 };
  const dark = Math.max(0, 1 - lit);
  const bright = Math.max(0, lit - 1);
  return (
    <g style={grey > 0.01 ? { filter: `saturate(${1 - grey * 0.85})` } : undefined}>
      {/* ramme-bånd */}
      <Gp d={outer} c={band} lw={11} />
      {shape === "circle" && <Pearls cx={0} cy={0} r={r + 26} n={Math.round(r / 8.5)} size={10} />}
      {shape !== "circle" && <path d={inner} fill="none" stroke={C.CLEAR} strokeWidth={30} strokeOpacity={0.9} transform="scale(1.035)" />}
      <Field id={`${id}-f`} clip={inner} x={-R} y={-R * (shape === "phone" ? 1.2 : 1)} w={R * 2} h={R * 2 * (shape === "phone" ? 1.2 : 1)} c={field} c2={field2} seed={seed} cell={150} />
      <defs>
        <clipPath id={`${id}-in`}>
          <path d={inner} />
        </clipPath>
      </defs>
      <g clipPath={`url(#${id}-in)`}>{children}</g>
      <GlassSheen id={`${id}-s`} clip={outer} x={box.x} y={box.y} w={box.w} h={box.h} glowColor={glow} glow={0.3 + bright * 0.4} gx={gx} gy={gy} />
      <path d={inner} fill="none" stroke={C.LEAD} strokeWidth={14} />
      <defs>
        <clipPath id={`${id}-out`}>
          <path d={outer} />
        </clipPath>
      </defs>
      {over && <g clipPath={`url(#${id}-out)`}>{over}</g>}
      {dark > 0.01 && <path d={outer} fill="#05060c" fillOpacity={Math.min(0.92, dark * 0.9)} />}
      {bright > 0.01 && <path d={outer} fill={glow} fillOpacity={Math.min(0.35, bright * 0.3)} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};

function innerPathScaled(shape: Shape, r: number, k: number) {
  return `${innerPath(shape, r * k)}`;
}

/** Lille rundel (til na-na-båndet og dekoration) */
export const Roundel: React.FC<{ x: number; y: number; r: number; c: string; lit: number; glow?: string; motif?: "star" | "flower" | "heart" }> = ({ x, y, r, c, lit, glow = "#ffe7a8", motif = "flower" }) => {
  const petals = 8;
  return (
    <g transform={`translate(${x},${y})`}>
      <Gp d={circ(0, 0, r)} c={shade(C.RUBY, -0.1)} lw={9} />
      <Gp d={circ(0, 0, r * 0.8)} c={c} lw={8} />
      {Array.from({ length: petals }).map((_, i) => {
        const a = (i / petals) * Math.PI * 2;
        const px = Math.cos(a) * r * 0.46,
          py = Math.sin(a) * r * 0.46;
        return <Gp key={i} d={circ(px, py, r * 0.2)} c={i % 2 ? C.GOLD : C.CLEAR} lw={6} />;
      })}
      <Gp d={circ(0, 0, r * 0.24)} c={motif === "heart" ? C.RUBY : C.AMBER} lw={7} />
      <path d={circ(0, 0, r * 1.02)} fill="#04050a" fillOpacity={Math.max(0, 0.8 * (1 - lit))} />
      {lit > 0.6 && <path d={circ(0, 0, r * 1.6)} fill={glow} fillOpacity={(lit - 0.6) * 0.5} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};

export const pts = poly;
