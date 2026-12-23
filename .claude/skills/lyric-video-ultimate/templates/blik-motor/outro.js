// ============ OUTRO: jackpot! båndet på plakaten vender til titlen, og en udbetalingsplade vipper op i ruden ============
const OUTRO = { title: 50.55, back: 53.85, plate: 51.3, rows: [51.8, 52.05, 52.3], ask: 52.7 };
const outroActive = t => t > OUTRO.plate - .02;
function drawOutro(t) {
  if (!outroActive(t)) return;
  const k = after(t, OUTRO.plate, .5), sy = Math.max(.02, backOut(k, 1.3));
  const H0 = { x: WIN.xc, y: 1850, sy };
  const L = sub(H0, 0, -250);
  tin(L, rrectP(-430, -255, 860, 510, 34), { col: P.red, h: .55, bev: 14, dep: .4, gloss: .9, sh: 20 });
  tin(L, rrectP(-404, -229, 808, 458, 22), { col: P.cream, h: .62, bev: 8, dep: .3, gloss: .75 });
  for (const [x, y] of [[-410, -235], [410, -235], [-410, 235], [410, 235]]) rivet(L, x, y, 9);
  tinText(sub(L, 0, -180), 'NDOTZ', '400 84px RYE', P.red, { dh: .16, sp: 8 });
  tinText(sub(L, 0, -112), 'Embrace It', '400 60px LOB', P.navy, { dh: .12 });
  ink(L, P.red, c => { for (let i = -6; i <= 6; i++) fillP(c, starP(i * 56, -66, i % 2 ? 7 : 11, i % 2 ? 3 : 4.5)); });
  const rows = [['LIKE', 'hvis den ramte', 'heart'], ['FØLG', 'for mere', 'check'], ['SKRIV', 'hvad du synes', 'chat']];
  rows.forEach(([w, s, ic], i) => { const r = spring(after(t, OUTRO.rows[i], .8)); if (r <= 0) return; const R = { ...sub(L, 0, -14 + i * 66), sy: sy * Math.min(1.15, r) };
    tin(R, rrectP(-360, -29, 720, 58, 14), { col: [P.sun, '#fbe9b0', P.sun][i], h: .58, bev: 6, gloss: .85, sh: 6 });
    const I = sub(R, -318, 0);
    if (ic === 'heart') tin(I, heartP(0, 2, 30), { col: P.red, h: .85, bev: 7, gloss: 1 });
    if (ic === 'check') { tin(I, circ(0, 0, 24), { col: P.teal, h: .8, bev: 8, gloss: 1 }); ink(I, P.cream, c => { c.lineWidth = 7; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(-11, 0); c.lineTo(-3, 9); c.lineTo(12, -9); c.stroke(); }); }
    if (ic === 'chat') { tin(I, c => { c.ellipse(0, -2, 28, 21, 0, 0, TAU); c.moveTo(-14, 14); c.lineTo(-22, 28); c.lineTo(-2, 17); c.closePath(); }, { col: P.navy, h: .8, bev: 7, gloss: 1 }); ink(I, P.cream, c => { for (const x of [-10, 0, 10]) fillP(c, circ(x, -2, 3.2)); }); }
    tinText(sub(R, -270, 2), w, '400 46px ALFA', P.red, { align: 'left', dh: .1 });
    tinText(sub(R, -90, 0), s, '400 42px LOB', P.navy, { align: 'left', dh: .08 }); });
  const a = spring(after(t, OUTRO.ask, .8));
  if (a > 0) tinText({ ...sub(L, 0, 186), sy: sy * Math.min(1.1, a) }, 'og ønsk det næste nummer', '400 44px LOB', P.red, { dh: .1 });
}
