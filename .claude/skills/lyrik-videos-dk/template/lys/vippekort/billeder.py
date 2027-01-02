"""alle kortenes billeder: python3 billeder.py [navn ...]  ->  kt/navn.npy (n, KH, KB, 3) float16 og kt/navn_d.npy (dybde)"""
import sys, glob
from kort import *
sys.path.insert(0, LYRIK + '/stile'); S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; os.makedirs(S + 'b/kt', exist_ok=True)
def ai(n): f = f'{S}ai2x/{n}.png'; f = f if os.path.exists(f) else f'{S}ai/{n}.png'; return cv2.imread(f)
def maske(I):
    import rapper
    try: a = rapper.fri(I)[..., 3].astype(f32) / 255
    except Exception as e: print('maske', e); a = np.zeros(I.shape[:2], f32)
    return a
yy, xx = np.mgrid[0:KH, 0:KB].astype(f32)
def dyb(a, gulv=.35):
    """blød dybde: motivet foran, gulvet kommer ud mod os"""
    a = bloed(a, 22); return np.clip(.15 + .62 * a + gulv * np.clip(yy / KH - .55, 0, 1), 0, 1).astype(f32)
def sim(I, p, q, s):
    """flyt punktet p til q, og goer billedet s gange stoerre"""
    return cv2.warpAffine(I, f32([[s, 0, q[0] - s * p[0]], [0, s, q[1] - s * p[1]]]), (KB, KH), flags=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
def oejne(I, a, b, A=(435, 1255), B=(765, 1255)):
    """laeg begge oejne paa faste pladser"""
    a, b, A, B = map(np.array, (a, b, A, B)); d, D = b - a, B - A; z = (D[0] + 1j * D[1]) / (d[0] + 1j * d[1]); M = f32([[z.real, -z.imag, 0], [z.imag, z.real, 0]]); M[:, 2] = (A + B) / 2 - M[:, :2] @ ((a + b) / 2); return cv2.warpAffine(I, M, (KB, KH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def top(L, y0=700, st=.55):
    """moerkere oeverst, saa skriften staar rent"""
    return L * (1 - st * np.clip(1 - yy / y0, 0, 1) ** .8)[..., None]
def bagud(L, I, k=.45, kant=3):
    """baggrunden bliver moerkere, saa motivet og den hvide skrift staar frem"""
    m = bloed(maske(I), kant); return L * (k + (1 - k) * m)[..., None]
def gem_(n, im, d):
    np.save(f'{S}b/kt/{n}.npy', np.stack(im).astype(np.float16)); np.save(f'{S}b/kt/{n}_d.npy', np.stack(d).astype(np.float16)); J = np.hstack([cv2.resize((srgb(x)[..., ::-1] * 255).astype(np.uint8), (300, 533), interpolation=3) for x in im] + [cv2.resize(np.repeat((x[..., None] * 255).astype(np.uint8), 3, 2), (300, 533)) for x in d]); cv2.imwrite(f'{S}b/kt/{n}.jpg', J); print(n, flush=True)
P2 = lambda I: ind_i(I)
def par(n, a, b, ka={}, kb={}, ta=.5, tb=.5, zo=(1., .5, .5)):
    A, B = ind_i(ai(a), *zo), ind_i(ai(b), *zo); gem_(n, [top(farv(A, **ka), st=ta), top(sh(B, **kb), st=tb)], [dyb(maske(A)), dyb(maske(B))])
def fest(): par('fest', 'fest_a', 'fest_b', dict(lys_=1.04), dict(lys_=.82), .1, .1)
def barn(): par('barn', 'barn_b', 'gammel', zo=(1.17, .517, 0.))
def _skilt(I, linjer, pil=False):
    """det store papskilt om hundens hals med tusch. I er 0-1 i kortets maal"""
    q = KH / 1120; b, h = int(212 * q), int(222 * q); ned = 66; cx, cy = (317 - 320) * q + 600, 762 * q
    def f(c):
        c.translate(b / 2 + 60, h / 2 + 60); c.rotate(-1.6); p = skia.Paint(AntiAlias=True, Color=0xFFE9E1CE); c.drawRoundRect(skia.Rect.MakeXYWH(-b / 2, -h / 2, b, h + ned), 8, 8, p); c.drawCircle(0, -h / 2 + 21, 8, skia.Paint(AntiAlias=True, Color=0xFF33261E)); sort = skia.Paint(AntiAlias=True, Color=0xFF16120F)
        for t, y, st in linjer:
            fo = skia.Font(lys._tf('permanent-marker-400'), st); w = fo.measureText(t)
            if w > b - 50: fo.setSize(st * (b - 50) / w); w = b - 50
            c.save(); c.translate(0, y); c.rotate(-2.2); c.drawString(t, -w / 2, 0, fo, sort); c.restore()
        if pil: s = skia.Paint(AntiAlias=True, Color=0xFF16120F, Style=skia.Paint.kStroke_Style, StrokeWidth=15, StrokeCap=skia.Paint.kRound_Cap); pa = skia.Path(); pa.moveTo(-95, 232); pa.quadTo(20, 248, 118, 220); pa.moveTo(78, 190); pa.lineTo(122, 219); pa.lineTo(88, 252); c.drawPath(pa, s)
    a, al = _skia(b + 120, h + ned + 120, f); a = a * (.93 + .07 * stoej(a.shape[1], a.shape[0], 40, 4, 3))[..., None]; L = I.astype(f32) / 255; L = L[..., ::-1].copy(); m = np.zeros((KH, KB), f32); x0, y0 = int(cx - a.shape[1] / 2), int(cy - (h + 120) / 2); m[y0:y0 + a.shape[0], x0:x0 + a.shape[1]] = al; L *= skygge_af(m, 14, 20, 14, .55)[..., None]; L = L * (1 - m[..., None]); L[y0:y0 + a.shape[0], x0:x0 + a.shape[1]] += a * al[..., None]; return np.clip(L[..., ::-1] * 255, 0, 255).astype(np.uint8)
def hund():
    A, B = ind_i(ai('hund_a3')), ind_i(ai('hund_b4')); d = [dyb(maske(A)), dyb(maske(B))]; b_ = np.maximum(bagud(np.ones((KH, KB, 1), f32), B, .42), np.clip((yy - 1560) / 160, 0, 1)[..., None]); b_[1236:1734, 390:808] = 1.; A, B = _skilt(A, [('DET VAR', -66, 124), ('MIG', 206, 215)]), _skilt(B, [('DET VAR', -66, 124), ('HENDE', 168, 170)], True); gem_('hund', [top(farv(A), st=.5), b_ * top(sh(B), st=.3)], d)
def troede():
    A = oejne(cv2.imread(S + 'jx3/ja.png'), (709, 852), (930, 838)); B = oejne(cv2.imread(S + 'jx3/jb.png'), (845, 732), (1188, 768)); gem_('troede', [top(farv(A, .58, lys_=.98), 900, .6), sh(B, k=1.1) * (.03 + .97 * np.vectorize(blod)(np.clip((yy[:, :1] - 560) / 260, 0, 1)).astype(f32))[..., None]], [dyb(maske(A)), dyb(maske(B))])
def op(I, D):
    """mere luft over motivet: billedet rykker D ned (ved 1120 i hoejden), og den oeverste kant bliver trukket op med korn"""
    h, w = I.shape[:2]; D = int(D * h / 1120); R = np.repeat(cv2.GaussianBlur(I[:10].astype(f32).mean(0)[None], (0, 0), 1.2), D, 0); n = I[:D].astype(f32) - cv2.GaussianBlur(I[:D].astype(f32), (0, 0), 2.); n = np.clip(n[::-1], -14, 14); return np.clip(np.vstack([R + n, I[:h - D].astype(f32)]), 0, 255).astype(np.uint8)
def oje():
    A = ind_i(ai('oje_a2')); b = ai('oje_b2'); q = b.shape[1] / 640; B = cv2.warpAffine(b, f32([[2 / q, 0, -24], [0, 2 / q, 46]]), (KB, KH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); g = cv2.cvtColor(B, cv2.COLOR_BGR2GRAY).astype(f32); x, y = gitter(KB, KH); loeg = bloed(np.clip(1.06 - np.hypot((x - 878) / 252, (y - 1755) / 292), 0, .08) * 12.5, 4); fin = cv2.GaussianBlur(g, (0, 0), 3) - cv2.GaussianBlur(g, (0, 0), 26); B = np.clip(B.astype(f32) * (1 - .30 * loeg[..., None]) + (fin * 3.4 * loeg)[..., None], 0, 255).astype(np.uint8); gem_('oje', [top(farv(A), st=.5), top(sh(B), st=.5)], [dyb(maske(A)), dyb(maske(B))])
def knae(): A, B = ind_i(op(ai('knae_a'), 158)), ind_i(op(ai('knae_b'), 158)); gem_('knae', [top(farv(A), st=.3), top(sh(B), st=.2)], [dyb(maske(A)), dyb(maske(B))])
def maske3():
    """gennem: Jonathan, hende, roentgen. maske: roentgen, hende, masken af. Hun staar paa samme plads paa dem alle"""
    J = sim(cv2.imread(S + 'jx3/jc.png'), (1521, 873), (690, 1140), .85).astype(f32); k = np.clip((yy[:, None] if yy.ndim == 1 else yy[:, :1]) / 1 - 405, 0, 230) / 230; J = (255 * np.clip(J / 255 * 2.1, 0, 1.2) ** .86 * (k * k * (3 - 2 * k))[..., None] / 1.17).clip(0, 255).astype(np.uint8); p = ind_i(ai('portraet')); r = ind_i(ai('roentgen_u')); m = ind_i(ai('maske_c')); dj, dp, dm = dyb(maske(J)), dyb(maske(p)), dyb(maske(m)); P_, R_ = top(farv(p), st=.35), np.repeat(((np.clip(r[..., 1].astype(f32) / 255, 0, 1) ** 1.55 * 1.02) ** 2.2 * .92 + .004)[..., None], 3, 2)
    gem_('gennem', [sh(J, k=1.15), P_, R_], [dj, dp, dp]); gem_('maske', [R_, P_, bagud(top(sh(m, lys_=.84), st=.2), m, .40)], [dp, dp, dm])
def grin():
    """munden fylder kortet. Gebisset bliver lagt samme sted (midten af munden i billedet: GM, GG)"""
    A = sim(ai('grin_a'), np.float32((328, 640)) * ai('grin_a').shape[1] / 640, (600, 1340), 2.55 * 640 / ai('grin_a').shape[1]); B = ind_i(ai('grin_b')); gem_('grin', [farv(A) * (.34 + .66 * np.clip((yy - 560) / 420, 0, 1) ** 1.2)[..., None], top(sh(B), st=.3)], [dyb(maske(A)) * 0 + .5, dyb(maske(B))])
def kage():
    K_, n = ind_i(ai('kage2' if os.path.exists(S + 'ai/kage2.png') else 'kage')), ind_i(ai('benaegt')); a, b = dyb(maske(K_)), dyb(maske(n)); y2 = np.clip((yy - 960) / 140, 0, 1)[..., None]; l = (K_.astype(f32) / 255); K_ = (255 * (l * (1 - y2) + y2 * np.where(l < .55, .55 * (l / .55) ** .52, l))).astype(np.uint8)           # chokoladen faar tegning i det moerke
    gem_('kage', [sh(K_) * (.22 + .78 * np.clip((yy - 420) / 620, 0, 1) ** 1.1)[..., None], top(farv(n)), top(farv(n[:, ::-1]))], [a, b, b[:, ::-1]])
def _hj(I): q = I.shape[1] // 640; I = I.copy(); I[:18 * q, :76 * q] = I[20 * q:38 * q, :76 * q][::-1]; return I               # krimskrams i hjoernet vaek
def facade(): A, B = (ind_i(_hj(ai(n))) for n in ('facade_a', 'facade_b')); gem_('facade', [top(farv(A), st=.35), top(sh(B), st=.3)], [dyb(maske(A)), dyb(maske(B))])
def _skive():
    """skivens tryk: RIGTIGT oeverst, FORKERT nederst og streger hele vejen rundt (1 = papir, 0 = sort)"""
    R = 371
    def f(c):
        c.translate(R, R); sort = skia.Paint(AntiAlias=True, Color=0xFF1A1410); roed = skia.Paint(AntiAlias=True, Color=0xFF1A1410)
        for i in range(72):
            c.save(); c.rotate(i * 5); l = 46 if i % 18 == 0 else 30 if i % 6 == 0 else 16; c.drawRect(skia.Rect.MakeXYWH(-(3.5 if i % 6 == 0 else 1.6), -R * .93, 7 if i % 6 == 0 else 3.2, l), sort); c.restore()
        st = skia.Paint(AntiAlias=True, Color=0xFF1A1410, Style=skia.Paint.kStroke_Style, StrokeWidth=3); c.drawCircle(0, 0, R * .95, st); c.drawCircle(0, 0, R * .50, st); fo = skia.Font(lys._tf('anton'), 92)
        for ord_, op_ in (('RIGTIGT', 1), ('FORKERT', 0)):
            B = [fo.measureText(x) + 9 for x in ord_]; r = R * (.575 if op_ else .575 + .185); v = -sum(B) / 2
            for x, w in zip(ord_, B): c.save(); c.rotate(math.degrees((v + w / 2) / (R * .66)) if op_ else 180 - math.degrees((v + w / 2) / (R * .66))); c.translate(0, -r) ; (None if op_ else c.rotate(180)); c.drawString(x, -(w - 9) / 2, 0, fo, sort); c.restore(); v += w
    return _skia(2 * R, 2 * R, f)
def kompas():
    b = ai('kompas_b'); q = b.shape[1] / 640; Y0, Y1, X0, X1 = (int(v * q) for v in (556, 735, 308, 340)); w = X1 - X0; m = np.clip(4 * np.minimum(np.linspace(0, 1, w), np.linspace(1, 0, w)), 0, 1)[None, :, None]; b[Y0:Y1, X0:X1] = b[Y0:Y1, X0:X1] * (1 - m) + b[Y0:Y1, X1 + 6:X1 + 6 + w] * m        # den faste naal vaek
    A, B = ind_i(ai('kompas_a')), ind_i(b); d = [dyb(maske(A) * 0 + .4)] * 2; _, al = _skive(); R = 371; x0, y0 = 623 - R, 1444 - R; A, B = farv(A), sh(B, lys_=.95)
    for L, k in ((A, .93), (B, .80)): L[y0:y0 + 2 * R, x0:x0 + 2 * R] *= (1 - k * al)[..., None]
    A[y0:y0 + 2 * R, x0:x0 + 2 * R] *= (1 - .18 * np.clip(1.06 - np.hypot(*np.meshgrid(np.arange(2 * R) - R, np.arange(2 * R) - R)) / R, 0, .06)[..., None] / .06); gem_('kompas', [top(A, st=.3), top(B, st=.3)], d)
def cover():
    c = cv2.imread(S + 'j/cover_dz.jpg'); A = sim(c, (905, 900), (600, 1250), 1.125); gem_('cover', [farv(A), sh(A)], [dyb(maske(A))] * 2)
def _velour(farve, lx=350, ly=500):
    M = Mat('velour_velvet', 1.5, w=KB, h=KH); M.farve = (M.farve @ GR)[..., None] * 3.2 * f32(farve); return flade(M, [Lampe(lx, ly, 900, (1, .97, .9), 1.5, 1100)], rum=(.10, .10, .11), blank=.25, xy=gitter(KB, KH))
def _paa(L, a, al, x, y, sk=(30, 46, 34, .6)):
    """laeg en ting (srgb 0-1) paa stoffet med skygge"""
    q = np.zeros((KH, KB), f32); h, w = al.shape; x0, y0 = int(x - w / 2), int(y - h / 2); q[max(0, y0):y0 + h, max(0, x0):x0 + w] = al[max(0, -y0):KH - y0, max(0, -x0):KB - x0]; L *= (skygge_af(q, sk[0] / 4, sk[1] / 4, 7, .55) * skygge_af(q, *sk))[..., None]; laeg(L, lin(a * 255), al, x0, y0); return q
def _skia(b, h, fn):
    o = skia.Surface(b, h); c = o.getCanvas(); c.clear(0); fn(c); a = o.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).astype(f32) / 255; return a[..., :3].copy(), a[..., 3].copy()
def _prisskilt(linjer, b=430, h=250, rot=-9):
    """papirskilt i snor"""
    def f(c):
        c.translate(b / 2 + 60, h / 2 + 60); c.rotate(rot); p = skia.Paint(AntiAlias=True, Color=0xFFF1EBDC); pa = skia.Path(); x, y = b / 2, h / 2; pa.moveTo(-x + 60, -y); pa.lineTo(x, -y); pa.lineTo(x, y); pa.lineTo(-x + 60, y); pa.lineTo(-x, 0); pa.close(); c.drawPath(pa, p); c.drawCircle(-x + 44, 0, 14, skia.Paint(AntiAlias=True, Color=0xFF2A2622))
        for t, st, yy_ in linjer: fo = skia.Font(lys._tf('anton'), st); c.drawString(t, 24 - fo.measureText(t) / 2, yy_, fo, skia.Paint(AntiAlias=True, Color=0xFF191512))
    return _skia(b + 120, h + 120, f)
def ur():
    sys.path.insert(0, LYRIK + '/template/ting'); import udklip
    a, al = _skia(1000, 1400, lambda c: udklip.ur(c, 500, 700, 700, tid=(10, 9), sek=36, skygge=None))
    A = _velour((.55, .16, .12)); m = _paa(A, a, al, 600, 1390); B = _velour((.9, .9, .9)) * .40; _paa(B, a, al, 600, 1390); B = np.repeat((B @ GR)[..., None], 3, 2); p, pa = _prisskilt([('KOPI', 120, -4), ('49,-', 108, 104)], 470, 290); _paa(B, p, pa, 770, 1660)
    gem_('ur', [top(A * 1.1, st=.5), top(B * 1.2, st=.5)], [dyb(m), dyb(m)])
def seddel():
    sys.path.insert(0, LYRIK + '/template/ting'); import seddel as sd
    f = cv2.imread(LYRIK + '/template/ting/maerker/foto/seddel-500.webp', cv2.IMREAD_UNCHANGED); f = f if f.shape[2] == 4 else np.dstack([f, np.full(f.shape[:2], 255, np.uint8)]); h, w = f.shape[:2]
    # boejet og i perspektiv, aldrig en flad kopi
    b = 1080; hh = int(b * h / w); f = cv2.resize(f, (b, hh), interpolation=cv2.INTER_CUBIC); X, Y = np.meshgrid(np.arange(1500, dtype=f32), np.arange(1100, dtype=f32)); u = (X - 210) / b; bue = 70 * np.sin(u * 5.2 + .4) + 18 * np.sin(u * 11); mx = (X - 210) + 20 * np.sin(Y / 260); my = Y - 190 - bue; q = cv2.remap(f, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); lys_ = (1 + .42 * np.cos(u * 5.2 + .4))[..., None]
    a, al = np.clip(q[..., 2::-1].astype(f32) / 255 * (.72 + .3 * lys_), 0, 1), q[..., 3].astype(f32) / 255; P = cv2.getPerspectiveTransform(f32([[0, 0], [1500, 0], [1500, 1100], [0, 1100]]), f32([[170, 330], [1120, 110], [1300, 900], [90, 1110]])); a, al = cv2.warpPerspective(a, P, (1400, 1250)), cv2.warpPerspective(al, P, (1400, 1250))
    A = _velour((.10, .30, .28)); m = _paa(A, a, al, 615, 1400); B = _velour((.9, .9, .9)) * .40; _paa(B, a, al, 615, 1400); B = np.repeat((B @ GR)[..., None], 3, 2)
    def st(c): c.translate(650, 260); c.rotate(-17); pn = skia.Paint(AntiAlias=True, Color=0xFF161210, Style=skia.Paint.kStroke_Style, StrokeWidth=16); fo = skia.Font(lys._tf('anton'), 190); w_ = fo.measureText('LEGEPENGE'); c.drawRoundRect(skia.Rect.MakeXYWH(-w_ / 2 - 36, -118, w_ + 72, 236), 20, 20, skia.Paint(AntiAlias=True, Color=0xEEF1EBDC)); c.drawRoundRect(skia.Rect.MakeXYWH(-w_ / 2 - 36, -118, w_ + 72, 236), 20, 20, pn); c.drawString('LEGEPENGE', -w_ / 2, 84, fo, skia.Paint(AntiAlias=True, Color=0xFF161210))
    p, pa = _skia(1300, 560, st); r = .86 + .14 * stoej(1300, 560, 9, 5, 2); _paa(B, p, pa * np.clip(r * 1.1, 0, 1), 600, 1400, (8, 12, 10, .3)); gem_('seddel', [top(A * 1.1, st=.5), top(B * 1.2, st=.5)], [dyb(m), dyb(m)])
if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
