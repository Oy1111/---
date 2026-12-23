"""faelles til ting set lige oppefra (Blender/Cycles): sol fra oeverst til venstre, skyggen falder ned mod hoejre og gemmes med i alfa"""
import bpy,math,os,random,numpy as np
from mathutils import Vector as V,Matrix as M,Euler,Quaternion as Q
HER=os.path.dirname(os.path.abspath(__file__));UD=os.path.join(HER,'../../ting/');PH=os.path.join(HER,'../../hent/ph/');HD=os.path.join(HER,'../../hent/hdri/autumn_park_1k.hdr')
D=bpy.data;C=bpy.context
def ny(sp=48,sol=3.6,elev=40.,verden=.75,fang=True,ang=1.2):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=sp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=8;c.transparent_max_bounces=12;c.caustics_reflective=False;c.caustics_refractive=False
    s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.image_settings.color_depth='8';s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('TR',4))
    w=D.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;e=n.new('ShaderNodeTexEnvironment');e.image=D.images.load(HD);b=n['Background'];b.inputs[1].default_value=verden;mi=n.new('ShaderNodeVectorMath');mi.operation='MINIMUM';mi.inputs[1].default_value=(2.2,2.2,2.2);l.new(e.outputs[0],mi.inputs[0]);hs=n.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=.22;l.new(mi.outputs[0],hs.inputs['Color']);l.new(hs.outputs[0],b.inputs[0])
    if sol>0:
        q=D.lights.new('sol','SUN');q.energy=sol;q.angle=math.radians(ang);q.color=(1,.90,.76);o=D.objects.new('sol',q);s.collection.objects.link(o);d=V((.7071*math.cos(math.radians(elev)),-.7071*math.cos(math.radians(elev)),-math.sin(math.radians(elev))));o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    if fang:
        bpy.ops.mesh.primitive_plane_add(size=40);p=bpy.context.object;p.is_shadow_catcher=True;p.name='fanger'
    return s
def kam(b,h,x=0,y=0,px=700,pers=0.,z=4.):
    """b x h = udsnit i meter; pers>0: perspektiv med kamera i den hoejde"""
    s=bpy.context.scene;c=D.cameras.new('k');o=D.objects.new('k',c);s.collection.objects.link(o);o.location=(x,y,pers or z);c.type='PERSP' if pers else 'ORTHO';c.clip_end=100
    if pers: c.sensor_fit='HORIZONTAL' if b>=h else 'VERTICAL';c.angle=2*math.atan(max(b,h)/2/pers)
    else: c.ortho_scale=max(b,h)
    s.camera=o;k=px/max(b,h);s.render.resolution_x=int(round(b*k));s.render.resolution_y=int(round(h*k));s.render.resolution_percentage=100
def gem(navn):
    s=bpy.context.scene;s.render.filepath=UD+navn+'.png';bpy.ops.render.render(write_still=True);print('gemt',navn,flush=True)
def mat(navn,col=(.5,.5,.5),ru=.5,me=0.,tr=0.,ior=1.45,bump=0.,bs=80.,sp=.5,emi=0.,coat=0.,al=1.,sss=0.,var=0.,vs=6.,sheen=0.):
    m=D.materials.new(navn);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];i=b.inputs
    i['Base Color'].default_value=(*col,1);i['Roughness'].default_value=ru;i['Metallic'].default_value=me;i['Transmission Weight'].default_value=tr;i['IOR'].default_value=ior;i['Specular IOR Level'].default_value=sp;i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.04;i['Alpha'].default_value=al
    if emi: i['Emission Color'].default_value=(*col,1);i['Emission Strength'].default_value=emi
    if sss: i['Subsurface Weight'].default_value=sss;i['Subsurface Radius'].default_value=(.02,.015,.01)
    if sheen: i['Sheen Weight'].default_value=sheen
    t=n.new('ShaderNodeTexCoord')
    if bump:
        q=n.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=bs;q.inputs['Detail'].default_value=6;l.new(t.outputs['Object'],q.inputs['Vector']);u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.004;l.new(q.outputs[0],u.inputs['Height']);l.new(u.outputs[0],i['Normal'])
    if var:
        q=n.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=vs;q.inputs['Detail'].default_value=8;l.new(t.outputs['Object'],q.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.70;a=[max(0,c*(1-var)) for c in col];r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*[min(1,c*(1+var*.5)) for c in col],1);l.new(q.outputs[0],r.inputs[0]);l.new(r.outputs[0],i['Base Color'])
    return m
def saet(o,m,glat=True):
    o.data.materials.clear();o.data.materials.append(m)
    if glat and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
    return o
def cyl(r,h,x=0,y=0,z=0,m=None,v=64,r2=None,bev=0.,rot=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z+h/2));o=bpy.context.object
    if rot: o.rotation_euler=rot
    if m: saet(o,m,False)
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE'
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o
def kasse(a,b,c,x=0,y=0,z=0,m=None,bev=.01,rot=None,seg=5):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z+c/2));o=bpy.context.object;o.scale=(a,b,c);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if rot: o.rotation_euler=rot
    q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=seg
    if m: saet(o,m,True)
    return o
def roer(P,r,m,res=24,cyk=False):
    """roer langs punkter; r: tal eller liste"""
    c=D.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=1.;c.bevel_resolution=8;c.resolution_u=res;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=True;s.use_cyclic_u=cyk;s.order_u=4
    for i,p in enumerate(P): s.points[i].co=(*p,1);s.points[i].radius=r[i] if hasattr(r,'__len__') else r
    o=D.objects.new('r',c);bpy.context.scene.collection.objects.link(o);o.data.materials.append(m);return o
def tekst(s,st,x,y,z,m,font=None,dyb=.001,rot=0.,mid=True,bev=0.):
    c=D.curves.new('t','FONT');c.body=s;c.size=st;c.extrude=dyb;c.bevel_depth=bev;c.align_x='CENTER' if mid else 'LEFT';c.align_y='CENTER'
    if font: c.font=D.fonts.load(font,check_existing=True)
    o=D.objects.new('t',c);bpy.context.scene.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(0,0,rot);o.data.materials.append(m);return o
def felt(X,Y,Z,m,maske=None,navn='f'):
    """hoejdefelt: X,Y,Z = (ny,nx)-arrays; maske: hvilke punkter findes"""
    h,w=X.shape;me=D.meshes.new(navn);v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(h*w).reshape(h,w);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    if maske is not None: k=maske.reshape(-1);f=f[k[f].all(1)]
    me.from_pydata(v.tolist(),[],f.tolist());me.update();o=D.objects.new(navn,me);bpy.context.scene.collection.objects.link(o);saet(o,m);return o
def ph(navn):
    """henter en scannet ting fra Poly Haven og giver objekterne (nye) tilbage"""
    b=set(D.objects);bpy.ops.import_scene.gltf(filepath=PH+navn+'/m.gltf');return [o for o in D.objects if o not in b]
def boks(L):
    bpy.context.view_layer.update();P=[o.matrix_world@V(c) for o in L if o.type=='MESH' for c in o.bound_box];a=np.array([[*p] for p in P]);return a.min(0),a.max(0)
