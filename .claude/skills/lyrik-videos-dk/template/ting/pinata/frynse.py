"""Piñataen: en papkasse i en hvilken som helst form, beklaedt med tusindvis af crepepapirstrimler.
Hver strimmel har sit eget sted i rummet (x hoejre, y ned, z mod kameraet), sin egen normal og sin egen farve, saa den kan dreje om snoren, svaje, faa slag og gaa i stykker."""
from .motor import *
# ---------- strimlerne tegnes en ad gangen, bagerst foerst
@functools.lru_cache(None)
def _crepe():
    r=np.random.default_rng(9); a=r.standard_normal((256,64)).astype(f32); a=cv2.GaussianBlur(a,(0,0),sigmaX=5.,sigmaY=.9); b=cv2.GaussianBlur(r.standard_normal((256,64)).astype(f32),(0,0),sigmaX=1.2,sigmaY=14.); a=a/a.std()*.075+b/b.std()*.055; return (1+a).astype(f32)
@njit(fastmath=True,cache=True)
def _strim(B,P,TEX,sx,sy,ss):
    """P: (n,16) x0 y0 dx dy bue L w0 w1 r g b lys0 lys1 froe art ao.  art 0 = strimmel, 1 = pap (flad flise)"""
    h,w,_=B.shape
    for i in range(P.shape[0]):
        x0,y0,dx,dy,bu,L,w0,w1,r,g,b,l0,l1,fr,art,ao=P[i]
        if L<.4: continue
        nx,ny=-dy,dx; wm=max(w0,w1)*.5+1.; bx,by=x0+dx*L+nx*bu*.5*L,y0+dy*L+ny*bu*.5*L; mx,my=x0+dx*L*.5+nx*bu*.125*L,y0+dy*L*.5+ny*bu*.125*L
        ex=wm+1.; X0=min(x0,bx,mx)-ex; X1=max(x0,bx,mx)+ex; Y0=min(y0,by,my)-ex; Y1=max(y0,by,my)+ex
        if X1<-9 or Y1<-9 or X0>w+9 or Y0>h+9: continue
        s0=int(fr*251.); s1=int(fr*7919.)
        # skyggen paa det, der ligger under
        if ss>0 and art<.5:
            for y in range(max(0,int(Y0+sy)),min(h,int(Y1+sy)+2)):
                for x in range(max(0,int(X0+sx)),min(w,int(X1+sx)+2)):
                    if B[y,x,3]<=0: continue
                    rx=x+.5-x0-sx; ry=y+.5-y0-sy; v=(rx*dx+ry*dy)/L
                    if v<.15 or v>1.12: continue
                    u=abs((rx*nx+ry*ny)-.5*bu*L*v*v); q=w0+(w1-w0)*v; c=(q*.5+1.6-u)/3.2
                    if c<=0: continue
                    if c>1: c=1.
                    e=(1.12-v)*8.
                    if e<1: c*=e
                    c=1-c*ss; B[y,x,0]*=c; B[y,x,1]*=c; B[y,x,2]*=c
        for y in range(max(0,int(Y0)),min(h,int(Y1)+2)):
            for x in range(max(0,int(X0)),min(w,int(X1)+2)):
                rx=x+.5-x0; ry=y+.5-y0; v=(rx*dx+ry*dy)/L
                if v<-.1 or v>1.1: continue
                u=(rx*nx+ry*ny)-.5*bu*L*v*v; q=(w0+(w1-w0)*v)*.5; a=q-abs(u)+.5
                if a<=0: continue
                if a>1: a=1.
                e=v*L+.5
                if e<=0: continue
                if e<1: a*=e
                e=(1-v)*L+.5+(u*.35 if (s1&1) else -u*.35)
                if e<=0: continue
                if e<1: a*=e
                if art<.5:
                    k=u/q if q>.01 else 0.; vv=v if v>0 else 0.
                    s=(vv-.18)/.62; s=0. if s<0 else (1. if s>1 else s); s=ao+(1-ao)*s*s*(3-2*s)
                    li=(l0+(l1-l0)*vv)*s*(1-.22*k*k)*(1+.10*k*(1 if (s1&2) else -1))*TEX[(int(v*L*1.6)+s0)&255,(int(u*2.2)+32+s1)&63]
                else: li=l0*TEX[(int(ry)+s0)&255,(int(rx)+s1)&63]
                z=1-a; B[y,x,0]=B[y,x,0]*z+r*li*a; B[y,x,1]=B[y,x,1]*z+g*li*a; B[y,x,2]=B[y,x,2]*z+b*li*a; B[y,x,3]=B[y,x,3]*z+a
# ---------- formen
KRAFT=np.array(hexf('#b98a55'),f32); AVIS=np.array(hexf('#cfc7b4'),f32)
class Form:
    """RGBA-billede (sRGB, ikke forudganget, 1 pixel = 1 enhed/op) -> strimler og pap. midten af billedet er (0,0).
    D tykkelse, raekke/strim maal paa frynserne, pude hvor meget fladen buer ud, side farve paa siderne (None = samme som kanten)"""
    def __init__(s,im,D=90,raekke=17.,strim=6.6,lang=1.95,pude=0.,op=1.,side=None,seed=1,vari=.10,loeft=.38,bund=.42,bag=True,baand=None,bh=2,over=None):
        r=np.random.default_rng(seed); A=(im[...,3]>.5); C=np.maximum(til_lin(im[...,:3]),.012); h,w=A.shape
        if baand is not None:                                                    # regnbuestriber, bh raekker i hver; hvor 'over' er udfyldt, beholdes billedets egne farver (oejne, sele)
            q=np.array([hexf(z) for z in baand],f32); C2=np.repeat(q[(np.arange(h)/op/raekke/bh).astype(int)%len(q)][:,None],w,1); C=np.where(over[...,None]>.5,C,C2) if over is not None else C2
        s.w,s.h=w/op,h/op; s.D=D; s.raekke=raekke; s.strim=strim; s.A=A; s.op=op
        up=np.zeros((h,w),np.int32)                                             # hvor langt der er op til kanten
        for y in range(h): up[y]=np.where(A[y],(up[y-1]+1) if y else 1,0)
        d=cv2.distanceTransform(np.pad(A,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]/op; s.d=d
        if pude>0: R_=min(d.max(),pude*3.); q=np.clip(d/R_,0,1); Z=pude*np.sqrt(1-(1-q)**2); Z=cv2.GaussianBlur(Z.astype(f32),(0,0),3*op); gy,gx=np.gradient(Z*op)
        else: Z=np.zeros_like(d); gx=gy=Z
        cx,cy=w/op/2,h/op/2; E=[]                                                # x y z nx ny nz  farve3  L w lift type raekke froe
        def paa(x,y): i=np.clip((y*op).astype(int),0,h-1); j=np.clip((x*op).astype(int),0,w-1); return i,j
        nr=int(math.ceil(s.h/raekke))+2; L=raekke*lang
        for k in range(-2,nr):
            y0=k*raekke; yc=y0+1.42*raekke
            if yc<0 or yc>=s.h: continue
            xs=np.arange(0,s.w,strim*.86); xs=xs+r.uniform(-.28,.28,len(xs))*strim; xs=xs[(xs>=0)&(xs<s.w)]; i,j=paa(xs,np.full(len(xs),yc)); ok=A[i,j]; xs,i,j=xs[ok],i[ok],j[ok]
            if not len(xs): continue
            top=yc-(up[i,j]-1)/op; yr=np.maximum(y0+r.uniform(-.10,.10,len(xs))*raekke,top); sl=y0+L*(1+r.uniform(-.13,.13,len(xs))); n=np.stack([-gx[i,j],-gy[i,j],np.ones(len(xs))],1); n/=np.linalg.norm(n,axis=1,keepdims=True)
            f=C[i,j]*np.exp(r.normal(0,vari,(len(xs),1)))*(1+r.normal(0,.03,(len(xs),3)))
            m=len(xs); E.append(np.column_stack([xs-cx,yr-cy,D/2+Z[i,j],n,f,np.maximum(sl-yr,4.),np.full(m,strim*1.10)*r.uniform(.86,1.14,m),loeft+r.normal(0,.13,m),np.zeros(m),np.full(m,k),r.random(m)]))
            if bag: E.append(np.column_stack([xs-cx,yr-cy,np.full(m,-D/2),np.tile([0,0,-1.],(m,1)),f*.9,np.maximum(sl-yr,4.),np.full(m,strim*1.12),loeft+r.normal(0,.13,m),np.zeros(m),np.full(m,k),r.random(m)]))
        # siderne: hele vejen langs kanten, taet nok til at der aldrig er huller
        K,_=cv2.findContours(np.pad(A,2).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); nz=max(1,int(round(D/(strim*.92))))
        for q in K:
            P=q[:,0,:].astype(np.float64)-2
            if len(P)<12: continue
            g=np.array([.06,.12,.18,.28,.18,.12,.06]); P=np.stack([np.convolve(np.r_[P[-3:,u],P[:,u],P[:3,u]],g,'valid') for u in (0,1)],1)/op; T=np.roll(P,-3,0)-np.roll(P,3,0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; nn=np.stack([T[:,1],-T[:,0]],1); m0=len(P)//7; pr=P[::max(1,m0)]+nn[::max(1,m0)]*4; ii=np.clip((pr[:,1]*op).astype(int),0,h-1); jj=np.clip((pr[:,0]*op).astype(int),0,w-1)
            if A[ii,jj].mean()>.5: nn=-nn
            u=np.cumsum(np.maximum(np.abs(T[:,0])/(strim*.95),np.abs(T[:,1])/(raekke*.72))/op); i0=np.unique(np.searchsorted(u,np.arange(.5,u[-1],1.)).clip(0,len(P)-1)); P,nn=P[i0],nn[i0]; m=len(P)
            pi_=P-nn*max(4.,strim*.8); ii=np.clip((pi_[:,1]*op).astype(int),0,h-1); jj=np.clip((pi_[:,0]*op).astype(int),0,w-1); ok=A[ii,jj]; f0=np.where(ok[:,None],C[ii,jj],C[np.clip((P[:,1]*op).astype(int),0,h-1),np.clip((P[:,0]*op).astype(int),0,w-1)]) if side is None else np.tile(np.array(side,f32),(m,1))
            zz=np.linspace(-D/2+strim*.4,D/2-strim*.4,nz); Z_=np.repeat(zz[None],m,0)+r.uniform(-.25,.25,(m,nz))*strim; X_=np.repeat(P[:,:1],nz,1); Y_=np.repeat(P[:,1:],nz,1)+r.uniform(-.35,.05,(m,nz))*raekke; LL=raekke*np.where(nn[:,1]>.45,.55,np.where(nn[:,1]<-.6,.9,1.5))[:,None]*(1+r.uniform(-.13,.13,(m,nz))); M=m*nz
            E.append(np.column_stack([X_.ravel()-cx,Y_.ravel()-cy,Z_.ravel(),np.repeat(nn,nz,0),np.zeros(M),np.repeat(f0,nz,0)*np.exp(r.normal(0,vari,(M,1)))*.96,LL.ravel(),np.full(M,strim*1.15),loeft*.6+r.normal(0,.10,M),np.zeros(M),np.floor(Y_.ravel()/raekke),r.random(M)]))
        # pappet under: flade fliser, for og bag
        t=max(6.,strim*1.25); yy=np.arange(t/2,s.h,t); xx=np.arange(t/2,s.w,t); X,Y=np.meshgrid(xx,yy); X,Y=X.ravel(),Y.ravel(); i,j=paa(X,Y); ok=A[i,j]; X,Y,i,j=X[ok],Y[ok],i[ok],j[ok]; m=len(X); s.t=t
        fl=lambda z,nz_,f,ty:np.column_stack([X-cx,Y-cy-t*.55,z,np.zeros(m),np.zeros(m),np.full(m,nz_),f,np.full(m,t*1.12),np.full(m,t*1.12),np.zeros(m),np.full(m,ty),np.floor(Y/raekke)-1.5,r.random(m)])
        n_=stoej(256,3)[(Y*.7).astype(int)%256,(X*.7).astype(int)%256][:,None]
        E.append(fl(D/2+Z[i,j]-2.,1.,C[i,j]*bund,1)); E.append(fl(np.full(m,-D/2+1.),-1.,C[i,j]*bund,1)); E.append(fl(D/2+Z[i,j]-4.,-1.,KRAFT*(.75+.5*n_),2)); E.append(fl(np.full(m,-D/2+3.),1.,KRAFT*(.55+.5*n_),2))
        s.E=np.concatenate(E).astype(np.float64); s.n=len(s.E); s.fr=np.zeros(s.n,int); s.C=[np.zeros(3)]; s.lagt=None
    def knus(s,n=18,seed=3,om=(0,0)):
        """deler formen i n stykker, mindst taettest paa slaget"""
        r=np.random.default_rng(seed); y,x=np.nonzero(s.A[::4,::4]); i=r.choice(len(x),min(n*14,len(x)),replace=False); P=np.stack([x[i]*4/s.op-s.w/2,y[i]*4/s.op-s.h/2],1); V=[P[np.argmin(np.hypot(P[:,0]-om[0],P[:,1]-om[1]))]]
        while len(V)<n: q=np.min([np.hypot(P[:,0]-v[0],P[:,1]-v[1])/(60+.55*math.hypot(v[0]-om[0],v[1]-om[1])) for v in V],0); V.append(P[np.argmax(q*r.uniform(.6,1,len(q)))])
        V=np.array(V); X=s.E[:,0]+18*np.sin(s.E[:,1]*.045); Y=s.E[:,1]+18*np.sin(s.E[:,0]*.052); fr=np.argmin((X[:,None]-V[None,:,0])**2+(Y[:,None]-V[None,:,1])**2,1); fr=fr*2+(s.E[:,2]<0)      # for- og bagside hver for sig
        s.fr=fr; s.C=[s.E[fr==k][:,:3].mean(0) if (fr==k).any() else np.zeros(3) for k in range(2*n)]; s.antal=np.array([(fr==k).sum() for k in range(2*n)]); s.V=V; return s
def rot(th=0.,nik=0.,rul=0.):
    """drejning om snoren, nik frem/tilbage, rul i billedets plan (radianer)"""
    c,s=math.cos(th),math.sin(th); Ry=np.array([[c,0,s],[0,1,0],[-s,0,c]]); c,s=math.cos(nik),math.sin(nik); Rx=np.array([[1,0,0],[0,c,-s],[0,s,c]]); c,s=math.cos(rul),math.sin(rul); Rz=np.array([[c,-s,0],[s,c,0],[0,0,1]]); return Rz@Rx@Ry
SOL=np.array([-.46,-.62,.63]); SOL/=np.linalg.norm(SOL)
LYS=dict(sol=SOL,sc=(1.55,1.42,1.18),am=(.42,.47,.58),gen=.55)
def tegn(B,F,x,y,sk=1.,th=0.,rul=0.,nik=0.,t=0.,lys=None,vind=1.,slag=(),inerti=0.,brud=None,ton=(1,1,1),haeng=.6,skyg=.34,f=2600.,ao=.40,kig=None):
    """tegner formen i laget B (h,w,4, forudganget, pixel). (x,y) midten i enheder. slag = [(tid, lx, ly, styrke)] boelger i frynserne. brud = [(R, T, )] pr. stykke (fra eksplosion())"""
    lys=lys or LYS; E=F.E; R=rot(th,nik,rul); k=sk*SK; Pp=E[:,:3]; nn=E[:,3:6]
    if brud is None: p=Pp@R.T; n=nn@R.T; dyb=0.
    else:
        p=np.empty_like(Pp); n=np.empty_like(nn); dyb=np.zeros(len(E)); G,Tv,al=brud
        q=np.stack([G[j] for j in range(len(F.C))])[F.fr]; c=np.stack(F.C)[F.fr]; tv=Tv[F.fr]; p=np.einsum('nij,nj->ni',q,Pp-c)+(c+tv)@R.T; n=np.einsum('nij,nj->ni',q,nn); dyb=((np.stack(F.C)+Tv)@R.T)[F.fr][:,2]
    ty=E[:,12]; vx,vy=kig if kig is not None else (0.,0.); vis=n[:,0]*(vx-p[:,0]*sk)+n[:,1]*(vy-p[:,1]*sk)+n[:,2]*(f-p[:,2]*sk)>f*.012
    if brud is not None: vis&=(al[F.fr]>0)
    else: vis&=ty<1.5
    i=np.nonzero(vis)[0]; p,n,e=p[i],n[i],E[i]; ty=ty[i]; pr=f/(f-np.clip(p[:,2]*sk,-3000,f*.8)); X=(x+p[:,0]*sk*pr)*SK; Y=(y+p[:,1]*sk*pr)*SK; pk=pr*k
    st=ty<.5; fr=e[:,14]
    # haengeretning: mest lodret ned, lidt med piñataen; vind, inerti og slag boejer den
    if brud is None: be=np.full(len(i),rul*(1-haeng))
    else: g=q[i]; q0=g; be=np.arctan2(-g[:,0,1],g[:,1,1])*.8
    a=.055*vind*(np.sin(t*3.1+e[:,0]*.011+e[:,1]*.006)+.6*np.sin(t*5.3+e[:,0]*.019-e[:,1]*.013+fr*2.))+inerti*(.7+.6*fr)
    bu=(fr-.5)*.22+a*.8
    for (ts,lx,ly,sty) in slag:
        d=np.hypot(e[:,0]-lx,e[:,1]-ly); tau=t-ts-d/2600.; w=np.where(tau>0,np.exp(-np.clip(tau,0,9)*5.2)*np.sin(np.clip(tau,0,9)*27.)*np.exp(-d/520.),0)*sty; a=a+w*.75*np.sign(e[:,0]-lx+.01)+w*.25*np.sin(fr*50); bu=bu+w*.5
    v=be+a+(fr*37%1-.5)*.17; li=e[:,11]; dx,dy=-np.sin(v),np.cos(v)
    # strimlens normal: fladens normal vippet nedad/ud og drejet lidt
    yaw=(fr*113%1-.5)*.75+a*1.6; cy,sy=np.cos(yaw),np.sin(yaw); m=np.stack([n[:,0]*cy+n[:,2]*sy,n[:,1],-n[:,0]*sy+n[:,2]*cy],1); lf=li+a*.5
    def dif(ex):
        q=lf+ex; c,s=np.cos(q),np.sin(q); h_=np.hypot(m[:,0],m[:,2])+1e-6; mm=np.stack([m[:,0]*c,m[:,1]*c-h_*s*1.0,m[:,2]*c],1) if False else np.stack([m[:,0]*c,m[:,1]-s*.9,m[:,2]*c],1); mm/=np.linalg.norm(mm,axis=1,keepdims=True); s_=mm@lys['sol']; return np.maximum(s_,0)+np.maximum(-s_,0)*lys.get('gen',.5)*.55
    fl=n@lys['sol']; l0=np.where(st,dif(0.),np.maximum(fl,0)); l1=np.where(st,dif(.55),l0); am=np.array(lys['am'],f32)*(.72+.28*np.clip(-n[:,1:2]*.5+.5,0,1)); sc=np.array(lys['sc'],f32)
    # farvet lys: groent og blaat i skyggen, varmt i solen. lyset lægges i farven ved roden, og forholdet tip/rod i lys1
    L0=(sc[None]*l0[:,None]+am); L1=(sc[None]*l1[:,None]+am); fa=e[:,6:9]*L0*np.array(ton,f32); q=(L1.sum(1)/L0.sum(1))
    nl=e[:,3:6]; tl=np.stack([nl[:,2],np.zeros(len(i)),-nl[:,0]],1); tq=np.linalg.norm(tl,axis=1,keepdims=True); tl=np.where(tq>.2,tl/np.maximum(tq,1e-6),[[1.,0,0]])
    if brud is None: t2=tl@R.T; e2=np.tile(R[:,1],(len(i),1))
    else: t2=np.einsum('nij,nj->ni',q0,tl); e2=q0[:,:,1]
    fd=np.stack([np.where(st,dx,e2[:,0]),np.where(st,dy,e2[:,1])],1); fq=np.linalg.norm(fd,axis=1); fd/=np.maximum(fq,.05)[:,None]
    fo=np.abs(t2[:,0]*fd[:,1]-t2[:,1]*fd[:,0]); ww=e[:,10]*pk*np.clip(fo,.10,1); LL=e[:,9]*pk*np.where(st,np.cos(li*.55),np.maximum(fq,.08)*(1. if brud is None else 1.45)); ww=ww*np.where(st,1.,1. if brud is None else 1.4)
    Pn=np.empty((len(i),16),f32); Pn[:,0]=X; Pn[:,1]=Y; Pn[:,2]=fd[:,0]; Pn[:,3]=fd[:,1]; Pn[:,4]=np.where(st,bu,0); Pn[:,5]=LL; Pn[:,6]=np.maximum(ww,.9*SK); Pn[:,7]=np.maximum(ww*np.where(st,.92,1.),.8*SK); Pn[:,8:11]=fa; Pn[:,11]=1.; Pn[:,12]=q; Pn[:,13]=fr; Pn[:,14]=np.where(st,0,1); Pn[:,15]=ao
    lagp=np.where(ty<.5,0,-1.)                                                      # pap foer strimler i samme raekke
    if brud is None: ky=np.lexsort((-e[:,0]*(1 if lys['sol'][0]<0 else -1),np.round(p[:,2]/16),-(e[:,13]+ (lagp*-1.0)*900)))
    else: fj=F.fr[i]; ky=np.lexsort((np.round(p[:,2]/16),-(e[:,13]+(lagp*-1.0)*900),fj,np.round(dyb[i],1)))
    s_=lys['sol']; _strim(B,Pn[ky],_crepe(),float(-s_[0]*7*k),float(max(2.,-s_[1]*9)*k),float(skyg)); return B
def eksplosion(F,t,om=(0,0),kraft=1.,tyng=2300.,seed=5,op=-380.,ud=.9,snur=1.,mod=0.):
    """stykkernes drejning og sted t sekunder efter bruddet (lukket formel, saa hvert billede kan regnes alene). mod = hvor meget de flyver mod kameraet"""
    r=np.random.default_rng(seed); m=len(F.C); C=np.stack(F.C); v=C[:,:2]-np.array(om); d=np.linalg.norm(v,axis=1,keepdims=True)+30; v=v/d*(760*np.exp(-d/420)+260)*ud*kraft; v[:,1]+=op*kraft*r.uniform(.5,1.3,m); v+=r.normal(0,90,(m,2))*kraft; vz=(r.uniform(-.2,1.,m)*520+mod*900)*kraft; w=r.normal(0,1,(m,3))*np.array([5.,4.,3.6])*snur*kraft; k=1.1; e=(1-math.exp(-k*t))/k
    T=np.stack([v[:,0]*e,v[:,1]*e+tyng*.5*t*t*.82,vz*e],1); G=[rot(w[j,1]*e,w[j,0]*e,w[j,2]*e) for j in range(m)]; return G,T,np.ones(m)
def lag(): return np.zeros((BH,BW,4),f32)
def ramme_af(im,op=1.): return im
def form(w,h,f,op=1.,**k):
    """tegner formen med skia (f(c), i enheder) og giver en Form"""
    return Form(lav(w,h,f,op),op=op,**k)
def snor(B,x0,y0,x1,y1,b=5.,farve='#e8dcc0',lys=1.):
    """hampesnor"""
    q=lav(BW,BH,lambda c:None) if False else None; a=math.atan2(y1-y0,x1-x0); L=math.hypot(x1-x0,y1-y0); n=int(L/9)+1; F=np.array(hexf(farve),f32)*lys; P=np.empty((n,16),f32); u=(np.arange(n)+.5)/n; P[:,0]=(x0+(x1-x0)*u-math.cos(a+.62)*7)*SK; P[:,1]=(y0+(y1-y0)*u-math.sin(a+.62)*7)*SK; P[:,2]=math.cos(a+.62); P[:,3]=math.sin(a+.62); P[:,4]=0; P[:,5]=14*SK; P[:,6]=P[:,7]=b*1.25*SK; P[:,8:11]=F*(.85+.3*np.random.default_rng(3).random((n,1))); P[:,11]=.75; P[:,12]=1.25; P[:,13]=np.random.default_rng(4).random(n); P[:,14]=0; P[:,15]=.8; _strim(B,P,_crepe(),0.,0.,0.); return B
FEST=['#ff2f8e','#ff7a1a','#ffc91f','#27c24c','#10b8c9','#7a3cf0','#f4f1ea','#1f4fe0']; FL=np.array([hexf(q) for q in FEST],f32)     # konfettiens farver
# ---------- tre faerdige lys. sol = retningen mod solen set fra kameraet, sc = solens farve, am = skyggens farve, bag = hvor meget lyset kommer bagfra (flagene gloeder)
def _lys(sol,sc,am,gen,bag): q=np.array(sol,np.float64); return dict(sol=q/np.linalg.norm(q),sc=sc,am=am,gen=gen,bag=bag)
DAG=_lys((-.46,-.62,.63),(1.62,1.46,1.18),(.50,.56,.68),.55,.25); GYLDEN=_lys((.62,-.42,.50),(1.70,1.02,.58),(.60,.50,.64),1.10,.60); NAT=_lys((-.35,-.80,.55),(1.05,.74,.46),(.34,.33,.50),.55,0.)
__all__=[n for n in dir() if not n.startswith('__')]
