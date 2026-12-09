import React from "react";
import { AbsoluteFill, random, useCurrentFrame } from "remotion";
import { CHUNKS, Word } from "../data/timing";
import { FPS, clamp, easeOut } from "../lib";

/**
 * "Jackpot"-typografi (ny stil): småord i hvid Anton, nøgleordet på egen linje
 * i guldfolie, hvor hvert bogstav ruller ind som en spillemaskine-tromle og
 * lander med et lille hop. ~kursiv = slang/somali-ord i Playfair, champagne-farve.
 * Kommende ord står svagt (22 %).
 */

const FOIL = (sh: number) =>
  `linear-gradient(100deg,#8a5a14 ${sh - 60}%,#f7d77c ${sh - 25}%,#fffbe8 ${sh}%,#f2c55c ${sh + 18}%,#a8701f ${sh + 55}%)`;
const SH = "0 6px 18px rgba(0,0,0,.85), 0 2px 3px rgba(0,0,0,.9)";
const GLYPHS = "7$♦♣♠♥×2AKQJ";
const LEAD = 0.04;

const clean = (s: string) => s.replace(/[,?!.]$/, "");

/** Ét bogstav på en tromle: ruller gennem symboler og lander på det rigtige tegn. */
const Reel: React.FC<{ ch: string; d: number; i: number; size: number; seed: string; sh: number; red?: boolean }> = ({ ch, d, i, size, seed, sh, red }) => {
  const start = i * 0.035;
  const dur = 0.26;
  const k = clamp((d - start) / dur);
  const h = size * 1.04;
  const N = 6;
  const pos = easeOut(k) * N; // tromle-position
  const bounce = k >= 1 ? Math.sin(Math.min(1, (d - start - dur) / 0.18) * Math.PI) * -0.08 : 0;
  const cells = Array.from({ length: N + 1 }).map((_, j) => (j === N ? ch : GLYPHS[Math.floor(random(seed + i + "_" + j) * GLYPHS.length)]));
  const fill = red
    ? "linear-gradient(180deg,#ffe0d8 0%,#ff6a4a 45%,#b3141f 100%)"
    : FOIL(sh);
  return (
    <span style={{ display: "inline-block", height: h, overflow: "hidden", verticalAlign: "top", position: "relative", lineHeight: `${h}px` }}>
      <span style={{ visibility: "hidden" }}>{ch === " " ? "\u00a0" : ch}</span>
      <span style={{ position: "absolute", left: "50%", top: 0, display: "block", textAlign: "center", transform: `translate(-50%, ${(-(pos - N) - N + bounce) * h}px)` }}>
        {cells.map((c, j) => (
          <span
            key={j}
            style={{
              display: "block",
              height: h,
              lineHeight: `${h}px`,
              backgroundImage: j === N ? fill : "linear-gradient(180deg,#fff,#bbb)",
              WebkitBackgroundClip: "text",
              backgroundClip: "text",
              color: "transparent",
              opacity: j === N ? 1 : 0.55,
              filter: j === N ? "none" : "blur(2px)",
            }}
          >
            {c === " " ? " " : c}
          </span>
        ))}
      </span>
    </span>
  );
};

const KeyWord: React.FC<{ w: Word; t: number; size: number; style: string }> = ({ w, t, size, style }) => {
  const d = t - w.t + LEAD;
  const txt = clean(w.w).toUpperCase();
  if (d < 0) {
    return (
      <div style={{ fontFamily: "Anton", fontSize: size, lineHeight: 1.04, color: "rgba(244,241,234,.2)", whiteSpace: "nowrap" }}>{txt}</div>
    );
  }
  const sh = ((t * 90) % 260) - 60; // lys-sweep
  const glowK = Math.max(0, 1 - d / 0.6);
  const red = style === "siren" ? Math.floor(t * 8) % 2 === 0 : false;
  const blue = style === "siren" && !red;
  const shake = style === "siren" || style === "stop" ? Math.sin(t * 70) * 6 * Math.max(0, 1 - d / 0.5) : 0;
  const dbl = style === "double" ? easeOut((d - 0.25) / 0.3) : 0;
  const pop = style === "pop" ? 1 + Math.max(0, 1 - d / 0.35) * 0.25 : 1;
  const sweden = style === "sverige";
  const letters = txt.split("");
  const reel = (off: number) => (
    <div style={{ display: "flex", justifyContent: "center", whiteSpace: "nowrap" }}>
      {letters.map((c, i) => (
        <Reel key={i} ch={c} d={d - off} i={i} size={size} seed={w.w + w.t} sh={sh} red={red || style === "stop"} />
      ))}
    </div>
  );
  return (
    <div
      style={{
        fontFamily: "Anton",
        fontSize: size,
        position: "relative",
        transform: `translateX(${shake}px) scale(${pop})`,
        filter: `drop-shadow(0 0 ${8 + glowK * 30}px ${blue ? "rgba(70,120,255,.9)" : red || style === "stop" ? "rgba(255,60,50,.8)" : sweden ? "rgba(255,210,30,.75)" : "rgba(255,200,110,.75)"}) drop-shadow(0 8px 10px rgba(0,0,0,.9))`,
      }}
    >
      {dbl > 0 && (
        <div style={{ position: "absolute", inset: 0, transform: `translate(${dbl * 26}px, ${-dbl * 18}px)`, opacity: 0.45 * dbl, filter: "blur(1px)" }}>{reel(0)}</div>
      )}
      {reel(0)}
      {sweden && d > 0.3 && (
        <div style={{ height: 10, margin: "4px auto 0", width: `${easeOut((d - 0.3) / 0.3) * 70}%`, background: "linear-gradient(90deg,#1a5fb4 0 40%,#ffd21a 40% 60%,#1a5fb4 60%)", borderRadius: 5 }} />
      )}
      {style === "double" && dbl > 0.5 && (
        <div style={{ position: "absolute", right: -10, top: -30, fontSize: size * 0.42, color: "#ffe9a8", transform: `rotate(12deg) scale(${easeOut((d - 0.45) / 0.2)})` }}>×2</div>
      )}
    </div>
  );
};

const Small: React.FC<{ w: Word; t: number; italic: boolean }> = ({ w, t, italic }) => {
  const d = t - w.t + LEAD;
  const on = d >= 0;
  const k = easeOut(d / 0.14);
  const base: React.CSSProperties = {
    display: "inline-block",
    margin: "0 12px",
    transform: `translateY(${on ? (1 - k) * 18 : 0}px) scale(${on ? 1 + (1 - k) * 0.12 : 1})`,
    opacity: on ? 1 : 0.22,
    whiteSpace: "nowrap",
    textShadow: SH,
  };
  if (italic)
    return (
      <span style={{ ...base, fontFamily: "Playfair", fontStyle: "italic", fontSize: 92, color: on ? "#f3d9a4" : "#f4f1ea" }}>{clean(w.w).toLowerCase()}</span>
    );
  return <span style={{ ...base, fontFamily: "Anton", fontSize: 86, color: "#f6f2ea", textTransform: "uppercase" }}>{clean(w.w)}</span>;
};

export const Lyrics: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const c = CHUNKS.find((ch) => t >= ch.t0 - 0.12 && t < ch.t1);
  if (!c) return null;
  const inK = easeOut((t - (c.t0 - 0.12)) / 0.18);
  const outK = clamp((c.t1 - t) / 0.16);
  const keys = c.words.filter((w) => w.key);
  const smalls = c.words.filter((w) => !w.key);
  const size = (w: Word) => {
    const n = clean(w.w).length;
    return n <= 5 ? 210 : n <= 7 ? 180 : n <= 9 ? 150 : 124;
  };
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {/* mørkt bånd bag teksten */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,6,8,.72) 0%, rgba(4,6,8,.5) 22%, rgba(4,6,8,0) 38%)", opacity: inK * outK }} />
      <div style={{ position: "absolute", top: 230, left: 40, right: 40, textAlign: "center", opacity: inK * outK }}>
        <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", rowGap: 4 }}>
          {smalls.map((w, i) => (
            <Small key={i} w={w} t={t} italic={!!w.it} />
          ))}
        </div>
        <div style={{ marginTop: 12, display: "flex", flexDirection: "column", alignItems: "center", gap: 0 }}>
          {keys.map((w, i) => (
            <KeyWord key={i} w={w} t={t} size={size(w)} style={c.style} />
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};
