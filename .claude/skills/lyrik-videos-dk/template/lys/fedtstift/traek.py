"""rigtigt foto -> pennestrøg: stregtegning (sk_model) -> skelet -> strøg i rækkefølge, som én pen ville tegne dem"""
import cv2,numpy as np,torch,torch.nn as nn,sys,os
from skimage.morphology import skeletonize
M=os.environ.get('MODELLER','../models')
class RB(nn.Module):
    def __init__(s,n): super().__init__(); s.conv_block=nn.Sequential(nn.ReflectionPad2d(1),nn.Conv2d(n,n,3),nn.InstanceNorm2d(n),nn.ReLU(True),nn.ReflectionPad2d(1),nn.Conv2d(n,n,3),nn.InstanceNorm2d(n))
    def forward(s,x): return x+s.conv_block(x)
class G(nn.Module):
    def __init__(s,n=3):
        super().__init__(); N=nn.InstanceNorm2d
        s.model0=nn.Sequential(nn.ReflectionPad2d(3),nn.Conv2d(3,64,7),N(64),nn.ReLU(True))
        m=[];a=64
        for _ in range(2): m+=[nn.Conv2d(a,a*2,3,stride=2,padding=1),N(a*2),nn.ReLU(True)];a*=2
        s.model1=nn.Sequential(*m); s.model2=nn.Sequential(*[RB(a) for _ in range(n)]); m=[]
        for _ in range(2): m+=[nn.ConvTranspose2d(a,a//2,3,stride=2,padding=1,output_padding=1),N(a//2),nn.ReLU(True)];a//=2
        s.model3=nn.Sequential(*m); s.model4=nn.Sequential(nn.ReflectionPad2d(3),nn.Conv2d(64,1,7),nn.Sigmoid())
    def forward(s,x): return s.model4(s.model3(s.model2(s.model1(s.model0(x)))))
_n={}
def linjer(I,model='sk_model.pth',st=1024):
    if model not in _n: g=G(); g.load_state_dict(torch.load(f'{M}/{model}',map_location='cpu')); g.eval(); _n[model]=g
    h,w=I.shape[:2]; k=st/max(h,w); a=cv2.resize(I,(int(w*k)//4*4,int(h*k)//4*4),interpolation=3)[...,::-1].astype(np.float32)/255
    with torch.no_grad(): o=_n[model](torch.from_numpy(a.copy()).permute(2,0,1)[None])[0,0].numpy()
    return 1-o           # 1 = streg
def spor(B,minl=14):
    """binært skelet -> liste af punktrækker; går lige ud i kryds"""
    B=B.copy(); h,w=B.shape; nb=[(-1,0),(0,1),(1,0),(0,-1),(-1,-1),(-1,1),(1,1),(1,-1)]
    K=cv2.filter2D(B.astype(np.uint8),-1,np.ones((3,3),np.uint8),borderType=cv2.BORDER_CONSTANT)*B
    ud=[]
    def gaa(y,x):
        p=[(y,x)]; B[y,x]=0; dr=None
        while 1:
            k=[]
            for dy,dx in nb:
                a,b=y+dy,x+dx
                if 0<=a<h and 0<=b<w and B[a,b]: k.append((a,b))
            if not k: return p
            if len(p)>6: d=np.array(p[-1])-np.array(p[-7]); 
            else: d=np.array(p[-1])-np.array(p[0])
            n=np.linalg.norm(d)
            q=max(k,key=lambda c:(np.dot(d,(c[0]-y,c[1]-x))/(n*np.hypot(c[0]-y,c[1]-x)) if n>0 else 0)); y,x=q; B[y,x]=0; p.append(q)
    for runde in (2,99):          # først fra enderne, så ringene
        Y,X=np.where(B>0)
        for y,x in zip(Y,X):
            if B[y,x] and (runde==99 or K[y,x]==2):
                a=gaa(y,x)
                if runde==99: b=gaa(*a[0]) if 0 else []
                ud.append(a)
    return [np.array(p,np.float32)[:,::-1] for p in ud if len(p)>=minl]
def saml(S,gab=9):
    """binder strøg sammen, når enderne næsten rører og retningen passer (ét gennemløb, de bedste par først)"""
    S=list(S); n=len(S)
    if n<2: return S
    P=np.array([[s[0],s[-1]] for s in S]).reshape(-1,2); R=np.array([[s[0]-s[min(8,len(s)-1)],s[-1]-s[-1-min(8,len(s)-1)]] for s in S]).reshape(-1,2); R/=np.linalg.norm(R,axis=1,keepdims=True)+1e-6
    D=np.hypot(P[:,None,0]-P[None,:,0],P[:,None,1]-P[None,:,1]); C=-(R@R.T); I,J=np.where((D<gab)&(C>.55)); par=sorted((-C[i,j]+.03*D[i,j],i,j) for i,j in zip(I,J) if i<j and i//2!=j//2)
    brugt=set(); nabo={}; rod=list(range(n))
    def find(a):
        while rod[a]!=a: a=rod[a]
        return a
    for _,i,j in par:
        if i in brugt or j in brugt or find(i//2)==find(j//2): continue
        brugt|={i,j}; nabo[i]=j; nabo[j]=i; rod[find(i//2)]=find(j//2)
    ud=[]; set_=set()
    for k in range(n):
        if k in set_ or (2*k in nabo and 2*k+1 in nabo): continue
        e=2*k if 2*k not in nabo else 2*k+1; q=[]          # gå ind ad den frie ende
        while 1:
            m=e//2; set_.add(m); q.append(S[m] if e%2==0 else S[m][::-1]); u=e^1
            if u not in nabo: break
            e=nabo[u]
        ud.append(np.vstack(q))
    return ud
def glat(p,s=2.2):
    if len(p)<5: return p
    r=int(3*s); q=np.pad(p,((r,r),(0,0)),mode='reflect',reflect_type='odd'); k=np.exp(-.5*(np.arange(-r,r+1)/s)**2); k/=k.sum(); return np.stack([np.convolve(q[:,i],k,'valid') for i in (0,1)],1).astype(np.float32)
def raekke(S,start=None,omrids=.35):
    """én pens vej: de længste strøg (omridset) først, og hele tiden videre til det nærmeste"""
    if not S: return S
    L=np.array([len(s) for s in S]); o=np.argsort(-L); n=max(1,int(len(S)*omrids)); ud=[]; p=np.array(start,np.float32) if start is not None else None
    for gr in (list(o[:n]),list(o[n:])):
        while gr:
            if p is None: i=gr[0]; v=0
            else:
                d=[(min(np.linalg.norm(S[g][0]-p),np.linalg.norm(S[g][-1]-p))-.25*len(S[g]),g) for g in gr]; _,i=min(d); v=np.linalg.norm(S[i][-1]-p)<np.linalg.norm(S[i][0]-p)
            gr.remove(i); s=S[i][::-1] if v else S[i]; ud.append(s); p=s[-1]
    return ud
def fra_foto(I,maske=None,graense=.35,st=1024,minl=16,maks=None,model='sk_model.pth',start=None,s=2.2,vaek=0):
    """-> liste af strøg i billedets egne pixels"""
    h,w=I.shape[:2]; o=linjer(I,model,st); k=w/o.shape[1]
    if maske is not None: m=cv2.resize(maske,(o.shape[1],o.shape[0])); o=o*(cv2.dilate(m,np.ones((7,7)))>.4)
    B=skeletonize(cv2.GaussianBlur(o,(0,0),.8)>graense).astype(np.uint8); S=saml(spor(B,6)); S=[q for q in S if len(q)>=minl]; S.sort(key=len,reverse=True); S=S[:maks] if maks else S
    return [glat(q,s)*k+k/2 for q in raekke(S,start)],o
def gem(navn,S): np.savez_compressed(navn,p=np.concatenate(S),n=np.array([len(s) for s in S]))
def hent(navn): z=np.load(navn); return np.split(z['p'],np.cumsum(z['n'])[:-1])
def vis(S,h,w,fil,bund=None):
    A=np.zeros((h,w,3),np.uint8) if bund is None else (bund*.5).astype(np.uint8)
    for i,s in enumerate(S): cv2.polylines(A,[np.round(s*8).astype(np.int32)],False,(40,200,250),max(1,w//500),cv2.LINE_AA,3)
    k=900/max(h,w); cv2.imwrite(fil,cv2.resize(A,None,fx=k,fy=k,interpolation=3))
