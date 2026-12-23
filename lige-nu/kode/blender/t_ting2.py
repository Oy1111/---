"""ting set oppefra, del 2"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pl import *
SP=int(os.environ.get('SP',40));PXF=float(os.environ.get('PXF',1));ARK=HER+'/../ttf/archivo-900.ttf'
def samle(L):
    e=D.objects.new('e',None);bpy.context.scene.collection.objects.link(e)
    for o in L:
        if o.parent is None or o.parent not in L: mw=o.matrix_world.copy();o.parent=e;o.matrix_world=mw
    return e
def flaske():
    for nr,(nv,rul) in enumerate((('bordeaux',.35),('burgundy',2.2),('alsace',.0),('champagne',.15))):
        ny(SP,elev=40);L=ph('wine_bottles_01');k=[o for o in L if o.type=='MESH' and nv in o.name];[D.objects.remove(o,do_unlink=True) for o in L if o not in k and o.type=='MESH'];bpy.context.view_layer.update();a,b=boks(k)
        for o in k: o.matrix_world=M.Translation((-(a[0]+b[0])/2,-(a[1]+b[1])/2,0))@o.matrix_world
        e=samle(k);r=(b[0]-a[0])/2;e.matrix_world=M.Translation((0,-(b[2])/2,r))@M.Rotation(-math.pi/2,4,'X')@M.Rotation(math.pi+rul,4,'Z');kam(.20,.40,.03,-.025,int(900*PXF));gem('flaske%d'%nr)
def bold():
    ny(SP,elev=42);L=ph('dirty_football');a,b=boks(L);e=samle(L);c=(a+b)/2;r=(b[2]-a[2])/2
    for i in range(16): e.matrix_world=M.Translation((0,0,r))@M.Rotation(-i*2*math.pi/16,4,'X')@M.Rotation(.5,4,'Y')@M.Translation(-V(c));kam(.42,.42,.075,-.075,int(330*PXF)) if i==0 else None;gem('bold%02d'%i)
def stoevler():
    for nv,R in (('stoevler0',((0,.12,-.075,0),(0,-.18,.075,-.012))),('stoevler1',((0,.10,-.10,.02),(1.50,-1.05,.13,-.06)))):
        ny(SP,elev=42);L=ph('rubber_boots');gu=mat('gummi',(.93,.50,.015),.28,bump=.12,bs=160,coat=.35,var=.12,vs=30);K=[]
        for n,q in zip(('rubber_boots_l','rubber_boots_r'),R):
            o=[k for k in L if k.name.startswith(n)][0];me=o.data.copy();me.transform(o.matrix_world);k=D.objects.new('st',me);bpy.context.scene.collection.objects.link(k);a=np.array([v.co for v in me.vertices]);me.transform(M.Translation((-(a[:,0].min()+a[:,0].max())/2,-(a[:,1].min()+a[:,1].max())/2,0)))
            k.matrix_world=M.Translation((q[2],q[3],0))@M.Rotation(q[1]+math.pi,4,'Z')@M.Rotation(q[0],4,'Y');bpy.context.view_layer.update();z=min((k.matrix_world@v.co).z for v in me.vertices);k.location.z-=z;saet(k,gu);K.append(k)
        for o in L: D.objects.remove(o,do_unlink=True)
        kam(.86,.86,.10,-.10,int(620*PXF),pers=2.6);gem(nv)
def ur():
    ny(SP,elev=42);L=ph('wall_clock')
    for o in L:
        if 'hand' in o.name: D.objects.remove(o,do_unlink=True)
    L=[o for o in D.objects if o.type=='MESH' and o.name!='fanger'];e=samle(L);e.matrix_world=M.Translation((0,0,0))@M.Rotation(-math.pi/2,4,'X');bpy.context.view_layer.update();a,b=boks(L);e.location.z-=a[2];kam(.40,.40,.02,-.02,int(980*PXF));gem('ur')
def armbaandsur():
    ny(SP,elev=42,verden=1.1);L=ph('digital_wrist_watch');L=[o for o in L if o.type=='MESH'];e=samle(L);bpy.context.view_layer.update();a,b=boks(L);e.location.z-=a[2];kam(.060,.235,.002,-.022,int(1250*PXF));gem('armur')
def shot():
    for i,(c,n) in enumerate((((.50,.012,.012),'r'),((.02,.02,.022),'s'),((.90,.46,.02),'g'))):
        s=ny(SP,elev=42);s.cycles.film_transparent_glass=True;r=.024;h=.055;g=mat('g',(1,1,1),0.,tr=1.);o=cyl(r*.80,h,m=g,v=72,r2=r);o.modifiers.new('s','SOLIDIFY').thickness=.0022;import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.delete(b,geom=[f for f in b.faces if len(f.verts)>4 and f.normal.z>0],context='FACES_ONLY');b.to_mesh(o.data)
        cyl(r*.80,.036,z=.010,m=mat('v',c,.02,ior=1.33,sp=.7),v=72,r2=r*.93);kam(.125,.125,.024,-.024,int(330*PXF),pers=.9);gem('shot%d'%i)
    s=ny(SP,elev=42);s.cycles.film_transparent_glass=True;g=mat('g',(1,1,1),0.,tr=1.);o=cyl(.0192,.055,m=g,v=72,r2=.024);o.modifiers.new('s','SOLIDIFY').thickness=.0022;kam(.125,.125,.024,-.024,int(330*PXF),pers=.9);gem('shot3')
def blister():
    for tom in (0,1):
        ny(SP,elev=36);a,b=.062,.150;fo=mat('folie',(.80,.80,.81),.26,me=1.,bump=.35,bs=420);pl=mat('plast',(.93,.95,.97),.05,al=.30,sp=1.);pi=mat('pille',(.93,.91,.86),.45,bump=.12,bs=700);hu=mat('hul',(.05,.05,.052),.6)
        kasse(a,b,.0012,0,0,0,fo,.0004)
        for j in range(5):
            for i in range(2):
                x=(i-.5)*.029;y=(j-2)*.028
                if tom:
                    cyl(.0088,.0006,x,y,.0010,hu,48);random.seed(j*2+i)
                    for k in range(7): an=k*2*math.pi/7+random.random()*.4;q=kasse(.0052,.0075,.0004,x+math.cos(an)*.0092,y+math.sin(an)*.0092,.0016,fo,.0001,rot=(random.uniform(.5,1.2),0,an+math.pi/2))
                    continue
                q=cyl(.0088,.0040,x,y,.0011,pi,64,bev=.0012);kasse(.013,.0007,.0003,x,y,.0051,mat('r',(.55,.53,.50),.6),.0001,rot=(0,0,.5))
                bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(x,y,.0008),segments=64,ring_count=32);o=bpy.context.object;o.scale=(.0112,.0112,.0074);saet(o,pl)
        tekst('POPPER 500 mg',.0052,0,.0700,.0013,mat('s',(.05,.05,.06),.5),ARK,.00005);kam(.090,.180,.004,-.004,int(900*PXF));gem('blister%d'%tom)
    ny(SP,elev=36);pi=mat('pille',(.93,.91,.86),.45,bump=.12,bs=700);cyl(.0088,.0040,0,0,.0,pi,64,bev=.0012);kasse(.013,.0007,.0003,0,0,.0040,mat('r',(.55,.53,.50),.6),.0001,rot=(0,0,.5));kam(.030,.030,.002,-.002,int(170*PXF));gem('pille')
def prop():
    ny(SP,elev=40);k=mat('kork',(.62,.40,.20),.85,bump=.9,bs=300,var=.45,vs=260);cyl(.0125,.022,m=k,v=48,bev=.002,rot=(math.pi/2,0,0)).location=(0,-.008,.015);cyl(.0155,.014,m=k,v=48,bev=.005,rot=(math.pi/2,0,0)).location=(0,.010,.015);kam(.075,.075,.010,-.010,int(330*PXF));gem('prop')
def popcorn():
    for i in range(6):
        ny(SP,sol=3.2,elev=42);random.seed(i*7+3);m=mat('pop',(.97,.90,.72),.65,bump=.35,bs=260,sss=.35);b2=mat('br',(.50,.20,.035),.5);import bmesh;C_=[(0,0,.012,.0088)]
        for k in range(random.randint(5,7)): a=k*2*math.pi/6+random.random()*.8;r=random.uniform(.0060,.0095);C_.append((math.cos(a)*.0100,math.sin(a)*.0100,.0105+random.uniform(-.004,.005),r))
        C_.append((random.uniform(-.004,.004),random.uniform(-.004,.004),.019,.0070));L=[]
        for x,y,z,r in C_: bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=24,ring_count=16);L.append(bpy.context.object)
        bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in L];bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.object;q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.0011;q.use_smooth_shade=True;s_=o.modifiers.new('sm','SMOOTH');s_.iterations=3;t=D.textures.new('k','CLOUDS');t.noise_scale=.006;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=.0042;saet(o,m)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.0032,location=(random.uniform(-.003,.003),random.uniform(-.003,.003),.0245));saet(bpy.context.object,b2);kam(.056,.056,.004,-.004,int(230*PXF));gem('popcorn%d'%i)
def moent():
    ny(SP,elev=30);g=mat('guld',(.86,.50,.20),.27,me=1.,bump=.25,bs=500);cyl(.0140,.0020,m=g,v=128,bev=.0003);bpy.ops.mesh.primitive_torus_add(major_radius=.0131,minor_radius=.0005,major_segments=128,location=(0,0,.0021));saet(bpy.context.object,g)
    tekst('1',.0150,0,.0022,.0021,g,ARK,.0004,bev=.00018);tekst('SKILLING',.0042,0,-.0072,.0021,g,ARK,.0003,bev=.00010)
    for i in range(48): a=i*2*math.pi/48;bpy.ops.mesh.primitive_uv_sphere_add(radius=.0004,location=(math.cos(a)*.0121,math.sin(a)*.0121,.0021),segments=10,ring_count=6);saet(bpy.context.object,g)
    kam(.036,.036,.0015,-.0015,int(460*PXF));gem('moent')
def stolpe():
    ny(SP,elev=44);g=mat('messing',(.88,.56,.20),.16,me=1.);cyl(.165,.018,m=g,v=128,bev=.008);cyl(.135,.012,z=.018,m=g,v=128,bev=.006);cyl(.026,.92,z=.02,m=g,v=64);cyl(.045,.05,z=.90,m=g,v=64,bev=.015);bpy.ops.mesh.primitive_uv_sphere_add(radius=.042,location=(0,0,.985),segments=48,ring_count=24);saet(bpy.context.object,g);kam(1.4,1.4,.42,-.42,int(560*PXF),z=5);gem('stolpe')
def daase():
    import math as mm
    ny(SP,elev=40);al=mat('alu',(.82,.82,.83),.24,me=1.,bump=.05,bs=300);r=.033;h=.115;gr=mat('groen',(.010,.115,.045),.30,me=.35,coat=.4);hv=mat('hv',(.88,.87,.82),.5);gu=mat('gu',(.86,.17,.012),.4)
    o=cyl(r,h-.016,m=gr,v=96,rot=(math.pi/2,0,0));o.location=(0,0,r);
    for s_,rr in ((1,.027),(-1,.026)): q=cyl(r if s_>0 else rr,.008,m=al,v=96,r2=rr if s_>0 else r,rot=(-math.pi/2,0,0));q.location=(0,s_*(h/2-.004),r)
    def om(s,st,y,m,a=0.):    # tekst boejet om daasen
        import bmesh
        t=tekst(s,st,0,0,0,m,ARK,.0);bpy.context.view_layer.update();me=D.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get()));D.objects.remove(t,do_unlink=True);o=D.objects.new('om',me);bpy.context.scene.collection.objects.link(o);sb=o.modifiers.new('r','REMESH') if 0 else None
        b=bmesh.new();b.from_mesh(me);bmesh.ops.triangulate(b,faces=b.faces);bmesh.ops.subdivide_edges(b,edges=b.edges,cuts=2)
        for v in b.verts: an=v.co.y/r+a;v.co=V((mm.sin(an)*(r+.0003),v.co.x*-1+y,r+mm.cos(an)*(r+.0003))) if 0 else V((-mm.sin(an)*(r+.0003),v.co.x+y,r+mm.cos(an)*(r+.0003)))
        b.to_mesh(me);saet(o,m,False);return o
    om('GRØN',.030,.0,hv,.10);om('ØL',.017,.0,gu,-.75);kam(.105,.165,.010,-.010,int(560*PXF));gem('daase')
for n in sys.argv[1:]: globals()[n]()
