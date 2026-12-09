import React, { useLayoutEffect, useRef } from "react";
import { useCurrentFrame } from "remotion";
import { renderPainted, Painted } from "./paint/engine";

/** Maler en scene pr. frame: scenen leverer base (glat) + top (skarpe lys), motoren lægger penselstrøg imellem. */
export const PaintCanvas: React.FC<{ make: (t: number) => Painted }> = ({ make }) => {
  const ref = useRef<HTMLCanvasElement>(null);
  const frame = useCurrentFrame();
  useLayoutEffect(() => {
    if (!ref.current) return;
    renderPainted(ref.current, frame, make(frame / 30));
  }, [frame, make]);
  return <canvas ref={ref} width={1080} height={1920} style={{ position: "absolute", inset: 0, width: 1080, height: 1920 }} />;
};
