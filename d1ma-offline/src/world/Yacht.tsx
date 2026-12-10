import React from "react";
import { clamp, smooth, lerp, easeOut, ramp } from "../lib";
import { TL } from "../data/events";
import { Phone } from "./Phone";
import { Cabin } from "./Cabin";

/** Yacht i 3/4 drone-perspektiv: stævn til venstre, agter til højre, vi ser bagbord (nær side) og dækket ovenfra. */
export const BOW = 1700, STERN = 4300, CY = 2590;
const FAR = 185, NEAR = 172;
export const beam = (x: number) => {
  const u = clamp((x - BOW) / (STERN - BOW));
  return (1 - Math.pow(1 - Math.min(1, u * 1.55), 2.3)) * (1 - 0.1 * u);
};
/** dækpunkt: v = -1 (fjern ræling) .. 1 (nær ræling) */
export const deckY = (x: number, v: number) => CY + v * (v < 0 ? FAR : NEAR) * beam(x) - (x - BOW) * 0.012;
export const freeboard = (x: number) => 262 - 70 * clamp((x - BOW) / (STERN - BOW));
const wlY = (x: number) => deckY(x, 1) + freeboard(x);

const pts = (x0: number, x1: number, f: (x: number) => number, n = 40) =>
  Array.from({ length: n + 1 }).map((_, i) => {
    const x = x0 + ((x1 - x0) * i) / n;
    return [x, f(x)] as [number, number];
  });
const poly = (p: [number, number][]) => p.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)},${y.toFixed(1)}`).join(" ");

const COACH = { x0: 2330, x1: 3520, vf: -0.56, vn: 0.46, h: 58 };
export const coachTop = (x: number, v: number) => deckY(x, v) - COACH.h;
export const HATCH = { x: 2845, y: 0, w: 240, h: 180 };
HATCH.y = coachTop(2965, -0.05) - 90;
export const HATCH_C = { x: HATCH.x + HATCH.w / 2, y: HATCH.y + HATCH.h / 2 };
export const TABLE = { x: 3910, y: deckY(3910, 0.02) - 36, w: 330, h: 128 };
export const PHONE = { x: 3870, y: TABLE.y - 6 };
export const MAST = { x: 2700, top: 640 };
const mastBase = coachTop(MAST.x, -0.05);

/** lys der slukker på "offline" (forsinket i en kæde) */
export const lightOn = (t: number, i: number) => {
  const d = t - (TL.offline + i * 0.07);
  if (d < 0) return 1;
  if (d < 0.18) return Math.floor(d * 60) % 2 ? 0.9 : 0.1; // flimrer
  return 0;
};

/** bådens gyngning/krængning – bruges også af fokus-laget (skarpe objekter over den slørede verden) */
export const yachtMotion = (t: number) => {
  const billow = smooth((t - TL.sejl + 0.25) / 0.9);
  const uhh = t - TL.uhh;
  const roll = uhh > 0 && uhh < 3 ? Math.sin(uhh * 3.2) * Math.exp(-uhh * 0.9) * 2.6 : 0;
  const heel = billow * -1.4 + Math.sin(t * 0.9) * 0.45 + roll;
  const bobY = Math.sin(t * 1.1) * 6 + (uhh > 0 && uhh < 3 ? Math.sin(uhh * 3.2 + 1) * Math.exp(-uhh * 0.9) * 22 : 0);
  return { heel, bobY };
};
export const yachtTransform = (t: number) => {
  const { heel, bobY } = yachtMotion(t);
  return `translate(0,${bobY.toFixed(2)}) rotate(${heel.toFixed(3)},3000,2900)`;
};
/** Hvor et punkt på båden er lige nu (bob + krængning), så kameraet kan følge med i nærbilleder. */
export const onBoat = (t: number, x: number, y: number) => {
  const { heel, bobY } = yachtMotion(t);
  const a = (heel * Math.PI) / 180, dx = x - 3000, dy = y - 2900;
  return [3000 + dx * Math.cos(a) - dy * Math.sin(a), 2900 + dx * Math.sin(a) + dy * Math.cos(a) + bobY];
};

export const Yacht: React.FC<{ t: number; frame: number }> = ({ t, frame }) => {
  // vind i sejlene
  const billow = smooth((t - TL.sejl + 0.25) / 0.9);
  const flutter = (1 - billow) * (Math.sin(t * 9) * 0.5 + Math.sin(t * 13.7) * 0.5);

  const deck = [...pts(BOW, STERN, (x) => deckY(x, -1)), ...pts(BOW, STERN, (x) => deckY(x, 1)).reverse()];
  const hull = [...pts(BOW, STERN, (x) => deckY(x, 1)), [STERN - 14, wlY(STERN) - 4] as [number, number], ...pts(1790, STERN - 14, wlY).reverse()];
  const nearRail = pts(BOW + 20, STERN, (x) => deckY(x, 1) - 4);

  return (
    <g transform={yachtTransform(t)}>
      <Reflection t={t} />
      {/* skrog */}
      <path d={`${poly(hull)} L1700,2590 Q1716,2770 1790,${wlY(1790)}Z`} fill="url(#gHull)" />
      <path d={`${poly(hull)} L1700,2590 Q1716,2770 1790,${wlY(1790)}Z`} fill="url(#gHullSide)" />
      {/* stævn-kant */}
      <path d={`M1700,2590 Q1716,2770 1790,${wlY(1790)}`} stroke="#eef3f9" strokeWidth={5} fill="none" opacity={0.7} />
      {/* skandækslinje */}
      <path d={poly(pts(BOW + 30, STERN, (x) => deckY(x, 1) + 16))} stroke="#16243b" strokeWidth={9} fill="none" />
      <path d={poly(pts(BOW + 30, STERN, (x) => deckY(x, 1) + 7))} stroke="#ffffff" strokeWidth={2.5} fill="none" opacity={0.5} />
      {/* vandlinje-stribe */}
      <path d={poly(pts(1800, STERN - 14, (x) => wlY(x) - 18))} stroke="#0c1729" strokeWidth={26} fill="none" />
      <path d={poly(pts(1800, STERN - 14, (x) => wlY(x) - 34))} stroke="#7d8fa9" strokeWidth={2} fill="none" opacity={0.6} />
      {/* skrogvinduer */}
      {[0, 1, 2].map((i) => {
        const x = 2560 + i * 330;
        const y0 = deckY(x, 1) + 70, y1 = deckY(x + 250, 1) + 70;
        const lit = 1.6 * lightOn(t, 3);
        return (
          <g key={i}>
            <path d={`M${x},${y0} L${x + 250},${y1} L${x + 236},${y1 + 34} L${x + 6},${y0 + 30}Z`} fill="url(#gGlassDark)" />
            <path d={`M${x},${y0} L${x + 250},${y1} L${x + 236},${y1 + 34} L${x + 6},${y0 + 30}Z`} fill="#ffb766" opacity={lit * 0.35} />
            <path d={`M${x + 30},${y0 + 6} L${x + 150},${y0 + 4 + (y1 - y0) * 0.5}`} stroke="#c7d7ee" strokeWidth={3} opacity={0.35} />
          </g>
        );
      })}
      {/* navn på skroget – titlen inde i verdenen */}
      <g transform={`translate(3860,${deckY(3860, 1) + 118}) rotate(-0.4) skewY(-0.6)`}>
        <text x={0} y={0} fontFamily="Anton" fontSize={66} letterSpacing={22} fill="#13213a" textAnchor="middle">OFFLINE</text>
        <text x={0} y={42} fontFamily="Anton" fontSize={24} letterSpacing={12} fill="#2b3a55" textAnchor="middle">KØBENHAVN</text>
      </g>
      {/* skrogets kontaktlys fra vandet */}
      <path d={poly(pts(1800, STERN - 14, (x) => wlY(x) - 2))} stroke="#9fb6d4" strokeWidth={3} fill="none" opacity={0.35} />

      {/* dæk */}
      <path d={`${poly(deck)}Z`} fill="url(#gDeck)" />
      {/* teak-planker */}
      <g opacity={0.35}>
        {Array.from({ length: 13 }).map((_, i) => {
          const v = -0.95 + i * 0.158;
          return <path key={i} d={poly(pts(BOW + 60, STERN - 6, (x) => deckY(x, v), 30))} stroke="#1d1a1c" strokeWidth={2} fill="none" />;
        })}
      </g>
      {/* måneskin på dækket */}
      <path d={`${poly(deck)}Z`} fill="#b7c8e0" opacity={0.08} />
      {/* fjern ræling */}
      <path d={poly(pts(BOW + 10, STERN, (x) => deckY(x, -1) + 2))} stroke="#dfe7f1" strokeWidth={6} fill="none" opacity={0.85} />

      {/* anker */}
      <Anchor t={t} />

      {/* ruf (kahyt) */}
      <Coach t={t} />

      {/* cockpit */}
      <Cockpit t={t} frame={frame} />

      {/* mast, bom, sejl, rig */}
      <Rig t={t} billow={billow} flutter={flutter} />

      {/* nær ræling: scepter og wirer */}
      <g>
        {Array.from({ length: 12 }).map((_, i) => {
          const x = BOW + 170 + i * 215;
          const y = deckY(x, 1) - 2;
          return <line key={i} x1={x} y1={y} x2={x + 2} y2={y - 82} stroke="url(#gSteel)" strokeWidth={6} />;
        })}
        <path d={poly(nearRail.map(([x, y]) => [x, y - 80] as [number, number]))} stroke="#c6d3e4" strokeWidth={2.6} fill="none" opacity={0.8} />
        <path d={poly(nearRail.map(([x, y]) => [x, y - 42] as [number, number]))} stroke="#c6d3e4" strokeWidth={2} fill="none" opacity={0.6} />
        {Array.from({ length: 12 }).map((_, i) => {
          const x = BOW + 170 + i * 215;
          const y = deckY(x, -1) - 2;
          return <line key={i} x1={x} y1={y} x2={x + 2} y2={y - 70} stroke="#aab9cd" strokeWidth={4} opacity={0.7} />;
        })}
        <path d={poly(pts(BOW + 30, STERN, (x) => deckY(x, -1) - 70))} stroke="#aab9cd" strokeWidth={2} fill="none" opacity={0.5} />
      </g>

      {/* navigationslys */}
      <NavLights t={t} />
      {/* flag agter */}
      <Flag t={t} billow={billow} />
      {/* lanterne agter */}
      <Lantern t={t} />
    </g>
  );
};

const Reflection: React.FC<{ t: number }> = ({ t }) => {
  // spejling af skroget og masten i vandet – skåret i vandrette striber der bølger
  const strips = Array.from({ length: 16 });
  return (
    <g opacity={0.55}>
      {strips.map((_, i) => {
        const y = 2930 + i * 26;
        const dx = Math.sin(t * 1.6 + i * 0.9) * (6 + i * 2.2);
        return <rect key={i} x={1820 + dx + i * 6} y={y} width={2440 - i * 14} height={16} fill="#6f84a3" opacity={0.28 * (1 - i / 16)} />;
      })}
      {Array.from({ length: 22 }).map((_, i) => {
        const y = 2950 + i * 40;
        const dx = Math.sin(t * 1.9 + i * 1.3) * (8 + i * 3);
        return <rect key={i} x={MAST.x - 6 + dx} y={y} width={12} height={24} fill="#c7d6ea" opacity={0.3 * (1 - i / 22)} />;
      })}
    </g>
  );
};

const Coach: React.FC<{ t: number }> = ({ t }) => {
  const { x0, x1, vf, vn } = COACH;
  const front = (v: number) => x0 + Math.pow(Math.abs(v - (vf + vn) / 2) / ((vn - vf) / 2), 2) * 70;
  const top = [
    ...pts(x0 + 70, x1, (x) => coachTop(x, vf), 30),
    ...pts(x0 + 70, x1, (x) => coachTop(x, vn), 30).reverse(),
  ];
  const nose = Array.from({ length: 11 }).map((_, i) => {
    const v = vn - ((vn - vf) * i) / 10;
    const x = front(v);
    return [x, coachTop(x, v)] as [number, number];
  });
  const side = [...pts(x0 + 70, x1, (x) => coachTop(x, vn), 30), ...pts(x0 + 70, x1, (x) => deckY(x, vn), 30).reverse()];
  return (
    <g>
      {/* skygge på dækket */}
      <path d={`${poly(pts(x0 + 40, x1 + 40, (x) => deckY(x, vn) + 6, 20))} L${x1 + 40},${deckY(x1, vn) + 40} L${x0 + 40},${deckY(x0, vn) + 40}Z`} fill="#000" opacity={0.28} filter="url(#fSoftShadow)" />
      <path d={`${poly(side)}Z`} fill="url(#gCoachSide)" />
      {/* rufvinduer */}
      {[0, 1].map((i) => {
        const a = x0 + 260 + i * 470, b = a + 360;
        return (
          <g key={i}>
            <path d={`M${a},${coachTop(a, vn) + 14} L${b},${coachTop(b, vn) + 14} L${b - 18},${deckY(b, vn) - 14} L${a + 10},${deckY(a, vn) - 14}Z`} fill="url(#gGlassDark)" />
            <path d={`M${a},${coachTop(a, vn) + 14} L${b},${coachTop(b, vn) + 14} L${b - 18},${deckY(b, vn) - 14} L${a + 10},${deckY(a, vn) - 14}Z`} fill="#ffb766" opacity={0.55 * lightOn(t, 3)} />
            <ellipse cx={(a + b) / 2} cy={deckY((a + b) / 2, vn) + 30} rx={260} ry={60} fill="url(#gWarmGlow)" opacity={0.45 * lightOn(t, 3)} />
          </g>
        );
      })}
      <path d={`${poly(top)} ${poly(nose).replace("M", "L")}Z`} fill="url(#gCoach)" />
      <path d={poly(pts(x0 + 70, x1, (x) => coachTop(x, vn), 30))} stroke="#f4f8fc" strokeWidth={3} fill="none" opacity={0.7} />
      {/* luge med kahytten under */}
      <HatchView t={t} />
      {/* lille luge fremme */}
      <g transform={`translate(${x0 + 140},${coachTop(x0 + 180, -0.05) - 40})`}>
        <rect x={0} y={0} width={110} height={70} rx={8} fill="#1d2738" />
        <rect x={6} y={6} width={98} height={58} rx={6} fill="url(#gGlassDark)" />
      </g>
      {/* gelænder på ruffet */}
      <path d={poly(pts(x0 + 300, x1 - 60, (x) => coachTop(x, vf + 0.06) - 14, 20))} stroke="#c6d3e4" strokeWidth={5} fill="none" opacity={0.7} />
      <path d={poly(pts(x0 + 300, x1 - 60, (x) => coachTop(x, vn - 0.08) - 14, 20))} stroke="#c6d3e4" strokeWidth={5} fill="none" opacity={0.7} />
    </g>
  );
};

export const HatchView: React.FC<{ t: number }> = ({ t }) => {
  const vaagen = ramp(t, TL.vaagen - 1.2, 0.6) * (1 - ramp(t, TL.stride - 0.6, 0.5));
  return (
    <g transform={`translate(${HATCH.x},${HATCH.y})`}>
      <rect x={-12} y={-10} width={HATCH.w + 24} height={HATCH.h + 22} rx={12} fill="#2a3446" />
      <svg x={0} y={0} width={HATCH.w} height={HATCH.h} viewBox="0 0 1080 810" preserveAspectRatio="xMidYMid slice">
        <Cabin t={t} />
      </svg>
      {/* glas-refleks (forsvinder når kameraet er helt nede ved lugen) */}
      <rect x={0} y={0} width={HATCH.w} height={HATCH.h} fill="#9fb6d4" opacity={0.14 * (1 - vaagen)} />
      <path d={`M${HATCH.w * 0.08},${HATCH.h} L${HATCH.w * 0.38},0 L${HATCH.w * 0.5},0 L${HATCH.w * 0.2},${HATCH.h}Z`} fill="#e3edf9" opacity={0.14 * (1 - vaagen * 0.85)} />
      <rect x={-12} y={-10} width={HATCH.w + 24} height={HATCH.h + 22} rx={12} fill="none" stroke="#c9d6e7" strokeWidth={4} opacity={0.7} />
      <rect x={22} y={-16} width={28} height={10} rx={3} fill="#aebdd1" />
      <rect x={HATCH.w - 50} y={-16} width={28} height={10} rx={3} fill="#aebdd1" />
    </g>
  );
};

export const GLASS = { x: TABLE.x - 118, y: TABLE.y + 4 };
export const GlassOnTable: React.FC<{ t: number }> = ({ t }) => {
  const frost = smooth((t - TL.maerk + 0.1) / 1.2);
  return (
    <g transform={`translate(${GLASS.x},${GLASS.y})`}>
      <ellipse cx={3} cy={24} rx={20} ry={6} fill="#000" opacity={0.4} />
      <path d="M-16,-26 L-13,22 Q0,27 13,22 L16,-26Z" fill="#9fb3cf" opacity={0.32} />
      <rect x={-10} y={-14} width={10} height={9} rx={2} fill="#e6f1ff" opacity={0.8} transform="rotate(12)" />
      <rect x={1} y={-8} width={10} height={9} rx={2} fill="#e6f1ff" opacity={0.75} transform="rotate(-9)" />
      <path d="M-12,-4 L12,-4 L12,20 Q0,24 -12,20Z" fill="#c78b4a" opacity={0.35} />
      <ellipse cx={0} cy={-26} rx={16} ry={5} fill="none" stroke="#e6f0fb" strokeWidth={1.6} opacity={0.8} />
      <path d="M-12,-22 L-10,18" stroke="#fff" strokeWidth={2} opacity={0.5} />
      <g opacity={frost}>
        <path d="M-16,-26 L-13,22 Q0,27 13,22 L16,-26Z" fill="#e8f3ff" opacity={0.45} />
        {Array.from({ length: 22 }).map((_, i) => (
          <circle key={i} cx={-13 + ((i * 7) % 26)} cy={-22 + ((i * 13) % 44)} r={0.8 + (i % 3) * 0.6} fill="#fff" opacity={0.9} />
        ))}
        {/* iskrystaller der vokser */}
        {[0, 1, 2, 3].map((i) => {
          const L = 10 * frost;
          const cx = -8 + i * 5.5, cy = -14 + (i % 2) * 18;
          return (
            <g key={i} stroke="#ffffff" strokeWidth={0.8} opacity={0.9}>
              <line x1={cx - L} y1={cy} x2={cx + L} y2={cy} />
              <line x1={cx} y1={cy - L} x2={cx} y2={cy + L} />
              <line x1={cx - L * 0.7} y1={cy - L * 0.7} x2={cx + L * 0.7} y2={cy + L * 0.7} />
            </g>
          );
        })}
      </g>
    </g>
  );
};

export const PhoneOnTable: React.FC<{ t: number; frame: number }> = ({ t, frame }) => {
  const vib = isRinging(t) ? Math.sin(t * 90) * 1.6 : 0;
  return (
    <g transform={`translate(${PHONE.x + vib},${PHONE.y})`}>
      <Phone t={t} frame={frame} />
    </g>
  );
};

const Cockpit: React.FC<{ t: number; frame: number }> = ({ t, frame }) => {
  const cx0 = 3560, cx1 = 4230;
  const well = [...pts(cx0, cx1, (x) => deckY(x, -0.72), 20), ...pts(cx0, cx1, (x) => deckY(x, 0.72), 20).reverse()];
  const benchF = [...pts(cx0 + 20, cx1 - 30, (x) => deckY(x, -0.72), 12), ...pts(cx0 + 20, cx1 - 30, (x) => deckY(x, -0.4) - 22, 12).reverse()];
  const benchN = [...pts(cx0 + 20, cx1 - 30, (x) => deckY(x, 0.36) - 28, 12), ...pts(cx0 + 20, cx1 - 30, (x) => deckY(x, 0.7), 12).reverse()];
  const { x, y, w, h } = TABLE;
  return (
    <g>
      <path d={`${poly(well)}Z`} fill="#1a1c24" />
      <path d={`${poly(benchF)}Z`} fill="url(#gCushion)" opacity={0.85} />
      <path d={`${poly(benchN)}Z`} fill="url(#gCushion)" />
      {/* hynde-sømme */}
      {[0, 1, 2].map((i) => {
        const xx = cx0 + 200 + i * 170;
        return <line key={i} x1={xx} y1={deckY(xx, 0.38) - 26} x2={xx + 4} y2={deckY(xx, 0.68)} stroke="#6e7889" strokeWidth={3} opacity={0.6} />;
      })}
      {/* bordets skygge og fod */}
      <ellipse cx={x + 10} cy={y + h * 0.75} rx={w * 0.52} ry={h * 0.3} fill="#000" opacity={0.45} filter="url(#fSoftShadow)" />
      <rect x={x - 22} y={y + h * 0.3} width={44} height={60} fill="#2b2622" />
      {/* bordplade (teak, set skråt) */}
      <rect x={x - w / 2} y={y - h / 2} width={w} height={h} rx={22} fill="#3a2f28" transform="translate(0,9)" />
      <rect x={x - w / 2} y={y - h / 2} width={w} height={h} rx={22} fill="url(#gTeak)" />
      {Array.from({ length: 6 }).map((_, i) => (
        <line key={i} x1={x - w / 2 + 14} y1={y - h / 2 + 18 + i * 19} x2={x + w / 2 - 14} y2={y - h / 2 + 18 + i * 19} stroke="#2a221d" strokeWidth={1.4} opacity={0.6} />
      ))}
      <rect x={x - w / 2} y={y - h / 2} width={w} height={h} rx={22} fill="#b7c8e0" opacity={0.08} />
      {/* telefonens lys på bordet */}
      <PhoneSpill t={t} />
      {/* is-spand med flaske */}
      <g transform={`translate(${x + 96},${y - 18})`}>
        <ellipse cx={4} cy={44} rx={40} ry={12} fill="#000" opacity={0.4} />
        <path d="M-32,-6 L-28,40 Q0,50 28,40 L32,-6Z" fill="url(#gSteel)" />
        <ellipse cx={0} cy={-6} rx={32} ry={10} fill="#bfcde0" />
        <ellipse cx={0} cy={-5} rx={27} ry={7.5} fill="#11182a" />
        {[-14, -2, 10].map((ix, i) => <rect key={i} x={ix - 6} y={-11 + (i % 2) * 3} width={13} height={9} rx={2} fill="#dbe9f8" opacity={0.85} />)}
        <path d="M2,-8 L6,-58 L16,-58 L18,-8Z" fill="#0f2318" />
        <rect x={5} y={-74} width={11} height={18} rx={2} fill="#c9b27a" />
        <line x1={8} y1={-52} x2={7} y2={-14} stroke="#8fb39d" strokeWidth={2} opacity={0.5} />
      </g>
      <GlassOnTable t={t} />
      <PhoneOnTable t={t} frame={frame} />
      {/* rat og autopilot */}
      <Helm t={t} />
    </g>
  );
};

/** ringer hun lige nu? (to opkald) */
export const isRinging = (t: number) => (t > TL.hun - 0.2 && t < TL.fejl) || (t > TL.ringede - 0.1 && t < TL.ringede + 1.3 && t < TL.offline + 0.6 + 99);

const PhoneSpill: React.FC<{ t: number }> = ({ t }) => {
  const on = phoneLight(t);
  if (on <= 0.01) return null;
  return <ellipse cx={PHONE.x} cy={PHONE.y + 4} rx={120} ry={50} fill="url(#gCoolGlow)" opacity={on * 0.55} />;
};

/** hvor meget skærmen lyser (0..1) */
export const phoneLight = (t: number) => {
  let v = 0.25; // låseskærm dæmpet
  if (t < TL.vej - 0.5) v = 0.1;
  if (t > TL.vej - 0.4) v = 1;
  if (t > TL.noget1 + 0.6 && t < TL.vind) v = 0.55;
  if (t > TL.sige && t < TL.offline - 0.3) v = 0.6;
  if (t > TL.offline - 0.3) v = 1;
  if (t > TL.naarjeg) v = 0; // batteriet dør
  return v;
};

const Helm: React.FC<{ t: number }> = ({ t }) => {
  const x = 4170, y = deckY(4170, 0) - 40;
  const auto = ramp(t, TL.varetage - 0.2, 0.3);
  const rot = Math.sin(t * 0.7) * 25 + auto * Math.sin((t - TL.varetage) * 1.4) * 60;
  return (
    <g>
      <rect x={x - 10} y={y} width={20} height={70} fill="#3a4250" />
      <g transform={`translate(${x},${y - 10})`}>
        <g transform="scale(0.42,1)">
          <circle r={86} fill="none" stroke="url(#gSteel)" strokeWidth={10} />
          {Array.from({ length: 6 }).map((_, i) => {
            const a = (rot + i * 60) * (Math.PI / 180);
            return <line key={i} x1={0} y1={0} x2={Math.cos(a) * 84} y2={Math.sin(a) * 84} stroke="#a9b8cb" strokeWidth={6} />;
          })}
          <circle r={14} fill="#dfe7f1" />
        </g>
      </g>
      {/* autopilot-display */}
      <g transform={`translate(${x - 70},${y + 30})`}>
        <rect x={-34} y={-20} width={68} height={40} rx={5} fill="#0a0f16" stroke="#5c6b80" strokeWidth={2} />
        <text x={0} y={7} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={16} fill={auto > 0.5 ? "#7dffa8" : "#55708f"}>{auto > 0.5 ? "AUTO" : "STBY"}</text>
        {auto > 0 && <circle cx={0} cy={0} r={60} fill="url(#gGreenGlow)" opacity={auto * 0.35} />}
      </g>
    </g>
  );
};

const Rig: React.FC<{ t: number; billow: number; flutter: number }> = ({ t, billow, flutter }) => {
  const H = { x: MAST.x, y: MAST.top + 20 };
  const T = { x: MAST.x + 6, y: mastBase - 120 };
  const boomEnd = { x: 3760, y: T.y + 70 };
  const bulge = 120 + billow * 360;
  const fl = flutter * 40;
  // storsejl: forlig langs masten, underlig langs bommen, agterlig bulner ud
  const leechC1 = { x: lerp(boomEnd.x, H.x, 0.33) + bulge, y: lerp(boomEnd.y, H.y, 0.33) + fl };
  const leechC2 = { x: lerp(boomEnd.x, H.x, 0.7) + bulge * 0.62, y: lerp(boomEnd.y, H.y, 0.7) - fl };
  const main = `M${H.x},${H.y} L${T.x},${T.y} Q${(T.x + boomEnd.x) / 2},${T.y + 60 + billow * 30} ${boomEnd.x},${boomEnd.y} C${leechC1.x},${leechC1.y} ${leechC2.x},${leechC2.y} ${H.x + 8},${H.y}Z`;
  // forsejl
  const J = { x: MAST.x - 8, y: MAST.top + 190 };
  const tack = { x: BOW + 60, y: deckY(BOW + 60, 0) - 10 };
  const clew = { x: 2330 + billow * 40, y: 2310 + billow * 10 };
  const jb = 60 + billow * 220;
  const jib = `M${J.x},${J.y} L${tack.x},${tack.y} Q${(tack.x + clew.x) / 2},${tack.y + 20} ${clew.x},${clew.y} C${lerp(clew.x, J.x, 0.3) + jb},${lerp(clew.y, J.y, 0.3) + fl * 0.6} ${lerp(clew.x, J.x, 0.7) + jb * 0.55},${lerp(clew.y, J.y, 0.7)} ${J.x},${J.y}Z`;
  const topLight = lightOn(t, 1);
  return (
    <g>
      {/* rigning */}
      <line x1={MAST.x} y1={MAST.top} x2={BOW + 8} y2={deckY(BOW + 8, 0) - 6} stroke="#9aa9be" strokeWidth={3} />
      <line x1={MAST.x} y1={MAST.top} x2={STERN - 20} y2={deckY(STERN - 20, 0) - 30} stroke="#9aa9be" strokeWidth={3} />
      <line x1={MAST.x} y1={MAST.top + 30} x2={MAST.x - 60} y2={deckY(MAST.x - 60, -1)} stroke="#8796ab" strokeWidth={2.5} />
      <line x1={MAST.x} y1={MAST.top + 30} x2={MAST.x + 40} y2={deckY(MAST.x + 40, 1)} stroke="#b6c3d4" strokeWidth={3} />
      {/* forsejl */}
      <path d={jib} fill="url(#gSailJib)" />
      <path d={jib} fill="none" stroke="#e9eef5" strokeWidth={3} opacity={0.6} />
      {[0.3, 0.55, 0.78].map((k, i) => (
        <path key={i} d={`M${lerp(tack.x, J.x, k)},${lerp(tack.y, J.y, k)} Q${lerp(clew.x, J.x, k) - 40},${lerp(clew.y, J.y, k) + 30} ${lerp(clew.x, J.x, k) + jb * (1 - Math.abs(k - 0.45))},${lerp(clew.y, J.y, k)}`} stroke="#8796ab" strokeWidth={2} fill="none" opacity={0.4} />
      ))}
      {/* mast */}
      <path d={`M${MAST.x - 13},${mastBase} L${MAST.x - 8},${MAST.top} L${MAST.x + 8},${MAST.top} L${MAST.x + 13},${mastBase}Z`} fill="url(#gMast)" />
      {/* salingshorn */}
      {[1500, 1040].map((y, i) => (
        <g key={i}>
          <line x1={MAST.x - 120 + i * 30} y1={y + 18} x2={MAST.x + 110 - i * 30} y2={y - 8} stroke="#c7d3e2" strokeWidth={7} strokeLinecap="round" />
        </g>
      ))}
      {/* storsejl */}
      <path d={main} fill="url(#gSail)" />
      {/* sejlets skygge-folder og sømme */}
      {[0.18, 0.36, 0.54, 0.72].map((k, i) => {
        const ly = lerp(T.y, H.y, k);
        const ex = lerp(boomEnd.x, H.x, k) + bulge * (1 - Math.abs(k - 0.45) * 1.2);
        const ey = lerp(boomEnd.y, H.y, k);
        return (
          <g key={i}>
            <path d={`M${MAST.x + 10},${ly} Q${(MAST.x + ex) / 2},${(ly + ey) / 2 + 20 + billow * 26} ${ex},${ey}`} stroke="#dfe8f3" strokeWidth={5} fill="none" opacity={0.3} />
            <path d={`M${MAST.x + 10},${ly + 8} Q${(MAST.x + ex) / 2},${(ly + ey) / 2 + 28 + billow * 26} ${ex},${ey + 8}`} stroke="#5f708a" strokeWidth={3} fill="none" opacity={0.35} />
          </g>
        );
      })}
      <path d={main} fill="none" stroke="#e6eef8" strokeWidth={4} opacity={0.5} />
      {/* skygge i sejlets bug (lys fra venstre) */}
      <path d={`M${MAST.x + 30},${H.y + 200} Q${MAST.x + bulge * 0.9},${(H.y + T.y) / 2} ${MAST.x + 60},${T.y - 40}`} stroke="#3c4c66" strokeWidth={70 + billow * 60} fill="none" opacity={0.18} strokeLinecap="round" filter="url(#fBlur24)" />
      {/* bom */}
      <line x1={T.x} y1={T.y} x2={boomEnd.x + 30} y2={boomEnd.y + 2} stroke="url(#gMast)" strokeWidth={20} strokeLinecap="round" />
      <line x1={T.x} y1={T.y - 6} x2={boomEnd.x + 30} y2={boomEnd.y - 4} stroke="#eef3f8" strokeWidth={4} opacity={0.6} />
      {/* toplys */}
      <circle cx={MAST.x} cy={MAST.top - 8} r={7} fill="#f8fbff" opacity={0.3 + 0.7 * topLight} />
      <circle cx={MAST.x} cy={MAST.top - 8} r={70} fill="url(#gCoolGlow)" opacity={0.6 * topLight} />
      {/* vindviser */}
      <g transform={`translate(${MAST.x},${MAST.top - 20}) rotate(${-20 + Math.sin(t * 2) * 6 + billow * 14})`}>
        <line x1={0} y1={0} x2={0} y2={-40} stroke="#aab8cb" strokeWidth={3} />
        <path d="M0,-40 L-34,-46 L-28,-38Z" fill="#c8202a" />
      </g>
    </g>
  );
};

const NavLights: React.FC<{ t: number }> = ({ t }) => {
  const r = lightOn(t, 0), deck = lightOn(t, 2), stern = lightOn(t, 4);
  return (
    <g>
      <circle cx={BOW + 70} cy={deckY(BOW + 70, 1) - 10} r={7} fill="#ff4c4c" opacity={0.3 + 0.7 * r} />
      <circle cx={BOW + 70} cy={deckY(BOW + 70, 1) - 10} r={60} fill="url(#gRedGlow)" opacity={0.7 * r} />
      <circle cx={BOW + 60} cy={deckY(BOW + 60, -1) - 8} r={5} fill="#6dff9b" opacity={0.3 + 0.7 * r} />
      <circle cx={BOW + 60} cy={deckY(BOW + 60, -1) - 8} r={44} fill="url(#gGreenGlow)" opacity={0.6 * r} />
      {/* små dæklys langs rælingen */}
      {Array.from({ length: 6 }).map((_, i) => {
        const x = 2250 + i * 360;
        return (
          <g key={i}>
            <circle cx={x} cy={deckY(x, 1) + 4} r={6} fill="#eaf5ff" opacity={0.25 + 0.75 * deck} />
            <ellipse cx={x} cy={deckY(x, 1) + 30} rx={90} ry={40} fill="url(#gCoolGlow)" opacity={0.75 * deck} />
          </g>
        );
      })}
      <circle cx={STERN - 10} cy={deckY(STERN - 10, 0.2) - 30} r={6} fill="#fff" opacity={0.3 + 0.7 * stern} />
      <circle cx={STERN - 10} cy={deckY(STERN - 10, 0.2) - 30} r={52} fill="url(#gCoolGlow)" opacity={0.5 * stern} />
    </g>
  );
};

const Flag: React.FC<{ t: number; billow: number }> = ({ t, billow }) => {
  const bx = STERN + 30, by = deckY(STERN, 0.3) - 10;
  const top = { x: bx + 40, y: by - 210 };
  const len = 150, hgt = 100;
  const amp = 8 + billow * 10;
  const seg = 8;
  const edge = (yy: number) =>
    Array.from({ length: seg + 1 }).map((_, i) => {
      const u = i / seg;
      return [top.x + u * len, top.y + yy + Math.sin(t * 7 - u * 5) * amp * u] as [number, number];
    });
  const topE = edge(0), botE = edge(hgt).reverse();
  const at = (u: number, v: number) => [top.x + u * len, top.y + v * hgt + Math.sin(t * 7 - u * 5) * amp * u] as [number, number];
  const band = (u0: number, u1: number, v0: number, v1: number) => {
    const p = [at(u0, v0), at((u0 + u1) / 2, v0), at(u1, v0), at(u1, v1), at((u0 + u1) / 2, v1), at(u0, v1)];
    return poly(p) + "Z";
  };
  return (
    <g>
      <line x1={bx} y1={by} x2={top.x} y2={top.y - 6} stroke="#c7d3e2" strokeWidth={6} />
      <path d={`${poly(topE)} ${poly(botE).replace("M", "L")}Z`} fill="#b8202e" />
      <path d={band(0.33, 0.45, 0, 1)} fill="#e9edf2" />
      <path d={band(0, 1, 0.42, 0.58)} fill="#e9edf2" />
      <path d={`${poly(topE)} ${poly(botE).replace("M", "L")}Z`} fill="#0a1530" opacity={0.3} />
    </g>
  );
};

export const LANTERN = { x: STERN - 90, y: deckY(STERN - 90, -0.9) - 150 };
export const Lantern: React.FC<{ t: number }> = ({ t }) => {
  const { x, y } = LANTERN;
  // "Lever, som vi' døende": flammen gutter og dør næsten
  const dying = ramp(t, TL.doende - 0.15, 0.25) * (1 - ramp(t, TL.doende + 1.4, 0.8));
  const fl = 0.82 + 0.1 * Math.sin(t * 17) + 0.08 * Math.sin(t * 29.3);
  const gutter = dying > 0 ? (Math.sin(t * 41) > 0.25 ? 0.12 : 0.55) : 1;
  const lum = fl * (1 - dying * (1 - gutter)) * (1 - 0.35 * ramp(t, TL.offline, 0.3) * (1 - ramp(t, TL.offline + 0.6, 0.4)));
  const S = 1.7; // lanterne-størrelse
  const fh = 30 * lum + 4;
  return (
    <g>
      {/* lyspøl på dækket og stor glød */}
      <ellipse cx={x} cy={deckY(x, -0.9) - 10} rx={300} ry={70} fill="url(#gWarmGlow)" opacity={0.5 * lum} />
      <circle cx={x} cy={y} r={430} fill="url(#gWarmGlow)" opacity={0.42 * lum} />
      <circle cx={x} cy={y} r={150} fill="url(#gWarmGlow)" opacity={0.55 * lum} />
      <line x1={x} y1={y + 46 * S} x2={x} y2={deckY(x, -0.9) - 8} stroke="#5d6878" strokeWidth={7} />
      <line x1={x + 3} y1={y + 46 * S} x2={x + 3} y2={deckY(x, -0.9) - 8} stroke="#ffcf8a" strokeWidth={2} opacity={0.5 * lum} />
      <g transform={`translate(${x},${y}) scale(${S})`}>
        {/* bøjle */}
        <path d="M-14,-46 Q0,-70 14,-46" stroke="#a8875a" strokeWidth={4} fill="none" />
        {/* top-hætte */}
        <path d="M-22,-30 L-14,-44 L14,-44 L22,-30Z" fill="#6f5434" />
        <path d="M-14,-44 L14,-44 L18,-37 L-18,-37Z" fill="#c9a46a" opacity={0.7} />
        <rect x={-24} y={-31} width={48} height={6} rx={2} fill="#8a6a40" />
        {/* glas */}
        <path d="M-18,-25 Q-24,0 -17,28 L17,28 Q24,0 18,-25Z" fill="#ffd38f" opacity={0.18 + 0.42 * lum} />
        <path d="M-18,-25 Q-24,0 -17,28 L17,28 Q24,0 18,-25Z" fill="none" stroke="#d9b47a" strokeWidth={1.5} opacity={0.6} />
        <ellipse cx={0} cy={4} rx={16} ry={22} fill="#fff0c8" opacity={0.35 * lum} />
        {/* flamme */}
        <path d={`M0,14 q-8,-${fh * 0.45} 0,-${fh} q8,${fh * 0.55} 0,${fh}`} fill="#ffb24a" opacity={0.9 * lum + 0.1} />
        <path d={`M0,12 q-4,-${fh * 0.3} 0,-${fh * 0.62} q4,${fh * 0.32} 0,${fh * 0.62}`} fill="#fffbe8" opacity={lum} />
        <rect x={-3} y={12} width={6} height={6} fill="#3a2a1a" />
        {/* stænger */}
        {[-12, 0, 12].map((bx) => (
          <line key={bx} x1={bx * 1.3} y1={-25} x2={bx * 1.2} y2={28} stroke="#7a5c38" strokeWidth={2.2} />
        ))}
        {/* glans */}
        <path d="M-13,-18 Q-17,2 -12,22" stroke="#ffffff" strokeWidth={2.5} fill="none" opacity={0.55} />
        {/* bund */}
        <rect x={-22} y={27} width={44} height={9} rx={3} fill="#6f5434" />
        <rect x={-18} y={35} width={36} height={10} rx={2} fill="#4d3a24" />
      </g>
      {/* gnister der stiger når flammen dør */}
      {dying > 0 &&
        Array.from({ length: 9 }).map((_, i) => {
          const ph = (t * 0.9 + i * 0.137) % 1;
          return <circle key={i} cx={x + Math.sin(i * 2.1 + t * 3) * 24 * ph} cy={y - 60 - ph * 260} r={3.2 * (1 - ph)} fill="#ffc46a" opacity={(1 - ph) * dying * 0.9} />;
        })}
    </g>
  );
};

const Anchor: React.FC<{ t: number }> = ({ t }) => {
  // "hold you down": ankeret falder fra stævnen ned i vandet
  const k = easeOut((t - TL.hold - 0.1) / 0.75);
  const x = BOW + 10, y0 = deckY(BOW + 10, 0.3) + 50;
  const y = lerp(y0, 2920, k);
  const sub = clamp((y - 2860) / 120);
  const splash = t - (TL.hold + 0.75);
  return (
    <g>
      <line x1={BOW + 6} y1={deckY(BOW, 0) - 4} x2={x} y2={y - 34} stroke="#8a97aa" strokeWidth={6} strokeDasharray="10 5" />
      <g transform={`translate(${x},${y})`} opacity={1 - sub * 0.85}>
        <path d="M0,-40 L0,20 M-26,6 Q0,36 26,6" stroke="url(#gSteel)" strokeWidth={9} fill="none" strokeLinecap="round" />
        <line x1={-14} y1={-28} x2={14} y2={-28} stroke="#c7d3e2" strokeWidth={7} strokeLinecap="round" />
        <circle cx={0} cy={-44} r={7} fill="none" stroke="#c7d3e2" strokeWidth={4} />
      </g>
      {splash > 0 && splash < 1.6 && (
        <g opacity={1 - splash / 1.6}>
          {Array.from({ length: 12 }).map((_, i) => {
            const a = -Math.PI * (0.1 + 0.8 * (i / 11));
            const r = 30 + splash * 260;
            const g = splash * splash * 300;
            return <circle key={i} cx={x + Math.cos(a) * r} cy={2920 + Math.sin(a) * r * 0.9 + g} r={6 - splash * 2.5} fill="#dbe8f6" />;
          })}
          <ellipse cx={x} cy={2925} rx={40 + splash * 260} ry={10 + splash * 50} fill="none" stroke="#c9d8ea" strokeWidth={6} />
          <ellipse cx={x} cy={2925} rx={20 + splash * 140} ry={5 + splash * 26} fill="none" stroke="#c9d8ea" strokeWidth={4} />
        </g>
      )}
    </g>
  );
};
