import React from "react";

/**
 * Forfra-buster i centimeter. (0,0) = hovedets midte. Hovedet er ca. 23 cm højt.
 * HAM: 21 år, kasket bagfra, solbriller om dagen, hvid t-shirt, guldkæde, let skægstubb.
 * HENDE: langt mørkt bølget hår (blæser i vinden), guld-creoler, glossy læber, koral top.
 * Udtryk: smile 0..1, talk 0..1, look -1..1 (øjne), tilt (grader), blinkSeed.
 */
type Expr = {
  t: number;
  smile?: number;
  talk?: number;
  look?: number;
  tilt?: number;
  blinkSeed?: number;
  rim?: string;
  rimK?: number;
};


const blinkAt = (t: number, seed: number) => {
  const bp = (t + seed) % 3.3;
  return bp < 0.13 ? Math.sin((bp / 0.13) * Math.PI) : 0;
};

/** Mund med overlæbe, underlæbe, tænder ved smil, mundvige der løftes */
const Mouth: React.FC<{ y: number; w: number; smile: number; talk: number; lip: string; lipD: string; gloss?: boolean; full?: number }> = ({ y, w, smile, talk, lip, lipD, gloss = false, full = 1 }) => {
  const mw = w * (1 + smile * 0.22);
  const corner = y - smile * 0.9;
  const open = talk * 1.5 + smile * 0.9;
  const upC = y - 0.55 * full; // overlæbens top (cupid)
  const lowC = y + (0.9 + open) * full + open * 0.6;
  const teeth = smile > 0.35 || talk > 0.25;
  const mouthOpenPath = `M${-mw},${corner} Q0,${y - 0.1} ${mw},${corner} Q0,${y + open * 1.6 + 0.2} ${-mw},${corner}Z`;
  return (
    <g>
      {/* mundåbning */}
      {(teeth || talk > 0.05) && <path d={mouthOpenPath} fill="#3a0d10" />}
      {teeth && (
        <path d={`M${-mw * 0.82},${corner + 0.15} Q0,${y + 0.1} ${mw * 0.82},${corner + 0.15} Q0,${y + 0.15 + Math.min(1.1, open * 0.8)} ${-mw * 0.82},${corner + 0.15}Z`} fill="#f7f4ee" />
      )}
      {/* overlæbe med cupidbue */}
      <path
        d={`M${-mw},${corner} C${-mw * 0.6},${upC + 0.2} ${-mw * 0.25},${upC - 0.15} 0,${upC + 0.25} C${mw * 0.25},${upC - 0.15} ${mw * 0.6},${upC + 0.2} ${mw},${corner} Q0,${y - 0.05 + (teeth ? -0.1 : 0.15)} ${-mw},${corner}Z`}
        fill={lip}
      />
      {/* underlæbe: fra mundvig til mundvig under åbningen */}
      <path
        d={`M${-mw * 0.92},${corner + 0.1} Q0,${y + open * 1.6 + 0.25} ${mw * 0.92},${corner + 0.1} Q0,${lowC + 0.4} ${-mw * 0.92},${corner + 0.1}Z`}
        fill={lipD}
      />
      {gloss && (
        // glans midt på underlæben: kurvens faktiske midte = (start + kontrolpunkt)/2
        <ellipse cx={0.3} cy={(corner + 0.1 + (lowC + 0.4)) / 2 - 0.05 + (y + open * 1.6 + 0.25 - corner) * 0.25} rx={mw * 0.28} ry={0.22} fill="#fff" opacity={0.75} />
      )}
      {smile > 0.3 && (
        <g stroke="#000" strokeOpacity={0.18} strokeWidth={0.28} fill="none">
          <path d={`M${-mw - 0.5},${corner - 1.3} Q${-mw - 0.9},${corner} ${-mw - 0.3},${corner + 0.7}`} />
          <path d={`M${mw + 0.5},${corner - 1.3} Q${mw + 0.9},${corner} ${mw + 0.3},${corner + 0.7}`} />
        </g>
      )}
    </g>
  );
};

const Eye: React.FC<{ x: number; y: number; open: number; look: number; iris: string; lashes?: boolean; smile: number }> = ({ x, y, open, look, iris, lashes = false, smile }) => {
  const sq = 1 - smile * 0.28; // smil = kinderne løfter, øjnene knibes lidt
  const o = Math.max(0.06, open * sq);
  const s = Math.sign(x);
  return (
    <g transform={`translate(${x},${y})`}>
      <g transform={`scale(1,${o})`}>
        <path d="M-1.75,0 Q0,-1.15 1.75,0 Q0,0.95 -1.75,0Z" fill="#f6f1ea" />
        <circle cx={look * 0.5} cy={0} r={0.78} fill={iris} />
        <circle cx={look * 0.5} cy={0} r={0.36} fill="#080404" />
        <circle cx={look * 0.5 + 0.3} cy={-0.3} r={0.2} fill="#fff" />
      </g>
      {/* øvre øjenlåg/vippelinje */}
      <path d={`M-1.9,${0.05} Q0,${-1.2 * o - 0.05} 1.9,${0.05}`} stroke="#140a08" strokeWidth={lashes ? 0.42 : 0.28} fill="none" strokeLinecap="round" />
      {lashes && <path d={`M${s * 1.75},0 L${s * 2.45},-0.55`} stroke="#140a08" strokeWidth={0.3} strokeLinecap="round" />}
      {lashes &&
        [-1.2, -0.5, 0.2, 0.9].map((lx, i) => (
          <path key={i} d={`M${lx},${-0.9 * o} l${lx * 0.15 + s * 0.1},-0.45`} stroke="#140a08" strokeWidth={0.16} />
        ))}
      {/* øjenlågsfold */}
      <path d={`M-1.6,-1.0 Q0,-1.9 1.6,-1.0`} stroke="#000" strokeOpacity={0.14} strokeWidth={0.22} fill="none" />
      <path d={`M-1.3,0.8 Q0,1.3 1.3,0.8`} stroke="#000" strokeOpacity={0.12} strokeWidth={0.2} fill="none" />
    </g>
  );
};

export const Him: React.FC<Expr & { id: string; shades?: number; hands?: boolean; shout?: number }> = ({ id, t, smile = 0.2, talk = 0, look = 0, tilt = 0, blinkSeed = 0, rim = "#ffd08a", rimK = 0.6, shades = 0, hands = true, shout = 0 }) => {
  const skin = "#a8704c", skinD = "#7a4c30", skinL = "#c99070";
  const bl = blinkAt(t, blinkSeed);
  const face = "M0,-12 C5.2,-12 8.1,-8.8 8.1,-3 C8.1,2 7.6,5.8 5.4,8.4 C3.6,10.3 1.8,11.1 0,11.1 C-1.8,11.1 -3.6,10.3 -5.4,8.4 C-7.6,5.8 -8.1,2 -8.1,-3 C-8.1,-8.8 -5.2,-12 0,-12Z";
  return (
    <g>
      <defs>
        <linearGradient id={`${id}-sk`} x1="0" y1="0" x2="1" y2="0.25">
          <stop offset="0" stopColor={skinD} />
          <stop offset="0.35" stopColor={skin} />
          <stop offset="0.62" stopColor={skinL} />
          <stop offset="1" stopColor={skin} />
        </linearGradient>
        <linearGradient id={`${id}-tee`} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#f4f2ee" />
          <stop offset="0.6" stopColor="#d8d4cc" />
          <stop offset="1" stopColor="#9c978e" />
        </linearGradient>
        <linearGradient id={`${id}-sh`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3a2a22" />
          <stop offset="0.45" stopColor="#0c0a10" />
          <stop offset="1" stopColor="#2a1c30" />
        </linearGradient>
        <clipPath id={`${id}-fc`}>
          <path d={face} />
        </clipPath>
      </defs>
      {/* hals + overkrop (hvid t-shirt) */}
      <path d="M-5.4,6 L-5.8,19 L5.8,19 L5.4,6Z" fill={skinD} />
      <path d="M-24,70 L-25,34 C-25,26 -20,21.5 -12,20.5 L-6,19 C-3,21.5 3,21.5 6,19 L12,20.5 C20,21.5 25,26 25,34 L24,70Z" fill={`url(#${id}-tee)`} />
      <path d="M-6,19 C-3,22.2 3,22.2 6,19" stroke="#bdb8ae" strokeWidth={1.1} fill="none" />
      <path d="M-25,34 C-25,26 -20,21.5 -12,20.5" stroke={rim} strokeOpacity={rimK} strokeWidth={0.8} fill="none" />
      <path d="M8,30 Q14,40 12,60" stroke="#000" strokeOpacity={0.08} strokeWidth={2} fill="none" />
      {/* guldkæde */}
      <path d="M-6.4,19.2 Q0,29 6.4,19.2" stroke="#b8860b" strokeWidth={0.9} fill="none" />
      <path d="M-6.4,19.2 Q0,29 6.4,19.2" stroke="#ffe08a" strokeWidth={0.4} strokeDasharray="0.6 0.5" fill="none" />
      <circle cx={0} cy={24.4} r={1.1} fill="#e8b84a" stroke="#8a5a10" strokeWidth={0.25} />
      <circle cx={-0.35} cy={24} r={0.35} fill="#fff" opacity={0.9} />
      {/* hænder på rattet (rattet tegnes af bilen bagved) */}
      {hands && (
        <g>
          {[-1, 1].map((k) => (
            <g key={k}>
              <path d={`M${k * 21},29 L${k * 15},44`} stroke={skinD} strokeWidth={6} strokeLinecap="round" />
              <path d={`M${k * 21},29 L${k * 15},44`} stroke={skin} strokeWidth={4.6} strokeLinecap="round" />
              <ellipse cx={k * 14.5} cy={45.5} rx={2.6} ry={2.2} fill={skin} />
              <path d={`M${k * 12.6},45 l${k * 3.6},0.4 M${k * 12.6},46.3 l${k * 3.6},0.3`} stroke={skinD} strokeWidth={0.25} />
            </g>
          ))}
        </g>
      )}
      {/* hoved */}
      <g transform={`rotate(${tilt},0,10)`}>
        <ellipse cx={-8.1} cy={-1.5} rx={1.3} ry={2.5} fill={skinD} />
        <ellipse cx={8.1} cy={-1.5} rx={1.3} ry={2.5} fill={skin} />
        <path d={face} fill={rim} opacity={rimK} transform="translate(0.45,-0.2)" />
        <path d={face} fill={`url(#${id}-sk)`} />
        <g clipPath={`url(#${id}-fc)`}>
          {/* skægstubb langs kæben */}
          <path d="M-8.2,1 C-7.6,6.5 -3.5,11.2 0,11.2 C3.5,11.2 7.6,6.5 8.2,1 C6.5,4.5 4,5.3 2,4.6 C0.8,4.3 -0.8,4.3 -2,4.6 C-4,5.3 -6.5,4.5 -8.2,1Z" fill="#2a1a12" opacity={0.42} />
          <ellipse cx={-5.2} cy={2.3} rx={2.2} ry={1.5} fill="#c0503a" opacity={0.1} />
          <ellipse cx={4} cy={-7} rx={3} ry={2} fill="#fff" opacity={0.08} />
        </g>
        {/* bryn */}
        <path d="M-5.4,-5.1 Q-3.3,-6.1 -1.1,-5.3" stroke="#140c08" strokeWidth={0.8} fill="none" strokeLinecap="round" />
        <path d="M5.4,-5.1 Q3.3,-6.1 1.1,-5.3" stroke="#140c08" strokeWidth={0.8} fill="none" strokeLinecap="round" />
        {shades < 0.99 && (
          <g opacity={1 - shades}>
            <Eye x={-3.2} y={-2.3} open={1 - bl * 0.95} look={look} iris="#3a2414" smile={smile} />
            <Eye x={3.2} y={-2.3} open={1 - bl * 0.95} look={look} iris="#3a2414" smile={smile} />
          </g>
        )}
        {/* næse */}
        <path d="M0.4,-2.2 Q1.2,1.2 1.4,2.7 Q0.6,3.4 -0.6,3.1" stroke={skinD} strokeWidth={0.45} fill="none" strokeLinecap="round" />
        <ellipse cx={-1.1} cy={3.3} rx={0.65} ry={0.35} fill="#000" opacity={0.28} />
        <ellipse cx={1.2} cy={3.3} rx={0.65} ry={0.35} fill="#000" opacity={0.28} />
        <path d="M0.3,-1.5 L0.6,2" stroke="#fff" strokeOpacity={0.18} strokeWidth={0.35} />
        <Mouth y={6.3} w={2.7} smile={smile} talk={Math.max(talk, shout * 1.6)} lip="#7a3e30" lipD="#8c4a3a" full={0.8} />
        {/* kasket bagfra */}
        <path d="M-8.7,-4.4 C-9.6,-13.4 -5,-16 0,-16.1 C5,-16 9.6,-13.4 8.7,-4.4 C5.2,-6.4 -5.2,-6.4 -8.7,-4.4Z" fill="#14161c" />
        <path d="M-8.7,-4.4 C-9.6,-13.4 -5,-16 0,-16.1" stroke={rim} strokeOpacity={rimK * 0.8} strokeWidth={0.5} fill="none" />
        <path d="M-6,-12.8 C-3,-14.6 3,-14.6 6,-12.8" stroke="#3a3e4a" strokeWidth={0.5} fill="none" opacity={0.7} />
        {/* lukke-åbningen i panden + justeringsstrop */}
        <path d="M-2.4,-5.95 C-2.2,-8.8 2.2,-8.8 2.4,-5.95Z" fill="#120a08" />
        <path d="M-2.6,-8.3 L2.6,-8.3" stroke="#2a2c34" strokeWidth={0.8} />
        <rect x={-0.7} y={-8.8} width={1.4} height={1} rx={0.2} fill="#b8b4aa" />
        <path d="M0,-16.1 L0,-12" stroke="#000" strokeOpacity={0.3} strokeWidth={0.25} />
        <circle cx={0} cy={-16} r={0.5} fill="#2a2c34" />
        {/* solbriller */}
        {shades > 0.01 && (
          <g opacity={shades}>
            {[-1, 1].map((k) => (
              <g key={k}>
                <path d={`M${k * 0.9},-3.8 L${k * 6.4},-4 Q${k * 6.8},-0.2 ${k * 4.8},0.6 Q${k * 2.4},1.2 ${k * 1.2},-0.4Z`} fill={`url(#${id}-sh)`} stroke="#0a0a0a" strokeWidth={0.35} />
                <path d={`M${k * 2},-3.2 L${k * 4.4},-3.3 L${k * 2.6},-0.4Z`} fill="#fff" opacity={0.22} />
              </g>
            ))}
            <path d="M-0.9,-3.6 Q0,-4.2 0.9,-3.6" stroke="#0a0a0a" strokeWidth={0.5} fill="none" />
            <path d="M-6.4,-3.9 L-8.2,-3.4 M6.4,-3.9 L8.2,-3.4" stroke="#0a0a0a" strokeWidth={0.5} />
          </g>
        )}
      </g>
    </g>
  );
};

export const Her: React.FC<
  Expr & {
    id: string;
    wind?: number; // 0..1 hår blæser mod skærm-venstre
    armsUp?: number; // 0..1 (dans i soltaget)
    sway?: number; // -1..1 kroppen svajer
    glitter?: number; // 0..1 huden glinser
    sweat?: number; // 0..1 sved-dråber
    lean?: number; // 0..1 hovedet mod hans skulder (skærm-højre)
    full?: boolean; // helfigur (står på fortovet)
    wave?: number; // 0..1 vinker
  }
> = ({ full = false, wave = 0, id, t, smile = 0.3, talk = 0, look = 0, tilt = 0, blinkSeed = 1.3, rim = "#ffcf8a", rimK = 0.6, wind = 0, armsUp = 0, sway = 0, glitter = 0, sweat = 0, lean = 0 }) => {
  const skin = "#d39a74", skinD = "#a8704e", skinL = "#eab894";
  const hair = "#1c120e", hairL = "#4a2e22";
  const bl = blinkAt(t, blinkSeed);
  const face = "M0,-11.6 C4.9,-11.6 7.6,-8.4 7.6,-3 C7.6,1.8 6.6,5.5 4.4,8.2 C3,9.8 1.5,10.6 0,10.6 C-1.5,10.6 -3,9.8 -4.4,8.2 C-6.6,5.5 -7.6,1.8 -7.6,-3 C-7.6,-8.4 -4.9,-11.6 0,-11.6Z";
  const w = wind;
  const fl = (k: number) => Math.sin(t * 9 + k * 1.7) * w * 1.6 + Math.sin(t * 15 + k) * w * 0.7;
  const swx = sway * 3;
  // armene (soltags-dans): skulder → albue → hånd
  const arm = (k: number) => {
    const up = armsUp;
    if (full && up < 0.02) {
      const wv = k === 1 ? wave : 0;
      const sx = k * 15.5, sy = 24;
      const ex = k * (18.5 + wv * 6), ey = 47 - wv * 22;
      const hx = k * (17 + wv * 9) + Math.sin(t * 12) * 3 * wv, hy = 70 - wv * 60;
      return { sx, sy, ex, ey, hx, hy };
    }
    const ph = Math.sin(t * Math.PI * 2.05 + k * 0.8);
    const sx = k * 15.5 + swx * 0.6, sy = 24;
    const ex = k * (24 - up * 4) + ph * 1.5 * up + swx, ey = 40 - up * 34;
    const hx = k * (14 - up * 6) + ph * 4 * up + swx * 1.4, hy = 52 - up * 74 + Math.cos(t * 4.1 + k) * up * 2;
    return { sx, sy, ex, ey, hx, hy };
  };
  return (
    <g transform={`translate(${swx * 0.5},0) rotate(${sway * 4},0,40)`}>
      <defs>
        <linearGradient id={`${id}-sk`} x1="0" y1="0" x2="1" y2="0.2">
          <stop offset="0" stopColor={skinD} />
          <stop offset="0.38" stopColor={skin} />
          <stop offset="0.6" stopColor={skinL} />
          <stop offset="1" stopColor={skin} />
        </linearGradient>
        <linearGradient id={`${id}-hr`} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor={hairL} />
          <stop offset="0.5" stopColor={hair} />
          <stop offset="1" stopColor="#0a0605" />
        </linearGradient>
        <linearGradient id={`${id}-top`} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#ff8a6a" />
          <stop offset="0.55" stopColor="#e8553e" />
          <stop offset="1" stopColor="#8a2a22" />
        </linearGradient>
        <clipPath id={`${id}-fc`}>
          <path d={face} />
        </clipPath>
      </defs>
      {/* bag-hår: stort, bølget, blæser mod venstre */}
      <path
        d={`M-8.5,-6 C${-12 - w * 6},-4 ${-14 - w * 12},8 ${-15 - w * 16 + fl(1)},20 C${-14 - w * 11 + fl(2)},32 ${-10 - w * 12 + fl(3)},40 ${-6 - w * 10},42 L${6 - w * 6},42 C${10 - w * 4 + fl(4) * 0.5},38 ${13 - w * 2},30 ${12.5 - w * 1},20 C12,8 12,-2 8.5,-6 C6,-14 -6,-14 -8.5,-6Z`}
        fill={`url(#${id}-hr)`}
      />
      {w > 0.05 &&
        [0, 1, 2, 3, 4, 5, 6].map((i) => (
          <path
            key={i}
            d={`M${-10 - i},${-4 + i * 5} C${-16 - w * 8 + fl(i)},${2 + i * 6} ${-20 - w * 12 + fl(i + 2)},${8 + i * 6} ${-26 - w * 14 + fl(i + 4)},${4 + i * 7}`}
            stroke={i % 2 ? hairL : hair}
            strokeWidth={1.1 - i * 0.12}
            fill="none"
            strokeLinecap="round"
            opacity={0.55 * w}
          />
        ))}
      {/* arme (bag krop når nede, oppe ved dans) */}
      {full && <HerLegs t={t} skin={skin} skinD={skinD} />}
      {(armsUp > 0.02 || full) &&
        [-1, 1].map((k) => {
          const a = arm(k);
          return (
            <g key={k}>
              <path d={`M${a.sx},${a.sy} L${a.ex},${a.ey}`} stroke={skinD} strokeWidth={5.8} strokeLinecap="round" />
              <path d={`M${a.sx},${a.sy} L${a.ex},${a.ey}`} stroke={skin} strokeWidth={4.4} strokeLinecap="round" />
              <path d={`M${a.ex},${a.ey} L${a.hx},${a.hy}`} stroke={skinD} strokeWidth={4.4} strokeLinecap="round" />
              <path d={`M${a.ex},${a.ey} L${a.hx},${a.hy}`} stroke={skin} strokeWidth={3.2} strokeLinecap="round" />
              <path d={`M${a.ex + k * 0.8},${a.ey} L${a.hx + k * 0.6},${a.hy}`} stroke={rim} strokeOpacity={rimK * 0.6} strokeWidth={0.5} strokeLinecap="round" />
              <ellipse cx={a.hx} cy={a.hy - 1.6} rx={1.7} ry={2.4} fill={skin} />
              {/* armbånd */}
              <path d={`M${a.hx - 2},${a.hy + 1.5} L${a.hx + 2},${a.hy + 1.8}`} stroke="#e8b84a" strokeWidth={0.6} />
            </g>
          );
        })}
      {/* hals, skuldre, top med tynde stropper */}
      <path d="M-4.4,6 L-4.8,19 L4.8,19 L4.4,6Z" fill={skinD} />
      <path d="M-15,70 C-16,58 -18.5,44 -19,32 C-19.5,25 -15,21.5 -9.5,20.4 L-4.6,18.6 C-2,20.6 2,20.6 4.6,18.6 L9.5,20.4 C15,21.5 19.5,25 19,32 C18.5,44 16,58 15,70Z" fill={`url(#${id}-sk)`} />
      <path d="M-20.5,32 C-20.5,25 -16,21 -10,20" stroke={rim} strokeOpacity={rimK} strokeWidth={0.7} fill="none" />
      <path d="M-15.5,31 C-9,29 -4,34 0,34 C4,34 9,29 15.5,31 C16.5,44 15.6,58 15,70 L-15,70 C-15.6,58 -16.5,44 -15.5,31Z" fill={`url(#${id}-top)`} />
      <path d="M-11.5,30.5 L-11,21 M11.5,30.5 L11,21" stroke="#c8402e" strokeWidth={0.6} />
      <path d="M-4,32.4 Q0,34.6 4,32.4" stroke="#000" strokeOpacity={0.18} strokeWidth={0.5} fill="none" />
      {/* kraveben + halskæde */}
      <path d="M-9,22.5 Q-5,23.8 -1.5,22.6 M9,22.5 Q5,23.8 1.5,22.6" stroke={skinD} strokeOpacity={0.6} strokeWidth={0.4} fill="none" />
      <path d="M-4.4,18.8 Q0,24.5 4.4,18.8" stroke="#e8c46a" strokeWidth={0.3} fill="none" />
      <circle cx={0} cy={22.2} r={0.55} fill="#fff4c8" />
      {/* glimmer på huden */}
      {glitter > 0.01 &&
        Array.from({ length: 14 }).map((_, i) => {
          const gx = ((i * 37) % 34) - 17, gy = 21 + ((i * 53) % 13);
          const tw = Math.max(0, Math.sin(t * 7 + i * 2.1));
          const r = 0.25 + tw * 0.9 * glitter;
          return (
            <g key={i} opacity={glitter * (0.3 + tw * 0.7)}>
              <path d={`M${gx - r * 2.4},${gy} L${gx + r * 2.4},${gy} M${gx},${gy - r * 2.4} L${gx},${gy + r * 2.4}`} stroke="#fff6d8" strokeWidth={0.18} />
              <circle cx={gx} cy={gy} r={r * 0.5} fill="#fff" />
            </g>
          );
        })}
      {/* sved-dråber der løber */}
      {sweat > 0.01 &&
        Array.from({ length: 6 }).map((_, i) => {
          const gx = [-13, -6, 8, 14, -2, 3][i], gy0 = [22, 24, 23, 25, 20, -2][i];
          const fall = ((t * (0.6 + i * 0.13) + i * 0.37) % 1) * 7;
          return (
            <g key={i} opacity={sweat}>
              <path d={`M${gx},${gy0 + fall - 1.2} Q${gx + 0.55},${gy0 + fall} ${gx},${gy0 + fall + 0.6} Q${gx - 0.55},${gy0 + fall} ${gx},${gy0 + fall - 1.2}Z`} fill="#fff" opacity={0.55} />
              <circle cx={gx - 0.15} cy={gy0 + fall - 0.1} r={0.18} fill="#fff" />
            </g>
          );
        })}
      {/* hoved */}
      <g transform={`rotate(${tilt + lean * 9},0,10) translate(${lean * 1.5},${lean * 0.8})`}>
        <path d={face} fill={rim} opacity={rimK} transform="translate(-0.45,-0.2)" />
        <path d={face} fill={`url(#${id}-sk)`} />
        <g clipPath={`url(#${id}-fc)`}>
          <ellipse cx={-4.6} cy={2.6} rx={2.3} ry={1.4} fill="#e0707a" opacity={0.12 + smile * 0.08} />
          <ellipse cx={4.6} cy={2.6} rx={2.3} ry={1.4} fill="#e0707a" opacity={0.12 + smile * 0.08} />
          <ellipse cx={3.6} cy={0.4} rx={1.1} ry={0.45} fill="#fff" opacity={0.1 + glitter * 0.25} />
          
          <path d="M-7.8,4 C-6,9 -3,10.7 0,10.7 C3,10.7 6,9 7.8,4 C5,8 2.5,9 0,9 C-2.5,9 -5,8 -7.8,4Z" fill="#000" opacity={0.08} />
        </g>
        {/* øjenskygge */}
        <ellipse cx={-3.1} cy={-3.1} rx={2.1} ry={0.9} fill="#8a4a5a" opacity={0.25} />
        <ellipse cx={3.1} cy={-3.1} rx={2.1} ry={0.9} fill="#8a4a5a" opacity={0.25} />
        <Eye x={-3.1} y={-2.3} open={1 - bl * 0.95} look={look} iris="#4a2a16" lashes smile={smile} />
        <Eye x={3.1} y={-2.3} open={1 - bl * 0.95} look={look} iris="#4a2a16" lashes smile={smile} />
        <path d="M-5.2,-5.4 Q-3.4,-6.7 -1.2,-5.7" stroke="#1a0e0a" strokeWidth={0.5} fill="none" strokeLinecap="round" />
        <path d="M5.2,-5.4 Q3.4,-6.7 1.2,-5.7" stroke="#1a0e0a" strokeWidth={0.5} fill="none" strokeLinecap="round" />
        {/* næse */}
        <path d="M0.3,-1.6 Q0.9,1.4 1,2.4 Q0.4,3 -0.5,2.8" stroke={skinD} strokeWidth={0.35} fill="none" strokeLinecap="round" />
        <ellipse cx={-0.8} cy={2.95} rx={0.45} ry={0.25} fill="#000" opacity={0.22} />
        <ellipse cx={0.9} cy={2.95} rx={0.45} ry={0.25} fill="#000" opacity={0.22} />
        <ellipse cx={0.35} cy={0.6} rx={0.22} ry={1.4} fill="#fff" opacity={0.28} />
        <Mouth y={5.9} w={2.4} smile={smile} talk={talk} lip="#b8404a" lipD="#c8505a" gloss full={1.15} />
        {/* creoler */}
        {[-1, 1].map((k) => {
          const sw = Math.sin(t * 6 + k) * 4 * (0.3 + w);
          return (
            <g key={k} transform={`rotate(${sw},${k * 7.4},0.5)`}>
              <ellipse cx={k * 7.6} cy={3.6} rx={1.5} ry={2.4} fill="none" stroke="#c8962a" strokeWidth={0.55} />
              <ellipse cx={k * 7.6} cy={3.6} rx={1.5} ry={2.4} fill="none" stroke="#ffe7a0" strokeWidth={0.2} strokeDasharray="1.2 5" />
              <circle cx={k * 7.6 - k * 1.2} cy={2.2} r={0.3 + Math.max(0, Math.sin(t * 5 + k * 2)) * 0.35} fill="#fff" />
            </g>
          );
        })}
        {/* for-hår: midterskilning, gardiner om ansigtet */}
        <path
          d={`M0,-12.3 C-5,-12.6 -8.6,-9.5 -8.9,-4 C-9.2,1 ${-9 - w * 1.5 + fl(5) * 0.3},7 ${-8.6 - w * 2},12 L${-7.4 - w * 1.4},12 C-7.4,6 -7.2,0 -6.4,-4.5 C-5.6,-8.4 -3,-10.4 0,-10.6Z`}
          fill={`url(#${id}-hr)`}
        />
        <path
          d={`M0,-12.3 C5,-12.6 8.6,-9.5 8.9,-4 C9.2,1 ${9 - w * 0.6},7 ${8.6 - w * 0.6},12 L${7.4 - w * 0.6},12 C7.4,6 7.2,0 6.4,-4.5 C5.6,-8.4 3,-10.4 0,-10.6Z`}
          fill={`url(#${id}-hr)`}
        />
        <path d="M-1,-12 C-4,-11.5 -6.6,-9 -7.4,-4" stroke="#7a5040" strokeWidth={0.35} fill="none" opacity={0.7} />
        <path d="M1,-12 C4,-11.5 6.6,-9 7.4,-4" stroke={rim} strokeOpacity={rimK * 0.6} strokeWidth={0.35} fill="none" />
        {sweat > 0.01 && <path d="M5.2,-7.5 q0.4,0.7 0,1.1 q-0.4,-0.4 0,-1.1Z" fill="#fff" opacity={sweat * 0.8} />}
      </g>
    </g>
  );
};

const HerLegs: React.FC<{ t: number; skin: string; skinD: string }> = ({ skin, skinD }) => (
  <g>
    {[-1, 1].map((k) => (
      <g key={k}>
        <path d={`M${k * 6.5},74 L${k * 6},112 L${k * 5.6},148`} stroke={skinD} strokeWidth={8} strokeLinecap="round" fill="none" />
        <path d={`M${k * 6.5},74 L${k * 6},112 L${k * 5.6},148`} stroke={skin} strokeWidth={6.4} strokeLinecap="round" fill="none" />
        <path d={`M${k * 2},148 C${k * 2},144 ${k * 10},144 ${k * 10.5},149 L${k * 10.5},154 L${k * 1.5},154Z`} fill="#f4f2ee" />
        <rect x={k > 0 ? 1.5 : -10.5} y={152.5} width={9} height={1.8} fill="#c8c4bc" />
      </g>
    ))}
    {/* denim-shorts */}
    <path d="M-15,62 L15,62 L16.5,80 L1.2,81 L0,74 L-1.2,81 L-16.5,80Z" fill="#4a6a9a" />
    <path d="M-15,62 L15,62 L15.2,65 L-15.2,65Z" fill="#3a5a8a" />
    <path d="M-16.5,80 L-1.2,81 M16.5,80 L1.2,81" stroke="#c8d4e8" strokeWidth={0.6} />
  </g>
);
