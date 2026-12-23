"""overgang: 31 skift, alle forskellige og tegnet i videoens egen streg, plus noten og vandmaerket"""
from ting import *
import tekst as T,sA,sB,sC,sD
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
SK=sA.SC+sB.SC+sC.SC+sD.SC;S={s['n']:s for s in SK}
hw,hh=W//2,H//2;_y,_x=np.mgrid[0:hh,0:hw].astype(F32);_x=_x*2+1;_y=_y*2+1
E3=lambda u:u*u*(3-2*u)
def tegn(s,t): C=Ark();s['f'](C,t);return C
def paa(A,B,m):
    """B over A, hvor m (halv oploesning eller fuld) er 1"""
    M=m if m.shape[0]==H else cv2.resize(m.astype(F32),(W,H),interpolation=cv2.INTER_LINEAR);M=np.clip(M,0,1);g=cv2.resize(M,(A.G.shape[1],A.G.shape[0]),interpolation=cv2.INTER_AREA);A.I=A.I*(1-M)+B.I*M;A.G=A.G*(1-g)+B.G*g;return A
def af(C,M,kant=cv2.BORDER_REFLECT_101,v=0.):
    M=np.float32(M);C.I=cv2.warpAffine(C.I,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=kant,borderValue=v);N=M.copy();N[:,2]/=6;C.G=cv2.warpAffine(C.G,N,(C.G.shape[1],C.G.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT if kant==cv2.BORDER_CONSTANT else cv2.BORDER_REPLICATE);return C
def zr(C,z=1.,v=0.,cx=540.,cy=960.,dx=0.,dy=0.,kant=cv2.BORDER_REFLECT_101): c,s=math.cos(math.radians(v))*z,math.sin(math.radians(v))*z;return af(C,[[c,-s,cx-c*cx+s*cy+dx],[s,c,cy-s*cx-c*cy+dy]],kant)
def sloer(C,x,y):
    x,y=int(abs(x))|1,int(abs(y))|1
    if x>2 or y>2: C.I=cv2.blur(C.I,(x,y))
    return C
def fl(P,u=0): m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.round(np.asarray(P)*16))],255,cv2.LINE_AA,4);return m.astype(F32)/255
def stroeg(C,P,b,v): cv2.polylines(C.I,[np.int32(np.round(np.asarray(P)*16))],False,v,int(b),cv2.LINE_AA,4)
def maanematch(t,A,B,p):                                                   # maanen paa himlen bliver drejeskiven
    q=E3(p);x,y,r=540,mix(640,850,q),mix(566,432,q);zr(A,r/566,0,540,640,0,y-640);zr(B,r/432,0,540,850,0,y-850);d=np.hypot(_x-x,_y-y);m=np.where(d<r,gl(p,.18,.55),np.clip((r+1500*ind(lin(p,.42,1.),1.6)-d)/60,0,1)*(p>.42));return paa(A,B,m)
def snor(t,A,B,p):                                                         # ned langs telefonsnoren
    q=E3(p);b=190*math.sin(math.pi*p);sloer(af(A,[[1,0,0],[0,1,-q*H]]),1,b);sloer(af(B,[[1,0,0],[0,1,(1-q)*H]]),1,b);m=(_y>H*(1-q)).astype(F32);C=paa(A,B,m);P=[(540+math.cos(a)*70,(a*26-q*H*1.6)%(H+500)-200) for a in np.linspace(0,140,420)]
    k=[(540+math.cos(a)*62,a*21-300-900*q+math.sin(a)*20) for a in np.linspace(0,150,520)];C.l=Lys(200,300,500);C.kaede(k,[15]*520,1.0*math.sin(math.pi*p)**.4,2,10,B=[math.sin(math.pi*p)**.3]*520);return C
def blink(t,A,B,p):                                                        # husets oejne blinker
    u=1-abs(2*p-1);C=A if p<.5 else B;h=E3(kl(u*1.12));k=1060*h;b=130*(1-h)
    for sg in (-1,1):
        yk=lambda x:(-20+k+b*(1-((x-540)/600)**2)*-1) if sg<0 else H+20-k*.86+b*(1-((x-540)/600)**2);X=np.linspace(-40,1120,30);P=[(x,yk(x)) for x in X];C.l=Lys(540,300,700);C.form(np.vstack([P,[(1140,-160 if sg<0 else H+160),(-60,-160 if sg<0 else H+160)]]),R=150,al=.62,sd=sg,v=0,ao=30)
    return C
def rift(t,A,B,p):                                                         # papiret rives paa skraa
    r=np.random.default_rng(3);X=np.linspace(-40,1120,44);L=1120-.42*X+r.normal(0,20,44)+26*np.sin(X*.02);q=ind(p,1.7);m1=fl(np.vstack([np.stack([X,L],1),[(1140,-60),(-60,-60)]]));O=A.I.copy();ka=fl(np.vstack([np.stack([X,L-15-10*r.random(44)],1),np.stack([X,L+15+12*r.random(44)],1)[::-1]]))
    G=A.G*(1-p)+B.G*p;I=B.I
    for m,dx,dy,v in ((1-m1,90*q,1500*q,9*q),(m1,-70*q,-1600*q,-7*q)):
        c,s=math.cos(math.radians(v)),math.sin(math.radians(v));M=np.float32([[c,-s,540-c*540+s*960+dx],[s,c,960-s*540-c*960+dy]]);mm=cv2.warpAffine(m,M,(W,H));k=np.clip(cv2.warpAffine(ka,M,(W,H)),0,1);oo=cv2.warpAffine(O,M,(W,H));sk=cv2.blur(cv2.warpAffine(m,M,(W,H)),(61,61));I=I*(1-.75*np.clip(sk*1.2-mm,0,1));I=I*(1-mm)+(oo*(1-k)+(.80+.16*TAND[:1,:1])*k)*mm
    B.I=I.astype(F32);B.G=G;return B
def rullende(t,A,B,p):                                                     # hendes hoved triller ind og visker rent
    x=mix(-420,1500,E3(p)*.6+p*.4);m=np.clip((x-_x-60*np.sin(_y*.004+1))/40,0,1);C=paa(A,B,m);C.l=Lys(300,200,600);v=(x+300)/300*57;y=1010-70*abs(math.sin(p*7.5))
    C.moerk(x,1340,330,60,.6)
    with C.k(300,x,y,v): haarlok(C,.6,t,True,1.,.55);C.kranie(0,0,1.,0,lid=.8,blik=(0,0),ao=30);haarlok(C,.6,t,False,1.,.55)
    return C
def zoomind(t,A,B,p):                                                      # gennem rammen ind i maleriet
    if p<.5: q=ind(p*2,2.);C=zr(A,1+3.2*q,6*q,700,520);k=q
    else: q=1-ud(p*2-1,2.);C=zr(B,1+1.1*q,-5*q,540,700);k=q
    if k>.04:
        O=C.I.copy()
        for j in range(1,5): C.I+=cv2.warpAffine(O,np.float32([[1+.05*k*j,0,-(.05*k*j)*620],[0,1+.05*k*j,-(.05*k*j)*620]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        C.I/=5
    return C
_STR=cv2.resize(STR[:480,:540],(hw,hh),interpolation=cv2.INTER_LINEAR);_SK=cv2.warpAffine(cv2.resize(STR[:256,:1024],(2200,1100),interpolation=cv2.INTER_CUBIC),cv2.getRotationMatrix2D((1100,550),24,1.35),(hw+700,hh+400))[200:200+hh,350:350+hw]
def daggry(t,A,B,p):                                                       # dagen skraveres ind fra hoejre
    q=np.clip(((1-_x/W)*.62+.30*(1-_y/H)*.3)+(_SK-.5)*1.1,-.4,1.4);return paa(A,B,np.clip((p*1.75-.35-q)*9,0,1))
def zoomud(t,A,B,p): q=E3(p);zr(A,mix(1,.645,q),0,540,560);zr(B,mix(1.55,1,q),0,540,560);return paa(A,B,np.full((hh,hw),gl(p,.25,.8),F32))   # solen bliver til solen i vinduet
def gardinop(t,A,B,p):                                                     # gardinet smutter op
    q=ind(p,1.9);y=H*(1-q)+20;af(A,[[1,0,0],[0,1,-q*H]]);sloer(A,1,120*q);C=paa(B,A,np.clip((y-_y)/3,0,1));C.moerk(540,y+20,800,120,.7);C.l=Lys(300,200,600);C.knogle((-60,y),(1140,y),44,40,40,44,.9,3,26);return C
def fald(t,A,B,p):                                                         # billedet tipper og falder ned som uret
    q=ind(p,2.);v=-34*q;c,s=math.cos(math.radians(v)),math.sin(math.radians(v));M=np.float32([[c,-s,120-c*120+s*0-60*q],[s,c,0-s*120+2100*q*q]]);a=cv2.warpAffine(A.I,M,(W,H));m=cv2.warpAffine(np.ones((H,W),F32),M,(W,H));sk=cv2.blur(m,(81,81));B.I=B.I*(1-.7*np.clip(sk-m,0,1));B.I=B.I*(1-m)+a*m;B.G=B.G*p+A.G*(1-p);return B
def boble(t,A,B,p):                                                        # droemmeboblen
    R=30+1500*ind(p,1.7);cx,cy=mix(270,540,p),mix(620,800,p);d=np.full_like(_x,1e6);K=[(math.cos(a)*R*.74,math.sin(a)*R*.62,R*.42) for a in np.linspace(0,5.6,9)]+[(0,0,R*.74)]
    for a,b,r in K: d=np.minimum(d,np.hypot(_x-cx-a,_y-cy-b)-r)
    C=paa(A,B,np.clip(.5-d/3,0,1));e=np.clip(1-np.abs(d)/(9+10*(1-p)),0,1);C.I=np.maximum(C.I,cv2.resize(e*.95*(1-p**4),(W,H)))
    C.l=Lys(200,200,500);[C.kugle(300-60*k,700+70*k,(40-12*k)*(1-p),al=1.5) for k in range(3)] if p<.9 else None
    return C
def dyk(t,A,B,p):                                                          # ned i lommen: moerket er skabets
    if p<.5: q=ind(p*2,1.9);C=zr(A,1+5*q,0,540,790);C.I*=1-q**3
    else: q=1-ud(p*2-1,2.);C=zr(B,1+.45*q,0,540,900);C.I*=1-.9*q
    return C
def lygter(t,A,B,p):                                                       # billygterne fejer hen over skabet
    x=mix(-500,1700,E3(p));k=x-(_y-1200)*.22;m=np.clip((k-_x)/70,0,1);C=paa(A,B,m);g=np.exp(-((_x-k-90)/190)**2)*math.sin(math.pi*p);C.I=C.I+cv2.resize(g*.95,(W,H));return C
def hjul(t,A,B,p):                                                         # forhjulet snurrer op og bliver uret
    q=E3(p);cx,cy=mix(834,540,q),mix(1122,690,q);R=138+1700*ind(p,2.);zr(B,mix(.30,1,q),-300*(1-q),540,690,cx-540,cy-690);zr(A,1+.5*q,0,834,1122);d=np.hypot(_x-cx,_y-cy);C=paa(A,B,np.clip((R-d)/3+.5,0,1));C.I=np.maximum(C.I,cv2.resize(np.clip(1-np.abs(d-R)/14,0,1)*.8*(1-p**3),(W,H)));return C
def urviser(t,A,B,p):                                                      # en arm fejer rundt som en viser
    a=(np.degrees(np.arctan2(_y-690,_x-540))+90)%360;v=360*E3(p);C=paa(A,B,np.clip((v-a)*2,0,1));C.l=Lys(360,150,430)
    if .02<p<.98:
        with C.k(330,540,690,v-90): C.knogle((0,0),(1.7,.05),.30,.19,.17,.27,1.4,1,22);C.knogle((1.7,.10),(3.2,0),.24,.14,.12,.2,1.4,2,18);haand(C,(3.2,.03),0,(.98,.6),1,3,1.7,1.4,12,peg=1.)
    return C
def laaget(t,A,B,p):                                                       # laaget smaekker i
    q=ud(lin(p,0,.62),1.6);b=26*math.exp(-9*max(0,p-.62))*abs(math.sin((p-.62)*24))*(p>.62);y=mix(-60,1000,q)-b;y2=mix(H+60,1000,q)+b;m=np.maximum(np.clip((y-_y)/2,0,1),np.clip((_y-y2)/2,0,1));I=np.zeros_like(B.I);a=int(round(1000-y));c=int(round(y2-1000))
    if a>=0: I[:max(H-a,0)]=np.where(np.arange(max(H-a,0))[:,None]<y,B.I[a:],0)
    if c>=0: r=B.I[:H-c] if c else B.I;J=np.zeros_like(I);J[c:]=r;I=np.where(np.arange(H)[:,None]>y2,J,I)
    B.I=I.astype(F32);C=paa(A,B,m)
    for yy in (y,y2): C.l=Lys(300,200,600);C.kaede([(-40,yy),(1120,yy)],[9,9],1.1*(1-gl(p,.7,1)),1,26*(1-p)) if p<.97 else None
    return C
def tangenter(t,A,B,p):                                                    # tangenterne falder en for en
    n=9;b=W/n;O=B.I.copy();I=A.I
    for k in range(n):
        q=ud(lin(p,.055*((k*4)%n),.055*((k*4)%n)+.52),2.2);x0,x1=int(k*b),int((k+1)*b);y=int((1-q)*-H)
        if q>0: h=H+y;I[:h,x0:x1]=O[-y:H,x0:x1] if y<0 else O[:,x0:x1];I[max(h-7,0):h,x0:x1]=.85 if q<.99 else I[max(h-7,0):h,x0:x1];I[:h,x0:x0+4]*=.3 if q<.99 else 1.
    A.I=I;A.G=A.G*(1-p)+B.G*p;return A
def vip(t,A,B,p):                                                          # balancen ryger: billedet skrider af
    q=ind(p,1.8);v=30*q;c,s=math.cos(math.radians(v)),math.sin(math.radians(v));M=np.float32([[c,-s,0-c*0+s*H+1500*q*q],[s,c,H-s*0-c*H+500*q*q]]);a=cv2.warpAffine(A.I,M,(W,H));m=cv2.warpAffine(np.ones((H,W),F32),M,(W,H));zr(B,mix(1.14,1,ud(p)),-6*(1-ud(p)),540,960);sk=cv2.blur(m,(91,91));B.I=B.I*(1-.7*np.clip(sk-m,0,1));B.I=B.I*(1-m)+a*m;return B
_br=np.random.default_rng(17);BR=_br.permutation(54)
def brikker(t,A,B,p):                                                      # brikkerne bytter plads og vender
    n,k=6,9;b,h=W//n,H//k+1;I=A.I;O=B.I
    for i in range(n*k):
        q=lin(p,.55*BR[i]/54,.55*BR[i]/54+.42);x,y=(i%n)*b,(i//n)*h;y1=min(y+h,H)
        if q<=0: continue
        w=abs(math.cos(math.pi*q));S_=O if q>.5 else A.I.copy() if False else (O if q>.5 else I);f=S_[y:y1,x:x+b].copy();hq=max(int((y1-y)*w),1);r=cv2.resize(f,(b,hq),interpolation=cv2.INTER_AREA)*(.55+.45*w);I[y:y1,x:x+b]=.02;o=(y1-y-hq)//2;I[y+o:y+o+hq,x:x+b]=r
    A.G=A.G*(1-p)+B.G*p;return A
def krads(t,A,B,p):                                                        # kradses over i vilde streger
    r=np.random.default_rng(6);n=26;P=[(-60,-40)]
    for k in range(n): P.append((1140 if k%2==0 else -60,-20+(k+1)*(H+80)/n+r.uniform(-60,60)))
    P=kurve(P,8);m=int(len(P)*ud(p,1.3));M=np.zeros((H,W),np.uint8);cv2.polylines(M,[np.int32(np.round(P[:max(m,2)]*16))],False,255,216,cv2.LINE_AA,4);C=paa(A,B,np.maximum(M.astype(F32)/255,gl(p,.70,.94)))
    if p<.97: stroeg(C,P[max(m-26,0):max(m,2)],16,.95)
    return C
def ryk(t,A,B,p):                                                          # skriget ryster billedet i stykker
    k=math.sin(math.pi*p);C=A if p<.5 else B;O=C.I.copy();c=(540,800)
    for j in range(1,8): z=1+.055*j*k;C.I=C.I+cv2.warpAffine(O,np.float32([[z,0,(1-z)*c[0]],[0,z,(1-z)*c[1]]]),(W,H),borderMode=cv2.BORDER_REFLECT_101)
    C.I=C.I/8*(1+.35*k);d=((np.hypot(_x-540,_y-800)-1700*p)/120);C.I=C.I+cv2.resize(np.exp(-d*d)*.55*(1-p),(W,H));return C
def brud(t,A,B,p):                                                         # billedet knaekker som hjertet
    Z=np.array([(540,-40),(610,240),(470,470),(620,700),(455,960),(610,1230),(480,1480),(590,1700),(530,1960)],float);q=ind(p,1.6);O=A.I.copy();I=B.I;L=fl(np.vstack([Z,[(-60,1980),(-60,-60)]]))
    for m,sg in ((L,-1),(1-L,1)):
        v=sg*13*q;c,s=math.cos(math.radians(v)),math.sin(math.radians(v));M=np.float32([[c,-s,540-c*540+s*1960+sg*760*q],[s,c,1960-s*540-c*1960+260*q]]);mm=cv2.warpAffine(m,M,(W,H));oo=cv2.warpAffine(O,M,(W,H),borderMode=cv2.BORDER_REFLECT_101);sk=cv2.blur(mm,(71,71));I=I*(1-.75*np.clip(sk*1.3-mm,0,1));I=I*(1-mm)+oo*mm
        K=(np.float32(np.c_[Z,np.ones(9)])@M.T);B.I=I.astype(F32);stroeg(B,K,7,.92);I=B.I
    B.G=B.G*p+A.G*(1-p);return B
def traek(t,A,B,p):                                                        # haanden traekker naeste billede ind
    q=E3(p);b=170*math.sin(math.pi*p);sloer(af(A,[[1,0,q*W],[0,1,0]]),b,1);sloer(af(B,[[1,0,(q-1)*W],[0,1,0]]),b,1);C=paa(A,B,(_x<W*q).astype(F32));C.l=Lys(300,150,500);x=W*q
    if .04<p<.96:
        with C.k(230,x-20,900): C.knogle((3.4,-.3),(.1,0),.2,.12,.12,.2,1.05,1,18);C.knogle((3.4,-.6),(.12,-.12),.15,.085,.085,.14,.95,2,12)
        for j in range(4): C.kaede([(x+20,850+j*32),(x-34,840+j*36),(x-86,852+j*36)],[22,20,14],1.15,j,10)
    return C
def vend(t,A,B,p):                                                         # kameraet vipper op og ser lige ned
    C=A if p<.5 else B;w=abs(1-2*p);w=max(ud(w,1.6),.02);k=.55*(1-w)*(1 if p<.5 else -1);S_=np.float32([[0,0],[W,0],[W,H],[0,H]]);D=np.float32([[k*W*.5,960-960*w],[W-k*W*.5,960-960*w],[W+k*W*.5,960+960*w],[-k*W*.5,960+960*w]]);C.I=cv2.warpPerspective(C.I,cv2.getPerspectiveTransform(S_,D),(W,H),flags=cv2.INTER_LINEAR,borderValue=.012)*(.45+.55*w);C.G=C.G*w;return C
def kistelaag(t,A,B,p):                                                    # laaget glider hen over kisten
    x=mix(-1500,2500,E3(p)*.5+p*.5);C=A if p<.5 else B;lag('klaag',lambda K:(setattr(K,'l',Lys(600,-300,800)),K.form([(700+a*1.0,1150+b) for a,b in kiste(1300,2300,.26)],R=60,al=.72,sd=3,v=90,ao=60),K.form([(700+a,1150+b) for a,b in kiste(1080,2060,.26)],R=26,al=.55,sd=4,v=90,ao=20),K.maane(700,1000,300,fase=.40,glo=0,al=.9)),1400,2300);laeg(C,'klaag',x,960,1.,-10,(700,1150));return C
def synk(t,A,B,p):                                                         # vi synker, og jorden stiger op
    q=E3(p);af(A,[[1,0,0],[0,1,-q*620]]);af(B,[[1,0,0],[0,1,(1-q)*1500]]);y=H-q*(H+240)+30*np.sin(_x*.011)+16*np.sin(_x*.03);C=paa(A,B,np.clip((_y-y)/3,0,1));r=np.random.default_rng(8);y_=lambda x:H-q*(H+240)+30*math.sin(x*.011)+16*math.sin(x*.03)
    for k in range(150): x=r.uniform(0,W);h=r.uniform(22,64);C.linje([(x,y_(x)+8),(x+r.uniform(-14,14),y_(x)-h)],3.4,r.uniform(.4,.9))
    return C
def spiral(t,A,B,p):                                                       # ind gennem ammonitten
    a=np.arctan2(_y-860,_x-540)/(2*math.pi);d=np.hypot(_x-540,_y-860)/1150;f=np.mod(np.log(d*6+.35)*1.15-a-p*1.2,1.);q=E3(p);zr(A,1+.7*q,70*q,540,860);zr(B,1+.35*(1-q),-40*(1-q),540,860);m=np.clip((q*1.7-.35-(.62*d+.38*f)+.02)*18,0,1);C=paa(A,B,m);e=np.clip(1-np.abs(q*1.7-.35-(.62*d+.38*f))*26,0,1);C.I=np.maximum(C.I,cv2.resize(e*.8*math.sin(math.pi*p),(W,H)));return C
def bladre(t,A,B,p):                                                       # siden vendes
    q=E3(p);x=W*(1-q*1.25);m=np.clip((_x-x-(_y-960)*.16)/2,0,1);C=paa(A,B,m);k=cv2.resize(_x-x-(_y-960)*.16,(W,H));C.I*=1-.6*np.exp(-np.clip(k,0,None)/70)*(k>0)*(1-p);b=260*math.sin(math.pi*min(p*1.1,1));z=np.clip(-k/max(b,1),0,1);f=(k<=0)&(k>-b);g=np.maximum(np.sin(z*math.pi),0)**.8;C.I=np.where(f,.12+.80*g*(.9+.2*TAND[np.arange(H)[:,None]&1023,np.arange(W)[None]&1023]),C.I).astype(F32);return C
def blaende(t,A,B,p):                                                      # fotografens blaende
    u=1-abs(2*p-1);C=A if p<.5 else B;R=1250*(1-E3(kl(u*1.08)));v=60*p;C.l=Lys(300,200,700)
    for k in range(8):
        a=math.radians(v+k*45);c,s=math.cos(a),math.sin(a);n=np.array([c,s]);q=np.array([-s,c]);O=np.array([540,900])+n*R;C.form([O-q*900,O+q*1100,O+q*1100+n*1500,O-q*900+n*1500],R=20,al=.42,sd=k,v=math.degrees(a)+90,ao=24)
    return C
def viskes(t,A,B,p):                                                       # viskelaederet gnider billedet vaek
    n=11;P=[(-140,60)]
    for k in range(n): P.append((1160 if k%2==0 else -80,60+(k+1)*(H-60)/n))
    P=np.array(P,float);D=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];s=E3(p)*.35+p*.65;L=s*D[-1];x,y=np.interp(L,D,P[:,0]),np.interp(L,D,P[:,1]);K=[q for q,d in zip(P,D) if d<L]+[(x,y)];M=np.zeros((H,W),np.uint8);cv2.polylines(M,[np.int32(np.round(np.array(K)*16))],False,255,236,cv2.LINE_AA,4);C=paa(A,B,cv2.blur(M,(25,25)).astype(F32)/255);C.l=Lys(330,150,520);sD.viskelaeder(C,x-40,y+30,1.35,-20);return C
_g=np.random.default_rng(21);_pt=np.stack([_g.uniform(0,W,420),_g.uniform(0,H,420)],1).astype(F32);_vor=np.min(np.stack([np.hypot(_x[::2,::2]-a,_y[::2,::2]-b)+(i%7)*9 for i,(a,b) in enumerate(_pt)]),0) if True else None
_vor=cv2.resize(_vor.astype(F32),(hw,hh),interpolation=cv2.INTER_LINEAR)
def sne(t,A,B,p):                                                          # sneen daekker alt, og natten kommer frem
    r=ud(lin(p,0,.55),1.3)*175-8;m=np.clip((r-_vor)/5,0,1);A.I=A.I*(1-cv2.resize(m,(W,H)))+.94*cv2.resize(m,(W,H));q=lin(p,.45,1.);k=np.clip((q*210-10-_vor[::-1,::-1])/6,0,1);return paa(A,B,k)
OV=[('moon','ringer',maanematch,.17,.17),('ringer','hjem',snor,.15,.12),('hjem','lover',blink,.12,.12),('lover','baerer',rift,.03,.22),('baerer','ude',rullende,.19,.14),('ude','flyv',zoomind,.13,.13),('flyv','sol',daggry,.17,.13),('sol','morgen',zoomud,.17,.15),('morgen','haand_',gardinop,.12,.10),('haand_','droem',fald,.03,.24),('droem','lomme',boble,.17,.12),('lomme','skab',dyk,.14,.12),('skab','bil',lygter,.12,.15),('bil','klok',hjul,.16,.14),('klok','taenkt',urviser,.17,.14),('taenkt','sang',laaget,.10,.15),('sang','balance',tangenter,.14,.16),('balance','vaelt',vip,.05,.21),('vaelt','samm',brikker,.10,.20),('samm','bange',krads,.12,.15),('bange','aendret',ryk,.10,.12),('aendret','smut',brud,.02,.26),('smut','dum',traek,.13,.14),('dum','ender',vend,.13,.14),('ender','vide',kistelaag,.18,.16),('vide','fort',synk,.14,.18),('fort','liv',spiral,.18,.12),('liv','fors',bladre,.08,.17),('fors','overdriv',blaende,.13,.13),('overdriv','aar',viskes,.20,.14),('aar','nat',sne,.20,.18)]
def _ved(t): return next((s for s in SK if s['a']<=t<s['b']),SK[-1])
def billedet(t):
    for a,b,f,f0,f1 in OV:
        g=S[b]['a']
        if g-f0<=t<g+f1:
            p=(t-g+f0+.5/FPS)/(f0+f1);A,B=tegn(S[a],t),tegn(S[b],t);n=S[a].get('lys') if p<.5 else S[b].get('lys');return f(t,A,B,kl(p)),int(bool(n))
    s=_ved(t);return tegn(s,t),int(bool(s.get('lys')))
# ---------------------------------------------------------------- note og vandmaerke
@lru_cache(maxsize=2)
def _note():
    f=ImageFont.truetype(FT+'inter-600.ttf',43);s='POV: I skulle bare lige danse én sang til';b=int(f.getlength(s))+76;q=3;K=Image.new('L',(b*q,92*q),0);ImageDraw.Draw(K).rounded_rectangle([0,0,b*q-1,92*q-1],30*q,fill=255);K=K.resize((b,92),Image.LANCZOS);T_=Image.new('L',(b,92),0);ImageDraw.Draw(T_).text((b/2,46),s,font=f,fill=255,anchor='mm');return np.asarray(K),np.asarray(T_)
@lru_cache(maxsize=2)
def _vm():
    f=ImageFont.truetype(FT+'inter-600.ttf',30);s='RAPFRADK';m=9;b=int(sum(f.getlength(c)+m for c in s)-m)+40;T_=Image.new('L',(b,70),0);d=ImageDraw.Draw(T_);x=20
    for c in s: d.text((x,46),c,font=f,fill=255,anchor='ls');x+=f.getlength(c)+m
    a=np.asarray(T_);return a,cv2.GaussianBlur(np.roll(a,1,0),(0,0),3)
def farve(O,v,m,x,y,al): h,b=m.shape;r=O[y:y+h,x:x+b];q=(m.astype(F32)*(al/255))[...,None];r[:]=(r*(1-q)+v*q+.5).astype(np.uint8)
def note_maerke(O,t):
    a,s=_vm();x,y=540-a.shape[1]//2,974-35;farve(O,0,s,x,y,.60);farve(O,255,a,x,y,.44)
    al=1-gl(t,3.95,4.15) if t<20 else gl(t,54.30,54.44)
    if al>0: K,T_=_note();x,y=540-K.shape[1]//2,184-46;farve(O,0,K,x,y,.94*al);farve(O,255,T_,x,y,al)
    return O
