import React from "react";
import { AbsoluteFill } from "remotion";
import { WorldDefs } from "./world/Defs";
import { Figure, LOOK } from "./world/Figure";
export const Lab: React.FC = () => (
  <AbsoluteFill style={{ background: "#2a2030" }}>
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <WorldDefs />
      <rect width={1080} height={1920} fill="#3a2a3a" />
      <Figure id="a" x={200} y={900} s={0.75} look={LOOK.s1} t={1} holdF="phone" armF={[60, -560]} face={0.7} />
      <Figure id="b" x={560} y={900} s={0.75} look={LOOK.witch} t={1} flip face={0.8} smile={0.8} holdF="point" armF={[250, -660]} />
      <Figure id="c" x={880} y={900} s={0.75} look={LOOK.devil} t={1} face={0.5} />
      <Figure id="d" x={200} y={1850} s={0.75} look={LOOK.cat} t={1} walk={1} face={0.3} />
      <Figure id="e" x={560} y={1850} s={0.75} look={LOOK.g3} t={1} silhouette rim="#7ab0ff" face={0.6} />
      <Figure id="f" x={860} y={1850} s={0.75} look={LOOK.s1} t={1} sit holdF="lighter" armF={[60, -860]} face={0.8} />
    </svg>
  </AbsoluteFill>
);
