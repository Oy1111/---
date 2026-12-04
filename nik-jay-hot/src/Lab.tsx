import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { Him, Her } from "./world/People";
export const Lab: React.FC = () => {
  const f = useCurrentFrame();
  const t = 1 + f;
  return (
    <AbsoluteFill style={{ background: "#3a4a6a" }}>
      <svg width={1080} height={1920}>
        <g transform="translate(290,520) scale(9)"><Her id="h1" t={t} smile={f % 3 === 0 ? 0.9 : 0.2} wind={f % 2} glitter={1} /></g>
        <g transform="translate(800,520) scale(9)"><Him id="m1" t={t} smile={f % 3 === 0 ? 0.9 : 0.2} shades={f % 2} /></g>
        <g transform="translate(540,1500) scale(9)"><Her id="h2" t={t} smile={0.6} armsUp={1} sway={0.5} sweat={1} /></g>
      </svg>
    </AbsoluteFill>
  );
};
