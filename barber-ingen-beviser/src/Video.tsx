import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { ThreeCanvas } from "@remotion/three";
import { FPS, clamp, easeOut } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { Scene3D } from "./three/Scene3D";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const END = 55;
const OUTRO = END - 2.4;
const TEXT_END = END - 3.6;

const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - OUTRO;
  if (lt < 0) return null;
  const k = (a: number, d = 0.4) => easeOut((lt - a) / d);
  const rows: [string, string, string][] = [
    ["♥", "LIKE", "hvis den ramte"],
    ["✓", "FØLG", "for mere"],
    ["✎", "SKRIV", "hvad du synes"],
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(5,6,10,${0.95 * k(0, 0.45)})` }}>
      <div style={{ position: "absolute", top: 600, width: "100%", textAlign: "center", opacity: k(0.1, 0.45) }}>
        <div style={{ fontFamily: "Anton", fontSize: 120, color: "#f4f1ea", letterSpacing: 34, paddingLeft: 34 }}>BARBER</div>
        <div style={{ fontFamily: "Anton", fontSize: 46, color: "#9a94a8", letterSpacing: 22, paddingLeft: 22, marginTop: 4 }}>FT. SUUS</div>
        <div style={{ width: 130, height: 4, background: "#ff9a3c", margin: "18px auto" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 64, color: "#ffbf73" }}>Ingen Beviser</div>
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 230 - (1 - k(0.45 + i * 0.2)) * 40, top: 1010 + i * 115, display: "flex", alignItems: "center", gap: 20, opacity: k(0.45 + i * 0.2) }}>
          <div style={{ width: 56, height: 56, borderRadius: 30, background: i === 0 ? "#ff4a5a" : "#f4f1ea", color: "#0b0b10", fontSize: 30, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900 }}>{ic}</div>
          <div style={{ fontFamily: "Anton", fontSize: 78, color: "#f4f1ea" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 32, color: "#d9d2c2", marginTop: 14 }}>{b}</div>
        </div>
      ))}
      <div style={{ position: "absolute", left: 306, top: 1360, fontFamily: "Playfair", fontStyle: "italic", fontSize: 28, color: "#9a94a8", opacity: k(1.2, 0.5) }}>og ønsk det næste nummer</div>
    </AbsoluteFill>
  );
};

export const BarberVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const { width, height } = useVideoConfig();
  const intro = clamp((t - 0.05) / 0.25) * (1 - clamp((t - 0.95) / 0.25));
  return (
    <AbsoluteFill style={{ backgroundColor: "#04060e" }}>
      <Audio src={staticFile("song.mp3")} />
      <ThreeCanvas width={width} height={height} gl={{ antialias: true, preserveDrawingBuffer: true }} camera={{ fov: 42, position: [0, 1.6, 3], near: 0.03, far: 200 }}>
        <Scene3D t={t} end={END} />
      </ThreeCanvas>
      {intro > 0 && (
        <AbsoluteFill style={{ opacity: intro, alignItems: "center", paddingTop: 1380 }}>
          <div style={{ fontFamily: "Anton", fontSize: 140, color: "#f4f1ea", letterSpacing: 36, paddingLeft: 36, textShadow: "0 8px 24px #000" }}>BARBER</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 62, color: "#ffbf73", textShadow: "0 6px 18px #000" }}>ft. Suus · Ingen Beviser</div>
        </AbsoluteFill>
      )}
      <Lyrics end={TEXT_END} />
      <Outro t={t} />
      <FX />
    </AbsoluteFill>
  );
};
