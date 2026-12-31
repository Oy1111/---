"""Tager vingerne af møllen (Pexels 6470641) og gemmer én vinge, så den kan dreje. Og himmelmasken til Erasmusbroen (5402027)."""
import cv2, numpy as np, sys, os
os.chdir(sys.argv[1]); I = cv2.imread('foto/6470641.jpg').astype(np.float32); h, w = I.shape[:2]; NAV = (1690, 607)
hm = cv2.imread('lag/h_6470641.png', 0).astype(np.float32) / 255
P = lambda *p: cv2.fillPoly(np.zeros((h, w), np.uint8), [np.int32(p)], 1)
top = P((1675, 560), (1755, 175), (1868, 185), (1800, 560)); ven = P((1262, 600), (1290, 495), (1680, 565), (1680, 625), (1400, 625)); hoj = P((1735, 575), (2150, 612), (2125, 735), (1735, 700)); ned = P((1655, 640), (1712, 640), (1628, 1055), (1520, 1040), (1620, 700)); nav = P((1655, 540), (1760, 540), (1760, 600), (1655, 640))
# himlen som en blød flade uden vinger
sk = (hm > .5) & (np.arange(h)[:, None] < 1080); luk = cv2.erode(sk.astype(np.uint8), np.ones((9, 9))).astype(np.float32); luk[(top | ven | hoj) > 0] = 0
a, b = I * luk[..., None], luk; S = None
for s in (260, 120, 50): n = cv2.GaussianBlur(cv2.resize(a, (w // 4, h // 4), interpolation=3), (0, 0), s / 4); d = cv2.GaussianBlur(cv2.resize(b, (w // 4, h // 4), interpolation=3), (0, 0), s / 4)[..., None]; r = n / np.maximum(d, 1e-4); k = np.clip(d * 4, 0, 1); S = r if S is None else S * (1 - k) + r * k
S = cv2.resize(S, (w, h), interpolation=3) + np.random.default_rng(2).normal(0, 2.2, (h, w, 1)).astype(np.float32)
# vingen: alt i det øverste felt, der ikke er himmel
d = np.abs(I - S).max(2); al = np.clip((d - 9) / 22, 0, 1) * cv2.GaussianBlur(top.astype(np.float32), (0, 0), 1.5); bj = P((1684, 612), (1697, 612), (1722, 480), (1700, 480)).astype(np.float32); al = np.maximum(al, cv2.GaussianBlur(bj, (0, 0), 1)); q = 470; V = np.dstack([I, al * 255])[NAV[1] - q:NAV[1] + q, NAV[0] - q:NAV[0] + q].clip(0, 255).astype(np.uint8); cv2.imwrite('lag/vinge.png', V)
# ren mølle: himmel, hvor der var himmel, og spejling af kroppen, hvor vingen lå foran
R = I.copy(); akse = 1745; M = I[:, np.clip(2 * akse - np.arange(w), 0, w - 1)]; bl = lambda m, s=3: cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8), np.ones((5, 5))).astype(np.float32), (0, 0), s)[..., None]
R = R * (1 - bl(ned)) + M * bl(ned)
hh = hoj * (np.arange(w)[None] < 1885) * (np.arange(h)[:, None] > 628); R = R * (1 - bl(hh, 2)) + M * bl(hh, 2)
for m in (top, ven, hoj * (np.arange(w)[None] >= 1880)): R = R * (1 - bl(m)) + S * bl(m)
R = cv2.inpaint(R.clip(0, 255).astype(np.uint8), (nav | (hoj * (np.arange(w)[None] < 1885) * (np.arange(h)[:, None] <= 632) * (np.arange(w)[None] > 1755))).astype(np.uint8), 9, cv2.INPAINT_TELEA); cv2.imwrite('lag/moelle.jpg', R, [1, 95])
m2 = np.maximum(hm, np.maximum(top, ven)); gd = (np.abs(R.astype(np.float32) - S).max(2) < 16) & (np.arange(h)[:, None] < 1080); lab = cv2.connectedComponents(gd.astype(np.uint8))[1]; m2 = (lab == lab[10, 10]).astype(np.float32); m2 = cv2.morphologyEx(m2, cv2.MORPH_CLOSE, np.ones((5, 5))); cv2.imwrite('lag/h_moelle.png', (cv2.GaussianBlur(m2, (0, 0), 1.2) * 255).astype(np.uint8))
# Rotterdam: himlen er næsten ensfarvet, så alt andet end den er forgrund
I = cv2.imread('foto/5402027.jpg').astype(np.float32); G = cv2.GaussianBlur(I, (0, 0), 1.2); rk = np.median(np.concatenate([G[:, 300:900], G[:, 1660:1860]], 1), 1); rk = cv2.GaussianBlur(rk[:, None], (0, 0), 12); hz = 712; d = np.abs(G - rk).max(2); m = 1 - np.clip((d - 9) / 10, 0, 1); m *= np.clip((hz - np.arange(I.shape[0])) / 14, 0, 1)[:, None]; cv2.imwrite('lag/h_rotterdam.png', (m * 255).astype(np.uint8))
