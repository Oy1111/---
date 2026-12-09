import React from "react";
import { AbsoluteFill } from "remotion";
import { WORDS, LINE_MARKUP, LINE_STYLE } from "./data/timing";
import { clamp, easeOut, rnd } from "./lib";

/**
 * Tekst i airbrush-stil: normale ord = Anton-versaler med pink sprøjte-glød,
 * småord = Yellowtail-script i fersken, nøgleord = fede airbrush-boblebogstaver (Bagel)
 * med solnedgangs-gradient, hvid glansstreg, sprøjte-halo og stjerneglimt.
 * Ord der ikke er sunget endnu står svagt som en skabelon.
 */

type Tok = { w: string; t: number; kind: "n" | "s" | "k"; chunk: number; idx: number };

const GRAD: Record<string, string> = {
  sunset: "linear-gradient(180deg,#fff6e8 0%,#ffd0a0 30%,#ff8fa8 58%,#d94fa0 80%,#7a3aa8 100%)",
  ice: "linear-gradient(180deg,#ffffff 0%,#d8f1ff 35%,#7cc4ff 65%,#3b6fd9 100%)",
  gold: "linear-gradient(180deg,#fffbe8 0%,#ffe08a 35%,#f3a93c 68%,#b8641c 100%)",
  violet: "linear-gradient(180deg,#fff0ff 0%,#e8b6ff 35%,#b06cf0 65%,#5b2aa8 100%)",
  pink: "linear-gradient(180deg,#fff0f6 0%,#ffb3d4 35%,#ff5fa2 65%,#b01e66 100%)",
};
const HALO: Record<string, string> = {
  sunset: "255,95,160",
  ice: "110,190,255",
  gold: "255,190,90",
  violet: "180,110,255",
  pink: "255,90,160",
};

const parse = (): Tok[][] => {
  const out: Tok[][] = [];
  LINE_MARKUP.forEach((m, li) => {
    const ws = WORDS.filter((x) => x.l === li);
    const toks: Tok[] = [];
    let chunk = 0;
    let wi = 0;
    for (const raw of m.split(/\s+/).filter(Boolean)) {
      if (raw === "|") {
        chunk++;
        continue;
      }
      const kind = raw.startsWith("*") ? "k" : raw.startsWith("~") ? "s" : "n";
      const w = raw.replace(/^[*~]/, "").replace(/\*$/, "");
      const src = ws[wi];
      if (!src) throw new Error(`markup og ord passer ikke i linje ${li}: ${m}`);
      toks.push({ w, t: src.t, kind, chunk, idx: wi });
      wi++;
    }
    if (wi !== ws.length) throw new Error(`linje ${li}: ${wi} tokens vs ${ws.length} ord`);
    out.push(toks);
  });
  return out;
};
const LINES = parse();

/** Chunks i tidsrækkefølge med start/slut */
const CHUNKS = (() => {
  const cs: { li: number; ci: number; toks: Tok[]; t0: number; t1: number; a0: number }[] = [];
  LINES.forEach((toks, li) => {
    const n = Math.max(...toks.map((x) => x.chunk)) + 1;
    for (let ci = 0; ci < n; ci++) {
      const tk = toks.filter((x) => x.chunk === ci);
      cs.push({ li, ci, toks: tk, t0: tk[0].t, t1: 0, a0: 0 });
    }
  });
  for (let i = 0; i < cs.length; i++) {
    const next = cs[i + 1];
    const lastW = cs[i].toks[cs[i].toks.length - 1].t;
    let t1 = lastW + 1.5;
    if (next) t1 = Math.min(t1, next.t0 - 0.16);
    if (next && next.t0 - lastW <= 1.9) t1 = next.t0 - 0.16;
    cs[i].t1 = Math.max(t1, lastW + 0.35);
  }
  for (let i = 0; i < cs.length; i++) {
    const prev = cs[i - 1];
    cs[i].a0 = Math.max(cs[i].t0 - 0.3, prev ? prev.t1 : -1);
  }
  return cs;
})();

const clean = (w: string) => w.replace(/[,.]+$/, "");

const KeySparkles: React.FC<{ d: number; seed: string; size: number }> = ({ d, seed, size }) => {
  if (d < 0) return null;
  const pts = [
    [0.96, 0.12, 1],
    [0.06, 0.78, 0.7],
    [0.62, 0.02, 0.5],
  ];
  return (
    <svg style={{ position: "absolute", inset: 0, width: "100%", height: "100%", overflow: "visible", pointerEvents: "none" }}>
      {pts.map(([px, py, s], i) => {
        const k = easeOut((d - 0.08 - i * 0.07) / 0.25);
        const tw = 0.75 + 0.25 * Math.sin(d * 6 + i * 2);
        const r = size * 0.22 * s * k * tw;
        if (r <= 0.5) return null;
        const a = r * 0.12;
        const p = `M0,${-r} C${a},${-a} ${a},${-a} ${r},0 C${a},${a} ${a},${a} 0,${r} C${-a},${a} ${-a},${a} ${-r},0 C${-a},${-a} ${-a},${-a} 0,${-r} Z`;
        return (
          <g key={i} transform={`translate(${px * 100}%,0)`}>
            <g style={{ transform: `translate(${px * 100}%, ${py * 100}%)` }}>
              <circle r={r * 0.6} fill="white" opacity={0.25} style={{ filter: "blur(6px)" }} />
              <path d={p} fill="white" transform={`rotate(${rnd(seed + i) * 30})`} />
            </g>
          </g>
        );
      })}
    </svg>
  );
};

const Word: React.FC<{ tok: Tok; t: number; style: string; keySize: number; inline?: boolean }> = ({ tok, t, style, keySize, inline }) => {
  const d = t - tok.t + 0.04; // vis lige før ordet
  const on = d >= 0;
  const k = easeOut(d / (tok.kind === "k" ? 0.22 : 0.13));
  const txt = clean(tok.w);
  const ghost = 0.17;
  if (tok.kind === "s") {
    return (
      <span
        style={{
          fontFamily: "Yellowtail",
          fontSize: 104,
          lineHeight: 1.0,
          color: "#ffc39e",
          margin: "0 14px",
          display: "inline-block",
          opacity: on ? 0.35 + 0.65 * k : ghost,
          filter: on ? `blur(${(1 - k) * 8}px)` : "none",
          textShadow: on ? "0 0 22px rgba(255,140,110,.55), 0 4px 10px rgba(0,0,0,.85)" : "none",
          transform: `translateY(6px) scale(${on ? 1 + (1 - k) * 0.12 : 1})`,
        }}
      >
        {txt.toLowerCase()}
      </span>
    );
  }
  if (tok.kind === "n") {
    return (
      <span
        style={{
          fontFamily: "Anton",
          fontSize: 92,
          lineHeight: 1.08,
          color: "#fff4ee",
          margin: "0 13px",
          display: "inline-block",
          letterSpacing: 1,
          opacity: on ? 0.35 + 0.65 * k : ghost,
          filter: on ? `blur(${(1 - k) * 9}px)` : "none",
          textShadow: on ? "0 0 26px rgba(255,80,160,.55), 0 0 6px rgba(255,170,200,.35), 0 5px 12px rgba(0,0,0,.9)" : "none",
          transform: `scale(${on ? 1 + (1 - k) * 0.14 : 1})`,
        }}
      >
        {txt.toUpperCase()}
      </span>
    );
  }
  // nøgleord
  const grad = GRAD[style] ?? GRAD.sunset;
  const halo = HALO[style] ?? HALO.sunset;
  const sweep = clamp(d / 0.24) * 130 - 10; // sprøjte-fejning venstre→højre
  const shine = ((d * 70) % 260) - 60;
  return (
    <span style={{ display: inline ? "inline-block" : "block", position: "relative", margin: inline ? "0 4px" : "2px 0 0", lineHeight: 1.0 }}>
      <span
        style={{
          position: "relative",
          display: "inline-block",
          fontFamily: "Bagel",
          fontSize: keySize,
          letterSpacing: 2,
          padding: "0 18px",
          color: on ? "transparent" : "rgba(255,240,235,.16)",
          backgroundImage: on ? `linear-gradient(100deg, transparent ${shine - 8}%, rgba(255,255,255,.75) ${shine}%, transparent ${shine + 8}%), ${grad}` : "none",
          WebkitBackgroundClip: "text",
          backgroundClip: "text",
          filter: on ? `drop-shadow(0 0 ${28 + (1 - k) * 30}px rgba(${halo},${0.55 + (1 - k) * 0.4})) drop-shadow(0 10px 8px rgba(0,0,0,.75)) blur(${(1 - k) * 6}px)` : "none",
          WebkitMaskImage: on && sweep < 120 ? `linear-gradient(90deg,#000 ${sweep - 18}%,rgba(0,0,0,.35) ${sweep}%,transparent ${sweep + 10}%)` : undefined,
          transform: `scale(${on ? 1 + (1 - k) * 0.18 : 0.96}) rotate(${on ? (1 - k) * -3 : 0}deg)`,
        }}
      >
        {/* cifre i Anton: Bagels "5" ligner et "S" */}
        {txt
          .toUpperCase()
          .split(/(\d+)/)
          .map((seg, i) => (/^\d+$/.test(seg) ? <span key={i} style={{ fontFamily: "Anton", fontSize: "1.08em", letterSpacing: 4 }}>{seg}</span> : seg))}
        {on && <KeySparkles d={d} seed={txt} size={keySize} />}
      </span>
    </span>
  );
};

export const Lyrics: React.FC<{ t: number; hide?: number }> = ({ t, hide = 0 }) => {
  const cur = CHUNKS.filter((c) => t >= c.a0 && t < c.t1);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: 1 - hide }}>
      {cur.map((c) => {
        const fadeIn = clamp((t - c.a0) / 0.14);
        const fadeOut = clamp((c.t1 - t) / 0.16);
        const style = LINE_STYLE[c.li] ?? "sunset";
        const keyLen = Math.max(1, ...c.toks.filter((x) => x.kind === "k").map((x) => clean(x.w).length));
        const keySize = Math.min(196, Math.round(1500 / (keyLen * 0.82 + 1.2)));
        const nKeys = c.toks.filter((x) => x.kind === "k").length;
        return (
          <div
            key={`${c.li}-${c.ci}`}
            style={{
              position: "absolute",
              left: 50,
              right: 50,
              top: 210,
              textAlign: "center",
              opacity: fadeIn * fadeOut,
              filter: fadeOut < 1 ? `blur(${(1 - fadeOut) * 10}px)` : "none",
            }}
          >
            {c.toks.map((tok, i) => (
              <Word key={i} tok={tok} t={t} style={style} keySize={nKeys > 2 ? 132 : keySize} inline={nKeys > 2} />
            ))}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
