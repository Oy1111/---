"""laver nålesporene (mat/<navn>.spor.png) af de rigtige fotos"""
import cv2, sys, numpy as np
from sving import plade, toner
f32 = np.float32
def fra(n, udsnit=None):
    q = cv2.imread(f'mat/{n}.png', -1)
    if udsnit: x0, y0, x1, y1 = udsnit; q = q[y0:y1, x0:x1]
    return q[..., :3], q[..., 3].astype(f32) / 255
def gem(navn, D, M, w, dx=11., boelge=9.4, r=1.5, tyk=(.2, 5.0), **k):
    h = int(w * D.shape[0] / D.shape[1]); O = plade(D, w, h, dx=dx, r=r, maske=M, boelge=boelge, tyk=tyk, **k); cv2.imwrite(f'mat/{navn}.spor.png', (O * 255).astype(np.uint8)); print(navn, w, h)
def tone(I, M, lo=3, hi=97, gamma=1., lokal=2.4, loeft=.0):
    g = cv2.cvtColor(I, cv2.COLOR_BGR2GRAY); g = cv2.createCLAHE(lokal, (5, 5)).apply(g).astype(f32); a, b = np.percentile(g[M > .6], (lo, hi)); return np.clip(np.clip(1 - (g - a) / (b - a), 0, 1) ** gamma + loeft, 0, 1)
V = sys.argv[1:]
def skal(n): return not V or n in V
if skal('kenti'): I, M = fra('kenti'); J = cv2.resize(I, None, fx=1, fy=1); b = cv2.GaussianBlur(J, (0, 0), 7); J = np.clip(J.astype(f32) * 2.3 - b.astype(f32) * 1.3, 0, 255).astype(np.uint8); D = tone(J, M, 2, 97.5, gamma=.88, lokal=2.6); v = cv2.GaussianBlur(((I[..., 2].astype(f32) - I[..., 0]) > 0).astype(f32), (0, 0), 9); D = np.clip(D - .22 * v, 0, 1); gem('kenti', D, M, 960, dx=8.8, boelge=8., tyk=(.2, 6.2))
if skal('oeje'):
    I = cv2.imread('../foto/rå/oeje.jpg')[70:560, 250:960]; h, w = I.shape[:2]; y, x = np.mgrid[0:h, 0:w]; M = np.clip(1.6 - 1.55 * np.hypot((x - w * .47) / (w * .5), (y - h * .47) / (h * .5)), 0, 1).astype(f32); D = toner(I, 1, 88, 1.15, 1.6); gem('oeje', D, M, 900)
if skal('live'): I = cv2.imread('../foto/yt/kenti_2.jpg')[60:720, 60:960]; h, w = I.shape[:2]; M = np.ones((h, w), f32); gem('live', toner(I, 2, 97, .9, 2.4), M, 900)
if skal('latter'): I, M = fra('latter'); gem('latter', tone(I, M, 2, 97, .9, 2.6, .16), M, 900, dx=10)
if skal('inter'): I, M = fra('inter', (40, 0, 840, 640)); gem('inter', tone(I, M, 2, 98, .8, 3.), M, 760)
if skal('wraith'): I, M = fra('wraith'); gem('wraith', tone(I, M, 4, 96, 1., 2.2), M, 900)
if skal('uden'): I = cv2.imread('../foto/yt/udenfor_0.jpg')[10:600, 300:1000]; h, w = I.shape[:2]; gem('uden', toner(I, 2, 96, .85, 3.), np.ones((h, w), f32), 900)
