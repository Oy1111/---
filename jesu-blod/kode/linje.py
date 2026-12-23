"""stregen: alt tegnes i en farvekode (hvid = roed kanal, vin = groen kanal, moerkeblaa = sort) og faar til sidst samme blaek-kant som coveret"""
import skia,numpy as np,cv2,json,os,math
KS=os.environ.get('JB',os.path.dirname(os.path.dirname(os.path.abspath(__file__))));FT=os.environ.get('FT',os.path.dirname(os.path.abspath(__file__))+'/ttf/')
W,H,FPS,N,TOT,SL=1080,1920,30,1680,56.,.5
B,V,R=(0,0,0),(255,0,0),(0,255,0)                                  # moerkeblaa, hvid, vin
FB,FH,FV,FVD=(np.array(q[::-1],np.float32) for q in((3,20,43),(252,251,246),(203,18,45),(150,8,34)))  # rigtige farver (gemt som BGR)
kl=lambda x,a=0.,b=1.: a if x<a else b if x>b else x
def gl(x,a=0.,b=1.): u=kl((x-a)/(b-a));return u*u*(3-2*u)
def lin(x,a=0.,b=1.): return kl((x-a)/(b-a))
def ud(x,p=3.): return 1-(1-kl(x))**p
def ind(x,p=3.): return kl(x)**p
def fj(x,d=5.5,w=11.): return 0. if x<=0 else 1-math.exp(-d*x)*math.cos(w*x)             # fjeder 0 -> 1 med lille overskud, x i sekunder
def puls(t,f=7.): return math.exp(-f*((t+1e-6)%SL))
def ryst(t,L,f=9.): return sum(a*math.exp(-f*(t-q)) for q,a in L if 0<=t-q<.7)             # rystelse efter landinger [(tid, px)]
mix=lambda a,b,u:a+(b-a)*u
F=lambda c:skia.Color(*c)
def mal(col=V,w=None,luk=False):
    p=skia.Paint(AntiAlias=True,Color=F(col))
    if w is not None: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(skia.Paint.kRound_Join);p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def pkt(p,luk=False,n=12):
    """jaevn kurve gennem punkterne (Catmull-Rom); et tredje tal i punktet = skarpt hjoerne"""
    P=np.array([q[:2] for q in p],np.float64);h=[len(q)>2 and bool(q[2]) for q in p];m=len(P);O=[];u=np.linspace(0,1,n,endpoint=False)[:,None]
    for i in range(m if luk else m-1):
        a,b=P[i],P[(i+1)%m];p0=P[i-1] if (luk or i>0) else a;p3=P[(i+2)%m] if (luk or i+2<m) else b
        ta=(b-p0)*.5 if not h[i] else (b-a)*.5;tb=(p3-a)*.5 if not h[(i+1)%m] else (b-a)*.5;l=np.linalg.norm(b-a)
        for v in(ta,tb):
            q=np.linalg.norm(v)
            if q>l>0: v*=l/q
        O.append((2*u**3-3*u**2+1)*a+(u**3-2*u**2+u)*ta+(-2*u**3+3*u**2)*b+(u**3-u**2)*tb)
    if not luk: O.append(P[-1:])
    return np.concatenate(O)
def poly(q,luk=True): return skia.Path.Polygon([skia.Point(float(x),float(y)) for x,y in q],luk)
def K(p,luk=True,n=12): return poly(pkt(p,luk,n),luk)
def kr(x,y,r,ry=None): return skia.Path.Oval(skia.Rect.MakeLTRB(x-r,y-(ry or r),x+r,y+(ry or r)))
def ka(x0,y0,x1,y1,r=0): return skia.Path.RRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0,y0,x1,y1),r,r))
def flade(c,p,fyld=B,kant=V,w=9):
    p=K(p) if isinstance(p,(list,tuple)) else p
    if kant is not None: c.drawPath(p,mal(kant,2*w))
    if fyld is not None: c.drawPath(p,mal(fyld))
    return p
def linje(c,p,w=8,col=V,luk=False): c.drawPath(K(p,luk) if isinstance(p,(list,tuple)) else p,mal(col,w))
def penst(c,p,w=8,col=V,a=.3,b=.3,n=12,ra=False):
    """penselstroeg, der spidser til i enderne (a, b = andel af laengden)"""
    q=np.asarray(p,np.float64) if ra else pkt(p,False,n)
    if len(q)<2: return
    d=np.gradient(q,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-9;nn=np.stack([-d[:,1]/l,d[:,0]/l],1);s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];L=s[-1]+1e-9;s=s/L
    v=np.minimum(1,np.minimum(s/max(a,1e-3) if a else 1,(1-s)/max(b,1e-3) if b else 1));v=np.sqrt(np.clip(v,.02,1))*(1+.13*np.sin(s*L/37+q[0,0])+.09*np.sin(s*L/13+q[0,1]))*w/2
    c.drawPath(poly(np.concatenate([q+nn*v[:,None],(q-nn*v[:,None])[::-1]])),mal(col))
def skrav(c,klip,x0,y0,x1,y1,vink,trin,w=5,col=V,fra=0.,til=1.,seed=0,bue=0.):
    """parallelle korte streger inden for klip (blade, stof, skygge)"""
    c.save();c.clipPath(klip,doAntiAlias=True) if klip is not None else None;r=np.random.default_rng(seed);ca,sa=math.cos(vink),math.sin(vink);cx,cy=(x0+x1)/2,(y0+y1)/2;D=math.hypot(x1-x0,y1-y0)/2
    for v in np.arange(-D,D,trin):
        v+=r.uniform(-.2,.2)*trin;a=mix(-D,D,fra)+r.uniform(-.06,.06)*D;b=mix(-D,D,til)+r.uniform(-.1,.1)*D;m=(a+b)/2
        penst(c,[(cx+ca*q-sa*(v+z),cy+sa*q+ca*(v+z)) for q,z in((a,0),(m,bue),(b,0))],w*r.uniform(.8,1.2),col,.25,.35,8)
    c.restore()
# ---------------------------------------------------------------- billeder (coverets dele)
SM=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear);_d={};INFO=json.load(open(KS+'/dele/info.json')) if os.path.exists(KS+'/dele/info.json') else {}
def fra(a): return skia.Image.fromarray(np.ascontiguousarray(a),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType).withDefaultMipmaps()
def rum():
    if 'rum' not in _d: a=cv2.imread(KS+'/dele/rum.png');_d['rum']=fra(np.dstack([a[...,2],a[...,1],a[...,0]*0,np.full(a.shape[:2],255,np.uint8)]))
    return _d['rum']
def del_(n,neg=False):
    if (n,neg) not in _d:
        a=cv2.imread(KS+'/dele/%s.png'%n,-1);w,v,al=a[...,2].copy(),a[...,1],a[...,3]
        if neg=='lin': al=cv2.min(w,al)
        elif neg: w=np.where(v>127,0,255-w).astype(np.uint8)
        _d[n,neg]=fra(np.dstack([w,v,w*0,al]))
    return _d[n,neg]
def saet(c,n,x,y,s=1.,rot=0.,sp=False,neg=False,fl=None):
    """laegger en del med drejepunktet i (x,y)"""
    i=INFO[n];c.save();c.translate(x,y);c.rotate(rot);c.scale(-s if sp else s,s)
    if fl: c.skew(*fl)
    c.drawImage(del_(n,neg),i['x']-i['px'],i['y']-i['py'],SM);c.restore()
# ---------------------------------------------------------------- blaek og farve
_y,_x=np.mgrid[0:H,0:W].astype(np.float32);_r=np.random.default_rng(5)
def _stoej(s,g): a=_r.normal(size=(int(H/s)+3,int(W/s)+3)).astype(np.float32);a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC);return a/a.std()*g
FELT=[cv2.convertMaps(_x+_stoej(46,1.5)+_stoej(9,.62),_y+_stoej(46,1.5)+_stoej(9,.62),cv2.CV_16SC2) for _ in range(4)]
_u=np.arange(256)/255.;KANT=(np.clip((_u-.36)/.30,0,1)**1*255).astype(np.uint8)
TRYK=np.clip(1+_stoej(3,.010)+_stoej(70,.016),.9,1.1).astype(np.float32)
KORN=[_stoej(1.6,1.9)[...,None] for _ in range(4)]
def blaek(a,t):
    """a = billede i farvekode (HxWx4). Giver faerdigt BGR-billede"""
    m=cv2.remap(cv2.merge([a[...,0],a[...,1]]),*FELT[int(t*6)%4],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=cv2.GaussianBlur(m,(0,0),1.25);h,v=cv2.split(cv2.LUT(m,KANT))
    h=h.astype(np.float32)/255;v=v.astype(np.float32)/255;h=np.minimum(h,1-v)
    if v.max()>0:
        s=cv2.resize(v,(W//4,H//4),interpolation=cv2.INTER_AREA);s=cv2.resize(cv2.GaussianBlur(s,(0,0),4.5),(W,H));k=np.clip((s-.55)*2.6,0,1)[...,None]
        vf=FVD+(FV-FVD)*k
    else: vf=FV
    o=FB*(1-h-v)[...,None]+FH*h[...,None]+vf*v[...,None];return o*TRYK[...,None]+KORN[int(t*30)%4]
def ny(): s=skia.Surface(W,H);s.getCanvas().clear(F(B));return s
def arr(s): return s.toarray(colorType=skia.kRGBA_8888_ColorType)
def som(a): return skia.Image.fromarray(np.ascontiguousarray(a),skia.kRGBA_8888_ColorType)
def kam(c,z=1.,x=W/2,y=H/2,rot=0.,dx=0.,dy=0.):
    """kameraet: punktet (x,y) staar midt i billedet, zoom z"""
    c.translate(W/2+dx,H/2+dy);c.rotate(rot);c.scale(z,z);c.translate(-x,-y)
# ---------------------------------------------------------------- skrift, der fyldes med vin
_f={}
def font(n,s):
    if n not in _f: _f[n]=skia.Typeface.MakeFromFile(FT+n+'.ttf')
    f=skia.Font(_f[n],s);f.setHinting(skia.FontHinting.kNone);f.setSubpixel(True);return f
def bred(o,s,n='londrina-solid-900',m=0.): f=font(n,s);return f.measureText(o)+m*s*(len(o)-1)
def glyffer(o,s,n='londrina-solid-900',m=0.,ro=1.):
    f=font(n,s);x=0;U=[];r=np.random.default_rng(sum(ord(q)*(i+3) for i,q in enumerate(o)))
    for q in o:
        p=f.getPath(f.unicharToGlyph(ord(q)));w=f.measureText(q)
        if p is not None: M=skia.Matrix();M.setRotate(float(r.uniform(-2.2,2.2))*ro,w/2,-s*.35);M.postTranslate(x,float(r.uniform(-.018,.018))*s*ro);G=skia.Path();p.transform(M,G);U.append(G)
        x+=w+m*s
    return U
def ord_(c,o,x,y,s,til='hvid',n='londrina-solid-900',m=0.,rand=True,vin=None,t=0.,ro=1.,kw=None):
    """ét ord med grundlinjen i (x,y). til: hvid | blaa | tom (kun kant) | tomblaa | vin; vin = hvor fuldt ordet er (0-1)"""
    G=glyffer(o,s,n,m,ro);c.save();c.translate(x,y);kw=kw or max(4.2,s*.028)
    lys=til in('hvid','tom','vin')
    if rand:
        for g in G: c.drawPath(g,mal(B if lys else V,kw*2+max(9,s*.085)))
    if til in('hvid','blaa'):
        for g in G: c.drawPath(g,mal(V if lys else B))
    else:
        k=V if lys else B
        for g in G: c.drawPath(g,mal(k,kw*2));
        for g in G: c.drawPath(g,mal(B if lys else V))
        if vin:
            for g in G:
                b=g.getBounds();yy=mix(b.bottom()+3,min(b.top(),-s*.62)-6,vin);q=[(X,yy+math.sin(X*.045+t*9)*s*.022*(1-vin*.7)) for X in np.arange(b.left()-6,b.right()+7,6)];c.save();c.clipPath(g,doAntiAlias=True);c.drawPath(poly(q+[(b.right()+7,b.bottom()+9),(b.left()-7,b.bottom()+9)]),mal(R));c.restore()
    c.restore()
def skr(c,o,x,y,s,col=V,n='londrina-solid-400',just=.5,m=0.,rand=None):
    """lille skrift paa tingene"""
    x-=bred(o,s,n,m)*just;c.save();c.translate(x,y)
    for g in glyffer(o,s,n,m,.5):
        if rand is not None: c.drawPath(g,mal(rand,s*.2))
        c.drawPath(g,mal(col))
    c.restore()

# ---------------------------------------------------------------- teksten: sider med raekker
L_={l['k']:l for l in json.load(open(KS+'/lyd/ordtider.json'))}
L_['nedtaar']=dict(k='nedtaar',ord=L_['ned']['ord']+L_['taar']['ord'],slut=L_['taar']['slut'])       # 'ned' og 'saa' ligger 0,14 s fra hinanden: samme side, saa ordet naar at blive set
def T(k,i): return L_[k]['ord'][i][1]
# (linje, [(ord-numre, stoerrelse)], ord der fyldes med vin)
SIDER=[('disk',[([0],100),([1],236),([2,3],138)],()),('vand',[([0,1],108),([2],246),([3,4],130)],()),
('vin',[([0],96),([1],256),([2,3],110),([4],236)],(1,4)),('lige',[([0,1,2],170),([3],90),([4],236)],()),
('pille',[([0,1],110),([2],290),([3,4],160)],()),('pille',[([5,6],110),([7,8],236)],()),
('nedtaar',[([0,1,2,3],120),([4,5,6],220),([7,8,9],120)],()),('nedtaar',[([10,11],280)],(10,11)),('nedtaar',[([12],250)],(12,)),
('sagde',[([0,1],130),([2,3],120),([4],270)],()),('sagde',[([5,6,7],130),([8],270)],()),
('flaske',[([0,1],110),([2],270)],()),('flaske',[([3,4],168),([5],250)],()),('flaske',[([6],110)],()),
('gud',[([0],150),([1],360)],()),('gud',[([2,3,4],120),([5],270),([6,7],160)],()),('gud',[([8],110),([9],270)],()),
('scene',[([0,1],110),([2],270),([3,4,5],140)],()),('scene',[([6,7],110),([8],236),([9],270)],(9,)),
('fod',[([0,1],110),([2],200),([3],290)],(3,)),('fod',[([4,5],120),([6],280)],()),
('kiste',[([0,1],110),([2],200),([3],290)],(3,)),('kiste',[([4,5],120),([6],330)],()),
('lad1',[([0,1,2,3],120),([4,5],270)],()),('lad1',[([6],250)],()),
('lad2',[([0,1,2],120),([3,4],270)],()),('lad2',[([5,6],110),([7,8],250)],(7,8)),
('lad3',[([0,1],110),([2,3,4],170)],()),('lad3',[([5],250)],()),
('skrue',[([0,1],96),([2],222),([3,4],200)],()),('hoved',[([0,1],110),([2],290)],()),('hoved',[([3,4],120),([5],270)],())]
_s=[]
for n,(k,rk,vi) in enumerate(SIDER):
    o=L_[k]['ord'];i0=min(q for r,_ in rk for q in r);i1=max(q for r,_ in rk for q in r);t0=o[i0][1];nx=(o[i1+1][1] if i1+1<len(o) else None);e=nx-.03 if nx else L_[k]['slut']+.75
    if n+1<len(SIDER): b=SIDER[n+1];e=min(e,L_[b[0]]['ord'][min(q for r,_ in b[1] for q in r)][1]-.03)
    R_=[];y=196
    for r,z in rk:
        W_=[(o[q][0].upper() if z>=190 else o[q][0]) for q in r];m=.0 if z>=190 else .01;br=[bred(w,z,m=m) for w in W_];g=z*.26;tb=sum(br)+g*(len(br)-1);f=min(1.,948/tb);z*=f;y+=z*(.80+(.19 if any('Å' in w for w in W_) and y>200 else 0));x=540-tb*f/2
        for q,w,b_ in zip(r,W_,br): R_.append((w,x,y,z,o[q][1],q in vi,m,b_*f));x+=(b_+g)*f
        y+=26
    _s.append(dict(k=k,a=max(t0-.13,_s[-1]['b'] if _s else -9),b=min(e,TOT),ord=R_,y1=y))              # aldrig to sider oven i hinanden
def tekst(c,t,farve='hvid',spring=(),dy=0.,rot=None):
    """tegner den side, der er i gang. farve = grundens modsaetning: hvid skrift paa moerkt, blaa paa lyst"""
    for S in _s:
        if not S['a']<=t<S['b'] or S['k'] in spring: continue
        inn=gl(t,S['a'],S['a']+.12);ude=gl(t,S['b']-.07,S['b']);c.save();c.translate(0,dy)
        rot=180*fj(t-T('hoved',5)+.03,12,14) if S['k']=='hoved' and S['ord'][-1][0]=='HOVEDET' else None        # hele ordet vender paa hovedet
        if rot: c.translate(540,(196+S['y1'])/2);c.rotate(rot);c.translate(-540,-(196+S['y1'])/2)
        for n,(w,x,y,z,t0,vi,m,br) in enumerate(S['ord']):
            u=t-t0;c.save();p=1.
            if u<0: p=.9+.1*inn
            elif u<.35: p=1+min(.34,max(.03,1044/br-1))*math.exp(-13*u)*math.cos(u*21)
            if u>.35: p*=1+.022*puls(t,8)
            p*=1-ude*.5;hx,hy=x+br/2,y-z*.36;c.translate(hx,hy);c.scale(p,p*(1-.85*ude));c.rotate(2.2*math.exp(-9*max(u,0))*(-1)**n if u>=0 else 0);c.translate(-hx,-hy)
            if u<0: ord_(c,w,x,y,z,'tom' if farve=='hvid' else 'tomblaa',m=m,kw=max(2.6,z*.012))
            elif vi: ord_(c,w,x,y,z,'vin' if farve=='hvid' else 'vinblaa',m=m,vin=ud(u/.42,2.2),t=t,kw=max(3.6,z*.020))
            else: ord_(c,w,x,y,z,farve,m=m)
            c.restore()
        c.restore()
