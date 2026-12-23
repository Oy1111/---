"""ting med rigtigt midtpunkt, papir, telefon, roeg, lyskegler, mosaik af blade, popcorn"""
from scene import *
from grund import _mk,_korn
# navn: (b,h,x,y,px) fra Blender-kameraet -> tingens nulpunkt i billedet og punkter pr. meter
KA=dict(glas=(.30,.30,.028,-.026,900),smoeg=(.110,.040,.004,-.004,900),paraply=(1.75,1.75,.30,-.30,820),stol=(1.75,1.75,.32,-.32,560),trampolin=(5,5,.72,-.72,1000),rist=(.50,.60,0,0,900),noegle=(.115,.23,.008,-.020,900),bil=(3.1,5.4,.42,-.18,1250),flaske=(.20,.40,.03,-.025,900),bold=(.42,.42,.075,-.075,330),stoevler=(.86,.86,.10,-.10,620),ur=(.40,.40,.02,-.02,980),armur=(.060,.235,.002,-.022,1250),shot=(.125,.125,.024,-.024,330),blister=(.090,.180,.004,-.004,900),pille=(.030,.030,.002,-.002,170),prop=(.075,.075,.010,-.010,330),popcorn=(.056,.056,.004,-.004,230),moent=(.036,.036,.0015,-.0015,460),stolpe=(1.4,1.4,.42,-.42,560),daase=(.105,.165,.010,-.010,560),haand=(.50,.80,.05,-.20,1100))
def _kn(n): return n if n in KA else n.rstrip('0123456789')
def ppm(n): b,h,x,y,p=KA[_kn(n)];return p/max(b,h)
@functools.lru_cache(128)
def udenskygge(navn):
    """tingen alene + sloeret skygge for sig (til ting, der drejer eller flyver)"""
    m=ting(navn)[0].copy();a=m[...,3];s=(m[...,:3].max(2)<.0012)&(a<.93);k=cv2.erode((~s).astype(np.uint8),np.ones((2,2)));m*=k[...,None];b=cv2.GaussianBlur(np.pad(m[...,3],((40,40),(40,40))),(0,0),7);q=np.zeros(b.shape+(4,),np.float32);q[...,3]=b;return _mk(m),_mk(q)
def tg(o,navn,Mc,x,y,sk=1.,v=0.,al=1.,lys=1.,fx=1.,fy=1.,skyg=None,sol=SK,mm=None):
    """tingen med sit nulpunkt ved (x,y); sk = verdenspunkter pr. meter/1000. skyg=hoejde: egen skygge i stedet for den indbagte"""
    n=_kn(navn);b,h,cx,cy,p=KA[n];k=p/max(b,h);s=sk*1000/k;ox,oy=cx*k*s*fx,-cy*k*s*fy;c,q=math.cos(v),math.sin(v)
    if skyg is None: laeg(o,mm or ting(navn),Mc,x+c*ox-q*oy,y+q*ox+c*oy,s,v,al,lys,fx,fy);return
    m,g=udenskygge(navn);laeg(o,g,Mc,x+c*ox-q*oy+SK[0]*skyg,y+q*ox+c*oy+SK[1]*skyg,s*(1+skyg*.0002),v,.62*al,1.,fx,fy);laeg(o,m,Mc,x+c*ox-q*oy,y+q*ox+c*oy,s,v,al,lys,fx,fy)
class Ark:
    """tegnet flade (papir, telefon, maatte ...) med egen skygge. tegn(c,w,h) i skia"""
    def __init__(s,w,h,tegn,rund=0,papir=.05,fold=0.,seed=0,sk=1.,kant=True):
        f=Flade(w,h);f.c.save()
        if rund: f.c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(w,h),rund,rund),True)
        tegn(f.c,w,h);f.c.restore();a=f.arr();n=stoej(h,w,90,seed+3,5);g=np.random.default_rng(seed).normal(0,1,(h,w)).astype(np.float32);a[...,:3]*=(1+papir*(n-.5)*2+papir*.35*g)[...,None]
        if fold:
            q=stoej(h,w,150,seed+9,3);d=cv2.Sobel(cv2.GaussianBlur(np.abs(q-.5),(0,0),2.),cv2.CV_32F,1,1,ksize=3)*30;a[...,:3]*=np.clip(1+fold*np.clip(d+(q-.5)*.6,-1,1),.3,1.5)[...,None]
        s.m=_mk(a);b=np.pad(a[...,3],((50,50),(50,50)));q=np.zeros(b.shape+(4,),np.float32);q[...,3]=cv2.GaussianBlur(b,(0,0),6);s.s1=_mk(q);q=q.copy();q[...,3]=cv2.GaussianBlur(b,(0,0),20);s.s2=_mk(q);s.w,s.h=w,h
    def tegn(s,o,Mc,x,y,sk=1.,v=0.,al=1.,lys=1.,fx=1.,fy=1.,z=4.):
        laeg(o,s.s1 if z<30 else s.s2,Mc,x+SK[0]*z,y+SK[1]*z,sk,v,(.62 if z<30 else .5)*al,1.,fx,fy);laeg(o,s.m,Mc,x,y,sk,v,al,lys,fx,fy)
def tx(c,s,x,y,f,st,col=(.02,.02,.02),mid=False,mel=0.,a=1.): return skriv(c,s,x,y,f,st,pn(col,a),mid,mel)
def rk(c,x,y,w,h,col,r=0,a=1.,ram=0.): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),pn(col,a,ram))
# ---------- roeg og stoev
_ST=[cv2.resize(np.tile(np.random.default_rng(80+i).random((n,n)).astype(np.float32),(3,3)),(1536,1536),interpolation=cv2.INTER_CUBIC)[512:1024,512:1024].copy() for i,n in enumerate((6,12,24,48,96))]   # kan gentages uden soem
def _fbm(x,y,okt=5,v=0.):
    o=0.;a=.5
    for i in range(okt): o=o+a*cv2.remap(_ST[i],((x+i*37.3)%512).astype(np.float32),((y+i*91.7+v*(i+1)*9)%512).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);a*=.55
    return o
_rx,_ry=np.meshgrid(np.arange(270,dtype=np.float32)*4+2,np.arange(480,dtype=np.float32)*4+2)
def roeg(o,t,maske,vind=(300.,-260.),col=(.80,.79,.77),st=1.,sk=.33,taerskel=.42,seed=0.):
    """bloed roeg paa skaermen. maske: funktion (X,Y)->taethed 0..n (270x480)"""
    m=maske(_rx,_ry)
    if m.max()<.01: return
    x=(_rx-vind[0]*t)*sk+seed;y=(_ry-vind[1]*t)*sk;wx=_fbm(x*.6+3,y*.6+9,3,t*1.2)-.45;wy=_fbm(x*.6+70,y*.6+31,3,t*1.1)-.45;d=_fbm(x+wx*95,y+wy*95,5,t*2.);a=np.clip((d*1.18-taerskel)*2.3*np.minimum(m,1)+np.maximum(m-1,0),0,1)*st*np.clip(m,0,1);l=.72+.55*np.clip(d-_fbm(x+wx*95-7,y+wy*95-7,4,t*2.),-.4,.4)*1.6;a=cv2.resize(cv2.GaussianBlur(a,(0,0),.8),(W,H),interpolation=cv2.INTER_CUBIC)[...,None];l=cv2.resize(l,(W,H),interpolation=cv2.INTER_LINEAR)[...,None];a=np.clip(a,0,1);o*=1-a;o+=a*l*np.array(col,np.float32)
def fane(x0,y0,vx,vy,L,b0,b1,op=1.):
    """maske: roegfane fra (x0,y0) i retning (vx,vy), laengde L"""
    n=math.hypot(vx,vy);vx/=n;vy/=n
    def f(X,Y): u=(X-x0)*vx+(Y-y0)*vy;w=-(X-x0)*vy+(Y-y0)*vx;b=b0+(b1-b0)*np.clip(u/max(L,1),0,1);return op*np.exp(-(w/b)**2)*np.clip(u/20,0,1)*np.clip((L-u)/(L*.45),0,1)
    return f
# ---------- blade, der samler sig (baglaens film af at blive blaest vaek)
class Samling(Blade):
    """n blade lagt i en maske; flyver ind og ligger faerdigt til tiden ta. tv: hvornaar de maa blaese vaek igen"""
    def __init__(s,n,rng,maske,x0,y0,ta,k=1.,st=(48,78),v=None,ind=.45,skala=.5,fra=None,styrke=2600.,loeft=900.,orden=False,**kw):
        super().__init__(n,rng,(0,0,1,1),st=st,v=v,skala=skala,**kw);yy,xx=np.nonzero(maske>.5);p=maske[yy,xx].astype(np.float64);i=rng.choice(len(yy),n,p=p/p.sum());s.P0[:,0]=x0+xx[i]*k+rng.uniform(-.5,.5,n)*k;s.P0[:,1]=y0+yy[i]*k+rng.uniform(-.5,.5,n)*k;s.ta,s.ind=ta,ind;s.styrke,s.loeft,s.fra=styrke,loeft,fra;s.cx,s.cy=s.P0[:,0].mean(),s.P0[:,1].mean();s.br=max(np.ptp(s.P0[:,0]),np.ptp(s.P0[:,1]))
    def klar(s,a,F,DY,ST,HVI=(),gust=None,sd=1.):
        n=int(s.ind*30)+2;x,y=(s.cx,s.cy) if s.fra is None else s.fra;gu=np.zeros((n,2))
        if s.fra is not None: d=math.hypot(s.cx-x,s.cy-y)+1;gu[:]=((x-s.cx)/d*s.styrke*.8,(y-s.cy)/d*s.styrke*.8)
        r=s.rel.copy();s.rel=np.full(s.n,-1e9)+0;Blade.koer(s,0.,n,None,[(0.,s.cx,s.cy,s.br*.8,s.styrke,s.loeft,.30)],(),gu,g=700.,sd=sd+3);s.rv=s.ud[::-1].copy();s.rv[...,6:9]*=-1;s.rel=np.maximum(r,s.ta+.02);Blade.koer(s,a,F,DY,ST,HVI,gust,sd=sd);s.a0=s.ta-(n-2)/30;s.nr=n;return s
    def til(s,t):
        if t<s.ta: return s.rv[min(max(int(round((t-s.ta)*30))+s.nr-1,0),s.nr-1)]
        return Blade.til(s,t)
def ordflade(s,h,f='vej',straek=1.22,mel=0.,tyk=0):
    st=h/straek/cap(f);w=int(bred(s,f,st)+mel*st*len(s))+40;q=Flade(w,int(h*1.5));q.c.translate(0,h*1.2);q.c.scale(1,straek);skriv(q.c,s,w/2,0,f,st,pn((1,1,1)),mel=mel);m=q.arr()[...,3]
    return cv2.dilate(m,np.ones((tyk,tyk))) if tyk else m                # grundlinje ved y=1.2h, midten af store bogstaver ved .7h
def popmip():
    o=[]
    for i in range(6):
        m,_=udenskygge('popcorn%d'%i);a=m[0];k=236/max(a.shape[:2])*1.25;b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);q=np.zeros((256,256,4),np.float32);h,w=b.shape[:2];b=b[max(0,(h-256)//2):,max(0,(w-256)//2):][:256,:256];h,w=b.shape[:2];q[(256-h)//2:(256-h)//2+h,(256-w)//2:(256-w)//2+w]=b;o.append(np.clip(q,0,1))
    from motor import _mips
    return tuple(np.ascontiguousarray(m) for m in _mips(np.stack(o)))

from grund import _laeg
def laegA(o,mm,Mc,x,y,A2,al=1.,lys=1.):
    """som laeg, men med fri matrix (p,q,r,s) fra billedpunkter til verden"""
    a,b,tx_,c,d,ty=Mc;X,Y=pkt(Mc,x,y);p,q,r,s=A2;A,B,C,D_=a*p+b*r,a*q+b*s,c*p+d*r,c*q+d*s;z=math.sqrt(p*p+r*r)*zv(Mc)[0];i=0
    while i<len(mm)-1 and z*2**i<.6: i+=1
    if al<=.003: return
    qx=mm[0].shape[1]/mm[i].shape[1];qy=mm[0].shape[0]/mm[i].shape[0];_laeg(o,mm[i],X,Y,A*qx,B*qy,C*qx,D_*qy,al,lys,lys,lys)
def pisk(o,dx,dy=0.):
    """retningssloering (hele billedet), laengde i punkter"""
    L=math.hypot(dx,dy)
    if L<4: return
    if abs(dy)<1: o[:]=cv2.blur(o,(int(L)|1,1),borderType=cv2.BORDER_REPLICATE);return
    if abs(dx)<1: o[:]=cv2.blur(o,(1,int(L)|1),borderType=cv2.BORDER_REPLICATE);return
    n=max(3,min(9,int(L/8)));q=np.zeros_like(o)
    for i in range(n): k=(i+.5)/n-.5;q+=cv2.warpAffine(o,np.float32([[1,0,dx*k],[0,1,dy*k]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    o[:]=q/n
def drejsloer(o,v,cx=540.,cy=960.,z=0.,n=0):
    """sloering ved drejning v (rad) og zoom z (andel) om et punkt; regnes i halv stoerrelse"""
    L=max(abs(v),abs(z))*900
    if L<6: return
    n=n or int(min(max(L/11,6),22));h=cv2.resize(o,(W//2,H//2),interpolation=cv2.INTER_AREA);q=np.zeros_like(h);cx,cy=cx/2,cy/2
    for i in range(n): k=(i+.5)/n-.5;c,s=math.cos(v*k)*(1+z*k),math.sin(v*k)*(1+z*k);q+=cv2.warpAffine(h,np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(W//2,H//2),borderMode=cv2.BORDER_REPLICATE)
    q=cv2.resize(q/n,(W,H),interpolation=cv2.INTER_LINEAR);k=min(L/26,1.);o*=1-k;o+=q*k
def uskarp(o,r):
    """ude af fokus, r i punkter"""
    if r<.6: return
    f=1 if r<4 else (2 if r<9 else 4);q=o if f==1 else cv2.resize(o,(W//f,H//f),interpolation=cv2.INTER_AREA);m=max(1,int(round(r/f)));K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*m+1,2*m+1)).astype(np.float32);q=cv2.filter2D(q,-1,K/K.sum(),borderType=cv2.BORDER_REPLICATE);q=cv2.GaussianBlur(q,(0,0),max(.6,m*.35));o[:]=q if f==1 else cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR)
def maerke(w,h,tegn):
    """tegning uden bund: (billede, sloeret skygge)"""
    f=Flade(w,h);tegn(f.c,w,h);a=f.arr();q=np.zeros((h+60,w+60,4),np.float32);q[...,3]=cv2.GaussianBlur(np.pad(a[...,3],((30,30),(30,30))),(0,0),6);return _mk(a),_mk(q)
def lmaerke(o,m,Mc,x,y,sk=1.,v=0.,al=1.,lys=1.,fx=1.,fy=1.,z=0.):
    if z>0: laeg(o,m[1],Mc,x+SK[0]*z,y+SK[1]*z,sk,v,.55*al,1.,fx,fy)
    laeg(o,m[0],Mc,x,y,sk,v,al,lys,fx,fy)
def glimt(o,x,y,r,st,col=(1.,.97,.9),v=.3):
    """stjerneglimt paa skaermen"""
    if st<.02: return
    R=int(r*3);x0,x1,y0,y1=int(max(0,x-R)),int(min(W,x+R)),int(max(0,y-R)),int(min(H,y+R))
    if x1-x0<2 or y1-y0<2: return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);dx,dy=xx-x,yy-y;c,s=math.cos(v),math.sin(v);u,w=np.abs(dx*c+dy*s),np.abs(-dx*s+dy*c);d=np.hypot(dx,dy);e=np.exp(-(d/(r*.16))**2)*2.4+np.exp(-w/(r*.030))*np.exp(-u/(r*.55))+np.exp(-u/(r*.030))*np.exp(-w/(r*.55))+np.exp(-d/(r*.4))*.16;o[y0:y1,x0:x1]+=(e*st)[...,None]*np.array(col,np.float32)
