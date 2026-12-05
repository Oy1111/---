import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { CHUNKS, Chunk, Word } from "../data/timing";
import { FPS, clamp, easeOut } from "../lib";

/**
 * Tekst i toppen (som referencen): hvid Anton, kommende ord svage, nøgleord store i guld.
 * Hver linje har sin egen custom stil (magic, focus, rewind, spin, chat, glitch, heart,
 * percent, mono, ticket, receipt, route, gold).
 */

const GOLD = "linear-gradient(180deg,#ffffff 0%,#e6ebf4 40%,#a6b0c2 70%,#5c6478 100%)";
const WARM = "linear-gradient(180deg,#fff4cc 0%,#f6cf6a 45%,#c98b2a 75%,#8f5a14 100%)";
const LEAD = "linear-gradient(180deg,#9a9ea6 0%,#5a5e66 50%,#2a2c32 100%)";
const HEART = "linear-gradient(180deg,#ffe0e6 0%,#ff6b8a 50%,#b3123a 100%)";
const SHADOW = "0 6px 18px rgba(0,0,0,.85), 0 2px 3px rgba(0,0,0,.9)";

const goldText = (bg = GOLD): React.CSSProperties => ({
  backgroundImage: bg,
  WebkitBackgroundClip: "text",
  backgroundClip: "text",
  color: "transparent",
  filter: "drop-shadow(0 6px 10px rgba(0,0,0,.8))",
});

const KeyWord: React.FC<{ w: Word; t: number; style: string; size: number }> = ({ w, t, style, size }) => {
  const d = t - w.t;
  const on = d >= 0;
  const k = easeOut(d / 0.18);
  const scale = on ? 1 + (1 - k) * 0.35 : 0.92;
  const base: React.CSSProperties = {
    fontFamily: "Anton",
    fontSize: size,
    lineHeight: 1.0,
    display: "inline-block",
    margin: "0 14px",
    transform: `scale(${scale})`,
    opacity: on ? 1 : 0.22,
    textTransform: "uppercase",
    whiteSpace: "nowrap",
  };
  const txt = w.w.replace(/[,?!.]$/, "");
  if (!on) return <span style={{ ...base, color: "#f4f1ea" }}>{txt}</span>;
  switch (style) {
    case "coin": {
      // ordet snurrer som en mønt og lander
      const rot = (1 - k) * 540;
      return <span style={{ ...base, ...goldText(), transform: `perspective(900px) rotateY(${rot}deg) scale(${scale})`, filter: "drop-shadow(0 0 20px rgba(200,220,255,.55)) drop-shadow(0 6px 10px #000)" }}>{txt}</span>;
    }
    case "vs": {
      const isMig = /^mig/i.test(txt);
      const c = isMig ? "linear-gradient(180deg,#ffe0e0,#ff5a5a 55%,#8a1010)" : "linear-gradient(180deg,#e6f4ff,#6ab4ff 55%,#14408a)";
      return <span style={{ ...base, ...goldText(c), transform: `scale(${scale}) translateX(${(1 - k) * (isMig ? 120 : -120)}px)` }}>{txt}</span>;
    }
    case "plomo": {
      const lead = /^plomo/i.test(txt);
      if (!lead) {
        const sh = ((d * 220) % 300) - 60;
        return <span style={{ ...base, ...goldText(`linear-gradient(110deg,#8a93a6 ${sh - 30}%,#ffffff ${sh}%,#c8d0de ${sh + 20}%,#8a93a6 ${sh + 50}%)`), filter: "drop-shadow(0 0 22px rgba(220,235,255,.8)) drop-shadow(0 6px 8px #000)" }}>{txt}</span>;
      }
      const drop = (1 - easeOut(d / 0.22)) * -140;
      const squash = d < 0.3 ? 1 + Math.sin(Math.min(1, d / 0.3) * Math.PI) * 0.12 : 1;
      return <span style={{ ...base, ...goldText(LEAD), transform: `translateY(${drop}px) scale(${squash},${2 - squash})`, filter: "drop-shadow(0 10px 6px #000)" }}>{txt}</span>;
    }
    case "nine": {
      if (/^9/.test(txt)) {
        return <span style={{ ...base, fontSize: size * 1.6, ...goldText("linear-gradient(180deg,#ffffff,#ffe7b0 45%,#ffb347 80%,#a8601a)"), filter: "drop-shadow(0 0 30px rgba(255,200,110,.8)) drop-shadow(0 6px 8px #000)" }}>{txt}</span>;
      }
      if (/^nogen/i.test(txt)) {
        return <span style={{ ...base, ...goldText(), opacity: 1 - clamp((d - 0.4) / 0.8) * 0.75 }}>{txt}</span>;
      }
      return <span style={{ ...base, ...goldText() }}>{txt}</span>;
    }
    case "cash": {
      const bounce = Math.max(0, 1 - d / 0.4) * Math.sin(d * 30) * 14;
      return <span style={{ ...base, ...goldText("linear-gradient(180deg,#f2fff4,#9ae0a8 50%,#2a7a44)"), transform: `scale(${scale}) translateY(${bounce}px)`, filter: "drop-shadow(0 0 16px rgba(140,255,170,.45)) drop-shadow(0 6px 8px #000)" }}>{txt}</span>;
    }
    case "talk":
      if (/^eksempler/i.test(txt)) {
        return (
          <span style={{ ...base }}>
            {txt.split("").map((ch, i) => {
              const k2 = Math.min(0.5, Math.max(0, d - 0.12));
              const a = (i - txt.length / 2) * 0.9;
              return <span key={i} style={{ display: "inline-block", ...goldText(), transform: `translate(${a * k2 * 50}px,${-Math.abs(a) * k2 * 20 + k2 * k2 * 60}px) rotate(${a * k2 * 22}deg)` }}>{ch}</span>;
            })}
          </span>
        );
      }
      return <span style={{ ...base, ...goldText(), transform: `scale(${scale + Math.max(0, 1 - d / 0.5) * 0.25})` }}>{txt}</span>;
    case "censor": {
      const bar = clamp((d - 0.2) / 0.15);
      const isPol = /^politi/i.test(txt);
      if (isPol) {
        const b = Math.sin(t * 16) > 0;
        return <span style={{ ...base, color: "#fff", textShadow: `0 0 26px ${b ? "#3a6cff" : "#ff2a3c"}, 0 0 60px ${b ? "#3a6cff" : "#ff2a3c"}, ${SHADOW}` }}>{txt}</span>;
      }
      return (
        <span style={{ ...base, position: "relative" }}>
          <span style={goldText()}>{txt}</span>
          <span style={{ position: "absolute", left: -10, right: -10, top: "38%", height: "34%", background: "#050507", transform: `scaleX(${bar})`, transformOrigin: "left", boxShadow: "0 4px 12px rgba(0,0,0,.6)" }} />
        </span>
      );
    }
    case "drain": {
      const isStash = /^stash/i.test(txt);
      const fall = isStash ? easeOut(clamp((d - 0.35) / 0.5)) : 0;
      return <span style={{ ...base, ...goldText(), transform: `scale(${scale * (1 - fall * 0.6)}) translateY(${fall * 90}px)`, opacity: 1 - fall * 0.85 }}>{txt}</span>;
    }
    case "siren": {
      const b = Math.sin(t * 16) > 0;
      return <span style={{ ...base, color: "#f4f6fa", textShadow: `0 0 22px ${b ? "#3a6cff" : "#ff2a3c"}, ${SHADOW}` }}>{txt}</span>;
    }
    case "chalk":
      return <span style={{ ...base, fontFamily: "Playfair", fontStyle: "italic", textTransform: "none", fontSize: size * 1.05, color: "#f4efe2", textShadow: "0 0 12px rgba(255,255,255,.35), 0 6px 10px #000", clipPath: `inset(0 ${(1 - easeOut(d / 0.5)) * 100}% 0 0)` }}>{txt}</span>;
    case "magic": {
      const sh = ((t * 160) % 300) - 100;
      return (
        <span style={{ ...base, ...goldText(`linear-gradient(110deg,#c98b2a ${sh - 30}%,#fffbe6 ${sh}%,#f6cf6a ${sh + 20}%,#c98b2a ${sh + 50}%)`), filter: "drop-shadow(0 0 18px rgba(255,210,120,.8)) drop-shadow(0 6px 8px #000)" }}>
          ✦{txt}✦
        </span>
      );
    }
    case "reach": {
      const sp = Math.max(0, 1 - d / 0.6) * 30;
      return <span style={{ ...base, ...goldText(), letterSpacing: sp }}>{txt}</span>;
    }
    case "candle": {
      const fl = 0.85 + Math.sin(t * 17) * 0.08 + Math.sin(t * 7.3) * 0.07;
      const dead = /^ud/i.test(txt) ? Math.min(1, d / 0.5) : 0;
      return (
        <span style={{ ...base, ...goldText(dead > 0.5 ? "linear-gradient(180deg,#9a9690,#5a5650)" : GOLD), filter: `drop-shadow(0 0 ${22 * fl * (1 - dead)}px rgba(255,170,80,.85)) drop-shadow(0 6px 8px #000)`, opacity: 1 - dead * 0.35 }}>
          {txt}
        </span>
      );
    }
    case "echo":
      return (
        <span style={{ ...base, position: "relative" }}>
          {[3, 2, 1].map((i) => (
            <span key={i} style={{ position: "absolute", left: 0, top: -i * 26 * Math.min(1, d * 2), color: "#cfd8f0", opacity: 0.12 * (4 - i) }}>{txt}</span>
          ))}
          <span style={{ position: "relative", ...goldText() }}>{txt}</span>
        </span>
      );
    case "stuck": {
      const ph = (t % 0.255) / 0.255;
      const jump = ph < 0.25 ? -22 : 0;
      return (
        <span style={{ ...base, position: "relative", transform: `scale(${scale}) translateX(${jump}px)` }}>
          <span style={{ position: "absolute", left: 18, top: 0, color: "#ff6a5a", opacity: ph < 0.25 ? 0.6 : 0 }}>{txt}</span>
          <span style={{ position: "relative", ...goldText() }}>{txt}</span>
        </span>
      );
    }
    case "shatter":
      return (
        <span style={{ ...base }}>
          {txt.split("").map((ch, i) => {
            const k2 = Math.min(0.45, Math.max(0, d - 0.15));
            const a = (i - txt.length / 2) * 0.9;
            return (
              <span key={i} style={{ display: "inline-block", ...goldText(), transform: `translate(${a * k2 * 60}px,${-Math.abs(a) * k2 * 30 + k2 * k2 * 40}px) rotate(${a * k2 * 25}deg)` }}>{ch}</span>
            );
          })}
        </span>
      );
    case "smoke": {
      const sm = 1 - easeOut(d / 0.5);
      return (
        <span style={{ ...base, ...goldText(WARM), letterSpacing: sm * 40, filter: `blur(${sm * 14}px) drop-shadow(0 0 22px rgba(255,240,210,.55)) drop-shadow(0 6px 8px #000)`, transform: `scale(${scale}) translateY(${sm * 30}px)` }}>
          {txt}
        </span>
      );
    }
    case "drunk": {
      const dx = 10 + Math.sin(t * 2.1) * 8;
      return (
        <span style={{ ...base, position: "relative", transform: `scale(${scale}) rotate(${Math.sin(t * 1.3) * 5}deg)`, filter: `blur(${Math.max(0, Math.sin(t * 2.7)) * 2}px)` }}>
          <span style={{ position: "absolute", left: dx, top: dx * 0.3, ...goldText(), opacity: 0.45 }}>{txt}</span>
          <span style={{ position: "relative", ...goldText() }}>{txt}</span>
        </span>
      );
    }
    case "focus":
      return <span style={{ ...base, ...goldText(), filter: `blur(${(1 - k) * 18}px) drop-shadow(0 6px 10px #000)` }}>{txt}</span>;
    case "rewind":
      return (
        <span style={{ ...base, position: "relative" }}>
          {[3, 2, 1].map((i) => (
            <span key={i} style={{ position: "absolute", left: -i * 26 * (1 - k * 0.5), top: 0, color: "#ffc861", opacity: 0.18 * i }}>{txt}</span>
          ))}
          <span style={{ position: "relative", ...goldText() }}>{txt}</span>
        </span>
      );
    case "spin":
      return <span style={{ ...base, ...goldText(), transform: `perspective(900px) rotateY(${(1 - k) * 360 + Math.sin(t * 3) * 6}deg) scale(${scale})` }}>{txt}</span>;
    case "chat":
      return (
        <span style={{ ...base, fontFamily: "SpaceMonoB", fontSize: size * 0.62, background: "#2f7cf6", color: "#fff", borderRadius: 60, padding: "6px 40px", textTransform: "none", boxShadow: "0 10px 30px rgba(0,0,0,.6)" }}>
          {txt}
        </span>
      );
    case "glitch": {
      const j = d < 0.3 ? (Math.sin(t * 97) * 12) : 0;
      return (
        <span style={{ ...base, color: "#fff", textShadow: `${j + 6}px 0 #ff2a5c, ${-j - 6}px 0 #2ad8ff, ${SHADOW}`, transform: `scale(${scale}) translateX(${j}px)` }}>{txt}</span>
      );
    }
    case "heart":
      return <span style={{ ...base, ...goldText(HEART), filter: "drop-shadow(0 0 24px rgba(255,80,120,.7)) drop-shadow(0 6px 8px #000)" }}>{txt}</span>;
    case "mono": {
      const n = Math.floor(clamp(d / 0.45) * txt.length);
      return (
        <span style={{ ...base, fontFamily: "SpaceMonoB", fontSize: size * 0.6, color: "#ffe9a6", textShadow: SHADOW, textTransform: "uppercase" }}>
          {txt.slice(0, Math.max(1, n))}
          <span style={{ opacity: Math.floor(t * 4) % 2 ? 1 : 0 }}>▌</span>
        </span>
      );
    }
    case "ticket":
      return (
        <span style={{ ...base, color: "#c21d2a", border: "10px solid #c21d2a", padding: "0 26px", borderRadius: 16, background: "rgba(243,234,214,.95)", transform: `rotate(-6deg) scale(${on ? 1 + (1 - k) * 0.8 : 1})`, fontSize: size * 0.8 }}>
          {txt}
        </span>
      );
    case "receipt":
      return (
        <span style={{ ...base, color: "#1a1814", background: "#f7f3ea", padding: "0 30px", fontFamily: "SpaceMonoB", fontSize: size * 0.62, boxShadow: "0 12px 30px rgba(0,0,0,.6)" }}>
          {txt}
        </span>
      );
    case "route":
      return (
        <span style={{ ...base, position: "relative" }}>
          <span style={goldText()}>{txt}</span>
          <span style={{ position: "absolute", left: 0, bottom: -10, height: 10, width: `${k * 100}%`, background: "repeating-linear-gradient(90deg,#ffc861 0 26px,transparent 26px 40px)" }} />
        </span>
      );
    default:
      return <span style={{ ...base, ...goldText() }}>{txt}</span>;
  }
};

const SmallWord: React.FC<{ w: Word; t: number; style: string }> = ({ w, t, style }) => {
  const d = t - w.t;
  if (w.it) {
    const on2 = d >= 0;
    const wob = on2 ? Math.sin(t * 9) * 6 : 0;
    return <span style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 110, color: "#cfe0ff", opacity: on2 ? 1 : 0.25, textShadow: "0 0 24px rgba(150,190,255,.6), 0 6px 12px #000", display: "inline-block", transform: `rotate(${wob}deg) scale(${on2 ? 1 + Math.sin(t * 6) * 0.04 : 1})` }}>{w.w.toLowerCase()}</span>;
  }
  const on = d >= 0;
  const k = easeOut(d / 0.15);
  const font = style === "chat" || style === "mono" || style === "receipt" ? "SpaceMonoB" : "Anton";
  const blur = (style === "focus" || style === "smoke") && !on ? 6 : style === "smoke" ? Math.max(0, 1 - d / 0.3) * 8 : 0;
  return (
    <span
      style={{
        fontFamily: font,
        fontSize: font === "Anton" ? 84 : 58,
        lineHeight: 1.12,
        margin: "0 11px",
        display: "inline-block",
        color: style === "heart" && on ? "#ffe4ea" : "#f4f1ea",
        opacity: on ? 1 : 0.28,
        textShadow: SHADOW,
        textTransform: "uppercase",
        transform: style === "drunk" ? `translateY(${Math.sin(t * 2 + w.t * 7) * 8}px) rotate(${Math.sin(t * 1.6 + w.t * 5) * 4}deg)` : `translateY(${on ? (1 - k) * -10 : 0}px)`,
        filter: blur ? `blur(${blur}px)` : undefined,
      }}
    >
      {w.w}
    </span>
  );
};

const ChunkView: React.FC<{ c: Chunk; t: number }> = ({ c, t }) => {
  const fadeIn = clamp((t - (c.t0 - 0.1)) / 0.08);
  const fadeOut = clamp((c.t1 - t) / 0.12);
  // grupper: sammenhængende nøgleord på én række, øvrige ord flyder
  const rows: { key: boolean; words: Word[] }[] = [];
  for (const w of c.words) {
    const last = rows[rows.length - 1];
    if (last && last.key === w.key) last.words.push(w);
    else rows.push({ key: w.key, words: [w] });
  }
  return (
    <div style={{ position: "absolute", top: 150, left: 50, right: 50, textAlign: "center", opacity: Math.min(fadeIn, fadeOut) }}>
      {rows.map((r, i) =>
        r.key ? (
          <div key={i} style={{ margin: "4px 0 8px" }}>
            {r.words.map((w, j) => (
              <KeyWord key={j} w={w} t={t} style={c.style} size={r.words.length > 1 || w.w.length > 9 ? 150 : 196} />
            ))}
          </div>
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
  const t = useCurrentFrame() / FPS;
  const vis = CHUNKS.filter((c) => t >= c.t0 - 0.1 && t <= c.t1).slice(-1);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {/* mørk top-gradient så teksten altid kan læses */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.25) 22%,rgba(0,0,0,0) 34%)" }} />
      {vis.map((c, i) => (
        <ChunkView key={i} c={c} t={t} />
      ))}
    </AbsoluteFill>
  );
};
