import bmesh
top=co[:,2].max();q=co[(co[:,2]>top*.66)&(co[:,2]<top*.90)];cx=0.;rx=np.abs(q[:,0]).max();sk=co[np.abs(co[:,0])>rx*.93];sk=sk[sk[:,2]>top*.6];hy,hz=sk[:,1].mean(),sk[:,2].mean();print('hoved rx %.3f  y %.3f z %.3f top %.3f'%(rx,hy,hz,top))
def bane(pk,a,b,n0,navn,m,luk=False,N=14):
    """fejer et ovalt tvaersnit (a langs normalen, b paa tvaers) langs punkterne pk; n0(i)=normal"""
    me=bmesh.new();R=[];P=[Vector(p) for p in pk]
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();n=Vector(n0(i));n=(n-t*n.dot(t)).normalized();s=t.cross(n);ka=a(i) if callable(a) else a;kb=b(i) if callable(b) else b
        R.append([me.verts.new(p+n*(ka*math.copysign(abs(math.cos(2*math.pi*j/N))**.6,math.cos(2*math.pi*j/N)))+s*(kb*math.copysign(abs(math.sin(2*math.pi*j/N))**.6,math.sin(2*math.pi*j/N)))) for j in range(N)])
    for i in range(len(R)-1):
        for j in range(N): me.faces.new((R[i][j],R[i][(j+1)%N],R[i+1][(j+1)%N],R[i+1][j]))
    me.faces.new(R[0][::-1]);me.faces.new(R[-1])
    d_=bpy.data.meshes.new(navn);me.to_mesh(d_);me.free();o=bpy.data.objects.new(navn,d_);S.collection.objects.link(o)
    for f in d_.polygons: f.use_smooth=True
    return til(o,m)
SORT=plast('sort',(.018,.017,.016),.32);STOF=plast('stof',(.03,.027,.025),.85);RING=emis('ring',(1.,.80,.42),9.);PRIK=emis('prik',(1.,.42,.10),14.)
r=rx+.045;zc=hz+.012;top_r=top-zc+.030
B=[(-r*math.cos(v),hy,zc+top_r*math.sin(v)) for v in np.linspace(math.radians(4),math.radians(176),41)]
ud_=lambda i:(B[i][0],0,(B[i][2]-zc))
bane(B,.017,.050,ud_,'boejle',SORT)
bane([(x*.965,y,zc+(z-zc)*.955) for x,y,z in B[8:33]],lambda i:.022*min(1,min(i,24-i)/4+.25),.043,lambda i:ud_(i+8),'pude',STOF)
for s in(-1,1):
    for navn,rr,dx,x0,m in(('skaal',.132,.044,rx+.050,SORT),('polster',.122,.030,rx+.012,STOF)):
        bpy.ops.mesh.primitive_cylinder_add(radius=rr,depth=dx*2,vertices=64,location=(s*x0,hy,zc-.012),rotation=(0,math.pi/2,0));o=bpy.context.active_object;w=o.modifiers.new('b','BEVEL');w.width=.022;w.segments=5
        for f in o.data.polygons: f.use_smooth=True
        til(o,m)
    bpy.ops.mesh.primitive_torus_add(major_radius=.088,minor_radius=.0105,major_segments=72,minor_segments=12,location=(s*(rx+.0965),hy,zc-.012),rotation=(0,math.pi/2,0));til(bpy.context.active_object,RING)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.020,location=(s*(rx+.094),hy,zc-.012));o=bpy.context.active_object;o.scale=(.35,1,1);til(o,RING)
# mikrofonarm fra andens venstre kop (x>0) frem foran naebbet
fy=co[co[:,2]>top*.6][:,1].min();P0=Vector((rx+.070,hy-.06,zc-.085));P1=Vector((rx+.085,(hy+fy)/2-.04,zc-.235));P2=Vector((rx*.60,fy-.03,zc-.215));P3=Vector((.085,fy-.085,zc-.175))
bz=[((1-t)**3)*P0+3*((1-t)**2)*t*P1+3*(1-t)*t*t*P2+t**3*P3 for t in np.linspace(0,1,26)]
bane(bz,.0105,.0105,lambda i:(0,0,1),'arm',SORT)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.040,location=bz[-1]);o=bpy.context.active_object;o.scale=(1.25,1,1);til(o,STOF)
for f in o.data.polygons: f.use_smooth=True
bpy.ops.mesh.primitive_uv_sphere_add(radius=.011,location=bz[-7]+Vector((.006,-.010,.004)));til(bpy.context.active_object,PRIK)
RINGE=[m.node_tree.nodes['Emission'] if 'Emission' in m.node_tree.nodes else [n for n in m.node_tree.nodes if n.type=='EMISSION'][0] for m in(RING,PRIK)];RSTY=[e.inputs[1].default_value for e in RINGE]
