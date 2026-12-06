import * as THREE from "three";
import { random } from "remotion";

/** Canvas-teksturer (laves én gang pr. nøgle og caches). */
const cache = new Map<string, THREE.Texture>();
export const canvasTex = (key: string, w: number, h: number, draw: (g: CanvasRenderingContext2D) => void, repeat?: [number, number]) => {
  const hit = cache.get(key);
  if (hit) return hit;
  const c = document.createElement("canvas"); c.width = w; c.height = h;
  draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); }
  cache.set(key, t);
  return t;
};

export const glowTex = (color: string) =>
  canvasTex(`glow${color}`, 128, 128, (g) => {
    const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, "#ffffff"); gr.addColorStop(0.18, color); gr.addColorStop(0.5, color + "44"); gr.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  });

/** anamorfisk streg */
export const flareTex = () =>
  canvasTex("flare", 512, 64, (g) => {
    const gr = g.createLinearGradient(0, 0, 512, 0); gr.addColorStop(0, "rgba(0,0,0,0)"); gr.addColorStop(0.5, "#ffe2b0"); gr.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = gr; g.fillRect(0, 26, 512, 12);
    const g2 = g.createRadialGradient(256, 32, 0, 256, 32, 30); g2.addColorStop(0, "#ffffff"); g2.addColorStop(1, "rgba(255,200,140,0)");
    g.fillStyle = g2; g.fillRect(200, 0, 112, 64);
  });

/** hvid maske med stort falsk smil */
export const maskTex = () =>
  canvasTex("mask", 256, 256, (g) => {
    g.fillStyle = "#f2efe8"; g.beginPath(); g.ellipse(128, 128, 110, 124, 0, 0, Math.PI * 2); g.fill();
    g.fillStyle = "#0a0a0c";
    [86, 170].forEach((x) => { g.beginPath(); g.ellipse(x, 104, 22, 12, x < 128 ? 0.25 : -0.25, 0, Math.PI * 2); g.fill(); });
    g.beginPath(); g.moveTo(52, 158); g.quadraticCurveTo(128, 250, 204, 158); g.quadraticCurveTo(128, 205, 52, 158); g.fill();
    g.fillStyle = "#f2efe8"; for (let i = 0; i < 8; i++) g.fillRect(70 + i * 15, 168, 9, 14);
    g.fillStyle = "rgba(200,40,60,0.6)"; [66, 190].forEach((x) => { g.beginPath(); g.arc(x, 150, 14, 0, Math.PI * 2); g.fill(); });
  });

export const billTex = () =>
  canvasTex("bill", 256, 128, (g) => {
    g.fillStyle = "#d8c9a0"; g.fillRect(0, 0, 256, 128);
    g.strokeStyle = "#7a6a3a"; g.lineWidth = 4; g.strokeRect(8, 8, 240, 112);
    g.fillStyle = "#6a5a2a"; g.font = "bold 54px Anton, sans-serif"; g.textAlign = "center"; g.fillText("500", 160, 84);
    g.beginPath(); g.arc(64, 64, 30, 0, Math.PI * 2); g.fill();
  });

/** mobil: chat der skriver… → ingen beskeder */
export const phoneTex = (kind: "typing" | "none" | "dark") =>
  canvasTex(`phone${kind}`, 256, 512, (g) => {
    if (kind === "dark") { g.fillStyle = "#050507"; g.fillRect(0, 0, 256, 512); return; }
    const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, "#14182a"); gr.addColorStop(1, "#06070c");
    g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
    g.fillStyle = "#fff"; g.textAlign = "center"; g.font = "bold 22px sans-serif"; g.fillText("BROR", 128, 52);
    g.fillStyle = "rgba(255,255,255,.25)"; g.fillRect(0, 70, 256, 1);
    g.fillStyle = "#2b2d36"; g.beginPath(); g.roundRect(16, 110, 160, 46, 22); g.fill();
    g.fillStyle = "#fff"; g.font = "18px sans-serif"; g.textAlign = "left"; g.fillText("hvor er du??", 32, 140);
    g.fillStyle = "#2f7cf6"; g.beginPath(); g.roundRect(110, 176, 130, 46, 22); g.fill();
    g.fillStyle = "#fff"; g.fillText("ude.", 150, 206);
    if (kind === "typing") {
      g.fillStyle = "#2b2d36"; g.beginPath(); g.roundRect(16, 250, 84, 46, 22); g.fill();
      g.fillStyle = "#cfd3de"; [38, 58, 78].forEach((x) => { g.beginPath(); g.arc(x, 273, 6, 0, Math.PI * 2); g.fill(); });
    } else {
      g.fillStyle = "#8a8e9a"; g.font = "italic 18px sans-serif"; g.textAlign = "center"; g.fillText("ingen nye beskeder", 128, 300);
    }
  });

/** flip-ur: "HH:MM" */
export const clockTex = (s: string, alarm = false) =>
  canvasTex(`clock${s}${alarm}`, 512, 200, (g) => {
    g.fillStyle = "#0c0c0e"; g.fillRect(0, 0, 512, 200);
    const d = s.replace(":", "");
    for (let i = 0; i < 4; i++) {
      const x = 22 + i * 120 + (i > 1 ? 24 : 0);
      g.fillStyle = "#1c1c20"; g.beginPath(); g.roundRect(x, 18, 104, 164, 10); g.fill();
      g.fillStyle = alarm ? "#ff5a4a" : "#f2ead8"; g.font = "bold 140px Anton, sans-serif"; g.textAlign = "center"; g.fillText(d[i], x + 52, 160);
      g.fillStyle = "#050506"; g.fillRect(x, 98, 104, 4);
    }
    g.fillStyle = alarm ? "#ff5a4a" : "#f2ead8"; g.beginPath(); g.arc(256, 76, 8, 0, Math.PI * 2); g.arc(256, 124, 8, 0, Math.PI * 2); g.fill();
  });

export const plankTex = () =>
  canvasTex("plank", 512, 512, (g) => {
    for (let i = 0; i < 8; i++) {
      const base = 70 + random(`pl${i}`) * 30;
      g.fillStyle = `rgb(${base},${base * 0.78},${base * 0.6})`; g.fillRect(0, i * 64, 512, 64);
      for (let k = 0; k < 60; k++) {
        g.fillStyle = `rgba(0,0,0,${0.06 + random(`pk${i}${k}`) * 0.08})`;
        g.fillRect(random(`px${i}${k}`) * 512, i * 64 + random(`py${i}${k}`) * 60, 40 + random(`pw${i}${k}`) * 160, 1.5);
      }
      g.fillStyle = "rgba(0,0,0,.65)"; g.fillRect(0, i * 64 + 61, 512, 3);
      g.fillStyle = "rgba(0,0,0,.4)"; g.fillRect(((i * 197) % 400) + 40, i * 64, 3, 64);
    }
  }, [1, 1]);

export const wallTex = () =>
  canvasTex("wall", 512, 512, (g) => {
    g.fillStyle = "#3a3a40"; g.fillRect(0, 0, 512, 512);
    for (let i = 0; i < 6000; i++) { g.fillStyle = `rgba(${random(`w${i}`) < 0.5 ? "0,0,0" : "255,255,255"},0.035)`; g.fillRect(random(`wx${i}`) * 512, random(`wy${i}`) * 512, 3, 3); }
  }, [3, 2]);

export const floorTex = () =>
  canvasTex("floor", 512, 512, (g) => {
    for (let i = 0; i < 8; i++) {
      const b = 80 + random(`f${i}`) * 25;
      g.fillStyle = `rgb(${b},${b * 0.7},${b * 0.48})`; g.fillRect(i * 64, 0, 64, 512);
      for (let k = 0; k < 40; k++) { g.fillStyle = `rgba(40,20,10,${0.08 + random(`fk${i}${k}`) * 0.1})`; g.fillRect(i * 64 + random(`fx${i}${k}`) * 60, random(`fy${i}${k}`) * 512, 1.5, 30 + random(`fl${i}${k}`) * 120); }
      g.fillStyle = "rgba(0,0,0,.5)"; g.fillRect(i * 64 + 62, 0, 2, 512);
      g.fillRect(i * 64, (i * 173) % 512, 64, 2);
    }
  }, [2, 2]);

/** byens nattelys gennem soveværelsesvinduet */
export const nightCityTex = () =>
  canvasTex("nightcity", 512, 512, (g) => {
    const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, "#050816"); gr.addColorStop(1, "#1a1a3a");
    g.fillStyle = gr; g.fillRect(0, 0, 512, 512);
    for (let i = 0; i < 14; i++) {
      const x = i * 40 - 10 + random(`nc${i}`) * 10, h = 150 + random(`nh${i}`) * 260, w = 34 + random(`nw${i}`) * 20;
      g.fillStyle = "#07080f"; g.fillRect(x, 512 - h, w, h);
      for (let y = 512 - h + 10; y < 500; y += 16) for (let xx = x + 5; xx < x + w - 6; xx += 10) if (random(`nl${i}${y}${xx}`) < 0.2) { g.fillStyle = random(`nk${i}${y}${xx}`) < 0.8 ? "#ffc676" : "#9cc4ff"; g.fillRect(xx, y, 5, 7); }
    }
  });

/** kystby i silhuet (havn) – med få tændte vinduer */
export const shoreTex = () =>
  canvasTex("shore", 2048, 256, (g) => {
    g.clearRect(0, 0, 2048, 256);
    let x = 0, i = 0;
    while (x < 2048) {
      const w = 40 + random(`sw${i}`) * 90, h = 40 + random(`sh${i}`) * 140;
      g.fillStyle = "#070a12"; g.fillRect(x, 256 - h, w, h);
      if (random(`sr${i}`) < 0.3) { g.beginPath(); g.moveTo(x, 256 - h); g.lineTo(x + w / 2, 256 - h - 30); g.lineTo(x + w, 256 - h); g.fill(); }
      if (random(`sc${i}`) < 0.12) { g.fillRect(x + w / 2, 256 - h - 120, 6, 120); g.fillRect(x + w / 2 - 60, 256 - h - 120, 140, 6); }
      for (let y = 256 - h + 8; y < 250; y += 12) for (let xx = x + 4; xx < x + w - 4; xx += 9) if (random(`sl${i}${y}${xx}`) < 0.12) { g.fillStyle = "#ffbf70"; g.fillRect(xx, y, 4, 5); g.fillStyle = "#070a12"; }
      x += w + 2; i++;
    }
  });

/** blød bølge-normalmap (tileable sinus-støj) */
export const waterNormal = () =>
  canvasTex("waternormal", 256, 256, (g) => {
    const img = g.createImageData(256, 256);
    for (let y = 0; y < 256; y++)
      for (let x = 0; x < 256; x++) {
        const u = (x / 256) * Math.PI * 2, v = (y / 256) * Math.PI * 2;
        const dx = Math.cos(u * 3 + Math.sin(v * 2)) * 0.5 + Math.cos(u * 7 + v * 5) * 0.3 + Math.cos(u * 13 - v * 4) * 0.2;
        const dy = Math.cos(v * 4 + Math.sin(u * 3)) * 0.5 + Math.cos(v * 9 - u * 3) * 0.3 + Math.cos(v * 15 + u * 6) * 0.2;
        const i = (y * 256 + x) * 4;
        img.data[i] = 128 + dx * 70; img.data[i + 1] = 128 + dy * 70; img.data[i + 2] = 255; img.data[i + 3] = 255;
      }
    g.putImageData(img, 0, 0);
  }, [40, 40]);

/** omgivelses-kort (equirect) til refleksioner i vand og metal */
export const envTex = (top: string, hor: string, bot: string, sun?: [number, number, string]) => {
  const t = canvasTex(`env${top}${hor}${bot}${sun?.join()}`, 512, 256, (g) => {
    const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, top); gr.addColorStop(0.49, hor); gr.addColorStop(0.51, bot); gr.addColorStop(1, "#000");
    g.fillStyle = gr; g.fillRect(0, 0, 512, 256);
    if (sun) { const r = g.createRadialGradient(sun[0], sun[1], 0, sun[0], sun[1], 90); r.addColorStop(0, "#ffffff"); r.addColorStop(0.2, sun[2]); r.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = r; g.fillRect(0, 0, 512, 256); }
  });
  t.mapping = THREE.EquirectangularReflectionMapping;
  return t;
};
