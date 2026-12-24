"""haandstillinger og figurer med to haender. En figur er en liste af (arm, stilling, x, y, laengde, rx, ry, rz, spejl)"""
from haand import *
import functools
@functools.lru_cache(8)
def arm(hvem,side='R'): return Arm(hvem,side,1)
def p(i=(0,0,3,2),m=None,r=None,l=None,t=(45,10,0,5,5),led=(0,0)):
    m=m or i;r=r or m;l=l or r;return dict(Index=i,Middle=m,Ring=r,Pinky=l,Thumb=t,led=led)
KN=(0,88,95,60)
def bland(a,b,k): return {f:tuple(np.array(a[f],float)*(1-k)+np.array(b[f],float)*k) for f in a}
def ved(a,**kw): q=dict(a);q.update(kw);return q
AABEN=p((9,0,4,3),(0,0,4,3),(-8,0,4,3),(-18,0,4,3),(50,8,0,5,5))
SLAP=p((5,14,16,9),(0,18,18,10),(-5,22,20,11),(-12,24,22,12),(40,16,0,12,12))
FLAD=p((0,0,2,2),(0,0,2,2),(0,0,2,2),(-1,0,2,2),(20,5,0,0,0))
NAEVE=p(KN,t=(28,48,40,42,50))
PEG=p((0,0,4,3),KN,t=(24,48,40,42,50))
TOMMEL=p(KN,t=(80,0,0,-6,-14))
RINGF=p(KN,KN,(0,2,5,4),KN,(24,50,40,44,52))
LANGF=p(KN,(0,0,4,3),KN,KN,(24,50,40,44,52))
LILLE=p(KN,KN,KN,(-4,0,14,12),(24,48,40,42,50))
def tale(k): # k=0 lukket, 1 aaben mund
    a=30-38*k;return p((2,a+22,24,14),(0,a+22,24,14),(-1,a+22,24,14),(-2,a+22,24,14),(12,58+22*k,0,-4,4))
def ben(a): return p((0,a,4 if a>0 else 14,4),(0,-a,14 if a>0 else 4,4),KN,KN,(20,60,30,50,50))
def hent(k): return p((0,6+66*k,8+78*k,6+44*k),(0,4+68*k,8+80*k,6+44*k),(0,4+70*k,8+82*k,6+44*k),(-2,2+72*k,8+84*k,6+44*k),(50,18,0,8,10))
KNIB=p((0,52,42,16),(-1,60,44,18),(-2,66,48,20),(-3,72,52,22),(20,62,0,4,14))
BLYANT=p((0,56,40,14),(0,70,66,30),(-1,84,84,50),(-2,88,90,55),(16,60,0,10,26))
def tegn(L,w,h,ss=2,kun_haand=False,sk=1.):
    """alle haender i ét omrids: (maske, tykkelse)"""
    A=np.zeros((h,w),f32)
    for a,s,x,y,st,rx,ry,rz,sp in L:
        P=a.stil(s)
        if kun_haand: P=P.copy();P[:,1]=np.maximum(P[:,1],-.16)
        m,_,_=omrids(paa(P,x*sk,y*sk,st*sk,rx,ry,rz,sp),a.T,w,h,ss);A=1-(1-A)*(1-m)
    return A
han=lambda s,x,y,st,rx=0,ry=0,rz=0,sp=False:(arm('ham'),s,x,y,st,rx,ry,rz,sp)
hun=lambda s,x,y,st,rx=0,ry=0,rz=0,sp=False:(arm('hun'),s,x,y,st*.93,rx,ry,rz,sp)
