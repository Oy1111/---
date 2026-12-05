import React from "react";
import { random } from "remotion";
import { GROUND, FRONT } from "./Block";
import { clamp } from "../lib";

/** Personbil (side). dir=1 front mod højre. police = blå blink på taget */
export const Car: React.FC<{ x: number; y: number; s?: number; color?: string; dir?: 1 | -1; lights?: number; t?: number; police?: number; wheelRot?: number }> = ({
  x, y, s = 1, color = "url(#gMetalCar)", dir = 1, lights = 0, t = 0, police = 0, wheelRot = 0,
}) => {
  const blink = Math.sin(t * 16) > 0;
  return (
    <g transform={`translate(${x},${y}) scale(${dir * s},${s})`}>
      <ellipse cx={0} cy={4} rx={340} ry={26} fill="#000" opacity={0.75} />
      <path d="M-320,-40 L-318,-118 Q-310,-140 -260,-146 L-170,-152 L-90,-222 Q-70,-236 -30,-238 L110,-238 Q150,-236 176,-214 L238,-156 Q300,-150 318,-120 L326,-58 L320,-40 Z" fill={color} />
      {police > 0 && (
        <g>
          <path d="M-318,-112 L322,-112 L324,-80 L-320,-80Z" fill="#1c4fd8" opacity={0.85} />
          <path d="M-318,-112 L322,-112 L324,-104 L-320,-104Z" fill="#f2f22a" opacity={0.7} />
          <text x={-40} y={-86} fontFamily="Anton" fontSize={26} fill="#fff" transform={dir < 0 ? "scale(-1,1) translate(-20,0)" : undefined}>POLITI</text>
        </g>
      )}
      <path d="M-320,-40 L320,-40 L322,-70 L-322,-70Z" fill="#05060a" opacity={0.6} />
      <path d="M-312,-118 L316,-118" stroke="#9aa6c8" strokeWidth={3} opacity={0.4} />
      <path d="M-150,-152 L-84,-214 Q-70,-224 -40,-224 L22,-224 L22,-152Z" fill="url(#gGlassCar)" />
      <path d="M36,-224 L104,-224 Q140,-222 160,-204 L210,-152 L36,-152Z" fill="url(#gGlassCar)" />
      <rect x={22} y={-226} width={14} height={76} fill="#05060a" />
      <path d="M-160,-150 L-160,-46 M30,-150 L30,-46 M206,-150 L214,-60" stroke="#000" strokeWidth={3} opacity={0.7} />
      <path d="M300,-128 L322,-122 L324,-98 L296,-104Z" fill="#fff6d8" opacity={0.6 + lights * 0.4} />
      <path d="M-318,-120 L-302,-122 L-300,-96 L-320,-96Z" fill="#ff2a3c" opacity={0.6 + lights * 0.4} />
      {lights > 0 && <polygon points="320,-114 1200,-280 1200,80 320,-100" fill="url(#gHeadlight)" opacity={0.55 * lights} />}
      {lights > 0 && <circle cx={-312} cy={-108} r={70} fill="url(#rRed)" opacity={0.7 * lights} />}
      {police > 0 && (
        <g>
          <rect x={-60} y={-262} width={120} height={24} rx={6} fill="#111" />
          <rect x={-56} y={-260} width={54} height={18} rx={5} fill={blink ? "#9ab8ff" : "#1a2a6a"} />
          <rect x={2} y={-260} width={54} height={18} rx={5} fill={!blink ? "#9ab8ff" : "#1a2a6a"} />
          <circle cx={blink ? -30 : 30} cy={-250} r={420} fill="url(#rPolice)" opacity={police} />
          <circle cx={blink ? -30 : 30} cy={-250} r={90} fill="url(#rHotBlue)" opacity={police} />
        </g>
      )}
      {[-200, 200].map((wx) => (
        <g key={wx} transform={`translate(${wx},-36)`}>
          <circle r={62} fill="#07080c" />
          <circle r={60} fill="none" stroke="#1a1d26" strokeWidth={6} />
          <circle r={36} fill="url(#gChrome)" opacity={0.85} />
          <g transform={`rotate(${wheelRot})`}>
            {[0, 72, 144, 216, 288].map((a) => (
              <rect key={a} x={-5} y={-34} width={10} height={30} fill="#3a3f4c" transform={`rotate(${a})`} />
            ))}
          </g>
          <circle r={8} fill="#22252e" />
          <path d={`M-74,-10 Q0,-90 74,-10`} fill="none" stroke="#05060a" strokeWidth={14} />
        </g>
      ))}
    </g>
  );
};

/** Pengesedler der daler (generiske, lilla/grønlige) */
export const Bills: React.FC<{ t: number; t0: number; x: number; w: number; n?: number }> = ({ t, t0, x, w, n = 26 }) => {
  if (t < t0) return null;
  const d = t - t0;
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const r1 = random(`b${i}`), r2 = random(`bb${i}`), r3 = random(`bbb${i}`);
        const delay = r3 * 1.2;
        const k = d - delay;
        if (k < 0) return null;
        const y = 900 + k * (260 + r2 * 140);
        if (y > GROUND + 120) return null;
        const bx = x + r1 * w + Math.sin(k * 3 + i) * 60;
        const rot = Math.sin(k * 4 + i * 2) * 40 + i * 13;
        const fl = Math.cos(k * 5 + i); // flip
        const col = i % 3 === 0 ? "#8a6ab8" : i % 3 === 1 ? "#6a9a7a" : "#c8a86a";
        return (
          <g key={i} transform={`translate(${bx},${y}) rotate(${rot}) scale(1,${0.3 + Math.abs(fl) * 0.7})`}>
            <rect x={-46} y={-22} width={92} height={44} rx={3} fill={col} />
            <rect x={-40} y={-16} width={80} height={32} fill="none" stroke="#fff" strokeWidth={1.5} opacity={0.4} />
            <circle cx={20} cy={0} r={11} fill="#fff" opacity={0.25} />
            <text x={-30} y={8} fontFamily="Anton" fontSize={20} fill="#fff" opacity={0.6}>500</text>
            <rect x={-46} y={-22} width={92} height={10} fill="#fff" opacity={fl > 0 ? 0.2 : 0.05} />
          </g>
        );
      })}
    </g>
  );
};

/** Taleboble der vokser og popper */
export const Bubble: React.FC<{ x: number; y: number; t: number; t0: number; pop: number; s?: number; txt?: string }> = ({ x, y, t, t0, pop, s = 1, txt = "..." }) => {
  if (t < t0) return null;
  const g = clamp((t - t0) / 0.5);
  const popped = t > pop;
  const pk = clamp((t - pop) / 0.25);
  if (pk >= 1) return null;
  const sc = s * (0.3 + g * 0.9 + (t - t0) * 0.15) * (popped ? 1 + pk * 0.5 : 1);
  return (
    <g transform={`translate(${x},${y}) scale(${sc})`} opacity={1 - pk}>
      {!popped ? (
        <g>
          <path d="M-90,-60 Q-90,-110 -30,-110 L40,-110 Q100,-110 100,-60 Q100,-10 40,-10 L-10,-10 L-40,20 L-34,-10 Q-90,-10 -90,-60Z" fill="#f2efe6" stroke="#0a0a0e" strokeWidth={5} />
          <text x={5} y={-44} textAnchor="middle" fontFamily="Anton" fontSize={46} fill="#14141a">{txt}</text>
        </g>
      ) : (
        <g stroke="#f2efe6" strokeWidth={6} strokeLinecap="round">
          {Array.from({ length: 10 }).map((_, i) => {
            const a = (i / 10) * Math.PI * 2;
            return <line key={i} x1={Math.cos(a) * 60} y1={-60 + Math.sin(a) * 40} x2={Math.cos(a) * 110} y2={-60 + Math.sin(a) * 75} />;
          })}
        </g>
      )}
    </g>
  );
};

/** Plakatvæg med ansigter der skifter (folks ansigt er ændret) */
export const Posters: React.FC<{ x: number; y: number; t: number; change: number }> = ({ x, y, t, change }) => {
  const cols = ["#c8a46a", "#6a8ab8", "#b86a6a", "#8ab86a"];
  return (
    <g>
      {[0, 1, 2, 3].map((i) => {
        const px = x + i * 150;
        const k = change > 0 ? clamp((change - i * 0.12) / 0.3) : 0;
        const glitch = k > 0 && k < 1 ? Math.sin(t * 80 + i) * 8 : 0;
        const skin = k > 0.5 ? ["#5a3a28", "#d2a07a", "#8a5a3e", "#c48c66"][i] : ["#c48c66", "#8a5a3e", "#d2a07a", "#5a3a28"][i];
        return (
          <g key={i} transform={`rotate(${(random(`pr${i}`) - 0.5) * 6} ${px + 60} ${y + 80})`}>
            <rect x={px} y={y} width={130} height={170} fill="#e8e0cc" />
            <rect x={px} y={y} width={130} height={170} fill={cols[(i + (k > 0.5 ? 2 : 0)) % 4]} opacity={0.55} />
            <g transform={`translate(${px + 65 + glitch},${y + 80})`}>
              <ellipse cx={0} cy={44} rx={44} ry={26} fill="#14141a" />
              <ellipse cx={0} cy={0} rx={24} ry={30} fill={skin} />
              {k > 0.5 ? <path d="M-26,-6 C-28,-34 28,-34 26,-6 C18,-22 -18,-22 -26,-6Z" fill="#14100c" /> : <path d="M-27,-2 C-30,-40 30,-42 28,-4 L30,20 C22,0 22,-14 16,-18 C4,-24 -10,-22 -18,-16 C-24,-8 -24,8 -28,18Z" fill="#2a1a10" />}
              <ellipse cx={-9} cy={-2} rx={3} ry={2} fill="#14100c" />
              <ellipse cx={9} cy={-2} rx={3} ry={2} fill="#14100c" />
              <path d={k > 0.5 ? "M-8,16 L8,16" : "M-8,14 Q0,19 8,14"} stroke="#3a1a12" strokeWidth={2.5} fill="none" />
            </g>
            {k > 0 && k < 1 && <rect x={px} y={y + 60 + glitch * 4} width={130} height={18} fill="#fff" opacity={0.4} />}
            {/* revet hjørne + tape */}
            <path d={`M${px + 130},${y + 140} L${px + 104},${y + 170} L${px + 130},${y + 170}Z`} fill="#2a2c34" />
            <rect x={px + 50} y={y - 8} width={30} height={14} fill="#d8d0b8" opacity={0.7} />
          </g>
        );
      })}
      <rect x={x - 20} y={y - 20} width={640} height={210} fill="#000" opacity={0.15} />
    </g>
  );
};

/** Butiksskilt der skifter (tingene har forandret sig) */
export const ShopSign: React.FC<{ x: number; y: number; change: number; t: number }> = ({ x, y, change, t }) => {
  const fl = change > 0 && change < 1 ? (Math.sin(t * 60) > 0 ? 1 : 0.2) : 1;
  const txt = change >= 0.5 ? "TIL LEJE" : "FRISØR";
  return (
    <g>
      <rect x={x} y={y} width={420} height={110} rx={10} fill="#0e1016" stroke="#2a2e3a" strokeWidth={6} />
      <text x={x + 210} y={y + 82} textAnchor="middle" fontFamily="Anton" fontSize={74} letterSpacing={6} fill={change >= 0.5 ? "#ffd28a" : "#ff6aa8"} opacity={fl} filter="url(#fNeon)">{txt}</text>
      <rect x={x + 10} y={y + 130} width={400} height={240} fill={change >= 0.5 ? "#14161c" : "url(#gShop)"} opacity={change >= 0.5 ? 1 : 0.55} />
      {change >= 0.5 && <path d={`M${x + 10},${y + 130} L${x + 410},${y + 370} M${x + 410},${y + 130} L${x + 10},${y + 370}`} stroke="#e8e0cc" strokeWidth={10} opacity={0.5} />}
      <rect x={x + 10} y={y + 130} width={400} height={240} fill="none" stroke="#1a1c24" strokeWidth={10} />
    </g>
  );
};

/** Blåt vejskilt "VÆK HERFRA" */
export const RoadSign: React.FC<{ x: number; on: number }> = ({ x, on }) => (
  <g>
    <rect x={x - 7} y={GROUND - 520} width={14} height={600} fill="#2a2e38" />
    <g transform={`translate(${x},${GROUND - 560})`}>
      <path d="M-170,-70 L150,-70 L210,0 L150,70 L-170,70Z" fill="#1c4aa8" stroke="#e8ecf6" strokeWidth={7} />
      <text x={-10} y={22} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#fff" letterSpacing={3}>VÆK HERFRA</text>
      {on > 0 && <path d="M-170,-70 L150,-70 L210,0 L150,70 L-170,70Z" fill="#fff" opacity={on * 0.25} />}
      {on > 0 && <circle cx={20} cy={0} r={380} fill="url(#rBlue)" opacity={on * 0.6} />}
    </g>
  </g>
);

/** Graffiti på væg */
export const Graffiti: React.FC<{ x: number; y: number; txt: string; reveal: number; c1?: string; c2?: string }> = ({ x, y, txt, reveal, c1 = "#e8ecf6", c2 = "#7a8aa8" }) => (
  <g>
    <defs>
      <clipPath id={`gr-${txt}`}>
        <rect x={x - 20} y={y - 200} width={reveal * (txt.length * 95 + 40)} height={300} />
      </clipPath>
    </defs>
    <g clipPath={`url(#gr-${txt})`} transform={`rotate(-4 ${x} ${y})`}>
      <text x={x + 8} y={y + 8} fontFamily="Anton" fontSize={170} fill="#000" opacity={0.5}>{txt}</text>
      <text x={x} y={y} fontFamily="Anton" fontSize={170} fill={c2} stroke="#0a0a10" strokeWidth={10} style={{ paintOrder: "stroke" }}>{txt}</text>
      <text x={x} y={y - 6} fontFamily="Anton" fontSize={170} fill={c1} opacity={0.65}>{txt}</text>
      {Array.from({ length: 12 }).map((_, i) => (
        <rect key={i} x={x + random(`dr${txt}${i}`) * txt.length * 90} y={y} width={5} height={30 + random(`dl${txt}${i}`) * 90} fill={c2} opacity={0.7} />
      ))}
    </g>
  </g>
);

/** Gynge + hinkeleg med kridt (det vi giver er ikk' til børnene) */
export const Playground: React.FC<{ x: number; t: number; swing: number }> = ({ x, t, swing }) => {
  const a = Math.sin(t * 2.2) * 18 * swing + 4;
  return (
    <g>
      {/* kridt på asfalten: hinkeleg i perspektiv */}
      <g opacity={0.55} stroke="#f2ead6" strokeWidth={5} fill="none">
        {[0, 1, 2, 3, 4].map((i) => (
          <path key={i} d={`M${x - 520 + i * 120},${GROUND + 260} L${x - 410 + i * 120},${GROUND + 260} L${x - 420 + i * 120},${GROUND + 150} L${x - 520 + i * 120 + 6},${GROUND + 150}Z`} />
        ))}
        <circle cx={x - 650} cy={GROUND + 200} r={46} />
        {Array.from({ length: 8 }).map((_, i) => {
          const an = (i / 8) * Math.PI * 2;
          return <line key={i} x1={x - 650 + Math.cos(an) * 60} y1={GROUND + 200 + Math.sin(an) * 40} x2={x - 650 + Math.cos(an) * 90} y2={GROUND + 200 + Math.sin(an) * 60} />;
        })}
      </g>
      {[1, 2, 3, 4, 5].map((n, i) => (
        <text key={n} x={x - 480 + i * 120} y={GROUND + 222} textAnchor="middle" fontFamily="Anton" fontSize={44} fill="#f2ead6" opacity={0.5}>{n}</text>
      ))}
      {/* gyngestativ */}
      <g stroke="#2a2e3a" strokeWidth={18} strokeLinecap="round">
        <line x1={x - 60} y1={GROUND + 120} x2={x + 100} y2={GROUND - 420} />
        <line x1={x + 260} y1={GROUND + 120} x2={x + 100} y2={GROUND - 420} />
        <line x1={x + 100} y1={GROUND - 420} x2={x + 520} y2={GROUND - 420} />
        <line x1={x + 360} y1={GROUND + 120} x2={x + 520} y2={GROUND - 420} />
        <line x1={x + 680} y1={GROUND + 120} x2={x + 520} y2={GROUND - 420} />
      </g>
      <line x1={x + 100} y1={GROUND - 426} x2={x + 520} y2={GROUND - 426} stroke="#8a92a8" strokeWidth={4} opacity={0.5} />
      <g transform={`rotate(${a} ${x + 310} ${GROUND - 420})`}>
        <line x1={x + 260} y1={GROUND - 420} x2={x + 260} y2={GROUND - 40} stroke="#5a5e6a" strokeWidth={5} />
        <line x1={x + 360} y1={GROUND - 420} x2={x + 360} y2={GROUND - 40} stroke="#5a5e6a" strokeWidth={5} />
        <rect x={x + 240} y={GROUND - 46} width={140} height={20} rx={6} fill="#c22a2a" />
      </g>
      <ellipse cx={x + 310} cy={GROUND + 130} rx={200} ry={26} fill="#000" opacity={0.4} />
    </g>
  );
};

/** Kloakdæksel, hvor tasken forsvinder */
export const Hatch: React.FC<{ x: number; y: number; open: number }> = ({ x, y, open }) => (
  <g>
    <ellipse cx={x} cy={y} rx={118} ry={36} fill="#5a5e6a" />
    <ellipse cx={x} cy={y} rx={110} ry={32} fill="#050506" />
    <g transform={`translate(${x + open * 160},${y - open * 10})`}>
      <ellipse cx={0} cy={0} rx={110} ry={32} fill="#3a3c44" />
      <ellipse cx={0} cy={-3} rx={100} ry={27} fill="#2a2c34" />
      {[-60, -30, 0, 30, 60].map((dx) => (
        <line key={dx} x1={dx} y1={-22} x2={dx} y2={22} stroke="#4a4e58" strokeWidth={5} />
      ))}
    </g>
  </g>
);

/** Sportstaske (forsvinder ned i kloakken) */
export const Bag: React.FC<{ x: number; y: number; s?: number; rot?: number }> = ({ x, y, s = 1, rot = 0 }) => (
  <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`}>
    <ellipse cx={0} cy={8} rx={90} ry={14} fill="#000" opacity={0.5} />
    <path d="M-80,0 Q-90,-70 -40,-74 L40,-74 Q90,-70 80,0Z" fill="#16181e" />
    <path d="M-80,0 Q-90,-70 -40,-74 L40,-74 Q90,-70 80,0Z" fill="url(#gShadeR)" />
    <path d="M-70,-50 L70,-50" stroke="#c8ccd8" strokeWidth={3} strokeDasharray="6 4" />
    <path d="M-30,-74 Q0,-120 30,-74" stroke="#0a0a0e" strokeWidth={8} fill="none" />
    <rect x={-20} y={-40} width={40} height={14} rx={3} fill="#c22a2a" />
  </g>
);

/** Kælderen (tværsnit): betonrum, rør, pære der svinger, ur på væggen */
export const BASE = { x0: 6250, x1: 7650, y0: FRONT + 90, y1: FRONT + 640 };
export const Basement: React.FC<{ t: number; swing: number; stress: number; smoke: number; clockSpeed: number }> = ({ t, swing, stress, smoke, clockSpeed }) => {
  const { x0, x1, y0, y1 } = BASE;
  const bx = (x0 + x1) / 2 + 80;
  const ang = Math.sin(t * 2.6) * 22 * swing;
  const L = 200;
  const lx = bx + Math.sin((ang * Math.PI) / 180) * L;
  const ly = y0 + Math.cos((ang * Math.PI) / 180) * L;
  const clockA = t * 360 * clockSpeed;
  return (
    <g>
      <defs>
        <clipPath id="baseClip"><rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} /></clipPath>
      </defs>
      <g clipPath="url(#baseClip)">
        <rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} fill="#2a2a2e" />
        <rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} fill="url(#pStucco)" opacity={0.4} style={{ mixBlendMode: "multiply" }} />
        {/* gulv */}
        <rect x={x0} y={y1 - 90} width={x1 - x0} height={90} fill="#1a1a1e" />
        <rect x={x0} y={y1 - 90} width={x1 - x0} height={4} fill="#4a4a52" opacity={0.6} />
        {/* rør */}
        <rect x={x0} y={y0 + 30} width={x1 - x0} height={26} fill="#3a3c44" />
        <rect x={x0} y={y0 + 32} width={x1 - x0} height={6} fill="#8a8e9a" opacity={0.4} />
        <rect x={x0} y={y0 + 70} width={x1 - x0} height={14} fill="#5a3a2a" />
        {/* kældervindue (gadelys udefra) */}
        <rect x={x0 + 120} y={y0 + 10} width={220} height={70} fill="#0a0c14" />
        <rect x={x0 + 126} y={y0 + 16} width={208} height={58} fill="url(#gWinLit)" opacity={0.35} />
        <polygon points={`${x0 + 130},${y0 + 74} ${x0 + 330},${y0 + 74} ${x0 + 520},${y1 - 90} ${x0 + 160},${y1 - 90}`} fill="url(#gLampCone)" opacity={0.25} />
        {/* ur */}
        <g transform={`translate(${x1 - 260},${y0 + 200})`}>
          <circle r={64} fill="#e8e2d2" stroke="#14141a" strokeWidth={8} />
          {Array.from({ length: 12 }).map((_, i) => (
            <rect key={i} x={-2} y={-58} width={4} height={10} fill="#14141a" transform={`rotate(${i * 30})`} />
          ))}
          <rect x={-3} y={-36} width={6} height={40} fill="#14141a" transform={`rotate(${clockA / 12})`} />
          <rect x={-2} y={-52} width={4} height={56} fill="#c22a2a" transform={`rotate(${clockA})`} />
          <circle r={6} fill="#14141a" />
        </g>
        {/* stress: røde pulser */}
        {stress > 0 && <rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} fill="#ff2a3c" opacity={stress * 0.12 * (0.5 + 0.5 * Math.sin(t * 18))} />}
        {/* sofa / kasser */}
        <rect x={x0 + 380} y={y1 - 200} width={320} height={110} rx={20} fill="#3a2418" />
        <rect x={x0 + 380} y={y1 - 250} width={320} height={70} rx={20} fill="#4a2e1e" />
        <rect x={x0 + 380} y={y1 - 250} width={320} height={10} rx={5} fill="#8a5a3a" opacity={0.4} />
        <rect x={x1 - 380} y={y1 - 230} width={150} height={140} fill="#5a4a30" />
        <rect x={x1 - 360} y={y1 - 330} width={120} height={100} fill="#4a3c26" />
        <path d={`M${x1 - 380},${y1 - 160} L${x1 - 230},${y1 - 160}`} stroke="#3a2c18" strokeWidth={4} />
        {/* røg */}
        {smoke > 0 &&
          Array.from({ length: 9 }).map((_, i) => {
            const k = ((t * 0.35 + i / 9) % 1);
            return <circle key={i} cx={x0 + 560 + Math.sin(k * 6 + i) * 60 + k * 80} cy={y1 - 330 - k * 240} r={30 + k * 90} fill="url(#rSmoke)" opacity={smoke * (1 - k) * 0.9} />;
          })}
        {/* pære */}
        <line x1={bx} y1={y0} x2={lx} y2={ly} stroke="#111" strokeWidth={3} />
        <circle cx={lx} cy={ly + 14} r={16} fill="#fff6d8" />
        <polygon points={`${lx - 20},${ly + 20} ${lx + 20},${ly + 20} ${lx + 420 + (lx - bx) * 2},${y1 - 90} ${lx - 420 + (lx - bx) * 2},${y1 - 90}`} fill="url(#gLampCone)" opacity={0.5} style={{ mixBlendMode: "screen" }} />
        <circle cx={lx} cy={ly + 14} r={320} fill="url(#rWarm)" opacity={0.6} />
        <circle cx={lx} cy={ly + 14} r={60} fill="url(#rHot)" />
        {/* vignet i rummet */}
        <rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} fill="url(#rRoomVig)" />
      </g>
      {/* betonramme */}
      <rect x={x0 - 30} y={y0 - 30} width={x1 - x0 + 60} height={y1 - y0 + 60} fill="none" stroke="#1c1c22" strokeWidth={60} />
      <rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} fill="none" stroke="#4a4a54" strokeWidth={4} />
    </g>
  );
};

/** Kælderskakt fra gården ned (trappe) */
export const Stairs: React.FC<{ x: number }> = ({ x }) => (
  <g>
    {Array.from({ length: 7 }).map((_, i) => (
      <rect key={i} x={x + i * 34} y={FRONT + 26 + i * 30} width={60} height={30} fill={i % 2 ? "#2a2a30" : "#34343c"} />
    ))}
  </g>
);
