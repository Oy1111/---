import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, beatPulse, clamp, easeOut, hitAmt } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { WorldDefs } from "./world/Defs";
import { World, T } from "./world/World";
import { camAt, SY } from "./world/Camera";
import { lineStart, LINES } from "./data/timing";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const W = 1080, H = 1920;

const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const op = clamp((t - 0.15) / 0.4) * (1 - clamp((t - 2.6) / 0.35));
  if (op <= 0) return null;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 250, opacity: op }}>
      <div style={{ fontFamily: "Anton", fontSize: 170, color: "#f4f1ea", letterSpacing: 50, paddingLeft: 50, textShadow: "0 8px 24px #000" }}>S1</div>
      <div style={{ width: 300 * easeOut((t - 0.4) / 0.6), height: 5, background: "#ff7a1a", margin: "8px 0 16px", boxShadow: "0 0 18px #ff7a1a" }} />
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 96, color: "#ffb35c", textShadow: "0 0 26px rgba(255,120,30,.6), 0 6px 16px #000" }}>Halloween</div>
    </AbsoluteFill>
  );
};

const EndTag: React.FC<{ t: number }> = ({ t }) => {
  const k = easeOut((t - (T.fin + 0.15)) / 0.5);
  if (k <= 0) return null;
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 260, opacity: k }}>
      <div style={{ fontFamily: "Anton", fontSize: 64, color: "#f4f1ea", letterSpacing: 30, paddingLeft: 30, textShadow: "0 4px 14px #000" }}>S1</div>
      <div style={{ width: 120, height: 4, background: "#ff7a1a", margin: "10px 0 12px" }} />
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 52, color: "#ffb35c", textShadow: "0 4px 14px #000" }}>Halloween</div>
    </AbsoluteFill>
  );
};

export const HalloweenVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const { cx, cy, z } = camAt(t);
  const h = hitAmt(t);
  const hook = t >= lineStart(13) && t < lineStart(15) ? 2.2 : 1;
  const zz = z * (1 + beatPulse(t) * 0.007 * hook + h * 0.03);
  const shake = h * 10;
  // L8 "stiv": kameraet vugger
  const drunk = clamp((t - lineStart(8)) / 0.4) * (1 - clamp((t - (LINES[8][LINES[8].length - 1].t + 0.3)) / 0.4));
  const rot = drunk * Math.sin(t * 1.9) * 2.6;
  // whip-pan blur ved store kameraspring
  const v = Math.hypot(camAt(t + 1 / FPS).cx - cx, camAt(t + 1 / FPS).cy - cy) * z;
  const blur = Math.min(10, Math.max(0, v - 40) / 14);
  return (
    <AbsoluteFill style={{ backgroundColor: "#05030a" }}>
      <Audio src={staticFile("halloween.mp3")} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, filter: blur > 0.5 ? `blur(${blur}px)` : undefined }}>
        <WorldDefs />
        <g transform={`translate(${540 + Math.sin(f * 2.3) * shake},${SY + Math.cos(f * 1.7) * shake}) rotate(${rot}) scale(${zz}) translate(${-cx},${-cy})`}>
          <World t={t} />
        </g>
      </svg>
      {drunk > 0 && <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 40%, rgba(40,0,20,.45) 100%)", opacity: drunk }} />}
      <IntroTitle t={t} />
      <Lyrics />
      <EndTag t={t} />
      <FX />
    </AbsoluteFill>
  );
};
