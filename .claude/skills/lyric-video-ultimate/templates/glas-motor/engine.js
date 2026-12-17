// ============ POP SMOKE · "Rosevinduet" · glas-motor ============
// Verden = ét uendeligt katedralvindue af blyindfattet farveglas, der gentager sig lodret (PERIOD) OG i tid (TOTAL):
// rosevindue -> to spidsbuede lancetter med medaljoner -> næste rosevindue. Kameraet stiger én PERIOD op på TOTAL s,
// så sidste frame = første frame (loop). Hver frame:
//  (1) scenen tegner FLADE GLASFARVER (design), flag (helt stykke / tekst), styring (baglys, tænd, frost) og grisaille
//  (2) glas-pass pr. pixel: Voronoi-snit i verdenskoordinater + formkanter = BLY, glas-tekstur pr. stykke, baglys,
//      stykker der tændes ét ad gangen, frost der kryber hen over stykkerne
//  (3) grisaille (malede detaljer) -> bloom/spild på stenen -> støv i luften -> tekst er glas-bogstaver i (1)
const W = 1080, H = 1920, FPS = 30;
const QS = new URLSearchParams(location.search);
const SCALE = +(QS.get('scale') || 1);
const RW = Math.round(W * SCALE), RH = Math.round(H * SCALE);
const cv = document.getElementById('c'); cv.width = RW; cv.height = RH;
const ctx = cv.getContext('2d');
function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
const dC = mk(RW, RH), dctx = dC.getContext('2d', { willReadFrequently: true });   // design: glasfarver (alpha = glas)
const fC = mk(RW, RH), fctx = fC.getContext('2d', { willReadFrequently: true });   // flag: R = helt stykke (intet snit), G = tekst
const gC = mk(RW, RH), grctx = gC.getContext('2d');                                // grisaille (mørk maling på glasset)
const CW = Math.ceil(RW / 4), CH = Math.ceil(RH / 4);
const kC = mk(CW, CH), kctx = kC.getContext('2d', { willReadFrequently: true });   // styring: R baglys, G tændt, B frost
const oC = mk(RW, RH), octx = oC.getContext('2d'); const oImg = octx.createImageData(RW, RH);

// ---------- matematik ----------
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => k < 0 ? 0 : k > 1 ? 1 : k * k * (3 - 2 * k);
const eio = k => { k = clamp(k); return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const eout = k => 1 - Math.pow(1 - clamp(k), 3);
const ein = k => Math.pow(clamp(k), 3);
const backOut = k => { k = clamp(k); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(k - 1, 3) + c1 * Math.pow(k - 1, 2); };
const rnd = i => { const s = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return s - Math.floor(s); };
const rr = (i, a, b) => a + (b - a) * rnd(i);
function hash2(x, y) { return rnd(x * 157.1 + y * 311.7); }
const after = (t, t0, d = .3) => clamp((t - t0) / d);
const pmod = (v, m) => ((v % m) + m) % m;
const pulse = (t, t0, d = .5) => { const k = (t - t0) / d; return k < 0 || k > 1 ? 0 : Math.sin(k * Math.PI); };
const win = (t, a, b, fi = .25, fo = .25) => Math.min(after(t, a, fi), 1 - after(t, b - fo, fo));
const TAU = Math.PI * 2;
const per = (t, k) => Math.sin(TAU * k * t / TOTAL); // periodisk i TOTAL (alt der ses ved loop-punktet)
function hexRGB(hex) { const n = parseInt(hex.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
function hexA(hex, a = 1) { const [r, g, b] = hexRGB(hex); return `rgba(${r},${g},${b},${a})`; }
function mixHex(h1, h2, k) { const a = hexRGB(h1), b = hexRGB(h2); return '#' + a.map((v, i) => Math.round(lerp(v, b[i], clamp(k))).toString(16).padStart(2, '0')).join(''); }

// ---------- palet: coverets violet nat + juvel-glas ----------
const P = {
  stone: '#221d2c', stoneD: '#120f18', mortar: '#0d0b12', lead: '#0e0c11',
  violet: '#6a2fb8', violetD: '#3a1d6b', plum: '#4b2386', cobalt: '#1d3f9e', blue: '#2f63c4', sky: '#5d9be0', night: '#152a6b',
  ruby: '#b8142f', rubyD: '#7a0c22', gold: '#e8a623', amber: '#f2c14e', pale: '#f3eee0', pearl: '#e7e2f3', white: '#fbf8ff',
  ice: '#cfe6ff', green: '#2f8a57', greenD: '#1d5a3a', skin: '#7a4a30', skinL: '#a06a45', hair: '#1c1420', smoke: '#8f86a8',
  orange: '#e8742a', silver: '#b9c3d6', black: '#0b0a0d', jersey: '#5a2da0', jerseyG: '#f0b323'
};

// ---------- kamera: {x, y, z, r} ----------
function camM(cam) {
  const z = cam.z * SCALE, co = Math.cos(cam.r || 0), si = Math.sin(cam.r || 0);
  const a = z * co, b = -z * si, c = z * si, d = z * co;
  return [a, b, c, d, RW / 2 - (a * cam.x + c * cam.y), RH / 2 - (b * cam.x + d * cam.y)];
}
function camMq(cam, q) { // til lærreder i 1/q opløsning
  const z = cam.z * SCALE / q, co = Math.cos(cam.r || 0), si = Math.sin(cam.r || 0);
  const a = z * co, b = -z * si, c = z * si, d = z * co;
  return [a, b, c, d, RW / q / 2 - (a * cam.x + c * cam.y), RH / q / 2 - (b * cam.x + d * cam.y)];
}
function camT(c, cam, q = 1) { const m = q === 1 ? camM(cam) : camMq(cam, q); c.setTransform(m[0], m[1], m[2], m[3], m[4], m[5]); }
const scrT = (c, q = 1) => c.setTransform(SCALE / q, 0, 0, SCALE / q, 0, 0);
function w2s(cam, x, y) { const m = camM(cam); return [(m[0] * x + m[2] * y + m[4]) / SCALE, (m[1] * x + m[3] * y + m[5]) / SCALE]; }
function s2w(cam, sx, sy) {
  const dx = (sx - W / 2) / cam.z, dy = (sy - H / 2) / cam.z, co = Math.cos(cam.r || 0), si = Math.sin(cam.r || 0);
  return [cam.x + co * dx - si * dy, cam.y + si * dx + co * dy];
}

// ---------- billeder ----------
const IMG = {};
function loadImg(k, src) { return new Promise(r => { const i = new Image(); i.onload = () => { IMG[k] = i; r(); }; i.onerror = () => { console.error('img fail', src); r(); }; i.src = src; }); }
