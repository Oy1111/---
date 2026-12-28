# Plaenen, straa for straa, set lige oppefra (Blender/Cycles). Hver tilstand fotograferes en gang: sol hoejt, sol lavt, himmel, plus hvor hvert straa har rod.
# python3 graes.py TILSTAND skala samples ud   (TILSTAND: op | a | b)
import bpy, sys, numpy as np, math, os
st, skala, spp, ud = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
BPX, HPX, PXM = 1400, 2360, 982.0          # pladen i px og px pr. meter
W, H = BPX/PXM, HPX/PXM
rng = np.random.default_rng(7)
N = int(W*H*95000)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
x = rng.uniform(0, W, N); y = rng.uniform(0, H, N)
# tuer: lidt taettere og hoejere nogle steder
def bloed(x, y, f, s):
    r = np.random.default_rng(s); v = 0
    for k in range(6):
        a = r.uniform(0, 6.28); p = r.uniform(0, 6.28); g = f*r.uniform(.6, 1.6); kx = round(np.cos(a)*g*W/6.2832); ky = round(np.sin(a)*g*H/6.2832)
        v = v+np.sin(x*kx*6.2832/W+y*ky*6.2832/H+p)      # hele svingninger, saa plaenen kan fortsaette i det uendelige
    return v/2.5
tue = bloed(x, y, 38, 1)*.5+bloed(x, y, 90, 2)*.5
L = np.clip(rng.normal(.040, .008, N)*(1+.16*tue), .016, .066)
B = np.clip(rng.normal(.0033, .0007, N), .0015, .0052)
az = rng.uniform(0, 2*np.pi, N)
az = az + .5*bloed(x, y, 25, 3)
if st == 'op':
    lean = np.clip(rng.normal(.62, .28, N), .05, 1.25); krum = rng.uniform(.3, 1.3, N)
else:
    d = math.radians(62 if st == 'a' else 248)
    az = d+rng.normal(0, .42, N)+.35*bloed(x, y, 30, 4)
    lean = np.clip(rng.normal(1.22, .14, N), .7, 1.45); krum = rng.uniform(.05, .35, N)
rnd = rng.random(N); tw = rng.uniform(-.9, .9, N); klippet = rng.random(N) < .45; loft = rng.uniform(0, .010, N)
# kopier langs kanten, saa pladen passer sammen med sig selv
mk = .2; dele = [np.arange(N)]; fx = [np.zeros(N)]; fy = [np.zeros(N)]
for ix in (-1, 0, 1):
    for iy in (-1, 0, 1):
        if ix == iy == 0: continue
        k = np.nonzero((x+ix*W > -mk) & (x+ix*W < W+mk) & (y+iy*H > -mk) & (y+iy*H < H+mk))[0]
        dele.append(k); fx.append(np.full(len(k), ix*W)); fy.append(np.full(len(k), iy*H))
k = np.concatenate(dele); x = x[k]+np.concatenate(fx); y = y[k]+np.concatenate(fy)
L, B, az, lean, krum, rnd, tw, klippet, loft = [q[k] for q in (L, B, az, lean, krum, rnd, tw, klippet, loft)]; N = len(k)
S = 5
t = np.linspace(0, 1, S)
dx, dy = np.cos(az), np.sin(az)
P = np.zeros((N, S, 3)); px = x.copy(); py = y.copy(); pz = np.zeros(N)
P[:, 0] = np.stack([px, py, pz], 1)
for i in range(1, S):
    v = lean*(.55 if st == 'op' else .9)+krum*t[i]; v = np.minimum(v, 1.52)
    ds = L/(S-1); px = px+np.sin(v)*dx*ds; py = py+np.sin(v)*dy*ds; pz = pz+np.cos(v)*ds
    P[:, i] = np.stack([px, py, pz], 1)
if st != 'op': P[..., 2] += loft[:, None]*t[None]
sx, sy = -np.sin(az+tw*.6), np.cos(az+tw*.6)
br = np.array([.8, 1, .95, .7, .12])
bb = np.where(klippet[:, None], np.array([.8, 1, 1, .95, .75]), br)*B[:, None]/2
off = np.stack([sx, sy, np.sin(tw)*.7], 1)[:, None]*bb[..., None]
V = np.stack([P-off, P+off], 2).reshape(-1, 3)
base = (np.arange(N)*S*2)[:, None]
i = np.arange(S-1)
q = np.stack([2*i, 2*i+1, 2*i+3, 2*i+2], 1)[None]+base[..., None]
F = q.reshape(-1, 4)
me = bpy.data.meshes.new('g'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel())
me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel())
me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32))
me.polygons.foreach_set('use_smooth', np.ones(len(F), bool))
data = np.stack([np.repeat(x, S*2), np.repeat(y, S*2), np.tile(np.repeat(t, 2), N), np.repeat(rnd, S*2)], 1).astype(np.float32)
for nm, k in (('rx', 0), ('ry', 1), ('lt', 2), ('rn', 3)):
    a = me.attributes.new(nm, 'FLOAT', 'POINT'); a.data.foreach_set('value', data[:, k].copy())
me.update(); me.validate()
ob = bpy.data.objects.new('g', me); sc.collection.objects.link(ob)
# jord
bpy.ops.mesh.primitive_plane_add(size=6, location=(W/2, H/2, 0)); jord = bpy.context.object
for nm, val in (('rx', -1.), ('ry', -1.), ('lt', 0.), ('rn', 0.)):
    a = jord.data.attributes.new(nm, 'FLOAT', 'POINT'); a.data.foreach_set('value', np.full(4, val, np.float32))
def mat(nm, col, trans, rough):
    M = bpy.data.materials.new(nm); M.use_nodes = True; n = M.node_tree; n.nodes.clear()
    o = n.nodes.new('ShaderNodeOutputMaterial'); pb = n.nodes.new('ShaderNodeBsdfPrincipled'); pb.inputs['Base Color'].default_value = (*col, 1); pb.inputs['Roughness'].default_value = rough
    pb.inputs['Specular IOR Level'].default_value = .35
    s = pb.outputs[0]
    if trans:
        tr = n.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value = (*col, 1); mx = n.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = trans
        n.links.new(pb.outputs[0], mx.inputs[1]); n.links.new(tr.outputs[0], mx.inputs[2]); s = mx.outputs[0]
    n.links.new(s, o.inputs[0]); return M
def dmat():
    M = bpy.data.materials.new('d'); M.use_nodes = True; n = M.node_tree; n.nodes.clear()
    o = n.nodes.new('ShaderNodeOutputMaterial'); e = n.nodes.new('ShaderNodeEmission'); c = n.nodes.new('ShaderNodeCombineColor'); n.links.new(c.outputs[0], e.inputs[0]); n.links.new(e.outputs[0], o.inputs[0]); return M, n, c
ob.data.materials.append(mat('straa', (.5, .5, .5), .38, .42)); jord.data.materials.append(mat('jord', (.18, .18, .18), 0, .9))
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = max(W, H); co = bpy.data.objects.new('c', cam); co.location = (W/2, H/2, 3); sc.collection.objects.link(co); sc.camera = co
R = sc.render; R.engine = 'CYCLES'; R.resolution_x = int(BPX*skala); R.resolution_y = int(HPX*skala); R.resolution_percentage = 100
C = sc.cycles; C.device = 'CPU'; C.samples = spp; C.use_denoising = False; C.max_bounces = 5; C.diffuse_bounces = 4; C.use_adaptive_sampling = False
R.threads_mode = 'FIXED'; R.threads = int(os.environ.get('TR', 4)); R.use_persistent_data = True
R.image_settings.file_format = 'OPEN_EXR'; R.image_settings.color_mode = 'RGB'; R.image_settings.color_depth = '32'
sc.view_settings.view_transform = 'Raw'
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']
sun = bpy.data.lights.new('s', 'SUN'); so = bpy.data.objects.new('s', sun); sc.collection.objects.link(so)
from mathutils import Vector
def sol(azg, el, st_, ang):
    v = Vector((math.cos(math.radians(azg))*math.cos(math.radians(el)), math.sin(math.radians(azg))*math.cos(math.radians(el)), math.sin(math.radians(el))))
    so.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); sun.energy = st_; sun.angle = math.radians(ang)
def koer(nm):
    R.filepath = f'{ud}_{nm}.exr'; bpy.ops.render.render(write_still=True)
which = (sys.argv[5] if len(sys.argv) > 5 else 'hoej,lav,himmel,rod,info').split(',')
if 'hoej' in which: bg.inputs[0].default_value = (0, 0, 0, 1); sol(128, 52, 3.1416, 1.0); koer('hoej')
if 'lav' in which: bg.inputs[0].default_value = (0, 0, 0, 1); sol(38, 17, 3.1416, 1.5); koer('lav')
if 'himmel' in which: sun.energy = 0; bg.inputs[0].default_value = (1, 1, 1, 1); koer('himmel')
sun.energy = 0; bg.inputs[0].default_value = (0, 0, 0, 1)
for nm, ch in (('rod', ('rx', 'ry')), ('info', ('lt', 'rn'))):
    if nm not in which: continue
    M, n, c = dmat()
    for k, a in enumerate(ch):
        at = n.nodes.new('ShaderNodeAttribute'); at.attribute_name = a; n.links.new(at.outputs['Fac'], c.inputs[k])
    M.cycles.emission_sampling = 'NONE'
    ob.data.materials[0] = M; jord.data.materials[0] = M
    C.samples = 1; C.pixel_filter_type = 'BOX'; C.filter_width = .01; koer(nm)
