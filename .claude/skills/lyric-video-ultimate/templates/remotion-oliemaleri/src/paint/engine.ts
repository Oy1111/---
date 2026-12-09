// Oliemaleri-motor: scenen tegnes glat i et base-canvas (halv opløsning), og males derefter over
// med penselstrøg, der tager farven fra basen og lægger sig langs kanterne (flow fra gradienten).
// Strøgene "koger" (nyt sæt hver 3. frame) som ægte malet animation, og et relief-lag (emboss) giver impasto.
export const W = 1080;
export const H = 1920;
export const BS = 0.5; // base-skala
export const BW = W * BS;
export const BH = H * BS;

export const rng = (seed: number) => {
  let a = seed >>> 0;
  return () => {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
};

type StrokeSet = {
  n: number;
  x: Float32Array; y: Float32Array; l: Float32Array; w: Float32Array; a: Float32Array; j: Float32Array; hl: Uint8Array;
  sn: number;
  sx: Float32Array; sy: Float32Array; sl: Float32Array; sw: Float32Array; sa: Float32Array; sj: Float32Array;
};

const NSETS = 5;
const sets: StrokeSet[] = [];
const makeSet = (seed: number): StrokeSet => {
  const r = rng(seed * 7919 + 13);
  const sp = 13;
  const cols = Math.ceil(W / sp) + 1, rows = Math.ceil(H / sp) + 1;
  const n = cols * rows;
  const s: StrokeSet = {
    n, x: new Float32Array(n), y: new Float32Array(n), l: new Float32Array(n), w: new Float32Array(n), a: new Float32Array(n), j: new Float32Array(n), hl: new Uint8Array(n),
    sn: 0, sx: new Float32Array(0), sy: new Float32Array(0), sl: new Float32Array(0), sw: new Float32Array(0), sa: new Float32Array(0), sj: new Float32Array(0),
  };
  // tilfældig rækkefølge, så strøgene overlapper naturligt
  const order = Array.from({ length: n }, (_, i) => i);
  for (let i = n - 1; i > 0; i--) { const k = Math.floor(r() * (i + 1)); const tmp = order[i]; order[i] = order[k]; order[k] = tmp; }
  for (let q = 0; q < n; q++) {
    const i = order[q];
    const cx = (i % cols) * sp, cy = Math.floor(i / cols) * sp;
    s.x[q] = cx + (r() - 0.5) * sp * 1.4;
    s.y[q] = cy + (r() - 0.5) * sp * 1.4;
    s.l[q] = 24 + r() * 26;
    s.w[q] = 8 + r() * 7;
    s.a[q] = (r() - 0.5) * 0.5;
    s.j[q] = (r() - 0.5) * 0.16;
    s.hl[q] = r() < 0.45 ? 1 : 0;
  }
  const ssp = 6.5;
  const sc = Math.ceil(W / ssp), sr = Math.ceil(H / ssp);
  const sn = sc * sr;
  s.sn = sn;
  s.sx = new Float32Array(sn); s.sy = new Float32Array(sn); s.sl = new Float32Array(sn); s.sw = new Float32Array(sn); s.sa = new Float32Array(sn); s.sj = new Float32Array(sn);
  for (let i = 0; i < sn; i++) {
    s.sx[i] = (i % sc) * ssp + (r() - 0.5) * ssp * 1.2;
    s.sy[i] = Math.floor(i / sc) * ssp + (r() - 0.5) * ssp * 1.2;
    s.sl[i] = 8 + r() * 8;
    s.sw[i] = 3 + r() * 2.5;
    s.sa[i] = (r() - 0.5) * 0.35;
    s.sj[i] = (r() - 0.5) * 0.12;
  }
  return s;
};
const getSet = (k: number) => {
  if (!sets.length) for (let i = 0; i < NSETS; i++) sets.push(makeSet(i + 1));
  return sets[k % NSETS];
};

let base: HTMLCanvasElement | null = null;
let small: HTMLCanvasElement | null = null;
let reliefC: HTMLCanvasElement | null = null;
let weave: HTMLCanvasElement | null = null;
const mk = (w: number, h: number) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; };

const makeWeave = () => {
  const c = mk(512, 512);
  const g = c.getContext("2d")!;
  const id = g.createImageData(512, 512);
  const r = rng(99);
  for (let y = 0; y < 512; y++) for (let x = 0; x < 512; x++) {
    const wv = Math.sin(x * 1.7) * Math.sin(y * 1.7);
    const v = 128 + wv * 14 + (r() - 0.5) * 22;
    const o = (y * 512 + x) * 4; id.data[o] = v; id.data[o + 1] = v; id.data[o + 2] = v; id.data[o + 3] = 255;
  }
  g.putImageData(id, 0, 0);
  return c;
};

export type Painted = {
  base: (ctx: CanvasRenderingContext2D) => void; // tegnes i 1080x1920-koordinater (skaleres automatisk)
  top?: (ctx: CanvasRenderingContext2D) => void; // skarpe lag oven på malingen (lys, partikler)
  paint?: number; // 0..1 hvor meget pensel (1 = fuldt maleri)
  detail?: number; // tærskel-faktor for små strøg (højere = flere detaljestrøg)
};

const GW = 135, GH = 240; // flow-gitter

export const renderPainted = (out: HTMLCanvasElement, frame: number, p: Painted) => {
  if (!base) { base = mk(BW, BH); small = mk(BW, BH); reliefC = mk(BW, BH); weave = makeWeave(); }
  const b = base.getContext("2d", { willReadFrequently: true })!;
  b.setTransform(BS, 0, 0, BS, 0, 0);
  b.globalAlpha = 1; b.globalCompositeOperation = "source-over";
  b.fillStyle = "#000"; b.fillRect(0, 0, W, H);
  p.base(b);
  b.setTransform(1, 0, 0, 1, 0, 0); b.globalAlpha = 1; b.globalCompositeOperation = "source-over"; b.filter = "none";
  const img = b.getImageData(0, 0, BW, BH).data;

  const o = out.getContext("2d")!;
  o.setTransform(1, 0, 0, 1, 0, 0);
  o.globalAlpha = 1; o.globalCompositeOperation = "source-over";
  o.imageSmoothingEnabled = true;
  o.drawImage(base, 0, 0, W, H);

  const amt = p.paint ?? 1;
  if (amt > 0.01) {
    // flow: luminans på et 135x240-gitter → sobel
    const L = new Float32Array(GW * GH);
    for (let gy = 0; gy < GH; gy++) for (let gx = 0; gx < GW; gx++) {
      const px = gx * 4 + 2, py = gy * 4 + 2;
      const q = (py * BW + px) * 4;
      L[gy * GW + gx] = img[q] * 0.3 + img[q + 1] * 0.59 + img[q + 2] * 0.11;
    }
    const GX = new Float32Array(GW * GH), GY = new Float32Array(GW * GH);
    for (let gy = 1; gy < GH - 1; gy++) for (let gx = 1; gx < GW - 1; gx++) {
      const i = gy * GW + gx;
      GX[i] = L[i + 1 - GW] + 2 * L[i + 1] + L[i + 1 + GW] - L[i - 1 - GW] - 2 * L[i - 1] - L[i - 1 + GW];
      GY[i] = L[i + GW - 1] + 2 * L[i + GW] + L[i + GW + 1] - L[i - GW - 1] - 2 * L[i - GW] - L[i - GW + 1];
    }
    // glat strukturtensor (boks 3x3 to gange)
    const sxx = new Float32Array(GW * GH), syy = new Float32Array(GW * GH), sxy = new Float32Array(GW * GH);
    for (let i = 0; i < GW * GH; i++) { sxx[i] = GX[i] * GX[i]; syy[i] = GY[i] * GY[i]; sxy[i] = GX[i] * GY[i]; }
    const box = (A: Float32Array) => {
      const T = new Float32Array(A.length);
      for (let pass = 0; pass < 2; pass++) {
        const src = pass === 0 ? A : T, dst = pass === 0 ? T : A;
        for (let gy = 0; gy < GH; gy++) for (let gx = 0; gx < GW; gx++) {
          let s = 0, c = 0;
          for (let dy = -2; dy <= 2; dy++) { const yy = gy + dy; if (yy < 0 || yy >= GH) continue; for (let dx = -2; dx <= 2; dx++) { const xx = gx + dx; if (xx < 0 || xx >= GW) continue; s += src[yy * GW + xx]; c++; } }
          dst[gy * GW + gx] = s / c;
        }
      }
    };
    box(sxx); box(syy); box(sxy);
    const ANG = new Float32Array(GW * GH), MAG = new Float32Array(GW * GH);
    for (let i = 0; i < GW * GH; i++) {
      // retning langs kanten = vinkelret på gradientens hovedretning
      const th = 0.5 * Math.atan2(2 * sxy[i], sxx[i] - syy[i]);
      const m = Math.sqrt(sxx[i] + syy[i]);
      const k = Math.min(1, m / 60);
      const def = -0.55 + Math.sin(i * 0.013) * 0.3; // standard: skrå penselføring
      const along = th + Math.PI / 2;
      // bland mod standardretningen, hvor der ikke er struktur
      const ax = Math.cos(along) * k + Math.cos(def) * (1 - k), ay = Math.sin(along) * k + Math.sin(def) * (1 - k);
      ANG[i] = Math.atan2(ay, ax);
      MAG[i] = Math.sqrt(GX[i] * GX[i] + GY[i] * GY[i]);
    }
    const S = getSet(Math.floor(frame / 3));
    const col = (x: number, y: number, j: number) => {
      let px = (x * BS) | 0, py = (y * BS) | 0;
      if (px < 0) px = 0; else if (px >= BW) px = BW - 1;
      if (py < 0) py = 0; else if (py >= BH) py = BH - 1;
      const q = (py * BW + px) * 4;
      const f = 1 + j;
      return [img[q] * f, img[q + 1] * f, img[q + 2] * (f - j * 0.3)];
    };
    const gi = (x: number, y: number) => {
      let gx = (x / 8) | 0, gy = (y / 8) | 0;
      if (gx < 0) gx = 0; else if (gx >= GW) gx = GW - 1;
      if (gy < 0) gy = 0; else if (gy >= GH) gy = GH - 1;
      return gy * GW + gx;
    };
    o.globalAlpha = 0.88 * amt;
    const leaf = (l: number, w: number) => {
      o.beginPath();
      o.moveTo(-l * 0.5, 0);
      o.quadraticCurveTo(-l * 0.1, -w * 0.75, l * 0.5, -w * 0.15);
      o.quadraticCurveTo(l * 0.55, w * 0.2, l * 0.3, w * 0.35);
      o.quadraticCurveTo(-l * 0.1, w * 0.7, -l * 0.5, 0);
      o.fill();
    };
    for (let i = 0; i < S.n; i++) {
      const x = S.x[i], y = S.y[i];
      const g = gi(x, y);
      if (MAG[g] > 90) continue; // på skarpe kanter overlades til små strøg
      const a = ANG[g] + S.a[i];
      const c = col(x, y, S.j[i]);
      o.fillStyle = `rgb(${c[0] | 0},${c[1] | 0},${c[2] | 0})`;
      const ca = Math.cos(a), sa = Math.sin(a);
      o.setTransform(ca, sa, -sa, ca, x, y);
      leaf(S.l[i], S.w[i]);
      if (S.hl[i]) {
        // tofarvet strøg: lysere "børstekant" på den ene side
        o.fillStyle = `rgb(${Math.min(255, c[0] * 1.13 + 6) | 0},${Math.min(255, c[1] * 1.12 + 5) | 0},${Math.min(255, c[2] * 1.08 + 4) | 0})`;
        o.translate(0, -S.w[i] * 0.22);
        leaf(S.l[i] * 0.72, S.w[i] * 0.38);
      }
    }
    const thr = 34 / (p.detail ?? 1);
    o.globalAlpha = 0.92 * amt;
    for (let i = 0; i < S.sn; i++) {
      const x = S.sx[i], y = S.sy[i];
      const g = gi(x, y);
      if (MAG[g] < thr) continue;
      const a = ANG[g] + S.sa[i];
      const c = col(x, y, S.sj[i]);
      o.fillStyle = `rgb(${c[0] | 0},${c[1] | 0},${c[2] | 0})`;
      const ca = Math.cos(a), sa = Math.sin(a);
      o.setTransform(ca, sa, -sa, ca, x, y);
      leaf(S.sl[i], S.sw[i]);
    }
    o.setTransform(1, 0, 0, 1, 0, 0);
    o.globalAlpha = 1;

    // impasto-relief: emboss af det malede billede (halv opløsning), lagt på med overlay
    const sm = small!.getContext("2d", { willReadFrequently: true })!;
    sm.drawImage(out, 0, 0, BW, BH);
    const pd = sm.getImageData(0, 0, BW, BH);
    const d = pd.data;
    const rc = reliefC!.getContext("2d")!;
    const rd = rc.createImageData(BW, BH);
    const R = rd.data;
    for (let y = 1; y < BH; y++) {
      for (let x = 1; x < BW; x++) {
        const q = (y * BW + x) * 4;
        const q2 = ((y - 1) * BW + (x - 1)) * 4;
        const l1 = d[q] + d[q + 1] + d[q + 2];
        const l2 = d[q2] + d[q2 + 1] + d[q2 + 2];
        let v = 128 + (l2 - l1) * 0.22;
        if (v < 0) v = 0; else if (v > 255) v = 255;
        R[q] = v; R[q + 1] = v; R[q + 2] = v; R[q + 3] = 255;
      }
    }
    rc.putImageData(rd, 0, 0);
    o.globalCompositeOperation = "overlay";
    o.globalAlpha = 0.55 * amt;
    o.drawImage(reliefC!, 0, 0, W, H);
    o.globalAlpha = 0.22;
    const pat = o.createPattern(weave!, "repeat")!;
    o.fillStyle = pat;
    o.fillRect(0, 0, W, H);
    o.globalCompositeOperation = "source-over";
    o.globalAlpha = 1;
  }
  if (p.top) p.top(o);
  o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = "source-over";
};
