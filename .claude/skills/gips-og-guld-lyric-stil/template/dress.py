"""Påklædning med ægte stofsimulering. Kør: python dress.py NAVN  ->  lib/NAVN.blend + test/f_NAVN.jpg"""
import sys,json,time
from heads import *
import people as P
from mathutils.kdtree import KDTree
J=P.J; POSES=P.POSES
def tube(cs,n=36):
    V=[];F=[]
    for c,rx,ry,X,Y in cs:
        for j in range(n): a=2*math.pi*j/n; V.append(Vector(c)+Vector(X)*rx*math.cos(a)+Vector(Y)*ry*math.sin(a))
    for i in range(len(cs)-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    F.append(tuple(range(n))[::-1]); F.append(tuple((len(cs)-1)*n+j for j in range(n))); return V,F
def limb(pts,rs,n=24):
    """rør langs punkter"""
    T,N=frames([Vector(p) for p in pts]); return tube([(p,r,r,N[i],T[i].cross(N[i])) for i,(p,r) in enumerate(zip(pts,rs))],n)
def lerp(a,b,u): return Vector(a).lerp(Vector(b),u)
def mir(p,sx): return Vector((p[0]*sx,p[1],p[2]))
def shell(parts,name,vox,sm,cut):
    objs=[mesh('q',V,F) for V,F in parts]; o=join_mesh(objs,name,None)
    for x in objs: bpy.data.objects.remove(x)
    o.data.materials.clear(); remesh(o,vox,sm,.5); co=get_co(o.data); kill=np.array([cut(p) for p in co])
    bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.where(kill)[0]],context='VERTS'); bm.to_mesh(o.data); bm.free(); return o
def arm_u(p):
    """0 ved skulder .. 1 ved håndled (følger armen), samt afstand"""
    x=abs(p[0]); S,E,Wr=Vector(J['sh']),Vector(J['el']),Vector(J['wr']); q=Vector((x,p[1],p[2])); d=(Wr-E); u=(q-E).dot(d)/d.length_squared; return u,(q-(E+d*u)).length
def hoodie(fit=1.,sleeve=1.,hem=.735,length=1.):
    X,Y=(1,0,0),(0,1,0)
    T=[((0,-.012,hem-.03),.186*fit,.152*fit,X,Y),((0,-.012,.90),.188*fit,.152*fit,X,Y),((0,-.035,1.05),.186*fit,.148*fit,X,Y),((0,-.026,1.18),.198*fit,.156*fit,X,Y),((0,-.008,1.30),.198*fit,.148*fit,X,Y),((0,.004,1.385),.165,.118,X,Y),((0,.006,1.43),.108,.098,X,Y),((0,.004,1.475),.088,.086,X,Y)]
    parts=[tube(T)]
    for sx in (1,-1):
        S,E,Wr=mir(J['sh'],sx),mir(J['el'],sx),mir(J['wr'],sx); I=Vector((.09*sx,.012,1.345)); D=(Wr-E).normalized()
        parts.append(limb([I,S+Vector((-.01*sx,0,-.012)),S.lerp(E,.45),E,E.lerp(Wr,.5),Wr,Wr+D*.03],[.095,.092*fit,.080*sleeve,.077*sleeve,.072*sleeve,.062*sleeve,.058*sleeve]))
    def cut(p):
        if p[2]<hem: return True
        if p[2]>1.448 and abs(p[0])<.14: return True
        u,r=arm_u(p); return abs(p[0])>.3 and u>.97
    return shell(parts,'top',.0165,4,cut)
def pants(fit=1.,short=False):
    X,Y=(1,0,0),(0,1,0); T=[((0,-.018,1.03),.142,.118,X,Y),((0,-.012,.95),.158,.126,X,Y),((0,-.01,.88),.170,.132,X,Y),((0,-.012,.82),.172,.128,X,Y),((0,-.012,.775),.160,.112,X,Y)]
    parts=[tube(T)]; zb=.44 if short else .045
    for sx in (1,-1):
        pt=[(.080*sx,-.012,.86),(.086*sx,-.014,.72),(.092*sx,-.012,.55),(.098*sx,.004,.38),(.100*sx,.016,.20),(.100*sx,.012,.03)]; parts.append(limb(pt,[.092,.094*fit,.088*fit,.086*fit,.084*fit,.086*fit]))
    return shell(parts,'pants',.0165,4,lambda p:p[2]>1.0 or p[2]<zb)
def skin_to(o,body,kd,W,groups):
    """kopier rig-vægte fra nærmeste kropsvertex"""
    co=get_co(o.data); vg=[o.vertex_groups.new(name=g) for g in groups]
    for i,p in enumerate(co):
        acc={}
        for q,idx,d in kd.find_n(p,4):
            w=1/(d+1e-4)
            for g,ww in W[idx]: acc[g]=acc.get(g,0)+w*ww
        s=sum(acc.values()) or 1
        for g,w in acc.items():
            if w/s>.02: vg[g].add([i],w/s,'REPLACE')
    return co
def make_cloth(o,arm,pin,shrink,smin,smax,q=6,bend=1.2,tens=18,selfc=True,mass=.35,dist=.007,grav=1.):
    a=o.modifiers.new('arm','ARMATURE'); a.object=arm
    g=o.vertex_groups.new(name='pin'); g2=o.vertex_groups.new(name='shr')
    for i,(a_,b_) in enumerate(zip(pin,shrink)):
        if a_>0: g.add([i],float(a_),'REPLACE')
        if b_>0: g2.add([i],float(b_),'REPLACE')
    c=o.modifiers.new('cl','CLOTH'); s=c.settings; s.quality=q; s.mass=mass; s.tension_stiffness=s.compression_stiffness=tens; s.shear_stiffness=6; s.bending_stiffness=bend; s.tension_damping=s.compression_damping=s.shear_damping=8; s.bending_damping=.6; s.air_damping=1.5
    s.vertex_group_mass='pin'; s.pin_stiffness=1; s.vertex_group_shrink='shr'; s.shrink_min=smin; s.shrink_max=smax; s.effector_weights.gravity=grav
    k=c.collision_settings; k.collision_quality=3; k.distance_min=dist; k.use_self_collision=selfc; k.self_distance_min=.006; k.friction=8; k.self_friction=5; return c
def sim(pose_,top='hoodie',bottom='pants',fit=1.,sleeve=1.,F1=20,F2=44,seed=1,verbose=True,pfit=1.,hem=.735):
    sc=bpy.context.scene; O=hbm(['GEO-body_male_stylized'])
    for k,o in list(O.items()):
        if 'eye' in k: bpy.data.objects.remove(o)
        else: b=o
    b.location=(0,0,0); bpy.context.view_layer.update(); rest=get_co(b.data); polys=[tuple(p.vertices) for p in b.data.polygons]
    kd=KDTree(len(rest)); [kd.insert(p,i) for i,p in enumerate(rest)]; kd.balance()
    ro=P.rig(b); names=[g.name for g in b.vertex_groups]; W=[[(g.group,g.weight) for g in v.groups] for v in b.data.vertices]
    # hvile ved frame 1-3, positur ved F1 (blødt)
    for pb in ro.pose.bones: pb.rotation_mode='QUATERNION'; pb.keyframe_insert('rotation_quaternion',frame=2); pb.keyframe_insert('location',frame=2)
    P.pose(ro,POSES[pose_] if isinstance(pose_,str) else pose_)
    for pb in ro.pose.bones: pb.keyframe_insert('rotation_quaternion',frame=F1); pb.keyframe_insert('location',frame=F1)
    sc.frame_start=1; sc.frame_end=F2; sc.frame_set(1); garments=[]
    if bottom:
        pa=pants(pfit,short=(bottom=='shorts')); co=skin_to(pa,b,kd,W,names); z=co[:,2]; pin=np.clip((z-.90)/.06,0,1); shr=np.zeros(len(co))
        if bottom=='cuffed': shr=np.clip((.115-z)/.05,0,1)
        make_cloth(pa,ro,pin,shr,-.07,.32,q=5,bend=1.,selfc=False); garments.append(pa)
    tp=hoodie(fit,sleeve,hem); co=skin_to(tp,b,kd,W,names); z=co[:,2]; u=np.array([arm_u(p)[0] if abs(p[0])>.27 and p[2]<1.2 else 0 for p in co])
    neck=np.clip((z-1.405)/.03,0,1)*(np.abs(co[:,0])<.15); cuff=np.clip((u-.90)/.05,0,1); hemw=np.clip((hem+.045-z)/.03,0,1)*(np.abs(co[:,0])<.25)
    pin=np.maximum(neck,cuff*.9)
    if top=='tee': pin=neck; shr=np.zeros(len(co))
    else: shr=np.maximum(hemw,cuff); arm_=(np.abs(co[:,0])>.215); shr=np.where(arm_,shr,np.maximum(shr,.22))
    make_cloth(tp,ro,pin,shr,-.05 if top!='tee' else -.012,.17 if top!='tee' else 0,q=4,bend=5. if top!='tee' else 2.,tens=15,mass=.4,selfc=False); garments.append(tp)

    cm=b.modifiers.new('col','COLLISION'); b.collision.thickness_outer=.006; b.collision.thickness_inner=.05; b.collision.cloth_friction=6; b.collision.damping=.8
    t0=time.time()
    for f in range(1,F2+1): sc.frame_set(f)
    if verbose: print('SIM',round(time.time()-t0,1),'s',[len(g.data.vertices) for g in garments],flush=True)
    b.modifiers.remove(b.modifiers['col']); body=apply_all(b); res=dict(rest=rest,polys=polys,co=get_co(body),rig=ro,body=b); out=[]
    for g in garments:
        if g.name.startswith('top'): q=g.modifiers.new('sm','CORRECTIVE_SMOOTH'); q.iterations=7; q.factor=.5; q.use_only_smooth=True
        me=apply_all(g); n=link(bpy.data.objects.new(g.name+'_s',me)); out.append(n)
    for g in garments: bpy.data.objects.remove(g)
    if len(out)==2:   # trøjen altid uden på bukserne
        pa_,tp_=out; w=tp_.modifiers.new('sw','SHRINKWRAP'); w.target=pa_; w.wrap_method='NEAREST_SURFACEPOINT'; w.wrap_mode='OUTSIDE'; w.offset=.020; vg=tp_.vertex_groups.new(name='low'); c_=get_co(tp_.data); vg.add([int(i) for i in np.where((c_[:,2]<1.04)&(np.abs(c_[:,0])<.27))[0]],1.,'REPLACE'); w.vertex_group='low'; q=tp_.modifiers.new('sm','SMOOTH'); q.iterations=3; q.factor=.5; q.vertex_group='low'; me=apply_all(tp_); tp_.modifiers.clear(); tp_.data=me
    bpy.data.objects.remove(b); res['garm']=out; return res
def finish(o,mat,thick=.011,sub=1):
    o.data.materials.clear(); o.data.materials.append(mat); o.vertex_groups.clear(); s=o.modifiers.new('so','SOLIDIFY'); s.thickness=thick; s.offset=0; s.use_even_offset=False
    u=o.modifiers.new('su','SUBSURF'); u.levels=u.render_levels=sub; me=apply_all(o); o.modifiers.clear(); o.data=me; me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=bool)); return o
