import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame, interpolate } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, beatPulse, clamp, easeOut, hitAmt, smooth } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { GlobalDefs } from "./world/Defs";
import { Hero, HeroDefs } from "./world/Hero";
import { Sky, City } from "./world/Sky";
import { Orb, Sun } from "./world/Orb";
import * as P from "./world/Props";
import { LINES, LS, LE, wt } from "./data/timing";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const W = 1080, H = 1920;
const ALL = LINES.flat();

/** stykkevis lineær interpolation over [tid, værdi] */
const pw = (t: number, keys: [number, number][]) => {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    if (t <= keys[i][0]) {
      const [a, va] = keys[i - 1], [b, vb] = keys[i];
      return va + (vb - va) * smooth((t - a) / (b - a || 1));
    }
  }
  return keys[keys.length - 1][1];
};

const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const op = clamp((t - 0.0) / 0.3) * (1 - clamp((t - 0.35 - Math.max(0.3, LS(0) - 0.2)) / 0.3));
  if (op <= 0) return null;
  return null;
};

const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - LS(21) - 0.2;
  if (lt < 0) return null;
  const k = (a: number, d = 0.4) => easeOut((lt - a) / d);
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", top: 1590, width: "100%", textAlign: "center", opacity: k(0, 0.5), transform: `translateY(${(1 - k(0, 0.6)) * 40}px)` }}>
        <div style={{ fontFamily: "Anton", fontSize: 78, color: "#fff8e6", letterSpacing: 26, paddingLeft: 26, textShadow: "0 6px 18px rgba(0,0,0,.9)" }}>BENNY JAMZ</div>
        <div style={{ width: 160 * k(0.3, 0.5), height: 5, background: "#ffd86a", margin: "10px auto 4px" }} />
        <div
          style={{
            fontFamily: "Playfair",
            fontStyle: "italic",
            fontSize: 96,
            backgroundImage: "linear-gradient(180deg,#fffbe6 0%,#ffd86a 55%,#c98b2a 100%)",
            WebkitBackgroundClip: "text",
            color: "transparent",
            filter: "drop-shadow(0 6px 14px rgba(0,0,0,.9))",
            opacity: k(0.4, 0.5),
          }}
        >
          Ny Sejr
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const NySejr: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;

  /* ---------- daggry-forløb ---------- */
  const s4 = wt(4, "sejr");
  const dawn = Math.max(
    pw(t, [
      [0, 0],
      [LS(12) - 0.2, 0],
      [LS(12) + 1.0, 0.22],
      [LS(18), 0.45],
      [LS(19), 0.52],
      [wt(19, "sejr"), 0.72],
      [wt(20, "sejr"), 0.88],
      [wt(21, "sejr"), 1],
    ]),
    // kort "falsk daggry" på "ny sejr" i verset
    0.5 * clamp((t - s4 + 0.1) / 0.25) * clamp((s4 + 1.3 - t) / 0.5),
  );

  /* ---------- kamera ---------- */
  const zoom = pw(t, [
    [0, 1.18],
    [LS(1), 1.08],
    [LS(2), 1.0],
    [LS(4), 1.12],
    [LS(5), 0.98],
    [LS(8), 1.05],
    [LS(12), 1.0],
    [LS(12) + 1.2, 0.86],
    [LS(15), 0.92],
    [LS(19), 0.9],
    [LE(21), 1.02],
  ]);
  const camY = pw(t, [
    [0, -40],
    [LS(1), 0],
    [LS(12), 0],
    [LS(12) + 1.2, 140],
    [LS(19), 120],
    [LE(21), 60],
  ]);
  const camX = Math.sin(t * 0.35) * 18;
  const h = hitAmt(t);
  const bp = beatPulse(t);
  const z = zoom * (1 + bp * 0.008 + h * 0.03);
  const shake = h * 8;
  const crazy = P.win(t, wt(9, "skørt") - 0.1, LE(9), 0.1, 0.3);
  const rot = Math.sin(t * 1.3) * 0.4 + crazy * Math.sin(t * 7) * 3;

  /* horisont: "Høj" = vi stiger op, byen synker */
  const horizon = pw(t, [
    [0, 1330],
    [LS(12), 1330],
    [LS(12) + 1.2, 1640],
    [LS(19), 1560],
    [LE(21), 1480],
  ]);
  const swap = t > wt(5, "by") && t < LS(7) ? 1 : 0;

  /* ---------- månen og dens forvandlinger ---------- */
  const g0 = LS(1), g1 = LE(1);
  const watch = P.win(t, g0 - 0.2, g1 + 0.1, 0.35, 0.4);
  const globe = P.win(t, LS(6) - 0.1, LE(6) + 0.1, 0.35, 0.35);
  const flip = clamp((t - s4 + 0.12) / 0.35) - clamp((t - s4 - 1.2) / 0.35);
  const orbR = 95 + watch * 120 + globe * 40;
  const orbX = 800 - watch * 260 - globe * 60;
  const orbY = 690 - watch * 10;
  const orbFade = 1 - clamp((t - LS(12)) / 1.2) * 1;
  const spin = globe * smooth((t - wt(6, "drejer")) / 0.8);

  /* ---------- sol i finalen ---------- */
  const sunK = pw(t, [
    [LS(19) - 0.5, 0],
    [wt(19, "sejr"), 0.45],
    [wt(20, "sejr"), 0.75],
    [wt(21, "sejr"), 1],
  ]);
  const sunMedal = Math.max(
    clamp((t - wt(19, "sejr")) / 0.4) * clamp((wt(19, "sejr") + 1.6 - t) / 0.4),
    clamp((t - wt(20, "sejr")) / 0.4) * clamp((wt(20, "sejr") + 1.6 - t) / 0.4),
    clamp((t - wt(21, "sejr")) / 0.4),
  );

  /* ---------- helten ---------- */
  let talk = 0;
  for (const w of ALL) {
    const d = t - w.t;
    if (d > -0.03 && d < 0.35) talk = Math.max(talk, Math.sin(clamp((d + 0.03) / 0.1) * Math.PI * 0.5) * Math.exp(-Math.max(0, d - 0.06) * 7));
  }
  talk *= 0.75 + 0.25 * Math.sin(t * 23);
  const blinkPh = (t + 0.7) % 3.4;
  const blink = blinkPh < 0.12 ? Math.sin((blinkPh / 0.12) * Math.PI) : 0;
  const smile = Math.max(0.4, P.win(t, s4 - 0.2, s4 + 1.2) * 0.9, P.win(t, wt(7, "sejr") - 0.2, wt(7, "sejr") + 1) * 0.8, dawn > 0.6 ? (dawn - 0.6) * 2 : 0);
  const look = pw(t, [
    [0, 0],
    [LS(1), 0.6],
    [LE(1), 0],
    [LS(3), -0.4],
    [LS(3) + 0.8, 0.4],
    [LS(4), 0],
    [LS(5), 0.5],
    [LS(6), 0],
    [LS(17), -0.6],
    [LS(18), 0],
  ]);
  const capTip = Math.max(P.win(t, LS(1) - 0.35, LE(1), 0.35, 0.4), P.win(t, LS(21) - 0.3, 56, 0.4, 0.1));
  const wave = Math.max(P.win(t, LS(13), LE(13), 0.35, 0.35), P.win(t, LS(17) + 0.3, LE(18), 0.35, 0.4));
  const heroY = 1000 + Math.sin(t * 1.6) * 3 - bp * 6;
  const rimCold = "#7fa8ff";
  const rimWarm = dawn > 0.4 ? "#ffcf7a" : "#ff8ad0";

  const outroDark = 0;

  return (
    <AbsoluteFill style={{ backgroundColor: "#03050e" }}>
      <Audio src={staticFile("nysejr.mp3")} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <GlobalDefs />
        <HeroDefs />
        <g transform={`translate(${540 + Math.sin(f * 2.3) * shake},${960 + Math.cos(f * 1.7) * shake}) rotate(${rot}) scale(${z}) translate(${-540 + camX},${-960 - camY * 0.15})`}>
          {/* himmel (langsom parallakse) */}
          <Sky d={dawn} t={t} px={camX} py={camY} />
          {sunK > 0 && <Sun t={t} x={540} y={horizon - 180 - sunK * 660 + camY * 0.2} r={150 + sunK * 50} medal={sunMedal} rays={sunK} />}
          {orbFade > 0 && (
            <g opacity={orbFade}>
              <Orb t={t} x={orbX} y={orbY} r={orbR} dawn={dawn} m={{ watch, medal: 0, globe, spin, flip, twoTone: t > wt(1, "to-farvet") ? 1 : 0, shine: t > wt(1, "stål") ? (t - wt(1, "stål")) * 1.4 : 0 }} />
            </g>
          )}
          <P.Plane t={t} />
          <P.Birds t={t} from={wt(20, "dag")} />
          <g transform={`translate(0,${camY * 0.6})`}>
            <City d={dawn} t={t} px={camX * 2} horizon={horizon} swap={swap} />
          </g>
          <P.HeadMath t={t} hx={540} hy={heroY} />
          <P.DiscoBalls t={t} />
          <P.Thermo t={t} />
          <P.ToughGuys t={t} />
          <P.Ladies t={t} />
          <P.Scissors t={t} />
          <P.Tarp t={t} />
          <P.Chimneys t={t} d={dawn} />
          <P.Shirts t={t} />
          <P.GoldRain t={t} />
          <P.Phone t={t} />
          <P.Scale t={t} />
          <P.ZoneRings t={t} front={false} />
          {/* helten */}
          <g transform={`translate(540,${heroY + camY * 0.9}) scale(1.2)`}>
            <Hero s={{ t, talk, blink, look, smile, dawn, breath: Math.sin(t * 1.6), tilt: Math.sin(t * 0.9) * 1.2 + bp * 0.6, capTip, wave }} rimCold={rimCold} rimWarm={rimWarm} />
          </g>
          <P.ZoneRings t={t} front />
          <P.PriceTag t={t} />
          <P.Spotlight t={t} />
          <P.GoldRain t={t} front />
          <P.Polygraph t={t} />
          <P.Confetti t={t} from={wt(19, "sejr")} n={50} />
          <P.Confetti t={t} from={wt(21, "sejr")} n={90} />
        </g>
        <P.LensDrops t={t} />
      </svg>
      {/* varm solopgangs-halation */}
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 70%, rgba(255,190,110,${dawn * 0.08}) 0%, rgba(0,0,0,0) 60%)`, mixBlendMode: "screen" }} />
      {/* frost i hjørnerne på "to grader" */}
      <AbsoluteFill
        style={{
          opacity: P.win(t, wt(2, "grader") - 0.1, LE(2) + 0.4, 0.3, 0.5),
          background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(200,230,255,.55) 100%)",
        }}
      />
      <AbsoluteFill style={{ backgroundColor: "#000", opacity: outroDark }} />
      <IntroTitle t={t} />
      <Lyrics />
      <Outro t={t} />
      <FX />
    </AbsoluteFill>
  );
};

export const _unused = interpolate;
