// Fælles værktøjer til "Graveret seddel"-stilen: easing, rng, gravering (skravering),
// guilloche-rosetter, papir, hologram-folie, stempler. Alt er ren canvas-2D.

export const W = 1080, H = 1920;
export const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const lin = (t, a, b) => clamp((t - a) / (b - a));
export const mix = (a, b, k) => a + (b - a) * k;
export const ease = (k) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
export const easeOut = (k) => 1 - Math.pow(1 - k, 3);
export const easeIn = (k) => k * k * k;
export const easeOutBack = (k, s = 1.7) => 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2);
export const smooth = (k) => k * k * (3 - 2 * k);
export const rng = (seed) => {
  let s = seed >>> 0 || 1;
  return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
};
export const noise1 = (x) => {
  const i = Math.floor(x), f = x - i;
  const h = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
  const u = f * f * (3 - 2 * f);
  return mix(h(i), h(i + 1), u) * 2 - 1;
};

export const PAL = {
  desk: "#0b1411", desk2: "#14231d",
  paper: "#ece5cc", paper2: "#e2dab9", paperShade: "#cfc6a2",
  ink: "#16302a", ink2: "#2f5d4c", inkMid: "#6f9580", inkLight: "#a9c1ae",
  red: "#b5222b", gold: "#c8a24e", goldHi: "#f3dc95", goldLo: "#7d5d1f",
  uv: "#1a0b3d", uvGlow: "#7ff5ff", uvYellow: "#fff04a", uvPink: "#ff5ad1",
  sepia: "#5a3b22",
};

export function mkCanvas(w, h) {
  const c = typeof OffscreenCanvas !== "undefined" ? new OffscreenCanvas(w, h) : Object.assign(document.createElement("canvas"), { width: w, height: h });
  return c;
}

// ---------- gravering: variabel-bredde linjer (skravering) ----------
// fill(ctx, clipFn, opts): skraverer et område. clipFn(ctx) tegner stien (beginPath ... ) der klippes til.
// opts: angle (grader), spacing, weight(x,y)->0..1 (andel af spacing), color, bbox [x0,y0,x1,y1], step, wave(x,y)->offset
export function hatch(ctx, clipFn, o) {
  const { angle = 0, spacing = 6, weight = () => 0.4, color = PAL.ink, bbox, step = 4, wave = null, minW = 0.06 } = o;
  ctx.save();
  if (clipFn) { ctx.beginPath(); clipFn(ctx); ctx.clip(); }
  ctx.fillStyle = color;
  const [x0, y0, x1, y1] = bbox;
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  const R = Math.hypot(x1 - x0, y1 - y0) / 2 + spacing;
  const th = (angle * Math.PI) / 180, ca = Math.cos(th), sa = Math.sin(th);
  for (let v = -R; v <= R; v += spacing) {
    const top = [], bot = [];
    let open = false;
    const flush = () => {
      if (top.length > 1) {
        ctx.beginPath();
        ctx.moveTo(top[0][0], top[0][1]);
        for (let i = 1; i < top.length; i++) ctx.lineTo(top[i][0], top[i][1]);
        for (let i = bot.length - 1; i >= 0; i--) ctx.lineTo(bot[i][0], bot[i][1]);
        ctx.closePath();
        ctx.fill();
      }
      top.length = 0; bot.length = 0; open = false;
    };
    for (let u = -R; u <= R; u += step) {
      let x = cx + u * ca - v * sa, y = cy + u * sa + v * ca;
      if (wave) { const off = wave(x, y); x += -sa * off; y += ca * off; }
      if (x < x0 - spacing || x > x1 + spacing || y < y0 - spacing || y > y1 + spacing) { if (open) flush(); continue; }
      const w = clamp(weight(x, y), 0, 1.2) * spacing * 0.5;
      if (w < minW) { if (open) flush(); continue; }
      open = true;
      top.push([x - sa * w, y + ca * w]);
      bot.push([x + sa * w, y - ca * w]);
    }
    flush();
  }
  ctx.restore();
}

// Klassisk graverings-fyld af en form med lys fra en retning: tone 0..1 (0 = lys, 1 = mørk)
export function engraveShape(ctx, pathFn, bbox, tone, o = {}) {
  const sp = o.spacing || 5;
  const ang = o.angle ?? -20;
  const w = typeof tone === "function" ? tone : () => tone;
  hatch(ctx, pathFn, { angle: ang, spacing: sp, weight: (x, y) => w(x, y) * 1.1, color: o.color || PAL.ink, bbox, step: o.step || 3, wave: o.wave });
  if (o.cross !== false) {
    hatch(ctx, pathFn, { angle: ang + 70, spacing: sp * 1.1, weight: (x, y) => clamp((w(x, y) - 0.55) / 0.45) * 0.9, color: o.color || PAL.ink, bbox, step: o.step || 3 });
  }
  if (o.outline !== false) {
    ctx.save(); ctx.beginPath(); pathFn(ctx); ctx.strokeStyle = o.color || PAL.ink; ctx.lineWidth = o.lw || 1.6; ctx.lineJoin = "round"; ctx.stroke(); ctx.restore();
  }
}

// ---------- guilloche ----------
// hypotrochoid-rosette: R, r, d, antal kopier (n) med faseforskydning
export function rosette(ctx, cx, cy, o) {
  const { R = 100, r = 37, d = 60, copies = 18, color = PAL.ink2, lw = 0.8, rot = 0, scaleY = 1, steps = 900, alpha = 1, inner = 0 } = o;
  ctx.save();
  ctx.translate(cx, cy);
  ctx.rotate(rot);
  ctx.scale(1, scaleY);
  ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.globalAlpha *= alpha;
  const g = gcd(Math.round(R), Math.round(r));
  const turns = Math.round(r) / g;
  for (let c = 0; c < copies; c++) {
    const ph = (c / copies) * (2 * Math.PI) / (R / g);
    ctx.beginPath();
    for (let i = 0; i <= steps; i++) {
      const t = (i / steps) * 2 * Math.PI * turns;
      let x = (R - r) * Math.cos(t + ph) + d * Math.cos(((R - r) / r) * t + ph);
      let y = (R - r) * Math.sin(t + ph) - d * Math.sin(((R - r) / r) * t + ph);
      if (inner) { const L = Math.hypot(x, y) || 1; const k = (inner + L * (1 - inner / (R - r + d))) / L; x *= k; y *= k; }
      i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.stroke();
  }
  ctx.restore();
}
function gcd(a, b) { return b ? gcd(b, a % b) : a; }

// guilloche-bånd: sammenflettede sinusbølger langs en lige linje (bruges til rammer)
export function guillocheBand(ctx, x0, y0, x1, y1, o = {}) {
  const { amp = 10, waves = 40, lines = 7, color = PAL.ink2, lw = 0.7, phase = 0 } = o;
  const L = Math.hypot(x1 - x0, y1 - y0), ang = Math.atan2(y1 - y0, x1 - x0);
  ctx.save(); ctx.translate(x0, y0); ctx.rotate(ang);
  ctx.strokeStyle = color; ctx.lineWidth = lw;
  for (let k = 0; k < lines; k++) {
    const ph = (k / lines) * Math.PI * 2 + phase;
    for (const sgn of [1, -1]) {
      ctx.beginPath();
      for (let s = 0; s <= L; s += 2) {
        const y = sgn * amp * Math.sin((s / L) * waves * Math.PI * 2 + ph) * (0.55 + 0.45 * Math.cos((s / L) * waves * Math.PI + ph * 0.5));
        s ? ctx.lineTo(s, y) : ctx.moveTo(s, y);
      }
      ctx.stroke();
    }
  }
  ctx.restore();
}

// guilloche-ellipse-ramme (oval portrætramme)
export function guillocheOval(ctx, cx, cy, rx, ry, o = {}) {
  const { band = 26, waves = 90, lines = 6, color = PAL.ink2, lw = 0.75 } = o;
  ctx.save(); ctx.strokeStyle = color; ctx.lineWidth = lw;
  for (let k = 0; k < lines; k++) {
    const ph = (k / lines) * Math.PI * 2;
    ctx.beginPath();
    for (let i = 0; i <= 1440; i++) {
      const a = (i / 1440) * Math.PI * 2;
      const off = band * 0.5 * Math.sin(a * waves + ph);
      const x = cx + (rx + off) * Math.cos(a), y = cy + (ry + off) * Math.sin(a);
      i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.stroke();
  }
  // tynde kantlinjer
  ctx.lineWidth = lw * 2;
  for (const d of [-band * 0.62, band * 0.62]) {
    ctx.beginPath(); ctx.ellipse(cx, cy, rx + d, ry + d, 0, 0, Math.PI * 2); ctx.stroke();
  }
  ctx.restore();
}

// ---------- papir ----------
export function paperTexture(w, h, seed = 3, o = {}) {
  const c = mkCanvas(w, h), x = c.getContext("2d");
  const base = o.base || PAL.paper;
  x.fillStyle = base; x.fillRect(0, 0, w, h);
  // svag grøn/creme gradient som på sikkerhedspapir
  const g = x.createLinearGradient(0, 0, w, h);
  g.addColorStop(0, "rgba(190,214,190,0.18)"); g.addColorStop(0.5, "rgba(255,248,225,0.10)"); g.addColorStop(1, "rgba(206,190,150,0.20)");
  x.fillStyle = g; x.fillRect(0, 0, w, h);
  // korn
  const id = x.getImageData(0, 0, w, h), d = id.data, r = rng(seed);
  for (let i = 0; i < d.length; i += 4) { const n = (r() - 0.5) * 14; d[i] += n; d[i + 1] += n; d[i + 2] += n * 0.9; }
  x.putImageData(id, 0, 0);
  // fibre (røde og blå hår)
  const nf = Math.round((w * h) / 9000 * (o.fibers ?? 1));
  for (let i = 0; i < nf; i++) {
    const fx = r() * w, fy = r() * h, L = 6 + r() * 16, a = r() * Math.PI * 2, bend = (r() - 0.5) * 0.8;
    x.strokeStyle = r() < 0.55 ? "rgba(181,34,43,0.55)" : "rgba(58,95,168,0.5)";
    x.lineWidth = 0.6 + r() * 0.6;
    x.beginPath(); x.moveTo(fx, fy);
    x.quadraticCurveTo(fx + Math.cos(a + bend) * L * 0.6, fy + Math.sin(a + bend) * L * 0.6, fx + Math.cos(a) * L, fy + Math.sin(a) * L);
    x.stroke();
  }
  return c;
}

// ---------- hologram-folie ----------
// fylder det, der allerede er tegnet med alpha i en lille canvas, med regnbuefolie der skifter med "vinkel" ph
export function foilFill(x, w, h, ph, o = {}) {
  x.save();
  x.globalCompositeOperation = "source-in";
  const g = x.createLinearGradient(0, 0, w, h * 0.6);
  const stops = o.gold ? ["#7d5d1f", "#f3dc95", "#c8a24e", "#fff6cf", "#8c6a25", "#e9c870", "#7d5d1f"]
    : ["#ff7ad9", "#ffe66b", "#7cffb2", "#6fd8ff", "#b48bff", "#ff7ad9", "#ffe66b"];
  for (let i = 0; i < stops.length; i++) {
    let p = (i / (stops.length - 1) + ph) % 1; if (p < 0) p += 1;
    g.addColorStop(p, stops[i]);
  }
  x.fillStyle = g; x.fillRect(0, 0, w, h);
  // diffraktions-striber
  x.globalCompositeOperation = "source-atop";
  x.globalAlpha = o.gold ? 0.25 : 0.35;
  for (let i = -h; i < w; i += 9) {
    x.strokeStyle = i % 18 === 0 ? "rgba(255,255,255,0.9)" : "rgba(40,20,90,0.35)";
    x.lineWidth = 2; x.beginPath(); x.moveTo(i, 0); x.lineTo(i + h, h); x.stroke();
  }
  // glans der fejer hen over
  x.globalAlpha = 1;
  const sx = ((ph * 1.7) % 1) * (w + h) * 1.3 - h;
  const s = x.createLinearGradient(sx, 0, sx + h * 0.9, h);
  s.addColorStop(0, "rgba(255,255,255,0)"); s.addColorStop(0.5, "rgba(255,255,255,0.75)"); s.addColorStop(1, "rgba(255,255,255,0)");
  x.fillStyle = s; x.fillRect(0, 0, w, h);
  x.restore();
}

// ---------- tekst-hjælpere ----------
export function spaced(ctx, txt, x, y, track) {
  // tegn tekst med ekstra bogstavafstand, centreret på x
  const ws = [...txt].map((ch) => ctx.measureText(ch).width);
  const tot = ws.reduce((a, b) => a + b, 0) + track * (ws.length - 1);
  let cx = x - tot / 2;
  const al = ctx.textAlign; ctx.textAlign = "left";
  [...txt].forEach((ch, i) => { ctx.fillText(ch, cx, y); cx += ws[i] + track; });
  ctx.textAlign = al;
  return tot;
}
export function textOnArc(ctx, txt, cx, cy, r, a0, track = 0, inward = false) {
  // tekst langs en bue; a0 = midtervinkel (radianer, 0 = højre, -PI/2 = top)
  const ws = [...txt].map((ch) => ctx.measureText(ch).width + track);
  const tot = ws.reduce((a, b) => a + b, 0);
  let a = a0 - (tot / r) / 2 * (inward ? -1 : 1);
  const al = ctx.textAlign; ctx.textAlign = "center";
  [...txt].forEach((ch, i) => {
    const da = ws[i] / r * (inward ? -1 : 1);
    const am = a + da / 2;
    ctx.save(); ctx.translate(cx + r * Math.cos(am), cy + r * Math.sin(am)); ctx.rotate(am + (inward ? -Math.PI / 2 : Math.PI / 2));
    ctx.fillText(ch, 0, 0); ctx.restore();
    a += da;
  });
  ctx.textAlign = al;
}
