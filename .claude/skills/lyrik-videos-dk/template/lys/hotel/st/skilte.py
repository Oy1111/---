"""skiltene paa hotellet og gadelygten, taget lige forfra (Cycles):  python3 skilte.py MAPPE FONTMAPPE tag|hotel|lygte
Giver NAVN_ude.png (lys fra himlen og gaden), NAVN_on.png (kun skiltets eget lys). RGBA, 16 bit, lineaert"""
import bpy, sys, math, os, cv2, numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFont
from mathutils import Vector
UD, TTF, HV = sys.argv[1:4]; KUN = sys.argv[4:]; TR = int(os.environ.get('TR', '2'))
def nul(b, h, sam=64):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = sam; s.cycles.use_denoising = True; s.render.resolution_x, s.render.resolution_y = b, h; s.view_settings.view_transform = 'Raw'; s.render.film_transparent = True; q = s.render.image_settings; q.file_format = 'PNG'; q.color_mode = 'RGBA'; q.color_depth = '16'; s.render.threads_mode = 'FIXED'; s.render.threads = TR
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0; return s
def mat(n, f, ru=.6, met=0., em=0.):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*f, 1); b.inputs['Roughness'].default_value = ru; b.inputs['Metallic'].default_value = met; m['em'] = em
    b.inputs['Emission Color'].default_value = (1, 1, 1, 1) if n != 'roer' else (1, .93, .85, 1); b.inputs['Emission Strength'].default_value = 0; return m
def kasse(x0, x1, y0, y1, z0, z1, m, bev=.01):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)); o = bpy.context.object; o.scale = (x1 - x0, y1 - y0, z1 - z0); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
    if bev: q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 2
    return o
def roer(p, r, m):
    c = bpy.data.curves.new('r', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; s = c.splines.new('POLY'); s.points.add(len(p) - 1)
    for a, q in zip(s.points, p): a.co = (*q, 1)
    o = bpy.data.objects.new('r', c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); return o
def kamera(s, b, x=0, z=0): c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = b; o = bpy.data.objects.new('c', c); s.collection.objects.link(o); o.location = (x, -30, z); o.rotation_euler = (math.pi / 2, 0, 0); s.camera = o
def sol(s, vej, st, f=(1, 1, 1)): l = bpy.data.lights.new('l', 'SUN'); l.energy = st; l.color = f; l.angle = .3; o = bpy.data.objects.new('sol', l); s.collection.objects.link(o); o.rotation_euler = Vector([-v for v in vej]).to_track_quat('-Z', 'Y').to_euler()
def omrids(ttf, ch, ind, px=700):
    """bogstavets inderside som linjer, `ind` (del af hoejden) inde: afstanden til kanten maales, saa roerene aldrig faar pigge i hjoernerne"""
    F = ImageFont.truetype(ttf, px); x0, y0, x1, y1 = F.getbbox(ch); I = Image.new('L', (x1 - x0 + 40, y1 - y0 + 40)); ImageDraw.Draw(I).text((20 - x0, 20 - y0), ch, 255, font=F); G = np.array(I); H = y1 - y0; B = x1 - x0
    if ind > 0: G = np.where(cv2.GaussianBlur(cv2.distanceTransform((G > 127).astype(np.uint8), 2, 5), (0, 0), 4) > ind * H, 255, 0).astype(np.uint8)
    K, _ = cv2.findContours(G, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); U = []
    for k in K:
        k = k[:, 0].astype(float)
        if len(k) < .22 * H: continue
        n = max(12, int(len(k) / (.022 * H))) if ind > 0 else len(k)
        if ind > 0: k = np.stack([ndimage.gaussian_filter1d(k[:, i], .008 * H, mode='wrap') for i in (0, 1)], 1); k = k[(np.arange(n) * len(k) / n).astype(int)]
        else: k = cv2.approxPolyDP(k.astype(np.float32)[:, None], .8, True)[:, 0].astype(float)
        U.append(((k[:, 0] - 20 - B / 2) / H, (H / 2 - (k[:, 1] - 20)) / H))
    return U, B / H
def kurve(U, x, y, z, h, sx, r, m, ext=0, fyld='NONE'):
    c = bpy.data.curves.new('k', 'CURVE'); c.dimensions = '3D' if fyld == 'NONE' else '2D'; c.fill_mode = 'FULL' if fyld == 'NONE' else fyld; c.bevel_depth = r; c.bevel_resolution = 2; c.extrude = ext
    for u, v in U:
        q = c.splines.new('POLY'); q.points.add(len(u) - 1); q.use_cyclic_u = True
        for a, i, j in zip(q.points, u, v): a.co = (i * h * sx, j * h, 0, 1)
    o = bpy.data.objects.new('k', c); bpy.context.scene.collection.objects.link(o); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); c.materials.append(m); return o
def bogstav(ch, x, z, hoej, sx, M, ttf, ind=(.055, .125)):
    """et bogstav som en kasse uden front med neonroer indeni; (x, z) er midten, hoej er bogstavets rigtige hoejde"""
    d = .15 * hoej; K, b = omrids(ttf, ch, 0); kurve(K, x, d, z, hoej, sx, 0, M['bund'], .01 * hoej, 'BOTH'); kurve(K, x, d / 2, z, hoej, sx, .012 * hoej, M['kant'], d / 2)
    for i in ind: kurve(omrids(ttf, ch, i)[0], x, d * .45, z, hoej, sx, .0125 * hoej, M['roer'])
    return b * hoej * sx
def tag(s, n, lys=(('ude', 0), ('on', 1))):
    for nv, k in lys:
        if KUN and nv not in KUN: continue
        for m in bpy.data.materials: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = m['em'] * k
        for o in bpy.data.objects:
            if o.type == 'LIGHT' and o.name.startswith('sol'): o.hide_render = bool(k)
        s.world.node_tree.nodes['Background'].inputs[1].default_value = .35 * (1 - k); s.render.filepath = f'{UD}/{n}_{nv}.png'; bpy.ops.render.render(write_still=True)
if HV == 'tag':                          # SHEN MAO paa taget: 30 x 7,5 vinduer
    s = nul(2400, 600); ttf = TTF + '/Ultra-Regular.ttf'; M = dict(bund=mat('bund', (.75, .72, .68)), kant=mat('kant', (.5, .1, .05), .4), roer=mat('roer', (1, 1, 1), em=4.2)); st = mat('staal', (.10, .10, .11), .5, .6)
    H = 3.9; W = [omrids(ttf, q, 0)[1] * H if q != ' ' else 1.3 for q in 'SHEN MAO']; lu = .16; sx = (27.6 - lu * 7 - 1.3) / (sum(W) - 1.3); x = -13.8
    for ch, b in zip('SHEN MAO', W):
        b = b * sx if ch != ' ' else b
        if ch != ' ': bogstav(ch, x + b / 2, .55, H, sx, M, ttf)
        x += b + lu
    for z in (-2.2, -1.5, 2.1): kasse(-14.2, 14.2, 1.1, 1.2, z - .06, z + .06, st)
    for i in range(15): x = -14 + 2 * i; kasse(x - .05, x + .05, 1.1, 1.2, -3.75, 2.15, st); roer([(x, 1.3, -3.75), (x + 2, 1.3, -1.5)] if i < 14 else [(x, 1.3, -3.7), (x, 1.3, -1.5)], .035, st); roer([(x, 1.0, -1.5), (x, 2.6, -3.75)], .04, st)
    kamera(s, 30); sol(s, (-.3, -.6, -.8), 1.6, (1, .75, .5)); tag(s, 'tag')
if HV == 'hotel':                        # lodret skilt: 3,68 x 18,4 vinduer
    s = nul(460, 2300); ttf = TTF + '/anton.ttf'; M = dict(bund=mat('bund', (.8, .78, .74)), kant=mat('kant', (.75, .73, .7), .4), roer=mat('roer', (1, 1, 1), em=4.2)); kr = mat('krop', (.055, .012, .012), .35); kan = mat('kan', (.6, .45, .25), .25, .9); pr = mat('paere', (1, 1, 1), em=3.)
    kasse(-1.62, 1.62, .55, 1.5, -8.8, 8.8, kr, .12); kasse(-1.74, 1.74, .8, 1.3, -8.92, 8.92, kan, .1)
    for i, ch in enumerate('HOTEL'): b = omrids(ttf, ch, 0)[1]; bogstav(ch, 0, 6.72 - 3.36 * i, 2.85, 2.0 / (b * 2.85), M, ttf, (.075,))
    for i in range(40):                  # paerer hele vejen rundt
        u = i / 40 * 2 * (2.8 + 17.1)
        x, z = (-1.4 + u, 8.55) if u < 2.8 else (1.4, 8.55 - (u - 2.8)) if u < 19.9 else (1.4 - (u - 19.9), -8.55) if u < 22.7 else (-1.4, -8.55 + (u - 22.7)); bpy.ops.mesh.primitive_uv_sphere_add(radius=.085, location=(x, .5, z), segments=16, ring_count=8); bpy.context.object.data.materials.append(pr)
    kamera(s, 18.4); sol(s, (.3, -.7, -.6), 1.4, (1, .8, .6)); tag(s, 'hotel')
if HV == 'lygte':                        # en gadelygte: 5 x 14 vinduer, foden i bunden
    s = nul(560, 1568); st = mat('staal', (.05, .055, .055), .35, .7); gl = mat('glas', (1, 1, 1), .3, em=30.); hv = mat('hv', (.7, .7, .68), .5)
    roer([(-1.2, 0, -7), (-1.2, 0, 3.6)], .13, st); roer([(-1.2, 0, -7), (-1.2, 0, -5.2)], .21, st); P = [(-1.2 + 1.9 * (1 - math.cos(a)) * .5 * 1.55, 0, 3.6 + 2.4 * math.sin(a) * .9) for a in [math.pi * i / 40 * .72 for i in range(41)]]; roer(P, .085, st); ex, _, ez = P[-1]
    bpy.ops.mesh.primitive_cone_add(radius1=.95, radius2=.13, depth=.62, location=(ex, 0, ez - .32), vertices=64); o = bpy.context.object; o.data.materials.append(st); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.62, location=(ex, 0, ez - .60)); o = bpy.context.object; o.scale = (1, 1, .42); o.data.materials.append(gl); bpy.ops.object.shade_smooth()
    kamera(s, 14, 0, 0); sol(s, (-.4, -.6, .6), .7, (.8, .9, 1)); tag(s, 'lygte'); print('LAMPE', ex, ez)
