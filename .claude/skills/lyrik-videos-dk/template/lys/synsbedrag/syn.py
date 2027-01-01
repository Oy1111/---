"""SYNSBEDRAG: faelles vaerktoej. Alt er koldt sort-hvidt lys; kun det, der er aegte, har varmt lys."""
import os,sys,math,functools
SK=os.environ.get('SKILL','/home/user/---/.claude/skills/lyrik-videos-dk');ROD=os.environ.setdefault('ROD',os.path.dirname(os.path.dirname(os.path.abspath(__file__))));os.environ.setdefault('LYS_ROD',ROD)
for p in ('template/lys','template/ting'):sys.path.insert(0,f'{SK}/{p}')
import numpy as np,cv2,skia
from lys import *
from scipy.ndimage import gaussian_filter1d
import lys
S0=14.73;P_=.61225;SEK=90*P_;N_=round(SEK*30)
KOLD=f32((.90,.975,1.09));VARM=f32((1.28,.80,.42))
pu=lambda s,fald=6.:math.exp(-fald*((s-.006)%P_))                      # 1 paa hvert slag
def glid(s,a,b):return blod(d_(s,a,b))
def haard(s,a,b):q=d_(s,a,b);return q*q*q*(q*(6*q-15)+10)
def graa(L):return (L@f32((.2126,.7152,.0722)))[...,None]
def kold(L,farve=0.,styrke=1.):
    """lineaert billede -> koldt sort-hvidt. farve = hvor meget af den rigtige farve, der bliver (tal eller maske)"""
    g=graa(L)*KOLD*styrke
    if np.isscalar(farve) and farve==0:return g
    if isinstance(farve,np.ndarray) and farve.ndim==2:farve=farve[...,None]
    return g*(1-farve)+L*farve
X,Y=gitter()
def spot(cx,cy,r,bl=.0,h=1.):return np.clip(1/(1+((X-cx)**2+((Y-cy)*h)**2)/r**2),0,1)**1.5+bl
@functools.lru_cache(16)
def top(a=430,b=760,m=.93):return (1-m*(1-np.clip((Y-a)/(b-a),0,1)**1.2))[...,None].astype(f32)          # moerk himmel oeverst, saa ordene staar rent
def laes(f,alfa=False):
    I=cv2.imread(f'{ROD}/{f}',cv2.IMREAD_UNCHANGED if alfa else cv2.IMREAD_COLOR);assert I is not None,f
    if I.ndim==2:I=np.dstack([I]*3)
    L=lin(I[...,2::-1]);return (L.astype(f32),(I[...,3]/255).astype(f32)) if I.shape[2]==4 else L.astype(f32)
def sk(fn,w=W,h=H):
    """skia-tegning -> (lineaer farve ikke ganget, alfa)"""
    S=skia.Surface(w,h);c=S.getCanvas();c.clear(0);fn(c);q=S.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType) if False else S.toarray(colorType=skia.kRGBA_8888_ColorType)
    return lin(q[...,:3]).astype(f32),(q[...,3]/255).astype(f32)
def over(L,C,a):a=a[...,None];return L*(1-a)+C*a
def warp(I,M,w=W,h=H,bm=cv2.BORDER_CONSTANT,fl=cv2.INTER_LINEAR):return cv2.warpAffine(I,f32(M),(w,h),flags=fl,borderMode=bm)
def sted(cx,cy,z,iw,ih,rot=0.):
    c,s=z*math.cos(rot),z*math.sin(rot);return f32([[c,-s,cx-c*iw/2+s*ih/2],[s,c,cy-s*iw/2-c*ih/2]])
def skaer(I,cx,cy,z,bm=cv2.BORDER_REFLECT):
    """kameraet: punktet (cx,cy) i billedet ligger midt paa skaermen, z = skaermpixel pr. billedpixel"""
    if z<.6:k=z/.8;I=cv2.resize(I,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);cx*=k;cy*=k;z/=k
    return cv2.warpAffine(I,f32([[z,0,W/2-z*cx],[0,z,H/2-z*cy]]),(W,H),flags=cv2.INTER_CUBIC if z>1.2 else cv2.INTER_LINEAR,borderMode=bm)
# ------------------------------------------------ profilen fra coveret
KANT=np.load(f'{ROD}/p/kant.npy')
def profil(y0,skala,h=H):
    """ansigtets kant paa skaermen: hvor langt naesetippen er fra kanten i hver raekke (0 ved naesen). y0 = skaermens y for billedets raekke 0"""
    y=(np.arange(h)+.5-y0)/skala;x=np.interp(y,np.arange(1400),KANT,left=KANT[232],right=KANT[-1]);return gaussian_filter1d((KANT[700:820].max()-x)*skala,3.)
# ------------------------------------------------ drejede ting (vase og soejler): hver raekke har sin egen radius
def drejet(r,cx,w=W,x0=0,rot=0.,tekst=None,lamper=((-.55,-.5,.67,1.),),rum=.10,vindue=None,ru=18.,F=.045):
    """r = radius pr. raekke. Returnerer (lys, maske, farvekoordinat). tekst = lineaert moenster, der ligger rundt om. vindue(u,v) = det, der spejler sig"""
    h=len(r);x=(np.arange(x0,x0+w)+.5)[None]-cx;R=np.maximum(r,1e-3)[:,None].astype('f8');a=np.clip(R-np.abs(x)+.5,0,1).astype(f32);u=np.clip(x/R,-.9995,.9995)
    dr=np.gradient(gaussian_filter1d(r.astype('f8'),2.))[:,None];k=1/np.sqrt(1+dr*dr);nx=u*k;ny=-dr*k*np.ones_like(u);nz=np.sqrt(1-u*u)*k
    D=np.full(nx.shape,rum)+rum*.5*(-ny)
    for lx,ly,lz,st in lamper:
        n=math.sqrt(lx*lx+ly*ly+lz*lz);D+=st*np.clip((nx*lx+ny*ly+nz*lz)/n,0,None)
    al=.80 if tekst is None else cv2.remap(tekst,f32((np.arcsin(u)/(2*math.pi)+rot)%1*(tekst.shape[1]-1)),f32(np.repeat((np.arange(h)/h*tekst.shape[0])[:,None],w,1)),cv2.INTER_LINEAR)
    L=(D[...,None]*al).astype(f32) if tekst is not None else np.repeat((D*al)[...,None],3,2).astype(f32)
    if vindue is not None:
        rx,ry,rz=2*nz*nx,2*nz*ny,2*nz*nz-1;fr=F+(1-F)*(1-nz)**5;L+=(vindue(np.arctan2(rx,np.maximum(rz,-.999)+1e-6),np.arcsin(np.clip(-ry,-1,1)))*fr)[...,None].astype(f32)
    return L,a
# ------------------------------------------------ ordene
TXT=[];EFTER=[]
def tx(y,*rk,**k):TXT.extend(stak(y,*rk,**k))
