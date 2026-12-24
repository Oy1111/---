import sys,os;os.environ.setdefault('ARBEJDE',os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,os.environ['ARBEJDE']+'/bl')
from lib import *
bpy.ops.wm.read_homefile(use_empty=True)
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=20;sc.cycles.use_denoising=True;sc.render.resolution_x=880;sc.render.resolution_y=880;sc.view_settings.view_transform='AgX'
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(S+'ph/h/court.hdr');mp=nt.nodes.new('ShaderNodeMapping');tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Generated'],mp.inputs[0]);nt.links.new(mp.outputs[0],e.inputs[0]);mp.inputs['Rotation'].default_value=(0,0,2.2);nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=1.7
def pm(n,t,sc_):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];tc=N.nodes.new('ShaderNodeTexCoord');mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc_,)*3;N.links.new(tc.outputs['Object'],mp.inputs[0])
    for s_,i in (('diff','Base Color'),('rough','Roughness'),('nor','Normal')):
        x=N.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(S+f'ph/t/{t}_{s_}.jpg');N.links.new(mp.outputs[0],x.inputs[0])
        if s_!='diff': x.image.colorspace_settings.name='Non-Color'
        if s_=='nor': q=N.nodes.new('ShaderNodeNormalMap');N.links.new(x.outputs[0],q.inputs['Color']);N.links.new(q.outputs[0],b.inputs[i])
        else: N.links.new(x.outputs[0],b.inputs[i])
    return m
def plane(sx,sy,loc,rot,m):
    me=bpy.data.meshes.new('p');me.from_pydata([(-sx,-sy,0),(sx,-sy,0),(sx,sy,0),(-sx,sy,0)],[],[(0,1,2,3)]);me.uv_layers.new();o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;me.materials.append(m);return o
plane(8,8,(0,0,0),(0,0,0),pm("g","pavement_04",.8));plane(8,3,(0,1.0,3),(math.pi/2,0,0),pm("b","red_brick_03",1.25))
b0=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=S+'ph/m/dirty_football/dirty_football.gltf')
for o in set(bpy.data.objects)-b0:
    if o.parent is None: o.location=(-.50,-.30,.0)
A=Char('dreng1');B=Char('dreng2')
A.place(-.21,0,0,.10);B.place(.25,.03,0,-.12)
a=stand();a.update(LeftArm=(.86,.18,.12),LeftForeArm=(.75,-.55,-.10),LeftHand=(.4,-.8,-.35),RightArm=(-.35,.05,-1),RightForeArm=(.30,-.62,-.55),RightHand=(.6,-.3,-.4))
A.pose(a,dict(Head=(.02,.10,.10),Spine=(0,.05,0)),curl=(.3,.6))
b=stand();b.update(RightArm=(-.62,.32,-.35),RightForeArm=(-.75,.2,.05),LeftArm=(.30,-.1,-1),LeftForeArm=(.42,-.55,.55),LeftHand=(.1,-.3,1))
B.pose(b,dict(Head=(-.02,-.16,-.06),Spine=(0,-.04,0)),curl=(.05,.5))
c=bpy.data.cameras.new('c');c.lens=50;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;co.location=(0.10,-2.55,.93);co.rotation_euler=(math.radians(89),0,0)
for nm in ('foto_a','foto_b'):
    B.show(nm=='foto_a');sc.render.filepath=S+f'bl/{nm}.png';bpy.ops.render.render(write_still=True)
