// ============ DEMO-scener til graverings-motoren (byg dine egne – ny stil hver gang) ============
// tone(c,t,lt,cam): tegn BLØDT lys/mørke (gradienter, former) i verdens-koordinater -> bliver til graverede linjer.
// lines(t,lt,cam): linje-indstillinger (px, amp, lam, bow, hatch, mode 'wave'|'rings'|'vert', uv, rake).
// over(c,t,lt,cam): skarpe ornamenter oven på (guilloche, rammer, tal, tekst-i-verden). screen(): skærm-rum.
const ASSETS = {};           // fx { tone: 'assets/portrait_tone.png' } (lav den med scripts/engrave.py --tone)
const HITS = [], SC = [];
const CAM0 = { x: 540, y: 1080, z: 1.08 };
SC.push({
  t0: 0, cam: t => ({ x: 540, y: 1080, z: CAM0.z + .04 * Math.sin(t / TOTAL * Math.PI) }), // loop: samme kamera i start og slut
  tone: (c, t) => {
    platePaper(c); c.save(); vClip(c); c.clip();
    sky(c, VW, '#f1efe0', '#c3c7b2');
    ell(c, 760, 900, 70, 70, '#f6f1d6');
    house(c, 380, 1050, 320, 330, { lit: true });
    c.fillStyle = lgrad(c, 0, 1380, 0, 1550, [[0, '#a8ae9b'], [1, '#56614f']]); c.fillRect(VW.x, 1380, VW.w, 170);
    c.restore();
  },
  lines: () => ({ px: 6.2, amp: 4, lam: 46, hatch: .25 }),
  over: (c, t) => {
    const eT = at(1, 'eight');
    plateOver(c, t, { title: 'ONE TO EIGHT', sub: 'Demo Series', num: t < eT ? '1' : '8' });
    stamp(c, 540, 1200, 'GENUINE', after(t, eT, .15), { px: 70 });
  },
});
