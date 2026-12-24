#!/usr/bin/env python3
"""Foto/udklip -> graveret pengeseddel-portræt (stålstik / intaglio) som PNG med alpha.

Brug:
  python3 engrave.py UDKLIP.png UD.png [--h 1600] [--spacing 7] [--ink "#16302a"]
                     [--crop x0,y0,x1,y1] [--gamma 1.1] [--cross 0.55] [--wave 9]
                     [--bulge 0.10] [--angle 0] [--contrast 1.25] [--light 0]

Hvordan:
  1. Lysstyrke (L) fra udklippet -> CLAHE + let blur.
  2. Vandrette linjer (afstand --spacing) der bølger med billedets form (--wave: forskydning
     efter udglattet lysstyrke, som Rutt-Etra) og bukker rundt om en ellipse (--bulge), så
     linjerne "følger" ansigtets rundhed som på rigtige sedler.
  3. Linjens tykkelse = mørke^gamma (tyk i skygger, tynd/væk i lys).
  4. Krydsskravering i ~35 grader i de mørkeste områder (> --cross).
  5. Prikker (stipple) i mellemtonerne giver hud-tekstur.
Output: blæk i --ink-farve, alpha = blækdækning (kan farves om i canvas med 'source-in').
"""
import argparse
import numpy as np
import cv2
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("out")
ap.add_argument("--h", type=int, default=1600)
ap.add_argument("--spacing", type=float, default=7.0)
ap.add_argument("--ink", default="#16302a")
ap.add_argument("--crop", default=None)
ap.add_argument("--gamma", type=float, default=1.1)
ap.add_argument("--cross", type=float, default=0.55)
ap.add_argument("--wave", type=float, default=9.0)
ap.add_argument("--bulge", type=float, default=0.10)
ap.add_argument("--angle", type=float, default=0.0)
ap.add_argument("--contrast", type=float, default=1.25)
ap.add_argument("--light", type=float, default=0.0, help="løft lysstyrken (0..0.3)")
ap.add_argument("--stipple", type=float, default=1.0)
a = ap.parse_args()

im = Image.open(a.src).convert("RGBA")
if a.crop:
    x0, y0, x1, y1 = [int(v) for v in a.crop.split(",")]
    im = im.crop((x0, y0, x1, y1))
W0, H0 = im.size
H = a.h
W = int(round(W0 * H / H0))
im = im.resize((W, H), Image.LANCZOS)
arr = np.asarray(im).astype(np.float32) / 255.0
alpha = arr[..., 3]
gray = (0.3 * arr[..., 0] + 0.59 * arr[..., 1] + 0.11 * arr[..., 2])
g8 = (np.clip(gray, 0, 1) * 255).astype(np.uint8)
clahe = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(8, 8))
g8 = clahe.apply(g8)
L = g8.astype(np.float32) / 255.0
L = cv2.GaussianBlur(L, (0, 0), a.spacing * 0.35)
L = np.clip((L - 0.5) * a.contrast + 0.5 + a.light, 0, 1)
D = (1.0 - L) * (alpha > 0.5)  # mørke 0..1, kun inden for figuren
D = cv2.GaussianBlur(D, (0, 0), 1.2)
Ls = cv2.GaussianBlur(L, (0, 0), a.spacing * 3)  # til bølge-forskydning

SS = 2  # supersampling
canvas = np.zeros((H * SS, W * SS), np.uint8)
cx, cy = W * 0.5, H * 0.38
rx, ry = W * 0.55, H * 0.55
SHIFT = 4
F = 1 << SHIFT


def sample(img, x, y):
    xi = np.clip(x.astype(int), 0, W - 1)
    yi = np.clip(y.astype(int), 0, H - 1)
    return img[yi, xi]


def draw_family(angle_deg, spacing, weight_fn, ylo=-0.3, yhi=1.3, bulge=a.bulge, wave=a.wave):
    th = np.deg2rad(angle_deg)
    ca, sa = np.cos(th), np.sin(th)
    diag = np.hypot(W, H)
    xs = np.arange(-diag * 0.2, diag * 1.2, 1.5)
    v = -diag * 0.2
    while v < diag * 1.2:
        # parametrisk linje i roteret koordinatsystem
        u = xs
        px = cx + (u - diag * 0.5) * ca - (v - diag * 0.5) * sa
        py = cy + (u - diag * 0.5) * sa + (v - diag * 0.5) * ca
        # bulge: buk linjen rundt om ellipsen (som om den ligger på en kugle)
        nx = (px - cx) / rx
        ny = (py - cy) / ry
        r2 = np.clip(nx * nx + ny * ny, 0, 1)
        py = py + bulge * H * (1 - r2) * np.sign(ny + 1e-6) * 0.35 * (np.abs(ny) ** 0.5)
        py = py - wave * (sample(Ls, px, py) - 0.5) * 2
        inside = (px >= 0) & (px < W) & (py >= 0) & (py < H)
        if inside.sum() > 2:
            d = sample(D, px, py) * inside
            w = weight_fn(d) * spacing * 0.5
            # split i segmenter hvor w > lille
            on = w > 0.12
            idx = np.where(on)[0]
            if len(idx):
                breaks = np.where(np.diff(idx) > 1)[0]
                segs = np.split(idx, breaks + 1)
                for s in segs:
                    if len(s) < 2:
                        continue
                    X = px[s]
                    Y = py[s]
                    ww = w[s]
                    # normal ~ vinkelret på linjen
                    top = np.stack([X + sa * ww, Y - ca * ww], 1)
                    bot = np.stack([X - sa * ww, Y + ca * ww], 1)[::-1]
                    poly = np.concatenate([top, bot]) * SS * F
                    cv2.fillPoly(canvas, [poly.astype(np.int32)], 255, lineType=cv2.LINE_AA, shift=SHIFT)
        v += spacing


g = a.gamma
draw_family(a.angle, a.spacing, lambda d: np.clip(d, 0, 1) ** g * 1.05)
# krydsskravering i de mørke områder
draw_family(a.angle + 35, a.spacing * 1.15,
            lambda d: np.clip((d - a.cross) / (1 - a.cross), 0, 1) ** 0.9 * 0.75,
            bulge=a.bulge * 0.4, wave=a.wave * 0.5)
# endnu en meget mørk familie (dybe skygger, hår)
draw_family(a.angle - 40, a.spacing * 1.3,
            lambda d: np.clip((d - 0.78) / 0.22, 0, 1) * 0.6, bulge=0, wave=a.wave * 0.3)

out = cv2.resize(canvas, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0

# stipple: prikker i mellemtonerne (hud)
if a.stipple > 0:
    rng = np.random.default_rng(7)
    n = int(W * H / (a.spacing * a.spacing) * 0.9 * a.stipple)
    xs = rng.uniform(0, W, n)
    ys = rng.uniform(0, H, n)
    d = sample(D, xs, ys)
    keep = (d > 0.18) & (d < 0.6) & (rng.uniform(0, 1, n) < (d * 1.4))
    dots = np.zeros((H, W), np.uint8)
    for x, y, dd in zip(xs[keep], ys[keep], d[keep]):
        cv2.circle(dots, (int(x * F), int(y * F)), int(F * (0.5 + dd * 0.9)), 255, -1, cv2.LINE_AA, SHIFT)
    out = np.maximum(out, dots.astype(np.float32) / 255.0 * 0.85)

out *= np.clip(alpha * 1.5, 0, 1)
ink = np.array([int(a.ink.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], np.uint8)
rgba = np.zeros((H, W, 4), np.uint8)
rgba[..., :3] = ink
rgba[..., 3] = (np.clip(out, 0, 1) * 255).astype(np.uint8)
Image.fromarray(rgba).save(a.out)
print("ok", a.out, W, H)
