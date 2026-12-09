import React from "react";
import { SceneProps } from "./types";
import { Smoke, Sparkle, camT } from "../ab/parts";
import { CarKey, OpenHand } from "../ab/Hand";
import { at, clamp, easeOut, kf, pulse } from "../lib";

/** 7 · NØGLEN – "Gi'r dig min bilnøgl'": nøglen daler ned i hendes åbne håndflade; BILNØGL' = landing, LED blinker, glimt. */
export const S07Noeglen: React.FC<SceneProps> = ({ t, lt }) => {
  const tG = at("gi'r", 7);
  const tB = at("bilnøgl'", 7);
  const fall = clamp((t - tG + 0.1) / (tB - tG + 0.1)) ** 1.6;
  const landed = t >= tB;
  const after = Math.max(0, t - tB);
  const bounce = landed ? Math.sin(after * 18) * Math.exp(-after * 7) * 30 : 0;
  const ky = landed ? 1290 - bounce : -260 + fall * 1550;
  const kr = landed ? -62 + Math.sin(after * 14) * Math.exp(-after * 6) * 12 : -10 + Math.sin(lt * 5) * 25 - fall * 52;
  const hit = pulse(t, tB, 0.5);
  const dip = landed ? Math.sin(Math.min(after * 9, Math.PI)) * 22 * Math.exp(-after * 3) : 0;
  const led = landed ? (Math.sin(after * 22) > 0 ? 1 : 0.2) * clamp(1 - after / 0.6) : 0;
  const z = kf(lt, [[0, 1.0], [1.2, 1.08]]) * (1 + hit * 0.04);
  return (
    <g>
      <defs>
        <radialGradient id="s7bg" cx="0.5" cy="0.45" r="0.7">
          <stop offset="0" stopColor="#5a2c8a" />
          <stop offset="0.55" stopColor="#24124a" />
          <stop offset="1" stopColor="#0a0612" />
        </radialGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#s7bg)" />
      <g transform={camT(540, 1150, z, 0.3)}>
        <Smoke n="smokeP" x={220} y={1500} s={900} o={0.35} rot={lt * 10} />
        <Smoke n="smokeB" x={880} y={900} s={900} o={0.3} rot={-lt * 10} />
        {/* lyskegle ovenfra */}
        <path d="M 400,0 L 680,0 L 1000,1920 L 80,1920 Z" fill="#ffd6ea" opacity={0.07} filter="url(#b24)" />
      </g>
      <g transform={camT(540, 1150, z, 1)}>
        <ellipse cx={540} cy={1400} rx={360} ry={120} fill="#000" opacity={0.35} filter="url(#b24)" />
        <OpenHand x={560} y={1400 + dip} s={1.4} id="s7h" cup={landed ? clamp(after / 0.3) * 0.5 : 0} />
        <circle cx={540} cy={1300} r={280 * hit + 1} fill="url(#rGlowP)" opacity={hit} />
        <CarKey x={540} y={ky + dip} s={1.55} rot={kr} led={led} id="s7k" />
        {/* fart-streger mens den falder */}
        {!landed && fall > 0.2 &&
          [-30, 0, 30].map((dx, i) => <line key={i} x1={540 + dx} y1={ky - 120 - i * 30} x2={540 + dx} y2={ky - 320 - i * 40} stroke="#fff" strokeWidth={4} opacity={0.35 * fall} strokeLinecap="round" />)}
        {landed &&
          Array.from({ length: 10 }).map((_, i) => {
            const a = (i / 10) * Math.PI * 2;
            const k = easeOut(after / 0.6);
            return <Sparkle key={i} x={540 + Math.cos(a) * (60 + 300 * k)} y={1330 + Math.sin(a) * (40 + 200 * k)} s={36 * (1 - k)} o={(1 - k) * 1.4} rot={i * 20} />;
          })}
      </g>
    </g>
  );
};
