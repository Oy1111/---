import React from "react";
import { SceneProps } from "./types";
import { Moon, Smoke, Sparkle, Stars, camT } from "../ab/parts";
import { SuvSide } from "../ab/CarSide";
import { SuvRear } from "../ab/Car";
import { Skyline } from "../ab/City";
import { at, clamp, easeInOut, easeOut, kf, lerp, pulse, rnd } from "../lib";

/** 18 · X5 – "Røgskyer i en X5'er": SUV'en fra siden med kabinen fuld af sky; X5'ER = kameraet piskes om bag bilen, pladen siger X5. */
export const S18X5: React.FC<SceneProps> = ({ t, lt }) => {
  const tR = at("røgskyer", 18);
  const tX = at("x5'er", 18);
  const smoke = easeOut(clamp((t - tR + 0.2) / 0.5));
  const whip = easeInOut(clamp((t - tX + 0.18) / 0.3));
  const plate = pulse(t, tX + 0.05, 0.8);
  const scroll = lt * 900;
  const z = kf(lt, [[0, 1.1], [1.0, 1.0]]);
  return (
    <g>
      <defs>
        <linearGradient id="s18sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0a0620" />
          <stop offset="0.5" stopColor="#3a1f6a" />
          <stop offset="0.62" stopColor="#ff9fb0" />
          <stop offset="0.63" stopColor="#1a1030" />
          <stop offset="1" stopColor="#0c0818" />
        </linearGradient>
      </defs>
      {/* SIDEVIEW */}
      {whip < 1 && (
        <g opacity={1 - whip} transform={`translate(${-whip * 700},0)`}>
          <rect width={1080} height={1920} fill="url(#s18sky)" />
          <Stars n={70} seed="s18" w={1080} h={800} y0={200} t={t} />
          <Moon x={260} y={760} r={110} />
          <g transform={`translate(${-(scroll * 0.25) % 1080},0)`}>
            {[0, 1].map((k) => (
              <g key={k} transform={`translate(${k * 1080},0)`}>
                <g transform="translate(540,1180) scale(0.55) translate(-540,-1080)">
                  <Skyline y={1080} t={t} lit={1} id={`s18c${k}`} turb={false} />
                </g>
              </g>
            ))}
          </g>
          <rect x={0} y={1205} width={1080} height={720} fill="#120c1e" />
          {Array.from({ length: 8 }).map((_, i) => {
            const x = 1200 - ((scroll + i * 300) % 2400);
            return <rect key={i} x={x} y={1500} width={160} height={10} fill="#fff" opacity={0.5} />;
          })}
          {/* lygtepæle der suser forbi */}
          {Array.from({ length: 3 }).map((_, i) => {
            const x = 1400 - ((scroll * 1.6 + i * 800) % 2400);
            return (
              <g key={i}>
                <rect x={x} y={700} width={14} height={720} fill="#07050a" />
                <circle cx={x + 7} cy={700} r={80} fill="url(#rGlowA)" opacity={0.7} />
              </g>
            );
          })}
          <g transform={camT(540, 1080, z, 1)}>
            <SuvSide x={540} y={1440} w={960} t={t} id="s18s" smoke={smoke} wheel={lt * 900} />
            {/* røg der vælter ud af vinduet og trækker bagud */}
            {smoke > 0 &&
              Array.from({ length: 9 }).map((_, i) => {
                const k = (lt * 0.7 + i / 9) % 1;
                return <Smoke key={i} n={i % 3 === 0 ? "smokeP" : "smoke0"} x={480 - k * 900 + Math.sin(i) * 40} y={1230 - k * 260 + rnd("sy" + i) * 60} s={260 + k * 600} o={smoke * (1 - k) * 0.75} rot={i * 50 + lt * 40} />;
              })}
          </g>
        </g>
      )}
      {/* BAGFRA */}
      {whip > 0 && (
        <g opacity={whip} transform={`translate(${(1 - whip) * 700},0)`}>
          <rect width={1080} height={1920} fill="url(#s18sky)" />
          <Stars n={70} seed="s18b" w={1080} h={800} y0={200} t={t} />
          <polygon points="510,1215 570,1215 1500,1920 -420,1920" fill="#120c1e" />
          {Array.from({ length: 8 }).map((_, i) => {
            const u = (i + ((lt * 2.4) % 1)) / 8;
            const s0 = u ** 2.2;
            return <line key={i} x1={540} y1={1215 + 705 * s0} x2={540} y2={1215 + 705 * Math.min(1, (u + 0.04) ** 2.2)} stroke="#fff" strokeWidth={3 + 22 * s0} opacity={0.6} />;
          })}
          <g transform={`translate(540,1500) scale(${1 + plate * 0.05}) translate(-540,-1500)`}>
            {Array.from({ length: 8 }).map((_, i) => {
              const k = (lt * 0.6 + i / 8) % 1;
              return <Smoke key={i} n={i % 2 ? "smokeP" : "smoke0"} x={540 + (i % 2 ? 1 : -1) * (200 + k * 300)} y={1300 - k * 500} s={400 + k * 700} o={(1 - k) * 0.6} rot={i * 45 + lt * 30} />;
            })}
            <SuvRear x={540} y={1720} w={600} brake={0.5 + plate * 0.5} plate="X5" t={t} id="s18r" />
          </g>
          {plate > 0 && (
            <g>
              <circle cx={540} cy={1640} r={260 * plate} fill="url(#rGlowW)" opacity={plate * 0.6} />
              {Array.from({ length: 8 }).map((_, i) => (
                <Sparkle key={i} x={540 + Math.cos(i * 0.8) * lerp(80, 260, 1 - plate)} y={1640 + Math.sin(i * 0.8) * lerp(40, 130, 1 - plate)} s={34 * plate} rot={i * 25} />
              ))}
            </g>
          )}
        </g>
      )}
      {/* piskefart-streger */}
      {whip > 0 && whip < 1 &&
        Array.from({ length: 16 }).map((_, i) => <line key={i} x1={0} y1={200 + i * 110} x2={1080} y2={200 + i * 110 + 10} stroke="#fff" strokeWidth={3} opacity={0.25 * Math.sin(whip * Math.PI)} />)}
    </g>
  );
};
