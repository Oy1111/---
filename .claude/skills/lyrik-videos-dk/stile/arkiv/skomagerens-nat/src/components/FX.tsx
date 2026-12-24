import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { FPS, W, H } from "../lib";

/** [tid, styrke, varighed] – lysglimt (screen) */
export const FLASHES: [number, number, number][] = [];
/** [tid, halv-bredde] – sorte dip */
export const DIPS: [number, number][] = [];

/** Efterbehandling: caption-bånd, vignet, korn, glimt og dip. */
export const FX: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  let flash = 0;
  for (const [ft, s, dec] of FLASHES) {
    const k = t - ft;
    if (k >= 0 && k < dec) flash = Math.max(flash, s * (1 - k / dec));
  }
  let dip = 0;
  for (const [dt, d] of DIPS) {
    const k = Math.abs(t - dt);
    if (k < d) dip = Math.max(dip, 1 - k / d);
  }
  const seed = frame % 5;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,5,3,.62) 0%, rgba(8,5,3,.38) 24%, rgba(8,5,3,0) 38%)" }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 48%, rgba(10,4,0,.62) 100%)" }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "overlay", opacity: 0.12 }}>
        <filter id={`grain${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={seed} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width={W} height={H} filter={`url(#grain${seed})`} />
      </svg>
      {flash > 0 && <AbsoluteFill style={{ backgroundColor: "#fff0d0", opacity: flash, mixBlendMode: "screen" }} />}
      {dip > 0 && <AbsoluteFill style={{ backgroundColor: "#000", opacity: dip }} />}
    </AbsoluteFill>
  );
};
