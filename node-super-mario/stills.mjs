// node stills.mjs 1.0 2.5 ... -> out/stills/s_<t>.jpg (+ kontaktark)
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import { execSync } from "child_process";
import fs from "fs";
const times = process.argv.slice(2).map(Number);
const exe = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const serveUrl = await bundle({ entryPoint: "src/index.ts" });
const composition = await selectComposition({ serveUrl, id: "SuperMario", browserExecutable: exe });
fs.mkdirSync("out/stills", { recursive: true });
const files = [];
for (const t of times) {
  const f = `out/stills/s_${t.toFixed(2)}.jpg`;
  await renderStill({ serveUrl, composition, output: f, frame: Math.round(t * 30), imageFormat: "jpeg", browserExecutable: exe, scale: 0.5 });
  files.push(f);
}
const n = files.length, cols = Math.min(6, n);
execSync(`ffmpeg -y -loglevel error ${files.map((f) => `-i ${f}`).join(" ")} -filter_complex "${files.map((_, i) => `[${i}]drawtext=text='${times[i].toFixed(2)}':fontcolor=yellow:fontsize=36:x=10:y=10[v${i}]`).join(";")};${files.map((_, i) => `[v${i}]`).join("")}xstack=inputs=${n}:layout=${files.map((_, i) => `${(i % cols) ? Array.from({ length: i % cols }).map(() => "w0").join("+") : 0}_${Math.floor(i / cols) ? Array.from({ length: Math.floor(i / cols) }).map(() => "h0").join("+") : 0}`).join("|")}:fill=black" out/sheet.jpg`);
console.log("ok");
