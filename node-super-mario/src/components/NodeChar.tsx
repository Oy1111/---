import React from "react";
import { random } from "remotion";

/**
 * Node som tegnet karakter (ud fra fotoet: kort fade med tyk top, solbrun hud, stort smil,
 * mørk oliven windbreaker med hætte og lynlås, guldur, tatovering på håndleddet) + skæg der kan gro.
 * Koordinater: hovedets midte = (0,0). Bust fylder ca. x −300..300, y −190..620.
 */
export type BustProps = {
  beard?: number; // 0 = stubbe, 1 = fuldt skæg
  smile?: number; // 0..1
  talk?: number; // 0..1 mund åben
  blink?: number; // 0..1 lukket
  look?: number; // −1..1 øjne til siden
  tilt?: number; // grader
  watch?: number; // 0..1 underarm med guldur løftes op i billedet
  rimL?: string;
  rimR?: string;
  id?: string;
};

const SK = { hi: "#e8b48a", mid: "#c98558", lo: "#8c5232", deep: "#5a3020" };
const HAIR = { a: "#1b1410", b: "#2c2019", hi: "#5a4535" };
const JK = { a: "#2f362c", b: "#20251e", c: "#141712", hi: "#56604f" };
const GOLD = { a: "#fff1b8", b: "#f2c24f", c: "#b07d1c", d: "#6e4a0c" };

const Watch: React.FC<{ x: number; y: number; s?: number; r?: number; t?: number }> = ({ x, y, s = 1, r = 0, t = 0 }) => (
  <g transform={`translate(${x},${y}) rotate(${r}) scale(${s})`}>
    {/* lænke */}
    {[-3, -2, -1, 1, 2, 3].map((i) => (
      <g key={i}>
        <rect x={-30} y={i * 13 - 6 + (i > 0 ? 18 : -18)} width={60} height={12} rx={3} fill="url(#gGold)" stroke={GOLD.d} strokeWidth={1.5} />
        <rect x={-10} y={i * 13 - 6 + (i > 0 ? 18 : -18)} width={20} height={12} fill={GOLD.a} opacity={0.45} />
      </g>
    ))}
    {/* kasse */}
    <circle r={34} fill="url(#gGold)" stroke={GOLD.d} strokeWidth={2} />
    {Array.from({ length: 24 }).map((_, i) => (
      <line key={i} x1={0} y1={-30} x2={0} y2={-25} stroke={GOLD.d} strokeWidth={2} transform={`rotate(${i * 15})`} />
    ))}
    <circle r={24} fill="#f6efe0" stroke={GOLD.c} strokeWidth={2} />
    {Array.from({ length: 12 }).map((_, i) => (
      <rect key={i} x={-1.5} y={-21} width={3} height={i % 3 === 0 ? 7 : 4} fill="#2a2a2a" transform={`rotate(${i * 30})`} />
    ))}
    <line x1={0} y1={0} x2={0} y2={-15} stroke="#111" strokeWidth={3} strokeLinecap="round" transform={`rotate(${t * 30})`} />
    <line x1={0} y1={0} x2={0} y2={-20} stroke="#111" strokeWidth={2} strokeLinecap="round" transform={`rotate(${t * 360})`} />
    <circle r={3} fill={GOLD.c} />
    <ellipse cx={-10} cy={-14} rx={10} ry={5} fill="#fff" opacity={0.55} transform="rotate(-30)" />
  </g>
);

export const Defs: React.FC<{ id: string; rimL: string; rimR: string }> = ({ id, rimL, rimR }) => (
  <defs>
    <radialGradient id={`skin${id}`} cx="0.42" cy="0.38" r="0.75">
      <stop offset="0" stopColor={SK.hi} />
      <stop offset="0.55" stopColor={SK.mid} />
      <stop offset="1" stopColor={SK.lo} />
    </radialGradient>
    <linearGradient id={`neck${id}`} x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor={SK.deep} />
      <stop offset="1" stopColor={SK.lo} />
    </linearGradient>
    <linearGradient id={`hair${id}`} x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor={HAIR.b} />
      <stop offset="1" stopColor={HAIR.a} />
    </linearGradient>
    <linearGradient id={`fade${id}`} x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor={HAIR.a} stopOpacity={0.95} />
      <stop offset="0.6" stopColor={HAIR.a} stopOpacity={0.45} />
      <stop offset="1" stopColor={HAIR.a} stopOpacity={0} />
    </linearGradient>
    <linearGradient id={`jk${id}`} x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor={JK.a} />
      <stop offset="0.6" stopColor={JK.b} />
      <stop offset="1" stopColor={JK.c} />
    </linearGradient>
    <linearGradient id={`beard${id}`} x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#2a1d15" />
      <stop offset="1" stopColor="#150e0a" />
    </linearGradient>
    <linearGradient id={`rimL${id}`} x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor={rimL} stopOpacity={0.95} />
      <stop offset="0.18" stopColor={rimL} stopOpacity={0} />
    </linearGradient>
    <linearGradient id={`rimR${id}`} x1="1" y1="0" x2="0" y2="0">
      <stop offset="0" stopColor={rimR} stopOpacity={0.95} />
      <stop offset="0.18" stopColor={rimR} stopOpacity={0} />
    </linearGradient>
    <linearGradient id="gGold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor={GOLD.a} />
      <stop offset="0.35" stopColor={GOLD.b} />
      <stop offset="0.7" stopColor={GOLD.c} />
      <stop offset="1" stopColor={GOLD.b} />
    </linearGradient>
    <filter id={`soft${id}`} x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="6" />
    </filter>
    <filter id={`soft2${id}`} x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.2" />
    </filter>
  </defs>
);

const FACE = "M -95 -50 C -100 10, -90 66, -60 100 C -38 126, 38 126, 60 100 C 90 66, 100 10, 95 -50 C 90 -122, 52 -150, 0 -150 C -52 -150, -90 -122, -95 -50 Z";

export const NodeBust: React.FC<BustProps> = ({ beard = 0, smile = 1, talk = 0, blink = 0, look = 0, tilt = 0, watch = 0, rimL = "#ffb347", rimR = "#4fd8ff", id = "b" }) => {
  const bl = Math.min(1, Math.max(0, beard));
  const len = 8 + bl * 58; // skæggets længde under hagen
  const mo = Math.max(0, talk);
  const sm = smile;
  const eyeOpen = Math.max(0.05, 1 - blink) * (1 - sm * 0.28);
  const lx = look * 5;
  // skæg-kontur: følger kæben og forlænges nedad
  const beardPath = `M -97 -6 C -96 40, -86 ${70 + len * 0.35}, -62 ${102 + len * 0.6} C -40 ${128 + len}, 40 ${128 + len}, 62 ${102 + len * 0.6} C 86 ${70 + len * 0.35}, 96 40, 97 -6 L 86 -4 C 82 30, 72 46, 50 52 C 30 58, -30 58, -50 52 C -72 46, -82 30, -86 -4 Z`;
  const strands = Math.round(20 + bl * 110);
  return (
    <g>
      <Defs id={id} rimL={rimL} rimR={rimR} />
      {/* ---------- KROP ---------- */}
      {/* hætte bag nakken */}
      <path d="M -150 150 C -190 90, -150 40, -90 60 L 90 60 C 150 40, 190 90, 150 150 Z" fill={JK.b} stroke={JK.c} strokeWidth={4} />
      <path d="M -140 120 C -150 90, -120 66, -90 72 M 140 120 C 150 90, 120 66, 90 72" stroke={JK.hi} strokeWidth={5} fill="none" opacity={0.5} strokeLinecap="round" />
      <path d="M -120 140 C -60 110, 60 110, 120 140" stroke={JK.c} strokeWidth={4} fill="none" opacity={0.8} />
      <path d="M -300 640 C -310 420, -290 280, -220 225 C -170 190, -110 175, -70 160 L 70 160 C 110 175, 170 190, 220 225 C 290 280, 310 420, 300 640 Z" fill={`url(#jk${id})`} />
      {/* skulder-glans og folder */}
      <path d="M -255 290 C -225 235, -170 210, -120 200" stroke={JK.hi} strokeWidth={10} fill="none" opacity={0.55} strokeLinecap="round" filter={`url(#soft2${id})`} />
      <path d="M 120 200 C 175 210, 228 238, 255 290" stroke={JK.hi} strokeWidth={6} fill="none" opacity={0.35} strokeLinecap="round" filter={`url(#soft2${id})`} />
      {[
        "M -230 420 C -200 440, -170 445, -140 430",
        "M -250 500 C -210 525, -175 520, -150 505",
        "M 150 430 C 180 450, 215 450, 240 425",
        "M 140 520 C 180 545, 220 535, 255 510",
        "M -120 300 C -100 330, -95 360, -100 400",
        "M 110 300 C 95 340, 92 370, 100 410",
        "M -60 560 C -40 575, -20 580, -5 575",
      ].map((d, i) => (
        <g key={i}>
          <path d={d} stroke={JK.c} strokeWidth={7} fill="none" strokeLinecap="round" />
          <path d={d} stroke={JK.hi} strokeWidth={2.5} fill="none" strokeLinecap="round" opacity={0.6} transform="translate(0,-6)" />
        </g>
      ))}
      {/* ærme-sømme */}
      <path d="M -215 232 C -195 330, -200 470, -225 640" stroke={JK.c} strokeWidth={4} fill="none" strokeDasharray="10 7" opacity={0.8} />
      <path d="M 215 232 C 195 330, 200 470, 225 640" stroke={JK.c} strokeWidth={4} fill="none" strokeDasharray="10 7" opacity={0.8} />
      {/* brystlomme med klap */}
      <path d="M 70 300 L 165 292 L 168 330 L 72 338 Z" fill={JK.b} stroke={JK.c} strokeWidth={3} />
      <path d="M 72 338 L 168 330" stroke={JK.hi} strokeWidth={2} opacity={0.5} />
      <circle cx={118} cy={318} r={4} fill="#3a3f37" />
      {/* skulder-mærke (uden logo) */}
      <g transform="translate(232,300) rotate(18)">
        <path d="M -20 -14 L 20 -14 L 0 18 Z" fill="#3c4a5a" stroke="#9fb0c0" strokeWidth={2} />
        <path d="M -10 -8 L 10 -8 L 0 8 Z" fill="#9fb0c0" opacity={0.7} />
      </g>
      {/* hals */}
      <path d="M -52 80 L -58 175 L 58 175 L 52 80 Z" fill={`url(#neck${id})`} />
      <path d="M -50 105 C -20 130, 20 130, 50 105 L 52 80 L -52 80 Z" fill={SK.deep} opacity={0.6} />
      {/* krave åben i V + hættesnor */}
      <path d="M -105 150 C -80 145, -60 160, -40 190 L 0 290 L -12 300 C -60 250, -100 200, -118 165 Z" fill={JK.a} stroke={JK.c} strokeWidth={3} />
      <path d="M 105 150 C 80 145, 60 160, 40 190 L 0 290 L 12 300 C 60 250, 100 200, 118 165 Z" fill={JK.b} stroke={JK.c} strokeWidth={3} />
      <path d="M -40 190 L 0 290 L 40 190 C 20 175, -20 175, -40 190 Z" fill="#191612" />
      {/* guldkæde */}
      <path d="M -50 150 C -40 220, -15 255, 0 262 C 15 255, 40 220, 50 150" stroke="url(#gGold)" strokeWidth={9} fill="none" />
      <path d="M -50 150 C -40 220, -15 255, 0 262 C 15 255, 40 220, 50 150" stroke={GOLD.d} strokeWidth={9} fill="none" strokeDasharray="3 5" opacity={0.75} />
      {/* lynlås */}
      <path d="M 0 292 L 0 640" stroke="#0d0f0c" strokeWidth={12} />
      <path d="M 0 292 L 0 640" stroke="#8a8f88" strokeWidth={8} strokeDasharray="3 3" />
      <g transform="translate(0,300)">
        <rect x={-6} y={0} width={12} height={22} rx={3} fill="#c8ccc4" />
        <rect x={-11} y={20} width={22} height={44} rx={5} fill="#e9ece4" stroke="#7a7e76" strokeWidth={2} />
        <rect x={-5} y={30} width={10} height={22} rx={3} fill="#9aa096" />
      </g>
      {/* rim light på krop */}
      <path d="M -300 640 C -310 420, -290 280, -220 225 C -170 190, -110 175, -70 160 L 70 160 C 110 175, 170 190, 220 225 C 290 280, 310 420, 300 640 Z" fill={`url(#rimL${id})`} opacity={0.7} />
      <path d="M -300 640 C -310 420, -290 280, -220 225 C -170 190, -110 175, -70 160 L 70 160 C 110 175, 170 190, 220 225 C 290 280, 310 420, 300 640 Z" fill={`url(#rimR${id})`} opacity={0.7} />

      {/* ---------- HOVED ---------- */}
      <g transform={`rotate(${tilt})`}>
        {/* ører */}
        {[-1, 1].map((s) => (
          <g key={s} transform={`translate(${s * 96},-4) scale(${s},1)`}>
            <ellipse cx={4} cy={0} rx={18} ry={30} fill={SK.mid} />
            <path d="M 6 -18 C 16 -12, 16 10, 6 18" stroke={SK.deep} strokeWidth={4} fill="none" />
            <ellipse cx={4} cy={0} rx={18} ry={30} fill="none" stroke={SK.lo} strokeWidth={2} />
          </g>
        ))}
        <path d={FACE} fill={`url(#skin${id})`} />
        {/* kindben-skygger + kæbe */}
        <path d="M -95 -10 C -92 40, -80 70, -55 98" stroke={SK.lo} strokeWidth={18} fill="none" opacity={0.45} filter={`url(#soft${id})`} />
        <path d="M 95 -10 C 92 40, 80 70, 55 98" stroke={SK.lo} strokeWidth={22} fill="none" opacity={0.55} filter={`url(#soft${id})`} />
        <ellipse cx={-48} cy={30} rx={26} ry={14} fill="#e07a5a" opacity={0.25 + sm * 0.15} filter={`url(#soft${id})`} />
        <ellipse cx={48} cy={30} rx={26} ry={14} fill="#e07a5a" opacity={0.25 + sm * 0.15} filter={`url(#soft${id})`} />
        {/* pande-glans */}
        <ellipse cx={-20} cy={-100} rx={44} ry={16} fill="#fff" opacity={0.14} filter={`url(#soft${id})`} />
        {/* stubbe-prikker (altid) */}
        <g opacity={0.55 - bl * 0.2}>
          {Array.from({ length: 160 }).map((_, i) => {
            const a = random(`st${i}`) * Math.PI;
            const r = 0.86 + random(`sr${i}`) * 0.16;
            const x = Math.cos(a) * 92 * r;
            const y = 10 + Math.sin(a) * 112 * r;
            if (Math.abs(x) < 45 && y < 70) return null;
            return <circle key={i} cx={x} cy={y} r={1.6} fill="#2a1a12" />;
          })}
        </g>
        {/* skæg */}
        {bl > 0.02 && (
          <g opacity={Math.min(1, bl * 2.2)}>
            <path d={beardPath} fill={`url(#beard${id})`} />
            {Array.from({ length: strands }).map((_, i) => {
              const u = random(`bs${i}`) * 2 - 1;
              const x = u * 88;
              const yb = 40 + (1 - u * u) * (70 + len) * 0.95;
              const y0 = yb - 20 - random(`by${i}`) * 50;
              const curl = (random(`bc${i}`) - 0.5) * 16;
              return <path key={i} d={`M ${x} ${y0} q ${curl} ${(yb - y0) * 0.5} ${curl * 0.4} ${yb - y0}`} stroke={i % 3 ? "#3a281c" : "#0c0806"} strokeWidth={2} fill="none" opacity={0.85} strokeLinecap="round" />;
            })}
          </g>
        )}
        {/* overskæg */}
        <path d={`M -44 ${48 - sm * 2} C -30 ${34 - bl * 4}, -8 32, 0 36 C 8 32, 30 ${34 - bl * 4}, 44 ${48 - sm * 2} C 30 44, 10 44, 0 46 C -10 44, -30 44, -44 ${48 - sm * 2} Z`} fill="#24170f" opacity={0.45 + bl * 0.55} />
        {/* næse */}
        <path d="M -6 -30 C -10 0, -22 18, -18 28 C -10 36, 10 36, 18 28" stroke={SK.lo} strokeWidth={4} fill="none" strokeLinecap="round" />
        <path d="M -4 -28 C -2 -5, 4 10, 6 18" stroke={SK.lo} strokeWidth={8} fill="none" opacity={0.35} filter={`url(#soft2${id})`} />
        <ellipse cx={-3} cy={20} rx={8} ry={5} fill="#fff" opacity={0.35} />
        <ellipse cx={-11} cy={30} rx={5} ry={3} fill={SK.deep} />
        <ellipse cx={11} cy={30} rx={5} ry={3} fill={SK.deep} />
        {/* smilefolder */}
        <path d={`M -34 ${22 - sm * 2} C -50 ${45}, -50 ${62}, -42 ${76 + sm * 4}`} stroke={SK.lo} strokeWidth={3.5} fill="none" opacity={0.5 + sm * 0.4} strokeLinecap="round" />
        <path d={`M 34 ${22 - sm * 2} C 50 45, 50 62, 42 ${76 + sm * 4}`} stroke={SK.lo} strokeWidth={3.5} fill="none" opacity={0.5 + sm * 0.4} strokeLinecap="round" />
        {/* mund */}
        {(() => {
          const w = 34 + sm * 12;
          const up = 52 - sm * 6;
          const lo = up + 6 + sm * 16 + mo * 22;
          const corner = up - sm * 8;
          return (
            <g>
              <path d={`M ${-w} ${corner} C ${-w * 0.5} ${up - 3}, ${w * 0.5} ${up - 3}, ${w} ${corner} C ${w * 0.6} ${lo}, ${-w * 0.6} ${lo}, ${-w} ${corner} Z`} fill="#3a1010" />
              {/* tænder */}
              <path d={`M ${-w + 6} ${corner + 2} C ${-w * 0.5} ${up}, ${w * 0.5} ${up}, ${w - 6} ${corner + 2} C ${w * 0.5} ${up + 10 + sm * 5}, ${-w * 0.5} ${up + 10 + sm * 5}, ${-w + 6} ${corner + 2} Z`} fill="#fbf7ee" />
              {[-0.6, -0.3, 0, 0.3, 0.6].map((k) => (
                <line key={k} x1={k * w} y1={up - 2} x2={k * w * 0.96} y2={up + 8 + sm * 4} stroke="#d8cfc0" strokeWidth={1.4} />
              ))}
              {mo > 0.1 && <ellipse cx={0} cy={lo - 8} rx={w * 0.45} ry={mo * 7} fill="#b04848" opacity={0.8} />}
              <path d={`M ${-w} ${corner} C ${-w * 0.5} ${up - 5}, ${w * 0.5} ${up - 5}, ${w} ${corner}`} stroke="#6a2a20" strokeWidth={4} fill="none" strokeLinecap="round" />
              <path d={`M ${-w * 0.6} ${lo + 4} C ${-w * 0.2} ${lo + 10}, ${w * 0.2} ${lo + 10}, ${w * 0.6} ${lo + 4}`} stroke="#a0604a" strokeWidth={5} fill="none" strokeLinecap="round" opacity={bl > 0.6 ? 0.4 : 0.9} />
              <ellipse cx={0} cy={lo + 9} rx={14} ry={3} fill="#fff" opacity={0.18} />
            </g>
          );
        })()}
        {/* øjne */}
        {[-1, 1].map((s) => (
          <g key={s} transform={`translate(${s * 38},-30)`}>
            <g transform={`scale(1,${eyeOpen})`}>
              <path d="M -20 0 C -12 -12, 12 -12, 20 0 C 12 9, -12 9, -20 0 Z" fill="#f4ece2" />
              <circle cx={lx + s * 1} cy={0} r={9} fill="#5a3a22" />
              <circle cx={lx + s * 1} cy={0} r={9} fill="none" stroke="#2a180c" strokeWidth={2} />
              <circle cx={lx + s * 1} cy={0} r={4.2} fill="#0c0806" />
              <circle cx={lx + s * 1 - 3} cy={-3} r={2.6} fill="#fff" />
              <circle cx={lx + s * 1 + 3} cy={3} r={1.2} fill="#fff" opacity={0.7} />
            </g>
            <path d={`M -22 ${1 - 10 * eyeOpen} C -12 ${-14 * eyeOpen - 2}, 12 ${-14 * eyeOpen - 2}, 22 ${1 - 10 * eyeOpen}`} stroke="#1a100a" strokeWidth={4} fill="none" strokeLinecap="round" />
            <path d={`M -16 ${8 * eyeOpen + 2} C -6 ${12 * eyeOpen + 4}, 6 ${12 * eyeOpen + 4}, 16 ${8 * eyeOpen + 2}`} stroke={SK.lo} strokeWidth={2} fill="none" opacity={0.7} />
            {/* vipper */}
            {[-14, -7, 0, 7, 14].map((x) => (
              <line key={x} x1={x} y1={-9 * eyeOpen - 1} x2={x * 1.25} y2={-9 * eyeOpen - 5} stroke="#1a100a" strokeWidth={1.4} />
            ))}
            {/* øjenbryn */}
            <path d={`M ${-26 * s} -22 C ${-10 * s} -34, ${12 * s} -34, ${26 * s} ${-24 + 2}`} stroke={HAIR.a} strokeWidth={9} fill="none" strokeLinecap="round" transform={`translate(0,${-sm * 3})`} />
            {Array.from({ length: 9 }).map((_, i) => (
              <line key={i} x1={(-24 + i * 6) * s} y1={-24 - (i > 1 && i < 7 ? 6 : 2) - sm * 3} x2={(-20 + i * 6) * s} y2={-30 - (i > 1 && i < 7 ? 4 : 0) - sm * 3} stroke="#3a2a20" strokeWidth={1.5} />
            ))}
          </g>
        ))}
        {/* hår: fade i siderne */}
        <path d="M -100 -30 C -104 -90, -80 -140, -30 -152 L 30 -152 C 80 -140, 104 -90, 100 -30 L 92 -32 C 90 -90, 70 -125, 0 -130 C -70 -125, -90 -90, -92 -32 Z" fill={`url(#fade${id})`} />
        {/* tyk top */}
        <path d="M -88 -100 C -96 -150, -60 -192, -10 -196 C 30 -204, 78 -186, 94 -150 C 100 -128, 96 -108, 90 -100 C 70 -128, 40 -136, 10 -134 C -30 -136, -66 -126, -88 -100 Z" fill={`url(#hair${id})`} />
        {Array.from({ length: 46 }).map((_, i) => {
          const u = i / 45;
          const x = -84 + u * 172;
          const yb = -108 - Math.sin(u * Math.PI) * 30;
          const h = 30 + random(`h${i}`) * 34;
          const lean = 10 + random(`hl${i}`) * 18;
          return <path key={i} d={`M ${x} ${yb} q ${lean * 0.4} ${-h * 0.6} ${lean} ${-h}`} stroke={i % 4 === 0 ? HAIR.hi : HAIR.b} strokeWidth={i % 4 === 0 ? 2.5 : 4} fill="none" strokeLinecap="round" />;
        })}
        {/* hår-glans */}
        <path d="M -40 -170 C -10 -184, 30 -184, 60 -168" stroke="#8a7060" strokeWidth={5} fill="none" opacity={0.5} strokeLinecap="round" filter={`url(#soft2${id})`} />
        {/* rim light på hovedet */}
        <path d={FACE} fill={`url(#rimL${id})`} opacity={0.75} />
        <path d={FACE} fill={`url(#rimR${id})`} opacity={0.75} />
      </g>

      {/* underarm med guldur der løftes ind */}
      {watch > 0.01 && (
        <g transform={`translate(${-150 + (1 - watch) * -40},${560 - watch * 260}) rotate(${-55 + (1 - watch) * 30})`}>
          <path d="M -60 0 L 60 0 L 52 300 L -52 300 Z" fill={`url(#jk${id})`} />
          <path d="M -52 -4 L 52 -4 L 50 26 L -50 26 Z" fill={JK.c} />
          <path d="M -44 -4 C -40 -70, 40 -70, 44 -4 Z" fill={SK.mid} />
          {/* tatovering */}
          <path d="M -30 -40 C -10 -56, 10 -30, 30 -44 M -28 -26 C -10 -40, 12 -16, 28 -30" stroke="#2a3040" strokeWidth={3} fill="none" opacity={0.8} />
          <g transform="translate(0,-92)">
            <ellipse cx={0} cy={0} rx={52} ry={44} fill={SK.mid} />
            {[-30, -10, 10, 30].map((x) => (
              <rect key={x} x={x - 9} y={-80} width={18} height={60} rx={9} fill={SK.mid} stroke={SK.lo} strokeWidth={2} />
            ))}
            <ellipse cx={-8} cy={-6} rx={22} ry={12} fill="#fff" opacity={0.15} />
          </g>
          <Watch x={0} y={-14} s={1.15} t={watch} />
        </g>
      )}
    </g>
  );
};

/* ---------------- lille side-figur til side-scroll-verdenen ---------------- */
export type RunnerProps = { phase: number; run?: number; beard?: number; jump?: number; fallRot?: number; face?: 1 | -1; arms?: "swing" | "up" | "cheer" };

export const NodeRunner: React.FC<RunnerProps> = ({ phase, run = 1, beard = 0.4, jump = 0, fallRot = 0, face = 1, arms = "swing" }) => {
  const sw = Math.sin(phase) * 32 * run;
  const sw2 = Math.sin(phase + Math.PI) * 32 * run;
  const bob = Math.abs(Math.sin(phase)) * -6 * run;
  const leg = (a: number, knee: number, key: string) => (
    <g key={key} transform={`translate(0,-120) rotate(${a})`}>
      <path d="M -13 0 L 13 0 L 11 62 L -11 62 Z" fill="#14151a" />
      <g transform={`translate(0,60) rotate(${knee})`}>
        <path d="M -11 0 L 11 0 L 9 58 L -9 58 Z" fill="#17181e" />
        <path d="M -12 54 L 26 54 C 32 54, 34 68, 28 70 L -12 70 Z" fill="#f4f1ea" />
        <path d="M -12 66 L 30 66" stroke="#b8b4aa" strokeWidth={3} />
      </g>
    </g>
  );
  const arm = (a: number, key: string, front: boolean) => (
    <g key={key} transform={`translate(${front ? 4 : -2},-218) rotate(${a})`}>
      <path d="M -11 0 C -12 30, -10 50, -9 64 L 9 64 C 10 50, 12 30, 11 0 Z" fill={front ? "#323a2f" : "#22281f"} />
      <g transform="translate(0,62) rotate(-25)">
        <path d="M -9 0 L 9 0 L 8 46 L -8 46 Z" fill={front ? "#323a2f" : "#22281f"} />
        {front && <rect x={-10} y={36} width={20} height={9} rx={2} fill="#f2c24f" stroke="#8a5a10" strokeWidth={1.5} />}
        <circle cx={0} cy={52} r={10} fill="#c98558" />
      </g>
    </g>
  );
  const armA = arms === "up" ? [-160, -150] : arms === "cheer" ? [-150 + Math.sin(phase * 2) * 10, -200] : [sw2, sw];
  return (
    <g transform={`translate(0,${bob - jump}) rotate(${fallRot}) scale(${face},1)`}>
      <ellipse cx={0} cy={4 + jump} rx={50 - Math.min(30, jump * 0.1)} ry={9} fill="#000" opacity={0.35} />
      {arm(armA[0], "a0", false)}
      {leg(sw * 0.8, Math.max(0, -sw) * 1.2 + 8, "l0")}
      {leg(sw2 * 0.8, Math.max(0, -sw2) * 1.2 + 8, "l1")}
      {/* torso/jakke */}
      <path d="M -26 -230 C -34 -200, -34 -150, -28 -112 L 30 -112 C 36 -150, 36 -200, 26 -230 C 10 -240, -10 -240, -26 -230 Z" fill="#2b3228" />
      <path d="M 6 -228 L 10 -114" stroke="#8a8f88" strokeWidth={3} />
      <path d="M -28 -124 L 30 -124" stroke="#161a14" strokeWidth={6} />
      <path d="M -18 -232 C -30 -250, -10 -262, 6 -256" fill="#20251e" stroke="#161a14" strokeWidth={2} />
      <path d="M -6 -236 C 0 -214, 10 -205, 18 -212" stroke="#f2c24f" strokeWidth={3} fill="none" />
      {/* hoved */}
      <g transform="translate(6,-270)">
        <path d="M -24 -4 L -20 26 L 12 26 L 14 -4 Z" fill="#a8683e" />
        <ellipse cx={0} cy={-22} rx={30} ry={34} fill="#c98558" />
        <ellipse cx={-14} cy={-20} rx={8} ry={11} fill="#b06f45" />
        {/* skæg profil */}
        <path d={`M -10 -10 C -4 ${8 + beard * 16}, 18 ${10 + beard * 18}, 32 ${-4 + beard * 6} C 30 -8, 26 -10, 22 -6 C 12 -2, 2 -4, -10 -10 Z`} fill="#20150e" opacity={0.4 + beard * 0.6} />
        <circle cx={14} cy={-28} r={3.5} fill="#1a100a" />
        <path d="M 6 -38 L 22 -40" stroke="#1a100a" strokeWidth={4} strokeLinecap="round" />
        <path d="M 28 -24 L 36 -12 L 28 -10" fill="#b8754a" />
        <path d="M 14 -4 C 20 0, 26 -2, 30 -6" stroke="#fbf7ee" strokeWidth={3} fill="none" />
        {/* hår */}
        <path d="M -30 -30 C -34 -60, -6 -72, 18 -64 C 34 -60, 40 -46, 34 -40 C 20 -50, 0 -50, -14 -44 C -20 -36, -26 -30, -30 -30 Z" fill="#1b1410" />
        {Array.from({ length: 10 }).map((_, i) => (
          <path key={i} d={`M ${-22 + i * 5} ${-56 - Math.sin((i / 9) * Math.PI) * 6} l 8 -10`} stroke="#3a2a20" strokeWidth={3} strokeLinecap="round" />
        ))}
        <path d="M -30 -30 C -32 -10, -28 0, -24 4" stroke="#1b1410" strokeWidth={6} opacity={0.5} />
      </g>
      {arm(armA[1], "a1", true)}
    </g>
  );
};

export { Watch };
