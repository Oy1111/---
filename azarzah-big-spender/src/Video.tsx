import React, { useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { renderAt } from "./scene";
import { AUDIO_OFFSET, DURATION_S } from "./timing";

export const FPS = 30;
export const DURATION = Math.round(DURATION_S * FPS);

const fontsPromise = (async () => {
  const faces = [
    new FontFace("Anton", `url(${staticFile("Anton.woff2")})`),
    new FontFace("Playfair", `url(${staticFile("PlayfairItalic.woff2")})`, { style: "italic" }),
  ];
  for (const f of faces) {
    await f.load();
    document.fonts.add(f);
  }
})();

export const BigSpender: React.FC = () => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const ref = useRef<HTMLCanvasElement>(null);
  const [handle] = useState(() => delayRender("fonte"));
  const [ready, setReady] = useState(false);
  useLayoutEffect(() => {
    fontsPromise.then(() => {
      setReady(true);
      continueRender(handle);
    });
  }, [handle]);
  useLayoutEffect(() => {
    if (!ready || !ref.current) return;
    const c = ref.current.getContext("2d")!;
    renderAt(c, frame / FPS);
  }, [frame, ready]);
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <Audio
        src={staticFile("bigspender.mp3")}
        trimBefore={Math.round(AUDIO_OFFSET * FPS)}
        volume={(f) => Math.min(1, Math.max(0, (DURATION - f) / (1.6 * FPS)))}
      />
      <canvas ref={ref} width={width} height={height} style={{ width: "100%", height: "100%" }} />
    </AbsoluteFill>
  );
};
