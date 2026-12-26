"""KLIPPET UD: Artigeardit & KESI - Er Her. python3 film.py stil MAPPE/ n1 n2 ...  |  film.py del a b ud.mp4"""
import sys, subprocess, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from hul import *
from hul import _XY
import skia
HER = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(HER + '/ord.json')); ORD, LI, T = D['ord'], D['linje'], D['T']; Q = .6
ot = lambda l, i=0: ORD[LI[l] + i][1]; cache = functools.lru_cache(None); en = functools.lru_cache(1)
puls = lambda t, k=9.: math.exp(-k * (t % Q))
glat = lambda t, a, b: blod(d_(t, a, b))
# ------------------------------------------------------------ fotos -> print
def uds(n, cx, cy, b, rot=0., sp=False, m='f', w=BW, h=BH):
    f = f'{ROD}/{m}/{n}'; f = next(q for q in (f + '.jpg', f + '.png', f'{ROD}/r/{n}.jpg') if os.path.exists(q)); return udsnit(laes(f), cx, cy, b, w, h, rot, sp)
def P(n, cx, cy, b, rot=0., sp=False, w=BW, h=BH, **k): return sorthvid(uds(n, cx, cy, b, rot, sp, 'f', w, h), **k)
def F(n, cx, cy, b, rot=0., sp=False, w=BW, h=BH, **k): return farve(uds(n, cx, cy, b, rot, sp, 'f', w, h), **k)
def AL(n, cx, cy, b, rot=0., sp=False, w=BW, h=BH): return uds(n, cx, cy, b, rot, sp, 'a', w, h)[..., 0].astype(f32) / 255
def PK(n, pts, cx, cy, b, rot=0., sp=False, w=BW, h=BH):
    """et punkt i fotoets egne pixels -> printets pixels"""
    hh, ww = laes(f'{ROD}/f/{n}.jpg').shape[:2]; z = b * ww / W; M = m3(flyt(w / 2, h / 2), drej(rot), skal(-1 / z if sp else 1 / z, 1 / z), flyt(-cx * ww, -cy * hh)); p = np.c_[np.float64(pts), np.ones(len(pts))] @ M.T; return p[:, :2]
def KH(m, eps=5.5, ud_=0, n=1): return Hul(saks(m, eps, ud_, n)[1], m.shape)
SK_ = lambda x, y: (x + MARG, y + MARG)
def kam(t, a, b, z=(1.03, 1.08), x=(0, 0), y=(0, 0), rot=0., slag=1.):
    u = (t - a) / (b - a); s = math.exp(-13 * max(0., t - a)) * slag * (t >= a - 1e-6); return Kam(mix(z[0], z[1], u) + .045 * s + .009 * puls(t), mix(x[0], x[1], u) + 7 * math.sin(t * 1.3) + 14 * s, mix(y[0], y[1], u) + 6 * math.sin(t * 1.7 + 1) - 10 * s, rot + .30 * math.sin(t * 1.1 + a) + 1.1 * s * (1 if int(a * 10) % 2 else -1))
def lampe(t, x=230, y=170, k=1.): return Lampe(x + 60 * math.sin(t * .7), y + 40 * math.sin(t * .9 + 1), k * (1 + .05 * puls(t, 6)))
def fald(v, I, h, t, t0, seed=1, vx=None, op=420., g=5200., rz=None, **k):
    """stykket slipper papiret og falder ud mod os og ned"""
    u = t - t0
    if u < 0 or u > 1.1: return v
    r = np.random.default_rng(seed); s = r.choice((-1, 1)); vx = vx if vx is not None else r.uniform(120, 330) * s; e = min(1, u / .10); return v.stykke(I, h, vx * u, .5 * g * u * u - op * u, rx=r.uniform(50, 110) * u ** 1.25 * -1, ry=r.uniform(60, 130) * u ** 1.15 * s, rz=(r.uniform(16, 44) * s if rz is None else rz) * u, hoejde=60 * e + 420 * u, slor=max(0, (g * u - op) / 30 * .5), **k)
def glod_i(t, t0): return .55 + .9 * math.exp(-5 * max(0, t - t0))
# ------------------------------------------------------------ loese ting
def _om(n, px, py, sx, sy, sk, sp=False):
    """udsnittet, hvor fotoets pixel (px, py) staar paa skaermens (sx, sy), og sk skaermpixels er én fotopixel"""
    f = f'{ROD}/f/{n}.jpg'; hh, ww = laes(f if os.path.exists(f) else f'{ROD}/r/{n}.jpg').shape[:2]; return (px - (sx - 540) / sk * (-1 if sp else 1)) / ww, (py - (sy - 960) / sk) / hh, W / sk / ww
def Fom(n, px, py, sx, sy, sk, sp=False, **k): return F(n, *_om(n, px, py, sx, sy, sk, sp), sp=sp, **k)
@cache
def _bagtaeppe(sx, sy): Y, X = np.mgrid[0:BH, 0:BW].astype(f32); d = np.hypot(X - MARG - sx, (Y - MARG - sy) * .85) / 900; g = np.exp(-d * d * 1.3) * (.72 + .5 * lys.stoej(BW, BH, 420, 8, 3)); return g[..., None] * f32((1., .56, .17)) * 250
def person(n, px, py, sx, sy, sk, sp=False, varm=.10, lys_=1.1, maet=.95, bag=1.):
    """rapperens eget foto i farver, med baggrunden farvet om til lampens rav (saa blaa studier og bogstaver paa coveret ikke fylder)"""
    q = _om(n, px, py, sx, sy, sk, sp); I = F(n, *q, sp=sp, varm=varm, lys_=lys_, maet=maet).astype(f32); a = cv2.GaussianBlur(cv2.erode(AL(n, *q, sp=sp), np.ones((5, 5), f32)), (0, 0), 1.6)[..., None]; return np.clip(I * a + _bagtaeppe(sx, sy) * bag * (1 - a), 0, 255).astype(np.uint8)
@cache
def mus_():
    I, a = laes(ROD + '/f/mus1.jpg'), laes(ROD + '/a/mus1.png')[..., 0].astype(f32) / 255; y, x = np.where(a > .4); q = (slice(y.min() - 14, y.max() + 14), slice(x.min() - 14, x.max() + 14)); a = a[q]; s = 380. / a.shape[1]; I = cv2.resize(I[q], None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); a = cv2.resize(a, (I.shape[1], I.shape[0]), interpolation=cv2.INTER_CUBIC)
    ud_ = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))), (0, 0), 1); g = (I.astype(f32) @ f32((.34, .5, .16)))[..., None] * f32((1.15, 1.0, .80)); I = np.clip(g * a[..., None] + 238 * (1 - a[..., None]), 0, 255).astype(np.uint8); return I, np.clip(ud_, 0, 1)
@cache
def saks_():
    """fotoet af saksen delt i to halvdele: oejet i den ene side hoerer til bladet i den anden. Omdrejningen er skruen (470, 785)"""
    I = laes(ROD + '/f/saks.jpg'); hh, ww = I.shape[:2]; g = I.astype(f32).mean(2); X = np.arange(ww)[None, :].repeat(hh, 0); Y = np.arange(hh)[:, None].repeat(ww, 1)
    a = laes(ROD + '/a/saks.png')[..., 0].astype(f32) / 255; a[g > 165] = 0; a = cv2.GaussianBlur(a, (0, 0), .8); r = []
    for v in (0, 1):
        m = np.where(Y < 690, (X < 468) if v == 0 else (X >= 468), 1.).astype(f32); k = I
        if v: M = f32([[-1, 0, 2 * 470], [0, 1, 0]]); b = cv2.warpAffine(a, M, (ww, hh)); bI = cv2.warpAffine(I, M, (ww, hh), borderValue=(20, 20, 24)); nede = (Y >= 690).astype(f32); al = np.where(nede > 0, b, a * m); k = np.where(nede[..., None] > 0, (bI * .72).astype(np.uint8), I)
        else: al = a * m
        k = k.astype(f32); k = np.clip((k.mean(2, keepdims=True) * .75 + k * .25) * 1.45 + 16, 0, 255).astype(np.uint8); r.append((k, al))
    return r
def saks_paa(v, sp, t, l=1000., ind_=1.):
    """saksen med spidsen ved klippestedet sp = (punkt i printet, retning)"""
    if sp is None: return v
    p, d = sp; g = math.degrees(math.atan2(d[1], d[0])); g = g - 90; o = 9 * abs(math.sin(t * 21)) + 1.5; s = l / 1300.; c, si = math.cos(math.radians(g)), math.sin(math.radians(g)); ud_ = (1 - ind_) * 1500
    for (I, a), sg in zip(saks_()[::-1], (1, -1)):
        M = flyt(p[0] - MARG, p[1] - MARG) @ drej(g) @ flyt(0, -40 * s - ud_) @ skal(s) @ flyt(0, -(1385 - 785)) @ drej(o * sg) @ flyt(-470, -785); v.ting(I, a, M, 120, 1.15, .5)
    return v
@functools.lru_cache(8)
def iph_(pct, lyn=1):
    import udklip as U; S = skia.Surface(760, 1330); c = S.getCanvas(); c.clear(0)
    def sk(c, w, h):
        c.drawRect(skia.Rect.MakeWH(w, h), skia.Paint(Color=0xFF050607)); g = 0xFF35D05A; p = skia.Paint(AntiAlias=True, Color=0xFF1B2A1F, Style=skia.Paint.kStroke_Style, StrokeWidth=20); c.drawCircle(w / 2, 420, 118, p); p = skia.Paint(AntiAlias=True, Color=g, Style=skia.Paint.kStroke_Style, StrokeWidth=20, StrokeCap=skia.Paint.kRound_Cap); c.drawArc(skia.Rect.MakeXYWH(w / 2 - 118, 302, 236, 236), -90, 3.6 * pct, False, p)
        f = skia.Font(lys._tf('inter-600'), 62); s = f'{pct} %'; c.drawString(s, w / 2 - f.measureText(s) / 2, 442, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); q = skia.Path(); [q.moveTo(w / 2 + 8, 590), q.lineTo(w / 2 - 26, 640), q.lineTo(w / 2 - 3, 640), q.lineTo(w / 2 - 10, 684), q.lineTo(w / 2 + 26, 628), q.lineTo(w / 2 + 3, 628), q.close()]; c.drawPath(q, skia.Paint(AntiAlias=True, Color=g))
    U.iphone(c, 380, 665, 1240, sk, skygge=None); q = S.toarray(colorType=skia.kRGBA_8888_ColorType); a = q[..., 3].astype(f32) / 255; return np.clip(q[..., :3] / np.maximum(a[..., None], 1e-3), 0, 255).astype(np.uint8), a
exec(open(HER + '/scener.py').read())
exec(open(HER + '/tekst.py').read())
# ------------------------------------------------------------ overgange: hele det gamle billede er selv et papirfoto
def kort(L0, L1, M, al=1., hoejde=120., kant=True):
    """billedet L1 som et foto (3x3 i skaermens koordinater) oven paa L0"""
    a = cv2.warpPerspective(np.ones((H, W), f32), M, (W, H), flags=cv2.INTER_LINEAR); q = cv2.warpPerspective(L1, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); d = 14 + hoejde * .3; S = lys.skygge_af(a, d * .5, d, 8 + hoejde * .14, .62); hv = np.clip(a - cv2.erode(a, np.ones((9, 9), f32)), 0, 1) if kant else 0 * a; q = q * (1 - hv[..., None]) + hv[..., None] * f32((.72, .70, .66)); return (L0 * S[..., None]) * (1 - a[..., None]) + q * a[..., None]
om_ = lambda M, x=W / 2, y=H / 2: flyt(x, y) @ M @ flyt(-x, -y)
def Lys(i, t): a, b, f, *_ = SC[i]; return f(t)
def overgang(i, t):
    """SC[i] = (start, slut, scene, overgang til den naeste, varighed)"""
    a, b, f, ov, d = SC[i]; n = (i + 1) % len(SC)
    if ov == 'slam' and t > b - d:                                                  # det naeste foto bliver smidt ovenpaa og rammer paa slaget
        u = (t - (b - d)) / d; e = u ** 1.7; s = 1 if i % 2 else -1; L1 = SC[n][2](b if n else 0.); return kort(f(t), L1, om_(flyt(s * 260 * (1 - e), -420 * (1 - e)) @ drej(s * 13 * (1 - e)) @ skal(1.75 - .75 * e)), hoejde=700 * (1 - e) + 10)
    if i and t < a + SC[i - 1][4]:
        o, d = SC[i - 1][3], SC[i - 1][4]; g = SC[i - 1][2]; u = (t - a) / d
        if o == 'traek': e = u ** 2; s = 1 if i % 2 else -1; return kort(f(t), g(a - 1 / 30), om_(flyt(s * 1500 * e, -160 * e) @ drej(s * 16 * e) @ skal(1 + .10 * math.sin(math.pi * min(1, u * 1.5)))), hoejde=60 + 500 * u)
        if o == 'ned': e = u ** 1.8; return kort(f(t), g(a - 1 / 30), om_(flyt(60 * e, 2300 * e) @ drej(-9 * e) @ skal(1 + .12 * u)), hoejde=60 + 600 * u)
        if o == 'klip':                                                            # klippet over paa skraa: de to halvdele falder hver sin vej
            L0, L1 = f(t), g(a - 1 / 30); X, Y = _XY(); m = np.clip((Y - (820 + .34 * (X - 540))) / 2 + .5, 0, 1)
            for hv, sg in ((m, 1), (1 - m, -1)):
                e = u ** 1.6; M = om_(flyt(sg * 240 * e, sg * 1500 * e + (0 if sg > 0 else 120 * e)) @ drej(sg * 20 * e) @ skal(1 + .10 * u)); q = cv2.warpPerspective(L1, M, (W, H), borderMode=cv2.BORDER_REPLICATE); al = cv2.warpPerspective(hv, M, (W, H)); L0 = L0 * lys.skygge_af(al, 24, 50 + 90 * u, 20 + 40 * u, .6)[..., None]; er = np.clip(al - cv2.erode(al, np.ones((9, 9), f32)), 0, 1)[..., None]; q = q * (1 - er) + er * .74; L0 = L0 * (1 - al[..., None]) + q * al[..., None]
            return L0
        if o == 'vend':                                                            # fotoet bliver vendt om i haanden
            x = math.cos(math.pi * min(1, blod(u))); L1 = g(a - 1 / 30) if x > 0 else f(t); R, nz = rum(0, 180 * blod(u) - (0 if x > 0 else 180), 0, 1700.); return kort(f(t) * .22, L1, om_(R @ skal(1 - .10 * math.sin(math.pi * u))), hoejde=300) if u < .96 else f(t)
    return f(t)
def billede_L(t):
    t = t % T; i = max(k for k in range(len(SC)) if SC[k][0] <= t + 1e-6); return overgang(i, t)
def faerdig(L, t):
    u = L[190:660:3, 60:1020:3]; g = float(np.percentile(u @ f32((.3, .59, .11)), 74)); k = min(1., .115 / max(g, 1e-4))
    if k < 1: Y = _XY()[1][:, :1]; L = L * (1 - (1 - k) * blod_(np.clip((790 - Y) / 330, 0, 1)))[..., None]
    I = lys.fremkald(L, t, eks=1.14, vig=.70, korn=.036, gloed=.11, sort=.012); I = lys.skrift(I, LINJER, t, skygge=.85, falm=.07); I = lys.maerkat(I, 'POV: hun har klippet de andre ud', t); return lys.vandmaerke(I)
blod_ = lambda x: x * x * (3 - 2 * x)
def ramme(t): return faerdig(billede_L(t), t % T)
def billede(n): return (np.clip(ramme(n / FPS), 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__' and len(sys.argv) > 1:
    m = sys.argv[1]
    if m == 'stil':
        for n in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}{int(n):04d}.png', cv2.resize(billede(int(n)), (270, 480), interpolation=cv2.INTER_AREA))
    elif m == 'del':
        a, b, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(billede(i).tobytes())
        p.stdin.close(); p.wait()
