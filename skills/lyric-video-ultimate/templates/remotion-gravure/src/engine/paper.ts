// Forberegnede teksturer: papir, fibre, guilloche-undertryk, korn. Beregnes én gang pr. fane.
export const NW = 1080, NH = 1920; // seddel i note-koordinater
export const WIN = {x: 52, y: 640, w: 976, h: 1068}; // vignet-vinduet
export const PAL = {
  paper: [236, 230, 211], ink: [24, 54, 44], red: [128, 36, 26], gold: [214, 172, 86],
  tintG: '#c4d4bd', tintR: '#e6c7b5', tintB: '#bfcfd8', tintY: '#e8dba8',
  table: '#0b0c0b', uvPaper: [34, 18, 70],
};
export const hash = (x: number, y: number, s = 0) => {
  let h = (x * 374761393 + y * 668265263 + s * 2147483647) | 0;
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
};
export const rng = (seed: number) => {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
};
const mk = (w: number, h: number) => {
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  return c;
};

function valueNoise(w: number, h: number, cell: number, seed: number) {
  const gw = Math.ceil(w / cell) + 2, gh = Math.ceil(h / cell) + 2;
  const g = new Float32Array(gw * gh);
  for (let i = 0; i < g.length; i++) g[i] = hash(i % gw, (i / gw) | 0, seed);
  return (x: number, y: number) => {
    const fx = x / cell, fy = y / cell, ix = fx | 0, iy = fy | 0, tx = fx - ix, ty = fy - iy;
    const sx = tx * tx * (3 - 2 * tx), sy = ty * ty * (3 - 2 * ty);
    const a = g[iy * gw + ix], b = g[iy * gw + ix + 1], c = g[(iy + 1) * gw + ix], d = g[(iy + 1) * gw + ix + 1];
    return a + (b - a) * sx + (c - a) * sy + (a - b - c + d) * sx * sy;
  };
}

let cache: any = null;
export function assets() {
  if (cache) return cache;
  // --- papir
  const paper = mk(NW, NH), pc = paper.getContext('2d')!;
  const img = pc.createImageData(NW, NH), d = img.data;
  const n1 = valueNoise(NW, NH, 180, 1), n2 = valueNoise(NW, NH, 40, 2), n3 = valueNoise(NW, NH, 7, 3);
  for (let y = 0; y < NH; y++) for (let x = 0; x < NW; x++) {
    const i = (y * NW + x) * 4;
    const v = (n1(x, y) - 0.5) * 16 + (n2(x, y) - 0.5) * 7 + (n3(x, y) - 0.5) * 6 + (hash(x, y, 9) - 0.5) * 5;
    const ex = Math.min(x, NW - x, y, NH - y);
    const edge = ex < 30 ? (30 - ex) * 0.45 : 0;
    d[i] = PAL.paper[0] + v - edge; d[i + 1] = PAL.paper[1] + v - edge * 1.05; d[i + 2] = PAL.paper[2] + v * 1.1 - edge * 1.4; d[i + 3] = 255;
  }
  pc.putImageData(img, 0, 0);
  // fibre (synlige svagt i papiret, gløder i UV)
  const uvFib = mk(NW, NH), uc = uvFib.getContext('2d')!;
  const r = rng(77);
  for (let k = 0; k < 520; k++) {
    const x = r() * NW, y = r() * NH, a = r() * Math.PI * 2, L = 8 + r() * 22, bend = (r() - 0.5) * 10;
    const col = ['#c23b3b', '#3a5ec2', '#6a8f5a', '#a08a60'][k % 4];
    const uvc = ['#ff5a7a', '#5ad7ff', '#d8ff4a', '#ffd34a'][k % 4];
    for (const [ctx, c, w, al] of [[pc, col, 0.9, 0.55], [uc, uvc, 1.6, 0.95]] as const) {
      ctx.strokeStyle = c; ctx.globalAlpha = al; ctx.lineWidth = w;
      ctx.beginPath(); ctx.moveTo(x, y);
      ctx.quadraticCurveTo(x + Math.cos(a) * L * 0.5 - Math.sin(a) * bend, y + Math.sin(a) * L * 0.5 + Math.cos(a) * bend, x + Math.cos(a) * L, y + Math.sin(a) * L);
      ctx.stroke();
    }
  }
  pc.globalAlpha = 1; uc.globalAlpha = 1;

  // --- guilloche-undertryk (1,5x opløsning)
  const SC = 1.5;
  const deco = mk(NW * SC, NH * SC), dc = deco.getContext('2d')!;
  dc.scale(SC, SC);
  const rosette = (cx: number, cy: number, R: number, r0: number, dd: number, col: string, lw: number, rot = 0, sy = 1) => {
    dc.strokeStyle = col; dc.lineWidth = lw; dc.beginPath();
    const N = 2600, turns = 2 * Math.PI * 17;
    for (let i = 0; i <= N; i++) {
      const t = (i / N) * turns;
      const k = (R - r0) / r0;
      let x = (R - r0) * Math.cos(t) + dd * Math.cos(k * t);
      let y = (R - r0) * Math.sin(t) - dd * Math.sin(k * t);
      const c = Math.cos(rot), s = Math.sin(rot);
      [x, y] = [x * c - y * s, (x * s + y * c) * sy];
      if (i === 0) dc.moveTo(cx + x, cy + y); else dc.lineTo(cx + x, cy + y);
    }
    dc.stroke();
  };
  // stor roset bag teksten + mindre i hjørnerne
  dc.globalAlpha = 0.55;
  rosette(540, 400, 300, 17.6470588, 120, PAL.tintG, 0.9);
  rosette(540, 400, 220, 13.75, 70, PAL.tintR, 0.8, 0.1);
  dc.globalAlpha = 0.5;
  for (const [cx, cy] of [[150, 1800], [930, 1800], [150, 170], [930, 170]]) rosette(cx, cy, 80, 5, 30, PAL.tintB, 0.7);
  // bølgebånd (guilloche) langs top og bund
  const band = (y0: number, h: number, col: string, n: number, ph: number) => {
    dc.strokeStyle = col; dc.lineWidth = 0.8;
    for (let k = 0; k < n; k++) {
      dc.beginPath();
      for (let x = 30; x <= NW - 30; x += 3) {
        const y = y0 + h / 2 + Math.sin(x * 0.045 + k * 0.42 + ph) * h * 0.42 * Math.cos(x * 0.006 + k * 0.1);
        if (x === 30) dc.moveTo(x, y); else dc.lineTo(x, y);
      }
      dc.stroke();
    }
  };
  dc.globalAlpha = 0.6;
  band(1720, 70, PAL.tintG, 16, 0); band(1720, 70, PAL.tintR, 10, 1.3);
  band(46, 74, PAL.tintB, 14, 0.5);
  dc.globalAlpha = 1;
  // regnbue-tryk (iris-print) som blød tone over hele sedlen
  const ir = dc.createLinearGradient(0, 0, 0, NH);
  ir.addColorStop(0, 'rgba(190,210,200,0.22)'); ir.addColorStop(0.35, 'rgba(232,206,170,0.18)'); ir.addColorStop(0.7, 'rgba(200,190,215,0.16)'); ir.addColorStop(1, 'rgba(190,212,196,0.22)');
  dc.fillStyle = ir; dc.fillRect(0, 0, NW, NH);

  // --- korn (4 varianter, halv opløsning)
  const grain: HTMLCanvasElement[] = [];
  for (let g = 0; g < 4; g++) {
    const c = mk(540, 960), cx = c.getContext('2d')!, im = cx.createImageData(540, 960);
    for (let i = 0; i < im.data.length; i += 4) {
      const v = 128 + (hash(i, g, 5) - 0.5) * 120;
      im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255;
    }
    cx.putImageData(im, 0, 0); grain.push(c);
  }
  // --- bordplade (mørkt træ)
  const table = mk(540, 960), tc = table.getContext('2d')!;
  const ti = tc.createImageData(540, 960), tn = valueNoise(540, 960, 30, 11);
  for (let y = 0; y < 960; y++) for (let x = 0; x < 540; x++) {
    const i = (y * 540 + x) * 4;
    const gr = Math.sin(x * 0.09 + tn(x, y * 0.15) * 9) * 0.5 + 0.5;
    const v = 10 + gr * 9 + (hash(x, y, 3) - 0.5) * 6;
    ti.data[i] = v * 1.25; ti.data[i + 1] = v * 0.95; ti.data[i + 2] = v * 0.7; ti.data[i + 3] = 255;
  }
  tc.putImageData(ti, 0, 0);
  cache = {paper, uvFib, deco, grain, table, mk};
  return cache;
}
export {mk};
