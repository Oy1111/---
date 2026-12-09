import * as THREE from "three";
import { random } from "remotion";

/** Canvas-teksturer: filt, bræt, facader, sjetoner, sedler, telefon, skilte. */
export const canvasTex = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void, repeat?: [number, number]) => {
  const c = document.createElement("canvas");
  c.width = w;
  c.height = h;
  draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  if (repeat) {
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(repeat[0], repeat[1]);
  }
  return t;
};

const noise = (g: CanvasRenderingContext2D, w: number, h: number, n: number, a: number, seed: string, light = false) => {
  for (let i = 0; i < n; i++) {
    const x = random(seed + "x" + i) * w;
    const y = random(seed + "y" + i) * h;
    g.fillStyle = light ? `rgba(255,255,255,${a * random(seed + "a" + i)})` : `rgba(0,0,0,${a * random(seed + "a" + i)})`;
    g.fillRect(x, y, 1 + random(seed + "s" + i) * 2, 1 + random(seed + "t" + i) * 2);
  }
};

/** Grønt casino-filt med et trykt spillebræt-spor (felter med navne) rundt om dioramaet. */
export const feltTex = () =>
  canvasTex(2048, 2048, (g) => {
    const S = 2048;
    const gr = g.createRadialGradient(S / 2, S / 2, 100, S / 2, S / 2, S * 0.72);
    gr.addColorStop(0, "#1d6b45");
    gr.addColorStop(0.55, "#145236");
    gr.addColorStop(1, "#07241a");
    g.fillStyle = gr;
    g.fillRect(0, 0, S, S);
    noise(g, S, S, 160000, 0.18, "felt");
    noise(g, S, S, 60000, 0.05, "feltl", true);
    // spor: felter i en ring (filt-plan 32x32 enheder -> 64 px pr. enhed)
    const U = S / 32;
    const c = S / 2;
    const R0 = 5.6 * U;
    const R1 = 8.0 * U;
    g.strokeStyle = "rgba(255,236,190,.55)";
    g.lineWidth = 4;
    g.strokeRect(c - R1, c - R1, R1 * 2, R1 * 2);
    g.strokeRect(c - R0, c - R0, R0 * 2, R0 * 2);
    const names = ["START", "ALL IN", "×2", "SVERIGE", "CASINO", "×2", "HABEZ", "BLOKKEN", "×2", "SUGO", "SAHEB", "×2"];
    const per = 7; // felter pr. side
    let k = 0;
    for (let side = 0; side < 4; side++) {
      for (let i = 0; i < per; i++) {
        const a = -R1 + (i * (2 * R1)) / per;
        const b = a + (2 * R1) / per;
        g.save();
        g.translate(c, c);
        g.rotate((side * Math.PI) / 2);
        g.beginPath();
        g.moveTo(a, R0);
        g.lineTo(a, R1);
        g.stroke();
        if (i % 2 === 1) {
          const nm = names[k % names.length];
          k++;
          g.fillStyle = "rgba(255,236,190,.62)";
          g.font = "bold 46px Anton, sans-serif";
          g.textAlign = "center";
          g.translate((a + b) / 2, (R0 + R1) / 2 + 16);
          g.fillText(nm, 0, 0);
        } else {
          g.fillStyle = i % 4 === 0 ? "rgba(190,30,40,.35)" : "rgba(10,10,10,.28)";
          g.fillRect(a + 6, R0 + 6, b - a - 12, 22);
        }
        g.restore();
      }
    }
    // hjørner
    g.fillStyle = "rgba(255,236,190,.7)";
    g.font = "bold 64px Anton, sans-serif";
    g.textAlign = "center";
    const corners: [number, number, string][] = [
      [c - 6.8 * U, c + 6.9 * U + 22, "START"],
      [c + 6.8 * U, c + 6.9 * U + 22, "×2"],
      [c - 6.8 * U, c - 6.7 * U + 22, "HABEZ"],
      [c + 6.8 * U, c - 6.7 * U + 22, "SVERIGE"],
    ];
    for (const [x, y, s] of corners) g.fillText(s, x, y);
    // guldkant
    g.strokeStyle = "rgba(230,190,110,.35)";
    g.lineWidth = 10;
    g.strokeRect(c - 13 * U, c - 13 * U, 26 * U, 26 * U);
  });

/** Plinthens top: asfalt, vej-ring med striber, gård med fliser. */
export const groundTex = () =>
  canvasTex(1024, 1024, (g) => {
    const S = 1024;
    const U = S / 9.4; // 9.4 enheder
    g.fillStyle = "#2a2c31";
    g.fillRect(0, 0, S, S);
    noise(g, S, S, 50000, 0.3, "asf");
    noise(g, S, S, 20000, 0.08, "asfl", true);
    const c = S / 2;
    // vej-ring (halv-størrelse 4.1, bredde .7)
    g.strokeStyle = "#16171a";
    g.lineWidth = 0.72 * U;
    g.beginPath();
    g.roundRect(c - 4.1 * U, c - 4.1 * U, 8.2 * U, 8.2 * U, 0.6 * U);
    g.stroke();
    g.strokeStyle = "rgba(240,220,160,.75)";
    g.lineWidth = 3;
    g.setLineDash([18, 16]);
    g.stroke();
    g.setLineDash([]);
    // fortov-kant
    g.strokeStyle = "#5a5c60";
    g.lineWidth = 5;
    g.beginPath();
    g.roundRect(c - 3.72 * U, c - 3.72 * U, 7.44 * U, 7.44 * U, 0.4 * U);
    g.stroke();
    // gård: fliser
    g.fillStyle = "#4a4740";
    g.fillRect(c - 2.3 * U, c - 2.1 * U, 4.6 * U, 5.4 * U);
    g.strokeStyle = "rgba(0,0,0,.35)";
    g.lineWidth = 1.5;
    for (let x = c - 2.3 * U; x < c + 2.3 * U; x += 0.25 * U) {
      g.beginPath(); g.moveTo(x, c - 2.1 * U); g.lineTo(x, c + 3.3 * U); g.stroke();
    }
    for (let y = c - 2.1 * U; y < c + 3.3 * U; y += 0.25 * U) {
      g.beginPath(); g.moveTo(c - 2.3 * U, y); g.lineTo(c + 2.3 * U, y); g.stroke();
    }
    noise(g, S, S, 8000, 0.15, "gd");
    // græsplæner
    g.fillStyle = "#1f3a22";
    g.fillRect(c + 1.5 * U, c + 2.2 * U, 1.8 * U, 1.2 * U);
    g.fillRect(c - 3.4 * U, c + 2.7 * U, 1.3 * U, 0.8 * U);
  });

/** Facade: beton-elementer + vinduesgitter. emissive = kun de tændte vinduer. */
export const facadeTex = (cols: number, rows: number, seed: string, emissive: boolean, litFrac = 0.45, warm = true) =>
  canvasTex(cols * 48, rows * 64, (g) => {
    const w = cols * 48;
    const h = rows * 64;
    if (!emissive) {
      g.fillStyle = "#8d8577";
      g.fillRect(0, 0, w, h);
      noise(g, w, h, w * h * 0.08, 0.25, seed + "n");
      // element-fuger
      g.strokeStyle = "rgba(40,36,30,.6)";
      g.lineWidth = 2;
      for (let r = 0; r <= rows; r++) { g.beginPath(); g.moveTo(0, r * 64); g.lineTo(w, r * 64); g.stroke(); }
      for (let c = 0; c <= cols; c += 2) { g.beginPath(); g.moveTo(c * 48, 0); g.lineTo(c * 48, h); g.stroke(); }
      // snavs-striber
      for (let i = 0; i < cols * 2; i++) {
        const x = random(seed + "st" + i) * w;
        const gr = g.createLinearGradient(0, 0, 0, h);
        gr.addColorStop(0, "rgba(30,25,20,0)");
        gr.addColorStop(1, "rgba(30,25,20,.25)");
        g.fillStyle = gr;
        g.fillRect(x, random(seed + "sy" + i) * h * 0.5, 3, h);
      }
    } else {
      g.fillStyle = "#000";
      g.fillRect(0, 0, w, h);
    }
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const x = c * 48 + 9;
        const y = r * 64 + 14;
        const lit = random(seed + "w" + r + "_" + c) < litFrac;
        const tone = random(seed + "tone" + r + "_" + c);
        if (!emissive) {
          g.fillStyle = "#1b1d22";
          g.fillRect(x - 2, y - 2, 34, 40);
          g.fillStyle = "#30343c";
          g.fillRect(x, y, 30, 36);
          g.fillStyle = "#6e675b";
          g.fillRect(x - 4, y + 36, 38, 4); // sålbænk
        } else if (lit) {
          const col = warm ? (tone < 0.7 ? [255, 196, 110] : tone < 0.9 ? [255, 230, 180] : [140, 190, 255]) : [150, 200, 255];
          const gr = g.createLinearGradient(0, y, 0, y + 36);
          gr.addColorStop(0, `rgb(${col[0]},${col[1]},${col[2]})`);
          gr.addColorStop(1, `rgb(${col[0] * 0.6},${col[1] * 0.5},${col[2] * 0.4})`);
          g.fillStyle = gr;
          g.fillRect(x, y, 30, 36);
          // gardin / silhuet
          if (tone > 0.5) {
            g.fillStyle = "rgba(60,30,10,.55)";
            g.fillRect(x, y, 9, 36);
            g.fillRect(x + 21, y, 9, 36);
          }
          if (tone < 0.12) {
            g.fillStyle = "rgba(20,10,5,.8)";
            g.beginPath(); g.arc(x + 15, y + 16, 5, 0, 7); g.fill();
            g.fillRect(x + 9, y + 21, 12, 15);
          }
          g.fillStyle = "rgba(0,0,0,.6)";
          g.fillRect(x + 14, y, 2, 36);
        }
      }
    }
  });

/** Sjetong: farvet ring med hvide indlæg og værdi i midten. */
export const chipTex = (col: string, val: string) =>
  canvasTex(256, 256, (g) => {
    g.fillStyle = col;
    g.beginPath(); g.arc(128, 128, 128, 0, 7); g.fill();
    g.fillStyle = "#f4efe2";
    for (let i = 0; i < 8; i++) {
      g.save(); g.translate(128, 128); g.rotate((i * Math.PI) / 4);
      g.fillRect(-14, -126, 28, 34);
      g.restore();
    }
    g.strokeStyle = "rgba(255,255,255,.7)"; g.lineWidth = 4; g.setLineDash([8, 8]);
    g.beginPath(); g.arc(128, 128, 78, 0, 7); g.stroke(); g.setLineDash([]);
    g.fillStyle = "rgba(0,0,0,.15)"; g.beginPath(); g.arc(128, 128, 74, 0, 7); g.fill();
    g.fillStyle = "#fff"; g.font = "bold 64px Anton, sans-serif"; g.textAlign = "center"; g.fillText(val, 128, 152);
  });

export const chipSideTex = (col: string) =>
  canvasTex(512, 32, (g) => {
    g.fillStyle = col; g.fillRect(0, 0, 512, 32);
    g.fillStyle = "#f4efe2";
    for (let i = 0; i < 8; i++) g.fillRect(i * 64 + 18, 0, 28, 32);
  });

/** Pengeseddel (generisk, ingen rigtig valuta-grafik). */
export const billTex = (hue = 0) =>
  canvasTex(256, 128, (g) => {
    const cols = ["#b8c9a6", "#d9b98c", "#a9b6d6"];
    g.fillStyle = cols[hue % 3]; g.fillRect(0, 0, 256, 128);
    g.strokeStyle = "rgba(40,50,30,.6)"; g.lineWidth = 3; g.strokeRect(8, 8, 240, 112);
    g.fillStyle = "rgba(40,50,30,.25)"; g.beginPath(); g.arc(190, 64, 38, 0, 7); g.fill();
    g.fillStyle = "rgba(30,40,25,.85)"; g.font = "bold 44px Anton, sans-serif"; g.fillText("1000", 22, 60);
    g.font = "bold 20px sans-serif"; g.fillText("SUGO BANK", 22, 100);
    for (let i = 0; i < 9; i++) { g.fillStyle = "rgba(40,50,30,.2)"; g.fillRect(120 + i * 6, 20, 2, 88); }
  });

/** Telefonskærm: indgående opkald fra SVERIGE. */
export const phoneTex = () =>
  canvasTex(512, 1024, (g) => {
    const gr = g.createLinearGradient(0, 0, 0, 1024);
    gr.addColorStop(0, "#0b2a5a"); gr.addColorStop(0.6, "#0a1530"); gr.addColorStop(1, "#05070f");
    g.fillStyle = gr; g.fillRect(0, 0, 512, 1024);
    g.fillStyle = "#fff"; g.textAlign = "center";
    g.font = "34px sans-serif"; g.fillText("indgående opkald", 256, 170);
    // flag-cirkel (blå/gul kors – farver, ikke logo)
    g.save(); g.beginPath(); g.arc(256, 360, 110, 0, 7); g.clip();
    g.fillStyle = "#1a5fb4"; g.fillRect(146, 250, 220, 220);
    g.fillStyle = "#ffd21a"; g.fillRect(146, 340, 220, 38); g.fillRect(212, 250, 38, 220);
    g.restore();
    g.font = "bold 92px Anton, sans-serif"; g.fillText("KONTAKT", 256, 590);
    g.font = "bold 46px sans-serif"; g.fillStyle = "#ffd21a"; g.fillText("SVERIGE", 256, 652);
    g.fillStyle = "#ff3b30"; g.beginPath(); g.arc(140, 870, 62, 0, 7); g.fill();
    g.fillStyle = "#34c759"; g.beginPath(); g.arc(372, 870, 62, 0, 7); g.fill();
    g.fillStyle = "#fff"; g.font = "bold 60px sans-serif"; g.fillText("✕", 140, 892); g.fillText("✆", 372, 892);
  });

/** Skilt-tekst (lysende). */
export const signTex = (txt: string, fg = "#ffd36a", bg = "rgba(0,0,0,0)", w = 512, h = 160, font = 110) =>
  canvasTex(w, h, (g) => {
    g.fillStyle = bg; g.fillRect(0, 0, w, h);
    g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle";
    g.font = `bold ${font}px Anton, sans-serif`;
    g.shadowColor = fg; g.shadowBlur = 18;
    g.fillText(txt, w / 2, h / 2 + 6);
  });

/** Roulette-skive set ovenfra. */
export const rouletteTex = () =>
  canvasTex(1024, 1024, (g) => {
    const c = 512;
    g.fillStyle = "#3a1d0c"; g.beginPath(); g.arc(c, c, 512, 0, 7); g.fill();
    const n = 37;
    for (let i = 0; i < n; i++) {
      const a0 = (i / n) * Math.PI * 2;
      const a1 = ((i + 1) / n) * Math.PI * 2;
      g.fillStyle = i === 0 ? "#0f7a3a" : i % 2 ? "#b3141f" : "#111";
      g.beginPath(); g.moveTo(c, c); g.arc(c, c, 470, a0, a1); g.closePath(); g.fill();
      g.save(); g.translate(c, c); g.rotate((a0 + a1) / 2 + Math.PI / 2);
      g.fillStyle = "#f4efe2"; g.font = "bold 30px Anton, sans-serif"; g.textAlign = "center";
      g.fillText(String((i * 7) % 37), 0, -430);
      g.restore();
    }
    g.fillStyle = "#5a2e12"; g.beginPath(); g.arc(c, c, 330, 0, 7); g.fill();
    g.strokeStyle = "#d9b25a"; g.lineWidth = 10;
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2;
      g.beginPath(); g.moveTo(c + Math.cos(a) * 330, c + Math.sin(a) * 330); g.lineTo(c + Math.cos(a) * 390, c + Math.sin(a) * 390); g.stroke();
    }
    const gr = g.createRadialGradient(c, c, 0, c, c, 330);
    gr.addColorStop(0, "#f0d28a"); gr.addColorStop(0.25, "#b98a3a"); gr.addColorStop(1, "#4a2510");
    g.fillStyle = gr; g.beginPath(); g.arc(c, c, 200, 0, 7); g.fill();
    g.strokeStyle = "#e8c878"; g.lineWidth = 14;
    for (let i = 0; i < 4; i++) {
      const a = (i * Math.PI) / 2;
      g.beginPath(); g.moveTo(c, c); g.lineTo(c + Math.cos(a) * 170, c + Math.sin(a) * 170); g.stroke();
    }
  });

/** Blød rund glød til sprites. */
export const glowTex = () =>
  canvasTex(128, 128, (g) => {
    const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    gr.addColorStop(0, "rgba(255,255,255,1)");
    gr.addColorStop(0.25, "rgba(255,255,255,.55)");
    gr.addColorStop(1, "rgba(255,255,255,0)");
    g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  });

/** Træ/lædermønster til bordkanten. */
export const leatherTex = () =>
  canvasTex(512, 512, (g) => {
    g.fillStyle = "#2a120c"; g.fillRect(0, 0, 512, 512);
    noise(g, 512, 512, 40000, 0.35, "lth");
    noise(g, 512, 512, 8000, 0.06, "lthl", true);
  }, [8, 1]);

/** Terning-side med øjne. */
export const dieTex = (n: number) =>
  canvasTex(256, 256, (g) => {
    g.fillStyle = "#f3efe6"; g.fillRect(0, 0, 256, 256);
    const gr = g.createRadialGradient(128, 128, 60, 128, 128, 190);
    gr.addColorStop(0, "rgba(0,0,0,0)"); gr.addColorStop(1, "rgba(0,0,0,.12)");
    g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
    const P: Record<number, [number, number][]> = {
      1: [[128, 128]],
      2: [[70, 70], [186, 186]],
      3: [[64, 64], [128, 128], [192, 192]],
      4: [[70, 70], [186, 70], [70, 186], [186, 186]],
      5: [[64, 64], [192, 64], [128, 128], [64, 192], [192, 192]],
      6: [[70, 60], [186, 60], [70, 128], [186, 128], [70, 196], [186, 196]],
    };
    g.fillStyle = n === 1 ? "#b3141f" : "#151515";
    for (const [x, y] of P[n]) { g.beginPath(); g.arc(x, y, n === 1 ? 30 : 22, 0, 7); g.fill(); }
  });

/** Champagne-etiket. */
export const labelTex = () =>
  canvasTex(512, 256, (g) => {
    g.fillStyle = "#111"; g.fillRect(0, 0, 512, 256);
    g.strokeStyle = "#d9b25a"; g.lineWidth = 6; g.strokeRect(14, 14, 484, 228);
    g.fillStyle = "#e8c878"; g.textAlign = "center"; g.font = "bold 70px Anton, sans-serif"; g.fillText("SUGO", 256, 120);
    g.font = "italic 30px serif"; g.fillText("brut · réserve", 256, 175);
  });
