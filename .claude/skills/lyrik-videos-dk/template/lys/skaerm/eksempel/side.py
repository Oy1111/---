"""det, der er på skærmen: annoncen med billedet, der loader, og alle vinduerne. Alt er i LCD-pixels. Hver scene er en funktion s_xx(c, t), der selv ved, hvornår den er fremme"""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)) + '/..'); from skaerm import *; import maerker as MK
from kurver import ss, tilbage, ud
O_ = [w[1] for w in json.load(open(HER + '/eksempel/ord.json'))]; T = 55.2; FX, FY, FB, FH = 70, 210, 480, 586; BK = (24, 27, 33); GR = (92, 98, 110); LY_ = (206, 210, 217); ROED = (214, 40, 36); LCDb = lambda f: skia.Color4f(f[0] / 255, f[1] / 255, f[2] / 255, 1)
NN = skia.SamplingOptions(skia.FilterMode.kNearest); MI = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); R = lambda x, y, b, h: skia.Rect.MakeXYWH(x, y, b, h)
# ---------------------------------------------------------------- fotoet i klodser. L = [(tid, foto, klodsernes størrelse, hvor længe det tager at hente)]
def _sk(I): return skia.Image.fromarray(np.ascontiguousarray(np.dstack([I[..., ::-1], np.full(I.shape[:2], 255, np.uint8)])), colorType=skia.kRGBA_8888_ColorType, copy=True)
@functools.lru_cache(None)
def _raa(n):
    if n == 'mix': a, b = (cv2.imread(f'{ROD}/foto_{q}.png').astype(f32) for q in ('bmw', 'benz')); return np.clip((a + b) / 2 * .92, 0, 255).astype(np.uint8)
    return cv2.imread(f'{ROD}/foto_{n}.png' if n in ('bmw', 'benz') else f'{ROD}/{n}.png')
@functools.lru_cache(None)
def kl(n, k, b=FB): I = _raa(n); h = b * I.shape[0] / I.shape[1]; return _sk(I) if k <= 1 else _sk(cv2.resize(I, (max(1, round(b / k)), max(1, round(h / k))), interpolation=cv2.INTER_AREA))
def klods(c, n, k, x, y, b, h, a=1.): p = skia.Paint(); a < 1 and p.setAlphaf(float(a)); c.drawImageRect(kl(n, k, b), R(x, y, b, h), MI if k <= 1 else NN, p)
E = [(-9, 'mix', 60, .1), (1.4, 'mix', 48, 3.4), (O_[26], 'bmw', 22, .20), (O_[28], 'benz', 22, .20), (11.0, 'mix', 40, 2.4), (20., 'mix', 34, 6.), (O_[126], 'bmw', 20, .25), (O_[131], 'mix', 30, .3), (O_[136], 'bmw', 13, .22), (O_[138], 'benz', 13, .22), (O_[149], 'bmw', 7, .22), (O_[151], 'benz', 7, .22), (O_[162], 'bmw', 1, .26), (O_[164], 'benz', 1, .26), (O_[175], 'bmw', 1, .20), (O_[177], 'benz', 1, .20), (O_[180] + .02, 'mix', 60, .32)]
def foto_(c, t):
    i = max(j for j in range(len(E)) if t >= E[j][0]); t0, n, k, d = E[i]; u = min(1., (t - t0 + 1 / 30) / d); g = E[i - 1] if i else E[0]
    if u < 1: klods(c, g[1], g[2], FX, FY, FB, FH)
    h = FH / max(1, round(FH / max(k, 12))); y = min(FH, math.ceil(u * FH / h) * h) if u < 1 else FH; c.save(); c.clipRect(R(FX, FY, FB, y)); klods(c, n, k, FX, FY, FB, FH); c.restore()
    if u < 1: c.drawRect(R(FX, FY + y - 2, FB, 2.4), farve(AMB)); c.drawRect(R(FX, FY + y, FB, 26), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, FY + y), skia.Point(0, FY + y + 26)], [0x70FFA41C, 0x00FFA41C])))
def siden(c, t):
    c.drawRect(R(-900, -900, 2600, 3200), farve((11, 13, 17))); rr(c, -400, -40, 1100, 46, 0, (26, 29, 35)); rr(c, 60, 10, 470, 36, 13, (12, 14, 18)); tx(c, 'bimmer-eller-benza', 78, 28, 12.5, (150, 158, 170), False)
    foto_(c, t); y = FY + FH + 34; X0, X1 = FX + 46, FX + FB - 46; tx(c, '1.000.000 kr.', X0, y, 27, AMB); tx(c, 'Volkan – Bimmer Eller Benza', X0, y + 20, 13.5, (226, 231, 238)); tr = t > O_[123] and t < O_[123] + .22; rr(c, X1 - 112, y - 22 + tr, X1, y + 14 + tr, 6, AMB if not tr else (255, 210, 130)); tx(c, 'Køb nu', X1 - 56, y + 1 + tr, 15, (20, 16, 8), just='m')
    for i, (a, b) in enumerate((('Årgang', '2024'), ('Kilometer', '0'), ('Leveringstid', 'Vi venter …'))): yy = y + 56 + 30 * i; rr(c, X0, yy + 10, X1, yy + 11, 0, (40, 44, 52)); tx(c, a, X0, yy, 13, (140, 148, 160), False); tx(c, b, X1, yy, 13, just='h')
# ---------------------------------------------------------------- vinduer
def pop(c, x, y, b, h, t, t0, t1=99.):
    """vinduet springer op på t0 og lukker på t1. Giver 0, når det er væk"""
    if t < t0 - .034 or t > t1 + .12: return 0
    k = float(tilbage((t - t0 + .034) / .16, 1.2)); a = 1 - float(ss(t1, t1 + .12, t)); s = (.82 + .18 * k) * (.92 + .08 * a); c.translate(x + b / 2, y + h / 2); c.scale(s, s); c.translate(-x - b / 2, -y - h / 2); return max(.001, min(1., (t - t0 + .034) / .07) * a)
def vindue(c, x, y, b, h, titel, bund=LY_, svarer=True):
    for i in range(9): rr(c, x - 9 + i, y - 3 + i, x + b + 9 - i, y + h + 15 - i, 14, (0, 0, 0), .075)
    rr(c, x, y, x + b, y + h, 7, bund); rr(c, x, y, x + b, y + 24, 7, (172, 178, 188) if svarer else (196, 199, 205)); rr(c, x, y + 14, x + b, y + 24, 0, (172, 178, 188) if svarer else (196, 199, 205)); tx(c, titel, x + 10, y + 16.5, 11, (50, 56, 66)); tx(c, '×', x + b - 11, y + 18, 16, (70, 76, 88), just='m')
def lagt(c, a): c.saveLayerAlpha(None, int(255 * min(1., a)))
def knap(c, s, x, y, b, h=23, f=AMB, tf=(30, 20, 4), nede=False): rr(c, x, y + nede, x + b, y + h + nede, 5, f if not nede else tuple(int(q * .72) for q in f)); tx(c, s, x + b / 2, y + h / 2 + 4.2 + nede, 11.5, tf, just='m')
def kryds(c, x, y, r=13): c.drawCircle(x, y, r, farve(ROED)); tx(c, '×', x, y + r * .58, r * 1.7, (255, 255, 255), just='m')
def flue(c, x, y, s, f=(30, 20, 4), st=2.4): p = farve(f); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st); p.setStrokeCap(skia.Paint.kRound_Cap); q = skia.Path(); q.moveTo(x - s, y); q.lineTo(x - s * .25, y + s * .75); q.lineTo(x + s, y - s * .8); c.drawPath(q, p)
def hjerte(c, x, y, r, f, st=0): q = skia.Path(); q.moveTo(x, y + r * .9); q.cubicTo(x - r * 1.7, y - r * .1, x - r * .95, y - r * 1.25, x, y - r * .4); q.cubicTo(x + r * .95, y - r * 1.25, x + r * 1.7, y - r * .1, x, y + r * .9); p = farve(f); st and (p.setStyle(skia.Paint.kStroke_Style), p.setStrokeWidth(st)); c.drawPath(q, p)
def hjul(c, cx, cy, r, t, navn, tekst=None, tekst2=None, a=1.):
    if a <= 0: return
    lagt(c, a); c.drawCircle(cx, cy, r * 2.1, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(cx, cy), r * 2.1, [0xF0060709, 0xD0060709, 0x00060709], [0, .62, 1]))); fase = math.floor(t / 1.2 * 12 + 1e-6) / 12
    for i in range(12): v = i / 12 * 2 * math.pi; k = (fase - i / 12) % 1; p = farve(AMB if k < .5 else (210, 216, 226), .10 + .90 * (1 - k) ** 2.2); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(r * .15); p.setStrokeCap(skia.Paint.kRound_Cap); c.drawLine(cx + r * .82 * math.sin(v), cy - r * .82 * math.cos(v), cx + r * 1.12 * math.sin(v), cy - r * 1.12 * math.cos(v), p)
    navn and MK.logo(c, navn, cx, cy, r * 1.05, farve='#eef2f8' if 'stjerne' in navn else None, skygge=None); tekst and tx(c, tekst, cx, cy + r * 1.62, r * .27, just='m'); tekst2 and tx(c, tekst2, cx, cy + r * 1.95, r * .20, (168, 176, 188), False, just='m'); c.restore()
# ---------------------------------------------------------------- scenerne
def s_mille(c, t):
    x, y, b, h = 196, 462, 208, 148; t1 = 5.40; c.save(); a = pop(c, x, y, b, h, t, O_[0] - .06, t1)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Drømmebilen'); m = O_[4]; k = float(ss(O_[0], m, t)); v = int(1000000 * (.62 * k + .3799 * k ** 3)); fejl = t >= m + .30; igen = t >= O_[9]; uge = t >= O_[10]
        if igen: k = float(ss(O_[9], O_[9] + .2, t)); v = int(999900 * (1 - k)) if not uge else 0
        s = f'{v:,}'.replace(',', '.') + ' kr.'
        if not fejl: tx(c, 'Sparer op …', x + 14, y + 44, 12, GR, False); tx(c, s, x + 14, y + 72, 25, BK)
        elif not igen: kryds(c, x + 27, y + 55); tx(c, 'Ramte ikke millen', x + 50, y + 52, 15, BK); tx(c, s, x + 50, y + 70, 12.5, GR, False)
        else: tx(c, 'Prøver igen' if not uge else 'Prøver igen ugen efter', x + 14, y + 44, 13, BK)
        if uge or igen:
            d = int(np.clip((t - O_[10]) / .115, 0, 7)) if uge else 0
            for i, s_ in enumerate('MTOTFLS'): xx = x + 14 + 26 * i; rr(c, xx, y + 54, xx + 23, y + 82, 4, AMB if i < d else (184, 189, 198)); tx(c, s_, xx + 11.5, y + 72.5, 13, (30, 20, 4) if i < d else (120, 126, 138), just='m')
        w = v / 1000000; rr(c, x + 14, y + 90, x + b - 14, y + 98, 4, (170, 176, 186)); w > .02 and rr(c, x + 14, y + 90, x + 14 + (b - 28) * w, y + 98, 4, AMB if not fejl or igen else ROED); (fejl and not uge) and knap(c, 'Prøv igen', x + b - 96, y + h - 36, 82, nede=O_[9] - .03 < t < O_[9] + .16); c.restore()
    c.restore()
def pose(c, x, y, s, i=0):
    """en lynlåspose: .zip"""
    rr(c, x, y, x + 20 * s, y + 24 * s, 2.5 * s, (236, 240, 246), .95); rr(c, x, y, x + 20 * s, y + 5 * s, 2 * s, (86, 94, 108)); [rr(c, x + (1.5 + 3 * j) * s, y + 1.6 * s, x + (3 + 3 * j) * s, y + 3.4 * s, .4, (236, 240, 246)) for j in range(6)]
    r = np.random.default_rng(i); [c.drawCircle(x + r.uniform(4, 16) * s, y + (22 - abs(r.normal(0, 4.2))) * s, r.uniform(1.6, 3.) * s, farve((150 + int(r.integers(0, 40)),) * 3)) for _ in range(16)]
def s_del(c, t):
    x, y, b, h = 338, 432, 206, 176; c.save(); a = pop(c, x, y, b, h, t, O_[12] - .08, 8.3)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Del'); T_ = [O_[14] - .02, O_[14] + .18, O_[15], O_[15] + .2]
        for i in range(4):
            q = t - T_[i]
            if q < 0: continue
            k = float(ud(q / .14)); yy = y + 31 + 27 * i + 5 * (1 - k); pose(c, x + 12, yy, .95, i); tx(c, f'pose_0{i + 1}.zip', x + 40, yy + 15.5, 13, BK, a=k); w = float(np.clip(q / .42, 0, 1))
            if w < 1: rr(c, x + 132, yy + 8, x + 192, yy + 14, 3, (170, 176, 186)); rr(c, x + 132, yy + 8, x + 132 + 60 * max(.12, w), yy + 14, 3, AMB)
            else: c.drawCircle(x + 184, yy + 11, 8, farve(AMB)); flue(c, x + 184, yy + 11, 3.6)
        g = t > O_[17] - .03; tx(c, 'Til:', x + 12, y + h - 13, 13, GR); g and (rr(c, x + 38, y + h - 29, x + 104, y + h - 7, 11, BK), tx(c, 'Gården', x + 71, y + h - 13.5, 12.5, (240, 242, 246), just='m')); knap(c, 'Del', x + b - 66, y + h - 31, 54, nede=O_[17] + .16 < t < O_[17] + .34); c.restore()
    c.restore()
@functools.lru_cache(None)
def _kort(): return _sk(cv2.imread(ROD + '/kort.png'))
def s_kort(c, t):
    x, y, b, h = 82, 560, 214, 186; c.save(); a = pop(c, x, y, b, h, t, O_[18] - .10, O_[23] - .10)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Kort'); X, Y, B, H_ = x + 4, y + 27, b - 8, h - 31; c.save(); c.clipRect(R(X, Y, B, H_)); k = float(ss(O_[18] - .1, O_[20] + .2, t)); s = .155 + .115 * k; im = _kort(); cx, cy = 645 + 75 * k, 500 + 25 * k; mx, my = X + B / 2, Y + H_ / 2 + 6; c.save(); c.translate(mx, my); c.scale(s, s); c.translate(-cx, -cy); c.drawImage(im, 0, 0, MI)
        for i, (x0, y0) in enumerate(((60, 250), (330, 900), (1000, 80))):                 # tre af drengene som prikker på kortet, på vej ind
            q = float(ss(O_[19] - .05 + .1 * i, O_[20] + .24 + .06 * i, t)); px, py = x0 + (690 + 34 * i - x0) * q, y0 + (505 + 26 * (i % 2) - y0) * q; r_ = 1 / s; c.drawCircle(px, py, 8.5 * r_, farve((255, 255, 255))); c.drawCircle(px, py, 6.6 * r_, farve((36, 40, 48))); f = F(8.5 * r_); w = 'KMS'[i]; c.drawString(w, px - f.measureText(w) / 2, py + 3.1 * r_, f, farve((255, 255, 255)))
        c.restore(); q = t - O_[22]
        if q > -.034:
            for i in range(7): xx = X + 8 + i * (B - 16) / 6; k = float(np.clip((q + .034 - .012 * i) / .13, 0, 1)) ** 1.6; yb = Y + H_ * k; c.drawRect(R(xx + 2, Y, 8, yb - Y), farve((0, 0, 0), .4)); c.drawRect(R(xx - 4, Y, 8, yb - Y), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(xx - 4, 0), skia.Point(xx + 4, 0)], [0xFF14161A, 0xFF7C828E, 0xFF14161A], [0, .35, 1])))
            z = float(tilbage((q + .02) / .16)); c.save(); c.translate(mx, Y + 27); c.scale(z, z); rr(c, -67, -13, 67, 13, 6, AMB); tx(c, 'Vestre Fængsel', 0, 5, 14.5, (30, 20, 4), just='m'); c.restore()
        c.restore(); c.restore()
    c.restore()
def s_filter(c, t):
    x, y, b, h = 326, 588, 210, 158; c.save(); a = pop(c, x, y, b, h, t, O_[29] - .10, 13.9)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Filter'); k = float(ss(O_[29], O_[31] + .12, t)); aar = int(round(1987 + 28 * k)); tx(c, 'Årgang efter', x + 14, y + 45, 12.5, GR, False); tx(c, str(aar), x + b - 14, y + 51, 26, BK, just='h'); xx = x + 14 + (b - 28) * (.06 + .70 * k); rr(c, x + 14, y + 62, x + b - 14, y + 68, 3, (170, 176, 186)); rr(c, xx, y + 62, x + b - 14, y + 68, 3, AMB); c.drawCircle(xx, y + 65, 8, farve(BK))
        for i, (s, t0) in enumerate((('1994  BMW 316i', O_[33]), ('1999  Mercedes C180', O_[34]))):
            yy = y + 98 + 25 * i; q = t - t0; g = float(ss(.16, .42, q)); w = float(np.clip((q + .02) / .12, 0, 1)); rr(c, x + 12 + 120 * g, yy - 14, x + b - 12 + 120 * g, yy + 7, 4, (188, 193, 201), 1 - g); n = tx(c, s, x + 20 + 120 * g, yy + 1, 13, BK, a=1 - g); w > 0 and rr(c, x + 17 + 120 * g, yy - 4.6, x + 17 + (n + 6) * w + 120 * g, yy - 2.4, 1, ROED, 1 - g)
        if t > O_[34] + .34: tx(c, '1.284 ældre biler er skjult', x + b / 2, y + 112, 13, GR, just='m')
        c.restore()
    c.restore()
def s_hus(c, t):
    x, y, b, h = 78, 410, 226, 206; c.save(); a = pop(c, x, y, b, h, t, O_[35] - .06, 16.7)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Nyt hus'); k = 1 if t >= O_[38] + .06 else 9 if t >= O_[38] - .06 else 18 if t >= O_[37] - .05 else 36; c.save(); c.clipRect(R(x + 4, y + 26, b - 8, 128)); s = 1 + .012 * (t - O_[38]); c.translate(x + b / 2, y + 90); c.scale(s, s); c.translate(-x - b / 2, -y - 90); klods(c, 'hus', k, x + 4, y + 22, b - 8, 139); c.restore(); tx(c, 'Køber', x + 12, y + 185, 13, GR, False)
        for i, s in enumerate(('Mor', 'Far')):
            q = t - O_[39] - .12 * i
            if q < 0: continue
            v = i == 0 and t > O_[41] - .03; f = AMB if v else (184, 189, 198); g = 1 if i == 0 else 1 - .65 * float(ss(O_[41], O_[41] + .2, t)); xx = x + 62 + 78 * i; z = float(tilbage((t - O_[41] + .03) / .16, 2.4)) if v else 1; c.save(); c.translate(xx + 34, y + 180); c.scale(.85 + .15 * z, .85 + .15 * z); rr(c, -35, -14, 35, 14, 14, f, g); tx(c, s, 0 if not v else -7, 5, 14, BK, a=g, just='m'); v and hjerte(c, 19, 0, 6.2, ROED); c.restore()
        c.restore()
    c.restore()
def s_hjaelp(c, t):
    x, y, b, h = 332, 418, 206, 172; c.save(); a = pop(c, x, y, b, h, t, O_[45] - .08, 18.7)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Hjælp'); s = 'far'[:int(np.clip((t - O_[47] + .05) / .09, 0, 3))]; rr(c, x + 12, y + 34, x + b - 12, y + 60, 13, (236, 238, 242)); tx(c, s or 'Søg efter hjælp', x + 24, y + 52, 14, BK if s else (150, 156, 168), bool(s)); (t * 2.5 % 1 < .5 and s) and rr(c, x + 26 + F(14).measureText(s), y + 40, x + 27.5 + F(14).measureText(s), y + 55, 0, BK)
        if O_[50] - .05 <= t < O_[53]:
            for i in range(3): c.drawCircle(x + b / 2 - 16 + 16 * i, y + 112, 4.5 if int(t / .1) % 3 == i else 3.2, farve(BK if int(t / .1) % 3 == i else (160, 166, 176)))
        elif t >= O_[53]: z = float(tilbage((t - O_[53] + .034) / .15)); c.save(); c.translate(x + b / 2, y + 104); c.scale(z, z); tx(c, '404', 0, 14, 47, BK, just='m'); c.restore(); tx(c, 'Far blev ikke fundet', x + b / 2, y + 146, 15.5, ROED, just='m')
        c.restore()
    c.restore()
def s_chat(c, t):
    x, y, b, h = 82, 566, 214, 204; c.save(); a = pop(c, x, y, b, h, t, O_[55] - .12, O_[75] + .05)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Beskeder', (24, 27, 33)); rr(c, x, y + 23, x + b, y + 50, 0, (34, 38, 46)); c.drawCircle(x + 20, y + 36.5, 9, farve((110, 117, 130))); tx(c, 'F', x + 20, y + 40.5, 11, (230, 234, 240), just='m'); tx(c, 'Far', x + 35, y + 35, 11.5); tx(c, 'Sidst set: aldrig', x + 35, y + 46, 9, (140, 148, 160), False)
        for i, (s, t0) in enumerate((('Far?', O_[56]), ('Jeg har brug for dig', O_[58]), ('Far??', O_[62]), ('Jeg har brug for dig', O_[63]))):
            q = t - t0
            if q < -.034: continue
            z = float(tilbage((q + .034) / .14)); w = F(13.5).measureText(s) + 22; yy = y + 58 + (0, 25, 72, 97)[i]; c.save(); c.translate(x + b - 10, yy + 11); c.scale(z, z); rr(c, -w, -11, 0, 11, 10, AMB); tx(c, s, -11, 4.6, 13.5, (30, 20, 4), just='h'); c.restore()
            if i % 2 and q > .22: tx(c, 'Ikke leveret', x + b - 28, yy + 35, 10.5, (255, 92, 84), just='h'); c.drawCircle(x + b - 17, yy + 31.5, 6, farve(ROED)); tx(c, '!', x + b - 17, yy + 35.5, 11, (255, 255, 255), just='m')
        c.restore()
    c.restore(); x, y, b, h = 94, 606, 190, 128; c.save(); a = pop(c, x, y, b, h, t, O_[66] - .04, O_[75] + .30)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Beskeder'); fj = t > O_[75] + .04
        if not fj: tx(c, 'Slet »Far«?', x + 14, y + 50, 19, BK); tx(c, 'Du har ikke brug for ham.', x + 14, y + 70, 12.5, GR, False); knap(c, 'Fortryd', x + 14, y + h - 35, 74, f=(184, 189, 198)); knap(c, 'Slet', x + b - 88, y + h - 35, 74, f=ROED, tf=(255, 255, 255), nede=t > O_[75] - .10)
        else: c.drawCircle(x + 34, y + 72, 15, farve(AMB)); flue(c, x + 34, y + 72, 7, st=3.4); tx(c, 'Far er slettet', x + 58, y + 77.5, 16, BK)
        c.restore()
    c.restore()
def s_gendan(c, t):
    for i, (dx, dy, t0, tk) in enumerate(((0, 0, O_[76] - .06, O_[79]), (14, 30, O_[83] - .05, O_[84]))):
        x, y, b, h = 334 + dx, 590 + dy, 190, 128; c.save(); a = pop(c, x, y, b, h, t, t0, 24.02 if i == 0 else 25.75)
        if a:
            lagt(c, a); vindue(c, x, y, b, h, 'Beskeder')
            if i == 0 and t > tk + .20: c.drawCircle(x + 34, y + 72, 15, farve(AMB)); flue(c, x + 34, y + 72, 7, st=3.4); tx(c, 'Far bliver væk', x + 58, y + 77.5, 16, BK); c.restore(); c.restore(); continue
            tx(c, 'Gendan »Far«?', x + 14, y + 49, 18, BK); s = t > O_[87] - .02 and i; tx(c, 'Spørg ikke igen' if i else 'Han kan stadig hentes frem.', x + (34 if i else 14), y + 70, 12.5, GR, False); i and (rr(c, x + 14, y + 58, x + 28, y + 72, 3, AMB if s else (236, 238, 242)), rr(c, x + 14, y + 58, x + 28, y + 72, 3, GR, 1, 1.2), s and flue(c, x + 21, y + 65, 4)); knap(c, 'Gendan', x + 14, y + h - 35, 74, f=(184, 189, 198)); knap(c, 'Nej', x + b - 88, y + h - 35, 74, nede=tk - .03 < t < tk + .18); c.restore()
        c.restore()
def _boern(c, x, y, s, k):
    """barnets tegning: far, barn og sol i farvekridt"""
    r = np.random.default_rng(4); c.save(); c.translate(x, y); c.scale(s, s); L = [((255, 164, 28), [(62, 14), (68, 9), (74, 14), (68, 20), (62, 14)]), ((60, 64, 74), [(24, 24), (30, 30), (24, 36), (18, 30), (24, 24)]), ((60, 64, 74), [(24, 36), (24, 58), (16, 74)]), ((60, 64, 74), [(24, 58), (32, 74)]), ((60, 64, 74), [(12, 46), (24, 42), (42, 54)]), ((214, 40, 36), [(50, 46), (55, 51), (50, 56), (45, 51), (50, 46)]), ((214, 40, 36), [(50, 56), (50, 66), (45, 75)]), ((214, 40, 36), [(50, 66), (55, 75)]), ((214, 40, 36), [(42, 54), (50, 60), (60, 56)]), ((90, 130, 90), [(4, 76), (40, 78), (78, 75)])]
    n = max(1, int(len(L) * k + .99))
    for f, P in L[:n]:
        for j in range(2): q = skia.Path(); Q = [(a + r.normal(0, .6), b + r.normal(0, .6)) for a, b in P]; q.moveTo(*Q[0]); [q.lineTo(*a) for a in Q[1:]]; p = farve(f, .75); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(2.6); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(q, p)
    c.restore()
def _ring(c, x, y, s): p = farve(AMB); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(5 * s); c.drawCircle(x, y + 8 * s, 17 * s, p); q = skia.Path(); [(q.moveTo if i == 0 else q.lineTo)(x + a * s, y + b * s) for i, (a, b) in enumerate(((-12, -20), (-7, -27), (7, -27), (12, -20), (0, -7)))]; q.close(); c.drawPath(q, farve((250, 252, 255))); r = farve((120, 128, 142)); r.setStyle(skia.Paint.kStroke_Style); r.setStrokeWidth(1.4 * s); c.drawPath(q, r); c.drawLine(x - 12 * s, y - 20 * s, x + 12 * s, y - 20 * s, r)
def s_fav(c, t):
    x, y, b, h = 82, 408, 214, 184; c.save(); a = pop(c, x, y, b, h, t, O_[88] - .10, 28.5)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Favoritter'); q = t - O_[92]; k = float(np.clip((q + .034) / .1, 0, 1)); z = 1 + .35 * math.exp(-max(0, q) * 7) * (q > -.034) + .06 * math.exp(-5 * ((t - .2) % .6)); hjerte(c, x + 27, y + 44, 11 * z, ROED if k else GR, 0 if k else 2.2); tx(c, 'Lær at elske', x + 48, y + 49, 14.5, BK)
        for i, (s, t0) in enumerate((('Mit barn', O_[94]), ('Viv', O_[96]))):
            xx = x + 12 + 98 * i; rr(c, xx, y + 64, xx + 92, y + 172, 6, (186, 191, 200)); q = t - t0
            if q < -.034: continue
            z = float(tilbage((q + .034) / .16)); c.save(); c.translate(xx + 46, y + 118); c.scale(z, z); rr(c, -46, -54, 46, 54, 6, (244, 243, 238)); _boern(c, -37, -52, .92, np.clip((q + .05) / .3, 0, 1)) if i == 0 else _ring(c, 0, -10, 1.15); tx(c, s, 0, 46, 13.5, BK, just='m'); c.restore()
        c.restore()
    c.restore()
FEJL = [O_[97] - .02, O_[98], O_[99], O_[100], O_[101], O_[101] + .2, O_[102], O_[102] + .22] + [O_[102] + .42 + .045 * i for i in range(12)]
def s_fejl(c, t):
    if t < FEJL[0] or t > O_[111] + .1: return
    n = sum(t >= q for q in FEJL); d = O_[110] < t; lagt(c, 1 - float(ss(O_[111] - .12, O_[111] + .06, t)))
    for i in range(n): u = i if i < 8 else 8 + (i - 8); x, y = 246 + 6.6 * u, 424 + 13.5 * u; c.save(); k = float(tilbage((t - FEJL[i] + .034) / .12)) if i < 8 else 1; c.translate(x + 80, y + 40); c.scale(.85 + .15 * k, .85 + .15 * k); c.translate(-x - 80, -y - 40); vindue(c, x, y, 164, 86, 'Fejl' if not d else 'Fejl (svarer ikke)', svarer=not d); kryds(c, x + 27, y + 54); tx(c, 'Modgang', x + 50, y + 52, 17, BK if not d else (120, 124, 132)); tx(c, f'nr. {i + 1}', x + 50, y + 69, 12, GR, False); c.restore()
    c.restore()
def s_biler(c, t):
    x, y, b, h = 78, 408, 224, 200; c.save(); a = pop(c, x, y, b, h, t, O_[111] - .06, 35.2)
    if a:
        lagt(c, a); vindue(c, x, y, b, h, 'Dine biler'); P = [(x + 12, y + 32), (x + 116, y + 32), (x + 12, y + 114), (x + 116, y + 114)]; TT = [O_[114] - .06, O_[114] + .05, O_[114] + .16, O_[120]]
        for i in range(4):
            q = t - TT[i]; xx, yy = P[i]
            if q < -.034: continue
            z = float(tilbage((q + .034) / .14)); c.save(); c.translate(xx + 48, yy + 33); c.scale(z, z); c.translate(-48, -33); im = ('bil1', 'bil3', 'bil4', 'bil1')[i]; c.save(); c.clipRRect(skia.RRect.MakeRectXY(R(0, 0, 96, 60), 4, 4), True); klods(c, im, 1 if i < 3 else 5, 0, -2, 96, 64); c.restore()
            v = i == 0 and t > O_[115] - .05; (v or i == 3) and rr(c, -1, -1, 97, 61, 5, AMB, 1, 3); tx(c, ('din bil', 'bil 2', 'bil 3', 'din bil – kopi')[i], 48, 73, 11, BK, just='m'); c.restore()
        if O_[115] <= t < O_[120]:                              # højreklik: kopiér, sæt ind
            z = float(tilbage((t - O_[115] + .034) / .12)); c.save(); c.translate(x + 62, y + 64); c.scale(z, z); [rr(c, -4 + i, 1 + i, 104 - i, 58 - i, 7, (0, 0, 0), .12) for i in range(4)]; rr(c, 0, 0, 98, 50, 5, (240, 242, 246)); s = t > O_[117]; rr(c, 3, 3 + 22 * s, 95, 25 + 22 * s, 4, AMB); tx(c, 'Kopiér', 12, 18.5, 13, BK); tx(c, 'Sæt ind', 12, 40.5, 13, BK); c.restore()
        c.restore()
    c.restore()
def s_kurv(c, t):
    x, y, b, h = 344, 690, 192, 104; c.save(); a = pop(c, x, y, b, h, t, O_[124] - .02, O_[127] + .10)
    if a: lagt(c, a); vindue(c, x, y, b, h, 'Kurv'); tx(c, 'Kun 1 bil', x + 14, y + 52, 21, BK); q = t > O_[126] - .03; tx(c, 'Grund: at outshine ham', x + 14, y + 72, 12, GR, False); q and (c.drawCircle(x + b - 26, y + 48, 14, farve(AMB)), flue(c, x + b - 26, y + 48, 6.4, st=3.2)); c.restore()
    c.restore()
def lysstyrke(t): return float(ss(O_[129] - .05, O_[129] + .5, t) * (1 - ss(37.5, 38.0, t)))
def s_lys(c, t, cx, cy):
    a = float(ss(O_[127], O_[127] + .12, t) * (1 - ss(37.25, 37.45, t)))
    if a <= 0: return
    k = lysstyrke(t); x, y, b = cx - 105, cy + 118, 210; lagt(c, a); [rr(c, x - 8 + i, y - 4 + i, x + b + 8 - i, y + 58 - i, 14, (0, 0, 0), .09) for i in range(8)]; rr(c, x, y, x + b, y + 48, 12, (30, 34, 41)); tx(c, 'Lysstyrke', x + 44, y + 19, 12); tx(c, f'{int(20 + 80 * k)} %', x + b - 14, y + 19, 12, AMB, just='h'); c.drawCircle(x + 23, y + 24, 6, farve(AMB))
    for i in range(8): v = i * math.pi / 4; p = farve(AMB); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(2.2); p.setStrokeCap(skia.Paint.kRound_Cap); r = 9.5 + 2.5 * k; c.drawLine(x + 23 + 9.3 * math.cos(v), y + 24 + 9.3 * math.sin(v), x + 23 + (r + 1) * math.cos(v), y + 24 + (r + 1) * math.sin(v), p)
    rr(c, x + 44, y + 29, x + b - 14, y + 36, 3.5, (78, 84, 96)); xx = x + 44 + (b - 58) * (.2 + .8 * k); rr(c, x + 44, y + 29, xx, y + 36, 3.5, AMB); c.drawCircle(xx, y + 32.5, 7.5, farve((250, 252, 255))); c.restore()
def s_vent(c, t):
    for i, a, b_, navn, s, s2, w in ((141, O_[139] + .30, O_[146] - .20, 'mercedes-stjerne', '44 %', 'Resterende tid: 7 år', O_[144]), (154, O_[152] + .34, O_[159] - .10, 'bmw', '99 %', 'Stadig 99 %', O_[157])): hjul(c, 310, 592, 50, t, navn, f'Indlæser … {s}', s2 if t >= w - .03 else None, float(ss(a, a + .14, t) * (1 - ss(b_ - .12, b_, t))))
    a = float(max(1 - ss(.36, .50, t), ss(O_[180], O_[180] + .12, t))); hjul(c, 300, 524, 46, t, None, 'Indlæser …' , None, a)
def s_solgt(c, t):
    q = t - O_[167]
    if q > -.034 and t < O_[180] + .05:
        z = 1 + 1.3 * (1 - float(ud((q + .034) / .12))); c.save(); c.translate(310, 566); c.rotate(-11); c.scale(z, z); [rr(c, -150 + i, -45 + i, 154 - i, 53 - i, 8, (0, 0, 0), .10) for i in range(6)]; rr(c, -146, -44, 146, 44, 5, AMB, min(1., (q + .05) / .05)); rr(c, -139, -37, 139, 37, 3, (30, 20, 4), .9, 3); tx(c, 'SOLGT', 0, 25.5, 71, (30, 20, 4), just='m'); c.restore()
def s_slut(c, t):
    for i, (s, s2) in enumerate((('LIKE', 'hvis den ramte'), ('FØLG', 'for mere'), ('SKRIV', 'hvad du synes'))):
        q = t - (O_[170] + .02 + .30 * i)
        if q < -.034 or t > O_[180] + .03 + .03 * i: continue
        z = float(tilbage((q + .034) / .16)); y = 652 + 44 * i; c.save(); c.translate(310, y + 18); c.scale(z, z); [rr(c, -128 + j, -18 + j, 128 - j, 26 - j, 10, (0, 0, 0), .10) for j in range(6)]; v = q > .42; rr(c, -124, -19, 124, 19, 8, AMB if v else (36, 40, 48)); f = (30, 20, 4) if v else (240, 243, 248); x = -100
        if i == 0: hjerte(c, x, 0, 11 * (1 + .3 * math.exp(-max(0., q - .42) * 9) * v), ROED if v else f, 0 if v else 2.6)
        elif i == 1:
            if v: flue(c, x, 0, 8, f, 3.6)
            else: rr(c, x - 9, -1.7, x + 9, 1.7, 1, f); rr(c, x - 1.7, -9, x + 1.7, 9, 1, f)
        else: rr(c, x - 11, -9, x + 11, 6, 4, f); p = skia.Path(); p.moveTo(x - 6, 4); p.lineTo(x - 7, 12); p.lineTo(x + 2, 5); p.close(); c.drawPath(p, farve(f)); [c.drawCircle(x - 5 + 5 * j, -1.5, 1.4, farve(AMB if v else (36, 40, 48))) for j in range(3)]
        b = tx(c, s, -78, 8, 22.5, f); tx(c, s2, -78 + b + 9, 7, 14.5, f, False); c.restore()
# musen: (tid, x, y)
MU = [(0, 330, 640), (O_[5], 330, 640), (O_[9] - .05, 352, 586), (4.6, 356, 592), (O_[12], 470, 560), (O_[17] + .14, 512, 592), (O_[18], 300, 660), (O_[22], 292, 736), (O_[29], 372, 654), (O_[31] + .12, 480, 654), (O_[34], 500, 706), (O_[35], 200, 600), (O_[41] - .04, 170, 594), (O_[44] + .3, 180, 602), (O_[46], 400, 468), (O_[53], 440, 540), (O_[55], 262, 742), (O_[66], 262, 742), (O_[75] - .1, 238, 715), (O_[76], 440, 740), (O_[79] - .03, 484, 698), (O_[83], 490, 720), (O_[84] - .02, 500, 728), (O_[87] - .04, 370, 686), (O_[88], 260, 560), (O_[92] - .03, 111, 454), (O_[96], 246, 530), (O_[97], 380, 560), (O_[103], 420, 700), (O_[110], 330, 690), (O_[111], 250, 560), (O_[115] - .03, 138, 470), (O_[117] - .03, 158, 482), (O_[118], 168, 504), (O_[121], 400, 800), (O_[123] - .03, 452, 832), (O_[126], 520, 742), (O_[129] - .06, 292, 0), (O_[129] + .5, 380, 0), (38.2, 460, 760), (O_[159], 470, 900), (O_[170], 400, 676), (O_[170] + .42, 372, 674), (O_[170] + .74, 376, 719), (O_[170] + 1.04, 380, 763), (54., 392, 776), (T, 330, 640)]
def mus(c, t, cy):
    i = max(j for j in range(len(MU)) if t >= MU[j][0]); a, b = MU[i], MU[min(i + 1, len(MU) - 1)]; d = min(.42, max(.05, b[0] - a[0])); k = float(ss(b[0] - d, b[0], t)); g = lambda q: q[2] or cy + 118 + 32; x, y = a[1] + (b[1] - a[1]) * k, g(a) + (g(b) - g(a)) * k + 10 * math.sin(math.pi * k)
    for tk in (O_[9], O_[17] + .16, O_[41], O_[75] - .08, O_[79], O_[84], O_[87], O_[92], O_[115], O_[118], O_[123], O_[170] + .44, O_[170] + .74, O_[170] + 1.04):
        q = t - tk
        if 0 <= q < .24: p = farve(AMB, 1 - q / .24); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(2.4); c.drawCircle(x, y, 4 + 70 * q, p)
    if O_[110] < t < O_[111] - .1:                                    # hovedet er lamt: musen trækker et spor efter sig
        for j in range(7, 0, -1): u = t - j * .06; pil(c, x + 26 * math.sin(3.1 * u) - 14 * j * .35, y + 20 * math.cos(2.3 * u), 1.15) if j else None
    pil(c, x, y, 1.15)
def alt(c, t, cx, cy):
    siden(c, t); s_kort(c, t); s_mille(c, t); s_del(c, t); s_filter(c, t); s_hus(c, t); s_hjaelp(c, t); s_chat(c, t); s_gendan(c, t); s_fav(c, t); s_fejl(c, t); s_biler(c, t); s_kurv(c, t); s_vent(c, t); s_solgt(c, t); s_slut(c, t); s_lys(c, t, cx, cy)
    not (39.6 < t < 47.4) and mus(c, t, cy)
