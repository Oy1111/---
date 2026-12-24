"""Gaarden rundt om os: tre panoramaer (dag, solnedgang, nat), et kamera, der staar midt i gaarden, lyset paa tingene, og det, der ligger paa jorden."""
from frynse import *
LA0,LA1=-65.,90.; KH=1.55                                                       # panoramaets hoejder, kameraets hoejde i meter
EKSP=dict(dag=.82,gylden=.80,nat=.66)
@functools.lru_cache(None)
def pano(n):
    """-> (billede float32 med 80 soejler rundt om kanten, bredde)"""
    f=os.path.join(ROD,'gaard','pano_%s_f.npy'%n)
    if not os.path.exists(f):
        g=os.path.join(ROD,'gaard','pano_%s.npy'%n)
        if not os.path.exists(g): g=os.path.join(ROD,'gaard',dict(dag='t_dag.npy',gylden='t_gyl.npy',nat='t_nat.npy')[n]); a=np.load(g).astype(f32); a=np.minimum(a,30.)*EKSP[n]; return np.ascontiguousarray(np.hstack([a[:,-80:],a,a[:,:80]])),a.shape[1]
        a=np.load(g).astype(f32); a=np.minimum(a,30.)*EKSP[n]; np.save(f+'.%d.npy'%os.getpid(),np.hstack([a[:,-80:],a,a[:,:80]])); os.replace(f+'.%d.npy'%os.getpid(),f)
    m=np.load(f,mmap_mode='r'); return np.asarray(m),m.shape[1]-160
class Kamera:
    """az: hvor vi kigger hen (0 = det roede hus, med uret), ti: opad (grader), fov: vandret synsfelt, rul: haeldning"""
    def __init__(s,az=0.,ti=8.,fov=52.,rul=0.,h=KH): s.az,s.ti,s.fov,s.rul,s.h=az,ti,fov,rul,h; s.f=W/2/math.tan(math.radians(fov)/2)
    def straale(s,X,Y):
        """billedpunkt (enheder) -> azimut (radianer, uden spring), hoejde"""
        x,y=X-W/2,Y-H/2; r=math.radians(-s.rul); c,q=math.cos(r),math.sin(r); x,y=x*c-y*q,x*q+y*c; t=math.radians(s.ti); fr=s.f*math.cos(t)+y*math.sin(t); up=s.f*math.sin(t)-y*math.cos(t); return np.arctan2(x,fr)+math.radians(s.az),np.arctan2(up,np.hypot(x,fr))
    def punkt(s,x,y,z):
        """punkt i gaarden (meter: x oest, y nord, z op, kameraet i (0,0,h)) -> billedets X, Y, afstand"""
        a=math.radians(s.az); r=x*math.cos(a)-y*math.sin(a); f=x*math.sin(a)+y*math.cos(a); u=z-s.h; t=math.radians(s.ti); d=f*math.cos(t)+u*math.sin(t); v=u*math.cos(t)-f*math.sin(t); d_=np.maximum(d,1e-3); X,Y=r/d_*s.f,-v/d_*s.f; q=math.radians(-s.rul); return W/2+X*math.cos(q)+Y*math.sin(q),H/2-X*math.sin(q)+Y*math.cos(q),d
def gaard(k,lys=(1,0,0),slor_=1.6,ek=1.):
    """gaarden set gennem kameraet k. lys = vaegt paa (dag, solnedgang, nat)"""
    op=k.ti+math.degrees(math.atan(H/2/k.f))>84 or abs(k.rul)>20; q=2 if op else 16; w,h=BW//q+(0 if op else 2),BH//q+(0 if op else 2); X=((np.arange(w)+(.5 if op else 0))*q)/SK; Y=((np.arange(h)+(.5 if op else 0))*q)/SK; X,Y=np.meshgrid(X,Y); az,ho=k.straale(X,Y); I=None
    for n,v in zip(('dag','gylden','nat'),lys):
        if v<=.002: continue
        P,b=pano(n); u=az/(2*pi)+.5
        if op: u=np.mod(u,1.)
        else: u=u-math.floor(float(u.min()))
        U=u*b-.5+80; Vv=(LA1-np.degrees(ho))/(LA1-LA0)*P.shape[0]-.5
        if not op:
            M=np.float32([[q,0,0],[0,q,0]]); U,Vv=[cv2.warpAffine(z.astype(f32),M,(BW,BH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for z in (U,Vv)]
        if U.max()>P.shape[1]-2: a,b2=np.asarray(P),b; U1=np.where(U>b+79,U-b,U).astype(f32); J=cv2.remap(a,U1,Vv.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        else: J=cv2.remap(P,U.astype(f32),Vv.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if op: J=cv2.resize(J,(BW,BH),interpolation=cv2.INTER_LINEAR)
        I=J*v if I is None else I+J*v
    I=slor(I,slor_*SK); return I*ek if ek!=1 else I
# ---------- lyset paa piñataer og flag, saa det passer med gaarden
SOLE=dict(dag=(-30.,46.,(1.62,1.46,1.18),(.50,.56,.68)),gylden=(60.,31.,(1.75,1.05,.60),(.56,.47,.60)),nat=(0.,75.,(1.05,.74,.46),(.34,.33,.50)))
def lys_paa(k,lys=(1,0,0)):
    """-> dict til tegn(): solens retning set fra kameraet, solens farve, skyggens farve, og bag = hvor meget lyset kommer bagfra (0-1)"""
    S=np.zeros(3); sc=np.zeros(3); am=np.zeros(3); bag=0.
    for n,v in zip(('dag','gylden','nat'),lys):
        if v<=0: continue
        az,h,c,a=SOLE[n]; d=math.radians(az-k.az); h=math.radians(h)
        if n=='nat': q=np.array([-.35,-.80,.55])
        else:
            f=math.cos(d)*math.cos(h); q=np.array([math.sin(d)*math.cos(h),-math.sin(h),-f]); bag+=v*max(0.,f); q[2]=max(q[2],.34); q[0]=q[0] if abs(q[0])>.25 else math.copysign(.25,q[0] if q[0] else -1)
        S+=v*q/np.linalg.norm(q); sc+=v*np.array(c); am+=v*np.array(a)
    return dict(sol=S/np.linalg.norm(S),sc=tuple(sc*(1-.18*bag)),am=tuple(am*(1+.35*bag)),gen=.55+.9*bag,bag=bag)
# ---------- det, der ligger paa jorden
FEST=['#ff2f8e','#ff7a1a','#ffc91f','#27c24c','#10b8c9','#7a3cf0','#f4f1ea','#1f4fe0']
FL=np.array([hexf(q) for q in FEST],f32)
@functools.lru_cache(None)
def _strøelse(n=5200,seed=11):
    r=np.random.default_rng(seed); R=1.35+5.4*r.random(n)**.75; a=r.uniform(0,2*pi,n); return np.stack([R*np.sin(a),R*np.cos(a),r.uniform(.028,.060,n),r.uniform(.016,.040,n),r.uniform(0,pi,n),r.integers(0,len(FL),n),r.uniform(-1.,52.,n),r.random(n)],1)
def jord(I,k,t,lys=(1,0,0),maengde=1.,bunke=()):
    """konfetti paa brostenene; der kommer mere, jo laengere vi er. bunke = [(azimut, afstand, bredde i m, antal, tid)] ekstra lige der, hvor en piñata er gaaet i stykker"""
    if k.ti-math.degrees(math.atan(H/2/k.f))>-6: return I
    D=_strøelse(); D=D[D[:,6]<t*maengde+(6 if maengde>0 else -99)]
    for j,(az,af,br,n,t0) in enumerate(bunke):
        if t<t0: continue
        r=np.random.default_rng(int(az*7+n)+j); a=math.radians(az); cx,cy=af*math.sin(a),af*math.cos(a); q=np.stack([cx+r.normal(0,br,n),cy+r.normal(0,br*.8,n),r.uniform(.03,.065,n),r.uniform(.018,.044,n),r.uniform(0,pi,n),r.integers(0,len(FL),n),t0+r.random(n)*.9,r.random(n)],1); D=np.concatenate([D,q[q[:,6]<t]])
    if not len(D): return I
    X,Y,d=k.punkt(D[:,0],D[:,1],0.*D[:,0]+.004); ok=(d>.5)&(X>-60)&(X<W+60)&(Y<H+50)&(Y>H*.4); D,X,Y,d=D[ok],X[ok],Y[ok],d[ok]
    if not len(D): return I
    dx,dy=D[:,2]*np.cos(D[:,4]),D[:,2]*np.sin(D[:,4]); X2,Y2,_=k.punkt(D[:,0]+dx,D[:,1]+dy,0.*dx+.004+.02*D[:,7]); vx,vy=(X2-X)*SK,(Y2-Y)*SK; L=np.hypot(vx,vy)+1e-3; L_=lys_paa(k,lys); m=np.array(L_['sc'])*.42+np.array(L_['am'])*.62
    P=np.zeros((len(D),16),f32); P[:,0]=X*SK; P[:,1]=Y*SK; P[:,2]=vx/L; P[:,3]=vy/L; P[:,4]=(D[:,7]-.5)*.3; P[:,5]=np.maximum(L,1.6); pxm=k.f/d*SK; P[:,6]=P[:,7]=np.maximum(D[:,3]*pxm*(.35+.65*np.abs(vx/L)*0+.65*np.abs(np.cos(D[:,4]))*.6),1.4*SK); P[:,8:11]=FL[D[:,5].astype(int)]*m*(.72+.55*D[:,7:8]); P[:,11]=1; P[:,12]=1.05; P[:,13]=D[:,7]; P[:,14]=1; P[:,15]=1; P=P[np.argsort(-d)]
    B=np.dstack([I,np.ones(I.shape[:2],f32)]).astype(f32); Q=P.copy(); Q[:,8:11]=0; _skyg(B,Q,3.*SK); _strim(B,P,_crepe(),0.,0.,0.); I[...]=B[...,:3]; return I
@njit(fastmath=True,cache=True)
def _skyg(B,P,s):
    h,w,_=B.shape
    for i in range(P.shape[0]):
        cx=P[i,0]+P[i,2]*P[i,5]*.5+s*.6; cy=P[i,1]+P[i,3]*P[i,5]*.5+s*.8; r=max(P[i,5],P[i,6])*.62+s; q=max(2.,r*.55)
        for y in range(max(0,int(cy-q)),min(h,int(cy+q)+1)):
            for x in range(max(0,int(cx-r)),min(w,int(cx+r)+1)):
                d=((x-cx)/r)**2+((y-cy)/q)**2
                if d<1:
                    c=1-.42*(1-d); B[y,x,0]*=c; B[y,x,1]*=c; B[y,x,2]*=c
__all__=[n for n in dir() if not n.startswith('__')]
