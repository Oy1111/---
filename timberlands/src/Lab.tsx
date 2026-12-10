import React from "react";
import { AbsoluteFill } from "remotion";
import { Boot } from "./world/Boot";

/** Testbord til enkelte komponenter: PROPS='{"v":"boot"}' COMP=Lab node stills.mjs ... */
export const Lab: React.FC<{ v?: string }> = ({ v = "boot" }) => {
  return (
    <AbsoluteFill style={{ backgroundColor: "#2a1a10" }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        {v === "boot" && (
          <g>
            <g transform="translate(160,300) scale(1.25)"><Boot id="a" tag /></g>
            <g transform="translate(60,1150) scale(0.7)"><Boot id="b" tone={0} drip={0.45} /></g>
            <g transform="translate(560,1150) scale(0.7)"><Boot id="c" wings={0.8} eyes={1} smile={1} /></g>
          </g>
        )}
      </svg>
    </AbsoluteFill>
  );
};
