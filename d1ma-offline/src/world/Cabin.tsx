import React from "react";
import { ramp } from "../lib";
import { TL } from "../data/events";

/**
 * Kahytten set lige oppefra gennem lugen (lokale koordinater 1080x810).
 * Han ligger på ryggen i køjen og sover – månelyset falder ind gennem lugen.
 * Anonym figur (ikke et portræt af kunstneren).
 */
const SKIN = "#9a6a4c", SKIN_D = "#7a4f37", SKIN_L = "#b98667", HAIR = "#141012";

const Face: React.FC<{ t: number }> = ({ t }) => {
  // et lille ryk i øjenbrynene på "vågen" – men han vågner ikke
  const tw = t > TL.vaagen && t < TL.vaagen + 0.45 ? Math.sin((t - TL.vaagen) * 28) * 3 : 0;
  return (
    <g>
      {/* ører */}
      <ellipse cx={-112} cy={-2} rx={17} ry={31} fill={SKIN_D} />
      <ellipse cx={112} cy={-2} rx={17} ry={31} fill={SKIN_D} />
      <ellipse cx={-112} cy={-2} rx={8} ry={18} fill="#5e3a28" opacity={0.6} />
      <ellipse cx={112} cy={-2} rx={8} ry={18} fill="#5e3a28" opacity={0.6} />
      {/* hoved */}
      <path d="M-108,-30 C-112,-110 -60,-142 0,-142 C60,-142 112,-110 108,-30 C106,30 92,92 58,124 C40,140 20,146 0,146 C-20,146 -40,140 -58,124 C-92,92 -106,30 -108,-30Z" fill={SKIN} />
      {/* kindskygge og kæbe */}
      <path d="M-108,-30 C-106,30 -92,92 -58,124 C-40,140 -20,146 0,146 C-30,130 -70,100 -86,40 C-96,0 -100,-20 -108,-30Z" fill={SKIN_D} opacity={0.55} />
      <path d="M108,-30 C106,30 92,92 58,124 C40,140 20,146 0,146 C30,130 70,100 86,40 C96,0 100,-20 108,-30Z" fill={SKIN_D} opacity={0.35} />
      {/* måneskin på pande og kindben */}
      <ellipse cx={-30} cy={-80} rx={50} ry={26} fill={SKIN_L} opacity={0.6} />
      <ellipse cx={-62} cy={26} rx={22} ry={14} fill={SKIN_L} opacity={0.5} />
      <ellipse cx={58} cy={26} rx={20} ry={12} fill={SKIN_L} opacity={0.35} />
      {/* hår: kort fade med skarp hårgrænse */}
      <path d="M-108,-40 C-112,-112 -60,-146 0,-146 C60,-146 112,-112 108,-40 C102,-70 92,-86 80,-92 C50,-104 20,-100 0,-100 C-20,-100 -50,-104 -80,-92 C-92,-86 -102,-70 -108,-40Z" fill={HAIR} />
      <path d="M-108,-40 C-110,-20 -110,0 -108,10 L-100,-30 C-102,-50 -104,-60 -108,-40Z" fill={HAIR} opacity={0.55} />
      <path d="M108,-40 C110,-20 110,0 108,10 L100,-30 C102,-50 104,-60 108,-40Z" fill={HAIR} opacity={0.55} />
      <path d="M-70,-120 C-40,-134 40,-134 70,-120" stroke="#3a3440" strokeWidth={3} fill="none" opacity={0.5} />
      {/* bryn */}
      <g transform={`translate(0,${-tw})`}>
        <path d="M-80,-44 C-66,-58 -40,-60 -22,-50 C-40,-50 -62,-46 -80,-38Z" fill={HAIR} />
        <path d="M80,-44 C66,-58 40,-60 22,-50 C40,-50 62,-46 80,-38Z" fill={HAIR} />
      </g>
      {/* øjenhuler */}
      <ellipse cx={-48} cy={-18} rx={32} ry={16} fill={SKIN_D} opacity={0.5} />
      <ellipse cx={48} cy={-18} rx={32} ry={16} fill={SKIN_D} opacity={0.45} />
      {/* lukkede øjenlåg med vipper */}
      <path d="M-74,-16 C-62,-6 -36,-6 -24,-16" stroke="#24140e" strokeWidth={4.5} fill="none" strokeLinecap="round" />
      <path d="M24,-16 C36,-6 62,-6 74,-16" stroke="#24140e" strokeWidth={4.5} fill="none" strokeLinecap="round" />
      <path d="M-72,-22 C-60,-30 -38,-30 -26,-22" stroke={SKIN_L} strokeWidth={3} fill="none" opacity={0.5} />
      <path d="M26,-22 C38,-30 60,-30 72,-22" stroke={SKIN_L} strokeWidth={3} fill="none" opacity={0.4} />
      {[-66, -58, -50, -42, -34, 34, 42, 50, 58, 66].map((x, i) => (
        <line key={i} x1={x} y1={-10} x2={x + (x < 0 ? -2 : 2)} y2={-3} stroke="#24140e" strokeWidth={2.2} strokeLinecap="round" />
      ))}
      {/* næse */}
      <path d="M-8,-20 C-12,10 -18,34 -22,46" stroke={SKIN_D} strokeWidth={5} fill="none" opacity={0.6} strokeLinecap="round" />
      <path d="M-26,50 C-20,60 -8,62 0,58 C8,62 20,60 26,50 C20,44 12,42 0,46 C-12,42 -20,44 -26,50Z" fill={SKIN_D} />
      <ellipse cx={-12} cy={54} rx={7} ry={4} fill="#3a2016" />
      <ellipse cx={12} cy={54} rx={7} ry={4} fill="#3a2016" />
      <ellipse cx={-4} cy={36} rx={7} ry={10} fill={SKIN_L} opacity={0.55} />
      {/* overskæg */}
      <path d="M-34,74 C-20,66 -8,70 0,70 C8,70 20,66 34,74 C20,72 10,76 0,76 C-10,76 -20,72 -34,74Z" fill={HAIR} opacity={0.75} />
      {/* læber */}
      <path d="M-30,84 C-18,78 -6,80 0,82 C6,80 18,78 30,84 C18,86 8,88 0,88 C-8,88 -18,86 -30,84Z" fill="#6b3a2e" />
      <path d="M-26,88 C-14,100 14,100 26,88 C14,92 -14,92 -26,88Z" fill="#7e4636" />
      <path d="M-30,85 L30,85" stroke="#3a1c14" strokeWidth={2.4} />
      <ellipse cx={-6} cy={94} rx={8} ry={2.4} fill="#c08a78" opacity={0.6} />
      {/* kort skæg langs kæben */}
      <path d="M-100,20 C-98,70 -70,118 -40,134 C-20,144 20,144 40,134 C70,118 98,70 100,20 C92,60 72,96 40,110 C24,116 12,104 0,104 C-12,104 -24,116 -40,110 C-72,96 -92,60 -100,20Z" fill={HAIR} opacity={0.82} />
      <path d="M-16,104 C-8,118 8,118 16,104 C8,110 -8,110 -16,104Z" fill={HAIR} />
    </g>
  );
};

export const Cabin: React.FC<{ t: number }> = ({ t }) => {
  const breath = Math.sin(t * 1.5) * 5;
  // "Erkender min' fejl": vækkeuret blinker --:--, "trip": fotoet fra turen
  const err = t > TL.fejl2 - 0.1 && t < TL.trip + 2;
  const blink = Math.floor(t * 3) % 2 === 0;
  const photo = ramp(t, TL.trip - 0.2, 0.4);
  const mx = 220 + Math.sin(t * 0.25) * 30;
  return (
    <g>
      {/* køje: træramme og lagen */}
      <rect x={0} y={0} width={1080} height={810} fill="#241a15" />
      {Array.from({ length: 16 }).map((_, i) => (
        <rect key={i} x={0} y={i * 52} width={1080} height={50} fill={i % 2 ? "#3a2b22" : "#33261e"} />
      ))}
      <rect x={30} y={-20} width={810} height={860} rx={30} fill="#1b2232" />
      <rect x={40} y={-20} width={790} height={850} rx={26} fill="url(#gSheet)" />
      {[0, 1, 2, 3].map((i) => (
        <path key={i} d={`M${90 + i * 200},0 Q${130 + i * 190},400 ${80 + i * 210},810`} stroke="#7a889c" strokeWidth={6} fill="none" opacity={0.25} />
      ))}
      <g transform="translate(430,250) rotate(-9)">
        {/* pude */}
        <rect x={-270} y={-230} width={540} height={330} rx={90} fill="#e3e9f1" />
        <path d="M-240,-120 Q0,-150 240,-120" stroke="#b6c1d0" strokeWidth={8} fill="none" opacity={0.6} />
        <ellipse cx={0} cy={60} rx={200} ry={50} fill="#8996aa" opacity={0.35} />
        {/* krop: t-shirt med vejrtrækning */}
        <path d={`M-250,${215 - breath * 0.3} C-200,${170 - breath} -110,150 -60,145 L60,145 C110,150 200,${170 - breath} 250,${215 - breath * 0.3} C270,330 270,470 250,620 L-250,620 C-270,470 -270,330 -250,${215 - breath * 0.3}Z`} fill="#eceff3" />
        <path d="M-250,215 C-270,330 -270,470 -250,620 L-190,620 C-210,470 -212,330 -190,230Z" fill="#a9b4c4" opacity={0.6} />
        <path d="M250,215 C270,330 270,470 250,620 L200,620 C214,470 214,330 200,230Z" fill="#a9b4c4" opacity={0.35} />
        {/* hals og kraveudskæring */}
        <path d="M-62,110 C-60,140 -54,160 -46,172 C-20,192 20,192 46,172 C54,160 60,140 62,110Z" fill={SKIN_D} />
        <path d="M-70,150 C-50,200 50,200 70,150" stroke="#c9d1dc" strokeWidth={10} fill="none" />
        {/* skygge fra kæben ned på halsen */}
        <ellipse cx={0} cy={140} rx={70} ry={22} fill="#2a160e" opacity={0.45} />
        {/* guldkæde */}
        <path d="M-74,176 C-60,262 60,262 74,176" stroke="#e8c46a" strokeWidth={7} fill="none" />
        <path d="M-74,176 C-60,262 60,262 74,176" stroke="#fff1c4" strokeWidth={2} fill="none" strokeDasharray="5 9" opacity={0.8} />
        <circle cx={0} cy={240} r={13} fill="#f3d27e" />
        <circle cx={-4} cy={236} r={4} fill="#fff8de" />
        {/* dyne over maven */}
        <path d={`M-300,${470 + breath * 0.4} C-150,${440 + breath * 0.4} 100,${452 + breath * 0.4} 320,${430 + breath * 0.4} L340,760 L-320,760Z`} fill="#c4cedc" />
        <path d={`M-300,${470 + breath * 0.4} C-150,${440 + breath * 0.4} 100,${452 + breath * 0.4} 320,${430 + breath * 0.4}`} stroke="#eef2f7" strokeWidth={10} fill="none" />
        {[0, 1, 2].map((i) => (
          <path key={i} d={`M${-200 + i * 170},480 Q${-180 + i * 170},600 ${-210 + i * 170},760`} stroke="#8f9cb0" strokeWidth={9} fill="none" opacity={0.45} />
        ))}
        {/* arm over brystet: overarm langs højre side, underarm på tværs, hånd hviler */}
        <ellipse cx={30} cy={420} rx={190} ry={26} fill="#2a1a12" opacity={0.25} />
        <path d="M200,215 C250,250 262,330 250,392 C244,420 220,428 200,410 C196,360 190,300 170,250Z" fill="#eceff3" />
        <path d="M246,380 C236,420 150,428 40,410 C10,404 -6,392 4,378 C30,370 150,372 214,352Z" fill={SKIN} />
        <path d="M246,380 C236,420 150,428 40,410 C120,412 200,404 240,370Z" fill={SKIN_D} opacity={0.6} />
        <path d="M44,412 C4,416 -40,408 -54,394 C-60,384 -50,376 -36,378 C-20,372 4,374 20,378Z" fill={SKIN} />
        {[0, 1, 2].map((i) => (
          <path key={i} d={`M${-44 + i * 12},${382 + i * 1} q-4,10 4,16`} stroke={SKIN_D} strokeWidth={3} fill="none" />
        ))}
        <rect x={84} y={372} width={34} height={42} rx={6} fill="#d9dee6" transform="rotate(-6,100,392)" />
        <rect x={90} y={378} width={22} height={30} rx={4} fill="#1a2030" transform="rotate(-6,100,392)" />
        {/* anden arm langs siden */}
        <path d="M-250,230 C-290,300 -300,420 -290,520 C-286,540 -262,544 -256,524 C-252,430 -240,330 -226,260Z" fill={SKIN} />
        <path d="M-250,230 C-290,300 -300,420 -290,520 C-284,430 -272,330 -246,250Z" fill={SKIN_D} opacity={0.5} />
        {/* hovedet */}
        <g transform="translate(0,-40)">
          <ellipse cx={8} cy={20} rx={120} ry={150} fill="#000" opacity={0.18} />
          <Face t={t} />
        </g>
      </g>
      {/* natbord til højre: vækkeur, foto, oplader */}
      <rect x={860} y={0} width={220} height={810} fill="#2c211b" />
      <rect x={860} y={0} width={10} height={810} fill="#4a3a30" />
      <g transform="translate(968,180)">
        <rect x={-82} y={-40} width={164} height={80} rx={12} fill="#0a0d12" />
        <text x={0} y={16} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={46} fill="#ff3b47" opacity={err ? (blink ? 1 : 0.12) : 0.9}>{err ? "--:--" : "03:47"}</text>
        {err && blink && <rect x={-82} y={-40} width={164} height={80} rx={12} fill="url(#gRedGlow)" opacity={0.6} />}
      </g>
      <g transform="translate(965,430) rotate(-5)" opacity={0.3 + 0.7 * photo}>
        <rect x={-80} y={-96} width={160} height={188} fill="#f1ede4" />
        <rect x={-70} y={-86} width={140} height={136} fill="#f3a75e" />
        <rect x={-70} y={0} width={140} height={50} fill="#2a6f9b" />
        <circle cx={30} cy={-40} r={18} fill="#ffe3a0" />
        <path d="M-38,50 L-38,8 Q-30,-14 -22,8 L-22,50Z M-14,50 L-14,4 Q-4,-22 6,4 L6,50Z" fill="#1a1016" />
        <path d="M-30,-8 C-40,-30 -20,-40 -16,-20Z" fill="#1a1016" />
        <text x={0} y={78} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={20} fill="#4a3a3a">os ♥ sommer</text>
      </g>
      <path d="M1000,810 C980,720 1060,690 1010,640 C990,620 1000,600 1022,590" stroke="#e8ecf1" strokeWidth={8} fill="none" />
      <rect x={1012} y={576} width={22} height={18} rx={4} fill="#cfd6df" />
      {/* månelys gennem lugen + kold nat */}
      <path d={`M${mx},0 L${mx + 420},0 L${mx + 560},810 L${mx + 140},810Z`} fill="#b9cde8" opacity={0.13} />
      <rect x={0} y={0} width={1080} height={810} fill="#0a1a33" opacity={0.28} />
      <rect x={0} y={0} width={1080} height={810} fill="url(#gVig)" />
    </g>
  );
};
