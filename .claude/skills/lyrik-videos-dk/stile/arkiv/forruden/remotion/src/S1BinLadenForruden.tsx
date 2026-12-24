// S1 – "Bin Laden" som FORRUDEN (56,93 s loop-edit, præcis 28 takter ved 118 BPM) i Remotion.
// Hele billedet tegnes af ../forrude-scene.js (samme fil som forruden.html): førersædet om natten gennem en forrude, der dugger
// til, fryser og fejes af viskerne. Ting skrives med fingeren i duggen, og hver linje er noget i eller uden for bilen med dobbelt
// betydning (frozen = frost, strapped = selen klikker, vælter dem begge = viskeren fejer to p-bøder af, retten = blåt vejskilt,
// V12 = omdrejningstæller i rødt, en halv mil' = GPS, udeby's = byskilt med rød streg, beviser = kørekort med stempel INTET).
// Ret dér, `npm run sync` kopierer. Lyden er kun sang-uddraget, ingen SFX.
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 1708 / 30; // præcis 112 beats (28 takter) ved 118 BPM -> sømløst loop
export const DURATION = Math.round(TOTAL_S * FPS);

export const S1BinLadenForruden: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "binladen-tekst.js", "forrude-scene.js"]} factory="ForrudeScene" />
    <Audio src={staticFile("binladen-lyd.m4a")} />
  </AbsoluteFill>
);
