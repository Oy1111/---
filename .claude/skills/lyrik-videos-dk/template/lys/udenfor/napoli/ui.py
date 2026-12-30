"""storyens egne knapper, linjer og klistermærker, tegnet i skia i storyens mål (1080 x 2302 med uret foroven og svarfeltet forneden)"""
from udenfor import *
from lys import _tf
HV = 0xFFFFFFFF
def ft(n, st): f = skia.Font(_tf(n), st); f.setSubpixel(True); return f
def P(f=HV, **k): return skia.Paint(AntiAlias=True, Color=f, **k)
def midt(c, s, x, y, f, p): c.drawString(s, x - f.measureText(s) / 2, y, f, p)
def rr(c, x, y, b, h, r, p): c.drawRoundRect(skia.Rect.MakeXYWH(x, y, b, h), r, r, p)
@functools.lru_cache(16)
def rundt(fil, d, cx=.5, cy=.5, z=1.):
    I = cv2.imread(fil); h, w = I.shape[:2]; s = int(min(h, w) / z); x, y = int((w - s) * cx), int((h - s) * cy); I = cv2.resize(I[y:y + s, x:x + s], (d, d), interpolation=cv2.INTER_AREA); return skia.Image.fromarray(np.dstack([I, np.full((d, d), 255, np.uint8)]).copy(), colorType=skia.kBGRA_8888_ColorType)
def avatar(c, x, y, d, fil=None, bogst='', farve=0xFF7A8596, ring=True):
    if ring: c.drawCircle(x, y, d / 2 + 9, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6, Shader=skia.GradientShader.MakeLinear([skia.Point(x - d / 2, y + d / 2), skia.Point(x + d / 2, y - d / 2)], [0xFFFEDA75, 0xFFFA7E1E, 0xFFD62976, 0xFF962FBF])))
    c.save(); q = skia.Path(); q.addCircle(x, y, d / 2); c.clipPath(q, doAntiAlias=True)
    if fil: c.drawImage(rundt(*fil), x - d / 2, y - d / 2, skia.SamplingOptions(skia.FilterMode.kLinear))
    else: c.drawPaint(P(farve)); f = ft('inter-600', d * .46); midt(c, bogst, x, y + d * .165, f, P())
    c.restore()
def hjerte(c, x, y, s, p): a = skia.Path(); a.moveTo(x, y + s * .92); a.cubicTo(x - s * 1.5, y - s * .1, x - s * .95, y - s * 1.12, x, y - s * .38); a.cubicTo(x + s * .95, y - s * 1.12, x + s * 1.5, y - s * .1, x, y + s * .92); c.drawPath(a, p)
def nyt(): S = skia.Surface(1080, int(SKH)); c = S.getCanvas(); c.clear(0); return S, c
def sort(c): c.drawRect(skia.Rect.MakeXYWH(-4, -4, 1088, TOP + 4), P(0xFF000000)); c.drawRect(skia.Rect.MakeXYWH(-4, TOP + 1920, 1088, SKH - TOP - 1920 + 4), P(0xFF000000))
def status(c, ur='23:41'):
    c.drawString(ur, 78, 92, ft('inter-600', 50), P()); [rr(c, 868 + 17 * i, 88 - 10 * (i + 1), 12, 10 * (i + 1), 3, P(HV if i < 2 else 0x55FFFFFF)) for i in range(4)]; rr(c, 958, 54, 66, 34, 10, P(0x88FFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=4)); rr(c, 964, 60, 11, 22, 4, P(0xFFFF453A))
def bund(c):
    y = TOP + 1920 + 32; rr(c, 44, y, 700, 108, 54, P(0x77FFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=3)); c.drawString('Send besked', 98, y + 70, ft('inter-600', 42), P(0xDDFFFFFF)); hjerte(c, 838, y + 54, 34, P(HV, Style=skia.Paint.kStroke_Style, StrokeWidth=6)); a = skia.Path(); a.moveTo(930, y + 24); a.lineTo(1012, y + 24); a.lineTo(966, y + 94); a.lineTo(958, y + 56); a.close(); a.moveTo(958, y + 56); a.lineTo(1012, y + 24); c.drawPath(a, P(HV, Style=skia.Paint.kStroke_Style, StrokeWidth=6, StrokeJoin=skia.Paint.kRound_Join)); rr(c, 370, SKH - 26, 340, 11, 6, P())
def top(c, i, n, p, dy, tid='2 t', under=None):
    """bjælkerne, billedet og navnet. dy flytter det ned, når storyen fylder hele skærmen, så TikToks egne knapper ikke dækker"""
    y = TOP + dy; b = (1080 - 48 - 10 * (n - 1)) / n
    for j in range(n):
        x = 24 + j * (b + 10); rr(c, x, y, b, 7, 3.5, P(0x66FFFFFF)); k = 1. if j < i else kl(p) if j == i else 0.
        if k > .01: rr(c, x, y, max(7, b * k), 7, 3.5, P())
    avatar(c, 84, y + 76, 84, (ROD + '/../foto/spritz.jpg', 84, .6, .55, 1.5)); f = ft('inter-600', 40); sk = P(0x55000000, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
    for p_, d in ((sk, 3), (P(), 0)): c.drawString('Din story', 148, y + 72 + d, f, p_); c.drawString(tid, 148 + f.measureText('Din story') + 18, y + 72 + d, ft('inter-600', 36), p_ if d else P(0xBBFFFFFF)); c.drawString(under, 148, y + 116 + d, ft('inter-600', 31), p_) if under else None
    [c.drawCircle(1004 + 15 * (j - 1), y + 74, 4.5, P()) for j in range(3)]
def sted(c, s, y, k=1., x=540, rot=-3.):
    """stedmærket"""
    if k <= 0: return
    f = ft('inter-900', 54); b = f.measureText(s) + 128; z = 1 + .22 * (1 - ud(k)); c.save(); c.translate(x, TOP + y); c.rotate(rot); c.scale(z, z); rr(c, -b / 2, -50, b, 100, 22, P(int(245 * kl(k * 3)) << 24 | 0xFFFFFF)); q = skia.Path(); q.moveTo(-b / 2 + 56, 32); q.cubicTo(-b / 2 + 22, -6, -b / 2 + 30, -34, -b / 2 + 56, -34); q.cubicTo(-b / 2 + 82, -34, -b / 2 + 90, -6, -b / 2 + 56, 32); c.drawPath(q, P(0xFFD5202A)); c.drawCircle(-b / 2 + 56, -10, 9, P()); c.drawString(s, -b / 2 + 96, 20, f, P(0xFF16181C)); c.restore()
def afstemning(c, y, k, sp='GIFT?', svar=('JA', 'NEJ'), pct=(0, 100), t=0., k0=1.):
    if k0 <= 0: return
    c.save(); c.translate(540, TOP + y); z = 1 + .18 * (1 - ud(k0)); c.scale(z, z); rr(c, -360, -190, 720, 380, 40, P(0xF2FFFFFF)); f = ft('inter-900', 74); midt(c, sp, 0, -92, f, P(0xFF16181C)); q = blod(k)
    for i in range(2): x = -330 + 335 * i; rr(c, x, -40, 325, 200, 26, P(0xFFE9EBEF)); h = 200 * pct[i] / 100. * q; c.save(); a = skia.Path(); a.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, -40, 325, 200), 26, 26)); c.clipPath(a, doAntiAlias=True); c.drawRect(skia.Rect.MakeXYWH(x, 160 - h, 325, h), P(0xFFD5202A)); c.restore(); hv = q > .5 and pct[i] > 50; midt(c, svar[i], x + 162, 62 - 24 * q, ft('inter-900', 62), P(HV if hv else 0xFF16181C)); midt(c, '%d %%' % round(pct[i] * q), x + 162, 116, ft('inter-600', 44), P((int(255 * q) << 24) | (0xFFFFFF if hv else 0x16181C))) if q > .02 else None
    c.restore()
def musik(c, y, k, t, st=1.):
    """musikmærket med sangens eget cover og en lydstyrkemåler i takt"""
    if k <= 0: return
    c.save(); c.translate(540, TOP + y); z = st * (1 + .2 * (1 - ud(k))); c.scale(z, z); rr(c, -400, -120, 800, 240, 38, P(0xF0FFFFFF)); c.drawImageRect(rundt(ROD + '/../link/cover_uden_kant.jpg', 400), skia.Rect.MakeXYWH(-376, -96, 192, 192), skia.SamplingOptions(skia.FilterMode.kLinear)); c.drawString('NAPOLI', -150, -4, ft('inter-900', 84), P(0xFF101114)); c.drawString('Maluda', -148, 62, ft('inter-600', 50), P(0xFF6B7078))
    for i in range(5): h = 22 + 74 * abs(math.sin(math.pi * (t * 2.2 + i * .37))) * (.6 + .4 * math.sin(i * 2.1 + 9 * t)); rr(c, 268 + 22 * i, 54 - h, 13, h, 6, P(0xFFD5202A))
    c.restore()
def banner(c, y, hvem, s, k, farve=0xFF7A8596):
    """en besked, der falder ned foroven på telefonen"""
    if k <= 0: return
    c.save(); c.translate(540, y - 340 * (1 - ud(k))); rr(c, -510, -145, 1020, 290, 70, P(0xF7F1F1F4)); avatar(c, -374, 0, 180, None, hvem[0], farve, ring=False); c.drawString(hvem, -250, -18, ft('inter-900', 88), P(0xFF101114)); c.drawString(s, -250, 78, ft('inter-600', 82), P(0xFF2B2D33)); c.restore()
def deler(c, y, t, t0, t1):
    if t < t0 - .1: return
    k = d_(t, t0 - .1, t0 + .1); p = d_(t, t0, t1); s = 'Deler story' if p < 1 else 'Delt'; f = ft('inter-600', 50); b = f.measureText(s) + 150; c.save(); c.translate(540, TOP + y); z = .8 + .2 * ud(k); c.scale(z, z); rr(c, -b / 2, -52, b, 104, 52, P(int(225 * k) << 24 | 0x101114)); x = -b / 2 + 62
    if p < 1: c.drawArc(skia.Rect.MakeXYWH(x - 22, -22, 44, 44), 360 * 1.6 * t, 260, False, P(HV, Style=skia.Paint.kStroke_Style, StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap))
    else: a = skia.Path(); a.moveTo(x - 20, 2); a.lineTo(x - 5, 18); a.lineTo(x + 22, -16); c.drawPath(a, P(HV, Style=skia.Paint.kStroke_Style, StrokeWidth=8, StrokeCap=skia.Paint.kRound_Cap))
    c.drawString(s, x + 42, 18, f, P()); c.restore()
def seere(c, t, tider):
    """listen over dem, der har set storyen. Den bliver trukket ned og opdateret igen og igen"""
    c.drawRect(skia.Rect.MakeWH(1080, SKH), P(0xFF0C0D10)); tr = 0.; dr = 0.
    for a in tider:
        q = t - a
        if -.16 < q < .30: tr = max(tr, blod((q + .16) / .16) if q < 0 else 1 - blod(q / .30)); dr = q
    status(c, '02:14'); y0 = TOP + 60 + 170 * tr
    if tr > .02: c.drawArc(skia.Rect.MakeXYWH(504, TOP + 70, 72, 72), 900 * t % 360, 270, False, P(0xFFFFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=9, StrokeCap=skia.Paint.kRound_Cap, Alphaf=tr))
    hjerte(c, 170, y0 + 190, 74, P(0xFFD5202A)); c.drawString('0 likes', 286, y0 + 258, ft('inter-900', 196), P()); rr(c, 60, y0 + 360, 960, 4, 2, P(0x33FFFFFF)); c.drawString('Set af 3', 60, y0 + 480, ft('inter-900', 92), P(0xFFB9BEC8))
    for i, (n, fil, f, s) in enumerate((('Mor', None, 0xFF8C5A6B, 'set for 2 t'), ('Far', None, 0xFF4F6B8C, 'set for 2 t'), ('Maluda', (ROD + '/../link/cover_uden_kant.jpg', 200, .5, .5, 1.), 0, 'set for 1 t'))): y = y0 + 670 + 300 * i; avatar(c, 170, y, 200, fil, n[0], f, ring=i == 2); c.drawString(n, 330, y + 6, ft('inter-900', 94), P()); c.drawString(s, 330, y + 84, ft('inter-600', 58), P(0xFF8D929C)); hjerte(c, 960, y, 44, P(0xFF5B606A, Style=skia.Paint.kStroke_Style, StrokeWidth=8))
    rr(c, 370, SKH - 26, 340, 11, 6, P())
def cta(c, t, tider=(52.02, 52.47, 52.93), y=1240):
    """LIKE, FØLG og SKRIV som storyens egne klistermærker"""
    for i, (s, t0) in enumerate(zip(('LIKE', 'FØLG', 'SKRIV'), tider)):
        k = d_(t, t0 - .05, t0 + .13)
        if k <= 0: continue
        x = 190 + 282 * i; c.save(); c.translate(x, TOP + y); z = .87 * (1 + .3 * (1 - ud(k))); c.scale(z, z); c.rotate((-4, 2, -2)[i]); f = ft('anton', 96); b = 300; roed = i == 1; rr(c, -b / 2, -82, b, 164, 34, P(0xFFD5202A if roed else 0xF7FFFFFF)); p = P(HV if roed else 0xFF14161A); w = f.measureText(s); ik = 62 if i != 1 else 0; midt(c, s, ik / 2, 36, f, p)
        if i == 0: hjerte(c, -w / 2 - 14, 2, 25, P(0xFFD5202A))
        if i == 2: a = -w / 2 - 14; rr(c, a - 28, -26, 56, 42, 14, p); q = skia.Path(); q.moveTo(a - 12, 12); q.lineTo(a - 16, 34); q.lineTo(a + 8, 14); q.close(); c.drawPath(q, p)
        c.restore()
