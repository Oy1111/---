"""scenerne 0-15 s"""
from film import *
from toejmaal import MAAL
B=lambda *a:np.float32(a)
NAT=B(.62,.86,.80)
def mm(ind,k,mn=.0): m=cv2.resize(ind,(64,64),interpolation=cv2.INTER_AREA).mean((0,1));return tuple(np.maximum(m*k,mn))
def doer_ind(L,P,ind,q='dor'):
    q=P.hj(q);c=q.mean(0);paa(L,c+(q-c)*(.176/.17),ind,None,'lys');return L
# ---------- faste tryk paa maskinen ----------
@functools.lru_cache(None)
def paneltryk():
    s=5000/1000
    def f(c):
        def t(tx,x,y,h,n='barlow9',just=-1,a=.9,col=(.03,.035,.04)): skriv(c,tx,x*5,y*5,n,h*5/versal(n),maling(col,a),just=just)
        t('VENDER',30.,31.,9.2,'shoulders');t('i MORGEN · 9 kg · 1400 omdr.',30.4,39.5,3.3,'barlow5')
        for tx,vx in(('SKOLE',-128),('JOB',-92),('BOLD',-56),('MORGEN',0),('MUSIK',56),('BALLADE',92),('GADEN',128)):
            a=math.radians(vx);x=319+math.sin(a)*47;y=59-math.cos(a)*46+1.;t(tx,x+(0 if vx==0 else 1.5 if vx>0 else -1.5),y,2.6,'barlow',just=0 if vx==0 else -1 if vx>0 else 1);c.drawCircle((319+math.sin(a)*42.5)*5,(59-math.cos(a)*42.5)*5,3.4,maling((.05,.05,.05)))
        t('START',455,104.5,2.7,'barlow',0);t('DØR',544,104.5,2.7,'barlow',0)
    return flade_tegn(2970,590,f)
def knapmaerke(L,P,v,n='knap',lys=1.):
    def f(c):
        c.translate(150,150);c.rotate(v);p=maling((.10,.10,.105));c.drawRoundRect(skia.Rect(-7,-136,7,-70),7,7,p);c.drawRoundRect(skia.Rect(-4,-132,4,-74),4,4,maling(ACC))
    s,a=flade_tegn(300,300,f);return paa(L,P.hj(n),s*2.2,a,'blaek')
def front(t,R,S,ind,mg,dsp=None,v=-128.,dst=2.8,mn=0.):
    P=Pl('front');L=P.lys(R=R,S=S,M=mm(ind,mg,mn));s,a=paneltryk();paa(L,P.hj('panel'),s,a,'blaek');knapmaerke(L,P,v);doer_ind(L,P,ind)
    if dsp is not None: display(L,P.hj('disp'),dsp,st=dst)
    return L
def port(t,R,S,ind,mg,mn=0.):
    P=Pl('port');L=P.lys(R=R,S=S,M=mm(ind,mg,mn));s,a=paneltryk();paa(L,P.hj('panel'),s,a,'blaek');return doer_ind(L,P,ind)
KOLDT=(.70,.90,1.)
# ---------- 0: natten, tre slag ----------
def s0(t):
    r=.03
    for a,b,v in((.09,.15,1.),(.20,.235,.45),(.325,.40,1.15),(.47,.50,.25),(.56,.62,.85),(.66,.69,.3)):
        if a<=t<b: r=v
    if t>=.795: r=.62+.55*math.exp(-(t-.795)/.10)
    tl=lin(t,.325,.36);ti=max(0,t-.795);i=ti*30*min(1,.35+ti*1.2);L_=max(.05,tl*.9);ind=trommel(t,toej(i),ev=1.25*L_,lys=KOLDT,vand=-.62+.10*min(1,ti),vfarve=(.45,.66,.74),skum=.5,slosh=.02+.05*min(1,ti))
    d=syvseg('23:05') if t>=.325 and not(.40<t<.45) else None;L=front(t,NAT*.46*r,B(.10,.17,.36)*(.55-.25*min(1,ti)),ind,7.,d)
    k=eio(lin(t,1.24,1.62));z=1.02+.05*t+k*3.4;x,y,ro=ryst(t,11);im=kam(L,z,(.5,.615),(.5,.615-.05*k),rot=ro+k*16,dx=x,dy=y);return zblur(im,.55*k,cy=.57),None,.25
# ---------- 1-2: snoren ----------
SN=info('snor1');SC=lambda x,z:None
def stof(n,fn,ps=1500):
    """tegn i troejens eget snit. Enheder: meter, midten foroven = (0,0)"""
    w,l=MAAL[n]
    def f(c): c.scale(ps,ps);c.translate(w/2,0);fn(c,w,l)
    S=skia.Surface(int(w*ps),int(l*ps));c=S.getCanvas();c.clear(0);f(c);a=np.ndarray((int(l*ps),int(w*ps),4),np.uint8);S.readPixels(skia.ImageInfo.Make(int(w*ps),int(l*ps),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType),a,int(w*ps)*4,0,0);return lut(a[:,:,:3])
ROED=(.80,.155,.055);HV=(.93,.92,.88)
@functools.lru_cache(16)
def tx_barn(n,snavs=0):
    def f(c,w,l):
        c.drawPaint(maling(ROED))
        for sg in(-1,1): c.save();c.scale(sg,1);[c.drawRect(skia.Rect(.170+i*.021,-.05,.170+i*.021+.011,.33),maling(HV)) for i in range(2)];c.restore()
        o='DRØMME'[:n];s=passe('DRØMME','league',.235);x=-bred('DRØMME','league',s)/2;fn=fnt('league',s)
        if o: c.drawString(o,x,.118,fn,maling(HV))
        s=.215/versal('league');skriv(c,'10',0,.365,'league',s,maling(HV))
        if snavs:
            r=np.random.default_rng(4)
            for i in range(26): x,y,a=r.normal(0,.10),.12+r.random()*.36,.008+.03*r.random()**2;p=maling((.13,.085,.05),.10+.22*r.random(),blur=a*.5);c.drawOval(skia.Rect(x-a*1.6,y-a,x+a*1.6,y+a),p)
            # daekspor hen over ryggen
            c.save();c.translate(0,.25);c.rotate(-24);p=maling((.06,.05,.045),.72,blur=.0012)
            for i in range(-16,17):
                for q in(-1,0,1): c.save();c.translate(i*.019+(q%2)*.008,q*.021);c.skew(.5*q,0);c.drawRoundRect(skia.Rect(-.0062,-.0088,.0062,.0088),.002,.002,p if (i*7+q*3)%5 else maling((.06,.05,.045),.32,blur=.002));c.restore()
            c.restore()
    return stof('barn',f)
def snorbillede(t,R,S,n,snavs=0,sag=0.):
    P=Pl('snor1');L=P.lys(R=R,S=S);folder(L,'snor1',[1],.95,30);folder(L,'snor1',[2],.55,24);tryk(L,'snor1',1,tx_barn(n,snavs));farv(L,'snor1',4,(.70,.69,.66) if not snavs else (.45,.41,.35));farv(L,'snor1',2,(.016,.020,.034));farv(L,'snor1',3,(.012,.015,.026))
    if sag:                                                       # snoren giver efter: alt over og under det tunge toej foelger med ned
        h,w=L.shape[:2];xc=SN['sc'][1][0]/SN['_px'][0]*w;X=np.arange(w,dtype=np.float32);dy=sag*h/1920*(.30+.70*np.exp(-((X-xc)/(.20*w))**2))*(X>xc-.46*w)*np.clip((X-(xc-.46*w))/(.16*w),0,1);Y=np.arange(h,dtype=np.float32)[:,None]-dy[None,:].astype(np.float32);L=cv2.remap(L,np.repeat(X[None,:],h,0),Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return L
def pskaerm(n,x,y): P=info(n);return None
def s1(t):
    """1.5-4.9: barnets troeje -> tung troeje -> tilbage"""
    pw=SN['_px'][0];a,b=[(q[0]/pw,q[1]/1920) for q in SN['sc']];n=0 if t<2.68 else min(6,1+int((t-2.68)/.032));k1=eio(lin(t,3.08,3.30));k2=eio(lin(t,3.98,4.22));k=k1-k2;px=a[0]+(b[0]-a[0])*k;f=lambda q:eio(lin(q,3.08,3.30))-eio(lin(q,3.98,4.22));v=(f(t+.012)-f(t-.012))*(b[0]-a[0])*pw*1.15*.55
    sg=0.
    if t>3.54: d=t-3.54;sg=30*(1-math.exp(-d*8)*math.cos(d*24))*(1-eio(lin(t,3.95,4.15)))
    L=snorbillede(t,NAT*(.50+.10*slag(t)),B(.10,.17,.36)*.7,n,sag=sg)
    z=1.10+.10*eo(lin(t,2.40,2.85))-.02*k1+.05*lin(t,3.3,4.);x,y,ro=ryst(t,9);wo=1.4*math.sin(t*1.7);im=kam(L,z+.6*(1-eo(lin(t,1.50,1.80))),(px,.40),(.5,.545+.05*k2),rot=wo*.35+ro,dx=x,dy=y);im=kblur(im,v,0)
    im=zblur(im,.35*(1-eo(lin(t,1.5,1.78))),cy=.5)
    if t>4.66:
        q=ei(lin(t,4.66,4.92),2);im=kam(im,1,(.5,.5),(.5,.5-.55*q));im=kblur(im,0,430*q)
    G=Lag();T=3.10
    if t<2.14: Blok(G,t,[([('HELT',1.50),('UNG',1.80)],250,CREME)],y0=190,til=2.08)
    elif t<T+.1: Blok(G,t,[([('JAGTER',2.18),('STORE',2.44)],190,CREME)],y0=190,til=T)
    if 3.16<t<4.02: Blok(G,t,[([('SKULDER',3.26)],150,CREME),([('TUNG',3.54,ACC)],370,CREME)],y0=170+12*(1-math.exp(-max(0,t-3.54)*9)),til=3.86,ud=.06,roere=9)
    if t>3.92: Blok(G,t,[([('SIDEN',4.00)],150,CREME),([('BARNDOM',4.24,ACC)],300,CREME)],y0=170,til=4.74,roere=4)
    return im,G,.30
# ---------- 3: programvaelgeren ----------
VAL=[('SKOLE',-125),('JOB',-90),('BOLD',-54),('I MORGEN',0),('MUSIK',54),('BALLADE',90),('GADEN',125)]
def drejpanel(akt,lysst=1.,mrk=None,ring=()):
    ps=4000;cx,cy=520,1168
    def f(c):
        for tx,v in VAL:
            a=math.radians(v);r=274 if v else 262;x=cx+math.sin(a)*r;y=cy-math.cos(a)*r;h=46 if tx!='I MORGEN' else 50;s=h/versal('barlow9');j=0 if v==0 else -1 if v>0 else 1;s=min(s,s*205/max(1,bred(tx,'barlow9',s)) if v else s);skriv(c,tx,x,y+h/2 if v else y+6,'barlow9',s,maling((.035,.038,.04)),just=j)
        for i in range(60):
            a=math.radians(-150+i*300/59);r0,r1=(232,244) if i%5 else (228,250);c.drawLine(cx+math.sin(a)*r0,cy-math.cos(a)*r0,cx+math.sin(a)*r1,cy-math.cos(a)*r1,maling((.05,.05,.05),.55,Style=skia.Paint.kStroke_Style,StrokeWidth=2.4))
        skriv(c,'START',272,592,'barlow9',30,maling((.05,.05,.05)));skriv(c,'TID',520,592,'barlow9',30,maling((.05,.05,.05)));skriv(c,'LÅS',768,592,'barlow9',30,maling((.05,.05,.05)))
    @functools.lru_cache(None)
    def _(): return flade_tegn(1040,1920,f)
    return _
_DP=drejpanel(None)
def drejbillede(t,R,S,v,akt,disp,dst=2.6,D=1.,blaek=None,ringe_=()):
    P=Pl('drej');L=P.lys(R=R,S=S,D=tuple(lina(ACC)*D*2.2));s,a=_DP();paa(L,P.hj('panel'),s,a,'blaek')
    if blaek is not None: paa(L,P.hj('panel'),blaek[0],blaek[1],'blaek')
    def g(c):
        cx,cy=520,1168
        for tx,q in VAL: a=math.radians(q);x,y=cx+math.sin(a)*212,cy-math.cos(a)*212;on=tx==akt;c.drawCircle(x,y,8.5,maling((1,.36,.12) if on else (.10,.03,.02)));on and c.drawCircle(x,y,17,maling((1,.36,.12),.55,blur=9))
        for r,al,b in ringe_: c.drawCircle(cx,cy,r,maling((1,.40,.13),al,blur=b,Style=skia.Paint.kStroke_Style,StrokeWidth=11))
    s,a=flade_tegn(1040,1920,g);paa(L,P.hj('panel'),s*(a[...,None])*5.,None,'lys')
    def k(c): c.translate(180,180);c.rotate(v);c.drawRoundRect(skia.Rect(-9,-158,9,-84),9,9,maling((.09,.09,.095)));c.drawRoundRect(skia.Rect(-5,-153,5,-89),5,5,maling(ACC))
    s,a=flade_tegn(360,360,k);paa(L,P.hj('knap'),s*2.4,a,'blaek')
    if disp is not None: display(L,P.hj('disp'),disp,st=dst)
    return L
def trinvis(t,P,ned=.055):
    """hop mellem vinkler med lille fjeder"""
    v=P[0][1]
    for (q,b) in P[1:]:
        if t>=q: d=t-q;v0=v;v=b+(v0-b)*math.exp(-d/ned)*math.cos(d*34)
    return v
TS=[(4.92,-125),(5.10,-90),(5.26,-54),(5.48,54),(5.89,125),(6.01,-90),(6.13,-125),(6.39,-54)]
def s3(t):
    P=[(0,54)]+TS+[(6.93,90),(7.02,54),(7.05,90),(7.24,125),(7.31,90)];v=trinvis(t,P);akt=None
    for q,b in P[1:]:
        if t>=q: akt=[x for x,y in VAL if y==b][0]
    d=prikker(akt+'?' if t<6.93 else akt,72,20,st=22) if akt else prikker('?',72,20,st=22);hv=t>=6.93;L=drejbillede(t,NAT*(.50 if not hv else .34+.1*slag(t)),B(.12,.18,.34)*.7,v,akt,d,dst=2.4+1.8*slag(t))
    k=eio(lin(t,6.84,7.04));k3=eio(lin(t,7.60,7.80));x,y,ro=ryst(t,8);zz=1.035+.03*lin(t,4.9,6.8)+k*.86+k3*1.3+.05*lin(t,7.,7.7);p=(.5+.225*k*(1-k3),.60+.06*k);im=kam(L,zz,p,(.5,.665-.115*k),rot=ro+uro(t,.25)[0]-3*k+k3*95,dx=x,dy=y)
    if t<5.14: q=1-eo(lin(t,4.90,5.14));im=kblur(kam(im,1,(.5,.5),(.5,.5+.5*q)),0,240*q)
    if k3>0: im=rotblur(im,40*k3,cy=H*.62,n=9)
    G=Lag()
    if t<5.86: Blok(G,t,[([('HVOR',4.92),('VI',5.10),('IKKE',5.26)],140,CREME),([('VIDSTE',5.48,ACC)],265,CREME)],y0=165,til=5.80,roere=5)
    elif t<6.92: Blok(G,t,[([('HVAD',5.89),('VI',6.01),('SKULLE',6.13)],140,CREME),([('LAVE',6.39,ACC)],265,CREME)],y0=165,til=6.84,roere=5)
    else: Blok(G,t,[([('ENDTE',6.93),('FOR',7.05)],150,CREME),([('TIT',7.31,ACC)],380,CREME)],y0=165,til=7.66,roere=10)
    return im,G,.30
# ---------- 4: ballade = roed sok i hvidvasken ----------
def s4b(t):
    r=lin(t,7.95,8.6);ind=trommel(t,toej(20+(t-7.7)*30),ev=1.35,tint=(1,1-.42*r,1-.50*r),lys=(1.,.93,.90),vand=-.34+.06*math.sin(t*9),vfarve=(.80,.10+.45*(1-r),.05+.50*(1-r)),vtaet=.35+.65*r,skum=.8,slosh=.12,drb=.55,skumfarve=(1,1-.35*r,1-.40*r));L=port(t,NAT*.10,B(0,0,0),ind,9.)
    x,y,ro=ryst(t,16);k=1-eo(lin(t,7.72,7.98));im=kam(L,1.03+.10*lin(t,8.0,8.7)+.4*k,(.5,.56),(.5,.60),rot=-70*k+ro*1.4+uro(t,.8,3)[0],dx=x+uro(t,5,5)[0],dy=y+uro(t,5,6)[1]);im=rotblur(im,34*k,cy=H*.6,n=9);G=Lag()
    Blok(G,t,[([('UDE',7.78),('I',7.90)],150,CREME),([('BALLADE',8.04,ACC)],340,CREME)],y0=165,roere=14);return im,G,.30
def s4c(t):
    """maskinen gaar amok, blaa blink gennem kaeldervinduet"""
    d=t-8.70;f=(d%.4615)/.4615;on=1. if f<.13 or .22<f<.36 else .20;on2=1. if .50<f<.63 or .72<f<.86 else .20;fu=lin(t,9.6,10.12);dun=slag(t,.12,[8.70,9.23,9.49,9.78]);ind=trommel(t,toej(50+d*30),ev=1.35,tint=(1,.56,.48),lys=(1.,.90,.86),vand=-.25+1.5*eio(fu),vfarve=(.80,.085,.035),vtaet=1.,skum=.9+.8*lin(t,8.7,9.6),slosh=.15,skumfarve=(1,.62,.56),drb=.5)
    a=8.70<=t and int(t*10)%2==0;dsp=prikker('FEJL 112',72,20,st=22) if a else prikker(' ',72,20,st=22);L=front(t,NAT*.02+B(.02,.09,.75)*on2,B(.05,.22,2.6)*on,ind,2.4+3.*fu,dsp,v=92,dst=4.);am=1+2.2*dun;x,y=uro(t,7*am,7.3);z,w=uro(t,1.,8.8);im=kam(L,1.05+.05*dun+.55*ei(lin(t,9.78,10.36),2),(.5,.62),(.5,.62),rot=z*.8*am,dx=x,dy=y*1.3)
    if t>10.05: im=im*(1-.96*lin(t,10.12,10.34))
    return im,None,.35
