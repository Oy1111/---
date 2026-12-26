"""Vognene i ekstratoget. python3 vogne.py [navn …] bygger pladerne og gemmer dem i $ROD/pl/. hent(navn) læser dem igen"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import json
from tog import *
import maerker, skilte
GUL = (1., .70, .26)
def bog(B, s, x, y, st, n='playfair-italic', sp=6., farve=MESSING, midt=True):
    """bogstaver af messing, skruet på vognen"""
    B.mal(B.m(lambda c: skriv(c, s, x + 3, y + 6, st, n, sp, midt), 3), (.004, .008, .02), .1); B.mal(B.m(lambda c: skriv(c, s, x, y, st, n, sp, midt), .5), farve, .85, 1., 9)
def logo_paa(B, navn, x, y, b, farve=MESSING, hul=()):
    """ægte logo i messing på vognens side. b = bredden, midten i (x, y)"""
    h = b * maerker.hoejde(navn)
    def g(c, dele=None): c.save(); c.translate(x - b / 2, y - h / 2); c.scale(b / 1000., b / 1000.); [c.drawPath(maerker.svgsti(z[0], len(z) > 2), pn()) for i, z in enumerate(maerker.BIB[navn]['lag']) if (i in hul) == bool(dele)]; c.restore()
    a = B.m(g, .4); a = np.clip(a - (B.m(lambda c: g(c, 1), .4) if hul else 0), 0, 1); B.mal(cv2.GaussianBlur(np.roll(a, (9, 5), (0, 1)), (0, 0), 4), (.004, .008, .02), .1); B.mal(a, farve, .86, 1., 9)
def sne(B, y=2, a=.85):
    """et tyndt lag sne på taget og kasserne"""
    top = np.argmax(B.al > .5, 0).astype(f32); top = cv2.blur(top[None], (1, 1))[0]; q = np.arange(B.h)[:, None]; n = stoej(B.w, 60, 260, int(B.L) % 53, 3)[30]; k = np.clip((top[None] + (9 + 17 * n[None]) * S - q) / 5, 0, 1) * (B.al > .5) * a * (top[None] < (140 - Y0) * S); B.alb += (f32((.62, .68, .76)) - B.alb) * k[..., None]; B.gl *= 1 - .7 * k; B.me *= 1 - k; B.ny += (-1.1 - B.ny) * k * .7; B.hg += 9 * cv2.GaussianBlur(k, (0, 0), 3)
def salon(L=2900, n=4, pitch=690, w=600, h=540, y=212, tekst=None, dx=0., x0=None, slags='salon', r=60, **kw):
    B = Byg(L); krop(B, dx=dx, **kw); a = x0 if x0 is not None else (L - pitch * (n - 1) - w) / 2
    for i in range(n): rude(B, a + i * pitch, y, w, h, r, slags=slags)
    for x, s, st in tekst or (): bog(B, s, x, 924, st)
    sne(B); return B
def dobbelt(L=3200, n=5, pitch=600, w=520, h=318, dx=0., x0=None, tekst=None):
    """to etager: ti vinduer"""
    B = Byg(L); krop(B, dx=dx, trim=(500, 926), nit=(84, 516, 944), farve=(.046, .056, .074)); a = x0 if x0 is not None else (L - pitch * (n - 1) - w) / 2
    for i in range(n): [rude(B, a + i * pitch, y, w, h, 30, 'staal', slags='dd') for y in (136, 560)]
    sne(B); return B
def v_venner(): return salon(2900, 4, tekst=[(610, 'E K S T R A T O G', 62), (2290, 'E K S T R A T O G', 62)], dx=.1)
def v_sove(): return salon(2300, 3, dx=.35, tekst=[(1150, 'S O V E V O G N', 56)])
def v_oejne(): return salon(2700, 4, pitch=640, w=580, h=430, y=270, r=210, dx=.6, slags=None)
def v_spise(): return salon(3000, 4, pitch=700, dx=.8, tekst=[(1500, 'R E S T A U R A N T', 60)])
def v_doer():
    B = Byg(2500); krop(B, dx=.2); rude(B, 150, 212, 520, 540, 60, slags='salon'); rude(B, 1830, 212, 520, 540, 60, slags='salon'); rude(B, 850, 118, 800, 830, 26, 'messing', d=420, slags='doer'); [B.mal(B.m(runds(x, 990, 700, 22, 4)), (.10, .10, .11), .5, 1, 8, 1) for x in (900,)]; sne(B); return B
def v_fragt():
    """fladvogn med tre containere"""
    L = 3700; B = Byg(L); r0 = np.random.default_rng(4); understel(B, r0); B.al[:int((948 - Y0) * S)] = 0; B.mal(B.m(lambda c: c.drawRect(RK(20, 938, L - 40, 60), pn())), (.035, .03, .028), .3, .3, 6, 1)
    for i, (x, f, na) in enumerate(((60, (.10, .27, .36), 'maersk'), (1250, (.36, .38, .40), 'maersk'), (2440, (.10, .27, .36), 'maersk'))):
        a = B.m(runds(x, 90, 1150, 850, 6)); B.mat(a, 'container_side', 620, f, buk=1.5, dx=.13 * i, gl=.42, lys=.8); B.mal(B.m(lambda c: [c.drawRect(q, pn()) for q in (RK(x, 90, 1150, 34), RK(x, 906, 1150, 34), RK(x, 90, 34, 850), RK(x + 1116, 90, 34, 850))], .5), f32(f) * .75, .45, 0, 9)
        rude(B, x + 90, 190, 970, 640, 10, 'gummi', d=420 if i == 0 else 260, slags='container'); logo_paa(B, na, x + 575, 157, 330, (.62, .66, .70), hul=(2,)); B.mal(B.m(lambda c: skriv(c, ('MSKU 144 005 5', 'MSKU 053 033 1', 'MSKU 026 012 9')[i], x + 960, 884, 34, 'barlow-condensed-800', 2)), (.62, .66, .70))
    sne(B); return B
def v_mund(): return dobbelt(3260, 5, dx=.4)
def v_snak(): return dobbelt(2660, 4, dx=.7)
def v_alt(): return dobbelt(3260, 5, dx=.15)
def v_designer():
    B = salon(3000, 4, 700, 560, 470, 296, dx=.5, trim=(262, 838))
    for i, (n, b) in enumerate((('louis-vuitton-ord', 470), ('gucci', 172), ('prada', 330), ('fendi', 112))): logo_paa(B, n, (3000 - 2660) / 2 + 280 + 700 * i, 146, b)
    return B
def v_by(): B = salon(2700, 3, 800, 700, 560, 206, dx=.9); logo_paa(B, 'dsb', 1350, 893, 120, hul=(1,)); return B
def v_spejl():
    B = Byg(2700); krop(B, dx=.25)
    for x in (110, 760): rude(B, x, 212, 560, 540, 60, slags='salon')
    B.mal(B.m(runds(1500, 100, 1060, 842, 24), .5), dh=-6); B.mal(B.m(runds(1508, 108, 1044, 826, 20), .5), dh=6); sne(B); return B
def v_signal(): return salon(2400, 3, 740, 600, 540, 212, dx=.3, tekst=[(1200, 'E K S T R A T O G', 62)])
def v_nat(): return salon(2400, 3, 740, 600, 540, 212, dx=.7)
def v_damer(): return salon(3000, 4, 700, dx=.45, tekst=[(1500, 'S A L O N', 62)])
def v_ur():
    B = Byg(3000); krop(B, dx=.65)
    for x in (130, 780): rude(B, x, 196, 580, 580, 290, slags='ur', d=60)
    a = B.m(runds(1500, 110, 1340, 820, 10), .5); B.mal(B.m(runds(1476, 86, 1388, 868, 18), .5), MESSING, .8, 1, 10); B.mal(a, (.98, .56, .035), .18, 0, -6); s = ('PENGE', 'DAMER', 'VENNER', 'FAMILIE', 'STUDIET', 'SCENEN'); T = ('20.10', '21.35', '22.00', '23.15', '00.40', '02.10'); sort = (.012, .011, .010)
    B.mal(B.m(lambda c: skriv(c, 'Afgang', 1550, 236, 128, 'inter-900', -2, False)), sort); logo_paa(B, 'dsb', 2690, 194, 150, (.45, .015, .02), hul=(1,)); B.mal(B.m(lambda c: c.drawRect(RK(1550, 276, 1240, 8), pn())), sort)
    for i, (t, q) in enumerate(zip(T, s)): y = 372 + i * 92; B.mal(B.m(lambda c: (skriv(c, t, 1550, y, 74, 'inter-900', 0, False), skriv(c, q, 1840, y, 74, 'inter-900', 0, False), skriv(c, str(1 + i % 4), 2690, y, 74, 'inter-900', 0, False), c.drawRect(RK(1550, y + 20, 1240, 3), pn()))), sort)
    B.mal(B.m(lambda c: skriv(c, 'Spor', 2620, 306, 24, 'inter-600', 0, False)), sort); sne(B); return B
def v_slut(): return salon(2500, 3, 620, 560, 560, 206, dx=.05, tekst=[(1250, 'N Æ S T E   S T O P :   I G E N', 50)])
RAEK = ['venner', 'sove', 'oejne', 'spise', 'doer', 'fragt', 'mund', 'snak', 'designer', 'by', 'alt', 'spejl', 'signal', 'nat', 'damer', 'ur', 'slut']
def byg(n):
    P = mip(globals()['v_' + n]().faerdig()); os.makedirs(f'{ROD}/pl', exist_ok=True)
    for i, (_, A, B) in enumerate(P['mip']): np.save(f'{ROD}/pl/{n}_{i}A.npy', A); np.save(f'{ROD}/pl/{n}_{i}B.npy', B)
    json.dump(dict(L=P['L'], rd=P['rd']), open(f'{ROD}/pl/{n}.json', 'w')); return P
@functools.lru_cache(None)
def hent(n):
    d = json.load(open(f'{ROD}/pl/{n}.json')); d['mip'] = [(1 / 2 ** i, np.load(f'{ROD}/pl/{n}_{i}A.npy', mmap_mode='r'), np.load(f'{ROD}/pl/{n}_{i}B.npy', mmap_mode='r')) for i in range(3)]; return d
if __name__ == '__main__':
    for n in sys.argv[1:] or RAEK: P = byg(n); print(n, P['L'], len(P['rd']), flush=True)
