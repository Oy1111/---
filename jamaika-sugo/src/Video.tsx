import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { ThreeCanvas } from "@remotion/three";
import { FPS, clamp, easeOut } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { Scene3D } from "./three/Scene3D";
import { EV } from "./data/events";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });

export const DURATION = 55 * FPS;

const FOIL = "linear-gradient(100deg,#8a5a14 0%,#f7d77c 35%,#fffbe8 50%,#f2c55c 65%,#a8701f 100%)";

/** Titel nederst i starten (kunstner + titel som en jackpot-plade). */
const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const k = easeOut((t - 0.4) / 0.4) * (1 - clamp((t - 3.0) / 0.4));
  if (k <= 0) return null;
  return (
    <div style={{ position: "absolute", bottom: 210, width: "100%", textAlign: "center", opacity: k, transform: `translateY(${(1 - k) * 30}px)` }}>
      <div style={{ fontFamily: "Anton", fontSize: 44, letterSpacing: 26, color: "#f4f1ea", paddingLeft: 26, textShadow: "0 4px 12px #000" }}>JAMAIKA</div>
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 64, color: "#f3d9a4", textShadow: "0 4px 12px #000" }}>Sugo</div>
    </div>
  );
};

/** Slut: jackpot-plade med kunstner/titel + LIKE/FØLG/SKRIV. */
const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - (EV.udenfor2 + 0.05);
  if (lt < 0) return null;
  const k = (a: number, d = 0.18) => easeOut((lt - a) / d);
  const rows: [string, string][] = [["♥", "LIKE"], ["✓", "FØLG"], ["✎", "SKRIV"]];
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(5,4,8,${0.9 * k(0, 0.2)})` }}>
      <div style={{ position: "absolute", top: 700, width: "100%", textAlign: "center", opacity: k(0)}}>
        <div style={{ fontFamily: "Anton", fontSize: 46, color: "#f4f1ea", letterSpacing: 30, paddingLeft: 30 }}>JAMAIKA</div>
        <div style={{ fontFamily: "Anton", fontSize: 230, lineHeight: 1.05, backgroundImage: FOIL, WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent", transform: `scale(${1.25 - 0.25 * k(0, 0.2)})`, filter: "drop-shadow(0 0 24px rgba(255,200,110,.6))" }}>SUGO</div>
      </div>
      <div style={{ position: "absolute", top: 1130, width: "100%", display: "flex", justifyContent: "center", gap: 46, opacity: k(0.08) }}>
        {rows.map(([ic, a], i) => (
          <div key={i} style={{ display: "flex", alignItems: "center", gap: 12 }}>
            <div style={{ width: 46, height: 46, borderRadius: 24, background: i === 0 ? "#e8b34a" : "#f4f1ea", color: "#0b0b10", fontSize: 26, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900 }}>{ic}</div>
            <div style={{ fontFamily: "Anton", fontSize: 58, color: "#f4f1ea" }}>{a}</div>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const World: React.FC<{ t: number }> = ({ t }) => {
  const { width, height } = useVideoConfig();
  return (
    <ThreeCanvas width={width} height={height} gl={{ antialias: true, preserveDrawingBuffer: true }} shadows camera={{ fov: 32, position: [0, 20, 20], near: 0.1, far: 120 }}>
      <Scene3D t={t} />
    </ThreeCanvas>
  );
};

const TextLayer: React.FC<{ t: number }> = ({ t }) => (
  <>
    <IntroTitle t={t} />
    <Lyrics />
    <Outro t={t} />
  </>
);

/** Fuld forhåndsvisning (stills). Endelig render = World + Text hver for sig (tilt-shift lægges kun på World). */
export const SugoVideo: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#040306" }}>
      <Audio src={staticFile("sugo.mp3")} />
      <World t={t} />
      <TextLayer t={t} />
      <FX />
    </AbsoluteFill>
  );
};

export const SugoWorld: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#040306" }}>
      <World t={t} />
      <FX />
    </AbsoluteFill>
  );
};

export const SugoText: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  return (
    <AbsoluteFill>
      <TextLayer t={t} />
    </AbsoluteFill>
  );
};
