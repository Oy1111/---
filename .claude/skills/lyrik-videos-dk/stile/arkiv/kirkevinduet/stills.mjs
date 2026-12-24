// node stills.mjs outdir t1 t2 ...   (env COMP=Lab PANEL=drama T0=0 Z=1.15 SCALE=0.5)
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
import fs from "fs";
const [out, ...ts] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const browserExecutable = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const comp = process.env.COMP || "Kaerlighed";
const inputProps = comp === "Lab" ? { panel: process.env.PANEL || "drama", t0: 0, z: +(process.env.Z || 1.15) } : {};
const composition = await selectComposition({ serveUrl, id: comp, browserExecutable, inputProps });
let n = 0;
for (const t of ts) {
  const frame = Math.round(+t * 30);
  const name = `${out}/${process.env.PANEL ? process.env.PANEL + "_" : ""}s_${(+t).toFixed(2).padStart(6, "0")}.png`;
  try {
    await renderStill({ composition, serveUrl, browserExecutable, frame: Math.min(frame, composition.durationInFrames - 1), output: name, scale: +(process.env.SCALE || 0.5), inputProps });
    n++;
  } catch (e) {
    console.error("FEJL ved", t, e.message);
    process.exitCode = 1;
  }
}
console.log("ok", n, "/", ts.length);
