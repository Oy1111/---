import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, W, H, beatPulse, clamp, easeOut, hitAmt } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { FilmFinish } from "./components/FilmFinish";
import { Outro, IntroTitle } from "./components/Outro";
import { WorldDefs } from "./world/Defs";
import { World } from "./world/World";
import { yachtTransform, onBoat, HatchView, GlassOnTable, PhoneOnTable, Lantern } from "./world/Yacht";
import { TL } from "./data/events";
import { camAt, SY } from "./world/Camera";
import { HITS, SHAKES } from "./data/timing";
import { bob, weave, shake, drift } from "./fin";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const ACC = HITS.filter(([, s]) => s >= 0.5).map(([t]) => t);

export const OfflineVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  // i nærbilleder følger kameraet båden (håndholdt om bord), så telefonen ikke glider ud af billedet
  const lock = (c: ReturnType<typeof camAt>, tt: number) => {
    const w = clamp((c.z - 2.2) / 3);
    const [bx2, by2] = onBoat(tt, c.cx, c.cy);
    return { ...c, cx: c.cx + (bx2 - c.cx) * w, cy: c.cy + (by2 - c.cy) * w };
  };
  const c0 = lock(camAt(t), t), c1 = lock(camAt(t + 1 / FPS), t + 1 / FPS);
  const h = hitAmt(t);
  const zz = c0.z * (1 + beatPulse(t) * 0.006 + h * 0.022);
  // FIN: bob på beats + punch på nøgleord, gate-weave, drop-shake, langsom drift
  const b = bob(t, ACC, 0.8), wv = weave(t, 0.8), sk = shake(t, SHAKES), dr = drift(t);
  const tx = 540 + b.dx + wv.dx + sk.dx + dr.dx * 0.6;
  const ty = SY + b.dy + wv.dy + sk.dy + dr.dy * 0.6;
  const rot = (b.rot + sk.rot) * (180 / Math.PI);
  const sc = b.s * (1 + (dr.s - 1) * 0.5);
  // smear på whip-pans: retning og styrke af kamerabevægelsen i skærm-pixels
  const sdx = (c1.cx - c0.cx) * c0.z, sdy = (c1.cy - c0.cy) * c0.z;
  const zsp = Math.abs(Math.log(c1.z / c0.z)) * 900;
  const sp = Math.hypot(sdx, sdy) + zsp;
  const smear = clamp((sp - 30) / 160) * 12;
  const ang = Math.hypot(sdx, sdy) > zsp ? Math.abs(sdx) / (Math.abs(sdx) + Math.abs(sdy) + 1e-3) : 0.5;
  // dybdeskarphed i nærbilleder: verden sløres, telefon/glas/luge tegnes skarpt ovenpå
  const dof = clamp((c0.z - 4.5) / 4) * 7;
  const bx = smear * ang + dof, by = smear * (1 - ang) + dof;
  // "offline": billedet glitcher og natten bliver mørkere
  const og = t - TL.offline;
  const glitch = og > -0.02 && og < 0.45 ? 1 - og / 0.45 : 0;
  // strømmen går: et kort mørke-dyk, så falder natten til ro lidt mørkere end før
  const cut = og > -0.03 && og < 0.5 ? Math.exp(-Math.max(0, og) * 7) * 0.62 : 0;
  const dim = Math.max(cut, clamp(og / 0.5) * 0.24) * (1 - clamp((t - TL.outro) / 0.5));
  const camT = `translate(${tx},${ty}) rotate(${rot}) scale(${sc * zz}) translate(${-c0.cx},${-c0.cy})`;
  return (
    <AbsoluteFill style={{ backgroundColor: "#02040a" }}>
      <Audio src={staticFile("offline.mp3")} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <WorldDefs />
        <defs>
          <filter id="smear" x="-5%" y="-5%" width="110%" height="110%">
            <feGaussianBlur stdDeviation={`${bx.toFixed(2)} ${by.toFixed(2)}`} />
          </filter>
          <filter id="glitch" x="-5%" y="-5%" width="110%" height="110%">
            <feTurbulence type="fractalNoise" baseFrequency="0.0004 0.045" numOctaves={1} seed={f % 7} result="n" />
            <feDisplacementMap in="SourceGraphic" in2="n" scale={55 * glitch} xChannelSelector="R" yChannelSelector="B" />
          </filter>
        </defs>
        <g filter={glitch > 0.05 ? "url(#glitch)" : undefined}>
          <g filter={bx + by > 0.6 ? "url(#smear)" : undefined}>
            <g transform={camT}>
              <World t={t} frame={f} />
            </g>
          </g>
          {dof > 0.3 && (
            <g transform={camT}>
              <g transform={yachtTransform(t)}>
                <HatchView t={t} />
                <GlassOnTable t={t} />
                <PhoneOnTable t={t} frame={f} />
                {t > 46 && t < 50.5 && <Lantern t={t} />}
              </g>
            </g>
          )}
        </g>
        {dim > 0 && <rect x={0} y={0} width={W} height={H} fill="#01030a" opacity={dim} />}
        {glitch > 0.05 && (
          <g style={{ mixBlendMode: "screen" }} opacity={glitch * 0.5}>
            <rect x={0} y={(f * 397) % H} width={W} height={60} fill="#ff2a4a" opacity={0.35} />
            <rect x={0} y={(f * 613 + 500) % H} width={W} height={24} fill="#2ad8ff" opacity={0.4} />
          </g>
        )}
      </svg>
      <IntroTitle t={t} />
      <AbsoluteFill style={{ transform: `translate(${b.dx * 0.6 + wv.dx + sk.dx * 0.5}px,${b.dy * 0.6 + wv.dy + sk.dy * 0.5}px)` }}>
        <Lyrics />
      </AbsoluteFill>
      <Outro t={t} />
      <FX />
      <FilmFinish t={t} amt={0.7} />
      {clamp(easeOut(0)) > 9 && null}
    </AbsoluteFill>
  );
};
