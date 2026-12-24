import sys,os;os.environ.setdefault('ARBEJDE',os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,os.environ['ARBEJDE']+'/bl')
from lib import *
import random
TX=S+'w/tex/'
bpy.ops.wm.read_homefile(use_empty=True);sc=bpy.context.scene;COL=sc.collection
# ---------- materialer ----------
_img={}
def img(p,data=False):
    if p not in _img:
        _img[p]=bpy.data.images.load(p)
        if data: _img[p].colorspace_settings.name='Non-Color'
    return _img[p]
def nmat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def node(N,t,**k):
    x=N.nodes.new(t)
    for a,b in k.items(): setattr(x,a,b)
    return x
def math_(N,op,a,b=None,clamp=False):
    x=node(N,'ShaderNodeMath',operation=op,use_clamp=clamp)
    for i,v in enumerate((a,b)):
        if v is None: continue
        if isinstance(v,(int,float)): x.inputs[i].default_value=v
        else: N.links.new(v,x.inputs[i])
    return x.outputs[0]
def pbr(name,t,scale=1,dark=1.,rough=None,nstr=.8,wet=0):
    m,N,b=nmat(name);uv=node(N,'ShaderNodeUVMap').outputs[0];mp=node(N,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/scale,1/scale,1);N.links.new(uv,mp.inputs[0])
    d=node(N,'ShaderNodeTexImage',image=img(S+f'ph/t/{t}_diff.jpg'));N.links.new(mp.outputs[0],d.inputs[0])
    mx=node(N,'ShaderNodeVectorMath',operation='SCALE');N.links.new(d.outputs[0],mx.inputs[0]);mx.inputs['Scale'].default_value=dark;N.links.new(mx.outputs[0],b.inputs['Base Color'])
    n=node(N,'ShaderNodeTexImage',image=img(S+f'ph/t/{t}_nor.jpg',True));N.links.new(mp.outputs[0],n.inputs[0]);q=node(N,'ShaderNodeNormalMap');q.inputs['Strength'].default_value=nstr;N.links.new(n.outputs[0],q.inputs['Color']);N.links.new(q.outputs[0],b.inputs['Normal'])
    if rough is None:
        r=node(N,'ShaderNodeTexImage',image=img(S+f'ph/t/{t}_rough.jpg',True));N.links.new(mp.outputs[0],r.inputs[0]);N.links.new(math_(N,'MULTIPLY',r.outputs[0],1-wet),b.inputs['Roughness'])
    else: b.inputs['Roughness'].default_value=rough
    return m,N,b,mp,q
def flat(name,c,rough=.7,metal=0,emit=0):
    m,N,b=nmat(name);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=emit
    return m
def emis(name,image=None,col=(1,1,1),alpha=False,keyprop=True):
    """emission styret af objektets egen egenskab 'I' (og 'A' = alfa)"""
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree;N.nodes.clear();out=node(N,'ShaderNodeOutputMaterial');e=node(N,'ShaderNodeEmission');e.inputs[0].default_value=(*col,1)
    a=node(N,'ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='I');st=a.outputs['Fac']
    tr=node(N,'ShaderNodeBsdfTransparent');mix=node(N,'ShaderNodeMixShader')
    if image:
        t=node(N,'ShaderNodeTexImage',image=image)
        if alpha=='luma': N.links.new(t.outputs[0],mix.inputs[0])
        else: N.links.new(t.outputs[0],e.inputs[0]);N.links.new(t.outputs[1],mix.inputs[0]) if alpha else None
        m['tex']=t.name
    N.links.new(st,e.inputs[1])
    if alpha: N.links.new(tr.outputs[0],mix.inputs[1]);N.links.new(e.outputs[0],mix.inputs[2]);N.links.new(mix.outputs[0],out.inputs[0])
    else: N.links.new(e.outputs[0],out.inputs[0])
    try: m.cycles.emission_sampling='NONE'
    except Exception: pass
    return m
MA={}
MA['brick1']=pbr('brick1','red_brick_03',1.5,.75)[0];MA['brick2']=pbr('brick2','brick_wall_001',2.2,.85)[0]
MA['puds1']=pbr('puds1','painted_plaster_wall',2.4,.55)[0];MA['puds2']=pbr('puds2','beige_wall_001',2.0,.42)[0]
MA['sten']=pbr('sten','painted_plaster_wall',1.6,.40)[0];MA['tag']=pbr('tag','roof_tiles_14',2.0,.5)[0]
MA['fortov']=pbr('fortov','pavement_04',1.6,.55,wet=.45)[0]
MA['ramme']=flat('ramme',(.55,.53,.50),.5);MA['traemoerk']=flat('traemoerk',(.05,.04,.045),.4)
MA['metal']=flat('metal',(.03,.03,.035),.35,.8)
def glas(lit):
    m,N,b=nmat('glas');b.inputs['Base Color'].default_value=(.012,.012,.016,1);b.inputs['Roughness'].default_value=.06
    at=node(N,'ShaderNodeAttribute',attribute_name='lit');uv=node(N,'ShaderNodeUVMap');sx=node(N,'ShaderNodeSeparateXYZ');N.links.new(uv.outputs[0],sx.inputs[0])
    # gardin: lodrette folder + mørk top
    f=math_(N,'SINE',math_(N,'MULTIPLY',sx.outputs[0],38.));f=math_(N,'ADD',math_(N,'MULTIPLY',f,.16),.8)
    g=math_(N,'ADD',math_(N,'MULTIPLY',sx.outputs[1],-.45),1.05)
    ob=node(N,'ShaderNodeAttribute',attribute_type='VIEW_LAYER',attribute_name='vinduer')
    st=math_(N,'MULTIPLY',math_(N,'MULTIPLY',f,g),math_(N,'MULTIPLY',at.outputs['Fac'],ob.outputs['Fac']))
    b.inputs['Emission Color'].default_value=(1,.72,.42,1);N.links.new(math_(N,'MULTIPLY',st,2.6),b.inputs['Emission Strength'])
    try:m.cycles.emission_sampling='NONE'
    except Exception: pass
    return m
MA['glas']=glas(1)
# våd asfalt med vandpytter (egen maske)
def asfalt():
    m,N,b,mp,q=pbr('asfalt','asphalt_02',3.0,.30,nstr=1.0)
    geo=node(N,'ShaderNodeNewGeometry');no=node(N,'ShaderNodeTexNoise');no.inputs['Scale'].default_value=.34;no.inputs['Detail'].default_value=3;N.links.new(geo.outputs['Position'],no.inputs[0])
    sx=node(N,'ShaderNodeSeparateXYZ');N.links.new(geo.outputs['Position'],sx.inputs[0])
    k=node(N,'ShaderNodeMapRange');k.inputs[1].default_value=.50;k.inputs[2].default_value=.585;N.links.new(no.outputs[0],k.inputs[0]);p=k.outputs[0]
    # to faste pytter: foran helten (0,28) og ved kanten (0,17.5)
    for cx,cy,rx,ry in ((0,28.0,1.9,2.2),(-.2,17.6,1.6,1.5)):
        a=math_(N,'DIVIDE',math_(N,'SUBTRACT',sx.outputs[0],cx),rx);c=math_(N,'DIVIDE',math_(N,'SUBTRACT',sx.outputs[1],cy),ry)
        r=math_(N,'ADD',math_(N,'MULTIPLY',a,a),math_(N,'MULTIPLY',c,c));r=math_(N,'ADD',r,math_(N,'MULTIPLY',math_(N,'SUBTRACT',no.outputs[0],.5),1.6))
        z=node(N,'ShaderNodeMapRange');z.inputs[1].default_value=1.0;z.inputs[2].default_value=.72;N.links.new(r,z.inputs[0]);p=math_(N,'MAXIMUM',p,z.outputs[0])
    for l in list(b.inputs['Roughness'].links): N.links.remove(l)
    ro=node(N,'ShaderNodeMapRange');ro.inputs[3].default_value=.34;ro.inputs[4].default_value=.015;N.links.new(p,ro.inputs[0]);N.links.new(ro.outputs[0],b.inputs['Roughness'])
    ns=node(N,'ShaderNodeMapRange');ns.inputs[3].default_value=.9;ns.inputs[4].default_value=.0;N.links.new(p,ns.inputs[0]);N.links.new(ns.outputs[0],q.inputs['Strength'])
    # krusning i vandet, styret af view-layer-egenskab 'ring'
    wv=node(N,'ShaderNodeTexWave',wave_type='RINGS',rings_direction='SPHERICAL');mpp=node(N,'ShaderNodeMapping');mpp.inputs['Location'].default_value=(0,-27.9,0);N.links.new(geo.outputs['Position'],mpp.inputs[0]);N.links.new(mpp.outputs[0],wv.inputs[0]);wv.inputs['Scale'].default_value=2.2;m['wave']=wv.name
    bu=node(N,'ShaderNodeBump');at=node(N,'ShaderNodeAttribute',attribute_type='VIEW_LAYER',attribute_name='ring');N.links.new(at.outputs['Fac'],bu.inputs['Strength']);bu.inputs['Distance'].default_value=.02;N.links.new(wv.outputs[1],bu.inputs['Height']);N.links.new(q.outputs[0],bu.inputs['Normal']);N.links.new(bu.outputs[0],b.inputs['Normal'])
    io=node(N,'ShaderNodeMapRange');io.inputs[3].default_value=1.5;io.inputs[4].default_value=3.6;N.links.new(p,io.inputs[0]);N.links.new(io.outputs[0],b.inputs['IOR'])
    l0=b.inputs['Base Color'].links[0].from_socket;dk=node(N,'ShaderNodeVectorMath',operation='SCALE');N.links.new(l0,dk.inputs[0]);ds=node(N,'ShaderNodeMapRange');ds.inputs[3].default_value=1.;ds.inputs[4].default_value=.12;N.links.new(p,ds.inputs[0]);N.links.new(ds.outputs[0],dk.inputs['Scale']);N.links.new(dk.outputs[0],b.inputs['Base Color'])
    return m
MA['asfalt']=asfalt()
# ---------- mesh-samler ----------
class MB:
    def __init__(s): s.v=[];s.f=[];s.uv=[];s.mi=[];s.lit=[];s.mats=[]
    def m(s,n):
        if n not in s.mats: s.mats.append(n)
        return s.mats.index(n)
    def quad(s,a,b,c,d,mat,uv=None,lit=0):
        i=len(s.v);s.v+=[a,b,c,d];s.f.append((i,i+1,i+2,i+3));s.uv+=uv or [(0,0),(1,0),(1,1),(0,1)];s.mi.append(s.m(mat));s.lit.append(lit)
    def rect(s,u0,v0,u1,v1,d,mat,lit=0,world=True):  # flade i facadeplan
        s.quad((u0,d,v0),(u1,d,v0),(u1,d,v1),(u0,d,v1),mat,[(u0,v0),(u1,v0),(u1,v1),(u0,v1)] if world else None,lit)
    def box(s,u0,v0,u1,v1,d0,d1,mat):  # d1 = ud mod gaden
        P=lambda u,d,v:(u,d,v)
        s.quad(P(u0,d1,v0),P(u1,d1,v0),P(u1,d1,v1),P(u0,d1,v1),mat,[(u0,v0),(u1,v0),(u1,v1),(u0,v1)])
        s.quad(P(u0,d0,v1),P(u1,d0,v1),P(u1,d1,v1),P(u0,d1,v1),mat,[(u0,d0),(u1,d0),(u1,d1),(u0,d1)])
        s.quad(P(u0,d0,v0),P(u1,d0,v0),P(u1,d1,v0),P(u0,d1,v0),mat,[(u0,d0),(u1,d0),(u1,d1),(u0,d1)])
        for u in (u0,u1): s.quad(P(u,d0,v0),P(u,d1,v0),P(u,d1,v1),P(u,d0,v1),mat,[(d0,v0),(d1,v0),(d1,v1),(d0,v1)])
    def mesh(s,name):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);l=me.uv_layers.new(name='UVMap');l.data.foreach_set('uv',np.array(s.uv,np.float32).ravel())
        for n in s.mats: me.materials.append(MA[n])
        me.polygons.foreach_set('material_index',s.mi);a=me.attributes.new('lit','FLOAT','FACE');a.data.foreach_set('value',s.lit);me.update();return me
def obj(me,name=None,loc=(0,0,0),rot=(0,0,0),sc_=(1,1,1)):
    o=bpy.data.objects.new(name or me.name,me);COL.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=sc_;return o
FL=3.25;G=4.3;NF=4
def building(seed,W,wall,base,shop=None):
    r=random.Random(seed);b=MB();n=max(4,round(W/2.15));st=W/n;ww=1.16;wh=1.82;wins=[]
    H=G+NF*FL
    # stue: pudset sokkel med butiksvinduer/dør
    x=.0;b.box(0,0,W,.5,-.05,.07,'sten');door=r.randrange(1,n-1)
    cols=[]
    for i in range(n):
        c=(i+.5)*st
        if i==door: cols.append((c-.62,.0,c+.62,2.95,'dor'))
        else: cols.append((c-.86,.72,c+.86,3.0,'but'))
    px=0
    for (a,z0,c_,z1,k) in cols:
        b.rect(px,0,a,G,0,base);b.rect(a,z1,c_,G,0,base)
        if z0>0: b.rect(a,0,c_,z0,0,base)
        for u in (a,c_): b.quad((u,0,z0),(u,-.28,z0),(u,-.28,z1),(u,0,z1),base,[(0,z0),(.28,z0),(.28,z1),(0,z1)])
        b.quad((a,0,z1),(c_,0,z1),(c_,-.28,z1),(a,-.28,z1),base)
        if k=='but':
            L=r.random()<.35;b.rect(a,z0,c_,z1,-.26,'glas',r.uniform(.5,1.) if L else 0,False);b.box(a,z0-.09,c_,z0,-.1,.10,'sten')
            b.box(a,z1-.55,c_,z1-.49,-.26,-.18,'traemoerk');b.box((a+c_)/2-.03,z0,(a+c_)/2+.03,z1,-.26,-.18,'traemoerk')
        else:
            b.box(a,0,c_,2.3,-.27,-.2,'traemoerk');b.box(a+.14,.25,c_-.14,1.0,-.2,-.17,'metal');b.box(a+.14,1.15,(a+c_)/2-.04,2.15,-.2,-.17,'metal');b.box((a+c_)/2+.04,1.15,c_-.14,2.15,-.2,-.17,'metal');b.rect(a,2.36,c_,z1,-.24,'glas',.8,False)
        px=c_
    b.rect(px,0,W,G,0,base);b.box(0,G-.16,W,G+.10,-.02,.16,'sten')
    for f in range(NF):
        z=G+f*FL;px=0
        for i in range(n):
            c=(i+.5)*st;a,c_=c-ww/2,c+ww/2;z0=z+.86;z1=z0+wh
            b.rect(px,z,a,z+FL,0,wall);b.rect(a,z,c_,z0,0,wall);b.rect(a,z1,c_,z+FL,0,wall)
            for u in (a,c_): b.quad((u,0,z0),(u,-.17,z0),(u,-.17,z1),(u,0,z1),'sten')
            b.quad((a,0,z1),(c_,0,z1),(c_,-.17,z1),(a,-.17,z1),'sten')
            lit=r.uniform(.35,1.) if r.random()<.30 else 0
            b.rect(a,z0,c_,z1,-.16,'glas',lit,False);wins.append((c,(z0+z1)/2,f))
            e=.065;D0,D1=-.16,-.09
            for q in ((a,z0,a+e,z1),(c_-e,z0,c_,z1),(a,z0,c_,z0+e),(a,z1-e,c_,z1),(c-.04,z0,c+.04,z1),(a,z0+wh*.64,c_,z0+wh*.64+.07)): b.box(*q,D0,D1,'ramme')
            b.box(a-.1,z0-.13,c_+.1,z0,-.05,.11,'sten')
            if f in (0,1): b.box(a-.14,z1+.06,c_+.14,z1+.22,-.02,.13,'sten')
            else: b.box(a-.02,z1,c_+.02,z1+.14,-.02,.03,'sten')
            px=c_
        b.rect(px,z,W,z+FL,0,wall)
        if f==0: b.box(0,z+FL-.12,W,z+FL,-.02,.07,'sten')
    b.box(0,H-.05,W,H+.18,-.02,.22,'sten');b.box(0,H+.18,W,H+.42,-.02,.42,'sten')
    for i in range(int(W/.42)): b.box(i*.42+.1,H+.0,i*.42+.26,H+.18,0,.34,'sten')
    # tag + kviste
    b.quad((0,.3,H+.42),(W,.3,H+.42),(W,-3.6,H+4.2),(0,-3.6,H+4.2),'tag',[(0,0),(W,0),(W,5.4),(0,5.4)])
    for u in (0,W): b.quad((u,.3,H+.42),(u,-3.6,H+4.2),(u,-7,H+.4),(u,-3,H+.42),wall)
    for i in range(1,n,2):
        c=(i+.5)*st;b.box(c-.7,H+.7,c+.7,H+2.35,-2.2,-.35,'ramme');b.rect(c-.5,H+.9,c+.5,H+2.15,-.34,'glas',r.uniform(.4,1) if r.random()<.4 else 0,False);b.box(c-.8,H+2.35,c+.8,H+2.5,-2.4,-.2,'metal')
    c=r.uniform(2,W-2);b.box(c-.5,H+3,c+.5,H+5.6,-3.6,-2.9,'brick1');b.box(c-.58,H+5.5,c+.58,H+5.7,-3.7,-2.8,'sten')
    # nedløbsrør
    b.box(W-.16,.3,W-.04,H,.0,.12,'metal')
    return b.mesh(f'hus{seed}'),wins,H
TYPES=[building(1,13.0,'brick1','sten'),building(2,13.0,'puds1','sten'),building(3,13.0,'brick2','puds2'),building(4,13.0,'puds2','sten'),building(5,13.0,'brick1','puds2')]
X=7.0;WINS=[]
Y0=-19.5;order=[[0,3,1,2,4,1,0,3,2,4],[2,1,4,0,3,2,1,4,0,3]]
for si,s in enumerate((-1,1)):
    for i in range(-4,13):
        k=order[si][i%10];me,wn,H=TYPES[k];y=Y0+i*13.0
        # lokalt (u,d,v) -> verden: venstre side (x=-7): u=+y, d=+x ; højre: u=-y, d=-x
        o=obj(me,f'hus_{s}_{i}',(s*X,y if s<0 else y+13.0,0),(0,0,math.pi/2 if s<0 else -math.pi/2))
        if s<0: o.scale=(1,-1,1)
        else: o.scale=(1,-1,1)
        # rotation 90: (u,d)->(-d,u) ; spejl d => d peger mod gaden
        for (u,z,f) in wn: WINS.append((s,(y+u) if s<0 else (y+13.0-u),z,f))
obj(TYPES[2][0],'ende',(6.5,152,0),(0,0,math.pi))
# jord
g=MB();
for i in range(-6,18): g.quad((-4.6,-20+i*10,0),(4.6,-20+i*10,0),(4.6,-10+i*10,0),(-4.6,-10+i*10,0),'asfalt',[(-4.6,-20+i*10),(4.6,-20+i*10),(4.6,-10+i*10),(-4.6,-10+i*10)])
for s in (-1,1):
    a,b_=sorted((s*4.75,s*7.3));g.quad((a,-80,.13),(b_,-80,.13),(b_,160,.13),(a,160,.13),'fortov',[(a,-80),(b_,-80),(b_,120),(a,120)])
    a,b_=sorted((s*4.6,s*4.76));g.quad((a,-80,.14),(b_,-80,.14),(b_,160,.14),(a,160,.14),'sten',[(0,0),(.16,0),(.16,140),(0,140)]);g.quad((s*4.6,-80,0),(s*4.6,160,0),(s*4.6,160,.14),(s*4.6,-80,.14),'sten',[(0,0),(140,0),(140,.14),(0,.14)])
obj(g.mesh('jord'))
# ---------- props ----------
def gl(name):
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=S+f'ph/m/{name}/{name}.gltf');n=[o for o in bpy.data.objects if o not in b and o.type=='MESH']
    e=bpy.data.objects.new(name,None);COL.objects.link(e)
    for o in n:
        if o.parent not in n: o.parent=e
    return e,n
def clone(n,loc,rot=0,sc_=1):
    e=bpy.data.objects.new('kl',None);COL.objects.link(e);out=[]
    for o in n: c=o.copy();COL.objects.link(c);c.parent=e;out.append(c)
    e.location=loc;e.rotation_euler=(0,0,rot);e.scale=(sc_,)*3;return e,out
def show(n,on):
    for o in n:
        if o.hide_render==on: o.hide_render=not on
