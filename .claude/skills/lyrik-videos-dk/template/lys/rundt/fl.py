"""fladerne til fotostudiet: skiver, etiketter og urskiver tegnet i skia (2048 px = kanten fra -1 til 1), ægte logoer fra maerker.py"""
import sti, os, math, numpy as np, skia, cv2, maerker
T = sti.ROD + '/tx/'; N = 2048; TF = lambda n: skia.Typeface.MakeFromFile(f'{sti.TING}/ttf/{n}.ttf'); P = lambda f, **k: skia.Paint(AntiAlias=True, Color=f, **k)
hs = lambda i: '#%06X' % (i & 0xFFFFFF)
def ny(bund=0): s = skia.Surface(N, N); c = s.getCanvas(); c.clear(bund); c.translate(N / 2, N / 2); return s, c
def gem(s, n): s.makeImageSnapshot().save(T + n + '.png', skia.kPNG)
def midt(c, s, x, y, st, f, font='anton', sp=0.):
    F = skia.Font(TF(font), st); b = sum(F.measureText(q) for q in s) + sp * (len(s) - 1); x -= b / 2
    for q in s: c.drawString(q, x, y, F, P(f)); x += F.measureText(q) + sp
def ring(c, s, r, st, f, font='inter-600', v0=-90., sp=0., ud=True):
    """tekst rundt i en cirkel. ud = læses udefra (toppen af bogstaverne vender ud)"""
    F = skia.Font(TF(font), st); B = [F.measureText(q) + sp for q in s]; tot = sum(B) / r; v = math.radians(v0) - tot / 2 * (1 if ud else -1)
    for q, b in zip(s, B):
        a = v + (b / 2 / r) * (1 if ud else -1); c.save(); c.rotate(math.degrees(a) + (90 if ud else -90)); c.drawString(q, -(b - sp) / 2, -r if ud else r + st * .72, F, P(f)); c.restore(); v += b / r * (1 if ud else -1)
def solskive(c, r, a, b):
    """solstråler i metal: farven skifter hele vejen rundt"""
    n = 24; g = np.random.default_rng(3); F = [skia.Color4f(*[a[i] + (b[i] - a[i]) * (.5 + .5 * math.cos(4 * math.pi * k / n + .7)) for i in range(3)], 1) for k in range(n)]; F.append(F[0]); c.drawCircle(0, 0, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeSweep(0, 0, [f.toColor() for f in F])))
    for k in range(1500): v = g.random() * 2 * math.pi; q = int(g.integers(0, 2)) * 255; c.drawLine(0, 0, r * math.cos(v), r * math.sin(v), skia.Paint(AntiAlias=True, StrokeWidth=1.6, Color=skia.ColorSetARGB(int(g.integers(4, 22)), q, q, q)))
def rolex():
    s, c = ny(); R = 1024; solskive(c, R, (.80, .60, .27), (.98, .84, .52)); br = 0xFF4A3412
    for i in range(60): c.save(); c.rotate(i * 6); c.drawRect(skia.Rect.MakeXYWH(-3, -R + 26, 6, 30), P(br)); c.restore()
    maerker.logo(c, 'rolex-krone', 0, -385, 150, farve=hs(0xFF6B4A12), skygge=None) if 0 else None
    midt(c, 'ROLEX', 0, -235, 118, br, 'playfair-italic' if 0 else 'inter-600', 10); midt(c, 'OYSTER PERPETUAL', 0, -176, 48, br, 'inter-600', 5); midt(c, 'DAY-DATE', 0, -120, 50, br, 'inter-600', 6)
    midt(c, 'SUPERLATIVE CHRONOMETER', 0, 380, 42, br, 'inter-600', 3); midt(c, 'OFFICIALLY CERTIFIED', 0, 432, 42, br, 'inter-600', 3); gem(s, 'rolex')
def nuur():
    s, c = ny(0xFFF3EFE4); R = 1024
    for i in range(60): c.save(); c.rotate(i * 6); c.drawRect(skia.Rect.MakeXYWH(-(9 if i % 5 == 0 else 4), -R + 60, 18 if i % 5 == 0 else 8, 74 if i % 5 == 0 else 42), P(0xFF11151F)); c.restore()
    F = skia.Font(TF('anton'), 205)
    for i in range(12): a = math.radians(i * 30 - 90); w = F.measureText('NU'); c.drawString('NU', 735 * math.cos(a) - w / 2, 735 * math.sin(a) + 88, F, P(0xFF11151F))
    gem(s, 'nuur')
def linse():
    s, c = ny(0xFF101012); c.save(); ring(c, 'EF 50mm 1:1.2 L', 905, 70, 0xFFE9E9E6, 'inter-600', 90, 6, ud=False); ring(c, 'ULTRASONIC', 905, 60, 0xFFD9B45A, 'inter-600', 0, 8); ring(c, 'Ø72mm', 905, 62, 0xFFE9E9E6, 'inter-600', 180, 6)
    c.save(); c.translate(0, -935); maerker.logo(c, 'canon', 0, 0, 330, farve=hs(0xFFF4F4F2), skygge=None); c.restore(); c.drawCircle(0, 0, 1000, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=16, Color=0xFFB3202A)); c.restore(); gem(s, 'linse')
def vaegt():
    s, c = ny(0xFF123B86); w = 0xFFF4F1E6
    for v in (0, 180): c.save(); c.rotate(v); maerker.logo(c, 'eleiko', 0, -640, 760, farve=hs(w), skygge=None); c.restore()
    for v in (90, 270): c.save(); c.rotate(v); midt(c, '20 KG', 0, -560, 210, w, 'anton', 8); c.restore()
    gem(s, 'vaegt')
def prop():
    """enden af en vinprop: kork med porer og brændt tryk"""
    g = np.random.default_rng(8); y, x = np.mgrid[0:N, 0:N].astype(np.float32); q = np.zeros((N, N), np.float32); a = 1.
    for k in (340, 120, 44, 16): z = g.random((N // k + 3, N // k + 3)).astype(np.float32); q += a * cv2.resize(z, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[:N, :N]; a *= .62
    q = (q - q.min()) / np.ptp(q); I = np.float32((.80, .60, .38)) * (.72 + .5 * q)[..., None]; h = q * .25; s = skia.Surface(N, N); c = s.getCanvas(); c.clear(0)
    for i in range(520): cx, cy = g.random(2) * N; l, b, v = g.gamma(2., 15) + 5, g.gamma(2., 4) + 3, g.normal(12, 24); c.save(); c.translate(cx, cy); c.rotate(v); p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-l, -b, l, b)); c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(g.integers(90, 230)), 255, 255, 255), PathEffect=skia.DiscretePathEffect.Make(6, 3.5, i))); c.restore()
    p = s.toarray()[..., 3].astype(np.float32) / 255; I = I * (1 - .68 * p[..., None]); h -= .55 * cv2.GaussianBlur(p, (0, 0), 3)
    s2, c = ny(); f = 0xFF000000; ring(c, 'APPELLATION POUILLY-FUMÉ CONTRÔLÉE', 800, 92, f, 'inter-600', -90, 8); ring(c, 'VAL DE LOIRE  ·  FRANCE', 800, 92, f, 'inter-600', 90, 12, ud=False); c.drawCircle(0, 0, 700, skia.Paint(AntiAlias=True, Style=1, StrokeWidth=9, Color=f) if 0 else skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9, Color=f)); midt(c, 'POUILLY', 0, -20, 330, f, 'anton', 6); midt(c, 'FUMÉ', 0, 330, 330, f, 'anton', 10)
    b = s2.toarray()[..., 3].astype(np.float32) / 255 * (.80 + .35 * q) * (1 - .4 * p); b = np.clip(b, 0, 1); I = I * (1 - .84 * b[..., None]) + np.float32((.10, .045, .03)) * .84 * b[..., None]; h -= .12 * b
    cv2.imwrite(T + 'prop.png', np.clip(I[..., ::-1] * 255, 0, 255).astype(np.uint8)); cv2.imwrite(T + 'prop_h.png', np.clip((h - h.min()) / np.ptp(h) * 255, 0, 255).astype(np.uint8))
def moet():
    s, c = ny(0xFF17130F); g = 0xFFE3BE6E; c.drawCircle(0, 0, 800, P(0xFF14110F)); c.drawCircle(0, 0, 742, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12, Color=g)); maerker.logo(c, 'moet', 0, 0, 1330, farve=hs(g), skygge=None); ring(c, 'FONDÉ EN 1743', 640, 74, g, 'inter-600', -90, 14); ring(c, 'ÉPERNAY · FRANCE', 640, 74, g, 'inter-600', 90, 14, ud=False); gem(s, 'moet')
def pande(n, seed, lys):
    """dansk pandekage: brune kniplinger på gult"""
    g = np.random.default_rng(seed); q = np.zeros((N, N), np.float32); s = skia.Surface(N, N); c = s.getCanvas(); c.clear(0)
    def st(k): return cv2.resize(g.random((N // k + 3, N // k + 3)).astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[:N, :N]
    lav, fin = .6 * st(300) + .4 * st(130), .5 * st(40) + .5 * st(16)
    for i in range(2600): x, y = g.random(2) * N; r = g.gamma(1.7, 11) + 4; c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(g.integers(60, 200)), 255, 255, 255)))
    hul = cv2.GaussianBlur(s.toarray()[..., 3].astype(np.float32) / 255, (0, 0), 2.); y, x = np.mgrid[0:N, 0:N].astype(np.float32); r = np.hypot(x - N / 2, y - N / 2) / (N / 2); b = np.clip((lav - .30) * 1.7 + (fin - .5) * .8 - .75 * hul + .12, 0, 1) * np.clip((1.02 - r) * 9, 0, 1); b = b * lys + .45 * np.exp(-((r - .975) / .012) ** 2) * (.5 + fin)
    A, B, C = np.float32((.96, .78, .42)), np.float32((.72, .38, .11)), np.float32((.33, .13, .04)); b = np.clip(b, 0, 1)[..., None]; I = np.where(b < .5, A + (B - A) * b * 2, B + (C - B) * (b * 2 - 1)); h = .5 + .3 * hul - .12 * b[..., 0] + .15 * (fin - .5)
    cv2.imwrite(T + n + '.png', np.clip(I[..., ::-1] * 255, 0, 255).astype(np.uint8)); cv2.imwrite(T + n + '_h.png', np.clip(h * 255, 0, 255).astype(np.uint8))
def hat():
    """flettet strå i en spiral: farve og højde"""
    y, x = np.mgrid[0:N, 0:N].astype(np.float32); x = (x - N / 2 + .5) / (N / 2); y = (y - N / 2 + .5) / (N / 2); r = np.hypot(x, y); a = np.arctan2(y, x); m = 26.; s_ = r * m + a / (2 * np.pi); i = np.floor(s_); f = s_ - i; u = a * np.maximum(6, np.round(i * 6.28 / .95)); g = np.random.default_rng(2)
    z = np.abs(((u / 3.14159 + (f * 2.2)) % 2) - 1); z2 = np.abs(((u / 3.14159 - (f * 2.2)) % 2) - 1); k = np.maximum(z, z2); h = np.sin(np.pi * np.clip(f, 0, 1)) ** .5 * (.55 + .45 * k); st = cv2.resize(g.random((N // 5, N // 5)).astype(np.float32), (N, N), interpolation=cv2.INTER_CUBIC); lav = cv2.resize(g.random((9, 9)).astype(np.float32), (N, N), interpolation=cv2.INTER_CUBIC); c = np.float32((.90, .74, .44)) * (.42 + .62 * h * (.75 + .5 * st) + .12 * lav)[..., None]; baand = (r > .435) & (r < .56); c[baand] = np.float32((.035, .10, .30)) * (.8 + .35 * st[baand])[:, None]; h[baand] = .5 + .12 * np.sin(a[baand] * 400)
    cv2.imwrite(T + 'hat.png', np.clip(c[..., ::-1] * 255, 0, 255).astype(np.uint8)); cv2.imwrite(T + 'hat_h.png', np.clip(h * 255, 0, 255).astype(np.uint8))
def robot():
    s, c = ny(0xFF26282C); c.drawCircle(0, 0, 640, P(0xFF1A1B1E)); c.drawCircle(0, 0, 640, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=10, Color=0xFF54585E)); w = 0xFFE9ECEF; c.save(); c.translate(0, 470); maerker.logo(c, 'irobot', 0, 0, 120, farve=hs(w), skygge=None); c.restore(); midt(c, 'Roomba', 0, 800, 130, w, 'inter-600', 2); midt(c, 'CLEAN', 0, 60, 74, 0xFF8FE3A0, 'inter-600', 8); gem(s, 'robot')
def brik():
    s, c = ny(0xFFFFFFFF); f = 0xFF000000; ring(c, 'HOTEL DON DOMINGO', 700, 150, f, 'inter-900', -90, 14); ring(c, 'VÆRELSE', 700, 130, f, 'inter-900', 90, 24, ud=False); midt(c, '7', 0, 330, 900, f, 'anton'); c.drawCircle(0, 0, 930, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=16, Color=f)); c.drawCircle(0, 0, 600, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12, Color=f)); a = s.toarray()[..., 0]; cv2.imwrite(T + 'brik_h.png', cv2.GaussianBlur(a, (0, 0), 3))
def kaps(n, bund, f, tegn, ord_):
    s, c = ny(bund); c.drawCircle(0, 0, 770, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=16, Color=f)); midt(c, ord_, 0, 420, 400 if len(ord_) < 5 else 330, f, 'anton', 6); p = P(f); c.save(); c.translate(0, -270)
    if tegn == 'like': h = skia.Path(); h.moveTo(0, 250); h.cubicTo(-420, -20, -300, -300, -120, -270); h.cubicTo(-50, -260, -10, -210, 0, -160); h.cubicTo(10, -210, 50, -260, 120, -270); h.cubicTo(300, -300, 420, -20, 0, 250); c.drawPath(h, p)
    elif tegn == 'foelg': c.drawRoundRect(skia.Rect.MakeXYWH(-52, -230, 104, 460), 30, 30, p); c.drawRoundRect(skia.Rect.MakeXYWH(-230, -52, 460, 104), 30, 30, p)
    else:
        c.drawRoundRect(skia.Rect.MakeXYWH(-270, -240, 540, 380), 110, 110, p); h = skia.Path(); h.moveTo(-150, 100); h.lineTo(-190, 270); h.lineTo(20, 120); h.close(); c.drawPath(h, p)
        for k in (-1, 0, 1): c.drawCircle(k * 125, -50, 38, P(bund))
    c.restore(); gem(s, n)
def treo():
    """bogstaverne fra Treos eget logo: fire runde piller"""
    I = cv2.imread(sti.ROD + '/foto/treo_logo@2x-dark-tab.png', -1); a = I[..., 3] > 60; g = I[..., :3].mean(2); x0 = np.where(a[24:107].any(0))[0]
    for k, n in enumerate('TREO'):
        cx = 45 + k * 87.7; q = g[int(65 - 34):int(65 + 34), int(cx - 34):int(cx + 34)].astype(np.float32); al = a[31:99, int(cx - 34):int(cx + 34)]; q[~al] = 255; q = cv2.resize(q, (1500, 1500), interpolation=cv2.INTER_CUBIC); q = cv2.GaussianBlur(q, (0, 0), 14); q = 255 * np.clip((q - 118) / 20, 0, 1); O = np.full((N, N), 255, np.uint8); O[274:1774, 274:1774] = q; yy, xx = np.mgrid[0:N, 0:N]; O[np.hypot(xx - N / 2, yy - N / 2) > 700] = 255; cv2.imwrite(T + f'treo_{n}.png', O)
def skilt():
    s = skia.Surface(620, 1240); c = s.getCanvas(); c.clear(0); r = skia.Path(); r.addRoundRect(skia.Rect.MakeXYWH(10, 10, 600, 1220), 50, 50); h = skia.Path(); h.addCircle(310, 290, 205); r = skia.Op(r, h, skia.kDifference_PathOp); c.drawPath(r, P(0xFF14356F)); w = 0xFFF6F1E3
    c.translate(310, 0); midt(c, 'VIL', 0, 690, 190, w, 'anton', 6); midt(c, 'IKKE', 0, 890, 190, w, 'anton', 6); midt(c, 'FORSTYRRES', 0, 1040, 116, 0xFFFFC93C, 'anton', 4); midt(c, 'HOTEL DON DOMINGO', 0, 1150, 36, w, 'inter-600', 5); gem(s, 'skilt')
if __name__ == '__main__':
    os.makedirs(T, exist_ok=True); [f() for f in (rolex, nuur, linse, vaegt, prop, moet, hat, robot, brik, treo, skilt)]; pande('pande_a', 4, 1.); pande('pande_b', 9, .62); kaps('kap_like', 0xFF123B86, 0xFFF6F1E3, 'like', 'LIKE'); kaps('kap_foelg', 0xFFF4C022, 0xFF13203F, 'foelg', 'FØLG'); kaps('kap_skriv', 0xFFF2EDE0, 0xFF123B86, 'skriv', 'SKRIV')
    F = sorted(q for q in os.listdir(T) if q.endswith('.png') and q != 'ark.png'); R = []
    for q in F: I = cv2.imread(T + q, -1); I = cv2.cvtColor(I, cv2.COLOR_GRAY2BGR) if I.ndim == 2 else I; I = (I[..., :3] * (I[..., 3:] / 255.) + 90 * (1 - I[..., 3:] / 255.)).astype(np.uint8) if I.shape[2] == 4 else I; s = 300 / max(I.shape[:2]); I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); Z = np.zeros((300, 300, 3), np.uint8); Z[:I.shape[0], :I.shape[1]] = I; R.append(Z)
    while len(R) % 7: R.append(np.zeros((300, 300, 3), np.uint8))
    cv2.imwrite(T + 'ark.png', np.vstack([np.hstack(R[i:i + 7]) for i in range(0, len(R), 7)])); print(len(F))
