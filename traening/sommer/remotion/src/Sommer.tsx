// Jakob Theander – "Sommer" (55 s lyric-edit, sangen 0:18,5–1:13,5 = vers 1 + omkvæd ×2) i Remotion.
// Hele billedet tegnes af ../sommer-scene.js (samme fil som sommer.html): lys sommer-filt-collage (N06) med papirdukker,
// filt-sol, sticker-tekst, én bogstavelig scene pr. linje, outro og RAPFRADK-vandmærket.
// Ret dér, `npm run sync` kopierer. Lyden er sang-uddraget + vores egne syntetiske lydeffekter (sommer-lyd.m4a).
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 55;
export const DURATION = Math.round(TOTAL_S * FPS);

export const Sommer: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "sommer-tekst.js", "sommer-scene.js"]} factory="SommerScene" />
    <Audio src={staticFile("sommer-lyd.m4a")} />
  </AbsoluteFill>
);
