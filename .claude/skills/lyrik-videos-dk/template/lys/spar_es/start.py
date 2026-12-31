"""prøv motoren uden fotos: python3 start.py ud.jpg   (kræver w/hvid.png, sort.png, hoved.png, hoved.txt og spar.png fra bandolero/pynt1.py)"""
import sys
from es import *
def a(t): m = Mask().plan(540).x(HOVED, 540, 1130, 640).tal(); return verden(m, t), m, Mask().plan(540).tal(), [("SORT PÅ", 130), ("*HVIDT", 330)], 'A', 'spar'
def b(t): m = Mask().plan(540, 58, 1120).x(SPAR, 540, 1230, 900).tal(); return verden(m, t), m, Mask().plan(540, 58, 1120).tal(), [("STREGEN", 130), ("*DREJER", 300)], 'K', 'spar'
def c(t): m = Mask().plan(540).tal(); I, al = skive(900, guld, 20); J, _ = skive(900, platin, 20); I = I.copy(); I[:, 450:] = J[:, 450:]; return ind(verden(m, t), I, al, 540, 1240, t=t), m, m, [("GULD OG", 130), ("*PLATIN", 310)], 'Q', 'hjerte'
def d(t):
    M = Mask().plan(540)
    for i in range(-3, 4): M.x(HOVED, 540 + i * 190, 1230 + abs(i) * 34, 640 * (1 - .09 * abs(i)))
    m = M.tal(); return verden(m, t), m, Mask().plan(540).tal(), [("FLERE OG", 130), ("*FLERE", 330)], 'J', 'spar'
if __name__ == '__main__':
    A = []
    for f in (a, b, c, d): L, m, mt, rk, r, k = f(1.); L = hjoerner(L, mt, 1., r, k); L = skriv(L, blok(rk, [0] * sum(len(q[0].split()) for q in rk), 9, y=352), mt, 1.); I = faerdig(L, 1.); vandmaerke(I); A.append(cv2.resize((np.clip(I, 0, 1)[..., ::-1] * 255).astype(np.uint8), (540, 960), interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1] if len(sys.argv) > 1 else 'prove.jpg', np.hstack(A)); print('ok')
