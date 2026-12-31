"""python3 start.py ud.jpg      kikkerten udenfor med to forskellige verdener i øjnene. Byt billederne i A og B, og så har du en ny scene.
Kræver kun fotoet af kikkerten: hent Pexels 14749287 (2600 px bred), og kør python3 forbered_kikkert.py foto.jpg $LYS_ROD/u/lag først."""
import sys, cv2, numpy as np
from kikkert import *
from lys import fremkald, skrift, stak, vandmaerke
t = 1.2; X, Y = gitter()
A = linse(np.repeat(np.repeat((.05 + .30 * np.clip((Y - 700) / 900, 0, 1))[..., None], 3, 2) * f32((1., .72, .5)), 1, 0), t)          # øje 1: en varm himmel
B = linse(np.repeat((.05 + .25 * np.clip(1 - np.abs(Y - 1000) / 700, 0, 1))[..., None], 3, 2) * f32((.9, .97, 1.05)), t)                # øje 2: grå dis
x, y, s = 520, 1080, .66; L = bag(1000, 1100, s); L = kikkert(L, x, y, s, rot=-3, drej=.3, oejne=((A, .9, 0.), (B, .9, .35)))
I = np.ascontiguousarray(fremkald(np.ascontiguousarray(L).astype(f32), t, eks=1.02, gloed=.10, korn=.036, vig=.35, sort=.012).astype(f32))
I = skrift(I, stak(235, dict(ord=[('VI', .1), ('DRØMMER', .2)], st=112, til=9), dict(ord=[('VÆK', .4)], st=300, til=9, ind='slag')), t); I = vandmaerke(I)
cv2.imwrite(sys.argv[1], (np.clip(I, 0, 1) * 255).astype(np.uint8)[..., ::-1])
