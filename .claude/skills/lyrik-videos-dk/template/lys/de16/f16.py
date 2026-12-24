"""Fælles værktøj til de 16 klip på cirka 10 sekunder, hvert bygget efter én af brugerens 16 referencer. Lærred 1080 x 1920, 30 billeder i sekundet.
Et klip er en fil med  billede(n) -> BGR uint8  og nederst  koer(billede, N).  Ordtider og længde: klip.json  (laes('r01')).
    python3 r01_steppers.py stil MAPPE/ 0 40 80      små prøvebilleder        python3 r01_steppers.py del 0 75 ud.mp4       en bid af filmen"""
import sys, os, json, numpy as np, cv2, skia
from functools import lru_cache
f32 = np.float32; W, H = 1080, 1920; HER = os.path.dirname(os.path.abspath(__file__)); TING = os.path.join(HER, '..', '..', 'ting'); TTF = os.path.join(TING, 'ttf'); sys.path.insert(0, TING); ROD = os.environ.get('ROD', '.') + '/'
cv2.setNumThreads(2); CAP = .73      # Antons versalhøjde i forhold til skriftstørrelsen
def ss(a, b, x): x = np.clip((x - a) / (b - a + 1e-9), 0, 1); return x * x * (3 - 2 * x)
def ud(k): k = np.clip(k, 0, 1); return 1 - (1 - k) ** 3
def tilbage(k, o=1.6): k = np.clip(k, 0, 1) - 1; return 1 + (o + 1) * k ** 3 + o * k * k
def hx(s): s = s.lstrip('#'); return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
def P(f, a=1., st=None, sloer=0., **k):
    f = hx(f) if isinstance(f, str) else f; p = skia.Paint(Color4f=skia.Color4f(f[0] / 255, f[1] / 255, f[2] / 255, float(np.clip(a, 0, 1))), AntiAlias=True, **k)
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if sloer: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sloer))
    return p
def R(x0, y0, x1, y1): return skia.Rect.MakeLTRB(x0, y0, x1, y1)
def RR(x0, y0, x1, y1, r): return skia.RRect.MakeRectXY(R(x0, y0, x1, y1), r, r)
def sti(p, luk=True):
    q = skia.Path(); q.moveTo(*map(float, p[0])); [q.lineTo(*map(float, a)) for a in p[1:]]; luk and q.close(); return q
def blod(p, luk=True):
    """blød kurve gennem punkterne (Catmull-Rom)"""
    p = np.asarray(p, float); n = len(p); q = skia.Path(); q.moveTo(*p[0]); g = (lambda i: p[i % n]) if luk else (lambda i: p[min(max(i, 0), n - 1)])
    for i in range(n if luk else n - 1): a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); q.cubicTo(*(b + (c - a) / 6), *(c - (d - b) / 6), *c)
    luk and q.close(); return q
def lin_(p0, p1, f, pos=None): return skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [skia.Color4f(a[0] / 255, a[1] / 255, a[2] / 255, a[3] if len(a) > 3 else 1.).toColor() for a in f], pos)
def rad_(x, y, r, f, pos=None): return skia.GradientShader.MakeRadial(skia.Point(x, y), r, [skia.Color4f(a[0] / 255, a[1] / 255, a[2] / 255, a[3] if len(a) > 3 else 1.).toColor() for a in f], pos)
def Sh(s, **k): return skia.Paint(AntiAlias=True, Shader=s, **k)
def stoej(seed, w, h, s): r = np.random.default_rng(seed).normal(0, 1, (h, w)).astype(f32); q = cv2.GaussianBlur(r, (0, 0), s) if s else r; return q / (q.std() + 1e-9)
def til_skia(a, premul=False):
    a = np.ascontiguousarray(np.clip(a, 0, 255).astype(np.uint8)); a = a if a.shape[2] == 4 else np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]); return skia.Image.fromarray(a.copy(), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType if premul else skia.kUnpremul_AlphaType, copy=True).withDefaultMipmaps()
def flade(tegn, w=W, h=H, bund=None):
    """tegn(c) -> float RGBA 0-1, forud ganget med alfa"""
    S = skia.Surface(int(w), int(h)); c = S.getCanvas(); c.clear(skia.Color4f(0, 0, 0, 0) if bund is None else skia.Color4f(bund[0] / 255, bund[1] / 255, bund[2] / 255, 1)); tegn(c); return S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(f32) / 255
def oven(B, q, a=1.): return B * (1 - q[..., 3:] * a) + q[..., :3] * a
def ud8(O): return (np.clip(O, 0, 1) * 255 + .5).astype(np.uint8)
MIP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); CUB = skia.SamplingOptions(skia.CubicResampler.Mitchell())
def saet(c, im, x, y, b, rot=0., a=1., sx=1., p=None, midte=(.5, .5)):
    """billede med bredden b, midte i x,y"""
    s = b / im.width(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * sx, s); p = p or skia.Paint(AntiAlias=True); a < 1 and p.setAlphaf(float(np.clip(a, 0, 1))); c.drawImage(im, -im.width() * midte[0], -im.height() * midte[1], MIP, p); c.restore()
@lru_cache(None)
def _tf(n): return skia.Typeface.MakeFromFile(f'{TTF}/{n}.ttf')
@lru_cache(None)
def skrift(st, n='anton'): f = skia.Font(_tf(n), st); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); f.setHinting(skia.FontHinting.kNone); return f
def bred(s, st, n='anton', sp=0.): return skrift(st, n).measureText(s) + sp * max(len(s) - 1, 0)
def txt(c, s, x, y, st, f=(0, 0, 0), n='anton', a=1., just='m', sp=0., p=None):
    q = skrift(st, n); x -= bred(s, st, n, sp) * {'m': .5, 'v': 0, 'h': 1}[just]; p = p or P(f, a)
    if not sp: c.drawString(s, x, y, q, p); return
    for b in s: c.drawString(b, x, y, q, p); x += q.measureText(b) + sp
def laes(k): d = json.load(open(HER + '/klip.json'))[k]; return d['ord'], d['N'], d['N'] / 30
class Fraser:
    """tekst i brugerens stil. F = [([række, række], slut)], række = 'HVEM ELLERS *STEPPER*'  (*nøgleord*, _kursiv_, ¤ = en stjerne, som bliver stående). Ordene tager selv deres tider fra klip.json i rækkefølge.
    cap = versalhøjde for (almindelig, nøgle), x = midten, y = toppen, max = største bredde. farver: n, k, i"""
    def __init__(s, ord_, F, y=235, cap=(88, 150), x=540, max=930, luft=30, just='m', farver=None, kursiv='playfair-italic', ind=.10, ud=.14, mellem=.26):
        s.y, s.x, s.just, s.f, s.kur, s.ind, s.ud = y, x, just, farver or dict(n='#111111', k='#111111', i='#111111'), kursiv, ind, ud; s.F = []; it = iter(ord_)
        for q in F:
            rk, slut = q[0], q[1]; o = q[2] if len(q) > 2 else {}; L = []; yy = o.get('y', y); xx = o.get('x', x); mx = o.get('max', max); ju = o.get('just', just); t0 = None
            for r in rk:
                D = []
                for w in r.split():
                    st = 'k' if '*' in w else 'i' if '_' in w else 'n'; w = w.replace('*', '').replace('_', ' ').strip(); t = 0. if '~' in r else next(it)[1]; w = w.replace('~', '').replace('¤', '*'); t0 = t if t0 is None else t0; D.append([w, t, st])
                cp = o.get('cap', cap); h = cp[1] if any(d[2] == 'k' for d in D) else cp[0]; g = lambda h: [(bred(d[0], h / CAP * (1.16 if d[2] == 'i' else 1), s.kur if d[2] == 'i' else 'anton')) for d in D]; b = g(h); tot = sum(b) + mellem * h * (len(D) - 1)
                if tot > mx: h *= mx / tot; b = g(h); tot = sum(b) + mellem * h * (len(D) - 1)
                X = xx - tot * {'m': .5, 'v': 0, 'h': 1}[ju]
                for d, bb in zip(D, b): L.append(dict(s=d[0], t=d[1], st=d[2], x=X, y=yy + h, h=h, b=bb)); X += bb + mellem * h
                yy += h + o.get('luft', luft)
            s.F.append((L, slut, t0, yy))
    def nu(s, t):
        """ordene, der ses lige nu: (ord, hvor langt inde 0-1, hvor meget ude 0-1)"""
        return [(o, float(np.clip((t - o['t'] + .034) / s.ind, 0, 1)), float(ss(sl - s.ud, sl, t))) for L, sl, *_ in s.F for o in L if o['t'] - .034 <= t < sl]
    def tegn(s, c, t, foer=None, glid=0., pop=0., farve=None, kant=None, papir=None):
        for o, k, u in s.nu(t):
            a = k * (1 - u); f = o.get('f') or farve or s.f[o['st']]; n = s.kur if o['st'] == 'i' else 'anton'; st = o['h'] / CAP * (1.16 if o['st'] == 'i' else 1); y = o['y'] + glid * (1 - ud(k)) - 14 * u; c.save()
            if pop: z = 1 + pop * (1 - ud(k)); c.translate(o['x'] + o['b'] / 2, y - o['h'] / 2); c.scale(z, z); c.translate(-o['x'] - o['b'] / 2, -y + o['h'] / 2)
            if foer: foer(c, o, st, n, a, y)
            if kant: c.drawString(o['s'], o['x'], y, skrift(st, n), P(kant[0], a, kant[1]))
            c.drawString(o['s'], o['x'], y, skrift(st, n), P(f, a)); c.restore()
def note(c, t, tekst, lille=None, y=1240, til=3.6, fra=0., st=40, bund=(16, 16, 18), x=540):
    """den sorte label de første sekunder. Loopet: den er helt fremme fra billede 0"""
    a = ss(fra, fra + .2, t) if fra else 1.; a *= 1 - ss(til - .3, til, t)
    if a <= 0: return
    L = tekst.split('\n'); b = max(bred(l, st, 'inter-600') for l in L); h = st * 1.28 * len(L); c.drawRRect(RR(x - b / 2 - 30, y - 20, x + b / 2 + 30, y + h + 16, 22), P(bund, .88 * a)); [txt(c, l, x, y + st * (1.02 + 1.28 * i), st, (255, 255, 255), 'inter-600', a) for i, l in enumerate(L)]
    if lille:
        L2 = lille.split('\n'); y2 = y + h + 34; b = max(bred(l, st * .6, 'inter-600') for l in L2); h2 = st * .8 * len(L2); c.drawRRect(RR(x - b / 2 - 20, y2 - 10, x + b / 2 + 20, y2 + h2 + 12, 14), P(bund, .8 * a)); [txt(c, l, x, y2 + st * (.62 + .8 * i), st * .6, (255, 255, 255), 'inter-600', a) for i, l in enumerate(L2)]
def vand(c, y=1500, f=(255, 255, 255), a=.22, st=30, x=540, kant=None): kant and txt(c, 'RAPFRADK', x, y, st, sp=7, p=P(kant, a * .9, 3.), n='inter-900'); txt(c, 'RAPFRADK', x, y, st, f, 'inter-900', a, sp=7)
def hjerte(c, x, y, r, p): q = skia.Path(); q.moveTo(x, y + r * .9); q.cubicTo(x - r * 1.7, y - r * .1, x - r * .95, y - r * 1.25, x, y - r * .4); q.cubicTo(x + r * .95, y - r * 1.25, x + r * 1.7, y - r * .1, x, y + r * .9); q.close(); c.drawPath(q, p)
def slut(c, t, t0, x=300, y=1330, f=(17, 17, 17), roed=(200, 28, 38), dt=.30, s=1., t1=99., fyld=None, bagc=None):
    """LIKE hvis den ramte / FØLG for mere / SKRIV hvad du synes, én ad gangen. Hjertet fyldes og plusset bliver til et flueben"""
    fyld = fyld or f
    for i, (a_, b_) in enumerate((('LIKE', 'hvis den ramte'), ('FØLG', 'for mere'), ('SKRIV', 'hvad du synes'))):
        k = np.clip((t - t0 - i * dt) / .12, 0, 1) * (1 - ss(t1 - .12, t1, t)); yy = y + i * 98 * s + 12 * (1 - ud(k)); tt = t - t0 - i * dt
        if k <= 0: continue
        cx, cy = x, yy - 27 * s; b = ss(.35, .45, tt); z = 1 + .22 * np.exp(-((tt - .45) / .07) ** 2)
        if i == 0: hjerte(c, cx, cy, 23 * s * z, P(roed, k * b)); hjerte(c, cx, cy, 23 * s * z, P(roed if b > .5 else f, k, 4.5 * s))
        elif i == 1:
            c.drawCircle(cx, cy, 24 * s * z, P(f, k * b)); c.drawCircle(cx, cy, 24 * s * z, P(f, k, 4.5 * s))
            if b < .5: c.drawLine(cx - 11 * s, cy, cx + 11 * s, cy, P(f, k, 4.5 * s)); c.drawLine(cx, cy - 11 * s, cx, cy + 11 * s, P(f, k, 4.5 * s))
            else: g = bagc or ((255, 255, 255) if sum(f) < 380 else (17, 17, 17)); c.drawPath(sti([(cx - 11 * s, cy), (cx - 3 * s, cy + 9 * s), (cx + 12 * s, cy - 9 * s)], False), P(g, k, 5.5 * s))
        else:
            q = skia.Path(); q.addRRect(RR(cx - 25 * s, cy - 22 * s, cx + 25 * s, cy + 14 * s, 9 * s)); c.drawPath(q, P(f, k, 4.5 * s)); c.drawPath(sti([(cx - 10 * s, cy + 14 * s), (cx - 12 * s, cy + 27 * s), (cx + 4 * s, cy + 14 * s)], False), P(f, k, 4.5 * s)); [c.drawCircle(cx + j * 12 * s, cy - 4 * s, 3.2 * s, P(f, k * ss(.1 * j + .2, .1 * j + .3, tt))) for j in (-1, 0, 1)]
        txt(c, a_, x + 50 * s, yy, 74 * s, f, a=k, just='v'); txt(c, b_, x + 50 * s + bred(a_, 74 * s) + 16 * s, yy - 2 * s, 33 * s, f, 'inter-600', .82 * k, 'v')
def fri(fil):
    """personens omrids 0-1, fundet én gang med stile/rapper.py og gemt ved siden af billedet"""
    g = fil.rsplit('.', 1)[0] + '_matte.png'
    if not os.path.exists(g): sys.path.insert(0, HER + '/../../../stile'); import rapper; cv2.imwrite(g, rapper.fri(cv2.imread(fil))[..., 3])
    return cv2.imread(g, 0).astype(f32) / 255
@lru_cache(None)
def _korn(k=5): return [(.75 * stoej(40 + i, W, H, .8) + .35 * stoej(60 + i, W, H, 2.2))[..., None] for i in range(k)]
def korn(O, n, s=.02): return O + _korn()[n % 5] * s
@lru_cache(None)
def _vig(k, x, y, a): v, u = np.mgrid[0:H, 0:W].astype(f32); r = np.hypot((u - W * x) / (W * .78), (v - H * y) / (H * .66)); return (1 - k * ss(a, 1.15, r)).astype(f32)[..., None]
def vig(O, k=.35, x=.5, y=.47, a=.45): return O * _vig(k, x, y, a)
def pust(I, s): return cv2.GaussianBlur(I, (0, 0), s)
def sloer(I, s, z=4): return cv2.resize(cv2.GaussianBlur(cv2.resize(I, None, fx=1 / z, fy=1 / z, interpolation=cv2.INTER_AREA), (0, 0), s / z), (I.shape[1], I.shape[0]), interpolation=cv2.INTER_LINEAR)
def flyt(I, dx=0., dy=0., rot=0., s=1., m=(W / 2, H / 2), kant=cv2.BORDER_REFLECT): M = cv2.getRotationMatrix2D(m, rot, s); M[:, 2] += (dx, dy); return cv2.warpAffine(I, M, (I.shape[1], I.shape[0]), flags=cv2.INTER_LINEAR, borderMode=kant)
def koer(billede, N):
    import subprocess
    if sys.argv[1] == 'stil':
        for q in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}{int(q):04d}.png', cv2.resize(billede(int(q) % N), (270, 480), interpolation=cv2.INTER_AREA))
    elif sys.argv[1] == 'stor':
        for q in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}{int(q):04d}.png', cv2.resize(billede(int(q) % N), (540, 960), interpolation=cv2.INTER_AREA))
    elif sys.argv[1] == 'del':
        a, z, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-threads', '2', f], stdin=subprocess.PIPE)
        for q in range(a, min(z, N)): p.stdin.write(np.ascontiguousarray(billede(q)).tobytes())
        p.stdin.close(); p.wait(); print('faerdig', a, z)
