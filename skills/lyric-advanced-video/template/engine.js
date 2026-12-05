/* lyric-advanced-video – motor (retro graphic-novel lyric-video, 1080x1920, canvas)
   Kontrakt: canvas #c, renderAt(t), TOTAL, ready, ?t=, ?scale=.
   Brug: <script src="engine.js"></script> og derefter dit eget script, der sætter
   CHUNKS (tekst), SCENES (scener + overgange), TOTAL og kalder E.start().      */
'use strict';
const W = 1080, H = 1920;
const Q = new URLSearchParams(location.search);
const SCALE = +(Q.get('scale') || 1);
const cv = document.getElementById('c');
cv.width = W * SCALE; cv.height = H * SCALE;
const X = cv.getContext('2d');

/* ---------- palet (3 farver + gråtoner, som referencen) ---------- */
const P = {
  ink: '#1a1817', char: '#242120', g1: '#2f2c2a', g2: '#3e3a37', g3: '#5c5853', g4: '#8b8680', g5: '#b9b3a8',
  cream: '#ebe5d5', paper: '#f3eee2', bone: '#d9d1bd',
  red: '#c9282b', redL: '#e04a3b', redD: '#7c1b1b', redDD: '#4a1212',
  skin: '#dcc7a3', skinD: '#b89c76', skinL: '#ecdcbc',
  brown: '#4a3426', brownL: '#6b4c36'
};

/* ---------- små hjælpere ---------- */
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, p) => a + (b - a) * p;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const eio = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const eo = p => 1 - Math.pow(1 - p, 3);
const ei = p => p * p * p;
const back = (p, s = 1.7) => 1 + (s + 1) * Math.pow(p - 1, 3) + s * Math.pow(p - 1, 2);
const elastic = p => p === 0 ? 0 : p === 1 ? 1 : Math.pow(2, -10 * p) * Math.sin((p * 10 - .75) * 2.0944) + 1;
const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const pulse = (t, at, dur = .35) => (t >= at && t < at + dur) ? Math.pow(1 - (t - at) / dur, 2) : 0;
const pulses = (t, arr, dur) => arr.reduce((m, a) => Math.max(m, pulse(t, a, dur)), 0);
const mk = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const rr = (g, x, y, w, h, r) => { g.beginPath(); g.roundRect(x, y, w, h, r); };
function shadow(g, blur, ox, oy, col = 'rgba(0,0,0,.45)') { g.shadowBlur = blur; g.shadowOffsetX = ox; g.shadowOffsetY = oy; g.shadowColor = col; }
function noShadow(g) { g.shadowBlur = 0; g.shadowOffsetX = 0; g.shadowOffsetY = 0; g.shadowColor = 'transparent'; }
function lg(g, x0, y0, x1, y1, stops) { const gr = g.createLinearGradient(x0, y0, x1, y1); stops.forEach((s, i) => gr.addColorStop(s[0] ?? i / (stops.length - 1), s[1] ?? s)); return gr; }
function rg(g, x, y, r0, r1, stops) { const gr = g.createRadialGradient(x, y, r0, x, y, r1); stops.forEach((s, i) => gr.addColorStop(s[0], s[1])); return gr; }
/* kamera: verdenspunkt (cx,cy) placeres på skærmpunkt (sx,sy) med zoom z og rotation r */
function cam(g, cx, cy, z = 1, sx = W / 2, sy = H / 2, r = 0) { g.translate(sx, sy); if (r) g.rotate(r); g.scale(z, z); g.translate(-cx, -cy); }
/* keyframe-kamera: KF = [[t, cx, cy, z], ...] → interpoleret med eio, zoom i log-rum */
function camKF(KF, t) {
  if (t <= KF[0][0]) return KF[0].slice(1);
  for (let i = 0; i < KF.length - 1; i++) {
    const a = KF[i], b = KF[i + 1];
    if (t <= b[0]) { const p = eio(seg(t, a[0], b[0])); return [lerp(a[1], b[1], p), lerp(a[2], b[2], p), Math.exp(lerp(Math.log(a[3]), Math.log(b[3]), p))]; }
  }
  return KF[KF.length - 1].slice(1);
}
/* rystelse */
function shake(t, amt, seed = 1) { return [Math.sin(t * 71 + seed) * amt + Math.sin(t * 37 + seed * 3) * amt * .5, Math.cos(t * 63 + seed) * amt + Math.sin(t * 29 + seed) * amt * .5]; }

/* ---------- stop-motion + papirklip ---------- */
const STOP = { fps: 15, boil: 1.5, edge: '#f0eadb', on: true, vol: .32 };   // animation "på toere" + udklip der koger
let CUT_F = 0;                                                     // aktuelt stop-motion-billede (heltal)
const CL = {};
function cutLayers(c) { const k = c.width + 'x' + c.height; if (!CL[k]) CL[k] = [mk(c.width, c.height), mk(c.width, c.height), mk(c.width, c.height)]; return CL[k]; }
/* cut(g, id, draw, o): tegn ét papir-udklip. draw(g) tegner formen i nuværende koordinater.
   o.box = [x,y,w,h] i lokale koordinater (gør det hurtigt), o.ew = papirkant (px), o.edge = kantfarve,
   o.sh = [blur, ox, oy, alpha] eller false, o.boil = rystelse (px), o.tex = fiber-styrke, o.alpha    */
function cut(g, id, draw, o = {}) {
  const [L, S, V] = cutLayers(g.canvas), lg = L.getContext('2d'), sg = S.getContext('2d'), vg = V.getContext('2d');
  const m = g.getTransform(); const dev = g.canvas.width / W;
  let bx = 0, by = 0, bw = L.width, bh = L.height;
  if (o.box) { const [x, y, w, h] = o.box; const pts = [[x, y], [x + w, y], [x, y + h], [x + w, y + h]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]); const pad = 40 * dev;
    const x0 = Math.max(0, Math.floor(Math.min(...pts.map(p => p[0])) - pad)), y0 = Math.max(0, Math.floor(Math.min(...pts.map(p => p[1])) - pad));
    const x1 = Math.min(L.width, Math.ceil(Math.max(...pts.map(p => p[0])) + pad)), y1 = Math.min(L.height, Math.ceil(Math.max(...pts.map(p => p[1])) + pad));
    bx = x0; by = y0; bw = x1 - x0; bh = y1 - y0; if (bw <= 0 || bh <= 0) return; }
  lg.setTransform(1, 0, 0, 1, 0, 0); lg.globalAlpha = 1; lg.globalCompositeOperation = 'source-over'; lg.clearRect(bx, by, bw, bh);
  const b = (o.boil ?? STOP.boil) * dev * (STOP.on ? 1 : 0), f = CUT_F;
  const jx = (hash(f * 13.1 + id * 7.7) - .5) * 2 * b, jy = (hash(f * 5.3 + id * 3.1) - .5) * 2 * b, jr = (hash(f * 2.7 + id * 11.3) - .5) * b * .0016 / dev;
  const cx = bx + bw / 2, cy = by + bh / 2;
  lg.translate(cx + jx, cy + jy); lg.rotate(jr); lg.translate(-cx, -cy); lg.transform(m.a, m.b, m.c, m.d, m.e, m.f);
  lg.save(); draw(lg); lg.restore();
  lg.setTransform(1, 0, 0, 1, 0, 0);
  if ((o.tex ?? 1) > 0) { lg.globalCompositeOperation = 'source-atop'; lg.globalAlpha = o.tex ?? 1; lg.fillStyle = lg.createPattern(TEX.fiber, 'repeat'); lg.fillRect(bx, by, bw, bh); lg.globalCompositeOperation = 'source-over'; lg.globalAlpha = 1; }
  // 2.5D-volumen: blød indre skygge nederst-højre + lys kant øverst-venstre (papiret buer lidt)
  const vol = (o.vol ?? STOP.vol) * (o.ew === 0 && o.vol === undefined ? 0 : 1);
  if (vol > 0) { const vs = (o.vs || 14) * dev;
    for (const [sx, sy, col, a] of [[-1, -1, '#000', vol], [1, 1, '#fff', vol * .45]]) {
      vg.setTransform(1, 0, 0, 1, 0, 0); vg.globalCompositeOperation = 'source-over'; vg.clearRect(bx, by, bw, bh); vg.fillStyle = col; vg.fillRect(bx, by, bw, bh);
      vg.globalCompositeOperation = 'destination-out'; vg.filter = `blur(${vs * .9}px)`; vg.drawImage(L, bx, by, bw, bh, bx + sx * vs, by + sy * vs, bw, bh); vg.filter = 'none';
      lg.globalCompositeOperation = 'source-atop'; lg.globalAlpha = a; lg.drawImage(V, bx, by, bw, bh, bx, by, bw, bh); lg.globalAlpha = 1; lg.globalCompositeOperation = 'source-over'; } }
  if (o.fog) { lg.globalCompositeOperation = 'source-atop'; lg.globalAlpha = o.fog[1]; lg.fillStyle = o.fog[0]; lg.fillRect(bx, by, bw, bh); lg.globalAlpha = 1; lg.globalCompositeOperation = 'source-over'; }
  sg.setTransform(1, 0, 0, 1, 0, 0); sg.globalCompositeOperation = 'source-over'; sg.clearRect(bx, by, bw, bh); sg.drawImage(L, bx, by, bw, bh, bx, by, bw, bh);
  sg.globalCompositeOperation = 'source-in'; sg.fillStyle = o.edge || STOP.edge; sg.fillRect(bx, by, bw, bh); sg.globalCompositeOperation = 'source-over';
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = o.alpha ?? 1; if (o.blur > .3) g.filter = `blur(${o.blur * dev}px)`;
  const ew = (o.ew ?? 2.4) * dev;
  if (o.sh !== false) { const [sb, sox, soy, sa] = o.sh || [16, 5, 9, .5]; g.shadowColor = `rgba(0,0,0,${sa})`; g.shadowBlur = sb * dev; g.shadowOffsetX = sox * dev; g.shadowOffsetY = soy * dev; g.drawImage(S, bx, by, bw, bh, bx, by, bw, bh); noShadow(g); }
  if (ew > 0) for (let k = 0; k < 8; k++) { const a = k / 8 * 6.283; g.drawImage(S, bx, by, bw, bh, bx + Math.cos(a) * ew, by + Math.sin(a) * ew, bw, bh); }
  g.drawImage(L, bx, by, bw, bh, bx, by, bw, bh);
  g.restore();
}
/* papirfibre: lyse fibre + mørke prikker på gennemsigtig baggrund (lægges oven på udklip) */
function makeFiber() { const c = mk(512, 512), g = c.getContext('2d');
  for (let i = 0; i < 9000; i++) { const v = Math.random() < .5; g.fillStyle = v ? `rgba(255,255,255,${Math.random() * .07})` : `rgba(0,0,0,${Math.random() * .08})`; g.fillRect(Math.random() * 512, Math.random() * 512, 1 + Math.random() * 2, 1 + Math.random() * 2); }
  for (let i = 0; i < 700; i++) { g.strokeStyle = Math.random() < .6 ? `rgba(255,255,255,${.03 + Math.random() * .07})` : `rgba(0,0,0,${.03 + Math.random() * .06})`; g.lineWidth = .6 + Math.random(); g.beginPath(); const x = Math.random() * 512, y = Math.random() * 512, a = Math.random() * 6.283, l = 6 + Math.random() * 22; g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a + .5) * l * .5, y + Math.sin(a + .5) * l * .5, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
  for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(0,0,0,${Math.random() * .035})`; g.beginPath(); g.ellipse(Math.random() * 512, Math.random() * 512, 20 + Math.random() * 60, 10 + Math.random() * 40, Math.random() * 3, 0, 7); g.fill(); }
  return c; }

/* ---------- forberedte teksturer ---------- */
const TEX = {};
function prepTextures() {
  // korn i 4 lag (halv opløsning)
  TEX.grain = [0, 1, 2, 3].map(k => { const c = mk(540, 960), g = c.getContext('2d'), id = g.createImageData(540, 960); for (let i = 0; i < id.data.length; i += 4) { const v = 128 + (Math.random() - .5) * 110; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; } g.putImageData(id, 0, 0); return c; });
  // slid-maske til tekst (pletter der skæres ud)
  { const c = mk(600, 600), g = c.getContext('2d'); for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(0,0,0,${.25 + Math.random() * .6})`; const r = Math.random() < .9 ? Math.random() * 1.6 + .4 : Math.random() * 4 + 1.5; g.beginPath(); g.arc(Math.random() * 600, Math.random() * 600, r, 0, 7); g.fill(); } for (let i = 0; i < 40; i++) { g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = Math.random() * 1.5 + .5; g.beginPath(); const x = Math.random() * 600, y = Math.random() * 600; g.moveTo(x, y); g.lineTo(x + (Math.random() - .5) * 60, y + (Math.random() - .5) * 8); g.stroke(); } TEX.wear = c; }
  // papir/puds-tekstur (lys støj til flader)
  { const c = mk(512, 512), g = c.getContext('2d'), id = g.createImageData(512, 512); for (let i = 0; i < id.data.length; i += 4) { const v = Math.random() * 255; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; } g.putImageData(id, 0, 0); g.globalCompositeOperation = 'source-over'; g.filter = 'blur(1.2px)'; g.drawImage(c, 0, 0); g.filter = 'none'; TEX.paper = c; }
  TEX.fiber = makeFiber();
  TEX.vig = mk(); { const g = TEX.vig.getContext('2d'); g.fillStyle = rg(g, W / 2, H * .48, H * .28, H * .78, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.55)']]); g.fillRect(0, 0, W, H); }
}
/* læg tekstur på en allerede tegnet flade (kald efter fill, med samme path som clip) */
function texture(g, alpha = .06, op = 'overlay') { const pat = g.createPattern(TEX.paper, 'repeat'); g.save(); g.globalAlpha = alpha; g.globalCompositeOperation = op; g.fillStyle = pat; g.fillRect(-4000, -4000, 9000, 9000); g.restore(); }
function texFill(g, fill, alpha = .07) { g.fillStyle = fill; g.fill(); g.save(); g.clip(); texture(g, alpha); g.restore(); }

/* ---------- fonte ---------- */
const FONTS = [['Anton', 'fonts/anton-latin-400-normal.woff2'], ['PlayI', 'fonts/playfair-display-latin-400-italic.woff2'], ['PlayIB', 'fonts/playfair-display-latin-700-italic.woff2'], ['Hand', 'fonts/caveat-latin-700-normal.woff2'], ['Slab', 'fonts/ultra-latin-400-normal.woff2'], ['Osw', 'fonts/oswald-latin-700-normal.woff2']];
async function loadFonts() { await Promise.all(FONTS.map(async ([n, u]) => { try { const f = new FontFace(n, `url(${u})`); await f.load(); document.fonts.add(f); } catch (e) { console.warn('font', n, e); } })); }

/* =====================================================================
   TEKST-SYSTEM
   CHUNKS = [ { w: [['YEAH',.6],['LA\'',.8],'/',['*HJERTET',1.4]], align:'C'|'L'|'R', y:250, end:3.3 } ]
   Præfikser:  ~ord = Playfair italic (små bogstaver)   ^ORD = stor creme (150 px)
               *ORD = rødt nøgleord (175 px)            !ORD = kæmpe (330 px), !*ORD = kæmpe rødt
   '/' = ny række. Tekstfarve vælges af scenens tc ('dark' tekst på lys baggrund, ellers creme).
   ===================================================================== */
let CHUNKS = [];
const TXT = { y: 250, lead: .03, normal: 88, big: 150, key: 172, huge: 330, it: 1.0 };
function parseWord(s) {
  let st = 'n', w = s;
  if (w.startsWith('!*')) { st = 'hk'; w = w.slice(2); } else if (w[0] === '!') { st = 'h'; w = w.slice(1); }
  else if (w[0] === '*') { st = 'k'; w = w.slice(1); } else if (w[0] === '^') { st = 'b'; w = w.slice(1); } else if (w[0] === '~') { st = 'i'; w = w.slice(1); }
  return { w, st };
}
function wordFont(st, rowBase) {
  const sz = st === 'h' || st === 'hk' ? TXT.huge : st === 'k' ? TXT.key : st === 'b' ? TXT.big : st === 'i' ? rowBase * TXT.it : TXT.normal;
  return { sz, font: st === 'i' ? `italic ${sz}px PlayI` : `${sz}px Anton` };
}
function layoutChunks() {
  const g = X;
  CHUNKS.forEach((ch, ci) => {
    const rows = [[]];
    ch.w.forEach(e => { if (e === '/') rows.push([]); else { const p = parseWord(e[0]); rows[rows.length - 1].push({ ...p, t: e[1] }); } });
    ch.t0 = Math.min(...rows.flat().map(w => w.t));
    let y = ch.y ?? TXT.y;
    ch.rows = rows.filter(r => r.length).map(r => {
      const base = Math.max(...r.map(w => w.st === 'i' ? TXT.normal : wordFont(w.st).sz));
      let x = 0; const gap = base * .22;
      r.forEach(w => { const f = wordFont(w.st, base); w.sz = f.sz; w.font = f.font; g.font = f.font; w.txt = w.st === 'i' ? w.w.toLowerCase() : w.w.toUpperCase(); w.wd = g.measureText(w.txt).width; w.x = x; x += w.wd + gap; });
      const width = x - gap, fit = Math.min(1, 960 / width);
      const lh = base * (base > 200 ? .9 : 1.02);
      y += lh * fit; const row = { words: r, width, fit, base: y, lh: lh * fit };
      return row;
    });
  });
  CHUNKS.forEach((ch, i) => { if (ch.end == null) ch.end = i < CHUNKS.length - 1 ? CHUNKS[i + 1].t0 - .02 : ch.t0 + 2; });
}
const tl = mk(W * SCALE, H * SCALE); const tg = tl.getContext('2d');
function drawText(t, tcAt) {
  tg.setTransform(1, 0, 0, 1, 0, 0); tg.clearRect(0, 0, tl.width, tl.height); tg.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  for (const ch of CHUNKS) {
    if (t < ch.t0 - TXT.lead - .01 || t > ch.end) continue;
    const out = seg(t, ch.end - .14, ch.end);           // udgang: grå + falmer + klemmes
    const dark = (ch.tc || tcAt(ch.t0)) === 'dark';
    for (const row of ch.rows) {
      const ax = ch.align === 'L' ? 70 : ch.align === 'R' ? W - 70 - row.width * row.fit : (W - row.width * row.fit) / 2;
      for (const w of row.words) {
        const lt = t - (w.t - TXT.lead); if (lt < 0) continue;
        const pIn = clamp(lt / .16);
        let sx = 1, sy = 1, a = 1, blur = 0;
        if (w.st === 'k' || w.st === 'hk') { const e = back(pIn, 2.2); sx = sy = lerp(1.55, 1, e); a = lerp(.25, 1, clamp(pIn * 1.6)); blur = (1 - pIn) * 10; }
        else if (w.st === 'h') { const e = back(pIn, 2.6); sx = sy = lerp(1.9, 1, e); a = clamp(pIn * 2); }
        else { const e = back(pIn, 1.4); sx = lerp(.25, 1, e); sy = lerp(1.25, 1, eo(pIn)); a = clamp(pIn * 2.5); }
        sy *= 1 - out * .25; a *= 1 - out;
        if (a <= 0) continue;
        const cx = ax + (w.x + w.wd / 2) * row.fit, by = row.base;
        tg.save(); tg.translate(cx, by - w.sz * row.fit * .35); tg.scale(sx * row.fit, sy * row.fit); tg.translate(0, w.sz * .35);
        tg.globalAlpha = a; tg.font = w.font; tg.textAlign = 'center'; tg.textBaseline = 'alphabetic';
        if (blur > .5) tg.filter = `blur(${blur.toFixed(1)}px)`;
        const red = w.st === 'k' || w.st === 'hk';
        // papirbogstaver: let rystelse pr. ord (stop-motion), lys papirkant, kastet skygge, mørk kontur
        const wi = (w.t * 100) | 0, bf = Math.floor(t * STOP.fps);
        if (STOP.on) { tg.rotate((hash(bf * 3.1 + wi) - .5) * .018); tg.translate((hash(bf * 1.7 + wi * 2) - .5) * 2.2, (hash(bf * 2.3 + wi * 5) - .5) * 2.2); }
        const k = w.sz / 150;
        let fill = red ? lg(tg, 0, -w.sz * .7, 0, 0, [[0, P.redL], [.55, P.red], [1, '#a81f22']]) : dark ? P.ink : P.cream;
        if (out > 0 && !red) fill = dark ? `rgba(26,24,23,${1 - out * .5})` : `rgb(${lerp(235, 120, out)},${lerp(229, 116, out)},${lerp(213, 110, out)})`;
        tg.lineJoin = 'round'; tg.miterLimit = 2;
        tg.shadowColor = dark && !red ? 'rgba(0,0,0,.35)' : 'rgba(0,0,0,.7)'; tg.shadowBlur = 10 * k + 4; tg.shadowOffsetX = 5 * k + 1; tg.shadowOffsetY = 9 * k + 2;
        tg.strokeStyle = STOP.edge; tg.lineWidth = Math.max(5, w.sz * .085); tg.strokeText(w.txt, 0, 0);
        tg.shadowColor = 'transparent'; tg.shadowBlur = 0; tg.shadowOffsetX = 0; tg.shadowOffsetY = 0;
        if (!dark || red) { tg.strokeStyle = red ? '#3a0d0d' : P.ink; tg.lineWidth = Math.max(2.5, w.sz * .03); tg.strokeText(w.txt, 0, 0); }
        tg.fillStyle = fill;
        tg.fillText(w.txt, 0, 0);
        tg.restore(); tg.filter = 'none';
      }
    }
  }
  // slid/grunge: skær pletter ud af teksten
  tg.save(); tg.globalCompositeOperation = 'destination-out'; tg.globalAlpha = .3; tg.fillStyle = tg.createPattern(TEX.wear, 'repeat'); tg.fillRect(0, 0, W, H); tg.restore();
  return tl;
}

/* =====================================================================
   SCENER OG OVERGANGE
   SCENES = [ { t:0, tc:'dark'|'light', draw:(g,t,lt)=>{}, tr: TR.x(...) } ]
   Scene i varer fra SCENES[i].t til SCENES[i+1].t. tr = overgang IND i scenen,
   kører i [t, t+tr.d] hvor begge scener tegnes (forrige får fortsat sin tid).
   ===================================================================== */
let SCENES = [];
const bufA = mk(W * SCALE, H * SCALE), bufB = mk(W * SCALE, H * SCALE), ga = bufA.getContext('2d'), gb = bufB.getContext('2d');
function sceneIdx(t) { let i = 0; while (i < SCENES.length - 1 && t >= SCENES[i + 1].t) i++; return i; }
function tcAt(t) { const s = SCENES[sceneIdx(t)]; return s.tcf ? s.tcf(t) : s.tc; }
function drawScene(g, i, t) { const s = SCENES[i]; if (window.cam3Reset) cam3Reset(); g.save(); s.draw(g, t, t - s.t); g.restore(); }
function into(buf, gx, i, t) { gx.setTransform(1, 0, 0, 1, 0, 0); gx.clearRect(0, 0, buf.width, buf.height); gx.setTransform(SCALE, 0, 0, SCALE, 0, 0); drawScene(gx, i, t); return buf; }
const TR = {
  /* zoom gennem et punkt: gammel scene zoomes ind mod (x,y) til den fylder, ny scene vokser ud af punktet.
     clip(g) (valgfri) = formen der "bliver" til den nye scene (fx et nøglehul, en dør, et hjerte) */
  zoom: (d, x, y, o = {}) => ({ d, f(g, p, A, B, t) {
    const e = eio(p), zA = Math.pow(o.k || 9, e);
    g.save(); g.translate(x, y); g.scale(zA, zA); g.translate(-x, -y); g.drawImage(A(), 0, 0, W, H); g.restore();
    const s = lerp(o.s0 || .12, 1, e), a = clamp(p * 3);
    g.save(); g.globalAlpha = a; g.translate(lerp(x, W / 2, e), lerp(y, H / 2, e)); g.scale(s, s); g.translate(-W / 2, -H / 2);
    if (o.clip && p < .98) { g.save(); o.clip(g, p); g.clip(); g.drawImage(B(), 0, 0, W, H); g.restore(); } else g.drawImage(B(), 0, 0, W, H);
    g.restore();
  } }),
  /* zoom UD: ny scene starter forstørret på (x,y) og trækker sig tilbage (fx fra en detalje til total) */
  zoomOut: (d, x, y, k = 6) => ({ d, f(g, p, A, B) { const e = eio(p), z = Math.pow(k, 1 - e); g.drawImage(A(), 0, 0, W, H); g.save(); g.globalAlpha = clamp(p * 4); g.translate(x, y); g.scale(z, z); g.translate(-x, -y); g.drawImage(B(), 0, 0, W, H); g.restore(); } }),
  /* sideløbende panorering: begge scener ligger side om side, kameraet glider */
  slide: (d, dir = 1, vertical = false) => ({ d, f(g, p, A, B) { const e = eio(p), o = (vertical ? H : W) * e * dir; if (vertical) { g.drawImage(A(), 0, -o, W, H); g.drawImage(B(), 0, (vertical ? H : W) * dir - o, W, H); } else { g.drawImage(A(), -o, 0, W, H); g.drawImage(B(), W * dir - o, 0, W, H); } } }),
  /* dør-wipe: en dør (farve col) svinger ind foran og åbner til ny scene */
  door: (d, col = P.red) => ({ d, f(g, p, A, B) { const close = seg(p, 0, .45), open = seg(p, .55, 1); g.drawImage(p < .5 ? A() : B(), 0, 0, W, H); const wd = p < .5 ? W * eo(close) : W * (1 - eio(open)); g.save(); shadow(g, 60, -20, 0, 'rgba(0,0,0,.6)'); g.fillStyle = col; g.fillRect(0, 0, wd, H); noShadow(g); g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(wd * .08, H * .06, wd * .84, H * .4); g.fillRect(wd * .08, H * .52, wd * .84, H * .42); g.fillStyle = P.bone; g.beginPath(); g.arc(wd * .88, H * .5, Math.max(1, wd * .03), 0, 7); g.fill(); g.restore(); } }),
  /* forgrunds-objekt fejer forbi (tog, søjle, bus): drawObj(g, x) tegner objektet med venstre kant x; skift sker bag det */
  wipeObj: (d, drawObj, objW = W * 1.4) => ({ d, f(g, p, A, B) { const x = lerp(W, -objW, p); const cut = x + objW / 2; g.drawImage(B(), 0, 0, W, H); g.save(); g.beginPath(); g.rect(cut, 0, W, H); g.clip(); g.drawImage(A(), 0, 0, W, H); g.restore(); drawObj(g, x, p); } }),
  /* iris: cirkel lukker (til sort) og åbner (ny scene) omkring (x,y) */
  iris: (d, x = W / 2, y = H / 2) => ({ d, f(g, p, A, B) { const big = Math.hypot(W, H); g.fillStyle = P.ink; g.fillRect(0, 0, W, H); const r = p < .5 ? big * (1 - eio(p * 2)) : big * eio((p - .5) * 2); g.save(); g.beginPath(); g.arc(x, y, Math.max(.1, r), 0, 7); g.clip(); g.drawImage(p < .5 ? A() : B(), 0, 0, W, H); g.restore(); } }),
  /* blæk/blod-oversvømmelse fra et punkt */
  flood: (d, x, y, col = P.red) => ({ d, f(g, p, A, B) { const big = Math.hypot(W, H) * 1.1, r1 = big * ei(clamp(p * 1.4)), r2 = big * eio(seg(p, .45, 1)); g.drawImage(A(), 0, 0, W, H); g.save(); blob(g, x, y, r1, 11, 7); g.fillStyle = col; g.fill(); g.restore(); if (r2 > 0) { g.save(); blob(g, x, y, r2, 9, 3); g.clip(); g.drawImage(B(), 0, 0, W, H); g.restore(); } } }),
  /* kort sort dip */
  dip: (d) => ({ d, f(g, p, A, B) { g.drawImage(p < .5 ? A() : B(), 0, 0, W, H); g.fillStyle = `rgba(20,18,17,${1 - Math.abs(p - .5) * 2})`; g.fillRect(0, 0, W, H); } }),
  /* knus: ny scene bag splinter der falder */
  shatter: (d, x = W / 2, y = H / 2) => ({ d, f(g, p, A, B) { g.drawImage(B(), 0, 0, W, H); const n = 14; for (let i = 0; i < n; i++) { const a0 = i / n * 6.283, a1 = (i + 1) / n * 6.283, R = 2400; const fall = ei(clamp(p * 1.3 - hash(i) * .3)); g.save(); g.translate((hash(i + 3) - .5) * 300 * fall, 2200 * fall); g.translate(x, y); g.rotate((hash(i + 7) - .5) * fall * 1.2); g.translate(-x, -y); g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a0) * R, y + Math.sin(a0) * R); g.lineTo(x + Math.cos(a1) * R, y + Math.sin(a1) * R); g.closePath(); g.clip(); g.drawImage(A(), 0, 0, W, H); g.strokeStyle = P.paper; g.lineWidth = 4; g.stroke(); g.restore(); } } }),
  cut: () => ({ d: 0 })
};
function blob(g, x, y, r, n = 9, seed = 1) { g.beginPath(); for (let i = 0; i <= n * 4; i++) { const a = i / (n * 4) * 6.283, k = 1 + .12 * Math.sin(a * 3 + seed) + .08 * Math.sin(a * 7 + seed * 2) + .05 * Math.sin(a * 13 + seed); const px = x + Math.cos(a) * r * k, py = y + Math.sin(a) * r * k; i ? g.lineTo(px, py) : g.moveTo(px, py); } g.closePath(); }

/* ---------- post: korn, vignette, glimt ---------- */
let FLASH = [];   // [t, farve, styrke, henfald]
function post(g, t) {
  for (const [ft, col, s, dec] of FLASH) { const k = pulse(t, ft, dec) * s; if (k > 0) { g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = k; g.fillStyle = col; g.fillRect(0, 0, W, H); g.restore(); } }
  g.save(); g.globalCompositeOperation = 'multiply'; g.globalAlpha = .55; g.drawImage(TEX.vig, 0, 0); g.restore();
  g.save(); g.fillStyle = g.createPattern(TEX.fiber, 'repeat'); g.globalAlpha = .8; g.fillRect(0, 0, W, H); g.restore();
  g.save(); g.globalCompositeOperation = 'overlay'; g.globalAlpha = .12; g.drawImage(TEX.grain[Math.floor(t * 24) % 4], 0, 0, W, H); g.restore();
}

/* ---------- hovedløkke ---------- */
let TOTAL = 10;
function renderAt(t) {
  const t0 = t; CUT_F = Math.floor(t * STOP.fps + 1e-6);
  if (STOP.on) t = CUT_F / STOP.fps;                     // scenerne animeres på toere (stop-motion)
  X.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  const i = sceneIdx(t), s = SCENES[i];
  const tr = s.tr, inTr = tr && tr.d && i > 0 && t < s.t + tr.d;
  X.fillStyle = P.ink; X.fillRect(0, 0, W, H);
  if (inTr) {
    const p = clamp((t - s.t) / tr.d);
    let ca, cb; const A = () => ca || (ca = into(bufA, ga, i - 1, t)), B = () => cb || (cb = into(bufB, gb, i, t));
    X.save(); tr.f(X, p, A, B, t); X.restore();
  } else { X.save(); drawScene(X, i, t); X.restore(); }
  if (window.OVER) { X.save(); OVER(X, t); X.restore(); }
  X.drawImage(drawText(t0, tcAt), 0, 0, W, H);
  post(X, t0);
}
const E = {
  async start() {
    await loadFonts(); prepTextures(); layoutChunks();
    window.TOTAL = TOTAL;
    const qt = Q.get('t'); renderAt(qt != null ? +qt : 0);
    if (Q.get('play') != null) { const t0 = performance.now(); const loop = () => { renderAt(((performance.now() - t0) / 1000) % TOTAL); requestAnimationFrame(loop); }; loop(); }
    window.ready = true;
  }
};
window.renderAt = renderAt;

/* =====================================================================
   FIGUR- OG REKVISIT-KIT (flad retro-stil: fladefarver, blød kastet skygge,
   én lyskilde, cremefarvet hud, rød som eneste accent)
   ===================================================================== */
/* blød kastet skygge under/bag et objekt */
function castShadow(g, x, y, rx, ry, a = .35) { g.save(); g.fillStyle = rg(g, x, y, 0, rx, [[0, `rgba(0,0,0,${a})`], [1, 'rgba(0,0,0,0)']]); g.translate(x, y); g.scale(1, ry / rx); g.translate(-x, -y); g.beginPath(); g.arc(x, y, rx, 0, 7); g.fill(); g.restore(); }

/* pendellampe + lyskegle. on 0..1 */
function lamp(g, x, y, s = 1, len = 900, spread = 1, on = 1, col = '255,246,226') {
  g.save();
  if (on > 0) { g.globalCompositeOperation = 'screen'; const w0 = 70 * s, w1 = 380 * s * spread; g.fillStyle = lg(g, 0, y, 0, y + len, [[0, `rgba(${col},${.55 * on})`], [1, `rgba(${col},0)`]]); g.beginPath(); g.moveTo(x - w0, y + 40 * s); g.lineTo(x + w0, y + 40 * s); g.lineTo(x + w1, y + len); g.lineTo(x - w1, y + len); g.closePath(); g.fill(); g.globalCompositeOperation = 'source-over'; }
  g.fillStyle = P.ink; g.fillRect(x - 2 * s, y - 2000, 4 * s, 2000);
  g.beginPath(); g.moveTo(x - 20 * s, y - 20 * s); g.lineTo(x + 20 * s, y - 20 * s); g.lineTo(x + 85 * s, y + 42 * s); g.lineTo(x - 85 * s, y + 42 * s); g.closePath(); g.fillStyle = lg(g, x - 85 * s, 0, x + 85 * s, 0, [[0, P.char], [.6, P.g2], [1, P.ink]]); g.fill();
  if (on > 0) { g.fillStyle = `rgba(${col},${on})`; g.beginPath(); g.ellipse(x, y + 42 * s, 60 * s, 10 * s, 0, 0, 7); g.fill(); g.save(); g.globalCompositeOperation = 'screen'; g.fillStyle = rg(g, x, y + 46 * s, 0, 160 * s, [[0, `rgba(${col},${.7 * on})`], [1, `rgba(${col},0)`]]); g.fillRect(x - 200 * s, y - 120 * s, 400 * s, 340 * s); g.restore(); }
  g.restore();
}
/* spotlight-kegle ovenfra (stor creme trekant som i referencen) */
function spot(g, x, y0, y1, w0, w1, a = 1) { g.save(); g.fillStyle = lg(g, 0, y0, 0, y1, [[0, `rgba(240,233,215,${.95 * a})`], [1, `rgba(222,214,193,${.85 * a})`]]); g.beginPath(); g.moveTo(x - w0, y0); g.lineTo(x + w0, y0); g.lineTo(x + w1, y1); g.lineTo(x - w1, y1); g.closePath(); g.fill(); g.fillStyle = `rgba(232,224,204,${a})`; g.beginPath(); g.ellipse(x, y1, w1, w1 * .16, 0, 0, 7); g.fill(); g.restore(); }

/* dør. o: {col, frame, open(0..1), inside(g) , plate:'2.TV', peep:true, slot:true, knob:'R'} — (x,y)=øverste venstre hjørne */
function door(g, x, y, w, h, o = {}) {
  const fr = o.frameW ?? w * .09;
  g.save();
  // karm
  g.fillStyle = o.frame || P.cream; g.fillRect(x - fr, y - fr, w + fr * 2, h + fr);
  g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(x - fr, y - fr, fr * .25, h + fr);
  // åbning/interiør
  g.fillStyle = o.dark || P.ink; g.fillRect(x, y, w, h);
  if (o.inside) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); o.inside(g); g.restore(); }
  const op = o.open || 0;
  if (op < .999) {
    const pw = w * Math.cos(op * 1.45); // dørblad i perspektiv (hængsler i venstre side)
    const sk = h * .06 * op;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + pw, y - sk); g.lineTo(x + pw, y + h + sk); g.lineTo(x, y + h); g.closePath();
    shadow(g, 30, 10, 8, 'rgba(0,0,0,.35)'); g.fillStyle = o.col || P.red; g.fill(); noShadow(g);
    g.save(); g.clip(); texture(g, .07);
    const sx = pw / w;
    if (!o.flat) { g.strokeStyle = 'rgba(0,0,0,.2)'; g.lineWidth = 4; const pan = (yy, hh) => { g.strokeRect(x + w * .12 * sx, y + yy, w * .76 * sx, hh); g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(x + w * .12 * sx, y + yy, w * .76 * sx, hh * .12); }; pan(h * .07, h * .38); pan(h * .52, h * .4); }
    g.fillStyle = `rgba(0,0,0,${.35 * op})`; g.fillRect(x, y - sk, pw, h + sk * 2);
    if (o.plate) { const pw2 = w * .42 * sx, ph = h * .055; g.fillStyle = P.paper; g.fillRect(x + (w * .5 - w * .21) * sx, y + h * .2, pw2, ph); g.strokeStyle = P.g3; g.lineWidth = 3; g.strokeRect(x + (w * .5 - w * .21) * sx, y + h * .2, pw2, ph); g.fillStyle = P.ink; g.font = `${ph * .78}px Osw`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.save(); g.translate(x + w * .5 * sx, y + h * .2 + ph * .54); g.scale(Math.max(.05, sx), 1); g.fillText(o.plate, 0, 0); g.restore(); }
    if (o.peep) { const px = x + w * .5 * sx, py = y + h * .3; g.fillStyle = '#c9a44a'; g.beginPath(); g.ellipse(px, py, w * .045 * sx, w * .045, 0, 0, 7); g.fill(); g.fillStyle = P.ink; g.beginPath(); g.ellipse(px, py, w * .025 * sx, w * .025, 0, 0, 7); g.fill(); }
    if (o.slot) { g.fillStyle = P.g2; g.fillRect(x + w * .3 * sx, y + h * .62, w * .4 * sx, h * .025); g.fillStyle = P.ink; g.fillRect(x + w * .32 * sx, y + h * .628, w * .36 * sx, h * .01); }
    // greb
    g.fillStyle = P.g5; const kx = x + w * .86 * sx, ky = y + h * .52; g.fillRect(kx - w * .015, ky - h * .05, w * .03, h * .1); g.fillRect(kx - w * .1 * sx, ky - h * .008, w * .1 * sx, h * .016);
    g.restore();
  }
  g.restore();
}

/* hånd set ovenfra/forfra. pose: 'open' | 'fist' | 'point' | 'wave'. dir = vinkel (0 = fingre peger op). sleeve = ærmefarve, stripe = ærme-stribe */
function hand(g, x, y, s = 1, ang = 0, pose = 'open', o = {}) {
  g.save(); g.translate(x, y); g.rotate(ang); g.scale(s, s);
  const sk = o.skin || P.skin, skd = o.skinD || P.skinD;
  // ærme
  g.fillStyle = o.sleeve || P.red; rr(g, -70, 120, 140, 900, 20); g.fill();
  if (o.cuff !== false) { g.fillStyle = o.cuffCol || P.ink; g.fillRect(-72, 120, 144, 26); g.fillStyle = 'rgba(255,255,255,.15)'; g.fillRect(-72, 150, 144, 8); }
  shadow(g, 18, 6, 10, 'rgba(0,0,0,.35)');
  g.fillStyle = sk;
  if (pose === 'fist') {
    rr(g, -78, -60, 156, 190, 42); g.fill(); noShadow(g);
    g.fillStyle = skd; for (let i = 0; i < 4; i++) { rr(g, -74 + i * 38, -62, 34, 56, 16); g.fill(); }
    g.fillStyle = sk; for (let i = 0; i < 4; i++) { rr(g, -72 + i * 38, -58, 30, 50, 14); g.fill(); }
    g.strokeStyle = skd; g.lineWidth = 4; g.beginPath(); g.moveTo(-60, 10); g.quadraticCurveTo(0, 30, 60, 4); g.stroke();
    g.fillStyle = sk; rr(g, -86, -8, 70, 46, 22); g.fill(); g.strokeStyle = skd; g.stroke();
  } else {
    rr(g, -72, -30, 144, 160, 40); g.fill();
    const fingers = pose === 'point' ? [1, 0, 0, 0] : [1, 1, 1, 1];
    const len = [150, 170, 160, 128], fx = [-58, -20, 18, 54];
    fingers.forEach((on, i) => { const L = on ? len[i] : 46; const sp = pose === 'wave' ? (i - 1.5) * .12 : (i - 1.5) * .05; g.save(); g.translate(fx[i] + 1, -18); g.rotate(sp); rr(g, -17, -L, 34, L + 20, 17); g.fill(); g.restore(); });
    noShadow(g);
    g.save(); g.translate(-70, 50); g.rotate(-.9 + (pose === 'wave' ? -.2 : 0)); rr(g, -18, -110, 38, 120, 19); g.fillStyle = sk; g.fill(); g.restore();
    g.strokeStyle = skd; g.lineWidth = 3; g.beginPath(); g.moveTo(-40, 60); g.quadraticCurveTo(0, 80, 40, 40); g.stroke();
    g.fillStyle = 'rgba(255,255,255,.18)'; for (let i = 0; i < 4; i++) if (fingers[i]) { rr(g, fx[i] - 8, -len[i] + 6, 10, len[i] * .5, 5); g.fill(); }
  }
  g.restore();
}

/* barnehoved forfra. o: {blink, look:[dx,dy], mouth:'o'|'flat'|'smile', hat:'beanie'|'hair', hatCol} */
function kidHead(g, x, y, s = 1, o = {}) {
  g.save(); g.translate(x, y); g.scale(s, s);
  // ører + hoved
  g.fillStyle = P.skinD; g.beginPath(); g.ellipse(-92, 10, 18, 28, 0, 0, 7); g.ellipse(92, 10, 18, 28, 0, 0, 7); g.fill();
  shadow(g, 14, 0, 8, 'rgba(0,0,0,.25)'); g.fillStyle = P.skin; g.beginPath(); g.ellipse(0, 0, 92, 108, 0, 0, 7); g.fill(); noShadow(g);
  g.save(); g.clip(); g.fillStyle = 'rgba(120,90,60,.18)'; g.beginPath(); g.ellipse(40, 30, 80, 110, 0, 0, 7); g.fill(); g.restore();
  // øjne
  const [lx, ly] = o.look || [0, 0], bl = o.blink || 0;
  [-38, 38].forEach(ex => {
    g.fillStyle = '#fbf8f0'; g.beginPath(); g.ellipse(ex, 6, 24, 27 * (1 - bl) + .5, 0, 0, 7); g.fill();
    if (bl < .7) { g.save(); g.beginPath(); g.ellipse(ex, 6, 24, 27 * (1 - bl), 0, 0, 7); g.clip(); g.fillStyle = '#3a2a20'; g.beginPath(); g.arc(ex + lx * 8, 9 + ly * 8, 16, 0, 7); g.fill(); g.fillStyle = P.ink; g.beginPath(); g.arc(ex + lx * 8, 9 + ly * 8, 8, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(ex + lx * 8 - 5, 3 + ly * 8, 5, 0, 7); g.fill(); g.restore(); }
    g.strokeStyle = P.ink; g.lineWidth = 4; g.beginPath(); g.ellipse(ex, 6, 24, 27 * (1 - bl) + .5, 0, Math.PI * 1.05, Math.PI * 1.95); g.stroke();
  });
  // bryn
  g.strokeStyle = P.ink; g.lineWidth = 6; g.lineCap = 'round'; const br = o.brow || 0; [-1, 1].forEach(k => { g.beginPath(); g.moveTo(k * 18, -30 - br * 6); g.lineTo(k * 56, -34 + br * 4); g.stroke(); });
  // næse + mund
  g.strokeStyle = P.skinD; g.lineWidth = 4; g.beginPath(); g.moveTo(2, 22); g.quadraticCurveTo(10, 44, -4, 48); g.stroke();
  g.fillStyle = '#8a4a3a';
  if (o.mouth === 'o') { g.beginPath(); g.ellipse(0, 72, 10, 12, 0, 0, 7); g.fill(); }
  else if (o.mouth === 'smile') { g.strokeStyle = '#8a4a3a'; g.lineWidth = 5; g.beginPath(); g.arc(0, 60, 20, .3, 2.84); g.stroke(); }
  else { g.strokeStyle = '#8a4a3a'; g.lineWidth = 5; g.beginPath(); g.moveTo(-14, 72); g.lineTo(14, 70); g.stroke(); }
  // hue / hår
  if (o.hat === 'hair') { g.fillStyle = P.ink; g.beginPath(); g.moveTo(-96, 0); g.quadraticCurveTo(-100, -118, 0, -116); g.quadraticCurveTo(100, -118, 96, 0); g.lineTo(86, -30); g.quadraticCurveTo(40, -60, -20, -46); g.quadraticCurveTo(-60, -50, -86, -30); g.closePath(); g.fill(); }
  else { const hc = o.hatCol || P.ink; g.fillStyle = hc; g.beginPath(); g.moveTo(-100, -30); g.quadraticCurveTo(-104, -132, 0, -134); g.quadraticCurveTo(104, -132, 100, -30); g.closePath(); g.fill(); g.fillStyle = 'rgba(255,255,255,.07)'; for (let i = -90; i < 90; i += 16) g.fillRect(i, -120, 6, 88); rr(g, -106, -52, 212, 36, 14); g.fillStyle = hc; g.fill(); g.fillStyle = 'rgba(255,255,255,.08)'; g.fill(); }
  g.restore();
}
/* barn forfra, hel krop. o: {arms:'down'|'shrug'|'wave'|'reach', walk(0..1 fase), hoodie, ...kidHead-opts} — (x,y) = fødder */
function kidFront(g, x, y, s = 1, o = {}) {
  g.save(); g.translate(x, y); g.scale(s, s);
  castShadow(g, 0, 0, 150, 26, .4);
  const ph = (o.walk || 0) * 6.283, st = o.walk != null ? Math.sin(ph) * 14 : 0;
  // ben
  g.fillStyle = o.pants || P.g2; rr(g, -58, -330 - st * .2, 52, 320 + st, 14); g.fill(); rr(g, 6, -330 + st * .2, 52, 320 - st, 14); g.fill();
  g.fillStyle = P.paper; rr(g, -70, -24 + st, 70, 30, 12); g.fill(); rr(g, 2, -24 - st, 70, 30, 12); g.fill(); g.fillStyle = P.g4; g.fillRect(-70, -2 + st, 70, 6); g.fillRect(2, -2 - st, 70, 6);
  // krop (hættetrøje)
  const hc = o.hoodie || P.red;
  shadow(g, 18, 0, 10, 'rgba(0,0,0,.3)'); g.fillStyle = hc; g.beginPath(); g.moveTo(-96, -310); g.lineTo(-88, -560); g.quadraticCurveTo(0, -600, 88, -560); g.lineTo(96, -310); g.closePath(); g.fill(); noShadow(g);
  g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(-96, -330, 192, 22); rr(g, -50, -430, 100, 56, 10); g.fill();
  g.strokeStyle = P.cream; g.lineWidth = 5; g.beginPath(); g.moveTo(-14, -560); g.lineTo(-18, -490); g.moveTo(14, -560); g.lineTo(18, -490); g.stroke();
  // arme
  const arm = (side, ang, len = 250) => { g.save(); g.translate(side * 92, -545); g.rotate(ang * side); g.fillStyle = hc; rr(g, -26, 0, 52, len, 24); g.fill(); g.fillStyle = 'rgba(0,0,0,.15)'; g.fillRect(-26, len - 30, 52, 12); g.fillStyle = P.skin; g.beginPath(); g.arc(0, len + 18, 26, 0, 7); g.fill(); g.restore(); };
  const A = o.arms || 'down';
  if (A === 'shrug') { arm(-1, .9, 200); arm(1, .9, 200); }
  else if (A === 'wave') { arm(-1, .08); arm(1, 2.6, 220); }
  else if (A === 'reach') { arm(-1, .08); arm(1, 2.0, 240); }
  else { arm(-1, .08 + st * .004); arm(1, .08 - st * .004); }
  // hals + hoved
  g.fillStyle = P.skinD; g.fillRect(-26, -610, 52, 50);
  kidHead(g, 0, -720, 1, o);
  g.restore();
}
/* barn bagfra (hue, hætte, evt. rygsæk) — (x,y) = skuldermidte */
function kidBack(g, x, y, s = 1, o = {}) {
  g.save(); g.translate(x, y); g.scale(s, s);
  g.fillStyle = o.hoodie || P.red; g.beginPath(); g.moveTo(-230, 500); g.lineTo(-200, 40); g.quadraticCurveTo(0, -20, 200, 40); g.lineTo(230, 500); g.closePath(); g.fill();
  g.fillStyle = 'rgba(0,0,0,.2)'; g.beginPath(); g.ellipse(0, 40, 130, 70, 0, 0, 3.14); g.fill();
  if (o.bag) { g.fillStyle = P.redD; rr(g, -150, 90, 300, 330, 40); g.fill(); g.fillStyle = P.red; rr(g, -140, 80, 280, 320, 36); g.fill(); g.fillStyle = 'rgba(0,0,0,.25)'; rr(g, -110, 220, 220, 140, 20); g.fill(); g.fillStyle = P.paper; g.fillRect(-110, 140, 220, 16); }
  g.fillStyle = P.skinD; g.fillRect(-50, -80, 100, 90);
  g.fillStyle = P.skinD; g.beginPath(); g.ellipse(-104, -150, 20, 30, 0, 0, 7); g.ellipse(104, -150, 20, 30, 0, 0, 7); g.fill();
  g.fillStyle = P.skin; g.beginPath(); g.ellipse(0, -150, 102, 120, 0, 0, 7); g.fill();
  const hc = o.hatCol || P.ink; g.fillStyle = hc; g.beginPath(); g.moveTo(-108, -120); g.quadraticCurveTo(-112, -290, 0, -292); g.quadraticCurveTo(112, -290, 108, -120); g.closePath(); g.fill();
  g.fillStyle = 'rgba(255,255,255,.07)'; for (let i = -96; i < 96; i += 18) g.fillRect(i, -270, 7, 130);
  rr(g, -114, -150, 228, 40, 16); g.fillStyle = hc; g.fill(); g.fillStyle = 'rgba(255,255,255,.08)'; g.fill();
  g.restore();
}
/* voksen/kunstner forfra, halvtotal (x,y)=bryst-midte. o: {cap, hood, glasses, chain, mic, jacket, heart(0..1 glød), mouth(0..1), tank} */
function manFront(g, x, y, s = 1, o = {}) {
  g.save(); g.translate(x, y); g.scale(s, s);
  const jc = o.jacket || P.char;
  // krop: skuldre + to ærmer (ikke en kutte)
  shadow(g, 30, 0, 16, 'rgba(0,0,0,.4)');
  g.fillStyle = jc; g.beginPath(); g.moveTo(-250, 1100); g.lineTo(-240, 60); g.quadraticCurveTo(-200, -60, -100, -80); g.lineTo(100, -80); g.quadraticCurveTo(200, -60, 240, 60); g.lineTo(250, 1100); g.closePath(); g.fill(); noShadow(g);
  if (!o.tank) { [-1, 1].forEach(k => { g.save(); g.scale(k, 1); g.fillStyle = jc; g.beginPath(); g.moveTo(170, -50); g.quadraticCurveTo(300, -40, 320, 120); g.lineTo(350, 1100); g.lineTo(220, 1100); g.lineTo(215, 200); g.closePath(); g.fill(); g.strokeStyle = 'rgba(0,0,0,.45)'; g.lineWidth = 6; g.beginPath(); g.moveTo(220, 160); g.lineTo(225, 1100); g.stroke(); g.strokeStyle = 'rgba(255,255,255,.08)'; g.lineWidth = 10; g.beginPath(); g.moveTo(300, 60); g.quadraticCurveTo(330, 400, 335, 1100); g.stroke(); g.restore(); }); }
  if (o.tank) { g.fillStyle = P.skin; g.beginPath(); g.moveTo(-300, 1100); g.lineTo(-290, 40); g.quadraticCurveTo(-240, -60, -110, -80); g.lineTo(110, -80); g.quadraticCurveTo(240, -60, 290, 40); g.lineTo(300, 1100); g.fill(); g.fillStyle = P.ink; g.beginPath(); g.moveTo(-190, 1100); g.lineTo(-170, 0); g.quadraticCurveTo(0, 120, 170, 0); g.lineTo(190, 1100); g.fill(); }
  else { g.fillStyle = 'rgba(255,255,255,.06)'; for (let i = 0; i < 6; i++) g.fillRect(-320, 120 + i * 160, 640, 8); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(-6, -60, 12, 1160); g.fillStyle = o.inner || P.ink; g.beginPath(); g.moveTo(-90, -78); g.lineTo(0, 120); g.lineTo(90, -78); g.fill(); }
  if (o.chain) { g.strokeStyle = '#d9cfb4'; g.lineWidth = 7; g.setLineDash([10, 6]); g.beginPath(); g.moveTo(-80, -70); g.quadraticCurveTo(0, 110, 80, -70); g.stroke(); g.setLineDash([]); }
  if (o.heart != null) { const hx = 150, hy = 120, k = 1 + o.heart * .15; g.save(); g.translate(hx, hy); g.scale(k, k); if (o.heart > 0) { g.globalCompositeOperation = 'screen'; g.fillStyle = rg(g, 0, 0, 0, 160, [[0, `rgba(224,74,59,${.8 * o.heart})`], [1, 'rgba(224,74,59,0)']]); g.fillRect(-160, -160, 320, 320); g.globalCompositeOperation = 'source-over'; } heartPath(g, 0, 0, 62); g.fillStyle = P.red; g.fill(); g.fillStyle = P.ink; g.beginPath(); g.arc(0, -6, 9, 0, 7); g.fill(); g.fillRect(-4, -4, 8, 22); g.restore(); }
  // hals + hoved
  g.fillStyle = P.skinD; g.fillRect(-60, -170, 120, 110);
  if (o.hood) { g.fillStyle = jc; g.beginPath(); g.moveTo(-150, -40); g.quadraticCurveTo(-175, -330, -60, -400); g.quadraticCurveTo(0, -425, 60, -400); g.quadraticCurveTo(175, -330, 150, -40); g.quadraticCurveTo(0, 30, -150, -40); g.fill(); g.fillStyle = 'rgba(0,0,0,.4)'; g.beginPath(); g.ellipse(0, -235, 124, 160, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,255,255,.1)'; g.lineWidth = 8; g.beginPath(); g.ellipse(0, -235, 132, 168, 0, 3.6, 5.8); g.stroke(); }
  g.fillStyle = P.skin; g.beginPath(); g.ellipse(0, -250, 108, 140, 0, 0, 7); g.fill();
  g.save(); g.clip(); g.fillStyle = 'rgba(110,80,55,.22)'; g.beginPath(); g.ellipse(70, -230, 90, 160, 0, 0, 7); g.fill(); g.restore();
  // mund
  const m = o.mouth || 0; g.fillStyle = '#5a2a22'; g.beginPath(); g.ellipse(0, -160, 30, 6 + m * 26, 0, 0, 7); g.fill(); if (m > .3) { g.fillStyle = '#f3ede0'; g.fillRect(-24, -166 - m * 20, 48, 9); }
  g.strokeStyle = P.skinD; g.lineWidth = 5; g.beginPath(); g.moveTo(4, -250); g.quadraticCurveTo(16, -212, -6, -206); g.stroke();
  if (o.glasses !== false) { g.fillStyle = P.ink; rr(g, -98, -296, 86, 44, 10); g.fill(); rr(g, 12, -296, 86, 44, 10); g.fill(); g.fillRect(-14, -288, 28, 8); g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(-84, -290, 26, 6); g.fillRect(26, -290, 26, 6); }
  if (o.cap) { g.fillStyle = o.capCol || P.cream; g.beginPath(); g.moveTo(-118, -300); g.quadraticCurveTo(-120, -420, 0, -424); g.quadraticCurveTo(120, -420, 118, -300); g.closePath(); g.fill(); g.fillStyle = 'rgba(0,0,0,.12)'; g.beginPath(); g.moveTo(0, -424); g.quadraticCurveTo(70, -400, 118, -300); g.lineTo(60, -300); g.closePath(); g.fill(); g.fillStyle = o.capCol || P.cream; g.beginPath(); g.ellipse(0, -300, 150, 30, 0, 3.14, 6.283); g.fill(); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(-150, -302, 300, 6); g.fillStyle = P.ink; g.beginPath(); g.arc(0, -420, 8, 0, 7); g.fill(); }
  if (o.mic) { g.save(); g.translate(-40, 60); g.rotate(-.2); g.fillStyle = P.ink; rr(g, -18, -40, 36, 240, 16); g.fill(); g.fillStyle = P.g3; g.beginPath(); g.arc(0, -60, 44, 0, 7); g.fill(); g.strokeStyle = P.ink; g.lineWidth = 3; for (let i = -40; i <= 40; i += 12) { g.beginPath(); g.moveTo(i, -100); g.lineTo(i, -20); g.stroke(); g.beginPath(); g.moveTo(-44, -60 + i); g.lineTo(44, -60 + i); g.stroke(); } hand(g, 0, 70, .6, 0, 'fist', { sleeve: jc, cuff: false }); g.restore(); }
  g.restore();
}
/* profilhoved (vendt mod højre ved dir=1). o: {kid, cap, beanie, glasses, mouth(0..1), col (hudfarve), sil(silhuet)} — (x,y) = hovedmidte */
function profile(g, x, y, s = 1, dir = 1, o = {}) {
  g.save(); g.translate(x, y); g.scale(s * dir, s);
  const sk = o.sil ? P.ink : (o.col || P.skin);
  g.fillStyle = o.body || P.char; g.beginPath(); g.moveTo(-260, 700); g.quadraticCurveTo(-250, 260, -60, 200); g.lineTo(120, 220); g.quadraticCurveTo(260, 300, 280, 700); g.fill();
  g.fillStyle = sk; g.fillRect(-60, 120, 130, 120);
  g.beginPath(); g.moveTo(-120, 0); g.quadraticCurveTo(-120, -190, 30, -190); g.quadraticCurveTo(150, -190, 150, -40); g.lineTo(178, 10); g.quadraticCurveTo(184, 24, 160, 30); g.lineTo(156, 64);
  const m = o.mouth || 0; g.lineTo(166, 80); g.lineTo(152 - m * 12, 92 + m * 8); g.lineTo(160, 104 + m * 10); g.quadraticCurveTo(150, 150, 90, 160); g.quadraticCurveTo(-60, 170, -110, 80); g.closePath(); g.fill();
  if (!o.sil) { g.fillStyle = 'rgba(110,80,55,.2)'; g.beginPath(); g.ellipse(-40, 10, 70, 110, 0, 0, 7); g.fill(); g.fillStyle = P.skinD; g.beginPath(); g.ellipse(-20, 0, 26, 36, 0, 0, 7); g.fill(); if (!o.glasses) { g.fillStyle = P.ink; g.beginPath(); g.ellipse(96, -30, 9, o.blink ? 1 : 12, 0, 0, 7); g.fill(); } }
  if (o.glasses) { g.fillStyle = P.ink; rr(g, 60, -56, 110, 42, 8); g.fill(); g.fillRect(-20, -46, 90, 10); }
  if (o.beanie) { g.fillStyle = o.hatCol || P.ink; g.beginPath(); g.moveTo(-132, -20); g.quadraticCurveTo(-140, -230, 30, -234); g.quadraticCurveTo(170, -230, 160, -60); g.closePath(); g.fill(); rr(g, -136, -80, 300, 44, 16); g.fill(); }
  if (o.cap) { g.fillStyle = o.capCol || P.cream; g.beginPath(); g.moveTo(-128, -60); g.quadraticCurveTo(-130, -240, 30, -240); g.quadraticCurveTo(160, -236, 160, -70); g.closePath(); g.fill(); g.fillStyle = 'rgba(0,0,0,.12)'; g.beginPath(); g.moveTo(-128, -60); g.quadraticCurveTo(-130, -200, -10, -236); g.lineTo(-60, -60); g.fill(); g.fillStyle = o.capCol || P.cream; g.beginPath(); g.moveTo(150, -80); g.quadraticCurveTo(260, -90, 300, -60); g.lineTo(150, -54); g.closePath(); g.fill(); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(-130, -64, 290, 8); }
  if (o.hood) { g.fillStyle = o.body || P.char; g.beginPath(); g.moveTo(-200, 260); g.quadraticCurveTo(-240, -300, 40, -290); g.quadraticCurveTo(170, -280, 190, -150); g.quadraticCurveTo(80, -230, -40, -170); g.quadraticCurveTo(-160, -60, -40, 220); g.closePath(); g.fill(); }
  g.restore();
}
function heartPath(g, x, y, r) { g.beginPath(); g.moveTo(x, y + r * .95); g.bezierCurveTo(x - r * 1.6, y - r * .1, x - r * .8, y - r * 1.25, x, y - r * .45); g.bezierCurveTo(x + r * .8, y - r * 1.25, x + r * 1.6, y - r * .1, x, y + r * .95); g.closePath(); }

/* generisk pengeseddel (ikke en kopi af en rigtig seddel) */
function note(g, x, y, s = 1, ang = 0, val = '1000') {
  g.save(); g.translate(x, y); g.rotate(ang); g.scale(s, s);
  shadow(g, 10, 3, 6, 'rgba(0,0,0,.35)'); g.fillStyle = '#efd9d2'; g.fillRect(-180, -88, 360, 176); noShadow(g);
  g.fillStyle = '#e7c4bb'; g.fillRect(-170, -78, 340, 156);
  g.strokeStyle = '#c6584e'; g.lineWidth = 3; g.strokeRect(-164, -72, 328, 144);
  g.fillStyle = '#c6584e'; g.font = '700 46px Osw'; g.textAlign = 'left'; g.textBaseline = 'top'; g.fillText(val, -156, -66);
  g.font = '700 18px Osw'; g.fillText('KRONER', -156, -14); g.fillStyle = 'rgba(198,88,78,.35)'; g.beginPath(); g.arc(90, 4, 52, 0, 7); g.fill();
  g.strokeStyle = 'rgba(160,70,60,.5)'; g.lineWidth = 2; for (let i = 0; i < 6; i++) { g.beginPath(); g.moveTo(-156, 30 + i * 7); g.lineTo(10, 30 + i * 7); g.stroke(); }
  g.restore();
}
/* bundt sedler set fra siden (stak) – n lag */
function stack(g, x, y, w, n, o = {}) {
  for (let i = 0; i < n; i++) { const yy = y - i * 16; g.fillStyle = i % 2 ? '#e8cdc4' : '#efdcd5'; g.fillRect(x - w / 2, yy - 16, w, 15); g.fillStyle = '#c6584e'; g.fillRect(x - 24, yy - 16, 48, 15); g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(x - w / 2, yy - 2, w, 2); }
  if (o.label) { g.fillStyle = '#7c1b1b'; g.font = '700 11px Osw'; g.textAlign = 'center'; for (let i = 0; i < n; i++) g.fillText('10.000', x, y - i * 16 - 5); }
}
/* bygning (blok) med vinduesgitter. lit(i,j) → 0..1 */
function block(g, x, y, w, h, rows, cols, lit = () => 0, o = {}) {
  g.fillStyle = o.col || P.g1; g.fillRect(x, y, w, h);
  g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); texture(g, .05); g.restore();
  const rh = h / rows, cw = w / cols;
  for (let i = 0; i < rows; i++) { g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(x, y + i * rh + rh * .82, w, rh * .07); for (let j = 0; j < cols; j++) { const L = lit(i, j), wx = x + j * cw + cw * .18, wy = y + i * rh + rh * .2, ww = cw * .64, wh = rh * .52; g.fillStyle = P.ink; g.fillRect(wx - 4, wy - 4, ww + 8, wh + 8); g.fillStyle = L > 0 ? `rgba(236,226,198,${.2 + .8 * L})` : P.char; g.fillRect(wx, wy, ww, wh); if (L > 0) { g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(wx + ww * .48, wy, ww * .04, wh); } } }
}
/* cykel fra siden (x,y = mellem hjulene, ved jorden) */
function bike(g, x, y, s = 1, rot = 0, col = P.red) {
  g.save(); g.translate(x, y); g.scale(s, s); g.lineWidth = 8; g.strokeStyle = P.ink;
  [-110, 110].forEach(wx => { g.beginPath(); g.arc(wx, -70, 70, 0, 7); g.stroke(); g.save(); g.translate(wx, -70); g.rotate(rot); g.lineWidth = 2; for (let k = 0; k < 6; k++) { g.rotate(1.047); g.beginPath(); g.moveTo(0, 0); g.lineTo(66, 0); g.stroke(); } g.restore(); });
  g.strokeStyle = col; g.lineWidth = 10; g.lineJoin = 'round'; g.beginPath(); g.moveTo(-110, -70); g.lineTo(-20, -70); g.lineTo(60, -170); g.lineTo(-50, -170); g.lineTo(-20, -70); g.moveTo(-50, -170); g.lineTo(-110, -70); g.moveTo(60, -170); g.lineTo(110, -70); g.moveTo(60, -170); g.lineTo(50, -210); g.stroke();
  g.strokeStyle = P.ink; g.lineWidth = 8; g.beginPath(); g.moveTo(30, -214); g.lineTo(80, -214); g.moveTo(-70, -190); g.lineTo(-30, -190); g.stroke();
  g.restore();
}
/* bil fra siden (generisk sedan, ingen logo). (x,y) = midt ved jorden */
function car(g, x, y, s = 1, o = {}) {
  g.save(); g.translate(x, y); g.scale(s, s);
  castShadow(g, 0, 0, 330, 22, .5);
  g.fillStyle = o.col || '#141313'; g.beginPath(); g.moveTo(-330, -40); g.lineTo(-326, -110); g.quadraticCurveTo(-300, -140, -200, -146); g.lineTo(-130, -220); g.quadraticCurveTo(-40, -244, 90, -228); g.lineTo(190, -150); g.quadraticCurveTo(310, -140, 326, -100); g.lineTo(332, -40); g.closePath(); g.fill();
  g.fillStyle = P.g3; g.beginPath(); g.moveTo(-112, -208); g.quadraticCurveTo(-40, -230, 80, -216); g.lineTo(160, -152); g.lineTo(-180, -152); g.closePath(); g.fill(); g.fillStyle = 'rgba(255,255,255,.18)'; g.beginPath(); g.moveTo(-80, -210); g.lineTo(-40, -212); g.lineTo(-110, -154); g.lineTo(-150, -154); g.fill();
  g.fillStyle = o.col || '#141313'; g.fillRect(-10, -222, 16, 72);
  g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(-320, -112, 640, 6);
  g.fillStyle = '#f2e6c4'; g.fillRect(300, -112, 26, 16); g.fillStyle = P.red; g.fillRect(-330, -112, 20, 18);
  [-210, 210].forEach(wx => { g.fillStyle = P.ink; g.beginPath(); g.arc(wx, -40, 56, 0, 7); g.fill(); g.fillStyle = P.g4; g.beginPath(); g.arc(wx, -40, 30, 0, 7); g.fill(); g.fillStyle = P.g2; g.beginPath(); g.arc(wx, -40, 12, 0, 7); g.fill(); });
  g.restore();
}
/* knallert fra siden */
function scooter(g, x, y, s = 1, col = P.cream) {
  g.save(); g.translate(x, y); g.scale(s, s);
  [-100, 100].forEach(wx => { g.fillStyle = P.ink; g.beginPath(); g.arc(wx, -46, 46, 0, 7); g.fill(); g.fillStyle = P.g4; g.beginPath(); g.arc(wx, -46, 18, 0, 7); g.fill(); });
  g.fillStyle = col; g.beginPath(); g.moveTo(-150, -70); g.quadraticCurveTo(-150, -170, -60, -160); g.lineTo(40, -90); g.lineTo(70, -90); g.lineTo(90, -230); g.lineTo(110, -230); g.lineTo(130, -70); g.closePath(); g.fill();
  g.fillStyle = P.ink; rr(g, -150, -190, 120, 30, 12); g.fill(); g.fillRect(60, -244, 80, 12);
  g.restore();
}
/* radielle streger (burst) omkring et punkt */
function burst(g, x, y, r0, r1, n, col = P.cream, lw = 8, rot = 0, p = 1) {
  g.save(); g.strokeStyle = col; g.lineWidth = lw; g.lineCap = 'butt';
  for (let i = 0; i < n; i++) { const a = rot + i / n * 6.283 + hash(i) * .15, l0 = r0 + hash(i + 9) * 40, l1 = lerp(l0, r1 + hash(i + 5) * 60, p); g.beginPath(); g.moveTo(x + Math.cos(a) * l0, y + Math.sin(a) * l0); g.lineTo(x + Math.cos(a) * l1, y + Math.sin(a) * l1); g.stroke(); }
  g.restore();
}
/* små røde slag-streger omkring et punkt (impact), k = 0..1 styrke */
function impact(g, x, y, r, k, col = P.red, n = 8, seed = 1) { if (k <= 0) return; g.save(); g.strokeStyle = col; g.lineWidth = 7; g.globalAlpha = clamp(k * 1.5); for (let i = 0; i < n; i++) { const a = i / n * 6.283 + hash(i + seed) * .5, d = r * (1.1 + (1 - k) * .5); g.beginPath(); g.moveTo(x + Math.cos(a) * d, y + Math.sin(a) * d); g.lineTo(x + Math.cos(a) * (d + 40 * k), y + Math.sin(a) * (d + 40 * k)); g.stroke(); } g.restore(); }
/* revne-net fra et punkt (glas/væg) */
function cracks(g, x, y, k, col = P.ink, seed = 3, lw = 6) { if (k <= 0) return; g.save(); g.strokeStyle = col; g.lineWidth = lw; g.lineJoin = 'miter'; for (let i = 0; i < 9; i++) { let a = i / 9 * 6.283 + hash(i + seed), px = x, py = y; g.beginPath(); g.moveTo(px, py); const L = 900 * k * (.5 + hash(i * 3 + seed) * .7); for (let j = 1; j <= 5; j++) { a += (hash(i * 11 + j + seed) - .5) * .7; px = x + Math.cos(a) * L * j / 5; py = y + Math.sin(a) * L * j / 5; g.lineTo(px, py); } g.stroke(); } g.restore(); }
/* mursten/fliser-mønster på en flade */
function tiles(g, x, y, w, h, tw, th, col = 'rgba(0,0,0,.08)', offset = true) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.strokeStyle = col; g.lineWidth = 3; for (let r = 0, yy = y; yy < y + h; r++, yy += th) { g.beginPath(); g.moveTo(x, yy); g.lineTo(x + w, yy); g.stroke(); for (let xx = x + (offset && r % 2 ? tw / 2 : 0); xx < x + w; xx += tw) { g.beginPath(); g.moveTo(xx, yy); g.lineTo(xx, yy + th); g.stroke(); } } g.restore(); }
/* stribet tapet */
function stripes(g, x, y, w, h, sw, col) { g.save(); g.fillStyle = col; for (let xx = x; xx < x + w; xx += sw * 2) g.fillRect(xx, y, sw, h); g.restore(); }
