"""Vaskekaelderen: materialer, byggeklodser, vaskemaskine, rum, lysgrupper og render (Blender/Cycles paa CPU).
Hver lysgruppe renderes for sig i hvidt lys -> lyset kan farves og blinke i takt i komponeringen."""
import bpy,bmesh,math,os,sys,json,random,time,numpy as np
from mathutils import Vector as V, Matrix as MX
from bpy_extras.object_utils import world_to_camera_view as w2c
K=os.environ.get('VASK',os.path.dirname(os.path.abspath(__file__))+'/arbejde');PH=K+'/ph';PL=K+'/pl';rad=math.radians
LG={}            # lysgruppe -> objekter
FLADER={}        # navn -> 4 hjoerner (TL,TR,BR,BL) i verden, saa grafik kan laegges praecist paa bagefter
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);LG.clear();FLADER.clear();_m.clear()
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.use_adaptive_sampling=True;c.adaptive_threshold=.015
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=3;c.transmission_bounces=4;c.transparent_max_bounces=10
    c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=5;s.render.use_persistent_data=True
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes.clear();b=w.node_tree.nodes.new('ShaderNodeBackground');o=w.node_tree.nodes.new('ShaderNodeOutputWorld');w.node_tree.links.new(b.outputs[0],o.inputs[0]);b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=0
    return s
_m={}
def _nt(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial')
    def nd(t,**k):
        x=nt.nodes.new('ShaderNode'+t)
        for a,v in k.items(): setattr(x,a,v)
        return x
    return m,nt,nd,nt.links.new,o
def M(n,base=(.8,.8,.8),rough=.5,metal=0,coat=0,tex=None,ts=1.,nor=1.,farve=True,smudge=0,orange=0,ao=0,sheen=0,spec=.5,tern=None,uvm=False,img=None,flet=0,rot=0,kontrast=1.):
    """tex: Poly Haven-navn, ts: meter pr. gentagelse; farve=False bruger kun teksturens lyshed ganget med base"""
    if n in _m: return _m[n]
    m,nt,nd,L,o=_nt(n);b=nd('BsdfPrincipled');L(b.outputs[0],o.inputs[0]);I=b.inputs
    I['Base Color'].default_value=(*base,1);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.06;I['Specular IOR Level'].default_value=spec
    if sheen: I['Sheen Weight'].default_value=sheen;I['Sheen Roughness'].default_value=.45
    tc=nd('TexCoord');col=None;nsock=None
    if tex:
        mp=nd('Mapping');mp.inputs['Scale'].default_value=(1/ts,)*3;mp.inputs['Rotation'].default_value=(0,0,rot);L(tc.outputs['UV' if uvm else 'Object'],mp.inputs[0])
        def im(k,cs):
            t=nd('TexImage',projection='FLAT' if uvm else 'BOX');t.projection_blend=.15 if not uvm else 0;t.image=bpy.data.images.load(f'{PH}/t/{tex}/{k}.jpg',check_existing=True);t.image.colorspace_settings.name=cs;L(mp.outputs[0],t.inputs[0]);return t
        d=im('diff','sRGB')
        if farve:
            col=d.outputs[0]
        else:
            import cv2;mean=float(((cv2.imread(f'{PH}/t/{tex}/diff.jpg')[::8,::8]/255.)**2.2).mean())
            bw=nd('RGBToBW');L(d.outputs[0],bw.inputs[0]);mr=nd('MapRange',clamp=False);mr.inputs[1].default_value=0;mr.inputs[2].default_value=mean;mr.inputs[3].default_value=1-kontrast;mr.inputs[4].default_value=1;L(bw.outputs[0],mr.inputs[0]);mu=nd('Mix',data_type='RGBA',blend_type='MULTIPLY');mu.inputs[0].default_value=1;mu.inputs[6].default_value=(*base,1);cb=nd('CombineColor');[L(mr.outputs[0],cb.inputs[i]) for i in range(3)];L(cb.outputs[0],mu.inputs[7]);col=mu.outputs[2]
        r=im('rough','Non-Color');mr=nd('MapRange');mr.inputs[3].default_value=max(0,rough-.25);mr.inputs[4].default_value=min(1,rough+.25);L(r.outputs[0],mr.inputs[0]);L(mr.outputs[0],I['Roughness'])
        t=im('nor','Non-Color');nm=nd('NormalMap');nm.inputs[0].default_value=nor;
        if uvm: L(t.outputs[0],nm.inputs[1]);nsock=nm.outputs[0]
        else:
            h=im('disp','Non-Color');bp=nd('Bump');bp.inputs['Strength'].default_value=min(1,.55*nor);bp.inputs['Distance'].default_value=.004*ts*nor;L(h.outputs[0],bp.inputs['Height']);nsock=bp.outputs[0]
    if img:                                                     # eget tryk (Skia-billede) paa UV
        t=nd('TexImage');t.image=bpy.data.images.load(img,check_existing=True);L(tc.outputs['UV'],t.inputs[0]);mx=nd('Mix',data_type='RGBA');L(t.outputs[1],mx.inputs[0]);mx.inputs[6].default_value=(*base,1)
        if col is not None: L(col,mx.inputs[6])
        L(t.outputs[0],mx.inputs[7]);col=mx.outputs[2]
    if tern:                                                    # farve pr. flise/stykke fra attribut 'fv'
        a=nd('Attribute');a.attribute_name='fv';hs=nd('HueSaturation');hs.inputs['Color'].default_value=(*base,1)
        if col is not None: L(col,hs.inputs['Color'])
        mr=nd('MapRange');mr.inputs[3].default_value=1-tern;mr.inputs[4].default_value=1+tern;L(a.outputs['Fac'],mr.inputs[0]);L(mr.outputs[0],hs.inputs['Value']);col=hs.outputs[0]
    if smudge:
        ns=nd('TexNoise');ns.inputs['Scale'].default_value=7;ns.inputs['Detail'].default_value=9;ns.inputs['Roughness'].default_value=.62;L(tc.outputs['Object'],ns.inputs['Vector']);mr=nd('MapRange');mr.inputs[1].default_value=.32;mr.inputs[2].default_value=.72;mr.inputs[3].default_value=max(.02,rough-smudge*.5);mr.inputs[4].default_value=rough+smudge;L(ns.outputs[0],mr.inputs[0]);L(mr.outputs[0],I['Roughness'])
    if orange:
        ns=nd('TexNoise');ns.inputs['Scale'].default_value=420;ns.inputs['Detail'].default_value=1;L(tc.outputs['Object'],ns.inputs['Vector']);bp=nd('Bump');bp.inputs['Strength'].default_value=orange;bp.inputs['Distance'].default_value=.0006;L(ns.outputs[0],bp.inputs['Height'])
        if nsock: L(nsock,bp.inputs['Normal'])
        nsock=bp.outputs[0]
    if ao:
        a=nd('AmbientOcclusion',samples=6);a.inputs['Distance'].default_value=.05;mr=nd('MapRange');mr.inputs[1].default_value=.25;mr.inputs[2].default_value=.95;mr.inputs[3].default_value=1-ao;mr.inputs[4].default_value=1;L(a.outputs['AO'],mr.inputs[0]);ns=nd('TexNoise');ns.inputs['Scale'].default_value=16;ns.inputs['Detail'].default_value=8;L(tc.outputs['Object'],ns.inputs['Vector'])
        mu=nd('Mix',data_type='RGBA',blend_type='MULTIPLY');mu.inputs[0].default_value=1;mu.inputs[6].default_value=(*base,1)
        if col is not None: L(col,mu.inputs[6])
        cr=nd('Mix',data_type='RGBA');L(mr.outputs[0],cr.inputs[0]);cr.inputs[6].default_value=(.30,.24,.17,1);cr.inputs[7].default_value=(1,1,1,1);L(cr.outputs[2],mu.inputs[7]);col=mu.outputs[2]
    if col is not None: L(col,I['Base Color'])
    if nsock: L(nsock,I['Normal'])
    _m[n]=m;return m
def glas_spejl(n='glasspejl',styrke=1.,rough=.012):
    """kun spejlingen i glasset; det bagved laegges paa i komponeringen"""
    if n in _m: return _m[n]
    m,nt,nd,L,o=_nt(n);f=nd('Fresnel');f.inputs[0].default_value=1.52;mu=nd('Math',operation='MULTIPLY');mu.inputs[1].default_value=styrke;t=nd('BsdfTransparent');g=nd('BsdfAnisotropic');g.inputs['Roughness'].default_value=rough;g.inputs[0].default_value=(1,1,1,1);mx=nd('MixShader');L(f.outputs[0],mu.inputs[0]);L(mu.outputs[0],mx.inputs[0]);L(t.outputs[0],mx.inputs[1]);L(g.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0]);_m[n]=m;return m
def sort(n='sort'):
    if n in _m: return _m[n]
    m,nt,nd,L,o=_nt(n);d=nd('BsdfDiffuse');d.inputs[0].default_value=(0,0,0,1);L(d.outputs[0],o.inputs[0]);_m[n]=m;return m
def lys(n,c=(1,1,1),s=1.):
    if n in _m: return _m[n]
    m,nt,nd,L,o=_nt(n);d=nd('Emission');d.inputs[0].default_value=(*c,1);d.inputs[1].default_value=s;L(d.outputs[0],o.inputs[0]);_m[n]=m;return m
def ob(n,me,m=None,loc=(0,0,0),rot=(0,0,0),kant=38):
    o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    if m: me.materials.append(m)
    me.shade_smooth()
    if kant: me.set_sharp_from_angle(angle=rad(kant))
    return o
def boks(n,sx,sy,sz,loc,m,bev=.003,seg=3,rot=(0,0,0)):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts)
    if bev: bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(bev,.49*min(sx,sy,sz)),segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
    me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free();return ob(n,me,m,loc,rot,kant=50)
def drej(n,prof,m,loc=(0,0,0),seg=128,rot=(0,0,0),rib=None,kant=35):
    """rotationslegeme om y-aksen, prof=[(r,y)]"""
    Vx=[];F=[]
    for r,y in prof:
        for i in range(seg):
            a=i/seg*2*math.pi;q=r*(1+rib[1]*math.cos(rib[0]*a)) if rib and r>rib[2] else r;Vx.append((q*math.cos(a),y,q*math.sin(a)))
    for j in range(len(prof)-1):
        for i in range(seg): F.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    me=bpy.data.meshes.new(n);me.from_pydata(Vx,[],F);me.update();bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return ob(n,me,m,loc,rot,kant)
def cyl(n,r,h,loc,m,rot=(0,0,0),seg=48,bev=.0015): return drej(n,[(0,-h/2),(r-bev,-h/2),(r,-h/2+bev),(r,h/2-bev),(r-bev,h/2),(0,h/2)],m,loc,seg,rot)
def roer(n,pts,r,m,seg=20,luk=False):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=seg//4;c.resolution_u=16;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=True;s.order_u=min(3,len(pts));o=bpy.data.objects.new(n,c);bpy.context.collection.objects.link(o);c.materials.append(m);return o
def plan(n,x0,x1,z0,z1,y,m,uv=True):
    me=bpy.data.meshes.new(n);me.from_pydata([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];return ob(n,me,m,kant=0)
def gulvplan(n,x0,x1,y0,y1,z,m):
    me=bpy.data.meshes.new(n);me.from_pydata([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];return ob(n,me,m,kant=0)
def fliser(n,x0,x1,z0,z1,y,m,s=.148,fuge=.004,seed=3,tilt=.0022):
    """rigtige fliser med skraa kanter og lidt skaeve vinkler -> aegte genskin"""
    r=np.random.default_rng(seed);bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(s-fuge,.008,s-fuge),verts=bm.verts);bmesh.ops.bevel(bm,geom=list(bm.edges),offset=.0022,segments=2,profile=.5,affect='EDGES')
    t=bpy.data.meshes.new('t');bm.to_mesh(t);bm.free();co=np.array([v.co[:] for v in t.vertices]);fs=[tuple(p.vertices) for p in t.polygons];Vx=[];F=[];fv=[];nx=int(math.ceil((x1-x0)/s));nz=int(math.ceil((z1-z0)/s))
    for i in range(nx):
        for k in range(nz):
            a,b=r.normal(0,tilt,2);c=co.copy();c[:,1]+=c[:,0]*a+c[:,2]*b+r.normal(0,.0004);c+=(x0+(i+.5)*s,y,z0+(k+.5)*s);o=len(Vx);Vx+=c.tolist();F+=[tuple(o+q for q in f) for f in fs];fv+=[r.random()]*len(c)
    me=bpy.data.meshes.new(n);me.from_pydata(Vx,[],F);a=me.attributes.new('fv','FLOAT','POINT');a.data.foreach_set('value',np.array(fv,np.float32));return ob(n,me,m,kant=40)
def cam(loc,maal,mm=70,f=2.8,fokus=None,rul=0,b=1080,h=1920):
    s=bpy.context.scene;c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);s.camera=o;c.sensor_fit='VERTICAL' if h>=b else 'HORIZONTAL';c.sensor_height=36;c.sensor_width=36;c.lens=mm;o.location=loc
    d=V(maal)-V(loc);q=d.to_track_quat('-Z','Y');o.rotation_euler=(q.to_matrix().to_4x4()@MX.Rotation(rad(rul),4,'Z')).to_euler();c.clip_start=.005
    if f: c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(V(fokus or maal)-V(loc)).dot(d.normalized());c.dof.aperture_blades=7
    s.render.resolution_x=b;s.render.resolution_y=h;s.render.resolution_percentage=100;bpy.context.view_layer.update();return o
def px(p,s=1.):
    sc=bpy.context.scene;q=w2c(sc,sc.camera,V(p));return (q.x*sc.render.resolution_x*s,(1-q.y)*sc.render.resolution_y*s)
def flade(n,TL,TR,BR,BL): FLADER[n]=[tuple(TL),tuple(TR),tuple(BR),tuple(BL)]
def gruppe(g,o): LG.setdefault(g,[]).append(o);return o
def areal(g,loc,maal,sx,sy,w,spread=180,usynlig=True):
    l=bpy.data.lights.new(g,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=w;l.spread=rad(spread);o=bpy.data.objects.new(g,l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(maal)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=not usynlig;return gruppe(g,o)
def skive(g,loc,maal,r,w):
    o=areal(g,loc,maal,r*2,r*2,w);o.data.shape='DISK';return o
def sol(g,retning,w,vinkel=.6):
    l=bpy.data.lights.new(g,'SUN');l.energy=w;l.angle=rad(vinkel);o=bpy.data.objects.new(g,l);bpy.context.collection.objects.link(o);o.rotation_euler=V(retning).to_track_quat('-Z','Y').to_euler();return gruppe(g,o)
def gobo(g,centrum,retning,b,h,ruder=(2,2),sprosse=.03,ud=6.,oploft=0):
    """vaeg med vinduesaabning, der kun findes i sollysgruppen: kaster et vinduesmoenster ind i rummet"""
    d=V(retning).normalized();sx=d.cross(V((0,0,1))).normalized();up=sx.cross(d);c=V(centrum)-d*ud;Vx=[];F=[]
    def q(u0,u1,v0,v1): o=len(Vx);Vx.extend([c+sx*u+up*v for u,v in((u0,v0),(u1,v0),(u1,v1),(u0,v1))]);F.append((o,o+1,o+2,o+3))
    B=9;q(-B,-b/2,-B,B);q(b/2,B,-B,B);q(-b/2,b/2,h/2,B);q(-b/2,b/2,-B,-h/2)
    for i in range(1,ruder[0]): x=-b/2+b*i/ruder[0];q(x-sprosse/2,x+sprosse/2,-h/2,h/2)
    for i in range(1,ruder[1]): z=-h/2+h*i/ruder[1];q(-b/2,b/2,z-sprosse/2,z+sprosse/2)
    me=bpy.data.meshes.new('gobo');me.from_pydata([tuple(v) for v in Vx],[],F);o=bpy.data.objects.new('gobo',me);bpy.context.collection.objects.link(o);me.materials.append(sort());o.visible_camera=False;o.visible_glossy=False;return gruppe(g,o)
def verden(s): bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=s
def render(navn,grupper,spp=48,skala=1.,fyld=.02,crop=None,ud=None):
    s=bpy.context.scene;s.render.resolution_percentage=int(round(100*skala));s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='DWAA';s.cycles.samples=spp;s.view_settings.view_transform='Raw';os.makedirs(PL,exist_ok=True)
    if crop: s.render.use_border=True;s.render.use_crop_to_border=True;s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=crop
    for g in grupper:
        for k,os_ in LG.items():
            for o in os_: o.hide_render=k!=g
        verden(fyld if g=='R' else 0);t=time.time();s.render.filepath=f'{ud or PL}/{navn}_{g}.exr';bpy.ops.render.render(write_still=True);print(navn,g,'%.1fs'%(time.time()-t),flush=True)
def gem_flader(navn,ekstra=None):
    d={k:[px(p) for p in v] for k,v in FLADER.items()};d['_px']=[bpy.context.scene.render.resolution_x,bpy.context.scene.render.resolution_y]
    if ekstra: d.update(ekstra)
    json.dump(d,open(f'{PL}/{navn}.json','w'))
def hent_model(n,loc=(0,0,0),rot=(0,0,0),s=1.):
    f=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{PH}/m/{n}/{n}.gltf');ny=[o for o in bpy.data.objects if o not in f];r=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(r)
    for o in ny:
        if o.parent is None: o.parent=r
    r.location=loc;r.rotation_euler=rot;r.scale=(s,)*3;return r,ny
# ---------------------------------------------------------------- vaskemaskinen
DZ,DR=.415,.236          # doerens midte og ydre radius
def mats():
    return dict(emalje=M('emalje',(.79,.79,.765),.17,coat=.35,smudge=.16,orange=.10,ao=.42),panel=M('panel',(.70,.70,.68),.34,smudge=.12,orange=.18,ao=.3),stål=M('staal',(.62,.63,.64),.20,1,smudge=.13),krom=M('krom',(.74,.75,.77),.10,1,smudge=.08),
      gummi=M('gummi',(.035,.036,.038),.55,smudge=.2),sortplast=M('sortplast',(.022,.023,.025),.28,smudge=.15,orange=.15),sortglas=M('sortglas',(.006,.006,.007),.05,coat=1,smudge=.05),graa=M('graaplast',(.30,.31,.32),.38,smudge=.15,orange=.2))
def maskine(x=0,y=0,aaben=0.,lukket=True,knap=True,id=''):
    m=mats();O=[];A=O.append;P=lambda a,b,c:(x+a,y+b,c)
    k=boks('krop'+id,.596,.58,.675,P(0,.29,.378),m['emalje'],.010,4)
    c=cyl('hul'+id,.200,.40,P(0,.10,DZ),m['gummi'],seg=128);c.hide_render=True;c.display_type='WIRE';bo=k.modifiers.new('b','BOOLEAN');bo.object=c;bo.operation='DIFFERENCE';bo.solver='EXACT'
    bpy.context.view_layer.objects.active=k
    with bpy.context.temp_override(object=k,active_object=k): bpy.ops.object.modifier_apply(modifier='b')
    bpy.data.objects.remove(c,do_unlink=True);k.data.set_sharp_from_angle(angle=rad(50));A(k)
    A(boks('laag'+id,.602,.605,.026,P(0,.29,.853),m['emalje'],.006,4));A(boks('front'+id,.594,.016,.118,P(0,-.004,.7775),m['panel'],.005,4));A(boks('krop2'+id,.588,.56,.13,P(0,.30,.775),m['emalje'],.004))
    # skuffe, drejeknap, display, taster
    A(boks('skuffe'+id,.190,.010,.088,P(-.187,-.012,.778),m['panel'],.004,4));A(boks('greb'+id,.120,.006,.018,P(-.187,-.0165,.752),m['graa'],.0028,4))
    A(boks('disp'+id,.152,.004,.054,P(.196,-.0125,.789),m['sortglas'],.0018,3))
    for i in range(5): A(boks(f'tast{id}{i}',.021,.006,.0085,P(.137+i*.0295,-.0125,.744),m['graa'],.0022,3))
    if knap:
        A(drej('knapring'+id,[(.0395,-.011),(.0395,-.014),(.0365,-.0155),(.033,-.0145),(.033,-.011)],m['krom'],P(.022,0,.7775)));A(drej('knap'+id,[(.0305,-.012),(.0300,-.034),(.0285,-.0375),(.0262,-.0385),(.0258,-.0380),(0,-.0378)],m['stål'],P(.022,0,.7775),seg=288,rib=(48,.012,.0264)))
    # sokkel med filterlaag og foedder
    A(boks('sokkel'+id,.586,.012,.060,P(0,-.001,.072),m['panel'],.004));A(drej('filter'+id,[(.037,-.006),(.037,-.012),(.034,-.014),(0,-.014)],m['graa'],P(.205,0,.072)));A(boks('filterspor'+id,.044,.004,.009,P(.205,-.0155,.072),m['sortplast'],.002,rot=(0,rad(24),0)))
    for a in(-1,1): A(cyl(f'fod{id}{a}',.021,.040,P(a*.25,.05,.020),m['sortplast'],(rad(90),0,0)))
    # doer: hele doeren haenger i et tomt objekt i venstre side
    h=bpy.data.objects.new('haengsel'+id,None);bpy.context.collection.objects.link(h);h.location=P(-.238,-.004,DZ);D=[]
    q=lambda a,b,c:(a+.238,b+.004,c)
    D.append(drej('ring'+id,[(.236,.000),(.237,-.008),(.234,-.0125),(.2285,-.0135)],m['krom'],q(0,0,0)))
    D.append(drej('ring2'+id,[(.2285,-.010),(.2275,-.024),(.222,-.0355),(.212,-.0425),(.200,-.0445),(.189,-.0415),(.1815,-.0345),(.178,-.024),(.176,-.006)],m['stål'],q(0,0,0),seg=192))
    D.append(drej('ring3'+id,[(.178,-.026),(.1735,-.0275),(.1695,-.0245),(.168,-.012)],m['sortplast'],q(0,0,0)))
    D.append(drej('glas'+id,[(.169,-.0155),(.160,-.0205),(.140,-.0262),(.110,-.0305),(.070,-.0333),(.030,-.0344),(0,-.0346)],glas_spejl(),q(0,0,0),seg=160))
    D.append(boks('haandtag'+id,.022,.016,.088,q(.2065,-.0475,0),m['sortplast'],.006,5,rot=(0,0,rad(-8))));D.append(boks('haandtag2'+id,.012,.010,.070,q(.2035,-.0555,0),m['krom'],.004,4,rot=(0,0,rad(-8))))
    if lukket: D.append(drej('moerke'+id,[(.170,.004),(0,.004)],sort(),q(0,0,0)))
    for o in D: o.parent=h
    for a in(-1,1): A(boks(f'haengs{id}{a}',.020,.014,.050,P(-.243,-.008,DZ+a*.055),m['krom'],.004))
    h.rotation_euler=(0,0,-rad(aaben))
    if not lukket: A(drej('pakning'+id,[(.200,.012),(.196,-.002),(.186,-.004),(.180,.004),(.183,.022),(.176,.034),(.170,.030),(.172,.055),(.182,.075)],m['gummi'],P(0,0,DZ)))
    if not id:
        flade('panel',P(-.297,-.012,.8365),P(.297,-.012,.8365),P(.297,-.012,.7185),P(-.297,-.012,.7185));flade('disp',P(.120,-.0145,.816),P(.272,-.0145,.816),P(.272,-.0145,.762),P(.120,-.0145,.762));flade('knap',P(.022-.026,-.0383,.7775+.026),P(.022+.026,-.0383,.7775+.026),P(.022+.026,-.0383,.7775-.026),P(.022-.026,-.0383,.7775-.026))
        flade('dor',P(-.17,-.022,DZ+.17),P(.17,-.022,DZ+.17),P(.17,-.022,DZ-.17),P(-.17,-.022,DZ-.17));flade('front',P(-.298,0,.716),P(.298,0,.716),P(.298,0,.04),P(-.298,0,.04))
    return dict(o=O,d=D,h=h,m=m)
def rum(x0=-2.2,x1=2.2,yb=.66,yf=-3.6,h=2.45,fl=1.50,bag=True):
    fm=M('flise',(.735,.745,.715),.09,coat=.4,smudge=.10,tern=.055,ao=.25);fu=M('fuge',(.27,.265,.25),.85,tex='concrete_wall_006',ts=.8,farve=False,nor=.4)
    fliser('fliser',x0,x1,0,fl,yb-.004,fm);plan('fugevaeg',x0,x1,0,fl,yb,fu);mal=M('malet',(.62,.635,.60),.55,tex='painted_plaster_wall',ts=1.6,farve=False,nor=.8,kontrast=.7);plan('overvaeg',x0,x1,fl,h,yb+.004,mal);boks('kantliste',x1-x0,.012,.022,((x0+x1)/2,yb-.006,fl+.011),M('liste',(.22,.24,.24),.4,smudge=.2),.003)
    gu=M('gulv',(.27,.265,.25),.42,tex='concrete_floor_02',ts=1.5,farve=False,nor=.35,kontrast=.6);gulvplan('gulv',x0,x1,yf,yb,0,gu)
    lo=M('loft',(.50,.50,.47),.8,tex='plastered_wall_04',ts=2.,farve=False,nor=.5);gulvplan('loft',x0,x1,yf,yb,h,lo).visible_shadow=False
    if bag:
        me=bpy.data.meshes.new('bag');me.from_pydata([(x0,yf,0),(x1,yf,0),(x1,yf,h),(x0,yf,h),(x0,yb,0),(x0,yb,h),(x1,yb,0),(x1,yb,h)],[],[(0,1,2,3),(0,4,5,3),(1,6,7,2)]);ob('bagvaeg',me,M('bagv',(.42,.43,.41),.7),kant=0).visible_shadow=False
def lysroer(g='R',loc=(0,-1.1,2.36),L=1.25,w=60,rot=0):
    a=areal(g,(loc[0],loc[1],loc[2]-.03),(loc[0],loc[1],0),L if not rot else .10,.10 if not rot else L,w)
    for d in(-.045,.045):
        c=cyl('roer%s%.3f'%(g,d),.013,L,(loc[0]+(d if rot else 0),loc[1]+(0 if rot else d),loc[2]),lys('roerlys',s=9),rot=(0,0,0) if rot else (0,0,rad(90)),seg=24);gruppe(g,c)
    boks('armatur',L+.06 if not rot else .16,.16 if not rot else L+.06,.05,(loc[0],loc[1],loc[2]+.045),M('armatur',(.6,.6,.58),.4,smudge=.2),.008);return a

# ---------------------------------------------------------------- UV- og maskepas, saa tryk kan laegges paa toej og ting bagefter
def uvpas(navn,ting,skala=1.,mspp=24):
    """ting: {nr 1..8: [objekter]}. Skriver navn_uv.exr (u,v,nr/8 uden kantudjaevning) og navn_ma.exr (blød maske)"""
    s=bpy.context.scene;c=s.cycles;gem=[(o,[m for m in o.data.materials]) for o in bpy.data.objects if o.type in('MESH','CURVE') and not o.hide_render];nr={id(o):k for k,v in ting.items() for o in v};sk=sort()
    def em(n,maske):
        m,nt,nd,L,ou=_nt(f'uv{n}{maske}');e=nd('Emission');L(e.outputs[0],ou.inputs[0])
        if maske: e.inputs[0].default_value=(1,1,1,1)
        else:
            t=nd('TexCoord');sp=nd('SeparateXYZ');cb=nd('CombineColor');L(t.outputs['UV'],sp.inputs[0]);L(sp.outputs[0],cb.inputs[0]);L(sp.outputs[1],cb.inputs[1]);cb.inputs[2].default_value=n/8;L(cb.outputs[0],e.inputs[0])
        return m
    for v in LG.values():
        for o in v: o.hide_render=True
    verden(0);cd=s.camera.data;dof=cd.dof.use_dof;den=c.use_denoising;c.use_denoising=False;fw=s.render.filter_size
    for maske in(0,1):
        mm={k:em(k,maske) for k in ting}
        for o,ms in gem:
            for i in range(len(ms)): o.data.materials[i]=mm[nr[id(o)]] if id(o) in nr else sk
        cd.dof.use_dof=dof and bool(maske);s.render.filter_size=fw if maske else .01;c.samples=mspp if maske else 1;s.render.resolution_percentage=int(round(100*skala));s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.exr_codec='ZIP';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='32' if not maske else '16';s.view_settings.view_transform='Raw';s.render.filepath=f"{PL}/{navn}_{'ma' if maske else 'uv'}.exr";bpy.ops.render.render(write_still=True)
    for o,ms in gem:
        for i,m in enumerate(ms): o.data.materials[i]=m
    c.use_denoising=den;cd.dof.use_dof=dof;s.render.filter_size=fw
