import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, beatPulse, clamp, easeOut, hitAmt } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { WorldDefs } from "./world/Defs";
import { World } from "./world/World";
import { camAt, SY } from "./world/Camera";
import { OUTRO, L0, T } from "./data/timing";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const W = 1080, H = 1920;
const ARTIST = "UDE AF KONTROL";
const TITLE = "Ude Af Kontrol";

/** lille titel nede i billedet de første sekunder (teksten øverst er fri til sangen) */
const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const op = clamp((t - 0.1) / 0.4) * (1 - clamp((t - 2.6) / 0.4));
  if (op <= 0) return null;
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 150, opacity: op }}>
      <div style={{ fontFamily: "Anton", fontSize: 46, color: "#f4f1ea", letterSpacing: 18, paddingLeft: 18, textShadow: "0 4px 14px #000" }}>{ARTIST}</div>
      <div style={{ width: 160 * easeOut((t - 0.3) / 0.6), height: 4, background: "#ffb347", margin: "10px 0 10px" }} />
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 62, color: "#ffd9a0", textShadow: "0 6px 16px #000" }}>{TITLE}</div>
    </AbsoluteFill>
  );
};

/** outro: titlen dukker op i "ingenting"-mørket */
const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - OUTRO;
  if (lt < -0.2) return null;
  const k = (a: number, d = 0.3) => easeOut((lt - a) / d);
  const rows: [string, string, string][] = [
    ["♥", "LIKE", "hvis den ramte"],
    ["✓", "FØLG", "for mere"],
    ["✎", "SKRIV", "hvem skal med til festen?"],
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(6,6,14,${0.82 * k(-0.15, 0.4)})` }}>
      <div style={{ position: "absolute", top: 560, width: "100%", textAlign: "center", opacity: k(-0.1, 0.3) }}>
        <div style={{ fontFamily: "Anton", fontSize: 76, color: "#f4f1ea", letterSpacing: 26, paddingLeft: 26 }}>{ARTIST}</div>
        <div style={{ width: 140 * k(0, 0.4), height: 4, background: "#ffb347", margin: "16px auto" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 92, lineHeight: 1.1 }}>
          <span style={{ backgroundImage: "linear-gradient(180deg,#fff4cc,#f6cf6a 50%,#c98b2a)", WebkitBackgroundClip: "text", color: "transparent" }}>Munken</span>
          <span style={{ color: "#f4f1ea" }}> & </span>
          <span style={{ backgroundImage: "linear-gradient(180deg,#ffe0f4,#ff3dc8 60%,#b0108a)", WebkitBackgroundClip: "text", color: "transparent" }}>Balken</span>
        </div>
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 250 - (1 - k(0.25 + i * 0.12, 0.25)) * 40, top: 930 + i * 112, display: "flex", alignItems: "center", gap: 22, opacity: k(0.25 + i * 0.12, 0.25) }}>
          <div style={{ width: 56, height: 56, borderRadius: 30, background: i === 0 ? "#ffb347" : "#f4f1ea", color: "#0b0b10", fontSize: 30, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900 }}>{ic}</div>
          <div style={{ fontFamily: "Anton", fontSize: 74, color: "#f4f1ea" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 32, color: "#d9d2c2", marginTop: 12 }}>{b}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const AltingVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const { cx, cy, z } = camAt(t);
  const h = hitAmt(t);
  const hook = (t > L0(2) && t < L0(7)) || t > T(18, "solen") ? 1 : 0;
  const zz = z * (1 + beatPulse(t) * (hook ? 0.018 : 0.006) + h * 0.03);
  const blind = 0;
  const shake = h * 10 + blind * 6;
  const rgb = Math.max(h - 0.45, 0) * 2;
  return (
    <AbsoluteFill style={{ backgroundColor: "#05060a" }}>
      <Audio src={staticFile("song.mp3")} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <WorldDefs />
        <g transform={`translate(${540 + Math.sin(f * 2.3) * shake},${SY + Math.cos(f * 1.7) * shake}) scale(${zz}) translate(${-cx},${-cy})`}>
          <World t={t} />
        </g>
      </svg>
      {rgb > 0.02 && (
        <AbsoluteFill style={{ boxShadow: `inset ${rgb * 24}px 0 0 rgba(255,40,80,.25), inset ${-rgb * 24}px 0 0 rgba(40,220,255,.25)`, mixBlendMode: "screen" }} />
      )}
      {blind > 0 && <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 55%, rgba(255,255,255,${blind}) 0%, rgba(255,250,235,${blind * 0.8}) 30%, rgba(255,240,210,${blind * 0.2}) 70%)` }} />}
      <IntroTitle t={t} />
      <Lyrics />
      <Outro t={t} />
      <FX />
    </AbsoluteFill>
  );
};
