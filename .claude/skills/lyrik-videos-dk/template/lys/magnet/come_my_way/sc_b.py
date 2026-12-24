"""9,00-23,75: Henny, hjertet, bilen, fordobling, koblingen, automatgear, rulleoejne, 63, startknap, vaek"""
from sc_a import *
import maerker
P_=lambda v,**q:skia.Paint(AntiAlias=True,Color=0xFF000000|(max(0,min(255,int(v*255)))*0x010101),**q)
ST=lambda v,b,**q:P_(v,Style=skia.Paint.kStroke_Style,StrokeWidth=b,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,**q)
def logomaske(navn,px=900,h=None):
    """logoets form som maske 0-1"""
    im=maerker.logobillede(navn,None,'#ffffff',px);S=skia.Surface(px,int(px*(maerker.hoejde(navn) if h is None else h))+4);c=S.getCanvas();c.clear(0);maerker.logo(c,navn,px/2,S.height()/2,px*.98,farve='#ffffff',skygge=None);return S.toarray()[...,3].astype(f32)/255
# ------------------------------------------------------------------ 6. "nu det Henny de haeller"
FL0=np.array([360.,1300.])
def _flaskesti(): q=skia.Path();q.moveTo(210,1548);q.lineTo(210,1215);q.cubicTo(212,1085,312,1105,316,980);q.lineTo(318,812);q.lineTo(402,812);q.lineTo(404,980);q.cubicTo(408,1105,508,1085,510,1215);q.lineTo(510,1548);q.quadTo(508,1576,480,1578);q.lineTo(240,1578);q.quadTo(212,1576,210,1548);q.close();return q
def _glassti(): q=skia.Path();q.moveTo(705,1150);q.cubicTo(620,1290,650,1475,800,1480);q.cubicTo(950,1475,980,1290,895,1150);return q
@billede('flaske')
def _():
    def fn(c):
        q=_flaskesti();c.save();c.clipPath(q,doAntiAlias=True);c.drawRect(skia.Rect.MakeXYWH(200,800,320,790),P_(.20));c.drawRect(skia.Rect.MakeXYWH(200,1010,320,570),P_(.40));c.drawRect(skia.Rect.MakeXYWH(236,1150,26,380),P_(.95));c.drawRect(skia.Rect.MakeXYWH(470,1170,12,370),P_(.8));c.drawRect(skia.Rect.MakeXYWH(334,830,12,200),P_(.9));c.restore();c.drawPath(q,ST(.95,11));c.drawRoundRect(skia.Rect.MakeXYWH(308,744,104,74),10,10,P_(.75));c.drawLine(312,800,408,800,ST(0.,5))
        g=_glassti();c.drawPath(g,ST(.95,9));c.drawOval(skia.Rect.MakeXYWH(705,1128,190,44),ST(.9,7));c.drawLine(800,1482,800,1580,ST(.85,13));c.drawOval(skia.Rect.MakeXYWH(690,1566,220,44),P_(.62));c.drawOval(skia.Rect.MakeXYWH(690,1566,220,44),ST(.95,6))
    return B_(tegnet(fn,1.2)*(.85+.25*stoej(W,H,60,3,2)),bund=.0045,rille=.55,antal=.62)
@R1
def etiket():
    w,h=470,560;a=cv2.imread(MFOTO+'hennessy.webp',0).astype(f32)/255;k=min((w-70)/a.shape[1],(h-60)/a.shape[0]);a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);B=np.ones((h,w,3),f32)*f32((.93,.87,.74));B*=(.93+.07*stoej(w,h,7,2,2))[...,None];y,x=(h-a.shape[0])//2,(w-a.shape[1])//2;B[y:y+a.shape[0],x:x+a.shape[1]]*=(1-.93*a)[...,None]
    m=form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(3,3,w-6,h-6),16,16,P_(1.)));r=form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(14,14,w-28,h-28),10,10,ST(1.,5)));B=B*(1-r[...,None])+f32((.62,.42,.14))*r[...,None];u=np.linspace(-1,1,w,dtype=f32)[None];return Ting(I=B*(1.02-.30*u*u)[...,None],a=m)
def _hael(t):
    e=blod(d_(t,10.04,10.34));return math.radians(107*e),FL0+(np.array([232.,905.])-FL0)*e
T_H=(10.33,10.72)
@R1
def _hgr():
    P=pic('flaske');fl=(P.x<530)&(P.x>190)&(P.y>735)&(P.y<1590)&(P.al>0);vs=fl&(P.x>222)&(P.x<498)&(P.y>1030)&(P.y<1566)&(RN()[3]>-.45);i=np.where(vs)[0];r=np.random.default_rng(8);o=np.argsort(P.y[i]+r.normal(0,60,len(i)));i=i[o];n=len(i)
    k=np.sort(r.random(n));yy=1470-250*k**.85;hb=np.interp(yy,[1150,1230,1330,1420,1470],[95,133,148,112,20])-10;xx=800+hb*r.uniform(-1,1,n);return fl,i,xx.astype(f32),yy.astype(f32),r.random(n).astype(f32)
@liv('flaske')
def _(X,t):
    if t<10.02 or t>10.80: return
    v,c=_hael(t);P=pic('flaske');fl,i,gx,gy,u=_hgr();ca,sa=math.cos(v),math.sin(v);dx,dy=X.x[fl]-FL0[0],X.y[fl]-FL0[1];X.x[fl]=c[0]+dx*ca-dy*sa;X.y[fl]=c[1]+dx*sa+dy*ca;X.a=X.a.copy();X.a[fl]=X.a[fl]+v
    if t>T_H[0]-.1:
        n=len(i);t0=T_H[0]+(T_H[1]-T_H[0])*(np.arange(n)/n)*.80+u*.012;q=np.clip((t-t0)/.055,0,1);w=np.clip((t-t0-.055)/.115,0,1);nx,ny=c[0]+0*ca-(-560)*sa,c[1]+(-560)*ca;x,y=X.x[i],X.y[i];x=x+(nx+(u-.5)*46-x)*q;y=y+(ny+(u-.5)*26-y)*q;sx=nx+18+(u-.5)*30;x=np.where(w>0,sx+(gx-sx)*w,x);y=np.where(w>0,ny+(gy-ny)*w*w,y);X.x[i]=x;X.y[i]=y;X.a[i]=np.where(w>0,1.57+.3*SP().va[i],X.a[i]);X.t=X.t.copy();X.t[i]=np.where(w>0,.85,X.t[i])
skift('flaske',9.32,.34,'stig',zoom=(1.,1.03))
@over(9.86,10.82)
def _(L,t):
    k=ud(d_(t,9.86,9.93));v,c=_hael(t);ca,sa=math.cos(v),math.sin(v);x,y=c[0]-55*sa*1.0,c[1]+55*ca;e=ind(d_(t,10.72,10.82));laeg_ting(L,etiket(),x-e*700,y,232*(1+.6*(1-k)),v=math.degrees(v)+8*(1-k),z=.02+.6*(1-k),alfa=min(1,k*2),vel=(0,0))
stoed(9.92,11)
# ------------------------------------------------------------------ 7. "Empatiloes": hjertet bliver revet ud, og hullet staar tilbage
HJE=(500.,1165.)
def hjertesti(cx,cy,b):
    q=skia.Path();s=b/620.;f=lambda x,y:(cx+x*s,cy+y*s);q.moveTo(*f(0,290));q.cubicTo(*f(-430,0),*f(-310,-310),*f(0,-140));q.cubicTo(*f(310,-310),*f(430,0),*f(0,290));q.close();return q
@R1
def _hjm(): return tegnet(lambda c:c.drawPath(hjertesti(*HJE,640),P_(1.)))
@billede('hjerte')
def _():
    m=_hjm();d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5);L=.46*np.exp(-np.power(d/(96*(.45+1.1*stoej(W,H,80,33,2))),1.25))*(1-m)+m*(.80+.25*stoej(W,H,70,8,2));kant=np.clip(1-np.abs(cv2.GaussianBlur(m,(0,0),9)-.5)*3,0,1);return B_(L*(1-.75*kant*(1-m)),bund=.0035,rille=.5,base=lambda x,y:.2+.45*np.sin(x/540.),s1=8.,s2=12.,antal=.66)
@R1
def _hjg(): P=pic('hjerte');return _hjm()[np.clip(P.y.astype(int),0,H-1),np.clip(P.x.astype(int),0,W-1)]>.5
def _mhj(t): e=blod(d_(t,11.02,11.36));u=ind(d_(t,11.62,11.90));return mix(1420,985,e)+u*620,HJE[1]+8*math.sin(t*8),90+3*math.sin(t*9),215,.32
@liv('hjerte')
def _(X,t):
    g=_hjg();x,y=X.x[g],X.y[g]
    p=max(math.exp(-9*(t-10.75))*(t>=10.75),math.exp(-9*(t-11.20))*(t>=11.20))*(t<11.4);k=1+.075*p;x=HJE[0]+(x-HJE[0])*k;y=HJE[1]+(y-HJE[1])*k
    if t>11.34:
        m=magn(_mhj,t);po=m.poler();u=SP().u[g];tp=np.where(y<HJE[1],0,1);px=np.where(tp==0,min(po,key=lambda q:q[1])[0],max(po,key=lambda q:q[1])[0]);py=np.where(tp==0,min(po,key=lambda q:q[1])[1],max(po,key=lambda q:q[1])[1]);d=np.hypot(px-x,py-y);t0=11.36+np.minimum(d/900,1)*.17+u*.04;q=np.clip((t-t0)/.15,0,1);e=q*q;r=RN();x=x+(px+r[0][g]*46-x)*e;y=y+(py+r[1][g]*46-y)*e;X.z=X.z.copy();X.z[g]=np.sin(np.pi*q)*60;X.alfa=np.broadcast_to(X.alfa,(N,)).copy();X.alfa[g]=X.alfa[g]*(1-.72*(q>=1))
    X.x[g]=x;X.y[g]=y
skift('hjerte',10.82,.30,'ring',c=(500.,1165.),z=120.,zoom=(1.,1.045));magnet(11.0,11.92,_mhj,R=120.,kraft=.10);stoed(11.42,14,0.)
# ------------------------------------------------------------------ 8. "jag koer": Mercedesen i spaaner, og saa vaelter det hele
FO=os.path.join(HER,'..','..','ting','maerker','foto','')
@functools.lru_cache(4)
def _merc(): I=cv2.imread(FO+'mercedes.webp',-1).astype(f32)/255;return np.power(I[...,2::-1],2.2)@f32((.2126,.7152,.0722)),I[...,3]
MB=(520.,1190.,1130.)
@billede('merc')
def _(): g,a=_merc();g=plac(g*a,*MB);a=np.clip(plac(a,*MB),0,1);return B_(toner(g,a,lo=2,hi=98.5,gam=1.45,clahe=.35,k=2.6,skarp=.7),bund=.004,rille=.3,antal=.86,s1=1.1,s2=3.2)
skift('merc',12.96,.42,'bolge',v=180.,z=190.,zoom=(1.0,1.08));stoed(12.96,12,0.)
@over(12.90,14.10)
def _(L,t):
    k=(d_(t,12.92,12.98))*(1-d_(t,13.86,14.02))*(.75+.55*slag(t,SLAG,6.));w,h=MB[2],MB[2]*_merc()[0].shape[0]/_merc()[0].shape[1]
    for u,v,r in((.105,.40,1.),(.555,.47,1.)): x,y=MB[0]+(u-.5)*w,MB[1]+(v-.5)*h;lysplet(L,x,y,30,2.6*k*r,(.88,.95,1.));lysplet(L,x-20,y+40,190,.20*k*r,(.80,.90,1.));glimt(L,x,y,150,.55*k*r,0,(.88,.95,1.))
# ------------------------------------------------------------------ 9. "fordobling": 1 - 2 - 4 magneter, og feltet foelger med
TD=(14.24,14.66,14.88)
M4=[[(540.,1090.)]*4,[(300.,1110.),(300.,1110.),(780.,1110.),(780.,1110.)],[(290.,905.),(290.,1390.),(790.,905.),(790.,1390.)]]
def _m4(j):
    def f(t):
        a=blod(d_(t,TD[1]-.05,TD[1]+.09));b=blod(d_(t,TD[2]-.05,TD[2]+.09));p,q,r=M4[0][j],M4[1][j],M4[2][j];x=p[0]+(q[0]-p[0])*a+(r[0]-q[0])*b;y=p[1]+(q[1]-p[1])*a+(r[1]-q[1])*b;s=mix(mix(300,205,a),158,b);k=ud(d_(t,14.12,14.24));return x,y-900*(1-k),0+3*math.sin(t*9+j),s*(1+.10*math.sin(math.pi*max(d_(t,TD[1]-.05,TD[1]+.12)*(t<TD[1]+.12),d_(t,TD[2]-.05,TD[2]+.12)*(t<TD[2]+.12)))),.22+.5*(1-k)
    return f
def _pol(n):
    U=[]
    for j in({1:(0,),2:(0,2),4:(0,1,2,3)}[n]): x,y=M4[{1:0,2:1,4:2}[n]][j];s={1:300,2:205,4:158}[n];U+=[(x-.62*s,y+1.04*s,1.),(x+.62*s,y+1.04*s,-1.)]
    return U
def feltbillede(pol,k=.5,r=430.,antal=.8,seed=3,rille=1.3):
    d=np.min([np.hypot(XX-x,YY-y) for x,y,_ in pol],axis=0);L=np.clip(k*np.exp(-(d/r)**1.7),0,1)*(.75+.4*stoej(W,H,200,seed,2));return B_(L.astype(f32),bund=.0028,rille=rille,rn=24,uro=.10,base=lambda x,y:np.arctan2(*felt(x,y,pol)[::-1]),s1=30.,s2=30.,glans=.35,antal=antal)
for n_ in(1,2,4): billede(f'pol{n_}')((lambda n:lambda:feltbillede(_pol(n),k=.62,r={1:330.,2:235.,4:172.}[n],antal=.42))(n_))
skift('pol1',14.28,.44,'fald',zoom=(1.,1.));skift('pol2',14.70,.12,'bolge',v=90.,z=60.);skift('pol4',14.92,.12,'bolge',v=0.,z=60.);stoed(14.24,16);stoed(14.70,9,0.);stoed(14.92,9)
for j in range(4): magnet((14.1,TD[2]-.05,TD[1]-.05,TD[2]-.05)[j],15.36,(lambda f:lambda t:(lambda q:(q[0],q[1]-ind(d_(t,15.12,15.34))*1500,*q[2:]))(f(t)))(_m4(j)),traek=0)
# ------------------------------------------------------------------ 10. koblingen: tre pedaler, den venstre er helt stoevet til, og saa ryger den
PD=[(215.,1160.,250.,300.),(545.,1160.,270.,240.),(880.,1230.,190.,470.)]
@functools.lru_cache(4)
def pedal(i):
    _,_,b,h=PD[i];k=2;w,hh=int(b*k)+8,int(h*k)+8;m=form(w,hh,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(4,4,b*k,h*k),46,46,P_(1.)));n=(5,5,3)[i];st=(h*k-150)/90
    def fn(c):
        for y in range(int(st)): 
            for x in range(n): c.drawRoundRect(skia.Rect.MakeXYWH(4+b*k*(x+.5)/n-26+(0),44+y*90,52,46),18,18,P_(1.))
        skrift_i(c,('KOBLING','BREMSE','GAS')[i],w/2,hh-34,(96,96,86)[i],b=b*k*(.74,.66,.52)[i])
    return metal(m,20,'staal',grav=form(w,hh,fn),dybde=.7,seed=4+i)
def _arm(L,x,y,h,d=0): m=_armt();laeg_ting(L,m,x,y-h/2+30,74,z=.01,uy=1.,ux=.5,skyg=.7)
@R1
def _armt(): w,h=150,3000;m=form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(8,0,134,h),20,20,P_(1.)));return metal(m,40,'staal',farve=(.13,.13,.145),seed=9)
@billede('pedaler')
def _():
    m=np.zeros((H,W),f32)
    for x,y,b,h in PD: m=np.maximum(m,((np.abs(XX-x)<b/2)&(np.abs(YY-y)<h/2)).astype(f32))
    return kantpels(m,14.,.6,.02,.003,seed=5,antal=.22)
skift('pedaler',15.42,.26,'spraeng',c=(540.,1150.),k=.8,zoom=(1.,1.04));stoed(15.42,10)
def _mko(t): e=blod(d_(t,16.36,16.58));u=ind(d_(t,16.70,16.95));return mix(-300,PD[0][0]+20,e)-u*900,mix(560,880,e)-u*700,-14*(1-e)+u*-30,225,.42+.4*u
@over(15.20,17.05)
def _(L,t):
    for i,(x,y,b,h) in enumerate(PD):
        k=ud(d_(t,15.26+.05*i,15.38+.05*i));q=ind(d_(t,16.90,17.04));tr=0
        if i==0: u=ind(d_(t,16.70,16.95));g=blod(d_(t,16.56,16.62));_armv=1-d_(t,16.58,16.70);dx,dy=-u*900,-u*700-g*26
        else: dx=dy=0.
        if k<=0: continue
        yo=-(1-k)*1400
        _arm(L,x,y+yo-(0 if i or t<16.60 else 26*math.exp(-9*(t-16.60))*math.cos(40*(t-16.60))),h)
        laeg_ting(L,pedal(i),x+dx,y+dy+yo,b*(1+.0*k),v=(-6*g-30*u) if i==0 else 0,z=.06+(.3*g if i==0 else 0),vel=(0 if i else -900*(u-ind(d_(t-1/30,16.70,16.95))),0 if i else -700*(u-ind(d_(t-1/30,16.70,16.95)))))
@R1
def _stoev():
    n=15000;r=np.random.default_rng(3);x,y,b,h=PD[0];px=x+(r.random(n)-.5)*b*.97;py=y+(r.random(n)-.5)*h*.97;m=stoej(W,H,70,11,2)[np.clip(py.astype(int),0,H-1),np.clip(px.astype(int),0,W-1)];k=r.random(n)<np.clip(m*1.5-.12,0,1);n=int(k.sum());return Spaan(n,5,(5.,10.),(1.3,2.3)),px[k].astype(f32),py[k].astype(f32),r.uniform(0,3.14,n).astype(f32),r.random(n).astype(f32),r.standard_normal((2,n)).astype(f32)
@over(15.20,17.05,1)
def _(L,t):
    k=ud(d_(t,15.26,15.38))
    if k<=0: return
    S,x,y,a,u,r=_stoev();q=np.clip((t-16.57-.05*u)/.36,0,1);yo=-(1-k)*1400;e=ud(d_(t,16.56,16.70));x2=x+r[0]*170*q+r[0]*30*e*(q>0);y2=y+yo+r[1]*120*q+q*q*900;z=2+np.sin(np.pi*q)*90;kx,ky=K().xy(x2,y2);tegn(L,kx.astype(f32),ky.astype(f32),a+q*r[1]*3,S,.62*1.3,z=z.astype(f32),sk=K().z,vy=(q>0)*q*46.,vx=(q>0)*r[0]*8,lys=lampelys(kx,ky),spec=1.95,p=20.,diff=.27,amb=.05)
magnet(16.34,16.98,_mko,R=120.,kraft=.2,lag=6);stoed(16.60,12,0.)
# ------------------------------------------------------------------ 11. automatgear: magneten er gearstangen. P R N D, og saa afsted
GX=610.;GY=[830.,1010.,1190.,1370.];GT=(17.02,17.14,17.25,17.37)
@R1
def gearplade():
    w,h=1000,1560;m=form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(6,6,w-12,h-12),120,120,P_(1.)));s=form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(640,130,120,1300),60,60,P_(1.)))
    T=metal(m,30,'staal',grav=form(w,h,lambda c:[skrift_i(c,q,300,130+180*1+i*360*.93+40,300,'inter-600') for i,q in enumerate('PRND')]),dybde=.6,seed=11);e=cv2.GaussianBlur(s,(0,0),7);g=cv2.Sobel(e,cv2.CV_32F,1,0,ksize=5)*.02+cv2.Sobel(e,cv2.CV_32F,0,1,ksize=5)*.02;T.I=(T.I*(1-.93*s-.8*np.clip(g,0,1)*(1-s))[...,None]+(np.clip(-g,0,1)*.9*(1-s))[...,None]).astype(f32);return T
GP=(520.,1130.,560.)
def _gy(i): return GP[1]+(130+180+i*360*.93-65-780)*GP[2]/1000.
def _mgear(t):
    y=_gy(0)
    for i in(1,2,3): y=y+(_gy(i)-_gy(i-1))*blod(d_(t,GT[i]-.06,GT[i]+.01))
    e=ud(d_(t,16.84,17.00));return mix(1500,GP[0]+GP[2]*.20+205,e),y,90.,195,.26
@billede('gear')
def _(): m=((np.abs(XX-GP[0])<GP[2]/2)&(np.abs(YY-GP[1])<GP[2]*.78)).astype(f32);return kantpels(m,20.,.8,.02,.003,seed=15,antal=.36)
skift('gear',17.04,.24,'stig',zoom=(1.,1.03));magnet(16.82,18.80,lambda t:(lambda q:(q[0],q[1]+ind(d_(t,18.56,18.76))*0+(3*math.sin(t*70) if t>17.8 else 0),*q[2:]))(_mgear(t)),R=110.,kraft=.25)
for i in range(4): stoed(GT[i],(8,6,6,14)[i])
@over(16.80,18.80)
def _(L,t):
    k=ud(d_(t,16.86,17.0));u=ind(d_(t,18.60,18.78));laeg_ting(L,gearplade(),GP[0],GP[1]+(1-k)*1500,GP[2],z=.05,vel=(0,-(ud(d_(t,16.86,17.0))-ud(d_(t-1/30,16.86,17.0)))*1500))
    for i in range(4):
        a=(t>=GT[i]-.01)*(1-(d_(t,GT[i+1]-.02,GT[i+1]+.05) if i<3 else 0.)) if t<18.8 else 0
        if a: x=GP[0]+(300-500)*GP[2]/1000.;_bogstav(L,'PRND'[i],x,_gy(i)+22,a*(1+.6*slag(t,SLAG,6.)*(i==3)))
def _bogstav(L,s,x,y,k):
    st=300*GP[2]/1000.;x,y=K().xy(x,y);g=tegnet(lambda c:skrift_i(c,s,x,y+st*.21,st*K().z,'inter-600'));y0,y1,x0,x1=int(y-200),int(y+200),int(x-200),int(x+200);g=g[y0:y1,x0:x1];L[y0:y1,x0:x1]+=(g*1.1*k)[...,None]*f32((1.,.05,.03))+(bloed(g,16)*.55*k)[...,None]*f32((1.,.04,.02))+(bloed(g,46)*.35*k)[...,None]*f32((1.,.03,.02))
@R1
def _fart(): r=np.random.default_rng(66);return (r.random(N)*(W+40)-20).astype(f32),(r.random(N)*(H+160)).astype(f32)
@liv('gear')
def _(X,t):
    if t<=17.80: return
    f=t-17.80;xr,yr=_fart();u=U2();v=(2600*f*f if f<.5 else 650+2600*(f-.5));sp=.55+.9*SP().v;m=u>.72;k=d_(t,17.80,18.05);al=np.broadcast_to(X.alfa,(N,)).copy();al[~m]*=1-k;al[m]=k;X.alfa=al;X.x=X.x.copy();X.y=X.y.copy();X.x[m]=xr[m];X.y[m]=((yr[m]+v*sp[m])%(H+160)-80);X.y[~m]+=v*sp[~m]*.9;X.a=np.where(m,1.5708+.06*SP().va,X.a).astype(f32);X.t=np.where(m,.20+.42*SP().v,X.t).astype(f32);X.alfa=X.alfa*np.where(m,np.clip((X.y-180)/620,.16,1),1.)
