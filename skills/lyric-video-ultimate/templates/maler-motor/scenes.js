// Eksempel-scener. Hver scene: { t0, trans:{type:'ripple'|'flare'|'brush'|'smoke'|'cut', d, x, y, dir}, draw(c,t,lt), over(c,t,lt), detail(t,lt)->[[x,y,w,h]], bloom, bloomThr, flow, big }
// draw() tegner GROFT i verdens-enheder (1080x1920) – motoren maler det om med penselstrøg.
// over() tegnes SKARPT i skærm-rum efter malingen (regn, gnister, tekst inde i verdenen; brug samme cam() for at følge kameraet).
const ASSETS = {};
const HITS = []; // [tid, styrke] kamera-ryk
function cam(c, cx, cy, z, rot = 0) { c.translate(540, 960); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy); }
function prepScenes() { HITS.push([at(1, 'love'), .6]); }
const S0 = {
  t0: 0,
  draw(c, t, lt) {
    const k = eio(lt / 3); cam(c, 540, 1000 - k * 60, 1 + k * .08);
    c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, P.umber], [.55, P.ochre], [1, P.deep]]); c.fillRect(-200, -200, 1500, 2400);
    smokeField(c, t, -200, 300, 1500, 1400, [P.ochre, P.bronze, P.olive, P.sand], 26, 3);
    // vindue med lys (WINDOW tænder)
    const on = after(t, at(0, 'window') - .1, .4);
    c.fillStyle = '#20180c'; c.fillRect(300, 820, 480, 640); c.fillStyle = vgrad(c, 0, 840, 0, 1440, [[0, '#2c3432'], [1, on ? '#c89a52' : '#4a4a3a']]); c.fillRect(330, 850, 420, 580);
    glow(c, 540, 1140, 420, '#ffd890', .5 * on);
  },
  over(c, t, lt) { rain(c, t, { n: 200, alpha: .9, ang: .1 }); motes(c, t, 40, [0, 600, W, 1000]); },
  detail: () => [[300, 820, 480, 640]], bloom: .5
};
const S1 = {
  t0: 3.0, trans: { type: 'ripple', d: .6, x: 540, y: 1100 },
  draw(c, t, lt) {
    cam(c, 540, 1000, 1 + eio(lt / 3) * .1);
    c.fillStyle = vgrad(c, 0, 0, 0, H, [[0, '#1e180e'], [1, '#6a5432']]); c.fillRect(-200, -200, 1500, 2400);
    const k = eout(after(t, at(1, 'love') - .1, .6));
    glow(c, 540, 1150, 380, '#fff0c0', .6); heartPath(c, 540, 1150, 260 * (.6 + .4 * k)); c.fillStyle = vgrad(c, 0, 1000, 0, 1260, [[0, '#ffeab0'], [1, '#c07a2e']]); c.fill();
  },
  over(c, t, lt) { rain(c, t, { n: 120, alpha: .7 }); },
  detail: () => [[340, 950, 400, 400]], bloom: .5
};
function heartPath(c, x, y, s) {
  c.beginPath(); c.moveTo(x, y + s * .35);
  c.bezierCurveTo(x - s * .1, y + s * .2, x - s * .55, y + s * .05, x - s * .5, y - s * .25);
  c.bezierCurveTo(x - s * .45, y - s * .55, x - s * .05, y - s * .55, x, y - s * .25);
  c.bezierCurveTo(x + s * .05, y - s * .55, x + s * .45, y - s * .55, x + s * .5, y - s * .25);
  c.bezierCurveTo(x + s * .55, y + s * .05, x + s * .1, y + s * .2, x, y + s * .35); c.closePath();
}
const SC = [S0, S1];
