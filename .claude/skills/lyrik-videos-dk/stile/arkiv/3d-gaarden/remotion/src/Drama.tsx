// ZK feat. Sivas – "Drama" (55 s lyric-edit, sangen 11,05–66,05 s) i Remotion.
// Hele billedet tegnes af ../drama-scene.js (samme fil som drama.html): 3D-gården ved skumring/nat,
// guld-tekst fra coveret, politi-lys, tidsforløb på "hver dag" og outro. Ret dér, `npm run sync` kopierer.
// Lyden er sang-uddraget + vores egne syntetiske lydeffekter (drama-lyd.m4a).
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 55;
export const DURATION = Math.round(TOTAL_S * FPS);

export const Drama: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "drama-tekst.js", "drama-scene.js"]} factory="DramaScene" />
    <Audio src={staticFile("drama-lyd.m4a")} />
  </AbsoluteFill>
);
