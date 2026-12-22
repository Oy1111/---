import bpy,sys,os,math,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import bmesh
import addon_utils
addon_utils.enable('bl_ext.user_default.mpfb',default_set=True)
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
R=os.path.abspath('mhdeb/usr/share/makehuman/data/')+'/'
os.makedirs('out',exist_ok=True)
CH={
 'hero':dict(age=.58,muscle=.6,weight=.5,height=.62,race=(.1,.7,.2),clothes=['male_casualsuit05','shoes05'],hair='short02',brow='eyebrow010',skin='young_caucasian_male',beanie=True),
 'ven':dict(age=.55,muscle=.5,weight=.45,height=.58,race=(.05,.75,.2),clothes=['male_casualsuit02','shoes05'],hair='short03',brow='eyebrow001',skin='young_caucasian_male',beanie=False),
 'dreng1':dict(age=.2,muscle=.5,weight=.5,height=.5,race=(.1,.7,.2),clothes=['male_casualsuit04','shoes05'],hair='short02',brow='eyebrow010',skin='young_caucasian_male',beanie=False),
 'dreng2':dict(age=.19,muscle=.5,weight=.45,height=.45,race=(.05,.75,.2),clothes=['male_casualsuit02','shoes05'],hair='short03',brow='eyebrow001',skin='young_caucasian_male',beanie=False),
}
def mat(name,diff=None,nor=None,alpha=False,col=None,rough=.8):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough
    if diff:
        im=bpy.data.images.load(diff)
        if im.size[0]>1024: im.scale(1024,int(1024*im.size[1]/im.size[0]));im.pack()
        t=nt.nodes.new('ShaderNodeTexImage');t.image=im;nt.links.new(t.outputs[0],b.inputs['Base Color'])
        if alpha: nt.links.new(t.outputs[1],b.inputs['Alpha']);m.surface_render_method='BLENDED' if hasattr(m,'surface_render_method') else 'BLEND'
    if nor:
        im=bpy.data.images.load(nor);im.colorspace_settings.name='Non-Color'
        if im.size[0]>1024: im.scale(1024,1024);im.pack()
        t=nt.nodes.new('ShaderNodeTexImage');t.image=im;n=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(t.outputs[0],n.inputs['Color']);nt.links.new(n.outputs[0],b.inputs['Normal'])
    if col: b.inputs['Base Color'].default_value=(*col,1)
    return m
def tex(d,s):
    p=f'{R}{d}_{s}.png';return p if os.path.exists(p) else None
def one(key):
    bpy.ops.wm.read_homefile(use_empty=True) if False else None
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
    c=CH[key];M=TargetService.get_default_macro_info_dict()
    M.update(gender=1.0,age=c['age'],muscle=c['muscle'],weight=c['weight'],height=c['height'],proportions=.65);M['race']=dict(zip(('asian','caucasian','african'),c['race']))
    b=HumanService.create_human(mask_helpers=True,detailed_helpers=True,extra_vertex_groups=True,feet_on_ground=True,scale=.1,macro_detail_dict=M)
    TargetService.bake_targets(b)
    rig=HumanService.add_builtin_rig(b,'mixamo')
    parts=[]
    for cl in c['clothes']: parts.append((HumanService.add_mhclo_asset(f'{R}clothes/{cl}/{cl}.mhclo',b,'Clothes',0,'NONE'),cl,f'clothes/{cl}/{cl}'))
    for typ,n,sub in (('Hair',c['hair'],'hair'),('Eyes','low-poly','eyes'),('Eyebrows',c['brow'],'eyebrows'),('Eyelashes','eyelashes01','eyelashes')):
        parts.append((HumanService.add_mhclo_asset(f'{R}{sub}/{n}/{n}.mhclo',b,typ,0,'NONE'),typ.lower(),f'{sub}/{n}/{n}'))
    import glob
    for o,n,d in parts:
        o.data.materials.clear();al=n in('hair','eyebrows','eyelashes')
        diff=tex(d,'diffuse') or (sorted(glob.glob(R+os.path.dirname(d)+'/*diffuse*.png'))+sorted(glob.glob(R+os.path.dirname(d)+'/*.png'))+[None])[0]
        if n=='eyes': diff=(glob.glob(R+'eyes/materials/brown_eye.png')+[diff])[0]
        o.data.materials.append(mat(key+'_'+n,diff,tex(d,'normal'),al,rough=.3 if n=='eyes' else .85));o.name=key+'_'+n
    b.data.materials.clear()
    sk=[R+'skins/textures/'+('young_lightskinned_male_diffuse2.png' if key in('ven','dreng2') else 'young_lightskinned_male_diffuse.png')]
    b.data.materials.append(mat(key+'_skin',sk[0],None,False,rough=.55));b.name=key+'_krop'
    print('SKIN',sk[:4])
    if c['beanie']: beanie(key,b,rig)
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.gltf(filepath=f'out/{key}.glb',export_format='GLB',export_apply=True,export_animations=False,export_image_format='JPEG' if False else 'AUTO',export_skins=True,export_yup=True,export_morph=False)
    dg=bpy.context.evaluated_depsgraph_get()
    print(key,'H',max((b.matrix_world@v.co).z for v in b.data.vertices),{o.name:len(o.evaluated_get(dg).data.vertices) for o in bpy.data.objects if o.type=='MESH'}, os.path.getsize(f'out/{key}.glb')//1024,'KB')
    return b,rig
def beanie(key,b,rig):
    dg=bpy.context.evaluated_depsgraph_get();be=b.evaluated_get(dg);bm=bmesh.new();bm.from_mesh(be.data);bvh=BVHTree.FromBMesh(bm)
    H=rig.data.bones['mixamorig:Head'];top=max(v.co.z for v in bm.verts);hz=H.head_local.z
    hv=[v.co for v in bm.verts if v.co.z>hz+.45*(top-hz)];cx=0;cy=(min(v.y for v in hv)+max(v.y for v in hv))/2
    hh=top-hz;NA=72;NV=26
    def base(a): # rand-højde: pande foran (-y), lavt i nakken
        f=(math.cos(a)+1)/2 # 1 = forfra
        return hz+hh*(.30+.24*f)
    Z0=lambda a:base(a)
    rad=np.zeros((NV,NA))
    P=np.zeros((NV,NA,3))
    for i in range(NV):
        for j in range(NA):
            a=j/NA*2*math.pi;u=i/(NV-1)
            # retning fra centrum c0 opad: elevation 0..90
            el=u*math.pi/2;c0=Vector((cx,cy,Z0(a)*(1-u)+(hz+hh*.55)*u))
            d=Vector((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el)))
            hit=bvh.ray_cast(c0+d*.4,-d,.4)
            rad[i,j]=(hit[0]-c0).length if hit[0] else .09
            P[i,j]=c0;
    # glat (fjerner ører)
    for _ in range(6): 
        r2=(np.roll(rad,1,1)+np.roll(rad,-1,1)+2*rad)/4;rad=np.minimum(r2,np.median(rad,axis=1,keepdims=True)*1.22)
        rad[1:-1]=(rad[:-2]+rad[2:]+2*rad[1:-1])/4
    V=[];UV=[]
    rng=np.random.default_rng(3)
    slouch=lambda u,a:.0165+.016*u+.010*math.sin(u*math.pi)*(1-math.cos(a))/2*1.6
    for i in range(NV):
        for j in range(NA):
            a=j/NA*2*math.pi;u=i/(NV-1);el=u*math.pi/2
            d=Vector((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el)))
            off=slouch(u,a)+(.007 if .0<=u<.27 else 0)+ .0012*math.sin(a*9+u*7)*(u>.27)
            q=Vector(P[i,j])+d*(rad[i,j]+off);V.append(q);UV.append((j/NA,u))
    F=[];
    for i in range(NV-1):
        for j in range(NA): F.append((i*NA+j,i*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j))
    # inderkant
    n0=len(V)
    for j in range(NA):
        a=j/NA*2*math.pi;d=Vector((math.sin(a),-math.cos(a),0));V.append(Vector(P[0,j])+d*(rad[0,j]-.004)+Vector((0,0,.004)));UV.append((j/NA,0))
    for j in range(NA): F.append((n0+j,n0+(j+1)%NA,(j+1)%NA,j))
    me=bpy.data.meshes.new('hue');me.from_pydata(V,[],F);uv=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        us=[UV[me.loops[l].vertex_index] for l in p.loop_indices];w=max(x[0] for x in us)-min(x[0] for x in us)>.5
        for l,x in zip(p.loop_indices,us): uv.data[l].uv=(x[0]+(1 if w and x[0]<.5 else 0),x[1])
        p.use_smooth=True
    o=bpy.data.objects.new(key+'_hue',me);bpy.context.collection.objects.link(o)
    o.data.materials.append(mat(key+'_hue',None,None,False,(.02,.02,.022),.95))
    g=o.vertex_groups.new(name='mixamorig:Head');g.add(range(len(V)),1.0,'REPLACE')
    o.parent=rig;m=o.modifiers.new('Armature','ARMATURE');m.object=rig;bm.free()
if __name__=='__main__':
    for k in sys.argv[1:]: one(k)
