import React from "react";
import { AbsoluteFill, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, clamp, easeOut } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { FX } from "./components/FX";
import { Defs } from "./world/Defs";
import { camAt } from "./world/Camera";
import { pal, segAt, T, tempAt } from "./world/Light";
import { Sky, Ground, FarCity, items, segStartZ } from "./world/Scenery";
import { Car } from "./world/Car";
import { castAt, carStateAt } from "./world/Cast";
import { hitAmt } from "./world/Hits";
import { beatPulse, carX, zCar } from "./world/Motion";
import { proj } from "./world/proj";
import { Her } from "./world/People";
import { OUTRO, WT, L } from "./data/timing";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });

export const DURATION = 55 * FPS;
const W = 1080, H = 1920;

const IntroTitle: React.FC<{ t: number }> = ({ t }) => {
  const op = clamp((t - 0.3) / 0.5) * (1 - clamp((t - 4.6) / 0.5));
  if (op <= 0) return null;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 250, opacity: op }}>
      <div style={{ fontFamily: "Anton", fontSize: 128, color: "#fff6e6", letterSpacing: 34, paddingLeft: 34, textShadow: "0 8px 24px rgba(0,0,0,.7)" }}>NIK & JAY</div>
      <div style={{ width: 300 * easeOut((t - 0.6) / 0.7), height: 6, background: "linear-gradient(90deg,#ffd27a,#ff5a1a)", margin: "12px 0 6px" }} />
      <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 150, color: "#ffd8a0", textShadow: "0 0 30px rgba(255,120,40,.7), 0 6px 16px rgba(0,0,0,.6)" }}>Hot</div>
    </AbsoluteFill>
  );
};

const Outro: React.FC<{ t: number }> = ({ t }) => {
  const lt = t - OUTRO;
  if (lt < 0) return null;
  const k = (a: number, d = 0.4) => easeOut((lt - a) / d);
  const rows: [string, string, string][] = [
    ["♥", "LIKE", "hvis den er hot"],
    ["✓", "FØLG", "for mere"],
    ["✎", "SKRIV", "hvor du kører hen i sommer"],
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(14,4,8,${0.93 * k(0.2, 0.7)})` }}>
      <div style={{ position: "absolute", top: 560, width: "100%", textAlign: "center", opacity: k(0.3, 0.5) }}>
        <div style={{ fontFamily: "Anton", fontSize: 110, color: "#fff4e6", letterSpacing: 36, paddingLeft: 36 }}>NIK & JAY</div>
        <div style={{ width: 140, height: 5, background: "#ff6a2a", margin: "16px auto" }} />
        <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 92, color: "#ffb070", textShadow: "0 0 24px rgba(255,90,30,.7)" }}>Hot</div>
      </div>
      {rows.map(([ic, a, b], i) => (
        <div key={i} style={{ position: "absolute", left: 210 - (1 - k(0.8 + i * 0.25)) * 40, top: 960 + i * 120, display: "flex", alignItems: "center", gap: 22, opacity: k(0.8 + i * 0.25) }}>
          <div style={{ width: 58, height: 58, borderRadius: 30, background: i === 0 ? "#ff6a2a" : "#f4f1ea", color: "#140608", fontSize: 32, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900 }}>{ic}</div>
          <div style={{ fontFamily: "Anton", fontSize: 80, color: "#f4f1ea" }}>{a}</div>
          <div style={{ fontFamily: "Playfair", fontStyle: "italic", fontSize: 34, color: "#e8d2c2", marginTop: 14 }}>{b}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const World: React.FC<{ t: number }> = ({ t }) => {
  const f = Math.round(t * FPS);
  const p = pal(t);
  const seg = segAt(t);
  const c0 = camAt(t);
  const h = hitAmt(t);
  const bp = beatPulse(t);
  // whip-pan ved vendingen
  const whipK = Math.max(0, 1 - Math.abs(t - T.whip) / 0.22);
  const cam = { ...c0, f: c0.f * (1 + h * 0.035 + bp * (t > T.hook ? 0.012 : 0.004)), x: c0.x + whipK * 3 * Math.sign(t - T.whip + 0.0001) };
  const shake = h * 7 + (t > T.burn - 0.05 && t < T.go + 0.7 ? 5 : 0);
  const cs = carStateAt(t);
  const cast = castAt(t);
  const zs = segStartZ(seg);
  const all = items(cam, p, seg, t, zs);
  const behind = all.filter((it) => it.z < cs.z + 2.3);
  const front = all.filter((it) => it.z >= cs.z + 2.3);
  const light = { sky: p.carSky, rim: p.rim, amb: p.amb, ambK: p.ambK, night: p.night, paint: p.paint };
  // pigen på fortovet (før hun sætter sig ind)
  let herOut: React.ReactNode = null;
  if (t > L(2) - 1.5 && t < T.inCar) {
    const hx = carX(t) - 1.95, hz = zCar(t) + 0.3;
    const q = proj(cam, hx, 1.56, hz);
    const lean = clamp((t - WT(2, "spørger")) / 0.4) * (1 - clamp((t - WT(2, "cool")) / 0.3));
    herOut = (
      <g transform={`translate(${q.X},${q.Y}) scale(${q.s / 100}) rotate(${lean * 8},0,150)`}>
        <ellipse cx={0} cy={156} rx={22} ry={4} fill="#000" opacity={0.45} />
        <Her id="herOut" t={t} full smile={cast.her.smile} talk={cast.her.talk} wave={clamp((t - (L(2) - 0.4)) / 0.3) * (1 - clamp((t - WT(2, "lift") - 0.3) / 0.3))} rim={p.rim} look={0.8} />
      </g>
    );
  }
  // burnout-røg ved baghjulene
  const smoke = clamp((t - (T.burn - 0.1)) / 0.2) * (1 - clamp((t - (T.go + 1.4)) / 0.8));
  const steam = clamp((t - T.hots[2]) / 0.4);
  const temp = tempAt(t);
  // varmeflimmer (bølge) i bunden når det er hot
  const shimmer = Math.max(clamp((t - WT(10, "hot")) / 0.2) * (1 - clamp((t - L(11)) / 0.3)), clamp((t - T.temp) / 1));
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
      <Defs />
      <defs>
        <filter id="fShimmer">
          <feTurbulence type="fractalNoise" baseFrequency="0.004 0.04" numOctaves="1" seed={f % 30} />
          <feDisplacementMap in="SourceGraphic" scale={14 * shimmer} />
        </filter>
      </defs>
      <g transform={`translate(${Math.sin(f * 2.3) * shake},${Math.cos(f * 1.7) * shake})`} filter={shimmer > 0.05 ? "url(#fShimmer)" : undefined}>
        <Sky cam={cam} p={p} t={t} seg={seg} />
        <FarCity cam={cam} p={p} seg={seg} />
        <Ground cam={cam} p={p} seg={seg} t={t} />
        {behind.map((it, i) => (
          <React.Fragment key={i}>{it.el}</React.Fragment>
        ))}
        {smoke > 0.01 &&
          Array.from({ length: 16 }).map((_, i) => {
            const ph = ((t - T.burn) * 0.8 + i / 16) % 1;
            const side = i % 2 ? 1 : -1;
            const q = proj(cam, cs.x + side * (1.1 + ph * 2.5), 0.3 + ph * 1.6, cs.z - 1.6 - ph * 3);
            return <circle key={i} cx={q.X} cy={q.Y} r={q.s * (0.4 + ph * 1.2)} fill="#e8e4dc" opacity={smoke * 0.45 * (1 - ph)} filter="url(#fBlur8)" />;
          })}
        <Car cam={cam} t={t} s={cs} L={light} cast={cast} volume={clamp((t - T.volume) / 0.2) * (1 - clamp((t - (L(7) + 0.5)) / 0.5)) * (0.6 + bp * 0.4)} dice={clamp((t - T.hook) / 0.5)} temp={temp} steam={steam} herOut={herOut} />
        {front.map((it, i) => (
          <React.Fragment key={`f${i}`}>{it.el}</React.Fragment>
        ))}
        {/* forlygternes lysglimt mod kameraet om natten */}
      </g>
      {/* whip-pan bevægelsessløring */}
      {whipK > 0 && <rect x={0} y={0} width={W} height={H} fill={p.hor} opacity={whipK * 0.6} filter="url(#fBlur20)" />}
    </svg>
  );
};

export const HotVideo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const vol = interpolate(t, [0, 0.4, 53.4, 55], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ backgroundColor: "#05060a" }}>
      <Audio src={staticFile("hot.mp3")} volume={vol} />
      <World t={t} />
      <IntroTitle t={t} />
      <Lyrics />
      <FX />
      <Outro t={t} />
    </AbsoluteFill>
  );
};
