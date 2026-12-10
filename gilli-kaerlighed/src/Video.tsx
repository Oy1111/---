import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { FPS, clamp, step } from "./lib";
import { bob, weave, shake, drift } from "./fin";
import { FilmFinish } from "./components/FilmFinish";
import { Lyrics } from "./components/Lyrics";
import { Outro } from "./components/Outro";
import { WorldDefs, World } from "./world/World";
import { camAt, syFor } from "./world/camera";
import { OUTRO, wt, ls, LINES } from "./data/timing";

/** nøgleord-tider (punch i kamera-bob) og drop-shake pr. landing [tid, px] (lyrik-videos-dk §4) */
const norm = (w: string) => w.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
const AMP: Record<string, number> = { drama: 6, speed: 8, brødre: 8, set: 3, nok: 4, stumme: 4, magasin: 4, løvehjerte: 6, spist: 14, unge: 4, bror: 3, instagram: 6, ramme: 9, sedler: 4, "na-na-na": 3, sagt: 6, givet: 6, plejede: 8, ligetil: 6, "9-9": 9, sig: 3, til: 3, familie: 8, søvnløs: 6, kesi: 4 };
const KEYS_T: number[] = LINES.flat().filter((w) => w.key).map((w) => w.t);
const KW = LINES.flat().filter((w) => w.key);
const K4 = wt(7, "kærlighed");
const SHK: [number, number][] = [
  ...KW.map((w): [number, number] => [w.t, w.t === K4 ? 13 : (AMP[norm(w.w)] ?? 4)]),
  ...[wt(19, "kesi"), wt(19, "kesi", 1)].map((x): [number, number] => [x, 4]),
  [OUTRO, 12],
];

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
  // kamera: bob × drop-shake × gate-weave × langsom drift (FIN)
  const b = t < OUTRO + 2 ? bob(t, KEYS_T) : { dx: 0, dy: 0, rot: 0, s: 1 };
  const wv = weave(t);
  const sk = shake(t, SHK);
  const dr = drift(t);
  const z = cam.z * b.s * dr.s;
  const SY = syFor(cam.z);
  const sx = b.dx + wv.dx + sk.dx + dr.dx,
    sy = b.dy + wv.dy + sk.dy + dr.dy;
  const rotExtra = ((b.rot + sk.rot) * 180) / Math.PI;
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
        <g transform={`translate(${540 + sx},${SY + sy}) rotate(${cam.rot + rotExtra}) scale(${z}) translate(${-cam.x},${-cam.y})`}>
          <World t={t} view={view} dawn={dawn} intro={intro} />
        </g>
      </svg>
      {/* vignet */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%)" }} />
      {dip > 0 && <AbsoluteFill style={{ backgroundColor: "#000", opacity: dip }} />}
      {flashDawn > 0 && <AbsoluteFill style={{ backgroundColor: "#ffe2a8", opacity: flashDawn, mixBlendMode: "screen" }} />}
      {/* teksten følger kamera-bob/shake/weave, men skubbes ikke */}
      {t < OUTRO + 0.25 && (
        <AbsoluteFill style={{ transform: `translate(${b.dx + wv.dx + sk.dx}px,${b.dy + wv.dy + sk.dy}px)` }}>
          <Lyrics />
        </AbsoluteFill>
      )}
      <Outro t={t} />
      <FilmFinish t={t} />
    </AbsoluteFill>
  );
};
