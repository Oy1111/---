import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame, interpolate } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, clamp, hitAmt, rnd, smooth } from "./lib";
import { OFF, TOTAL } from "./data/timing";
import { Defs } from "./ab/Defs";
import { Lyrics } from "./Lyrics";
import { SCENES } from "./scenes";
import { Outro } from "./Outro";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Bagel", url: staticFile("Bagel.woff2") });
loadFont({ family: "Yellowtail", url: staticFile("Yellowtail.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });

/** Strik-tekstur + store folder + overspray-korn: mediet er altid til stede. */
const Fabric: React.FC<{ t: number; amt?: number }> = ({ t, amt = 1 }) => {
  const f = Math.floor(t * 12);
  const ox = Math.floor(rnd("gx" + f) * 512);
  const oy = Math.floor(rnd("gy" + f) * 512);
  return (
    <>
      <AbsoluteFill style={{ backgroundImage: `url(${staticFile("ab/fabric.png")})`, backgroundSize: "380px 380px", mixBlendMode: "multiply", opacity: 0.22 * amt }} />
      <AbsoluteFill style={{ backgroundImage: `url(${staticFile("ab/fabric.png")})`, backgroundSize: "380px 380px", backgroundPosition: "2px 1px", mixBlendMode: "screen", opacity: 0.05 * amt }} />
      <AbsoluteFill style={{ backgroundImage: `url(${staticFile("ab/folds.png")})`, backgroundSize: "100% 100%", mixBlendMode: "soft-light", opacity: 0.35 * amt }} />
      <AbsoluteFill style={{ backgroundImage: `url(${staticFile("ab/speck1.png")})`, backgroundSize: "700px 700px", backgroundPosition: `${ox}px ${oy}px`, mixBlendMode: "screen", opacity: 0.06 * amt }} />
    </>
  );
};

const Vignette: React.FC = () => (
  <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 60% at 50% 55%, rgba(0,0,0,0) 55%, rgba(5,3,10,.55) 100%)" }} />
);

/** Mørk sprøjtet zone bag teksten øverst */
const TopShade: React.FC<{ o: number }> = ({ o }) => (
  <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,5,18,.72) 0%, rgba(8,5,18,.45) 22%, rgba(8,5,18,0) 40%)", opacity: o }} />
);

export const EnzymVideo: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const h = hitAmt(t);
  // aktive scener (en scene vises fra sin start til næste scenes overgang er færdig)
  const active = SCENES.map((s, i) => {
    const next = SCENES[i + 1];
    const end = next ? next.from + (next.tin ?? 0) : TOTAL + 1;
    return { s, i, on: t >= s.from - (s.pre ?? 0) && t < end };
  }).filter((x) => x.on);
  const shake = h * 6;
  const sx = (rnd("sx" + frame) - 0.5) * shake;
  const sy = (rnd("sy" + frame) - 0.5) * shake;
  const outroK = clamp((t - (TOTAL - 1.6)) / 0.8);
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0910" }}>
      <Audio
        src={staticFile("enzym.mp3")}
        trimBefore={Math.round(OFF * FPS)}
        volume={(f) => interpolate(f, [(TOTAL - 0.5) * FPS, TOTAL * FPS], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}
      />
      <svg width={0} height={0} style={{ position: "absolute" }}>
        <Defs />
      </svg>
      <AbsoluteFill style={{ transform: `translate(${sx}px,${sy}px)` }}>
        {active.map(({ s, i }) => {
          const lt = t - s.from;
          const C = s.C;
          const tin = s.tin ?? 0;
          // sprøjte-overgang: ny scene afsløres fra dysen
          const k = tin > 0 && i > 0 ? smooth(lt / tin) : 1;
          const mask = k < 1 ? `radial-gradient(circle at ${s.nx ?? 50}% ${s.ny ?? 50}%, #000 ${k * 120 - 12}%, rgba(0,0,0,.4) ${k * 120 - 4}%, transparent ${k * 120 + 6}%)` : undefined;
          return (
            <AbsoluteFill key={s.id} style={{ WebkitMaskImage: mask, maskImage: mask }}>
              <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
                <C t={t} lt={lt} d={s.to - s.from} />
              </svg>
            </AbsoluteFill>
          );
        })}
      </AbsoluteFill>
      <TopShade o={1 - outroK * 0.6} />
      <Lyrics t={t} />
      <Outro t={t} />
      <Fabric t={t} />
      <Vignette />
      {h > 0.02 && <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 45%, rgba(255,190,220,${h * 0.22}), rgba(255,120,180,0) 70%)`, mixBlendMode: "screen" }} />}
    </AbsoluteFill>
  );
};
