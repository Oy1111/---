"""Scenen i mørket (36,1–48,15): spot, guldring, hænder der former ham, tremmer, guldnæser, hovedrysten, snurretoppe."""
from core import *
from mathutils.bvhtree import BVHTree
O0=Vector((9.,3.,0)); HP=Vector((8.05,-1.2,0)); QC=Vector((8.1,-2.85,0)); QR=.74; V=Vector
def lathe(name,prof,mats,seg=64,mi=None):
    v=[];F=[];I=[]
    for (r,z) in prof: v+=[(r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z) for i in range(seg)]
    for j in range(len(prof)-1):
        for i in range(seg): k=(i+1)%seg; F.append((j*seg+i,j*seg+k,(j+1)*seg+k,(j+1)*seg+i)); I.append(mi(i,j) if mi else 0)
    return mesh(name,v,F,None,True,mats=mats,mi=I)
def beam(name,apex,target,ang,k=.05):
    """synlig lyskegle: additiv, uden støj; returnerer styrke-node"""
    A,T=V(apex),V(target); L=(T-A).length*1.0; r1=L*math.tan(R(ang)/2)*.97; n,m=72,10; v=[];F=[]
    for j in range(m+1): u=.03+.97*j/m; v+=[(r1*u*math.cos(2*math.pi*i/n),r1*u*math.sin(2*math.pi*i/n),-L*u) for i in range(n)]
    for j in range(m):
        for i in range(n): q=(i+1)%n; F.append((j*n+i,j*n+q,(j+1)*n+q,(j+1)*n+i))
    mt=bpy.data.materials.new(name); mt.use_nodes=True; nt=mt.node_tree; nt.nodes.clear(); N=nt.nodes.new; out=N('ShaderNodeOutputMaterial'); ad=N('ShaderNodeAddShader'); tr=N('ShaderNodeBsdfTransparent'); em=N('ShaderNodeEmission'); em.inputs[0].default_value=(1,.965,.90,1)
    lw=N('ShaderNodeNewGeometry'); dt=N('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; nt.links.new(lw.outputs['Normal'],dt.inputs[0]); nt.links.new(lw.outputs['Incoming'],dt.inputs[1]); ab=N('ShaderNodeMath'); ab.operation='ABSOLUTE'; nt.links.new(dt.outputs['Value'],ab.inputs[0]); pw=N('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.7; nt.links.new(ab.outputs[0],pw.inputs[0])
    tc=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); mr=N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=0; mr.inputs['From Max'].default_value=-L; mr.inputs['To Min'].default_value=1.; mr.inputs['To Max'].default_value=.12; nt.links.new(sx.outputs[2],mr.inputs[0])
    val=N('ShaderNodeValue'); m1=N('ShaderNodeMath'); m1.operation='MULTIPLY'; m2=N('ShaderNodeMath'); m2.operation='MULTIPLY'; nt.links.new(pw.outputs[0],m1.inputs[0]); nt.links.new(mr.outputs[0],m1.inputs[1]); nt.links.new(m1.outputs[0],m2.inputs[0]); nt.links.new(val.outputs[0],m2.inputs[1]); nt.links.new(m2.outputs[0],em.inputs[1]); nt.links.new(tr.outputs[0],ad.inputs[0]); nt.links.new(em.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],out.inputs[0])
    o=mesh(name,v,F,mt,True); o.location=A; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(T-A).to_track_quat('-Z','Y')
    for a in('diffuse','glossy','transmission','volume_scatter','shadow'): setattr(o,'visible_'+a,False)
    return o,val.outputs[0]
class Motes:
    """støvkorn der svæver i lyskeglen"""
    def __init__(s,name,n,mat,c,r,h,seed=0):
        q=np.random.default_rng(seed); a=q.uniform(0,6.283,n); u=np.sqrt(q.random(n))*r; s.p=np.stack([c[0]+u*np.cos(a),c[1]+u*np.sin(a),q.uniform(.1,h,n)],1); s.f=q.uniform(.2,.7,(n,3)); s.g=q.uniform(0,6.283,(n,3)); s.r=q.uniform(.0016,.0045,n); s.h=h; s.o=points(name,n,mat)
    def at(s,t): P=s.p+.07*np.sin(s.f*t*2+s.g); P[:,2]=.05+(P[:,2]-.05-.05*t)%s.h; setpts(s.o,P,s.r)
class Shed:
    """form -> korn der drysser af (P0 kendt), lander på gulvet"""
    def __init__(s,name,P0,mat,t0,rad=(.003,.009),v=.5,g=7.,seed=0,rel=None):
        r=np.random.default_rng(seed); n=len(P0); s.P=np.asarray(P0,float); s.t0=t0; s.v=r.normal(0,v,(n,3))*np.array([1,1,.8]); s.r=r.uniform(*rad,n); s.g=g; s.d=r.uniform(0,.10,n) if rel is None else rel; s.o=points(name,n,mat)
    def at(s,t):
        if t<s.t0-.001: setpts(s.o,np.full(s.P.shape,(0,0,-50.)),s.r); return
        T=np.maximum(0,t-s.t0-s.d); H=s.P[:,2]-.006; th=(s.v[:,2]+np.sqrt(np.maximum(0,s.v[:,2]**2+2*s.g*np.maximum(H,0))))/s.g; T2=np.minimum(T,th); P=s.P+s.v*T2[:,None]; P[:,2]-=.5*s.g*T2**2; P[:,2]=np.maximum(P[:,2],.004); setpts(s.o,P,s.r)
def pulse(t,ts,d=8.): return max([math.exp(-d*(t-x)) for x in ts if t>=x-.001] or [0.])
# ---------- N: ON – ZONE – MADE ME ----------
def N_zone(ctx):
    M=ctx.M; B=MB(); B.cyl(0,0,0,.05,.80,80); B.cyl(0,0,.05,.15,.66,80); B.obj('plinth',[M['trim']],False,.012,3); ivN=[(36.0,39.45)]
    r,o=fig(ctx,'hero_stand',(0,0,.15),0); h=headof(o); hb=h.rotation_euler.copy(); show(ctx,r,ivN)
    def body(t):
        a=t-38.80; q=math.exp(-7*a)*math.cos(a*26) if a>0 else 0; b=t-38.50; w=math.exp(-8*b)*math.sin(b*30) if b>0 else 0; k=1-.075*q; return dict(loc=(0,0,.15),rot=(0,R(1.6)*w,R(2.2)*w),scale=(k,k,1+.055*q))
    bake(ctx,r,body)
    bake(ctx,h,lambda t:dict(rot=(hb.x+R(keys(t,[(36.1,24),(36.70,24),(36.80,-7),(37.1,-2),(37.33,-2),(37.40,7),(37.6,0),(38.1,1),(38.5,4),(38.56,-6),(38.78,0),(38.84,-13),(39.1,-9)])),hb.y+R(keys(t,[(38.5,0),(38.56,6),(38.8,3),(38.86,-4),(39.1,0)])),hb.z+R(keys(t,[(37.70,0),(37.84,24),(38.10,24),(38.18,-26),(38.44,-26),(38.54,12),(38.78,8),(38.84,0)])))),2)
    lid=[x for k,x in o.items() if k.split('.')[0]=='lid']
    def lids(t):
        k=keys(t,[(36.7,.75),(36.8,.36),(38.45,.42),(38.54,.18),(38.78,.18),(38.84,.02),(39.3,.05)])
        for l in lid: l.rotation_euler[0]=R(-62)*(1-k)+R(8)*k
    ctx.fx.append(lids)
    # guldring: to buer der mødes bagved
    rg=M['ring']=gold('ring',.20,emit=.0); re=rg.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; rg.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.55,.14,1); C=[]
    for sg in(-1,1):
        for (rr,w,t0) in((1.24,.020,37.33),(1.33,.007,37.40)): P=[V((rr*math.sin(sg*math.pi*i/60),-rr*math.cos(sg*math.pi*i/60),.012)) for i in range(61)]; C.append(Crack(P,w,rg,t0,t0+.34,taper=False,name='zone'))
    def fx(t):
        for c in C: c.at(t); c.o.hide_render=c.o.hide_render or t>39.45
        re.default_value=.12+2.0*pulse(t,[37.37,38.50,38.80],7)
    ctx.fx.append(fx); s=Burst('zsp',120,M['gold'],37.36,(0,-1.24,.02),1.0,1.6,(.002,.007),seed=2,area=(.1,.03)); ctx.fx.append(s.at)
    # hænderne: fingertip mod kroppen, ærme ud i mørket
    bpy.context.view_layer.update(); T=[]
    ctx.sc.frame_set(round(38.8*FPS)+1); bpy.context.view_layer.update()
    for x in figs.collect(r):
        if x.type=='MESH' and not x.name.startswith(('dread','hero_eye','lid')): m_=apply_all(x); T.append(BVHTree.FromPolygons([tuple(p.co) for p in m_.vertices],[tuple(p.vertices) for p in m_.polygons]))
    def touch(phi,z):
        d=V((math.cos(phi),math.sin(phi),0)); best=None
        for t_ in T:
            q=t_.ray_cast(d*1.6+V((0,0,z)),-d)
            if q[0] is not None and (best is None or q[3]<best): best=q[3]
        return d*(1.6-(best or 1.4))+V((0,0,z)),d
    AR=[(203,1.52,10,0,'light'),(178,1.24,-6,30,'cloth'),(158,1.72,24,-20,'light'),(222,1.02,-16,15,'dark'),(-22,1.50,12,-10,'dark'),(4,1.20,-4,20,'light'),(24,1.70,26,10,'cloth'),(-44,.98,-18,-15,'light'),(134,1.66,9,0,'dark'),(46,1.52,7,25,'light')]
    for i,(ph,z,tilt,roll,mt) in enumerate(AR):
        a,ao=fig(ctx,'arm_point'); tp=[x for k,x in ao.items() if k.startswith('top')][0]; c=get_co(tp.data); bm=bmesh.new(); bm.from_mesh(tp.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[j] for j in np.where((c[:,2]<1.352)&(c[:,1]>-.30))[0]],context='VERTS'); bm.to_mesh(tp.data); bm.free(); c=get_co(tp.data); q=c[(c[:,1]>-.20)&(c[:,1]<-.12)]; ctr=q.mean(0); rad=float(np.hypot(q[:,0]-ctr[0],q[:,2]-ctr[2]).max())*1.02
        S_=MB(); S_.cyl(0,0,0,4.,rad,28); sl=S_.obj('slv',[M[mt]],True); sl.rotation_euler=(R(-90),0,0); sl.location=(ctr[0],-.17,ctr[2]); sl.parent=a; sl.matrix_parent_inverse=Matrix(); show(ctx,a,[(37.9,39.42)])
        for k,x in ao.items():
            if (k.startswith('top') or 'cuff' in k): x.data.materials.clear(); x.data.materials.append(M[mt])
        tip=V((-.294,-.658,1.49)); E1=empty('ea'); E2=empty('eb'); E2.parent=E1; a.parent=E2; a.matrix_parent_inverse=Matrix(); a.location=-tip; p,d=touch(R(ph),z); r_=random.Random(i); E2.rotation_euler=(0,R(roll),0); ph_=R(ph)-math.pi/2; oz=R(-tilt)
        def f(t,p=p,d=d,i=i,ph_=ph_,oz=oz,tilt=tilt):
            j=.018*i; k=[(37.92+j,3.2),(38.09+j,.62),(38.40,.50),(38.51,.085),(38.72,.10),(38.80,.0)]; x=keys(t,k) if t<38.80 else .035*math.exp(-9*(t-38.8))*abs(math.sin((t-38.8)*24)); x+=3.2*ss(lin(t,39.0,39.3))**1.5; g=int(t*12)/12; w=.012*mnoise.noise(V((g*6,i*3.3,0)))*(t<38.72); u=d*math.cos(R(tilt))+V((0,0,math.sin(R(tilt)))); q=p+u*(x+.004)+V((0,0,w)); return dict(loc=q,rot=(-oz*0+R(tilt),0,ph_))
        E1.rotation_mode='XYZ'; bake(ctx,E1,f)
# ---------- O: COUNTY – tremmer og guldnæser ----------
U=.1000
def O_county(ctx):
    M=ctx.M; X=O0.x; Yb=O0.y-.462; iv=[(38.9,48.2)]; w=MB(); r_=random.Random(3)
    for j in range(11):
        for i in range(-1,10):
            x0=X-3.6+(i+.5*(j%2))*.80; d=r_.uniform(0,.018); w.box(x0+.012,O0.y+1.35+d,j*.40+.012,x0+.788,O0.y+1.75,j*.40+.388)
    w.box(X-5,O0.y+1.40,0,X+5,O0.y+1.8,4.6); cw_=M.setdefault('cellw',plaster('cellw',.115,.22,1.1,.5,.9,.3)); wo=w.obj('cellwall',[cw_],bevel=.016,seg=2)
    g=empty('gate',(X,Yb,0)); b=MB()
    Z0,Z1=1.455,1.985
    for k in range(-23,24,2):
        if min(abs(k-c) for c in(-10,0,10))==1: b.cyl(k*U,0,0,Z0,.0135,14); b.cyl(k*U,0,Z1,4.6,.0135,14)
        else: b.cyl(k*U,0,0,4.6,.0135,14)
    for z in(.10,2.62,3.9): b.box(-24*U,-.020,z,24*U,.020,z+.05)
    for c in(-10,0,10):
        for z in(Z0,Z1): b.box((c-3)*U,-.018,z-.018,(c+3)*U,.018,z+.018)
    q=b.obj('bars',[M['iron']],True); q.parent=g
    for p in q.data.polygons: p.use_smooth=len(p.vertices)==4 and abs(p.normal.z)<.5
    T0=40.27
    def gf(t): u=lin(t,T0-.26,T0-.01); a=max(0,t-T0+.01); return dict(loc=(X,Yb,5.2*(1-u**1.9) if u<1 else .07*math.exp(-11*a)*abs(math.sin(a*27))))
    bake(ctx,g,gf); show(ctx,g,[(T0-.27,48.2)])
    s=Smoke('gsm',2600,ctx.M.setdefault('pdust',flat('pdust',(.46,.45,.435),.95)),T0-.02,((X-1.7,Yb-.1,.01),(X+1.7,Yb+.1,.06)),1.5,(.004,.016),seed=8,life=1.7,rise=.5); ctx.fx.append(s.at)
    NG=M['nose']=gold('nose',.17,bump=.10); nk=[('ace_bars',-10,[(40.61,.24),(40.94,.30),(41.16,.36)],40.61),('jay_bars',0,[(41.34,.34),(41.64,.40)],41.34),('old_bars',10,[(41.64,.47)],41.64)]; BR=[42.52,42.70,42.88]; ctx.nose=[]
    for i,(n,k,G,tm) in enumerate(nk):
        r,o=fig(ctx,n,(X+k*U,O0.y,0),0); h=headof(o); hb=h.rotation_euler.copy(); show(ctx,r,iv); ph=i*1.7
        lk=[[(39.2,0),(39.55,0),(39.68,32),(40.25,30),(40.33,0),(40.55,0),(40.64,-34),(41.3,-30),(41.45,10),(42.0,20),(42.2,8),(42.5,8),(42.62,0),(42.9,-16)],[(39.5,0),(39.7,-24),(40.0,20),(40.25,18),(40.33,0),(40.92,-22),(41.28,-14),(41.38,-36),(41.8,-32),(42.1,4),(42.4,6),(42.75,0)],[(39.6,0),(39.8,-30),(40.25,-30),(40.33,0),(41.1,-26),(41.58,-14),(41.68,-40),(42.1,-34),(42.6,-10),(42.95,0)]][i]
        px=[[(40.55,0),(40.64,-9),(41.0,-3),(42.0,2),(42.3,9),(42.6,10),(43,14)],[(41.28,2),(41.38,-10),(41.8,-3),(42.3,8),(42.8,10),(43.1,14)],[(41.58,2),(41.68,-12),(42.0,-5),(42.5,8),(42.9,10),(43.2,14)]][i]
        bake(ctx,h,lambda t,hb=hb,lk=lk,px=px,ph=ph:dict(rot=(hb.x+R(keys(t,px)+1.6*math.sin(t*2.6+ph)),hb.y+R(1.6*math.sin(t*1.9+ph)),hb.z+R(keys(t,lk)))),2); bake(ctx,r,lambda t,k=k,ph=ph:dict(loc=(X+k*U,O0.y,-.012*(t>=T0)*math.exp(-9*max(0,t-T0))),rot=(R(.8)*math.sin(t*1.7+ph),0,R(1.2)*math.sin(t*1.3+ph))),2)
        lid=[x for kk,x in o.items() if kk.split('.')[0]=='lid']; ey=[x for kk,x in o.items() if '_eye' in kk]
        def lids(t,lid=lid,ey=ey,tm=tm,i=i,b=BR[i]):
            k=keys(t,[(tm-.05,.46),(tm+.05,.06),(tm+.5,.30),(42.05,.30),(42.2,.05),(b,.02),(b+.3,.55)])
            for l in lid: l.rotation_euler[0]=R(-62)*(1-k)+R(8)*k
            c=ss(lin(t,42.0,42.2))*(1-ss(lin(t,b,b+.1)))
            for e in ey: e.rotation_euler=(R(14)*c,0,R(-17 if e.location.x>0 else 17)*c)   # skeler til sin egen næse
        ctx.fx.append(lids)
        base=empty(f'nb{i}',(0,-.160,.1115)); base.parent=h; base.matrix_parent_inverse=Matrix(); base.rotation_euler=(R(90-7),0,0)
        sh=lathe('nose',[(.0205,0),(.0195,.10),(.0172,.40),(.0152,.70),(.0140,.94),(.0125,1.0)],[NG],28); sh.parent=base; tp=uvs('ntip',.0158,NG,seg=24,rings=16); tp.parent=base; rb=[torus('nr',.0185-.0048*u,.0022,NG,(0,0,0),n=28,k=8) for u in(.25,.5,.75)]
        for x in rb: x.parent=base
        def L(t,G=G):
            v=0.
            for (tg,l) in G: v=mix(v,l,outback(lin(t,tg-.05,tg+.13),2.2)) if t>tg-.05 else v
            return v
        b0=BR[i]; vis=[(tm-.05,b0)]
        bake(ctx,sh,lambda t,L=L:dict(scale=(1,1,max(.001,L(t))))); bake(ctx,tp,lambda t,L=L:dict(loc=(0,0,L(t)))); 
        for x,u in zip(rb,(.25,.5,.75)): bake(ctx,x,lambda t,L=L,u=u:dict(loc=(0,0,L(t)*u))); show(ctx,x,vis)
        show(ctx,sh,vis); show(ctx,tp,vis); ctx.nose.append((base,L,b0,i))
    for (base,L,b0,i) in ctx.nose:
        ctx.sc.frame_set(round(b0*FPS)+1); bpy.context.view_layer.update(); mw=base.matrix_world.copy(); l=L(b0); r=np.random.default_rng(i); n=620; a=r.uniform(0,6.283,n); z=r.random(n); q=np.stack([.016*np.cos(a),.016*np.sin(a),z*l],1); P=np.array([tuple(mw@V(x)) for x in q]); d=Shed(f'nsh{i}',P,NG,b0,(.0026,.0085),.22,6.5,i,rel=(1-z)*.24+r.uniform(0,.05,n)); ctx.fx.append(d.at)
# ---------- P: DAMN – hovedrysten ----------
def P_damn(ctx):
    M=ctx.M; r,o=fig(ctx,'hero_boss',HP,math.pi); h=headof(o); hb=h.rotation_euler.copy(); show(ctx,r,[(38.9,48.2)])
    bake(ctx,r,lambda t:dict(loc=(HP.x,HP.y,0),rot=(0,R(.8)*math.sin(t*1.5),math.pi*(1-ss(lin(t,42.74,43.10)))+R(6)*math.exp(-6*max(0,t-43.1))*math.sin(max(0,t-43.1)*16)-R(4))),2)
    def hd(t):
        a=t-43.18; s=0
        if 0<a<1.42: s=17*math.sin(2*math.pi*2.05*a)*(1-lin(a,1.0,1.42))*min(1,a*8)
        rx=keys(t,[(39.2,-2),(40.27,-2),(40.33,-7),(40.6,0),(42.7,-3),(43.05,-4),(43.22,10),(43.9,12),(44.4,8),(44.55,-9),(45.0,-6),(45.2,16),(47.8,18)]); rz=keys(t,[(39.15,0),(39.35,-16),(40.2,-12),(40.6,8),(41.3,2),(41.6,-12),(42.3,-8),(42.7,0)]); return dict(rot=(hb.x+R(rx),hb.y+R(keys(t,[(44.5,0),(44.6,9),(45.0,6),(45.2,0)])),hb.z+R(rz+s)))
    bake(ctx,h,hd,1); lid=[x for k,x in o.items() if k.split('.')[0]=='lid']
    def lids(t):
        k=keys(t,[(43.0,.42),(43.16,.98),(43.75,.98),(43.92,.40),(44.5,.44),(44.58,.03),(45.2,.1)])
        for l in lid: l.rotation_euler[0]=R(-62)*(1-k)+R(8)*k
    ctx.fx.append(lids)
# ---------- Q: snurretoppe (HIT in his TOP) ----------
def Q_tops(ctx):
    M=ctx.M; rg=M['ring']; C=[torus('arena',QR,.013,rg,(QC.x,QC.y,.010),n=128,k=10),torus('arena2',QR+.06,.004,rg,(QC.x,QC.y,.006),n=128,k=8)]
    for c in C: show(ctx,c,[(38.9,48.2)])
    prof=[(.0005,0),(.012,.012),(.020,.045),(.030,.070),(.085,.112),(.150,.160),(.176,.196),(.180,.214),(.172,.232),(.150,.246),(.118,.258),(.086,.268),(.052,.278),(.034,.288),(.026,.302),(.0235,.330),(.022,.352)]
    HIT=46.02; FALL=47.48; END=47.75
    def mk(name,body,stripe,knob):
        root=empty(name); pz=empty(name+'p'); tx=empty(name+'t'); pz.parent=root; tx.parent=pz
        m=lathe(name+'_b',prof,[body,stripe],96,lambda i,j:1 if (j in(4,5) and (i//8)%3==0) or (j in(9,10,11) and (i//16)%3==0) else 0); m.parent=tx; sp=[m]
        for (z,rr,w) in((.214,.1805,.0055),(.257,.122,.0035),(.160,.150,.0035)): q=torus(name+'r',rr,w,knob if name=='tg' else M['trim'],(0,0,z),n=72,k=8); q.parent=tx
        kn=uvs(name+'_k',.034,knob,(0,0,.372),28,18); kn.parent=tx; return root,pz,tx,m,kn
    G=mk('tg',M['gold'],M['iron'],M['gold']); D=mk('td',M['iron'],M['trim'],M['trim'])
    def gp(t):
        if t<HIT:
            u=max(0,(HIT-t)/.85); a=2.4*u; j=lin(t,HIT-.24,HIT); return V((.17+.36*math.sin(min(a,2.6))*.9+.02,-.34*u*math.cos(a*1.5),.17*4*j*(1-j)*.95+.13*j*0))
        a=t-HIT; return V((.19+.14*(1-math.exp(-5*a))-.10*ss(lin(a,.4,1.5)),-.03+.05*math.sin(a*2.2),.06*abs(math.sin(a*14))*math.exp(-9*a)))
    def dp(t):
        if t<HIT: u=max(0,(HIT-t)/.85); a=2.1*u; return V((-.19-.33*math.sin(min(a,2.4)),.30*u*math.cos(a*1.4),0))
        a=t-HIT; e=1-math.exp(-2.6*a); b=min(1,a/.24); w=ss(lin(t,46.35,47.55)); return V((-.19-.045*e+.05*w*math.cos(a*5.2),.07*e+.05*w*math.sin(a*5.2),.095*4*b*(1-b)))
    bake(ctx,G[0],lambda t:dict(loc=QC+gp(t)+V((0,0,.004)))); bake(ctx,D[0],lambda t:dict(loc=QC+dp(t)+V((0,0,.004))))
    def tiltD(t):
        if t<HIT: return 6+2*math.sin(t*9)
        a=t-HIT; k=keys(t,[(HIT,20),(46.2,12),(46.41,17),(46.9,25),(47.12,33),(47.36,40),(FALL,50)]) if t<FALL else 50-3.*math.exp(-14*(t-FALL))*abs(math.sin((t-FALL)*34)); return k+1.5*math.sin(t*21)*(t<FALL)
    PD=[(45.0,0),(HIT,1.15),(46.41,1.75),(47.0,3.05),(FALL,4.35),(47.62,4.62),(END,4.70),(48.2,4.70)]
    pd=lambda t:2*math.pi*(keys(t,PD)+.14)
    bake(ctx,G[1],lambda t:dict(rot=(0,0,2*math.pi*1.25*t))); bake(ctx,G[2],lambda t:dict(rot=(R(4.5+1.2*math.sin(t*3)+13*math.exp(-6*max(0,t-HIT))*(t>=HIT)),0,0)))
    bake(ctx,D[1],lambda t:dict(rot=(0,0,pd(t)))); bake(ctx,D[2],lambda t:dict(rot=(R(tiltD(t)),0,0)))
    def spin(t): 
        if t<HIT: return 6.6*t
        a=min(t,END)-HIT; T_=END-HIT; return 6.6*HIT+4.6*(a-a*a/(2*T_))
    bake(ctx,G[3],lambda t:dict(rot=(0,0,2*math.pi*7.4*t))); bake(ctx,D[3],lambda t:dict(rot=(0,0,-2*math.pi*spin(t))))
    # knoppen – hans "top" – ryger af og hopper mod kameraet: 46.41 TOP, 46.67, 46.91
    show(ctx,D[4],[(38,HIT)]); kb=uvs('knob',.034,M['trim'],seg=28,rings=18); st=lathe('kst',[(.0005,-.06),(.021,-.058),(.022,-.03)],[M['iron']],24); st.parent=kb
    p0=QC+dp(HIT)+V((.03,-.03,.37)); W=[(HIT,p0),(46.41,QC+V((-.10,-.86,.034))),(46.67,QC+V((.06,-1.28,.034))),(46.86,QC+V((.13,-1.48,.034))),(47.0,QC+V((.17,-1.60,.034))),(47.6,QC+V((.26,-1.82,.034)))]
    def kf(t):
        for q,((a,p),(b,g)) in enumerate(zip(W,W[1:])):
            if t<=b or q==len(W)-2:
                u=lin(t,a,b); hgt=[.34,.17,.07,.025,0][q]; x=p.lerp(g,u if q<4 else 1-(1-u)**2); x.z+=hgt*4*u*(1-u); break
        d=(x-p0).length; return dict(loc=x,rot=(-d/.034*.35,.4*d,0))
    bake(ctx,kb,kf); show(ctx,kb,[(HIT,48.2)])
    s=Burst('tsp',420,M['gold'],HIT,p0,2.0,2.9,(.0035,.0125),seed=11,area=(.02,.02)); ctx.fx.append(s.at); s=Burst('tsc',160,M['trim'],HIT,p0,1.2,1.8,(.002,.006),seed=12,area=(.02,.02)); ctx.fx.append(s.at)
    ctx.gp=gp; e=rg.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; ctx.fx.append(lambda t:setattr(e,'default_value',.10+1.6*pulse(t,[45.21,46.02,46.41,47.48],7)) if t>40 else None)
def lights_stage(ctx):
    sc=ctx.sc; M=ctx.M; w=world(sc,(1,.99,.97),.0045); mo=flat('mote',(.9,.88,.82),.9)
    n=spot('n',(.0,-2.3,7.2),(0,0,.35),0,22.5,.16,.05,(1,.97,.92)); bn,vn=beam('bn',(.0,-2.3,7.2),(0,0,.0),22.2); rm=area('rimN',(1.9,2.6,3.0),(0,0,1.3),0,.8,(1,.98,.95)); rm2=area('rimN2',(-2.1,2.2,2.2),(0,0,1.2),0,.7,(1,.98,.95)); fn=area('fN',(-.9,-3.7,1.75),(0,0,1.62),0,1.0)
    o=spot('o',(O0.x-.5,O0.y-2.3,5.0),(O0.x,O0.y+.15,1.1),0,58,.45,.05,(1,.975,.93)); ob=area('oback',(O0.x+1.6,O0.y+.9,3.6),(O0.x,O0.y-.1,1.4),0,.7); of=area('ofill',(O0.x-1.8,O0.y-3.2,1.7),(O0.x,O0.y,1.5),0,1.2)
    p=spot('p',(HP.x-1.35,HP.y-2.5,3.1),(HP.x,HP.y,1.62),0,24,.5,.16,(1,.97,.92)); pr=area('pr',(HP.x+1.1,HP.y+1.25,2.5),(HP.x,HP.y,1.6),0,.7,(1,.98,.95)); pf=area('pf',(HP.x+1.0,HP.y-1.9,1.35),(HP.x,HP.y,1.6),0,.9)
    q=spot('q',(QC.x-.5,QC.y-.35,4.6),(QC.x,QC.y,0),0,25,.22,.035,(1,.97,.92)); bq,vq=beam('bq',(QC.x-.5,QC.y-.35,4.6),(QC.x,QC.y,0),24.5); qr=area('qr',(QC.x+1.5,QC.y+1.4,1.1),(QC.x,QC.y,.2),0,.6)
    show(ctx,bn,[(36.6,39.45)]); show(ctx,bq,[(44.9,48.2)])
    a=Motes('m1',260,mo,(0,-.4,0),1.0,3.2,1); b=Motes('m2',220,mo,(QC.x,QC.y,0),.8,2.6,2); ctx.fx+=[a.at,b.at]; show(ctx,a.o,[(36.0,39.45)]); show(ctx,b.o,[(44.95,48.2)])
    def fx(t):
        k=0 if t<36.70 else (1.5*math.exp(-9*(t-36.72))+1 if t>=36.72 else .5); 
        if 36.78<t<36.86: k*=.45
        k*=1+.45*pulse(t,[37.37,38.50,38.80],9); k*=1-ss(lin(t,39.05,39.40)); n.data.energy=1750*k; vn.default_value=.050*k; r0=.32+.68*ss(lin(t,36.7,36.75)) if t>36.2 else .32*lin(t,36.12,36.2); r0*=1-ss(lin(t,39.05,39.40)); rm.data.energy=95*r0; rm2.data.energy=70*r0; fn.data.energy=36*(t>36.7)*mix(1,.62,lin(t,38.4,38.8))*(1-ss(lin(t,39.05,39.4)))
        g=ss(lin(t,39.12,39.5))*(.42+.58*(t>=40.25)); g*=1+.7*pulse(t,[40.27],9)+.25*pulse(t,[40.61,41.34,41.64],8); g*=mix(1,.16,ss(lin(t,42.95,43.3))); o.data.energy=1500*g; ob.data.energy=75*g; of.data.energy=20*g
        h=ss(lin(t,42.72,43.05))*(1-.93*ss(lin(t,44.95,45.2))); p.data.energy=900*h; pr.data.energy=(46+40*h)*(t>39.0)*(1-.72*ss(lin(t,44.95,45.2))); pf.data.energy=30*h
        j=ss(lin(t,44.90,45.18)); j*=1+.55*pulse(t,[46.02],8); q.data.energy=900*j; vq.default_value=.040*j; qr.data.energy=26*j
    ctx.fx.append(fx)
def cam_stage(ctx):
    K=[]; X=O0.x
    def k(t,p,g,l=45,ro=0,f=1.4,fo=None,sh=.10): K.append((t,tuple(p),tuple(g),l,ro,f,fo,sh))
    k(36.0,V((0,-5.3,1.15)),V((0,0,1.25)),42,0,1.6,5.2,.10); k(36.70,V((0,-5.0,1.18)),V((0,0,1.25)),42,0,1.6,4.9,.10); k(37.20,V((.1,-4.9,1.45)),V((0,0,1.18)),41,0,1.6,4.8,.10); k(37.45,V((.25,-5.0,2.25)),V((0,0,.92)),39,0,1.8,4.9,.10); k(37.95,V((.10,-4.8,2.10)),V((0,0,1.02)),40,0,1.6,4.7,.11)
    k(38.44,V((-.15,-4.0,1.50)),V((0,0,1.30)),44,-1.5,1.4,3.9,.11); k(38.80,V((-.05,-3.5,1.44)),V((0,0,1.38)),46,1.,1.4,3.4,.11); k(39.00,V((.2,-3.45,1.46)),V((.1,0,1.40)),46,1.,1.4,3.4,.11)
    k(39.42,V((X-.62,-3.7,1.72)),V((X+.02,O0.y,1.52)),42,0,1.6,6.7,.09); k(40.20,V((X-.50,-2.9,1.70)),V((X+.0,O0.y,1.54)),43,0,1.6,5.9,.09); k(40.56,V((X-.38,-1.2,1.64)),V((X-.70,O0.y,1.60)),46,0,1.6,4.1,.11); k(40.92,V((X-.20,.02,1.62)),V((X-.98,O0.y,1.64)),50,0,1.4,2.85,.11); k(41.20,V((X-.02,.02,1.62)),V((X-.62,O0.y,1.64)),50,0,1.4,2.85,.11); k(41.42,V((X+.52,-.05,1.62)),V((X-.02,O0.y,1.64)),50,0,1.4,2.85,.11); k(41.60,V((X+.80,-.05,1.62)),V((X+.35,O0.y,1.64)),50,0,1.4,2.9,.11); k(41.84,V((X+1.10,-.30,1.62)),V((X+.82,O0.y,1.62)),48,0,1.5,3.1,.11); k(42.40,V((X+.30,-1.55,1.62)),V((X+.08,O0.y,1.56)),42,0,1.7,4.3,.10)
    k(42.98,V((HP.x+.62,-3.35,1.66)),V((HP.x+.12,HP.y,1.62)),50,0,1.4,2.15,.10); k(43.22,V((HP.x+.36,-3.30,1.64)),V((HP.x+.03,HP.y,1.62)),56,0,1.2,2.0,.10); k(44.30,V((HP.x+.08,-3.02,1.64)),V((HP.x+.0,HP.y,1.63)),58,0,1.2,1.72,.10); k(44.52,V((HP.x+.04,-3.02,1.64)),V((HP.x+.0,HP.y,1.63)),56,0,1.2,1.72,.09); k(44.70,V((HP.x+.0,-3.10,1.66)),V((HP.x+.0,HP.y,1.62)),50,168,1.2,1.80,-.06); k(44.93,V((HP.x+.05,-3.3,1.64)),V((HP.x+.02,HP.y,1.58)),46,190,1.3,2.0,-.06)
    c=QC; k(45.24,V((c.x+.12,c.y-3.0,.86)),V((c.x+.0,c.y,.25)),54,360,1.6,2.95,.14); k(45.90,V((c.x+.03,c.y-2.80,.70)),V((c.x+.0,c.y,.25)),57,360,1.6,2.78,.14); k(46.06,V((c.x-.02,c.y-2.72,.68)),V((c.x-.03,c.y,.26)),58,361.6,1.6,2.7,.14); k(46.5,V((c.x-.05,c.y-2.74,.62)),V((c.x-.05,c.y,.24)),56,360,1.6,2.72,.14); k(47.45,V((c.x-.12,c.y-2.45,.52)),V((c.x-.05,c.y+.02,.20)),52,360,1.5,2.45,.14); k(47.70,V((c.x-.08,c.y-2.28,.54)),V((c.x-.05,c.y+.02,.20)),49,360,1.5,2.2,.13)
    g=c+ctx.gp(48.0); k(47.90,V((g.x+.0,g.y-.70,.78)),V((g.x,g.y,.24)),42,360,1.8,.85,.03); k(48.05,V((g.x,g.y-.10,.46)),V((g.x,g.y,.24)),40,360,2.,.22,.0); k(48.3,V((g.x,g.y-.09,.44)),V((g.x,g.y,.24)),40,360,2.,.2,.0)
    ctx.K=K; ctx.cam=Cam(ctx,K,seed=3); return ctx.cam
def scene_stage(a,b):
    ctx=Ctx(a,b); eye_mat(ctx.M); M=ctx.M; fl=clay('floor',.016,rough=.30,bump=.10,tint=(1,.99,.98)); mesh('floor',[(-40,-40,0),(50,-40,0),(50,50,0),(-40,50,0)],[(0,1,2,3)],fl)
    N_zone(ctx); O_county(ctx); P_damn(ctx); Q_tops(ctx); lights_stage(ctx); cam_stage(ctx); return ctx
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[2:]]; q=time.time(); ctx=scene_stage(36.1,48.15); sc=ctx.sc; W,H,spp=[int(x) for x in sys.argv[1].split('x')]; setup_render(sc,W,H,spp); sc.cycles.use_light_tree=False; sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.5; print('BUILD',round(time.time()-q,1),flush=True)
    for t in ts:
        f=round(t*FPS); sc.frame_set(f+1); [fx(f/FPS) for fx in ctx.fx]; bpy.context.view_layer.update(); shot(sc,f'test/s_{t:05.2f}.jpg')
