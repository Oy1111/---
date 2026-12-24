"""Faelles for de 12 ideer: overskrift, pile, figurer og tidsfunktioner. Alt tegnes i skia oven paa numpy-billeder (../look/look.py)."""
import os, sys, math, functools, numpy as np, cv2, skia
HER = os.path.dirname(os.path.abspath(__file__)) + '/'; T = HER + '../'
sys.path[:0] = [T + 'look', T + 'ting']
from look import *
import maerker
MAT = os.environ.get('MATERIALE', HER + 'materiale/')
def lille(c, s, y, f, st=60, x=W / 2, just='m', a=1., n='halvsmal', sp=.05): tekst(c, s, x, y, n, st, P(f, a), sp=sp, just=just)
def stor(c, s, y, f, st=360, x=W / 2, just='m', maks=960, n='smal', sp=0.):
    """et kaempe ord. Giver stoerrelsen, saa det naeste kan stilles efter"""
    st = pas(s, n, maks, st); tekst(c, s, x, y, n, st, P(f), sp=sp, just=just); return st
def spejl(p):
    M = skia.Matrix(); M.setScale(-1, 1); q = skia.Path(); p.transform(M, q); return q
def begge(p): q = skia.Path(p); q.addPath(spejl(p)); return q
def stiplet(c, p, f, b=9., mellem=(2, 24), a=1.):
    q = P(f, a, streg=b); q.setPathEffect(skia.DashPathEffect.Make(list(mellem), 0)); c.drawPath(p, q)
def pil(c, p, f, b=9., hoved=30., mellem=None, a=1.):
    """en sti med pilespids i enden"""
    stiplet(c, p, f, b, mellem, a) if mellem else c.drawPath(p, P(f, a, streg=b)); m = skia.PathMeasure(p, False); L = m.getLength(); (e, r) = m.getPosTan(L); v = math.degrees(math.atan2(r.y(), r.x()))
    c.save(); c.translate(e.x(), e.y()); c.rotate(v); c.drawPath(sti((-hoved, -hoved * .62), (hoved * .55, 0), (-hoved, hoved * .62)), P(f, a)); c.restore()
def led(c, L, b, f, a=1.):
    """en knaekket lem: punkter bundet sammen med en tyk, rund streg"""
    p = skia.Path(); p.moveTo(*L[0]); [p.lineTo(*q) for q in L[1:]]; c.drawPath(p, P(f, a, streg=b))
def klipom(c, p): c.clipPath(p, skia.ClipOp.kIntersect, True)
def gem(a, f): cv2.imwrite(f, np.clip(a[..., ::-1] * 255 + .5, 0, 255).astype(np.uint8))
