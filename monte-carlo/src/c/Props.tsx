import React from "react";
import { AbsoluteFill, Img } from "remotion";
import { C, GOLD, foil, img, rnd } from "../lib";

/** ---------- Bordet: grønt filt + art-deco guldramme (altid til stede) ---------- */
export const Felt: React.FC<{ t: number; tone?: number }> = ({ t, tone = 0 }) => {
  // tone 0 = kasino-grøn, 1 = grå beton ("bunden")
  const g = (a: string, b: string) => (tone > 0.5 ? b : a);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse 80% 60% at 50% 55%, ${g(C.felt0, "#5b5f63")} 0%, ${g(C.felt1, "#2d3033")} 60%, ${g(C.felt2, "#111214")} 100%)` }} />
      <AbsoluteFill style={{ opacity: tone, background: "radial-gradient(ellipse 80% 60% at 50% 55%, #5b5f63 0%, #2d3033 60%, #111214 100%)" }} />
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, mixBlendMode: "overlay", opacity: 0.55 }}>
        <filter id="feltN"><feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="3" seed={3} /><feColorMatrix type="saturate" values="0" /></filter>
        <rect width={1080} height={1920} filter="url(#feltN)" />
      </svg>
      {/* lampe over bordet */}
      <AbsoluteFill style={{ background: `radial-gradient(ellipse 55% 35% at 50% ${48 + Math.sin(t * 0.7) * 2}%, rgba(255,226,160,.20), rgba(0,0,0,0) 70%)`, mixBlendMode: "screen" }} />
      <DecoFrame />
    </AbsoluteFill>
  );
};

export const DecoFrame: React.FC<{ o?: number }> = ({ o = 1 }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: o }}>
    <defs>
      <linearGradient id="dfG" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#f7dc8c" /><stop offset=".5" stopColor="#a8741f" /><stop offset="1" stopColor="#f0cd72" />
      </linearGradient>
    </defs>
    <rect x={34} y={34} width={1012} height={1852} rx={18} fill="none" stroke="url(#dfG)" strokeWidth={5} />
    <rect x={52} y={52} width={976} height={1816} rx={10} fill="none" stroke="url(#dfG)" strokeWidth={1.6} opacity={0.8} />
    {[[52, 52, 1, 1], [1028, 52, -1, 1], [52, 1868, 1, -1], [1028, 1868, -1, -1]].map(([x, y, sx, sy], i) => (
      <g key={i} transform={`translate(${x},${y}) scale(${sx},${sy})`} stroke="url(#dfG)" fill="none" strokeWidth={2}>
        {[40, 70, 100].map((r) => <path key={r} d={`M ${r} 0 A ${r} ${r} 0 0 1 0 ${r}`} />)}
        {[0, 1, 2, 3, 4].map((k) => { const a = (k / 4) * Math.PI / 2; return <line key={k} x1={0} y1={0} x2={Math.cos(a) * 100} y2={Math.sin(a) * 100} />; })}
      </g>
    ))}
  </svg>
);

/** ---------- Guldfolie-logo (rigtigt logo som maske, guld med lys-sweep) ---------- */
export const LogoFoil: React.FC<{ src: string; w: number; h: number; sweep: number; style?: React.CSSProperties; color?: string }> = ({ src, w, h, sweep, style, color }) => (
  <div style={{ width: w, height: h, filter: "drop-shadow(0 10px 14px rgba(0,0,0,.6)) drop-shadow(0 0 1px #5a3a0a)", ...style }}>
    <div style={{ width: "100%", height: "100%", background: color ?? foil(sweep), WebkitMaskImage: `url(${img(src)})`, maskImage: `url(${img(src)})`, WebkitMaskSize: "contain", maskSize: "contain", WebkitMaskRepeat: "no-repeat", maskRepeat: "no-repeat", WebkitMaskPosition: "center", maskPosition: "center" }} />
  </div>
);

/** ---------- Rapper som klistermærke-udklip (hvid kant + skygge) ---------- */
export const Cutout: React.FC<{ who: "jim" | "fouli"; h: number; style?: React.CSSProperties; gold?: number; edge?: string }> = ({ who, h, style, gold = 0, edge = "#fff" }) => {
  const src = who === "jim" ? "jim_cut.png" : "fouli_cut.png";
  const e = `drop-shadow(5px 0 0 ${edge}) drop-shadow(-5px 0 0 ${edge}) drop-shadow(0 5px 0 ${edge}) drop-shadow(0 -5px 0 ${edge})`;
  const gf = gold > 0 ? ` grayscale(${gold}) sepia(${gold}) saturate(${1 + gold * 2.2}) contrast(${1 + gold * 0.25}) brightness(${1 + gold * 0.08})` : "";
  return <Img src={img(src)} style={{ height: h, filter: `${e} drop-shadow(0 26px 30px rgba(0,0,0,.65))${gf}`, ...style }} />;
};

/** ---------- Spillekort med rapperen som konge ---------- */
export const Card: React.FC<{ who: "jim" | "fouli"; w: number; suit?: "♥" | "♠" | "♦" | "♣"; rank?: string; name?: string; flip?: number; crown?: number; style?: React.CSSProperties; sweep?: number }> = ({ who, w, suit = "♥", rank = "K", name, flip = 1, crown = 0, style, sweep = 0 }) => {
  const h = w * 1.42;
  const red = suit === "♥" || suit === "♦";
  const col = red ? C.red : "#111";
  const back = flip < 0;
  return (
    <div style={{ width: w, height: h, position: "relative", transform: `scaleX(${Math.max(0.02, Math.abs(flip))})`, filter: "drop-shadow(0 28px 30px rgba(0,0,0,.6))", ...style }}>
      {back ? (
        <div style={{ position: "absolute", inset: 0, borderRadius: w * 0.07, background: `repeating-linear-gradient(45deg,${C.redD} 0 10px,${C.red} 10px 20px)`, border: `${w * 0.035}px solid ${C.cream}` }}>
          <div style={{ position: "absolute", inset: w * 0.08, border: `3px solid ${C.gold}`, borderRadius: w * 0.04 }} />
          <div style={{ position: "absolute", width: "100%", top: "40%", textAlign: "center", fontFamily: "Cinzel900", fontSize: w * 0.16, color: C.gold }}>MC</div>
        </div>
      ) : (
        <div style={{ position: "absolute", inset: 0, borderRadius: w * 0.07, background: "linear-gradient(160deg,#fffdf4,#efe3c4)", overflow: "hidden" }}>
          <div style={{ position: "absolute", left: w * 0.12, right: w * 0.12, top: w * 0.14, bottom: w * 0.14, border: `${w * 0.012}px solid ${C.goldD}`, borderRadius: w * 0.03, background: `radial-gradient(ellipse at 50% 30%, ${red ? "#f9e1d6" : "#e4e8ee"}, ${red ? "#e9b9a6" : "#b9c2cc"})`, overflow: "hidden" }}>
            <Img src={img(who === "jim" ? "jim_cut.png" : "fouli_cut.png")} style={{ position: "absolute", left: "50%", bottom: 0, height: "96%", transform: "translateX(-50%)", filter: who === "fouli" ? "contrast(1.1) brightness(1.15)" : undefined }} />
            <div style={{ position: "absolute", inset: 0, background: foil(sweep), mixBlendMode: "soft-light", opacity: 0.5 }} />
          </div>
          {[0, 1].map((k) => (
            <div key={k} style={{ position: "absolute", left: w * 0.035, top: w * 0.03, transform: k ? `rotate(180deg)` : undefined, transformOrigin: `${w * 0.465}px ${h / 2 - w * 0.03}px`, textAlign: "center", color: col, fontFamily: "Cinzel900", lineHeight: 0.95 }}>
              <div style={{ fontSize: w * 0.13 }}>{rank}</div>
              <div style={{ fontSize: w * 0.1 }}>{suit}</div>
            </div>
          ))}
          {name && (
            <div style={{ position: "absolute", bottom: w * 0.15, left: w * 0.12, right: w * 0.12, textAlign: "center", fontFamily: "Cinzel900", fontSize: w * 0.075, letterSpacing: 2, color: C.cream, background: `linear-gradient(90deg,${C.redD},${C.red},${C.redD})`, padding: "4px 0" }}>{name}</div>
          )}
        </div>
      )}
      {crown > 0 && !back && (
        <div style={{ position: "absolute", left: "50%", top: -w * 0.3 + (1 - crown) * -400, transform: `translateX(-50%) rotate(${(1 - crown) * -30}deg)`, opacity: Math.min(1, crown * 3) }}>
          <Crown w={w * 0.55} sweep={sweep} />
        </div>
      )}
    </div>
  );
};

export const Crown: React.FC<{ w: number; sweep: number }> = ({ w, sweep }) => (
  <div style={{ width: w, height: w * 0.75, background: foil(sweep), clipPath: "polygon(0% 100%, 0% 25%, 22% 60%, 35% 10%, 50% 50%, 65% 10%, 78% 60%, 100% 25%, 100% 100%)", filter: "drop-shadow(0 8px 10px #000)", position: "relative" }}>
    {[22, 50, 78].map((x) => <div key={x} style={{ position: "absolute", left: `${x}%`, top: "72%", width: w * 0.09, height: w * 0.09, borderRadius: "50%", background: "radial-gradient(circle at 35% 35%,#ff8a9a,#c8102e 60%,#5a0010)", transform: "translate(-50%,-50%)" }} />)}
  </div>
);

/** ---------- Guldmønt med rapperens portræt præget (som singlens cover) ---------- */
export const Coin: React.FC<{ who: "jim" | "fouli"; d: number; spin?: number; sweep?: number; style?: React.CSSProperties }> = ({ who, d, spin = 0, sweep = 0, style }) => {
  const sx = Math.cos(spin);
  return (
    <div style={{ width: d, height: d, position: "relative", transform: `scaleX(${Math.max(0.04, Math.abs(sx))})`, filter: "drop-shadow(0 24px 26px rgba(0,0,0,.6))", ...style }}>
      <div style={{ position: "absolute", inset: 0, borderRadius: "50%", background: "radial-gradient(circle at 38% 30%,#fff2b8,#e3b552 35%,#a26e1c 70%,#6b440c)", boxShadow: "inset 0 0 0 6px #f6d887, inset 0 0 0 14px #8c5c16" }} />
      {Array.from({ length: 56 }).map((_, i) => {
        const a = (i / 56) * Math.PI * 2;
        return <div key={i} style={{ position: "absolute", left: d / 2 + Math.cos(a) * d * 0.44 - d * 0.012, top: d / 2 + Math.sin(a) * d * 0.44 - d * 0.012, width: d * 0.024, height: d * 0.024, borderRadius: "50%", background: "radial-gradient(circle at 35% 35%,#fff7cf,#b98422)" }} />;
      })}
      <div style={{ position: "absolute", inset: d * 0.1, borderRadius: "50%", overflow: "hidden", background: "radial-gradient(circle at 40% 30%,#f7d77d,#c08a2c 70%,#8c5c16)" }}>
        {sx > 0 ? (
          <Img src={img(who === "jim" ? "jim_cut.png" : "fouli_cut.png")} style={{ position: "absolute", left: "50%", bottom: who === "jim" ? "-8%" : "-30%", height: who === "jim" ? "105%" : "150%", transform: "translateX(-50%)", filter: "grayscale(1) sepia(1) saturate(2.6) contrast(1.45) brightness(1.05) drop-shadow(2px 3px 0 rgba(90,55,5,.8)) drop-shadow(-1px -1px 0 rgba(255,240,190,.7))", mixBlendMode: "multiply" }} />
        ) : (
          <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "Cinzel900", fontSize: d * 0.2, color: "#8c5c16", textShadow: "1px 2px 0 #fff2b8" }}>MC</div>
        )}
        <div style={{ position: "absolute", inset: 0, background: foil(sweep, 120), mixBlendMode: "overlay", opacity: 0.8 }} />
      </div>
    </div>
  );
};

/** ---------- Kasino-jeton ---------- */
export const Chip: React.FC<{ d: number; col?: string; label?: string; tilt?: number; style?: React.CSSProperties }> = ({ d, col = C.red, label = "", tilt = 1, style }) => (
  <svg width={d} height={d * tilt + d * 0.12} viewBox={`0 0 100 ${100 * tilt + 12}`} style={{ overflow: "visible", filter: "drop-shadow(0 10px 10px rgba(0,0,0,.55))", ...style }}>
    <g transform={`translate(50,${50 * tilt}) scale(1,${tilt})`}>
      {tilt < 0.95 && <ellipse cx={0} cy={12 / tilt} rx={50} ry={50} fill="#3a0510" />}
      <circle r={50} fill={col} />
      {Array.from({ length: 8 }).map((_, i) => <rect key={i} x={-7} y={-50} width={14} height={13} fill={C.cream} transform={`rotate(${i * 45})`} />)}
      <circle r={34} fill="none" stroke={C.cream} strokeWidth={2.5} strokeDasharray="5 4" />
      <circle r={29} fill={col} stroke="#00000033" />
      <text y={9} textAnchor="middle" fontFamily="Cinzel900" fontSize={label.length > 3 ? 15 : 24} fill={C.cream}>{label}</text>
    </g>
  </svg>
);

/** ---------- Pengeseddel (1000-kr-agtig, egen tegning) ---------- */
export const Bill: React.FC<{ w: number; style?: React.CSSProperties; seed?: number }> = ({ w, style, seed = 0 }) => (
  <div style={{ width: w, height: w * 0.5, borderRadius: 6, background: "linear-gradient(135deg,#d6c9a8,#b9a982 50%,#a7966c)", border: "3px solid #efe6cc", position: "relative", overflow: "hidden", boxShadow: "0 12px 18px rgba(0,0,0,.45)", ...style }}>
    <div style={{ position: "absolute", inset: 8, border: "2px solid #6d5d3c66", borderRadius: 4 }} />
    <div style={{ position: "absolute", left: 14, top: 8, fontFamily: "Cinzel900", fontSize: w * 0.15, color: "#5b4a28" }}>1000</div>
    <div style={{ position: "absolute", right: 14, bottom: 6, fontFamily: "Cinzel700", fontSize: w * 0.07, color: "#5b4a28" }}>KRONER</div>
    <div style={{ position: "absolute", right: w * 0.12, top: w * 0.08, width: w * 0.28, height: w * 0.28, borderRadius: "50%", background: "radial-gradient(circle,#efe6cc,#c8b993)", opacity: 0.7 + rnd(seed) * 0.2 }} />
  </div>
);

/** ---------- Roulettehjul (set lidt oppefra) ---------- */
const NUMS = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26];
export const Roulette: React.FC<{ d: number; rot: number; ball: number; ballR?: number; tilt?: number; label?: string; style?: React.CSSProperties }> = ({ d, rot, ball, ballR = 0.4, tilt = 0.62, label, style }) => (
  <svg width={d} height={d * tilt + 40} viewBox={`-110 ${-110 * tilt} 220 ${220 * tilt + 20}`} style={{ overflow: "visible", filter: "drop-shadow(0 30px 30px rgba(0,0,0,.6))", ...style }}>
    <defs>
      <radialGradient id="rwWood"><stop offset=".78" stopColor="#5a2c10" /><stop offset=".9" stopColor="#8a4a1c" /><stop offset="1" stopColor="#3a1a08" /></radialGradient>
      <radialGradient id="rwHub"><stop offset="0" stopColor="#fff6c8" /><stop offset=".5" stopColor="#d9a83f" /><stop offset="1" stopColor="#7a4e10" /></radialGradient>
    </defs>
    <g transform={`scale(1,${tilt})`}>
      <ellipse cx={0} cy={14 / tilt} rx={108} ry={108} fill="#1a0b03" />
      <circle r={108} fill="url(#rwWood)" />
      <circle r={86} fill="#2b1407" />
      <g transform={`rotate(${rot})`}>
        {NUMS.map((n, i) => {
          const a0 = (i / 37) * Math.PI * 2, a1 = ((i + 1) / 37) * Math.PI * 2;
          const col = n === 0 ? "#0f7a45" : NUMS.indexOf(n) % 2 ? "#c8102e" : "#141414";
          const P = (r: number, a: number) => `${Math.cos(a) * r},${Math.sin(a) * r}`;
          const am = (a0 + a1) / 2;
          return (
            <g key={i}>
              <path d={`M ${P(84, a0)} A 84 84 0 0 1 ${P(84, a1)} L ${P(58, a1)} A 58 58 0 0 0 ${P(58, a0)} Z`} fill={col} stroke="#e3b552" strokeWidth={0.7} />
              <text transform={`translate(${P(76, am)}) rotate(${(am * 180) / Math.PI + 90})`} textAnchor="middle" fontSize={7} fontFamily="Cinzel700" fill="#f6ecd2" dy={2.5}>{n}</text>
            </g>
          );
        })}
        <circle r={58} fill="#7a3a12" stroke="#e3b552" strokeWidth={1.2} />
        <circle r={44} fill="#5a2a0c" />
        {[0, 1, 2, 3].map((k) => <rect key={k} x={-2.5} y={-44} width={5} height={88} rx={2} fill="url(#rwHub)" transform={`rotate(${k * 45})`} />)}
        <circle r={14} fill="url(#rwHub)" />
      </g>
      <circle cx={Math.cos(ball) * (58 + ballR * 40)} cy={Math.sin(ball) * (58 + ballR * 40)} r={5} fill="#fbfbf6" stroke="#bbb" strokeWidth={0.5} />
    </g>
    {label && <text x={0} y={4} textAnchor="middle" fontFamily="Cinzel900" fontSize={13} fill="#fff6d6">{label}</text>}
  </svg>
);

/** ---------- Spillemaskine ---------- */
export const Slot: React.FC<{ w: number; reels: number[]; lever: number; jackpot: number; t: number; style?: React.CSSProperties }> = ({ w, reels, lever, jackpot, t, style }) => {
  const SYM = ["7", "♦", "★", "♥", "BAR", "♣"];
  const h = w * 1.25;
  return (
    <div style={{ width: w, height: h, position: "relative", ...style }}>
      <div style={{ position: "absolute", inset: 0, borderRadius: w * 0.08, background: `linear-gradient(180deg,${C.red},${C.redD})`, border: `${w * 0.02}px solid #e3b552`, boxShadow: "0 30px 40px rgba(0,0,0,.6), inset 0 0 40px rgba(0,0,0,.5)" }} />
      <div style={{ position: "absolute", top: w * 0.05, width: "100%", textAlign: "center", fontFamily: "Cinzel900", fontSize: w * 0.11, backgroundImage: GOLD, WebkitBackgroundClip: "text", color: "transparent", letterSpacing: 4 }}>JACKPOT</div>
      {/* lamper */}
      {Array.from({ length: 11 }).map((_, i) => (
        <div key={i} style={{ position: "absolute", top: w * 0.21, left: w * 0.08 + i * w * 0.084, width: w * 0.04, height: w * 0.04, borderRadius: "50%", background: (Math.floor(t * 8) + i) % 2 || jackpot > 0 ? "#fff3b0" : "#6b4a10", boxShadow: (Math.floor(t * 8) + i) % 2 || jackpot > 0 ? "0 0 14px #ffd75a" : undefined }} />
      ))}
      <div style={{ position: "absolute", left: w * 0.08, right: w * 0.08, top: w * 0.3, height: w * 0.42, background: "#fbf6e8", borderRadius: w * 0.03, border: `${w * 0.015}px solid #2a0a0a`, display: "flex", overflow: "hidden", boxShadow: "inset 0 18px 20px rgba(0,0,0,.35), inset 0 -18px 20px rgba(0,0,0,.35)" }}>
        {reels.map((r, k) => (
          <div key={k} style={{ flex: 1, position: "relative", overflow: "hidden", borderLeft: k ? "3px solid #2a0a0a" : undefined }}>
            {[-1, 0, 1].map((o) => {
              const idx = Math.floor(r) + o;
              const s = SYM[((idx % 6) + 6) % 6];
              const y = (o - (r - Math.floor(r))) * w * 0.3;
              return (
                <div key={o} style={{ position: "absolute", width: "100%", top: w * 0.06 + y, textAlign: "center", fontFamily: "Cinzel900", fontSize: s === "BAR" ? w * 0.08 : w * 0.17, color: s === "7" ? C.red : "#1a1a1a", lineHeight: 1 }}>{s}</div>
              );
            })}
          </div>
        ))}
      </div>
      {jackpot > 0 && <div style={{ position: "absolute", left: w * 0.08, right: w * 0.08, top: w * 0.3, height: w * 0.42, background: "rgba(255,230,140,.35)", mixBlendMode: "screen", opacity: (Math.floor(t * 10) % 2) * 0.6 + 0.4 }} />}
      {/* udbetaling */}
      <div style={{ position: "absolute", left: w * 0.2, right: w * 0.2, bottom: w * 0.1, height: w * 0.12, background: "#1a0505", borderRadius: w * 0.02, border: "3px solid #e3b552" }} />
      {/* håndtag */}
      <div style={{ position: "absolute", right: -w * 0.1, top: w * 0.45, width: w * 0.06, height: w * 0.3, background: "linear-gradient(90deg,#888,#eee,#888)", borderRadius: 8 }} />
      <div style={{ position: "absolute", right: -w * 0.085, top: w * 0.6 - Math.cos(lever * Math.PI) * w * 0.38 * (1 - lever * 0.15) - w * 0.38 + w * 0.0, width: w * 0.03, height: Math.abs(Math.cos(lever * Math.PI)) * w * 0.38 + 2, background: "linear-gradient(90deg,#777,#ddd,#777)", transformOrigin: "bottom" }} />
      <div style={{ position: "absolute", right: -w * 0.125, top: w * 0.6 - Math.cos(lever * Math.PI) * w * 0.38 - w * 0.06, width: w * 0.11, height: w * 0.11, borderRadius: "50%", background: "radial-gradient(circle at 35% 35%,#ff8a9a,#c8102e 60%,#5a0010)" }} />
    </div>
  );
};

/** ---------- Talebobbel ---------- */
export const Bubble: React.FC<{ text: string; w: number; style?: React.CSSProperties; dark?: boolean }> = ({ text, w, style, dark }) => (
  <div style={{ position: "absolute", width: w, padding: "18px 26px", borderRadius: 40, background: dark ? "#1c1c1e" : C.cream, color: dark ? C.cream : "#1a1a1a", fontFamily: "Cinzel700", fontSize: 40, textAlign: "center", boxShadow: "0 16px 24px rgba(0,0,0,.5)", ...style }}>
    {text}
    <div style={{ position: "absolute", left: 40, bottom: -18, width: 0, height: 0, borderLeft: "18px solid transparent", borderRight: "18px solid transparent", borderTop: `24px solid ${dark ? "#1c1c1e" : C.cream}` }} />
  </div>
);

/** ---------- Konfetti / guldglimt ---------- */
export const Sparkles: React.FC<{ t: number; n?: number; seed?: string; area?: [number, number, number, number]; o?: number }> = ({ t, n = 30, seed = "s", area = [80, 300, 1000, 1700], o = 1 }) => (
  <>
    {Array.from({ length: n }).map((_, i) => {
      const x = area[0] + rnd(seed + i) * (area[2] - area[0]);
      const y = area[1] + rnd(seed + "y" + i) * (area[3] - area[1]);
      const ph = rnd(seed + "p" + i) * 6;
      const tw = Math.max(0, Math.sin(t * 3 + ph));
      const s = 10 + rnd(seed + "s" + i) * 26;
      return (
        <svg key={i} width={s * 2} height={s * 2} viewBox="-10 -10 20 20" style={{ position: "absolute", left: x - s, top: y - s, opacity: tw * o, transform: `rotate(${t * 40 + ph * 30}deg)` }}>
          <path d="M0 -10 L1.6 -1.6 L10 0 L1.6 1.6 L0 10 L-1.6 1.6 L-10 0 L-1.6 -1.6 Z" fill="#fff6d6" />
          <circle r={2.5} fill="#fff" />
        </svg>
      );
    })}
  </>
);
