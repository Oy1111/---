"""Skiller fotoet af møntkikkerten (Pexels 14749287, 2600x3900) i lag: baggrund uden kikkert, krop og hoved. Brug: python3 forbered_kikkert.py foto.jpg mappe"""
import cv2, numpy as np, sys
f, ud = sys.argv[1:3]; I = cv2.imread(f); h, w = I.shape[:2]; q = 3.
HOVED = np.float32([(135, 490), (150, 470), (222, 426), (258, 376), (572, 373), (602, 426), (680, 480), (696, 494), (696, 612), (642, 691), (218, 691), (136, 612)]) * q
KROP = np.float32([(352, 680), (468, 680), (468, 838), (474, 842), (566, 936), (568, 948), (700, 966), (779, 981), (779, 1300), (52, 1300), (55, 960), (120, 952), (249, 941), (252, 934), (348, 842), (354, 838)]) * q
def maske(P, bl):
    m = np.zeros((h * 1, w), np.uint8); cv2.fillPoly(m, [np.int32(P)], 255); return cv2.GaussianBlur(m, (0, 0), bl).astype(np.float32) / 255
def forfin(P, s=4, b=9):
    """grabcut langs kanten, så masken følger metallet"""
    J = cv2.resize(I, (w // s, h // s), interpolation=3); m = np.zeros(J.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P / s)], 1); k = np.ones((b, b), np.uint8); ind = cv2.erode(m, k); yd = cv2.dilate(m, k); g = np.where(ind > 0, 1, np.where(yd == 0, 0, np.where(m > 0, 3, 2))).astype(np.uint8); g[-3:][m[-3:] > 0] = 1
    a, c = np.zeros((1, 65)), np.zeros((1, 65)); cv2.grabCut(J, g, None, a, c, 4, cv2.GC_INIT_WITH_MASK); r = ((g == 1) | (g == 3)).astype(np.float32); return np.clip((cv2.resize(cv2.GaussianBlur(r, (0, 0), 1.1), (w, h), interpolation=3) - .25) * 2, 0, 1)
mh = maske(HOVED, 2.2); top = np.clip((430 * q - np.arange(h)) / (40 * q), 0, 1)[:, None]; mh = mh * (1 - top) + maske(HOVED, 16) * top          # bagkanten af hovedet er uskarp i fotoet
mk = maske(KROP, 2.4); alt = np.clip(np.maximum(mh, mk), 0, 1)
def fyld(J, m):
    """udfylder hullet række for række fra venstre og højre kant, for baggrunden er lag på lag: himmel, horisont, by"""
    J = J.astype(np.float32); d = cv2.dilate((m > .004).astype(np.uint8), np.ones((61, 61))); r = J.copy(); G = cv2.blur(J, (1, 9))
    for y in range(h):
        x = np.flatnonzero(d[y])
        if len(x):
            a, b = x[0], x[-1] + 1; va = G[y, max(0, a - 70):max(1, a)].mean(0) if a > 4 else G[y, min(w - 1, b):min(w, b + 70)].mean(0); vb = G[y, b:b + 70].mean(0) if b < w - 4 else va; k = np.linspace(0, 1, b - a)[:, None]; k = k * k * (3 - 2 * k); r[y, a:b] = va * (1 - k) + vb * k
    e = cv2.GaussianBlur(r, (0, 0), 34); k = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 16)[..., None]; return r * (1 - k) + e * k
bag = fyld(I, alt); K_ = I.astype(np.float32); hals = slice(int(560 * q), int(700 * q)); x0, x1 = int(330 * q), int(495 * q)
prof = I[int(712 * q):int(730 * q), x0:x1].astype(np.float32).mean(0); K2 = K_.copy(); K2[hals, x0:x1] = prof[None] * np.linspace(.55, .80, hals.stop - hals.start)[:, None, None]; mk2 = mk.copy(); y = np.arange(h)[:, None]; hm = np.zeros((h, w), np.float32); hm[hals, int(353 * q):int(467 * q)] = 1; hm = cv2.GaussianBlur(hm, (0, 0), 2.4); mk2 = np.maximum(mk, hm)
NED = 2100; c0 = int(1281 * q); K2[int(1274 * q):, int(470 * q):int(660 * q)] = np.linspace(0, 1, int(660 * q) - int(470 * q))[None, :, None] * (K2[int(1274 * q):c0, int(664 * q):int(676 * q)].mean((0, 1)) - K2[int(1274 * q):c0, int(452 * q):int(464 * q)].mean((0, 1))) + K2[int(1274 * q):c0, int(452 * q):int(464 * q)].mean((0, 1)); LUK = lambda X, m=1: np.concatenate([X[:c0], np.repeat(X[c0 - 14:c0].mean(0, keepdims=True), h - c0 + NED, 0) * m])      # soklen fortsætter nedad (knappen under slidsen væk)
gl = np.linspace(1, .42, h - c0 + NED)[:, None, None] ** 1.2; st = np.random.default_rng(3).normal(0, 1, (h - c0 + NED, w // 40 + 1)).astype(np.float32); st = cv2.GaussianBlur(cv2.resize(st, (w, h - c0 + NED), interpolation=1), (0, 0), 14, sigmaY=1.1)[..., None] * 5
K2 = LUK(K2, gl); K2[c0:] += st * gl; mk2 = np.concatenate([mk2[:c0], np.repeat(mk2[c0 - 1:c0], h - c0 + NED, 0)]); bag = np.concatenate([bag, cv2.GaussianBlur(bag[:-NED - 1:-1], (0, 0), 30) * np.linspace(1, .5, NED)[:, None, None]]).astype(np.float32)
s = .8          # 2080 bred
R = lambda X: cv2.resize(X, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
cv2.imwrite(ud + '/bag.jpg', R(bag), [1, 95]); np.savez(ud + '/kik.npz', krop=np.clip(R(K2), 0, 255).astype(np.uint8), mk=(R(mk2) * 255).astype(np.uint8), hoved=R(I), mh=(R(mh) * 255).astype(np.uint8), s=s)
pr = bag * (1 - mk2[..., None]) + K2 * mk2[..., None]; cv2.imwrite(ud + '/pr.jpg', np.hstack([cv2.resize(x.astype(np.float32), (600, 1384), interpolation=3) for x in (bag, pr)]), [1, 88])
