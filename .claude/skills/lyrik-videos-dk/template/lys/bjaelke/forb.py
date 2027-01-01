"""Ansigter -> papirlag, og TopGunn -> trykt raster med klippekant. python3 forb.py hun|eks|kryds|ham|cover"""
import sys; sys.path.insert(0, '.'); import os; sys.path.insert(0, (os.environ.get('LYRIK') or os.path.abspath(os.path.dirname(os.path.realpath(__file__)) + '/../../..')) + '/stile')
from bj import *
import rapper, subprocess
os.makedirs('port', exist_ok=True); os.makedirs('tryk', exist_ok=True)
def nedtone(f, k): return tuple(int(v) for v in np.clip(np.array(f) * k, 0, 255))
def lag(img, a, oje, navn, TR, FA, sl=3.2, eps=1.6, ekstra=(), mindst=70, st=None):
    """TR = lysgraenser, FA = farver (en mere). oje = (midt mellem oejnene x, y, afstand)"""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32); g = cv2.bilateralFilter(g, 9, 22, 7); g = cv2.GaussianBlur(g, (0, 0), sl * .5); x, y, d = oje; U = []; M = (a > 127).astype(np.uint8) * 255; M = cv2.GaussianBlur(M, (0, 0), 3)
    s = 1. / d; pa = lambda m, e=eps, mi=mindst: konturer(m, e, mi); U.append((pa(M, 2.2, 900), FA[0], 0))
    for i, (tr, f) in enumerate(zip(TR, FA[1:])): m = ((g > tr) & (M > 140)).astype(np.uint8) * 255; m = cv2.medianBlur(m, 5); U.append((pa(m), f, i + 1))
    for m, f, h in ekstra: U.append((pa(m, 1.2, 12), f, h))
    json.dump(dict(lag=U, s=s, dx=-float(x), dy=-float(y)), open(f'port/{navn}.json', 'w')); print(navn, [len(u[0]) for u in U])
def oejne(img):
    z = rapper.ansigter(img)[0]; return z

def trykt(q, ud_, ank, sk=1., r=5.2, hvid=13, punge=1.0):
    """BGRA -> blaat raster paa cremepapir med hvid klippekant (faa lige snit)"""
    q = cv2.resize(q, None, fx=sk, fy=sk, interpolation=cv2.INTER_CUBIC); q = cv2.copyMakeBorder(q, 40, 0, 40, 40, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); h, w = q.shape[:2]; a = q[..., 3].astype(f32) / 255; g = cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2GRAY).astype(f32)
    m = a > .9; lo, hi = np.percentile(g[m], (2, 98.5)); g = np.clip((g - lo) / (hi - lo), 0, 1) ** punge; g = np.clip(g + .55 * (g - cv2.GaussianBlur(g, (0, 0), 3.2)) + .25 * (g - cv2.GaussianBlur(g, (0, 0), 24)), 0, 1)
    y, x = np.mgrid[0:h, 0:w].astype(f32); c, s = math.cos(.62), math.sin(.62); u, v = (x * c + y * s) / r * math.pi, (-x * s + y * c) / r * math.pi; ras = .5 + .25 * (np.cos(u) + np.cos(v)); k = np.clip((g * 1.06 - .02 - (ras * .62 + .19)) * 4.2 + .5, 0, 1); k = np.clip(.72 * k + .28 * g, 0, 1)
    moerk, lys_ = f32((17, 31, 45)), f32((240, 235, 225)); F = moerk * (1 - k[..., None]) + lys_ * k[..., None]; A = (a > .5).astype(np.uint8) * 255; n, L, St, _ = cv2.connectedComponentsWithStats(A); A = ((L == 1 + int(np.argmax(St[1:, 4]))) * 255).astype(np.uint8)
    D = cv2.dilate(A, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * hvid + 1,) * 2)); K_, _ = cv2.findContours(D, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); K_ = cv2.approxPolyDP(max(K_, key=cv2.contourArea), 3.2, True); D = np.zeros_like(A); cv2.fillPoly(D, [K_], 255, cv2.LINE_AA); aa = cv2.GaussianBlur(A.astype(f32) / 255, (0, 0), .8)[..., None]; F = F * aa + f32((243, 240, 233)) * (1 - aa)
    ok = D.max(0).nonzero()[0]; x0, x1 = ok[0], ok[-1] + 1; y0 = D.max(1).nonzero()[0][0]; O = np.dstack([F[..., ::-1], D.astype(f32)])[y0:, x0:x1]; cv2.imwrite(ud_, O.astype(np.uint8)); json.dump([float(ank[0] * sk + 40 - x0), float(ank[1] * sk + 40 - y0), float(ank[2] * sk)], open(ud_[:-4] + '.json', 'w'))
def anker(I):
    """midt mellem oejnene ud fra ansigtet, og afstanden mellem dem"""
    z = rapper.ansigter(I)[0]; return z[0] + z[2] / 2, z[1] + z[3] * .30, z[2] * .46
