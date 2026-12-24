// ============ blik-lag + blik-pass ============
// Hver form tegnes i 4 lag: lak-farve (colC), materiale (matC: R metal, G glans, B lys), højde (hC 1/2: pude-præg via
// indvendig blød kant) og skygge (shC 1/2: blød slagskygge ned/højre, nulstilles under formen selv).
const SPACE = { oy: 0, ty: 0 };           // oy: lodret forskydning af lærrederne (hjul-fasen), ty: teksturforskydning (hjulets position)
function clearLayers() {
  for (const c of [colx, matx]) { c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.filter = 'none'; }
  colx.clearRect(0, 0, RW, RH); matx.fillStyle = '#000'; matx.fillRect(0, 0, RW, RH);
  hx.setTransform(1, 0, 0, 1, 0, 0); hx.globalCompositeOperation = 'source-over'; hx.filter = 'none'; hx.globalAlpha = 1; hx.fillStyle = '#000'; hx.fillRect(0, 0, HW, HH);
  shx.setTransform(1, 0, 0, 1, 0, 0); shx.globalCompositeOperation = 'source-over'; shx.filter = 'none'; shx.globalAlpha = 1; shx.fillStyle = '#fff'; shx.fillRect(0, 0, HW, HH);
}
function lt(c, L, q = 1) {
  c.setTransform(SCALE / q, 0, 0, SCALE / q, 0, 0); c.translate(0, SPACE.oy);
  c.translate(L.x, L.y); if (L.a) c.rotate(L.a);
  const s = L.s || 1; if (s !== 1 || L.sy || L.sx || L.fx) c.scale(s * (L.sx || 1) * (L.fx ? -1 : 1), s * (L.sy || 1));
}
const sub = (L, x, y, a = 0, s = 1) => { const ca = Math.cos(L.a || 0), sa = Math.sin(L.a || 0), k = L.s || 1, kx = k * (L.sx || 1) * (L.fx ? -1 : 1), ky = k * (L.sy || 1);
  return { x: L.x + ca * x * kx - sa * y * ky, y: L.y + sa * x * kx + ca * y * ky, a: (L.a || 0) + a, s: k * s, sx: L.sx, sy: L.sy, fx: L.fx }; };
const g255 = v => Math.round(clamp(v) * 255);
// stier
const circ = (x, y, r) => c => { c.moveTo(x + r, y); c.arc(x, y, r, 0, TAU); };
const ell = (x, y, rx, ry, rot = 0) => c => { c.ellipse(x, y, rx, ry, rot, 0, TAU); };
const rect = (x, y, w, h) => c => { c.rect(x, y, w, h); };
const rrectP = (x, y, w, h, r) => c => { r = Math.min(r, w / 2, h / 2); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); };
const poly = pts => c => { c.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) c.lineTo(pts[i], pts[i + 1]); c.closePath(); };
const heartP = (x, y, s) => c => { c.moveTo(x, y + s * .9); c.bezierCurveTo(x - s * 1.3, y + s * .1, x - s * .9, y - s * .9, x, y - s * .35); c.bezierCurveTo(x + s * .9, y - s * .9, x + s * 1.3, y + s * .1, x, y + s * .9); c.closePath(); };
const starP = (x, y, R, r, n = 5, rot = -Math.PI / 2) => c => { for (let i = 0; i < n * 2; i++) { const a = rot + i * Math.PI / n, q = i % 2 ? r : R; i ? c.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q) : c.moveTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } c.closePath(); };
function fillP(c, p) { c.beginPath(); p(c); c.fill(); }
// ---- hoved-primitiv: en blikform ----
// o: col, h (højde 0..1), bev (kant-bredde), dep (hvor meget kanten falder), metal, gloss, emis, sh (skygge-afstand), alpha
function tin(L, p, o = {}) {
  const h = o.h ?? .45, bev = o.bev ?? 7, dep = o.dep ?? .3, al = o.alpha ?? 1;
  if (o.sh) {
    shx.save(); lt(shx, L, 2); shx.translate(o.sh * .55, o.sh); shx.globalCompositeOperation = 'multiply'; shx.filter = `blur(${Math.max(1, o.sh * .7 * SCALE / 2)}px)`;
    shx.globalAlpha = al; shx.fillStyle = `rgba(40,20,20,${o.sha ?? .55})`; fillP(shx, p); shx.restore();
  }
  shx.save(); lt(shx, L, 2); shx.globalAlpha = al; shx.fillStyle = '#fff'; fillP(shx, p); shx.restore();
  colx.save(); lt(colx, L); colx.globalAlpha = al; colx.fillStyle = o.col || P.cream; fillP(colx, p); colx.restore();
  matx.save(); lt(matx, L); matx.globalAlpha = al; matx.fillStyle = `rgb(${g255(o.metal || 0)},${g255(o.gloss ?? .6)},${g255(o.emis || 0)})`; fillP(matx, p); matx.restore();
  hx.save(); lt(hx, L, 2); hx.globalAlpha = al; hx.beginPath(); p(hx); hx.clip(); hx.fillStyle = `rgb(${g255(h)},0,0)`; hx.fill();
  if (bev > 0) { hx.filter = `blur(${Math.max(.5, bev * .55 * SCALE / 2)}px)`; hx.lineWidth = bev * 2; hx.lineJoin = 'round'; hx.strokeStyle = `rgb(${g255(h - dep)},0,0)`; hx.beginPath(); p(hx); hx.stroke(); }
  hx.restore();
}
// tryk (flad farve oven på blikket, ingen højde): fn(c) tegner med c.fillStyle/strokeStyle sat til farven
function ink(L, col, fn, o = {}) {
  colx.save(); lt(colx, L); colx.globalAlpha = o.alpha ?? 1; colx.fillStyle = col; colx.strokeStyle = col; colx.lineCap = 'round'; colx.lineJoin = 'round'; fn(colx); colx.restore();
  if (o.metal !== undefined || o.gloss !== undefined || o.emis) { const m = `rgb(${g255(o.metal || 0)},${g255(o.gloss ?? .6)},${g255(o.emis || 0)})`; matx.save(); lt(matx, L); matx.globalAlpha = o.alpha ?? 1; matx.fillStyle = m; matx.strokeStyle = m; matx.lineCap = 'round'; matx.lineJoin = 'round'; fn(matx); matx.restore(); }
}
// præg (hæver højden blødt, 'lighter'): linjer, bogstaver, nitter
function emb(L, fn, dh = .12, blur = 2) {
  hx.save(); lt(hx, L, 2); hx.globalCompositeOperation = 'lighter'; hx.filter = `blur(${Math.max(.4, blur * SCALE / 2)}px)`; const v = g255(dh); hx.fillStyle = `rgb(${v},0,0)`; hx.strokeStyle = `rgb(${v},0,0)`; hx.lineCap = 'round'; hx.lineJoin = 'round'; fn(hx); hx.restore();
}
// fordybning (sænker højden)
function deb(L, fn, dh = .12, blur = 2) {
  hx.save(); lt(hx, L, 2); hx.globalCompositeOperation = 'difference'; hx.filter = `blur(${Math.max(.4, blur * SCALE / 2)}px)`; const v = g255(dh); hx.fillStyle = `rgb(${v},0,0)`; hx.strokeStyle = `rgb(${v},0,0)`; hx.lineCap = 'round'; fn(hx); hx.restore();
}
function rivet(L, x, y, r = 7) { tin(sub(L, x, y), circ(0, 0, r), { col: '#d9dcdf', metal: .95, gloss: .9, h: .62, bev: r * .9, dep: .45, sh: 2 }); }
function bulb(L, x, y, r, on, col = '#ffd25e') {
  tin(sub(L, x, y), circ(0, 0, r + 4), { col: '#b8bcc2', metal: .9, gloss: .8, h: .5, bev: 3, dep: .2 });
  const k = clamp(on); tin(sub(L, x, y), circ(0, 0, r), { col: mixHex('#9a8452', col, .25 + .75 * k), metal: 0, gloss: .95, h: .75, bev: r * .9, dep: .5, emis: k });
}
// skygge alene (fx for ting, der svæver)
function shadowOnly(L, p, d = 10, a = .5) { shx.save(); lt(shx, L, 2); shx.translate(d * .55, d); shx.globalCompositeOperation = 'multiply'; shx.filter = `blur(${Math.max(1, d * .8 * SCALE / 2)}px)`; shx.fillStyle = `rgba(40,20,20,${a})`; fillP(shx, p); shx.restore(); }
// tekst som blikform (bogstaver = præget lak)
function tinText(L, str, font, col, o = {}) {
  const fn = c => { c.font = font; c.textAlign = o.align || 'center'; c.textBaseline = 'middle'; if (o.sp && 'letterSpacing' in c) c.letterSpacing = o.sp + 'px'; c.fillText(str, 0, 0); if (o.sp && 'letterSpacing' in c) c.letterSpacing = '0px'; };
  if (o.sh) { shx.save(); lt(shx, L, 2); shx.translate(o.sh * .55, o.sh); shx.globalCompositeOperation = 'multiply'; shx.filter = `blur(${Math.max(1, o.sh * .6 * SCALE / 2)}px)`; shx.fillStyle = 'rgba(40,20,20,.5)'; fn(shx); shx.restore(); }
  ink(L, col, fn, { gloss: o.gloss ?? .75, metal: o.metal || 0, emis: o.emis || 0 });
  emb(L, fn, o.dh ?? .14, o.blur ?? 2.5);
}

// ---------- blik-pass ----------
// Pixel for pixel: normal fra højde (+ blød bule), studie-lys (softbox oppe til venstre), lak = farve·(amb + diffus) +
// klar-lak-glans; blankt stål = miljø-refleks + børstning; slid: ridser nær kanter viser stål; halvtone-raster i lakken;
// pærer lyser. warp: hjul-tromle (lodret asin-warp + skygge mod top/bund) og bevægelses-uskarphed (blurV px).
const ENV = (rx, ry) => {
  const s1 = Math.exp(-((rx + .42) * (rx + .42) + (ry + .52) * (ry + .52)) / .012);   // softbox (skarp)
  const s2 = Math.exp(-((rx + .25) * (rx + .25) + (ry + .3) * (ry + .3)) / .09);       // bred glans
  const s3 = Math.exp(-((rx - .55) * (rx - .55) + (ry + .1) * (ry + .1)) / .02) * .35; // varm pære til højre
  return [s1, s2, s3];
};
const LX = -.45, LY = -.62, LZ = .64;
let COL, MAT, HD, SD;
function readLayers() {
  hfx.setTransform(1, 0, 0, 1, 0, 0); hfx.globalCompositeOperation = 'copy'; hfx.imageSmoothingEnabled = true; hfx.drawImage(hC, 0, 0, RW, RH);
  sfx.setTransform(1, 0, 0, 1, 0, 0); sfx.globalCompositeOperation = 'copy'; sfx.imageSmoothingEnabled = true; sfx.drawImage(shC, 0, 0, RW, RH);
  COL = colx.getImageData(0, 0, RW, RH).data; MAT = matx.getImageData(0, 0, RW, RH).data;
  HD = hfx.getImageData(0, 0, RW, RH).data; SD = sfx.getImageData(0, 0, RW, RH).data;
}
const OUT = oImg.data;
function shadePix(px, py, tx, ty, out) {
  // px, py: lærred-pixel (heltal, inden for), tx, ty: tekstur-koordinater (logiske enheder)
  const i = (py * RW + px) * 4;
  const a = COL[i + 3];
  const iL = (py * RW + Math.max(0, px - 1)) * 4, iR = (py * RW + Math.min(RW - 1, px + 1)) * 4, iU = (Math.max(0, py - 1) * RW + px) * 4, iD = (Math.min(RH - 1, py + 1) * RW + px) * 4;
  const k = 2.2 * SCALE;
  let nx = -(HD[iR] - HD[iL]) / 255 * k * 3.2, ny = -(HD[iD] - HD[iU]) / 255 * k * 3.2;
  const tk = (pmod(Math.floor(ty), TT) * TT + pmod(Math.floor(tx), TT));
  nx += WVX[tk] * .05; ny += WVY[tk] * .05;
  const nl = 1 / Math.sqrt(nx * nx + ny * ny + 1); nx *= nl; ny *= nl; const nz = nl;
  const diff = Math.max(0, nx * LX + ny * LY + nz * LZ);
  const rx = 2 * nx * nz, ry = 2 * ny * nz;
  const [s1, s2, s3] = ENV(rx, ry);
  const metal = MAT[i] / 255, gloss = MAT[i + 1] / 255, emis = MAT[i + 2] / 255;
  const edge = Math.min(1, Math.abs(HD[iR] - HD[iL]) / 255 * 9 + Math.abs(HD[iD] - HD[iU]) / 255 * 9);
  const scr = SCR[tk];
  const wear = clamp(edge * scr * 2.2 - .25) + (scr > .82 ? .35 : 0) * (1 - metal);
  const m = clamp(metal + wear * .8 * (1 - metal));
  const mot = MOT[tk];
  let r, g, b;
  if (a < 8) { r = 26; g = 14; b = 18; }
  else {
    // lak
    const cr = COL[i], cg = COL[i + 1], cb = COL[i + 2];
    // halvtone-raster (litografi): fint 45°-gitter, moduleret af lakkens mørke
    const u = (tx + ty) * .55, v = (tx - ty) * .55, dot = (Math.cos(u) * Math.cos(v));
    const lum = (cr * .3 + cg * .59 + cb * .11) / 255;
    const ht = 1 - .085 * (dot > lum * 1.6 - .8 ? 1 : 0) * (1 - lum * .5);
    const lit = (.4 + .72 * diff) * ht * (.95 + .1 * mot);
    const sp = (s1 * 1.1 + s2 * .35 + s3) * gloss * 255;
    const lr = cr * lit + sp, lg = cg * lit + sp * .97, lb = cb * lit + sp * .9;
    // blankt stål
    const st = STL[tk];
    const env = 70 + 150 * s2 + 330 * s1 + 120 * s3 + 60 * st + 40 * (.5 - ny);
    const sr = env * .96, sg = env * .98, sb = env * 1.04;
    r = lerp(lr, sr, m); g = lerp(lg, sg, m); b = lerp(lb, sb, m);
    if (emis > 0) { r += emis * 130; g += emis * 100; b += emis * 30; }
  }
  const sh = SD[i] / 255;
  out[0] = r * sh; out[1] = g * sh; out[2] = b * sh;
}
const _px = [0, 0, 0];
// region i logiske px; warp: hjul-tromle; blurV: uskarphed i lærred-px (lodret)
function tinPass(x0, y0, x1, y1, warp = null, keep = false) {
  const X0 = Math.max(0, Math.floor(x0 * SCALE)), X1 = Math.min(RW, Math.ceil(x1 * SCALE)), Y0 = Math.max(0, Math.floor(y0 * SCALE)), Y1 = Math.min(RH, Math.ceil(y1 * SCALE));
  for (let py = Y0; py < Y1; py++) {
    let fy = py, shade = 1, taps = 1, bl = 0;
    if (warp) {
      const yc = warp.yc * SCALE, R = warp.R * SCALE, d = clamp((py - yc) / R, -.999, .999);
      fy = yc + R * Math.asin(d) + warp.oy * SCALE; shade = .55 + .45 * Math.sqrt(1 - d * d);
      bl = warp.blur * SCALE; taps = bl > 1.5 ? Math.min(12, Math.ceil(bl / 5) + 1) : 1;
    }
    for (let px = X0; px < X1; px++) {
      if (keep && COL[(py * RW + px) * 4 + 3] < 8) continue;
      let r = 0, g = 0, b = 0;
      for (let k = 0; k < taps; k++) {
        const yy = taps > 1 ? fy + (k / (taps - 1) - .5) * bl : fy;
        const iy = Math.min(RH - 1, Math.max(0, Math.round(yy)));
        shadePix(px, iy, px / SCALE, iy / SCALE - SPACE.oy + SPACE.ty, _px);
        r += _px[0]; g += _px[1]; b += _px[2];
      }
      const o = (py * RW + px) * 4;
      OUT[o] = r / taps * shade; OUT[o + 1] = g / taps * shade; OUT[o + 2] = b / taps * shade; OUT[o + 3] = 255;
    }
  }
}
