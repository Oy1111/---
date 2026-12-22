import sys,json,time
from world import *
from scipy.interpolate import PchipInterpolator as PC
W_,H_=540,960
rnd=random.Random(7)
def I(o,v): o['I']=float(v)
def setI(o,v):
    if abs(o.get('I',-9)-v)>1e-4: o['I']=float(v);o.update_tag()
def quadmesh(name,w,h,mat,centre=True):
    me=bpy.data.meshes.new(name);z0=-h/2 if centre else 0;me.from_pydata([(-w/2,0,z0),(w/2,0,z0),(w/2,0,z0+h),(-w/2,0,z0+h)],[],[(0,1,2,3)]);uv=me.uv_layers.new(name='UVMap')
    for l,c in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    me.materials.append(mat);return me
def light(kind,loc,e,size=.15,col=(1,.86,.7),name='l'):
    l=bpy.data.lights.new(name,kind);l.energy=e;l.color=col
    if kind!='AREA': l.shadow_soft_size=size
    else: l.size=size
    o=bpy.data.objects.new(name,l);COL.objects.link(o);o.location=loc;return o
def aim(o,p): o.rotation_mode='QUATERNION';o.rotation_quaternion=(V(p)-o.location).to_track_quat('-Z','Y')
def lset(o,e):
    if e<=.01:
        if not o.hide_render:o.hide_render=True
    else:
        if o.hide_render:o.hide_render=False
        o.data.energy=e
# ---------- lygter ----------
LP,LN=gl('street_lamp_01');LP.location=(0,0,-50);show(LN,False)
for o in LN:
    for i,m in enumerate(o.data.materials):
        if m and ('glass' in m.name or 'bulb' in m.name):
            N=m.node_tree;N.nodes.clear();out=node(N,'ShaderNodeOutputMaterial');e=node(N,'ShaderNodeEmission');e.inputs[0].default_value=(1,.84,.64,1);at=node(N,'ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='I');N.links.new(math_(N,'MULTIPLY',at.outputs['Fac'],.30 if 'glass' in m.name else 1.),e.inputs[1])
            tr=node(N,'ShaderNodeBsdfTransparent');lp=node(N,'ShaderNodeLightPath');mx=node(N,'ShaderNodeMixShader');k=math_(N,'MAXIMUM',lp.outputs['Is Shadow Ray'],math_(N,'MULTIPLY',lp.outputs['Is Diffuse Ray'],1.));N.links.new(k,mx.inputs[0]);N.links.new(e.outputs[0],mx.inputs[1]);N.links.new(tr.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],out.inputs[0])
            try:m.cycles.emission_sampling='NONE'
            except Exception:pass
bulb=emis('paere',col=(1,.86,.68));bme=bpy.data.meshes.new('paere');import bmesh
_b=bmesh.new();bmesh.ops.create_icosphere(_b,subdivisions=2,radius=.075);_b.to_mesh(bme);_b.free();bme.materials.append(bulb)
LAMPS=[]
for i,y in enumerate(range(-31,150,8)):
    s=-1 if i%2 else 1
    if 6<y<19 and s<0: s=1                      # fri væg med plakater
    e,n=clone(LN,(s*5.05,y,.13),math.pi/2);show(n,True);LAMPS.append((s*5.05,y,light('POINT',(s*5.05,y,3.46),90,.06),n))
    for q in n: I(q,30)
FE,FN=clone(LN,(0,0,0),math.pi/2);FB=obj(bme,'paereF');FL_=light('SPOT',(0,0,0),0,.10);FL_.data.spot_size=2.3;FL_.data.spot_blend=.5;I(FB,0)
# ---------- skyline ----------
def sil(pts,y,I_=.02):
    me=bpy.data.meshes.new('sil');me.from_pydata([(x,y,z) for x,z in pts],[],[tuple(range(len(pts)))]);me.materials.append(MA['metal']);return obj(me)
sp=[(-3.4,0),(-3.4,40),(-3.9,40),(-3.9,41.4),(-2.7,42.6)]
for i in range(9): r=2.6-.25*i;z=42.6+i*2.7;sp+=[(-r,z),(-r-.36,z+.7),(-r+.15,z+1.05)]
sp=sp+[(0,73)]+[(-x,z) for x,z in sp[::-1]];sil([(x+1.0,z) for x,z in sp],185)
# ---------- neonskilte ----------
SG={}
def neon(key,s,y,z,h,col,vertical=False):
    im=img(TX+f's_{key}.png');w=h*im.size[0]/im.size[1];m=emis('neon_'+key,im,col,'luma');me=quadmesh('neon_'+key,w,h,m)
    # vender mod kameraet (ud fra muren)
    o=obj(me,'neon_'+key,(s*(X-.35-w/2) if not vertical else s*(X-.62),y,z),(0,0 if not vertical else math.pi/2,0));I(o,6);SG[key]=o
    bk=obj(quadmesh('bag',w*1.04,h*.98,MA['metal']),'bag',(o.location.x,y+.06,z),o.rotation_euler);return o
neon('neonlys',-1,31.0,7.6,1.35,(1,.93,.9));neon('kiosk',1,12.5,4.9,.85,(1,.75,.6));neon('bodega',-1,34,5.0,.85,(1,.8,.7));neon('grill',1,38,5.1,.9,(1,.7,.6));neon('frisor',-1,60,5.2,.9,(1,.8,.8))
# titel hængt op tværs over gaden
for y_,z_ in ((13.95,9.05),(13.95,6.85)):
    o=bpy.data.objects.new('wire',None)
TI=[]
for key,h,z,I0 in (('langt',2.35,8.05,1.),('uk',.95,6.45,.8)):
    im=img(TX+f's_{key}.png');w=h*im.size[0]/im.size[1];o=obj(quadmesh('ti_'+key,w,h,emis('ti_'+key,im,(1,.90,.86),'luma')),'ti_'+key,(0,14.0,z));I(o,0);TI.append(o)
def wire(p,q,r=.012):
    b=bmesh.new();bmesh.ops.create_cone(b,cap_ends=False,segments=6,radius1=r,radius2=r,depth=(V(q)-V(p)).length);me=bpy.data.meshes.new('wire');b.to_mesh(me);b.free();me.materials.append(MA['metal']);o=obj(me,'wire',(V(p)+V(q))/2);o.rotation_mode='QUATERNION';o.rotation_quaternion=(V(q)-V(p)).to_track_quat('Z','Y');return o
import bmesh
TI+=[wire((-7,14.05,9.6),(7,14.05,9.6)),wire((-7,14.05,7.0),(7,14.05,7.0))]
TIL=light('AREA',(0,13.6,7.6),0,5.0,(1,.55,.55));TIL.rotation_euler=(1.0,0,0)
# ---------- biler + skab + dæksel ----------
CP,CN=gl('covered_car');CP.location=(0,0,-60);show(CN,False)
for x,y,r in ((3.55,5.5,0),(3.6,13.6,.02),(-3.55,23,math.pi),(3.55,24.5,0),(-3.6,36,0),(3.6,41.5,0),(-3.6,61.,0),(3.55,77,0),(-3.55,83,0),(-3.6,-3,0)):
    e,n=clone(CN,(x,y,0),r);show(n,True)
UE,UN=gl('utility_box_01');UE.location=(6.3,9.6,.13);UE.rotation_euler=(0,0,-math.pi/2)
ME,MN=gl('water_manhole_cover');ME.location=(1.4,3.2,-.022)
# ---------- ild ----------
FIR={k:[img(S+f'fire/{k}/f{i+1:03d}.png') for i in range(80)] for k in ('bred','hoej','hoej2')}
FM=[]
for k in FIR:
    for off in (0,29,53): m=emis(f'ild_{k}_{off}',FIR[k][0],alpha=True);FM.append((m,k,off))
FME={k:quadmesh('ild_'+k,1.,1.,None or MA['metal'],False) for k in FIR}
FIRE=[]
def fire(x,y,z,w,h,t0,t1=99,k=None,I_=5.,lit=0):
    c=[f for f in FM if (k is None or f[1]==k)];m=c[rnd.randrange(len(c))]
    me=quadmesh('ild',1,1,m[0],False);o=obj(me,'ild',(x,y,z),sc_=(w,1,h));o.visible_shadow=False;I(o,0);o.hide_render=True
    l=light('POINT',(x-math.copysign(.9,x) if abs(x)>2 else x,y,z+h*.3),0,.5,(1,.55,.25)) if lit else None
    FIRE.append(dict(o=o,w=w,h=h,t0=t0,t1=t1,I=I_,l=l,e=lit,p=(x,y,z),ph=rnd.random()*9))
cand=[w for w in WINS if -40<w[1]<74]
rnd.shuffle(cand);used=[]
waves=[(19.3,(-38,-3),12),(20.05,(-30,-3),8),(17.66,(20,46),12),(18.05,(16,34),9),(18.44,(6,26),12),(18.95,(5,60),8),(19.6,(5,70),8),(20.05,(4,40),12)]
for t0,(a,b_),n in waves:
    q=0
    for w in cand:
        if q>=n: break
        if a<w[1]<b_ and w not in used:
            used.append(w);q+=1;s,y,z,f=w;big=1.35 if t0>20 else 1.
            fire(s*(X-.05),y,z-1.0,2.0*big,3.6*big,t0+rnd.uniform(0,.18),t1=33+rnd.random()*2 if y>21 else 36,lit=700 if q%2==0 else 0)
for y,s in ((-14,1),(-22,-1),(12,1),(20,-1),(28,1),(37,-1),(47,1)): fire(s*(X+.6),y,17.6,6.5,8.5,20.05+rnd.uniform(0,.12),t1=34,k='bred',I_=4.,lit=3800)
# ---------- personer ----------
HE=Char('hero');VE=Char('ven')
_mat={'hero':HE,'ven':VE}
def extra(k):
    c=Char(k)
    for a in c.mesh:
        for b in _mat[k].mesh:
            if len(a.data.vertices)==len(b.data.vertices): a.data=b.data if False else a.data;[a.data.materials.__setitem__(i,m) for i,m in enumerate(b.data.materials)]
    return c
FOE=[(extra('hero' if i%2==0 else 'ven'),x,y) for i,(x,y) in enumerate(((0,50.6),(-1.0,51.4),(1.0,51.5),(-.55,52.8),(.62,52.9)))]
eye=emis('oejne',col=(.8,.95,1));_b=bmesh.new();eme=bpy.data.meshes.new('oeje');bmesh.ops.create_icosphere(_b,subdivisions=2,radius=.011);_b.to_mesh(eme);_b.free();eme.materials.append(eye)
EYES=[]
for c,x,y in FOE:
    for sg in (-1,1): o=obj(eme,'oeje');I(o,0);EYES.append((c,sg,o))
HEYE=[obj(eme,'hoeje') for _ in (0,1)]
CROWD=[(extra(['ven','hero','ven'][i%3]),x,y,rnd.random()) for i,(x,y) in enumerate(((-1.15,66.0),(1.25,66.4),(-.55,68.2),(.75,68.6),(-1.7,68.9),(1.9,69.5),(-.1,70.6),(-1.2,71.2),(1.1,71.5)))]
# ---------- polaroid ----------
def mixmat(name,a,b):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree;P=N.nodes['Principled BSDF'];P.inputs['Roughness'].default_value=.28
    A=node(N,'ShaderNodeTexImage',image=img(a));B=node(N,'ShaderNodeTexImage',image=img(b));at=node(N,'ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='I');no=node(N,'ShaderNodeTexNoise');no.inputs['Scale'].default_value=14.;uv=node(N,'ShaderNodeUVMap');N.links.new(uv.outputs[0],no.inputs[0])
    k=node(N,'ShaderNodeMapRange');N.links.new(math_(N,'SUBTRACT',math_(N,'MULTIPLY',at.outputs['Fac'],1.6),no.outputs[0]),k.inputs[0]);k.inputs[1].default_value=-.05;k.inputs[2].default_value=.35
    mx=node(N,'ShaderNodeMix',data_type='RGBA');N.links.new(k.outputs[0],mx.inputs[0]);N.links.new(A.outputs[0],mx.inputs[6]);N.links.new(B.outputs[0],mx.inputs[7]);N.links.new(mx.outputs[2],P.inputs['Base Color']);N.links.new(mx.outputs[2],P.inputs['Emission Color']);sx=node(N,'ShaderNodeSeparateXYZ');N.links.new(uv.outputs[0],sx.inputs[0]);bw=node(N,'ShaderNodeRGBToBW');N.links.new(A.outputs[0],bw.inputs[0])
    aj=node(N,'ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='J');ak=node(N,'ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='K')
    ink=math_(N,'MULTIPLY',math_(N,'LESS_THAN',bw.outputs[0],.36),math_(N,'MULTIPLY',math_(N,'LESS_THAN',sx.outputs[1],.19),math_(N,'MULTIPLY',math_(N,'GREATER_THAN',sx.outputs[0],.52),math_(N,'LESS_THAN',sx.outputs[0],aj.outputs['Fac']))));ink=math_(N,'MULTIPLY',ink,ak.outputs['Fac'])
    mg=node(N,'ShaderNodeMix',data_type='RGBA');N.links.new(ink,mg.inputs[0]);N.links.new(mx.outputs[2],mg.inputs[6]);mg.inputs[7].default_value=(1,.33,.10,1);N.links.new(mg.outputs[2],P.inputs['Emission Color']);N.links.new(math_(N,'ADD',math_(N,'MULTIPLY',ink,7.),.16),P.inputs['Emission Strength'])
    return m
PH=obj(quadmesh('polaroid',.150,.183,mixmat('pol',TX+'pol_a.jpg',TX+'pol_b.jpg')),'polaroid');I(PH,0);PH['J']=0.;PH['K']=0.
PL=light('AREA',(0,0,0),1.5,.35,(1,.9,.8))
# ---------- hegn med rammer og plakater ----------
hm=MB();
for i in range(8): y=7.4+i*1.35;hm.quad((-6.72,y,.13),(-6.72,y+1.33,.13),(-6.72,y+1.33,3.35),(-6.72,y,3.35),'puds1',[(y,.1),(y+1.33,.1),(y+1.33,3.3),(y,3.3)]);hm.quad((-6.70,y-.06,.13),(-6.70,y+.04,.13),(-6.70,y+.04,3.45),(-6.70,y-.06,3.45),'traemoerk')
hm.quad((-6.66,7.3,3.35),(-6.66,18.3,3.35),(-6.66,18.3,3.5),(-6.66,7.3,3.5),'traemoerk');obj(hm.mesh('hegn'))
def burnmat(name,im):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree;P=N.nodes['Principled BSDF'];out=[n for n in N.nodes if n.type=='OUTPUT_MATERIAL'][0];P.inputs['Roughness'].default_value=.35
    t=node(N,'ShaderNodeTexImage',image=img(im));N.links.new(t.outputs[0],P.inputs['Base Color']);at=node(N,'ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='I');uv=node(N,'ShaderNodeUVMap');no=node(N,'ShaderNodeTexNoise');no.inputs['Scale'].default_value=5;no.inputs['Detail'].default_value=6;N.links.new(uv.outputs[0],no.inputs[0])
    sx=node(N,'ShaderNodeSeparateXYZ');N.links.new(uv.outputs[0],sx.inputs[0]);d=math_(N,'ADD',math_(N,'MULTIPLY',sx.outputs[1],.55),math_(N,'MULTIPLY',no.outputs[0],.75))
    e=math_(N,'SUBTRACT',d,at.outputs['Fac']);a=math_(N,'GREATER_THAN',e,0.);g=node(N,'ShaderNodeMapRange');g.inputs[1].default_value=.085;g.inputs[2].default_value=0.;N.links.new(e,g.inputs[0])
    P.inputs['Emission Color'].default_value=(1,.42,.10,1);N.links.new(math_(N,'MULTIPLY',g.outputs[0],math_(N,'MULTIPLY',math_(N,'GREATER_THAN',at.outputs['Fac'],.02),14.)),P.inputs['Emission Strength'])
    tr=node(N,'ShaderNodeBsdfTransparent');mx=node(N,'ShaderNodeMixShader');N.links.new(a,mx.inputs[0]);N.links.new(tr.outputs[0],mx.inputs[1]);N.links.new(P.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],out.inputs[0]);return m
FR=[];F1,N1=gl('fancy_picture_frame_01');F2,N2=gl('fancy_picture_frame_02');F1.location=F2.location=(0,0,-70);show(N1+N2,False)
bm_=[burnmat('br_a',TX+'pol_a.jpg'),burnmat('br_p',S+'bl/portraet.png'),burnmat('br_f',S+'bl/foto_a.png')]
for i,(y,z,k,sc_,m) in enumerate(((9.55,1.98,2,1.9,1),(8.55,2.35,1,1.75,2),(10.55,2.42,1,1.7,2),(8.72,1.28,2,1.2,0),(10.45,1.33,2,1.35,1),(9.62,.92,1,1.15,2))):
    n=[o for o in (N2 if k==2 else N1) if 'canvas' not in o.name];e,o=clone(n,(-6.62,y,z),math.pi/2,sc_);show(o,True);w,h=((.42,.52) if k==2 else (.555,.415));p=obj(quadmesh('br',w*sc_,h*sc_,bm_[m]),'br',(-6.655+.03+.035*sc_,y,z),(0,0,math.pi/2));I(p,0);FR.append((p,i,o))
    fire(-6.45,y,z-h*sc_*.55,w*sc_*1.45,h*sc_*1.9,22.40+(.0 if i in(0,3) else .35 if i in(1,4) else .82),t1=99,k='bred' if i%2 else 'hoej',I_=1.7,lit=38 if i in(0,2) else 0)
    # flammekort her skal pege mod +x; håndteres i state via billboard
PO=[]
pm=lambda f:(lambda m,N,b:(N.links.new(node(N,'ShaderNodeTexImage',image=img(TX+f)).outputs[0],b.inputs['Base Color']),b.inputs['Roughness'].__setattr__('default_value',.7),m)[2])(*nmat('pl_'+f))
PMs={f:pm(f+'.jpg') for f in ('pl_savnet','pl_hvor','pl_q','pl_0','pl_1','pl_2')}
for (y,z,f,s_,r) in ((11.75,1.72,'pl_0',.62,.03),(12.45,1.35,'pl_hvor',.62,-.04),(12.5,2.35,'pl_1',.6,.02),(13.2,1.95,'pl_q',.66,.03),(13.3,.98,'pl_2',.55,-.03),(13.95,1.4,'pl_hvor',.6,.05),(14.0,2.42,'pl_0',.58,-.05),(15.0,1.72,'pl_savnet',.84,-.02),(15.95,1.3,'pl_q',.6,.04),(15.9,2.3,'pl_hvor',.62,-.03),(16.7,1.8,'pl_1',.6,.02),(14.35,.75,'pl_1',.5,.06),(11.8,2.6,'pl_2',.5,-.05)):
    o=obj(quadmesh('pl',s_,s_*990/700,PMs[f]),'pl',(-6.69+rnd.random()*.012,y,z),(0,0,0));o.rotation_mode='QUATERNION';o.rotation_quaternion=Q((0,0,1),math.pi/2)@Q((0,1,0),r)
TORCH=light('SPOT',(-1.5,11,1.5),0,.02,(1,.95,.88));TORCH.data.spot_size=.36;TORCH.data.spot_blend=.35
# ---------- ur ----------
UC=(.9,21.5,3.35);_n0=set(bpy.data.objects)
def cyl(r,h,seg=48,axis='z',mat='metal',loc=(0,0,0)):
    b=bmesh.new();bmesh.ops.create_cone(b,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=h);me=bpy.data.meshes.new('cyl');b.to_mesh(me);b.free();me.materials.append(MA[mat] if isinstance(mat,str) else mat)
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    return obj(me,'cyl',loc,(math.pi/2,0,0) if axis=='y' else (0,0,0))
cyl(.055,UC[2]-.5,axis='z',loc=(UC[0],UC[1],(UC[2]-.5)/2));cyl(.12,.5,loc=(UC[0],UC[1],.25));cyl(.56,.24,axis='y',loc=UC)
dm=emis('urskive',img(TX+'ur.png'));UR=obj(quadmesh('ur',.98,.98,dm),'ur',(UC[0],UC[1]-.125,UC[2]));I(UR,1.5)
rim=bpy.data.meshes.new('rim');_b=bmesh.new()
vs=[_b.verts.new((r*math.sin(a),0,r*math.cos(a))) for a in np.linspace(0,2*math.pi,64,endpoint=False) for r in (.485,.72)]
for i in range(64): a,b_,c_,d=vs[2*i],vs[2*i+1],vs[(2*i+3)%128],vs[(2*i+2)%128];_b.faces.new((a,b_,c_,d))
_b.to_mesh(rim);_b.free();rim.materials.append(MA['metal']);rm=obj(rim,'rim',(UC[0],UC[1]-.13,UC[2]));rm.scale=(.79,1,.79);rm.scale=(1,1,1)
WD=bpy.data.meshes.new('kile');wm=emis('kile',col=(1,.30,.22));NW=90;WD.from_pydata([(0,0,0)]+[(0,0,.40)]*(NW+1),[],[(0,i+1,i+2) for i in range(NW)]);WD.materials.append(wm);WO=obj(WD,'kile',(UC[0],UC[1]-.132,UC[2]));I(WO,1.1)
blk=flat('viser',(.01,.01,.012),.5)
def hand(w,l): me=bpy.data.meshes.new('viser');me.from_pydata([(-w,0,-.07),(w,0,-.07),(w*.8,0,l),(-w*.8,0,l)],[],[(0,1,2,3)]);me.materials.append(blk);return obj(me,'viser',(UC[0],UC[1]-.140,UC[2]))
MH=hand(.016,.40);HH=hand(.024,.27)
CLK=[o for o in bpy.data.objects if o not in _n0]
UL=light('AREA',(UC[0],UC[1]-.3,UC[2]),0,.9,(1,.95,.88));UL.rotation_euler=(math.pi/2,0,0);UL.rotation_euler=(-math.pi/2,0,math.pi)
# ---------- lysspor ----------
TR=[];tw=emis('spor_h',col=(1,.93,.85));trd=emis('spor_r',col=(1,.25,.2))
for i in range(26):
    s=-1 if i%2 else 1;x=s*rnd.uniform(1.25,3.9);z=rnd.choice((rnd.uniform(.55,.8),rnd.uniform(.8,1.05),rnd.uniform(1.5,2.6)));r=rnd.uniform(.008,.026);n=30;vv=[];ff=[]
    a=rnd.random()*6
    for j in range(n):
        y=j/(n-1)*34;X_=x+.10*math.sin(y*.28+a);Z=z+.03*math.sin(y*.5+a)
        for q in range(4): vv.append((X_+r*math.cos(q*math.pi/2),y,Z+r*math.sin(q*math.pi/2)))
        if j:
            for q in range(4): k=(j-1)*4;ff.append((k+q,k+(q+1)%4,k+4+(q+1)%4,k+4+q))
    me=bpy.data.meshes.new('spor');me.from_pydata(vv,[],ff);me.materials.append(tw if s<0 else trd);o=obj(me,'spor');I(o,0);o.hide_render=True;TR.append((o,rnd.random(),rnd.uniform(.8,1.3)))
TRL=[light('POINT',(sx*2.6,31,.8),0,.4,c) for sx,c in ((-1,(1,.93,.85)),(1,(1,.3,.25)))]
# ---------- stol ----------
CH,CHN=gl('painted_wooden_chair_01');CH.location=(0,33.6,0);CH.rotation_euler=(0,0,.42);CHL=light('SPOT',(.9,32.2,6.2),0,.05,(1,.95,.9));CHL.data.spot_size=.42;CHL.data.spot_blend=.35;aim(CHL,(0,33.7,.2))
# ---------- badekar ----------
def tub():
    vv=[];ff=[];n=56;prof=[(.62,.16),(.80,.20),(.90,.32),(.955,.48),(1.0,.62),(1.045,.645),(1.05,.665),(1.02,.675),(.97,.655),(.93,.56),(.88,.40),(.78,.27),(.0,.25)]
    for r,z in prof:
        for i in range(n):
            a=2*math.pi*i/n;c,s=math.cos(a),math.sin(a);p=2.6;x=.40*r*math.copysign(abs(c)**(2/p),c);y=.86*r*math.copysign(abs(s)**(2/p),s);vv.append((x,y,z+(.10*max(0,s)**2*(z>.45)*min(1,(z-.45)/.15))))
    for j in range(len(prof)-1):
        for i in range(n): ff.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('kar');me.from_pydata(vv,[],ff);me.materials.append(flat('emalje',(.78,.76,.73),.12));[setattr(p,'use_smooth',True) for p in me.polygons];return obj(me,'kar',(0,39.5,0))
TUB=[tub()];gold=flat('guld',(1,.62,.16),.22,1.0,.10)
for x,y in ((-.27,38.95),(.27,38.95),(-.27,40.05),(.27,40.05)): o=cyl(.024,.17,12,loc=(x*.72,y+(.12 if y<39.5 else -.12),.085),mat=gold);TUB.append(o)
gs=bpy.data.meshes.new('guldvand');gs.from_pydata([(.365*math.cos(a),.79*math.sin(a),0) for a in np.linspace(0,2*math.pi,40,endpoint=False)],[],[tuple(range(40))]);gm,gN,gb=nmat('guldvand');gb.inputs['Base Color'].default_value=(1,.62,.16,1);gb.inputs['Metallic'].default_value=1;gb.inputs['Roughness'].default_value=.18;gb.inputs['Emission Color'].default_value=(1,.55,.12,1);gb.inputs['Emission Strength'].default_value=.35
gn=node(gN,'ShaderNodeTexNoise');gn.inputs['Scale'].default_value=9;bu=node(gN,'ShaderNodeBump');bu.inputs['Distance'].default_value=.05;gN.links.new(gn.outputs[0],bu.inputs['Height']);gN.links.new(bu.outputs[0],gb.inputs['Normal']);gs.materials.append(gm);GS=obj(gs,'guldvand',(0,39.5,.53));TUB.append(GS)
_b=bmesh.new();bmesh.ops.create_cone(_b,cap_ends=True,segments=20,radius1=.022,radius2=.022,depth=.005);cme=bpy.data.meshes.new('moent');_b.to_mesh(cme);_b.free();cme.materials.append(gold);COINS=[]
for i in range(150):
    if i<95: a=rnd.random()*6.28;q=rnd.random()**.5;p=(.34*q*math.cos(a),39.5+.76*q*math.sin(a),.535+rnd.random()*.02)
    else: a=rnd.random()*6.28;q=rnd.uniform(1.08,1.9);p=(.44*q*math.cos(a),39.4+.92*q*math.sin(a),.004)
    o=obj(cme,'moent',p,(rnd.uniform(-.5,.5)*(i<95),rnd.uniform(-.5,.5)*(i<95),0));COINS.append(o)
TUB+=COINS
GL=light('AREA',(0,38.6,5.5),0,1.6,(1,.72,.30));aim(GL,(0,39.6,.6));GL2=light('POINT',(0,39.35,.72),0,.2,(1,.62,.2));GK=light('AREA',(-1.5,37.2,1.9),0,.7,(1,.8,.5));aim(GK,(0,40,1.0));GB=light('AREA',(1.6,42.2,2.2),0,.6,(1,.7,.4));aim(GB,(0,40.1,1.0))
# ---------- had (ildskrift) ----------
def hadmat():
    m=bpy.data.materials.new('had');m.use_nodes=True;N=m.node_tree;N.nodes.clear();out=node(N,'ShaderNodeOutputMaterial');uv=node(N,'ShaderNodeUVMap');t=node(N,'ShaderNodeTexImage',image=img(TX+'had.png'));o_=node(N,'ShaderNodeTexImage',image=img(TX+'had_o.png',True));at=node(N,'ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='I')
    d=math_(N,'SUBTRACT',at.outputs['Fac'],o_.outputs[0]);on=math_(N,'GREATER_THAN',d,0);h=node(N,'ShaderNodeMapRange');h.inputs[1].default_value=.10;h.inputs[2].default_value=0;h.inputs[3].default_value=5;h.inputs[4].default_value=26;N.links.new(d,h.inputs[0])
    e=node(N,'ShaderNodeEmission');e.inputs[0].default_value=(1,.38,.10,1);N.links.new(h.outputs[0],e.inputs[1]);tr=node(N,'ShaderNodeBsdfTransparent');mx=node(N,'ShaderNodeMixShader');N.links.new(math_(N,'MULTIPLY',on,t.outputs[0]),mx.inputs[0]);N.links.new(tr.outputs[0],mx.inputs[1]);N.links.new(e.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],out.inputs[0]);return m
HAD=obj(quadmesh('had',1.75,2.25,hadmat()),'had',(0,44.5,.015),(-math.pi/2,0,0));I(HAD,0);HL=light('AREA',(0,44.5,.5),0,1.2,(1,.45,.15))
# ---------- skov ----------
TE,TN=gl('fir_sapling_medium');TE.location=(0,0,-90);show(TN,False);TREE=[]
tp=[(-3.1,47.0,.9),(3.2,47.4,.9),(-2.15,49.0,1.05),(2.3,48.6,1.0),(-3.6,48.4,1.2),(3.7,50.3,1.2),(-3.3,51.3,1.1),(3.4,52.0,1.15),(-4.3,53.6,1.05),(4.4,54.4,1.1),(-4.4,56.6,1.2),(4.3,57.2,1.15),(-3.6,60.6,1.25),(3.5,61.1,1.2),(0.2,63.2,1.35),(-3.4,61,1.3),(3.3,62,1.2),(-1.7,62.6,1.2),(1.8,62.9,1.1)]
cx=[-.05,5.1,10.1]
for i,(x,y,s_) in enumerate(tp):
    o=TN[i%3].copy();COL.objects.link(o);o.parent=None;e=bpy.data.objects.new('t',None);COL.objects.link(e);e.location=(x,y,0);e.rotation_euler=(0,0,i*1.7);b0=TN[i%3];c=cx['abc'.index(b0.name.split('medium_')[1][0])];o.parent=e;o.matrix_parent_inverse=M();o.location=(b0.location.x-c,b0.location.y,b0.location.z) if False else (-c,0,0);TREE.append((e,o,s_,44.35+abs(y-51)*.10+rnd.random()*.25))
SKL=light('AREA',(0,64,6.5),0,3.0,(.75,1,.8));aim(SKL,(0,51,1.2));SKF=light('AREA',(-2.5,46.5,4.0),0,1.5,(.7,.85,1));aim(SKF,(0,51.5,1.2));SKR=light('SPOT',(1.0,57.4,7.5),0,.3,(.85,1,.95));SKR.data.spot_size=.5;aim(SKR,(0,57.6,.5))
BE,BN=gl('GothicBed_01');BE.location=(0,57.7,0);BE.rotation_euler=(0,0,math.pi if False else 0)
# ---------- fest ----------
def spejl():
    m,N,P=nmat('spejl');P.inputs['Base Color'].default_value=(.9,.9,.95,1);P.inputs['Metallic'].default_value=1;P.inputs['Roughness'].default_value=.15
    uv=node(N,'ShaderNodeUVMap');br=node(N,'ShaderNodeTexBrick');br.offset=0;N.links.new(uv.outputs[0],br.inputs[0]);br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=1/36;br.inputs['Row Height'].default_value=1/18;br.inputs['Mortar Size'].default_value=.0022;br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(1,1,1,1);br.inputs['Mortar'].default_value=(0,0,0,1)
    sn=node(N,'ShaderNodeVectorMath',operation='SNAP');N.links.new(uv.outputs[0],sn.inputs[0]);sn.inputs[1].default_value=(1/36,1/18,1);wn=node(N,'ShaderNodeTexWhiteNoise',noise_dimensions='2D');N.links.new(sn.outputs[0],wn.inputs[0])
    at=node(N,'ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='I');tw=math_(N,'SINE',math_(N,'ADD',math_(N,'MULTIPLY',wn.outputs[0],60.),at.outputs['Fac']));tw=math_(N,'POWER',math_(N,'MULTIPLY_ADD',tw,.5),3.) if False else math_(N,'POWER',math_(N,'MAXIMUM',tw,0.02),5.)
    e=math_(N,'MULTIPLY',math_(N,'ADD',math_(N,'MULTIPLY',tw,16.),1.0),br.outputs[0]);P.inputs['Emission Color'].default_value=(1,.8,.95,1);N.links.new(e,P.inputs['Emission Strength']);return m
_b=bmesh.new();bmesh.ops.create_uvsphere(_b,u_segments=28,v_segments=16,radius=.42);dme=bpy.data.meshes.new('disko');_b.to_mesh(dme);_b.free();dme.materials.append(spejl());DB=obj(dme,'disko',(0,68.6,3.75));cyl(.008,6,6,loc=(0,68.6,7.1));
DL=[light('SPOT',(sx,yy,zz),0,.05,c) for sx,yy,zz,c in ((-2.6,64.6,4.6,(1,.35,.7)),(2.6,65.0,4.6,(.6,.45,1)),(-2.4,73,4.8,(1,.5,.5)),(2.4,73.4,4.8,(1,.8,.9)))]
for l in DL: l.data.spot_size=.62;l.data.spot_blend=.3
dn=light('POINT',(0,68.6,3.72),0,.03,(1,.85,.95));dn.data.use_nodes=True;N=dn.data.node_tree;em=[n for n in N.nodes if n.type=='EMISSION'][0];tc=node(N,'ShaderNodeTexCoord');mp=node(N,'ShaderNodeMapping');N.links.new(tc.outputs['Normal'],mp.inputs[0]);vo=node(N,'ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=7;N.links.new(mp.outputs[0],vo.inputs[0]);st=math_(N,'MULTIPLY',math_(N,'LESS_THAN',vo.outputs[0],.16),14.);N.links.new(st,em.inputs[1]);DISKO_MAP=mp;DB.visible_shadow=False
BEAM=[];bmt=emis('straale',col=(1,.8,.9))
# ---------- verden + kamera ----------
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;BG=w.node_tree.nodes['Background']
_N=w.node_tree;_tc=node(_N,'ShaderNodeTexCoord');_sx=node(_N,'ShaderNodeSeparateXYZ');_N.links.new(_tc.outputs['Generated'],_sx.inputs[0]);_z=math_(_N,'ADD',math_(_N,'MAXIMUM',_sx.outputs[2],0.),.18)
_cb=node(_N,'ShaderNodeCombineXYZ');_N.links.new(math_(_N,'DIVIDE',_sx.outputs[0],_z),_cb.inputs[0]);_N.links.new(math_(_N,'DIVIDE',_sx.outputs[1],_z),_cb.inputs[1]);SKYT=_cb
_no=node(_N,'ShaderNodeTexNoise');_no.inputs['Scale'].default_value=1.15;_no.inputs['Detail'].default_value=7;_no.inputs['Roughness'].default_value=.58;_no.inputs['Distortion'].default_value=.5;_N.links.new(_cb.outputs[0],_no.inputs[0])
_mr=node(_N,'ShaderNodeMapRange');_mr.inputs[1].default_value=.40;_mr.inputs[2].default_value=.74;_mr.inputs[3].default_value=.05;_mr.inputs[4].default_value=1.;_N.links.new(_no.outputs[0],_mr.inputs[0])
_lp=node(_N,'ShaderNodeLightPath');SKYS=node(_N,'ShaderNodeMath',operation='MULTIPLY');_N.links.new(_mr.outputs[0],SKYS.inputs[0]);SKYS.inputs[1].default_value=.3
_mx=node(_N,'ShaderNodeMix',data_type='FLOAT');_N.links.new(math_(_N,'MAXIMUM',_lp.outputs['Is Camera Ray'],_lp.outputs['Is Glossy Ray']),_mx.inputs[0]);_mx.inputs[2].default_value=.075;_N.links.new(SKYS.outputs[0],_mx.inputs[3]);_N.links.new(_mx.outputs[0],BG.inputs[1]);BG.inputs[0].default_value=(.62,.45,.55,1)
MOON=light('SUN',(0,0,30),.05,.2,(.7,.75,1));MOON.rotation_euler=(.75,.35,.4)
KEY=light('AREA',(0,0,0),0,.9,(1,.9,.82));RIM=light('AREA',(0,0,0),0,.6,(1,.75,.65))
for o in bpy.data.objects:
    if o.type=='LIGHT' and o.data.type in('AREA','SPOT') : o.visible_glossy=False
cam=bpy.data.cameras.new('cam');CAM=bpy.data.objects.new('cam',cam);COL.objects.link(CAM);sc.camera=CAM;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;CAM.rotation_mode='QUATERNION';cam.clip_end=400
exec(open(S+'w/hold.py').read())
exec(open(S+'w/action.py').read())
