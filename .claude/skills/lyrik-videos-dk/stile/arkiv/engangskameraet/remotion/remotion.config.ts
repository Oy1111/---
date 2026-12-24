/**
 * Remotion-konfiguration for TopGunn ft. Benjamin Hav – Nik & Jay (Engangskameraet).
 * Scenen er canvas-kode (fin.js + nj-tekst.js + nj-fotos.js + nikjay-scene.js) der kopieres til public/ af sync.mjs
 * (køres automatisk før `npm run dev` og `npm run render`).
 */
import fs from "fs";
import { Config } from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
// I Claude-containeren findes en færdig headless Chrome; på din egen maskine henter Remotion selv en.
const chrome = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
if (fs.existsSync(chrome)) Config.setBrowserExecutable(chrome);
