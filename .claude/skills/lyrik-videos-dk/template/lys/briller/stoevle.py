"""den ene Blender-ting: et par gummistøvler fra Poly Haven med gennemsigtig baggrund (pip install bpy, 25 sek.): ROD=arbejdsmappe python3 stoevle.py 18 -> ROD/par18.png"""
import bpy,math,sys,os,mathutils
R=os.environ['ROD']+'/'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=R+'m/rubber_boots/rubber_boots.gltf'); s=bpy.context.scene
[bpy.data.objects.remove(o) for o in list(s.objects) if 'dirt' in o.name]
O=[o for o in s.objects if o.type=='MESH']; P=[o.matrix_world@mathutils.Vector(c) for o in O for c in o.bound_box]; a=[min(p[i] for p in P) for i in range(3)]; b=[max(p[i] for p in P) for i in range(3)]; print('MAAL',[o.name for o in O],a,b)
c=mathutils.Vector([(a[i]+b[i])/2 for i in range(3)]); d=max(b[i]-a[i] for i in range(3))
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; n=w.node_tree; e=n.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(R+'h/studio_small_09.hdr'); n.links.new(e.outputs[0],n.nodes['Background'].inputs[0]); n.nodes['Background'].inputs[1].default_value=.8
v=float(sys.argv[-1]); ca=bpy.data.cameras.new('c'); ca.lens=85; k=bpy.data.objects.new('c',ca); s.collection.objects.link(k); s.camera=k; r=math.radians(v); D=d*2.55; k.location=c+mathutils.Vector((math.sin(r)*D,-math.cos(r)*D,D*.28)); k.rotation_euler=(c-k.location).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES'; s.cycles.samples=32; s.cycles.use_denoising=True; s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=1300; s.render.image_settings.color_mode='RGBA'; s.view_settings.view_transform='Standard'; s.render.filepath=f'{R}par{int(v)}.png'; bpy.ops.render.render(write_still=True)
