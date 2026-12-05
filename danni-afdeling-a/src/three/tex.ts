import * as THREE from "three";

/** Canvas-teksturer til skilte, skærme, sedler, polaroids osv. */
export const canvasTex = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => {
  const c = document.createElement("canvas"); c.width = w; c.height = h;
  draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
};

export const phoneScreen = (kind: "lock" | "mom" | "gps" | "rent" | "chat") =>
  canvasTex(256, 512, (g) => {
    const gr = g.createLinearGradient(0, 0, 0, 512);
    gr.addColorStop(0, kind === "mom" ? "#3a1a2a" : "#1a2a5a"); gr.addColorStop(1, "#120a1e");
    g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
    g.fillStyle = "#fff"; g.textAlign = "center";
    if (kind === "lock") {
      g.font = "bold 72px Anton, sans-serif"; g.fillText("03:12", 128, 140);
      g.font = "18px sans-serif"; g.fillText("lørdag 22. november", 128, 172);
      ["BROR · hvor er du?", "MOR ♥ · ring til mig", "UKENDT · 3 opkald"].forEach((m, i) => {
        g.fillStyle = "rgba(255,255,255,0.16)"; g.beginPath(); g.roundRect(18, 220 + i * 76, 220, 60, 14); g.fill();
        g.fillStyle = "#fff"; g.font = "bold 17px sans-serif"; g.textAlign = "left"; g.fillText(m, 32, 256 + i * 76); g.textAlign = "center";
      });
    } else if (kind === "mom") {
      g.font = "20px sans-serif"; g.fillText("indgående opkald", 128, 90);
      g.fillStyle = "#c86a8a"; g.beginPath(); g.arc(128, 190, 60, 0, Math.PI * 2); g.fill();
      g.fillStyle = "#fff"; g.font = "bold 60px Anton, sans-serif"; g.fillText("M", 128, 212);
      g.font = "bold 46px Anton, sans-serif"; g.fillText("MOR ♥", 128, 310);
      g.fillStyle = "#ff8a8a"; g.font = "18px sans-serif"; g.fillText("12 ubesvarede opkald", 128, 345);
      g.fillStyle = "#ff3b30"; g.beginPath(); g.arc(70, 440, 34, 0, Math.PI * 2); g.fill();
      g.fillStyle = "#34c759"; g.beginPath(); g.arc(186, 440, 34, 0, Math.PI * 2); g.fill();
    } else if (kind === "gps") {
      g.fillStyle = "#0e1424"; g.fillRect(0, 0, 256, 512);
      g.strokeStyle = "#22304a"; g.lineWidth = 10; for (let i = 0; i < 8; i++) { g.beginPath(); g.moveTo(0, 60 + i * 60); g.lineTo(256, 30 + i * 64); g.stroke(); }
      g.strokeStyle = "#3de0ff"; g.setLineDash([12, 10]); g.lineWidth = 6; g.beginPath(); g.moveTo(40, 440); g.lineTo(110, 330); g.lineTo(160, 360); g.lineTo(200, 240); g.stroke(); g.setLineDash([]);
      g.fillStyle = "#fff"; g.font = "bold 34px Anton, sans-serif"; g.fillText("VEJEN HJEM", 128, 70);
      g.fillStyle = "#ff6a6a"; g.font = "bold 20px sans-serif"; g.fillText("rute ikke fundet", 128, 490);
    } else if (kind === "rent") {
      g.font = "bold 30px Anton, sans-serif"; g.fillText("MOBILEPAY", 128, 80);
      g.fillStyle = "#34c759"; g.beginPath(); g.arc(128, 200, 64, 0, Math.PI * 2); g.fill();
      g.fillStyle = "#fff"; g.font = "bold 80px sans-serif"; g.fillText("✓", 128, 228);
      g.font = "bold 40px Anton, sans-serif"; g.fillText("HUSLEJE", 128, 320);
      g.font = "20px sans-serif"; g.fillText("til mama ♥", 128, 352);
      g.fillStyle = "#ffd27a"; g.font = "bold 32px Anton, sans-serif"; g.fillText("— 14 år —", 128, 420);
    }
  });

export const textTex = (txt: string, color: string, w = 512, h = 256, font = "bold 200px Anton, sans-serif", bg?: string) =>
  canvasTex(w, h, (g) => {
    if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); }
    g.fillStyle = color; g.font = font; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, w / 2, h / 2 + 8);
  });

export const billTex = () =>
  canvasTex(256, 128, (g) => {
    g.fillStyle = "#c8b8e8"; g.fillRect(0, 0, 256, 128);
    g.strokeStyle = "#6a5a9a"; g.lineWidth = 4; g.strokeRect(8, 8, 240, 112);
    g.fillStyle = "#6a5a9a"; g.font = "bold 54px Anton, sans-serif"; g.textAlign = "center"; g.fillText("1000", 150, 84);
    g.beginPath(); g.arc(60, 64, 30, 0, Math.PI * 2); g.fill();
  });

export const bubbleTex = (txt: string) =>
  canvasTex(512, 200, (g) => {
    g.fillStyle = "rgba(244,241,234,0.95)"; g.beginPath(); g.roundRect(10, 10, 492, 140, 70); g.fill();
    g.beginPath(); g.moveTo(230, 148); g.lineTo(270, 148); g.lineTo(220, 196); g.fill();
    g.fillStyle = "#1a1020"; g.font = "italic 64px Playfair, serif"; g.textAlign = "center"; g.fillText(txt, 256, 102);
  });

export const familyTex = () =>
  canvasTex(256, 320, (g) => {
    const gr = g.createRadialGradient(128, 140, 10, 128, 160, 220); gr.addColorStop(0, "#fff0c8"); gr.addColorStop(1, "#c8782a");
    g.fillStyle = gr; g.fillRect(0, 0, 256, 320);
    g.fillStyle = "#3a1a10";
    g.beginPath(); g.ellipse(80, 130, 24, 28, 0, 0, Math.PI * 2); g.fill(); g.beginPath(); g.moveTo(30, 320); g.quadraticCurveTo(30, 170, 80, 165); g.quadraticCurveTo(130, 170, 130, 320); g.fill();
    g.beginPath(); g.ellipse(170, 200, 18, 20, 0, 0, Math.PI * 2); g.fill(); g.beginPath(); g.moveTo(140, 320); g.quadraticCurveTo(140, 225, 170, 222); g.quadraticCurveTo(200, 225, 200, 320); g.fill();
    g.beginPath(); g.ellipse(222, 222, 14, 16, 0, 0, Math.PI * 2); g.fill(); g.beginPath(); g.moveTo(200, 320); g.quadraticCurveTo(200, 242, 222, 240); g.quadraticCurveTo(244, 242, 244, 320); g.fill();
    g.fillStyle = "#1a0e08"; g.fillRect(124, 0, 8, 320); g.fillRect(0, 150, 256, 8);
  });

export const photoTex = (i: number) =>
  canvasTex(160, 190, (g) => {
    g.fillStyle = "#f4f1ea"; g.fillRect(0, 0, 160, 190);
    g.fillStyle = ["#c9a46a", "#8aa0b8", "#d8a080", "#a87ab8", "#7ab8a0", "#d8c070"][i % 6]; g.fillRect(10, 10, 140, 130);
    g.fillStyle = "#2a1a12"; g.beginPath(); g.ellipse(62, 70, 16, 18, 0, 0, Math.PI * 2); g.fill(); g.beginPath(); g.ellipse(100, 74, 14, 16, 0, 0, Math.PI * 2); g.fill();
    g.beginPath(); g.moveTo(36, 140); g.quadraticCurveTo(62, 86, 86, 140); g.fill(); g.beginPath(); g.moveTo(76, 140); g.quadraticCurveTo(100, 92, 126, 140); g.fill();
  });

export const glowTex = (color: string) =>
  canvasTex(128, 128, (g) => {
    const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, "#ffffff"); gr.addColorStop(0.2, color); gr.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  });

/* ---------- Afdeling A ---------- */
const noise = (g: CanvasRenderingContext2D, w: number, h: number, n: number, a: number, seed = 1) => {
  let s = seed * 9301 + 49297;
  const r = () => ((s = (s * 9301 + 49297) % 233280) / 233280);
  for (let i = 0; i < n; i++) {
    g.fillStyle = `rgba(${r() < 0.5 ? "0,0,0" : "255,255,255"},${a * (0.4 + r())})`;
    g.fillRect(r() * w, r() * h, 1 + r() * 5, 1 + r() * 3);
  }
};

/** Betonelement-facade (gul/grå 70'er-blok) med fuger og snavsstriber. */
export const concreteTex = (base: string, seed: number, cols = 4, rows = 6) =>
  canvasTex(512, 512, (g) => {
    g.fillStyle = base; g.fillRect(0, 0, 512, 512);
    noise(g, 512, 512, 14000, 0.05, seed);
    g.strokeStyle = "rgba(0,0,0,.35)"; g.lineWidth = 3;
    for (let i = 0; i <= cols; i++) { g.beginPath(); g.moveTo((i * 512) / cols, 0); g.lineTo((i * 512) / cols, 512); g.stroke(); }
    for (let j = 0; j <= rows; j++) { g.beginPath(); g.moveTo(0, (j * 512) / rows); g.lineTo(512, (j * 512) / rows); g.stroke(); }
    for (let i = 0; i < 40; i++) {
      const x = (i * 97 + seed * 31) % 512;
      const gr = g.createLinearGradient(0, 0, 0, 120);
      gr.addColorStop(0, "rgba(20,18,16,.22)"); gr.addColorStop(1, "rgba(20,18,16,0)");
      g.fillStyle = gr; g.fillRect(x, ((i * 53) % 6) * (512 / 6), 4 + (i % 3) * 3, 120);
    }
  });

/** Stort malet bogstav på en gavl (vægmaleri) – hvid kant + farvet fyld. */
export const letterTex = (L: string, fill: string, wall: string) =>
  canvasTex(512, 1024, (g) => {
    g.fillStyle = wall; g.fillRect(0, 0, 512, 1024);
    noise(g, 512, 1024, 20000, 0.05, L.charCodeAt(0));
    g.strokeStyle = "rgba(0,0,0,.3)"; g.lineWidth = 3;
    for (let j = 1; j < 6; j++) { g.beginPath(); g.moveTo(0, (j * 1024) / 6); g.lineTo(512, (j * 1024) / 6); g.stroke(); }
    g.font = "bold 760px Anton, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
    g.lineWidth = 26; g.strokeStyle = "#f4f1ea"; g.strokeText(L, 256, 560);
    g.fillStyle = fill; g.fillText(L, 256, 560);
    g.globalCompositeOperation = "destination-out";
    noise(g, 512, 1024, 5000, 0.25, 7);
    g.globalCompositeOperation = "source-over";
  });

/** Glødende version af gavl-bogstavet (lægges ovenpå i additive blend). */
export const letterGlowTex = (L: string, color: string) =>
  canvasTex(512, 1024, (g) => {
    g.font = "bold 760px Anton, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
    g.shadowColor = color; g.shadowBlur = 60; g.fillStyle = color;
    g.fillText(L, 256, 560); g.fillText(L, 256, 560);
    g.shadowBlur = 0; g.lineWidth = 10; g.strokeStyle = "#ffffff"; g.strokeText(L, 256, 560);
  });

/** Blåt boligforenings-skilt ved indgangen. */
export const estateSignTex = () =>
  canvasTex(1024, 512, (g) => {
    g.fillStyle = "#123a7a"; g.fillRect(0, 0, 1024, 512);
    g.strokeStyle = "#f4f1ea"; g.lineWidth = 14; g.strokeRect(24, 24, 976, 464);
    g.fillStyle = "#f4f1ea"; g.textAlign = "left";
    g.font = "bold 64px Anton, sans-serif"; g.fillText("BOLIGFORENINGEN", 70, 130);
    g.font = "bold 230px Anton, sans-serif"; g.fillText("AFDELING", 70, 380);
    g.fillStyle = "#ffcc33"; g.beginPath(); g.arc(860, 300, 120, 0, Math.PI * 2); g.fill();
    g.fillStyle = "#123a7a"; g.font = "bold 210px Anton, sans-serif"; g.textAlign = "center"; g.fillText("A", 860, 378);
    g.fillStyle = "rgba(244,241,234,.8)"; g.font = "38px sans-serif"; g.textAlign = "left"; g.fillText("Blok A · B · C   —   Gården", 70, 450);
    noise(g, 1024, 512, 8000, 0.06, 3);
  });

/** Ungdomsklub-skilt (neon-bogstaver på mørk plade) – tændt/slukket styres med opacity. */
export const clubSignTex = (on: boolean) =>
  canvasTex(1024, 256, (g) => {
    if (!on) { g.fillStyle = "#15161a"; g.fillRect(0, 0, 1024, 256); }
    g.font = "bold 150px Anton, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
    if (on) { g.shadowColor = "#ff3d8b"; g.shadowBlur = 40; g.fillStyle = "#ff7ab0"; }
    else { g.fillStyle = "#3a2a32"; }
    g.fillText("UNGDOMSKLUB", 512, 132);
  });

/** Brev/opslag fra kommunen på døren. */
export const noticeTex = () =>
  canvasTex(512, 680, (g) => {
    g.fillStyle = "#f2efe6"; g.fillRect(0, 0, 512, 680);
    g.fillStyle = "#1a1a1a"; g.font = "bold 44px sans-serif"; g.fillText("KOMMUNEN", 40, 80);
    g.font = "26px sans-serif"; g.fillText("Vedr.: tilskud til klubben", 40, 130);
    for (let i = 0; i < 7; i++) { g.fillStyle = "#9a978e"; g.fillRect(40, 170 + i * 34, 300 + ((i * 71) % 130), 12); }
    g.fillStyle = "#c21d2a"; g.font = "bold 70px Anton, sans-serif"; g.fillText("BUDGET: 0 KR", 40, 500);
    g.strokeStyle = "#c21d2a"; g.lineWidth = 8; g.strokeRect(30, 430, 452, 100);
    g.fillStyle = "#1a1a1a"; g.font = "italic 30px serif"; g.fillText("Med venlig hilsen", 40, 610);
  });

/** "LUKKET"-plade / "BANK BANK" / skrift. */
export const plateTex = (txt: string, bg: string, fg: string, w = 512, h = 192, font = "bold 120px Anton, sans-serif") =>
  canvasTex(w, h, (g) => {
    g.fillStyle = bg; g.fillRect(0, 0, w, h);
    noise(g, w, h, 3000, 0.08, 5);
    g.fillStyle = fg; g.font = font; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, w / 2, h / 2 + 6);
  });

/** Kridt-streger på væggen: højdemærker med alder. */
export const chalkTex = () =>
  canvasTex(256, 512, (g) => {
    g.strokeStyle = "rgba(240,236,226,.9)"; g.fillStyle = "rgba(240,236,226,.9)"; g.lineWidth = 5; g.lineCap = "round";
    g.font = "bold 34px Anton, sans-serif";
    [["8 ÅR", 440], ["10", 370], ["12", 300], ["14", 230]].forEach(([s, y]) => {
      g.beginPath(); g.moveTo(40, +y); g.lineTo(130, +y + 3); g.stroke(); g.fillText(String(s), 145, +y + 12);
    });
    g.beginPath(); g.moveTo(60, 120); g.lineTo(100, 60); g.lineTo(140, 120); g.moveTo(75, 100); g.lineTo(125, 100); g.stroke();
  });

/** Telefonskærm: indgående opkald "AFDELING A". */
export const callTex = () =>
  canvasTex(256, 512, (g) => {
    const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, "#123a7a"); gr.addColorStop(1, "#06101e");
    g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
    g.fillStyle = "#fff"; g.textAlign = "center"; g.font = "20px sans-serif"; g.fillText("indgående opkald", 128, 80);
    g.fillStyle = "#ffcc33"; g.beginPath(); g.arc(128, 190, 64, 0, Math.PI * 2); g.fill();
    g.fillStyle = "#123a7a"; g.font = "bold 90px Anton, sans-serif"; g.fillText("A", 128, 222);
    g.fillStyle = "#fff"; g.font = "bold 40px Anton, sans-serif"; g.fillText("AFDELING A", 128, 320);
    g.fillStyle = "#ff3b30"; g.beginPath(); g.arc(70, 440, 34, 0, Math.PI * 2); g.fill();
    g.fillStyle = "#34c759"; g.beginPath(); g.arc(186, 440, 34, 0, Math.PI * 2); g.fill();
  });

/** Asfalt med revner, pletter og hvide p-striber. */
export const asphaltTex = () => {
  const t = canvasTex(512, 512, (g) => {
    g.fillStyle = "#24252a"; g.fillRect(0, 0, 512, 512);
    noise(g, 512, 512, 30000, 0.06, 11);
    g.strokeStyle = "rgba(0,0,0,.45)"; g.lineWidth = 1.5;
    for (let i = 0; i < 9; i++) { g.beginPath(); let x = (i * 131) % 512, y = (i * 71) % 512; g.moveTo(x, y); for (let k = 0; k < 8; k++) { x += ((k * 37 + i * 13) % 30) - 15; y += 12; g.lineTo(x, y); } g.stroke(); }
  });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
};
export const grassTex = () => {
  const t = canvasTex(256, 256, (g) => {
    g.fillStyle = "#1c2a1a"; g.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 6000; i++) { g.fillStyle = `rgba(${40 + (i % 40)},${70 + (i % 50)},${30 + (i % 20)},.5)`; g.fillRect((i * 97) % 256, (i * 57 + i * i) % 256, 1, 3); }
  });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
};
