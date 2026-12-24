"""køleskabet: elleve ægte Faxe Kondi-dåser som holdfoto. Laver stille billeder (lys, rim, nærbillede), som s2.py bagefter flytter kameraet hen over.
python3 koel.py PLADE [pct] [spp]     PLADE = hold | rim | kap | kaprim"""
import sti,os,sys,math,time
S=sti.ROD+'/';T=sti.TING
import numpy as np,skia,maerker,bpy
from mathutils import Vector,Matrix,Euler
UD=S+'koel/';os.makedirs(UD,exist_ok=True);PL=sys.argv[1];PCT=int(sys.argv[2]) if len(sys.argv)>2 else 100;SPP=int(sys.argv[3]) if len(sys.argv)>3 else 48;t0=time.time()
R_,HC=.0287,.1445                                                    # slank 33 cl dåse: 57 mm bred, 145 mm høj
TF=lambda n:skia.Typeface.MakeFromFile(f'{T}/ttf/{n}.ttf')
def etiket(nr):
    f=f'{UD}e{nr}.png'
    if os.path.exists(f): return f
    W,H=2048,1420;s=skia.Surface(W,H);c=s.getCanvas()
    if nr<=11:
        c.clear(0xFF0F4634);p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[0xFF1B6148,0xFF0C3B2B]));c.drawRect(skia.Rect.MakeWH(W,H),p)
        for k in (.25,.75):
            c.save();c.translate(W*k,H*.43);c.rotate(-9);maerker.logo(c,'faxe-kondi',0,0,690,skygge=None);c.restore()
            F=skia.Font(TF('anton'),330);n=str(nr);w=F.measureText(n);c.drawString(n,W*k-w/2,H*.93,F,skia.Paint(AntiAlias=True,Color=0xFFFFED00))
        c.drawRect(skia.Rect.MakeXYWH(0,0,W,16),skia.Paint(Color=0xFFFFED00));c.drawRect(skia.Rect.MakeXYWH(0,H-16,W,16),skia.Paint(Color=0xFFFFED00))
    else:
        c.clear(0xFF74787C)
        for k in (.25,.75): F=skia.Font(TF('anton'),250);n='B-HOLD';w=F.measureText(n);c.drawString(n,W*k-w/2,H*.56,F,skia.Paint(AntiAlias=True,Color=0xFFC9CDD1))
    s.makeImageSnapshot().save(f,skia.kPNG);return f
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';RIM=PL.endswith('rim')
class N:
    def __init__(s,m): m.use_nodes=True;s.t=m.node_tree;s.b=s.t.nodes['Principled BSDF'];s.ud=s.t.nodes['Material Output']
    def n(s,typ,**k):
        o=s.t.nodes.new(typ)
        for a,v in k.items():
            if a in o.inputs: o.inputs[a].default_value=v
            elif a.replace('_',' ') in o.inputs: o.inputs[a.replace('_',' ')].default_value=v
            else: setattr(o,a,v)
        return o
    def l(s,a,b): s.t.links.new(a,b)
def mat(navn,f=(.8,.8,.8),r=.5,**k):
    m=bpy.data.materials.new(navn);q=N(m);q.b.inputs['Base Color'].default_value=(*f,1);q.b.inputs['Roughness'].default_value=r
    for a,v in k.items(): q.b.inputs[a.replace('_',' ')].default_value=v
    return m
def dug(q,kraft=1.):
    """dråber af kondens: to størrelser celler, hver med sin egen radius, som buler ud"""
    co=q.n('ShaderNodeTexCoord');H=None
    for sk,rmax,h in ((150.,.42,1.),(380.,.36,.5)):
        v=q.n('ShaderNodeTexVoronoi',Scale=sk,Randomness=1.);q.l(co.outputs['Object'],v.inputs['Vector']);sp=q.n('ShaderNodeSeparateColor');q.l(v.outputs['Color'],sp.inputs[0])
        rad=q.n('ShaderNodeMath',operation='MULTIPLY');q.l(sp.outputs[0],rad.inputs[0]);rad.inputs[1].default_value=rmax;d=q.n('ShaderNodeMath',operation='DIVIDE');q.l(v.outputs['Distance'],d.inputs[0]);q.l(rad.outputs[0],d.inputs[1])
        k=q.n('ShaderNodeMath',operation='MULTIPLY');q.l(d.outputs[0],k.inputs[0]);q.l(d.outputs[0],k.inputs[1]);e=q.n('ShaderNodeMath',operation='SUBTRACT',use_clamp=True);e.inputs[0].default_value=1.;q.l(k.outputs[0],e.inputs[1]);ro=q.n('ShaderNodeMath',operation='SQRT');q.l(e.outputs[0],ro.inputs[0])
        g=q.n('ShaderNodeMath',operation='MULTIPLY');q.l(ro.outputs[0],g.inputs[0]);q.l(rad.outputs[0],g.inputs[1]);g2=q.n('ShaderNodeMath',operation='MULTIPLY');q.l(g.outputs[0],g2.inputs[0]);g2.inputs[1].default_value=h/sk*2.2
        if H is None: H=g2.outputs[0]
        else: a=q.n('ShaderNodeMath',operation='MAXIMUM');q.l(H,a.inputs[0]);q.l(g2.outputs[0],a.inputs[1]);H=a.outputs[0]
    b=q.n('ShaderNodeBump',Strength=min(1.,.95*kraft),Distance=1.);q.l(H,b.inputs['Height']);return b.outputs[0]
def rim(q,maengde=.62):
    """rim: hvide krystaller ovenpå, tættest forneden og i pletter"""
    if not RIM: return
    co=q.n('ShaderNodeTexCoord');no=q.n('ShaderNodeTexNoise',Scale=26.,Detail=9.,Roughness=.68);q.l(co.outputs['Object'],no.inputs['Vector']);se=q.n('ShaderNodeSeparateXYZ');q.l(co.outputs['Object'],se.inputs[0]);mr=q.n('ShaderNodeMapRange');mr.inputs['From Min'].default_value=0.;mr.inputs['From Max'].default_value=.15;mr.inputs['To Min'].default_value=.30;mr.inputs['To Max'].default_value=-.02;q.l(se.outputs[2],mr.inputs['Value'])
    a=q.n('ShaderNodeMath',operation='ADD');q.l(no.outputs[0],a.inputs[0]);q.l(mr.outputs[0],a.inputs[1]);cr=q.n('ShaderNodeMapRange');cr.inputs['From Min'].default_value=1-maengde+.06;cr.inputs['From Max'].default_value=1-maengde+.24;q.l(a.outputs[0],cr.inputs['Value'])
    vo=q.n('ShaderNodeTexVoronoi',Scale=900.);q.l(co.outputs['Object'],vo.inputs['Vector']);bu=q.n('ShaderNodeBump',Strength=.8,Distance=.0011);q.l(vo.outputs['Distance'],bu.inputs['Height']);d=q.n('ShaderNodeBsdfPrincipled');d.inputs['Base Color'].default_value=(.88,.95,1.,1);d.inputs['Roughness'].default_value=.55;d.inputs['Subsurface Weight'].default_value=.25;d.inputs['Subsurface Radius'].default_value=(.002,.003,.004);d.inputs['Sheen Weight'].default_value=.4;q.l(bu.outputs[0],d.inputs['Normal'])
    m=q.n('ShaderNodeMixShader');q.l(cr.outputs[0],m.inputs[0]);s=q.ud.inputs[0].links[0].from_socket;q.l(s,m.inputs[1]);q.l(d.outputs[0],m.inputs[2]);q.l(m.outputs[0],q.ud.inputs[0])
def drej(navn,P,n=96,uv=None,bule=None):
    vs=[(r*math.cos(2*math.pi*j/n),r*math.sin(2*math.pi*j/n),z) for r,z in P for j in range(n+1)];fs=[];U=[];w=n+1
    for i in range(len(P)-1):
        for j in range(n):
            fs.append((i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j))
            if uv: v=lambda z:(z-uv[0])/(uv[1]-uv[0]);U+=[(j/n,v(P[i][1])),((j+1)/n,v(P[i][1])),((j+1)/n,v(P[i+1][1])),(j/n,v(P[i+1][1]))]
    if bule: vs=[bule(*q) for q in vs]
    me=bpy.data.meshes.new(navn);me.from_pydata(vs,[],fs)
    if uv:
        u=me.uv_layers.new(name='u')
        for l,q in enumerate(U): u.data[l].uv=q
    for p in me.polygons: p.use_smooth=True
    return me
KROP=[(.0215,.0),(.0235,.0),(.0252,.0025),(.0280,.0085),(R_,.0115)]+[(R_,.0115+(.1235-.0115)*k/14) for k in range(1,15)];HALS=[(R_,.1235),(.0283,.1272),(.0262,.1335),(.0256,.1365),(.0259,.1385),(.0266,.1392),(.0269,.1405),(.0266,.1418),(.0259,.1415),(.0253,.1385),(.0246,.1372),(.0225,.1378),(.0002,.1380)]
ALU=mat('alu',(.80,.82,.84),.24,Metallic=1.)
def daase(nr,x,y,z,rot=0.,vip=None,bule=None):
    e=etiket(nr);m=bpy.data.materials.get(f'e{nr}')
    if m is None:
        m=mat(f'e{nr}',(1,1,1),.30,Metallic=.62 if nr<=11 else .2,Coat_Weight=.5,Coat_Roughness=.05);q=N(m);ti=q.n('ShaderNodeTexImage');ti.image=bpy.data.images.load(e);q.l(ti.outputs[0],q.b.inputs['Base Color'])
        if nr<=11: b=dug(q);q.l(b,q.b.inputs['Normal']);q.l(b,q.b.inputs['Coat Normal']);rim(q)
    k=bpy.data.objects.new(f'd{nr}',drej('krop',KROP,uv=(.0085,.1235),bule=bule));h=bpy.data.objects.new(f'h{nr}',drej('hals',HALS,bule=bule));k.data.materials.append(m);h.data.materials.append(ALU)
    fl=bpy.data.objects.new('flig',drej('flig',[(.0002,.0),(.0078,.0),(.0086,.0008),(.0078,.0016),(.0002,.0016)],n=28));fl.data.materials.append(ALU);fl.location=(0,-.004,.1385);fl.scale=(.95,1.55,1);far=bpy.data.objects.new('far',None)
    for o in (k,h,fl,far): sc.collection.objects.link(o)
    for o in (k,h,fl): o.parent=far
    M=Matrix.Translation((x,y,z))@(vip.to_matrix().to_4x4() if vip else Matrix())@Matrix.Rotation(rot-math.pi,4,'Z');far.matrix_world=M;return far
def kasse(navn,x0,x1,y0,y1,z0,z1,m,rund=0.):
    me=bpy.data.meshes.new(navn);v=[(x,y,z) for x in (x0,x1) for y in (y0,y1) for z in (z0,z1)];me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.materials.append(m);o=bpy.data.objects.new(navn,me);sc.collection.objects.link(o)
    if rund: b=o.modifiers.new('b','BEVEL');b.width=rund;b.segments=4;[setattr(p,'use_smooth',True) for p in me.polygons]
    return o
# rummet
XB,YB,ZT,ZN=.255,.36,.700,-.52
vaeg=mat('vaeg',(.50,.60,.66),.42);q=N(vaeg);co=q.n('ShaderNodeTexCoord');wv=q.n('ShaderNodeTexWave',wave_type='BANDS',bands_direction='X',Scale=13.);wv.wave_profile='SIN';q.l(co.outputs['Object'],wv.inputs['Vector']);nn=q.n('ShaderNodeTexNoise',Scale=900.);q.l(co.outputs['Object'],nn.inputs['Vector']);b1=q.n('ShaderNodeBump',Strength=.45,Distance=.004);q.l(wv.outputs[1],b1.inputs['Height']);b2=q.n('ShaderNodeBump',Strength=.10,Distance=.0006);q.l(nn.outputs[0],b2.inputs['Height']);q.l(b1.outputs[0],b2.inputs['Normal']);q.l(b2.outputs[0],q.b.inputs['Normal']);rim(q,.44)
glat=mat('glat',(.58,.67,.72),.35)
kasse('bag',-XB,XB,YB,YB+.02,ZN,ZT,vaeg);kasse('v',-XB-.02,-XB,-.02,YB,ZN,ZT,glat);kasse('h',XB,XB+.02,-.02,YB,ZN,ZT,glat);kasse('t',-XB,XB,-.02,YB,ZT,ZT+.02,glat);kasse('b',-XB,XB,-.02,YB,ZN-.02,ZN,glat)
def glas(navn,ton=(.86,.97,.96)):
    m=bpy.data.materials.new(navn);q=N(m);q.t.nodes.remove(q.b);tr=q.n('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*ton,1);gl=q.n('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.03;fr=q.n('ShaderNodeFresnel');fr.inputs[0].default_value=1.52;mx=q.n('ShaderNodeMixShader');q.l(fr.outputs[0],mx.inputs[0]);q.l(tr.outputs[0],mx.inputs[1]);q.l(gl.outputs[0],mx.inputs[2]);q.l(mx.outputs[0],q.ud.inputs[0]);return m
GL=glas('glas');liste=mat('liste',(.88,.91,.93),.22,Coat_Weight=.4);krom=mat('krom',(.86,.88,.90),.13,Metallic=1.)
def hylde(z,y0=.0,y1=YB-.01): kasse('g',-XB+.004,XB-.004,y0+.004,y1,z-.0055,z,GL);kasse('l',-XB+.002,XB-.002,y0-.010,y0+.005,z-.020,z+.0035,liste,.0025);kasse('k',-XB+.002,XB-.002,y0-.0112,y0-.0098,z-.0125,z-.0045,krom)
hylde(0.);TR=.058;kasse('trin',-.222,.222,.105,.30,.0005,TR,mat('trin',(.86,.93,.97),.42,Transmission_Weight=.0,Subsurface_Weight=.3),.006);hylde(-.262)
# holdet: seks bagest på trinnet, fem forrest, anføreren (10) i midten
rng=np.random.default_rng(11);A=.0628;BAG=[1,2,5,4,3,6];FOR=[7,8,10,9,11]
for i,n in enumerate(BAG): daase(n,(i-2.5)*A,.150+rng.uniform(-.003,.003),TR,math.radians(180+rng.uniform(-9,9)-(i-2.5)*2.4))
for i,n in enumerate(FOR): daase(n,(i-2)*A,.062+rng.uniform(-.003,.003),0,math.radians(180+rng.uniform(-7,7)-(i-2)*2.4) if n!=10 else math.radians(180))
# anførerbindet
bs=skia.Surface(2048,256);bc=bs.getCanvas();bc.clear(0xFFF4F6F8);F=skia.Font(TF('inter-900'),215);[bc.drawString('C',2048*k-F.measureText('C')/2,206,F,skia.Paint(AntiAlias=True,Color=0xFF0B0C0E)) for k in (.25,.75)];[bc.drawRect(skia.Rect.MakeXYWH(0,yy,2048,20),skia.Paint(Color=0xFFD6002F)) for yy in (0,236)];bs.makeImageSnapshot().save(UD+'bind.png',skia.kPNG)
bi=bpy.data.objects.new('bind',drej('bind',[(R_+.0004,.0930),(R_+.0013,.0933),(R_+.0013,.1157),(R_+.0004,.1160)],uv=(.0930,.1160)));m=mat('bind',(1,1,1),.8,Sheen_Weight=.3);q=N(m);ti=q.n('ShaderNodeTexImage');ti.image=bpy.data.images.load(UD+'bind.png');q.l(ti.outputs[0],q.b.inputs['Base Color']);rim(q,.40);bi.data.materials.append(m);sc.collection.objects.link(bi);bi.matrix_world=Matrix.Translation((0,.062,0))
# bolden
def boldtekstur():
    """klassisk bold: 12 sorte femkanter og 20 hvide sekskanter på en kugle, med syning"""
    f=(1+5**.5)/2;P=np.array([(0,a,b*f) for a in (-1,1) for b in (-1,1)]+[(a,b*f,0) for a in (-1,1) for b in (-1,1)]+[(b*f,0,a) for a in (-1,1) for b in (-1,1)],float);P/=np.linalg.norm(P,axis=1)[:,None]
    D=P@P.T;nb=D>.4;X=[(P[a]+P[b]+P[c]) for a in range(12) for b in range(a+1,12) for c in range(b+1,12) if nb[a,b] and nb[b,c] and nb[a,c]];X=np.array(X);X/=np.linalg.norm(X,axis=1)[:,None];C=np.concatenate([P,X]);d=np.array([2.32743843]*12+[2.26728394]*20)
    H,W=1024,2048;th,la=np.meshgrid((np.arange(W)+.5)/W*2*np.pi,np.pi/2-(np.arange(H)+.5)/H*np.pi);q=np.stack([np.cos(la)*np.cos(th),np.cos(la)*np.sin(th),np.sin(la)],-1).reshape(-1,3);k=q@C.T;t=np.where(k>.05,d/np.maximum(k,.05),99.);i=t.argmin(1);t.sort(axis=1);s_=(t[:,1]-t[:,0]).reshape(H,W);i=i.reshape(H,W)
    som=np.clip(s_/.030,0,1);r=np.random.default_rng(5);import cv2;sn=cv2.GaussianBlur(r.random((H,W)),(0,0),30);sn=(sn-sn.min())/(sn.max()-sn.min());B=np.where((i<12)[...,None],(.022,.023,.026),(.80,.81,.80))*(.55+.45*som)[...,None]*(1-.12*sn)[...,None];h=np.sqrt(np.clip(s_/.11,0,1))
    for n,I in (('bold',np.power(B,1/2.2)),('boldh',np.repeat(h[...,None],3,2))): cv2.imwrite(UD+n+'.png',(np.clip(I[...,::-1],0,1)*65535).astype(np.uint16))
boldtekstur();RB=.0300;n1,n2=96,48;me=drej('bold',[(max(1e-5,RB*math.cos(-math.pi/2+math.pi*k/n2)),RB*math.sin(-math.pi/2+math.pi*k/n2)) for k in range(n2+1)],n=n1,uv=(-RB,RB))
u=me.uv_layers['u']
for l in me.loops: z=me.vertices[l.vertex_index].co.z;u.data[l.index].uv[1]=.5+math.asin(max(-1,min(1,z/RB)))/math.pi
bo=bpy.data.objects.new('bold',me);sc.collection.objects.link(bo);m=mat('bold',(1,1,1),.36,Coat_Weight=.35,Coat_Roughness=.12);q=N(m);ti=q.n('ShaderNodeTexImage');ti.image=bpy.data.images.load(UD+'bold.png');q.l(ti.outputs[0],q.b.inputs['Base Color']);th=q.n('ShaderNodeTexImage');th.image=bpy.data.images.load(UD+'boldh.png');th.image.colorspace_settings.name='Non-Color';bu=q.n('ShaderNodeBump',Strength=1.,Distance=.0011);q.l(th.outputs[0],bu.inputs['Height']);q.l(bu.outputs[0],q.b.inputs['Normal']);q.l(bu.outputs[0],q.b.inputs['Coat Normal']);rim(q,.46);me.materials.append(m)
bo.matrix_world=Matrix.Translation((.0345,.0060,RB+.0002))@Euler((.55,.30,.95)).to_matrix().to_4x4()
# b-holdet på hylden nedenunder: gråt og bulet
def bule(s):
    r=np.random.default_rng(s);a0,z0,k,b=r.uniform(-2.2,-.9),r.uniform(.045,.085),r.uniform(.006,.011),r.uniform(-.004,.004)
    def f(x,y,z): a=math.atan2(y,x);d=math.exp(-((math.atan2(math.sin(a-a0),math.cos(a-a0)))/.55)**2-((z-z0)/.022)**2);R=math.hypot(x,y);n=max(0,R-k*d)/max(R,1e-6);return (x*n+b*z/.1,y*n,z)
    return f
for i,(x,y,ro,v) in enumerate([(-.165,.10,.3,None),(-.080,.07,.2,Euler((0,math.radians(96),.35))),(.062,.12,.9,None),(.138,.075,-.2,None)]): daase(20+i,x,y,-.262+(R_ if v else 0),math.radians(-90)+ro,v,bule(i+2)) if False else daase(12,x,y,-.262+(R_ if v else 0),math.radians(180)+ro*.6,v,bule(i+2))
# lys: panel i loftet, to stribelys i siderne lige foran (giver de lange lyse streger på dåserne)
def areal(n,loc,ret,b,h,w,f=(1,1,1)): l=bpy.data.lights.new(n,'AREA');l.shape='RECTANGLE';l.size,l.size_y=b,h;l.energy=w;l.color=f;o=bpy.data.objects.new(n,l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=Vector(ret).to_track_quat('-Z','Y').to_euler();return o
areal('top',(0,.15,ZT-.012),(0,.02,-1),.42,.20,4.6,(.88,.95,1.));areal('sv',(-XB+.006,-.006,.16),(1,.42,0),.030,.80,2.1,(.95,.98,1.));areal('sh',(XB-.006,-.006,.16),(-1,.42,0),.030,.80,2.1,(.95,.98,1.));areal('bagn',(0,.28,.40),(0,1,-.2),.4,.3,.35,(.72,.88,1.))
pan=kasse('panel',-.19,.19,.06,.25,ZT-.010,ZT-.003,mat('panel',(1,1,1),.4,Emission_Color=(.92,.97,1,1),Emission_Strength=5.))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.80,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.035
ca=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',ca);sc.collection.objects.link(co);sc.camera=co;ca.sensor_fit='HORIZONTAL'
KAP=PL.startswith('kap')
if KAP: RX,RY=1188,2112;co.location=(-.055,-.40,.128);ma=Vector((.004,.06,.108));co.rotation_euler=(ma-co.location).to_track_quat('-Z','Y').to_euler();ca.angle=math.radians(20.5);ca.dof.use_dof=True;ca.dof.focus_distance=.435;ca.dof.aperture_fstop=5.6;ca.shift_y=.14
else: RX,RY=1188,3040;co.location=(0,-1.16,.205);co.rotation_euler=(math.radians(90),0,0);ca.angle=2*math.atan(.232/1.20);ca.shift_y=-.17*1.0;ca.dof.use_dof=True;ca.dof.focus_distance=1.215;ca.dof.aperture_fstop=5.6
sc.render.resolution_x,sc.render.resolution_y=RX,RY;sc.render.resolution_percentage=PCT;sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='16'
sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.03;sc.cycles.max_bounces=7;sc.cycles.transparent_max_bounces=12;sc.cycles.sample_clamp_indirect=4.;sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TR','4'))
sc.render.filepath=f'{UD}{PL}{"" if PCT>=90 else "_p"}.exr';bpy.ops.render.render(write_still=True);print('koel',PL,PCT,round(time.time()-t0,1),'s',flush=True)
