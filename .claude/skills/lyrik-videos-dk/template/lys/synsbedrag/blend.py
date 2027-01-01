"""Blender: python blend.py klods|domino|maske UDMAPPE skala proever n1 n2 ... (billednumre i filmen)"""
import bpy,sys,math,os,numpy as np
from mathutils import Vector,Matrix,Quaternion
R=os.environ['ROD'];job,ud,sk,pr=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);NR=[int(x) for x in sys.argv[5:]];S0=14.73
bpy.ops.wm.read_factory_settings(use_empty=True);C=bpy.context;sc=C.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=pr;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.03;sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TR','2'));sc.render.use_persistent_data=True
sc.render.resolution_x=int(1080*sk);sc.render.resolution_y=int(1920*sk);sc.view_settings.view_transform='Raw' if job=='x' else 'Standard';sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2;sc.cycles.transmission_bounces=0;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False;sc.render.image_settings.file_format='PNG'
W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(.5,.6,.75,1);bg.inputs[1].default_value=.03
bl=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
def lys(p,mod,st,farve,str_):
    l=bpy.data.lights.new('l','AREA');l.energy=st;l.color=farve;l.size=str_;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(mod)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
def mat(navn,farve=None,ru=.5,tex=None,sk_=1.,metal=0.,sub=0.):
    m=bpy.data.materials.new(navn);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=ru;b.inputs['Metallic'].default_value=metal
    if farve:b.inputs['Base Color'].default_value=(*farve,1)
    if tex:
        tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sk_,)*3;n.links.new(tc.outputs['Object'],mp.inputs[0])
        for s,ind in (('diff','Base Color'),('rough','Roughness')):
            t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{R}/hent/t/{tex}_{s}.jpg');t.projection='BOX';t.projection_blend=.1;n.links.new(mp.outputs[0],t.inputs[0])
            if s=='rough':t.image.colorspace_settings.name='Non-Color'
            n.links.new(t.outputs[0],b.inputs[ind])
    return m
def kam(p,mod,mm):
    c=bpy.data.cameras.new('c');c.lens=mm;c.sensor_fit='VERTICAL';c.sensor_height=36;o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);sc.camera=o;ret(o,p,mod);return o
def ret(o,p,mod):o.location=p;o.rotation_euler=(Vector(mod)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def flade(st,p,rot,m):
    bpy.ops.mesh.primitive_plane_add(size=st,location=p,rotation=rot);o=C.object;o.data.materials.append(m);return o
def skriv(n):
    if os.environ.get('SPRING') and os.path.exists(f'{ud}/{n:04d}.png'):return      # en anden proces har lavet det
    sc.render.filepath=f'{ud}/{n:04d}.png';bpy.ops.render.render(write_still=True)
os.makedirs(ud,exist_ok=True)
if job=='klods':
    g=lambda r:np.array([[c=='#' for c in q] for q in r]);w=g(['#.#.#']*4+['#####']);h=g(['#...#','#...#','#####','#...#','#...#']);y=g(['#...#','#...#','#####','..#..','..#..']);A,B,D=w,np.rot90(h,1),np.rot90(y,1);V=A[:,:,None]&B[:,None,:]&D[None,:,:]
    import bmesh
    bm=bmesh.new()
    for i,j,k in zip(*np.where(V)):
        q=bmesh.ops.create_cube(bm,size=1.0)['verts'];bmesh.ops.translate(bm,verts=q,vec=(j-2,k-2,2-i))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4)
    # indvendige flader vaek
    F={}
    for f in bm.faces:F.setdefault(tuple(round(x,2) for x in f.calc_center_median()),[]).append(f)
    bmesh.ops.delete(bm,geom=[f for v in F.values() if len(v)>1 for f in v],context='FACES_ONLY');bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bmesh.ops.dissolve_limit(bm,angle_limit=.01,verts=bm.verts,edges=bm.edges)
    me=bpy.data.meshes.new('k');bm.to_mesh(me);o=bpy.data.objects.new('k',me);sc.collection.objects.link(o);b=o.modifiers.new('b','BEVEL');b.width=.07;b.segments=3;b.limit_method='ANGLE';me.materials.append(mat('tr',tex='oak_veneer_01',sk_=.16))
    for p in me.polygons:p.use_smooth=False
    flade(80,(0,9,0),(math.pi/2,0,0),mat('v',(.075,.085,.105),.85));c=kam((0,-46,0),(0,0,1.9),110);lys((-9,-22,13),(0,0,0),7600,(.86,.94,1),5);lys((12,-3,-6),(0,0,0),2600,(1,.52,.18),3.5)
    def rr(hoejre,op,bag):
        M=Matrix((hoejre,op,bag)).transposed();N=Matrix(((1,0,0),(0,0,1),(0,-1,0))).transposed();return (N@M.transposed()).to_quaternion()      # hoejre->X, op->Z, bag->-Y
    Q=[rr((1,0,0),(0,0,1),(0,-1,0)),rr((0,0,1),(0,-1,0),(1,0,0)),rr((-1,0,0),(0,-1,0),(0,0,1))];Q.insert(0,Quaternion((.35,-.5,.8),1.6)@Q[0]);T=[(49.90,50.27),(50.33,50.53),(50.62,50.83)]
    for a in range(1,4):
        if Q[a].dot(Q[a-1])<0:Q[a]=-Q[a]
    for n in NR:
        s=S0+n/30;q=Q[0]
        for i,(a,b_) in enumerate(T):q=q.slerp(Q[i+1],bl(a,b_,s))
        u=max(0,s-50.95);q=Quaternion((.15,-.35,.9),.055*math.sin(u*2.6)+.5*bl(51.26,51.46,s)**2)@q;o.rotation_mode='QUATERNION';o.rotation_quaternion=q;puf=1+.05*math.exp(-9*min(abs(s-t) if s>=t else 9 for t in (50.29,50.55,50.85)));o.scale=(puf,)*3;skriv(n)
if job=='domino':
    N=46;U=[];P=[]
    for i in range(N):
        d=i*1.02;P.append((.047*d*math.sin(d*.19),d))
    def brik(farve,prik):
        import bmesh
        bpy.ops.mesh.primitive_cube_add(size=1);o=C.object;o.scale=(1.,.24,2.);bpy.ops.object.transform_apply(scale=True);b=o.modifiers.new('b','BEVEL');b.width=.055;b.segments=3;o.data.materials.append(farve);o.data.transform(Matrix.Translation((0,0,1.)));D=[o]
        for z0,pr_ in ((1.5,((-.25,-.27),(.25,.27),(0,0),(-.25,.27),(.25,-.27))),(.5,((-.25,-.27),(0,0),(.25,.27)))):
            for x,z in pr_:
                bpy.ops.mesh.primitive_uv_sphere_add(radius=.095,segments=20,ring_count=10,location=(x,-.118,z0+z));q=C.object;q.scale=(1,.22,1);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);q.data.materials.append(prik);D.append(q)
        bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-.118,1.));q=C.object;q.scale=(.8,.02,.03);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);q.data.materials.append(prik);D.append(q)
        for x in D:x.select_set(True)
        C.view_layer.objects.active=o
        bpy.ops.object.modifier_apply(modifier='b');bpy.ops.object.join();o.select_set(False);return o
    s1=brik(mat('s',(.012,.013,.016),.22),mat('p',(.75,.78,.8),.4));v1=brik(mat('v',(.85,.40,.10),.28),mat('p2',(.05,.02,.0),.4))
    for i in range(N):
        o=(v1 if i==0 else s1).copy();sc.collection.objects.link(o);o.rotation_mode='XYZ';U.append(o);x,d=P[i];a=P[max(0,i-1)];b_=P[min(N-1,i+1)];o.location=(x,d,0);o['v']=-math.atan2(b_[0]-a[0],b_[1]-a[1])
    for o in (s1,v1):o.hide_render=True
    flade(300,(0,0,0),(0,0,0),mat('g',(.20,.22,.25),.32));c=kam((0,-9,1),(0,0,1),50);lys((-9,-4,12),(0,5,0),2600,(.86,.94,1),4);lys((10,26,10),(0,14,0),1700,(.8,.9,1),6);bg.inputs[1].default_value=.02
    for n in NR:
        s=S0+n/30;k=bl(51.82,52.72,s);k2=bl(52.9,53.75,s);mix=lambda a,b,q:a+(b-a)*q;ret(c,(mix(0,-5.4,k)+1.2*k2,mix(-9.6,-6.6,k)+2.2*k2,mix(1.02,7.2,k)+.9*k2),(mix(0,.55,k),mix(0,7.5,k)+2.5*k2,mix(1.72,2.1,k)+.3*k2));c.data.lens=mix(56,35,k)
        for i,o in enumerate(U):
            u=max(0,s-(52.60+i*.0262));a=min(1.,(u/.20)**2);hv=math.radians(66 if i<N-1 else 88)*a*(1+0*u);o.rotation_euler=(-hv,0,o['v']);
        skriv(n)
if job=='maske':
    import pickle
    from mathutils.bvhtree import BVHTree
    from scipy.ndimage import gaussian_filter
    D=pickle.load(open(R+'/p/buste.pkl','rb'));v=D['v'];g=math.radians(float(os.environ.get('GIR','14')));v=v@np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]]);B=BVHTree.FromPolygons(v.tolist(),D['f'])
    nx,nz=420,560;xs=np.linspace(-.115,.115,nx)+float(os.environ.get('DX','0'));zs=np.linspace(.245,.5516,nz);Yd=np.full((nz,nx),9.)
    for j,z in enumerate(zs):
        for i,x in enumerate(xs):
            h=B.ray_cast(Vector((x,-1,z)),Vector((0,1,0)))[0]
            if h is not None:Yd[j,i]=h.y
    y0=float(os.environ.get('Y0','-.035'));d=np.clip(y0-Yd,0,None)
    XX,ZZ=np.meshgrid((xs-xs.mean())/.078,(zs-.392)/.112);el=XX**2+ZZ**2;m=1/(1+np.exp((el-1.)/.05));d=gaussian_filter(d*m,1.1)
    k=10.;V=[((x-xs.mean())*k,d[j,i]*k,(z-.392)*k) for j,z in enumerate(zs) for i,x in enumerate(xs)];F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)]
    me=bpy.data.meshes.new('m');me.from_pydata(V,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));o=bpy.data.objects.new('m',me);sc.collection.objects.link(o);gi=mat('gips',(.78,.80,.83),.62);me.materials.append(gi)
    # pladens kanter: en rigtig gipsplade, saa man kan se, at ansigtet er trykket INDAD
    wx,wz=1.15,(zs[-1]-.392)*k;zb=(zs[0]-.392)*k;th=1.35
    for p,sz in (((wx+.03,th/2,(wz+zb)/2),(.06,th,wz-zb+.12)),((-wx-.03,th/2,(wz+zb)/2),(.06,th,wz-zb+.12)),((0,th/2,wz+.03),(2*wx,th,.06)),((0,th/2,zb-.03),(2*wx,th,.06)),((0,th,(wz+zb)/2),(2*wx,.05,wz-zb))):
        bpy.ops.mesh.primitive_cube_add(size=1,location=p);q=C.object;q.scale=sz;q.data.materials.append(gi)
    flade(60,(0,0,zb-.065),(0,0,0),mat('g',(.05,.055,.065),.5));flade(300,(0,0,zb-.07),(0,0,0),mat('g2',(.05,.055,.065),.5))
    lys((2.2,-5.5,-.9),(0,0,0),230,(.86,.94,1),1.0);varm=lys((-2.6,-1.6,1.2),(0,.6,0),0,(1,.50,.16),.5);c=kam((0,-9,0),(0,0,.1),62)
    for n in NR:
        s=S0+n/30;a=math.radians(30)*math.sin((s-63.66)*2.05)*(1-bl(64.85,65.2,s));a=a+math.radians(58)*bl(64.95,65.75,s);r=10.4-1.0*bl(64.9,65.7,s);varm.data.energy=120*bl(64.95,65.35,s);zc=.35+1.5*bl(64.95,65.75,s);ret(c,(r*math.sin(a),-r*math.cos(a),zc),(0,.35*bl(64.95,65.7,s),.42));skriv(n)
