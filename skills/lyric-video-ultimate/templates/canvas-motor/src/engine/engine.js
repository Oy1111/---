// Canvas-motor: ÉN renderAt(ctx, t) bruges af dev.html (hurtige stills via scripts/render.mjs)
// og af Remotion (src/Composition.tsx). Byg verden i init() (store canvas én gang), tegn pr. frame i renderAt().
import { W, H, PAL, lin, mix, ease } from "./lib.js";
import { loadAll } from "./assets.js";
import { drawLine } from "./captions.js";
import { LINES, SONG_OFFSET, TOTAL } from "./timeline.js";
export { TOTAL, SONG_OFFSET };

const S = {};
// ord-opslag pr. linje (aldrig "n-te forekomst"): at(linje, "ord") eller at(linje, indeks)
export function at(li, k) {
  const l = LINES[li];
  if (typeof k === "number") return l.words[k].t;
  const i = l.words.findIndex((w) => w.w.toLowerCase().replace(/[^a-zæøåé'-]/g, "").startsWith(k.toLowerCase()));
  if (i < 0) throw new Error(`ord "${k}" ikke i linje ${li}`);
  return l.words[i].t;
}
const LS = (li) => LINES[li].from;

export async function init(url) {
  S.imgs = await loadAll(url);
  // S.world = buildWorld(S.imgs);   // tegn den store verden ÉN gang (fx 1000x2150 i RES 2-3)
}

// ---------- kamera: nøgle-spor [[t, {x,y,z,r,lin}], …]; z interpoleres logaritmisk ----------
function applyCam(ctx, c) { ctx.translate(W / 2, H / 2); ctx.rotate(c.r || 0); ctx.scale(c.z, c.z); ctx.translate(-c.x, -c.y); }
export function track(t, keys) {
  if (t <= keys[0][0]) return { ...keys[0][1] };
  for (let i = 0; i < keys.length - 1; i++) {
    const [t0, a] = keys[i], [t1, b] = keys[i + 1];
    if (t <= t1) {
      const k = b.lin ? lin(t, t0, t1) : ease(lin(t, t0, t1)); // lin: 1 = langsom drift mens linjen synges
      return { x: mix(a.x, b.x, k), y: mix(a.y, b.y, k), z: Math.exp(mix(Math.log(a.z), Math.log(b.z), k)), r: mix(a.r || 0, b.r || 0, k) };
    }
  }
  return { ...keys[keys.length - 1][1] };
}
// Mønster: hver linje = én "station". Hurtig ease ind (0,3–0,45 s) ved linjestart, lineær drift resten af linjen.
function cam(t) {
  return track(t, [
    [0, { x: 540, y: 960, z: 1.0, r: 0 }],
    [TOTAL, { x: 540, y: 960, z: 1.1, r: 0, lin: 1 }],
  ]);
}

export function renderAt(ctx, t) {
  ctx.save();
  ctx.fillStyle = PAL.desk || "#111"; ctx.fillRect(0, 0, W, H);
  ctx.save(); applyCam(ctx, cam(t));
  // ctx.drawImage(S.world, 0, 0, WW, WH);  // + effekter på ordtider: if (t > at(3, "mål")) …
  ctx.restore();
  ctx.restore();
  for (const l of LINES) if (t > l.from - 0.2 && t < l.to + 0.2) drawLine(ctx, t, l, { mode: "ink", cy: 380 });
}
