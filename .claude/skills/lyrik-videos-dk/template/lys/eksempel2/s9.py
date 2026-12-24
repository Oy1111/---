"""9 VASKEMÆRKET (Lamin - 100 %). Helt tæt på mærket i trøjen: der står, hvad den er lavet af. Stoffet bølger på "føles", vasketegnene kommer på slaget, og nålen syr 100 % med rød tråd, mens han siger det."""
from faelles2 import *
SEK, START, SANG = 16 * .4687, 20.14, 'lamin'; BEAT = .4687
o = lambda s, t: (s, t - START); ROED = (.94, .22, .16); TA, TB = 23.64 - START, 25.62 - START; FO, IG, K1, K2 = 23.12 - START, 24.89 - START, 26.02 - START, 26.768 - START
L_ = stak(196, dict(ord=[o('SVÆRT', 20.32), o('AT', 20.85), o("FORTÆL'", 20.94)], st=130, til=TA, fra=.1), dict(ord=[o('HVORDAN', 22.52), o('DET', 22.89)], st=130, til=TA, fra=1.6), dict(ord=[o('FØLES', 23.12)], st=250, til=TA, ind='slag', fra=2.3, venter=0)) \
   + stak(196, dict(ord=[o('OM', 23.81), o('JEG', 24.12), o('VIL', 24.29)], st=130, til=TB, fra=TA + .08), dict(ord=[o('GØRE', 24.47), o('DET', 24.74)], st=130, til=TB, fra=TA + .3), dict(ord=[o('IGEN?', 24.89)], st=250, til=TB, ind='slag', fra=TA + .5, venter=0)) \
   + stak(196, dict(ord=[o('HUNDREDE', 26.02)], st=240, til=99, ind='slag', fra=TB + .12, venter=0, f={'HUNDREDE': ROED}), dict(ord=[o('PROCENT', 26.768)], st=240, til=99, ind='slag', fra=TB + .2, venter=0, f={'PROCENT': ROED}))
POV, TITEL, NR = 'POV: når nogen spørger, hvordan du har det', 'Lamin – 100 %', 9
STOF = Mat('Fabric061', 2.6, buk=1.1, rot=8); g = STOF.farve.mean(2, keepdims=True); STOF.farve = (g / g.mean()) ** 1.2 * f32((.020, .046, .038)); STOF.ru = np.clip(STOF.ru, .55, 1)
_s1 = stoej(W, H, 760, 51, 2); FOLD = 210 * (np.abs(((X * .92 + Y * .30 + 190 * _s1) / 520) % 2 - 1) ** 1.6) + 60 * stoej(W, H, 420, 52, 3); FOLD = cv2.GaussianBlur(FOLD.astype(f32), (0, 0), 14)
# mærket: vævet satin, syet fast foroven
LB, LH = 836, 684; LX, LY, LR = 540, 1266, -2.4; Q = 1.25; bw, bh = int(LB * Q), int(LH * Q); lx, ly = gitter(bw, bh); lx, ly = lx / Q, ly / Q
MK = np.clip(-sdf(lx, ly, LB / 2, LH / 2, LB - 4, LH - 4, 5) * Q + .5 - 1.2 * np.maximum(0, stoej(bw, bh, 10, 4) - .6), 0, 1).astype(f32)
TRAAD = (.5 + .5 * np.sin(ly * 2 * math.pi / 4.4 + .5 * np.sin(lx * 2 * math.pi / 11 + 1.7 * np.floor(ly / 4.4)))) * (.75 + .5 * stoej(bw, bh, 5, 9))
SY = 166.                                                                                  # her er sømmen
BUE = -15 * np.exp(-((ly - 0) / 46) ** 2) + 9 * np.exp(-((ly - SY - 24) / 30) ** 2) - 8 * np.exp(-((ly - SY) / 9) ** 2) + 26 * (ly / LH) ** 3 * np.sin(lx / LB * math.pi * 1.15 + .5) + 10 * stoej(bw, bh, 420, 3, 2)
SORT = 0xFF15171C
def _tryk(c):
    c.scale(Q, Q); ord_(c, 'LAMIN', LB / 2, 142, 64, 'archivo-900', SORT, sp=22); ord_(c, 'HVAD ER DU LAVET AF?', LB / 2, 232, 45, 'inter-900', SORT, sp=3.4); ord_(c, 'VENDES OG BRUGES IGEN', LB / 2, 650, 34, 'inter-900', SORT, sp=4.4)
TRY = tegn(bw, bh, _tryk)[1]
def _tegnene():
    """fem vasketegn: vask, blegemiddel, stryg, rens, tørretumbler"""
    U = []
    for i in range(5):
        def f(c, i=i):
            c.scale(Q, Q); c.translate(178 + i * 120, 562); p = mal(SORT, 7); P = skia.Path()
            if i == 0: P.moveTo(-42, -22); P.lineTo(-34, 32); P.lineTo(34, 32); P.lineTo(42, -22); P.moveTo(-40, -12); P.quadTo(-20, -28, 0, -12); P.quadTo(20, 4, 40, -12)
            elif i == 1: P.moveTo(0, -36); P.lineTo(42, 32); P.lineTo(-42, 32); P.close(); P.moveTo(-36, -30); P.lineTo(36, 36); P.moveTo(36, -30); P.lineTo(-36, 36)
            elif i == 2: P.moveTo(-46, 28); P.lineTo(42, 28); P.lineTo(32, -24); P.lineTo(-18, -24); P.moveTo(38, 2); P.lineTo(-20, 2); P.quadTo(-42, 6, -46, 28)
            elif i == 3: P.addCircle(0, 0, 37)
            else: P.addRect(skia.Rect.MakeXYWH(-37, -37, 74, 74)); P.addCircle(0, 0, 27)
            c.drawPath(P, p)
            if i == 0: ord_(c, '30', 0, 24, 30, 'inter-900', SORT)
            if i == 3: ord_(c, 'P', 1, 17, 46, 'inter-900', SORT)
            if i == 4: c.drawCircle(0, 0, 6, mal(SORT))
        U.append(tegn(bw, bh, f)[1])
    return U
TEGN = _tegnene(); TT = [.2, BEAT * 2, BEAT * 4, BEAT * 6, BEAT * 7.9]
# broderiet: 100 % i skrå satinsting
def _hundrede(c): c.scale(Q, Q); ord_(c, '100 %', LB / 2, 476, 246, 'anton', 0xFFFFFFFF, sp=10)
B1 = tegn(bw, bh, _hundrede)[1]; _dt = cv2.distanceTransform((B1 > .5).astype(np.uint8), cv2.DIST_L2, 5) / Q; _st = (lx * .30 + ly) / 6.4 + .16 * stoej(bw, bh, 30, 6); _rl = 1 - np.abs((_st % 1) * 2 - 1); _fz = np.random.default_rng(4).uniform(-1, 1, 4000)[np.floor(_st).astype(int) % 4000].astype(f32)
B1 = np.clip(cv2.remap(B1, ((lx + 2.6 * _fz) * Q - .5).astype(f32), (ly * Q - .5).astype(f32), cv2.INTER_LINEAR) * 1.5 - .25, 0, 1); BH = 15 * np.sqrt(np.clip(_dt / 24, 0, 1)) + 2.9 * np.sqrt(_rl); BCOL = f32((.62, .022, .020)) * (.72 + .4 * _rl[..., None] + .12 * _fz[..., None]); BSK = 60 * np.clip(_fz, 0, 1)
b_x = np.where(B1.max(0) > .5)[0]; X0, X1 = b_x[0] / Q, b_x[-1] / Q; PX = [X0 + (X1 - X0) * q for q in (0, .60, 1.)]
def front(t):
    """hvor langt nålen er nået hen ad mærket"""
    if t < K1: return mix(X0 - 4, mix(X0, X1, .30), blod(d_(t, TB - .1, K1))) if t > TB - .1 else X0 - 40
    return mix(mix(X0, X1, .30), PX[1], ud(d_(t, K1, K1 + .30))) if t < K1 + .36 else mix(PX[1], X1 + 6, blod(d_(t, K1 + .36, K2 + .16)))
_ng = np.exp(-((ly - 262) ** 2) / 9e9)
def maerke(t):
    try_ = TRY.copy()
    for a, s in zip(TEGN, TT): try_ = np.maximum(try_, a * d_(t, s - .02, s + .05))
    h = BUE + 1.5 * TRAAD - 1.1 * try_; F = f32((.80, .765, .68)) * (.80 + .22 * TRAAD[..., None]); F = F * (1 - .93 * try_[..., None] * (.80 + .2 * TRAAD[..., None])); fx = front(t); vis = np.clip((fx - lx + 9 * _fz) / 4, 0, 1) * B1; huller = 0
    sm = np.zeros((bh, bw), f32); k = int((lx.shape[1]));                                     # sømmen: hvide sting tværs over
    q = np.clip(1 - np.abs(ly - SY) / 4.2, 0, 1) * (np.abs(((lx + 7) % 26) - 13) < 9.5); h = h + 7 * np.sqrt(q); F = F * (1 - q[..., None] * .9) + q[..., None] * .9 * f32((.10, .16, .13))
    h = h * (1 - 0 * vis) + BH * vis; F = F * (1 - vis[..., None]) + BCOL * vis[..., None]; F = F * (1 - .35 * np.clip(bloed(vis, 7) - vis, 0, 1))[..., None]; M = Form(h.astype(f32), F, np.where(vis > .5, .34, .60), 1.); return M, fx
# nålen
def _naal():
    b, h = 560, 30; y, x = np.mgrid[0:h, 0:b].astype(f32); r = np.where(x < 150, .8 + 5.6 * (x / 150) ** .8, np.where(x < 470, 6.4, 6.4 + 2.2 * np.sin(np.clip((x - 470) / 86, 0, 1) * math.pi))); v = (y - h / 2) / r; a = np.clip((1 - np.abs(v)) * r + .3, 0, 1) * np.clip(556 - x, 0, 1); oe = (np.abs(v) < .36) * (x > 486) * (x < 536); g = .12 + .4 * np.sqrt(np.clip(1 - v * v, 0, 1)) + 2.4 * np.exp(-((v + .35) / .16) ** 2) + .4 * np.exp(-((v - .6) / .15) ** 2); return (g[..., None] * f32((.86, .93, 1.))).astype(f32), (a * (1 - oe)).astype(f32)
NA, NAa = _naal()
def bag(rute): return None
def billede(t, V, ren=False):
    zoom = mix(1.10, 1.0, blod(d_(t, 0, 2.6))) + .10 * blod(d_(t, TB - .1, K1)) - .05 * blod(d_(t, K1 + .3, K2 + .2)) + .012 * slag(t, [i * BEAT for i in range(17)], 8)
    e = t - FO; w = 0
    if -.05 < e < 2.4: d = np.hypot(X - 540, (Y - 1230) * .8); w = 30 * math.exp(-1.9 * max(0, e)) * np.sin(np.clip((d - 980 * e) / 120, -8, 8)) * np.exp(-((d - 980 * e) / 330) ** 2) * d_(e, -.05, .05)
    fl = FOLD * (1 + .06 * math.sin(t * .8)) + w; n0 = nor(fl, 1.); M = Mat.__new__(Mat); n = STOF.n.copy(); n[..., :2] += n0[..., :2] / n0[..., 2:]; M.n = n / np.linalg.norm(n, axis=2, keepdims=True); M.farve, M.ru, M.ao = STOF.farve, STOF.ru, STOF.ao
    lx_ = 120 + 60 * math.sin(t * .6); A = [Lampe(lx_, 420, 640, (1., .84, .62), 1.75, 780), Lampe(1180, 1840, 900, (.45, .75, .90), .55, 1000)]; L = flade(M, A, rum=(.05, .07, .065), blank=.35)
    K, fx = maerke(t); mw = cv2.remap(np.broadcast_to(f32(w), (H, W)).copy(), (LX + (lx - LB / 2)).astype(f32), (LY + (ly - LH / 2)).astype(f32), cv2.INTER_LINEAR) if np.ndim(w) else 0
    if np.ndim(mw): q = nor(mw * Q * .8); K.n[..., :2] += q[..., :2] / q[..., 2:]; K.n /= np.linalg.norm(K.n, axis=2, keepdims=True)
    r = math.radians(LR); GX = LX + math.cos(r) * (lx - LB / 2) - math.sin(r) * (ly - LH / 2); GY = LY + math.sin(r) * (lx - LB / 2) + math.cos(r) * (ly - LH / 2); C = flade(K, [Lampe(lx_, 420, 640, (1., .87, .69), 1.12, 900), Lampe(1180, 1840, 900, (.5, .75, .9), .26, 1000)], rum=(.10, .105, .10), blank=.42, xy=(GX.astype(f32), GY.astype(f32)))
    q, a = flyt(C, MK, sted(LX, LY, bw, bh, 1 / Q, LR)); L *= (skygge_af(a, 9, 14, 7, .55) * skygge_af(a, 22, 40, 26, .52))[..., None]; L = over(L, q, a)
    if t > TB - .25:                                                        # nålen dykker op og ned, og tråden følger med
        f = d_(t, TB - .25, TB + .02); ny = 382 + 98 * math.sin(t * 27.); px, py = LX + (fx - LB / 2) * math.cos(r) - (ny - LH / 2) * math.sin(r), LY + (fx - LB / 2) * math.sin(r) + (ny - LH / 2) * math.cos(r); ryk = 60 * (1 - f) ** 2 * 6 + 46 * max(0, math.sin(t * 27. + 1.2)); slut = blod(d_(t, K2 + .18, K2 + .45)); ryk += 900 * slut; an = -34; ca, sa = math.cos(math.radians(an)), math.sin(math.radians(an)); tx, ty = px + ryk * ca, py + ryk * sa
        ex, ey = tx + 510 * ca, ty + 510 * sa
        def traad(c, ox=0, oy=0, farve=0xFFFFFFFF, st=6.5): P = skia.Path(); P.moveTo(px + ox * .2, py + oy * .2); P.cubicTo(px + 60 + ox, py + 330 + oy, ex + 160 + ox, ey + 420 + oy, ex + ox, ey + oy); c.drawPath(P, mal(farve, st))
        if slut < .98:
            sk = tegn(W, H, lambda c: traad(c, 22, 30, st=8))[1]; q, a = flyt(NA, NAa, sted(tx + 280 * ca, ty + 280 * sa, 560, 30, 1., an)); L *= (1 - .55 * bloed(sk, 6))[..., None] * skygge_af(a, 26, 36, 8, .55)[..., None]; k = tegn(W, H, traad)[1]; k2 = tegn(W, H, lambda c: traad(c, -1.4, -1.6, st=2.2))[1]; L = L * (1 - k[..., None]) + k[..., None] * f32((.52, .02, .018)) + k2[..., None] * f32((.55, .16, .12)) * .8; L = over(L, q, a)
    L = kam(L, zoom, 540, 1200, rot=.5 * math.sin(t * .7)); I = fremkald(L, t, eks=1.12, gloed=.10, graense=.85, vig=.85, tone=((.0, .010, .010), (.014, .003, -.018)))
    if ren: return I
    I = skrift(I, L_, t); vandmaerke(I); maerkat(I, POV, t, 3.0, y=1650); return nummer(I, NR, TITEL, t)
