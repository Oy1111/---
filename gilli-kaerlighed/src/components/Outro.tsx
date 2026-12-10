import React from "react";
import { AbsoluteFill } from "remotion";
import { easeOut } from "../lib";

const START = 51.0;

const Icon: React.FC<{ kind: "heart" | "check" | "quill"; c: string }> = ({ kind, c }) => (
  <svg width={70} height={70} viewBox="-35 -35 70 70">
    <circle r={33} fill="#120d0a" />
    <circle r={27} fill={c} />
    {kind === "heart" && <path d="M0,14 C-4,10 -16,2 -16,-6 C-16,-13 -6,-16 0,-8 C6,-16 16,-13 16,-6 C16,2 4,10 0,14 Z" fill="#fff5e6" stroke="#120d0a" strokeWidth={3} />}
    {kind === "check" && <path d="M-13,0 L-3,10 L14,-10" fill="none" stroke="#120d0a" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />}
    {kind === "quill" && (
      <g>
        <path d="M-12,14 L14,-14 Q4,-8 -6,4 Z" fill="#120d0a" />
        <path d="M-14,16 L-8,10" stroke="#120d0a" strokeWidth={4} strokeLinecap="round" />
      </g>
    )}
  </svg>
);

export const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - START;
  if (lt < 0) return null;
  const k = (a: number, d = 0.45) => easeOut((lt - a) / d);
  const rows: ["heart" | "check" | "quill", string, string, string][] = [
    ["heart", "LIKE", "hvis den ramte", "#e3213f"],
    ["check", "FØLG", "for mere", "#f2b33a"],
    ["quill", "SKRIV", "hvad du synes", "#3f7fe8"],
  ];
  return (
    <AbsoluteFill
      style={{
        background: (() => {
          const a = k(0, 0.7);
          return `linear-gradient(180deg, rgba(6,5,8,${0.25 * a}) 0%, rgba(6,5,8,${0.82 * a}) 24%, rgba(6,5,8,${0.82 * a}) 74%, rgba(6,5,8,${0.3 * a}) 100%)`;
        })(),
      }}
    >
      <div style={{ position: "absolute", top: 520, width: "100%", textAlign: "center", opacity: k(0.2, 0.6) }}>
        <div style={{ fontFamily: "Cinzel", fontWeight: 900, fontSize: 54, color: "#f4ecd8", letterSpacing: 8, textShadow: "0 0 24px rgba(255,190,90,.35)" }}>GILLI · ATYPISK · KESI</div>
        <div style={{ width: 160 * k(0.4, 0.6), height: 5, background: "linear-gradient(90deg,#e3213f,#f2b33a,#3f7fe8)", margin: "22px auto" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontWeight: 700, fontSize: 96, color: "#f1c15a", textShadow: "0 0 30px rgba(255,170,60,.45)" }}>Kærlighed</div>
      </div>
      {rows.map(([ic, a, b, c], i) => (
        <div key={a} style={{ position: "absolute", left: 230 - (1 - k(0.7 + i * 0.3)) * 50, top: 900 + i * 130, display: "flex", alignItems: "center", gap: 26, opacity: k(0.7 + i * 0.3) }}>
          <Icon kind={ic} c={c} />
          <div style={{ fontFamily: "Anton", fontSize: 86, color: "#f4ecd8" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontWeight: 700, fontSize: 40, color: "#d9cfba", marginTop: 16 }}>{b}</div>
        </div>
      ))}
      <div style={{ position: "absolute", width: "100%", top: 1330, textAlign: "center", fontFamily: "Playfair", fontStyle: "italic", fontWeight: 700, fontSize: 36, color: "#a79f8e", opacity: k(1.8, 0.6) }}>
        og ønsk det næste nummer
      </div>
    </AbsoluteFill>
  );
};
