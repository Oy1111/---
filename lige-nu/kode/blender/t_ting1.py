"""ting set oppefra, del 1. python3 t_ting1.py navn navn ..."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pl import *
SP=int(os.environ.get('SP',40));PXF=float(os.environ.get('PXF',1))
def st(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def glas():
    for i,(niv,nv) in enumerate(((.105,'glas0'),(.060,'glas1'),(.016,'glas2'))):
        s=ny(SP,elev=44);s.cycles.film_transparent_glass=True;g=mat('g',(1,1,1),.0,tr=1.,ior=1.45);r=.044;h=.125
        o=cyl(r,h,m=g,v=96,r2=r*1.10);o.modifiers.new('s','SOLIDIFY').thickness=.0028
        for f in list(o.data.polygons): pass
        import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.delete(b,geom=[f for f in b.faces if len(f.verts)>4 and f.normal.z>0],context='FACES_ONLY');b.to_mesh(o.data)
        cyl(r*.985,.006,z=.001,m=mat('bund',(.55,.50,.42),.1,al=.35),v=96)
        l=mat('v',(.80,.20,.012),.03,bump=.05,bs=60,ior=1.33,sp=.6,emi=.10);cyl(r*.955*(1+.1*niv/h),niv-.006,z=.006,m=l,v=96)
        random.seed(4);im=mat('is',(.93,.96,1.),.06,tr=.72,ior=1.25,bump=.5,bs=90,al=.92)
        for k,(x,y,a) in enumerate(((-.014,.016,.4),(.016,.012,1.1),(.002,-.019,.1),(-.021,-.010,.9))): kasse(.0225,.0225,.022,x*.95,y*.95,max(niv-.013,.007),im,.0035,rot=(random.uniform(-.25,.25),random.uniform(-.25,.25),a))
        # appelsinskive paa kanten
        sk=mat('skal',(.88,.26,.01),.45,bump=.4,bs=700);kd=mat('koed',(.95,.42,.03),.30,bump=.7,bs=260,sss=.2);hv=mat('hv',(.93,.80,.55),.6)
        for rr,m,t in ((.0265,sk,.0050),(.0242,hv,.0054),(.0220,kd,.0058)): q=cyl(rr,t,m=m,v=64);q.location=(-.034,.034,h-.004);q.rotation_euler=(.35,.45,0)
        for a in range(8): q=kasse(.0014,.021,.0064,0,0,0,hv,.0003);q.matrix_world=M.Translation((-.034,.034,h-.004))@Euler((.35,.45,0)).to_matrix().to_4x4()@M.Rotation(a*math.pi/4,4,'Z')@M.Translation((0,.0108,0))
        # sugeroer med striber
        A=V((-.010,-.012,.015));B=V((.040,-.030,.185));C=V((.074,-.047,.196));mm=[mat('r1',(.92,.90,.86),.35),mat('r2',(.80,.12,.02),.35)];P=[A.lerp(B,k/14) for k in range(15)]+[B.lerp(C,k/6) for k in range(1,7)]
        for k in range(len(P)-1): c=roer([tuple(P[k]),tuple(P[k].lerp(P[k+1],.5)),tuple(P[k+1]+(P[k+1]-P[k])*.06)],.0044,mm[k%2])
        kam(.30,.30,.028,-.026,int(900*PXF),pers=1.1);gem(nv)
def smoeg():
    ny(SP,elev=38);pap=mat('pap',(.90,.88,.83),.75,bump=.35,bs=900);fil=mat('fil',(.78,.36,.09),.7,bump=.2,bs=500,var=.45,vs=500);ask=mat('ask',(.20,.195,.19),.95,bump=1.,bs=900,var=.6,vs=600);gl=mat('gl',(1.,.16,.01),.9,emi=5.)
    a=cyl(.0042,.024,m=fil,v=48,rot=(0,math.pi/2,0));a.location=(-.031,0,.0045);b=cyl(.00405,.052,m=pap,v=48,rot=(0,math.pi/2,0));b.location=(.007,0,.0045);r=cyl(.00428,.0012,m=mat('guld',(.75,.52,.18),.3,me=1.),v=48,rot=(0,math.pi/2,0));r.location=(-.0195,0,.0045)
    c=cyl(.0040,.0022,m=gl,v=48,rot=(0,math.pi/2,0));c.location=(.0341,0,.0045);d=cyl(.0039,.013,m=ask,v=48,r2=.0030,rot=(0,math.pi/2,0));d.location=(.0416,0,.0043);t=D.textures.new('k','CLOUDS');t.noise_scale=.004;d.modifiers.new('s','SUBSURF').levels=3;d.modifiers['s'].render_levels=4;q=d.modifiers.new('d','DISPLACE');q.texture=t;q.strength=.003
    kam(.110,.040,.004,-.004,int(900*PXF));gem('smoeg')
def _parapl(vendt):
    ny(SP,elev=46);R=.52;n=8;na,nr=n*24,60;th=np.linspace(0,2*np.pi,na+1);r=np.linspace(.012,1,nr);T_,RR=np.meshgrid(th,r);k=np.abs(np.sin(T_*n/2));kant=1-.085*k*RR**3      # kanten buer ind mellem ribberne
    if not vendt: Z=.30*(1-RR**2.1)-.045*k*RR**1.5+.62
    else: kant=(1-.30*k**.8*RR**2.2)*.86;Z=.10+.44*RR**1.35-.05*k*RR**1.6+.55
    X=RR*kant*R*np.cos(T_);Y=RR*kant*R*np.sin(T_);st_=mat('stof',(.020,.021,.024),.42,bump=.18,bs=700,sp=.5);st2=mat('stof2',(.78,.145,.010),.45,bump=.18,bs=700)
    for i in range(n): q=slice(i*24,(i+1)*24+1);o=felt(X[:,q],Y[:,q],Z[:,q],st_ if i%2 else st2);o.modifiers.new('s','SOLIDIFY').thickness=.002
    me=mat('me',(.75,.75,.75),.25,me=1.)
    for i in range(n):
        a=i*2*math.pi/n;P=[(math.cos(a)*q*R,math.sin(a)*q*R,(.30*(1-q**2.1)+.623 if not vendt else .10+.44*q**1.35+.560)) for q in np.linspace(.03,1.015,12)];P=[(p[0]*(.86 if vendt else 1),p[1]*(.86 if vendt else 1),p[2]) for p in P];
        if vendt: roer(P,.0042,me);roer([(math.cos(a)*q*R,math.sin(a)*q*R,.50+.40*q) for q in (.02,.25,.52)],.0034,me)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.009,location=P[-1]);saet(bpy.context.object,me)
    if vendt: roer([(0,0,.1),(0,0,.5),(.0,0,1.05)],.006,me);roer([(0,0,1.02),(0,0,1.16),(.03,0,1.20),(.06,.0,1.17),(.062,0,1.13)],.013,mat('tr',(.24,.09,.025),.35,var=.5,vs=60))
    else: roer([(0,0,.85),(0,0,.93),(0,0,.99)],[.010,.008,.004],me)
    kam(1.75,1.75,.30,-.30,int(820*PXF),z=5);gem('paraply1' if vendt else 'paraply0')
def paraply(): _parapl(0);_parapl(1)
def stol():
    for i,r in enumerate(((0,0,.5),(1.45,.2,1.2),(-1.2,.7,2.6),(2.9,.35,.3),(.5,1.5,4.))):
        ny(SP,elev=44);L=ph('plastic_monobloc_chair_01');e=D.objects.new('e',None);bpy.context.scene.collection.objects.link(e)
        for o in L:
            if o.parent is None: o.parent=e
        for m in D.materials:
            if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes: pass
        e.rotation_euler=r;a,b=boks(L);e.location=(-(a[0]+b[0])/2,-(a[1]+b[1])/2,-a[2]);kam(1.75,1.75,.32,-.32,int(560*PXF),z=5);gem('stol%d'%i)
def trampolin():
    ny(SP,elev=44);R=1.5;me=mat('me',(.55,.56,.57),.3,me=1.);cyl(R*.80,.006,z=.78,m=mat('dug',(.010,.010,.012),.7,bump=.4,bs=900),v=128);bl=mat('pude',(.020,.075,.30),.45,bump=.25,bs=40)
    bpy.ops.mesh.primitive_torus_add(major_radius=R*.915,minor_radius=.135,major_segments=160,location=(0,0,.80));o=bpy.context.object;o.scale=(1,1,.22);saet(o,bl)
    for i in range(8): a=(i+.5)*math.pi/4;q=kasse(.006,.24,.012,math.cos(a)*R*.915,math.sin(a)*R*.915,.826,mat('s',(.012,.045,.18),.5),.002,rot=(0,0,a-math.pi/2))
    for i in range(72): a=i*2*math.pi/72;roer([(math.cos(a)*R*.795,math.sin(a)*R*.795,.79),(math.cos(a)*R*.82,math.sin(a)*R*.82,.79),(math.cos(a)*R*.85,math.sin(a)*R*.85,.79)],.007,me)
    for i in range(6): a=i*math.pi/3+.2;roer([(math.cos(a)*R*1.03,math.sin(a)*R*1.03,0),(math.cos(a)*R*1.03,math.sin(a)*R*1.03,1.),(math.cos(a)*R*1.03,math.sin(a)*R*1.03,1.75)],.022,me)
    tekst('MAKS. 1 PERSON',.13,0,-1.02,.79,mat('h',(.6,.6,.58),.6),HER+'/../ttf/archivo-900.ttf',.0005);kam(5.0,5.0,.72,-.72,int(1000*PXF),z=8);gem('trampolin')
def rist():
    ny(SP,elev=36);j=mat('jern',(.105,.092,.080),.55,me=.75,bump=.8,bs=70,var=.75,vs=9);a,b=.36,.46;so=mat('hul',(.004,.004,.004),1.);kasse(a+.05,b+.05,.004,0,0,-.0035,so,.001)
    for x in (-1,1): kasse(.034,b+.07,.020,x*(a/2+.005),0,.0,j,.004)
    for y in (-1,1): kasse(a+.04,.034,.020,0,y*(b/2+.005),.0,j,.004)
    for i in range(9): kasse(.0165,b,.016,-a/2+.040+i*(a-.08)/8,0,.0,j,.004)
    for y in (-b*.17,b*.17): kasse(a,.017,.014,0,y,.0,j,.003)
    kam(.50,.60,0,0,int(900*PXF));gem('rist')
def noegle():
    ny(SP,elev=40);so=mat('fob',(.014,.014,.016),.35,bump=.05,bs=600,coat=.2);kr=mat('krom',(.80,.80,.80),.14,me=1.);gu=mat('gummi',(.05,.05,.055),.7)
    kasse(.034,.062,.012,0,.0,.001,so,.0085,seg=8);kasse(.026,.013,.0012,0,.017,.0125,gu,.0012);kasse(.026,.013,.0012,0,.001,.0125,gu,.0012);kasse(.026,.013,.0012,0,-.015,.0125,mat('o',(.80,.15,.01),.5),.0012);kasse(.012,.008,.013,0,.034,.001,kr,.002)
    q=kasse(.0085,.052,.0022,0,.063,.006,kr,.0004)
    for k in range(6): kasse(.0022,.0030,.0030,.0046-.0012*(k%2),.047+k*.0065,.0056,so,.0002)
    bpy.ops.mesh.primitive_torus_add(major_radius=.0145,minor_radius=.0011,location=(0,-.043,.0045),rotation=(.18,.1,0));saet(bpy.context.object,kr);bpy.ops.mesh.primitive_torus_add(major_radius=.0135,minor_radius=.0010,location=(.006,-.060,.005),rotation=(-.2,.2,.3));saet(bpy.context.object,kr)
    q=kasse(.026,.052,.0035,.016,-.093,.0005,mat('laeder',(.30,.095,.025),.55,bump=.7,bs=350,var=.35,vs=60),.0016,rot=(0,0,.28));tekst('MIN BIL',.0068,.0165,-.094,.0043,mat('h',(.85,.80,.68),.6),HER+'/../ttf/archivo-900.ttf',.0001,rot=.28+math.pi/2)
    kam(.115,.23,.008,-.020,int(900*PXF));gem('noegle')
def bil():
    ny(SP,sol=2.6,elev=42,verden=1.15);nx_,ny_=300,740;x=np.linspace(-1,1,nx_);y=np.linspace(-2.36,2.36,ny_);YY,XX=np.meshgrid(y,x,indexing='ij')
    q=np.abs(YY/2.362);w=.925*(1-q**9)**.5*(1-.045*st(1.3,2.3,YY)-.03*st(-1.4,-2.3,YY))+1e-4;X=XX*w;e=np.abs(XX)
    zb=np.interp(YY,[-2.36,-2.2,-1.7,-1.,0,1.,1.35,2.,2.25,2.36],[.55,.92,1.00,.98,.96,.97,.95,.82,.70,.50]);Z=zb*(1-.55*np.clip((e-.80)/.20,0,1)**2.4)+.022*np.cos(np.clip((e-.62)/.2,-1,1)*math.pi/2)*st(.9,1.5,YY)
    taget=np.interp(YY,[-2.1,-1.8,-1.25,-.85,-.2,.35,.62,1.12,1.2],[0,.05,.33,.44,.50,.47,.40,.03,0]);wc=np.interp(YY,[-2.1,-1.2,-.4,.4,1.15],[.55,.66,.70,.68,.74]);kab=np.clip((wc+.10-np.abs(X))/.17,0,1);kab=kab*kab*(3-2*kab);Z=Z+taget*kab
    def ln(d,b=.006,dy=.010): return dy*np.exp(-(d/b)**2)
    m=np.abs(X)<.72;Z-=ln(YY-1.20)*m+ln(np.abs(X)-.66-.05*st(1.2,2.1,-YY+3.3)*0)*(YY>1.2)*(YY<2.12)+ln(YY-2.12)*(np.abs(X)<.66);sd=np.abs(X)>.60
    for yy in (.86,-.10,-1.02): Z-=ln(YY-yy)*sd
    Z-=ln(YY+1.72)*(np.abs(X)<.62)
    lak=mat('lak',(.012,.013,.015),.16,me=.35,coat=1.,sp=.6);rude=mat('rude',(.003,.004,.005),.03,sp=.9,coat=.6);lys=mat('lys',(1.,.97,.90),.2,emi=7.);bag=mat('bag',(.8,.015,.008),.2,emi=2.2);graa=mat('graa',(.16,.16,.17),.35,me=.6)
    aX=np.abs(X);forr=(YY>.50)&(YY<1.10)&(aX<np.interp(YY,[.5,1.1],[.60,.70]));tag=(YY>-.78)&(YY<.40)&(aX<.555);bagr=(YY>-1.72)&(YY<-.88)&(aX<np.interp(YY,[-1.72,-.88],[.50,.58]));side=(aX>.655)&(aX<.775)&(YY<.72)&(YY>-1.28)&(np.abs(YY+.10)>.035)
    fl=(YY>1.92)&(YY<2.20)&(aX>np.interp(YY,[1.92,2.2],[.70,.52]))&(e<.93);bl=(YY<-2.10)&(YY>-2.24)&(aX>.42)&(e<.95);g=forr|tag|bagr|side
    # inddel feltet i flader efter materiale
    Fm=np.zeros(X.shape,int);Fm[g]=1;Fm[fl]=2;Fm[bl]=3;f=lambda k:(Fm[:-1,:-1]==k);o=felt(X,YY,Z,lak);o.data.materials.append(rude);o.data.materials.append(lys);o.data.materials.append(bag);o.data.polygons.foreach_set('material_index',Fm[:-1,:-1].reshape(-1).astype(np.int32));o.data.update()
    for sx in (-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(sx*.99,.70,1.0));k=bpy.context.object;k.scale=(.115,.075,.075);saet(k,lak);kasse(.012,.16,.02,sx*.80,-.02,.955,graa,.005);kasse(.012,.16,.02,sx*.80,-.95,.965,graa,.005)
    # viskere og skiltet i forruden
    for x0,x1 in ((-.55,-.05),(.0,.5)): roer([(x0,1.13,.985),((x0+x1)/2,1.10,1.0),(x1,1.06,1.03)],.008,graa)
    tekst('Uber',.30,0,-.20,1.468,mat('h',(.92,.92,.90),.5),HER+'/../ttf/inter-600.ttf',.001);tekst('Uber',.085,.44,.90,1.215,mat('h',(.95,.95,.95),.5,emi=.4),HER+'/../ttf/inter-600.ttf',.001)
    kam(3.1,5.4,.42,-.18,int(1250*PXF),pers=9.);gem('bil')
for n in sys.argv[1:]: globals()[n]()
