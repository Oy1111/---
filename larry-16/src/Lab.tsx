import { AbsoluteFill } from "remotion";
import { EngraveDefs } from "./Engrave";
import { LarryDefs, LarryFront, LarryProfile } from "./world/Larry";
export const Lab: React.FC = () => (
  <AbsoluteFill style={{ background: "#efe6cf" }}>
    <svg width={1080} height={1920}>
      <defs>
        <EngraveDefs id="eg" ink="#1f3a6b" />
        <LarryDefs />
        <radialGradient id="bgv" cx="0.5" cy="0.4" r="0.7"><stop offset="0" stopColor="#fff" /><stop offset="1" stopColor="#bbb" /></radialGradient>
      </defs>
      <g filter="url(#eg)">
        <rect x={0} y={0} width={1080} height={1920} fill="url(#bgv)" />
        <LarryFront x={540} y={700} s={1.3} t={0.5} talk={0.5} smile={0.4} />
        <LarryProfile x={540} y={1450} s={1} t={0.5} />
      </g>
    </svg>
  </AbsoluteFill>
);
