"""Figur-fabrik: MakeHuman-krop + tilskaaret toej -> pas (normal, dybde, id, hvilestilling) -> traesnit."""
import sys,os
from pas import *
import bmesh
SK,TOP,BUN,SKO,HAAR,KRA,EX,EX2=1,2,3,4,5,6,7,8      # id'er
def sgn(x): return 1 if x>0 else -1
def _n(a,b,c,s): return math.sin(a*1.7+s)+.6*math.sin(b*2.3+s*1.7+1.3*math.sin(a*.7+s))+.4*math.sin(c*3.1+s*.7)
class Fig:
    def __init__(s,key='ven',top='hoodie',bund='jogger',haar='knold',hood='ned',seed=1,fold=1.,skirt=False):
        s.key=key;s.c=c=Char(key);s.kid=key.startswith('dreng');s.seed=seed
        j=s.c.head0;s.zn=j['Neck'].z;s.zh=j['Head'].z;s.top=max((o.matrix_world@v.co).z for o in c.mesh if 'krop' in o.name for v in o.data.vertices);s.sc=s.top/1.86
        s.L={a:(j[a+'Arm'].copy(),j[a+'ForeArm'].copy(),j[a+'Hand'].copy()) for a in('Left','Right')};s.G={a:(j[a+'UpLeg'].copy(),j[a+'Leg'].copy(),j[a+'Foot'].copy()) for a in('Left','Right')}
        keep=[]
        for o in list(c.mesh):
            n=o.name.lower()
            if 'eyelash' in n or 'eyebrow' in n or 'hue' in n or ('hair' in n and haar in('skaldet','haette')): bpy.data.objects.remove(o,do_unlink=True);continue
            k=TOP if 'suit' in n else SKO if 'shoes' in n else HAAR if 'hair' in n else SK
            if k==TOP: s.toej(o,top,bund,fold)
            else:
                for m in list(o.data.materials): pass
                s.mat(o,k)
                if k in(HAAR,SKO,SK): s.sub(o,1)
                if k==SKO: s.skofix(o)
                if k==HAAR: s.haarfix(o)
            keep.append(o)
        c.mesh=keep
        if hood=='ned' and top in('hoodie','puffer'): c.mesh.append(s.haette_ned(top))
        if haar=='haette': c.mesh.append(s.haette_op())
        if haar=='knold': c.mesh.append(s.knold())
        for o in c.mesh: s.hvile(o)
        s.c.mesh=c.mesh
    def mat(s,o,k):
        o.data.materials.clear();o.data.materials.append(MAT(k))
        for p in o.data.polygons: p.material_index=0;p.use_smooth=True
    def sub(s,o,n):
        m=o.modifiers.new('sd','SUBSURF');m.levels=m.render_levels=n;bpy.context.view_layer.objects.active=o
        with bpy.context.temp_override(object=o,active_object=o): bpy.ops.object.modifier_move_to_index(modifier='sd',index=0);bpy.ops.object.modifier_apply(modifier='sd')
    def weld(s,o,d=.0004):
        bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=d);bm.to_mesh(o.data);bm.free()
    def limb(s,p,J):
        """afstand langs led-kaede (0..1..2), radial retning og vinkel"""
        a,b,c=J;best=None
        for i,(q,r) in enumerate(((a,b),(b,c))):
            d=r-q;L=d.length;u=(p-q).dot(d)/(L*L);uu=min(1.25 if i==1 else 1,max(-.25 if i==0 else 0,u));e=p-(q+d*uu);l=e.length
            if best is None or l<best[0]: best=(l,i+uu,e,d/L)
        l,u,e,ax=best;side=ax.cross(V((0,1,0)));side.normalize();fw=side.cross(ax);return u,l,e/(l+1e-9),math.atan2(e.dot(side),e.dot(fw)),ax
    def toej(s,o,top,bund,fold):
        s.weld(o);s.sub(o,2);me=o.data;k=s.sc;sd=s.seed;r=np.random.default_rng(sd)
        nm=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('normal',nm);nm=nm.reshape(-1,3);co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
        # del i ben / overkrop ud fra sammenhaeng
        bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table();part=np.zeros(len(bm.verts),int);seen=np.zeros(len(bm.verts),bool)
        for v in bm.verts:
            if seen[v.index]: continue
            st=[v];seen[v.index]=True;vs=[]
            while st:
                q=st.pop();vs.append(q.index)
                for e in q.link_edges:
                    w=e.other_vert(q)
                    if not seen[w.index]: seen[w.index]=True;st.append(w)
            zs=co[vs,2];part[vs]=BUN if zs.min()<.3*k and zs.max()<1.25*k else TOP
        bm.free();ph=r.random(12)*6.28;zmin=co[part==TOP][:,2].min();out=co.copy();idv=part.copy();NM=[V(q) for q in nm]
        for i in range(len(co)):
            p=V(co[i]);n=NM[i]
            if part[i]==BUN:
                a='Left' if p.x>0 else 'Right';u,l,e,th,ax=s.limb(p,s.G[a]);uu=u
                if bund=='jogger':
                    d=.012+.018*math.exp(-((uu-1.0)/.55)**2)+.026*math.exp(-((uu-1.72)/.22)**2)-.012*(uu>1.93)
                    st=math.exp(-((uu-1.70)/.24)**2);kn=math.exp(-((uu-1.02)/.16)**2);hp=math.exp(-((uu-.08)/.22)**2)
                    f=.013*st*math.sin(uu*44+1.6*math.sin(th+ph[0])+ph[1])+.008*kn*math.sin(uu*30+2.2*math.sin(th+ph[2])+ph[3])+.007*hp*math.sin(th*4+uu*9+ph[4])+.0045*math.sin(th*3+uu*5+ph[5])
                elif bund=='bred':
                    d=.014+.040*min(1,max(0,uu-.4)/1.2);f=.012*math.sin(th*5+uu*2.2+ph[0])*min(1,uu/.9)+.006*math.exp(-((uu-1.0)/.2)**2)*math.sin(uu*26+2*math.sin(th))
                else: d=.004;f=.004*math.sin(uu*30+2*math.sin(th+ph[1]))*math.exp(-((uu-1.02)/.2)**2)+.004*math.sin(uu*50+ph[2]+2*math.sin(th))*math.exp(-((uu-1.8)/.2)**2)
                q=p+e*((d+f*fold)*k)
                if uu>1.93 and bund=='jogger': idv[i]=KRA
            else:
                a='Left' if p.x>0 else 'Right';sh=s.L[a][0];el=(s.L[a][2]-sh);u=(p-sh).dot(el)/el.length_squared
                arm=u>.05 and abs(p.x)>.19*k
                if arm:
                    u,l,e,th,ax=s.limb(p,s.L[a]);w=min(1,max(0,(u-.05)/.25))
                    if top=='puffer':
                        t=u*3.35;q=abs(math.sin(math.pi*t));d=.022+.034*q**.55*(1 if u<1.88 else .3);f=.0035*math.sin(th*7+t*2+ph[0])*(1-q)
                    else:
                        d=.010+.014*math.exp(-((u-1.0)/.5)**2)+.024*math.exp(-((u-1.70)/.24)**2)-.008*(u>1.92)
                        f=.011*math.exp(-((u-1.02)/.17)**2)*math.sin(u*32+2*math.sin(th+ph[1])+ph[2])+.012*math.exp(-((u-1.72)/.20)**2)*math.sin(u*46+1.7*math.sin(th+ph[3])+ph[4])+.006*math.exp(-((u-.2)/.25)**2)*math.sin(th*3+u*16+ph[5])
                        if top=='tee': d=.012+.03*min(1,max(0,u)/.45);f=.007*math.sin(th*4+ph[1])*min(1,u/.3)
                    q=p+e*((d+f*fold)*k*w)+n*((.012 if top!='puffer' else .02)*k*(1-w))
                    if top!='tee' and u>1.93: idv[i]=KRA
                else:
                    z=(p.z-zmin)/(s.zn-zmin);th=math.atan2(p.x,-p.y);prof=math.sin(min(1,max(0,z))*math.pi)**.7
                    if top=='puffer':
                        t=(p.z-zmin)/(.082*k);q=abs(math.sin(math.pi*t));d=.024+.036*q**.55*(1 if .02<z<.93 else .4);f=.003*math.sin(th*11+t*3+ph[6])*(1-q);side=0
                    else:
                        d=.012+.024*prof*(1-.4*z)+.016*math.exp(-((z-.13)/.09)**2)-.010*(z<.05)
                        f=.010*(1-z)*math.sin(th*4+z*5+ph[6])+.009*math.exp(-((z-.16)/.10)**2)*math.sin(z*38+2.2*math.sin(th*2+ph[7])+ph[8])+.007*math.exp(-((z-.72)/.16)**2)*math.sin(th*3+z*14*sgn(p.x)+ph[9])
                        if top=='tee': d+=.010*(1-z)
                    q=p+n*((d+f*fold)*k)
                    if top=='hoodie' and z<.055: idv[i]=KRA
                    if top=='puffer' and z<.02: idv[i]=KRA
            out[i]=q
        me.vertices.foreach_set('co',out.astype(np.float32).ravel())
        me.materials.clear()
        for m in(TOP,BUN,KRA): me.materials.append(MAT(m))
        mi={TOP:0,BUN:1,KRA:2}
        for pl in me.polygons:
            ks=[idv[v] for v in pl.vertices];pl.material_index=mi[max(set(ks),key=ks.count)];pl.use_smooth=True
        # glat lidt, saa folder bliver bloede
        m=o.modifiers.new('sm','SMOOTH');m.factor=.5;m.iterations=2
        with bpy.context.temp_override(object=o,active_object=o): bpy.ops.object.modifier_move_to_index(modifier='sm',index=0);bpy.ops.object.modifier_apply(modifier='sm')
    def skofix(s,o):
        me=o.data
        for v in me.vertices: pass
    def haarfix(s,o):
        s.sub(o,1)
        for v in o.data.vertices: v.co+=v.normal*.006*s.sc
    def ny(s,name,V_,F,k,bone='Head',w=None):
        me=bpy.data.meshes.new(name);me.from_pydata(V_,[],F);me.validate();o=bpy.data.objects.new(s.key+'_'+name,me);bpy.context.collection.objects.link(o);s.mat(o,k)
        if w is None: o.vertex_groups.new(name=s.c.pre+bone).add(range(len(V_)),1.,'REPLACE')
        else:
            for b in w:
                g=o.vertex_groups.new(name=s.c.pre+b)
                for i,x in enumerate(w[b]):
                    if x>0: g.add([i],x,'REPLACE')
        o.parent=s.c.rig;m=o.modifiers.new('Armature','ARMATURE');m.object=s.c.rig;return o
    def haette_ned(s,top):
        k=s.sc;nz=s.zn;NU,NV=48,16;Vx=[];F=[];cy=s.c.head0['Neck'].y+.004*k;wS,wN=[],[]
        for i in range(NU):
            a=i/NU*2*math.pi;b=(1-math.cos(a))/2                      # a=0 forfra, pi = bagtil
            big=.026+.050*b**1.5 if top=='hoodie' else .034+.010*b;rx=(.088+.030*b);ry=(.080+.058*b)
            cxx=math.sin(a)*rx;cyy=-math.cos(a)*ry;cz=nz-.012+(.030 if top=='hoodie' else .034)*b-.030*(1-b)
            for j in range(NV):
                t=j/NV*2*math.pi;rr=big*(1+.12*math.sin(3*a+2*t+s.seed)*b);h=1.0 if top=='hoodie' else 1.25
                Vx.append(((cxx+math.sin(a)*rr*math.cos(t))*k,cy+(cyy-math.cos(a)*rr*math.cos(t))*k,(cz+rr*h*math.sin(t)-.02*b*max(0,-math.sin(t)))*1. if k==1 else nz+((cz-nz)+rr*h*math.sin(t))*k));wS.append(.7);wN.append(.3)
        for i in range(NU):
            for j in range(NV): F.append((i*NV+j,((i+1)%NU)*NV+j,((i+1)%NU)*NV+(j+1)%NV,i*NV+(j+1)%NV))
        return s.ny('haette',Vx,F,KRA if top=='hoodie' else TOP,w={'Spine2':wS,'Neck':wN})
    def haette_op(s):
        from mathutils.bvhtree import BVHTree
        k=s.sc;b=[o for o in s.c.mesh if 'krop' in o.name][0];bm=bmesh.new();bm.from_mesh(b.data);bvh=BVHTree.FromBMesh(bm)
        hv=[v.co for v in bm.verts if v.co.z>s.zh+.3*(s.top-s.zh)];cy=(min(v.y for v in hv)+max(v.y for v in hv))/2;cz=s.zh+.50*(s.top-s.zh);NU,NV=56,22;Vx=[];F=[];wH=[];wS=[]
        # skaller fra ansigtsaabning (forfra) bagom hovedet og ned til skuldrene
        for i in range(NU):
            a=i/NU*2*math.pi                                             # rundt om synsaksen: 0 = op
            for j in range(NV):
                u=j/(NV-1);el=(-.42+1.98*u)                              # -0.42: lidt foran ansigtet; pi/2: bagest
                dx=math.sin(a)*math.cos(el);dz=math.cos(a)*math.cos(el);dy=math.sin(el)
                rx,rz=.112,(.150 if dz>0 else .205);ry=.142
                low=max(0,-math.cos(a));p=V((dx*rx*(1+.55*low*u),cy/k+dy*ry*(1+.10*low),cz/k+dz*rz-.012*u))
                if j==0: p.y-=.012
                fo=.006*math.sin(a*6+u*7+s.seed)*u;p.z+=fo;p.x+=fo*.5
                Vx.append(p*k);wS.append(low*.7*u);wH.append(1-low*.7*u)
        for i in range(NU):
            for j in range(NV-1): F.append((i*NV+j,((i+1)%NU)*NV+j,((i+1)%NU)*NV+j+1,i*NV+j+1))
        bm.free();o=s.ny('haetteop',Vx,F,KRA,w={'Head':wH,'Spine2':wS});m=o.modifiers.new('so','SOLIDIFY');m.thickness=.012*k;m.offset=1;return o
    def knold(s):
        k=s.sc;b=[o for o in s.c.mesh if 'krop' in o.name][0];hv=[v.co for v in b.data.vertices if v.co.z>s.zh+.55*(s.top-s.zh)];y1=max(v.y for v in hv);c=V((0,y1-.022*k,s.top-.012*k));NU,NV=22,14;Vx=[];F=[]
        s.kn=c+V((0,.030*k,.028*k));ax=V((0,.62,.78)).normalized();sx=V((1,0,0));up=ax.cross(sx)
        for i in range(NU):
            a=i/NU*2*math.pi
            for j in range(NV):
                u=j/(NV-1);r=.046*math.sin(math.pi*min(1,.06+u*.94))**.7*(1 if u>.2 else .55+u*2.25);h=-.022+.094*u
                Vx.append(c+(sx*math.cos(a)*r+up*math.sin(a)*r+ax*h)*k)
        for i in range(NU):
            for j in range(NV-1): F.append((i*NV+j,((i+1)%NU)*NV+j,((i+1)%NU)*NV+j+1,i*NV+j+1))
        return s.ny('knold',Vx,F,HAAR)
    def hvile(s,o):
        """gem hvilestilling som attribut -> bogstaver og ansigt foelger kroppen"""
        me=o.data;n=len(me.vertices);co=np.empty(n*3,np.float32);me.vertices.foreach_get('co',co);a=me.attributes.get('hv') or me.attributes.new('hv','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',co/s.sc)
    def pose(s,*a,**k): s.c.pose(*a,**k)
    def place(s,*a,**k): s.c.place(*a,**k)
_M={}
def MAT(k):
    if k in _M and _M[k].name in bpy.data.materials: return _M[k]
    m=bpy.data.materials.new('id%d'%k);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='hv';vm=nt.nodes.new('ShaderNodeVectorMath');vm.operation='ADD';vm.inputs[1].default_value=(3,3,3)
    em=nt.nodes.new('ShaderNodeEmission');di=nt.nodes.new('ShaderNodeBsdfDiffuse');di.inputs[0].default_value=(0,0,0,1);ad=nt.nodes.new('ShaderNodeAddShader');ou=nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(at.outputs['Vector'],vm.inputs[0]);nt.links.new(vm.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],ad.inputs[0]);nt.links.new(di.outputs[0],ad.inputs[1]);nt.links.new(ad.outputs[0],ou.inputs[0]);m.pass_index=k;_M[k]=m;return m
def clean(): _M.clear();reset()
# ---------- positurer ----------
def P_run(ph,arms=True):
    A={}
    for sd,sg,o in(('Left',1,0),('Right',-1,.5)):
        a=2*math.pi*(ph+o);th=.18+.82*math.cos(a);kn=.45+1.15*max(0,math.sin(a+math.pi+.55))
        A[sd+'UpLeg']=(sg*.05,-math.sin(th),-math.cos(th));l=th-kn;A[sd+'Leg']=(sg*.02,-math.sin(l),-math.cos(l));f=l*.8;A[sd+'Foot']=(sg*.08,-math.cos(f),-.45+math.sin(f))
        ar=.05-.85*math.cos(a);A[sd+'Arm']=(sg*.22,-math.sin(ar),-math.cos(ar));e=ar+1.45;A[sd+'ForeArm']=(-sg*.12,-math.sin(e),-math.cos(e));A[sd+'Hand']=(-sg*.10,-math.sin(e+.1),-math.cos(e+.1))
    return A,dict(Spine=(-.24,0,.10*math.sin(2*math.pi*ph)),Spine1=(-.06,0,-.12*math.sin(2*math.pi*ph)),Neck=(.12,0,0),Head=(.10,0,0)),(0,-.0,.02*math.cos(4*math.pi*ph)-.05)
