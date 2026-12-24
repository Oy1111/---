import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { PANELS } from "./world/registry";
import { WorldDefs } from "./world/World";

/** Test-rum: ét felt centreret. inputProps: { panel, t0, z } – frame = (t - t0)*30 */
export const Lab: React.FC<{ panel?: string; t0?: number; z?: number }> = ({ panel = "drama", t0 = 0, z = 1.15 }) => {
  const f = useCurrentFrame();
  const t = t0 + f / 30;
  const P = PANELS[panel];
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0a0c" }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <WorldDefs />
        <g transform={`translate(540,1180) scale(${z})`}>{P ? <P t={t} /> : null}</g>
      </svg>
    </AbsoluteFill>
  );
};
