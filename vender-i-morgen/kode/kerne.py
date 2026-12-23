"""kernen i komponeringen: lysgrupper, jordklode, vand, skum, draaber, tekst, tonekurve"""
import os,sys,json,math,functools
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np,numba as nb,skia
from tone import exr,agx
cv2.setNumThreads(1)
K=os.environ.get('VASK',os.path.dirname(os.path.abspath(__file__))+'/arbejde')+'/';PL=K+'pl/';CA=K+'cache/';os.makedirs(CA,exist_ok=True)
W,H,FPS,N=1080,1920,30,1657;TOT=N/FPS
A3=lambda *a:np.array(a,np.float32)
# ---------- easing ----------
def lin(t,a,b): return 0. if t<=a else 1. if t>=b else (t-a)/(b-a)
def eio(k): return k*k*(3-2*k)
def eo(k,p=3): return 1-(1-k)**p
def ei(k,p=3): return k**p
def back(k,s=1.7): k-=1;return k*k*((s+1)*k+s)+1
def key(t,*P):
    """P: (tid,vaerdi) med bloed overgang"""
    if t<=P[0][0]: return P[0][1]
    for (a,x),(b,y) in zip(P,P[1:]):
        if t<b: k=eio((t-a)/(b-a));return x+(y-x)*k
    return P[-1][1]
def puls(t,T,ned=.18,op=.0): return max([math.exp(-(t-q)/ned) if t>=q else 0. for q in T] or [0.])
def rng(*a): return np.random.default_rng(abs(hash(a))%2**32 if 0 else sum((i+1)*7919*int(x*1000) for i,x in enumerate(a))%2**32)
# ---------- billeder i lineaert lys, pakket som uint16 (kvadratrod) ----------
def pak(p,cache):
    f=CA+cache+'.npy'
    if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(p):
        x=exr(p);np.save(f[:-4]+f'_{os.getpid()}.npy',np.round(np.sqrt(np.clip(x,0,64)/64)*65535).astype(np.uint16));os.replace(f[:-4]+f'_{os.getpid()}.npy',f)
    return np.load(f,mmap_mode='r')
@nb.njit(fastmath=True,cache=True)
def _mix(G,C,o):
    h,w,_=o.shape;s=64/65535./65535.
    for i in range(h):
        for j in range(w):
            for k in range(3):
                v=G[i,j,k]*1.;o[i,j,k]+=v*v*s*C[k]
@functools.lru_cache(None)
def gr(n,g): return np.ascontiguousarray(pak(f'{PL}{n}_{g}.exr',f'{n}_{g}'))
def rn(n):
    """fuld plade, naar den er faerdig; ellers forhaandsvisning (l_)"""
    if n.startswith('l_') or os.environ.get('FULD'): return n
    try: ok=any(l.split()[0]==n for l in open(K+'b/log/koe.txt') if l.strip())
    except OSError: ok=True
    return n if ok or not any(os.path.exists(f'{PL}l_{n}_{g}.exr') for g in 'RS') else 'l_'+n
@functools.lru_cache(None)
def info(n):
    f=f'{PL}{n}.json'
    if not os.path.exists(f): f=f'{PL}{n[2:]}.json'
    return json.load(open(f))
class Pl:
    def __init__(s,n): n=rn(n);s.n=n;s.i=info(n);g=[x for x in 'RMNSVD' if os.path.exists(f'{PL}{n}_{x}.exr')];s.g=g;s.h,s.w=gr(n,g[0]).shape[:2];s.s=s.h/s.i['_px'][1] if '_px' in s.i else s.h/1920
    def lys(s,**C):
        o=np.zeros((s.h,s.w,3),np.float32)
        for g,c in C.items():
            if g in s.g and max(c)>0: _mix(gr(s.n,g),np.asarray(c,np.float32),o)
        return o
    def hj(s,f): return np.float32(s.i[f])*s.s
def H4(sw,sh,quad): return cv2.getPerspectiveTransform(np.float32([[0,0],[sw,0],[sw,sh],[0,sh]]),np.float32(quad))
def _roi(q,w,h,m=6): x0,y0=np.floor(q.min(0)).astype(int)-m;x1,y1=np.ceil(q.max(0)).astype(int)+m;return max(0,x0),max(0,y0),min(w,x1),min(h,y1)
def paa(img,quad,src,al=None,mode='blaek',st=1.):
    """laeg src (lineaer farve hxwx3) med alfa al paa en flade i pladen. blaek: ganger med stoffets lys; lys: laegger lys til; over: daekker"""
    q=np.float32(quad);h,w=img.shape[:2];x0,y0,x1,y1=_roi(q,w,h)
    if x1<=x0 or y1<=y0: return img
    M=H4(src.shape[1],src.shape[0],q-np.float32([x0,y0]));sz=(x1-x0,y1-y0);nedsk=np.linalg.norm(q[1]-q[0])/src.shape[1];fl=cv2.INTER_AREA if nedsk<.6 else cv2.INTER_LINEAR
    if nedsk<.55:                                                   # undgaa flimmer: skaler foerst ned
        f=max(.08,nedsk*1.05);src=cv2.resize(src,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);al=None if al is None else cv2.resize(al,(src.shape[1],src.shape[0]),interpolation=cv2.INTER_AREA);M=H4(src.shape[1],src.shape[0],q-np.float32([x0,y0]))
    S=cv2.warpPerspective(src.astype(np.float32),M,sz,flags=cv2.INTER_LINEAR);a=cv2.warpPerspective((np.ones(src.shape[:2],np.float32) if al is None else al.astype(np.float32)),M,sz,flags=cv2.INTER_LINEAR)[...,None]*st;r=img[y0:y1,x0:x1]
    if mode=='blaek': r*=(1-a)+cv2.divide(S,.76) if al is None else (1-a)+S*a/.76
    elif mode=='lys': r+=S*a
    else: r*=1-a;r+=S*a
    return img
# ---------- UV-tryk paa toej ----------
@functools.lru_cache(None)
def uvd(n):
    n=rn(n);f=CA+n+'_uvd.npz'
    if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(f'{PL}{n}_uv.exr'):
        u=exr(f'{PL}{n}_uv.exr');m=exr(f'{PL}{n}_ma.exr')[:,:,0];nr=np.round(u[:,:,2]*8).astype(np.uint8);tom=(nr==0).astype(np.uint8)
        _,lab=cv2.distanceTransformWithLabels(tom,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);ix=np.zeros(lab.max()+1,np.int64);ys,xs=np.where(nr>0);ix[lab[ys,xs]]=ys*nr.shape[1]+xs;fl=ix[lab];uu=u.reshape(-1,3)[fl];np.savez(f[:-4]+f'{os.getpid()}.npz',u=uu[:,:,0].astype(np.float32),v=uu[:,:,1].astype(np.float32),nr=nr.reshape(-1)[fl].astype(np.uint8),m=np.clip(m,0,1).astype(np.float32));os.replace(f[:-4]+f'{os.getpid()}.npz',f)
    d=np.load(f);return {k:d[k] for k in d.files}
@nb.njit(fastmath=True,cache=True)
def _farv(img,m,nr,k,T):
    h,w,_=img.shape
    for i in range(h):
        for j in range(w):
            if nr[i,j]==k and m[i,j]>0:
                a=m[i,j]
                for c in range(3): img[i,j,c]*=1-a+a*T[i,j,c]/.74
@nb.njit(fastmath=True,cache=True)
def _farv1(img,m,nr,k,T,st):
    h,w,_=img.shape
    for i in range(h):
        for j in range(w):
            if nr[i,j]==k and m[i,j]>0:
                a=m[i,j]*st
                for c in range(3): img[i,j,c]*=1-a+a*T[c]/.74
def farv(img,n,k,c,st=1.): d=uvd(n);_farv1(img,d['m'],d['nr'],k,np.asarray(c,np.float32),st);return img
def tryk(img,n,k,tex):
    """tex: lineaer albedo hxwx3 i stoffets eget felt (u,v)"""
    d=uvd(n);h,w=tex.shape[:2];T=cv2.remap(tex,d['u']*(w-1),(1-d['v'])*(h-1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);_farv(img,d['m'],d['nr'],k,T);return img
# ---------- jordkloden ----------
def natlys(n):
    l=np.clip(n[:,:,0]-.62*n[:,:,2]-.045,0,1)*2.6;g=cv2.GaussianBlur(l,(0,0),2.2)*1.3;o=(l[...,None]*A3(1.,.70,.36)+g[...,None]*A3(1.,.50,.16))*1.5;return (o+np.clip(n-.03,0,1)**2.2*.10*A3(.5,.75,1.)).astype(np.float32)
@functools.lru_cache(None)
def jordtex():
    p=K+'tg/package/example/';d=cv2.imread(p+'img/earth-blue-marble.jpg')[:,:,::-1]/255.;n=cv2.imread(p+'img/earth-night.jpg')[:,:,::-1]/255.;c=cv2.imread(p+'clouds/clouds.png',cv2.IMREAD_UNCHANGED);c=c[:,:,3] if c.ndim==3 and c.shape[2]==4 else c if c.ndim==2 else c[:,:,0];c=cv2.resize(c,(2048,1024),interpolation=cv2.INTER_AREA)/255.;w=cv2.resize(cv2.imread(p+'img/earth-water.png')[:,:,0],(2048,1024))/255.
    return (d**2.2).astype(np.float32),natlys(n),c.astype(np.float32),w.astype(np.float32)
@nb.njit(fastmath=True,cache=True)
def _smp(T,u,v,k):
    h,w=T.shape[0],T.shape[1];x=(u%1.)*w-.5;y=min(max(v,0.),1.)*h-.5;xi=int(np.floor(x));yi=int(np.floor(y));fx=x-xi;fy=y-yi;y0=min(max(yi,0),h-1);y1=min(max(yi+1,0),h-1);x0=xi%w;x1=(xi+1)%w
    return (T[y0,x0,k]*(1-fx)+T[y0,x1,k]*fx)*(1-fy)+(T[y1,x0,k]*(1-fx)+T[y1,x1,k]*fx)*fy
@nb.njit(fastmath=True,cache=True)
def _jord(o,al,cx,cy,R,M,S,D,Na,Cl,Wa,sol,nat,skyd,sc):
    h,w=al.shape
    for i in range(h):
        for j in range(w):
            x=(j+.5-cx)/R;y=(cy-i-.5)/R;r2=x*x+y*y;r=math.sqrt(r2)
            if r>1.12: continue
            if r<1.:
                z=math.sqrt(1-r2);nx=M[0,0]*x+M[0,1]*y+M[0,2]*z;ny=M[1,0]*x+M[1,1]*y+M[1,2]*z;nz=M[2,0]*x+M[2,1]*y+M[2,2]*z
                lat=math.asin(max(-1.,min(1.,ny)));lon=math.atan2(nx,nz);u=lon/(2*math.pi)+.5;v=.5-lat/math.pi
                l=x*S[0]+y*S[1]+z*S[2];dag=min(1.,max(0.,(l+.10)/.30));dag=dag*dag*(3-2*dag);lys=max(0.,l)
                cl=_smp(Cl,u+skyd,v,0)*.95;wa=_smp(Wa,u,v,0);hz=S[2]+1.;hl=math.sqrt(S[0]**2+S[1]**2+hz*hz)+1e-6;sp=max(0.,(x*S[0]+y*S[1]+z*hz)/hl)**160*wa*(1-cl)
                f=(1-z)**3;tw=math.exp(-((l-.05)/.11)**2)
                for k in range(3):
                    dc=_smp(D,u,v,k)*1.15;nc=_smp(Na,u,v,k);sk=(1.,.52,.22)[k];sn=1.*(1-tw)+sk*tw
                    b=dc*(1-cl)+.86*cl;c=b*(lys*.95+.02)*sol*sn*dag+nc*nat*(1-dag)*(1-cl*.7)+.0035*(.35,.55,1.)[k]
                    c+=sp*sol*.30*sn+f*(.20,.46,1.)[k]*sol*.55*min(1.,max(0.,(l+.35)/.8))
                    o[i,j,k]=c
                al[i,j]=min(1.,(1.-r)*R*.7+.2)
            else:
                l=(x*S[0]+y*S[1])/r;g=math.exp(-(r-1.)/.020)*min(1.,max(0.,(l+.35)/.9))*.55*sol
                for k in range(3): o[i,j,k]=g*(.18,.42,1.)[k]
def rotm(lon,lat,rul=0):
    a,b,c=math.radians(lon),math.radians(lat),math.radians(rul);Ry=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]);Rx=np.array([[1,0,0],[0,math.cos(b),math.sin(b)],[0,-math.sin(b),math.cos(b)]]);Rz=np.array([[math.cos(c),math.sin(c),0],[-math.sin(c),math.cos(c),0],[0,0,1]]);return (Ry@Rx@Rz).astype(np.float32)
def jord(n,R=.7,lon=10.,lat=45.,rul=0.,sol=(.5,.35,.75),st=2.2,nat=2.4,cx=.5,cy=.5,skyd=0.):
    """n: kantlaengde i px. R i forhold til halv kant. Returnerer lineaer farve og alfa (haloen ligger uden for alfa)"""
    o=np.zeros((n,n,3),np.float32);a=np.zeros((n,n),np.float32);S=np.float32(sol);S/=np.linalg.norm(S)+1e-9;D,Na,C,Wt=jordtex();_jord(o,a,cx*n,cy*n,R*n/2,rotm(lon,lat,rul),S,D,Na,C[...,None],Wt[...,None],st,nat,skyd,1.);return o,a
# ---------- skum: tusindvis af smaa bobler, tegnet een gang ----------
@nb.njit(fastmath=True,cache=True)
def _skum(n,X,Y,R,Z,col,dyb):
    o=np.zeros((n,n),np.float32);zb=np.full((n,n),-1e9,np.float32)
    for q in range(len(X)):
        r=R[q];x0=int(X[q]-r)-1;x1=int(X[q]+r)+2;y0=int(Y[q]-r)-1;y1=int(Y[q]+r)+2
        for i in range(y0,y1):
            for j in range(x0,x1):
                dx=(j+.5-X[q])/r;dy=(i+.5-Y[q])/r;d=dx*dx+dy*dy
                if d>=1: continue
                nz=math.sqrt(1-d);z=Z[q]+nz*r;a=i%n;b=j%n
                if z>zb[a,b]:
                    zb[a,b]=z;l=.60+.30*(-dy)+.18*(-dx)+.10*nz;kant=(1-nz)**3;gl=max(0.,-dx*.45-dy*.62+nz*.64)**40;ub=max(0.,dx*.4+dy*.75+nz*.2)**6
                    o[a,b]=l*(1-.42*kant)+gl*.75+ub*.16
    return o,zb
@functools.lru_cache(None)
def skumtex():
    f=CA+'skum3.npy'
    if not os.path.exists(f):
        r=np.random.default_rng(5);n=1024;R=np.concatenate([r.uniform(1.6,2.8,80000),r.uniform(2.8,5.2,19000),r.uniform(5.2,10,2600)]).astype(np.float32);m=len(R);o,z=_skum(n,r.uniform(0,n,m).astype(np.float32),r.uniform(0,n,m).astype(np.float32),R,(r.normal(0,2.2,m)-R*.5).astype(np.float32),None,0)
        o=np.clip(o,.25,1.5);o=.84+.62*(o-o.mean());pf=np.pad(stoej(512,21,4,6),((0,512),(0,512)),'wrap');px=cv2.Sobel(cv2.GaussianBlur(pf,(0,0),7),cv2.CV_32F,0,1,ksize=5)*1.1;o=o*np.clip(1+px,.72,1.2)
        # enkelte store, gennemsigtige bobler: tynd kant, lys foroven
        for q in range(420):
            x,y,a=r.uniform(40,n-40),r.uniform(40,n-40),6+24*r.random()**2.6;x0,x1,y0,y1=int(x-a-2),int(x+a+3),int(y-a-2),int(y+a+3);X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);d=np.hypot(X-x,Y-y)/a;kant=np.exp(-((d-.94)/.07)**2);ind=(d<1);gl=np.exp(-(((X-x)/a+.42)**2+((Y-y)/a+.50)**2)/.018);u=o[y0:y1,x0:x1];u[:]=np.where(ind,u*.80+.02,u)+kant*.16*(1-.6*((Y-y)/a))-kant*.05+gl*.55*ind
        np.save(f,np.clip(o,0,1.5).astype(np.float32))
    return np.load(f)
@functools.lru_cache(None)
def stoej(n=512,seed=3,okt=5,b0=4):
    """gentagelig stoej 0..1"""
    r=np.random.default_rng(seed);o=np.zeros((n,n),np.float32);a=1.;s=0
    for k in range(okt):
        g=r.random((b0*2**k,b0*2**k)).astype(np.float32);g=np.pad(g,2,'wrap');m=n/(b0*2**k);x=(np.arange(n)+.5)/m+1.5;X,Y=np.meshgrid(x,x);o+=a*cv2.remap(g,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC);s+=a;a*=.55
    o/=s;return (o-o.min())/(o.max()-o.min())
def flis(T,w,h,sx=0,sy=0,sk=1.):
    """udsnit af gentageligt moenster"""
    n=T.shape[0];x=((np.arange(w)*sk+sx)%n).astype(np.float32);y=((np.arange(h)*sk+sy)%n).astype(np.float32)
    if sk==1. and float(sx).is_integer() and float(sy).is_integer(): return T[y.astype(int)][:,x.astype(int)]
    X,Y=np.meshgrid(x,y);return cv2.remap(np.pad(T,((0,1),(0,1)),'wrap'),X,Y,cv2.INTER_LINEAR)
# ---------- draaber paa glas ----------
@functools.lru_cache(None)
def draabekort(n,seed=1,antal=260,mx=15):
    r=np.random.default_rng(seed);h=np.zeros((n,n),np.float32);D=[]
    for i in range(antal):
        q=2+(mx-2)*r.random()**3.2;x,y=r.uniform(0,n,2)
        if any((x-a)**2+(y-b)**2<(q+c)**2 for a,b,c in D): continue
        D.append((x,y,q));x0,x1,y0,y1=int(max(0,x-q-2)),int(min(n,x+q+3)),int(max(0,y-q*1.25-2)),int(min(n,y+q*1.25+3));X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);sy=1.12+.1*r.random();d=((X-x)/q)**2+((Y-y)/(q*sy))**2;h[y0:y1,x0:x1]=np.maximum(h[y0:y1,x0:x1],np.sqrt(np.clip(1-d,0,1))*q*.62)
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8;m=np.clip(h*1.2,0,1);nz=1/np.sqrt(1+gx*gx+gy*gy);sp=np.clip((-gx*.45-gy*.70+.55)*nz,0,1)**22;return gx,gy,m,sp
def draaber(img,seed=1,st=1.,antal=260,mx=15,lys=(1,1,1),dy=0):
    n=img.shape[0];gx,gy,m,sp=draabekort(n,seed,antal,mx)
    if dy: M=np.float32([[1,0,0],[0,1,dy]]);gx,gy,m,sp=[cv2.warpAffine(q,M,(n,n),borderMode=cv2.BORDER_WRAP) for q in(gx,gy,m,sp)]
    X,Y=np.meshgrid(np.arange(n,dtype=np.float32),np.arange(n,dtype=np.float32));o=cv2.remap(img,np.clip(X-gx*46*st,0,n-1),np.clip(Y-gy*46*st,0,n-1),cv2.INTER_LINEAR);k=np.sqrt(gx*gx+gy*gy);return o*(1-.45*np.clip(k*1.1,0,1)*m)[...,None]+(sp*m*.8*st)[...,None]*A3(*lys)
# ---------- rotations-uskarphed ----------
def rotblur(img,grader,cx=None,cy=None,n=None):
    """drejeslor i to omgange (grovt, saa fint) med helt jaevne proever, saa buerne bliver glatte"""
    if grader<.6: return img
    h,w=img.shape[:2];cx=w/2 if cx is None else cx;cy=h/2 if cy is None else cy;f=2 if (grader>4 and h>1100) else 1;s=cv2.resize(img,(w//f,h//f),interpolation=cv2.INTER_AREA) if f>1 else img
    def om(s,g,n):
        o=np.zeros_like(s)
        for i in range(n): M=cv2.getRotationMatrix2D((cx/f,cy/f),g*((i+.5)/n-.5),1);o+=cv2.warpAffine(s,M,(w//f,h//f),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        return o/n
    bue_=math.radians(grader)*max(w,h)/f*.5;a=int(min(14,max(3,bue_/3)));s=om(s,grader,a);m=min(12,int(round(bue_/a/2)))
    if m>1: s=om(s,grader/a,m)
    return cv2.resize(s,(w,h),interpolation=cv2.INTER_LINEAR) if f>1 else s
if __name__=='__main__':
    import time
    a=[]
    for s,l in(((-.9,.35,-.75),12),((-.95,.25,-.05),12),((-.6,.4,.7),12)):
        jord(640);t=time.time();o,al=jord(640,.8,l,40,sol=s);print('%.3fs'%(time.time()-t));a.append(agx(o,.6))
    sk=skumtex()[:640,:640];a.append(np.repeat(np.clip(sk,0,1)[...,None],3,2));cv2.imwrite(K+'pl/jord.png',(np.hstack(a)[:,:,::-1]*255).astype(np.uint8))
