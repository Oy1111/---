import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { CHUNKS, Chunk, Word } from "../data/timing";
import { TL } from "../data/events";
import { FPS, clamp, easeOut, backOut } from "../lib";

/**
 * NATSEJLADS-typografi: hvide Anton-versaler, småord i Playfair italic (sølvblå),
 * nøgleord som SØLV-bogstaver i måneskin med en krusende spejling i vandet under sig.
 * Hver linje har sin egen variant (frost, vind, lydløs, offline, søvn, anker, tåge, døende, stjerneskud, spøgelse …).
 */
const CHROME = "linear-gradient(180deg,#ffffff 0%,#e9f1fb 30%,#9db4d2 50%,#f4f8fd 56%,#c3d2e6 76%,#7d95b5 100%)";
const RED = "linear-gradient(180deg,#ffd0d3 0%,#ff7a83 35%,#ff3b47 60%,#a3101c 100%)";
const ICE = "linear-gradient(180deg,#ffffff 0%,#e4f6ff 40%,#a6d8f5 70%,#6fa7cf 100%)";
const WARM = "linear-gradient(180deg,#fff4d6 0%,#ffd28a 45%,#e59a43 75%,#8a4a14 100%)";
const GHOST = "linear-gradient(180deg,#ffffff 0%,#dfe8f3 60%,#a9bbd3 100%)";
const SHADOW = "0 6px 18px rgba(0,0,0,.85), 0 2px 3px rgba(0,0,0,.9)";

// paddingTop: ringen over Å (og accenter) rager op over linjeboksen og bliver ellers skåret væk af background-clip
const clip = (bg: string): React.CSSProperties => ({
  paddingTop: "0.24em",
  marginTop: "-0.24em",
  backgroundImage: bg,
  WebkitBackgroundClip: "text",
  backgroundClip: "text",
  color: "transparent",
});

const bgFor = (style: string) => (style === "missed" || style === "offline" || style === "call" ? RED : style === "frost" ? ICE : style === "dying" ? WARM : style === "ghost" ? GHOST : CHROME);
const glowFor = (style: string) =>
  style === "missed" || style === "offline" || style === "call"
    ? "drop-shadow(0 0 22px rgba(255,59,71,.55)) drop-shadow(0 6px 10px rgba(0,0,0,.85))"
    : style === "dying"
      ? "drop-shadow(0 0 24px rgba(255,170,80,.65)) drop-shadow(0 6px 10px rgba(0,0,0,.85))"
      : "drop-shadow(0 0 20px rgba(190,215,245,.45)) drop-shadow(0 6px 10px rgba(0,0,0,.85))";

const clean = (s: string) => s.replace(/[,?!.":]+$/g, "").replace(/^"/, "");

/** spejlingen i vandet under nøgleordet */
const Reflection: React.FC<{ children: React.ReactNode; t: number; k: number }> = ({ children, t, k }) => (
  <div
    style={{
      position: "absolute",
      left: 0,
      right: 0,
      top: "88%",
      transform: `scaleY(-0.62) skewX(${Math.sin(t * 1.3) * 3}deg)`,
      transformOrigin: "50% 0%",
      opacity: 0.32 * k,
      filter: "url(#ripple) blur(1.2px)",
      WebkitMaskImage: "linear-gradient(0deg, rgba(0,0,0,0) 8%, rgba(0,0,0,.9) 100%)",
      maskImage: "linear-gradient(0deg, rgba(0,0,0,0) 8%, rgba(0,0,0,.9) 100%)",
      pointerEvents: "none",
    }}
  >
    {children}
  </div>
);

const KeyRow: React.FC<{ words: Word[]; t: number; style: string; size: number }> = ({ words, t, style, size }) => {
  const anyOn = words.some((w) => t >= w.t);
  const kRow = easeOut((t - words[0].t) / 0.3);
  const letters = (w: Word, extra: (i: number, n: number, d: number) => React.CSSProperties) => {
    const txt = clean(w.w);
    const d = t - w.t;
    return txt.split("").map((ch, i) => (
      <span key={i} style={{ display: "inline-block", ...extra(i, txt.length, d) }}>
        {ch}
      </span>
    ));
  };
  const renderWord = (w: Word, j: number, reflect = false) => {
    const d = t - w.t;
    const on = d >= 0;

    const txt = clean(w.w);
    const base: React.CSSProperties = {
      fontFamily: "Anton",
      fontSize: size,
      lineHeight: 1.0,
      display: "inline-block",
      margin: "0 0.08em",
      textTransform: "uppercase",
      whiteSpace: "nowrap",
      position: "relative",
    };
    if (!on) return <span key={j} style={{ ...base, color: "#f4f6fa", opacity: reflect ? 0 : 0.16 }}>{txt}</span>;
    const sc = 1 + (1 - backOut(clamp(d / 0.28))) * 0.28;
    let st: React.CSSProperties = { ...base, ...clip(bgFor(style)), filter: reflect ? undefined : glowFor(style), transform: `scale(${sc})` };
    let content: React.ReactNode = txt;
    switch (style) {
      case "frost": {
        const b = Math.max(0, 1 - d / 0.7) * 14;
        st = { ...st, filter: `blur(${b}px) ${reflect ? "" : glowFor(style)}` };
        break;
      }
      case "wind": {
        content = letters(w, (i, n, dd) => {
          const gust = Math.max(0, 1 - dd / 0.6);
          return { ...clip(CHROME), transform: `translate(${gust * (n - i) * 18}px,${Math.sin(t * 6 + i * 0.9) * 6}px) skewX(${-gust * 18 + Math.sin(t * 4 + i) * 3}deg)` };
        });
        st = { ...st, background: "none", color: undefined };
        break;
      }
      case "mute": {
        const s = clamp((d - 0.35) / 0.25);
        content = (
          <>
            {txt}
            {!reflect && <span style={{ position: "absolute", left: "-4%", top: "52%", height: size * 0.07, width: `${108 * s}%`, background: "#ff3b47", boxShadow: "0 0 18px rgba(255,59,71,.8)", transform: "rotate(-4deg)" }} />}
          </>
        );
        st = { ...st, opacity: 1 - s * 0.45 };
        break;
      }
      case "wave":
        content = letters(w, (i) => ({ ...clip(CHROME), transform: `translateY(${Math.sin(t * 5 - i * 0.8) * 18}px) rotate(${Math.sin(t * 5 - i * 0.8 + 1) * 5}deg)` }));
        st = { ...st, background: "none" };
        break;
      case "offline": {
        if (/offline/i.test(txt)) {
          const j2 = d < 0.5 ? Math.sin(t * 97) * 16 * (1 - d / 0.5) : 0;
          // bogstaverne mister signal ét for ét og bliver grå
          content = letters(w, (i, n, dd) => {
            const gone = clamp((dd - 0.35 - i * 0.08) / 0.15);
            return { ...clip(gone > 0.5 ? "linear-gradient(180deg,#8a93a3,#4b5262)" : RED), opacity: 1 - gone * 0.45, transform: `translateY(${gone * 6}px)` };
          });
          st = { ...st, background: "none", transform: `scale(${sc}) translateX(${j2}px)`, filter: reflect ? undefined : `drop-shadow(${j2 * 0.6 + 7}px 0 0 rgba(255,40,70,.55)) drop-shadow(${-j2 * 0.6 - 7}px 0 0 rgba(40,220,255,.45)) ${glowFor(style)}` };
        }
        break;
      }
      case "sleep": {
        const lid = 0.62 + 0.38 * Math.abs(Math.cos((t - w.t) * 1.6));
        st = { ...st, transform: `scale(${sc}) scaleY(${lid})`, filter: `blur(${(1 - lid) * 6}px) ${reflect ? "" : glowFor(style)}` };
        break;
      }
      case "current": {
        const push = Math.max(0, 1 - d / 0.5);
        st = { ...st, transform: `scale(${sc}) translateX(${push * 110}px) skewX(${push * -20 + Math.sin(t * 3) * 2}deg)`, opacity: 1 - push * 0.6 };
        break;
      }
      case "call": {
        const p = 0.5 + 0.5 * Math.sin(t * 9);
        st = { ...st, filter: reflect ? undefined : `drop-shadow(0 0 ${20 + p * 22}px rgba(255,59,71,.7)) drop-shadow(0 6px 10px rgba(0,0,0,.85))` };
        break;
      }
      case "anchor": {
        const drop = 1 - backOut(clamp(d / 0.35));
        st = { ...st, transform: `translateY(${-drop * 160}px) scale(${1 + drop * 0.15})` };
        break;
      }
      case "fog": {
        const b = Math.max(0, 1 - d / 0.9) * 22;
        st = { ...st, filter: `blur(${b + 1.2 * Math.abs(Math.sin(t * 1.1))}px) ${reflect ? "" : glowFor(style)}`, opacity: 0.4 + 0.6 * clamp(d / 0.9) };
        break;
      }
      case "dying": {
        const fl = d < 0.9 ? (Math.sin(t * 41) > 0.1 ? 1 : 0.25) : 0.55 + 0.1 * Math.sin(t * 13);
        const out = clamp((d - 0.9) / 0.6);
        st = { ...st, ...clip(out > 0.5 ? "linear-gradient(180deg,#a9a49a,#5e5a54)" : WARM), opacity: fl };
        break;
      }
      case "streak": {
        const s = clamp((d - 0.05) / 0.35);
        content = (
          <>
            {txt}
            {!reflect && s < 1 && (
              <span style={{ position: "absolute", left: `${-20 + s * 130}%`, top: "30%", width: "40%", height: 6, background: "linear-gradient(90deg,rgba(255,255,255,0),#fff)", boxShadow: "0 0 20px #fff", transform: "rotate(18deg)" }} />
            )}
          </>
        );
        break;
      }
      case "ghost": {
        const dr = Math.sin(t * 1.7) * 10;
        content = (
          <>
            {!reflect && <span style={{ position: "absolute", left: dr + 14, top: -dr * 0.5, opacity: 0.35, filter: "blur(4px)", ...clip(GHOST) }}>{txt}</span>}
            <span style={{ position: "relative" }}>{txt}</span>
          </>
        );
        st = { ...st, opacity: 0.75 + 0.15 * Math.sin(t * 2.3) };
        break;
      }
      default: {
        // glimt der løber hen over sølvet lige efter ordet lander
        if (d < 0.8 && !reflect) {
          const sh = -40 + (d / 0.8) * 180;
          st = { ...st, ...clip(`linear-gradient(105deg,rgba(255,255,255,0) ${sh - 12}%,rgba(255,255,255,.95) ${sh}%,rgba(255,255,255,0) ${sh + 12}%),${bgFor(style)}`) };
        }
      }
    }
    return (
      <span key={j} style={st}>
        {content}
      </span>
    );
  };
  return (
    <div style={{ position: "relative", margin: `${/å/i.test(words.map((w) => w.w).join("")) ? Math.round(size * 0.12) : 6}px 0 34px`, whiteSpace: "nowrap" }}>
      <div>{words.map((w, j) => renderWord(w, j))}</div>
      {anyOn && (
        <Reflection t={t} k={kRow}>
          {words.map((w, j) => renderWord(w, j, true))}
        </Reflection>
      )}
    </div>
  );
};

const SmallWord: React.FC<{ w: Word; t: number; style: string }> = ({ w, t, style }) => {
  const d = t - w.t;
  const on = d >= -0.02;
  const k = easeOut(d / 0.14);
  const it = w.it;
  const ghosty = style === "fog" || style === "ghost";
  return (
    <span
      style={{
        fontFamily: it ? "Playfair" : "Anton",
        fontStyle: it ? "italic" : "normal",
        fontSize: it ? 78 : 80,
        lineHeight: 1.12,
        margin: "0 10px",
        display: "inline-block",
        color: it ? "#aac6ea" : "#f4f6fa",
        opacity: on ? 0.25 + 0.75 * k : 0.2,
        textShadow: SHADOW,
        textTransform: it ? "none" : "uppercase",
        transform: `translateY(${on ? (1 - k) * -10 : 0}px) scale(${on ? 1 + (1 - k) * 0.1 : 1})`,
        filter: ghosty && on ? `blur(${Math.max(0, 1 - d / 0.4) * 6}px)` : undefined,
      }}
    >
      {w.w}
    </span>
  );
};

const ChunkView: React.FC<{ c: Chunk; t: number }> = ({ c, t }) => {
  const fadeIn = clamp((t - (c.t0 - 0.12)) / 0.1);
  let fadeOut = clamp((c.t1 - t) / 0.14);
  // "når jeg–": linjen slukker samtidig med telefonen
  if (c.style === "cutoff" && t >= TL.naarjeg + 0.12) fadeOut = 0;
  const rows: { key: boolean; words: Word[] }[] = [];
  for (const w of c.words) {
    const last = rows[rows.length - 1];
    if (last && last.key === w.key) last.words.push(w);
    else rows.push({ key: w.key, words: [w] });
  }
  // nøgleord-størrelse efter længde
  const sizeFor = (ws: Word[]) => {
    const n = ws.reduce((a, w) => a + clean(w.w).length, 0) + (ws.length - 1) * 0.6;
    return Math.min(196, Math.floor(940 / (0.5 * n + 0.6)));
  };
  // en hel chunk med kun ét ad-lib-ord
  if (c.style === "adlib") {
    const w = c.words[0];
    const k = easeOut((t - w.t) / 0.3);
    return (
      <div style={{ position: "absolute", top: 150, width: "100%", textAlign: "center", opacity: Math.min(fadeIn, fadeOut) }}>
        <span style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 120, color: "#cfe0f5", opacity: t >= w.t ? k : 0.18, textShadow: "0 0 30px rgba(170,200,240,.5), 0 6px 14px #000" }}>{w.w.toLowerCase()}</span>
      </div>
    );
  }
  return (
    <div style={{ position: "absolute", top: 160, left: 40, right: 40, textAlign: "center", opacity: Math.min(fadeIn, fadeOut) }}>
      {rows.map((r, i) =>
        r.key ? (
          <KeyRow key={i} words={r.words} t={t} style={c.style} size={sizeFor(r.words)} />
        ) : (
          <div key={i}>
            {r.words.map((w, j) => (
              <SmallWord key={j} w={w} t={t} style={c.style} />
            ))}
          </div>
        ),
      )}
    </div>
  );
};

export const Lyrics: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const vis = CHUNKS.filter((c) => t >= c.t0 - 0.12 && t <= c.t1).slice(-1);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <svg width={0} height={0} style={{ position: "absolute" }}>
        <filter id="ripple" x="-10%" y="-30%" width="120%" height="160%">
          <feTurbulence type="fractalNoise" baseFrequency={`0.004 ${0.06 + 0.01 * Math.sin(t * 2)}`} numOctaves={2} seed={Math.floor(frame / 2) % 50} result="n" />
          <feDisplacementMap in="SourceGraphic" in2="n" scale={26} xChannelSelector="R" yChannelSelector="G" />
        </filter>
      </svg>
      {/* mørk top-gradient så teksten altid kan læses */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(2,4,10,.62) 0%,rgba(2,4,10,.32) 22%,rgba(2,4,10,0) 36%)" }} />
      {vis.map((c, i) => (
        <ChunkView key={i} c={c} t={t} />
      ))}
    </AbsoluteFill>
  );
};
