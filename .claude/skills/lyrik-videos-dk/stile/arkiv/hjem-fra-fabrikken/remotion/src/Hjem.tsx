// Andreas Odbjerg – "Hjem fra fabrikken" (54,0 s loop-edit = vers 1 uden de gentagne linjer + hele omkvæd 1, præcis 27 takter) i Remotion.
// Hele billedet tegnes af ../hjem-scene.js (samme fil som hjem.html): piktogram på creme-papir med koboltblå accent fra coverets
// kedeldragt, én bogstavelig scene pr. linje, delt tekst over lyskanter, medarbejderkortet som titel, outro og RAPFRADK-vandmærket.
// Ret dér, `npm run sync` kopierer. Lyden er kun sang-uddraget, ingen SFX.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 1620 / 30; // præcis 108 beats (27 takter) ved 120 BPM -> sømløst loop
export const DURATION = Math.round(TOTAL_S * FPS);

export const Hjem: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "hjem-tekst.js", "assets/andreas-foto.js", "hjem-scene.js"]} factory="HjemScene" />
    <Audio src={staticFile("hjem-lyd.m4a")} />
  </AbsoluteFill>
);
