// ============ outro: et solkopi-kort i skærmrum (under vandmærket), fremkaldes linje for linje ============
const OUT = { t0: 52.55, y: 1622, w: 900, h: 500 };
function drawOutroSheet(t) {
  if (t < OUT.t0 - .3) return;
  const land = eout(after(t, OUT.t0 - .3, .45));
  const L = { scr: true, x: W / 2 + (1 - land) * 30, y: OUT.y + (1 - land) * 60, a: -.012 + (1 - land) * .05, s: 1 };
  const S = { w: OUT.w, h: OUT.h, seed: 909, amp: 2.4, tint: P.paperW, lift: .12 + (1 - land) * .8, coat: { w: OUT.w - 44, h: OUT.h - 40, seed: 77, a: 1 } };
  pctx.globalAlpha = land; shctx.globalAlpha = land;
  sheet(L, S);
  pctx.globalAlpha = 1; shctx.globalAlpha = 1;
  const all = rect(-S.w / 2, -S.h / 2, S.w, S.h);
  const tx = (c, s, f, x, y, al = 'center', sp = 0) => { c.font = f; c.textAlign = al; c.textBaseline = 'middle'; if (sp) c.letterSpacing = sp + 'px'; c.fillText(s, x, y); c.letterSpacing = '0px'; };
  const rowT = [OUT.t0 + .55, OUT.t0 + 1.05, OUT.t0 + 1.55, OUT.t0 + 2.1];
  // 2) kunstner + titel
  block(L, c => { tx(c, 'UKENDT KUNSTNER', '800 46px FR8', 0, -186, 'center', 8); tx(c, 'Uden Dig', '400 104px PM', 0, -104); c.fillRect(-300, -46, 600, 4); });
  // 3) LIKE · FØLG · SKRIV
  const rows = [['LIKE', 'hvis den ramte', 0], ['FØLG', 'for mere', 1], ['SKRIV', 'hvad du synes', 2]];
  rows.forEach(([a, b, k], i) => {
    const v = after(t, rowT[i], .25); if (v <= 0) return; const y = 8 + i * 66, x0 = -250;
    block(L, c => {
      c.save(); c.translate(x0, y); const sc = backOut(v); c.scale(sc, sc);
      if (k === 0) fillP(c, heartP(0, 2, 24));
      if (k === 1) { c.lineWidth = 9; c.beginPath(); c.moveTo(-20, 2); c.lineTo(-6, 16); c.lineTo(22, -16); c.stroke(); }
      if (k === 2) { c.beginPath(); c.ellipse(0, -2, 26, 20, 0, 0, TAU); c.moveTo(-14, 12); c.lineTo(-22, 28); c.lineTo(2, 16); c.fill(); }
      c.restore();
      tx(c, a, '800 50px FR8', x0 + 50, y + 2, 'left', 3);
      const aw = c.measureText(a).width + 3 * a.length;
      tx(c, b, 'italic 400 44px FR4I', x0 + 50 + aw + 26, y + 2, 'left');
    }, v);
  });
  // 4) og ønsk det næste nummer
  const v4 = after(t, rowT[3], .3);
  if (v4 > 0) block(L, c => { tx(c, 'og ønsk det næste nummer', 'italic 400 40px FR4I', 0, 210); }, v4);
  // fremkaldelse: eksponering fejer, skyl, vådt
  stateFill(L, 0, .62, all);
  stateSweep(L, 0, after(t, OUT.t0, .4), all, -S.w / 2, 0, S.w / 2, 0, .3);
  stateSweep(L, 1, after(t, OUT.t0 + .3, .45), all, 0, -S.h / 2, 0, S.h / 2, .35);
  stateFill(L, 2, after(t, OUT.t0 + .3, .15) * (1 - after(t, OUT.t0 + .9, 2.5)) * .85, all);
  flare(L, 0, -120, 700, pulse(t, OUT.t0 + .05, .9) * .9);
  rows.forEach((r, i) => flare(L, -250, 8 + i * 66, 160, pulse(t, rowT[i], .45) * .8));
}
