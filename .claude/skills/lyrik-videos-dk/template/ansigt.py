#!/usr/bin/env python3
"""Find ansigt og øjne i et foto af rapperen, og klip ham ud, så maske, mund-label og fart-streger sidder rigtigt.

Brug:  python3 -I ansigt.py FOTO.jpg UD.json [--udklip UD.png] [--bredde 1000]
UD.json: {"w","h","face":[x,y,w,h],"eyes":[[x,y],[x,y]],"mouth":[x,y],"chin":y,"top":y}  (i pixels på det gemte billede)
--udklip: personen uden baggrund som PNG med alfa (rembg hvis installeret, ellers OpenCV GrabCut ud fra ansigtet).
--bredde: skalér billedet til denne bredde først (UD.json og UD.png følger den skalering).
--model: rembg-model (u2net_human_seg til mennesker = standard, u2net til ting/statuer).
Kræver OpenCV 4 (pip install "opencv-python-headless<5"; version 5 har ikke Haar-kaskaderne). rembg er valgfri (pip install "rembg[cpu]").
"""
import json, sys
import numpy as np
import cv2

def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(1)
    src, out = a[0], a[1]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    img = cv2.imread(src, cv2.IMREAD_COLOR)
    if img is None: print('kan ikke læse', src); sys.exit(1)
    bw = opt('--bredde')
    if bw:
        s = int(bw) / img.shape[1]; img = cv2.resize(img, (int(bw), int(img.shape[0] * s)), interpolation=cv2.INTER_AREA)
    H, W = img.shape[:2]
    g = cv2.equalizeHist(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
    casc = lambda n: cv2.CascadeClassifier(cv2.data.haarcascades + n)
    faces = casc('haarcascade_frontalface_default.xml').detectMultiScale(g, 1.08, 6, minSize=(W // 10, W // 10))
    if len(faces) == 0: faces = casc('haarcascade_frontalface_alt2.xml').detectMultiScale(g, 1.05, 4, minSize=(W // 12, W // 12))
    if len(faces) == 0: print('fandt intet ansigt: angiv ansigtet i hånden i scenens config'); sys.exit(2)
    x, y, w, h = [int(v) for v in max(faces, key=lambda f: f[2] * f[3])]
    roi = g[y:y + int(h * .6), x:x + w]
    eyes = casc('haarcascade_eye.xml').detectMultiScale(roi, 1.05, 5, minSize=(w // 8, w // 8))
    eyes = sorted([(x + ex + ew // 2, y + ey + eh // 2) for ex, ey, ew, eh in eyes], key=lambda e: e[0])
    if len(eyes) >= 2: eyes = [eyes[0], eyes[-1]]
    else: eyes = [(x + int(w * .32), y + int(h * .42)), (x + int(w * .68), y + int(h * .42))]
    info = {'w': W, 'h': H, 'face': [x, y, w, h], 'eyes': [list(map(int, e)) for e in eyes],
            'mouth': [x + w // 2, y + int(h * .8)], 'chin': y + int(h * 1.08), 'top': max(0, y - int(h * .32))}
    json.dump(info, open(out, 'w')); print(json.dumps(info))
    cutp = opt('--udklip')
    if cutp:
        alpha = None
        try:
            from rembg import remove, new_session
            rgba = remove(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), session=new_session(opt('--model', 'u2net_human_seg')))
            alpha = np.array(rgba)[:, :, 3]
        except Exception as e:
            print('rembg ikke tilgængelig, bruger GrabCut:', e)
        if alpha is None:
            m = np.zeros((H, W), np.uint8); bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
            rx0, rx1 = max(0, x - int(w * 1.3)), min(W - 1, x + w + int(w * 1.3)); ry0 = max(0, y - int(h * .45))
            cv2.grabCut(img, m, (rx0, ry0, rx1 - rx0, H - ry0 - 1), bg, fg, 6, cv2.GC_INIT_WITH_RECT)
            alpha = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
            alpha = cv2.GaussianBlur(cv2.morphologyEx(alpha, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), (3, 3), 0)
        rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); rgba[:, :, 3] = alpha
        cv2.imwrite(cutp, rgba); print('udklip:', cutp)

if __name__ == '__main__':
    main()
