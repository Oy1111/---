"""scenerne 31,6-55,2 s: morgen, ny stil, holdet, outro"""
from scener2 import *
from kerne import _mix
from film import _LUTS
from scener2 import _rund
SOL=B(1.72,.98,.52);MR=B(.075,.082,.085)
def hvidt(im,k,f=(1.9,1.55,1.15)):
    return im*(1-k)+k*A3(*f) if k>0 else im
# ---------- 16 + 22: doerene ----------
@functools.lru_cache(None)
def _rmaske():
    """rumlyset er kun gengivet med lukket doer: sluk det i doeraabningen og paa gulvet foran, naar holdet gaar der"""
    m=np.zeros((1440,810),np.float32);cv2.rectangle(m,(92,395),(718,1440),1.,-1);return (1-cv2.GaussianBlur(m,(0,0),7))[...,None]
@functools.lru_cache(60)
def _mellem(s,a,b):
    """billedet midt imellem a og b, flyttet med bevaegelsesfeltet i stedet for blandet (ingen dobbelte kanter)"""
    A,B_=[(_LUTS[_ds('doer%s%03d_S'%(s,q))]).astype(np.float32) for q in(a,b)];g=[(np.clip(x.mean(2)/(x.mean(2)+.35),0,1)*255).astype(np.uint8) for x in(A,B_)];d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(1);F=d.calc(g[0],g[1],None);G_=d.calc(g[1],g[0],None);h,w=g[0].shape;Y,X=np.mgrid[0:h,0:w].astype(np.float32);U=cv2.remap(A,X-F[...,0]*.5,Y-F[...,1]*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);V_=cv2.remap(B_,X-G_[...,0]*.5,Y-G_[...,1]*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return ((U+V_)*.5).astype(np.float32)
def dbil(s,i,R,S,mx=11):
    """doer-billede i raekke s. A: naermeste billede. B: hver anden er et mellembillede"""
    i=max(0.,min(mx,i));L=np.zeros((1440,810,3),np.float32);_mix(_ds('doerA000_R'),np.float32(R),L)
    if s=='A': _mix(_ds('doerA%03d_S'%int(round(i))),np.float32(S),L)
    else:
        L*=_rmaske();h=int(round(i*2));a=h//2
        if h%2 and a<mx: L+=_mellem(s,a,a+1)*np.float32(S)
        else: _mix(_ds('doer%s%03d_S'%(s,a)),np.float32(S),L)
    return cv2.resize(L,(W,H),interpolation=cv2.INTER_CUBIC).clip(0)
@functools.lru_cache(40)
def _ds(n):
    f=f'{K}seq/{n}.exr'
    if not os.path.exists(f): f=f'{K}seq/doerA000_{n[-1]}.exr'
    x=np.ascontiguousarray(pak(f,'d_'+os.path.basename(f)[:-4]));return x if x.shape[0]==1440 else cv2.resize(x,(810,1440))
def bladquad(sg,r0,r1,z0,z1,an):
    a=math.radians(an);o=[]
    for r,z in((r0,z1),(r1,z1),(r1,z0),(r0,z0)): x=sg*.86-sg*r*math.cos(a);y=.02-.026+r*math.sin(a);d=y+4.7;o.append((540+2317*x/d,960-2317*(z-1.32-.0085*d)/d))
    return o if sg<0 else [o[1],o[0],o[3],o[2]]
def s16(t):
    i=float(round(max(0,(t-32.95)*27.)));k=min(1,i/9);k=1-(1-k)**2.2;an=104*k;p=slag(t);L=dbil('A',i,MR*1.5+B(.02,.03,.03)*p,SOL*(.62+.9*k))
    for w,sg,q in(('KOM',-1,32.58),('IND',1,32.84)):
        if t>=q:
            u=back(lin(t,q,q+.13),2.);s,a=flade_tegn(700,420,lambda c:(c.translate(350,210),c.scale(1.4-.4*u,1.4-.4*u),skriv(c,w,0,versal('anton')*passe(w,'anton',660,400)/2,'anton',passe(w,'anton',660,400),maling(CREME))));A_=an*(1 if sg<0 else .94)
            if A_<82: q_=bladquad(sg,.09,.77,.32,.75,A_);paa(L,q_,(s*2.5).astype(np.float32),a,'over')
    k0=1-eo(lin(t,31.60,31.80));k2=ei(lin(t,33.10,33.60),1.9);x,y,ro=ryst(t,10);z=1.06+.06*lin(t,31.6,32.9)+2.4*k2;im=kam(L,z,(.5,.555),(.5+.9*k0,.555),rot=ro,dx=x,dy=y);im=kblur(im,300*k0,0) if k0>.02 else im;im=zblur(im,.45*k2,cy=.55);im=hvidt(im,eio(lin(t,33.26,33.56)));G=Lag();Blok(G,t,[([('SÅ',31.80),('DET',31.91),('KLART',32.05),('MAN',32.33)],170,CREME)],y0=205,til=33.02);return im,G,.25
# ---------- 17: en ny stil ----------
def tx_ny(nr):
    A_,C_,S_=ACC,CREME,(.075,.080,.10)
    def f(c,w,l):
        def ord_(tx,y,mb,f_,fo='anton',mh=.22): s=passe(tx,fo,mb,mh);skriv(c,tx,0,y+versal(fo)*s/2,fo,s,maling(f_))
        if nr==0: c.drawPaint(maling((.42,.42,.41)));r=np.random.default_rng(2);[c.drawOval(skia.Rect.MakeXYWH(r.normal(0,.16),r.uniform(.08,.62),.03+.07*r.random(),.02+.05*r.random()),maling((.26,.23,.19),.30,blur=.008)) for _ in range(18)]
        elif nr==1: c.drawPaint(maling((.95,.94,.91)));ord_('EN',.27,.30,S_)
        elif nr==2:
            c.drawPaint(maling(S_));[c.drawRect(skia.Rect(-w,.02+i*.052,w,.02+i*.052+.022),maling(C_)) for i in range(14)];c.drawRect(skia.Rect(-.17,.15,.17,.42),maling(S_));ord_('NY',.285,.30,A_)
        elif nr==3: c.drawPaint(maling(A_));ord_('STIL',.27,.345,C_);[c.drawRect(skia.Rect(sg*.232-.010,-.1,sg*.232+.010,.8),maling(C_)) for sg in(-1,1)]
        elif nr==4:
            c.drawPaint(maling(C_))
            for i in range(-14,15):
                for j in range(20):
                    if (i+j)%2: c.drawRect(skia.Rect.MakeXYWH(i*.042,j*.042,.042,.042),maling(A_))
        elif nr==5: c.drawPaint(maling((.10,.22,.42)));[c.drawCircle(0,.30,.05+i*.045,maling(C_ if i%2 else A_,Style=skia.Paint.kStroke_Style,StrokeWidth=.022)) for i in range(4)]
        elif nr==6:
            c.drawPaint(maling(A_));q=skia.Path();q.addCircle(0,.27,.125);c.save();c.clipPath(q,True);j=_jskia();c.drawImageRect(j,skia.Rect(-.13,.14,.13,.40));c.restore();s=passe('VENDER I MORGEN','anton',.30);skriv(c,'VENDER I MORGEN',0,.45,'anton',s,maling(C_))
    return f
@functools.lru_cache(None)
def _jskia(): o,a=jord(700,.97,14,40,sol=(-.4,.4,.8),st=1.9);im=(agx(o,.2)*255).astype(np.uint8);return skbil(np.dstack([im,(a*255).astype(np.uint8)]))
@functools.lru_cache(16)
def tnyt(nr): return stof('ny',tx_ny(nr),1700)
KRF={0:(.36,.36,.35),1:(.90,.89,.86),2:(.03,.032,.04),3:lina(CREME),4:lina(ACC),5:lina(CREME),6:lina(CREME)}
SKIFT=[(33.0,0),(33.66,1),(33.86,2),(34.22,3),(34.81,4),(35.05,5),(35.17,6)]
def s17(t):
    nr=[n for q,n in SKIFT if t>=q][-1];q=[a for a,n in SKIFT if t>=a][-1];P=Pl('nystil');L=P.lys(R=MR*1.4,S=SOL*(.92+.35*math.exp(-(t-q)/.08)));folder(L,'nystil',[1],.75,30);tryk(L,'nystil',1,tnyt(nr));farv(L,'nystil',2,KRF[nr]);farv(L,'nystil',3,np.float32(KRF[nr])*.9)
    d=t-q;sv=5*math.exp(-d/.20)*math.sin(d*22)*(1 if nr%2 else -1);x,y,ro=ryst(t,8);z=1.22+.10*math.exp(-d/.12)+.05*lin(t,33.6,35.4);im=kam(L,z,(.5,.46),(.5,.52),rot=sv*.55+ro,dx=x,dy=y);im=hvidt(im,1-eo(lin(t,33.58,33.80)));k2=ei(lin(t,35.24,35.42),2);im=kblur(kam(im,1,(.5,.5),(.5,.5-.8*k2)),0,560*k2) if k2 else im
    return im,None,.22
# ---------- 18: doertelefonen ----------
SKILT=[('SÅ DET',35.48),('KLART',35.73),('MAN',35.99),('KOM',36.24),('IND',36.52)]
def s18(t):
    P=Pl('dortlf');L=P.lys(R=MR*1.6,S=SOL*.95)
    for i,(w,q) in enumerate(SKILT):
        on=t>=q;p=math.exp(-(t-q)/.10) if on else 0;tx=w if w!='SÅ DET' or t>=35.59 else 'SÅ'
        s,a=flade_tegn(1080,276,lambda c: skriv(c,tx,540,138+versal('anton')*92,'anton',184,maling((.06,.05,.05) if on else (.45,.43,.40),1 if on else .0)));lysf=np.zeros((276,1080,3),np.float32)
        if on: paa(L,P.hj(f'n{i}'),np.ones((8,8,3),np.float32)*B(1.,.44,.12)*(1.9+1.9*p),None,'over',.86);paa(L,P.hj(f'n{i}'),(s*.01).astype(np.float32),a,'over',.995);qk=P.hj(f'k{i}');c=qk.mean(0);R_=np.linalg.norm(qk[1]-qk[0])*.78;s2,a2=flade_tegn(200,200,lambda c:c.drawCircle(100,100,74,maling((1,1,1),1,Style=skia.Paint.kStroke_Style,StrokeWidth=13)));paa(L,[c+(-R_,-R_),c+(R_,-R_),c+(R_,R_),c+(-R_,R_)],(s2*B(1.,.36,.10)*(2.2+4*p)).astype(np.float32),a2,'lys')
    k=1-eo(lin(t,35.40,35.60));x,y,ro=ryst(t,8);py=.49+.11*eio(lin(t,35.6,36.6));z=1.30+.16*lin(t,35.5,36.7)+.07*slag(t,.10);im=kam(L,z,(.50,py),(.5,.50+.85*k),rot=-3+3*lin(t,35.4,36.7)+ro,dx=x,dy=y);im=kblur(im,0,260*k) if k>.02 else im;k2=ei(lin(t,36.76,36.92),2)
    if k2: im=zblur(kam(im,1+1.5*k2,(.5,.66),(.5,.66)),.6*k2,cy=.66);im=hvidt(im,k2*.5,(1.6,.6,.2))
    return im,None,.25
# ---------- 19: holdet, det stabilt ----------
HB='HOLDET'
@functools.lru_cache(8)
def tx_hold(i):
    def f(c,w,l):
        c.drawPaint(maling(ACC));s=passe('H','anton',9,.36);skriv(c,HB[i],0,.30+versal('anton')*s/2,'anton',s,maling(CREME));[c.drawRect(skia.Rect(sg*.222-.012,-.1,sg*.222+.012,.8),maling(CREME)) for sg in(-1,1)]
    return stof('h0',f,1500)
@functools.lru_cache(2)
def _holdmasker(kun=0):
    """omraadet for hver troeje, med (kun=0) eller uden skyggen paa vaeggen"""
    d=uvd('hold');h,w=d['m'].shape;o=[];kz=[]
    for i in range(6): ys,xs=np.where((d['nr']==i+1)&(d['m']>.5));kz.append((xs.min(),xs.max(),ys.min(),ys.max()))
    pm=(kz[1][0]+kz[1][1]-kz[0][0]-kz[0][1])/2/.50                  # px pr. meter
    for x0,x1,y0,y1 in kz:
        m=np.zeros((h,w),np.float32);cv2.rectangle(m,(int(x0-12),int(y0-12)),(int(x1+12),int(y1+14)),1.,-1)
        if not kun:
            c=lambda x:w/2+(x-w/2)*.875+.41*.875*pm;e=lambda y:h*.52+(y-h*.52)*.875+.33*.875*pm;q=.05*pm;cv2.rectangle(m,(int(c(x0)-q),int(e(y0)-q)),(int(c(x1)+q),int(e(y1)+q*1.6)),1.,-1)
        o.append(cv2.GaussianBlur(m,(0,0),4))
    return o
def s19a(t):
    P=Pl('hold');L=P.lys(R=MR*1.6,S=SOL*.95);folder(L,'hold',[1,2,3,4,5,6],.8,16);T0=[37.14+.05*i for i in range(6)]
    for i in range(6): tryk(L,'hold',i+1,tx_hold(i))
    farv(L,'hold',7,lina(CREME))
    if t<T0[5]+.10:                                               # troejerne kommer op een ad gangen, hver med sin egen skygge
        L0=Pl('hold0').lys(R=MR*1.6,S=SOL*.95);O=L0
        for i in range(6):
            a=lin(t,T0[i]-.01,T0[i]+.045)
            if a<=0: continue
            m=_holdmasker()[i].copy()
            for j_ in range(i+1,6):
                aj=lin(t,T0[j_]-.01,T0[j_]+.045);m*=1-_holdmasker(1)[j_]*(1-aj)
            m=m[...,None]*a;O=O*(1-m)+L*m
        v=lin(t,T0[5]+.03,T0[5]+.10);L=O*(1-v)+L*v
    x,y,ro=ryst(t,9);k=1-eo(lin(t,36.88,37.10));u=max([math.exp(-(t-q)/.07) for q in T0 if t>=q] or [0]);z=1.06+.05*lin(t,36.9,37.6)+.35*k+.015*u;im=kam(L,z,(.5,.52),(.5,.555),rot=ro+2*math.sin(t*5)*.4-9*k,dx=x,dy=y);im=zblur(im,.3*k);k2=ei(lin(t,37.42,37.56),2);im=kblur(kam(im,1,(.5,.5),(.5+.9*k2,.5)),300*k2,0) if k2 else im;G=Lag();Blok(G,t,[([('MED',36.96)],190,CREME)],y0=165,til=37.46);return im,G,.22
def s19b(t):
    P=Pl('vater');d=t-37.72;v=math.exp(-max(0,d)/.17)*math.cos(max(0,d)*17) if d>0 else 1.;L=P.lys(R=MR*1.6,M=B(.5,.3,.15)*.25,S=SOL*.95);bx=.5+.27*v*(1 if d<0 else .8)
    def f(c):
        c.drawPaint(maling((.55,.78,.10),.35));c.drawOval(skia.Rect(1080*bx-150,30,1080*bx+150,360),maling((.96,1.,.70),.85));c.drawOval(skia.Rect(1080*bx-118,58,1080*bx+60,170),maling((1,1,1),.75,blur=14));[c.drawRect(skia.Rect(540+sg*178-7,0,540+sg*178+7,400),maling((.05,.05,.04))) for sg in(-1,1)]
    s,a=flade_tegn(1080,400,f);paa(L,P.hj('lib'),s*1.0,a,'over')
    s,a=flade_tegn(3720,268,lambda c:[(skriv(c,'STABILT',620+i*2480,134+versal('anton')*88,'anton',176,maling((.05,.045,.03)))) for i in(0,1)]) if d>0 else (None,None)
    if s is not None: paa(L,P.hj('vater'),s,a,'blaek')
    x,y,ro=ryst(t,9);k=1-eo(lin(t,37.50,37.68));z=1.55+.05*lin(t,37.6,39.1)+.06*slag(t,.12);im=kam(L,z,(.5,.633),(.5,.60),rot=-9*v+ro+uro(t,.25)[0],dx=x-900*k,dy=y);im=kblur(im,300*k,0) if k>.02 else im;k2=eio(lin(t,38.90,39.14));im=kam(im,1+.9*k2,(.5,.60),(.5,.60),rot=0) if k2 else im;im=im*(1-k2);G=Lag();Blok(G,t,[([('DET',37.58)],170,CREME),([('STABILT',37.72,ACC)],300,CREME)],y0=165,til=38.98,roere=7);return im,G,.22
# ---------- 20: gruppechatten ----------
def chat(t):
    M=[(39.17,0,[('Så',39.17),('det',39.29),('klart',39.43)]),(39.69,1,[('man',39.69),('kom',39.94)]),(40.22,0,[('ind',40.22)])]
    def f(c):
        c.drawPaint(maling((.965,.96,.95)));c.drawRect(skia.Rect(0,0,TW,300),maling((.90,.895,.88)));skriv(c,'06:12',120,92,'barlow9',46,maling(BLK));rr(c,TW/2-130,34,260,74,37,maling((0,0,0)));c.drawCircle(150,212,58,maling(ACC));skriv(c,'H',150,240,'anton',74,maling(CREME));skriv(c,'HOLDET',236,205,'barlow9',62,maling(BLK),just=-1);skriv(c,'Dangho, Doller + 4 online',236,258,'barlow',40,maling((.36,.55,.30)),just=-1);y=380.
        for q,s_,O in M:
            if t<q: 
                if t>q-.34 and q>39.2: w=170;x=60 if s_==0 else TW-60-w;rr(c,x,y,w,104,50,maling((.86,.855,.84) if s_==0 else ACC,.9));[c.drawCircle(x+46+i*39,y+52+6*math.sin(t*16+i),12,maling((.45,.45,.44) if s_==0 else CREME)) for i in range(3)]
                break
            st=150 if q<40.2 else 330;tx=' '.join(w for w,a in O if t>=a);fl=' '.join(w for w,a in O);w=bred(fl,'barlow9',st)+110;h=st*1.16+30;x=60 if s_==0 else TW-60-w;k=back(lin(t,q,q+.14),1.8);c.save();c.translate(x if s_==0 else x+w,y+h);c.scale(k,k);c.translate(-(x if s_==0 else x+w),-(y+h));rr(c,x,y,w,h,64,maling((.86,.855,.84) if s_==0 else ACC));skriv(c,tx,x+55,y+h/2+versal('barlow9')*st/2,'barlow9',st,maling(BLK if s_==0 else CREME),just=-1);c.restore();y+=h+34
        rr(c,50,TH-190,TW-240,104,52,maling((.89,.885,.87)));skriv(c,'Skriv en besked',100,TH-122,'barlow',44,maling((.5,.5,.49)),just=-1);c.drawCircle(TW-110,TH-138,54,maling(ACC));q=skia.Path();q.moveTo(TW-134,TH-116);q.lineTo(TW-84,TH-138);q.lineTo(TW-134,TH-160);q.lineTo(TW-126,TH-138);q.close();c.drawPath(q,maling(CREME))
    return flade_tegn(TW,TH,f)
def s20(t):
    P=Pl('telefon');L=P.lys(R=MR*1.3,M=B(.02,.02,.02),D=B(.9,.9,.85)*.10,S=SOL*.95);s,_a=chat(t);paa(L,P.hj('skaerm'),(s*1.45).astype(np.float32),_rund(),'over');H_=[39.17,39.69,40.22];vib=sum(math.exp(-(t-b)/.09)*math.sin((t-b)*150) for b in H_ if t>=b);q=P.hj('skaerm').mean(0);c=(q[0]/P.w,q[1]/P.h);k=1-eo(lin(t,39.10,39.36));x,y,ro=ryst(t,6);z=1.50+.10*lin(t,39.1,40.9)+.14*eo(lin(t,40.22,40.36))-.5*k;im=kam(L,z,c,(.5,.545),rot=9-3*lin(t,39.1,40.9)+ro+vib*.3+16*k,dx=x+vib*8,dy=y);im=im*(1-k*.9)
    k2=ei(lin(t,40.78,40.96),2);im=kblur(kam(im,1,(.5,.5),(.5,.5+.9*k2)),0,560*k2) if k2 else im;return im,None,.20
# ---------- 21: aesken ----------
def aesketex(t):
    n=sum(t>=q for q in(41.04,41.24,41.58))
    def f(c):
        w,h=1100,1490;c.drawPaint(maling((.93,.92,.89)))
        if n>=2: c.drawPaint(maling(ACC));q=skia.Path();[(q.moveTo(w/2,560),q.lineTo(w/2+1500*math.cos(math.radians(a)),560+1500*math.sin(math.radians(a))),q.lineTo(w/2+1500*math.cos(math.radians(a+9)),560+1500*math.sin(math.radians(a+9))),q.close()) for a in range(0,360,18)];c.drawPath(q,maling((1.,.50,.20)))
        if n>=1: k=back(lin(t,41.04,41.17),2.);c.save();c.translate(w/2,210);c.scale(k,k);skriv(c,'EN',0,versal('anton')*110,'anton',220,maling(SORT if n<2 else CREME));c.restore()
        if n>=2: k=back(lin(t,41.24,41.37),2.);c.save();c.translate(w/2,560);c.scale(k,k);skriv(c,'NY',8,versal('anton')*270+10,'anton',540,maling((.45,.10,.02)));skriv(c,'NY',0,versal('anton')*270,'anton',540,maling(CREME));c.restore()
        if n>=3: k=back(lin(t,41.58,41.71),2.);c.save();c.translate(w/2,985);c.scale(k,k);skriv(c,'STIL',8,versal('anton')*225+10,'anton',450,maling((.45,.10,.02)));skriv(c,'STIL',0,versal('anton')*225,'anton',450,maling(CREME));c.restore();c.drawRect(skia.Rect(0,1225,w,h),maling(SORT));skriv(c,'VASKER DIT GAMLE LIV AF',w/2,1345,'barlow9',86,maling(CREME));skriv(c,'60 VASKE · 4,2 KG',w/2,1432,'barlow',58,maling(ACC))
    def g(c):
        c.drawPaint(maling((.93,.92,.89) if n<2 else (.93,.29,.07)))
        if n>=3: c.save();c.translate(216,745);c.rotate(-90);skriv(c,'NY STIL',0,90,'anton',250,maling(CREME));c.restore();c.drawRect(skia.Rect(0,1225,433,1490),maling(SORT))
    A_=flade_tegn(1100,1490,f);B_=flade_tegn(433,1490,g);C_=flade_tegn(1100,433,lambda c:c.drawPaint(maling((.93,.92,.89) if n<2 else (1.,.36,.12))));return A_,B_,C_
def pulver(im,k,t,cx=540,cy=900):
    """hvid pulversky: vokser, driver og lukker billedet"""
    if k<=0: return im
    s=cv2.resize(stoej(512,41,5,4),(1080,1080),interpolation=cv2.INTER_CUBIC);s=s[(np.arange(H)+int(t*260))%1080][:,(np.arange(W)-int(t*90))%1080];s=cv2.GaussianBlur(s,(0,0),5.);Y,X=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot(X-cx,(Y-cy)*.85);a=np.clip((k*2100-r)/820.+(s-.5)*1.9*(1-.45*k),0,1);a=a*a*(3-2*a)*min(1,k*2.6);lysf=(.95+.75*(s-.45))*1.15;return im*(1-a)[...,None]+(a*lysf)[...,None]*B(1.55,1.28,.98)
def s21(t):
    P=Pl('boks');L=P.lys(R=MR*1.6,S=SOL*.95);A_,B_,C_=aesketex(t);paa(L,P.hj('for'),A_[0],None,'blaek');paa(L,P.hj('side'),B_[0],None,'blaek');paa(L,P.hj('top'),C_[0],None,'blaek');k=1-eo(lin(t,40.92,41.10));x,y,ro=ryst(t,13);u=max([math.exp(-(t-q)/.11) for q in(41.04,41.24,41.58) if t>=q] or [0]);z=1.34+.05*lin(t,41.,42.6)+.07*u;im=kam(L,z,(.49,.62),(.5,.555-.85*k),rot=ro-2+3*lin(t,41,42.6),dx=x,dy=y);im=kblur(im,0,300*k) if k>.02 else im;kp=lin(t,42.34,42.72);im=pulver(im,kp**.8,t,560,760);return im,None,.22
def s22(t):
    i=(t-42.74)*15;p=slag(t);L=dbil('B',i,MR*1.2,SOL*(1.35+.12*p),22);x,y,ro=ryst(t,9);z=1.05+.09*lin(t,42.7,44.2);im=kam(L,z,(.5,.56),(.5,.585),rot=ro,dx=x,dy=y);im=pulver(im,1-eio(lin(t,42.68,43.06)),t,540,960);k2=ei(lin(t,44.06,44.27),2);im=zblur(kam(im,1+1.6*k2,(.5,.62),(.5,.62)),.5*k2,cy=.62)*(1-k2) if k2 else im;G=Lag();Blok(G,t,[([('SÅ',42.82),('DET',42.95),('KLART',43.08),('MAN',43.34)],150,CREME),([('KOM',43.59,ACC),('IND',43.88,ACC)],290,CREME)],y0=165,til=44.16,roere=6);return im,G,.25
# ---------- 23: stakken ----------
SF=[ACC,CREME,(.13,.15,.20),ACC,CREME,(.13,.15,.20),ACC]
def s23(t):
    P=Pl('stak');L=P.lys(R=MR*1.6,S=SOL*.95);O='STABILT';T0=[45.24,45.17,45.10,45.04,44.90,44.53,44.31]
    for i in range(7):
        f=SF[i];farv(L,'stak',i+1,lina(f));g=CREME if f!=CREME else SORT
        s,a=flade_tegn(1500,160,lambda c:(c.translate(750,80),c.scale(1.9,1),skriv(c,O[i],0,versal('anton')*88,'anton',176,maling(g))));q=P.hj(f'f{i}');paa(L,q,(s).astype(np.float32),a,'blaek') if 0 else paa(L,q,(s*A3(*SOL)*(1.05 if g==CREME else .70)).astype(np.float32),a,'over',.97)
    if os.path.exists(PL+'stak0_S.exr') and rn('stak0')=='stak0':
        L0=Pl('stak0').lys(R=MR*1.6,S=SOL*.95);d=uvd('stak');o=L0
        for i in range(6,-1,-1):
            if t<T0[i]: continue
            m=((d['nr']==i+1)*d['m']).astype(np.float32);dy=-(1-lin(t,T0[i],T0[i]+.06))**2*260;mm_=cv2.GaussianBlur(m,(0,0),1.)[...,None]
            if dy<-1: M=np.float32([[1,0,0],[0,1,dy]]);o=o*(1-cv2.warpAffine(mm_[...,0],M,(P.w,P.h))[...,None])+cv2.warpAffine(L,M,(P.w,P.h))*cv2.warpAffine(mm_[...,0],M,(P.w,P.h))[...,None]
            else:
                q=P.hj(f'f{i}');y1=int(q[2][1]);x0,x1=int(q[0][0]),int(q[1][0]);o=o*(1-mm_)+L*mm_
        if t>=T0[0]+.06: o=L
        L=o
    x,y,ro=ryst(t,7);u=max([math.exp(-(t-q)/.07) for q in T0 if t>=q] or [0]);k=1-eo(lin(t,44.22,44.46));z=1.13+.04*lin(t,44.2,45.7)+.02*u;im=kam(L,z,(.5,.575),(.5,.59+.004*u),rot=ro+1.5*math.sin(t*3)*.4,dx=x,dy=y)*(1-k);G=Lag();Blok(G,t,[([('MED',44.31),('HOLDET',44.53)],190,CREME)],y0=165,til=44.84) if t<44.95 else None
    if t>=44.86: Blok(G,t,[([('DET',44.90)],150,CREME),([('STABILT',45.04,ACC)],290,CREME)],y0=165,til=45.62,roere=6)
    k2=ei(lin(t,45.60,45.78),2);im=kblur(kam(im,1+.15*k2,(.5,.5),(.5-1.0*k2,.5),rot=-7*k2),480*k2,0) if k2 else im;return im,G,.22
# ---------- 24: outro paa vaskemaerket ----------
def hjerte(c,x,y,s,p):
    q=skia.Path();q.moveTo(x,y+s*.42);q.cubicTo(x-s*.62,y+s*.02,x-s*.50,y-s*.46,x-s*.22,y-s*.42);q.cubicTo(x-s*.08,y-s*.40,x,y-s*.28,x,y-s*.20);q.cubicTo(x,y-s*.28,x+s*.08,y-s*.40,x+s*.22,y-s*.42);q.cubicTo(x+s*.50,y-s*.46,x+s*.62,y+s*.02,x,y+s*.42);q.close();c.drawPath(q,p)
RK=[(47.24,'LIKE','hvis den ramte',None),(49.06,'FØLG','for mere',None),(50.93,'SKRIV','hvad du synes','og ønsk den næste sang')]
def s24(t):
    def f(c):
        q=lin(t,45.80,45.95);k=back(q,1.6) if q else 0
        if q: c.save();c.translate(EL/2,360);c.scale(1.2-.2*k,1.2-.2*k);s=passe('I MORGEN','anton',800);skriv(c,'VENDER',0,-20,'anton',passe('VENDER','anton',800,190),maling(BLK));skriv(c,'I MORGEN',0,190,'anton',passe('I MORGEN','anton',800,190),maling(ACC));c.restore()
        if t>=46.25: skriv(c,'DANGHO  ·  DOLLER',EL/2,665,'barlow9',72,maling(BLK,lin(t,46.25,46.4)));p=maling(BLK,Style=skia.Paint.kStroke_Style,StrokeWidth=5);L_=lin(t,46.3,46.7);c.drawLine(90,725,90+(EL-180)*L_,725,p)
        for i,(q,a,b,b2) in enumerate(RK):
            if t<q: continue
            k=back(lin(t,q,q+.16),2.2);y=882+i*271;d=t-q;pu=1+.10*math.exp(-((d-.92)/.09)**2) if d<1.6 else 1;c.save();c.translate(185,y);c.scale(k*pu,k*pu);ln=maling(BLK,Style=skia.Paint.kStroke_Style,StrokeWidth=12,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap)
            if i==0: hjerte(c,0,0,190,maling(ACC));hjerte(c,0,0,190,ln)
            elif i==1: c.drawCircle(0,0,88,maling(ACC));c.drawCircle(0,0,88,ln);w=maling(CREME,Style=skia.Paint.kStroke_Style,StrokeWidth=22,StrokeCap=skia.Paint.kRound_Cap);c.drawLine(-42,0,42,0,w);c.drawLine(0,-42,0,42,w)
            else: q_=skia.Path();q_.addRoundRect(skia.Rect(-98,-78,98,58),42,42);q2=skia.Path();q2.moveTo(-58,40);q2.lineTo(-74,104);q2.lineTo(-4,52);q2.close();u=skia.Op(q_,q2,skia.kUnion_PathOp);c.drawPath(u,maling(ACC));c.drawPath(u,ln);[c.drawCircle(-46+j*46,-10,12,maling(CREME)) for j in range(3)]
            c.restore();a1=lin(t,q+.04,q+.14);x=345-26*(1-eo(a1));skriv(c,a,x,y+(28 if not b2 else 2),'anton',168 if not b2 else 150,maling(BLK,a1),just=-1);a2=lin(t,q+.22,q+.36);skriv(c,b,x+4,y+(102 if not b2 else 68),'barlow9',66,maling(BLK,a2*.86),just=-1);b2 and skriv(c,b2,x+4,y+134,'barlow9',60,maling(BLK,lin(t,q+.50,q+.64)*.86),just=-1)
    # solen glider hen over stoffet, og kameraet foelger raekkerne ned
    B0=[45.70,45.94,46.40,46.86,47.24,47.70,48.16,48.62,49.06,49.54,50.00,50.46,50.93,51.38,51.84,52.30];pu=max([math.exp(-(t-b)/.13) for b in B0 if t>=b] or [0]);L=etiketbillede(MR*4.6+B(.02,.03,.05),SOL*(1.18+.16*pu),etikettex(f))
    g=np.linspace(-1,1,W,dtype=np.float32)[None,:]+np.linspace(-.5,.5,H,dtype=np.float32)[:,None]*.55;xs=-1.7+3.6*lin(t,45.7,52.9);sk=1-.42*np.exp(-((g-xs)/.10)**2)-.42*np.exp(-((g-xs-.62)/.10)**2);L*=sk[...,None]
    k0=1-eo(lin(t,45.74,46.0));k2=ei(lin(t,52.55,52.86),2);yy=key(t,(45.7,.335),(47.10,.345),(47.38,.42),(48.92,.43),(49.20,.50),(50.79,.51),(51.07,.565));z=key(t,(45.7,1.50),(47.10,1.58),(47.38,1.34),(48.92,1.38),(49.20,1.20),(50.79,1.23),(51.07,1.12),(52.5,1.15))+.012*pu+.10*k0;im=kam(L,z,(.51,yy),(.5,.50),rot=-2.2+3.6*lin(t,45.74,52.9)+.35*math.sin(t*1.1)-24*k0+5*math.exp(-max(0,t-45.86)/.22)*math.sin(max(0,t-45.86)*15),dx=4*math.sin(t*.9)+1150*k0,dy=5*math.sin(t*.7+1));im=kblur(im,420*k0,0) if k0>.02 else im
    if k2: im=zblur(kam(im,1+3.*k2,(.5,.5),(.5,.5),rot=40*k2),.6*k2);im=im*(1-.6*k2)
    return im,None,.30
def s25(t):
    """doegnet loeber: morgen -> aften -> nat. Sidste billede moeder billede 0"""
    k=lin(t,52.84,TOT-1/FPS);u=eio(min(1,k*1.0));mn=int(362+(23*60+4-362)*eio(lin(t,52.9,54.55)));dag=1-eio(lin(t,53.0,54.05));aft=math.exp(-((t-53.80)/.26)**2);nat=eio(lin(t,54.02,54.75));fu=1-lin(t,54.55,54.95);still=1-eo(lin(t,52.9,54.95),2);i=0+190*still**1.6;tl=max(.05,1.*(1-lin(t,54.2,54.95)));S=SOL*dag+B(1.7,.42,.10)*aft*.95+B(.10,.17,.36)*.55*nat;R=NAT*.46*(.03*nat)+MR*.8*dag;x=.0
    ind=trommel(t if t<54 else t,toej(i),ev=1.25*tl*(1-.0*dag),lys=np.float32(KOLDT)*(nat)+B(1.,.85,.66)*(1-nat),vand=-.62,vfarve=(.45,.66,.74),skum=.5,slosh=.02+.05*still);d=syvseg('%02d:%02d'%(mn//60,mn%60)) if t<54.93 else None;L=front(t,R,S,ind,7.,d,dst=2.8);z=1.02+1.5*(1-eo(lin(t,52.84,53.35),2.6));im=kam(L,z,(.5,.615),(.5,.615),rot=22*(1-eo(lin(t,52.84,53.35))));im=zblur(im,.45*(1-eo(lin(t,52.84,53.15))));return im*(.4+.6*lin(t,52.84,53.0)),None,.25
