// ============ sikkerhedstryk: guilloche, rammer, mikrotekst, tal, serienumre ============
// Alle tegnes skarpt som vektor OVEN PÅ graveringen, i verdens-koordinater (kameraet er sat).

// guilloche-roset: n vævede bølgekurver om et centrum
function rosette(c, x, y, R, o = {}) {
  const n = o.n || 18, m = o.m || 9, A = o.A ?? R * .16, r0 = o.r0 ?? R * .55, col = o.col || P.ink, lw = o.lw || .9, rot = o.rot || 0;
  c.save(); c.translate(x, y); c.rotate(rot); c.strokeStyle = col; c.lineWidth = lw; c.globalAlpha *= o.a ?? 1;
  const steps = o.steps || 360;
  for (let k = 0; k < n; k++) {
    const ph = k / n * Math.PI * 2 / m;
    c.beginPath();
    for (let i = 0; i <= steps; i++) {
      const th = i / steps * Math.PI * 2;
      const rad = r0 + (R - r0) * .5 * (1 + Math.sin(m * th + ph * m)) + A * Math.sin((m + (o.m2 || 3)) * th - ph * 2) * .35;
      const px = Math.cos(th) * rad, py = Math.sin(th) * rad;
      i ? c.lineTo(px, py) : c.moveTo(px, py);
    }
    c.stroke();
  }
  if (o.ring !== false) { c.lineWidth = lw * 1.4; c.beginPath(); c.arc(0, 0, R + 3, 0, 7); c.stroke(); c.beginPath(); c.arc(0, 0, r0 - 3, 0, 7); c.stroke(); }
  c.restore();
}
// guilloche-bånd langs et rektangel (vandret)
function guillocheBand(c, x, y, w, h, o = {}) {
  const n = o.n || 10, lam = o.lam || 46, col = o.col || P.ink, lw = o.lw || .8;
  c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.strokeStyle = col; c.lineWidth = lw; c.globalAlpha *= o.a ?? 1;
  for (let k = 0; k < n; k++) {
    const ph = k / n * Math.PI * 2;
    for (const s of [1, -1]) {
      c.beginPath();
      for (let px = x - 5; px <= x + w + 5; px += 3) {
        const py = y + h / 2 + s * (h * .42) * Math.sin(px / lam * Math.PI * 2 + ph) * Math.cos(px / (lam * 3.1) + ph * .5);
        px === x - 5 ? c.moveTo(px, py) : c.lineTo(px, py);
      }
      c.stroke();
    }
  }
  c.restore();
}
// reb-ramme om en ellipse (to familier bølger der krydser)
function ropeOval(c, x, y, rx, ry, o = {}) {
  const w = o.w || 26, n = o.n || 6, f = o.f || 90, col = o.col || P.ink, lw = o.lw || .9;
  c.save(); c.strokeStyle = col; c.lineWidth = lw; c.globalAlpha *= o.a ?? 1;
  for (let k = 0; k < n; k++) for (const s of [1, -1]) {
    c.beginPath();
    for (let i = 0; i <= 720; i++) {
      const th = i / 720 * Math.PI * 2, off = (w / 2) * Math.sin(th * f * s + k / n * Math.PI * 2);
      const px = x + Math.cos(th) * (rx + off), py = y + Math.sin(th) * (ry + off);
      i ? c.lineTo(px, py) : c.moveTo(px, py);
    }
    c.stroke();
  }
  c.lineWidth = lw * 2.2; c.beginPath(); c.ellipse(x, y, rx - w / 2 - 4, ry - w / 2 - 4, 0, 0, 7); c.stroke();
  c.lineWidth = lw * 1.2; c.beginPath(); c.ellipse(x, y, rx + w / 2 + 4, ry + w / 2 + 4, 0, 0, 7); c.stroke();
  c.restore();
}
// mikrotekst: gentaget bitte-tekst langs en linje
function microLine(c, x0, y0, x1, y1, txt, o = {}) {
  const px = o.px || 7, col = o.col || P.ink;
  c.save(); c.translate(x0, y0); c.rotate(Math.atan2(y1 - y0, x1 - x0)); c.font = `600 ${px}px Cinzel`; c.fillStyle = col; c.globalAlpha *= o.a ?? .9;
  c.textBaseline = 'middle'; const L = Math.hypot(x1 - x0, y1 - y0); const unit = c.measureText(txt).width;
  if ('letterSpacing' in c) c.letterSpacing = '0px';
  for (let x = 0; x < L; x += unit) c.fillText(txt, x, 0);
  c.restore();
}
function microRing(c, x, y, R, txt, o = {}) {
  const px = o.px || 7; c.save(); c.translate(x, y); c.font = `600 ${px}px Cinzel`; c.fillStyle = o.col || P.ink; c.globalAlpha *= o.a ?? .9;
  c.textAlign = 'center'; c.textBaseline = 'middle';
  const full = txt.repeat(80); let ang = o.rot || 0, i = 0;
  while (ang < (o.rot || 0) + Math.PI * 2 - .01 && i < full.length) {
    const ch = full[i++]; const wch = c.measureText(ch).width;
    c.save(); c.rotate(ang + wch / 2 / R); c.translate(0, -R); c.fillText(ch, 0, 0); c.restore(); ang += wch / R;
  }
  c.restore();
}

// tal/ord med guilloche-linjefyld, kant og (valgfri) farveskiftende blæk, cachet
const NUMC = {};
function engravedText(txt, px, o = {}) {
  const key = txt + '|' + px + '|' + (o.font || '') + '|' + (o.col || '') + '|' + (o.col2 || '') + '|' + (o.line || '');
  if (NUMC[key]) return NUMC[key];
  const font = o.font || `900 ${px}px Cinzel`;
  const m = mk(10, 10).getContext('2d'); m.font = font; if ('letterSpacing' in m && o.ls) m.letterSpacing = o.ls + 'px';
  const tw = Math.ceil(m.measureText(txt).width) + 40, th = Math.ceil(px * 1.3) + 30;
  const cnv = mk(tw, th), c = cnv.getContext('2d'); c.font = font; if ('letterSpacing' in c && o.ls) c.letterSpacing = o.ls + 'px';
  c.textBaseline = 'alphabetic'; const by = Math.round(px * 1.02) + 10;
  const g = c.createLinearGradient(0, 0, tw, th); g.addColorStop(0, o.col || P.ink); g.addColorStop(1, o.col2 || o.col || P.ink);
  // tegn linjerne i en separat lag og mask med teksten
  const L = mk(tw, th), lc = L.getContext('2d'); lc.strokeStyle = g; lc.lineWidth = o.lw || Math.max(1.1, px / 90);
  const sp = o.line || Math.max(3.2, px / 34);
  for (let y = -th; y < th * 2; y += sp) { lc.beginPath(); for (let x = 0; x <= tw; x += 4) { const yy = y + Math.sin(x / (px * .22)) * px * .05 + x * .12; x ? lc.lineTo(x, yy) : lc.moveTo(x, yy); } lc.stroke(); }
  c.globalCompositeOperation = 'source-over'; c.fillStyle = '#000'; c.fillText(txt, 20, by);
  c.globalCompositeOperation = 'source-in'; c.drawImage(L, 0, 0);
  // kontur
  c.globalCompositeOperation = 'source-over'; c.strokeStyle = g; c.lineWidth = o.edge || Math.max(1.2, px / 70); c.strokeText(txt, 20, by);
  return (NUMC[key] = { cnv, tw, th, by, px });
}
function drawEngravedText(c, txt, x, y, px, o = {}) {
  const e = engravedText(txt, px, o);
  c.save(); c.globalAlpha *= o.a ?? 1;
  const ax = o.align === 'left' ? 0 : o.align === 'right' ? 1 : .5;
  const dx = x - (e.tw - 40) * ax - 20, dy = y - e.by;
  if (o.emboss) { c.globalAlpha *= .5; c.filter = 'brightness(3)'; c.drawImage(e.cnv, dx - 1.5, dy - 1.5); c.filter = 'none'; c.globalAlpha /= .5; }
  c.drawImage(e.cnv, dx, dy); c.restore();
  return e.tw - 40;
}
// farveskiftende blæk (OVI): kobber <-> grøn afhængigt af "vinkel" k
function shiftInk(k) { return mixHex(P.copper, P.shiftG, clamp(k)); }

// serienummer i rødt med tal der kan rulle
function serial(c, x, y, txt, o = {}) {
  c.save(); c.font = `700 ${o.px || 30}px Cinzel`; c.fillStyle = o.col || P.red; c.globalAlpha *= o.a ?? .95; c.textAlign = o.align || 'left';
  if ('letterSpacing' in c) c.letterSpacing = (o.ls ?? 3) + 'px'; c.textBaseline = 'alphabetic'; c.fillText(txt, x, y); c.restore();
}
// sol-stråler (glorie) som i gamle graveringer
function glory(c, x, y, r0, r1, n, o = {}) {
  c.save(); c.strokeStyle = o.col || P.ink; c.lineWidth = o.lw || 1; c.globalAlpha *= o.a ?? .8;
  for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + (o.rot || 0); const L = r1 * (i % 2 ? .82 : 1);
    c.beginPath(); c.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0); c.lineTo(x + Math.cos(a) * L, y + Math.sin(a) * L); c.stroke(); }
  c.restore();
}
// rundet rektangel-sti
function rrect(c, x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
// dobbelt ramme med hjørne-rosetter
function plateFrame(c, x, y, w, h, o = {}) {
  const col = o.col || P.ink;
  c.save(); c.strokeStyle = col; c.globalAlpha *= o.a ?? 1;
  c.lineWidth = 2.4; rrect(c, x, y, w, h, 14); c.stroke();
  c.lineWidth = .9; rrect(c, x + 10, y + 10, w - 20, h - 20, 10); c.stroke();
  guillocheBand(c, x + 14, y + 13, w - 28, 18, { col, n: 6, lam: 34, lw: .7 });
  guillocheBand(c, x + 14, y + h - 31, w - 28, 18, { col, n: 6, lam: 34, lw: .7 });
  c.restore();
}
