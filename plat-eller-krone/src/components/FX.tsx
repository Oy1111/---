import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { FLASHES, HITS } from "../data/timing";
import { FPS, H, W } from "../lib";

/** Tegneserie-render: korn/scanlines slås fra (efterbehandlingen tilføjer papir + raster) */
const COMIC = false;

/** Efterbehandling: flash på hits, sorte dips ved klip, vignette, korn, scanlines. */
export const FX: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  let flash = 0;
  for (const [ft, s, dec] of FLASHES) {
    const k = t - ft;
    if (k >= 0 && k < dec) flash = Math.max(flash, s * (1 - k / dec));
  }
  const dip = 0;
  // RGB-split på kraftige hits
  let rgb = 0;
  for (const [ht, s] of HITS) {
    const k = t - ht;
    if (k >= 0 && k < 0.35 && s >= 0.6) rgb = Math.max(rgb, s * (1 - k / 0.35));
  }
  const seed = frame % 6;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,.72) 100%)" }} />
      {!COMIC && <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "overlay", opacity: 0.1 }}>
        <filter id={`grain${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width={W} height={H} filter={`url(#grain${seed})`} />
      </svg>}
      {false && <AbsoluteFill
        style={{
          backgroundImage: "repeating-linear-gradient(0deg, rgba(0,0,0,.12) 0px, rgba(0,0,0,.12) 1px, transparent 2px, transparent 4px)",
          opacity: 0.35,
        }}
      />}
      {rgb > 0 && <AbsoluteFill style={{ boxShadow: `inset ${rgb * 18}px 0 40px rgba(255,40,60,.35), inset ${-rgb * 18}px 0 40px rgba(40,200,255,.35)` }} />}
      {flash > 0 && <AbsoluteFill style={{ backgroundColor: "#eef4ff", opacity: flash, mixBlendMode: "screen" }} />}
      {dip > 0 && <AbsoluteFill style={{ backgroundColor: "#000", opacity: dip * 0.9 }} />}
    </AbsoluteFill>
  );
};
