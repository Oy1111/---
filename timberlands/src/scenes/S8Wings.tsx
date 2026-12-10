import React from "react";
import { at, BEATS } from "../data/timing";
import { backOut, clamp, easeIn, easeOut, lerp, pulseAt } from "../lib";
import { camKeys, CK, Par, Sparks } from "../world/fx";
import { Feathers } from "../world/props";
import { BenchSet, BOOT_X, BOOT_Y } from "./Bench";

const ROOT_X = BOOT_X + 110;
const ROOT_Y = BOOT_Y + 270;

/** S8: "Vinger på mig, jeg spreder, spreder" */
export const S8Wings: React.FC<{ t: number }> = ({ t }) => {
  const tV = at(9, "Vinger");
  const tPa = at(9, "på");
  const tS1 = at(9, "spreder");
  const tS2 = at(9, "spreder", 1);
  const keys: CK[] = [
    [36.35, 420, 1170, 1.55],
    [tV, 400, 1160, 1.6],
    [tPa + 0.3, 440, 1150, 1.35],
    [tS1 - 0.05, 470, 1110, 1.12],
    [tS1 + 0.2, 470, 1020, 0.98],
    [tS2 + 0.1, 470, 960, 0.88],
    [38.3, 470, 960, 0.9],
  ];
  const c = camKeys(t, keys, 0.8);
  const d1 = t - tS1;
  const d2 = t - tS2;
  const shake = (d1 > 0 && d1 < 0.35 ? Math.exp(-d1 * 10) * 14 : 0) + (d2 > 0 && d2 < 0.4 ? Math.exp(-d2 * 9) * 22 : 0);
  c.sx = Math.sin(t * 81) * shake;
  c.sy = Math.cos(t * 67) * shake;
  const amt = t < tV - 0.06 ? 0 : backOut(clamp((t - tV + 0.06) / 0.28), 2);
  let w = 0.1 + Math.sin(t * 5) * 0.04;
  if (t > tS1 - 0.1) w = lerp(0.12, 1, easeOut((t - tS1 + 0.1) / 0.13));
  if (t > tS1 + 0.15) w = lerp(1, 0.3, easeIn((t - tS1 - 0.15) / 0.22));
  if (t > tS2 - 0.08) w = lerp(0.3, 1.12, easeOut((t - tS2 + 0.08) / 0.1));
  if (t > tS2 + 0.1) w = 0.95 + Math.sin((t - tS2) * 14) * 0.15;
  const lift = (d1 > 0 ? -70 * easeOut(d1 / 0.25) : 0) + (d2 > 0 ? -150 * easeOut(d2 / 0.35) + Math.sin(d2 * 7) * 12 : 0);
  const swing = (d1 > 0 ? 7 * Math.exp(-d1 * 1.2) * Math.sin(d1 * 5) : 0) + (d2 > 0 ? 9 * Math.exp(-d2 * 1.2) * Math.sin(d2 * 5) : 0);
  // syning: nål der går gennem vingeroden på "på mig"
  const sew = clamp((t - tPa + 0.1) / 0.6);
  const na = sew * Math.PI * 4;
  return (
    <g>
      <BenchSet
        t={t}
        cam={c}
        boot={{ tone: 1, wings: w, wingAmt: amt * lerp(1, 1.75, clamp(w)), laced: 1, rim: "#ffcf7a" }}
        bootY={lift}
        bootR={d2 > 0 ? -4 * easeOut(d2 / 0.3) : 0}
        swing={swing}
        warm={pulseAt(t, tS2, 3) * 0.7 + pulseAt(t, tS1, 4) * 0.4}
        showTin
      />
      <Par c={c} p={1}>
        {/* fjer der daler ind fra fuglene */}
        <Feathers t={t} t0={36.0} x={500} y={500} n={7} seed={41} color="#9aa3b8" spread={700} />
        {/* syning */}
        {sew > 0 && sew < 1 && (
          <g>
            <path
              d={`M${ROOT_X - 60} ${ROOT_Y - 120} Q${ROOT_X + Math.cos(na) * 70} ${ROOT_Y + Math.sin(na) * 40 - 60} ${ROOT_X + Math.cos(na) * 50} ${ROOT_Y + Math.sin(na) * 30}`}
              stroke="#f2c14e"
              strokeWidth={3}
              fill="none"
            />
            <g transform={`translate(${ROOT_X + Math.cos(na) * 50},${ROOT_Y + Math.sin(na) * 30}) rotate(${(na * 180) / Math.PI + 60})`}>
              <rect x={-4} y={-70} width={8} height={90} rx={4} fill="#e8eef8" />
              <rect x={-2} y={-64} width={4} height={14} rx={2} fill="#3a3e4a" />
            </g>
          </g>
        )}
        {amt > 0 && amt < 1.2 && t < tV + 0.4 && <Sparks t={t} t0={tV} x={ROOT_X} y={ROOT_Y} n={14} seed={5} power={0.7} color="#ffe6a0" />}
        <Feathers t={t} t0={tS1} x={ROOT_X - 120} y={ROOT_Y - 200} n={10} seed={51} color="#e6b86c" spread={800} />
        <Feathers t={t} t0={tS2} x={ROOT_X - 140} y={ROOT_Y - 260} n={16} seed={61} color="#f0c27a" spread={1100} />
      </Par>
      {pulseAt(t, tS2, 6) > 0.01 && <rect width={1080} height={1920} fill="#ffe2a8" opacity={pulseAt(t, tS2, 6) * 0.3} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};

/** S9: "Popper to piller, bliver gladere, gladere" – to nitter popper i som øjne, sømmen smiler */
export const S9Smile: React.FC<{ t: number }> = ({ t }) => {
  const tP = at(10, "Popper");
  const tTo = at(10, "to");
  const tPi = at(10, "piller");
  const tG1 = at(10, "gladere");
  const tG2 = at(10, "gladere", 1);
  const FX = BOOT_X + 520;
  const FY = BOOT_Y + 440;
  const keys: CK[] = [
    [38.3, FX - 20, FY - 10, 2.2],
    [tTo + 0.1, FX - 10, FY - 20, 2.3],
    [tPi + 0.2, FX - 30, FY - 30, 2.1, 2],
    [tG1, FX - 60, FY - 40, 1.75],
    [tG2, FX - 130, FY - 100, 1.35],
    [40.4, 520, 1160, 1.1],
    [42.4, 500, 1100, 0.98],
  ];
  const c = camKeys(t, keys, 0.8);
  const p1 = t - tP;
  const p2 = t - tTo;
  const shake = (p1 > 0 && p1 < 0.25 ? Math.exp(-p1 * 14) * 14 : 0) + (p2 > 0 && p2 < 0.25 ? Math.exp(-p2 * 14) * 14 : 0);
  c.sx = Math.sin(t * 90) * shake;
  c.sy = Math.cos(t * 77) * shake;
  const e = 0.5 * clamp((t - tP + 0.03) / 0.1) + 0.5 * clamp((t - tTo + 0.03) / 0.1);
  const sm = 0.6 * easeOut(clamp((t - tG1 + 0.05) / 0.25)) + 0.4 * easeOut(clamp((t - tG2 + 0.05) / 0.25));
  // dans på beatet i pausen
  let bob = 0;
  let rot = 0;
  for (const b of BEATS) {
    if (b < 40.3 || b > 42.3) continue;
    const d = t - b;
    if (d >= 0 && d < 0.5) {
      bob += -50 * Math.sin((d / 0.5) * Math.PI);
      rot += (BEATS.indexOf(b) % 2 ? 4 : -4) * Math.sin((d / 0.5) * Math.PI);
    }
  }
  const wings = 0.55 + Math.sin(t * 9) * 0.25 * clamp((t - 40.2) / 0.3);
  const hover = -60 * (1 - easeOut(clamp((t - 38.3) / 0.5)));
  return (
    <g>
      <BenchSet
        t={t}
        cam={c}
        boot={{ tone: 1, wings, wingAmt: 1.3, eyes: e, smile: sm, laced: 1, rim: "#ffcf7a" }}
        bootY={hover + bob}
        bootR={rot}
        swing={Math.sin(t * 2.4) * 2.5 * clamp((t - 40.2) / 0.5)}
        warm={0.25 * easeOut(clamp((t - tG1) / 0.4)) + 0.35 * easeOut(clamp((t - tG2) / 0.4)) + pulseAt(t, tG2, 4) * 0.4}
      />
      <Par c={c} p={1}>
        <Sparks t={t} t0={tP} x={BOOT_X + 486} y={BOOT_Y + 404} n={12} seed={71} power={0.45} />
        <Sparks t={t} t0={tTo} x={BOOT_X + 540} y={BOOT_Y + 432} n={12} seed={72} power={0.45} />
      </Par>
      {pulseAt(t, tG1, 6) > 0.01 && <rect width={1080} height={1920} fill="#ffcf7a" opacity={pulseAt(t, tG1, 6) * 0.22} style={{ mixBlendMode: "screen" }} />}
      {pulseAt(t, tG2, 5) > 0.01 && <rect width={1080} height={1920} fill="#ffcf7a" opacity={pulseAt(t, tG2, 5) * 0.3} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};
