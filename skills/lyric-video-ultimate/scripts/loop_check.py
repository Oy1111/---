#!/usr/bin/env python3
"""Loop-tjek for en canvas-side (kontrakt: renderAt(t), TOTAL, window.ready).

Renderer frame 0 og frame TOTAL - 1/FPS, og laver et billede med begge frames + en forskels-maske.
Kun tekst, note og outro må afvige. Alt andet (verden, figurer, kridt/maling, lys) skal være ens,
ellers hopper billedet, når TikTok starter forfra.

brug:  python3 loop_check.py side.html [--fps 30] [--total 55.08] [--out loop_check.jpg] [--thr 40]
TOTAL findes selv i side-mappens .js-filer (const TOTAL = ...), hvis --total ikke gives.
Udskriver forskellen i 8 vandrette bånd × venstre/højre halvdel (gennemsnitlig |diff| pr. pixel).
Typisk: tekst-båndene øverst og outro-båndene nederst er høje; midten skal være lav (< ~6).
Et højt bånd i midten = en tidsafhængig ting (en station, en krone, en titel), der kan ses fra loop-billedet.
"""
import argparse, glob, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('page')
ap.add_argument('--fps', type=float, default=30)
ap.add_argument('--total', type=float)
ap.add_argument('--out', default='loop_check.jpg')
ap.add_argument('--thr', type=int, default=40)
ap.add_argument('--render', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'render.mjs'))
a = ap.parse_args()

total = a.total
if total is None:
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(a.page)), '*.js')):
        m = re.search(r'\bTOTAL\s*=\s*([0-9.]+)', open(f, encoding='utf-8', errors='ignore').read())
        if m: total = float(m.group(1)); break
if total is None: sys.exit('fandt ikke TOTAL – giv --total')

tmp = tempfile.mkdtemp(prefix='loopchk_')
t1 = total - 1 / a.fps
r = subprocess.run(['node', a.render, 'stills', a.page, tmp, '0', f'{t1:.4f}'], capture_output=True, text=True)
fs = sorted(glob.glob(tmp + '/*.jpg'))
if len(fs) != 2: sys.exit('render fejlede:\n' + r.stdout + r.stderr)
A, B = (np.asarray(Image.open(f).convert('RGB')).astype(int) for f in fs)
d = np.abs(A - B).mean(axis=2)
H, W = d.shape
print(f'TOTAL {total:.4f} · frame 0 vs {t1:.4f} · gennemsnitlig diff {d.mean():.2f}')
bh = H // 8
for i in range(8):
    l, rr_ = d[i * bh:(i + 1) * bh, :W // 2].mean(), d[i * bh:(i + 1) * bh, W // 2:].mean()
    flag = '  <-- tjek' if 2 <= i <= 5 and max(l, rr_) > 6 else ''
    print(f'  y {i * bh:4d}-{(i + 1) * bh:4d}: venstre {l:5.2f}  højre {rr_:5.2f}{flag}')
mask = Image.fromarray(((d > a.thr) * 255).astype(np.uint8)).convert('RGB')
w2, h2 = W // 2, H // 2
S = Image.new('RGB', (w2 * 3, h2))
for k, im in enumerate([Image.fromarray(A.astype(np.uint8)), Image.fromarray(B.astype(np.uint8)), mask]): S.paste(im.resize((w2, h2)), (k * w2, 0))
S.save(a.out, quality=88)
print('skrev', a.out, '(første frame | sidste frame | forskel > thr)')
