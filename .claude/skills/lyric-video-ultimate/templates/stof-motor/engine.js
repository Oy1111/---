// ============ NDOTZ · "Embrace It" (edit v2) · "Voksprintet" · stof-motor ============
// Hele sangen er trykt på afrikansk voksprint-stof (Ankara/wax print). Hver scene er et nyt stykke stof med sit eget
// gentagelses-mønster og et helte-motiv, der står som hvid voks (reserve) og FARVES på sit nøgleord. Scener skifter ved,
// at næste stof kastes ind over det gamle (en bølgende kant med rullet søm og skygge) – altid i pausen mellem nøgleord.
// Pr. frame: (1) hvert synligt stof tegnes fladt i to lag: farve (dye) og kontur-tryk (key) i stofkoordinater
//            (2) stof-pass pr. pixel: folder fra vinden (højdefelt), forskudte farvelag, crackle i voksen, vævning, glans
//            (3) skarp tekst (skrædderkridt -> trykte bogstaver), hang-tag-outro, note, vandmærke
const W = 1080, H = 1920, FPS = 30;
const QS = new URLSearchParams(location.search);
const SCALE = +(QS.get('scale') || 1);
const RW = Math.round(W * SCALE), RH = Math.round(H * SCALE);
const cv = document.getElementById('c'); cv.width = RW; cv.height = RH;
const ctx = cv.getContext('2d');
function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
const RO = { willReadFrequently: true };
// to stof-sæt: 0 = nuværende stof, 1 = stoffet der kastes ind
const DYE = [0, 1].map(() => { const c = mk(RW, RH); return { c, x: c.getContext('2d', RO) }; });
const KEY = [0, 1].map(() => { const c = mk(RW, RH); return { c, x: c.getContext('2d', RO) }; });
const oC = mk(RW, RH), octx = oC.getContext('2d', RO); const oImg = octx.createImageData(RW, RH);

// ---------- matematik ----------
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const eio = k => { k = clamp(k); return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const eout = k => 1 - Math.pow(1 - clamp(k), 3);
const ein = k => Math.pow(clamp(k), 3);
const backOut = (k, c1 = 1.70158) => { k = clamp(k); const c3 = c1 + 1; return 1 + c3 * Math.pow(k - 1, 3) + c1 * Math.pow(k - 1, 2); };
const rnd = i => { const s = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return s - Math.floor(s); };
function hash2(x, y) { return rnd(x * 157.1 + y * 311.7); }
const after = (t, t0, d = .3) => clamp((t - t0) / d);
const pmod = (v, m) => ((v % m) + m) % m;
const pulse = (t, t0, d = .5) => { const k = (t - t0) / d; return k < 0 || k > 1 ? 0 : Math.sin(k * Math.PI); };
const TAU = Math.PI * 2;
const per = (t, k, ph = 0) => Math.sin(TAU * k * t / TOTAL + ph);
const spring = (k, f = 3, d = 5) => k <= 0 ? 0 : 1 - Math.exp(-d * k) * Math.cos(f * TAU * k);
function hexRGB(hex) { const n = parseInt(hex.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
function mixHex(h1, h2, k) { const a = hexRGB(h1), b = hexRGB(h2); return '#' + a.map((v, i) => Math.round(lerp(v, b[i], clamp(k))).toString(16).padStart(2, '0')).join(''); }

// ---------- palet: voksprint (indigo, safran, fuchsia, bladgrøn, voks og kakao-kontur) ----------
const P = {
  indigo: '#1e2a78', indigoD: '#121a4a', indigoL: '#3a4fae',
  saffron: '#f2a516', saffronD: '#c47a0a', orange: '#ef6a1f',
  fuchsia: '#d6246e', fuchsiaD: '#8f1248', pink: '#f28bb3',
  leaf: '#2f9e4f', leafD: '#1c6634', lime: '#9ccc3c',
  turq: '#1fa6b5', turqD: '#137580', sky: '#7cc6e8',
  wax: '#f4ead2', waxD: '#dccfae', cocoa: '#2a160c', red: '#d8312a', white: '#fffaf0', kraft: '#c9a46a'
};
const IMG = {};
function loadImg(k, src) { return new Promise(r => { const i = new Image(); i.onload = () => { IMG[k] = i; r(); }; i.onerror = () => { console.error('img fail', src); r(); }; i.src = src; }); }
