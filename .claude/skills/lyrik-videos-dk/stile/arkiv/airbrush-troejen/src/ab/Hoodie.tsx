import React from "react";
import { staticFile } from "remotion";

/** Trykfeltet på ryggen: 9:16 (420 × 747 lokale enheder). Børn tegnes i 1080×1920-koordinater. */
export const PRINT = { x: -210, y: -250, w: 420, h: 747 };

/**
 * Hende bagfra i hans store sorte hoodie. (x,y) = trykfeltets øverste midte ≈ skulderbladene, s = skala.
 * children = airbrush-trykket (tegnes i 1080×1920 og skaleres ned i feltet).
 */
export const HoodieBack: React.FC<{ x: number; y: number; s?: number; id: string; t: number; glow?: number; rim?: string; children?: React.ReactNode }> = ({
  x, y, s = 1, id, t, glow = 0, rim = "#ff8fc8", children,
}) => {
  const k = PRINT.w / 1080;
  const sw = Math.sin(t * 1.1) * 3;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <defs>
        <linearGradient id={id + "fab"} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#050408" />
          <stop offset="0.2" stopColor="#1a1622" />
          <stop offset="0.5" stopColor="#24202e" />
          <stop offset="0.8" stopColor="#16121e" />
          <stop offset="1" stopColor="#050408" />
        </linearGradient>
        <linearGradient id={id + "hair"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2a1640" />
          <stop offset="1" stopColor="#0a0612" />
        </linearGradient>
        <linearGradient id={id + "hood"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3a3248" />
          <stop offset="0.5" stopColor="#221c2c" />
          <stop offset="1" stopColor="#100c16" />
        </linearGradient>
        <linearGradient id={id + "neck"} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#3a1a30" />
          <stop offset="0.35" stopColor="#8a4462" />
          <stop offset="0.7" stopColor="#6a2e4c" />
          <stop offset="1" stopColor="#2a1022" />
        </linearGradient>
        <radialGradient id={id + "pf"} cx="0.5" cy="0.5" r="0.62">
          <stop offset="0.8" stopColor="#fff" />
          <stop offset="1" stopColor="#fff" stopOpacity="0" />
        </radialGradient>
        <mask id={id + "pm"} maskUnits="userSpaceOnUse" x={PRINT.x - 20} y={PRINT.y - 20} width={PRINT.w + 40} height={PRINT.h + 40}>
          <rect x={PRINT.x} y={PRINT.y} width={PRINT.w} height={PRINT.h} rx={26} fill={`url(#${id}pf)`} />
        </mask>
        <clipPath id={id + "pc"}>
          <rect x={PRINT.x} y={PRINT.y} width={PRINT.w} height={PRINT.h} rx={26} />
        </clipPath>
      </defs>
      {/* ærmer */}
      <path d="M -455,-330 C -560,-250 -610,120 -640,760 L -500,780 C -495,330 -490,10 -470,-200 Z" fill="#0c0a12" />
      <path d="M 455,-330 C 560,-250 610,120 640,760 L 500,780 C 495,330 490,10 470,-200 Z" fill="#0c0a12" />
      <path d="M -455,-330 C -560,-250 -610,120 -640,760" stroke={rim} strokeWidth={5} fill="none" opacity={0.55} filter="url(#b2)" />
      <path d="M 455,-330 C 560,-250 610,120 640,760" stroke="#7cc4ff" strokeWidth={4} fill="none" opacity={0.35} filter="url(#b2)" />
      {/* krop */}
      <path d="M -250,-445 C -360,-432 -430,-400 -460,-330 C -500,-200 -520,0 -530,300 L -545,1000 L 545,1000 L 530,300 C 520,0 500,-200 460,-330 C 430,-400 360,-432 250,-445 Z" fill={`url(#${id}fab)`} />
      {/* folder */}
      {[
        "M -420,-200 C -380,0 -400,300 -360,700",
        "M 410,-180 C 380,20 400,320 370,720",
        "M -300,560 C -150,600 150,600 300,560",
        "M -470,40 C -430,60 -400,80 -380,120",
        "M 470,60 C 430,80 400,110 385,150",
      ].map((d, i) => (
        <path key={i} d={d} stroke="#000" strokeWidth={22} fill="none" opacity={0.45} filter="url(#b8)" />
      ))}
      <path d="M -470,-320 C -380,-420 -300,-436 -250,-445" stroke={rim} strokeWidth={5} fill="none" opacity={0.6} filter="url(#b2)" />
      {/* trykket */}
      <g mask={`url(#${id}pm)`}>
        <g clipPath={`url(#${id}pc)`}>
          <rect x={PRINT.x} y={PRINT.y} width={PRINT.w} height={PRINT.h} fill="#0b0910" />
          <g transform={`translate(${PRINT.x},${PRINT.y}) scale(${k})`}>{children}</g>
          {/* stofstruktur oven på trykket */}
          <image href={staticFile("ab/fabric.png")} x={PRINT.x} y={PRINT.y} width={PRINT.w} height={PRINT.h} preserveAspectRatio="xMidYMid slice" opacity={0.35} style={{ mixBlendMode: "multiply" }} />
          {/* folder går gennem trykket */}
          <path d={`M ${PRINT.x},${PRINT.y + 520} C ${PRINT.x + 140},${PRINT.y + 560} ${PRINT.x + 280},${PRINT.y + 540} ${PRINT.x + PRINT.w},${PRINT.y + 590}`} stroke="#000" strokeWidth={26} fill="none" opacity={0.3} filter="url(#b14)" />
          <rect x={PRINT.x} y={PRINT.y} width={PRINT.w} height={PRINT.h} fill="#fff" opacity={glow * 0.12} style={{ mixBlendMode: "screen" }} />
        </g>
      </g>
      {glow > 0 && <rect x={PRINT.x - 40} y={PRINT.y - 40} width={PRINT.w + 80} height={PRINT.h + 80} rx={60} fill="#ff6fae" opacity={glow * 0.25} filter="url(#b40)" style={{ mixBlendMode: "screen" }} />}
      {/* hætten (nede) */}
      <path d="M -255,-440 C -270,-330 -160,-235 0,-225 C 160,-235 270,-330 255,-440 C 150,-478 -150,-478 -255,-440 Z" fill={`url(#${id}hood)`} />
      <path d="M -150,-300 C -60,-250 60,-250 150,-300" stroke="#4a4058" strokeWidth={6} fill="none" opacity={0.6} filter="url(#b2)" />
      <path d="M -255,-440 C -270,-330 -160,-235 0,-225 C 160,-235 270,-330 255,-440" stroke="#000" strokeWidth={16} fill="none" opacity={0.6} filter="url(#b4)" />
      <path d="M -200,-420 C -150,-300 150,-300 200,-420" stroke="#000" strokeWidth={14} fill="none" opacity={0.4} filter="url(#b8)" />
      <path d="M -255,-440 C -268,-350 -200,-270 -90,-236" stroke={rim} strokeWidth={6} fill="none" opacity={0.75} filter="url(#b2)" />
      <ellipse cx={0} cy={-452} rx={210} ry={40} fill="#07050a" />
      {/* nakke */}
      <path d="M -56,-455 C -52,-500 -50,-540 -46,-570 L 46,-570 C 50,-540 52,-500 56,-455 Z" fill={`url(#${id}neck)`} />
      <ellipse cx={0} cy={-560} rx={60} ry={18} fill="#1a0a16" opacity={0.6} filter="url(#b4)" />
      <path d="M -62,-455 C -60,-500 -58,-540 -50,-570" stroke="#ffb0c0" strokeWidth={4} fill="none" opacity={0.6} />
      {/* hoved bagfra + knold */}
      <ellipse cx={0} cy={-640} rx={118} ry={130} fill={`url(#${id}hair)`} />
      <path d="M -112,-600 C -100,-540 -70,-520 -40,-528 L 40,-528 C 70,-520 100,-540 112,-600" fill="#120a1c" />
      <circle cx={sw * 0.3} cy={-790} r={72} fill={`url(#${id}hair)`} />
      {[0, 1, 2, 3, 4].map((i) => (
        <path key={i} d={`M ${-90 + i * 40},-540 C ${-80 + i * 34},-620 ${-50 + i * 22},-700 ${-10 + i * 6 + sw * 0.3},-760`} stroke={i % 2 ? "#ff8fc8" : "#b06ad0"} strokeWidth={4} fill="none" opacity={0.4} filter="url(#b2)" />
      ))}
      <path d={`M ${-60 + sw * 0.3},-800 C -40,-860 40,-860 ${60 + sw * 0.3},-800`} stroke="#ff8fc8" strokeWidth={4} fill="none" opacity={0.45} filter="url(#b2)" />
      {/* løse hårtotter */}
      <path d={`M -100,-590 C -120,-540 ${-118 + sw},-500 ${-108 + sw},-470`} stroke="#120a1c" strokeWidth={5} fill="none" />
      <path d={`M 96,-600 C 120,-550 ${114 - sw},-510 ${100 - sw},-480`} stroke="#120a1c" strokeWidth={5} fill="none" />
      {/* guld-ørering */}
      <ellipse cx={-118} cy={-600} rx={10} ry={16} fill="none" stroke="#ffd27a" strokeWidth={4} />
    </g>
  );
};
