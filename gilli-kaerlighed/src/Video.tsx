import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, beatPulse, clamp, hitAmt, step } from "./lib";
import { Lyrics } from "./components/Lyrics";
import { Outro } from "./components/Outro";
import { WorldDefs, World } from "./world/World";
import { camAt, syFor } from "./world/camera";
import { OUTRO, wt, ls } from "./data/timing";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalicBold.woff2"), style: "italic", weight: "700" });
loadFont({ family: "Cinzel", url: staticFile("Cinzel900.woff2"), weight: "900" });

export const DURATION = 55 * FPS;
const W = 1080,
  H = 1920;

export const Video: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const cam = camAt(t);
  const h = hitAmt(t);
  const inHook = t > ls(0) && t < ls(8);
  const z = cam.z * (1 + beatPulse(t) * (inHook ? 0.008 : 0.004) + h * 0.018);
  const shake = h * 6;
  const SY = syFor(cam.z);
  const sx = Math.sin(f * 2.3) * shake,
    sy = Math.cos(f * 1.7) * shake;
  // synligt verdens-udsnit (til culling)
  const m = 260 / z;
  const view = { x0: cam.x - 540 / z - m, x1: cam.x + 540 / z + m, y0: cam.y - SY / z - m, y1: cam.y + (H - SY) / z + m, cx: cam.x, cy: cam.y };
  const dawn = step(t, OUTRO - 0.1, 1.6);
  const intro = 1 - step(t, 0.4, 1.8);
  // sort dip når kameraet dykker ind i løvens gab
  const tSp = wt(3, "spist");
  const dip = t > tSp + 0.15 && t < ls(4) + 0.12 ? clamp(1 - Math.abs(t - (tSp + 0.32)) / 0.2) : 0;
  const flashDawn = t > OUTRO ? Math.exp(-(t - OUTRO) * 2.5) * 0.5 : 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050506" }}>
      <Audio src={staticFile("kaerlighed.mp3")} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <WorldDefs />
        <g transform={`translate(${540 + sx},${SY + sy}) rotate(${cam.rot}) scale(${z}) translate(${-cam.x},${-cam.y})`}>
          <World t={t} view={view} dawn={dawn} intro={intro} />
        </g>
      </svg>
      {/* vignet */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%)" }} />
      {dip > 0 && <AbsoluteFill style={{ backgroundColor: "#000", opacity: dip }} />}
      {flashDawn > 0 && <AbsoluteFill style={{ backgroundColor: "#ffe2a8", opacity: flashDawn, mixBlendMode: "screen" }} />}
      {t < OUTRO && <Lyrics />}
      <Outro t={t} />
    </AbsoluteFill>
  );
};
