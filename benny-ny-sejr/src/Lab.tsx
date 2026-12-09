import React from "react";
import { AbsoluteFill } from "remotion";
import { Hero, HeroDefs } from "./world/Hero";
import { Sky, City } from "./world/Sky";
import { GlobalDefs } from "./world/Defs";

/** Prøvebillede af helten (til at tjekke ansigt/proportioner) */
export const Lab: React.FC<{ d?: number }> = ({ d = 0 }) => (
  <AbsoluteFill>
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <GlobalDefs />
      <HeroDefs />
      <Sky d={d} t={1} px={0} py={0} />
      <City d={d} t={1} px={0} horizon={1350} swap={0} />
      <g transform="translate(540,1010) scale(1.2)">
        <Hero s={{ t: 1, talk: 0.3, blink: 0, smile: 0.7, dawn: d, breath: 0, tilt: 0, capTip: 1, look: 0.6 }} rimCold="#7fa8ff" rimWarm="#ffb35a" />
      </g>
    </svg>
  </AbsoluteFill>
);
