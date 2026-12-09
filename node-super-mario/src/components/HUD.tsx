import React from "react";
import { useCurrentFrame } from "remotion";
import { FPS, W, clamp, linKeys } from "../lib";
import { T } from "./World";

const fmt = (n: number) => Math.round(n).toLocaleString("da-DK");
const roll = (t: number, steps: [number, number][]) => linKeys(t, steps.flatMap(([tt, v], i) => (i === 0 ? [[tt, v]] : [[tt, steps[i - 1][1]], [tt + 0.9, v]])) as [number, number][]);

/** spil-HUD øverst: liv, likes, ure, kroner, verden */
export const HUD: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const vis = clamp((t - 4.6) / 0.4) * (1 - clamp((t - T.outro) / 0.3));
  if (vis <= 0) return null;
  const likes = roll(t, [[0, 0], [T.likes1, 25000], [T.likes2, 1200000]]);
  const ure = roll(t, [[0, 0], [T.ure1 + 0.3, 5], [T.ure2 + 0.3, 12]]);
  const kr = t < T.giz ? roll(t, [[0, 0], [T.skejs1, 10000], [T.skejs2, 50000]]) : t < T.n25 ? Math.max(0, 50000 * (1 - clamp((t - T.giz) / 0.4))) : t < T.to1 ? 25 : t < T.nuller ? 250 : 2500;
  const lives = (t > T.ned1 && t < T.rejs1) || (t > T.ned2 && t < T.rejs2) ? 2 : 3;
  const world = t < 16.3 ? "1-1" : t < 30.7 ? "1-2" : "1-3";
  const flash = (tt: number) => clamp(1 - (t - tt) / 0.5) * (t >= tt ? 1 : 0);
  const kf = Math.max(flash(T.skejs1), flash(T.skejs2), flash(T.nuller));
  const red = t > T.giz && t < T.giz + 0.8;
  const lf = Math.max(flash(T.likes1), flash(T.likes2));
  const uf = Math.max(flash(T.ure1 + 0.3), flash(T.ure2 + 0.3));
  const cell = (label: string, val: string, f: number, col = "#f4f1ea"): React.ReactNode => (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", transform: `scale(${1 + f * 0.25})` }}>
      <div style={{ fontFamily: "SpaceMonoB", fontSize: 22, color: "#9fb0d0", letterSpacing: 3 }}>{label}</div>
      <div style={{ fontFamily: "SpaceMonoB", fontSize: 38, color: col, textShadow: `0 0 ${10 + f * 20}px rgba(255,214,107,${0.3 + f * 0.6}), 0 3px 8px #000` }}>{val}</div>
    </div>
  );
  return (
    <div style={{ position: "absolute", top: 54, left: 40, width: W - 80, display: "flex", justifyContent: "space-between", opacity: vis * 0.95 }}>
      {cell("NODE", `♥×${lives}`, flash(T.rejs1) + flash(T.rejs2), lives < 3 ? "#ff5a6a" : "#ff8aa8")}
      {cell("LIKES", fmt(likes).padStart(7, "0"), lf)}
      {cell("URE", `⌚${String(Math.round(ure)).padStart(2, "0")}`, uf, "#ffd66b")}
      {cell("KR", fmt(kr), kf, red ? "#ff3d5a" : "#7dff9a")}
      {cell("VERDEN", world, 0)}
    </div>
  );
};
