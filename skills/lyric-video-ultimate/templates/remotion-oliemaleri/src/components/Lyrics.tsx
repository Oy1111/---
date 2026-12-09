import React, { useMemo } from "react";
import { LINES, Word } from "../data/timing";
import { swash, paintFill } from "./paintTex";
import { clamp, backOut, easeOut } from "../paint/util";

// Nøgleord-farver: varm (cadmium/vermillion), kold (is/ultramarin), grøn (indenfor/Sprite), creme.
type Tone = { fill: [string, string]; swash: string; ink: string };
const TONES: Record<string, Tone> = {
  warm: { fill: ["#ffe08a", "#f4a52a"], swash: "#b8321f", ink: "#3a0f08" },
  cold: { fill: ["#ffffff", "#cfe3ff"], swash: "#2b3f78", ink: "#0a1230" },
  green: { fill: ["#e6ffd0", "#8fe3a0"], swash: "#1f5a45", ink: "#05201a" },
  cream: { fill: ["#fff6e4", "#efd9b0"], swash: "#121a2e", ink: "#000000" },
  red: { fill: ["#ffd7c8", "#ff7a52"], swash: "#3a1220", ink: "#1a0508" },
};
const KEYTONE: Record<string, string> = {
  "rul'": "cream", "hjørn'": "warm", længe: "warm", regnvejr: "cold", solskin: "warm", "hjern'": "red", hoved: "red", "hvor?": "red",
  forstå: "cream", udenfor: "cold", indenfor: "green", "fodlænk'": "green", outside: "warm", vejkoden: "warm", koldt: "cold", lyn: "cold",
  varmt: "warm", bror: "warm", sure: "green", tid: "cream", klokken: "cream", uret: "cream", sprite: "green", "hverdags-ur": "green",
  ejendomme: "cream", investeringer: "warm", "mal'": "red", mure: "red", tasker: "warm", glamour: "warm", bling: "warm", kagen: "red", glasur: "cream",
  ansigt: "cream", creme: "cream", to: "warm", "magisk'": "warm", ord: "warm", ti: "cream", smøger: "cream", "20-pak'": "cream", squeeze: "green",
  flyvespark: "red", maraton: "warm", ræs: "warm", tyvestart: "red", jamaica: "green", flyve: "warm", snart: "warm",
};
const ITALIC = new Set(["de'", "det'", "om", "og", "som", "i", "på", "af", "til", "at", "et", "en", "er", "for", "den", "end", "men", "hun", "vi'", "eller", "mit", "min", "ligesom", "plus", "ska'"]);
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9'?-]/g, "");

type Chunk = { words: Word[]; t0: number; t1: number; li: number };
const buildChunks = (): Chunk[] => {
  const out: Chunk[] = [];
  LINES.forEach((line, li) => {
    let cur: Word[] = [];
    const flush = () => { if (cur.length) { out.push({ words: cur, t0: cur[0].t, t1: 0, li }); cur = []; } };
    line.forEach((w, i) => {
      const smallCount = cur.filter((x) => !x.key).length;
      if (w.key && cur.some((x) => x.key)) flush();
      else if (w.key && smallCount >= 4) flush();
      cur.push(w);
      const next = line[i + 1];
      const restSmall = line.slice(i + 1).filter((x) => !x.key).length;
      if (w.key && next && !next.key && restSmall >= 2 && cur.length >= 2) flush();
      else if (!w.key && cur.length >= 5) flush();
      else if (/[,;?]$/.test(w.w) && cur.length >= 3 && next && !next.key) flush();
    });
    flush();
  });
  out.forEach((c, i) => {
    const nx = out[i + 1];
    const last = c.words[c.words.length - 1].t;
    c.t1 = nx ? Math.min(nx.t0 - 0.06, last + 1.5) : last + 1.2;
  });
  return out;
};

const ANTON = "Anton, Impact, sans-serif";
const PLAY = "Playfair, Georgia, serif";

const Small: React.FC<{ w: Word; now: number; it: boolean }> = ({ w, now, it }) => {
  const on = now >= w.t - 0.03;
  const k = clamp((now - w.t + 0.03) / 0.13);
  const pop = on ? 1 + (1 - backOut(k)) * 0.13 : 1;
  return (
    <span
      style={{
        display: "inline-block",
        margin: "0 0.15em",
        fontFamily: it ? PLAY : ANTON,
        fontStyle: it ? "italic" : "normal",
        fontWeight: it ? 700 : 400,
        textTransform: it ? "none" : "uppercase",
        fontSize: it ? 72 : 78,
        color: it ? "#f6c35a" : "#f4ead6",
        opacity: on ? 0.25 + k * 0.75 : 0.2,
        transform: `scale(${pop}) translateY(${on ? 0 : 5}px)`,
        textShadow: "0 3px 0 rgba(10,8,14,.55), 0 10px 22px rgba(0,0,0,.65)",
        lineHeight: 1.06,
      }}
    >
      {w.w}
    </span>
  );
};

/** Nøgleord som tyk maling: et penselstrøg males ind bag ordet, og bogstaverne spartles på fra venstre mod højre. */
export const Key: React.FC<{ w: Word; now: number; seed: number }> = ({ w, now, seed }) => {
  const n = norm(w.w).replace(/[,;?]$/, "");
  const tone = TONES[KEYTONE[n] ?? KEYTONE[norm(w.w)] ?? "warm"];
  const text = w.w.replace(/[,;]$/, "").toUpperCase();
  const len = text.length;
  const size = len > 12 ? 118 : len > 9 ? 140 : len > 6 ? 172 : len > 4 ? 200 : 228;
  const on = now >= w.t - 0.06;
  const k = clamp((now - w.t + 0.06) / 0.32);
  const kS = clamp((now - w.t + 0.1) / 0.26);
  const rev = easeOut(k) * 118 - 8; // maske-procent
  const revS = easeOut(kS) * 118 - 8;
  const pop = on ? 1 + (1 - backOut(clamp((now - w.t) / 0.22))) * 0.1 : 1;
  const swUrl = swash(tone.swash, seed);
  const fillUrl = paintFill(tone.fill[0], tone.fill[1], seed + 1);
  const rot = ((seed * 37) % 7) - 3;
  const mask = (p: number) => `linear-gradient(90deg, #000 ${p}%, rgba(0,0,0,.0) ${p + 6}%)`;
  return (
    <div style={{ position: "relative", display: "flex", justifyContent: "center", height: size * 1.08, transform: `rotate(${rot * 0.6}deg) scale(${pop})` }}>
      {/* ikke-sunget: svag kontur */}
      {!on && (
        <div style={{ fontFamily: ANTON, fontSize: size, lineHeight: 1.05, color: "rgba(244,234,214,.16)", letterSpacing: "0.01em" }}>{text}</div>
      )}
      {on && (
        <>
          <div
            style={{
              position: "absolute",
              left: "50%",
              top: "50%",
              width: Math.min(1060, size * len * 0.56 + 170),
              height: size * 1.02,
              transform: "translate(-50%,-46%)",
              backgroundImage: `url(${swUrl})`,
              backgroundSize: "100% 100%",
              WebkitMaskImage: mask(revS),
              maskImage: mask(revS),
              opacity: 0.94,
              filter: "drop-shadow(0 10px 18px rgba(0,0,0,.45))",
            }}
          />
          <div
            style={{
              position: "relative",
              fontFamily: ANTON,
              fontSize: size,
              lineHeight: 1.05,
              letterSpacing: "0.01em",
              backgroundImage: `url(${fillUrl})`,
              backgroundSize: "100% 100%",
              WebkitBackgroundClip: "text",
              backgroundClip: "text",
              color: "transparent",
              WebkitMaskImage: mask(rev),
              maskImage: mask(rev),
              filter: `drop-shadow(-2px -2px 0 rgba(255,250,235,.55)) drop-shadow(3px 4px 0 ${tone.ink}) drop-shadow(0 8px 14px rgba(0,0,0,.5))`,
            }}
          >
            {text}
          </div>
        </>
      )}
    </div>
  );
};

export const Lyrics: React.FC<{ now: number; hide?: (t: number) => boolean }> = ({ now, hide }) => {
  const chunks = useMemo(buildChunks, []);
  if (hide && hide(now)) return null;
  let idx = -1;
  for (let i = 0; i < chunks.length; i++) if (now >= chunks[i].t0 - 0.1) idx = i;
  if (idx < 0) return null;
  const c = chunks[idx];
  if (now > c.t1 + 0.1) return null;
  const fade = clamp((now - (c.t0 - 0.1)) / 0.08) * (1 - clamp((now - c.t1) / 0.1));
  // rækker: små ord samles, nøgleord får egen række
  const rows: { key?: Word; small?: Word[] }[] = [];
  for (const w of c.words) {
    if (w.key) rows.push({ key: w });
    else {
      const last = rows[rows.length - 1];
      if (last && last.small) last.small.push(w);
      else rows.push({ small: [w] });
    }
  }
  let itUsed = false;
  return (
    <div style={{ position: "absolute", left: 40, right: 40, top: 210, textAlign: "center", opacity: fade }}>
      {rows.map((r, i) =>
        r.key ? (
          <Key key={i} w={r.key} now={now} seed={idx * 7 + i + 1} />
        ) : (
          <div key={i} style={{ lineHeight: 1.06, marginBottom: 6 }}>
            {r.small!.map((w, j) => {
              const it = !itUsed && ITALIC.has(norm(w.w).replace(/[,;?]$/, "")) && r.small!.length > 1;
              if (it) itUsed = true;
              return <Small key={j} w={w} now={now} it={it} />;
            })}
          </div>
        ),
      )}
    </div>
  );
};
