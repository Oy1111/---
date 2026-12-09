import React from "react";
import { AbsoluteFill, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, DUR, clamp, easeOut } from "./lib";
import { World, T } from "./components/World";
import { Lyrics } from "./components/Lyrics";
import { HUD } from "./components/HUD";
import { FX } from "./components/FX";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = DUR * FPS;

const Intro: React.FC<{ t: number }> = ({ t }) => {
  const o = clamp(t / 0.25) * (1 - clamp((t - 1.35) / 0.25));
  if (o <= 0) return null;
  return (
    <AbsoluteFill style={{ alignItems: "center", opacity: o }}>
      <div style={{ position: "absolute", top: 250, fontFamily: "Anton", fontSize: 170, color: "#f4f1ea", letterSpacing: 40, paddingLeft: 40, textShadow: "0 0 30px rgba(255,170,40,.6), 0 10px 30px #000" }}>NODE</div>
      <div style={{ position: "absolute", top: 450, fontFamily: "Playfair", fontStyle: "italic", fontSize: 70, color: "#ffb86b", textShadow: "0 6px 20px #000" }}>Super Mario</div>
      <div style={{ position: "absolute", top: 1700, fontFamily: "SpaceMonoB", fontSize: 42, color: "#fff", opacity: Math.sin(t * 12) > 0 ? 1 : 0.2, letterSpacing: 6 }}>▸ PRESS START</div>
    </AbsoluteFill>
  );
};

const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - T.outro;
  if (lt < 0) return null;
  const k = (a: number, d = 0.4) => easeOut((lt - a) / d);
  const rows: [string, string, string][] = [
    ["♥", "LIKE", "hvis den ramte"],
    ["✓", "FØLG", "for mere"],
    ["✎", "SKRIV", "hvad du synes"],
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(8,6,18,${0.82 * k(0.2, 0.6)})` }}>
      <div style={{ position: "absolute", top: 520, width: "100%", textAlign: "center", opacity: k(0.3, 0.5) }}>
        <div style={{ fontFamily: "SpaceMonoB", fontSize: 34, color: "#7dff9a", letterSpacing: 8, marginBottom: 20 }}>LEVEL COMPLETE</div>
        <div style={{ fontFamily: "Anton", fontSize: 150, color: "#f4f1ea", letterSpacing: 40, paddingLeft: 40, textShadow: "0 0 30px rgba(255,170,40,.5)" }}>NODE</div>
        <div style={{ width: 130, height: 4, background: "#ff9a3c", margin: "14px auto" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 66, color: "#ffbf73" }}>Super Mario</div>
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 250 - (1 - k(0.8 + i * 0.25)) * 40, top: 1000 + i * 115, display: "flex", alignItems: "center", gap: 20, opacity: k(0.8 + i * 0.25) }}>
          <div style={{ width: 56, height: 56, borderRadius: 30, background: i === 0 ? "#ff5a7a" : "#f4f1ea", color: "#0b0b10", fontSize: 30, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900 }}>{ic}</div>
          <div style={{ fontFamily: "Anton", fontSize: 78, color: "#f4f1ea" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 32, color: "#d9d2c2", marginTop: 14 }}>{b}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const SuperMario: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const vol = interpolate(t, [0, 0.3, DUR - 1.4, DUR], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ backgroundColor: "#05030a" }}>
      <Audio src={staticFile("supermario.mp3")} volume={vol} />
      <World />
      <HUD />
      <Lyrics />
      <Intro t={t} />
      <Outro t={t} />
      <FX />
    </AbsoluteFill>
  );
};
