"""Airbrush-materialer til 'Lamin - Enzym': stof, skyer, sprøjtekorn, portræt."""
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter, zoom
import os, sys
OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'ab')
rng = np.random.default_rng(7)

def save(a, name):
    a = np.clip(a, 0, 1)
    Image.fromarray((a * 255).astype(np.uint8)).save(os.path.join(OUT, name))

def fbm(h, w, octaves=5, base=4, seed=0):
    r = np.random.default_rng(seed); acc = np.zeros((h, w)); amp = 1; tot = 0
    for o in range(octaves):
        n = base * 2 ** o
        g = r.random((n + 1, int(n * w / h) + 1))
        z = zoom(g, (h / g.shape[0] * 1.0001, w / g.shape[1] * 1.0001), order=3)[:h, :w]
        acc += z * amp; tot += amp; amp *= 0.5
    acc /= tot
    return (acc - acc.min()) / (acc.max() - acc.min())

# 1) Strikket bomuld (jersey) – fliseklar 512x512, gråtoner (bruges som overlay)
def fabric():
    S = 512
    y, x = np.mgrid[0:S, 0:S].astype(float)
    col = 6.0; row = 4.0
    cx = (x % col) / col; ry = (y % row) / row
    # V-masker: to skrå tråde pr. kolonne
    v = np.abs((cx - 0.5) * 2) - (ry - 0.5) * 0.6
    loop = np.exp(-((v - 0.35) ** 2) / 0.03)
    groove = np.exp(-((cx - 0.5) ** 2) / 0.004)
    tex = 0.55 + 0.35 * loop - 0.25 * groove
    tex += (rng.random((S, S)) - 0.5) * 0.25
    tex = gaussian_filter(tex, 0.6)
    tex = (tex - tex.min()) / (tex.max() - tex.min())
    save(tex, 'fabric.png')
    # store folder (lav frekvens) til skygge/lys hen over billedet
    F = fbm(960, 540, octaves=3, base=2, seed=3)
    F = gaussian_filter(F, 18)
    F = (F - F.min()) / (F.max() - F.min())
    save(F, 'folds.png')

# 2) Sprøjtekorn – overspray-pletter i flere lag (RGBA hvide pletter)
def speckle(name, S=1024, n=26000, seed=1, rmax=2.2):
    r = np.random.default_rng(seed)
    a = np.zeros((S, S))
    xs = r.random(n) * S; ys = r.random(n) * S
    rs = r.random(n) ** 3 * rmax + 0.4
    for x0, y0, rr in zip(xs, ys, rs):
        x0i, y0i = int(x0), int(y0); R = int(rr + 2)
        ys_, xs_ = np.mgrid[-R:R + 1, -R:R + 1]
        d = np.sqrt((xs_ + y0 * 0) ** 2 + ys_ ** 2)
        blob = np.clip(rr + 0.5 - d, 0, 1)
        yy = (ys_ + y0i) % S; xx = (xs_ + x0i) % S
        a[yy, xx] = np.maximum(a[yy, xx], blob * (0.5 + 0.5 * r.random()))
    rgba = np.zeros((S, S, 4)); rgba[..., :3] = 1; rgba[..., 3] = a
    Image.fromarray((rgba * 255).astype(np.uint8)).save(os.path.join(OUT, name))

# 3) Skyer – airbrush-bløde, lyset fra oven (pink/fersken kant), indigo bund
def cloud(name, W=1400, H=700, seed=0, n=26, top=(1.0, 0.78, 0.86), mid=(0.62, 0.46, 0.78), bot=(0.16, 0.10, 0.32), flat=0.72):
    r = np.random.default_rng(seed)
    d = np.zeros((H, W))
    y, x = np.mgrid[0:H, 0:W].astype(float)
    base = H * flat
    for i in range(n):
        cx = W * (0.12 + 0.76 * r.random())
        span = 1 - abs(cx / W - 0.5) * 1.7
        rr = H * (0.10 + 0.22 * r.random()) * (0.5 + 0.6 * span)
        cy = base - rr * (0.2 + 0.9 * r.random()) * span
        d += np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * rr ** 2))
    d *= (y < base + H * 0.12) * 1.0 + (y >= base + H * 0.12) * np.exp(-((y - base - H * 0.12) / (H * 0.05)) ** 2)
    d = gaussian_filter(d, 3)
    n1 = fbm(H, W, 5, 6, seed + 11)
    dd = d * (0.75 + 0.5 * n1)
    alpha = np.clip((dd - 0.35) / 0.55, 0, 1) ** 1.2
    alpha = gaussian_filter(alpha, 2.5)
    # lys: gradient af tætheden opad → kant-lys
    gy = np.gradient(gaussian_filter(dd, 6), axis=0)
    rim = np.clip(-gy * 22, 0, 1)
    # højde inde i skyen
    hh = np.clip((y - (base - H * 0.55)) / (H * 0.7), 0, 1)
    shade = np.clip(1 - hh + rim * 0.9 + (n1 - 0.5) * 0.25, 0, 1.2)
    col = np.zeros((H, W, 3))
    for c in range(3):
        lo = bot[c] + (mid[c] - bot[c]) * np.clip(shade * 1.6, 0, 1)
        col[..., c] = lo + (top[c] - lo) * np.clip((shade - 0.55) * 2.2, 0, 1)
    col = np.clip(col + rim[..., None] * 0.25, 0, 1)
    # overspray: små korn i kanten
    sp = (r.random((H, W)) < 0.012) * np.clip(gaussian_filter(alpha, 10) * 1.5, 0, 1) * (1 - alpha)
    alpha = np.clip(alpha + sp * 0.6, 0, 1)
    rgba = np.dstack([col, alpha])
    Image.fromarray((np.clip(rgba, 0, 1) * 255).astype(np.uint8)).save(os.path.join(OUT, name))

# 4) Røg-dis – store bløde slør (tilfældige, fliseklare nok)
def smoke(name, W=1200, H=1200, seed=5, col=(0.93, 0.86, 1.0)):
    n = fbm(H, W, 5, 3, seed)
    y, x = np.mgrid[0:H, 0:W].astype(float)
    rad = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    a = np.clip((n - 0.42) * 2.2, 0, 1) * np.clip(1 - rad, 0, 1) ** 1.3
    a = gaussian_filter(a, 6)
    rgba = np.zeros((H, W, 4)); rgba[..., :3] = col; rgba[..., 3] = a
    Image.fromarray((np.clip(rgba, 0, 1) * 255).astype(np.uint8)).save(os.path.join(OUT, name))

# 5) Lamin som airbrush-portræt: glat, gradient-mappet i solnedgangspaletten, bløde kanter
def portrait(src, name):
    im = Image.open(src).convert('RGBA')
    a = np.asarray(im).astype(float) / 255
    L = (0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2])
    A = a[..., 3]
    Ls = gaussian_filter(L * A, 3.2) / np.maximum(gaussian_filter(A, 3.2), 1e-3)
    Ls = 0.6 * Ls + 0.4 * gaussian_filter(Ls, 1.2)
    Ls = np.clip((Ls - 0.03) / 0.85, 0, 1) ** 0.85
    stops = [(0.0, (0.05, 0.03, 0.11)), (0.18, (0.14, 0.08, 0.30)), (0.38, (0.40, 0.17, 0.48)),
             (0.58, (0.78, 0.33, 0.52)), (0.78, (1.0, 0.62, 0.50)), (1.0, (1.0, 0.93, 0.82))]
    col = np.zeros(L.shape + (3,))
    for (p0, c0), (p1, c1) in zip(stops[:-1], stops[1:]):
        m = (Ls >= p0) & (Ls <= p1); k = ((Ls - p0) / (p1 - p0))[m]
        for c in range(3): col[..., c][m] = c0[c] + (c1[c] - c0[c]) * k
    H, W = L.shape
    y = np.mgrid[0:H, 0:W][0].astype(float)
    fade = np.clip((H * 0.97 - y) / (H * 0.35), 0, 1) ** 1.4   # bunden toner ud som airbrush
    Af = gaussian_filter(A, 4) * fade
    rgba = np.dstack([col, np.clip(Af, 0, 1)])
    Image.fromarray((np.clip(rgba, 0, 1) * 255).astype(np.uint8)).save(os.path.join(OUT, name))

if __name__ == '__main__':
    what = sys.argv[1:] or ['fabric', 'speckle', 'cloud', 'smoke', 'portrait']
    if 'fabric' in what: fabric()
    if 'speckle' in what:
        speckle('speck1.png', seed=1); speckle('speck2.png', seed=2, n=12000, rmax=3.5)
    if 'cloud' in what:
        for i in range(5): cloud(f'cloud{i}.png', seed=i * 13 + 1)
        cloud('cloudW.png', seed=99, top=(1.0, 0.97, 0.95), mid=(0.85, 0.80, 0.93), bot=(0.45, 0.38, 0.62))
        cloud('cloudD.png', seed=41, top=(0.62, 0.48, 0.80), mid=(0.30, 0.20, 0.50), bot=(0.08, 0.05, 0.18))
    if 'smoke' in what:
        smoke('smoke0.png', seed=5); smoke('smoke1.png', seed=8)
        smoke('smokeP.png', seed=12, col=(1.0, 0.72, 0.86))
    if 'portrait' in what:
        portrait('/tmp/claude-0/s/918932066187/scratchpad/lamin_vector.png', 'lamin_ab.png')
    print('ok')
