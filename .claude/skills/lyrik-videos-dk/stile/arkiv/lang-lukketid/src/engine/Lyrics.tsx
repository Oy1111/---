import React from "react";
import { AbsoluteFill } from "remotion";
import { C, backOut, clamp, easeOut } from "../lib";

export type Kind = "n" | "it" | "key" | "red" | "gold";
export type Word = { w: string; t: number; kind: Kind };
export type Chunk = { words: Word[]; t0: number; t1: number; y?: number };

const ANTON = "Anton, Impact, sans-serif";
const PLAY = "Playfair, Georgia, serif";
const SH = "0 4px 6px rgba(0,0,0,.85), 0 8px 26px rgba(0,0,0,.75)";

const keyColor = (k: Kind) => (k === "red" ? C.red : k === "gold" ? C.gold : C.amber);

/** Lille ord: Anton creme / Playfair italic amber. Ord der ikke er sunget endnu står svagt. */
const Small: React.FC<{ w: Word; t: number }> = ({ w, t }) => {
  const d = t - w.t;
  const sung = d >= -0.03;
  const k = clamp((d + 0.03) / 0.14);
  const it = w.kind === "it";
  return (
    <span
      style={{
        display: "inline-block",
        margin: "0 0.14em",
        fontFamily: it ? PLAY : ANTON,
        fontStyle: it ? "italic" : "normal",
        textTransform: it ? "none" : "uppercase",
        fontSize: it ? 78 : 82,
        lineHeight: 1.06,
        color: it ? C.sodium : C.cream,
        opacity: sung ? 0.25 + 0.75 * k : 0.16,
        transform: `scale(${sung ? 1 + (1 - backOut(k)) * 0.14 : 1})`,
        textShadow: sung ? `${SH}, 0 0 22px rgba(255,214,150,${0.25 * (1 - k) + 0.1})` : SH,
      }}
    >
      {w.w}
    </span>
  );
};

/** Nøgleord skrevet med en lyspen: afsløres venstre→højre med en gnist ved pennen + lysspor under ordet. */
const Key: React.FC<{ w: Word; t: number; size: number }> = ({ w, t, size }) => {
  const d = t - w.t;
  const dur = Math.min(0.32, 0.12 + w.w.length * 0.025);
  const p = clamp((d + 0.02) / dur);
  const col = keyColor(w.kind);
  const fl = 0.9 + 0.1 * Math.sin(t * 23 + w.t * 7) * Math.sin(t * 9.1);
  const settle = easeOut((d - dur) / 0.5);
  const sparkOn = p > 0 && p < 1;
  const glow = `0 0 ${10 + 8 * (1 - settle)}px ${col}, 0 0 ${34 * fl}px ${col}, 0 0 ${80 * fl}px ${col}aa, ${SH}`;
  const txt = w.w.toUpperCase();
  return (
    <div style={{ position: "relative", display: "inline-block", lineHeight: 1, height: size * 1.04 }}>
      {/* svagt spøgelse før ordet skrives */}
      <span style={{ fontFamily: ANTON, fontSize: size, color: C.cream, opacity: p > 0 ? 0 : 0.1, textShadow: SH, whiteSpace: "nowrap" }}>{txt}</span>
      <span
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          fontFamily: ANTON,
          fontSize: size,
          whiteSpace: "nowrap",
          color: p >= 1 ? "#fffaf0" : "#ffffff",
          WebkitTextStroke: `${Math.max(2, size * 0.012)}px ${col}`,
          textShadow: glow,
          clipPath: `inset(-40% ${(1 - p) * 100}% -40% -10%)`,
          transform: `scale(${1 + (1 - easeOut(d / 0.35)) * 0.06 * (d > 0 ? 1 : 0)})`,
          transformOrigin: "50% 60%",
        }}
      >
        {txt}
      </span>
      {/* lysspor (signatur-sving) under ordet */}
      <svg style={{ position: "absolute", left: -20, top: size * 0.98, overflow: "visible" }} width={10} height={10}>
        <path
          d={`M0,${size * 0.06} C${size * 0.8},${size * 0.16} ${size * 2},${-size * 0.02} ${size * 3.4},${size * 0.05}`}
          fill="none"
          stroke={col}
          strokeWidth={size * 0.035}
          strokeLinecap="round"
          pathLength={1}
          strokeDasharray={`${p} 2`}
          opacity={0.75 * fl}
          style={{ filter: `drop-shadow(0 0 8px ${col})` }}
        />
      </svg>
      {sparkOn && (
        <div style={{ position: "absolute", left: `${p * 100}%`, top: "50%", width: 0, height: 0 }}>
          <div style={{ position: "absolute", left: -60, top: -60, width: 120, height: 120, borderRadius: 60, background: `radial-gradient(circle, #ffffff 0%, ${col} 18%, ${col}00 70%)` }} />
          <div style={{ position: "absolute", left: -90, top: -3, width: 180, height: 6, background: "linear-gradient(90deg, transparent, #fff, transparent)" }} />
          <div style={{ position: "absolute", left: -3, top: -90, width: 6, height: 180, background: "linear-gradient(180deg, transparent, #fff, transparent)" }} />
        </div>
      )}
    </div>
  );
};

export const Lyrics: React.FC<{ chunks: Chunk[]; t: number; yTop?: number }> = ({ chunks, t, yTop = 210 }) => {
  let idx = -1;
  for (let i = 0; i < chunks.length; i++) if (t >= chunks[i].t0 - 0.1) idx = i;
  if (idx < 0) return null;
  const c = chunks[idx];
  if (t > c.t1 + 0.15) return null;
  const fin = clamp((t - (c.t0 - 0.1)) / 0.12);
  const fout = 1 - clamp((t - c.t1) / 0.15);
  const rows: { key?: Word; small?: Word[] }[] = [];
  for (const w of c.words) {
    if (w.kind === "key" || w.kind === "red" || w.kind === "gold") rows.push({ key: w });
    else {
      const last = rows[rows.length - 1];
      if (last && last.small) last.small.push(w);
      else rows.push({ small: [w] });
    }
  }
  const keyLen = Math.max(0, ...c.words.filter((w) => w.kind === "key" || w.kind === "red" || w.kind === "gold").map((w) => w.w.length));
  const size = keyLen > 11 ? 132 : keyLen > 9 ? 150 : keyLen > 7 ? 172 : keyLen > 5 ? 198 : 220;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: 50,
          right: 50,
          top: c.y ?? yTop,
          textAlign: "center",
          opacity: fin * fout,
          transform: `translateY(${(1 - fout) * -18}px)`,
          filter: fout < 1 ? `blur(${(1 - fout) * 6}px)` : undefined,
        }}
      >
        {rows.map((r, i) =>
          r.key ? (
            <div key={i} style={{ margin: "2px 0 10px" }}>
              <Key w={r.key} t={t} size={size} />
            </div>
          ) : (
            <div key={i} style={{ lineHeight: 1.05 }}>
              {r.small!.map((w, j) => (
                <Small key={j} w={w} t={t} />
              ))}
            </div>
          ),
        )}
      </div>
    </AbsoluteFill>
  );
};
