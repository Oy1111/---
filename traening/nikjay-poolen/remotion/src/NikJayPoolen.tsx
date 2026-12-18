// TopGunn ft. Benjamin Hav – "Nik & Jay" som POOLEN (55,57 s loop-edit, præcis 22 takter ved 95 BPM) i Remotion.
// Hele billedet tegnes af ../poolen-scene.js (samme fil som poolen.html): en pool set lige oppefra gennem en sommerdag og -nat.
// Nøgleordene er oppustelige badebogstaver, der plasker ned i vandet, og hver linje bliver til badedyr, lys og bølger.
// Badedyrene og vinyl-looket ligger i ../pool-ting.js. Ret dér, `npm run sync` kopierer. Lyden er kun sang-uddraget, ingen SFX.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 1667 / 30; // præcis 88 beats (22 takter) ved 95 BPM -> sømløst loop
export const DURATION = Math.round(TOTAL_S * FPS);

export const NikJayPoolen: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "nj-tekst.js", "pool-ting.js", "poolen-scene.js"]} factory="PoolenScene" />
    <Audio src={staticFile("nikjay-lyd.m4a")} />
  </AbsoluteFill>
);
