"""UDEN FOR BILLEDET: en verden ses gennem en telefon. Inde i telefonen er alt varmt og pænt, udenfor er der koldt lys og rod.

    V = Verden(Lag(I, x, y, s, d), ...)      lag i storyens mål: 1 enhed = 1 px, når storyen fylder skærmen. (0, 0) er storyens midte. I = lineært lys, RGB eller forudganget RGBA. s = enheder pr. px, d = dybde (0 = væggen, .1 = tættere på)
    k = Kam(x, y, s, rot)                    hvor storyens midte ligger på skærmen, og hvor stor den er. HEL = fuld skærm
    L = V.tegn(k)                            verden, som kameraet ser den
    TLF.saet(ude, inde, k, ui)               telefonen i hånden med `inde` på skærmen og `ude` udenom
"""
import sys, os, functools
HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER + '/..', HER + '/../../ting']
from lys import *
ROD = os.environ.get('ROD', os.getcwd())
class Kam:
    __slots__ = 'x', 'y', 's', 'r'
    def __init__(s, x=540., y=960., z=1., r=0.): s.x, s.y, s.s, s.r = x, y, z, r
    def bland(a, b, k): return Kam(mix(a.x, b.x, k), mix(a.y, b.y, k), math.exp(mix(math.log(a.s), math.log(b.s), k)), mix(a.r, b.r, k))
    def flyt(a, dx=0., dy=0., z=1., r=0.): return Kam(a.x + dx, a.y + dy, a.s * z, a.r + r)
HEL = Kam()
class Lag:
    """et billede i verden. x, y = midten. lys = funktion af t, der ganges på (tal eller farve). vis = funktion af t: 0-1"""
    def __init__(q, I, x=0., y=0., s=1., d=0., lys=None, vis=None, bev=None, plus=False, navn=''):
        q.I = [I.astype(f32)]; q.x, q.y, q.s, q.d, q.lys, q.vis, q.bev, q.plus, q.navn = x, y, s, d, lys, vis, bev, plus, navn; q.al = I.shape[2] == 4; q.bag = not q.al and not plus
    def mip(q, f):
        n = max(0, int(math.floor(math.log2(max(1e-6, 1 / max(f, 1e-6))) + .15)))
        while len(q.I) <= n and min(q.I[-1].shape[:2]) > 8: J = q.I[-1]; q.I.append(cv2.resize(J, (max(1, J.shape[1] // 2), max(1, J.shape[0] // 2)), interpolation=cv2.INTER_AREA))
        return q.I[min(n, len(q.I) - 1)]
def matrix(I, k, x, y, s, d=0., vink=0., sx=1., w0=None, h0=None):
    """2x3 fra billedets px til skærmen"""
    z = k.s ** (1 + d); f = s * z; h, w = I.shape[:2]; a = k.r + vink; ca, sa = math.cos(a), math.sin(a); cr, sr = math.cos(k.r), math.sin(k.r); ox, oy = x * z, y * z; X, Y = 540 + (k.x - 540) * (1 + .6 * d) + ox * cr - oy * sr, 960 + (k.y - 960) * (1 + .6 * d) + ox * sr + oy * cr; fx, fy = f * (w0 or w) / w, f * (h0 or h) / h
    return f32([[ca * fx * sx, -sa * fy, X - ca * fx * sx * w / 2 + sa * fy * h / 2], [sa * fx * sx, ca * fy, Y - sa * fx * sx * w / 2 - ca * fy * h / 2]])
def laeg_paa(L, q, k, t=0., lys=1.):
    x, y, s, vink, sx, a = q.x, q.y, q.s, 0., 1., 1.
    if q.vis: a = q.vis(t)
    if a <= .003: return L
    if q.bev: u = q.bev(t); x += u.get('x', 0.); y += u.get('y', 0.); s *= u.get('s', 1.); vink = u.get('v', 0.); sx = u.get('sx', 1.)
    w0, h0 = q.I[0].shape[1], q.I[0].shape[0]; I = q.mip(s * k.s ** (1 + q.d)); M = matrix(I, k, x, y, s, q.d, vink, sx, w0, h0); h, w = L.shape[:2]
    P = np.array([[0, 0, 1], [I.shape[1], 0, 1], [0, I.shape[0], 1], [I.shape[1], I.shape[0], 1]], f32) @ M.T; x0, y0, x1, y1 = max(0, int(P[:, 0].min()) - 1), max(0, int(P[:, 1].min()) - 1), min(w, int(P[:, 0].max()) + 2), min(h, int(P[:, 1].max()) + 2)
    if q.bag: x0, y0, x1, y1 = 0, 0, w, h
    if x1 <= x0 or y1 <= y0: return L
    M = M.copy(); M[:, 2] -= (x0, y0); G = cv2.warpAffine(I, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT if q.al else cv2.BORDER_REFLECT_101); v = (q.lys(t) if q.lys else 1.) * np.asarray(lys, f32); U = L[y0:y1, x0:x1]
    if q.plus: U += G[..., :3] * v * a
    elif q.al: U *= 1 - G[..., 3:] * a; U += G[..., :3] * v * a
    elif a < 1: U *= 1 - a; U += G * v * a
    else: U[:] = G * v
    return L
class Verden:
    def __init__(s, *lag, ude=None, inde=None): s.lag = list(lag); s.ude, s.inde = ude or {}, inde or {}
    def tegn(s, k, t=0., L=None, uden=()):
        L = np.zeros((H, W, 3), f32) if L is None else L
        for q in s.lag:
            if q.navn not in uden or not q.navn: laeg_paa(L, q, k, t)
        return L
# ---------------------------------------------------------------- farverne inde og ude
LU = f32((.2126, .7152, .0722))
def hjemme(L, eks=.62, maet=.42, tone=(.84, .96, 1.12), roed=.95):
    """hverdagen: koldt, dæmpet lys. Kun det røde beholder sin farve"""
    g = (L @ LU)[..., None]; r, b = L[..., 0], np.maximum(L[..., 1], L[..., 2]); m = np.clip((r / (b + .012) - 3.3) / 2.5, 0, 1) * np.clip(r / .05, 0, 1); m = (m * roed)[..., None]; k = maet + (1 - maet) * m; return np.maximum(g + (L - g) * k, 0) * (f32(tone) * (1 - m) + m * f32((1.12, .94, .94))) * eks
def story(L, eks=1.10, maet=1.20, tone=(1.06, 1., .90), loeft=.010):
    """storyen: varmt filter, mættet og lyst"""
    g = (L @ LU)[..., None]; return np.maximum(g + (L - g) * maet, 0) * f32(tone) * eks + loeft * f32((1., .8, .7))
# ---------------------------------------------------------------- telefonen i hånden
SKH = 2262.          # skærmens højde i storyens mål (bredden er 1080)
TOP = 132.           # hakket og uret ligger over storyen
class Telefon:
    def __init__(s, mappe=None):
        mappe = mappe or HER + '/telefon'; A = cv2.imread(mappe + '/telefon.png', -1); a = A[..., 3:].astype(f32) / 255; J = lin(A[..., :3])[..., ::-1]; g = (J @ LU)[..., None]; J = np.where(J[..., :1] > 4.2 * J[..., 1:2], J * 1.25, g + (J - g) * .72); s.I = np.dstack([J * a, a]).astype(f32); s.m = cv2.imread(mappe + '/skaerm.png', 0).astype(f32) / 255; o = json.load(open(mappe + '/telefon.json')); s.k = 1080. / o['b']; h, w = s.m.shape
        s.x, s.y = (w / 2 - o['x'] - o['b'] / 2) * s.k, (h / 2 - o['y']) * s.k - TOP - 960; s.lag = Lag(s.I, s.x, s.y, s.k); s.mask = Lag(np.repeat(s.m[..., None], 4, 2), s.x, s.y, s.k); s.sk = Lag(np.dstack([np.zeros_like(s.I[..., :3]), cv2.GaussianBlur(s.I[..., 3], (0, 0), 34)])[::4, ::4], s.x, s.y + 40, s.k * 4)
    def saet(s, ude, inde, k, ui=None, t=0., lys=(.50, .57, .66), skygge=.6, skaerm=1.):
        """tegner telefonen ovenpå `ude`. `inde` er et skærmbillede (1920x1080), der allerede er lagt med det samme kamera k"""
        if k.s < .97: laeg_paa(ude, Lag_(s.sk, skygge), k)
        laeg_paa(ude, s.lag, k, lys=f32(lys)); m = laeg_paa(np.zeros((H, W, 3), f32), s.mask, k)[..., :1]; return ude * (1 - m) + inde * m * skaerm
def Lag_(q, a): r = Lag.__new__(Lag); r.__dict__.update(q.__dict__); r.vis = lambda t: a; return r
import json
def klip(k):
    """hvor på skærmen selve storyen ligger (uden bjælken foroven og forneden)"""
    x, y = gitter(); c, s = math.cos(-k.r), math.sin(-k.r); u, v = (x - k.x), (y - k.y); v = u * s + v * c; return np.clip(v / k.s + 960 + .5, 0, 1) * np.clip(960 - v / k.s + .5, 0, 1)
