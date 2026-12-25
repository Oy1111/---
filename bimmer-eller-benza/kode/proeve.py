"""tre færdige prøvebilleder: ROD=arbejdsmappe python3 proeve.py a b c"""
import sys; from skaerm import *; import maerker as MK
from lys import fremkald, skrift, stak, vandmaerke, maerkat, gem, CREME
PW, PH = 620, 1120; FX, FY = 70, 210                                       # siden i LCD-pixels, og fotoets hjørne
A_ = (1., .60, .10); TONE = ((-.010, .0, .022), (.0, .0, .0))
def side(I, top=1., pris='1.000.000 kr.', titel='BMW M8 eller Mercedes E-klasse'):
    P = np.zeros((PH, PW, 3), f32); P[:] = LY.hxl('0c0e12'); h, w = I.shape[:2]; P[FY:FY + h, FX:FX + w] = I
    def t(c):
        rr(c, 0, 0, PW, 46, 0, (26, 29, 35)); rr(c, 60, 10, 470, 36, 13, (12, 14, 18)); tx(c, 'bimmer-eller-benza', 78, 28, 12.5, (150, 158, 170), False)
        top and (tx(c, 'Forsiden  ›  Biler  ›  Drømmebil', FX, 176, 11, (120, 128, 140), False), tx(c, titel, FX, 200, 19))
        y = FY + h + 34; tx(c, pris, FX, y, 27, AMB); tx(c, 'Kontantpris', FX, y + 18, 11, (130, 138, 150), False); rr(c, FX + w - 150, y - 22, FX + w, y + 14, 6, AMB); tx(c, 'Skriv til sælger', FX + w - 75, y + 1, 13, (20, 16, 8), just='m')
        for i, (a, b) in enumerate((('Årgang', '2024'), ('Kilometer', '0'), ('Leveringstid', 'Vi venter …'))): yy = y + 52 + 30 * i; rr(c, FX, yy + 10, FX + w, yy + 11, 0, (40, 44, 52)); tx(c, a, FX, yy, 13, (140, 148, 160), False); tx(c, b, FX + w, yy, 13, just='h')
    return paa(P, lag(PW, PH, t))
def hjul(P, cx, cy, r, fase, navn, proc):
    def t(c):
        c.drawCircle(cx, cy, r * 1.75, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(cx, cy), r * 1.75, [0xF0060709, 0xC0060709, 0x00060709], [0, .62, 1])))
        for i in range(12): a = (i / 12) * 2 * math.pi; k = ((fase - i / 12) % 1); p = farve(AMB if k < .5 else (210, 216, 226), .10 + .90 * (1 - k) ** 2.2); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(r * .15); p.setStrokeCap(skia.Paint.kRound_Cap); c.drawLine(cx + r * .82 * math.sin(a), cy - r * .82 * math.cos(a), cx + r * 1.12 * math.sin(a), cy - r * 1.12 * math.cos(a), p)
        MK.logo(c, navn, cx, cy, r * 1.05, farve='#eef2f8' if 'stjerne' in navn else None, skygge=None); tx(c, f'Indlæser … {proc} %', cx, cy + r * 1.62, r * .27, just='m')
    return paa(P, lag(PW, PH, t))
def boks(P, x, y, b, titel, L, knap, mus=None):
    h = 62 + 17 * len(L) + 34
    def t(c):
        for i in range(10): rr(c, x - 10 + i, y - 4 + i, x + b + 10 - i, y + h + 16 - i, 14, (0, 0, 0), .07)
        rr(c, x, y, x + b, y + h, 7, (206, 210, 217)); rr(c, x, y, x + b, y + 24, 7, (172, 178, 188)); rr(c, x, y + 14, x + b, y + 24, 0, (172, 178, 188)); tx(c, titel, x + 10, y + 16.5, 11, (50, 56, 66)); tx(c, '×', x + b - 11, y + 18, 16, (70, 76, 88), just='m')
        c.drawCircle(x + 27, y + 55, 13, farve((214, 40, 36))); tx(c, '×', x + 27, y + 62.5, 22, (255, 255, 255), just='m')
        for i, s in enumerate(L): tx(c, s, x + 50, y + 51 + 17 * i, 14 if i == 0 else 12, (24, 27, 33) if i == 0 else (86, 92, 104), i == 0)
        rr(c, x + b - 92, y + h - 34, x + b - 10, y + h - 11, 5, AMB); tx(c, knap, x + b - 51, y + h - 18.5, 11.5, (30, 20, 4), just='m'); mus and pil(c, x + b - 42, y + h - 20, 1.15)
    return paa(P, lag(PW, PH, t))
def a():
    I, _ = loader(foto('bmw') * .8, 60, 30, .30); P = side(I); P = boks(P, 197, 462, 204, 'Drømmebilen', ['Ramte ikke millionen', 'Prøver igen om 7 dage.'], 'Prøv igen', True)
    L = film(P, 299, 458, 4.95, tx=.11, ty=-.05, ro=.03, t=0, eks=1.2, aab=6, fokus=.985); I = fremkald(L, 0, eks=1.25, gloed=.10, korn=.022, vig=.72, tone=TONE)
    I = skrift(I, stak(196, dict(ord=[('HVIS', 0), ('DE', 0), ('IKKE', 0), ('RAMMER', 0)], st=112, til=9), dict(ord=[('MILLEN', 0)], st=330, til=9, ind='slag', farve=A_)), 1.); return maerkat(vandmaerke(I), 'POV: du venter på din drømmebil', 1., y=1690)
def b(t=1., k=0.):
    I, y = loader(foto('benz'), 48, 12, .44); I = I.copy(); I[max(0, y - 2):y] = f32(LY.hxl('ffa41c')) * 1.3; P = side(I); P = hjul(P, 310, 520, 56, .3 + k * 1.2, 'mercedes-stjerne', 44)
    L = film(P, 302 + 16 * k, 466, 5.0 + .12 * k, tx=-.15 + .05 * k, ty=.04, ro=-.03, t=t, eks=1.25, lampe=(.1, .2), aab=6); I = fremkald(L, t, eks=1.25, gloed=.12, korn=.022, vig=.72, tone=TONE)
    return vandmaerke(skrift(I, stak(196, dict(ord=[('OG', 0), ('VI', 0)], st=112, til=9), dict(ord=[('VENTER', 0)], st=330, til=9, ind='slag')), 1.))
def c():
    P = side(foto('bmw'), 0); L = film(P, 310, 482, 2.2, tx=.03, ty=0, t=2, eks=1.25, aab=4); I = fremkald(L, 2, eks=1.3, gloed=.16, korn=.022, vig=.7, tone=TONE)
    return vandmaerke(skrift(I, stak(150, dict(ord=[('DRØMMER', 0), ('OM', 0), ('EN', 0)], st=112, til=9), dict(ord=[('BIMMER', 0)], st=330, til=9, ind='slag', farve=A_)), 1.))
if __name__ == '__main__':
    if sys.argv[1] == 'klip':                                                # proeve.py klip fra til mappe
        for n in range(int(sys.argv[2]), int(sys.argv[3])): gem(b(n / 30, n / 40), f'{sys.argv[4]}/{n:03d}.png')
        sys.exit()
    for q in sys.argv[1:]: gem(dict(a=a, b=b, c=c)[q](), f'{ROD}/p_{q}.png')
