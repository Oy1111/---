"""Airbrush-cumulus: puffs som bløde kugler, lys fra oven (måne/pink kant), mørk flad bund."""
import numpy as np, os, sys
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom
OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'ab')

def fbm(h, w, octaves=4, base=6, seed=0):
    r = np.random.default_rng(seed); acc = np.zeros((h, w)); amp = 1; tot = 0
    for o in range(octaves):
        n = base * 2 ** o
        g = r.random((n + 1, int(n * w / h) + 2))
        z = zoom(g, (h / (g.shape[0] - 1) * 1.001, w / (g.shape[1] - 1) * 1.001), order=3)[:h, :w]
        acc += z * amp; tot += amp; amp *= 0.5
    acc /= tot
    return (acc - acc.min()) / (acc.max() - acc.min())

def cloud(name, W=1600, H=900, seed=0, n=60, lit=(1.0, 0.86, 0.92), mid=(0.70, 0.52, 0.82), sh=(0.20, 0.13, 0.38),
          rim=(1.0, 0.70, 0.80), tall=1.0, width=0.8, light=(-0.35, -0.85, 0.45), base_frac=0.80):
    r = np.random.default_rng(seed)
    y, x = np.mgrid[0:H, 0:W].astype(float)
    C = np.zeros((H, W, 3)); A = np.zeros((H, W))
    base = H * base_frac
    L = np.array(light); L = L / np.linalg.norm(L)
    nz_ = fbm(H, W, 4, 5, seed + 3)
    puffs = []
    for i in range(n):
        u = r.random()
        cx = W * (0.5 + (u - 0.5) * width)
        prof = np.exp(-((cx / W - 0.5) / (width * 0.32)) ** 2)  # midten højest
        rr = H * (0.06 + 0.14 * r.random() ** 1.6) * (0.55 + 0.6 * prof)
        top = base - H * 0.62 * tall * prof * (0.55 + 0.5 * r.random())
        lo_, hi_ = top + rr, base - rr * 0.35
        cy = r.uniform(min(lo_, hi_), max(lo_, hi_))
        puffs.append((cx, cy, rr))
    # kun puffs der hænger sammen med skymassen (ingen svævende kugler)
    puffs.sort(key=lambda p: -p[2])
    keep = [puffs[0]]
    for p in puffs[1:]:
        if any(np.hypot(p[0] - q[0], p[1] - q[1]) < (p[2] + q[2]) * 0.75 for q in keep): keep.append(p)
    puffs = keep
    puffs.sort(key=lambda p: p[1])  # bagerste (højest oppe) først
    for cx, cy, rr in puffs:
        x0, x1 = int(max(0, cx - rr * 1.3)), int(min(W, cx + rr * 1.3))
        y0, y1 = int(max(0, cy - rr * 1.3)), int(min(H, cy + rr * 1.3))
        xs = x[y0:y1, x0:x1]; ys = y[y0:y1, x0:x1]
        nx = (xs - cx) / rr; ny = (ys - cy) / rr
        d = np.sqrt(nx ** 2 + ny ** 2) + (nz_[y0:y1, x0:x1] - 0.5) * 0.28
        a = np.clip((1 - d) / 0.22, 0, 1)
        nzz = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0, 1))
        lum = 0.25 + 0.75 * np.clip(nx * L[0] + ny * L[1] + nzz * L[2], 0, 1) ** 0.9
        edge = np.clip((d - 0.55) / 0.45, 0, 1) * np.clip(-ny * 1.4, 0, 1)
        col = np.zeros(a.shape + (3,))
        for c in range(3):
            lo = sh[c] + (mid[c] - sh[c]) * np.clip(lum * 1.7, 0, 1)
            col[..., c] = lo + (lit[c] - lo) * np.clip((lum - 0.55) * 2.3, 0, 1)
            col[..., c] = col[..., c] * (1 - edge * 0.6) + rim[c] * edge * 0.6
        # bunden af hver puff mørkere (skygge fra puffen over)
        dark = np.clip((ys - (base - rr * 0.2)) / (H * 0.18), 0, 1)
        col = col * (1 - dark[..., None] * 0.55) + np.array(sh) * dark[..., None] * 0.55
        Cs = C[y0:y1, x0:x1]; As = A[y0:y1, x0:x1]
        C[y0:y1, x0:x1] = Cs * (1 - a[..., None]) + col * a[..., None]
        A[y0:y1, x0:x1] = As + a * (1 - As)
    # flad, blød bund
    bfade = np.clip((base + H * 0.06 - y) / (H * 0.09), 0, 1)
    A *= bfade
    shade_b = np.clip((y - (base - H * 0.25)) / (H * 0.3), 0, 1) * 0.5
    C = C * (1 - shade_b[..., None]) + np.array(sh) * shade_b[..., None]
    A = gaussian_filter(A, 1.2)
    # overspray-korn i kanten
    halo = np.clip(gaussian_filter(A, 14) * 1.4 - A, 0, 1)
    sp = (r.random((H, W)) < 0.02) * halo
    A = np.clip(A + sp * 0.5, 0, 1)
    rgba = np.dstack([np.clip(C, 0, 1), A])
    Image.fromarray((rgba * 255).astype(np.uint8)).save(os.path.join(OUT, name))

if __name__ == '__main__':
    P = dict(lit=(1.0, 0.86, 0.92), mid=(0.66, 0.48, 0.80), sh=(0.17, 0.11, 0.34), rim=(1.0, 0.68, 0.78))
    for i in range(4): cloud(f'cloud{i}.png', seed=i * 13 + 1, **P)
    cloud('cloudT.png', seed=77, n=80, tall=1.35, width=0.6, H=1100, **P)          # tårn-sky
    cloud('cloudL.png', seed=31, n=110, tall=0.45, width=0.95, W=2000, H=700, **P)    # lang, lav bank
    cloud('cloudW.png', seed=99, lit=(1.0, 0.97, 0.95), mid=(0.86, 0.80, 0.94), sh=(0.46, 0.38, 0.64), rim=(1.0, 0.92, 0.95))
    cloud('cloudD.png', seed=41, lit=(0.62, 0.50, 0.82), mid=(0.30, 0.21, 0.52), sh=(0.07, 0.05, 0.17), rim=(0.85, 0.55, 0.85))
    cloud('cloudB.png', seed=55, lit=(0.80, 0.90, 1.0), mid=(0.40, 0.52, 0.85), sh=(0.08, 0.10, 0.28), rim=(0.6, 0.85, 1.0))  # blå (ham)
    cloud('cloudP.png', seed=63, lit=(1.0, 0.80, 0.90), mid=(0.92, 0.42, 0.66), sh=(0.30, 0.08, 0.30), rim=(1.0, 0.75, 0.85))  # pink (hende)
    print('ok')
