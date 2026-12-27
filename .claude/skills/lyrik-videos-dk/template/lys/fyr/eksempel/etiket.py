"""trykket på batteriet: python3 etiket.py -> $ROD/bl/front.png (2160x1440), side.png, top.png. Sort, hvid og én rød, som billigt offsettryk"""
import skia, os, math, sys, numpy as np, cv2
ROD = os.environ['ROD']; SK = os.environ.get('SKILL') or os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../..'); TTF = SK + '/template/ting/ttf/'
sys.path.insert(0, SK + '/template/ting')
R, HV, SO, GU = 0xFFE0161D, 0xFFF4F1EA, 0xFF0B0B0D, 0xFFF4F1EA
F = lambda n, s: skia.Font(skia.Typeface.MakeFromFile(f'{TTF}{n}.ttf'), s)
P = lambda c, **k: skia.Paint(Color=c, AntiAlias=True, **k)
def tx(c, s, x, y, st, f='anton', col=HV, mid=True, streg=None, sb=0, skaev=0., br=None):
    fo = F(f, st); w = fo.measureText(s); c.save(); c.translate(x, y)
    if br: c.scale(br / w, 1)
    if skaev: c.skew(skaev, 0)
    x0 = -w / 2 if mid else 0
    if streg: c.drawString(s, x0, 0, fo, P(streg, Style=skia.Paint.kStroke_Style, StrokeWidth=sb, StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s, x0, 0, fo, P(col)); c.restore(); return w
def raster(c, w, h, cx, cy, r0, r1, col, d=17):
    """rasterprikker, der bliver mindre udad"""
    p = P(col)
    for j in range(int(h / d) + 2):
        for i in range(int(w / d) + 2):
            x, y = (i + .5 * (j % 2)) * d, j * d * .87; q = math.hypot(x - cx, y - cy); k = 1 - (q - r0) / (r1 - r0)
            if .06 < k: c.drawCircle(x, y, d * .56 * min(1, k) ** .5, p)
def straaler(c, cx, cy, n, r, col, v0=0., b=.5):
    for i in range(n):
        a = v0 + i * 2 * math.pi / n; w = math.pi / n * b; q = skia.Path(); q.moveTo(cx, cy); q.lineTo(cx + r * math.cos(a - w), cy + r * math.sin(a - w)); q.lineTo(cx + r * math.cos(a + w), cy + r * math.sin(a + w)); q.close(); c.drawPath(q, P(col))
def stjerne(c, cx, cy, r, col, k=.42, n=5, v=-math.pi / 2, streg=None):
    q = skia.Path()
    for i in range(2 * n):
        a = v + i * math.pi / n; z = r if i % 2 == 0 else r * k; (q.moveTo if i == 0 else q.lineTo)(cx + z * math.cos(a), cy + z * math.sin(a))
    q.close(); c.drawPath(q, P(col) if streg is None else P(col, Style=skia.Paint.kStroke_Style, StrokeWidth=streg, StrokeJoin=skia.Paint.kMiter_Join))
def rude14(c, x, y, r):
    """faremærket 1.4G"""
    c.save(); c.translate(x, y); c.rotate(45); c.drawRect(skia.Rect.MakeLTRB(-r, -r, r, r), P(HV)); c.drawRect(skia.Rect.MakeLTRB(-r + 9, -r + 9, r - 9, r - 9), P(SO, Style=skia.Paint.kStroke_Style, StrokeWidth=6)); c.restore(); tx(c, '1.4G', x, y + 8, r * .72, 'inter-900', SO); tx(c, '1', x, y + r * 1.05, r * .36, 'inter-900', SO)
IK = ('hjerte', 'plus', 'boble')
def ikon(c, n):
    p = P(R)
    if n == 'hjerte': q = skia.Path(); q.moveTo(0, 130); q.cubicTo(-190, -10, -130, -150, 0, -62); q.cubicTo(130, -150, 190, -10, 0, 130); c.drawPath(q, p)
    if n == 'plus': c.drawRect(skia.Rect.MakeLTRB(-120, -34, 120, 34), p); c.drawRect(skia.Rect.MakeLTRB(-34, -120, 34, 120), p)
    if n == 'boble': c.drawRoundRect(skia.Rect.MakeLTRB(-135, -100, 135, 70), 46, 46, p); q = skia.Path(); q.moveTo(-80, 50); q.lineTo(-96, 140); q.lineTo(10, 60); q.close(); c.drawPath(q, p); [c.drawCircle(x, -15, 21, P(HV)) for x in (-66, 0, 66)]
def front(fil='front', titel='STJERNESKUD', under='32 SKUD', w=2160, h=1440, linje=None):
    BR_ = 1960 if len(titel) > 6 else 1500
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(SO); cx, cy = w * .5, h * .50
    straaler(c, cx, cy, 30, 1900, R, .05, .62); raster(c, w, h, cx, cy, 380, 1150, HV); straaler(c, cx, cy, 30, 1900, SO, .05 + math.pi / 30, .5)
    stjerne(c, cx, cy + 30, 700, SO); stjerne(c, cx, cy + 30, 640, R); stjerne(c, cx, cy + 30, 640, HV, streg=16)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, w, 150), P(SO)); tx(c, 'SHOOTER GANG', w / 2, 118, 112, 'inter-900', HV, br=1160); stjerne(c, 320, 80, 52, R); stjerne(c, w - 320, 80, 52, R)
    c.save(); c.translate(cx, cy + 150); c.rotate(-5); tx(c, titel, 14, 18, 460, 'anton', SO, streg=SO, sb=78, br=BR_); tx(c, titel, 0, 0, 460, 'anton', HV, streg=SO, sb=36, br=BR_); c.restore()
    c.save(); c.translate(w - 330, h - 330); c.rotate(9); c.drawCircle(0, 0, 232, P(SO)); c.drawCircle(0, 0, 214, P(HV)); ikon(c, under) if under in IK else (tx(c, under.split()[0], 0, 46, 250, 'anton', SO), tx(c, under.split()[1], 0, 140, 92, 'anton', R)); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(0, h - 120, w, h), P(HV)); tx(c, linje, w / 2, h - 28, 96, 'anton', SO) if linje else tx(c, 'KATEGORI F2  ·  HOLD 25 M AFSTAND  ·  BRUG BRILLER  ·  GÅ ALDRIG TILBAGE TIL EN FUSER', w / 2, h - 40, 54, 'barlow-condensed-800', SO, br=w - 330)
    rude14(c, 210, h - 330, 96); tx(c, 'CE', 210, h - 175 + 6, 0.1, 'inter-900', HV)
    c.drawCircle(480, h - 330, 88, P(HV)); c.drawCircle(480, h - 330, 88, P(R, Style=skia.Paint.kStroke_Style, StrokeWidth=18)); tx(c, '18', 480, h - 296, 96, 'inter-900', SO)
    S.makeImageSnapshot().save(f'{ROD}/bl/{fil}.png')
def side():
    w, h = 2160, 1440; S = skia.Surface(w, h); c = S.getCanvas(); c.clear(R); raster(c, w, h, w, h, 0, 1500, SO, 20); c.drawRect(skia.Rect.MakeLTRB(130, 180, w - 130, h - 260), P(HV)); tx(c, 'BRUGSANVISNING', 200, 330, 120, 'anton', SO, mid=False)
    for i, l in enumerate(('1. Stil batteriet på et fast og plant underlag.', '2. Støt det med sand eller fliser.', '3. Tænd lunten med strakt arm.', '4. Gå straks mindst 25 meter væk.', '5. Gå aldrig tilbage til en fuser.', '6. Vent til skud nummer 32.')): tx(c, l, 200, 470 + i * 106, 80, 'barlow-condensed-600', SO, mid=False)
    r = np.random.default_rng(3); x = 1500.
    while x < 1950: b = r.integers(1, 5) * 5; c.drawRect(skia.Rect.MakeLTRB(x, 940, x + b, 1130), P(SO)); x += b + r.integers(1, 4) * 6
    tx(c, 'STJERNESKUD', w / 2, h - 70, 170, 'anton', HV); S.makeImageSnapshot().save(f'{ROD}/bl/side.png')
if __name__ == '__main__': front(); side(); front('like', 'LIKE', 'hjerte', linje='HVIS DEN RAMTE'); front('folg', 'FØLG', 'plus', linje='FOR MERE'); front('skriv', 'SKRIV', 'boble', linje='HVAD DU SYNES'); I = [cv2.resize(cv2.imread(f'{ROD}/bl/{n}.png'), (600, 400), interpolation=3) for n in ('like', 'folg', 'skriv')]; cv2.imwrite(f'{ROD}/sg/et.jpg', np.hstack(I))
