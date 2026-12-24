import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { CHUNKS, Chunk, Word, wt } from "../data/timing";
import { FPS, clamp, easeOut } from "../lib";

/** glas-farver: [lys, mellem, mørk, glød] */
const G: Record<string, [string, string, string, string]> = {
  ruby: ["#ffc2ca", "#e3213f", "#6e0818", "#ff4060"],
  amber: ["#fff4cc", "#f2b33a", "#86480a", "#ffb43a"],
  cobalt: ["#d6ecff", "#3f7fe8", "#0e2a6e", "#4f9bff"],
  emerald: ["#d8ffe2", "#2fb36c", "#0a4628", "#3ee08a"],
  violet: ["#f2dcff", "#9a52e2", "#371262", "#b06cff"],
  grey: ["#e2e5ea", "#8d939b", "#3a3f47", "#b8c4d6"],
  ice: ["#ffffff", "#b4dbff", "#4a6fa0", "#bfe2ff"],
  pink: ["#ffe0f4", "#ff4fae", "#741050", "#ff6ac0"],
  warm: ["#fff3c8", "#ff9a3a", "#a3201a", "#ffb050"],
};

const STYLE: Record<string, string> = {
  drama: "ruby",
  broedre: "cobalt",
  stum: "grey",
  loeve: "amber",
  kaer1: "grey",
  kaer2: "grey",
  kaer3: "grey",
  kaer4: "grey",
  unge: "amber",
  insta: "pink",
  ramme: "ruby",
  sedler: "emerald",
  nana: "amber",
  sagt: "cobalt",
  givet: "violet",
  plejede: "amber",
  ligetil: "amber",
  ni: "amber",
  familie: "warm",
  soevn: "ice",
};

const LEAD = "#120d0a";
const DIVIDERS =
  "linear-gradient(104deg, transparent 0 31%, #120d0a 31% 32.4%, transparent 32.4% 63%, #120d0a 63% 64.4%, transparent 64.4%)," +
  "linear-gradient(178deg, transparent 0 47%, #120d0a 47% 50%, transparent 50%)," +
  "linear-gradient(64deg, transparent 0 82%, #120d0a 82% 83.4%, transparent 83.4%)";

/** Nøgleord: bly-indfattede glasbogstaver, slukkede indtil ordet synges, så tændes de bagfra */
const GlassWord: React.FC<{ w: Word; t: number; c: Chunk; size: number; idx: number }> = ({ w, t, c, size, idx }) => {
  const d = t - w.t;
  const on = d >= 0;
  let col = STYLE[c.style] ?? "amber";
  let txt = w.w.replace(/[,?!.]$/, "").toUpperCase();
  // lys-kurve: slukket (0.32) → blink (1.5) → 1.05
  let lit = on ? 1.05 + 0.6 * Math.exp(-d * 6) : 0.46;
  let glow = on ? 0.55 + 0.6 * Math.exp(-d * 5) : 0;
  const fi = Math.floor(d * 30 + 1e-3);
  // lange ord fylder allerede bredden → mindre slam, så de ikke klippes ved kanten
  const slamAmt = txt.length > 8 ? 0.35 : txt.length > 6 ? 0.7 : 1;
  const pop = on ? 1 + (([1.26, 1.13, 1.05][fi] ?? 1) - 1) * slamAmt : 0.96;
  const ghost = on && fi < 2 ? (fi === 0 ? 1 : 0.5) : 0;
  let extra: React.CSSProperties = {};
  let letterFx: ((i: number) => React.CSSProperties) | null = null;
  // stil-specifikke tricks
  if (c.style === "drama" && on) col = Math.floor(d * 6) % 2 ? "cobalt" : "ruby";
  if (c.style.startsWith("kaer")) {
    // flimrer som et dødt lys, tænder aldrig rigtigt
    const f = on && d < 1.2 ? (Math.sin(d * 41) > 0.1 ? 1 : 0.4) : 0.75;
    lit = on ? 0.55 + 0.45 * f * Math.exp(-Math.max(0, d - 0.3) * 1.5) : 0.46;
    glow = on ? 0.25 * f : 0;
    if (c.style === "kaer4" && on) lit *= 1 - 0.4 * clamp(d / 0.8);
  }
  if (c.style === "plejede" && on) {
    const fade = clamp((d - 0.3) / 1.0);
    extra = { filter: `saturate(${1 - fade * 0.9}) sepia(${fade * 0.6})` };
  }
  if (c.style === "broedre" && txt === "BRØDRE") {
    letterFx = (i) => {
      if (!on || (i !== 1 && i !== 4)) return {};
      const k = clamp((d - 0.1 - (i === 4 ? 0.15 : 0)) / 0.7);
      return { transform: `translateY(${k * k * 260}px) rotate(${k * (i === 1 ? -25 : 30)}deg)`, opacity: 1 - k };
    };
  }
  if (c.style === "ligetil" && on) {
    letterFx = (i) => {
      const k = clamp((d - 0.05) / 0.6);
      return { transform: `translateY(${Math.sin(i * 1.4) * 26 * k}px) rotate(${Math.sin(i * 2.1) * 12 * k}deg)` };
    };
  }
  if (c.style === "loeve" && txt === "SPIST" && on) {
    const k = clamp((d - 0.05) / 0.15);
    extra = { WebkitMaskImage: `radial-gradient(circle at 104% -8%, transparent 0 ${k * 32}%, #000 ${k * 32 + 0.5}%)`, maskImage: `radial-gradient(circle at 104% -8%, transparent 0 ${k * 32}%, #000 ${k * 32 + 0.5}%)` };
  }
  if (c.style === "loeve" && txt === "LØVEHJERTE") col = on ? "ruby" : "amber";
  const [c0, c1, c2, cg] = G[col];
  const fill: React.CSSProperties = {
    backgroundImage: `${DIVIDERS}, url(${staticFile("tex/glass.png")}), linear-gradient(180deg, ${c0} 0%, ${c1} 48%, ${c2} 100%)`,
    backgroundSize: "100% 100%, 420px 420px, 100% 100%",
    backgroundBlendMode: "normal, overlay, normal",
    WebkitBackgroundClip: "text",
    backgroundClip: "text",
    color: "transparent",
  };
  const base: React.CSSProperties = {
    fontFamily: "Cinzel",
    fontWeight: 900,
    fontSize: size,
    lineHeight: 1.02,
    letterSpacing: size * 0.02,
    whiteSpace: "nowrap",
  };
  const letters = letterFx ? txt.split("") : [txt];
  return (
    <span style={{ display: "inline-block", position: "relative", margin: "0 16px", transform: `scale(${pop})`, ...extra }}>
      {/* slam-smear: grå ghost-kopier nedad i de første 2 frames */}
      {ghost > 0 &&
        [0.35, 0.25, 0.16, 0.08].map((o, k) => (
          <span key={`g${k}`} style={{ ...base, position: "absolute", left: 0, top: 0, color: `rgba(185,185,190,${o * ghost})`, transform: `translateY(${14 * (k + 1)}px)` }}>
            {txt}
          </span>
        ))}
      {/* bly-kant */}
      <span style={{ ...base, color: "transparent", WebkitTextStroke: `${size * 0.16}px ${LEAD}`, position: "absolute", left: 0, top: 0, filter: "drop-shadow(0 10px 14px rgba(0,0,0,.9))" }}>
        {letters.map((ch, i) => (
          <span key={i} style={{ display: "inline-block", ...(letterFx ? letterFx(i) : {}) }}>
            {ch}
          </span>
        ))}
      </span>
      {/* glasset */}
      <span
        style={{
          ...base,
          position: "relative",
          display: "inline-block",
          filter: `brightness(${lit}) ${glow > 0 ? `drop-shadow(0 0 ${22 + glow * 30}px ${cg})` : ""}`,
        }}
      >
        {letters.map((ch, i) => (
          <span key={i} style={{ display: "inline-block", ...fill, ...(letterFx ? letterFx(i) : {}) }}>
            {ch}
          </span>
        ))}
      </span>
    </span>
  );
};

const PlainWord: React.FC<{ w: Word; t: number }> = ({ w, t }) => {
  const d = t - w.t;
  const on = d >= 0;
  const k = easeOut(d / 0.15);
  if (w.small)
    return (
      <span
        style={{
          fontFamily: "Playfair",
          fontStyle: "italic",
          fontWeight: 700,
          fontSize: 74,
          lineHeight: 1.1,
          margin: "0 10px",
          display: "inline-block",
          color: "#f1c15a",
          opacity: on ? 1 : 0.3,
          textShadow: "0 4px 14px rgba(0,0,0,.95), 0 0 2px #000",
          transform: `translateY(${on ? (1 - k) * -10 : 0}px)`,
        }}
      >
        {w.w}
      </span>
    );
  return (
    <span
      style={{
        fontFamily: "Anton",
        fontSize: 86,
        lineHeight: 1.12,
        margin: "0 11px",
        display: "inline-block",
        color: "#f4ecd8",
        opacity: on ? 1 : 0.28,
        textShadow: "0 5px 16px rgba(0,0,0,.95), 0 2px 3px #000",
        textTransform: "uppercase",
        transform: `translateY(${on ? (1 - k) * -10 : 0}px)`,
      }}
    >
      {w.w}
    </span>
  );
};

const ChunkView: React.FC<{ c: Chunk; t: number }> = ({ c, t }) => {
  const fadeIn = clamp((t - (c.t0 - 0.06)) / 0.06);
  const ex = clamp((t - (c.t1 - 0.06)) / 0.2);
  const rows: { key: boolean; words: Word[] }[] = [];
  for (const w of c.words) {
    const last = rows[rows.length - 1];
    if (last && last.key === w.key) last.words.push(w);
    else rows.push({ key: w.key, words: [w] });
  }
  let ki = 0;
  return (
    <div
      style={{
        position: "absolute",
        top: 150,
        left: 40,
        right: 40,
        textAlign: "center",
        opacity: fadeIn * Math.pow(1 - ex, 3),
        transform: `translateY(${-70 * ex}px)`,
        filter: ex > 0 ? `grayscale(${ex}) blur(${12 * ex}px) brightness(${1 - 0.3 * ex})` : undefined,
      }}
    >
      {rows.map((r, i) =>
        r.key ? (
          <div key={i} style={{ margin: "6px 0 10px" }}>
            {r.words.map((w, j) => {
              const len = r.words.reduce((s, x) => s + x.w.length, 0);
              const size = len > 9 ? 124 : len > 7 ? 146 : 170;
              return <GlassWord key={j} w={w} t={t} c={c} size={size} idx={ki++} />;
            })}
          </div>
        ) : (
          <div key={i}>
            {r.words.map((w, j) => (
              <PlainWord key={j} w={w} t={t} />
            ))}
          </div>
        ),
      )}
    </div>
  );
};

export const Lyrics: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const cur = CHUNKS.filter((c) => t >= c.t0 - 0.06 && t <= c.t1 - 0.06).slice(-1);
  const out = CHUNKS.filter((c) => t > c.t1 - 0.06 && t <= c.t1 + 0.14 && !cur.includes(c));
  const vis = [...out, ...cur];
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(4,4,7,.82) 0%,rgba(4,4,7,.62) 20%,rgba(4,4,7,.25) 30%,rgba(0,0,0,0) 37%)" }} />
      {vis.map((c, i) => (
        <ChunkView key={`${c.li}-${c.t0}`} c={c} t={t} />
      ))}
    </AbsoluteFill>
  );
};

export const _wt = wt;
