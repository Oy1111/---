import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { LINES, Word } from "../data/timing";
import { FPS, clamp, easeOut } from "../lib";

/** bid-skift (ordindeks hvor en ny bid starter) pr. linje */
const BREAKS: Record<number, number[]> = {
  0: [4],
  1: [4],
  2: [4],
  5: [4],
  6: [4],
  7: [4],
  11: [3],
  15: [4],
  16: [4, 7],
};
const LEAD = 0.04;

type Chunk = { words: Word[]; t0: number; t1: number; li: number };
const CHUNKS: Chunk[] = (() => {
  const out: Chunk[] = [];
  LINES.forEach((ln, li) => {
    const br = [0, ...(BREAKS[li] ?? []), ln.length];
    for (let i = 0; i < br.length - 1; i++) out.push({ words: ln.slice(br[i], br[i + 1]), t0: ln[br[i]].t - LEAD, t1: 0, li });
  });
  out.forEach((c, i) => {
    const nx = out[i + 1];
    const last = c.words[c.words.length - 1].t;
    c.t1 = nx ? Math.min(nx.t0 - 0.03, last + 1.5) : last + 1.2;
  });
  return out;
})();

const GOLD = "linear-gradient(180deg, #fff6d8 0%, #ffd66b 45%, #f29a1f 80%, #c2560e 100%)";

const WordEl: React.FC<{ w: Word; t: number }> = ({ w, t }) => {
  const k = t - (w.t - LEAD);
  const on = k >= 0;
  const a = easeOut(k / 0.12);
  const sc = on ? 1 + 0.18 * (1 - a) : 1;
  const base: React.CSSProperties = {
    display: "inline-block",
    transform: `scale(${sc}) translateY(${on ? 0 : 6}px)`,
    margin: "0 14px",
    lineHeight: 1.0,
    whiteSpace: "nowrap",
  };
  if (w.it) {
    return (
      <span style={{ ...base, fontFamily: "Playfair", fontStyle: "italic", fontSize: 92, color: "#ffb86b", opacity: on ? 1 : 0.22, textShadow: on ? "0 0 24px rgba(255,140,40,.55), 0 6px 18px rgba(0,0,0,.8)" : "none" }}>
        {w.w.toLowerCase()}
      </span>
    );
  }
  if (w.key) {
    const glow = on ? clamp(1 - k / 0.6) : 0;
    return (
      <span style={{ ...base, position: "relative", fontFamily: "Anton", fontSize: 176, textTransform: "uppercase", letterSpacing: 2 }}>
        <span style={{ position: "absolute", inset: 0, color: "transparent", textShadow: on ? `0 0 ${30 + glow * 40}px rgba(255,170,40,${0.55 + glow * 0.4}), 0 10px 26px rgba(0,0,0,.85)` : "none" }}>{w.w}</span>
        <span style={{ position: "relative", backgroundImage: GOLD, WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent", opacity: on ? 1 : 0.2, WebkitTextStroke: on ? "2px rgba(90,30,0,.5)" : "0" }}>{w.w}</span>
      </span>
    );
  }
  return (
    <span style={{ ...base, fontFamily: "Anton", fontSize: 104, textTransform: "uppercase", color: "#f7f3ea", opacity: on ? 1 : 0.22, textShadow: on ? "0 6px 20px rgba(0,0,0,.9), 0 0 2px #000" : "none" }}>
      {w.w}
    </span>
  );
};

export const Lyrics: React.FC<{ hide?: number }> = ({ hide = 0 }) => {
  const t = useCurrentFrame() / FPS;
  const c = CHUNKS.find((x) => t >= x.t0 && t < x.t1);
  if (!c) return null;
  const fo = clamp((c.t1 - t) / 0.12);
  const fi = clamp((t - c.t0) / 0.08);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: Math.min(fo, fi) * (1 - hide) }}>
      <div style={{ position: "absolute", top: 220, left: 50, right: 50, display: "flex", flexWrap: "wrap", justifyContent: "center", alignItems: "baseline", rowGap: 4 }}>
        {c.words.map((w, i) => (
          <WordEl key={i} w={w} t={t} />
        ))}
      </div>
    </AbsoluteFill>
  );
};
