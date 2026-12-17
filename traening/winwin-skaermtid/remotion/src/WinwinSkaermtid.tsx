// Noah Carter – "winwin" som SKÆRMTID (54,0 s loop-edit, præcis 36 takter ved 160 BPM) i Remotion.
// Hele billedet tegnes af ../skaerm-scene.js (samme fil som skaermtid.html): hele sangen foregår på Noahs telefon gennem et døgn,
// og hver linje bliver til en app-pointe med dobbelt betydning (Indstilling: win-win, Gud i Beskeder, kompas-appen, gruppechatten
// "Shabsne", gentag-knappen = recidiv, autokorrektur "ark" -> "art", 2200 København N ...). Klistermærker med hvid kant springer ud
// af skærmen. Ret dér, `npm run sync` kopierer. Lyden er kun sang-uddraget, ingen SFX.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 1620 / 30; // præcis 144 beats (36 takter) ved 160 BPM -> sømløst loop
export const DURATION = Math.round(TOTAL_S * FPS);

export const WinwinSkaermtid: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene
      scripts={["fin.js", "winwin-tekst.js", "assets/winwin-foto.js", "assets/winwin-bg.js", "skaerm-scene.js"]}
      factory="SkaermScene"
    />
    <Audio src={staticFile("winwin-lyd.m4a")} />
  </AbsoluteFill>
);
