// Gilli – "Baiana" (55 s lyric-edit, sangen 0:16,6–1:11,6) i Remotion.
// Hele billedet tegnes af ../baiana-scene.js (samme fil som baiana.html): et levende oliemaleri i coverets farver,
// Gilli-fotos med mund-sync, et malet motiv pr. linje, fjerkrone i omkvædet og outro. Ret dér, `npm run sync` kopierer.
// Lyden er sang-uddraget + vores egne syntetiske lydeffekter (baiana-lyd.m4a).
import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { CanvasScene } from "./CanvasScene";

export const FPS = 30;
export const TOTAL_S = 55;
export const DURATION = Math.round(TOTAL_S * FPS);

export const Baiana: React.FC = () => (
  <AbsoluteFill>
    <CanvasScene scripts={["fin.js", "baiana-tekst.js", "baiana-mund.js", "baiana-foto.js", "baiana-scene.js"]} factory="BaianaScene" />
    <Audio src={staticFile("baiana-lyd.m4a")} />
  </AbsoluteFill>
);
