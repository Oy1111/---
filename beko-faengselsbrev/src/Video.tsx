import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, beatPulse, easeOut, hitAmt } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { WorldDefs } from "./world/Defs";
import { World } from "./world/World";
import { camAt, SY } from "./world/Camera";
import { OUTRO } from "./data/timing";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const W = 1080, H = 1920;

const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - OUTRO;
  if (lt < 0) return null;
  const k = (a: number, d = 0.4) => easeOut((lt - a) / d);
  const rows: [string, string, string][] = [
    ["♥", "LIKE", "hvis den ramte"],
    ["✓", "FØLG", "for mere"],
    ["✎", "SKRIV", "til en du savner"],
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(6,8,14,${0.95 * k(0, 0.6)})` }}>
      <div style={{ position: "absolute", top: 560, width: "100%", textAlign: "center", opacity: k(0.1, 0.5) }}>
        <div style={{ fontFamily: "Anton", fontSize: 130, color: "#f4f1ea", letterSpacing: 48, paddingLeft: 48 }}>BEKO</div>
        <div style={{ width: 120 * k(0.3, 0.5), height: 4, background: "#ff9a3c", margin: "14px auto" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 72, color: "#ffbf73" }}>Fængselsbrev</div>
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 230 - (1 - k(0.6 + i * 0.22)) * 40, top: 960 + i * 120, display: "flex", alignItems: "center", gap: 22, opacity: k(0.6 + i * 0.22) }}>
          <div style={{ width: 58, height: 58, borderRadius: 30, background: i === 0 ? "#ff9a3c" : "#f4f1ea", color: "#0b0b10", fontSize: 32, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900 }}>{ic}</div>
          <div style={{ fontFamily: "Anton", fontSize: 80, color: "#f4f1ea" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 34, color: "#d9d2c2", marginTop: 14 }}>{b}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const BekoVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const { cx, cy, z } = camAt(t);
  const h = hitAmt(t);
  const zz = z * (1 + beatPulse(t) * 0.007 + h * 0.03);
  const shake = h * 10;
  return (
    <AbsoluteFill style={{ backgroundColor: "#05060a" }}>
      <Audio src={staticFile("faengselsbrev.mp3")} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <WorldDefs />
        <g transform={`translate(${540 + Math.sin(f * 2.3) * shake},${SY + Math.cos(f * 1.7) * shake}) scale(${zz}) translate(${-cx},${-cy})`}>
          <World t={t} />
        </g>
      </svg>
      <Lyrics />
      <Outro t={t} />
      <FX />
    </AbsoluteFill>
  );
};
