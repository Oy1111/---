# Læses ind af film.py. Ren Anton i øverste tredjedel. Ét ord i skuddets røde farve
RE = (1., .165, .13); TY = 226
def _r(l, a, b, st, til, roed=(), slag_=False, fra=None, **kw):
    o = [(ORD['ord'][LI[l] + i][0].upper(), ot(l, i)) for i in range(a, b + 1)]; o[-1] = (o[-1][0].rstrip(','), o[-1][1]); f = {o[i - a][0]: RE for i in roed}; return dict(ord=o, st=st, til=til, f=f, ind='slag' if slag_ else 'ton', fra=fra if fra is not None else o[0][1] - .12, venter=kw.pop('venter', .12), luft=26 + (.085 * min(st, 230) + (24 if st > 300 else 0) if any('Å' in w[0] for w in o) else 0), **kw)
def blok(l, til, *rk, y=TY, **kw):
    """rk = (fra ord, til ord, størrelse, røde ord)"""
    fra = ot(l, rk[0][0]) - .02; y += 46 if any('Å' in ORD['ord'][LI[l] + i][0].upper() for i in range(rk[0][0], rk[0][1] + 1)) else 0; return stak(y, *[_r(l, a, b, st, til, g, st > 150, fra=fra, venter=.22, **kw) for a, b, st, *g_ in rk for g in (g_[0] if g_ else (),)])
E_ = lambda l, i=0, d=.09: ot(l, i) - max(d, .09)
def omkvaed(l):
    return (blok(l, E_(l, 2), (0, 0, 250), (1, 1, 250, (1,)), y=214), blok(l, E_(l + 1, 0, .28), (2, 4, 104), (5, 5, 206), (6, 6, 206, (6,)), y=198), blok(l + 1, E_(l + 2, 0, .22), (0, 3, 104), (4, 5, 262, (5,))),
     blok(l + 2, E_(l + 3, 0, .25), (0, 2, 240, (2,)), (3, 5, 240, (5,)), y=214), blok(l + 3, E_(l + 3, 2), (0, 0, 250), (1, 1, 250, (1,)), y=214), blok(l + 3, E_(l + 4, 0, .2), (2, 2, 214), (3, 3, 88), (4, 4, 214, (4,)), y=196),
     blok(l + 4, E_(l + 5, 0, .2), (0, 1, 176), (2, 2, 92), (3, 3, 250, (3,)), y=196), blok(l + 5, E_(l + 6, 0, .12), (0, 1, 112), (2, 2, 214), (3, 5, 170, (5,)), y=196))
LINJER = sum((*omkvaed(0), *omkvaed(6),
 blok(12, E_(12, 4), (0, 2, 128), (3, 3, 290, (3,))), blok(12, E_(13, 0, .12), (4, 7, 128), (8, 8, 330, (8,)), y=206), blok(13, E_(14, 0, .06), (0, 1, 176), (2, 6, 112), (7, 7, 290, (7,)), y=206),
 blok(14, E_(14, 3), (0, 1, 142), (2, 2, 290)), blok(14, E_(15, 0, .06), (3, 4, 128), (5, 5, 330, (5,))), blok(15, E_(16, 0, .03), (0, 2, 176), (3, 4, 112), (5, 5, 290, (5,)), y=200),
 blok(16, E_(17, 0, .16), (0, 2, 92), (3, 3, 158), (4, 4, 158), (5, 5, 190, (5,)), y=196), blok(17, E_(18, 0, .3), (0, 2, 176), (3, 4, 92), (5, 5, 300, (5,)), y=212),
 blok(18, E_(19, 0, .06), (0, 2, 176), (3, 4, 112), (5, 5, 280, (5,)), y=200), blok(19, E_(20, 0, .3), (0, 1, 142), (2, 3, 92), (4, 4, 270, (4,)), y=196),
 blok(20, E_(21, 0, .2), (0, 0, 128), (1, 1, 230), (2, 2, 200, (2,)), y=196), blok(21, E_(22, 0, .1), (0, 2, 190), (3, 3, 112), (4, 4, 280, (4,)), y=214),
 blok(22, E_(23, 0, .15), (0, 3, 118), (4, 4, 200), (5, 5, 220, (5,)), y=196), blok(23, E_(24, 0, .1), (0, 2, 160), (3, 4, 104), (5, 6, 214, (5,)), y=200),
 blok(24, E_(25, 0, .15), (0, 2, 160, (2,)), (3, 4, 100), (5, 5, 214), y=200), blok(25, E_(25, 3), (0, 1, 142), (2, 2, 330), y=214), blok(25, E_(26, 0, .06), (3, 4, 330, (3,)), y=250),
 blok(26, E_(27), (0, 2, 180), (3, 5, 190, (5,)), y=214), blok(27, T - .10, (0, 0, 220, (0,)), (1, 2, 118), (3, 3, 220), y=190)), [])
@C1
def _tl(n):
    S = skia.Surface(420, 60); c = S.getCanvas(); c.clear(0); f, g = skia.Font(_tf('dseg7'), 34), skia.Font(_tf('inter-600'), 25); a, b = f'{n:02d}', '/32'; w0, w1, w2 = g.measureText('SKUD') + 14, f.measureText(a), f.measureText('32') ; x = (420 - w0 - w1 - 24 - w2) / 2; p = P_(0xFFF2ECE0); c.drawString('SKUD', x, 41, g, p); c.drawString(a, x + w0, 45, f, P_(0xFFFF3328)); c.drawString('/', x + w0 + w1 + 7, 43, g, p); c.drawString('32', x + w0 + w1 + 24, 45, f, p); q = _rgba(S); return q[..., :3], q[..., 3]
def taeller(I, t):
    n = 1 + int(((t - .024 + .03) % T) / TAKT) % 32; d = (t - .024 + .03) % TAKT; C, a = _tl(n); s = 1 + .16 * math.exp(-10 * d); M_ = f32([[s, 0, 210 - 210 * s], [0, s, 30 - 30 * s]]); C, a = cv2.warpAffine(C, M_, (420, 60)), cv2.warpAffine(a, M_, (420, 60)); U = I[136:196, 330:750]; k = a[..., None] * .92; U[:] = U * (1 - k * (a[..., None] > 0)) + C * .92; U += bloed(C, 7) * .35 * (1 + math.exp(-6 * d)); return np.clip(I, 0, 1, out=I)
def marker(I, t):
    """markeringen, når kassen bliver kopieret: stiplet ramme, der løber"""
    c = ot(0, 5); v = A_K(t); k = Kam(*v[:4]); x0, y0, q = k.p(-.56, 0, 0); x1, y1, _ = k.p(.56, .46, 0); y0 += .05 * q; u = ud((t - c + .42) / .26); S = skia.Surface(W, H); cv = S.getCanvas(); cv.clear(0); p = P_(0xFFFFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=4); p.setPathEffect(skia.DashPathEffect.Make([18, 12], -t * 90)); R_ = skia.Rect.MakeLTRB(x0, y0 + (y1 - y0) * u, x0 + (x1 - x0) * u, y0); cv.drawRect(R_, p); pf_ = P_(int(0x22 + 0x40 * math.exp(-9 * max(0, t - c)) * (t > c)) << 24 | 0xFFFFFF); cv.drawRect(R_, pf_)
    q_ = _rgba(S); a = q_[..., 3:] * (1 - d_(t, ot(0, 6), ot(0, 6) + .1)); return I * (1 - a) + a * np.clip(q_[..., :3] / np.maximum(q_[..., 3:], 1e-3), 0, 1)
