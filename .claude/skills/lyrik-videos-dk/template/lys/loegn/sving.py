"""NÅLENE TEGNER ET FOTO: hver lodret streg svinger mere, jo mørkere fotoet er. plade(G, w, h, ...) -> dækning 0-1 i opløsning r"""
import numpy as np, cv2
f32=np.float32
def toner(I,lo=2,hi=98,gamma=1.,lokal=2.2):
    """foto -> mørke 0-1 (1 = sort), med lokal kontrast så ansigtet kan læses"""
    g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY) if I.ndim==3 else I
    if lokal: g=cv2.createCLAHE(lokal,(6,6)).apply(g)
    g=g.astype(f32); a,b=np.percentile(g,(lo,hi)); return np.clip(1-(g-a)/(b-a),0,1)**gamma
def plade(D,w,h,dx=8.,r=2.,maske=None,tyk=(.0,3.3),amp=.46,boelge=6.6,ujaevn=.35,seed=3,kant=60):
    """D = mørke 0-1 (vilkårlig størrelse). w,h = størrelse på papiret i px. r = pixels pr. papir-px"""
    H,W=int(h*r),int(w*r); D=cv2.resize(D,(W,H),interpolation=cv2.INTER_AREA if D.shape[1]>W else cv2.INTER_CUBIC).astype(f32); M=np.ones((H,W),f32) if maske is None else np.clip(cv2.resize(maske.astype(f32),(W,H),interpolation=cv2.INTER_AREA),0,1)
    n=int(w/dx); xj=(np.arange(n)+.5)*dx; ix=np.clip((xj*r).astype(int),0,W-1); B=cv2.blur(D*M,(max(1,int(dx*r*.8)),max(1,int(2.2*r)))); d=B[:,ix]; m=cv2.blur(M,(max(1,int(dx*r)),3))[:,ix]                                            # mørket langs hver streg (H,n)
    R=np.random.default_rng(seed); y=np.arange(H)/r; N=cv2.GaussianBlur(R.standard_normal((H,n)).astype(f32),(1,0),0,sigmaY=14*r) if False else cv2.resize(R.standard_normal((max(4,int(h/26)),n)).astype(f32),(n,H),interpolation=cv2.INTER_CUBIC)
    fase=2*np.pi*(y[:,None]/boelge+R.random(n)[None])+N*ujaevn*2; t=tyk[0]+(tyk[1]-tyk[0])*np.clip(d*1.08-.05,0,1)**.75; t*=m; A=amp*dx*np.clip(d*1.15-.08,0,1)**.9; xc=xj[None]+A*np.sin(fase)
    s=2*np.pi/boelge*A*np.cos(fase); t=np.minimum(t*np.sqrt(1+.35*s*s),dx*1.25)
    j=np.clip((np.arange(W)/r/dx).astype(int),0,n-1); X=(np.arange(W)+.5)/r; O=np.zeros((H,W),f32)
    for k in (-1,0,1): q=np.clip(j+k,0,n-1); O=np.maximum(O,np.clip((t[:,q]/2-np.abs(X[None]-xc[:,q]))*r+.5,0,1)*np.clip(t[:,q]*r/1.2,0,1))
    return O
if __name__=='__main__':
    Y='../foto/yt/'; T=[('kenti_0',(300,20,1130,700)),('udenfor_0',(330,20,980,640)),('kenti_2',(330,60,1050,700)),('inter_0',(250,0,1050,640)),('udenfor_1',(720,130,1100,560))]; U=[]
    for n,(x0,y0,x1,y1) in T:
        I=cv2.imread(Y+n+'.jpg')[y0:y1,x0:x1]; w=900; h=int(w*(y1-y0)/(x1-x0)); P=plade(toner(I),w,h,r=1.); P2=plade(toner(I),w,h,dx=10,r=1.); q=np.full((820,1840,3),0,np.uint8); J=cv2.resize(I,(300,int(300*h/w))); a=(np.array([.76,.86,.90])*255)
        for i,p in enumerate((P,P2)): p=p[:820]; q[:p.shape[0],i*920:i*920+900]=(a*(1-p[...,None])+np.array([18,24,22])*p[...,None]).astype(np.uint8)
        q[:J.shape[0],1540:1840]=J; U.append(q)
    cv2.imwrite('sving.jpg',np.vstack(U),[1,90])
