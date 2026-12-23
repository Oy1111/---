"""Figurbibliotek: python figs.py NAVN [NAVN…] -> lib/NAVN.blend + test/f_NAVN.jpg"""
import sys,time
from dress import *
POSES.update({
 'hero':{'ua.L':[('y',16),('x',4)],'ua.R':[('y',-16),('x',4)],'fa.L':[('x',-14),('y',10)],'fa.R':[('x',-14),('y',-10)],'th.L':[('y',-5),('z',9)],'th.R':[('y',5),('z',-9)],'spine':[('x',-2)]},
 'crossed':{'ua.L':[('y',20),('x',-30),('z',-10)],'ua.R':[('y',-20),('x',-34),('z',10)],'fa.L':[('x',-44),('z',-88),('y',16)],'fa.R':[('x',-52),('z',84),('y',-6)],'th.L':[('y',-6),('z',10)],'th.R':[('y',6),('z',-10)],'spine':[('x',-3)]},
 'pocket':{'ua.L':[('y',14),('x',10)],'ua.R':[('y',-14),('x',10)],'fa.L':[('x',-44),('z',-52),('y',26)],'fa.R':[('x',-44),('z',52),('y',-26)],'th.L':[('y',-6),('z',12)],'th.R':[('y',4),('z',-6)],'spine':[('x',5)],'neck':[('x',-3)]},
 'boss':{'ua.L':[('y',22),('x',10)],'ua.R':[('y',-26),('x',-20)],'fa.L':[('x',-18),('y',12)],'fa.R':[('x',-84),('z',46),('y',-4)],'hips':[('y',2)],'th.L':[('y',-8),('z',14)],'th.R':[('y',3),('z',-10)],'spine':[('x',-4)],'neck':[('x',-2)]},
 'relax2':{'ua.L':[('y',27),('x',12)],'ua.R':[('y',-22),('x',-14)],'fa.L':[('x',-20),('y',12)],'fa.R':[('x',-60),('z',30),('y',-6)],'hips':[('y',3)],'th.L':[('y',-8),('z',14)],'th.R':[('y',1),('z',-8)],'spine':[('x',-4),('y',-4)]},
 'sit':{'ua.L':[('y',14),('x',-34)],'ua.R':[('y',-14),('x',-30)],'fa.L':[('x',-34),('z',-34)],'fa.R':[('x',-38),('z',30)],'th.L':[('x',-80),('z',16)],'th.R':[('x',-84),('z',-13)],'sh.L':[('x',72)],'sh.R':[('x',80)],'spine':[('x',16)],'chest':[('x',6)],'neck':[('x',-16)]},
 'sit2':{'ua.L':[('y',12),('x',-24)],'ua.R':[('y',-22),('x',-40)],'fa.L':[('x',-52),('z',-30)],'fa.R':[('x',-26),('z',18)],'th.L':[('x',-86),('z',8)],'th.R':[('x',-78),('z',-24)],'sh.L':[('x',86)],'sh.R':[('x',66)],'spine':[('x',20),('z',6)],'chest':[('x',5)],'neck':[('x',-18),('z',-6)]},
 'rise':{'ua.L':[('y',-34),('x',-20)],'ua.R':[('y',34),('x',-20)],'fa.L':[('x',-30),('z',-10)],'fa.R':[('x',-30),('z',10)],'th.L':[('y',-3)],'th.R':[('y',3)],'spine':[('x',10)],'neck':[('x',-8)]},
 'reachup':{'ua.L':[('y',18)],'ua.R':[('y',-14),('x',-176)],'fa.L':[('x',-10),('y',10)],'fa.R':[('x',-6)],'th.L':[('y',-3)],'th.R':[('y',3)]},
 'bars':{'ua.L':[('y',10),('x',-46)],'ua.R':[('y',-10),('x',-42)],'fa.L':[('x',-62),('z',-6)],'fa.R':[('x',-60),('z',6)],'th.L':[('y',-4)],'th.R':[('y',4)],'spine':[('x',4)],'neck':[('x',-3)]},
 'point':{'ua.L':[('y',18)],'ua.R':[('y',-10),('x',-84)],'fa.L':[('x',-10),('y',10)],'fa.R':[('x',-6)],'th.L':[('y',-4)],'th.R':[('y',4)]},
 'shh':{'ua.L':[('y',16),('x',6)],'ua.R':[('y',-16),('x',-46),('z',6)],'fa.L':[('x',-16),('y',12)],'fa.R':[('x',-112),('z',30),('y',14)],'th.L':[('y',-4)],'th.R':[('y',4)],'neck':[('x',3)]},
})
def hero_head(M,mood='serious',look=(0,R(2)),lid=.44,chain=True,beard='goatee'):
    H=Head(M,mood=mood,look=look,age=.95,nose=1.14,lips=1.12,jaw=1.05,name='hero'); beard and H.beard(M['hair'],beard); H.lidobjs=H.lids(lid); H.cap(M['dark']); H.dreads(M['hair'],rings=M['gold'],n=38,length=(.13,.21),seed=3); return H
def heads(M,k):
    if k=='hero': return hero_head(M)
    if k=='cuz': H=Head(M,mood='serious',look=(0,R(2)),age=1.1,nose=1.18,lips=1.15,jaw=1.08,name='cuz'); H.beard(M['hair'],'full'); H.lidobjs=H.lids(.48); H.beanie(M['dark']); return H
    if k=='ace': H=Head(M,mood='serious',look=(0,0),age=1.,nose=1.05,jaw=1.1,name='ace'); H.beard(M['hair'],'full'); H.lidobjs=H.lids(.5); H.beanie(M['light']); return H
    if k=='twi': H=Head(M,mood='grin',look=(0,0),age=1.,nose=1.14,jaw=1.04,name='twi'); H.beard(M['hair'],'chin'); H.lidobjs=H.lids(.42); H.twists(M['hair']); return H
    if k=='jay': H=Head(M,mood='hard',look=(0,0),age=1.1,nose=1.05,lips=1.05,jaw=1.06,name='jay'); H.beard(M['hair'],'goatee'); H.lidobjs=H.lids(.46); H.cap(M['light'],back=True); return H
    if k=='old': H=Head(M,mood='sad',look=(0,0),age=1.3,nose=1.2,jaw=1.08,name='old'); H.beard(M['light'],'full'); H.lidobjs=H.lids(.52); return H
SPEC={
 'hero_stand':dict(head='hero',pose='hero',top='hoodie',topmat='cloth',chain=1),
 'hero_boss':dict(head='hero',pose='boss',top='hoodie',topmat='cloth',chain=1),
 'hero_sit':dict(head='hero',pose='sit',top='hoodie',topmat='cloth',chain=1),
 'hero_rise':dict(head='hero',pose='rise',top='hoodie',topmat='cloth',chain=1,legs=False),
 'cuz_sit':dict(head='cuz',pose='sit2',top='hoodie',topmat='light',hood=1),
 'cuz_stand':dict(head='cuz',pose='pocket',top='hoodie',topmat='light',hood=1),
 'ace_stand':dict(head='ace',pose='boss',top='puffer',topmat='dark'),
 'twi_relax':dict(head='twi',pose='relax2',top='tee',topmat='light'),
 'jay_relax':dict(head='jay',pose='pocket',top='hoodie',topmat='dark'),
 'ace_bars':dict(head='ace',pose='bars',top='hoodie',topmat='light',legmat='light'),
 'jay_bars':dict(head='jay',pose='bars',top='hoodie',topmat='light',legmat='light'),
 'old_bars':dict(head='old',pose='bars',top='hoodie',topmat='light',legmat='light'),
 'arm_up':dict(head=None,pose='reachup',top='hoodie',topmat='cloth',only='R'),
 'arm_point':dict(head=None,pose='point',top='hoodie',topmat='light',only='R'),
}
def build(name,M):
    S=SPEC[name]; r=sim(S['pose'],top=S['top'] if S['top']!='puffer' else 'puffer',bottom=None if (S.get('legs') is False or S.get('only')) else 'cuffed',seed=hash(name)%7,fit=1.12 if S['top']=='puffer' else 1.,sleeve=1.12 if S['top']=='puffer' else (1.0 if S['top']!='tee' else .96))
    ro=r['rig']; rest,co,polys=r['rest'],r['co'],r['polys']; root=empty(name); parts=[]; g=r['garm']; tp=g[-1]; bm_=lambda n:P.bone_mat(ro,n)
    if len(g)>1: parts.append(finish(g[0],M[S.get('legmat','dark')]))
    x,y,z=np.abs(rest[:,0]),rest[:,1],rest[:,2]
    if S['top']=='puffer':   # kanaler: pust op mellem syninger
        c0=get_co(tp.data); N=np.empty(len(c0)*3); tp.data.vertices.foreach_get('normal',N); N=N.reshape(-1,3); zz=c0[:,2]; u=np.array([P.J['sh'][2] for _ in c0]); q=np.abs(np.sin(math.pi*(zz-.74)/.088)); set_co(tp.data,c0+N*(.030*q**.55-.004)[:,None])
    tp=finish(tp,M[S['topmat']],.013); 
    if S.get('only'):
        c0=get_co(tp.data); kill=(c0[:,0]*(1 if S['only']=='L' else -1)<.10)|((c0[:,2]<1.33) if S['pose']=='reachup' else (c0[:,1]>-.06)); bm=bmesh.new(); bm.from_mesh(tp.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.where(kill)[0]],context='VERTS'); bm.to_mesh(tp.data); bm.free()
    cm=bm_('chest')
    if S['top'] in('hoodie',) and not S.get('hood') and not S.get('only'):
        pts=[];rad=[]
        for i in range(29):
            a=math.pi*(-.56+2.12*i/28); f=max(0,math.sin(a)); pts.append(cm@Vector((.100*math.cos(a)*(1+.08*f),.010+.082*math.sin(a)*(1+.42*f),1.446-.026*math.sin(a)*1.1-.012*f+.012*(1-f)))); rad.append(.55+.62*f+.08*math.sin(i*1.9))
        roll=curve('roll',pts,.027,M[S['topmat']],radii=rad); bag=uvs('bag',.1,M[S['topmat']],seg=36,rings=24); c0=get_co(bag.data); c0=c0*(1+.05*np.sin(c0[:,2:3]*90+c0[:,0:1]*30)); set_co(bag.data,c0); bag.matrix_world=cm@Matrix.Translation((0,.128,1.355))@Matrix.Rotation(R(-14),4,'X')@Matrix.Diagonal((1.08,.40,1.02,1))
        J_=join_mesh([roll,bag],name+'_hooddown',M[S['topmat']]); bpy.data.objects.remove(roll); bpy.data.objects.remove(bag); remesh(J_,.0075,4,.45); parts.append(J_)
        for sx in (() if S.get('chain') else (-1,1)):
            a=cm@Vector((.034*sx,-.098,1.408)); c=cm@Vector((.040*sx,-.158,1.262)); parts.append(curve(name+'_cord',[a,a.lerp(c,.3)+Vector((0,-.018,0)),a.lerp(c,.7)+Vector((0,-.008,0)),c],.0043,M['light'])); parts.append(uvs('tip',.0062,M['gold'],c,12,8,(1,1,1.8)))
    if S['top'] in('hoodie','puffer'):
        for sx,sd in ((1,'L'),(-1,'R')):
            if S.get('only') and S['only']!=sd: continue
            A=Vector((J['el'][0]*sx,J['el'][1],J['el'][2])); W_=Vector((J['wr'][0]*sx,J['wr'][1],J['wr'][2])); d=(W_-A).normalized(); cf=torus(name+'_cuff',.043,.012,M[S['topmat']],n=40,k=10); c0=get_co(cf.data); an=np.arctan2(c0[:,1],c0[:,0]); c0[:,:2]*=(1+.025*np.cos(an*20))[:,None]; set_co(cf.data,c0)
            cf.matrix_world=bm_('fa.'+sd)@Matrix.Translation(W_-d*.004)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((1,1,2.1,1)); parts.append(cf)
    parts.append(tp); hm=(x>.315)&(z<1.07)
    if S.get('only'): hm&=(rest[:,0]*(1 if S['only']=='L' else -1)>0)
    hs=P.region(rest,co,polys,hm,name+'_hands',M['skin'],0.); u=hs.modifiers.new('s','SUBSURF'); u.levels=u.render_levels=1; parts.append(hs)
    if not S.get('only'):
        parts.append(P.region(rest,co,polys,(z>1.38)&(z<1.462)&(x<.095)&(y>-.062),name+'_neck',M['skin'],0.))
        if S.get('legs') is not False:
            for sx,sd in ((1,'L'),(-1,'R')): parts+=P.Person.shoe(None,bm_('ft.'+sd),sx,M['light'],M['light'],name)
        if S['top']=='tee':
            am=(x>.17)&(z>.90)&(z<1.32); parts.append(P.region(rest,co,polys,am,name+'_arms',M['skin'],-.001))
            c0=get_co(tp.data)
    for o in parts: mw=o.matrix_world.copy(); o.parent=root; o.matrix_parent_inverse=Matrix(); o.matrix_basis=mw
    H=None
    if S.get('head'):
        H=heads(M,S['head']); hm_=bm_('neck')@Matrix.Translation((0,.006,1.458)); H.root.parent=root; H.root.matrix_parent_inverse=Matrix(); H.root.matrix_basis=hm_; H.root.rotation_mode='XYZ'; H.root.name=name+'_head'
        if S.get('hood'): P.Person.hoodup(type('q',(),{'head':H})(),M[S['topmat']],hm_,name)
        if S.get('chain'):
            # kæde: find brystets overflade med raycast, læg led på stoffet
            from mathutils.bvhtree import BVHTree
            src=[o for o in parts if o.name.startswith(('top','hero')) and o.type=='MESH' and 'cuff' not in o.name and 'hands' not in o.name]; dg=bpy.context.evaluated_depsgraph_get(); trees=[BVHTree.FromPolygons([tuple(o.matrix_world@v.co) for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]) for o in src]
            pts=[]; K=160
            for i in range(K+1):
                a=math.pi*(1.0*i/K); xx=.112*math.cos(a)*(1-.10*math.sin(a)); zz=1.452-.232*math.sin(a)**1.25; p=cm@Vector((xx,-.9,zz)); q=cm@Vector((xx,.1,zz)); d=(q-p).normalized(); best=None
                for t in trees:
                    h=t.ray_cast(p,d)
                    if h[0] is not None and (best is None or h[3]<best): best=h[3]
                pts.append(p+d*((best if best else .8)-.006))
            # udjævn
            for _ in range(10): pts=[pts[0]]+[(pts[i-1]+pts[i]*2+pts[i+1])/4 for i in range(1,K)]+[pts[-1]]
            ch=links(pts,M['gold'],.0150,.0040,name=name+'_chain'); ch.parent=root; parts.append(ch); b=pts[K//2]; pe=H.housependant(M['gold'],(0,0,0),1.7); pe.parent=root; pe.matrix_parent_inverse=Matrix(); pe.location=Vector(b)+Vector((0,-.012,-.083)); 
    for n in ('chest','neck','head','hand.R','hand.L','fa.R','ua.R'): root['b_'+n]=[v for row in bm_(n) for v in row]
    # voksen-proportioner: længere krop, mindre hoved
    ZS=1.075; XS=1.03; HS=.885
    for o in parts:
        o.matrix_basis=Matrix.Diagonal((XS,1.,ZS,1))@o.matrix_basis
    for o in root.children:
        if o.name.startswith('pend'): p=o.location; o.location=(p.x*XS,p.y,p.z*ZS)
    if H: mb=H.root.matrix_basis.copy(); t=mb.translation.copy(); H.root.matrix_basis=Matrix.Translation((t.x*XS,t.y,t.z*ZS-.004))@mb.to_3x3().to_4x4()@Matrix.Diagonal((HS,HS,HS,1))
    bpy.data.objects.remove(ro); return root,H
def collect(root):
    out=[root]; [out.extend(collect(c)) for c in root.children]; return out
def save(root,name):
    c=bpy.data.collections.new('fig_'+name)
    for o in collect(root): c.objects.link(o)
    bpy.data.libraries.write(f'lib/{name}.blend',{c},compress=True)
def load(name,M=None,col=None):
    with bpy.data.libraries.load(os.path.join(HERE,f'lib/{name}.blend')) as (a,b): b.collections=[x for x in a.collections if x.startswith('fig_')]
    c=b.collections[0]; bpy.context.scene.collection.children.link(c); objs=list(c.objects)
    if M:
        for o in objs:
            if o.data and hasattr(o.data,'materials'):
                for i,m in enumerate(o.data.materials):
                    k=m.name.split('.')[0] if m else None; k={'darkcloth':'dark','lightcloth':'light'}.get(k,k)
                    if k in M: o.data.materials[i]=M[k]
    root=[o for o in objs if o.parent is None][0]; root['col']=c.name; return root,{o.name:o for o in objs}
if __name__=='__main__':
    for name in sys.argv[1:]:
        t0=time.time(); sc=reset(); M=std_mats(); root,H=build(name,M); save(root,name); print('BUILT',name,round(time.time()-t0,1),flush=True)
        fl=mesh('fl',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],plaster('fl',.6))
        area('k',(-2.2,-2.6,3.0),(0,0,1),200,.9); area('r',(2.6,2.,2.2),(0,0,1.1),140,.8); world(sc,s=.4)
        setup_render(sc,480,860,8); camera(sc,(1.3,-5.2,1.35),(0,-.05,.93),lens=78); shot(sc,f'test/f_{name}.jpg')
