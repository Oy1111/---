import React from "react";
import { AbsoluteFill, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, beatPulse, clamp, easeOut, hitAmt } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { WorldDefs } from "./world/Defs";
import { World } from "./world/World";
import { camAt, SY } from "./world/Camera";
import { AUDIO_OFF } from "./data/timing";
import { ev, L } from "./world/ev";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const W = 1080, H = 1920;

/** Kunstner + titel nederst de første sekunder (uden for tekstzonen) */
const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const op = clamp((t - 0.1) / 0.4) * (1 - clamp((t - 3.4) / 0.5));
  if (op <= 0) return null;
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 230, opacity: op }}>
      <div style={{ fontFamily: "Anton", fontSize: 58, color: "#f4f1ea", letterSpacing: 18, paddingLeft: 18, textShadow: "0 6px 16px #000" }}>MELLEMFINGAMUZIK</div>
      <div style={{ width: 200 * clamp((t - 0.3) / 0.6), height: 4, background: "#ff9a3c", margin: "10px 0 12px" }} />
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 64, color: "#ffd9a0", textShadow: "0 6px 16px #000" }}>Hælder op</div>
    </AbsoluteFill>
  );
};

/** Afslutning: neonskiltet tænder, kunstnernavnet under det */
const Outro: React.FC<{ t: number }> = ({ t }) => {
  const t0 = ev(L.sej2, "dum") + 0.15;
  const lt = t - t0;
  if (lt < 0) return null;
  const k = easeOut(lt / 0.4);
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 300 }}>
      <AbsoluteFill style={{ background: `linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(5,4,8,${0.85 * k}) 85%)` }} />
      <div style={{ fontFamily: "Anton", fontSize: 70, color: "#f4f1ea", letterSpacing: 22 * k + 6, paddingLeft: 22, opacity: k, textShadow: "0 6px 16px #000" }}>MELLEMFINGAMUZIK</div>
      <div style={{ width: 160 * k, height: 4, background: "#ff9a3c", margin: "12px 0" }} />
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 54, color: "#ffbf73", opacity: k }}>Hælder op</div>
    </AbsoluteFill>
  );
};

export const HaelderOp: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const { cx, cy, z } = camAt(t);
  const h = hitAmt(t);
  const zz = z * (1 + beatPulse(t) * 0.008 + h * 0.03);
  const shake = h * 10;
  const tPeng = ev(L.peng, "peeeeng");
  const rgb = Math.max(0, 1 - Math.abs(t - tPeng) / 0.4) + Math.max(0, 1 - Math.abs(t - ev(L.wahsh, "wahsh")) / 0.35) + Math.max(0, 1 - Math.abs(t - ev(L.snakker, "fuck")) / 0.3);
  return (
    <AbsoluteFill style={{ backgroundColor: "#05060a" }}>
      <Audio
        src={staticFile("song.mp3")}
        trimBefore={Math.round(AUDIO_OFF * FPS)}
        volume={(fr) => interpolate(fr, [0, 4, DURATION - 22, DURATION], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}
      />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <WorldDefs />
        <g transform={`translate(${540 + Math.sin(f * 2.3) * shake},${SY + Math.cos(f * 1.7) * shake}) scale(${zz}) translate(${-cx},${-cy})`}>
          <World t={t} />
        </g>
      </svg>
      {rgb > 0.05 && (
        <AbsoluteFill style={{ boxShadow: `inset ${rgb * 26}px 0 60px rgba(255,30,60,${0.25 * rgb}), inset ${-rgb * 26}px 0 60px rgba(30,220,255,${0.25 * rgb})` }} />
      )}
      <IntroTitle t={t} />
      <Lyrics />
      <Outro t={t} />
      <FX />
    </AbsoluteFill>
  );
};
