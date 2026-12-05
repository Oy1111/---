import React from "react";
import { AbsoluteFill, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, beatPulse, clamp, easeOut, hitAmt } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { WorldDefs } from "./world/Defs";
import { World } from "./world/World";
import { camAt, SY } from "./world/Camera";
import { T } from "./world/T";
import { OFFSET } from "./data/timing";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const W = 1080, H = 1920;

const Title: React.FC<{ t: number; a: number; y: number }> = ({ t, a, y }) => {
  const k = (d: number, dur = 0.4) => easeOut((t - a - d) / dur);
  return (
    <div style={{ position: "absolute", top: y, width: "100%", textAlign: "center" }}>
      <div style={{ fontFamily: "Anton", fontSize: 92, color: "#eef2fa", letterSpacing: 30, paddingLeft: 30, textShadow: "0 8px 22px #000", opacity: k(0), transform: `translateY(${(1 - k(0)) * 20}px)` }}>CARMON × GILLI</div>
      <div style={{ width: 260 * k(0.15, 0.5), height: 5, background: "linear-gradient(90deg,#8a93a6,#ffffff,#8a93a6)", margin: "14px auto 18px" }} />
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 104, color: "#dfe6f2", textShadow: "0 6px 18px #000", opacity: k(0.25) }}>Plat eller krone</div>
    </div>
  );
};

export const PEKVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const { cx, cy, z } = camAt(t);
  const h = hitAmt(t);
  const zz = z * (1 + beatPulse(t) * 0.008 + h * 0.03);
  const shake = h * 10;
  // intro-titel (over første linje, nederst) og slut-titel
  const introOp = clamp(t / 0.2) * (1 - clamp((t - 2.6) / 0.4));
  const endOp = clamp((t - (T.born - 0.3)) / 0.3);
  return (
    <AbsoluteFill style={{ backgroundColor: "#05060a" }}>
      <Audio
        src={staticFile("pek_full.mp3")}
        trimBefore={Math.round(OFFSET * FPS)}
        volume={(fr) => interpolate(fr, [0, 4, DURATION - 14, DURATION], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}
      />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <WorldDefs />
        <g transform={`translate(${540 + Math.sin(f * 2.3) * shake},${SY + Math.cos(f * 1.7) * shake}) scale(${zz}) translate(${-cx},${-cy})`}>
          <World t={t} cx={cx} cy={cy} zc={z} />
        </g>
      </svg>
      <Lyrics />
      {introOp > 0 && (
        <AbsoluteFill style={{ opacity: introOp }}>
          <Title t={t} a={0.05} y={1420} />
        </AbsoluteFill>
      )}
      {endOp > 0 && (
        <AbsoluteFill style={{ opacity: endOp }}>
          <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.65) 100%)" }} />
          <Title t={t} a={T.born - 0.3} y={1440} />
        </AbsoluteFill>
      )}
      <FX />
    </AbsoluteFill>
  );
};
