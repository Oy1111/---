"""Alle opstillinger (plader) i vaskekaelderen. python3 plader.py navn spp skala [grupper]"""
import sys;from toej import *;from bib import _nt
T=K+'/toej'
def STOF(): return M('stof',(.74,.74,.74),.82,tex='waffle_pique_cotton',ts=.15,farve=False,nor=.75,sheen=.25)
def TRAE(): return M('trae',(.52,.36,.21),.62,smudge=.15,orange=.4)
def rundplade(n,w,h,t,r,m,loc=(0,0,0),rot=(0,0,0),bev=.0008,seg=10):
    """plade i xz-planet med runde hjoerner, forsiden mod -y"""
    P=[]
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(seg+1): a=rad(a0+90*i/seg);P.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    bm=bmesh.new();f=[bm.verts.new((x,-t/2,z)) for x,z in P];b=[bm.verts.new((x,t/2,z)) for x,z in P];nn=len(P);bm.faces.new(f[::-1]);bm.faces.new(b)
    for i in range(nn): bm.faces.new((f[i],f[(i+1)%nn],b[(i+1)%nn],b[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if bev: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and max(len(q.verts) for q in e.link_faces)>8],offset=bev,segments=3,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free();return ob(n,me,m,loc,rot,40)
def loekker(me):
    bm=bmesh.new();bm.from_mesh(me);E=[e for e in bm.edges if len(e.link_faces)==1];nb={}
    for e in E:
        a,b=e.verts[0].index,e.verts[1].index;nb.setdefault(a,[]).append(b);nb.setdefault(b,[]).append(a)
    co={v.index:v.co.copy() for v in bm.verts};bm.free();S=set();R=[]
    for s in nb:
        if s in S: continue
        L=[s];S.add(s);c=s
        while True:
            n=[q for q in nb[c] if q not in S]
            if not n: break
            c=n[0];S.add(c);L.append(c)
        if len(L)>12: R.append([co[i] for i in L])
    return R
def haeng(n,x,y,z,rot=0,s=1.,mat=None,krave=True):
    o=hent(f'{T}/{n}.blend',n);o.location=(x,y,z);o.rotation_euler=(0,0,rot);o.scale=(s,)*3;o.data.materials.clear();o.data.materials.append(mat or STOF());K_=[]
    for L in loekker(o.data):
        mx=sum(abs(p.x) for p in L)/len(L);mz=sum(p.z for p in L)/len(L);hals=mz>-.12 and abs(sum(p.x for p in L)/len(L))<.05
        c=bpy.data.curves.new(n+'kant','CURVE');c.dimensions='3D';c.bevel_depth=.0062 if hals else .0024;c.bevel_resolution=3;sp=c.splines.new('POLY');G=[(L[i-1]+L[i]*2+L[(i+1)%len(L)])/4 for i in range(len(L))];sp.points.add(len(G)-1);sp.use_cyclic_u=True
        for p,q in zip(sp.points,G): p.co=(*(q+V((0,0,-.002 if hals else 0))),1)
        k=bpy.data.objects.new(n+('krave' if hals else 'kant'),c);bpy.context.collection.objects.link(k);k.parent=o;c.materials.append(mat or STOF());K_.append((hals,k))
    faerdig(o);return o,json.load(open(f'{T}/{n}.json')),K_
def bag_fast(o):
    """gemmer den bloede form som et almindeligt net: SUBSURF+SOLIDIFY holder ellers ca. 1 GB pr. troeje (2 GB under render)"""
    ny=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=ny;return o
def klemme(x,y,z,rot=0):
    for d in(-1,1): boks('klemme',.0095,.0058,.072,(x,y+d*.0052,z+.006),TRAE(),.0014,2,rot=(rad(d*2.5),rad(rot),0))
    cyl('fjeder',.0042,.0125,(x,y,z+.010),M('krom',(.74,.75,.77),.10,1,smudge=.08),rot=(0,rad(rot),rad(90)),seg=16)
def snor(x0,x1,y,z,haeld=.012,n=9): return roer('snor',[(x0+(x1-x0)*i/(n-1),y,z-haeld*math.sin(math.pi*i/(n-1))) for i in range(n)],.0024,M('snor',(.62,.66,.60),.45,orange=.6))
def boejle(x,y,z,pt,s=1.,kroget=.115,ned=.013,r=.0070,ind=.90):
    z-=.011+ned;kroget+=ned;sk=pt['sk'];m=TRAE();c=roer('boejle',[(x-sk[0]*ind*s,y+.034,z+sk[1]*ind*s-.006),(x-sk[0]*.55*s,y+.034,z+sk[1]*.46*s-.002),(x-.075*s,y+.020,z+.006*s+ned*.45),(x-.035*s,y+.004,z+.013*s+ned*.45),(x+.035*s,y+.004,z+.013*s+ned*.45),(x+.075*s,y+.020,z+.006*s+ned*.45),(x+sk[0]*.55*s,y+.034,z+sk[1]*.46*s-.002),(x+sk[0]*ind*s,y+.034,z+sk[1]*ind*s-.006)],r,m)
    k=M('krom',(.74,.75,.77),.10,1,smudge=.08);P=[(x,y,z+.012*s),(x,y,z+kroget-.030)]+[(x+.020*math.sin(a)-.0,y,z+kroget-.012-.020*math.cos(a)) for a in np.linspace(.1,4.2,9)];roer('krog',P,.0019,k)
def seng(R=55,y=-1.15,**k): lysroer('R',(0,y,2.36),w=R,**k)
def solind(centrum,d,w=4.2,b=.95,h=1.25,ruder=(2,3),sp=.035,vinkel=.7): sol('S',d,w,vinkel);return gobo('S',centrum,d,b,h,ruder,sp)
RD=dict(R=1,M=1,S=1)
def front():
    maskine();rum();seng();skive('M',(0,-.036,DZ),(0,-2,DZ-.15),.15,9);solind((.02,0,.62),(.55,.78,-.46))
    roer('vandroer',[(-.262,.60,2.4),(-.262,.60,1.2),(-.262,.60,.3)],.011,M('kobber',(.72,.42,.28),.32,1,smudge=.25));cam((0,-2.55,.93),(0,0,.625),mm=78,f=4,fokus=(0,-.03,DZ));return 'RMS'
def port():
    maskine();rum();seng();skive('M',(0,-.036,DZ),(0,-2,DZ-.15),.15,9);solind((.0,0,.44),(.55,.78,-.40),b=.62,h=.80,ruder=(2,3),sp=.03);cam((0,-2.0,.50),(0,0,.470),mm=112,f=5.6,fokus=(0,-.035,DZ));return 'RMS'
def strip():
    maskine();
    for i in(-2,-1,1,2): maskine(x=i*.62,id=f'_{i}')
    rum(-3.108,3.108,bag=True);areal('R',(0,-1.15,2.30),(0,0,.3),6,.2,190)
    for i in range(-3,4): skive('M',(i*.62,-.036,DZ),(i*.62,-2,DZ-.15),.15,9)
    c=cam((0,-3.,.50),(0,0,.50),f=0);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=.62;return 'RM'
def drej_():
    p=M('panel',(.70,.70,.68),.34,smudge=.12,orange=.18,ao=.3);boks('plade',.8,.03,.9,(0,.015,0),p,.004);mk=mats();boks('ramme',.176,.010,.072,(0,-.001,.108),mk['graa'],.004,4);boks('glas',.160,.006,.056,(0,-.0045,.108),mk['sortglas'],.002)
    drej('kr',[(.058,0),(.058,-.005),(.054,-.008),(.048,-.0065),(.048,0)],mk['krom'],(0,0,-.052));drej('kn',[(.0435,-.002),(.0428,-.030),(.0405,-.0355),(.0378,-.0368),(.0374,-.0360),(0,-.0358)],mk['stål'],(0,0,-.052),seg=360,rib=(60,.011,.0382))
    for i in range(3): boks(f'ta{i}',.030,.008,.012,(-.062+i*.062,-.003,.052),mk['graa'],.003)
    areal('R',(-.35,-.8,1.1),(0,0,0),.10,1.25,14);areal('R',(.9,-1.6,.5),(0,0,0),.6,.6,5);areal('D',(0,-.004,.108),(0,-1,.05),.15,.045,.10);solind((.0,0,.0),(.62,.70,-.42),b=.20,h=.30,ruder=(2,2),sp=.012,w=4.,vinkel=.35)
    flade('panel',(-.13,0,.24),(.13,0,.24),(.13,0,-.24),(-.13,0,-.24));flade('disp',(-.080,-.0076,.136),(.080,-.0076,.136),(.080,-.0076,.080),(-.080,-.0076,.080));flade('knap',(-.045,-.0360,-.007),(.045,-.0360,-.007),(.045,-.0360,-.097),(-.045,-.0360,-.097))
    cam((-.13,-1.0,.10),(0,0,.022),mm=81,f=5.6,fokus=(0,-.004,.04));return 'RDS'
def rumprops():
    m=mats();g=M('roerm',(.58,.60,.56),.45,smudge=.2,orange=.5)
    for z,r in((2.23,.028),(2.13,.019)): roer('r',[(-3,.60,z),(0,.60,z),(3,.60,z)],r,g)
    for x in(-.31,.31): roer('r',[(x,.61,2.13),(x,.61,1.6),(x,.61,.4)],.012,M('kobber',(.72,.42,.28),.32,1,smudge=.25));cyl('ventil',.022,.03,(x,.585,1.18),m['krom'],seg=24)
def vindue(x0=.27,x1=.93,z0=1.66,z1=2.06,y=.652):
    k=M('karm',(.66,.67,.63),.4,smudge=.2,orange=.4);w=.035;W=x1-x0;H=z1-z0;cx=(x0+x1)/2;cz=(z0+z1)/2
    for a,b,c,d in((W+.08,w,cx,z0-.02),(W+.08,w,cx,z1+.02),(.028,H,cx,cz)): boks('kv',a if b!=H else .028,.05,b,(c,y-.02,d),k,.004)
    for x in(x0-.02,x1+.02): boks('kv',w,.05,H+.08,(x,y-.02,cz),k,.004)
    l=plan('rude',x0,x1,z0,z1,y-.004,lys('rude',s=6));gruppe('V',l);a=areal('V',(cx,y-.06,cz),(cx,-3,cz-1.3),W,H,9);flade('rude',(x0,y-.004,z1),(x1,y-.004,z1),(x1,y-.004,z0),(x0,y-.004,z0))
def rum_():
    maskine();maskine(x=-.635,id='_a');maskine(x=.635,id='_b');rum(-1.42,1.42,bag=True);rumprops();vindue()
    for d,o in(('dorL',-.635),('dorR',.635)): flade(d,(o-.17,-.022,DZ+.17),(o+.17,-.022,DZ+.17),(o+.17,-.022,DZ-.17),(o-.17,-.022,DZ-.17))
    flade('gulv',(-1.4,.0,0),(1.4,0,0),(1.4,-3.,0),(-1.4,-3.,0));flade('vaeg',(-1.4,.65,2.4),(1.4,.65,2.4),(1.4,.65,.9),(-1.4,.65,.9))
    a=lysroer('R',(-.72,-.9,2.38),w=34,rot=1);lysroer('R',(.72,-.9,2.38),w=34,rot=1)
    for x in(-.635,0,.635): skive('M' if x==0 else 'N',(x,-.036,DZ),(x,-2,DZ-.25),.15,9)
    drej('rist',[(.115,.002),(.115,-.003),(.098,-.004),(.096,0)],mats()['stål'],(.0,-1.05,.003),rot=(rad(-90),0,0));cyl('hulg',.097,.004,(0,-1.05,.001),sort(),rot=(rad(90),0,0))
    for i in range(-4,5): x=i*.021;L=2*math.sqrt(max(0,.096**2-x*x));boks('riste',.010,L,.005,(x,-1.05,.003),mats()['stål'],.001)
    hent_model('bleach_bottle',(-.52,.20,.866),(0,0,.5),1.);hent_model('all_purpose_cleaner',(-.70,.24,.866),(0,0,-.4),1.);hent_model('football',(-.86,-.85,.0),(0,.4,.3),1.);hent_model('plastic_crate_01',(.80,-.60,.0),(0,0,.35),1.1);hent_model('plastic_broom',(1.33,.40,.0),(0,0,-1.2),1.)
    solind((.0,.0,.75),(.52,.80,-.50),b=1.3,h=1.25,ruder=(2,2),sp=.05,w=3.6);cam((0,-3.35,1.30),(0,0,1.04),mm=41,f=5.6,fokus=(0,0,.5));return 'RMNVS'
def tromlestof():
    if 'tromle' in bpy.data.materials: return bpy.data.materials['tromle']
    import skia
    n=8;s=128;p=f'{K}/tex/hul.png'
    if not os.path.exists(p):
        S=skia.Surface(s,s*2);c=S.getCanvas();c.clear(skia.ColorWHITE);q=skia.Paint(Color=skia.ColorBLACK,AntiAlias=True)
        for x,y in((32,64),(96,192)): [c.drawCircle(x+a*s,y+b*2*s,21,q) for a in(-1,0,1) for b in(-1,0,1)]
        S.makeImageSnapshot().save(p,skia.kPNG)
    m,nt,nd,L,o=_nt('tromle');b=nd('BsdfPrincipled');L(b.outputs[0],o.inputs[0]);t=nd('TexImage');t.image=bpy.data.images.load(p);t.image.colorspace_settings.name='Non-Color';tc=nd('TexCoord');L(tc.outputs['UV'],t.inputs[0]);mx=nd('Mix',data_type='RGBA');L(t.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=(.006,.006,.007,1);mx.inputs[7].default_value=(.60,.61,.62,1);L(mx.outputs[2],b.inputs['Base Color']);b.inputs['Metallic'].default_value=1;ns=nd('TexNoise');ns.inputs['Scale'].default_value=9;ns.inputs['Detail'].default_value=8;L(tc.outputs['Object'],ns.inputs[0]);mr=nd('MapRange');mr.inputs[3].default_value=.14;mr.inputs[4].default_value=.36;L(ns.outputs[0],mr.inputs[0]);L(mr.outputs[0],b.inputs['Roughness']);bp=nd('Bump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.0016;L(t.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);return m
def tromle(r=.245,y0=.045,y1=.33,ribber=3,rot=0.,bund=True):
    """tromlen som et objekt, der kan drejes om y (origo i doerens midte)"""
    m=tromlestof();h=bpy.data.objects.new('tromle',None);bpy.context.collection.objects.link(h);h.location=(0,0,DZ);N=192;ps=.011;U=round(2*math.pi*r/ps)
    def fl(prof,uvs,n):
        Vx=[(p[0]*math.cos(2*math.pi*i/N),p[1],p[0]*math.sin(2*math.pi*i/N)) for p in prof for i in range(N+1)];F=[];UV=[]
        for j in range(len(prof)-1):
            for i in range(N):
                F.append((j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i));UV+=[uvs(i/N,prof[j]),uvs((i+1)/N,prof[j]),uvs((i+1)/N,prof[j+1]),uvs(i/N,prof[j+1])]
        me=bpy.data.meshes.new(n);me.from_pydata(Vx,[],F);u=me.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(UV)];o=ob(n,me,m,kant=30);o.parent=h;return o
    fl([(r,y0+(y1-y0)*i/6) for i in range(7)],lambda a,p:(a*U,p[1]/(ps*1.73)),'trvaeg')
    if bund:
        # bagvaeg: praeget stjerne og huller i ringe
        fl([(r,y1),(r-.012,y1+.012),(.205,y1+.013),(.198,y1+.004),(.15,y1+.001),(.10,y1-.004),(.075,y1-.012),(.068,y1-.013),(.03,y1-.013),(0.0005,y1-.014)],lambda a,p:(a*max(6,round(2*math.pi*max(p[0],.02)/(ps*1.35)/6)*6) if 0 else a*90,p[0]/(ps*1.9)),'trbund')
        for i in range(3): a=2*math.pi*i/3+.5;b=boks('arm',.040,.012,.150,(.135*math.cos(a),y1+.002,.135*math.sin(a)),mats()['stål'],.006,4,rot=(0,rad(90)-a,0));b.parent=h
        c=drej('nav',[(.034,y1-.010),(.033,y1-.022),(.026,y1-.026),(0,y1-.026)],mats()['stål']);c.parent=h
    drej('trkant',[(.262,y0+.004),(.258,y0-.006),(.249,y0-.004),(r,y0+.004)],mats()['stål']).parent=h
    for i in range(ribber):
        a=2*math.pi*i/ribber;q=boks('loeft',.052,(y1-y0)*.94,.046,((r-.018)*math.cos(a),(y0+y1)/2,(r-.018)*math.sin(a)),mats()['stål'],.016,6,rot=(0,rad(90)-a,0));q.parent=h
    h.rotation_euler=(0,rot,0);return h
def inde():
    tromle(y0=.02,y1=.52,bund=False);mm=mats();drej('pak',[(.262,.022),(.235,.004),(.205,-.004),(.190,.006),(.184,.022),(.178,.026),(.174,.018),(.172,-.012),(.180,-.050)],mm['gummi'],(0,0,DZ),seg=192);boks('fr',3,.02,3,(0,-.4,-2),sort());
    me=bpy.data.meshes.new('fv');ob('fv',me);rum(-1.42,1.42,yb=1.9);k=drej('forplade',[(.186,-.02),(.9,-.02)],sort(),(0,0,DZ));lysroer('R',(-.35,-1.6,2.36),w=60,rot=1);lysroer('R',(.55,-1.6,2.36),w=60,rot=1);areal('R',(0,-1.2,DZ+.4),(0,.3,DZ),1.2,1.2,26);areal('S',(-.5,-1.0,DZ+.5),(0.02,.3,DZ-.05),.25,.25,30)
    boks('bort',2.8,.03,1.0,(0,-3.4,.5),M('groen',(.20,.27,.24),.5,smudge=.2));boks('doerbag',.9,.05,2.0,(.35,-3.5,1.0),M('doergr',(.45,.47,.44),.4,smudge=.2),.01);cam((0,.515,DZ),(0,-1,DZ),mm=19,f=0);return 'RS'
def snor1():
    rum(-2.5,2.5);seng(y=-1.3);snor(-2.4,2.4,0,1.912,.0);o,p,k1=haeng('barn',-.40,0,1.90);bag_fast(o);q=.80*p['sk'][0];zz=p['sk'][1]*(q-p['hals'][0])/(p['sk'][0]-p['hals'][0]);
    for s in(-1,1): klemme(-.40+s*q,0,1.90+zz+.012,s*4)
    t,pt,k2=haeng('tung',.42,0,1.80);bag_fast(t);boejle(.42,0,1.80,pt,kroget=.130);solind((-.05,0,1.52),(.50,.80,-.42),b=1.5,h=1.05,ruder=(3,2),sp=.04);cam((.065,-3.2,1.62),(.065,0,1.545),mm=100,f=5.6,fokus=(0,-.02,1.6),b=2400,h=1920);bpy.context.scene.camera.data.sensor_fit='VERTICAL';gem_flader('snor1',dict(sc=[px((-.40,0,1.6)),px((.42,0,1.6))]))
    return 'RS',{1:[o],2:[t],3:[q for h,q in k2],4:[q for h,q in k1]}
def hold():
    rum(-2.2,2.2,h=3.0,yf=-5.4);lysroer('R',(0,-1.5,2.9),w=95);U={};Z=(1.98,1.17)
    for r in(0,1): snor(-2,2,0,Z[r]+.012,.0)
    for i in range(6):
        x=(-.50,0,.50)[i%3];z=Z[i//3];o,p,k=haeng(f'h{i}',x,0,z,s=.83);bag_fast(o);U[i+1]=[o];U.setdefault(7,[]).extend(q for h,q in k);q=.80*p['sk'][0];zz=p['sk'][1]*(q-p['hals'][0])/(p['sk'][0]-p['hals'][0])
        for s in(-1,1): klemme(x+s*q*.83,0,z+zz*.83+.012,s*4)
    solind((0,0,1.35),(.50,.80,-.42),b=1.5,h=1.75,ruder=(2,3),sp=.045);cam((0,-4.6,1.42),(0,0,1.30),mm=61,f=5.6,fokus=(0,-.02,1.4));return 'RS',U
def nystil():
    rum(-1.6,1.6,h=2.6);seng(y=-1.3);roer('stang',[(-2,0,1.93),(0,0,1.93),(2,0,1.93)],.013,mats()['krom']);o,p,k=haeng('ny',0,0,1.815);bag_fast(o);boejle(0,0,1.815,p,kroget=.140);solind((.0,0,1.45),(.50,.80,-.40),b=.85,h=1.15,ruder=(2,3),sp=.035);cam((0,-2.9,1.55),(0,0,1.475),mm=74,f=4,fokus=(0,-.02,1.5));return 'RS',{1:[o],2:[q for h,q in k if h],3:[q for h,q in k if not h]}
def lagplade(): maskine();rum()
def telefon():
    lagplade();e=bpy.data.objects.new('tlf',None);bpy.context.collection.objects.link(e);k=rundplade('tkrop',.0745,.1540,.0082,.0125,M('titan',(.32,.33,.35),.28,1,smudge=.1),bev=.0022);g=rundplade('tglas',.0715,.1510,.0006,.0110,M('tlfglas',(.004,.004,.005),.045,coat=1,smudge=.06),loc=(0,-.0043,0),bev=.0002)
    for o in(k,g): o.parent=e
    for x,z in((.0375,.030),(-.0375,.036),(-.0375,.022)): b=boks('kn',.0012,.003,.012,(x,0,z),k.data.materials[0],.0005);b.parent=e
    e.location=(.012,.150,.866+.0042);e.rotation_euler=(rad(-90),0,rad(-9));bpy.context.view_layer.update();w,h=.0692,.1486;f=lambda x,z:tuple(e.matrix_world@V((x,-.0047,z)));flade('skaerm',f(-w/2,h/2),f(w/2,h/2),f(w/2,-h/2),f(-w/2,-h/2))
    seng(R=40);areal('M',(-.5,-.3,1.1),(0,.15,.87),.3,.3,4);areal('D',tuple(e.matrix_world@V((0,-.0052,0))),tuple(e.matrix_world@V((0,-1,0))),.066,.066,.35);solind((.0,.15,.87),(.62,.55,-.55),b=.30,h=.42,ruder=(2,2),sp=.014,vinkel=.5)
    cam((-.03,-.33,1.36),(.0,.192,.905),mm=88,f=5.6,fokus=(.012,.13,.87));return 'RMDS'
def boks_():
    lagplade();k=M('karton',(.80,.80,.78),.42,smudge=.1,orange=.25);w,d,h=.198,.078,.268;c=(.0,.17,.866+h/2);r=rad(-17);b=boks('aeske',w,d,h,c,k,.0018,3,rot=(0,0,r));bpy.context.view_layer.update();f=lambda x,y,z:tuple(b.matrix_world@V((x,y,z)));flade('for',f(-w/2,-d/2,h/2),f(w/2,-d/2,h/2),f(w/2,-d/2,-h/2),f(-w/2,-d/2,-h/2));flade('side',f(w/2,-d/2,h/2),f(w/2,d/2,h/2),f(w/2,d/2,-h/2),f(w/2,-d/2,-h/2));flade('top',f(-w/2,d/2,h/2),f(w/2,d/2,h/2),f(w/2,-d/2,h/2),f(-w/2,-d/2,h/2))
    seng();solind((.05,.2,1.10),(.60,.72,-.42),b=.42,h=.56,ruder=(2,3),sp=.018,vinkel=.5);cam((.16,-1.36,1.20),(.0,.17,1.085),mm=88,f=4,fokus=(0,.12,1.0));return 'RS'
def vater():
    lagplade();g=M('gul',(.80,.55,.02),.30,coat=.3,smudge=.12,orange=.3);z=.866+.0310
    boks('vt',.62,.022,.0085,(0,.05,z+.0265),g,.0012);boks('vb',.62,.022,.0085,(0,.05,z-.0265),g,.0012);boks('vm',.62,.010,.050,(0,.05,z),g,.0008);boks('hus',.072,.018,.036,(.0,.05,z),mats()['sortplast'],.004);boks('lib',.054,.004,.020,(.0,.0405,z),M('libelle',(.62,.66,.20),.08,coat=1),.002)
    flade('lib',(-.027,.0383,z+.010),(.027,.0383,z+.010),(.027,.0383,z-.010),(-.027,.0383,z-.010));flade('vater',(-.31,.0448,z+.0222),(.31,.0448,z+.0222),(.31,.0448,z-.0222),(-.31,.0448,z-.0222))
    seng();skive('M',(0,-.036,DZ),(0,-2,DZ-.15),.15,9);solind((-.03,.05,.97),(.55,.74,-.40),b=.46,h=.46,ruder=(3,2),sp=.018,vinkel=.5);cam((0,-1.62,1.13),(0,.05,.985),mm=92,f=4,fokus=(0,.04,.90));return 'RMS'
def dortlf():
    rum(-1,1,fl=0.02,h=3);st=M('staal2',(.60,.61,.62),.30,1,smudge=.16);rundplade('pl',.128,.248,.006,.008,st,(0,.640,1.40),bev=.0018);mk=mats()
    for x in(-.056,.056):
        for z in(-.116,.116): cyl('skrue',.0032,.002,(x,.6362,1.40+z),mk['krom'],seg=20)
    for j in range(5):
        for i in range(9): cyl('hul',.0021,.0012,((i-4)*.0085,.6368,1.40+.098-j*.0080),sort(),seg=12,bev=.0003)
    for j in range(5):
        z=1.40+.034-j*.0305;boks('nav',.074,.003,.020,(-.014,.6362,z),M('navneskilt',(.72,.72,.68),.25,coat=.5),.0012);cyl('kn',.0085,.006,(.043,.6350,z),mk['krom'],seg=40);flade(f'n{j}',(-.050,.6344,z+.0092),(.022,.6344,z+.0092),(.022,.6344,z-.0092),(-.050,.6344,z-.0092));flade(f'k{j}',(.043-.0085,.632,z+.0085),(.043+.0085,.632,z+.0085),(.043+.0085,.632,z-.0085),(.043-.0085,.632,z-.0085))
    areal('R',(-.4,-.9,2.3),(0,.6,1.4),.10,1.2,18);areal('R',(.8,-.6,1.5),(0,.6,1.4),.5,.5,3);solind((.0,.64,1.42),(.60,.70,-.38),b=.20,h=.30,ruder=(2,2),sp=.012,vinkel=.35);cam((-.09,-.45,1.43),(0,.64,1.398),mm=113,f=5.6,fokus=(0,.63,1.40));return 'RS'
def slapgarn(n,w,h,nx,nz,fn,m,loc=(0,0,0),rot=(0,0,0)):
    Vx=[(w*(i/nx-.5),fn(i/nx,j/nz),h*(j/nz-.5)) for j in range(nz+1) for i in range(nx+1)];F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)];me=bpy.data.meshes.new(n);me.from_pydata(Vx,[],F);u=me.uv_layers.new()
    for lp in me.loops: i=lp.vertex_index;u.data[lp.index].uv=((i%(nx+1))/nx,(i//(nx+1))/nz)
    return ob(n,me,m,loc,rot,0)
def etiket():
    st=M('trikot',(.055,.060,.075),.92,tex='cotton_jersey',ts=.075,farve=False,nor=1.2,sheen=.5,kontrast=.9);sa=M('satin',(.80,.80,.77),.42,tex='rough_linen',ts=.026,farve=False,nor=.22,sheen=.2,kontrast=.25)
    N=lambda x,z:.0032*math.sin(x*5.2+1.3*math.sin(z*4+1))+.0022*math.sin(z*7+2*math.sin(x*3))+.0012*math.sin(x*13+z*9)
    slapgarn('stof',.30,.42,160,220,lambda u,v:N(u*3,v*4),st,(0,.004,0));L=slapgarn('etiket',.0500,.0860,70,120,lambda u,v:-.0022-.0012*math.sin(math.pi*u)-.0045*(1-v)**1.6-.0010*math.sin(v*6+u*2)+.0016*math.exp(-((v-.985)/.02)**2),sa,(0,0,-.006),(0,rad(-2.2),0));k=L.modifiers.new('t','SOLIDIFY');k.thickness=.00025
    boks('soem',.13,.0032,.0052,(0,-.0012,.0375),st,.0015,rot=(0,rad(-2.2),0));tr=M('traad',(.75,.74,.70),.7)
    for i in range(15): x=-.0232+i*.0031;roer('st',[(x,-.0028,.0342),(x+.0010,-.0042,.0350),(x+.0021,-.0030,.0358)],.00022,tr,seg=8)
    areal('R',(-.35,-.55,.62),(0,0,0),.05,.7,2.6);areal('R',(.5,-.6,.1),(0,0,0),.4,.4,.8);sol('S',(.72,.50,-.40),3.6,.8);gobo('S',(0,0,-.004),(.72,.50,-.40),.062,.120,(1,3),.006);cam((.030,-.42,.030),(0,0,.0045),mm=121,f=11,fokus=(0,-.004,-.004));return 'RS',{1:[L]}
def stak():
    lagplade();U={};r=random.Random(4);z=.866
    for i in range(7):
        t=.0345;w=.300+r.uniform(-.008,.008);d=.21;bm=bmesh.new();NX,NA=40,18;Vx=[];F=[]
        # tvaersnit: rund foldekant forrest, let nedbukket midte
        S=[(d,-t/2),(d*.5,-t/2),(t*.5,-t/2)]+[(t*.5-t*.5*math.sin(math.pi*q/NA),-t/2*math.cos(math.pi*q/NA)) for q in range(1,NA)]+[(t*.5,t/2),(d*.5,t/2),(d,t/2)];ph=[r.random()*6.3 for _ in range(6)]
        for k in range(NX+1):
            x=(k/NX-.5);e=min(1,(1-abs(x)*2)/.045)**.5
            for a,b in S: Vx.append((x*w,a+.0025*math.sin(x*7+ph[0])+.0012*math.sin(x*19+ph[1]+b*90),b*(.55+.45*e)+.0010*math.sin(x*9+ph[2])+.0007*math.sin(x*23+a*40+ph[3])))
        m_=len(S)
        for k in range(NX):
            for a in range(m_-1): F.append((k*m_+a,k*m_+a+1,(k+1)*m_+a+1,(k+1)*m_+a))
        F+=[tuple(range(m_))[::-1],tuple(NX*m_+a for a in range(m_))];me=bpy.data.meshes.new('fold');me.from_pydata(Vx,[],F);o=ob('fold%d'%i,me,STOF(),(r.uniform(-.004,.004),.045+r.uniform(-.004,.004),z+t/2),(0,0,rad(r.uniform(-1.6,1.6))),0);U[7-i]=[o];c=o.location;flade(f'f{6-i}',(c.x-.15,c.y-.0005,z+t*.96),(c.x+.15,c.y-.0005,z+t*.96),(c.x+.15,c.y-.0005,z+t*.04),(c.x-.15,c.y-.0005,z+t*.04));z+=t*.985
    seng();solind((.05,.1,1.10),(.55,.74,-.40),b=.60,h=.66,ruder=(2,3),sp=.022,vinkel=.5);cam((0,-1.75,1.10),(0,.05,1.045),mm=97,f=4,fokus=(0,.04,1.0));return 'RS',U
def gulv_():
    g=M('vaadgulv',(.20,.20,.19),.30,tex='concrete_floor_02',ts=1.1,farve=False,nor=.35,kontrast=.6,coat=.55);gulvplan('g',-1.4,1.4,-1.6,1.6,0,g);s=mats()['stål'];y=-.20
    drej('rist',[(.098,.002),(.098,-.003),(.082,-.0045),(.080,.002)],s,(0,y,.003),rot=(rad(-90),0,0));cyl('hulg',.081,.004,(0,y,-.0005),sort(),rot=(rad(90),0,0))
    for i in range(-4,5): x=i*.0178;L=2*math.sqrt(max(0,.0805**2-x*x));boks('riste',.0085,L,.005,(x,y,.0025),s,.001)
    areal('R',(-.7,1.5,1.9),(0,0,0),1.25,.12,26);areal('R',(.9,-.9,1.7),(0,0,0),.5,.5,7);areal('M',(0,1.3,.5),(0,-.2,0),.4,.4,8);solind((.0,0.05,0),(.50,.42,-.75),b=.50,h=.70,ruder=(2,3),sp=.025,vinkel=.6)
    flade('gulv',(-.36,.64,0),(.36,.64,0),(.36,-.64,0),(-.36,-.64,0));c=cam((0,-.001,1.75),(0,0,0),mm=49.2,f=4);c.rotation_euler=(0,0,0);return 'RMS'
def tom(f):
    def g():
        r=f();global LG_
        for o in list(bpy.data.objects):
            if any(o.name.startswith(q) for q in('aeske','fold','h0','h1','h2','h3','h4','h5','klemme','fjeder')) : bpy.data.objects.remove(o,do_unlink=True)
        return r[0] if isinstance(r,tuple) else r
    return g
ALLE=dict(boks0=tom(boks_),stak0=tom(stak),hold0=tom(hold),front=front,port=port,strip=strip,drej=drej_,rum=rum_,inde=inde,snor1=snor1,hold=hold,nystil=nystil,telefon=telefon,boks=boks_,vater=vater,dortlf=dortlf,etiket=etiket,stak=stak,gulv=gulv_)
if __name__=='__main__':
    n=sys.argv[1];spp=int(sys.argv[2]);sk=float(sys.argv[3]);ud=sys.argv[4] if len(sys.argv)>4 else n;reset();r=ALLE[n]();r=r if isinstance(r,tuple) else (r,None)
    s=bpy.context.scene
    if n!='snor1': gem_flader(ud)
    if r[1]: uvpas(ud,r[1],sk,mspp=16 if spp>8 else 2)
    render(ud,list(r[0]),spp=spp,skala=sk)
