"""FROM THE HOOD – Gips & Guld. Én tagning gennem modellen (0–36,2 s) + mørk scene (36,2–48) + finale (48–55)."""
from core import *
GS=26.; GP=Vector((0,10.,-27.6))         # kæmpen
GR=(0,-7.2)                              # pytten hvor vennerne står
MU=Vector((0,-9.5,0))                    # mudderhullet
TT=Vector((0,-26.,0))                    # drejeskiven
class Giant:
    def __init__(s,ctx,mood='sad'):
        M=ctx.M; s.r,s.o=fig(ctx,'hero_stand',GP,0,GS); old=headof(s.o); mb=old.matrix_basis.copy()
        for x in figs.collect(old): bpy.data.objects.remove(x)
        s.hals(M)
        H=figs.hero_head(M,mood=mood,lid=.34,beard=None); s.H=H; H.skin.modifiers[0].levels=H.skin.modifiers[0].render_levels=2; H.root.parent=s.r; H.root.matrix_parent_inverse=Matrix(); H.root.matrix_basis=mb; H.root.rotation_mode='XYZ'; s.hr=H.root; s.base=H.root.rotation_euler.copy()
        bpy.context.view_layer.update(); s.mw=H.root.matrix_world.copy(); s.E=[s.mw@Vector(e.location) for e in H.eyes]; s.side=0 if s.E[0].x>0 else 1
        dg=bpy.context.evaluated_depsgraph_get(); from mathutils.bvhtree import BVHTree; e=H.skin.evaluated_get(dg); me=e.to_mesh(); s.bv=BVHTree.FromPolygons([tuple(v.co) for v in me.vertices],[tuple(p.vertices) for p in me.polygons]); e.to_mesh_clear()
    def hals(s,M):
        """glat hals og foret krave i nærbilledet (i stedet for råmodellens takkede kant)"""
        for k,v in s.o.items():
            if k.startswith('hero_stand_neck'): v.hide_render=True
        n=96; V_=[];F_=[]; TA=[-90,-60,-45,-30,-15,0,15,30,45,60,90]; TR=[.070,.072,.0755,.083,.0885,.093,.0955,.0945,.095,.095,.095]; TZ=[1.600,1.598,1.593,1.588,1.578,1.565,1.550,1.534,1.525,1.518,1.512]
        for j in range(8):          # skørt ned i trøjen -> kravens midte -> foret ind mod halsen -> hals op i hovedet
            for i in range(n):
                a=360*i/n-90; b_=a if a<=90 else 180-a; rc=float(np.interp(b_,TA,TR)); zc=float(np.interp(b_,TA,TZ)); w=ss(lin(b_,-70,10))
                r_,z_=[(mix(.074,.106,w),1.455),(mix(.073,.103,w),mix(1.53,1.50,w)),(rc,zc-.006),(rc*.93,zc+.004),(rc*.84,zc-.004),(.058,zc-.020),(.053,1.612),(.050,1.66)][j]
                V_.append((r_*math.cos(R(a)),.02+r_*math.sin(R(a)),z_))
        for j in range(7):
            for i in range(n): F_.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        me=bpy.data.meshes.new('hals'); me.from_pydata(V_,[],F_); me.materials.append(M['cloth']); me.polygons.foreach_set('use_smooth',[True]*len(F_)); o=bpy.data.objects.new('hals',me); bpy.context.scene.collection.objects.link(o); o.parent=s.r; o.matrix_parent_inverse=Matrix(); u=o.modifiers.new('s','SUBSURF'); u.levels=u.render_levels=2
    def face(s,x,z):
        h=s.bv.ray_cast(Vector((x,-.6,z)),Vector((0,1,0))); return h[0],h[1]
def tear(ctx,g,sx=1,t0=2.62,t1=3.50,w0=2.10,fall=None,name='tear'):
    """guldtåre: samler sig på det nedre låg, løber ned ad kinden"""
    H=g.H; M=ctx.M; ex=.0440*sx; cz=[e.location.z for e in H.eyes][0]; ey=H.eyes[0].location.y
    # nedre lågkant: hvor huden ligger foran øjet
    P=[]
    for i in range(23):
        x=ex+(i/22-.5)*.054; best=None
        for k in range(60):
            z=cz-.002-k*.0006; h,_=g.face(x,z); d=.0384**2-(x-ex)**2-(z-cz)**2; ye=ey-math.sqrt(d) if d>0 else 9
            if h is not None and h.y<ye-.0002: best=(x,min(h.y,ye)-.0006,z+.0010); break
        if best and best[2]<cz-.006: P.append(best)
    m_=len(P)//2; P=[p for i,p in enumerate(P) if abs(p[0]-ex)<.0235]; ZZ=np.convolve([P[0][2]]*2+[p[2] for p in P]+[P[-1][2]]*2,np.ones(5)/5,'valid'); P=[(p[0],p[1],float(z)) for p,z in zip(P,ZZ)]
    well=curve(name+'_well',P,.0024,M['gold'],radii=[.25+1.*math.sin(math.pi*i/(len(P)-1))**.8 for i in range(len(P))],res=4); well.parent=H.root; well.matrix_parent_inverse=Matrix()
    # løb
    x0=ex+.004*sx; Q=[]; zb=P[len(P)//2][2]; n=46
    for i in range(n+1):
        u=i/n; z=zb-u*(zb-.006); x=x0+.010*sx*math.sin(u*2.6)-.012*sx*u*u+.0016*math.sin(u*17); h,nn=g.face(x,z)
        if h is None or (Q and h.y>Q[-1].y+.012): break
        Q.append(h+nn*.0012)
    n=len(Q)-1
    tr=curve(name+'_trail',Q,.0032,M['gold'],radii=[.75+.22*math.sin(i*.9)-.20*i/n for i in range(n+1)],res=4,poly=True); tr.data.bevel_factor_mapping_end='SPLINE'; tr.parent=H.root; tr.matrix_parent_inverse=Matrix()
    dr=uvs(name+'_drop',.0070,M['gold'],seg=28,rings=18); dr.parent=H.root; dr.matrix_parent_inverse=Matrix(); co=get_co(dr.data); co[:,2]*=np.where(co[:,2]>0,1.55,1.); co[:,:2]*=(1-np.clip(co[:,2:3]/.0125,0,1)*.62); co[:,1]*=.75; set_co(dr.data,co)
    def fx(t):
        k=seg(t,w0,t0); well.hide_render=k<=.02; well.data.bevel_depth=.0024*k*(1-.35*seg(t,t0,t1)); u=lin(t,t0,t1); u=u**1.25; e=.06*ss(lin(t,t0-.18,t0))*(u<=0)+u; tr.hide_render=t<t0; tr.data.bevel_factor_end=max(.002,u); i=min(n-1,int(u*n)); f=u*n-i; dr.location=Vector(Q[i]).lerp(Vector(Q[i+1]),f)-Vector((0,0,.001)); s_=seg(t,t0-.30,t0+.05); dr.scale=(s_,)*3; dr.hide_render=s_<=.02 or (t>t1 and fall is not None)
    ctx.fx.append(fx); return g.mw@Vector(Q[-1])
def A_giant(ctx):
    M=ctx.M; g=ctx.giant=Giant(ctx); E=g.E[g.side]; ctx.E=E
    lid0=[l.rotation_euler[0] for l in g.H.lidobjs]
    def lids(t):
        # åbner på "I'm", blinker blødt på cryin', lukker lidt efter tårerne
        k=keys(t,[(0,.95),(1.10,.95),(1.24,.26),(2.0,.30),(2.12,.62),(2.28,.36),(3.0,.40),(8,.42)]); g_=int(t*12)/12; 
        for l in g.H.lidobjs: l.rotation_euler[0]=R(-62)*(1-k)+R(8)*k
        a=keys(t,[(0,0),(1.2,0),(1.42,R(5)),(2.2,R(4)),(2.7,R(12)),(3.6,R(16)),(4.2,R(24)),(48,R(20)),(49.5,R(4))]); bz=keys(t,[(1.36,0),(1.46,R(-7)),(1.8,R(-7)),(1.9,R(3)),(2.6,0),(48,0)])
        for e in g.H.eyes: e.rotation_euler=(a,0,bz)
    ctx.fx.append(lids); sd=1 if E.x>0 else -1
    J=tear(ctx,g,sd,2.62,3.52,2.10,fall=True,name='tearA'); tear(ctx,g,-sd,3.02,4.6,2.5,name='tearB'); ctx.J=J
    if ctx.need(0,4.4):
        d=uvs('drop',.17,M['gold'],seg=32,rings=20); t0,t1=3.52,4.12; W=Vector((GR[0],GR[1],0.))
        def fall(t):
            u=lin(t,t0,t1); d.hide_render=not(t0<=t<t1); p=J.lerp(W,u**1.15); p.z=J.z*(1-u*u)+.05; d.location=p; v=1+.7*u; d.scale=(1/math.sqrt(v),1/math.sqrt(v),v)
        bake(ctx,d,lambda t:dict(loc=(lambda u:(mix(J.x,W.x,u**1.15),mix(J.y,W.y,u**1.15),J.z*(1-u*u)+.05))(lin(t,t0,t1)),scale=(.8,.8,1.35))); show(ctx,d,[(t0,t1)])
def dropat(ctx,t): u=lin(t,3.52,4.12); J=ctx.J; return Vector((mix(J.x,GR[0],u**1.15),mix(J.y,GR[1],u**1.15),J.z*(1-u*u)+.05))
# ---------- mudderflade der kan røre sig ----------
class Mud:
    def __init__(s,o): s.o=o; s.c=get_co(o.data).copy(); s.w=np.empty(len(s.c),np.float32); o.data.attributes['wet'].data.foreach_get('value',s.w); s.f=[]; s.dirty=False
    def add(s,x,y,r,fn): d=np.hypot(s.c[:,0]-x,s.c[:,1]-y); i=np.where(d<r)[0]; s.f.append((i,d[i],fn))
    def at(s,t):
        c=None
        for i,d,fn in s.f:
            z=fn(t,d)
            if z is None: continue
            if c is None: c=s.c.copy()
            c[i,2]+=z
        if c is not None or s.dirty: set_co(s.o.data,s.c if c is None else c); s.dirty=c is not None
def ring(t,d,t0,amp=.07,v=2.6,lam=.42,life=1.6):
    a=t-t0
    if a<0 or a>life: return None
    f=v*a; return amp*np.exp(-((d-f)/(.32+.25*a))**2)*np.cos((d-f)*2*math.pi/lam)*(1-a/life)**1.4
def candle(ctx,x,y,t0,h=.42,seed=0):
    """gravlys: hvidt stearin + guldflamme"""
    M=ctx.M; r=empty('candle',(x,y,0)); B=MB(); B.cyl(0,0,0,h,.075,20,0,.070); b=B.obj('wax',[M['trim']],True); b.parent=r
    for k in range(5): a=k*1.3+seed; L=.10+.08*((k*37)%5)/5; d=curve('drip',[(.075*math.cos(a),.075*math.sin(a),h),(.082*math.cos(a),.082*math.sin(a),h-L*.6),(.080*math.cos(a),.080*math.sin(a),h-L)],.014,M['trim'],radii=[.7,1,1.5]); d.parent=r
    w=curve('wick',[(0,0,h-.01),(.004,0,h+.045)],.005,M['iron']); w.parent=r; fm=ctx.M.get('flame') or flat('flame',(1,.6,.2),.5,(1,.60,.16),16.); ctx.M['flame']=fm
    V=uvs('flame',.045,fm,seg=20,rings=16); co=get_co(V.data); co[:,2]=np.where(co[:,2]>0,co[:,2]*2.7,co[:,2]*1.1); co[:,:2]*=(1-np.clip(co[:,2:3]/.121,0,1)**1.4*.96); set_co(V.data,co); V.parent=r; V.location=(.004,0,h+.085); L=point('fl',(x,y,h+.22),0,.05,(1,.60,.24))
    def fx(t):
        k=outback(lin(t,t0,t0+.22)); f=1+.16*mnoise.noise(Vector((t*7,seed,0))); g=int(t*12)/12; V.scale=(k*(1.05-.1*f),k,k*f); V.rotation_euler=(R(5)*mnoise.noise(Vector((g*3,seed,5))),R(8)*mnoise.noise(Vector((g*3,seed,9))),0); L.data.energy=9*k*f; V.hide_render=t<t0; u=outback(lin(t,t0-.30,t0-.05)); r.scale=(max(u,.001),)*3
    show(ctx,r,[(t0-.30,13.50)]); ctx.fx.append(fx); return r
CREW={'ace_stand':(-1.62,-6.30,-6),'jay_relax':(-.80,-5.72,8),'hero_boss':(.03,-5.42,0),'twi_relax':(.86,-5.72,-8),'cuz_stand':(1.66,-6.30,8)}
LOST={'jay_relax':4.28,'twi_relax':4.52}
def B_crew(ctx):
    M=ctx.M; ctx.crew={}; dust=flat('dust',(.30,.29,.275),.9)
    for n,(x,y,a) in CREW.items():
        r,o=fig(ctx,n,(x,y,-.02),R(a)); h=headof(o); ctx.crew[n]=(r,o); ph=(x*3.7)%1
        if n in LOST:
            show(ctx,r,[(3.2,LOST[n]+.85)]); d=Dust(ctx,'dust_'+n,r,dust,LOST[n],.62,h=1.95,seed=len(n)); ctx.fx.append(lambda t,d=d,a0=LOST[n]-.05:(d.at(t),setattr(d.o,'hide_render',t<a0 or t>13.5))); candle(ctx,x,y-.22,LOST[n]+.62,seed=x)
            hb=h.rotation_euler.copy(); bake(ctx,h,lambda t,hb=hb,ph=ph:dict(rot=(hb.x+R(keys(t,[(4,0),(4.3,9),(4.6,14)])),hb.y,hb.z)),2); continue
        show(ctx,r,[(3.2,13.50 if n!='hero_boss' else 9.35)]); hb=h.rotation_euler.copy()
        def body(t,x=x,y=y,a=a,n=n): u=seg(t,6.35,7.0); s=.010*math.sin(2*math.pi*(t-BEAT0)/(2*P0)); return dict(loc=(x,y,-.02),rot=(0,s*.6,R(a)+u*R(-24)+s))
        def hd(t,hb=hb,n=n,x=x):
            look=keys(t,[(4.25,0),(4.55,R(-26) if x<0 else (R(24) if x>.5 else R(-20))),(5.6,R(-20) if x<0 else R(20)),(6.3,0),(6.9,R(-22)),(9,R(-22))]); dn=keys(t,[(4.2,0),(4.6,10),(5.7,8),(6.2,-3),(7.0,0)]); 
            kn=0
            for b in beats(7.1,9.2): kn=max(kn,(7. if t<7.85 else 12.)*math.exp(-9*max(0,t-b))*(t>=b-.001))
            return dict(rot=(hb.x+R(dn+kn),hb.y,hb.z+look))
        bake(ctx,r,body,2); bake(ctx,h,hd,2)
    if ctx.need(13.3,16): sw=Smoke('sweep',9000,dust,13.40,((-2.4,-6.9,.02),(2.4,-5.5,1.7)),2.4,(.012,.050),seed=77,life=2.0,rise=.8); ctx.fx.append(sw.at)
    ctx.mud.add(GR[0],GR[1],4.,lambda t,d:ring(t,d,4.12,.085,3.0,.5,1.5))
    s=Burst('gsplash',150,M['gold'],4.12,(GR[0],GR[1],.02),1.7,3.4,(.006,.026),seed=4,area=(.05,.05)); ctx.fx.append(s.at)
    V=[(0,0,.022)];n=64
    for k_ in(.55,1.):
        for i in range(n): a=2*math.pi*i/n; q=.46*k_*(1+.20*math.sin(a*3+1)+.11*math.sin(a*5)+.07*math.sin(a*9+2)); V.append((q*math.cos(a)*1.25,q*math.sin(a),.020 if k_<1 else -.004))
    F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)]; gp=mesh('gpuddle',V,F,ctx.M.setdefault('gliq',gold('gliq',.10,bump=.02)),True); gp.location=(GR[0],GR[1],height(ctx,GR[0],GR[1])); bake(ctx,gp,lambda t:dict(scale=(lambda k:(k,k,1))(max(.001,1-math.exp(-3.4*max(0,t-4.12)))))); show(ctx,gp,[(4.12,15.)])
def D_turn(ctx):
    M=ctx.M; r,o=fig(ctx,'hero_boss',TT+Vector((0,0,.17)),math.pi); h=headof(o); hb=h.rotation_euler.copy()
    # kompas-skive
    d=empty('disc',TT); B=MB(); B.cyl(0,0,-.05,.16,1.42,72); B.cyl(0,0,.16,.172,1.30,72); q=B.obj('plate',[M['trim']],False,.02,2); q.parent=d; T=MB()
    for k in range(48):
        a=2*math.pi*k/48; L=.20 if k%12==0 else .13 if k%4==0 else .07; c,s=math.cos(a),math.sin(a); w=.016 if k%4 else .026; r0,r1=1.24-L,1.24; T.V+=[(c*r0-s*w,s*r0+c*w,.180),(c*r0+s*w,s*r0-c*w,.180),(c*r1+s*w,s*r1-c*w,.180),(c*r1-s*w,s*r1+c*w,.180)]; i=len(T.V)-4; T.F.append((i,i+1,i+2,i+3)); T.M.append(0)
    tk=T.obj('ticks',[M['dark']]); tk.parent=d; ring_=torus('gring',1.31,.022,M['gold'],(0,0,.18),n=96,k=10); ring_.parent=d
    nd=MB(); nd.V=[(-.16,-.2,.012),(.16,-.2,.012),(0,1.16,.012),(0,-.1,.05),(-.10,-.2,.012),(.10,-.2,.012),(0,-1.0,.012)]; nd.F=[(0,1,2)[::1],(0,3,2),(3,1,2)]; nd.M=[0,0,0]; n1=nd.obj('needle',[M['gold']]); n1.parent=r; n1.location=(0,0,.012); n1.rotation_euler=(0,0,math.pi)
    n2=mesh('needle2',[(-.12,.2,.012),(.12,.2,.012),(0,-1.05,.012)],[(0,1,2)],M['iron']); n2.parent=r; n2.rotation_euler=(0,0,math.pi); n2.location=(0,0,.012)
    def ang(t):
        if t<11.22: return math.pi*(1-seg(t,10.42,10.98))+R(3)*math.sin((t-10.98)*26)*(t>10.98)
        a=t-11.22; return math.pi*(1-math.exp(-7.5*a)*math.cos(a*15.5))
    bake(ctx,r,lambda t:dict(loc=(TT.x,TT.y,.172),rot=(0,0,ang(t))),1); show(ctx,r,[(9.2,16.6)]); show(ctx,d,[(8.9,16.6)])
    bake(ctx,h,lambda t:dict(rot=(hb.x+R(keys(t,[(10.4,0),(10.9,4),(11.2,7),(11.5,-4),(12.4,-9),(13.4,-4),(13.5,-14),(15,-12)])),hb.y,hb.z+R(keys(t,[(10.4,0),(10.6,18),(11.1,0),(11.3,-16),(11.8,0)])))),2)
def E_letters(ctx):
    M=ctx.M; T=[13.45,13.52,13.60,13.68]; ctx.LT=T; dust=ctx.M.setdefault('pdust',flat('pdust',(.46,.45,.435),.95))
    for i,L in enumerate(ctx.S['letters']):
        x=L.location.x
        def f(t,i=i,x=x):
            u=lin(t,T[i]-.16,T[i]+.02); z=-13.8*(1-u**1.7) if u<1 else .42*math.exp(-13*(t-T[i]-.02))*math.sin(min(1.,(t-T[i]-.02)/.11)*math.pi) 
            return dict(loc=(x,0,z),rot=(0,R(1.2)*math.exp(-9*max(0,t-T[i]))*math.sin((t-T[i])*34)*(t>T[i]),0))
        bake(ctx,L,f); show(ctx,L,[(T[i]-.2,99)])
        if ctx.need(13,17):
            w=L['w']; s=Smoke(f'sm{i}',9000,dust,T[i]-.03,((x-w/2,-.9,.02),(x+w/2,-.1,.9)),4.6,(.014,.058),seed=i,life=2.6,rise=.85); ctx.fx.append(s.at); b=Burst(f'bl{i}',420,M['mud'],T[i]-.04,(x,-.5,.05),2.2,4.8,(.02,.085),seed=20+i,area=(w*.32,.2)); ctx.fx.append(b.at)
    # tårne bag rækkerne
    tw=[(-15.6,3.5,7,7,31),(-23.0,8.5,9,8,32),(15.9,4.5,8,7,33),(23.5,9.0,7,9,34),(-14.8,12.5,7,10,35),(15.2,13.5,7,9,36)]; ctx.tow=[]
    for k,(x,y,w,fl,sd) in enumerate(tw):
        o=building(f'tw{k}',M,w,6.,fl,4 if w<9 else 5,2.45,'walkup' if k%2 else 'court',sd,1,0,False,False,('tank',) if k%2 else ('ant','dish')); H=o['H']; t0=14.92+.045*k
        def f(t,x=x,y=y,w=w,H=H,t0=t0): u=lin(t,t0-.20,t0+.02); return dict(loc=(x-w/2,y,-(H+4.5)*(1-u**1.7) if u<1 else .5*math.exp(-12*(t-t0-.02))*math.sin(min(1.,(t-t0-.02)/.11)*math.pi)))
        bake(ctx,o,f); show(ctx,o,[(t0-.25,99)]); ctx.tow.append(o)
# ---------- F: hånden op af mudderet ----------
def height(ctx,x,y):
    if not hasattr(ctx,'hg'): c=ctx.mud.c; n=int(round((6.45*2)/.10))+1; ctx.hg=(c[:,2].reshape(-1,n),n)
    Z,n=ctx.hg; i=int(round((x+6.45)/(12.9)*(n-1))); j=int(round((y-YF)/(3.2-YF)*(Z.shape[0]-1))); return float(Z[min(max(j,0),Z.shape[0]-1),min(max(i,0),n-1)])
def blobs(ctx,name,objs,root,n,rad,mat,seed=0,zmax=None):
    """klatter af mudder siddende på figuren"""
    bpy.context.view_layer.update(); P=sample(objs,n,seed); mi=np.array(root.matrix_world.inverted()); Q=P@mi[:3,:3].T+mi[:3,3]; r=np.random.default_rng(seed); o=points(name,n,mat); setpts(o,Q,r.uniform(*rad,n)*np.where(r.random(n)<.8,.6,1.4)); o.parent=root; o.matrix_parent_inverse=Matrix(); return o
def F_hand(ctx):
    M=ctx.M; AS=4.2; r,o=fig(ctx,'arm_up',(0,0,0),0); bpy.context.view_layer.update(); hs=[v for k,v in o.items() if 'hands' in k][0]; c=get_co(apply_all(hs)); top=c[:,2].max(); mid=c[c[:,2]>top-.20].mean(0); wr=c[c[:,2]<c[:,2].min()+.05].mean(0); HA=R(120); off=Matrix.Rotation(HA,3,'Z')@Vector((-mid[0],-mid[1],0)); ctx.handtop=top
    # kæde viklet om håndleddet + hængende løkke med guldhus
    zc=top-.235; cx,cy=float(wr[0]*.4+mid[0]*.6),float(wr[1]*.4+mid[1]*.6); ch=empty('hch',(cx,cy,zc)); ch.parent=r; ch.matrix_parent_inverse=Matrix()
    for q,(dz,ti,rr) in enumerate(((0,16,.056),(.035,-12,.054))):
        pts=[Vector((rr*math.cos(a)*1.05,rr*.86*math.sin(a),dz+rr*math.tan(R(ti))*math.cos(a+.6))) for a in np.linspace(0,2*math.pi,60,endpoint=False)]; l=figs.links(pts,M['gold'],.0150,.0040,closed=True); l.parent=ch
    lp_=empty('lp'); lp_.parent=ch; lp_.rotation_euler=(0,0,-HA); lo=empty('loop',(0,-.056,0)); lo.parent=lp_; pts=[]
    for i in range(61): u=i/60*2-1; pts.append(Vector((u*.052*(1-.35*(1-abs(u))),-.012-.018*(1-u*u),-.33*(1-abs(u)**2.6)+.012)))
    l=figs.links(pts,M['gold'],.0150,.0040); l.parent=lo; H=type('q',(),{})(); 
    from heads import Head
    hh=Head.__new__(Head); hh.M=M; hh.root=lo; hh.parts=[]; pe=Head.housependant(hh,M['gold'],(0,-.036,-.325),1.9)
    blobs(ctx,'hblob',[x for x in figs.collect(r) if x.type=='MESH' and ('hands' in x.name or 'top' in x.name or 'cuff' in x.name)],r,260,(.004,.013),M['mud'],3)
    t0=17.93; Z0=-top*AS-.12; Z1=-top*AS+4.3; off=off*AS
    def f(t):
        if t<t0-.05:
            z=Z0
            for (tb,va,vb) in((17.25,0,.27),(17.48,.27,.42),(17.65,.42,.60)):
                if t>=tb: a=t-tb; z=Z0+(Z1-Z0)*(va+(vb-va)*(1-math.exp(-15*a)*math.cos(a*17)))
        elif t<21.1: a=t-(t0-.05); z=Z0+(Z1-Z0)*(.60+.40*(1-math.exp(-13*a)*math.cos(a*15)))
        else: z=mix(Z1,Z0-.2,seg(t,21.25,21.95)**1.3)
        g=int(t*12)/12; tr=R(2.4)*mnoise.noise(Vector((g*5,1,2))); ro=(R(-4)+tr,R(3)*mnoise.noise(Vector((g*4,5,2))),HA+R(8)*math.sin((t-t0)*2.2)*math.exp(-.8*max(0,t-t0))); q=Euler(ro).to_matrix()@Vector((mid[0]*AS,mid[1]*AS,-z)); return dict(loc=(MU.x-q.x,MU.y-q.y,z),rot=ro,scale=(AS,)*3)
    bake(ctx,r,f,1); show(ctx,r,[(17.2,21.98)]); bake(ctx,lo,lambda t:dict(rot=(R(16)*math.exp(-1.9*max(0,t-t0))*math.cos((t-t0)*8.5),R(22)*math.exp(-1.6*max(0,t-t0))*math.sin((t-t0)*7.4+.5),0)),1)
    def mud(t,d):
        if t<16.2 or t>22.0: return None
        if t<t0-.03:
            k=(.30*seg(t,16.26,16.40)+.25*seg(t,16.53,16.68)+.45*seg(t,17.0,17.24))*(1-.62*seg(t,17.25,17.36))*(1+.10*math.sin(t*31)); z=.60*k*np.exp(-(d/.70)**2)+.035*k*np.cos(d*7)*np.exp(-(d/1.7)**2)
            for (tb,am) in((16.28,.05),(16.55,.07),(17.27,.13),(17.50,.12),(17.67,.16)):
                w=ring(t,d,tb,am,3.4,.8,1.2); z=z if w is None else z+w
            return z
        a=t-t0+.03; e=1-seg(t,21.3,21.95); z=(.27*np.exp(-((d-.50)/.22)**2)-.10*np.exp(-(d/.30)**2))*min(1,a*9)*e; w=ring(t,d,t0-.02,.26,4.2,1.1,1.8); w2=ring(t,d,21.3,.10,3.2,.7,1.3); return z+(0 if w is None else w)+(0 if w2 is None else w2)
    ctx.mud.add(MU.x,MU.y,6.4,mud)
    if ctx.need(16.2,20.0):
        for k,(n,sp,up,rd) in enumerate(((900,3.2,8.4,(.022,.095)),(1700,4.4,6.0,(.010,.040)))): b=Burst(f'hb{k}',n,M['mud'],t0-.03,(MU.x,MU.y,.05),sp,up,rd,seed=50+k,area=(.40,.40),sink=(19.2,21.8)); ctx.fx.append(b.at)
        for q_,(tb,nb,ub) in enumerate(((16.27,40,1.8),(16.54,60,2.2),(17.26,420,4.6),(17.49,260,4.0),(17.66,420,5.4))): b=Burst(f'bub{q_}',nb,M['mud'],tb,(MU.x,MU.y,.20),2.0,ub,(.012,.060),seed=61+q_,area=(.36,.36)); ctx.fx.append(b.at)
# ---------- G: guldrevner hen ad jorden og op ad facaderne ----------
CW=[(16.24,0),(16.34,.13),(16.52,.15),(16.64,.31),(17.05,.33),(17.15,.40),(17.25,.41),(17.35,.58),(17.48,.59),(17.58,.70),(17.65,.71),(17.75,.84),(17.90,.86),(18.02,1.)]
def G_cracks(ctx):
    RC=[]
    M=ctx.M; seam=ctx.M['seam']=gold('seam',.22,emit=.0); X=[L.location.x for L in ctx.S['letters']]; C=[]; CR=[(19.02,19.40,19.98),(19.05,19.44,20.05),(20.52,20.88,21.42),(20.55,20.90,21.45)]
    for i,x in enumerate(X):
        a,b,c=CR[i]; w=block.GL[i][1]; xe=x+(w*.30 if i in(0,) else -w*.30 if i==3 else 0); P=jag((MU.x+.2*(1 if x>0 else -1),MU.y+.12,0),(xe,-.10,0),17,.34,i*3+1); P=[Vector((p.x,p.y,height(ctx,p.x,p.y)+.034)) for p in P]; k=Crack(P,.060,seam,a,b,seed=i,taper=False,flat=.30); C.append(k)
        r=random.Random(i+5)
        for q in range(3,15,2):
            p=P[q]; sg=r.choice((-1,1)); B=[p]; 
            for s in range(r.randint(2,5)): p=p+Vector((sg*r.uniform(.12,.42),r.uniform(-.05,.40),0)); p.z=height(ctx,p.x,p.y)+.028; B.append(p)
            u=q/17; ta=a+(b-a)*(1-(1-u)**(1/1.6)); C.append(Crack(B,.032,seam,ta,ta+.20,seed=q,flat=.30))
        for (pts,rad,ta,tb,_) in facade_paths(i,11+i*5,b,c-b,1.,3 if i in(1,2) else 3):
            o=Crack([Vector((p[0],-.035,p[1])) for p in pts],rad,seam,ta,tb,seed=len(pts)+i); o.o.parent=ctx.S['letters'][i]; o.o.matrix_parent_inverse=Matrix(); C.append(o)
    for q,(ax,ay,ln) in enumerate(((-.75,-.66,4.2),(.80,-.60,4.0),(-.15,-1.,5.0),(-1.,.05,3.6),(1.,.0,3.4),(.45,-.9,3.2))):
        n_=max(8,int(ln*3)); P=jag((MU.x+ax*.45,MU.y+ay*.45,0),(MU.x+ax*ln,MU.y+ay*ln,0),n_,.20,q*7+2); P=[Vector((p.x,p.y,height(ctx,p.x,p.y)+.034)) for p in P]; RC.append(Crack(P,.050,seam,17.95+.02*q,18.45+.05*q,seed=q+30,flat=.30))
        r=random.Random(q+60)
        for j in range(2,n_-2,3):
            p=P[j]; sg=r.choice((-1,1)); B=[p]
            for s_ in range(r.randint(2,4)): p=p+Vector((sg*r.uniform(.1,.34)*abs(ay)+ax*.18,-sg*r.uniform(.1,.34)*abs(ax)+ay*.18,0)); p.z=height(ctx,p.x,p.y)+.028; B.append(p)
            RC.append(Crack(B,.028,seam,18.05+.35*j/n_,18.25+.35*j/n_,seed=j,flat=.30))
    e=seam.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; seam.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.55,.14,1)
    def fx(t):
        for c in C: c.at(t)
        tw=max(t,17.95+.78*keys(t,CW)) if t>16.24 else 0
        for c in RC: c.at(tw)
        f=max(w_*math.exp(-4.5*max(0,t-h))*(t>=h-.03) for h,w_ in ((16.28,.45),(16.55,.6),(17.08,.4),(17.28,.8),(17.51,.7),(17.68,.85),(17.95,1.),(19.45,1.),(20.92,1.))); e.default_value=.25+2.4*f+(.9*seg(t,29,30) if t<48 else 0)
    ctx.fx.append(fx); ctx.crk=C+RC
# ---------- H: han rejser sig af mudderet ----------
def H_rise(ctx):
    M=ctx.M; W={}
    for k in ('skin','cloth','dark','hair'): m=M[k].copy(); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Coat Weight'].default_value=.9; b.inputs['Coat Roughness'].default_value=.10; W[k]=m
    r,o=fig(ctx,'hero_rise',MU,0); h=headof(o); hb=h.rotation_euler.copy()
    for x in figs.collect(r):
        if x.data and hasattr(x.data,'materials'):
            for i,m in enumerate(x.data.materials):
                for k in W:
                    if m==M[k]: x.data.materials[i]=W[k]
    ms=[x for x in figs.collect(r) if x.type=='MESH' and not any(k in x.name for k in('eye','lid','chain','pend','house','door','win','cuff.'))]
    blobs(ctx,'rblob',ms,r,900,(.004,.016),M['mud'],7)
    lid=[x for k,x in o.items() if k.split('.')[0]=='lid']
    Z=[(21.9,-2.06),(22.20,-2.02),(22.58,-1.62),(23.02,-1.55),(23.21,-1.50),(23.33,-1.10),(23.45,-1.16),(23.62,-1.13),(23.74,-.74),(23.84,-.80),(23.90,-.72),(24.00,-.10),(24.10,-.20),(24.3,-.17)]; T=PchipInterpolator([z[0] for z in Z],[z[1] for z in Z])
    bake(ctx,r,lambda t:dict(loc=(MU.x,MU.y,float(T(min(max(t,21.9),24.3)))),rot=(R(3)*math.sin(t*3.1),R(2.2)*math.sin(t*4.2),0)),1); show(ctx,r,[(21.95,24.25)])
    bake(ctx,h,lambda t:dict(rot=(hb.x+R(keys(t,[(22,8),(22.7,-14),(23.3,-15),(23.8,-10),(23.95,-27),(24.2,-16)])),hb.y,hb.z+R(5)*math.sin(t*2.3))),2)
    def lids(t):
        k=keys(t,[(22.45,1.),(22.62,1.),(22.72,.36),(23.2,.40),(23.28,.95),(23.36,.40),(24.2,.42)])
        for l in lid: l.rotation_euler[0]=R(-62)*(1-k)+R(8)*k
    ctx.fx.append(lids)
    def mud(t,d):
        if t<22.0 or t>25.4: return None
        k=seg(t,22.0,22.5); z=k*(.13*np.exp(-((d-.30)/.17)**2)+.03*np.sin(d*15-t*9)*np.exp(-(d/1.1)**2)*(1-seg(t,24.0,25)));
        for (a,m) in ((22.55,.06),(23.24,.10),(23.65,.10),(23.88,.17)):
            w=ring(t,d,a,m,2.6,.5,1.7); z=z if w is None else z+w
        return z*(1-.5*seg(t,24.2,25.3))
    ctx.mud.add(MU.x,MU.y,4.4,mud)
    rl=area('rejs',(-2.6,MU.y+2.9,4.4),(0,MU.y,.7),0,.9); rf=area('rejsf',(2.0,MU.y-3.2,4.6),(0,MU.y,.8),0,1.2); rl.data.spread=R(70); rf.data.spread=R(70); LC=bpy.data.collections.new('rejs'); [LC.objects.link(x) for x in figs.collect(r) if x.name not in LC.objects]; rl.light_linking.receiver_collection=LC; rf.light_linking.receiver_collection=LC; ctx.fx.append(lambda t:(setattr(rl.data,'energy',100*seg(t,22.3,22.6)*(t<24.245)),setattr(rf.data,'energy',52*seg(t,22.5,22.9)*(t<24.245))))
    for k,(n,sp,up,rd,t0) in enumerate(((620,1.7,4.2,(.010,.045),23.88),(900,2.4,3.0,(.004,.018),23.88),(160,.9,1.5,(.008,.03),22.55),(340,1.5,3.0,(.006,.032),23.23),(300,1.5,2.8,(.006,.030),23.64))): b=Burst(f'rb{k}',n,M['mud'],t0,(MU.x,MU.y,.05),sp,up,rd,seed=80+k,area=(.34,.22)); ctx.fx.append(b.at)
def crown(M,r=.128,h=.105):
    """guldkrone: bånd, takker, kugler og mørke sten"""
    root=empty('crown'); n=120; V=[];F=[]; k=7
    for i in range(n):
        a=2*math.pi*i/n; u=(i*k/n)%1; tz=.045+(h-.045)*(1-abs(u-.5)*2)**1.15; fl=1+.10*(tz/h)
        for (z,rr) in ((0,r),(.045,r*1.02),(tz,r*fl)): V.append((rr*math.cos(a),rr*math.sin(a),z))
    for i in range(n):
        j=(i+1)%n
        for q in range(2): F.append((i*3+q,j*3+q,j*3+q+1,i*3+q+1))
    o=mesh('crw',V,F,M['gold'],True); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.007; s.offset=1; o.parent=root
    for (z,rr) in ((.004,.0062),(.043,.0050)): t=torus('band',r*1.015,rr,M['gold'],(0,0,z),n=80,k=10); t.parent=root
    for i in range(k):
        a=2*math.pi*(i+.5)/k; b=uvs('ball',.0115,M['gold'],(r*1.10*math.cos(a),r*1.10*math.sin(a),h+.008),16,12); b.parent=root; a=2*math.pi*i/k; g=uvs('gem',.0105,M['pupil'],(r*1.05*math.cos(a),r*1.05*math.sin(a),.024),16,12,(1,1,1)); g.parent=root; t=torus('set',.0118,.0026,M['gold'],(r*1.045*math.cos(a),r*1.045*math.sin(a),.024),(R(90),0,a+R(90)),18,8); t.parent=root
    return root
RH=None
# ---------- I+J: krone, huset vokser, guldplader på vippen ----------
def IJ_king(ctx):
    M=ctx.M; W,Dp,FL=5.2,4.4,4; TY=MU.y+1.45; tw=building('ktower',M,W,Dp,FL,3,2.45,'walkup',77,1,0,False,False,()); H=tw['H']-.28; ctx.RH=H; t0=25.50
    # ryd tagets hætter: tårnet bruger eget tag
    def up(t):
        if t<t0-.16: return -H-.6
        u=lin(t,t0-.16,t0+.30); return -(H+.6)*(1-outexp(u)) if u<1 else .10*math.exp(-9*(t-t0-.30))*math.sin((t-t0-.30)*30)
    bake(ctx,tw,lambda t:dict(loc=(-W/2,TY-Dp/2,up(t)))); show(ctx,tw,[(25.3,48.0)]); hz=lambda t:max(-.02,up(t)+H)
    r,o=fig(ctx,'hero_boss',MU,0); h=headof(o); hb=h.rotation_euler.copy(); 
    def hf(t):
        z=hz(t); y=MU.y+seg(t,25.95,26.5)*1.35; b=.014*abs(math.sin(math.pi*(t-BEAT0)/P0)); return dict(loc=(0,y,z-b),rot=(0,R(1.6)*math.sin(math.pi*(t-BEAT0)/P0),R(3)*math.sin(t*1.3)))
    bake(ctx,r,lambda t:hf(t if t<26.2 else int(t*12+1e-6)/12),1); show(ctx,r,[(24.25,29.32)])
    bake(ctx,h,lambda t:dict(rot=(hb.x+R(keys(t,[(24.1,-4),(24.36,-5),(24.42,9),(24.62,-11),(25.2,-12),(25.45,-10),(25.56,8),(25.9,-8)])+(nod(t,7.) if t>26.2 else 0)),hb.y+R(keys(t,[(24.36,0),(24.43,4),(24.7,0)])),hb.z+R(keys(t,[(24.5,0),(24.78,12),(25.1,8),(25.5,0),(27.2,0),(27.5,-14),(28.7,-14),(28.85,-20)])))),2)
    cr=crown(M); cr.parent=h; cr.matrix_parent_inverse=Matrix(); T=24.39
    def cf(t):
        a=t-T; z=.268; 
        if a<0: z+=5.*(-a)+4.9*a*a*2.2 if a>-.5 else 5; tl=R(26)*min(1,-a*3)
        else: z+=.045*abs(math.sin(a*17))*math.exp(-8*a); tl=R(7)*math.exp(-6*a)*math.cos(a*22)
        return dict(loc=(0,-.024,z),rot=(R(6)+tl,R(-5)+tl*.5,a*4.*(a<0)),scale=(1.05,1.12,1.05))
    bake(ctx,cr,cf); show(ctx,cr,[(23.9,29.32)])
    g=Burst('kspark',150,M['gold'],T,(MU.x,MU.y,1.86),1.1,1.9,(.003,.010),seed=5,area=(.08,.08)); ctx.fx.append(g.at); g2=Burst('kspark2',220,M['gold'],24.76,(MU.x,MU.y-.1,2.5),1.0,1.2,(.003,.009),seed=6,area=(.5,.3)); ctx.fx.append(g2.at)
    if ctx.need(25.2,28): 
        b=Burst('tb',900,M['mud'],t0-.12,(0,MU.y-1.6,.1),3.0,5.5,(.015,.07),seed=9,area=(1.7,.9)); ctx.fx.append(b.at); s=Smoke('ts',5200,ctx.M.setdefault('pdust',flat('pdust',(.46,.45,.435),.95)),t0-.05,((-3,MU.y-2.9,.05),(3,MU.y-2.1,1.2)),3.0,(.010,.036),seed=3,rise=.9); ctx.fx.append(s.at)
    if not ctx.need(25.9,29.6): return
    # ---- vippen ----
    P=empty('seesaw',(0,MU.y+.22,H)); show(ctx,P,[(25.3,29.32)]); 
    B=MB(); B.V=[(-.34,-.26,0),(.34,-.26,0),(.34,.26,0),(-.34,.26,0),(-.05,-.20,.44),(.05,-.20,.44),(.05,.20,.44),(-.05,.20,.44)]; B.F=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]; B.M=[0]*5; piv=B.obj('pivot',[M['trim']],False,.02,2); piv.parent=P
    pl=empty('plank',(0,0,.47)); pl.parent=P; B=MB(); B.box(-2.02,-.24,-.035,2.02,.24,.035); 
    for x in(-1.7,1.7): B.box(x-.02,-.20,.03,x+.02,.20,.06)
    q=B.obj('plk',[M['dark']],bevel=.014); q.parent=pl; ax=MB(); ax.cyl(0,0,-.27,.27,.045,18); q=ax.obj('axle',[M['gold']],True); q.rotation_euler=(R(90),0,0); q.parent=pl
    HT=[26.92,27.22,27.59,27.97,28.34,28.80]; AN=[(-1,R(-11)),(26.92,R(-7)),(27.22,R(-3)),(27.59,R(1)),(27.97,R(4.5)),(28.34,R(7)),(28.80,R(12.5))]
    def ang(t):
        a=AN[0][1]
        for (h_,v),(h0,v0) in zip(AN[1:],AN[:-1]):
            if t>=h_: a=v0+(v-v0)*(1-math.exp(-15*(t-h_))*math.cos((t-h_)*24)) 
        return a
    bake(ctx,pl,lambda t:dict(rot=(0,ang(t),0))); bake(ctx,P,lambda t:dict(scale=(max(.001,outback(lin(t,26.0,26.28))),)*3))
    big=1.0
    for i,h_ in enumerate(HT):
        R0=.50 if i<5 else .60; th=.062 if i<5 else .10; d=empty(f'rec{i}'); d.parent=pl; c=MB(); c.cyl(0,0,0,th,R0,96); e=c.obj('disc',[M['gold']],False,.006,2); e.parent=d
        for rr in np.arange(.20,R0-.03,.028): t_=torus('gr',float(rr),.0032,M['gold'],(0,0,th),n=72,k=6); t_.parent=d
        l=MB(); l.cyl(0,0,th,th+.006,.155,48); e=l.obj('label',[M['dark']]); e.parent=d; e2=torus('lab',.155,.005,M['gold'],(0,0,th+.004),n=48,k=8); e2.parent=d; hl=MB(); hl.cyl(0,0,th+.004,th+.010,.018,16); e=hl.obj('hole',[M['trim']]); e.parent=d
        z0=.036+i*.063; x0=1.42+.03*math.sin(i*2.3); y0=.02*math.cos(i*1.7)
        def rf(t,h_=h_,z0=z0,x0=x0,y0=y0,i=i):
            a=t-h_
            if a<0: k=min(1,-a/.42); return dict(loc=(x0+.1*k,y0,z0+3.8*k**1.5),rot=(R(82)*min(1,k*1.5),R(-14)*k,0))
            return dict(loc=(x0,y0,z0+.03*abs(math.sin(a*26))*math.exp(-10*a)),rot=(0,0,0))
        bake(ctx,d,rf); show(ctx,d,[(h_-.42,29.32)])
    # de andre på den venstre ende
    for k,(n,x,rz) in enumerate((('jay_relax',-1.66,14),('ace_stand',-1.02,4))):
        f,oo=fig(ctx,n,(0,0,0),0,.80); f.parent=P; f.matrix_parent_inverse=Matrix(); hh=headof(oo); hq=hh.rotation_euler.copy()
        def pf(t,x=x,rz=rz,k=k):
            a=ang(t); hop=0; 
            for h_,v in zip(HT,(.05,.05,.07,.07,.09,1.30)):
                b=t-h_-.02; T_=.26 if v<.2 else .92
                if 0<b<T_: hop=max(hop,v*4*(b/T_)*(1-b/T_)*(1.15 if k==0 else .85))
            return dict(loc=(x*math.cos(a),0,.51-x*math.sin(a)+hop),rot=(0,a*.55+R(5)*math.sin(t*9+k)*(hop>.1),R(rz)))
        bake(ctx,f,pf); show(ctx,f,[(25.3,29.32)]); bake(ctx,hh,lambda t,hq=hq,k=k:dict(rot=(hq.x+R(keys(t,[(26.8,8),(27.0,-14),(28.7,-8),(28.85,16),(29.2,10)])),hq.y,hq.z+R(keys(t,[(26.8,0),(27.0,26),(29,30)])))),2)
    # højttalertårne
    for sx in(-1,1):
        for lv in(0,1):
            sp=empty('spk',(sx*2.02,MU.y+2.75,H+lv*1.02)); sp.rotation_euler=(0,0,R(-14*sx)); B=MB(); B.box(-.46,-.36,0,.46,.36,1.0); c=B.obj('cab',[M['iron']],False,.03,2); c.parent=sp
            for (z,rr) in ((.40,.30),(.82,.115)):
                t_=torus('sur',rr,.028,M['gold'],(0,-.365,z),(R(90),0,0),48,10); t_.parent=sp; cn=empty('cone',(0,-.35,z)); cn.parent=sp; V=[];F=[];n=40
                for (a_,b_) in ((1.,0.),(.55,.09),(.36,.115)):
                    for i in range(n): V.append((rr*a_*math.cos(2*math.pi*i/n),b_,rr*a_*math.sin(2*math.pi*i/n)))
                for j in range(2):
                    for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
                c=mesh('cn',V,F,M['dark'],True); c.parent=cn; dm=uvs('dust',rr*.38,M['gold'],(0,.125,0),24,12,(1,.45,1)); dm.parent=cn
                def pump(t,z=z):
                    k=max([math.exp(-11*(t-b))*(1. if b<28.85 else 1.9) for b in beats(25,28.8)+[28.93,29.11,29.29] if t>=b-.001] or [0]); return dict(loc=(0,-.35-.075*k,z),scale=(1+.10*k,)*3)
                bake(ctx,cn,pump)
            show(ctx,sp,[(25.3,29.32)])
# ---------- K+L+M: nattevagt på trappen, masken, guldblodet, tavshed ----------
DY=-21.28
def KLM_stoop(ctx):
    M=ctx.M; sh=figs; Y=(DY+.40,DY-.42)
    # hvor langt under sædet er skoene?
    def seat(name,y,rz):
        r,o=fig(ctx,name,(0,0,0),R(-90+rz)); bpy.context.view_layer.update(); zs=min(float(np.min((get_co(x.data)@np.array(x.matrix_world)[:3,:3].T+np.array(x.matrix_world)[:3,3])[:,2])) for k,x in o.items() if '_sole' in k); r.location=(CX-.74,y,.165-zs); return r,o,.165-zs
    hr,ho,hz=seat('hero_sit',Y[0],-7); cr,co_,cz=seat('cuz_sit',Y[1],7); bpy.context.view_layer.update(); ctx.sit=(hr,cr)
    for r in(hr,cr): show(ctx,r,[(28.9,36.3)])
    cu=MB()
    cu.box(CX-1.02,DY-1.30,-.2,CX-.02,DY+1.30,.60); cu.box(CX-1.07,DY-1.35,.60,CX-.02,DY+1.35,.665)
    c=cu.obj('porchblk',[M['trim']],bevel=.02,seg=2)
    st_=MB(); 
    for sg in(-1,1):
        for q in range(2): a_=DY+sg*(1.30+.34*q); b_=DY+sg*(1.30+.34*(q+1)); st_.box(CX-1.02,min(a_,b_),-.2,CX-.02,max(a_,b_),.44-.18*q)
    st_.obj('sidesteps',[M['trim']],bevel=.02,seg=2)
    hh,ch=headof(ho),headof(co_); a,b=hh.rotation_euler.copy(),ch.rotation_euler.copy()
    def h1(t): return dict(rot=(a.x+R(keys(t,[(29,4),(30.1,4),(30.25,-6),(31,-3),(32.4,0),(33.9,0),(34.2,-2),(35,-2)])+nod(t,3.5)*(t<34)),a.y,a.z+R(keys(t,[(29.6,0),(30.55,0),(30.8,30),(31.3,26),(31.6,0),(32.2,0),(32.55,34),(33.2,30),(33.9,8),(34.3,0),(35,0)]))))
    def h2(t): return dict(rot=(b.x+R(keys(t,[(29,10),(30.6,10),(30.78,-4),(32,2),(32.45,14),(32.7,-3),(35,0)])+nod(t,3.,.5)),b.y,b.z+R(keys(t,[(30.6,-8),(30.8,-30),(31.4,-22),(31.7,4),(32.2,0),(32.75,-12),(33.5,-16),(34.4,-26),(35,-26)]))))
    bake(ctx,hh,h1,2); bake(ctx,ch,h2,2)
    # strikmaske (shiesty) der ruller ned
    sk=[x for k,x in co_.items() if k.startswith('cuz_skin')][0]; me=apply_all(sk); inv=np.array(ch.matrix_world.inverted()); q=get_co(me); q=q@inv[:3,:3].T+inv[:3,3]; me2=bpy.data.meshes.new('m'); keep=(q[:,2]>-.012)&(q[:,2]<.232)&~((np.abs(q[:,0])<.082)&(q[:,2]>.146)&(q[:,2]<.196)&(q[:,1]<-.03)); idx=-np.ones(len(q),int); idx[np.where(keep)[0]]=np.arange(keep.sum()); F=[tuple(int(idx[i]) for i in p.vertices) for p in me.polygons if all(keep[i] for i in p.vertices)]
    mk=mesh('shiesty',q[keep],F,None,True); N=np.empty(len(mk.data.vertices)*3); mk.data.vertices.foreach_get('normal',N); N=N.reshape(-1,3); p0=get_co(mk.data); rib=.0012*np.cos(p0[:,2]*520); set_co(mk.data,p0+N*(.0088+rib)[:,None]); mm=M['mask'].copy(); nt=mm.node_tree; out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]; src=out.inputs[0].links[0].from_socket; tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); v=nt.nodes.new('ShaderNodeValue'); g=nt.nodes.new('ShaderNodeMath'); g.operation='LESS_THAN'; nt.links.new(sx.outputs[2],g.inputs[0]); nt.links.new(v.outputs[0],g.inputs[1]); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(g.outputs[0],mx.inputs[0]); nt.links.new(src,mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs[0]); mk.data.materials.append(mm); mk.parent=ch; mk.matrix_parent_inverse=Matrix()
    s_=mk.modifiers.new('so','SOLIDIFY'); s_.thickness=.005; s_.offset=1; roll=torus('mroll',.115,.0085,M['mask'],n=48,k=10); roll.parent=ch; roll.matrix_parent_inverse=Matrix()
    def mask(t):
        u=ss(lin(t,32.46,32.70)); z=mix(.215,-.02,u); v.outputs[0].default_value=z; mk.hide_render=t<32.44; roll.hide_render=not(32.44<t<32.74); w=1-.12*abs(z-.10)/.1; roll.location=(0,-.022,z); roll.scale=(w*.98,w*1.26,1)
    ctx.fx.append(mask)
    # guldåre fra bryst til bryst: raycast fra kameraet
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get(); T=[]
    for r in(hr,cr):
        for x in figs.collect(r):
            if x.type=='MESH' and not x.name.startswith(('hero_eye','cuz_eye','lid')): m_=apply_all(x); T.append(BVHTree.FromPolygons([tuple(p.co) for p in m_.vertices],[tuple(p.vertices) for p in m_.polygons]))
    def hit(y,z):
        best=None
        for t_ in T:
            h=t_.ray_cast(Vector((4.6,y,z)),Vector((1,0,0)))
            if h[0] is not None and (best is None or h[0].x<best.x): best=h[0]
        return best
    vein=M['vein']=gold('vein',.20,emit=1.); ve=vein.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; C=[]
    def onbody(P): 
        o=[]; 
        for (y,z) in P:
            h=hit(y,z); 
            if h is not None: o.append(Vector((h.x-.010,h.y,h.z)))
        if len(o)<3: return []
        for _ in range(2): o=[o[0]]+[Vector(((o[i-1].x+2*o[i].x+o[i+1].x)/4,o[i].y,o[i].z)) for i in range(1,len(o)-1)]+[o[-1]]
        return o
    r_=random.Random(4); y0,y1=Y[0]-.07,Y[1]+.05; zc=hz+1.27; n=44; main=[(mix(y0,y1,i/n),zc-.10*math.sin(math.pi*i/n)+r_.uniform(-.014,.014)) for i in range(n+1)]; P=onbody(main); Q_=[P[0]]
    for p_ in P[1:]:
        d_=(p_-Q_[-1]).length
        if d_>.07:
            a_=Q_[-1].copy(); m_n=max(3,int(d_/.035))
            for i_ in range(1,m_n): Q_.append(a_.lerp(p_,i_/m_n)+Vector((r_.uniform(-.01,.01),0,r_.uniform(-.030,.030)-.05*math.sin(math.pi*i_/m_n))))
        Q_.append(p_)
    P=Q_; C.append(Crack(P,.0105,vein,33.44,33.80,name='vein',taper=False))
    for i in range(3,n,4):
        y,z=main[i]; sg=r_.choice((-1,1)); B=[(y,z)]
        for _ in range(r_.randint(4,8)): y+=r_.uniform(-.022,.022); z+=sg*r_.uniform(.012,.030); B.append((y,z))
        B=onbody(B); u=i/n; ta=33.44+.36*(1-(1-u)**(1/1.6))
        if len(B)>2: C.append(Crack(B,.0058,vein,ta,ta+.24,name='vein',seed=i))
    for (yy,t0) in((y0,33.40),(y1,33.78)):   # hjerter hvor åren starter og slutter
        h=hit(yy,zc)
        if h is None: continue
        k=uvs('heartdot',.021,vein,(h.x-.004,h.y,h.z),20,14); bake(ctx,k,lambda t,t0=t0:dict(scale=(max(.001,outback(lin(t,t0,t0+.16))*(1+.28*max([math.exp(-8*(t-b)) for b in beats(33.4,36.2) if t>=b-.001] or [0]))),)*3))
    lipm=gold('lipm',.18,emit=.12)
    # guldsøm over munden (raycast i hovedets lokale rum)
    hs=[x for k,x in ho.items() if k.startswith('hero_skin')][0]; m_=apply_all(hs); inv=hh.matrix_world.inverted(); bv=BVHTree.FromPolygons([tuple(inv@p.co) for p in m_.vertices],[tuple(p.vertices) for p in m_.polygons])
    def lip(x,z): h=bv.ray_cast(Vector((x,-.6,z)),Vector((0,1,0))); return (h[0]+h[1]*.0016) if h[0] is not None else None
    MZ=.0702      # mundens linje på modellen
    def yl(x): q=[h.y for h in(lip(x,.0655),lip(x,.0755)) if h]; return min(q)+.0004
    line=[Vector((x,yl(x),MZ-.0010*(x/.036)**2)) for x in(-.0365+.073*i/26 for i in range(27))]; k=Crack(line,.0016,lipm,34.26,34.66,name='seamlip',taper=False); C.append(k)
    st=[]
    for i in range(7):
        x=-.0305+.061*i/6; g_=.0009*(-1)**i; q_=[lip(x-g_*2,.0602),lip(x-g_,.0650),Vector((x,yl(x)-.0008,MZ)),lip(x+g_,.0758),lip(x+g_*2,.0812)]; q_=[p for p in q_ if p]; t0=34.28+.065*i; k_=Crack(q_,.0016,lipm,t0,t0+.07,name='stitch',taper=False); C.append(k_); st.append(k_)
    # blødt skæg i nærbilledet (det gamle er kun til afstand)
    ob=[x for k,x in ho.items() if 'beard' in k]
    for x in ob: x.animation_data_clear(); show(ctx,x,[(28.9,34.18)],False)
    bc=np.array([inv@p.co for p in m_.vertices]); bn=np.array([(inv.to_3x3()@p.normal).normalized() for p in m_.vertices]); x_,y_,z_=np.abs(bc[:,0]),bc[:,1],bc[:,2]; rho=np.sqrt((x_/.0455)**2+((z_-.0730)/.0325)**2); th=.11+.17*np.clip((z_-.080)/.022,0,1)*np.clip(1-x_/.045,0,1)+.12*np.clip((.052-z_)/.012,0,1)
    fb=np.maximum(1-np.abs(rho-1)/th,1.15*(1-np.sqrt((x_/.030)**2+((z_-.0335)/.0200)**2))); fb=np.where(y_<-.085,fb,-1); wb=np.clip(fb,0,1)*(1-.42*np.exp(-((z_-.066)/.016)**2)*np.clip((x_-.030)/.010,0,1)); kp=fb>-.6; ix=-np.ones(len(bc),int); kk=np.where(kp)[0]; ix[kk]=np.arange(len(kk))
    F_=[tuple(int(ix[i]) for i in p.vertices) for p in m_.polygons if all(kp[i] for i in p.vertices)]; hb_=ctx.M['hair'].copy(); hb_.name='hairsoft'; nt=hb_.node_tree; out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]; pr=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0]; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='bw'; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=420; tx=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tx.outputs['Object'],no.inputs['Vector']); ad=nt.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.55; nt.links.new(no.outputs[0],ad.inputs[0]); nt.links.new(at.outputs['Fac'],ad.inputs[2]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs['From Min'].default_value=.36; mr.inputs['From Max'].default_value=.72; mr.inputs['To Max'].default_value=.93; nt.links.new(ad.outputs[0],mr.inputs[0]); tr_=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(mr.outputs[0],mx.inputs[0]); nt.links.new(tr_.outputs[0],mx.inputs[1]); nt.links.new(pr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs['Surface'])
    nb=mesh('beardsoft',bc[kk]+bn[kk]*(.0004+.0012*wb[kk])[:,None],F_,hb_,True); av=nb.data.attributes.new('bw','FLOAT','POINT'); av.data.foreach_set('value',wb[kk].astype(np.float32)); nb.parent=hh; nb.matrix_parent_inverse=Matrix(); show(ctx,nb,[(34.18,36.3)],False)
    for c_ in C:
        if c_.o.name.startswith(('seamlip','stitch')): c_.o.parent=hh; c_.o.matrix_parent_inverse=Matrix()
    def fx(t):
        for c_ in C: c_.at(t) 
        p=max([math.exp(-6*(t-b_)) for b_ in beats(33.4,36.2) if t>=b_-.001] or [0]); ve.default_value=.10+.38*p+(1.1*math.exp(-6*(t-33.72)) if t>33.7 else 0)
    ctx.fx.append(fx)
    # ur på væggen: viserne løber til 3
    ck=empty('clock',(CX-.05,DY-1.24,2.02)); ck.rotation_euler=(0,0,R(-90)); B=MB(); B.cyl(0,0,-.05,.04,.235,48); f=B.obj('face',[M['paper']],False,.01,2); f.rotation_euler=(R(90),0,0); f.parent=ck; t_=torus('rim',.235,.022,M['iron'],(0,-.045,0),(R(90),0,0),64,12); t_.parent=ck; H=MB()
    for i in range(12): an=i*math.pi/6; c,s=math.sin(an),math.cos(an); w=.008 if i%3 else .012; L=.03 if i%3 else .05; H.V+=[(c*.205+s*w,-.052,s*.205-c*w),(c*.205-s*w,-.052,s*.205+c*w),(c*(.205-L)-s*w,-.052,s*(.205-L)+c*w),(c*(.205-L)+s*w,-.052,s*(.205-L)-c*w)]; j=len(H.V)-4; H.F.append((j,j+1,j+2,j+3)); H.M.append(0)
    tk=H.obj('tk',[M['iron']]); tk.parent=ck
    for (nm,L,w,mt,tot) in(('hh',.115,.013,'iron',None),('mh',.175,.009,'iron',None)):
        hd=mesh(nm,[(-w,-.060,-.02),(w,-.060,-.02),(w*.6,-.060,L),(-w*.6,-.060,L),(-w,-.066,-.02),(w,-.066,-.02),(w*.6,-.066,L),(-w*.6,-.066,L)],[(4,5,6,7),(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],M['iron']); hd.parent=ck
        def cf(t,nm=nm): h=keys(t,[(29,-3.5),(29.6,-2.6),(31.30,1.9),(31.75,3.0)]) if t<31.75 else 3+.02*math.exp(-9*(t-31.75))*math.cos((t-31.75)*50); an=h*math.pi/6 if nm=='hh' else (h%1)*2*math.pi; return dict(rot=(0,an,0))
        bake(ctx,hd,cf)
    dt=uvs('dot',.016,M['gold'],(0,-.066,0),16,10); dt.parent=ck; show(ctx,ck,[(28.9,36.3)])
    # lys: dørlampe + lyskryds fra højbanen
    P1=spot('porch',(CX-.75,DY,3.02),(CX-.62,DY,0),0,146,.55,.10,(1,.93,.84)); key_=spot('stoopkey',(4.2,DY+2.7,4.7),(7.6,DY,1.1),0,46,.7,.22,(1,.965,.92)); rm=area('stooprim',(8.2,DY-2.4,2.7),(7.5,DY,1.2),0,.5,(1,.96,.92)); tl=spot('train',(-6.5,DY+.6,3.6),(8,DY,1.5),0,34,.3,.12,(1,.94,.84)); sl=MB()
    for i in range(26): sl.box(-.02,i*1.0,-1.2,.02,i*1.0+.46,1.6)
    sl.box(-.02,-1,-3,.02,27,-1.2); sl.box(-.02,-1,1.6,.02,27,4.); so=sl.obj('slats',[M['iron']]); setvis(so,False,True); bake(ctx,so,lambda t:dict(loc=(-3.6,DY-24.+lin(t,31.0,32.3)*21.,3.0))); show(ctx,so,[(30.9,32.4)])
    key3=spot('stoopfig',(4.2,DY+2.7,4.7),(7.6,DY,1.1),0,46,.7,.22,(1,.965,.92)); LC=bpy.data.collections.new('nat'); [LC.objects.link(x) for r in(hr,cr) for x in figs.collect(r) if x.name not in LC.objects]; key3.light_linking.receiver_collection=LC
    eyes(ctx)
    def L_(t):
        n=keys(t,[(29.45,0),(29.55,1),(35.0,1)]); 
        if 29.5<t<29.75: n*=1 if int(t*24)%3 else .2
        if t>=35.0: n=(0 if int(t*24)%5 in(0,2) else .7) if t<35.6 else 0
        P1.data.energy=8*n; a_=seg(t,30.12,30.26); b_=seg(t,30.62,30.76); e_=(430+420*a_*(1-b_)+260*b_)*n*mix(1,.80,seg(t,32.1,32.5)); key_.data.energy=e_*mix(.42,.20,seg(t,32.1,32.5)); key3.data.energy=e_*.80; key3.data.spot_size=R(mix(46,mix(20,30,b_),a_)); aim(key3,(7.5,mix(DY,mix(Y[0],DY,b_),a_),1.25)); key_.data.spot_size=R(mix(46,mix(20,30,b_),a_)); aim(key_,(7.5,mix(DY,mix(Y[0],DY,b_),a_),1.25)); rm.data.energy=42*n; tl.data.energy=1500*seg(t,31.0,31.12)*(1-seg(t,32.05,32.25))
    ctx.fx.append(L_)
def eyes(ctx):
    """CRAZY: øjne i alle vinduer i mørket"""
    M=ctx.M; em=M['eyew'].copy(); b=em.node_tree.nodes['Principled BSDF']; src=b.inputs['Base Color'].links[0].from_socket; em.node_tree.links.new(src,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.3; me=[o for k,o in ctx.S.items() if k=='x']; r=random.Random(5); base=None
    from heads import hbm as _h
    O=_h(['GEO-head_stylized']); ev=[o for k,o in O.items() if 'eye' in k][0]; ec=get_co(ev.data); rr=np.hypot(ec[:,0],ec[:,2]); f=(rr<.0245)&(ec[:,1]<0); ec[f,1]=-np.sqrt(np.maximum(.0384**2-rr[f]**2,0)); set_co(ev.data,ec); ev.data.materials.clear(); ev.data.materials.append(em); ev.data.polygons.foreach_set('use_smooth',[True]*len(ev.data.polygons)); d=ev.data
    for o in O.values(): bpy.data.objects.remove(o)
    W=[]
    for (y0,w,co,fl,base,skip) in((-16.34,7.9,4,3,.62,2),(-24.36,8.8,4,3,.62,1)):
        cw=w/co
        for f_ in range(fl):
            for c in range(co):
                if f_==0 and c==skip: continue
                W.append((y0-(c+.5)*cw,base+f_*2.45+.72+.72))
    for i,(y,z) in enumerate(W):
        t0=35.60+r.uniform(0,.24)*(abs(y-DY)/4+.2); s=r.uniform(1.9,3.3); g=r.uniform(-.12,.12); t1=36.06+r.uniform(0,.05); bl=r.uniform(35.85,36.0)
        for sx in(-1,1):
            e=link(bpy.data.objects.new('peep',d)); e.location=(CX+.06,y+g+sx*.048*s,z-.05); 
            def ef(t,t0=t0,t1=t1,bl=bl,s=s,sx=sx,y=y): 
                k=outback(lin(t,t0,t0+.10))*(1-lin(t,t1,t1+.05)); k*=1-.95*max(0,1-abs(t-bl)/.045); return dict(scale=(s,s,max(.001,s*k)),rot=(0,0,R(-90)+R(10*sx)*0+R(12)*math.sin(t*14+y)))
            bake(ctx,e,ef); show(ctx,e,[(t0,36.3)])
# ---------- lys over tid ----------
def lights(ctx):
    sc=ctx.sc; A,B=sky(ctx); M=ctx.M; k=area('key',(-15,-34,27),(0,-8,2),1,6.); f=area('fill',(20,-30,18),(0,-6,4),1,12.); sun=bpy.data.lights.new('sun','SUN'); sun.angle=R(1.6); so=link(bpy.data.objects.new('sun',sun)); rim=area('rim',(9,30,30),(0,2,12),1,8.); ctx.L=dict(key=k,fill=f,sun=so,rim=rim)
    gl=M['glass'].node_tree.nodes; bu=M['bulb'].node_tree.nodes['Principled BSDF']; ctx.lampL=[]
    for l in ctx.S['props']['lamps']:
        s=spot('lampspot',(l['bx'],l.location.y,l['bz']-.12),(l['bx'],l.location.y,0),0,112,.65,.10,(1,.90,.78)); ctx.lampL.append(s)
    gf=area('giantface',(-13,-15,24),(0,6,17),1,5.); ctx.L['gf']=gf
    fl=area('face',(0,0,0),(0,0,-1),1,1.); ctx.facelight=fl
    def fx(t):
        c=sc.camera.matrix_world; p=c.translation; q=c.to_3x3(); d=sc.camera.data.dof.focus_distance; fl.location=p+q@Vector((-.42*d,.30*d,.05*d)); aim(fl,p+q@Vector((0,-.05*d,-d))); fl.data.size=.55*d; fl.data.spread=R(180 if t<29.45 or t>48 else 48); fl.data.energy=keys(t,[(0,2.2),(3.4,3.),(4.2,7.),(9.6,7.),(12.2,4.),(16.5,3.5),(22,5.),(22.4,9.),(24.19,8.),(24.27,9.5),(25.3,8.),(25.9,6.),(28.9,6.),(29.7,.42),(32.0,.55),(32.45,1.1),(34.1,1.4),(34.5,6.0),(35.0,7.0),(35.6,.0),(48.02,0),(48.1,2.)])*d*d
        gf.data.energy=keys(t,[(0,0),(3.6,0),(5.5,5200),(24.19,5200),(24.27,420),(25.4,420),(25.9,1700),(28.8,1300),(29.6,240),(48.02,240),(48.1,5200)])
        # højnøgle -> hårdt sollys -> skumring -> nat
        w=keys(t,[(0,.62),(9.6,.62),(12.2,.40),(24.19,.30),(24.27,.040),(25.4,.040),(25.9,.075),(28.9,.060),(29.8,.030),(48.02,.030),(48.10,.52),(55,.52)]); bg=keys(t,[(0,1.45),(12.2,1.25),(24.19,1.15),(24.27,.13),(28.9,.095),(29.8,.018),(48.02,.018),(48.10,1.5),(55,1.5)])
        A.inputs[1].default_value=w; B.inputs[1].default_value=bg; k.data.energy=keys(t,[(0,14000),(9.6,14000),(12.2,5200),(24.19,4600),(24.27,300),(25.4,300),(25.9,820),(28.9,560),(29.7,60),(48.02,60),(48.1,11000)]); f.data.energy=keys(t,[(0,1500),(12,700),(24.19,640),(24.27,60),(28.9,40),(29.7,0),(48.02,0),(48.1,2500)]); rim.data.energy=keys(t,[(0,5000),(12,4200),(24.19,4000),(24.27,2600),(28.9,2000),(29.8,900),(48.02,900),(48.1,6000)])
        sun.energy=keys(t,[(0,0),(9.6,0),(12.2,2.7),(24.19,2.9),(24.27,.16),(28.9,.12),(29.6,.05),(30.5,.10),(48,.10),(48.1,1.0)]); az=keys(t,[(9.6,-62),(24,-38),(28.9,-20),(29.0,-20),(30.0,60)]); el=keys(t,[(9.6,40),(13,34),(24,27),(28.9,15),(29.6,24)]); d=Vector((math.sin(R(az))*math.cos(R(el)),-math.cos(R(az))*math.cos(R(el)),math.sin(R(el)))); so.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        gl['cascade'].outputs[0].default_value=keys(t,[(0,0),(7.80,0),(8.75,1.05),(10,1.05),(12.2,.42),(14.86,.42),(14.98,1.05),(15.6,.62),(24.20,.62),(24.25,0),(25.42,0),(25.52,.30),(25.95,1.02),(28.9,.92),(29.8,.30)]) if t<35.6 else keys(t,[(35.6,.30),(35.75,0),(48.02,0),(48.1,1.05)]); gl['power'].outputs[0].default_value=keys(t,[(7.8,2.6),(9,2.0),(12,1.9),(14.9,1.9),(15.0,3.6),(15.6,1.9),(24.19,1.9),(25.4,2.0),(25.6,2.6),(26.3,1.5),(28.9,1.3),(30,.55),(32.1,.55),(32.4,.20),(48.0,.20),(48.1,2.2)])
        n=keys(t,[(29.45,0),(29.55,1),(35.0,1)]); 
        if 29.5<t<29.75: n*=1 if int(t*24)%3 else .2
        if t>=35.0: n=(0 if int(t*24)%5 in(0,2) else .7) if t<35.6 else 0
        if t>48.05: n=.5
        bu.inputs['Emission Strength'].default_value=26*n
        for s in ctx.lampL: s.data.energy=(95 if 29.6<t<40 else 520)*n
    ctx.fx.append(fx)
# ---------- kamera 0–36 ----------
def cam_main(ctx):
    E=ctx.E; J=getattr(ctx,'J',Vector((E.x,E.y+.6,E.z-3.6))); ctx.J=J; d=lambda t:dropat(ctx,t); K=[]
    def k(t,p,g,l=50,ro=0,f=1.2,fo=None,sh=.09): K.append((t,tuple(p),tuple(g),l,ro,f,fo,sh))
    V=Vector
    k(0.,E+V((-.55,-7.6,.25)),E+V((-.05,0,.05)),66,-1.5,.8,6.9,.075); k(1.2,E+V((-.35,-7.1,.2)),E+V((-.03,0,.02)),66,-.8,.8,6.35,.075); k(2.3,E+V((.0,-6.5,.05)),E+V((0,0,-.1)),66,0,.8,5.75,.075)
    k(2.66,E+V((.15,-6.7,-.2)),E+V((.05,0,-.45)),64,.5,.9,5.9,.08); k(3.1,E+V((-.4,-9.2,-1.2)),E+V((-.25,.2,-1.7)),52,.5,1.2,8.2,.07); k(3.50,V((J.x*.55,J.y-10.8,J.z+.9)),V((J.x*.6,J.y,J.z+.7)),42,0,1.6,None,.05)
    p=d(3.86); k(3.86,p+V((-.1,-8.6,1.6)),p+V((0,.6,.2)),40,-1.,1.6,None,.05); k(4.12,V((0,-16.6,2.15)),V((0,-7.2,.78)),45,0,1.2,9.4,.13)
    k(4.9,V((0,-16.2,2.20)),V((0,-6.2,.88)),49,0,1.2,10.1,.14); k(5.62,V((.05,-15.8,2.15)),V((0,-6.2,.94)),49.5,0,1.2,9.8,.14); k(6.04,V((0,-26.5,1.45)),V((0,-3.,5.6)),20.5,0,4.,19,.0); k(6.52,V((-.4,-27.2,1.55)),V((0,-3.,5.8)),20.5,0,4.,20,.0)
    F=[V((CREW[n][0],CREW[n][1],1.66)) for n in('ace_stand','hero_boss','cuz_stand')]; o=V((-.72,-.69,0))
    k(7.16,F[0]+o*2.55+V((0,0,.02)),F[0]+V((.04,0,.0)),50,0,.75,2.35,.085); k(7.56,F[0]+o*2.45+V((.25,-.05,.02)),F[0]+V((.16,0,.0)),50,0,.75,2.25,.085); k(7.88,F[1]+o*2.8+V((0,0,.02)),F[1]+V((.05,0,.0)),46,0,.75,2.6,.085); k(8.16,F[1]+o*2.75+V((.2,-.05,.02)),F[1]+V((.14,0,.0)),46,0,.75,2.5,.085); k(8.47,F[2]+o*2.7,F[2]+V((.05,0,.0)),46,0,.75,2.5,.085); k(8.86,F[2]+o*2.6+V((.15,-.05,.03)),F[2]+V((.45,.1,.25)),42,0,.9,2.5,.085)
    k(9.36,V((-1.0,-19.,3.4)),V((2.0,-8,2.6)),30,0,2.5,10,.05); k(9.96,V((.95,-31.0,4.9)),V((.0,-25.75,.92)),42,-3,1.3,6.2,.11); k(10.6,V((1.15,-30.7,4.55)),V((.0,-25.8,.94)),43,-1.5,1.3,5.9,.115); k(11.22,V((1.0,-30.5,4.35)),V((0,-25.85,.98)),44,0,1.3,5.6,.115)
    k(11.70,V((1.25,-32.6,2.85)),V((0,-13,3.55)),30.5,.8,4.,16,.09); k(12.9,V((.45,-32.0,2.75)),V((0,-12,3.6)),29.3,.3,4.,16,.09); k(13.5,V((.05,-31.9,2.7)),V((0,-8,4.1)),29,0,5.,28,.10); k(14.8,V((-1.15,-30.3,2.9)),V((0,-6,4.6)),28,-.8,5.,28,.10); k(15.3,V((-1.45,-29.6,3.7)),V((0,-5,5.2)),27,-1.,5.,28,.09)
    k(16.0,V((.9,-18.4,10.4)),V((.0,-9.5,.0)),50,4,2.6,13.6,.10); k(17.0,V((.55,-17.2,8.8)),V((0,-9.45,.05)),55,2,2.2,11.6,.11); k(17.70,V((.35,-16.8,8.0)),V((0,-9.4,.35)),57,0,1.8,10.4,.12); k(18.0,V((.3,-21.3,1.35)),V((0,-11.5,2.22)),25,-1.5,2.4,12,.10); k(18.6,V((.2,-20.7,1.40)),V((0,-11.,2.36)),25,-1.,2.4,11.6,.10)
    k(19.3,V((0,-18.0,2.3)),V((0,-2,3.7)),21,0,5.,12,.09); k(19.6,V((0,-17.8,2.35)),V((0,-2,3.8)),21,0,5.,13,.09); k(20.9,V((.2,-16.9,2.5)),V((0,-1,4.1)),21,0,5.,13,.09); k(21.4,V((.2,-16.5,2.3)),V((0,-1,4.0)),21.5,0,5.,13,.09)
    k(22.08,V((.7,-14.3,5.7)),V((0,-9.35,.20)),42,3,1.6,7.2,.13); k(23.0,V((.40,-13.5,4.75)),V((0,-9.4,.25)),45,1.5,1.3,6.0,.13); k(23.62,V((.15,-13.1,4.2)),V((0,-9.45,.42)),46,0,1.2,5.3,.13); k(23.96,V((-.02,-12.9,3.7)),V((0,-9.5,.95)),45,0,1.2,4.3,.13)
    H=10.27
    k(24.36,V((-.12,-12.3,1.70)),V((0,-9.5,1.72)),45,0,1.2,2.70,.12); k(24.8,V((.10,-12.1,1.62)),V((0,-9.5,1.70)),47,0,1.2,2.5,.12); k(25.28,V((.15,-12.9,1.40)),V((0,-9.5,1.60)),40,0,1.6,3.2,.10)
    k(25.60,V((.3,-22.5,3.6)),V((0,-9.5,7.2)),27,0,4.,14,.06); k(26.02,V((.2,-20.0,9.9)),V((0,-9.2,10.9)),33,0,2.4,10.6,.17); k(26.6,V((-.1,-18.3,11.7)),V((0,-9.0,11.25)),37,0,2.,8.9,.205); k(27.6,V((-.5,-17.7,11.8)),V((0,-9.0,11.25)),36.5,0,2.,8.3,.205); k(28.6,V((.35,-17.5,11.9)),V((-.05,-9.0,11.35)),36.5,0,2.,8.1,.205); k(28.98,V((.45,-17.6,12.0)),V((-.05,-9.0,11.5)),36,0,2.,8.2,.20)
    k(29.52,V((2.2,-22.1,2.6)),V((7.8,-21.33,1.75)),33,0,2.,6.0,.09); k(30.2,V((2.75,-21.75,1.32)),V((7.6,-21.38,1.24)),37,0,1.4,4.85,.12); k(31.3,V((3.05,-21.55,1.28)),V((7.6,-21.40,1.26)),37,0,1.4,4.55,.12); k(31.9,V((3.2,-21.5,1.30)),V((7.6,-21.38,1.28)),38,0,1.4,4.4,.12)
    k(32.45,V((4.9,-21.75,1.42)),V((7.55,-21.50,1.50)),44,0,1.,2.55,.13); k(33.1,V((5.0,-21.62,1.40)),V((7.55,-21.44,1.48)),44,0,1.,2.45,.13); k(33.65,V((4.6,-21.30,1.32)),V((7.55,-21.27,1.30)),42,0,1.,2.85,.13); k(34.08,V((4.9,-21.10,1.36)),V((7.55,-21.02,1.38)),44,0,1.,2.55,.13); k(34.55,V((6.45,-20.95,1.55)),V((7.6,-20.90,1.545)),52,0,2.8,1.155,.11); k(35.05,V((6.52,-20.95,1.55)),V((7.6,-20.90,1.545)),52,0,2.8,1.075,.11)
    k(35.62,V((2.6,-21.2,2.4)),V((8.6,-21.2,3.7)),26,0,3.,6.,.05); k(36.3,V((2.2,-21.2,2.6)),V((8.6,-21.2,3.9)),26,0,3.,6.4,.05)
    ctx.K=K; ctx.cam=Cam(ctx,K); return ctx.cam
def scene_block(a,b):
    ctx=Ctx(a,b); eye_mat(ctx.M); ctx.S=build(ctx.M,ctx.sc); ctx.mud=Mud(ctx.S['mud']); B=MB(); B.box(-140,-160,-.75,140,160,-.70); B.obj('table',[ctx.M['studio']])
    A_giant(ctx)
    if ctx.need(3.2,15.2): B_crew(ctx)
    if ctx.need(8.8,16.7): D_turn(ctx)
    E_letters(ctx) if ctx.need(13.2,99) else [show(ctx,L,[]) for L in ctx.S['letters']]
    if ctx.need(16.8,22.1): F_hand(ctx)
    if ctx.need(16.0,29.6) or ctx.need(48,99): G_cracks(ctx)
    if ctx.need(21.9,24.2): H_rise(ctx)
    if ctx.need(23.9,29.5): IJ_king(ctx)
    if ctx.need(28.9,36.3): KLM_stoop(ctx)
    lights(ctx); cam_main(ctx); ctx.fx.append(ctx.mud.at); return ctx
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[2:]]; ctx=scene_block(min(ts),max(ts)); sc=ctx.sc; W,H,spp=[int(x) for x in sys.argv[1].split('x')]; setup_render(sc,W,H,spp); sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.5
    for t in ts:
        f=round(t*FPS); sc.frame_set(f+1); [fx(f/FPS) for fx in ctx.fx]; bpy.context.view_layer.update(); shot(sc,f'test/s_{t:05.2f}.jpg')
