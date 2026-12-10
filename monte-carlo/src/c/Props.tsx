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

/** ---------- VIP-portrætkort (guldramme, navnebånd) – IKKE et spillekort ---------- */
export const Card: React.FC<{ who: "jim" | "fouli"; w: number; suit?: string; rank?: string; name?: string; flip?: number; crown?: number; style?: React.CSSProperties; sweep?: number }> = ({ who, w, name, flip = 1, crown = 0, style, sweep = 0 }) => {
  const h = w * 1.42;
  const back = flip < 0;
  return (
    <div style={{ width: w, height: h, position: "relative", transform: `scaleX(${Math.max(0.02, Math.abs(flip))})`, filter: "drop-shadow(0 28px 30px rgba(0,0,0,.6))", ...style }}>
      {back ? (
        <div style={{ position: "absolute", inset: 0, borderRadius: w * 0.05, background: "linear-gradient(160deg,#0f3d2b,#05170f)", border: `${w * 0.03}px solid #c99434` }}>
          <div style={{ position: "absolute", inset: w * 0.07, border: "2px solid #c9943499", borderRadius: w * 0.03 }} />
          <div style={{ position: "absolute", width: "100%", top: "42%", textAlign: "center", fontFamily: "Cinzel900", fontSize: w * 0.14, backgroundImage: foil(sweep), WebkitBackgroundClip: "text", color: "transparent" }}>J × F</div>
        </div>
      ) : (
        <div style={{ position: "absolute", inset: 0, borderRadius: w * 0.05, background: foil(sweep, 135), padding: w * 0.03, boxSizing: "border-box" }}>
          <div style={{ position: "absolute", inset: w * 0.03, borderRadius: w * 0.035, overflow: "hidden", background: `radial-gradient(ellipse at 50% 30%, ${who === "jim" ? "#f3dcc8" : "#dfe5ec"}, ${who === "jim" ? "#b98a6a" : "#8f9aa8"})` }}>
            <Img src={img(who === "jim" ? "jim_cut.png" : "fouli_cut.png")} style={{ position: "absolute", left: "50%", bottom: 0, height: "92%", transform: "translateX(-50%)", filter: who === "fouli" ? "contrast(1.1) brightness(1.15)" : undefined }} />
            <div style={{ position: "absolute", inset: 0, background: foil(sweep), mixBlendMode: "soft-light", opacity: 0.45 }} />
            <div style={{ position: "absolute", top: w * 0.04, width: "100%", textAlign: "center", fontFamily: "Cinzel700", fontSize: w * 0.055, letterSpacing: 6, color: "#3a2504" }}>VIP</div>
          </div>
          {name && (
            <div style={{ position: "absolute", bottom: w * 0.08, left: w * 0.08, right: w * 0.08, textAlign: "center", fontFamily: "Cinzel900", fontSize: w * 0.075, letterSpacing: 2, color: C.cream, background: "linear-gradient(90deg,#0b2a1d,#14543a,#0b2a1d)", border: "2px solid #e3b552", padding: "4px 0" }}>{name}</div>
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

/** ---------- Guldmønt set lidt fra siden (bruges i stakke) – IKKE en kasino-jeton ---------- */
export const Chip: React.FC<{ d: number; col?: string; label?: string; tilt?: number; style?: React.CSSProperties }> = ({ d, label = "", tilt = 1, style }) => (
  <svg width={d} height={d * tilt + d * 0.12} viewBox={`0 0 100 ${100 * tilt + 12}`} style={{ overflow: "visible", filter: "drop-shadow(0 10px 10px rgba(0,0,0,.55))", ...style }}>
    <defs>
      <radialGradient id="cnF" cx=".38" cy=".3"><stop offset="0" stopColor="#fff2b8" /><stop offset=".45" stopColor="#e3b552" /><stop offset="1" stopColor="#8c5c16" /></radialGradient>
    </defs>
    <g transform={`translate(50,${50 * tilt}) scale(1,${tilt})`}>
      {tilt < 0.95 && <ellipse cx={0} cy={12 / tilt} rx={50} ry={50} fill="#6b440c" />}
      {tilt < 0.95 && Array.from({ length: 24 }).map((_, i) => <line key={i} x1={Math.cos((i / 24) * Math.PI) * 50} y1={Math.sin((i / 24) * Math.PI) * 50} x2={Math.cos((i / 24) * Math.PI) * 50} y2={Math.sin((i / 24) * Math.PI) * 50 + 12 / tilt} stroke="#a8741f" strokeWidth={1.5} />)}
      <circle r={50} fill="url(#cnF)" />
      <circle r={42} fill="none" stroke="#fff2b8" strokeWidth={2} opacity={0.7} />
      <circle r={38} fill="none" stroke="#8c5c16" strokeWidth={1.5} strokeDasharray="2 3" />
      <text y={9} textAnchor="middle" fontFamily="Cinzel900" fontSize={label.length > 3 ? 15 : 26} fill="#7a4e10">{label}</text>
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

/** ---------- Guldfælg med dæk (luksusbil-hjul) – IKKE et roulettehjul ---------- */
export const Roulette: React.FC<{ d: number; rot: number; ball?: number; ballR?: number; tilt?: number; label?: string; style?: React.CSSProperties }> = ({ d, rot, label, style }) => (
  <svg width={d} height={d} viewBox="-110 -110 220 220" style={{ overflow: "visible", filter: "drop-shadow(0 30px 30px rgba(0,0,0,.6))", ...style }}>
    <defs>
      <radialGradient id="rimG" cx=".4" cy=".35"><stop offset="0" stopColor="#fff6c8" /><stop offset=".5" stopColor="#d9a83f" /><stop offset="1" stopColor="#7a4e10" /></radialGradient>
      <radialGradient id="tyreG"><stop offset=".8" stopColor="#1a1a1a" /><stop offset=".93" stopColor="#2e2e2e" /><stop offset="1" stopColor="#0a0a0a" /></radialGradient>
    </defs>
    <circle r={108} fill="url(#tyreG)" />
    {Array.from({ length: 60 }).map((_, i) => <rect key={i} x={-2} y={-108} width={4} height={9} fill="#111" transform={`rotate(${i * 6 + rot * 0.2})`} />)}
    <circle r={80} fill="#2a1a06" stroke="#c99434" strokeWidth={3} />
    <circle r={60} fill="#3a2a10" />
    {/* bremsekaliber */}
    <path d="M -70 -30 A 76 76 0 0 1 -30 -70 L -22 -54 A 58 58 0 0 0 -54 -22 Z" fill={C.red} />
    <g transform={`rotate(${rot})`}>
      {Array.from({ length: 5 }).map((_, k) => (
        <g key={k} transform={`rotate(${k * 72})`}>
          <path d="M -9 -16 L -14 -76 Q 0 -82 14 -76 L 9 -16 Z" fill="url(#rimG)" stroke="#7a4e10" strokeWidth={1} />
          <path d="M -3 -18 L -5 -72" stroke="#fff6c8" strokeWidth={2} opacity={0.7} />
        </g>
      ))}
      <circle r={78} fill="none" stroke="url(#rimG)" strokeWidth={6} />
      <circle r={20} fill="url(#rimG)" stroke="#7a4e10" />
      {Array.from({ length: 5 }).map((_, k) => <circle key={k} cx={Math.cos((k / 5) * Math.PI * 2) * 12} cy={Math.sin((k / 5) * Math.PI * 2) * 12} r={2.2} fill="#5a3a0a" />)}
    </g>
    {label && <text x={0} y={-90} textAnchor="middle" fontFamily="Cinzel900" fontSize={12} fill="#fff6d6" letterSpacing={2}>{label}</text>}
  </svg>
);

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
