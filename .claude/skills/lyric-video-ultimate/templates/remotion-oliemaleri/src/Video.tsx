import React, { useCallback } from "react";
import { AbsoluteFill, staticFile, useCurrentFrame, Sequence } from "remotion";
import { Audio } from "@remotion/media";
import { PaintCanvas } from "./PaintCanvas";
import { makeFrame, flashAt, TOTAL } from "./scenes";
import { Lyrics } from "./components/Lyrics";
import { Outro } from "./components/Outro";
// outroen (kunstner/titel + LIKE/FØLG/SKRIV) starter her – sæt efter sidste sungne ord
const OUTRO_AT = TOTAL - 2.3;
import { BEATS, LINES } from "./data/timing";
import { clamp } from "./paint/util";

export const FPS = 30;
export const DURATION = Math.round(TOTAL * FPS);

// slag: nøgleord giver et lille kamera-punch
const HITS: number[] = LINES.flat().filter((w) => w.key).map((w) => w.t);
const beatPulse = (t: number) => {
  let p = 0;
  for (const b of BEATS) { const d = t - b; if (d >= 0 && d < 0.3) p = Math.max(p, Math.exp(-d * 12)); }
  return p;
};
const hitAmt = (t: number) => {
  let p = 0;
  for (const h of HITS) { const d = t - h; if (d >= 0 && d < 0.4) p = Math.max(p, Math.exp(-d * 9)); }
  return p;
};

export const Outside: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const make = useCallback((tt: number) => {
    const z = 1 + beatPulse(tt) * 0.006 + hitAmt(tt) * 0.018;
    const h = hitAmt(tt);
    return makeFrame(tt, { zoom: z, sx: Math.sin(tt * 53) * h * 5, sy: Math.cos(tt * 41) * h * 5 });
  }, []);
  const fl = flashAt(t);
  return (
    <AbsoluteFill style={{ background: "#07090f" }}>
      <Sequence from={0}>
        <Audio src={staticFile("song_cut.wav")} />
      </Sequence>
      <PaintCanvas make={make} />
      {fl > 0.01 && <AbsoluteFill style={{ background: "#fff6e0", opacity: clamp(fl) }} />}
      <Lyrics now={t} hide={(tt) => tt >= OUTRO_AT} />
      <Outro now={t} at={OUTRO_AT} />
    </AbsoluteFill>
  );
};
