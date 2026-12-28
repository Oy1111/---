# fodbolden (Poly Haven, CC0) oppefra i de samme tre lys som plaenen. python3 ting3d.py ud antal px
import bpy, sys, math, os
from mathutils import Vector, Euler
ud, n, px = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
with bpy.data.libraries.load('../hent/football/football.blend') as (a, b): b.objects = a.objects
obs = [o for o in b.objects if o and o.type == 'MESH' and 'LOD' not in o.name] or [o for o in b.objects if o and o.type == 'MESH'][:1]
for o in obs[:1]: sc.collection.objects.link(o)
o = obs[0]; bpy.context.view_layer.update(); r = max(o.dimensions)/2; print(o.name, o.dimensions)
o.location = (0, 0, 0); bpy.context.view_layer.update(); c0 = sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector())/8; piv = bpy.data.objects.new('p', None); sc.collection.objects.link(piv); o.parent = piv; o.location = -c0
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = r*2.06; co = bpy.data.objects.new('c', cam); co.location = (0, 0, 3); sc.collection.objects.link(co); sc.camera = co
R = sc.render; R.engine = 'CYCLES'; R.resolution_x = R.resolution_y = px; R.film_transparent = True; C = sc.cycles; C.device = 'CPU'; C.samples = 12; C.use_denoising = True
R.image_settings.file_format = 'OPEN_EXR'; R.image_settings.color_mode = 'RGBA'; R.image_settings.color_depth = '16'; sc.view_settings.view_transform = 'Raw'
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']
sun = bpy.data.lights.new('s', 'SUN'); so = bpy.data.objects.new('s', sun); sc.collection.objects.link(so)
def sol(az, el): v = Vector((math.cos(math.radians(az))*math.cos(math.radians(el)), math.sin(math.radians(az))*math.cos(math.radians(el)), math.sin(math.radians(el)))); so.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); sun.energy = 3.1416; sun.angle = .03
for i in range(n):
    piv.rotation_euler = Euler((i*2*math.pi/n*.9, i*2*math.pi/n*.35, .4), 'XYZ')
    for nm in ('hoej', 'himmel'):
        if nm == 'hoej': bg.inputs[0].default_value = (0, 0, 0, 1); sol(128, 52)
        else: sun.energy = 0; bg.inputs[0].default_value = (1, 1, 1, 1)
        R.filepath = f'{ud}_{i:02d}_{nm}.exr'; bpy.ops.render.render(write_still=True)
