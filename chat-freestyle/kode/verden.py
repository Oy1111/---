"""stedet: en lille aa i en boegeskov om natten. Skoven er et foto hele vejen rundt, vandet regnes ud med spejling, og alt lys falder paa traeer og bred.
x = hoejre, y = op (vandet er y=0), z = ned ad aaen. Enhed ca. 1 m."""
import os,json,math,numpy as np,cv2,numba as nb
W,H,FPS=1080,1920,30;HER=os.path.dirname(os.path.abspath(__file__));LYD=os.environ.get('LYD',os.path.join(HER,'../lyd'))
OT=json.load(open(os.path.join(LYD,'ordtider.json')));N=OT['N'];TOT=N/FPS;T=OT['T'];SL=OT['slag'];T0=OT['takt0'];O=[list(zip(l['ord'],l['t'])) for l in OT['linjer']]
P1=512./TOT   # en hel omgang af krusningsteksturen paa ét loop
SKOV=np.load(os.path.join(HER,'skov.npy'),mmap_mode='r');SH,SW=SKOV.shape[:2];U0=1312/2000*SW;H0=1.65;RV=15.;GR=4
ln=lambda a,b,p:a+(b-a)*p
def lin(t,a,b): return min(1.,max(0.,(t-a)/(b-a))) if b!=a else float(t>=a)
def bl(t,a,b): q=lin(t,a,b);return q*q*(3-2*q)
def ud(t,a,b,k=3.): return 1-(1-lin(t,a,b))**k
def ind(t,a,b,k=3.): return lin(t,a,b)**k
def back(p,s=1.7): p=min(1.,max(0.,p));q=p-1;return 1+q*q*((s+1)*q+s)
def slag(t,k=6.): q=((t-T0)%SL);return math.exp(-q*k)
def takt(t,k=5.): q=((t-T0)%T);return math.exp(-q*k)
class Kam:
    def __init__(s,x=0.,y=.8,z=0.,yaw=0.,pitch=0.,roll=0.,f=1250.,cx=W/2,cy=H/2):
        s.x,s.y,s.z,s.yaw,s.pitch,s.roll,s.f,s.cx,s.cy=x,y,z,yaw,pitch,roll,f,cx,cy;s.klar()
    def klar(s):
        a,b,c=(math.radians(q) for q in(s.yaw,s.pitch,s.roll));w=np.array([math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b)]);r=np.array([math.cos(a),0,-math.sin(a)]);u=np.cross(w,r);s.r=r*math.cos(c)+u*math.sin(c);s.u=-r*math.sin(c)+u*math.cos(c);s.w=w;s.C=np.array([s.x,s.y,s.z]);return s
    def pr(s,x,y,z):
        """verden -> (px,py,skala); skala = pixel pr. enhed. Bag kameraet: skala 0"""
        q=np.array([x,y,z])-s.C;Z=q@s.w
        if Z<.05: return 0.,0.,0.
        k=s.f/Z;return s.cx+k*(q@s.r),s.cy-k*(q@s.u),k
    def prn(s,P):
        q=np.asarray(P,float)-s.C;Z=np.maximum(q@s.w,.05);k=s.f/Z;return np.stack([s.cx+k*(q@s.r),s.cy-k*(q@s.u)],-1),np.where(q@s.w>.06,k,0)
    def horisont(s): return s.cy+s.f*math.tan(math.radians(s.pitch))
@nb.njit(cache=True,fastmath=True)
def _net(C,r,u,w,f,cx,cy,gw,gh,g,U0,SW,SH,H0,R,LY,E0,E1,Ew,uv0,uv1,D0,D1):
    """retning -> foto (uv0), spejlet retning -> foto (uv1), og hvor meget lampelys der falder (E0, E1, Ew)"""
    K=LY.shape[0]
    for j in range(gh):
        for i in range(gw):
            a=(i*g-cx)/f;b=-(j*g-cy)/f;dx=w[0]+a*r[0]+b*u[0];dy=w[1]+a*r[1]+b*u[1];dz=w[2]+a*r[2]+b*u[2];n=1/math.sqrt(dx*dx+dy*dy+dz*dz);dx*=n;dy*=n;dz*=n
            D0[j,i,0]=dx;D0[j,i,1]=dy;D0[j,i,2]=dz;D1[j,i,0]=dx;D1[j,i,1]=abs(dy);D1[j,i,2]=dz
            for m in range(2):
                ey=dy if m==0 else abs(dy);oy=C[1] if m==0 else -C[1]
                if m==1 and dy>=0: oy=C[1]
                hd=dx*dx+dz*dz+1e-9;B=C[0]*dx+C[2]*dz;c=C[0]*C[0]+C[2]*C[2]-R*R;t=(-B+math.sqrt(max(B*B-hd*c,0.)))/hd;jord=False
                if m==0 and ey<-1e-4:
                    tg=-oy/ey
                    if tg<t: t=tg;jord=True
                x=C[0]+t*dx;y=oy+t*ey;z=C[2]+t*dz;q=math.atan2(x,z);v=math.atan2(y-H0,math.sqrt(x*x+z*z))
                p=U0+q/(2*math.pi)*SW
                if p<U0-SW/2: p+=SW
                (uv0 if m==0 else uv1)[j,i,0]=p;(uv0 if m==0 else uv1)[j,i,1]=(.5-v/math.pi)*SH
                e0=e1=e2=0.;yy=min(y,4.5) if not jord else 0.
                for k in range(K):
                    lx=LY[k,0]-x;ly=LY[k,1]-yy;lz=LY[k,2]-z;d2=lx*lx+ly*ly+lz*lz
                    if jord: nl=ly
                    else: nl=-(lx*x+lz*z)/R
                    nl=nl/math.sqrt(d2+1e-6);nl=.38+.62*max(nl,0.)
                    if jord: vb=min(1.,max(0.,(x*x+z*z-20.)/190.));vb=vb*vb*(3-2*vb);nl=nl*(1-vb)+vb*(.38+.62*max((lx*x+lz*z)/R*-1./math.sqrt(d2+1e-6),0.));dn=d2*(1-vb)+(d2*.10+1.2)*vb
                    else: dn=d2*.10+1.2
                    h=nl/(dn+LY[k,6]*LY[k,6]);e0+=h*LY[k,3];e1+=h*LY[k,4];e2+=h*LY[k,5]
                E=(E0 if m==0 else E1);E[j,i,0]=e0;E[j,i,1]=e1;E[j,i,2]=e2
            if dy<-1e-3:
                t=min(-C[1]/dy,60.);x=C[0]+t*dx;z=C[2]+t*dz;e0=e1=e2=0.
                for k in range(K):
                    lx=LY[k,0]-x;ly=LY[k,1];lz=LY[k,2]-z;d2=lx*lx+ly*ly+lz*lz;nl=.25+.75*max(ly/math.sqrt(d2+1e-6),0.);h=nl/(d2+LY[k,6]*LY[k,6]);e0+=h*LY[k,3];e1+=h*LY[k,4];e2+=h*LY[k,5]
                Ew[j,i,0]=e0;Ew[j,i,1]=e1;Ew[j,i,2]=e2
@nb.njit(cache=True,fastmath=True)
def _bil(T,x,y):
    h,w=T.shape;x0=math.floor(x);y0=math.floor(y);fx=x-x0;fy=y-y0;a=int(x0)%w;b=int(y0)%h;a1=(a+1)%w;b1=(b+1)%h
    return (T[b,a]*(1-fx)+T[b,a1]*fx)*(1-fy)+(T[b1,a]*(1-fx)+T[b1,a1]*fx)*fy
@nb.njit(cache=True,fastmath=True)
def bredde(z,b): return b*(1.+.13*math.sin(z*.62+1.1)+.07*math.sin(z*1.7+.3))
@nb.njit(cache=True,fastmath=True)
def midt(z): return .22*math.sin(z*.45)+.10*math.sin(z*1.1+2.)
@nb.njit(cache=True,fastmath=True)
def _vand(C,r,u,w,f,cx,cy,y0,WM,FO,RX,RY,FR,VK,DI,rip,flo,st,t,br,uro):
    """hvor er der vand, hvor meget spejler det, krusninger (px) og silkestriber"""
    H,W=WM.shape
    for j in range(y0,H):
        for i in range(W):
            a=(i-cx)/f;b=-(j-cy)/f;dx=w[0]+a*r[0]+b*u[0];dy=w[1]+a*r[1]+b*u[1];dz=w[2]+a*r[2]+b*u[2]
            if dy>=-1e-4: WM[j,i]=0;DI[j,i]=15.;continue
            n=1/math.sqrt(dx*dx+dy*dy+dz*dz);s=-C[1]/dy;x=C[0]+s*dx;z=C[2]+s*dz;L=s/n
            if L>70: x=C[0]+(x-C[0])*70/L;z=C[2]+(z-C[2])*70/L
            k=abs(x-midt(z))-bredde(z,br)+(_bil(rip,x*47.+300,z*47.)-.5)*.34+(_bil(rip,x*170.,z*170.)-.5)*.10;px=L/f/max(-dy*n,.05)*.6+.004;m=.5-k/(2*px);m=min(1.,max(0.,m));WM[j,i]=m;VK[j,i]=math.exp(-max(k,0.)*7.);DI[j,i]=L
            if m<=0: continue
            c=-dy*n;FR[j,i]=.055+.80*(1-c)**3.2
            q=1./(1.+(L*.16)**2)
            a1=_bil(rip,x*62.+t*P1,z*30.-t*2.*P1*st)-.5;a2=_bil(rip,x*118.-t*P1+90,z*52.-t*4.*P1*st+77.)-.5
            RX[j,i]=(a1*.9+a2*.5)*uro*q*34.;RY[j,i]=(a2*.9-a1*.6)*uro*(.25+.75*q)*78.
            pl=_bil(rip,x*16.,z*9.-t*P1*st);fl=_bil(flo,x*230.+a1*7.,z*128.-t*8.*P1*st);FO[j,i]=max(0.,fl-.10)*min(1.,max(0.,(pl-.30)*2.4))
@nb.njit(cache=True,fastmath=True)
def _himmel(D,S,p0,p1,p2,gl,ga,gb,gh):
    """himmel: top, midt, horisont + et skaer i retningen ga"""
    h,w,_=D.shape
    for j in range(h):
        for i in range(w):
            y=max(D[j,i,1],0.);e=1-y;az=math.atan2(D[j,i,0],D[j,i,2]);d=(az-ga+math.pi)%(2*math.pi)-math.pi;g=math.exp(-(d/gb)**2)*math.exp(-y/gh)
            a=min(1.,y/.55);a=a*a*(3-2*a);b=math.exp(-y/.13)
            for c in range(3): S[j,i,c]=p1[c]*(1-a)+p0[c]*a+p2[c]*b+gl[c]*g
@nb.njit(cache=True,fastmath=True)
def _stjerner(ud_,M,D,g,CU,pol,e1,e2,rm,dr,la,styr,y1):
    """stjerner / stjernespor: bagudrettet integral langs buen om himmelpolen"""
    H,W=M.shape;R,F=CU.shape;P=F//2
    for j in range(min(H,y1)):
        for i in range(W):
            if M[j,i]<8: continue
            x=i/g;y=j/g;a=int(x);b=int(y);fx=x-a;fy=y-b;a1=min(a+1,D.shape[1]-1);b1=min(b+1,D.shape[0]-1);q0=q1=q2=0.
            w00=(1-fx)*(1-fy);w01=fx*(1-fy);w10=(1-fx)*fy;w11=fx*fy
            q0=D[b,a,0]*w00+D[b,a1,0]*w01+D[b1,a,0]*w10+D[b1,a1,0]*w11;q1=D[b,a,1]*w00+D[b,a1,1]*w01+D[b1,a,1]*w10+D[b1,a1,1]*w11;q2=D[b,a,2]*w00+D[b,a1,2]*w01+D[b1,a,2]*w10+D[b1,a1,2]*w11
            n=1/math.sqrt(q0*q0+q1*q1+q2*q2);c=(q0*pol[0]+q1*pol[1]+q2*pol[2])*n;ro=math.acos(max(-1.,min(1.,c)))
            if ro>=rm: continue
            ph=math.atan2(q0*e2[0]+q1*e2[1]+q2*e2[2],q0*e1[0]+q1*e1[1]+q2*e1[2])+dr;ph=ph%(2*math.pi);fy_=ro/rm*(R-1);yb=int(fy_);yf=fy_-yb;yb1=min(yb+1,R-1);p1=ph/(2*math.pi)*P+P;p0=p1-max(la/(2*math.pi)*P,1.6)
            i1=int(p1);f1=p1-i1;i0=int(p0);f0=p0-i0;i1b=min(i1+1,F-1);i0b=min(i0+1,F-1)
            v=((CU[yb,i1]*(1-f1)+CU[yb,i1b]*f1)-(CU[yb,i0]*(1-f0)+CU[yb,i0b]*f0))*(1-yf)+((CU[yb1,i1]*(1-f1)+CU[yb1,i1b]*f1)-(CU[yb1,i0]*(1-f0)+CU[yb1,i0b]*f0))*yf
            v*=styr*M[j,i]/255.*min(1.,max(0.,q1*n)*5.);ud_[j,i,0]+=v;ud_[j,i,1]+=v*.90;ud_[j,i,2]+=v*.74
@nb.njit(cache=True,fastmath=True)
def _saml(ud_,A0,A1,E0,E1,Ew,S0,S1,WM,FO,FR,VK,am,sk,y0,DI,di,f):
    H,W,_=ud_.shape
    for j in range(H):
        for i in range(W):
            m=A0[j,i,1]/255.;a=A0[j,i,0]/255.;a=a*a;cl=.45+1.1*A0[j,i,2]/255.
            if j<y0:
                g=di*(1-math.exp(-.9))*math.exp(-(y0-j)/f/.06)
                for c in range(3): ud_[j,i,c]=(a*(am[c]+E0[j,i,c])+m*S0[j,i,c]*(1+(cl-1)*sk))*(1-g*.6)+g*(am[c]*.5+S0[j,i,c]*.22+E0[j,i,c]*.035)
                continue
            v=WM[j,i];vk=1-.62*VK[j,i]*(v<1)
            for c in range(3):
                q=a*(am[c]+E0[j,i,c])*vk+m*S0[j,i,c]*(1+(cl-1)*sk) if v<1 else 0.
                if v>0:
                    m1=A1[j,i,1]/255.;a1=A1[j,i,0]/255.;a1=a1*a1;R=FR[j,i];f=FO[j,i];p=R*(a1*(am[c]+E1[j,i,c])*.9+m1*S1[j,i,c])+f*f*.15*(Ew[j,i,c]*.35+am[c]*.4+.16*S1[j,i,c])
                    q=q*(1-v)+p*v
                g=di*(1-math.exp(-min(DI[j,i],15.)*.06));ud_[j,i,c]=q*(1-g*.6)+g*(am[c]*.5+S0[j,i,c]*.22+E0[j,i,c]*.035)
def _tekstur():
    p=os.path.join(HER,'vandtex.npz')
    if not os.path.exists(p):
        from scipy.ndimage import gaussian_filter as G
        r=np.random.default_rng(5);a=sum(G(r.standard_normal((512,512)),s,mode='wrap')*s for s in(3,6.5,14,30));a=(a-a.mean())/a.std();rip=np.clip(.5+a*.19,0,1).astype(np.float32)
        b=G(r.standard_normal((2048,512)),(70,1.5),mode='wrap');b/=b.std();c=G(r.standard_normal((2048,512)),(190,4),mode='wrap');c/=c.std();d=G(r.standard_normal((2048,512)),(22,.9),mode='wrap');d/=d.std();e=b*.55+c*.7+d*.22;flo=np.clip((e+.55)/2.6,0,1).astype(np.float32)
        # stjerner i polaere koordinater om himmelpolen
        R,F=2048,4096;s=np.zeros((R,F),np.float32);n=5200;ro=np.arccos(1-r.random(n)*(1-math.cos(2.0)));ph=r.random(n)*F;st=(1-r.random(n))**-.62*.16;st=np.minimum(st,2.2)
        for q,f,k in zip(ro/2.0*(R-1),ph,st):
            y=int(q)
            for dy,wy in((0,1-q+y),(1,q-y)):
                if y+dy<R: s[y+dy,int(f)%F]+=k*wy
        s=G(s,(.55,0));cu=np.cumsum(np.concatenate([s,s],1).astype(np.float64),1).astype(np.float32);np.savez(p,rip=rip,flo=flo,cu=cu)
    q=np.load(p);return q['rip'],q['flo'],q['cu']
RIP,FLO,CU=_tekstur()
_pe=math.radians(47.);_pa=math.radians(3.);POL=np.array([math.sin(_pa)*math.cos(_pe),math.sin(_pe),math.cos(_pa)*math.cos(_pe)]);E1V=np.cross([0,1.,0],POL);E1V/=np.linalg.norm(E1V);E2V=np.cross(POL,E1V)
TID=dict(  # top, midt, horisont, skaer (lineaert lys), stjerner, omgivelseslys, skyer
 skumring=((.030,.024,.019),(.100,.074,.050),(.150,.100,.055),(.85,.52,.24),.10,(.030,.024,.018),.75),
 nat=((.0026,.0021,.0018),(.0068,.0054,.0042),(.0140,.0105,.0073),(.028,.019,.011),1.,(.0042,.0034,.0026),.35),
 daggry=((.036,.030,.025),(.115,.090,.064),(.185,.132,.084),(.62,.44,.24),.05,(.036,.030,.023),.8),
 dag=((.080,.071,.059),(.150,.131,.106),(.185,.160,.128),(.46,.38,.29),0.,(.088,.078,.064),.9))
def tid(a,b=None,p=0.):
    A=TID[a];B=TID[b or a];return tuple(tuple(ln(x,y,p) for x,y in zip(q,w)) if isinstance(q,tuple) else ln(q,w,p) for q,w in zip(A,B))
_g=(H//GR+1,W//GR+1);_B={k:np.zeros(_g+(3,),np.float32) for k in('E0','E1','Ew','D0','D1','S0','S1')};_U={k:np.zeros(_g+(2,),np.float32) for k in('0','1')};_P={k:np.zeros((H,W),np.float32) for k in('WM','FO','RX','RY','FR','VK','DI')}
_M=np.array([[1/GR,0,0],[0,1/GR,0]],np.float32)
_vs=cv2.WARP_INVERSE_MAP|cv2.INTER_LINEAR
def _op(a,fr=0):
    """net -> fuld stoerrelse, praecist: net-punkt (i,j) ligger paa pixel (i*GR,j*GR)"""
    M=np.array([[1/GR,0,0],[0,1/GR,fr/GR]],np.float32);return cv2.warpAffine(a,M,(W,H-fr),flags=_vs,borderMode=cv2.BORDER_REPLICATE)
def _foto(uv): return cv2.remap(SKOV,(uv[...,0]%SW).astype(np.float32),uv[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def sted(k,t,lys,tm,bred=1.9,uro=1.,spor=0.,drej=0.,skaer=0.,st=1.,stj=1.,dis=.5,foto=0.):
    """tegner stedet. lys = [(x,y,z,(r,g,b),radius)], tm = tid(...). Giver (billede i lineaert lys, vandmaske, krusning x, krusning y, spejling)"""
    LY=np.array([[l[0],l[1],l[2],*l[3],l[4]] for l in lys] or [[0,1,0,0,0,0,1.]],np.float64);B=_B
    _net(k.C,k.r,k.u,k.w,float(k.f),float(k.cx),float(k.cy),_g[1],_g[0],GR,(U0+foto/360*SW)%SW,SW,SH,H0,RV,LY,B['E0'],B['E1'],B['Ew'],_U['0'],_U['1'],B['D0'],B['D1'])
    top,mi,ho,gl,sn,am,sky=tm;a=[np.array(q,np.float64) for q in(top,mi,ho,gl)]
    _himmel(B['D0'],B['S0'],a[0],a[1],a[2],a[3],skaer,.62,.30);_himmel(B['D1'],B['S1'],a[0],a[1],a[2],a[3],skaer,.62,.30)
    hy=[k.cy+(-k.w[1]-((x-k.cx)/k.f)*k.r[1])/(-k.u[1]/k.f) if abs(k.u[1])>1e-3 else 0 for x in(0,W)];y0=int(min(H,max(0,min(hy)-2))) if k.u[1]>.05 else 0
    p=_P;p['WM'][:]=0;p['VK'][:]=0;p['RX'][:]=0;p['RY'][:]=0;p['FR'][:]=0
    if y0<H: _vand(k.C,k.r,k.u,k.w,float(k.f),float(k.cx),float(k.cy),y0,p['WM'],p['FO'],p['RX'],p['RY'],p['FR'],p['VK'],p['DI'],RIP,FLO,st,t,bred,uro)
    # u-koordinaten maa ikke springe midt i nettet
    for q in _U.values():
        u=q[...,0];m=u[_g[0]//2,_g[1]//2];u[u<m-SW/2]+=SW;u[u>m+SW/2]-=SW
    A0=_foto(_op(_U['0']));E0=_op(B['E0']);S0=_op(B['S0']);A1=np.zeros_like(A0);E1=np.zeros_like(E0);Ew=np.zeros_like(E0);S1=np.zeros_like(S0)
    if y0<H:
        u=_op(_U['1'],y0);kx=SW/(2*math.pi*k.f);u[...,0]+=p['RX'][y0:]*kx;u[...,1]+=p['RY'][y0:]*kx;A1[y0:]=_foto(u);E1[y0:]=_op(B['E1'],y0);Ew[y0:]=_op(B['Ew'],y0);S1[y0:]=_op(B['S1'],y0)
        A1[y0:]=cv2.blur(cv2.blur(A1[y0:],(5,41)),(3,25))
    I=np.empty((H,W,3),np.float32);_saml(I,A0,A1,E0,E1,Ew,S0,S1,p['WM'],p['FO'],p['FR'],p['VK'],np.array(am,np.float64),float(sky),y0,p['DI'],float(dis),float(k.f))
    if sn*stj>.01: _stjerner(I,A0[...,1],B['D0'],float(GR),CU,POL,E1V,E2V,2.0,float(drej),float(spor),float(sn*stj*.55),H if k.u[1]<.05 else min(H,int(max(hy))+4))
    return I,p['WM'],p['RX'],p['RY'],p['FR'],y0
