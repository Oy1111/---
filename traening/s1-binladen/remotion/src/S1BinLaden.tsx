// S1 – "Bin Laden" som SKAKBRÆTTET (56,93 s loop-edit, præcis 28 takter ved 118 BPM) i Remotion.
// Hele billedet tegnes af ../skak-scene.js (samme fil som binladen.html): ét natligt skakparti på et sort marmorbræt under én
// spotlight. S1 er den sorte konge, alle andre er hvide brikker, og hver linje er et træk med dobbelt betydning (frozen = is,
// strapped = læderrem om foden, retten = dommerhammer, 13 = træk 13, snak på mit navn = SKAK, udeby's = ud over brættets kant).
// Ret dér, `npm run sync` kopierer. Lyden er kun sang-uddraget, ingen SFX.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 1708 / 30; // præcis 112 beats (28 takter) ved 118 BPM -> sømløst loop
export const DURATION = Math.round(TOTAL_S * FPS);

export const S1BinLaden: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "binladen-tekst.js", "skak-scene.js"]} factory="SkakScene" />
    <Audio src={staticFile("binladen-lyd.m4a")} />
  </AbsoluteFill>
);
