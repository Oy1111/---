# Hånd til dug-ruden: MakeHuman-krop (CC0) med hudtekstur, fingrene spredt lidt, ærme på, set lige på fra håndryggen eller håndfladen
# Kræver pip install bpy, tilføjelsen mpfb (extensions.blender.org) og MakeHumans data (pakken makehuman-data). Kør: MHDATA=/usr/share/makehuman/data python3 haand.py ryg ud.png 1400 [hudtekstur.png]
import bpy, sys, os, math, numpy as np
from mathutils import Vector, Matrix, Quaternion
import addon_utils; addon_utils.enable('bl_ext.user_default.mpfb', default_set=True)
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
side, ud, px, hud = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else 'young_lightskinned_male_diffuse.png'
R = os.environ['MHDATA'].rstrip('/') + '/'; bpy.ops.wm.read_homefile(use_empty=True); sc = bpy.context.scene
M = TargetService.get_default_macro_info_dict(); M.update(gender=1., age=.5, muscle=.62, weight=.48, height=.6, proportions=.6); M['race'] = dict(asian=.1, caucasian=.7, african=.2)
b = HumanService.create_human(mask_helpers=True, detailed_helpers=True, extra_vertex_groups=True, feet_on_ground=True, scale=.1, macro_detail_dict=M); TargetService.bake_targets(b); rig = HumanService.add_builtin_rig(b, 'mixamo')
N = [q.name for q in rig.data.bones if 'RightHand' in q.name]; H = {n.split(':')[-1]: rig.data.bones[n] for n in N}; h0 = H['RightHand'].head_local.copy(); m1 = H['RightHandMiddle1'].head_local.copy(); i1, p1 = H['RightHandIndex1'].head_local.copy(), H['RightHandPinky1'].head_local.copy()
op = (m1 - h0).normalized(); tv = (i1 - p1).normalized(); n = op.cross(tv).normalized(); tv = n.cross(op).normalized()                     # op = mod fingrene, tv = mod pegefingeren, n = ud af hånden
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='POSE')
def drej(navn, akse, grader):
    pb = rig.pose.bones['mixamorig:' + navn]; q = pb.bone.matrix_local.to_3x3().inverted() @ akse; pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = pb.rotation_quaternion @ Quaternion(q, math.radians(grader))
sp = dict(Index=-7, Middle=-1, Ring=6, Pinky=14, Thumb=-12)
for f, g in sp.items():
    drej('RightHand%s1' % f, n, g)
    for k in (1, 2, 3):
        d = (H['RightHand%s%d' % (f, k)].tail_local - H['RightHand%s%d' % (f, k)].head_local).normalized()                               # ret fingrene ud, så hånden ligger fladt på glasset
        v = math.degrees(math.asin(max(-1, min(1, d.dot(n))))); w = 0 if k == 1 else math.degrees(math.asin(max(-1, min(1, (H['RightHand%s%d' % (f, k - 1)].tail_local - H['RightHand%s%d' % (f, k - 1)].head_local).normalized().dot(n)))))
        if f != 'Thumb': drej('RightHand%s%d' % (f, k), tv, (v - w) * .8 + (0 if k == 1 else 0))
bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); e = b.evaluated_get(dg); me = bpy.data.meshes.new_from_object(e, depsgraph=dg)
o = bpy.data.objects.new('haand', me); sc.collection.objects.link(o); V = np.array([v.co for v in me.vertices]); rel = V - np.array(h0); lang = rel @ np.array(op); ude = np.linalg.norm(rel - lang[:, None] * np.array(op), axis=1); ok = (lang > -.20) & (ude < .13) & (lang < .30)
import bmesh; bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.verts[i] for i in np.where(~ok)[0]], context='VERTS'); bm.to_mesh(me); bm.free()
for q in (b, rig): q.hide_render = True
s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2; [setattr(p, 'use_smooth', True) for p in me.polygons]
im = bpy.data.images.load(R + 'skins/textures/' + hud); print('TEKSTUR', im.size[:]); mt = bpy.data.materials.new('hud'); mt.use_nodes = True; nt = mt.node_tree; B = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; t.interpolation = 'Cubic'; nt.links.new(t.outputs[0], B.inputs['Base Color'])
B.inputs['Roughness'].default_value = .47; B.inputs['Subsurface Weight'].default_value = .22; B.inputs['Subsurface Radius'].default_value = (1., .32, .16); B.inputs['Subsurface Scale'].default_value = .006
bw = nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(t.outputs[0], bw.inputs[0]); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 900; no.inputs['Detail'].default_value = 3; bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .55; bu.inputs['Distance'].default_value = .0011; nt.links.new(bw.outputs[0], bu.inputs['Height']); bu2 = nt.nodes.new('ShaderNodeBump'); bu2.inputs['Strength'].default_value = .10; bu2.inputs['Distance'].default_value = .0004; nt.links.new(no.outputs[0], bu2.inputs['Height']); nt.links.new(bu.outputs[0], bu2.inputs['Normal']); nt.links.new(bu2.outputs[0], B.inputs['Normal']); me.materials.clear(); me.materials.append(mt); [setattr(p, 'material_index', 0) for p in me.polygons]
# ærme: et rør om underarmen med rib
V = np.array([v.co for v in me.vertices]); rel = V - np.array(h0); lang = rel @ np.array(op); q = (lang > -.09) & (lang < -.03); c0 = rel[q].mean(0); c0 = Vector(c0 - (c0 @ np.array(op)) * np.array(op)); r_t = np.abs((rel[q] - np.array(c0)) @ np.array(tv)).max(); r_n = np.abs((rel[q] - np.array(c0)) @ np.array(n)).max(); vs, fs = [], []; NA, NV = 220, 60
for j in range(NV):
    u = j / (NV - 1); L = -.034 - .19 * u; ind = max(0, 1 - u * 9); rib = u < .30
    for i in range(NA): a = 2 * math.pi * i / NA; w = 1.16 + .16 * min(1, u * 3) + (.022 * math.cos(a * 44) if rib else .035 * math.sin(a * 3 + u * 17) * min(1, (u - .3) * 5) + .02 * math.sin(a * 5 - u * 23)) - .10 * ind ** 2; vs.append(h0 + c0 + op * (L + .004 * ind) + tv * (r_t * w * math.cos(a)) + n * (r_n * w * math.sin(a)))
for j in range(NV - 1):
    for i in range(NA): k = (i + 1) % NA; fs.append((j * NA + i, j * NA + k, (j + 1) * NA + k, (j + 1) * NA + i))
ms = bpy.data.meshes.new('aerme'); ms.from_pydata([tuple(v) for v in vs], [], fs); a = bpy.data.objects.new('aerme', ms); sc.collection.objects.link(a); [setattr(p, 'use_smooth', True) for p in ms.polygons]; so = a.modifiers.new('t', 'SOLIDIFY'); so.thickness = .004
mk = bpy.data.materials.new('stof'); mk.use_nodes = True; B = mk.node_tree.nodes['Principled BSDF']; B.inputs['Base Color'].default_value = (.018, .019, .024, 1); B.inputs['Roughness'].default_value = .92; B.inputs['Sheen Weight'].default_value = .35; no = mk.node_tree.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1400; bu = mk.node_tree.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .0008; mk.node_tree.links.new(no.outputs[0], bu.inputs['Height']); mk.node_tree.links.new(bu.outputs[0], B.inputs['Normal']); ms.materials.append(mk)
# hvilken side er håndryggen? håndfladen er den side, tommelen bøjer ind mod: brug fingrenes naturlige krumning i hvilestilling
kr = sum(((H['RightHand%s3' % f].tail_local - H['RightHand%s1' % f].head_local).normalized().dot(n) - (H['RightHand%s1' % f].tail_local - H['RightHand%s1' % f].head_local).normalized().dot(n)) for f in ('Index', 'Middle', 'Ring', 'Pinky')); flade = 1 if kr > 0 else -1
s_ = -flade if side == 'ryg' else flade; ki = n * s_; mid = h0 + op * .055; cam = bpy.data.cameras.new('c'); cam.type = 'PERSP'; cam.lens = 85; cam.sensor_width = 36; co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co; co.location = mid + ki * .92; zz = ki; xx = op.cross(zz).normalized(); co.matrix_world = Matrix.Translation(co.location) @ Matrix((xx, op, zz)).transposed().to_4x4()
def lys(p, styrke, str_, farve): l = bpy.data.lights.new('l', 'AREA'); l.energy = styrke; l.size = str_; l.color = farve; q = bpy.data.objects.new('l', l); sc.collection.objects.link(q); q.location = p; q.rotation_euler = (mid - p).to_track_quat('-Z', 'Y').to_euler()
lys(mid + ki * .55 + op * .55 - xx * .45, 9, .35, (1, .97, .92)); lys(mid + ki * .25 - op * .1 + xx * .7, 3.2, .4, (.80, .88, 1)); lys(mid + ki * .05 + op * .6 + xx * .3, 3, .2, (1, 1, 1)); w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .68, .78, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .28
sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.film_transparent = True; sc.render.resolution_x = int(px * .8); sc.render.resolution_y = px; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.filepath = ud; bpy.ops.render.render(write_still=True); print('FÆRDIG', ud)
