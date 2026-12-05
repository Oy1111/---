import React from "react";

/**
 * Halv-realistisk figur (3/4, ansigt mod højre). Fødder i (0,0), hovedets top ved y≈-1000.
 * Arme via 2-leds IK mod et håndled-mål, gang-cyklus, siddende, hovedvending, smil, blink.
 * silhouette = mørk figur med lyskant (publikum foran vinduet).
 */
export type P = [number, number];
export type FigLook = {
  female: boolean;
  skin: string;
  hairC: string;
  hair: "long" | "short" | "bun";
  head: "cap" | "witch" | "cat" | "horns" | "none";
  top: string;
  topKind: "puffer" | "dress" | "top" | "hoodie";
  bottom: string;
  shoes: string;
  chain?: boolean;
  beard?: boolean;
  lips?: string;
  hoops?: boolean;
  accent?: string;
};
export type Hold = "phone" | "card" | "cup" | "lighter" | "point" | "shh" | "none";

export const mix = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16);
  const f = (v: number) => Math.max(0, Math.min(255, Math.round(k >= 0 ? v + (255 - v) * k : v * (1 + k))));
  return `rgb(${f((n >> 16) & 255)},${f((n >> 8) & 255)},${f(n & 255)})`;
};

const ik = (s: P, w: P, a: number, b: number, bend: 1 | -1): [P, P] => {
  const dx = w[0] - s[0], dy = w[1] - s[1];
  let d = Math.hypot(dx, dy);
  const dm = Math.min(d, a + b - 1);
  const ux = dx / (d || 1), uy = dy / (d || 1);
  const wr: P = [s[0] + ux * dm, s[1] + uy * dm];
  d = dm;
  const ca = Math.max(-1, Math.min(1, (a * a + d * d - b * b) / (2 * a * d)));
  const ang = Math.acos(ca) * bend;
  const ex = Math.cos(ang) * ux - Math.sin(ang) * uy;
  const ey = Math.sin(ang) * ux + Math.cos(ang) * uy;
  return [[s[0] + ex * a, s[1] + ey * a], wr];
};

const limb = (pts: P[], w1: number, w2: number, col: string, dark: string, light: string, L: number, key: string) => {
  const d = `M${pts.map((p) => p.join(",")).join(" L")}`;
  return (
    <g key={key} fill="none" strokeLinecap="round" strokeLinejoin="round">
      <path d={d} stroke={col} strokeWidth={w1} />
      <path d={`M${pts[1].join(",")} L${pts[2].join(",")}`} stroke={col} strokeWidth={w2} />
      <path d={d} stroke={dark} strokeWidth={w1 * 0.45} opacity={0.55} transform={`translate(${-L * w1 * 0.28},0)`} />
      <path d={d} stroke={light} strokeWidth={w1 * 0.18} opacity={0.4} transform={`translate(${L * w1 * 0.33},0)`} />
    </g>
  );
};

export const Figure: React.FC<{
  x: number;
  y: number;
  s?: number;
  flip?: boolean;
  look: FigLook;
  t: number;
  id: string;
  armF?: P; // forreste hånd (mål, lokalt)
  armB?: P; // bageste hånd
  holdF?: Hold;
  holdB?: Hold;
  walk?: number; // fase (radianer) eller undefined
  sit?: boolean;
  face?: number; // -1 (kigger bagud) .. 1 (mod højre)
  smile?: number;
  blink?: number;
  talk?: number;
  silhouette?: boolean;
  rim?: string;
  light?: 1 | -1;
  flame?: number;
  sway?: number;
  lean?: number;
  hairWhip?: number;
}> = ({ x, y, s = 0.76, flip = false, look, t, id, armF, armB, holdF = "none", holdB = "none", walk, sit = false, face = 0.6, smile = 0, blink = 0, talk = 0, silhouette = false, rim = "#ffb15c", light = 1, flame = 1, sway = 0, lean = 0, hairWhip = 0 }) => {
  const F = look.female;
  const L = flip ? -light : light;
  const shade = L > 0 ? "gShadeR" : "gShadeL";
  const sil = silhouette;
  const C = (c: string) => (sil ? "#0c0a12" : c);
  const skin = C(look.skin), dSkin = sil ? "#07060a" : mix(look.skin, -0.35), lSkin = sil ? rim : mix(look.skin, 0.22);
  const top = C(look.top), dTop = sil ? "#06050a" : mix(look.top, -0.5), lTop = sil ? rim : mix(look.top, 0.3);
  const bot = C(look.bottom), dBot = sil ? "#06050a" : mix(look.bottom, -0.5), lBot = sil ? rim : mix(look.bottom, 0.25);
  const hairC = C(look.hairC);
  const bob = walk !== undefined ? Math.abs(Math.sin(walk)) * -10 : Math.sin(t * 1.7) * 3;
  const by = bob + (sit ? 40 : 0);
  const hipY = -480 + (sit ? 40 : 0);
  // ---------- ben ----------
  const hipB: P = [30, hipY + by - (sit ? 40 : 0)], hipF: P = [-28, hipY + by - (sit ? 40 : 0)];
  let ankB: P = [40, -22], ankF: P = [-32, -22];
  const bendL: 1 | -1 = 1;
  if (walk !== undefined) {
    const sw = Math.sin(walk);
    ankF = [-36 + sw * 120, -40 - Math.max(0, Math.cos(walk)) * 40];
    ankB = [42 - sw * 120, -40 - Math.max(0, -Math.cos(walk)) * 40];
  }
  if (sit) {
    ankB = [250, -40];
    ankF = [205, -40];
  }
  const [knB] = sit ? [[230, hipY - 10] as P] : ik(hipB, ankB, 236, 226, bendL);
  const [knF] = sit ? [[190, hipY] as P] : ik(hipF, ankF, 236, 226, bendL);
  // ---------- skuldre / arme ----------
  const shF: P = F ? [-78, -782 + by] : [-100, -786 + by];
  const shB: P = F ? [70, -778 + by] : [86, -780 + by];
  const dF: P = walk !== undefined ? [-60 - Math.sin(walk) * 90, -420 + by] : [-110, -430 + by];
  const dB: P = walk !== undefined ? [90 + Math.sin(walk) * 90, -430 + by] : [110, -440 + by];
  const [elF, wrF] = ik(shF, armF ? [armF[0], armF[1] + by] : dF, 175, 165, armF ? 1 : -1);
  const [elB, wrB] = ik(shB, armB ? [armB[0], armB[1] + by] : dB, 175, 165, armB ? 1 : -1);
  // ---------- krop ----------
  const torso = F
    ? `M-82,${-788 + by} C-40,${-806 + by} 40,${-806 + by} 76,${-786 + by} C92,${-760 + by} 92,${-720 + by} 82,${-690 + by} C70,${-650 + by} 60,${-630 + by} 62,${-610 + by} C70,${-560 + by} 96,${-520 + by} 98,${hipY + by - (sit ? 40 : 0)} L-96,${hipY + by - (sit ? 40 : 0)} C-94,${-520 + by} -70,${-560 + by} -62,${-610 + by} C-62,${-640 + by} -86,${-700 + by} -88,${-740 + by} Z`
    : look.topKind === "puffer"
      ? `M-108,${-792 + by} C-50,${-818 + by} 60,${-818 + by} 110,${-790 + by} C140,${-760 + by} 142,${-640 + by} 132,${-540 + by} C126,${-490 + by} 110,${-460 + by} 90,${-450 + by} L-96,${-450 + by} C-124,${-462 + by} -136,${-500 + by} -138,${-560 + by} C-142,${-660 + by} -138,${-760 + by} -108,${-792 + by} Z`
      : `M-104,${-790 + by} C-50,${-810 + by} 56,${-810 + by} 100,${-788 + by} C118,${-760 + by} 116,${-640 + by} 100,${-540 + by} L90,${-468 + by} L-90,${-468 + by} L-108,${-560 + by} C-122,${-660 + by} -122,${-760 + by} -104,${-790 + by} Z`;
  const hp = hipY + by - (sit ? 40 : 0);
  const skirt = !(F && look.topKind === "dress") ? "" : sit
    ? `M-96,${hp - 4} L98,${hp - 4} C160,${hp - 30} 230,${hp - 30} 250,${hp + 10} C250,${hp + 50} 200,${hp + 64} 120,${hp + 60} L-100,${hp + 50} Z`
    : `M-96,${hp - 4} L98,${hp - 4} C120,${-380 + by} 140,${-320 + by} 150,${-270 + by} C60,${-250 + by} -60,${-250 + by} -150,${-270 + by} C-140,${-320 + by} -118,${-380 + by} -96,${hp - 4} Z`;
  // ---------- hoved ----------
  const hx = 6 + lean * 30, hy = -905 + by;
  const fo = face; // ansigtsretning
  const ox = hx + 14 + fo * 22;
  const headPath = `M${hx - 58},${hy - 25} C${hx - 60},${hy - 88} ${hx - 14},${hy - 98} ${hx + 10},${hy - 96} C${hx + 52},${hy - 94} ${hx + 66},${hy - 60} ${hx + 64},${hy - 14} C${hx + 63},${hy + 24} ${hx + 54},${hy + 54} ${hx + 34},${hy + 72} C${hx + 22},${hy + 82} ${hx + 6},${hy + 86} ${hx - 8},${hy + 80} C${hx - 32},${hy + 70} ${hx - 52},${hy + 40} ${hx - 58},${hy - 25} Z`;
  const eyeOpen = 1 - blink;
  const eye = (ex: number, w: number, key: string) => (
    <g key={key}>
      <path d={`M${ex - w},${hy - 8} Q${ex},${hy - 8 - 11 * eyeOpen} ${ex + w},${hy - 8} Q${ex},${hy - 8 + 7 * eyeOpen} ${ex - w},${hy - 8}Z`} fill={sil ? rim : "#efe6dc"} opacity={sil ? 0.0 : 1} />
      {eyeOpen > 0.25 && !sil && (
        <g>
          <circle cx={ex + fo * 2.5} cy={hy - 9} r={6.4} fill="#3a2214" />
          <circle cx={ex + fo * 2.5} cy={hy - 9} r={3.3} fill="#0a0604" />
          <circle cx={ex + fo * 2.5 + 2.2} cy={hy - 11.5} r={1.9} fill="#fff" />
        </g>
      )}
      <path d={`M${ex - w - 2},${hy - 7} Q${ex},${hy - 9 - 12 * eyeOpen} ${ex + w + (F ? 5 : 1)},${hy - (F ? 12 : 8)}`} stroke="#120a08" strokeWidth={F ? 3.6 : 2.4} fill="none" strokeLinecap="round" />
      {F && <path d={`M${ex + w - 2},${hy - 11} l7,-5 M${ex + w - 7},${hy - 14} l5,-6 M${ex + w - 12},${hy - 16} l3,-6`} stroke="#120a08" strokeWidth={1.8} strokeLinecap="round" opacity={eyeOpen} />}
    </g>
  );
  const mouthY = hy + 46;
  const mw = 15 + smile * 4;
  const open = talk * (0.5 + 0.5 * Math.abs(Math.sin(t * 13)));
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s}) rotate(${sway})`}>
      {/* kontaktskygge */}
      {!sit && <ellipse cx={0} cy={4} rx={150} ry={22} fill="#000" opacity={0.55} />}
      {/* hår bagpå */}
      {look.hair === "long" && (
        <g>
          <path
            d={`M${hx - 56},${hy - 50} C${hx - 90 - hairWhip * 40},${hy + 60} ${hx - 120 - hairWhip * 80},${hy + 200} ${hx - 96 - hairWhip * 110 + Math.sin(t * 1.3) * 6},${hy + 290} C${hx - 40},${hy + 300} ${hx + 20},${hy + 270} ${hx + 40},${hy + 150} C${hx + 60},${hy + 80} ${hx + 64},${hy} ${hx + 50},${hy - 60} Z`}
            fill={hairC}
          />
          {!sil &&
            [0, 1, 2, 3, 4].map((i) => (
              <path key={i} d={`M${hx - 40 + i * 14},${hy - 40} C${hx - 70 + i * 12 - hairWhip * 50},${hy + 80} ${hx - 80 + i * 18 - hairWhip * 80},${hy + 180} ${hx - 70 + i * 22 - hairWhip * 100},${hy + 270}`} stroke={mix(look.hairC, 0.25)} strokeWidth={3} fill="none" opacity={0.35} />
            ))}
        </g>
      )}
      {look.hair === "bun" && <circle cx={hx - 46} cy={hy - 84} r={34} fill={hairC} />}
      {/* bageste arm */}
      {limb([shB, elB, wrB], 60, 52, F ? (look.topKind === "dress" ? skin : dTop) : dTop, "#000", lTop, L, "aB")}
      <ellipse cx={wrB[0]} cy={wrB[1]} rx={22} ry={26} fill={dSkin} />
      {holdB !== "none" && <HeldProp kind={holdB} p={wrB} t={t} flame={flame} />}
      {/* ben */}
      {limb([hipB, knB, ankB], F ? 62 : 74, F ? 50 : 62, F ? mix(look.bottom, -0.2) : dBot, "#000", lBot, L, "lB")}
      {limb([hipF, knF, ankF], F ? 64 : 76, F ? 52 : 64, bot, dBot, lBot, L, "lF")}
      {[ankB, ankF].map((a, i) => (
        <g key={i}>
          <path d={`M${a[0] - 34},${a[1] + 6} C${a[0] - 34},${a[1] - 26} ${a[0] + 10},${a[1] - 30} ${a[0] + 22},${a[1] - 14} C${a[0] + 54},${a[1] - 10} ${a[0] + 70},${a[1] + 6} ${a[0] + 70},${a[1] + 20} L${a[0] - 36},${a[1] + 20}Z`} fill={C(look.shoes)} />
          {!F && !sil && <rect x={a[0] - 38} y={a[1] + 16} width={110} height={14} rx={6} fill="#efece4" />}
          {F && !sil && <path d={`M${a[0] - 30},${a[1] + 20} L${a[0] - 26},${a[1] + 44}`} stroke={C(look.shoes)} strokeWidth={8} />}
        </g>
      ))}
      {/* hals */}
      <path d={`M${hx - 26},${hy + 50} L${hx + 22},${hy + 50} L${hx + 26},${-776 + by} L${hx - 34},${-776 + by}Z`} fill={dSkin} />
      {/* krop */}
      {skirt && <path d={skirt} fill={top} />}
      {skirt && !sil && <path d={skirt} fill={`url(#${shade})`} opacity={0.7} />}
      <path d={torso} fill={top} />
      {!sil && <path d={torso} fill={`url(#${shade})`} opacity={0.75} />}
      {!sil && look.topKind === "puffer" &&
        [0, 1, 2, 3, 4, 5].map((i) => (
          <g key={i}>
            <path d={`M-132,${-740 + i * 54 + by} Q0,${-724 + i * 54 + by} 134,${-740 + i * 54 + by}`} stroke={dTop} strokeWidth={6} fill="none" />
            <path d={`M-120,${-730 + i * 54 + by} Q0,${-716 + i * 54 + by} 122,${-730 + i * 54 + by}`} stroke={lTop} strokeWidth={4} fill="none" opacity={0.35} />
          </g>
        ))}
      {!sil && look.topKind === "puffer" && <path d={`M4,${-806 + by} L4,${-452 + by}`} stroke="#050507" strokeWidth={5} />}
      {!sil && look.topKind === "hoodie" && <path d={`M-60,${-600 + by} L60,${-600 + by} L70,${-520 + by} L-70,${-520 + by}Z`} fill={dTop} opacity={0.5} />}
      {!sil && F && look.topKind === "dress" && (
        <g>
          <path d={`M-62,${-786 + by} Q0,${-720 + by} 62,${-784 + by}`} stroke={mix(look.top, 0.35)} strokeWidth={4} fill="none" opacity={0.6} />
          <path d={`M-60,${-612 + by} Q0,${-600 + by} 62,${-612 + by}`} stroke={look.accent ?? "#ff8a2a"} strokeWidth={10} fill="none" />
        </g>
      )}
      {/* rim-lys */}
      <path d={torso} fill="none" stroke={rim} strokeWidth={sil ? 7 : 4} opacity={sil ? 0.85 : 0.35} transform={`translate(${L * 4},0)`} clipPath={undefined} />
      {/* kæde */}
      {look.chain && !sil && (
        <g>
          <path d={`M-50,${-792 + by} C-40,${-700 + by} 30,${-690 + by} 44,${-790 + by}`} stroke="#d9b45a" strokeWidth={7} fill="none" strokeDasharray="6 4" />
          <path d={`M-50,${-792 + by} C-40,${-700 + by} 30,${-690 + by} 44,${-790 + by}`} stroke="#fff3c0" strokeWidth={2} fill="none" opacity={0.7} />
          <circle cx={-4} cy={-706 + by} r={14} fill="#e8c46a" stroke="#8a6420" strokeWidth={3} />
          <circle cx={-8} cy={-711 + by} r={4} fill="#fff" opacity={0.9} />
        </g>
      )}
      {/* hoved */}
      <path d={headPath} fill={skin} />
      {!sil && <path d={headPath} fill={`url(#${shade})`} opacity={0.6} />}
      {!sil && (
        <g>
          {/* øre */}
          <ellipse cx={hx - 40 - fo * 6} cy={hy + 4} rx={13} ry={22} fill={dSkin} />
          {look.hoops && <circle cx={hx - 40 - fo * 6} cy={hy + 44} r={22} fill="none" stroke="#f0c860" strokeWidth={4} />}
          {look.hoops && <circle cx={hx - 46 - fo * 6} cy={hy + 32} r={3} fill="#fff" />}
          {/* bryn */}
          <path d={`M${ox - 34},${hy - 34} Q${ox - 18},${hy - 42} ${ox - 4},${hy - 36}`} stroke={mix(look.hairC, -0.2)} strokeWidth={F ? 4 : 7} fill="none" strokeLinecap="round" />
          <path d={`M${ox + 16},${hy - 36} Q${ox + 28},${hy - 41} ${ox + 38},${hy - 34}`} stroke={mix(look.hairC, -0.2)} strokeWidth={F ? 3.5 : 6} fill="none" strokeLinecap="round" />
          {eye(ox - 18, 14, "e1")}
          {eye(ox + 28, 10, "e2")}
          {/* næse */}
          <path d={`M${ox + 8},${hy - 14} C${ox + 14},${hy + 4} ${ox + 20},${hy + 14} ${ox + 18},${hy + 22} C${ox + 14},${hy + 27} ${ox + 6},${hy + 26} ${ox + 2},${hy + 23}`} stroke={dSkin} strokeWidth={3} fill="none" strokeLinecap="round" />
          <ellipse cx={ox + 16} cy={hy + 12} rx={3} ry={8} fill={lSkin} opacity={0.6} />
          {F && <ellipse cx={ox - 26} cy={hy + 20} rx={18} ry={10} fill="#e0605a" opacity={0.22} />}
          {/* mund */}
          {smile > 0.25 || open > 0.05 ? (
            <g>
              <path d={`M${ox + 4 - mw},${mouthY - smile * 6} Q${ox + 4},${mouthY + 12 + open * 10} ${ox + 4 + mw},${mouthY - smile * 6} Q${ox + 4},${mouthY + 2} ${ox + 4 - mw},${mouthY - smile * 6}Z`} fill="#3a0e0e" />
              <path d={`M${ox + 4 - mw + 3},${mouthY - smile * 5 + 1} Q${ox + 4},${mouthY + 5} ${ox + 4 + mw - 3},${mouthY - smile * 5 + 1} L${ox + 4 + mw - 5},${mouthY - smile * 3 + 3} Q${ox + 4},${mouthY + 8} ${ox + 4 - mw + 5},${mouthY - smile * 3 + 3}Z`} fill="#f6f2ea" />
            </g>
          ) : (
            <path d={`M${ox + 4 - mw},${mouthY - smile * 4} Q${ox + 4},${mouthY + 3 + smile * 4} ${ox + 4 + mw},${mouthY - smile * 4}`} stroke="#4a1c16" strokeWidth={3.5} fill="none" strokeLinecap="round" />
          )}
          {F && (
            <g>
              <path d={`M${ox + 4 - mw},${mouthY - smile * 5} Q${ox - 2},${mouthY - 10} ${ox + 4},${mouthY - 6} Q${ox + 10},${mouthY - 10} ${ox + 4 + mw},${mouthY - smile * 5} Q${ox + 4},${mouthY - 2 + (smile > 0.25 ? -1 : 2)} ${ox + 4 - mw},${mouthY - smile * 5}Z`} fill={look.lips ?? "#8a1c24"} />
              <path d={`M${ox + 4 - mw + 2},${mouthY + 1 - smile * 3} Q${ox + 4},${mouthY + 14 + open * 8} ${ox + 4 + mw - 2},${mouthY + 1 - smile * 3} Q${ox + 4},${mouthY + 6} ${ox + 4 - mw + 2},${mouthY + 1 - smile * 3}Z`} fill={look.lips ?? "#8a1c24"} />
              <ellipse cx={ox + 6} cy={mouthY + 8} rx={5} ry={2} fill="#fff" opacity={0.55} />
            </g>
          )}
          {look.beard && <path d={`M${hx - 52},${hy + 6} C${hx - 44},${hy + 70} ${hx - 6},${hy + 92} ${hx + 20},${hy + 84} C${hx + 44},${hy + 76} ${hx + 58},${hy + 50} ${hx + 60},${hy + 26} C${hx + 50},${hy + 38} ${ox + 28},${mouthY + 2} ${ox + 4},${mouthY + 14} C${ox - 20},${mouthY + 10} ${hx - 34},${hy + 30} ${hx - 52},${hy + 6} Z`} fill={look.hairC} opacity={0.88} />}
        </g>
      )}
      {sil && <path d={headPath} fill="none" stroke={rim} strokeWidth={6} opacity={0.85} transform={`translate(${L * 4},0)`} />}
      {sil && blink < 0.5 && (
        <g>
          <ellipse cx={ox - 18} cy={hy - 8} rx={7} ry={3} fill={rim} opacity={0.6} />
          <ellipse cx={ox + 26} cy={hy - 8} rx={5} ry={3} fill={rim} opacity={0.6} />
        </g>
      )}
      {/* hår foran / hovedbeklædning */}
      {look.hair === "long" && <path d={`M${hx - 58},${hy - 20} C${hx - 66},${hy - 100} ${hx + 40},${hy - 120} ${hx + 64},${hy - 40} C${hx + 30},${hy - 74} ${hx - 10},${hy - 74} ${hx - 34},${hy - 52} C${hx - 44},${hy - 20} ${hx - 46},${hy + 30} ${hx - 52},${hy + 60} Z`} fill={hairC} />}
      {look.hair === "short" && look.head !== "cap" && <path d={`M${hx - 58},${hy - 25} C${hx - 62},${hy - 100} ${hx + 50},${hy - 112} ${hx + 64},${hy - 40} C${hx + 30},${hy - 70} ${hx - 20},${hy - 74} ${hx - 52},${hy - 10}Z`} fill={hairC} />}
      {look.hair === "bun" && <path d={`M${hx - 58},${hy - 25} C${hx - 62},${hy - 100} ${hx + 50},${hy - 112} ${hx + 64},${hy - 40} C${hx + 30},${hy - 74} ${hx - 20},${hy - 74} ${hx - 50},${hy + 20}Z`} fill={hairC} />}
      {look.head === "cap" && (
        <g>
          <path d={`M${hx - 62},${hy - 30} C${hx - 66},${hy - 112} ${hx + 50},${hy - 124} ${hx + 68},${hy - 46} L${hx + 70},${hy - 34} L${hx - 62},${hy - 24}Z`} fill={C("#121218")} />
          <path d={`M${hx + 30},${hy - 42} L${hx + 132},${hy - 34} C${hx + 134},${hy - 22} ${hx + 100},${hy - 18} ${hx + 50},${hy - 26}Z`} fill={C("#08080c")} />
          {!sil && <path d={`M${hx - 50},${hy - 70} C${hx - 20},${hy - 108} ${hx + 30},${hy - 106} ${hx + 58},${hy - 64}`} stroke="#3a3a48" strokeWidth={4} fill="none" />}
          {!sil && <circle cx={hx + 2} cy={hy - 113} r={6} fill="#1e1e26" />}
        </g>
      )}
      {look.head === "witch" && (
        <g transform={`rotate(${-8 + Math.sin(t * 1.1) * 1.5},${hx},${hy - 80})`}>
          <path d={`M${hx - 48},${hy - 86} C${hx - 40},${hy - 200} ${hx - 70},${hy - 290} ${hx - 150},${hy - 330} C${hx - 60},${hy - 250} ${hx + 20},${hy - 180} ${hx + 56},${hy - 88}Z`} fill={C("#141018")} />
          {!sil && <path d={`M${hx - 40},${hy - 100} C${hx - 30},${hy - 200} ${hx - 60},${hy - 270} ${hx - 140},${hy - 322}`} stroke="#3a3048" strokeWidth={5} fill="none" opacity={0.7} />}
          {!sil && <path d={`M${hx - 46},${hy - 100} L${hx + 52},${hy - 104} L${hx + 50},${hy - 124} L${hx - 42},${hy - 120}Z`} fill={look.accent ?? "#ff8a2a"} />}
          <ellipse cx={hx + 4} cy={hy - 88} rx={150} ry={26} fill={C("#100c14")} />
          {!sil && <ellipse cx={hx + 4} cy={hy - 92} rx={146} ry={20} fill="none" stroke="#4a3a58" strokeWidth={3} opacity={0.6} />}
          {sil && <path d={`M${hx - 146},${hy - 88} Q${hx},${hy - 120} ${hx + 154},${hy - 88}`} stroke={rim} strokeWidth={5} fill="none" opacity={0.8} />}
        </g>
      )}
      {look.head === "cat" && (
        <g fill={C("#111")}>
          <path d={`M${hx - 44},${hy - 74} L${hx - 52},${hy - 150} L${hx - 4},${hy - 96}Z`} />
          <path d={`M${hx + 18},${hy - 96} L${hx + 52},${hy - 150} L${hx + 56},${hy - 72}Z`} />
          {!sil && <path d={`M${hx - 40},${hy - 86} L${hx - 46},${hy - 130} L${hx - 18},${hy - 98}Z M${hx + 28},${hy - 98} L${hx + 48},${hy - 130} L${hx + 50},${hy - 84}Z`} fill="#e86a8a" />}
          {sil && <path d={`M${hx - 52},${hy - 150} L${hx - 4},${hy - 96} M${hx + 52},${hy - 150} L${hx + 56},${hy - 72}`} stroke={rim} strokeWidth={5} />}
        </g>
      )}
      {look.head === "horns" && (
        <g fill={sil ? "#0c0a12" : "#d8202a"}>
          <path d={`M${hx - 40},${hy - 82} C${hx - 60},${hy - 120} ${hx - 54},${hy - 150} ${hx - 38},${hy - 160} C${hx - 40},${hy - 130} ${hx - 26},${hy - 104} ${hx - 16},${hy - 92}Z`} />
          <path d={`M${hx + 26},${hy - 92} C${hx + 40},${hy - 110} ${hx + 50},${hy - 136} ${hx + 46},${hy - 162} C${hx + 66},${hy - 146} ${hx + 66},${hy - 110} ${hx + 50},${hy - 80}Z`} />
          {sil && <path d={`M${hx - 38},${hy - 160} C${hx - 40},${hy - 130} ${hx - 26},${hy - 104} ${hx - 16},${hy - 92} M${hx + 46},${hy - 162} C${hx + 66},${hy - 146} ${hx + 66},${hy - 110} ${hx + 50},${hy - 80}`} stroke={rim} strokeWidth={5} fill="none" />}
        </g>
      )}
      {/* forreste arm */}
      {limb([shF, elF, wrF], F ? 50 : 66, F ? 42 : 56, F && look.topKind === "dress" ? skin : top, dTop, lTop, L, "aF")}
      <Hand p={wrF} el={elF} kind={holdF} skin={skin} dSkin={dSkin} />
      {holdF !== "none" && holdF !== "point" && holdF !== "shh" && <HeldProp kind={holdF} p={wrF} t={t} flame={flame} />}
      {sil && limb([shF, elF, wrF], F ? 50 : 66, F ? 42 : 56, "none", "none", rim, L, "aFr")}
    </g>
  );
};

const Hand: React.FC<{ p: P; el: P; kind: Hold; skin: string; dSkin: string }> = ({ p, el, kind, skin, dSkin }) => {
  const a = (Math.atan2(p[1] - el[1], p[0] - el[0]) * 180) / Math.PI;
  return (
    <g transform={`translate(${p[0]},${p[1]}) rotate(${a})`}>
      <ellipse cx={14} cy={0} rx={30} ry={22} fill={skin} />
      <path d="M2,10 Q16,20 34,12" stroke={dSkin} strokeWidth={3} fill="none" />
      {(kind === "point" || kind === "shh") && <rect x={30} y={-14} width={46} height={14} rx={7} fill={skin} />}
      {kind === "point" && <path d="M34,-1 L72,-1" stroke={dSkin} strokeWidth={2} />}
    </g>
  );
};

export const HeldProp: React.FC<{ kind: Hold; p: P; t: number; flame?: number }> = ({ kind, p, t, flame = 1 }) => {
  const [x, y] = p;
  switch (kind) {
    case "phone":
      return (
        <g transform={`translate(${x + 10},${y - 40}) rotate(-8)`}>
          <rect x={-30} y={-60} width={60} height={118} rx={10} fill="#0b0b10" stroke="#3a3c48" strokeWidth={3} />
          <rect x={-25} y={-54} width={50} height={104} rx={7} fill="#3a6ad8" opacity={0.9} />
          <ellipse cx={0} cy={-10} rx={90} ry={110} fill="url(#rBlue)" opacity={0.5} style={{ mixBlendMode: "screen" }} />
        </g>
      );
    case "card":
      return (
        <g transform={`translate(${x + 30},${y - 50}) rotate(${-14 + Math.sin(t * 3) * 3})`}>
          <rect x={-40} y={-58} width={80} height={116} rx={8} fill="#f6f0e2" stroke="#2a2018" strokeWidth={2} />
          <text x={-30} y={-28} fontFamily="Anton" fontSize={28} fill="#151015">A</text>
          <text x={0} y={22} fontFamily="Anton" fontSize={46} fill="#151015" textAnchor="middle">♠</text>
        </g>
      );
    case "cup":
      return (
        <g transform={`translate(${x + 18},${y - 34})`}>
          <path d="M-34,-60 L34,-60 L26,40 L-26,40Z" fill="#c8202a" />
          <path d="M-34,-60 L34,-60 L33,-48 L-33,-48Z" fill="#f2efe6" />
          <path d="M-24,-46 L-18,34" stroke="#ff8a8a" strokeWidth={5} opacity={0.6} />
        </g>
      );
    case "lighter": {
      const fl = flame * (0.85 + Math.sin(t * 31) * 0.1 + Math.sin(t * 13) * 0.08);
      return (
        <g transform={`translate(${x + 20},${y - 30})`}>
          <rect x={-14} y={-40} width={28} height={54} rx={5} fill="#c8202a" />
          <rect x={-12} y={-50} width={24} height={12} fill="#b8b8c0" />
          {fl > 0.05 && (
            <g>
              <ellipse cx={0} cy={-90} rx={70 * fl} ry={70 * fl} fill="url(#rHot)" opacity={0.7} style={{ mixBlendMode: "screen" }} />
              <path d={`M0,${-52} C-14,${-70} -8,${-96 * fl - 10} 0,${-110 * fl - 12} C8,${-96 * fl - 10} 14,${-70} 0,${-52}Z`} fill="url(#gFire)" />
              <path d={`M0,-54 C-5,-62 -3,${-72 * fl} 0,${-80 * fl} C3,${-72 * fl} 5,-62 0,-54Z`} fill="#bfe0ff" opacity={0.7} />
            </g>
          )}
        </g>
      );
    }
    default:
      return null;
  }
};

export const LOOK = {
  s1: { female: false, skin: "#8a5a3e", hairC: "#120c08", hair: "short", head: "cap", top: "#17171d", topKind: "puffer", bottom: "#141418", shoes: "#f0ede6", chain: true, beard: true } as FigLook,
  witch: { female: true, skin: "#c99272", hairC: "#1a0f0a", hair: "long", head: "witch", top: "#141018", topKind: "dress", bottom: "#1a1420", shoes: "#0c0a0e", lips: "#9a1824", hoops: true, accent: "#ff8a2a" } as FigLook,
  cat: { female: true, skin: "#a8704e", hairC: "#2a1608", hair: "long", head: "cat", top: "#121014", topKind: "dress", bottom: "#121014", shoes: "#0c0a0e", lips: "#b02a4a", hoops: true, accent: "#c9c4d8" } as FigLook,
  devil: { female: true, skin: "#d8a888", hairC: "#3a1a0c", hair: "long", head: "horns", top: "#9a1018", topKind: "dress", bottom: "#5a0a10", shoes: "#0c0a0e", lips: "#c0102a", hoops: true, accent: "#2a0406" } as FigLook,
  g1: { female: false, skin: "#6a4430", hairC: "#120c08", hair: "short", head: "none", top: "#2a2a30", topKind: "hoodie", bottom: "#1a1a20", shoes: "#eee" } as FigLook,
  g2: { female: true, skin: "#c48c66", hairC: "#2a1608", hair: "bun", head: "cat", top: "#222", topKind: "dress", bottom: "#222", shoes: "#111" } as FigLook,
  g3: { female: false, skin: "#7a4e34", hairC: "#120c08", hair: "short", head: "horns", top: "#2a2a30", topKind: "top", bottom: "#1a1a20", shoes: "#eee" } as FigLook,
  g4: { female: true, skin: "#9a6a4a", hairC: "#3a2210", hair: "long", head: "witch", top: "#222", topKind: "dress", bottom: "#222", shoes: "#111" } as FigLook,
};
