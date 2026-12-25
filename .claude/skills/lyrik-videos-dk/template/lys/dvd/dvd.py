"""Motoren til "Pauseskærmen": rigtige filmklip i navy og creme, og en DVD-afspiller, der gør det, linjen siger. Lærred 1080 x 1920, 30 billeder i sekundet.
    kl(navn, sek)        et klip fra pl/<navn>/0001.jpg          fo(navn, cx, cy, z)   et udsnit af et foto fra fo/
    grad(I, ...)         navy til creme, gult og rødt bliver     logo / osd / lyd / stjerner / forbudt / menu / pip / spol / blokke = afspillerens dele"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'de16'))
from f16 import *
import f16; f16.CAP = .86      # Antons rigtige versalhøjde
HER = os.path.abspath(os.environ.get('ROD', '.'))      # arbejdsmappen med pl/ fo/ ord.json
import maerker, seddel
BPM = 145.; BT = 60 / BPM; N = 1639
CREME, GUL, ROED, NAVY = (246, 236, 212), (255, 210, 60), (232, 60, 44), (9, 15, 34)
# ---------- billeder
@lru_cache(260)
def _jpg(f): I = cv2.imread(f); return cv2.cvtColor(I, cv2.COLOR_BGR2RGB)
@lru_cache(260)
def _png(f): return cv2.imread(f, 0)
@lru_cache(None)
def _antal(n): return len([f for f in os.listdir(f'{HER}/pl/{n}') if not f.endswith('_m.png')])
def _M(w, h, cx, cy, z, dx=0., dy=0., rot=0.):
    s = max(W / w, H / h) * z; M = cv2.getRotationMatrix2D((cx * w, cy * h), rot, s); M[:, 2] += (W / 2 + dx - cx * w, H / 2 + dy - cy * h); return M
def _holdt(w, h, cx, cy, z):
    """midten rykkes, så billedet altid dækker hele skærmen"""
    s = max(W / w, H / h) * z; a, b = W / 2 / s / w, H / 2 / s / h; return min(max(cx, a), 1 - a) if a < .5 else .5, min(max(cy, b), 1 - b) if b < .5 else .5
def _hent(I, m, cx, cy, z, dx, dy, rot, fast):
    h, w = I.shape[:2]
    if fast: cx, cy = _holdt(w, h, cx, cy, z)
    M = _M(w, h, cx, cy, z, dx, dy, rot); fl = cv2.INTER_LINEAR if M[0, 0] ** 2 + M[0, 1] ** 2 < 6 else cv2.INTER_CUBIC; O = cv2.warpAffine(I, M, (W, H), flags=fl, borderMode=cv2.BORDER_REFLECT)
    return O if m is None else (O, cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR).astype(f32) / 255)
def kl(n, t, cx=.5, cy=.5, z=1.02, dx=0., dy=0., rot=0., maske=False):
    j = min(max(int(t * 30 + .01), 0), _antal(n) - 1) + 1; f = f'{HER}/pl/{n}/{j:04d}'; return _hent(_jpg(f + '.jpg'), _png(f + '_m.png') if maske else None, cx, cy, z, dx, dy, rot, True)
@lru_cache(None)
def _foto(n):
    I = _jpg(f'{HER}/fo/{n}.jpg'); m = f'{HER}/fo/{n}.png'; a = cv2.imread(m, -1)[..., 3] if os.path.exists(m) else None
    if a is not None and a.shape != I.shape[:2]: a = cv2.resize(a, (I.shape[1], I.shape[0]), interpolation=cv2.INTER_CUBIC)
    if a is not None and n in ('ged', 'hammer'): q = np.zeros_like(a); cv2.drawContours(q, cv2.findContours((a > 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], -1, 255, -1); a = np.maximum(a, cv2.erode(q, np.ones((5, 5), np.uint8)))
    return I, a
def fo(n, cx=.5, cy=.5, z=1.02, dx=0., dy=0., rot=0., maske=False, fast=True): I, a = _foto(n); return _hent(I, a if maske else None, cx, cy, z, dx, dy, rot, fast)
def hoej(I, m, s, x, y0, rot=0.):
    """et billede, der ikke er højt nok: skala s, billedets x-midte (0-1) i midten af skærmen, toppen i y0. Over billedet fortsætter baggrunden, sløret"""
    h, w = I.shape[:2]; M = np.float32([[s, 0, 540 - x * w * s], [0, s, y0]]); K = cv2.INTER_CUBIC if s > 1.3 else cv2.INTER_LINEAR; O = cv2.warpAffine(I, M, (W, H), flags=K, borderMode=cv2.BORDER_REFLECT)
    if y0 > 0:
        z = int(y0) + 60; T = np.repeat(cv2.GaussianBlur(O[z:z + 1].astype(f32), (0, 0), 70, borderType=cv2.BORDER_REFLECT), z + 90, 0); k = ss(z + 90, z - 40, np.arange(z + 90, dtype=f32))[:, None, None]; O = O.astype(f32); O[:z + 90] = O[:z + 90] * (1 - k) + T * k; O = O.astype(np.uint8)
    return O, (None if m is None else cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR).astype(f32) / 255)
# ---------- farven
def _kurve():
    x = np.linspace(0, 1, 1024); p = [0, .16, .38, .62, .84, 1]; F = np.array([(5, 8, 18), (13, 23, 52), (44, 62, 108), (128, 138, 160), (214, 206, 188), (250, 240, 216)], float) / 255; return np.stack([np.interp(x, p, F[:, i]) for i in range(3)], 1).astype(f32)
LUT = _kurve()
def grad(I, sort=.02, hvid=.96, gam=1., bevar=0., lys=1.):
    """filmens farve: mørk navy til creme. bevar = hvor meget af det gule og røde, der får lov at blive"""
    F = I.astype(f32) / 255 if I.dtype == np.uint8 else I; y = F @ np.array([.30, .56, .14], f32); y = np.clip((y - sort) / (hvid - sort), 0, 1); y = y ** gam * lys if gam != 1 or lys != 1 else y; O = LUT[(np.clip(y, 0, 1) * 1023).astype(np.int32)]
    if bevar:
        mx = F.max(2); mn = F.min(2); r, g, b = F[..., 0], F[..., 1], F[..., 2]; m = np.clip((mx - mn) / (mx + .05) * 2.2 - .7, 0, 1) * (r >= g) * np.clip((g - b) * 6 + .15 + (r - np.maximum(g, b)) * 3, 0, 1) * np.clip(mx * 2.5 - .3, 0, 1) * bevar
        m = cv2.GaussianBlur(m.astype(f32), (0, 0), 2)[..., None]; O = O * (1 - m) + np.clip(F * 1.05, 0, 1) * m
    return O
def moerk(O, k, y0=0, y1=900):
    """mørkere bag teksten foroven"""
    v = np.arange(H, dtype=f32)[:, None, None]; return O * (1 - k * (1 - ss(y0, y1, v))).astype(f32)
# ---------- takten
def fase(v): return (v / BT) % 1
def puls(v, k=5.): return float(np.exp(-fase(v) * k))
def tri(x): return 1 - abs(x % 2 - 1)
# ---------- logoet, der hopper
@lru_cache(None)
def _dvd(i): return maerker.logobillede('dvd', farve=('#%02x%02x%02x' % (GUL, ROED, CREME)[i]), px=700)
LB = 232; LH = LB * .4402
def logoplads(v, luft=16):
    """22 ture på tværs og 12 op og ned på 132 slag. Rammer hjørnet øverst til venstre på slag 130, og midtvejs (slag 64) er det lige ved og næsten i det andet hjørne"""
    u = v * (132 * BT) / (N / 30) / BT - 130; a = 22 * u / 132; b = 12 * u / 132 + .055 * np.sin(np.pi * u / 132) ** 2
    return luft + tri(a) * (W - LB - 2 * luft), luft + tri(b) * (H - LH - 2 * luft), int(np.floor(a) + np.floor(b)) % 2, min(abs(a - round(a)) / 22, abs(b - round(b)) / 12) * 132 * BT
def logo(c, v, a=1., b=LB):
    x, y, i, hop = logoplads(v); im = _dvd(i); k = np.exp(-hop / .05); s = b / LB
    q = P((0, 0, 0), .5 * a, sloer=10); c.drawRoundRect(R(x + 10, y + 14, x + LB - 10, y + LH + 4), 20, 20, P((0, 0, 0), .20 * a, sloer=16)); saet(c, im, x + LB / 2, y + LH / 2, b * im.width() / (im.width() - 80) * (1 + .10 * k), a=a)
# ---------- afspillerens skrift og tegn
def ot(c, s, x, y, st=46, f=CREME, a=1., just='v', n='share-tech-mono-400', k=11.): txt(c, s, x, y, st, n=n, just=just, p=P((6, 9, 20), a * .85, k)); txt(c, s, x, y, st, f, n, a, just)
def ikon(c, k, x, y, r, f=CREME, a=1.):
    """play, pause, ff, rew, naeste, stop: midten i x, y"""
    def tr(x0, d=1): return sti([(x0 - .5 * r * d, y - .8 * r), (x0 + .6 * r * d, y), (x0 - .5 * r * d, y + .8 * r)])
    A = {'play': [tr(x)], 'ff': [tr(x - .5 * r), tr(x + .55 * r)], 'rew': [tr(x + .5 * r, -1), tr(x - .55 * r, -1)], 'naeste': [tr(x - .5 * r), tr(x + .5 * r)]}.get(k, []); B = {'pause': [(-.6, -.18), (.18, .6)], 'stop': [(-.7, .7)], 'naeste': [(1.12, 1.4)]}.get(k, [])
    for p in (P((6, 9, 20), .85 * a, 7.), P(f, a)): [c.drawPath(q, p) for q in A]; [c.drawRect(R(x + u * r, y - .8 * r, x + w * r, y + .8 * r), p) for u, w in B]
def osd(c, k, s, x=70, y=1386, a=1., f=CREME, st=58): ikon(c, k, x + 24, y, 24, f, a); ot(c, s, x + (84 if k in ('ff', 'rew', 'naeste') else 68), y + st * .34, st, f, a)
def lydbjaelke(c, k, y=1330, a=1., navn='LYDSTYRKE', n=24):
    """k = 0 til 1"""
    ot(c, navn, 90, y - 36, 62, GUL, a); ot(c, str(int(round(k * 40))), 990, y - 36, 62, GUL, a, 'h')
    for i in range(n): x = 90 + i * 900 / n; p = i < k * n - 1e-3; c.drawRect(R(x - 2, y - 2, x + 900 / n - 10, y + 56), P((6, 9, 20), .6 * a)); c.drawRect(R(x + 2, y + 2, x + 900 / n - 14, y + 52), P(GUL, a * (1. if p else .22)))
def stjernesti(x, y, r): return sti([(x + (r if i % 2 == 0 else r * .42) * np.sin(i * np.pi / 5), y - (r if i % 2 == 0 else r * .42) * np.cos(i * np.pi / 5)) for i in range(10)])
def stjerner(c, k, x=540, y=1330, r=54, a=1., n=5, sk=None):
    """k = hvor mange, der er fyldt (gerne med decimaler, så popper den næste)"""
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * r * 2.35; q = float(np.clip(k - i, 0, 1)); z = 1 + .35 * np.sin(np.pi * q) * (q < 1); p = stjernesti(xx, y, r * z); c.drawPath(p, P((6, 9, 20), .6 * a, 9.)); c.drawPath(p, P(GUL, a * .95, 4.5)); q > 0 and c.drawPath(p, P(GUL, a * q))
def forbudt(c, x, y, r, k=1.):
    """tegnet, afspilleren viser, når den ikke vil"""
    z = r * (1 + .5 * (1 - ud(k))); a = min(1., k * 2); d = z * .70
    for p in (P((6, 9, 20), .55 * a, r * .30), P(ROED, a, r * .20)): c.drawCircle(x, y, z, p); c.drawLine(x - d, y - d, x + d, y + d, p)
def menu(c, L, valgt, x=90, y=820, st=74, a=1., dy=112, titel=None, b=520):
    if titel: ot(c, titel, x, y - 96, 46, CREME, .85 * a)
    for i, s in enumerate(L):
        yy = y + i * dy; v = i == valgt
        if v: c.drawRect(R(x - 26, yy - st * .98, x + b, yy + st * .24), P(GUL, a)); txt(c, s, x, yy, st, NAVY, 'barlow-condensed-800', a, 'v')
        else: txt(c, s, x, yy, st, n='barlow-condensed-800', just='v', p=P((6, 9, 20), .8 * a, 8.)); txt(c, s, x, yy, st, CREME, 'barlow-condensed-800', .8 * a, 'v')
def under(c, s, y=1318, a=1., st=62):
    """gul undertekst som på en DVD"""
    txt(c, s, 540, y, st, n='inter-600', p=P((4, 6, 14), .95 * a, 9.)); txt(c, s, 540, y, st, GUL, 'inter-600', a)
def rude(c, O, x, y, b, h=None, rot=0., a=1., ramme=8, f=CREME, skygge=1.):
    """et billede i en lille rude. O = float RGB 0-1 (fuld skærm)"""
    h = h or b * 16 / 9; hh, ww = O.shape[:2]; s = max(b / ww, h / hh); q = cv2.resize(O, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); yy = int((q.shape[0] - h) / 2); xx = int((q.shape[1] - b) / 2); im = til_skia(ud8(q[max(yy, 0):max(yy, 0) + int(h), max(xx, 0):max(xx, 0) + int(b)]))
    c.save(); c.translate(x, y); c.rotate(rot); skygge and c.drawRect(R(-b / 2, -h / 2 + 16, b / 2, h / 2 + 26), P((0, 0, 0), .55 * a * skygge, sloer=22)); ramme and c.drawRect(R(-b / 2 - ramme, -h / 2 - ramme, b / 2 + ramme, h / 2 + ramme), P(f, a)); p = skia.Paint(AntiAlias=True); p.setAlphaf(float(a)); c.drawImageRect(im, R(-b / 2, -h / 2, b / 2, h / 2), MIP, p); c.restore()
# ---------- det, der går galt på en DVD
def spol(O, v, s=1., seed=0):
    """spolestriber: vandrette bånd rykker sig og bliver lyse"""
    r = np.random.default_rng(int(v * 30) + seed); O = O.copy()
    for i in range(3):
        y = int((v * 2600 * (1 + .3 * i) + i * 640) % (H + 200)) - 100; h = int(r.integers(40, 110)); a, z = max(y, 0), min(y + h, H)
        if z > a: O[a:z] = np.roll(O[a:z], int(r.integers(-160, 160) * s), 1) * .72 + .20 * s; k = r.random((z - a, W // 4)) > .93; O[a:z][np.repeat(k, 4, 1)[:, :W]] = .92
    return O
def blokke(A, B, k, seed=1, g=60):
    """A går i store klodser over i B: ridser i skiven"""
    r = np.random.default_rng(seed); q = r.random((H // g + 1, W // g + 1)); q = .55 * q + .45 * cv2.GaussianBlur(q.astype(f32), (0, 0), 2.5); q = (q - q.min()) / (q.max() - q.min()); m = np.kron(q < k, np.ones((g, g), bool))[:H, :W]; O = A.copy(); O[m] = B[m]
    e = np.kron(np.abs(q - k) < .07, np.ones((g, g), bool))[:H, :W]; L = cv2.resize(cv2.resize(B, (W // g + 1, H // g + 1), interpolation=cv2.INTER_AREA), (W // g * g + g, H // g * g + g), interpolation=cv2.INTER_NEAREST)[:H, :W]; O[e] = L[e]; return O
def mosaik(O, g): g = max(int(g), 1); return O if g < 2 else cv2.resize(cv2.resize(O, (max(W // g, 1), max(H // g, 1)), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_NEAREST)
def skub(A, B, k, retn=1):
    """næste kapitel: det nye billede skubber det gamle ud"""
    x = int(round(W * ud(k))); O = np.empty_like(A)
    if retn > 0: O[:, :W - x] = A[:, x:]; O[:, W - x:] = B[:, :x]
    else: O[:, x:] = A[:, :W - x]; O[:, :x] = B[:, W - x:]
    if k < 1: O = cv2.blur(O, (int(70 * (1 - k)) + 1, 1))
    return O
def sluk(O, k):
    """fjernsynet slukkes: billedet klapper sammen til en streg og en prik"""
    a = max(1 - k * 1.9, .004); b = 1. if k < .55 else max(1 - (k - .55) / .42, .01); M = np.float32([[b, 0, W / 2 * (1 - b)], [0, a, H / 2 * (1 - a)]]); return np.clip(cv2.warpAffine(O, M, (W, H), flags=cv2.INTER_AREA) * (1 + 2.2 * k), 0, 1) * (1 if k < 1 else 0) + np.array(NAVY, f32) / 255 * .5
