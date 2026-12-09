import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { FPS, W, H, clamp } from "../lib";
import { T } from "./World";

const FLASHES: [number, number, number][] = [[T.sup1, 0.35, 0.35], [T.paa1, 0.25, 0.3], [T.rejsB1, 0.35, 0.35], [T.sup2, 0.35, 0.35], [T.paa2, 0.25, 0.3], [T.rejsB2, 0.35, 0.35], [T.n19, 0.3, 0.3], [T.n25, 0.35, 0.35], [T.fri2, 0.5, 0.5], [T.ni, 0.35, 0.35]];

export const FX: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  let flash = 0;
  for (const [ft, s, d] of FLASHES) {
    const k = t - ft;
    if (k >= 0 && k < d) flash = Math.max(flash, s * (1 - k / d));
  }
  const seed = f % 6;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 50%, rgba(0,0,0,.6) 100%)" }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "overlay", opacity: 0.12 }}>
        <filter id={`grain${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={seed} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width={W} height={H} filter={`url(#grain${seed})`} />
      </svg>
      {flash > 0 && <AbsoluteFill style={{ backgroundColor: "#fff2d6", opacity: clamp(flash), mixBlendMode: "screen" }} />}
    </AbsoluteFill>
  );
};
