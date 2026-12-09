import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, H, W, beatPulse, clamp, easeOut, pulse } from "./lib";
import { LS, wt } from "./data/timing";
import { Lyrics } from "./components/Lyrics";
import { Defs } from "./world/Noah";
import { BrickDefs } from "./world/Env";
import { S0, S1, S2, S3, S4, S5, S6, S7, S8, S9, SP } from "./scenes/A";
import { S10, S11, S12, S13, S14, S15, S16, S17, S18 } from "./scenes/B";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;

// scene-start = linjestart (minus lidt for-rul), én scene pr. linje (S17 og S18 tager flere)
const SC: [number, React.FC<SP>][] = [
  [0, S0],
  [LS[1] - 0.12, S1],
  [LS[2] - 0.12, S2],
  [LS[3] - 0.12, S3],
  [LS[4] - 0.12, S4],
  [LS[5] - 0.12, S5],
  [LS[6] - 0.12, S6],
  [LS[7] - 0.12, S7],
  [LS[8] - 0.12, S8],
  [LS[9] - 0.12, S9],
  [LS[10] - 0.12, S10],
  [LS[11] - 0.12, S11],
  [LS[12] - 0.12, S12],
  [LS[13] - 0.12, S13],
  [LS[14] - 0.12, S14],
  [LS[15] - 0.12, S15],
  [LS[16] - 0.12, S16],
  [LS[17] - 0.12, S17],
  [LS[19] - 0.12, S18],
];
const XF = 0.16; // krydsfade

/** hits: zoom-punch + rystelse + RGB-split */
const HITS = (): [number, number][] => [
  [wt(1, "festen"), 0.6],
  [wt(4, "benzen"), 0.5],
  [wt(5, "rist"), 0.8],
  [wt(7, "kendis"), 0.6],
  [wt(9, "lam"), 0.5],
  [wt(10, "prada"), 0.6],
  [wt(12, "partytricks"), 0.5],
  [wt(13, "bindegal"), 0.7],
  [wt(14, "ding"), 1],
  [wt(16, "insane"), 0.8],
  [wt(18, "stjernen"), 0.6],
  [wt(20, "hop"), 0.7],
  [wt(21, "hop"), 0.9],
];

const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const op = clamp(t / 0.3) * (1 - clamp((t - 2.6) / 0.4));
  if (op <= 0) return null;
  return (
    <div style={{ position: "absolute", bottom: 46, width: "100%", textAlign: "center", opacity: op }}>
      <div style={{ fontFamily: "Anton", fontSize: 64, color: "#f4f1ea", letterSpacing: 20, paddingLeft: 20, textShadow: "0 6px 18px #000" }}>NOAH CARTER</div>
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 52, color: "#ffc067", textShadow: "0 6px 16px #000" }}>Kgs til Frb</div>
    </div>
  );
};

const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - 53.45;
  if (lt < 0) return null;
  const k = easeOut(lt / 0.3);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingTop: 1180 }}>
      <div style={{ opacity: k, transform: `scale(${(1.3 - 0.3 * k) * (0.7 + 0.3 * easeOut((t - wt(21, "hop")) / 0.25))})`, textAlign: "center" }}>
        <div style={{ fontFamily: "Anton", fontSize: 130, color: "#f4f1ea", letterSpacing: 26, paddingLeft: 26, textShadow: "0 8px 24px #000" }}>NOAH CARTER</div>
        <div style={{ width: 260 * k, height: 6, background: "#ffb347", margin: "6px auto 14px" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 96, color: "#ffc067", textShadow: "0 0 30px rgba(255,160,60,.6), 0 6px 16px #000" }}>Kgs til Frb</div>
      </div>
    </AbsoluteFill>
  );
};

export const NoahVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  let hit = 0;
  for (const [h, s] of HITS()) hit = Math.max(hit, s * pulse(t, h, 7));
  const bp = beatPulse(t);
  const z = 1 + hit * 0.06 + bp * 0.008;
  const sx = Math.sin(f * 2.3) * hit * 14, sy = Math.cos(f * 1.7) * hit * 14;
  const layers: React.ReactNode[] = [];
  SC.forEach(([s0, C], i) => {
    const s1 = i + 1 < SC.length ? SC[i + 1][0] : 55.2;
    if (t < s0 - 0.001 || t > s1 + XF) return;
    const op = i + 1 < SC.length ? 1 - clamp((t - s1) / XF) : 1;
    layers.push(
      <g key={i} opacity={op}>
        <C t={t} lt={t - s0} d={s1 - s0} />
      </g>,
    );
  });
  // nyeste scene øverst under fade: tegn i omvendt rækkefølge så den nye ligger bagved og den gamle fader ud
  layers.reverse();
  const rgb = hit > 0.35;
  const scene = (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
      <Defs />
      <BrickDefs />
      <g transform={`translate(${540 + sx},${960 + sy}) scale(${z}) translate(-540,-960)`}>{layers}</g>
    </svg>
  );
  // lysglimt ved scene-skift
  let flash = 0;
  SC.forEach(([s0], i) => {
    if (i > 0 && [5, 10, 14, 18].includes(i)) flash = Math.max(flash, pulse(t, s0 + 0.12, 9) * 0.7);
  });
  flash = Math.max(flash, pulse(t, wt(14, "ding"), 7) * 0.8);
  return (
    <AbsoluteFill style={{ backgroundColor: "#04060c" }}>
      <Audio src={staticFile("noah.mp3")} />
      {scene}
      {rgb && (
        <>
          <AbsoluteFill style={{ transform: `translateX(${hit * 14}px)`, mixBlendMode: "screen", opacity: 0.35, filter: "sepia(1) saturate(6) hue-rotate(-50deg)" }}>{scene}</AbsoluteFill>
          <AbsoluteFill style={{ transform: `translateX(${-hit * 14}px)`, mixBlendMode: "screen", opacity: 0.35, filter: "sepia(1) saturate(6) hue-rotate(170deg)" }}>{scene}</AbsoluteFill>
        </>
      )}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 50%, rgba(0,0,0,.65) 100%)" }} />
      {/* top-gradient bag teksten */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,.25) 30%, rgba(0,0,0,0) 40%)" }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "overlay", opacity: 0.1 }}>
        <filter id={`grain${f % 6}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 6} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width={W} height={H} filter={`url(#grain${f % 6})`} />
      </svg>
      <IntroTitle t={t} />
      <Lyrics />
      {flash > 0 && <AbsoluteFill style={{ backgroundColor: "#fff4e0", opacity: flash, mixBlendMode: "screen" }} />}
      <AbsoluteFill style={{ backgroundColor: "#000", opacity: 0.55 * clamp((t - 54.5) / 0.4) }} />
      <Outro t={t} />
    </AbsoluteFill>
  );
};
