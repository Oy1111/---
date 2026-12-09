import React from "react";
import { clamp } from "../lib";

/**
 * Hovedpersonen: egen stiliseret karakter (inspireret af kunstneren, ikke et foto).
 * Forfra, fra livet og op. Lokal origo = midten af ansigtet (mellem øjnene, lidt under).
 * Hoved ~200 bredt. Kort twist-hår med fade, kort skæg, guldkæde, sort puffer med høj krave.
 * light: 0 = måne (kold rim venstre), 1 = solopgang (varmt lys fra højre/bag).
 */
export type HeroState = {
  t: number;
  talk: number; // 0..1 mund åben
  blink: number; // 0..1
  look: number; // -1..1 øjne til siden
  smile: number; // 0..1
  dawn: number; // 0..1
  breath: number;
  tilt: number; // grader
  bald?: number; // ikke brugt på helten
};

const SKIN = "#8b5a3c";
const SKIN_L = "#c08860";

export const HeroDefs: React.FC = () => (
  <defs>
    <radialGradient id="hSkin" cx="0.62" cy="0.4" r="0.75">
      <stop offset="0" stopColor="#b47d56" />
      <stop offset="0.45" stopColor={SKIN} />
      <stop offset="1" stopColor="#3e2416" />
    </radialGradient>
    <linearGradient id="hNeck" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#2e1a10" />
      <stop offset="0.6" stopColor="#6a422b" />
      <stop offset="1" stopColor="#7a4d33" />
    </linearGradient>
    <linearGradient id="hJacket" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#07080c" />
      <stop offset="0.35" stopColor="#15171f" />
      <stop offset="0.7" stopColor="#1d1f29" />
      <stop offset="1" stopColor="#0a0b10" />
    </linearGradient>
    <linearGradient id="hQuilt" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#3a3e52" stopOpacity="0.9" />
      <stop offset="0.35" stopColor="#151720" stopOpacity="0" />
      <stop offset="1" stopColor="#000" stopOpacity="0.75" />
    </linearGradient>
    <linearGradient id="hGold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#fff3c4" />
      <stop offset="0.35" stopColor="#f2c55a" />
      <stop offset="0.7" stopColor="#b07a1c" />
      <stop offset="1" stopColor="#ffe08a" />
    </linearGradient>
    <linearGradient id="hTee" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#d8d4cc" />
      <stop offset="1" stopColor="#8e8a84" />
    </linearGradient>
    <radialGradient id="hIris" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#1a0d06" />
      <stop offset="0.45" stopColor="#3b210f" />
      <stop offset="0.85" stopColor="#6b4022" />
      <stop offset="1" stopColor="#1a0d06" />
    </radialGradient>
    <filter id="hSoft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="9" />
    </filter>
    <filter id="hSoft3" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" />
    </filter>
    <filter id="hSoft20" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="22" />
    </filter>
    <clipPath id="hHeadClip">
      <path d={HEAD} />
    </clipPath>
    <clipPath id="hBodyClip">
      <path d={BODY} />
    </clipPath>
  </defs>
);

const HEAD = "M-96,-34 C-99,-112 -58,-150 0,-150 C58,-150 99,-112 96,-34 C95,22 86,70 58,106 C38,130 -38,130 -58,106 C-86,70 -95,22 -96,-34Z";
const BODY =
  "M-90,168 C-150,176 -220,196 -268,236 C-318,276 -340,350 -350,450 L-372,980 L372,980 L350,450 C340,350 318,276 268,236 C220,196 150,176 90,168Z";

/** Twist-hår: små snoede tufter på toppen */
const TWISTS: [number, number, number][] = (() => {
  const out: [number, number, number][] = [];
  let s = 7;
  const r = () => {
    s = (s * 9301 + 49297) % 233280;
    return s / 233280;
  };
  for (let row = 0; row < 5; row++) {
    const y = -168 + row * 13;
    const half = 66 + row * 9;
    const n = 9 + row;
    for (let i = 0; i < n; i++) {
      const x = -half + (i / (n - 1)) * half * 2 + (r() - 0.5) * 8;
      out.push([x, y + (r() - 0.5) * 6 + Math.abs(x) * Math.abs(x) * 0.0016, 9 + r() * 4]);
    }
  }
  return out;
})();

export const Hero: React.FC<{ s: HeroState; rimCold: string; rimWarm: string }> = ({ s, rimCold, rimWarm }) => {
  const { talk, blink, look, smile, dawn, breath } = s;
  const eyeOpen = 1 - clamp(blink);
  const mo = clamp(talk);
  const sm = clamp(smile);
  const warmA = 0.25 + dawn * 0.75;
  const coldA = 0.85 - dawn * 0.55;
  // øje
  const eye = (side: -1 | 1) => {
    const cx = side * 41;
    const cy = -8;
    return (
      <g key={side}>
        {/* øjenhule-skygge */}
        <ellipse cx={cx} cy={cy - 2} rx={30} ry={17} fill="#2a160c" opacity={0.35} filter="url(#hSoft3)" />
        <g transform={`translate(${cx},${cy}) scale(1,${Math.max(0.06, eyeOpen)})`}>
          <path d="M-22,0 C-14,-12 12,-13 22,-1 C12,9 -12,10 -22,0Z" fill="#efe6da" />
          <clipPath id={`hEye${side}`}>
            <path d="M-22,0 C-14,-12 12,-13 22,-1 C12,9 -12,10 -22,0Z" />
          </clipPath>
          <g clipPath={`url(#hEye${side})`}>
            <circle cx={look * 7} cy={-1} r={11} fill="url(#hIris)" />
            <circle cx={look * 7} cy={-1} r={5} fill="#050302" />
            <circle cx={look * 7 + 4} cy={-5} r={3} fill="#fff" />
            <circle cx={look * 7 - 4} cy={3} r={1.4} fill="#fff" opacity={0.6} />
            {/* overlågs-skygge på øjeæblet */}
            <rect x={-24} y={-14} width={48} height={8} fill="#3a2214" opacity={0.45} />
          </g>
          {/* øvre låg + vipper */}
          <path d="M-24,1 C-15,-14 13,-15 24,-1" stroke="#140a05" strokeWidth={4.5} fill="none" strokeLinecap="round" />
          <path d="M-20,8 C-10,11 10,10 20,4" stroke="#4a2a18" strokeWidth={1.6} fill="none" opacity={0.6} />
        </g>
        {/* låg-fold */}
        <path d={`M${cx - 22},${cy - 15} C${cx - 10},${cy - 25} ${cx + 12},${cy - 25} ${cx + 24},${cy - 13}`} stroke="#3a2012" strokeWidth={2} fill="none" opacity={0.6} />
        {/* bryn */}
        <path
          d={
            side < 0
              ? `M${cx - 30},${cy - 30} C${cx - 18},${cy - 42} ${cx + 6},${cy - 44} ${cx + 26},${cy - 36} L${cx + 25},${cy - 30} C${cx + 6},${cy - 35} ${cx - 16},${cy - 34} ${cx - 30},${cy - 26}Z`
              : `M${cx + 30},${cy - 30} C${cx + 18},${cy - 42} ${cx - 6},${cy - 44} ${cx - 26},${cy - 36} L${cx - 25},${cy - 30} C${cx - 6},${cy - 35} ${cx + 16},${cy - 34} ${cx + 30},${cy - 26}Z`
          }
          fill="#120904"
        />
      </g>
    );
  };
  const mw = 34 + sm * 6;
  const corner = -sm * 7;
  return (
    <g transform={`rotate(${s.tilt})`}>
      {/* ---------- KROP ---------- */}
      <g transform={`translate(0,${breath * 3})`}>
        {/* slagskygge bag figuren (giver dybde mod himlen) */}
        <path d={BODY} fill="#000" opacity={0.45} transform="translate(0,20) scale(1.04)" filter="url(#hSoft20)" />
        <path d={BODY} fill="url(#hJacket)" />
        <g clipPath="url(#hBodyClip)">
          {/* puffer-kamre */}
          {Array.from({ length: 9 }).map((_, i) => {
            const y = 250 + i * 82;
            return (
              <g key={i}>
                <path d={`M-440,${y} Q0,${y + 34} 440,${y}`} stroke="#000" strokeWidth={7} fill="none" opacity={0.85} />
                <path d={`M-440,${y + 6} Q0,${y + 40} 440,${y + 6}`} stroke="#4a4f66" strokeWidth={3} fill="none" opacity={0.25} />
                {/* satin-glans på hvert kammer */}
                <path d={`M-300,${y + 40} Q0,${y + 70} 300,${y + 40}`} stroke="#8a93b8" strokeWidth={10} fill="none" opacity={0.08 + dawn * 0.06} filter="url(#hSoft3)" />
              </g>
            );
          })}
          {/* lodrette sømme ved ærmerne */}
          <path d="M-262,230 C-250,400 -250,700 -262,980" stroke="#000" strokeWidth={8} fill="none" opacity={0.7} />
          <path d="M262,230 C250,400 250,700 262,980" stroke="#000" strokeWidth={8} fill="none" opacity={0.7} />
          {/* lynlås */}
          <path d="M0,300 L0,980" stroke="#2b2e3a" strokeWidth={10} />
          <path d="M0,300 L0,980" stroke="#9aa0b8" strokeWidth={2} strokeDasharray="4 6" opacity={0.6} />
          {/* rim-lys: koldt venstre, varmt højre */}
          <path d={BODY} fill="none" stroke={rimCold} strokeWidth={16} opacity={coldA} filter="url(#hSoft3)" transform="translate(-4,0)" />
          <path d={BODY} fill="none" stroke={rimWarm} strokeWidth={18} opacity={warmA} filter="url(#hSoft3)" transform="translate(5,0)" clipPath="url(#hRightHalf)" />
          <rect x={-440} y={160} width={880} height={820} fill="url(#hQuilt)" />
        </g>
        <defs>
          <clipPath id="hRightHalf">
            <rect x={0} y={0} width={500} height={1000} />
          </clipPath>
        </defs>
        {/* T-shirt i halsåbningen */}
        <path d="M-78,180 C-60,250 60,250 78,180 L70,320 L-70,320Z" fill="url(#hTee)" />
        {/* hals */}
        <path d="M-56,96 L-62,200 C-40,232 40,232 62,200 L56,96Z" fill="url(#hNeck)" />
        <path d="M-10,150 C0,160 10,160 18,150" stroke="#2a160c" strokeWidth={3} fill="none" opacity={0.5} />
        {/* høj puffer-krave, åben foran */}
        <path d="M-150,182 C-140,120 -100,96 -64,118 L-70,238 C-100,250 -140,236 -150,182Z" fill="#14161d" />
        <path d="M150,182 C140,120 100,96 64,118 L70,238 C100,250 140,236 150,182Z" fill="#1a1c25" />
        <path d="M-140,170 C-130,130 -100,112 -70,128" stroke="#3a3f55" strokeWidth={4} fill="none" opacity={0.6} />
        <path d="M140,170 C130,130 100,112 70,128" stroke={rimWarm} strokeWidth={4} fill="none" opacity={0.3 + dawn * 0.5} />
        {/* guldkæde (cuban) */}
        <Chain dawn={dawn} />
      </g>

      {/* ---------- HOVED ---------- */}
      <g transform="translate(0,-14) scale(1.2)">
      {/* ører */}
      {[-1, 1].map((sd) => (
        <g key={sd}>
          <path d={`M${sd * 92},-40 C${sd * 122},-50 ${sd * 124},10 ${sd * 98},22 Z`} fill={sd < 0 ? "#5c3826" : "#8b5a3c"} />
          <path d={`M${sd * 98},-30 C${sd * 114},-34 ${sd * 114},4 ${sd * 100},10`} stroke="#3a2012" strokeWidth={3} fill="none" opacity={0.6} />
          {/* diamant-stud */}
          <circle cx={sd * 110} cy={16} r={5} fill="#f4f8ff" />
          <circle cx={sd * 110} cy={16} r={11} fill="#cfe6ff" opacity={0.35 + 0.3 * Math.max(0, Math.sin(s.t * 3 + sd))} filter="url(#hSoft3)" />
        </g>
      ))}
      <path d={HEAD} fill="url(#hSkin)" />
      <g clipPath="url(#hHeadClip)">
        {/* skyggeside (venstre, væk fra varmt lys) */}
        <path d="M-120,-160 L-30,-160 C-60,-60 -70,40 -40,140 L-120,140Z" fill="#1c0e07" opacity={0.42 - dawn * 0.12} filter="url(#hSoft)" />
        {/* kindben-højlys */}
        <ellipse cx={58} cy={30} rx={26} ry={16} fill={SKIN_L} opacity={0.45} filter="url(#hSoft)" />
        <ellipse cx={-56} cy={32} rx={20} ry={12} fill={SKIN_L} opacity={0.15} filter="url(#hSoft)" />
        {/* pande-glans */}
        <ellipse cx={22} cy={-92} rx={40} ry={16} fill="#e2a87c" opacity={0.35} filter="url(#hSoft)" />
        {/* fade i siderne */}
        <path d="M-100,-120 C-96,-80 -96,-50 -94,-30 L-80,-30 C-82,-60 -84,-90 -86,-118Z" fill="#1a0f09" opacity={0.55} filter="url(#hSoft3)" />
        <path d="M100,-120 C96,-80 96,-50 94,-30 L80,-30 C82,-60 84,-90 86,-118Z" fill="#1a0f09" opacity={0.5} filter="url(#hSoft3)" />
        {/* skæg: kort, langs kæben */}
        <path
          d={`M-92,0 C-90,50 -74,92 -46,114 C-20,132 20,132 46,114 C74,92 90,50 92,0 L84,0 C82,40 66,70 50,78 C30,${86 + mo * 16} -30,${86 + mo * 16} -50,78 C-66,70 -82,40 -84,0Z`}
          fill="#140a05"
          opacity={0.82}
          filter="url(#hSoft3)"
        />
        {/* skæg-tekstur */}
        {Array.from({ length: 40 }).map((_, i) => {
          const a = (i / 39) * Math.PI;
          const x = Math.cos(a) * 82;
          const y = 52 + Math.sin(a) * 66;
          return <circle key={i} cx={x} cy={y} r={2} fill="#3a2516" opacity={0.5} />;
        })}
        {/* rim i ansigtet */}
        <path d={HEAD} fill="none" stroke={rimCold} strokeWidth={7} opacity={coldA * 0.45} transform="translate(-3,0)" filter="url(#hSoft3)" />
        <path d={HEAD} fill="none" stroke={rimWarm} strokeWidth={8} opacity={warmA * 0.6} transform="translate(4,0)" filter="url(#hSoft3)" />
      </g>
      {/* hår: kort twists + skarp line-up */}
      <path d="M-98,-52 C-104,-128 -60,-166 0,-166 C60,-166 104,-128 98,-52 C94,-80 86,-100 72,-110 C30,-124 -30,-124 -72,-110 C-86,-100 -94,-80 -98,-52Z" fill="#0d0805" />
      {TWISTS.map(([x, y, r], i) => (
        <g key={i}>
          <ellipse cx={x} cy={y} rx={r * 0.8} ry={r} fill="#0b0604" />
          <path d={`M${x - r * 0.4},${y - r * 0.6} q${r * 0.5},${r * 0.4} 0,${r * 0.9}`} stroke="#3b2a20" strokeWidth={1.6} fill="none" opacity={0.7} />
          <circle cx={x + r * 0.25} cy={y - r * 0.45} r={1.8} fill={dawn > 0.5 ? "#ffcf8a" : "#8a9cff"} opacity={0.35} />
        </g>
      ))}
      <path d="M-72,-110 C-30,-124 30,-124 72,-110" stroke="#000" strokeWidth={3} fill="none" opacity={0.6} />

      {/* øjne */}
      {eye(-1)}
      {eye(1)}
      {/* næse */}
      <path d="M-6,-10 C-8,10 -12,28 -24,40 C-28,48 -20,56 -10,52 C-4,58 4,58 10,52 C20,56 28,48 24,40 C12,28 8,10 6,-10" fill="#6e4229" opacity={0.6} />
      <path d="M-24,42 C-30,50 -22,58 -12,54" stroke="#2a150a" strokeWidth={3} fill="none" />
      <path d="M24,42 C30,50 22,58 12,54" stroke="#2a150a" strokeWidth={3} fill="none" />
      <ellipse cx={-12} cy={50} rx={6} ry={3.5} fill="#1a0c05" />
      <ellipse cx={12} cy={50} rx={6} ry={3.5} fill="#1a0c05" />
      <path d="M4,-6 C6,10 8,22 10,34" stroke="#d29a70" strokeWidth={4} fill="none" opacity={0.5} strokeLinecap="round" />
      <circle cx={8} cy={42} r={4} fill="#e9b48a" opacity={0.6} />
      {/* overskæg */}
      <path d="M-38,66 C-24,58 -8,60 0,63 C8,60 24,58 38,66 C30,70 16,69 0,70 C-16,69 -30,70 -38,66Z" fill="#120804" opacity={0.9} />
      {/* mund */}
      <g transform="translate(0,78)">
        {/* mundhule */}
        <path d={`M${-mw / 2 - 2},${corner} C-10,${-2} 10,${-2} ${mw / 2 + 2},${corner} C12,${6 + mo * 26} -12,${6 + mo * 26} ${-mw / 2 - 2},${corner}Z`} fill="#2a0b08" />
        {/* tænder (synlige ved smil/tale) */}
        <path d={`M${-mw / 2 + 4},${corner + 1} C-8,1 8,1 ${mw / 2 - 4},${corner + 1} L${mw / 2 - 6},${corner + 3 + Math.min(7, mo * 10 + sm * 5)} C8,${5 + Math.min(7, mo * 10 + sm * 5)} -8,${5 + Math.min(7, mo * 10 + sm * 5)} ${-mw / 2 + 6},${corner + 3 + Math.min(7, mo * 10 + sm * 5)}Z`} fill="#f2ece2" opacity={Math.min(1, mo * 2 + sm)} />
        {/* guld-grill-glimt på én tand ved smil */}
        <rect x={8} y={1} width={6} height={Math.min(7, mo * 10 + sm * 5)} fill="url(#hGold)" opacity={Math.min(1, mo * 2 + sm)} />
        {/* overlæbe */}
        <path d={`M${-mw / 2 - 2},${corner} C-14,-10 -4,-8 0,-5 C4,-8 14,-10 ${mw / 2 + 2},${corner} C10,-1 -10,-1 ${-mw / 2 - 2},${corner}Z`} fill="#5a2e22" />
        {/* underlæbe */}
        <path d={`M${-mw / 2},${corner + 1} C-12,${8 + mo * 28} 12,${8 + mo * 28} ${mw / 2},${corner + 1} C12,${16 + mo * 28} -12,${16 + mo * 28} ${-mw / 2},${corner + 1}Z`} fill="#6e3a2c" />
        <ellipse cx={4} cy={11 + mo * 28} rx={9} ry={2.5} fill="#c58a76" opacity={0.5} />
        {/* smilerynker */}
        <path d={`M${-mw / 2 - 10},${corner - 18} C${-mw / 2 - 16},${corner - 6} ${-mw / 2 - 12},${corner + 6} ${-mw / 2 - 4},${corner + 10}`} stroke="#3a1f12" strokeWidth={2.4} fill="none" opacity={0.25 + sm * 0.5} />
        <path d={`M${mw / 2 + 10},${corner - 18} C${mw / 2 + 16},${corner - 6} ${mw / 2 + 12},${corner + 6} ${mw / 2 + 4},${corner + 10}`} stroke="#3a1f12" strokeWidth={2.4} fill="none" opacity={0.25 + sm * 0.5} />
      </g>
      {/* hage-skæg ovenpå */}
      <path d={`M-22,${106 + mo * 22} C-10,${116 + mo * 22} 10,${116 + mo * 22} 22,${106 + mo * 22} C14,${124 + mo * 18} -14,${124 + mo * 18} -22,${106 + mo * 22}Z`} fill="#0e0603" opacity={0.9} />
      </g>
    </g>
  );
};

/** Cuban-kæde langs en kurve over T-shirten */
const Chain: React.FC<{ dawn: number }> = ({ dawn }) => {
  const N = 34;
  const pts: [number, number, number][] = [];
  for (let i = 0; i < N; i++) {
    const u = i / (N - 1);
    const x = -96 + u * 192;
    const y = 192 + Math.sin(u * Math.PI) * 120;
    const a = Math.atan2(Math.cos(u * Math.PI) * 120 * Math.PI, 192);
    pts.push([x, y, (a * 180) / Math.PI]);
  }
  return (
    <g>
      <path d={`M-96,192 Q0,${192 + 240} 96,192`} stroke="#000" strokeWidth={22} fill="none" opacity={0.35} filter="url(#hSoft3)" transform="translate(0,8)" />
      {pts.map(([x, y, a], i) => (
        <g key={i} transform={`translate(${x},${y}) rotate(${a})`}>
          <ellipse rx={9} ry={7} fill="url(#hGold)" stroke="#6b4510" strokeWidth={1.4} />
          <ellipse rx={4} ry={2} fill="#7a5214" />
          <ellipse cx={-2} cy={-3} rx={3} ry={1.4} fill="#fffbe6" opacity={0.85} />
        </g>
      ))}
      {/* vedhæng: lille medalje (sejr) */}
      <g transform="translate(0,328)">
        <circle r={26} fill="url(#hGold)" stroke="#6b4510" strokeWidth={2} />
        <circle r={19} fill="none" stroke="#8a5e16" strokeWidth={2} />
        <path d="M0,-13 L3.8,-4 L13,-4 L5.6,2 L8.4,11 L0,5.6 L-8.4,11 L-5.6,2 L-13,-4 L-3.8,-4Z" fill="#8a5e16" />
        <circle cx={-8} cy={-10} r={3} fill="#fffbe6" opacity={0.6 + dawn * 0.4} />
      </g>
    </g>
  );
};
