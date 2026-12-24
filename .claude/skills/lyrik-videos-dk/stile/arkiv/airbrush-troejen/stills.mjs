// Stills fra én bundle: node stills.mjs UD-MAPPE t1 t2 ... [--scale 0.5] [--id Komposition]
// - t i sekunder (videotid). CHROME=<sti> eller /opt/pw-browsers/... bruges som browser.
// - Stopper med exit 1 og viser fejlen, hvis et frame kaster (fx et ordopslag der ikke findes),
//   så `| tail` aldrig skjuler et crash. Skriver "ok N af M" til sidst.
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition, getCompositions } from "@remotion/renderer";
import path from "path";
import fs from "fs";

const args = process.argv.slice(2);
const flag = (name, def) => {
  const i = args.indexOf(name);
  if (i < 0) return def;
  const v = args[i + 1];
  args.splice(i, 2);
  return v;
};
const scale = +flag("--scale", "0.5");
let id = flag("--id", null);
const [out, ...ts] = args;
if (!out || !ts.length) {
  console.error("brug: node stills.mjs UD-MAPPE t1 t2 ... [--scale 0.5] [--id Komposition]");
  process.exit(2);
}
fs.mkdirSync(out, { recursive: true });
const fallback = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const browserExecutable = process.env.CHROME || (fs.existsSync(fallback) ? fallback : undefined);
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), onProgress: () => {} });
if (!id) id = (await getCompositions(serveUrl, { browserExecutable }))[0].id;
const composition = await selectComposition({ serveUrl, id, browserExecutable });
let n = 0;
for (const t of ts) {
  const frame = Math.min(composition.durationInFrames - 1, Math.round(+t * composition.fps));
  try {
    await renderStill({ composition, serveUrl, browserExecutable, frame, output: `${out}/s_${(+t).toFixed(2).padStart(6, "0")}.jpg`, imageFormat: "jpeg", jpegQuality: 88, scale });
    n++;
  } catch (e) {
    console.error(`FEJL ved t=${t} (frame ${frame}):`, e.message.split("\n")[0]);
    process.exit(1);
  }
}
console.log("ok", n, "af", ts.length);
