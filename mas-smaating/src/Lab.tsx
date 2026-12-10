import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import "./fonts";
import { C, proj } from "./lib";
import { LightDefs, Moon, StarTrails } from "./engine/Light";
import { Sky, Street3D } from "./engine/City";
import { Figure, POSES } from "./engine/Figure";
import { Hud } from "./engine/Hud";
import { Lyrics } from "./engine/Lyrics";
import { Post } from "./engine/Post";

export const Lab: React.FC = () => {
  const f = useCurrentFrame();
  const t = 1.5 + f / 30;
  const cam = { x: 0, y: 1.5, z: -2 + t * 0.4, f: 1150, cx: 540, cy: 1060 };
  void proj;
  return (
    <AbsoluteFill style={{ background: C.ink }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <LightDefs />
        <Sky />
        <StarTrails px={760} py={330} t={t * 4} />
        <Moon x={760} y={330} r={46} />
        <Street3D cam={cam} t={t} />
        <Figure x={540} y={1700} s={0.62} pose={POSES.pockets} rim={C.amber} chain={0.8} />
      </svg>
      <Lyrics t={t} chunks={[{ t0: 0.5, t1: 9, words: [{ w: "Jeg'", t: 0.6, kind: "n" }, { w: "den", t: 0.8, kind: "it" }, { w: "bedst'", t: 1.0, kind: "key" }, { w: "og det' slet", t: 1.7, kind: "n" }] }]} />
      <Hud t={t} shotStart={0} shotNo={1} />
      <Post frame={f} />
    </AbsoluteFill>
  );
};
