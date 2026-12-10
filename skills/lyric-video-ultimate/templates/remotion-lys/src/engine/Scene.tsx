import React from "react";
import { LightDefs } from "./Light";

/** Props alle scener får: t = global tid, lt = tid siden scenens start, dur = scenens længde, v = variant (hook 2). */
export type SP = { t: number; lt: number; dur: number; v?: number };

export type CamT = { z?: number; x?: number; y?: number; rot?: number };

/** Fuld 1080x1920 svg med fælles defs */
export const Frame: React.FC<{ children: React.ReactNode; bg?: string }> = ({ children, bg }) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0, background: bg }}>
    <LightDefs />
    {children}
  </svg>
);

/** Kamera: zoom z omkring punktet (x, y) (standard midten), let rotation */
export const Cam: React.FC<{ c: CamT; d?: number; children: React.ReactNode }> = ({ c, d = 1, children }) => {
  const z = 1 + ((c.z ?? 1) - 1) * d;
  const x = 540 + ((c.x ?? 540) - 540) * d;
  const y = 960 + ((c.y ?? 960) - 960) * d;
  const r = (c.rot ?? 0) * d;
  return <g transform={`translate(540,960) rotate(${r}) scale(${z}) translate(${-x},${-y})`}>{children}</g>;
};

/** håndholdt vugge (små sinus-bevægelser) */
export const handheld = (t: number, amt = 1, cx = 540, cy = 960) => ({
  x: cx + Math.sin(t * 0.9) * 6 * amt + Math.sin(t * 2.3) * 2 * amt,
  y: cy + Math.cos(t * 0.7) * 5 * amt,
  rot: Math.sin(t * 0.5) * 0.25 * amt,
});
