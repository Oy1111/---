"""badeanden som udklip: python3 duck.py UDMAPPE hero|and pitch yaw0 yaw1 trin [stoerrelse] [spp]
lag: G = LED inde i anden, D = bloedt himmellys, K = lys fra venstre side. Alle med alfa."""
import bpy,sys,math,os,numpy as np
from mathutils import Vector
UD,HV,PI,Y0,Y1,DY=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]);RS=int(sys.argv[7]) if len(sys.argv)>7 else 640;SPP=int(sys.argv[8]) if len(sys.argv)>8 else 48
os.makedirs(UD,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ph/duck/duck.gltf'))
M=[o for o in S.objects if o.type=='MESH'];d=M[0];bpy.context.view_layer.update()
co=np.array([list(d.matrix_world@v.co) for v in d.data.vertices]);lo,hi=co.min(0),co.max(0)
if '--info' in sys.argv: print('maal',lo,hi,len(co),[m.name for m in d.data.materials])
# saml under en tom i midten, 1 enhed = andens laengde
E=bpy.data.objects.new('drej',None);S.collection.objects.link(E);L=(hi-lo).max();C=Vector((float((lo[0]+hi[0])/2),float((lo[1]+hi[1])/2),float(lo[2])))
for o in M:
    if o.parent is None or o.parent.type!='EMPTY': pass
    w=o.matrix_world.copy();o.parent=E;o.matrix_world=w
from mathutils import Matrix
base=Matrix.Scale(1/L,4)@Matrix.Translation(-C)
for o in M: o.matrix_world=base@o.matrix_world
bpy.context.view_layer.update();co=np.array([list(d.matrix_world@v.co) for v in d.data.vertices]);print('efter',co.min(0).round(3),co.max(0).round(3))
mat=d.data.materials[0];nt=mat.node_tree;bs=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0];ud=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]
bc=bs.inputs['Base Color'].links[0].from_socket
tr=nt.nodes.new('ShaderNodeBsdfTranslucent');mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(bc,tr.inputs[0]);mx.inputs[0].default_value=.55
hs=nt.nodes.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=1.0;hs.inputs['Value'].default_value=1.0;nt.links.new(bc,hs.inputs['Color'])
if bs.inputs['Metallic'].links: nt.links.remove(bs.inputs['Metallic'].links[0])
bs.inputs['Metallic'].default_value=0
nt.links.new(bs.outputs[0],mx.inputs[1]);nt.links.new(tr.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],ud.inputs[0])
def emis(n,c,k):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');o=t.nodes.new('ShaderNodeOutputMaterial');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=k;t.links.new(e.outputs[0],o.inputs[0]);return m
def plast(n,c,r=.35):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
H=[]
def til(o,m):
    o.data.materials.clear();o.data.materials.append(m);o.parent=E;H.append(o);return o
if 0:
    # hovedet: midte og bredde findes i nettet (den oeverste tredjedel)
    top=co[:,2].max();h=co[co[:,2]>top*.56];hc=h.mean(0);
    q=co[(abs(co[:,2]-(top*.74))<.02)];xw=(q[:,0].min(),q[:,0].max(),q[:,1].min(),q[:,1].max());print('hoved',hc.round(3),'top',round(top,3),'tvaersnit x/y',np.round(xw,3))
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.render.resolution_x=S.render.resolution_y=RS;S.render.film_transparent=True;S.view_settings.view_transform='Raw';S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_mode='RGBA';S.render.image_settings.color_depth='16';S.cycles.max_bounces=6;S.render.threads_mode='FIXED';S.render.threads=int(os.environ.get('TR','2'))
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background']
cam=bpy.data.cameras.new('c');cam.type='PERSP';cam.lens_unit='FOV';cam.angle=math.radians(22);co_=bpy.data.objects.new('c',cam);S.collection.objects.link(co_);S.camera=co_
A=3.55;mid=Vector((0,0,.40));p=math.radians(PI)
co_.location=mid+Vector((0,-A*math.cos(p),A*math.sin(p)));co_.rotation_euler=(math.pi/2-p,0,0)
def lys(n,t,e,loc,sz=.1,rot=None,col=(1,1,1)):
    l=bpy.data.lights.new(n,t);l.energy=e;l.color=col;o=bpy.data.objects.new(n,l);S.collection.objects.link(o);o.location=loc
    if t=='POINT': l.shadow_soft_size=sz
    if t=='AREA': l.size=sz;o.rotation_euler=(Vector((0,0,.4))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
led=lys('led','POINT',7.5,(0,0,.20),.07);led.parent=E
led2=lys('led2','POINT',1.3,(0,0,.62),.05);led2.parent=E
key=lys('key','AREA',95,(-2.2,-1.5,1.7),1.2)
if HV=='hero': exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'headset.py')).read())
for y in range(Y0,Y1,DY):
    E.rotation_euler=(0,0,math.radians(y))
    for lag in 'GDK':
        led.hide_render=led2.hide_render=lag!='G';key.hide_render=lag!='K';bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=1. if lag=='D' else 0.
        if HV=='hero':
            for e,k in zip(RINGE,RSTY): e.inputs[1].default_value=k if lag=='G' else 0.
        S.render.filepath=f'{UD}/{HV}_{int(PI):02d}_{y:03d}_{lag}.exr';bpy.ops.render.render(write_still=True)
print('klar')
