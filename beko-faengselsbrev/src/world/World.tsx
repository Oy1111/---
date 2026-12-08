import React from "react";
import { random } from "remotion";
import { Bust, BustLook } from "./Bust";
import { Person, Look } from "./Person";
import { C } from "./cues";
import { clamp, easeOut, smooth } from "../lib";

export const FLOOR = 2000;
/** Verdenens zoner (world units) */
export const Z = { home1: 2200, wall0: 2520, strip0: 3300, strip1: 3370, cell1: 4900 };

const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
const win = (t: number, a: number, b: number, fi = 0.3, fo = 0.4) => clamp((t - a) / fi) * (1 - clamp((t - b) / fo));
const pulse = (t: number, a: number, d = 0.5) => (t >= a && t < a + d ? Math.exp(-((t - a) / d) * 4) : 0);

const MOM: BustLook = { skin: "#b07a58", hair: "bun", hairC: "#1c120c", top: "#6a4a5a", topKind: "cardigan", female: true };
const NARR: Look = { skin: "#8a5a3e", top: "#23262e", topKind: "hoodie", pants: "#16161a", pantsKind: "track", shoes: "#f0eee8", hair: "fade", beard: true };
const COUS: Look = { skin: "#7e5038", top: "#59626c", topKind: "jacket", pants: "#59626c", pantsKind: "track", shoes: "#dcdcd8", hair: "fade", beard: true };
const SIS: Look = { skin: "#a8724f", top: "#b8506e", topKind: "puffer", pants: "#2a3350", pantsKind: "jeans", shoes: "#f4f0ea", hair: "long", hairC: "#1a0f08" };

/* ------------------------------------------------------------------ fælles */

/** Simpel silhuet (skygge på muren). Fødder i (0,0), højde h. */
const Sil: React.FC<{ x: number; y: number; h: number; kid?: number; op?: number }> = ({ x, y, h, kid = 0, op = 0.6 }) => {
  const s = h / 100;
  const hr = 8 + kid * 3; // børn har større hoved
  return (
    <g transform={`translate(${x},${y}) scale(${s})`} opacity={op} filter="url(#fBlur6)">
      <circle cx={0} cy={-100 + hr} r={hr} fill="#000" />
      <path d={`M-12,${-82 + kid * 5} C-14,-70 -14,-58 -10,-48 L10,-48 C14,-58 14,-70 12,${-82 + kid * 5}Z`} fill="#000" />
      <path d={`M-10,-50 L-12,0 L-4,0 L0,-30 L4,0 L12,0 L10,-50Z`} fill="#000" />
      <path d={`M-12,${-80 + kid * 5} L-22,-50 L-17,-48 L-8,-70Z M12,${-80 + kid * 5} L${kid ? 24 : 20},${kid ? -66 : -50} L${kid ? 20 : 15},${kid ? -62 : -48} L8,-70Z`} fill="#000" />
      {kid > 0.5 && <circle cx={30} cy={-62} r={9} fill="#000" />}
    </g>
  );
};

/** Nattehimmel + måne + stjerner i et rektangel. day 0..1 skifter mod dag. */
const SkyRect: React.FC<{ x: number; y: number; w: number; h: number; t: number; day?: number; moon?: [number, number]; seed: string }> = ({ x, y, w, h, t, day = 0, moon, seed }) => (
  <g>
    <rect x={x} y={y} width={w} height={h} fill="url(#gNightSky)" />
    <rect x={x} y={y} width={w} height={h} fill="url(#gDaySky)" opacity={day} />
    {Array.from({ length: Math.round((w * h) / 26000) }).map((_, i) => (
      <circle key={i} cx={x + random(`${seed}x${i}`) * w} cy={y + random(`${seed}y${i}`) * h * 0.7} r={1 + random(`${seed}r${i}`) * 2.2} fill="#fff" opacity={(0.25 + 0.5 * Math.abs(Math.sin(t * 1.3 + i))) * (1 - day)} />
    ))}
    {moon && (
      <g opacity={1 - day}>
        <circle cx={moon[0]} cy={moon[1]} r={170} fill="url(#rMoon)" />
        <circle cx={moon[0]} cy={moon[1]} r={46} fill="#f6f1de" />
        <circle cx={moon[0] + 14} cy={moon[1] - 8} r={40} fill="#0c1430" opacity={0.25} />
      </g>
    )}
  </g>
);

/** Fængselsmur i horisonten (lille, set gennem vinduet). */
const FarPrison: React.FC<{ x: number; y: number; w: number; t: number }> = ({ x, y, w, t }) => (
  <g>
    {/* byen bagved */}
    {Array.from({ length: 14 }).map((_, i) => {
      const bw = w / 10, bh = 60 + random(`fb${i}`) * 170;
      return <rect key={i} x={x - 60 + i * bw * 0.8} y={y - 120 - bh} width={bw * 0.75} height={bh + 120} fill="#0b1024" />;
    })}
    {Array.from({ length: 40 }).map((_, i) => (
      <rect key={`w${i}`} x={x - 40 + random(`fwx${i}`) * w} y={y - 140 - random(`fwy${i}`) * 140} width={6} height={8} fill="#ffc46a" opacity={random(`fwo${i}`) > 0.55 ? 0.8 : 0} />
    ))}
    {/* muren + tårne */}
    <rect x={x - 80} y={y - 70} width={w + 160} height={110} fill="#1b2034" />
    <rect x={x - 80} y={y - 74} width={w + 160} height={8} fill="#39405a" />
    {[0.18, 0.72].map((p, i) => (
      <g key={i}>
        <rect x={x + w * p - 14} y={y - 210} width={28} height={150} fill="#151a2c" />
        <rect x={x + w * p - 34} y={y - 240} width={68} height={40} fill="#1d2338" />
        <circle cx={x + w * p} cy={y - 220} r={60} fill="url(#rBlue)" opacity={0.6 + 0.2 * Math.sin(t * 3 + i)} />
        <circle cx={x + w * p} cy={y - 220} r={6} fill="#eef4ff" />
      </g>
    ))}
    {/* pigtråd-prikker */}
    {Array.from({ length: 36 }).map((_, i) => (
      <circle key={`b${i}`} cx={x - 70 + i * ((w + 140) / 36)} cy={y - 84} r={6} fill="none" stroke="#4a5270" strokeWidth={2} />
    ))}
  </g>
);

/* ------------------------------------------------------------------ HJEMMET */

const Home: React.FC<{ t: number }> = ({ t }) => {
  // lampe: dæmpes på SORT, blafrer, slukkes efter IND'
  const lamp = (1 - 0.4 * ap(t, C.sort, 0.4)) * (1 - 0.75 * ap(t, C.ind, 0.6)) + 0.4 * ap(t, C.ind + 0.6, 0.6) * 0;
  const flick = t > C.sort && t < C.sort + 0.35 ? 0.6 + 0.4 * Math.abs(Math.sin((t - C.sort) * 60)) : 1;
  const L = lamp * flick;
  // døren til hans værelse åbner på TOM' RUM
  const door = ap(t, C.tom1 - 0.25, 0.6);
  const roomLight = win(t, C.rum, C.hjerter + 0.6, 0.2, 0.6) * (0.85 + 0.15 * Math.sin(t * 40) * (t < C.rum + 0.3 ? 1 : 0));
  // billedet: hjerte fyldes på HJERTER, tømmes på TOM; glasset revner på LØGN
  const crack = ap(t, C.logn, 0.25);
  const heartFill = ap(t, C.hjerter, 0.3) * (1 - ap(t, C.tom2, 0.5));
  const heartLine = ap(t, C.hjerter - 0.1, 0.3);
  // søster vokser på ÆLDRE
  const grow = ap(t, C.aeldre - 0.1, 0.6);
  const sisS = 2.55 + grow * 0.5;
  // sol-cyklus i vinduet: SOLEN stiger, SKINNER IKK' bag muren, 4 somre farer forbi
  const sunUp = smooth((t - C.solen + 0.2) / 0.7) * (1 - smooth((t - C.ikk) / 0.5));
  const fastPh = t > C.fire - 0.15 && t < C.somre + 0.9 ? ((t - (C.fire - 0.15)) / ((C.somre + 0.9 - C.fire + 0.15) / 4)) : -1;
  const fastSun = fastPh >= 0 ? Math.sin((fastPh % 1) * Math.PI) : 0;
  const tallies = fastPh >= 0 ? Math.min(4, Math.floor(fastPh + 0.5)) : t >= C.somre + 0.9 ? 4 : 0;
  const day = Math.max(sunUp * 0.55, fastSun * 0.6);
  const sunY = 1300 - Math.max(sunUp * 330, fastSun * 380);
  const sunX = fastPh >= 0 ? 1760 + ((fastPh % 1) * 360) : 1930;
  // fortælleren ved vinduet
  const palm = ap(t, C.jeg - 0.15, 0.4) * (1 - ap(t, C.solen + 0.3, 0.5));
  const fist = ap(t, C.lover - 0.1, 0.35) * (1 - ap(t, C.ind + 0.4, 0.5));
  const mom = {
    nod: ap(t, C.mor - 0.1, 0.4) * (1 - ap(t, C.telefon + 0.6, 0.6)) + ap(t, C.henn + 0.2, 0.6) * 0.4,
    blink: ap(t, C.mor - 0.1, 0.2) * (1 - ap(t, C.mor + 0.9, 0.2)),
    tear: clamp((t - (C.oje - 0.25)) / 1.6),
    look: (t > C.sporg - 0.1 && t < C.kaemper ? [-0.9, 0.3] : t > C.uden && t < C.oje - 0.3 ? [-0.8, 0.4] : [0, 0.7]) as [number, number],
  };
  // telefon
  const flyOn = ap(t, C.fly, 0.2);
  // INDSAT: tremmeskygger glider ind over bordet
  const bars = ap(t, C.indsat - 0.05, 0.35);
  // spørgsmålsboble fra søsteren
  const ask = win(t, C.sporg + 0.1, C.jeg2 - 0.1, 0.2, 0.3);
  return (
    <g>
      {/* væg */}
      <rect x={-400} y={0} width={Z.home1 + 400} height={FLOOR} fill="url(#pWallpaper)" />
      <rect x={-400} y={0} width={Z.home1 + 400} height={FLOOR} fill="#2a1c14" opacity={0.35} />
      <rect x={-400} y={0} width={Z.home1 + 400} height={220} fill="#0d0a0a" />
      <rect x={-400} y={210} width={Z.home1 + 400} height={26} fill="#3a2a20" />
      <rect x={-400} y={FLOOR - 60} width={Z.home1 + 400} height={60} fill="#2a1a10" />
      <rect x={-400} y={FLOOR - 62} width={Z.home1 + 400} height={6} fill="#6a4a30" opacity={0.6} />
      <rect x={-400} y={FLOOR} width={Z.home1 + 400} height={500} fill="url(#pWood)" />
      <rect x={-400} y={FLOOR} width={Z.home1 + 400} height={500} fill="url(#gShadowDown)" />

      {/* --- døråbning til hans værelse --- */}
      <rect x={140} y={860} width={420} height={FLOOR - 860} fill="#07080c" />
      <g opacity={0.25 + roomLight * 0.75}>
        <rect x={140} y={860} width={420} height={FLOOR - 860} fill="#1a2030" />
        <circle cx={350} cy={900} r={260} fill="url(#rWarm)" opacity={roomLight} />
        {/* tom seng */}
        <rect x={190} y={1660} width={330} height={150} rx={10} fill="#2a3448" />
        <rect x={190} y={1640} width={330} height={40} rx={14} fill="#8090a8" />
        <rect x={200} y={1600} width={110} height={50} rx={18} fill="#c8ccd6" />
        <rect x={190} y={1810} width={16} height={190} fill="#141820" />
        <rect x={504} y={1810} width={16} height={190} fill="#141820" />
        {/* plakat + sko der står */}
        <rect x={360} y={1050} width={150} height={210} fill="#3a3a48" />
        <text x={435} y={1170} textAnchor="middle" fontFamily="Anton" fontSize={46} fill="#c8a050" opacity={0.8}>ABI</text>
        <path d="M230,1960 l60,0 l6,-24 l-40,-10Z M320,1960 l60,0 l6,-24 l-40,-10Z" fill="#e8e6e0" opacity={0.8} />
      </g>
      {/* dørbladet (åbner) */}
      <g transform={`translate(140,0) scale(${1 - door * 0.82},1)`}>
        <rect x={0} y={860} width={420} height={FLOOR - 860} fill="#5a3a24" />
        <rect x={40} y={920} width={340} height={420} fill="none" stroke="#3a2414" strokeWidth={10} />
        <rect x={40} y={1400} width={340} height={520} fill="none" stroke="#3a2414" strokeWidth={10} />
        <circle cx={380} cy={1420} r={14} fill="#c8a050" />
      </g>
      {/* karm med højdemærker */}
      <rect x={110} y={830} width={34} height={FLOOR - 830} fill="#e6dccb" />
      <rect x={556} y={830} width={40} height={FLOOR - 830} fill="#e6dccb" />
      <rect x={110} y={820} width={486} height={40} fill="#efe6d6" />
      <rect x={556} y={830} width={12} height={FLOOR - 830} fill="#000" opacity={0.15} />
      {[
        [1560, "ABI 8"],
        [1440, "ABI 11"],
        [1310, "ABI 14"],
        [1640, "LINA 6"],
        [1520, "LINA 9"],
      ].map(([y, l], i) => (
        <g key={i}>
          <line x1={556} y1={y as number} x2={596} y2={y as number} stroke="#2a2a30" strokeWidth={4} />
          <text x={600} y={(y as number) + 8} fontFamily="SpaceMonoB" fontSize={20} fill="#2a2a30" opacity={0.0}>{l}</text>
        </g>
      ))}
      {/* ny streg når hun er blevet ældre */}
      {grow > 0 && (
        <g opacity={grow}>
          <line x1={548} y1={FLOOR - 236 * sisS + 30} x2={604} y2={FLOOR - 236 * sisS + 30} stroke="#c22a3c" strokeWidth={6} />
          <text x={612} y={FLOOR - 236 * sisS + 40} fontFamily="SpaceMonoB" fontSize={30} fill="#ff5a6a">NU</text>
        </g>
      )}

      {/* --- familiebillede --- */}
      <g transform="translate(800,600)">
        <rect x={-14} y={-14} width={268} height={328} fill="#c9a24e" />
        <rect x={-14} y={-14} width={268} height={328} fill="url(#gCornice)" />
        <rect x={0} y={0} width={240} height={300} fill="#d8c8a8" />
        <rect x={0} y={0} width={240} height={300} fill="#8aa0b8" opacity={0.5} />
        {/* to drenge (fætre) */}
        {[70, 168].map((x, i) => (
          <g key={i}>
            <circle cx={x} cy={150} r={30} fill={i ? "#7e5038" : "#8a5a3e"} />
            <path d={`M${x - 30},146 C${x - 30},116 ${x + 30},116 ${x + 30},146 C${x + 20},130 ${x - 20},130 ${x - 30},146Z`} fill="#1a0f08" />
            <circle cx={x - 10} cy={150} r={3} fill="#1a0f08" />
            <circle cx={x + 10} cy={150} r={3} fill="#1a0f08" />
            <path d={`M${x - 10},164 Q${x},172 ${x + 10},164`} stroke="#3a1a10" strokeWidth={3} fill="none" />
            <path d={`M${x - 50},300 C${x - 50},210 ${x + 50},210 ${x + 50},300Z`} fill={i ? "#c23a3a" : "#2a4a8a"} />
          </g>
        ))}
        <path d="M100,250 L140,250" stroke="#7e5038" strokeWidth={18} strokeLinecap="round" />
        {/* hjerte tegnet over dem */}
        <g transform="translate(120,64) scale(1.4)" opacity={heartLine}>
          <path d="M0,22 C-30,0 -26,-22 -10,-22 C-2,-22 0,-14 0,-10 C0,-14 2,-22 10,-22 C26,-22 30,0 0,22Z" fill="#ff3a5a" opacity={heartFill * (0.75 + 0.25 * Math.sin(t * 9))} />
          <path d="M0,22 C-30,0 -26,-22 -10,-22 C-2,-22 0,-14 0,-10 C0,-14 2,-22 10,-22 C26,-22 30,0 0,22Z" fill="none" stroke="#ff3a5a" strokeWidth={4} />
        </g>
        {/* glasrevne */}
        <g opacity={crack} stroke="#fff" strokeWidth={2.5} fill="none">
          <path d="M150,40 L120,110 L136,150 L96,230 M120,110 L60,120 M136,150 L200,190 L230,170 M96,230 L40,280" strokeDasharray="600" strokeDashoffset={600 * (1 - crack)} />
        </g>
        <rect x={0} y={0} width={240} height={300} fill="url(#gSheer)" opacity={0.25} />
      </g>

      {/* --- vindue med udsigt til fængslet --- */}
      <g>
        <defs>
          <clipPath id="homeWin"><rect x={1720} y={560} width={420} height={840} /></clipPath>
        </defs>
        <g clipPath="url(#homeWin)">
          <SkyRect x={1720} y={560} w={420} h={840} t={t} day={day} moon={[2040, 700]} seed="hw" />
          {/* sol */}
          {(sunUp > 0 || fastSun > 0) && (
            <g>
              <circle cx={sunX} cy={sunY} r={200} fill="url(#rHot)" opacity={0.6 * Math.max(sunUp, fastSun)} />
              <circle cx={sunX} cy={sunY} r={46} fill="#fff0c0" />
            </g>
          )}
          <FarPrison x={1740} y={1330} w={380} t={t} />
          {/* dug + streger (fire somre) */}
          <rect x={1720} y={560} width={420} height={840} fill="#c8d4e8" opacity={0.08 + tallies * 0.02} />
          {Array.from({ length: tallies }).map((_, i) => (
            <path key={i} d={`M${1800 + i * 36},${760} l${i === 3 ? 0 : 4},120`} stroke="#eef4ff" strokeWidth={10} strokeLinecap="round" opacity={0.75} />
          ))}
        </g>
        {/* karm */}
        <rect x={1700} y={540} width={460} height={880} fill="none" stroke="#e6dccb" strokeWidth={30} />
        <rect x={1920} y={560} width={20} height={840} fill="#e6dccb" />
        <rect x={1720} y={960} width={420} height={18} fill="#e6dccb" />
        <rect x={1680} y={1420} width={500} height={34} fill="#efe6d6" />
        <rect x={1680} y={1454} width={500} height={30} fill="#000" opacity={0.3} />
        {/* gardiner */}
        <path d={`M1640,520 C1660,800 1630,1200 1660,1480 L1720,1480 C1700,1100 1730,800 1720,520Z`} fill="url(#gCurtain)" opacity={0.9} />
        <path d={`M2220,520 C2200,800 2230,1200 2200,1480 L2140,1480 C2160,1100 2130,800 2140,520Z`} fill="url(#gCurtain)" opacity={0.9} />
        {/* koldt vindueslys ind i rummet */}
        <path d="M1720,560 L2140,560 L1900,2200 L1300,2200Z" fill="#9ab4ff" opacity={0.05 + day * 0.12} />
      </g>

      {/* --- lampelys (varmt) + mørke kanter --- */}
      <circle cx={1060} cy={1000} r={1150} fill="url(#rWarm)" opacity={0.55 * L} />
      <rect x={-400} y={0} width={Z.home1 + 400} height={2500} fill="url(#rDarkHome)" opacity={1 - 0.35 * L} />

      {/* fortælleren ved vinduet */}
      <Person id="narrHome" x={1790} y={FLOOR} s={3.9} pose={fist > 0.02 ? "fist" : "palm"} k={fist > 0.02 ? fist : palm} look={NARR} t={t} light={1} rim="#a8c4ff" shadowLen={0.5} />
      {fist > 0.6 && t > C.kaemper && t < C.kaemper + 0.5 && (
        <circle cx={1790 + 4 * 3.9} cy={FLOOR - 172 * 3.9} r={60 * pulse(t, C.kaemper, 0.5) + 1} fill="url(#rHot)" />
      )}

      {/* --- søster ved karmen --- */}
      <Person id="sis" x={720} y={FLOOR} s={sisS} pose="stand" look={SIS} t={t} flip light={1} rim="#ffd28a" shadowLen={0.4} />
      {ask > 0 && (
        <g transform={`translate(${760},${FLOOR - 236 * sisS - 130}) scale(${ask})`} opacity={ask}>
          <rect x={-10} y={-120} width={420} height={120} rx={60} fill="#f4f1ea" />
          <path d="M40,-4 L20,40 L90,-4Z" fill="#f4f1ea" />
          <text x={200} y={-42} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={54} fill="#1a1a22">Hvor er Abi?</text>
        </g>
      )}

      {/* --- lampe --- */}
      <line x1={1060} y1={220} x2={1060} y2={880} stroke="#111" strokeWidth={5} />
      <path d="M970,880 L1150,880 L1210,990 L910,990Z" fill="#2a2420" />
      <path d="M970,880 L1150,880 L1210,990 L910,990Z" fill="url(#gCornice)" />
      <ellipse cx={1060} cy={992} rx={150} ry={16} fill="#fff4d6" opacity={0.95 * L} />
      <path d="M910,990 L1210,990 L1560,1560 L560,1560Z" fill="url(#gLampCone)" opacity={0.6 * L} />

      {/* --- tom stol med hans jakke --- */}
      <g transform="translate(880,0)">
        <rect x={-110} y={1120} width={22} height={420} fill="#3a2414" />
        <rect x={88} y={1120} width={22} height={420} fill="#3a2414" />
        <rect x={-110} y={1120} width={220} height={30} rx={8} fill="#4a2e1a" />
        <rect x={-110} y={1200} width={220} height={20} fill="#3a2414" />
        {/* jakke hængt over stoleryggen: hætte, skuldre, ærmer der hænger */}
        <path d="M-70,1100 C-70,1040 70,1040 70,1100Z" fill="#3a4250" />
        <path d="M-150,1150 C-150,1110 -110,1096 -60,1098 L60,1098 C110,1096 150,1110 150,1150 L140,1330 C80,1346 -80,1346 -140,1330Z" fill="#2e3646" />
        <path d="M-150,1150 C-176,1200 -180,1320 -168,1430 L-128,1432 C-130,1330 -126,1230 -118,1180Z" fill="#262d3b" />
        <path d="M150,1150 C176,1200 180,1320 168,1430 L128,1432 C130,1330 126,1230 118,1180Z" fill="#262d3b" />
        <rect x={-172} y={1420} width={46} height={22} rx={8} fill="#1a1f2a" />
        <rect x={126} y={1420} width={46} height={22} rx={8} fill="#1a1f2a" />
        <path d="M0,1098 L0,1340" stroke="#9aa4b8" strokeWidth={4} />
        <path d="M-120,1130 C-60,1110 60,1110 120,1130" stroke="#6a7488" strokeWidth={5} fill="none" opacity={0.6} />
        <path d="M-140,1160 L-134,1320" stroke="#4a5468" strokeWidth={6} opacity={0.5} />
        <rect x={40} y={1220} width={70} height={10} rx={4} fill="#1a1f2a" />
        <ellipse cx={0} cy={1240} rx={220} ry={240} fill="url(#rBlue)" opacity={0.35 * win(t, C.uden - 0.1, C.ved + 0.3, 0.2, 0.5)} />
      </g>

      {/* --- mor --- */}
      <g transform={`translate(1370,1190) scale(0.95)`}>
        <Bust id="mom" look={MOM} t={t} blink={mom.blink} look_={mom.look} sad={0.8} tear={mom.tear} nod={mom.nod} tilt={-mom.nod * 6} light={-1} rim="#ffcf8a" glow={L} />
      </g>

      {/* --- bord --- */}
      <path d="M760,1480 L1620,1480 L1680,1590 L700,1590Z" fill="url(#pWood)" />
      <path d="M760,1480 L1620,1480 L1680,1590 L700,1590Z" fill="#ffcf8a" opacity={0.18 * L} />
      <rect x={700} y={1590} width={980} height={50} fill="#2a1a10" />
      <rect x={740} y={1640} width={34} height={360} fill="#1e130c" />
      <rect x={1606} y={1640} width={34} height={360} fill="#1e130c" />
      {/* mors hænder på bordet */}
      <g>
        <path d="M1240,1520 C1270,1500 1330,1498 1360,1514 C1380,1530 1370,1550 1340,1552 L1250,1552Z" fill="#a06c4c" />
        <path d="M1500,1520 C1470,1500 1410,1498 1380,1514 C1360,1530 1370,1550 1400,1552 L1490,1552Z" fill="#9a6646" />
        <path d="M1180,1500 L1260,1530 L1250,1556 L1170,1540Z" fill="#6a4a5a" />
        <path d="M1560,1500 L1480,1530 L1490,1556 L1570,1540Z" fill="#6a4a5a" />
      </g>
      {/* brevet: kuvert fladt på bordet i perspektiv */}
      <g transform="translate(1000,1535) scale(1,0.42) rotate(-6)">
        <rect x={-150} y={-100} width={300} height={200} fill="#000" opacity={0.35} transform="translate(8,14)" />
        <rect x={-150} y={-100} width={300} height={200} fill="#f1e8d6" />
        <path d="M-150,-100 L0,10 L150,-100" stroke="#cfc2a8" strokeWidth={4} fill="none" />
        <rect x={92} y={-86} width={44} height={54} fill="#c23a3a" />
        <rect x={98} y={-80} width={32} height={42} fill="none" stroke="#f1e8d6" strokeWidth={2} />
        <text x={-20} y={40} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={46} fill="#1a2440">Fængselsbrev</text>
        <text x={-20} y={80} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={24} fill="#1a2440">til Abi · fra Beko</text>
      </g>
      {/* telefon fladt på bordet */}
      <g transform="translate(1180,1548) scale(1,0.42) rotate(10)">
        <rect x={-58} y={-110} width={116} height={220} rx={18} fill="#000" opacity={0.4} transform="translate(6,14)" />
        <rect x={-58} y={-110} width={116} height={220} rx={18} fill="#0c0c10" />
        <rect x={-52} y={-102} width={104} height={204} rx={14} fill="url(#gPhoneScr)" />
        <text x={0} y={-40} textAnchor="middle" fontFamily="Anton" fontSize={40} fill="#fff" opacity={0.9}>02:14</text>
        <g opacity={0.3 + flyOn * 0.7}>
          <rect x={-40} y={-10} width={80} height={36} rx={18} fill={flyOn > 0.5 ? "#ff9a2a" : "#444"} />
          <path d="M-8,8 l16,-10 l2,3 l-10,7 l10,7 l-2,3Z" fill="#fff" transform="translate(0,0)" />
        </g>
        <text x={0} y={60} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={13} fill="#fff" opacity={flyOn}>FLYTILSTAND</text>
        <text x={0} y={80} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={11} fill="#ffb0a0" opacity={flyOn}>ingen forbindelse</text>
      </g>
      <ellipse cx={1180} cy={1548} rx={120} ry={50} fill="url(#rBlue)" opacity={0.25 + flyOn * 0.2} />
      {/* kop */}
      <g transform="translate(1540,1510)">
        <path d="M-40,-50 L40,-50 L34,20 C30,32 -30,32 -34,20Z" fill="#e8e2d6" />
        <path d="M40,-36 C70,-36 70,0 38,4" stroke="#e8e2d6" strokeWidth={10} fill="none" />
        <ellipse cx={0} cy={-50} rx={40} ry={10} fill="#3a2014" />
        <path d="M-40,-50 L-34,20" stroke="#fff" strokeWidth={4} opacity={0.5} />
      </g>
      {/* tremmeskygger på bordet (INDSAT) */}
      <g opacity={0.55 * bars}>
        <defs>
          <clipPath id="tableTop"><path d="M760,1480 L1620,1480 L1680,1590 L700,1590Z" /></clipPath>
        </defs>
        <g clipPath="url(#tableTop)">
          {Array.from({ length: 9 }).map((_, i) => (
            <rect key={i} x={700 + i * 120 + (1 - bars) * 900} y={1470} width={44} height={140} fill="#000" transform={`skewX(-20)`} />
          ))}
        </g>
      </g>
    </g>
  );
};

/* ------------------------------------------------------------------ UDENFOR (muren) */

const Outside: React.FC<{ t: number }> = ({ t }) => {
  const x0 = Z.home1, x1 = Z.strip0;
  // skyggespil: lille barn → voksen mand
  const kid = 1 - ap(t, C.voksen - 0.1, 0.6);
  const silOn = win(t, C.han - 0.4, C.mil + 0.5, 0.4, 0.5);
  const silH = 330 + (1 - kid) * 560;
  // pigtråd strammes (STRAMT)
  const tw = pulse(t, C.stramt, 0.8);
  const squeeze = ap(t, C.stramt - 0.05, 0.25);
  // brevet flyver over muren
  const fl = clamp((t - (C.ind - 0.2)) / (C.stramt + 0.9 - C.ind + 0.2));
  const snag = t > C.stramt - 0.05 && t < C.stramt + 0.45;
  const lx = 1950 + fl * 1650;
  const ly = 980 - Math.sin(fl * Math.PI) * 520 + (snag ? Math.sin(t * 50) * 8 : 0);
  // projektør blafrer på FUCK og går ud på DØDEN
  const fuck = pulse(t, C.fuck, 0.5);
  const dead = ap(t, C.doden1 - 0.05, 0.3) * (1 - ap(t, C.skiller + 0.3, 0.6) * 0.6);
  const flood = (1 - dead * 0.85) * (1 - fuck * 0.7 * Math.abs(Math.sin(t * 70)));
  return (
    <g>
      <SkyRect x={x0} y={-600} w={x1 - x0 + 80} h={2400} t={t} moon={[2420, 260]} seed="out" />
      {/* husets gavl (vi kom ud gennem vinduet) */}
      <rect x={x0} y={0} width={110} height={FLOOR + 400} fill="url(#pBrickDark)" />
      <rect x={x0 + 100} y={0} width={10} height={FLOOR + 400} fill="#000" opacity={0.4} />
      {/* jord */}
      <rect x={x0} y={FLOOR} width={x1 - x0 + 80} height={800} fill="url(#pAsphalt)" />
      <rect x={x0} y={FLOOR} width={x1 - x0 + 80} height={800} fill="#0a0e1c" opacity={0.55} />
      {/* projektørmast */}
      <rect x={2370} y={300} width={22} height={1700} fill="#1a1e2a" />
      <path d="M2380,320 L2470,300 L2490,350 L2400,372Z" fill="#2a3040" />
      <circle cx={2482} cy={330} r={120} fill="url(#rBlue)" opacity={flood} />
      <circle cx={2482} cy={330} r={18} fill="#f4f8ff" opacity={0.3 + flood * 0.7} />
      {/* muren */}
      <rect x={Z.wall0} y={560} width={x1 - Z.wall0} height={1440} fill="url(#pStucco)" />
      <rect x={Z.wall0} y={560} width={x1 - Z.wall0} height={1440} fill="#3a4258" opacity={0.78} />
      {Array.from({ length: 6 }).map((_, i) => (
        <rect key={i} x={Z.wall0 + 130 * (i + 1)} y={560} width={6} height={1440} fill="#000" opacity={0.3} />
      ))}
      <rect x={Z.wall0 - 20} y={530} width={x1 - Z.wall0 + 40} height={40} fill="#4a5268" />
      <rect x={Z.wall0} y={1960} width={x1 - Z.wall0} height={40} fill="#000" opacity={0.35} />
      {/* lyskegle fra projektøren på muren */}
      <path d={`M2482,330 L3300,620 L3300,2000 L2600,2000Z`} fill="#bcd0ff" opacity={0.16 * flood} />
      <ellipse cx={2950} cy={1200} rx={420} ry={520} fill="#dce6ff" opacity={0.16 * flood} />
      {/* skyggespil på muren */}
      {silOn > 0 && <Sil x={2930} y={1990} h={silH} kid={kid} op={0.62 * silOn * (0.4 + 0.6 * flood)} />}
      {/* pigtråd */}
      <g transform={`translate(0,${squeeze * 10}) scale(1,${1 - squeeze * 0.25})`} style={{ transformOrigin: "2900px 500px" }}>
        {Array.from({ length: 22 }).map((_, i) => {
          const cx = Z.wall0 + 10 + i * 36;
          return <ellipse key={i} cx={cx + Math.sin(t * 60 + i) * tw * 6} cy={496} rx={34} ry={36} fill="none" stroke="#8a93a8" strokeWidth={3} />;
        })}
        {Array.from({ length: 44 }).map((_, i) => (
          <path key={`s${i}`} d={`M${Z.wall0 + i * 18},${470 + (i % 3) * 22} l8,-8 m-8,0 l8,8`} stroke="#c8d0e0" strokeWidth={2.5} />
        ))}
      </g>
      {/* det flyvende brev */}
      {fl > 0 && fl < 1 && (
        <g transform={`translate(${lx},${ly}) rotate(${Math.sin(t * 7) * 25 + fl * 200}) scale(${1 - fl * 0.2})`}>
          <rect x={-60} y={-40} width={120} height={80} fill="#f1e8d6" />
          <path d="M-60,-40 L0,4 L60,-40" stroke="#cfc2a8" strokeWidth={3} fill="none" />
          <rect x={30} y={-34} width={20} height={24} fill="#c23a3a" />
          <circle cx={0} cy={0} r={120} fill="url(#rWarm)" opacity={0.4} />
        </g>
      )}
      {/* mørk dis nederst */}
      <rect x={x0} y={1750} width={x1 - x0} height={300} fill="url(#gHaze)" />
    </g>
  );
};

/* ------------------------------------------------------------------ CELLEN */

const Cell: React.FC<{ t: number }> = ({ t }) => {
  const x0 = Z.strip1, x1 = Z.cell1;
  const warm = ap(t, C.varmen - 0.1, 0.6) * (1 - ap(t, C.jeg3 + 0.4, 0.8));
  const cold = ap(t, C.doden1 - 0.05, 0.3) * (1 - ap(t, C.skiller + 0.2, 0.6));
  // mønter skrabes sammen og skubbes frem
  const scrape = ap(t, C.skrab - 0.1, 0.6);
  const push = ap(t, C.satser + 0.05, 0.5);
  // ur: spoler tilbage på START FORFRA og går i stå (revner)
  const rewind = smooth((t - C.start + 0.1) / 0.9);
  const jam = ap(t, C.forfra + 0.35, 0.2);
  const hour = 2.25 - rewind * 6 + (jam > 0 ? Math.sin(t * 60) * 0.02 * (1 - jam) : 0);
  // fætteren: står ved bordet, går til muren på STÅR HER
  const walk = smooth((t - (C.star - 0.2)) / 1.4);
  const cx = 4060 - walk * 355;
  const walking = walk > 0.02 && walk < 0.98;
  const palm = ap(t, C.kod - 0.35, 0.4);
  const reading = ap(t, C.skiller + 1.2, 0.4);
  const pose = walking ? "walk" : walk >= 0.98 ? (reading > 0.5 ? "hold" : "palm") : "table";
  const k = pose === "palm" ? palm : pose === "table" ? scrape * (1 - push) + push : 0;
  return (
    <g>
      {/* rummet */}
      <rect x={x0} y={260} width={x1 - x0 + 400} height={FLOOR - 260} fill="url(#pBlocks)" />
      <rect x={x0} y={260} width={x1 - x0 + 400} height={FLOOR - 260} fill="#1a2238" opacity={0.55} />
      <rect x={x0} y={0} width={x1 - x0 + 400} height={262} fill="#06080e" />
      <rect x={x0} y={FLOOR} width={x1 - x0 + 400} height={500} fill="url(#pSlab)" />
      <rect x={x0} y={FLOOR} width={x1 - x0 + 400} height={500} fill="url(#gShadowDown)" />
      {/* højt vindue med tremmer + månelys */}
      <SkyRect x={3960} y={640} w={300} h={240} t={t} moon={[4180, 720]} seed="cw" />
      {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={3956 + i * 60} y={640} width={14} height={240} fill="#2a3040" />)}
      <rect x={3940} y={620} width={340} height={20} fill="#3a4258" />
      <rect x={3940} y={880} width={340} height={26} fill="#3a4258" />
      <path d="M3960,640 L4260,640 L3900,2000 L3420,2000Z" fill="#b8c8ff" opacity={0.08} />
      {[0, 1, 2, 3, 4].map((i) => (
        <path key={i} d={`M${4005 + i * 60},${880} L${3740 + i * 90},2000`} stroke="#000" strokeWidth={30} opacity={0.18} />
      ))}
      {/* streger på væggen (dage) */}
      <g stroke="#c8ccd8" strokeWidth={6} opacity={0.5} strokeLinecap="round">
        {Array.from({ length: 9 }).map((_, g) => (
          <g key={g} transform={`translate(${4430 + (g % 3) * 130},${980 + Math.floor(g / 3) * 110})`}>
            {[0, 1, 2, 3].map((i) => <line key={i} x1={i * 18} y1={0} x2={i * 18 + 2} y2={70} />)}
            <line x1={-10} y1={50} x2={70} y2={18} />
          </g>
        ))}
      </g>
      {/* ur */}
      <g transform="translate(3640,900)">
        <circle r={100} fill="#d8dce4" />
        <circle r={100} fill="none" stroke="#2a3040" strokeWidth={14} />
        {Array.from({ length: 12 }).map((_, i) => (
          <line key={i} x1={0} y1={-80} x2={0} y2={-66} stroke="#2a3040" strokeWidth={6} transform={`rotate(${i * 30})`} />
        ))}
        <line x1={0} y1={0} x2={0} y2={-52} stroke="#111" strokeWidth={10} strokeLinecap="round" transform={`rotate(${hour * 30})`} />
        <line x1={0} y1={0} x2={0} y2={-78} stroke="#111" strokeWidth={6} strokeLinecap="round" transform={`rotate(${hour * 360})`} />
        <circle r={8} fill="#c22a3c" />
        <g opacity={jam} stroke="#3a3a48" strokeWidth={3} fill="none">
          <path d="M-20,-90 L-6,-30 L-40,10 L-10,60 L-30,96 M-6,-30 L40,-10 L70,40" />
        </g>
      </g>
      {/* køje */}
      <g>
        <rect x={4420} y={1180} width={20} height={820} fill="#3a4258" />
        <rect x={4860} y={1180} width={20} height={820} fill="#3a4258" />
        <rect x={4420} y={1240} width={460} height={70} fill="#5a6278" />
        <rect x={4420} y={1680} width={460} height={110} fill="#5a6278" />
        <rect x={4430} y={1650} width={440} height={50} rx={14} fill="#8a92a8" />
        <rect x={4440} y={1210} width={420} height={40} rx={14} fill="#8a92a8" />
      </g>

      {/* fætteren (bag bordet) */}
      <Person id="cous" x={cx} y={FLOOR} s={3.9} pose={pose} k={k} look={COUS} t={t} flip light={-1} rim={warm > 0.3 ? "#ffc27a" : "#9ab4ff"} shadowLen={0.5} />
      {pose === "hold" && (
        <g transform={`translate(${cx - 70},${FLOOR - 165 * 3.9}) rotate(-4)`} opacity={reading}>
          <rect x={-90} y={-120} width={180} height={230} fill="#f4ecd8" />
          {Array.from({ length: 8 }).map((_, i) => <line key={i} x1={-70} y1={-90 + i * 26} x2={50 - (i % 3) * 20} y2={-90 + i * 26} stroke="#2a3460" strokeWidth={3} opacity={0.7} />)}
          <circle cx={0} cy={0} r={200} fill="url(#rWarm)" opacity={0.5} />
        </g>
      )}

      {/* bord med kort + mønter */}
      <g>
        <path d="M3800,1500 L4300,1500 L4330,1560 L3770,1560Z" fill="#6a6e78" />
        <rect x={3770} y={1560} width={560} height={30} fill="#3a3e48" />
        <rect x={3800} y={1590} width={24} height={410} fill="#2a2e38" />
        <rect x={4276} y={1590} width={24} height={410} fill="#2a2e38" />
        {/* papir med "1.000.000" */}
        <g transform="translate(3880,1528) scale(1,0.45) rotate(-8)" opacity={ap(t, C.mil - 0.1, 0.3)}>
          <rect x={-70} y={-50} width={140} height={100} fill="#f4ecd8" />
          <text x={0} y={12} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={28} fill="#1a2440">1.000.000</text>
        </g>
        {/* mønter */}
        {Array.from({ length: 14 }).map((_, i) => {
          const sx = 3930 + random(`cx${i}`) * 330, sy = 1512 + random(`cy${i}`) * 40;
          const tx = 4060 + (i % 4) * 8 + push * -150, ty = 1530 - Math.floor(i / 4) * 9;
          const x = sx + (tx - sx) * scrape, y = sy + (ty - sy) * scrape;
          return (
            <g key={i}>
              <ellipse cx={x} cy={y + 3} rx={18} ry={7} fill="#8a6418" />
              <ellipse cx={x} cy={y} rx={18} ry={7} fill="url(#gGold)" />
            </g>
          );
        })}
        {/* kort */}
        {[0, 1, 2].map((i) => (
          <g key={i} transform={`translate(${4180 + i * 40 - push * 60},${1525}) scale(1,0.45) rotate(${-12 + i * 12})`}>
            <rect x={-30} y={-44} width={60} height={88} rx={6} fill={push > 0.5 ? "#f4f1ea" : "#8a2a3a"} />
            {push > 0.5 && <text x={0} y={14} textAnchor="middle" fontFamily="Anton" fontSize={40} fill={i === 1 ? "#c22a3c" : "#111"}>{["A", "A", "K"][i]}</text>}
          </g>
        ))}
        {push > 0 && <text x={3990} y={1470} fontFamily="Anton" fontSize={70} fill="#ffd28a" opacity={win(t, C.alt, C.varmen + 0.6, 0.15, 0.4)}>ALL IN</text>}
      </g>

      {/* VARMEN: varmt lys fylder cellen / DØDEN: koldt */}
      <rect x={x0} y={260} width={x1 - x0 + 400} height={2240} fill="#ff9a3c" opacity={0.22 * warm} style={{ mixBlendMode: "screen" }} />
      <circle cx={4100} cy={1300} r={900} fill="url(#rWarm)" opacity={0.6 * warm} />
      <rect x={x0} y={260} width={x1 - x0 + 400} height={2240} fill="#2a4a9a" opacity={0.25 * cold} style={{ mixBlendMode: "multiply" }} />
    </g>
  );
};

/* ------------------------------------------------------------------ SKILLEVÆGGEN + omkvædet */

const Divide: React.FC<{ t: number }> = ({ t }) => {
  const crack = ap(t, C.skiller - 0.05, 0.5);
  const beam = ap(t, C.skiller, 0.3) * (1 - 0.3 * ap(t, C.ad + 0.8, 1));
  const kod = ap(t, C.kod - 0.1, 0.3);
  const k1 = pulse(t, C.kod, 0.6), k2 = pulse(t, C.blod, 0.6), k3 = pulse(t, C.knogler, 0.7);
  const ring = Math.max(k1, k2, k3);
  const doden = Math.max(pulse(t, C.doden1, 0.6), pulse(t, C.doden2, 0.6));
  return (
    <g>
      {/* tværsnit af muren mellem gården og cellen */}
      <rect x={Z.strip0} y={530} width={Z.strip1 - Z.strip0} height={FLOOR + 400 - 530} fill="#565e74" />
      <rect x={Z.strip0} y={530} width={Z.strip1 - Z.strip0} height={FLOOR + 400 - 530} fill="url(#pStucco)" opacity={0.25} />
      <rect x={Z.strip0} y={530} width={8} height={FLOOR + 400 - 530} fill="#fff" opacity={0.12} />
      {/* revnen (SKILLER OS AD) – lyset går igennem */}
      {crack > 0 && (
        <g>
          <path d={`M${Z.strip0 + 30},540 L${Z.strip0 + 14},760 L${Z.strip0 + 50},980 L${Z.strip0 + 20},1180 L${Z.strip0 + 44},1300 L${Z.strip0 + 16},1520 L${Z.strip0 + 40},1760`} stroke="#fff6d8" strokeWidth={10} fill="none" strokeDasharray={1400} strokeDashoffset={1400 * (1 - crack)} filter="url(#fNeon)" />
          <path d={`M${Z.strip0 + 30},540 L${Z.strip0 + 14},760 L${Z.strip0 + 50},980 L${Z.strip0 + 20},1180 L${Z.strip0 + 44},1300 L${Z.strip0 + 16},1520 L${Z.strip0 + 40},1760`} stroke="#ffd28a" strokeWidth={30} fill="none" opacity={0.5 * beam} strokeDasharray={1400} strokeDashoffset={1400 * (1 - crack)} filter="url(#fBlur14)" />
          <ellipse cx={Z.strip0 + 35} cy={1290} rx={900 * beam} ry={160 * beam} fill="url(#rWarm)" opacity={0.8 * beam} />
          <ellipse cx={Z.strip0 + 35} cy={1290} rx={1500 * beam} ry={40 * beam} fill="#fff4d6" opacity={0.3 * beam} filter="url(#fBlur14)" />
        </g>
      )}
      {/* hænder mod muren: puls gennem væggen */}
      {kod > 0 && (
        <g>
          <circle cx={Z.strip0 + 35} cy={1292} r={40 + (1 - ring) * 260} fill="none" stroke="#ff3a5a" strokeWidth={10 * ring} opacity={ring} />
          <circle cx={Z.strip0 + 35} cy={1292} r={120} fill="url(#rRed)" opacity={0.25 * kod + 0.5 * ring} />
          {k3 > 0 && <circle cx={Z.strip0 + 35} cy={1292} r={200} fill="url(#rHot)" opacity={k3} />}
        </g>
      )}
      {doden > 0 && <rect x={Z.home1} y={0} width={Z.cell1 - Z.home1} height={2400} fill="#000" opacity={0.35 * doden} />}
    </g>
  );
};

/** Fortælleren udenfor ved muren (fra omkvædet). */
const NarrWall: React.FC<{ t: number }> = ({ t }) => {
  const on = clamp((t - (C.jeg3 - 1.2)) / 0.2);
  if (on <= 0) return null;
  const palm = ap(t, C.kod - 0.35, 0.4);
  return <Person id="narrWall" x={2965} y={FLOOR} s={3.9} pose="palm" k={palm} look={NARR} t={t} light={-1} rim="#bcd0ff" shadowLen={0.6} />;
};

export const World: React.FC<{ t: number }> = ({ t }) => (
  <g>
    <Outside t={t} />
    <NarrWall t={t} />
    <Cell t={t} />
    <Divide t={t} />
    <Home t={t} />
  </g>
);
