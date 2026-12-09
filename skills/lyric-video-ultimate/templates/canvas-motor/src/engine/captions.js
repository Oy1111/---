// Tekst: småord i Playfair italic, normale ord i Cinzel-versaler, nøgleord i hologram-folie (prægede).
// Markup pr. ord i linjeteksten: *ord* = nøgleord, _ord_ = småord.
import { PAL, clamp, lin, mkCanvas, foilFill, easeOutBack, W } from "./lib.js";

const SZ = { norm: 80, small: 64, key: 158, micro: 32 };
const FONT = {
  norm: (s) => `900 ${s}px Cinzel`,
  small: (s) => `italic 700 ${s}px 'Playfair Display'`,
  key: (s) => `900 ${s}px Cinzel`,
  micro: (s) => `700 ${s}px 'Space Mono'`,
};

export function parseLine(txt) {
  return txt.split(/\s+/).filter(Boolean).map((raw) => {
    let kind = "norm", w = raw;
    if (/^\*.*\*[,.!?]?$/.test(raw)) { kind = "key"; w = raw.replace(/\*/g, ""); }
    else if (/^_.*_[,.!?]?$/.test(raw)) { kind = "small"; w = raw.replace(/_/g, ""); }
    return { kind, w };
  });
}

// lav rækker: nøgleord-grupper får egen række, resten fyldes op til maxW
function layout(ctx, words, maxW) {
  const rows = [];
  let cur = null;
  for (let i = 0; i < words.length; i++) {
    const wd = words[i];
    const isKey = wd.kind === "key";
    const txt = wd.kind === "small" ? wd.w : wd.w.toUpperCase();
    if (isKey) {
      if (!cur || cur.type !== "key") { cur = { type: "key", items: [] }; rows.push(cur); }
      cur.items.push({ i, txt, kind: "key" });
    } else {
      if (!cur || cur.type !== "text") { cur = { type: "text", items: [] }; rows.push(cur); }
      cur.items.push({ i, txt, kind: wd.kind });
    }
  }
  // del for lange tekst-rækker
  const out = [];
  for (const r of rows) {
    if (r.type === "key") { out.push(r); continue; }
    let row = { type: "text", items: [] }, wsum = 0;
    for (const it of r.items) {
      ctx.font = FONT[it.kind](SZ[it.kind]);
      const ww = ctx.measureText(it.txt).width + 26;
      if (wsum + ww > maxW && row.items.length) { out.push(row); row = { type: "text", items: [] }; wsum = 0; }
      row.items.push(it); wsum += ww;
    }
    out.push(row);
  }
  // mål og skalér hver række
  for (const r of out) {
    let tot = 0;
    for (const it of r.items) {
      it.size = SZ[it.kind];
      ctx.font = FONT[it.kind](it.size);
      it.w = ctx.measureText(it.txt).width;
      tot += it.w;
    }
    const gap = r.type === "key" ? 34 : 24;
    tot += gap * (r.items.length - 1);
    const lim = r.type === "key" ? 990 : maxW;
    const k = tot > lim ? lim / tot : 1;
    r.k = k; r.gap = gap * k; r.w = tot * k;
    r.h = (r.type === "key" ? SZ.key * 1.02 : Math.max(...r.items.map((it) => it.size)) * 1.12) * k;
  }
  return out;
}

const cache = new Map();
export function drawLine(ctx, t, line, o = {}) {
  // line: { words:[{kind,w,t}], from, to }
  const key = line.id;
  let rows = cache.get(key);
  if (!rows) { rows = layout(ctx, line.words, 1000); cache.set(key, rows); }
  const mode = o.mode || "ink"; // ink | uv | gold
  const fadeIn = lin(t, line.from - 0.12, line.from + 0.05);
  const fadeOut = 1 - lin(t, line.to - 0.08, line.to + 0.1);
  const A = Math.min(fadeIn, fadeOut);
  if (A <= 0) return;
  const totalH = rows.reduce((a, r) => a + r.h, 0) + 8 * (rows.length - 1);
  let y = (o.cy ?? 400) - totalH / 2;
  ctx.save();
  // blød papir-glød bag tekstblokken (læsbarhed over graveringen)
  const bw = Math.max(...rows.map((r) => r.w)) * 0.66 + 150, bh = totalH * 0.72 + 110;
  const gc = o.cy ?? 400;
  ctx.save(); ctx.globalAlpha = A * (o.backing ?? 0.9);
  ctx.translate(W / 2, gc); ctx.scale(bw / bh, 1);
  const gg = ctx.createRadialGradient(0, 0, bh * 0.25, 0, 0, bh);
  const bc = mode === "uv" ? "28,8,60" : "236,229,204";
  gg.addColorStop(0, `rgba(${bc},0.96)`); gg.addColorStop(0.55, `rgba(${bc},0.86)`); gg.addColorStop(0.8, `rgba(${bc},0.4)`); gg.addColorStop(1, `rgba(${bc},0)`);
  ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(0, 0, bh, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
  ctx.textBaseline = "alphabetic"; ctx.textAlign = "left";
  for (const r of rows) {
    let x = W / 2 - r.w / 2;
    const base = y + r.h * 0.8;
    for (const it of r.items) {
      const wd = line.words[it.i];
      const tw = wd.t;
      const on = t >= tw;
      const p = clamp((t - tw) / 0.14);
      const sc = on ? 1 + 0.16 * (1 - easeOutBack(p, 2.2)) * (1 - p) + (1 - p) * 0.12 : 1;
      const alpha = A * (on ? 0.35 + 0.65 * clamp((t - tw) / 0.08) : o.ghost ?? 0.2);
      const size = it.size * r.k;
      const w = it.w * r.k;
      ctx.save();
      ctx.globalAlpha = alpha;
      ctx.translate(x + w / 2, base - size * 0.35);
      ctx.scale(sc, sc);
      ctx.translate(-w / 2, size * 0.35);
      if (it.kind === "key" && on) keyWord(ctx, it.txt, size, t, mode, w);
      else plainWord(ctx, it.txt, it.kind, size, mode, on);
      ctx.restore();
      x += w + r.gap;
    }
    y += r.h + 8;
  }
  ctx.restore();
}

function plainWord(ctx, txt, kind, size, mode, on) {
  ctx.font = FONT[kind](size);
  ctx.lineJoin = "round";
  if (mode === "uv") {
    ctx.shadowColor = "rgba(127,245,255,0.9)"; ctx.shadowBlur = on ? 24 : 0;
    ctx.fillStyle = kind === "small" ? "#ffe9fb" : "#e9fbff";
    ctx.fillText(txt, 0, 0);
    return;
  }
  // papir-halo så teksten kan læses over graveringen
  ctx.save();
  ctx.shadowColor = "rgba(236,229,204,0.95)"; ctx.shadowBlur = 22;
  ctx.strokeStyle = "rgba(236,229,204,0.92)"; ctx.lineWidth = size * 0.2;
  ctx.strokeText(txt, 0, 0);
  ctx.restore();
  ctx.fillStyle = kind === "small" ? PAL.red : "#0f2621";
  if (kind === "micro") ctx.fillStyle = "#0f2621";
  ctx.fillText(txt, 0, 0);
}

function keyWord(ctx, txt, size, t, mode, w) {
  const pad = Math.ceil(size * 0.3);
  const cw = Math.ceil(w + pad * 2), ch = Math.ceil(size * 1.35);
  const off = mkCanvas(cw, ch), x = off.getContext("2d");
  x.font = FONT.key(size); x.textBaseline = "alphabetic";
  x.fillStyle = "#000"; x.fillText(txt, pad, size * 1.02);
  foilFill(x, cw, ch, t * 0.28 + 0.1, { gold: mode === "gold" });
  // præget skygge + halo
  ctx.save();
  ctx.font = FONT.key(size);
  ctx.lineJoin = "round";
  if (mode === "uv") { ctx.shadowColor = "rgba(255,90,209,0.9)"; ctx.shadowBlur = 40; }
  else { ctx.shadowColor = "rgba(236,229,204,1)"; ctx.shadowBlur = 26; }
  ctx.strokeStyle = mode === "uv" ? "rgba(40,10,80,0.9)" : "rgba(236,229,204,0.95)"; ctx.lineWidth = size * 0.16;
  ctx.strokeText(txt, 0, 0);
  ctx.restore();
  ctx.save(); ctx.font = FONT.key(size); ctx.fillStyle = "#0b1f1a"; ctx.fillText(txt, 4, 6); ctx.restore();
  ctx.drawImage(off, -pad, -size * 1.02);
  ctx.save(); ctx.font = FONT.key(size); ctx.strokeStyle = "#0b1f1a"; ctx.lineWidth = 2.2; ctx.strokeText(txt, 0, 0); ctx.restore();
}
