"""Baggrundene: rigtige optagelser fra Pexels, beskåret til 9:16, gjort uskarpe med en rund blænde (så lygter bliver til skiver) og farvet ens.
    python3 bag.py [navn ...]        LYS_ROD/film/ID.mp4 -> LYS_ROD/w/bag_NAVN.npy (n, 640, 360, 3) i 30 billeder/s"""
import os, sys, numpy as np, cv2
ROD = os.environ.get('LYS_ROD', os.getcwd()); f32 = np.float32; W, H = 360, 640; cv2.setNumThreads(1)
# navn: (klip, start i klippet, fart, midte i bredden 0-1, zoom, blænde px, lys, farve 0-1, tone, varighed)
B = dict(
    nat=('12118343', .50, 1., .66, 1.0, 2.6, 1.5, .85, (1, 1, 1), 3.5),
    hede=('6479700', 1.0, 1., .40, 1.0, 4.2, .42, .35, (.92, .99, 1.1), 6.5),
    vej=('3010841', 20.6, 1., .52, 1.0, 4.0, .55, .55, (1.05, 1, .92), 6.4),
    tog=('854761', 17.0, 1., .42, 1.0, 3.0, .45, .50, (1, 1.02, 1), 3.6),
    by=('7168423', 2.0, 1., .55, 1.0, 1.5, 1.1, .8, (1, .96, 1), 6.6),
    mark=('5727675', 2.0, 7., .45, 1.0, 3.2, .50, .55, (1, 1, 1), 4.2),
    rund=('6269483', 1.0, 2.2, .45, 1.15, 5.2, .36, .40, (1.02, 1, .96), 3.6),
    aften=('4814489', .5, 1.6, .5, 1.0, 1.6, .45, .75, (1, .95, 1.02), 3.6),
    lygter=('13643105', .2, 1., .62, 1.0, 5.0, 1.1, .55, (1, 1, 1.05), 6.8),
    bokeh=('18361464', .3, 1., .5, 1.0, 1.0, .85, .75, (1, .97, 1), 3.6),
    sol=('18310308', 3.0, 1., .5, 1.0, 2.2, .60, .75, (1.08, 1, .9), 3.8),
    alle=('15238831', 22.5, 1., .5, 1.0, 2.4, .60, .60, (1.02, 1, .95), 3.8),
    park=('4428701', .5, 1., .30, 1.0, 5.0, .50, .50, (1, 1.02, .98), 4.2),
    blok=('5801020', 2.0, 1.4, .5, 1.0, 5.0, .60, .35, (.96, 1, 1.05), 3.8),
    motorvej=('8996085', .2, 1.4, .60, 1.0, 4.4, .50, .50, (1.03, 1, .95), 3.8),
    natvej=('17675043', 4.6, 1.3, .5, 1.25, 2.2, 1.5, .8, (1, .96, .92), 9.6))
def skive(r):
    n = int(np.ceil(r)) * 2 + 1; y, x = np.mgrid[:n, :n] - n // 2; k = np.clip(r + .5 - np.hypot(x, y), 0, 1).astype(f32); return k / k.sum()
def lav(n):
    kl, a, fart, mx, z, r, eks, maet, tone, sek = B[n]; c = cv2.VideoCapture(f'{ROD}/film/{kl}.mp4'); fps = c.get(5); N = int(round(sek * 30)); idx = [a * fps + i * fart * fps / 30 for i in range(N)]; last = int(c.get(7)) - 2; c.set(1, int(idx[0])); pos = int(idx[0]); I = None; O = np.zeros((N, H, W, 3), np.uint8); K = skive(r); g0 = None; q0 = None
    def naeste():
        nonlocal pos
        ok, J = c.read(); pos += 1; return J if ok else None
    def fremkald(J):
        h, w = J.shape[:2]; bh = h / z; bw = bh * W / H
        if bw > w: bw = w; bh = bw * H / W
        x0 = int(np.clip(mx * w - bw / 2, 0, w - bw)); y0 = int((h - bh) / 2); J = cv2.resize(J[y0:y0 + int(bh), x0:x0 + int(bw)], (W, H), interpolation=cv2.INTER_AREA); L = (J[..., ::-1].astype(f32) / 255) ** 2.2; L = L + 5 * np.maximum(L - .75, 0) * L; L = cv2.filter2D(L, -1, K, borderType=cv2.BORDER_REFLECT); g = (L @ f32((.25, .65, .10)))[..., None]; return (g + (L - g) * maet) * eks * f32(tone)
    A = fremkald(naeste()); Bn = None; pa = pos - 1; pb = pa
    for i, q in enumerate(idx):
        q = min(q, last); 
        while pb < q + 1e-6:
            J = naeste()
            if J is None: break
            if pb + 1 >= int(q) - 1: 
                if Bn is not None: A, pa = Bn, pb
                Bn = fremkald(J)
            pb += 1
        k = float(np.clip(q - pa, 0, 1)) if fart < 1.2 else 1.; F = A if Bn is None else A * (1 - k) + Bn * k; O[i] = np.clip(F, 0, 1) ** (1 / 2.2) * 255 + .5
    np.save(f'{ROD}/w/bag_{n}.npy', O); cv2.imwrite(f'{ROD}/w/bag_{n}.jpg', np.hstack([O[0], O[N // 2], O[-1]])[..., ::-1]); print(n, N, 'lys', round(float(O.mean() / 255), 3), flush=True)
if __name__ == '__main__': [lav(n) for n in (sys.argv[1:] or B)]
