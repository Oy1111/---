// ============ LEFT HOLLYWOOD · "Den levende seddel" · graverings-motor ============
// Hver frame: scenen tegner et blødt TONE-billede (farve + lyshed) i verdens-koordinater.
// En pixel-pass laver tonen om til graverede linjer (intaglio): bølgede linjer, hvis tykkelse
// følger mørket, krydsskravering i de mørkeste partier, verdens-forankret med "linje-oktaver",
// så man kan zoome uendeligt ind uden at linjerne bliver grove. Bagefter: papir, fibre,
// skarpe vektor-ornamenter (guilloche, rammer, tal, mikrotekst) og tekst.
const W = 1080, H = 1920, FPS = 30;
const QS = new URLSearchParams(location.search);
const SCALE = +(QS.get('scale') || 1);
const RW = Math.round(W * SCALE), RH = Math.round(H * SCALE);

const cv = document.getElementById('c');
cv.width = RW; cv.height = RH;
const ctx = cv.getContext('2d');
function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
const toneC = mk(RW, RH), tctx = toneC.getContext('2d', { willReadFrequently: true });
const engC = mk(RW, RH), ectx = engC.getContext('2d');
const scA = mk(RW, RH), sactx = scA.getContext('2d');
const scB = mk(RW, RH), sbctx = scB.getContext('2d');
const engImg = ectx.createImageData(RW, RH);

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
function vnoise(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const a = hash2(xi, yi), b = hash2(xi + 1, yi), c = hash2(xi, yi + 1), d = hash2(xi + 1, yi + 1);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
}
const fbm = (x, y) => vnoise(x, y) * .55 + vnoise(x * 2.1 + 5, y * 2.1 + 9) * .3 + vnoise(x * 4.3 + 11, y * 4.3 + 3) * .15;
function hexRGB(hex) { const n = parseInt(hex.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
function hexA(hex, a = 1) { const [r, g, b] = hexRGB(hex); return `rgba(${r},${g},${b},${a})`; }
function mixHex(h1, h2, k) { const a = hexRGB(h1), b = hexRGB(h2); return `rgb(${a.map((v, i) => Math.round(lerp(v, b[i], k))).join(',')})`; }
const after = (t, t0, d = .3) => clamp((t - t0) / d);
const pmod = (v, m) => ((v % m) + m) % m;
const pulse = (t, t0, d = .5) => { const k = (t - t0) / d; return k < 0 || k > 1 ? 0 : Math.sin(k * Math.PI); };
const win = (t, a, b, fi = .25, fo = .25) => Math.min(after(t, a, fi), 1 - after(t, b - fo, fo));

// ---------- palet: sikkerhedstryk ----------
const P = {
  paper: '#e6e4cf', paperW: '#f1efdc', ink: '#1e3b2f', deep: '#0f1f19', brown: '#5b3b22', copper: '#c07a3a',
  shiftG: '#3f7f5f', blue: '#3a6ea5', red: '#b8322c', table: '#0c1813', uvPaper: '#22113f', uvInk: '#0b0614',
  uvGlow: '#b8ff5a', uvViolet: '#c86bff', gold: '#c9a44a'
};
const PAPER = hexRGB(P.paper), INK = hexRGB(P.ink), UVP = hexRGB(P.uvPaper), UVI = hexRGB(P.uvInk);

// ---------- billeder ----------
const IMG = {};
function loadImg(k, src) { return new Promise(r => { const i = new Image(); i.onload = () => { IMG[k] = i; r(); }; i.onerror = () => { console.error('img fail', src); r(); }; i.src = src; }); }

// ---------- kamera ----------
// cam = {x, y, z, rot}: verdenspunkt (x,y) i skærmens midte, z = zoom. Verden = skærm ved z=1.
function camT(c, cam, extra = 1) {
  const z = cam.z * SCALE * extra;
  c.setTransform(z, 0, 0, z, RW / 2 - cam.x * z, RH / 2 - cam.y * z);
}
const scrT = c => c.setTransform(SCALE, 0, 0, SCALE, 0, 0);

// ---------- GRAVERINGS-PASSET ----------
// opt: px (linjeafstand i skærm-px ved oktav-start), sW (verdens-afstand), amp/lam (bølge), bow/bx (bue om bx),
//      tmin/tmax (linjetykkelse som andel af halv periode), hi (lys-grænse uden blæk), lo (sort), hatch (start på krydsskravering),
//      ang (krydsskraveringens vinkel), mode 'wave' | 'rings' (rx, ry centrum) | 'vert', uv: fn(sx,sy)->0..1 (UV-lampe), rake: {x, w, k}
const colTab = new Float32Array(4096), rowTab = new Float32Array(4096);
function engravePass(cam, opt = {}) {
  const src = tctx.getImageData(0, 0, RW, RH).data, o = engImg.data;
  const z = cam.z * SCALE;
  const S0 = (opt.px || 6.4) * SCALE, sW = opt.sW || 7;
  const lv = Math.log2(sW * z / S0), k = Math.floor(lv), f = lv - k;
  const s1 = sW * Math.pow(2, -k);          // verdens-periode for primære linjer
  const Ps = s1 * z;                        // skærm-periode
  const g = Math.pow(2, f) - 1;             // mellem-linjer vokser ind (0..1)
  const amp = opt.amp ?? 5, lam = opt.lam ?? 41, bow = opt.bow || 0, bx = opt.bx ?? cam.x;
  const tmin = opt.tmin ?? .1, tmax = opt.tmax ?? .86, hi = opt.hi ?? .94, lo = opt.lo ?? .06, hatch = opt.hatch ?? .26;
  const ang = (opt.ang ?? 38) * Math.PI / 180, sa = Math.sin(ang), ca = Math.cos(ang);
  const mode = opt.mode || 'wave', rx = opt.rx || 0, ry = opt.ry || 0;
  const x0 = cam.x - RW / 2 / z, y0 = cam.y - RH / 2 / z, iz = 1 / z;
  const hwBase = S0 / 2;
  // forudberegn bølge pr. kolonne (wave) / pr. række (vert)
  if (mode === 'wave') for (let x = 0; x < RW; x++) { const wx = x0 + (x + .5) * iz; colTab[x] = amp * Math.sin(wx / lam + (opt.ph || 0)) + bow * (wx - bx) * (wx - bx); }
  if (mode === 'vert') for (let y = 0; y < RH; y++) { const wy = y0 + (y + .5) * iz; rowTab[y] = amp * Math.sin(wy / lam + (opt.ph || 0)); }
  const uvF = opt.uv, rake = opt.rake, con = opt.con ?? 1.18;
  const invS1 = 1 / s1, Psb = s1 * 1.0 * z;
  for (let y = 0, j = 0; y < RH; y++) {
    const wy = y0 + (y + .5) * iz;
    for (let x = 0; x < RW; x++, j += 4) {
      const a = src[j + 3];
      if (a === 0) { o[j + 3] = 0; continue; }
      const r = src[j], gg = src[j + 1], b = src[j + 2];
      let L = (r * .3 + gg * .59 + b * .11) / 255; L = (L - .55) * con + .55;
      const wx = x0 + (x + .5) * iz;
      let u;
      if (mode === 'wave') u = wy + colTab[x];
      else if (mode === 'vert') u = wx + rowTab[y];
      else { const dx = wx - rx, dy = wy - ry; u = Math.sqrt(dx * dx + dy * dy) + amp * Math.sin(Math.atan2(dy, dx) * 6); }
      const dark = (hi - L) / (hi - lo);
      let cov = 0;
      if (dark > 0) {
        const dk = dark > 1 ? 1 : dark;
        const hw = hwBase * (tmin + (tmax - tmin) * dk);
        const ph = u * invS1; const fr = ph - Math.floor(ph);
        const d1 = (fr < .5 ? fr : 1 - fr) * Ps;                 // afstand til primær linje (centrum i fr=0)
        const d2 = Math.abs(fr - .5) * Ps;                       // afstand til mellem-linje
        cov = hw - d1 + .5; if (cov < 0) cov = 0; else if (cov > 1) cov = 1;
        if (g > 0) { let c2 = hw * g - d2 + .5; if (c2 > cov) cov = c2 > 1 ? 1 : c2; }
        // krydsskravering i de mørke partier
        if (L < hatch) {
          const hk = (hatch - L) / hatch, v = (wx * sa + wy * ca) * invS1 * 1.0;
          const fv = v - Math.floor(v), dv = (fv < .5 ? fv : 1 - fv) * Psb;
          let c3 = hwBase * .7 * hk - dv + .5; if (c3 > cov) cov = c3 > 1 ? 1 : c3;
          if (g > 0) { const dv2 = Math.abs(fv - .5) * Psb; let c4 = hwBase * .7 * hk * g - dv2 + .5; if (c4 > cov) cov = c4 > 1 ? 1 : c4; }
        }
      }
      // farver: papir får tonens kulør let, blæk = tonens farve mørknet mod grøn blæk
      const mx = Math.max(r, gg, b), mn = Math.min(r, gg, b), sat = (mx - mn) / 255;
      const tk = sat > .5 ? 1 : sat * 2;
      const L255 = L * 255;
      let pr = PAPER[0] + (r - L255) * .22, pg = PAPER[1] + (gg - L255) * .22, pb = PAPER[2] + (b - L255) * .22;
      let ir = INK[0] + (r * .5 - INK[0]) * tk, ig = INK[1] + (gg * .5 - INK[1]) * tk, ib = INK[2] + (b * .5 - INK[2]) * tk;
      let R = pr + (ir - pr) * cov, G = pg + (ig - pg) * cov, B = pb + (ib - pb) * cov;
      if (rake) { // skråt strejflys: lyse kanter på blæk-reliefet
        const rd = (x / SCALE + y / SCALE * .45 - rake.x) / rake.w; const rk = rake.k * Math.exp(-rd * rd) * cov * (1 - cov) * 4;
        R += rk * 120; G += rk * 100; B += rk * 60;
      }
      if (uvF) {
        const uk = uvF(x / SCALE, y / SCALE);
        if (uk > 0) { const ur = UVP[0] + (UVI[0] - UVP[0]) * cov, ug = UVP[1] + (UVI[1] - UVP[1]) * cov, ub = UVP[2] + (UVI[2] - UVP[2]) * cov;
          R += (ur - R) * uk; G += (ug - G) * uk; B += (ub - B) * uk; }
      }
      o[j] = R; o[j + 1] = G; o[j + 2] = B; o[j + 3] = a;
    }
  }
  ectx.putImageData(engImg, 0, 0);
}

// ---------- papir-tekstur (forberegnet, verdens-forankret flise) ----------
const paperTile = mk(512, 512), grainTile = mk(512, 512);
function buildPaper() {
  const c = paperTile.getContext('2d'); const id = c.createImageData(512, 512), d = id.data;
  for (let y = 0; y < 512; y++) for (let x = 0; x < 512; x++) {
    const n = fbm(x / 64, y / 64) * .6 + fbm(x / 9 + 30, y / 9) * .4; // blød sky + fin filt
    const gr = rnd(x * 7.1 + y * 13.3) * .5;
    const v = 255 - (n * 26 + gr * 12);
    const j = (y * 512 + x) * 4; d[j] = v; d[j + 1] = v - 1; d[j + 2] = v - 6; d[j + 3] = 255;
  }
  c.putImageData(id, 0, 0); grainTile.getContext('2d').putImageData(id, 0, 0);
  // sikkerhedsfibre: små krøllede røde og blå hår (tegnes med wrap så flisen er sømløs)
  for (let i = 0; i < 46; i++) {
    const x = rr(i * 3.7, 0, 512), y = rr(i * 5.3, 0, 512), L = rr(i * 1.9, 5, 13), a0 = rr(i * 2.3, 0, 6.28);
    const col = i % 3 === 0 ? 'rgba(58,110,165,.75)' : 'rgba(184,50,44,.7)';
    for (const ox of [-512, 0, 512]) for (const oy of [-512, 0, 512]) {
      c.beginPath(); c.moveTo(x + ox, y + oy);
      c.quadraticCurveTo(x + ox + Math.cos(a0 + 1) * L * .6, y + oy + Math.sin(a0 + 1) * L * .6, x + ox + Math.cos(a0) * L, y + oy + Math.sin(a0) * L);
      c.strokeStyle = col; c.lineWidth = .8; c.stroke();
    }
  }
}
function paperOver(c, cam, alpha = 1, clipFn) {
  c.save(); camT(c, cam);
  if (clipFn) { c.beginPath(); clipFn(c); c.clip(); }
  c.globalCompositeOperation = 'multiply'; c.globalAlpha = alpha;
  c.fillStyle = c.createPattern(paperTile, 'repeat');
  const x0 = cam.x - W / 2 / cam.z - 20, y0 = cam.y - H / 2 / cam.z - 20;
  c.fillRect(x0, y0, W / cam.z + 40, H / cam.z + 40);
  c.restore();
}

// ---------- bord-baggrund (uden for sedlen) ----------
function drawTable(c, t, cam, light = { x: 260, y: 300 }) {
  scrT(c);
  const g = c.createRadialGradient(light.x, light.y, 50, light.x, light.y, 1700);
  g.addColorStop(0, '#24392f'); g.addColorStop(.5, '#12241c'); g.addColorStop(1, '#070e0b');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  // filt-struktur forankret i verden
  c.save(); camT(c, cam, 1); c.globalAlpha = .5; c.globalCompositeOperation = 'overlay';
  c.fillStyle = c.createPattern(grainTile, 'repeat'); const x0 = cam.x - W / 2 / cam.z - 20, y0 = cam.y - H / 2 / cam.z - 20;
  c.fillRect(x0, y0, W / cam.z + 40, H / cam.z + 40); c.restore();
}

// ---------- vignet (mørke hjørner, som et foto af en seddel under en lampe) ----------
const vign = mk(270, 480);
function buildVignette() {
  const c = vign.getContext('2d'); const g = c.createRadialGradient(135, 220, 90, 135, 240, 330);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.6, 'rgba(235,232,215,1)'); g.addColorStop(1, 'rgba(120,120,105,1)');
  c.fillStyle = g; c.fillRect(0, 0, 270, 480);
}
