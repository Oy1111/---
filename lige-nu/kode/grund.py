"""faelles: jord (fotos med lav sol), maling, ting, lys, efterbehandling. Verden = skaermpunkter ved zoom 1; kameraet er (cx,cy,zoom,drejning)"""
from motor import *
import skia
from motor import _blad
TI=os.path.join(HER,'../ting/');PH=os.path.join(HER,'../hent/ph/');J=json.load(open(os.path.join(HER,'../lyd/ordtider.json')));T8,SLAG,S0,N=J['T'],J['slag'],J['S0'],J['N'];LIN=J['linjer'];TOT=N/30
def od(l,i): return LIN[l]['t'][i]                                       # tiden for ord i i linje l
LUT=(np.arange(256)/255.).astype(np.float32)**2.2
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def f1(a,b,x): t=min(max((x-a)/(b-a),0.),1.);return t*t*(3-2*t)
def ud3(x): x=min(max(x,0.),1.);return 1-(1-x)**3
def ind3(x): x=min(max(x,0.),1.);return x**3
def puls(t,t0,d): return math.exp(-(t-t0)/d) if t>=t0 else 0.
def slag(t,n=1): q=((t-S0)/SLAG)/n;return q-math.floor(q)
@functools.lru_cache(32)
def stoej(h,w,sk,seed=0,okt=4):
    """glat stoej 0..1, float32"""
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32);a=1.;s=0.
    for k in range(okt):
        q=max(2,int(math.ceil(h/sk*2**k))+3),max(2,int(math.ceil(w/sk*2**k))+3);g=r.random(q).astype(np.float32);b=cv2.resize(g,(int(q[1]*sk/2**k)+1,int(q[0]*sk/2**k)+1),interpolation=cv2.INTER_CUBIC);o+=a*b[:h,:w];s+=a;a*=.55
    o=(o/s-.5)*2.1+.5;return np.clip(o,0,1)
# ---------- jord
SOLV=(-.55,-.55,.63)                                                    # retning mod solen (verden, y nedad)
def jord(navn,w,h,px,lys=1.,tint=(1,1,1),sol=.75,drej=0,seed=0,plet=.25,kontr=1.,maet=1.,off=(0,0)):
    """foto som jord: px = hvor mange punkter en 2K-flise fylder. Giver uint8 (gamma 2,2) h x w x 3"""
    d=cv2.imread(PH+navn+'/d.jpg')[...,::-1];n=cv2.imread(PH+navn+'/n.jpg')[...,::-1].astype(np.float32)/127.5-1
    if drej: d=np.rot90(d,drej).copy();n=np.rot90(n,drej).copy();c,s=[(1,0),(0,1),(-1,0),(0,-1)][drej%4];n=np.stack([n[...,0]*c-n[...,1]*s,n[...,0]*s+n[...,1]*c,n[...,2]],2)
    k=px/2048
    def skal(a): return cv2.resize(a,(px,px),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    d=np.clip(LUT[skal(d)],0,1);n=skal(n);L=np.clip(n[...,0]*SOLV[0]+n[...,1]*-SOLV[1]+n[...,2]*SOLV[2],0,2)/SOLV[2];d=d*(1-sol+sol*L**1.35)[...,None]
    if kontr!=1 or maet!=1: m=d.mean((0,1));g=d.mean(2,keepdims=True);d=g+(d-g)*maet;d=np.clip(m.mean()*(np.clip(d,1e-5,9)/m.mean())**kontr,0,4)
    o=np.empty((h,w,3),np.float32);ox,oy=off
    yi=(np.arange(h)+oy)%px;xi=(np.arange(w)+ox)%px;o[:]=d[yi][:,xi]
    if plet: b=stoej(h//4+1,w//4+1,170,seed+5);b=cv2.resize(b,(w,h));o*=(1-plet+2*plet*b)[...,None]
    o*=np.array(tint,np.float32)*lys;return til8(o)
def til8(o): return (np.clip(o,0,1)**(1/2.2)*255+.5).astype(np.uint8)
def mips8(a):
    o=[a]
    while min(o[-1].shape[:2])>300: o.append(cv2.resize(o[-1],(o[-1].shape[1]//2,o[-1].shape[0]//2),interpolation=cv2.INTER_AREA))
    return o
class Plade:
    """jord-billede med hjoerne (x0,y0) i verden"""
    def __init__(s,im,x0,y0,k=1.): s.m=mips8(im);s.x0,s.y0,s.k=x0,y0,k   # k: verdenspunkter pr. billedpunkt
    def tegn(s,Mc,kant=cv2.BORDER_REFLECT_101):
        a,b,tx,c,d,ty=Mc;z=math.sqrt(abs(a*d-b*c))*s.k;i=0
        while i<len(s.m)-1 and z*2**i<.62: i+=1
        q=s.k*s.m[0].shape[1]/s.m[i].shape[1];A=np.array([[a*q,b*q,a*s.x0+b*s.y0+tx],[c*q,d*q,c*s.x0+d*s.y0+ty]]);A[0,2]+=(A[0,0]+A[0,1])*.5-.5;A[1,2]+=(A[1,0]+A[1,1])*.5-.5
        return np.take(LUT,cv2.warpAffine(s.m[i],A,(W,H),flags=cv2.INTER_LINEAR,borderMode=kant))
def kam(cx=540.,cy=960.,z=1.,v=0.,dx=0.,dy=0.):
    """verden -> skaerm. v i radianer, dx,dy: rystelse i skaermpunkter"""
    c,s=math.cos(v)*z,math.sin(v)*z;return (c,-s,W/2-c*cx+s*cy+dx,s,c,H/2-s*cx-c*cy+dy)
def pkt(Mc,x,y): return Mc[0]*x+Mc[1]*y+Mc[2],Mc[3]*x+Mc[4]*y+Mc[5]
def zv(Mc): return math.sqrt(abs(Mc[0]*Mc[4]-Mc[1]*Mc[3])),math.atan2(Mc[3],Mc[0])
def rys(t,EV,st=1.):
    """kamerarystelse fra stoed EV=[(tid,styrke)]"""
    x=y=0.
    for a,k in EV:
        if t>=a-.001 and t<a+.6: e=math.exp(-(t-a)/.085)*k*st;q=(t-a)*30;x+=e*math.sin(q*2.1+a*7);y+=e*math.cos(q*2.6+a*5)
    return x,y
# ---------- ting (billeder med alfa)
def _mk(im):
    o=[np.ascontiguousarray(im)]
    while min(o[-1].shape[:2])>10: a=o[-1];h,w=a.shape[0]//2*2,a.shape[1]//2*2;a=a[:h,:w];o.append(np.ascontiguousarray((a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])/4))
    return o
def forud(rgb,a): return np.concatenate([rgb*a[...,None],a[...,None]],2).astype(np.float32)
@functools.lru_cache(256)
def ting(navn,sk=1.,maet=1.):
    """laeser ../ting/navn.png -> premultipliceret lineaer RGBA med mindre udgaver. sk: hvor moerk skyggen er (kun det sorte)"""
    i=cv2.imread(TI+navn+'.png',-1);c=LUT[i[...,2::-1]];a=i[...,3].astype(np.float32)/255
    if maet!=1: g=c.mean(2,keepdims=True);c=np.clip(g+(c-g)*maet,0,1)
    if sk!=1: s=(c.max(2)<.0008)&(a<.97);a=np.where(s,a*sk,a)
    return _mk(forud(c,a))
@nb.njit(cache=True,fastmath=True,nogil=True)
def _laeg(o,m,cx,cy,a,b,c,d,al,lr,lg,lb):
    """billede m (h,w,4) paa o; [[a,b],[c,d]] gaar fra billedpunkter (om midten) til skaerm"""
    h,w=m.shape[0],m.shape[1];det=a*d-b*c
    if abs(det)<1e-6: return
    ia,ib,ic,id_=d/det,-b/det,-c/det,a/det;hx=.5*(abs(a)*w+abs(b)*h)+1;hy=.5*(abs(c)*w+abs(d)*h)+1;HH,WW=o.shape[0],o.shape[1];y0=max(0,int(cy-hy));y1=min(HH-1,int(cy+hy)+1);x0=max(0,int(cx-hx));x1=min(WW-1,int(cx+hx)+1);n4=o.shape[2]>3
    for y in range(y0,y1+1):
        dy=y-cy
        for x in range(x0,x1+1):
            dx=x-cx;u=ia*dx+ib*dy+w*.5-.5;v=ic*dx+id_*dy+h*.5-.5
            if u<=-1 or v<=-1 or u>=w or v>=h: continue
            iu=int(math.floor(u));iv=int(math.floor(v));fu=u-iu;fv=v-iv;A=0.;R=0.;G=0.;B=0.
            for (jj,jw) in ((iv,1-fv),(iv+1,fv)):
                if jj<0 or jj>=h: continue
                for (ii,iw) in ((iu,1-fu),(iu+1,fu)):
                    if ii<0 or ii>=w: continue
                    q=jw*iw;A+=q*m[jj,ii,3];R+=q*m[jj,ii,0];G+=q*m[jj,ii,1];B+=q*m[jj,ii,2]
            if A<.002: continue
            g=1-A*al;o[y,x,0]=o[y,x,0]*g+R*lr*al;o[y,x,1]=o[y,x,1]*g+G*lg*al;o[y,x,2]=o[y,x,2]*g+B*lb*al
            if n4: o[y,x,3]=o[y,x,3]*g+A*al
def laeg(o,mm,Mc,x,y,sk=1.,v=0.,al=1.,lys=(1.,1.,1.),fx=1.,fy=1.):
    """ting mm (mips) i verden ved (x,y) med skala sk og drejning v"""
    a,b,tx,c,d,ty=Mc;X,Y=pkt(Mc,x,y);cv,sv=math.cos(v)*sk,math.sin(v)*sk;A,B=(a*cv+b*sv)*fx,(-a*sv+b*cv)*fy;C,D_=(c*cv+d*sv)*fx,(-c*sv+d*cv)*fy;z=math.sqrt(abs(A*D_-B*C));i=0
    while i<len(mm)-1 and z*2**i<.6: i+=1
    if al<=.003 or z<1e-3: return
    if not hasattr(lys,'__len__'): lys=(lys,)*3
    q=mm[0].shape[1]/mm[i].shape[1];r=mm[0].shape[0]/mm[i].shape[0];_laeg(o,mm[i],X,Y,A*q,B*r,C*q,D_*r,al,*[float(k) for k in lys])
ID=(1.,0.,0.,0.,1.,0.)
# ---------- tegnede flader (skia)
TF={k:skia.Typeface.MakeFromFile(os.path.join(HER,'ttf',f)) for k,f in dict(vej='barlow-condensed-800.ttf',ark='archivo-900.ttf',smal='saira-extra-condensed-900.ttf',let='inter-600.ttf',haand='caveat-700.ttf',mono='share-tech-mono-400.ttf',osw='oswald-700.ttf',rund='dosis.ttf').items()}
@functools.lru_cache(4000)
def fo(f,s): q=skia.Font(TF[f],s);q.setEdging(skia.Font.Edging.kAntiAlias);q.setSubpixel(True);return q
@functools.lru_cache(64)
def cap(f): return -fo(f,1000.).getBounds([fo(f,1000.).unicharToGlyph(ord('H'))])[0].top()/1000
def bred(s,f,st): return fo(f,st).measureText(s)
def pn(c,a=1.,w=0.):
    q=skia.Paint(AntiAlias=True);q.setColor4f(skia.Color4f(c[0]**(1/2.2),c[1]**(1/2.2),c[2]**(1/2.2),a))
    if w: q.setStyle(skia.Paint.kStroke_Style);q.setStrokeWidth(w);q.setStrokeCap(skia.Paint.kRound_Cap);q.setStrokeJoin(skia.Paint.kRound_Join)
    return q
class Flade:
    def __init__(s,w,h,bg=None): s.a=np.zeros((h,w,4),np.uint8);s.sf=skia.Surface(s.a,colorType=skia.kRGBA_8888_ColorType);s.c=s.sf.getCanvas();s.w,s.h=w,h;s.c.clear(skia.Color4f(0,0,0,0) if bg is None else skia.Color4f(*[k**(1/2.2) for k in bg],1))
    def arr(s): s.sf.flushAndSubmit() if hasattr(s.sf,'flushAndSubmit') else None;a=s.a[...,3].astype(np.float32)/255;c=np.where(a[...,None]>.003,s.a[...,:3]/np.maximum(a[...,None],.003)/255,0);return forud(np.clip(c,0,1).astype(np.float32)**2.2,a)
def skriv(c,s,x,y,f,st,p,mid=True,mel=0.):
    w=bred(s,f,st)+mel*st*(len(s)-1);X=x-w/2 if mid else x
    if not mel: c.drawString(s,X,y,fo(f,st),p);return w
    for q in s: c.drawString(q,X,y,fo(f,st),p);X+=bred(q,f,st)+mel*st
    return w
# ---------- malede ord paa jorden
class Ord:
    """et ord malet paa jorden: maske med slid + raekkefoelge for hvornaar hvert punkt kommer"""
    def __init__(s,txt,x,y,h,t0,f='vej',straek=1.22,col=(.86,.84,.77),slid=.24,v=0.,mel=.0,stil='maling',seed=None,d=.09,slut=1e9,spejl=0):
        s.txt=txt;s.x,s.y,s.h,s.t0,s.col,s.v,s.stil,s.d,s.slut=x,y,h,t0,np.array(col,np.float32),v,stil,d,slut;st=h/straek/cap(f);w=bred(txt,f,st)+mel*st*(len(txt)-1);P=int(max(14,h*.10));bw,bh=int(w)+2*P,int(h*1.70)+2*P;q=Flade(bw,bh);q.c.translate(0,P+h*1.44);q.c.scale(1,straek);skriv(q.c,txt,bw/2,0,f,st,pn((1,1,1)),mel=mel);m=q.arr()[...,3];s.w=w;s.off=(bh/2-(P+h*1.44)+h/2)   # midten af store bogstaver = (x,y)
        r=zlib_(txt)+(seed or 0);n1=stoej(bh,bw,46,r%977,5);n2=stoej(bh,bw,7,r%733,2)
        if stil=='maling': n4=stoej(bh,bw,17,r%613,3);k=np.clip((n1*.25+n4*.40+n2*.45-slid*.95)/.15,0,1);m=cv2.GaussianBlur(m,(0,0),.8);m=np.clip((m-.5+(n2-.5)*.25)/.35+.5,0,1)*(.30+.70*k)
        elif stil=='kridt': n3=stoej(bh,bw,3.2,r%551,1);m=np.clip(cv2.GaussianBlur(m,(0,0),1.6)*1.1-(n3*.75+n1*.25)*.62,0,.42)/.42*.92
        elif stil=='spray': b=cv2.GaussianBlur(m,(0,0),h*.012+1.2);n3=np.random.default_rng(r).random((bh,bw)).astype(np.float32);m=np.clip(b*1.25-(n3<.5)*(1-b)*.6,0,1)*(.86+.14*n1)
        elif stil=='tryk': m=m*(.90+.10*np.clip((n2-.30)/.2,0,1))
        elif stil=='grav':
            b=cv2.GaussianBlur(m,(0,0),max(1.2,h*.016));gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3);rel=(gx*SOLV[0]+gy*SOLV[1]);s.mult=np.clip(1-.66*np.clip(b*1.15,0,1)+(rel*-1.0)*max(1.2,h*.016)*.95+(n2-.5)*.16*b,.10,1.9)
        yy,xx=np.mgrid[0:bh,0:bw].astype(np.float32);R=np.hypot((xx/bw-.5)*1.15,(yy/bh-.5)*.7)*.95+n1*.30;R=(R-R.min())/(R.max()-R.min());s.m=np.stack([m,R],2).astype(np.float32);s.bw,s.bh=bw,bh
    def tegn(s,o,Mc,t,lysm=.12,al=1.,dx=0.,dy=0.,sk=1.,dv=0.):
        p=(t-s.t0+.035)/s.d
        if p<=0 or t>s.slut: return
        a,b,tx,c,d,ty=Mc;cv,sv=math.cos(s.v+dv)*sk,math.sin(s.v+dv)*sk;A,B,C,D_=a*cv+b*sv,-a*sv+b*cv,c*cv+d*sv,-c*sv+d*cv;X,Y=pkt(Mc,s.x+dx,s.y+dy);ox,oy=s.bw/2,s.bh/2-s.off
        hx=.5*(abs(A)*s.bw+abs(B)*s.bh)+abs(B*s.off)+2;hy=.5*(abs(C)*s.bw+abs(D_)*s.bh)+abs(D_*s.off)+2;x0,x1,y0,y1=int(max(0,X-hx)),int(min(W,X+hx)),int(max(0,Y-hy)),int(min(H,Y+hy))
        if x1-x0<2 or y1-y0<2: return
        Q=np.array([[A,B,X-A*ox-B*oy-x0],[C,D_,Y-C*ox-D_*oy-y0]]);R=o[y0:y1,x0:x1]
        if s.stil=='grav':
            m=cv2.warpAffine(np.dstack([s.mult,s.m[...,1]]),Q,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(1,9));k=np.clip((min(p,1.)*1.25-m[...,1])/.2,0,1)*al;R*=(1+(m[...,0]-1)*k)[...,None];return
        m=cv2.warpAffine(s.m,Q,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);k=m[...,0]*(np.clip((p*1.25-m[...,1])/.2,0,1) if p<1.25 else 1.)*al
        g=np.clip(R.mean(2)/lysm,.35,1.7);R*=(1-k)[...,None];R+=(k*(.62+.38*g))[...,None]*s.col*(1+.5*math.exp(-max(0,t-s.t0)/.09))
def zlib_(s): import zlib;return zlib.crc32(s.encode())
def linje(ords,y,h,x=540.,mb=940,f='vej',straek=1.22,mel=.0,sp=.26,**kw):
    """ords=[(tekst,tid),...] paa én linje, centreret. Giver liste af Ord og skalerer ned, hvis linjen er for bred"""
    st=h/straek/cap(f);bb=[bred(s,f,st)+mel*st*(len(s)-1) for s,_ in ords];tot=sum(bb)+sp*st*(len(ords)-1);k=min(1.,mb/tot);X=x-tot*k/2;o=[]
    for (s,t),b in zip(ords,bb): o.append(Ord(s,X+b*k/2,y,h*k,t,f=f,straek=straek,mel=mel,**kw));X+=(b+sp*st)*k
    return o
# ---------- smaa korn (grus, stoev)
@nb.njit(cache=True,fastmath=True,nogil=True)
def _korn(o,P,Mc,t,g):
    """P[n]=(t0,x,y,vx,vy,liv,stoerrelse,r,g,b,a)"""
    a,b,tx,c,d,ty=Mc
    for i in range(len(P)):
        q=t-P[i,0]
        if q<0 or q>P[i,5]: continue
        k=(1-math.exp(-q*g))/g;e=math.exp(-q*g);x=P[i,1]+P[i,3]*k;y=P[i,2]+P[i,4]*k;X=a*x+b*y+tx;Y=c*x+d*y+ty;vx=(a*P[i,3]+b*P[i,4])*e/60;vy=(c*P[i,3]+d*P[i,4])*e/60;n=1+int(min(math.hypot(vx,vy)/2.,14));s=P[i,6];al=P[i,10]*(1-(q/P[i,5])**2)*(1.6/n if n>1 else 1.);R=int(s*1.5)+1
        for j in range(n):
            h=(j+.5)/n-.5;xx=X+vx*h;yy=Y+vy*h;ix,iy=int(xx),int(yy)
            for v in range(iy-R,iy+R+1):
                if v<0 or v>=o.shape[0]: continue
                for u in range(ix-R,ix+R+1):
                    if u<0 or u>=o.shape[1]: continue
                    w=math.exp(-((u-xx)**2+(v-yy)**2)/(s*s*.6))*al
                    if w<.01: continue
                    w=min(w,1.);o[v,u,0]=o[v,u,0]*(1-w)+P[i,7]*w;o[v,u,1]=o[v,u,1]*(1-w)+P[i,8]*w;o[v,u,2]=o[v,u,2]*(1-w)+P[i,9]*w
def grus(rng,EV,n=70,v=(500,2300),st=(1.0,2.6),liv=(.25,.7),col=((.05,.05,.05),(.35,.31,.26),(.8,.78,.72)),al=.85):
    """EV=[(t,x,y,bredde,hoejde,retning eller None)]: korn, der springer vaek"""
    R=[]
    for (t,x,y,b,h,r) in EV:
        px=x+rng.uniform(-.5,.5,n)*b;py=y+rng.uniform(-.5,.5,n)*h;a=np.arctan2(py-y,px-x)+rng.normal(0,.5,n) if r is None else rng.normal(r,.35,n);s=rng.uniform(*v,n)*rng.random(n)**.7;c=np.array(col)[rng.integers(0,len(col),n)]
        R.append(np.stack([np.full(n,t)+rng.uniform(0,.05,n),px,py,np.cos(a)*s,np.sin(a)*s,rng.uniform(*liv,n),rng.uniform(*st,n),c[:,0],c[:,1],c[:,2],np.full(n,al)],1))
    return np.concatenate(R) if R else np.zeros((0,11))
