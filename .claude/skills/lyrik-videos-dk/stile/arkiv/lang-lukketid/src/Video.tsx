import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import "./fonts";
import { C, FPS, clamp } from "./lib";
import { BEATS, CHUNKS, LINE_T } from "./data/timing";
import { Lyrics } from "./engine/Lyrics";
import { Hud, Iris } from "./engine/Hud";
import { Post } from "./engine/Post";
import { SP } from "./engine/Scene";
import { S1Gaden, S2Baglommen, S3Bane, S4Aartier, S5Stop, S6Top } from "./scenes/V1";
import { SCENES2 } from "./scenes/registry";

export const DURATION = 55 * FPS;
export const OUTRO = 49.3;

type Sc = { from: number; to: number; C: React.FC<SP>; tr?: "iris" | "flash" | "cut" | "white"; v?: number; red?: number };

const L = LINE_T;
const cut = (i: number) => L[i] - 0.06; // sceneskift lige før linjens første ord

export const SCENES: Sc[] = [
  { from: 0, to: cut(1), C: S1Gaden, tr: "iris" },
  { from: cut(1), to: cut(2), C: S2Baglommen, tr: "flash" },
  { from: cut(2), to: cut(3), C: S3Bane, tr: "iris" },
  { from: cut(3), to: cut(4), C: S4Aartier, tr: "flash" },
  { from: cut(4), to: cut(5), C: S5Stop, tr: "iris" },
  { from: cut(5), to: cut(6), C: S6Top, tr: "flash" },
  ...SCENES2(cut, OUTRO),
];

const Placeholder: React.FC<SP> = () => <AbsoluteFill style={{ background: "#05070c" }} />;
void Placeholder;

const beatPulse = (t: number) => {
  let v = 0;
  for (const b of BEATS) {
    const d = t - b;
    if (d >= 0 && d < 0.35) v = Math.max(v, Math.exp(-d * 10));
  }
  return v;
};

export const Smaating: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const idx = Math.max(0, SCENES.findIndex((s) => t >= s.from && t < s.to));
  const sc = SCENES[idx] ?? SCENES[SCENES.length - 1];
  const lt = t - sc.from;
  // overgange: iris lukker op ved scenens start; blitz ved flash-klip
  let iris = 0;
  let flash = 0;
  if (sc.tr === "iris") iris = Math.max(iris, 1 - clamp(lt / 0.22));
  const nx = SCENES[idx + 1];
  if (nx && nx.tr === "iris") iris = Math.max(iris, clamp((t - (sc.to - 0.14)) / 0.14));
  if (sc.tr === "flash") flash = Math.max(flash, 0.85 * Math.exp(-lt * 9));
  if (sc.tr === "white") flash = Math.max(flash, 1.0 * Math.exp(-lt * 3.2));
  const hook = t > L[12] - 0.1 && t < OUTRO;
  const bp = hook ? beatPulse(t) : beatPulse(t) * 0.35;
  const Comp = sc.C;
  return (
    <AbsoluteFill style={{ backgroundColor: C.ink }}>
      <Audio src={staticFile("smaating.mp3")} />
      <AbsoluteFill style={{ transform: `scale(${1 + bp * 0.012})` }}>
        <Comp t={t} lt={lt} dur={sc.to - sc.from} v={sc.v} />
      </AbsoluteFill>
      {t < OUTRO && <Lyrics chunks={CHUNKS} t={t} />}
      {t < OUTRO + 0.4 && <Hud t={t} shotStart={sc.from} shotNo={idx + 1} red={sc.red ?? 0} op={t < OUTRO ? 1 : 1 - (t - OUTRO) / 0.4} />}
      <Iris k={iris} />
      <Post frame={frame} flash={flash} />
    </AbsoluteFill>
  );
};
