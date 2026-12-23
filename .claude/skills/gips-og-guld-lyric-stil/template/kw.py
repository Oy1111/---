"""Nøgleord som 3D-bogstaver: knust gips/ler samlet med guld (kintsugi). Forrenderes med alfa.
   kw.py ORD:TONE [ORD:TONE ...]   -> kw/ORD_TONE/iNN.png (ind, 14 frames, ordtid = frame 3) og oNN.png (ud, 9 frames) + meta.json"""
import sys,json
from core import *
from block import glyph,solid
import shapely.geometry as sg, shapely.ops as so
V=Vector; NI,NO,T0=12,8,3; DEP=.30
import warnings; warnings.filterwarnings('ignore'); so_t=so.transform
def nz(x,y,s,sd): return mnoise.noise(Vector((x*s+sd*7.1,y*s-sd*3.3,sd*1.7)))
def letters2d(word,track=.030):
    cap=max(p[1] for c in glyph('H')[0] for p in c); x=0; out=[]
    for ch in word:
        C,adv,_=glyph(ch); P=None
        for c in sorted(C,key=lambda c:-abs(sg.Polygon(c).area)):
            q=sg.Polygon([(p[0]/cap,p[1]/cap) for p in c]).buffer(0); P=q if P is None else P.symmetric_difference(q)
        a=P.bounds; P=so_t(lambda X,Y,z=None:(np.asarray(X)-a[0]+x,np.asarray(Y)),P); out.append((ch,P)); x+=a[2]-a[0]+track+(.045 if ch in "'" else .025)
    W=max(p.bounds[2] for _,p in out); return [(c,so_t(lambda X,Y,z=None:(np.asarray(X)-W/2,np.asarray(Y)-.5),p)) for c,p in out],W
def cells(W,seed,step=.34):
    r=np.random.default_rng(seed); nx=max(3,round((W+.3)/step)); P=[]
    for i in range(nx):
        for j in range(3): P.append((-W/2-.15+(W+.3)*(i+.5+r.uniform(-.42,.42))/nx,-.62+1.24*(j+.5+r.uniform(-.42,.42))/3))
    vor=so.voronoi_diagram(sg.MultiPoint(P),envelope=sg.box(-W/2-1,-1.4,W/2+1,1.4)); out=[]
    def wp(X,Y,z=None):
        X=np.atleast_1d(np.asarray(X,float)); Y=np.atleast_1d(np.asarray(Y,float)); d=np.array([(.085*nz(x,y,2.4,seed)+.022*nz(x,y,9,seed+3),.085*nz(x,y,2.4,seed+9)+.022*nz(x,y,9,seed+5)) for x,y in zip(X,Y)]); return X+d[:,0],Y+d[:,1]
    for g in vor.geoms: out.append(so_t(wp,g.intersection(sg.box(-W/2-.6,-1.1,W/2+.6,1.1)).segmentize(.05)).buffer(0))
    return out
def polys(g): return [] if g.is_empty else [g] if g.geom_type=='Polygon' else [p for q in g.geoms for p in polys(q)] if hasattr(g,'geoms') else []
def lines(g): return [] if g.is_empty else [g] if g.geom_type=='LineString' else [p for q in g.geoms for p in lines(q)] if hasattr(g,'geoms') else []
GOLDW={'KING','VON'}; DRIP={'TEARS':'gold','BLOOD':'gold','MUD':'self'}
def build(word,tone,seed):
    ctx=Ctx(-T0/FPS-.1,(NI+NO+3)/FPS); sc=ctx.sc; L,W=letters2d(word); isg=tone=='gold'
    body=gold('kwg',.33,col=(.70,.355,.055),bump=.30,scale=1.) if isg else (plaster('kwp',.80,.10,1.6,.45,.85,.30) if tone=='light' else clay('kwc',.030,.40,.32,.55)); seam=gold('kws',.20,bump=.10,scale=1.); core=gold('kwk',.26,bump=.10,scale=1.); g_=core.node_tree.nodes['Principled BSDF']
    root=empty('root',(0,0,0)); CL=cells(W,seed); S=[]; r=np.random.default_rng(seed+100)
    for li,(ch,P) in enumerate(L):
        lr=empty(f'l{li}',((P.bounds[0]+P.bounds[2])/2,0,0)); lr.parent=root; cx=lr.location.x; mat=core if word=='ZONE' and ch=='O' else body
        q=P.buffer(-.016)
        for k,pp in enumerate(polys(q)):
            o=solid('core',[list(pp.exterior.coords)[:-1]]+[list(h.coords)[:-1] for h in pp.interiors],1.,(-cx,0),DEP-.07,core,bevel=.010,seg=1); o.location=(0,.022,0); o.parent=lr; o.name='core'; S.append(('core',o,li,None))
        for c in CL:
            for pp in polys(c.intersection(P)):
                pp=pp.buffer(-.0055,join_style=2)
                for p2 in polys(pp):
                    if p2.area<.0022 or p2.buffer(-.012).is_empty: continue
                    p2=p2.simplify(.0025); c0=p2.representative_point(); o=solid('sh',[list(p2.exterior.coords)[:-1]]+[list(h.coords)[:-1] for h in p2.interiors],1.,(-c0.x,-c0.y),DEP,mat,bevel=.013,seg=2)
                    if hasattr(o.data,'shade_smooth'): pass
                    o.parent=lr; S.append(('shard',o,li,(c0.x-cx,c0.y,c0.x)))
        U=so.unary_union([c.exterior for c in CL]).intersection(P.buffer(-.010)); U=so.linemerge(U) if U.geom_type!='LineString' else U
        for k,ln in enumerate(lines(U)):
            if ln.length<.05: continue
            n=max(4,int(ln.length/.022)); pts=[ln.interpolate(i/(n-1),normalized=True) for i in range(n)]
            if abs(pts[0].x)+abs(pts[0].y)>abs(pts[-1].x)+abs(pts[-1].y): pts=pts[::-1]
            d=math.hypot(pts[0].x/max(W/2,.5),pts[0].y)/1.4; ck=Crack([(p.x-cx,-.0005,p.y) for p in pts],.0112 if tone=='dark' or isg else .0100,seam,.010+.11*d,.10+.13*d,seed=k+li*9,taper=False,name='seam'); ck.o.parent=lr; ctx.fx.append(ck.at); S.append(('seam',ck.o,li,None))
        if word in DRIP:
            for k in range(2 if ch!='I' else 1):
                b=P.bounds; xs=[b[0]+(b[2]-b[0])*(.2+.6*r.random()) for _ in range(8)]; xs=[x for x in xs if P.contains(sg.Point(x,b[1]+.04))]
                if not xs: continue
                x=xs[0]; ln=r.uniform(.16,.42); n=14; pts=[(x-cx+.004*math.sin(i),-.006,b[1]+.10-(ln+.10)*i/(n-1)) for i in range(n)]; rad=[1.0+.25*math.sin(i*1.3)-.45*math.sin(math.pi*i/(n-1)*.8)+(.9 if i>=n-2 else 0) for i in range(n)]
                o=curve('drip',pts,.021,seam if DRIP[word]=='gold' else body,radii=rad,res=3,poly=False); o.data.bevel_factor_mapping_end='SPLINE'; o.parent=lr; a_=r.uniform(.04,.12); ctx.fx.append(lambda t,o=o,a_=a_:(setattr(o.data,'bevel_factor_end',max(.001,1-(1-lin(t,a_,a_+.42))**2.)),setattr(o,'hide_render',t<a_))); S.append(('drip',o,li,None))
    TX=NI/FPS-T0/FPS+.0      # ud-animation starter her (frame NI)
    XT=lambda t:t-(NI-T0)/FPS
    for li in range(len(L)):
        lr=[o for o in bpy.data.objects if o.name==f'l{li}'][0]; ch=L[li][0]
        def lf(t,li=li,ch=ch,x0=lr.location.x):
            rz=0
            if word=='TOP' and ch=='O': a=max(0,t); rz=2*math.pi*3*(1-math.exp(-5.2*a))/(1-math.exp(-5.2*.42)) if t<.42 else 2*math.pi*3
            return dict(loc=(x0,0,0),rot=(0,0,rz))
        bake(ctx,lr,lf)
    def rt(t):
        rz=0; z=0; s=1+.10*math.exp(-16*max(0,t))*(t>=0)
        if word=='BACK': u=lin(t,-.10,.13); rz=math.pi*(1-outback(u,1.5))
        if word in('RAISED','MUD'): u=lin(t,-.12,.06); z=-1.15*(1-outback(u,1.4))
        return dict(loc=(0,0,z),rot=(0,0,rz),scale=(s,s,s))
    bake(ctx,root,rt)
    for kind,o,li,c in S:
        if kind=='core':
            bake(ctx,o,lambda t:dict(scale=(1,1,1) if XT(t)<-.001 else (.001,)*3)); show(ctx,o,[(-.045 if word not in('BACK','RAISED','MUD') else -.13,(NI-T0)/FPS)],False); continue
        if kind in('seam','drip'):
            if kind=='seam': show(ctx,o,[(0.,(NI-T0)/FPS)],False)
            else: ctx.fx.append(lambda t,o=o:setattr(o,'hide_render',True) if XT(t)>=-.001 else None)
            continue
        lx,ly,gx=c; v=r.normal(0,1,3); rr=r.normal(0,1,3); dl=r.uniform(0,.07); sg_=1 if ly>=0 else -1
        def sf(t,lx=lx,ly=ly,gx=gx,v=v,rr=rr,dl=dl,sg_=sg_):
            u=lin(t,-.105,.012); e=(1-u)**1.9; D=np.array([gx*.42+v[0]*.22,-1.1-abs(v[1])*.8,ly*.7+v[2]*.25]); k=1.15
            if word=="TRAPPIN'": D=np.array([0,0,sg_*.95]); k=0
            if word=='COUSIN': D=np.array([(1 if gx>0 else -1)*1.05,0,0]); k=0
            if word in('BACK','RAISED','MUD'): D=np.zeros(3); k=0
            p=np.array([lx,0,ly])+D*e; a=rr*k*e; sc_=1.; x=XT(t)-dl*(word!='LOST')
            if x>0:
                if word=='LOST': q=x*(1+abs(v[0])*.4); p=p+np.array([.9*q+.25*v[0]*q,-.3*q,.9*q*q+.5*q*abs(v[2])]); a=a+rr*3*q; sc_=max(.001,1-q*2.7)
                else: p=p+np.array([(gx*.7+v[0]*.45)*x,-(.4+abs(v[1])*.7)*x,(.55+.5*v[2])*x-11.*x*x]); a=a+rr*4.2*x
            return dict(loc=tuple(p),rot=tuple(a),scale=(sc_,)*3)
        bake(ctx,o,sf); show(ctx,o,[(-.09 if word not in('BACK','RAISED','MUD') else -.13,99)],False)
    if word!='LOST':
        n=420; P0=np.array([[q.x,-.01,q.y] for q in [p for _,P in L for p in [sg.Point(*xy) for xy in zip(r.uniform(P.bounds[0],P.bounds[2],90),r.uniform(-.5,.5,90))] if P.contains(p)][:n]]); n=len(P0); go=points('kwd',n,seam); vv=np.stack([P0[:,0]*.7+r.normal(0,.8,n),-r.uniform(.2,1.6,n),r.uniform(-.2,1.9,n)],1); ra=r.uniform(.004,.013,n)
        def gd(t):
            x=XT(t)
            if x<0: setpts(go,np.full((n,3),(0,0,-50.)),ra); return
            Q=P0+vv*x; Q[:,2]-=5.5*x*x; setpts(go,Q,ra*max(.05,1-x*2.2))
        ctx.fx.append(gd)
    # lys: samme bløde vinduesboks oppefra-venstre som i studiet
    area('k',(-3.6,-5.0,4.6),(0,0,0),430 if tone=='light' else 420 if isg else 760,2.2); area('rim',(3.8,1.2,3.6),(0,0,0),620,1.6); area('f',(3.0,-7.,-1.6),(0,0,0),70 if tone=='light' or isg else 170,3.); area('top',(0,-1.8,5.2),(0,0,.2),150,2.6,size_y=.7); world(sc,(.86,.86,.88),.42 if not isg else .20)
    MX,MT,MB_=.42,.42,.70; WW=W+2*MX; HH=1+MT+MB_; ppu=min(270.,775./W); rx,ry=int(round(WW*ppu/2)*2),int(round(HH*ppu/2)*2); D=15.; cz=(MT-MB_)/2
    cam=camera(sc,(-1.5,-D,1.55),(0,.0,0),lens=36*D/HH); cam.data.shift_y=(cz)/HH*(HH/max(HH,WW)) if False else 0
    setup_render(sc,rx,ry,10,3); sc.cycles.use_light_tree=False; sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.compression=30; sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.45
    cam.data.sensor_fit='VERTICAL'; cam.data.shift_y=cz/HH
    return ctx,dict(word=word,tone=tone,W=W,ppu=ppu,rx=rx,ry=ry,cap=ppu,ox=MX*ppu,top=MT*ppu,ni=NI,no=NO,t0=T0)
if __name__=='__main__':
    os.makedirs('kw',exist_ok=True); only=os.environ.get('KWF'); only=[int(x) for x in only.split(',')] if only else None
    for a in sys.argv[1:]:
        word,tone=a.split(':'); nm=word.replace("'","")+'_'+tone; d=f'kw/{nm}'; os.makedirs(d,exist_ok=True); q=time.time(); ctx,meta=build(word,tone,sum(map(ord,word))%97); json.dump(meta,open(f'{d}/meta.json','w')); sc=ctx.sc; print('BUILD',nm,round(time.time()-q,1),meta['rx'],meta['ry'],flush=True)
        for f in range(NI+NO):
            if only and f not in only: continue
            p=f'{d}/i{f:02d}.png' if f<NI else f'{d}/o{f-NI:02d}.png'
            if os.path.exists(p) and not only: continue
            t=(f-T0)/FPS; b=f<NI and word not in DRIP; sc.render.use_border=b; sc.render.use_crop_to_border=False; sc.render.border_min_x=0; sc.render.border_max_x=1; sc.render.border_max_y=1; sc.render.border_min_y=.17 if b else 0; sc.frame_set(f-T0+1); [fx(t) for fx in ctx.fx]; bpy.context.view_layer.update(); shot(sc,p)
        print('KLAR',nm,round(time.time()-q,1),flush=True)
