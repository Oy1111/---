"""Filmens motor: tidslinje, kamera, bagning, partikler, guldrevner, lys."""
from block import *
from block import _newm
import block, figs
from words import L as LINES,P0,BEAT0,DROP,beats
from scipy.interpolate import PchipInterpolator
FPS=24
def ss(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def lin(t,a,b): return min(1,max(0,(t-a)/(b-a)))
def seg(t,a,b): return ss(lin(t,a,b))
def outback(x,s=1.7): x=min(1,max(0,x))-1; return 1+x*x*((s+1)*x+s)
def outexp(x): x=min(1,max(0,x)); return 1-2**(-9*x) if x<1 else 1.
def spring(t,f=3.,d=6.): return 1-math.exp(-d*t)*math.cos(2*math.pi*f*t) if t>0 else 0.
def mix(a,b,u): return a+(b-a)*u
def keys(t,K):
    """stykkevis lineær: [(t,v),...]"""
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: return x+(y-x)*(t-a)/(b-a) if b>a else y
    return K[-1][1]
class Ctx:
    def __init__(s,a,b): s.a,s.b=a,b; s.fx=[]; s.sc=reset(); s.M=mats(); s.figs={}
    def need(s,a,b): return a<s.b+.05 and b>s.a-.05
    def frames(s,a=None,b=None):
        a=s.a if a is None else max(a,s.a); b=s.b if b is None else min(b,s.b); return range(int(math.floor(a*FPS))-1,int(math.ceil(b*FPS))+2)
FCI={'CONSTANT':0,'LINEAR':1}
def fc_write(o,path,idx,fr,vals,mode='LINEAR'):
    """skriv en hel fcurve på én gang"""
    ad=o.animation_data or o.animation_data_create()
    if ad.action is None: ad.action=bpy.data.actions.new(o.name+'_a')
    fc=ad.action.fcurve_ensure_for_datablock(o,path,index=idx); kp=fc.keyframe_points; kp.clear(); n=len(fr); kp.add(n); a=np.empty(2*n); a[0::2]=fr; a[1::2]=vals; kp.foreach_set('co',a); kp.foreach_set('interpolation',[FCI[mode]]*n); fc.update()
def bake(ctx,o,fn,step=1,mode=None,rot='XYZ'):
    """fn(t)-> dict(loc=,rot=,scale=) for alle frames i bidden. step=2 => figurer på 2'ere (stop-motion)"""
    fr=[];D={}
    for f in ctx.frames():
        g=f-(f%step); r=fn(g/FPS); fr.append(f+1-(.5 if step>1 else 0))   # skift på 2'ere ligger mellem lukkertiderne, ellers dobbelteksponering
        for k,v in r.items():
            if k=='s': k='scale'; v=(v,)*3 if not hasattr(v,'__len__') else v
            D.setdefault(k,[]).append(tuple(v))
    o.rotation_mode=rot
    for k,v in D.items():
        p={'loc':'location','rot':'rotation_euler' if rot!='QUATERNION' else 'rotation_quaternion','scale':'scale'}[k]; v=np.array(v)
        for i in range(v.shape[1]): fc_write(o,p,i,fr,v[:,i],mode or ('LINEAR' if step==1 else 'CONSTANT'))
def show(ctx,root,ivs,rec=True):
    """synlig kun i intervallerne [(a,b)]"""
    obs=figs.collect(root) if rec else [root]; fr=[f+1 for f in ctx.frames()]; v=[0. if any(a<=(f-1)/FPS+1e-6<b for a,b in ivs) else 1. for f in fr]
    for o in obs:
        if min(v)==max(v): o.hide_render=bool(v[0]); continue
        fc_write(o,'hide_render',0,fr,v,'CONSTANT')
# ---------- kamera ----------
class Cam:
    """nøgler: (t, pos, mål, lens, roll, blænde, fokus, shift) – PCHIP, bagt pr. frame"""
    def __init__(s,ctx,K,seed=0):
        sc=ctx.sc; c=bpy.data.cameras.new('cam'); s.o=o=link(bpy.data.objects.new('cam',c)); sc.camera=o; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.clip_start=.02; c.clip_end=900; c.dof.use_dof=True
        T=[k[0] for k in K]; A=np.array([[*k[1],*k[2],k[3],k[4],math.log(k[5]),(k[6] if k[6] else (Vector(k[1])-Vector(k[2])).length),k[7]] for k in K],float); P=PchipInterpolator(T,A,axis=0); fr=[];Q=[];X=[];last=None
        for f in ctx.frames():
            t=min(max(f/FPS,T[0]),T[-1]); v=P(t); p=Vector(v[:3]); g=Vector(v[3:6]); d=(g-p).length; w=.0042*d*min(1,v[6]/40)
            j=lambda k,sp: mnoise.noise(Vector((t*sp,k*7.7+seed,1.3)))
            p=p+Vector((j(0,.55),j(1,.5),j(2,.6)))*w*1.5; g=g+Vector((j(3,.6),j(4,.55),j(5,.6)))*w; dr=(g-p); q=dr.to_track_quat('-Z','Y')@Euler((0,0,R(v[7])+R(.25)*j(6,.4))).to_quaternion()
            if last is not None and q.dot(last)<0: q.negate()
            last=q.copy(); fr.append(f+1); X.append([*p,*q,v[6],math.exp(v[8]),v[9],v[10]])
        X=np.array(X); o.rotation_mode='QUATERNION'
        for i in range(3): fc_write(o,'location',i,fr,X[:,i])
        for i in range(4): fc_write(o,'rotation_quaternion',i,fr,X[:,3+i])
        fc_write(c,'lens',0,fr,X[:,7]); fc_write(c,'dof.aperture_fstop',0,fr,X[:,8]); fc_write(c,'dof.focus_distance',0,fr,X[:,9]); fc_write(c,'shift_y',0,fr,X[:,10])
# ---------- partikler (Cycles-punkter = ægte kugler) ----------
def points(name,n,mat):
    me=bpy.data.meshes.new(name); me.from_pydata([(0,0,-50)]*n,[],[]); a=me.attributes.new('rad','FLOAT','POINT'); o=link(bpy.data.objects.new(name,me)); me.materials.append(mat)
    ng=bpy.data.node_groups.new(name,'GeometryNodeTree'); ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N=ng.nodes; i=N.new('NodeGroupInput'); u=N.new('NodeGroupOutput'); m=N.new('GeometryNodeMeshToPoints'); q=N.new('GeometryNodeInputNamedAttribute'); q.data_type='FLOAT'; q.inputs['Name'].default_value='rad'; sm=N.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value=mat
    ng.links.new(i.outputs[0],m.inputs['Mesh']); ng.links.new(q.outputs[0],m.inputs['Radius']); ng.links.new(m.outputs[0],sm.inputs['Geometry']); ng.links.new(sm.outputs[0],u.inputs[0]); md=o.modifiers.new('gn','NODES'); md.node_group=ng; return o
def setpts(o,P,rad):
    me=o.data; me.vertices.foreach_set('co',np.asarray(P,np.float32).reshape(-1)); me.attributes['rad'].data.foreach_set('value',np.asarray(rad,np.float32)); me.update()
def sample(objs,n,seed=0):
    """punkter jævnt på figurens overflade (verdenskoordinater)"""
    rng=np.random.default_rng(seed); T=[]; dg=bpy.context.evaluated_depsgraph_get()
    for o in objs:
        if o.type not in('MESH','CURVE'): continue
        me=o.evaluated_get(dg).to_mesh(); 
        if me is None or not len(me.polygons): continue
        me.calc_loop_triangles(); c=get_co(me); mw=np.array(o.matrix_world); c=c@mw[:3,:3].T+mw[:3,3]; t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); T.append(c[t.reshape(-1,3)]); o.evaluated_get(dg).to_mesh_clear()
    T=np.concatenate(T); ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); k=rng.choice(len(T),n,p=ar/ar.sum()); a,b=rng.random((2,n)); m=a+b>1; a[m]=1-a[m]; b[m]=1-b[m]; return T[k,0]+(T[k,1]-T[k,0])*a[:,None]+(T[k,2]-T[k,0])*b[:,None]
def dissolve(ctx,objs):
    """gør figurens materialer opløselige oppefra: returnerer sæt-højde-funktion"""
    vals=[]; done={}
    for o in objs:
        if not o.data or not hasattr(o.data,'materials'): continue
        for i,m in enumerate(o.data.materials):
            if m is None: continue
            if m.name not in done:
                c=m.copy(); nt=c.node_tree; out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]; src=out.inputs[0].links[0].from_socket; g=nt.nodes.new('ShaderNodeNewGeometry'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],s.inputs[0]); nn=nt.nodes.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=9.; nn.inputs['Detail'].default_value=5; nt.links.new(g.outputs['Position'],nn.inputs['Vector'])
                a=nt.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.55; nt.links.new(nn.outputs[0],a.inputs[0]); nt.links.new(s.outputs[2],a.inputs[2]); v=nt.nodes.new('ShaderNodeValue'); v.outputs[0].default_value=9; k=nt.nodes.new('ShaderNodeMath'); k.operation='GREATER_THAN'; nt.links.new(a.outputs[0],k.inputs[0]); nt.links.new(v.outputs[0],k.inputs[1]); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(k.outputs[0],mx.inputs[0]); nt.links.new(src,mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs[0]); vals.append(v); done[m.name]=c
            o.data=o.data if o.data.users==1 else o.data.copy(); o.data.materials[i]=done[m.name]
    def setz(z):
        for v in vals: v.outputs[0].default_value=z+.275
    return setz
class Dust:
    """figur -> fin aske der drysser lodret ned af silhuetten og først breder sig ved landing (kegle, ikke cylinder)"""
    def __init__(s,ctx,name,root,mat,t0,dur=.75,n=46000,h=2.0,seed=1,wind=(.30,-.10)):
        s.t0,s.dur,s.h=t0,dur,h; objs=figs.collect(root); bpy.context.view_layer.update(); s.P=sample(objs,n,seed); r=np.random.default_rng(seed); s.set=dissolve(ctx,objs); s.o=points(name,n,mat); c=np.array(root.matrix_world.translation); s.c=c
        hh=(s.P[:,2]-c[2])/h; s.rel=t0+dur*(1-hh)*.92+r.uniform(-.03,.05,n)+.10*r.random(n)**4
        q=np.abs(r.normal(0,.36,n)).clip(0,1.15); a=r.uniform(0,6.283,n); rr=.52*q*(1+.16*np.sin(a*3+seed)+.09*np.sin(a*7)); cone=.20*np.exp(-(q/.42)**2)+.012*np.exp(-(q/.9)**2)
        s.T=np.stack([c[0]+rr*np.cos(a),c[1]+rr*np.sin(a),c[2]+cone*r.random(n)**.45+.003],1); s.rad=np.clip(.0031*np.exp(r.normal(0,.42,n)),.0016,.010); s.v=r.normal(0,1.,(n,3)); s.w=np.array([*wind,0]); s.g=7.0*r.uniform(.72,1.12,n)
        s.k=(r.random(n)<.10)                      # svævestøv: driver af med vinden og forsvinder
    def at(s,t):
        s.set(s.c[2]+s.h*1.04*(1-lin(t,s.t0,s.t0+s.dur))-.06 if t>s.t0-.02 else 9)
        tau=np.maximum(0,t-s.rel); zf=s.T[:,2]; H=np.maximum(.01,s.P[:,2]-zf); tf=np.sqrt(2*H/s.g); u=np.clip(tau/tf,0,1); P=s.P.copy(); e=(u**5)[:,None]; b=np.sin(np.pi*u)[:,None]
        P[:,:2]=s.P[:,:2]*(1-e)+s.T[:,:2]*e+s.w[:2]*b*.16+s.v[:,:2]*b*.022; P[:,2]=s.P[:,2]-H*u**2; R_=s.rad.copy()
        k=s.k; T=tau[k]; life=np.clip(1-T/1.5,0,1); D=np.stack([s.w[0]*T*1.7+.10*np.sin(T*5+s.v[k,0]*3)*T,s.w[1]*T*1.7+.08*np.cos(T*4+s.v[k,1]*3)*T,.16*T-.20*T**2+s.v[k,2]*.10*T],1); P[k]=s.P[k]+D; P[k,2]=np.maximum(P[k,2],.01); R_[k]*=life*.85
        P[tau<=0]=(0,0,-50); setpts(s.o,P,R_)
class Burst:
    """stænk/støv fra et sted: ballistisk, lander på jorden"""
    def __init__(s,name,n,mat,t0,c,spread=1.6,up=4.2,rad=(.012,.05),g=9.8,seed=0,ground=.0,area=(.25,.25),cone=.9,life=None,flat=.55,sink=None):
        r=np.random.default_rng(seed); s.t0=t0; s.o=points(name,n,mat); a=r.uniform(0,6.283,n); k=r.random(n)**.7; s.p=np.array(c)+np.stack([r.normal(0,area[0],n),r.normal(0,area[1],n),np.zeros(n)],1); s.v=np.stack([np.cos(a)*spread*k*cone,np.sin(a)*spread*k*cone,up*r.uniform(.25,1.,n)*(1-.45*k)],1); s.r=r.uniform(*rad,n)**1.0; s.r*=np.where(r.random(n)<.7,.55,1.); s.g=g; s.gr=ground; s.d=r.uniform(0,.05,n); s.life=life; s.flat=flat; s.sink=sink
    def at(s,t):
        tau=t-s.t0-s.d
        if t<s.t0-.02 or (s.life and t>s.t0+s.life): setpts(s.o,np.full((len(s.r),3),(0,0,-50.)),s.r); return
        T=np.maximum(tau,0); P=s.p+s.v*T[:,None]; P[:,2]-=.5*s.g*T**2; hit=(s.v[:,2]+np.sqrt(np.maximum(0,s.v[:,2]**2+2*s.g*np.maximum(0,s.p[:,2]-s.gr))))/s.g; m=T>hit; Q=s.p+s.v*hit[:,None]; Q[:,2]=s.gr+s.r*.10; P[m]=Q[m]; P[tau<0]=(0,0,-50); R_=np.where(m,s.r*(1-(1-s.flat)*np.clip((T-hit)*9,0,1)),s.r)
        if s.sink: k=seg(t,s.sink[0],s.sink[1]); P[:,2]-=k*.14*m; R_=R_*(1-.9*k*m)
        setpts(s.o,P,R_)
class Smoke:
    """støvsky af bløde puffer: klynger af fint pudder der vokser, driver og lægger sig (ikke en kasse korn)"""
    def __init__(s,name,n,mat,t0,box,vel=2.2,rad=(.006,.022),seed=0,life=2.6,rise=.5,fine=.34,dens=3.4):
        r=np.random.default_rng(seed); n=int(n*dens); s.t0,s.life=t0,life; s.o=points(name,n,mat); b=np.array(box,float); L=b[1]-b[0]; m=max(12,int(7*max(L[0],L[1])))
        c=b[0]+L*r.random((m,3)); c[:,2]=b[0][2]+L[2]*.30*r.random(m)**2; a=r.uniform(0,6.283,m); cv=np.stack([.75*np.cos(a),-.30-.75*np.abs(np.sin(a)),rise*r.uniform(.10,1.,m)],1)*vel*r.uniform(.30,1.,m)[:,None]; R0=vel*r.uniform(.12,.30,m); k=r.integers(0,m,n)
        u=r.normal(0,1,(n,3)); u/=np.linalg.norm(u,axis=1)[:,None]; u*=(r.random(n)**(1/2.4))[:,None]; w=1+.35*np.sin(u[:,0]*7+k)+.25*np.sin(u[:,2]*9+k*2.1); s.c,s.cv,s.u,s.R=c[k],cv[k],u*w[:,None],R0[k]; s.r=np.clip(np.exp(r.normal(math.log((rad[0]+rad[1])*.5*fine),.45,n)),rad[0]*.22,rad[1]*.8); s.f=r.uniform(.45,1,n)
    def at(s,t):
        tau=t-s.t0
        if tau<0 or tau>s.life: setpts(s.o,np.full((len(s.r),3),(0,0,-50.)),s.r); return
        k=(1-math.exp(-4.2*tau))/4.2; g=.035+s.R*(1-math.exp(-3.4*tau))+.05*tau; P=s.c+s.cv*k+s.u*g[:,None]; P[:,2]=np.abs(P[:,2])-.13*tau**2*s.f; P[:,2]=np.where(P[:,2]<.008,.008,P[:,2]); fade=np.clip((s.life*s.f-tau)/(.55*s.life),0,1)*min(1,.35+tau*9); setpts(s.o,P,s.r*fade)
# ---------- guldrevner ----------
def flatprof(r,k):
    """flad ellipse-profil til indlagte guldårer (kintsugi) på vandret flade"""
    n=f'prof_{r:.4f}_{k:.2f}'; o=bpy.data.objects.get(n)
    if o: return o
    cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='2D'; s=cu.splines.new('POLY'); m=12; s.points.add(m-1); s.use_cyclic_u=True
    for i in range(m): a=2*math.pi*i/m; s.points[i].co=(r*1.12*math.cos(a),r*k*math.sin(a),0,1)
    o=link(bpy.data.objects.new(n,cu)); o.hide_render=True; o.location=(0,0,-30); return o
class Crack:
    """kurve der løber: fx(t) sætter bevel_factor_end"""
    def __init__(s,pts,r,mat,t0,t1,seed=0,name='crack',taper=True,flat=0.):
        n=len(pts); rr=[(.55+.45*math.sin(math.pi*min(1,(i/(n-1))*1.6+.25)))*(1-.55*(i/(n-1)) if taper else 1)*(1+.25*mnoise.noise(Vector((i*.9,seed,0)))) for i in range(n)]
        s.o=curve(name,pts,r,mat,radii=rr,res=2,poly=True); s.o.data.bevel_factor_mapping_end='SPLINE'; s.t0,s.t1=t0,t1; s.last=None
        if flat: s.o.data.twist_mode='Z_UP'; s.o.data.bevel_mode='OBJECT'; s.o.data.bevel_object=flatprof(r,flat)
    def at(s,t):
        u=lin(t,s.t0,s.t1); u=1-(1-u)**1.6
        if u!=s.last: s.o.data.bevel_factor_end=u; s.o.hide_render=u<=.001; s.last=u
def jag(a,b,n,amp,seed,plane='xy'):
    """hakket revnelinje a->b"""
    a,b=Vector(a),Vector(b); r=random.Random(seed); d=(b-a); s=Vector((-d.y,d.x,0)).normalized() if plane=='xy' else Vector((-d.z,0,d.x)).normalized(); P=[]
    for i in range(n+1): u=i/n; k=math.sin(math.pi*u)**.5; P.append(a+d*u+s*(r.uniform(-amp,amp)*k+amp*1.3*math.sin(u*5+seed)*k)+d*(r.uniform(-.3,.3)/n if 0<i<n else 0))
    return P
def facade_paths(i,seed,t0,dur,zmax=1.,n=2):
    """revner op ad bogstav i mellem vinduerne; returnerer lister af punkter + tider"""
    C2,w=block.GL[i]; nx=int(w/.78); fh=1.225; cw=w/nx; r=random.Random(seed); out=[]; Lh=block.LH
    def ok(x,z): return inside(C2,x+w/2,min(z,Lh-.05)) and inside(C2,x+w/2-.10,min(z,Lh-.05)) and inside(C2,x+w/2+.10,min(z,Lh-.05))
    for q in range(n):
        x=r.choice([k*cw-w/2 for k in range(0,nx+1)]); tries=0
        while not ok(x+.0,.35) and tries<30: x=r.uniform(-w/2+.15,w/2-.15); tries+=1
        P=[(x,.0)]; z=.0; br=[]
        while z<Lh*zmax-.2:
            z2=z+fh*r.uniform(.42,.62); c=[x+r.uniform(-.34,.34) for _ in range(12)]+[x]; c=[k for k in c if ok(k,z2)]
            if not c: break
            x2=r.choice(c); xm=(x+x2)/2+r.uniform(-.10,.10); zm=(z+z2)/2; P+=[(xm if ok(xm,zm) else x2,zm),(x2,z2)]; x,z=x2,z2
            if r.random()<.62: br.append((len(P)-1,r.choice((-1,1))))
        out.append((P,.055,t0,t0+dur,None))
        for (k,sg) in br:
            x,z=P[k]; B=[(x,z)]
            for _ in range(r.randint(2,5)):
                x2,z2=x+sg*r.uniform(.14,.34),z+r.uniform(-.12,.34)
                if not ok(x2,z2): break
                B.append((x2,z2)); x,z=x2,z2
            if len(B)>1: u=k/len(P); a=t0+dur*(1-(1-u)**(1/1.6)); out.append((B,.032,a,a+.16,None))
    return out
# ---------- lys og verden ----------
def sky(ctx):
    """baggrund: kamera ser studie-gradient, resten får blødt himmellys"""
    w=bpy.data.worlds.new('w'); ctx.sc.world=w; w.use_nodes=True; nt=w.node_tree; out=[n for n in nt.nodes if n.type=='OUTPUT_WORLD'][0]; A=nt.nodes['Background']; B=nt.nodes.new('ShaderNodeBackground'); lp=nt.nodes.new('ShaderNodeLightPath'); mx=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); nt.links.new(A.outputs[0],mx.inputs[1]); nt.links.new(B.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs[0])
    tc=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],s.inputs[0]); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.0; r.color_ramp.elements[1].position=.75; r.color_ramp.elements[0].color=(1,1,.995,1); r.color_ramp.elements[1].color=(.50,.50,.505,1); nt.links.new(s.outputs[2],r.inputs[0]); nt.links.new(r.outputs[0],B.inputs[0]); A.inputs[0].default_value=(1,1,1,1); return A,B
def setvis(o,cam=True,sh=True):
    o.visible_camera=cam; o.visible_shadow=sh
def eye_mat(M):
    """procedurel iris i objekt-koordinater: glat i ekstremt nærbillede"""
    m,nt,b=_newm('eyew'); tc=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],s.inputs[0]); c=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(s.outputs[0],c.inputs[0]); nt.links.new(s.outputs[2],c.inputs[1]); ln=nt.nodes.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; nt.links.new(c.outputs[0],ln.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value=.0400; nt.links.new(ln.outputs['Value'],mr.inputs[0])
    r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(.002,.002,.002,1); e[1].position=1.; e[1].color=(.56,.55,.53,1)
    for p,cc in ((.215,(.002,.002,.002,1)),(.240,(.040,.036,.032,1)),(.36,(.13,.118,.104,1)),(.455,(.030,.027,.024,1)),(.490,(.010,.009,.009,1)),(.535,(.60,.59,.57,1)),(.80,(.62,.61,.59,1))): k=e.new(p); k.color=cc
    # radiale striber
    at=nt.nodes.new('ShaderNodeMath'); at.operation='ARCTAN2'; nt.links.new(s.outputs[2],at.inputs[0]); nt.links.new(s.outputs[0],at.inputs[1]); cv=nt.nodes.new('ShaderNodeCombineXYZ'); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=9.; nt.links.new(at.outputs[0],mu.inputs[0]); nt.links.new(mu.outputs[0],cv.inputs[0]); m2=nt.nodes.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=2.2; nt.links.new(mr.outputs[0],m2.inputs[0]); nt.links.new(m2.outputs[0],cv.inputs[1]); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.4; n.inputs['Detail'].default_value=6; nt.links.new(cv.outputs[0],n.inputs['Vector'])
    nr=nt.nodes.new('ShaderNodeMapRange'); nr.inputs['From Min'].default_value=.35; nr.inputs['From Max'].default_value=.68; nr.inputs['To Min'].default_value=.35; nr.inputs['To Max'].default_value=1.75; nt.links.new(n.outputs[0],nr.inputs[0]); wn=nt.nodes.new('ShaderNodeMath'); wn.operation='LESS_THAN'; wn.inputs[1].default_value=.49; nt.links.new(mr.outputs[0],wn.inputs[0]); mxf=nt.nodes.new('ShaderNodeMix'); mxf.data_type='FLOAT'; mxf.inputs[2].default_value=1.; nt.links.new(wn.outputs[0],mxf.inputs[0]); nt.links.new(nr.outputs[0],mxf.inputs[3]); nt.links.new(mr.outputs[0],r.inputs[0]); ml=nt.nodes.new('ShaderNodeVectorMath'); ml.operation='SCALE'; nt.links.new(r.outputs[0],ml.inputs[0]); nt.links.new(mxf.outputs[0],ml.inputs['Scale']); nt.links.new(ml.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.07; b.inputs['Coat Weight'].default_value=1.; b.inputs['Coat Roughness'].default_value=.02; b.inputs['Specular IOR Level'].default_value=.6; 
    for k in ('eyew','iris','pupil'): M[k]=m
    return m
def fig(ctx,name,loc=(0,0,0),rot=0.,sc=1.):
    r,o=figs.load(name,ctx.M); r.location=loc; r.rotation_euler=(0,0,rot); r.scale=(sc,)*3; return r,o
def headof(o): return [v for k,v in o.items() if k.split('.')[0].endswith('_head')][0]
def nod(t,amp=5.,ph=0.,every=2): 
    """nik på slaget"""
    x=((t-BEAT0)/P0/every+ph)%1.; return amp*math.exp(-3.2*x)*math.cos(math.pi*x*1.2)
# ---------- render ----------
def depth_node(sc,out):
    """skriver dybde pr. frame (EXR, halv præcision) gennem CPU-kompositoren"""
    sc.view_layers[0].use_pass_z=True; sc.render.compositor_device='CPU'; ng=bpy.data.node_groups.new('C','CompositorNodeTree'); sc.compositing_node_group=ng
    rl=ng.nodes.new('CompositorNodeRLayers'); rl.scene=sc; ng.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); go=ng.nodes.new('NodeGroupOutput'); ng.links.new(rl.outputs['Image'],go.inputs[0])
    fo=ng.nodes.new('CompositorNodeOutputFile'); fo.format.media_type='IMAGE'; fo.format.file_format='OPEN_EXR'; fo.format.color_mode='BW'; fo.format.color_depth='16'; fo.format.exr_codec='DWAA'; fo.directory=os.path.abspath(out)+'/'; fo.file_output_items.new('FLOAT','z'); ng.links.new(rl.outputs['Depth'],fo.inputs[0]); return fo
def render(ctx,frames,out,w=720,h=1280,spp=5,blur=True,exposure=0.,lt=False,depth=True):
    sc=ctx.sc; setup_render(sc,w,h,spp,exposure=exposure); sc.cycles.use_light_tree=lt; sc.render.use_motion_blur=blur; sc.render.motion_blur_shutter=.5; os.makedirs(out,exist_ok=True); sc.frame_start=0; sc.frame_end=2000
    if depth: fo=depth_node(sc,out)
    for f in frames:
        p=f'{out}/{f:05d}.jpg'
        if os.path.exists(p): continue
        t=f/FPS; sc.frame_set(f+1)
        for fx in ctx.fx: fx(t)
        bpy.context.view_layer.update(); sc.render.filepath=p+'.tmp.jpg'; q=time.time()
        if depth: fo.file_name=f'{f:05d}_'
        bpy.ops.render.render(write_still=True)
        os.replace(p+'.tmp.jpg',p); print('F',f,round(time.time()-q,2),flush=True)
