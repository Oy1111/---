"""Figurer: CC0 stiliseret krop -> rig -> positur -> tøj (oppustede skaller + remesh = modelleret ler)."""
from heads import *
J=dict(hip=(.0,.0,.92),spine=(0,.005,1.06),chest=(0,.0,1.22),neck=(0,.012,1.44),head=(0,-.01,1.53),top=(0,-.02,1.79),
 clav=(.045,.0,1.40),sh=(.195,.02,1.365),el=(.322,.025,1.15),wr=(.398,-.005,.94),hand=(.41,-.03,.72),
 th=(.085,-.01,.875),kn=(.093,-.022,.50),an=(.093,.018,.11),toe=(.113,-.10,.03))
def rig(body,name='rig'):
    ad=bpy.data.armatures.new(name); ro=link(bpy.data.objects.new(name,ad)); bpy.context.view_layer.objects.active=ro
    for o in bpy.context.selected_objects: o.select_set(False)
    ro.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); E=ad.edit_bones
    def b(n,a,c,p=None,conn=False): x=E.new(n); x.head=a; x.tail=c; x.parent=E[p] if p else None; x.use_connect=conn; return x
    b('hips',J['hip'],J['spine']); b('spine',J['spine'],J['chest'],'hips',True); b('chest',J['chest'],J['neck'],'spine',True); b('neck',J['neck'],J['head'],'chest',True); b('head',J['head'],J['top'],'neck',True)
    for s,sx in (('L',1),('R',-1)):
        m=lambda k:(J[k][0]*sx,J[k][1],J[k][2])
        b('clav.'+s,m('clav'),m('sh'),'chest'); b('ua.'+s,m('sh'),m('el'),'clav.'+s,True); b('fa.'+s,m('el'),m('wr'),'ua.'+s,True); b('hand.'+s,m('wr'),m('hand'),'fa.'+s,True)
        b('th.'+s,m('th'),m('kn'),'hips'); b('sh.'+s,m('kn'),m('an'),'th.'+s,True); b('ft.'+s,m('an'),m('toe'),'sh.'+s,True)
    bpy.ops.object.mode_set(mode='OBJECT'); body.select_set(True); bpy.context.view_layer.objects.active=ro
    bpy.ops.object.parent_set(type='ARMATURE_AUTO'); 
    return ro
AX={'x':Vector((1,0,0)),'y':Vector((0,1,0)),'z':Vector((0,0,1))}
def pose(ro,P):
    """P: {bone:[(akse,grader),...]} i VERDENS-akser omkring knoglens hoved, udført fra rod mod spids"""
    bpy.context.view_layer.update()
    order=[b.name for b in ro.data.bones]
    for n in order:
        if n not in P: continue
        pb=ro.pose.bones[n]; bpy.context.view_layer.update(); M=pb.matrix.copy(); h=M.translation.copy(); Q=Matrix()
        for ax,deg in P[n]: Q=Matrix.Rotation(R(deg),4,AX[ax])@Q
        pb.matrix=Matrix.Translation(h)@Q@Matrix.Translation(-h)@M
    bpy.context.view_layer.update()
def bone_mat(ro,n): return ro.matrix_world@ro.pose.bones[n].matrix@ro.data.bones[n].matrix_local.inverted()
POSES={
 'stand':{'ua.L':[('y',20)],'ua.R':[('y',-20)],'fa.L':[('x',-8),('y',10)],'fa.R':[('x',-8),('y',-10)],'th.L':[('y',-3)],'th.R':[('y',3)]},
 'relax':{'ua.L':[('y',22),('x',6)],'ua.R':[('y',-22),('x',2)],'fa.L':[('x',-14),('y',12)],'fa.R':[('x',-20),('y',-12)],'th.L':[('y',-5),('z',8)],'th.R':[('y',5),('z',-10)],'spine':[('x',-3)],'neck':[('x',6)]},
 'pockets':{'ua.L':[('y',12),('x',22)],'ua.R':[('y',-12),('x',22)],'fa.L':[('x',-52),('y',30),('z',-34)],'fa.R':[('x',-52),('y',-30),('z',34)],'hand.L':[('z',-30)],'hand.R':[('z',30)],'th.L':[('y',-5),('z',10)],'th.R':[('y',5),('z',-6)],'spine':[('x',4)],'neck':[('x',-3)]},
 'arms_crossed':{'ua.L':[('y',18),('x',-38),('z',-14)],'ua.R':[('y',-18),('x',-36),('z',14)],'fa.L':[('x',-50),('z',-74),('y',10)],'fa.R':[('x',-46),('z',74),('y',-8)],'th.L':[('y',-7),('z',10)],'th.R':[('y',7),('z',-10)],'spine':[('x',-3)]},
 'lean':{'ua.L':[('y',16),('x',18)],'ua.R':[('y',-20),('x',4)],'fa.L':[('x',-50),('y',26),('z',-30)],'fa.R':[('x',-12),('y',-10)],'th.L':[('x',-34),('y',-4)],'sh.L':[('x',62)],'th.R':[('y',6)],'spine':[('x',-6),('z',8)],'neck':[('x',6),('z',-14)]},
 'sit':{'ua.L':[('y',16),('x',-30)],'ua.R':[('y',-16),('x',-34)],'fa.L':[('x',-42),('z',-24)],'fa.R':[('x',-40),('z',26)],'th.L':[('x',-86),('z',14)],'th.R':[('x',-86),('z',-14)],'sh.L':[('x',84)],'sh.R':[('x',84)],'spine':[('x',14)],'neck':[('x',-12)]},
 'chin':{'ua.L':[('y',20)],'ua.R':[('y',-14),('x',-62)],'fa.L':[('x',-16),('y',10)],'fa.R':[('x',-92),('z',18)],'th.L':[('y',-4)],'th.R':[('y',4)],'neck':[('x',5)]},
 'fistup':{'ua.L':[('y',20)],'ua.R':[('y',-18),('x',-168)],'fa.L':[('x',-10),('y',10)],'fa.R':[('x',-10)],'th.L':[('y',-5)],'th.R':[('y',5)]},
 'shh':{'ua.L':[('y',18),('x',6)],'ua.R':[('y',-12),('x',-52),('z',10)],'fa.L':[('x',-14),('y',12)],'fa.R':[('x',-104),('z',26),('y',12)],'hand.R':[('x',-8)],'th.L':[('y',-4)],'th.R':[('y',4)],'neck':[('x',3)]},
}
def region(co_rest,co_pose,polys,mask,name,mat,off):
    """udtag en del af kroppen og pust den op langs normaler"""
    idx=-np.ones(len(co_rest),int); keep=np.where(mask)[0]; idx[keep]=np.arange(len(keep)); F=[tuple(int(idx[i]) for i in p) for p in polys if all(mask[i] for i in p)]
    o=mesh(name,co_pose[keep],F,mat,True); me=o.data; N=np.empty(len(me.vertices)*3); me.vertices.foreach_get('normal',N); N=N.reshape(-1,3); of=off(co_rest[keep]) if callable(off) else np.full(len(keep),off)
    set_co(me,get_co(me)+N*of[:,None]); return o
def folds(co,rest,amp,seed=0):
    """modellerede folder: skarpe rygge i en støj-retning, stærkest ved led"""
    out=np.zeros(len(co))
    for i,(p,r) in enumerate(zip(co,rest)):
        q=Vector((p[0]*3.2+seed,p[1]*3.2,p[2]*8.5)); n=mnoise.noise(q); m=mnoise.noise(Vector((p[0]*7+seed*2,p[1]*7,p[2]*15))); out[i]=(1-abs(n)*3.1)*.75+(1-abs(m)*3.)*.35
    return out*amp
class Person:
    def __init__(s,M,pose_='stand',top='hoodie',topmat='cloth',legmat='dark',shoemat='light',head=None,hood=False,scale=1.,seed=1,name='p',vox=.0085,pants=True,zip_=False,backprint=None):
        s.M=M; O=hbm(['GEO-body_male_stylized']); b=O['GEO-body_male_stylized']
        for k,o in list(O.items()):
            if 'eye' in k: bpy.data.objects.remove(o)
        b.location=(0,0,0); bpy.context.view_layer.update(); rest=get_co(b.data); polys=[tuple(p.vertices) for p in b.data.polygons]
        ro=rig(b); pose(ro,POSES[pose_] if isinstance(pose_,str) else pose_); me=apply_all(b); co=get_co(me); s.root=empty(name); s.rig=ro
        x,y,z=np.abs(rest[:,0]),rest[:,1],rest[:,2]; arm=(x>.15)&(z>.70)&((x-.15)*1.35+(1.42-z)*.6>.0)&(x>.185-(z-1.2)*.0)
        t_arm=np.clip(((x-.195)*.33+(1.365-z)*.944)/.48,0,1.6)   # 0 skulder .. 1 håndled
        isarm=(x>.175)&(z>.93-.0*(x))&(x>.15+(1.42-z)*.18)
        handm=(x>.33)&(z<.955)
        parts=[]
        # hud: hænder
        hm=(x>.33)&(z<.985)&(z>.69)
        hs=region(rest,co,polys,hm,name+'_hands',M['skin'],0.); parts.append(hs)
        # bukser
        if pants:
            lm=(z<.985)&(x<.21)&(z>.062)&~((x>.30))
            def lo(r):
                zz=r[:,2]; o=.020+.012*np.clip((.86-zz)/.4,0,1)+.016*np.exp(-((zz-.09)/.06)**2); return o
            lg=region(rest,co,polys,lm,name+'_pants',M[legmat],lo); g=lg.data; rr=rest[np.where(lm)[0]]; N=np.empty(len(g.vertices)*3); g.vertices.foreach_get('normal',N); N=N.reshape(-1,3)
            zz=rr[:,2]; k=.35+.9*np.exp(-((zz-.5)/.09)**2)+1.3*np.exp(-((zz-.12)/.10)**2)+.7*np.exp(-((zz-.86)/.07)**2); set_co(g,get_co(g)+N*(folds(get_co(g),rr,.0085,seed)*k)[:,None])
            so=lg.modifiers.new('so','SOLIDIFY'); so.thickness=.012; so.offset=-1; remesh(lg,vox,3,.4); parts.append(lg)
        # overdel
        tm=(z>.80)&(z<1.475)&~((x>.325)&(z<.965))&~((z<.86)&(x>.24))
        def to(r):
            xx,zz=np.abs(r[:,0]),r[:,2]; torso=(xx<.2); o=np.where(torso,.030+.020*np.exp(-((zz-.90)/.09)**2),.021+.013*np.exp(-((zz-1.03)/.07)**2)); return o*np.clip((1.49-zz)/.05,.35,1)
        tp=region(rest,co,polys,tm,name+'_top',M[topmat],to); g=tp.data; rr=rest[np.where(tm)[0]]; N=np.empty(len(g.vertices)*3); g.vertices.foreach_get('normal',N); N=N.reshape(-1,3)
        xx,zz=np.abs(rr[:,0]),rr[:,2]; el=np.exp(-((zz-1.14)/.085)**2)*(xx>.2); wa=np.exp(-((zz-.93)/.10)**2)*(xx<.21); ap=np.exp(-(((xx-.16)/.06)**2+((zz-1.27)/.08)**2)); set_co(g,get_co(g)+N*(folds(get_co(g),rr,.0098,seed+3)*(.4+1.2*el+1.*wa+.8*ap))[:,None])
        so=tp.modifiers.new('so','SOLIDIFY'); so.thickness=.014; so.offset=-1
        ex=[tp]; cm=bone_mat(ro,'chest'); sm=bone_mat(ro,'spine'); nm=bone_mat(ro,'neck')
        def tr(m,p): return m@Vector(p)
        if top=='hoodie':
            # hætte liggende på ryggen + krave
            if not hood:
                pts=[];rad=[]
                for i in range(25):
                    a=math.pi*(-.60+2.2*i/24); f=max(0,math.sin(a)); pts.append(tr(cm,(.094*math.cos(a)*(1+.10*f),.012+.078*math.sin(a)*(1+.40*f)-.004,1.452+.020*(-math.sin(a))-.030*f))); rad.append(.55+.75*f)
                ex.append(curve(name+'_hoodroll',pts,.030,M[topmat],radii=rad))
                bag=uvs(name+'_bag',.1,M[topmat],seg=24,rings=16); bag.matrix_world=cm@Matrix.Translation((0,.115,1.385))@Matrix.Rotation(R(-16),4,'X')@Matrix.Diagonal((1.12,.42,.80,1)); ex.append(bag)
            # lomme
            pk=uvs(name+'_pk',.1,M[topmat],seg=24,rings=12); pk.matrix_world=sm@Matrix.Translation((0,-.118,.985))@Matrix.Rotation(R(4),4,'X')@Matrix.Diagonal((1.02,.30,.62,1)); ex.append(pk)
            for sx,sd in ((1,'L'),(-1,'R')):
                fm=bone_mat(ro,'fa.'+sd); p0=Vector((J['wr'][0]*sx,J['wr'][1],J['wr'][2]+.03)); d=(Vector((J['wr'][0]*sx,J['wr'][1],J['wr'][2]))-Vector((J['el'][0]*sx,J['el'][1],J['el'][2]))).normalized()
                cf=torus(name+'_cuff',.040,.013,M[topmat],n=24,k=10); cf.matrix_world=fm@Matrix.Translation(p0)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((1,1,2.0,1)); ex.append(cf)
            hem=torus(name+'_hem',.140,.017,M[topmat],n=40,k=10); hem.matrix_world=bone_mat(ro,'hips')@Matrix.Translation((0,-.014,.838))@Matrix.Diagonal((1.10,.96,1.7,1)); ex.append(hem)
        if top=='puffer':
            for i,zz_ in enumerate((.90,.985,1.07,1.155,1.24,1.32)):
                t=torus(name+'_pf',.150+.012*math.sin(i*1.1),.044,M[topmat],n=36,k=12); mm=bone_mat(ro,'spine' if zz_<1.15 else 'chest'); t.matrix_world=mm@Matrix.Translation((0,-.012,zz_))@Matrix.Diagonal((1.06+.10*(zz_>1.2),.86,1.05,1)); ex.append(t)
            for sx,sd in ((1,'L'),(-1,'R')):
                for bn,a,c,rs in (('ua.',J['sh'],J['el'],(.070,.066,.060)),('fa.',J['el'],J['wr'],(.056,.052,.046))):
                    A=Vector((a[0]*sx,a[1],a[2])); C=Vector((c[0]*sx,c[1],c[2])); d=(C-A).normalized(); mm=bone_mat(ro,bn+sd)
                    for q,rq in enumerate(rs):
                        t=torus(name+'_pf',rq*.62,rq*.60,M[topmat],n=24,k=10); t.matrix_world=mm@Matrix.Translation(A.lerp(C,(q+.5)/3))@d.to_track_quat('Z','Y').to_matrix().to_4x4(); ex.append(t)
            cl=torus(name+'_col',.082,.026,M[topmat],n=30,k=12); cl.matrix_world=cm@Matrix.Translation((0,.006,1.452))@Matrix.Rotation(R(8),4,'X')@Matrix.Diagonal((1.,1.02,1.7,1)); ex.append(cl)
        if top=='tee':
            cl=torus(name+'_col',.078,.010,M[topmat],n=30,k=10); cl.matrix_world=cm@Matrix.Translation((0,.004,1.436))@Matrix.Rotation(R(12),4,'X'); ex.append(cl)
        J_=join_mesh(ex,name+'_top',M[topmat]); 
        for o in ex: bpy.data.objects.remove(o)
        remesh(J_,vox,3 if top!='puffer' else 2,.4); parts.append(J_); s.top=J_
        if top=='hoodie':   # snore
            for sx in (-1,1):
                a=tr(cm,(.030*sx,-.112,1.425)); c=tr(cm,(.036*sx,-.150,1.29)); parts.append(curve(name+'_cord',[a,a.lerp(c,.35)+Vector((0,-.012,0)),a.lerp(c,.7)+Vector((0,-.006,0)),c],.0042,M['light']))
        # sko
        for sx,sd in ((1,'L'),(-1,'R')):
            parts+=s.shoe(bone_mat(ro,'ft.'+sd),sx,M[shoemat],M['light'],name)
        # hals (hud) under hovedet
        nk=(z>1.40)&(z<1.52)&(x<.09); parts.append(region(rest,co,polys,nk,name+'_neck',M['skin'],.0))
        s.parts=parts
        for o in parts: o.parent=s.root; o.matrix_parent_inverse=Matrix()
        # hoved
        s.head=None
        if head is not None:
            hm_=bone_mat(ro,'neck')@Matrix.Translation((0,.004,1.462)); s.head=head; head.root.parent=s.root; head.root.matrix_parent_inverse=Matrix(); head.root.matrix_basis=hm_@Matrix.Diagonal((1.02,1.02,1.02,1))
            head.root.rotation_mode='XYZ'
            if hood: s.hoodup(M[topmat],hm_,name)
        s.root.scale=(scale,)*3
        for o in (b,): bpy.data.objects.remove(o)
        s.bones={n:bone_mat(ro,n).copy() for n in [bb.name for bb in ro.data.bones]}; bpy.data.objects.remove(ro)
    def hoodup(s,mat,hm,name):
        """hætte over hovedet: skal med åbning foran, lukker under hagen og går ned i halsudskæringen"""
        V=[];F=[];n=44;m=26;e=9; rim=[[],[]]
        def ring(cx,cy,cz,rx,ry,op,peak=0):
            for j in range(n+1):
                a=-math.pi/2+math.pi*2*(op/2+(1-op)*j/n); V.append((cx+rx*math.cos(a),cy+ry*math.sin(a)+peak*max(0,math.sin(a)),cz+peak*.5*max(0,math.sin(a)))); 
                if j==0: rim[0].append(V[-1])
                if j==n: rim[1].append(V[-1])
        for i in range(m+1):
            v=i/m; ph=math.pi*(.035+.72*v); op=.245+.045*math.sin(math.pi*min(1,v*1.05)); ring(0,-.022+.030*math.sin(ph)-.012*v,.178+.192*math.cos(ph),.152*math.sin(ph),.176*math.sin(ph),op,.02*math.exp(-((v-.25)/.25)**2))
        z0=.178+.192*math.cos(math.pi*.755); r0=(.152*math.sin(math.pi*.755),.176*math.sin(math.pi*.755))
        for i in range(1,e+1):
            u=i/e; w=u*u*(3-2*u); ring(0,-.034+.030*math.sin(math.pi*.755)*(1-w)+.020*w,z0+(-.055-z0)*u,r0[0]+(.150-r0[0])*w,r0[1]+(.135-r0[1])*w,.265*(1-min(1,u*1.35))**1.3+.004)
        for i in range(m+e):
            for j in range(n): q=i*(n+1)+j; F.append((q,q+1,q+n+2,q+n+1))
        o=mesh(name+'_hood',V,F,mat,True); co=get_co(o.data)
        N=np.empty(len(co)*3); o.data.vertices.foreach_get('normal',N); N=N.reshape(-1,3); fo=np.array([(1-abs(mnoise.noise(Vector((c[0]*9,c[1]*9,c[2]*16))))*2.6)*.0045 for c in co]); set_co(o.data,co+N*fo[:,None])
        so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.015; so.offset=1; ss=o.modifiers.new('s','SUBSURF'); ss.levels=ss.render_levels=1
        co=get_co(o.data).reshape(-1,3); L=[tuple(co[i*(n+1)]) for i in range(m+e+1)]; R_=[tuple(co[i*(n+1)+n]) for i in range(m+e+1)]; k=m+e-3
        edge=curve(name+'_rim',L[:k][::-1]+R_[:k],.0115,mat)
        for x in (o,edge): x.parent=s.head.root; x.matrix_parent_inverse=Matrix(); s.head.parts.append(x)
        return o
    def shoe(s,fm,sx,mat,sole,name):
        """chunky sneaker (ingen logo): lukket form fra tværsnit"""
        cx=.101*sx; Y=np.linspace(.085,-.185,22); V=[];F=[];n=20
        prof=[]
        for i,yy in enumerate(Y):
            u=i/(len(Y)-1); w=.046+.012*math.sin(math.pi*min(1,u*1.05))-.004*(1-u); h=.118*(1-u)**.9+.052 if u>.18 else .125; h=.060+.075*max(0,1-((u-.16)/.62)) if u>.16 else .135
            tip=math.sqrt(max(0,1-((u-.80)/.20)**2)) if u>.80 else 1; hee=math.sqrt(max(.05,1-((.07-u)/.07)**2)) if u<.07 else 1; prof.append((cx+sx*.010*u*1.4,yy,w*tip*hee,h*(.35+.65*tip)*(.9+.1*hee)))
        for (x,yy,w,h) in prof:
            for j in range(n):
                a=2*math.pi*j/n; c,sn=math.cos(a),math.sin(a); px=x+w*np.sign(c)*abs(c)**.75; pz=.028+(h-.028)*(.5+.5*np.sign(sn)*abs(sn)**.8); V.append(fm@Vector((px,yy,pz)))
        k=len(prof)
        for i in range(k-1):
            for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        F.append(tuple(range(n))); F.append(tuple((k-1)*n+j for j in range(n))[::-1]); up=mesh(name+'_shoe',V,F,mat,True)
        V=[];F=[]
        for (x,yy,w,h) in prof:
            for j in range(12):
                a=2*math.pi*j/12; c,sn=math.cos(a),math.sin(a); V.append(fm@Vector((x+(w+.007)*np.sign(c)*abs(c)**.5,yy-.004,.019+.019*np.sign(sn)*abs(sn)**.45)))
        for i in range(k-1):
            for j in range(12): F.append((i*12+j,i*12+(j+1)%12,(i+1)*12+(j+1)%12,(i+1)*12+j))
        F.append(tuple(range(12))); F.append(tuple((k-1)*12+j for j in range(12))[::-1]); so=mesh(name+'_sole',V,F,sole,True)
        L=[]
        for q in range(4):
            u=.30+.10*q; yy=.085-.27*u; h=.060+.075*max(0,1-((u-.16)/.62)); a=[fm@Vector((cx+sx*.012*u+.030*math.cos(math.pi*t/6),yy-.012*math.sin(math.pi*t/6),h-.008+.012*math.sin(math.pi*t/6))) for t in range(7)]; L.append(curve(name+'_lace',a,.0036,sole))
        return [up,so]+L
if __name__=='__main__':
    sc=reset(); M=std_mats()
    ps=[]
    for i,(po,tp,tm,hd) in enumerate([('stand','hoodie','cloth',0),('pockets','hoodie','light',1),('arms_crossed','puffer','dark',2),('chin','tee','light',3)]):
        H=Head(M,mood=['sad','hard','serious','grin'][i],age=[0,.5,1,.6][i],name=f'h{i}')
        if hd==0: H.cap(M['dark']); H.dreads(M['hair'],rings=M['gold'])
        if hd==2: H.beanie(M['light'])
        if hd==3: H.dreads(M['hair'],top=True,length=(.10,.16),zroot=.27)
        p=Person(M,po,tp,tm,head=H,hood=(hd==1),name=f'p{i}',seed=i*2+1); p.root.location=((i-1.5)*.85,0,0); p.root.rotation_euler=(0,0,R([14,0,-8,-16][i])); ps.append(p)
    fl=mesh('fl',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],plaster('fl',.6))
    area('k',(-2.6,-3.6,3.6),(0,0,1),260,1.6); area('r',(3.4,2.2,2.6),(0,0,1.1),160,1.); world(sc,s=.6)
    setup_render(sc,1700,1000,10); camera(sc,(0,-6.2,1.25),(0,0,.92),lens=68).data.sensor_fit='HORIZONTAL'
    shot(sc,'test/people.jpg')
