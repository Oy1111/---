import React from "react";
import { AbsoluteFill } from "remotion";
import { easeOut } from "./lib";
import { TOTAL } from "./data/timing";

/** LIKE / FØLG / SKRIV i airbrush-typografi (titlen står på trøjen i scenen). */
export const Outro: React.FC<{ t: number }> = ({ t }) => {
  const t0 = TOTAL - 1.75;
  const lt = t - t0;
  if (lt < 0) return null;
  const k = (a: number, d = 0.3) => easeOut((lt - a) / d);
  const rows: [string, string, string][] = [
    ["♥", "LIKE", "hvis den ramte"],
    ["✓", "FØLG", "for mere"],
    ["✎", "SKRIV", "hvad du synes"],
  ];
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(10,6,20,.88) 0%, rgba(10,6,20,.6) 30%, rgba(10,6,20,0) 48%)", opacity: k(0, 0.5) }} />
      {rows.map(([ic, a, b], i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: 170,
            top: 1390 + i * 112,
            display: "flex",
            alignItems: "center",
            gap: 24,
            opacity: k(0.1 + i * 0.28),
            transform: `translateX(${(1 - k(0.1 + i * 0.28)) * -50}px)`,
            filter: `blur(${(1 - k(0.1 + i * 0.28)) * 8}px)`,
          }}
        >
          <div
            style={{
              width: 76,
              height: 76,
              borderRadius: 40,
              background: i === 0 ? "radial-gradient(circle at 40% 35%, #ffe3f0, #ff5fa2 60%, #a4246a)" : "radial-gradient(circle at 40% 35%, #fff, #ffd0b0 60%, #c9785a)",
              color: i === 0 ? "#fff" : "#2a1030",
              fontSize: 40,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              boxShadow: "0 0 26px rgba(255,95,160,.7)",
            }}
          >
            {ic}
          </div>
          <div style={{ fontFamily: "Bagel", fontSize: 84, backgroundImage: "linear-gradient(180deg,#fff6e8 0%,#ffd0a0 35%,#ff8fa8 65%,#d94fa0 100%)", WebkitBackgroundClip: "text", color: "transparent", filter: "drop-shadow(0 0 18px rgba(255,95,160,.6)) drop-shadow(0 6px 6px rgba(0,0,0,.7))" }}>{a}</div>
          <div style={{ fontFamily: "Yellowtail", fontSize: 58, color: "#ffc39e", marginTop: 8, textShadow: "0 4px 10px rgba(0,0,0,.8)" }}>{b}</div>
        </div>
      ))}
      <div style={{ position: "absolute", width: "100%", top: 1740, textAlign: "center", fontFamily: "Yellowtail", fontSize: 50, color: "#e9c9ff", opacity: k(1.0, 0.4), textShadow: "0 4px 10px rgba(0,0,0,.8)" }}>og ønsk det næste nummer</div>
    </AbsoluteFill>
  );
};
