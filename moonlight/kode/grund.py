"""grund: film-stykker, maaneskins-farver, maanen (NASA's kort paa en kugle), karaoke-ord og smaa hjaelpere. Alt er BGR uint8"""
import cv2,numpy as np,os,json,math
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
HER=os.path.dirname(os.path.abspath(__file__));KS=os.environ.get('KS',os.path.join(HER,'..'));BIL=KS+'/bil/';FT=os.environ.get('FT',HER+'/ttf/')
W,H,N=1080,1920,1634;TOT=N/30;SL=TOT/108;D0=.085                               # SL = et slag, D0 = foerste etter
INFO=json.load(open(BIL+'info.json'))
LYR={l['k']:l for l in json.load(open(KS+'/lyd/ordtider.json'))}
kl=lambda x,a=0.,b=1.:max(a,min(b,x))
def bl(a,b,x): u=kl((x-a)/(b-a) if b!=a else float(x>=a));return u*u*(3-2*u)
ud=lambda x,p=3:1-(1-kl(x))**p
ind=lambda x,p=3:kl(x)**p
def bag(x,s=1.7): x=kl(x)-1;return x*x*((s+1)*x+s)+1
def slag(t,k=6.): return math.exp(-k*(((t-D0)/SL)%1)*SL)                             # 1 paa slaget, falder hurtigt
def takt(t,k=4.): return math.exp(-k*(((t-D0)/(4*SL))%1)*4*SL)
# ---------------------------------------------------------------- film
AKT=dict(taage=(.012,.105,.985,.868),natbil=(.012,.105,.985,.868),skive2=(.012,.105,.985,.868))
STD=(.014,.014,.986,.986)
HDK={n for n in INFO if INFO[n]['w']>=1400}
@lru_cache(maxsize=40)
def raa(n,i):
    f=cv2.imread('%s%s/%05d.jpg'%(BIL,n,i));return cv2.resize(f[::2],(f.shape[1],f.shape[0]),interpolation=cv2.INTER_CUBIC) if n=='line' else f
@lru_cache(maxsize=24)
def maske(n,i): return cv2.imread('%s%s/m%05d.png'%(BIL,n,i),0)
def nr(n,i): return int(kl(int(i),0,INFO[n]['n']-1))
def matrix(n,cx,cy,z,rot,b,h,flip=False):
    q=INFO[n];x0,y0,x1,y1=AKT.get(n,STD);sw,sh=q['w'],q['h'];s=h/((y1-y0)*sh)*z;hw=b/2/s;hh=h/2/s
    X=cx*sw;Y=(y0+(y1-y0)*cy)*sh;X=(x0+x1)/2*sw if (x1-x0)*sw<2*hw else kl(X,x0*sw+hw,x1*sw-hw);Y=(y0+y1)/2*sh if (y1-y0)*sh<=2*hh+.01 else kl(Y,y0*sh+hh,y1*sh-hh)
    c,d=math.cos(rot)/s,math.sin(rot)/s;f=-1 if flip else 1
    return np.array([[c*f,d*f,X-(c*b/2+d*h/2)*f],[-d,c,Y+d*b/2-c*h/2]],np.float32),s
def klip(n,i,cx=.5,cy=.5,z=1.,rot=0.,b=W,h=H,flip=False,mk=False):
    """udsnit af filmbillede i, midt i (cx,cy) af billedet; z=1 fylder hoejden"""
    i=nr(n,i);M,s=matrix(n,cx,cy,z,rot,b,h,flip);f=maske(n,i) if mk else raa(n,i)
    I=cv2.warpAffine(f,M,(b,h),flags=(cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA if s<.5 else cv2.INTER_LINEAR)|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    if s>2.2 and not mk: g=cv2.GaussianBlur(I,(0,0),s*.62);I=cv2.addWeighted(I,1.75,g,-.75,0)
    return I
def sted(n,px,py,cx=.5,cy=.5,z=1.,rot=0.,b=W,h=H,flip=False):
    """hvor paa skaermen punktet (px,py) i filmbilledet (andele af hele billedet) ligger"""
    M,s=matrix(n,cx,cy,z,rot,b,h,flip);A=np.vstack([M,[0,0,1]]);p=np.linalg.inv(A)@np.array([px*INFO[n]['w'],py*INFO[n]['h'],1]);return float(p[0]),float(p[1])
def tid(n,t,t0,i0=0,fart=1.): return i0+(t-t0)*INFO[n]['fps']*fart
# ---------------------------------------------------------------- farver
def _lut(P):
    x=np.arange(256);L=np.stack([np.interp(x,[p[0] for p in P],[p[1][k] for p in P]) for k in range(3)],1);return L.clip(0,255).astype(np.uint8).reshape(256,1,3)
DUO=_lut([(0,(26,12,6)),(40,(58,34,20)),(110,(142,103,76)),(190,(224,198,174)),(255,(255,249,241))])        # sort -> skiferblaa -> maanegraa (coverets farver)
ROSA=_lut([(0,(26,10,12)),(50,(70,34,44)),(120,(150,104,150)),(195,(220,196,232)),(255,(252,246,255))])
SEP=_lut([(0,(10,12,20)),(50,(30,44,66)),(120,(84,122,158)),(195,(178,212,234)),(255,(236,248,255))])
def niv(lo,hi,g=1.):
    x=((np.arange(256)-lo)/(hi-lo)).clip(0,1)**g*255;return x.astype(np.uint8)
def duo(I,lo=8,hi=236,g=1.,L=DUO):
    y=cv2.LUT(cv2.cvtColor(I,cv2.COLOR_BGR2GRAY),niv(lo,hi,g));return cv2.LUT(cv2.merge([y,y,y]),L)
_K=np.array([[1.,0,0],[0,1,0],[0,0,1]],np.float32)
def _mat(m,tone,g=1.):
    G=np.array([[.114,.587,.299]]*3,np.float32);return np.diag(np.array(tone,np.float32))@((1-m)*G+m*np.eye(3,dtype=np.float32))*g
M_HD=_mat(.86,(1.05,1.0,.95));M_BL=_mat(.42,(1.14,1.0,.86))
def hd(I,lys=1.04): I=cv2.transform(I,M_HD*lys);return cv2.add(I,(13,6,3,0))
def blaa(I,m=.55,lo=10,hi=236,g=1.,L=DUO): return cv2.addWeighted(cv2.transform(I,M_BL),1-m,duo(I,lo,hi,g,L),m,0)
TONE=np.interp(np.arange(256),[0,40,100,170,225,255],[0,37,90,142,176,192]).round().astype(np.uint8)
def lysstyrke(I,f):
    return I if abs(f-1)<.004 else cv2.convertScaleAbs(I,alpha=f)
# ---------------------------------------------------------------- lag
def laeg(I,S,A,x,y,al=1.):
    """S (BGR) med alfa A (uint8 eller float) paa I med oeverste venstre hjoerne i (x,y)"""
    x,y=int(round(x)),int(round(y));h,w=A.shape[:2];a,b=max(0,x),max(0,y);c,d=min(I.shape[1],x+w),min(I.shape[0],y+h)
    if a>=c or b>=d or al<=.003: return I
    q=A[b-y:d-y,a-x:c-x].astype(np.float32)*((1/255. if A.dtype==np.uint8 else 1.)*al);R=I[b:d,a:c];q=q[...,None]
    s=S[b-y:d-y,a-x:c-x] if isinstance(S,np.ndarray) and S.ndim==3 else np.float32(S)
    I[b:d,a:c]=(R*(1-q)+s*q+.5).astype(np.uint8);return I
def plus(I,A,col,x,y,al=1.):
    """laegger lys til: A (float32 0-1) gange farve"""
    x,y=int(round(x)),int(round(y));h,w=A.shape[:2];a,b=max(0,x),max(0,y);c,d=min(I.shape[1],x+w),min(I.shape[0],y+h)
    if a>=c or b>=d or al<=.003: return I
    q=A[b-y:d-y,a-x:c-x][...,None]*(np.float32(col)*al);r=I[b:d,a:c].astype(np.float32);I[b:d,a:c]=(r+q*(1-r/330.)).clip(0,255).astype(np.uint8);return I
@lru_cache(maxsize=64)
def skaer(R,p=2.2):
    y,x=np.mgrid[-R:R+1,-R:R+1].astype(np.float32)/R;return (np.clip(1-np.sqrt(x*x+y*y),0,1)**p).astype(np.float32)
_gy,_gx=np.mgrid[0:120,0:68].astype(np.float32);_gx=(_gx+.5)*W/68;_gy=(_gy+.5)*H/120
def maaneskin(I,x,y,R,amb=.70,k=.62,vid=520.):
    """maanen lyser billedet op, hvor den er"""
    s=vid+R*1.5;L=amb+k*np.exp(-((_gx-x)**2+(_gy-y)**2)/(2*s*s));L=cv2.resize(L,(W,H),interpolation=cv2.INTER_LINEAR);return cv2.multiply(I,cv2.merge([L,L,L]),dtype=cv2.CV_8U)
# ---------------------------------------------------------------- maanen
_tx=cv2.imread(KS+'/hent/nasa/lroc_color_16bit_srgb_4k.tif',cv2.IMREAD_COLOR)
_g=cv2.cvtColor(_tx,cv2.COLOR_BGR2GRAY).astype(np.float32);_g=((_g-_g.min())/(np.percentile(_g,99.7)-_g.min())).clip(0,1);_b=cv2.GaussianBlur(_g,(0,0),18)
_g=(_g+(_g-_b)*.75).clip(0,1)**.82;TEX=cv2.merge([_g*255*q for q in (1.0,.975,.94)]).clip(0,255).astype(np.uint8);TEX=np.concatenate([TEX,TEX[:,:8]],1)
@lru_cache(maxsize=48)
def _kugle(R):
    n=2*R+5;y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x-R-2)/R;y=(y-R-2)/R;r=np.sqrt(x*x+y*y);z=np.sqrt(np.clip(1-r*r,0,1));q=np.clip(r,1,None);return x/q,y/q,z,np.clip((1-r)*R+.5,0,1).astype(np.float32)
def rotm(ax,ay,az):
    a,b=math.cos(ax),math.sin(ax);X=np.array([[1,0,0],[0,a,-b],[0,b,a]]);a,b=math.cos(ay),math.sin(ay);Y=np.array([[a,0,b],[0,1,0],[-b,0,a]]);a,b=math.cos(az),math.sin(az);return np.array([[a,-b,0],[b,a,0],[0,0,1]])@Y@X
def maanebillede(R,rot,gyl=0.,lysvin=None):
    """(BGR, alfa) af maanen med radius R. gyl 0-1 goer den til sol"""
    x,y,z,a=_kugle(int(R));q=rot.T;X=q[0,0]*x+q[0,1]*y+q[0,2]*z;Y=q[1,0]*x+q[1,1]*y+q[1,2]*z;Z=q[2,0]*x+q[2,1]*y+q[2,2]*z
    u=(np.arctan2(X,Z)/(2*math.pi)+.5)*4096;v=(np.arcsin(np.clip(Y,-1,1))/math.pi+.5)*2048
    I=cv2.remap(TEX,u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    s=.50+.62*z**.55
    if lysvin is not None: s=s*np.clip(.55+.6*(x*lysvin[0]+y*lysvin[1]+z*lysvin[2]),.10,1.15)
    I=I*s[...,None]*1.16+np.float32((16,12,8));I=255*((I*.92).clip(0,255)/255)**.70 if R<120 else I*(.80 if R<330 else .90)
    if gyl>0: w=(z**1.6)[...,None];g=np.float32((60,176,255))*(1-w)+np.float32((222,248,255))*w;I=I*(1-gyl)+g*gyl
    return I.clip(0,255).astype(np.uint8),a
def maane(I,x,y,R,rot,gyl=0.,sx=1.,sy=1.,vin=0.,glo=1.,al=1.,lysvin=None):
    """tegner maanen med glorie; sx,sy,vin = klem og straek. gyl goer den til sol: rent lys, ingen kant"""
    if R<2: return I
    col=np.float32((255,236,214));G=min(900,int(R*3.4));m=1-gyl
    if gyl>.01:
        r=min(900,int(R*4.6));plus(I,skaer(r,2.4),(40,120,255),x-r,y-r,1.0*gyl*al);r=int(R*2.1);plus(I,skaer(r,1.1),(90,190,255),x-r,y-r,.95*gyl*al);r=int(R*1.25);plus(I,np.minimum(1,skaer(r,1.)*4.5).astype(np.float32),(235,250,255),x-r,y-r,1.15*gyl*al)
    if m<.01: return I
    if glo>0:
        if R<330: r=int(R*1.75);laeg(I,(22,8,3),skaer(r,.8),x-r,y-r,.66*al*m)
        plus(I,skaer(G),col,x-G,y-G,.55*glo*al*m)
        if 40<R<120 and al*m>.5: cv2.ellipse(I,(int(round(x*16)),int(round(y*16))),(int((R*sx+6)*16),int((R*sy+6)*16)),math.degrees(vin),0,360,(58,30,16),-1,cv2.LINE_AA,4)
    B,a=maanebillede(max(3,int(round(R))),rot,0.,lysvin)
    if abs(sx-1)>.01 or abs(sy-1)>.01:
        n=B.shape[0];p=int(n*.35);B=cv2.copyMakeBorder(B,p,p,p,p,cv2.BORDER_REPLICATE);a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT);q=n/2+p;c,s=math.cos(vin),math.sin(vin);Q=np.array([[c,-s],[s,c]])@np.diag([sx,sy])@np.array([[c,s],[-s,c]]);M=np.hstack([Q,(np.array([q,q])-Q@np.array([q,q]))[:,None]]).astype(np.float32)
        B=cv2.warpAffine(B,M,(n+2*p,)*2,borderMode=cv2.BORDER_REPLICATE);a=cv2.warpAffine(a,M,(n+2*p,)*2)
    laeg(I,B,a,x-B.shape[1]/2,y-B.shape[0]/2,al*m)
    if glo>0: r=int(R*1.30);plus(I,skaer(r,.9),col,x-r,y-r,(.10 if R<120 else .07)*glo*al*m)
    return I
# ---------------------------------------------------------------- tekst
SKR=dict(c='caprasimo',s='shrikhand',o='vt323')
@lru_cache(maxsize=400)
def font(k,n): return ImageFont.truetype(FT+SKR[k]+'.ttf',int(n))
def laengde(t,k,n): return font(k,200).getlength(t)*n/200
def _alfa(t,k,n,p,st=0):
    f=font(k,n);b=int(f.getlength(t))+2*p;I=Image.new('L',(b,int(n*1.5)+2*p));ImageDraw.Draw(I).text((p,p),t,font=f,fill=255,stroke_width=st);return np.asarray(I)
MAANE=((255,253,250),(238,212,186));FERSK=((240,238,255),(168,150,255));GULD=((236,250,255),(110,196,255))
@lru_cache(maxsize=260)
def ordbillede(t,k,n,farve='maane'):
    """et ord: (usunget BGRA, sunget BGRA, skygge, glorie, kant p, grundlinje)"""
    n=int(n);sw=max(4,int(n*.075));p=sw+int(n*.16)+6;a=_alfa(t,k,n,p).astype(np.float32)/255;y=_alfa(t,k,n,p,sw).astype(np.float32)/255;l=max(2,int(round(n*.017)));lk=_alfa(t,k,n,p,l).astype(np.float32)/255
    h,w=a.shape;asc=font(k,n).getmetrics()[0];C=dict(maane=MAANE,fersk=FERSK,guld=GULD)[farve];g=np.clip((np.arange(h)-(p+asc-n*.72))/(n*.76),0,1)[:,None,None];F=np.float32(C[0])*(1-g)+np.float32(C[1])*g;moerk=np.float32((52,26,14))
    def stak(L):
        B=np.zeros((h,w,3),np.float32);A=np.zeros((h,w),np.float32)
        for m,c in L: B=B*(1-m[...,None])+c*m[...,None];A=A*(1-m)+m
        return B,A                                                                         # forudganget alfa
    ring=np.clip(lk-a,0,1);U=stak([(y*.62,moerk),(ring*.95,np.float32((236,214,192))),(a*.55,np.float32((74,44,28)))])
    lyn=np.clip(a-np.roll(a,max(2,n//60),0),0,1);S=stak([(y,moerk),(a,F),(lyn*.55,np.float32((255,255,255)))])
    q=int(n*.14)|1;sk=cv2.GaussianBlur(y,(0,0),n*.05);gl=cv2.GaussianBlur(y,(0,0),n*.13)
    return U,S,sk,gl,p,asc
class Ord:
    def __init__(s,t,ti,x,y,n,k='c',farve='maane',slut=None): s.t,s.ti,s.x,s.y,s.n,s.k,s.farve=t,ti,x,y,int(n),k,farve;s.b=laengde(t,k,n);s.slut=slut if slut else ti+.3;s.vis=True
    @property
    def midt(s): return s.x+s.b/2
    @property
    def top(s): return s.y-s.n*(.56 if s.k!='o' else .5)                                      # hoejden, bolden lander i
    def tegn(s,I,t,lp=None,dx=0,dy=0,al=1.,sk=1.,rot=0.,p=None,vip=0.):
        """lp = maanens sted (skyggen falder vaek fra den). p = sunget andel, ellers fra uret"""
        if not s.vis or al<=.01: return I
        U,S,SK,GL,kt,asc=ordbillede(s.t,s.k,s.n,s.farve);d=t-s.ti;q=kl(d/max(.07,min(.24,s.slut-s.ti)))*1.02 if p is None else p
        if p is None and d>0: dy+=s.n*.10*math.exp(-9*d)*math.sin(min(d,.35)*18+.5);sk*=1+.055*math.exp(-8*d)
        h,w=SK.shape;gx=(np.arange(w)-kt)/max(1,w-2*kt);m=np.clip((q*1.06-gx)*(w/26)+.5,0,1).astype(np.float32) if q<1 else None
        if q<=0: B,A=U
        elif m is None: B,A=S
        else: B=U[0]*(1-m)[None,:,None]+S[0]*m[None,:,None];A=U[1]*(1-m)[None]+S[1]*m[None]
        x=s.x-kt+dx;y=s.y-asc-kt+dy
        if abs(sk-1)>.004 or abs(rot)>.002 or abs(vip)>.002:
            c,e=math.cos(rot)*sk,math.sin(rot)*sk;ox,oy=w/2,kt+asc-s.n*.28;pd=int(s.n*.3+abs(rot)*w*.55);M=np.float32([[c,-e+vip*c,ox-c*ox-(-e+vip*c)*oy+pd],[e,c+vip*e,oy-e*ox-(c+vip*e)*oy+pd]]);Z=(w+2*pd,h+2*pd)
            B=cv2.warpAffine(B,M,Z);A=cv2.warpAffine(A,M,Z);SK=cv2.warpAffine(SK,M,Z);GL=cv2.warpAffine(GL,M,Z) if q>0 else GL;x-=pd;y-=pd
        if lp is not None:
            vx,vy=s.midt+dx-lp[0],s.y-s.n*.3+dy-lp[1];l=math.hypot(vx,vy)+1e-6;f=s.n*.10*min(1,l/260);laeg(I,(20,8,4),SK,x+vx/l*f,y+vy/l*f+s.n*.03,.55*al)
        if q>0: plus(I,GL,(255,214,176) if s.farve=='maane' else (190,150,255) if s.farve=='fersk' else (110,190,255),x,y,(.20+.42*math.exp(-3.2*max(0,d)))*al*min(1,q*2))
        _over(I,B,A,x,y,al);return I
def _over(I,B,A,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=A.shape;a,b=max(0,x),max(0,y);c,d=min(I.shape[1],x+w),min(I.shape[0],y+h)
    if a>=c or b>=d: return I
    R=I[b:d,a:c];I[b:d,a:c]=(R*(1-A[b-y:d-y,a-x:c-x,None]*al)+B[b-y:d-y,a-x:c-x]*al+.5).clip(0,255).astype(np.uint8);return I
def saet(ordl,raekker,y,bred=900,maks=230,x=W/2-18,skr='c',luft=1.0,just='m',farve='maane',st=None):
    """laegger ordene [(tekst,tid)] i raekker (antal ord pr. raekke); hver raekke faar egen stoerrelse, saa den fylder bredden. y = foerste grundlinje. Skrift/farve pr. ord kan staa i st={nr:(k,farve,faktor)}"""
    U=[];i=0;st=st or {}
    for r,na in enumerate(raekker):
        L=ordl[i:i+na];mk=[st.get(i+j,(skr,farve,1.)) for j in range(len(L))];b1=sum(laengde(o[0],m[0],100*m[2]) for o,m in zip(L,mk))+(len(L)-1)*26;mm=maks[r] if isinstance(maks,(list,tuple)) else maks;n=min(mm,100*bred/b1);bt=b1*n/100
        if r: y+=n*luft
        cx={'m':x-bt/2,'v':x-bred/2,'h':x+bred/2-bt}[just[r] if len(just)>1 else just]
        for j,(o,m) in enumerate(zip(L,mk)):
            nt=ordl[i+j+1][1] if i+j+1<len(ordl) else o[1]+.5;w=Ord(o[0],o[1],cx,y,n*m[2],m[0],m[1],slut=min(nt,o[1]+.45));U.append(w);cx+=w.b+26*n/100
        i+=na
    return U
def osd(I,t,x,y,n=54,farve=(255,246,236),al=1.,kasse=True,just='v'):
    b=int(laengde(t,'o',n));a=_alfa(t,'o',n,6)
    if just=='m': x-=b/2
    if kasse: h=int(n*1.12);K=np.full((h,b+36),255,np.uint8);laeg(I,(30,14,8),K,x-18,y-2,.74*al)
    laeg(I,farve,a,x-6,y-6-n*.02,al);return I
# ---------------------------------------------------------------- finish
_r=np.random.default_rng(7);_n=_r.normal(0,1,(H+260,W+260)).astype(np.float32);_n=.55*_n+.9*cv2.GaussianBlur(_n,(0,0),1.15)*2.1;KORN=(128+_n*22).clip(0,255).astype(np.uint8)
_v=np.sqrt(((np.arange(W)-W/2)/(W*.70))[None]**2+((np.arange(H)-H/2)/(H*.66))[:,None]**2);VIG=cv2.merge([(255*np.clip(1.06-.42*np.clip(_v-.30,0,None)**1.7,.4,1)).astype(np.uint8)]*3)
def korn(I,n,a=.30):
    x,y=(n*137)%256,(n*211)%256;k=KORN[y:y+H,x:x+W];if_=cv2.merge([k,k,k]);return cv2.addWeighted(I,1,if_,a,-128*a)
def bloom(I,a=.28):
    s=cv2.resize(I,(W//6,H//6),interpolation=cv2.INTER_AREA);s=cv2.subtract(s,(96,96,96,0));s=cv2.GaussianBlur(s,(0,0),9);return cv2.addWeighted(I,1,cv2.resize(s,(W,H),interpolation=cv2.INTER_LINEAR),a*2.2,0)
def ryst(t,L):
    """kamerastoed: L=[(tid,styrke)]"""
    x=y=0.
    for i,(a,s) in enumerate(L):
        d=t-a
        if 0<=d<.45: e=s*math.exp(-9*d);x+=e*math.sin(d*62+i*2.1);y+=e*math.cos(d*54+i)
    return x,y
def flyt(I,dx,dy,z=1.):
    if abs(dx)<.05 and abs(dy)<.05 and abs(z-1)<.0005: return I
    return cv2.warpAffine(I,np.float32([[z,0,W/2-z*W/2+dx],[0,z,H/2-z*H/2+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
