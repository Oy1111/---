// Noah Carter – "winwin" som NEONGADEN (54,0 s loop-edit, præcis 36 takter ved 160 BPM) i Remotion.
// Hele billedet tegnes af ../neon-scene.js (samme fil som neon.html): én lang, våd Nørrebro-gade om natten, kameraet glider fra
// facade til facade, og hver linje tænder et neonskilt, der viser ordet bogstaveligt. Teksten er selv neon og tænder ord for ord.
// Ret dér, `npm run sync` kopierer. Lyden er kun sang-uddraget, ingen SFX.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 1620 / 30; // præcis 144 beats (36 takter) ved 160 BPM -> sømløst loop
export const DURATION = Math.round(TOTAL_S * FPS);

export const WinwinNeon: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "winwin-tekst.js", "assets/winwin-foto.js", "neon-scene.js"]} factory="NeonScene" />
    <Audio src={staticFile("winwin-lyd.m4a")} />
  </AbsoluteFill>
);
