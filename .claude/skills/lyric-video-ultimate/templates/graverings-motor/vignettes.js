// ============ vignet-værktøj: blød tone (bliver til graverede linjer) + plade-layout ============
const VW = { x: 90, y: 650, w: 900, h: 900 };    // vignet-vinduet på en plade
function platePaper(c) { c.fillStyle = '#f4f2e4'; c.fillRect(-600, -600, W + 1200, H + 1200); }
function vClip(c, o = VW) { c.beginPath(); c.moveTo(o.x, o.y + 120); c.quadraticCurveTo(o.x, o.y, o.x + 120, o.y); c.lineTo(o.x + o.w - 120, o.y); c.quadraticCurveTo(o.x + o.w, o.y, o.x + o.w, o.y + 120); c.lineTo(o.x + o.w, o.y + o.h); c.lineTo(o.x, o.y + o.h); c.closePath(); }
function lgrad(c, x0, y0, x1, y1, stops) { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(([k, col]) => g.addColorStop(k, col)); return g; }
function rgrad(c, x, y, r0, r1, stops) { const g = c.createRadialGradient(x, y, r0, x, y, r1); stops.forEach(([k, col]) => g.addColorStop(k, col)); return g; }
function sky(c, o = VW, top = '#eeecdc', bot = '#b9bea9') { c.fillStyle = lgrad(c, 0, o.y, 0, o.y + o.h, [[0, top], [1, bot]]); c.fillRect(o.x, o.y, o.w, o.h); }
// cylinder (søjle) med lys fra venstre
function cyl(c, x, y, w, h, dark = '#4c5a50', light = '#e2e0cc') { c.fillStyle = lgrad(c, x, 0, x + w, 0, [[0, dark], [.3, light], [.55, light], [1, dark]]); c.fillRect(x, y, w, h); }
function box(c, x, y, w, h, col) { c.fillStyle = col; c.fillRect(x, y, w, h); }
function poly(c, pts, fill) { c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.closePath(); c.fillStyle = fill; c.fill(); }
function ell(c, x, y, rx, ry, fill, rot = 0) { c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, 7); c.fillStyle = fill; c.fill(); }
// hus med gavl (forfra), vinduer og dør – til "where I stay"
function house(c, x, y, w, h, o = {}) {
  const roofH = h * .38;
  c.fillStyle = lgrad(c, x, 0, x + w, 0, [[0, o.wall || '#c9c8b3'], [1, o.wall2 || '#9ea592']]); c.fillRect(x, y, w, h);
  poly(c, [[x - 14, y], [x + w / 2, y - roofH], [x + w + 14, y]], lgrad(c, 0, y - roofH, 0, y, [[0, '#55625a'], [1, '#33403a']]));
  for (let r = 0; r < 2; r++) for (let k = 0; k < 2; k++) { const wx = x + w * (.18 + k * .46), wy = y + h * (.12 + r * .34);
    box(c, wx, wy, w * .2, h * .2, (o.lit && r === 1) ? '#f2ecc8' : '#38443d'); box(c, wx - 3, wy + h * .2, w * .2 + 6, 5, '#e8e6d4'); }
  if (o.door !== false) box(c, x + w * .4, y + h * .62, w * .2, h * .38, '#2a352f');
}
// sedel-bundt med banderole (til "rackin'")
function bundle(c, x, y, w, h, col = '#a9b9a0') {
  c.fillStyle = lgrad(c, 0, y, 0, y + h, [[0, '#e6e8d6'], [.2, col], [1, '#5f7062']]); c.fillRect(x, y, w, h);
  for (let i = 1; i < 6; i++) box(c, x, y + h * i / 6, w, 1.2, '#7c8a78');
  box(c, x + w * .42, y - 1, w * .16, h + 2, '#efe7c4');
}
// stjerne-glimt (krydsstråler) – skarp vektor
function sparkle(c, x, y, r, a = 1, col = '#fffbe8') {
  if (a <= 0) return; c.save(); c.globalAlpha *= a; c.fillStyle = col;
  for (const [sx, sy] of [[1, .12], [.12, 1]]) { c.beginPath(); c.ellipse(x, y, r * sx, r * sy, 0, 0, 7); c.fill(); }
  c.beginPath(); c.arc(x, y, r * .18, 0, 7); c.fill(); c.restore();
}
// stempel (rødt, skråt, med dobbelt ramme) – tegnes i et eget lærred, så "hullerne" i stempelblækket kun gennemhuller stemplet
const stampCan = mk(1400, 400), stctx = stampCan.getContext('2d');
function stamp(c, x, y, txt, k, o = {}) {
  if (k <= 0) return; const sc = 1 + 1.2 * (1 - eout(k)), px = o.px || 92, s = stctx;
  s.setTransform(1, 0, 0, 1, 0, 0); s.globalCompositeOperation = 'source-over'; s.clearRect(0, 0, 1400, 400);
  s.font = `900 ${px}px Cinzel`; if ('letterSpacing' in s) s.letterSpacing = '6px'; const w = Math.min(1380, s.measureText(txt).width + 50), h = px * 1.15;
  s.translate(700, 200);
  s.strokeStyle = o.col || P.red; s.lineWidth = 6; rrect(s, -w / 2, -h / 2, w, h, 10); s.stroke(); s.lineWidth = 2; rrect(s, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 6); s.stroke();
  s.fillStyle = o.col || P.red; s.textAlign = 'center'; s.textBaseline = 'middle'; s.fillText(txt, 0, 4);
  s.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 70; i++) { s.beginPath(); s.arc(rr(i * 3.1 + x, -w / 2, w / 2), rr(i * 7.3 + y, -h / 2, h / 2), rr(i * 1.7, 1, 4), 0, 7); s.fill(); }
  s.globalCompositeOperation = 'source-over';
  c.save(); c.translate(x, y); c.rotate(o.rot ?? -.18); c.scale(sc, sc); c.globalAlpha *= clamp(k * 3) * (o.a ?? .9);
  c.drawImage(stampCan, -700, -200); c.restore();
}
// plade-ornamenter rundt om vignetten: ramme, hjørnetal, mikrotekst, bånd med serienavn
function plateOver(c, t, o = {}) {
  const ink = o.ink || P.ink;
  c.save();
  // ydre kant (sedlens rand) – guilloche
  guillocheBand(c, 40, 40, W - 80, 26, { n: 9, lam: 38, lw: .8, col: ink });
  guillocheBand(c, 40, H - 66, W - 80, 26, { n: 9, lam: 38, lw: .8, col: ink });
  c.save(); c.translate(40, 70); c.rotate(Math.PI / 2); guillocheBand(c, 0, -26, H - 140, 26, { n: 9, lam: 38, lw: .8, col: ink }); c.restore();
  c.save(); c.translate(W - 40, 70); c.rotate(Math.PI / 2); guillocheBand(c, 0, 0, H - 140, 26, { n: 9, lam: 38, lw: .8, col: ink }); c.restore();
  c.strokeStyle = ink; c.lineWidth = 2; rrect(c, 78, 78, W - 156, H - 156, 14); c.stroke();
  microLine(c, 96, 92, W - 96, 92, (o.micro || 'THE NORTHSIDE RESERVE · ') , { px: 7, col: ink });
  // vignettens ramme
  c.lineWidth = 3; vClip(c); c.stroke(); c.lineWidth = .9; vClip(c, { x: VW.x - 10, y: VW.y - 10, w: VW.w + 20, h: VW.h + 20 }); c.stroke();
  // bånd under vignetten med serie-navn
  const by = VW.y + VW.h + 30;
  guillocheBand(c, 120, by, 840, 30, { n: 7, lam: 30, lw: .7, col: ink });
  c.font = '700 40px Cinzel'; c.textAlign = 'center'; c.fillStyle = ink; if ('letterSpacing' in c) c.letterSpacing = '8px';
  c.fillText(o.title || '', 540, by + 96);
  c.font = '400 40px Pinyon'; if ('letterSpacing' in c) c.letterSpacing = '0px'; c.fillText(o.sub || 'One Hundred', 540, by + 150);
  // hjørne-valører
  for (const [x, y] of [[170, 1790], [910, 1790]]) { rosette(c, x, y, 52, { n: 10, m: 9, r0: 26, lw: .6, col: ink }); drawEngravedText(c, o.num || '100', x, y + 13, o.num && o.num.length > 3 ? 22 : 36, { col: ink }); }
  serial(c, 270, 1810, o.serial || 'NB 04 100 0001', { px: 22 });
  c.restore();
}
