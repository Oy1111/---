"""Prøve på byggeklodserne (30 s, 100 slag i minuttet, ingen lyd): vi sidder ved en dugget rude, hånden tørrer den,
og gaden udenfor skifter materiale, hver gang et ord bliver til den ægte ting: Netto, Lidl, bus 5C, Mercedes, BMW, Audi, Danske Bank,
Rolex, girokort, Nokia og iPhone. Ruden dugger til igen, og så starter den forfra.

    python3 proeve.py billede 7.9 ud.png          ét billede
    python3 proeve.py ark ark.jpg 1 4 7 10        flere tider på ét ark
    python3 proeve.py render ud.mp4 [processer]   hele videoen"""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from faelles import *
import by, bil, maske, seddel, seddeltaeller, kaede, papirer, skilte, streg, overgange, rude as R, maerker, udklip, skaerme, automat
from materialer import saet_ord
B = .6; T = 30.; FPS = 30; V = 2160 * 1130 / 1500 * 10 / T                                            # farten går op i hele rækker, så gaden passer i loopet
NAT = ('neon', 'krom', 'guld', 'papir', 'kridt'); LAK = {'ler': '#1f5fb0', 'voks': '#8f1d2c', 'gele': '#8f1d2c', 'tegneserie': '#c8242c'}
BUTIK = ('7-ELEVEN', 'MATAS', "MCDONALD'S", 'NORDEA', 'REMA 1000', 'DANSKE BANK')
def puls(t): return math.exp(-7 * (t % B))
def hop(t, t0, hv=.16, over=.16): return 0. if t < t0 else fjeder((t - t0) / hv, over) if t < t0 + 1.2 else 1.
def gade(c, mat, t, ting=None, bil_=True, zoom=1.):
    x = -V * t; c.save(); c.translate(540, 1420); c.scale(zoom, zoom); c.translate(-540, -1420); by.himmel(c, mat, nat=mat == 'papir'); by.koer(c, by.raekke(mat, 1, 'nat' if mat in NAT else 'dag', butikker=BUTIK if mat not in ('strik', 'linoleum') else ()), x, 1420, 1130 * (1 + .006 * puls(t)))
    if ting: ting(c)
    by.bund(c, mat, x, 1400, nat=mat == 'papir')
    if bil_: bil.tegn(c, mat, 540 + 14 * math.sin(2 * math.pi * t / 4.), 1705 - 7 * abs(math.sin(math.pi * t / B)), 900, 'side', hjul=360 * 34 * t / T, sloer=4, lak=LAK.get(mat, '#17191d'))
    c.restore()
def flade_(f):
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(skia.ColorBLACK); f(c); return (til_np(S)[..., :3] * 255 + .5).astype(np.uint8)
# ---------- scenerne ----------
_RUDE = R.Rude(None, dug=1.42, farve='#e6ebee', seed=2)
TING = [R.Skriv('HVOR SKAL', 540, 740, 128, .20, .98, .24, 3), R.Skriv('VI HEN?', 540, 1000, 165, 1.02, 1.62, .22, 3, 3), R.Toer(((1010, 760), (560, 690), (60, 840)), 470, 1.98, 2.16), R.Toer(((40, 1180), (520, 1110), (1060, 1240)), 480, 2.32, 2.50), R.Toer(((1080, 1620), (540, 1560), (0, 1640)), 520, 2.64, 2.82)]
SLUT = [R.Skriv('LIKE ♥', 540, 700, 172, 26.70, 27.24, .20, 2, 5), R.Skriv('FØLG', 540, 1010, 172, 27.30, 27.78, .20, 2, 6), R.Skriv('SKRIV', 540, 1320, 172, 27.90, 28.44, .20, 2, 7)]
def rudescene(t):
    a = flade_(lambda c: gade(c, 'papir', t)).astype(np.float32) / 255; slut = t > 26; ting = SLUT if slut else TING; o = _RUDE.tegn(t, ting, bag=a)
    if slut and t > 29.2: k = blod(del_(t, 29.2, 29.9)); o = o * (1 - k) + _RUDE.taage * k                                                                    # duggen lukker sig over ordene
    if not slut and t > 2.78: k = blod(del_(t, 2.78, 3.0)); o = o * (1 - k) + a * k
    def f(c):
        c.drawImage(fra_np(np.dstack([np.clip(o, 0, 1), np.ones((H, W), np.float32)]).astype(np.float32)), 0, 0)
        if slut: return
        for i, q in enumerate(TING[2:]):
            if q.t0 - .16 <= t <= q.t1 + .10:
                x, y, v = R.haandsted(q, t); u = R.haandsted(q, min(q.t1, t + 1 / 30)); w = del_(t, q.t0 - .16, q.t0); z = del_(t, q.t1, q.t1 + .10); fr = 1 if q.pkt[0][0] > 540 else -1; R.haand(c, x + fr * 700 * (1 - ud(w)) - fr * 760 * ind(z), y + 260 * (1 - w) + 200 * z, 470, -fr * 15 + v[0] * .4 if hasattr(v, '__len__') else -fr * 15, spor=((u[0] - x) * .6 if 0 < del_(t, q.t0, q.t1) < 1 else 0, (u[1] - y) * .6 if 0 < del_(t, q.t0, q.t1) < 1 else 0))
    return flade_(f)
def papirgade(t):
    def ting(c):
        for im, b, t0, op, x in ((skilte.butik('NETTO'), 600, 3.6, 620, 300), (skilte.butik('LIDL'), 440, 4.5, 660, 330)):
            if t0 - .1 < t < t0 + 2.4: skilte.paa_pind(c, im, x + V * (t - t0), 1440, b, t, t0, op=op)
    def f(c):
        gade(c, 'papir', t, ting)
        for s, t0, t1, x, y, r in (('FORBI', 3.0, 4.2, 540, 400, -3), ('OG', 4.2, 5.4, 540, 400, 4)):
            if t0 <= t < t1: saet_ord(c, s, x, y, hop(t, t0) * (1 - ind(del_(t, t1 - .12, t1)) * (t1 < 5)), r, mat='papir', farve='#c8242c', kant='#fbf6ea', st=230)
    return flade_(f)
def noerrebro(t):
    """bus 5C kommer imod os og er helt fremme på ordet, og så skyder S-togsskiltet op ved siden af"""
    def ting(c):
        skilte.paa_pind(c, skilte.station('Nørrebro'), 780, 1440, 490, t, 5.7, op=770); skilte.paa_pind(c, skilte.gadeskilt('Nørrebrogade'), 275, 1440, 470, t, 6.0, op=650, side=-1)
    def f(c):
        gade(c, 'papir', t, ting, bil_=False); k = ud(del_(t, 5.04, 5.4)); b = lin(260, 900, k) * (1 + .010 * puls(t)); bil.tegn(c, 'papir', 540, lin(1440, 1800, k), b, visning='bus', lys=bil.blink(t - 5.4), linje='5C', maal='NØRREBRO')
        saet_ord(c, 'NØRREBRO', 540, 330, hop(t, 5.4), -2, mat='papir', farve='#ffc31f', kant='#101c3a', st=205) if t >= 5.4 else saet_ord(c, 'PÅ', 540, 400, 1, 0, mat='papir', farve='#c8242c', kant='#fbf6ea', st=230)
    return flade_(f)
def strikgade(t):
    def f(c):
        z = 1.05 + .05 * del_(t, 6.6, 9.6); gade(c, 'strik', t, bil_=False); c.save(); c.translate(540, 980); c.scale(z, z); c.translate(-540, -980); y = 860 + 520 * (1 - ud(del_(t, 6.55, 6.95))) + 6 * math.sin(math.pi * t / B); maske.figur(c, 540, y, 470, 'filt', haette='#a8322d', jakke='#8e2622'); k, o, s = maske.takt(t - 7.8)
        if t > 7.62: maske.maske(c, 540, y, 470, k, o, stroeg=s, farver=('#22304a', '#16203a', '#f2ead8', '#c8242c'), striber=(0, 0, 0, 0, 0, 0, 2, 3, 2))
        c.restore()
        for s_, t0, x, y_, r in (('MASKEN', 7.2, 540, 300, -2), ('NED', 7.8, 540, 1590, 3)):
            if t >= t0: saet_ord(c, s_, x, y_, hop(t, t0), r, mat='strik', farve='#f6c51c', kant='#22304a', st=230 if s_ != 'NED' else 300)
    return flade_(f)
OEJE = (540 - .215 * 470 * 1.10, 980 + (860 - .035 * 470 - 980) * 1.10)
def koer(mat, navn, logo, t, t0, ny=False):
    F = {'trae': ('#f0dcb4', '#3a2114'), 'ler': ('#f6c51c', '#14386f'), 'krom': ('#dfe6ec', None), 'neon': ('#ff4d8d', None)}[mat]
    def f(c):
        gade(c, mat, t, bil_=False, zoom=1.12); d = 1 + .012 * puls(t); kw = dict(lak=LAK.get(mat, '#17191d'), maerke=logo)
        bil.koer_ind(c, mat, t, t0, 540, 1700, 960 * d, **kw) if ny else bil.tegn(c, mat, 540, 1700, 960 * d, lys=bil.blink(t - t0), **kw)
        if t >= t0:
            u = t - t0; g = 360 * (1 - math.exp(-3.2 * u)) + 24 * math.sin(2.4 * u); maerker.drej(c, logo, 540, 690, 400 * hop(t, t0) if logo != 'audi' else 560 * hop(t, t0), g, mat=mat if mat != 'neon' else 'krom', tyk=.12, lod=-6)
            saet_ord(c, navn, 540, 330, hop(t, t0), 0, mat=mat, farve=F[0], kant=F[1], st=210)
    return flade_(f)
def haev(t):
    """Danske Bank-automaten: kort ind, pinkode, beløb, og fem tusindlapper ud på slaget"""
    t0 = 13.8
    def f(c):
        gade(c, 'tegneserie', t, bil_=False); z = 1 + .05 * del_(t, 13.2, 16.8); c.save(); c.translate(540, 1100); c.scale(z, z); c.translate(-540, -1100); automat.haev(c, 540, 1130, 900, t - t0, beloeb=5000); c.restore()
        for s_, q0, q1, st, r in (('HÆVER', 13.8, 15.0, 215, -3), ('5.000', 15.0, 17.1, 250, 2)):
            if q0 <= t < q1: saet_ord(c, s_, 540, 270, hop(t, q0), r, mat='tegneserie', farve='#ffd21f', kant='#16161a', st=st)
    return flade_(f)
def penge(t):
    def f(c):
        gade(c, 'tegneserie', t, bil_=False); seddel.regn(c, t, 22, T=T / 7, seed=4, lag='bag', styrke=del_(t, 17.2, 17.8), vaerdier=(1000, 500, 1000, 200)); udklip.moentregn(c, t, 18, T=T / 8, a=blod(del_(t, 17.2, 17.6))); seddeltaeller.tegn(c, 540, 1640, 860, t, 16.95, 18.0, 42); seddel.regn(c, t, 22, T=T / 7, seed=4, lag='foran', styrke=del_(t, 17.5, 18.2), vaerdier=(1000, 500, 1000, 200))
        if t > 18.0: seddel.skilt(c, 540, 330, 'LAPPER', 42, b=900, k=hop(t, 18.0))
    return flade_(f)
def guld(t):
    def f(c):
        gade(c, 'guld', t, bil_=False); syn = ind(del_(t, 21.05, 21.95)); kaede.tegn(c, (150, -60), (930, -60), 820, t, 19.5, b=112, vedhaeng='DK', vb=330) if t < 20.5 else None
        if t < 20.6: [saet_ord(c, s, x, y, hop(t, q), r, mat='guld', farve='#ffd878', st=st) for s, x, y, q, r, st in (('KÆDEN', 540, 1330, 19.5, -3, 250), ('PÅ', 540, 1610, 20.1, 3, 250)) if t >= q]
        if t >= 20.5: k = ud(del_(t, 20.5, 20.72)); udklip.ur(c, 540 + 26 * math.sin(t * 4) * syn, lin(-700, 800, k) + 420 * syn, 760, (23, 45), sek=t * 1.0 % 60, rot=lin(-30, 0, k) + 14 * math.sin(t * 3) * syn, glans=del_(t, 20.72, 21.3)); t >= 20.7 and saet_ord(c, 'KL. 23.45', 540, 1650, hop(t, 20.7), -2, mat='guld', farve='#ffd878', st=200)
    a = flade_(f)
    if t > 21.0: y = lin(H + 60, -60, blod(del_(t, 21.1, 21.75))); a = (R.vand(a.astype(np.float32) / 255, t, y) * 255).astype(np.uint8)
    return a
_GIRO = None
def regning(t):
    global _GIRO
    if _GIRO is None: _GIRO = papirer.giro(6500), papirer.giro(6500, stempel='RYKKER')
    def f(c):
        gade(c, 'linoleum', t, bil_=False); saet_ord(c, 'HUSLEJEN', 540, 300, hop(t, 21.92), -2, mat='linoleum', farve='#15120f', kant='#ece2cc', st=205)
        for n, (t0, x, y, r) in enumerate(((22.0, 520, 760, -7), (22.3, 570, 1080, 5))):
            k = ud(del_(t, t0 - .12, t0)); k > 0 and laeg(c, _GIRO[0], x, y, 960 * lin(1.4, 1, k), lin(r * 3, r, k), a=min(1, k * 2), skygge=(12, 20, 16, .45))
        if t >= 22.48: k = ud(del_(t, 22.48, 22.6)); riv = del_(t, 23.1, 23.8); y = 940; papirer.riv(c, _GIRO[1], 540, y, 1010, riv) if riv > 0 else laeg(c, _GIRO[1], 540, y, 1010 * lin(1.5, 1, k), lin(-18, -4, k), a=min(1, k * 2), skygge=(12, 20, 16, .45))
        if t >= 23.1: saet_ord(c, 'RIV DEN', 540, 1590, hop(t, 23.1), 3, mat='linoleum', farve='#c8242c', kant='#ece2cc', st=230)
    return flade_(f)
def telefon(t):
    """Nokia 3310 skriver linjen tast for tast, og iPhonen drejer ind med MobilePay"""
    def f(c):
        gade(c, 'kridt', t, bil_=False); k = ud(del_(t, 23.95, 24.2)); u = blod(del_(t, 25.0, 25.3)); s_ = udklip.tast_frem('HVOR ER DU?', t, 24.12, .065)
        if u < 1: udklip.nokia(c, 540 - 900 * u, lin(2300, 1080, k) + 8 * math.sin(t * 5), 1250, [s_[:7], s_[8:]] if len(s_) > 7 else [s_], rot=-5 - 16 * u, lys=blod(del_(t, 24.1, 24.2)))
        if u > 0: udklip.iphone(c, lin(1500, 540, u), 1090, 1330, lambda q, w, h: skaerme.mobilepay(q, w, h, 1000, 'Mor', t - 25.2, modtag=False, besked='til huslejen'), rot=lin(10, 2, u), grader=lin(-78, 0, ud(del_(t, 25.0, 25.55))) + 7 * math.sin((t - 25.5) * 3) * (t > 25.5))
        for s0, q0, q1, st in (('SKRIV', 24.0, 25.12, 240), ('OVERFØR', 25.2, 27, 205)):
            if q0 <= t < q1: saet_ord(c, s0, 540, 300, hop(t, q0), -2, mat='kridt', farve='#f4f1e6', st=st)
    return flade_(f)
# ---------- tidslinjen: (start, scene) og hvilken overgang der fører ind i den ----------
SC = [(0., rudescene, None, 0), (3.0, papirgade, None, 0), (5.16, noerrebro, 'pisk', .24), (6.6, strikgade, 'strik', .42), (9.6, lambda t: koer('trae', 'MERCEDES', 'mercedes', t, 9.9, True), 'hul', .30), (11.1, lambda t: koer('ler', 'BMW', 'bmw', t, 11.1), 'skak', .27), (12.0, lambda t: koer('krom', 'AUDI', 'audi', t, 12.0), 'blade', .27),
      (12.9, lambda t: koer('neon', 'PORSCHE', 'porsche', t, 12.9), 'persienne', .27), (13.5, haev, 'splint', .36), (16.8, penge, 'vindue', .34), (19.2, guld, 'doer', .30), (21.9, regning, 'rul', .27), (23.94, telefon, 'braend', .40), (26.4, rudescene, 'dug', .50)]
def billede(t):
    t = t % T; i = max(j for j, q in enumerate(SC) if q[0] <= t + 1e-6)
    for j in (i, i + 1):                                                                                # overgangen ligger midt på skiftet
        if 0 < j < len(SC) and SC[j][2] and abs(t - SC[j][0]) < SC[j][3] / 2:
            n, d = SC[j][2], SC[j][3]; k = (t - SC[j][0]) / d + .5; a, b = SC[j - 1][1](t), SC[j][1](t); o = overgange.OV[n](a, b, k, **({'xy': OEJE} if n == 'hul' else {'xy': (540, 1300)} if n == 'splint' else {})); break
    else: o = SC[i][1](t)
    ry = sum(s * math.exp(-13 * (t - q)) * math.sin(70 * (t - q)) for q, s in ((3.6, 9), (4.5, 9), (5.4, 15), (7.8, 10), (9.9, 16), (15.45, 12), (18.0, 13), (19.5, 13), (22.6, 16), (23.1, 9), (25.3, 9)) if 0 <= t - q < .4)
    if abs(ry) > .4: o = cv2.warpAffine(o, np.float32([[1.016, 0, -.008 * W + ry * .5], [0, 1.016, -.008 * H + ry]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    a = finish(o.astype(np.float32) / 255, t, korn=.026, vignet=.16); S = skia.Image.fromarray(np.ascontiguousarray((np.dstack([a, np.ones((H, W), np.float32)]) * 255 + .5).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType); F = skia.Surface(W, H); c = F.getCanvas(); c.drawImage(S, 0, 0)
    if t < 4.: al = blod(del_(t, .02, .22)) * (1 - blod(del_(t, 3.75, 3.98))); s = 'PRØVE: ordene bliver til ting'; w = bredde(s, 'let', 42) + 76; c.drawRoundRect(rekt(540 - w / 2, 140, w, 84), 24, 24, P((.03, .03, .04), .92 * al)); tekst(c, s, 540, 197, 'let', 42, P((1, 1, 1), al))
    tekst(c, 'RAPFRADK', 540, 1838, 'halvsmal', 40, P((1, 1, 1), .42), .12); return F.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
def _del(a):
    import subprocess; i0, i1, ud_ = a; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-threads', '1', '-pix_fmt', 'yuv420p', ud_], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(np.ascontiguousarray(billede(i / FPS)).tobytes())
    p.stdin.close(); p.wait(); print(i0, i1, 'færdig', flush=True); return ud_
if __name__ == '__main__':
    if sys.argv[1] == 'billede': cv2.imwrite(sys.argv[3], billede(float(sys.argv[2]))[..., ::-1])
    elif sys.argv[1] == 'ark':                                                                          # flere tider på ét ark: ark ud.jpg t1 t2 ...
        import time; L = []
        for q in sys.argv[3:]: a = time.time(); b = billede(float(q)); L.append(cv2.resize(b, (360, 640), interpolation=cv2.INTER_AREA)); print(q, '%.1f' % (time.time() - a), end='  ', flush=True)
        while len(L) % 6: L.append(np.zeros_like(L[0]))
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(L[i:i + 6]) for i in range(0, len(L), 6)])[..., ::-1], [1, 90])
    else:
        import multiprocessing as mp, subprocess; n = int(T * FPS); K = 24; g = [(i * n // K, (i + 1) * n // K, sys.argv[2] + '.%02d.mp4' % i) for i in range(K)]
        with mp.get_context('spawn').Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 4) as q: L = q.map(_del, g, chunksize=1)
        open(sys.argv[2] + '.txt', 'w').write(''.join("file '%s'\n" % os.path.abspath(z) for z in L)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', sys.argv[2] + '.txt', '-c', 'copy', '-movflags', '+faststart', sys.argv[2]], check=True); [os.remove(z) for z in L + [sys.argv[2] + '.txt']]
