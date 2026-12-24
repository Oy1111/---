import React from "react";
import { clamp } from "../lib";

/**
 * Sort SUV set bagfra i airbrush (generisk, intet logo). (x,y) = midt under bagkofangeren, w = bredde.
 * brake 0..1 = baglygter blusser op. plate = tekst på nummerpladen.
 */
export const SuvRear: React.FC<{ x: number; y: number; w: number; brake?: number; plate?: string; t: number; id: string; skyTop?: string; skyBot?: string }> = ({
  x, y, w, brake = 0, plate = "ENZYM", t, id, skyTop = "#4a2a7a", skyBot = "#ff8fb4",
}) => {
  const s = w / 600;
  const tl = 0.75 + 0.25 * brake;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <defs>
        <linearGradient id={id + "body"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3b2b55" />
          <stop offset="0.12" stopColor="#1a1328" />
          <stop offset="0.55" stopColor="#0d0915" />
          <stop offset="0.8" stopColor="#1d1430" />
          <stop offset="1" stopColor="#07050c" />
        </linearGradient>
        <linearGradient id={id + "glass"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={skyTop} />
          <stop offset="0.7" stopColor="#2a1844" />
          <stop offset="1" stopColor={skyBot} stopOpacity="0.8" />
        </linearGradient>
        <linearGradient id={id + "side"} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#ff9fc8" stopOpacity="0.55" />
          <stop offset="0.12" stopColor="#ff9fc8" stopOpacity="0" />
          <stop offset="0.88" stopColor="#9fc8ff" stopOpacity="0" />
          <stop offset="1" stopColor="#9fc8ff" stopOpacity="0.4" />
        </linearGradient>
        <linearGradient id={id + "tail"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ffd6d6" />
          <stop offset="0.35" stopColor="#ff3048" />
          <stop offset="1" stopColor="#7a0618" />
        </linearGradient>
      </defs>
      {/* skygge + spejling i vejen */}
      <ellipse cx={0} cy={4} rx={360} ry={46} fill="url(#rShadow)" />
      <defs>
        <linearGradient id={id + "refl"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ff2d4a" stopOpacity="0.5" />
          <stop offset="1" stopColor="#ff2d4a" stopOpacity="0" />
        </linearGradient>
      </defs>
      <g filter="url(#b24)" opacity={0.55 * tl}>
        <rect x={-330} y={0} width={200} height={260} fill={`url(#${id}refl)`} />
        <rect x={130} y={0} width={200} height={260} fill={`url(#${id}refl)`} />
      </g>
      {/* dæk */}
      <rect x={-300} y={-120} width={82} height={122} rx={18} fill="#08060c" />
      <rect x={218} y={-120} width={82} height={122} rx={18} fill="#08060c" />
      {/* karosseri */}
      <path d="M -305,-70 L -305,-250 Q -300,-345 -262,-372 L 262,-372 Q 300,-345 305,-250 L 305,-70 Q 300,-36 270,-34 L -270,-34 Q -300,-36 -305,-70 Z" fill={`url(#${id}body)`} />
      <path d="M -305,-70 L -305,-250 Q -300,-345 -262,-372 L 262,-372 Q 300,-345 305,-250 L 305,-70 Q 300,-36 270,-34 L -270,-34 Q -300,-36 -305,-70 Z" fill={`url(#${id}side)`} />
      {/* sidespejle */}
      <path d="M -300,-330 L -352,-338 Q -366,-318 -350,-306 L -300,-300 Z" fill="#120c1d" />
      <path d="M 300,-330 L 352,-338 Q 366,-318 350,-306 L 300,-300 Z" fill="#120c1d" />
      {/* tag + spoiler */}
      <path d="M -248,-378 Q -230,-520 -200,-536 L 200,-536 Q 230,-520 248,-378 Z" fill={`url(#${id}body)`} />
      <rect x={-205} y={-552} width={410} height={22} rx={10} fill="#1d1430" />
      <rect x={-200} y={-552} width={400} height={4} rx={2} fill="#ffb3d1" opacity={0.6} />
      {/* bagrude med himmel-spejling */}
      <path d="M -226,-392 Q -212,-500 -188,-516 L 188,-516 Q 212,-500 226,-392 Z" fill={`url(#${id}glass)`} />
      <path d="M -120,-516 L -40,-516 L -150,-392 L -226,-392 Z" fill="#fff" opacity={0.12} />
      <path d="M -10,-516 L 20,-516 L -80,-392 L -110,-392 Z" fill="#fff" opacity={0.08} />
      {/* airbrush-glans på karosseriet */}
      <path d="M -298,-250 Q -296,-340 -258,-366" stroke="#ffb3d1" strokeWidth={10} fill="none" opacity={0.55} filter="url(#b4)" />
      <path d="M 298,-250 Q 296,-340 258,-366" stroke="#9fc8ff" strokeWidth={10} fill="none" opacity={0.45} filter="url(#b4)" />
      <ellipse cx={-150} cy={-150} rx={120} ry={30} fill="#ff9fc8" opacity={0.12} filter="url(#b14)" />
      <rect x={-150} y={-262} width={300} height={8} rx={4} fill="#d9c8e8" opacity={0.55} />
      <rect x={-150} y={-262} width={300} height={3} rx={1.5} fill="#fff" opacity={0.8} />
      {/* bagklap-linje og glans */}
      <path d="M -290,-250 Q 0,-262 290,-250" stroke="#ffb3d1" strokeWidth={3} fill="none" opacity={0.35} />
      <path d="M -240,-372 Q 0,-382 240,-372" stroke="#fff" strokeWidth={2} fill="none" opacity={0.25} />
      {/* baglygter (L-form) */}
      {[-1, 1].map((sd) => (
        <g key={sd} transform={`scale(${sd},1)`}>
          <circle cx={235} cy={-300} r={150} fill="url(#rGlowR)" opacity={0.55 * tl} />
          <path d="M 150,-328 L 300,-336 L 302,-260 L 272,-262 L 270,-300 L 150,-298 Z" fill={`url(#${id}tail)`} opacity={0.9} />
          <path d="M 160,-318 L 288,-324 L 290,-272" stroke="#fff" strokeWidth={4 + brake * 3} fill="none" opacity={0.65 + 0.35 * brake} strokeLinecap="round" />
          <circle cx={240} cy={-318} r={70 + brake * 40} fill="url(#rGlowR)" opacity={0.5 + 0.5 * brake} />
        </g>
      ))}
      {/* tredje bremselys */}
      <rect x={-80} y={-548} width={160} height={8} rx={4} fill="#ff3048" opacity={0.35 + 0.65 * brake} />
      {/* nummerplade (dansk: hvid med rød kant) */}
      <g transform="translate(0,-205)">
        <rect x={-118} y={-34} width={236} height={68} rx={8} fill="#f4eff2" />
        <rect x={-112} y={-28} width={224} height={56} rx={5} fill="none" stroke="#c8202a" strokeWidth={4} />
        <text x={0} y={18} textAnchor="middle" fontFamily="Anton" fontSize={46} letterSpacing={6} fill="#111">{plate}</text>
        <rect x={-118} y={-34} width={236} height={14} rx={6} fill="#fff" opacity={0.35} />
      </g>
      {/* kofanger */}
      <path d="M -300,-110 Q 0,-122 300,-110 L 296,-60 Q 0,-72 -296,-60 Z" fill="#160f22" />
      <path d="M -296,-108 Q 0,-120 296,-108" stroke="#ff9fc8" strokeWidth={2} fill="none" opacity={0.4} />
      {/* udstødning */}
      {[-1, 1].map((sd) => (
        <g key={sd}>
          <ellipse cx={sd * 190} cy={-56} rx={30} ry={13} fill="#2a2236" />
          <ellipse cx={sd * 190} cy={-56} rx={22} ry={8} fill="#050308" />
        </g>
      ))}
      {/* reflekser */}
      <rect x={-290} y={-150} width={14} height={6} fill="#ff2d4a" opacity={0.7} />
      <rect x={276} y={-150} width={14} height={6} fill="#ff2d4a" opacity={0.7} />
      <circle cx={0} cy={-470} r={4 + 2 * clamp(Math.sin(t * 3))} fill="#fff" opacity={0} />
    </g>
  );
};
