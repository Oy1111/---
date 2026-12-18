// TopGunn ft. Benjamin Hav – "Nik & Jay" som ENGANGSKAMERAET (55,57 s loop-edit, præcis 22 takter ved 95 BPM) i Remotion.
// Hele billedet tegnes af ../nikjay-scene.js (samme fil som nikjay.html): Sankt Hans skudt på et engangskamera. Hver linje er et
// fremkaldt foto med blitz, orange datostempel og tusch, der lander i en bunke på et strandhåndklæde, mens lyset går fra
// eftermiddag over bålnat til solopgang. Fotomotiverne ligger i ../nj-fotos.js, og det ene rigtige foto (fra musikvideoen) i
// assets/nikjay-foto.jpg. Ret dér, `npm run sync` kopierer. Lyden er kun sang-uddraget, ingen SFX.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 1667 / 30; // præcis 88 beats (22 takter) ved 95 BPM -> sømløst loop
export const DURATION = Math.round(TOTAL_S * FPS);

export const NikJay: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "nj-tekst.js", "nj-fotos.js", "nikjay-scene.js"]} factory="NikJayScene" />
    <Audio src={staticFile("nikjay-lyd.m4a")} />
  </AbsoluteFill>
);
