// ============ RIGTIGE TING i verden (ikke kridt): mønt, sko, avis, rygsæk, bold, kridtstykke, skilt ============
// Tegnes i lokale/verdens-koordinater oven på kridtet, før lyset ganges på (så de bliver belyst som resten).
function shadowOn(g, b = 14, ox = 8, oy = 10, a = .6) { g.shadowColor = `rgba(0,0,0,${a})`; g.shadowBlur = b; g.shadowOffsetX = ox; g.shadowOffsetY = oy; }
function shadowOff(g) { g.shadowColor = 'transparent'; g.shadowBlur = 0; g.shadowOffsetX = 0; g.shadowOffsetY = 0; }

// mønt (fantasi-mønt: krone på den ene side = ME, et "H" på den anden = HIM). flip: 0..1 (rotation om vandret akse)
function coin(g, x, y, r, flip = 0, face = 'me', lift = 0) {
  g.save(); g.translate(x, y);
  // skygge på jorden (forskudt mere jo højere den er)
  g.save(); g.globalAlpha = .55 * (1 - lift * .6); g.fillStyle = '#000'; g.filter = `blur(${6 + lift * 20}px)`;
  g.beginPath(); g.ellipse(10 + lift * 60, 14 + lift * 80, r * (1 + lift * .2), r * Math.max(.15, Math.abs(Math.cos(flip * Math.PI))) * (1 + lift * .2), 0, 0, 7); g.fill(); g.restore();
  const sy = Math.cos(flip * Math.PI), k = 1 + lift * .9; g.scale(k, k);
  const ry = Math.max(.06, Math.abs(sy)) * r;
  // kant (tykkelse)
  g.fillStyle = '#6f737a'; g.beginPath(); g.ellipse(0, 4, r, ry + 3, 0, 0, 7); g.fill();
  const gr = g.createLinearGradient(-r, -ry, r, ry); gr.addColorStop(0, '#f2f4f7'); gr.addColorStop(.45, '#a9aeb6'); gr.addColorStop(.7, '#dfe3e8'); gr.addColorStop(1, '#7d828a');
  g.fillStyle = gr; g.beginPath(); g.ellipse(0, 0, r, ry, 0, 0, 7); g.fill();
  g.strokeStyle = 'rgba(60,64,72,.7)'; g.lineWidth = 2; g.beginPath(); g.ellipse(0, 0, r * .86, ry * .86, 0, 0, 7); g.stroke();
  // præg
  g.save(); g.scale(1, Math.max(.06, Math.abs(sy))); const f = sy >= 0 ? face : (face === 'me' ? 'him' : 'me');
  g.strokeStyle = 'rgba(70,74,82,.85)'; g.lineWidth = 3.5; g.lineJoin = 'round';
  if (f === 'me') { g.beginPath(); g.moveTo(-r * .42, r * .2); g.lineTo(-r * .48, -r * .32); g.lineTo(-r * .2, -r * .06); g.lineTo(0, -r * .42); g.lineTo(r * .2, -r * .06); g.lineTo(r * .48, -r * .32); g.lineTo(r * .42, r * .2); g.closePath(); g.stroke(); g.font = `700 ${r * .3}px TTS`; g.textAlign = 'center'; g.fillStyle = 'rgba(70,74,82,.85)'; g.fillText('ME', 0, r * .6); }
  else { g.font = `700 ${r * .62}px TTS`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = 'rgba(70,74,82,.85)'; g.fillText('HIM', 0, 4); }
  g.restore();
  g.restore();
}

// rød legepladsbold
function ball(g, x, y, r, rot = 0) {
  g.save(); g.translate(x, y);
  g.save(); g.globalAlpha = .6; g.fillStyle = '#000'; g.filter = 'blur(10px)'; g.beginPath(); g.ellipse(r * .35, r * .45, r * 1.05, r * .9, 0, 0, 7); g.fill(); g.restore();
  g.rotate(rot);
  const gr = g.createRadialGradient(-r * .35, -r * .4, r * .1, 0, 0, r); gr.addColorStop(0, '#ff8a7a'); gr.addColorStop(.5, '#d3322a'); gr.addColorStop(1, '#6e0f10');
  g.fillStyle = gr; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill();
  g.strokeStyle = 'rgba(80,10,10,.5)'; g.lineWidth = 3; for (let k = -2; k <= 2; k++) { g.beginPath(); g.ellipse(0, 0, r * Math.abs(k) / 2.2 + 2, r, 0, 0, 7); g.stroke(); }
  g.restore();
}

// kridtstykke (kan knække: brk 0..1 = stykkerne flyver fra hinanden)
function chalkPiece(g, x, y, L, ang, col, brk = 0) {
  g.save(); g.translate(x, y); g.rotate(ang);
  const R = 15, half = (dx, l, a2) => {
    g.save(); g.translate(dx, 0); g.rotate(a2); shadowOn(g, 10, 6, 8, .65);
    g.fillStyle = col; g.beginPath(); g.moveTo(-l / 2, -R); g.lineTo(l / 2, -R); g.lineTo(l / 2 + (brk ? -4 : 0), R); g.lineTo(-l / 2, R); g.closePath(); g.fill(); shadowOff(g);
    g.fillStyle = 'rgba(255,255,255,.28)'; g.fillRect(-l / 2 + 3, -R + 3, l - 6, 5); g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(-l / 2 + 3, R - 8, l - 6, 5);
    g.restore();
  };
  if (brk <= 0) half(0, L, 0);
  else { const e = eout(brk); half(-L / 4 - e * 40, L / 2 - 2, -e * .5); half(L / 4 + e * 55, L / 2 - 2, e * .8); }
  g.restore();
}

// rygsæk set ovenfra
function backpack(g, x, y, s, ang = 0) {
  g.save(); g.translate(x, y); g.rotate(ang); g.scale(s, s); shadowOn(g, 22, 12, 16, .7);
  g.fillStyle = '#2f4f86'; rrect(g, -110, -140, 220, 280, 60); g.fill(); shadowOff(g);
  const gr = g.createLinearGradient(-110, 0, 110, 0); gr.addColorStop(0, 'rgba(0,0,0,.25)'); gr.addColorStop(.5, 'rgba(255,255,255,.08)'); gr.addColorStop(1, 'rgba(0,0,0,.3)'); g.fillStyle = gr; rrect(g, -110, -140, 220, 280, 60); g.fill();
  g.fillStyle = '#284373'; rrect(g, -80, 10, 160, 110, 30); g.fill();
  g.strokeStyle = '#c9c4b2'; g.lineWidth = 4; g.setLineDash([10, 6]); g.beginPath(); g.moveTo(-70, 18); g.lineTo(70, 18); g.stroke(); g.setLineDash([]);
  g.fillStyle = '#d8d2bf'; g.fillRect(56, 10, 14, 22);
  g.strokeStyle = '#1d2f52'; g.lineWidth = 16; g.lineCap = 'round'; g.beginPath(); g.moveTo(-60, -150); g.quadraticCurveTo(-90, -210, -40, -230); g.stroke(); g.beginPath(); g.moveTo(60, -150); g.quadraticCurveTo(100, -200, 70, -240); g.stroke();
  g.restore();
}

// avis (bedstemors): overskrift + spalter, våd, kan blafre (k = 0..1 bøjning)
function newspaper(g, x, y, s, ang, k = 0, head = 'BAD NEWS') {
  g.save(); g.translate(x, y); g.rotate(ang); g.scale(s, s);
  g.transform(1, k * .12, -k * .18, 1 - k * .15, 0, 0);
  shadowOn(g, 26, 22 + k * 40, 30 + k * 50, .55);
  g.fillStyle = '#d9d4c4'; g.fillRect(-260, -170, 520, 340); shadowOff(g);
  g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(-2, -170, 4, 340);
  g.fillStyle = '#1b1b1d'; g.font = '700 30px TTS'; g.textAlign = 'left'; g.fillText('THE SOUTHSIDE DAILY', -240, -132);
  g.fillRect(-240, -122, 480, 3);
  g.font = '400 96px LG'; g.fillText(head, -240, -30);
  g.fillStyle = '#6a6862'; g.fillRect(-240, 0, 210, 150);
  g.fillStyle = 'rgba(30,30,32,.55)';
  for (let r = 0; r < 9; r++) { g.fillRect(10, 6 + r * 17, 230 - (r % 3) * 18, 7); }
  for (let r = 0; r < 2; r++) g.fillRect(-240, 158 + r * 0, 480, 0);
  // våde pletter
  g.fillStyle = 'rgba(90,86,74,.25)'; for (let i = 0; i < 5; i++) { g.beginPath(); g.ellipse(rr(i + 3, -200, 200), rr(i + 9, -120, 120), rr(i + 1, 20, 60), rr(i + 5, 14, 40), 0, 0, 7); g.fill(); }
  g.restore();
}

// skilt over jorden (perspektiv: foden på jorden, skiltet i højde h -> forstørret ud fra midten)
function streetSign(g, cam, fx, fy, h, txt, ang = 0, a = 1) {
  const [bx, by] = w2s(cam, fx, fy), k = 1 / (1 - h);
  const sx = W / 2 + (bx - W / 2) * k, sy = H / 2 + (by - H / 2) * k;
  g.save(); scrT(g); g.globalAlpha = a;
  g.strokeStyle = '#2a2e33'; g.lineCap = 'round'; g.lineWidth = 18 * cam.z; g.beginPath(); g.moveTo(bx, by); g.lineTo(sx, sy); g.stroke();
  g.translate(sx, sy); g.rotate(ang - (cam.r || 0)); g.scale(cam.z * k * .55, cam.z * k * .55);
  shadowOn(g, 30, 0, 0, .6);
  g.fillStyle = '#1f6b45'; rrect(g, -230, -50, 460, 100, 12); g.fill(); shadowOff(g);
  g.strokeStyle = '#e9efe9'; g.lineWidth = 5; rrect(g, -220, -40, 440, 80, 8); g.stroke();
  g.fillStyle = '#f2f5f2'; g.font = '700 56px TTS'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 4);
  g.restore();
}

// ---------- lys-hjælpere (lctx) ----------
// skygge af en person (kastet af en lampe bag kameraet): lang, forvrænget silhuet med hætte
function personShadow(cam, x, y, ang, len, a = 1, seed = 1) {
  const c = lctx; lightCam(cam); c.save(); c.translate(x, y); c.rotate(ang);
  c.globalAlpha = a; c.fillStyle = P.amb; c.filter = `blur(${8}px)`;
  const w = len * .18, sw = Math.sin(seed) * .05;
  c.beginPath(); // fødder ved (0,0), hoved ved (0,-len)
  c.moveTo(-w * .25, 0); c.lineTo(-w * .55, -len * .45); c.lineTo(-w * .9, -len * .72); c.quadraticCurveTo(-w * .7, -len * .82, -w * .32, -len * .84);
  c.quadraticCurveTo(-w * .5, -len * 1.0, 0, -len * (1.02 + sw)); c.quadraticCurveTo(w * .5, -len * 1.0, w * .32, -len * .84);
  c.quadraticCurveTo(w * .7, -len * .82, w * .9, -len * .72); c.lineTo(w * .55, -len * .45); c.lineTo(w * .25, 0); c.closePath(); c.fill();
  c.restore(); c.filter = 'none';
}
// lysglimt (skud/blink): kort, hvidt, kraftigt
function flash(cam, x, y, r, a) { if (a <= 0) return; lampPool(cam, x, y, r, a, P.flash); }
// tremmeskygger (hegn) fra en lyskilde i (lx,ly): stænger langs linjen p0->p1
function barShadows(cam, lx, ly, p0, p1, n, len, a = 1) {
  const c = lctx; lightCam(cam); c.save(); c.globalAlpha = a; c.fillStyle = P.amb;
  for (let i = 0; i <= n; i++) {
    const x = lerp(p0[0], p1[0], i / n), y = lerp(p0[1], p1[1], i / n), dx = x - lx, dy = y - ly, d = Math.hypot(dx, dy) || 1, ux = dx / d, uy = dy / d, w = 6;
    c.beginPath(); c.moveTo(x - uy * w, y + ux * w); c.lineTo(x + ux * len - uy * w * 1.6, y + uy * len + ux * w * 1.6); c.lineTo(x + ux * len + uy * w * 1.6, y + uy * len - ux * w * 1.6); c.lineTo(x + uy * w, y - ux * w); c.closePath(); c.fill();
  }
  c.restore();
}
