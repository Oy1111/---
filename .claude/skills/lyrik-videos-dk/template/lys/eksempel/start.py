#!/usr/bin/env python3
"""BEGYND HER: et foto på rigtig asfalt under en varm lampe, med skygge, korn og ren skrift. Ét billede på et par sekunder.
  python3 template/lys/hent.py mappe tex:asphalt_02:4k                      # materialet (Poly Haven, CC0), kun første gang
  LYS_ROD=mappe python3 template/lys/eksempel/start.py foto.jpg ud.png
"""
import sys; from sti import *; from lys import *
F = sys.argv[1]; UD_ = sys.argv[2]; t = 1.2
M = Mat('asphalt_02', 1.6)                                                                    # farve, normaler, ruhed og højde
L = flade(M, [Lampe(250, 500, 800, (1, .78, .5), 1.2, 1300), Lampe(1000, 1800, 1500, (.35, .55, 1), .42)])     # en varm lampe og et svagt koldt lys fra den anden side
f = cv2.imread(F)[..., ::-1]; h, w = f.shape[:2]; n = min(h, w); f = f[(h - n) // 2:(h + n) // 2, (w - n) // 2:(w + n) // 2]     # kvadratisk udsnit fra midten
B = np.zeros((H, W, 3), f32); a = np.zeros((H, W), f32); B[900:1540, 220:860] = lin(cv2.resize(f, (640, 640), interpolation=cv2.INTER_AREA)) * .8; a[900:1540, 220:860] = 1
L *= (skygge_af(a, 5, 8, 5, .5) * skygge_af(a, 26, 40, 30, .7))[..., None]                    # to skygger: en smal helt tæt på og en bred og blød. Tallet er lyset, der er tilbage, så der ganges
L = laeg(L, B, a)
I = fremkald(L, t, eks=1.1, vig=.8, tone=((.0, .01, .03), (.02, .0, -.02)))                   # kameraet: filmkurve, glød, korn, mørke kanter og farvetone (skygger, lyse steder)
I = skrift(I, stak(196, dict(ord=[('DET', .2), ('ER', .4)], st=112, til=2.), dict(ord=[('MIG', .6)], st=330, til=2., ind='slag', venter=0)), t)
gem(vandmaerke(maerkat(I, 'POV: hele Danmark ser med', t, y=1640)), UD_); print(UD_)
