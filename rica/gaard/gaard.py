"""Gaarden: otte malede huse i en ring om kameraet. python3 gaard.py dag|gylden|nat BREDDE SPP ud.npy  -> panorama (ligevinklet, -65..+90 grader) i lineaert lys, float16.
Alt er CC0 fra Poly Haven (pudsede vaegge, brosten, tagsten, planter) og ellers bygget her."""
import bpy,sys,os,math,glob,random,time,numpy as np
from mathutils import Vector
HER=os.path.dirname(os.path.abspath(__file__)); PH=os.path.join(HER,'ph'); LYS=sys.argv[1]; BR=int(sys.argv[2]); SPP=int(sys.argv[3]); UD=sys.argv[4]; TR=int(os.environ.get('TRAAD','3')); r=random.Random(5)
bpy.ops.wm.read_homefile(use_empty=True); sc=bpy.context.scene; R=7.2; pi=math.pi
lin=lambda h:tuple((lambda q:q/12.92 if q<=.04045 else ((q+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in (1,3,5))
# ---------- materialer
def nd(m,t,**k): n=m.node_tree.nodes.new(t); [setattr(n,a,b) for a,b in k.items()]; return n
def tex(m,navn,del_,data=False,sk=.4):
    f=glob.glob(os.path.join(PH,'t',navn,del_+'.*'))
    if not f: return None
    n=nd(m,'ShaderNodeTexImage'); n.image=bpy.data.images.load(f[0],check_existing=True); n.image.colorspace_settings.name='Non-Color' if data else 'sRGB'; uv=nd(m,'ShaderNodeUVMap'); mp=nd(m,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sk,sk,sk); T=m.node_tree; T.links.new(uv.outputs[0],mp.inputs[0]); T.links.new(mp.outputs[0],n.inputs[0]); return n
def mat(farve,ru=.8,navn=None,sk=.4,bland=1.,nk=1.,emi=None,metal=0.,trans=0.,snavs=0.):
    """farve + pudsets egne ujaevnheder (teksturen bruges kun som lys og skygge, saa malingen faar den farve, jeg vil have)"""
    m=bpy.data.materials.new('m'); m.use_nodes=True; T=m.node_tree; B=T.nodes['Principled BSDF']; I=B.inputs; I['Base Color'].default_value=(*farve,1); I['Roughness'].default_value=ru; I['Metallic'].default_value=metal
    if trans: I['Transmission Weight'].default_value=trans
    if emi: I['Emission Color'].default_value=(*emi[:3],1); I['Emission Strength'].default_value=emi[3]
    if navn:
        d=tex(m,navn,'Diffuse',False,sk); a=np.empty(len(d.image.pixels),np.float32); d.image.pixels.foreach_get(a); me=float(a.reshape(-1,4)[::97,:3].mean()); me=((me+.055)/1.055)**2.4 if me>.04 else me/12.92
        bw=nd(m,'ShaderNodeRGBToBW'); T.links.new(d.outputs[0],bw.inputs[0]); mu=nd(m,'ShaderNodeMath',operation='DIVIDE'); T.links.new(bw.outputs[0],mu.inputs[0]); mu.inputs[1].default_value=me; p=nd(m,'ShaderNodeMath',operation='POWER'); T.links.new(mu.outputs[0],p.inputs[0]); p.inputs[1].default_value=bland
        v=nd(m,'ShaderNodeVectorMath',operation='SCALE'); v.inputs[0].default_value=farve; T.links.new(p.outputs[0],v.inputs['Scale']); T.links.new(v.outputs[0],I['Base Color'])
        q=tex(m,navn,'nor_gl',True,sk)
        if q: b=nd(m,'ShaderNodeNormalMap'); b.inputs['Strength'].default_value=nk; T.links.new(q.outputs[0],b.inputs['Color']); T.links.new(b.outputs[0],I['Normal'])
    return m
def fmat(navn,sk,nk=1.,ton=(1,1,1),ru=None):
    m=bpy.data.materials.new('f'); m.use_nodes=True; T=m.node_tree; I=T.nodes['Principled BSDF'].inputs; d=tex(m,navn,'Diffuse',False,sk); v=nd(m,'ShaderNodeVectorMath',operation='MULTIPLY'); v.inputs[1].default_value=ton; T.links.new(d.outputs[0],v.inputs[0]); T.links.new(v.outputs[0],I['Base Color']); q=tex(m,navn,'nor_gl',True,sk); b=nd(m,'ShaderNodeNormalMap'); b.inputs['Strength'].default_value=nk; T.links.new(q.outputs[0],b.inputs['Color']); T.links.new(b.outputs[0],I['Normal']); g=tex(m,navn,'Rough',True,sk)
    if g and ru is None: T.links.new(g.outputs[0],I['Roughness'])
    else: I['Roughness'].default_value=ru or .8
    return m
# ---------- former: samles pr. materiale, saa scenen bliver faa store masker
P={}
def flade(m,V,uv=None): P.setdefault(m,[[],[],[]]); q=P[m]; n=len(q[0]); q[0]+=V; q[1].append(tuple(range(n,n+len(V)))); q[2]+=uv or [(0,0)]*len(V)
class Hus:
    def __init__(s,i): a=math.radians(45*i); s.d=(math.sin(a),math.cos(a)); s.h=(math.cos(a),-math.sin(a)); s.i=i
    def p(s,u,z,d=0.): return (s.d[0]*(R-d)+s.h[0]*u,s.d[1]*(R-d)+s.h[1]*u,z)
    def f(s,m,K,uv=None): flade(m,[s.p(*k) for k in K],uv or [(k[0]+s.i*3.3,k[1]) for k in K])
    def boks(s,m,u0,u1,z0,z1,d0,d1):
        s.f(m,[(u0,z0,d1),(u1,z0,d1),(u1,z1,d1),(u0,z1,d1)]); s.f(m,[(u0,z1,d1),(u1,z1,d1),(u1,z1,d0),(u0,z1,d0)],[(u0,d1),(u1,d1),(u1,d0),(u0,d0)]); s.f(m,[(u0,z0,d0),(u1,z0,d0),(u1,z0,d1),(u0,z0,d1)],[(u0,d0),(u1,d0),(u1,d1),(u0,d1)])
        s.f(m,[(u0,z0,d0),(u0,z0,d1),(u0,z1,d1),(u0,z1,d0)],[(d0,z0),(d1,z0),(d1,z1),(d0,z1)]); s.f(m,[(u1,z0,d1),(u1,z0,d0),(u1,z1,d0),(u1,z1,d1)],[(d1,z0),(d0,z0),(d0,z1),(d1,z1)])
    def vaeg(s,m,m2,H,HUL,sok=1.0,b=None):
        """vaeg med huller; soklen har en anden farve"""
        b=b or R*math.tan(pi/8)+.02; U=sorted({-b,b}|{q for h in HUL for q in h[:2]}); Z=sorted({0.,sok,H}|{q for h in HUL for q in h[2:4]})
        for u0,u1 in zip(U,U[1:]):
            for z0,z1 in zip(Z,Z[1:]):
                if any(h[0]<=u0 and u1<=h[1] and h[2]<=z0 and z1<=h[3] for h in HUL): continue
                s.f(m2 if z1<=sok else m,[(u0,z0,.03 if z1<=sok else 0),(u1,z0,.03 if z1<=sok else 0),(u1,z1,.03 if z1<=sok else 0),(u0,z1,.03 if z1<=sok else 0)])
        s.f(m2,[(-b,sok,.03),(b,sok,.03),(b,sok,0),(-b,sok,0)])
        for u0,u1,z0,z1 in [h[:4] for h in HUL]:
            for K in ([(u0,z0,0),(u0,z0,-.24),(u0,z1,-.24),(u0,z1,0)],[(u1,z0,-.24),(u1,z0,0),(u1,z1,0),(u1,z1,-.24)],[(u0,z1,-.24),(u1,z1,-.24),(u1,z1,0),(u0,z1,0)],[(u0,z0,0),(u1,z0,0),(u1,z0,-.24),(u0,z0,-.24)]): s.f(m,K,[(k[2]+k[0],k[1]) for k in K])
def ramme(h,m,u0,u1,z0,z1,b=.12,d=.05):
    for q in ((u0-b,u1+b,z1,z1+b),(u0-b,u0,z0,z1),(u1,u1+b,z0,z1)): h.boks(m,*q,0,d)
def vindue(h,u,z,b,H,mr,mg,ms=None,skod=True,kasse=False,lyser=False):
    u0,u1,z0,z1=u-b/2,u+b/2,z,z+H; ramme(h,HV,u0,u1,z0,z1,.10,.045); h.boks(HV,u0-.16,u1+.16,z0-.09,z0,0,.14); h.f(LG if lyser else mg,[(u0,z0,-.19),(u1,z0,-.19),(u1,z1,-.19),(u0,z1,-.19)])
    t=.045
    for q in ((u0,u0+t*1.4,z0,z1),(u1-t*1.4,u1,z0,z1),(u-t/1.4,u+t/1.4,z0,z1),(u0,u1,z0,z0+t*1.4),(u0,u1,z1-t*1.4,z1),(u0,u1,z0+H*.36,z0+H*.36+t),(u0,u1,z0+H*.69,z0+H*.69+t)): h.boks(mr,*q,-.19,-.14)
    if skod:
        for sg in (-1,1):
            a=u0-.12 if sg<0 else u1+.12; e=a+sg*b*.5; lo,hi=min(a,e),max(a,e); vi=.05
            for q in ((lo,lo+.05,z0,z1),(hi-.05,hi,z0,z1),(lo,hi,z0,z0+.07),(lo,hi,z1-.07,z1),(lo,hi,z0+H/2-.035,z0+H/2+.035)): h.boks(ms,*q,.045,.085)
            n=int(H/.075)
            for k in range(n): zz=z0+.05+(H-.1)*k/n; h.f(ms,[(lo+.05,zz,.080),(hi-.05,zz,.080),(hi-.05,zz+.07,.050),(lo+.05,zz+.07,.050)])
    if kasse: h.boks(TER,u0-.02,u1+.02,z0-.02,z0+.17,.04,.27); blomst(h,u0,u1,z0+.17,.16)
def blomst(h,u0,u1,z,d,n=420,farver=None,hoej=.30,fald=.22):
    """blomsterkasse: smaa kronblade og blade"""
    F=farver or r.choice([(MAG,ROSA),(ROED,ROSA),(MAG,HVB),(GULB,ROED)])
    for k in range(n):
        u=r.uniform(u0-.05,u1+.05); zz=z+r.gauss(.05,.09)+(hoej*.5*abs(math.sin(u*9))); dd=d+r.gauss(.02,.07)
        if r.random()<.25: zz-=r.uniform(0,fald); dd+=.08
        blad(h.p(u,zz,dd),r.uniform(.022,.045),F[r.random()<.35] if r.random()<.55 else r.choice(GRO))
def blad(c,s,m):
    a,b=r.uniform(0,2*pi),r.uniform(-1,1); n=Vector((math.cos(a)*math.sqrt(1-b*b),math.sin(a)*math.sqrt(1-b*b),b)); t=n.orthogonal().normalized(); w=n.cross(t); c=Vector(c); flade(m,[tuple(c+t*s),tuple(c+w*s*.6),tuple(c-t*s),tuple(c-w*s*.6)])
def sky_af_blomster(C,rad,n,F):
    """bougainvillea: en haengende sky af magenta blade"""
    for k in range(n):
        c=r.choice(C); v=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.8))).normalized()*rad*(r.random()**.33); q=Vector(c)+v; blad(q,r.uniform(.035,.062),F[int(r.random()*len(F))] if r.random()<.72 else r.choice(GRO))
def doer(h,u,b,H,m,bue=False):
    u0,u1=u-b/2,u+b/2; ramme(h,HV,u0,u1,0,H,.16,.06); h.boks(HV,u0-.20,u1+.20,H+.16,H+.24,0,.12); h.f(m,[(u0,0,-.18),(u1,0,-.18),(u1,H,-.18),(u0,H,-.18)])
    for s in (-1,1):
        c=u+s*b/4; w=b/4-.07
        for z0,z1 in ((.18,H*.34),(H*.40,H*.70),(H*.76,H-.14)): h.boks(m,c-w,c+w,z0,z1,-.18,-.145); h.boks(m,c-w+.05,c+w-.05,z0+.05,z1-.05,-.145,-.125)
        h.boks(MES,u+s*.05-.012,u+s*.05+.012,H*.46,H*.46+.10,-.125,-.09)
    h.boks(STEN,u0-.25,u1+.25,0,.13,-.2,.42)
def altan(h,u,b,z,ms):
    h.boks(HV,u-b/2,u+b/2,z-.12,z,0,.72); h.boks(JERN,u-b/2,u+b/2,z+.86,z+.90,.66,.71); h.boks(JERN,u-b/2,u+b/2,z+.10,z+.125,.67,.70)
    n=int(b/.105)
    for k in range(n+1): x=u-b/2+b*k/n; h.boks(JERN,x-.008,x+.008,z,z+.86,.677,.693)
    for s in (-1,1):
        x=u+s*b/2
        for k in range(7): d=.69*k/7; h.boks(JERN,x-.008,x+.008,z,z+.86,d,d+.016)
        h.boks(JERN,x-.012,x+.012,z+.86,z+.90,0,.7); h.boks(JERN,x*.0+u+s*b*.36-.02,u+s*b*.36+.02,z-.42,z-.12,0,.05)
def tag(h,H,b=None):
    """tagudhaeng med runde tegl"""
    b=b or R*math.tan(pi/8)+.12; h.boks(HV,-b,b,H-.22,H,0,.16); h.boks(HV,-b,b,H-.08,H+.02,0,.30); n=int(2*b/.19)
    for ra in range(6):
        z0=H+.03+ra*.17; d0=.46-ra*.36
        for k in range(n):
            x=-b+(k+.5)*2*b/n; w=.105; S=6; A=[(x-w*math.cos(pi*j/S),w*math.sin(pi*j/S)) for j in range(S+1)]
            for (a0,c0),(a1,c1) in zip(A,A[1:]): h.f(TEGL,[(a0,z0+c0,d0),(a1,z0+c1,d0),(a1,z0+.21+c1*.9,d0-.42),(a0,z0+.21+c0*.9,d0-.42)],[(a0*2+k*.37,d0+ra),(a1*2+k*.37,d0+ra),(a1*2+k*.37,d0+ra+.4),(a0*2+k*.37,d0+ra+.4)])
        h.f(TEGL,[(-b,z0-.03,d0-.02),(b,z0-.03,d0-.02),(b,z0+.18,d0-.42),(-b,z0+.18,d0-.42)])
def lygte(h,u,z):
    h.boks(JERN,u-.02,u+.02,z+.30,z+.34,0,.24); h.boks(JERN,u-.09,u+.09,z+.24,z+.28,.12,.30); h.boks(JERN,u-.07,u+.07,z-.02,z,.14,.28); h.boks(PAERE,u-.055,u+.055,z+.01,z+.23,.155,.265)
    for a in (-1,1):
        for d in (.145,.265): h.boks(JERN,u+a*.066-.006,u+a*.066+.006,z,z+.24,d,d+.012)
NAT=LYS=='nat'; GYL=LYS=='gylden'
HV=mat((.80,.77,.70),.75,'white_plaster_rough_01',.5,.7,.6); STEN=mat((.42,.38,.33),.85,'white_stucco',.6); JERN=mat((.018,.018,.022),.45,metal=.6); MES=mat((.75,.48,.16),.3,metal=1.); TER=mat((.46,.16,.075),.8,'white_stucco',.8); TEGL=mat((.50,.155,.065),.75,'clay_roof_tiles_02',.5,.8,.5)
MAG,ROSA,ROED,GULB,HVB=[mat(lin(h),.6) for h in ('#d6137c','#f56aa6','#d92027','#f7b71d','#f4eee6')]; GRO=[mat(lin(h),.55) for h in ('#2f6b2a','#4d8a34','#1f4d25')]
GLAS=mat((.02,.03,.04),.06); LG=mat((.9,.55,.22),.6,emi=(1.,.56,.20,5.5)) if NAT else GLAS; PAERE=mat((1,.8,.5),.4,emi=(1.,.62,.26,60. if NAT else 5. if GYL else 1.2))
TRAE={k:mat(lin(h),.6,'blue_painted_planks',.5,.8,.8) for k,h in dict(blaa='#1f4fae',tyrk='#0f8f93',groen='#1f7a4a',roed='#b3232b',gul='#eba52a',hvid='#efe9dc',brun='#6b3a1f',lilla='#5b3a9e').items()}
puds=lambda h,n='painted_plaster_wall',sk=.33:mat(lin(h),.88,n,sk,.85,.9)
HUSE=[('#ee5f80','#a81552',6.3,'tyrk','brun'),('#22b3ad','#f1ede2',5.7,'hvid','gul'),('#f4b02e','#1f55ad',6.6,'blaa','blaa'),('#2e62cf','#f2b632',6.0,'gul','roed'),('#e9692f','#7b1f3f',6.5,'groen','groen'),('#8f68c8','#4a2a86',5.8,'hvid','tyrk'),('#46a868','#f1ede2',6.4,'roed','roed'),('#d2335f','#f4b02e',6.1,'hvid','blaa')]
for i,(c,c2,H,sk,do) in enumerate(HUSE):
    h=Hus(i); m,m2=puds(c),puds(c2,'white_stucco',.4); ms,md=TRAE[sk],TRAE[do]; z2=3.55
    if i%2==0: HUL=[(-.62,.62,0,2.45),(-2.35,-1.45,1.15,2.55),(1.45,2.35,1.15,2.55),(-2.35,-1.45,z2,z2+1.6),(1.45,2.35,z2,z2+1.6),(-.55,.55,z2-.45,z2+1.75)]
    else: HUL=[(-2.3,-1.15,0,2.4),(.30,1.35,1.10,2.6),(1.95,2.65,1.10,2.6),(-2.2,-1.25,z2,z2+1.45),(-.45,.45,z2,z2+1.45),(1.25,2.2,z2,z2+1.45)]
    h.vaeg(m,m2,H,HUL,1.0 if i%3 else 1.15)
    if i%2==0:
        doer(h,0,1.24,2.45,md); vindue(h,-1.9,1.15,.9,1.4,TRAE['hvid'],GLAS,ms,True,True); vindue(h,1.9,1.15,.9,1.4,TRAE['hvid'],GLAS,ms,True,True,NAT and i%4==0); vindue(h,-1.9,z2,.9,1.6,TRAE['hvid'],GLAS,ms,True,False,NAT and i%4==2); vindue(h,1.9,z2,.9,1.6,TRAE['hvid'],GLAS,ms,True,False); vindue(h,0,z2-.45,1.1,2.2,TRAE['hvid'],GLAS,ms,False,False,NAT); altan(h,0,2.0,z2-.45,ms); blomst(h,-.95,.95,z2-.45+.62,.74,1100,None,.25,.55); lygte(h,-1.02,2.05); lygte(h,1.02,2.05)
    else:
        doer(h,-1.725,1.15,2.40,md); vindue(h,.825,1.10,1.05,1.5,TRAE['hvid'],GLAS,ms,False,True,NAT); vindue(h,2.3,1.10,.7,1.5,TRAE['hvid'],GLAS,ms,False,False); [vindue(h,u,z2,.92,1.45,TRAE['hvid'],GLAS,ms,True,u!=0,NAT and (i+int(u*2))%3==0) for u in (-1.725,0,1.725)]; lygte(h,-.80,1.95)
    tag(h,H)
    if i in (0,3,5): C=[h.p(2.75-.25*k,H-.25-.42*k+.1*(k%2),.25+.05*k) for k in range(6)]+[h.p(2.2-.5*k,H-.15,.35) for k in range(4)]; sky_af_blomster(C,.42,5200,(MAG,MAG,ROSA))
    if i==6: C=[h.p(-2.8+.22*k,H-.3-.45*k,.25) for k in range(7)]; sky_af_blomster(C,.40,4200,(HVB,ROSA,HVB))
# ---------- jorden
G=fmat('cobblestone_floor_08',.42,1.2,(1.12,1.02,.92)); n=48; k=R/math.cos(pi/8)+.3
flade(G,[(-12,-12,0),(12,-12,0),(12,12,0),(-12,12,0)],[(-12,-12),(12,-12),(12,12),(-12,12)])
for i in range(8): h=Hus(i); b=R*math.tan(pi/8); h.boks(STEN,-b,b,0,.10,0,.55)
# ---------- palmer bag husene
STAM=mat((.28,.20,.13),.9,'white_stucco',2.); PBL=[mat(lin(q),.45) for q in ('#3f7d2c','#5c9a35','#2f6428')]
def palme(x,y,H,s=1.):
    sx,sy=r.uniform(-.8,.8),r.uniform(-.8,.8); Q=[Vector((x+sx*(t**2),y+sy*(t**2),H*t)) for t in np.linspace(0,1,15)]
    for a,b in zip(Q,Q[1:]):
        ra=.16*s*(1.25-.45*a.z/H)
        for j in range(8): c0,c1=2*pi*j/8,2*pi*(j+1)/8; flade(STAM,[(a.x+ra*math.cos(c0),a.y+ra*math.sin(c0),a.z),(a.x+ra*math.cos(c1),a.y+ra*math.sin(c1),a.z),(b.x+ra*1.08*math.cos(c1),b.y+ra*1.08*math.sin(c1),b.z),(b.x+ra*1.08*math.cos(c0),b.y+ra*1.08*math.sin(c0),b.z)],[(j*.1,a.z),(j*.1+.1,a.z),(j*.1+.1,b.z),(j*.1,b.z)])
    top=Q[-1]
    for f in range(24):
        a=2*pi*f/24+r.uniform(-.1,.1); op=r.uniform(-.25,1.05); L=r.uniform(2.3,3.1)*s; d=Vector((math.cos(a),math.sin(a),0)); sid=Vector((-math.sin(a),math.cos(a),0)); mm=r.choice(PBL); p=Vector(top); v=op; K=[]
        for q in range(22): K.append((p.copy(),v)); p+= (d*math.cos(v)+Vector((0,0,1))*math.sin(v))*L/22; v-=.115
        for q in range(1,22):
            c,v=K[q]; ll=.62*s*math.sin(pi*(q/22)**.7)**.6+.08; t=(d*math.cos(v)+Vector((0,0,1))*math.sin(v))
            for sg in (-1,1): u=(sid*sg*.80+t*.52-Vector((0,0,1))*r.uniform(.25,.55)).normalized(); flade(mm,[tuple(c-t*.030),tuple(c+t*.030),tuple(c+u*ll*.6+t*.026),tuple(c+u*ll)])
for x,y,H,s in ((-4.8,9.4,9.2,1.15),(6.2,8.9,8.0,1.),(9.9,1.2,9.6,1.2),(3.2,-10.,8.6,1.1),(-9.4,-5.2,9.4,1.2),(-9.8,3.0,8.0,1.)): palme(x,y,H,s)
# ---------- kabler med paerer tvaers over gaarden
KA=mat((.02,.02,.02),.6)
def kabel(A,B,sag,n=15):
    A,B=Vector(A),Vector(B); Q=[A.lerp(B,t)-Vector((0,0,sag*4*t*(1-t))) for t in np.linspace(0,1,n*3+1)]
    for a,b in zip(Q,Q[1:]):
        t=(b-a).normalized(); w=t.cross(Vector((0,0,1))).normalized()*.008; u=Vector((0,0,.008)); flade(KA,[tuple(a-w),tuple(a+w),tuple(b+w),tuple(b-w)]); flade(KA,[tuple(a-u),tuple(a+u),tuple(b+u),tuple(b-u)])
    for q in Q[1::3]:
        c=q-Vector((0,0,.085)); S=8
        for a in range(S):
            for e in range(5):
                f=lambda i,j:(c.x+.042*math.cos(2*pi*i/S)*math.sin(pi*j/5),c.y+.042*math.sin(2*pi*i/S)*math.sin(pi*j/5),c.z+.050*math.cos(pi*j/5)); flade(PAERE,[f(a,e),f(a+1,e),f(a+1,e+1),f(a,e+1)])
hj=lambda i,H:(math.sin(math.radians(45*i+22.5))*k*.93,math.cos(math.radians(45*i+22.5))*k*.93,H)
for a,b,z in ((0,3,5.5),(2,5,5.2),(4,7,5.5),(6,1,5.2),(1,4,5.7),(5,0,5.6)): kabel(hj(a,z),hj(b,z+.1),.62,22)
for m,(V,F,U) in P.items():
    me=bpy.data.meshes.new('x'); me.from_pydata(V,[],F); u=me.uv_layers.new(); u.data.foreach_set('uv',np.array(U,np.float32).ravel()); me.materials.append(m); me.validate(); o=bpy.data.objects.new('x',me); sc.collection.objects.link(o)
# ---------- planter fra Poly Haven
def model(navn):
    foer=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=glob.glob(os.path.join(PH,'m',navn,'*.gltf'))[0]); ny=[o for o in bpy.data.objects if o not in foer]; M=[o for o in ny if o.type=='MESH']; bpy.context.view_layer.update(); Q=np.array([o.matrix_world@Vector(c) for o in M for c in o.bound_box]); return M,Q.min(0),Q.max(0)
def saet(navn,st,hoej):
    """st = [(hus, u, afstand fra vaeg), ...]"""
    try: M,lo,hi=model(navn)
    except Exception as e: print('mangler',navn,str(e)[:60]); return
    s=hoej/(hi[2]-lo[2]); c=Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2])); from mathutils import Matrix
    B=[(o,o.matrix_world.copy()) for o in M]
    for q,(i,u,d) in enumerate(st):
        p=Hus(i).p(u,.0 if d>.56 else .10,d); T=Matrix.Translation(p)@Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Scale(s*r.uniform(.9,1.1),4)@Matrix.Translation(-c)
        for o,mw in B:
            n=o if q==0 else o.copy()
            if q: sc.collection.objects.link(n)
            n.parent=None; n.matrix_world=T@mw
saet('potted_plant_01',[(0,-1.15,.34),(2,1.18,.36),(5,-.75,.34),(7,2.4,.36)],1.05); saet('potted_plant_02',[(0,1.2,.36),(4,-1.2,.36),(6,1.25,.34),(3,.1,.36)],.85); saet('potted_plant_04',[(1,-.75,.36),(2,-1.2,.36),(4,1.2,.36),(7,-.7,.36)],.7); saet('planter_box_01',[(1,2.3,.36),(6,-2.4,.36)],.5); saet('painted_wooden_bench',[(3,1.2,.62)],.9); saet('painted_wooden_chair_01',[(5,1.0,.7)],.95); saet('wooden_ladder',[(1,.2,.2)],2.2)
# ---------- himmel og kamera
f,vink,styrke={'dag':('kloofendal_48d_partly_cloudy_puresky',float(os.environ.get('SOL','205')),1.0),'gylden':('belfast_sunset_puresky',float(os.environ.get('SOL','150')),float(os.environ.get('HIM','1.0'))),'nat':('qwantani_dusk_2_puresky',0.,.35)}[LYS]
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; T=w.node_tree; e=T.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.path.join(HER,f+'.hdr')); mp=T.nodes.new('ShaderNodeMapping'); tc=T.nodes.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value=(0,0,math.radians(vink)); T.links.new(tc.outputs['Generated'],mp.inputs[0]); T.links.new(mp.outputs[0],e.inputs[0]); T.links.new(e.outputs[0],T.nodes['Background'].inputs[0]); T.nodes['Background'].inputs[1].default_value=styrke
if GYL:                                                                          # solnedgangshimmel: orange ved hustagene, lilla foroven
    se=T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(tc.outputs['Generated'],se.inputs[0]); cr=T.nodes.new('ShaderNodeValToRGB'); E=cr.color_ramp.elements; E[0].position=.05; E[0].color=(1.55,.62,.26,1); E[1].position=.95; E[1].color=(.50,.42,.88,1); q=E.new(.45); q.color=(1.35,.60,.55,1); q=E.new(.68); q.color=(.85,.52,.80,1); T.links.new(se.outputs[2],cr.inputs[0])
    mu=T.nodes.new('ShaderNodeVectorMath'); mu.operation='MULTIPLY'; T.links.new(e.outputs[0],mu.inputs[0]); T.links.new(cr.outputs[0],mu.inputs[1]); T.links.new(mu.outputs[0],T.nodes['Background'].inputs[0])
a=np.empty(len(e.image.pixels),np.float32); e.image.pixels.foreach_get(a); a=a.reshape(e.image.size[1],e.image.size[0],4)[...,:3].sum(-1); j=np.unravel_index(a.argmax(),a.shape); print('solen i billedet: azimut %.0f hoejde %.0f'%(j[1]/a.shape[1]*360-180,j[0]/a.shape[0]*180-90),'top %.0f'%a.max())
if GYL:                                                                          # lav, varm sol fra oestnordoest (azimut 60, 30 grader over jorden), himlen fra solnedgangen
    ld=bpy.data.lights.new('s','SUN'); ld.angle=math.radians(1.2); ld.color=(1.,.50,.20); ld.energy=float(os.environ.get('SOLS','9')); lo=bpy.data.objects.new('s',ld); sc.collection.objects.link(lo); az,ho=math.radians(60),math.radians(31); lo.rotation_euler=Vector((-math.sin(az)*math.cos(ho),-math.cos(az)*math.cos(ho),-math.sin(ho))).to_track_quat('-Z','Y').to_euler()
ca=bpy.data.cameras.new('k'); ca.type='PANO'; co=bpy.data.objects.new('k',ca); sc.collection.objects.link(co); sc.camera=co; co.location=(0,0,1.55); co.rotation_euler=(pi/2,0,0)
q=ca if hasattr(ca,'panorama_type') else ca.cycles; q.panorama_type='EQUIRECTANGULAR'; LA0,LA1=-65,90
for nm,v in (('latitude_min',math.radians(LA0)),('latitude_max',math.radians(LA1)),('longitude_min',-pi),('longitude_max',pi)): setattr(q,nm,v)
re=sc.render; re.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
re.resolution_x=BR; re.resolution_y=int(round(BR*(LA1-LA0)/360)); re.resolution_percentage=100; re.threads_mode='FIXED'; re.threads=TR; re.image_settings.file_format='OPEN_EXR'; re.image_settings.color_depth='16'; re.filepath=UD+'.exr'; sc.view_settings.view_transform='Raw'
t0=time.time(); print('flader',sum(len(q[1]) for q in P.values())); bpy.ops.render.render(write_still=True); print('render %.0f s'%(time.time()-t0))
im=bpy.data.images.load(UD+'.exr'); im.colorspace_settings.name='Non-Color'; b,h=im.size; a=np.empty(b*h*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(h,b,4)[::-1,:,:3]; np.save(UD,np.clip(a,0,60000).astype(np.float16)); os.remove(UD+'.exr'); print(a.shape,'middel',a.mean((0,1)))
