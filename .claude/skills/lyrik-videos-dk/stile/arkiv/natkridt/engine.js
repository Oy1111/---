// ============ KING VON · "Natkridt" · kridt-motor ============
// Verden = en våd asfalt-gade om én karré om natten, set lige oppefra.
// Hver frame: (1) asfalt (verdens-forankret flise m. mip-niveauer) -> (2) scenen tegner KRIDT-INTENTION
// (farve + tryk som alpha) -> (3) kridt-pass pr. pixel: kridtet sætter sig kun på toppen af stenene i asfalten
// (tryk vs. højdekort), så det ligner rigtigt fortovskridt -> (4) pytter, ting på jorden -> (5) lys (multiply)
// -> (6) våde højlys/glimt (lighter) -> (7) ting over jorden (regn, kridtstøv, lampehoveder) -> tekst.
const W = 1080, H = 1920, FPS = 30;
const QS = new URLSearchParams(location.search);
const SCALE = +(QS.get('scale') || 1);
const RW = Math.round(W * SCALE), RH = Math.round(H * SCALE);
const cv = document.getElementById('c'); cv.width = RW; cv.height = RH;
const ctx = cv.getContext('2d');
function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
const groundC = mk(RW, RH), gctx = groundC.getContext('2d');
const chalkC = mk(RW, RH), cctx = chalkC.getContext('2d', { willReadFrequently: true });
const chalkOut = mk(RW, RH), coctx = chalkOut.getContext('2d');
const chalkImg = coctx.createImageData(RW, RH);
const LW = Math.round(RW / 2), LH = Math.round(RH / 2);
const lightC = mk(LW, LH), lctx = lightC.getContext('2d');
const specC = mk(LW, LH), spctx = specC.getContext('2d');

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

// ---------- palet: natgade + coverets arena-lys + trøjens guld/lilla ----------
const P = {
  asph: '#191c23', asphD: '#0d1015', stone: '#3b3f48', concrete: '#5d6068', curb: '#7b7e84',
  amb: '#29324a', lamp: '#e3ecff', lampB: '#9fbaff', arena: '#4f7cff',
  chalk: '#f4f2ec', gold: '#f5c84c', purple: '#8a63e0', red: '#ff5244', pink: '#f7a1c1', sky: '#8fd2f6', mint: '#a8eabf',
  orange: '#ffa14a', flash: '#fff6e2'
};

// ---------- billeder ----------
const IMG = {};
function loadImg(k, src) { return new Promise(r => { const i = new Image(); i.onload = () => { IMG[k] = i; r(); }; i.onerror = () => { console.error('img fail', src); r(); }; i.src = src; }); }

// ---------- kamera: {x, y, z, r} – verdenspunkt i skærmens midte, zoom, rotation (rad) ----------
function camM(cam, extra = 1) {
  const z = cam.z * SCALE * extra, co = Math.cos(cam.r || 0), si = Math.sin(cam.r || 0);
  const a = z * co, b = -z * si, c = z * si, d = z * co;
  return [a, b, c, d, RW / 2 - (a * cam.x + c * cam.y), RH / 2 - (b * cam.x + d * cam.y)];
}
function camT(c, cam, extra = 1) { const m = camM(cam, extra); c.setTransform(m[0], m[1], m[2], m[3], m[4], m[5]); }
const scrT = c => c.setTransform(SCALE, 0, 0, SCALE, 0, 0);
function w2s(cam, x, y) { const m = camM(cam); return [(m[0] * x + m[2] * y + m[4]) / SCALE, (m[1] * x + m[3] * y + m[5]) / SCALE]; }
function s2w(cam, sx, sy) { // skærm (1080-enheder) -> verden
  const dx = (sx - W / 2) / cam.z, dy = (sy - H / 2) / cam.z, co = Math.cos(cam.r || 0), si = Math.sin(cam.r || 0);
  return [cam.x + co * dx - si * dy, cam.y + si * dx + co * dy];
}

// ---------- ASFALT: procedurel flise (sten + bindemiddel), højdekort til kridtet, mip-niveauer ----------
// Flisen er TN texels og dækker TW verdens-px (TS = 2 texels pr. verdens-px på niveau 0).
const TN = 1024, TW = 512, TS = TN / TW;
const HT = [], ASPH = [], GLINT = []; // pr. mip-niveau
function buildAsphalt() {
  const N = TN, h = new Float32Array(N * N), col = new Float32Array(N * N * 3);
  // bindemiddel: fin støj, lav højde
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const i = y * N + x, n = hash2(x, y), n2 = vnoise(x / 6, y / 6);
    h[i] = .08 + .2 * n2 + .1 * n; const g = 22 + 10 * n2 + 6 * n;
    col[i * 3] = g * .95; col[i * 3 + 1] = g; col[i * 3 + 2] = g * 1.12;
  }
  // stenmaterialet: runde/kantede klumper i forskellige grå, nogle lyse (kvarts), nogle brunlige
  let seed = 1;
  const R = () => rnd(seed++ * 1.37);
  const stamp = (cx, cy, rad, top, cr, cg, cb, ang, el) => {
    const r2 = rad * rad, x0 = Math.floor(cx - rad - 1), x1 = Math.ceil(cx + rad + 1), y0 = Math.floor(cy - rad - 1), y1 = Math.ceil(cy + rad + 1);
    const co = Math.cos(ang), si = Math.sin(ang);
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
      const dx = x - cx, dy = y - cy, u = (dx * co + dy * si) / el, v = (-dx * si + dy * co) * el;
      const d2 = (u * u + v * v) / r2; if (d2 >= 1) continue;
      const prof = top * Math.pow(1 - d2, .35); const xx = (x + N) % N, yy = (y + N) % N, i = yy * N + xx;
      if (prof > h[i]) {
        h[i] = prof; const sh = .78 + .35 * (1 - d2) - .18 * (dx + dy) / rad * .5; // lys fra øverst-venstre
        col[i * 3] = cr * sh; col[i * 3 + 1] = cg * sh; col[i * 3 + 2] = cb * sh;
      }
    }
  };
  const NS = 21000;
  for (let k = 0; k < NS; k++) {
    const cx = R() * N, cy = R() * N, rad = 2.2 + Math.pow(R(), 2.2) * 11, top = .55 + .45 * R();
    const kind = R(); let g = 42 + R() * 36, cr = g, cg = g, cb = g * 1.06;
    if (kind > .93) { g = 105 + R() * 60; cr = g; cg = g * .98; cb = g * .96; }          // lys kvarts
    else if (kind > .82) { cr = g * 1.18; cg = g * .98; cb = g * .85; }                     // brunlig
    stamp(cx, cy, rad, top, cr, cg, cb, R() * 3.14, .7 + R() * .6);
  }
  // huller (porer) helt nede
  for (let k = 0; k < 2600; k++) { const cx = R() * N, cy = R() * N, rad = 1 + R() * 2.5;
    for (let y = -3; y <= 3; y++) for (let x = -3; x <= 3; x++) { if (x * x + y * y > rad * rad) continue; const i = ((Math.floor(cy) + y + N) % N) * N + (Math.floor(cx) + x + N) % N; h[i] *= .25; col[i * 3] *= .5; col[i * 3 + 1] *= .5; col[i * 3 + 2] *= .55; } }
  // mip-niveauer (2x2 gennemsnit)
  let cur = { n: N, h, col };
  for (let L = 0; L < 3; L++) {
    const n = cur.n, hc = new Uint8Array(n * n), cvs = mk(n, n), x = cvs.getContext('2d'), id = x.createImageData(n, n);
    const gl = mk(n, n), gx = gl.getContext('2d'), gid = gx.createImageData(n, n);
    for (let i = 0; i < n * n; i++) {
      hc[i] = Math.round(clamp(cur.h[i]) * 255);
      id.data[i * 4] = cur.col[i * 3]; id.data[i * 4 + 1] = cur.col[i * 3 + 1]; id.data[i * 4 + 2] = cur.col[i * 3 + 2]; id.data[i * 4 + 3] = 255;
      const gv = clamp((cur.h[i] - .82) / .18); // våde glimt på stentoppe
      gid.data[i * 4] = 255; gid.data[i * 4 + 1] = 255; gid.data[i * 4 + 2] = 255; gid.data[i * 4 + 3] = Math.round(gv * gv * 255 * (hash2(i % n, (i / n) | 0) > .55 ? 1 : .25));
    }
    x.putImageData(id, 0, 0); gx.putImageData(gid, 0, 0);
    HT.push({ n, h: hc }); ASPH.push(cvs); GLINT.push(gl);
    if (L < 2) { // nedskalér
      const m = n / 2, h2 = new Float32Array(m * m), c2 = new Float32Array(m * m * 3);
      for (let y = 0; y < m; y++) for (let xx = 0; xx < m; xx++) {
        const a = (2 * y) * n + 2 * xx, b = a + 1, c = a + n, d = c + 1, j = y * m + xx;
        h2[j] = (cur.h[a] + cur.h[b] + cur.h[c] + cur.h[d]) / 4;
        for (let ch = 0; ch < 3; ch++) c2[j * 3 + ch] = (cur.col[a * 3 + ch] + cur.col[b * 3 + ch] + cur.col[c * 3 + ch] + cur.col[d * 3 + ch]) / 4;
      }
      cur = { n: m, h: h2, col: c2 };
    }
  }
}
// pulver-støj til kridtet (ujævnt pigment)
const PW = 256, POW = new Uint8Array(PW * PW);
function buildPowder() { for (let y = 0; y < PW; y++) for (let x = 0; x < PW; x++) POW[y * PW + x] = Math.round((hash2(x + 7, y + 3) * .6 + vnoise(x / 3, y / 3) * .4) * 255); }

function mipLevel(cam) { const lv = Math.log2(TS / cam.z); return clamp(lv, 0, 2); }
// tegn asfalten med kameraet (mønster pr. mip-niveau, krydstonet)
function drawAsphalt(c, cam, tint = 1) {
  const lv = mipLevel(cam), L0 = Math.floor(lv), f = lv - L0;
  const draw = (L, a) => {
    if (a <= 0) return; const img = ASPH[L], s = TW / img.width; // verdens-px pr. texel
    const pat = c.createPattern(img, 'repeat');
    c.save(); camT(c, cam); c.scale(s, s); c.globalAlpha = a; c.fillStyle = pat;
    const [x0, y0] = s2w(cam, -200, -200), [x1, y1] = s2w(cam, W + 200, H + 200), [x2, y2] = s2w(cam, W + 200, -200), [x3, y3] = s2w(cam, -200, H + 200);
    const mnx = Math.min(x0, x1, x2, x3), mxx = Math.max(x0, x1, x2, x3), mny = Math.min(y0, y1, y2, y3), mxy = Math.max(y0, y1, y2, y3);
    c.fillRect(mnx / s, mny / s, (mxx - mnx) / s, (mxy - mny) / s); c.restore();
  };
  draw(L0, 1); if (L0 < 2) draw(L0 + 1, f);
}

// ---------- KRIDT-PASSET ----------
// intention (cctx) -> rigtigt kridt: dækning = højde i asfalten mod (1 - tryk). Ved fuldt tryk dækkes alt
// undtagen de dybeste porer; ved let tryk kun stentoppene. Vådt kridt (wet>0) bliver mørkere og mere mættet.
function chalkPass(cam, opt = {}) { return chalkPassOn(cctx, chalkImg, coctx, cam, opt); }
function chalkPassOn(sctx, img, octx, cam, opt = {}) {
  const Y0 = Math.max(0, Math.floor((opt.y0 ?? 0) * SCALE)), Y1 = Math.min(RH, Math.ceil((opt.y1 ?? H) * SCALE));
  const src = sctx.getImageData(0, 0, RW, RH).data, o = img.data;
  o.fill(0);
  const lv = mipLevel(cam), L = Math.round(lv), T = HT[L], n = T.n, hh = T.h, tpw = n / TW; // texels pr. verdens-px
  const z = cam.z * SCALE, co = Math.cos(cam.r || 0), si = Math.sin(cam.r || 0);
  // texel-koord. u = (wx)*tpw, wx = cam.x + (co*dx - si*dy)/z, dx = px - RW/2
  const dux = co / z * tpw, duy = -si / z * tpw, dvx = si / z * tpw, dvy = co / z * tpw;
  const u0 = cam.x * tpw - (RW / 2) * dux - (RH / 2) * duy, v0 = cam.y * tpw - (RW / 2) * dvx - (RH / 2) * dvy;
  const pz = 1 / (z / SCALE) * 3; // pulver-skala
  const wet = opt.wet || 0, soft = opt.soft || 5.2;
  for (let y = Y0; y < Y1; y++) {
    let u = u0 + duy * y, v = v0 + dvy * y; const row = y * RW;
    for (let x = 0; x < RW; x++, u += dux, v += dvx) {
      const i = (row + x) * 4, a = src[i + 3]; if (a === 0) continue;
      const p = a / 255;
      const ui = ((u | 0) % n + n) % n, vi = ((v | 0) % n + n) % n;
      const hgt = hh[vi * n + ui] / 255;
      let cov = (hgt - (1 - p) * .92 + .06) * soft; if (cov <= 0) continue; if (cov > 1) cov = 1;
      const pw = POW[((vi >> 1) & 255) * PW + ((ui >> 1) & 255)] / 255;
      cov *= .78 + .22 * pw;
      const sh = .86 + .2 * hgt;
      let r = src[i] * sh, g = src[i + 1] * sh, b = src[i + 2] * sh;
      if (wet > 0) { const m = (r + g + b) / 3; r = (r + (r - m) * .5 * wet) * (1 - .3 * wet); g = (g + (g - m) * .5 * wet) * (1 - .3 * wet); b = (b + (b - m) * .5 * wet) * (1 - .3 * wet); }
      o[i] = r; o[i + 1] = g; o[i + 2] = b; o[i + 3] = cov * 245;
    }
  }
  octx.putImageData(img, 0, 0);
}

// ---------- LYS ----------
// lysC (halv opløsning) ganges på billedet: mørk navy omgivelse + lampekegler (+ blink, skygger).
function lightBegin(amb = P.amb) { const c = lctx; c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; c.filter = 'none'; c.fillStyle = amb; c.fillRect(0, 0, LW, LH); }
function lightCam(cam) { const m = camM(cam); lctx.setTransform(m[0] / 2, m[1] / 2, m[2] / 2, m[3] / 2, m[4] / 2, m[5] / 2); }
function lampPool(cam, x, y, r, a = 1, col = P.lamp) {
  const c = lctx; lightCam(cam); c.globalCompositeOperation = 'lighter';
  const g = c.createRadialGradient(x, y, 0, x, y, r); const [R, G, B] = hexRGB(col);
  g.addColorStop(0, `rgba(${R},${G},${B},${a})`); g.addColorStop(.35, `rgba(${R},${G},${B},${a * .72})`); g.addColorStop(.7, `rgba(${R},${G},${B},${a * .25})`); g.addColorStop(1, `rgba(${R},${G},${B},0)`);
  c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.globalCompositeOperation = 'source-over';
}
function specBegin() { const c = spctx; c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; c.clearRect(0, 0, LW, LH); }
function specCam(cam) { const m = camM(cam); spctx.setTransform(m[0] / 2, m[1] / 2, m[2] / 2, m[3] / 2, m[4] / 2, m[5] / 2); }
// vådt højlys: lampens spejling i den våde asfalt (blød, aflang) – tegnes på spec-laget
function wetSheen(cam, x, y, r, a = .35, col = P.lampB) {
  const c = spctx; specCam(cam); const [R, G, B] = hexRGB(col);
  const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${R},${G},${B},${a})`); g.addColorStop(.5, `rgba(${R},${G},${B},${a * .3})`); g.addColorStop(1, `rgba(${R},${G},${B},0)`);
  c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill();
}
// stenglimt i lampelyset (verdens-forankret, blinker svagt når kameraet flytter sig)
function glints(d, cam, t, pools) {
  const lv = mipLevel(cam), L = Math.min(2, Math.round(lv)), img = GLINT[L], s = TW / img.width;
  glC.width !== RW && (glC.width = RW, glC.height = RH);
  const g = glctx; g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, RW, RH);
  for (const [x, y, r, a] of pools) {
    const m = camM(cam); g.setTransform(m[0], m[1], m[2], m[3], m[4], m[5]);
    const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(235,242,255,${a})`); gr.addColorStop(.6, `rgba(220,232,255,${a * .35})`); gr.addColorStop(1, 'rgba(220,232,255,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
  }
  g.globalCompositeOperation = 'destination-in';
  camT(g, cam); g.scale(s, s); g.fillStyle = g.createPattern(img, 'repeat');
  const [x0, y0] = s2w(cam, -100, -100), [x1, y1] = s2w(cam, W + 100, H + 100), [x2, y2] = s2w(cam, W + 100, -100), [x3, y3] = s2w(cam, -100, H + 100);
  const mnx = Math.min(x0, x1, x2, x3), mxx = Math.max(x0, x1, x2, x3), mny = Math.min(y0, y1, y2, y3), mxy = Math.max(y0, y1, y2, y3);
  g.fillRect(mnx / s, mny / s, (mxx - mnx) / s, (mxy - mny) / s);
  g.globalCompositeOperation = 'source-over';
  d.save(); d.setTransform(1, 0, 0, 1, 0, 0); d.globalCompositeOperation = 'lighter'; d.globalAlpha = .55 + .1 * Math.sin(2 * Math.PI * 64 * t / TOTAL); d.drawImage(glC, 0, 0); d.restore();
}
const glC = mk(RW, RH), glctx = glC.getContext('2d');

// ---------- vignet ----------
const vign = mk(270, 480);
function buildVignette() {
  const c = vign.getContext('2d'), g = c.createRadialGradient(135, 250, 60, 135, 240, 330);
  g.addColorStop(0, '#fff'); g.addColorStop(.62, '#e8e8ee'); g.addColorStop(1, '#5a5f70');
  c.fillStyle = g; c.fillRect(0, 0, 270, 480);
}
