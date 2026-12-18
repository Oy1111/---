// ============ kabinettet (skærmrum, står fast) ============
// krone (0–120) · marquee med teksten (120–632) · hjul-rude med krom-ramme (652–1868) · håndtag til højre · sokkel
const WIN = { x0: 26, x1: 986, y0: 652, y1: 1868 }; WIN.xc = (WIN.x0 + WIN.x1) / 2; WIN.yc = (WIN.y0 + WIN.y1) / 2; WIN.w = WIN.x1 - WIN.x0; WIN.h = WIN.y1 - WIN.y0;
const MQ = { x0: 26, x1: 1054, y0: 118, y1: 632 };
const S0 = { x: 0, y: 0 };
// pærernes jagt-mønster (periodisk i TOTAL) + blitz på nøgleord
function bulbOn(i, t) {
  const ch = .5 + .5 * Math.sin(TAU * (Math.round(TOTAL * 1.5) * t / TOTAL) - i * 1.1);
  return clamp(.25 + .75 * ch * ch + HIT(t) * .9);
}
let HIT = t => 0;
function drawCabinet(t) {
  // krop: kirsebærrød lak med prægede felter og creme-striber
  tin(S0, rect(0, 0, W, H), { col: P.red, h: .3, bev: 0, gloss: .55 });
  ink(S0, P.redD, c => { for (let x = -40; x < W + 40; x += 54) { c.globalAlpha = .18; c.fillRect(x, 0, 22, 120); } });
  // krone: solstråler + titel-skilt
  ink(S0, P.cream, c => { c.save(); c.beginPath(); c.rect(0, 0, W, 118); c.clip(); for (let k = 0; k < 24; k++) { const a = Math.PI + k / 24 * Math.PI, a2 = a + Math.PI / 48; c.beginPath(); c.moveTo(540, 150); c.lineTo(540 + Math.cos(a) * 900, 150 + Math.sin(a) * 900); c.lineTo(540 + Math.cos(a2) * 900, 150 + Math.sin(a2) * 900); c.fill(); } c.restore(); }, { gloss: .6 });
  tin(S0, rrectP(300, 26, 480, 78, 39), { col: P.navy, h: .6, bev: 8, dep: .35, gloss: .7, sh: 6 });
  const jf = typeof OUTRO === 'object' ? clamp(after(t, OUTRO.title, .35) - after(t, OUTRO.back, .3)) : 0, jsy = Math.max(.04, Math.abs(Math.cos(jf * Math.PI)));
  if (jf < .5) tinText({ x: 540, y: 67, sy: jsy }, '★ JACKPOT ★', '400 50px RYE', P.sun, { dh: .16, sh: 3 });
  else tinText({ x: 540, y: 67, sy: jsy }, 'EMBRACE IT', '400 46px RYE', P.cream, { dh: .16, sh: 3, emis: .3 });
  // marquee: creme kant, navy felt, pære-ramme
  tin(S0, rrectP(MQ.x0, MQ.y0, MQ.x1 - MQ.x0, MQ.y1 - MQ.y0, 34), { col: P.cream, h: .55, bev: 10, dep: .35, gloss: .65, sh: 10 });
  tin(S0, rrectP(MQ.x0 + 28, MQ.y0 + 28, MQ.x1 - MQ.x0 - 56, MQ.y1 - MQ.y0 - 56, 22), { col: P.navy, h: .4, bev: 8, dep: .25, gloss: .55 });
  ink(S0, P.navyD, c => { c.globalAlpha = .55; for (let k = 0; k < 40; k++) { const x = MQ.x0 + 60 + (k % 10) * 100 + (Math.floor(k / 10) % 2) * 50, y = MQ.y0 + 70 + Math.floor(k / 10) * 120; fillP(c, starP(x, y, 9, 4)); } });
  let bi = 0;
  for (let x = MQ.x0 + 40; x <= MQ.x1 - 40; x += 48) { bulb(S0, x, MQ.y0 + 14, 8, bulbOn(bi++, t)); }
  for (let y = MQ.y0 + 56; y <= MQ.y1 - 56; y += 48) { bulb(S0, MQ.x1 - 14, y, 8, bulbOn(bi++, t)); }
  for (let x = MQ.x1 - 40; x >= MQ.x0 + 40; x -= 48) { bulb(S0, x, MQ.y1 - 14, 8, bulbOn(bi++, t)); }
  for (let y = MQ.y1 - 56; y >= MQ.y0 + 56; y -= 48) { bulb(S0, MQ.x0 + 14, y, 8, bulbOn(bi++, t)); }
  // krom-ramme om hjul-ruden
  tin(S0, rrectP(WIN.x0 - 22, WIN.y0 - 22, WIN.w + 44, WIN.h + 44, 46), { col: '#c9ccd1', metal: .95, gloss: .95, h: .75, bev: 16, dep: .6, sh: 12 });
  tin(S0, rrectP(WIN.x0 - 4, WIN.y0 - 4, WIN.w + 8, WIN.h + 8, 30), { col: '#2a2a30', metal: .6, gloss: .8, h: .35, bev: 4, dep: .2 });
  // nitter i rammen
  for (const [x, y] of [[WIN.x0 - 8, WIN.y0 + 40], [WIN.x1 + 8, WIN.y0 + 40], [WIN.x0 - 8, WIN.y1 - 40], [WIN.x1 + 8, WIN.y1 - 40]]) rivet(S0, x, y, 7);
  // håndtag (højre side)
  drawLever(t);
  // sokkel
  tin(S0, rect(0, 1892, W, 28), { col: '#c9ccd1', metal: .9, gloss: .9, h: .55, bev: 6, dep: .3 });
}
// håndtaget trækkes før hvert spin
function leverPull(t) { let v = 0; for (const s0 of SPIN_S) { const s = s0 - .16; v = Math.max(v, Math.min(eout(after(t, s, .14)), 1 - eio(after(t, s + .2, .4)))); } return v; }
function drawLever(t) {
  const v = leverPull(t), len = 330, sy = lerp(1, -.62, eio(v));
  tin(S0, rrectP(1000, 1060, 64, 190, 26), { col: '#c9ccd1', metal: .95, gloss: .95, h: .7, bev: 10, dep: .5, sh: 8 });
  const L = { x: 1032, y: 1150, a: .04, sy };
  tin(L, rrectP(-11, -len, 22, len, 11), { col: '#d5d8dc', metal: 1, gloss: 1, h: .8, bev: 7, dep: .55, sh: 10 });
  tin({ x: 1032, y: 1150 - len * sy + .04 * 0, a: 0 }, circ(0, 0, 36), { col: P.red, h: .95, bev: 28, dep: .75, gloss: 1, sh: 14 });
}
