"""Alle piñataerne, skiltene og portraetterne. Hver ting bliver foerst bygget, naar en scene skal bruge den."""
from fest import *
RB=('#ff2f8e','#ff7a1a','#ffc91f','#27c24c','#10b8c9','#7a3cf0'); RB2=('#10b8c9','#ffffff','#ff2f8e','#ffc91f'); RB3=('#ff4d2e','#ffc91f','#1f6fe8','#ffffff'); FED='titan-one'
_c=functools.lru_cache(None)
def _omr(w,h,f): return lav(w,h,f)[...,3]
@_c
def edderkop():
    def g(c):
        ikon(c,'spider',430,470,820,skift={'#635994':'#221d30'}); 
        for s in (1,-1): p=skia.Path(); p.moveTo(430,560); p.lineTo(430-62,560+s*92); p.lineTo(430+62,560+s*92); p.close(); c.drawPath(p,pn('#e8122a'))
        ikon(c,'crown',430,118,300)
        for i in range(11): a=pi*(.12+.76*i/10); c.drawCircle(430-math.cos(a)*150,250+math.sin(a)*76,17,pn('#f6efe2'))
    return form(860,900,g,D=120,pude=34,strim=6.2,raekke=15.5).knus(22,4,(0,60))
@_c
def naal(): return form(520,740,lambda c:logo(c,'google-maps',260,370,500,skygge=None),D=120,pude=0).knus(14,5)
@_c
def doer():
    def g(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(4,4,512,872),26,26,pn('#f6efe2')); c.drawRoundRect(skia.Rect.MakeXYWH(40,40,440,836),12,12,pn('#1f5fe0'))
        for x,y,h in ((74,80,300),(276,80,300),(74,440,380),(276,440,380)): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,170,h),12,12,pn('#103a9c')); c.drawRoundRect(skia.Rect.MakeXYWH(x+22,y+22,126,h-44),10,10,pn('#2f74f2'))
        c.drawCircle(440,470,27,pn('#ffc91f'))
    return form(520,880,g,D=90,pude=0).knus(20,7,(0,-60))
@_c
def tango(): 
    a=cv2.imread(os.path.join(ROD,'net2','tango.png'))[...,::-1].astype(f32)/255; b=cv2.resize(a,(620,620),interpolation=cv2.INTER_AREA); m=lav(620,620,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(6,6,608,608),138,138,pn()))[...,3:]; return Form(np.dstack([b,m]),D=100).knus(16,5)
@_c
def mobil():
    a=cv2.imread(os.path.join(ROD,'net2','tango.png'))[...,::-1].astype(f32)/255
    def g(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(4,4,512,952),84,84,pn('#23202c')); c.drawRoundRect(skia.Rect.MakeXYWH(34,34,452,892),58,58,pn('#ffffff')); c.drawRoundRect(skia.Rect.MakeXYWH(190,52,140,34),17,17,pn('#23202c')); im=skia.Image.fromarray(np.dstack([(a*255).astype(np.uint8),np.full(a.shape[:2],255,np.uint8)]).copy(),colorType=skia.kRGBA_8888_ColorType); c.drawImageRect(im,skia.Rect.MakeXYWH(40,150,440,440),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        for x,f in ((150,'#f0283c'),(370,'#22c04a')): c.drawCircle(x,770,82,pn(f)); ikon(c,'telephone-receiver',x,770,88,skift={'#f8312f':'#ffffff','#ca0b4a':'#ffffff','#bb1d80':'#ffffff','#f92f60':'#ffffff'})
    return form(520,960,g,D=80,strim=6.,raekke=15).knus(18,6)
@_c
def whatsapp(): return form(640,640,lambda c:logo(c,'whatsapp',320,320,620,skygge=None),D=100).knus(18,3,(60,40))
@_c
def bil():
    import bil as b; im=lav(1100,470,lambda c:b.tegn(c,'flad' if 'flad' in getattr(b,'MAT',()) else 'papir',550,440,1060,visning='side',gulv=False,sloer=1,lak='#d8106f'),1.); im=im.copy(); im[...,3]=(im[...,3]>.6); return Form(im,D=150,strim=6.,raekke=14).knus(20,6)
@_c
def fly():
    def g(c):
        p=skia.Path(); p.moveTo(30,250); p.cubicTo(60,170,150,150,260,150); p.lineTo(830,150); p.lineTo(930,20); p.lineTo(1010,20); p.lineTo(985,170); p.cubicTo(985,250,900,300,760,310); p.lineTo(200,320); p.cubicTo(100,318,40,300,30,250); p.close(); c.drawPath(p,pn('#f4f1ea')); c.save(); c.clipPath(p,True); c.drawRect(skia.Rect.MakeXYWH(800,0,240,150),pn('#1a2fa0')); c.drawRect(skia.Rect.MakeXYWH(0,262,1100,18),pn('#1a2fa0')); c.restore()
        p=skia.Path(); p.moveTo(70,205); p.lineTo(140,175); p.lineTo(150,212); p.lineTo(62,226); p.close(); c.drawPath(p,pn('#28324a')); [c.drawRoundRect(skia.Rect.MakeXYWH(210+i*50,188,26,36),9,9,pn('#3aa0e8')) for i in range(12)]
        p=skia.Path(); p.moveTo(420,250); p.lineTo(640,250); p.lineTo(800,420); p.lineTo(700,420); p.close(); c.drawPath(p,pn('#c9cdd6')); c.drawRoundRect(skia.Rect.MakeXYWH(440,318,150,66),30,30,pn('#e4342a'))
    f=form(1040,430,g,D=120,strim=6.,raekke=14); return f.knus(18,6)
@_c
def papegoeje(): return form(700,760,lambda c:ikon(c,'parrot',350,380,740),D=120,pude=26,strim=6.2,raekke=15.5).knus(18,6)
@_c
def kuffert(): return form(560,780,lambda c:ikon(c,'luggage',280,390,790,skift={'#212121':'#33303f'}),D=170,pude=0).knus(18,6)
@_c
def hus(): return form(900,860,lambda c:ikon(c,'house',450,430,900,skift={'#f3ad61':'#ffc91f','#f4c17e':'#ffc91f','#f8312f':'#e8203a'}),D=150,pude=0,strim=6.2,raekke=15.5).knus(20,6)
@_c
def skoert():
    def g(c):
        p=skia.Path(); p.moveTo(170,20); p.lineTo(530,20); p.cubicTo(590,160,650,380,690,600); p.lineTo(10,600); p.cubicTo(50,380,110,160,170,20); p.close(); c.drawPath(p,pn())
    f=lambda c:(c.drawRect(skia.Rect.MakeXYWH(0,0,700,76),pn()))
    im=lav(700,620,g); ov=lav(700,620,f)[...,3]; im[:76,:,:3]=np.array(_h('#ffc21c')); return Form(im,D=210,pude=24,baand=('#d8106f','#ff7a1a','#ffc91f','#e8203a'),bh=3,over=ov,lang=2.5).knus(16,5)
def ordform(s,f='#ff2f8e',px=430,D=120,skrift=FED,f2=None,**k):
    """et bogstav (eller et kort ord) som piñata. f2 = en stribe i en anden farve"""
    return _ordform(s,f,px,D,skrift,f2,tuple(sorted(k.items())))
@_c
def _ordform(s,f,px,D,skrift,f2,k):
    p,_w=sti(s,skrift,px); b=p.computeTightBounds(); w,h=int(b.width()+24),int(b.height()+24)
    def g(c): c.translate(12-b.left(),12-b.top()); c.drawPath(p,pn(f))
    im=lav(w,h,g)
    if f2:
        r=k_=dict(k).get('raekke',17.); y=np.arange(h)/r; q=(np.floor(y/2.)%4==2)
        im[q,:,:3]=np.array(_h(f2))
    return Form(im,D=D,**dict(k)).knus(9,4)
@_c
def spoerg(): 
    p,_w=sti('?',FED,900); b=p.computeTightBounds(); w,h=int(b.width()+30),int(b.height()+30); return Form(lav(w,h,lambda c:(c.translate(15-b.left(),15-b.top()),c.drawPath(p,pn()))),D=150,baand=RB,bh=2).knus(16,5,(0,-100))
@_c
def tommel():
    def g(c): c.drawCircle(330,330,322,pn('#0866ff')); ikon(c,'thumbs-up',330,322,470,skift={'#ffc83d':'#ffffff','#d67d00':'#9fc4ff'})
    return form(660,660,g,D=110).knus(18,5)
@_c
def oejne(): return form(820,660,lambda c:(c.drawOval(skia.Rect.MakeXYWH(6,8,412,644),pn('#ffffff')),c.drawOval(skia.Rect.MakeXYWH(402,8,412,644),pn('#ffffff'))),D=120,pude=60).knus(18,5)
@_c
def pupil(): return form(170,260,lambda c:(c.drawOval(skia.Rect.MakeXYWH(4,4,162,252),pn('#2b1a3c')),c.drawOval(skia.Rect.MakeXYWH(78,40,50,60),pn('#ffffff'))),D=60,pude=20,strim=6.,raekke=14)
@_c
def chili(): return form(700,760,lambda c:ikon(c,'hot-pepper',350,380,760),D=130,pude=46).knus(18,5)
@_c
def solen(): return form(820,820,lambda c:ikon(c,'sun-with-face',410,410,860),D=120,pude=26).knus(20,5)
@_c
def salsaglas():
    def g(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(30,120,500,600),70,70,pn('#d0201c')); r=np.random.default_rng(4)
        for i in range(46): x,y=r.uniform(60,500),r.uniform(150,690); c.save(); c.translate(x,y); c.rotate(r.uniform(0,180)); c.drawRoundRect(skia.Rect.MakeXYWH(-24,-13,48,26),9,9,pn(('#ff6a2a','#8f0f12','#2f9e44','#ffb02e')[i%4])); c.restore()
        c.drawRoundRect(skia.Rect.MakeXYWH(56,20,448,112),22,22,pn('#23743a')); c.drawRect(skia.Rect.MakeXYWH(56,86,448,16),pn('#f4f1ea'))
    return form(560,740,g,D=200,pude=40).knus(20,6)
@_c
def lama(): return form(760,780,lambda c:ikon(c,'llama',380,390,800),D=140,pude=24,baand=RB,bh=2,over=_omr(760,780,lambda c:(c.drawCircle(166,196,19,pn())))).knus(18,4) if False else _dyr('llama',760,780,800,RB,(163,197))
@_c
def aesel():
    w,h=820,800; a=lav(w,h,lambda c:ikon(c,'pinata',w/2,h/2,800,'game-icons'))[...,3]; a[:int(h*.33),int(w*.30):int(w*.455)]=0; K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)); m=cv2.morphologyEx((np.pad(a,80)>.5).astype(np.uint8),cv2.MORPH_CLOSE,K)[80:-80,80:-80].astype(f32); m=(cv2.GaussianBlur(m,(0,0),5)>.5).astype(f32); x,y=632,150; ov=_omr(w,h,lambda c:c.drawCircle(x,y,26,pn())); q=lav(w,h,lambda c:(c.drawCircle(x,y,28,pn('#ffffff')),c.drawCircle(x+5,y+3,15,pn('#1c1826')))); im=np.dstack([np.where(ov[...,None]>.5,q[...,:3],0),m]).astype(f32); return Form(im,D=140,pude=24,baand=RB2,bh=2,over=ov,strim=6.2,raekke=15.5).knus(18,4)
def _dyr(n,w,h,b,baand,oeje,spejl=False,saml='fluent-emoji-flat'):
    def g(c): 
        if spejl: c.translate(w,0); c.scale(-1,1)
        ikon(c,n,w/2,h/2,b,saml)
    im=lav(w,h,g); x,y=oeje; ov=_omr(w,h,lambda c:c.drawCircle(x,y,25,pn())); q=lav(w,h,lambda c:(c.drawCircle(x,y,27,pn('#ffffff')),c.drawCircle(x-5,y+3,15,pn('#1c1826')))); im[...,:3]=np.where(ov[...,None]>.5,q[...,:3],im[...,:3]); return Form(im,D=140,pude=24,baand=baand,bh=2,over=ov,strim=6.2,raekke=15.5).knus(18,4)
@_c
def oe(bid=0):
    B=((560,300,130),(690,470,120),(250,330,125),(150,640,120))
    def g(c):
        ikon(c,'desert-island',400,400,800); q=pn(); q.setBlendMode(skia.BlendMode.kClear)
        for x,y,r in B[:bid]: [c.drawCircle(x+r*.62*math.cos(a),y+r*.62*math.sin(a),r*.48,q) for a in np.arange(9)*2*pi/9]; c.drawCircle(x,y,r*.75,q)
    return form(800,800,g,D=150,pude=30,strim=6.2,raekke=15.5).knus(20,5)
@_c
def lam(): return form(820,820,lambda c:ikon(c,'ewe',410,410,860,'noto'),D=150,pude=40,strim=6.2,raekke=15.5).knus(20,5)
@_c
def flaske():
    def g(c):
        p=skia.Path(); p.moveTo(150,20); p.lineTo(250,20); p.lineTo(256,230); p.cubicTo(262,320,372,360,376,500); p.lineTo(376,900); p.cubicTo(376,935,350,940,330,940); p.lineTo(70,940); p.cubicTo(50,940,24,935,24,900); p.lineTo(24,500); p.cubicTo(28,360,138,320,144,230); p.close(); c.drawPath(p,pn('#0c4a2c')); c.save(); c.clipPath(p,True); c.drawRect(skia.Rect.MakeXYWH(0,0,400,262),pn('#f2b81c')); c.drawRect(skia.Rect.MakeXYWH(0,262,400,18),pn('#a8121c')); c.drawRect(skia.Rect.MakeXYWH(0,560,400,250),pn('#f6efe2')); c.drawRect(skia.Rect.MakeXYWH(0,560,400,15),pn('#d8a21a')); c.drawRect(skia.Rect.MakeXYWH(0,795,400,15),pn('#d8a21a')); c.restore()
    return form(400,960,g,D=150,pude=50).knus(18,5)
@_c
def sans(i):
    n=('eye','ear','nose','mouth','hand-with-fingers-splayed')[i]; return form(300,300,lambda c:ikon(c,n,150,150,296),D=70,pude=18,strim=5.6,raekke=13).knus(9,5)
@_c
def haand(): return form(840,700,lambda c:(c.translate(840,0),c.scale(-1,1),ikon(c,'rightwards-hand',420,350,860)),D=130,pude=26,strim=6.2,raekke=15.5).knus(20,5)
@_c
def hjerte(): return form(420,400,lambda c:ikon(c,'red-heart',210,200,440),D=100,pude=34,strim=6.,raekke=14.5).knus(12,5)
@_c
def plus(): return form(400,400,lambda c:(c.drawCircle(200,200,192,pn('#16b0d8')),c.drawRoundRect(skia.Rect.MakeXYWH(168,84,64,232),16,16,pn('#ffffff')),c.drawRoundRect(skia.Rect.MakeXYWH(84,168,232,64),16,16,pn('#ffffff'))),D=90,strim=6.,raekke=14.5).knus(12,5)
@_c
def boble():
    def g(c): c.drawRoundRect(skia.Rect.MakeXYWH(10,20,400,280),110,110,pn('#27c24c')); p=skia.Path(); p.moveTo(90,270); p.lineTo(60,390); p.lineTo(210,290); p.close(); c.drawPath(p,pn('#27c24c')); [c.drawCircle(110+i*100,160,33,pn('#ffffff')) for i in range(3)]
    return form(420,400,g,D=90,strim=6.,raekke=14.5).knus(12,5)
# ---------- portraetterne: papirflag i tre lag (baggrund, lys, mellemtone), navnet forneden
POR=dict(kesi=('#1348dc','#9cc4ff','#4a86f5',(330,420,.92)),sivas=('#6a1fd0','#d9b8ff','#9a55ee',(330,430,.92)),gilli=('#d2470a','#ffd2a1','#ff8a3a',(330,430,.92)))
UDS=dict(kesi=(.125,.0,.80),sivas=(.17,.03,.70),gilli=(.205,-.012,.47))                  # venstre, top, bredde af udsnittet (andel af billedets bredde)
class Portraet(Flag):
    B,H_=620,900
    def __init__(s,navn,skrift=STEN):
        F,Fl,Fm,_q=POR[navn]; Flag.__init__(s,'',F,150,hoej=s.H_,b=s.B,m=30,moe=1,seed=len(navn),top=30); a=cv2.imread(os.path.join(ROD,'por',navn+'_fri.png'),-1).astype(f32)/255; w0=a.shape[1]; x0,y0,br=UDS[navn]; bw,bh=520,600; x0,y0=int(x0*w0),int(y0*w0); bb=int(br*w0); hh=int(bb*bh/bw); q=np.zeros((hh,bb,4),f32); yy=max(0,-y0); z=a[max(0,y0):y0+hh,x0:x0+bb]; q[yy:yy+z.shape[0],:z.shape[1]]=z; w_,h_=int(bw*SK),int(bh*SK); al=cv2.resize(q[...,3],(w_,h_),interpolation=cv2.INTER_AREA); g=(q[...,:3]*np.array([.114,.587,.299],f32)).sum(2); g=cv2.resize(g,(w_,h_),interpolation=cv2.INTER_AREA); g8=(np.clip(g,0,1)*255).astype(np.uint8); g8=cv2.createCLAHE(2.2,(4,4)).apply(g8) if navn!='gilli' else (255*(g8/255.)**.6).astype(np.uint8); g8=cv2.bilateralFilter(g8,0,38,5*SK+1); g=cv2.GaussianBlur(g8.astype(f32)/255,(0,0),1.6*SK+.2); m=al>.5
        t1,t2=(.40,.72) if navn=='kesi' else np.percentile(g[m],[42,68]) if navn=='sivas' else (.36,.615)
        def rens(M,s_=1.5,mi=70): 
            M=cv2.GaussianBlur(M.astype(f32),(0,0),2.*SK+.2)>.5; n,L,st,_c2=cv2.connectedComponentsWithStats(M.astype(np.uint8)); ok=np.zeros(n,bool); ok[1:]=st[1:,4]>mi*SK*SK; return ok[L]
        kant=max(1,int(round(1.7*SK))); K=np.ones((2*kant+1,)*2,np.uint8); lys=rens(m&(g>t2)); mel=rens(m&(g>t1)&~lys); bg=rens(~m,mi=260); blod=lambda M:cv2.GaussianBlur(cv2.erode(M.astype(np.uint8),K).astype(f32),(0,0),.7*SK+.15)
        lag_=[blod(bg),blod(lys),blod(mel)]; X,Y=int((s.B-bw)/2*SK),int(56*SK); cov=np.zeros_like(s.a); idx=np.zeros(s.a.shape,np.uint8); hj=lav(bw,bh,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(2,2,bw-4,bh-4),26,26,pn()),SK)[...,3][:h_,:w_]
        for i,M in enumerate(lag_): M=M*hj; z=cov[Y:Y+h_,X:X+w_]; j=M>z; idx[Y:Y+h_,X:X+w_][j]=i; z[:]=np.maximum(z,M)
        fs=170; tx=navn.upper(); 
        while bred(tx,skrift,fs,4.)>s.B-110: fs-=2
        p,tw=sti(tx,skrift,fs,4.); q=lav(s.B,s.H_,lambda c:(c.translate((s.B-tw)/2,H_y:=0) if False else c.translate((s.B-tw)/2,800),c.drawPath(p,pn())),SK)[...,3][:s.a.shape[0],:s.a.shape[1]]; j=q>cov; idx[j]=3; cov=np.maximum(cov,q); s.cov,s.idx=cov,idx; s.n=4; k=cv2.GaussianBlur(cov,(0,0),1.1*SK+.3); s.rids=np.clip(4*k*(1-k),0,1)**2.2; s.sprite=[]
        for i in range(4): M=cov*(idx==i); ys,xs=np.nonzero(M>.4); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; s.sprite.append((np.dstack([np.zeros((y1-y0,x1-x0,3),f32),M[y0:y1,x0:x1]]).astype(f32),(x0+x1)/2/SK,(y0+y1)/2/SK))
        s.s_=np.ascontiguousarray(np.dstack([s.L,s.a,s.cov,s.rids]).astype(f32)); s.glo=[(1.9,1.72,1.36),tuple(np.array(hexf(Fl))*1.5),tuple(np.array(hexf(Fm))*1.25),(1.9,1.72,1.36)]; s.visk=[0.,.30,.30,0.]; s.bliver=(1,2)
    def vis(s,I,x,y,t,tider,lys=None,**k): return s.tegn(I,x,y,t,list(tider),lys,glo=s.glo,**k)
@_c
def portraet(n): return Portraet(n)
# ---------- skilte af pap (sprites, der haenger og drejer)
@_c
def papskilt(w,h,f,sk=1.3): return Sprite(lav(w,h,f,sk),w)
__all__=[n for n in dir() if not n.startswith('__')]
