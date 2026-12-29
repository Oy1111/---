"""ét hotelvindue fotograferet lige forfra i lys fra hver side (Cycles, ca. 5 s pr. billede):  python3 celle.py MAPPE
Giver celle_*.png (512 x 512, kan gentages i alle retninger): op, ned, venstre, hoejre, front, himmel = lys fra den side. vindue = lyset fra vaerelset paa karmen. glas = masken. fold = halvt gardin med lys bagfra, foldf = forfra"""
import bpy, sys, math, os
UD = sys.argv[1]; kun = sys.argv[2:]
def nul(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 72; s.cycles.use_denoising = True; s.render.resolution_x = s.render.resolution_y = 512; s.view_settings.view_transform = 'Raw'; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'BW'; s.render.image_settings.color_depth = '16'; s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ.get("TR", "2")); w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0; return s
def mat(n, f=.5, ru=.8, em=0., met=0.):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (f, f, f, 1); b.inputs['Roughness'].default_value = ru; b.inputs['Metallic'].default_value = met
    if em: b.inputs['Emission Color'].default_value = (1, 1, 1, 1); b.inputs['Emission Strength'].default_value = em
    return m
def kasse(x0, x1, y0, y1, z0, z1, m, bev=.004):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)); o = bpy.context.object; o.scale = (x1 - x0, y1 - y0, z1 - z0); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
    if bev: q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 2
    return o
def kamera(s, st=1.): c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = st; o = bpy.data.objects.new('c', c); s.collection.objects.link(o); o.location = (0, -5, 0); o.rotation_euler = (math.pi / 2, 0, 0); s.camera = o
VB, V0, V1, DY = .405, -.352, .388, .13          # halv bredde, bund og top af vinduet, dybden ind til ruden
def huset(vindue=False):
    beton, alu, glas = mat('b', .5, .85), mat('a', .32, .45), mat('g', 1., 1., 1.) if vindue else mat('g', .0, .3)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            f = .4965; k = lambda *a: kasse(a[0] + i, a[1] + i, a[2], a[3], a[4] + j, a[5] + j, a[6], a[7])
            k(-f, -VB, 0, .5, -f, f, beton, .006); k(VB, f, 0, .5, -f, f, beton, .006); k(-VB, VB, 0, .5, V1, f, beton, .006); k(-VB, VB, 0, .5, -f, V0, beton, .006)
            r = .022
            for a in ((-VB, -VB + r, V0 + r, V1 - r), (VB - r, VB, V0 + r, V1 - r), (-VB, VB, V1 - r, V1), (-VB, VB, V0, V0 + r)): k(a[0], a[1], DY - .028, DY + .02, a[2], a[3], alu, 0)
            k(-VB - .012, VB + .012, -.045, DY, V0 - .016, V0 + .004, alu, .003)                          # saalbaenken stikker lidt ud
            k(-VB + r, VB - r, DY + .012, DY + .016, V0 + r, V1 - r, glas, 0)
def lys(s, vej, st):
    l = bpy.data.lights.new('l', 'SUN'); l.energy = st; l.angle = .22; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); from mathutils import Vector; o.rotation_euler = Vector([-v for v in vej]).to_track_quat('-Z', 'Y').to_euler()
RET = dict(op=(0, -.62, .8), ned=(0, -.62, -.8), venstre=(-.8, -.62, 0), hoejre=(.8, -.62, 0), front=(0, -1, 0))
def fold(front):
    s = nul(); kamera(s); import bmesh; from math import sin, pi; me = bpy.data.meshes.new('f'); bm = bmesh.new(); n, m = 420, 60; V = []
    for j in range(m + 1):
        z = -.55 + 1.1 * j / m
        for i in range(n + 1): x = i / n; a = .9 + .1 * sin(3 * z + 9 * x); y = .030 * a * sin(2 * pi * (6.5 * x + .10 * sin(5.1 * x + 1.3 * z))) + .011 * sin(2 * pi * (14.7 * x + .25 * z)) + .006 * sin(2 * pi * (29 * x)) * (.5 + z); V.append(bm.verts.new((x - .5, y, z)))
    for j in range(m):
        for i in range(n): a = j * (n + 1) + i; bm.faces.new((V[a], V[a + 1], V[a + n + 2], V[a + n + 1])).smooth = True
    bm.to_mesh(me); o = bpy.data.objects.new('f', me); s.collection.objects.link(o); q = bpy.data.materials.new('s'); q.use_nodes = True; T = q.node_tree; b = T.nodes['Principled BSDF']; T.nodes.remove(b); D, R, X = T.nodes.new('ShaderNodeBsdfDiffuse'), T.nodes.new('ShaderNodeBsdfTranslucent'), T.nodes.new('ShaderNodeMixShader'); D.inputs[0].default_value = R.inputs[0].default_value = (.8, .8, .8, 1); X.inputs[0].default_value = .5; T.links.new(D.outputs[0], X.inputs[1]); T.links.new(R.outputs[0], X.inputs[2]); T.links.new(X.outputs[0], T.nodes['Material Output'].inputs[0]); me.materials.append(q)
    def flade(x, y, z, b, e, mod): l = bpy.data.lights.new('l', 'AREA'); l.size = b; l.energy = e; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = (x, y, z); from mathutils import Vector; o.rotation_euler = (Vector((0, 0, 0)) - Vector((x, y, z))).to_track_quat('-Z', 'Y').to_euler()
    if front: flade(-1.6, -2.4, 1.5, .8, 95, 0)
    else: flade(.5, 1.5, .55, .5, 30, 0); flade(-.8, 1.6, -.2, .8, 12, 0)
    return s
def tag(s, n): s.render.filepath = f'{UD}/celle_{n}.png'; bpy.ops.render.render(write_still=True)
os.makedirs(UD, exist_ok=True)
for n in kun or [*RET, 'himmel', 'vindue', 'glas', 'fold', 'foldf']:
    if n in ('fold', 'foldf'): tag(fold(n == 'foldf'), n); continue
    s = nul(); kamera(s); huset(n == 'vindue')
    if n in RET: lys(s, RET[n], 3.2)
    if n == 'himmel': s.world.node_tree.nodes['Background'].inputs[1].default_value = 1.
    if n == 'glas':
        for m in bpy.data.materials: b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Color'].default_value = (1, 1, 1, 1); b.inputs['Emission Strength'].default_value = 1. if m.name == 'g' else 0.; b.inputs['Specular IOR Level'].default_value = 0
        s.cycles.max_bounces = 0
    tag(s, n)
