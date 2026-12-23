"""Gips & Guld: fælles Blender-værktøjskasse (bpy 5.x, Cycles CPU)."""
import bpy, bmesh, math, random, os, sys, time
import numpy as np
from mathutils import Vector, Matrix, Euler, noise as mnoise
HERE=os.path.dirname(os.path.abspath(__file__))
HBM=os.path.join(HERE,'../dl/hbm/human-base-meshes-bundle-v1.4.1/human_base_meshes_bundle.blend')
R=math.radians

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene; sc.render.fps=24
    return sc

# ---------- materialer ----------
def _new(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    return m,nt,nt.nodes['Principled BSDF']
def _bump(nt,b,scales,strength,dist=.02,coord='Object'):
    """flere oktaver støj -> bump"""
    tc=nt.nodes.new('ShaderNodeTexCoord'); last=None
    for i,(s,a,rough) in enumerate(scales):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=4; n.inputs['Roughness'].default_value=rough
        nt.links.new(tc.outputs[coord],n.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=strength*a; bp.inputs['Distance'].default_value=dist
        nt.links.new(n.outputs[0],bp.inputs['Height'])
        if last: nt.links.new(last.outputs[0],bp.inputs['Normal'])
        last=bp
    nt.links.new(last.outputs[0],b.inputs['Normal']); return tc
def plaster(name='plaster',col=.72,var=.10,scale=1.,bump=.35,rough=.85,dirt=.35):
    """hvid gips: svag toneforskel, porer, snavs i bunden/kroge (pointiness findes kun i cycles)"""
    m,nt,b=_new(name); tc=_bump(nt,b,[(3*scale,.5,.6),(18*scale,.35,.65),(70*scale,.18,.7)],bump,.03/scale)
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.9*scale; n.inputs['Detail'].default_value=6; nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.72
    c0=col*(1-var*1.6); c1=col*(1+var*.35)
    r.color_ramp.elements[0].color=(c0,c0*.99,c0*.97,1); r.color_ramp.elements[1].color=(c1,c1*.995,c1*.98,1)
    nt.links.new(n.outputs[0],r.inputs[0]); out=r.outputs[0]
    if dirt:
        ao=nt.nodes.new('ShaderNodeNewGeometry'); rr=nt.nodes.new('ShaderNodeValToRGB'); rr.color_ramp.elements[0].position=.44; rr.color_ramp.elements[1].position=.52
        rr.color_ramp.elements[0].color=(1-dirt,)*3+(1,); rr.color_ramp.elements[1].color=(1,1,1,1); nt.links.new(ao.outputs['Pointiness'],rr.inputs[0])
        mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1
        nt.links.new(out,mx.inputs[6]); nt.links.new(rr.outputs[0],mx.inputs[7]); out=mx.outputs[2]
    nt.links.new(out,b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.25
    return m
def clay(name='clay',col=.05,rough=.42,bump=.3,scale=1.,coat=.0,tint=(1,.96,.92)):
    """mørkt ler: blødt højlys, fingeraftryks-agtige buler"""
    m,nt,b=_new(name); tc=_bump(nt,b,[(9*scale,.45,.55),(38*scale,.4,.6),(140*scale,.22,.6)],bump,.012/scale)
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5*scale; n.inputs['Detail'].default_value=5; nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.7
    r.color_ramp.elements[0].color=(col*.72*tint[0],col*.72*tint[1],col*.72*tint[2],1); r.color_ramp.elements[1].color=(col*1.35*tint[0],col*1.35*tint[1],col*1.35*tint[2],1)
    nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    rr=nt.nodes.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value=rough-.1; rr.inputs['To Max'].default_value=rough+.14; nt.links.new(n.outputs[0],rr.inputs[0]); nt.links.new(rr.outputs[0],b.inputs['Roughness'])
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12
    return m
def gold(name='gold',rough=.24,col=(.86,.55,.17),bump=.12,scale=1.,emit=0.):
    m,nt,b=_new(name); _bump(nt,b,[(14*scale,.6,.55),(60*scale,.35,.6)],bump,.01/scale)
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=rough
    if emit: b.inputs['Emission Color'].default_value=(1,.62,.2,1); b.inputs['Emission Strength'].default_value=emit
    return m
def flat(name,col,rough=.6,emit=None,es=0.,metal=0.):
    m,nt,b=_new(name); c=col if isinstance(col,tuple) else (col,col,col)
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit is not None: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    return m

# ---------- mesh-hjælpere ----------
def link(o,col=None): (col or bpy.context.scene.collection).objects.link(o); return o
def mesh(name,V,F,mat=None,smooth=False,mats=None,mi=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F]); me.update()
    if mat: me.materials.append(mat)
    if mats:
        for x in mats: me.materials.append(x)
    if mi is not None: me.polygons.foreach_set('material_index',np.array(mi,dtype=np.int32))
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=bool))
    return link(bpy.data.objects.new(name,me))
class MB:
    """samler mange kasser/quads i ét mesh med materiale-indeks"""
    def __init__(s): s.V=[];s.F=[];s.M=[]
    def quad(s,a,b,c,d,m=0): i=len(s.V); s.V+=[a,b,c,d]; s.F.append((i,i+1,i+2,i+3)); s.M.append(m)
    def box(s,x0,y0,z0,x1,y1,z1,m=0,skip=''):
        i=len(s.V); s.V+=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
        fs={'d':(3,2,1,0),'u':(4,5,6,7),'f':(0,1,5,4),'b':(2,3,7,6),'l':(3,0,4,7),'r':(1,2,6,5)}
        for k,f in fs.items():
            if k not in skip: s.F.append(tuple(i+j for j in f)); s.M.append(m)
    def cyl(s,x,y,z0,z1,r,n=10,m=0,r1=None):
        r1=r if r1 is None else r1; i=len(s.V)
        for k in range(n): a=2*math.pi*k/n; s.V+=[(x+r*math.cos(a),y+r*math.sin(a),z0),(x+r1*math.cos(a),y+r1*math.sin(a),z1)]
        for k in range(n): j=(k+1)%n; s.F.append((i+2*k,i+2*j,i+2*j+1,i+2*k+1)); s.M.append(m)
        s.F.append(tuple(i+2*k+1 for k in range(n))); s.M.append(m)
    def obj(s,name,mats,smooth=False,bevel=0,seg=1):
        o=mesh(name,s.V,s.F,mats=mats,mi=s.M,smooth=smooth)
        if bevel:
            b=o.modifiers.new('bev','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=R(40)
        return o
def curve(name,pts,r,mat,cyclic=False,radii=None,res=3,poly=False,fill=True):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=fill; cu.resolution_u=6
    if poly:
        sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
        for i,p in enumerate(pts): sp.points[i].co=(*p,1); sp.points[i].radius=radii[i] if radii is not None else 1
    else:
        sp=cu.splines.new('NURBS'); sp.points.add(len(pts)-1)
        for i,p in enumerate(pts): sp.points[i].co=(*p,1); sp.points[i].radius=radii[i] if radii is not None else 1
        sp.order_u=4; sp.use_endpoint_u=not cyclic
    sp.use_cyclic_u=cyclic; cu.materials.append(mat); return link(bpy.data.objects.new(name,cu))
def uvs(name,r,mat,loc=(0,0,0),seg=24,rings=14,scale=(1,1,1)):
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=rings,radius=r); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=bool)); me.materials.append(mat); o=link(bpy.data.objects.new(name,me)); o.location=loc; o.scale=scale; return o
def torus(name,R0,r,mat,loc=(0,0,0),rot=(0,0,0),n=24,k=10,sx=1.):
    V=[];F=[]
    for i in range(n):
        a=2*math.pi*i/n
        for j in range(k):
            b=2*math.pi*j/k; V.append(((R0+r*math.cos(b))*math.cos(a)*sx,(R0+r*math.cos(b))*math.sin(a),r*math.sin(b)))
    for i in range(n):
        for j in range(k): F.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    o=mesh(name,V,F,mat,True); o.location=loc; o.rotation_euler=rot; return o
def apply_all(o):
    """evaluer modifiers -> nyt rent mesh i verdenskoordinater"""
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg); me.transform(o.matrix_world); return me
def join_mesh(objs,name,mat):
    V=[];F=[];n=0
    for o in objs:
        me=apply_all(o); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); V.append(co.reshape(-1,3)); F+=[tuple(n+i for i in p.vertices) for p in me.polygons]; n+=len(me.vertices)
    return mesh(name,np.concatenate(V),F,mat,True)
def remesh(o,vox,smooth=6,fac=.5,apply=True):
    m=o.modifiers.new('rm','REMESH'); m.mode='VOXEL'; m.voxel_size=vox; m.use_smooth_shade=True
    if smooth: s=o.modifiers.new('sm','SMOOTH'); s.iterations=smooth; s.factor=fac
    if apply:
        me=apply_all(o); old=o.data; o.modifiers.clear(); o.data=me; o.matrix_world=Matrix(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=bool))
    return o
def get_co(me): a=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',a); return a.reshape(-1,3)
def set_co(me,a): me.vertices.foreach_set('co',np.asarray(a,dtype=np.float64).reshape(-1)); me.update()
def empty(name,loc=(0,0,0),parent=None):
    o=link(bpy.data.objects.new(name,None)); o.location=loc; o.parent=parent; return o
def parent(o,p): o.parent=p; o.matrix_parent_inverse=p.matrix_world.inverted(); return o

# ---------- keyframes ----------
def key(o,path,t,v,interp='BEZIER',ease=None,idx=-1,fps=24):
    f=1+t*fps
    if idx>=0: cur=list(getattr(o,path)); cur[idx]=v; setattr(o,path,cur)
    else: setattr(o,path,v)
    o.keyframe_insert(path,frame=f,index=idx)
    return f
def fcurves(idb):
    ad=idb.animation_data
    if not ad or not ad.action: return []
    a=ad.action
    try: return list(a.fcurves)
    except AttributeError: pass
    out=[]
    for l in a.layers:
        for s in l.strips:
            for cb in s.channelbags: out+=list(cb.fcurves)
    return out
def interp(idb,mode='LINEAR',path=None):
    for fc in fcurves(idb):
        if path and path not in fc.data_path: continue
        for k in fc.keyframe_points: k.interpolation=mode

# ---------- render ----------
def setup_render(sc,w=720,h=1280,spp=8,bounces=4,look=None,exposure=0.):
    sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=spp; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
    cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='FAST'
    try: cy.denoising_quality='BALANCED'
    except Exception: pass
    cy.max_bounces=bounces; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=32; cy.caustics_reflective=False; cy.caustics_refractive=False
    cy.sample_clamp_indirect=4.; cy.sample_clamp_direct=0.; cy.blur_glossy=.6; cy.use_light_tree=True
    sc.render.use_persistent_data=True; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.resolution_percentage=100
    sc.view_settings.view_transform='AgX'; sc.view_settings.look=look or 'AgX - Medium High Contrast'; sc.view_settings.exposure=exposure
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95
    sc.render.film_transparent=False
def world(sc,col=(.8,.8,.8),s=.5):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(*col,1); bg.inputs[1].default_value=s; return bg
def area(name,loc,target,power,size,col=(1,1,1),size_y=None,spread=None):
    L=bpy.data.lights.new(name,'AREA'); L.energy=power; L.size=size; L.color=col
    if size_y: L.shape='RECTANGLE'; L.size_y=size_y
    if spread: L.spread=spread
    o=link(bpy.data.objects.new(name,L)); o.location=loc; aim(o,target); return o
def spot(name,loc,target,power,angle=40,blend=.5,r=.1,col=(1,1,1)):
    L=bpy.data.lights.new(name,'SPOT'); L.energy=power; L.spot_size=R(angle); L.spot_blend=blend; L.shadow_soft_size=r; L.color=col
    o=link(bpy.data.objects.new(name,L)); o.location=loc; aim(o,target); return o
def point(name,loc,power,r=.1,col=(1,.72,.4)):
    L=bpy.data.lights.new(name,'POINT'); L.energy=power; L.shadow_soft_size=r; L.color=col; o=link(bpy.data.objects.new(name,L)); o.location=loc; return o
def aim(o,target,roll=0.):
    d=Vector(target)-Vector(o.location); q=d.to_track_quat('-Z','Y'); o.rotation_euler=(q@Euler((0,0,roll)).to_quaternion()).to_euler()
def camera(sc,loc,target,lens=50,fstop=None,focus=None,roll=0.):
    c=bpy.data.cameras.new('cam'); o=link(bpy.data.objects.new('cam',c)); o.location=loc; c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.clip_start=.005; c.clip_end=500
    aim(o,target,roll); sc.camera=o
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=focus or (Vector(target)-Vector(loc)).length
    return o
def shot(sc,path,frame=None):
    if frame is not None: sc.frame_set(int(frame),subframe=frame-int(frame))
    sc.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',os.path.basename(path),round(time.time()-t,1),'s',flush=True)

# ---------- hent CC0-basismesh ----------
def hbm(prefixes):
    with bpy.data.libraries.load(HBM) as (a,b): b.objects=[o for o in a.objects if any(o.startswith(p) for p in prefixes)]
    for o in b.objects:
        link(o)
        for m in list(o.modifiers):
            if m.type!='MULTIRES': o.modifiers.remove(m)
        o.animation_data_clear(); o.data.materials.clear()
    bpy.context.view_layer.update(); return {o.name:o for o in b.objects}
