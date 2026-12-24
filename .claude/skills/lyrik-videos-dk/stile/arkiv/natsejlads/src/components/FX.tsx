import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { FLASHES } from "../data/timing";
import { FPS } from "../lib";

/** Flash på hits (koldt måneskin), vignet. Korn og løftet sort lægges på i postfx.sh. */
export const FX: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  let flash = 0;
  for (const [ft, s, dec] of FLASHES) {
    const k = t - ft;
    if (k >= 0 && k < dec) flash = Math.max(flash, s * (1 - k / dec));
  }
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0) 48%, rgba(0,2,8,.7) 100%)" }} />
      {flash > 0 && <AbsoluteFill style={{ backgroundColor: "#eaf3ff", opacity: flash, mixBlendMode: "screen" }} />}
    </AbsoluteFill>
  );
};
