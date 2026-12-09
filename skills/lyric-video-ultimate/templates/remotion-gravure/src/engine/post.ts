import {assets, NW, NH, mk} from './paper';
let R: HTMLCanvasElement[] | null = null;
// Lampe, vignet, korn + trykplader der glider (rød/teal) på nøgleord
export function post(ctx: CanvasRenderingContext2D, t: number, info: any) {
  const A = assets();
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const hit = info.bc?.hit || 0;
  if (hit > 0.3) {
    if (!R) R = [mk(NW, NH), mk(NW, NH)];
    const [a, b] = R.map((c) => c.getContext('2d')!);
    const d = 9 * (hit - 0.3) / 0.7;
    a.globalCompositeOperation = 'source-over'; a.drawImage(ctx.canvas, 0, 0);
    a.globalCompositeOperation = 'multiply'; a.fillStyle = '#ff0000'; a.fillRect(0, 0, NW, NH);
    b.globalCompositeOperation = 'source-over'; b.drawImage(ctx.canvas, 0, 0);
    b.globalCompositeOperation = 'multiply'; b.fillStyle = '#00ffff'; b.fillRect(0, 0, NW, NH);
    ctx.globalCompositeOperation = 'source-over'; ctx.drawImage(R[1], -d * 0.6, d * 0.3);
    ctx.globalCompositeOperation = 'lighter'; ctx.drawImage(R[0], d, -d * 0.2);
    ctx.globalCompositeOperation = 'source-over';
  }
  // varm lampe ovenfra, falder af mod kanterne
  ctx.globalCompositeOperation = 'multiply';
  const g = ctx.createRadialGradient(NW * 0.45, NH * 0.36, 260, NW * 0.5, NH * 0.5, 1300);
  g.addColorStop(0, 'rgb(255,251,240)'); g.addColorStop(0.6, 'rgb(238,226,202)'); g.addColorStop(1, 'rgb(92,78,62)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, NW, NH);
  // korn
  ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.12;
  ctx.drawImage(A.grain[Math.floor(t * 30) % 4], 0, 0, NW, NH);
  ctx.restore();
}
