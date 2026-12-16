import React from "react";
import { C, clamp, lin, backOut, rng } from "./paper";

/** Chunk-markup: *ord* = nøgleord (creme papirbogstaver), !ord! = rødt nøgleord, _ord_ = lille italic.
 *  Chunk-flag: quiet = afdæmpet (ingen pop), speaker = "hun"/"han" (intro-dialog). */
export type Chunk = { text: string; t: number[]; quiet?: boolean; speaker?: "hun" | "han"; end?: number; y?: number };

type W = { w: string; kind: "n" | "key" | "red" | "it"; t: number };

const parse = (c: Chunk): W[] => {
  const raw = c.text.split(/\s+/).filter(Boolean);
  return raw.map((r, i) => {
    let kind: W["kind"] = "n";
    let w = r;
    if (/^\*.*\*[,.?!–"]*$/.test(r)) { kind = "key"; w = r.replace(/\*/g, ""); }
    else if (/^!.*![,.?!–"]*$/.test(r) && r.length > 2) { kind = "red"; w = r.replace(/^!|!(?=[,.?–"]*$)/g, ""); }
    else if (/^_.*_[,.?!–"]*$/.test(r)) { kind = "it"; w = r.replace(/_/g, ""); }
    return { w, kind, t: c.t[i] ?? c.t[c.t.length - 1] };
  });
};

const ANTON = "'Anton', Impact, sans-serif";
const PLAY = "'Playfair', Georgia, serif";

const SmallWord: React.FC<{ w: W; now: number; quiet?: boolean }> = ({ w, now, quiet }) => {
  const k = clamp((now - w.t + 0.04) / 0.14);
  const pop = quiet ? 1 : 1 + (1 - backOut(k)) * 0.12;
  const on = now >= w.t - 0.04;
  const it = w.kind === "it";
  return (
    <span
      style={{
        display: "inline-block",
        margin: "0 0.16em",
        fontFamily: it ? PLAY : ANTON,
        fontStyle: it ? "italic" : "normal",
        textTransform: it ? "none" : "uppercase",
        fontSize: it ? (quiet ? 60 : 74) : quiet ? 62 : 80,
        color: it ? C.lamp : C.cream,
        opacity: on ? (quiet ? 0.35 + k * 0.6 : 0.2 + k * 0.8) : 0.16,
        transform: `scale(${on ? pop : 1}) translateY(${on ? 0 : 6}px)`,
        textShadow: "0 3px 0 rgba(0,0,0,.35), 0 8px 18px rgba(0,0,0,.55)",
        letterSpacing: it ? 0 : "0.01em",
        lineHeight: 1.05,
      }}
    >
      {w.w}
    </span>
  );
};

/** Nøgleord som udklippede papirbogstaver: hvert bogstav folder sig op (rotateX), let skævt, med papirskygge. */
const KeyWord: React.FC<{ w: W; now: number; size: number; seed: number }> = ({ w, now, size, seed }) => {
  const r = rng(seed);
  const letters = Array.from(w.w.toUpperCase());
  const red = w.kind === "red";
  const face = red ? C.red : C.cream;
  const side = red ? "#7a0d12" : "#a89a7e";
  return (
    <div style={{ display: "flex", justifyContent: "center", perspective: 900, height: size * 1.02 }}>
      {letters.map((ch, i) => {
        const rot = (r() - 0.5) * 7;
        const dy = (r() - 0.5) * 10;
        const t0 = w.t - 0.03 + i * 0.028;
        const k = clamp((now - t0) / 0.22);
        const fold = (1 - backOut(k)) * 92;
        const vis = now >= t0;
        return (
          <span
            key={i}
            style={{
              display: "inline-block",
              fontFamily: ANTON,
              fontSize: size,
              lineHeight: 1,
              color: face,
              opacity: vis ? 1 : 0.12,
              transformOrigin: "50% 100%",
              transform: `translateY(${dy}px) rotate(${rot}deg) rotateX(${vis ? fold : 0}deg)`,
              textShadow: `0 ${size * 0.025}px 0 ${side}, 0 ${size * 0.05}px ${size * 0.08}px rgba(0,0,0,.6)`,
              margin: `0 ${ch === " " ? size * 0.12 : size * 0.008}px`,
            }}
          >
            {ch}
          </span>
        );
      })}
    </div>
  );
};

export const Captions: React.FC<{ chunks: Chunk[]; now: number; yTop?: number }> = ({ chunks, now, yTop = 200 }) => {
  // aktiv chunk
  let idx = -1;
  for (let i = 0; i < chunks.length; i++) if (now >= chunks[i].t[0] - 0.08) idx = i;
  if (idx < 0) return null;
  const c = chunks[idx];
  const end = c.end ?? (chunks[idx + 1] ? chunks[idx + 1].t[0] - 0.08 : c.t[c.t.length - 1] + 1.6);
  if (now > end + 0.12) return null;
  const fadeOut = 1 - lin(now, end - 0.02, end + 0.12);
  const fadeIn = lin(now, c.t[0] - 0.08, c.t[0] + 0.04);
  const words = parse(c);
  // del i rækker: småord samles, nøgleord får egen række
  const rows: { key?: W; small?: W[] }[] = [];
  for (const w of words) {
    if (w.kind === "key" || w.kind === "red") rows.push({ key: w });
    else {
      const last = rows[rows.length - 1];
      if (last && last.small) last.small.push(w);
      else rows.push({ small: [w] });
    }
  }
  const keyLen = Math.max(0, ...words.filter((w) => w.kind === "key" || w.kind === "red").map((w) => w.w.length));
  const size = c.quiet ? 120 : keyLen > 11 ? 124 : keyLen > 8 ? 150 : keyLen > 5 ? 188 : 216;
  return (
    <div
      style={{
        position: "absolute",
        left: 60,
        right: 60,
        top: c.y ?? yTop,
        textAlign: "center",
        opacity: fadeOut * fadeIn,
      }}
    >
      {c.speaker ? (
        <div style={{ fontFamily: PLAY, fontStyle: "italic", fontSize: 52, color: c.speaker === "hun" ? C.lamp : "#ff6a5a", marginBottom: 6, textShadow: "0 4px 12px rgba(0,0,0,.6)" }}>
          — {c.speaker}
        </div>
      ) : null}
      {rows.map((row, i) =>
        row.key ? (
          <KeyWord key={i} w={row.key} now={now} size={size} seed={idx * 31 + i} />
        ) : (
          <div key={i} style={{ lineHeight: 1.08, marginBottom: 4 }}>
            {row.small!.map((w, j) => (
              <SmallWord key={j} w={w} now={now} quiet={c.quiet} />
            ))}
          </div>
        ),
      )}
    </div>
  );
};
