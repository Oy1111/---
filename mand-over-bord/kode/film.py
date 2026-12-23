"""Rammen: scener paa tidslinjen, overgange lagt hen over klippene, note, vandmaerke og faerdiggoerelse."""
from overgang import *
import importlib
SCENER=[]                                                                       # (start, funktion, overgang ind, varighed, tilvalg)
def scene(start,ind=None,d=.26,**kw):
    def f(g): SCENER.append((start,g,ind,d,kw)); return g
    return f
def hent():
    for m in ('scA','scB','scC','scD'):
        if os.path.exists(os.path.join(HER,m+'.py')): importlib.import_module(m)
    SCENER.sort(key=lambda q:q[0]); return SCENER
def indeks(t):
    i=len(SCENER)-1
    for j,q in enumerate(SCENER):
        if q[0]<=t: i=j
    return i
EKS={}
def raa(t):
    """billedet i lineaert lys til tiden t (0 <= t < TOT), med overgang"""
    n=len(SCENER); i=indeks(t)
    for j,sh in ((i,0),((i+1)%n,0)):
        s,g,ind,d,kw=SCENER[j]
        if ind is None: continue
        s_=s+(TOT if (j==0 and i==n-1 and t>TOT/2) else 0); m=kw.get('m',.5)                                  # m = hvor i overgangen klippet ligger
        if s_-d*m<=t<s_+d*(1-m) and (n>1):
            p=(t-(s_-d*m))/d; k={a:b for a,b in kw.items() if a!='m'}; a=SCENER[j-1][1]; tb=t-TOT if (j==0 and t>TOT/2) else t; ta=t+TOT if (j==0 and t<TOT/2) else t; k={a_:(b_(t) if callable(b_) else b_) for a_,b_ in k.items()}; return ind(a(ta),g(tb),p,t=tb,**k)
    if SCENER[0][2] is not None and t<SCENER[0][3]*(1-SCENER[0][4].get('m',.5)):
        s,g,ind,d,kw=SCENER[0]; m=kw.get('m',.5); p=(t+d*m)/d; k={a:b for a,b in kw.items() if a!='m'}; return ind(SCENER[-1][1](t+TOT),g(t),p,t=t,**k)
    return SCENER[i][1](t)
@mem(1)
def _maerke():
    a=lav(W,120,lambda c:(skriv(c,'RAPFRADK',540,78,'inter-900',40,pn((0,0,0),.30,3.5),0,12.),skriv(c,'RAPFRADK',540,78,'inter-900',40,pn((1,1,1),.95),0,12.)),SK); return a[...,:3],a[...,3:]*.27
NOTE='POV: klokken er 3, og bordet sejler'
@mem(1)
def _note():
    s=43; b=bred(NOTE,'inter-600',s); w=b+66
    def f(c): c.drawRoundRect(skia.Rect.MakeXYWH(W/2-w/2,8,w,88),24,24,pn((.03,.03,.035),.96)); skriv(c,NOTE,W/2,67,'inter-600',s,pn((1,1,1)),0)
    a=lav(W,104,f,SK); return a[...,:3],a[...,3:]
def _paa(out,q,y,al=1.,sk=1.):
    c,a=q; y=int(round(y*SK)); h=c.shape[0]
    if sk!=1: M=np.float32([[sk,0,BW/2*(1-sk)],[0,sk,h/2*(1-sk)]]); c=cv2.warpAffine(c,M,(c.shape[1],h),borderMode=cv2.BORDER_REPLICATE); a=cv2.warpAffine(a,M,(a.shape[1],h))[...,None]
    y0,y1=max(0,y),min(BH,y+h); u=out[y0:y1].astype(f32); a=a[y0-y:y1-y]*al; w=min(u.shape[1],c.shape[1]); u[:,:w]=u[:,:w]*(1-a[:,:w])+c[y0-y:y1-y,:w]*255*a[:,:w]; out[y0:y1]=np.clip(u+.5,0,255).astype(np.uint8)
def ramme(f):
    t=f/FPS; I=raa(t); i=indeks(t); out=ton(np.maximum(I,0),t,EKS.get(SCENER[i][1].__name__,1.))
    if .18<t<4.15: k=ud3((t-.18)/.32)*(1-ind3((t-3.75)/.36)); _paa(out,_note(),1186+(1-ud3((t-.18)/.32))*26,k,.94+.06*tilb((t-.18)/.34))
    _paa(out,_maerke(),900); return out
def tider(L): return [ramme(int(round(t*FPS))%N) for t in L]
__all__=[n for n in dir() if not n.startswith('__')]
