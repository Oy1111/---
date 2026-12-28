"""tingene, der ligger i graesset: som RGBA-billeder (0-255)"""
from plaen import *
import tekst as TX, skaerme, udklip, oppefra, maerker
from faelles import P as FP, rund as FR, rekt as FK, tekst as FT, pas as FPAS
KL = os.path.join(ROD, '..', 'klip'); RAP = os.path.join(ROD, '..', 'rap'); LI = os.path.join(ROD, '..', 'link')
def flade_(w, h, fn):
    S = skia.Surface(int(w), int(h)); c = S.getCanvas(); c.clear(0); fn(c); return np.ascontiguousarray(S.toarray(colorType=skia.kRGBA_8888_ColorType))
def fra_skia(im): return im.toarray(colorType=skia.kRGBA_8888_ColorType)
def rgb(f): return np.ascontiguousarray(cv2.imread(f)[..., ::-1])
def papir(a, k=.05, seed=3):
    r = np.random.default_rng(seed); n = cv2.GaussianBlur(r.normal(0, 1, a.shape[:2]).astype(f32), (0, 0), 1.2) * k * 2.2; b = a.astype(f32); b[..., :3] *= (1 + n)[..., None]; return np.clip(b, 0, 255).astype(np.uint8)
@functools.lru_cache(None)
def print_(navn):
    """et rigtigt foto som print med hvid kant"""
    I, u = {'hende': (rgb(f'{LI}/v2.jpg'), (640, 92, 620, 538)), 'ham': (rgb(f'{RAP}/foto-01.jpg'), (420, 540, 640, 760)), 'kram': (rgb(f'{LI}/v1.jpg'), (560, 92, 640, 538))}[navn]; x, y, w, h = u; I = I[y:y + h, x:x + w]; b = 520; I = cv2.resize(I, (b, round(b * h / w)), interpolation=cv2.INTER_AREA if w > b else cv2.INTER_CUBIC)
    im = skia.Image.fromarray(np.dstack([I, np.full(I.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType)
    def g(c): c.drawRect(FK(2, 2, b + 44, I.shape[0] + 44), FP('#f3efe6')); c.drawImage(im, 24, 24); c.drawRect(FK(24, 24, b, I.shape[0]), FP('#ffffff', .05)); p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (b, I.shape[0])], [0x30FFFFFF, 0x00FFFFFF, 0x1C000000], [0, .4, 1])); c.drawRect(FK(2, 2, b + 44, I.shape[0] + 44), p)
    return papir(flade_(b + 48, I.shape[0] + 48, g), .02)
@functools.lru_cache(None)
def naal():
    """kortnaal med roedt hoved, set lige oppefra og lidt skraat"""
    def g(c):
        c.drawLine(150, 150, 104, 196, FP('#c9cbd0', streg=7)); c.drawLine(149, 148, 103, 194, FP('#ffffff', .7, streg=2)); c.drawCircle(158, 92, 74, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((134, 66), 108, [0xFFFF7A5E, 0xFFE0301A, 0xFF8E1207, 0xFF5E0A04], [0, .34, .84, 1]))); c.drawOval(FK(112, 40, 40, 26), FP('#ffffff', .75, slor=5))
    return flade_(260, 220, g)
@functools.lru_cache(None)
def navneskilt():
    def g(c):
        c.drawPath(FR(4, 4, 792, 512, 44), FP('#d3281c')); FT(c, 'HEJ', 400, 104, 'anton', 104, FP('#ffffff'), sp=.06); FT(c, 'JEG HEDDER', 400, 164, 'inter-600' if False else 'anton', 44, FP('#ffffff'), sp=.10); c.drawRect(FK(4, 192, 792, 250), FP('#f7f4ec')); c.drawLine(90, 384, 710, 384, FP('#b9b2a2', streg=3))
        for i, x in enumerate((330, 400, 470)): c.drawCircle(x, 336, 13, FP('#1a2a6a'))
        c.drawPath(FR(4, 4, 792, 512, 44), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 0), (800, 520)], [0x3CFFFFFF, 0x00FFFFFF, 0x22000000], [0, .5, 1])))
    return papir(flade_(800, 520, g), .02)
@functools.lru_cache(None)
def opp(navn, b=420, rot=0):
    """en ting fra oppefra.py med plaenens sol (fra oeverste venstre)"""
    im = oppefra.belyst(navn, -.55, .62, rot, varme=(1.05, 1., .9), styrke=.95, kold=(.75, .85, 1.), himmel=.55); q = fra_skia(im).astype(f32); a = np.maximum(q[..., 3:], 1) / 255; q[..., :3] = np.clip(q[..., :3] / a, 0, 255); return q.astype(np.uint8)
_stat = skaerme.status
skaerme.status = lambda c, w, ur='14:22', *a, **k: _stat(c, w, '14:22', *a, **k)          # samme klokke paa opkaldet og beskeden
def telefon(t):
    """mor ringer, og saa skriver hun"""
    k = int(t * FPS)
    return _tlf(k)
@functools.lru_cache(4)
def _tlf(k):
    t = k / FPS; h = 1640
    def sk(c, w, hh):
        if t < 20.75: skaerme.opkald(c, w, hh, 'Mor', t - 18.5, 'mobil')
        else: c.scale(1.5, 1.5); skaerme.sms(c, w / 1.5, hh / 1.5, 'Mor', [(20.80, 'dem', 'Hej skat'), (21.56, 'dem', 'Pas på hende der'), (22.35, 'dem', 'Jeg kender den slags')], t, ur='14:22', mork=False, skriver=(20.95, 21.5))
    return flade_(h * 602 / 1244 + 20, h + 20, lambda c: udklip.iphone(c, (h * 602 / 1244 + 20) / 2, h / 2 + 10, h, sk, skygge=None))
@functools.lru_cache(None)
def planteskilt():
    """botanisk skilt: 'din slags'"""
    def g(c):
        c.drawPath(skia.Path().addPoly([skia.Point(*p) for p in ((330, 330), (390, 330), (374, 640), (360, 690), (346, 640))], True), FP('#d9d6cc')); c.drawPath(FR(6, 6, 708, 350, 22), FP('#efece2')); c.drawPath(FR(20, 20, 680, 322, 14), FP('#23482c', streg=5))
        FT(c, 'HJERTEKNUSER', 360, 132, 'anton', FPAS('HJERTEKNUSER', 'anton', 600, 110), FP('#1f3f27')); c.drawLine(70, 160, 650, 160, FP('#23482c', streg=3)); f = skia.Font(skia.Typeface('DejaVu Serif', skia.FontStyle.Italic()), 46); s = 'Cordifraga pulchra'; c.drawString(s, 360 - f.measureText(s) / 2, 222, f, FP('#1f3f27')); FT(c, 'smuk · stikker · flytter sig', 360, 296, 'let', 42, FP('#1f3f27'))
        c.drawPath(FR(6, 6, 708, 350, 22), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 0), (720, 360)], [0x50FFFFFF, 0x00FFFFFF, 0x30000000], [0, .45, 1])))
        for x in (44, 676): c.drawCircle(x, 44, 9, FP('#8a8a80')); c.drawCircle(x - 2, 42, 4, FP('#ffffff', .8))
    return papir(flade_(720, 700, g), .02)
@functools.lru_cache(None)
def fri(navn, a=None, lys=1., gam=1.):
    I = rgb(f'{KL}/{navn}.jpg'); m = cv2.imread(f'{KL}/{navn}_a.png', 0); m = (glat((m / 255. - .30) / .5) * 255).astype(np.uint8); ys, xs = np.nonzero(m > 60); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; q = np.clip((I / 255.) ** gam * 255 * lys, 0, 255).astype(np.uint8); return np.ascontiguousarray(np.dstack([q, m])[y0:y1, x0:x1])
@functools.lru_cache(None)
def rose():
    q = fri('rose').copy(); h, w = q.shape[:2]; f = q[..., :3].astype(f32); f = (f - f.min((0, 1)) * .6) * 1.15; f[..., 0] *= 1.05; f[..., 1] *= .55; f[..., 2] *= .55; q[..., :3] = np.clip(f, 0, 255); m = q[..., 3].copy(); m[:, :int(w * .13)] = 0; k_ = cv2.morphologyEx((m > 110).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (61, 61))); kon = max(cv2.findContours(k_, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); z_ = np.zeros_like(m); cv2.drawContours(z_, [kon], -1, 255, -1); m = np.maximum(m, cv2.GaussianBlur(cv2.erode(z_, np.ones((5, 5))), (0, 0), 1.2)); q[..., 3] = m; return q
@functools.lru_cache(None)
def stikdaase():
    """hvid dansk stikdaase med tre huller: den smiler"""
    def g(c):
        c.drawPath(FR(6, 6, 908, 328, 60), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 340)], [0xFFFFFFFF, 0xFFEDEAE2, 0xFFC9C4B8], [0, .5, 1]))); c.drawPath(FR(22, 20, 876, 296, 48), FP('#ffffff', .55, streg=4))
        for i in range(3):
            x, y = 160 + i * 300, 170; c.drawCircle(x, y, 124, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x - 60, y - 110), (x + 60, y + 120)], [0xFFA9A498, 0xFFF4F1EA], None))); c.drawCircle(x, y, 112, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x - 60, y - 100), (x + 60, y + 110)], [0xFFCBC6BA, 0xFFEFEBE2], None)))
            for s in (-1, 1): c.drawCircle(x + s * 44, y - 26, 17, FP('#17130f')); c.drawCircle(x + s * 44 + 3, y - 22, 12, FP('#3a332b'))
            p = skia.Path(); p.addArc(FK(x - 46, y - 24, 92, 92), 18, 144); p.close(); c.drawPath(p, FP('#17130f'))
    return flade_(920, 340, g)
@functools.lru_cache(None)
def stik():
    """hvidt stik set bagfra (kablet gaar ned ad)"""
    def g(c):
        c.drawCircle(130, 130, 116, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((98, 88), 190, [0xFFFFFFFF, 0xFFE9E5DB, 0xFFB5AFA2], [0, .55, 1]))); c.drawCircle(130, 130, 82, FP('#cfcabd', streg=5)); c.drawCircle(128, 128, 82, FP('#ffffff', .8, streg=2)); c.drawPath(FR(104, 180, 52, 92, 20), FP('#dcd7ca')); c.drawPath(FR(110, 186, 14, 84, 7), FP('#ffffff', .7))
    return flade_(260, 280, g)
@functools.lru_cache(None)
def billet():
    def g(c):
        c.drawPath(FR(4, 4, 772, 392, 18), FP('#f4f1e9')); c.drawRect(FK(4, 112, 772, 6), FP('#b41730')); maerker.logo(c, 'dsb', 110, 62, 132, skygge=None); FT(c, 'BILLET', 740, 88, 'anton', 58, FP('#b41730'), just='h')
        FT(c, 'KØBENHAVN H', 44, 184, 'anton', 58, FP('#1c1c1e'), just='v'); FT(c, 'ÅRHUS H', 44, 268, 'anton', 58, FP('#1c1c1e'), just='v'); FT(c, '2 × VOKSEN', 740, 184, 'anton', 58, FP('#b41730'), just='h'); FT(c, 'ENKELT', 740, 268, 'anton', 58, FP('#1c1c1e'), just='h'); FT(c, 'Plads 21 og 22 · sidder sammen', 44, 344, 'let', 36, FP('#55534e'), just='v')
        for i in range(26): c.drawCircle(778, 12 + i * 16, 6, skia.Paint(BlendMode=skia.BlendMode.kClear, AntiAlias=True))
    return papir(flade_(780, 400, g), .02)
@functools.lru_cache(None)
def blomst(): q = fri('b219183950').copy(); q[..., :3] = np.clip(q[..., :3] * f32((1.0, .985, .95)), 0, 255).astype(np.uint8); return q
@functools.lru_cache(None)
def blade(n=16):
    """den store tusindfryd delt i sine kronblade. -> [(billede, vinkel)], midten"""
    q = blomst(); h, w = q.shape[:2]; f = q[..., :3].astype(f32); gul = (f[..., 0] > 150) & (f[..., 2] < f[..., 0] * .62) & (q[..., 3] > 120); ys, xs = np.nonzero(cv2.morphologyEx(gul.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9)))); cx, cy = xs.mean(), ys.mean(); R = np.sqrt(len(xs) / math.pi) * 1.06
    y, x = np.mgrid[0:h, 0:w].astype(f32); r = np.hypot(x - cx, y - cy); v = (np.degrees(np.arctan2(y - cy, x - cx)) + 360) % 360; ring = (r > R * 1.25) & (r < R * 1.9); H_ = np.histogram(v[ring], 360, (0, 360), weights=q[..., 3][ring].astype(f32) * f.mean(2)[ring])[0]; Hs = cv2.GaussianBlur(np.tile(H_, 3).astype(f32)[None], (0, 0), 2.5)[0][360:720]
    mi = [i for i in range(360) if Hs[i] == min(Hs[(i + np.arange(-8, 9)) % 360])]; U = []
    for i, a in enumerate(mi):
        b = mi[(i + 1) % len(mi)]; b += 360 if b <= a else 0; d = (v - a) % 360; m = np.clip(np.minimum(d, (b - a) - d) * r * .0175 + .5, 0, 1) * (d < b - a) * glat((r - R * .80) / (R * .16)); p = q.copy(); p[..., 3] = (p[..., 3] * m).astype(np.uint8); U.append((p, (a + b) / 2 % 360))
    m = q.copy(); m[..., 3] = (m[..., 3] * glat((R * 1.12 - r) / (R * .10))).astype(np.uint8); return U, m, (cx, cy, w, h)
@functools.lru_cache(None)
def bold(i):
    from exr import laes
    import OpenEXR
    with OpenEXR.File(f'{ROD}/plade/bold_{i:02d}_hoej.exr') as e: a = np.asarray(e.channels()['RGBA'].pixels).astype(f32)
    with OpenEXR.File(f'{ROD}/plade/bold_{i:02d}_himmel.exr') as e: b = np.asarray(e.channels()['RGBA'].pixels).astype(f32)
    al = np.clip(b[..., 3:], 0, 1); I = (a[..., :3] * f32((1.25, 1.18, 1.02)) + b[..., :3] * f32((.36, .42, .5))) / np.maximum(al, .02); I = np.clip(I * .95, 0, 1) ** (1 / 2.2); return np.ascontiguousarray((np.dstack([I, al]) * 255).astype(np.uint8))
def liste(t):
    k = int(t * FPS) if 50.4 < t < 55.5 else 0; return _liste(k)
@functools.lru_cache(4)
def _liste(k):
    """DU NAAR DET HELE: huskesedlen med LIKE, FOELG og SKRIV"""
    t = k / FPS
    def g(c):
        c.drawRect(FK(4, 4, 832, 1072), FP('#f6f1e2'))
        for y in range(190, 1060, 58): c.drawLine(4, y, 836, y, FP('#9fb7cf', .5, streg=2))
        c.drawLine(120, 4, 120, 1076, FP('#d86a5c', .55, streg=2.5)); FT(c, 'HUSK I DAG', 150, 142, 'anton', 92, FP('#0c0e12'), just='v')
        R = [('LIKE', 'hvis den ramte', 51.19), ('FØLG', 'for mere', 51.77), ('SKRIV', 'hvad du synes', 52.35)]
        for i, (a, b, tt) in enumerate(R):
            y = 352 + i * 170; c.drawPath(FR(150, y - 62, 92, 92, 10), FP('#0c0e12', streg=7)); FT(c, a, 280, y + 24, 'anton', 116, FP('#0c0e12'), just='v'); FT(c, b, 296 + TX.bred(a, 116), y + 20, 'let', FPAS(b, 'let', 512 - TX.bred(a, 116), 48), FP('#33363d'), just='v'); q = d_(t, tt - .05, tt + .10)
            if q > 0: p = skia.Path(); p.moveTo(160, y - 26); p.lineTo(192, y + 14); p.lineTo(262, y - 92); L = skia.PathMeasure(p, False).getLength(); z = FP('#d1301f', streg=17); z.setPathEffect(skia.DashPathEffect.Make([L * q, L * 2], 0)); c.drawPath(p, z)
        y = 352 + 3 * 170; c.drawPath(FR(150, y - 62, 92, 92, 10), FP('#0c0e12', streg=7)); FT(c, 'KONGENS HAVE', 280, y + 8, 'anton', FPAS('KONGENS HAVE', 'anton', 500, 104), FP('#0c0e12'), just='v'); FT(c, 'med mig', 282, y + 76, 'let', 56, FP('#33363d'), just='v'); q = d_(t, 53.70, 54.30)
        if q > 0: p = skia.Path(); p.addArc(FK(112, y - 104, 706, 214), 200, 358 * q); c.drawPath(p, FP('#d1301f', .92, streg=11))
        c.drawRect(FK(4, 4, 832, 1072), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (840, 1080)], [0x28FFFFFF, 0x00FFFFFF, 0x20000000], [0, .5, 1])))
    return papir(flade_(840, 1080, g), .02)
if __name__ == '__main__':
    L = [print_('hende'), print_('ham'), print_('kram'), naal(), navneskilt(), opp('kapsel'), opp('jd'), telefon(19.2), telefon(23.5), planteskilt(), rose(), stikdaase(), stik(), billet(), blomst(), liste(54.6)]; bb = blade(); print('kronblade', len(bb[0]), bb[2]); L += [bb[1], bb[0][0][0], bb[0][5][0]]
    U = []
    for q in L: s = min(330 / q.shape[1], 430 / q.shape[0]); v = cv2.resize(q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA).astype(f32); a = v[..., 3:] / 255; z = np.full((440, 340, 3), (70, 105, 50), f32); h, w = v.shape[:2]; z[5:5 + h, 5:5 + w] = z[5:5 + h, 5:5 + w] * (1 - a) + v[..., :3] * a; U.append(z)
    while len(U) % 7: U.append(U[0] * 0)
    cv2.imwrite('ting.jpg', np.vstack([np.hstack(U[i:i + 7]) for i in range(0, len(U), 7)])[..., ::-1])
