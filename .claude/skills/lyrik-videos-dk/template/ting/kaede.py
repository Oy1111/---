"""Guldkæde og ur (T4): kæden falder om halsen på 0,1 s, svajer og glimter. Uret viser det klokkeslæt, sangen siger, og kan synke i vand.

    kaede.tegn(c, (330, 700), (750, 700), 420, t, t0, b=54, vedhaeng='ØL')     hænger mellem to punkter. vedhaeng = tekst, en form (skia.Path, 100 enheder) eller None
    kaede.tegn(..., mat='krom', sten=True)                                     sølv med sten, der blinker
    kaede.ur(c, 540, 900, 520, 23, 45, sek, mat='guld')                        klokken 23.45. navn = teksten på skiven"""
from materialer import *
@functools.lru_cache(8)
def _led(mat, sten):
    """ét led i panserkæden: en tyk, skrå oval med hul"""
    p = skia.Op(sti((-96, 10), (-96, -40, -58, -62, -14, -60), (40, -58, 96, -46, 96, -10), (96, 40, 58, 62, 14, 60), (-40, 58, -96, 46, -96, 10)), sti((-40, 6), (-38, -8, -20, -11, -4, -10), (18, -9, 40, -10, 40, -6), (38, 8, 20, 11, 4, 10), (-18, 9, -40, 10, -40, 6)), skia.PathOp.kDifference_PathOp); M = skia.Matrix(); M.setTranslate(150, 110); p.transform(M); im = lav([Del(p, '#e8b64c' if mat == 'guld' else '#d5dde4', 17)], mat, 300, 220, skygge=False); return im
def _kurve(p0, p1, h, dx=0., N=240):
    """hængende kæde: rund bue mellem to punkter, h pixels ned. dx = bunden svajer"""
    u = np.linspace(0, 1, N); mx = (p0[0] + p1[0]) / 2 + dx; my = (p0[1] + p1[1]) / 2 + h; w = 1 - (2 * u - 1) ** 2; rund_ = np.sqrt(np.clip(w, 0, 1)); f = .45 * w + .55 * rund_; x = p0[0] * (1 - u) + p1[0] * u + dx * w; y = p0[1] * (1 - u) + p1[1] * u + h * f; return x, y
def _vedh(v, mat, px=500):
    if isinstance(v, str): p = tekststi(v, 0, 0, 'blok', 100)
    else: p = skia.Path(v)
    b = p.getBounds(); s = px * .78 / max(b.width(), b.height()); M = skia.Matrix(); M.setTranslate(-b.centerX(), -b.centerY()); M.postScale(s, s); M.postTranslate(px / 2, px / 2); q = skia.Path(); p.transform(M, q); bag = skia.Path(); pn = skia.Paint(); pn.setStyle(skia.Paint.kStroke_Style); pn.setStrokeWidth(px * .045); pn.setStrokeJoin(skia.Paint.kRound_Join); st = skia.Path(); 
    try: pn.getFillPath(q, st)
    except AttributeError: st = skia.PathUtils.FillPathWithPaint(q, pn) if hasattr(skia, 'PathUtils') else q
    bag = skia.Op(q, st, skia.PathOp.kUnion_PathOp) or q; return lav([Del(bag, '#b98425' if mat == 'guld' else '#8e979f', 14), Del(q, '#ffd878' if mat == 'guld' else '#eef3f7', 10)], mat, px, px, skygge=False)
_VED = {}
def tegn(c, p0, p1, haeng, t=0., t0=-9., b=52, mat='guld', sten=False, vedhaeng=None, vb=230, bag=False, skygge=True):
    """b = leddenes bredde i pixels. bag=True tegner også stykket bag nakken"""
    dt = t - t0
    if dt < -.10: return
    k = ind(kl((dt + .10) / .10)); hop = .22 * math.exp(-7 * max(0, dt)) * math.cos(26 * dt) * (dt > 0); h = haeng * (k + hop * .55) - (1 - k) * 500; dx = haeng * .10 * math.exp(-1.7 * max(0, dt)) * math.sin(6.2 * dt) * (dt > 0) + 4 * math.sin(t * 2.1); x, y = _kurve((p0[0], p0[1] - (1 - k) * 700), (p1[0], p1[1] - (1 - k) * 700), h, dx); L = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))]); n = max(3, int(L[-1] / (b * .43))); im = _led(mat, sten); s = b / 192
    P_ = [(float(np.interp(q, L, x)), float(np.interp(q, L, y))) for q in np.linspace(0, L[-1], n)]; V = [math.degrees(math.atan2(P_[min(n - 1, i + 1)][1] - P_[max(0, i - 1)][1], P_[min(n - 1, i + 1)][0] - P_[max(0, i - 1)][0])) for i in range(n)]
    if skygge: q = skia.Path(); [(q.moveTo if i == 0 else q.lineTo)(a + 8, d + 16) for i, (a, d) in enumerate(P_)]; c.drawPath(q, P((0, 0, 0), .5, streg=b * .62, slor=9))
    for i in range(n): c.save(); c.translate(*P_[i]); c.rotate(V[i] - 38); c.scale(s, s); c.drawImage(im, -150, -110, LIN); c.restore()
    if sten:                                                                                            # små sten, der blinker hver for sig
        r = R_(9)
        for i in range(n):
            for j in range(7): a = r.uniform(0, 6.28); q = r.uniform(.24, .36) * b; bl = max(0., math.sin(t * r.uniform(7, 19) + r.uniform(0, 6.28))) ** 6; X, Y = P_[i][0] + q * math.cos(a), P_[i][1] + q * math.sin(a) * .62; c.drawCircle(X, Y, b * .052, P((.80, .90, 1.), .9)); c.drawCircle(X, Y, b * .03, P((1, 1, 1), .4 + .6 * bl)); bl > .8 and glimt(c, X, Y, b * .42 * bl, bl, 20)
    m = n // 2
    if vedhaeng is not None:
        K = (vedhaeng if isinstance(vedhaeng, str) else id(vedhaeng), mat)
        if K not in _VED: q = (tekststi(vedhaeng, 0, 0, 'blok', 100) if isinstance(vedhaeng, str) else vedhaeng).getBounds(); _VED[K] = (_vedh(vedhaeng, mat), vedhaeng, min(1., q.height() / max(q.width(), q.height()) * .78 + .05))
        v = _VED[K][0]; rot = -dx * .16; X, Y = P_[m]; c.save(); c.translate(X, Y); c.rotate(rot); c.drawCircle(0, b * .42, b * .30, P('#c98a22' if mat == 'guld' else '#aab4bc', streg=b * .13)); laeg(c, v, 0, b * .62 + vb * .5 * _VED[K][2], vb, skygge=(10, 18, 14, .5)); c.restore()
    u = (t * .55) % 1.; i = int(u * (n - 1)); glimt(c, P_[i][0], P_[i][1] - b * .14, b * .95 * math.sin(math.pi * u), .95)
    if vedhaeng is not None: f = max(0., math.sin(t * 3.1)) ** 12; glimt(c, P_[m][0] + vb * .22, P_[m][1] + b * .55 + vb * .26, vb * .30 * f, f)
    return P_[m]
@functools.lru_cache(8)
def _ur(mat, skive, navn, px=1000):
    g = '#e8b64c' if mat == 'guld' else '#dbe3ea'; g2 = '#b98425' if mat == 'guld' else '#a9b4bd'; D = []; A = lambda q, f, h=10: D.append(Del(q, f, h, '', 0))
    for i in range(9):                                                                                  # lænken op og ned
        for sg in (-1, 1): y = 500 + sg * (352 + i * 58); w = 250 - i * 6; A(rund(500 - w / 2, y - 25, w, 50, 9), g, 12); A(rund(500 - w * .24, y - 24, w * .48, 48, 9), g2, 12)
    A(rund(802, 462, 62, 76, 12), g, 12); 
    for sx in (-1, 1):
        for sy in (-1, 1): A(sti((500 + sx * 118, 500 + sy * 262), (500 + sx * 232, 500 + sy * 222), (500 + sx * 206, 500 + sy * 372), (500 + sx * 196, 500 + sy * 392, 500 + sx * 150, 500 + sy * 392, 500 + sx * 140, 500 + sy * 372)), g, 14)
    A(cirkel(500, 500, 334), g, 26); im = lav(D, mat, px, px); S = skia.Surface(px, px); c = S.getCanvas(); c.clear(0); c.drawImage(im, 0, 0); f = rgb(skive)
    if mat == 'guld': c.drawCircle(500, 500, 300, P((.10, .09, .08)))
    else: c.drawCircle(500, 500, 300, P('#10151b'))
    for i in range(60): v = math.radians(i * 6 - 90); r0 = 268 if i % 5 else 256; c.drawLine(500 + r0 * math.cos(v), 500 + r0 * math.sin(v), 500 + 288 * math.cos(v), 500 + 288 * math.sin(v), P(g, streg=3 if i % 5 else 8))
    c.drawCircle(500, 500, 244, rundt((430, 400), 330, [np.clip(f * 1.5 + .08, 0, 1), f, f * .45])); r = [(500 + 244 * math.cos(a), 500 + 244 * math.sin(a)) for a in np.linspace(0, 6.28, 90)]
    for a in np.linspace(0, 360, 180, endpoint=False): v = math.radians(a); c.drawLine(500, 500, 500 + 242 * math.cos(v), 500 + 242 * math.sin(v), P((1, 1, 1), .035 + .03 * math.sin(a * .14), streg=3))
    for i in range(12):
        v = i * 30; c.save(); c.translate(500, 500); c.rotate(v)
        if i == 0: c.drawPath(sti((-26, -222), (26, -222), (0, -172)), P(g))
        elif i % 3 == 0: c.drawRoundRect(rekt(-13, -224, 26, 54), 5, 5, P(g)); c.drawRoundRect(rekt(-7, -218, 14, 42), 4, 4, P('#f7fbf2'))
        else: c.drawCircle(0, -200, 17, P(g)); c.drawCircle(0, -200, 11, P('#f7fbf2'))
        c.restore()
    if navn: tekst(c, navn, 500, 410, 'serif', pas(navn, 'serif', 190, 46), P(g))
    return S.makeImageSnapshot()
def ur(c, x, y, b, time_, minut, sek=0., mat='guld', skive='#0f3d2e', navn='', rot=0., skygge=True):
    """b = hele billedets bredde (skiven er ca. 2/3). Viserne kan løbe: giv minut som kommatal"""
    im = _ur(mat, skive, navn); s = b / 1000; g = '#f3cf76' if mat == 'guld' else '#eef3f7'; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawImage(im, -500, -500, LIN)
    for v, l, br in ((time_ % 12 * 30 + minut * .5, 122, 20), (minut * 6, 196, 14)): c.save(); c.translate(5, 9); c.rotate(v); c.drawRoundRect(rekt(-br / 2, -l, br, l + 28), br / 2, br / 2, P((0, 0, 0), .45, slor=5)); c.restore(); c.save(); c.rotate(v); c.drawRoundRect(rekt(-br / 2, -l, br, l + 28), br / 2, br / 2, P(g)); c.drawRoundRect(rekt(-br / 4, -l + 12, br / 2, l * .62), br / 4, br / 4, P('#f7fbf2')); c.restore()
    c.save(); c.rotate(sek * 6); c.drawRect(rekt(-2.5, -214, 5, 262), P('#d8262e')); c.restore(); c.drawCircle(0, 0, 15, P(g)); c.drawCircle(0, 0, 7, P('#d8262e'))
    c.save(); q = skia.Path(); q.addCircle(0, 0, 250); c.clipPath(q, doAntiAlias=True); c.drawPath(sti((-250, -60), (-120, -260), (30, -260), (-210, 130)), P((1, 1, 1), .10)); c.restore(); c.restore()
