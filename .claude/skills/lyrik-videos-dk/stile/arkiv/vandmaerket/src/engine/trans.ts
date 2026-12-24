// Overgange mellem to færdige billeder (A = gammel scene, B = ny scene). p går 0 -> 1, skiftet sker ved p = 0.5.
import {NW, NH} from './paper';

export type TransKind = 'flip' | 'cube' | 'card' | 'zoom' | 'whip' | 'roll' | 'stamp' | 'iris' | 'split' | 'tilt' | 'cut';
type Img = CanvasImageSource;
const cl = (x: number, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
const io = (x: number) => { x = cl(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const eo = (x: number) => 1 - Math.pow(1 - cl(x), 3);
const ei = (x: number) => Math.pow(cl(x), 3);
const BG = '#0a0b0a';
const CX = NW / 2, CY = NH / 2;

// Et plan i 3D (billedets vandrette akse = u). Midtpunkt (cx, cz), retning (ux, uz). Kamera ved z = -f.
function planeY(ctx: CanvasRenderingContext2D, img: Img, cx: number, cz: number, ux: number, uz: number, f = 2000, shadeK = 0, N = 90) {
  const sw = NW / N;
  const pts: number[][] = [];
  for (let i = 0; i <= N; i++) {
    const u = -NW / 2 + i * sw;
    const x = cx + u * ux, z = cz + u * uz;
    const k = f / (f + z);
    pts.push([CX + (x - CX) * k, k]);
  }
  if (pts[N][0] - pts[0][0] < 2) return; // bagsiden vender mod os
  for (let i = 0; i < N; i++) {
    const [X0, k0] = pts[i], [X1, k1] = pts[i + 1];
    if (X1 <= X0) continue;
    const k = (k0 + k1) / 2, h = NH * k;
    ctx.drawImage(img, i * sw, 0, sw, NH, X0, CY - h / 2, X1 - X0 + 0.8, h);
  }
  if (shadeK > 0.01) {
    ctx.save(); ctx.fillStyle = `rgba(0,0,0,${shadeK})`; ctx.beginPath();
    const [Xa, ka] = pts[0], [Xb, kb] = pts[N];
    ctx.moveTo(Xa, CY - (NH * ka) / 2); ctx.lineTo(Xb, CY - (NH * kb) / 2); ctx.lineTo(Xb, CY + (NH * kb) / 2); ctx.lineTo(Xa, CY + (NH * ka) / 2);
    ctx.closePath(); ctx.fill(); ctx.restore();
  }
}
// samme om vandret akse (billedets lodrette akse = v)
function planeX(ctx: CanvasRenderingContext2D, img: Img, cy: number, cz: number, vy: number, vz: number, f = 2200, shadeK = 0, N = 120) {
  const sh = NH / N;
  const pts: number[][] = [];
  for (let i = 0; i <= N; i++) {
    const v = -NH / 2 + i * sh;
    const y = cy + v * vy, z = cz + v * vz;
    const k = f / (f + z);
    pts.push([CY + (y - CY) * k, k]);
  }
  if (pts[N][0] - pts[0][0] < 2) return;
  for (let i = 0; i < N; i++) {
    const [Y0, k0] = pts[i], [Y1, k1] = pts[i + 1];
    if (Y1 <= Y0) continue;
    const k = (k0 + k1) / 2, w = NW * k;
    ctx.drawImage(img, 0, i * sh, NW, sh, CX - w / 2, Y0, w, Y1 - Y0 + 0.8);
  }
  if (shadeK > 0.01) {
    ctx.save(); ctx.fillStyle = `rgba(0,0,0,${shadeK})`; ctx.beginPath();
    const [Ya, ka] = pts[0], [Yb, kb] = pts[N];
    ctx.moveTo(CX - (NW * ka) / 2, Ya); ctx.lineTo(CX + (NW * ka) / 2, Ya); ctx.lineTo(CX + (NW * kb) / 2, Yb); ctx.lineTo(CX - (NW * kb) / 2, Yb);
    ctx.closePath(); ctx.fill(); ctx.restore();
  }
}
// fuldt billede med skala/rotation/forskydning om et fokuspunkt
function put(ctx: CanvasRenderingContext2D, img: Img, s = 1, dx = 0, dy = 0, r = 0, a = 1, fx = CX, fy = CY) {
  ctx.save(); ctx.globalAlpha = a;
  ctx.translate(fx + dx, fy + dy); ctx.rotate(r); ctx.scale(s, s); ctx.translate(-fx, -fy);
  ctx.drawImage(img, 0, 0, NW, NH); ctx.restore();
}
// bevægelses-sløring: flere svage kopier langs bevægelsen
function smear(ctx: CanvasRenderingContext2D, img: Img, n: number, f: (k: number) => [number, number, number, number], a = 0.22) {
  put(ctx, img, ...f(0));
  for (let k = 1; k <= n; k++) { const [s, dx, dy, r] = f(k / n); put(ctx, img, s, dx, dy, r, a * (1 - k / (n + 1))); }
}

export type TransOpt = {fx?: number; fy?: number; dir?: number; stampTxt?: string};

export function transition(ctx: CanvasRenderingContext2D, kind: TransKind, A: Img, B: Img, p: number, o: TransOpt = {}) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  ctx.fillStyle = BG; ctx.fillRect(0, 0, NW, NH);
  const dir = o.dir ?? 1;
  const fx = o.fx ?? CX, fy = o.fy ?? CY;
  switch (kind) {
    case 'cube': {
      // terning der drejer: A er forsiden, B er sidefladen (højre for dir=1, venstre for dir=-1)
      const a = io(p) * (Math.PI / 2) * dir, D = NW / 2;
      const f = 1900, ccz = D + Math.sin(io(p) * Math.PI) * 520;
      const R = (x: number, z: number) => [x * Math.cos(a) + z * Math.sin(a), -x * Math.sin(a) + z * Math.cos(a)];
      const mkF = (img: Img, ox: number, oz: number, ux: number, uz: number) => {
        const [cx, cz] = R(ox, oz), [vx, vz] = R(ux, uz);
        return {img, cx: CX + cx, cz: ccz + cz, ux: vx, uz: vz, sh: Math.abs(vz) * 0.6};
      };
      const faces = [mkF(A, 0, -D, 1, 0), mkF(B, dir * D, 0, 0, dir)].sort((x, y) => y.cz - x.cz);
      for (const F of faces) planeY(ctx, F.img, F.cx, F.cz, F.ux, F.uz, f, F.sh);
      break;
    }
    case 'card': {
      // sedlen vendes om sin lodrette akse
      const a = io(p) * Math.PI * dir, f = 2000, lift = Math.sin(io(p) * Math.PI) * 380;
      if (Math.abs(a) < Math.PI / 2) planeY(ctx, A, CX, lift, Math.cos(a), Math.sin(a), f, Math.abs(Math.sin(a)) * 0.55);
      else { const b = a - Math.PI * dir; planeY(ctx, B, CX, lift, Math.cos(b), Math.sin(b), f, Math.abs(Math.sin(b)) * 0.55); }
      break;
    }
    case 'tilt': {
      // A vælter bagover om bundkanten og afslører B, der ligger klar bagved
      const e = io(p);
      const a = ei(e) * (Math.PI / 2) * 0.985;
      put(ctx, B, 1.16 - 0.16 * eo(p), 0, 0, 0, 1);
      ctx.fillStyle = `rgba(0,0,0,${0.5 * (1 - e)})`; ctx.fillRect(0, 0, NW, NH);
      planeX(ctx, A, NH - Math.cos(a) * (NH / 2), Math.sin(a) * (NH / 2), Math.cos(a), -Math.sin(a), 2200, Math.sin(a) * 0.55);
      break;
    }
    case 'zoom': {
      // ind gennem A (mod fokuspunkt) -> hvidt papirblink -> B trækkes ud
      if (p < 0.5) {
        const e = ei(p * 2);
        smear(ctx, A, 5, (k) => [1 + e * 3.2 * (1 + k * 0.25), 0, 0, e * 0.15 * dir], 0.25);
        ctx.fillStyle = `rgba(246,240,222,${cl((p - 0.3) / 0.2) * 0.95})`; ctx.fillRect(0, 0, NW, NH);
      } else {
        const e = 1 - eo((p - 0.5) * 2);
        smear(ctx, B, 4, (k) => [1 + e * 1.6 * (1 - k * 0.18), 0, 0, -e * 0.1 * dir], 0.25);
        ctx.fillStyle = `rgba(246,240,222,${cl(e * 1.6 - 0.3) * 0.9})`; ctx.fillRect(0, 0, NW, NH);
      }
      return void ctx.restore();
    }
    case 'whip': {
      // hurtig panorering med sløring
      const e = io(p), W = NW * 1.08;
      smear(ctx, A, 6, (k) => [1, -e * W * dir + k * 120 * dir * Math.sin(Math.PI * p), 0, 0], 0.3);
      smear(ctx, B, 6, (k) => [1, (1 - e) * W * dir + k * 120 * dir * Math.sin(Math.PI * p), 0, 0], 0.3);
      break;
    }
    case 'roll': {
      // seddeltæller: lodret rul med sløring
      const e = io(p), H = NH * 1.02;
      smear(ctx, A, 6, (k) => [1, 0, -e * H + k * 160 * Math.sin(Math.PI * p), 0], 0.3);
      smear(ctx, B, 6, (k) => [1, 0, (1 - e) * H + k * 160 * Math.sin(Math.PI * p), 0], 0.3);
      break;
    }
    case 'flip': {
      // sedlen trækkes ned og væk (tællemaskine), den nye ligger under
      put(ctx, B, 1.08 - 0.08 * eo(p), 0, 0, 0, 1);
      const ez = (x: number) => Math.pow(cl(x), 1.7);
      for (let k = 2; k >= 0; k--) {
        const ee = ez(p * 1.1 - k * 0.05);
        put(ctx, A, 1 + ee * 0.12, 0, ee * NH * 1.18, ee * 0.1 * dir, k === 0 ? 1 : 0.16, CX, 0);
      }
      break;
    }
    case 'split': {
      // sedlen rives over på midten
      const e = eo((p - 0.15) / 0.85);
      put(ctx, B, 1.18 - 0.18 * eo(p), 0, 0, 0, 1);
      const off = e * NW * 0.62;
      const tear = (c: CanvasRenderingContext2D, side: number) => {
        c.beginPath();
        const xs = side < 0 ? 0 : NW;
        c.moveTo(xs, 0);
        for (let y = 0; y <= NH; y += 40) { const j = Math.sin(y * 0.071) * 14 + Math.sin(y * 0.23) * 8; c.lineTo(CX + j, y); }
        c.lineTo(xs, NH); c.closePath();
      };
      for (const side of [-1, 1]) {
        ctx.save(); ctx.translate(side * off, Math.abs(side) * e * 60); ctx.rotate(side * e * 0.08);
        tear(ctx, side); ctx.clip(); ctx.drawImage(A, 0, 0); ctx.restore();
      }
      break;
    }
    case 'iris': {
      // B åbner sig i en voksende cirkel fra et punkt (fx solen), med guld-kant
      const e = io(p);
      put(ctx, A, 1 + e * 0.25, 0, 0, 0, 1, fx, fy);
      const R = e * Math.hypot(NW, NH) * 1.05;
      ctx.save(); ctx.beginPath(); ctx.arc(fx, fy, R, 0, Math.PI * 2); ctx.clip();
      put(ctx, B, 1.2 - 0.2 * e, 0, 0, 0, 1, fx, fy); ctx.restore();
      if (R > 1) {
        ctx.save(); ctx.strokeStyle = '#e9c77a'; ctx.lineWidth = 16 * (1 - e) + 3; ctx.globalAlpha = 0.9;
        ctx.beginPath(); ctx.arc(fx, fy, R, 0, Math.PI * 2); ctx.stroke();
        ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(fx, fy, R + 14, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
      }
      break;
    }
    case 'stamp': {
      // et kæmpe stempel smækker ned over billedet; når det løftes, ligger den nye scene der med et rødt aftryk
      const RED = 'rgb(128,36,26)';
      const txt = o.stampTxt || 'BETALT';
      if (p < 0.5) {
        const e = ei(p * 2);
        put(ctx, A, 1 + e * 0.06, 0, 0, 0, 1);
        const s = 2.7 - e * 0.45, oy = -(1 - e) * 2700, sd = (1 - e) * 160;
        ctx.save(); ctx.translate(CX, CY + oy); ctx.rotate(-0.12);
        ctx.fillStyle = `rgba(0,0,0,${0.5 + 0.2 * e})`; ctx.fillRect(-500 * s + sd, -500 * s + sd * 2.2, 1000 * s, 1000 * s);
        ctx.scale(s, s);
        ctx.fillStyle = '#2b1d16'; ctx.fillRect(-500, -500, 1000, 1000);
        ctx.fillStyle = RED; ctx.fillRect(-470, -470, 940, 940);
        ctx.strokeStyle = '#e8d9b8'; ctx.globalAlpha = 0.25; ctx.lineWidth = 6; ctx.strokeRect(-430, -430, 860, 860);
        ctx.restore();
      } else {
        const e = eo((p - 0.5) * 2);
        put(ctx, B, 1.06 - 0.06 * e, 0, 0, 0, 1);
        ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.translate(CX, CY); ctx.rotate(-0.12); ctx.globalAlpha = 1 - e;
        ctx.fillStyle = RED; ctx.fillRect(-1200, -1500, 2400, 3000);
        ctx.restore();
        ctx.save(); ctx.translate(CX, CY); ctx.rotate(-0.12); ctx.globalAlpha = (1 - e) * 0.95;
        ctx.strokeStyle = RED; ctx.lineWidth = 18; ctx.strokeRect(-460, -150, 920, 300);
        ctx.font = '210px Anton'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = RED; ctx.fillText(txt, 0, 10);
        ctx.restore();
      }
      break;
    }
    default:
      put(ctx, p < 0.5 ? A : B);
  }
  ctx.restore();
}
