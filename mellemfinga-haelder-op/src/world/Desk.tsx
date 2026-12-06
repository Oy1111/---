import React from "react";
import { clamp, lerp, beatPulse, rnd, smooth } from "../lib";
import { BEATS } from "../data/timing";
import { ev, L, on, onE, pulse } from "./ev";
import { BASE } from "./Room";
import { capsule } from "./Person";

export const DESK = { x0: 1150, x1: 2500, y: 1235 };
export const BOTTLE = { x: 1880, y: DESK.y };
export const GLASS1 = { x: 2010, y: DESK.y };
export const GLASS2 = { x: 2110, y: DESK.y };
export const COUNTER = { x: 2240, y: DESK.y };
export const STACKS = { x: 2400, y: DESK.y };
export const PHONE = { x: 1590, y: DESK.y + 22 };
export const CONTRACT = { x: 1320, y: DESK.y + 20 };

/** Seddelbundt (forfra) */
export const Bundle: React.FC<{ x: number; y: number; w?: number; c?: string }> = ({ x, y, w = 150, c = "#c47a34" }) => (
  <g transform={`translate(${x},${y})`}>
    <rect x={-w / 2} y={-22} width={w} height={22} fill={c} />
    {Array.from({ length: 5 }).map((_, i) => (
      <rect key={i} x={-w / 2} y={-22 + i * 4.4} width={w} height={1.2} fill="#000" opacity={0.25} />
    ))}
    <rect x={-w / 2} y={-22} width={w} height={4} fill="#fff" opacity={0.25} />
    <rect x={-14} y={-23} width={28} height={24} fill="#e8dcc0" />
  </g>
);

const Speaker: React.FC<{ x: number; t: number }> = ({ x, t }) => {
  const b = beatPulse(t, 12);
  return (
    <g transform={`translate(${x},${DESK.y})`}>
      <rect x={-60} y={-210} width={120} height={210} rx={10} fill="#141418" />
      <rect x={-60} y={-210} width={8} height={210} fill="#3a3a44" />
      <circle cx={0} cy={-150} r={26} fill="#0a0a0c" stroke="#2a2a30" strokeWidth={4} />
      <circle cx={0} cy={-70} r={46 + b * 4} fill="#0a0a0c" stroke="#3a3a44" strokeWidth={5} />
      <circle cx={0} cy={-70} r={18 + b * 3} fill="#2a2a30" />
      <circle cx={-8} cy={-78} r={6} fill="#fff" opacity={0.15} />
    </g>
  );
};

const Screen: React.FC<{ x: number; t: number; kind: number }> = ({ x, t, kind }) => {
  const w = 280, h = 180;
  const ph = (t * 0.08) % 1;
  return (
    <g transform={`translate(${x},${DESK.y - 50})`}>
      <rect x={-12} y={-20} width={24} height={20} fill="#1a1a1e" />
      <rect x={-50} y={-4} width={100} height={8} rx={4} fill="#1a1a1e" />
      <g transform={`translate(${-w / 2},${-20 - h})`}>
        <rect width={w} height={h} rx={6} fill="#0a0a0e" />
        <rect x={8} y={8} width={w - 16} height={h - 16} fill="#14161e" />
        {kind === 0 &&
          Array.from({ length: 5 }).map((_, r) => (
            <g key={r}>
              <rect x={12} y={14 + r * 30} width={w - 24} height={26} fill={["#2a4a8a", "#8a3a6a", "#3a7a5a", "#8a6a2a", "#5a3a8a"][r]} opacity={0.35} />
              <path
                d={Array.from({ length: 50 })
                  .map((_, i) => `${i ? "L" : "M"}${12 + i * ((w - 24) / 49)},${27 + r * 30 + Math.sin(i * 1.7 + r * 3) * rnd(`wf${r}${i}`) * 11}`)
                  .join(" ")}
                stroke="#e8eefc"
                strokeWidth={1.4}
                fill="none"
                opacity={0.7}
              />
            </g>
          ))}
        {kind === 1 && (
          <>
            {Array.from({ length: 16 }).map((_, i) => {
              const v = 0.3 + 0.6 * Math.abs(Math.sin(t * 6 + i * 0.7)) * (0.5 + beatPulse(t) * 0.5);
              return <rect key={i} x={14 + i * 16} y={h - 14 - v * 120} width={11} height={v * 120} fill={i > 12 ? "#ff5a3a" : "#5ae0a0"} opacity={0.85} />;
            })}
            <text x={14} y={30} fontFamily="SpaceMonoB" fontSize={16} fill="#cfd6ea">
              HÆLDER OP_mix7.wav
            </text>
          </>
        )}
        {kind === 0 && <rect x={12 + ph * (w - 24)} y={10} width={3} height={h - 20} fill="#fff" />}
        <rect width={w} height={h} fill="url(#gShadeR)" opacity={0.3} />
      </g>
      <ellipse cx={0} cy={-110} rx={240} ry={160} fill="url(#rBlue)" opacity={0.22} />
    </g>
  );
};

/** Bordlampe: lyser stærkt på KLOG, popper på DUM, flimrer tilbage. */
const Lamp: React.FC<{ t: number }> = ({ t }) => {
  const tk = ev(L.penge, "klog");
  const td = ev(L.penge, "dum");
  let lv = 0.75;
  if (t > tk - 0.03) lv = 1.5;
  if (t > td) {
    const d = t - td;
    lv = d < 0.9 ? 0 : d < 1.3 ? (Math.sin(d * 70) > 0.2 ? 0.75 : 0.1) : 0.75;
  }
  const sx = 2330, sy = 980; // skærm
  const sparks = t > td && t < td + 0.7;
  return (
    <g>
      {/* lyskegle ned over pengene */}
      <path d={`M${sx - 50},${sy + 40} L${sx + 60},${sy + 40} L${sx + 260},${DESK.y + 10} L${sx - 320},${DESK.y + 10}Z`} fill="url(#gLampCone)" opacity={lv * 0.75} style={{ mixBlendMode: "screen" }} />
      <ellipse cx={sx - 20} cy={DESK.y + 4} rx={300} ry={40} fill="url(#rWarm)" opacity={lv * 0.8} />
      {/* fod + arm */}
      <ellipse cx={2470} cy={DESK.y - 4} rx={50} ry={12} fill="#1a1a1e" />
      <path d={`M2470,${DESK.y - 8} L2440,1060 L${sx + 30},${sy - 20}`} stroke="#2a2a30" strokeWidth={12} fill="none" strokeLinejoin="round" />
      <circle cx={2440} cy={1060} r={10} fill="#3a3a44" />
      <g transform={`translate(${sx},${sy}) rotate(-20)`}>
        <path d="M-60,40 L-30,-30 L30,-30 L60,40Z" fill="#20222a" />
        <path d="M-30,-30 L30,-30 L26,-20 L-26,-20Z" fill="#4a4c58" />
        <ellipse cx={0} cy={40} rx={58} ry={12} fill={lv > 0.2 ? "#fff3d0" : "#3a3a3a"} />
      </g>
      {lv > 0.2 && <circle cx={sx + 12} cy={sy + 38} r={90 * lv} fill="url(#rHot)" opacity={Math.min(1, lv)} />}
      {t > tk && t < td && <circle cx={sx + 12} cy={sy + 38} r={260} fill="url(#rHot)" opacity={0.5 * pulse(t, tk, 0.8) + 0.2} />}
      {sparks &&
        Array.from({ length: 14 }).map((_, i) => {
          const d = t - td;
          const a = rnd(`sp${i}`) * Math.PI;
          const v = 300 + rnd(`spv${i}`) * 300;
          return <circle key={i} cx={sx + 12 + Math.cos(a) * v * d} cy={sy + 40 + Math.sin(a) * v * d * 0.3 + 900 * d * d} r={4} fill="#ffe6a0" opacity={1 - d / 0.7} />;
        })}
      {t > td && t < td + 1.2 && <ellipse cx={sx} cy={sy - 40 - (t - td) * 120} rx={40 + (t - td) * 60} ry={30 + (t - td) * 40} fill="url(#rSmoke)" opacity={0.6 * (1 - (t - td) / 1.2)} />}
    </g>
  );
};

/** Glas med væske. level 0..1 */
const Glass: React.FC<{ x: number; y: number; level: number; s?: number }> = ({ x, y, level, s = 1 }) => {
  const h = 110, w = 70;
  const lh = h * 0.8 * level;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <ellipse cx={0} cy={2} rx={46} ry={8} fill="#000" opacity={0.5} />
      {level > 0.01 && (
        <>
          <path d={`M${-w / 2 + 4},-6 L${-w / 2 + 4},${-6 - lh} L${w / 2 - 4},${-6 - lh} L${w / 2 - 4},-6Z`} fill="#a8561a" opacity={0.9} />
          <ellipse cx={0} cy={-6 - lh} rx={w / 2 - 4} ry={5} fill="#e89a4a" />
        </>
      )}
      <path d={`M${-w / 2},0 L${-w / 2},-${h} M${w / 2},0 L${w / 2},-${h}`} stroke="#d8e4f0" strokeWidth={3} opacity={0.55} />
      <rect x={-w / 2} y={-12} width={w} height={12} fill="#d8e4f0" opacity={0.3} />
      <ellipse cx={0} cy={-h} rx={w / 2} ry={7} fill="none" stroke="#d8e4f0" strokeWidth={2.5} opacity={0.6} />
      <rect x={-w / 2 + 8} y={-h + 10} width={7} height={h - 30} fill="#fff" opacity={0.35} />
    </g>
  );
};

/** Hånd (knytnæve) der griber om noget lodret – tegnes i lokal ramme */
const Grip: React.FC<{ skin?: string }> = ({ skin = "#8a5a3e" }) => (
  <g>
    <rect x={-46} y={-30} width={92} height={70} rx={26} fill={skin} />
    {[-22, 0, 22].map((y, i) => (
      <rect key={i} x={-48} y={y - 12} width={36} height={22} rx={11} fill={i % 2 ? "#7a4e34" : skin} />
    ))}
    <rect x={-46} y={-30} width={92} height={10} rx={5} fill="#fff" opacity={0.12} />
  </g>
);

export const Desk: React.FC<{ t: number }> = ({ t }) => {
  // ---- hælde-forløb ----
  const tP1 = ev(L.haelder, "hælder", 0);
  const tP2 = ev(L.haelder, "hælder", 1);
  const p2Start = Math.min(tP2, tP1 + 2.5) - 0.1;
  const pourEnd = p2Start + 1.1;
  const handIn = clamp((t - (tP1 - 0.55)) / 0.35) * (1 - clamp((t - pourEnd - 0.2) / 0.4));
  // vinkel/position for flasken
  const tilt1 = smooth((t - (tP1 - 0.2)) / 0.3) * (1 - smooth((t - (p2Start - 0.35)) / 0.2));
  const tilt2 = smooth((t - p2Start) / 0.25) * (1 - smooth((t - pourEnd) / 0.3));
  const lift = Math.max(smooth((t - (tP1 - 0.45)) / 0.3) * (1 - smooth((t - pourEnd - 0.2) / 0.3)), 0);
  const ang = 108 * Math.max(tilt1, tilt2);
  const toG2 = smooth((t - (p2Start - 0.35)) / 0.3);
  const targX = lerp(GLASS1.x, GLASS2.x, toG2);
  // tip-position: bx + 300 sin a, by - 300 cos a  → ønsket tip (targX-10, 1040)
  const a = (ang * Math.PI) / 180;
  const restX = BOTTLE.x, restY = BOTTLE.y;
  const pourBX = targX - 14 - 300 * Math.sin((108 * Math.PI) / 180);
  const pourBY = 1010 + 300 * Math.cos((108 * Math.PI) / 180);
  const bx = lerp(restX, pourBX, lift);
  const by = lerp(restY, pourBY, lift);
  const tipX = bx + 300 * Math.sin(a), tipY = by - 300 * Math.cos(a);
  const pouring1 = tilt1 > 0.85;
  const pouring2 = tilt2 > 0.85;
  const lvl1 = clamp((t - tP1) / 1.4) * 0.85 * (1 - 0.7 * clamp((t - ev(L.molotov, "suger")) / 0.8) * 0);
  const lvl2 = clamp((t - p2Start - 0.15) / 0.8) * 0.8;
  const glint = pulse(t, ev(L.molotov, "hennessy"), 0.6);

  // ---- stabler ----
  const tSt = ev(L.stabler, "stabler");
  let extra = 0;
  for (const b of BEATS) if (b >= tSt - 0.05 && b <= t) extra++;
  extra = Math.min(extra, 12);
  const sweep = clamp((t - ev(L.blaest, "grunden")) / 0.7);

  // ---- kontrakt ----
  const tU = ev(L.uafh, "uafhængig");
  const rip = clamp((t - tU - 0.1) / 0.25);
  const fall = Math.max(0, t - tU - 0.35);

  // ---- telefon ----
  const tSn = ev(L.snakker, "snakker");
  const tFk = ev(L.snakker, "fuck");
  const tKd = ev(L.snakker, "kan");
  const tTom = ev(L.tomt, "tomt");
  const tTomS = ev(L.tomt, "jeg");
  const phoneOn = (t > tSn - 0.3 && t < tKd + 0.4) || (t > tTomS - 0.2 && t < tTom + 1.2);
  const bubbles = ["bla bla 🤡", "hvem er han?", "han er færdig", "lol", "snakker du?"];
  const nb = t < tKd + 0.4 ? Math.min(bubbles.length, Math.max(0, Math.floor((t - tSn + 0.3) / 0.28))) : 0;
  const finger = onE(t, tFk - 0.12, 0.22) * (1 - on(t, tKd + 0.9, 0.3));

  // ---- pengemaskine / PENG ----
  const tPeng = ev(L.peng, "peeeeng");
  const counting = (t > tSt && t < tSt + 3) || (t > tPeng - 0.3 && t < tPeng + 2.5);

  return (
    <g>
      {/* bord */}
      <path d={`M${DESK.x0 - 30},${DESK.y - 30} L${DESK.x1 + 30},${DESK.y - 30} L${DESK.x1 + 60},${DESK.y + 40} L${DESK.x0 - 60},${DESK.y + 40}Z`} fill="#2a2420" />
      <path d={`M${DESK.x0 - 30},${DESK.y - 30} L${DESK.x1 + 30},${DESK.y - 30} L${DESK.x1 + 60},${DESK.y + 40} L${DESK.x0 - 60},${DESK.y + 40}Z`} fill="url(#pWood)" opacity={0.35} />
      <rect x={DESK.x0 - 60} y={DESK.y + 40} width={DESK.x1 - DESK.x0 + 120} height={34} fill="#15120f" />
      <rect x={DESK.x0 - 60} y={DESK.y + 40} width={DESK.x1 - DESK.x0 + 120} height={5} fill="#5a4a3a" opacity={0.6} />
      <rect x={DESK.x0 - 30} y={DESK.y + 74} width={40} height={BASE + 120 - DESK.y - 74} fill="#100e0c" />
      <rect x={DESK.x1 - 10} y={DESK.y + 74} width={40} height={BASE + 120 - DESK.y - 74} fill="#100e0c" />
      <ellipse cx={(DESK.x0 + DESK.x1) / 2} cy={BASE + 125} rx={760} ry={40} fill="#000" opacity={0.55} />
      {/* rack under bordet */}
      <rect x={1700} y={DESK.y + 90} width={300} height={260} fill="#0c0c10" />
      {[0, 1, 2].map((i) => (
        <g key={i}>
          <rect x={1712} y={DESK.y + 104 + i * 82} width={276} height={66} fill="#16161c" />
          {Array.from({ length: 6 }).map((_, j) => (
            <circle key={j} cx={1740 + j * 42} cy={DESK.y + 137 + i * 82} r={7} fill={j === 5 ? (Math.sin(t * 8 + i) > 0 ? "#4aff8a" : "#1a3a24") : "#3a3a44"} />
          ))}
        </g>
      ))}

      <Speaker x={1225} t={t} />
      <Screen x={1430} t={t} kind={0} />
      <Screen x={1730} t={t} kind={1} />
      {/* keyboard/controller */}
      <path d={`M1300,${DESK.y - 8} L1860,${DESK.y - 8} L1870,${DESK.y + 14} L1290,${DESK.y + 14}Z`} fill="#121216" />
      {Array.from({ length: 24 }).map((_, i) => (
        <rect key={i} x={1310 + i * 22.5} y={DESK.y - 4} width={18} height={14} fill={i % 7 === 2 || i % 7 === 5 ? "#111" : "#d8d4cc"} />
      ))}

      {/* kontrakt (flad) */}
      <g transform={`translate(${CONTRACT.x},${CONTRACT.y}) scale(1,0.42)`}>
        {[-1, 1].map((side) => {
          const dx = side * (rip * 40 + fall * 120);
          const dy = -rip * 60 + fall * fall * 2200;
          const r = side * (rip * 14 + fall * 160);
          return (
            <g key={side} transform={`translate(${dx},${dy}) rotate(${r})`} opacity={1 - clamp(fall / 1.2)}>
              <clipPath id={`ct${side}`}>
                <path d={side < 0 ? "M-200,-200 L4,-200 L-8,-120 L10,-40 L-6,40 L8,120 L-4,200 L-200,200Z" : "M4,-200 L200,-200 L200,200 L-4,200 L8,120 L-6,40 L10,-40 L-8,-120Z"} />
              </clipPath>
              <g clipPath={`url(#ct${side})`}>
                <rect x={-110} y={-150} width={220} height={300} fill="#efeadf" />
                <text x={0} y={-100} textAnchor="middle" fontFamily="Anton" fontSize={26} fill="#1a1a1e">
                  PLADEKONTRAKT
                </text>
                {Array.from({ length: 9 }).map((_, i) => (
                  <rect key={i} x={-84} y={-76 + i * 20} width={150 - (i % 3) * 20} height={5} fill="#8a8a90" />
                ))}
                <path d="M-70,120 C-40,96 -20,130 20,108 C40,98 60,112 80,104" stroke="#2a3a8a" strokeWidth={3} fill="none" />
              </g>
            </g>
          );
        })}
      </g>

      {/* telefon (flad i perspektiv) */}
      <g transform={`translate(${PHONE.x},${PHONE.y}) scale(1,0.42) rotate(-8)`}>
        <rect x={-58} y={-110} width={116} height={220} rx={16} fill="#0a0a0c" />
        <rect x={-52} y={-104} width={104} height={208} rx={12} fill={phoneOn ? "url(#gPhoneScr)" : "#050507"} />
        {phoneOn && t < tKd + 0.4 &&
          bubbles.slice(0, nb).map((b, i) => (
            <g key={i}>
              <rect x={-46} y={-96 + i * 38} width={84} height={30} rx={12} fill="#3a3a4a" />
              <text x={-40} y={-75 + i * 38} fontFamily="SpaceMonoB" fontSize={11} fill="#fff">
                {b}
              </text>
            </g>
          ))}
        {phoneOn && t > tTomS - 0.2 && (
          <g>
            <rect x={-46} y={-40} width={70} height={36} rx={14} fill="#3a3a4a" opacity={t > tTom ? 0.5 : 1} />
            {t < tTom &&
              [0, 1, 2].map((i) => <circle key={i} cx={-30 + i * 18} cy={-22} r={5} fill="#cfd6ea" opacity={0.4 + 0.6 * Math.max(0, Math.sin(t * 10 - i))} />)}
          </g>
        )}
      </g>
      {phoneOn && <ellipse cx={PHONE.x} cy={PHONE.y - 10} rx={180} ry={70} fill="url(#rBlue)" opacity={0.6} />}

      {/* langfinger (kunstnernavnet) rejser sig foran telefonen */}
      {finger > 0.01 && (
        <g transform={`translate(${PHONE.x + 20},${PHONE.y + 320 - finger * 330}) scale(1.35)`}>
          <path d="M-70,200 L-60,40 L60,40 L76,200Z" fill="#14161e" />
          <path d="M-60,40 L60,40 L76,200 L66,200 L52,50Z" fill="#ffb066" opacity={0.25} />
          <rect x={-66} y={-40} width={132} height={110} rx={34} fill="#6e4532" />
          {/* foldede fingre */}
          <rect x={-66} y={-56} width={36} height={50} rx={17} fill="#7a4e34" />
          <rect x={28} y={-56} width={36} height={50} rx={17} fill="#7a4e34" />
          <rect x={46} y={-44} width={28} height={42} rx={14} fill="#6a4430" />
          {/* langfinger */}
          <rect x={-18} y={-170} width={38} height={150} rx={18} fill="#7a4e34" />
          <rect x={-18} y={-170} width={10} height={140} rx={5} fill="#ffb066" opacity={0.45} />
          <rect x={-10} y={-166} width={22} height={18} rx={8} fill="#c8a08a" opacity={0.6} />
          <path d="M-12,-90 L14,-90 M-12,-70 L14,-70" stroke="#4a2c1c" strokeWidth={2} opacity={0.6} />
          {/* tommel */}
          <rect x={-70} y={0} width={76} height={34} rx={16} fill="#8a5a3e" transform="rotate(-12)" />
          <rect x={-66} y={-40} width={8} height={100} rx={4} fill="#ffb066" opacity={0.4} />
        </g>
      )}

      {/* pengemaskine */}
      <g transform={`translate(${COUNTER.x},${COUNTER.y})`}>
        <path d="M-80,0 L-70,-120 L70,-120 L80,0Z" fill="#1c1d24" />
        <path d="M-70,-120 L70,-120 L60,-136 L-60,-136Z" fill="#3a3c48" />
        <rect x={-40} y={-108} width={80} height={30} rx={4} fill="#081a10" />
        <text x={0} y={-85} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={20} fill="#5aff9a">
          {counting ? String(Math.floor(((t * 37) % 99) * 1000)).padStart(5, "0") : t > tPeng ? "∞" : "000"}
        </text>
        <Bundle x={0} y={-136} w={110} c="#c9843a" />
        {counting && <ellipse cx={0} cy={-150} rx={70} ry={20} fill="#ffd28a" opacity={0.3 + 0.3 * Math.sin(t * 40)} />}
      </g>

      {/* pengestakke */}
      <g>
        {[0, 1].map((col) => {
          const n = 3 + (col === 0 ? Math.ceil(extra / 2) : Math.floor(extra / 2)) + (col === 1 ? 1 : 0);
          return (
            <g key={col}>
              {Array.from({ length: n }).map((_, i) => (
                <Bundle key={i} x={STACKS.x - 40 + col * 70 + (rnd(`bx${col}${i}`) - 0.5) * 10} y={STACKS.y - i * 22} w={130} c={(i + col) % 3 === 0 ? "#b86e2c" : "#c9843a"} />
              ))}
              {/* ny bundt lander */}
              {extra > 0 && col === (extra - 1) % 2 && (
                <rect x={STACKS.x - 40 + col * 70 - 65} y={STACKS.y - n * 22 - 6} width={130} height={8} fill="#fff" opacity={0.6 * (1 - clamp((t - BEATS.filter((b) => b <= t).slice(-1)[0]) / 0.25))} />
              )}
            </g>
          );
        })}
        {sweep > 0 && sweep < 1 && <rect x={STACKS.x - 160 + sweep * 300} y={STACKS.y - 300} width={40} height={300} fill="#fff" opacity={0.35} transform={`skewX(-20)`} />}
      </g>

      <Lamp t={t} />
      {/* glas */}
      {/* stråle (bag glassets forside) */}
      {(pouring1 || pouring2) && (
        <path
          d={`M${tipX},${tipY} C${tipX + 6},${tipY + 30} ${targX - 4},${GLASS1.y - 120} ${targX},${GLASS1.y - 10}`}
          stroke="#c86a22"
          strokeWidth={9}
          fill="none"
          opacity={0.9}
        />
      )}
      <Glass x={GLASS1.x} y={GLASS1.y} level={lvl1} />
      <Glass x={GLASS2.x} y={GLASS2.y} level={lvl2} />
      {(pouring1 || pouring2) &&
        Array.from({ length: 6 }).map((_, i) => {
          const ph = (t * 3 + i / 6) % 1;
          return <circle key={i} cx={targX + Math.sin(i * 3) * 30 * ph} cy={GLASS1.y - 90 - ph * 30} r={3} fill="#ffcf8a" opacity={1 - ph} />;
        })}

      {/* flaske */}
      <g transform={`translate(${bx},${by}) rotate(${ang})`}>
        <ellipse cx={0} cy={2} rx={60} ry={10} fill="#000" opacity={0.5 * (1 - lift)} />
        <path d="M-52,0 L-52,-170 C-52,-196 -22,-204 -18,-226 L-18,-290 L18,-290 L18,-226 C22,-204 52,-196 52,-170 L52,0Z" fill="#3a1606" />
        <path d="M-52,0 L-52,-170 C-52,-196 -22,-204 -18,-226 L-18,-290 L18,-290 L18,-226 C22,-204 52,-196 52,-170 L52,0Z" fill="url(#gShadeR)" />
        <rect x={-18} y={-305} width={36} height={22} rx={4} fill="#1a1a1a" />
        <rect x={-40} y={-150} width={80} height={110} rx={6} fill="#e9dcc0" />
        <text x={0} y={-108} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={17} fill="#3a2410">
          Hennessy
        </text>
        <text x={0} y={-74} textAnchor="middle" fontFamily="Anton" fontSize={22} fill="#7a4a1a">
          V.S
        </text>
        <rect x={-44} y={-180} width={8} height={170} rx={4} fill="#fff" opacity={0.3} />
        {glint > 0 && <path d="M-40,-160 L40,-40" stroke="#fff" strokeWidth={16} opacity={glint * 0.8} />}
        {handIn > 0 && (
          <g transform="translate(0,-110)" opacity={handIn}>
            <Grip />
          </g>
        )}
      </g>
      {/* arm fra forgrunden til hånden */}
      {handIn > 0.01 &&
        (() => {
          const hx = bx + 110 * Math.sin(a), hy = by - 110 * Math.cos(a);
          const shX = 1640 - (1 - handIn) * 300, shY = 1760 + (1 - handIn) * 300;
          const ex = (hx + shX) / 2 - 90, ey = (hy + shY) / 2 + 60;
          return (
            <g>
              <path d={capsule([shX, shY], [ex, ey], 70, 58)} fill="#1a1c24" />
              <path d={capsule([ex, ey], [hx - 20, hy + 20], 58, 46)} fill="#1e2029" />
              <path d={capsule([ex, ey], [hx - 20, hy + 20], 12, 10)} fill="#ffb066" opacity={0.25} transform="translate(30,-30)" />
              <path d={capsule([shX, shY], [ex, ey], 14, 12)} fill="#ffb066" opacity={0.18} transform="translate(40,-40)" />
              <circle cx={hx - 20 + (ex - hx + 20) * 0.12} cy={hy + 20 + (ey - hy - 20) * 0.12} r={50} fill="#2a2d38" />
              <circle cx={ex} cy={ey} r={60} fill="#1c1e27" />
            </g>
          );
        })()}
    </g>
  );
};
