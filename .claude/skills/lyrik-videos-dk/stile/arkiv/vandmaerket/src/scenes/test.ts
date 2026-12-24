import type {Scene} from '../engine/frame';
export const test: Scene = {
  id: 'test', start: 0, end: 10, serial: 'BM 000 001',
  cam: (lt) => ({x: 540, y: 960, s: 1 + lt * 0.01}),
  draw: (F) => {
    const {S, O} = F;
    // himmel: lys med vandrette linjer
    const g = S.createLinearGradient(0, 640, 0, 1300);
    g.addColorStop(0, F.T(0.85, 0)); g.addColorStop(1, F.T(0.55, 0));
    S.fillStyle = g; S.fillRect(0, 640, 1080, 700);
    // kugle med ringe
    F.center(0, 540, 1000);
    const rg = S.createRadialGradient(470, 930, 10, 540, 1000, 220);
    rg.addColorStop(0, F.T(0.95, 30, 2, 0)); rg.addColorStop(1, F.T(0.1, 30, 2, 0));
    S.fillStyle = rg; S.beginPath(); S.arc(540, 1000, 220, 0, 7); S.fill();
    // jord
    const g2 = S.createLinearGradient(0, 1250, 0, 1710);
    g2.addColorStop(0, F.T(0.6, 12)); g2.addColorStop(1, F.T(0.05, 12));
    S.fillStyle = g2; S.fillRect(0, 1250, 1080, 460);
    // bølger
    S.fillStyle = F.T(0.4, 0, 1, 3); S.fillRect(100, 1350, 880, 120);
    // prikker
    S.fillStyle = F.T(0.5, 45, 3); S.beginPath(); S.arc(250, 800, 90, 0, 7); S.fill();
    O.strokeStyle = 'rgb(24,54,44)'; O.lineWidth = 2.5; O.beginPath(); O.arc(540, 1000, 220, 0, 7); O.stroke();
  },
};
