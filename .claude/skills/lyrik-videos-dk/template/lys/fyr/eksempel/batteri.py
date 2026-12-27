"""batteriet i Blender, i seks lysgrupper: python3 batteri.py navn front.png vinkel bredde_px spp  -> $ROD/bl/<navn>_{alfa,mund,top,for,ven,hoj,lunte}.npy"""
import bpy, os, sys, math, numpy as np, mathutils, json
ROD = os.environ['ROD']; navn, fr, vink, PX, SPP = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
W, D, H = .60, .42, .30; CY, CZ = 1.10, 2.2                                          # kameraets højde og afstand til forsiden
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; V = mathutils.Vector
def mat(n, bil=None, farve=(.5, .5, .5), ru=.5, coat=0., bump=None, bs=.1, sk=1., met=0.):
    m = bpy.data.materials.new(n); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = (*farve, 1); b.inputs['Roughness'].default_value = ru; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .16; b.inputs['Metallic'].default_value = met
    if bil: t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(bil); L.new(t.outputs[0], b.inputs['Base Color']); t.interpolation = 'Cubic'
    no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 9 * sk; no.inputs['Detail'].default_value = 5; bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bs; bu.inputs['Distance'].default_value = .012; co = N.new('ShaderNodeTexCoord'); L.new(co.outputs['Object'], no.inputs['Vector']); L.new(no.outputs[0], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal']); L.new(bu.outputs[0], b.inputs['Coat Normal']) if 'Coat Normal' in b.inputs else None
    return m
rod_ = bpy.data.objects.new('rod', None); sc.collection.objects.link(rod_)
def net(n, v, f, uv=None, m=None, bev=0):
    me = bpy.data.meshes.new(n); me.from_pydata(v, [], f); o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); o.parent = rod_
    if uv: l = me.uv_layers.new(); [setattr(l.data[i], 'uv', u) for i, u in enumerate(uv)]
    if m: me.materials.append(m)
    return o
U4 = [(0, 0), (1, 0), (1, 1), (0, 1)]; ml = mat('front', f'{ROD}/bl/{fr}.png', ru=.42, coat=.75, bs=.10); ms = mat('side', f'{ROD}/bl/side.png', ru=.42, coat=.75, bs=.10); pap = mat('pap', farve=(.34, .235, .145), ru=.85, bs=.25, sk=12); roer = mat('roer', farve=(.48, .40, .31), ru=.8, bs=.12, sk=20); ind = mat('ind', farve=(.03, .027, .025), ru=.95); silke = mat('silke', farve=(.72, .70, .66), ru=.7, bs=.8, sk=3)
hi = H + .012                                                                     # omslaget går en centimeter op over rørene
net('f', [(-W / 2, 0, 0), (W / 2, 0, 0), (W / 2, 0, hi), (-W / 2, 0, hi)], [(0, 1, 2, 3)], U4, ml); net('b', [(W / 2, D, 0), (-W / 2, D, 0), (-W / 2, D, hi), (W / 2, D, hi)], [(0, 1, 2, 3)], U4, ml)
net('h', [(W / 2, 0, 0), (W / 2, D, 0), (W / 2, D, hi), (W / 2, 0, hi)], [(0, 1, 2, 3)], U4, ms); net('v', [(-W / 2, D, 0), (-W / 2, 0, 0), (-W / 2, 0, hi), (-W / 2, D, hi)], [(0, 1, 2, 3)], U4, ms)
g = .004; net('ind', [(-W / 2 + g, g, 0), (W / 2 - g, g, 0), (W / 2 - g, D - g, 0), (-W / 2 + g, D - g, 0), (-W / 2 + g, g, hi), (W / 2 - g, g, hi), (W / 2 - g, D - g, hi), (-W / 2 + g, D - g, hi)], [(1, 0, 4, 5), (2, 1, 5, 6), (3, 2, 6, 7), (0, 3, 7, 4)], None, pap)
net('kant', [(-W / 2, 0, hi), (W / 2, 0, hi), (W / 2, D, hi), (-W / 2, D, hi), (-W / 2 + g, g, hi), (W / 2 - g, g, hi), (W / 2 - g, D - g, hi), (-W / 2 + g, D - g, hi)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], None, pap); net('bund', [(-W / 2, 0, H - .06), (W / 2, 0, H - .06), (W / 2, D, H - .06), (-W / 2, D, H - .06)], [(0, 1, 2, 3)], None, ind); net('gulvet', [(-W / 2, 0, 0), (-W / 2, D, 0), (W / 2, D, 0), (W / 2, 0, 0)], [(0, 1, 2, 3)], None, pap)
r = np.random.default_rng(4); NX, NY = 8, 4; dx, dy = (W - .02) / NX, (D - .02) / NY; ra = min(dx, dy) * .47
for j in range(NY):
    for i in range(NX):                                                            # 32 rør
        x, y, z = -W / 2 + .01 + (i + .5) * dx, .01 + (j + .5) * dy, H - .012 + r.uniform(-.004, .006); n = 40; v, f = [], []
        for k in range(n): a = 2 * math.pi * k / n; c, s = math.cos(a), math.sin(a); v += [(x + ra * c, y + ra * s, H - .06), (x + ra * c, y + ra * s, z), (x + ra * .80 * c, y + ra * .80 * s, z), (x + ra * .80 * c, y + ra * .80 * s, H - .06)]
        for k in range(n): a, b = 4 * k, 4 * ((k + 1) % n); f += [(a, b, b + 1, a + 1), (a + 1, b + 1, b + 2, a + 2), (a + 2, b + 2, b + 3, a + 3)]
        net('r', v, f, None, roer)
# lunten: ud gennem et hul nederst til venstre, i en bue hen ad jorden
LU = [V(p) for p in ((-.235, .004, .075), (-.235, -.030, .082), (-.225, -.075, .055), (-.195, -.120, .012), (-.140, -.150, .006), (-.080, -.140, .006), (-.030, -.165, .006))]
cu = bpy.data.curves.new('lunte', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0032; cu.bevel_resolution = 4; sp = cu.splines.new('NURBS'); sp.points.add(len(LU) - 1); [setattr(sp.points[i], 'co', (*p, 1)) for i, p in enumerate(LU)]; sp.use_endpoint_u = True; sp.order_u = 4; o = bpy.data.objects.new('lunte', cu); sc.collection.objects.link(o); o.parent = rod_; cu.materials.append(mat('lunte', farve=(.10, .30, .12), ru=.7, bs=.6, sk=60))
if vink: rod_.matrix_world = mathutils.Matrix.Translation((W / 2, 0, 0)) @ mathutils.Matrix.Rotation(math.radians(vink), 4, 'Y') @ mathutils.Matrix.Translation((-W / 2, 0, 0))
# jorden giver genskin, men ses ikke
me = bpy.data.meshes.new('jord'); me.from_pydata([(-6, -6, 0), (6, -6, 0), (6, 6, 0), (-6, 6, 0)], [], [(0, 1, 2, 3)]); jo = bpy.data.objects.new('jord', me); sc.collection.objects.link(jo); me.materials.append(mat('jord', farve=(.05, .05, .052), ru=.28, bs=.2, sk=30)); jo.visible_camera = False
vl = sc.view_layers[0]; vl.use_pass_combined = True
def lys(n, typ, p, e, st, mod=None, farve=(1, 1, 1)):
    vl.lightgroups.add(name=n); l = bpy.data.lights.new(n, typ); l.energy = e; l.color = farve
    if typ == 'AREA': l.size = st
    else: l.shadow_soft_size = st
    o = bpy.data.objects.new(n, l); sc.collection.objects.link(o); o.location = p; o.lightgroup = n
    if mod: o.rotation_euler = (V(mod) - V(p)).to_track_quat('-Z', 'Y').to_euler()
m_ = (0, D / 2, H / 2); lys('mund', 'POINT', (0, D * .4, H + .16), 9, .05); lys('top', 'AREA', (0, 5, 7), 900, 2.2, m_); lys('for', 'AREA', (0, -5.5, 7), 900, 2.2, m_); lys('ven', 'AREA', (-6, -.8, 2.4), 500, 1.2, m_); lys('hoj', 'AREA', (6, -.8, 2.4), 500, 1.2, m_); lys('lunte', 'POINT', (-.10, -.20, .035), 1.1, .012)
ca = bpy.data.cameras.new('k'); k = bpy.data.objects.new('k', ca); sc.collection.objects.link(k); sc.camera = k; k.location = (0, -CZ, CY); k.rotation_euler = (math.pi / 2, 0, 0)
BR, x0, MY, FO = (1.0, 0., .4225, .60) if vink == 0 else (1.25, .22, .36, .66); F = PX / BR * CZ; PY = int(PX * FO) // 2 * 2; ca.sensor_fit = 'HORIZONTAL'; ca.sensor_width = 36; ca.lens = 36 * F / PX; ca.shift_x = (x0 / CZ * F) / PX; ca.shift_y = -MY * F / PX
sc.render.resolution_x, sc.render.resolution_y = PX, PY; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.render.film_transparent = True; sc.cycles.max_bounces = 5; sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('TR', 4)); sc.view_settings.view_transform = 'Raw'
try: sc.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'
except Exception as e: print('media', e)
sc.render.image_settings.color_depth = '16'; sc.render.filepath = f'{ROD}/bl/{navn}.exr'
pj = lambda p: (PX / 2 + F * (p[0] - x0) / (CZ + p[1]), PY / 2 - F * ((p[2] - CY) / (CZ + p[1]) + MY))
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); ku = [pj(p.co[:3]) for p in sp.points]
json.dump(dict(F=F, PX=PX, PY=PY, m=PX / BR, x0=x0, jord=pj((0, 0, 0))[1], midt=pj((0, 0, 0))[0], top=pj((0, D / 2, H))[1], lunte=ku, bredde=W * PX / BR), open(f'{ROD}/bl/{navn}.json', 'w')); bpy.ops.render.render(write_still=True); print('FÆRDIG', navn)
