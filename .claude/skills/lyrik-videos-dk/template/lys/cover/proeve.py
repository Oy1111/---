#!/usr/bin/env python3
"""Prøvebillede: "UDSIGT" skrevet i kølvandet på coverets eget hav, med coverets båd som I. LYS_ROD=mappe python3 proeve.py ud.png   (mappen har bund.jpg, baad.png og ski3.png fra cover.py)"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
from lys import *; from lys import _tf, _rgba; import cover
R = os.environ.get('LYS_ROD', '.'); t = 1.2
hent = lambda n: (lambda q: (lin(q[..., 2::-1]), q[..., 3].astype(f32) / 255))(cv2.imread(f'{R}/{n}.png', -1))
def paa(L, C, a, x, y, hoej, v=0., sk=(26, 34, 18, .5)):
    """en ting på bunden med midten i (x, y), drejet v grader, med en blød skygge under"""
    s = hoej / C.shape[0]; M = cv2.getRotationMatrix2D((C.shape[1] / 2, C.shape[0] / 2), v, s); M[0, 2] += x - C.shape[1] / 2; M[1, 2] += y - C.shape[0] / 2; w = lambda q: cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); A = np.clip(w(a), 0, 1); return laeg(L * skygge_af(A, *sk)[..., None], np.clip(w(C), 0, 4), A)
B = cv2.imread(f'{R}/bund.jpg'); L = lin(B[100:100 + H, 100:100 + W, ::-1]) * .92
# ordet: en smal, kraftig skrift som maske. Pladsen til I er tom, for den er båden
S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); f = skia.Font(_tf('barlow-condensed-800'), 540); f.setScaleX(.60); P = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); b = {q: f.measureText(q) for q in 'UDSGT'}; luft = 14; plads = 172; tot = sum(b.values()) + plads + luft * 5; x = (W - tot) / 2
for q in 'UDSIGT':
    if q == 'I': xb = x + plads / 2; x += plads + luft
    else: c.drawString(q, x, 1035, f, P); x += b[q] + luft
C, a = cover.skrevet(_rgba(S)[..., 3], farve=(.93, .97, .97)); L = laeg(L, C, a)
# jetskien med to striber skum efter sig, samme materiale
v = np.zeros((H, W), f32); cv2.line(v, (842, 1590), (1100, 1990), 1, 46, cv2.LINE_AA); cv2.line(v, (872, 1560), (1130, 1780), .9, 30, cv2.LINE_AA); C, a = cover.skrevet(v, farve=(.93, .97, .97), frø=9, ru=16); L = laeg(L, C, a)
L = paa(L, *hent('baad'), xb, 846, 520); L = paa(L, *hent('ski3'), 838, 1545, 250, 14, (10, 14, 8, .45))
I = fremkald(L, t, eks=1.0, gloed=.10, korn=.022, vig=.62); I = skrift(I, stak(330, dict(ord=[('FOR', .1), ('DEN', .3), ('HER', .5)], st=92, til=3.)), t); gem(vandmaerke(I), sys.argv[1])
