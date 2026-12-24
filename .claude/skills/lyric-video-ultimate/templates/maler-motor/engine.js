// ============ MALER-MOTOR (fra "Det gyldne regnmaleri", Dave & Tems - Raindance) ============
// Hver frame: scenen tegnes groft i BASE (360x640, verdens-enheder 1080x1920),
// males om med penselstrøg i fuld opløsning, får lys-glød, lærred, regn og tekst.
const W = 1080, H = 1920, FPS = 30;
const QS = new URLSearchParams(location.search);
const SCALE = +(QS.get('scale') || 1);
const BW = 360, BH = 640, BK = BW / W; // base-skala

const cv = document.getElementById('c');
cv.width = Math.round(W * SCALE); cv.height = Math.round(H * SCALE);
const ctx = cv.getContext('2d');

function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
const base = mk(BW, BH), bctx = base.getContext('2d', { willReadFrequently: true });
const baseB = mk(BW, BH), bctxB = baseB.getContext('2d');      // til overgange
const tmpA = mk(BW, BH), tctxA = tmpA.getContext('2d');
const paint = mk(W, H), pctx = paint.getContext('2d');
const bloomS = mk(135, 240), blctx = bloomS.getContext('2d', { willReadFrequently: true });
const bloomM = mk(270, 480), blmctx = bloomM.getContext('2d');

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
function hexA(hex, a = 1) { const n = parseInt(hex.slice(1), 16); return `rgba(${n >> 16 & 255},${n >> 8 & 255},${n & 255},${a})`; }
// ordets lokale envelope: 0 før t0, rampe til 1
const after = (t, t0, d = .3) => clamp((t - t0) / d);
const pmod = (v, m) => ((v % m) + m) % m; // positiv modulo (negativ tid bruges til loop)
const pulse = (t, t0, d = .5) => { const k = (t - t0) / d; return k < 0 || k > 1 ? 0 : Math.sin(k * Math.PI); };

// ---------- palet (fra coveret: palette.py) ----------
const P = {
  umber: '#1c160d', deep: '#2c2415', olive: '#433b27', bronze: '#584a2d', ochre: '#726038',
  gold: '#987a40', sand: '#bba45e', pale: '#e7da81', glow: '#fdfdd8',
  red: '#d2412c', mint: '#a9c7a0', mintD: '#5e7d63', skin: '#6b4a32', night: '#1d2224'
};

// ---------- billeder ----------
const IMG = {};
function loadImg(k, src) { return new Promise(r => { const i = new Image(); i.onload = () => { IMG[k] = i; r(); }; i.onerror = () => { console.error('img fail', src); r(); }; i.src = src; }); }

// ---------- lærred-tekstur (forberegnet) ----------
const canvasTex = mk(W, H);
function buildCanvasTex() {
  const c = canvasTex.getContext('2d'); const id = c.createImageData(W, H); const d = id.data;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const weave = Math.sin(x * 1.9) * Math.sin(y * 1.9) * 10 + Math.sin(x * .93 + y * .07) * 4;
    const n = (rnd(x * 1.31 + y * 7.77) - .5) * 26 + (fbm(x * .004, y * .004) - .5) * 40;
    const v = 128 + weave + n; const i = (y * W + x) * 4;
    d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255;
  }
  c.putImageData(id, 0, 0);
}
const vign = mk(W, H);
function buildVignette() {
  const c = vign.getContext('2d');
  const g = c.createRadialGradient(W / 2, H * .48, H * .22, W / 2, H * .5, H * .78);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.7, 'rgba(10,6,2,.28)'); g.addColorStop(1, 'rgba(8,5,2,.78)');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
}

// ---------- PENSEL-PASSET ----------
// opts: flow(x,y)->vinkel (verdens-enheder), detail: [[x,y,w,h],...] områder med fine strøg, strength
const LUM = new Float32Array(BW * BH), GX = new Float32Array(BW * BH), GY = new Float32Array(BW * BH);
function paintPass(seed, opts = {}) {
  const id = bctx.getImageData(0, 0, BW, BH), d = id.data;
  for (let i = 0, j = 0; i < LUM.length; i++, j += 4) LUM[i] = (d[j] * .3 + d[j + 1] * .59 + d[j + 2] * .11) / 255;
  for (let y = 1; y < BH - 1; y++) for (let x = 1; x < BW - 1; x++) {
    const i = y * BW + x;
    GX[i] = (LUM[i + 1 - BW] + 2 * LUM[i + 1] + LUM[i + 1 + BW]) - (LUM[i - 1 - BW] + 2 * LUM[i - 1] + LUM[i - 1 + BW]);
    GY[i] = (LUM[i - 1 + BW] + 2 * LUM[i + BW] + LUM[i + 1 + BW]) - (LUM[i - 1 - BW] + 2 * LUM[i - BW] + LUM[i + 1 - BW]);
  }
  // underpainting
  pctx.globalCompositeOperation = 'source-over'; pctx.globalAlpha = 1;
  pctx.imageSmoothingEnabled = true; pctx.imageSmoothingQuality = 'high';
  pctx.drawImage(base, 0, 0, W, H);
  pctx.lineCap = 'round';
  const flow = opts.flow || ((x, y) => (fbm(x * .0022 + 3, y * .0022) - .5) * 5.0 - 0.9);
  const S = seed * 7.13;
  const sample = (x, y) => {
    const bx = clamp(Math.round(x * BK), 1, BW - 2), by = clamp(Math.round(y * BK), 1, BH - 2), i = by * BW + bx, j = i * 4;
    return [d[j], d[j + 1], d[j + 2], GX[i], GY[i], LUM[i]];
  };
  const stroke = (x, y, ang, len, wid, r, g, b, a, bend) => {
    const ca = Math.cos(ang), sa = Math.sin(ang), hx = ca * len / 2, hy = sa * len / 2;
    pctx.strokeStyle = `rgba(${r | 0},${g | 0},${b | 0},${a})`; pctx.lineWidth = wid;
    pctx.beginPath(); pctx.moveTo(x - hx, y - hy);
    pctx.quadraticCurveTo(x - sa * bend, y + ca * bend, x + hx, y + hy); pctx.stroke();
  };
  const big = opts.big || 1;
  // lag 1: store strøg
  const s1 = 22 * big; let k = 0;
  for (let gy = -s1; gy < H + s1; gy += s1) for (let gx = -s1; gx < W + s1; gx += s1) {
    k++; const x = gx + (rnd(S + k * 1.7) - .5) * s1 * 1.3, y = gy + (rnd(S + k * 2.9) - .5) * s1 * 1.3;
    const [r, g, b, ex, ey] = sample(x, y); const em = Math.hypot(ex, ey);
    const ang = em > .12 ? Math.atan2(ey, ex) + Math.PI / 2 : flow(x, y) + (rnd(S + k * 4.1) - .5) * .5;
    const j = (rnd(S + k * 5.3) - .5) * 18;
    stroke(x, y, ang, rr(S + k * 6.1, 36, 64) * big, rr(S + k * 7.7, 15, 24) * big, r + j, g + j, b + j * .8, .9, (rnd(S + k * 8.3) - .5) * 14);
  }
  // lag 2: mellem-strøg, tættere ved kanter
  const s2 = 10; k = 0;
  for (let gy = 0; gy < H; gy += s2) for (let gx = 0; gx < W; gx += s2) {
    k++; const x = gx + (rnd(S + k * 3.3 + .5) - .5) * s2 * 1.6, y = gy + (rnd(S + k * 1.9 + .2) - .5) * s2 * 1.6;
    const [r, g, b, ex, ey, L] = sample(x, y); const em = Math.hypot(ex, ey);
    if (em < .06 && rnd(S + k * 9.1) > .2) continue;
    const ang = em > .06 ? Math.atan2(ey, ex) + Math.PI / 2 + (rnd(S + k * 2.2) - .5) * .25 : flow(x, y) + (rnd(S + k * 4.4) - .5) * .7;
    const j = (rnd(S + k * 5.9) - .5) * 14 + (L > .7 ? 8 : 0);
    const len = rr(S + k * 6.6, 14, 28), wid = rr(S + k * 7.2, 5, 9.5);
    stroke(x, y, ang, len, wid, r + j, g + j, b + j * .8, .88, (rnd(S + k * 8.8) - .5) * 6);
    if (L > .45 && rnd(S + k * 1.13) < .35) { // impasto-kam: lys kant på strøget
      pctx.globalAlpha = .22; stroke(x - 1.5, y - 1.5, ang, len * .8, wid * .35, 255, 248, 220, 1, 0); pctx.globalAlpha = 1;
    }
  }
  // lag 3: fine strøg i detalje-områder (ansigter, hænder, objekter)
  for (const [rx, ry, rw, rh] of (opts.detail || [])) {
    const s3 = 5; k = 0;
    for (let gy = ry; gy < ry + rh; gy += s3) for (let gx = rx; gx < rx + rw; gx += s3) {
      k++; const x = gx + (rnd(S + k * 2.7 + rx) - .5) * s3, y = gy + (rnd(S + k * 3.1 + ry) - .5) * s3;
      const [r, g, b, ex, ey] = sample(x, y); const em = Math.hypot(ex, ey);
      const ang = em > .04 ? Math.atan2(ey, ex) + Math.PI / 2 : flow(x, y);
      stroke(x, y, ang, rr(S + k * 1.4, 6, 11), rr(S + k * 2.6, 2.6, 4.2), r, g, b, .92, 0);
    }
  }
}

// lys-glød: kun de lyse dele bløder ud
function bloom(target, amt = .55, thr = .55) {
  blctx.drawImage(target, 0, 0, 135, 240);
  const id = blctx.getImageData(0, 0, 135, 240), d = id.data;
  for (let i = 0; i < d.length; i += 4) {
    const L = (d[i] * .3 + d[i + 1] * .59 + d[i + 2] * .11) / 255, k = clamp((L - thr) / (1 - thr)) ** 1.4 * 1.6;
    d[i] *= k; d[i + 1] *= k * .93; d[i + 2] *= k * .72;
  }
  blctx.putImageData(id, 0, 0);
  blmctx.clearRect(0, 0, 270, 480); blmctx.drawImage(bloomS, 0, 0, 270, 480);
  const c = target.getContext('2d'); c.save(); c.globalCompositeOperation = 'screen'; c.globalAlpha = amt;
  c.imageSmoothingEnabled = true; c.drawImage(bloomM, -20, -30, W + 40, H + 60); c.globalAlpha = amt * .7; c.drawImage(bloomS, -80, -120, W + 160, H + 240); c.restore();
}

// ---------- gylden regn (efter malingen, i skærm-rum) ----------
function rain(c, t, o = {}) {
  const n = o.n || 160, ang = o.ang || .12, spd = o.speed || 1, alpha = o.alpha == null ? 1 : o.alpha, col = o.col || '255,232,170';
  c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
  for (let i = 0; i < n; i++) {
    const z = rnd(i * 3.3 + 1); // dybde
    const sp = (1400 + z * 2200) * spd, len = 40 + z * 120, wd = .8 + z * 2.6;
    const x0 = rnd(i * 7.1) * (W + 400) - 200, ph = rnd(i * 5.7) * (H + 400);
    let y = pmod(ph + t * sp, H + 400) - 200; const x = x0 + y * Math.tan(ang) * .4 + (o.dx || 0) * (0.3 + z);
    if (o.stopBox && x > o.stopBox[0] && x < o.stopBox[2] && y > o.stopBox[1] && y < o.stopBox[3]) continue;
    c.strokeStyle = `rgba(${col},${(.08 + z * .3) * alpha})`; c.lineWidth = wd;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.sin(ang) * len, y + Math.cos(ang) * len); c.stroke();
  }
  c.restore();
}
// små nedslag (ringe) på en flade: area=[x0,y0,x1,y1] i skærm-rum
function splashes(c, t, area, n = 26, alpha = 1) {
  c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const per = .55 + rnd(i * 2.2) * .5, ph = rnd(i * 9.9) * per, k = ((t + ph) % per) / per, cyc = Math.floor((t + ph) / per);
    const x = lerp(area[0], area[2], rnd(i * 4.4 + cyc * 1.37)), y = lerp(area[1], area[3], rnd(i * 6.6 + cyc * 2.11));
    const persp = lerp(.5, 1.3, (y - area[1]) / (area[3] - area[1] + 1));
    c.strokeStyle = `rgba(255,236,180,${(1 - k) * .55 * alpha})`; c.lineWidth = 1.6;
    c.beginPath(); c.ellipse(x, y, (6 + k * 30) * persp, (2 + k * 9) * persp, 0, 0, Math.PI * 2); c.stroke();
  }
  c.restore();
}
// støv/gnister i lys
function motes(c, t, n, box, col = '255,240,200', a = .6) {
  c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const x = box[0] + pmod(rnd(i * 3.7) * box[2] + Math.sin(t * .6 + i) * 18 + t * 9, box[2]);
    const y = box[1] + pmod(rnd(i * 8.1) * box[3] - t * (8 + rnd(i) * 14), box[3]);
    const s = 1 + rnd(i * 2.3) * 2.6, fl = .5 + .5 * Math.sin(t * 3 + i * 1.7);
    c.fillStyle = `rgba(${col},${a * fl * (.3 + rnd(i * 1.1) * .7)})`; c.beginPath(); c.arc(x, y, s, 0, 7); c.fill();
  }
  c.restore();
}
