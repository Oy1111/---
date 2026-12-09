import React from "react";
import { Cloud, Moon, Sparkle, Stars } from "./parts";
import { SuvRear } from "./Car";

/** Det klassiske airbrush-tryk (1080×1920): solnedgang, måne, skyer, SUV'en bagfra og ENZYM i boble-bogstaver. */
export const PrintArt: React.FC<{ t: number; id: string; glow?: number; title?: string; sub?: string; titleO?: number; carY?: number; carW?: number; carO?: number; brake?: number }> = ({
  t, id, glow = 0, title = "ENZYM", sub = "", titleO = 1, carY = 1800, carW = 520, carO = 1, brake,
}) => (
  <g>
    <defs>
      <linearGradient id={id + "sky"} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#120a30" />
        <stop offset="0.35" stopColor="#3a1f6a" />
        <stop offset="0.6" stopColor="#c04a90" />
        <stop offset="0.75" stopColor="#ffad7a" />
        <stop offset="0.76" stopColor="#2a1440" />
        <stop offset="1" stopColor="#120a1e" />
      </linearGradient>
      <linearGradient id={id + "tt"} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#fff6e8" />
        <stop offset="0.35" stopColor="#ffd0a0" />
        <stop offset="0.62" stopColor="#ff8fa8" />
        <stop offset="0.85" stopColor="#d94fa0" />
        <stop offset="1" stopColor="#7a3aa8" />
      </linearGradient>
    </defs>
    <rect width={1080} height={1920} fill={`url(#${id}sky)`} />
    <Stars n={70} seed={id} w={1080} h={900} t={t} />
    <Moon x={540} y={860} r={300} glow={1 + glow * 0.6} />
    <Cloud n="cloud1" x={160} y={1200} w={900} o={0.9} />
    <Cloud n="cloud3" x={930} y={1220} w={900} o={0.9} flip />
    <polygon points="520,1460 560,1460 1300,1920 -220,1920" fill="#1a1230" />
    <line x1={540} y1={1480} x2={540} y2={1920} stroke="#fff3f8" strokeWidth={10} strokeDasharray="50 60" opacity={0.6} />
    <g opacity={carO}>
      <SuvRear x={540} y={carY} w={carW} brake={brake ?? 0.4 + glow * 0.6} t={t} id={id + "car"} />
    </g>
    <g opacity={titleO}>
    <text x={540} y={430} textAnchor="middle" fontFamily="Bagel" fontSize={250} fill={`url(#${id}tt)`} stroke="#2a0a3a" strokeWidth={10} paintOrder="stroke">
      {title}
    </text>
    <path d="M 220,330 Q 540,250 860,330" stroke="#fff" strokeWidth={10} fill="none" opacity={0.5} strokeLinecap="round" />
    <Sparkle x={870} y={250} s={90} o={0.9} rot={t * 30} />
    <Sparkle x={200} y={470} s={60} o={0.8} rot={-t * 30} />
    {sub && (
      <text x={540} y={590} textAnchor="middle" fontFamily="Yellowtail" fontSize={150} fill="#ffc39e" stroke="#2a0a3a" strokeWidth={8} paintOrder="stroke">
        {sub}
      </text>
    )}
    </g>
  </g>
);
