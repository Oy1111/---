import sti,bpy,sys,math,os,numpy as np,time
from mathutils import Vector
S=sti.ROD+'/';H=S+'hent/';A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
UD=S+'tv/';Q=A[0] if A else 'prov'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.render.threads_mode='FIXED';sc.render.threads=4
def hent(n):
    bpy.ops.import_scene.gltf(filepath=f'{H}m/{n}/{n}.gltf');o=[x for x in bpy.context.selected_objects if x.type=='MESH'][0];o.parent=None;return o
REG={'Television_01':(.028,.345,.70,.955),'television_02':(.684,1.0,0.,.240)}
def deling(o,n):
    """skærmens flader bliver deres egen mesh med UV 0-1"""
    me=o.data;uv=me.uv_layers.active.data;u0,u1,v0,v1=REG[n];P=[]
    for p in me.polygons:
        c=np.mean([uv[l].uv[:] for l in p.loop_indices],axis=0);u,v=c[0],1-c[1]
        q=p.center;bx={'Television_01':(-.26,.13,.11,.41),'television_02':(-.165,.16,.135,.38)}[n];P.append(u0<u<u1 and v0<v<v1 and p.normal.y<-.35 and bx[0]<q.x<bx[1] and bx[2]<q.z<bx[3])
    return P
BASE={}
for n in REG:
    o=hent(n);P=deling(o,n);print(n,'skærmflader',sum(P))
    V=[o.data.vertices[i].co[:] for p,k in zip(o.data.polygons,P) if k for i in p.vertices];V=np.array(V);print('skærm lo',V.min(0).round(3),'hi',V.max(0).round(3));BASE[n]=(o,P,V.min(0),V.max(0));o.hide_render=True;o.location=(0,50,0)
def mat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;return m
def tex(m,navn,skala,buk=.6,moerk=1.):
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];co=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(skala,)*3;nt.links.new(co.outputs['UV'],mp.inputs['Vector'])
    def im(s,farve): t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{H}t/{navn}_{s}.jpg');t.image.colorspace_settings.name='sRGB' if farve else 'Non-Color';nt.links.new(mp.outputs['Vector'],t.inputs['Vector']);return t
    d=im('diff',1);h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=moerk;h.inputs['Saturation'].default_value=.6;nt.links.new(d.outputs['Color'],h.inputs['Color']);nt.links.new(h.outputs['Color'],b.inputs['Base Color']);nt.links.new(im('rough',0).outputs['Color'],b.inputs['Roughness']);nm=nt.nodes.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=buk;nt.links.new(im('nor',0).outputs['Color'],nm.inputs['Color']);nt.links.new(nm.outputs['Normal'],b.inputs['Normal'])
def plan(navn,loc,rot,st,tx,sk,buk,moerk):
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=(st[0],st[1],1);m=mat(navn);o.data.materials.append(m);tex(m,tx,sk,buk,moerk);return o
plan('vaeg',(0,.42,1.5),(math.radians(90),0,0),(5,5),'concrete_wall_006',3.2,1.1,.55);plan('gulv',(0,-1.,0),(0,0,0),(6,6),'concrete_floor_worn_001' if os.path.exists(H+'t/concrete_floor_worn_001_diff.jpg') else 'grey_plaster_02',3.,.6,.35)
r=np.random.default_rng(5);SK=[]
ROW=[(0,[('Television_01',-.306),('Television_01',.306)]),(.4575,[('television_02',-.412),('television_02',.0),('television_02',.412)]),(.869,[('Television_01',-.29),('Television_01',.325)])]
for z,R in ROW:
    for n,x in R:
        o,P,lo,hi=BASE[n];k=o.copy();k.data=o.data.copy();sc.collection.objects.link(k);k.hide_render=False;k.location=(x+r.normal(0,.004),r.normal(0,.014),z);k.rotation_mode='XYZ';k.rotation_euler=(0,0,math.radians(r.normal(0,1.8)))
        s=k.copy();s.data=k.data.copy();sc.collection.objects.link(s);i=len(SK)
        import bmesh
        for ob,behold in ((k,False),(s,True)):
            bm=bmesh.new();bm.from_mesh(ob.data);bm.faces.ensure_lookup_table();bmesh.ops.delete(bm,geom=[f for f in bm.faces if P[f.index]!=behold],context='FACES');bm.to_mesh(ob.data);bm.free()
        me=s.data;L=me.uv_layers.new(name='skaerm') if 'skaerm' not in me.uv_layers else me.uv_layers['skaerm']
        for p in me.polygons:
            for l in p.loop_indices: c=me.vertices[me.loops[l].vertex_index].co;L.data[l].uv=((c.x-lo[0])/(hi[0]-lo[0]),(c.z-lo[2])/(hi[2]-lo[2]))
        m=mat(f'skaerm{i}');nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.012,.013,.014,1);b.inputs['Roughness'].default_value=.16;b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=0
        e=nt.nodes.new('ShaderNodeEmission');uvn=nt.nodes.new('ShaderNodeUVMap');uvn.uv_map='skaerm';sep=nt.nodes.new('ShaderNodeSeparateXYZ');cb=nt.nodes.new('ShaderNodeCombineXYZ');nt.links.new(uvn.outputs['UV'],sep.inputs[0]);nt.links.new(sep.outputs[0],cb.inputs[0]);nt.links.new(sep.outputs[1],cb.inputs[1]);cb.inputs[2].default_value=(i+1)/10;nt.links.new(cb.outputs[0],e.inputs['Color']);e.name='uvud'
        me.materials.clear();me.materials.append(m)
        for p in me.polygons: p.material_index=0
        SK.append((s,m,b,e))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.35,.5,1,1);bg.inputs[1].default_value=.012
def area(loc,til,st,farve,en):
    l=bpy.data.lights.new('l','AREA');l.size=st;l.energy=en;l.color=farve;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(til)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
L1=area((-1.9,-1.6,2.9),(0,.1,.9),.5,(.55,.72,1),20);L2=area((1.9,-.9,1.7),(.3,0,.8),.3,(1,.62,.35),2.6);L3=area((-.35,.02,2.95),(.1,.42,1.3),.35,(.62,.78,1),7)
ca=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',ca);sc.collection.objects.link(co);sc.camera=co;co.location=(.10,-3.3,1.02);co.rotation_euler=(Vector((0,.05,1.075))-co.location).to_track_quat('-Z','Y').to_euler();ca.sensor_fit='VERTICAL';ca.angle=2*math.atan(2.36/2/3.25)
def ren(f,sp,sk,dn=True,exr=True,flt=1.5):
    t=time.time();sc.render.resolution_x,sc.render.resolution_y=1080,1920;sc.render.resolution_percentage=sk;sc.cycles.samples=sp;sc.cycles.use_denoising=dn;sc.cycles.use_adaptive_sampling=dn;sc.cycles.adaptive_threshold=.03;sc.cycles.filter_width=flt;sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='32';sc.render.image_settings.color_mode='RGB';sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=3;sc.cycles.glossy_bounces=3;sc.render.filepath=UD+f+'.exr';bpy.ops.render.render(write_still=True);print(f,round(time.time()-t,1),'s',flush=True)
def lys(amb,i=None):
    L1.hide_render=L2.hide_render=L3.hide_render=not amb;bg.inputs[1].default_value=.012 if amb else 0
    for j,(s,m,b,e) in enumerate(SK): b.inputs['Emission Strength'].default_value=6. if i is not None and (i==j or i=='alle') else 0.
if Q=='prov':
    lys(True);ren('p_amb',24,40);lys(False,'alle');ren('p_alle',24,40)
else:
    if 'amb' in A: lys(True);ren('amb',44,104)
    if 'lys' in A:
        for j in range(len(SK)): lys(False,j);ren(f'lys{j}',28,40)
    if 'uv' in A:
        for o in sc.objects:
            if o.type=='MESH' and not any(o==s for s,*_ in SK): 
                for q in o.material_slots:
                    if q.material: q.material=bpy.data.materials.get('sort') or (lambda m:(setattr(m,'use_nodes',True),m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].__setattr__('default_value',(0,0,0,1)),m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].__setattr__('default_value',0),m)[-1])(bpy.data.materials.new('sort'))
        lys(False)
        for s,m,b,e in SK: m.node_tree.links.new(e.outputs[0],m.node_tree.nodes['Material Output'].inputs['Surface'])
        ren('uv',1,240,False,flt=.01)
