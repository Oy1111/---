"""Toej i en tromle, der koerer: egen partikel-simulering (position based dynamics) med stof-afstande, friktion mod vaeg, loeftere og toej-mod-toej."""
import sys,types,numpy as np,numba as nb,random,math,time
sys.path.insert(0,'.')
from toej import moenster,stykke
R0,Y0,Y1=.243,.060,.322;G=.0215
def plag(sp,seed,**k):
    r=random.Random(seed);F,B,_=moenster(g=G,**k);V=[];T=[]
    for sd,K in((0,F),(1,B)):
        P,f,n=stykke(K,G,r);o=len(V);V+=[(x,(0 if (i<n and K[i][1]) else (.006 if sd else -.006)),z) for i,(x,z) in enumerate(P)];T+=[tuple(o+i for i in q) for q in f]
    V=np.array(V);key={};idx=np.zeros(len(V),int);U=[]
    for i,v in enumerate(V):
        q=tuple(np.round(v,4))
        if q not in key: key[q]=len(U);U.append(v)
        idx[i]=key[q]
    T=[tuple(idx[list(t)]) for t in T];return np.array(U),[t for t in T if len(set(t))==3]
def sok(seed):
    # fladt roer i sokkeform
    r=random.Random(seed);pts=[(-.045,0),(.045,0),(.048,-.16),(.13,-.23),(.135,-.29),(.06,-.31),(-.03,-.25),(-.047,-.16)];K=[]
    for i,(a,b) in enumerate(zip(pts,pts[1:]+pts[:1])):
        n=max(2,int(math.dist(a,b)/(G*.72)));K+=[((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n),0 if i==0 else 1) for j in range(n)]
    V=[];T=[]
    for sd in(0,1):
        P,f,n=stykke(K,G*.72,r);o=len(V);V+=[(x,(0 if (i<n and K[i][1]) else (.005 if sd else -.005)),z) for i,(x,z) in enumerate(P)];T+=[tuple(o+i for i in q) for q in f]
    V=np.array(V);key={};idx=np.zeros(len(V),int);U=[]
    for i,v in enumerate(V):
        q=tuple(np.round(v,4))
        if q not in key: key[q]=len(U);U.append(v)
        idx[i]=key[q]
    return np.array(U),[t for t in (tuple(idx[list(t)]) for t in T) if len(set(t))==3]
L=[(plag(0,1,w=.25,l=.60,ae=.18,ab=.09),0),(plag(0,2,w=.24,l=.56,ae=.17,ab=.085),1),(plag(0,3,w=.21,l=.50,ae=.15,ab=.08),2),(sok(4),3)]
X=[];F=[];M=[];o=0;rg=np.random.default_rng(2)
for k,((V,T),m) in enumerate(L):
    # start: kroellet sammen (foldet i zigzag) og lagt inde i tromlen
    c=V-V.mean(0);a=np.array([math.cos(k*2.1),0,math.sin(k*2.1)])*.10;q=c.copy();q[:,0]=.085*np.sin(c[:,0]*26+k)+.015*c[:,0];q[:,2]=.085*np.sin(c[:,2]*23+k*2)+.02*c[:,2];q[:,1]=c[:,1]*2+.05*np.cos(c[:,0]*26+k)+.04*np.cos(c[:,2]*23+2*k)
    X.append((q+a+np.array([0,(Y0+Y1)/2,0]),V));F+=[tuple(o+i for i in t) for t in T];M+=[m]*len(T);o+=len(V)
P=np.vstack([x for x,_ in X]).astype(np.float64);RST=np.vstack([v+np.array([10.*i,0,0]) for i,(_,v) in enumerate(X)]);F=np.array(F);n=len(P)
E=set();opp={}
for t in F:
    for i in range(3):
        a,b=sorted((t[i],t[(i+1)%3]));E.add((a,b));opp.setdefault((a,b),[]).append(t[(i+2)%3])
E=np.array(sorted(E));Bd=np.array([(q[0],q[1]) for q in opp.values() if len(q)==2]);el=np.linalg.norm(RST[E[:,0]]-RST[E[:,1]],axis=1);bl=np.linalg.norm(RST[Bd[:,0]]-RST[Bd[:,1]],axis=1);print(n,'punkter',len(F),'trekanter',len(E),'kanter',flush=True)
naer=[set() for _ in range(n)]
for a,b in E: naer[a].add(b);naer[b].add(a)
nbr=np.full((n,24),-1,np.int64)
for i in range(n):
    s=set(naer[i])
    for j in list(s): s|=naer[j]
    s.discard(i);s=list(s)[:24];nbr[i,:len(s)]=s
@nb.njit(fastmath=True,cache=True)
def trin(P,V,E,el,Bd,bl,nbr,dt,w,ang,it,d0,fr,kb,cs,hd,nx,hoved,naeste):
    n=len(P);Q=P.copy()
    for i in range(n):
        V[i,2]-=9.81*dt
        for k in range(3): V[i,k]*=.9985;P[i,k]+=V[i,k]*dt
    for _ in range(it):
        for e in range(len(E)):
            a,b=E[e,0],E[e,1];dx=P[b,0]-P[a,0];dy=P[b,1]-P[a,1];dz=P[b,2]-P[a,2];l=math.sqrt(dx*dx+dy*dy+dz*dz)+1e-9;c=.5*(l-el[e])/l*(1. if l>el[e] else .6);P[a,0]+=c*dx;P[a,1]+=c*dy;P[a,2]+=c*dz;P[b,0]-=c*dx;P[b,1]-=c*dy;P[b,2]-=c*dz
        for e in range(len(Bd)):
            a,b=Bd[e,0],Bd[e,1];dx=P[b,0]-P[a,0];dy=P[b,1]-P[a,1];dz=P[b,2]-P[a,2];l=math.sqrt(dx*dx+dy*dy+dz*dz)+1e-9;c=.5*kb*(l-bl[e])/l;P[a,0]+=c*dx;P[a,1]+=c*dy;P[a,2]+=c*dz;P[b,0]-=c*dx;P[b,1]-=c*dy;P[b,2]-=c*dz
    # toej mod toej: rumligt gitter
    hoved[:]=-1
    for i in range(n):
        a=min(nx-1,max(0,int((P[i,0]+.3)/cs)));b=min(nx-1,max(0,int((P[i,1]+.1)/cs)));c=min(nx-1,max(0,int((P[i,2]+.3)/cs)));h=(a*nx+b)*nx+c;naeste[i]=hoved[h];hoved[h]=i
    for i in range(n):
        a=min(nx-1,max(0,int((P[i,0]+.3)/cs)));b=min(nx-1,max(0,int((P[i,1]+.1)/cs)));c=min(nx-1,max(0,int((P[i,2]+.3)/cs)))
        for aa in range(max(0,a-1),min(nx,a+2)):
            for bb in range(max(0,b-1),min(nx,b+2)):
                for cc in range(max(0,c-1),min(nx,c+2)):
                    j=hoved[(aa*nx+bb)*nx+cc]
                    while j>=0:
                        if j>i:
                            dx=P[j,0]-P[i,0];dy=P[j,1]-P[i,1];dz=P[j,2]-P[i,2];d=dx*dx+dy*dy+dz*dz
                            if d<d0*d0:
                                ok=True
                                for q in range(24):
                                    if nbr[i,q]==j: ok=False;break
                                    if nbr[i,q]<0: break
                                if ok:
                                    d=math.sqrt(d)+1e-9;s=.5*(d0-d)/d*.8;P[i,0]-=s*dx;P[i,1]-=s*dy;P[i,2]-=s*dz;P[j,0]+=s*dx;P[j,1]+=s*dy;P[j,2]+=s*dz
                        j=naeste[j]
    # tromlens vaeg, loeftere og ender
    for i in range(n):
        x,z=P[i,0],P[i,2];r=math.sqrt(x*x+z*z)+1e-9;th=math.atan2(z,x)-ang;h=0.
        for q in range(3):
            d=(th-q*2.0943951+math.pi)%(2*math.pi)-math.pi;h=max(h,hd*math.exp(-(d/.15)**2))
        rm=.243-.004-h
        if r>rm:
            nxx,nz=x/r,z/r;P[i,0]=nxx*rm;P[i,2]=nz*rm;tx,tz=-nz,nxx;vt=((P[i,0]-Q[i,0])*tx+(P[i,2]-Q[i,2])*tz);mv=w*rm*dt-vt;P[i,0]+=tx*mv*fr;P[i,2]+=tz*mv*fr;P[i,1]+=(Q[i,1]-P[i,1])*fr*.7
        if P[i,1]<.056: P[i,1]=.056
        if P[i,1]>.316: P[i,1]=.316;P[i,0]+=(Q[i,0]-P[i,0])*.15;P[i,2]+=(Q[i,2]-P[i,2])*.15
    for i in range(n):
        for k in range(3):
            V[i,k]=(P[i,k]-Q[i,k])/dt
            if V[i,k]>4.: V[i,k]=4.
            if V[i,k]<-4.: V[i,k]=-4.
def main(NF=150,forvarm=70,sub=10,w=-4.9):
    global P
    V=np.zeros_like(P);cs=.0145;nx=48;hoved=np.empty(nx**3,np.int64);naeste=np.empty(n,np.int64);ud=[];an=[];t=time.time();ang=0.;dt=1/30/sub
    for f in range(-forvarm,NF):
        ww=w*min(1,(f+forvarm)/40)
        for s in range(sub): ang+=ww*dt;trin(P,V,E,el,Bd,bl,nbr,dt,ww,ang,7 if f>-60 else 12,.0135,.55,.10,cs,.040,nx,hoved,naeste)
        if f>=0: ud.append(P.astype(np.float32).copy());an.append(ang)
        if f%50==0: print(f,'%.1fs'%(time.time()-t),'maks straek %.2f'%(np.max(np.linalg.norm(P[E[:,0]]-P[E[:,1]],axis=1)/el)),flush=True)
    np.savez_compressed('../tumle.npz',P=np.array(ud),F=F.astype(np.int32),M=np.array(M,np.int32),ang=np.array(an))
if __name__=='__main__': main()
