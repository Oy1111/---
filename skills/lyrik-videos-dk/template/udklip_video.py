#!/usr/bin/env python3
"""Klip personerne ud af et stykke musikvideo (N32: rapperen og crewet bag muren), frame for frame.

Brug:  python3 -I udklip_video.py KLIP.mp4 UD_MAPPE [--fra 42.0] [--til 46.5] [--fps 15] [--bredde 720]
Skriver UD_MAPPE/f_0001.png ... (RGBA, baggrund fjernet) og UD_MAPPE/info.json {"n","fps","w","h"}.
Indlæs i canvas som billedsekvens, tegn dem med sticker() (hvid kant) bag WALL. fps 15 = stop-motion på 2'ere.

Hvor kommer klippet fra?
 - Bedst: brugeren sender selve musikvideoen eller et udsnit (som referencens skaber gjorde).
 - Brugeren giver et link: hent kun udsnittet, hvis brugeren beder om det og selv står inde for brugen, fx
   yt-dlp --download-sections "*0:42-0:47" -f "bv*[height<=1080]+ba/b" -o klip.mp4 LINK
Kræver ffmpeg, OpenCV 4 (pip install "opencv-python-headless<5") og rembg (pip install "rembg[cpu]"); modellen hentes første gang.
"""
import json, os, subprocess, sys, tempfile
import numpy as np
import cv2

def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(1)
    src, out = a[0], a[1]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    fps, bw = float(opt('--fps', 15)), int(opt('--bredde', 720))
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix='udklip_')
    cmd = ['ffmpeg', '-loglevel', 'error', '-y']
    if opt('--fra'): cmd += ['-ss', opt('--fra')]
    if opt('--til'): cmd += ['-to', opt('--til')] if not opt('--fra') else ['-t', str(float(opt('--til')) - float(opt('--fra')))]
    cmd += ['-i', src, '-vf', f'fps={fps},scale={bw}:-2', os.path.join(tmp, 'r_%04d.png')]
    subprocess.run(cmd, check=True)
    from rembg import remove, new_session
    ses = new_session('u2net_human_seg')
    fr = sorted(f for f in os.listdir(tmp) if f.endswith('.png'))
    for i, f in enumerate(fr, 1):
        img = cv2.imread(os.path.join(tmp, f), cv2.IMREAD_COLOR)
        rgba = np.array(remove(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), session=ses))
        cv2.imwrite(os.path.join(out, f'f_{i:04d}.png'), cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA))
        os.remove(os.path.join(tmp, f))
        print(f'{i}/{len(fr)}', end='\r')
    h, w = img.shape[:2]
    json.dump({'n': len(fr), 'fps': fps, 'w': w, 'h': h}, open(os.path.join(out, 'info.json'), 'w'))
    os.rmdir(tmp); print(f'\n{len(fr)} frames i {out}')

if __name__ == '__main__':
    main()
