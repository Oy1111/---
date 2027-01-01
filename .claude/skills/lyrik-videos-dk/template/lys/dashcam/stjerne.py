# hjelmstjernen: en ring og en tretakket stjerne i krom paa en lille fod. 12 billeder, hvor gadelygterne glider hen over kromen (Blender, Cycles paa CPU)
import bpy,math,sys,os
UD=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'st'
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
def mat(n,c,m,r): a=bpy.data.materials.new(n); a.use_nodes=True; b=a.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=m; b.inputs['Roughness'].default_value=r; return a
K=mat('krom',(.92,.93,.95),1,.07)
bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.062,major_segments=160,minor_segments=40,location=(0,0,1.42),rotation=(math.pi/2,0,0)); r=bpy.context.object; r.data.materials.append(K); bpy.ops.object.shade_smooth()
# stjernen: seks punkter i kanten, en ryg for og bag
V=[(0,-.13,0),(0,.13,0)]; 
for i in range(6): a=math.pi/2+i*math.pi/3; q=.985 if i%2==0 else .165; V.append((q*math.cos(a),0,q*math.sin(a)))
F=[]
for i in range(6): a,b=2+i,2+(i+1)%6; F+= [(0,a,b),(1,b,a)]
me=bpy.data.meshes.new('s'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('s',me); o.location=(0,0,1.42); s.collection.objects.link(o); me.materials.append(K); m=o.modifiers.new('b','BEVEL'); m.width=.012; m.segments=3
bpy.ops.mesh.primitive_cone_add(vertices=80,radius1=.30,radius2=.09,depth=.42,location=(0,0,.20)); f=bpy.context.object; f.data.materials.append(K); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(vertices=80,radius=.36,depth=.06,location=(0,0,.02)); f=bpy.context.object; f.data.materials.append(K); b=f.modifiers.new('b','BEVEL'); b.width=.02; b.segments=3
# verden: naesten sort, lidt lysere ved horisonten
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); cr=n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'],sp.inputs[0]); l.new(sp.outputs['Z'],cr.inputs[0]); e=cr.color_ramp.elements; e[0].position=.0; e[0].color=(.03,.03,.03,1); e[1].position=1.; e[1].color=(.004,.004,.005,1); q=cr.color_ramp.elements.new(.08); q.color=(.30,.30,.31,1); q=cr.color_ramp.elements.new(.22); q.color=(.03,.03,.033,1); l.new(cr.outputs[0],n['Background'].inputs[0]); n['Background'].inputs[1].default_value=1.
def lampe(x,z,b,h,e): 
    bpy.ops.mesh.primitive_plane_add(size=1,location=(x,0,z)); p=bpy.context.object; p.scale=(b,h,1); a=bpy.data.materials.new('l'); a.use_nodes=True; t=a.node_tree; t.nodes.clear(); em=t.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value=e; ou=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(em.outputs[0],ou.inputs[0]); p.data.materials.append(a); p.visible_camera=False; return p
P_=24.; L=[(lampe(-7.5,8.5,1.5,3.2,16),i*P_/3) for i in range(3)]+[(lampe(8.5,9.5,1.5,3.2,12),i*P_/3+P_/6) for i in range(3)]
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co; co.location=(0,-9,2.9); co.rotation_euler=(math.radians(90-10),0,0); c.lens=85
s.render.engine='CYCLES'; s.cycles.samples=70; s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.render.film_transparent=True; s.render.resolution_x=300; s.render.resolution_y=340; s.view_settings.view_transform='Standard'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.image_settings.color_depth='16'; s.render.threads_mode='FIXED'; s.render.threads=2
for i in range(12):
    for p,y0 in L: p.location.y=((y0-i/12*P_/3+P_/2)%P_)-P_/2
    s.render.filepath=f'{os.path.abspath(UD)}/stjerne_{i:02d}.png'; bpy.ops.render.render(write_still=True)
