/* scenes3d.js – Branco v3: teksturer + 2.5D/3D-scener (bruger engine.js, kit-papercut.js, kit-3d.js) */

/* ---------- TEKSTURER (caches med art()) ---------- */
const TX = {
  wood: () => art('wood', 512, 256, (g, w, h) => { g.fillStyle = '#b9a07a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 70; i++) { g.strokeStyle = `rgba(${90 + hash(i) * 40},${60 + hash(i + 1) * 30},30,${.12 + hash(i + 2) * .2})`; g.lineWidth = 1 + hash(i + 3) * 3; g.beginPath(); const y = hash(i + 4) * h; g.moveTo(0, y); for (let x = 0; x <= w; x += 32) g.lineTo(x, y + Math.sin(x * .02 + i) * 5); g.stroke(); } g.fillStyle = 'rgba(0,0,0,.08)'; for (let i = 0; i < 40; i++) g.fillRect(hash(i + 50) * w, hash(i + 60) * h, 3 + hash(i) * 30, 1); }),
  woodDark: () => art('woodD', 512, 512, (g, w, h) => { g.fillStyle = '#8a6d4e'; g.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { g.strokeStyle = `rgba(50,30,15,${.1 + hash(i + 2) * .18})`; g.lineWidth = 1 + hash(i + 3) * 3; g.beginPath(); const y = hash(i + 4) * h; g.moveTo(0, y); for (let x = 0; x <= w; x += 32) g.lineTo(x, y + Math.sin(x * .015 + i) * 7); g.stroke(); } }),
  tiles: (c = '#e2dccf', s = 64) => art('tiles' + c + s, 512, 512, (g, w, h) => { g.fillStyle = c; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += s) for (let x = 0; x < w; x += s) { g.fillStyle = `rgba(0,0,0,${hash(x * 3 + y) * .05})`; g.fillRect(x + 2, y + 2, s - 4, s - 4); g.fillStyle = 'rgba(255,255,255,.25)'; g.fillRect(x + 3, y + 3, s - 8, 3); } g.strokeStyle = 'rgba(80,70,60,.35)'; g.lineWidth = 3; for (let x = 0; x <= w; x += s) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y <= h; y += s) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } }),
  wallpaper: (c = '#8e8a84') => art('wp' + c, 512, 512, (g, w, h) => { g.fillStyle = c; g.fillRect(0, 0, w, h); for (let x = 0; x < w; x += 64) { g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(x, 0, 30, h); } for (let y = 32; y < h; y += 96) for (let x = 32; x < w; x += 64) { g.fillStyle = 'rgba(0,0,0,.07)'; g.beginPath(); g.ellipse(x, y + (x / 64 % 2) * 48, 9, 16, 0, 0, 7); g.fill(); } for (let i = 0; i < 300; i++) { g.fillStyle = `rgba(0,0,0,${hash(i) * .06})`; g.fillRect(hash(i + 1) * w, hash(i + 2) * h, 2, 2); } }),
  floorLino: (c = '#b5b0a7') => art('lino' + c, 512, 512, (g, w, h) => { g.fillStyle = c; g.fillRect(0, 0, w, h); for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(0,0,0,${hash(i) * .06})`; g.beginPath(); g.ellipse(hash(i + 1) * w, hash(i + 2) * h, 2 + hash(i + 3) * 8, 1 + hash(i + 4) * 4, hash(i + 5) * 3, 0, 7); g.fill(); } g.strokeStyle = 'rgba(0,0,0,.12)'; g.lineWidth = 2; for (let y = 0; y < h; y += 128) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } }),
  concrete: (c = '#3b3835') => art('conc' + c, 512, 512, (g, w, h) => { g.fillStyle = c; g.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { const v = hash(i) > .5; g.fillStyle = v ? 'rgba(255,255,255,.04)' : 'rgba(0,0,0,.08)'; g.fillRect(hash(i + 1) * w, hash(i + 2) * h, 1 + hash(i + 3) * 4, 1 + hash(i + 4) * 4); } g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = 3; for (let y = 0; y < h; y += 128) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } for (let x = 0; x < w; x += 256) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } }),
  brick: () => art('brick', 512, 512, (g, w, h) => { g.fillStyle = '#d9d4ca'; g.fillRect(0, 0, w, h); for (let r = 0; r < 16; r++) for (let x = (r % 2) * -32; x < w; x += 64) { g.fillStyle = `rgba(0,0,0,${hash(r * 31 + x) * .06})`; g.fillRect(x + 2, r * 32 + 2, 60, 28); } g.strokeStyle = 'rgba(0,0,0,.13)'; g.lineWidth = 3; for (let r = 0; r <= 16; r++) { g.beginPath(); g.moveTo(0, r * 32); g.lineTo(w, r * 32); g.stroke(); for (let x = (r % 2) * 32; x < w; x += 64) { g.beginPath(); g.moveTo(x, r * 32); g.lineTo(x, r * 32 + 32); g.stroke(); } } }),
  /* detaljeret 1000-kr-seddel (stiliseret, 600x300) */
  note: () => art('note', 600, 300, (g, w, h) => {
    g.fillStyle = '#ead2cc'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#e3bdb5'; g.fillRect(0, 0, 150, h); g.fillStyle = '#f1e2dc'; g.beginPath(); g.ellipse(80, 150, 58, 70, 0, 0, 7); g.fill();
    g.strokeStyle = 'rgba(178,58,52,.35)'; g.lineWidth = 1.2; for (let k = 0; k < 26; k++) { g.beginPath(); for (let x = 150; x <= w; x += 6) g.lineTo(x, 40 + k * 9 + Math.sin(x * .05 + k * .7) * 6); g.stroke(); }
    g.strokeStyle = 'rgba(178,58,52,.5)'; for (let k = 0; k < 12; k++) { g.beginPath(); g.arc(80, 150, 20 + k * 4, 0, 7); g.stroke(); }
    // hestevogn (silhuet)
    g.save(); g.translate(330, 150); g.fillStyle = 'rgba(120,40,36,.55)'; g.fillRect(-10, 10, 120, 40); g.beginPath(); g.ellipse(-60, 20, 50, 24, 0, 0, 7); g.fill(); g.fillRect(-90, 30, 10, 50); g.fillRect(-50, 30, 10, 50); g.fillRect(-100, -20, 18, 50); g.beginPath(); g.arc(-96, -26, 16, 0, 7); g.fill(); g.lineWidth = 4; g.strokeStyle = 'rgba(120,40,36,.55)'; g.beginPath(); g.arc(10, 62, 22, 0, 7); g.stroke(); g.beginPath(); g.arc(95, 62, 22, 0, 7); g.stroke(); g.restore();
    g.fillStyle = '#b8332e'; g.font = '700 74px Osw'; g.textAlign = 'right'; g.fillText('1000', w - 22, 82); g.font = '700 22px Osw'; g.fillText('ET TUSINDE', w - 24, 112); g.fillText('KRONER', w - 24, 136);
    g.textAlign = 'left'; g.font = '700 24px Osw'; g.fillStyle = '#9f2d29'; g.fillText('DANMARKS NATIONALBANK', 170, 276); g.font = '22px Osw'; g.fillText('564648M', 170, 40);
    g.fillStyle = 'rgba(200,200,205,.75)'; g.fillRect(140, 0, 10, h); g.fillStyle = 'rgba(160,160,170,.7)'; for (let y = 0; y < h; y += 14) g.fillRect(141, y, 8, 6);
    g.strokeStyle = '#b8332e'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6); }),
  /* forside af et 10.000-bundt (seddelkanter + bånd) 220 x 40 pr. bundt */
  bundleSide: () => art('bside', 256, 512, (g, w, h) => { g.fillStyle = '#e8cfc8'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 2) { g.fillStyle = hash(y) > .5 ? 'rgba(180,70,60,.18)' : 'rgba(255,255,255,.25)'; g.fillRect(0, y, w, 1); } for (let b = 0; b < h; b += 32) { g.fillStyle = '#f4efe6'; g.fillRect(w * .32, b + 4, w * .36, 24); g.fillStyle = '#9f2d29'; g.font = '700 15px Osw'; g.textAlign = 'center'; g.fillText('10.000', w / 2, b + 22); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(0, b, w, 2); } }),
  map: () => art('map', 800, 640, (g, w, h) => {
    g.fillStyle = '#f1ede4'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(0,0,0,.1)'; g.lineWidth = 3; [200, 400, 600].forEach(x => { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }); [220, 430].forEach(y => { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); });
    g.fillStyle = 'rgba(120,140,110,.18)'; g.beginPath(); g.ellipse(620, 470, 140, 90, .3, 0, 7); g.fill(); g.fillStyle = 'rgba(110,130,150,.25)'; g.beginPath(); g.moveTo(430, 0); g.bezierCurveTo(380, 230, 480, 380, 420, h); g.lineTo(450, h); g.bezierCurveTo(510, 380, 410, 230, 462, 0); g.fill();
    for (let i = 0; i < 26; i++) { g.fillStyle = 'rgba(60,55,50,.18)'; g.fillRect(40 + hash(i) * 700, 260 + hash(i + 1) * 340, 30 + hash(i + 2) * 50, 20 + hash(i + 3) * 30); }
    g.strokeStyle = '#3a3836'; g.lineWidth = 5; g.beginPath(); g.moveTo(0, 160); g.lineTo(w, 140); g.stroke(); g.lineWidth = 3; for (let x = 10; x < w; x += 18) { g.beginPath(); g.moveTo(x, 150 - x * .025); g.lineTo(x, 170 - x * .025); g.stroke(); }
    g.fillStyle = '#2a2827'; g.font = '38px Hand'; g.fillText('S-banen', 20, 120); g.fillText('Albertslund', 520, 90); g.fillText('Blokland', 70, 600); g.fillText('Syd', 680, 590); g.save(); g.translate(440, 600); g.rotate(-1.45); g.font = '30px Hand'; g.fillText('Kanalen', 0, 0); g.restore();
    g.fillStyle = '#3a3836'; g.fillRect(500, 132, 40, 26); g.font = '22px Osw'; g.fillText('ST.', 503, 128); }),
  door2tv: () => art('d2tv', 600, 1300, (g, w, h) => {
    g.fillStyle = '#ece7dc'; g.fillRect(0, 0, w, h); [[50, 60, 500, 520], [50, 640, 500, 600]].forEach(([x, y, ww, hh]) => { g.strokeStyle = 'rgba(0,0,0,.14)'; g.lineWidth = 8; g.strokeRect(x, y, ww, hh); g.strokeStyle = 'rgba(255,255,255,.7)'; g.lineWidth = 3; g.strokeRect(x + 8, y + 8, ww - 16, hh - 16); });
    g.fillStyle = '#d9d3c6'; rr(g, 180, 380, 240, 76, 8); g.fill(); g.strokeStyle = '#8f8a83'; g.lineWidth = 4; g.stroke(); g.fillStyle = '#1a1918'; g.font = '54px Osw'; g.textAlign = 'center'; g.fillText('2. TV', 300, 437);
    g.fillStyle = '#2a2827'; g.beginPath(); g.arc(300, 300, 14, 0, 7); g.fill(); g.fillStyle = '#9a958d'; g.beginPath(); g.arc(300, 300, 8, 0, 7); g.fill();
    g.fillStyle = '#8f8a83'; rr(g, 150, 700, 300, 56, 8); g.fill(); g.fillStyle = '#2a2827'; g.fillRect(168, 714, 264, 24); g.fillStyle = '#b5b0a7'; g.fillRect(168, 708, 264, 8); }),
  facadeBlock: (lit = .45, key = 'blk') => art(key + lit, 1024, 1024, (g, w, h) => { g.fillStyle = '#2d2b29'; g.fillRect(0, 0, w, h); for (let r = 0; r < 6; r++) { const y = 40 + r * 165; g.fillStyle = '#1c1b1a'; g.fillRect(0, y + 110, w, 50); for (let c = 0; c < 7; c++) { const x = 20 + c * 145, on = hash(r * 7 + c * 3 + lit * 10) < lit; g.fillStyle = on ? '#e9e1c9' : '#141313'; g.fillRect(x, y, 120, 100); g.fillStyle = on ? 'rgba(120,100,60,.25)' : 'rgba(255,255,255,.05)'; g.fillRect(x + 58, y, 4, 100); g.fillRect(x, y + 40, 120, 4); } } }),
};

/* ---------- 3D-PROPS ---------- */
/* plade (hash) skåret i stænger: nx stænger, gap åbner op når de er skåret */
function slab3(g, x, y, z, w, h, d, cuts, nx = 7, gap = 14) {
  const bw = w / nx, L = [];
  for (let i = 0; i < cuts; i++) L.push([x + i * bw + i * gap, bw - 3]);
  if (cuts < nx) L.push([x + cuts * bw + cuts * gap, w - cuts * bw]);
  L.sort((a, b) => Math.abs(b[0] + b[1] / 2 - V3.x) - Math.abs(a[0] + a[1] / 2 - V3.x));
  for (const [bx, bw2] of L) box3(g, bx, y, z, bw2, h, d, { col: '#5a4434', top: '#735a46', edge: 'rgba(255,240,220,.2)' });
}
function stack3(g, x, yBase, z, w, d, n, bh = 22) { // seddelstak: n bundter
  const H = n * bh; box3(g, x, yBase - H, z, w, H, d, { col: '#e3c6be', top: '#efd9d2', tex: { front: TX.bundleSide(), right: TX.bundleSide(), left: TX.bundleSide() }, n: 3, edge: 'rgba(120,40,36,.35)' });
  // øverste seddel på toppen
  const tz = z + d * .5; plane3(g, TX.note(), [x + 4, yBase - H - 1, z + 4], [x + w - 4, yBase - H - 1, z + 4], [x + w - 4, yBase - H - 1, z + d - 4], [x + 4, yBase - H - 1, z + d - 4], 3);
}
