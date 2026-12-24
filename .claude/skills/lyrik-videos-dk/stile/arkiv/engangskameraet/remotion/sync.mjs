// Kopierer Engangskamera-scenen og dens filer fra traening/nikjay/ ind i public/, så Remotion Studio kan hente dem med staticFile().
// Kilden er altid traening/nikjay/ (samme filer som nikjay.html bruger) -> ret dér, og kør `npm run sync` (sker også automatisk før dev/render).
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
const here = path.dirname(fileURLToPath(import.meta.url));
const src = path.resolve(here, "..");
const dst = path.join(here, "public");
const files = [
  "fin.js", "nj-tekst.js", "nj-fotos.js", "nikjay-scene.js", "nikjay-lyd.m4a", "assets/nikjay-foto.jpg", "assets/KREDITERING.md",
  "fonts/anton-latin-400-normal.woff2", "fonts/inter-latin-600-normal.woff2", "fonts/inter-latin-800-normal.woff2", "fonts/OFL-inter.txt",
  "fonts/playfair-display-latin-700-italic.woff2", "fonts/playfair-display-latin-400-italic.woff2", "fonts/OFL-anton-playfair.txt",
];
let n = 0;
for (const f of files) {
  const a = path.join(src, f), b = path.join(dst, f);
  if (!fs.existsSync(a)) { console.warn("mangler:", f); continue; }
  fs.mkdirSync(path.dirname(b), { recursive: true });
  if (!fs.existsSync(b) || fs.statSync(a).mtimeMs > fs.statSync(b).mtimeMs || fs.statSync(a).size !== fs.statSync(b).size) { fs.copyFileSync(a, b); n++; }
}
console.log(`sync: ${n} fil(er) opdateret i public/`);
