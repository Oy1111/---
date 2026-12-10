// node stills.mjs ud-mappe t1 t2 ... (sekunder) -> JPG'er (540x960) via én bundle. COMP=Lab for testkomposition.
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition, openBrowser } from "@remotion/renderer";
import path from "path";
import fs from "fs";
const [out, ...ts] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const browserExecutable = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), onProgress: () => {} });
const browser = await openBrowser("chrome", { browserExecutable });
const composition = await selectComposition({ serveUrl, id: process.env.COMP || "Smaating", puppeteerInstance: browser });
let n = 0;
for (const t of ts) {
  const frame = Math.min(composition.durationInFrames - 1, Math.round(+t * 30));
  await renderStill({ composition, serveUrl, frame, output: `${out}/s_${(+t).toFixed(2).padStart(6, "0")}.jpg`, imageFormat: "jpeg", jpegQuality: 85, scale: +(process.env.SCALE || 0.5), puppeteerInstance: browser });
  n++;
}
await browser.close({ silent: true });
console.log("ok", n, "/", ts.length);
