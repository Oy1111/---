"""faelles filmdele: kamera, tromle, vand, efterbehandling"""
from tekst import *
HITS=[.09,.325,.795,1.80,2.68,3.54,4.24,4.92,5.48,6.39,6.93,7.31,8.04,8.70,9.23,9.49,9.78,10.36,11.08,11.50,12.14,12.44,12.88,13.30,14.09,14.35,14.83,15.86,16.37,17.31,18.21,19.0,20.06,21.0,21.95,22.82,23.34,23.74,24.23,24.67,25.18,25.60,26.03,26.50,27.01,27.45,27.89,28.36,30.42,30.70,31.03,31.40,32.05,32.58,32.84,33.27,33.66,33.86,34.22,34.38,35.08,35.48,35.73,36.24,36.52,37.14,37.72,37.95,38.40,38.77,39.17,39.43,39.94,40.22,40.64,41.04,41.24,41.58,42.42,42.82,43.08,43.60,43.88,44.31,44.53,45.04,45.32]
def ryst(t,amp=8.,T=HITS,ned=.075):
    x=y=r=0.
    for i,q in enumerate(T):
        d=t-q
        if 0<=d<.6: a=amp*math.exp(-d/ned)*math.cos(2*math.pi*d*15);v=i*2.4;x+=a*math.cos(v);y+=a*math.sin(v);r+=.02*a*(1 if i%2 else -1)
    return x,y,r
def slag(t,ned=.16,T=HITS): return max([math.exp(-(t-q)/ned) for q in T if t>=q-1e-6] or [0.])
def uro(t,a=1.,f=.55): return a*(math.sin(2*math.pi*f*t)+.5*math.sin(2*math.pi*f*2.3*t+1)),a*(math.cos(2*math.pi*f*.8*t+.5)+.5*math.sin(2*math.pi*f*1.9*t))
def kam(img,z=1.,p=None,s=None,rot=0.,dx=0.,dy=0.,sx=1.,sy=1.,ud=(W,H),flg=cv2.INTER_LINEAR,kant=cv2.BORDER_REFLECT):
    """pladepunkt p (andel af pladen) lander paa skaermpunkt s (andel af skaermen); z=1: pladens hoejde fylder skaermen"""
    h,w=img.shape[:2];p=p or (.5,.5);s=s or (.5,.5);k=ud[1]/h*z;a=math.radians(rot);c,q=math.cos(a)*k,math.sin(a)*k;px,py=p[0]*w,p[1]*h;X,Y=s[0]*ud[0]+dx,s[1]*ud[1]+dy
    M=np.float32([[c*sx,-q*sy,X-c*sx*px+q*sy*py],[q*sx,c*sy,Y-q*sx*px-c*sy*py]])
    if k<.62: f=max(.2,k);img=cv2.resize(img,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);M=M@np.float32([[w/img.shape[1],0,0],[0,h/img.shape[0],0],[0,0,1]])
    return cv2.warpAffine(img,M,ud,flags=flg,borderMode=kant)
def kblur(img,dx,dy):
    """bevaegelsesslor i en retning"""
    n=int(max(abs(dx),abs(dy)))
    if n<3: return img
    n=min(n,240);f=max(1,n//24);im=cv2.resize(img,(img.shape[1]//f,img.shape[0]//f),interpolation=cv2.INTER_AREA) if f>1 else img;m=max(3,n//f)|1;k=np.zeros((m,m),np.float32) if dx and dy else None
    if k is None: r=cv2.blur(im,(m,1) if abs(dx)>abs(dy) else (1,m),borderType=cv2.BORDER_REFLECT)
    else: cv2.line(k,(int(m/2-dx/f/2),int(m/2-dy/f/2)),(int(m/2+dx/f/2),int(m/2+dy/f/2)),1.,1);r=cv2.filter2D(im,-1,k/k.sum(),borderType=cv2.BORDER_REFLECT)
    return cv2.resize(r,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_LINEAR) if f>1 else r
def zblur(img,st,n=10,cx=.5,cy=.5):
    """zoomslor i to omgange (grovt, saa fint). Proeverne ligger helt jaevnt, saa der ikke kommer ringe af enkeltbilleder"""
    if st<.004: return img
    h,w=img.shape[:2];s=cv2.resize(img,(w//2,h//2),interpolation=cv2.INTER_AREA)
    def om(s,st,n):
        o=np.zeros_like(s)
        for i in range(n): k=1+st*i/n;M=np.float32([[k,0,(1-k)*cx*w/2],[0,k,(1-k)*cy*h/2]]);o+=cv2.warpAffine(s,M,(w//2,h//2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        return o/n
    s=om(s,st,n);m=min(12,int(round(st*h/4/n/1.8)))
    if m>1: s=om(s,st/n,m)
    return cv2.resize(s,(w,h),interpolation=cv2.INTER_LINEAR)
# ---------- tromlens indre, n x n, daekker +-0,176 m ----------
GR=.168/.176
@functools.lru_cache(None)
def net(n):
    Y,X=np.mgrid[0:n,0:n].astype(np.float32);R=np.hypot(X-n/2+.5,Y-n/2+.5)/(n/2);return X,Y,R,np.clip((GR-R)*n/2,0,1).astype(np.float32),(np.clip((GR-R)/.16,0,1)**.55).astype(np.float32)
_LUTS=((np.arange(65536)/65535.)**2*64).astype(np.float32)
@functools.lru_cache(20)
def seq(q,n):
    f=f'{K}seq/{q}_I.exr'
    if not os.path.exists(f): f=f'{K}seq/{"toej" if q[:4]=="toej" else "tom"}000_I.exr';q='x'+q[:4]
    return cv2.resize(_LUTS[pak(f,'seq_'+q)],(n,n),interpolation=cv2.INTER_CUBIC).clip(0)
def tromle_tom(vinkel,blur=0.,n=640):
    """tom tromle drejet 'vinkel' grader (med uret); 24 rigtige billeder pr. 120 grader"""
    v=vinkel%120.;i=int(round(v/5.))%24;r=v-round(v/5.)*5.;im=seq('tom%03d'%i,n)
    if abs(r)>.05: im=cv2.warpAffine(im,cv2.getRotationMatrix2D((n/2,n/2),-r,1),(n,n),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return rotblur(im,blur) if blur>1 else im
def toej(i,n=640):
    """simuleret toej, billede i (kommatal -> blanding); koerer frem og tilbage, saa det aldrig hopper"""
    i=i%222.;i=222-i if i>111 else i;i=min(111.,max(0.,i));a=int(i);b=min(111,a+1);f=i-a;A=seq('toej%03d'%a,n);return A if f<.02 else cv2.addWeighted(A,1-f,seq('toej%03d'%b,n),f,0)
def trommel(t,base,ev=1.,tint=(1,1,1),vand=None,vfarve=(.35,.62,.72),vtaet=.45,skum=.0,slosh=.05,jo=None,drb=.0,drseed=1,lys=(1,1,1),skumfarve=(1,1,1),skumlys=1.05,efter=None,drdy=0,kant=1.):
    """samler tromle/toej, jordklode, vand, skum og draaber i lineaert lys. vand: hoejde -1 (tom) .. 1 (fuld)"""
    n=base.shape[0];q=n/640.;X_,Y_,RR,GLAS,GSKY=net(n);img=base*(A3(*tint)*ev*A3(*lys))
    if jo:
        jf,ja=jord(n,**jo);cx,cy,R=jo.get('cx',.5)*n,jo.get('cy',.5)*n,jo.get('R',.7)*n/2;sk=np.clip(1-np.hypot(X_-cx-R*.10,Y_-cy-R*.14)/R/1.18,0,1);img*=(1-.88*np.clip(sk*4,0,1))[...,None];img=img*(1-ja[...,None])+jf
    if efter: img=efter(img,n)
    if vand is not None and vand>-1.05:
        yl=n/2-vand*n/2;xs=X_[0]/n-.5;L=yl+n*(slosh*math.sin(2*math.pi*1.05*t)*xs*2+slosh*.35*np.sin(xs*9+t*7.1)+slosh*.18*np.sin(xs*23-t*11.3)+.004*np.sin(xs*47+t*17));d=Y_-L[None,:];under=np.clip(d/2.,0,1)
        ax=(np.sin(Y_*.045/q+t*6.3)*5.5+np.sin(Y_*.11/q+X_*.03/q-t*8.7)*2.4)*under*q;ay=np.sin(X_*.05/q+t*5.1)*3.2*under*q;w=cv2.remap(img,np.clip(X_+ax,0,n-1),np.clip(Y_+ay,0,n-1),cv2.INTER_LINEAR)
        sp=cv2.remap(img,X_+ax*1.6,np.clip(2*L[None,:]-Y_,0,n-1).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);F=np.exp(-np.clip(d,0,None)/(70.*q))*.30*under;dyb=np.clip(d/(n*.9),0,1);tr=np.stack([np.power(max(.02,c),vtaet*(.6+2.2*dyb)) for c in vfarve],-1).astype(np.float32);kau=(stoejflis(t,n)-.5)*.5*under
        w=w*tr*(1+kau)[...,None]+A3(*vfarve)*(vtaet*.055*ev*np.float32(lys).mean())*under[...,None];w=w*(1-F[...,None])+sp*F[...,None];img=img*(1-under[...,None])+w*under[...,None]
        gn=stoej(512,27,3,6);gx_=(np.arange(n)/q*.8).astype(int);gr_=np.clip((np.minimum(gn[70][(gx_+int(t*46))%512],gn[210][(gx_-int(t*31))%512])-.22)*2.3,.04,1.);img+=(np.exp(-((d-1.)/((1.1+1.5*gr_)[None,:]*q))**2)*gr_[None,:]*.72*ev)[...,None]*A3(*lys)*(.5+.5*A3(*vfarve))
        if skum>0: img=skumlag(img,t,d,skum,skumfarve,skumlys*ev,lys,L)
    elif skum>0: img=skumlag(img,t,Y_-n*.95,skum,skumfarve,skumlys*ev,lys,np.full(n,n*.95,np.float32))
    if drb>0: img=draaber(img,drseed,drb,lys=tuple(np.float32(lys)*ev*.8),mx=int(15*q),dy=drdy)
    img*=(GLAS*(1-kant+kant*(.22+.78*GSKY)))[...,None];return img
def stoejflis(t,n):
    a=stoej(512,3,5,4);x=int(t*60)%512;y=int(t*38)%512;b=np.roll(np.roll(a,x,1),y,0);c=np.roll(np.roll(a,-x-90,1),y//2,0);m=cv2.resize(np.minimum(b,c),(640,640))*1.6;return cv2.resize(m,(n,n)) if n!=640 else m
def skumlag(img,t,d,m,fv,st,lys,L):
    """skum paa vandlinjen: d=afstand under vandet i px, m=maengde 0..3"""
    n=img.shape[0];q=n/640.;X_,Y_=net(n)[:2];f=lambda a,sx: np.take(np.take(a,(np.arange(n)/q).astype(int)%512,0),((np.arange(n)/q).astype(int)+sx)%512,1);sx=int(t*22);s1=f(stoej(512,8,4,3),-sx);op=n*(.055+.13*s1)*m;ned=n*(.02+.05*s1)*m;mk=np.clip((op+d)/(14.*q),0,1)*np.clip((ned-d)/(14.*q),0,1);kr=f(stoej(512,12,5,16),sx);mk=np.clip(mk*2.1-kr*.62,0,1);mk=mk*mk*(3-2*mk)
    tk=skumtex();yo=int(L.mean());F=np.take(np.take(tk,((np.arange(n)-yo)*.8/q+4096).astype(int)%1024,0),((np.arange(n))*.8/q+sx*1.0).astype(int)%1024,1);u=np.clip((op+d)/np.maximum(1,op+ned),0,1);bl=cv2.GaussianBlur(s1,(0,0),9*q);hj=np.clip(1+(cv2.Sobel(bl,cv2.CV_32F,0,1,ksize=5)+.6*cv2.Sobel(bl,cv2.CV_32F,1,0,ksize=5))*1.0,.80,1.22);sh=(1.22-.50*u**1.4)*hj;return img*(1-mk[...,None])+(F*sh*mk*st)[...,None]*A3(*fv)*A3(*lys)
@nb.njit(fastmath=True,cache=True)
def _bobler(C_,A_,X,Y,R,FA,LY):
    """maler saebebobler oven paa hinanden: smaa er hvide, store er gennemsigtige med tynd kant, glans og let regnbue"""
    h,w=A_.shape
    for q in range(len(X)):
        r=R[q];stor=min(1.,max(0.,(r-7.)/16.));x0=int(X[q]-r)-1;x1=int(X[q]+r)+2;y0=int(Y[q]-r)-1;y1=int(Y[q]+r)+2
        for i in range(max(0,y0),min(h,y1)):
            for j_ in range(x0,x1):
                j=j_%w;dx=(j_+.5-X[q])/r;dy=(i+.5-Y[q])/r;d2=dx*dx+dy*dy
                if d2>=1.: continue
                ro=math.sqrt(d2);z=math.sqrt(1-d2);kt=min(1.,(1-ro)*r/1.1);b=.80-.17*dy-.06*dx+.10*z
                rand=math.exp(-((1-ro)/.055)**2);inre=math.exp(-((ro-.86)/.07)**2)*max(0.,.45+.75*dy+.2*dx)
                g1=((dx+.40)/.15)**2+((dy+.48)/.11)**2;g2=((dx-.40)/.24)**2+((dy-.52)/.07)**2;gl=math.exp(-g1*g1)+.42*math.exp(-g2)
                c0=b*(1-.38*(1-z)**2);c1=.70-.20*dy-.30*rand+.34*inre;al=((1-stor)*.93+stor*(.13+.60*rand+.36*inre+.75*min(1.,gl)))*kt
                for k in range(3):
                    ir=1.+stor*.10*math.cos(6.283*(ro*2.2+FA[q]+k*.33));v=((1-stor)*c0+stor*c1*ir)*LY[q]+gl*(.55+.75*stor)
                    C_[i,j,k]=C_[i,j,k]*(1-al)+v*al
                A_[i,j]=A_[i,j]*(1-al)+al
SKT=620                                                             # kantens hoejde i skumbilledet
@functools.lru_cache(None)
def skumfront(nr=0):
    """1080 x 3000: skummets kant foroven (SKT px) og taet skum under. Farven er ganget med alfa"""
    f=CA+f'skumfront2_{nr}.npy'
    if not os.path.exists(f):
        h=3000;r=np.random.default_rng(60+nr);x=np.arange(W);a=stoej(512,41+nr,3,3);p=lambda q,s:cv2.GaussianBlur(np.interp((x*s)%511,np.arange(512),a[q])[None,:].astype(np.float32),(0,0),14)[0];top=250+(p(60,.42)-.5)*300+(p(300,1.3)-.5)*130;C_=np.zeros((h,W,3),np.float32);A_=np.zeros((h,W),np.float32)
        Y=np.arange(h,dtype=np.float32)[:,None];b=np.clip((Y-top[None,:]-46)/34.,0,1);C_[:]=(b*.80)[...,None];A_[:]=b;ly=cv2.resize(stoej(512,17+nr,3,6),(h,h),interpolation=cv2.INTER_CUBIC)[:,:W];pf=cv2.GaussianBlur(ly,(0,0),16);pf=np.clip(1+cv2.Sobel(pf,cv2.CV_32F,0,1,ksize=5)*2.2+cv2.Sobel(pf,cv2.CV_32F,1,0,ksize=5)*1.1,.80,1.14)
        Q=[]
        for antal,r0,r1,ind in((70000,2.6,5.5,2),(20000,5.5,10,0),(4300,10,19,-6),(820,19,34,-14),(150,34,62,-20)):
            R_=r.uniform(0,1,antal)**1.5*(r1-r0)+r0;X_=r.uniform(0,W,antal);yk=top[X_.astype(int)%W];n_kant=int(antal*(.10 if r0<10 else .22));Y_=r.uniform(0,1,antal)*(h-yk)+yk+ind+R_*.7;Y_[:n_kant]=(yk+ind+R_*.7+r.exponential(26,antal))[:n_kant];Q.append(np.stack([X_,Y_,R_],1))
        Q=np.concatenate(Q);o=np.argsort(Q[:,2]*.55+r.uniform(0,16,len(Q)));Q=Q[o].astype(np.float32);LY=pf[np.clip(Q[:,1],0,h-1).astype(int),Q[:,0].astype(int)%W].astype(np.float32)
        _bobler(C_,A_,Q[:,0],Q[:,1],Q[:,2],r.uniform(0,1,len(Q)).astype(np.float32),LY);np.save(f,np.dstack([C_,A_]).astype(np.float16))
    return np.load(f).astype(np.float32)
def skumwipe(img,k,t,farve_=(1,1,1),lys=.75,fart=None):
    """skum vaelter op over hele skaermen: k=0 intet, 1=fyldt. To lag med hver sin hoejde; fart = slor i px"""
    if k<=0: return img
    for nr,lag,forsk,d in((1,.80,150,37),(0,1.,0,0)):
        S=skumfront(nr);y0=int(H*(1.06-1.42*k))-int(H*.02)-forsk*(1 if k<1 else 1);r0=max(0,-y0);y=max(0,y0);n=H-y
        if n<=0: continue
        B_=np.zeros((H,W,4),np.float32);m=min(n,S.shape[0]-r0);B_[y:y+m]=S[r0:r0+m]
        if y+m<H: B_[y+m:]=S[-(H-y-m):]
        if d: B_=np.roll(B_,int(d+30*math.sin(t*5)),1)
        if fart: B_=kblur(B_,0,fart)
        sk=cv2.blur(B_[:,:,3],(1,41));sk=np.roll(sk,-34,0);sk[-34:]=1;img=img*(1-.30*np.clip(sk-B_[:,:,3],0,1))[...,None];img=img*(1-B_[:,:,3:])+B_[:,:,:3]*(lys*lag)*A3(*farve_)
    return img
# ---------- vand paa en flade (taarer, straaler, pytter) ud fra en 8-bit maske ----------
def vaadt(img,mask,styrke=9.,lys=(1,1,1),tint=(.93,.96,.97),sl=3.):
    ys,xs=np.where(mask>2)
    if len(ys)==0: return img
    y0,y1,x0,x1=max(0,ys.min()-16),min(img.shape[0],ys.max()+17),max(0,xs.min()-16),min(img.shape[1],xs.max()+17);m=mask[y0:y1,x0:x1].astype(np.float32)/255;h=cv2.GaussianBlur(m,(0,0),sl);h=np.sqrt(np.clip(h,0,1));gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)*styrke*.5;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)*styrke*.5;r=img[y0:y1,x0:x1];Y,X=np.mgrid[0:r.shape[0],0:r.shape[1]].astype(np.float32);b=cv2.remap(r,np.clip(X-gx*5,0,r.shape[1]-1),np.clip(Y-gy*5,0,r.shape[0]-1),cv2.INTER_LINEAR);k=1/np.sqrt(1+(gx*gx+gy*gy)*.5);sp=np.clip((gx*.62+gy*.35+.35)*k,0,1)**9;sk=np.clip(-gx*.5-gy*.2,0,1.2)
    a=np.clip(m*1.6,0,1)[...,None];r[:]=r*(1-a)+(b*A3(*tint)*(1-.42*np.clip(sk,0,1))[...,None]+(sp*1.6)[...,None]*A3(*lys))*a;return img
# ---------- ringe i vand ----------
@nb.njit(fastmath=True,cache=True)
def _ringe(X,Y,G,D,t):
    h,w=X.shape
    for i in range(h):
        for j in range(w):
            ox=0.;oy=0.;g=0.
            for q in range(len(D)):
                a=t-D[q,2]
                if a<=0 or a>2.6: continue
                dx=j-D[q,0];dy=(i-D[q,1])*D[q,4];r=math.sqrt(dx*dx+dy*dy)+1e-3;R=a*D[q,5];s=15.+R*.055;e=(r-R)/s
                if abs(e)>4: continue
                A=D[q,3]*math.exp(-e*e)*math.exp(-a/.42);v=A*math.sin(e*4.4);ox+=v*dx/r;oy+=v*dy/r;g+=v*(-dx*.55-dy*.8)/r
            X[i,j]=j+ox;Y[i,j]=i+oy;G[i,j]=g
def ringe(img,D,t,lys=(1,1,1),mask=None,gl=.030):
    """D: (x,y,tid,styrke,trykning,fart)"""
    D=np.float32([d for d in D if 0<t-d[2]<2.6])
    if len(D)==0: return img
    h,w=img.shape[:2];X=np.empty((h,w),np.float32);Y=np.empty_like(X);G=np.empty_like(X);_ringe(X,Y,G,D,t);o=cv2.remap(img,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);o=o*(1+np.clip(G,-14,14)*.030)[...,None]+(np.clip(G,0,20)*gl)[...,None]*A3(*lys)
    if mask is not None: return img*(1-mask[...,None])+o*mask[...,None]
    return o
def folder(img,n,ids,k=.6,r=22):
    """forstaerker foldernes lys og skygge i toejet"""
    d=uvd(n);m=np.isin(d['nr'],ids)*d['m'];l=img.mean(2)+1e-4;b=cv2.GaussianBlur(l*m,(0,0),r)/(cv2.GaussianBlur(m.astype(np.float32),(0,0),r)+1e-3)+1e-4;g=np.clip(l/b,.4,1.9)**k;img*=(1-m+m*g)[...,None];return img
# ---------- efterbehandling ----------
@functools.lru_cache(None)
def vign(st=.42): Y,X=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot((X-W/2)/(W*.78),(Y-H/2)/(H*.66));return (1-st*np.clip(r-.28,0,1)**1.7)[...,None].astype(np.float32)
@functools.lru_cache(None)
def korn():
    r=np.random.default_rng(9);o=[]
    for i in range(7): a=r.normal(0,1,(H//1+64,W+64)).astype(np.float32);b=cv2.GaussianBlur(a,(0,0),.75);o.append((b/b.std()*.8+a*.25).astype(np.float32))
    return o
def bloom(x,st=.30,gr=.9):
    s=cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA);l=s.max(2);k=np.clip((l-gr)/(l+1e-3),0,1)[...,None];s=np.minimum(s,14.)*k;a=cv2.GaussianBlur(s,(0,0),5);q=cv2.resize(s,(W//16,H//16),interpolation=cv2.INTER_AREA);b=cv2.resize(cv2.GaussianBlur(q,(0,0),7),(W//4,H//4));return x+cv2.resize(a*.62+b*.55,(W,H),interpolation=cv2.INTER_LINEAR)*st
@nb.njit(fastmath=True,cache=True)
def _korn(x,g,oy,ox,a):
    h,w,_=x.shape
    for i in range(h):
        for j in range(w):
            l=.3*x[i,j,0]+.6*x[i,j,1]+.1*x[i,j,2];n=g[i+oy,j+ox]*a*(.45+1.5*l*(1-l)*1.3)
            for c in range(3): x[i,j,c]=min(1.,max(0.,x[i,j,c]+n))
def faerdig(lin_,ev=.35,bl=.30,vg=.42,ca=1.4,kon=1.16,mat=1.14):
    x=bloom(lin_,bl);x*=vign(vg);d=agx(x.astype(np.float32),ev,kon,mat)
    if ca:
        for c,k in((0,1+ca/1000),(2,1-ca/1000)): d[:,:,c]=cv2.warpAffine(d[:,:,c].copy(),np.float32([[k,0,(1-k)*W/2],[0,k,(1-k)*H/2]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return d
def kornpaa(d,i,a=.019): r=rng(i,5);_korn(d,korn()[i%7],int(r.integers(0,60)),int(r.integers(0,60)),a);return d
