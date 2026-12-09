import React from "react";
import { SceneProps } from "./types";
import { Smoke, Sparkle, camT } from "../ab/parts";
import { BigEye } from "../ab/Eye";
import { at, ap, clamp, easeIn, easeInOut, easeOut, kf, lerp, pulse, rnd } from "../lib";

const EW = 300;
const LX = 290;
const RX = 790;
const EY = 1100;
const SKIN: [string, string, string] = ["#2a0f26", "#8a3a62", "#e78aa0"];

/** Galakse i iris: spiralarme af stjerner i pink/blå/hvid, tåger og et lysende centrum. */
const Galaxy: React.FC<{ t: number; k: number; flash: number }> = ({ t, k, flash }) => {
  const rot = t * 18;
  return (
    <g>
      <rect width={1080} height={1920} fill="#07030f" />
      <circle cx={540} cy={1060} r={900} fill="url(#rGlowV)" opacity={0.9} />
      <g transform={`translate(540,1060) rotate(${rot}) scale(${0.55 + 0.45 * k})`}>
        <Smoke n="smokeP" x={-160} y={-120} s={900} o={0.45} rot={20} />
        <Smoke n="smokeB" x={180} y={140} s={900} o={0.4} rot={200} />
        <Smoke n="smokeV" x={0} y={0} s={1100} o={0.5} rot={90} />
        {[0, 1, 2].map((a) => {
          const pts = Array.from({ length: 40 }).map((_, i) => {
            const r = 30 + i * 17;
            const th = (a * Math.PI * 2) / 3 + r * 0.0105;
            return `${(Math.cos(th) * r).toFixed(1)},${(Math.sin(th) * r * 0.82).toFixed(1)}`;
          });
          return <polyline key={"arm" + a} points={pts.join(" ")} stroke={a === 1 ? "#7cc4ff" : "#ff7ab8"} strokeWidth={90} fill="none" opacity={0.28} filter="url(#b24)" strokeLinecap="round" />;
        })}
        {[0, 1, 2].map((a) =>
          Array.from({ length: 110 }).map((_, i) => {
            const r = 30 + i * 6.2;
            const th = (a * Math.PI * 2) / 3 + r * 0.0105 + (rnd(`g${a}${i}`) - 0.5) * 0.5;
            const jx = (rnd(`gx${a}${i}`) - 0.5) * (14 + r * 0.08);
            const jy = (rnd(`gy${a}${i}`) - 0.5) * (14 + r * 0.08);
            const c = i % 5 === 0 ? "#7cc4ff" : i % 3 === 0 ? "#ff8fc8" : "#fff4fa";
            const sz = 2.2 + rnd(`gs${a}${i}`) * 5 * (1 - i / 150);
            return <circle key={`${a}-${i}`} cx={Math.cos(th) * r + jx} cy={Math.sin(th) * r * 0.82 + jy} r={sz} fill={c} opacity={0.55 + 0.45 * Math.sin(t * 4 + i)} />;
          }),
        )}
        <circle cx={0} cy={0} r={150 + flash * 120} fill="url(#rGlowW)" opacity={0.95} />
        <circle cx={0} cy={0} r={34} fill="#fff" />
      </g>
      {Array.from({ length: 14 }).map((_, i) => (
        <Sparkle key={i} x={rnd("gsx" + i) * 1080} y={500 + rnd("gsy" + i) * 1300} s={16 + rnd("gss" + i) * 30} o={0.4 + 0.6 * Math.abs(Math.sin(t * 2.4 + i))} rot={i * 20} />
      ))}
    </g>
  );
};

/** 6 · ØJNENE – "Yeah / Lad mig kig' dybt ind i din' øjn'": hendes øjne åbner på YEAH; DYBT = zoom gennem iris ind i en galakse. */
export const S06Oejnene: React.FC<SceneProps> = ({ t, lt }) => {
  const tY = at("yeah", 6);
  const tD = at("dybt", 6);
  const tO = at("øjn'", 6);
  const tK = at("kig'", 6);
  const open = lt < 0.05 ? 0.05 : lerp(0.05, 1, easeOut((t - tY + 0.1) / 0.45));
  const blink = t > tK - 0.05 && t < tK + 0.13 ? 1 - Math.abs((t - tK - 0.04) / 0.09) : 0;
  const o = Math.max(0.03, open * (1 - clamp(blink)));
  const look = kf(t, [[tY, -0.25], [tY + 0.8, 0.2], [tK, 0.0]], easeInOut);
  // dyk ind i venstre iris
  const s = EW / 600;
  const ix = LX + look * 60 * s;
  const iy = EY - 8 * s;
  const dv = easeIn(clamp((t - tD + 0.12) / 0.5));
  const z = kf(t, [[tY - 0.2, 1.36], [tD - 0.15, 1.26]]) * (1 + dv * 18);
  const cx = lerp(540, ix, easeInOut(clamp((t - tD + 0.4) / 0.5)));
  const cy = lerp(1150, iy, easeInOut(clamp((t - tD + 0.4) / 0.5)));
  const gal = easeOut(clamp((t - tD - 0.18) / 0.3));
  const flash = pulse(t, tO, 0.4);
  return (
    <g>
      <defs>
        <radialGradient id="s6face" cx="0.5" cy="0.55" r="0.75">
          <stop offset="0" stopColor="#c86a8a" />
          <stop offset="0.5" stopColor="#7a2e5a" />
          <stop offset="1" stopColor="#1e0a1e" />
        </radialGradient>
        <linearGradient id="s6nose" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#ffc0cc" stopOpacity="0" />
          <stop offset="0.5" stopColor="#ffc0cc" stopOpacity="0.55" />
          <stop offset="1" stopColor="#ffc0cc" stopOpacity="0" />
        </linearGradient>
      </defs>
      {gal < 1 && (
        <g transform={camT(cx, cy, z, 1)}>
          <rect x={-400} y={-400} width={1880} height={2720} fill="#1e0a1e" />
          <ellipse cx={540} cy={1250} rx={1000} ry={1150} fill="url(#s6face)" />
          {/* næseryg, næsetip og kindglød */}
          <rect x={505} y={1080} width={70} height={380} fill="url(#s6nose)" filter="url(#b8)" opacity={0.8} />
          <path d="M 470,1150 C 470,1300 450,1420 430,1500" stroke="#3a1230" strokeWidth={14} fill="none" opacity={0.35} filter="url(#b14)" />
          <ellipse cx={540} cy={1540} rx={120} ry={80} fill="#d87a96" opacity={0.6} filter="url(#b14)" />
          <ellipse cx={555} cy={1515} rx={40} ry={22} fill="#ffd0dc" opacity={0.55} filter="url(#b4)" />
          <ellipse cx={540} cy={1610} rx={150} ry={40} fill="#2a0a20" opacity={0.22} filter="url(#b14)" />
          <ellipse cx={200} cy={1440} rx={210} ry={100} fill="#ff7aa8" opacity={0.32} filter="url(#b24)" />
          <ellipse cx={880} cy={1440} rx={210} ry={100} fill="#ff7aa8" opacity={0.32} filter="url(#b24)" />
          {/* panden: hår i toppen med midterskilning */}
          <path d="M -200,-100 L 1280,-100 L 1280,700 C 1100,640 900,560 560,600 C 600,560 560,520 540,500 C 520,520 480,560 520,600 C 180,560 -20,640 -200,700 Z" fill="#120616" />
          <path d="M 540,520 C 400,540 180,600 -40,700" stroke="#b06ad0" strokeWidth={6} fill="none" opacity={0.45} filter="url(#b2)" />
          <path d="M 540,520 C 680,540 900,600 1120,700" stroke="#ff8fc8" strokeWidth={6} fill="none" opacity={0.45} filter="url(#b2)" />
          <rect x={-200} y={1800} width={1480} height={500} fill="#1e0a1e" opacity={0.6} filter="url(#b40)" />
          <BigEye x={LX} y={EY} w={EW} open={o} id="s6l" t={t} skin={SKIN} iris={["#c070e8", "#2a0a46"]} lashes="long" look={look} noSkin />
          <g transform={`translate(${2 * RX},0) scale(-1,1)`}>
            <BigEye x={RX} y={EY} w={EW} open={o} id="s6r" t={t} skin={SKIN} iris={["#c070e8", "#2a0a46"]} lashes="long" look={-look} noSkin />
          </g>
        </g>
      )}
      {gal > 0 && (
        <g opacity={gal}>
          <Galaxy t={t} k={clamp((t - tD) / 1.0)} flash={flash} />
        </g>
      )}
      {/* YEAH: glimt i begge øjne */}
      {ap(t, tY, 0.1) > 0 && t < tY + 0.7 && (
        <>
          <Sparkle x={LX - 50} y={EY - 60} s={70 * (1 - clamp((t - tY) / 0.7))} o={1} rot={(t - tY) * 90} />
          <Sparkle x={RX + 40} y={EY - 60} s={70 * (1 - clamp((t - tY) / 0.7))} o={1} rot={-(t - tY) * 90} />
        </>
      )}
      <rect width={1080} height={1920} fill="#fff" opacity={pulse(t, tD + 0.2, 0.25) * 0.5} />
    </g>
  );
};
