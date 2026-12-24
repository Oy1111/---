"""OTTE FLADE UDSEENDER i ét loop paa 20 sekunder (brugeren 2026-12-24: "ny ide og ny stil for hver edit", ikke 3D hele tiden).
Bygget til de foerste 8 takter af Gilli, Kesi, Sivas - Rica, men hver scene er et eksempel, der kan kopieres til en hel video.

  MAT=mappe python3 otte.py ark ud.jpg [t1 t2 ...]      stills paa et ark
  MAT=mappe python3 otte.py bid ud.mp4 i n              bid i af n (uden lyd)
Materialet (fotos, filmklip og sang) ligger ikke i repoet: se listen i README.md i mappen look/."""
import sys, os, json, subprocess, functools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
from look import *
from look import _xy
import maerker, overgange
MAT = os.environ.get('MAT', '.').rstrip('/') + '/'; FPS, T = 30, 20.0
KLIP = (0., 2.55, 5.52, 7.62, 10.48, 12.80, 15.58, 18.16, T)
NAVNE = ('Blækfilm', 'Dørspion', 'Kæmpeprikker', 'Én farve', 'Afgangstavle', 'Telenovela', 'Fotokopi', 'Kontaktark')
ROED, HUD, BL = '#e6321f', '#f8f0dd', '#141115'

# ---------- 1. Blaekfilm: en gammel gyserfilm tegnet om i blaek, 12 tegninger i sekundet ----------
IND = dict(a=(1.10, 548, 1922, .52, 1.0), b=(1.52, 546, 1290, .505, .545), c=(2.0, 560, 1450, .49, .575))
@functools.lru_cache(6)
def _blaek(i, form):
    f = min(49, 1 + int(i * 1.58)); s, x, y, fx, fy = IND[form[0]]; q = saet(ind_(MAT + 'fri/skrig2_%02d.png' % f), x, y, s, fx, fy)
    if len(form) > 1: q = q[:, ::-1].copy()
    return rotoskop(q, i)
def ordsoejle(c, L, t, y, f, kant=None, n='smal', st=250, maks=930, luft=.80, x=W / 2, svag=0., kb=26):
    """linjer af ord oppefra: L = [[(ord, tid), ...], ...]. Hver linje fylder bredden"""
    for O in L:
        s = pas(' '.join(o for o, _ in O), n, maks, st); y += s * luft; ordrad(c, O, t, y, n, st, f, svag, maks, x, kant=kant, kb=kb); y += s * .06
    return y
def s1(t):
    i = int(t * 12 + 1e-4); form = 'a' if t < .58 else 'b' if t < .92 else 'c' if t < 1.40 else 'a-'; b, al = _blaek(i, form); nat = t >= 1.71; k = blod((t - 2.24) / .30)
    if k > 0:                                                                                         # ind i munden, til alt er sort
        z = math.exp(k * 3.3); mx, my = 531, 1494; M = np.array([[z, 0, lin(mx, W / 2, k) - mx * z], [0, z, lin(my, 1130, k) - my * z]], F32); b, al = (np.clip((cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) - .5) * min(6, 1 + z * .3) + .5, 0, 1) for q in (b, al)); b = np.maximum(b, kl((k - .8) / .2))
    u = trykt(farve(BL if nat else ROED), b, al, BL, ROED if nat else HUD)
    def f(c):
        if k > 0: c.save(); c.translate(W / 2, 1130); c.scale(1 + 3 * k, 1 + 3 * k); c.translate(-W / 2, -1130)
        if t < 1.24: ordsoejle(c, [[('HUN', .04), ('ER', .14)], [('SKØR', .24)], [('SKØR', .58)], [('SKØR', .92)]][:2 if t < .56 else 3 if t < .90 else 4], t, 225, HUD, BL, st=205, maks=700, svag=.0)
        elif not nat: ordsoejle(c, [[('HELT', 1.24)], [('LIGESOM', 1.40)]], t, 235, HUD, BL, st=330)
        else: ordsoejle(c, [[('GRISELDA', 1.71)], [('BLANCO', 2.19)]], t, 235, HUD, BL, st=400)
        if k > 0: c.restore()
    return tegn(u, f)

# ---------- 2. Doerspion: en sort doer i fire streger, og rapperen staar udenfor ----------
@functools.lru_cache(1)
def _gilli():
    """fotoet i fire flade toner"""
    a = ind_(MAT + 'fri/gilli.png'); a = cv2.resize(a, None, fx=1.6, fy=1.6, interpolation=cv2.INTER_CUBIC); a = np.clip(a, 0, 1); g = cv2.bilateralFilter((graa(a) * 255).astype(np.uint8), 11, 40, 11).astype(F32) / 255; g = slør(g, 1.6); h, w = g.shape; X, Y = _xy(w, h); m = np.clip((1 - np.hypot((X / w - .487) / .105, (Y / h - .455) / .175)) * 5, 0, 1); g = g * (1 - m) + np.minimum(g, .27) * m; u = np.zeros(g.shape + (3,), F32) + rgb('#0d0a09')
    for tr, f in ((.17, '#4a1b0b'), (.33, '#c44a12'), (.53, '#ff8a2b'), (.70, '#ffd49a')): u = bland(u, rgb(f), np.clip((g - tr) * 26 + .5, 0, 1))
    return np.dstack([u, np.clip((slør(a[..., 3], 1.4) - .5) * 5 + .5, 0, 1)])
SP = (540., 1080.)                                                                                    # doerspionens plads paa doeren
def s2(t):
    k = blod((t - 3.50) / .95); z = math.exp(k * math.log(13.6)); y0 = lin(SP[1], 1190, k); r = 31. * z * (ud((t - 2.55) / .16) if t < 2.75 else 1); slag = [q for q in (4.69, 4.92) if t >= q]; dt = t - slag[-1] if slag else 9.; ry = 20 * math.exp(-dt * 13) * math.sin(dt * 88) if dt < .5 else 0.
    iris = ind((t - 5.30) / .20); r += iris * 1500; u = farve('#0c0b0d')
    if r > 6:                                                                                        # manden udenfor; han kommer taettere paa for hvert bank
        n = 1 + .13 * len(slag); g = _gilli(); s = r / 31. / 13.6 * .86 * n if iris <= 0 else .86 * n; m = farve('#f3e4c6'); q = saet(g, W / 2 + 6 * math.sin(t * 2.1) * z / 13.6, y0 + r * .10 if iris <= 0 else 1190 + 42, s, .487, .50); m = over(m, q)
        if iris > 0: m = bland(m, rgb('#ffd21a'), np.full((H, W), blod((t - 5.32) / .16), F32))
        u = gennem(u, m, W / 2, y0, r)
    def f(c):
        c.save(); c.translate(W / 2, y0); c.scale(z, z); c.translate(-SP[0], -SP[1]); a = 1 - kl((z - 1.9) / 1.6)
        if a > 0:
            kd = blod((t - 2.55) / .42); st_ = lambda p, b, al: c.drawPath(delsti(p, kd), P(HUD, al * a, streg=b))          # doeren bliver tegnet streg for streg
            st_(sti((130, 2090), (130, 700), (950, 700), (950, 2090), luk=False), 7, .92); st_(sti((166, 2090), (166, 736), (914, 736), (914, 2090), luk=False), 4, .55); st_(rund(262, 1310, 556, 520, 6), 4, .55); st_(rund(392, 1180, 296, 58, 8), 6, .92)
            g = ud((t - 2.80) / .14); c.drawCircle(846, 1262, 25 * g, P(HUD, a)); c.drawPath(rund(842, 1254, 10, 96 * g, 5), P(HUD, a * g))
            q = (fjeder((t - 3.11) / .22) if t > 3.11 else 0) * (1 - ind((t - 3.50) / .16))
            if q > .01: c.save(); c.translate(540, 896); c.scale(q, q); c.drawPath(rund(-140, -74, 280, 128, 10), P('#ff7a1c', a)); tekst(c, '3. TV', 0, 30, 'halvsmal', 104, P('#0c0b0d', a)); [c.drawCircle(sx * 118, -10, 6, P('#0c0b0d', a)) for sx in (-1, 1)]; c.restore()
        if iris <= 0: n1 = ud((t - 2.55) / .16) if t < 2.75 else 1; glasring(c, SP[0], SP[1], 31 * max(.05, n1), '#d9d2c4', '#77706a', .115); c.restore(); iris > 0 and glasring(c, W / 2, y0, r, '#d9d2c4', '#77706a', .115)
        if t > 4.6 and iris <= 0:
            for q in slag: bankering(c, W / 2, y0, r, t - q, '#ff7a1c', 3, .40, 13)
        a = 1 - iris * 1.6
        if a <= 0: return
        if t < 3.52: ordsoejle(c, [[('GIVER', 2.62), ('MIG', 2.96)], [('ADRESSEN', 3.11)]], t, 225, HUD, st=250, maks=880)
        elif t < 4.55: ordsoejle(c, [[('SIGER', 3.57), ('TIL', 3.72), ('MIG', 3.89)], [('JEG', 4.04), ('SKAL', 4.18), ('KOMME', 4.38)]], t, 225, HUD, BL, st=250, maks=900, kb=18)
        else: ordsoejle(c, [[('OG', 4.57), ('BANKE', 4.69), ('PÅ', 4.92)]], t, 225, '#ff7a1c', BL, st=380, maks=940, kb=18)
    return ryk(tegn(u, f), 0, ry)

# ---------- 3. Kaempeprikker: fotoet er kun prikker, og prikkerne skifter motiv ----------
GUL = '#ffd21a'
@functools.lru_cache(4)
def _moerk(n):
    if n == 'kesi': return moerke(saet(ind_(MAT + 'por/kesi_fri.png'), 540, 1186, *KESI), .95, 1.12, 1.45)
    if n == 'sivas': return moerke(saet(ind_(MAT + 'por/sivas_fri.png'), 540, 1140, *SIVAS), .95, 1.10, 1.45)
    return np.zeros((H, W), F32)
KESI, SIVAS = (1.42, .52, .55), (1.42, .505, .47)
def s3(t):
    a, b, k = (None, 'kesi', ud((t - 5.54) / .20)) if t < 6.02 else ('kesi', 'sivas', blod((t - 6.02) / .17)) if t < 7.12 else ('sivas', None, blod((t - 7.12) / .16)); da, db = _moerk(a), _moerk(b); d = da * (1 - k) + db * k; ring = 6.52 < t < 7.12; x = 13 * math.sin(t * 118) if ring else 0
    if t > 7.12: Y, X = _xy()[1], _xy()[0]; v = np.hypot(X - 540, Y - 1180); d = np.maximum(d, np.clip(.62 * (.5 + .5 * np.cos(v / 74 - (t - 7.2) * 21)) * np.clip((v - 330) / 120, 0, 1), 0, 1) * k)
    boelge = lambda X, Y: 1 + (.24 * np.cos(np.hypot(X - 540, Y - 1180) / 44 - t * 34) if ring else .10 * np.sin(X / 90 + t * 9) if t < 6.5 else 0)
    u = farve(GUL); s = 31
    def f(c):
        c.save(); c.translate(x, 0); prikker(c, d, s, 45, BL, k=boelge); c.restore()
        if t > 7.12: q = fjeder((t - 7.17) / .30); z = 1 + .05 * math.sin((t - 7.2) * 60) * math.exp(-(t - 7.2) * 5); c.save(); c.translate(540, 1180); c.rotate(7 * math.sin(t * 60)); c.scale(q * z, q * z); maerker.logo(c, 'tango', 0, 0, 470, skygge=None); c.restore()
        if t < 6.50: ordsoejle(c, [[('PAPI', 5.60)], [('PAPI', 6.09)]][:1 if t < 6.05 else 2], t, 190, BL, GUL, st=300, maks=620, kb=26)
        elif t < 7.12: ordsoejle(c, [[('HUN', 6.40), ('RINGER', 6.58)], [('TIL', 6.85), ('MIN', 6.99)]], t, 190, BL, GUL, st=270, maks=900, kb=26)
        else: ordsoejle(c, [[('TANGO', 7.20)]], t, 200, BL, GUL, st=430, maks=900, kb=26)
        q = ind((t - 7.44) / .18)
        if q > 0: c.drawCircle(540, 1180, q * 1500, P('#25d366'))
    return tegn(u, f)

# ---------- 4. En farve: hele skaermen er WhatsApp-groen ----------
SLAG4 = [7.64 + i * .15625 for i in range(8)]; TAL4 = (1, 4, 11, 26, 47, 72, 99, '99+')
def s4(t):
    u = farve('#25d366'); n = [i for i, q in enumerate(SLAG4) if t >= q]; dt = t - SLAG4[n[-1]] if n else 9; bump = math.exp(-dt * 11) if n else 0; ud4 = ind((t - 10.12) / .36)
    def f(c):
        if t > 9.95: fartstriber(c, t, '#ffffff', 22, a=min(1, (t - 9.95) / .1) * .92)
        for i, q in enumerate(SLAG4):                                                                 # en besked rammer logoet paa hver sekstendedel
            v, k = (.6, 2.5, -.5, 3.6, 1.2, 4.3, 2.0, 5.4)[i], (t - q + .15) / .15
            if 0 < k < 1 and t > 7.62: d = lin(900, 300, k); c.save(); c.translate(540 + d * math.cos(v), 1150 + d * math.sin(v) * 1.05); c.rotate((-12, 14)[i % 2]); boble(c, -90, 62, 210, 118, 36); [c.drawCircle(-38 + j * 52, 3, 11, P('#25d366')) for j in range(3)]; c.restore()
            elif 0 <= t - q < .22: k = (t - q) / .22; [c.drawCircle(540 + (330 + 330 * ud(k)) * math.cos(v + (j - 2) * .22), 1150 + (330 + 330 * ud(k)) * math.sin(v + (j - 2) * .22), 17 * (1 - k), P('#ffffff')) for j in range(5)]
        c.save(); c.translate(ud4 * 1500, 0); c.skew(-.55 * ud4, 0)
        k = blod((t - 8.84) / .24); q = fjeder((t - 7.56) / .20) if t < 7.95 else 1.; x, y, b = lin(540, 218, k), lin(1150, 760, k), lin(760, 236, k); c.save(); c.translate(x, y); c.rotate(9 * bump * (-1) ** len(n) * (1 - k)); c.scale(q * (1 + .10 * bump), q * (1 - .06 * bump)); maerker.logo(c, 'whatsapp', 0, 0, b, skygge=None); c.restore()
        if n: taeller(c, TAL4[n[-1]], x + b * .42, y - b * .42, lin(104, 34, k), 1 + .42 * bump)
        if t < 8.86: ordsoejle(c, [[('BOMBARDERER', 7.64)], [('MIN', 8.28), ('WHATSAPP', 8.42)]], t, 205, '#ffffff', st=300, maks=940)
        else:
            ordsoejle(c, [[('SIGER', 8.90), ('TIL', 9.07), ('MIG', 9.21)]], t, 205, '#ffffff', st=270, maks=940); z = fjeder((t - 8.98) / .24)
            if z > 0:
                L, B = [[('DER', 9.35), ('SKAL', 9.47)]], 880; HB = lin(230, 640, fjeder((t - 9.27) / .20)) if t > 9.27 else 230; c.save(); c.translate(0, 0); boble(c, 96, 960 + HB, lin(400, B, kl((HB - 230) / 400)), HB, 70, '#ffffff', k=max(.02, min(1.03, z)))
                if t < 9.30: z > .9 and [c.drawCircle(196 + i * 98, 960 + 115 - 16 * max(0, math.sin(t * 15 - i * .9)), 27, P('#9aa5a0')) for i in range(3)]
                else: ordsoejle(c, L[:1], t, 985, BL, st=250, maks=760, x=536); fy = 1190; ordsoejle(c, [[('FART', 9.69), ('PÅ', 9.97)]], t, fy, '#128c4a', st=560, maks=790, x=536, luft=.86)
                c.restore()
        c.restore()
    return tegn(u, f)

# ---------- 5. Afgangstavle ----------
BYER = (('BOGOTÁ', 10.62), ('MEXICO', 11.10), ('FIJI', 11.59), ('PARIKIA', 11.89))
def s5(t):
    u = farve('#0c0c0e'); ry = sum(9 * math.exp(-(t - q) * 14) * math.sin((t - q) * 80) for _, q in BYER if t >= q)
    def f(c):
        c.translate(0, ry); tavlelinje(c, 'AFGANG', 66, 330, 96, 142, t, 10.62, 6, 6, 0., seed=9, f=GUL, foer=.2); tavlelinje(c, '0:47', 700, 330, 74, 142, t, 10.72, 4, 6, .02, seed=11, foer=.2)
        for i, (s, q) in enumerate(BYER): tavlelinje(c, s, 66, 660 + i * 262, 130, 226, t, q, 7, 6.4, .020, seed=i + 1, f=GUL if q <= t < q + .46 or (i == 3 and t >= q) else '#f4f1e6', foer=.62)
    return tegn(u, f)

# ---------- 6. Telenovela: rigtig gammel farvefilm med gule undertekster ----------
@functools.lru_cache(4)
def _klip(n): return Klip(MAT + 'bil/' + n)
def s6(t):
    if t < 13.86: a = udsnit(_klip('smil')(t - 12.8 + .92), .575, .47, spring(t, (13.14, 13.52), .34) * (1 + .05 * (t - 12.8)))
    else: a = udsnit(_klip('par')(t - 13.86 + 1.7), lin(.70, .645, blod((t - 14.1) / .9)), .47, 1.30 * spring(t, (14.19, 14.52), .26) * (1 + .03 * (t - 13.86)))
    a = farvefilm(a); Y = _xy()[1]; a = a * np.clip(1 - .72 * np.clip((620 - Y) / 620, 0, 1) ** 1.2 - .62 * np.clip((Y - 1240) / 500, 0, 1), 0, 1)[..., None]; a = korn(a, t, .035, 24)
    def f(c):
        q = ud((t - 12.80) / .3); tekst(c, 'Rica', 540, 400, 'serif', 330, P('#0a0a0a', .55 * q, slor=16)); tekst(c, 'Rica', 540, 392, 'serif', 330, P('#ffe9b0', q)); tekst(c, 'capítulo 47', 540, 478, 'let', 46, P('#ffe9b0', .92 * q), sp=.10)
        if t < 13.12: undertekst(c, ['Hun siger:'], 1372, 92)
        elif t < 13.86: undertekst(c, ['¿Cómo te llamas?'], 1372, 116)
        elif t < 14.17: undertekst(c, ['Siger: Sí.'], 1372, 104)
        else: undertekst(c, ['Kiko Harerra'] if t >= 14.50 else ['Kiko …'], 1372, 134)
    return tegn(a, f)

# ---------- 7. Fotokopi: toner paa hvidt og neonpapir, og et neonmaerkat ----------
SHAK = dict(a=('fri/sh_foto-01.png', 1.02, .50, .44), b=('fri/sh_cover-05.png', 1.36, .66, .40))
@functools.lru_cache(3)
def _ark7(n):
    """et kopieret ark som skia-billede"""
    f, s, fx, fy = SHAK[n]; w, h = 900, 1180; q = saet(ind_(MAT + f), w / 2, h * .53, s, fx, fy, w=w, h=h); m = kopi(q, .52, 7., .13, 3 if n == 'a' else 5, 1.15); a = bland(farve('#f6f5f0' if n == 'a' else '#ff4fa3', w, h), rgb('#17151a'), m * .97); return fra_np(np.clip(a, 0, 1))
def s7(t):
    u = papir('#e9e6dc', 5, .012)
    def f(c):
        q = max(0., t - 17.04) % .625; b = 1 + (.030 * math.exp(-q * 9) if 17.04 <= t < 18.1 else 0); c.translate(540, 1100); c.scale(b, b); c.translate(-540, -1100)
        for n, t0, x, y, r in (('a', 15.62, 520, 1150, -4.), ('b', 16.12, 566, 1210, 5.)):
            if t < t0 - .02 and n == 'b': continue
            k = ud((t - t0 + .02) / .15) if n == 'b' else 1; im = _ark7(n); laeg(c, im, x, lin(y - 1500, y, k), 860, lin(r * 3, r, k), skygge=(6, 10, 9, .34))
        if t > 16.12: tape(c, 590, 650, 230, 66, -3, seed=3); 
        if t < 16.38: ordsoejle(c, [[('AI', 15.66), ('AI', 16.15)]], t, 170, BL, st=430, maks=760)
        else:
            c.save(); c.translate(540, 330); c.rotate(-2.4); c.drawRect(rekt(-452, -108, 904, 178), P((0, 0, 0), .20, slor=8)); c.drawRect(rekt(-456, -116, 912, 178), P('#fbfaf5')); ordrad(c, [('HUN', 16.41), ('VIL', 16.59), ('VÆRE', 16.72), ('MIN', 16.92)], t, 24, 'maskine', 150, BL, 0., 800, 0); c.restore()
            if t > 17.30: H7 = (838, 742, 104); fedtstift(c, sti((H7[0], H7[1] + H7[2]), (H7[0] - 1.55 * H7[2], H7[1] - .1 * H7[2], H7[0] - .85 * H7[2], H7[1] - 1.15 * H7[2], H7[0], H7[1] - .35 * H7[2]), (H7[0] + .85 * H7[2], H7[1] - 1.15 * H7[2], H7[0] + 1.55 * H7[2], H7[1] - .1 * H7[2], H7[0] + 4, H7[1] + H7[2] + 6), luk=False), blod((t - 17.30) / .32), '#eaff1f', 26, 6)
            if t >= 17.0: c.save(); c.rotate(-1.6, 540, 1560); neonstreg(c, 60, 1532, 1040, 1532, 300, ud((t - 17.02) / .26), '#eaff1f', 1., 3, skia.BlendMode.kSrcOver); ordrad(c, [('SHAKIRA', 17.04)], t, 1640, 'smal', 420, BL, 0., 930); c.restore()
    u = tegn(u, f)
    if t < 15.94:                                                                                     # lyset koerer ned over filmbilledet, og bag det ligger kopien
        y = lin(-120, 2060, (t - 15.58) / .36); u = kopilys(bland(s6(15.56) * .9, u, np.clip((y - _xy()[1]) / 6, 0, 1)), y, 1.15)
    return u

# ---------- 8. Kontaktark: alle otte paa fotografens ark. Fedtstiften vaelger den foerste, og filmen begynder forfra ----------
FT = (0., 4.98, 5.95, 8.62, 12.40, 13.70, 18.16, None, None); FB, FH, KA, MR = 253.125, 450., 44., 44.
def _felt(i): sp, r = i % 3, i // 3; return 20 + sp * (FB + 2 * KA + 9) + KA, 392 + r * (FH + MR)          # hjoernet af billede nr. i + 1
@functools.lru_cache(12)
def _still(i):
    f = MAT + 'ark/%d.png' % (i + 1)
    if i == 7: q = saet(ind_(MAT + 'por/sivas_fri.png'), 540, 960, *SIV8); g = moerke(q, 1., 1.15, 1.35); return fra_np(bland(farve('#d9d7d2'), rgb('#0e0d0f'), g * .97))
    return fra_np(ind_(f))
SIV8 = (1.5, .51, .47)
@functools.lru_cache(1)
def _bund8():
    """arket med filmstrimler, huller og skrift i dobbelt stoerrelse"""
    def f(c):
        c.drawRect(rekt(0, 0, W, H), P('#050505'))
        for s in range(3):
            x = 20 + s * (FB + 2 * KA + 9); filmstribe(c, x, 356, FB + 2 * KA, H - 356, 3, kant=KA)
            for r in range(3):
                X, Y = _felt(s + 3 * r); c.save(); c.translate(x + KA - 7, Y + 150); c.rotate(-90); tekst(c, 'KODAK 400TX', 0, 0, 'skilt', 13, P('#e9b64a', .95), sp=.08); c.restore(); c.save(); c.translate(x + FB + KA + 8, Y + 300); c.rotate(90); tekst(c, '%dA' % (s + 3 * r + 1), 0, 0, 'skilt', 15, P('#e9b64a', .95)); c.restore()
    return flade(W, H, f, 2.)
@functools.lru_cache(1)
def _skrift(): import streg; return streg
def s8(t):
    ud8, ind8 = blod((t - 18.16) / .42), blod((t - 19.40) / .58)
    def kam(i, k): X, Y = _felt(i); z = math.exp(lin(math.log(W / FB), 0, k)); return z, lin(X + FB / 2, W / 2, (z * 0 + 1) * (1 - (z - 1) / (W / FB - 1))), lin(Y + FH / 2, H / 2, 1 - (z - 1) / (W / FB - 1))
    z, cx, cy = kam(6, ud8) if t < 19.2 else kam(0, 1 - ind8); u = farve('#050505')
    def f(c):
        c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy); c.drawImageRect(_bund8(), rekt(0, 0, W, H), LIN)
        for i in range(9):
            X, Y = _felt(i)
            if i < 8: c.drawImageRect(_still(i), rekt(X, Y, FB, FH), LIN)
            else: c.drawRect(rekt(X, Y, FB, FH), P('#cfccc6')); tekst(c, '?', X + FB / 2, Y + 300, 'tusch', 260, P('#e8291c')); [tekst(c, s, X + FB / 2, Y + 366 + j * 46, 'haand', 46, P('#141115')) for j, s in enumerate(('din', 'næste sang'))]
        a = 1 - kl((z - 1.6) / 1.2) if t < 19.2 else 1.
        for i, s in enumerate(NAVNE): X, Y = _felt(i); tekst(c, '%d %s' % (i + 1, s), X + FB / 2, Y + FH + 31, 'haand', 36, P('#ffffff', a))
        ordrad(c, [('HADIDA', 18.27), ('GERICA?', 18.78)], t, 312, 'tusch', 190, '#e8291c', 0., 960, rot=-2)
        X, Y = _felt(0); fedtstift(c, firkantom(X - 20, Y - 16, X + FB + 20, Y + FH + 46, 4), blod((t - 18.94) / .40), '#ffffff', 13, 2)
    u = tegn(u, f); return u

# ---------- samlet ----------
def raa(t):
    n = max(i for i, q in enumerate(KLIP[:-1]) if t >= q - 1e-6); u = (s1, s2, s3, s4, s5, s6, s7, s8)[n](t)
    if n == 4 and t < 10.66: u = overgange.klap((s4(10.4667) * 255).astype(np.uint8), (np.clip(u, 0, 1) * 255).astype(np.uint8), blod((t - 10.48) / .18)).astype(F32) / 255
    if n == 4 and t > 12.56: u = overgange.skak((np.clip(u, 0, 1) * 255).astype(np.uint8), (np.clip(s6(12.80), 0, 1) * 255).astype(np.uint8), (t - 12.56) / .24).astype(F32) / 255
    return u, n
def maerkat(c, s, x, y, st=40, a=1.):
    b = bredde(s, 'let', st); c.drawPath(rund(x - b / 2 - 26, y - st * .95, b + 52, st * 1.62, st * .44), P('#0b0b0c', .94 * a)); tekst(c, s, x, y + st * .24, 'let', st, P('#ffffff', a))
def billede(t):
    t = t % T; u, n = raa(t); u = korn(u, t, .012, 15)
    def f(c):
        pov = (1 - kl((t - 3.85) / .2)) if t < 10 else kl((t - 19.74) / .2); u8 = 1 - kl((t - 19.44) / .16)
        if pov > 0: maerkat(c, 'POV: 8 nye stilarter, ingen 3D', 540, 148, 42, pov)
        if n < 7: maerkat(c, '%d. %s' % (n + 1, NAVNE[n]), 540, 1716, 44)
        else: u8 > 0 and maerkat(c, '8. ' + NAVNE[7], 540, 120, 44, u8); pov > 0 and maerkat(c, '1. ' + NAVNE[0], 540, 1716, 44, pov)
        c.save(); tekst(c, 'RAPFRADK', 540, 992, 'halvsmal', 42, P('#000000', .22, streg=4), sp=.30); tekst(c, 'RAPFRADK', 540, 992, 'halvsmal', 42, P('#ffffff', .34), sp=.30); c.restore()
    return tegn(u, f)
def stills():
    os.makedirs(MAT + 'ark', exist_ok=True)
    for i, q in enumerate(FT):
        if q is not None: u, _ = raa(min(q, KLIP[i + 1] - .001 if i < 7 else q) if i != 6 else 18.155); cv2.imwrite(MAT + 'ark/%d.png' % (i + 1), np.clip(korn(u, q, .012, 15)[..., ::-1] * 255 + .5, 0, 255).astype(np.uint8))
if __name__ == '__main__':
    cv2.setNumThreads(int(os.environ.get('TR', 2))); v = sys.argv
    if v[1] == 'stills': stills()
    elif v[1] == 'ark':
        o = [cv2.resize(np.clip(billede(float(q))[..., ::-1] * 255 + .5, 0, 255).astype(np.uint8), (360, 640), interpolation=cv2.INTER_AREA) for q in v[3:]]; k = int(os.environ.get('SP', 5)); o += [np.zeros_like(o[0])] * (-len(o) % k); cv2.imwrite(v[2], np.vstack([np.hstack(o[i:i + k]) for i in range(0, len(o), k)]))
    elif v[1] == 'bid':
        i, n = int(v[3]), int(v[4]); N = int(round(T * FPS)); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', v[2]], stdin=subprocess.PIPE)
        for q in range(N * i // n, N * (i + 1) // n): p.stdin.write(np.ascontiguousarray(np.clip(billede(q / FPS) * 255 + .5, 0, 255).astype(np.uint8)).tobytes())
        p.stdin.close(); sys.exit(p.wait())
