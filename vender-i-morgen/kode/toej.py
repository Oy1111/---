"""Syet toej: for- og bagstykke klippes ud, syes sammen i siderne og haenges op med rigtig stofsimulering."""
from bib import *
from mathutils.geometry import delaunay_2d_cdt
def _lin(a,b,n): return [(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)]
def _bue(a,b,dyb,n):                                            # halsudskaering
    P=[]
    for i in range(n):
        t=i/n;P.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t-dyb*math.sin(math.pi*t)**.8))
    return P
def snit(w,l,ae,aeb,skra,hals,seng=1.):
    """w: halv brystvidde, l: laengde, ae: aermelaengde, aeb: halv aermebredde, skra: skulderfald, hals: halv halsvidde -> navngivne kanter (halv form spejles)"""
    sk=(w*.86,-skra);a=math.radians(aevinkel);d=(math.cos(a),-math.sin(a));n=(math.sin(a),math.cos(a))
    return sk,d,n
def moenster(w=.27,l=.70,ae=.22,ab=.095,vinkel=38,skra=.035,hals=.085,dybF=.085,dybB=.022,g=.013,tal=1):
    """returnerer (kant for forstykke, kant for bagstykke, soem-koder)"""
    a=math.radians(vinkel);d=(math.cos(a),-math.sin(a));n=(math.sin(a),math.cos(a));sk=(w*.88,-skra);c1=(sk[0]+d[0]*ae,sk[1]+d[1]*ae);c2=(c1[0]-n[0]*ab*1.55,c1[1]-n[1]*ab*1.55);arm=(w*.985,-skra-ab*2.05);if_=lambda p:(-p[0],p[1]);bun=(w*.97,-l)
    N=lambda p,q:max(2,int(math.dist(p,q)/g))
    hoejre=[((hals,0),sk,1),(sk,c1,1),(c1,c2,0),(c2,arm,1),(arm,bun,1)];K=[]
    for p,q,s in hoejre: K+=[(x,s) for x in _lin(p,q,N(p,q))]
    K+=[(x,0) for x in _lin(bun,if_(bun),N(bun,if_(bun)))]
    for p,q,s in reversed(hoejre): K+=[(x,s) for x in _lin(if_(q),if_(p),N(p,q))]
    nh=max(8,int(2.3*hals/g));F=K+[(x,0) for x in _bue(if_((hals,0)),(hals,0),dybF,nh)];B=K+[(x,0) for x in _bue(if_((hals,0)),(hals,0),dybB,nh)]
    return F,B,dict(sk=sk,c1=c1,c2=c2,arm=arm,bun=bun,hals=(hals,0))
def stykke(K,g,r):
    P=[k[0] for k in K];n=len(P);xs=[p[0] for p in P];ys=[p[1] for p in P];poly=np.array(P)
    def inde(x,y):
        c=False;j=n-1
        for i in range(n):
            if (ys[i]>y)!=(ys[j]>y) and x<(xs[j]-xs[i])*(y-ys[i])/(ys[j]-ys[i])+xs[i]: c=not c
            j=i
        return c
    I=[];ny=int((max(ys)-min(ys))/(g*.866))
    for j in range(ny+1):
        for i in range(int((max(xs)-min(xs))/g)+1):
            x=min(xs)+(i+.5*(j%2))*g+r.uniform(-.12,.12)*g;y=min(ys)+j*g*.866+r.uniform(-.12,.12)*g
            if inde(x,y) and np.min(np.hypot(poly[:,0]-x,poly[:,1]-y))>g*.55: I.append((x,y))
    Vv,_,Fc,*_=delaunay_2d_cdt([V(p) for p in P+I],[(i,(i+1)%n) for i in range(n)],[],1,1e-7);return [tuple(v) for v in Vv],[tuple(f) for f in Fc],n
def troeje(navn,m,haeng='klemmer',tung=False,sim=70,g=.0125,seed=1,slap=.05,bag=True,dyb=.012,vind=.0,**k):
    """syr og haenger op. bag=True: ryggen vender mod kameraet (-y). Origo = skulderhoejde midt paa. Returnerer objekt + noeglepunkter"""
    r=random.Random(seed);F,B,pt=moenster(g=g,**k);Vx=[];Fc=[];UV=[];side=[];w=max(p[0][0] for p in F);l=-min(p[0][1] for p in F);xs=[p[0][0] for p in F];x0,x1=min(xs),max(xs)
    for sd,Kk in((0,F),(1,B)):
        P,f,n=stykke(Kk,g,r);o=len(Vx);yy=(-1 if (sd==1)==bag else 1)
        for i,(x,z) in enumerate(P):
            soem=i<n and Kk[i][1]==1;dd=0 if soem else dyb*yy*(1 if i>=n else .55);Vx.append((x,dd+(0 if soem else r.gauss(0,.0012)),z));UV.append(((x-x0)/(x1-x0),1+z/l))
        for q in f: Fc.append(tuple(o+i for i in(q if yy<0 else q[::-1])));side.append(1 if yy<0 else 0)
    me=bpy.data.meshes.new(navn);me.from_pydata(Vx,[],Fc);me.update();u=me.uv_layers.new(name='UVMap');[setattr(u.data[lp.index],'uv',UV[lp.vertex_index]) for lp in me.loops]
    a=me.attributes.new('sd','INT','FACE');a.data.foreach_set('value',side);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.triangulate(bm,faces=bm.faces);bm.to_mesh(me);bm.free();o=ob(navn,me,m,kant=0)
    vg=o.vertex_groups.new(name='pin');sk,h=pt['sk'],pt['hals'];pin=[]
    for v in me.vertices:
        x,z=abs(v.co.x),v.co.z
        if haeng=='klemmer':
            q=(sk[0]*.80,sk[1]*.80*(sk[0]*.8-h[0])/(sk[0]-h[0]) if 0 else -(-sk[1])*(sk[0]*.80-h[0])/(sk[0]-h[0]))
            if math.hypot(x-q[0],z-q[1])<.017: pin.append(v.index)
        else:
            if h[0]*.9<x<sk[0]*1.0 and abs(z-sk[1]*(x-h[0])/(sk[0]-h[0]))<.004: pin.append(v.index)
    vg.add(pin,1,'REPLACE');s=bpy.context.scene;s.frame_start=1;s.frame_end=sim;c=o.modifiers.new('cloth','CLOTH');S=c.settings;S.quality=6;S.mass=.55 if tung else .22;S.air_damping=1.2;S.tension_stiffness=22;S.compression_stiffness=22;S.shear_stiffness=6;S.bending_stiffness=.9 if tung else .35;S.bending_damping=.6;S.tension_damping=8;S.compression_damping=8;S.vertex_group_mass='pin';S.shrink_min=-slap;c.collision_settings.use_collision=False;c.collision_settings.use_self_collision=True;c.collision_settings.self_distance_min=.004;c.collision_settings.collision_quality=3;c.point_cache.frame_start=1;c.point_cache.frame_end=sim
    if vind:
        bpy.ops.object.effector_add(type='TURBULENCE',location=(0,0,0));e=bpy.context.object;e.field.strength=vind;e.field.size=.35;e.field.noise=1;e.field.seed=seed
    t=time.time()
    for f in range(1,sim+1): s.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get();ny=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=ny;s.frame_set(1)
    if vind: bpy.data.objects.remove(e,do_unlink=True)
    co=np.array([v.co[:] for v in ny.vertices]);print(navn,len(co),'pkt',len(pin),'pins','%.1fs'%(time.time()-t),'x',co[:,0].min().round(2),co[:,0].max().round(2),'y',co[:,1].min().round(3),co[:,1].max().round(3),'z',co[:,2].min().round(2),flush=True)
    return o,pt
def faerdig(o,sub=1,tyk=.0011):
    a=o.modifiers.new('g','SMOOTH');a.factor=.4;a.iterations=1;b=o.modifiers.new('s','SUBSURF');b.levels=b.render_levels=sub
    if tyk: c=o.modifiers.new('t','SOLIDIFY');c.thickness=tyk;c.offset=0
    o.data.shade_smooth();return o
def gem(o,fil): bpy.data.libraries.write(fil,{o},fake_user=True)
def hent(fil,navn,ny=None):
    with bpy.data.libraries.load(fil) as (a,b): b.objects=[navn]
    o=b.objects[0];bpy.context.collection.objects.link(o);return o
