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

const SKIN = "#a8714c";
const SKIN_L = "#e2ad84";

export const HeroDefs: React.FC = () => (
  <defs>
    <radialGradient id="hSkin" cx="0.62" cy="0.45" r="0.75">
      <stop offset="0" stopColor="#d49c72" />
      <stop offset="0.45" stopColor={SKIN} />
      <stop offset="1" stopColor="#5a3420" />
    </radialGradient>
    <linearGradient id="hNeck" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#3e2416" />
      <stop offset="0.6" stopColor="#87553a" />
      <stop offset="1" stopColor="#9a6545" />
    </linearGradient>
    <linearGradient id="hJacket" x1="0" y1="0" x2="1" y2="0.3">
      <stop offset="0" stopColor="#14263f" />
      <stop offset="0.35" stopColor="#25446c" />
      <stop offset="0.7" stopColor="#2e5280" />
      <stop offset="1" stopColor="#15283f" />
    </linearGradient>
    <pattern id="hTwill" patternUnits="userSpaceOnUse" width={8} height={8} patternTransform="rotate(35)">
      <rect width={8} height={8} fill="none" />
      <rect width={3} height={8} fill="#8fb0d8" opacity={0.09} />
    </pattern>
    <linearGradient id="hCap" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#26324e" />
      <stop offset="0.5" stopColor="#141b2e" />
      <stop offset="1" stopColor="#080b14" />
    </linearGradient>
    <linearGradient id="hSilver" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#ffffff" />
      <stop offset="0.4" stopColor="#c9cfdb" />
      <stop offset="0.75" stopColor="#6a7284" />
      <stop offset="1" stopColor="#e8ecf4" />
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
        <Locs t={s.t} front={false} />
        <path d={BODY} fill="url(#hJacket)" />
        <g clipPath="url(#hBodyClip)">
          {/* denim-twill + slid */}
          <rect x={-440} y={160} width={880} height={820} fill="url(#hTwill)" />
          <ellipse cx={-170} cy={520} rx={90} ry={160} fill="#6d93c4" opacity={0.18} filter="url(#hSoft20)" />
          <ellipse cx={170} cy={500} rx={90} ry={160} fill="#6d93c4" opacity={0.2} filter="url(#hSoft20)" />
          {/* bryst-yoke og lommer med kobbersøm */}
          {[-1, 1].map((sd) => (
            <g key={sd}>
              <path d={`M${sd * 96},330 C${sd * 160},318 ${sd * 240},312 ${sd * 320},330`} stroke="#0e1b2e" strokeWidth={5} fill="none" />
              <path d={`M${sd * 96},338 C${sd * 160},326 ${sd * 240},320 ${sd * 320},338`} stroke="#d0934e" strokeWidth={2.5} strokeDasharray="7 6" fill="none" />
              <path d={`M${sd * 130},400 L${sd * 250},400 L${sd * 245},470 L${sd * 190},486 L${sd * 135},470Z`} fill="#1d3758" stroke="#0e1b2e" strokeWidth={4} />
              <path d={`M${sd * 138},408 L${sd * 242},408 L${sd * 238},462 L${sd * 190},476 L${sd * 142},462Z`} fill="none" stroke="#d0934e" strokeWidth={2.2} strokeDasharray="6 5" />
              <circle cx={sd * 190} cy={452} r={10} fill="url(#gRose)" stroke="#5a3418" strokeWidth={2} />
              <path d={`M${sd * 112},500 L${sd * 112},980`} stroke="#d0934e" strokeWidth={2.2} strokeDasharray="7 6" opacity={0.8} />
              <path d={`M${sd * 270},250 C${sd * 258},420 ${sd * 258},700 ${sd * 270},980`} stroke="#0e1b2e" strokeWidth={6} fill="none" opacity={0.8} />
              <path d={`M${sd * 262},250 C${sd * 250},420 ${sd * 250},700 ${sd * 262},980`} stroke="#d0934e" strokeWidth={2} strokeDasharray="7 6" fill="none" opacity={0.7} />
            </g>
          ))}
          {/* rim-lys: koldt venstre, varmt højre */}
          <path d={BODY} fill="none" stroke={rimCold} strokeWidth={16} opacity={coldA} filter="url(#hSoft3)" transform="translate(-4,0)" />
          <path d={BODY} fill="none" stroke={rimWarm} strokeWidth={18} opacity={warmA} filter="url(#hSoft3)" transform="translate(5,0)" clipPath="url(#hRightHalf)" />
          <rect x={-440} y={160} width={880} height={820} fill="url(#hQuilt)" opacity={0.6} />
        </g>
        <defs>
          <clipPath id="hRightHalf">
            <rect x={0} y={0} width={500} height={1000} />
          </clipPath>
        </defs>
        {/* T-shirt i halsåbningen */}
        <path d="M-86,176 C-60,236 60,236 86,176 L100,990 L-100,990Z" fill="url(#hTee)" />
        <path d="M-60,200 C-30,226 30,226 60,200" stroke="#b9b4aa" strokeWidth={6} fill="none" />
        {[-1, 1].map((sd) => (
          <g key={sd}>
            <path d={`M${sd * 92},250 L${sd * 104},990`} stroke="#0e1b2e" strokeWidth={14} />
            <path d={`M${sd * 92},250 L${sd * 104},990`} stroke="#c9cfdb" strokeWidth={4} strokeDasharray="3 4" opacity={0.8} />
          </g>
        ))}
        {/* hals */}
        <path d="M-56,96 L-62,200 C-40,232 40,232 62,200 L56,96Z" fill="url(#hNeck)" />
        <path d="M-10,150 C0,160 10,160 18,150" stroke="#2a160c" strokeWidth={3} fill="none" opacity={0.5} />
        {/* høj puffer-krave, åben foran */}
        <path d="M-176,196 C-150,150 -110,128 -66,130 L-92,290 L-150,250Z" fill="#1c3352" />
        <path d="M176,196 C150,150 110,128 66,130 L92,290 L150,250Z" fill="#24416a" />
        <path d="M-168,200 C-146,158 -110,140 -72,140" stroke="#d0934e" strokeWidth={2.2} strokeDasharray="6 5" fill="none" />
        <path d="M168,200 C146,158 110,140 72,140" stroke="#d0934e" strokeWidth={2.2} strokeDasharray="6 5" fill="none" />
        <path d="M150,250 L92,290 L66,130" stroke={rimWarm} strokeWidth={3} fill="none" opacity={0.2 + dawn * 0.5} />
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
</g>
      ))}
      <path d={HEAD} fill="url(#hSkin)" />
      <g clipPath="url(#hHeadClip)">
        {/* skyggeside (venstre, væk fra varmt lys) */}
        <path d="M-120,-160 L-30,-160 C-60,-60 -70,40 -40,140 L-120,140Z" fill="#1c0e07" opacity={0.26 - dawn * 0.08} filter="url(#hSoft)" />
        {/* kindben-højlys */}
        <ellipse cx={58} cy={30} rx={26} ry={16} fill={SKIN_L} opacity={0.45} filter="url(#hSoft)" />
        <ellipse cx={-56} cy={32} rx={20} ry={12} fill={SKIN_L} opacity={0.15} filter="url(#hSoft)" />
        {/* pande-glans */}
        <ellipse cx={22} cy={-36} rx={34} ry={10} fill="#efbd94" opacity={0.3} filter="url(#hSoft)" />
        {/* skygge fra cap'en på panden */}
        <rect x={-120} y={-120} width={240} height={70} fill="#2a160c" opacity={0.5} filter="url(#hSoft)" />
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
      {/* cap: mørk navy crown, lys underside på skyggen (intet logo) */}
      <path d="M-106,-80 C-112,-150 -64,-190 0,-190 C64,-190 112,-150 106,-80 C70,-94 -70,-94 -106,-80Z" fill="url(#hCap)" />
      {[-60, -22, 22, 60].map((x) => (
        <path key={x} d={`M0,-188 Q${x * 0.9},-140 ${x * 1.5},-88`} stroke="#000" strokeWidth={2.5} fill="none" opacity={0.5} />
      ))}
      <ellipse cx={0} cy={-188} rx={9} ry={5} fill="#141b2e" />
      <path d="M-70,-150 C-40,-170 20,-174 60,-160" stroke="#4a5a80" strokeWidth={6} fill="none" opacity={0.35} strokeLinecap="round" />
      {/* lille broderet stjerne (eget mærke) */}
      <path d="M0,-150 L5,-138 L18,-138 L8,-130 L12,-117 L0,-125 L-12,-117 L-8,-130 L-18,-138 L-5,-138Z" fill="#f2efe6" opacity={0.92} />
      {/* skygge: set lidt nedefra -> lys underside */}
      <defs>
        <linearGradient id="hBrim" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#7a5c56" />
          <stop offset="0.5" stopColor="#c9a397" />
          <stop offset="1" stopColor="#ecccbe" />
        </linearGradient>
      </defs>
      <path d="M-150,-90 C-90,-110 90,-110 150,-90 C150,-76 90,-50 0,-47 C-90,-50 -150,-76 -150,-90Z" fill="url(#hBrim)" />
      <path d="M-150,-90 C-150,-76 -90,-50 0,-47 C90,-50 150,-76 150,-90" stroke="#0c1222" strokeWidth={6} fill="none" />
      <path d="M-150,-90 C-90,-110 90,-110 150,-90" stroke="#0a0e1a" strokeWidth={8} fill="none" />
      {[0, 1, 2, 3].map((i) => (
        <path key={i} d={`M${-138 + i * 6},${-84 + i * 4} C${-80},${-60 + i * 4} 80,${-60 + i * 4} ${138 - i * 6},${-84 + i * 4}`} stroke="#8a6a60" strokeWidth={1.6} fill="none" opacity={0.5} />
      ))}
      {/* lille sølv-mærkat på skyggen */}
      <rect x={56} y={-70} width={24} height={14} rx={7} fill="url(#hSilver)" opacity={0.9} />
      {/* øjne */}
      {eye(-1)}
      {eye(1)}
      {/* næse */}
      <path d="M-6,-10 C-8,10 -12,28 -24,40 C-28,48 -20,56 -10,52 C-4,58 4,58 10,52 C20,56 28,48 24,40 C12,28 8,10 6,-10" fill="#7a4a30" opacity={0.32} />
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
      <Locs t={s.t} front />
    </g>
  );
};

/** Dreadlocks der hænger fra under cap'en ned over skuldrene (krop-koordinater). */
const LOCS: [number, number, number, number, number][] = (() => {
  // [x0, y0, x1, y1, tykkelse]
  const out: [number, number, number, number, number][] = [];
  let sd = 11;
  const r = () => {
    sd = (sd * 9301 + 49297) % 233280;
    return sd / 233280;
  };
  for (const side of [-1, 1]) {
    for (let i = 0; i < 5; i++) {
      const x0 = side * (112 + i * 9 + r() * 6);
      const y0 = -100 + i * 12;
      const x1 = side * (124 + i * 22 + r() * 16);
      const y1 = 340 + r() * 190 - i * 6;
      out.push([x0, y0, x1, y1, 25 + r() * 7]);
    }
  }
  return out;
})();
const BACKLOCS: [number, number, number, number, number][] = [-1, 1].flatMap((side) =>
  [0, 1, 2, 3].map((i) => [side * (60 + i * 14), -130, side * (150 + i * 26), 220 + i * 20, 20] as [number, number, number, number, number]),
);

const Locs: React.FC<{ t: number; front: boolean }> = ({ t, front }) => {
  const L = front ? LOCS : BACKLOCS;
  return (
    <g>
      {L.map(([x0, y0, x1, y1, w], i) => {
        const sw = Math.sin(t * 1.6 + i * 0.7) * 6;
        const cx = (x0 + x1) / 2 + Math.sign(x0) * 48;
        const cy = (y0 + y1) / 2 - 40;
        const d = `M${x0},${y0} Q${cx},${cy} ${x1 + sw},${y1}`;
        const col = i % 3 === 0 ? "#2c1a0e" : i % 3 === 1 ? "#22140b" : "#35200f";
        return (
          <g key={i}>
            {front && <path d={d} stroke="#000" strokeWidth={w + 6} fill="none" opacity={0.3} strokeLinecap="round" transform="translate(3,6)" />}
            <path d={d} stroke={front ? col : "#160c06"} strokeWidth={w} fill="none" strokeLinecap="round" />
            {front && (
              <>
                <path d={d} stroke="#5e3c22" strokeWidth={w * 0.55} fill="none" strokeDasharray={`11 ${8 + (i % 3) * 2}`} strokeDashoffset={i * 3} strokeLinecap="round" opacity={0.75} />
                <path d={d} stroke="#a0704a" strokeWidth={2.2} fill="none" transform={`translate(${-Math.sign(x0) * w * 0.22},0)`} opacity={0.35} />
              </>
            )}
          </g>
        );
      })}
    </g>
  );
};

/** Sølvkæde (rolo) med et ornamenteret kors-vedhæng */
const Chain: React.FC<{ dawn: number }> = ({ dawn }) => {
  const N = 46;
  const pts: [number, number][] = [];
  for (let i = 0; i < N; i++) {
    const u = i / (N - 1);
    pts.push([-82 + u * 164, 186 + Math.sin(u * Math.PI) * 250]);
  }
  return (
    <g>
      {pts.map(([x, y], i) => (
        <ellipse key={i} cx={x} cy={y} rx={4.6} ry={3.6} fill="none" stroke="url(#hSilver)" strokeWidth={2.6} />
      ))}
      <g transform="translate(0,452)">
        <circle cy={-6} r={6} fill="none" stroke="url(#hSilver)" strokeWidth={3} />
        <path d="M-7,0 L7,0 L7,22 L26,22 L26,36 L7,36 L7,84 L-7,84 L-7,36 L-26,36 L-26,22 L-7,22Z" fill="url(#hSilver)" stroke="#4a5060" strokeWidth={2} />
        <circle cy={29} r={7} fill="#8a92a6" stroke="#e8ecf4" strokeWidth={2} />
        <circle cx={-3} cy={10} r={2.4} fill="#fff" opacity={0.6 + dawn * 0.4} />
      </g>
    </g>
  );
};
