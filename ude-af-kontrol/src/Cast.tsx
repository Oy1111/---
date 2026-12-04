import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { WorldDefs } from "./world/Defs";
import { Man } from "./world/People";
import { MUNKEN, BALKEN, ENGLANDO } from "./world/World";

/** Testbillede: de tre portrætfigurer tæt på (som pressefotoet) */
export const Cast: React.FC = () => {
  const t = useCurrentFrame() / 30;
  return (
    <AbsoluteFill style={{ background: "#d8d4ce" }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <WorldDefs />
        <g transform="translate(540,1900) scale(1.5) translate(-540,-1000)">
          <Man id="c-b" st={BALKEN} x={540} y={1250} s={1} pose="stand" t={t} smile={0.1} />
          <Man id="c-e" st={ENGLANDO} x={250} y={1300} s={1} pose="stand" t={t + 1} smile={0.1} turn={0.2} />
          <Man id="c-m" st={MUNKEN} x={830} y={1300} s={1} pose="stand" t={t + 2} smile={0.2} turn={-0.2} />
        </g>
      </svg>
    </AbsoluteFill>
  );
};
