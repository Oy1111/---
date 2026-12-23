"""scenerne 10-32 s: telefonen, navnet, graven, omkvaedet, faldet"""
from scener1 import *
def rr(c,x,y,w,h,r,p): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,p)
def skbil(a): return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType)
def vent(img,st): return img*st
def glimt(img,x,y,st,r=1.,f=(1.,.60,.24)):
    """solglimt: varm kerne, bred gloed og fire spidser, direkte i lineaert lys"""
    if st<=.003: return img
    h,w=img.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(np.float32);dx=(X-x)/(w*r);dy=(Y-y)/(w*r);d=dx*dx+dy*dy;g=26*np.exp(-d/.00055)+3.2*np.exp(-np.sqrt(d)/.045)+.55*np.exp(-np.sqrt(d)/.17);s=7*np.exp(-np.abs(dy)/.0035-np.abs(dx)/.11)+4*np.exp(-np.abs(dx)/.0035-np.abs(dy)/.07);k=np.clip((g+s)*st,0,40)[...,None];return img+k*A3(*f)*(1+np.clip(k-2,0,6)*A3(.02,.10,.22))
# ---------- 5: telefonen ----------
TW,TH=900,1932
@functools.lru_cache(4)
def tapet(nat=True):
    o,a=jord(1932,1.35,18 if nat else 12,30 if nat else 38,sol=(-.95,.45,-.55) if nat else (-.5,.6,.65),st=1.5,nat=2.0,cy=1.02);im=(agx(o*(1. if nat else .55),.15)*255).astype(np.uint8)[:,516:1416];im=cv2.GaussianBlur(im,(0,0),1.2);return skbil(np.dstack([im,np.full(im.shape[:2],255,np.uint8)]))
def boble(c,x,y,s,f=(1,1,1)):
    p=maling(f);c.drawOval(skia.Rect.MakeXYWH(x-s*.5,y-s*.42,s,s*.78),p);q=skia.Path();q.moveTo(x-s*.34,y+s*.10);q.lineTo(x-s*.44,y+s*.50);q.lineTo(x-s*.02,y+s*.32);q.close();c.drawPath(q,p)
def kort(c,y,navn,tx,a=1.,sk=1.,lys=False,ic=(.16,.78,.33)):
    if a<=0: return
    c.save();c.translate(TW/2,y+92);c.scale(sk,sk);c.translate(-TW/2,-92);rr(c,38,0,TW-76,184,48,maling((1,1,1) if lys else (.62,.68,.78),(.82 if lys else .30)*a));rr(c,66,36,112,112,28,maling(ic,a));boble(c,122,92,66,(1,1,1));fg=(.05,.05,.06) if lys else (1,1,1)
    skriv(c,navn,206,84,'barlow9',47,maling(fg,a),just=-1);skriv(c,tx,206,142,'barlow',47,maling(fg,.92*a),just=-1);skriv(c,'nu',TW-72,82,'barlow',38,maling(fg,.62*a),just=1);c.restore()
def skaermtegn(t,ur,K_,nat=True,under='Ingen nye beskeder',antal=None,dato='midt om natten'):
    """K_: [(tid,navn,tekst)] nyeste foroven"""
    def f(c):
        c.drawImage(tapet(nat),0,0);c.drawPaint(maling((0,0,0),.10 if nat else 0));w=(1,1,1);skriv(c,dato,TW/2,250,'barlow',50,maling(w,.88));skriv(c,ur,TW/2,470,'barlow9',250,maling(w,.97),sp=-2);rr(c,TW/2-130,34,260,74,37,maling((0,0,0)))
        kom=[k for k in K_ if t>=k[0]]
        if not kom: skriv(c,under,TW/2,1010,'barlow',54,maling(w,.62*(1-lin(t,K_[0][0]-.06,K_[0][0]) if K_ else 1)))
        for i,(q,n,tx) in enumerate(kom):
            y=560.
            for q2,_,_ in kom[i+1:]: y+=208*back(lin(t,q2,q2+.16),1.4)
            k=lin(t,q,q+.14);kort(c,y-(1-eo(k))*150,n,tx,min(1,k*1.6),.86+.14*back(k,1.8),lys=not nat)
        rr(c,TW/2-160,TH-34,320,12,6,maling(w,.8))
    return flade_tegn(TW,TH,f)
def skaermpaa(L,P,t,lysst,*a,**k):
    s,al=skaermtegn(t,*a,**k);rund=_rund();return paa(L,P.hj('skaerm'),(s*lysst).astype(np.float32),rund,'lys'),s.mean((0,1))
@functools.lru_cache(None)
def _rund():
    s,a=flade_tegn(TW,TH,lambda c: rr(c,2,2,TW-4,TH-4,98,maling((1,1,1))));return a
BES=[(11.50,'Ukendt nummer','Hey bror, kan du huske mig?'),(11.78,'Ham fra klassen','Vi var altid tætte, ikk?'),(12.00,'Ukendt nummer','Har altid troet på dig'),(12.14,'47 nye beskeder','Hvornår skal vi ses?')]
def s5(t):
    P=Pl('telefon');til=lin(t,10.36,10.46);n=sum(t>=b[0] for b in BES);bl=max([math.exp(-(t-b[0])/.12) for b in BES if t>=b[0]] or [0]);tom=np.zeros((4,4,3),np.float32);sk=.55*til+.55*bl+.10*n;L=P.lys(R=NAT*(.035+.02*n),M=B(.04,.08,.14),D=tuple(B(.55,.72,1.)*(1.1*sk+.08)),S=B(.03,.06,.14)*.5);skaermpaa(L,P,t,1.55*til*(1+.35*bl),'23:31',BES)
    vib=sum(math.exp(-(t-b[0])/.09)*math.sin((t-b[0])*150) for b in BES if t>=b[0]);q=P.hj('skaerm').mean(0);c=(q[0]/P.w,q[1]/P.h);k=eio(lin(t,11.38,11.62));x,y,ro=ryst(t,6);u=uro(t,.8);z=1.06+.03*lin(t,10.36,11.4)+.32*k+.05*lin(t,11.6,12.4);im=kam(L,z,(c[0],c[1]),(.5,.60),rot=6*(1-k)+ro+vib*.35+u[0]*.3,dx=x+vib*9,dy=y+u[1]*3)
    G=Lag()
    if t<11.46: Blok(G,t,[([('FOLK',10.36),('VAR',10.58),('DER',10.68),('IKKE',10.86)],140,CREME),([('DENGANG',11.08,ACC)],265,CREME)],y0=165,til=11.40,roere=4)
    else: Blok(G,t,[([('VIL',11.50),('GERNE',11.78),('VÆRE',12.00)],140,CREME),([('NU',12.14,ACC)],330,CREME)],y0=165,til=12.40,roere=8)
    return im,G,.35
# ---------- 6: ballade uden navn ----------
def s6a(t):
    d=t-12.42;st=eo(lin(t,12.38,12.75));ind=trommel(t,toej(70+d*34,900),ev=1.25,tint=(1.,.42,.34),lys=(1.,.88,.82),vand=.10+.95*st,vfarve=(.82,.075,.03),vtaet=.95,skum=1.1,slosh=.14,skumfarve=(1.,.66,.60),drb=.5);L=port(t,NAT*.05,B(0,0,0),ind,9.);x,y,ro=ryst(t,14);u=uro(t,5,3);im=kam(L,1.08+.07*lin(t,12.4,13.2)+.35*(1-eo(lin(t,12.40,12.62))),(.5,.585),(.5,.605),rot=ro+uro(t,1.1,1.6)[0],dx=x+u[0],dy=y+u[1])
    k=lin(t,12.93,13.27);im=skumwipe(im,k**1.25,t,(1.,.88,.85),1.60,46*k**.5 if k>.2 else None)
    G=Lag();Blok(G,t,[([('FOR',12.44),('MEGET',12.66)],160,CREME),([('BALLADE',12.88,ACC)],340,CREME)],y0=165,til=13.16,roere=12);return im,G,.30
EL,EH=1000,1720;BLK=(.055,.052,.062)
def etikettex(fn,f=(.905,.895,.865)):
    S=skia.Surface(EL,EH);c=S.getCanvas();c.drawPaint(maling(f));fn(c);a=np.ndarray((EH,EL,4),np.uint8);S.readPixels(skia.ImageInfo.Make(EL,EH,skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType),a,EL*4,0,0);return lut(a[:,:,:3])
def vask(c,x,y,s,nr,f=BLK,b=None):
    """vaskesymboler: 0 balje, 1 trekant, 2 tumbler, 3 strygejern, 4 rens"""
    p=maling(f,Style=skia.Paint.kStroke_Style,StrokeWidth=b or s*.075,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join);q=skia.Path()
    if nr==0:
        q.moveTo(x-s*.5,y-s*.28);q.lineTo(x-s*.36,y+s*.38);q.lineTo(x+s*.36,y+s*.38);q.lineTo(x+s*.5,y-s*.28);q.moveTo(x-s*.46,y-s*.10)
        for i in range(4): q.quadTo(x-s*.345+i*s*.23,y-s*.24+(i%2)*s*.20,x-s*.23+i*s*.23,y-s*.10)
        c.drawPath(q,p);skriv(c,'40',x,y+s*.27,'barlow9',s*.36,maling(f))
    elif nr==1: q.moveTo(x,y-s*.42);q.lineTo(x+s*.46,y+s*.38);q.lineTo(x-s*.46,y+s*.38);q.close();c.drawPath(q,p);c.drawLine(x-s*.42,y-s*.40,x+s*.42,y+s*.44,p);c.drawLine(x+s*.42,y-s*.40,x-s*.42,y+s*.44,p)
    elif nr==2: c.drawRect(skia.Rect(x-s*.40,y-s*.40,x+s*.40,y+s*.40),p);c.drawCircle(x,y,s*.31,p);c.drawCircle(x,y,s*.05,maling(f))
    elif nr==3:
        q.moveTo(x-s*.48,y+s*.32);q.lineTo(x+s*.46,y+s*.32);q.lineTo(x+s*.38,y-s*.30);q.lineTo(x-s*.12,y-s*.30);q.moveTo(x+s*.41,y-s*.04);q.lineTo(x-s*.20,y-s*.04);q.quadTo(x-s*.44,y+s*.02,x-s*.48,y+s*.32);c.drawPath(q,p);c.drawCircle(x+s*.06,y+s*.14,s*.045,maling(f))
    else: c.drawCircle(x,y,s*.38,p);skriv(c,'P',x,y+s*.17,'barlow9',s*.46,maling(f))
def etiketbillede(R,S,tex): P=Pl('etiket');L=P.lys(R=R,S=S);return tryk(L,'etiket',1,tex)
def s6b(t):
    n=t>=14.09
    def f(c):
        for i in range(5): vask(c,150+i*175,260,118,i)
        c.drawLine(70,400,EL-70,400,maling(BLK,StrokeWidth=5,Style=skia.Paint.kStroke_Style))
        if n: k=back(lin(t,14.09,14.20),2.);s=passe('NAVN','anton',760);c.save();c.translate(EL/2,800);c.scale(1.25-.25*k,1.25-.25*k);skriv(c,'NAVN',0,versal('anton')*s/2,'anton',s,maling(BLK));c.restore()
        p=maling(BLK,Style=skia.Paint.kStroke_Style,StrokeWidth=7,PathEffect=skia.DashPathEffect.Make([4,17],0),StrokeCap=skia.Paint.kRound_Cap)
        for y in(1260,1460): c.drawLine(110,y,EL-110,y,p)
        if int((t-13.2)/.23)%2==0: c.drawRect(skia.Rect(118,1130,130,1240),maling(BLK))
    L=etiketbillede(NAT*1.15+.02,B(.16,.24,.42)*1.2,etikettex(f));k=lin(t,13.27,14.33);x,y,ro=ryst(t,7);im=kam(L,1.30-.16*eo(lin(t,13.27,13.8))+.05*k+.0*x,(.51,.52),(.5,.60),rot=-2.5+3.*k+ro,dx=x,dy=y);r=1-lin(t,13.27,13.60)
    if r>0: im=skumwipe(im,r**1.4,t+.2,(1.,.88,.85),1.60,46*r if r>.3 else None)
    G=Lag();Blok(G,t,[([('STARTEDE',13.30)],190,CREME),([('UDEN',13.69),('ET',13.89)],190,ACC)],y0=165,roere=5);return im,G,.30
# ---------- 7: gaden og graven ----------
def s7a(t):
    a=[(q[0]/SN['_px'][0],q[1]/1920) for q in SN['sc']][0];d=t-14.83;L=snorbillede(t,NAT*(.42+.12*slag(t)),B(.10,.17,.36)*.7,6,1 if d>=0 else 0);k=1-eo(lin(t,14.30,14.52));x,y,ro=ryst(t,13);z=1.20+(.16*eo(lin(t,14.83,14.95)) if d>=0 else 0)+.9*ei(lin(t,15.03,15.18),2);sv=4*math.exp(-max(0,d)/.22)*math.cos(max(0,d)*17) if d>=0 else 0
    im=kam(L,z,(a[0],.455),(.5,.60+.055*eo(lin(t,14.83,14.95))),rot=ro+sv-26*k,dx=x-900*k,dy=y);im=kblur(im,300*k,0);im=zblur(im,.5*lin(t,15.03,15.18),cy=.55);G=Lag();Blok(G,t,[([('FOR',14.35),('MEGET',14.51),('PÅ',14.73)],150,CREME),([('GADEN',14.83,ACC)],330,CREME)],y0=165,til=15.10,roere=14);return im,G,.30
def s7b(t):
    """inde fra tromlen: laagen glider for lyset som en formoerkelse"""
    k=eo(lin(t,15.14,16.28),1.7);P=Pl('inde');L=P.lys(R=NAT*1.05,S=B(.5,.6,.75));z=2.05-.93*k;c=(.497,.497);cy=.545;dr=kam(L,z,c,(.5,cy),rot=-70+150*k);dr=rotblur(dr,7*(1-k)+2,cy=H*cy,n=5);st=kam(L,z,c,(.5,cy),rot=8*(1-k));Y,X=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot(X-W/2,Y-H*cy);Ro=363*z;m=np.clip((Ro-r)/3.,0,1)[...,None];im=dr*(1-m)+st*m
    q=eio(lin(t,15.40,16.24));dx=Ro*(2.35-2.36*q);r2=np.hypot(X-W/2-dx,Y-H*cy+dx*.16);sk=np.clip((r2-Ro*1.02)/(16.+120*(1-q)),0,1);im=im*(sk*(1-.55*q)+0*q)[...,None]*1.;im=im*np.clip((1180-r)/480.,0,1)[...,None];kr=np.exp(-((r-Ro)/7.)**2)*sk*q;im+=kr[...,None]*B(.6,.85,1.)*2.0;x,y,ro=ryst(t,12);im=kam(im,1.,(.5,.5),(.5,.5),rot=ro,dx=x,dy=y)*(1-lin(t,16.24,16.30))
    G=Lag();Blok(G,t,[([('TAGER',15.18),('DEN',15.36),('MED',15.46),('I',15.72)],150,CREME)],y0=190,til=16.14);u=250;G.ord(t,'GRAVEN',15.86,W/2,H*cy+versal('anton')*u/2,u,f=ACC,fra=15.46,til=16.20,roere=10,pop=.5);return im,G,.30
# ---------- 8: verden vender i morgen ----------
def solv(a,el=.25): r=math.radians(a);return (math.sin(r),el,math.cos(r))
def omk_text(G,t,T,til,s1=165,s2=300,y0=165): Blok(G,t,[([('VERDEN',T[0]),('VENDER',T[1])],s1,CREME),([('I',T[2]),('MORGEN',T[3],ACC)],s2,CREME)],y0=y0,til=til,roere=6)
def spin(t,a,b,gr): k=eio(lin(t,a,b));k2=eio(lin(t+.02,a,b));return gr*k,abs(k2-k)*gr
def s8(t):
    n=1000;p=lin(t,16.37,16.42)*(1+.5*math.exp(-max(0,t-16.37)/.10)) if t>=16.37 else 0;v,dv=spin(t,16.83,17.33,360);lon=14-6*(t-16.37)-v;m=eo(lin(t,17.29,17.75));a=196-58*eio(lin(t,16.85,17.31))-62*m;gl=max(0,math.exp(-((a-112)/20)**2))*(1. if t>17.2 else 0)
    ef=lambda im,q: glimt(im,q*(.5+.35*.94),q*(.47-.35*.30),.9*gl*lin(t,17.25,17.33)+.10*m,.9)
    ind=trommel(t,tromle_tom(20+(t-16.4)*50-v*.9,dv*1.4,n),ev=.10*p+.55*m,lys=(1,.86,.68) if m>.02 else (.6,.75,1.),vand=-.66,vfarve=(.35,.55,.75),skum=.55,skumfarve=(1.-.0*m,1.+.07*m,1.+.26*m),skumlys=.55*p+1.15*m,slosh=.05+.10*slag(t,.3,[16.85,17.31]),jo=dict(R=.70,lon=lon,lat=44,sol=solv(a),st=2.7,nat=3.0*p*(1-.7*m),cy=.47),efter=ef if m>0 else None,drb=.7)
    P=Pl('port');M=np.float32(mm(ind,12.))+B(1.,.50,.17)*(1.5*m+2.2*gl);L=P.lys(R=NAT*.035*p+B(.05,.04,.03)*m,S=B(1.9,1.05,.5)*.12*m,M=tuple(M));s,al=paneltryk();paa(L,P.hj('panel'),s,al,'blaek');doer_ind(L,P,ind);x,y,ro=ryst(t,10);im=kam(L,1.03+.10*(1-eo(lin(t,16.33,16.9)))+.03*lin(t,17.3,18.2),(.5,.585),(.5,.60),rot=ro+5*math.sin(math.pi*lin(t,16.83,17.33)),dx=x,dy=y);G=Lag();omk_text(G,t,(16.37,16.85,17.16,17.31),18.12);return im,G,.35
# ---------- 9: vaeggen ----------
TY0,TY1=322,1842;TB=TY1-TY0
@functools.lru_cache(None)
def flisebil(g,n):
    a=np.zeros((1920,1080,3),np.float32);_mix(gr('strip',g),np.ones(3,np.float32),a);a=a[TY0:TY1]
    for _ in range(n): a=cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
    return a
from kerne import _mix
def vaeg(cx,cy,s,fn,R,ko=range(-2,6),ra=range(-2,7),rot=0.):
    """cx,cy: vaegpunkt midt paa skaermen, s: skala. fn(kol,raekke,n)->(indhold|None, M-farve)"""
    o=np.zeros((H,W,3),np.float32);lv=0 if s>.7 else 1 if s>.36 else 2;f=2**lv;A_=flisebil('R',lv);B_=flisebil('M',lv);th,tw=A_.shape[:2]
    for r in ra:
        for k in ko:
            x0=(k*1080-cx)*s+W/2;y0=(r*TB-cy)*s+H/2;x1=x0+1080*s;y1=y0+TB*s
            if x1<=0 or y1<=0 or x0>=W or y0>=H: continue
            n=int(max(120,613*s));I,m=fn(k,r,min(1000,n));T=A_*A3(*R)+B_*A3(*m);a,b,c,d=max(0,int(x0)),max(0,int(y0)),min(W,int(math.ceil(x1))),min(H,int(math.ceil(y1)));q=s*1080/tw;M=np.float32([[q,0,x0-a],[0,q,y0-b]]);g=cv2.warpAffine(T,M,(c-a,d-b),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            if I is not None: R_=296*1.035*s;X=x0+540*s-a;Y=y0+(1108-TY0)*s-b;paa(g,[(X-R_,Y-R_),(X+R_,Y-R_),(X+R_,Y+R_),(X-R_,Y+R_)],I,None,'lys')
            o[b:d,a:c]=g
    return o
BOG=['I','M','O','O','O','O','O','O','R','G','E','N'];BT=[19.00,19.12,19.18,19.28,19.38,19.48,19.58,19.68,19.76,19.83,19.88,19.93]
@functools.lru_cache(64)
def bogind(b,n):
    s,a=flade_tegn(n,n,lambda c: (skriv(c,b,n/2,n/2+versal('anton')*n*.80/2,'anton',n*.80,maling((1,1,1),.35,blur=n*.035)),skriv(c,b,n/2,n/2+versal('anton')*n*.80/2,'anton',n*.80,maling((1,1,1)))));return (a[...,None]*B(1.,.27,.05)*2.3).astype(np.float32)
def s9(t):
    k=eio(lin(t,18.60,19.06));k2=ei(lin(t,19.99,20.09),2);s=math.exp(math.log(1.80)*(1-k)+math.log(.25)*k);s=s*math.exp(1.55*k2) if k2 else s;v,dv=spin(t,18.62,19.10,300)
    def fn(c,r,n):
        i=(r-1)*4+c if 1<=r<=3 and 0<=c<4 else None
        if i is None: return None,(.0,.0,.0)
        tn=BT[i];on=t>=tn;p=(1+1.2*math.exp(-(t-tn)/.09)) if on else 0;mid=(r,c)==(2,1)
        if BOG[i]=='O' and (on or mid):
            u=1. if on else 0.;D=lin(t,18.15,18.2);I=trommel(t,tromle_tom(i*31+t*60,0,n),ev=.14+.5*u,lys=(1,.86,.68) if u else (.6,.75,1.),vand=-.62,vfarve=(.35,.55,.75),skum=.5,skumlys=.45,jo=dict(R=.74,lon=14-6*(t-16.37)-v+i*33*(not mid),lat=36,sol=solv(78 if on else 76,.3),st=2.7*(p if on else 1),nat=1.),drb=.0 if n<400 else .7);m=B(1.,.64,.36)*(1.5+2.2*(p-1 if on else 0)) if on else B(1.,.64,.36)*1.2;return I,tuple(m)
        if on: return bogind(BOG[i],n)*p,tuple(B(1.,.28,.07)*1.7*p)
        return None,(.0,.0,.0)
    # maskinen i raekke 2, kolonne 1 er den, vi kom fra
    dx,dy=1*1080+540,2*TB+(1108-TY0);ex,ey=2*1080,2.5*TB;kk=k;cx=dx+(ex-dx)*kk;cy=dy-(1126-960)/1.80*(1-kk)+(ey-dy)*kk;cx+=(2*1080+540-1080-cx)*0;L=vaeg(cx if not k2 else cx+(1620-cx)*eio(lin(t,19.99,20.06)),cy if not k2 else cy+(dy-cy)*eio(lin(t,19.99,20.06)),s,fn,NAT*(.10+.06*slag(t)));x,y,ro=ryst(t,8);im=kam(L,1.02,(.5,.5),(.5,.5),rot=ro+7*math.sin(math.pi*k),dx=x,dy=y) if (k or x or y) else L;im=zblur(im,.35*math.sin(math.pi*lin(t,18.60,19.06))+.6*k2);
    if t<18.72:
        A_=s8(t)[0]*1.;u=lin(t,18.60,18.72);A_=kam(A_,math.exp(math.log(s/1.80)),(.5,.585),(.5,.585),rot=7*math.sin(math.pi*k),dx=x*0,dy=y*0) if t>18.60 else A_;im=A_*(1-eio(u))+im*eio(u) if u>0 else A_
    G=Lag();Blok(G,t,[([('VERDEN',18.21),('VENDER',18.67)],165,CREME)],y0=165,til=19.97);return im,G,.35
# ---------- 10: verden graeder ----------
@functools.lru_cache(4)
def vridmaske(n): X,Y,R,_,_=net(n);return X,Y,R
def oeje(t,n,blink,kig,taar):
    """jordkloden som iris: sort pupil, glans og et laag af gummi"""
    def ef(im,n):
        X,Y,R=vridmaske(n);cx,cy=n*(.5+kig),n*.49;r=np.hypot(X-cx,Y-cy)/(n/2);p=np.clip((.215+.02*math.sin(t*5)-r)*n/2/2.5,0,1);rk=np.exp(-((r-.60)/.05)**2)*.75;im=im*(1-.97*p)[...,None]*(1-rk)[...,None];gx,gy=(X-cx+n*.085)/n,(Y-cy+n*.10)/n;g=np.clip((.036-np.hypot(gx,gy*1.15))*n/2.5,0,1);g2=np.clip((.013-np.hypot(gx-.15,gy-.17))*n/2.5,0,1)
        im=im+(g*3.+g2*1.4)[...,None]*A3(.85,.95,1.)
        for sg,b in((-1,blink),(1,blink*.55)):
            yk=n*(.5+sg*(.50-.50*b))-sg*n*.10*(1-((X[0]-n/2)/(n/2))**2)*(1-b);m=np.clip(sg*(Y-yk[None,:])/2.5,0,1)*(b>0);kt=np.exp(-np.abs(Y-yk[None,:])/(n*.012))*.5;lf=.035+.05*np.exp(-np.clip(sg*(Y-yk[None,:]),0,None)/(n*.03));im=im*(1-m)[...,None]+(lf*m+kt*m*.35)[...,None]*A3(.75,.9,1.)
        return im
    hv=np.full((n,n,3),0,np.float32);X,Y,R=vridmaske(n);hv[:]=(.50*(1-.55*np.clip(R-.35,0,1)))[...,None]*A3(.86,.95,1.);aa=stoej(512,31,4,5);a2=cv2.resize(aa,(n,n));vn=np.exp(-np.abs(a2-.5)/.012)*np.clip(R-.62,0,.4)*.9;hv*=1-vn[...,None]*A3(.1,.75,.8)
    return trommel(t,hv,ev=1.,vand=-.92+.42*taar,vfarve=(.50,.74,.86),vtaet=.45,skum=0,slosh=.03+.03*taar,jo=dict(R=.60,lon=14-6*(t-16.37),lat=34,sol=(-.25,.45,.85),st=1.7,nat=0,cx=.5+kig,cy=.49),efter=ef,drb=.0,kant=.8)
@nb.njit(fastmath=True,cache=True)
def _draabe(H_,M_,cx,cy,a,op,st):
    """en rund draabe med hale: hoejde i px, op = halens laengde i radier"""
    h,w=H_.shape
    for i in range(max(0,int(cy-a*op)-2),min(h,int(cy+a*1.15)+3)):
        for j in range(max(0,int(cx-a)-2),min(w,int(cx+a)+3)):
            y=i+.5-cy;x=j+.5-cx
            if y<0: u=-y/(a*op);ae=a*(1-.80*u**1.15);d=(x/max(.8,ae))**2+u*u*.9
            else: d=(x/a)**2+(y/(a*1.12))**2
            if d<1.:
                z=math.sqrt(1-d)*a*.62*st
                if z>H_[i,j]: H_[i,j]=z
                m=min(1.,(1-d)*3.2)*min(1.,st*1.3)
                if m>M_[i,j]: M_[i,j]=m
def taarer(img,t,S,lys=(.6,.8,.9),tint=(.86,.93,.97)):
    """taarer ned ad fronten. S: (x,y0,start,fart,bredde). Tyngden sidder i draaben; sporet er tyndt, brudt og efterlader perler"""
    x0,y0_=max(0,int(min(q[0] for q in S))-50),int(min(q[1] for q in S))-20;x1=min(img.shape[1],int(max(q[0] for q in S))+50);r_=img[y0_:,x0:x1];h,w=r_.shape[:2];H_=np.zeros((h,w),np.float32);M_=np.zeros((h,w),np.float32)
    for i,(x,ys,q,v,b) in enumerate(S):
        d=t-q
        if d<=0: continue
        r=np.random.default_rng(100+i);L=v*(d*.35+d*d*1.1)*(1+.10*math.sin(d*21+i));y1=ys+L;xx=lambda y:x-x0+7*math.sin(y*.011+i*2)+3*math.sin(y*.031+i);y=ys;bb=b*.20*(1+.5*r.random())
        while y<min(1919,y1-b):
            u=(y1-y)/max(60.,L);sv=.5+.5*math.sin(y*.019+i*3)
            if sv>.10: _draabe(H_,M_,xx(y),y-y0_,bb*(.6+.8*sv)*(1-.4*u)+1.4,1.6,.62*(1-.6*u)*(.35+.65*sv))
            y+=3.5
        for k in range(int(L/58)):
            yp=ys+18+k*58+r.uniform(-20,20);a=r.uniform(.16,.42)*b
            if yp<y1-b*2.2: _draabe(H_,M_,xx(yp)+r.uniform(-3,3),yp-y0_,a,1.25,1.)
        _draabe(H_,M_,xx(y1),y1-y0_,b*1.02,2.5,1.)
    gx=cv2.Sobel(H_,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(H_,cv2.CV_32F,0,1,ksize=3)/8;nz=1/np.sqrt(1+gx*gx+gy*gy);sp=np.clip((gx*.45+gy*.70+.55)*nz,0,1)**18;nl=np.clip((-gx*.25-gy*.85+.42)*nz,0,1)**5;Y,X=np.mgrid[0:h,0:w].astype(np.float32);b_=cv2.remap(r_,np.clip(X-gx*26,0,w-1),np.clip(Y-gy*26,0,h-1),cv2.INTER_LINEAR);k=np.sqrt(gx*gx+gy*gy);a=M_[...,None]
    r_[:]=r_*(1-a)+(b_*A3(*tint)*(1-.55*np.clip(k*1.1,0,1))[...,None]+(sp*2.6+nl*.75)[...,None]*A3(*lys))*a;return img
TAAR=[(470,1562,20.14,560,20),(612,1560,20.40,620,23),(540,1572,20.66,760,26),(405,1532,20.90,840,21),(676,1528,20.98,820,20),(508,1570,21.08,980,27),(580,1571,21.16,940,24),(440,1550,21.24,1000,19),(648,1545,21.32,1050,21)]
def s10(t):
    bl=max(math.exp(-((t-20.10)/.055)**2),math.exp(-((t-20.99)/.06)**2)*.9,.10+.10*lin(t,20.5,21.));kig=.03*math.sin((t-20)*2.6);ta=lin(t,20.1,21.0);ind=oeje(t,640,bl,kig,ta);L=front(t,NAT*(.17+.05*slag(t)),B(.05,.10,.22)*.6,ind,5.);taarer(L,t,TAAR)
    k=1-eo(lin(t,20.07,20.30));k2=ei(lin(t,21.50,21.72),2);x,y,ro=ryst(t,9);z=1.30+.05*lin(t,20.1,21.6)+.55*k+.52*k2;im=kam(L,z,(.5,.677),(.5,.585),rot=ro+.8*math.sin(t*1.9),dx=x,dy=y);im=zblur(im,.25*k+.30*k2);G=Lag();Blok(G,t,[([('GRÆD',20.06),('DE',20.33),('SIDSTE',20.56)],140,CREME),([('TÅRER',21.00,ACC)],245,CREME)],y0=150,til=21.60,roere=6,gab=112);return im,G,.35
# ---------- 11: inden verden vender sig om ----------
def bue(c,tx,cx,cy,r,vm,n,st,p,sp=0):
    """tekst paa en cirkel, midten ved vinkel vm (0 = oeverst, med uret)"""
    f=fnt(n,st);B_=[f.measureText(q)+sp for q in tx];tot=sum(B_);a=-tot/2
    for q,b in zip(tx,B_):
        v=vm+math.degrees((a+b/2)/r)
        if -100<((v+180)%360-180)<100: c.save();c.translate(cx,cy);c.rotate(v);c.translate(0,-r);c.drawString(q,-(b-sp)/2,0,f,p);c.restore()
        a+=b
def s11(t):
    """ordene sidder paa laagens ring; ringen drejer, saa det sungne ord er oeverst. Paa OM vender hele billedet"""
    O=[('INDEN',21.72,0),('VERDEN',21.95,58),('VENDER',22.31,121),('SIG',22.56,170),('OM',22.82,205)];v=O[0][2]
    for (w0,a,b),(w,q,g) in zip(O,O[1:]): v+=(g-b)*back(lin(t,q-.10,q+.07),1.3)
    n=1000;F_=lambda t:180*back(lin(t,22.95,23.20),1.25)+180*eio(lin(t,23.36,23.74));fl=F_(t);dv=abs(F_(t+.02)-fl);ind=trommel(t,tromle_tom(20+t*40+v,0,n),ev=.10,lys=(.6,.75,1.),vand=-.62,vfarve=(.35,.55,.75),skum=.5,skumlys=.45,slosh=.08,jo=dict(R=.66,lon=14-6*(t-16.37)-v*1.2,lat=36,sol=solv(200),st=2.2,nat=3.0,cy=.47),drb=.7);L=port(t,NAT*.030,B(.03,.05,.10),ind,12.);g=Lag();c=g.c;g.brugt=True;q=P_=Pl('port').hj('dor').mean(0)
    for w,q0,a in O:
        on=t>=q0-.001;p=.20 if not on else 1.;st=170 if len(w)>3 else 190
        if on: bue(c,w,540,1128,536,a-v,'anton',st,maling((0,0,0),.65,blur=11),2)
        k=1.;f=ACC if w in('VENDER','OM') else CREME;bue(c,w,540,1128,536,a-v,'anton',st,maling(f,p*(1 if not on else 1)),2)
    a=np.ndarray((H,W,4),np.uint8);g.S.readPixels(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),a,W*4,0,0);al=a[:,:,3:].astype(np.float32)/255;L=L*(1-al)+lut(a[:,:,:3])*al*1.05
    k=1-eo(lin(t,21.70,21.95));k2=eio(lin(t,23.40,23.74));x,y,ro=ryst(t,9);z=(1.0+.02*lin(t,21.7,23.4)+.18*math.sin(math.pi*lin(t,22.95,23.20)));im=kam(L,z,(.5,.5875),(.5,.60-.185*math.sin(math.radians(fl/2))**2),rot=ro+fl,dx=x,dy=y);im=rotblur(im,min(60,dv*1.2),cy=H*.60);return im,None,.35
# ---------- 12: rummet ruller ----------
def rumbillede(R,V,S,midt,mg,N_=(0,0,0),dl=None):
    P=Pl('rum');L=P.lys(R=R,V=V,S=S,M=mm(midt,mg),N=N_);
    q=P.hj('dor');c=q.mean(0);paa(L,c+(q-c)*(.176/.17),midt,None,'lys')
    if dl is not None:
        for f in('dorL','dorR'): q=P.hj(f);c=q.mean(0);paa(L,c+(q-c)*(.176/.17),dl,None,'lys')
    return L
def bogstaver(L,tx,tid,t,y,h,lys,f=CREME,maxb=980,spr=.03):
    """store bogstaver, der staar oven paa maskinerne: falder ned et for et"""
    st=min(h/versal('anton'),maxb/bred(tx,'anton',1000)*1000);w=bred(tx,'anton',st);x=W/2-w/2
    def fn(c,sk=False):
        xx=x
        for i,ch in enumerate(tx):
            b=fnt('anton',st).measureText(ch);d=t-tid-i*spr
            if d>0: k=min(1,d/.12);yy=y-(1-k)**2*420+(-16*abs(math.sin((d-.12)*18))*math.exp(-(d-.12)*9) if d>.12 else 0);sk and c.drawString(ch,xx+10,yy+6,fnt('anton',st),maling((0,0,0),.75,blur=12)) or (not sk and (c.drawString(ch,xx+7,yy+5,fnt('anton',st),maling([q*.38 for q in f])),c.drawString(ch,xx,yy,fnt('anton',st),maling(f))))
            xx+=b
    s,a=flade_tegn(W,H,lambda c:fn(c,True));L*=(1-a*.8)[...,None];s,a=flade_tegn(W,H,lambda c:fn(c));return L*(1-a[...,None])+s*a[...,None]*A3(*lys)
def F0(t): return 180+180*eio(lin(t,23.36,23.74)) if t<23.74 else 360.
def s12(t):
    n=256;T=(23.74,24.23,24.54,24.67);rul=360*eio(lin(t,24.18,24.68))-(360-F0(t));dr=360*(eio(lin(t+.02,24.18,24.68))-eio(lin(t,24.18,24.68)));m=eo(lin(t,24.62,24.95));nat=1-m;ind=trommel(t,tromle_tom(t*60,0,n),ev=.12+.5*m,lys=(1,.86,.68) if m>.3 else (.6,.75,1.),vand=-.62,vfarve=(.35,.55,.75),skum=.4,skumlys=.5,jo=dict(R=.70,lon=14-6*(t-16.37),lat=36,sol=solv(200-125*m),st=2.7,nat=3.*nat,cy=.47));dl=trommel(t,toej(t*30,n),ev=.10+.25*m,lys=(.7,.9,1.));fl=slag(t,.13)
    L=rumbillede(NAT*(.085*nat+.05*fl)+B(.05,.05,.05)*m,B(.16,.27,.62)*nat+B(1.9,1.2,.62)*m,B(1.7,.98,.52)*m,ind,60.,(.12*nat+.3*m,.16*nat+.2*m,.2*nat+.1*m),dl)
    if t<24.42: L=bogstaver(L,'VERDEN',23.52,t,1040,300,(.72,.82,.86),spr=.0,maxb=860)
    else: L=bogstaver(L,'MORGEN',24.60,t,1040,300,(1.35,1.2,1.05),f=ACC,spr=.018,maxb=880)
    zi=1-eo(lin(t,23.55,23.86),2.4);k2=ei(lin(t,25.30,25.58),2);x,y,ro=ryst(t,8);zz=1.10+.03*lin(t,24.7,25.3)+.38*math.sin(math.pi*lin(t,24.18,24.68))+3.3*zi+6.*k2;p=(.5,.5+(.71-.5)*zi+(.590-.5)*eio(lin(t,25.26,25.42)));im=kam(L,zz,p,(.5,.5+.10*zi+.16*k2),rot=rul+ro,dx=x,dy=y);im=rotblur(im,min(50,dr*1.1),n=13);im=zblur(im,.5*zi+.5*k2)
    G=Lag()
    if t>=24.20: Blok(G,t,[([('VENDER',24.23),('I',24.54)],210,CREME)],y0=165,til=25.42)
    return im,G,.35
# ---------- 13: i mooooorgen paa displayet ----------
@functools.lru_cache(64)
def prikmat(tx,raek=20,st=22):
    s=st*4;w=bred(tx,'barlow9',s,4)+8;S=skia.Surface(int(w),raek*4);c=S.getCanvas();c.clear(0);skriv(c,tx,4,raek*2+versal('barlow9')*s/2,'barlow9',s,maling((1,1,1)),4,-1);a=np.ndarray((raek*4,int(w),4),np.uint8);S.readPixels(skia.ImageInfo.Make(int(w),raek*4,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),a,int(w)*4,0,0);b=cv2.resize(a[:,:,0],(int(w)//4,raek),interpolation=cv2.INTER_AREA).astype(np.float32)/255;return np.clip((b-.38)*4,0,1)
def prikvis(M,off,kol=62,px=11):
    o=np.zeros((M.shape[0],kol),np.float32);off=int(round(off))
    for j in range(kol):
        if 0<=j+off<M.shape[1]: o[:,j]=M[:,j+off]
    y,x=np.mgrid[0:px,0:px]+.5;d=np.clip((px*.41-np.hypot(x-px/2,y-px/2))+.5,0,1);return np.kron(o+.007,d).astype(np.float32)
def s13(t):
    T=(25.60,26.03,26.36,26.50);v=-54+(54)*1.*0;v=trinvis(t,[(0,-125),(25.60,-54),(26.03,126),(26.36,20),(26.50,0)],.07);kol=62
    if t<26.03: M=prikmat('VERDEN',20,18.5);off=(M.shape[1]-kol)/2
    elif t<26.36: M=prikmat('VENDER',20,18.5);off=(M.shape[1]-kol)/2
    else:
        nO=1 if t<26.62 else min(8,1+int((t-26.62)/.085)+1);M=prikmat('I M'+'O'*nO+'RGEN');M0=prikmat('I M'+'O'*nO);fuld=M.shape[1];sl=eio(lin(t,27.16,27.40));off=0 if t<26.5 else max(0,M0.shape[1]-kol+3)*(1-sl)+(fuld-kol+2)*sl
        if t<26.50: M=prikmat('I');off=(M.shape[1]-kol)/2
    P_=[];
    for i in range(6):
        q=26.52+i*.115;d=t-q
        if d>0: P_.append((225+560*d,max(0,1-d/.62)**1.5*.34,4+9*d))
    p=slag(t,.13);akt='I MORGEN' if t>=26.50 else None;L=drejbillede(t,NAT*(.16+.07*p),B(.08,.12,.24)*.5,v,akt,prikvis(M,off),dst=2.8+1.2*p,D=1.3,ringe_=P_);k=1-eo(lin(t,25.56,25.80));k2=eio(lin(t,27.22,27.46));x,y,ro=ryst(t,8);z=1.03+.05*lin(t,26.4,27.3)+1.2*k+.0*k2;im=kam(L,z,(.508+.012*k,.47+.20*k+.20*k2),(.5,.47+.19*k2),rot=ro-3+4*lin(t,25.6,27.4)+60*k,dx=x,dy=y);im=zblur(im,.4*k)
    if k2: im=kblur(im,0,120*math.sin(math.pi*k2))
    return im,None,.38
# ---------- 14: den sidste taare ----------
GO=[('GRÆD',27.45,300,330),('DE',27.69,520,210),('SIDSTE',27.89,790,330),('TÅRER',28.36,0,0)]
def vandtekst(L,tx,y,h,t,t0,maxb=880,bob=1.):
    d=t-t0
    if d<0: return L
    st=min(h/versal('anton'),maxb/bred(tx,'anton',1000)*1000);S=skia.Surface(W,int(h*1.9));c=S.getCanvas();c.clear(0);k=1+.25*math.exp(-d/.05);c.translate(W/2,h*1.6);c.scale(k,k);skriv(c,tx,0,0,'anton',st,maling((1,1,1)));a=np.ndarray((int(h*1.9),W,4),np.uint8);S.readPixels(skia.ImageInfo.Make(W,int(h*1.9),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),a,W*4,0,0);m=np.zeros((L.shape[0],W),np.uint8);y0=int(y-h*.6);a=a[max(0,-y0):];y0=max(0,y0);m[y0:y0+a.shape[0]]=a[:,:,0]
    ww=np.sin(np.arange(L.shape[0])*.05+t*9)*2.2*math.exp(-d/.5)*bob;X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(L.shape[0],dtype=np.float32));m=cv2.remap(m,X+ww[:,None].astype(np.float32),Y,cv2.INTER_LINEAR);kt=cv2.GaussianBlur(m,(0,0),11).astype(np.float32)/255;L*=(1-.35*kt)[...,None];a=np.clip(m.astype(np.float32)/255*1.5,0,1)[...,None];yy=((np.arange(L.shape[0])-y)/h)[:,None,None].astype(np.float32);sp=(.84+.34*np.sin(yy*3.1+X[...,None]*.004+1.2+.5*math.sin(t*6)*math.exp(-d/.5)))*A3(.72,.90,.96);L[:]=L*(1-a)+(L*.35+sp*.62)*a;return vaadt(L,m,11.,lys=(1.5,1.9,2.1),tint=(.92,.95,.97),sl=5.)
def s14(t):
    P=Pl('gulv');rm=B(1.4,.2,.1)*0;L=P.lys(R=NAT*(.40+.10*slag(t))*(1-.75*lin(t,28.74,28.95)),M=B(.25,.45,.8)*.55,S=B(.10,.16,.34)*.5);D=[(300,470,27.45,9,1.,620),(760,560,27.69,8,1.,620),(540,820,27.89,10,1.,640),(250,1010,28.12,6,1.,600),(820,860,28.36,11,1.,660),(700,1180,28.55,6,1.,600),(540,1265,28.86,20,1.,820)];A_=t<28.33
    if A_: L=vandtekst(L,'GRÆD',235,215,t,27.45);L=vandtekst(L,'DE',490,150,t,27.69);L=vandtekst(L,'SIDSTE',680,215,t,27.89)
    else: L=vandtekst(L,'TÅRER',420,330,t,28.36,960)
    L=ringe(L,D,t,lys=(.7,.95,1.1),gl=.022)
    for x,y,q,*_ in D:                                          # draaben foer den rammer: skygge og lysende perle
        d=q-t
        if 0<d<.16: h=d/.16;r=int(9+34*h);m=np.zeros((1920,1080),np.uint8);cv2.circle(m,(int(x+(x-540)*h*.6),int(y+(y-960)*h*.6)),r,255,-1,cv2.LINE_AA);L=vaadt(L,cv2.GaussianBlur(m,(0,0),1+5*h),9.,lys=(1.4,1.8,2.),tint=(.6,.7,.76),sl=4.)
    k=1-eo(lin(t,27.42,27.66));k2=ei(lin(t,28.84,29.10),2.2);x,y,ro=ryst(t,7);z=1.03+.03*lin(t,27.4,28.8)+.5*k+7*k2;kk=lin(t,28.80,28.98);im=kam(L,z,(.5,.5+(.659-.5)*kk+.12*k),(.5,.5+(.60-.5)*kk*0+(.659-.5)*(1-kk)*0+.09*kk),rot=ro-7+9*lin(t,27.4,28.8)+70*k2-30*k,dx=x,dy=y);im=zblur(im,.3*k+.8*k2,cy=.59 if kk else .5);im=im*(1-eio(lin(t,29.0,29.10)));return im,None,.42
# ---------- 15: stilhed, og saa vender verden ----------
def s15(t):
    O=[('INDEN',29.13,29.29),('VERDEN',29.31,29.68),('VENDER',29.70,29.94),('SIG',29.96,30.16),('OM',30.18,30.40)];dr=t>=30.42;n=640
    if not dr:
        bl=int((t-29.1)/.5)%2==0;p=max([math.exp(-(t-a)/.16) for _,a,_ in O if t>=a] or [0]);ind=trommel(t,tromle_tom(20,0,n),ev=.035+.03*p,lys=(.6,.75,1.),vand=-.62,vfarve=(.35,.55,.75),skum=.5,skumlys=.12,slosh=.01,jo=dict(R=.66,lon=-60,lat=36,sol=solv(186,.1),st=1.5+1.0*p,nat=1.2,cy=.47),drb=.6);L=front(t,NAT*(.012+.02*p),B(.03,.05,.11)*.4,ind,8.,syvseg('23:59' if bl else '23 59'.replace(' ',':')),dst=2.6);z=1.02+.20*lin(t,29.1,30.4);im=kam(L,z,(.5,.55),(.5,.58),rot=-1.5*lin(t,29.1,30.4));im=im*(eo(lin(t,29.10,29.20)));G=Lag()
        for i,(w,a,b) in enumerate(O):
            if a-.001<=t<b+.02: s=min(520,passe(w,'anton',960));k=1+.16*(1-back(lin(t,a,a+.13),2.2))+.05*lin(t,a,b);r=180*back(lin(t,30.22,30.36),1.4) if w=='OM' else 0;y=820;c=G.c;G.brugt=True;c.save();c.translate(W/2,y);c.rotate(r);c.scale(k*(math.cos(2*math.pi*eio(lin(t,29.74,29.94))) if w=='VENDER' else 1) or .01,k);h=versal('anton')*s/2;skriv(c,w,0,h+14,'anton',s,maling((0,0,0),.6,blur=20));skriv(c,w,0,h,'anton',s,maling(ACC if w in('OM','VENDER') else CREME));c.restore()
        return im,G,.35
    d=t-30.42;m=eo(lin(t,30.42,31.45),1.6);hop=[30.42,30.70,31.03,31.40];tim=[0,120,240,360];mn=0
    for a,b,c_ in zip(hop[1:],tim,tim[1:]): mn+=(c_-b)*eo(lin(t,a-.05,a+.16),2)
    mn=int(mn);ind=trommel(t,toej(20+d*55*(1-.4*lin(t,30.4,31.4)),n),ev=1.0+.6*slag(t,.2),lys=(1.,.80,.58),vand=-.35+.35*math.exp(-d/.25)*math.cos(d*14),vfarve=(.80,.66,.46),vtaet=.3,skum=1.0+.8*math.exp(-d/.3),slosh=.20*math.exp(-d/.5)+.06,drb=.6,skumfarve=(1.,.95,.88));L=front(t,B(.055,.062,.066),B(1.62,.90,.45)*(.50+.50*m),ind,5.,syvseg('%02d:%02d'%(mn//60,mn%60)),v=trinvis(t,[(0,-128),(30.42,0)]),dst=3.2);fl=180*(1-back(lin(t,30.40,30.74),1.2));dv=180*abs(back(lin(t+.02,30.40,30.74),1.2)-back(lin(t,30.40,30.74),1.2));x,y,ro=ryst(t,20);z=1.62-.50*eo(lin(t,30.42,30.95))+.05*lin(t,30.9,31.6);k2=ei(lin(t,31.44,31.62),2);im=kam(L,z,(.5,.56),(.5,.56),rot=fl+ro,dx=x,dy=y);im=rotblur(im,min(60,dv*1.1),n=13);im=im+(math.exp(-d/.065)*1.7)*B(1.,.82,.62);im=im if not k2 else kblur(kam(im,1,(.5,.5),(.5-.9*k2,.5)),300*k2,0);return im,None,.22
