import React from "react";

/**
 * Semi-realistisk buste set forfra (hoved + skuldre + overarme). Origo = hage-midte.
 * Hovedet er ~300 enheder højt. Lyset kommer fra `light` (-1 venstre / 1 højre).
 */
export type BustLook = {
  skin: string;
  hair: "bun" | "fade" | "scarf" | "pony" | "hood";
  hairC: string;
  top: string;
  topKind: "cardigan" | "hoodie" | "tee" | "jumpsuit";
  beard?: boolean;
  female?: boolean;
};

export const hexMix = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16);
  const f = (v: number) => Math.max(0, Math.min(255, Math.round(k >= 0 ? v + (255 - v) * k : v * (1 + k))));
  return `rgb(${f((n >> 16) & 255)},${f((n >> 8) & 255)},${f(n & 255)})`;
};

export const Bust: React.FC<{
  id: string;
  look: BustLook;
  t: number;
  blink?: number; // 0..1 lukket
  look_?: [number, number]; // blikretning -1..1
  sad?: number; // bryn + mundvige ned
  tear?: number; // 0..1 en tåre løber
  tilt?: number; // grader
  light?: -1 | 1;
  rim?: string;
  glow?: number; // varm lampe ovenfra
  talk?: number;
  nod?: number;
}> = ({ id, look, t, blink = 0, look_ = [0, 0], sad = 0, tear = 0, tilt = 0, light = -1, rim = "#ffc27a", glow = 1, talk = 0, nod = 0 }) => {
  const skin = look.skin, dS = hexMix(skin, -0.38), lS = hexMix(skin, 0.22), ddS = hexMix(skin, -0.6);
  const top = look.top, dT = hexMix(top, -0.5), lT = hexMix(top, 0.22);
  const hc = look.hairC, lH = hexMix(hc, 0.25);
  const breath = Math.sin(t * 1.6) * 3;
  const blinkPh = ((t + id.length * 0.7) % 4.1) / 4.1;
  const bl = Math.max(blink, blinkPh > 0.965 ? Math.sin(((blinkPh - 0.965) / 0.035) * Math.PI) : 0);
  const fem = look.female;
  const headW = fem ? 108 : 116;
  const L = light;
  const cid = `b-${id}`;
  const face = `M0,-300 C${headW * 0.62},-300 ${headW},-262 ${headW},-190 C${headW},-120 ${headW * 0.86},-60 ${headW * 0.55},-22 C${headW * 0.33},2 ${headW * 0.16},6 0,6 C${-headW * 0.16},6 ${-headW * 0.33},2 ${-headW * 0.55},-22 C${-headW * 0.86},-60 ${-headW},-120 ${-headW},-190 C${-headW},-262 ${-headW * 0.62},-300 0,-300Z`;
  const shW = fem ? 230 : 290;
  const body = `M${-shW},250 C${-shW},120 ${-shW + 40},70 ${-shW * 0.45},48 C-80,34 -50,20 -46,10 L46,10 C50,20 80,34 ${shW * 0.45},48 C${shW - 40},70 ${shW},120 ${shW},250 L${shW + 20},560 L${-shW - 20},560Z`;
  const eye = (cx: number) => {
    const gx = look_[0] * 7, gy = look_[1] * 5;
    const open = 1 - bl;
    return (
      <g>
        <defs>
          <clipPath id={`${cid}-e${cx}`}>
            <path d={`M${cx - 26},-150 Q${cx},${-150 - 20 * open} ${cx + 26},-150 Q${cx},${-150 + 13 * open} ${cx - 26},-150Z`} />
          </clipPath>
        </defs>
        <path d={`M${cx - 30},-148 Q${cx},-176 ${cx + 30},-148`} fill={dS} opacity={0.35} />
        <path d={`M${cx - 26},-150 Q${cx},${-150 - 20 * open} ${cx + 26},-150 Q${cx},${-150 + 13 * open} ${cx - 26},-150Z`} fill="#efe6dc" />
        <g clipPath={`url(#${cid}-e${cx})`}>
          <circle cx={cx + gx} cy={-151 + gy} r={11.5} fill="#3a2214" />
          <circle cx={cx + gx} cy={-151 + gy} r={11.5} fill="none" stroke="#1a0c06" strokeWidth={2.5} />
          <circle cx={cx + gx} cy={-151 + gy} r={5.5} fill="#080402" />
          <circle cx={cx + gx + 4} cy={-155 + gy} r={3} fill="#fff" opacity={0.9} />
          <rect x={cx - 30} y={-175} width={60} height={14} fill={dS} opacity={0.35} />
          {tear > 0 && cx < 0 && <ellipse cx={cx} cy={-142} rx={22} ry={5} fill="#cfe4ff" opacity={0.55} />}
        </g>
        <path d={`M${cx - 26},-150 Q${cx},${-150 - 20 * open} ${cx + 26},-150`} stroke="#140805" strokeWidth={fem ? 4.5 : 3} fill="none" strokeLinecap="round" />
        {fem && open > 0.3 && <path d={`M${cx + 20},-157 l9,-6 M${cx + 24},-153 l9,-3`} stroke="#140805" strokeWidth={2} strokeLinecap="round" />}
        <path d={`M${cx - 22},-142 Q${cx},-135 ${cx + 22},-142`} stroke={dS} strokeWidth={2} fill="none" opacity={0.6} />
      </g>
    );
  };
  const browY = -182 - (1 - sad) * 2;
  const tearY = -140 + tear * 120;
  const mouthOpen = talk * (0.5 + 0.5 * Math.abs(Math.sin(t * 13)));
  return (
    <g>
      {/* krop */}
      <g transform={`translate(0,${breath * 0.4})`}>
        <path d={body} fill={top} />
        <defs>
          <clipPath id={`${cid}-body`}><path d={body} /></clipPath>
          <clipPath id={`${cid}-face`}><path d={face} /></clipPath>
          <radialGradient id={`${cid}-sk`} cx={0.5 - L * 0.18} cy={0.32} r={0.75}>
            <stop offset="0" stopColor={lS} />
            <stop offset="0.55" stopColor={skin} />
            <stop offset="1" stopColor={dS} />
          </radialGradient>
          <linearGradient id={`${cid}-bd`} x1={L < 0 ? 0 : 1} y1="0" x2={L < 0 ? 1 : 0} y2="0.3">
            <stop offset="0" stopColor="#fff" stopOpacity="0.18" />
            <stop offset="0.45" stopColor="#fff" stopOpacity="0" />
            <stop offset="1" stopColor="#000" stopOpacity="0.55" />
          </linearGradient>
        </defs>
        <g clipPath={`url(#${cid}-body)`}>
          <rect x={-shW - 30} y={0} width={shW * 2 + 60} height={570} fill={`url(#${cid}-bd)`} />
          <rect x={-shW - 30} y={300} width={shW * 2 + 60} height={270} fill="#000" opacity={0.35} />
          {look.topKind === "cardigan" && (
            <g>
              <path d="M-46,10 L-10,300 L-10,560 M46,10 L10,300 L10,560" stroke={dT} strokeWidth={10} fill="none" />
              <path d="M-40,12 L0,140 L40,12Z" fill={hexMix("#d8cfc2", -0.1)} />
              {[180, 260, 340, 420].map((y) => <circle key={y} cx={-24} cy={y} r={7} fill={lT} />)}
              {Array.from({ length: 12 }).map((_, i) => (
                <path key={i} d={`M${-shW + i * 46},60 l0,500`} stroke={dT} strokeWidth={2} opacity={0.25} />
              ))}
            </g>
          )}
          {look.topKind === "hoodie" && (
            <g>
              <path d={`M-120,40 C-130,-10 130,-10 120,40 C90,80 -90,80 -120,40Z`} fill={dT} />
              <path d="M-110,46 C-60,90 60,90 110,46" stroke={lT} strokeWidth={6} fill="none" opacity={0.4} />
              <path d="M-26,70 L-34,230 M26,70 L34,226" stroke="#e8e2d6" strokeWidth={6} strokeLinecap="round" />
              <path d="M-120,330 L120,330 L140,480 L-140,480Z" fill={dT} opacity={0.5} />
            </g>
          )}
          {look.topKind === "jumpsuit" && (
            <g>
              <path d="M-46,10 L0,120 L46,10" stroke={dT} strokeWidth={8} fill="none" />
              <path d="M0,120 L0,560" stroke={dT} strokeWidth={5} />
              <rect x={70} y={170} width={110} height={80} rx={6} fill="none" stroke={dT} strokeWidth={5} />
              <text x={125} y={222} fontFamily="SpaceMonoB" fontSize={30} fill={dT} textAnchor="middle">4417</text>
            </g>
          )}
          {look.topKind === "tee" && <path d="M-60,14 Q0,60 60,14" stroke={dT} strokeWidth={8} fill="none" />}
        </g>
        <path d={body} fill="none" stroke={rim} strokeWidth={5} opacity={0.35} transform={`translate(${L * -3},0)`} />
      </g>
      {/* hals */}
      <path d="M-50,-60 L-56,30 Q0,60 56,30 L50,-60Z" fill={dS} />
      <path d="M-50,-40 Q0,0 50,-40 L50,-60 L-50,-60Z" fill={ddS} opacity={0.5} />
      {/* hoved */}
      <g transform={`rotate(${tilt + Math.sin(t * 0.8) * 0.8},0,-120) translate(0,${nod * 14})`}>
        {/* hår bagved */}
        {look.hair === "bun" && (
          <g>
            <ellipse cx={0} cy={-318} rx={70} ry={52} fill={hc} />
            <ellipse cx={-14} cy={-332} rx={34} ry={18} fill={lH} opacity={0.3} />
          </g>
        )}
        {look.hair === "pony" && <path d={`M60,-250 C150,-230 150,-60 110,10 C130,-80 110,-180 60,-220Z`} fill={hc} />}
        {look.hair === "scarf" && <path d={`M${-headW - 36},-200 C${-headW - 40},-350 ${headW + 40},-350 ${headW + 36},-200 L${headW + 50},30 C60,80 -60,80 ${-headW - 50},30Z`} fill={look.hairC} />}
        {look.hair === "hood" && <path d={`M${-headW - 50},-180 C${-headW - 54},-380 ${headW + 54},-380 ${headW + 50},-180 L${headW + 80},40 L${-headW - 80},40Z`} fill={dT} />}
        {/* ører */}
        {look.hair !== "scarf" && look.hair !== "hood" && (
          <g>
            <ellipse cx={-headW - 6} cy={-160} rx={20} ry={34} fill={dS} />
            <ellipse cx={headW + 6} cy={-160} rx={20} ry={34} fill={dS} />
            {fem && <circle cx={-headW - 4} cy={-118} r={10} fill="none" stroke="#e8c36a" strokeWidth={4} />}
            {fem && <circle cx={headW + 4} cy={-118} r={10} fill="none" stroke="#e8c36a" strokeWidth={4} />}
          </g>
        )}
        <path d={face} fill={`url(#${cid}-sk)`} />
        <g clipPath={`url(#${cid}-face)`}>
          {/* kindskygge + lampelys ovenfra */}
          <ellipse cx={-L * headW * 0.9} cy={-120} rx={70} ry={190} fill={ddS} opacity={0.32} filter="url(#fBlur14)" />
          <ellipse cx={0} cy={-300} rx={headW} ry={60} fill="#ffd9a0" opacity={0.18 * glow} filter="url(#fBlur14)" />
          <ellipse cx={-60} cy={-80} rx={30} ry={18} fill="#c8604a" opacity={fem ? 0.22 : 0.1} filter="url(#fBlur6)" />
          <ellipse cx={60} cy={-80} rx={30} ry={18} fill="#c8604a" opacity={fem ? 0.22 : 0.1} filter="url(#fBlur6)" />
          {look.beard && <path d={`M${-headW},-120 C${-headW + 10},-20 -40,8 0,8 C40,8 ${headW - 10},-20 ${headW},-120 C80,-70 40,-74 0,-70 C-40,-74 -80,-70 ${-headW},-120Z`} fill={hc} opacity={0.82} />}
          {look.hair === "fade" && <path d={`M${-headW},-200 C${-headW},-150 ${-headW + 4},-140 ${-headW + 8},-130 L${-headW - 10},-120Z M${headW},-200 L${headW + 10},-120 L${headW - 8},-130Z`} fill={hc} opacity={0.6} />}
        </g>
        {/* bryn */}
        <path d={`M-78,${browY + 2 + sad * 4} Q-50,${browY - 8} -18,${browY - sad * 8}`} stroke={hc} strokeWidth={fem ? 7 : 11} fill="none" strokeLinecap="round" />
        <path d={`M18,${browY - sad * 8} Q50,${browY - 8} 78,${browY + 2 + sad * 4}`} stroke={hc} strokeWidth={fem ? 7 : 11} fill="none" strokeLinecap="round" />
        {eye(-46)}
        {eye(46)}
        {/* næse */}
        <path d={`M${-L * 6},-140 C${-L * 4},-110 ${-L * 2},-95 ${-L * -14},-80`} stroke={dS} strokeWidth={4} fill="none" opacity={0.7} />
        <path d="M-22,-76 Q-12,-66 0,-70 Q12,-66 22,-76" stroke={ddS} strokeWidth={4} fill="none" strokeLinecap="round" />
        <ellipse cx={L * 10} cy={-108} rx={5} ry={14} fill={lS} opacity={0.5} />
        {/* mund */}
        <path d={`M-34,${-40 + sad * 4} Q0,${-48 + sad * 6} 34,${-40 + sad * 4}`} stroke="#5a2418" strokeWidth={5} fill="none" strokeLinecap="round" />
        {mouthOpen > 0.05 && <ellipse cx={0} cy={-36} rx={18} ry={8 * mouthOpen} fill="#2a0c08" />}
        <path d={`M-26,-34 Q0,-22 26,-34`} stroke={fem ? "#a8443a" : dS} strokeWidth={fem ? 7 : 4} fill="none" strokeLinecap="round" opacity={0.7} />
        {fem && <path d="M-10,-30 Q0,-27 10,-30" stroke="#fff" strokeWidth={2} opacity={0.5} />}
        {/* hår foran */}
        {look.hair === "bun" && <path d={`M${-headW - 4},-170 C${-headW - 14},-300 ${headW + 14},-312 ${headW + 4},-170 C${headW - 10},-250 40,-272 0,-262 C-50,-272 ${-headW + 10},-250 ${-headW - 4},-170Z`} fill={hc} />}
        {look.hair === "pony" && <path d={`M${-headW - 4},-160 C${-headW - 14},-310 ${headW + 14},-316 ${headW + 4},-160 C${headW - 6},-240 30,-262 -10,-258 C-60,-262 ${-headW + 6},-240 ${-headW - 4},-160Z`} fill={hc} />}
        {look.hair === "fade" && <path d={`M${-headW - 2},-205 C${-headW - 4},-318 ${headW + 4},-318 ${headW + 2},-205 C${headW - 10},-262 50,-282 0,-280 C-50,-282 ${-headW + 10},-262 ${-headW - 2},-205Z`} fill={hc} />}
        {(look.hair === "bun" || look.hair === "pony" || look.hair === "fade") && (
          <path d={`M-60,-284 C-20,-298 30,-298 70,-280`} stroke={lH} strokeWidth={6} fill="none" opacity={0.35} />
        )}
        {look.hair === "scarf" && (
          <g>
            <path d={`M${-headW - 22},-170 C${-headW - 30},-330 ${headW + 30},-330 ${headW + 22},-170 C${headW},-260 50,-280 0,-276 C-50,-280 ${-headW},-260 ${-headW - 22},-170Z`} fill={hexMix(look.hairC, 0.12)} />
            <path d={`M-90,-292 C-30,-312 40,-312 96,-288`} stroke="#fff" strokeWidth={5} fill="none" opacity={0.18} />
          </g>
        )}
        {look.hair === "hood" && <path d={`M${-headW - 30},-150 C${-headW - 40},-340 ${headW + 40},-340 ${headW + 30},-150 C${headW + 10},-280 40,-300 0,-298 C-40,-300 ${-headW - 10},-280 ${-headW - 30},-150Z`} fill={top} />}
        {/* tåre */}
        {tear > 0 && (
          <g opacity={tear < 0.05 ? tear * 20 : 1}>
            <path d={`M-58,-140 L-60,${tearY}`} stroke="#d9ecff" strokeWidth={3} opacity={0.5} />
            <ellipse cx={-60} cy={tearY} rx={6} ry={9} fill="#e8f4ff" />
            <circle cx={-62} cy={tearY - 3} r={2} fill="#fff" />
          </g>
        )}
        {/* rim-lys */}
        <path d={face} fill="none" stroke={rim} strokeWidth={4} opacity={0.4} transform={`translate(${-L * 3},0)`} />
      </g>
    </g>
  );
};
