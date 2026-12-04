// Hovedpersonen (bag disken) og rivalerne i døren
import { C, clamp, ellipse, glow, lin, rad, rr, sparkle } from "./lib";

const SKIN = ["#a8714b", "#7d4f32", "#4e2f1d"];

const limb = (c: C, pts: [number, number][], w: number, col: string | CanvasGradient) => {
  c.strokeStyle = col;
  c.lineWidth = w;
  c.lineCap = "round";
  c.lineJoin = "round";
  c.beginPath();
  c.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]);
  c.stroke();
};

const fist = (c: C, x: number, y: number, s: number, t: number, ring: number) => {
  c.fillStyle = lin(c, x, y - 40 * s, x, y + 30 * s, [
    [0, SKIN[0]],
    [1, SKIN[2]],
  ]);
  rr(c, x - 38 * s, y - 34 * s, 76 * s, 60 * s, 22 * s);
  c.fill();
  // knoer
  c.strokeStyle = "rgba(40,20,10,.5)";
  c.lineWidth = 2.5 * s;
  for (let k = 1; k < 4; k++) {
    c.beginPath();
    c.moveTo(x - 38 * s + k * 19 * s, y - 32 * s);
    c.lineTo(x - 38 * s + k * 19 * s, y - 10 * s);
    c.stroke();
  }
  c.fillStyle = "rgba(255,220,180,.25)";
  rr(c, x - 34 * s, y - 32 * s, 68 * s, 12 * s, 6 * s);
  c.fill();
  // guldring
  c.fillStyle = "#e8c56a";
  c.fillRect(x - 18 * s, y - 24 * s, 16 * s, 9 * s);
  sparkle(c, x - 10 * s, y - 22 * s, 26 * s, ring * (0.5 + 0.5 * Math.sin(t * 5 + x)));
};

export type HeroState = {
  t: number;
  turn: number; // 0 = forfra, 1 = bagfra
  smile: number;
  glint: number; // glimt i briller/kæde
  slam: number; // næveslag 0..1
  talk: number;
  lift: number; // armene op (sejr)
};

/** Helten med centrum x og nakke-y */
export const hero = (c: C, X: number, Y: number, s: HeroState) => {
  const sx = Math.cos(s.turn * Math.PI);
  const back = sx < 0;
  c.save();
  c.translate(X, Y);
  // under drejningen klemmes figuren vandret
  c.scale(Math.max(0.25, Math.abs(sx)) * 1, 1);

  // kastet skygge på vinduesrammen bagved
  c.fillStyle = "rgba(0,0,0,.35)";
  ellipse(c, 60, 200, 230, 330);
  c.fill();

  const jacket = lin(c, -190, 0, 190, 0, [
    [0, "#0b0b0e"],
    [0.25, "#232329"],
    [0.5, "#141418"],
    [0.8, "#1e1e24"],
    [1, "#07070a"],
  ]);
  // arme
  const slamY = -Math.sin(clamp(s.slam) * Math.PI) * 120;
  const up = s.lift;
  const armL: [number, number][] = up > 0.01
    ? [[-160, 70], [-250, -40 * up + 200 * (1 - up)], [-230, -230 * up + 330 * (1 - up)]]
    : [[-160, 70], [-215, 230], [-150, 330 + slamY]];
  const armR: [number, number][] = up > 0.01
    ? [[160, 70], [250, -40 * up + 200 * (1 - up)], [230, -230 * up + 330 * (1 - up)]]
    : [[160, 70], [215, 230], [150, 330]];
  if (back) {
    // bagfra: armene hænger ned
    limb(c, [[-160, 70], [-200, 260], [-185, 380]], 84, jacket);
    limb(c, [[160, 70], [200, 260], [185, 380]], 84, jacket);
  } else {
    limb(c, armL, 84, jacket);
    limb(c, armR, 84, jacket);
    // rim på ærmerne
    limb(c, armL.map(([a, b]) => [a - 30, b] as [number, number]), 6, "rgba(255,190,120,.35)");
    limb(c, armR.map(([a, b]) => [a + 30, b] as [number, number]), 6, "rgba(150,180,255,.3)");
  }
  // krop
  c.fillStyle = jacket;
  c.beginPath();
  c.moveTo(-40, -6);
  c.quadraticCurveTo(-150, 10, -178, 75);
  c.lineTo(-150, 420);
  c.lineTo(150, 420);
  c.lineTo(178, 75);
  c.quadraticCurveTo(150, 10, 40, -6);
  c.closePath();
  c.fill();
  // skulder-højlys (lampe ovenfra)
  c.fillStyle = "rgba(255,210,160,.12)";
  c.beginPath();
  c.ellipse(-100, 40, 70, 22, -0.3, 0, Math.PI * 2);
  c.ellipse(100, 40, 70, 22, 0.3, 0, Math.PI * 2);
  c.fill();
  if (!back) {
    // hvid t-shirt mellem reverserne
    c.fillStyle = lin(c, 0, 0, 0, 420, [
      [0, "#f1ede6"],
      [1, "#9b968e"],
    ]);
    c.beginPath();
    c.moveTo(-42, -4);
    c.lineTo(42, -4);
    c.lineTo(70, 420);
    c.lineTo(-70, 420);
    c.closePath();
    c.fill();
    // reverser
    c.fillStyle = "#2a2a31";
    c.beginPath();
    c.moveTo(-42, -4);
    c.lineTo(-88, 160);
    c.lineTo(-62, 420);
    c.lineTo(-80, 420);
    c.lineTo(-110, 150);
    c.closePath();
    c.moveTo(42, -4);
    c.lineTo(88, 160);
    c.lineTo(62, 420);
    c.lineTo(80, 420);
    c.lineTo(110, 150);
    c.closePath();
    c.fill();
    // kæde (cuban links)
    for (let k = 0; k <= 26; k++) {
      const u = k / 26;
      const px = -46 + u * 92;
      const py = 6 + Math.sin(u * Math.PI) * 150;
      c.fillStyle = k % 2 ? "#f6d77f" : "#b8862c";
      ellipse(c, px, py, 9, 6, Math.atan2(Math.cos(u * Math.PI) * 150, 92));
      c.fill();
    }
    // vedhæng
    c.fillStyle = lin(c, -26, 160, 26, 210, [
      [0, "#fff0b8"],
      [0.5, "#d9a441"],
      [1, "#7a5418"],
    ]);
    ellipse(c, 0, 186, 28, 28);
    c.fill();
    c.fillStyle = "#5a3a0c";
    c.font = "30px Anton";
    c.textAlign = "center";
    c.fillText("AZ", 0, 197);
    sparkle(c, -12, 172, 60, 0.3 + 0.7 * s.glint);
    sparkle(c, 30, 60, 34, 0.5 * s.glint);
    // næver på disken
    if (up < 0.01) {
      fist(c, armL[2][0], armL[2][1] + 30, 1, s.t, 0.6 + s.glint);
      fist(c, armR[2][0], armR[2][1] + 30, 1, s.t, 0.4 + s.glint);
    } else {
      fist(c, armL[2][0], armL[2][1] - 10, 1, s.t, 1);
      fist(c, armR[2][0], armR[2][1] - 10, 1, s.t, 1);
    }
  }
  // hals
  c.fillStyle = lin(c, -36, 0, 36, 0, [
    [0, SKIN[2]],
    [0.4, SKIN[1]],
    [1, SKIN[2]],
  ]);
  c.fillRect(-34, -70, 68, 74);
  // hoved
  const hy = -150;
  if (!back) {
    // ører
    c.fillStyle = SKIN[1];
    ellipse(c, -66, hy + 8, 13, 22);
    ellipse(c, 66, hy + 8, 13, 22);
    c.fill();
    sparkle(c, -66, hy + 32, 26, 0.6 + 0.4 * Math.sin(s.t * 4));
    sparkle(c, 66, hy + 32, 22, 0.5 + 0.5 * Math.sin(s.t * 3 + 1));
    // ansigt
    c.fillStyle = rad(c, -18, hy - 20, 10, 110, [
      [0, SKIN[0]],
      [0.6, SKIN[1]],
      [1, SKIN[2]],
    ]);
    c.beginPath();
    c.moveTo(-64, hy - 40);
    c.quadraticCurveTo(-68, hy + 40, -44, hy + 72);
    c.quadraticCurveTo(0, hy + 100, 44, hy + 72);
    c.quadraticCurveTo(68, hy + 40, 64, hy - 40);
    c.quadraticCurveTo(0, hy - 95, -64, hy - 40);
    c.fill();
    // rim-lys i kanten
    c.strokeStyle = "rgba(255,190,130,.45)";
    c.lineWidth = 4;
    c.beginPath();
    c.moveTo(-64, hy - 30);
    c.quadraticCurveTo(-68, hy + 40, -44, hy + 72);
    c.stroke();
    // skæg
    c.fillStyle = "rgba(18,10,6,.92)";
    c.beginPath();
    c.moveTo(-62, hy + 10);
    c.quadraticCurveTo(-60, hy + 60, -42, hy + 76);
    c.quadraticCurveTo(0, hy + 106, 42, hy + 76);
    c.quadraticCurveTo(60, hy + 60, 62, hy + 10);
    c.lineTo(52, hy + 12);
    c.quadraticCurveTo(48, hy + 50, 30, hy + 60);
    c.quadraticCurveTo(0, hy + 70, -30, hy + 60);
    c.quadraticCurveTo(-48, hy + 50, -52, hy + 12);
    c.closePath();
    c.fill();
    // overskæg
    c.beginPath();
    c.moveTo(-26, hy + 40);
    c.quadraticCurveTo(0, hy + 28, 26, hy + 40);
    c.quadraticCurveTo(0, hy + 36, -26, hy + 44);
    c.fill();
    // næse
    c.fillStyle = "rgba(50,25,12,.45)";
    c.beginPath();
    c.moveTo(-4, hy - 12);
    c.quadraticCurveTo(-16, hy + 18, -14, hy + 24);
    c.quadraticCurveTo(0, hy + 30, 14, hy + 24);
    c.quadraticCurveTo(6, hy + 20, 4, hy - 4);
    c.fill();
    c.fillStyle = "rgba(255,220,180,.3)";
    ellipse(c, 2, hy + 14, 4, 8);
    c.fill();
    // mund – mundvige op ved smil, tænder synlige
    const sm = s.smile;
    const my = hy + 52;
    const open = 3 + 9 * sm + 6 * s.talk;
    c.fillStyle = "#3a1810";
    c.beginPath();
    c.moveTo(-22, my - 4 * sm);
    c.quadraticCurveTo(0, my - 2, 22, my - 4 * sm);
    c.quadraticCurveTo(0, my + open * 1.4, -22, my - 4 * sm);
    c.fill();
    if (sm > 0.2) {
      // tænder med guld-glimt
      c.fillStyle = "#f4efe4";
      c.beginPath();
      c.moveTo(-17, my - 3 * sm);
      c.quadraticCurveTo(0, my - 1, 17, my - 3 * sm);
      c.quadraticCurveTo(0, my + open * 0.6, -17, my - 3 * sm);
      c.fill();
      c.fillStyle = "#e8c56a";
      c.fillRect(6, my - 2, 6, open * 0.45);
      sparkle(c, 9, my + 1, 22, sm * (0.6 + 0.4 * Math.sin(s.t * 6)));
    }
    c.fillStyle = "rgba(120,60,45,.8)";
    c.beginPath();
    c.moveTo(-18, my + open * 0.9);
    c.quadraticCurveTo(0, my + open * 1.4 + 6, 18, my + open * 0.9);
    c.quadraticCurveTo(0, my + open * 1.4 + 1, -18, my + open * 0.9);
    c.fill();
    // solbriller
    const ly = hy - 20;
    const lens = (lx: number) => {
      rr(c, lx - 30, ly - 18, 60, 38, 12);
    };
    c.fillStyle = "#0a0a0c";
    lens(-32);
    c.fill();
    lens(32);
    c.fill();
    c.save();
    lens(-32);
    c.clip();
    c.fillStyle = lin(c, 0, ly - 18, 0, ly + 20, [
      [0, "rgba(40,60,120,.9)"],
      [0.55, "rgba(10,12,30,.9)"],
      [0.62, "rgba(255,170,80,.7)"],
      [1, "rgba(10,10,20,.9)"],
    ]);
    c.fillRect(-70, ly - 20, 80, 44);
    c.restore();
    c.save();
    lens(32);
    c.clip();
    c.fillStyle = lin(c, 0, ly - 18, 0, ly + 20, [
      [0, "rgba(40,60,120,.9)"],
      [0.55, "rgba(10,12,30,.9)"],
      [0.62, "rgba(255,170,80,.7)"],
      [1, "rgba(10,10,20,.9)"],
    ]);
    c.fillRect(0, ly - 20, 80, 44);
    // lys-sweep hen over glasset
    const sw = (s.t * 0.6) % 1;
    c.fillStyle = "rgba(255,255,255,.35)";
    c.beginPath();
    c.moveTo(-60 + sw * 160, ly - 20);
    c.lineTo(-40 + sw * 160, ly - 20);
    c.lineTo(-70 + sw * 160, ly + 22);
    c.lineTo(-90 + sw * 160, ly + 22);
    c.fill();
    c.restore();
    c.strokeStyle = "#d9b25a";
    c.lineWidth = 4;
    lens(-32);
    c.stroke();
    lens(32);
    c.stroke();
    c.beginPath();
    c.moveTo(-3, ly - 8);
    c.quadraticCurveTo(0, ly - 14, 3, ly - 8);
    c.stroke();
    c.beginPath();
    c.moveTo(-62, ly - 10);
    c.lineTo(-68, ly - 6);
    c.moveTo(62, ly - 10);
    c.lineTo(68, ly - 6);
    c.stroke();
    sparkle(c, -50, ly - 12, 50, s.glint);
    // kasket forfra
    c.fillStyle = lin(c, 0, hy - 110, 0, hy - 40, [
      [0, "#202024"],
      [1, "#0a0a0c"],
    ]);
    c.beginPath();
    c.moveTo(-70, hy - 46);
    c.quadraticCurveTo(-72, hy - 118, 0, hy - 122);
    c.quadraticCurveTo(72, hy - 118, 70, hy - 46);
    c.closePath();
    c.fill();
    // skygge (skærm)
    c.fillStyle = "#101013";
    c.beginPath();
    c.moveTo(-80, hy - 46);
    c.quadraticCurveTo(0, hy - 64, 80, hy - 46);
    c.quadraticCurveTo(0, hy - 24, -80, hy - 46);
    c.fill();
    c.fillStyle = "rgba(0,0,0,.35)";
    c.fillRect(-60, hy - 40, 120, 14);
    // lille guld-broderi
    c.fillStyle = "#d9b25a";
    c.font = "24px Anton";
    c.textAlign = "center";
    c.fillText("$", 0, hy - 70);
  } else {
    // bagfra: baghoved, ører, kasket bagfra med rem
    c.fillStyle = SKIN[2];
    ellipse(c, -64, hy + 8, 12, 20);
    ellipse(c, 64, hy + 8, 12, 20);
    c.fill();
    c.fillStyle = "#120b07";
    c.beginPath();
    c.ellipse(0, hy + 10, 64, 80, 0, 0, Math.PI * 2);
    c.fill();
    c.fillStyle = lin(c, 0, hy - 110, 0, hy - 30, [
      [0, "#25252a"],
      [1, "#0a0a0c"],
    ]);
    c.beginPath();
    c.moveTo(-70, hy - 30);
    c.quadraticCurveTo(-72, hy - 118, 0, hy - 122);
    c.quadraticCurveTo(72, hy - 118, 70, hy - 30);
    c.closePath();
    c.fill();
    c.fillStyle = "#050506";
    rr(c, -26, hy - 50, 52, 22, 10);
    c.fill();
    c.fillStyle = "#c9a24a";
    c.fillRect(-26, hy - 44, 52, 6);
    // rim fra vinduet (varm Colosseum-glød)
    c.strokeStyle = "rgba(255,190,120,.5)";
    c.lineWidth = 5;
    c.beginPath();
    c.arc(0, hy - 40, 72, Math.PI * 1.1, Math.PI * 1.9);
    c.stroke();
    // kæde-lås i nakken
    c.fillStyle = "#e8c56a";
    for (let k = 0; k < 9; k++) {
      ellipse(c, -40 + k * 10, 0 + Math.sin(k / 8 * Math.PI) * 8, 6, 4);
      c.fill();
    }
  }
  c.restore();
};

/** rival i døråbningen – baglyst fra gangen (kold blå kant på den ene side). pose 0 = arme over kors, 1 = hænder op med hvid klud */
export const rival = (c: C, x: number, feet: number, h: number, t: number, pose: number, flip: number, a: number) => {
  if (a <= 0) return;
  c.save();
  c.globalAlpha = clamp(a);
  c.translate(x, feet);
  c.scale((h / 1000) * flip, h / 1000);
  const rim = "rgba(150,185,255,.9)";
  const cloth = (x0: number, x1: number) =>
    lin(c, x0, 0, x1, 0, [
      [0, "#1c2536"],
      [0.35, "#121826"],
      [1, "#06080d"],
    ]);
  // del med rim-lys på venstre kant: tegn formen i rim-farve, forskudt, og så selve formen
  const part = (path: () => void, fill: string | CanvasGradient) => {
    c.save();
    c.translate(-6, -2);
    c.fillStyle = rim;
    path();
    c.fill();
    c.restore();
    c.fillStyle = fill;
    path();
    c.fill();
  };
  // ben (jeans) – to tilspidsede ben
  const leg = (s: number) => () => {
    c.beginPath();
    c.moveTo(s * 12, -470);
    c.lineTo(s * 105, -470);
    c.lineTo(s * 88, -40);
    c.lineTo(s * 30, -40);
    c.closePath();
  };
  part(leg(-1), lin(c, -110, 0, 0, 0, [[0, "#22304a"], [1, "#0b1020"]]));
  part(leg(1), lin(c, 0, 0, 110, 0, [[0, "#141c2e"], [1, "#070a12"]]));
  // sneakers
  for (const s of [-1, 1]) {
    c.fillStyle = "#e9e7e2";
    rr(c, s > 0 ? 22 : -112, -48, 92, 48, 18);
    c.fill();
    c.fillStyle = "rgba(0,0,0,.35)";
    c.fillRect(s > 0 ? 22 : -112, -14, 92, 10);
  }
  // hættetrøje-krop
  part(() => {
    c.beginPath();
    c.moveTo(-140, -470);
    c.quadraticCurveTo(-150, -700, -118, -770);
    c.quadraticCurveTo(0, -805, 118, -770);
    c.quadraticCurveTo(150, -700, 140, -470);
    c.closePath();
  }, cloth(-150, 150));
  // kænguru-lomme og snore
  c.strokeStyle = "rgba(0,0,0,.45)";
  c.lineWidth = 5;
  c.strokeRect(-70, -600, 140, 80);
  c.strokeStyle = "rgba(220,225,235,.6)";
  c.lineWidth = 4;
  c.beginPath();
  c.moveTo(-18, -770);
  c.lineTo(-22, -690);
  c.moveTo(18, -770);
  c.lineTo(22, -690);
  c.stroke();
  // hætte omkring hovedet
  part(() => {
    c.beginPath();
    c.moveTo(-82, -760);
    c.quadraticCurveTo(-100, -950, 0, -960);
    c.quadraticCurveTo(100, -950, 82, -760);
    c.closePath();
  }, cloth(-100, 100));
  // ansigt (svagt lyst af rummets lamper)
  c.fillStyle = rad(c, 10, -840, 5, 70, [
    [0, "#7a5038"],
    [1, "#2a1810"],
  ]);
  c.beginPath();
  c.ellipse(0, -838, 46, 60, 0, 0, Math.PI * 2);
  c.fill();
  c.fillStyle = "rgba(10,8,10,.85)";
  c.beginPath();
  c.ellipse(0, -892, 52, 22, 0, 0, Math.PI * 2);
  c.fill();
  // øjne, bryn og mund (skeptisk)
  c.fillStyle = "#f3eee6";
  ellipse(c, -17, -848, 8, 5);
  ellipse(c, 17, -848, 8, 5);
  c.fill();
  c.fillStyle = "#1a0e08";
  ellipse(c, -16, -848, 4, 4);
  ellipse(c, 18, -848, 4, 4);
  c.fill();
  c.strokeStyle = "#140a06";
  c.lineWidth = 5;
  c.beginPath();
  c.moveTo(-30, -866);
  c.lineTo(-6, -860 + 6 * pose);
  c.moveTo(30, -866);
  c.lineTo(6, -860 + 6 * pose);
  c.stroke();
  c.lineWidth = 4;
  c.beginPath();
  c.moveTo(-14, -806);
  c.quadraticCurveTo(0, -806 + 8 * pose - 4, 14, -806);
  c.stroke();
  // arme
  const p = clamp(pose);
  const armG = cloth(-200, 200);
  const hand = (hx: number, hy: number) => {
    c.fillStyle = "#5a3826";
    ellipse(c, hx, hy, 26, 28);
    c.fill();
  };
  if (p < 0.5) {
    limb(c, [[-125, -740], [-150, -600], [70, -615]], 66, armG);
    limb(c, [[125, -740], [150, -605], [-70, -630]], 66, armG);
    limb(c, [[-131, -740], [-156, -600]], 7, rim);
    hand(78, -612);
    hand(-78, -628);
  } else {
    const k = (p - 0.5) * 2;
    const hx = 175, hy = -720 - 300 * k;
    limb(c, [[-125, -740], [-hx - 10, -770 - 110 * k], [-hx + 20, hy]], 60, armG);
    limb(c, [[125, -740], [hx + 10, -770 - 110 * k], [hx - 20, hy]], 60, armG);
    limb(c, [[-131, -740], [-hx - 16, -770 - 110 * k], [-hx + 14, hy]], 6, rim);
    hand(-hx + 20, hy - 20);
    hand(hx - 20, hy - 20);
    // hvid klud i højre hånd
    const wave = Math.sin(t * 9) * 0.18 * k;
    c.save();
    c.translate(hx - 20, hy - 30);
    c.rotate(wave);
    c.fillStyle = "#f4f2ee";
    c.beginPath();
    c.moveTo(0, 0);
    for (let i = 0; i <= 10; i++) c.lineTo(i * 18, -Math.sin(t * 10 + i * 0.7) * 14 - 40);
    for (let i = 10; i >= 0; i--) c.lineTo(i * 18, -Math.sin(t * 10 + i * 0.7) * 14 + 60);
    c.closePath();
    c.fill();
    c.restore();
    glow(c, hx + 60, hy, 160, "rgba(255,255,255,1)", 0.25 * k);
  }
  c.restore();
};

export { limb };
