import sys,os;os.environ.setdefault('ARBEJDE',os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,os.environ['ARBEJDE']+'/bl')
from lib import *
bpy.ops.wm.read_homefile(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=32;sc.cycles.use_denoising=True;sc.render.resolution_x=560;sc.render.resolution_y=600
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.5,.5,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
C=Char('ven');C.pose(stand(),dict(Head=(.03,-.12,.03)))
l=bpy.data.lights.new('a','AREA');l.energy=45;l.size=.8;o=bpy.data.objects.new('a',l);o.location=(.9,-1.6,2.3);o.rotation_euler=(math.radians(62),0,math.radians(28));sc.collection.objects.link(o)
c=bpy.data.cameras.new('c');c.lens=70;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;co.location=(0.0,-1.25,1.70);co.rotation_euler=(math.radians(90),0,0);sc.render.filepath=S+'bl/portraet.png';bpy.ops.render.render(write_still=True)
