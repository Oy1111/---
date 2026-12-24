// ============ NDOTZ · "Embrace It" · "Blik-jackpotten" · blik-motor ============
// Hele videoen er én litograferet blik-spillemaskine på et tivoli. Kabinettet står fast (marquee med sangteksten
// som blikplader, der vipper op på ordet, en hjul-rude og et håndtag). Hver 2. takt trækkes håndtaget, og hjulet snurrer
// (lodret, på en tromle, med bevægelses-uskarphed og et lille tilbagefjedr) til et nyt optræks-bliklegetøj, der går i gang
// på sine nøgleord. Hjulet er periodisk (12 paneler): sidste spin lander i åbningens jackpot-plakat -> loop.
// Pr. frame: (1) hjul-lag (farve/højde/materiale/skygge) -> blik-pass i ruden med tromle-warp og uskarphed
//            (2) kabinet-lag + marquee-plader -> blik-pass udenfor ruden  (3) glasrefleks, bloom, småord, outro, note, vandmærke
const W = 1080, H = 1920, FPS = 30;
const QS = new URLSearchParams(location.search);
const SCALE = +(QS.get('scale') || 1);
const RW = Math.round(W * SCALE), RH = Math.round(H * SCALE);
const cv = document.getElementById('c'); cv.width = RW; cv.height = RH;
const ctx = cv.getContext('2d');
function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
const RO = { willReadFrequently: true };
const HW = Math.ceil(RW / 2), HH = Math.ceil(RH / 2);
const colC = mk(RW, RH), colx = colC.getContext('2d', RO);   // lak-farve (alpha = blik)
const matC = mk(RW, RH), matx = matC.getContext('2d', RO);   // R metal (blankt stål), G glans, B lys (pærer)
const hC = mk(HW, HH), hx = hC.getContext('2d');              // højde (præg) 1/2
const shC = mk(HW, HH), shx = shC.getContext('2d');           // skygge-multiplikator 1/2
const hF = mk(RW, RH), hfx = hF.getContext('2d', RO);
const sF = mk(RW, RH), sfx = sF.getContext('2d', RO);
const oC = mk(RW, RH), octx = oC.getContext('2d', RO); const oImg = octx.createImageData(RW, RH);

// ---------- matematik ----------
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => k < 0 ? 0 : k > 1 ? 1 : k * k * (3 - 2 * k);
const eio = k => { k = clamp(k); return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const eout = k => 1 - Math.pow(1 - clamp(k), 3);
const ein = k => Math.pow(clamp(k), 3);
const backOut = (k, c1 = 1.70158) => { k = clamp(k); const c3 = c1 + 1; return 1 + c3 * Math.pow(k - 1, 3) + c1 * Math.pow(k - 1, 2); };
const rnd = i => { const s = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return s - Math.floor(s); };
const rr = (i, a, b) => a + (b - a) * rnd(i);
function hash2(x, y) { return rnd(x * 157.1 + y * 311.7); }
const after = (t, t0, d = .3) => clamp((t - t0) / d);
const pmod = (v, m) => ((v % m) + m) % m;
const pulse = (t, t0, d = .5) => { const k = (t - t0) / d; return k < 0 || k > 1 ? 0 : Math.sin(k * Math.PI); };
const win = (t, a, b, fi = .25, fo = .25) => Math.min(after(t, a, fi), 1 - after(t, b - fo, fo));
const TAU = Math.PI * 2;
const per = (t, k) => Math.sin(TAU * k * t / TOTAL);
// dæmpet fjeder (0 -> 1 med overskud), til legetøj der springer
const spring = (k, f = 3, d = 5) => k <= 0 ? 0 : 1 - Math.exp(-d * k) * Math.cos(f * TAU * k);
function hexRGB(hex) { const n = parseInt(hex.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
function hexA(hex, a = 1) { const [r, g, b] = hexRGB(hex); return `rgba(${r},${g},${b},${a})`; }
function mixHex(h1, h2, k) { const a = hexRGB(h1), b = hexRGB(h2); return '#' + a.map((v, i) => Math.round(lerp(v, b[i], clamp(k))).toString(16).padStart(2, '0')).join(''); }

// ---------- palet (klassisk bliklegetøj + sommer fra musikvideoen) ----------
const P = {
  red: '#d7262e', redD: '#8f1419', cream: '#f4e7c5', creamD: '#dcc79a',
  teal: '#1f9e9a', tealD: '#11615f', sun: '#f5b91f', sunD: '#c4850c',
  navy: '#1c2550', navyD: '#0f1430', pink: '#f07ca0', pinkD: '#b94770',
  sky: '#7fc6e4', grass: '#5aa64a', brown: '#8a4b25', black: '#1a1716', white: '#fbf6ea',
  gold: '#e8b33a', steel: '#c9ccd1', orange: '#ee7a2a', purple: '#6a3d8f'
};

// ---------- billeder ----------
const IMG = {};
function loadImg(k, src) { return new Promise(r => { const i = new Image(); i.onload = () => { IMG[k] = i; r(); }; i.onerror = () => { console.error('img fail', src); r(); }; i.src = src; }); }
