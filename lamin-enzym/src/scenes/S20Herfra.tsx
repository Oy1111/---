import React from "react";
import { SceneProps } from "./types";
import { Cloud, Smoke, Sparkle } from "../ab/parts";
import { PrintArt } from "../ab/PrintArt";
import { HoodieBack, PRINT } from "../ab/Hoodie";
import { at, ap, clamp, easeIn, easeInOut, easeOut, lerp, pulse, rnd } from "../lib";

/** Instrumentbræt set fra førersædet: to urskiver, startknap, rattet nederst, vejen gennem forruden. */
const Dash: React.FC<{ t: number; on: number; sweep: number }> = ({ t, on, sweep }) => (
  <g>
    <rect width={1080} height={1920} fill="#07050c" />
    {/* forrude */}
    <path d="M -100,380 L 1180,380 L 1180,1180 L -100,1180 Z" fill="#140c30" />
    <polygon points="520,860 560,860 1100,1180 -20,1180" fill="#1a1230" />
    <g opacity={on}>
      <polygon points="520,860 560,860 1000,1180 80,1180" fill="#fff6e6" opacity={0.22} filter="url(#b14)" />
      <line x1={540} y1={880} x2={540} y2={1180} stroke="#fff" strokeWidth={8} strokeDasharray="40 50" opacity={0.6} />
    </g>
    <Cloud n="cloudW" x={150} y={900} w={700} o={0.7} />
    <Cloud n="cloudW" x={950} y={910} w={700} o={0.7} flip />
    {/* instrumentbræt */}
    <path d="M -100,1120 C 200,1060 880,1060 1180,1120 L 1180,2000 L -100,2000 Z" fill="#100c18" />
    <path d="M -100,1120 C 200,1060 880,1060 1180,1120" stroke="#ff8fc8" strokeWidth={5} fill="none" opacity={0.4 + on * 0.5} />
    {[330, 750].map((gx, gi) => (
      <g key={gx} transform={`translate(${gx},1420)`}>
        <circle r={190} fill="url(#rGlowV)" opacity={0.2 + on * 0.6} />
        <circle r={160} fill="#0a0812" stroke={gi ? "#7cc4ff" : "#ff6fae"} strokeWidth={8} opacity={0.4 + on * 0.6} />
        {Array.from({ length: 11 }).map((_, i) => {
          const a = -225 + i * 27;
          const lit = on * (i / 10 <= sweep + 0.05 ? 1 : 0.3);
          return <line key={i} x1={0} y1={-140} x2={0} y2={-116} stroke={gi ? "#9fd0ff" : "#ffb3d1"} strokeWidth={6} opacity={0.2 + lit * 0.8} transform={`rotate(${a + 90})`} />;
        })}
        <line x1={0} y1={0} x2={0} y2={-124} stroke="#fff" strokeWidth={6} strokeLinecap="round" transform={`rotate(${-135 + sweep * 270})`} opacity={0.3 + on * 0.7} />
        <circle r={16} fill="#2a2038" />
        <text y={80} textAnchor="middle" fontFamily="Anton" fontSize={44} fill={gi ? "#9fd0ff" : "#ffb3d1"} opacity={on}>
          {gi ? `${Math.round(sweep * 7)}` : `${Math.round(sweep * 260)}`}
        </text>
      </g>
    ))}
    {/* startknap */}
    <g transform="translate(540,1300)">
      <circle r={62} fill="#1a1424" stroke="#c8bcd8" strokeWidth={4} />
      <circle r={62} fill="url(#rGlowP)" opacity={on} />
      <text y={-4} textAnchor="middle" fontFamily="Anton" fontSize={24} fill="#fff" opacity={0.6 + on * 0.4}>ENGINE</text>
      <text y={24} textAnchor="middle" fontFamily="Anton" fontSize={24} fill="#fff" opacity={0.6 + on * 0.4}>START</text>
    </g>
    {/* rattet */}
    <path d="M 40,2000 C 60,1660 320,1560 540,1560 C 760,1560 1020,1660 1040,2000" stroke="#1e1828" strokeWidth={90} fill="none" />
    <path d="M 40,2000 C 60,1660 320,1560 540,1560 C 760,1560 1020,1660 1040,2000" stroke="#ff8fc8" strokeWidth={4} fill="none" opacity={0.4} transform="translate(0,-44)" />
    <circle cx={540} cy={1900} r={150} fill="#141018" stroke="#2a2038" strokeWidth={10} />
    {on > 0 && Array.from({ length: 6 }).map((_, i) => <Sparkle key={i} x={540 + Math.cos(i * 1.05 + t) * 110} y={1300 + Math.sin(i * 1.05 + t) * 110} s={18 * on} rot={i * 30} o={0.8} />)}
  </g>
);

/** 20 · HERFRA + OUTRO – "Tænder, bare let herfra": TÆNDER = instrumenterne vågner; bilen kører ind i skyerne; HERFRA = kameraet trækker ud: hele billedet er trykket på ryggen af hendes trøje. */
export const S20Herfra: React.FC<SceneProps> = ({ t }) => {
  const tT = at("tænder,", 20);
  const tHf = at("herfra", 20);
  const on = ap(t, tT - 0.05, 0.2);
  const sweep = clamp((t - tT) / 0.35) - clamp((t - tT - 0.35) / 0.4) * 0.75;
  const tB = tT + 0.65; // klip til bilen udefra
  const out = easeOut(clamp((t - tB) / 0.25));
  const drive = easeIn(clamp((t - tB) / (tHf - tB + 0.1)));
  const carY = lerp(1800, 1230, drive);
  const carW = lerp(520, 40, drive);
  const pull = easeInOut(clamp((t - tHf + 0.05) / 0.85));
  // trykket fylder skærmen ved pull=0
  const S0 = 1080 / PRINT.w;
  const S1 = 1.0;
  const sc = lerp(S0, S1, pull);
  const hx = 540;
  const hy0 = -PRINT.y * S0;
  const hy = lerp(hy0, 870, pull);
  const flash = pulse(t, tHf, 0.4);
  const art = (
    <PrintArt t={t} id="s20p" glow={flash} titleO={pull} sub="Lamin" carY={carY} carW={carW} carO={1 - clamp((drive - 0.85) / 0.15)} brake={0.6} />
  );
  return (
    <g>
      {out < 1 && <Dash t={t} on={on} sweep={Math.max(0, sweep)} />}
      {out > 0 && (
        <g opacity={out}>
          <rect width={1080} height={1920} fill="#0b0910" />
          {pull < 0.02 ? (
            <g>
              {art}
              {/* skyer foran som bilen forsvinder ind i */}
              <Cloud n="cloudW" x={300} y={1330} w={800} o={0.5 + drive * 0.5} />
              <Cloud n="cloudW" x={800} y={1340} w={800} o={0.5 + drive * 0.5} flip />
            </g>
          ) : (
            <g>
              {/* værelset bag hende */}
              <g opacity={pull}>
                <rect width={1080} height={1920} fill="#1d1040" />
                <ellipse cx={540} cy={700} rx={620} ry={520} fill="url(#rGlowP)" opacity={0.55} />
                {Array.from({ length: 26 }).map((_, i) => (
                  <circle key={i} cx={rnd("ob" + i) * 1200 - 60} cy={rnd("oy" + i) * 1500} r={24 + rnd("or" + i) * 60} fill={["#ff8fc8", "#ffcf8a", "#7cc4ff", "#c58cff"][i % 4]} opacity={0.2} filter="url(#b8)" />
                ))}
              </g>
              <HoodieBack x={hx} y={hy} s={sc} id="s20h" t={t} glow={flash}>
                {art}
                <Cloud n="cloudW" x={300} y={1330} w={800} />
                <Cloud n="cloudW" x={800} y={1340} w={800} flip />
              </HoodieBack>
            </g>
          )}
          {t > tHf - 0.1 &&
            Array.from({ length: 10 }).map((_, i) => {
              const k = clamp((t - tHf + 0.1) / 0.9);
              return <Sparkle key={i} x={540 + Math.cos(i * 0.63) * (80 + 500 * k)} y={1000 + Math.sin(i * 0.63) * (60 + 520 * k)} s={36 * (1 - k)} o={1.2 * (1 - k)} rot={i * 20} />;
            })}
          {drive > 0.5 && pull < 0.5 && <Smoke n="smoke0" x={540} y={1250} s={400 + drive * 300} o={(drive - 0.5) * 0.8 * (1 - pull * 2)} />}
        </g>
      )}
    </g>
  );
};
