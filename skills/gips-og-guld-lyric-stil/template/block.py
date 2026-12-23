"""Nabolaget: gipsmodel med gård af mudder, to husrækker, HOOD som højhuse, kæmpen bagved."""
from kit import *
from kit import _bump
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
CX=8.6      # facadelinje i x
YF=-37.     # forreste kant
def glass_mat(name='glass'):
    """vindue: mørkt glas; tænder guld når 'cascade' > win-id (attribut pr. flade)"""
    m,nt,b=_newm(name); b.inputs['Base Color'].default_value=(.02,.02,.022,1); b.inputs['Roughness'].default_value=.12; b.inputs['Specular IOR Level'].default_value=.6
    at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='win'; v=nt.nodes.new('ShaderNodeValue'); v.name='cascade'; v.outputs[0].default_value=0.; e=nt.nodes.new('ShaderNodeValue'); e.name='power'; e.outputs[0].default_value=4.
    s=nt.nodes.new('ShaderNodeMath'); s.operation='SUBTRACT'; nt.links.new(v.outputs[0],s.inputs[0]); nt.links.new(at.outputs['Fac'],s.inputs[1])
    k=nt.nodes.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=22.; k.use_clamp=True; nt.links.new(s.outputs[0],k.inputs[0])
    # variation i styrke + gardin-gradient
    tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; nt.links.new(tc.outputs['Object'],n.inputs['Vector']); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=.25; mr.inputs['To Max'].default_value=1.35; nt.links.new(n.outputs[0],mr.inputs[0])
    a=nt.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY'; nt.links.new(k.outputs[0],a.inputs[0]); nt.links.new(e.outputs[0],a.inputs[1]); c=nt.nodes.new('ShaderNodeMath'); c.operation='MULTIPLY'; nt.links.new(a.outputs[0],c.inputs[0]); nt.links.new(mr.outputs[0],c.inputs[1])
    b.inputs['Emission Color'].default_value=(1,.49,.105,1); nt.links.new(c.outputs[0],b.inputs['Emission Strength']); return m
def _newm(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def brick(name='brick',col=.70,scale=1.):
    m=plaster(name,col,.10,.6,.30,.88,.30); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); 
    # brug (x+y, z) så alle lodrette sider får skifter
    sx=nt.nodes.new('ShaderNodeSeparateXYZ'); ad=nt.nodes.new('ShaderNodeMath'); cb=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); nt.links.new(sx.outputs[0],ad.inputs[0]); nt.links.new(sx.outputs[1],ad.inputs[1]); nt.links.new(ad.outputs[0],cb.inputs[0]); nt.links.new(sx.outputs[2],cb.inputs[1])
    t=nt.nodes.new('ShaderNodeTexBrick'); t.inputs['Scale'].default_value=2.3*scale; t.inputs['Mortar Size'].default_value=.025; t.inputs['Mortar Smooth'].default_value=.4; t.inputs['Color1'].default_value=(1,1,1,1); t.inputs['Color2'].default_value=(.82,.82,.82,1); t.inputs['Mortar'].default_value=(0,0,0,1); nt.links.new(cb.outputs[0],t.inputs['Vector'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.03; nt.links.new(t.outputs['Color'],bp.inputs['Height']); old=b.inputs['Normal'].links[0].from_socket; nt.links.new(old,bp.inputs['Normal']); nt.links.new(bp.outputs[0],b.inputs['Normal']); return m
def mud_mat(name='mud'):
    m,nt,b=_newm(name); at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='wet'
    tc=_bump(nt,b,[(5,.7,.6),(22,.55,.65),(90,.25,.7)],.75,.035)
    # bump slukkes i pytter
    r=nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=.50; r.inputs['To Max'].default_value=.035; nt.links.new(at.outputs['Fac'],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Roughness'])
    inv=nt.nodes.new('ShaderNodeMapRange'); inv.inputs['To Min'].default_value=.5; inv.inputs['To Max'].default_value=.012; nt.links.new(at.outputs['Fac'],inv.inputs[0])
    for n in nt.nodes:
        if n.type=='BUMP': nt.links.new(inv.outputs[0],n.inputs['Strength'])
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.3; n.inputs['Detail'].default_value=8; nt.links.new(tc.outputs['Object'],n.inputs['Vector']); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.32; cr.color_ramp.elements[1].position=.72; cr.color_ramp.elements[0].color=(.0125,.0118,.0112,1); cr.color_ramp.elements[1].color=(.050,.0475,.045,1); nt.links.new(n.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs['Base Color']); b.inputs['Specular IOR Level'].default_value=.55; return m
def mats():
    from heads import std_mats
    M=std_mats(); M.update(plaster=plaster('plaster',.70,.10,.7,.35,.86,.30),brick=brick(),trim=plaster('trim',.78,.06,1.2,.22,.8,.25),glass=glass_mat(),mud=mud_mat(),iron=clay('iron',.03,.5,.35),door=clay('door',.045,.5,.35),slab=plaster('slab',.52,.14,1.1,.5,.9,.3),studio=flat('studio',(.62,.62,.615),.9),bulb=flat('bulb',(.9,.8,.6),.3,(1,.62,.22),0.),paper=flat('paper',(.72,.71,.69),.8),vinyl=flat('vinyl',(.012,.012,.012),.25)); return M

def setwin(o,ids):
    a=o.data.attributes.new('win','FLOAT','FACE'); a.data.foreach_set('value',np.array(ids,dtype=np.float32))
class Bld(MB):
    """materialer: 0 mur 1 pynt 2 glas 3 dør 4 jern 5 flad gips"""
    def __init__(s,seed): super().__init__(); s.W=[]; s.rnd=random.Random(seed)
    def q(s,a,b,c,d,m=0,w=2.): s.quad(a,b,c,d,m); s._w(w)
    def bx(s,*a,**k): s.box(*a,**k); s._w(2.)
    def cy(s,*a,**k): s.cyl(*a,**k); s._w(2.)
    def _w(s,w):
        while len(s.W)<len(s.F): s.W.append(w)
    def hole(s,x0,z0,x1,z1,y,rec=.17,m=0):
        """karm-inderside + glas; y=facadeplan (mod -y)"""
        a=y; b=y+rec
        s.q((x0,a,z0),(x0,b,z0),(x0,b,z1),(x0,a,z1),1); s.q((x1,b,z0),(x1,a,z0),(x1,a,z1),(x1,b,z1),1); s.q((x0,b,z1),(x1,b,z1),(x1,a,z1),(x0,a,z1),1); s.q((x0,a,z0),(x1,a,z0),(x1,b,z0),(x0,b,z0),1)
    def window(s,x0,z0,x1,z1,y,wid=None,rec=.17,ac=False,fr=.045,arch=False,sill=True):
        s.hole(x0,z0,x1,z1,y,rec); b=y+rec; w=s.rnd.random() if wid is None else wid
        s.q((x0,b,z0),(x1,b,z0),(x1,b,z1),(x0,b,z1),2,w); zm=(z0+z1)/2; f=b-.045
        for bxs in ((x0,z0,x0+fr,z1),(x1-fr,z0,x1,z1),(x0,z0,x1,z0+fr),(x0,z1-fr,x1,z1),(x0,zm-fr*.5,x1,zm+fr*.5)): s.bx(bxs[0],f,bxs[1],bxs[2],b+.01,bxs[3],m=1)
        # gardin i nogle
        if s.rnd.random()<.55: h=s.rnd.uniform(.18,.5)*(z1-z0); s.bx(x0+fr,b-.012,z1-h,x1-fr,b-.004,z1-fr,m=5)
        if sill: s.bx(x0-.07,y-.075,z0-.085,x1+.07,y+.02,z0,m=1); s.bx(x0-.06,y-.045,z1,x1+.06,y+.02,z1+.13,m=1)
        if ac:
            xm=(x0+x1)/2; s.bx(xm-.24,y-.30,z0+.01,xm+.24,y+rec-.02,z0+.33,m=5)
            for k in range(5): s.bx(xm-.20,y-.312,z0+.05+k*.052,xm+.20,y-.30,z0+.074+k*.052,m=4)
def wall_grid(B,x0,x1,z0,z1,y,holes,m=0):
    """væg med huller: skær i gitter"""
    xs=sorted({x0,x1,*[h[0] for h in holes],*[h[2] for h in holes]}); zs=sorted({z0,z1,*[h[1] for h in holes],*[h[3] for h in holes]})
    for i in range(len(xs)-1):
        for j in range(len(zs)-1):
            cx,cz=(xs[i]+xs[i+1])/2,(zs[j]+zs[j+1])/2
            if any(h[0]<cx<h[2] and h[1]<cz<h[3] for h in holes): continue
            B.q((xs[i],y,zs[j]),(xs[i+1],y,zs[j]),(xs[i+1],y,zs[j+1]),(xs[i],y,zs[j+1]),m)
def fire_escape(B,x0,x1,z0,floors,fh,y):
    for f in range(floors):
        z=z0+f*fh; B.bx(x0,y-.95,z-.05,x1,y-.02,z,m=4)
        for k in range(int((x1-x0)/.17)+1): xx=x0+k*.17; B.bx(xx,y-.95,z,xx+.018,y-.93,z+.72,m=4)
        B.bx(x0,y-.955,z+.70,x1,y-.925,z+.735,m=4); B.bx(x0,y-.955,z+.70,x0+.03,y,z+.735,m=4); B.bx(x1-.03,y-.955,z+.70,x1,y,z+.735,m=4)
        if f<floors-1:
            n=9
            for k in range(n): u=k/(n-1); xx=x0+.25+(x1-x0-.6)*(u if f%2==0 else 1-u); B.bx(xx-.11,y-.80,z+fh*u-.02,xx+.11,y-.42,z+fh*u+.015,m=4)
def building(name,M,w=8.,d=6.,floors=3,cols=4,fh=2.45,style='walkup',seed=1,door=1,stoop=4,fe=False,shop=False,roof=('tank',)):
    B=Bld(seed); r=B.rnd; base=.62 if stoop else .12; H=base+floors*fh+.35; holes=[]; ww=.92; wh=1.42; cw=w/cols; wins=[]
    for f in range(floors):
        for c in range(cols):
            cx=(c+.5)*cw; z0=base+f*fh+.72
            if f==0 and c==door: holes.append((cx-.62,base,cx+.62,base+2.28)); continue
            if shop and f==0:
                if c in (door-1,door+1) or True: holes.append((cx-cw*.42,base+.35,cx+cw*.42,base+2.05)); wins.append((cx-cw*.42,base+.35,cx+cw*.42,base+2.05,'shop')); continue
            dbl=style=='court' and c%2==0
            hw=ww*(.78 if dbl else .5); holes.append((cx-hw,z0,cx+hw,z0+wh)); wins.append((cx-hw,z0,cx+hw,z0+wh,'d' if dbl else 'n'))
    wall_grid(B,0,w,0,H,0,holes)
    for (x0,z0,x1,z1,t) in wins:
        if t=='d': xm=(x0+x1)/2; B.window(x0,z0,xm-.03,z1,0); B.bx(xm-.03,-.01,z0,xm+.03,.17,z1,m=1); B.window(xm+.03,z0,x1,z1,0,sill=False)
        elif t=='shop': B.window(x0,z0,x1,z1,0,fr=.06,sill=False); B.bx(x0-.05,-.10,z0-.12,x1+.05,.02,z0,m=1)
        else: B.window(x0,z0,x1,z1,0,ac=r.random()<.17)
    # sider, bag, tag
    B.q((w,0,0),(w,d,0),(w,d,H),(w,0,H),0); B.q((0,d,0),(0,0,0),(0,0,H),(0,d,H),0); B.q((w,d,0),(0,d,0),(0,d,H),(w,d,H),0); B.q((0,0,H-.28),(w,0,H-.28),(w,d,H-.28),(0,d,H-.28),5)
    B.bx(0,.0,H-.3,w,.16,H,m=0); B.bx(0,0,H-.3,.16,d,H,m=0); B.bx(w-.16,0,H-.3,w,d,H,m=0)
    # sokkel, bånd, gesims
    for a,b_ in [(0,(door+.5)*cw-.75),((door+.5)*cw+.75,w)]: B.bx(a-.0,-.07,0,b_,.0,base-.05,m=1); B.bx(a,-.10,base-.12,b_,.0,base-.04,m=1)
    B.bx(-.02,-.05,base+fh-.06,w+.02,.0,base+fh+.05,m=1)
    B.bx(-.06,-.12,H-.62,w+.06,.0,H-.52,m=1); B.bx(-.10,-.26,H-.26,w+.10,.02,H-.12,m=1); B.bx(-.14,-.34,H-.12,w+.14,.05,H+.02,m=1)
    k=int(w/.42)
    for i in range(k): xx=.12+i*(w-.24)/(k-1); B.bx(xx-.07,-.22,H-.50,xx+.07,.0,H-.26,m=1)
    # dør
    cx=(door+.5)*cw; B.hole(cx-.62,base,cx+.62,base+2.28,0,.34); B.q((cx-.62,.34,base),(cx+.62,.34,base),(cx+.62,.34,base+2.28),(cx-.62,.34,base+2.28),3); B.bx(cx-.50,.29,base,cx+.50,.35,base+1.92,m=3)
    for (a,b_,c_,d_) in ((-.40,.12,-.05,.78),(.05,.12,.40,.78),(-.40,.92,-.05,1.02),(.05,.92,.40,1.02)): B.bx(cx+a,.262,base+b_,cx+c_,.30,base+d_,m=3)
    B.q((cx-.36,.285,base+1.12),(cx+.36,.285,base+1.12),(cx+.36,.285,base+1.78),(cx-.36,.285,base+1.78),2,r.random()*.5); B.q((cx-.5,.30,base+1.98),(cx+.5,.30,base+1.98),(cx+.5,.30,base+2.22),(cx-.5,.30,base+2.22),2,.12)
    B.cy(cx+.40,.25,base+.98,base+1.06,.035,8,4)
    for sx in (-1,1): B.bx(cx+sx*.80-.10,-.16,base-.0,cx+sx*.80+.10,.02,base+2.36,m=1); B.bx(cx+sx*.80-.14,-.20,base+2.22,cx+sx*.80+.14,.02,base+2.38,m=1)
    B.bx(cx-1.06,-.34,base+2.38,cx+1.06,.02,base+2.52,m=1); B.bx(cx-1.14,-.42,base+2.52,cx+1.14,.02,base+2.62,m=1)
    if stoop:
        n=stoop; sh=base/n
        for i in range(n): B.bx(cx-1.02,-.42-(n-1-i)*.36-.36*0-.0,0,cx+1.02,-.42-(n-1-i)*.36+.42 if i==n-1 else -.42-(n-2-i)*.36,sh*(i+1),m=1)
        for sx in (-1,1):
            xx=cx+sx*1.12; B.bx(xx-.11,-.42-(n-1)*.36,0,xx+.11,.0,.30,m=0)
            for i in range(n+1): yy=-.42-(n-1)*.36+i*.30; zz=min(base,sh*(i+.6)); B.cy(xx,yy+.1,zz-.2,zz+.86,.022,6,4)
        for sx in (-1,1):
            xx=cx+sx*1.12; a=(xx,-.40-(n-1)*.36,sh*.6+.86); b_=(xx,-.05,base+.86); s=.03
            B.q((a[0]-s,a[1],a[2]-s),(b_[0]-s,b_[1],b_[2]-s),(b_[0]-s,b_[1],b_[2]+s),(a[0]-s,a[1],a[2]+s),4); B.q((b_[0]+s,b_[1],b_[2]-s),(a[0]+s,a[1],a[2]-s),(a[0]+s,a[1],a[2]+s),(b_[0]+s,b_[1],b_[2]+s),4); B.q((a[0]-s,a[1],a[2]+s),(b_[0]-s,b_[1],b_[2]+s),(b_[0]+s,b_[1],b_[2]+s),(a[0]+s,a[1],a[2]+s),4)
    if shop:
        z=base+2.2; n=int(w*.62/.3); x0=w*.05
        for i in range(int((w*.9)/.3)): a=x0+i*.3; B.q((a,-1.15,z-.35),(a+.3,-1.15,z-.35),(a+.3,-.02,z+.42),(a,-.02,z+.42),1 if i%2 else 4); B.q((a,-1.16,z-.55),(a+.3,-1.16,z-.55),(a+.3,-1.15,z-.35),(a,-1.15,z-.35),1 if i%2 else 4)
    if fe: c=cols-1; fire_escape(B,(c)*cw-.25,(c+1)*cw-.15,base+fh+.66,floors-1,fh,0)
    # nedløbsrør
    B.cy(w-.16,-.09,.1,H-.6,.055,8,5)
    for z in np.arange(.9,H-1,1.6): B.bx(w-.25,-.16,z,w-.07,.0,z+.05,m=5)
    # tag
    zt=H-.28
    for i in range(3): xx,yy=r.uniform(.8,w-.8),r.uniform(1.2,d-.8); B.cy(xx,yy,zt,zt+r.uniform(.4,.8),.09,8,5); 
    B.bx(w*.12,d*.55,zt,w*.12+.8,d*.55+.55,zt+1.25,m=0); B.bx(w*.12-.06,d*.55-.06,zt+1.25,w*.12+.86,d*.55+.61,zt+1.38,m=1); B.cy(w*.12+.25,d*.55+.27,zt+1.38,zt+1.62,.10,8,5); B.cy(w*.12+.58,d*.55+.27,zt+1.38,zt+1.62,.10,8,5)
    if 'tank' in roof:
        x,y=w*.68,d*.42
        for a in (-.52,.52):
            for b_ in (-.52,.52): B.bx(x+a-.05,y+b_-.05,zt,x+a+.05,y+b_+.05,zt+1.35,m=4)
        B.bx(x-.68,y-.68,zt+1.30,x+.68,y+.68,zt+1.38,m=4); B.cy(x,y,zt+1.38,zt+2.75,.70,20,5,.66); B.cy(x,y,zt+2.75,zt+3.25,.76,20,5,.02)
        for z in (1.6,1.95,2.3,2.6): B.cy(x,y,zt+z,zt+z+.035,.715,20,4)
    if 'ant' in roof:
        x,y=w*.4,d*.3; B.cy(x,y,zt,zt+2.4,.025,6,4)
        for z in (1.5,1.8,2.1,2.3): B.bx(x-.45,y-.012,zt+z,x+.45,y+.012,zt+z+.024,m=4)
    if 'dish' in roof: x=w*.85; B.cy(x,.5,zt,zt+.7,.03,6,4); B.cy(x,.38,zt+.6,zt+.72,.34,16,5,.05)
    o=B.obj(name,[M['brick'],M['trim'],M['glass'],M['door'],M['iron'],M['plaster']]); setwin(o,B.W); o['H']=H; return o
def glyph(ch,font='fonts/anton.ttf'):
    f=TTFont(os.path.join(HERE,font)); gs=f.getGlyphSet(); p=DecomposingRecordingPen(gs); g=gs[f.getBestCmap()[ord(ch)]]; g.draw(p); C=[];cur=[]
    for op,a in p.value:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': cur.append(a[0])
        elif op=='qCurveTo':
            pts=[cur[-1],*a]; q=[]
            for i in range(1,len(pts)-1):
                c=pts[i]; e=pts[i+1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2); s0=cur[-1]
                for k in range(1,7): u=k/6; cur.append(((1-u)**2*s0[0]+2*u*(1-u)*c[0]+u*u*e[0],(1-u)**2*s0[1]+2*u*(1-u)*c[1]+u*u*e[1]))
        elif op=='curveTo':
            s0=cur[-1]; c1,c2,e=a
            for k in range(1,9): u=k/8; cur.append(tuple((1-u)**3*s0[i]+3*u*(1-u)**2*c1[i]+3*u*u*(1-u)*c2[i]+u**3*e[i] for i in (0,1)))
        elif op in('closePath','endPath'):
            if len(cur)>2: C.append(cur)
            cur=[]
    return C,g.width,f
def inside(C,x,y):
    n=0
    for c in C:
        for i in range(len(c)):
            (x0,y0),(x1,y1)=c[i],c[(i+1)%len(c)]
            if (y0>y)!=(y1>y) and x<(x1-x0)*(y-y0)/(y1-y0)+x0: n+=1
    return n%2==1
def solid(name,C,scale,off,depth,mat,bevel=.05,seg=2):
    """ekstruderet form fra konturer (curve med huller) -> mesh, front mod -y"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=depth/2-bevel; cu.bevel_depth=bevel; cu.bevel_resolution=seg; cu.offset=-bevel
    for c in C:
        q=[c[0]]
        for p in c[1:]:
            if math.hypot(p[0]-q[-1][0],p[1]-q[-1][1])*scale>.004: q.append(p)
        if math.hypot(q[0][0]-q[-1][0],q[0][1]-q[-1][1])*scale<.004: q.pop()
        sp=cu.splines.new('POLY'); sp.points.add(len(q)-1); sp.use_cyclic_u=True
        for i,p in enumerate(q): sp.points[i].co=((p[0]+off[0])*scale,(p[1]+off[1])*scale,0,1)
    o=link(bpy.data.objects.new(name,cu)); o.rotation_euler=(R(90),0,0); o.location=(0,depth/2,0); bpy.context.view_layer.update(); me=apply_all(o); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(mat); n=link(bpy.data.objects.new(name,me)); return n
LH=9.8
def letters(M,word='HOOD',W=16.6,depth=4.2,gap=.32):
    """bogstaver som højhuse: vinduer i gitter hvor formen er tyk nok"""
    raw=[]; 
    for ch in word:
        C,adv,f=glyph(ch); xs=[p[0] for c in C for p in c]; ys=[p[1] for c in C for p in c]; raw.append((ch,C,min(xs),max(xs),min(ys),max(ys)))
    cap=max(r[5] for r in raw if r[0]=='H'); s=LH/cap; tot=sum((r[3]-r[2])*s for r in raw)+gap*(len(raw)-1); sx=W/tot; print('bogstav-bredde naturlig',round(tot,2),'skaleret',round(sx,3)); out=[]; x=-W/2
    for i,(ch,C,x0,x1,y0,y1) in enumerate(raw):
        C2=[[((p[0]-x0)*s*sx,(p[1])*s) for p in c] for c in C]; w=(x1-x0)*s*sx; root=empty(f'L{i}',(x+w/2,0,0)); o=solid(f'L{i}_{ch}',C2,1.,(-w/2,0),depth,M['brick'],.07,2); o.parent=root
        B=Bld(i*7+3); fh=1.225; nx=int(w/.78); 
        for f in range(int(LH/fh)):
            z0=.42+f*fh; 
            for c in range(nx):
                cx=(c+.5)*w/nx-w/2; ww,wh=.42,.68; ok=all(inside(C2,cx+w/2+a,z0+b) for a in (-ww/2-.14,0,ww/2+.14) for b in (-.16,wh/2,wh+.18))
                if ok:
                    y=-.012; wid=.25+.75*B.rnd.random(); B.q((cx-ww/2,y,z0),(cx+ww/2,y,z0),(cx+ww/2,y,z0+wh),(cx-ww/2,y,z0+wh),2,wid)
                    for b in ((cx-ww/2-.05,z0-.03,cx-ww/2,z0+wh+.05),(cx+ww/2,z0-.03,cx+ww/2+.05,z0+wh+.05),(cx-ww/2-.05,z0+wh,cx+ww/2+.05,z0+wh+.06)): B.bx(b[0],-.10,b[1],b[2],.02,b[3],m=1)
                    B.bx(cx-ww/2-.10,-.16,z0-.08,cx+ww/2+.10,.02,z0,m=1); B.bx(cx-ww/2,-.05,z0+wh*.48,cx+ww/2,0,z0+wh*.53,m=1); B.bx(cx-.012,-.04,z0,cx+.012,0,z0+wh,m=1)
                    if B.rnd.random()<.12: B.bx(cx-.15,-.28,z0,cx+.15,.0,z0+.22,m=5)
                    if B.rnd.random()<.4: B.bx(cx-ww/2,-.03,z0+wh*B.rnd.uniform(.45,.8),cx+ww/2,-.013,z0+wh,m=5)
        # tagkant + ting på taget
        if ch=='H':
            for a,b in ((-w/2,-w/2+w*.36),(w/2-w*.36,w/2)): B.bx(a-.05,-.12,LH-.16,b+.05,depth+.12,LH+.10,m=1)
            xx=-w/2+w*.18; [B.bx(xx+a-.03,1.6+b-.03,LH,xx+a+.03,1.6+b+.03,LH+.8,m=4) for a in(-.3,.3) for b in(-.3,.3)]; B.cy(xx,1.6,LH+.8,LH+1.7,.45,18,5,.42); B.cy(xx,1.6,LH+1.7,LH+2.05,.5,18,5,.02)
            B.cy(w/2-w*.18,1.5,LH,LH+1.9,.02,6,4); [B.bx(w/2-w*.18-.3,1.49,LH+z,w/2-w*.18+.3,1.51,LH+z+.02,m=4) for z in(1.2,1.45,1.7)]
        if ch=='O': B.bx(-.35,1.2,LH-.05,.35,1.9,LH+.75,m=0); B.bx(-.41,1.14,LH+.75,.41,1.96,LH+.85,m=1); B.cy(-.15,1.55,LH+.85,LH+1.1,.08,8,5); B.cy(.15,1.55,LH+.85,LH+1.1,.08,8,5)
        if ch=='D': B.cy(-w*.2,1.4,LH-.05,LH+2.6,.03,6,4); B.cy(-w*.2,1.3,LH+1.1,LH+1.25,.4,16,5,.06); B.bx(-w*.45,-.1,LH-.14,w*.12,depth+.1,LH+.08,m=1)
        # indgangsparti
        if ch!='H' or True:
            dx=0 if ch!='H' else -w/2+w*.18
            if inside(C2,dx+w/2,1.0) and inside(C2,dx+w/2,.3):
                B.bx(dx-.42,-.20,0,dx-.34,.0,1.25,m=1); B.bx(dx+.34,-.20,0,dx+.42,.0,1.25,m=1); B.bx(dx-.55,-.42,1.25,dx+.55,.02,1.38,m=1); B.bx(dx-.34,-.03,0,dx+.34,.0,1.25,m=3)
        d=B.obj(f'L{i}_det',[M['brick'],M['trim'],M['glass'],M['door'],M['iron'],M['plaster']]); setwin(d,B.W); d.parent=root; out.append(root); root['w']=w; root['C']=[] ; x+=w+gap*sx*0+gap
        root['x']=root.location.x; GL[i]=(C2,w)
    return out
GL={}
def terrain(M,x0,x1,y0,y1,n=.10,seed=2.3,calm=()):
    """mudder: bløde knolde, hjulspor, pytter (klippet ved vandspejl)"""
    nx,ny=int((x1-x0)/n),int((y1-y0)/n); X,Y=np.meshgrid(np.linspace(x0,x1,nx+1),np.linspace(y0,y1,ny+1)); Z=np.zeros_like(X)
    for j in range(ny+1):
        for i in range(nx+1):
            x,y=X[j,i],Y[j,i]; Z[j,i]=.085*mnoise.noise(Vector((x*.42+seed,y*.42,0)))+.050*mnoise.noise(Vector((x*1.15,y*1.15,seed)))+.022*mnoise.noise(Vector((x*3.1,y*3.1,seed*2)))+.010*abs(mnoise.noise(Vector((x*8,y*8,1))))
    for xc in (-1.15,1.25):  # hjulspor
        w=X-(xc+.35*np.sin(Y*.21)); Z+=-.075*np.exp(-(w/.17)**2)+.045*np.exp(-((np.abs(w)-.30)/.10)**2)+.012*np.sin(Y*16)*np.exp(-(w/.2)**2)
    for (cx,cy,r,h) in calm: k=np.clip(1-np.hypot(X-cx,Y-cy)/r,0,1); k=k*k*(3-2*k); Z=Z*(1-k)+h*k
    wl=-.030; wet=np.clip((wl+.014-Z)/.018,0,1); Z=np.maximum(Z,wl); V=np.stack([X,Y,Z],-1).reshape(-1,3); I=np.arange((nx+1)*(ny+1)).reshape(ny+1,nx+1); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('mud'); me.from_pydata(V.tolist(),[],F.tolist()); me.materials.append(M['mud']); me.polygons.foreach_set('use_smooth',np.ones(len(F),dtype=bool)); a=me.attributes.new('wet','FLOAT','POINT'); a.data.foreach_set('value',wet.reshape(-1).astype(np.float32)); o=link(bpy.data.objects.new('mud',me)); return o
def sidewalk(M,x0,x1,y0,y1,z=.15,n=1.45,seed=1):
    B=MB(); r=random.Random(seed); y=y0
    inner=x0 if abs(x0)<abs(x1) else x1; sg=1 if x1>x0 and abs(x0)<abs(x1) else -1
    while y<y1-.01:
        e=min(y+n,y1); m=(x0+x1)/2
        for a,b in ((x0,m),(m,x1)): B.box(a+.012,y+.012,-.3,b-.012,e-.012,z+r.uniform(-.012,.012)); 
        y=e
    k=-1 if abs(x0)<abs(x1) and x0>0 else 1; edge=x0 if x0>0 else x1; y=y0
    while y<y1-.01: e=min(y+1.9,y1); B.box(min(edge,edge+k*.17),y+.01,-.3,max(edge,edge+k*.17),e-.01,z+.012); y=e
    return B.obj('walk',[M['slab']],bevel=.018)
def lamp(M,x,y,side=1,h=5.2):
    o=empty('lamp',(x,y,0)); B=MB(); B.cyl(0,0,0,.5,.15,12,0,.10); B.cyl(0,0,.5,h,.055,12,0,.042); B.cyl(0,0,.5,.58,.12,12,0); p=B.obj('lpost',[M['iron']],True); p.parent=o
    a=curve('larm',[(0,0,h-.1),(0,0,h+.35),(-.35*side,0,h+.55),(-1.05*side,0,h+.42)],.035,M['iron']); a.parent=o; hd=MB(); hd.cyl(-1.12*side,0,h+.26,h+.44,.25,18,0,.09); q=hd.obj('lhead',[M['iron']],True); q.parent=o; b=uvs('lbulb',.13,M['bulb'],(-1.12*side,0,h+.25),16,10,(1,1,.7)); b.parent=o; o['bx']=x-1.12*side; o['bz']=h+.2; return o
def tree(M,x,y,h=5.,seed=1,mat='iron'):
    r=random.Random(seed); root=empty('tree',(x,y,0)); cu=bpy.data.curves.new('tree','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1.; cu.bevel_resolution=2; cu.materials.append(M[mat])
    def br(p,d,L,rad,depth):
        n=5; pts=[p]; 
        for i in range(n): d=(d+Vector((r.uniform(-.22,.22),r.uniform(-.22,.22),r.uniform(-.06,.16)))).normalized(); p=p+d*L/n; pts.append(p)
        s=cu.splines.new('POLY'); s.points.add(n)
        for i,q in enumerate(pts): s.points[i].co=(*q,1); s.points[i].radius=rad*(1-.42*i/n)
        if depth>0:
            for k in range(r.choice((2,3,3))):
                i=r.randint(2,n); a=r.uniform(0,6.28); e=(d*.8+Vector((math.cos(a),math.sin(a),r.uniform(.1,.7)))*.75).normalized(); br(pts[i],e,L*r.uniform(.58,.78),rad*.52,depth-1)
    br(Vector((0,0,-.1)),Vector((0,0,1)),h*.42,h*.021,4); o=link(bpy.data.objects.new('tree',cu)); o.parent=root; return root
def car(M,x,y,rot=0.,mat='plaster',seed=0):
    """generisk sedan (intet mærke): loftet krop + hjul"""
    root=empty('car',(x,y,0)); root.rotation_euler=(0,0,rot); L=4.5
    # stationer: (u, halvbredde, bund, bælte, tag, tag-halvbredde)
    S=[(0,.62,.42,.62,.62,.5),(.03,.80,.30,.74,.74,.70),(.12,.88,.26,.86,.86,.74),(.27,.91,.24,.95,.96,.74),(.36,.92,.24,.98,1.22,.66),(.45,.92,.24,1.0,1.44,.62),(.58,.92,.24,1.0,1.47,.62),(.70,.92,.24,1.0,1.40,.62),(.80,.91,.25,1.0,1.12,.66),(.86,.90,.26,.99,1.0,.70),(.95,.86,.30,.96,.96,.70),(.985,.80,.36,.86,.86,.66),(1.,.66,.46,.74,.74,.55)]
    V=[];F=[];mi=[];k=12
    for (u,w,b,bl,t,tw) in S:
        yy=(u-.5)*L; p=[(-w*.86,b),(-w,b+.14),(-w*1.02,(b+bl)/2),(-w,bl),(-tw,bl+(t-bl)*.86),(-tw*.72,t),(tw*.72,t),(tw,bl+(t-bl)*.86),(w,bl),(w*1.02,(b+bl)/2),(w,b+.14),(w*.86,b)]; V+=[(q[0],yy,q[1]) for q in p]
    n=len(S)
    for i in range(n-1):
        for j in range(k):
            F.append((i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k)); cab=.36<=S[i][0] and S[i+1][0]<=.81; mi.append(1 if (cab and j in (3,7) and i not in ()) else 0)
    F.append(tuple(range(k))[::-1]); mi.append(0); F.append(tuple((n-1)*k+j for j in range(k))); mi.append(0)
    o=mesh('carbody',V,F,mats=[M[mat],M['iron']],mi=mi,smooth=True); o.parent=root; s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; c=o.data.attributes.new('crease_edge','FLOAT','EDGE'); c.data.foreach_set('value',np.full(len(o.data.edges),.35,dtype=np.float32))
    W=MB()
    for sx in (-1,1):
        for u in (.19,.80):
            yy=(u-.5)*L; t=torus('tyre',.245,.095,M['iron'],(sx*.82,yy,.33),(0,R(90),0),28,10); t.parent=root; h=MB(); h.cyl(0,0,-.05,.05,.20,16); 
            q=h.obj('hub',[M['trim']],False,.012); q.location=(sx*.85,yy,.33); q.rotation_euler=(0,R(90),0); q.parent=root
            ar=torus('arch',.36,.035,M[mat],(sx*.90,yy,.34),(0,R(90),0),28,8); ar.parent=root
    D=MB(); D.box(-.55,-L/2-.03,.56,-.30,-L/2+.06,.70); D.box(.30,-L/2-.03,.56,.55,-L/2+.06,.70); D.box(-.62,L/2-.10,.62,-.36,L/2+.01,.78); D.box(.36,L/2-.10,.62,.62,L/2+.01,.78); D.box(-.70,-L/2-.05,.34,.70,-L/2+.05,.46); D.box(-.70,L/2-.05,.36,.70,L/2+.05,.50); D.box(-1.08,-.62,.98,-.92,-.48,1.10); D.box(.92,-.62,.98,1.08,-.48,1.10)
    for zz in (.60,.64,.68): D.box(-.24,-L/2-.02,zz,.24,-L/2+.05,zz+.018)
    d=D.obj('cardet',[M['trim']],bevel=.015); d.parent=root; return root
def props(M,rows=True):
    P={}
    P['lamps']=[lamp(M,-6.75,-9,-1),lamp(M,6.75,-19.55,1),lamp(M,-6.75,-27,-1),lamp(M,6.75,-32.5,1)]
    P['trees']=[tree(M,-7.3,-15.2,5.4,3),tree(M,7.35,-7.0,5.8,8),tree(M,-7.3,-32,5.2,12)]
    P['cars']=[car(M,-5.05,-21.4,R(2),'plaster'),car(M,5.1,-28.2,R(181),'dark')]
    B=MB()   # brandhane, skraldespande, kasser
    x,y=6.75,-11.6; B.cyl(x,y,.15,.24,.17,14); B.cyl(x,y,.24,.78,.115,14); B.cyl(x,y,.78,.84,.15,14); B.cyl(x,y,.84,.99,.125,14,0,.03); B.box(x-.21,y-.05,.52,x+.21,y+.05,.62); B.box(x-.05,y-.20,.52,x+.05,y,.63)
    P['hyd']=B.obj('hydrant',[M['dark']],True,.01)
    T=MB()
    for (x,y,r) in ((7.95,-15.1,0),(7.9,-14.4,0),(-7.95,-6.3,0),(-7.9,-24.3,0)):
        T.cyl(x,y,.15,1.02,.27,18,0,.31); T.cyl(x,y,1.02,1.08,.345,18); T.cyl(x,y,1.08,1.17,.33,18,0,.12); T.cyl(x,y,1.17,1.23,.05,8)
        for z in (.35,.55,.75,.92): T.cyl(x,y,z,z+.025,.30+(z-.35)*.05,18)
    P['cans']=T.obj('cans',[M['slab']],False,.006)
    K=MB(); 
    for (x,y,a) in ((-7.6,-12.2,0),(-7.6,-12.2,.36),(-7.15,-12.45,0)):
        for z in (0,.10,.20): K.box(x-.21,y-.17,.15+a+z,x+.21,y+.17,.15+a+z+.05)
        for sx in(-1,1):
            for sy in (-1,1): K.box(x+sx*.19-.025,y+sy*.15-.025,.15+a,x+sx*.19+.025,y+sy*.15+.025,.15+a+.30)
    P['crates']=K.obj('crates',[M['trim']],bevel=.006)
    # ledninger på tværs med sneakers
    W=[]
    for (y,z,s) in (): W.append(curve('wire',[(-CX,y,z),(-CX*.5,y+.02,z-s*.72),(0,y,z-s),(CX*.5,y-.02,z-s*.72),(CX,y,z)],.018,M['iron']))
    P['wires']=W; return P
def laundry(M,a,b,n=7,seed=3,sag=.35):
    """tøjsnor med små trøjer og lagner (stof med bølger)"""
    r=random.Random(seed); a,b=Vector(a),Vector(b); c=curve('line',[a,a.lerp(b,.25)-Vector((0,0,sag*.75)),a.lerp(b,.5)-Vector((0,0,sag)),a.lerp(b,.75)-Vector((0,0,sag*.75)),b],.012,M['iron']); out=[c]; d=(b-a).normalized()
    for i in range(n):
        u=(i+.6)/(n+.2); p=a.lerp(b,u)-Vector((0,0,sag*4*u*(1-u))); w=r.uniform(.34,.6); h=r.uniform(.5,.95); V=[];F=[]; nx,nz=10,12; ph=r.random()*6
        sh=r.random()<.55
        for k in range(nz+1):
            for j in range(nx+1):
                q=k/nz; e=j/nx-.5; ww=w*(1+(.55 if sh and q<.28 else 0)); y=.05*math.sin(e*9+ph+q*2)*q+.03*math.sin(q*5+ph); V.append(p+d*(e*ww)+Vector((-d.y,d.x,0))*y-Vector((0,0,q*h)))
        for k in range(nz):
            for j in range(nx): F.append((k*(nx+1)+j,k*(nx+1)+j+1,(k+1)*(nx+1)+j+1,(k+1)*(nx+1)+j))
        o=mesh('cloth',V,F,M['paper'] if r.random()<.7 else M['dark'],True); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.02; out.append(o)
    return out
def build(M,sc,court=True):
    S={}; S['mud']=terrain(M,-6.45,6.45,YF,3.2,.10,calm=[(0,-7.2,1.6,-.02)]); S['wl']=sidewalk(M,-CX-.2,-6.4,YF,1.5); S['wr']=sidewalk(M,6.4,CX+.2,YF,1.5,seed=4)
    rows=[]
    # venstre række (front mod +x): rot +90 -> lokal x løber mod +y
    spec=[('a',8.2,3,4,'walkup',11,1,4,False,False,('tank',)),('b',9.4,3,5,'court',12,2,3,True,False,('ant','dish')),('c',7.6,2,3,'walkup',13,1,0,False,True,('dish',)),('d',9.2,3,4,'court',14,2,4,False,False,('ant',))]
    y=YF
    for (n,w,fl,co,st,sd,dr,sp,fe,shop,rf) in spec:
        o=building('bl_'+n,M,w,6.,fl,co,2.45,st,sd,dr,sp,fe,shop,rf); o.rotation_euler=(0,0,R(90)); o.location=(-CX,y,0); rows.append(o); y+=w+.12
    spec=[('e',8.8,3,4,'court',21,1,4,False,False,('ant',)),('f',7.9,3,4,'walkup',22,2,1,True,False,('tank',)),('g',8.6,3,4,'walkup',23,1,4,False,False,('dish','ant')),('h',9.1,2,4,'walkup',24,2,0,False,True,('tank',))]
    y=1.6
    for (n,w,fl,co,st,sd,dr,sp,fe,shop,rf) in spec[::-1]:
        o=building('br_'+n,M,w,6.,fl,co,2.45,st,sd,dr,sp,fe,shop,rf); o.rotation_euler=(0,0,R(-90)); o.location=(CX,y,0); rows.append(o); y-=w+.12
    S['rows']=rows; S['letters']=letters(M); S['props']=props(M); return S
if __name__=='__main__':
    t=time.time(); sc=reset(); M=mats(); S=build(M,sc); print('build',round(time.time()-t,1)); 
    for r in S['rows']: print(r.name,len(r.data.polygons),end=' ')
    B=MB(); B.box(-60,-90,-.62,60,60,-.6); fl=B.obj('table',[M['studio']])
    area('key',(-16,-30,26),(0,-8,2),9000,7); area('fill',(18,-36,16),(0,-8,4),2500,10); world(sc,s=.55)
    which=sys.argv[1] if len(sys.argv)>1 else '0'; setup_render(sc,540,960,6)
    cams={'0':((0,-36,3.2),(0,0,5.6),30),'1':((-1.5,-26,1.7),(7.,-17.6,2.0),32),'2':((0,-62,34),(0,-12,2),42),'3':((3.6,-13.5,1.0),(-1.5,0,4.6),26)}
    c=cams[which]; camera(sc,c[0],c[1],c[2]); shot(sc,f'test/bk{which}.jpg')
