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

const SK = { hi: "#dca27a", mid: "#b77a50", lo: "#7c4a2c", deep: "#4e2a18" };
const HAIR = { a: "#1b1410", b: "#2c2019", hi: "#5a4535" };
const JK = { a: "#24242a", b: "#17171b", c: "#0a0a0c", hi: "#4a4a56" };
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
      <stop offset="0" stopColor="#1a1410" />
      <stop offset="1" stopColor="#070505" />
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
    <linearGradient id="lens" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1a0f08" /><stop offset="0.7" stopColor="#3a2414" /><stop offset="1" stopColor="#6a4a2a" /></linearGradient>
    <filter id={`soft${id}`} x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="6" />
    </filter>
    <filter id={`soft2${id}`} x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.2" />
    </filter>
  </defs>
);

const JACKET = "M -310 660 C -320 420, -295 280, -225 225 C -170 190, -110 175, -70 160 L 70 160 C 110 175, 170 190, 225 225 C 295 280, 320 420, 310 660 Z";
const FACE = "M -95 -50 C -100 10, -90 66, -60 100 C -38 126, 38 126, 60 100 C 90 66, 100 10, 95 -50 C 90 -122, 52 -150, 0 -150 C -52 -150, -90 -122, -95 -50 Z";

export const NodeBust: React.FC<BustProps> = ({ beard = 0, smile = 1, talk = 0, blink = 0, look = 0, tilt = 0, watch = 0, rimL = "#ffb347", rimR = "#4fd8ff", id = "b" }) => {
  const bl = Math.min(1, Math.max(0, beard));
  const len = 30 + bl * 170; // skæggets længde under hagen
  const mo = Math.max(0, talk);
  const sm = smile;
  const eyeOpen = Math.max(0.05, 1 - blink) * (1 - sm * 0.28);
  const lx = look * 5;
  // skæg-kontur: følger kæben og forlænges nedad
  const beardPath = `M -97 -6 C -96 40, -86 ${70 + len * 0.35}, -${62 + len * 0.12} ${102 + len * 0.6} C -80 ${130 + len}, 80 ${130 + len}, ${62 + len * 0.12} ${102 + len * 0.6} C 86 ${70 + len * 0.35}, 96 40, 97 -6 L 86 -4 C 82 30, 72 46, 50 52 C 30 58, -30 58, -50 52 C -72 46, -82 30, -86 -4 Z`;
  const strands = Math.round(120 + bl * 260);
  return (
    <g>
      <Defs id={id} rimL={rimL} rimR={rimR} />
      {/* ---------- KROP: sort denimjakke med gule kontrastsømme, brun pelskrave, flere guldkæder ---------- */}
      <path d="M -210 210 C -240 120, -170 40, -95 50 L 95 50 C 170 40, 240 120, 210 210 Z" fill="#3a2414" />
      <path d={JACKET} fill={`url(#jk${id})`} />
      {/* denim-vævning */}
      <g opacity={0.12}>
        {Array.from({ length: 60 }).map((_, i) => <line key={i} x1={-320 + i * 12} y1={200} x2={-320 + i * 12 + 260} y2={660} stroke="#8a8aa0" strokeWidth={1.5} />)}
      </g>
      <path d="M -255 290 C -225 235, -170 210, -120 200" stroke={JK.hi} strokeWidth={10} fill="none" opacity={0.45} strokeLinecap="round" filter={`url(#soft2${id})`} />
      <path d="M 120 200 C 175 210, 228 238, 255 290" stroke={JK.hi} strokeWidth={6} fill="none" opacity={0.3} strokeLinecap="round" filter={`url(#soft2${id})`} />
      {/* folder */}
      {["M -230 470 C -200 490, -170 495, -140 480", "M 150 480 C 180 500, 215 500, 240 475", "M -250 560 C -210 585, -175 580, -150 565", "M 140 570 C 180 595, 220 585, 255 560"].map((d, i) => (
        <g key={i}>
          <path d={d} stroke={JK.c} strokeWidth={7} fill="none" strokeLinecap="round" />
          <path d={d} stroke={JK.hi} strokeWidth={2.5} fill="none" strokeLinecap="round" opacity={0.5} transform="translate(0,-6)" />
        </g>
      ))}
      {/* bærestykke, knapliste, lommer, ærmer: dobbelte gule sømme */}
      {[
        "M -280 300 C -220 290, -140 300, -60 330",
        "M 280 300 C 220 290, 140 300, 60 330",
        "M -30 300 L -30 660",
        "M 30 300 L 30 660",
        "M -215 232 C -195 330, -200 470, -225 640",
        "M 215 232 C 195 330, 200 470, 225 640",
        "M -200 360 L -90 372 L -95 440 L -195 432 Z",
        "M 200 360 L 90 372 L 95 440 L 195 432 Z",
        "M -200 360 L -90 372 L -140 400 Z",
        "M 200 360 L 90 372 L 140 400 Z",
      ].map((d, i) => (
        <g key={i}>
          <path d={d} stroke="#0a0a0c" strokeWidth={6} fill="none" />
          <path d={d} stroke="#d8b440" strokeWidth={2.6} fill="none" strokeDasharray="8 6" />
          <path d={d} stroke="#d8b440" strokeWidth={2} fill="none" strokeDasharray="8 6" transform="translate(5,6)" opacity={0.8} />
        </g>
      ))}
      {[[-145, 398], [145, 398], [0, 360], [0, 450], [0, 540], [0, 630]].map(([x, y], i) => (
        <g key={i}>
          <circle cx={x} cy={y} r={11} fill="#8a7a50" stroke="#3a3020" strokeWidth={2} />
          <circle cx={x - 3} cy={y - 3} r={4} fill="#e8d8a0" />
        </g>
      ))}
      {/* lille mærke på brystet (uden logo) */}
      <g transform="translate(150,315) rotate(-12)">
        <rect x={-44} y={-18} width={88} height={36} rx={3} fill="#121214" stroke="#d8b440" strokeWidth={2.5} />
        <rect x={-34} y={-8} width={68} height={16} fill="none" stroke="#d8b440" strokeWidth={1.5} />
      </g>
      {/* hals + sort t-shirt */}
      <path d="M -52 80 L -58 175 L 58 175 L 52 80 Z" fill={`url(#neck${id})`} />
      <path d="M -50 105 C -20 130, 20 130, 50 105 L 52 80 L -52 80 Z" fill={SK.deep} opacity={0.6} />
      <path d="M -105 150 C -80 145, -60 160, -40 190 L -25 330 L -60 330 C -80 250, -100 200, -118 165 Z" fill={JK.a} stroke="#0a0a0c" strokeWidth={3} />
      <path d="M 105 150 C 80 145, 60 160, 40 190 L 25 330 L 60 330 C 80 250, 100 200, 118 165 Z" fill={JK.b} stroke="#0a0a0c" strokeWidth={3} />
      <path d="M -60 170 L -25 640 L 25 640 L 60 170 C 20 160, -20 160, -60 170 Z" fill="#0e0e10" />
      <path d="M -40 380 L 40 380 L 40 470 L -40 470 Z" fill="#e8e4dc" opacity={0.85} />
      <path d="M -40 400 L 40 400 M -40 425 L 40 425 M -40 450 L 40 450" stroke="#0e0e10" strokeWidth={8} />
      {/* brun pelskrave: tætte, krøllede totter */}
      {Array.from({ length: 300 }).map((_, i) => {
        const side = i % 2 ? 1 : -1;
        const u = random(`fu${i}`);
        const bx = side * (78 + Math.sin(u * Math.PI) * 120 * (0.75 + random(`fr${i}`) * 0.35) - u * 20);
        const by = 50 + u * 230;
        const L = 14 + random(`fl${i}`) * 18;
        const dx = side * (6 + random(`fd${i}`) * 14);
        const c = ["#5a3a22", "#7a5030", "#3a2414", "#9a7048", "#24160c"][i % 5];
        return <path key={i} d={`M ${bx} ${by} q ${dx * 1.4} ${L * 0.2} ${dx} ${L}`} stroke={c} strokeWidth={6 + random(`fw${i}`) * 4} fill="none" strokeLinecap="round" opacity={0.92} />;
      })}
      {/* guldkæder i fire længder */}
      {[260, 360, 450, 540].map((d, i) => {
        const w = 52 + i * 8;
        const path = `M ${-w} 150 C ${-w + 6} ${150 + (d - 150) * 0.6}, -20 ${d}, 0 ${d} C 20 ${d}, ${w - 6} ${150 + (d - 150) * 0.6}, ${w} 150`;
        return (
          <g key={i}>
            <path d={path} stroke="url(#gGold)" strokeWidth={i === 0 ? 9 : 6} fill="none" />
            <path d={path} stroke={GOLD.d} strokeWidth={i === 0 ? 9 : 6} fill="none" strokeDasharray="3 4" opacity={0.7} />
          </g>
        );
      })}
      {/* vedhæng: mikrofon */}
      <g transform="translate(0,362)">
        <rect x={-14} y={0} width={28} height={44} rx={14} fill="url(#gGold)" stroke={GOLD.d} strokeWidth={2} />
        {[8, 16, 24, 32].map((y) => <line key={y} x1={-12} y1={y} x2={12} y2={y} stroke={GOLD.d} strokeWidth={1.5} />)}
        <rect x={-6} y={44} width={12} height={26} fill="url(#gGold)" />
        <ellipse cx={-5} cy={12} rx={4} ry={8} fill="#fff" opacity={0.5} />
      </g>
      {/* vedhæng: kort i rød-hvid-grøn med gul sol */}
      <g transform="translate(0,456)">
        <path d="M -40 -4 L -10 -16 L 30 -10 L 44 6 L 34 30 L 6 40 L -24 32 L -44 14 Z" fill="#fff" stroke="url(#gGold)" strokeWidth={4} />
        <clipPath id={`map${id}`}><path d="M -40 -4 L -10 -16 L 30 -10 L 44 6 L 34 30 L 6 40 L -24 32 L -44 14 Z" /></clipPath>
        <g clipPath={`url(#map${id})`}>
          <rect x={-50} y={-20} width={100} height={20} fill="#d42a2a" />
          <rect x={-50} y={20} width={100} height={24} fill="#2a8a3a" />
          <circle cx={0} cy={10} r={7} fill="#f2c24f" />
        </g>
      </g>
      {/* vedhæng: kompas-medaljon */}
      <g transform="translate(0,562)">
        <circle r={30} fill="url(#gGold)" stroke={GOLD.d} strokeWidth={3} />
        <circle r={21} fill="#f4ecd0" stroke={GOLD.c} strokeWidth={2} />
        <path d="M 0 -18 L 5 0 L 0 18 L -5 0 Z" fill="#2a2a2a" />
        <path d="M -18 0 L 0 5 L 18 0 L 0 -5 Z" fill="#7a6a40" />
        <ellipse cx={-10} cy={-12} rx={8} ry={4} fill="#fff" opacity={0.6} transform="rotate(-30)" />
      </g>
      {/* rim light på krop */}
      <path d={JACKET} fill={`url(#rimL${id})`} opacity={0.6} />
      <path d={JACKET} fill={`url(#rimR${id})`} opacity={0.6} />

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
          <g opacity={Math.min(1, 0.4 + bl * 1.5)}>
            <path d={beardPath} fill={`url(#beard${id})`} />
            {Array.from({ length: strands }).map((_, i) => {
              const u = random(`bs${i}`) * 2 - 1;
              const x = u * (88 + len * 0.1);
              const yb = 40 + (1 - u * u * 0.8) * (70 + len) * 0.97;
              const y0 = yb - 20 - random(`by${i}`) * (50 + len * 0.5);
              const curl = (random(`bc${i}`) - 0.5) * 16;
              return <path key={i} d={`M ${x} ${y0} q ${curl} ${(yb - y0) * 0.5} ${curl * 0.4} ${yb - y0}`} stroke={i % 3 ? "#2a2018" : "#000"} strokeWidth={2} fill="none" opacity={0.85} strokeLinecap="round" />;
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
              <path d={`M ${-w * 0.6} ${lo + 4} C ${-w * 0.2} ${lo + 10}, ${w * 0.2} ${lo + 10}, ${w * 0.6} ${lo + 4}`} stroke="#8a4a3a" strokeWidth={8} fill="none" strokeLinecap="round" opacity={bl > 0.6 ? 0.4 : 0.9} />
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
        <path d="M -100 -20 C -104 -60, -100 -90, -94 -104 L -80 -100 C -86 -80, -90 -50, -90 -22 Z" fill={`url(#fade${id})`} />
        <path d="M 100 -20 C 104 -60, 100 -90, 94 -104 L 80 -100 C 86 -80, 90 -50, 90 -22 Z" fill={`url(#fade${id})`} />
        {/* krøllet top */}
        <path d="M -96 -92 C -110 -150, -70 -206, -6 -210 C 60 -214, 108 -168, 98 -96 C 70 -118, 30 -126, 0 -124 C -36 -124, -72 -114, -96 -92 Z" fill={`url(#hair${id})`} />
        {Array.from({ length: 70 }).map((_, i) => {
          const u = random(`cx${i}`) * 2 - 1;
          const v = random(`cy${i}`);
          const x = u * 92;
          const y = -110 - v * (80 - Math.abs(u) * 40) - 6;
          const r = 9 + random(`cr${i}`) * 9;
          const a0 = random(`ca${i}`) * 360;
          return (
            <g key={i} transform={`translate(${x},${y}) rotate(${a0})`}>
              <path d={`M ${-r} 0 A ${r} ${r} 0 1 1 ${r * 0.6} ${r * 0.8}`} stroke={i % 3 === 0 ? HAIR.hi : "#0e0a08"} strokeWidth={i % 3 === 0 ? 2.5 : 4.5} fill={i % 3 === 0 ? "none" : HAIR.b} />
            </g>
          );
        })}
        <path d="M -60 -190 C -30 -206, 20 -206, 50 -194" stroke="#6a5444" strokeWidth={5} fill="none" opacity={0.45} strokeLinecap="round" filter={`url(#soft2${id})`} />
        {/* guld-aviator-solbriller med mørke glas */}
        {[-1, 1].map((s) => (
          <g key={s} transform={`translate(${s * 40},-30) scale(${s},1)`}>
            <path d="M -30 -20 L 32 -22 C 36 0, 30 22, 6 24 C -18 26, -32 10, -30 -20 Z" fill="url(#lens)" opacity={0.93} />
            <path d="M -30 -20 L 32 -22 C 36 0, 30 22, 6 24 C -18 26, -32 10, -30 -20 Z" fill="none" stroke="url(#gGold)" strokeWidth={3.5} />
            <path d="M -22 -14 L 4 -15 L -20 6 Z" fill="#fff" opacity={0.18} />
            <path d="M -30 -20 L -62 -14" stroke="url(#gGold)" strokeWidth={3} />
          </g>
        ))}
        <path d="M -10 -50 L 10 -50" stroke="url(#gGold)" strokeWidth={3} />
        <path d="M -10 -42 C -4 -46, 4 -46, 10 -42" stroke="url(#gGold)" strokeWidth={2.5} fill="none" />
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
      <path d="M -11 0 C -12 30, -10 50, -9 64 L 9 64 C 10 50, 12 30, 11 0 Z" fill={front ? "#1c1c22" : "#111114"} />
      <g transform="translate(0,62) rotate(-25)">
        <path d="M -9 0 L 9 0 L 8 46 L -8 46 Z" fill={front ? "#1c1c22" : "#111114"} />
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
      <path d="M -26 -230 C -34 -200, -34 -150, -28 -112 L 30 -112 C 36 -150, 36 -200, 26 -230 C 10 -240, -10 -240, -26 -230 Z" fill="#18181d" />
      <path d="M 6 -228 L 10 -114" stroke="#d8b440" strokeWidth={2.5} strokeDasharray="5 4" />
      <path d="M -26 -196 L 30 -192" stroke="#d8b440" strokeWidth={2} strokeDasharray="5 4" />
      <path d="M -28 -124 L 30 -124" stroke="#161a14" strokeWidth={6} />
      {Array.from({ length: 18 }).map((_, i) => (
        <path key={i} d={`M ${-30 + i * 3.5} ${-236 + Math.sin(i) * 3} l ${-6 + (i % 3) * 4} ${-14 - (i % 4) * 3}`} stroke={["#5a3a22", "#7a5030", "#3a2414"][i % 3]} strokeWidth={6} strokeLinecap="round" />
      ))}
      <path d="M -6 -236 C 0 -214, 10 -205, 18 -212" stroke="#f2c24f" strokeWidth={3} fill="none" />
      {/* hoved */}
      <g transform="translate(6,-270)">
        <path d="M -24 -4 L -20 26 L 12 26 L 14 -4 Z" fill="#9a6440" />
        <ellipse cx={0} cy={-22} rx={30} ry={34} fill="#b77a50" />
        <ellipse cx={-14} cy={-20} rx={8} ry={11} fill="#b06f45" />
        {/* skæg profil */}
        <path d={`M -10 -10 C -8 ${24 + beard * 40}, 18 ${30 + beard * 44}, 34 ${-2 + beard * 10} C 30 -8, 26 -10, 22 -6 C 12 -2, 2 -4, -10 -10 Z`} fill="#0c0806" opacity={0.75 + beard * 0.25} />
        <circle cx={14} cy={-28} r={3.5} fill="#1a100a" />
        <path d="M 6 -38 L 22 -40" stroke="#1a100a" strokeWidth={4} strokeLinecap="round" />
        <path d="M 28 -24 L 36 -12 L 28 -10" fill="#b8754a" />
        <path d="M 14 -4 C 20 0, 26 -2, 30 -6" stroke="#fbf7ee" strokeWidth={3} fill="none" />
        {/* krøller */}
        <path d="M -32 -34 C -36 -62, -10 -78, 14 -72 C 32 -68, 38 -52, 34 -40 C 20 -48, -10 -48, -32 -34 Z" fill="#1b1410" />
        {Array.from({ length: 12 }).map((_, i) => (
          <circle key={i} cx={-26 + (i % 6) * 10} cy={-62 - Math.floor(i / 6) * 8 + (i % 2) * 3} r={6} fill="#120c08" stroke="#3a2a20" strokeWidth={1.5} />
        ))}
        <path d="M -30 -34 C -32 -16, -28 -4, -24 0" stroke="#1b1410" strokeWidth={6} opacity={0.5} />
        {/* aviator */}
        <path d="M 8 -36 L 30 -36 C 32 -26, 28 -20, 18 -20 C 10 -20, 8 -28, 8 -36 Z" fill="#2a1a0e" stroke="#e2b04a" strokeWidth={2.5} />
        <line x1={8} y1={-34} x2={-12} y2={-30} stroke="#e2b04a" strokeWidth={2} />
      </g>
      {arm(armA[1], "a1", true)}
    </g>
  );
};

export { Watch };
