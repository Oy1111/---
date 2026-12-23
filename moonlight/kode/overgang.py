"""overgang: 34 skift, alle forskellige, plus noten og vandmaerket. A og B er funktioner, der tegner de to skud; maanen tegnes bagefter ovenpaa"""
from grund import *
import skud
from skud import SK,FF
from bold import sted_bold,tegn_bold
S={s.navn:s for s in SK}
_yy,_xx=np.mgrid[0:H//2,0:W//2].astype(np.float32);_xx=_xx*2+1;_yy=_yy*2+1
_g=np.random.default_rng(21);_st=cv2.GaussianBlur(_g.normal(0,1,(H//4,W//4)).astype(np.float32),(0,0),22);_st=(_st-_st.min())/(_st.max()-_st.min());_st2=cv2.GaussianBlur(_g.normal(0,1,(H//4,W//4)).astype(np.float32),(0,0),6);_st2=(_st2-_st2.min())/(_st2.max()-_st2.min());STOEJ=cv2.resize(_st*.75+_st2*.25,(W//2,H//2))
def paa(a,b,m):
    """b over a, hvor m (0-1, halv oploesning eller fuld) er 1"""
    if m.shape[0]!=H: m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)
    m=(m.clip(0,1)*255).astype(np.uint8);m3=cv2.merge([m,m,m]);return cv2.add(cv2.multiply(a,255-m3 if False else cv2.bitwise_not(m3),scale=1/255.),cv2.multiply(b,m3,scale=1/255.))
def poly(P): m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.round(P))],255,FF);return m.astype(np.float32)/255
def af(I,M,kant=cv2.BORDER_REFLECT_101): return cv2.warpAffine(I,np.float32(M),(W,H),flags=cv2.INTER_LINEAR,borderMode=kant)
def zr(I,z,v=0.,cx=540.,cy=960.,dx=0.,dy=0.,kant=cv2.BORDER_REFLECT_101): c,s=math.cos(v)*z,math.sin(v)*z;return af(I,[[c,-s,cx-c*cx+s*cy+dx],[s,c,cy-s*cx-c*cy+dy]],kant)
def sloer(I,x,y): x,y=int(abs(x))|1,int(abs(y))|1;return I if x<3 and y<3 else cv2.blur(I,(x,y))
E3=lambda u:u*u*(3-2*u)
def maanehul(t,A,B,p):                                                                       # 1: en ring vokser ud fra maanen
    b=sted_bold(t);r=40+2050*p**1.8;o=paa(A(),B(),(r-np.hypot(_xx-b.x,_yy-b.y))/6+.5);cv2.circle(o,(int(b.x),int(b.y)),int(r),(255,240,222),int(4+22*p),FF);return o
def stjerne(t,A,B,p):                                                                        # 2: 50'er-stjerne
    r=30+2700*p**2;v=p*1.1;P=[(540+math.sin(v+i*math.pi/5)*r*(1 if i%2==0 else .44),960-math.cos(v+i*math.pi/5)*r*(1 if i%2==0 else .44)) for i in range(10)];o=paa(A(),B(),poly(P));cv2.polylines(o,[np.int32(P)],True,(255,240,222),18,FF);return o
def hjerte(t,A,B,p):                                                                         # 4: et hjerte aabner
    s=2+150*p**2.1;q=np.linspace(0,2*math.pi,160);P=np.stack([540+16*np.sin(q)**3*s,900-(13*np.cos(q)-5*np.cos(2*q)-2*np.cos(3*q)-np.cos(4*q))*s],1);o=paa(A(),B(),poly(P));cv2.polylines(o,[np.int32(P)],True,(214,196,255),20,FF);return o
def strimler(t,A,B,p):                                                                       # 5: de to halvdele kommer oppefra og nedefra
    a,b=A(),B();k=1-ud(p,3);d=int(H*k);o=a.copy()
    if d<H: o[:H-d,:540]=b[d:,:540];o[d:,540:]=b[:H-d,540:]
    return o
def persienne(t,A,B,p):                                                                      # 6: lameller vender
    a,b=A(),B();o=np.zeros_like(a);n=10;h=H//n
    for i in range(n):
        q=kl(p*1.6-.06*i);c=abs(math.cos(q*math.pi));s=a if q<.5 else b;k=max(2,int(h*c));y=i*h+(h-k)//2;o[y:y+k]=cv2.convertScaleAbs(cv2.resize(s[i*h:(i+1)*h],(W,k),interpolation=cv2.INTER_AREA),alpha=.45+.55*c)
    return o
def pisk(t,A,B,p):                                                                           # 7: kameraet pisker til siden
    k=E3(p);n=int(W*k);a,b=A(),B();o=np.empty_like(a);o[:,:W-n]=a[:,n:] if n else a;o[:,W-n:]=b[:,:n];return sloer(o,W*6*p*(1-p)*.16,1)
def horisont(t,A,B,p):                                                                       # 8: dagen stiger op nedefra
    y=H+60-(H+200)*E3(p);k=y+90*((_xx-540)/540)**2;o=paa(A(),B(),(_yy-k)/5+.5);g=np.exp(-np.abs(_yy-k)/30)*1.;g=cv2.resize(g,(W,H));return cv2.add(o,(g[...,None]*np.float32((150,215,255))).astype(np.uint8))
def overstraal(t,A,B,p):                                                                     # 9: solen braender filmen hvid
    q=1-abs(2*p-1);o=A() if p<.5 else B();return cv2.convertScaleAbs(o,alpha=1+1.6*q,beta=170*q**1.4)
def urviser(t,A,B,p):                                                                        # 10: visere fejer rundt om haandleddet
    v=E3(p)*2*math.pi;x,y=skud.URX,skud.URY;a=np.mod(np.arctan2(_xx-x,-(_yy-y)),2*math.pi);r=np.hypot(_xx-x,_yy-y);o=paa(A(),B(),(v-a)*r/6+.5);cv2.line(o,(int(x),int(y)),(int(x+math.sin(v)*2400),int(y-math.cos(v)*2400)),(255,242,226),18,FF);return o
def oejenlaag(t,A,B,p):                                                                      # 11: oejet blinker
    q=E3(1-abs(2*p-1));o=A() if p<.5 else B();u=(_xx-540)/620;f=1-.62*u*u;t1=960-1150*(1-q)*f;t2=960+1150*(1-q)*f;m=np.maximum((t1-_yy)/26+.5,(_yy-t2)/26+.5);return paa(o,np.zeros_like(o)+np.uint8([14,8,5]),m)
def dyk(t,A,B,p):                                                                            # 12: ned i lommen
    if p<.5: q=p*2;o=zr(A(),1+2.2*q**2,0,540,1290,0,-320*q);return cv2.convertScaleAbs(o,alpha=1-.93*q**1.5)
    q=p*2-1;return cv2.convertScaleAbs(zr(B(),1+.35*(1-ud(q)),0),alpha=.07+.93*ud(q,2))
def fald(t,A,B,p):                                                                           # 13: billedet falder ned af vaeggen
    b=B();a=A();v=.42*p**1.6;c,s=math.cos(v),math.sin(v);dy=1900*p**2.2;M=np.float32([[c,-s,60-60*c+30*s],[s,c,30-60*s-30*c+dy]]);m=af(np.full((H,W),255,np.uint8),M,cv2.BORDER_CONSTANT);sk=cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),8);b=laeg(b,(6,3,2),cv2.resize(sk,(W,H)),18,26,.7);return paa(b,af(a,M),m.astype(np.float32)/255)
def feltzoom(t,A,B,p):                                                                       # 14: ind i det sidste minde
    q=E3(p);z=1+2.05*q;o=zr(A(),z,0,540+540*.93,1500);return cv2.addWeighted(o,1-bl(.45,1,p),zr(B(),1.25-.25*ud(p)),bl(.45,1,p),0)
def fart(t,A,B,p):                                                                           # 15: fartstriber
    o=A() if p<.5 else B();q=1-abs(2*p-1);return sloer(np.roll(o,int(-520*q*(1 if p<.5 else -1)),1),360*q,1)
def rift(t,A,B,p):                                                                           # 16: billedet rives over
    a,b=A(),B();q=ind(p,1.6);y=np.arange(H);k=540+36*np.sin(y*.013)+22*np.sin(y*.041+1)+np.interp(y,np.arange(0,H+40,40),np.random.default_rng(5).uniform(-26,26,H//40+1));d=q*760;o=b
    X=np.arange(W)[None].astype(np.float32);K=k[:,None].astype(np.float32);v1=np.clip(K-d-X,0,1);v2=np.clip(X-K-d,0,1);h1=np.clip(K-d+14-X,0,1)-v1;h2=np.clip(X-K-d+14,0,1)-v2
    L=cv2.warpAffine(a,np.float32([[1,0,-d],[0,1,40*q]]),(W,H),borderMode=cv2.BORDER_REFLECT);R=cv2.warpAffine(a,np.float32([[1,0,d],[0,1,-30*q]]),(W,H),borderMode=cv2.BORDER_REFLECT);sk=np.clip(1-np.maximum(X-K+d,0)/60,0,1)*np.clip(1-np.maximum(K+d-X,0)/60,0,1);o=paa(o,L,v1);o=paa(o,R,v2);return paa(o,np.full_like(o,(236,240,244)),h1.clip(0,1)+h2.clip(0,1))
def mosaik(t,A,B,p):                                                                         # 17: store klodser
    q=1-abs(2*p-1);n=max(1,int(8+92*q));o=A() if p<.5 else B();w,h=max(2,W//n),max(2,H//n);return o if n<9 else cv2.resize(cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_NEAREST)
def pladen(t,A,B,p):                                                                         # 18: billedet bliver en plade, der drejer sig ned paa plads
    r=1500*(1-ud(p,2.4))+262*0;x=540+(skud.PX-540)*E3(p);y=960+(skud.PY-960)*E3(p);v=p*2.2;a=zr(A(),1-.45*p,v,540,960,x-540,y-960);o=paa(B(),a,(r-np.hypot(_xx-x,_yy-y))/4+.5)
    for k in (1.,.86,.72): cv2.circle(o,(int(x),int(y)),int(r*k),(40,22,14),max(2,int(14*(1-p))),FF)
    return o
def rul(t,A,B,p):                                                                            # 19: filmen ruller et billede videre
    k=E3(p);h=H+90;d=int(h*k);a,b=A(),B();S_=np.zeros((h+H,W,3),np.uint8);S_[:H]=a;S_[H:h]=(10,8,8);S_[h:h+H]=b
    for x in range(20,W,120): cv2.rectangle(S_,(x,H+18),(x+74,H+72),(238,226,212),-1)
    return sloer(S_[d:d+H],1,150*4*p*(1-p)*.5)
def vippe(t,A,B,p):                                                                          # 20: balancen ryger, billedet glider af
    v=-.62*ind(p,1.7);c,s=math.cos(v),math.sin(v);M=np.float32([[c,-s,540-540*c+960*s-2100*ind(p,3.0)],[s,c,960-540*s-960*c+300*p*p]]);a=A();m=af(np.full((H,W),255,np.uint8),M,cv2.BORDER_CONSTANT);b=B();sk=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),8),(W,H));laeg(b,(6,3,2),sk,20,30,.7);return paa(b,af(a,M),m.astype(np.float32)/255)
def fold(t,A,B,p):                                                                           # 21: folder sammen om midten
    q=ind(p,1.5);a,b=A(),B();h=int(960*(1-q));o=b
    if h>2: o[:h]=cv2.convertScaleAbs(cv2.resize(a[:960],(W,h),interpolation=cv2.INTER_AREA),alpha=1-.5*q);o[H-h:]=cv2.convertScaleAbs(cv2.resize(a[960:],(W,h),interpolation=cv2.INTER_AREA),alpha=1-.5*q);cv2.line(o,(0,h),(W,h),(250,240,228),8);cv2.line(o,(0,H-h),(W,H-h),(250,240,228),8)
    return o
def styrtzoom(t,A,B,p):                                                                      # 22: styrtzoom
    o=zr(A(),1+3.*p**1.6,0,540,960) if p<.5 else zr(B(),1+1.1*(1-ud((p-.5)*2)),0,540,900);return radial(o,.10*(1-abs(2*p-1)))
def radial(o,k,cx=540.,cy=960.):
    if k<.004: return o
    s=cv2.resize(o,(W//2,H//2),interpolation=cv2.INTER_AREA).astype(np.float32);q=s*0
    for i in range(6): z=1+k*i/5;q+=cv2.warpAffine(s,np.float32([[z,0,cx/2*(1-z)],[0,z,cy/2*(1-z)]]),(W//2,H//2),borderMode=cv2.BORDER_REFLECT)
    return cv2.resize((q/6).clip(0,255).astype(np.uint8),(W,H))
def negativ(t,A,B,p):                                                                        # 23: negativ-billede
    o=A() if p<.4 else B();return cv2.LUT(cv2.merge([cv2.bitwise_not(cv2.cvtColor(o,cv2.COLOR_BGR2GRAY))]*3),DUO) if .25<p<.75 else o
def visker(t,A,B,p):                                                                         # 24: vinduesvisker fra bunden
    v=-1.75+3.5*E3(p);a=np.arctan2(_xx-540,-(_yy-2250));m=(v*.42-a)*np.hypot(_xx-540,_yy-2250)/6+.5;o=paa(A(),B(),m);q=v*.42;cv2.line(o,(int(540+math.sin(q)*200),int(2250-math.cos(q)*200)),(int(540+math.sin(q)*2500),int(2250-math.cos(q)*2500)),(30,20,16),26,FF);return o
def kort(t,A,B,p):                                                                           # 25: kortet vendes
    c=math.cos(p*math.pi);s=A() if p<.5 else B();w=max(4,int(W*abs(c)));o=np.full((H,W,3),(16,8,5),np.uint8);k=.90+.10*abs(c);h=int(H*k);q=cv2.resize(s,(w,h),interpolation=cv2.INTER_AREA);x,y=(W-w)//2,(H-h)//2;o[y:y+h,x:x+w]=cv2.convertScaleAbs(q,alpha=.55+.45*abs(c));return o
_sb=_g.permutation(6*10).reshape(10,6)/60.
def skakbraet(t,A,B,p):                                                                      # 26: felterne skifter et for et
    m=np.clip((p*1.35-_sb*.95)/.16,0,1).astype(np.float32);a,b=A(),B();o=a;d=180;hh=192
    for j in range(10):
        for i in range(6):
            q=m[j,i]
            if q<=0: continue
            r=int(d*.5*q);s=int(hh*.5*q);x,y=i*d+d//2,j*hh+hh//2;o[y-s:y+s,x-r:x+r]=b[y-s:y+s,x-r:x+r]
    return o
def tunnel(t,A,B,p):                                                                         # 27: vejen kommer ud af midten
    q=ind(p,1.9);a=zr(A(),1+1.6*q,0,540,960);z=max(.03,q);M=[[z,0,540-540*z],[0,z,960-960*z]];b=B();m=af(np.full((H,W),255,np.uint8),M,cv2.BORDER_CONSTANT);o=paa(a,af(b,M),m.astype(np.float32)/255);x,y=int(540*z),int(960*z);cv2.rectangle(o,(540-x,960-y),(540+x,960+y),(250,240,228),max(3,int(22*z)),FF);return o
def spol(t,A,B,p):                                                                           # 29: baandet spoler
    a,b=A(),B();d=int(H*p*1.0);o=np.roll(np.concatenate([a,b],0),-int(H*E3(p)),0)[:H].copy();r=np.random.default_rng(int(t*30));q=1-abs(2*p-1)
    for i in range(int(12*q)+1): y=int(r.integers(0,H-60));h=int(r.integers(8,54));o[y:y+h]=np.roll(o[y:y+h],int(r.integers(-160,160)*q),1);o[y:y+3]=cv2.add(o[y:y+3],(90,90,90,0))
    return o
def noeglehul(t,A,B,p):                                                                      # 30: alt svinder ind i et noeglehul
    b=B();q=ud(p,2.2);z=1+9*(1-q)**2.2;h=skud._dr[1];m=af(h,[[z,0,540-540*z],[0,z,660-660*z]],cv2.BORDER_CONSTANT)
    d=af(skud._dr[0],[[z,0,540-540*z],[0,z,660-660*z]],cv2.BORDER_REPLICATE);k=bl(.45,1,p);o=paa(d,cv2.addWeighted(A(),1-k,b,k,0),m.astype(np.float32)/255);return cv2.addWeighted(o,1-bl(.7,1,p),b,bl(.7,1,p),0)
def doeren(t,A,B,p):                                                                         # 31: doeren gaar op
    a,b=A(),B();q=E3(p);w=W*math.cos(q*math.pi/2);h=190*math.sin(q*math.pi/2);M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32([[0,0],[w,-h],[w,H+h],[0,H]]));m=cv2.warpPerspective(np.full((H,W),255,np.uint8),M,(W,H));d=cv2.convertScaleAbs(cv2.warpPerspective(a,M,(W,H),borderMode=cv2.BORDER_REPLICATE),alpha=1-.6*q);b=cv2.convertScaleAbs(b,alpha=.45+.55*q);return paa(b,d,m.astype(np.float32)/255)
def bladre(t,A,B,p):                                                                         # 32: siden i avisen vendes
    a,b=A(),B();x=W*(1-E3(p)*1.18);kr=170;o=b
    X=_xx;k=x+.16*(H-_yy)-150;m=np.clip((k-X)/2+.5,0,1);o=paa(o,a,m);d=X-k;bg=(d>=0)&(d<kr);u=np.clip(d/kr,0,1);sh=np.where(bg,.62+.38*np.sin(u*math.pi),0).astype(np.float32);sk=np.clip(1-(d-kr)/110,0,1)*(d>=kr)*.55;o=cv2.multiply(o,cv2.merge([cv2.resize((1-sk).astype(np.float32),(W,H))]*3),dtype=cv2.CV_8U);P=(np.float32((226,232,236))[None,None]*cv2.resize(sh,(W,H))[...,None]).clip(0,255).astype(np.uint8);return paa(o,P,cv2.resize(bg.astype(np.float32),(W,H)))
def roeg(t,A,B,p):                                                                           # 33: roegen oploeser billedet
    a,b=A(),B();y=cv2.GaussianBlur(cv2.cvtColor(cv2.resize(a,(W//2,H//2)),cv2.COLOR_BGR2GRAY),(0,0),9).astype(np.float32)/255;f=.55*STOEJ+.45*y;f=(f-f.min())/(f.max()-f.min()+1e-6);m=np.clip((p*1.25-f)/.16+.0,0,1);k=np.exp(-((p*1.25-f-.08)/.10)**2);o=paa(a,b,m);return cv2.add(o,cv2.merge([(cv2.resize(k,(W,H))*120).astype(np.uint8)]*3))
def navzoom(t,A,B,p):                                                                        # 34: hjulet snurrer, og vi flyver ind i navet
    if p<.55: q=p/.55;return radial(zr(A(),1+2.6*q**2,1.0*q*q,540,900),.10*q,540,900)
    q=(p-.55)/.45;return radial(zr(B(),1+.9*(1-ud(q)),.35*(1-ud(q)),540,700),.08*(1-q),540,700)
# (fra, til, start, slut, skift)
SKI=[('danser','moonlight',1.40,1.60,maanehul),('moonlight','ringer',2.50,2.72,stjerne),('derhjemme','lover',5.92,6.14,hjerte),('lover','selv',7.68,7.92,strimler),('selv','udenfor',9.24,9.50,persienne),('udenfor','natten',10.50,10.70,pisk),('natten','sol',11.88,12.14,horisont),
 ('sol','haandled',15.76,15.96,overstraal),('haandled','droemmer',17.22,17.46,urviser),('droemmer','oejne',18.03,18.25,oejenlaag),('oejne','historier',19.80,20.02,dyk),('historier','oplevet',21.14,21.38,fald),('oplevet','khouya',22.78,23.00,feltzoom),('khouya','langsommer',23.40,23.56,fart),('langsommer','klokken',24.34,24.56,rift),
 ('klokken','taenkt',25.83,26.01,mosaik),('taenkt','sang',27.10,27.36,pladen),('sang','balance',28.30,28.50,rul),('balance','vaelter',29.80,30.04,vippe),('vaelter','samme',31.10,31.30,fold),('samme','skelet',32.42,32.60,styrtzoom),('skelet','bange',33.20,33.36,negativ),('bange','aendret',33.88,34.10,visker),
 ('aendret','smutter',35.16,35.38,kort),('smutter','dum',37.20,37.42,skakbraet),('dum','ender',38.38,38.58,tunnel),('vide','fortiden',41.50,41.70,spol),('fortiden','liv',44.24,44.56,noeglehul),('liv','forsiden',45.60,45.84,doeren),('forsiden','overdriv',48.24,48.50,bladre),('overdriv','aarstiden',49.52,49.78,roeg),('aarstiden','natten2',51.72,52.02,navzoom)]
def _ved(t): return next((s for s in SK if s.a<=t<s.b),SK[-1])
def billedet(t):
    for a,b,t0,t1,f in SKI:
        if t0<=t<t1:
            X,Y=S[a],S[b]
            if f is noeglehul and skud._dr is None: skud._dr=skud._doer()
            m=f is overstraal;o=f(t,lambda: X.tegn(t,m),lambda: Y.tegn(t,m),(t-t0)/(t1-t0));o=np.ascontiguousarray(o);o=o if m else tegn_bold(o,t)
            if f is urviser: skud.over11(o,t)
            return o
    return _ved(t).tegn(t)
# ---------------------------------------------------------------- note og vandmaerke
@lru_cache(maxsize=2)
def _note():
    f=ImageFont.truetype(FT+'inter-600.ttf',43);s='POV: I er de sidste i karaokebaren';b=int(f.getlength(s))+76;q=3;K=Image.new('L',(b*q,92*q),0);ImageDraw.Draw(K).rounded_rectangle([0,0,b*q-1,92*q-1],30*q,fill=255);K=K.resize((b,92),Image.LANCZOS);T=Image.new('L',(b,92),0);ImageDraw.Draw(T).text((b/2,46),s,font=f,fill=255,anchor='mm');return np.asarray(K),np.asarray(T)
@lru_cache(maxsize=2)
def _vm():
    f=ImageFont.truetype(FT+'inter-600.ttf',30);s='RAPFRADK';m=9;b=int(sum(f.getlength(c)+m for c in s)-m)+40;T=Image.new('L',(b,70),0);d=ImageDraw.Draw(T);x=20
    for c in s: d.text((x,46),c,font=f,fill=255,anchor='ls');x+=f.getlength(c)+m
    a=np.asarray(T);return a,cv2.GaussianBlur(np.roll(a,1,0),(0,0),3)
def note_maerke(I,t):
    a,s=_vm();x,y=540-a.shape[1]//2,974-35;laeg(I,(0,0,0),s,x,y,.55);laeg(I,(255,255,255),a,x,y,.38)
    al=1-bl(3.95,4.15,t) if t<20 else bl(54.30,54.44,t)
    if al>0: K,T=_note();x,y=540-K.shape[1]//2,184-46;laeg(I,(0,0,0),K,x,y,.94*al);laeg(I,(255,255,255),T,x,y,al)
    return I
