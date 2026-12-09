import React from "react";
import { SceneProps } from "./types";
import { Cloud, Moon, Smoke, Sparkle, Stars, camT } from "../ab/parts";
import { HerProfile, LaminPortrait, Heart } from "../ab/People";
import { at, ap, clamp, easeInOut, easeOut, kf, lerp, pulse, rnd } from "../lib";

const HX = 300;
/** 2 · PARRET – "Hun vil gern' blande enzym" / "Hun fortæller, jeg' lige hendes type, men–" */
export const S02Parret: React.FC<SceneProps> = ({ t, lt }) => {
  const tBl = at("blande", 1);
  const tEn = at("enzym", 1);
  const tFo = at("fortæller,", 2);
  const tTy = at("type,", 2);
  const tMen = at("men–", 2);
  const T0 = t - lt;
  const L2 = at("Hun", 2) - T0;
  // kamera: bredt → tæt på hende → tilt op når han letter
  const z = kf(lt, [[0, 1.0], [L2 - 0.2, 1.06], [L2 + 0.6, 1.32], [tMen - T0, 1.36]]);
  const cx = kf(lt, [[0, 540], [L2 - 0.2, 540], [L2 + 0.6, 480]]);
  const cyc = kf(lt, [[0, 1000], [L2 + 0.6, 1040], [tMen - T0, 1020], [tMen - T0 + 0.5, 760]]);
  const mix = easeInOut((t - tBl + 0.2) / 0.7); // røgen hvirvler sammen
  const heart = ap(t, tEn - 0.02, 0.35);
  const settle = easeInOut(clamp((t - tEn - 0.55) / 0.8)); // hjertet glider ned mellem dem, så ansigterne er fri
  const lift = easeInOut((t - tMen + 0.05) / 0.55); // han letter mod skyerne
  const talk = t > tFo - 0.1 && t < tMen + 0.3 ? 0.5 + 0.5 * Math.sin(t * 22) : 0;
  const blink = Math.max(0, 1 - Math.abs(((t * 0.9) % 3.2) - 1.6) * 12);
  const typeK = ap(t, tTy, 0.3);
  return (
    <g>
      <defs>
        <linearGradient id="s2sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0b0720" />
          <stop offset="0.35" stopColor="#1d1645" />
          <stop offset="0.62" stopColor="#4a2266" />
          <stop offset="0.8" stopColor="#7a2c74" />
          <stop offset="1" stopColor="#2a1240" />
        </linearGradient>
      </defs>
      <g transform={camT(cx, cyc, z, 0.2)}>
        <rect x={-600} y={-900} width={2300} height={3800} fill="url(#s2sky)" />
        <Stars n={90} seed="s2" w={1500} h={1300} x0={-200} y0={-400} t={t} />
        <Moon x={540} y={640} r={110} glow={0.8 + heart * 0.6} />
      </g>
      <g transform={camT(cx, cyc, z, 0.5)}>
        <Cloud n="cloudD" x={250 - lt * 10} y={900} w={1200} o={0.7} />
        <Cloud n="cloudD" x={900 + lt * 10} y={880} w={1100} o={0.65} flip />
      </g>
      <g transform={camT(cx, cyc, z, 1)}>
        {/* HAM: blå sky + portræt, letter på "men–" */}
        <g transform={`translate(0,${-lift * 900})`}>
          <LaminPortrait x={800} y={930} h={380} id="s2l" />
          <Cloud n="cloudB" x={820} y={1640} w={1250} />
          <Cloud n="cloudB" x={1000} y={1720} w={900} o={0.9} flip />
        </g>
        {/* HENDE: pink sky + profil */}
        <HerProfile x={HX} y={985} s={1.22} t={t} talk={talk} blink={blink} id="s2h" />
        <Cloud n="cloudP" x={260} y={1650} w={1250} />
        <Cloud n="cloudP" x={60} y={1730} w={900} o={0.9} flip />
        <Cloud n="cloudD" x={300} y={2080} w={1500} />
        <Cloud n="cloudD" x={900} y={2100} w={1400} flip />
        {/* røg fra hver side der blandes */}
        {[0, 1, 2, 3, 4, 5].map((i) => {
          const a = (i / 6) * Math.PI * 2 + t * 1.6;
          const rr = lerp(260, 90, mix) + i * 8;
          const px = lerp(400 + i * 12, 540 + Math.cos(a) * rr * 0.6, mix);
          const py = lerp(1080 + Math.sin(t * 2 + i) * 40, 1040 + Math.sin(a) * rr * 0.4, mix);
          const bx = lerp(660 - i * 12, 540 - Math.cos(a) * rr * 0.6, mix);
          const by = lerp(1080 + Math.cos(t * 2 + i) * 40, 1040 - Math.sin(a) * rr * 0.4, mix);
          const so = (0.55 - heart * 0.45) * (0.6 + 0.4 * ap(t, T0 + 0.1 + i * 0.1, 0.5));
          return (
            <g key={i}>
              <Smoke n={i % 2 ? "smokeP" : "smokeP2"} x={px} y={py} s={300 + i * 30} o={so} rot={i * 60 + t * 30} />
              <Smoke n={i % 2 ? "smokeB" : "smokeB2"} x={bx} y={by} s={300 + i * 30} o={so} rot={-i * 60 - t * 30} />
            </g>
          );
        })}
        {/* ENZYM: violet hjerte-sky */}
        {heart > 0 && (
          <g>
            <Smoke n="smokeV" x={540} y={1030} s={900 * heart} o={0.9 * heart * (1 - lift)} rot={t * 20} />
            <circle cx={540} cy={1040} r={260 * heart} fill="url(#rGlowV)" opacity={0.8 * heart} />
            <Heart x={540} y={lerp(1050, 1390, settle)} s={300 * lerp(1, 0.6, settle) * (0.4 + 0.6 * heart) * (1 + pulse(t, tEn, 0.3) * 0.12)} o={heart * 0.85 * (1 - lift * 0.8)} c0="#f0c8ff" c1="#7a2ec0" id="s2hh" />
            {Array.from({ length: 10 }).map((_, i) => {
              const a = (i / 10) * Math.PI * 2;
              const k = easeOut((t - tEn) / 0.6);
              return <Sparkle key={i} x={540 + Math.cos(a) * 220 * k} y={1040 + Math.sin(a) * 200 * k} s={26 * (1 - k * 0.6)} o={(1 - k) * 1.2} rot={i * 20} />;
            })}
          </g>
        )}
        {/* hun hvisker: små pink puf + hjerter fra læberne */}
        {[0, 1, 2, 3, 4, 5].map((i) => {
          const st = tFo + i * 0.32;
          const k = (t - st) / 1.3;
          if (k < 0 || k > 1) return null;
          const lx = HX + 165 * 1.22 + k * 140;
          const ly = 985 + 60 * 1.22 - k * 160 + Math.sin(k * 6 + i) * 14;
          return i % 2 ? (
            <Heart key={i} x={lx} y={ly} s={40 + k * 30} o={(1 - k) * 0.9} id={`s2w${i}`} rot={Math.sin(i) * 15} />
          ) : (
            <Smoke key={i} n="smokeP" x={lx} y={ly} s={160 + k * 200} o={(1 - k) * 0.5} rot={i * 40} />
          );
        })}
        {/* TYPE: hjerte-ramme rundt om ham + "✓" */}
        {typeK > 0 && (
          <g transform={`translate(0,${-lift * 900})`}>
            <Heart x={790} y={990} s={520 * (0.85 + 0.15 * typeK)} o={typeK * 0.95} c0="#ffd0e6" c1="#ff5fa2" id="s2tf" outline />
            <Sparkle x={1010} y={760} s={40 * typeK} o={typeK} />
            <Sparkle x={590} y={790} s={28 * typeK} o={typeK} rot={20} />
          </g>
        )}
        {/* fartstriber når han letter */}
        {lift > 0.02 &&
          Array.from({ length: 9 }).map((_, i) => (
            <line key={i} x1={640 + i * 40} y1={1300 - lift * 900 + rnd("ln" + i) * 300} x2={640 + i * 40} y2={1300 - lift * 900 + 300 + rnd("ln" + i) * 500} stroke="#bfe3ff" strokeWidth={4} opacity={0.35 * (1 - Math.abs(lift - 0.5) * 2) * clamp(lift * 3)} strokeLinecap="round" />
          ))}
      </g>
    </g>
  );
};
