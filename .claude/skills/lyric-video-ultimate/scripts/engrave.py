"""Foto -> pengeseddel-gravering (intaglio-linjer) som PNG med gennemsigtig baggrund.
Brug: python engrave.py udklip.png ud.png [--crop x,y,w,h (0-1)] [--width 900] [--spacing 7] [--ink #1f3d30]
       [--contrast 1.4] [--gamma .9] [--hatch .42] [--bow 0.00045] [--wave 5]
Linjefamilie A: vandrette bølgelinjer, der bøjer rundt om ansigtet (som portrætter på sedler); tykkelsen
følger mørket. Familie B: krydsskravering i skyggerne. Familie C: fine prikker i mellemtoner.
Alpha = blæk-dækning × udklippets maske (så det kan lægges på papir i canvas).
"""
import argparse, numpy as np
from PIL import Image, ImageFilter, ImageOps
ap = argparse.ArgumentParser(); ap.add_argument('inp'); ap.add_argument('out')
ap.add_argument('--crop', default='0,0,1,1'); ap.add_argument('--width', type=int, default=900)
ap.add_argument('--spacing', type=float, default=7); ap.add_argument('--ink', default='#1f3d30')
ap.add_argument('--contrast', type=float, default=1.4); ap.add_argument('--gamma', type=float, default=.9)
ap.add_argument('--hatch', type=float, default=.42); ap.add_argument('--bow', type=float, default=.00045); ap.add_argument('--wave', type=float, default=5)
ap.add_argument('--clahe', type=float, default=3.0); ap.add_argument('--tmin', type=float, default=.07); ap.add_argument('--tmax', type=float, default=.78)
ap.add_argument('--tone', default=None, help='gem også tonebilledet (gråtoner) her')
a = ap.parse_args()
im = Image.open(a.inp).convert('RGBA'); W0, H0 = im.size
cx, cy, cw, ch = [float(v) for v in a.crop.split(',')]
im = im.crop((int(cx * W0), int(cy * H0), int((cx + cw) * W0), int((cy + ch) * H0)))
h = int(im.height * a.width / im.width); im = im.resize((a.width, h), Image.LANCZOS)
mask = np.asarray(im.split()[3], dtype=np.float32) / 255
import cv2
g0 = np.asarray(im.convert('L'))
g0 = cv2.createCLAHE(clipLimit=a.clahe, tileGridSize=(8, 8)).apply(g0)  # lokal kontrast: ansigter i skygge kommer frem
g = Image.fromarray(g0).filter(ImageFilter.GaussianBlur(1.2))
g = ImageOps.autocontrast(g, cutoff=1)
L = np.asarray(g, dtype=np.float32) / 255
L = np.clip((L - .5) * a.contrast + .5, 0, 1) ** a.gamma
L = L * mask + (1 - mask)  # baggrund = papir
if a.tone: Image.fromarray((L * 255).astype(np.uint8)).save(a.tone)
H, W = L.shape; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
mx, my = W * .5, H * .42
# A: bølgelinjer der buer rundt om formen (bue nedad i midten + bølge)
u = yy + a.wave * np.sin(xx / 37.0) + a.bow * (xx - mx) ** 2 * (1 + .4 * np.cos((yy - my) / H * 3))
s = np.abs((u / a.spacing) % 1 - .5) * 2           # 0 midt på linjen, 1 mellem linjerne
t = a.tmin + (a.tmax - a.tmin) * np.clip(1 - L, 0, 1)  # linjetykkelse (andel af afstanden): tynd i lys, aldrig helt sort
aa = 1.2 / a.spacing
A = np.clip((t - (1 - s) + aa) / (2 * aa), 0, 1)    # dækning (antialias)
A = np.clip(((t) - (1 - s)) / aa + .5, 0, 1)
A = A * np.clip((1 - L) * 8, 0, 1)                   # helt hvide højlys = intet blæk
# B: krydsskravering i skyggerne (45°), C: prikker i mellemtoner
ang = np.deg2rad(38); v = (xx * np.cos(ang) + yy * np.sin(ang))
s2 = np.abs((v / (a.spacing * 1.15)) % 1 - .5) * 2
t2 = np.clip((a.hatch - L) / a.hatch * .8, 0, .8)
B = np.clip((t2 - (1 - s2)) / aa + .5, 0, 1) * (t2 > .02)
cov = np.clip(np.maximum(A, B), 0, 1)
alpha = cov * np.clip(mask * 1.5, 0, 1)
ink = tuple(int(a.ink[i:i + 2], 16) for i in (1, 3, 5))
out = np.zeros((H, W, 4), np.uint8); out[..., 0], out[..., 1], out[..., 2] = ink; out[..., 3] = (alpha * 255).astype(np.uint8)
Image.fromarray(out).save(a.out); print(a.out, W, H)
