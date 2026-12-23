"""et sted paa isen: samler tryk, ord, revner, stoev, rekvisitter og lys til ét billede"""
from ting import *
from ting import _o1,_o4,_plus,_skyg,_korn,_xy60,_op,_net,_xy,_cos
BEAT=2.125/4
def puls(t,b=BEAT,d=.13): q=(t%b);return math.exp(-q/d)
def ryst(t,S,f=17.):
    """S: [(tid,styrke)] -> (x,y,rul) i meter/grader"""
    x=y=r=0.
    for i,(T,s) in enumerate(S):
        d=t-T
        if 0<=d<.55: e=s*math.exp(-d/.10);x+=e*math.sin(d*f*6.28+i*1.7)*.010;y+=e*math.cos(d*f*5.1+i)*.014;r+=e*math.sin(d*f*4.3+i*2.)*.55
    return x,y,r
def kam_(t,x,y,z,pit,yaw=0.,rul=0.,f=1500.,S=(),uro=1.,slag=1.):
    """kamera med haandholdt uro, rystelser og et lille stoed paa hvert slag"""
    a,b,c=ryst(t,S);u=uro*.004;x+=a+u*(math.sin(t*1.7)+.6*math.sin(t*2.9+1));y+=b+u*(math.sin(t*1.3+2)+.5*math.sin(t*3.3));rul+=c+uro*.18*math.sin(t*1.1+.6);return Kam(x,y,z,pit+uro*.12*math.sin(t*1.9+1),yaw,rul,f*(1+.010*slag*puls(t)))
@functools.lru_cache(None)
def aarer():
    """store hvide aarer dybt i soeis"""
    from scipy.spatial import cKDTree
    n=1536;r=np.random.default_rng(12);P=r.random((26,2))*n;Q=np.concatenate([P+[i*n,j*n] for i in(-1,0,1) for j in(-1,0,1)]);Y,X=np.mgrid[0:n,0:n].astype(np.float32);w,v=[(stoej(n,n/5,s,4)-.5)*110 for s in(3,4)];D,_=cKDTree(Q).query(np.stack([X+w,Y+v],-1).reshape(-1,2),2,workers=2);d=(D[:,1]-D[:,0]).reshape(n,n);g=stoej(n,n/4,7,3);a=np.exp(-(d/2.4)**2)*np.clip(g*1.7-.45,0,1)+.22*np.exp(-(d/26)**2)*np.clip(g*1.6-.6,0,1)*stoej(n,40,9,3);return Flise(np.clip(a,0,1).astype(np.float32),2.6)
@nb.njit(fastmath=True,cache=True)
def _boble(I,X,Y,R,A):
    h,w,_=I.shape
    for q in range(len(X)):
        s=R[q];x0=int(X[q]-s-2);x1=int(X[q]+s+3);y0=int(Y[q]-s-2);y1=int(Y[q]+s+3)
        if x1<0 or y1<0 or x0>=w or y0>=h: continue
        for i in range(max(0,y0),min(h,y1)):
            for j in range(max(0,x0),min(w,x1)):
                d=math.sqrt((j+.5-X[q])**2+(i+.5-Y[q])**2)/s
                if d<1.08:
                    a=min(1.,max(0.,(1.04-d)*s*.5));k=A[q]*a*(.34+.66*d**5)
                    for c in range(3): I[i,j,c]+=((.62+.12*c)-I[i,j,c])*k
def bobler(P,kam,n=46,seed=1,st=1.,om=(0,.1,1.),al=.5,dyb=(.06,.55)):
    """fastfrosne luftbobler i stabler, dybt nede"""
    r=np.random.default_rng(seed);X,Y,R,A=[],[],[],[]
    for i in range(n):
        x,y=om[0]+r.normal(0,.5)*om[2],om[1]+r.normal(0,.6)*om[2];s=abs(r.normal(0,1))**1.4*.022*st+.004;z0=r.uniform(*dyb);m=r.integers(1,5)
        for k in range(m): z=z0+k*.045;a,b=kam.pkt(x+r.normal(0,.004),y+r.normal(0,.004),-z);X.append(a);Y.append(b);R.append(max(.8,s*r.uniform(.6,1.1)*kam.maal(x,y,-z)));A.append(al*r.uniform(.4,1)*math.exp(-z*1.6))
    o=np.argsort([-q for q in A])[::-1];_boble(P,*[np.array(q,float)[o] for q in(X,Y,R,A)])
@functools.lru_cache(40)
def ring(w=.05,n=900): Y,X=np.mgrid[0:n,0:n].astype(np.float32);R=np.hypot(X-n/2+.5,Y-n/2+.5)/(n/2-4);return Tx(np.clip((1-R)*n/2+.5,0,1)*np.clip((R-(1-w))*n/2+.5,0,1),r=n/2-4)
class Sted:
    def __init__(s,kam,t,sort=True,ox=0.,oy=0.,bund=None,aar=.16,bob=0,seed=1):
        s.k,s.t,s.sort,s.ox,s.oy=kam,t,sort,ox,oy;b=bund if bund is not None else (.0045,.0065,.009) if sort else (.74,.78,.82);s.P=np.empty((H,W,3),np.float32);s.P[:]=b;s.o=[];s.rv=None;s.L=None;s.kn=dict(hz=.022 if sort else .07,rid=.80,pud=.42 if sort else .30,fnug=.60,rvk=0.);s.farve=HVID if sort else (.012,.014,.018)
        if aar: a=aarer().se(kam.plan(-.16),ox*.8+.2,oy*.8);_o1(s.P,a.astype(np.float32),*((.50,.62,.74) if sort else (.60,.66,.72)),aar if sort else aar*1.6)
        if bob: bobler(s.P,kam,bob,seed,al=.42 if sort else .25)
    # ---- i isen ----
    def tryk(s,tx,x,y,h,rot=0.,farve=None,al=1.,**k): tryk(s.P,s.k,tx,x,y,h,rot,farve or (None if tx.m[0].ndim==3 else s.farve),al,**k)
    def baand(s,y,b,farve=BLAA,al=1.,x=0.,L=8.): t_=firkant(400,60);s.tryk(t_,x,y,b,0,farve,al) if 0 else t_.paa(s.P,s.k.plan(-.035)@np.array([[L/400,0,x-L/2-t_.w/400*L*0-(t_.w-400)/2*L/400],[0,-b/60,y+b/2+(t_.h-60)/2*b/60],[0,0,1.]]),farve,al)
    def ring(s,x,y,r,w=.05,farve=None,al=1.): q=ring(round(w/r,3));s.tryk(q,x,y,2*r*q.h/(2*q.r),0,farve or s.farve,al)
    def skive(s,x,y,r,farve=BLAA,al=1.): q=skive(900);s.tryk(q,x,y,2*r*q.h/(2*q.r),0,farve,al)
    def foto(s,n,x,y,h,al=1.,rot=0.,flip=False,**k):
        tx=foto(n,**k);A=pl(tx,x,y,h,rot,0,None,flip);tx.paa(s.P,s.k.plan(-.045)@A,None,al)
    # ---- ord ----
    def ord(s,tx,x,y,h,T,farve=None,rot=0.,vis=None,just=0,stoev_=1.,fra=.17,z0=.85,svag=.13,al=1.,lys=1.):
        if isinstance(tx,str): tx=ordtx(tx)
        f=farve or s.farve;ord_(None,s.P,s.k,s.t,T,tx,x,y,h,f,rot,1.,fra,z0,just,svag,vis);w=h*tx.br
        def g(I):
            ord_(I,None,s.k,s.t,T,tx,x,y,h,f if s.sort or farve else (.05,.055,.065),rot,lys,fra,z0,just)
            if stoev_ and 0<=s.t-T<.7: xm=x if not just else x+w/2 if just<0 else x-w/2;stoev(I,s.k,s.t,T,xm,y-h*.35,int(120*stoev_),int(T*97)%997,.55+.5*w,w*.32,.7,None,.0026)
        s.o.append(g)
    def linje(s,W_,x,y,h,bred_=None,rot=0.,vis=None,mel=.30,just=0,**k):
        """W_: [(ord,tid[,farve])] paa én raekke. x,y: midten. bred_: hoejst saa bred"""
        T=[ordtx(q[0]) for q in W_];g=mel*h;b=sum(q.br*h for q in T)+g*(len(T)-1)
        if bred_ and b>bred_: f=bred_/b;h*=f;g*=f;b=bred_
        x0=x-b/2 if just==0 else x if just<0 else x-b;c,q_=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        for q,tx in zip(W_,T): xm=x0+tx.br*h/2-(x if rot else 0);s.ord(tx,(x+xm*c) if rot else xm,y+(xm*q_ if rot else 0),h,q[1],q[2] if len(q)>2 else None,rot,vis,**k);x0+=tx.br*h+g
        return h
    # ---- revner og lys ----
    def revne(s,x,y,R,T,seed=1,hel=(.45,1.05),fart=.10,st=1.):
        d=s.t-T
        if d<=0 or d>hel[1]: return
        r=rev(s.k,x,y,R,min(1.,d/fart)**.7,seed,seed*37.,eio(lin(d,*hel)))
        if r is None: return
        s.rv=(r[0]*st,r[1]) if s.rv is None else (np.maximum(s.rv[0],r[0]*st),s.rv[1]+r[1]);s.kn['rvk']=max(s.kn['rvk'],9.*st*(1-eio(lin(d,*hel)))*(1+1.6*math.exp(-d/.09)))
    def lys(s,P,grund=.10): s.L=lysplet(s.k,P,grund)
    # ---- oven paa isen ----
    def efter(s,f): s.o.append(f)
    def puck(s,*a,**k): s.o.append(lambda I:puck(I,s.k,*a,**k))
    def stoev(s,T,x,y,n=160,**k): s.o.append(lambda I:stoev(I,s.k,s.t,T,x,y,n,**k))
    def ud(s,**k):
        I=isflade(s.k,s.P,s.L if s.L is not None else lysplet(s.k,[(0,.1,.75,1.2)],.12),ox=s.ox,oy=s.oy,rv=s.rv,**{**s.kn,**k})
        for f in s.o: f(I)
        return I
# ---------- sidelaens pisk ----------
def pisk(A,kA,B,kB,p,vej=1,afst=1.7):
    """kameraet flyver sidelaens fra A til B hen over isen. p 0..1"""
    k=eio(p) if 0 else (4*p**3 if p<.5 else 1-4*(1-p)**3);v=(12*p*p if p<.5 else 12*(1-p)**2);o=np.empty_like(A);k=float(np.clip(k,0,1));dA=-vej*k*W*1.0;dB=dA+vej*W;S=np.zeros_like(A)
    M=np.float32([[1,0,dA],[0,1,0]]);o=cv2.warpAffine(A,M,(W,H),borderMode=cv2.BORDER_REPLICATE);b=cv2.warpAffine(B,np.float32([[1,0,dB],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REPLICATE);x=np.arange(W,dtype=np.float32);kant=(W+dA) if vej>0 else (dA);m=np.clip((x-kant)/60+.5,0,1) if vej>0 else np.clip((kant-x)/60+.5,0,1);o=o*(1-m[None,:,None])+b*m[None,:,None];L=int(v*W*.055);return cv2.blur(cv2.blur(o,(L|1,1)),(max(1,L//2)|1,1)) if L>2 else o
