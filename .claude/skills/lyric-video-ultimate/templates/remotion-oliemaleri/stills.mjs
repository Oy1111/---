// node stills.mjs ud-mappe t1 t2 ...  (sekunder) -> JPG'er (540x960) via én bundle. COMP=Lab for testscenen.
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition, openBrowser } from "@remotion/renderer";
import path from "path";
import fs from "fs";
const [out, ...ts] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const browserExecutable = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), onProgress: () => {} });
const browser = await openBrowser("chrome", { browserExecutable });
const comp = await selectComposition({ serveUrl, id: process.env.COMP || "Outside", puppeteerInstance: browser });
const scale = +(process.env.SCALE || 0.5);
let n = 0;
for (const t of ts) {
  const t0 = Date.now();
  await renderStill({ composition: comp, serveUrl, frame: Math.round(+t * 30), output: `${out}/s_${(+t).toFixed(2).padStart(6, "0")}.jpg`, imageFormat: "jpeg", jpegQuality: 88, scale, puppeteerInstance: browser });
  n++;
  if (process.env.TIME) console.log(t, Date.now() - t0, "ms");
}
await browser.close({ silent: true });
console.log("ok", n, "/", ts.length);
