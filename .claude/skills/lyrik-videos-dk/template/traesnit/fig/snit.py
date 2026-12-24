import numpy as np,cv2,OpenEXR,sys
def load(fn):
    f=OpenEXR.File(fn,separate_channels=True);ch={}
    for p in f.parts:
        for n,c in p.channels.items(): ch[n]=c.pixels
    g=lambda *k:next(ch[n] for n in ch if all(q in n for q in k))
    nx,ny,nz=[g('Normal',a).astype(np.float32) for a in('.X','.Y','.Z')]
    z=g('Depth').astype(np.float32);i=np.round(g('IndexMA' if any('IndexMA' in n for n in ch) else 'Material').astype(np.float32)).astype(np.int32)
    return np.dstack([nx,ny,nz]),z,i

rng=np.random.default_rng(5)
def noise(h,w,sc,seed=0):
    r=np.random.default_rng(seed).random((max(2,int(h/sc)+2),max(2,int(w/sc)+2))).astype(np.float32);return cv2.resize(r,(w,h),interpolation=cv2.INTER_CUBIC)*2-1
def mblur(x,m,s):
    a=cv2.GaussianBlur(x*m[...,None] if x.ndim==3 else x*m,(0,0),s);b=cv2.GaussianBlur(m,(0,0),s)+1e-6;return a/(b[...,None] if x.ndim==3 else b)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def woodcut(N,Z,I,Rcam,L=(-.55,.62,.56),w0=5.2,fold=1.,sm=5.,shth=.12,seed=1,ldark=1.):
    """N verdens-normaler, Z dybde, I id'er i 2x -> (id 2x, skygge 0/1 blod, streg 0..1) i 2x"""
    h,w=I.shape;M=(I>0).astype(np.float32);n=N@Rcam            # -> kamerarum
    L=np.array(L,np.float32);L/=np.linalg.norm(L)
    # glat normaler pr. id
    ns=np.zeros_like(n)
    for k in np.unique(I):
        if k==0: continue
        m=(I==k).astype(np.float32);ys,xs=np.where(m>0);y0,y1,x0,x1=max(0,ys.min()-30),ys.max()+30,max(0,xs.min()-30),xs.max()+30
        q=mblur(n[y0:y1,x0:x1],m[y0:y1,x0:x1],sm);ns[y0:y1,x0:x1][m[y0:y1,x0:x1]>0]=q[m[y0:y1,x0:x1]>0]
    ns/=np.linalg.norm(ns,axis=2,keepdims=True)+1e-6
    lam=(ns@L);shade=ss(.06,-.06,lam-shth+.05*noise(h,w,60,seed))*M
    # kanter
    def nb(a,dx,dy): return np.roll(np.roll(a,dx,1),dy,0)
    E1=np.zeros((h,w),bool);E2=np.zeros((h,w),bool);Zf=np.where(M>0,Z,1e4)
    for dx,dy in((1,0),(0,1),(1,1),(1,-1)):
        a=nb(I,dx,dy);d=a!=I;sil=d&((a==0)|(I==0));E1|=sil;E2|=d&~sil
        dz=np.abs(nb(Zf,dx,dy)-Zf);g=np.abs(nb(Zf,-dx,-dy)-Zf);E2|=(~d)&(M>0)&(dz>.022)&(dz>3*g+.01)
    d1=cv2.distanceTransform((~E1).astype(np.uint8),cv2.DIST_L2,5);d2=cv2.distanceTransform((~E2).astype(np.uint8),cv2.DIST_L2,5)
    nz=noise(h,w,38,seed+3)*.55+noise(h,w,11,seed+4)*.28
    dk=ss(.5,-.5,lam)            # tykkere paa skyggesiden
    dk=cv2.GaussianBlur(dk*M,(0,0),14)/(cv2.GaussianBlur(M,(0,0),14)+1e-3)
    t1=w0*(1.05+.75*dk*ldark)*(1+.30*nz);t2=w0*(.52+.55*dk*ldark)*(1+.38*nz)
    K=np.maximum(ss(1,-1,d1-t1),ss(1,-1,d2-t2))
    # folder: skarpe dale i lyset (XDoG paa lam)
    ln=np.zeros_like(n)
    if fold>0:
        a=mblur(lam,M,2.2);b=mblur(lam,M,2.2*3.2);D=(a-b);inn=cv2.erode(M,np.ones((13,13),np.uint8))
        f=ss(.045/fold,.085/fold,-D)*inn;f=cv2.GaussianBlur(f,(0,0),1.6);f=ss(.34,.62,f+.12*nz);K=np.maximum(K,f)
    return shade,K.astype(np.float32),M
def down(a,s=2): return cv2.resize(a,(a.shape[1]//s,a.shape[0]//s),interpolation=cv2.INTER_AREA)

def Rc(pos,look):
    f=np.array(look,np.float64)-np.array(pos,np.float64);f/=np.linalg.norm(f);r=np.cross(f,(0,0,1.));r/=np.linalg.norm(r);u=np.cross(r,f);return np.stack([r,u,-f],1).astype(np.float32)
