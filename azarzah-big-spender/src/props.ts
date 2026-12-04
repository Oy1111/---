// Genstande på marmor-øen
import { C, clamp, ease, easeBack, easeOut, ellipse, glow, lin, rad, rnd, rr, sparkle, prog, pulse } from "./lib";

/** én pengeseddel (grøn-guld), centreret, roteret */
export const note = (c: C, x: number, y: number, w: number, rot: number, flip = 1, a = 1) => {
  const h = w * 0.48;
  c.save();
  c.globalAlpha *= a;
  c.translate(x, y);
  c.rotate(rot);
  c.scale(1, flip);
  c.fillStyle = lin(c, -w / 2, -h / 2, w / 2, h / 2, [
    [0, "#a9c98f"],
    [0.5, "#6f9a63"],
    [1, "#3e6a45"],
  ]);
  c.fillRect(-w / 2, -h / 2, w, h);
  c.strokeStyle = "rgba(20,50,25,.7)";
  c.lineWidth = w * 0.03;
  c.strokeRect(-w / 2 + w * 0.06, -h / 2 + h * 0.12, w * 0.88, h * 0.76);
  c.fillStyle = "rgba(25,60,30,.75)";
  ellipse(c, 0, 0, h * 0.26, h * 0.26);
  c.fill();
  c.fillStyle = "rgba(255,230,150,.8)";
  c.fillRect(-w * 0.42, -h * 0.3, w * 0.1, h * 0.14);
  c.fillRect(w * 0.32, h * 0.16, w * 0.1, h * 0.14);
  c.restore();
};

/** Blender: glas-kande med sedler der hvirvler. spin 0..1, flow 0..1 sedler falder i, over = flyver ud */
export const blender = (c: C, x: number, t: number, o: { on: number; spin: number; fill: number; over: number; led: number }) => {
  const base = 1430;
  // kontaktskygge
  c.fillStyle = "rgba(0,0,0,.55)";
  ellipse(c, x, base + 4, 115, 16);
  c.fill();
  // fod
  c.fillStyle = lin(c, x - 100, 0, x + 100, 0, [
    [0, "#08080a"],
    [0.3, "#3a3a40"],
    [0.45, "#9a9aa4"],
    [0.6, "#2a2a30"],
    [1, "#060608"],
  ]);
  c.beginPath();
  c.moveTo(x - 100, base);
  c.lineTo(x - 82, base - 150);
  c.lineTo(x + 82, base - 150);
  c.lineTo(x + 100, base);
  c.closePath();
  c.fill();
  // drejeknap + LED-ring
  c.fillStyle = "#15151a";
  ellipse(c, x, base - 70, 34, 34);
  c.fill();
  c.strokeStyle = `rgba(255,200,90,${0.25 + 0.75 * o.led})`;
  c.lineWidth = 5;
  c.beginPath();
  c.arc(x, base - 70, 40, 0, Math.PI * 2);
  c.stroke();
  glow(c, x, base - 70, 90, "rgba(255,190,80,1)", 0.5 * o.led);
  c.save();
  c.translate(x, base - 70);
  c.rotate(-0.8 + o.spin * 1.6);
  c.fillStyle = "#c9c9cf";
  c.fillRect(-3, -30, 6, 18);
  c.restore();
  // kande
  const jb = base - 150, jt = base - 520;
  const jar = () => {
    c.beginPath();
    c.moveTo(x - 72, jb);
    c.lineTo(x - 108, jt);
    c.lineTo(x + 108, jt);
    c.lineTo(x + 72, jb);
    c.closePath();
  };
  // indhold
  c.save();
  jar();
  c.clip();
  c.fillStyle = "rgba(20,30,25,.55)";
  c.fillRect(x - 120, jt, 240, jb - jt);
  const fillTop = jb - (jb - jt) * (0.12 + 0.75 * o.fill);
  // hvirvel af sedler
  const n = 34;
  for (let i = 0; i < n; i++) {
    const h = rnd(i * 2.3);
    const yy = fillTop + (jb - fillTop) * h;
    if (o.fill < 0.02 && i > 3) continue;
    const vy = jb - 18 - (jb - jt) * h * (0.15 + 0.8 * o.fill);
    const an = i * 2.4 + t * (1.2 + o.spin * 22) * (0.7 + h * 0.6);
    const r = (60 + h * 30) * (0.5 + 0.5 * Math.cos(an * 0.13));
    const nx = x + Math.cos(an) * r;
    const depth = Math.sin(an);
    note(c, nx, o.fill > 0.02 ? vy : yy, 70 - depth * 10, an * 0.7 + i, Math.cos(an * 1.3), 0.55 + 0.45 * (depth * 0.5 + 0.5));
  }
  // hvirvel-striber
  if (o.spin > 0.05) {
    c.globalCompositeOperation = "lighter";
    c.strokeStyle = `rgba(255,230,170,${0.25 * o.spin})`;
    c.lineWidth = 3;
    for (let k = 0; k < 7; k++) {
      c.beginPath();
      const yy = jb - 40 - k * 45;
      c.ellipse(x, yy, 80 + k * 4, 16, 0, t * 20 + k, t * 20 + k + 2.2);
      c.stroke();
    }
  }
  c.restore();
  // glas: kanter og spejling
  jar();
  c.fillStyle = lin(c, x - 110, 0, x + 110, 0, [
    [0, "rgba(200,220,255,.18)"],
    [0.18, "rgba(255,255,255,.04)"],
    [0.8, "rgba(255,255,255,.02)"],
    [1, "rgba(200,220,255,.2)"],
  ]);
  c.fill();
  c.strokeStyle = "rgba(220,235,255,.45)";
  c.lineWidth = 3;
  c.stroke();
  c.fillStyle = "rgba(255,255,255,.35)";
  c.beginPath();
  c.moveTo(x - 86, jb - 20);
  c.lineTo(x - 104, jt + 30);
  c.lineTo(x - 92, jt + 30);
  c.lineTo(x - 74, jb - 20);
  c.fill();
  // håndtag
  c.strokeStyle = "rgba(30,30,36,.95)";
  c.lineWidth = 18;
  c.beginPath();
  c.moveTo(x + 100, jt + 50);
  c.quadraticCurveTo(x + 175, jt + 70, x + 165, jt + 190);
  c.lineTo(x + 80, jb - 60);
  c.stroke();
  // låg
  c.fillStyle = lin(c, 0, jt - 30, 0, jt, [
    [0, "#3a3a42"],
    [1, "#0c0c10"],
  ]);
  rr(c, x - 115, jt - 30, 230, 34, 10);
  c.fill();
  sparkle(c, x - 98, jt + 60, 34, 0.5 + 0.5 * Math.sin(t * 3));
  // sedler der flyver ud af toppen
  if (o.over > 0) {
    for (let i = 0; i < 22; i++) {
      const life = ((t * 0.9 + rnd(i * 4.1)) % 1);
      const sx = x + (rnd(i * 7) - 0.5) * 120;
      const vx = (rnd(i * 9) - 0.5) * 900;
      const px = sx + vx * life;
      const py = jt - 20 - 800 * life + 900 * life * life;
      note(c, px, py, 64, life * 8 + i, Math.cos(life * 12 + i), o.over * clamp(1.2 - life));
    }
  }
};

/** Telefon fladt på bordet i perspektiv. mode: 0 sort, 1 overførsel, 2 opkald */
export const phone = (c: C, x: number, y: number, t: number, o: { sent: number; call: number; amount: string; ring: number }) => {
  c.save();
  c.translate(x, y);
  // kontaktskygge
  c.fillStyle = "rgba(0,0,0,.6)";
  ellipse(c, 6, 10, 120, 34);
  c.fill();
  c.scale(1, 0.42);
  c.rotate(-0.16 + (o.ring > 0 ? Math.sin(t * 70) * 0.025 * o.ring : 0));
  const W = 150, H = 300;
  // kant/tykkelse
  c.fillStyle = "#1a1a1f";
  rr(c, -W / 2, -H / 2 + 10, W, H, 22);
  c.fill();
  c.fillStyle = lin(c, -W / 2, 0, W / 2, 0, [
    [0, "#2b2b31"],
    [0.5, "#55555e"],
    [1, "#202026"],
  ]);
  rr(c, -W / 2, -H / 2, W, H, 22);
  c.fill();
  c.fillStyle = "#050507";
  rr(c, -W / 2 + 7, -H / 2 + 7, W - 14, H - 14, 17);
  c.fill();
  const on = Math.max(o.sent, o.call);
  if (on > 0.01) {
    c.save();
    rr(c, -W / 2 + 7, -H / 2 + 7, W - 14, H - 14, 17);
    c.clip();
    c.globalAlpha = on;
    if (o.call > o.sent) {
      c.fillStyle = lin(c, 0, -H / 2, 0, H / 2, [
        [0, "#3b2a12"],
        [1, "#0d0a05"],
      ]);
      c.fillRect(-W / 2, -H / 2, W, H);
      c.fillStyle = "#f5d28a";
      c.font = "15px Anton";
      c.textAlign = "center";
      c.fillText("INDGÅENDE OPKALD", 0, -95);
      c.font = "30px Anton";
      c.fillStyle = "#fff4da";
      c.fillText("BIG", 0, -45);
      c.fillText("SPENDER", 0, -10);
      // ringe
      for (let k = 0; k < 3; k++) {
        const p = (t * 1.6 + k / 3) % 1;
        c.strokeStyle = `rgba(255,210,120,${(1 - p) * 0.8})`;
        c.lineWidth = 3;
        c.beginPath();
        c.arc(0, 30, 20 + p * 50, 0, Math.PI * 2);
        c.stroke();
      }
      c.fillStyle = "#2fbf5a";
      ellipse(c, 38, 100, 20, 20);
      c.fill();
      c.fillStyle = "#d8443a";
      ellipse(c, -38, 100, 20, 20);
      c.fill();
    } else {
      c.fillStyle = lin(c, 0, -H / 2, 0, H / 2, [
        [0, "#0f2a1a"],
        [1, "#050c08"],
      ]);
      c.fillRect(-W / 2, -H / 2, W, H);
      const ck = easeBack(prog(o.sent, 0, 1));
      c.fillStyle = "#3ddc7a";
      ellipse(c, 0, -50, 30 * ck, 30 * ck);
      c.fill();
      c.strokeStyle = "#04170b";
      c.lineWidth = 7;
      c.beginPath();
      c.moveTo(-13, -50);
      c.lineTo(-3, -39);
      c.lineTo(15, -62);
      c.stroke();
      c.fillStyle = "#e8fff0";
      c.textAlign = "center";
      c.font = "22px Anton";
      c.fillText("SENDT", 0, 10);
      c.font = "26px Anton";
      c.fillStyle = "#ffe39a";
      c.fillText(o.amount, 0, 50);
      c.font = "13px Anton";
      c.fillStyle = "rgba(230,255,240,.6)";
      c.fillText("OVERFØRSEL GENNEMFØRT", 0, 80);
    }
    c.restore();
  }
  c.restore();
  if (on > 0.01) glow(c, x, y, 190, "rgba(255,220,140,1)", 0.25 * on);
};

/** Notesbog/agenda på bordet; open 0..1, flip = sider der bladres, stamp 0..1 */
export const agenda = (c: C, x: number, y: number, t: number, o: { open: number; flip: number; stamp: number }) => {
  c.save();
  c.translate(x, y);
  c.fillStyle = "rgba(0,0,0,.55)";
  ellipse(c, 0, 14, 170, 34);
  c.fill();
  c.scale(1, 0.45);
  c.rotate(0.08);
  const W = 130, H = 180;
  // bagside/omslag
  c.fillStyle = lin(c, -W, -H / 2, W, H / 2, [
    [0, "#3b1d10"],
    [1, "#170905"],
  ]);
  rr(c, -W - 6, -H / 2 - 6, W * 2 + 12, H + 12, 10);
  c.fill();
  // sider
  const pages = (side: number) => {
    c.fillStyle = side < 0 ? "#efe4cc" : "#f6ecd6";
    c.fillRect(side < 0 ? -W : 0, -H / 2, W, H);
    c.fillStyle = "rgba(60,40,20,.5)";
    for (let k = 0; k < 9; k++) {
      const yy = -H / 2 + 26 + k * 17;
      const ww = 40 + rnd(k * 3 + side) * 70;
      c.fillRect((side < 0 ? -W : 0) + 14, yy, ww, 5);
    }
  };
  pages(1);
  pages(-1);
  // forside der åbner (dækker venstre side når lukket)
  const ang = o.open; // 0 = lukket (omslag over højre side), 1 = åben
  const sx = Math.cos(ang * Math.PI);
  c.save();
  c.scale(sx, 1);
  c.fillStyle = sx > 0 ? lin(c, 0, -H / 2, W, H / 2, [[0, "#5a2c17"], [1, "#2a120a"]]) : "#f0e6cf";
  rr(c, 0, -H / 2 - 4, W + 4, H + 8, 8);
  c.fill();
  if (sx > 0) {
    c.fillStyle = "#d8b066";
    c.font = "bold 24px Anton";
    c.textAlign = "center";
    c.fillText("AGENDA", W / 2, 8);
  }
  c.restore();
  // bladrende sider
  if (o.flip > 0) {
    for (let k = 0; k < 4; k++) {
      const p = (t * 3.2 + k / 4) % 1;
      const s2 = Math.cos(p * Math.PI);
      c.save();
      c.scale(s2, 1);
      c.fillStyle = `rgba(250,242,222,${o.flip * 0.95})`;
      c.fillRect(0, -H / 2, W, H);
      c.restore();
    }
  }
  // stempel
  if (o.stamp > 0) {
    const s = 1 + 1.5 * (1 - easeOut(o.stamp * 3));
    c.save();
    c.rotate(-0.25);
    c.scale(s, s);
    c.globalAlpha = clamp(o.stamp * 3);
    c.strokeStyle = "#c4251e";
    c.lineWidth = 7;
    c.strokeRect(-110, -36, 220, 72);
    c.fillStyle = "#c4251e";
    c.font = "56px Anton";
    c.textAlign = "center";
    c.fillText("PRIVAT", 0, 22);
    c.restore();
  }
  c.restore();
};

/** Romersk standart med guld-ørn. rise 0..1, gl = glød */
export const standard = (c: C, x: number, t: number, rise: number, gl: number) => {
  if (rise <= 0) return;
  const off = (1 - easeOut(rise)) * 900;
  c.save();
  c.translate(0, off);
  const top = 560;
  // stang
  c.fillStyle = lin(c, x - 8, 0, x + 8, 0, [
    [0, "#5a3a10"],
    [0.5, "#f2d27a"],
    [1, "#6a4612"],
  ]);
  c.fillRect(x - 7, top + 40, 14, 1440 - top);
  // tværstang + banner
  c.fillRect(x - 110, top + 150, 220, 12);
  const wave = (k: number) => Math.sin(t * 2.4 + k * 0.03) * 6;
  c.beginPath();
  c.moveTo(x - 100, top + 162);
  for (let k = 0; k <= 200; k += 10) c.lineTo(x - 100 + k, top + 162 + wave(k) * 0.2);
  for (let k = 200; k >= 0; k -= 10) c.lineTo(x - 100 + k, top + 400 + wave(k));
  c.closePath();
  c.fillStyle = lin(c, x - 100, 0, x + 100, 0, [
    [0, "#4a0b0b"],
    [0.45, "#9c1b16"],
    [0.6, "#c22a1f"],
    [1, "#3e0808"],
  ]);
  c.fill();
  // frynser
  c.fillStyle = "#e2b75a";
  for (let k = 0; k < 20; k++) c.fillRect(x - 98 + k * 10, top + 398 + wave(k * 10), 5, 22);
  c.fillStyle = "#f2d27a";
  c.font = "54px Anton";
  c.textAlign = "center";
  c.fillText("AZ", x, top + 300 + wave(100) * 0.5);
  // laurbærkrans
  c.strokeStyle = "#e2b75a";
  c.lineWidth = 6;
  c.beginPath();
  c.arc(x, top + 70, 44, 0.3, Math.PI - 0.3);
  c.stroke();
  // ørn
  c.save();
  c.translate(x, top);
  const g = lin(c, -150, -120, 150, 40, [
    [0, "#7a4f12"],
    [0.4, "#ffe08a"],
    [0.55, "#fff6d0"],
    [0.7, "#d9a441"],
    [1, "#6a420e"],
  ]);
  c.fillStyle = g;
  const wing = (s: number) => {
    c.beginPath();
    c.moveTo(0, -10);
    c.bezierCurveTo(s * 40, -70, s * 110, -140, s * 165, -150);
    for (let k = 0; k < 5; k++) {
      c.lineTo(s * (150 - k * 22), -110 + k * 22);
      c.lineTo(s * (140 - k * 24), -100 + k * 26);
    }
    c.lineTo(s * 30, 20);
    c.closePath();
    c.fill();
  };
  wing(1);
  wing(-1);
  c.beginPath();
  c.ellipse(0, 0, 32, 52, 0, 0, Math.PI * 2);
  c.fill();
  c.beginPath();
  c.arc(0, -58, 22, 0, Math.PI * 2);
  c.fill();
  c.beginPath();
  c.moveTo(14, -62);
  c.lineTo(36, -52);
  c.lineTo(14, -48);
  c.fill();
  c.fillStyle = "#3a2006";
  ellipse(c, 6, -62, 4, 4);
  c.fill();
  c.restore();
  sparkle(c, x + 40, top - 90, 70, 0.4 + 0.6 * gl + 0.2 * Math.sin(t * 4));
  glow(c, x, top - 40, 300, "rgba(255,200,90,1)", 0.25 + 0.5 * gl);
  c.restore();
};

/** Pengebundter liggende vandret på bordet */
export const stack = (c: C, x: number, y: number, s: number, a: number) => {
  if (a <= 0) return;
  c.save();
  c.globalAlpha = clamp(a);
  c.translate(x, y);
  c.scale(s, s);
  for (let k = 0; k < 4; k++) {
    const yy = -k * 22;
    c.fillStyle = "rgba(0,0,0,.4)";
    if (k === 0) {
      ellipse(c, 0, 4, 80, 12);
      c.fill();
    }
    // top-flade
    c.fillStyle = lin(c, -70, yy - 30, 70, yy, [
      [0, "#9fc58a"],
      [1, "#5e8a58"],
    ]);
    c.beginPath();
    c.moveTo(-70, yy - 22);
    c.lineTo(-50, yy - 40);
    c.lineTo(80, yy - 40);
    c.lineTo(60, yy - 22);
    c.closePath();
    c.fill();
    // forside (kanter af sedler)
    c.fillStyle = lin(c, 0, yy - 22, 0, yy, [
      [0, "#e9edd8"],
      [1, "#a9b394"],
    ]);
    c.fillRect(-70, yy - 22, 130, 22);
    c.fillStyle = "rgba(80,100,70,.35)";
    for (let j = 0; j < 6; j++) c.fillRect(-70, yy - 20 + j * 3.5, 130, 1);
    c.beginPath();
    c.moveTo(60, yy - 22);
    c.lineTo(80, yy - 40);
    c.lineTo(80, yy - 18);
    c.lineTo(60, yy);
    c.closePath();
    c.fillStyle = "#7e8a6c";
    c.fill();
    // guld-banderole
    c.fillStyle = "#d9a441";
    c.fillRect(-10, yy - 22, 22, 22);
    c.beginPath();
    c.moveTo(-10, yy - 22);
    c.lineTo(10, yy - 40);
    c.lineTo(32, yy - 40);
    c.lineTo(12, yy - 22);
    c.fill();
  }
  c.restore();
};

/** Skakbræt i perspektiv + guld-hologram af en plan over bordet */
export const chess = (c: C, x: number, y: number, t: number, o: { holo: number; fall: number }) => {
  const W = 200, D = 64;
  const P = (u: number, v: number) => [x + (u - 0.5) * W * (1 - v * 0.25), y - v * D] as const;
  c.fillStyle = "rgba(0,0,0,.5)";
  ellipse(c, x, y + 8, W * 0.62, 20);
  c.fill();
  c.fillStyle = "#2a1a10";
  c.beginPath();
  const a0 = P(0, 0), a1 = P(1, 0);
  c.moveTo(a0[0], a0[1]);
  c.lineTo(a1[0], a1[1]);
  c.lineTo(a1[0], a1[1] + 12);
  c.lineTo(a0[0], a0[1] + 12);
  c.fill();
  for (let i = 0; i < 8; i++)
    for (let j = 0; j < 8; j++) {
      const p0 = P(i / 8, j / 8), p1 = P((i + 1) / 8, j / 8), p2 = P((i + 1) / 8, (j + 1) / 8), p3 = P(i / 8, (j + 1) / 8);
      c.fillStyle = (i + j) % 2 ? "#e9dcc0" : "#3a2616";
      c.beginPath();
      c.moveTo(p0[0], p0[1]);
      c.lineTo(p1[0], p1[1]);
      c.lineTo(p2[0], p2[1]);
      c.lineTo(p3[0], p3[1]);
      c.fill();
    }
  // brikker: sort konge (vælter) og guld-dronning
  const piece = (u: number, v: number, h: number, col: string, rim: string, tilt: number, crown: boolean) => {
    const [px, py] = P(u, v);
    c.save();
    c.translate(px, py);
    c.rotate(tilt);
    c.fillStyle = "rgba(0,0,0,.4)";
    ellipse(c, 0, 0, 16, 5);
    c.fill();
    const g = lin(c, -14, 0, 14, 0, [
      [0, col],
      [0.6, rim],
      [1, col],
    ]);
    c.fillStyle = g;
    c.beginPath();
    c.moveTo(-15, 0);
    c.lineTo(-11, -8);
    c.lineTo(-6, -h * 0.65);
    c.lineTo(-10, -h * 0.72);
    c.lineTo(10, -h * 0.72);
    c.lineTo(6, -h * 0.65);
    c.lineTo(11, -8);
    c.lineTo(15, 0);
    c.fill();
    ellipse(c, 0, -h * 0.82, 10, 11);
    c.fill();
    if (crown) {
      c.fillRect(-2, -h - 10, 4, 14);
      c.fillRect(-6, -h - 6, 12, 4);
    } else {
      for (let k = -1; k <= 1; k++) {
        ellipse(c, k * 7, -h * 0.98, 3, 3);
        c.fill();
      }
    }
    c.restore();
  };
  const f = easeOut(o.fall);
  piece(0.62, 0.55, 58, "#101014", "#5a5a66", f * 1.45, true);
  piece(0.35, 0.3, 54, "#9a6a1a", "#ffe9a8", 0, false);
  if (f > 0.5) sparkle(c, P(0.35, 0.3)[0], P(0.35, 0.3)[1] - 60, 40, f * (0.6 + 0.4 * Math.sin(t * 6)));
  // hologram-plan af Colosseum (ellipser og stråler der tegnes)
  if (o.holo > 0) {
    c.save();
    c.globalCompositeOperation = "lighter";
    const hx = x, hy = y - 200;
    glow(c, hx, hy, 260, "rgba(255,200,100,1)", 0.35 * o.holo);
    c.strokeStyle = `rgba(255,214,140,${0.85 * o.holo})`;
    c.lineWidth = 2.4;
    const draw = clamp(o.holo * 1.2);
    for (let k = 0; k < 4; k++) {
      c.beginPath();
      c.ellipse(hx, hy, 70 + k * 30, 26 + k * 11, 0, 0, Math.PI * 2 * draw);
      c.stroke();
    }
    for (let k = 0; k < 24; k++) {
      if (k / 24 > draw) break;
      const an = (k / 24) * Math.PI * 2;
      c.beginPath();
      c.moveTo(hx + Math.cos(an) * 70, hy + Math.sin(an) * 26);
      c.lineTo(hx + Math.cos(an) * 160, hy + Math.sin(an) * 59);
      c.stroke();
    }
    // lys-søjle ned til brættet
    c.fillStyle = lin(c, 0, hy, 0, y, [
      [0, `rgba(255,210,130,${0.0})`],
      [1, `rgba(255,210,130,${0.25 * o.holo})`],
    ]);
    c.beginPath();
    c.moveTo(hx - 170, hy);
    c.lineTo(hx + 170, hy);
    c.lineTo(hx + 90, y - 20);
    c.lineTo(hx - 90, y - 20);
    c.fill();
    c.font = "22px Anton";
    c.fillStyle = `rgba(255,230,170,${o.holo})`;
    c.textAlign = "center";
    c.fillText("PLAN · A", hx, hy - 85);
    c.restore();
  }
};

/** Globus på fod; spin = drejning, net 0..1 = lysende ruter */
export const globe = (c: C, x: number, y: number, t: number, o: { spin: number; net: number }) => {
  const R = 82;
  c.fillStyle = "rgba(0,0,0,.5)";
  ellipse(c, x, 1432, 80, 12);
  c.fill();
  // fod og bue
  c.fillStyle = lin(c, x - 50, 0, x + 50, 0, [
    [0, "#5a3a10"],
    [0.5, "#e8c56a"],
    [1, "#4a300c"],
  ]);
  c.beginPath();
  c.moveTo(x - 55, 1430);
  c.lineTo(x - 14, y + R + 20);
  c.lineTo(x + 14, y + R + 20);
  c.lineTo(x + 55, 1430);
  c.fill();
  c.strokeStyle = "#c9a24a";
  c.lineWidth = 7;
  c.beginPath();
  c.arc(x, y, R + 14, -2.2, 1.9);
  c.stroke();
  // kugle
  c.save();
  ellipse(c, x, y, R, R);
  c.clip();
  c.fillStyle = rad(c, x - 30, y - 30, 10, R * 1.4, [
    [0, "#1e4a6e"],
    [1, "#04101e"],
  ]);
  c.fillRect(x - R, y - R, R * 2, R * 2);
  // kontinenter som bevægelige klatter
  const rot = o.spin;
  for (let k = 0; k < 14; k++) {
    const lon = k * 0.9 + rot;
    const lat = (rnd(k * 3.3) - 0.5) * 2.2;
    const cx = Math.sin(lon) * Math.cos(lat) * R;
    const z = Math.cos(lon) * Math.cos(lat);
    if (z < 0) continue;
    const cy = Math.sin(lat) * R;
    c.fillStyle = `rgba(${200 + 40 * o.net},${170 + 30 * o.net},90,${0.35 + 0.5 * z})`;
    ellipse(c, x + cx, y + cy, (14 + rnd(k) * 22) * z, 12 + rnd(k * 2) * 14, lat * 0.5);
    c.fill();
  }
  // lysende ruter
  if (o.net > 0) {
    c.globalCompositeOperation = "lighter";
    for (let k = 0; k < 6; k++) {
      const lon0 = k * 1.1 + rot, lon1 = lon0 + 0.9 + rnd(k) * 0.8;
      const z0 = Math.cos(lon0), z1 = Math.cos(lon1);
      if (z0 < 0 && z1 < 0) continue;
      const x0 = x + Math.sin(lon0) * R * 0.85, x1 = x + Math.sin(lon1) * R * 0.85;
      const y0 = y + (rnd(k * 2) - 0.5) * R, y1 = y + (rnd(k * 5) - 0.5) * R;
      c.strokeStyle = `rgba(255,215,130,${o.net})`;
      c.lineWidth = 2.5;
      c.beginPath();
      c.moveTo(x0, y0);
      c.quadraticCurveTo((x0 + x1) / 2, Math.min(y0, y1) - 50, x1, y1);
      c.stroke();
      c.fillStyle = `rgba(255,240,200,${o.net})`;
      ellipse(c, x0, y0, 4, 4);
      c.fill();
    }
  }
  c.restore();
  // glans + rim
  c.fillStyle = rad(c, x - 32, y - 38, 2, 40, [
    [0, "rgba(255,255,255,.55)"],
    [1, "rgba(255,255,255,0)"],
  ]);
  ellipse(c, x - 32, y - 38, 40, 40);
  c.fill();
  c.strokeStyle = "rgba(160,200,255,.35)";
  c.lineWidth = 3;
  ellipse(c, x, y, R, R);
  c.stroke();
  glow(c, x, y, 200, "rgba(255,200,110,1)", 0.4 * o.net);
};

/** indrammet foto af hjemme-blokken på væggen; lit 0..1 */
export const photo = (c: C, x: number, y: number, t: number, lit: number) => {
  const W = 230, H = 290;
  c.fillStyle = "rgba(0,0,0,.5)";
  c.fillRect(x - W / 2 + 14, y - H / 2 + 18, W, H);
  c.fillStyle = lin(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2, [
    [0, "#e8c56a"],
    [0.5, "#7a5418"],
    [1, "#c9a24a"],
  ]);
  c.fillRect(x - W / 2, y - H / 2, W, H);
  c.fillStyle = "#e9e2d2";
  c.fillRect(x - W / 2 + 14, y - H / 2 + 14, W - 28, H - 28);
  const ix = x - W / 2 + 30, iy = y - H / 2 + 30, iw = W - 60, ih = H - 60;
  c.fillStyle = lin(c, 0, iy, 0, iy + ih, [
    [0, "#0b1430"],
    [1, "#2a2440"],
  ]);
  c.fillRect(ix, iy, iw, ih);
  // blok
  c.fillStyle = "#1a1d2c";
  c.fillRect(ix + 20, iy + 40, iw - 40, ih - 40);
  for (let i = 0; i < 5; i++)
    for (let j = 0; j < 8; j++) {
      const on = rnd(i * 9 + j) < 0.35 + 0.6 * lit;
      c.fillStyle = on ? `rgba(255,${190 + 40 * lit},110,${0.6 + 0.4 * lit})` : "#2a2e40";
      c.fillRect(ix + 30 + i * 22, iy + 52 + j * 21, 12, 12);
    }
  c.fillStyle = "#0a0a10";
  c.fillRect(ix, iy + ih - 14, iw, 14);
  c.fillStyle = "#111";
  c.font = "18px Anton";
  c.textAlign = "center";
  c.fillStyle = "rgba(40,30,20,.85)";
  glow(c, x, y, 260, "rgba(255,190,100,1)", 0.4 * lit);
  // lille messingskilt
  c.fillStyle = "#c9a24a";
  c.fillRect(x - 60, y + H / 2 + 14, 120, 30);
  c.fillStyle = "#2a1a06";
  c.fillText("HJEMME", x, y + H / 2 + 36);
};

/** taleboble */
export const bubble = (c: C, x: number, y: number, txt: string, a: number, tail = -1) => {
  if (a <= 0) return;
  const s = easeBack(a);
  c.save();
  c.translate(x, y);
  c.scale(s, s);
  c.globalAlpha = clamp(a * 2);
  c.font = "92px Anton";
  const w = c.measureText(txt).width + 90;
  c.fillStyle = "rgba(245,240,230,.96)";
  rr(c, -w / 2, -72, w, 144, 56);
  c.fill();
  c.beginPath();
  c.moveTo(tail * 10, 66);
  c.lineTo(tail * 80, 140);
  c.lineTo(tail * 70, 60);
  c.fill();
  c.fillStyle = "#15120e";
  c.textAlign = "center";
  c.fillText(txt, 0, 34);
  c.restore();
};

export { ease, pulse };
