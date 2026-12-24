"""loevblaeseren set oppefra: sort roer med fladt mundstykke, orange ring og en arbejdshandske om roeret. python3 t_blaes.py navn [r g b] [px]"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pl import *
FIG=os.path.join(HER,'../../../langt-vaek/figurer');os.environ.setdefault('FIGURGLB',os.path.join(HER,'../../../.claude/skills/3d-lyric-stil/figurer'));sys.path.insert(0,FIG)   # de faerdige figurer ligger i 3D-skillet (lavet med langt-vaek/figurer/mk.py)
import lib
navn=sys.argv[1];FA=tuple(float(q) for q in sys.argv[2:5]) if len(sys.argv)>4 else (.86,.17,.012);PX=int(sys.argv[5]) if len(sys.argv)>5 else 900
E_=lambda k,d: float(os.environ.get(k,d))
s=ny(int(E_('SP',48)),sol=3.4,elev=42,verden=.8,fang=False)
R=.043;TIP=.62;ZB=.17                                    # roerets radius, spidsens y, roerets hoejde over jorden
sort=mat('sort',(.018,.018,.020),.42,bump=.10,bs=420,sp=.45);slidt=mat('slidt',(.075,.072,.068),.62,bump=.35,bs=160,var=.7,vs=30);far=mat('far',FA,.33,bump=.05,bs=300,coat=.25);hvid=mat('hvid',(.80,.78,.72),.5);gummi=mat('gummi',(.012,.012,.012),.75)
# roeret som loft af superellipser langs y
def loft(Y,A,B,E,m,z=ZB,n=96,ribber=0.):
    X=[];th=np.linspace(0,2*np.pi,n+1)
    P=np.zeros((len(Y),n+1,3))
    for i,(y,a,b,e) in enumerate(zip(Y,A,B,E)):
        c,s_=np.cos(th),np.sin(th);r=1.+ribber*np.exp(-((np.abs(np.abs(c))-1)/.012)**2);P[i,:,0]=a*np.sign(c)*np.abs(c)**(2/e)*r;P[i,:,1]=y;P[i,:,2]=z+b*np.sign(s_)*np.abs(s_)**(2/e)
    return felt(P[...,0],P[...,1],P[...,2],m)
def glat(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
Y=np.linspace(.355,TIP,70);k=glat(.39,.60,Y);loft(Y,R*(1+k*.95),R*(1-k*.52),2+k*1.6,sort)
Y=np.array([TIP-.030,TIP-.026,TIP-.004,TIP]);loft(Y,np.array([R*1.93,R*2.02,R*2.04,R*1.96]),np.array([R*.50,R*.57,R*.58,R*.52]),np.full(4,3.6),slidt)
Y=np.array([TIP-.0005,TIP-.02,TIP-.10]);loft(Y,np.array([R*1.90,R*1.84,R*1.7]),np.array([R*.47,R*.43,R*.42]),np.full(3,3.5),gummi)
for x in (-.030,0,.030): kasse(.0035,.13,.004,x*1.25,TIP-.135,ZB+R*.50+.001,sort,.0015)            # afstivere paa mundstykket
Y=np.linspace(-.62,.37,60);loft(Y,np.full(60,R*1.10),np.full(60,R*1.10),np.full(60,2.),sort,ribber=.10)
for y,b,m in ((.360,.030,far),(.325,.012,sort),(-.06,.018,far),(-.085,.010,sort)): loft(np.array([y-b/2-.003,y-b/2,y+b/2,y+b/2+.003]),np.array([R*1.12,R*1.24,R*1.24,R*1.12]),np.array([R*1.12,R*1.24,R*1.24,R*1.12]),np.full(4,2.),m)
kasse(.020,.030,.010,0,.300,ZB+R*1.10,far,.004)
F=HER+'/../ttf/archivo-900.ttf'
tekst('BLÆST',.030,.0,.205,ZB+R*1.115,hvid,F,.0004,math.pi/2);tekst('2000 W',.013,.0165,.205,ZB+R*1.10,far,F,.0004,math.pi/2)
# haanden
ch=lib.Char('hero');ch.pose(aim=dict(LeftArm=(.30,-.35,-1.),LeftForeArm=(-.42,-.90,-.16),LeftHand=(-E_('HX',.92),-E_('HY',.45),-E_('HZ',0))),curl=(E_('CU',.95),.3),twist=dict(LeftHand=E_('TW',1.1),LeftForeArm=E_('TW',1.1)*.6))
ch.place(0,0,0,math.pi);bpy.context.view_layer.update()
mj=ch.rig.matrix_world@ch.rig.matrix_basis.inverted()@ch.rig.matrix_world.inverted()@V((0,0,0))
def led(b): p=ch.rig.pose.bones[ch.pre+b];return ch.rig.matrix_world@p.head
ch.rig.scale=(1.16,)*3;bpy.context.view_layer.update();maal=V((E_('MX',-.022),.068,ZB+R*1.10+E_('MZ',.012)));d=maal-led('LeftHandMiddle1');ch.rig.location+=d;bpy.context.view_layer.update();haand,albue=led('LeftHand'),led('LeftForeArm');print('haandled',haand,'albue',albue)
dg=bpy.context.evaluated_depsgraph_get();kr=[m for m in ch.mesh if 'krop' in m.name][0];vg={g.index:g.name for g in kr.vertex_groups};keep=set()
for v in kr.data.vertices:
    w=sum(g.weight for g in v.groups if 'LeftHand' in vg[g.group] );wf=sum(g.weight for g in v.groups if 'LeftForeArm' in vg[g.group])
    if w>.02 or wf>.4: keep.add(v.index)
ev=kr.evaluated_get(dg);me=D.meshes.new_from_object(ev);import bmesh;bm=bmesh.new();bm.from_mesh(me);bm.transform(kr.matrix_world)
bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in keep],context='VERTS');bm.normal_update()
for v in bm.verts: v.co+=v.normal*.0035
m2=D.meshes.new('handske');bm.to_mesh(m2);ho=D.objects.new('handske',m2);s.collection.objects.link(ho)
hm=mat('handske',(.055,.057,.060),.80,bump=.9,bs=520,var=.45,vs=40,sheen=.25);saet(ho,hm);q=ho.modifiers.new('s','SUBSURF');q.levels=q.render_levels=2
tx=D.textures.new('fold','CLOUDS');tx.noise_scale=.022;dp=ho.modifiers.new('d','DISPLACE');dp.texture=tx;dp.strength=.006;dp.mid_level=.5
kn=mat('knoer',FA,.45,bump=.3,bs=200)                       # knoklerne er forstaerket med farvet gummi
for f in ('Index','Middle','Ring','Pinky'):
    a,b=led('LeftHand%s1'%f),led('LeftHand%s2'%f);p=a.lerp(b,.10)+V((0,0,.0125));bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=32,ring_count=16);o=bpy.context.object;o.scale=(.0125,.0098,.0060);o.rotation_euler=(b-a).to_track_quat('X','Z').to_euler();saet(o,kn)
for m in ch.mesh: D.objects.remove(m,do_unlink=True)
# aermet med refleks
v=(albue-haand).normalized();P=[haand+v*k for k in np.linspace(.035,.52,22)];rs=[.043+.020*glat(0,.35,i/21)+.0035*math.sin(i*1.9)+.002*math.sin(i*4.1+1) for i in range(22)];sl=roer([tuple(p) for p in P],rs,mat('stof',(.030,.036,.050),.88,bump=1.,bs=260,var=.4,vs=22,sheen=.4))
P=[haand+v*k for k in np.linspace(.028,.062,6)];roer([tuple(p) for p in P],[.046,.047,.047,.047,.047,.046],mat('kant',FA,.7,bump=.8,bs=300))
P=[haand+v*k for k in np.linspace(.20,.245,6)];roer([tuple(p) for p in P],[.0585]*6,mat('refleks',(.62,.63,.62),.30,me=.5,bump=.5,bs=900))
if os.environ.get('TJEK'): kam(.42,.42,-.05,-.08,360,pers=2.6);gem(navn)
else: kam(.66,1.32,-.10,.03,PX*2,pers=2.6);gem(navn)
