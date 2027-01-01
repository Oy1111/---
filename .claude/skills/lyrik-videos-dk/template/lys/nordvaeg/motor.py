"""NORDVÆGGEN: en dunjakke som bjerg. Kamera, lamper, skygger, sne efter foldernes haeldning, smeltevand, lynlaas og projektion. Alt i lineaert lys (1.0 = hvid)."""
import os,sys,math,numpy as np,cv2,numba as nb,functools
HER=os.path.dirname(os.path.abspath(__file__));G=HER+'/gem/';os.makedirs(G,exist_ok=True)                 # kopier mappen til en arbejdsmappe foerst: gem/ fylder 1,7 GB
SKILL=os.environ.get('SKILL') or '/home/user/---/.claude/skills/lyrik-videos-dk';cv2.setNumThreads(1)
PU=600;X0,Y1=-4.,10.4;W,H=1080,1920;FPS=30;f32=np.float32
kl=lambda x,a=0.,b=1.:a if x<a else b if x>b else x
blod=lambda x:(lambda q:q*q*(3-2*q))(kl(x));ud=lambda x:1-(1-kl(x))**3;ind=lambda x:kl(x)**3;mix=lambda a,b,k:a+(b-a)*k
d_=lambda t,a,b:kl((t-a)/(b-a))
@functools.lru_cache(None)
def kort(n):return np.load(G+n+'.npy',mmap_mode='r')
@functools.lru_cache(None)
def stoejkort():return np.load(G+'stoej.npy')
class Kam:
    """cx,cy = det punkt i verden, der er midt i billedet. z = px pr. enhed"""
    def __init__(s,cx,cy,z,rot=0.):s.cx,s.cy,s.z,s.rot=cx,cy,z,rot
    def til(s,x,y):
        a=math.radians(s.rot);dx,dy=(x-s.cx)*s.z,-(y-s.cy)*s.z;return W/2+dx*math.cos(a)-dy*math.sin(a),H/2+dx*math.sin(a)+dy*math.cos(a)
    def fra(s,w=W,h=H,k=1):
        y,x=np.mgrid[0:h:k,0:w:k].astype(f32);x+=(k-1)/2-w/2+.5;y+=(k-1)/2-h/2+.5;a=-math.radians(s.rot);return s.cx+(x*math.cos(a)-y*math.sin(a))/s.z,s.cy-(x*math.sin(a)+y*math.cos(a))/s.z
def gab(Y,ys,G_=.62,L=1.0):
    q=np.maximum(Y-ys,0);return G_*(1-np.exp(-q/L))
def hent(n,lv,X,Y,kant=0):
    K=kort(f'{n}{lv}');s=PU/2**lv;mx=(X-X0)*s-.5;my=(Y1-Y)*s-.5;x0=max(0,int(mx.min())-2);x1=min(K.shape[1],int(mx.max())+3);y0=max(0,int(my.min())-2);y1=min(K.shape[0],int(my.max())+3)
    if x1-x0<2 or y1-y0<2:return np.zeros(X.shape+(K.shape[2],),f32)
    return cv2.remap(np.ascontiguousarray(K[y0:y1,x0:x1]),(mx-x0).astype(f32),(my-y0).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
def stoej(X,Y,k=1.,dx=0.,dy=0.):return cv2.remap(stoejkort(),(((X*k+dx)*256)%1024).astype(f32),(((Y*k+dy)*256)%1024).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
class Lampe:
    """plads i verden (x,y,z i enheder), farve, styrke ved afstand d0, kegle = (maal x, maal y, halv vinkel grader, bloed kant)"""
    def __init__(s,x,y,z,farve,styrke,d0=4.,kegle=None,skygge=1.):s.p=(x,y,z);s.f=farve;s.s=styrke;s.d0=d0;s.k=kegle;s.sk=skygge
@nb.njit(fastmath=True,cache=True)
def _lys(X,Y,Z,nx,ny,nz,ru,F0,al,metal,ao,sk,lx,ly,lz,cr,cg,cb,d0,kx,ky,kz,ci,co,brug,ox,oy,oz,O,spk):
    h,w=Z.shape
    for i in range(h):
        for j in range(w):
            dx=lx-X[i,j];dy=ly-Y[i,j];dz=lz-Z[i,j];r2=dx*dx+dy*dy+dz*dz;il=1/math.sqrt(r2);dx*=il;dy*=il;dz*=il
            nl=nx[i,j]*dx+ny[i,j]*dy+nz[i,j]*dz
            if nl<=0:continue
            a=d0*d0/r2*sk[i,j]
            if brug:
                c=-(dx*kx+dy*ky+dz*kz);q=(c-co)/(ci-co);q=0. if q<0 else 1. if q>1 else q;a*=q*q*(3-2*q)
            if a<=1e-4:continue
            vx=ox-X[i,j];vy=oy-Y[i,j];vz=oz-Z[i,j];iv=1/math.sqrt(vx*vx+vy*vy+vz*vz);vx*=iv;vy*=iv;vz*=iv
            hx=dx+vx;hy=dy+vy;hz=dz+vz;ih=1/math.sqrt(hx*hx+hy*hy+hz*hz);nh=max(0.,(nx[i,j]*hx+ny[i,j]*hy+nz[i,j]*hz)*ih);vh=max(0.,(vx*hx+vy*hy+vz*hz)*ih);nv=max(.06,nx[i,j]*vx+ny[i,j]*vy+nz[i,j]*vz)
            r=max(.05,ru[i,j]);aa=r*r;a2=aa*aa;q=nh*nh*(a2-1)+1;dg=a2/(3.14159*q*q);k=aa*.5;g=1/((nl*(1-k)+k)*(nv*(1-k)+k))*.25;fr=F0[i,j]+(1-F0[i,j])*(1-vh)**5
            s=min(dg*g*fr*nl*spk,9.)*a*(.35+.65*ao[i,j]);d=nl*a*(.5+.5*ao[i,j])*(1-metal[i,j])
            O[i,j,0]+=cr*(d*al[i,j,0]+s*(al[i,j,0]*metal[i,j]*1.6+1-metal[i,j]));O[i,j,1]+=cg*(d*al[i,j,1]+s*(al[i,j,1]*metal[i,j]*1.6+1-metal[i,j]));O[i,j,2]+=cb*(d*al[i,j,2]+s*(al[i,j,2]*metal[i,j]*1.6+1-metal[i,j]))
@nb.njit(fastmath=True,cache=True)
def _skygge(Z,X,Y,lx,ly,lz,px,n,bloed):
    """gaar fra hvert punkt mod lampen hen over hoejderne. px = px pr. enhed i dette billede"""
    h,w=Z.shape;S=np.ones((h,w),np.float32)
    for i in range(h):
        for j in range(w):
            dx=lx-X[i,j];dy=ly-Y[i,j];dz=lz-Z[i,j];l=math.sqrt(dx*dx+dy*dy)+1e-6;st=.95/n;hz=dz/l;m=0.
            ux=dx/l*px;uy=-dy/l*px
            for k in range(1,n+1):
                q=st*k*(.3+.7*k/n);a=int(j+ux*q);b=int(i+uy*q)
                if a<0 or a>=w or b<0 or b>=h:break
                o=(Z[b,a]-(Z[i,j]+hz*q+.012))/(bloed*(.25+q))
                if o>m:m=o
                if m>=1:break
            S[i,j]=1-min(1.,m)
    return S
def taender(X,Y,ys,g,z):
    """staaltaender og baand. Giver hoejde, maske for taender og maske for baand. Aabner sig over ys"""
    p=.118;xl=X+g;xr=-(X-g);ab=(Y>ys)
    def tand(x,f):
        fy=np.abs(((Y/p+f)%1)-.5)*p;qx=np.clip((x+.075)/.016,0,1)*np.clip((.052-x)/.020,0,1);qy=np.clip((.040-fy)/.016,0,1);return np.sqrt(qx*qy*(2-qx)*(2-qy)+0.)*(1-.28*np.exp(-((x-.012)/.018)**2))
    a=tand(xl,0.);b=tand(xr,.5);h=np.maximum(a,b);bd=((xl>-.17)&(xl<.02))|((xr>-.17)&(xr<.02));return h.astype(f32),bd
def sneform(up,ao,n0,n1,s,plet=None):
    pot=up*.95+(1-ao)*.25+n0*.10+n1*.045;thr=1.02-1.75*s if plet is None else 1.02-1.75*(s+plet);return pot-thr
TILSTAND=dict(sne=.35,vaad=0.,farve=(.016,.018,.022),aag=(.010,.011,.014),ys=3.,G=.62,rum=(.010,.014,.024),spk=1.,hojder=0.,vind=0.)
def blodskygge(sk,inde):
    a=cv2.GaussianBlur(sk,(0,0),.9)
    if not inde.any():return a
    i=inde.astype(f32);v=np.maximum(cv2.GaussianBlur(i,(0,0),9),1e-3);b=cv2.GaussianBlur(sk*i,(0,0),9)/v;return np.where(inde,b,a).astype(f32)                     # paa bagsiden er skyggen bloed, ellers ses lampens trin
def jakke(kam,lamper,ys,sne=.35,plet=None,vaad=0.,farve=(.016,.018,.024),farve2=None,bryd=None,G_=.62,rum=(.010,.014,.024),skaerm=None,skyggelag=None,hoejde=None,t=0.,logo=(.80,.80,.78),blaes=0.,ekstra=None):
    """giver (billede HxWx3, hjaelpelag). skaerm = [(lyskort HxWx3)] projektion i lineaert lys. skyggelag = 0..1 for figurernes skygger. ekstra(D) kan aendre lagene foer lyset"""
    z=kam.z;X,Y=kam.fra();lv=0 if z>430 else 1 if z>220 else 2 if z>100 else 3
    g=gab(Y,ys,G_);ven=X<0;Xs=np.where(ven,np.minimum(X+g,-.0),np.maximum(X-g,.0)).astype(f32);inde=np.abs(X)<g-.005
    if blaes:                                                                                   # vinden faar stoffet til at loebe i boelger
        w=blaes*.030*np.sin(X*5.2+Y*2.1-t*17)+blaes*.016*np.sin(X*11.-Y*4.+t*27);Xs=Xs+w.astype(f32);Ys=(Y+w*.9).astype(f32)
    else:Ys=Y
    A=hent('A',lv,Xs,Ys);B=hent('B',lv,Xs,Ys);C=hent('C',lv,Xs,Ys);Zh,nx,ny,ao=[A[...,i].copy() for i in range(4)];m=B[...,0];N=stoej(X,Y);n0,n1=N[...,0],N[...,1]
    sb=hent('A',min(3,lv+2),Xs,Ys)                                                                       # bloedere normaler til sneen
    krav=np.clip((Y-5.)/.02,0,1)
    al=np.empty(X.shape+(3,),f32);f=f32(farve);al[:]=f
    if farve2 is not None and bryd is not None:
        q=np.clip((bryd+.16*n0-np.hypot(X,(Y-ys)))/.10,0,1)[...,None];al=al*(1-q)+f32(farve2)*q
    ru=np.full(X.shape,.43,f32);F0=np.full(X.shape,.05,f32);met=np.zeros(X.shape,f32)
    k=kl((z-330)/300)
    if k>0:                                                                                     # traadene i nylon og ripstop-net
        q=k*.050;nx+=q*np.sin(X*2*np.pi*96)*(.6+.4*np.sin(Y*2*np.pi*48));ny+=q*np.sin(Y*2*np.pi*96);r=np.maximum(np.abs(((X*8.5)%1)-.5),np.abs(((Y*8.5)%1)-.5));rk=np.clip((r-.465)/.03,0,1)*k;al*=(1+.5*rk)[...,None];nx+=rk*.05;nx+=n1*.018;ny+=np.roll(n1,37,1)*.018
    st=C[...,0];lg=C[...,1];tr=C[...,2];al=al*(1-.75*st[...,None])+f32((.13,.135,.15))*(.75*st[...,None]);al=al*(1-lg[...,None])+f32(logo)*lg[...,None];ru=np.where(lg>.5,.62,ru).astype(f32)
    gx=np.zeros_like(nx);gy=np.zeros_like(nx);q=st*.010+tr*.030;gy[1:-1]=(q[2:]-q[:-2])*.5*z;gx[:,1:-1]=(q[:,2:]-q[:,:-2])*.5*z;nx-=gx*.8;ny+=gy*.8;Zh+=tr*.03
    # det indre af jakken
    if inde.any():
        u=Y*1.6+.25*np.abs(X);v=X*1.6;iz=.10*np.abs(np.sin(np.pi*u));kn=np.where(inde,np.clip((g-np.abs(X))/.30,0,1),0)
        nx=np.where(inde,n1*.05,nx).astype(f32);ny=np.where(inde,.5*np.cos(np.pi*u)*np.sign(np.sin(np.pi*u))*-1,ny).astype(f32);Zh=np.where(inde,-.55+iz,Zh).astype(f32);al[inde]=f32((.030,.032,.040));ao=np.where(inde,.12+.75*kn*blod(1.)*np.clip(np.abs(np.sin(np.pi*u))*1.6,0,1),ao).astype(f32);m=np.where(inde,np.maximum(m,(Y<8.9)*(Y>-.05)),m).astype(f32);ru[inde]=.5
    # lynlaasen
    gz=g+.2
    th,bd=taender(X,Y,ys,g,z);op=(Y<9.0)&(Y>0.02);th=th*op;bd=bd&op;q=(th>.02);bf=bd&~q
    al[bf]=f32((.012,.012,.014));nx=np.where(bf,np.sin(Y*2*np.pi*70)*.06*k,nx).astype(f32);ny=np.where(bf,np.sin(X*2*np.pi*90)*.06*k,ny).astype(f32);Zh=np.where(bf,.10,Zh).astype(f32);ao=np.where(bf,.55,ao).astype(f32);m=np.where(bd|q,1,m).astype(f32);ru[bf]=.8
    if q.any():
        hh=th*.055;gx[:]=0;gy[:]=0;gy[1:-1]=(hh[2:]-hh[:-2])*.5*z;gx[:,1:-1]=(hh[:,2:]-hh[:,:-2])*.5*z;s=.9;nx=np.where(q,-gx*s+n1*.02,nx).astype(f32);ny=np.where(q,gy*s,ny).astype(f32);Zh=np.where(q,.12+hh,Zh).astype(f32);al[q]=f32((.56,.57,.60));met[q]=1.;ru[q]=.30;F0[q]=.55;ao=np.where(q,.35+.65*th,ao).astype(f32)
    # sneen
    D=dict(X=X,Y=Y,Z=Zh,nx=nx,ny=ny,ao=ao,al=al,ru=ru,F0=F0,met=met,m=m,n0=n0,n1=n1,inde=inde,tand=q,sb=sb,kam=kam,Xs=Xs,Ys=Ys,g=g)
    up=sb[...,2]*.75+ny*.25;sf=np.zeros_like(nx)
    if sne>-.05 or plet is not None:
        e=sneform(up,ao,n0,n1,sne,plet);e=np.where(inde,-1,e);e=np.where(bd|q,e-.25-.12*q,e);e=np.where(m>.5,e,-1).astype(f32);sf=np.clip(e/.045,0,1);tyk=np.clip(e/.26,0,1)**.5
        hs=tyk*.075;hs=cv2.GaussianBlur(hs.astype(f32),(0,0),max(.8,z*.004));gx[:]=0;gy[:]=0;gy[1:-1]=(hs[2:]-hs[:-2])*.5*z;gx[:,1:-1]=(hs[:,2:]-hs[:,:-2])*.5*z
        sx=sb[...,1]*.55-gx*.9+n1*.030;sy=sb[...,2]*.55+gy*.9+n0*.02;nx=nx*(1-sf)+sx*sf;ny=ny*(1-sf)+sy*sf;Zh=Zh+hs;s3=sf[...,None];al=al*(1-s3)+f32((.80,.85,.93))*s3;ru=ru*(1-sf)+.88*sf;F0=F0*(1-sf)+.03*sf;met=met*(1-sf);ao=ao*(1-sf*.35)+.35*sf
        # glimt i sneen
        gl=np.clip((stoej(X,Y,7.)[...,1]-2.35)*3,0,1)*sf*(z>300);al=al+gl[...,None]*.9
    if vaad>0:                                                                                   # smeltevand: blankere, med draaber og loeb
        dr=stoej(X,Y*.16,2.6,0,t*.0)[...,1];lb=np.clip((dr-.9)*1.6,0,1);pk=np.clip((stoej(X,Y,5.)[...,1]-1.25)*2.2,0,1);q=vaad*(1-sf);ru=ru*(1-q*.50)-.16*q*np.maximum(lb,pk);ru=np.clip(ru,.08,1);F0=F0+q*.035;ny=ny+q*pk*.22-q*lb*.05;nx=nx+q*pk*np.roll(n1,11,0)*.10
    D.update(Z=Zh,nx=nx,ny=ny,ao=ao,al=al,ru=ru,F0=F0,met=met,sf=sf)
    if ekstra:ekstra(D);Zh,nx,ny,ao,al,ru,F0,met,m=[D[k_] for k_ in ('Z','nx','ny','ao','al','ru','F0','met','m')]
    l=np.sqrt(nx*nx+ny*ny);q=np.where(l>.96,.96/np.maximum(l,1e-6),1);nx=(nx*q).astype(f32);ny=(ny*q).astype(f32);nz=np.sqrt(np.maximum(1-nx*nx-ny*ny,.05)).astype(f32);ao=ao.astype(f32)
    O=al*f32(rum)*(ao*(.55+.45*ny))[...,None]*1.
    kk=4;Zl=Zh[::kk,::kk].astype(f32);Xl,Yl=X[::kk,::kk].astype(f32),Y[::kk,::kk].astype(f32);oz=W/z*2.4
    for L in lamper:
        if L.s<=0:continue
        x,y,zz=L.p;sk=_skygge(Zl,Xl,Yl,x,y,zz,z/kk,22,.10) if L.sk>0 else np.ones_like(Zl);sk=blodskygge(sk,inde[::kk,::kk]);sk=cv2.resize(sk,(W,H),interpolation=cv2.INTER_LINEAR);sk=1-(1-sk)*L.sk
        if skyggelag is not None:sk=sk*(1-skyggelag*.85)
        if L.k:tx,ty,v,b=L.k;kx,ky,kz=tx-x,ty-y,-zz;q=1/math.sqrt(kx*kx+ky*ky+kz*kz);kk_=(kx*q,ky*q,kz*q);ci,co,br=math.cos(math.radians(v*(1-b))),math.cos(math.radians(v)),1
        else:kk_=(0.,0.,-1.);ci,co,br=1.,0.,0
        cf=f32(L.f)*L.s;_lys(X.astype(f32),Y.astype(f32),Zh.astype(f32),nx,ny,nz,ru.astype(f32),F0.astype(f32),al.astype(f32),met.astype(f32),ao,sk.astype(f32),x,y,zz,cf[0],cf[1],cf[2],L.d0,kk_[0],kk_[1],kk_[2],ci,co,br,kam.cx,kam.cy,oz,O,.9)
    if skaerm is not None:                                                                        # projektion: lyset fra projektoren, foldet over stoffet
        q=(np.clip(al,0,1)*.9+.05)*(np.clip(nz*.85+ny*.25,0,1)*(.35+.65*ao))[...,None];O+=skaerm*q
    D['nz']=nz;return O*m[...,None],D
