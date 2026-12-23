from studio import *
from ting1 import G, sm
import skia
SKI=os.environ.get('SKI',os.path.join(HER,'..','..','.claude','skills','lyrik-videos-dk','template','ting')); sys.path.insert(0,SKI); sys.path.insert(0,SKI+'/..')
import maerker as M
D=math.radians
def tx(w,h,f,sk=1.,bund=None):
    S=skia.Surface(int(round(w*sk)),int(round(h*sk))); c=S.getCanvas(); c.clear(0 if bund is None else skia.Color(*[int(q*255) for q in bund])); c.scale(sk,sk); f(c); return S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType).astype(np.float32)/255
def P(c=(0,0,0),a=1.,b=0.,blur=0.):
    p=skia.Paint(AntiAlias=True); p.setColor4f(skia.Color4f(*[float(q) for q in c],float(a)))
    if b: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(b); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
TTF={}
def fo(n,s):
    if n not in TTF: TTF[n]=skia.Typeface.MakeFromFile(next(f for f in (os.path.join(HER,'..','kode','ttf',n+'.ttf'),SKI+'/ttf/'+n+'.ttf') if os.path.exists(f)))
    q=skia.Font(TTF[n],s); q.setSubpixel(True); return q
def T(c,t,x,y,n,s,p,maks=None):
    f=fo(n,s); w=f.measureText(t)
    if maks and w>maks: s*=maks/w; f=fo(n,s); w=f.measureText(t)
    c.drawString(t,x-w/2,y,f,p)
def LG(c,n,x,y,b,farve=None): M.logo(c,n,x,y,b,farve=farve,skygge=None)
def lig(o,z,rz=0.,y=0.):
    """laegger en drejet form ned langs +Y"""
    o.rotation_euler=(-math.pi/2,0,0); o.location=(0,y,z); return o
def etiket(r,y0,y1,v,m,n=40,x=0,z=None):
    """maerkat rundt om en liggende cylinder (akse Y), v = halv vinkel i grader; oeverst paa billedet = y1"""
    a=np.linspace(-D(v),D(v),n); V=[];F=[];z=r if z is None else z
    for y in (y0,y1): V+=[(x+r*math.sin(q),y,z+r*math.cos(q)) for q in a]
    F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; me=bpy.data.meshes.new('e'); me.from_pydata(V,[],F); u=me.uv_layers.new()
    for p in me.polygons:
        for li,vi in zip(p.loop_indices,p.vertices): u.data[li].uv=((vi%n)/(n-1),vi//n)
    return ob(me,m)
def loft(S,m,n=96,luk=True):
    """tvaersnit langs Y: (y, halv bredde, halv hoejde, form: 2 = rund, 8 = firkant, z-midte)"""
    V=[];F=[]
    for y,a,b,e,zc in S:
        for i in range(n): t=2*math.pi*i/n; c,s=math.cos(t),math.sin(t); V.append((a*math.copysign(abs(c)**(2/e),c),y,zc+b*math.copysign(abs(s)**(2/e),s)))
    for j in range(len(S)-1): F+=[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for i in range(n)]
    if luk: F+=[tuple(range(n)),tuple(range((len(S)-1)*n+n-1,(len(S)-1)*n-1,-1))]
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); me.validate(); me.update(); return ob(me,m)
def blok(S,trin=6):
    """gloer mellem tvaersnit"""
    S=np.array(S,float); O=[]
    for i in range(len(S)-1):
        for k in range(trin): t=k/trin; O.append(tuple(S[i]*(1-t)+S[i+1]*t))
    O.append(tuple(S[-1])); return O
# ---------- glas og flasker
def _vinglas(v,vin):
    e=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(e); g=glas((.97,.985,.98)); ud=[(0,0),(3.3,0),(3.5,.08),(3.45,.2),(1.4,.5),(.5,1.1),(.36,2),(.34,6.2),(.5,7.2),(1.5,7.9),(3.1,9.2),(3.95,11.2),(4.1,13),(3.9,15.4),(3.45,18.4)]; ind=[(3.32,18.45),(3.24,18.3),(3.72,15.4),(3.92,13),(3.78,11.3),(2.95,9.45),(1.4,8.2),(0,8.0)]
    def glat(Q,n=8):
        from scipy.interpolate import PchipInterpolator as I; Q=np.array(Q,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; u=np.linspace(0,d[-1],len(Q)*n); return [tuple(q) for q in np.stack([np.clip(I(d,Q[:,0])(u),0,None),I(d,Q[:,1])(u)],1)]
    L=[dreje(glat(ud)+glat(ind),g)]
    if vin: L.append(dreje([(0,8.04),(1.38,8.24),(2.9,9.48),(3.72,11.34),(3.84,12.2),(3.86,12.6),(0,12.6)],mat((.30,.004,.012),.05,coat=.6)))
    for o in L: o.parent=e
    piv=3.5; a=D(v); e.rotation_euler=(0,a,0); hv=min(1.,v/90.); e.location=(-9.+piv-piv*math.cos(a),0,piv*math.sin(a)*1.0+.62*max(0,(v-60)/30)); e.rotation_euler=(0,a-D(1.6)*max(0,(v-60)/30),0)
    if v>80: kugle(1,mat((.30,.004,.012),.05,coat=.6),x=-9+13.2,z=.95,s=(3.4,1.9,.6))
    foto('vinglas%d'%v,30,9,36)
for v_,q_ in ((0,1),(34,1),(66,0),(90,0)): BYG['vinglas%d'%v_]=(lambda v=v_,q=q_:_vinglas(v,q))
@ting
def jd():
    g=glas((.98,.985,.97)); w=mat((.62,.17,.015),.04,trans=.55,ior=1.36); a=3.85
    def form(d): return blok([(-11.4+d,a-d-.35,a-d-.35,7,a),(-11.+d,a-d,a-d,9,a),(2.2,a-d,a-d,9,a),(3.6,a*.97-d,a*.97-d,7,a),(5.0,a*.78-d,a*.78-d,4,a),(6.1,1.9-d*.6,1.9-d*.6,2.6,a),(7.0,1.55-d*.6,1.55-d*.6,2.1,a),(9.4,1.45-d*.6,1.45-d*.6,2,a)],4)
    loft(form(0),g); loft(form(.42)[:-4],w); so=mat((.012,.012,.013),.32,coat=.3); loft(blok([(9.2,1.62,1.62,2,a),(9.35,1.7,1.7,2,a),(12.4,1.66,1.66,2,a),(12.6,1.5,1.5,2,a)],3),so); loft([(8.1,1.52,1.52,2,a),(9.3,1.55,1.55,2,a)],mat((.02,.02,.02),.4))
    def f(c):
        c.clear(skia.Color(14,14,15)); LG(c,'jack-daniels',340,275,640)
        for q,b in ((14,4),(24,1.6)): c.drawRoundRect(skia.Rect.MakeXYWH(q,q,680-2*q,940-2*q),16,16,P((.93,.92,.88),1,b))
        T(c,'Tennessee',340,640,'bevan',84,P((.95,.94,.9))); T(c,'WHISKEY',340,752,'alfa-slab-one',104,P((.95,.94,.9)),560); T(c,'70 cl    40% vol.',340,850,'archivo-900',34,P((.95,.94,.9)))
    plade(6.7,9.3,bmat(tx(680,940,f),.42,alfa=False),z=2*a+.02,y=-4.6); foto('jd',9,25.4,40)
@ting
def gin():
    g=glas((.10,.62,.30)); pr=[(0,0),(3.3,0),(3.65,.35),(3.62,1.2),(3.45,8.6),(3.62,8.9),(3.62,9.5),(3.4,9.8),(3.25,12.2),(2.7,14.2),(1.75,15.8),(1.35,16.8),(1.3,18.4)]; o=lig(dreje(pr+[(1.05,18.4),(1.05,16.6),(1.5,15.6),(2.4,14),(2.95,12),(3.1,1),(0,1)],g),3.65,y=-10.5); i=lig(dreje([(0,1.1),(3.05,1.1),(2.9,12),(2.4,13.9),(0,13.9)],mat((.03,.30,.13),.05,trans=.6)),3.65,y=-10.5)
    lig(dreje([(0,18.2),(1.5,18.2),(1.55,18.4),(1.55,21.2),(1.4,21.4),(0,21.4)],mat((.72,.73,.74),.22,1.)),3.65,y=-10.5)
    def f(c): c.drawRoundRect(skia.Rect.MakeXYWH(4,4,892,812),30,30,P((.95,.93,.86))); c.drawRoundRect(skia.Rect.MakeXYWH(24,24,852,772),22,22,P((.55,.45,.22),1,4)); LG(c,'tanqueray',450,330,790); T(c,'LONDON DRY',450,650,'archivo-900',66,P((.09,.09,.09))); T(c,'GIN',450,742,'archivo-900',72,P((.09,.09,.09)))
    etiket(3.64,-9.2,-1.95,62,bmat(tx(900,820,f),.5,alfa=True),z=3.65); foto('gin',8.6,23.4,42)
@ting
def cola():
    pr=[(0,.35),(2.2,.35),(2.6,0),(2.75,.15),(3.3,1.1),(3.3,10.6),(2.75,11.7),(2.7,12.0),(2.55,12.0),(2.45,11.7),(0,11.7)]; o=lig(dreje(pr,mat((.80,.81,.82),.24,1.)),3.3,y=-6)
    def f(c): c.clear(skia.Color(196,8,18)); c.save(); c.translate(320,480); c.rotate(-90); LG(c,'coca-cola',0,0,800,farve='#ffffff'); c.restore()
    etiket(3.32,-4.95,4.65,96,bmat(np.asarray(tx(1240,960,lambda c:(c.clear(skia.Color(190,8,16)),c.save(),c.translate(620,480),c.rotate(-90),LG(c,'coca-cola',0,0,860,farve='#ffffff'),c.restore())),np.float32),.22,.35,alfa=False,coat=.5),z=3.3,n=90); foto('cola',7.4,13,46)
def _tumbler(navn,vaeske,m,skive=None,is_=3,seed=2,roer_=None):
    g=glas((.965,.985,.985)); dreje([(0,0),(3.6,0),(3.85,.2),(3.95,1),(4.25,9.4),(4.2,9.6),(4.02,9.6),(3.95,9.4),(3.68,1.5),(3.4,1.2),(0,1.2)],g); dreje([(0,1.22),(3.38,1.22),(3.66,1.55),(3.86,7.3),(3.9,7.5),(3.8,7.42),(0,7.42)],m); r=np.random.default_rng(seed); im=mat((.93,.97,1.),.10,trans=.82,ior=1.31,bump=(1.2,.35,.25))
    for i in range(is_):
        a=2*math.pi*i/max(1,is_)+.6; o=kasse(2.5,2.4,2.3,im,.42); o.location=(1.72*math.cos(a),1.72*math.sin(a),7.1+.25*r.random()); o.rotation_euler=(r.uniform(-.35,.35),r.uniform(-.35,.35),r.uniform(0,1.5))
    if skive:
        sk,pi_,ko=skive
        def f(c):
            c.drawCircle(300,300,292,P(sk)); c.drawCircle(300,300,266,P(pi_)); q=skia.Paint(AntiAlias=True)
            for i in range(9):
                c.save(); c.translate(300,300); c.rotate(i*40); p=skia.Path(); p.moveTo(0,-22); p.cubicTo(-30,-90,-88,-190,-76,-222); p.cubicTo(-50,-250,50,-250,76,-222); p.cubicTo(88,-190,30,-90,0,-22); c.drawPath(p,P(ko)); c.clipPath(p); rr=np.random.default_rng(i)
                for _ in range(26): x,y=rr.uniform(-80,80),rr.uniform(-240,-40); c.drawLine(x*.3,y+50,x,y,P(tuple(min(1,k*1.25+.04) for k in ko),.5,5))
                c.restore()
        t=tx(600,600,f); o=dreje([(0,-.22),(2.6,-.22),(2.72,-.1),(2.72,.1),(2.6,.22),(0,.22)],mat(tuple(q**2.2 for q in sk),.4)); o.location=(-1.5,1.6,8.75); o.rotation_euler=(.16,.10,.3); q=plade(5.3,5.3,bmat(t,.28,sss=.2),z=8.99,x=-1.5,y=1.6,rot=(.16,.10,.3))
    if roer_: o=roer([(2.6,-2.2,1.6),(3.0,-2.9,8),(4.9,-6.0,13.5)],.34,mat(roer_,.35))
    foto(navn,14,14,50)
@ting
def sjus(): _tumbler('sjus','cola',mat((.030,.007,.002),.05,coat=.8),((.98,.80,.06),(.99,.95,.72),(.96,.78,.14)),3,2,(.80,.02,.02))
@ting
def ginglas(): _tumbler('ginglas','gin',mat((.62,.80,.72),.03,trans=.85,ior=1.33),((.20,.52,.06),(.90,.95,.72),(.55,.76,.20)),3,5,(.02,.02,.02))
@ting
def juiceglas(): _tumbler('juiceglas','juice',mat((.95,.30,.008),.22,sss=.4,coat=.5),((.98,.45,.02),(1.,.86,.55),(.99,.52,.03)),2,7,(.92,.92,.90))
@ting
def caprisun():
    s=60; W_,H_=10,14.6; X,Y=np.meshgrid((np.arange(int(W_*s))+.5)/s-W_/2,H_/2-(np.arange(int(H_*s))+.5)/s); r=np.random.default_rng(3)
    def f(c):
        p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,H_*s)],[skia.Color(10,58,150),skia.Color(24,120,205),skia.Color(120,196,236)],[0,.45,1])); c.drawRect(skia.Rect.MakeWH(W_*s,H_*s),p)
        for i in range(24): a=2*math.pi*i/24; q=skia.Path(); q.moveTo(300,560); q.lineTo(300+900*math.cos(a),560+900*math.sin(a)); q.lineTo(300+900*math.cos(a+.12),560+900*math.sin(a+.12)); c.drawPath(q,P((1,1,1),.10))
        for x,y,R in ((180,640,120),(420,660,128),(300,560,132)):
            g=skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(x-35,y-40),R*1.35,[skia.Color(255,196,60),skia.Color(250,130,10),skia.Color(196,72,0)],[0,.6,1])); c.drawCircle(x,y,R,g)
        c.drawCircle(300,575,96,P((1,.93,.75)))
        for i in range(9): c.save(); c.translate(300,575); c.rotate(i*40); q=skia.Path(); q.moveTo(0,-8); q.cubicTo(-14,-34,-32,-66,-26,-80); q.cubicTo(-14,-90,14,-90,26,-80); q.cubicTo(32,-66,14,-34,0,-8); c.drawPath(q,P((1,.60,.08))); c.restore()
        for x,y,v in ((110,540,-40),(500,560,38)): c.save(); c.translate(x,y); c.rotate(v); q=skia.Path(); q.moveTo(0,60); q.cubicTo(-50,10,-30,-60,0,-90); q.cubicTo(30,-60,50,10,0,60); c.drawPath(q,P((.12,.52,.16))); c.drawLine(0,50,0,-78,P((.5,.8,.4),1,4)); c.restore()
        LG(c,'capri-sun',300,235,520); T(c,'ORANGE',300,358,'archivo-900',58,P((1,1,1)))
    t=tx(W_*s,H_*s,f); u=np.clip(1-np.abs(X)/(W_/2-.25),0,1); v=np.clip(1-np.abs(Y)/(H_/2-.75),0,1); Z=1.75*np.minimum(1,(u*1.35))**.55*np.minimum(1,(v*1.5))**.55; n1=G(r.standard_normal(X.shape),(26,9)); n1/=n1.std(); n2=G(r.standard_normal(X.shape),(8,16)); n2/=n2.std(); Z=G(Z,5)+(.035*n1+.014*n2)*(1-.55*np.minimum(u*2,1)*np.minimum(v*2,1))+.03*np.sin(Y*2*math.pi/.22)*(np.abs(Y)>H_/2-.7)+.30; m=np.ones_like(X); m[(np.abs(X)>W_/2-.02)]=0
    hoejde(Z,W_,bmat(t,.27,.40,alfa=False),None,2); roer([(2.9,4.6,2.0),(3.1,6.2,2.6),(3.9,10.2,3.4)],.27,mat((.97,.80,.05),.3)); foto('caprisun',11.2,21.4,46)
# ---------- roeg, piller, lyd
@ting
def askebaeger():
    em=mat((.004,.10,.045),.12,coat=1.); P0=[(0,0),(6.2,0),(6.9,.5),(7.1,2.1),(6.95,2.45),(5.5,2.5),(5.25,2.3),(4.9,.75),(4.4,.5),(0,.5)]; o=dreje(P0,em,160)
    for i in range(3): a=D(90+120*i); q=dreje([(0,-3),(.62,-3),(.62,3),(0,3)],None,24); q.rotation_euler=(math.pi/2,0,a+math.pi/2); q.location=(6.2*math.cos(a),6.2*math.sin(a),2.62); q.hide_render=True; b=o.modifiers.new('b','BOOLEAN'); b.object=q; b.operation='DIFFERENCE'; b.solver='EXACT'
    def f(c):
        for i in range(3): c.save(); c.translate(710,710); c.rotate(60+120*i); LG(c,'tuborg',0,-620,250); c.restore()
    plade(14.2,14.2,bmat(tx(1420,1420,f),.3),z=2.515); r=np.random.default_rng(1); s=40; n=int(9.6*s); X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); R=np.hypot(X,Y); q=G(r.standard_normal((n,n)),10); q/=q.std(); q2=G(r.standard_normal((n,n)),2.2); q2/=q2.std(); hoejde(np.clip(.50+.55*(1-R*1.1)+.13*q+.035*q2,0,2),9.6,mat((.23,.22,.21),.95,bump=(6,.4,.1)),np.clip((1-R)*n/4,0,1)*1.,1); foto('askebaeger',14.8,14.8,52)
@ting
def joint():
    pap=mat((.86,.83,.75),.75,sss=.15,bump=(3,.25,.08)); L=9.6; o=dreje([(0,0),(.30,0),(.31,.1),(.36,3),(.44,6.5),(.47,8.6),(.46,8.8)],pap,48); o.rotation_euler=(0,math.pi/2,0); o.location=(-L/2,0,.48); f=dreje([(0,-.01),(.305,-.01),(.312,1.4),(.0,1.4)],mat((.55,.40,.22),.8),32); f.rotation_euler=(0,math.pi/2,0); f.location=(-L/2-.005,0,.48)
    k=kugle(.44,mat((.05,.02,.01),.9,emi=(1.,.16,.015,3.2),bump=(9,1.,.2)),x=-L/2+8.85,z=.48,s=(.55,1,1)); a=kugle(.42,mat((.42,.41,.40),.95,bump=(5,1.,.3)),x=-L/2+9.2,z=.45,s=(.9,.95,.95)); a2=kugle(.40,mat((.62,.61,.60),.95,bump=(5,1.,.3)),x=-L/2+9.5,y=.05,z=.42,s=(.8,.9,.9)); foto('joint',11,2.6,90)
@ting
def pilleglas():
    o_=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(o_); g=glas((1.,.36,.03),ru=.02); r=2.25; o=lig(dreje([(0,0),(2.1,0),(2.25,.2),(2.25,6.6),(1.95,6.9),(1.95,7.7),(1.8,7.7),(1.8,6.8),(2.08,6.4),(2.08,.4),(0,.3)],g),r,y=-4)
    def f(c): c.drawRect(skia.Rect.MakeWH(760,560),P((.97,.96,.92))); c.drawRect(skia.Rect.MakeXYWH(0,0,760,96),P((.05,.25,.52))); T(c,'PILLER',380,74,'archivo-900',74,P((1,1,1))); T(c,'VIRKER',380,250,'anton',150,P((.76,.03,.04))); T(c,'IKKE',380,404,'anton',150,P((.76,.03,.04))); T(c,'1 tablet · 3 gange dagligt',380,470,'inter-600',36,P((.1,.1,.1))); [c.drawRect(skia.Rect.MakeXYWH(120+x*8,490,3+(x*7)%5,50),P((.05,.05,.05))) for x in range(65)]
    etiket(r+.02,-3.55,2.0,66,bmat(tx(760,560,f),.5,alfa=False),z=r); hv=mat((.93,.93,.92),.35,sss=.3)
    for i,(x,y) in enumerate([(-.7,-3.2),(.6,-2.9),(0,-2.2)]): kugle(.55,hv,x=x,y=y,z=.65,s=(1,1,.45))
    foto('pilleglas',5.4,9,80)
@ting
def laag(): r=2.25; hv=mat((.90,.90,.88),.35); o=dreje([(0,1.5),(2.2,1.5),(2.4,1.35),(2.42,0),(0,0)],hv,96); foto('laag',5.2,5.2,60)
@ting
def pille_a(): s=140; n=int(1.6*s); X,Y=np.meshgrid(np.linspace(-.8,.8,n),np.linspace(-.8,.8,n)); R=np.hypot(X,Y)/.72; Z=.34+.16*np.sqrt(np.clip(1-R**2,0,1))-.10*np.exp(-(X/.05)**2)*(np.abs(Y)<.6); hoejde(Z,1.6,mat((.93,.93,.91),.45,sss=.3),np.clip((1-R)*60,0,1),1); foto('pille_a',1.7,1.7,110)
def _kapsel(navn,f1,f2):
    a,b=mat(f1,.18,coat=.7,sss=.2),mat(f2,.18,coat=.7,sss=.2); hj=[(.42*math.sin(q),-.42*math.cos(q)) for q in np.linspace(0,math.pi/2,14)]; o=dreje(hj+[(.42,.95),(0,.95)],a,64); o.rotation_euler=(0,math.pi/2,0); o.location=(-.85,0,.44); hj=[(.45*math.sin(q),-.45*math.cos(q)) for q in np.linspace(0,math.pi/2,14)]; o=dreje(hj+[(.45,.75),(0,.75)],b,64); o.rotation_euler=(0,-math.pi/2,0); o.location=(.82,0,.45); foto(navn,2.9,1.3,100)
@ting
def pille_b(): _kapsel('pille_b',(.90,.88,.84),(.72,.012,.015))
@ting
def pille_c(): _kapsel('pille_c',(.92,.70,.05),(.02,.10,.42))
@ting
def dart():
    e=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(e); st=mat((.75,.75,.76),.2,1.); me=mat((.72,.52,.20),.28,1.); L=[dreje([(0,0),(.05,.3),(.11,2.6),(.12,3.2)],st,32),dreje([(.12,3.1),(.34,3.3),(.36,3.6)]+sum([[(.36,3.6+.3*i),(.30,3.68+.3*i),(.30,3.8+.3*i),(.36,3.88+.3*i)] for i in range(13)],[])+[(.34,7.6),(.2,7.9)],me,48),dreje([(.2,7.8),(.2,11.5),(.12,11.7)],mat((.015,.015,.017),.3),24)]
    def f(c):
        p=skia.Path(); p.moveTo(8,0); p.lineTo(8,470); p.lineTo(110,440); p.cubicTo(250,390,270,300,270,120); p.cubicTo(270,40,180,8,8,0); c.drawPath(p,P((.78,.02,.03))); c.drawPath(p,P((.95,.95,.93),1,16)); c.drawRect(skia.Rect.MakeXYWH(0,200,280,60),P((.95,.95,.93)))
    m=bmat(tx(280,480,f),.35)
    for i in range(4):
        o=plade(2.3,4.0,m); o.rotation_euler=(math.pi/2,0,0); q=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(q); o.parent=q; o.location=(1.15,0,12.6); q.rotation_euler=(0,0,D(45+90*i)); L.append(q)
    for o in L: o.parent=e
    e.rotation_euler=(D(-24),D(30),0); e.location=(0,0,-.6); foto('dart',20,20,58)
def _taend(navn,braendt):
    tr=mat((.70,.50,.26),.7,bump=(5,.3,.05)); L=4.4; b=kasse(L,.22,.22,mat((.05,.035,.03),.95,bump=(8,.6,.1)) if braendt==2 else tr,.03); b.location=(0,0,.12)
    if braendt: q=kasse(L*.5,.215,.215,mat((.02,.016,.015),.95,bump=(9,.9,.12)),.05); q.location=(L*.26,0,.125)
    kugle(.2,mat((.02,.016,.015),.95,bump=(9,1.,.15)) if braendt else mat((.62,.035,.02),.75,bump=(12,.7,.06)),x=L/2+.02,z=.16,s=(1.35,1,.95)); foto(navn,5.3,.9,150)
@ting
def taendstik(): _taend('taendstik',0)
@ting
def taendstik_b(): _taend('taendstik_b',1)
@ting
def aeskebund():
    k=mat((.72,.60,.42),.85,bump=(6,.3,.05)); B,H_,h=5.6,8.6,1.9
    for x,y,w,d in ((-B/2,0,.1,H_),(B/2,0,.1,H_),(0,-H_/2,B,.1),(0,H_/2,B,.1)): o=kasse(w,d,h,k,.03); o.location=(x,y,h/2)
    o=kasse(B,H_,.08,k,.02); o.location=(0,0,.04); foto('aeskebund',6.2,9.2,70)
@ting
def aeske():
    B,H_,h=6.,9.,2.1; o=kasse(B,H_,h,mat((.03,.02,.015),.9),.08); o.location=(0,0,h/2)
    def f(c): c.clear(skia.Color(0,92,62)); c.drawRect(skia.Rect.MakeXYWH(18,18,564,864),P((.96,.93,.84),1,7)); LG(c,'tuborg',300,330,440); T(c,'TÆND',300,560,'alfa-slab-one',120,P((.96,.93,.84))); T(c,'STIKKER',300,680,'alfa-slab-one',120,P((.96,.93,.84)),440); T(c,'ca. 40 stk.',300,770,'bevan',44,P((.96,.93,.84)))
    plade(B-.16,H_-.16,bmat(tx(600,900,f),.55,alfa=False),z=h+.01); foto('aeske',6.4,9.4,70)
@ting
def ildelugt(): pass
del BYG['ildelugt']
