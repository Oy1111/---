"""Tingene til "23 kilo" (D-Block Europe, Central Cee - Overseas): en aluminiumskuffert set lige oppefra, laaget der lukkes, vaegten, og det, der bliver pakket ned.
Kufferten: 36 pixel pr. cm, billedet er 30 x 53,3 cm. y opad, midten af billedet er (0,0). Haengslet ligger ved y=0,06 (960 px)."""
from ting2 import *
from scipy import ndimage as nd
HX,HY,RR=13.75,8.8,2.0; CB,CL=-9.05,9.05          # halv bredde og hoejde af hver halvdel, midten af bund og laag
PH_T=os.path.join(ROD,'ph','t')
def rr(hx,hy,r,n=14):
    """afrundet firkant mod uret"""
    r=max(r,.02); P=[]
    for cx,cy,a0 in ((hx-r,hy-r,0),(-hx+r,hy-r,90),(-hx+r,-hy+r,180),(hx-r,-hy+r,270)): P+=[(cx+r*math.cos(D(a0+90*i/n)),cy+r*math.sin(D(a0+90*i/n))) for i in range(n+1)]
    return P
def ramme(Q,m,hx=HX,hy=HY,r=RR,luk=False,glat=True):
    """profil Q = [(ind fra kanten, hoejde), ...] trukket hele vejen rundt om en afrundet firkant. luk = laeg gulv i den sidste ring"""
    V=[];F=[];n=len(rr(1,1,.5))
    for d,z in Q: V+=[(x,y,z) for x,y in rr(hx-d,hy-d,r-d)]
    for j in range(len(Q)-1): F+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    if luk: F.append(tuple((len(Q)-1)*n+i for i in range(n)))
    me=bpy.data.meshes.new('r'); me.from_pydata(V,[],F); me.validate(); me.update(); return ob(me,m,glat)
def alu(ru=.32,f=(.62,.64,.66)): return mat(f,ru,1.,bump=(14,.05,.02))
def stof(navn,cm,ton=(1,1,1),lys=1.,ru=.9,buk=.6,folder=.0):
    """aegte stof fra Poly Haven, lagt lige oppefra (cm pr. gentagelse)"""
    m=mat((.1,.1,.1),ru,spec=.25,sheen=.15); N=m.node_tree; B=N.nodes['Principled BSDF']; tc=node(m,'ShaderNodeNewGeometry'); mp=node(m,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/cm,)*3; N.links.new(tc.outputs['Position'],mp.inputs[0])
    def bil(k,data):
        t=node(m,'ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{PH_T}/{navn}/{k}.jpg'); t.image.colorspace_settings.name='Non-Color' if data else 'sRGB'; N.links.new(mp.outputs[0],t.inputs[0]); return t
    d=bil('Diffuse',0); hs=node(m,'ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.0; hs.inputs['Value'].default_value=lys; N.links.new(d.outputs[0],hs.inputs['Color']); mx=node(m,'ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*ton,1); N.links.new(hs.outputs[0],mx.inputs[6]); N.links.new(mx.outputs[2],B.inputs['Base Color'])
    nm=node(m,'ShaderNodeNormalMap'); nm.inputs[0].default_value=buk; nm.space='OBJECT'; nm.space='TANGENT'; N.links.new(bil('nor_gl',1).outputs[0],nm.inputs[1])
    if folder: n=node(m,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.16; n.inputs['Detail'].default_value=2; b=node(m,'ShaderNodeBump'); b.inputs['Strength'].default_value=folder; b.inputs['Distance'].default_value=1.2; N.links.new(tc.outputs['Position'],n.inputs[0]); N.links.new(n.outputs[0],b.inputs['Height']); N.links.new(b.outputs[0],B.inputs['Normal'])
    return m
def nitter(P,z,m,r=.11):
    L=[]
    for x,y in P: L.append(kugle(r,m,x,y,z,(1,1,.5)))
    return L
def saml(L,e=None):
    e=e or bpy.data.objects.new('e',None)
    if e.name not in sc_().collection.objects: sc_().collection.objects.link(e)
    for o in L: o.parent=e
    return e
def sc_(): return bpy.context.scene
def halvdel(laag=False):
    """den ene halvdel af kufferten, aaben opad: aluramme, gummi, foer og soemme. Midten i (0,0)"""
    A=alu(); L=[ramme([(0,0),(0,4.5),(.05,4.75),(.2,4.95),(.42,5.),(.55,4.96),(.60,4.8),(.60,4.3)],A), ramme([(.60,4.5),(.62,4.74),(.72,4.82),(.82,4.74),(.84,4.4)],mat((.012,.012,.013),.45))]
    f=stof('cotton_jersey',9.,(.34,.40,.45) if not laag else (.20,.235,.265),.42,folder=.35); L.append(ramme([(.84,4.6),(.95,4.4),(1.15,2.4),(1.35,1.1),(1.7,.66),(2.3,.5),(3.2,.48)],f,luk=True))
    p=[(x,y,.70) for x,y in rr(HX-1.75,HY-1.75,1.2)]; L.append(roer(p,.085,mat((.02,.024,.028),.6),True))
    if laag:                                                                                         # lynlaas hele vejen rundt og et lille skilt
        s=mat((.75,.76,.78),.25,1.); q=rr(HX-1.36,HY-1.36,1.4,22); q=[(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k) for a,b in zip(q,q[1:]+q[:1]) for k in np.linspace(0,1,max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/.17)),endpoint=False)]
        V=[];F=[]
        for i,(x,y) in enumerate(q): 
            j=len(V); d=.055; V+=[(x-d,y-d,1.24),(x+d,y-d,1.24),(x+d,y+d,1.24),(x-d,y+d,1.24)]; F.append((j,j+1,j+2,j+3))
        me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); me.update(); L.append(ob(me,s,False))
    st=mat((.80,.80,.82),.2,1.); n=[]
    for sx in (-1,1):
        for sy in (-1,1):
            for a in (20,45,70): n.append((sx*(HX-RR+(RR-.30)*math.cos(D(a))),sy*(HY-RR+(RR-.30)*math.sin(D(a)))))
    L+=nitter(n,4.99,st,.10); return L
def laas(x,y,z=4.6):
    A=alu(.22,(.70,.71,.73)); s=mat((.015,.015,.017),.4); L=[]
    o=kasse(3.0,1.15,.9,A,.12); o.location=(x,y,z); L.append(o); o=kasse(2.1,.55,.3,s,.05); o.location=(x,y-.05,z+.42); L.append(o)
    for i in (-1,0,1): o=kasse(.42,.40,.24,mat((.70,.70,.72),.3,1.),.06); o.location=(x+i*.58,y-.05,z+.56); L.append(o)
    return L
def _bund():
    e=saml(halvdel(False)); L=[]
    for x in (-8.6,8.6): L+=laas(x,-HY-.28)
    g=mat((.013,.013,.014),.38,coat=.2); L.append(roer([(-3.4,-HY-.1,3.2),(-3.4,-HY-1.0,3.4),(-3.0,-HY-1.75,3.5),(-1.5,-HY-1.95,3.5),(1.5,-HY-1.95,3.5),(3.0,-HY-1.75,3.5),(3.4,-HY-1.0,3.4),(3.4,-HY-.1,3.2)],.46,g)); A=alu(.22,(.7,.71,.73))
    for x in (-3.4,3.4): o=kasse(1.5,.8,1.2,A,.15); o.location=(x,-HY-.2,3.2); L.append(o)
    saml(L,e); e.location=(0,CB,0); return e
def haengsler():
    A=alu(.25,(.7,.71,.73))
    for x in (-8.2,0,8.2):
        roer([(x-1.5,0,4.95),(x+1.5,0,4.95)],.24,A)
        for s in (-1,1): o=kasse(2.8,.42,.08,A,.03); o.location=(x,s*.45,5.02); nitter([(x-1,s*.46),(x+1,s*.46)],5.07,mat((.8,.8,.82),.2,1.),.08)
@ting
def kuf_bund(): _bund(); foto('kuf_bund',30,23.6,36,cy=-10.6)
def klister(s=50):
    """laagets yderside set oppefra: aluminium med riller og klistermaerker. farve, metal, ruhed, hoejde"""
    W_,H_=2*HX,2*HY; w,h=int(W_*s),int(H_*s); X,Y=np.meshgrid((np.arange(w)+.5)/s-W_/2,H_/2-(np.arange(h)+.5)/s); r=np.random.default_rng(4)
    qx,qy=np.abs(X)-(HX-RR),np.abs(Y)-(HY-RR); d=RR-(np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)); A=np.clip(d*s,0,1)
    Z=1.2*np.sqrt(np.clip(1-(1-np.clip(d/1.2,0,1))**2,0,1)); u=(X+100*1.72)%1.72-.86; rib=.17*np.exp(-(np.abs(np.abs(u)-.0)/.26)**4); inde=np.clip((d-1.0)/.25,0,1); Z=Z+rib*inde
    def f(c):
        def maerke(x,y,b,h_,rot,bund,fn,rund=10): c.save(); c.translate((x+HX)*s,(HY-y)*s); c.rotate(rot); c.translate(-b*s/2,-h_*s/2); c.scale(s/50,s/50); c.drawRoundRect(skia.Rect.MakeWH(b*50,h_*50),rund,rund,P(bund)); fn(c,b*50,h_*50); c.restore()
        maerke(-8.1,3.9,8.2,5.0,-7,(.82,.045,.03),lambda c,b,h_:(T(c,'FRAGILE',b/2,h_*.60,'anton',132,P((.97,.95,.92))),T(c,'HANDLE WITH CARE',b/2,h_*.84,'inter-900',30,P((.97,.95,.92)))))
        maerke(6.9,3.3,7.0,6.6,9,(.030,.075,.13),lambda c,b,h_:(c.drawRoundRect(skia.Rect.MakeXYWH(12,12,b-24,h_-24),8,8,P((.98,.62,.20),1,6)),T(c,'PARIS',b/2,h_*.88,'anton',86,P((.98,.62,.20))),eiffel(c,b/2,h_*.68,h_*.58)))
        maerke(-7.6,-3.7,6.0,6.0,8,(.95,.93,.88),lambda c,b,h_:(T(c,'DBE',b/2,h_*.70,'anton',170,P((.03,.03,.035))),),150)
        maerke(5.6,-3.9,9.4,4.2,-5,(.05,.30,.36),lambda c,b,h_:(T(c,'MARBELLA',b/2,h_*.62,'anton',112,P((.98,.93,.80))),T(c,'COSTA DEL SOL · ESPAÑA',b/2,h_*.87,'inter-900',26,P((.98,.80,.35)))))
        maerke(-.7,.3,4.0,3.0,-14,(.98,.68,.05),lambda c,b,h_:(T(c,'LHR',b/2,h_*.72,'anton',112,P((.04,.04,.04))),))
    t=tx(w,h,f); a=t[...,3:]; a=a*(1-.35*np.clip(nd.gaussian_filter(r.random((h,w)).astype(np.float32),2)*9-4.7,0,1))[...,None]; base=np.array([.72,.735,.75],np.float32)*(1+.03*nd.gaussian_filter(r.standard_normal((h,w)),(60,.7))[...,None]*8); g=nd.gaussian_filter(r.random((h//8,w//8)),6); g=cv2.resize(((g-g.min())/(g.max()-g.min())).astype(np.float32),(w,h)); base=base*(.86+.14*g[...,None]); C=base*(1-a)+t[...,:3]*(.88+.12*g[...,None])*a
    for _ in range(46): x0,y0=r.integers(0,w),r.integers(0,h); L_=r.uniform(30,220); v=r.uniform(-.5,.5)+(r.random()<.3)*1.5; q=np.zeros((h,w),np.uint8); cv2.line(q,(int(x0),int(y0)),(int(x0+L_*math.cos(v)),int(y0+L_*math.sin(v))),255,1,cv2.LINE_AA); C=C*(1-.35*(q[...,None]/255.)*(1 if r.random()<.6 else -1))
    return np.dstack([np.clip(C,0,1),np.ones((h,w))]).astype(np.float32),(1-a[...,0]).astype(np.float32),np.where(a[...,0]>.5,.55,.30+.10*g).astype(np.float32),(Z+.012*a[...,0]).astype(np.float32),A.astype(np.float32)
def eiffel(c,x,y,h):
    p=skia.Path(); F=P((.98,.62,.20)); w=h*.36
    p.moveTo(x-w,y); p.cubicTo(x-w*.35,y-h*.35,x-w*.16,y-h*.6,x-w*.05,y-h); p.lineTo(x+w*.05,y-h); p.cubicTo(x+w*.16,y-h*.6,x+w*.35,y-h*.35,x+w,y); p.lineTo(x+w*.55,y); p.cubicTo(x+w*.4,y-h*.22,x-w*.4,y-h*.22,x-w*.55,y); p.close(); c.drawPath(p,F); k=P((.030,.075,.13),1,5); [c.drawLine(x-w*.7,y-h*q,x+w*.7,y-h*q,k) for q in (.27,.52)]
def yderside(e):
    """laagets yderside som en plade, der vender nedad, naar laaget er aabent"""
    C,M_,R_,Z,A=klister(); o=hoejde(Z[:,::-1]*0+Z,2*HX,bmat(C,.3,rumap=R_,metalmap=M_,alfa=False),A,2); o.parent=e; o.rotation_euler=(math.pi,0,0); o.location=(0,0,.05); return o
def _laag(grader):
    """laaget: 0 = aabent (ligger over haengslet), 180 = lukket"""
    e=saml(halvdel(True)); yderside(e); piv=bpy.data.objects.new('p',None); sc_().collection.objects.link(piv); piv.location=(0,0,5.0); e.parent=piv; e.location=(0,CL,-5.0); piv.rotation_euler=(D(grader),0,0); return piv
@ting
def kuf_laag(): _laag(0); haengsler(); foto('kuf_laag',30,18.8,36,cy=9.0)
for g_ in (18,38,58,76,90,104,122,142,162): BYG['laag%03d'%g_]=(lambda g=g_:(_laag(g),foto('laag%03d'%g,30,38,24,lys=(0,2,3,5))))
@ting
def kuf_luk(): _bund(); _laag(180); haengsler(); foto('kuf_luk',30,23.6,36,cy=-10.6)
# ---------- vaegten: staalskinner og displayet
@ting
def vaegt():
    A=mat((.55,.56,.58),.30,1.,bump=(22,.04,.02)); s=mat((.010,.011,.013),.30,coat=.4)
    for x in (-15.05,15.05): o=kasse(1.5,60,6.2,A,.25); o.location=(x,0,3.1)
    o=kasse(27.6,5.0,2.2,s,.55,6); o.location=(0,20.95,6.6); o=kasse(28.3,5.5,.6,A,.3); o.location=(0,20.95,5.6); o=kasse(25.4,3.7,.1,mat((.003,.0035,.004),.75,spec=.2),.2); o.location=(0,20.95,7.72)
    nitter([(x,y) for x in (-13.35,13.35) for y in (18.95,22.95)],7.7,mat((.7,.7,.72),.25,1.),.17); foto('vaegt',30,53.334,36,bord=False)
# ---------- tingene
def noegle_m(navn,logo,krop=(.012,.012,.014),lf='#ffffff',lb=190,plade_=None,metal=1.):
    """bilnoegle med maerkets eget logo"""
    s=110; W_,H_=4.5,8.4; w,h=int(W_*s),int(H_*s)
    form=skia.Path(); form.addRoundRect(skia.Rect.MakeXYWH(14,14,w-28,h-28),150,150); q=skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-100,h*.60,w+200,h),200,200)
    A=tx(w,h,lambda c:c.drawPath(form,P((1,1,1))))[...,3]; d=nd.distance_transform_edt(A>.5)/s; ly=250
    lg=tx(w,h,lambda c:LG(c,logo,w/2,ly,lb,farve=lf))
    def farve(c):
        c.drawPath(form,P(krop)); c.drawPath(form,P((.80,.81,.83),1,26))
        if plade_: c.drawRoundRect(skia.Rect.MakeXYWH(w/2-lb*.62,ly-lb*.62,lb*1.24,lb*1.24),30,30,P(plade_))
        for i,y in enumerate((470,610,750)): c.drawRoundRect(skia.Rect.MakeXYWH(w/2-105,y-52,210,104),46,46,P([min(1,v+.03) for v in krop]))
        for y,k in ((470,1),(750,0)): c.drawRoundRect(skia.Rect.MakeXYWH(w/2-26,y-4,52,38),7,7,P((.93,.93,.93))); p=skia.Path(); p.addArc(skia.Rect.MakeXYWH(w/2-19,y-36,38,50),180 if k else 205,180); c.drawPath(p,P((.93,.93,.93),1,8))
        p=skia.Path(); [p.moveTo(w/2-44,626) if i==0 else p.lineTo(w/2+x,610+y) for i,(x,y) in enumerate(((-44,16),(44,16),(40,-6),(18,-10),(4,-28),(-22,-28),(-34,-8)))]; p.close(); c.drawPath(p,P((.93,.93,.93),1,7))
    f=tx(w,h,farve); a=lg[...,3:]; f[...,:3]=f[...,:3]*(1-a)+lg[...,:3]*a; km=np.clip(tx(w,h,lambda c:(c.save(),c.clipPath(form,True),c.drawPath(form,P((1,1,1),1,26)),c.restore()))[...,3]+a[...,0]*metal,0,1); kn=tx(w,h,lambda c:[c.drawRoundRect(skia.Rect.MakeXYWH(w/2-105,y-52,210,104),46,46,P((1,1,1))) for y in (470,610,750)])[...,3]
    Z=1.25*np.sqrt(np.clip(1-(1-np.clip(d/.9,0,1))**2,0,1)); Z=G(Z,3)+.10*np.clip(G(a[...,0],2)*1.4,0,1)-.05*G(kn,4)+.025*G(kn,1.2); hoejde(Z+.05,W_,bmat(f,.16,rumap=np.where(km>.5,.20,np.where(kn>.5,.80,.62)).astype(np.float32),metalmap=km.astype(np.float32),alfa=False),A,1); st=mat((.80,.80,.82),.15,1.)
    r=dreje([(1.35+.14*math.cos(v),.14*math.sin(v)) for v in np.linspace(0,2*math.pi,14)],st,72); r.location=(0,5.1,.45); r.rotation_euler=(.22,0,0); foto(navn,5.0,13.4,64)
for n_,k_ in dict(jeep=dict(logo='jeep',lb=250),lambo=dict(logo='lamborghini',lf=None,lb=200,metal=0.),ferrari=dict(logo='ferrari',lf=None,lb=150,krop=(.55,.012,.012),metal=0.),porsche=dict(logo='porsche',lf=None,lb=170,metal=0.),bmw=dict(logo='bmw',lf=None,lb=200,metal=0.),bentley=dict(logo='bentley',lb=300),rolls=dict(logo='rolls-royce',lb=150),audi=dict(logo='audi',lb=290)).items(): BYG['n_'+n_]=(lambda n=n_,k=k_:noegle_m('n_'+n,**k))
@ting
def rm():
    """Richard Mille: toendeformet kasse, otte skruer, aabent vaerk og gummirem"""
    s=120; W_,H_=6.4,15.; w,h=int(W_*s),int(H_*s); cx,cy=w/2,h/2; X,Y=np.meshgrid((np.arange(w)+.5-cx)/s,(cy-np.arange(h)-.5)/s)
    def tonde(b,h_,k):                                                                               # b = halv bredde i midten, h_ = halv hoejde, k = bue
        p=skia.Path(); bx=b*.80; p.moveTo(cx-bx*s,cy-h_*s); p.quadTo(cx,cy-(h_+k)*s,cx+bx*s,cy-h_*s); p.quadTo(cx+(2*b-bx)*s,cy,cx+bx*s,cy+h_*s); p.quadTo(cx,cy+(h_+k)*s,cx-bx*s,cy+h_*s); p.quadTo(cx-(2*b-bx)*s,cy,cx-bx*s,cy-h_*s); p.close(); return p
    m1=lambda p:tx(w,h,lambda c:c.drawPath(p,P((1,1,1))))[...,3]; K1,K2,K3=tonde(2.55,2.75,.42),tonde(2.12,2.30,.36),tonde(1.78,1.98,.30); a1,a2,a3=m1(K1),m1(K2),m1(K3)
    rem=skia.Path(); rem.moveTo(cx-1.75*s,cy-2.2*s); rem.cubicTo(cx-1.6*s,cy-4*s,cx-1.25*s,cy-5.5*s,cx-1.2*s,cy-7.3*s); rem.lineTo(cx+1.2*s,cy-7.3*s); rem.cubicTo(cx+1.25*s,cy-5.5*s,cx+1.6*s,cy-4*s,cx+1.75*s,cy-2.2*s); rem.lineTo(cx+1.75*s,cy+2.2*s); rem.cubicTo(cx+1.6*s,cy+4*s,cx+1.25*s,cy+5.5*s,cx+1.2*s,cy+7.3*s); rem.lineTo(cx-1.2*s,cy+7.3*s); rem.cubicTo(cx-1.25*s,cy+5.5*s,cx-1.6*s,cy+4*s,cx-1.75*s,cy+2.2*s); rem.close(); ar=m1(rem); rng=np.random.default_rng(2)
    ro=lambda f:tuple(q for q in f); sk=[(cx+x*s,cy-y*s) for x,y in ((-1.55,2.62),(1.55,2.62),(-1.55,-2.62),(1.55,-2.62),(-2.28,1.0),(2.28,1.0),(-2.28,-1.0),(2.28,-1.0))]
    def tand(c,x,y,r,n,f,nav=.35):
        p=skia.Path()
        for i in range(n*4): v=2*math.pi*i/(n*4); q=r*(1. if i%4<2 else .88); (p.moveTo if i==0 else p.lineTo)(x+q*math.cos(v),y+q*math.sin(v))
        p.close(); p.addCircle(x,y,r*.66); p.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(p,P(f)); [c.drawLine(x,y,x+r*.7*math.cos(v),y+r*.7*math.sin(v),P(f,1,r*.10)) for v in np.arange(5)*2*math.pi/5]; c.drawCircle(x,y,r*.2,P(f)); c.drawCircle(x,y,r*.09,P((.62,.05,.10)))
    def farve(c):
        c.drawPath(rem,P((.60,.022,.022)))
        c.drawPath(K1,P((.030,.030,.034))); c.drawPath(K2,P((.015,.015,.017))); c.drawPath(K3,P((.012,.013,.016))); c.save(); c.clipPath(K3,True)
        for x,y,r,n,f in ((-.7,.9,.95,34,(.72,.52,.22)),(.75,.75,.72,28,(.70,.71,.74)),(-.55,-.95,.80,30,(.70,.71,.74)),(.72,-.75,1.0,36,(.72,.52,.22)),(0,-.02,.46,20,(.60,.45,.2))): tand(c,cx+x*s,cy-y*s,r*s,n,f)
        for a_,b_ in (((-1.7,1.9),(1.7,-1.9)),((1.7,1.9),(-1.7,-1.9)),((-1.9,0),(1.9,0))): c.drawLine(cx+a_[0]*s,cy-a_[1]*s,cx+b_[0]*s,cy-b_[1]*s,P((.09,.095,.10),1,.17*s)); c.drawLine(cx+a_[0]*s,cy-a_[1]*s,cx+b_[0]*s,cy-b_[1]*s,P((.30,.31,.33),1,2))
        c.restore(); c.drawPath(K3,P((.62,.022,.022),1,.12*s))
        hv=(.97,.95,.90)
        for tt,x,y,z in (('12',0,1.60,74),('6',0,-1.90,80),('3',1.42,-.28,92),('9',-1.42,-.28,92),('1',.80,1.40,58),('11',-.80,1.40,58),('5',.80,-1.72,58),('7',-.80,-1.72,58)): T(c,tt,cx+x*s,cy-y*s,'anton',z,P((.02,.02,.02),1,16)); T(c,tt,cx+x*s,cy-y*s,'anton',z,P(hv))
        c.drawRect(skia.Rect.MakeXYWH(cx-.95*s,cy-1.36*s,1.9*s,.28*s),P((.012,.013,.016))); LG(c,'richard-mille',cx,cy-1.22*s,1.8*s,farve='#f8f2e6')
        for v,l,bb,f in ((D(90-305),.95,.13,hv),(D(90-52),1.45,.10,hv),(D(90-200),1.6,.035,(.95,.06,.04))): c.drawLine(cx-.25*s*math.cos(v),cy+.25*s*math.sin(v),cx+l*s*math.cos(v),cy-l*s*math.sin(v),P((.01,.01,.01),1,(bb+.05)*s)); c.drawLine(cx-.25*s*math.cos(v),cy+.25*s*math.sin(v),cx+l*s*math.cos(v),cy-l*s*math.sin(v),P(f,1,bb*s))
        c.drawCircle(cx,cy,.13*s,P((.8,.8,.82)))
        for x,y in sk: c.drawCircle(x,y,.20*s,P((.78,.79,.81))); [c.drawLine(x-.12*s*math.cos(v),y-.12*s*math.sin(v),x+.12*s*math.cos(v),y+.12*s*math.sin(v),P((.12,.12,.13),1,.055*s)) for v in np.arange(3)*math.pi/3+.3]
        c.drawRoundRect(skia.Rect.MakeXYWH(cx+2.5*s,cy-.45*s,.52*s,.9*s),14,14,P((.62,.022,.022)))
    f=tx(w,h,farve); f[...,3]=1; kr=tx(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(cx+2.5*s,cy-.45*s,.52*s,.9*s),14,14,P((1,1,1))))[...,3]; sm_=tx(w,h,lambda c:[c.drawCircle(x,y,.20*s,P((1,1,1))) for x,y in sk])[...,3]; A=np.clip(a1+ar+kr,0,1)
    # kulfiber i kassen
    q=((np.sin((X+Y*.6)*26+1.6*nd.gaussian_filter(rng.standard_normal((h,w)),26)*16)>0)*.5+.5)*np.clip(a1-a2,0,1); f[...,:3]*=(1+.9*q[...,None]*np.clip(a1-a2,0,1)[...,None])
    e=lambda a,b:np.clip(nd.distance_transform_edt(a>.5)/s/b,0,1); dome=lambda a,b:np.sqrt(np.clip(1-(1-e(a,b))**2,0,1)); bue=1.0*np.clip(1-(Y/7.5)**2,0,1)
    Z=np.where(ar>.5,.35+.35*bue+.10*dome(ar,.35)-.09*((np.abs(Y)>2.9)&(np.abs(X)<.75)&(np.sin(Y*7.5)>.25)),0.)
    Z=np.where(kr>.5,1.0+.25*dome(kr,.2)+.05*np.sin(Y*40),Z); Z=np.where(a1>.5,1.15+.42*dome(a1,.42),Z); Z=np.where(a2>.5,1.47,Z); Z=np.where(a3>.5,1.10,Z); Z=Z+.07*G(sm_,1.5); Z=G(Z,1.4)
    lum=f[...,:3].mean(2); mm=(a3>.5)*(lum>.25)*.9+sm_; ru=np.where(ar>.5,.55,.26); ru=np.where((a2>.5)&(a3<=.5),.6,ru); ru=np.where(a3>.5,np.where(lum>.2,.38,.85),ru); hoejde(Z+.02,W_,bmat(f,.3,rumap=ru.astype(np.float32),metalmap=np.clip(mm,0,1).astype(np.float32),alfa=False),np.clip(A,0,1),1)
    gl=skia.Path(K3); foto('rm',W_+.4,H_+.4,62)
@ting
def hjerte():
    s=90; n=int(4.4*s); X,Y=np.meshgrid(np.linspace(-1.35,1.35,n),np.linspace(1.35,-1.35,n)); q=(X*X+(Y+.05)**2-.82)**3-X*X*(Y+.05)**3*1.25; m=(q<0).astype(np.float32); m=np.clip(G(m,1.2),0,1); d=nd.distance_transform_edt(m>.5)/s; Z=1.5*np.sqrt(np.clip(1-(1-np.clip(d/1.5,0,1))**2,0,1)); hoejde(G(Z,3)+.1,4.4,mat((.62,.008,.012),.12,coat=.9,sss=.15),m,1); foto('hjerte',4.6,4.6,80)
@ting
def hundetegn():
    """to hundetegn i kaede"""
    s=130; w,h=int(3.0*s),int(5.4*s)
    def en(L,x,y,z,rot,seed):
        a=tx(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(5,5,w-10,h-10),150,150,P((1,1,1))))[...,3]; hul=tx(w,h,lambda c:c.drawCircle(w/2,58,24,P((1,1,1))))[...,3]; t=tx(w,h,lambda c:[T(c,q,w/2,190+i*92,'anton' if i==0 else 'share-tech-mono-400',118 if i==0 else 62,P((1,1,1)),maks=w-70) for i,q in enumerate(L)])[...,3]
        d=nd.distance_transform_edt(a>.5)/s; Z=.14*np.clip(d/.06,0,1)+.07*np.exp(-((d-.16)/.06)**2)+.075*G(t,1.6); a=np.clip(a-hul,0,1); r=np.random.default_rng(seed); g=G(r.random((h,w)),1.2); f=np.dstack([np.full((h,w),.78)*(1-.55*np.clip(G(t,3)-t*.8,0,1))]*3).astype(np.float32); hoejde(G(Z,.8),3.0,bmat(f,.24,metal=1.,rumap=(.20+.5*(g-g.min())/(g.max()-g.min())*.45).astype(np.float32),alfa=False),a,1,x,y,z,(0,D(3)*seed,D(rot)))
    en(['DBE','ON MY','DARGS','LONDON'],.9,-1.6,.42,-16,1); en(['CENCH','ON MY','DARGS','W12'],-1.0,-2.0,.05,13,2); st=mat((.80,.80,.82),.18,1.); P_=[(-.6,.55),(-1.5,2.4),(-2.6,4.0),(-2.3,5.6),(-.6,6.2),(1.2,5.9),(2.7,5.0),(2.2,3.2),(1.1,1.9),(.35,.7)]
    from scipy.interpolate import splprep,splev; tck,_=splprep(np.array(P_).T,s=0); u=np.linspace(0,1,2000); x,y=splev(u,tck); L_=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]; k=np.interp(np.arange(0,L_[-1],.25),L_,u); x,y=splev(k,tck); [kugle(.115,st,a,b,.14+.25*math.exp(-((i-len(x)+1)/4)**2)+.2*math.exp(-(i/4)**2)) for i,(a,b) in enumerate(zip(x,y))]; foto('hundetegn',7.0,12.0,72,cy=1.0)
@ting
def piskeris():
    st=mat((.82,.82,.84),.14,1.); o=lig(dreje([(0,-7.5),(.35,-7.5),(.55,-7.3),(.62,-5),(.5,-1.5),(.42,.2),(.55,.4),(.5,.7),(0,.7)],st,64),1.6)
    for i in range(6):
        v=math.pi*i/6; q=[(0,.5),(.35,1.2),(1.0,3.2),(1.62,5.6),(1.55,7.4),(.8,8.7),(0,9.0),(-.8,8.7),(-1.55,7.4),(-1.62,5.6),(-1.0,3.2),(-.35,1.2),(0,.5)]; roer([(a*math.cos(v),b,1.7+a*math.sin(v)*.95) for a,b in q],.052,st)
    foto('piskeris',4.2,17.4,54,cy=.7)
@ting
def skaal():
    """staalskaal med hvidt pulver"""
    st=mat((.72,.73,.75),.16,1.); dreje([(0,0),(3.6,0),(5.2,.8),(6.6,2.8),(7.3,5.2),(7.75,5.5),(7.95,5.4),(7.9,5.25),(7.5,5.2),(6.9,2.9),(5.5,1.0),(3.6,.25),(0,.25)][:7]+[(7.7,5.55),(7.25,5.3),(6.4,2.9),(5.0,1.05),(3.5,.35),(0,.35)],st,160)
    s=40; n=int(12.4*s); X,Y=np.meshgrid(np.linspace(-6.2,6.2,n),np.linspace(6.2,-6.2,n)); R=np.hypot(X,Y); a=np.arctan2(Y,X); r=np.random.default_rng(3); Z=2.0+.30*np.cos(2*a-R*1.35)*np.clip(R/2,0,1)*np.clip((6.1-R)/1.2,0,1)-.5*np.exp(-(R/1.1)**2)+.20*G(r.standard_normal((n,n)),5)*3.+.16*G(r.standard_normal((n,n)),1.4)*1.; hoejde(Z,12.4,mat((.90,.89,.86),.85,sss=.2),np.clip((6.02-R)*20,0,1),1); foto('skaal',16.4,16.4,44)
@ting
def pose():
    """genlukkelig pose med hvidt pulver"""
    s=60; W_,H_=8.6,10.8; w,h=int(W_*s),int(H_*s); X,Y=np.meshgrid((np.arange(w)+.5)/s-W_/2,H_/2-(np.arange(h)+.5)/s); r=np.random.default_rng(5); d=np.minimum(W_/2-np.abs(X),H_/2-np.abs(Y)); a=np.clip(d*s/2,0,1); pu=np.clip(np.minimum(np.minimum((W_/2-.35-np.abs(X))/1.4,(Y+H_/2-.35)/1.4),(1.6+.3*np.sin(X*1.7)-Y)/1.3),0,1); no=G(r.standard_normal((h,w)),9)*9; Zp=1.5*np.sqrt(pu*(2-pu))*(1+.10*no)+.06*G(r.standard_normal((h,w)),2)*2
    hoejde(Zp+.05,W_,mat((.93,.92,.90),.9,sss=.2),np.clip(pu*8,0,1),1); f=G(r.standard_normal((h,w)),14)*14; g=G(r.standard_normal((h,w)),5)*5; Zg=Zp+.18+.14*np.abs(f)+.06*np.abs(g)+.05*np.clip(1-np.abs(Y-3.9)/.06,0,1)+.05*np.clip(1-np.abs(Y-4.15)/.06,0,1)
    m=glas((.99,.995,1.),.03,1.25); hoejde(Zg,W_,m,a,2); o=kasse(W_-.2,.16,.12,mat((.75,.03,.03),.3,coat=.4),.04); o.location=(0,3.9,.75); foto('pose',9.0,11.2,56)
@ting
def container():
    """lille skibscontainer med Maersk paa"""
    b=(.10,.42,.58); L_,B_=15.,6.2; s=80; w,h=int(L_*s),int(B_*s); X,Y=np.meshgrid((np.arange(w)+.5)/s-L_/2,B_/2-(np.arange(h)+.5)/s); u=(X+50)%1.0; Z=5.4+.28*np.clip(np.minimum(np.abs(u-.5)*4-.35,1)+.35,0,1); kant=np.minimum(L_/2-np.abs(X),B_/2-np.abs(Y)); Z=np.where(kant<.5,5.75,G(Z,2)); Z=np.where(kant<.03,5.6,Z)
    f=np.dstack([np.full((h,w),q) for q in (.36,.68,.78)]+[np.ones((h,w))]).astype(np.float32); lg=tx(w,h,lambda c:LG(c,'maersk',w/2,h/2,w*.74,farve='#ffffff')); a=lg[...,3:]; f[...,:3]=f[...,:3]*(1-a)+lg[...,:3]*a; r=np.random.default_rng(3); q=G(r.random((h,w)),7); q=(q-q.min())/(q.max()-q.min()); rust=np.clip((q-.68)*9,0,1)[...,None]*.8; f[...,:3]=f[...,:3]*(1-rust)+np.array([.36,.17,.08])*rust; f[...,:3]*=(.82+.3*q[...,None]); hoejde(Z,L_,bmat(f,.42,alfa=False),None,1); o=kasse(L_,B_,5.5,mat((.10,.38,.52),.45),.08); o.location=(0,0,2.76); foto('container',15.4,6.6,54)
@ting
def bundt():
    """seddelbundt med banderole: rigtige 1000-kr.-sedler oeverst"""
    import seddel; im=seddel.billede(1000); q=im if isinstance(im,np.ndarray) else im.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType); q=np.asarray(q,np.float32); q=q/255 if q.max()>1.5 else q; h_,w_=q.shape[:2]; B_=16.5; H_=B_*h_/w_; r=np.random.default_rng(7); pa=mat((.80,.78,.72),.8)
    for i in range(26): o=kasse(B_-.02,H_-.02,.055,mat([v*r.uniform(.82,1.05) for v in (.62,.64,.66)],.8),.01,1); o.location=(r.normal(0,.05),r.normal(0,.05),.04+i*.07); o.rotation_euler=(0,0,D(r.normal(0,.35)))
    X,Y=np.meshgrid(np.linspace(-1,1,w_),np.linspace(1,-1,h_)); Z=1.9+.10*np.abs(X)**3+.05*np.sin(X*3+1)*Y+.03*G(r.standard_normal((h_,w_)),40)*30; hoejde(Z,B_,bmat(q,.62,alfa=False),None,3)
    o=kasse(3.2,H_+.14,2.06,mat((.86,.60,.16),.6),.03); o.location=(0,0,1.03); t=tx(320,int(320*H_/3.2),lambda c:(c.drawRect(skia.Rect.MakeWH(320,2000),P((.90,.64,.18))),[c.drawRect(skia.Rect.MakeXYWH(q_,0,14,2000),P((.97,.94,.88))) for q_ in (18,288)],c.save(),c.translate(160,320*H_/6.4),c.rotate(-90),T(c,'100.000',0,34,'anton',96,P((.08,.06,.03))),c.restore())); plade(3.2,H_+.1,bmat(t,.6,alfa=False),2.09); foto('bundt',17.2,H_+.8,60)
@ting
def sovemaske():
    s=70; W_,H_=12.,6.2; w,h=int(W_*s),int(H_*s); p=skia.Path(); c0,c1=w/2,h/2; p.moveTo(c0,c1-1.7*s); p.cubicTo(c0+2*s,c1-2.6*s,c0+5.4*s,c1-2.7*s,c0+5.6*s,c1-.3*s); p.cubicTo(c0+5.6*s,c1+2.4*s,c0+1.9*s,c1+3.6*s,c0+.9*s,c1+1.2*s); p.quadTo(c0,c1+.4*s,c0-.9*s,c1+1.2*s); p.cubicTo(c0-1.9*s,c1+3.6*s,c0-5.6*s,c1+2.4*s,c0-5.6*s,c1-.3*s); p.cubicTo(c0-5.4*s,c1-2.7*s,c0-2*s,c1-2.6*s,c0,c1-1.7*s); p.close()
    a=tx(w,h,lambda c:c.drawPath(p,P((1,1,1))))[...,3]; d=nd.distance_transform_edt(a>.5)/s; r=np.random.default_rng(2); fl=G(r.standard_normal((h,w)),(9,26))*22; Z=.9*np.sqrt(np.clip(1-(1-np.clip(d/1.5,0,1))**2,0,1))-.12*np.exp(-((d-.28)/.05)**2)+.07*fl*np.clip(d/.6,0,1)
    f=np.dstack([np.full((h,w),q) for q in (.015,.017,.022)]+[np.ones((h,w))]).astype(np.float32); t=tx(w,h,lambda c:(T(c,'DO NOT DISTURB',c0,c1-.1*s,'anton',84,P((.98,.62,.20)))))
    f[...,:3]=f[...,:3]*(1-t[...,3:])+t[...,:3]*t[...,3:]; ba=mat((.012,.012,.014),.6)
    for q in (-1,1): roer([(q*5.4,.4,.35),(q*6.6,1.2,.25),(q*7.2,2.7,.2),(q*5.0,3.8,.2),(q*2.2,3.6,.2),(0,3.3,.2)],.16,ba)
    hoejde(G(Z,2)+.08,W_,bmat(f,.30,alfa=False,coat=.15),a,1); foto('sovemaske',16.,9.,54,cy=.6)
@ting
def mundbind():
    s=70; W_,H_=11.,6.6; w,h=int(W_*s),int(H_*s); X,Y=np.meshgrid((np.arange(w)+.5)/s-W_/2,H_/2-(np.arange(h)+.5)/s); r=np.random.default_rng(1); a=np.clip(np.minimum(W_/2-.05-np.abs(X),H_/2-.05-np.abs(Y)-.10*np.cos(X*.28))*s,0,1); u=(Y+20.4)%1.45; Z=.30+.22*(1-(X/W_*2)**2)+.16*(u/1.45)+.03*G(r.standard_normal((h,w)),12)*12; f=np.dstack([np.full((h,w),q) for q in (.40,.66,.80)]+[np.ones((h,w))]).astype(np.float32); ra=(np.minimum(W_/2-np.abs(X),H_/2-np.abs(Y))<.42)[...,None]; f[...,:3]=np.where(ra,(.86,.90,.92),f[...,:3]); f[...,:3]*=(.94+.06*np.sin(X*70)*np.sin(Y*70))[...,None]; hoejde(G(Z,1.5),W_,bmat(f,.8,alfa=False,sss=.1),a,1); hv=mat((.88,.89,.90),.7); 
    for q in (-1,1): roer([(q*5.2,2.9,.35),(q*6.8,3.0,.3),(q*7.7,1.3,.2),(q*7.7,-1.3,.2),(q*6.8,-3.0,.3),(q*5.2,-2.9,.35)],.11,hv)
    foto('mundbind',16.2,7.6,56)
@ting
def skimaske():
    """sort strikket maske, tre huller, lagt fladt"""
    s=64; W_,H_=9.6,13.; w,h=int(W_*s),int(H_*s); c0=w/2; p=skia.Path(); p.moveTo(c0-3.9*s,h-14); p.cubicTo(c0-4.1*s,h-3.5*s,c0-4.6*s,h-5*s,c0-4.5*s,h-7.8*s); p.cubicTo(c0-4.3*s,40,c0-2*s,12,c0,12); p.cubicTo(c0+2*s,12,c0+4.3*s,40,c0+4.5*s,h-7.8*s); p.cubicTo(c0+4.6*s,h-5*s,c0+4.1*s,h-3.5*s,c0+3.9*s,h-14); p.close()
    a=tx(w,h,lambda c:c.drawPath(p,P((1,1,1))))[...,3]; hul=tx(w,h,lambda c:(c.drawOval(skia.Rect.MakeXYWH(c0-3.0*s,5.0*s,2.2*s,1.25*s),P((1,1,1))),c.drawOval(skia.Rect.MakeXYWH(c0+.8*s,5.0*s,2.2*s,1.25*s),P((1,1,1))),c.drawOval(skia.Rect.MakeXYWH(c0-1.45*s,8.35*s,2.9*s,1.0*s),P((1,1,1)))))[...,3]
    X,Y=np.meshgrid((np.arange(w)+.5)/s-W_/2,(np.arange(h)+.5)/s); d=nd.distance_transform_edt(a>.5)/s; dh=nd.distance_transform_edt(hul<.5)/s; kb=.30; kx=(X/kb)%1-.5; ky=(Y/(kb*.8)+np.abs(kx)*1.1)%1; st=np.clip(1-np.abs(np.abs(kx)-.25)*4.2,0,1)**.6*(.55+.45*np.sin(ky*2*np.pi)); rib=(Y>H_-2.0); st=np.where(rib,np.clip(np.cos(X/.42*2*np.pi),0,1)*.9+.2*np.sin(ky*2*np.pi),st); r=np.random.default_rng(2); Z=1.1*np.sqrt(np.clip(1-(1-np.clip(d/1.4,0,1))**2,0,1))+.22*np.exp(-((dh-.20)/.16)**2)+.10*st+.05*G(r.standard_normal((h,w)),12)*12; f=np.dstack([(.018+.030*np.clip(st,0,1))]*3+[np.ones((h,w))]).astype(np.float32); ho=np.clip(hul,0,1)
    f[...,:3]*=(1-.85*(ho>.5))[...,None]; Z=np.where(ho>.5,.25,Z); hoejde(G(Z,.8)+.05,W_,bmat(f**.45,.92,alfa=False),a,1); foto('skimaske',10.,13.4,54)
def _troeje():
    """foldet hvid t-shirt med Off-White-pilene"""
    s=60; W_,H_=15.,14.; w,h=int(W_*s),int(H_*s); X,Y=np.meshgrid((np.arange(w)+.5)/s-W_/2,H_/2-(np.arange(h)+.5)/s); r=np.random.default_rng(6); d=np.minimum(W_/2-.2-np.abs(X)-.12*np.sin(Y*.9),H_/2-.2-np.abs(Y)-.10*np.sin(X*.7)); a=np.clip(d*s,0,1); fo_=G(r.standard_normal((h,w)),(30,60))*60; f2=G(r.standard_normal((h,w)),14)*14; Z=1.7*np.sqrt(np.clip(1-(1-np.clip(d/.9,0,1))**2,0,1))+.20*fo_+.05*f2; R=np.hypot(X/3.0,(Y-6.9)/1.9); Z=Z-.5*(R<1)*np.clip((1-R)*6,0,1)+.16*np.exp(-((R-1.10)/.07)**2)
    def pil(c):
        c.save(); c.translate(w/2,h*.60); L=250; q=P((.02,.02,.02),1,52); q.setStrokeCap(skia.Paint.kButt_Cap)
        for v in (45,135):
            c.save(); c.rotate(v); c.drawLine(-L,0,L,0,q)
            for e in (-1,1): p=skia.Path(); p.moveTo(e*(L-105),-118); p.lineTo(e*(L+14),0); p.lineTo(e*(L-105),118); z=P((.02,.02,.02),1,52); z.setStrokeCap(skia.Paint.kButt_Cap); z.setStrokeJoin(skia.Paint.kMiter_Join); c.drawPath(p,z)
            c.restore()
        c.restore()
    ord_=lambda c:LG(c,'off-white',w/2,h*.585,470,farve='#0a0a0a')
    f=np.dstack([np.full((h,w),q) for q in (.90,.90,.885)]+[np.ones((h,w))]).astype(np.float32); t=tx(w,h,ord_)[...,3:]*.94; f[...,:3]=f[...,:3]*(1-t)+.03*t; f[...,:3]*=(1-.75*np.clip((1-R)*8,0,1)[...,None]*(np.abs(X)<3)[...,None]*.6); hoejde(G(Z,3)+.05,W_,bmat(f,.85,alfa=False,sss=.05),a,1)
    roe=mat((.80,.03,.02),.35,coat=.3); roer([(4.6,-5.6,1.9),(5.4,-6.4,1.9),(6.6,-6.9,1.6),(7.4,-7.6,1.0),(7.2,-8.6,.5)],.17,roe); o=kasse(1.0,1.6,.3,roe,.1); o.location=(4.5,-5.2,2.0); o.rotation_euler=(0,0,.6); foto('troeje',16.4,17.4,46,cy=-1.)
BYG['troeje']=_troeje
def _scan2(navn,model,cm,w,h,ppc,rot=(0,0,0),fil=None): BYG[navn]=lambda: (hent(model,cm,rot,fil),foto(navn,w,h,ppc))
_scan2('and_','rubber_duck_toy',10,11,11,60); _scan2('and_side','rubber_duck_toy',10,12,12,60,rot=(-90,0,0)); _scan2('and_side2','rubber_duck_toy',10,12,12,60,rot=(0,90,0)); _scan2('faelde','mousetrap',13,14,14,60); _scan2('kamera','Camera_01',13,16,16,50,rot=(-90,0,0),fil='Camera_01_')

@ting
def kumme():
    """toilet set lige oppefra: braet, kumme, haengsler og kanten af cisternen. Vandet tegnes i filmen"""
    po=mat((.86,.87,.87),.10,coat=.6); po2=mat((.90,.90,.89),.22,coat=.3)
    b=dreje([(7.2,0),(7.5,2.5),(7.3,3.3),(6.7,3.55),(5.6,3.4),(5.15,2.8),(4.3,1.5),(3.0,.6),(1.6,.12),(.0,.08)],po,120); b.scale=(1,1.22,1); b.location=(0,-.6,0)
    s=dreje([(4.75,3.75),(4.95,4.15),(5.6,4.5),(6.6,4.45),(7.15,4.1),(7.2,3.7)],po2,140); s.scale=(1,1.24,1); s.location=(0,-.6,0)
    for x in (-2.6,2.6): o=kasse(2.0,1.1,1.0,po2,.3); o.location=(x,8.35,4.3); [dreje([(0,.55),(.34,.5),(.38,.3),(.38,0)],mat((.75,.76,.78),.15,1.),32).__setattr__('location',(x,8.35,4.6))]
    o=kasse(14.6,3.0,5.2,po,.7,6); o.location=(0,10.2,3.0); dreje([(0,.4),(.8,.38),(.9,.2),(.9,0)],mat((.75,.76,.78),.12,1.),48).location=(0,10.2,5.6); foto('kumme',15.4,21.6,44,cy=1.4)
@ting
def hvidloeg():
    s=90; n=int(6.0*s); X,Y=np.meshgrid(np.linspace(-3,3,n),np.linspace(3,-3,n)); R=np.hypot(X,Y); a=np.arctan2(Y,X); r=np.random.default_rng(3); u=a*9/(2*np.pi)+.25*np.sin(a*2); la=np.abs(np.sin(u*np.pi))**.5; rk=2.62*(1+.03*np.cos(9*a)+.03*np.sin(2*a)); q=np.clip(R/rk,0,1); Z=2.7*np.sqrt(np.clip(1-q**2.6,0,1))*(.86+.14*la*np.clip(q*2,0,1))+1.7*np.exp(-(R/.42)**2)+.04*G(r.standard_normal((n,n)),2)*2; m=np.clip((1-R/rk)*rk*s/1.5,0,1)
    st=np.interp((a+np.pi)/(2*np.pi)*719,np.arange(720),nd.gaussian_filter1d(r.random(720),1.2,mode='wrap')); st=(st-st.min())/(st.max()-st.min()); lil=np.clip((st-.45)*2.2,0,1)*np.clip(q*1.5-.25,0,1); f=np.dstack([.93-.26*lil,.90-.42*lil,.86-.16*lil,np.ones((n,n))]).astype(np.float32); sn=np.clip(1-(R/.36)**6,0,1)[...,None]; f[...,:3]=f[...,:3]*(1-sn)+np.array([.72,.62,.44])*(.75+.25*np.cos(R*40))[...,None]*sn; hoejde(G(Z,1.6)+.05,6.0,bmat(f,.38,alfa=False,sss=.12),m,1); foto('hvidloeg',6.4,6.4,72)
