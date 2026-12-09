import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { ThreeCanvas } from "@remotion/three";
import { FPS, clamp, easeOut } from "./lib";
import { OUTRO } from "./data/timing";
import { FREEZE } from "./three/Scene3D";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { Scene3D } from "./three/Scene3D";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;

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
    <AbsoluteFill style={{ backgroundColor: `rgba(5,10,14,${0.95 * k(0, 0.35)})` }}>
      <div style={{ position: "absolute", top: 600, width: "100%", textAlign: "center", opacity: k(0.05, 0.35) }}>
        <div style={{ fontFamily: "Anton", fontSize: 84, color: "#f4f1ea", letterSpacing: 12, paddingLeft: 12, whiteSpace: "nowrap" }}>MICHAEL WILLIAMS</div>
        <div style={{ width: 130, height: 4, background: "#ffb347", margin: "14px auto" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 72, color: "#ffcf86" }}>Stepper</div>
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 230 - (1 - k(0.25 + i * 0.15, 0.3)) * 40, top: 960 + i * 115, display: "flex", alignItems: "center", gap: 20, opacity: k(0.25 + i * 0.15, 0.3) }}>
          <div style={{ width: 56, height: 56, borderRadius: 30, background: i === 0 ? "#ffb347" : "#f4f1ea", color: "#0b0b10", fontSize: 30, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900 }}>{ic}</div>
          <div style={{ fontFamily: "Anton", fontSize: 78, color: "#f4f1ea" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 32, color: "#d9d2c2", marginTop: 14 }}>{b}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const StepperVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05030a" }}>
      <Audio src={staticFile("stepper.mp3")} />
      <ThreeCanvas width={width} height={height} gl={{ antialias: true, preserveDrawingBuffer: true }} camera={{ fov: 42, position: [0, 1.6, 2.45], near: 0.05, far: 140 }}>
        <Scene3D t={t} />
      </ThreeCanvas>
      <AbsoluteFill style={{ opacity: 1 - clamp((t - 0.45) / 0.12), alignItems: "center", paddingTop: 330 }}>
        <div style={{ fontFamily: "Anton", fontSize: 86, color: "#f4f1ea", letterSpacing: 12, paddingLeft: 12, whiteSpace: "nowrap", textShadow: "0 8px 24px #000" }}>MICHAEL WILLIAMS</div>
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 80, color: "#ffcf86", textShadow: "0 6px 18px #000" }}>Stepper</div>
      </AbsoluteFill>
      {t >= FREEZE()[0] && t < FREEZE()[1] + 0.15 && (
        <AbsoluteFill style={{ backgroundColor: "#7ab8ff", mixBlendMode: "color", opacity: 0.55 * (1 - clamp((t - FREEZE()[1]) / 0.15)) }} />
      )}
      {t > 39.95 && t < 40.35 && (
        <AbsoluteFill style={{ backdropFilter: `blur(${18 * Math.sin(((t - 39.95) / 0.4) * Math.PI)}px)`, backgroundColor: `rgba(0,0,0,${0.5 * Math.sin(((t - 39.95) / 0.4) * Math.PI)})` }} />
      )}
      <Lyrics />
      <Outro t={t} />
      <FX />
    </AbsoluteFill>
  );
};
