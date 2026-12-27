"""tingene i Stjerneskud: rigtige fotos og tryk som plader"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fyr import *
from lys import _tf, _rgba
import maerker
TTF_ = f'{SKILL}/template/ting/ttf/'
def _sk(w, h): S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); return S, c
P_ = lambda c, **k: skia.Paint(Color=c, AntiAlias=True, **k)
def _fo(n, s): return skia.Font(_tf(n), s)
def _cj(s): return skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'), s)
def _tx(c, s, x, y, f, col, mid=True, br=None):
    w = f.measureText(s); c.save(); c.translate(x, y); c.scale(br / w if br else 1, 1); c.drawString(s, -w / 2 if mid else 0, 0, f, P_(col)); c.restore()
def _pl(S, **k): q = _rgba(S); a = q[..., 3]; return Plade(np.power(np.clip(q[..., :3] / np.maximum(a, 1e-3)[..., None], 0, 1), 2.2), a, **k)
def fri(n, skaer=None, bred=None, op=1., bund=None): return foto(n + '_fri.png', bred, op, skaer, bund, kant=.8)
@C1
def bil_(k, plade='BAILEY'):
    """den hvide Mercedes. k = 0-1: hvid -> Baileys-farvet lak. Nummerpladen siger BAILEY"""
    I = cv2.imread(f'{ROD}/foto/bil_fri.png', -1).astype(f32) / 255; C = np.power(I[..., 2::-1], 2.2); a = I[..., 3]; h, w = a.shape; g = C.mean(2); ma = C.max(2) - C.min(2)
    y, x = np.mgrid[0:h, 0:w].astype(f32); lak = np.clip((g - .13) / .14, 0, 1) * np.clip((y - 105) / 14, 0, 1); lak = np.maximum(lak, np.clip((g - .13) / .14, 0, 1) * ((x < 62) | (x > 590)) * (y > 100))
    for u, v, r1, r2 in ((62, 238, 48, 52), (586, 238, 48, 52), (330, 262, 185, 48), (337, 395, 104, 34)): lak *= 1 - np.clip((1.12 - np.sqrt(((x - u) / r1) ** 2 + ((y - v) / r2) ** 2)) * 7, 0, 1)
    lak = cv2.GaussianBlur(lak, (0, 0), 1.); n = g[..., None] * f32((1.02, 1., .98)); C = C * .35 + n * .65; cr = np.power(np.clip(g[..., None], 0, 1), .92) * f32((.93, .70, .49)); C = C * (1 - lak[..., None] * k) + cr * lak[..., None] * k
    S, c = _sk(w, h); c.drawRoundRect(skia.Rect.MakeXYWH(239, 372, 197, 44), 5, 5, P_(0xFFF4F4F0)); c.drawRoundRect(skia.Rect.MakeXYWH(241, 374, 193, 40), 4, 4, P_(0xFFC81D25, Style=skia.Paint.kStroke_Style, StrokeWidth=3)); _tx(c, plade, 338, 407, _fo('barlow-condensed-800', 41), 0xFF141414, br=150); q = _rgba(S); m = q[..., 3:]; C = C * (1 - m) + np.power(q[..., :3], 2.2) * m
    ly = np.zeros((h, w), f32); [cv2.ellipse(ly, p, r, 0, 0, 360, 1., -1) for p, r in (((57, 232), (20, 22)), ((598, 232), (20, 22)))]; ly = cv2.GaussianBlur(ly, (0, 0), 7)[..., None] * f32((3.2, 2.8, 2.1)); return Plade(C, np.clip((bloed(a, .8) - .3) / .6, 0, 1), h - 4, lyser=ly)
flaske_ = C1(lambda: foto('flaske.png', op=1.5, bund=611))
glas_ = C1(lambda: (lambda P: P)(fri('floede', op=1.3)))
skib_ = C1(lambda: fri('skib', op=1.0, bund=628))
def _stj(): I = cv2.imread(f'{ROD}/foto/stjerne_fri.png', -1); return I[160:, 265:]
@C1
def stjerne_(): I = _stj().astype(f32) / 255; C = np.power(I[..., 2::-1], 2.2); g = C.mean(2, keepdims=True); return Plade((g * .8 + C * .2) * 1.15, np.clip((bloed(I[..., 3], .7) - .3) / .6, 0, 1), I.shape[0] - 14)
@C1
def koeler_():
    """fotoet af kølerhjelmen uden stjerne og himmel: (farve, maske)"""
    I = cv2.imread(f'{ROD}/foto/stjerne.jpg'); h, w = I.shape[:2]; m = np.zeros((h, w), np.uint8); a = cv2.imread(f'{ROD}/foto/stjerne_fri.png', -1); return I
TAL = {}
@C1
def kalender_(n):
    """den rigtige trækalender, rettet op, med datoen n malet på klodserne"""
    I = cv2.imread(f'{ROD}/foto/kalender.jpg'); M = cv2.getRotationMatrix2D((345, 330), -15, 1.); I = cv2.warpAffine(I, M, (960, 641), flags=cv2.INTER_CUBIC); q = 641 / 520; x0, y0, x1, y1 = [int(v * q) for v in (68, 67, 527, 366)]; I = I[y0:y1, x0:x1]; I = cv2.resize(I, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); g = I.min(2); h, w = g.shape; m = ((g > 118).astype(np.uint8)); m[int(h * .66):] = 0; m = cv2.dilate(m, np.ones((13, 13), np.uint8)); s = cv2.resize(I, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); ms = cv2.resize(m, (s.shape[1], s.shape[0]), interpolation=cv2.INTER_NEAREST); s = cv2.inpaint(s, ms, 5, cv2.INPAINT_TELEA); s = cv2.resize(s, (w, h), interpolation=cv2.INTER_CUBIC); r = stoej(w, h, 60, 3, 4); sm = cv2.GaussianBlur(m.astype(f32), (0, 0), 3)[..., None]; aar = np.sin((np.arange(h)[:, None] + 14 * r) * .55) * 5 + (r - .5) * 26; I = I * (1 - sm) + (s + aar[..., None]) * sm
    S, c = _sk(w, h); f = _fo('playfair-italic', 380) if 0 else _fo('titan-one', 1)
    ty = skia.Typeface.MakeFromFile(f'{TTF_}courier-prime-700.ttf'); f = skia.Font(ty, 410); f.setEmbolden(True)
    for ch, x in zip(f'{n:02d}', (.277, .725)): _tx(c, ch, w * x, h * .505, f, 0xFFEFE8DA)
    q_ = _rgba(S); a = q_[..., 3] * (.86 + .14 * stoej(w, h, 6, 5, 2)); I = I * (1 - a[..., None]) + a[..., None] * f32((218, 232, 239)); return Plade(np.power(np.clip(I[..., ::-1] / 255, 0, 1), 2.2), np.ones((h, w), f32), h - 3)
@C1
def haek_():
    """en rigtig hæk med takket overkant"""
    I = lin(cv2.imread(f'{ROD}/foto/haek.jpg'))[..., ::-1]; I = np.hstack([I, I[:, ::-1]]); h, w = I.shape[:2]; g = bloed(I.mean(2), 1.5); r = stoej(w, h, 26, 9, 4); y = np.arange(h)[:, None]; r2 = stoej(w, h, 150, 19, 3); k = 110 + 150 * (r - .5) + 110 * (r2 - .5) - 260 * np.clip(g, 0, .25); a = np.clip((y - k) / 7, 0, 1).astype(f32); return Plade((I * .55 + I.mean(2, keepdims=True) * f32((.40, .46, .38))) * 1.5, a)
@C1
def seddel_(i, v=1000, n=10, px=420):
    """en rigtig seddel fra brugerens egne billeder, der buer"""
    I = cv2.imread(f'{SKILL}/assets/penge/udklip/seddel-{v}.png', -1); h0 = int(px * I.shape[0] / I.shape[1]); I = cv2.resize(I, (px, h0), interpolation=cv2.INTER_AREA).astype(f32) / 255; p = 46; y, x = np.mgrid[0:h0 + 2 * p, 0:px].astype(f32); f = 2 * math.pi * i / n; bu = np.sin(x / px * 5.2 + f) * p * .62; sk = .72 + .38 * np.cos(x / px * 5.2 + f); Q = cv2.remap(I, x, (y - p - bu), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); return Plade(np.power(np.clip(Q[..., 2::-1] / np.maximum(Q[..., 3:], .02), 0, 1), 2.2) * sk[..., None] * 1.1, Q[..., 3])
@C1
def bundt_(): I = cv2.imread(f'{SKILL}/assets/penge/udklip/seddel-1000.png', -1); return I
@C1
def stak_(n):
    """en stak på n tusindkronesedler set skråt forfra: øverst sedlen i perspektiv, nedenunder kanterne"""
    I = cv2.imread(f'{SKILL}/assets/penge/udklip/seddel-1000.png', -1); px = 760; h0 = int(px * I.shape[0] / I.shape[1]); I = cv2.resize(I, (px, h0), interpolation=cv2.INTER_AREA); w, d, l = 860, 190, 9; h = d + n * l + 10; C = np.zeros((h, w, 3), f32); a = np.zeros((h, w), f32); r = np.random.default_rng(3)
    for i in range(n + 1):
        y = h - 6 - i * l; dx = r.uniform(-9, 9); q = r.uniform(-3, 3); ne = f32([[50 + dx, y + q], [w - 50 + dx, y - q], [w - 132 + dx, y - d], [132 + dx, y - d]])
        M = cv2.getPerspectiveTransform(f32([[0, h0], [px, h0], [px, 0], [0, 0]]), ne); Q = cv2.warpPerspective(I, M, (w, h), flags=cv2.INTER_AREA).astype(f32) / 255; m = Q[..., 3:]; ly = 1. if i == n else .55; C = C * (1 - m) + np.power(Q[..., 2::-1], 2.2) * ly * m; a = np.maximum(a, Q[..., 3]); C[int(y) - 1:int(y) + 2, int(60 + dx):int(w - 60 + dx)] *= .42
    return Plade(C * 1.15, a, h - 4)
def _dhl(c, x, y, b): maerker.logo(c, 'dhl', x, y, b, 'flad', farve='D40511')
@C1
def pakke_():
    """en rigtig pappakke med tape, DHL-label og faremærket 1.4G"""
    w, h = 900, 640; p = cv2.resize(cv2.imread(f'{HENT}/t/Cardboard004_diff.jpg'), (1000, 1000), interpolation=cv2.INTER_AREA)[:h, :w]; C = lin(p)[..., ::-1] * f32((1.05, .98, .9)); y, x = np.mgrid[0:h, 0:w].astype(f32); C = C * (.86 + .14 * np.clip(1 - np.abs(x / w - .5) * 1.6, 0, 1))[..., None]; S, c = _sk(w, h)
    c.drawRect(skia.Rect.MakeXYWH(w / 2 - 52, 0, 104, h), P_(0x66E8CFA0)); c.save(); c.translate(225, 250); c.rotate(-4); c.drawRect(skia.Rect.MakeXYWH(-170, -160, 350, 330), P_(0xFFF6F4EE)); c.restore()
    c.save(); c.translate(230, 250); c.rotate(-4); c.drawRect(skia.Rect.MakeXYWH(-175, -160, 350, 96), P_(0xFFFFCC00)); _dhl(c, 0, -112, 240); _tx(c, 'TIL: DIG', -155, -10, _fo('barlow-condensed-800', 46), 0xFF111111, False); _tx(c, 'EKSPRES  ·  31/12', -155, 34, _fo('barlow-condensed-600', 34), 0xFF111111, False); r = np.random.default_rng(5); q = -155.
    while q < 150: b = r.integers(1, 5) * 2.4; c.drawRect(skia.Rect.MakeXYWH(q, 62, b, 82), P_(0xFF111111)); q += b + r.integers(1, 4) * 2.6
    c.restore(); c.save(); c.translate(700, 215); c.rotate(48); c.drawRect(skia.Rect.MakeXYWH(-95, -95, 190, 190), P_(0xFFE0161D)); c.drawRect(skia.Rect.MakeXYWH(-83, -83, 166, 166), P_(0xFFF4F1EA, Style=skia.Paint.kStroke_Style, StrokeWidth=5)); c.restore(); _tx(c, '1.4G', 702, 240, _fo('inter-900', 72), 0xFFF4F1EA); c.save(); c.translate(690, 480); c.rotate(-7); c.drawRect(skia.Rect.MakeXYWH(-150, -52, 300, 100), P_(0xFFE0161D, Style=skia.Paint.kStroke_Style, StrokeWidth=8)); _tx(c, 'FRAGT', 0, 34, _fo('anton', 86), 0xFFE0161D); c.restore()
    q = _rgba(S); m = q[..., 3:]; C = C * (1 - m) + np.power(np.clip(q[..., :3] / np.maximum(m, 1e-3), 0, 1), 2.2) * m * (.9 + .1 * C / C.mean()); return Plade(C, np.ones((h, w), f32))
@C1
def raket_():
    """en nytårsraket på en pind"""
    S, c = _sk(260, 1500); c.drawRect(skia.Rect.MakeXYWH(178, 520, 13, 970), P_(0xFFC9A46A)); sh = skia.GradientShader.MakeLinear([(60, 0), (200, 0)], [0xFF7A0A0E, 0xFFFF3A3A, 0xFFC4141A, 0xFF4A0608], [0, .3, .65, 1]); c.drawRect(skia.Rect.MakeXYWH(60, 270, 140, 520), skia.Paint(Shader=sh, AntiAlias=True)); q = skia.Path(); q.moveTo(40, 275); q.lineTo(130, 20); q.lineTo(220, 275); q.close(); sh2 = skia.GradientShader.MakeLinear([(40, 0), (220, 0)], [0xFF55524C, 0xFFF6F2E8, 0xFF9A958B, 0xFF2E2C28], [0, .32, .7, 1]); c.drawPath(q, skia.Paint(Shader=sh2, AntiAlias=True))
    for y in (330, 700): c.drawRect(skia.Rect.MakeXYWH(60, y, 140, 34), skia.Paint(Shader=sh2, AntiAlias=True))
    c.save(); c.translate(130, 535); c.rotate(-90); _tx(c, 'STJERNESKUD', 0, 34, _fo('anton', 88), 0xFFF4F1EA, br=300); c.restore(); return _pl(S)
@C1
def label_():
    """advarslen på siden af batteriet: på kinesisk, som på rigtigt fyrværkeri. (skilt uden stempel)"""
    w, h = 1500, 2400; S, c = _sk(w, h); c.drawRect(skia.Rect.MakeXYWH(0, 0, w, h), P_(0xFF0B0B0D)); c.drawRect(skia.Rect.MakeXYWH(70, 70, w - 140, h - 140), P_(0xFFF2EEE4)); c.drawRect(skia.Rect.MakeXYWH(70, 70, w - 140, 330), P_(0xFFE0161D)); q = skia.Path(); q.moveTo(260, 335); q.lineTo(400, 110); q.lineTo(540, 335); q.close(); c.drawPath(q, P_(0xFFF2EEE4)); _tx(c, '!', 400, 318, _fo('inter-900', 190), 0xFF0B0B0D); _tx(c, '警告', 950, 330, _cj(280), 0xFFF2EEE4)
    for i, l in enumerate(('燃放烟花时请保持安全距离', '点燃引线后请立即离开二十五米', '严禁手持燃放或对准他人', '切勿返回查看未燃放的烟花', '请将本产品放置于平坦地面', '儿童必须由成人监护', '请佩戴护目镜并远离建筑物', '大风天气禁止燃放')): _tx(c, l, 130, 560 + i * 128, _cj(92 if i % 3 else 100), 0xFF141414 if i != 2 else 0xFFE0161D, False)
    _tx(c, '生产日期 2026.12  ·  32 发  ·  级别 F2', w / 2, 1625, _cj(56), 0xFF141414); return _pl(S)
@C1
def fare_():
    """de rigtige faremærker: sprængfare og dødningehoved, og LIVSFARE"""
    w, h = 1300, 760; S, c = _sk(w, h)
    for x, n in ((340, 0), (960, 1)):
        c.save(); c.translate(x, 290); c.rotate(45); c.drawRect(skia.Rect.MakeXYWH(-195, -195, 390, 390), P_(0xFFE0161D)); c.drawRect(skia.Rect.MakeXYWH(-165, -165, 330, 330), P_(0xFFF6F3EC)); c.restore(); c.save(); c.translate(x, 290)
        k = P_(0xFF0B0B0D)
        if n == 0:
            c.drawCircle(-30, 62, 62, k); r = np.random.default_rng(6)
            for i in range(13): a = -math.pi * (.04 + .92 * i / 12); q = skia.Path(); l = r.uniform(110, 165); q.moveTo(-30 + 72 * math.cos(a - .09), 50 + 72 * math.sin(a - .09)); q.lineTo(-30 + l * math.cos(a), 50 + l * math.sin(a)); q.lineTo(-30 + 72 * math.cos(a + .09), 50 + 72 * math.sin(a + .09)); q.close(); c.drawPath(q, k)
            for a, l in ((.1, 150), (-.5, 185), (-1.1, 178), (-2.1, 170), (-2.8, 150)): c.save(); c.translate(-30 + l * math.cos(a), 45 + l * math.sin(a) * .9); c.rotate(math.degrees(a) + 30); c.drawRect(skia.Rect.MakeXYWH(-13, -9, 26, 18), k); c.restore()
        else:
            c.drawOval(skia.Rect.MakeXYWH(-92, -150, 184, 168), k); c.drawRoundRect(skia.Rect.MakeXYWH(-54, -20, 108, 78), 16, 16, k); v = P_(0xFFF6F3EC); c.drawCircle(-40, -52, 29, v); c.drawCircle(40, -52, 29, v); q = skia.Path(); q.moveTo(0, -28); q.lineTo(-15, 4); q.lineTo(15, 4); q.close(); c.drawPath(q, v); [c.drawRect(skia.Rect.MakeXYWH(u, 22, 6, 36), v) for u in (-27, -3, 21)]
            for s_ in (-1, 1): c.save(); c.translate(0, 108); c.rotate(24 * s_); c.drawRoundRect(skia.Rect.MakeXYWH(-128, -12, 256, 24), 12, 12, k); [c.drawCircle(u, w_, 18, k) for u in (-128, 128) for w_ in (-13, 13)]; c.restore()
        c.restore()
    c.save(); c.translate(w / 2, 668); c.drawRect(skia.Rect.MakeXYWH(-500, -90, 1000, 176), P_(0xFFE0161D)); _tx(c, 'LIVSFARE', 0, 62, _fo('anton', 176), 0xFFF6F3EC, br=850); c.restore(); return _pl(S)
@C1
def prisskilt_():
    """prisskiltet fra Netto"""
    w, h = 720, 900; S, c = _sk(w, h); c.drawRoundRect(skia.Rect.MakeXYWH(10, 10, w - 20, h - 20), 26, 26, P_(0xFFFFD500)); c.drawRoundRect(skia.Rect.MakeXYWH(10, 10, w - 20, 210), 26, 26, P_(0xFF0B0B0D)); maerker.logo(c, 'netto-ord', w / 2, 116, 470, 'flad'); _tx(c, 'STJERNESKUD', w / 2, 370, _fo('anton', 118), 0xFF0B0B0D, br=600); _tx(c, 'BATTERI, 32 SKUD', w / 2, 446, _fo('barlow-condensed-800', 60), 0xFF0B0B0D); _tx(c, '99', w / 2 - 50, 800, _fo('anton', 370), 0xFFE0161D); _tx(c, '95', w / 2 + 235, 640, _fo('anton', 140), 0xFFE0161D); return _pl(S)
@C1
def udsolgt_():
    w, h = 720, 300; S, c = _sk(w, h); c.drawRoundRect(skia.Rect.MakeXYWH(8, 8, w - 16, h - 16), 18, 18, P_(0xFFF4F1EA)); _tx(c, 'UDSOLGT', w / 2, 236, _fo('anton', 226), 0xFFE0161D, br=640); return _pl(S)
@C1
def mobil_(n):
    """brugerens rigtige iPhone med et match på skærmen. n = 0-2: hvor langt beskeden er"""
    I = cv2.imread(f'{SKILL}/template/ting/maerker/foto/iphone.webp', -1).astype(f32) / 255; h, w = I.shape[:2]; C = np.power(I[..., 2::-1], 2.2); a = I[..., 3]; S, c = _sk(w, h); c.drawRoundRect(skia.Rect.MakeXYWH(20, 18, w - 40, h - 36), 78, 78, P_(0xFF08080A)); _tx(c, '23:59', w / 2, 250, _fo('inter-600', 120), 0xFFFFFFFF); _tx(c, 'torsdag den 31. december', w / 2, 306, _fo('inter-600', 30), 0xFFBFBFC4)
    for i in range(n):
        y = 400 + i * 190; c.drawRoundRect(skia.Rect.MakeXYWH(46, y, w - 92, 166), 38, 38, P_(0xFF26262B)); c.drawRoundRect(skia.Rect.MakeXYWH(70, y + 34, 96, 96), 24, 24, P_(0xFFE0161D)); q = skia.Path(); q.moveTo(118, y + 114); q.cubicTo(60, y + 78, 84, y + 40, 118, y + 68); q.cubicTo(152, y + 40, 176, y + 78, 118, y + 114); c.drawPath(q, P_(0xFFFFFFFF)); _tx(c, ('Nyt match', 'Hun skriver …')[i], 190, y + 70, _fo('inter-600', 38), 0xFFFFFFFF, False); _tx(c, ('Hun kan lide dig', 'Skal vi på date?')[i], 190, y + 122, _fo('inter-600', 34), 0xFFC9C9CE, False)
    c.drawRoundRect(skia.Rect.MakeXYWH(w / 2 - 62, 44, 124, 36), 18, 18, P_(0xFF000000)); q = _rgba(S); m = q[..., 3:]; ly = np.power(np.clip(q[..., :3] / np.maximum(m, 1e-3), 0, 1), 2.2) * m; return Plade(C * (1 - m), a, h, lyser=ly * .95)
@C1
def pistol_():
    """omridset af en pistol som skia.Path: kun til at tegne med gnister"""
    q = skia.Path(); q.addPoly([skia.Point(*p) for p in ((0, 0), (300, 0), (312, 10), (312, 52), (300, 62), (176, 66), (170, 104), (112, 108), (104, 74), (92, 76), (72, 190), (4, 184), (30, 72), (8, 60), (0, 40))], True); q.addPoly([skia.Point(*p) for p in ((118, 72), (160, 70), (156, 94), (122, 96))], True); return q
@C1
def tommel_():
    """tommelfinger nedad: manchet, knyttet hånd med fire fingre og en tommel, der peger ned"""
    q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(0, 4, 46, 118), 8, 8); q.moveTo(60, 8); q.lineTo(168, 0); q.cubicTo(196, 0, 200, 26, 184, 32); q.cubicTo(210, 34, 212, 62, 192, 66); q.cubicTo(212, 70, 210, 98, 188, 100); q.cubicTo(200, 108, 194, 128, 174, 128); q.lineTo(132, 128); q.cubicTo(142, 158, 146, 190, 138, 212); q.cubicTo(132, 230, 108, 228, 106, 208); q.cubicTo(104, 172, 84, 142, 60, 124); q.close(); return q
@C1
def hjerte_(): q = skia.Path(); q.moveTo(0, 130); q.cubicTo(-190, -10, -130, -150, 0, -62); q.cubicTo(130, -150, 190, -10, 0, 130); return q
@C1
def krone_(): q = skia.Path(); q.addPoly([skia.Point(*p) for p in ((0, 170), (-14, 40), (48, 98), (100, 0), (152, 98), (214, 40), (200, 170))], True); q.addRect(skia.Rect.MakeXYWH(0, 184, 200, 26)); return q
@C1
def merc_(n=230):
    """Mercedes-stjernen som punkter: ring og tre arme"""
    a = np.linspace(0, 2 * np.pi, int(n * .5), False); U = [np.stack([np.cos(a), np.sin(a)], 1)]
    for v in (90, 210, 330): v = math.radians(v); d = np.array([math.cos(v), math.sin(v)]); e = np.array([-d[1], d[0]]); m = int(n * .5 / 3 / 2); l = np.linspace(0, 1, m); [U.append(d[None] * l[:, None] * .97 + e[None] * s_ * (.15 * (1 - l))[:, None]) for s_ in (-1, 1)]
    return np.vstack(U)
def ark(f):
    L = [bil_(1.), flaske_(), glas_(), skib_(), stjerne_(), kalender_(27), kalender_(31), haek_(), seddel_(3), stak_(14), pakke_(), raket_(), label_(), fare_(), prisskilt_(), udsolgt_(), mobil_(2)]; U = []
    for P in L: C, a, ly = P.M[0]; k = min(300 / P.h, 400 / P.w); I = np.power(np.clip(C + (0 if ly is None else ly), 0, 1), 1 / 2.2) * a[..., None] + f32((.16, .30, .20)) * (1 - a[..., None]); I = cv2.resize(I, (int(P.w * k), int(P.h * k)), interpolation=cv2.INTER_AREA); A = np.zeros((310, 410, 3), f32); A[:I.shape[0], :I.shape[1]] = I; U.append(A)
    S = [(np.column_stack([q[:, 0], -q[:, 1]]) * 125 + 150) for q in (punkter(pistol_(), 170), punkter(tommel_(), 170), merc_(), punkter(krone_(), 160))]
    A = np.zeros((310, 410 * 1, 3), f32); [A.__setitem__((int(np.clip(y / 2 + 150 * (i // 2), 0, 309)), int(np.clip(x / 2 + 200 * (i % 2), 0, 409))), 1.) for i, q in enumerate(S) for x, y in q]; U.append(A)
    while len(U) % 6: U.append(U[0] * 0)
    cv2.imwrite(f, np.vstack([np.hstack(U[i:i + 6]) for i in range(0, len(U), 6)])[..., ::-1] * 255)
if __name__ == '__main__': ark(f'{ROD}/sg/ting.jpg')
