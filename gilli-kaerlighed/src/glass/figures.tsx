import React from "react";
import { C, Gp, Pt, Matte, ell, poly, circ } from "./kit";
import { shade } from "../lib";

export type PersonOpts = {
  x: number;
  y: number; // fødder
  s?: number;
  hood?: string; // hættetrøje
  pants?: string;
  skin?: string;
  hoodUp?: boolean;
  cap?: string; // kasket-farve
  hair?: string;
  chain?: boolean;
  arms?: "down" | "pocket" | "shoulder" | "reach" | "up" | "cover" | "hold";
  mouth?: "line" | "open" | "none" | "smile" | "covered";
  eyes?: "open" | "closed" | "wide" | "side";
  back?: boolean; // set bagfra
  num?: string; // tal på ryggen/brystet
  lean?: number; // hældning i grader
  o?: number;
  halo?: string;
  small?: boolean; // barn
};

/** Ansigt i grisaille (forfra) */
export const Face: React.FC<{ x: number; y: number; r: number; eyes?: PersonOpts["eyes"]; mouth?: PersonOpts["mouth"]; skin?: string }> = ({ x, y, r, eyes = "open", mouth = "line", skin = C.FLESH }) => {
  const ey = y - r * 0.08;
  const ex = r * 0.38;
  const w = Math.max(2.5, r * 0.07);
  return (
    <g>
      <Gp d={ell(x, y, r * 0.86, r)} c={skin} lw={Math.max(5, r * 0.14)} />
      {/* skygge-matte i siden af ansigtet */}
      <Matte d={`M${x + r * 0.35},${y - r * 0.9} Q${x + r * 0.95},${y} ${x + r * 0.3},${y + r * 0.92} Q${x + r * 0.7},${y} ${x + r * 0.35},${y - r * 0.9} Z`} o={0.22} />
      {/* bryn */}
      <Pt d={`M${x - ex - r * 0.2},${ey - r * 0.22} Q${x - ex},${ey - r * 0.34} ${x - ex + r * 0.22},${ey - r * 0.24}`} w={w} />
      <Pt d={`M${x + ex - r * 0.22},${ey - r * 0.24} Q${x + ex},${ey - r * 0.34} ${x + ex + r * 0.2},${ey - r * 0.22}`} w={w} />
      {eyes === "closed" ? (
        <>
          <Pt d={`M${x - ex - r * 0.17},${ey + r * 0.02} Q${x - ex},${ey + r * 0.1} ${x - ex + r * 0.17},${ey + r * 0.02}`} w={w} />
          <Pt d={`M${x + ex - r * 0.17},${ey + r * 0.02} Q${x + ex},${ey + r * 0.1} ${x + ex + r * 0.17},${ey + r * 0.02}`} w={w} />
        </>
      ) : (
        <>
          {[-1, 1].map((sd) => {
            const cx = x + sd * ex;
            const hh = eyes === "wide" ? r * 0.13 : r * 0.085;
            const px = eyes === "side" ? r * 0.07 * sd * 0 + r * 0.06 : 0;
            return (
              <g key={sd}>
                <path d={`M${cx - r * 0.19},${ey} Q${cx},${ey - hh * 1.6} ${cx + r * 0.19},${ey} Q${cx},${ey + hh * 1.2} ${cx - r * 0.19},${ey} Z`} fill="#f6efe0" stroke={C.INK} strokeWidth={w * 0.8} strokeOpacity={0.9} />
                <circle cx={cx + px} cy={ey - hh * 0.05} r={r * (eyes === "wide" ? 0.07 : 0.075)} fill={C.INK} />
              </g>
            );
          })}
        </>
      )}
      {/* næse */}
      <Pt d={`M${x + r * 0.02},${ey + r * 0.05} Q${x - r * 0.1},${y + r * 0.32} ${x + r * 0.08},${y + r * 0.36}`} w={w * 0.85} o={0.7} />
      {mouth === "line" && <Pt d={`M${x - r * 0.2},${y + r * 0.6} Q${x},${y + r * 0.64} ${x + r * 0.2},${y + r * 0.6}`} w={w} />}
      {mouth === "smile" && <Pt d={`M${x - r * 0.24},${y + r * 0.55} Q${x},${y + r * 0.75} ${x + r * 0.24},${y + r * 0.55}`} w={w} />}
      {mouth === "open" && <path d={ell(x, y + r * 0.6, r * 0.14, r * 0.12)} fill={C.INK} fillOpacity={0.85} />}
    </g>
  );
};

/** Ung fyr i hættetrøje (middelalder-glas møder blokken) */
export const Person: React.FC<PersonOpts> = (p) => {
  const { x, y, s = 1, hood = C.BLUE, pants = C.SLATE, skin = C.FLESH, hoodUp = true, arms = "down", mouth = "line", eyes = "open", back = false, lean = 0, o = 1 } = p;
  const k = s * (p.small ? 0.72 : 1);
  // lokale koordinater: fødder i (0,0), hoved ved y=-560
  const L = (pts: number[][]) => poly(pts.map(([a, b]) => [a, b]));
  const hc = shade(hood, -0.18);
  const headY = -545;
  const R = 52;
  const sh = -470; // skulder-højde
  const hip = -265;
  return (
    <g transform={`translate(${x},${y}) rotate(${lean}) scale(${k})`} opacity={o}>
      {p.halo && <Gp d={circ(0, headY - 6, 96)} c={p.halo} />}
      {/* ben */}
      <Gp d={L([[-62, hip], [-8, hip], [-14, -34], [-58, -34]])} c={pants} />
      <Gp d={L([[8, hip], [62, hip], [58, -34], [14, -34]])} c={shade(pants, -0.12)} />
      {/* sko */}
      <Gp d={`M-70,-40 L-10,-40 L-6,-4 Q-40,4 -82,-2 Q-86,-26 -70,-40 Z`} c={C.CLEAR} lw={7} />
      <Gp d={`M10,-40 L70,-40 Q86,-26 82,-2 Q40,4 6,-4 Z`} c={C.CLEAR} lw={7} />
      {/* krop (hættetrøje) */}
      <Gp d={`M-96,${sh + 12} Q-112,${sh + 120} -88,${hip + 8} L88,${hip + 8} Q112,${sh + 120} 96,${sh + 12} Q60,${sh - 22} 0,${sh - 16} Q-60,${sh - 22} -96,${sh + 12} Z`} c={hood} />
      {/* ribkant + lomme */}
      <Gp d={L([[-88, hip + 8], [88, hip + 8], [86, hip - 18], [-86, hip - 18]])} c={hc} lw={7} />
      {!back && <Gp d={`M-56,${hip - 18} L-44,${hip - 92} L44,${hip - 92} L56,${hip - 18} Z`} c={hc} lw={7} />}
      {/* tal på brystet/ryggen */}
      {p.num && (
        <text x={0} y={back ? sh + 150 : sh + 120} textAnchor="middle" fontFamily="Anton" fontSize={back ? 120 : 70} fill={C.CREAM} stroke={C.LEAD} strokeWidth={7} paintOrder="stroke" letterSpacing={4}>
          {p.num}
        </text>
      )}
      {/* arme */}
      {arms === "down" && (
        <>
          <Gp d={`M-96,${sh + 14} Q-130,${sh + 110} -118,${hip + 10} L-84,${hip + 6} Q-92,${sh + 110} -70,${sh + 30} Z`} c={shade(hood, -0.08)} />
          <Gp d={`M96,${sh + 14} Q130,${sh + 110} 118,${hip + 10} L84,${hip + 6} Q92,${sh + 110} 70,${sh + 30} Z`} c={shade(hood, -0.08)} />
          <Gp d={ell(-102, hip + 30, 20, 26)} c={skin} lw={6} />
          <Gp d={ell(102, hip + 30, 20, 26)} c={skin} lw={6} />
        </>
      )}
      {arms === "pocket" && (
        <>
          <Gp d={`M-96,${sh + 14} Q-126,${sh + 100} -70,${hip - 50} L-40,${hip - 70} Q-86,${sh + 100} -66,${sh + 34} Z`} c={shade(hood, -0.08)} />
          <Gp d={`M96,${sh + 14} Q126,${sh + 100} 70,${hip - 50} L40,${hip - 70} Q86,${sh + 100} 66,${sh + 34} Z`} c={shade(hood, -0.08)} />
        </>
      )}
      {arms === "cover" && (
        <>
          {/* hænder for munden */}
          <Gp d={`M-96,${sh + 14} Q-140,${sh + 60} -60,${headY + 70} L-34,${headY + 92} Q-110,${sh + 90} -66,${sh + 34} Z`} c={shade(hood, -0.08)} />
          <Gp d={`M96,${sh + 14} Q140,${sh + 60} 60,${headY + 70} L34,${headY + 92} Q110,${sh + 90} 66,${sh + 34} Z`} c={shade(hood, -0.08)} />
        </>
      )}
      {arms === "up" && (
        <>
          <Gp d={`M-96,${sh + 14} Q-150,${sh - 60} -150,${sh - 190} L-118,${sh - 196} Q-118,${sh - 70} -66,${sh + 34} Z`} c={shade(hood, -0.08)} />
          <Gp d={`M96,${sh + 14} Q150,${sh - 60} 150,${sh - 190} L118,${sh - 196} Q118,${sh - 70} 66,${sh + 34} Z`} c={shade(hood, -0.08)} />
          <Gp d={ell(-134, sh - 214, 22, 28)} c={skin} lw={6} />
          <Gp d={ell(134, sh - 214, 22, 28)} c={skin} lw={6} />
        </>
      )}
      {arms === "reach" && (
        <>
          <Gp d={`M-96,${sh + 14} Q-130,${sh + 110} -118,${hip + 10} L-84,${hip + 6} Q-92,${sh + 110} -70,${sh + 30} Z`} c={shade(hood, -0.08)} />
          <Gp d={ell(-102, hip + 30, 20, 26)} c={skin} lw={6} />
          <Gp d={`M90,${sh + 10} L250,${sh + 40} L246,${sh + 78} L80,${sh + 70} Z`} c={shade(hood, -0.08)} />
          <Gp d={ell(272, sh + 58, 28, 22)} c={skin} lw={6} />
        </>
      )}
      {arms === "shoulder" && (
        <>
          <Gp d={`M-96,${sh + 14} Q-130,${sh + 110} -118,${hip + 10} L-84,${hip + 6} Q-92,${sh + 110} -70,${sh + 30} Z`} c={shade(hood, -0.08)} />
          <Gp d={ell(-102, hip + 30, 20, 26)} c={skin} lw={6} />
          {/* armen over den mindstes skulder (til højre) */}
          <Gp d={`M90,${sh + 8} Q200,${sh - 20} 300,${sh + 46} L292,${sh + 84} Q200,${sh + 20} 80,${sh + 66} Z`} c={shade(hood, -0.08)} />
          <Gp d={ell(318, sh + 70, 30, 22)} c={skin} lw={6} />
        </>
      )}
      {arms === "hold" && (
        <>
          <Gp d={`M-96,${sh + 14} Q-120,${sh + 90} -40,${sh + 150} L-30,${sh + 120} Q-90,${sh + 80} -66,${sh + 34} Z`} c={shade(hood, -0.08)} />
          <Gp d={`M96,${sh + 14} Q120,${sh + 90} 40,${sh + 150} L30,${sh + 120} Q90,${sh + 80} 66,${sh + 34} Z`} c={shade(hood, -0.08)} />
        </>
      )}
      {/* hals */}
      <Gp d={L([[-22, headY + 40], [22, headY + 40], [26, sh - 6], [-26, sh - 6]])} c={shade(skin, -0.15)} lw={6} />
      {/* hoved */}
      {back ? (
        <>
          <Gp d={ell(0, headY, R * 0.92, R * 1.05)} c={p.hair ?? "#2a1e18"} />
          {hoodUp && <Gp d={`M-74,${headY + 50} Q-86,${headY - 70} 0,${headY - 82} Q86,${headY - 70} 74,${headY + 50} Q40,${headY + 20} 0,${headY + 18} Q-40,${headY + 20} -74,${headY + 50} Z`} c={hood} />}
        </>
      ) : (
        <>
          {hoodUp && <Gp d={`M-80,${headY + 62} Q-96,${headY - 74} 0,${headY - 86} Q96,${headY - 74} 80,${headY + 62} Q50,${headY + 30} 40,${headY - 10} Q0,${headY - 50} -40,${headY - 10} Q-50,${headY + 30} -80,${headY + 62} Z`} c={hc} />}
          <Face x={0} y={headY} r={R} eyes={eyes} mouth={mouth === "covered" ? "none" : mouth} skin={skin} />
          {!hoodUp && !p.cap && <Gp d={`M-46,${headY - 20} Q-50,${headY - 66} 0,${headY - 66} Q50,${headY - 66} 46,${headY - 20} Q20,${headY - 44} -46,${headY - 20} Z`} c={p.hair ?? "#2a1e18"} />}
          {p.cap && (
            <>
              <Gp d={`M-50,${headY - 18} Q-52,${headY - 72} 0,${headY - 74} Q52,${headY - 72} 50,${headY - 18} Z`} c={p.cap} />
              <Gp d={`M-54,${headY - 22} L74,${headY - 22} Q78,${headY - 8} 60,${headY - 6} L-54,${headY - 10} Z`} c={shade(p.cap, -0.25)} lw={7} />
            </>
          )}
          {arms === "cover" && (
            <>
              <Gp d={ell(-20, headY + 38, 32, 22)} c={skin} lw={6} />
              <Gp d={ell(22, headY + 42, 32, 22)} c={shade(skin, -0.05)} lw={6} />
              <Pt d={`M-40,${headY + 32} L0,${headY + 34} M-38,${headY + 44} L-2,${headY + 46}`} w={2.5} o={0.6} />
            </>
          )}
        </>
      )}
      {p.chain && !back && (
        <path d={`M-44,${sh - 6} Q0,${sh + 80} 44,${sh - 6}`} fill="none" stroke={C.GOLD} strokeWidth={9} strokeDasharray="10 6" />
      )}
      {/* foldelinjer på trøjen */}
      <Pt d={`M-40,${sh + 40} Q-50,${sh + 110} -36,${hip - 100} M34,${sh + 50} Q46,${sh + 120} 38,${hip - 100}`} w={4} o={0.45} />
    </g>
  );
};

/** Profil-hoved (stort), vendt mod højre (dir=1) eller venstre (dir=-1) */
export const Profile: React.FC<{ x: number; y: number; s?: number; dir?: 1 | -1; skin?: string; hood?: string; eyes?: "open" | "closed" }> = ({ x, y, s = 1, dir = 1, skin = C.FLESH, hood = C.BLUE, eyes = "open" }) => {
  // profil tegnet mod højre i lokale koordinater (næse ved x≈+150)
  const face = `M-120,-200 Q40,-250 110,-150 Q128,-110 126,-70 L160,-10 Q166,4 150,10 L132,14 Q140,36 128,48 Q136,64 120,78 Q114,110 80,120 Q40,128 10,170 L-120,170 Z`;
  return (
    <g transform={`translate(${x},${y}) scale(${dir * s},${s})`}>
      <Gp d={face} c={skin} lw={10} />
      <Matte d={`M-120,-200 Q-10,-230 40,-180 Q-20,-60 -40,170 L-120,170 Z`} o={0.25} />
      {/* hætte bagpå */}
      <Gp d={`M-150,-240 Q60,-330 128,-150 Q70,-230 -40,-215 Q-110,-150 -110,40 Q-108,150 -60,220 L-210,220 Q-240,-120 -150,-240 Z`} c={hood} />
      {/* øje + bryn */}
      {eyes === "open" ? (
        <path d={`M62,-78 Q88,-96 106,-80 Q86,-68 62,-78 Z`} fill="#f6efe0" stroke={C.INK} strokeWidth={4} />
      ) : (
        <Pt d={`M62,-76 Q86,-66 106,-78`} w={5} />
      )}
      {eyes === "open" && <circle cx={92} cy={-80} r={7} fill={C.INK} />}
      <Pt d={`M52,-110 Q86,-124 116,-104`} w={6} />
      {/* næsebor + mund */}
      <Pt d={`M132,0 Q122,8 116,0`} w={4} o={0.7} />
      <Pt d={`M128,46 L104,44`} w={5} />
      {/* øre */}
      <Gp d={ell(-30, -40, 22, 34)} c={shade(skin, -0.06)} lw={7} />
      <Pt d={`M-36,-56 Q-22,-40 -34,-22`} w={3.5} o={0.6} />
    </g>
  );
};

/** Åben hånd (håndflade op), fingre mod +y-retning op */
export const OpenHand: React.FC<{ x: number; y: number; s?: number; rot?: number; skin?: string; flip?: boolean }> = ({ x, y, s = 1, rot = 0, skin = C.FLESH, flip }) => (
  <g transform={`translate(${x},${y}) rotate(${rot}) scale(${flip ? -s : s},${s})`}>
    <Gp d={`M-70,40 Q-80,-30 -40,-50 L60,-50 Q90,-30 80,40 Q40,70 0,70 Q-40,70 -70,40 Z`} c={skin} />
    {[-52, -18, 16, 50].map((fx, i) => (
      <Gp key={i} d={`M${fx - 15},-46 L${fx - 12},${-140 + Math.abs(i - 1.5) * 18} Q${fx},${-156 + Math.abs(i - 1.5) * 18} ${fx + 12},${-140 + Math.abs(i - 1.5) * 18} L${fx + 15},-46 Z`} c={shade(skin, (i % 2) * -0.05)} lw={7} />
    ))}
    <Gp d={`M-70,10 Q-120,-20 -130,-70 Q-118,-82 -100,-70 Q-90,-30 -60,-20 Z`} c={shade(skin, -0.08)} lw={7} />
    <Pt d={`M-40,10 Q0,30 50,0 M-30,-14 Q10,0 40,-22`} w={3.5} o={0.5} />
  </g>
);
