import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { FPS } from "./lib";
import { GlobalDefs } from "./world/fx";
import { SCENES } from "./scenes";
import { Captions } from "./components/Captions";
import { FX } from "./components/FX";

export const DURATION = 55 * FPS;

export const TimberlandsVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const sc = SCENES.find(([a, b]) => t >= a && t < b) ?? SCENES[SCENES.length - 1];
  const Comp = sc[3];
  return (
    <AbsoluteFill style={{ backgroundColor: "#0a0604" }}>
      <Audio src={staticFile("timberlands.mp3")} />
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <GlobalDefs />
        <Comp t={t} />
      </svg>
      <FX />
      <Captions now={t} hide={t > 50.55} />
    </AbsoluteFill>
  );
};
