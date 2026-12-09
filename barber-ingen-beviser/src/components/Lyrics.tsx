import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { CHUNKS, Word } from "../data/timing";
import { FPS, clamp, easeOut } from "../lib";

/**
 * Ord-for-ord tekst i toppen: hvide Anton-versaler, kommende ord svage (22 %),
 * nøgleord (*) store på egen linje med stil pr. linje. Småord (~) i Playfair italic.
 */
const LEAD = 0.04;
const GOLD = "linear-gradient(180deg,#fff6d6 0%,#ffd27a 42%,#e59a43 72%,#9a5a18 100%)";
const STYLES: Record<string, string> = {
  gold: GOLD,
  ice: "linear-gradient(180deg,#ffffff 0%,#bfefff 45%,#5ab8e8 80%,#2a6a9a 100%)",
  pink: "linear-gradient(180deg,#fff0fb 0%,#ff8ad8 45%,#ff3db8 75%,#a0107a 100%)",
  cyan: "linear-gradient(180deg,#f0ffff 0%,#9af4ff 45%,#3ad0f0 80%,#127a9a 100%)",
  chrome: "linear-gradient(180deg,#ffffff 0%,#dfe6f0 40%,#6a7484 52%,#e8eef6 70%,#8a94a4 100%)",
  yellow: "linear-gradient(180deg,#fffbe0 0%,#ffe45a 45%,#f6b81e 80%,#9a6a00 100%)",
  dark: "linear-gradient(180deg,#9a9aa8 0%,#4a4a58 100%)",
  red: "linear-gradient(180deg,#fff0f0 0%,#ff8a8a 45%,#ff2a3a 80%,#8a0a14 100%)",
};
const SHADOW = "0 6px 18px rgba(0,0,0,.9), 0 2px 3px rgba(0,0,0,.95)";
const clean = (s: string) => s.replace(/^[*~]+/, "");

const Key: React.FC<{ w: Word; t: number; style: string }> = ({ w, t, style }) => {
  const d = t - w.t + LEAD;
  const on = d >= 0;
  const k = easeOut(d / 0.16);
  let txt = clean(w.w).replace(/[,?!.]$/, "").toUpperCase();
  const len = txt.length;
  const size = len > 9 ? 138 : len > 6 ? 160 : 190;
  const grad = STYLES[style] ?? GOLD;
  const base: React.CSSProperties = {
    fontFamily: "Anton", fontSize: size, lineHeight: 1.02, display: "inline-block", whiteSpace: "nowrap",
    transform: `scale(${on ? 1 + (1 - k) * 0.3 : 0.94})`, opacity: on ? 1 : 0.22, margin: "0 12px",
  };
  if (!on) return <span style={{ ...base, color: "#f4f1ea" }}>{txt}</span>;
  // stil-specifikke effekter
  let extra: React.CSSProperties = {};
  if (style === "code") {
    // bogstaverne "knækkes" fra tilfældige tegn
    const n = Math.floor(clamp(d / 0.35) * len);
    txt = txt.split("").map((c, i) => (i < n ? c : "#%&$01X7"[(Math.floor(t * 30) + i) % 8])).join("");
  }
  if (style === "ice") extra = { filter: `drop-shadow(0 0 ${18 + 8 * Math.sin(t * 6)}px rgba(150,220,255,.8)) drop-shadow(0 6px 8px #000)` };
  if (style === "pink") extra = { filter: "drop-shadow(0 0 22px rgba(255,61,184,.85)) drop-shadow(0 6px 8px #000)" };
  if (style === "cyan") extra = { filter: "drop-shadow(0 0 22px rgba(80,220,255,.85)) drop-shadow(0 6px 8px #000)" };
  if (style === "dark") extra = { opacity: 0.85 };
  if (style === "shake") extra = { transform: `translate(${Math.sin(t * 90) * 6 * clamp(1 - d)}px,0) scale(${1 + (1 - k) * 0.3})` };
  if (style === "cross") {
    return (
      <span style={{ ...base, position: "relative" }}>
        <span style={{ backgroundImage: STYLES.yellow, WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent", filter: "drop-shadow(0 6px 10px rgba(0,0,0,.85))" }}>{txt}</span>
        {[-1, 1].map((s) => (
          <span key={s} style={{ position: "absolute", left: "-6%", top: "48%", width: `${112 * clamp(d / 0.25)}%`, height: 16, background: "#f6c81e", border: "3px solid #111", transform: `rotate(${s * 14}deg)`, transformOrigin: s > 0 ? "left" : "left" }} />
        ))}
      </span>
    );
  }
  const sweep = ((t * 140) % 260) - 80;
  const bg = style === "chrome" ? `linear-gradient(110deg,#8a94a4 ${sweep - 30}%,#ffffff ${sweep}%,#8a94a4 ${sweep + 30}%), ${grad}` : style === "code" ? STYLES.cyan : style === "shake" ? GOLD : grad;
  return (
    <span style={{ ...base, backgroundImage: bg, WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent", filter: "drop-shadow(0 6px 10px rgba(0,0,0,.85))", ...extra }}>
      {txt}
    </span>
  );
};

const Small: React.FC<{ w: Word; t: number; censor?: boolean }> = ({ w, t }) => {
  const d = t - w.t + LEAD;
  const on = d >= 0;
  const k = easeOut(d / 0.12);
  const it = w.w.startsWith("~");
  const txt = clean(w.w);
  return (
    <span
      style={{
        fontFamily: it ? "Playfair" : "Anton", fontStyle: it ? "italic" : "normal", fontSize: it ? 86 : 84,
        textTransform: it ? "none" : "uppercase", color: it ? "#ffbf73" : "#f4f1ea", opacity: on ? 0.9 + 0.1 * k : 0.22,
        display: "inline-block", margin: "0 10px", transform: `translateY(${on ? (1 - k) * 10 : 0}px)`, textShadow: SHADOW, whiteSpace: "nowrap",
      }}
    >
      {txt}
    </span>
  );
};

export const Lyrics: React.FC<{ end: number }> = ({ end }) => {
  const t = useCurrentFrame() / FPS;
  const c = CHUNKS.find((x) => t >= x.t0 - 0.12 && t < x.t1);
  if (!c || t > end) return null;
  const fadeIn = clamp((t - (c.t0 - 0.12)) / 0.1);
  const fadeOut = 1 - clamp((t - (c.t1 - 0.1)) / 0.1);
  // småord samles i rækker, nøgleord står på egen række
  const rows: { key: boolean; words: Word[] }[] = [];
  for (const w of c.words) {
    const last = rows[rows.length - 1];
    if (last && last.key === w.key) last.words.push(w);
    else rows.push({ key: w.key, words: [w] });
  }
  return (
    <AbsoluteFill style={{ opacity: fadeIn * fadeOut }}>
      <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: 760, background: "linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.3) 60%,rgba(0,0,0,0) 100%)" }} />
      <div style={{ position: "absolute", top: 230, left: 40, right: 40, display: "flex", flexDirection: "column", alignItems: "center", gap: 0 }}>
        {rows.map((r, i) => (
          <div key={i} style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", alignItems: "baseline", lineHeight: r.key ? 1.0 : 1.15 }}>
            {r.words.map((w, j) => (r.key ? <Key key={j} w={w} t={t} style={c.style} /> : <Small key={j} w={w} t={t} />))}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};
