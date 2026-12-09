import React from "react";
import { clamp, easeOut, rnd, smooth, beatPulse } from "../lib";
import { LS, LE, wt } from "../data/timing";

/** vindue: 0→1→0 omkring [a,b] */
export const win = (t: number, a: number, b: number, fi = 0.25, fo = 0.3) => clamp((t - a) / fi) * clamp((b - t) / fo);
const since = (t: number, a: number, d = 0.4) => easeOut((t - a) / d);

/* ---------------- BAG helten ---------------- */

/** L2: termometer – stiger på "varm", falder til 2° på "grader" */
export const Thermo: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(2), b = LE(2);
  const o = win(t, a - 0.1, b + 0.2);
  if (o <= 0) return null;
  const hot = since(t, wt(2, "varm"), 0.35);
  const cold = since(t, wt(2, "grader"), 0.6);
  const lvl = clamp(0.35 + hot * 0.55 - cold * 0.75, 0.08, 1);
  const x = 170, y0 = 1220, h = 520;
  const col = cold > 0.3 ? "#7fd0ff" : "#ff4a3a";
  return (
    <g opacity={o} transform={`translate(${x},${y0}) rotate(-6)`}>
      <rect x={-34} y={-h - 30} width={68} height={h + 60} rx={34} fill="#e8eef8" opacity={0.9} />
      <rect x={-34} y={-h - 30} width={20} height={h + 60} rx={10} fill="#fff" opacity={0.6} />
      <rect x={-14} y={-h * lvl} width={28} height={h * lvl} fill={col} />
      <circle cy={30} r={52} fill={col} />
      <circle cx={-16} cy={14} r={14} fill="#fff" opacity={0.5} />
      {Array.from({ length: 9 }).map((_, i) => (
        <rect key={i} x={18} y={-h + i * (h / 9)} width={i % 2 ? 10 : 18} height={4} fill="#5a6070" />
      ))}
      <text x={60} y={-h * lvl + 20} fontFamily="Anton" fontSize={80} fill={col} style={{ filter: "drop-shadow(0 4px 6px #000)" }}>
        {cold > 0.5 ? "2°" : `${Math.round(18 + hot * 20)}°`}
      </text>
    </g>
  );
};

/** L3: "hårde" typer i hætter – hætterne falder: kronraget (blanke isser med glimt) */
export const ToughGuys: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(3), b = LE(3);
  const o = win(t, a - 0.1, b + 0.2, 0.3);
  if (o <= 0) return null;
  const drop = since(t, wt(3, "kronraget"), 0.35);
  const enter = since(t, a, 0.6);
  return (
    <g opacity={o}>
      {[
        [150, 1, "#2a2e3a"],
        [930, -1, "#30283a"],
      ].map(([x, s, c], i) => (
        <g key={i} transform={`translate(${(x as number) - (s as number) * (1 - enter) * 300},${1330}) scale(${(s as number) * 1.25},1.25)`}>
          {/* krop med krydsede arme */}
          <path d="M-120,40 C-110,-20 -60,-40 0,-40 C60,-40 110,-20 120,40 L140,600 L-140,600Z" fill={c as string} />
          <path d="M-90,90 C-40,70 40,70 90,90 L95,140 C40,120 -40,120 -95,140Z" fill="#151820" />
          {/* hoved */}
          <ellipse cx={0} cy={-100} rx={62} ry={74} fill="#6a4632" />
          {drop > 0 && (
            <g opacity={drop}>
              <ellipse cx={-18} cy={-150} rx={26} ry={12} fill="#fff" opacity={0.55} transform="rotate(-20,-18,-150)" />
              {/* stjerne-glimt */}
              <g transform={`translate(-26,-158) scale(${0.6 + 0.6 * Math.abs(Math.sin(t * 6 + i))})`}>
                <path d="M0,-30 L6,-6 L30,0 L6,6 L0,30 L-6,6 L-30,0 L-6,-6Z" fill="#fff" />
              </g>
            </g>
          )}
          {/* sure øjne */}
          <path d="M-36,-112 L-10,-104 M36,-112 L10,-104" stroke="#140a05" strokeWidth={7} />
          <ellipse cx={-22} cy={-96} rx={8} ry={5} fill="#140a05" />
          <ellipse cx={22} cy={-96} rx={8} ry={5} fill="#140a05" />
          <path d="M-18,-50 L18,-50" stroke="#2a150a" strokeWidth={5} />
          {/* hætte der falder ned bag nakken */}
          <g transform={`translate(0,${drop * 110}) scale(1,${1 - drop * 0.6})`}>
            <path d="M-84,-40 C-96,-150 -50,-196 0,-196 C50,-196 96,-150 84,-40 L64,-40 C70,-130 40,-166 0,-166 C-40,-166 -70,-130 -64,-40Z" fill={c as string} />
            <path d="M-64,-40 C-70,-130 -40,-166 0,-166 C40,-166 70,-130 64,-40" stroke="#000" strokeWidth={8} fill="none" opacity={0.5} />
          </g>
        </g>
      ))}
    </g>
  );
};

/** L5: fly krydser himlen med kondensstribe */
export const Plane: React.FC<{ t: number }> = ({ t }) => {
  const a = wt(5, "flyrejser") - 0.4;
  const k = (t - a) / 3.2;
  if (k < 0 || k > 1.1) return null;
  const x = 1250 - k * 1500, y = 560 + k * 90;
  return (
    <g>
      <path d={`M${x + 40},${y} L${x + 900},${y - 70}`} stroke="#e8f0ff" strokeWidth={10} opacity={0.35} filter="url(#fBlur6)" />
      <g transform={`translate(${x},${y}) rotate(-5) scale(1.4)`}>
        <path d="M-60,0 C-40,-10 40,-10 70,-4 C80,0 80,6 70,8 C40,12 -40,10 -60,0Z" fill="#cfd6e4" />
        <path d="M-10,0 L30,-50 L44,-50 L24,2Z" fill="#aab2c4" />
        <path d="M-10,4 L30,46 L44,46 L24,4Z" fill="#8a92a6" />
        <path d="M50,-4 L66,-30 L76,-30 L70,0Z" fill="#aab2c4" />
        {[-30, -20, -10, 0, 10, 20, 30].map((wx) => (
          <circle key={wx} cx={wx} cy={-2} r={2} fill="#ffe7b0" />
        ))}
        <circle cx={36} cy={-50} r={4} fill="#ff3a3a" opacity={Math.sin(t * 12) > 0 ? 1 : 0.1} />
        <circle cx={36} cy={46} r={4} fill="#3aff6a" opacity={Math.sin(t * 12) > 0 ? 1 : 0.1} />
      </g>
    </g>
  );
};

/** L8: to kvinder (silhuetter med lyskant) + bilnøgle der dingler */
export const Ladies: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(8), b = LE(8);
  const o = win(t, a - 0.1, b + 0.15);
  if (o <= 0) return null;
  const e = since(t, a, 0.6);
  const keys = since(t, wt(8, "køre"), 0.5);
  return (
    <g opacity={o}>
      {[
        [175, 1],
        [905, -1],
      ].map(([x, s], i) => (
        <g key={i} transform={`translate(${x - s * (1 - e) * 260},1360) scale(${s * 1.15},1.15)`}>
          {/* langt hår med volumen */}
          <path d="M-70,-120 C-90,-220 -40,-270 10,-262 C70,-254 90,-200 80,-120 C90,-40 70,40 40,60 L-50,60 C-80,20 -84,-50 -70,-120Z" fill="#1a0f14" />
          <ellipse cx={4} cy={-150} rx={50} ry={62} fill={i ? "#c48a62" : "#7a4c32"} />
          {/* creoler */}
          <circle cx={-46} cy={-120} r={14} fill="none" stroke="url(#gGold)" strokeWidth={4} />
          {/* øjne med vipper, glossy læber */}
          <path d="M-22,-160 q10,-8 20,0 M16,-160 q10,-8 20,0" stroke="#140a05" strokeWidth={4} fill="none" />
          <ellipse cx={-12} cy={-154} rx={6} ry={4} fill="#140a05" />
          <ellipse cx={26} cy={-154} rx={6} ry={4} fill="#140a05" />
          <path d="M-8,-116 q14,10 28,0 q-14,-6 -28,0Z" fill="#b8324a" />
          <ellipse cx={8} cy={-114} rx={6} ry={2} fill="#fff" opacity={0.6} />
          {/* hår-forside */}
          <path d="M-50,-170 C-40,-220 40,-230 58,-180 C40,-206 -10,-210 -50,-170Z" fill="#1a0f14" />
          {/* smal top + skuldre */}
          <path d="M-60,-70 C-40,-90 50,-90 70,-70 L80,300 L-70,300Z" fill={i ? "#3a1a3a" : "#1a2a3a"} />
          <path d="M-60,-70 C-40,-90 50,-90 70,-70" stroke="#ff9ad0" strokeWidth={4} fill="none" opacity={0.5} />
          {/* hånd der vinker */}
          <g transform={`rotate(${Math.sin(t * 9 + i) * 14},70,-60)`}>
            <path d="M70,-60 L110,-150" stroke={i ? "#c48a62" : "#7a4c32"} strokeWidth={18} strokeLinecap="round" />
            <circle cx={112} cy={-160} r={16} fill={i ? "#c48a62" : "#7a4c32"} />
          </g>
        </g>
      ))}
      {keys > 0 && (
        <g transform={`translate(780,${560 + (1 - keys) * -400}) rotate(${Math.sin(t * 5) * 18})`}>
          <line x1={0} y1={-300} x2={0} y2={0} stroke="#cfd6e4" strokeWidth={3} />
          <circle cy={18} r={20} fill="none" stroke="url(#gSteel)" strokeWidth={6} />
          <rect x={-34} y={36} width={68} height={100} rx={26} fill="#111" />
          <circle cy={66} r={12} fill="#c21d2a" />
          <circle cy={104} r={8} fill="#444" />
          <path d="M-12,56 l8,-6" stroke="#fff" strokeWidth={3} opacity={0.6} />
        </g>
      )}
    </g>
  );
};

/** L9: diskokugler der danser (baller danser) + lyspletter */
export const DiscoBalls: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(9), b = LE(9);
  const o = win(t, a - 0.1, b + 0.1);
  if (o <= 0) return null;
  const bp = beatPulse(t, 7);
  return (
    <g opacity={o}>
      {[
        [200, 640, 70],
        [880, 600, 86],
        [540, 520, 54],
      ].map(([x, y, r], i) => {
        const drop = easeOut((t - a - i * 0.15) / 0.5);
        const yy = y - (1 - drop) * 900 + Math.abs(Math.sin(t * 5.4 + i)) * -40;
        return (
          <g key={i}>
            <line x1={x} y1={-100} x2={x} y2={yy - r} stroke="#aaa" strokeWidth={2} />
            <g transform={`translate(${x},${yy}) rotate(${t * 40 + i * 30})`}>
              <circle r={r} fill="#8a92a6" />
              <clipPath id={`dbc${i}`}>
                <circle r={r} />
              </clipPath>
              <g clipPath={`url(#dbc${i})`}>
                {Array.from({ length: 100 }).map((_, j) => {
                  const cx = ((j % 10) - 4.5) * (r / 4.6), cy = (Math.floor(j / 10) - 4.5) * (r / 4.6);
                  const v = rnd(`db${i}${j}`);
                  const fl = Math.sin(t * 8 + j) > 0.6;
                  return <rect key={j} x={cx - r / 10} y={cy - r / 10} width={r / 5.4} height={r / 5.4} fill={fl ? "#fff" : v > 0.5 ? "#d8dcea" : "#5a6070"} />;
                })}
              </g>
              <circle r={r} fill="url(#gGlowW)" opacity={0.25} />
            </g>
          </g>
        );
      })}
      {/* lysstråler der fejer */}
      {Array.from({ length: 6 }).map((_, i) => (
        <path key={i} d="M540,560 L480,2200 L600,2200Z" fill={["#ff3dc8", "#3de0ff", "#ffd23d"][i % 3]} opacity={0.12 + bp * 0.12} transform={`rotate(${Math.sin(t * 1.5 + i) * 50 + (i - 2.5) * 22},540,560)`} />
      ))}
    </g>
  );
};

/** L10: presenning der blæser væk ("dæk' over") + forlygter ("kørt ned") */
export const Tarp: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(10), b = LE(10);
  const o = win(t, a - 0.1, b + 0.1);
  if (o <= 0) return null;
  const off = since(t, wt(10, "dæk'") || a + 0.6, 1.2);
  const lights = since(t, wt(10, "kørt"), 0.3) * clamp((b + 0.1 - t) / 0.3);
  return (
    <g opacity={o}>
      {/* stak af kasser/folk under presenning til venstre */}
      <g transform={`translate(${160 - off * 600},${1250 - off * 500}) rotate(${-off * 60})`}>
        <path d={`M-160,200 C-170,0 -120,-150 0,-170 C120,-150 170,0 160,200 C100,${190 + Math.sin(t * 6) * 10} -100,${210 + Math.sin(t * 7) * 10} -160,200Z`} fill="#3a4a3a" />
        <path d="M-120,0 C-60,-40 60,-40 120,0 M-140,100 C-60,60 60,60 140,100" stroke="#243024" strokeWidth={8} fill="none" />
        <path d="M-100,-120 C-40,-150 40,-150 100,-120" stroke="#6a7a5a" strokeWidth={5} fill="none" opacity={0.6} />
      </g>
      {lights > 0 && (
        <g opacity={lights}>
          {[-1, 1].map((s) => (
            <g key={s}>
              <circle cx={540 + s * 300} cy={1500} r={90} fill="#fff" />
              <circle cx={540 + s * 300} cy={1500} r={420} fill="url(#gGlowW)" />
            </g>
          ))}
        </g>
      )}
    </g>
  );
};

/** L11: saks klipper en stribe med folk + barberstang */
export const Scissors: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(11), b = LE(11);
  const o = win(t, a - 0.1, b + 0.2);
  if (o <= 0) return null;
  const cut = wt(11, "cuttet");
  const snip = Math.abs(Math.sin((t - a) * 9)) * 22;
  const fall = Math.max(0, t - cut);
  const sx = 960 - clamp((t - a) / (cut - a)) * 220;
  return (
    <g opacity={o}>
      {/* barberstang venstre */}
      <g transform="translate(130,980)">
        <rect x={-34} y={-200} width={68} height={400} rx={20} fill="#f4f1ea" />
        <clipPath id="bpole">
          <rect x={-34} y={-200} width={68} height={400} rx={20} />
        </clipPath>
        <g clipPath="url(#bpole)">
          {Array.from({ length: 12 }).map((_, i) => (
            <rect key={i} x={-80} y={-260 + i * 60 + ((t * 120) % 60)} width={160} height={18} fill={i % 2 ? "#c21d2a" : "#1f3fa8"} transform="skewY(-30)" />
          ))}
        </g>
        <rect x={-44} y={-226} width={88} height={30} rx={10} fill="url(#gSteel)" />
        <rect x={-44} y={196} width={88} height={30} rx={10} fill="url(#gSteel)" />
      </g>
      {/* fotostribe med folk til højre */}
      {[0, 1, 2].map((i) => {
        const cutOff = i < 2 && fall > 0;
        const y = 760 + i * 190 + (cutOff ? fall * fall * 900 : 0);
        return (
          <g key={i} transform={`translate(880,${y}) rotate(${cutOff ? fall * (i ? 60 : -50) : -4})`}>
            <rect x={-110} y={-80} width={220} height={170} fill="#f2efe6" />
            <rect x={-96} y={-66} width={192} height={124} fill="#2a3048" />
            <ellipse cx={0} cy={-18} rx={26} ry={30} fill="#0c0e16" />
            <path d="M-50,58 C-40,10 40,10 50,58Z" fill="#0c0e16" />
          </g>
        );
      })}
      {/* saksen */}
      <g transform={`translate(${sx},1100) rotate(-90)`}>
        {[-1, 1].map((s) => (
          <g key={s} transform={`rotate(${s * (fall > 0 && fall < 0.25 ? 4 : snip)})`}>
            <path d={`M0,0 L${s * 14},-300 L${s * 2},-300Z`} fill="url(#gSteel)" />
            <circle cx={s * 40} cy={70} r={40} fill="none" stroke="url(#gGold)" strokeWidth={16} />
          </g>
        ))}
        <circle r={10} fill="#333" />
      </g>
    </g>
  );
};

/** L7: tal og tegn kredser om hovedet (hovedregner) */
export const HeadMath: React.FC<{ t: number; hx: number; hy: number }> = ({ t, hx, hy }) => {
  const a = LS(7), b = LE(7);
  const o = win(t, a - 0.1, b + 0.2);
  if (o <= 0) return null;
  const hit = since(t, wt(7, "hovedregner"), 0.4);
  const glyphs = ["+", "1", "=", "×", "2", "+", "7", "∑"];
  return (
    <g opacity={o}>
      {glyphs.map((g, i) => {
        const ang = t * 1.4 + (i / glyphs.length) * Math.PI * 2;
        const rx = 330 + hit * 40, ry = 90;
        const x = hx + Math.cos(ang) * rx, y = hy - 160 + Math.sin(ang) * ry;
        const front = Math.sin(ang) > 0;
        return (
          <text key={i} x={x} y={y} textAnchor="middle" fontFamily="Anton" fontSize={front ? 110 : 70} fill={hit > 0 ? "url(#gGold)" : "#e8eef8"} opacity={front ? 1 : 0.5} style={{ filter: "drop-shadow(0 6px 8px rgba(0,0,0,.7))" }}>
            {g}
          </text>
        );
      })}
    </g>
  );
};

/* ---------------- OMKVÆD ---------------- */

/** L12: to skorstene med store røgsøjler ("to smøger") */
export const Chimneys: React.FC<{ t: number; d: number }> = ({ t, d }) => {
  const a = LS(12), b = LE(13);
  const o = win(t, a, b, 0.3, 0.6);
  if (o <= 0) return null;
  const sm = since(t, wt(12, "smøger") - 0.3, 0.8);
  return (
    <g opacity={o}>
      {[
        [130, 1450],
        [960, 1420],
      ].map(([x, y], i) => (
        <g key={i}>
          <rect x={x - 46} y={y} width={92} height={500} fill="#2a1e24" />
          <rect x={x - 56} y={y - 20} width={112} height={30} fill="#3a2a30" />
          <rect x={x - 46} y={y} width={92} height={500} fill="#ffb070" opacity={d * 0.25} />
          {Array.from({ length: 10 }).map((_, j) => {
            const life = ((t * 0.5 + j / 10 + i * 0.05) % 1);
            const r = 30 + life * 140;
            return <circle key={j} cx={x + Math.sin(life * 5 + j) * 40 * life + life * (i ? -120 : 120)} cy={y - 40 - life * 650} r={r * sm} fill="#d8d2e0" opacity={(1 - life) * 0.35 * sm} filter="url(#fBlur12)" />;
          })}
        </g>
      ))}
    </g>
  );
};

/** L13: spotlight på ham – resten dæmpes */
export const Spotlight: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(13), b = LE(13);
  const o = win(t, a, b, 0.2, 0.3);
  if (o <= 0) return null;
  return (
    <g opacity={o}>
      <defs>
        <mask id="spotM">
          <rect x={-200} y={-200} width={1480} height={2400} fill="#fff" />
          <ellipse cx={540} cy={1250} rx={430} ry={900} fill="#000" filter="url(#fBlur40)" />
        </mask>
      </defs>
      <rect x={-200} y={-200} width={1480} height={2400} fill="#000" opacity={0.6} mask="url(#spotM)" />
      <path d="M440,-100 L640,-100 L1000,2000 L80,2000Z" fill="#fff6d8" opacity={0.12} filter="url(#fBlur24)" />
    </g>
  );
};

/** L14: prismærke der svinger + nye trøjer på bøjler flyver ind (bagved) */
export const Shirts: React.FC<{ t: number }> = ({ t }) => {
  const a = wt(14, "trøjer") - 0.6, b = LE(14) + 0.3;
  const o = win(t, a, b, 0.2, 0.4);
  if (o <= 0) return null;
  const cols = ["#c21d2a", "#f2efe6", "#1f3fa8", "#2a2a30", "#e0b03a"];
  return (
    <g opacity={o}>
      {cols.map((c, i) => {
        const k = easeOut((t - a - i * 0.08) / 0.6);
        const side = i % 2 ? 1 : -1;
        const x = 540 + side * (260 + (i % 3) * 70) + side * (1 - k) * 600;
        const y = 640 + i * 110;
        return (
          <g key={i} transform={`translate(${x},${y}) rotate(${side * 12 + Math.sin(t * 3 + i) * 8})`}>
            <path d="M0,-70 q0,-20 14,-20 q14,0 10,14" stroke="#cfd6e4" strokeWidth={5} fill="none" />
            <path d="M-80,-50 L0,-66 L80,-50" stroke="#cfd6e4" strokeWidth={6} fill="none" />
            <path d="M-80,-50 L-120,0 L-90,20 L-70,0 L-70,110 L70,110 L70,0 L90,20 L120,0 L80,-50 C40,-30 -40,-30 -80,-50Z" fill={c} />
            <path d="M-30,-44 C-10,-30 10,-30 30,-44" stroke="#000" strokeWidth={4} fill="none" opacity={0.3} />
          </g>
        );
      })}
    </g>
  );
};

/** L14 forgrund: prismærke i snor fra skulderen */
export const PriceTag: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(14), b = wt(14, "trøjer") + 0.3;
  const o = win(t, a - 0.05, b, 0.15, 0.3);
  if (o <= 0) return null;
  const sw = Math.sin((t - a) * 6) * 16 * Math.exp(-(t - a) * 0.8);
  const k = since(t, a, 0.3);
  return (
    <g opacity={o} transform={`translate(800,1380) rotate(${sw - 10}) scale(${k})`}>
      <line x1={0} y1={-60} x2={0} y2={40} stroke="#f2efe6" strokeWidth={3} />
      <path d="M-70,40 L70,40 L70,200 L-70,200 L-70,70Z" fill="#f2efe6" />
      <circle cx={0} cy={60} r={8} fill="#222" />
      <text x={0} y={128} textAnchor="middle" fontFamily="Anton" fontSize={44} fill="#c21d2a">
        KR.
      </text>
      <text x={0} y={180} textAnchor="middle" fontFamily="Anton" fontSize={44} fill="#111">
        12.999
      </text>
    </g>
  );
};

/** L15: guld-dryp ned ad skærmen → skybrud af guld-regn ("øsregner") */
export const GoldRain: React.FC<{ t: number; front?: boolean }> = ({ t, front }) => {
  const a = wt(15, "dryp") - 0.1, pour = wt(15, "øsregner"), b = LE(15) + 0.6;
  const o = win(t, a, b, 0.1, 0.5);
  if (o <= 0) return null;
  const P = since(t, pour, 0.3);
  return (
    <g opacity={o}>
      {/* dryp fra toppen */}
      {!front &&
        Array.from({ length: 14 }).map((_, i) => {
          const x = 40 + i * 75 + rnd(`dx${i}`) * 30;
          const len = easeOut((t - a - rnd(`dd${i}`) * 0.4) / 0.8) * (200 + rnd(`dl${i}`) * 500);
          return (
            <g key={i}>
              <rect x={x - 7} y={-10} width={14} height={len} rx={7} fill="url(#gGold)" />
              <circle cx={x} cy={len - 4} r={13} fill="url(#gGoldR)" />
            </g>
          );
        })}
      {/* regn */}
      {P > 0 &&
        Array.from({ length: front ? 60 : 90 }).map((_, i) => {
          const sp = 1600 + rnd(`rs${i}${front}`) * 900;
          const y = ((t * sp + rnd(`ry${i}${front}`) * 2200) % 2300) - 200;
          const x = rnd(`rx${i}${front}`) * 1180 - 50 - (y * 0.12);
          const L = front ? 90 : 50;
          return <line key={i} x1={x} y1={y} x2={x + L * 0.12} y2={y + L} stroke={i % 3 ? "#ffd86a" : "#fff4cc"} strokeWidth={front ? 5 : 3} opacity={P * (front ? 0.8 : 0.55)} strokeLinecap="round" />;
        })}
      {/* plask på skuldrene */}
      {front &&
        P > 0 &&
        Array.from({ length: 10 }).map((_, i) => {
          const ph = (t * 3 + rnd(`sp${i}`)) % 1;
          const x = 260 + rnd(`spx${i}`) * 560;
          const y = 1250 + Math.abs(x - 540) * 0.35;
          return <ellipse key={i} cx={x} cy={y} rx={10 + ph * 30} ry={4 + ph * 8} fill="none" stroke="#ffe08a" strokeWidth={3} opacity={P * (1 - ph)} />;
        })}
    </g>
  );
};

/** L16: telefon med chat */
export const Phone: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(16), b = LE(16);
  const o = win(t, a - 0.1, b + 0.1);
  if (o <= 0) return null;
  const typed = "ikk' stress";
  const st = wt(16, "ikk'"), en = wt(16, "plejer");
  const n = Math.floor(clamp((t - st) / Math.max(0.3, en - st)) * typed.length);
  const k = since(t, a, 0.5);
  return (
    <g opacity={o} transform={`translate(${860 + (1 - k) * 400},900) rotate(${8 + Math.sin(t * 2) * 2})`}>
      <rect x={-130} y={-260} width={260} height={520} rx={40} fill="#0c0d12" stroke="#5a6070" strokeWidth={6} />
      <rect x={-116} y={-240} width={232} height={480} rx={30} fill="#1a1c26" />
      <rect x={-40} y={-236} width={80} height={20} rx={10} fill="#0c0d12" />
      <text x={-96} y={-180} fontFamily="SpaceMonoB" fontSize={24} fill="#cfd6e4">
        min giz ♥
      </text>
      <rect x={-100} y={-120} width={170} height={56} rx={26} fill="#2a2e3e" />
      <text x={-84} y={-84} fontFamily="SpaceMonoB" fontSize={22} fill="#cfd6e4">
        er stresset..
      </text>
      {n > 0 && (
        <g>
          <rect x={-70} y={-30} width={180} height={56} rx={26} fill="#2f7cf6" />
          <text x={-54} y={6} fontFamily="SpaceMonoB" fontSize={22} fill="#fff">
            {typed.slice(0, n)}
          </text>
        </g>
      )}
      {n >= typed.length && (
        <text x={60} y={70} fontFamily="SpaceMonoB" fontSize={18} fill="#8a92a6">
          læst
        </text>
      )}
    </g>
  );
};

/** L17: vægt hvor viseren snurrer og lander på et hjerte */
export const Scale: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(17), b = LE(17);
  const o = win(t, a - 0.1, b + 0.1);
  if (o <= 0) return null;
  const v = wt(17, "vejer");
  const spin = t < v ? (t - a) * 900 : (v - a) * 900 + easeOut((t - v) / 0.5) * (360 - (((v - a) * 900) % 360));
  const heart = since(t, v + 0.3, 0.3);
  const k = since(t, a, 0.4);
  return (
    <g opacity={o} transform={`translate(${190 - (1 - k) * 400},1180) rotate(-8)`}>
      <rect x={-150} y={-60} width={300} height={260} rx={40} fill="#e8eef8" />
      <rect x={-150} y={170} width={300} height={30} rx={14} fill="#aab2c4" />
      <circle cy={40} r={92} fill="#fff" stroke="#5a6070" strokeWidth={6} />
      {Array.from({ length: 24 }).map((_, i) => (
        <rect key={i} x={-2} y={-46} width={4} height={i % 2 ? 10 : 18} fill="#5a6070" transform={`translate(0,40) rotate(${i * 15})`} />
      ))}
      <rect x={-3} y={-30} width={6} height={74} fill="#c21d2a" transform={`translate(0,40) rotate(${spin}) translate(0,-30)`} />
      <circle cy={40} r={10} fill="#222" />
      {heart > 0 && (
        <path d="M0,30 C-40,-10 -70,30 0,90 C70,30 40,-10 0,30Z" fill="#ff3d6a" transform={`translate(0,${-4}) scale(${heart})`} style={{ filter: "drop-shadow(0 0 12px #ff3d6a)" }} />
      )}
    </g>
  );
};

/** L18: løgnedetektor-strimmel med rolig linje + stempel */
export const Polygraph: React.FC<{ t: number }> = ({ t }) => {
  const a = LS(18), b = LE(18);
  const o = win(t, a - 0.1, b + 0.1);
  if (o <= 0) return null;
  const stamp = since(t, wt(18, "sandhed"), 0.2);
  const pts = Array.from({ length: 60 }).map((_, i) => {
    const x = -260 + i * 9;
    const tt = t * 3 - i * 0.1;
    return `${x},${Math.sin(tt * 7) * 10 + Math.sin(tt * 2.3) * 6}`;
  });
  return (
    <g opacity={o} transform="translate(540,1700)">
      <rect x={-300} y={-90} width={600} height={180} fill="#f2efe6" />
      {Array.from({ length: 12 }).map((_, i) => (
        <line key={i} x1={-300 + i * 50 + ((t * 80) % 50)} y1={-90} x2={-300 + i * 50 + ((t * 80) % 50)} y2={90} stroke="#c9c2b0" strokeWidth={2} />
      ))}
      <polyline points={pts.join(" ")} fill="none" stroke="#1a1c26" strokeWidth={4} />
      {stamp > 0 && (
        <g transform={`rotate(-8) scale(${1 + (1 - stamp) * 1.5})`} opacity={stamp}>
          <rect x={-200} y={-60} width={400} height={120} rx={14} fill="none" stroke="#2a9a4a" strokeWidth={10} />
          <text x={0} y={30} textAnchor="middle" fontFamily="Anton" fontSize={84} fill="#2a9a4a">
            100% ÆGTE
          </text>
        </g>
      )}
    </g>
  );
};

/** L0: zone-ringe om ham */
export const ZoneRings: React.FC<{ t: number; front: boolean }> = ({ t, front }) => {
  const a = LS(0), b = LE(0);
  const o = win(t, a - 0.2, b + 0.3, 0.3, 0.5);
  if (o <= 0) return null;
  const zs = [wt(0, "zone", 0), wt(0, "zone", 1)];
  return (
    <g opacity={o}>
      {[0, 1, 2].map((i) => {
        let p = 0;
        for (const z of zs) if (t >= z) p = Math.max(p, Math.exp(-(t - z) * 3));
        const rx = 430 + i * 90 + p * 60;
        const ry = 110 + i * 24;
        const cy = 1560 + i * 40;
        return (
          <path
            key={i}
            d={front ? `M${540 - rx},${cy} A${rx},${ry} 0 0 0 ${540 + rx},${cy}` : `M${540 - rx},${cy} A${rx},${ry} 0 0 1 ${540 + rx},${cy}`}
            fill="none"
            stroke="#7fd0ff"
            strokeWidth={6 + p * 10}
            opacity={(0.6 - i * 0.15) * (0.6 + p)}
            style={{ filter: "drop-shadow(0 0 14px #4fb8ff)" }}
          />
        );
      })}
    </g>
  );
};

/** dråber på linsen ("konen græder") */
export const LensDrops: React.FC<{ t: number }> = ({ t }) => {
  const a = wt(5, "græder") - 0.15, b = LE(5) + 0.4;
  const o = win(t, a, b, 0.15, 0.4);
  if (o <= 0) return null;
  return (
    <g opacity={o}>
      {Array.from({ length: 9 }).map((_, i) => {
        const x = 80 + rnd(`ld${i}`) * 920;
        const y0 = 500 + rnd(`ly${i}`) * 900;
        const y = y0 + smooth((t - a - rnd(`lt${i}`) * 0.3) / 1.2) * 300;
        const r = 10 + rnd(`lr${i}`) * 16;
        return (
          <g key={i}>
            <line x1={x} y1={y0} x2={x} y2={y} stroke="#cfe6ff" strokeWidth={r * 0.5} opacity={0.15} />
            <circle cx={x} cy={y} r={r} fill="#cfe6ff" opacity={0.25} />
            <circle cx={x - r * 0.3} cy={y - r * 0.3} r={r * 0.3} fill="#fff" opacity={0.7} />
          </g>
        );
      })}
    </g>
  );
};

/** konfetti (finalen) */
export const Confetti: React.FC<{ t: number; from: number; n?: number }> = ({ t, from, n = 80 }) => {
  if (t < from) return null;
  const k = t - from;
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const x = rnd(`cx${i}`) * 1080 + Math.sin(k * 3 + i) * 30;
        const y = -60 + ((k * (300 + rnd(`cv${i}`) * 300) + rnd(`cy${i}`) * 300) % 2100) - 300 * (1 - clamp(k));
        const c = ["#ffd23d", "#fff4cc", "#c21d2a", "#1f3fa8", "#ffffff"][i % 5];
        return <rect key={i} x={x} y={y} width={14} height={24} fill={c} transform={`rotate(${k * 300 + i * 40},${x},${y}) scale(1,${Math.abs(Math.cos(k * 6 + i))})`} />;
      })}
    </g>
  );
};

/** fugle (dagen kommer) */
export const Birds: React.FC<{ t: number; from: number }> = ({ t, from }) => {
  if (t < from) return null;
  const k = t - from;
  return (
    <g>
      {Array.from({ length: 7 }).map((_, i) => {
        const x = -100 + k * (220 + i * 20) + i * 40;
        const y = 820 - k * 30 + (i % 3) * 40 + Math.sin(k * 2 + i) * 10;
        const f = Math.sin(t * 12 + i) * 14;
        return <path key={i} d={`M${x - 22},${y - f} Q${x - 10},${y - 6} ${x},${y} Q${x + 10},${y - 6} ${x + 22},${y - f}`} stroke="#2a1e28" strokeWidth={5} fill="none" strokeLinecap="round" />;
      })}
    </g>
  );
};
