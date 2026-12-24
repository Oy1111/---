// Teksturer til tekst-laget, genereret én gang i browseren: penselstrøg ("swash") og malings-fyld til bogstaver.
import { rng } from "../paint/engine";

const cache = new Map<string, string>();
const hexRgb = (h: string) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];

/** Et tykt, vandret penselstrøg med børstespor og flossede ender (PNG data-URL). */
export const swash = (col: string, seed = 1) => {
  const key = "sw" + col + seed;
  const hit = cache.get(key);
  if (hit) return hit;
  const W = 1200, H = 320;
  const c = document.createElement("canvas"); c.width = W; c.height = H;
  const g = c.getContext("2d")!;
  const r = rng(seed * 31 + 7);
  const [R, G, B] = hexRgb(col);
  // hovedform: mange vandrette børstehår med varierende længde
  for (let i = 0; i < 520; i++) {
    const y = 40 + r() * 240;
    const edge = Math.abs(y - 160) / 120; // 0 midt, 1 kant
    const x0 = 20 + r() * 90 + edge * edge * 120 * r();
    const x1 = W - 20 - r() * 90 - edge * edge * 160 * r();
    const f = 0.82 + r() * 0.3;
    g.strokeStyle = `rgba(${Math.min(255, R * f) | 0},${Math.min(255, G * f) | 0},${Math.min(255, B * f) | 0},${0.55 + r() * 0.45})`;
    g.lineWidth = 2 + r() * 7;
    g.beginPath();
    g.moveTo(x0, y);
    g.bezierCurveTo(W * 0.3, y + (r() - 0.5) * 16, W * 0.7, y + (r() - 0.5) * 16, x1, y + (r() - 0.5) * 22);
    g.stroke();
  }
  // lyse og mørke kamme (impasto)
  for (let i = 0; i < 90; i++) {
    const y = 50 + r() * 220, x0 = 60 + r() * 300, x1 = x0 + 200 + r() * 700;
    g.strokeStyle = r() < 0.5 ? "rgba(255,248,230,.28)" : "rgba(0,0,0,.22)";
    g.lineWidth = 1 + r() * 2.5;
    g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y + (r() - 0.5) * 8); g.stroke();
  }
  const url = c.toDataURL("image/png");
  cache.set(key, url);
  return url;
};

/** Malingsfyld til bogstaver: lodret gradient + vandrette spartelstriber. */
export const paintFill = (c1: string, c2: string, seed = 2) => {
  const key = "pf" + c1 + c2 + seed;
  const hit = cache.get(key);
  if (hit) return hit;
  const W = 900, H = 300;
  const c = document.createElement("canvas"); c.width = W; c.height = H;
  const g = c.getContext("2d")!;
  const gr = g.createLinearGradient(0, 0, 0, H);
  gr.addColorStop(0, c1); gr.addColorStop(1, c2);
  g.fillStyle = gr; g.fillRect(0, 0, W, H);
  const r = rng(seed * 17 + 3);
  for (let i = 0; i < 260; i++) {
    const y = r() * H, x0 = r() * W - 100, len = 80 + r() * 380;
    g.strokeStyle = r() < 0.55 ? `rgba(255,252,240,${0.1 + r() * 0.25})` : `rgba(60,30,10,${0.06 + r() * 0.16})`;
    g.lineWidth = 1 + r() * 5;
    g.beginPath(); g.moveTo(x0, y); g.quadraticCurveTo(x0 + len / 2, y + (r() - 0.5) * 18, x0 + len, y + (r() - 0.5) * 10); g.stroke();
  }
  const url = c.toDataURL("image/png");
  cache.set(key, url);
  return url;
};
