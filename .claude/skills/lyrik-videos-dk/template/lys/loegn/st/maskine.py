"""LØGNEDETEKTOREN set lige oppefra (Blender 4.5, Cycles). 1 enhed = 100 px i planen. Planens y går nedad, Blenders y opad: Y = -y/100.
  bl/bin/python maskine.py panel lampe|himmel|logn|sandt|sport|comfort|maske [skala] [prøver]     -> ../ud/panel_<lys>.npy   (lineært lys, planen X0..X1, Y0..Y1)
  bl/bin/python maskine.py pen | knapper ...
Et hvidt papir ligger under det hele, så lyset og skyggerne på papiret er med i billedet."""
import bpy, sys, os, math, random, numpy as np
from mathutils import Vector
X0, X1, Y0, Y1 = -90, 1170, -60, 2160; HER = os.path.dirname(os.path.abspath(__file__)); UD = os.path.join(HER, '..', 'ud'); HENT = os.path.join(HER, '..', '..', 'hent', 't'); FONT = os.path.join(HER, '..', '..', 'font')
A = sys.argv[1:]; HVAD, LYS = A[0], A[1] if A[0] == 'panel' else '-'; SK = float(A[2]) if len(A) > 2 else 1.; SP = int(A[3]) if len(A) > 3 else 48
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.view_settings.view_transform = 'Raw'; sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('TR', '4')); sc.cycles.sample_clamp_indirect = 4
W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True; BG = W.node_tree.nodes['Background']
def mat(navn, farve, ru=.5, metal=0., bump=None, emit=None, coat=0., alpha=None):
    m = bpy.data.materials.new(navn); m.use_nodes = True; T = m.node_tree; b = T.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*farve, 1); b.inputs['Roughness'].default_value = ru; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    if bump:
        skala, styrke, slags = bump; n = T.nodes.new('ShaderNodeTexVoronoi' if slags == 'v' else 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = skala; co = T.nodes.new('ShaderNodeTexCoord'); T.links.new(co.outputs['Object'], n.inputs['Vector'])
        if slags == 'v': n.feature = 'SMOOTH_F1'; n.inputs['Smoothness'].default_value = .6
        else: n.inputs['Detail'].default_value = 6
        if slags == 's':                                                 # børstet på langs
            mp = T.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.04, 1, 1); T.links.new(co.outputs['Object'], mp.inputs['Vector']); T.links.new(mp.outputs[0], n.inputs['Vector'])
        bu = T.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = styrke; bu.inputs['Distance'].default_value = .02; T.links.new(n.outputs[0], bu.inputs['Height']); T.links.new(bu.outputs[0], b.inputs['Normal'])
    if emit: b.inputs['Emission Color'].default_value = (*emit[0], 1); b.inputs['Emission Strength'].default_value = emit[1]
    return m
def billedmat(navn, fil, ru, nor=None, skala=1., rough=None, moerk=1.):
    m = mat(navn, (1, 1, 1), ru); T = m.node_tree; b = T.nodes['Principled BSDF']; co = T.nodes.new('ShaderNodeTexCoord'); mp = T.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (skala,) * 3; T.links.new(co.outputs['Object'], mp.inputs[0])
    def t(f, data): n = T.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(f); n.projection = 'FLAT'; n.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; T.links.new(mp.outputs[0], n.inputs[0]); return n
    d = t(fil, False); h = T.nodes.new('ShaderNodeMix'); h.data_type = 'RGBA'; h.blend_type = 'MULTIPLY'; h.inputs[0].default_value = 1; h.inputs[7].default_value = (moerk, moerk, moerk, 1); T.links.new(d.outputs[0], h.inputs[6]); T.links.new(h.outputs[2], b.inputs['Base Color'])
    if nor: n = t(nor, True); nm = T.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value = .8; T.links.new(n.outputs[0], nm.inputs[1]); T.links.new(nm.outputs[0], b.inputs['Normal'])
    if rough: r = t(rough, True); T.links.new(r.outputs[0], b.inputs['Roughness'])
    return m
def saet(o, m, navn=None):
    o.data.materials.clear(); o.data.materials.append(m)
    if navn: o.name = navn
    return o
def kasse(x0, y0, x1, y1, z0, z1, m, rund=.06, seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 200, -(y0 + y1) / 200, (z0 + z1) / 2)); o = bpy.context.object; o.scale = (abs(x1 - x0) / 100, abs(y1 - y0) / 100, z1 - z0); bpy.ops.object.transform_apply(scale=True, location=False)
    if rund: b = o.modifiers.new('b', 'BEVEL'); b.width = rund; b.segments = seg; b.limit_method = 'ANGLE'; bpy.ops.object.shade_smooth()
    return saet(o, m)
def cyl(x, y, r, z0, z1, m, rund=.03, n=64, r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=r / 100, radius2=(r2 if r2 is not None else r) / 100, depth=z1 - z0, location=(x / 100, -y / 100, (z0 + z1) / 2)); o = bpy.context.object
    if rund: b = o.modifiers.new('b', 'BEVEL'); b.width = rund; b.segments = 4; b.limit_method = 'ANGLE'
    bpy.ops.object.shade_smooth(); return saet(o, m)
def kugle(x, y, r, z, m, fl=1.):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r / 100, location=(x / 100, -y / 100, z)); o = bpy.context.object; o.scale.z = fl; bpy.ops.object.shade_smooth(); return saet(o, m)
def tekst(s, x, y, h, z, m, font='bebas', ud=.006, dreje=0., midt=True):
    f = bpy.data.curves.new('t', 'FONT'); f.body = s; f.font = bpy.data.fonts.load(os.path.join(TTF, font + '.ttf')); f.size = h / 72; f.extrude = ud; f.align_x = 'CENTER' if midt else 'LEFT'; f.align_y = 'CENTER'; o = bpy.data.objects.new('t', f); sc.collection.objects.link(o); o.location = (x / 100, -y / 100, z); o.rotation_euler.z = math.radians(dreje); f.materials.append(m); return o
def dymo(s, x, y, h, z, dreje=0., farve=(.012, .012, .014)):
    """prægetape: hvide, hævede bogstaver på en blank plaststrimmel"""
    m = mat('dymo', farve, .22, coat=.4); hv = mat('dymohvid', (.75, .74, .70), .5); t = tekst(s, x, y + h * .03, h * .74, z + .012, hv, 'dymo', .010, dreje); bpy.context.view_layer.update(); b = t.dimensions.x * 100; k = kasse(x - b / 2 - h * .45, y - h / 2, x + b / 2 + h * .45, y + h / 2, z, z + .018, m, .006, 2); k.rotation_euler.z = math.radians(dreje); return k
TTF = os.path.join(HER, 'ttf')
# ---------------------------------------------------------------- materialer
LAK = mat('lak', (.018, .021, .016), .42, bump=(34, .55, 'v'), coat=.15); STAAL = mat('staal', (.62, .60, .56), .28, 1., bump=(60, .25, 's')); MOERK = mat('moerk', (.05, .05, .05), .35, 1.); MESSING = mat('messing', (.70, .47, .20), .30, 1., bump=(50, .15, 's')); SORT = mat('sort', (.010, .010, .010), .5); BAKELIT = mat('bakelit', (.02, .018, .016), .18, coat=.6); CREME = mat('creme', (.72, .66, .52), .38, coat=.3); PAPIR = mat('papir', (.8, .8, .8), .95)
VIS = []                                                               # det, der er med i billedet
EM = {k: 0. for k in ('logn', 'sandt', 'sport', 'comfort')}
if LYS in EM: EM[LYS] = 1.
def skrue(x, y, r=13, z=.45, v=None):
    cyl(x, y, r * 1.45, z, z + .015, MOERK, .004); o = cyl(x, y, r, z, z + .06, STAAL, .02); s = kasse(-r * .9, -1.6, r * .9, 1.6, z + .035, z + .075, SORT, 0); s.location.x = x / 100; s.location.y = -y / 100; s.rotation_euler.z = random.random() * 3.14 if v is None else v
def pere(x, y, r, navn, farve, styrke):
    """signallampe: messingring, glaskuppel med riller, og en pære bagved"""
    cyl(x, y, r * 1.36, .45, .56, MESSING, .04, 96); cyl(x, y, r * 1.12, .56, .62, MOERK, .02, 96); on = EM[navn]
    g = mat('g' + navn, farve, .16, coat=1., bump=(9, .5, 'n'), emit=(farve, 26 * styrke * on) if on else None); kugle(x, y, r, .60, g, .52)
    if on: L = bpy.data.lights.new('l' + navn, 'POINT'); L.energy = 95 * styrke; L.color = farve; L.shadow_soft_size = r / 100; o = bpy.data.objects.new('l' + navn, L); sc.collection.objects.link(o); o.location = (x / 100, -y / 100, 1.5); o.visible_camera = False
def knap(x, y, navn, farve):
    b, h = 104, 62; kasse(x - b - 10, y - h - 10, x + b + 10, y + h + 10, .40, .50, MOERK, .03); on = EM[navn]
    if HVAD == 'panel' and os.environ.get('TRYK') == navn: z1 = .53
    else: z1 = .74
    kasse(x - b, y - h, x + b, y + h, .42, z1, BAKELIT, .07, 6); m = mat('k' + navn, (.6, .56, .46) if not on else farve, .4, emit=(farve, 9. * on) if on else None); tekst(navn.upper(), x, y + 2, 58, z1 + .002, m, 'barlow', .004)
    d = mat('d' + navn, farve if on else tuple(v * .18 for v in farve), .2, coat=1, emit=(farve, 40.) if on else None); kugle(x, y - h - 34, 13, .50, d, .6); cyl(x, y - h - 34, 18, .44, .50, MESSING, .02)
    if on: L = bpy.data.lights.new('l', 'POINT'); L.energy = 26; L.color = farve; L.shadow_soft_size = .3; o = bpy.data.objects.new('l', L); sc.collection.objects.link(o); o.location = (x / 100, -(y - h - 20) / 100, 1.2)
def panel():
    bpy.ops.mesh.primitive_plane_add(size=1, location=(5.4, -5, 0)); p = bpy.context.object; p.scale = (9.8, 40, 1); saet(p, PAPIR); p.name = 'papir'
    bpy.ops.mesh.primitive_plane_add(size=40, location=(5.4, -10, -.03)); saet(bpy.context.object, billedmat('bord', os.path.join(HENT, 'bord_diff.jpg'), .45, os.path.join(HENT, 'bord_nor.jpg'), .115, os.path.join(HENT, 'bord_rough.jpg'), .62))
    kasse(-260, 1278, 1340, 2300, -.02, .45, LAK, .10, 6); kasse(-260, 1262, 1340, 1296, .10, .34, STAAL, .05)                               # huset og kanten, papiret kommer ud under
    for x in np.arange(61, 1022, 8.72): o = cyl(x, 1240, 1.3, 0, 1, STAAL, 0, 8); o.scale.z = .62; o.rotation_euler.x = math.radians(68); o.location = (x / 100, -12.36, .20); saet(o, MOERK); c = kasse(x - 2.4, 1250, x + 2.4, 1268, .16, .30, MESSING, .008, 2)       # kammen: 111 fine nåle
    kasse(-260, 1316, 1340, 1334, .45, .56, STAAL, .02); kasse(-260, 1362, 1340, 1380, .45, .56, STAAL, .02); kasse(-260, 1334, 1340, 1362, .30, .455, SORT, 0)                                                                              # skinnen, pennene kører på
    pere(170, 1560, 62, 'sandt', (1., .80, .48), 1.); pere(910, 1560, 62, 'logn', (1., .035, .012), 1.25); dymo('SANDT', 170, 1684, 40, .455, -1.5); dymo('LØGN', 910, 1684, 40, .455, 2.)
    knap(392, 1600, 'comfort', (.35, .75, 1.)); knap(688, 1600, 'sport', (1., .16, .02))
    for x in (30, 1050): skrue(x, 1432); skrue(x, 1935)
    cyl(540, 1930, 118, .45, .52, MOERK, .02, 96); cyl(540, 1930, 92, .5, .92, BAKELIT, .08, 96, 84); kasse(537, 1846, 543, 1906, .90, .935, CREME, .01)
    hv = mat('hv', (.62, .58, .48), .5); [kasse(-1.5, -14 if i % 5 else -20, 1.5, 0, .452, .456, hv, 0) and None for i in ()]
    for i in range(41):
        v = math.radians(-135 + i * 6.75); l = 24 if i % 5 == 0 else 13; r = 138 + l / 2; o = kasse(-1.4, -l / 2, 1.4, l / 2, .451, .456, hv, 0); o.location.x = (540 + r * math.sin(v)) / 100; o.location.y = -(1930 - r * math.cos(v)) / 100; o.rotation_euler.z = -v
    tekst('PULS', 300, 1950, 34, .452, hv, 'barlow', .002); tekst('LØGNEDETEKTOR', 540, 1724, 34, .452, hv, 'barlow', .002); tekst('MODEL 7', 785, 1950, 34, .452, hv, 'barlow', .002)
def lys(hvad):
    BG.inputs[1].default_value = 0.
    if hvad == 'lampe':                                                  # skrivebordslampen: varm, tæt på, oppe til venstre. Skyggerne falder ned mod højre
        L = bpy.data.lights.new('a', 'AREA'); L.shape = 'DISK'; L.size = 1.3; L.energy = 1750; L.color = (1., .83, .60); L.spread = math.radians(118); o = bpy.data.objects.new('a', L); sc.collection.objects.link(o); o.location = (.6, -1.6, 10.5); o.rotation_euler = (Vector((5.6, -7.6, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler()
    elif hvad == 'skraa':                                                # lampen lagt ned ved siden af papiret: strejflys fra venstre
        L = bpy.data.lights.new('a', 'AREA'); L.shape = 'DISK'; L.size = .8; L.energy = 1500; L.color = (1., .83, .60); o = bpy.data.objects.new('a', L); sc.collection.objects.link(o); o.location = (-5.5, -5., 3.2); o.rotation_euler = (Vector((7., -8., 0)) - o.location).to_track_quat('-Z', 'Y').to_euler()
    elif hvad == 'himmel': BG.inputs[0].default_value = (.62, .76, 1., 1); BG.inputs[1].default_value = 1.
def kamera(x0, y0, x1, y1, sk):
    c = bpy.data.cameras.new('k'); c.type = 'ORTHO'; b, h = (x1 - x0) / 100, (y1 - y0) / 100; c.ortho_scale = max(b, h); o = bpy.data.objects.new('k', c); sc.collection.objects.link(o); o.location = ((x0 + x1) / 200, -(y0 + y1) / 200, 30); sc.camera = o; sc.render.resolution_x = int(round((x1 - x0) * sk)); sc.render.resolution_y = int(round((y1 - y0) * sk)); sc.render.resolution_percentage = 100
def tag(navn):
    r = sc.render; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGBA'; f = os.path.join(UD, navn + '.exr'); r.filepath = f; bpy.ops.render.render(write_still=True); q = bpy.data.images.load(f); q.colorspace_settings.name = 'Non-Color'; w, h = q.size; a = np.empty(w * h * 4, np.float32); q.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1]; np.save(os.path.join(UD, navn + '.npy'), a.astype(np.float16)); os.remove(f); print(navn, a.shape, 'middel', a[..., :3].mean((0, 1)), 'top', a[..., :3].max())
random.seed(4)
if HVAD == 'panel':
    panel()
    if LYS == 'maske':                                                   # alt andet end papir og bord = 1
        hv = mat('e', (0, 0, 0), 1, emit=((1, 1, 1), 1)); so = mat('s', (0, 0, 0), 1)
        for o in sc.objects:
            if o.type in ('MESH', 'FONT'): o.data.materials.clear(); o.data.materials.append(so if o.name.startswith(('papir', 'Plane')) else hv)
        sc.cycles.samples = 24; sc.cycles.use_denoising = False
    else: lys(LYS)
    U = os.environ.get('UDSNIT', 'alt'); kamera(*dict(alt=(X0, Y0, X1, Y1), hus=(X0, 1190, X1, 2160), knapper=(270, 1470, 810, 1700))[U], SK); tag('%s_%s%s' % (U, LYS, os.environ.get('TRYK', '') and '_tryk_' + os.environ['TRYK']))
if HVAD == 'pen':
    navn, bl = A[1], A[4]                                                # HAM / HENDE / DIG, lys
    f = dict(HAM=(.012, .012, .014), HENDE=(.62, .075, .02), DIG=(.42, .40, .34))[navn]; sc.render.film_transparent = True; arm = os.environ.get('DEL') == 'arm'
    sm = mat('blaek', f, .2, coat=.7)
    if arm:                                                              # armen for sig: drejer om (0,0), spidsen i (0,-150)
        kasse(-5, -118, 5, 12, .62, .70, STAAL, .02, 3); kasse(-9, -126, 9, -84, .56, .76, sm, .06, 5); cyl(0, -10, 15, .60, .80, MESSING, .03); cyl(0, -10, 6, .80, .86, MOERK, .01)
        o = cyl(0, 0, 5.4, 0, .34, STAAL, 0, 24, 1.1); o.rotation_euler.x = math.radians(90); o.location = (0, 1.42, .40); o = cyl(0, 0, 1.6, 0, .30, STAAL, 0, 12, .9); o.rotation_euler.x = math.radians(62); o.location = (0, 1.52, .20)
        kamera(-60, -190, 60, 50, SK)
    else:                                                                # slæden med navnet
        kasse(-62, -36, 62, 44, .57, .78, LAK, .08, 6); dymo(navn, 0, 22, 27, .785); cyl(0, -10, 21, .78, .84, MESSING, .02); [skrue(x, -18, 5.5, .78) for x in (-47, 47)]
        kamera(-90, -70, 90, 80, SK)
    lys(bl)
    if bl == 'himmel': pass
    else:
        for o in sc.objects:
            if o.type == 'LIGHT': o.location.x -= 5.; o.location.y += 13; o.data.energy *= 1.
    tag('pen_%s_%s_%s' % (navn, 'arm' if arm else 'slaede', bl))
