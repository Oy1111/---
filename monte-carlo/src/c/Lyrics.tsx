import React from "react";
import { AbsoluteFill } from "remotion";
import { LINES, Word } from "../data/timing";
import { C, back, clamp, easeOut, foil } from "../lib";

/**
 * Tekst i "Jackpot Casino"-stil: øverst (y≈210–640) på et sort lak-skilt med guldkant.
 * Småord: Cinzel 700 creme. Nøgleord: Cinzel 900 i guldfolie med lys-sweep, får deres egen række.
 * Kursiv accent: Playfair 700 italic i kasino-rød. Ord der ikke er sunget endnu står svagt.
 */
const SHADOW = "0 4px 0 rgba(0,0,0,.55), 0 10px 22px rgba(0,0,0,.7)";

const Wd: React.FC<{ w: Word; t: number; big: number }> = ({ w, t, big }) => {
  const d = t - w.t;
  const on = d >= 0;
  const k = easeOut(d / 0.16);
  const txt = w.w.replace(/[,]$/, "");
  if (w.key) {
    const s = on ? 0.6 + back(d / 0.28) * 0.4 : 0.9;
    const size = Math.min(big, 880 / (Math.max(4, txt.length) * 0.8));
    return (
      <span style={{ display: "inline-block", fontFamily: "Cinzel900", fontSize: size, lineHeight: 1.02, margin: "0 12px", transform: `scale(${s}) rotate(${on ? (1 - k) * -4 : 0}deg)`, opacity: on ? 1 : 0.18, color: on ? "transparent" : C.cream, backgroundImage: on ? foil(clamp(d / 0.9) * 1.2) : undefined, WebkitBackgroundClip: on ? "text" : undefined, backgroundClip: on ? "text" : undefined, filter: on ? `drop-shadow(0 6px 0 #3a2504) drop-shadow(0 12px 18px rgba(0,0,0,.8)) drop-shadow(0 0 ${Math.max(0, 1 - d * 2) * 30}px rgba(255,214,120,.9))` : undefined, whiteSpace: "nowrap", letterSpacing: 2 }}>
        {txt.toUpperCase()}
      </span>
    );
  }
  if (w.it) {
    return (
      <span style={{ display: "inline-block", fontFamily: "PlayfairI", fontStyle: "italic", fontWeight: 700, fontSize: 78, margin: "0 12px", color: on ? "#ff5a6e" : C.cream, opacity: on ? 1 : 0.2, transform: `translateY(${on ? (1 - k) * 20 : 0}px)`, textShadow: on ? `${SHADOW}, 0 0 24px rgba(200,16,46,.6)` : undefined, whiteSpace: "nowrap" }}>
        {txt.toLowerCase()}
      </span>
    );
  }
  return (
    <span style={{ display: "inline-block", fontFamily: "Cinzel700", fontSize: 70, margin: "0 11px", color: C.cream, opacity: on ? 1 : 0.22, transform: `scale(${on ? 1 + (1 - k) * 0.18 : 1})`, textShadow: on ? SHADOW : undefined, whiteSpace: "nowrap" }}>
      {txt.toUpperCase()}
    </span>
  );
};

export const Lyrics: React.FC<{ t: number; hideAfter: number }> = ({ t, hideAfter }) => {
  if (t > hideAfter) return null;
  // aktuel linje
  let li = -1;
  for (let i = 0; i < LINES.length; i++) if (LINES[i].words[0].t - 0.12 <= t) li = i;
  if (li < 0) return null;
  const L = LINES[li].words;
  // aktuel bid
  const chunks = Array.from(new Set(L.map((w) => w.c)));
  let ci = chunks[0];
  for (const c of chunks) if (L.find((w) => w.c === c)!.t - 0.1 <= t) ci = c;
  const words = L.filter((w) => w.c === ci);
  const c0 = words[0].t;
  const next = LINES[li + 1]?.words[0].t ?? 99;
  const last = words[words.length - 1].t;
  const end = Math.min(next - 0.12, last + 2.2);
  const o = clamp((t - c0 + 0.12) / 0.12) * (1 - clamp((t - end) / 0.15));
  // rækker: nøgleord får egen række
  const rows: Word[][] = [];
  let cur: Word[] = [];
  for (const w of words) {
    if (w.key) {
      if (cur.length) rows.push(cur);
      cur = [];
      const prev = rows[rows.length - 1];
      if (prev && prev[0].key && prev.length < 2 && (prev[0].w + w.w).length < 11) prev.push(w);
      else rows.push([w]);
    } else cur.push(w);
  }
  if (cur.length) rows.push(cur);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", top: 205, left: 70, right: 70, height: 440, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", opacity: o, transform: `translateY(${(1 - easeOut((t - c0 + 0.12) / 0.2)) * -30}px)` }}>
        {rows.map((r, i) => (
          <div key={i} style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", alignItems: "baseline", lineHeight: 1.05 }}>
            {r.map((w, j) => <Wd key={j} w={w} t={t} big={r.length > 1 ? 120 : 170} />)}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};
