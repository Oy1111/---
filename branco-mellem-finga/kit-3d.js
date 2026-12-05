/* kit-3d.js – 2.5D/3D-laget til lyric-advanced-video (kræver engine.js)
   Verden: x mod højre, y NEDAD, z ind i billedet. Standardkameraet står i z=-1400 med brændvidde 1400,
   så planet z=0 svarer 1:1 til skærmen (1080x1920) – almindelige 2D-tegninger passer ind uden omregning.
   ─ cam3({x,y,z,yaw,pitch,f})  sæt kamera (nulstilles automatisk pr. scene med cam3Reset())
   ─ P3(x,y,z) → [sx, sy, skala, dybde]
   ─ layer(g, z, fn, o)          2.5D-plan i dybden z (parallakse + dybdeskarphed via cut()).  o = cut-options
   ─ plane3(g, img, c00,c10,c11,c01, n)  tegn et billede/tekstur i perspektiv (fire 3D-hjørner)
   ─ face3(g, pts, fill)         udfyldt polygon i 3D
   ─ box3(g, x,y,z, w,h,d, o)    kasse med synlige sider (o.top/front/side/back farver, o.tex={front,top,…} billeder)
   ─ art(key, w, h, fn)          cache et 2D-kunstværk som billede (til plane3/box3-teksturer)
   ─ dofAt(z)                    sløring for et plan i dybden z (DOF.focus, DOF.k, DOF.max)
   ─ extrude(g, n, dx, dy, fn)   ekstruderet 3D-tekst/form: fn(g, side) tegner; side=true for siderne            */
const V3 = { x: 540, y: 960, z: -1400, yaw: 0, pitch: 0, f: 1400, cx: 540, cy: 960 };
const V3D = { ...V3 };
const DOF = { focus: 0, k: 9, max: 22 };
function cam3(o = {}) { Object.assign(V3, V3D, o); }
function cam3Reset() { Object.assign(V3, V3D); DOF.focus = 0; DOF.k = 9; }
function P3(x, y, z) {
  let dx = x - V3.x, dy = y - V3.y, dz = z - V3.z;
  if (V3.yaw) { const c = Math.cos(V3.yaw), s = Math.sin(V3.yaw); [dx, dz] = [dx * c - dz * s, dx * s + dz * c]; }
  if (V3.pitch) { const c = Math.cos(V3.pitch), s = Math.sin(V3.pitch); [dy, dz] = [dy * c - dz * s, dy * s + dz * c]; }
  const k = V3.f / Math.max(2, dz); return [V3.cx + dx * k, V3.cy + dy * k, k, dz];
}
function dofAt(z) { const a = 1 / Math.max(2, z - V3.z), b = 1 / Math.max(2, DOF.focus - V3.z); return Math.min(DOF.max, Math.abs(a - b) * DOF.k * 1400); }
/* 2.5D-lag: fn tegner i planets egne koordinater (samme som skærm-px når z=0 og kameraet står i standard) */
function layer(g, z, fn, o = {}) {
  const [sx, sy, k] = P3(0, 0, z);
  const id = o.id ?? Math.round(z * 7 + 900);
  const draw = g2 => { g2.translate(sx, sy); g2.scale(k, k); fn(g2, k); };
  if (o.flat) { g.save(); draw(g); g.restore(); return k; }
  cut(g, id, draw, { ew: 0, sh: false, ...o, blur: o.blur ?? dofAt(z) });
  return k;
}
function path3(g, pts) { g.beginPath(); pts.forEach((p, i) => { const q = P3(p[0], p[1], p[2]); i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]); }); g.closePath(); }
function face3(g, pts, fill) { path3(g, pts); g.fillStyle = fill; g.fill(); }
const lerp3 = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
/* tekstur i perspektiv: underopdeler i n×n i 3D og tegner affine trekanter (ingen synlige sømme: +0,7 px) */
function plane3(g, img, c00, c10, c11, c01, n = 8, src) {
  const [sx0, sy0, sw, sh] = src || [0, 0, img.width, img.height];
  const grid = []; for (let j = 0; j <= n; j++) { const row = []; for (let i = 0; i <= n; i++) { const a = lerp3(c00, c10, i / n), b = lerp3(c01, c11, i / n); row.push(P3(...lerp3(a, b, j / n))); } grid.push(row); }
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const u0 = sx0 + sw * i / n, u1 = sx0 + sw * (i + 1) / n, v0 = sy0 + sh * j / n, v1 = sy0 + sh * (j + 1) / n;
    const p00 = grid[j][i], p10 = grid[j][i + 1], p11 = grid[j + 1][i + 1], p01 = grid[j + 1][i];
    tri(g, img, p00, p10, p01, u0, v0, u1, v0, u0, v1); tri(g, img, p10, p11, p01, u1, v0, u1, v1, u0, v1);
  }
}
function tri(g, img, a, b, c, u0, v0, u1, v1, u2, v2) {
  // lidt udvidet trekant for at skjule sømme
  const mx = (a[0] + b[0] + c[0]) / 3, my = (a[1] + b[1] + c[1]) / 3, ex = p => { const dx = p[0] - mx, dy = p[1] - my, L = Math.hypot(dx, dy) || 1; return [p[0] + dx / L * .7, p[1] + dy / L * .7]; };
  const [x0, y0] = ex(a), [x1, y1] = ex(b), [x2, y2] = ex(c);
  g.save(); g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.lineTo(x2, y2); g.closePath(); g.clip();
  const d = (u1 - u0) * (v2 - v0) - (u2 - u0) * (v1 - v0); if (Math.abs(d) < 1e-6) { g.restore(); return; }
  const A = ((x1 - x0) * (v2 - v0) - (x2 - x0) * (v1 - v0)) / d, B = ((y1 - y0) * (v2 - v0) - (y2 - y0) * (v1 - v0)) / d;
  const Cc = ((x2 - x0) * (u1 - u0) - (x1 - x0) * (u2 - u0)) / d, D = ((y2 - y0) * (u1 - u0) - (y1 - y0) * (u2 - u0)) / d;
  g.transform(A, B, Cc, D, x0 - A * u0 - Cc * v0, y0 - B * u0 - D * v0); g.drawImage(img, 0, 0); g.restore();
}
const ART = {};
function art(key, w, h, fn) { if (!ART[key]) { const c = mk(w, h); fn(c.getContext('2d'), w, h); ART[key] = c; } return ART[key]; }
function shadeCol(hex, k) { const n = parseInt(hex.slice(1), 16); let r = n >> 16, gg = n >> 8 & 255, b = n & 255; const f = v => Math.max(0, Math.min(255, Math.round(k >= 0 ? v + (255 - v) * k : v * (1 + k)))); return `rgb(${f(r)},${f(gg)},${f(b)})`; }
/* kasse: (x,y,z) = venstre-top-front hjørne, w/h/d = bredde/højde/dybde.
   o.col = grundfarve (hex) → top lysere, sider mørkere; eller o.top/o.front/o.side/o.back.  o.tex = {front,top,left,right,back}: billeder.
   o.edge = kantfarve (papirkant), o.lw */
function box3(g, x, y, z, w, h, d, o = {}) {
  const c = o.col || '#8a847b';
  const v = { a: [x, y, z], b: [x + w, y, z], c: [x + w, y + h, z], d: [x, y + h, z], e: [x, y, z + d], f: [x + w, y, z + d], g: [x + w, y + h, z + d], h: [x, y + h, z + d] };
  const F = [ // [navn, hjørner (udadvendt, med uret set udefra), farve]
    ['back', [v.f, v.e, v.h, v.g], o.back || shadeCol(c, -.45)], ['bottom', [v.d, v.c, v.g, v.h], o.bottom || shadeCol(c, -.6)],
    ['left', [v.e, v.a, v.d, v.h], o.side || shadeCol(c, -.3)], ['right', [v.b, v.f, v.g, v.c], o.side || shadeCol(c, -.3)],
    ['top', [v.e, v.f, v.b, v.a], o.top || shadeCol(c, .22)], ['front', [v.a, v.b, v.c, v.d], o.front || c]];
  for (const [nm, pts, col] of F) {
    const q = pts.map(p => P3(...p)); let ar = 0; for (let i = 0; i < 4; i++) { const p = q[i], r = q[(i + 1) % 4]; ar += p[0] * r[1] - r[0] * p[1]; }
    if (ar <= 0) continue;
    g.beginPath(); q.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); g.fillStyle = col; g.fill();
    const tx = o.tex && o.tex[nm]; if (tx) { g.save(); g.beginPath(); q.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); g.clip(); plane3(g, tx, pts[0], pts[1], pts[2], pts[3], o.n || 4); g.restore();
      if (nm !== 'front' && nm !== 'top') { g.fillStyle = 'rgba(0,0,0,.28)'; g.beginPath(); q.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.fill(); } }
    if (o.edge !== false) { g.strokeStyle = o.edge || 'rgba(255,250,235,.28)'; g.lineWidth = o.lw || 1.6; g.lineJoin = 'round'; g.beginPath(); q.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); g.stroke(); }
  }
}
/* blød kastet skygge på gulvet (y=fy) fra et rektangulært fodaftryk */
function floorShadow(g, x, z, w, d, fy, a = .45, blur = 18) { g.save(); g.filter = `blur(${blur}px)`; face3(g, [[x, fy, z], [x + w, fy, z], [x + w, fy, z + d], [x, fy, z + d]], `rgba(0,0,0,${a})`); g.restore(); }
/* ekstrudering (3D-tekst og -skilte) */
function extrude(g, n, dx, dy, fn) { for (let i = n; i > 0; i--) { g.save(); g.translate(dx * i / n * 1, dy * i / n); fn(g, true, i / n); g.restore(); } fn(g, false, 0); }
/* rum i perspektiv: gulv, bagvæg, sidevægge, loft. o.floor/back/left/right/ceil = farve eller billede */
function room3(g, x0, y0, z0, w, h, d, o = {}) {
  const fill = (key, pts) => { const f = o[key]; if (!f) return; if (typeof f === 'string') face3(g, pts, f); else plane3(g, f, pts[0], pts[1], pts[2], pts[3], o.n || 10); };
  fill('back', [[x0, y0, z0 + d], [x0 + w, y0, z0 + d], [x0 + w, y0 + h, z0 + d], [x0, y0 + h, z0 + d]]);
  fill('ceil', [[x0, y0, z0], [x0 + w, y0, z0], [x0 + w, y0, z0 + d], [x0, y0, z0 + d]]);
  fill('floor', [[x0, y0 + h, z0 + d], [x0 + w, y0 + h, z0 + d], [x0 + w, y0 + h, z0], [x0, y0 + h, z0]]);
  fill('left', [[x0, y0, z0], [x0, y0, z0 + d], [x0, y0 + h, z0 + d], [x0, y0 + h, z0]]);
  fill('right', [[x0 + w, y0, z0 + d], [x0 + w, y0, z0], [x0 + w, y0 + h, z0], [x0 + w, y0 + h, z0 + d]]);
}
/* dør i 3D: karm-hul i planet z, dørblad hængslet i venstre (hinge:'L') eller højre side, åbnet ang radianer (positiv = ind i rummet) */
function door3(g, x, y, z, w, h, ang, o = {}) {
  const T = o.thick || 40, hinge = o.hinge || 'L', s = hinge === 'L' ? 1 : -1, hx = hinge === 'L' ? x : x + w;
  const ca = Math.cos(ang), sa = Math.sin(ang);
  const P = (u, yy, t) => [hx + s * (u * ca - t * sa), yy, z + u * sa + t * ca];
  const fr = [P(0, y, 0), P(w, y, 0), P(w, y + h, 0), P(0, y + h, 0)], bk = [P(0, y, T), P(w, y, T), P(w, y + h, T), P(0, y + h, T)];
  // tykkelse (kanten der vender mod kameraet)
  face3(g, [fr[1], bk[1], bk[2], fr[2]], o.edgeCol || '#d9d3c6');
  if (o.img) { g.save(); path3(g, fr); g.clip(); plane3(g, o.img, ...(s > 0 ? [fr[0], fr[1], fr[2], fr[3]] : [fr[1], fr[0], fr[3], fr[2]]), 6); g.restore(); }
  else face3(g, fr, o.col || '#3a3836');
  g.fillStyle = `rgba(0,0,0,${Math.min(.5, Math.abs(sa) * .45)})`; path3(g, fr); g.fill();
  return fr;
}
