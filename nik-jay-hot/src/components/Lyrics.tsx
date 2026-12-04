import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { CHUNKS, Chunk, Word } from "../data/timing";
import { FPS, clamp, easeOut } from "../lib";
import { tempAt } from "../world/Light";

/**
 * Tekst i toppen: hvide Anton-småord (kommende ord svage), nøgleord store med varme-gradient.
 * Stilen pr. linje følger historien: temp, burn, window, volume, breeze, heart, glitter, heat, sun, echo,
 * fog, neon, shout, zoom, sway, bounce, drip, stop, thermo, hot.
 */
const GOLD = "linear-gradient(180deg,#fff6d6 0%,#ffd27a 45%,#f0902a 78%,#a8501a 100%)";
const HEAT = "linear-gradient(180deg,#fff4b0 0%,#ffb030 35%,#ff5a1a 70%,#b0100a 100%)";
const SUN = "linear-gradient(180deg,#ffe8a0 0%,#ffb040 30%,#ff6a50 55%,#c8306a 80%,#5a2a7a 100%)";
const NEON = "linear-gradient(180deg,#ffe0f0 0%,#ff6ab0 50%,#c8106a 100%)";
const SHADOW = "0 6px 18px rgba(0,0,0,.85), 0 2px 3px rgba(0,0,0,.9)";

const grad = (bg = GOLD, glow = "rgba(255,170,80,.45)"): React.CSSProperties => ({
  backgroundImage: bg,
  WebkitBackgroundClip: "text",
  backgroundClip: "text",
  color: "transparent",
  filter: `drop-shadow(0 0 16px ${glow}) drop-shadow(0 6px 10px rgba(0,0,0,.85))`,
});

const KeyWord: React.FC<{ w: Word; t: number; style: string; size: number; idx: number }> = ({ w, t, style, size, idx }) => {
  const d = t - w.t;
  const on = d >= 0;
  const k = easeOut(d / 0.16);
  const scale = on ? 1 + (1 - k) * 0.3 : 0.92;
  const base: React.CSSProperties = {
    fontFamily: "Anton",
    fontSize: size,
    lineHeight: 1.0,
    display: "inline-block",
    margin: "0 22px",
    transform: `scale(${scale})`,
    opacity: on ? 1 : 0.2,
    textTransform: "uppercase",
    whiteSpace: "nowrap",
    position: "relative",
  };
  const txt = w.w.replace(/[,?!.]$/, "");
  if (!on) return <span style={{ ...base, color: "#f4f1ea" }}>{txt}</span>;
  switch (style) {
    case "temp":
    case "thermo": {
      // ordet "fyldes" nedefra som et termometer
      const fill = clamp(d / 0.6);
      return (
        <span style={{ ...base }}>
          <span style={{ color: "rgba(255,255,255,.25)" }}>{txt}</span>
          <span style={{ position: "absolute", left: 0, top: 0, ...grad(HEAT, "rgba(255,90,30,.6)"), clipPath: `inset(${(1 - fill) * 100}% 0 0 0)` }}>{txt}</span>
        </span>
      );
    }
    case "burn": {
      const sm = Math.max(0, 1 - d / 0.5);
      return <span style={{ ...base, ...grad(HEAT, "rgba(255,120,40,.7)"), transform: `scale(${scale}) translateX(${Math.sin(t * 70) * 10 * sm}px)` }}>{txt}</span>;
    }
    case "window": {
      const dn = clamp(d / 0.5);
      return <span style={{ ...base, ...grad(), transform: `scale(${scale}) translateY(${idx === 1 ? dn * 26 : 0}px)` }}>{txt}</span>;
    }
    case "volume": {
      const p = Math.exp(-((t % 0.4878) / 0.4878) * 4);
      return <span style={{ ...base, ...grad(), transform: `scale(${scale * (1 + p * 0.06)})`, letterSpacing: idx === 1 ? 10 * p : 0 }}>{txt}</span>;
    }
    case "breeze":
      return <span style={{ ...base, ...grad(), transform: `scale(${scale}) skewX(${Math.sin(t * 3) * 6}deg) translateX(${Math.sin(t * 2.2) * 8}px)` }}>{txt}</span>;
    case "heart":
      return <span style={{ ...base, ...grad("linear-gradient(180deg,#ffe0e6 0%,#ff7a8a 50%,#c0203a 100%)", "rgba(255,90,120,.6)") }}>{txt} ♥</span>;
    case "glitter": {
      const sh = ((t * 140) % 260) - 80;
      return (
        <span style={{ ...base, ...grad(`linear-gradient(110deg,#c98b2a ${sh - 25}%,#fffdf0 ${sh}%,#ffd27a ${sh + 18}%,#c98b2a ${sh + 45}%)`, "rgba(255,230,170,.8)") }}>
          ✦{txt}✦
        </span>
      );
    }
    case "heat":
    case "hot": {
      const wob = Math.sin(t * 13 + idx) * 3;
      const extra = style === "hot" ? idx * 0.06 : 0;
      return (
        <span style={{ ...base, ...grad(HEAT, "rgba(255,70,20,.85)"), transform: `scale(${scale * (1 + extra)}) skewX(${wob}deg)`, filter: `drop-shadow(0 0 ${20 + idx * 6}px rgba(255,80,20,.9)) drop-shadow(0 6px 10px rgba(0,0,0,.85))` }}>
          {txt}
        </span>
      );
    }
    case "sun":
      return <span style={{ ...base, ...grad(SUN, "rgba(255,140,80,.6)") }}>{txt}</span>;
    case "echo":
      return (
        <span style={{ ...base }}>
          {[3, 2, 1].map((i) => (
            <span key={i} style={{ position: "absolute", left: i * 22 * Math.min(1, d * 2), top: -i * 14 * Math.min(1, d * 2), color: "#ffd0a0", opacity: 0.14 * (4 - i) }}>{txt}</span>
          ))}
          <span style={{ position: "relative", ...grad(SUN) }}>{txt}</span>
        </span>
      );
    case "fog": {
      const b = Math.min(10, d * 14);
      return <span style={{ ...base, color: "#e8eef8", filter: `blur(${b}px)`, opacity: 1 - Math.min(0.35, d * 0.4) }}>{txt}</span>;
    }
    case "neon": {
      const fl = d < 0.25 ? (Math.floor(d * 40) % 2 ? 0.3 : 1) : 1;
      return <span style={{ ...base, color: "#fff2fa", textShadow: "0 0 10px #ff4aa8, 0 0 30px #ff2a8a, 0 0 60px #c0106a", opacity: fl }}>{txt}</span>;
    }
    case "shout": {
      const j = d < 0.4 ? Math.sin(t * 80) * 8 * (1 - d / 0.4) : 0;
      return <span style={{ ...base, ...grad(NEON, "rgba(255,60,140,.7)"), transform: `scale(${scale * 1.05}) translate(${j}px,${-j * 0.5}px)` }}>{txt}</span>;
    }
    case "zoom": {
      // FREM vokser, TILBAGE skrumper
      const z = idx === 0 ? 1 + Math.min(0.25, d * 0.6) : 1 - Math.min(0.15, d * 0.4);
      return <span style={{ ...base, ...grad(NEON, "rgba(255,60,140,.6)"), transform: `scale(${scale * z})` }}>{txt}</span>;
    }
    case "sway": {
      const sx = (idx === 0 ? -1 : 1) * Math.min(1, d * 4) * 40;
      return <span style={{ ...base, ...grad(NEON, "rgba(255,60,140,.6)"), transform: `scale(${scale}) translateX(${sx}px) rotate(${sx * 0.12}deg)` }}>{txt}</span>;
    }
    case "bounce": {
      const y = (idx === 0 ? -1 : 1) * Math.min(1, d * 5) * 34;
      return <span style={{ ...base, ...grad(NEON, "rgba(255,60,140,.6)"), transform: `scale(${scale}) translateY(${y}px)` }}>{txt}</span>;
    }
    case "drip":
      return (
        <span style={{ ...base, ...grad("linear-gradient(180deg,#e8f6ff 0%,#9ad8ff 50%,#3a8ac8 100%)", "rgba(140,210,255,.6)") }}>
          {txt}
          {[0, 1, 2].map((i) => {
            const y = ((d * (60 + i * 25)) % 90) + 10;
            return <span key={i} style={{ position: "absolute", left: `${22 + i * 26}%`, top: `${80 + y}%`, width: 10, height: 16, borderRadius: "50% 50% 50% 50% / 60% 60% 40% 40%", background: "#bfe6ff", opacity: 1 - y / 100 }} />;
          })}
        </span>
      );
    case "stop": {
      const green = d > 0.12;
      return (
        <span style={{ ...base, color: "#fff", background: green ? "#12a84a" : "#d0202a", padding: "0 28px", borderRadius: 18, boxShadow: `0 0 40px ${green ? "#2aff7a" : "#ff2a2a"}`, fontSize: size * 0.85 }}>
          {txt}
        </span>
      );
    }
    default:
      return <span style={{ ...base, ...grad() }}>{txt}</span>;
  }
};

const SmallWord: React.FC<{ w: Word; t: number; style: string }> = ({ w, t, style }) => {
  const d = t - w.t;
  const on = d >= 0;
  const k = easeOut(d / 0.15);
  const fog = style === "fog" && on ? Math.min(6, d * 6) : 0;
  return (
    <span
      style={{
        fontFamily: "Anton",
        fontSize: 84,
        lineHeight: 1.12,
        margin: "0 11px",
        display: "inline-block",
        color: style === "neon" || style === "shout" ? "#ffe4f2" : "#f4f1ea",
        opacity: on ? 1 : 0.26,
        textShadow: SHADOW,
        textTransform: "uppercase",
        transform: `translateY(${on ? (1 - k) * -10 : 0}px)`,
        filter: fog ? `blur(${fog}px)` : undefined,
      }}
    >
      {w.w}
    </span>
  );
};

const ChunkView: React.FC<{ c: Chunk; t: number }> = ({ c, t }) => {
  const fadeIn = clamp((t - (c.t0 - 0.1)) / 0.08);
  const fadeOut = clamp((c.t1 - t) / 0.12);
  const rows: { key: boolean; words: Word[] }[] = [];
  for (const w of c.words) {
    const last = rows[rows.length - 1];
    if (last && last.key === w.key) last.words.push(w);
    else rows.push({ key: w.key, words: [w] });
  }
  let ki = 0;
  return (
    <div style={{ position: "absolute", top: 150, left: 40, right: 40, textAlign: "center", opacity: Math.min(fadeIn, fadeOut) }}>
      {rows.map((r, i) =>
        r.key ? (
          <div key={i} style={{ margin: "4px 0 8px" }}>
            {r.words.map((w, j) => {
              const len = r.words.reduce((s, x) => s + x.w.length, 0);
              const size = r.words.length > 2 ? 132 : len > 12 ? 128 : len > 8 ? 160 : 196;
              return <KeyWord key={j} w={w} t={t} style={c.style} size={size} idx={ki++} />;
            })}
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
  void tempAt;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,.22) 22%,rgba(0,0,0,0) 34%)" }} />
      {vis.map((c, i) => (
        <ChunkView key={i} c={c} t={t} />
      ))}
    </AbsoluteFill>
  );
};
