"""redningskransen, linen og matroshuen til søgelyset. Samme kamera, samme søgelys og samme bølger som i s6.py. Gemmer farve, alfa og dybde for hvert billede."""
import sti,os,sys,math,time
S=sti.ROD+'/'
import numpy as np,bpy,s6
from mathutils import Vector,Matrix,Euler
H=S+'hent/';UD=S+'ring/';os.makedirs(UD,exist_ok=True);A=sys.argv[1:];FPS=30
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.render.fps=30
bpy.ops.import_scene.gltf(filepath=f'{H}m/lifebuoy/lifebuoy.gltf');ring=[x for x in bpy.context.selected_objects if x.type=='MESH'][0];ring.parent=None
V=np.array([v.co[:] for v in ring.data.vertices]);mid=(V.min(0)+V.max(0))/2;mid[2]=-.0415
for v in ring.data.vertices: q=v.co-Vector(mid);v.co=Vector((q.x,q.z,-q.y))*1.28*1.0          # ligger nu fladt med aksen opad
print('krans',np.array([v.co[:] for v in ring.data.vertices]).min(0).round(3),np.array([v.co[:] for v in ring.data.vertices]).max(0).round(3))
for m in ring.data.materials:
    for n in m.node_tree.nodes:
        if n.type=='BSDF_PRINCIPLED': n.inputs['Coat Weight'].default_value=.6;n.inputs['Coat Roughness'].default_value=.12
def mat(n,f,r,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*f,1);b.inputs['Roughness'].default_value=r
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
# matroshuen: drejet profil, hvid puld, sort bånd med guldbogstaver
import skia
sk=skia.Surface(2048,128);c=sk.getCanvas();c.clear(0xFF07080A);f=skia.Font(skia.Typeface.MakeFromFile(sti.TING+'/ttf/inter-900.ttf'),84);t_='MATROS';b_=sum(f.measureText(x)+16 for x in t_);
for off in (512,1536):
    x=off-b_/2
    for ch in t_: c.drawString(ch,x,95,f,skia.Paint(AntiAlias=True,Color=0xFFD9A93A));x+=f.measureText(ch)+16
sk.makeImageSnapshot().save(UD+'baand.png',skia.kPNG)
def drej(navn,P,n=160,uv=False,puf=0.):
    vs,fs,uvs=[],[],[];r=np.random.default_rng(3);ph=r.uniform(0,6.28,6)
    for i,(rad,z) in enumerate(P):
        for j in range(n): a=2*math.pi*j/n;d=puf*rad*(math.sin(5*a+ph[0])*.5+math.sin(9*a+ph[1])*.35+math.sin(17*a+ph[2])*.22)*min(1,rad/.1);vs.append(((rad+d)*math.cos(a),(rad+d)*math.sin(a),z+d*.6))
    for i in range(len(P)-1):
        for j in range(n): k=(j+1)%n;fs.append((i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j));uvs+= [(j/n,i/(len(P)-1)),((j+1)/n,i/(len(P)-1)),((j+1)/n,(i+1)/(len(P)-1)),(j/n,(i+1)/(len(P)-1))]
    me=bpy.data.meshes.new(navn);me.from_pydata(vs,[],fs);u=me.uv_layers.new(name='u')
    for l,q in enumerate(uvs): u.data[l].uv=q
    for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new(navn,me);sc.collection.objects.link(o);return o
hue=bpy.data.objects.new('hue',None);sc.collection.objects.link(hue)
def kur(P,k=10):
    P=np.array(P,float);O=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for t in np.linspace(0,1,k,endpoint=False): O.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    return [tuple(x) for x in O]+[tuple(P[-1])]
puld=drej('puld',kur([(.150,.066),(.158,.076),(.186,.092),(.207,.116),(.210,.138),(.192,.156),(.13,.165),(.05,.160),(.001,.157)]),puf=.028);puld.data.materials.append(mat('stof',(.86,.86,.82),.85,Sheen_Weight=.3));
nt=puld.data.materials[0].node_tree;no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=420;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.18;bu.inputs['Distance'].default_value=.002;nt.links.new(no.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
bd=drej('baand',[(.152,.0),(.156,.002),(.156,.068),(.152,.073)],n=128);m=mat('baand',(.02,.02,.02),.55);nt=m.node_tree;ti=nt.nodes.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(UD+'baand.png');nt.links.new(ti.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);bd.data.materials.append(m)
indre=drej('foer',[(.150,.001),(.148,.045),(.001,.05)],n=64);indre.data.materials.append(mat('foer',(.05,.05,.055),.9))
def snip(navn,a0,l,sv):
    vs,fs=[],[];n=26;b=.016
    for i in range(n): k=i/(n-1);r=.154+l*k;a=a0+sv*k*k+.05*math.sin(7*k);z=.022-.045*k+.012*math.sin(9*k+a0);x,y=r*math.cos(a),r*math.sin(a);nx,ny=-math.sin(a),math.cos(a);vs+=[(x-nx*b,y-ny*b,z),(x+nx*b,y+ny*b,z+.004)]
    for i in range(n-1): fs.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new(navn);me.from_pydata(vs,[],fs);o=bpy.data.objects.new(navn,me);sc.collection.objects.link(o);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.0016;me.materials.append(bd.data.materials[0] if False else mat(navn,(.012,.012,.014),.5));return o
for o in (puld,bd,indre,snip('s1',.35,.34,-.75),snip('s2',.15,.28,-.45)): o.parent=hue
HSK=1.5;hue.scale=(HSK,)*3
# linen
cu=bpy.data.curves.new('line','CURVE');cu.dimensions='3D';cu.bevel_depth=.0125;cu.resolution_u=6;sp=cu.splines.new('POLY');NL=48;sp.points.add(NL-1);line=bpy.data.objects.new('line',cu);sc.collection.objects.link(line);cu.materials.append(mat('reb',(.62,.52,.36),.9))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.25,.75,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.012
l=bpy.data.lights.new('sl','SPOT');l.energy=2100;l.color=(1,.96,.86);l.spot_size=2*s6.KEG;l.spot_blend=.3;l.shadow_soft_size=.18;lo=bpy.data.objects.new('sl',l);sc.collection.objects.link(lo);lo.location=s6.LP
vl=bpy.data.lights.new('vand','AREA');vl.energy=9;vl.size=2.2;vl.color=(.10,.85,.80);vo=bpy.data.objects.new('vand',vl);sc.collection.objects.link(vo);vo.location=(0,3,-.35);vo.rotation_euler=(math.pi,0,0)
ca=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',ca);sc.collection.objects.link(co);sc.camera=co;ca.sensor_fit='VERTICAL';ca.angle=math.radians(s6.FOV);ca.clip_start=.02
dl=bpy.data.lights.new('daek','AREA');dl.energy=26;dl.size=.8;dl.color=(1,.80,.56);do=bpy.data.objects.new('daek',dl);sc.collection.objects.link(do);do.location=(1.5,-1.0,3.3);do.rotation_euler=(Vector((0,2.2,.6))-do.location).to_track_quat('-Z','Y').to_euler()
def boelge(x,y,t):
    h,U,C=s6.H1.paa(t+40,lod=(6.,));n=s6.H1.n;f=s6.H1.flis;g=lambda I:I[int(round(y/f*n))%n,int(round(x/f*n))%n]
    return float(g(h)),g(U[0])[:2]
LA,MAT,T0=s6.LA,s6.MAT,s6.MB+.02
def krans(t):
    if t<LA:
        k=(t-T0)/(LA-T0);p=Vector((s6.mix(-.55,.02,k),s6.mix(.55,3.0,k),s6.mix(1.75,.02,k)+4*.42*k*(1-k)));e=(math.radians(68*(1-k)**1.2),math.radians(-24*(1-k)),0);sn=-5.2*(LA-t)
    else:
        q=t-LA;h,(gx,gy)=boelge(.02,3.0,t);p=Vector((.02+.05*q,3.0+.03*q,h*math.exp(-0)*min(1,.4+q)-.085*math.exp(-4.2*q)*math.cos(9.5*q)+.005));e=(math.atan(gy)*.8+.20*math.exp(-3.1*q)*math.sin(8.5*q),-math.atan(gx)*.8+.13*math.exp(-3*q)*math.sin(7*q+1),0);sn=.55*q*math.exp(-.25*q)
    return Matrix.Translation(p)@Euler(e).to_matrix().to_4x4()@Matrix.Rotation(sn+2.55,4,'Z')
HP=(.41,2.12);HV=-36
def hat(t):
    t0=MAT-.36
    if t<MAT: k=max(0,(t-t0)/(MAT-t0));h,_=boelge(*HP,MAT);p=Vector((s6.mix(.95,HP[0],k),s6.mix(1.9,HP[1],k),s6.mix(2.25,h-.01,k*k)));e=(math.radians(-30*(1-k)+HV),math.radians(26*(1-k)),0);sn=-2.2*(MAT-t)
    else: q=t-MAT;h,(gx,gy)=boelge(*HP,t);p=Vector((HP[0]+.04*q,HP[1]+.03*q,h-.012-.055*math.exp(-5*q)*math.sin(11*q)));e=(math.atan(gy)*.5+math.radians(HV)+.20*math.exp(-3.5*q)*math.sin(10*q),-math.atan(gx)*.8+.12*math.exp(-3*q)*math.sin(9*q),0);sn=.10*math.sin(1.4*q)
    return Matrix.Translation(p+Vector((0,0,.035)))@Euler(e).to_matrix().to_4x4()@Matrix.Rotation(sn+.16,4,'Z')@Matrix.Scale(HSK,4)
def kamera(t):
    ch,p,ru=s6.kam(t);c,s=math.cos(ru),math.sin(ru);sp_,cp=math.sin(p),math.cos(p);ned=Vector((0,-sp_,-cp));hoe=Vector((1,0,0));R=c*hoe-s*ned;D=s*hoe+c*ned;F_=Vector((0,cp,-sp_));M=Matrix((R,-D,-F_)).transposed().to_4x4();M.translation=Vector((0,0,ch));return M
def sigt(t): tx,ty=s6.sigte(t);return Matrix.Translation(lo.location)@(Vector((tx,ty,0))-lo.location).to_track_quat('-Z','Y').to_matrix().to_4x4()
for o in (ring,hue,co,lo): o.rotation_mode='QUATERNION'
def saet(t):
    """stillingen lige før, i og lige efter billedet, så kameraet giver bevægelsessløring"""
    for o,f in ((co,kamera),(lo,sigt),(ring,lambda q:krans(max(q,T0))),(hue,hat)):
        o.animation_data_clear();fr=None
        for n,d in ((9,-1/30),(10,0),(11,1/30)):
            l_,q,z=f(t+d).decompose()
            if fr is not None and fr.dot(q)<0: q.negate()
            o.location,o.rotation_quaternion,o.scale=l_,q,z;fr=q.copy()
            for e in ('location','rotation_quaternion'): o.keyframe_insert(e,frame=n)
    sc.frame_set(10);bpy.context.view_layer.update()
    a=ring.matrix_world@Vector((-.36,-.36,.0));b=Vector((-.62,.35,1.62));sl=.10 if t<LA else .10+.55*min(1,(t-LA)*1.6);
    for i in range(NL): k=i/(NL-1);q=a.lerp(b,k);q.z-=4*sl*k*(1-k)*(1.6 if t>LA else .8);q.x-=.22*math.sin(math.pi*k)*(1 if t>LA else .3);q.z=max(q.z,-.05);sp.points[i].co=(*q,1)
sc.render.film_transparent=True;sc.render.resolution_x,sc.render.resolution_y=1080,1920;vl_=sc.view_layers[0];vl_.use_pass_z=True;sc.view_settings.view_transform='Raw';sc.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(sc.render.image_settings,'media_type') else None;sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER';sc.render.image_settings.color_depth='16'
sc.cycles.samples=int(os.environ.get('SP','20'));sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.08;sc.cycles.max_bounces=4;sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TR','4'));sc.render.use_persistent_data=True
def alle(o): return [o]+[c for k in o.children for c in alle(k)]
F0,F1=int(math.ceil(T0*FPS)),int(round(s6.SEK*FPS))
if A and A[0]=='still': FR=[int(round(float(x)*FPS)) for x in A[1:]]
else: a,b=(int(A[0]),int(A[1])) if len(A)>1 else (0,1);FR=[i for i in range(F0,F1) if i%b==a]
for i in FR:
    if os.path.exists(f'{UD}{i:03d}.exr') and not(A and A[0]=='still'): continue
    t=i/FPS;t1=time.time();saet(t);sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.45
    for o in alle(hue): o.hide_render=t<MAT-.36
    bpy.context.view_layer.update();X,Y=[],[];from bpy_extras.object_utils import world_to_camera_view as wc
    for o in [ring,line]+(alle(hue) if t>=MAT-.36 else []):
        if o.type=='EMPTY': continue
        for q in (o.bound_box if o.type!='CURVE' else [p.co[:3] for p in sp.points]):
            v=wc(sc,co,o.matrix_world@Vector(q));
            if v.z>.05: X.append(v.x);Y.append(v.y)
    sc.render.use_border=True;sc.render.use_crop_to_border=False;kl=lambda v:min(1,max(0,v));sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=kl(min(X)-.05),kl(max(X)+.05),kl(min(Y)-.05),kl(max(Y)+.05)
    sc.render.filepath=f'{UD}{i:03d}.exr';bpy.ops.render.render(write_still=True);print('billede',i,round(time.time()-t1,1),'s',flush=True)
