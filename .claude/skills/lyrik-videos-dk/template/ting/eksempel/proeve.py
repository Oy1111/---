"""Prøve på byggeklodserne (24 s, 100 slag i minuttet, ingen lyd): vi sidder ved en dugget rude, hånden tørrer den,
og gaden udenfor skifter materiale, hver gang et ord bliver til en ting. Ruden dugger til igen, og så starter den forfra.

    python3 proeve.py billede 7.9 ud.png          ét billede
    python3 proeve.py render ud.mp4 [processer]   hele videoen"""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from faelles import *
import by, bil, maske, seddel, seddeltaeller, kaede, papirer, skilte, streg, overgange, rude as R
from materialer import saet_ord
B = .6; T = 24.; FPS = 30; V = 2160 * 1130 / 1500 * 8 / T                                             # farten går op i hele rækker, så gaden passer i loopet
NAT = ('neon', 'krom', 'guld', 'papir'); LAK = {'ler': '#8f1d2c', 'voks': '#8f1d2c', 'gele': '#8f1d2c', 'tegneserie': '#c8242c'}
def puls(t): return math.exp(-7 * (t % B))
def hop(t, t0, hv=.16, over=.16): return 0. if t < t0 else fjeder((t - t0) / hv, over) if t < t0 + 1.2 else 1.
def gade(c, mat, t, ting=None, bil_=True, zoom=1.):
    x = -V * t; c.save(); c.translate(540, 1420); c.scale(zoom, zoom); c.translate(-540, -1420); by.himmel(c, mat, nat=mat == 'papir'); by.koer(c, by.raekke(mat, 1, 'nat' if mat in NAT else 'dag'), x, 1420, 1130 * (1 + .006 * puls(t)))
    if ting: ting(c)
    by.bund(c, mat, x, 1400, nat=mat == 'papir')
    if bil_: bil.tegn(c, mat, 540 + 14 * math.sin(2 * math.pi * t / 4.), 1705 - 7 * abs(math.sin(math.pi * t / B)), 900, 'side', hjul=360 * 34 * t / T, sloer=4, lak=LAK.get(mat, '#17191d'))
    c.restore()
def flade_(f):
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(skia.ColorBLACK); f(c); return (til_np(S)[..., :3] * 255 + .5).astype(np.uint8)
# ---------- scenerne ----------
_RUDE = R.Rude(None, farve='#d3dade', seed=2)
TING = [R.Skriv('HVOR SKAL', 540, 740, 122, .20, .98, .24), R.Skriv('VI HEN?', 540, 980, 150, 1.02, 1.62, .20, seed=3), R.Toer(((1010, 760), (560, 690), (60, 840)), 470, 1.98, 2.16), R.Toer(((40, 1180), (520, 1110), (1060, 1240)), 480, 2.32, 2.50), R.Toer(((1080, 1620), (540, 1560), (0, 1640)), 520, 2.64, 2.82)]
SLUT = [R.Skriv('LIKE ♥', 540, 700, 165, 21.10, 21.62, .17, 4, 5), R.Skriv('FØLG', 540, 1000, 165, 21.70, 22.16, .17, 4, 6), R.Skriv('SKRIV', 540, 1300, 165, 22.30, 22.82, .17, 4, 7)]
def rudescene(t):
    a = flade_(lambda c: gade(c, 'papir', t)).astype(np.float32) / 255; slut = t > 20; ting = SLUT if slut else TING; o = _RUDE.tegn(t, ting, bag=a)
    if slut and t > 23.2: k = blod(del_(t, 23.2, 23.9))[..., None] if False else blod(del_(t, 23.2, 23.9)); o = o * (1 - k) + _RUDE.taage * k                                                                    # duggen lukker sig over ordene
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
        for im, b, t0, op, x in ((skilte.butik('NETTO'), 580, 3.6, 620, 320), (skilte.butik('LIDL'), 420, 4.5, 660, 250), (skilte.byskilt('NØRREBRO'), 740, 5.4, 620, 420)):
            if t0 - .1 < t < t0 + 2.4: skilte.paa_pind(c, im, x + V * (1. if b < 700 else .25) * (t - t0), 1440, b, t, t0, op=op)
    def f(c):
        gade(c, 'papir', t, ting)
        for s, t0, t1, x, y, r in (('FORBI', 3.0, 4.2, 540, 400, -3), ('OG', 4.2, 5.1, 540, 400, 4), ('PÅ', 5.1, 6.9, 540, 400, -4)):
            if t0 <= t < t1: saet_ord(c, s, x, y, hop(t, t0) * (1 - ind(del_(t, t1 - .12, t1)) * (t1 < 6.8)), r, mat='papir', farve='#c8242c', kant='#fbf6ea', st=230)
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
def merc(mat, sub, t, t0):
    F = {'trae': ('#f0dcb4', '#3a2114'), 'ler': ('#f6c51c', '#1c4fa3'), 'krom': ('#dfe6ec', None), 'neon': ('#ff4d8d', None)}[mat]
    def f(c):
        gade(c, mat, t, bil_=False, zoom=1.12); d = 1 + .012 * puls(t); ny = mat == 'trae'
        if ny: bil.koer_ind(c, mat, t, 10.2, 540, 1690, 960 * d, lak=LAK.get(mat, '#17191d'))
        else: bil.tegn(c, mat, 540, 1690, 960 * d, lys=bil.blink(t - t0), lak=LAK.get(mat, '#17191d'))
        if t >= 10.2 or not ny: saet_ord(c, 'MERCEDES', 540, 300, hop(t, 10.2) if ny else 1., 0, mat=mat, farve=F[0], kant=F[1], st=210)
        if t >= (t0 + (.6 if ny else 0)): saet_ord(c, sub, 540, 500, hop(t, t0 + (.6 if ny else 0)), -3, mat=mat, farve=F[0] if mat != 'neon' else '#4de1ff', kant=F[1], st=150)
    return flade_(f)
def penge(t):
    t0 = 12.6
    def f(c):
        gade(c, 'tegneserie', t, bil_=False); seddel.regn(c, t, 22, T=T / 6, seed=4, lag='bag', styrke=del_(t, 13.0, 13.7)); seddeltaeller.tegn(c, 540, 1640, 860, t, 12.75, 13.8, 42); seddel.regn(c, t, 22, T=T / 6, seed=4, lag='foran', styrke=del_(t, 13.4, 14.2))
        if t > 13.8: seddel.skilt(c, 540, 330, 'LAPPER', 42, b=900, k=hop(t, 13.8))
    return flade_(f)
def guld(t):
    def f(c):
        gade(c, 'guld', t, bil_=False); syn = ind(del_(t, 17.75, 18.65)); kaede.tegn(c, (150, -60), (930, -60), 900, t, 16.2, b=112, vedhaeng='DK', vb=330) if t < 17.2 else None
        if t < 17.3: [saet_ord(c, s, x, 1500, hop(t, q), r, mat='guld', farve='#ffd878', st=240) for s, x, q, r in (('KÆDEN', 400, 16.2, -3), ('PÅ', 850, 16.8, 3)) if t >= q]
        if t >= 17.2: k = ud(del_(t, 17.2, 17.42)); kaede.ur(c, 540 + 26 * math.sin(t * 4) * syn, lin(-600, 860, k) + 420 * syn, 1000, 23, 45, t * 1.0 % 60, skive='#0f3d2e', rot=lin(-30, 0, k) + 14 * math.sin(t * 3) * syn); t >= 17.4 and saet_ord(c, 'KL. 23.45', 540, 1560, hop(t, 17.4), -2, mat='guld', farve='#ffd878', st=200)
    a = flade_(f)
    if t > 17.7: y = lin(H + 60, -60, blod(del_(t, 17.8, 18.45))); a = (R.vand(a.astype(np.float32) / 255, t, y) * 255).astype(np.uint8)
    return a
_BON = None
def regning(t):
    global _BON
    if _BON is None: _BON = papirer.bon('NETTO', [('KOLD SODAVAND', 12.), ('CHIPS', 19.95), ('TYGGEGUMMI', 10.), ('BUSKORT', 24.)]), papirer.rykker(4999)
    def f(c):
        gade(c, 'linoleum', t, bil_=False); papirer.print_ud(c, _BON[0], 540, 430, 620, del_(t, 18.75, 19.65)); saet_ord(c, 'REGNINGEN', 540, 260, hop(t, 18.62), -2, mat='linoleum', farve='#15120f', kant='#ece2cc', st=190)
        if t >= 19.72: k = ud(del_(t, 19.72, 19.84)); riv = del_(t, 20.1, 20.75); papirer.riv(c, _BON[1], 540, 1010, 800 * lin(1.5, 1, k), riv) if riv > 0 else laeg(c, _BON[1], 540, 1010, 800 * lin(1.5, 1, k), lin(-18, -5, k), a=min(1, k * 2), skygge=(12, 20, 16, .45))
        if t >= 20.1: saet_ord(c, 'BRÆND DEN', 540, 1590, hop(t, 20.1), 3, mat='linoleum', farve='#c8242c', kant='#ece2cc', st=190)
    return flade_(f)
# ---------- tidslinjen: (start, scene) og hvilken overgang der fører ind i den ----------
SC = [(0., rudescene, None, 0), (3.0, papirgade, None, 0), (6.6, strikgade, 'strik', .42), (9.6, lambda t: merc('trae', 'I TRÆ', t, 9.9), 'hul', .30), (11.1, lambda t: merc('ler', 'I LER', t, 11.1), 'skak', .27), (11.7, lambda t: merc('krom', 'I KROM', t, 11.7), 'blade', .27), (12.0 + .3, lambda t: merc('neon', 'I NEON', t, 12.3), 'persienne', .27), (12.9, penge, 'splint', .40), (15.9, guld, 'doer', .30), (18.6, regning, 'rul', .27), (20.95, rudescene, 'braend', .62)]
def billede(t):
    t = t % T; i = max(j for j, q in enumerate(SC) if q[0] <= t + 1e-6)
    for j in (i, i + 1):                                                                                # overgangen ligger midt på skiftet
        if 0 < j < len(SC) and SC[j][2] and abs(t - SC[j][0]) < SC[j][3] / 2:
            n, d = SC[j][2], SC[j][3]; k = (t - SC[j][0]) / d + .5; a, b = SC[j - 1][1](t), SC[j][1](t); o = overgange.OV[n](a, b, k, **({'xy': OEJE} if n == 'hul' else {'xy': (540, 1300)} if n == 'splint' else {})); break
    else: o = SC[i][1](t)
    ry = sum(s * math.exp(-13 * (t - q)) * math.sin(70 * (t - q)) for q, s in ((3.6, 9), (4.5, 9), (5.4, 11), (7.8, 10), (10.2, 16), (13.8, 13), (16.2, 13), (19.84, 16), (20.1, 9)) if 0 <= t - q < .4)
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
