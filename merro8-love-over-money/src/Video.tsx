import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, beatPulse, clamp, easeOut, hitAmt } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { WorldDefs } from "./world/Defs";
import { World, TT, greyAt } from "./world/World";
import { camAt, SY } from "./world/Camera";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
export const OUTRO = 53.4;
const W = 1080, H = 1920;

const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const op = clamp((t - 0.2) / 0.5) * (1 - clamp((t - 2.45) / 0.4));
  if (op <= 0) return null;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 250, opacity: op }}>
      <div style={{ fontFamily: "Anton", fontSize: 140, color: "#f4f1ea", letterSpacing: 44, paddingLeft: 44, textShadow: "0 8px 20px #000" }}>MERRO8</div>
      <div style={{ width: 320 * clamp((t - 0.6) / 0.7), height: 5, background: "#ff9a3c", margin: "10px 0 16px" }} />
      <div style={{ fontFamily: "Anton", fontSize: 120, lineHeight: 1, backgroundImage: "linear-gradient(180deg,#fff4cc,#f6cf6a 45%,#c98b2a 75%,#8f5a14)", WebkitBackgroundClip: "text", color: "transparent", filter: "drop-shadow(0 8px 14px #000)" }}>LOVE</div>
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 84, color: "#ffbf73", textShadow: "0 6px 16px #000", margin: "-6px 0" }}>over</div>
      <div style={{ fontFamily: "Anton", fontSize: 120, lineHeight: 1, backgroundImage: "linear-gradient(180deg,#fff4cc,#f6cf6a 45%,#c98b2a 75%,#8f5a14)", WebkitBackgroundClip: "text", color: "transparent", filter: "drop-shadow(0 8px 14px #000)" }}>MONEY</div>
    </AbsoluteFill>
  );
};

const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - OUTRO;
  if (lt < 0) return null;
  const k = (a: number, d = 0.4) => easeOut((lt - a) / d);
  const rows: [string, string, string][] = [
    ["♥", "LIKE", "hvis den ramte"],
    ["✓", "FØLG", "for mere"],
    ["✎", "SKRIV", "hvem den går ud til"],
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(8,9,16,${0.95 * k(0, 0.5)})` }}>
      <div style={{ position: "absolute", top: 600, width: "100%", textAlign: "center", opacity: k(0.1, 0.4) }}>
        <div style={{ fontFamily: "Anton", fontSize: 120, color: "#f4f1ea", letterSpacing: 40, paddingLeft: 40 }}>MERRO8</div>
        <div style={{ width: 120, height: 4, background: "#ff9a3c", margin: "14px auto" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 64, color: "#ffbf73" }}>Love over Money</div>
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 210 - (1 - k(0.35 + i * 0.2)) * 40, top: 960 + i * 120, display: "flex", alignItems: "center", gap: 22, opacity: k(0.35 + i * 0.2) }}>
          <div style={{ width: 58, height: 58, borderRadius: 30, background: i === 0 ? "#ffb347" : "#f4f1ea", color: "#0b0b10", fontSize: 32, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900 }}>{ic}</div>
          <div style={{ fontFamily: "Anton", fontSize: 80, color: "#f4f1ea" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 34, color: "#d9d2c2", marginTop: 14 }}>{b}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const LoveVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const { cx, cy, z } = camAt(t);
  const h = hitAmt(t);
  const zz = z * (1 + beatPulse(t) * 0.008 + h * 0.025);
  const view: [number, number, number, number] = [cx - 540 / zz, cy - SY / zz, cx + 540 / zz, cy + (H - SY) / zz];
  const shake = h * 9;
  const grey = greyAt(t, TT());
  return (
    <AbsoluteFill style={{ backgroundColor: "#03050d" }}>
      <Audio src={staticFile("lom.mp3")} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, filter: grey > 0.02 ? `saturate(${(1 - grey * 0.9).toFixed(3)})` : undefined }}>
        <WorldDefs />
        <g transform={`translate(${540 + Math.sin(f * 2.3) * shake},${SY + Math.cos(f * 1.7) * shake}) scale(${zz}) translate(${-cx},${-cy})`}>
          <World t={t} view={view} />
        </g>
      </svg>
      <IntroTitle t={t} />
      <Lyrics />
      <Outro t={t} />
      <FX />
    </AbsoluteFill>
  );
};
