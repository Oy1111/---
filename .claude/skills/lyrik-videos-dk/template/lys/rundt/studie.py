"""FOTOSTUDIET: hver runde ting fotograferes lige oppefra (radius 1 = 440 px i et billede på 1100) i to lys: SOLEN (skråt fra venstre foroven) og HIMLEN.
python3 studie.py NAVN [spp]     -> st/NAVN.npz med sol, him (lineært lys, ganget med alfa) og a. Ting, der drejer, får solen fra fire sider"""
import sti, os, sys, math, time, numpy as np, bpy, bmesh
from mathutils import Vector, Matrix, Euler
R_ = sti.ROD; TX = R_ + '/tx/'; NAVN = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; PX = 1100; t0 = time.time(); pi = math.pi
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.render.film_transparent = True; sc.cycles.film_transparent_glass = True; sc.render.resolution_x = sc.render.resolution_y = PX; sc.view_settings.view_transform = 'Raw'
sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('TR', '2')); sc.cycles.max_bounces = 6; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .04; sc.cycles.denoising_quality = 'BALANCED'; sc.cycles.transparent_max_bounces = 16
ca = bpy.data.cameras.new('k'); ca.type = 'ORTHO'; ca.ortho_scale = 2.5; ca.clip_end = 100; ko = bpy.data.objects.new('k', ca); ko.location = (0, 0, 20); sc.collection.objects.link(ko); sc.camera = ko
def ob(n, me): o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); return o
def mat(f=(.8, .8, .8), r=.5, metal=0., **k):
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*f, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = metal
    for a, v in k.items(): b.inputs[a.replace('_', ' ')].default_value = v
    return m
def tex(m, fil, hoejde=None, styrke=.4, dist=.01, ind='Base Color', farve=True):
    t = m.node_tree; b = t.nodes['Principled BSDF']
    if fil: q = t.nodes.new('ShaderNodeTexImage'); q.image = bpy.data.images.load(TX + fil + '.png'); q.extension = 'EXTEND'; t.links.new(q.outputs[0], b.inputs[ind])
    if hoejde: q = t.nodes.new('ShaderNodeTexImage'); q.image = bpy.data.images.load(TX + hoejde + '.png'); q.image.colorspace_settings.name = 'Non-Color'; q.extension = 'EXTEND'; u = t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = styrke; u.inputs['Distance'].default_value = dist; t.links.new(q.outputs[0], u.inputs['Height']); t.links.new(u.outputs[0], b.inputs['Normal'])
    return m
def bule(m, skala=60., styrke=.2, dist=.01, det=4.):
    t = m.node_tree; n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = skala; n.inputs['Detail'].default_value = det; g = t.nodes.new('ShaderNodeTexCoord'); t.links.new(g.outputs['Object'], n.inputs['Vector']); u = t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = styrke; u.inputs['Distance'].default_value = dist; t.links.new(n.outputs[0], u.inputs['Height']); t.links.new(u.outputs[0], t.nodes['Principled BSDF'].inputs['Normal']); return m
def uvxy(o, R=1.):
    me = o.data; uv = me.uv_layers.new(name='uv'); co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); u = np.stack([(co[li, 0] / R + 1) / 2, (co[li, 1] / R + 1) / 2], 1); uv.data.foreach_set('uv', u.astype(np.float32).ravel())
def drej(P, m, n=192, glat=True, f=None, R=1., luk=False, navn='d'):
    """omdrejningslegeme af profilen P = [(r, z)]. f(r, a, z) -> (r, z) kan bøje det"""
    P = list(P) + ([P[0]] if luk else []); vs = []; fs = []
    for r, z in P:
        for j in range(n): a = 2 * pi * j / n; rr, zz = f(r, a, z) if f else (r, z); vs.append((rr * math.cos(a), rr * math.sin(a), zz))
    for i in range(len(P) - 1):
        for j in range(n): k = (j + 1) % n; fs.append((i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j))
    me = bpy.data.meshes.new(navn); me.from_pydata(vs, [], fs); me.validate(); o = ob(navn, me); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(m)
    if glat: me.shade_smooth()
    uvxy(o, R); return o
def ring(R, r, m, z=0., n=192): return drej([(R + r * math.cos(v), z + r * math.sin(v)) for v in np.linspace(0, 2 * pi, 25)], m, n)
def kasse(x, y, z, sx, sy, sz, m, rot=0., fas=.02):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z), rotation=(0, 0, rot)); o = bpy.context.object; o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m)
    if fas: b = o.modifiers.new('b', 'BEVEL'); b.width = fas; b.segments = 4; o.data.shade_smooth()
    return o
def model(navn, h=None, b=None, rot=(0, 0, 0), kun=None):
    """en skannet ting: samlet, drejet og skaleret, med midten i nul og bunden på gulvet"""
    foer = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{R_}/hent/m/{navn}/{navn}.gltf'); O = [o for o in bpy.data.objects if o not in foer]; rod = bpy.data.objects.new('rod', None); sc.collection.objects.link(rod)
    for o in O:
        if o.parent is None: o.parent = rod
    if kun: [bpy.data.objects.remove(o) for o in [o for o in O if o.type == 'MESH'] if kun not in o.data.name]; O = [o for o in bpy.data.objects if o not in foer and o is not rod]
    rod.rotation_euler = rot; bpy.context.view_layer.update(); M = [o for o in O if o.type == 'MESH']; K = np.array([o.matrix_world @ Vector(c) for o in M for c in o.bound_box]); lo, hi = K.min(0), K.max(0); s = (2. / max(hi[0] - lo[0], hi[1] - lo[1])) if not b else b / (hi[0] - lo[0]); rod.scale = (s,) * 3; rod.location = (-(lo[0] + hi[0]) / 2 * s, -(lo[1] + hi[1]) / 2 * s, -lo[2] * s); bpy.context.view_layer.update(); return rod, M
GULD = dict(f=(.95, .67, .26), metal=1.); KROM = dict(f=(.86, .87, .89), metal=1.)
def glas(farve=(1, 1, 1), r=.0): return mat(farve, r, Transmission_Weight=1., IOR=1.45)
def skala(o, s, z=0): o.scale = (s,) * 3; o.location.z = z; return o
SIDER = False
# ---------------------------------------------------------------- tingene
def t_spejl():
    g = mat(r=.16, **GULD); drej([(.86, .05), (.88, .09), (.93, .125), (.97, .11), (1., .06), (1., 0)], g); drej([(0, .115)] + [(r, .115 - .10 * (r / .87) ** 2 * .55) for r in np.linspace(.04, .87, 60)], mat((.93, .95, .97), .015, 1.)); kasse(0, 1.0, .05, .30, .10, .08, g); kasse(0, -1.01, .05, .16, .06, .06, g)
def t_ur():
    g = mat(r=.13, **GULD); n = 360; drej([(.80, .16), (.83, .19), (.995, .10), (1.0, .02)], g, n * 2, glat=False, f=lambda r, a, z: (r, z + (.022 * abs(((a * 120 / pi) % 2) - 1) if .81 < r < .999 else 0)))
    drej([(0, .06), (.40, .06), (.80, .06), (.80, .16)], tex(mat(r=.32, metal=.35), 'rolex'), R=.80); p = mat(r=.10, **GULD)
    for i in range(12):
        if i in (0, 3): continue
        a = math.radians(90 - i * 30); q = kasse(.66 * math.cos(a), .66 * math.sin(a), .085, .13, .045 if i % 3 else .055, .045, p, a, .012)
    for a, l, b in ((90 - 304, .43, .050), (90 - 53, .62, .036)): a = math.radians(a); kasse(l * .42 * math.cos(a), l * .42 * math.sin(a), .115, l, b, .02, p, a, .008)
    drej([(0, .14), (.04, .14), (.04, .10)], p, 48); kasse(1.055, 0, .06, .09, .16, .12, g, 0, .03)
def t_parasol(gul=False):
    A, B = mat((.92, .90, .84) if not gul else (.96, .94, .88), .8), mat((.012, .06, .30) if not gul else (.93, .50, .02), .8); [bule(m, 420, .15, .002) for m in (A, B)]; n = 10; K = 24; vs, fs, mi = [], [], []; rr = np.linspace(0, 1, 40)
    for i, r in enumerate(rr):
        for j in range(n * K): a = 2 * pi * j / (n * K); u = (j % K) / K; s = math.sin(pi * u); R = r * (1 - .035 * s * r); vs.append((R * math.cos(a), R * math.sin(a), .50 - .42 * r ** 1.25 - .055 * s * r))
    for i in range(len(rr) - 1):
        for j in range(n * K): k = (j + 1) % (n * K); fs.append((i * n * K + j, i * n * K + k, (i + 1) * n * K + k, (i + 1) * n * K + j)); mi.append((j // K) % 2)
    me = bpy.data.meshes.new('p'); me.from_pydata(vs, [], fs); o = ob('p', me); [me.materials.append(m) for m in (A, B)]; me.polygons.foreach_set('material_index', mi); me.shade_smooth(); drej([(0, .60), (.02, .59), (.035, .55), (.05, .50), (.09, .48)], mat((.75, .75, .75), .2, 1.), 48)
    for j in range(n): a = 2 * pi * j / n; bpy.ops.mesh.primitive_uv_sphere_add(radius=.018, location=(math.cos(a), math.sin(a), .08)); bpy.context.object.data.materials.append(A)
def t_parasol_gul(): t_parasol(True)
def t_linse():
    s = mat((.012, .012, .014), .38); drej([(.62, .16), (.70, .24), (.80, .30), (.80, .36), (.98, .40), (1.0, .36), (1., 0)], tex(mat(r=.36), 'linse')); drej([(.30, -.4), (.42, -.2), (.42, -.08), (.52, -.06), (.52, .06), (.62, .08), (.62, .16)], s); drej([(0, -.45), (.32, -.45)], mat((0, 0, 0), .9))
    g = mat((.0, .0, .0), .0, IOR=1.9, Specular_IOR_Level=.8); g.node_tree.nodes['Principled BSDF'].inputs['Specular Tint'].default_value = (.55, .50, 1., 1); g.blend_method = 'BLEND'; drej([(r, .02 + .30 * math.sqrt(max(0, 1 - (r / .78) ** 2)) - .06) for r in np.linspace(0, .625, 40)], g)
def t_hat():
    m = tex(mat(r=.72), 'hat', 'hat_h', .9, .018); g = np.random.default_rng(1); k = [g.random() * 6.28 for _ in range(6)]
    P = [(0, .47), (.10, .475), (.22, .47), (.33, .44), (.395, .385), (.425, .28), (.44, .14), (.455, .055), (.50, .03)] + [(r, .03 - .015 * math.sin((r - .5) * 6)) for r in np.linspace(.54, 1., 30)]
    drej(P, m, 720, f=lambda r, a, z: (r * (1 + (.014 * math.sin(3 * a + k[0]) + .006 * math.sin(11 * a + k[1]) + .010 * math.sin(97 * a) * math.sin(41 * a + 1)) * max(0, (r - .5) / .5) ** 2), z + (.035 * math.sin(2 * a + k[2]) + .022 * math.sin(5 * a + k[3])) * max(0, (r - .45) / .55) - (.035 * math.exp(-((math.cos(a - 1.2) - 1) * 6) ** 2) if r < .3 else 0)))
def t_dolk(): model('ornate_medieval_dagger', rot=(-pi / 2, 0, pi), kun='Vert')
def t_vaegt():
    global SIDER; SIDER = True; b = tex(mat(r=.58), 'vaegt'); bule(mat(), 1); s = mat(r=.22, **KROM); drej([(.36, .10), (.44, .12), (.50, .20), (.90, .20), (.93, .27), (.98, .27), (1., .22), (1., 0)], b); drej([(.115, 0), (.115, .22), (.14, .24), (.22, .24), (.24, .20), (.345, .16), (.36, .10)], s)
    for i in range(6): a = i * pi / 3; q = drej([(0, .20), (.018, .20), (.022, .19), (.022, .15)], s, 24); q.location = (.29 * math.cos(a), .29 * math.sin(a), 0)
def t_glas():
    g = glas(); drej([(.80, 0), (.90, .02), (.95, .10), (.985, 1.45), (.975, 1.50), (.945, 1.50), (.93, 1.45), (.89, .18), (.80, .14), (0, .12), (0, 0)], g, luk=True, n=256)
def t_vin():
    g = glas(); drej([(0, .02), (.60, .02), (.62, .035), (.58, .05), (.12, .08), (.05, .14), (.05, .90), (.10, 1.0), (.42, 1.15), (.80, 1.55), (.93, 2.05), (.82, 2.8), (.80, 2.8), (.905, 2.05), (.78, 1.57), (.41, 1.18), (.1, 1.04), (0, 1.03)], g, n=256); v = mat((.95, .80, .34), .0, Transmission_Weight=1., IOR=1.33); drej([(0, 2.02), (.895, 2.02), (.885, 1.9), (.775, 1.59), (.40, 1.20), (.1, 1.06), (0, 1.05)], v, n=256)
def t_prop(): drej([(0, .6), (.90, .6), (.965, .585), (.99, .55), (1., .50), (1., 0)], tex(mat(r=.78), 'prop', 'prop_h', .8, .03))
def t_propflyver():
    m = mat((.62, .42, .22), .8); bule(m, 14, .6, .03); drej([(0, .62), (.55, .60), (.85, .50), (.98, .32), (1., .1), (.90, -.15), (.70, -.3)], m, f=lambda r, a, z: (r * (1 + .012 * math.sin(3 * a) + .01 * math.sin(7 * a + 1)), z))
def t_moppe():
    global SIDER; SIDER = True; g = np.random.default_rng(4); cu = bpy.data.curves.new('m', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0085; cu.bevel_resolution = 2; cu.resolution_u = 6
    for lag, (n, z0, L) in enumerate(((330, .10, 1.), (300, .17, .93), (260, .24, .84), (190, .29, .70))):
        for i in range(n):
            a = 2 * pi * (i + g.random()) / n; l = L * g.uniform(.90, 1.0); b = g.normal(0, .10); sp = cu.splines.new('BEZIER'); sp.bezier_points.add(3)
            for k, (q, z) in enumerate(((.20, z0 + .10), (.45, z0 + .09 + g.normal(0, .015)), (.75, z0 * .8 + g.normal(0, .015)), (1., .02 + .04 * lag))): p = sp.bezier_points[k]; v = a + b * q * q + .06 * math.sin(q * 9 + i); p.co = (l * q * math.cos(v), l * q * math.sin(v), z); p.handle_left_type = p.handle_right_type = 'AUTO'
    o = ob('m', cu); m = mat((.90, .90, .88), .85); cu.materials.append(m); b = mat((.01, .07, .34), .3); drej([(0, .46), (.10, .46), (.13, .44), (.14, .40), (.30, .38), (.335, .35), (.34, .30)], b); drej([(0, .9), (.055, .9), (.06, .46)], mat(r=.25, **KROM), 48)
def t_moet(): drej([(0, .20)] + [(r, .20 - .02 * r) for r in (.3, .6, .80)] + [(.84, .17), (.90, .15), (.96, .11), (.99, .05), (1., 0)], tex(mat(r=.24, metal=.75), 'moet'), f=lambda r, a, z: (r, z - (.05 * math.exp(-((((a - pi / 4) % (pi / 2)) - 0 if ((a - pi / 4) % (pi / 2)) < pi / 4 else ((a - pi / 4) % (pi / 2)) - pi / 2) / .09) ** 2) if r > .82 else 0)))
def t_nuur():
    drej([(.86, .05), (.86, .18), (.89, .24), (.95, .25), (.99, .21), (1., .14), (1., 0)], mat((.012, .06, .30), .22)); drej([(0, .05), (.86, .05)], tex(mat(r=.55), 'nuur'), R=.86)
def t_flaske():
    g = mat((.93, .45, .42), .03, Transmission_Weight=.55, IOR=1.45); drej([(1., 0), (1., 1.2), (.97, 1.5), (.85, 1.85), (.62, 2.2), (.42, 2.5), (.33, 2.8), (.31, 3.3), (.34, 3.32), (.36, 3.36), (.36, 3.50), (.33, 3.55), (.25, 3.55), (.23, 3.45), (.23, 2.9)], g); drej([(0, 3.0), (.23, 3.0)], mat((.55, .10, .12), .05)); drej([(.42, 2.505), (.345, 2.8), (.325, 3.2)], mat((.86, .62, .30), .3, 1.))
def t_knop():
    g = mat(r=.12, **GULD); drej([(.98, 0), (1., .03), (.98, .07), (.90, .09), (.84, .07), (.60, .06)], g); drej([(.40, .06), (.42, .3), (.62, .42), (.72, .6), (.70, .76), (.55, .90), (.30, .975), (0, 1.)], g)
def _pande(n):
    m = tex(mat(r=.50), n, n + '_h', .8, .02); m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value = .0; g = np.random.default_rng(len(n) + ord(n[-1])); k = g.random(8) * 6.28
    drej([(0, .06)] + [(r, .06) for r in np.linspace(.03, .97, 60)] + [(1., .035), (.99, .0)], m, 360, R=.985, f=lambda r, a, z: (r * (1 + (.012 * math.sin(3 * a + k[0]) + .006 * math.sin(8 * a + k[1]) + .004 * math.sin(21 * a + k[2])) * r), z + .020 * math.sin(3 * r * math.cos(a) * 2 + k[3]) * math.sin(5 * r * math.sin(a) + k[4]) + .018 * r ** 6 * math.sin(6 * a + k[5])))
def t_pande_a(): _pande('pande_a')
def t_pande_b(): _pande('pande_b')
def t_brik():
    g = mat(r=.28, **GULD); tex(g, None, 'brik_h', 1., .05); drej([(0, .10), (.95, .10), (.985, .085), (1., .05), (1., 0)], g)
def t_robot():
    global SIDER; SIDER = True; m = tex(mat(r=.34), 'robot'); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .6; drej([(0, .21), (.60, .21), (.625, .20), (.635, .185), (.645, .20), (.90, .20), (.905, .17), (.925, .17), (.93, .20), (.97, .19), (1., .14), (1., 0)], m); drej([(0, .27), (.15, .27), (.17, .255), (.175, .20)], mat((.05, .055, .06), .15)).location = (0, .28, 0)
    h = mat((.93, .93, .92), .8); bule(h, 300, .2, .003); n = 1440; vs, fs = [], []          # kappen: rynket blonde i en bue foran og en sløjfe
    for i, (q, z) in enumerate(((0, .22), (.10, .34), (.22, .40), (.26, .38))):
        for j in range(n + 1): u = j / n; a = math.radians(28 + 124 * u); f = math.sin(u * pi * 34); r = .70 + q + .030 * f * (i / 3); vs.append((r * math.cos(a), r * math.sin(a), z + .045 * f * (i / 3) * math.cos(u * 200 * 0)))
    for i in range(3):
        for j in range(n): fs.append((i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j))
    me = bpy.data.meshes.new('b'); me.from_pydata(vs, [], fs); o = ob('b', me); me.shade_smooth(); me.materials.append(h); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .012; sort = mat((.012, .06, .30), .6)
    for u in np.linspace(0, 1, 60): a = math.radians(28 + 124 * u); kasse(.70 * math.cos(a), .70 * math.sin(a), .24, .05, .035, .06, sort, a, .008)
def t_jacuzzi():
    a = mat((.86, .90, .93), .16); drej([(1., 0), (1., .06), (.985, .09), (.90, .10), (.86, .09), (.84, .04), (.82, -.25), (.80, -.30), (.62, -.32), (.60, -.34), (.58, -.80), (.52, -.86), (0, -.87)], a, 256); s = mat(r=.2, **KROM)
    for i in range(10): v = 2 * pi * (i + .5) / 10; o = drej([(0, .012), (.012, .012), (.03, .02), (.034, .0)], s, 32); o.location = (.70 * math.cos(v), .70 * math.sin(v), -.31)
    for v in (40, 140, 220, 320): v = math.radians(v); o = drej([(0, .13), (.02, .13), (.035, .12), (.04, .09)], s, 32); o.location = (.94 * math.cos(v), .94 * math.sin(v), 0)
def t_and(): model('rubber_duck_toy', rot=(-.80, 0, 0))
def t_ring():
    global SIDER; SIDER = True; g = mat(r=.09, **GULD); drej([(.80, 0), (.785, .05), (.785, .30), (.80, .35), (.86, .38), (.94, .38), (.985, .35), (1., .28), (1., .07), (.985, 0)], g, 256, luk=True)
def _treo(b): m = tex(mat((.95, .95, .94), .75), 'treo_' + b); bule(mat(), 1); drej([(0, .32), (.84, .32), (.90, .315), (.97, .27), (1., .22), (1., .05), (.97, 0)], m, R=.98)
for _b in 'TREO': exec(f"def t_treo_{_b}(): _treo('{_b}')")
def _kap(n): drej([(0, .24), (.60, .24), (.78, .235), (.86, .20), (.92, .13), (.965, .05), (1., 0)], tex(mat(r=.26, metal=.1, Coat_Weight=.5), n), 21 * 16, R=.98, f=lambda r, a, z: (r * (1 + (.035 * math.cos(21 * a) - .035) * max(0, (r - .84) / .16)), z + .03 * math.cos(21 * a) * max(0, (r - .84) / .16)))
def t_kap_like(): _kap('kap_like')
def t_kap_foelg(): _kap('kap_foelg')
def t_kap_skriv(): _kap('kap_skriv')
def t_faelg():
    global SIDER; SIDER = True; import skia, maerker; d = mat((.013, .013, .015), .7); bule(d, 90, .3, .004)
    drej([(.80, .16), (.815, .22), (.86, .27), (.93, .28), (.975, .25), (1., .16), (1., 0)], d, 360, f=lambda r, a, z: (r, z + (.006 * math.sin(a * 90) if .87 < r < .95 else 0))); k = mat(r=.07, **KROM); drej([(.70, .02), (.735, .10), (.75, .19), (.785, .22), (.80, .20), (.80, .10)], k, 256); drej([(.70, .02), (.68, -.35), (.60, -.45)], mat((.10, .10, .11), .35, 1.)); drej([(0, -.40), (.70, -.40)], mat((.01, .01, .012), .8)); drej([(.10, -.18), (.52, -.18), (.56, -.21)], mat((.35, .35, .36), .35, 1.))
    for i in range(7):
        for s_ in (-1, 1):
            a = 2 * pi * i / 7 + pi / 2; p0 = Vector((.12 * math.cos(a + s_ * .55), .12 * math.sin(a + s_ * .55), .10)); p1 = Vector((.735 * math.cos(a + s_ * .155), .735 * math.sin(a + s_ * .155), .13)); q = p1 - p0; o = kasse(*((p0 + p1) / 2), q.length, .062, .12, k, math.atan2(q.y, q.x), .024)
    drej([(0, .19), (.15, .19), (.175, .18), (.20, .14), (.205, .05)], k, 96); s = skia.Surface(1024, 1024); c = s.getCanvas(); c.clear(0xFF0B0C0E); maerker.logo(c, 'cadillac', 512, 512, 800, farve='#F2F2EE', skygge=None); s.makeImageSnapshot().save(TX + 'cad.png', skia.kPNG); o = drej([(0, .197), (.148, .193)], tex(mat(r=.25), 'cad'), 96, R=.148)
def t_disko():
    global KUGLE; KUGLE = True
    nb, m = 26, mat((.90, .91, .93), .03, 1.); vs, fs = [], []; g = np.random.default_rng(5)
    for i in range(nb):
        v0, v1 = -pi / 2 + pi * (i + .06) / nb, -pi / 2 + pi * (i + .94) / nb; n = max(3, int(round(2 * nb * math.cos((v0 + v1) / 2)))); n += (-n) % 4
        for j in range(n):
            a0, a1 = 2 * pi * (j + .05) / n, 2 * pi * (j + .95) / n; q = len(vs); sk = 1 + g.normal(0, .003, 4); vs += [(math.cos(v) * math.cos(a) * s, math.sin(v) * s, math.cos(v) * math.sin(a) * s) for (v, a), s in zip(((v0, a0), (v0, a1), (v1, a1), (v1, a0)), sk)]; fs.append((q + 3, q + 2, q + 1, q))
    me = bpy.data.meshes.new('k'); me.from_pydata(vs, [], fs); o = ob('kugle', me); me.materials.append(m); bpy.ops.mesh.primitive_uv_sphere_add(radius=.985, segments=64, ring_count=32); bpy.context.object.data.materials.append(mat((.02, .02, .025), .6))
def t_vaekkeur(): model('alarm_clock_01', rot=(-pi / 2, 0, 0))
def t_lommeur(): model('vintage_pocket_watch', rot=(-pi / 2, 0, 0))
def t_hat_fest():
    """festhatten set forfra: kegle med prikker og en kvast"""
    n, h = 200, 1.7; vs = [(0, .95, 0)]; m = mat((.012, .06, .30), .45); y = mat((.95, .62, .02), .5)
    drej([(0, 1.62), (.62, 0.), (.60, 0)], m).rotation_euler = (-pi / 2, 0, 0); bpy.context.view_layer.update(); o = bpy.data.objects['d']; o.location = (0, -.75, 0); g = np.random.default_rng(3)
    for z, k, f in ((.18, 11, 0), (.48, 9, .5), (.78, 7, 0), (1.06, 5, .5), (1.32, 3, 0)):
        for j in range(k): a = 2 * pi * (j + f) / k; r = .62 * (1 - z / 1.62); bpy.ops.mesh.primitive_uv_sphere_add(radius=.062, location=(r * math.cos(a), z - .75, r * math.sin(a))); q = bpy.context.object; q.data.materials.append(y); q.scale = (1, 1, .5 if abs(math.sin(a)) > .5 else 1)
    cu = bpy.data.curves.new('k', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .009
    for i in range(420): d = Vector(g.normal(0, 1, 3)).normalized(); s = cu.splines.new('POLY'); s.points.add(1); s.points[0].co = (0, .87, 0, 1); s.points[1].co = (*(Vector((0, .87, 0)) + d * g.uniform(.17, .24)), 1)
    ob('k', cu); cu.materials.append(y)
def _blomst(R, lagene, fv, midt, seed, kr=.10):
    """en kurvblomst set oppefra: kronblade i lag (antal, længde, bredde, løft) og en midte af små rørblomster. Returnerer mesh-objekter samlet på en tom"""
    g = np.random.default_rng(seed); rod = bpy.data.objects.new('bl', None); sc.collection.objects.link(rod); vs, fs, uv = [], [], []; nu, nv = 14, 7
    for k, (n, L, b, op) in enumerate(lagene):
        for i in range(n):
            a = 2 * pi * (i + .5 * (k % 2)) / n + g.normal(0, .05); l = L * g.uniform(.93, 1.03); w = b * g.uniform(.9, 1.08); vr = g.normal(0, .10); hg = g.normal(0, .02); q0 = len(vs)
            for u in range(nu):
                s_ = u / (nu - 1); br = w * (math.sin(pi * min(1, .12 + s_ * .80)) ** .62) * (1 - .86 * max(0, s_ - .90) / .10 * .55); r = .10 + (l - .10) * s_; z = op * math.sin(s_ * 1.7) - .26 * s_ ** 2.4 * l + hg * s_
                for v in range(nv): t = v / (nv - 1) * 2 - 1; x, y = r, t * br; zz = z + .030 * abs(t) ** 1.6 + .010 * math.cos(t * 7) + vr * t * br * .6; ca_, sa_ = math.cos(a), math.sin(a); vs.append((R * (x * ca_ - y * sa_), R * (x * sa_ + y * ca_), R * zz)); uv.append(s_)
            for u in range(nu - 1):
                for v in range(nv - 1): p = q0 + u * nv + v; fs.append((p, p + 1, p + nv + 1, p + nv))
    me = bpy.data.meshes.new('kr'); me.from_pydata(vs, [], fs); o = ob('kr', me); me.shade_smooth(); at = me.color_attributes.new('f', 'FLOAT_COLOR', 'POINT'); f0, f1 = np.float32(fv[0]), np.float32(fv[1]); c = np.array([(*(f0 * (1 - q) + f1 * q), 1) for q in uv], np.float32); at.data.foreach_set('color', c.ravel()); m = mat(r=.55, Subsurface_Weight=.0); t = m.node_tree; q = t.nodes.new('ShaderNodeVertexColor'); q.layer_name = 'f'; t.links.new(q.outputs[0], t.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m); o.parent = rod
    vs, fs = [], []; n = 260; mm = mat(midt, .7)
    for i in range(n):
        r = math.sqrt((i + .5) / n) * .21; a = i * 2.399963; x, y = r * math.cos(a), r * math.sin(a); z = .11 - 1.2 * r * r + .012 * (i % 2); e = .0105; q0 = len(vs); vs += [(R * (x + e * dx), R * (y + e * dy), R * (z + dz)) for dx, dy, dz in ((-1, -1, -.04), (1, -1, -.04), (1, 1, -.04), (-1, 1, -.04), (0, 0, .016))]; fs += [(q0, q0 + 1, q0 + 4), (q0 + 1, q0 + 2, q0 + 4), (q0 + 2, q0 + 3, q0 + 4), (q0 + 3, q0, q0 + 4)]
    me = bpy.data.meshes.new('mi'); me.from_pydata(vs, [], fs); o = ob('mi', me); me.materials.append(mm); o.parent = rod; bpy.ops.mesh.primitive_uv_sphere_add(radius=R * .205, segments=32, ring_count=16); o = bpy.context.object; o.scale = (1, 1, .42); o.data.materials.append(mat(tuple(v * .5 for v in midt), .8)); o.parent = rod; return rod
def t_buket():
    """en buket set oppefra: gule og hvide gerbera og kornblå asters i en kuppel, grønne blade og en krave af papir"""
    g = np.random.default_rng(6); GU = ((.86, .30, .005), (.95, .56, .015)); HV = ((.80, .74, .52), (.93, .92, .88)); BL = ((.02, .05, .42), (.045, .13, .72)); ST = [(17, 1., .150, .10), (17, .84, .135, .17), (13, .62, .11, .24)]; TA = [(30, 1., .075, .08), (28, .84, .07, .18), (24, .66, .06, .28), (16, .46, .05, .34)]
    def saet_(rod, R, v, z, ti): a = math.radians(v); rod.location = (R * math.cos(a), R * math.sin(a), z); rod.rotation_euler = (Matrix.Rotation(a, 4, 'Z') @ Matrix.Rotation(ti, 4, 'Y') @ Matrix.Rotation(g.random() * 6.28, 4, 'Z')).to_euler()
    saet_(_blomst(.34, ST, GU, (.16, .06, .01), 1), 0, 0, .50, 0.)
    for i in range(6): saet_(_blomst(.29, ST if i % 2 else TA, HV if i % 2 else BL, (.55, .30, .02) if i % 2 else (.60, .36, .03), 10 + i), .43, 60 * i + 8, .40, .30)
    for i in range(11): saet_(_blomst(.225, (ST, TA, ST)[i % 3], (GU, BL, HV)[i % 3], ((.16, .06, .01), (.6, .36, .03), (.55, .30, .02))[i % 3], 30 + i), .735, 360 / 11 * i, .22, .52)
    gr = mat((.045, .115, .03), .5); bule(gr, 30, .3, .01)
    for i in range(46):          # blade mellem og under blomsterne
        a = 2 * pi * i / 46 + g.normal(0, .1); R = g.uniform(.30, .74); L = g.uniform(.26, .36); vs, fs = [], []
        for u in range(10): s_ = u / 9; b = .055 * math.sin(pi * min(1, .06 + s_ * .94)) ** .8; [vs.append((L * s_, t * b, .04 * abs(t) + .05 * math.sin(s_ * 2) - .10 * s_ * s_)) for t in (-1, 0, 1)]
        for u in range(9): [fs.append((u * 3 + v, u * 3 + v + 1, u * 3 + v + 4, u * 3 + v + 3)) for v in (0, 1)]
        me = bpy.data.meshes.new('b'); me.from_pydata(vs, [], fs); o = ob('b', me); me.shade_smooth(); me.materials.append(gr); o.location = (R * math.cos(a), R * math.sin(a), .20 - .16 * R); o.rotation_euler = (0, .1, a + g.normal(0, .3))
    pa = mat((.90, .88, .82), .8); bule(pa, 120, .15, .004); drej([(.52, -.10), (.70, .02), (.86, .10), (.965, .13)], pa, 720, f=lambda r, a, z: (r * (1 + .035 * math.sin(9 * a + 1) * max(0, (r - .6) / .36)), z + .05 * math.sin(9 * a + 2.2) * max(0, (r - .6) / .36) + .018 * math.sin(31 * a) * max(0, (r - .6) / .36))); drej([(0, -.12), (.62, -.08)], mat((.01, .02, .01), .9))
globals()['t_' + NAVN]()
# ---------------------------------------------------------------- lyset
def verden(til):
    w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); u = t.nodes.new('ShaderNodeOutputWorld'); b = t.nodes.new('ShaderNodeBackground'); t.links.new(b.outputs[0], u.inputs[0]); b.inputs[1].default_value = .55 if til else 0
    if til: e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(R_ + '/hent/h/spiaggia_di_mondello.hdr'); mp = t.nodes.new('ShaderNodeMapping'); tc = t.nodes.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value = (math.radians(38), 0, math.radians(20)); t.links.new(tc.outputs['Generated'], mp.inputs['Vector']); t.links.new(mp.outputs[0], e.inputs['Vector']); cl = t.nodes.new('ShaderNodeMix'); cl.data_type = 'RGBA'; cl.blend_type = 'DARKEN'; cl.inputs['Factor'].default_value = 1.; cl.inputs[7].default_value = (6, 6, 6, 1); hs = t.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .42; hs.inputs['Value'].default_value = 1.25; t.links.new(e.outputs[0], cl.inputs[6]); t.links.new(cl.outputs[2], hs.inputs['Color']); t.links.new(hs.outputs[0], b.inputs[0])
sl = bpy.data.lights.new('sol', 'SUN'); sl.energy = 3.4; sl.angle = math.radians(1.6); sl.color = (1., .955, .87); so = bpy.data.objects.new('sol', sl); sc.collection.objects.link(so)
def foto(sol, vinkel=0.):
    verden(not sol); sl.energy = 3.4 if sol else 0; d = Vector((-.62, .60, .78)); d.rotate(Euler((0, 0, vinkel))); so.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); f = f'{R_}/st/_{NAVN}_{os.getpid()}.exr'; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'; sc.render.filepath = f; bpy.ops.render.render(write_still=True)
    I = bpy.data.images.load(f); q = np.empty(PX * PX * 4, np.float32); I.pixels.foreach_get(q); bpy.data.images.remove(I); os.remove(f); return q.reshape(PX, PX, 4)[::-1]
os.makedirs(R_ + '/st', exist_ok=True); U = {}
if NAVN == 'disko':          # seks billeder af et tern: kuglen kan dreje i ring
    S_, H_ = [], []
    for k in range(5): bpy.data.objects['kugle'].rotation_euler[1] = 2 * pi / 52 * k / 5; bpy.context.view_layer.update(); H_.append(foto(False))
    U = dict(him=np.stack(H_)[..., :3].astype(np.float16), a=H_[0][..., 3].astype(np.float16))
else:
    h = foto(False); S_ = [foto(True, v) for v in ([0, pi / 2, pi, 3 * pi / 2] if SIDER else [0])]; U = dict(him=h[..., :3].astype(np.float16), sol=np.stack(S_)[..., :3].astype(np.float16), a=np.clip(h[..., 3], 0, 1).astype(np.float16))
np.savez(f'{R_}/st/{NAVN}.npz', **U)
import cv2; g = (U['sol'][0] if 'sol' in U else 0) + (U['him'] if U['him'].ndim == 3 else U['him'][0]).astype(np.float32); a = U['a'][..., None].astype(np.float32); g = g + (1 - a) * np.float32((.30, .32, .36)); g = np.clip(g / (1 + .25 * g), 0, 1) ** (1 / 2.2); cv2.imwrite(f'{R_}/st/{NAVN}.jpg', (cv2.resize(g, (550, 550), interpolation=cv2.INTER_AREA)[..., ::-1] * 255).astype(np.uint8)); print('FAERDIG', NAVN, round(time.time() - t0, 1), flush=True)
