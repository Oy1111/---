"""Havet set lige oppefra om natten: boelger (fft, gentager sig praecist efter hele filmen), maaneglimt, lampens varme glimt, skum og kølvand."""
from motor import *
from numba import prange
NH=512; L1=1500.; L2=1500./3.62
def _spek(seed,vind,kmin,kmax,ex):
    r=np.random.default_rng(seed); k=np.fft.fftfreq(NH,1/NH); KX,KY=np.meshgrid(k,k); K=np.hypot(KX,KY); a=np.arctan2(KY,KX); P=np.where(K>0,(K+1e-9)**(-ex),0)*np.exp(-(kmin/np.maximum(K,.1))**2)*np.exp(-(K/kmax)**2)*(.35+.65*np.cos(a-vind)**2); H0=(r.standard_normal((NH,NH))+1j*r.standard_normal((NH,NH)))*np.sqrt(P); w=np.round(np.sqrt(K)*8.2)+0.; return KX,KY,K,H0,w
@functools.lru_cache(4)
def _S(i): return _spek(3+i,.9 if i==0 else 2.1,2.2 if i==0 else 4,30 if i==0 else 46,3.4 if i==0 else 3.0)
def _H(i,t,uro):
    """haeldninger og toppe til tiden t: (h,w,3): sx, sy, top"""
    KX,KY,K,H0,w=_S(i); e=np.exp(1j*w*2*pi*t/TOT); H=H0*e; Hm=np.conj(np.roll(np.roll(H0[::-1,::-1],1,0),1,1))*np.conj(e); H=H+Hm; q=np.fft.ifft2(1j*KX*H+1j*(1j*KY*H)); c=np.fft.ifft2(K*H).real; return q.real,q.imag,c
@functools.lru_cache(4)
def _norm(i): a,b,c=_H(i,0.,1.); return 1/np.sqrt((a*a+b*b).mean()),1/c.std()
@functools.lru_cache(8)
def _boelge(i,f): a,b,c=_H(i,f/FPS,1.); n,m=_norm(i); return np.dstack([a*n,b*n,c*m]).astype(f32)
@functools.lru_cache(1)
def skumtex(n=1024):
    """soemloest net af skum: hvide aarer med huller, i to stoerrelser, plus bobler"""
    from scipy.spatial import cKDTree
    r=np.random.default_rng(11); g=(np.arange(n)+.5)/n; X,Y=np.meshgrid(g,g); wx=stoej(n,21,4,5)-.5; wy=stoej(n,22,4,5)-.5; out=np.zeros((n,n),f32)
    for m,a,wa in ((150,1.,.10),(900,.62,.05),(5200,.36,.02)):
        p=r.random((m,2)); q=np.vstack([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); q=q[(q>-.2).all(1)&(q<1.2).all(1)]; d,_=cKDTree(q).query(np.stack([(X+wa*wx).ravel(),(Y+wa*wy).ravel()],1),k=2,workers=2); e=(d[:,1]-d[:,0]).reshape(n,n)*math.sqrt(m); out+=a*np.exp(-(e/.20)**2).astype(f32)
    out=out/out.max(); out=.72*out**.8+.28*stoej(n,23,5,6); out-=out.min(); s=np.sort(out.ravel()); return (np.searchsorted(s,out.ravel()).reshape(n,n)/n**2).astype(f32)          # udjaevnet: andelen af skum = taetheden
@njit(cache=True,fastmath=True,inline='always')
def _bi(T,x,y,c):
    n=T.shape[0]; xi=math.floor(x); yi=math.floor(y); fx=x-xi; fy=y-yi; a=int(xi)%n; b=int(yi)%n; a1=(a+1)%n; b1=(b+1)%n; return (T[b,a,c]*(1-fx)+T[b,a1,c]*fx)*(1-fy)+(T[b1,a,c]*(1-fx)+T[b1,a1,c]*fx)*fy
@njit(cache=True,fastmath=True)
def _hav(A,B,F,iM,ox,oy,uro,S,RO,lx,ly,lh,LC,MC,DYB,GR,mx,my,mz,out,sk0,FC,glim,HX,HY):
    h,w,_=out.shape; n=A.shape[0]; nf=F.shape[0]; rh,rw=RO.shape
    for y in range(h):
        for x in range(w):
            X=iM[0,0]*(x+.5)+iM[0,1]*(y+.5)+iM[0,2]; Y=iM[1,0]*(x+.5)+iM[1,1]*(y+.5)+iM[1,2]; wx=X-ox; wy=Y-oy
            u=wx/1500.*n; v=wy/1500.*n; a0=_bi(A,u,v,0); a1=_bi(A,u,v,1); a2=_bi(A,u,v,2); u2=(wx*.83+wy*.42)/414.*n; v2=(-wx*.42+wy*.83)/414.*n; b0=_bi(B,u2,v2,0); b1=_bi(B,u2,v2,1); b2=_bi(B,u2,v2,2)
            ro=0.; 
            fx=(x+.5)/w*rw-.5; fy=(y+.5)/h*rh-.5; ix=int(fx) if fx>0 else 0; iy=int(fy) if fy>0 else 0; ix=min(ix,rw-2); iy=min(iy,rh-2); fx-=ix; fy-=iy; fx=0. if fx<0 else fx; fy=0. if fy<0 else fy
            ro=(RO[iy,ix]*(1-fx)+RO[iy,ix+1]*fx)*(1-fy)+(RO[iy+1,ix]*(1-fx)+RO[iy+1,ix+1]*fx)*fy; ex=(HX[iy,ix]*(1-fx)+HX[iy,ix+1]*fx)*(1-fy)+(HX[iy+1,ix]*(1-fx)+HX[iy+1,ix+1]*fx)*fy; ey=(HY[iy,ix]*(1-fx)+HY[iy,ix+1]*fx)*(1-fy)+(HY[iy+1,ix]*(1-fx)+HY[iy+1,ix+1]*fx)*fy
            sx=uro*(.185*a0+.115*b0)+ex; sy=uro*(.185*a1+.115*b1)+ey; l=1/math.sqrt(1+sx*sx+sy*sy); nx=-sx*l; ny=-sy*l; nz=l
            c=a2*.72+b2*.38; d=(c*uro*.42+.42); d=0. if d<0 else 1. if d>1 else d
            hx=mx; hy=my; hz=mz+1; q=1/math.sqrt(hx*hx+hy*hy+hz*hz); nh=(nx*hx+ny*hy+nz*hz)*q; nh=nh if nh>0 else 0.; sp=nh**420*7.*glim+nh**60*.30*glim+nh**9*.035
            ax=lx-X; ay=ly-Y; r2=ax*ax+ay*ay+lh*lh; ir=1/math.sqrt(r2); at=(lh*lh/r2)**1.35; nd=(nx*ax+ny*ay+nz*lh)*ir; nd=nd if nd>0 else 0.; hx=ax*ir; hy=ay*ir; hz=lh*ir+1; q=1/math.sqrt(hx*hx+hy*hy+hz*hz); nh=(nx*hx+ny*hy+nz*hz)*q; nh=nh if nh>0 else 0.; ls=(nh**220*2.2+nh**24*.07)*at
            fr=1-nz; fr=.05+.9*fr*math.sqrt(fr)
            t=_bi(F,(wx+sx*34)/760.*nf,(wy+sy*34)/760.*nf,0); t2=_bi(F,(wy-sy*20)/310.*nf,(wx+sx*20)/310.*nf,0); t=.62*t+.38*t2
            rho=sk0+ro+max(0.,(c-1.55)*.38*uro); rho=0. if rho<0 else 1.35 if rho>1.35 else rho; f=(t-(1-rho))/.22+.25*(rho>0.02); f=0. if f<0 else 1. if f>1 else f; f=f*f*(3-2*f); f*=min(1.,rho*6)
            wr=.62+.38*nz*(1+sx*-.5+sy*-.6)
            for k in range(3):
                va=DYB[k]*(1-d)+GR[k]*d; va=va*(1.+at*LC[k]*.55)+fr*MC[k]*.30; va=va*(.35+.65*S[y,x,k])+sp*MC[k]+ls*LC[k]*S[y,x,k]
                fo=FC[k]*(MC[k]*.62*wr+LC[k]*at*(.25+.75*nd)*S[y,x,k])
                out[y,x,k]=va*(1-f*.94)+fo*f
_NUL=np.zeros((8,8),f32)
def hav(B,S,uro=.8,off=(0.,0.),ro=None,sk0=0.,maane=(.24,.40,.66),dyb=(.0010,.0060,.0125),gr=(.004,.036,.050),mr=(-.42,-.50,.76),glim=1.,skumf=(.86,.90,.92),varp=None,lam=1.):
    """B er billedet (kamera og lampe). ro = skummets taethed (lille kort, 0-1.3), varp = ekstra haeldning (hx,hy) i samme maal"""
    f=int(round(B.t*FPS))%N; A,C=_boelge(0,f),_boelge(1,f); M=np.vstack([B.kam.M,[0,0,1]]); iM=np.linalg.inv(np.diag([SK,SK,1.])@M)[:2]; l=B.l; out=np.empty((BH,BW,3),f32); n=1/math.sqrt(sum(q*q for q in mr)); ro=_NUL if ro is None else ro.astype(f32); hx,hy=(np.zeros_like(ro),)*2 if varp is None else varp
    if hx.shape!=ro.shape: ro=cv2.resize(ro,hx.shape[::-1])
    _hav(A,C,skumtex()[...,None],iM.astype(np.float64),off[0],off[1],uro,S,np.ascontiguousarray(ro),l.x,l.y,l.h,np.array(l.f,f32)*l.i*lam,np.array(maane,f32),np.array(dyb,f32),np.array(gr,f32),mr[0]*n,mr[1]*n,mr[2]*n,out,sk0,np.array(skumf,f32),glim,hx.astype(f32),hy.astype(f32)); return out
RQ=6
def felt(kam,q=RQ):
    """grovt gitter over skaermen i verdens maal (til skum og ringe)"""
    M=np.vstack([kam.M,[0,0,1]]); i=np.linalg.inv(M); w,h=W//q,H//q; x,y=np.meshgrid((np.arange(w)+.5)*q,(np.arange(h)+.5)*q); return (i[0,0]*x+i[0,1]*y+i[0,2]).astype(f32),(i[1,0]*x+i[1,1]*y+i[1,2]).astype(f32)
def sdkasse(X,Y,x,y,bx,by,r=60.,rot=0.):
    a=math.radians(rot); c,s=math.cos(a),math.sin(a); u=(X-x)*c+(Y-y)*s; v=-(X-x)*s+(Y-y)*c; qx=np.abs(u)-bx+r; qy=np.abs(v)-by+r; return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
def ringe(X,Y,x,y,t,t0,styrke=1.,v=520.,lam=95.,liv=1.6):
    """plask-ringe: haeldning (hx,hy) og skum"""
    d=t-t0
    if d<=0 or d>liv+1: return np.zeros_like(X),np.zeros_like(X),np.zeros_like(X)
    R=np.hypot(X-x,Y-y)+1e-3; f=v*d; e=np.exp(-((R-f*.72)/(60+170*d))**2)*math.exp(-d/ (liv*.5)); s=np.cos((R-f)/lam*2*pi)*e*.9*styrke; sk=np.exp(-((R-f*.5)/(26+60*d))**2)*1.1*math.exp(-d/.45)*styrke+np.exp(-(R/(50+260*min(d,.4)))**2)*1.2*math.exp(-d/.5)*styrke; return (s*(X-x)/R).astype(f32),(s*(Y-y)/R).astype(f32),sk.astype(f32)
__all__=[n for n in dir() if not n.startswith('__')]
