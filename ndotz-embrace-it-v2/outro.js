// ============ OUTRO: banneret trykkes om til "EMBRACE IT" (i stoffet), og et kraft-hang-tag svinger ind under det ============
const OUTRO = { title: 50.6, tag: 51.25, rows: [51.8, 52.05, 52.3], ask: 52.7, back: 53.86 };
function c2s(cam, x, y) { const c = Math.cos(cam.a), n = Math.sin(cam.a), dx = x - cam.u, dy = y - cam.v; return [W / 2 + cam.s * (c * dx - n * dy), H / 2 + cam.s * (n * dx + c * dy)]; }
const tagShape = (w, h, cut) => c => { c.moveTo(-w / 2 + cut, 0); c.lineTo(w / 2 - cut, 0); c.lineTo(w / 2, cut); c.lineTo(w / 2, h - 14); c.quadraticCurveTo(w / 2, h, w / 2 - 14, h); c.lineTo(-w / 2 + 14, h); c.quadraticCurveTo(-w / 2, h, -w / 2, h - 14); c.lineTo(-w / 2, cut); c.closePath(); };
function drawOutro(c, t) {
  if (t < OUTRO.tag - .02 || t > OUTRO.back + .4) return;
  const kin = after(t, OUTRO.tag, 1.6), kb = ein(after(t, OUTRO.back, .3));
  const [px, py] = c2s(SCN[0].cam(t), 0, 452);
  const ang = -1.25 * Math.exp(-3.6 * kin) * Math.cos(7.5 * kin) * (t > OUTRO.tag ? 1 : 0) + .7 * kb + .015 * Math.sin(t * 2.2);
  const a = clamp(after(t, OUTRO.tag, .12) * (1 - kb) * 1.05);
  if (a <= 0) return;
  const TW = 800, TH = 384, L = 22;
  c.save(); scrT(c); c.globalAlpha = a; c.translate(px, py - 90 * kb); c.rotate(ang);
  // snor
  c.strokeStyle = P.cocoa; c.lineWidth = 4; c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-8, 8, 8, 16, 0, L + 16); c.stroke();
  c.translate(0, L);
  // skygge + kraft-papir
  c.save(); c.shadowColor = 'rgba(15,8,2,.5)'; c.shadowBlur = 26; c.shadowOffsetY = 12; c.fillStyle = P.kraft; c.beginPath(); tagShape(TW, TH, 60)(c); c.fill(); c.restore();
  c.save(); c.beginPath(); tagShape(TW, TH, 60)(c); c.clip();
  const g = c.createLinearGradient(0, 0, 0, TH); g.addColorStop(0, 'rgba(255,240,210,.22)'); g.addColorStop(1, 'rgba(90,50,10,.18)'); c.fillStyle = g; c.fillRect(-TW / 2, 0, TW, TH);
  c.globalAlpha = a * .12; c.strokeStyle = P.cocoa; c.lineWidth = 1; for (let i = 0; i < 60; i++) { const y = rnd(i * 3.1) * TH; c.beginPath(); c.moveTo(-TW / 2, y); c.lineTo(TW / 2, y + (rnd(i) - .5) * 8); c.stroke(); }
  c.globalAlpha = a;
  // voksprint-kant øverst
  c.fillStyle = P.indigo; c.fillRect(-TW / 2, 0, TW, 30); for (let x = -TW / 2; x < TW / 2; x += 34) { c.fillStyle = P.saffron; c.beginPath(); c.arc(x + 17, 15, 9, 0, TAU); c.fill(); }
  c.restore();
  c.save(); c.setLineDash([12, 9]); c.lineWidth = 3; c.strokeStyle = 'rgba(42,22,12,.55)'; c.translate(0, 15); c.beginPath(); tagShape(TW - 30, TH - 30, 50)(c); c.stroke(); c.restore();
  // øsken
  c.fillStyle = '#b8892e'; c.beginPath(); c.arc(0, 46, 17, 0, TAU); c.fill(); c.fillStyle = '#3a2410'; c.beginPath(); c.arc(0, 46, 8, 0, TAU); c.fill(); c.strokeStyle = '#f2d48a'; c.lineWidth = 2; c.beginPath(); c.arc(0, 46, 14, -2.6, -1); c.stroke();
  c.textAlign = 'center'; c.textBaseline = 'middle';
  const txt = (s, x, y, font, col, al = 'center', sk = 0) => { c.font = font; c.textAlign = al; if (sk) { c.lineWidth = sk; c.strokeStyle = P.cocoa; c.lineJoin = 'round'; c.strokeText(s, x, y); } c.fillStyle = col; c.fillText(s, x, y); };
  if ('letterSpacing' in c) c.letterSpacing = '6px'; txt('NDOTZ', -150, 96, '400 66px SHR', P.fuchsia, 'center', 9); if ('letterSpacing' in c) c.letterSpacing = '0px';
  txt('Embrace It', 170, 98, '700 64px CAV', P.indigo);
  const rows = [['LIKE', 'hvis den ramte', 'heart', P.fuchsia], ['FØLG', 'for mere', 'check', P.leaf], ['SKRIV', 'hvad du synes', 'chat', P.indigo]];
  rows.forEach(([w, s, ic, col], i) => { const r = spring(after(t, OUTRO.rows[i], .8)); if (r <= 0) return;
    c.save(); c.translate(0, 166 + i * 56); c.scale(1, Math.min(1.15, r));
    c.fillStyle = 'rgba(255,248,230,.55)'; c.beginPath(); c.roundRect(-340, -25, 680, 50, 14); c.fill();
    c.save(); c.translate(-302, 0); c.fillStyle = col;
    if (ic === 'heart') { c.beginPath(); heartP(0, 2, 22)(c); c.fill(); }
    if (ic === 'check') { c.beginPath(); c.arc(0, 0, 19, 0, TAU); c.fill(); c.strokeStyle = P.wax; c.lineWidth = 5; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(-8, 0); c.lineTo(-2, 7); c.lineTo(9, -7); c.stroke(); }
    if (ic === 'chat') { c.beginPath(); c.ellipse(0, -2, 22, 16, 0, 0, TAU); c.moveTo(-11, 10); c.lineTo(-17, 21); c.lineTo(-1, 13); c.closePath(); c.fill(); c.fillStyle = P.wax; for (const x of [-8, 0, 8]) { c.beginPath(); c.arc(x, -2, 2.6, 0, TAU); c.fill(); } }
    c.restore();
    txt(w, -262, 3, '400 40px LIL', col, 'left'); txt(s, -110, 2, '700 40px CAV', P.cocoa, 'left');
    c.restore(); });
  const k = spring(after(t, OUTRO.ask, .8));
  if (k > 0) { c.save(); c.translate(0, 344); c.scale(Math.min(1.1, k), Math.min(1.1, k)); txt('og ønsk det næste nummer', 0, 0, '700 46px CAV', P.fuchsiaD); c.restore(); }
  c.restore();
}
