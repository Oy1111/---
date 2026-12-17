// Carmon – "Præsident" (54,6 s loop-edit, sangen 0:11,81–1:06,44 = vers 1 + omkvæd + uh-uh, præcis 33 takter) i Remotion.
// Hele billedet tegnes af ../praesident-scene.js (samme fil som praesident.html): glat 404-nat-gradient (N11/N14) med
// København om natten, rim-light-silhuetter, marmor-tekst med rød-pink kursiv accent, én bogstavelig scene pr. linje,
// titel, outro og RAPFRADK-vandmærket. Ret dér, `npm run sync` kopierer. Lyden er kun sang-uddraget, ingen SFX.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 1639 / 30; // præcis 132 beats ved 145 BPM -> sømløst loop
export const DURATION = Math.round(TOTAL_S * FPS);

export const Praesident: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "praesident-tekst.js", "praesident-scene.js"]} factory="PraesidentScene" />
    <Audio src={staticFile("praesident-lyd.m4a")} />
  </AbsoluteFill>
);
