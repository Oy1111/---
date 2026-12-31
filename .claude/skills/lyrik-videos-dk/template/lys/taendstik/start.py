"""En lille film på 4 sekunder, der looper: to tændstikker læner sig ind, og på "varm" får den ene ild af den anden.
    LYS_ROD=mappe python3 start.py prove.jpg        seks billeder
    LYS_ROD=mappe python3 start.py video ud.mp4     hele filmen (120 billeder, ca. 1 minut)
Kopiér den, og byg videre."""
import sys, subprocess
from ild import *
SEK = 4.; LIN = stak(196, dict(ord=[('VI', .3), ('ER', .5)], st=112, til=3.6), dict(ord=[('VARME', 1.5)], st=300, til=3.6, ind='slag', f={'VARME': (1., .56, .17)}), luft=24)
def billede(t):
    t = float(t) % SEK; k = blod(d_(t, .6, 1.45)) * (1 - blod(d_(t, 3.3, 4.))); a = t - 1.5; taendt = kl(a / .15) * (1 - d_(t, 3.3, 3.6)) if a > 0 else 0; b = 56
    A = lige(330, 1580, -2 + 9 * k + 1.5 * math.sin(math.pi * t), 640, 6 * k); B = lige(750, 1580, 2 - 9 * k - 1.5 * math.sin(math.pi * t), 640, -6 * k); hA, hB = A[-1], B[-1]
    ly = [lampe(hA[0], hA[1] - 90, 80, styrke=1.35 * flak(t), fald=330)] + ([lampe(hB[0], hB[1] - 90, 80, styrke=1.35 * taendt * flak(t, 4), fald=330)] if taendt > 0 else [])
    S = Scene(); L = S.rum(t, ly, skygger=[(330, b, 600), (750, b, 600)]); stik(L, A, b, ly, hoved=ROED, seed=1); stik(L, B, b, ly, hoved=BLAA, seed=2, phi=.6)
    flamme(L, hA[0], hA[1] - 12, 210, t, 1); skaer(L, hA[0], hA[1] - 100, 200, .2)
    if a > 0: blus(L, hB[0], hB[1], 150, a, 3); gnister(L, hB[0], hB[1], a, 60, 900, 3, 500, .7)
    if taendt > 0: flamme(L, hB[0], hB[1] - 12, 210 * taendt, t, 2); skaer(L, hB[0], hB[1] - 100, 200, .2 * taendt)
    I = fremkald(S.genskin(L), t, eks=1.15, vig=.8, korn=.030); I = skrift(I, LIN, t); vandmaerke(I); return (np.clip(I, 0, 1) * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1] == 'video':
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-crf', '18', '-pix_fmt', 'yuv420p', sys.argv[2]], stdin=subprocess.PIPE)
        for i in range(int(SEK * FPS)): p.stdin.write(billede(i / FPS).tobytes())
        p.stdin.close(); p.wait()
    else: cv2.imwrite(sys.argv[1], np.hstack([cv2.resize(billede(t)[..., ::-1], (360, 640), interpolation=cv2.INTER_AREA) for t in (.2, 1.1, 1.55, 1.9, 2.8, 3.7)]))
