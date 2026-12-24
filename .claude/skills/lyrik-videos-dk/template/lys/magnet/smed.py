"""SMEDEN: ting i krom, staal, guld og plastik, regnet ud fra en form (maske) og lyset i rummet. Alt kommer ud som en Ting, der kan laegges paa bordet."""
from film import *
def _rum(nx,ny,nz,vz=1.):
    """studiet, som blankt metal spejler: lys himmel, skarp moerk horisont, graat gulv og et stort softboks-vindue oppe til venstre"""
    rx,ry,rz=2*nz*nx,2*nz*ny,2*nz*nz-1;u=-ry+.30*rx*rx-.12;g_=np.clip((u+.05)/.10,0,1);g_=g_*g_*(3-2*g_);E=(.30+.75*np.clip(u,0,1)**.7)*g_+(1-g_)*(.05+.32*np.clip(-u-.10,0,1)**1.2);E=E*(.75+.25*np.clip(rz+.4,0,1));b=np.exp(-(((rx+.55)/.24)**4+((ry+.55)/.20)**4));b2=np.exp(-(((rx-.72)/.10)**4+((ry+.05)/.55)**4));return (E+2.6*b+.9*b2).astype(f32)
def metal(m,fas=14.,stil='krom',grav=None,dybde=.55,rund=0.,maet=1.,farve=None,puds=.0,seed=3):
    """m = formen (0-1). fas = den skraa kant i pixels. grav = graveret tegning (0-1). rund = hvor buet hele fladen er. Giver en Ting"""
    h,w=m.shape;q=(m>.5).astype(np.uint8);d=cv2.distanceTransform(q,cv2.DIST_L2,5);H_=np.clip(d/fas,0,1);H_=np.sqrt(np.clip(1-(1-H_)**2,0,1))*fas*.8
    if rund: H_=H_+rund*cv2.GaussianBlur(np.minimum(d,rund*3),(0,0),max(2,rund*.6))
    if grav is not None: H_=H_-cv2.GaussianBlur(grav,(0,0),1.2)*fas*dybde
    H_=cv2.GaussianBlur(H_.astype(f32),(0,0),1.1);gx=cv2.Sobel(H_,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(H_,cv2.CV_32F,0,1,ksize=3)/8
    r=np.random.default_rng(seed)
    if stil=='staal': st=cv2.blur(r.standard_normal((h,w)).astype(f32),(61,1));st/=st.std();gy=gy+st*.045
    if puds: b=cv2.GaussianBlur(r.standard_normal((h,w)).astype(f32),(0,0),9);b/=b.std();gx=gx+b*puds;b=cv2.GaussianBlur(r.standard_normal((h,w)).astype(f32),(0,0),9);b/=b.std();gy=gy+b*puds
    n=np.sqrt(gx*gx+gy*gy+1);nx,ny,nz=-gx/n,-gy/n,1/n;nx=nx-.10;ny=ny-.16;n=np.sqrt(nx*nx+ny*ny+nz*nz);nx/=n;ny/=n;nz/=n
    if stil=='staal': l=np.clip(nx*LP[0]+ny*LP[1]+nz*LP[2],0,1);hv=np.clip(nx*HV[0]+ny*HV[1]+nz*HV[2],0,1);E=.10+.42*l+.55*hv**18+.05*st
    else: E=_rum(nx,ny,nz)
    fv=f32(farve or dict(krom=(.93,.96,1.),staal=(.95,.96,1.),guld=(1.,.70,.30),sort=(.10,.10,.11),roed=(.75,.02,.02))[stil if stil in('krom','staal','guld','sort','roed') else 'krom']);I=E[...,None]*fv
    if grav is not None: I=I*(1-.72*np.clip(cv2.GaussianBlur(grav,(0,0),.8),0,1))[...,None]
    T=Ting(I=np.zeros((h,w,3),f32),a=np.clip(m,0,1),mx=99999);T.I=np.ascontiguousarray((np.clip(I,0,4)*T.a[...,None]).astype(f32));return T
def form(w,h,fn,ss_=1): return tegnet(fn,0,w,h)
def skrift_i(c,s,x,y,st,font='anton',sp=0.,midt=True,farve=0xFFFFFFFF,b=None):
    from lys import _tf
    f=skia.Font(_tf(font),st);f.setSubpixel(True);p=skia.Paint(AntiAlias=True,Color=farve);W_=sum(f.measureText(q) for q in s)+sp*(len(s)-1)
    if b: k=b/W_;c.save();c.translate(x,y);c.scale(k,1);c.translate(-W_/2 if midt else 0,0);x=0;y=0
    elif midt: x-=W_/2
    for q in s: c.drawString(q,x,y,f,p);x+=f.measureText(q)+sp
    if b: c.restore()
@functools.lru_cache(8)
def kugle(d=220,seed=1,stil='krom'):
    """blank staalkugle"""
    y,x=np.mgrid[0:d,0:d].astype(f32);x=(x+.5)/d*2-1;y=(y+.5)/d*2-1;r2=x*x+y*y;nz=np.sqrt(np.clip(1-r2,0,1));E=_rum(x,y,nz);E=E*(.55+.45*nz)+.10*np.clip(y,0,1);a=np.clip((1-np.sqrt(r2))*d/2,0,1);I=E[...,None]*f32((.95,.97,1.));T=Ting(I=np.zeros((d,d,3),f32),a=a);T.I=np.ascontiguousarray((np.clip(I,0,5)*a[...,None]).astype(f32));return T
@functools.lru_cache(8)
def oejehvid(d=260):
    """rulleoejet: hvid skive med blank plastikkuppel (pupillen laegges paa bagefter)"""
    y,x=np.mgrid[0:d,0:d].astype(f32);x=(x+.5)/d*2-1;y=(y+.5)/d*2-1;r=np.sqrt(x*x+y*y);a=np.clip((1-r)*d/2,0,1);k=.74-.26*np.clip((r-.70)/.3,0,1)**2+.13*(-x-y)*.7;k=np.where(r>.94,.34-.24*(x+y),k);I=np.clip(k,0,1)[...,None]*f32((1.,.985,.95));T=Ting(I=np.zeros((d,d,3),f32),a=a);T.I=np.ascontiguousarray((I*a[...,None]).astype(f32));return T
@functools.lru_cache(8)
def oejeglans(d=260):
    y,x=np.mgrid[0:d,0:d].astype(f32);x=(x+.5)/d*2-1;y=(y+.5)/d*2-1;b=np.exp(-(((x+.42)/.20)**2+((y+.46)/.13)**2)*2.2)+.35*np.exp(-(((x-.45)/.30)**2+((y-.55)/.10)**2)*3);a=np.clip(b,0,1)*.95;T=Ting(I=np.ones((d,d,3),f32),a=a);return T
@functools.lru_cache(8)
def pupil(d=140):
    y,x=np.mgrid[0:d,0:d].astype(f32);x=(x+.5)/d*2-1;y=(y+.5)/d*2-1;r=np.sqrt(x*x+y*y);a=np.clip((1-r)*d/2,0,1);T=Ting(I=np.full((d,d,3),.10,f32),a=a);return T
def rulleoeje(L,x,y,d,mod,t=0.,z=.05,alfa=1.,skub=.52):
    """et rulleoeje, der kigger mod punktet mod=(mx,my)"""
    dx,dy=mod[0]-x,mod[1]-y;l=math.hypot(dx,dy)+1e-6;f=min(1.,l/(d*.9))*skub*.5*d*.62;px,py=x+dx/l*f,y+dy/l*f;laeg_ting(L,oejehvid(),x,y,d,z=z,alfa=alfa);laeg_ting(L,pupil(),px,py,d*.50,z=0,alfa=alfa,skyg=.25);laeg_ting(L,oejeglans(),x,y,d,z=0,alfa=alfa,skyg=0)
def glimt(L,x,y,s,k,v=0.,farve=(1.,.95,.85)):
    """stjerneglimt paa blankt metal: additivt lys"""
    if k<=.01: return L
    if K() is not None: x,y=K().xy(x,y)
    r=int(s*1.6);x0,y0,x1,y1=max(0,int(x-r)),max(0,int(y-r)),min(W,int(x+r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0: return L
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(f32);dx=(xx-x)/s;dy=(yy-y)/s;c,q=math.cos(math.radians(v)),math.sin(math.radians(v));u=dx*c+dy*q;w=-dx*q+dy*c;f=np.exp(-np.abs(u)*5.5-np.abs(w)*60)+np.exp(-np.abs(w)*5.5-np.abs(u)*60)+.8*np.exp(-(u*u+w*w)*160)+.10*np.exp(-(u*u+w*w)*12);L[y0:y1,x0:x1]+=(f*k*3.)[...,None]*f32(farve);return L
def lysplet(L,x,y,r,k,farve=(1,.95,.85),kam=True):
    """bloedt lys, der falder paa bordet (forlygter, lyn, knap)"""
    if k<=.004: return L
    if kam and K() is not None: x,y=K().xy(x,y)
    m=int(r*2.6);x0,y0,x1,y1=max(0,int(x-m)),max(0,int(y-m)),min(W,int(x+m)),min(H,int(y+m))
    if x1<=x0 or y1<=y0: return L
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(f32);f=np.exp(-((xx-x)**2+(yy-y)**2)/(2*(r*.75)**2));L[y0:y1,x0:x1]+=(f*k)[...,None]*f32(farve);return L
@functools.lru_cache(2)
def plaster():
    """et rigtigt plaster: vaevet stof, pude i midten, smaa huller"""
    w,h=560,190
    m=form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(6,6,w-12,h-12),88,88,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)));r=np.random.default_rng(4);y,x=np.mgrid[0:h,0:w].astype(f32);v=.5+.5*np.sin(x*1.25)*np.sin(y*1.25);n=cv2.GaussianBlur(r.standard_normal((h,w)).astype(f32),(0,0),1.);I=np.dstack([np.full((h,w),k,f32) for k in(.80,.52,.36)])*(.84+.10*v+.05*n)[...,None];p=np.clip(1-np.maximum(np.abs(x-w/2)/88,np.abs(y-h/2)/64)**8,0,1);e=cv2.GaussianBlur(p,(0,0),4);g=cv2.Sobel(e,cv2.CV_32F,1,0,ksize=5)+cv2.Sobel(e,cv2.CV_32F,0,1,ksize=5);I=I*(1+.05*e+np.clip(g*.10,-.3,.3))[...,None]
    for sx in(-1,1):
        for i in range(4):
            for j in range(3): X=w/2+sx*(128+i*30);Y=h/2+(j-1)*36;I*=(1-.55*np.exp(-((x-X)**2+(y-Y)**2)/18.))[...,None]
    return Ting(I=np.clip(I,0,1),a=m,gam=.7)
@functools.lru_cache(2)
def knap(tekst=('ENGINE','START','STOP')):
    """startknappen: krom ring, roed blank kuppel, hvid tekst"""
    d=900;y,x=np.mgrid[0:d,0:d].astype(f32);x=(x+.5)/d*2-1;y=(y+.5)/d*2-1;r=np.sqrt(x*x+y*y);a=np.clip((1-r)*d/2,0,1);I=np.zeros((d,d,3),f32);nr=np.clip((r-.885)/.115,-1,1);nx,ny=x/np.maximum(r,1e-4)*nr*.9,y/np.maximum(r,1e-4)*nr*.9;E=_rum(nx,ny,np.sqrt(np.clip(1-nx*nx-ny*ny,0,1)));I[:]=E[...,None]*f32((.92,.95,1.));sp=np.clip((.772-r)*d/2,0,1);I*=(1-sp)[...,None];I*=(1-.85*np.exp(-((r-.772)/.018)**2))[...,None];R=.745;q=np.clip((R-r)*d/2,0,1);u,v=x/R*.62,y/R*.62;nz=np.sqrt(np.clip(1-u*u-v*v,0,1));l=np.clip(u*LP[0]+v*LP[1]+nz*LP[2],0,1);s=_rum(u*.9,v*.9,np.sqrt(np.clip(1-.81*(u*u+v*v),0,1)));K_=(f32((.60,.012,.012))*(.18+.85*l)[...,None]+(np.clip(s-.55,0,3)*.32)[...,None]+f32((.10,.0,.0)));K_*=(1-.45*np.clip((r/R-.86)/.14,0,1)**2)[...,None]
    def fn(c):
        skrift_i(c,tekst[0],d/2,d*.392,104,'inter-600',sp=5);skrift_i(c,tekst[1],d/2,d*.548,168,'inter-600',sp=4);skrift_i(c,tekst[2],d/2,d*.672,104,'inter-600',sp=5)
    tx=form(d,d,fn);K_=K_*(1-tx[...,None])+tx[...,None]*(f32((.90,.88,.86))*(.5+.6*l)[...,None]);I=I*(1-q[...,None])+K_*q[...,None];T=Ting(I=np.zeros((d,d,3),f32),a=a);T.I=np.ascontiguousarray((I*a[...,None]).astype(f32));return T
