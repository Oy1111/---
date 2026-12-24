// ============ FIGURER: kongen (gadekunst-kridt), kridtsky, støv, hinkerude, kridtstykker ============
const SKIN = '#9a6444', SKIN_L = '#d29a6e', SKIN_D = '#5a3624', JER = '#f2c64a', JER_D = '#c9932a', PUR = '#7c55d6', LOC = '#6a4a34', LOC_L = '#b48a62';
function kingFig(c, x, y, s, t, o = {}) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const prog = o.prog ?? 1;
  // ARME (bag trøjen): skulder -> albue -> håndled -> hånd med spredte fingre
  for (const sd of [-1, 1]) {
    const sh = [sd * 170, -330], el = [sd * 300, -520], wr = [sd * 330, -720];
    // arm som tyk, blendet kridtstreg: overarm + underarm, lys fra højre (lampen)
    const arm = [sh, [sd * 250, -440], el, [sd * 322, -620], wr];
    c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
    const q = wob(arm, 7 + sd, 2, 6);
    c.globalAlpha = .95; c.strokeStyle = SKIN; c.lineWidth = 74; strokePts(c, q.slice(0, Math.ceil(q.length * .55)));
    c.lineWidth = 60; strokePts(c, q.slice(Math.floor(q.length * .45)));
    // lys side og skygge-side
    c.globalAlpha = .75; c.strokeStyle = SKIN_L; c.lineWidth = 20; c.save(); c.translate(sd > 0 ? 16 : 14, -4); strokePts(c, q); c.restore();
    c.globalAlpha = .7; c.strokeStyle = SKIN_D; c.lineWidth = 18; c.save(); c.translate(sd > 0 ? -22 : -22, 4); strokePts(c, q); c.restore();
    c.restore();
    // muskel-skygge ved albuen
    cline(c, [[el[0] - sd * 12, el[1] + 30], [el[0] + sd * 6, el[1] - 20]], { col: SKIN_D, w: 10, p: .6, seed: 50 + sd, tip: false });
    // hånd: håndflade + fingre (spredt, som når kridtet kastes)
    c.save(); c.translate(wr[0], wr[1]); c.rotate(sd * .12);
    csmear(c, cc => { cc.ellipse(0, -40, 40, 48, 0, 0, 7); }, SKIN, .95);
    for (let f = 0; f < 5; f++) {
      const a = -Math.PI / 2 + (f - 2) * .32 * sd + (f === 0 ? -sd * .5 : 0), L = f === 0 ? 52 : 70 - Math.abs(f - 2.4) * 8;
      const bx = Math.cos(a) * 30, by = -40 + Math.sin(a) * 36;
      cline(c, [[bx, by], [bx + Math.cos(a) * L, by + Math.sin(a) * L]], { col: SKIN, w: 22, p: .95, seed: 40 + f + sd * 10, jit: 1, tip: false });
    }
    cline(c, [[-38, -30], [-30, 10], [30, 10], [38, -30]], { col: SKIN_D, w: 6, p: .6, seed: 60 + sd, tip: false });
    c.restore();
    // armbånd på venstre håndled (hvidt sved-bånd som på coveret)
    if (sd < 0) cline(c, [[wr[0] - 34, wr[1] + 18], [wr[0] + 30, wr[1] + 24]], { col: P.chalk, w: 22, p: .95, seed: 77, tip: false });
    // tatoveringsantydning på højre underarm (bare skygge-streger, ingen motiver)
    if (sd > 0) for (let k = 0; k < 3; k++) cline(c, [[sd * (318 - k * 6), -560 - k * 40], [sd * (300 - k * 4), -610 - k * 40]], { col: SKIN_D, w: 5, p: .5, seed: 90 + k, tip: false });
  }
  // HOVED bagfra + DREADS
  csmear(c, cc => cc.ellipse(0, -470, 78, 92, 0, 0, 7), LOC, .95);
  const locs = 15;
  for (let i = 0; i < locs; i++) {
    const u = i / (locs - 1), sx = lerp(-70, 70, u), top = -540 + Math.abs(sx) * .5, len = 170 + 40 * Math.sin(i * 2.1) + (Math.abs(sx) > 40 ? 30 : 0);
    const pts = []; for (let k = 0; k <= 8; k++) { const v = k / 8; pts.push([sx * (1 + v * .35) + Math.sin(v * 5 + i) * 6, top + v * len]); }
    cline(c, pts, { col: i % 3 === 0 ? LOC_L : LOC, w: 15, p: .95, seed: 100 + i, jit: 1.4, tip: false });
    if (i % 2) cline(c, pts.map(q => [q[0] + 4, q[1]]), { col: '#2c1e16', w: 4, p: .5, seed: 130 + i, tip: false });
  }
  // nakke-skygge
  csmear(c, cc => cc.ellipse(0, -360, 60, 26, 0, 0, 7), SKIN_D, .7);
  // TRØJE (tank top bagfra)
  const jer = cc => {
    cc.moveTo(-70, -370); cc.quadraticCurveTo(0, -352, 70, -370);
    cc.lineTo(120, -360); cc.quadraticCurveTo(150, -250, 205, -205); cc.lineTo(190, 0); cc.lineTo(-190, 0); cc.lineTo(-205, -205); cc.quadraticCurveTo(-150, -250, -120, -360); cc.closePath();
  };
  const jg = c.createLinearGradient(-200, 0, 200, 0); jg.addColorStop(0, JER_D); jg.addColorStop(.45, JER); jg.addColorStop(.7, '#ffe08a'); jg.addColorStop(1, JER_D);
  csmear(c, jer, jg, .95);
  cfill(c, jer, { col: '#fff3c4', p: .22, gap: 14, ang: -.9, bb: [-210, -380, 420, 380], seed: 9 });
  // skulder-hud udenfor stropperne
  for (const sd of [-1, 1]) csmear(c, cc => { cc.moveTo(sd * 120, -362); cc.quadraticCurveTo(sd * 200, -380, sd * 215, -320); cc.quadraticCurveTo(sd * 210, -250, sd * 205, -210); cc.quadraticCurveTo(sd * 150, -250, sd * 120, -360); cc.closePath(); }, SKIN, .92);
  // lilla kanter
  cline(c, [[-70, -370], [0, -354], [70, -370]], { col: PUR, w: 12, p: .95, seed: 31, tip: false });
  for (const sd of [-1, 1]) cline(c, [[sd * 120, -360], [sd * 150, -250], [sd * 205, -205]], { col: PUR, w: 12, p: .95, seed: 32 + sd, tip: false });
  // KING VON + 64 på ryggen
  c.save(); c.font = '400 54px LG'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.globalAlpha = .95; c.fillStyle = PUR;
  const nm = 'KING VON'; let ax = -c.measureText(nm).width / 2;
  for (const ch of nm) { const w = c.measureText(ch).width, cx = ax + w / 2, cy = -268 + (cx * cx) * .0011; c.save(); c.translate(cx, cy); c.rotate(cx * .0012); c.fillText(ch, 0, 0); c.restore(); ax += w; }
  c.font = '400 180px LG'; c.lineWidth = 16; c.strokeStyle = P.chalk; c.lineJoin = 'round'; c.strokeText('64', 0, -120); c.fillText('64', 0, -120);
  c.restore();
  // kontur om trøjen
  cline(c, [[-190, 0], [-205, -205], [-150, -250], [-120, -360]], { col: JER_D, w: 6, p: .5, seed: 33, tip: false });
  cline(c, [[190, 0], [205, -205], [150, -250], [120, -360]], { col: JER_D, w: 6, p: .5, seed: 34, tip: false });
  c.restore();
}
// kridt-skyen fra kastet (gnedet hvidt kridt over hænderne)
function chalkCloud(c, x, y, s, t, a = 1) {
  c.save(); c.translate(x, y); c.scale(s, s); c.lineCap = 'round';
  // søjle der stiger op fra hænderne og breder sig (gnedet kridt: mange bløde, lave-tryk strøg)
  for (let i = 0; i < 70; i++) {
    const v = rnd(i * 1.9), w0 = 60 + v * 330, yy = -v * 560, xx = (rnd(i * 3.7) - .5) * w0 * 1.1;
    const L = 40 + rnd(i * 5.1) * 120, ang = -Math.PI / 2 + (rnd(i * 2.3) - .5) * 1.6;
    const pts = []; for (let k = 0; k <= 6; k++) { const u = k / 6; pts.push([xx + Math.cos(ang) * L * u + Math.sin(u * 4 + i) * 14, yy + Math.sin(ang) * L * u]); }
    c.globalAlpha = (.16 + rnd(i * 7.3) * .22) * a * (1 - v * .45); c.strokeStyle = i % 5 === 0 ? '#cfdcff' : P.chalk; c.lineWidth = 16 + rnd(i * 8.1) * 34;
    strokePts(c, pts);
  }
  for (let i = 0; i < 14; i++) {
    const v = rnd(i * 4.4), px = (rnd(i * 6.1) - .5) * (100 + v * 300), py = -v * 520, r = 50 + rnd(i * 2.2) * 90;
    const gr = c.createRadialGradient(px, py, 0, px, py, r); gr.addColorStop(0, `rgba(244,242,236,${.26 * a})`); gr.addColorStop(1, 'rgba(244,242,236,0)');
    c.fillStyle = gr; c.globalAlpha = 1; c.beginPath(); c.arc(px, py, r, 0, 7); c.fill();
  }
  c.restore();
}
// luftbåret kridtstøv (over jorden, loop-sikkert: perioder går op i TOTAL)
function airDust(g, cam, x, y, w, h, t, n = 70, a = 1) {
  g.save(); camT(g, cam);
  for (let i = 0; i < n; i++) {
    const per = TOTAL / (5 + (i % 4)), ph = pmod(t / per + rnd(i * 1.3), 1);
    const px = x + (rnd(i * 2.7) - .5) * w + Math.sin(ph * 6.283 + i) * 30, py = y - ph * h + Math.cos(ph * 6.283 * 2 + i) * 14;
    const al = a * Math.sin(ph * Math.PI) * (.25 + rnd(i * 4.1) * .5);
    g.globalAlpha = al; g.fillStyle = '#eef0f6'; g.beginPath(); g.arc(px, py, 1.5 + rnd(i * 6.6) * 4, 0, 7); g.fill();
  }
  g.restore();
}

// ---------- hinkerude ----------
function hopscotch(c, x, y, t, o = {}) {
  // rækker nedefra: 1 | 2 | 3 | 4-5 | 6 | 7-8 | HOME (halvcirkel med krone)
  const q = 150, rows = [[1], [2], [3], [4, 5], [6], [7, 8]];
  const lit = o.lit || (() => 0);
  let yy = y;
  rows.forEach((r, ri) => {
    const n = r.length, x0 = x - n * q / 2;
    r.forEach((num, k) => {
      const lx = x0 + k * q, ly = yy - q, L = lit(num);
      if (L > 0) cfill(c, cc => cc.rect(lx + 8, ly + 8, q - 16, q - 16), { col: P.gold, p: .55 * L, gap: 11, bb: [lx, ly, q, q], seed: 300 + num });
      crect(c, lx, ly, q, q, { w: 10, seed: 310 + num, p: .92 });
      chand(c, String(num), lx + q / 2, ly + q / 2 + 6, 82, { font: 'LG', p: .9, col: num === 8 ? P.gold : P.chalk });
    });
    yy -= q;
  });
  // HOME-bue
  const hp = []; for (let i = 0; i <= 24; i++) { const a = Math.PI + i / 24 * Math.PI; hp.push([x + Math.cos(a) * q, yy + Math.sin(a) * q * .95]); }
  cline(c, hp, { w: 10, seed: 330, p: .92 });
  chand(c, 'HOME', x, yy - 52, 52, { font: 'LG', p: .9 });
  return yy; // toppen
}

// løse kridtstykker på jorden
function chalkSticks(g, x, y, seed, t) {
  const cols = [P.chalk, P.pink, P.sky, P.gold, P.purple, P.mint];
  for (let i = 0; i < 5; i++) {
    const px = x + (rnd(seed * 9 + i) - .5) * 160, py = y + (rnd(seed * 7 + i) - .5) * 120, a = rnd(seed * 5 + i) * 6.28, L = 40 + rnd(seed + i) * 50;
    g.save(); g.translate(px, py); g.rotate(a);
    g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 8; g.shadowOffsetX = 5; g.shadowOffsetY = 6;
    g.fillStyle = cols[(seed + i) % cols.length]; rrect(g, -L / 2, -9, L, 18, 8); g.fill();
    g.shadowColor = 'transparent'; g.fillStyle = 'rgba(255,255,255,.25)'; g.fillRect(-L / 2 + 4, -7, L - 8, 4);
    g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(-L / 2 + 4, 3, L - 8, 4);
    g.restore();
  }
}

// ---------- kamera-nøgler (t, s, z, ox, oy) ----------
