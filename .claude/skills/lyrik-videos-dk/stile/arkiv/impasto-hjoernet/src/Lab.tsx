import React, { useCallback } from "react";
import { AbsoluteFill } from "remotion";
import { PaintCanvas } from "./PaintCanvas";
import { drawCorner, cornerCam } from "./scenes/corner";
import { rain } from "./paint/kit";

export const Lab: React.FC = () => {
  const make = useCallback((t: number) => {
    const w = { night: 1, rain: 0.8, sun: 0, snow: 0, warm: 0 };
    return {
      base: (ctx: CanvasRenderingContext2D) => drawCorner(ctx, t, cornerCam(t, 0), w, { breathAt: [0.2] }),
      top: (ctx: CanvasRenderingContext2D) => rain(ctx, t, w.rain),
    };
  }, []);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <PaintCanvas make={make} />
    </AbsoluteFill>
  );
};
