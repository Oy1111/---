import React from "react";
import { AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import "./lib/fonts";
import { C, PaperDefs, rough, lin, ease, rng } from "./lib/paper";
import { Captions } from "./lib/captions";
import { CHUNKS, SCENES, TOTAL } from "./timeline";

export { TOTAL };

/** Papir-wipe ved sceneskift: et mørkeblåt ark med revet kant fejer op over billedet. */
const Wipe: React.FC<{ now: number; at: number; seed: number }> = ({ now, at, seed }) => {
  const k = lin(now, at - 0.28, at + 0.28);
  if (k <= 0 || k >= 1) return null;
  const y = 1920 + 260 - ease(k) * (1920 + 520 + 1920);
  const r = rng(seed);
  const top: [number, number][] = [];
  for (let x = -40; x <= 1120; x += 60) top.push([x, y + (r() - 0.5) * 60]);
  const bot: [number, number][] = [];
  for (let x = 1120; x >= -40; x -= 60) bot.push([x, y + 1920 + 260 + (r() - 0.5) * 60]);
  const d = rough([...top, ...bot], seed, 3, 18);
  return (
    <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
      <PaperDefs />
      <g filter="url(#sh4)">
        <path d={d} fill={C.blue1} />
        <path d={d} fill="none" stroke={C.cream} strokeOpacity={0.5} strokeWidth={3} />
      </g>
    </svg>
  );
};

export const Main: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const now = frame / fps;
  const active = SCENES.filter((s) => now >= s.from && now < s.to);
  const cuts = SCENES.slice(1).filter((s) => s.wipe !== false).map((s) => s.from);
  return (
    <AbsoluteFill style={{ background: C.night }}>
      {active.map((s, i) => {
        const Comp = s.C;
        return (
          <AbsoluteFill key={i}>
            <Comp now={now} t0={s.from} t1={s.to} />
          </AbsoluteFill>
        );
      })}
      {cuts.map((c, i) => (
        <Wipe key={i} now={now} at={c} seed={i + 3} />
      ))}
      <Captions chunks={CHUNKS} now={now} />
      {/* papirkorn + vignet */}
      <Img src={staticFile("tex/grain.png")} style={{ position: "absolute", inset: 0, width: 1080, height: 1920, mixBlendMode: "overlay", opacity: 0.55 }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 70% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%)" }} />
      <Audio src={staticFile("song.mp3")} />
    </AbsoluteFill>
  );
};
