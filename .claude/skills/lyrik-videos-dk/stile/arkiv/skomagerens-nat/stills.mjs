// node stills.mjs outdir t1 t2 ...   (COMP=Lab for lab, SCALE=0.5)
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
import fs from "fs";
const [out, ...ts] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const id = process.env.COMP || "Timberlands";
const inputProps = process.env.PROPS ? JSON.parse(process.env.PROPS) : {};
const composition = await selectComposition({ serveUrl, id, inputProps });
let n = 0;
for (const t of ts) {
  const frame = Math.min(composition.durationInFrames - 1, Math.round(+t * 30));
  await renderStill({ composition, serveUrl, frame, inputProps, output: `${out}/s_${(+t).toFixed(2).padStart(6, "0")}.png`, scale: +(process.env.SCALE || 0.5) });
  n++;
}
console.log("ok", n, "stills ->", out);
