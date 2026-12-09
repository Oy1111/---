import React, { useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, Html5Audio, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
// Motoren er ren canvas-JS (samme kode bruges af dev.html til hurtige stills).
// @ts-expect-error – JS-modul uden typer
import { init, renderAt, TOTAL, SONG_OFFSET } from "./engine/engine.js";

let ready: Promise<void> | undefined;

export const FPS = 30;
export const DURATION = Math.round((TOTAL as number) * FPS);

export const Chicagenhagen: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ref = useRef<HTMLCanvasElement>(null);
  const [handle] = useState(() => delayRender("motor"));
  const [loaded, setLoaded] = useState(false);
  const released = useRef(false);

  useLayoutEffect(() => {
    if (!ready) ready = init((p: string) => staticFile(p)) as Promise<void>;
    ready.then(() => setLoaded(true));
  }, []);

  // tegn billedet synkront; slip delayRender først når første billede er tegnet
  useLayoutEffect(() => {
    if (!loaded || !ref.current) return;
    const ctx = ref.current.getContext("2d")!;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    renderAt(ctx, frame / fps);
    if (!released.current) { released.current = true; continueRender(handle); }
  }, [frame, fps, loaded, handle]);

  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill style={{ background: "#0b1411" }}>
      <canvas ref={ref} width={1080} height={1920} style={{ width: "100%", height: "100%" }} />
      <Html5Audio
        src={staticFile("song.mp3")}
        trimBefore={Math.round((SONG_OFFSET as number) * fps)}
        volume={(f) => interpolate(f, [0, 6, durationInFrames - 40, durationInFrames], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}
      />
    </AbsoluteFill>
  );
};
