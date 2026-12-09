import React from "react";
import { AbsoluteFill } from "remotion";
import { Defs, Noah, NoahBack, Bro } from "./world/Noah";
export const Lab: React.FC = () => (
  <AbsoluteFill style={{ background: "#1b2c57" }}>
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Defs />
      <g transform="translate(300,1200) scale(.9)"><Noah t={1} armR={{ a: 150, b: 40, item: "cig", open: false }} ember={0.5} mouth="smirk" /></g>
      <g transform="translate(800,1200) scale(.9)"><Noah t={1} hood={1} armR={{ a: 40, b: 110, item: "phone" }} phoneGlow={1} look={0.5} eyes="wide" mouth="o" /></g>
      <g transform="translate(300,1900) scale(.6)"><NoahBack t={1} /></g>
      <g transform="translate(600,1900) scale(.6)"><NoahBack t={1} hood={1} /></g>
      <g transform="translate(900,1900) scale(.6)"><Bro t={1} armUp={1} /></g>
    </svg>
  </AbsoluteFill>
);
