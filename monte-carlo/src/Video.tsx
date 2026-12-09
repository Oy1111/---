import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { C, FPS, beatPulse, clamp, easeOut, foil, lerp, wf, wt } from "./lib";
import { Felt, Chip } from "./c/Props";
import { Lyrics } from "./c/Lyrics";
import { S_Bills, S_Dawn, S_Jackpot, S_Party, S_Shuffle, S_Small, S_Stack, S_Talk, S_Wheel } from "./scenes/Scenes1";
import { S_AllIn, S_Brands, S_Club, S_Crown, S_Finale, S_Lambo, S_Lift, S_Milano, S_Wine } from "./scenes/Scenes2";

loadFont({ family: "Cinzel900", url: staticFile("Cinzel900.woff2"), weight: "400" });
loadFont({ family: "Cinzel700", url: staticFile("Cinzel700.woff2"), weight: "400" });
loadFont({ family: "PlayfairI", url: staticFile("Playfair700i.woff2"), style: "italic", weight: "700" });

export const DURATION = 55 * FPS;
const OUTRO = 53.25; // video-tid hvor outroen tager over (under sidste "Monte Carlo")

type Tr = "flip" | "chip" | "slide" | "zoom";
/** [første linje, scene, overgang ind] */
const SCENES: [number, React.FC<{ t: number }>, Tr][] = [
  [0, S_Bills, "zoom"],
  [1, S_Shuffle, "chip"],
  [2, S_Party, "flip"],
  [3, S_Talk, "slide"],
  [4, S_Dawn, "chip"],
  [6, S_Jackpot, "zoom"],
  [7, S_Stack, "flip"],
  [8, S_Wheel, "chip"],
  [9, S_Small, "slide"],
  [10, S_Lift, "flip"],
  [11, S_Club, "zoom"],
  [12, S_AllIn, "chip"],
  [15, S_Crown, "flip"],
  [16, S_Brands, "zoom"],
  [17, S_Milano, "slide"],
  [18, S_Lambo, "zoom"],
  [19, S_Wine, "chip"],
  [20, S_Finale, "flip"],
];
const WOW: number[] = [wf(6, "monaco"), wf(6, "vind"), wf(11, "valent"), wf(13, "all"), wf(15, "overt"), wf(16, "ysl"), wf(18, "lamb"), wf(19, "monte"), wf(20, "monte"), wf(21, "monte")];
const wowAt = (t: number) => { let v = 0; for (const w of WOW) { const d = t - w; if (d >= 0 && d < 0.5) v = Math.max(v, Math.exp(-d * 7)); } return v; };
const starts = SCENES.map(([li], i) => (i === 0 ? -1 : wt(li, 0) - 0.14));

/** Kæmpe jeton der ruller hen over skærmen som overgang */
const ChipWipe: React.FC<{ p: number }> = ({ p }) => {
  if (p <= 0 || p >= 1) return null;
  const x = lerp(-900, 1980, p);
  return (
    <div style={{ position: "absolute", left: x - 900, top: 960 - 900, transform: `rotate(${p * 540}deg)` }}>
      <Chip d={1800} col={C.red} label="MC" />
    </div>
  );
};

const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - OUTRO;
  if (lt < 0) return null;
  const k = (a: number, d = 0.35) => easeOut((lt - a) / d);
  const rows: [string, string, string][] = [["♥", "LIKE", "hvis du er all in"], ["♠", "FØLG", "for næste spin"], ["♦", "SKRIV", "dit næste ønske"]];
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `rgba(4,20,13,${0.7 * k(0, 0.4)})` }} />
      <div style={{ position: "absolute", top: 250, width: "100%", textAlign: "center", opacity: k(0, 0.3) }}>
        <div style={{ fontFamily: "Cinzel700", fontSize: 40, color: C.cream, letterSpacing: 14 }}>JIMILIAN × FOULI</div>
        <div style={{ fontFamily: "Cinzel900", fontSize: 150, lineHeight: 1.05, marginTop: 10, backgroundImage: foil((lt * 0.7) % 1.4), WebkitBackgroundClip: "text", color: "transparent", filter: "drop-shadow(0 6px 0 #3a2504) drop-shadow(0 14px 20px #000)", transform: `scale(${0.8 + k(0, 0.4) * 0.2})` }}>MONTE<br />CARLO</div>
        <div style={{ width: 220 * k(0.2), height: 4, background: C.gold, margin: "18px auto 0" }} />
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 200 - (1 - k(0.35 + i * 0.18)) * 50, top: 1540 + i * 105, display: "flex", alignItems: "center", gap: 22, opacity: k(0.35 + i * 0.18) }}>
          <div style={{ width: 70, height: 96, borderRadius: 10, background: C.cream, color: i === 1 ? "#111" : C.red, fontSize: 48, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 8px 14px rgba(0,0,0,.5)" }}>{ic}</div>
          <div style={{ fontFamily: "Cinzel900", fontSize: 70, color: C.cream, textShadow: "0 6px 12px #000" }}>{a}</div>
          <div style={{ fontFamily: "PlayfairI", fontStyle: "italic", fontWeight: 700, fontSize: 34, color: "#ff8a98", marginTop: 10 }}>{b}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const MonteCarlo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  let si = 0;
  for (let i = 0; i < SCENES.length; i++) if (starts[i] <= t) si = i;
  const Scene = SCENES[si][1];
  const tr = SCENES[si][2];
  const ls = t - starts[si];
  // overgang ind
  let style: React.CSSProperties = {};
  if (si > 0) {
    const p = clamp(ls / 0.22);
    if (tr === "flip") style = { transform: `perspective(1800px) rotateY(${(1 - easeOut(p)) * 90}deg)` };
    if (tr === "slide") style = { transform: `translateX(${(1 - easeOut(p)) * 1080}px) rotate(${(1 - easeOut(p)) * 8}deg)` };
    if (tr === "zoom") style = { transform: `scale(${1 + (1 - easeOut(clamp(ls / 0.3))) * 0.6})`, opacity: clamp(ls / 0.12) };
  }
  const nextStart = starts[si + 1] ?? 99;
  const chipP = SCENES[si + 1]?.[2] === "chip" ? 0.5 + (t - nextStart) / 0.5 : SCENES[si][2] === "chip" ? 0.5 + ls / 0.5 : -1;
  const bp = beatPulse(t);
  const hook = t > wt(16, 0) - 0.2 ? 1 : 0;
  const wow = wowAt(t);
  const z = 1 + bp * (hook ? 0.022 : 0.01) + wow * 0.05;
  const shx = Math.sin(f * 2.1) * wow * 12, shy = Math.cos(f * 1.7) * wow * 12;
  const tone = si === 9 ? 1 - clamp((t - starts[9] - 0.6) / 1.2) : 0;
  return (
    <AbsoluteFill style={{ backgroundColor: C.felt2, overflow: "hidden" }}>
      <Audio src={staticFile("monte.mp3")} />
      <AbsoluteFill style={{ transform: `translate(${shx}px,${shy}px) scale(${z})` }}>
        <Felt t={t} tone={tone} />
        <AbsoluteFill style={{ ...style, transformOrigin: "50% 60%" }}>
          <Scene t={t} />
        </AbsoluteFill>
      </AbsoluteFill>
      <ChipWipe p={chipP} />
      {/* mørk top til teksten */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(2,14,9,.92) 0%,rgba(2,14,9,.75) 26%,rgba(2,14,9,0) 38%)", pointerEvents: "none" }} />
      <Lyrics t={t} hideAfter={OUTRO + 0.05} />
      <Outro t={t} />
      <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #fff3c4, #e9b85a 60%)", mixBlendMode: "screen", opacity: wow * 0.45, pointerEvents: "none" }} />
      {/* vignet + korn */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 50%, rgba(0,0,0,.6) 100%)", pointerEvents: "none" }} />
      <AbsoluteFill style={{ background: "#fff", opacity: Math.max(0, 1 - ls / 0.12) * (si > 0 && tr !== "chip" ? 0.35 : 0) }} />
    </AbsoluteFill>
  );
};
