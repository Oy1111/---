import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { Boot } from "./world/Boot";
import { GlobalDefs } from "./world/fx";
import { BenchSet } from "./scenes/Bench";

/** Testbord: PROPS='{"v":"bench","t":8}' COMP=Lab node stills.mjs ud 0 */
export const Lab: React.FC<{ v?: string; t?: number }> = ({ v = "boot", t = 0 }) => {
  const f = useCurrentFrame();
  const tt = t + f / 30;
  return (
    <AbsoluteFill style={{ backgroundColor: "#140c07" }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <GlobalDefs />
        {v === "boot" && (
          <g>
            <g transform="translate(160,300) scale(1.25)"><Boot id="a" tag /></g>
            <g transform="translate(60,1150) scale(0.7)"><Boot id="b" tone={0} drip={0.45} /></g>
            <g transform="translate(560,1150) scale(0.7)"><Boot id="c" wings={0.8} eyes={1} smile={1} /></g>
          </g>
        )}
        {v === "bench" && <BenchSet t={tt} cam={{ x: 540, y: 960, s: 1 }} boot={{ tone: 1, tag: true }} />}
      </svg>
    </AbsoluteFill>
  );
};
