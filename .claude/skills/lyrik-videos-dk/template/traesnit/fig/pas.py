import bpy,sys,os,math,numpy as np,time
sys.path.insert(0,os.environ.get('FIGURER') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),*['..']*6,'langt-vaek','figurer')))   # lib.py med Char, stand og walk
from mathutils import Vector as V
import lib
from lib import Char,stand,walk
ID={'krop':1,'clothes':2,'shoes':3,'hair':4,'eyes':5,'brows':6,'hue':7,'andet':8}
def reset():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
def setup(w,h,ss=2,spp=1):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=spp;sc.cycles.use_denoising=False;sc.cycles.use_adaptive_sampling=False
    sc.render.resolution_x=w*ss;sc.render.resolution_y=h*ss;sc.render.resolution_percentage=100;sc.render.film_transparent=True;sc.cycles.filter_width=.01;sc.cycles.max_bounces=0
    sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','4'));sc.render.use_persistent_data=True
    vl=bpy.context.view_layer;vl.use_pass_normal=True;vl.use_pass_z=True;vl.use_pass_material_index=True;vl.use_pass_uv=False
    sc.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(sc.render.image_settings,'media_type') else None
    sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER';sc.render.image_settings.color_depth='16'
    sc.world=bpy.data.worlds.new('w') if not sc.world else sc.world
    return sc
def cam(pos,look,fov,ortho=None):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=pos;d=V(look)-V(pos);o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    if ortho: c.type='ORTHO';c.ortho_scale=ortho
    else: c.sensor_fit='VERTICAL';c.angle=math.radians(fov)
    bpy.context.scene.camera=o;return o
def ids():
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        n=o.name.lower();k=8
        for a in ID:
            if a in n: k=ID[a]
        if 'suit' in n or 'cloth' in n: k=2
        if 'krop' in n: k=1
        for m in o.data.materials:
            if m: m.pass_index=k
def render(fn):
    sc=bpy.context.scene;sc.render.filepath=fn;t=time.time();bpy.ops.render.render(write_still=True);return time.time()-t
if __name__=='__main__':
    reset();setup(700,1200);c=Char('ven')
    for o in c.mesh: print(o.name,[m.name for m in o.data.materials],len(o.data.vertices))
    A,R,b=walk(.12,1.1);c.pose(A,R,(0,0,b));c.place(0,0,0,math.radians(150));ids()
    cam((0,-4.2,1.25),(0,0,.95),30);print('tid',render(sys.argv[1] if len(sys.argv)>1 else 't1.exr'))
