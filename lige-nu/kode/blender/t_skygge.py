"""skygger af mennesker (kun silhuet, alfa) + aaben handske-haand. python3 t_skygge.py navn ..."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pl import *
FIG=os.path.join(HER,'../../../langt-vaek/figurer');os.environ.setdefault('FIGURGLB',os.path.join(HER,'../../../.claude/skills/3d-lyric-stil/figurer'));sys.path.insert(0,FIG)   # de faerdige figurer ligger i 3D-skillet (lavet med langt-vaek/figurer/mk.py)
import lib
def scene_(px=900):
    s=ny(4,sol=0,fang=False);s.cycles.use_denoising=False;return s
SO=lambda: mat('so',(0,0,0),1.)
def side(b,h,x,z,px,rz=0.):
    """kamera forfra (langs +y) eller drejet rz om z"""
    s=bpy.context.scene;c=D.cameras.new('k');o=D.objects.new('k',c);s.collection.objects.link(o);c.type='ORTHO';c.ortho_scale=max(b,h);o.rotation_euler=(math.pi/2,0,rz);o.location=V((x,0,z))+V((math.sin(rz)*6,-math.cos(rz)*6,0));s.camera=o;k=px/max(b,h);s.render.resolution_x=int(b*k);s.render.resolution_y=int(h*k)
def sort_(ch):
    m=SO()
    for o in ch.mesh: o.data.materials.clear();o.data.materials.append(m)
def cylm(a,b,r):
    a,b=V(a),V(b);d=b-a;bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(a+b)/2);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();saet(o,SO());return o
def verd(ch,b): bpy.context.view_layer.update();return ch.rig.matrix_world@ch.rig.pose.bones[ch.pre+b].head
def vagt():
    scene_();c=lib.Char('hero');c.pose(aim=dict(LeftArm=(.62,-.25,-1),RightArm=(-.62,-.25,-1),LeftForeArm=(-1,-.35,.28),RightForeArm=(1,-.35,.20),LeftHand=(-1,-.2,.1),RightHand=(1,-.2,.1),LeftUpLeg=(.30,0,-1),RightUpLeg=(-.30,0,-1),LeftLeg=(.12,.02,-1),RightLeg=(-.12,.02,-1)));sort_(c);c.rig.scale=(1.18,1.1,1.);side(1.7,2.0,0,.92,1000);gem('s_vagt')
def gammel():
    scene_();c=lib.Char('ven');c.pose(aim=dict(LeftArm=(.10,-.60,-1),RightArm=(-.10,-.25,-1),LeftForeArm=(.05,-1.,-.55),RightForeArm=(-.05,-.7,-1),LeftHand=(0,-1,-.4),LeftUpLeg=(.08,-.30,-1),RightUpLeg=(-.08,.10,-1),LeftLeg=(.03,.12,-1),RightLeg=(-.03,.45,-1)),rot=dict(Spine=(.26,0,0),Spine1=(.22,0,0),Spine2=(.18,0,0),Neck=(-.05,0,0)),curl=(1.,.4));sort_(c);p=verd(c,'LeftHandMiddle1');cylm(p+V((0,0,.03)),(p.x,p.y-.06,0.0),.013);cylm(p+V((0,.05,.045)),p+V((0,-.07,.035)),.014)
    h=verd(c,'Head');bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=h+V((0,-.045,.135)));o=bpy.context.object;o.scale=(.12,.135,.085);saet(o,SO());bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=h+V((0,-.15,.115)));o=bpy.context.object;o.scale=(.09,.09,.012);saet(o,SO());side(1.7,2.0,0,.92,1000,rz=math.pi/2);gem('s_gammel')
def barn():
    P=dict(s_barn0=(dict(LeftArm=(1,-.1,.55),RightArm=(-1,-.1,.55),LeftForeArm=(.7,-.1,.9),RightForeArm=(-.7,-.1,.9),LeftUpLeg=(.55,-.35,-.75),RightUpLeg=(-.55,-.35,-.75),LeftLeg=(.25,.55,-.9),RightLeg=(-.25,.55,-.9)),.22),
      s_barn1=(dict(LeftArm=(1,-.1,.05),RightArm=(-1,-.1,.25),LeftForeArm=(1,-.1,.35),RightForeArm=(-1,-.1,-.2),LeftUpLeg=(.10,-.05,-1),RightUpLeg=(-.62,-.5,-.6),LeftLeg=(.02,.12,-1),RightLeg=(.15,.9,-.65)),0.))
    for n,(a,z) in P.items(): scene_();c=lib.Char('dreng1');c.pose(aim=a,curl=(.1,.1));sort_(c);c.rig.location.z=z;side(1.6,1.8,0,.78,900);gem(n)
def pan():
    scene_();c=lib.Char('dreng2');c.pose(aim=dict(Spine=(0,-.10,1),LeftArm=(1,-.35,.42),RightArm=(-1,.10,.10),LeftForeArm=(.80,-.35,.75),RightForeArm=(-.95,.1,-.42),LeftUpLeg=(.32,.12,-1),RightUpLeg=(-.42,-.50,-.62),LeftLeg=(.18,.35,-1),RightLeg=(.35,.45,-.95),LeftFoot=(.2,-.1,-1),RightFoot=(.2,-.1,-1)),curl=(.1,.15));sort_(c);h=verd(c,'Head')
    # hat med fjer
    me=D.meshes.new('hat');me.from_pydata([(-.135,-.12,.09),(.135,-.12,.09),(.12,.14,.10),(-.12,.14,.10),(-.10,.0,.24),(.03,.02,.30),(-.21,-.02,.075)],[],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(0,1,2,3),(0,6,4),(3,6,4),(0,3,6)]);o=D.objects.new('hat',me);bpy.context.scene.collection.objects.link(o);o.location=h+V((0,0,.02));saet(o,SO(),False)
    P=[h+V((.09,0,.19)),h+V((.17,0,.30)),h+V((.29,0,.39)),h+V((.40,0,.40))];r=roer([tuple(p) for p in P],[.010,.030,.026,.003],SO());side(1.75,1.75,.03,.72,1000);gem('s_pan')
def haand():
    s=ny(int(os.environ.get('SP',26)),sol=3.4,elev=42,verden=.8,fang=True);ch=lib.Char('hero');ch.pose(aim=dict(LeftArm=(.30,-.35,-1.),LeftForeArm=(-.16,-1.,-.10),LeftHand=(-.10,-1.,-.02)),curl=(.20,.3),twist=dict(LeftHand=float(os.environ.get('TW',0)),LeftForeArm=float(os.environ.get('TW',0))*.6));ch.place(0,0,0,math.pi);ch.rig.scale=(1.16,)*3;bpy.context.view_layer.update()
    led=lambda b: ch.rig.matrix_world@ch.rig.pose.bones[ch.pre+b].head
    ch.rig.location+=V((0,0,.045))-led('LeftHandMiddle1');bpy.context.view_layer.update();haa,alb=led('LeftHand'),led('LeftForeArm')
    kr=[m for m in ch.mesh if 'krop' in m.name][0];vg={g.index:g.name for g in kr.vertex_groups};keep=set()
    for v in kr.data.vertices:
        w=sum(g.weight for g in v.groups if 'LeftHand' in vg[g.group]);wf=sum(g.weight for g in v.groups if 'LeftForeArm' in vg[g.group])
        if w>.02 or wf>.4: keep.add(v.index)
    import bmesh;me=D.meshes.new_from_object(kr.evaluated_get(bpy.context.evaluated_depsgraph_get()));bm=bmesh.new();bm.from_mesh(me);bm.transform(kr.matrix_world);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in keep],context='VERTS');bm.normal_update()
    for v in bm.verts: v.co+=v.normal*.0035
    m2=D.meshes.new('hs');bm.to_mesh(m2);ho=D.objects.new('hs',m2);s.collection.objects.link(ho);saet(ho,mat('handske',(.055,.057,.060),.80,bump=.9,bs=520,var=.45,vs=40,sheen=.25));q=ho.modifiers.new('s','SUBSURF');q.levels=q.render_levels=2;FA=(.86,.17,.012);kn=mat('knoer',FA,.45,bump=.3,bs=200)
    for f in ('Index','Middle','Ring','Pinky'):
        a,b=led('LeftHand%s1'%f),led('LeftHand%s2'%f);p=a.lerp(b,.10)+V((0,0,.0125));bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=32,ring_count=16);o=bpy.context.object;o.scale=(.0125,.0098,.0060);o.rotation_euler=(b-a).to_track_quat('X','Z').to_euler();saet(o,kn)
    for m in ch.mesh: D.objects.remove(m,do_unlink=True)
    v=(alb-haa).normalized();gl=lambda x: min(max(x,0),1);P=[haa+v*k for k in np.linspace(.035,.52,22)];roer([tuple(p) for p in P],[.043+.020*gl(i/8)+.0035*math.sin(i*1.9)+.002*math.sin(i*4.1+1) for i in range(22)],mat('stof',(.030,.036,.050),.88,bump=1.,bs=260,var=.4,vs=22,sheen=.4));roer([tuple(haa+v*k) for k in np.linspace(.028,.062,6)],[.046,.047,.047,.047,.047,.046],mat('kant',FA,.7,bump=.8,bs=300));roer([tuple(haa+v*k) for k in np.linspace(.20,.245,6)],[.0585]*6,mat('refleks',(.62,.63,.62),.30,me=.5,bump=.5,bs=900))
    kam(.50,.80,.05,-.20,int(1100*float(os.environ.get('PXF',1))),pers=2.4);gem(os.environ.get('NAVN','haand'))
for n in sys.argv[1:]: globals()[n]()
