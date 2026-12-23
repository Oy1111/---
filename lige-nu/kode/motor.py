"""motoren: blade som ægte fotos med vind, skygge og bevaegelsessloering, set lige ned mod jorden. Alt regnes i lineaert lys (float32)"""
import numpy as np,numba as nb,cv2,math,os,json,functools
cv2.setNumThreads(1);HER=os.path.dirname(os.path.abspath(__file__));W,H=1080,1920;FPS=30
_z=np.load(os.path.join(HER,'blade.npz'));_T=_z['T'].astype(np.float32)[...,[2,1,0,3]]
def _mips(T):
    o=[T]
    while o[-1].shape[1]>8:
        a=o[-1];o.append((a[:,::2,::2]+a[:,1::2,::2]+a[:,::2,1::2]+a[:,1::2,1::2])/4)
    return o
MIP=tuple(np.ascontiguousarray(m) for m in _mips(_T))
# grupper i bladfotoene: orange/brune/gule/roede. Groenne og lyseroede bruges ikke (faa farver)
GR=dict(gul=[0,1,2,3,4,5,10,51,57,58,61],orange=[8,9,11,40,44,46,48,49,53,56,60,61,76],brun=[6,7,12,13,14,15,17,18,19,20,21,22,23,24,25,63,64,65,66,67,68,71,72,73,74,75,76,77,78],moerk=[16,28,59,62,69,70],roed=[43,49,52,55,59])
def udvalg(rng,n,v=dict(gul=.16,orange=.34,brun=.38,moerk=.05,roed=.07)):
    k=list(v);p=np.array([v[q] for q in k]);g=rng.choice(len(k),n,p=p/p.sum());return np.array([rng.choice(GR[k[i]]) for i in g],np.int32)
@nb.njit(cache=True,fastmath=True,nogil=True)
def _blad(o,m,k,cx,cy,a,b,c,d,al,s0,su,sv,tr,tg,tb,mode):
    """et blad: skaerm = c + [[a,b],[c,d]]*(u,v) (u,v i -.5..+.5 af kortet). lys pr. pixel = s0+su*u+sv*v. mode 0: farve, 1: kun skygge (o er 1-kanal)"""
    S=m.shape[1];det=a*d-b*c
    if abs(det)<2.: return
    ia,ib,ic,id_=d/det,-b/det,-c/det,a/det;hx=.5*(abs(a)+abs(b));hy=.5*(abs(c)+abs(d));HH=o.shape[0];WW=o.shape[1]
    y0=max(0,int(cy-hy));y1=min(HH-1,int(cy+hy)+1);x0=max(0,int(cx-hx));x1=min(WW-1,int(cx+hx)+1)
    if x0>x1 or y0>y1: return
    for y in range(y0,y1+1):
        dy=y-cy;u0=(-cx)*ia+dy*ib;v0=(-cx)*ic+dy*id_;l=float(x0);r=float(x1)
        for (q0,qd) in ((u0,ia),(v0,ic)):
            if abs(qd)<1e-7:
                if abs(q0)>.5: l=1.;r=0.
            else:
                p=(-.498-q0)/qd;q=(.498-q0)/qd
                if p>q: p,q=q,p
                l=max(l,p);r=min(r,q)
        for x in range(int(math.ceil(l)),int(r)+1):
            u=u0+ia*x;v=v0+ic*x;fu=(u+.5)*S-.5;fv=(v+.5)*S-.5;iu=int(math.floor(fu));iv=int(math.floor(fv));fu-=iu;fv-=iv
            iu0=min(max(iu,0),S-1);iu1=min(max(iu+1,0),S-1);iv0=min(max(iv,0),S-1);iv1=min(max(iv+1,0),S-1);w00=(1-fu)*(1-fv);w10=fu*(1-fv);w01=(1-fu)*fv;w11=fu*fv
            A=m[k,iv0,iu0,3]*w00+m[k,iv0,iu1,3]*w10+m[k,iv1,iu0,3]*w01+m[k,iv1,iu1,3]*w11
            if A<.004: continue
            if mode==1: o[y,x,0]*=1-A*al;continue
            L=s0+su*u+sv*v;L=(L if L>.05 else .05)*al;g=1-A*al
            o[y,x,0]=o[y,x,0]*g+(m[k,iv0,iu0,0]*w00+m[k,iv0,iu1,0]*w10+m[k,iv1,iu0,0]*w01+m[k,iv1,iu1,0]*w11)*L*tr
            o[y,x,1]=o[y,x,1]*g+(m[k,iv0,iu0,1]*w00+m[k,iv0,iu1,1]*w10+m[k,iv1,iu0,1]*w01+m[k,iv1,iu1,1]*w11)*L*tg
            o[y,x,2]=o[y,x,2]*g+(m[k,iv0,iu0,2]*w00+m[k,iv0,iu1,2]*w10+m[k,iv1,iu0,2]*w01+m[k,iv1,iu1,2]*w11)*L*tb
            if o.shape[2]>3: o[y,x,3]=o[y,x,3]*g+A*al
@nb.njit(cache=True,fastmath=True,nogil=True)
def _akse(f,t,w):
    """bladets to akser og normal: drejet f i planen, vippet t om aksen i retning w"""
    cw,sw,ct,st=math.cos(w),math.sin(w),math.cos(t),math.sin(t);k=1-ct;r00=ct+cw*cw*k;r01=cw*sw*k;r10=r01;r11=ct+sw*sw*k;r20=-sw*st;r21=cw*st;cf,sf=math.cos(f),math.sin(f)
    return r00*cf+r01*sf,r10*cf+r11*sf,r20*cf+r21*sf,-r00*sf+r01*cf,-r10*sf+r11*cf,-r20*sf+r21*cf,sw*st,-cw*st,ct
@nb.njit(cache=True,fastmath=True,nogil=True)
def tegn_blade(lag,o,sk,naer,mip,P,kort,st,kr,tint,idx,Mc,hk,sol,amb,solst,skala,kontakt):
    """P[n]=(x,y,z,f,t,w,vx,vy,vz,luft) i verdenspunkter. lag 0: liggende blade (med kontaktskygge) paa o. lag 1: skygger af flyvende blade i sk (kvart stoerrelse, 3 hoejdelag). lag 2: flyvende blade paa o; meget taet paa linsen i naer (halv stoerrelse, RGBA)"""
    a,b,tx,c,d,ty=Mc;zk=math.sqrt(abs(a*d-b*c));HH,WW=o.shape[0],o.shape[1]
    for q in range(len(idx)):
        i=idx[q];x,y,z,f,t,w,vx,vy,vz,lu=P[i]
        if lag==0 and lu>.5: continue
        if lag>0 and lu<.5: continue
        if z>hk*.93: continue
        ps=hk/(hk-z) if z<hk*.93 else 14.
        X=a*x+b*y+tx;Y=c*x+d*y+ty;ux,uy,uz,ax,ay,az,nx,ny,nz=_akse(f,t,w);S=st[i]
        px=WW/2+(X-WW/2)*ps;py=HH/2+(Y-HH/2)*ps;R=S*zk*ps
        m00=(a*ux+b*uy)*S*ps;m10=(c*ux+d*uy)*S*ps;m01=(a*ax+b*ay)*S*ps;m11=(c*ax+d*ay)*S*ps
        if lag==1:
            # skyggen: solens retning paa skaermen gange hoejden
            sx=X+sol[0]*z*zk;sy=Y+sol[1]*z*zk
            if sx<-R or sx>WW+R or sy<-R or sy>HH+R: continue
            l=0 if z<45*skala else(1 if z<150*skala else 2);g=S*zk*.25;mi=0
            while mi<len(mip)-1 and mip[mi].shape[1]>g*1.3: mi+=1
            _blad(sk[l],mip[mi],kort[i],sx*.25,sy*.25,m00/ps*.25,m01/ps*.25,m10/ps*.25,m11/ps*.25,(.72,.55,.36)[l],0.,0.,0.,1.,1.,1.,1);continue
        if px<-R or px>WW+R or py<-R or py>HH+R: continue
        g=1. if nz>0 else -1.;nl=(nx*sol[2]+ny*sol[3])*g+nz*g*sol[4]             # sol[2:5]: retning mod solen i verden
        s0=amb+solst*(max(nl,0.)+.16*max(-nl,0.)+.10);k=kr[i]*g;su=solst*k*(ux*sol[2]+uy*sol[3]+uz*sol[4]);sv=solst*k*.6*(ax*sol[2]+ay*sol[3]+az*sol[4])
        if g<0: s0*=1.12
        if lag==0:
            mi=0
            while mi<len(mip)-1 and mip[mi].shape[1]>R*1.25: mi+=1
            if kontakt>0: e=(3.5+S*.030)*zk;_blad(o,mip[min(mi+1,len(mip)-1)],kort[i],px+sol[0]*e*1.5,py+sol[1]*e*1.5,m00*1.03,m01*1.03,m10*1.03,m11*1.03,kontakt,0.,0.,0.,1.,1.,1.,0)
            _blad(o,mip[mi],kort[i],px,py,m00,m01,m10,m11,1.,s0,su,sv,tint[i,0],tint[i,1],tint[i,2],0);continue
        # flyvende: bevaegelsessloering over en halv billedtid
        zq=ps*ps/hk;wx=((a*vx+b*vy)*ps+(X-WW/2)*zq*vz)*.5/30.;wy=((c*vx+d*vy)*ps+(Y-HH/2)*zq*vz)*.5/30.;sp=math.sqrt(wx*wx+wy*wy);n=1+int(min(sp/max(R*.055,3.),11.))
        if ps>1.75:
            g=R*.5;mi=0
            while mi<len(mip)-1 and mip[mi].shape[1]>g*.8: mi+=1
            n=min(n,5)
            for j in range(n): h=(j+.5)/n-.5;_blad(naer,mip[mi],kort[i],(px+wx*h)*.5,(py+wy*h)*.5,m00*.5,m01*.5,m10*.5,m11*.5,1./n if n>1 else 1.,s0,su,sv,tint[i,0],tint[i,1],tint[i,2],0)
        else:
            mi=0
            while mi<len(mip)-1 and mip[mi].shape[1]>R*1.25: mi+=1
            for j in range(n): h=(j+.5)/n-.5;_blad(o,mip[mi],kort[i],px+wx*h,py+wy*h,m00,m01,m10,m11,(1./(n-j) if n>1 else 1.) if 0 else (1.35/n if n>1 else 1.),s0,su,sv,tint[i,0],tint[i,1],tint[i,2],0)
@nb.njit(cache=True,fastmath=True,nogil=True)
def _stoej(x,y,t):
    return (math.sin(x*.0061+t*2.3+1.7*math.sin(y*.0043+t*1.1))+math.sin(y*.0079-t*1.9+1.3*math.sin(x*.0052-t*1.7+2.)))*.5,(math.cos(y*.0067+t*2.1+1.9*math.sin(x*.0049-t*1.3))+math.cos(x*.0073+t*2.6+1.1*math.sin(y*.0058+t*.9+1.)))*.5
@nb.njit(cache=True,fastmath=True,nogil=True)
def _sim(F,sub,t0,P0,st,rel,hv,DY,ST,HVI,gust,g,skala,sd,ud):
    """vind: DY[f]=(x,y,dx,dy,styrke,halvvinkel) mundstykket pr. billede; ST=(t,x,y,r,styrke,loeft,varighed) stoed; HVI=(t0,t1,x,y,snurr,ind,loeft,r) hvirvler; gust[f]=(gx,gy). rel: tidligste tid bladet kan roeres"""
    n=len(P0);P=P0.copy();r=np.random.RandomState if 0 else None;dt=1./(30*sub);om=np.zeros((n,2));wv=np.zeros(n)
    for i in range(n): h=math.sin(i*12.9898+sd)*43758.5453;wv[i]=h-math.floor(h)
    for f in range(F):
        ud[f]=P
        for s in range(sub):
            t=t0+(f+s/sub)/30.
            for i in range(n):
                x,y,z=P[i,0],P[i,1],P[i,2];luft=P[i,9]>.5
                if x<-6e3 or x>9e3 or y<-6e3 or y>9e3: continue
                tr=t>=rel[i] or luft;ux=gust[f,0] if tr else 0.;uy=gust[f,1] if tr else 0.;uz=0.
                D=DY[f]
                if D[4]>0 and tr:
                    ex,ey=x-D[0],y-D[1];L=math.sqrt(ex*ex+ey*ey)+1.;c=(ex*D[2]+ey*D[3])/L
                    if c>0:
                        q=math.acos(min(c,1.))/D[5];k=D[4]*math.exp(-q*q)/(1+L/(520*skala))*math.exp(-z/(420*skala));ux+=k*(ex/L*.55+D[2]*.45);uy+=k*(ey/L*.55+D[3]*.45);uz+=k*.10
                for j in range(len(ST)):
                    a=t-ST[j,0]
                    if a<0 or a>ST[j,6]*4 or not tr: continue
                    ex,ey=x-ST[j,1],y-ST[j,2];L=math.sqrt(ex*ex+ey*ey)+1.;R=ST[j,3];k=ST[j,4]*math.exp(-a/ST[j,6])*math.exp(-(L/R)**2*.5);ux+=k*ex/L;uy+=k*ey/L;uz+=ST[j,5]*math.exp(-a/ST[j,6])*math.exp(-(L/R)**2)*(.35+.9*wv[i])
                for j in range(len(HVI)):
                    if t<HVI[j,0] or t>HVI[j,1]: continue
                    a=min((t-HVI[j,0])/.35,1.);ex,ey=x-HVI[j,2],y-HVI[j,3];L=math.sqrt(ex*ex+ey*ey)+1.;R=HVI[j,7];k=a*min(L/R,1.)*math.exp(-max(L-R,0.)/(R*1.2));ux+=k*(-ey/L*HVI[j,4]-ex/L*HVI[j,5]);uy+=k*(ex/L*HVI[j,4]-ey/L*HVI[j,5]);uz+=a*HVI[j,6]*(.3+wv[i])*math.exp(-L/R*.6)
                sp=math.sqrt(ux*ux+uy*uy)
                if not luft:
                    if sp+uz*.8>(110+260*wv[i])*skala:
                        P[i,9]=1.;om[i,0]=(wv[i]-.5)*16;om[i,1]=6+10*((wv[i]*7.31)%1.);P[i,2]=max(z,2.);P[i,8]=(60+240*((wv[i]*3.7)%1.))*skala*min(1.,sp/(700*skala))
                    else: continue
                nx_,ny_=_stoej(x/skala,y/skala,t+wv[i]*.6);tb=.42*sp+60*skala;ux+=nx_*tb;uy+=ny_*tb
                k=(5.5+6.*wv[i])/(1+z/(900*skala))
                P[i,6]+=(ux-P[i,6])*k*dt;P[i,7]+=(uy-P[i,7])*k*dt;P[i,8]+=(uz*3.2-g*skala*(.55+.5*wv[i])-P[i,8]*2.4+sp*.55*(((wv[i]*5.17)%1.)))*dt
                P[i,0]+=P[i,6]*dt;P[i,1]+=P[i,7]*dt;P[i,2]+=P[i,8]*dt
                rv=math.sqrt((ux-P[i,6])**2+(uy-P[i,7])**2+P[i,8]**2)/(420*skala);P[i,3]+=om[i,0]*(.25+.6*min(rv,2.))*dt;P[i,4]+=om[i,1]*(.18+.85*min(rv,2.))*dt
                if P[i,2]<=1. and P[i,8]<=0:
                    P[i,2]=1.;P[i,8]=0.;fr=math.exp(-dt*9.);P[i,6]*=fr;P[i,7]*=fr;th=(P[i,4]+math.pi/2)%math.pi-math.pi/2;P[i,4]-=th*(1-math.exp(-dt*16));P[i,3]+=0.
                    if sp<90*skala and math.sqrt(P[i,6]**2+P[i,7]**2)<30*skala: P[i,9]=0.;P[i,2]=1.+wv[i]*3
class Blade:
    """et saet blade i en scene. liggende tilstand + vindplan -> stillinger for hvert billede"""
    def __init__(s,n,rng,omr,st=(120,190),v=None,tilt=.22,lag=3.,kr=.75,skala=1.,sol=None):
        x0,y0,x1,y1=omr;s.n=n;s.kort=udvalg(rng,n,v) if v else udvalg(rng,n);s.st=rng.uniform(*st,n).astype(np.float64);s.kr=((rng.random(n)-.5)*2*kr).astype(np.float64);e=rng.uniform(.62,1.12,n)[:,None]
        s.tint=(np.array([[1.,.97,.93]])*e*(1+rng.normal(0,.04,(n,3)))).astype(np.float32);s.skala=skala
        # jaevnt spredt: rystet gitter, i tilfaeldig raekkefoelge
        k=max(1,int(math.sqrt(n*(x1-x0)/(y1-y0))));r=int(math.ceil(n/k));g=np.stack(np.meshgrid((np.arange(k)+.5)/k,(np.arange(r)+.5)/r),-1).reshape(-1,2);g=g[rng.permutation(len(g))[:n]];g=g+rng.uniform(-.75,.75,(n,2))/[k,r]
        P=np.zeros((n,10));P[:,0]=x0+g[:,0]*(x1-x0);P[:,1]=y0+g[:,1]*(y1-y0);P[:,2]=rng.uniform(0,lag*4,n);P[:,3]=rng.uniform(0,2*np.pi,n);P[:,4]=np.abs(rng.normal(0,tilt,n));P[:,5]=rng.uniform(0,2*np.pi,n)
        b=rng.random(n)<.42;P[b,4]=np.pi-P[b,4];s.P0=P[np.argsort(P[:,2])];s.rel=np.full(n,-1e9)
    def koer(s,t0,F,DY=None,ST=(),HVI=(),gust=None,g=1500.,sub=4,sd=1.):
        DY=np.zeros((F,6)) if DY is None else DY;gust=np.zeros((F,2)) if gust is None else gust
        s.ud=np.zeros((F,s.n,10));_sim(F,sub,t0,s.P0,s.st,s.rel,None,DY,np.array(ST,np.float64).reshape(-1,7),np.array(HVI,np.float64).reshape(-1,8),gust,g,s.skala,sd,s.ud);s.t0=t0;s.F=F;s.ud=s.ud.astype(np.float32).astype(np.float64);return s
    def til(s,t): return s.ud[min(max(int(round((t-s.t0)*30)),0),s.F-1)]
