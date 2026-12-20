#!/usr/bin/env python3
"""Klip motivet fri fra baggrunden (person, telefon, seddel, logo …) så det kan lægges ind som et lag i foto-2.5D-collagen.
Og klip rapperen ud af musikvideoen, frame for frame (som i referencerne, hvor rapperen står klippet ud foran en mur).

Brug:
  python3 udklip.py billede.jpg ud.png [--model isnet-general-use] [--trim] [--max 1600] [--hvid]
  python3 udklip.py --video musikvideo.mp4 UD_MAPPE [--fra 12.0] [--til 17.0] [--fps 15] [--bredde 720] [--model u2net_human_seg]
Modeller (rembg, hentes første gang fra rembg's GitHub-udgivelser, ~170 MB):
  isnet-general-use  ting og logoer (standard for billeder)
  u2net_human_seg    personer (standard for --video)
  u2net              generel, lidt blødere kant
--trim    beskær til motivet (+ lidt luft)
--hvid    fjern en ren hvid/ensfarvet baggrund uden model (produktfotos på hvid bund, logoer)
--max N   skalér ned, så længste side højst er N px
Video: skriver UD_MAPPE/f0000.png … og UD_MAPPE/frames.json ({fps, n, w, h}). Lyden bruges ikke (vi bruger kun brugerens sang).
Kræver: pip install "rembg[cpu]" (onnxruntime) og ffmpeg.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageFilter
import numpy as np

def opt(a, k, d=None): return a[a.index(k) + 1] if k in a else d

_sess = {}
def session(model):
    from rembg import new_session
    if model not in _sess: _sess[model] = new_session(model)
    return _sess[model]

def rens_kant(im):
    """Fjern den lyse/mørke glorie langs kanten: træk alfa 1 px ind og blødgør den en anelse."""
    r, g, b, a = im.split()
    a = a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.7))
    return Image.merge('RGBA', (r, g, b, a))

def hvid_bund(im, tol=28):
    """Ensfarvet baggrund (hvid produktbund): flod-fyld fra kanterne, så hvide detaljer INDE i motivet bevares."""
    rgb = np.asarray(im.convert('RGB')).astype(np.int16); h, w, _ = rgb.shape
    ref = np.median(np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]]), axis=0)
    near = (np.abs(rgb - ref).max(axis=2) <= tol)
    seen = np.zeros((h, w), bool); stack = [(0, x) for x in range(w)] + [(h - 1, x) for x in range(w)] + [(y, 0) for y in range(h)] + [(y, w - 1) for y in range(h)]
    while stack:
        y, x = stack.pop()
        if seen[y, x] or not near[y, x]: continue
        seen[y, x] = True
        if y > 0: stack.append((y - 1, x))
        if y < h - 1: stack.append((y + 1, x))
        if x > 0: stack.append((y, x - 1))
        if x < w - 1: stack.append((y, x + 1))
    a = Image.fromarray(np.where(seen, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))
    out = im.convert('RGBA'); out.putalpha(a); return out

def trim(im, luft=.03):
    bb = im.split()[-1].point(lambda v: 255 if v > 12 else 0).getbbox()
    if not bb: return im
    p = int(max(im.size) * luft); x0, y0, x1, y1 = bb
    return im.crop((max(0, x0 - p), max(0, y0 - p), min(im.width, x1 + p), min(im.height, y1 + p)))

def klip(im, model, hvid=False):
    if hvid: return hvid_bund(im)
    from rembg import remove
    return rens_kant(remove(im.convert('RGB'), session=session(model)))

def main():
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'): print(__doc__); return
    if '--video' in a:
        src, out = opt(a, '--video'), [x for x in a if not x.startswith('--')][-1]
        fps, bredde = float(opt(a, '--fps', 15)), int(opt(a, '--bredde', 720)); model = opt(a, '--model', 'u2net_human_seg')
        os.makedirs(out, exist_ok=True); tmp = tempfile.mkdtemp()
        cmd = ['ffmpeg', '-v', 'error', '-y']
        if opt(a, '--fra'): cmd += ['-ss', opt(a, '--fra')]
        cmd += ['-i', src]
        if opt(a, '--til'): cmd += ['-t', str(float(opt(a, '--til')) - float(opt(a, '--fra', 0)))]
        cmd += ['-vf', f'fps={fps},scale={bredde}:-2', '-an', os.path.join(tmp, 'f%04d.png')]
        subprocess.run(cmd, check=True)
        fs = sorted(f for f in os.listdir(tmp) if f.endswith('.png'))
        for i, f in enumerate(fs):
            im = klip(Image.open(os.path.join(tmp, f)), model)
            im.save(os.path.join(out, f'f{i:04d}.png')); os.remove(os.path.join(tmp, f))
            if i % 10 == 0: print(f'{i + 1}/{len(fs)}', file=sys.stderr)
        w, h = Image.open(os.path.join(out, 'f0000.png')).size
        json.dump({'fps': fps, 'n': len(fs), 'w': w, 'h': h}, open(os.path.join(out, 'frames.json'), 'w'))
        print(f'{len(fs)} udklip i {out}'); return
    src, dst = [x for x in a if not x.startswith('--') and x not in (opt(a, '--model'), opt(a, '--max'))][:2]
    im = Image.open(src); mx = int(opt(a, '--max', 1600))
    if max(im.size) > mx: im.thumbnail((mx, mx), Image.LANCZOS)
    out = klip(im, opt(a, '--model', 'isnet-general-use'), '--hvid' in a)
    if '--trim' in a: out = trim(out)
    out.save(dst); print(dst, out.size)

if __name__ == '__main__':
    main()
