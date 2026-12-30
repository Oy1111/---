"""de rigtige ting, der lander på papiret. Hver er et skia-billede i 1,5 px pr. planpx (R): navn -> billede"""
from motor import *
import maerker, seddel
R = 1.5
def lav(w, h, f):
    S = skia.Surface(int(w * R), int(h * R)); c = S.getCanvas(); c.clear(0); c.scale(R, R); f(c); return S.makeImageSnapshot().withDefaultMipmaps()
def rr(c, x0, y0, x1, y1, r, p): c.drawRoundRect(skia.Rect(x0, y0, x1, y1), r, r, p)
def glans(c, w, h, r=0, a=.16, x=.3):
    c.save()
    if r: c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(0, 0, w, h), r, r), True)
    c.drawRect(skia.Rect(0, 0, w, h), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (w, h * .8)], [skia.Color4f(1, 1, 1, 0).toColor(), skia.Color4f(1, 1, 1, a).toColor(), skia.Color4f(1, 1, 1, 0).toColor()], [x - .16, x, x + .22]))); c.restore()
def tk(c, s, x, y, f, st, p, midt=False, sp=0.):
    F = fnt(f, st)
    if midt: x -= (F.measureText(s) + sp * (len(s) - 1)) / 2
    if sp:
        for ch in s: c.drawString(ch, x, y, F, p); x += F.measureText(ch) + sp
    else: c.drawString(s, x, y, F, p)
def korn(c, w, h, a=.05, seed=1):
    q = np.random.default_rng(seed).integers(0, 255, (int(h), int(w)), dtype=np.uint8); im = np.zeros((*q.shape, 4), np.uint8); im[..., :3] = q[..., None]; im[..., 3] = 255; p = skia.Paint(BlendMode=skia.BlendMode.kSoftLight, Alphaf=a * 4); c.save(); c.clipRect(skia.Rect(0, 0, w, h)); c.drawImage(til_skia(im), 0, 0, LIN, p); c.restore()
@functools.lru_cache(None)
def noeglekort():
    w, h = 640, 404
    def f(c):
        rr(c, 0, 0, w, h, 26, pnt((.90, .90, .87))); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(0, 0, w, h), 26, 26), True); c.drawRect(skia.Rect(0, h - 104, w, h), pnt((.005, .16, .055))); c.restore()
        maerker.logo(c, 'holiday-inn', 322, 158, 300, skygge=None); tk(c, 'VÆRELSE 114', 40, h - 38, 'barlow', 46, pnt((.9, .9, .87))); p = pnt((.9, .9, .87), style=skia.Paint.kStroke_Style, strokeWidth=7, strokeCap=skia.Paint.kRound_Cap, strokeJoin=skia.Paint.kRound_Join); q = skia.Path(); [(q.moveTo if m else q.lineTo)(x, y) for m, x, y in ((1, 500, h - 52), (0, 590, h - 52), (1, 562, h - 78), (0, 590, h - 52), (0, 562, h - 26))]; c.drawPath(q, p); glans(c, w, h, 26, .3, .42)
    return lav(w, h, f)
@functools.lru_cache(None)
def doerhaenger():
    w, h = 300, 640
    def f(c):
        q = skia.Path(); q.addRoundRect(skia.Rect(0, 0, w, h), 30, 30); q.addCircle(150, 122, 74); q.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(q, pnt(ROED)); r = pnt((.92, .85, .72)); q = skia.Path(); q.moveTo(0, 190); q.lineTo(88, 158); q.lineTo(94, 168); q.lineTo(4, 206); q.close(); c.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kClear))
        tk(c, 'FORSTYR', 150, 330, 'anton', 74, r, True); tk(c, 'IKKE', 150, 428, 'anton', 98, r, True); tk(c, 'DO NOT DISTURB', 150, 476, 'barlow', 34, r, True); m = skia.Path(); m.addCircle(150, 556, 38); u = skia.Path(); u.addCircle(168, 544, 34); c.drawPath(skia.Op(m, u, skia.PathOp.kDifference_PathOp), r); korn(c, w, h, .04)
    return lav(w, h, f)
@functools.lru_cache(None)
def boarding():
    w, h = 840, 344
    def f(c):
        q = skia.Path(); q.addRoundRect(skia.Rect(0, 0, w, h), 18, 18); [q.addCircle(610, y, 11) for y in (0, h)]; q.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(q, pnt((.90, .88, .83))); c.save(); c.clipPath(q, True); c.drawRect(skia.Rect(0, 0, w, 74), pnt((.66, .015, .02))); c.restore(); maerker.logo(c, 'norwegian', 118, 37, 150, farve='#ffffff', skygge=None); hv = pnt((.95, .93, .9)); tk(c, 'BOARDING PASS', 380, 50, 'barlow', 34, hv); tk(c, 'RAK', 640, 52, 'barlow', 38, hv)
        s = pnt(BLAEK); g = pnt((.20, .19, .18)); tk(c, 'CPH', 36, 196, 'anton', 104, s); tk(c, 'RAK', 398, 196, 'anton', 104, s); c.save(); c.translate(306, 158); c.scale(1.9, 1.9); fly_(c, pnt(ROED)); c.restore(); tk(c, 'København', 40, 230, 'inter', 22, g); tk(c, 'Marrakech', 402, 230, 'inter', 22, g)
        for x, a, b in ((40, 'NAVN', 'D1MA'), (222, 'GATE', 'C 37'), (352, 'SÆDE', '7A'), (468, 'KL.', '05.15')): tk(c, a, x, 274, 'inter', 17, g); tk(c, b, x, 314, 'barlow', 38, s)
        c.drawLine(610, 16, 610, h - 16, pnt((.35, .33, .3), strokeWidth=2.4, style=skia.Paint.kStroke_Style, PathEffect=skia.DashPathEffect.Make([9, 8], 0))); r = np.random.default_rng(4); x = 642
        while x < 806: b = float(r.choice((2, 3, 5, 7))); c.drawRect(skia.Rect(x, 104, x + b, 252), s); x += b + float(r.choice((2, 3, 4)))
        tk(c, 'D1MA  7A', 642, 300, 'barlow', 36, s); korn(c, w, h, .03)
    return lav(w, h, f)
def fly_(c, p):
    """et lille fly mod højre"""
    q = skia.Path(); q.moveTo(28, 0); q.cubicTo(24, -4, 14, -4, 8, -4); q.lineTo(-6, -24); q.lineTo(-12, -24); q.lineTo(-5, -4); q.lineTo(-18, -4); q.lineTo(-24, -11); q.lineTo(-29, -11); q.lineTo(-25, 0); q.lineTo(-29, 11); q.lineTo(-24, 11); q.lineTo(-18, 4); q.lineTo(-5, 4); q.lineTo(-12, 24); q.lineTo(-6, 24); q.lineTo(8, 4); q.cubicTo(14, 4, 24, 4, 28, 0); q.close(); c.drawPath(q, p)
@functools.lru_cache(None)
def tomford():
    w, h = 700, 330
    def f(c):
        rr(c, 0, 0, w, h, 10, pnt((.012, .011, .011))); r = np.random.default_rng(3)
        for i in range(0, h, 3): c.drawLine(0, i + .5, w, i + .5, pnt((.06, .055, .05), .55, strokeWidth=1.1))          # vævet bånd
        maerker.logo(c, 'tom-ford', w / 2, h / 2 - 4, 520, farve='#e9e2d2', skygge=None)
        for x in (16, w - 16):
            for y in range(10, h - 6, 17): c.drawLine(x - 9, y, x + 9, y + 8, pnt((.55, .5, .42), strokeWidth=3.2, strokeCap=skia.Paint.kRound_Cap))
        glans(c, w, h, 10, .10, .35); korn(c, w, h, .05)
    return lav(w, h, f)
@functools.lru_cache(None)
def skat():
    w, h = 820, 440
    def f(c):
        rr(c, 0, 0, w, h, 6, pnt((.80, .84, .88))); c.drawPath(_flap(w), pnt((.72, .76, .80))); c.drawPath(_flap(w), pnt((.34, .34, .32), .8, style=skia.Paint.kStroke_Style, strokeWidth=2)); maerker.logo(c, 'skat', 660, 276, 170, skygge=None); tk(c, 'SKAT', 660, 398, 'inter9', 48, pnt((.006, .009, .075)), True); rr(c, 60, 216, 470, 392, 12, pnt((.93, .92, .86))); rr(c, 60, 216, 470, 392, 12, pnt((.45, .45, .43), .8, style=skia.Paint.kStroke_Style, strokeWidth=2.4)); s = pnt(BLAEK)
        for i, q in enumerate(('D1MA', 'c/o Hotel, vær. 114', '2300 København S')): tk(c, q, 88, 268 + i * 42, 'skriv', 32, s)
        glans(c, 470, 392, 0, .0); korn(c, w, h, .035)
    return lav(w, h, f)
def _flap(w): q = skia.Path(); q.moveTo(0, 0); q.lineTo(w / 2, 190); q.lineTo(w, 0); q.close(); return q
@functools.lru_cache(None)
def visitkort():
    w, h = 560, 330
    def f(c): rr(c, 0, 0, w, h, 6, pnt((.90, .88, .82))); tk(c, 'D1MA', 44, 128, 'anton', 104, pnt(BLAEK)); tk(c, 'BUSINESS', 46, 180, 'barlow', 40, pnt(ROED)); tk(c, 'Kontor: ukendt ø', 46, 268, 'skriv', 28, pnt((.2, .19, .18))); tk(c, 'Tlf.: I know', 46, 302, 'skriv', 28, pnt((.2, .19, .18))); korn(c, w, h, .04)
    return lav(w, h, f)
def _foto(fil, x0, y0, x1, y1, op=2., tone=None, gamma=1., pletter=()):
    I = cv2.imread(fil)[y0:y1, x0:x1]; I = cv2.resize(I, None, fx=op, fy=op, interpolation=cv2.INTER_CUBIC); J = I.astype(f32) / 255
    if tone: g = J @ f32((.114, .587, .299)); a, b = np.percentile(g, (1, 99.3)); g = np.clip((g - a) / (b - a), 0, 1) ** gamma; g += np.random.default_rng(1).standard_normal(g.shape).astype(f32) * .018; J = np.clip(g[..., None] * f32(tone[1])[::-1] + (1 - g[..., None]) * f32(tone[0])[::-1], 0, 1)
    return (J * 255).astype(np.uint8)
def print_(I, w, tekst_=None, bund=64, tape=False):
    """et rigtigt fotoprint med hvid kant"""
    h = w * I.shape[0] / I.shape[1]; k = 20; im = til_skia(cv2.cvtColor(I, cv2.COLOR_BGR2RGBA)).withDefaultMipmaps(); Wp, Hp = w + 2 * k, h + k + bund
    def f(c):
        c.drawRect(skia.Rect(0, 0, Wp, Hp), pnt((.88, .85, .78))); c.drawImageRect(im, skia.Rect(k, k, k + w, k + h), LIN); c.drawRect(skia.Rect(k, k, k + w, k + h), pnt((0, 0, 0), .35, style=skia.Paint.kStroke_Style, strokeWidth=1.5))
        if tekst_: tk(c, tekst_, k + 6, k + h + bund * .68, 'skriv', 30, pnt(BLAEK, .9))
        glans(c, Wp, Hp, 0, .20, .38)
    return lav(Wp, Hp, f)
SH = ((.05, .045, .05), (.96, .91, .82))
@functools.lru_cache(None)
def foto_tys(): return print_(_foto(os.path.join(ROD, '..', 'foto', 'yt', 'iknow_0.jpg'), 575, 0, 880, 292, 2.6, SH, .82), 470, 'BILAG A: "Shh"')
@functools.lru_cache(None)
def foto_live(): return print_(_foto(os.path.join(ROD, '..', 'foto', 'yt', 'kenti_2.jpg'), 60, 58, 1000, 640, 1.5, SH, .62), 820, 'BILAG C: headline')
@functools.lru_cache(None)
def foto_roser(): return print_(_foto(os.path.join(ROD, '..', 'foto', 'rå', 'p5331263.jpg'), 400, 1010, 1420, 2060, .8), 560, 'BILAG F: roser, 24 stk.')
@functools.lru_cache(None)
def kys():
    """et rigtigt læbestiftkys, trukket ud af et foto"""
    I = cv2.imread(os.path.join(ROD, '..', 'foto', 'rå', 'kys_udsnit.png')).astype(f32) / 255; I = np.vstack([I[60:537], I[570:850]]); g = I[..., 2] - .5 * (I[..., 0] + I[..., 1]); a = np.clip((g - .05) / .36, 0, 1) ** .72; h, w = a.shape
    y, x = np.mgrid[0:h, 0:w]; a *= np.clip(2.4 - 2.2 * np.hypot((x - w * .53) / (w * .47), (y - h * .48) / (h * .56)), 0, 1); q = np.zeros((h, w, 4), np.uint8); q[..., 3] = a * 240; c = [(.50 ** (1 / 2.2)), (.014 ** (1 / 2.2)), (.022 ** (1 / 2.2))]
    for i in range(3): q[..., i] = q[..., 3] * c[i]
    return til_skia(q).withDefaultMipmaps()
@functools.lru_cache(None)
def liste():
    """kærestens liste: det, han gjorde for hende"""
    w, h = 640, 520
    def f(c):
        c.drawRect(skia.Rect(0, 0, w, h), pnt((.93, .90, .78)))
        for i in range(6): c.drawLine(0, 96 + i * 80, w, 96 + i * 80, pnt((.25, .38, .55), .45, strokeWidth=2))
        c.drawLine(74, 0, 74, h, pnt((.7, .12, .08), .5, strokeWidth=2)); bl = pnt((.02, .05, .22))
        for i, s in enumerate(('hentede hende kl. 04', 'lavede lasagne', 'betalte taxaen', 'sagde "sov godt"', 'ventede')): tk(c, s, 92, 88 + i * 80, 'haand', 66, bl)
        korn(c, w, h, .04)
    return lav(w, h, f)
if __name__ == '__main__':
    V = [noeglekort, doerhaenger, boarding, tomford, skat, visitkort, foto_tys, foto_live, foto_roser, kys, liste]; S = skia.Surface(1800, 1500); c = S.getCanvas(); c.clear(0xFFB8A888); x = y = m = 0
    for f in V:
        im = f(); s = min(1., 560 / im.width(), 460 / im.height()); w, h = im.width() * s, im.height() * s
        if x + w > 1800: x = 0; y += m + 14; m = 0
        c.drawImageRect(im, skia.Rect(x, y, x + w, y + h), LIN); x += w + 14; m = max(m, h)
    S.makeImageSnapshot().save('ting.png', skia.kPNG)
