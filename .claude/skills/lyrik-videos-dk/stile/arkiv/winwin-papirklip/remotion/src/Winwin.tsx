// Noah Carter – "winwin" (54,0 s loop-edit = omkvædets 2. halvdel + hele vers 1 + et helt omkvæd, præcis 36 takter ved 160 BPM) i Remotion.
// Hele billedet tegnes af ../winwin-scene.js (samme fil som winwin.html): sort-hvid collage af revne fotostrimler fra musikvideoens
// thumbnail + papirklip på sort, rød accent, én bogstavelig scene pr. linje, delt tekst over lyskanter, titel + outro og RAPFRADK-vandmærket.
// Ret dér, `npm run sync` kopierer. Lyden er kun sang-uddraget, ingen SFX.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 1620 / 30; // præcis 144 beats (36 takter) ved 160 BPM -> sømløst loop
export const DURATION = Math.round(TOTAL_S * FPS);

export const Winwin: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "winwin-tekst.js", "assets/winwin-foto.js", "winwin-scene.js"]} factory="WinScene" />
    <Audio src={staticFile("winwin-lyd.m4a")} />
  </AbsoluteFill>
);
