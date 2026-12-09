import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
const browserExecutable = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
for (const d of process.argv.slice(3)) {
  const composition = await selectComposition({ serveUrl, id: "Lab", browserExecutable, inputProps: { d: +d } });
  await renderStill({ composition, serveUrl, browserExecutable, frame: 0, inputProps: { d: +d }, output: `${process.argv[2]}/lab_${d}.png`, scale: 0.5 });
}
