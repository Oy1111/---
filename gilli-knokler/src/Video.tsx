import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, beatPulse, clamp, easeOut, hitAmt } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { WorldDefs } from "./world/Defs";
import { EstateDefs } from "./world/Estate";
import { World } from "./world/World";
import { camAt, SY } from "./world/Camera";
import { wordTimes } from "./data/timing";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const W = 1080, H = 1920;
const OUTRO = 53.0;

const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const end = (wordTimes(0, "sorte")[0] ?? 3.3) - 0.35;
  const op = clamp((t - 0.2) / 0.5) * (1 - clamp((t - (end - 0.35)) / 0.35));
  if (op <= 0) return null;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 250, opacity: op }}>
      <div style={{ fontFamily: "Anton", fontSize: 150, color: "#f4f1ea", letterSpacing: 48, paddingLeft: 48, textShadow: "0 8px 20px #000" }}>GILLI</div>
      <div style={{ width: 320 * easeOut((t - 0.5) / 0.7), height: 6, background: "#ff9a3c", margin: "8px 0 14px" }} />
      <div style={{ fontFamily: "Anton", fontSize: 128, backgroundImage: "linear-gradient(180deg,#fff4cc,#f6cf6a 45%,#c98b2a 75%,#8f5a14)", WebkitBackgroundClip: "text", color: "transparent", filter: "drop-shadow(0 8px 14px #000)" }}>KNOKLER HÅRDT</div>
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
    ["✎", "SKRIV", "hvad du synes"],
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(8,9,16,${0.95 * k(0, 0.5)})` }}>
      <div style={{ position: "absolute", top: 600, width: "100%", textAlign: "center", opacity: k(0.1, 0.4) }}>
        <div style={{ fontFamily: "Anton", fontSize: 120, color: "#f4f1ea", letterSpacing: 40, paddingLeft: 40 }}>GILLI</div>
        <div style={{ width: 120, height: 4, background: "#ff9a3c", margin: "14px auto" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 66, color: "#ffbf73" }}>Knokler hårdt</div>
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 230 - (1 - k(0.35 + i * 0.2)) * 40, top: 960 + i * 120, display: "flex", alignItems: "center", gap: 22, opacity: k(0.35 + i * 0.2) }}>
          <div style={{ width: 58, height: 58, borderRadius: 30, background: i === 0 ? "#ffb347" : "#f4f1ea", color: "#0b0b10", fontSize: 32, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900 }}>{ic}</div>
          <div style={{ fontFamily: "Anton", fontSize: 80, color: "#f4f1ea" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 34, color: "#d9d2c2", marginTop: 14 }}>{b}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const KnoklerVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const { cx, cy, z } = camAt(t);
  const h = hitAmt(t);
  const hook = t > (wordTimes(19, "knokler")[0] ?? 36.5) - 0.05;
  const zz = z * (1 + beatPulse(t) * (hook ? 0.016 : 0.007) + h * 0.03);
  const view: [number, number, number, number] = [cx - 540 / zz, cy - SY / zz, cx + 540 / zz, cy + (H - SY) / zz];
  const shake = h * 12;
  const rgb = h > 0.35 ? (h - 0.35) * 14 : 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#03050d" }}>
      <Audio src={staticFile("knokler.mp3")} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <WorldDefs />
        <EstateDefs />
        <g transform={`translate(${540 + Math.sin(f * 2.3) * shake},${SY + Math.cos(f * 1.7) * shake}) scale(${zz}) translate(${-cx},${-cy})`}>
          <World t={t} view={view} />
        </g>
      </svg>
      {rgb > 0 && (
        <AbsoluteFill style={{ boxShadow: `inset ${rgb}px 0 0 rgba(255,40,80,.35), inset ${-rgb}px 0 0 rgba(40,220,255,.35)`, mixBlendMode: "screen" }} />
      )}
      <IntroTitle t={t} />
      <Lyrics />
      <Outro t={t} />
      <FX />
    </AbsoluteFill>
  );
};
