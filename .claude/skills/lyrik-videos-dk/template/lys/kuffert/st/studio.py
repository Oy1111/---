"""Fotostudiet: hver ting bygges i Blender og fotograferes lige oppefra i 6 lys: lampen lige over, oest, nord, vest, syd (45 grader) og koldt himmellys.
Hvidt lys hele vejen; farven laegges paa bagefter. Gemmer ud/<navn>.npz: K (6,h,w,3) forudganget med alfa, A alfa, Z hoejde i cm, ppc pixel pr. cm.
Koer: python3 studio.py krus ske noegle    (se BYG nederst)"""
import bpy, sys, os, math, numpy as np, time
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2
HER=os.path.dirname(os.path.abspath(__file__)); ROD=os.environ.get('ROD',os.path.join(HER,'..','w')); PH=os.path.join(ROD,'ph','m'); UD=os.path.join(ROD,'ud'); TMP=os.environ.get('STTMP',os.path.join(ROD,'tmp%d'%os.getpid())); os.makedirs(TMP,exist_ok=True); os.makedirs(UD,exist_ok=True)
SP=int(os.environ.get('SP','14')); TRAAD=int(os.environ.get('TRAAD','2')); LILLE=float(os.environ.get('LILLE','1'))
sc=None
def nulstil():
    global sc
    bpy.ops.wm.read_homefile(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=10; c.transmission_bounces=10; c.transparent_max_bounces=16; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    r.film_transparent=True; c.film_transparent_glass=True; c.film_transparent_roughness=.1; r.threads_mode='FIXED'; r.threads=TRAAD; r.use_persistent_data=True; sc.view_settings.view_transform='Raw' if 'Raw' in [q.identifier for q in type(sc.view_settings).bl_rna.properties['view_transform'].enum_items] else 'Standard'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
# ---------- materialer
def node(m,t,**k):
    n=m.node_tree.nodes.new(t); [setattr(n,a,b) for a,b in k.items()]; return n
def mat(farve=(.8,.8,.8),ru=.5,metal=0.,trans=0.,ior=1.45,coat=0.,sss=0.,emi=None,bump=None,alfa=1.,spec=.5,sheen=0.):
    m=bpy.data.materials.new('m'); m.use_nodes=True; B=m.node_tree.nodes['Principled BSDF']; I=B.inputs; I['Base Color'].default_value=(*farve[:3],1); I['Roughness'].default_value=ru; I['Metallic'].default_value=metal; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.06; I['Alpha'].default_value=alfa; I['Specular IOR Level'].default_value=spec; I['Sheen Weight'].default_value=sheen
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(1,.5,.3); I['Subsurface Scale'].default_value=.3
    if emi: I['Emission Color'].default_value=(*emi[:3],1); I['Emission Strength'].default_value=emi[3]
    if bump:
        skala,styrke=bump[:2]; n=node(m,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=skala; n.inputs['Detail'].default_value=5; b=node(m,'ShaderNodeBump'); b.inputs['Strength'].default_value=styrke; b.inputs['Distance'].default_value=bump[2] if len(bump)>2 else .1; m.node_tree.links.new(n.outputs[0],b.inputs['Height']); m.node_tree.links.new(b.outputs[0],I['Normal'])
    return m
def glas(farve=(1,1,1),ru=0.,ior=1.46):
    """glas, der lader lampen skinne igennem (skyggestraaler gaar lige igennem, tonet)"""
    m=bpy.data.materials.new('g'); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); o=node(m,'ShaderNodeOutputMaterial'); g=node(m,'ShaderNodeBsdfGlass'); g.inputs['Color'].default_value=(*farve,1); g.inputs['Roughness'].default_value=ru; g.inputs['IOR'].default_value=ior; t=node(m,'ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*[q**.5 for q in farve],1); x=node(m,'ShaderNodeMixShader'); l=node(m,'ShaderNodeLightPath'); T.links.new(l.outputs['Is Shadow Ray'],x.inputs[0]); T.links.new(g.outputs[0],x.inputs[1]); T.links.new(t.outputs[0],x.inputs[2]); T.links.new(x.outputs[0],o.inputs[0]); return m
def billede(arr,navn='b',data=False):
    """numpy (h,w,3|4) i 0-1 (sRGB, medmindre data) -> blender-billede"""
    a=np.asarray(arr,np.float32); a=a if a.ndim==3 else np.dstack([a]*3); a=np.dstack([a[...,:3],a[...,3] if a.shape[2]>3 else np.ones(a.shape[:2],np.float32)]); h,w=a.shape[:2]; im=bpy.data.images.new(navn,w,h,alpha=True,float_buffer=data); im.colorspace_settings.name='Non-Color' if data else 'sRGB'; im.pixels.foreach_set(a[::-1].ravel()); im.update(); im.pack() if 0 else None; return im
def bmat(arr,ru=.5,metal=0.,alfa=True,rumap=None,metalmap=None,coat=0.,bump=None,sss=0.,trans=0.):
    m=mat(ru=ru,metal=metal,coat=coat,sss=sss,trans=trans); T=m.node_tree; B=T.nodes['Principled BSDF']; t=node(m,'ShaderNodeTexImage'); t.image=billede(arr); t.extension='EXTEND'; t.interpolation='Cubic'; T.links.new(t.outputs[0],B.inputs['Base Color'])
    if alfa and np.asarray(arr).ndim==3 and np.asarray(arr).shape[2]>3: T.links.new(t.outputs[1],B.inputs['Alpha'])
    for q,s in ((rumap,'Roughness'),(metalmap,'Metallic')):
        if q is not None: n=node(m,'ShaderNodeTexImage'); n.image=billede(q,'d',True); n.extension='EXTEND'; T.links.new(n.outputs[0],B.inputs[s])
    if bump is not None: n=node(m,'ShaderNodeTexImage'); n.image=billede(bump[0],'d',True); n.extension='EXTEND'; b=node(m,'ShaderNodeBump'); b.inputs['Strength'].default_value=bump[1]; b.inputs['Distance'].default_value=bump[2]; T.links.new(n.outputs[0],b.inputs['Height']); T.links.new(b.outputs[0],B.inputs['Normal'])
    return m
# ---------- former
def ob(me,m,glat=True,navn='o'):
    o=bpy.data.objects.new(navn,me); sc.collection.objects.link(o)
    if m: me.materials.append(m)
    if glat: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def dreje(P,m,n=128,glat=True,lukket=False):
    """drejet form: P = [(radius, hoejde), ...]"""
    V=[];F=[];k=len(P)
    for r,z in P: V+=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    for j in range(k if lukket else k-1):
        a=j*n; b=((j+1)%k)*n; F+=[(a+i,a+(i+1)%n,b+(i+1)%n,b+i) for i in range(n)]
    me=bpy.data.meshes.new('d'); me.from_pydata(V,[],F); me.validate(); me.update(); return ob(me,m,glat)
def kasse(x,y,z,m,r=.1,n=4):
    import bmesh; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); [setattr(v,'co',(v.co.x*x,v.co.y*y,v.co.z*z)) for v in bm.verts]; me=bpy.data.meshes.new('k'); bm.to_mesh(me); bm.free(); o=ob(me,m); b=o.modifiers.new('b','BEVEL'); b.width=r; b.segments=n; b.limit_method='NONE'; return o
def kugle(r,m,x=0,y=0,z=0,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=(x,y,z)); o=bpy.context.object; o.scale=s; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
def roer(P,r,m,lukket=False,n=8,radier=None):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=n; cu.resolution_u=12; cu.use_fill_caps=True; s=cu.splines.new('NURBS' if len(P)>3 else 'POLY'); s.points.add(len(P)-1)
    for i,p in enumerate(P): s.points[i].co=(*p,1); s.points[i].radius=radier[i] if radier else 1
    s.use_endpoint_u=True; s.order_u=min(4,len(P)); s.use_cyclic_u=lukket; o=bpy.data.objects.new('c',cu); sc.collection.objects.link(o); cu.materials.append(m); return o
def plade(w,h,m,z=0,x=0,y=0,rot=(0,0,0)):
    me=bpy.data.meshes.new('p'); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',q) for i,q in enumerate([(0,0),(1,0),(1,1),(0,1)])]; o=ob(me,m,False); o.location=(x,y,z); o.rotation_euler=rot; return o
def hoejde(Z,w,m,maske=None,taet=1,x=0,y=0,z=0,rot=(0,0,0)):
    """hoejdekort (h,w) i cm -> flade med uv. maske: kun dér, hvor den er over .5"""
    H,W=Z.shape; Z=Z[::taet,::taet]; h,b=Z.shape; X=(np.linspace(-.5,.5,b))*w; Y=(np.linspace(.5,-.5,h))*w*H/W; V=np.stack([np.repeat(X[None],h,0),np.repeat(Y[:,None],b,1),Z],2).reshape(-1,3); i=np.arange(h*b).reshape(h,b); F=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],2).reshape(-1,4)
    if maske is not None: mk=maske[::taet,::taet]; ok=(np.minimum.reduce([mk[1:,:-1],mk[1:,1:],mk[:-1,1:],mk[:-1,:-1]])>.02).ravel(); F=F[ok]
    me=bpy.data.meshes.new('h'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32)); me.update(calc_edges=True)
    U=np.stack([np.repeat(np.linspace(0,1,b)[None],h,0),np.repeat(np.linspace(1,0,h)[:,None],b,1)],2).reshape(-1,2)[F.ravel()]; u=me.uv_layers.new(); u.data.foreach_set('uv',U.astype(np.float32).ravel()); me.validate(); o=ob(me,m); o.location=(x,y,z); o.rotation_euler=rot; return o
def hent(navn,cm=None,rot=(0,0,0),fil=None):
    """scannet model fra Poly Haven, stoerste maal sat til cm, bunden paa bordet"""
    import glob; from mathutils import Vector
    foer=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=glob.glob(os.path.join(PH,navn,'*.gltf'))[0]); ny=[o for o in bpy.data.objects if o not in foer]; e=bpy.data.objects.new('e',None); sc.collection.objects.link(e)
    for o in ny:
        if o.parent is None: o.parent=e
    e.rotation_euler=[math.radians(a) for a in rot]; bpy.context.view_layer.update(); M=[o for o in ny if o.type=='MESH' and (fil is None or fil in o.name)]
    for o in ny:
        if o.type=='MESH' and o not in M: o.hide_render=True
    P=np.array([o.matrix_world@Vector(c) for o in M for c in o.bound_box]); lo,hi=P.min(0),P.max(0); k=(cm/ (hi-lo)[:2].max()) if cm else 100.; e.scale=(k,k,k); bpy.context.view_layer.update(); P=np.array([o.matrix_world@Vector(c) for o in M for c in o.bound_box]); lo,hi=P.min(0),P.max(0); e.location=(-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]); bpy.context.view_layer.update(); print('  ',navn,[o.name for o in ny if o.type=='MESH'],'maal',(hi-lo).round(1)); return e
# ---------- fotografering
def verden(styrke,himmel=False):
    T=sc.world.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputWorld'); b=T.nodes.new('ShaderNodeBackground'); T.links.new(b.outputs[0],o.inputs[0]); b.inputs[1].default_value=styrke; f=os.path.join(HER,'hdri.npy')
    if os.path.exists(f): a=np.load(f); im=bpy.data.images.get('hdri') or billede(a,'hdri',True); im.name='hdri'; t=T.nodes.new('ShaderNodeTexEnvironment'); t.image=im; T.links.new(t.outputs[0],b.inputs[0])
    else: b.inputs[0].default_value=(1,1,1,1)
def foto(navn,w,h,ppc,ekstra=None,cx=0.,cy=0.,lys=range(6),bord=True):
    t0=time.time(); r=sc.render; ppc_=ppc*LILLE; r.resolution_x=int(round(w*ppc_/2))*2; r.resolution_y=int(round(h*ppc_/2))*2; r.resolution_percentage=100; ca=bpy.data.cameras.new('k'); ca.type='ORTHO'; ca.ortho_scale=max(w,h); ca.clip_end=500; co=bpy.data.objects.new('k',ca); sc.collection.objects.link(co); co.location=(cx,cy,200); sc.camera=co
    bd=plade(200,200,mat((.10,.065,.045),.5),z=-.02 if bord else -80); bd.visible_camera=False                                       # bordet kaster lys tilbage, men er ikke med paa billedet
    ld=bpy.data.lights.new('s','SUN'); ld.angle=math.radians(7); lo=bpy.data.objects.new('s',ld); sc.collection.objects.link(lo); r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'; r.image_settings.color_mode='RGBA'; r.image_settings.exr_codec='ZIP'; K=[]
    def tag():
        f=os.path.join(TMP,'x.exr'); r.filepath=f; bpy.ops.render.render(write_still=True); q=bpy.data.images.load(f); q.colorspace_settings.name='Non-Color'; bw,bh=q.size; a=np.empty(bw*bh*4,np.float32); q.pixels.foreach_get(a); bpy.data.images.remove(q); return a.reshape(bh,bw,4)[::-1].copy()
    L=[(0,0),(1,0),(0,1),(-1,0),(0,-1),None]; A=None
    for nr_,q in enumerate(L):
        if nr_ not in lys: K.append(np.zeros((r.resolution_y,r.resolution_x,3),np.float32)); continue
        if q is None: ld.energy=0.; verden(1.)
        else: ld.energy=math.pi; from mathutils import Vector; d=Vector((-q[0],-q[1],-1)); lo.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); verden(.16)
        im=tag(); K.append(im[...,:3]); A=im[...,3] if q==(0,0) else A
    # hoejden
    Zm=bpy.data.materials.new('z'); Zm.use_nodes=True; T=Zm.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); g=T.nodes.new('ShaderNodeNewGeometry'); s=T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(g.outputs['Position'],s.inputs[0]); T.links.new(s.outputs[2],e.inputs[0]); T.links.new(e.outputs[0],o.inputs[0])
    vl=bpy.context.view_layer; vl.material_override=Zm; sc.cycles.samples=4; sc.cycles.use_denoising=False; z=tag(); sc.cycles.samples=SP; sc.cycles.use_denoising=True; vl.material_override=None; Z=np.where(z[...,3]>.05,z[...,0]/np.maximum(z[...,3],.05),0)*(A>.02)
    N=float(os.environ.get('NORM','1')); K=np.stack(K)*N; np.savez_compressed(os.path.join(UD,navn+'.npz'),K=np.clip(K,0,60000).astype(np.float16),A=A.astype(np.float16),Z=Z.astype(np.float16),ppc=np.float32(ppc_),**(ekstra or {})); print('%s %dx%d %.0f s, hoejde %.1f cm'%(navn,r.resolution_x,r.resolution_y,time.time()-t0,float(Z.max())),flush=True)
BYG={}
def ting(f): BYG[f.__name__]=f; return f
import importlib
if __name__=='__main__':
    sys.modules['studio']=sys.modules['__main__']; sys.path.insert(0,HER)
    for m in ('ting1','ting2','ting3','ting_o'):
        if os.path.exists(os.path.join(HER,m+'.py')): importlib.import_module(m)
    for n in (sys.argv[1:] or BYG): nulstil(); BYG[n]()
