"""teksten: coverets to halvmaaner er parenteser. De aabner sig, naar et ord bliver sunget, og lukker til en maane imellem linjerne. Skrift: Germania One, som paa coveret"""
from blyant import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
_d=json.load(open(KS+'/lyd/ordtider.json'));_d=_d if isinstance(_d,list) else _d['linjer'];ALLE=[(w[0],w[1]) for l in _d for w in l['ord']]
FN={'g':'germania-one-400.ttf'}
@lru_cache(maxsize=128)
def font(n,k='g'): return ImageFont.truetype(FT+FN[k],n)
@lru_cache(maxsize=1024)
def maske(o,n,sp):
    """ordet som maske; sp = luft mellem bogstaverne (px)"""
    f=font(n);b=int(sum(f.getlength(c)+sp for c in o)-sp);p=int(n*.30);I=Image.new('L',(b+2*p,int(n*1.5)+2*p));d=ImageDraw.Draw(I);x=p
    if sp==0: d.text((p,p+n*1.05),o,font=f,fill=255,anchor='ls')
    else:
        for c in o: d.text((x,p+n*1.05),c,font=f,fill=255,anchor='ls');x+=f.getlength(c)+sp
    m=np.asarray(I).astype(F32)/255;return m,cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),n*.085),p,b
@nb.njit(fastmath=True,cache=True)
def _ord(I,T,M,U,x0,y0,kant,v,sk,neg,xa,xb):
    H_,W_=I.shape;h,w=M.shape
    for j in range(max(0,-y0),min(h,H_-y0)):
        for i in range(max(0,-x0,int(xa)-x0),min(w,W_-x0,int(xb)-x0)):
            e=(kant-i)*.09+.5;e=0. if e<0 else 1. if e>1 else e
            if e<=0: continue
            Y=y0+j;X=x0+i;s=U[j,i]*e*sk;q=I[Y,X];q=q*(1-s) if neg==0 else q+(.97-q)*s
            m=M[j,i]*e
            if m>0: t=T[Y&1023,X&1023];k=v*(.88+.24*t)*(1+.35*math.exp(-abs(kant-i)*.03)*(1 if kant<w else 0));k=min(k,1.); k=k if neg==0 else .965-.93*k;q=q*(1-m)+k*m
            I[Y,X]=q
def ordet(I,o,n,x,y,v=1.,u=1.,sp=0,neg=0,sk=.86,z=1.,vin=0.,klip=(0,W)):
    """skriv ordet med grundlinje y og venstre kant x. u = 0..1 hvor meget der er skrevet"""
    M,U,p,b=maske(o,n,sp)
    if z!=1 or vin:
        c=(p+b/2,p+n*.70);A=cv2.getRotationMatrix2D(c,vin,z);h,w=M.shape;M=cv2.warpAffine(M,A,(w,h),flags=cv2.INTER_LINEAR);U=cv2.warpAffine(U,A,(w,h),flags=cv2.INTER_LINEAR)
    _ord(I,TAND,M,U,int(round(x-p)),int(round(y-p-n*1.05)),p*.5+(b+p*1.2)*u if u<1 else 1e6,float(v),float(sk),int(neg),klip[0],klip[1])
@nb.njit(fastmath=True,cache=True)
def _halv(I,T,G,cx,cy,h,ax,sg,v,al,fyld,neg,glo):
    """coverets halvmaane: omrids af en halvmaane. (cx,cy) = yderkanten i midten, h = hoejde, ax = klem i bredden, sg = +1 for ( og -1 for )"""
    H_,W_=I.shape;R1=.5156*h;R2=.4995*h;c1=.5156*h;c2=.658*h;w=max(.036*h,5.);b=.70*h*ax
    for y in range(max(int(cy-h*.52-2),0),min(int(cy+h*.52)+3,H_)):
        for x in range(max(int(cx-(4 if sg>0 else b)),0),min(int(cx+(b if sg>0 else 4))+2,W_)):
            px=(x+.5-cx)*sg/ax;py=y+.5-cy;r1=math.sqrt((px-c1)**2+py*py);r2=math.sqrt((px-c2)**2+py*py);a=min(R1-r1,r2-R2)+.5
            if a<=0: continue
            a=min(a,1.);i=min(R1-w-r1,r2-R2-w)+.5;i=0. if i<0 else 1. if i>1 else i;m=a*(1-i*(1-fyld))*al
            if m<=0: continue
            k=min(v*(.88+.24*T[y&1023,x&1023]),1.);k=k if neg==0 else .965-.93*k;I[y,x]=I[y,x]*(1-m)+k*m
def halvmaane(I,G,x,y,h,sg,v=.80,al=1.,ax=1.,fyld=0.,neg=0,glo=.10):
    s=cv2.GaussianBlur if False else None
    _halv(I,TAND,G,float(x),float(y),float(h),float(ax),int(sg),float(v),float(al),float(fyld),int(neg),float(glo))
# ---------------------------------------------------------------- sider: (tid fra, tid til, raekker af (antal ord, stoerrelse), x, y (midte), ekstra)
SIDER=[]
_i=0
def side(b,raekker,x=540,y=1330,lh=1.02,**k):
    """naeste ord i sangen lagt i raekker. raekker = [(antal ord, skriftstoerrelse[, luft])]. b = hvornaar siden lukker"""
    global _i
    i0=_i
    for _ in range(12):
        _i=i0;_side(b,raekker,x,y,lh,**k);e=_udstr(SIDER[-1]['O'])
        if e[2]<=506 or neg_ok(k): return
        SIDER.pop();raekker=[(r_[0],int(r_[1]*.975))+tuple(r_[2:]) for r_ in raekker]
def neg_ok(k): return bool(k.get('neg'))
def _side(b,raekker,x,y,lh,**k):
    global _i
    R=[];hs=[r[1]*lh for r in raekker];Y=y-sum(hs)/2;n0=_i
    for r,h in zip(raekker,hs):
        a,n=r[0],r[1];sp=r[2] if len(r)>2 else 0;W_=[];x_=0.;f=font(n);mel=f.getlength(' ')*1.05+sp*1.6
        for j in range(a): o,t=ALLE[_i];_i+=1;b_=maske(o,n,sp)[3];W_.append([o,t,n,sp,x_,b_]);x_+=b_+mel
        br=x_-mel;dx=r[3] if len(r)>3 else 0
        for w in W_: R.append(dict(o=w[0],t=w[1],n=n,sp=sp,x=x-br/2+w[4]+dx,b=w[5],y=Y+h*.5+n*.33,ym=Y+h*.5,h=h))
        Y+=h
    SIDER.append(dict(b=b,O=R,x=x,y=y,i=n0,**k))
def _ax(h): return 1. if h<330 else max(330/h,.60)**.85
def _udstr(O):
    """maanernes plads om de ord, der er fremme: midte x, y, afstand fra midten til yderkanten, hoejde. Hver raekke skal kunne vaere inde i buen"""
    y0=min(o['ym']-o['h']*.46 for o in O);y1=max(o['ym']+o['h']*.46 for o in O);x0=min(o['x'] for o in O);x1=max(o['x']+o['b'] for o in O);h=max((y1-y0)*1.30,170.);a=_ax(h);cx=(x0+x1)/2;cy=(y0+y1)/2;D=0
    for o in O: dy=min(abs(o['ym']-cy)+o['n']*.36,.47*h);D=max(D,max(cx-o['x'],o['x']+o['b']-cx)+18+a*(.150*h+.4995*h-math.sqrt((.4995*h)**2-dy*dy)))
    return np.array([cx,cy,D,h])
def _slut(i):
    """hvornaar side i slutter, og om den glider op (kort pause) eller lukkes af maanerne (lang pause)"""
    s=SIDER[i];nx=SIDER[i+1]['O'][0]['t'] if i+1<len(SIDER) else TOT+.28;sid=s['O'][-1]['t']
    return (nx-.065,True) if nx-sid<.42 else (min(s['b'],nx-.05),False)
_N=None
def _noegler():
    """liste af (tid, maal, laengde): hvordan de to maaner bevaeger sig gennem hele sangen"""
    global _N
    if _N is None:
        _N=[];a=0.
        for i,s in enumerate(SIDER):
            O=s['O'];e0=_udstr(O[:1]);gl_=i>0 and _slut(i-1)[1]
            if not gl_: _N.append((min(O[0]['t']-.10,a+.10) if i else -1.,np.array([e0[0],e0[1],.5156*e0[3]*_ax(e0[3]),e0[3]]),.13))
            for k in range(len(O)): _N.append((O[k]['t']-.055,_udstr(O[:k+1]),.13))
            e=_udstr(O);l,g=_slut(i)
            if not g: h=min(e[3],240.);_N.append((l-.09,np.array([e[0],e[1],.5156*h,h]),.075))
            a=l
    return _N
def maaner(t):
    V=None
    for q,m,l in _noegler():
        if t<q: break
        u=(t-q)/l
        if V is None: V=m.copy()
        else: e=1-math.exp(-5.2*u)*(math.cos(3.4*u)+.9*math.sin(3.4*u)) if u<2.2 else 1.;V=V+(m-V)*e
    return V
GLID=.36
@nb.njit(fastmath=True,cache=True)
def _daemp(I,cx,cy,rx,ry,a):
    """scenen bliver moerkere bag ordene, saa de altid kan laeses"""
    H_,W_=I.shape
    for y in range(max(int(cy-ry*1.3),0),min(int(cy+ry*1.3)+1,H_)):
        b=((y+.5-cy)/ry)**2;b*=b
        for x in range(max(int(cx-rx*1.3),0),min(int(cx+rx*1.3)+1,W_)):
            q=((x+.5-cx)/rx)**2;d=(q*q+b)**.25;e=(1.25-d)/.62
            if e<=0: continue
            e=1. if e>1 else e;I[y,x]*=1-a*e*e*(3-2*e)
def tekst(C,t,neg=0,al=1.,nu=None):
    """tegner siden, der er fremme, den gamle side paa vej op, og de to halvmaaner"""
    I=C.I;sidste=len(SIDER)-1
    for i,s in enumerate(SIDER):
        b,g=_slut(i);t0=s['O'][0]['t']
        if not(t0-.02<=t<b+(GLID if g else 0)): continue
        N=s['neg'] if s.get('neg') is not None else neg;op=ud(lin(t,b,b+GLID*.8),2.6) if g else 0.;dy=0.
        if op>0:
            n=SIDER[i+1]['O'];n0,n1=min(o['ym']-o['h']*.5 for o in n),max(o['ym']+o['h']*.5 for o in n);s0,s1=min(o['ym']-o['h']*.5 for o in s['O']),max(o['ym']+o['h']*.5 for o in s['O']);dy=(n0-6-s1 if n0+n1>s0+s1-200 else n1+6-s0)*op
        x,y,D,h=maaner(t);xa,xb=x-D+.05*h,x+D-.05*h;luk=0. if g else lin(t,b-.085,b);vk=1-lin(t,b+.05,b+GLID)**1.2 if op>0 else 1.
        if op<=0 and not N: _daemp(I,float(x),float(y),float(D)*1.06,float(h)*.60,.58*kl((t-t0+.05)/.15)*(1-luk))
        for k,o in enumerate(s['O']):
            u=(t-o['t']+.025)/.13
            if u<=0: continue
            nt=s['O'][k+1]['t'] if k+1<len(s['O']) else (b if g else 1e9);nyt=1-gl(t,nt,nt+.12);v=mix(.70 if not N else .93,1.,nyt);cx=o['x']+o['b']/2
            C.dis(cx,o['ym']+dy,o['b']*.75+90,(.17*nyt+.05)*(1-luk)*vk*(0 if N else 1),o['h']*1.15);p=1+.10*math.exp(-9*(t-o['t'])) if t>=o['t'] else 1.10
            if op>0: al_=vk*(1-.25*op);_blid(I,o,v,al_,dy,N)
            else: ordet(I,o['o'],o['n'],o['x'],o['y'],v,kl(u) if u<1 else 1.,o['sp'],N,z=p,sk=.88*(1-luk),klip=(xa,xb) if luk>0 else (0,W))
    m=maaner(t)
    if m is None: return
    def tegn(m,a,N):
        if a<=.01: return
        x,y,D,h=m;h=max(h,60.);ax=_ax(h);D=max(D,.5156*h*ax);C.dis(x,y,D+h*.45,.09*a*(0 if N else 1),h*.95)
        for sg in (-1,1): halvmaane(I,C.G,x+sg*D,y,h,-sg,.80,a,ax,0.,N)
    sl=SIDER[sidste];q=_slut(sidste)[0]
    if t>=sl['O'][0]['t']-.2:
        # den sidste maane toner ud paa himlen, og den foerste ligger klar til loopet
        tegn(m,al*(1-lin(t,q+.02,q+.16)),sl['neg'] if sl.get('neg') is not None else neg);tegn(_noegler()[0][1],al*lin(t,q+.12,TOT-.02),neg)
    else: tegn(m,al,neg)
@nb.njit(fastmath=True,cache=True)
def _ord2(I,T,M,U,x0,y0,v,al,neg):
    H_,W_=I.shape;h,w=M.shape
    for j in range(max(0,-y0),min(h,H_-y0)):
        for i in range(max(0,-x0),min(w,W_-x0)):
            Y=y0+j;X=x0+i;s=U[j,i]*al*.8;q=I[Y,X];q=q*(1-s) if neg==0 else q+(.97-q)*s;m=M[j,i]*al
            if m>0: k=min(v*(.88+.24*T[Y&1023,X&1023]),1.);k=k if neg==0 else .965-.93*k;q=q*(1-m)+k*m
            I[Y,X]=q
def _blid(I,o,v,al,dy,neg):
    M,U,p,b=maske(o['o'],o['n'],o['sp']);_ord2(I,TAND,M,U,int(round(o['x']-p)),int(round(o['y']+dy-p-o['n']*1.05)),float(v),float(al),int(neg))
def synlig():
    """hvor laenge hvert ord er fremme (til kontrol): til siden lukker, eller til det er tonet halvt ud paa vej op"""
    O=[]
    for i,s in enumerate(SIDER):
        b,g=_slut(i)
        for o in s['O']: O.append((b+(GLID*.55 if g else -.06)-o['t'],o['o'],o['t'],o['y'],o['x'],o['x']+o['b']))
    return O
# ---------------------------------------------------------------- hele sangen: (siden lukker, raekker af (antal ord, stoerrelse[, luft]), midte y)
for b,R,y,k in (
 (1.56,[(2,150),(2,150)],1435,{}),(2.50,[(1,126,30)],1475,{}),                                                         # Vi danser kun i / moonlight
 (4.10,[(2,150),(2,150)],1435,{}),(6.10,[(3,150),(1,176)],1430,{}),                                                     # Baby, jeg ringer foerst / naar du er derhjemm'
 (7.86,[(2,150),(2,160)],1430,{}),(9.40,[(3,132),(3,132)],1435,{}),                                                     # Uh-na, baby, jeg lover / den maade, du baerer dig selv
 (10.62,[(1,150),(1,160)],1430,{}),(11.86,[(1,160),(2,150)],1430,{}),                                                   # Jeg' udenfor, / flyvende fra natten
 (13.95,[(2,160),(1,170),(2,140)],1370,{}),(15.86,[(1,150),(1,160)],1180,{}),                                           # til solen kalder om morgen' / Om morgen'
 (17.36,[(3,140),(2,140),(1,150)],1370,{}),(18.18,[(2,150),(2,150)],1395,{}),                                           # Har ikk' noget rundt om haandleddet / For jeg droemmer om,
 (19.95,[(1,172),(4,126),(1,176)],1240,{}),                                                                             # oejne har fat i min lomm'
 (21.34,[(2,150),(3,150)],1435,{}),(22.86,[(4,144),(2,156)],1435,{}),                                                   # Det' historier, de godt ved, / al' de ting vi har oplevet
 (23.54,[(2,150),(1,160)],1430,{}),(24.46,[(1,160),(1,150)],1430,{}),                                                   # Jeg siger: "Khouya, / koer langsommer'
 (25.10,[(2,150),(1,160)],1430,{}),(25.95,[(2,150),(2,150)],1435,{}),                                                   # Lige nu' klokken / for mange for mig,
 (26.74,[(3,150),(2,150)],1435,{}),(27.20,[(2,170)],1490,{}),                                                           # ved ikk' hva' du har / taenkt dig"
 (28.45,[(3,150),(3,150)],1435,{}),(29.95,[(2,144),(3,140)],1435,{}),                                                   # Taend op en sang for mig, / tanker kraever balance for mig
 (31.22,[(3,146),(2,166)],1430,{}),(32.50,[(4,140),(3,140)],1435,{}),                                                   # Men jeg aabner og vaelter / Er jeg ikk' den samm' for dig?
 (33.36,[(1,160),(3,144)],1430,{}),(34.40,[(3,140),(2,150)],1435,{}),(35.27,[(2,160),(1,176)],1425,{}),                 # Pludselig, hun er blevet / bange for mig, hun siger: / "Alting er aendret"
 (36.66,[(3,140),(4,136)],1435,{}),(37.32,[(3,170)],1490,{}),                                                           # Smutter jeg nu, bae, saa ved jeg, / du' med mig
 (38.52,[(4,132),(3,150)],1435,{}),(40.20,[(3,150),(3,150)],1435,{}),                                                   # Du ka' spil' dum, men jeg ved, / hvor du ender, og hun siger:
 (41.62,[(3,144),(4,140)],1435,{}),                                                                                     # "Jeg' ikk', hva' du faar at vide"
 (42.58,[(3,150),(2,150)],1435,{}),(43.52,[(1,140),(1,180)],1430,{}),(44.38,[(1,180)],1490,{}),                         # Hun har haft sin' minder, / det' fortiden, / mmh
 (45.70,[(2,156),(2,170)],1430,{}),                                                                                     # Kender ikk' vores liv
 (46.24,[(2,150),(2,150)],1435,{}),(47.56,[(3,150),(3,140)],1435,{}),(48.40,[(1,180)],1490,{}),                         # For hun ved ikk', / den her mand er paa forsiden, / mmh
 (49.70,[(2,160),(1,170)],1430,{}),(50.20,[(3,170)],1490,{}),                                                           # Proever ikk' overdriv', / man er vaek
 (51.62,[(2,150),(1,176)],1430,{}),(52.40,[(1,180)],1490,{}),                                                           # afhaengigt af aarstiden, / mmh
 (54.12,[(1,190),(3,150)],400,dict(neg=1))): side(b,R,y=y,**k)                                                          # Natten, det' vores tid
