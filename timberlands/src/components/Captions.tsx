import React from "react";
import { staticFile } from "remotion";
import { LINES, Word } from "../data/timing";
import { backOut, clamp, easeOut, lin, rng } from "../lib";

/** chunk-størrelser pr. linje (ord pr. chunk) */
const SPLITS: number[][] = [
  [3, 3],
  [5, 4],
  [4, 3, 3],
  [5, 6],
  [6, 7],
  [2, 3],
  [5],
  [5, 3, 6],
  [3, 4, 3],
  [3, 2, 1],
  [3, 2, 1],
  [3, 4, 3, 3],
  [4, 5, 3, 4, 1],
];
const ITAL = new Set(["på", "og", "til", "for", "at", "de", "der", "en", "så", "med", "igennem", "ligesom", "mine", "mig", "dig", "os", "dem"]);

type Chunk = { li: number; words: (Word & { it: boolean })[]; t0: number; t1: number; y?: number };

const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9]/g, "");

export const CHUNKS: Chunk[] = (() => {
  const out: Chunk[] = [];
  SPLITS.forEach((sizes, li) => {
    let i = 0;
    for (const n of sizes) {
      const ws = LINES[li].slice(i, i + n);
      i += n;
      let itUsed = false;
      const words = ws.map((w, k) => {
        const it = !w.key && k > 0 && !itUsed && ITAL.has(norm(w.w));
        if (it) itUsed = true;
        return { ...w, it };
      });
      out.push({ li, words, t0: ws[0].t, t1: 0 });
    }
  });
  out.forEach((c, i) => {
    const last = c.words[c.words.length - 1].t;
    const nx = out[i + 1];
    c.t1 = nx ? Math.min(nx.t0 - 0.1, last + 1.5) : last + 0.9;
  });
  return out;
})();

const ANTON = "Anton, Impact, sans-serif";
const PLAY = "Playfair, Georgia, serif";

const Small: React.FC<{ w: Word & { it: boolean }; now: number }> = ({ w, now }) => {
  const k = clamp((now - w.t + 0.05) / 0.14);
  const on = now >= w.t - 0.05;
  const pop = on ? 1 + (1 - backOut(k)) * 0.14 : 1;
  return (
    <span
      style={{
        display: "inline-block",
        margin: "0 0.14em",
        fontFamily: w.it ? PLAY : ANTON,
        fontStyle: w.it ? "italic" : "normal",
        textTransform: w.it ? "none" : "uppercase",
        fontSize: w.it ? 78 : 84,
        color: w.it ? "#f2c14e" : "#f4ead8",
        opacity: on ? 0.25 + 0.75 * k : 0.2,
        transform: `scale(${pop})`,
        textShadow: "0 3px 0 rgba(0,0,0,.45), 0 8px 22px rgba(0,0,0,.7)",
        lineHeight: 1.08,
      }}
    >
      {w.w}
    </span>
  );
};

/** nøgleord brændemærket i en læderlap: glødende kant der køler af + røg */
const Brand: React.FC<{ w: Word; now: number; seed: number; small?: boolean }> = ({ w, now, seed, small }) => {
  const r = rng(seed);
  const txt = w.w.replace(/[,.]$/, "").toUpperCase();
  const len = txt.length;
  const size = small ? 110 : len <= 3 ? 200 : len <= 5 ? 178 : len <= 7 ? 150 : len <= 9 ? 128 : 112;
  const rot = (r() - 0.5) * 5;
  const tIn = w.t - 0.14;
  const kin = easeOut((now - tIn) / 0.18);
  const d = now - w.t; // tid siden brændingen
  const burned = d >= 0;
  const heat = burned ? Math.exp(-d * 2.6) : 0; // 1 → 0
  const flash = burned ? Math.exp(-d * 14) : 0;
  const hot = `rgb(${Math.round(58 + 197 * heat)},${Math.round(26 + 150 * heat + 60 * flash)},${Math.round(8 + 40 * heat + 120 * flash)})`;
  const glow = `0 0 ${8 + 30 * heat}px rgba(255,${120 + 60 * flash},40,${0.9 * heat}), 0 0 ${60 * heat}px rgba(255,80,20,${0.7 * heat})`;
  const emboss = "0 2px 0 rgba(255,214,150,.35), 0 -2px 0 rgba(0,0,0,.55)";
  return (
    <div style={{ display: "flex", justifyContent: "center", marginTop: 10, opacity: kin, transform: `translateY(${(1 - kin) * -30}px) rotate(${rot * kin}deg) scale(${0.9 + 0.1 * kin})` }}>
      <div
        style={{
          position: "relative",
          padding: `${size * 0.06}px ${size * 0.32}px ${size * 0.02}px`,
          borderRadius: 18,
          backgroundImage: `url(${staticFile("tex/suede.png")}), linear-gradient(180deg, #d0924a 0%, #b0702c 55%, #7c4416 100%)`,
          backgroundBlendMode: "overlay, normal",
          backgroundSize: "256px 256px, 100% 100%",
          boxShadow: "0 14px 30px rgba(0,0,0,.65), inset 0 2px 0 rgba(255,230,180,.4), inset 0 -6px 12px rgba(60,20,0,.5)",
        }}
      >
        <div style={{ position: "absolute", inset: 9, borderRadius: 12, border: "3px dashed #f2c14e", opacity: 0.9 }} />
        <div
          style={{
            fontFamily: ANTON,
            fontSize: size,
            lineHeight: 1.08,
            letterSpacing: "0.02em",
            color: burned ? hot : "rgba(60,26,8,.12)",
            textShadow: burned ? `${emboss}, ${glow}` : "none",
            position: "relative",
          }}
        >
          {txt}
        </div>
        {/* røg fra brændingen */}
        {burned && d < 1.6 && (
          <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 0 }}>
            {Array.from({ length: 7 }).map((_, i) => {
              const x = 12 + i * 13 + (r() - 0.5) * 8;
              const life = d * (0.8 + r() * 0.5);
              return (
                <div
                  key={i}
                  style={{
                    position: "absolute",
                    left: `${x}%`,
                    top: -life * 160 + 40,
                    width: 50 + life * 90,
                    height: 50 + life * 90,
                    marginLeft: -(25 + life * 45),
                    borderRadius: "50%",
                    background: "rgba(220,205,185,.5)",
                    filter: "blur(16px)",
                    opacity: Math.max(0, 0.75 * (1 - d / 1.6)) * (0.5 + r() * 0.5),
                  }}
                />
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
};

export const Captions: React.FC<{ now: number; hide?: boolean }> = ({ now, hide }) => {
  if (hide) return null;
  let idx = -1;
  for (let i = 0; i < CHUNKS.length; i++) if (now >= CHUNKS[i].t0 - 0.16) idx = i;
  if (idx < 0) return null;
  const c = CHUNKS[idx];
  if (now > c.t1 + 0.12) return null;
  const op = lin(now, c.t0 - 0.16, c.t0 - 0.04) * (1 - lin(now, c.t1, c.t1 + 0.12));
  // rækker: småord samles, hvert nøgleord får sin egen række
  const rows: { key?: Word; small?: (Word & { it: boolean })[] }[] = [];
  for (const w of c.words) {
    if (w.key) rows.push({ key: w });
    else {
      const last = rows[rows.length - 1];
      if (last && last.small) last.small.push(w);
      else rows.push({ small: [w] });
    }
  }
  const nKeys = rows.filter((r) => r.key).length;
  return (
    <div style={{ position: "absolute", left: 50, right: 50, top: c.y ?? 190, textAlign: "center", opacity: op }}>
      {rows.map((row, i) =>
        row.key ? (
          <Brand key={i} w={row.key} now={now} seed={idx * 17 + i} small={nKeys > 1} />
        ) : (
          <div key={i} style={{ lineHeight: 1.05, marginBottom: 4 }}>
            {row.small!.map((w, j) => (
              <Small key={j} w={w} now={now} />
            ))}
          </div>
        ),
      )}
    </div>
  );
};
