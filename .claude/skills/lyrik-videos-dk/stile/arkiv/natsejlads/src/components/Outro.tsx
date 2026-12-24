import React from "react";
import { AbsoluteFill } from "remotion";
import { TL } from "../data/events";
import { clamp, easeOut } from "../lib";

const CHROME = "linear-gradient(180deg,#ffffff 0%,#e9f1fb 30%,#9db4d2 50%,#f4f8fd 56%,#c3d2e6 76%,#7d95b5 100%)";
const chrome: React.CSSProperties = { backgroundImage: CHROME, WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent" };

const Bars: React.FC<{ n: number; size?: number }> = ({ n, size = 1 }) => (
  <svg width={54 * size} height={40 * size} viewBox="0 0 54 40" style={{ display: "inline-block" }}>
    {[0, 1, 2, 3].map((i) => (
      <rect key={i} x={i * 13} y={30 - i * 9} width={9} height={10 + i * 9} rx={2} fill="#dfe8f3" opacity={i < n ? 1 : 0.22} />
    ))}
  </svg>
);

/** Intro: titlen over månen, signalet falder fra 4 til 0 streger */
export const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const op = clamp((t - 0.15) / 0.4) * (1 - clamp((t - 2.25) / 0.45));
  if (op <= 0) return null;
  const n = t < 0.9 ? 4 : t < 1.3 ? 3 : t < 1.6 ? 2 : t < 1.9 ? 1 : 0;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 360, opacity: op }}>
      <div style={{ fontFamily: "Anton", fontSize: 64, color: "#e9eef6", letterSpacing: 34, paddingLeft: 34, textShadow: "0 6px 18px #000" }}>D1MA</div>
      <div style={{ position: "relative", marginTop: 6 }}>
        <div style={{ fontFamily: "Anton", fontSize: 190, lineHeight: 1, ...chrome, filter: "drop-shadow(0 0 24px rgba(190,215,245,.45)) drop-shadow(0 8px 12px #000)" }}>OFFLINE</div>
        <div style={{ position: "absolute", top: "88%", left: 0, right: 0, transform: "scaleY(-0.6)", transformOrigin: "50% 0", opacity: 0.3, filter: "url(#ripple) blur(1px)", WebkitMaskImage: "linear-gradient(0deg,rgba(0,0,0,0) 8%,rgba(0,0,0,.9) 100%)" }}>
          <div style={{ fontFamily: "Anton", fontSize: 190, lineHeight: 1, ...chrome }}>OFFLINE</div>
        </div>
      </div>
      <div style={{ marginTop: 70, display: "flex", alignItems: "center", gap: 16, fontFamily: "SpaceMonoB", fontSize: 30, color: n === 0 ? "#ff6a72" : "#c9d6e7" }}>
        <Bars n={n} />
        {n === 0 ? "Ingen forbindelse" : "Søger …"}
      </div>
    </AbsoluteFill>
  );
};

const Icon: React.FC<{ kind: "heart" | "plus" | "chat" }> = ({ kind }) => (
  <svg width={64} height={64} viewBox="0 0 64 64">
    <circle cx={32} cy={32} r={30} fill={kind === "heart" ? "#ff3b47" : "#e9eef6"} />
    {kind === "heart" && <path d="M32,46 L19,33 C13,27 17,18 24,18 C28,18 30,20 32,23 C34,20 36,18 40,18 C47,18 51,27 45,33Z" fill="#fff" />}
    {kind === "plus" && <path d="M29,17 h6 v12 h12 v6 h-12 v12 h-6 v-12 h-12 v-6 h12Z" fill="#0b1322" />}
    {kind === "chat" && <path d="M17,20 h30 a5,5 0 0 1 5,5 v14 a5,5 0 0 1 -5,5 h-16 l-9,7 v-7 h-5 a5,5 0 0 1 -5,-5 v-14 a5,5 0 0 1 5,-5Z" fill="#0b1322" />}
  </svg>
);

export const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - TL.outro;
  if (lt < 0) return null;
  const k = (a: number, d = 0.35) => easeOut((lt - a) / d);
  const rows: ["heart" | "plus" | "chat", string, string][] = [
    ["heart", "LIKE", "hvis den ramte"],
    ["plus", "FØLG", "for mere"],
    ["chat", "SKRIV", "hvad du synes"],
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(4,8,18,${0.93 * k(0, 0.55)})` }}>
      <div style={{ position: "absolute", top: 470, width: "100%", textAlign: "center", opacity: k(0.1, 0.45) }}>
        <div style={{ fontFamily: "Anton", fontSize: 72, color: "#e9eef6", letterSpacing: 40, paddingLeft: 40 }}>D1MA</div>
        <div style={{ position: "relative", display: "inline-block", marginTop: 4 }}>
          <div style={{ fontFamily: "Anton", fontSize: 176, lineHeight: 1, ...chrome, filter: "drop-shadow(0 0 22px rgba(190,215,245,.45))" }}>OFFLINE</div>
          <div style={{ position: "absolute", top: "88%", left: 0, right: 0, transform: "scaleY(-0.6)", transformOrigin: "50% 0", opacity: 0.28, filter: "url(#ripple) blur(1px)", WebkitMaskImage: "linear-gradient(0deg,rgba(0,0,0,0) 8%,rgba(0,0,0,.9) 100%)" }}>
            <div style={{ fontFamily: "Anton", fontSize: 176, lineHeight: 1, ...chrome }}>OFFLINE</div>
          </div>
        </div>
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 44, color: "#aac6ea", marginTop: 40 }}>læg en besked efter tonen</div>
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 250 - (1 - k(0.45 + i * 0.25)) * 40, top: 1050 + i * 124, display: "flex", alignItems: "center", gap: 24, opacity: k(0.45 + i * 0.25) }}>
          <Icon kind={ic} />
          <div style={{ fontFamily: "Anton", fontSize: 82, color: "#f2f5f9" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 38, color: "#c9d6e7", marginTop: 14 }}>{b}</div>
        </div>
      ))}
      <div style={{ position: "absolute", width: "100%", textAlign: "center", top: 1440, fontFamily: "Playfair", fontStyle: "italic", fontSize: 34, color: "#8fa6c4", opacity: k(1.3, 0.45) }}>og ønsk det næste nummer</div>
    </AbsoluteFill>
  );
};
