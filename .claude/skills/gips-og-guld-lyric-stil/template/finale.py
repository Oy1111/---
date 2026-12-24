"""Finalen (47,95–55,05): DROP, alt lys på. Fra guldvedhæng til hele modellen: vennerne er tilbage i guld, 'From The' som guldskilt på taget af HOOD."""
from film import *
V=Vector
ROW={'ace_stand':(-1.52,-8.15,-8),'jay_relax':(-.80,-8.62,7),'hero_boss':(0.,-9.05,0),'twi_relax':(.83,-8.62,-7),'cuz_stand':(1.56,-8.15,9)}
GOLD=('jay_relax','twi_relax')
B0=lambda n:BEAT0+P0*n      # n=128 -> 48,09
SIGN=(B0(133),B0(134))      # 49,95 og 50,33
def pls(t,ts,d=8.): return max([math.exp(-d*(t-x)) for x in ts if t>=x-.001] or [0.])
def sign(ctx):
    M=ctx.M; f=bpy.data.fonts.load(os.path.abspath('fonts/playball.ttf')); out=[]; g=M['sgold']=gold('sgold',.17,bump=.10); em=g.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; g.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.56,.15,1); X=[]
    for w in('From','The'):
        c=bpy.data.curves.new('sg','FONT'); c.body=w; c.font=f; c.size=4.6; c.extrude=.19; c.bevel_depth=.045; c.bevel_resolution=2; c.resolution_u=8; o=link(bpy.data.objects.new('sg',c)); bpy.context.view_layer.update(); me=apply_all(o); bpy.data.objects.remove(o); q=get_co(me); X.append((me,q.min(0),q.max(0)))
    gap=1.05; W=sum(b[0]-a[0] for _,a,b in X)+gap; x=-W/2; base=10.55; TW=SIGN+(); WT=(53.62,53.80)
    for i,(me,a,b) in enumerate(X):
        cx=x+(b[0]-a[0])/2; q=get_co(me); q[:,0]-=(a[0]+b[0])/2; set_co(me,q); r=empty(f'sgn{i}',(cx,-.35,base)); o=link(bpy.data.objects.new(f'sgo{i}',me)); me.materials.clear(); me.materials.append(g); o.rotation_euler=(R(90),0,0); o.parent=r; me.polygons.foreach_set('use_smooth',[False]*len(me.polygons))
        s=MB(); w_=b[0]-a[0]
        for k in range(5): xx=-w_/2+.25+(w_-.5)*k/4; s.box(xx-.045,.30,-2.2,xx+.045,.39,1.5)
        s.box(-w_/2,.26,-.10,w_/2,.36,.02); s.box(-w_/2,.26,1.05,w_/2,.36,1.17); q=s.obj('stativ',[M['iron']]); q.parent=r
        def sf(t,t0=TW[i],tw=WT[i],cx=cx):
            u=lin(t,t0-.16,t0+.02); a_=max(0,t-t0-.02); z=-9.5*(1-u**1.7) if u<1 else .55*math.exp(-11*a_)*math.sin(min(1,a_/.10)*math.pi); k=1+.16*pls(t,[tw],7); return dict(loc=(cx,-.35-.5*pls(t,[tw],7),base+z),rot=(0,R(2.2)*math.exp(-8*a_)*math.sin(a_*30)*(u>=1),0),scale=(k,k,k))
        bake(ctx,r,sf); show(ctx,r,[(TW[i]-.18,99)]); x+=w_+gap; out.append(r)
    ctx.fx.append(lambda t:setattr(em,'default_value',.05+.35*pls(t,[SIGN[0],SIGN[1]],6)+.62*pls(t,[53.62,53.80,53.94],4.5)+.06*pls(t,beats(50,55),7))); return out
def crew_final(ctx):
    M=ctx.M; ge=M['vgold']=gold('vgold',.30,col=(.80,.47,.125),bump=.30,scale=1.6); ctx.crewF={}
    for n,(x,y,a) in ROW.items():
        r,o=fig(ctx,n,(x,y,0),R(a)); h=headof(o); hb=h.rotation_euler.copy(); z0=height(ctx,x,y)-.015; ctx.crewF[n]=(r,o); ph=(x*2.3)%1
        if n in GOLD:
            for q in figs.collect(r):
                if q.data and hasattr(q.data,'materials') and '_eye' not in q.name:
                    for i in range(len(q.data.materials)): q.data.materials[i]=ge
        def body(t,x=x,y=y,a=a,z0=z0,n=n):
            hop=.085*abs(math.sin(math.pi*(t-BEAT0)/P0))**.8*(1 if t<50.2 else .7); j=0
            for (tb,v) in((52.30,.22),(53.94,.42)):
                b=(t-tb)/.42
                if 0<b<1: j=max(j,v*4*b*(1-b))
            return dict(loc=(x,y,z0+max(hop*.35,j)),rot=(0,R(1.8)*math.sin(math.pi*(t-BEAT0)/P0+x),R(a)+R(2.)*math.sin(t*1.2+x)))
        bake(ctx,r,body,2)
        def hd(t,hb=hb,n=n,ph=ph,x=x):
            rx=-7+nod(t,5.,0,1)*(1 if t<50.4 else .7); rz=0
            if n=='hero_boss': rz=keys(t,[(48.4,0),(48.62,-15),(48.95,-13),(49.12,14),(49.44,12),(49.54,0),(51,0)]); rx+=keys(t,[(48.0,0),(49.48,0),(49.55,9),(49.85,0),(51,0)])
            else: rz=keys(t,[(48.4,0),(48.7,R(0)-x*12),(49.5,-x*12),(49.7,0)])
            return dict(rot=(hb.x+R(rx),hb.y+R(3*math.sin(math.pi*(t-BEAT0)/P0+x)),hb.z+R(rz)))
        bake(ctx,h,hd,2)
def scene_final(a,b):
    ctx=Ctx(a,b); eye_mat(ctx.M); M=ctx.M; ctx.S=build(M,ctx.sc); ctx.mud=Mud(ctx.S['mud']); B=MB(); B.box(-140,-160,-.75,140,160,-.70); B.obj('table',[M['studio']])
    A_giant(ctx); E_letters(ctx); G_cracks(ctx); crew_final(ctx); sign(ctx)
    # rolig, mat gade under outro-teksten: tørre pytter og ingen hvid bil i vejen
    me=ctx.S['mud'].data; n=len(me.vertices); co=np.empty(n*3,np.float32); me.vertices.foreach_get('co',co); yy=co.reshape(-1,3)[:,1]; wt=np.empty(n,np.float32); me.attributes['wet'].data.foreach_get('value',wt); me.attributes['wet'].data.foreach_set('value',wt*np.clip((yy+15.5)/4.5,0,1).astype(np.float32)); [setattr(q.location,'y',-66.) for q in bpy.data.objects if q.name.startswith('car') and q.type=='EMPTY' and q.parent is None and q.location.x<0 and q.location.y<-10]; [setattr(q.location,'y',-32.6) for q in bpy.data.objects if q.name.startswith('car') and q.type=='EMPTY' and q.parent is None and q.location.x>0 and q.location.y<-10]
    HB=[52.30,53.94]
    for i,L in enumerate(ctx.S['letters']):
        x=L.location.x
        def f(t,i=i,x=x):
            k=.020*pls(t,beats(48,55)[i%2::2],8)+.055*pls(t,[52.30],6)*(1 if i%2 else .6)+.05*pls(t,[48.09],7); j=0; T=53.94+.03*i; q=(t-T)/.40
            if 0<q<1: j=1.05*4*q*(1-q)
            s=math.exp(-9*max(0,t-T-.40))*math.sin(max(0,t-T-.40)*30)*(t>T+.40); w=pls(t,[52.49],5)*R(2.4)*(-1)**i*math.cos(max(0,t-52.49)*18)
            return dict(loc=(x,0,j),rot=(0,R(1.3)*s+w,0),scale=(1-k*.35,1,1+k))
        bake(ctx,L,f)
    # guldstøv der daler + ring i mudderet på PERSONAL
    r=np.random.default_rng(4); n=1500; PQ=np.stack([r.uniform(-11,11,n),r.uniform(-15,6,n),r.uniform(.2,24,n)],1); vz=r.uniform(.5,1.3,n); rad=r.uniform(.010,.034,n); ph=r.uniform(0,6.283,(n,2)); go=points('gstoev',n,M['gold'])
    def gs(t):
        P=PQ.copy(); P[:,2]=(PQ[:,2]-vz*(t-48))%24+.05; P[:,0]+=.35*np.sin(t*1.3+ph[:,0]); P[:,1]+=.35*np.sin(t*1.1+ph[:,1]); k=lin(t,48.05,48.35); d=np.hypot(P[:,0]-ctx.sc.camera.matrix_world.translation.x,P[:,1]-ctx.sc.camera.matrix_world.translation.y); setpts(go,P,rad*k*(d>2.2))
    ctx.fx.append(gs)
    def mud(t,d):
        w=ring(t,d,49.52,.12,3.4,.8,1.7); w2=ring(t,d,48.09,.10,4.0,.8,1.4); z=None
        for q in(w,w2):
            if q is not None: z=q if z is None else z+q
        return z
    ctx.mud.add(0.,-9.05,6.4,mud)
    b_=Burst('fb',700,M['gold'],48.08,(0,-6.2,.1),4.6,8.6,(.010,.040),seed=5,area=(2.4,.5)); ctx.fx.append(b_.at); b2=Burst('fb2',900,M['gold'],53.92,(0,-1.2,.2),5.0,13.,(.018,.075),seed=6,area=(5.5,.4)); ctx.fx.append(b2.at)
    lights(ctx); cam_final(ctx); ctx.fx.append(ctx.mud.at); return ctx
def cam_final(ctx):
    K=[]
    def k(t,p,g,l=50,ro=0,f=1.2,fo=None,sh=.05): K.append((t,tuple(p),tuple(g),l,ro,f,fo,sh))
    ctx.sc.frame_set(round(48.08*FPS)+1); bpy.context.view_layer.update(); o=ctx.crewF['hero_boss'][1]; pe=[x for q,x in o.items() if q.startswith('house') or q.startswith('hbody') or 'pend' in q]; c=[]
    for x in figs.collect(ctx.crewF['hero_boss'][0]):
        if x.type=='MESH' and any(q in x.name for q in('house','hbody','pend')): m=get_co(apply_all(x)); c.append((m.min(0),m.max(0)))
    p=V(((min(a[0] for a,b in c)+max(b[0] for a,b in c))/2,min(a[1] for a,b in c),(min(a[2] for a,b in c)+max(b[2] for a,b in c))/2)) if c else V((0,-9.3,1.2)); ctx.pend=p
    k(47.9,p+V((0,-.115,0)),p,40,0,2.,.11,0); k(48.09,p+V((0,-.13,0)),p,40,0,2.,.125,0); k(48.20,p+V((.02,-.34,.05)),p+V((0,0,.03)),40,-4,1.6,.33,.02); k(48.46,V((.10,-11.7,1.52)),V((0,-9.0,1.52)),42,0,1.6,2.6,.10); k(48.95,V((-.05,-12.9,1.36)),V((0,-8.8,1.56)),38,0,2.,3.9,.12); k(49.55,V((-.25,-13.6,1.20)),V((0,-8.6,1.66)),36,0,2.4,4.7,.12)
    k(50.30,V((-.1,-33.5,10.4)),V((0,-2.,6.7)),30,0,5.,30,-.02); k(51.1,V((.2,-46.5,15.6)),V((0,1.,6.9)),34.5,0,6.,46,-.055); k(53.2,V((.5,-49.,16.4)),V((0,1.,7.0)),36,0,6.,48,-.058); k(55.2,V((.7,-51.,17.)),V((0,1.,7.1)),36.8,0,6.,50,-.060)
    ctx.K=K; ctx.cam=Cam(ctx,K,seed=5); return ctx.cam
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[2:]]; q=time.time(); ctx=scene_final(47.95,55.05); sc=ctx.sc; W,H,spp=[int(x) for x in sys.argv[1].split('x')]; setup_render(sc,W,H,spp); sc.cycles.use_light_tree=False; sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.5; print('BUILD',round(time.time()-q,1),'vedhæng',tuple(round(x,3) for x in ctx.pend),flush=True)
    for t in ts:
        f=round(t*FPS); sc.frame_set(f+1); [fx(f/FPS) for fx in ctx.fx]; bpy.context.view_layer.update(); shot(sc,f'test/s_{t:05.2f}.jpg')
