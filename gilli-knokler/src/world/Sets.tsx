import React from "react";
import { random } from "remotion";
import { GROUND } from "./Building";
import { Person, Look, PPose } from "./Person";
import { clamp, easeOut, lerp } from "../lib";
import { wordTimes } from "../data/timing";

/* ---------- hjælpere ---------- */
export const T = (line: number, w: string, fb: number, i = 0) => wordTimes(line, w)[i] ?? fb;
export const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
const r = (s: string) => random(s);

export const L: Record<string, Look> = {
  hero: { skin: "#7a4e34", top: "#101014", topKind: "puffer", pants: "#121216", pantsKind: "track", shoes: "#eeeeee", hair: "cap", cap: "#0b0b0e", beard: true },
  suitA: { skin: "#d2a07a", top: "#1a1c24", topKind: "jacket", pants: "#16171d", pantsKind: "jeans", shoes: "#0a0a0a", hair: "fade", hairC: "#3a2410" },
  suitB: { skin: "#b07a56", top: "#24242c", topKind: "jacket", pants: "#16171d", pantsKind: "jeans", shoes: "#0a0a0a", hair: "fade", beard: true },
  old: { skin: "#8a5a40", top: "#4a3a2a", topKind: "jacket", pants: "#2a2a30", pantsKind: "jeans", shoes: "#2a1a10", hair: "fade", hairC: "#bdb6aa", beard: true },
  kid: { skin: "#7a4e34", top: "#2a4a8a", topKind: "hoodie", pants: "#1a1a20", pantsKind: "track", shoes: "#eeeeee", hair: "curly", hairC: "#140a04" },
  g1: { skin: "#5c3a26", top: "#141418", topKind: "hoodie", pants: "#141418", pantsKind: "track", shoes: "#c22a2a", hair: "hood" },
  g2: { skin: "#9a6a4a", top: "#6a6a70", topKind: "jacket", pants: "#2a3a5a", pantsKind: "jeans", shoes: "#111111", hair: "fade", beard: true },
  g3: { skin: "#6a4430", top: "#3a2418", topKind: "puffer", pants: "#121216", pantsKind: "track", shoes: "#eeeeee", hair: "cap", cap: "#5a1a1a" },
  br1: { skin: "#6e4532", top: "#2a2e3a", topKind: "puffer", pants: "#121216", pantsKind: "track", shoes: "#eeeeee", hair: "cap", cap: "#111111", beard: true },
  br2: { skin: "#8a5a40", top: "#5a2a1a", topKind: "puffer", pants: "#18181e", pantsKind: "track", shoes: "#111111", hair: "fade", beard: true },
  fake: { skin: "#c48c66", top: "#c9a46a", topKind: "jacket", pants: "#2a3a5a", pantsKind: "jeans", shoes: "#eeeeee", hair: "curly", hairC: "#2a1608" },
  riv1: { skin: "#5a3a28", top: "#3a4a3a", topKind: "jacket", pants: "#18181e", pantsKind: "track", shoes: "#222222", hair: "cap", cap: "#0d0d12" },
  riv2: { skin: "#d2a07a", top: "#2a3a5a", topKind: "hoodie", pants: "#3a3a40", pantsKind: "jeans", shoes: "#eeeeee", hair: "hood" },
  riv3: { skin: "#4a3022", top: "#0e0e12", topKind: "puffer", pants: "#121216", pantsKind: "jeans", shoes: "#0a0a0a", hair: "fade", beard: true },
};

/** Guldkæde + glimt på helten (tegnes oven på Person, samme transform). */
export const Chain: React.FC<{ x: number; y: number; s: number; flip?: boolean; glint?: number }> = ({ x, y, s, flip, glint = 0 }) => (
  <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>
    <path d="M-17,-196 Q0,-168 17,-196" fill="none" stroke="#e8b84a" strokeWidth={2.6} />
    <path d="M-17,-196 Q0,-168 17,-196" fill="none" stroke="#fff2b0" strokeWidth={0.9} strokeDasharray="2 3" />
    <circle cx={0} cy={-176} r={3.4} fill="#f6cf6a" />
    {glint > 0 && <Star x={2} y={-178} r={14 * glint} />}
  </g>
);

export const Star: React.FC<{ x: number; y: number; r: number; c?: string }> = ({ x, y, r: R, c = "#fff8e0" }) => (
  <g transform={`translate(${x},${y})`}>
    <circle r={R * 1.6} fill="url(#rWhite)" opacity={0.7} />
    <path d={`M0,${-R} L${R * 0.14},${-R * 0.14} L${R},0 L${R * 0.14},${R * 0.14} L0,${R} L${-R * 0.14},${R * 0.14} L${-R},0 L${-R * 0.14},${-R * 0.14}Z`} fill={c} />
  </g>
);

export const Hero: React.FC<{ x: number; y: number; s?: number; pose?: PPose; t: number; k?: number; flip?: boolean; rim?: string; light?: -1 | 1; glint?: number }> = ({ x, y, s = 1.2, pose = "stand", t, k = 0, flip = false, rim = "#ffc27a", light = -1, glint = 0 }) => (
  <g>
    <Person id={`hero${Math.round(x)}`} x={x} y={y} s={s} pose={pose} look={L.hero} t={t} k={k} flip={flip} light={light} rim={rim} />
    <Chain x={x} y={y} s={s} flip={flip} glint={glint} />
  </g>
);

/** Pengeseddel (lokal: midt i 0,0, 160x80) */
export const Note: React.FC<{ x: number; y: number; rot?: number; s?: number; black?: boolean; op?: number; sx?: number }> = ({ x, y, rot = 0, s = 1, black = false, op = 1, sx = 1 }) => (
  <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s * sx},${s})`} opacity={op}>
    <rect x={-80} y={-40} width={160} height={80} rx={4} fill={black ? "url(#gNoteBlack)" : "url(#gNote)"} />
    <rect x={-72} y={-32} width={144} height={64} rx={3} fill="none" stroke={black ? "#c9a24a" : "#4a6a42"} strokeWidth={2} opacity={0.8} />
    <circle cx={38} cy={0} r={20} fill="none" stroke={black ? "#e8c46a" : "#4a6a42"} strokeWidth={3} opacity={0.8} />
    <text x={-50} y={12} fontFamily="Anton" fontSize={34} fill={black ? "#e8c46a" : "#3a5a32"}>500</text>
  </g>
);

/* =====================================================================
   1) POSTKASSER – "Sorte penge, fuck SU"
   ===================================================================== */
export const MAIL = { x: 300, y: 2250 };
export const Mailboxes: React.FC<{ t: number }> = ({ t }) => {
  const sorte = T(0, "sorte", 6), penge = T(0, "penge", 6.4), fuck = T(0, "fuck", 6.8), su = T(0, "su", 7.1);
  const { x, y } = MAIL;
  const bw = 56, bh = 46;
  const els: React.ReactNode[] = [];
  els.push(<rect key="bg" x={x - 20} y={y - 20} width={bw * 5 + 40} height={bh * 4 + 40} fill="#2a2c32" />);
  els.push(<rect key="bgh" x={x - 20} y={y - 20} width={bw * 5 + 40} height={6} fill="#6a6e78" />);
  for (let i = 0; i < 5; i++)
    for (let j = 0; j < 4; j++) {
      const bx = x + i * bw, by = y + j * bh;
      els.push(
        <g key={`m${i}${j}`}>
          <rect x={bx + 2} y={by + 2} width={bw - 4} height={bh - 4} fill="url(#gChrome)" />
          <rect x={bx + 2} y={by + 2} width={bw - 4} height={bh - 4} fill="#3a4050" opacity={0.55} />
          <rect x={bx + 8} y={by + 10} width={bw - 16} height={6} fill="#07080a" />
          <rect x={bx + 10} y={by + 24} width={22} height={9} fill="#e8e2d2" opacity={0.8} />
          <rect x={bx + 12} y={by + 27} width={16} height={2} fill="#333" />
          <circle cx={bx + bw - 12} cy={by + bh - 12} r={3} fill="#111" />
        </g>,
      );
    }
  // sort seddel glider ud af kasse (1,1) på "sorte", ud i luften på "penge"
  const k1 = ap(t, sorte - 0.1, 0.35), k2 = ap(t, penge, 0.5);
  const nx = x + bw * 1 + bw / 2, ny = y + bh * 1 + 13;
  els.push(
    <g key="note">
      <Note x={nx + k2 * 70} y={ny + 18 * k1 - k2 * 90} rot={-k2 * 18} s={0.36} black sx={1} op={k1} />
      {t > sorte && <Star x={nx + 20 + k2 * 70} y={ny + 6 - k2 * 90} r={18 * (1 - clamp((t - sorte) / 0.8)) + 8 * k2} c="#ffe6a0" />}
    </g>,
  );
  // SU-brev stikker ud af kasse (3,2); rives i to på "fuck"/"SU"
  const ex = x + bw * 3 + bw / 2, ey = y + bh * 2 + 13;
  const tear = ap(t, fuck + 0.05, 0.25);
  const fall = Math.max(0, t - su);
  const half = (side: 1 | -1) => {
    const dx = side * (tear * 14 + fall * 60);
    const dy = tear * 6 + fall * fall * 600;
    const rot = side * (tear * 12 + fall * 120);
    return (
      <g transform={`translate(${ex + dx},${ey + 26 + dy}) rotate(${rot})`}>
        <clipPath id={`su${side}`}>
          <path d={side < 0 ? "M-40,-30 L2,-30 L-4,-10 L4,6 L-2,30 L-40,30Z" : "M2,-30 L40,-30 L40,30 L-2,30 L4,6 L-4,-10Z"} />
        </clipPath>
        <g clipPath={`url(#su${side})`}>
          <rect x={-38} y={-26} width={76} height={52} fill="#f2ede2" />
          <path d="M-38,-26 L0,2 L38,-26" fill="none" stroke="#c9c2b2" strokeWidth={2} />
          <text x={0} y={18} textAnchor="middle" fontFamily="Anton" fontSize={22} fill="#b3123a">SU</text>
          <rect x={18} y={-22} width={14} height={14} fill="#c22" opacity={0.8} />
        </g>
      </g>
    );
  };
  els.push(<g key="su">{half(-1)}{half(1)}</g>);
  // pære over postkasserne
  els.push(<circle key="pl" cx={x + bw * 2.5} cy={y - 60} r={240} fill="url(#rCool)" opacity={0.6} />);
  els.push(<rect key="lamp" x={x + bw * 2.5 - 40} y={y - 70} width={80} height={14} rx={6} fill="#eef4ff" />);
  return <g>{els}</g>;
};

/* =====================================================================
   2) STREGER PÅ MUREN – "Gjort det længe, det' glemt nu"
   ===================================================================== */
export const Tally: React.FC<{ t: number }> = ({ t }) => {
  const gjort = T(1, "gjort", 7.6), laenge = T(1, "længe", 8.2), glemt = T(1, "glemt", 8.8);
  const N = 22;
  const fade = 1 - 0.85 * ap(t, glemt, 0.45);
  const x0 = 780, y0 = 2300;
  const els: React.ReactNode[] = [];
  for (let i = 0; i < N; i++) {
    const ti = lerp(gjort - 0.25, laenge + 0.35, i / N);
    const k = ap(t, ti, 0.08);
    if (k <= 0) continue;
    const g = Math.floor(i / 5), m = i % 5;
    const gx = x0 + (g % 3) * 62, gy = y0 + Math.floor(g / 3) * 90;
    if (m < 4) els.push(<line key={i} x1={gx + m * 11} y1={gy} x2={gx + m * 11 + 2} y2={gy + 60 * k} stroke="#efe9da" strokeWidth={5} strokeLinecap="round" opacity={0.85} />);
    else els.push(<line key={i} x1={gx - 6} y1={gy + 50} x2={gx - 6 + 52 * k} y2={gy + 50 - 42 * k} stroke="#efe9da" strokeWidth={5} strokeLinecap="round" opacity={0.85} />);
  }
  return (
    <g opacity={fade} style={{ filter: t > glemt ? `blur(${ap(t, glemt, 0.5) * 4}px)` : undefined }}>
      {els}
    </g>
  );
};

/* =====================================================================
   3) PLAKAT "INDUSTRIEN" – "Fuck industrien, at være kendt nu"
   ===================================================================== */
export const POSTER = { x: 1040, y: 2090, w: 330, h: 440 };
export const Poster: React.FC<{ t: number }> = ({ t }) => {
  const fuck = T(2, "fuck", 9.3), ind = T(2, "industrien", 9.7), kendt = T(2, "kendt", 10.5);
  const { x, y, w, h } = POSTER;
  const tear = ap(t, fuck + 0.05, 0.3);
  const flap = ap(t, ind + 0.2, 0.5);
  const starFall = Math.max(0, t - kendt);
  const spotOn = t < kendt + 0.05 ? 1 : Math.max(0, 1 - (t - kendt) * 4) * (Math.sin(t * 60) > 0 ? 1 : 0.3);
  const content = (
    <g>
      <rect x={x} y={y} width={w} height={h} fill="#14101c" />
      <rect x={x} y={y} width={w} height={h} fill="url(#rMagenta)" opacity={0.5} />
      <text x={x + w / 2} y={y + 80} textAnchor="middle" fontFamily="Anton" fontSize={52} fill="#f4f1ea" letterSpacing={4}>INDUSTRIEN</text>
      <text x={x + w / 2} y={y + 116} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={20} fill="#ffb3d6">PRÆSENTERER</text>
      <text x={x + w / 2} y={y + h - 60} textAnchor="middle" fontFamily="Anton" fontSize={58} fill="#ffd23a">BLIV KENDT</text>
      <text x={x + w / 2} y={y + h - 26} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={16} fill="#ddd">SKRIV UNDER I DAG</text>
      {/* rød løber */}
      <path d={`M${x + w * 0.42},${y + 300} L${x + w * 0.58},${y + 300} L${x + w * 0.8},${y + h - 110} L${x + w * 0.2},${y + h - 110}Z`} fill="#b3123a" />
    </g>
  );
  const star = (
    <g transform={`translate(${x + w / 2},${y + 210 + starFall * starFall * 900}) rotate(${starFall * 300})`}>
      <path d="M0,-62 L15,-20 L60,-20 L24,6 L37,50 L0,24 L-37,50 L-24,6 L-60,-20 L-15,-20Z" fill="#ffd23a" stroke="#fff3b0" strokeWidth={3} />
    </g>
  );
  return (
    <g>
      {/* spot over plakaten */}
      <polygon points={`${x + w / 2 - 20},${y - 120} ${x + w / 2 + 20},${y - 120} ${x + w + 40},${y + h} ${x - 40},${y + h}`} fill="url(#gSpot)" opacity={0.6 * spotOn} />
      <rect x={x + w / 2 - 34} y={y - 140} width={68} height={30} rx={8} fill="#1a1a20" />
      <circle cx={x + w / 2} cy={y - 112} r={18} fill="#fff6d8" opacity={spotOn} />
      {/* væg bag (bart når plakaten rives) */}
      <rect x={x} y={y} width={w} height={h} fill="#3a3832" opacity={0.6} />
      {/* nederste halvdel bliver hængende */}
      <clipPath id="pLow"><path d={`M${x},${y + h * 0.55} L${x + w * 0.3},${y + h * 0.48} L${x + w * 0.55},${y + h * 0.6} L${x + w},${y + h * 0.5} L${x + w},${y + h} L${x},${y + h}Z`} /></clipPath>
      <clipPath id="pHigh"><path d={`M${x},${y} L${x + w},${y} L${x + w},${y + h * 0.5} L${x + w * 0.55},${y + h * 0.6} L${x + w * 0.3},${y + h * 0.48} L${x},${y + h * 0.55}Z`} /></clipPath>
      <g clipPath="url(#pLow)">{content}</g>
      <g transform={`translate(${x + w},${y}) rotate(${-tear * 8 - flap * 70}) translate(${-x - w},${-y}) translate(0,${tear * 10})`}>
        <g clipPath="url(#pHigh)">{content}</g>
        {tear > 0 && <path d={`M${x},${y + h * 0.55} L${x + w * 0.3},${y + h * 0.48} L${x + w * 0.55},${y + h * 0.6} L${x + w},${y + h * 0.5}`} fill="none" stroke="#efe9da" strokeWidth={6} opacity={0.8} />}
      </g>
      {star}
    </g>
  );
};

/* =====================================================================
   4) GADESKILT – "Gør det til gaden og ghetto"
   ===================================================================== */
export const SignPost: React.FC<{ t: number; x: number }> = ({ t, x }) => {
  const gaden = T(3, "gaden", 11.6), ghetto = T(3, "ghetto", 12.3);
  const k1 = ap(t, gaden - 0.05, 0.2), k2 = ap(t, ghetto - 0.05, 0.2);
  const plate = (y: number, txt: string, k: number, accent: string) => (
    <g>
      <rect x={x + 10} y={y} width={300} height={74} rx={6} fill="#f4f1ea" />
      <rect x={x + 18} y={y + 8} width={284} height={58} rx={4} fill="none" stroke="#14161c" strokeWidth={4} />
      <text x={x + 160} y={y + 56} textAnchor="middle" fontFamily="Anton" fontSize={46} fill="#14161c" letterSpacing={4}>{txt}</text>
      <rect x={x + 10} y={y} width={300} height={74} rx={6} fill={accent} opacity={0.25 * k} />
      <circle cx={x + 160} cy={y + 37} r={260} fill="url(#rWarm)" opacity={0.6 * k} />
    </g>
  );
  return (
    <g>
      <rect x={x - 8} y={GROUND - 880} width={16} height={880 + 120} fill="#1a1e2a" />
      {plate(GROUND - 860, "GADEN", k1, "#ffb347")}
      {plate(GROUND - 770, "GHETTO", k2, "#ff6a3c")}
    </g>
  );
};

/* =====================================================================
   5) VANDPYT + spejling – "Stadig gadeplan, hvorfor sku' jeg være andet?"
   ===================================================================== */
export const PUDDLE = { x: 1900, y: GROUND + 120 };
export const heroWalk = (t: number) => {
  const a = T(4, "stadig", 13.0), b = T(4, "andet", 14.6);
  const u = clamp((t - (a - 0.6)) / (b - a + 0.9));
  return { x: lerp(1640, 2160, u), walking: u > 0 && u < 1 };
};
export const PuddleScene: React.FC<{ t: number }> = ({ t }) => {
  const andet = T(4, "andet", 14.6);
  const { x, walking } = heroWalk(t);
  const ripple = Math.max(0, t - andet);
  return (
    <g>
      <clipPath id="pud"><ellipse cx={PUDDLE.x} cy={PUDDLE.y} rx={330} ry={44} /></clipPath>
      <ellipse cx={PUDDLE.x} cy={PUDDLE.y} rx={330} ry={44} fill="#0a0e1a" opacity={0.9} />
      <g clipPath="url(#pud)">
        <rect x={PUDDLE.x - 340} y={PUDDLE.y - 50} width={680} height={100} fill="url(#gNightSky)" opacity={0.8} />
        <g transform={`translate(0,${2 * (PUDDLE.y - 46)}) scale(1,-1)`} opacity={0.7}>
          <Hero x={x} y={PUDDLE.y - 46} s={1.25} pose={walking ? "walk" : "stand"} t={t} />
        </g>
        {ripple > 0 && [0, 1, 2].map((i) => {
          const rr = (ripple - i * 0.15) * 420;
          return rr > 0 ? <ellipse key={i} cx={x + 20} cy={PUDDLE.y} rx={rr} ry={rr * 0.13} fill="none" stroke="#cfe2ff" strokeWidth={4} opacity={Math.max(0, 0.7 - ripple * 0.7)} /> : null;
        })}
      </g>
      <ellipse cx={PUDDLE.x} cy={PUDDLE.y} rx={330} ry={44} fill="none" stroke="#5a6a8a" strokeWidth={3} opacity={0.5} />
      <Hero x={x} y={PUDDLE.y - 46} s={1.25} pose={walking ? "walk" : "stand"} t={t} light={-1} />
    </g>
  );
};

/* =====================================================================
   6) POLITIBIL – "...til den dag, jeg bli'r knaldet"
   ===================================================================== */
export const policeX = (t: number) => {
  const og = T(5, "og", 15.0), kn = T(5, "knaldet", 16.4);
  return lerp(900, 3000, clamp((t - og + 0.4) / (kn - og + 1.6)));
};
export const PoliceCar: React.FC<{ t: number }> = ({ t }) => {
  const x = policeX(t);
  const blink = Math.sin(t * 28) > 0;
  const y = GROUND + 470;
  return (
    <g transform={`translate(${x},${y}) scale(1.05)`}>
      <ellipse cx={0} cy={4} rx={330} ry={22} fill="#000" opacity={0.7} />
      <path d="M-320,-40 L-318,-118 Q-310,-140 -260,-146 L-170,-152 L-90,-222 Q-70,-236 -30,-238 L110,-238 Q150,-236 176,-214 L238,-156 Q300,-150 318,-120 L326,-58 L320,-40 Z" fill="#e8ecf2" />
      <path d="M-320,-40 L-318,-118 Q-310,-140 -260,-146 L-170,-152 L-90,-222 Q-70,-236 -30,-238 L110,-238 Q150,-236 176,-214 L238,-156 Q300,-150 318,-120 L326,-58 L320,-40 Z" fill="#0a1020" opacity={0.45} />
      {/* battenburg-striber */}
      {Array.from({ length: 10 }).map((_, i) => <rect key={i} x={-310 + i * 63} y={-110} width={32} height={34} fill={i % 2 ? "#2a5ad8" : "#f2d23a"} opacity={0.85} />)}
      {Array.from({ length: 10 }).map((_, i) => <rect key={`b${i}`} x={-278 + i * 63} y={-110} width={31} height={34} fill={i % 2 ? "#f2d23a" : "#2a5ad8"} opacity={0.85} />)}
      <text x={0} y={-124} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#14284a">POLITI</text>
      <path d="M-150,-152 L-84,-214 Q-70,-224 -40,-224 L22,-224 L22,-152Z" fill="url(#gGlassCar)" />
      <path d="M36,-224 L104,-224 Q140,-222 160,-204 L210,-152 L36,-152Z" fill="url(#gGlassCar)" />
      <rect x={-70} y={-262} width={140} height={24} rx={6} fill="#1a1a22" />
      <rect x={-66} y={-258} width={64} height={16} rx={4} fill={blink ? "#3a8aff" : "#123"} />
      <rect x={2} y={-258} width={64} height={16} rx={4} fill={!blink ? "#3a8aff" : "#123"} />
      <circle cx={blink ? -34 : 34} cy={-250} r={420} fill="url(#rBlue)" opacity={0.85} />
      <path d="M300,-128 L322,-122 L324,-98 L296,-104Z" fill="#fff6d8" />
      <polygon points="320,-114 1100,-260 1100,60 320,-100" fill="url(#gHeadlight)" opacity={0.5} />
      {[-200, 200].map((wx) => (
        <g key={wx} transform={`translate(${wx},-36)`}>
          <circle r={62} fill="#07080c" />
          <circle r={36} fill="url(#gChrome)" opacity={0.85} />
          <g transform={`rotate(${x * 0.6})`}>{[0, 72, 144, 216, 288].map((a) => <rect key={a} x={-5} y={-34} width={10} height={30} fill="#3a3f4c" transform={`rotate(${a})`} />)}</g>
        </g>
      ))}
    </g>
  );
};

/* =====================================================================
   7) SORT BIL + JAKKESÆT – "De andre, de sælger deres sjæl, de' forbandet"
   ===================================================================== */
export const DEAL = { x: 2650 };
export const Deal: React.FC<{ t: number }> = ({ t }) => {
  const saelger = T(6, "sælger", 17.4), sjael = T(6, "sjæl", 17.9), forb = T(6, "forbandet", 18.3);
  const k = ap(t, saelger - 0.2, 0.35);
  const soul = Math.max(0, t - sjael);
  const red = ap(t, forb, 0.2);
  const flick = red > 0 ? (Math.sin(t * 47) > -0.3 ? 1 : 0.35) : 1;
  const x = DEAL.x;
  const shadowFig = (fx: number, flip: boolean, id: string) => (
    <g opacity={0.55 - Math.min(0.5, soul * 0.6)} transform={`translate(0,${-soul * 380})`}>
      <g transform={`translate(${fx},${GROUND - 40}) skewX(${flip ? 18 : -18}) scale(${flip ? -1.9 : 1.9},1.9)`}>
        <Person id={id} x={0} y={0} s={1} pose="shake" look={{ ...L.suitA, top: "#000", pants: "#000", skin: "#000", shoes: "#000" }} t={t} k={k} light={-1} rim="#000" />
      </g>
    </g>
  );
  return (
    <g>
      {/* lampe på muren */}
      <rect x={x - 40} y={GROUND - 760} width={80} height={24} rx={8} fill="#22242c" />
      <circle cx={x} cy={GROUND - 730} r={20} fill={red > 0 ? "#ff6a5a" : "#fff1c8"} opacity={flick} />
      <circle cx={x} cy={GROUND - 700} r={560} fill={red > 0 ? "url(#rRed)" : "url(#rWarm)"} opacity={0.65 * flick} />
      {/* skygger på muren – "sjælen" løfter sig og forsvinder */}
      {shadowFig(x - 240, false, "shA")}
      {shadowFig(x + 240, true, "shB")}
      {/* bil */}
      <g transform={`translate(${x + 40},${GROUND + 300}) scale(1.0)`}>
        <ellipse cx={0} cy={4} rx={340} ry={24} fill="#000" opacity={0.7} />
        <path d="M-330,-40 L-328,-110 Q-320,-138 -270,-146 L-160,-156 L-80,-214 Q-60,-226 -20,-228 L120,-228 Q160,-224 186,-204 L250,-156 Q314,-150 330,-118 L336,-58 L330,-40 Z" fill="url(#gCarBlack)" />
        <path d="M-322,-120 L326,-120" stroke="#8a92a8" strokeWidth={3} opacity={0.5} />
        <path d="M-140,-156 L-76,-206 Q-60,-216 -30,-216 L28,-216 L28,-156Z" fill="#0a0c14" />
        <path d="M42,-216 L112,-216 Q146,-214 166,-198 L214,-156 L42,-156Z" fill="#0a0c14" />
        <path d="M-120,-160 L-70,-200" stroke="#5a6478" strokeWidth={4} opacity={0.5} />
        {[-210, 210].map((wx) => (
          <g key={wx} transform={`translate(${wx},-36)`}>
            <circle r={64} fill="#050608" />
            <circle r={42} fill="url(#gChrome)" />
            {[0, 30, 60, 90, 120, 150].map((a) => <rect key={a} x={-3} y={-40} width={6} height={80} fill="#5a5e6a" transform={`rotate(${a})`} />)}
          </g>
        ))}
        {/* kontrakt på motorhjelmen */}
        <g transform="translate(250,-160) rotate(-8)">
          <rect x={-40} y={-10} width={80} height={14} fill="#f2ede2" />
          <path d="M-30,-3 q10,-8 20,0 q10,8 20,0" stroke="#1a2a8a" strokeWidth={2} fill="none" opacity={k} />
        </g>
      </g>
      <Person id="suitA" x={x - 200} y={GROUND + 110} s={1.2} pose="shake" look={L.suitA} t={t} k={k} light={1} rim={red > 0 ? "#ff5a4a" : "#ffc27a"} />
      <Person id="suitB" x={x + 220} y={GROUND + 116} s={1.22} pose="shake" look={L.suitB} t={t + 0.3} k={k} flip light={1} rim={red > 0 ? "#ff5a4a" : "#ffc27a"} />
      {/* sjæle-glød der stiger op fra de to */}
      {soul > 0 && soul < 1.4 && [x - 200, x + 220].map((sx, i) => (
        <g key={i} opacity={Math.max(0, 0.9 - soul * 0.7)}>
          <ellipse cx={sx} cy={GROUND - 200 - soul * 500} rx={50 + soul * 30} ry={80 + soul * 40} fill="url(#rCool)" />
          <circle cx={sx} cy={GROUND - 240 - soul * 500} r={10} fill="#e8f0ff" />
        </g>
      ))}
    </g>
  );
};

/* =====================================================================
   8) KIOSK-RUDE med spejling – "Det' derfor, jeg kun holder mig til min sandhed"
   ===================================================================== */
export const KIOSK = { x: 3150, w: 560 };
export const Kiosk: React.FC<{ t: number }> = ({ t }) => {
  const sandhed = T(7, "sandhed", 20.0);
  const { x, w } = KIOSK;
  const gy = GROUND - 440;
  const sweep = (t - sandhed) / 0.6;
  return (
    <g>
      <rect x={x - 20} y={gy - 110} width={w + 40} height={100} fill="#1a1a22" />
      <text x={x + w / 2} y={gy - 40} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#ffe08a" letterSpacing={8} filter="url(#fNeon)">KIOSK 24/7</text>
      <rect x={x} y={gy} width={w} height={440} fill="#0c0f18" />
      {/* hylder bag glasset */}
      <g opacity={0.8}>
        <rect x={x} y={gy} width={w} height={440} fill="url(#gWinLit)" opacity={0.55} />
        {[0, 1, 2, 3].map((j) => (
          <g key={j}>
            <rect x={x + 20} y={gy + 70 + j * 90} width={w - 40} height={8} fill="#3a2a1a" />
            {Array.from({ length: 12 }).map((_, i) => <rect key={i} x={x + 26 + i * ((w - 50) / 12)} y={gy + 30 + j * 90} width={(w - 50) / 12 - 6} height={40} fill={["#c23a3a", "#e8c43a", "#3a7ad8", "#2aa86a", "#e86a2a"][Math.floor(r(`kk${i}${j}`) * 5)]} opacity={0.75} />)}
          </g>
        ))}
      </g>
      {/* spejling af helten i ruden */}
      <g opacity={0.45}>
        <Hero x={x + w * 0.62} y={GROUND - 10} s={1.3} pose="stand" t={t} flip light={1} rim="#cfe2ff" />
      </g>
      <rect x={x} y={gy} width={w} height={440} fill="#9ab4ff" opacity={0.08} />
      {sweep > -0.2 && sweep < 1.3 && (
        <g>
          <clipPath id="ksw"><rect x={x} y={gy} width={w} height={440} /></clipPath>
          <polygon clipPath="url(#ksw)" points={`${x + sweep * w * 1.4 - 200},${gy} ${x + sweep * w * 1.4 - 80},${gy} ${x + sweep * w * 1.4 - 280},${gy + 440} ${x + sweep * w * 1.4 - 400},${gy + 440}`} fill="#ffffff" opacity={0.45} />
        </g>
      )}
      <rect x={x} y={gy} width={w} height={440} fill="none" stroke="#2a2c34" strokeWidth={14} />
      <rect x={x + w / 2 - 6} y={gy} width={12} height={440} fill="#2a2c34" />
      <rect x={x - 40} y={GROUND - 20} width={w + 80} height={24} fill="#3a3c44" />
    </g>
  );
};

/* =====================================================================
   9) BUSSKUR – "Skud episoder, skud på din' ruder" (skud = blitz)
   ===================================================================== */
export const SHELTER = { x: 3950, w: 620 };
export const flashTimes = () => [T(8, "skud", 20.6, 0), T(8, "episoder", 21.0), T(8, "skud", 21.5, 1), T(8, "ruder", 22.1)];
export const Shelter: React.FC<{ t: number }> = ({ t }) => {
  const ruder = T(8, "ruder", 22.1);
  const { x, w } = SHELTER;
  const top = GROUND - 620;
  const crack = ap(t, ruder, 0.25);
  const cx = x + w * 0.55, cy = top + 300;
  const rays = Array.from({ length: 11 }).map((_, i) => {
    const a = (i / 11) * Math.PI * 2 + r(`cr${i}`) * 0.4;
    const len = (160 + r(`cl${i}`) * 220) * crack;
    const mx = cx + Math.cos(a) * len * 0.5 + (r(`cm${i}`) - 0.5) * 30, my = cy + Math.sin(a) * len * 0.5;
    return `M${cx},${cy} L${mx},${my} L${cx + Math.cos(a) * len},${cy + Math.sin(a) * len}`;
  });
  return (
    <g>
      <rect x={x} y={top - 30} width={w} height={34} fill="#1a1e2a" />
      <rect x={x} y={top} width={12} height={620} fill="#2a2e3a" />
      <rect x={x + w - 12} y={top} width={12} height={620} fill="#2a2e3a" />
      <rect x={x + 12} y={top + 10} width={w - 24} height={560} fill="#8ab0e0" opacity={0.14} />
      {/* reklame-lysskab */}
      <rect x={x + w - 210} y={top + 60} width={180} height={330} fill="#f4f1ea" />
      <rect x={x + w - 200} y={top + 70} width={160} height={310} fill="url(#gWinLitCool)" />
      <text x={x + w - 120} y={top + 220} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#1a2a4a">NATBUS</text>
      <text x={x + w - 120} y={top + 260} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={18} fill="#1a2a4a">5A · 02:14</text>
      <rect x={x + 40} y={GROUND - 150} width={w - 300} height={18} fill="#3a3c44" />
      <circle cx={x + w - 120} cy={top + 220} r={260} fill="url(#rCool)" opacity={0.55} />
      {/* revner */}
      {crack > 0 && (
        <g stroke="#f4f8ff" strokeWidth={3} fill="none" opacity={0.9}>
          {rays.map((d, i) => <path key={i} d={d} />)}
          {[50, 110].map((rr) => <circle key={rr} cx={cx} cy={cy} r={rr * crack} strokeDasharray="30 18" />)}
          <circle cx={cx} cy={cy} r={14} fill="#f4f8ff" />
        </g>
      )}
    </g>
  );
};
/** blitz-glimt fra venstre (paparazzi) */
export const Flashes: React.FC<{ t: number }> = ({ t }) => {
  const fl = flashTimes();
  return (
    <g>
      {fl.map((ft, i) => {
        const k = t - ft;
        if (k < 0 || k > 0.25) return null;
        const a = 1 - k / 0.25;
        const fx = SHELTER.x - 120 + i * 230, fy = GROUND - 380 + (i % 2) * 120;
        return (
          <g key={i} opacity={a}>
            <circle cx={fx} cy={fy} r={700} fill="url(#rWhite)" />
            <Star x={fx} y={fy} r={90} />
          </g>
        );
      })}
    </g>
  );
};

/* =====================================================================
   10) GUD – måne + lysstråler
   ===================================================================== */
export const MOON = { x: 4300, y: -900 };
export const GodRays: React.FC<{ t: number }> = ({ t }) => {
  const gud = T(9, "gud", 23.4);
  const k = ap(t, gud - 0.05, 0.3) * (1 - 0.6 * clamp((t - gud - 1.2) / 1.5));
  const { x, y } = MOON;
  return (
    <g>
      {k > 0 && Array.from({ length: 14 }).map((_, i) => {
        const a = (i / 14) * Math.PI * 2 + t * 0.15;
        const len = 2600 * k;
        const wd = 0.06;
        return <polygon key={i} points={`${x},${y} ${x + Math.cos(a - wd) * len},${y + Math.sin(a - wd) * len} ${x + Math.cos(a + wd) * len},${y + Math.sin(a + wd) * len}`} fill="url(#gGodRay)" opacity={0.35 * k} style={{ mixBlendMode: "screen" }} />;
      })}
      <circle cx={x} cy={y} r={900} fill="url(#rMoon)" opacity={0.6 + k * 0.4} />
      <circle cx={x} cy={y} r={150 + k * 10} fill="#f5f1e4" />
      <circle cx={x - 40} cy={y - 30} r={28} fill="#dcd6c6" opacity={0.7} />
      <circle cx={x + 50} cy={y + 40} r={20} fill="#dcd6c6" opacity={0.6} />
      <circle cx={x + 20} cy={y - 60} r={12} fill="#dcd6c6" opacity={0.6} />
      {/* skyer */}
      {[0, 1, 2].map((i) => (
        <ellipse key={i} cx={x - 500 + i * 450 + ((t * 20) % 200)} cy={y + 200 + i * 60} rx={420} ry={60} fill="#2a3460" opacity={0.6} />
      ))}
    </g>
  );
};

/* =====================================================================
   11) KUGLELAMPER i parken – "...at kugler flår hoveder"
   ===================================================================== */
export const GLOBES = [4900, 5180, 5460, 5740];
export const GlobeLamp: React.FC<{ t: number; x: number; i: number }> = ({ t, x, i }) => {
  const kugler = T(10, "kugler", 24.9), flaar = T(10, "flår", 25.3), hov = T(10, "hoveder", 25.6);
  const hy = GROUND - 560;
  const flare = ap(t, kugler + i * 0.06, 0.1) * (1 - clamp((t - kugler - 0.5) / 0.6));
  const burst = i === 2 ? Math.max(0, t - flaar) : 0;
  const dim = i === 2 && t > flaar ? 0 : 1 - 0.5 * ap(t, hov, 0.3) * (1 - clamp((t - hov - 1.2) / 0.8));
  return (
    <g>
      <rect x={x - 7} y={hy + 30} width={14} height={GROUND - hy + 10} fill="#141824" />
      <rect x={x - 18} y={GROUND + 20} width={36} height={20} fill="#141824" />
      <circle cx={x} cy={hy + 30} r={300 + flare * 300} fill="url(#rWarm)" opacity={(0.6 + flare * 0.4) * dim} />
      {burst === 0 ? (
        <g>
          <circle cx={x} cy={hy} r={44} fill="#fff3d0" opacity={0.9 * dim + flare * 0.1} />
          <circle cx={x - 14} cy={hy - 14} r={12} fill="#ffffff" opacity={0.8} />
          <circle cx={x} cy={hy} r={44} fill="none" stroke="#c9b48a" strokeWidth={2} />
        </g>
      ) : (
        <g>
          {burst < 0.5 && <circle cx={x} cy={hy} r={80 + burst * 600} fill="url(#rWhite)" opacity={1 - burst * 2} />}
          {Array.from({ length: 14 }).map((_, k) => {
            const a = (k / 14) * Math.PI * 2;
            const v = 500 + r(`gb${k}`) * 400;
            const px = x + Math.cos(a) * v * burst, py = hy + Math.sin(a) * v * burst + 1400 * burst * burst;
            return py < GROUND + 140 ? <path key={k} d={`M${px},${py} l${8 + r(`gs${k}`) * 10},${4} l-${6},${10}Z`} fill="#fff3d0" opacity={0.85} /> : null;
          })}
          <path d={`M${x - 30},${hy + 30} L${x - 22},${hy + 8} L${x - 8},${hy + 18} L${x + 6},${hy + 4} L${x + 22},${hy + 16} L${x + 30},${hy + 30}Z`} fill="#c9b48a" opacity={0.6} />
        </g>
      )}
      <rect x={x - 22} y={hy + 30} width={44} height={14} fill="#141824" />
    </g>
  );
};

/* =====================================================================
   12) HELT VENTER ved lygten + gutterne overfor – "...din' gutter forstod mig"
   ===================================================================== */
export const WAIT = { x: 6020 };
export const Waiting: React.FC<{ t: number }> = ({ t }) => {
  const forstod = T(11, "forstod", 27.4), spaendt = T(11, "spændt", 26.6);
  const nod = (o: number) => Math.max(0, Math.sin(clamp((t - forstod - o) / 0.35) * Math.PI)) * 8;
  const tap = Math.sin(t * 16) * (t > spaendt && t < forstod ? 1 : 0);
  return (
    <g>
      <Hero x={WAIT.x} y={GROUND + 120} s={1.3} pose="lean" t={t} light={-1} glint={ap(t, spaendt, 0.15) * (1 - clamp((t - spaendt - 0.5) / 0.4))} />
      <rect x={WAIT.x + 40} y={GROUND + 108 + Math.min(0, tap * 4)} width={4} height={4} fill="none" />
      {[["g1", 340, 0], ["g2", 470, 0.08], ["g3", 600, 0.16]].map(([id, dx, o], i) => (
        <g key={id as string} transform={`translate(0,${nod(o as number)})`}>
          <Person id={`gut${i}`} x={WAIT.x + (dx as number)} y={GROUND + 60} s={1.05} pose={i === 1 ? "crossed" : "stand"} look={L[id as string]} t={t + i} flip light={-1} rim="#7ab8ff" />
        </g>
      ))}
    </g>
  );
};

/* =====================================================================
   13+14) BÆNK med den ældre og den yngre + vejviser SÆLG / PLYNDRE
   ===================================================================== */
export const BENCH = { x: 6950 };
export const BenchScene: React.FC<{ t: number }> = ({ t }) => {
  const aeldre = T(12, "ældre", 28.2), saelg = T(13, "sælg", 29.4), plyndre = T(13, "plyndre", 29.9);
  const { x } = BENCH;
  const talk = t > aeldre - 0.2 && t < plyndre + 0.6;
  const s1 = ap(t, saelg - 0.05, 0.15), s2 = ap(t, plyndre - 0.05, 0.15);
  const arrow = (y: number, dir: 1 | -1, txt: string, k: number, col: string) => (
    <g>
      <path d={dir > 0 ? `M${x + 470},${y} L${x + 760},${y} L${x + 810},${y + 40} L${x + 760},${y + 80} L${x + 470},${y + 80}Z` : `M${x + 760},${y} L${x + 470},${y} L${x + 420},${y + 40} L${x + 470},${y + 80} L${x + 760},${y + 80}Z`} fill="#1a1c24" stroke={col} strokeWidth={6} opacity={0.4 + k * 0.6} />
      <text x={x + 615} y={y + 62} textAnchor="middle" fontFamily="Anton" fontSize={52} fill={k > 0 ? col : "#555"} letterSpacing={3}>{txt}</text>
      <circle cx={x + 615} cy={y + 40} r={300} fill={col === "#ff4a4a" ? "url(#rRed)" : "url(#rWarm)"} opacity={0.55 * k} />
    </g>
  );
  return (
    <g>
      {/* vejviser */}
      <rect x={x + 606} y={GROUND - 900} width={18} height={1000} fill="#1a1e2a" />
      {arrow(GROUND - 880, -1, "SÆLG", s1, "#ffb347")}
      {arrow(GROUND - 770, 1, "PLYNDRE", s2, "#ff4a4a")}
      {/* bænk */}
      <rect x={x - 260} y={GROUND - 30} width={520} height={22} rx={4} fill="url(#gWood)" />
      <rect x={x - 260} y={GROUND - 110} width={520} height={18} rx={4} fill="url(#gWood)" />
      <rect x={x - 260} y={GROUND - 80} width={520} height={18} rx={4} fill="url(#gWood)" />
      <rect x={x - 230} y={GROUND - 30} width={14} height={110} fill="#1a1c22" />
      <rect x={x + 216} y={GROUND - 30} width={14} height={110} fill="#1a1c22" />
      <Person id="old" x={x - 120} y={GROUND + 46} s={1.15} pose={talk ? "sit" : "sit"} look={L.old} t={t} light={1} rim="#ffc27a" />
      <Person id="kid" x={x + 120} y={GROUND + 46} s={0.92} pose="sit" look={L.kid} t={t} flip light={1} rim="#ffc27a" />
      {/* den ældres "snak": små lysbuer */}
      {talk && [0, 1, 2].map((i) => {
        const ph = ((t * 2.2 + i / 3) % 1);
        return <path key={i} d={`M${x - 70 + ph * 120},${GROUND - 260 - ph * 30} q20,-14 40,0`} stroke="#ffd28a" strokeWidth={5} fill="none" opacity={(1 - ph) * 0.8} />;
      })}
    </g>
  );
};

/* =====================================================================
   15) STUEVINDUE med sofa – "Sedler, der' gemt i min' hynder"
   ===================================================================== */
export const LIVING = { x: 8000, y: GROUND - 430, w: 620, h: 360 };
export const Living: React.FC<{ t: number }> = ({ t }) => {
  const sedler = T(14, "sedler", 30.6), gemt = T(14, "gemt", 31.0), hynder = T(14, "hynder", 31.6);
  const { x, y, w, h } = LIVING;
  const lift = ap(t, gemt - 0.1, 0.25) * (1 - ap(t, hynder + 0.3, 0.25));
  const peek = ap(t, sedler - 0.1, 0.3);
  return (
    <g>
      <clipPath id="liv"><rect x={x} y={y} width={w} height={h} /></clipPath>
      <g clipPath="url(#liv)">
        <rect x={x} y={y} width={w} height={h} fill="#5a3a22" />
        <rect x={x} y={y} width={w} height={h} fill="url(#gWinLit)" opacity={0.6} />
        {/* tapet + billede */}
        <rect x={x + 60} y={y + 40} width={120} height={80} fill="#2a1a10" />
        <rect x={x + 66} y={y + 46} width={108} height={68} fill="#c58a4a" opacity={0.7} />
        <circle cx={x + w - 120} cy={y + 50} r={30} fill="#fff6d8" />
        <circle cx={x + w - 120} cy={y + 60} r={200} fill="url(#rHot)" opacity={0.5} />
        {/* sofa */}
        <rect x={x + 90} y={y + 190} width={440} height={110} rx={20} fill="#6a2a2a" />
        <rect x={x + 70} y={y + 230} width={60} height={110} rx={18} fill="#5a2020" />
        <rect x={x + 490} y={y + 230} width={60} height={110} rx={18} fill="#5a2020" />
        <rect x={x + 110} y={y + 280} width={400} height={70} rx={12} fill="#7a3232" />
        {/* sedler under hynden */}
        <g opacity={peek}>
          {[0, 1, 2, 3].map((i) => <Note key={i} x={x + 230 + i * 40} y={y + 272 - lift * 20} rot={-10 + i * 7} s={0.5} />)}
          <circle cx={x + 290} cy={y + 270} r={160} fill="url(#rGreen)" opacity={0.35 + lift * 0.6} />
        </g>
        {/* hynde (løftes) */}
        <g transform={`translate(${x + 300},${y + 290}) rotate(${-lift * 24}) translate(${-x - 300},${-y - 290 - lift * 70})`}>
          <rect x={x + 210} y={y + 240} width={190} height={56} rx={16} fill="#8a3a3a" />
          <rect x={x + 210} y={y + 240} width={190} height={14} rx={7} fill="#a85050" opacity={0.7} />
        </g>
        <rect x={x + 110} y={y + 240} width={100} height={56} rx={16} fill="#8a3a3a" />
        <rect x={x + 400} y={y + 240} width={110} height={56} rx={16} fill="#8a3a3a" />
      </g>
      <rect x={x} y={y} width={w} height={h} fill="none" stroke="#1a1c22" strokeWidth={14} />
      <rect x={x + w / 2 - 5} y={y} width={10} height={h} fill="#1a1c22" />
      <rect x={x - 14} y={y + h} width={w + 28} height={16} fill="#7a7870" />
      <rect x={x - 200} y={y - 100} width={w + 400} height={h + 300} fill="url(#rWarm)" opacity={0.3} />
    </g>
  );
};

/* =====================================================================
   16+17) SKAKBORD – "Tænk dig om, før du begynder" (x2)
   ===================================================================== */
export const CHESS = { x: 8950 };
export const Chess: React.FC<{ t: number }> = ({ t }) => {
  const b1 = T(15, "begynder", 32.6), t2 = T(16, "tænk", 33.0), b2 = T(16, "begynder", 34.2);
  const { x } = CHESS;
  const ty = GROUND - 180;
  const move = ap(t, b1 - 0.1, 0.3);
  const echo = ap(t, t2 - 0.1, 0.3) * (1 - clamp((t - b2 - 0.6) / 0.4));
  const clock = Math.floor(Math.max(0, t - 30) * 1) % 60;
  const board = (op: number, dx: number) => (
    <g opacity={op} transform={`translate(${dx},0)`}>
      {/* brættet i perspektiv */}
      {Array.from({ length: 8 }).map((_, j) => Array.from({ length: 8 }).map((__, i) => {
        const z0 = j / 8, z1 = (j + 1) / 8;
        const wd = (z: number) => lerp(170, 240, z);
        const yy = (z: number) => ty - 70 + z * 70;
        const p = (ii: number, z: number) => `${x + (ii / 8 - 0.5) * 2 * wd(z)},${yy(z)}`;
        return <polygon key={`${i}${j}`} points={`${p(i, z0)} ${p(i + 1, z0)} ${p(i + 1, z1)} ${p(i, z1)}`} fill={(i + j) % 2 ? "#2a2018" : "#d8c8a8"} />;
      }))}
      {/* brikker */}
      {[[-150, 0.9, "p"], [-90, 0.9, "p"], [-30, 0.92, "k"], [50, 0.9, "q"], [120, 0.9, "p"], [-110, 0.25, "p"], [10, 0.22, "k"], [100, 0.25, "p"]].map(([px, z, kind], i) => {
        const isMove = i === 2;
        const mx = isMove ? (px as number) + move * 30 : (px as number);
        const my = ty - 70 + (z as number) * 70 - (isMove ? move * 60 * (1 - move) * 4 - move * 22 : 0);
        const dark = (z as number) < 0.5;
        const hgt = kind === "k" ? 80 : kind === "q" ? 70 : 46;
        const s = lerp(0.75, 1, z as number);
        return (
          <g key={i} transform={`translate(${x + mx},${my}) scale(${s})`}>
            <ellipse cx={0} cy={0} rx={20} ry={6} fill="#000" opacity={0.4} />
            <path d={`M-18,0 L18,0 L12,-10 L8,${-hgt + 24} Q14,${-hgt + 10} 0,${-hgt} Q-14,${-hgt + 10} -8,${-hgt + 24} L-12,-10Z`} fill={dark ? "#14141a" : "#efe6d2"} />
            {kind === "k" && <path d={`M-3,${-hgt - 4} h6 v-8 h6 v-6 h-6 v-6 h-6 v6 h-6 v6 h6Z`} fill={dark ? "#14141a" : "#efe6d2"} />}
            <path d={`M6,-6 L4,${-hgt + 22}`} stroke={dark ? "#4a4a58" : "#fff"} strokeWidth={3} opacity={0.6} />
          </g>
        );
      })}
    </g>
  );
  return (
    <g>
      {/* bord */}
      <path d={`M${x - 280},${ty} L${x + 280},${ty} L${x + 300},${ty + 30} L${x - 300},${ty + 30}Z`} fill="#6a6670" />
      <rect x={x - 300} y={ty + 30} width={600} height={20} fill="#3a3840" />
      <rect x={x - 60} y={ty + 50} width={120} height={GROUND - ty + 30} fill="#4a4850" />
      <rect x={x - 130} y={GROUND + 60} width={260} height={24} fill="#3a3840" />
      {echo > 0 && board(0.25 * echo, -70)}
      {echo > 0 && board(0.18 * echo, 70)}
      {board(1, 0)}
      {/* skakur */}
      <g transform={`translate(${x + 210},${ty - 20})`}>
        <rect x={-50} y={-60} width={100} height={60} rx={6} fill="#2a1a10" />
        <rect x={-42} y={-50} width={38} height={30} fill="#f4f1ea" />
        <rect x={4} y={-50} width={38} height={30} fill="#f4f1ea" />
        <text x={-23} y={-28} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={16} fill="#111">0:{String(59 - clock).padStart(2, "0")}</text>
        <text x={23} y={-28} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={16} fill="#111">1:30</text>
        <rect x={-30} y={-70 + (t > b2 ? 6 : 0)} width={20} height={10} fill="#c22" />
        <rect x={10} y={-70} width={20} height={10} fill="#333" />
      </g>
      <circle cx={x} cy={ty - 300} r={420} fill="url(#rWarm)" opacity={0.45} />
    </g>
  );
};

/* =====================================================================
   18) FODGÆNGERSIGNAL – "Selvom de vil stop' mig, får de aldrig lov til–"
   ===================================================================== */
export const SIGNAL = { x: 9700 };
export const Signal: React.FC<{ t: number }> = ({ t }) => {
  const stop = T(17, "stop", 35.4), aldrig = T(17, "aldrig", 35.9), lov = T(17, "lov", 36.3);
  const red = t > stop - 0.1 && t < lov;
  const green = t >= lov;
  const { x } = SIGNAL;
  const hy = GROUND - 700;
  const walkX = lerp(x - 500, x + 260, clamp((t - (aldrig - 0.6)) / 1.4));
  return (
    <g>
      <rect x={x - 9} y={hy} width={18} height={GROUND - hy + 120} fill="#1a1e2a" />
      <rect x={x - 55} y={hy - 220} width={110} height={220} rx={10} fill="#14161c" />
      <rect x={x - 45} y={hy - 210} width={90} height={95} rx={6} fill="#200808" />
      <rect x={x - 45} y={hy - 105} width={90} height={95} rx={6} fill="#082010" />
      {/* rød mand */}
      <g opacity={red ? 1 : 0.15}>
        <circle cx={x} cy={hy - 190} r={9} fill="#ff3a2a" />
        <path d={`M${x - 14},${hy - 176} L${x + 14},${hy - 176} L${x + 12},${hy - 146} L${x + 8},${hy - 122} L${x - 8},${hy - 122} L${x - 12},${hy - 146}Z`} fill="#ff3a2a" />
        {red && <circle cx={x} cy={hy - 160} r={260} fill="url(#rRed)" opacity={0.8} />}
      </g>
      <g opacity={green ? 1 : 0.15}>
        <circle cx={x + 2} cy={hy - 88} r={9} fill="#3aff7a" />
        <path d={`M${x - 6},${hy - 76} L${x + 8},${hy - 76} L${x + 18},${hy - 50} L${x + 10},${hy - 48} L${x + 4},${hy - 60} L${x + 12},${hy - 22} L${x + 2},${hy - 20} L${x - 4},${hy - 44} L${x - 14},${hy - 20} L${x - 22},${hy - 24} L${x - 8},${hy - 56}Z`} fill="#3aff7a" />
        {green && <circle cx={x} cy={hy - 60} r={300} fill="url(#rGreen)" opacity={0.7} />}
      </g>
      {/* zebrastriber */}
      {Array.from({ length: 6 }).map((_, i) => <rect key={i} x={x - 60 + i * 0} y={GROUND + 230 + i * 60} width={0} height={0} />)}
      {Array.from({ length: 7 }).map((_, i) => <path key={`z${i}`} d={`M${x - 420 + i * 130},${GROUND + 220} l90,0 l40,360 l-90,0Z`} fill="#e8e4d8" opacity={0.75} />)}
      <Hero x={walkX} y={GROUND + 140} s={1.25} pose={t > aldrig - 0.6 && t < aldrig + 0.8 ? "walk" : "stand"} t={t} light={-1} rim={red ? "#ff6a5a" : green ? "#7dffb0" : "#ffc27a"} />
    </g>
  );
};

/* =====================================================================
   19) SPOT – "At se mig som offer"
   ===================================================================== */
export const SPOT = { x: 10400 };
export const SpotHero: React.FC<{ t: number }> = ({ t }) => {
  const at = T(18, "at", 36.6), offer = T(18, "offer", 37.4);
  const on = ap(t, at - 0.15, 0.12);
  const x = SPOT.x;
  return (
    <g>
      <polygon points={`${x - 30},${GROUND - 1200} ${x + 30},${GROUND - 1200} ${x + 300},${GROUND + 140} ${x - 300},${GROUND + 140}`} fill="url(#gSpot)" opacity={0.75 * on} style={{ mixBlendMode: "screen" }} />
      <ellipse cx={x} cy={GROUND + 140} rx={300} ry={50} fill="#fff3d0" opacity={0.35 * on} />
      <Hero x={x} y={GROUND + 140} s={1.35} pose="crossed" t={t} light={1} rim="#fff3d0" glint={ap(t, offer, 0.15) * (1 - clamp((t - offer - 0.6) / 0.4))} />
    </g>
  );
};
