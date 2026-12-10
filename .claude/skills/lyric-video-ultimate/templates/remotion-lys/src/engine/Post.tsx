import React from "react";
import { AbsoluteFill } from "remotion";

/** Efterbehandling: vignet, korn, blitz (hvid), sort dip. */
export const Post: React.FC<{ frame: number; flash?: number; flashColor?: string; dip?: number }> = ({ frame, flash = 0, flashColor = "#fff6e6", dip = 0 }) => {
  const seed = frame % 6;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 50%, rgba(0,0,0,0) 50%, rgba(0,0,0,.7) 100%)" }} />
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, mixBlendMode: "overlay", opacity: 0.16 }}>
        <filter id={`grain${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={seed} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width={1080} height={1920} filter={`url(#grain${seed})`} />
      </svg>
      {flash > 0.002 && <AbsoluteFill style={{ backgroundColor: flashColor, opacity: Math.min(1, flash), mixBlendMode: "screen" }} />}
      {dip > 0.002 && <AbsoluteFill style={{ backgroundColor: "#000", opacity: Math.min(1, dip) }} />}
    </AbsoluteFill>
  );
};
