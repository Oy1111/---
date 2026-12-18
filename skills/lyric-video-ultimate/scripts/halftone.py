#!/usr/bin/env python3
"""Tonebillede -> halvtone-prikker (litho/avistryk) på gennemsigtig baggrund + creme-silhuet.

brug: python3 -I halftone.py TONE.png UD.png [--mask MASKE.png] [--cell 11] [--angle 45] [--ink "#1c2550"]
                              [--paper "#f4e7c5"] [--size 1400] [--gamma 1.0]
- TONE: gråtone eller RGBA (fx tonebilledet fra engrave.py --tone / character.py). Mørk = store prikker.
- Skriver UD.png (prikker i blæk-farven, alfa = prik) og UD_paper.png (papirfarve med maskens alfa),
  som lægges UNDER prikkerne, så baggrunden ikke skinner igennem ansigtet (fælde fra blik-motoren).
"""
import argparse, math
from PIL import Image, ImageDraw, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument('tone'); ap.add_argument('out')
ap.add_argument('--mask'); ap.add_argument('--cell', type=float, default=11); ap.add_argument('--angle', type=float, default=45)
ap.add_argument('--ink', default='#1c2550'); ap.add_argument('--paper', default='#f4e7c5')
ap.add_argument('--size', type=int, default=0); ap.add_argument('--gamma', type=float, default=1.0)
a = ap.parse_args()
hexrgb = lambda h: tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
src = Image.open(a.tone)
if a.size: src = src.resize((a.size, a.size * src.height // src.width), Image.LANCZOS)
W, H = src.size
alpha = src.getchannel('A') if src.mode in ('RGBA', 'LA') else Image.new('L', (W, H), 255)
if a.mask: alpha = Image.open(a.mask).convert('L').resize((W, H), Image.LANCZOS)
g = src.convert('L').filter(ImageFilter.GaussianBlur(a.cell * .35))
gp, ap_ = g.load(), alpha.load()
SS = 3; dots = Image.new('L', (W * SS, H * SS), 0); d = ImageDraw.Draw(dots)
ca, sa = math.cos(math.radians(a.angle)), math.sin(math.radians(a.angle)); R = math.hypot(W, H)
n = int(R / a.cell) + 2
for i in range(-n, n + 1):
    for j in range(-n, n + 1):
        u, v = i * a.cell, j * a.cell
        x, y = W / 2 + u * ca - v * sa, H / 2 + u * sa + v * ca
        if not (0 <= x < W and 0 <= y < H): continue
        m = ap_[int(x), int(y)] / 255
        if m < .05: continue
        dark = (1 - gp[int(x), int(y)] / 255) ** a.gamma
        r = a.cell * math.sqrt(dark * m / math.pi) * 1.08
        if r < .35: continue
        d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=255)
dots = dots.resize((W, H), Image.LANCZOS)
ink = Image.new('RGBA', (W, H), hexrgb(a.ink) + (0,)); ink.putalpha(dots); ink.save(a.out)
paper = Image.new('RGBA', (W, H), hexrgb(a.paper) + (0,)); paper.putalpha(alpha); paper.save(a.out.rsplit('.', 1)[0] + '_paper.png')
print('skrev', a.out, 'og', a.out.rsplit('.', 1)[0] + '_paper.png', f'({W}x{H}, celle {a.cell}, {a.angle}°)')
