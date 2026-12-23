// RAPPER-FOTO i Remotion: elefanthue der trækkes ned/op over statuen (R1), filmisk musikvideo bag muren (R2), outro på muren.
// Selve billedet laves af ../rapper-foto-scene.js (samme fil som rapper-foto.html) -> ret dér, `npm run sync` kopierer.
// Skift til rapperens eget foto: læg udklip + ansigt-JSON (fra ansigt.py) i ../assets og ret CFG.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = (20 * 60) / 90; // 20 slag ved 90 BPM = 13,33 s
export const DURATION = Math.round(TOTAL_S * FPS);

const CFG = { udklip: "assets/buste_udklip.png", ansigt: "assets/buste.json" };

export const RapperFoto: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "foto.js", "rapper-foto-scene.js"]} factory="RapperFotoScene" cfg={CFG} />
    <Audio src={staticFile("beat8.wav")} />
  </AbsoluteFill>
);
