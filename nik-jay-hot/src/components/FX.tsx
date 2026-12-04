import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { FLASHES } from "../world/Hits";
import { FPS, H, W, clamp } from "../lib";
import { T } from "../world/Light";

/** Efterbehandling: farve-flash på hits, varme-tone mod slutningen, vignette, korn. */
export const FX: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  let flash = 0;
  let col = "#fff";
  for (const [ft, c, s, dec] of FLASHES) {
    const k = t - ft;
    if (k >= 0 && k < dec) {
      const v = s * (1 - k / dec);
      if (v > flash) {
        flash = v;
        col = c;
      }
    }
  }
  const heat = clamp((t - T.temp) / (T.hots[4] - T.temp));
  const seed = frame % 6;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {heat > 0 && <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 60%, rgba(255,80,30,0) 30%, rgba(255,40,20,.55) 100%)", opacity: heat, mixBlendMode: "screen" }} />}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 50%, rgba(0,0,0,.6) 100%)" }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "overlay", opacity: 0.12 }}>
        <filter id={`grain${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width={W} height={H} filter={`url(#grain${seed})`} />
      </svg>
      {flash > 0 && <AbsoluteFill style={{ backgroundColor: col, opacity: Math.min(1, flash), mixBlendMode: "screen" }} />}
    </AbsoluteFill>
  );
};
