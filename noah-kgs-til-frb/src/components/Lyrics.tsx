import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { LINES, Word } from "../data/timing";
import { FPS, clamp, easeOut } from "../lib";

/**
 * Ord-for-ord tekst i toppen: hvid Anton (caps), nøgleord i kursiv Playfair i amber med glød.
 * Ordet fader op fra sløret med et lille løft; linjen glider ud opad, når den næste kommer.
 */
const SH = "0 6px 18px rgba(0,0,0,.9), 0 2px 3px rgba(0,0,0,.95)";

const Wd: React.FC<{ w: Word; t: number; size: number }> = ({ w, t, size }) => {
  const d = t - w.t;
  const k = easeOut(d / 0.22);
  const txt = w.w.replace(/[,?!.–]+$/, "");
  const stutter = /^(\w-){2,}/.test(txt) || /(-le){2,}/.test(txt);
  if (d < -0.02) return <span style={{ display: "inline-block", margin: "0 12px", opacity: 0, fontFamily: w.key ? "Playfair" : "Anton", fontSize: w.key ? size * 1.12 : size }}>{w.key ? txt : txt.toUpperCase()}</span>;
  const shake = stutter && d < 1.2 ? Math.sin(t * 60) * 5 : 0;
  const common: React.CSSProperties = {
    display: "inline-block",
    margin: "0 12px",
    opacity: k,
    transform: `translateY(${(1 - k) * 30}px) scale(${1 + (1 - k) * (w.key ? 0.4 : 0.12)}) translateX(${shake}px)`,
    filter: `blur(${(1 - k) * 10}px)`,
    whiteSpace: "nowrap",
    lineHeight: 1.04,
  };
  if (w.key)
    return (
      <span
        style={{
          ...common,
          fontFamily: "Playfair",
          fontStyle: "italic",
          fontSize: size * 1.12,
          color: "#ffc067",
          textShadow: `0 0 ${18 + 30 * (1 - clamp(d / 0.6))}px rgba(255,160,60,.75), ${SH}`,
        }}
      >
        {txt}
      </span>
    );
  return <span style={{ ...common, fontFamily: "Anton", fontSize: size, color: "#f4f1ea", textShadow: SH, letterSpacing: 1 }}>{txt.toUpperCase()}</span>;
};

export const Lyrics: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {LINES.map((ln, i) => {
        if (t < ln.t0 - 0.05 || t > ln.t1 + 0.35) return null;
        const chars = ln.words.reduce((a, w) => a + w.w.length + 1, 0);
        const size = chars > 48 ? 78 : chars > 34 ? 92 : chars > 22 ? 108 : 128;
        const out = clamp((t - ln.t1) / 0.3);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: 70,
              right: 70,
              top: 250,
              height: 380,
              display: "flex",
              flexWrap: "wrap",
              justifyContent: "center",
              alignContent: "center",
              alignItems: "baseline",
              opacity: 1 - out,
              transform: `translateY(${-out * 60}px)`,
              filter: out > 0 ? `blur(${out * 8}px)` : undefined,
            }}
          >
            {ln.words.map((w, j) => (
              <Wd key={j} w={w} t={t} size={size} />
            ))}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
