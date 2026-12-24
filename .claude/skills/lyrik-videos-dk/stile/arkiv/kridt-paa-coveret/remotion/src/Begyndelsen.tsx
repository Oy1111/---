// Ukendt Kunstner – "Begyndelsen" (55 s lyric-edit, sangen 0:40,75–1:35,75 = vers-linje 1–18) i Remotion.
// Hele billedet tegnes af ../begyndelsen-scene.js (samme fil som begyndelsen.html): mørkekammer-intro med coveret,
// derefter hvidt kridt på coverets grå væg, én bogstavelig scene pr. linje, rød accent, outro og RAPFRADK-vandmærket.
// Ret dér, `npm run sync` kopierer. Lyden er sang-uddraget + vores egne syntetiske lydeffekter (begyndelsen-lyd.m4a).
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 55;
export const DURATION = Math.round(TOTAL_S * FPS);

export const Begyndelsen: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "begyndelsen-tekst.js", "begyndelsen-scene.js"]} factory="BegyndelsenScene" />
    <Audio src={staticFile("begyndelsen-lyd.m4a")} />
  </AbsoluteFill>
);
