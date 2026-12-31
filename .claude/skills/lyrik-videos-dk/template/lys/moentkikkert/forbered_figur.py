"""forbered_figur.py ROD : skærer figuren på taget ud (grabCut) for de billeder, hvor linsen får modlys. ROD/k/zktag -> ROD/lag/fig_%04d.png"""
import cv2, numpy as np, sys, os
R = sys.argv[1]; fra, til = 50, 76
for n in range(fra, til):
    p = f'{R}/k/zktag/{n:04d}.jpg'
    if not os.path.exists(p): continue
    I = cv2.imread(p); sek = n / 25; hov = 60 + 33.5 * (sek - 1); fod = 193 + 45.5 * (sek - 1); x0, x1, y0, y1 = 985, 1185, int(max(0, hov - 14)), int(fod + 10); U = cv2.resize(I[y0:y1, x0:x1], None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC); h, w = U.shape[:2]
    B = cv2.GaussianBlur(U, (0, 0), 1.5).astype(np.float32); D = B - np.median(B, 1, keepdims=True); d = np.maximum(D[..., 2], np.abs(D).sum(2) * .45)          # hvor meget lysere (eller mørkere) end havet i samme række
    m = np.full((h, w), cv2.GC_PR_BGD, np.uint8); m[d < 9] = cv2.GC_BGD; m[d > 20] = cv2.GC_PR_FGD; m[d > 42] = cv2.GC_FGD; Y, Q = np.mgrid[:h, :w]; X = np.abs(Q / 3 + x0 - (1057 + 19 * (sek - 1))); y = Y / 3 + y0; m[X > 76] = cv2.GC_BGD; m[(y > fod - 5) & (X > 22)] = cv2.GC_BGD; m[(y > hov + 62) & (X > 26)] = cv2.GC_BGD; m[y > fod + 1] = cv2.GC_BGD
    cv2.grabCut(U, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 3, cv2.GC_INIT_WITH_MASK); g = ((m == 1) | (m == 3)).astype(np.uint8); g = cv2.morphologyEx(cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((9, 9))), cv2.MORPH_OPEN, np.ones((9, 9))); k, l, st, _ = cv2.connectedComponentsWithStats(g); g = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8) * 255
    g = cv2.GaussianBlur(g, (0, 0), 1.6); O = np.zeros((I.shape[0], I.shape[1]), np.uint8); O[y0:y1, x0:x1] = cv2.resize(g, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); cv2.imwrite(f'{R}/lag/fig_{n:04d}.png', O)
