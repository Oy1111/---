// ============ UKENDT KUNSTNER · "Uden Dig" · "Solkopien" · cyanotypi-motor ============
// Verden = ét langt arbejdsbord ved et vindue (flat-lay, set lige ovenfra). På bordet ligger ark med lysfølsom belægning
// (grøngul), og hver linje er en SOLKOPI: ting/silhuetter ligger på arket, solen rammer det på nøgleordet, arket bliver blåt
// hvor lyset kom til og forbliver hvidt hvor tingene lå, og et vandskyl gør det dybt preussisk blåt.
// Bordet gentager sig i y (PERIOD) og i tid (TOTAL): kopi n tegnes ved y + n·PERIOD med tiden t − n·TOTAL -> automatisk loop.
// Pr. frame:
//  (1) lag i kamera-rum: papir (pC), maske (mC: R = blokeret/hvidt, G = belægning, B = tekst), tilstand (xC 1/4: R eksponering,
//      G vasket, B vådt), skygge (shC 1/2), lys (kC 1/4), ting i farver (objC)
//  (2) cyanotypi-pass pr. pixel: træ / papirkorn / penselstrøg i verdenskoordinater, grøngul -> gråblå -> preussisk blå,
//      vandglans, skygger og sollys
//  (3) bloom -> tekst-småord -> outro -> note -> vandmærke
const W = 1080, H = 1920, FPS = 30;
const QS = new URLSearchParams(location.search);
const SCALE = +(QS.get('scale') || 1);
const RW = Math.round(W * SCALE), RH = Math.round(H * SCALE);
const cv = document.getElementById('c'); cv.width = RW; cv.height = RH;
const ctx = cv.getContext('2d');
function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
const RO = { willReadFrequently: true };
const pC = mk(RW, RH), pctx = pC.getContext('2d', RO);       // papir: farvetone, alpha = ark
const mC = mk(RW, RH), mctx = mC.getContext('2d', RO);       // maske: R blokeret (hvid i print), G belægning, B tekst-bogstav
const objC = mk(RW, RH), objctx = objC.getContext('2d', RO); // ting i farver (ligger på arkene, løftes af)
const HW = Math.ceil(RW / 2), HH = Math.ceil(RH / 2);
const shC = mk(HW, HH), shctx = shC.getContext('2d');        // skygge-multiplikator (hvid = ingen skygge)
const QW = Math.ceil(RW / 4), QH = Math.ceil(RH / 4);
const xC = mk(QW, QH), xctx = xC.getContext('2d');           // tilstand: R eksponeret, G vasket, B vådt
const kC = mk(QW, QH), kctx = kC.getContext('2d');           // lys (128 = 1,0)
const xF = mk(RW, RH), xfctx = xF.getContext('2d', RO);      // opskaleret tilstand
const kF = mk(RW, RH), kfctx = kF.getContext('2d', RO);      // opskaleret lys
const sF = mk(RW, RH), sfctx = sF.getContext('2d', RO);      // opskaleret skygge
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

// ---------- palet ----------
const P = {
  wood: '#2a1d14', woodD: '#160f0a', woodL: '#4a3322',
  coat: '#b6bc6c', coatD: '#9fa44a',          // ueksponeret belægning (coverets grøn)
  expo: '#3d5870',                             // eksponeret, ikke vasket (gråblå/bronze)
  prus: '#10306a', deep: '#0a1e48',            // preussisk blå efter skyl
  paper: '#f2eee3', paperW: '#f7f4ec', kraft: '#d9c6a4',
  sun: '#ffd58a', sunW: '#fff1cf',
  ink: '#16120e', rose: '#9e2a3a', roseD: '#5e1422', leaf: '#5a6b3a', brass: '#c9a24a', silver: '#c8ccd2', glass: '#bfe0f0',
  green: '#5fcf3a', greenD: '#2f7a20', floppy: '#b9bcc0', floppyD: '#8d9095'
};
const RGB = {}; for (const k in P) RGB[k] = hexRGB(P[k]);

// ---------- kamera: {x, y, z, r} (r = rotation) ----------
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
