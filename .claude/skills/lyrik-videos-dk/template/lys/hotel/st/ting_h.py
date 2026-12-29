"""tingene, der ryger ud ad vinduet, og gondolen (Cycles, RGBA lineaert 16 bit):  python3 ting_h.py MAPPE tv|stol|gondol|sten"""
import bpy, sys, math, os
from mathutils import Vector, noise
UD, HV = sys.argv[1:3]; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 48; s.cycles.use_denoising = True; s.render.film_transparent = True; s.view_settings.view_transform = 'Raw'; q = s.render.image_settings; q.file_format = 'PNG'; q.color_mode = 'RGBA'; q.color_depth = '16'; s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ.get('TR', '1'))
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.75, .85, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
def mat(f, ru=.5, met=0., em=0., n=None):
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*f, 1); b.inputs['Roughness'].default_value = ru; b.inputs['Metallic'].default_value = met
    if em: b.inputs['Emission Color'].default_value = (*f, 1); b.inputs['Emission Strength'].default_value = em
    return m
def k(x0, x1, y0, y1, z0, z1, m, bev=.01, seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)); o = bpy.context.object; o.scale = (x1 - x0, y1 - y0, z1 - z0); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = seg; bpy.ops.object.shade_smooth(); return o
def r(p, ra, m):
    c = bpy.data.curves.new('r', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = ra; c.bevel_resolution = 4; s_ = c.splines.new('POLY'); s_.points.add(len(p) - 1)
    for a, q in zip(s_.points, p): a.co = (*q, 1)
    o = bpy.data.objects.new('r', c); s.collection.objects.link(o); c.materials.append(m); return o
def lys(vej, st, f): l = bpy.data.lights.new('l', 'SUN'); l.energy = st; l.color = f; l.angle = .2; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.rotation_euler = Vector([-v for v in vej]).to_track_quat('-Z', 'Y').to_euler()
def kam(fra, til, b, px, py): c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = b; o = bpy.data.objects.new('c', c); s.collection.objects.link(o); o.location = fra; o.rotation_euler = (Vector(til) - Vector(fra)).to_track_quat('-Z', 'Y').to_euler(); s.camera = o; s.render.resolution_x, s.render.resolution_y = px, py
lys((-.5, -.8, .7), 2.6, (1, .86, .7)); lys((.8, -.2, .3), .8, (.6, .75, 1))
if HV == 'tv':
    tr, so, st, gr = mat((.20, .085, .035), .38), mat((.012, .012, .013), .3), mat((.6, .58, .55), .25, 1.), mat((.10, .10, .105), .6); k(-.62, .62, -.02, .62, -.46, .46, tr, .05, 5); k(-.5, .5, .5, .95, -.36, .36, so, .12, 5); k(-.55, .34, -.05, .1, -.38, .38, so, .05, 5); k(.38, .56, -.045, .1, -.38, .38, gr, .02)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(-.105, .02, 0), segments=64, ring_count=32); o = bpy.context.object; o.scale = (.405, .12, .325); bpy.ops.object.shade_smooth(); g = mat((.45, .68, 1.), .08, 0, .9); T = g.node_tree; n = T.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 60; v = T.nodes.new('ShaderNodeValToRGB'); v.color_ramp.elements[0].position = .42; v.color_ramp.elements[1].position = .6; v.color_ramp.elements[0].color = (.05, .08, .12, 1); T.links.new(n.outputs[0], v.inputs[0]); T.links.new(v.outputs[0], T.nodes['Principled BSDF'].inputs['Emission Color']); o.data.materials.append(g); q = o.modifiers.new('s', 'SUBSURF')
    for z in (.26, .12): bpy.ops.mesh.primitive_cylinder_add(radius=.055, depth=.08, location=(.47, -.06, z), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(st)
    for i in range(6): k(.41, .53, -.052, -.04, -.06 - i * .05, -.035 - i * .05, so, .004)
    r([(0, .3, .46), (-.42, .3, 1.05)], .012, st); r([(0, .3, .46), (.38, .3, 1.02)], .012, st); r([(.3 + .5 * t, .95 + .1 * math.sin(5 * t), -.2 - .9 * t + .15 * math.sin(9 * t)) for t in [i / 30 for i in range(31)]], .014, so); kam((-3.2, -6, 1.7), (0.03, .3, .05), 2.3, 560, 560)
if HV == 'stol':
    ro, tr = mat((.42, .045, .03), .75), mat((.10, .045, .018), .4); k(-.42, .42, -.42, .42, -.08, .10, ro, .06, 5); k(-.42, .42, .32, .46, .10, .95, ro, .06, 5)
    for x in (-.36, .36):
        r([(x, -.36, -.08), (x * 1.12, -.42, -.75)], .035, tr); r([(x, .38, -.08), (x * 1.1, .5, -.75)], .035, tr); r([(x * 1.2, -.36, .08), (x * 1.2, -.36, .38), (x * 1.2, .38, .42)], .035, tr)
    kam((-3.4, -5, 2.6), (0, 0, .1), 2.2, 480, 480)
if HV == 'gondol':          # 7 x 1,9 vinduer
    al, gu, ca, bl = mat((.55, .56, .58), .35, .9), mat((.72, .30, .02), .5), mat((.03, .03, .03), .5), mat((.02, .09, .28), .45)
    for z in (-.85, -.3, .3): r([(-3.3, -.45, z), (3.3, -.45, z)], .035, al); r([(-3.3, .45, z), (3.3, .45, z)], .035, al)
    for i in range(8): x = -3.3 + 6.6 * i / 7; r([(x, -.45, -.85), (x, -.45, .3)], .03, al)
    k(-3.35, 3.35, -.45, .45, -.92, -.84, al, .01); k(-3.28, 3.28, -.44, -.42, -.84, -.42, gu, .004)
    for x in (-3.05, 3.05): k(x - .2, x + .2, -.3, .3, -.5, .55, bl, .05); r([(x, 0, .5), (x, 0, 9)], .02, ca); k(x - .28, x + .28, -.36, .36, .5, .6, al, .02)
    bpy.ops.mesh.primitive_cone_add(radius1=.17, radius2=.22, depth=.36, location=(1.9, -.62, -.28)); bpy.context.object.data.materials.append(mat((.65, .03, .02), .4)); kam((0, -12, 1.6), (0, 0, 1.6 - 1.6 * 0 - .0), 7.2, 1080, 1080)
if HV == 'sten':
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6, radius=.8); o = bpy.context.object
    for v in o.data.vertices: p = v.co.normalized(); v.co = p * (.72 + .24 * noise.noise(p * 1.6) + .10 * noise.noise(p * 4.1) - .10 * max(0, noise.noise(p * 3 + Vector((9, 2, 1))) - .1) + .025 * noise.noise(p * 14))
    m = mat((.035, .028, .024), .85); T = m.node_tree; g = T.nodes.new('ShaderNodeNewGeometry'); v = T.nodes.new('ShaderNodeValToRGB'); v.color_ramp.elements[0].position = .44; v.color_ramp.elements[1].position = .50; v.color_ramp.elements[0].color = (1, .16, .015, 1); v.color_ramp.elements[1].color = (0, 0, 0, 1); T.links.new(g.outputs['Pointiness'], v.inputs[0]); b = T.nodes['Principled BSDF']; T.links.new(v.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 7; o.data.materials.append(m); kam((0, -6, 0), (0, 0, 0), 2.0, 420, 420)
s.render.filepath = f'{UD}/{HV}.png'; bpy.ops.render.render(write_still=True)
