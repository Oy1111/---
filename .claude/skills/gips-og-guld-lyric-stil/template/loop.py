"""loop.py VERDEN a b UD [BxH xSPP] – loopet: kameraet dykker fra outroen ind i kæmpens øje, tårerne løber baglæns, og sidste frame går direkte over i frame 0.
   VERDEN = final (byen, som den står til sidst) eller start (verden, som den ser ud ved t=0). De to blandes i loopmix.py, mens ansigtet fylder hele billedet."""
import sys,time,os
os.environ['HALS']='1'
import film,finale
from film import *
N=1332; T=N/FPS; TA=54.42          # 55,5 s = 148 slag = 37 takter ved 160 bpm (ét slag er præcis 9 billeder), så takten går op
def E_(t): u=lin(t,TA,T); return u**3*(u*(u*6-15)+10)
# ---------- de to kameraer: slutningen af finalen (A) og filmens start (B) ----------
KA=[(50.30,(-.1,-33.5,10.4),(0,-2.,6.7),30,0,5.,30,-.02),(51.1,(.2,-46.5,15.6),(0,1.,6.9),34.5,0,6.,46,-.055),(53.2,(.5,-49.,16.4),(0,1.,7.0),36,0,6.,48,-.058),(55.2,(.7,-51.,17.),(0,1.,7.1),36.8,0,6.,50,-.060)]
def KB(E): return [(0.,E+Vector((-.55,-7.6,.25)),E+Vector((-.05,0,.05)),66,-1.5,.8,6.9,.075),(1.2,E+Vector((-.35,-7.1,.2)),E+Vector((-.03,0,.02)),66,-.8,.8,6.35,.075),(2.3,E+Vector((.0,-6.5,.05)),E+Vector((0,0,-.1)),66,0,.8,5.75,.075)]
class Kam:
    def __init__(s,K,seed):
        s.T=[k[0] for k in K]; A=np.array([[*k[1],*k[2],k[3],k[4],math.log(k[5]),k[6],k[7]] for k in K],float); s.P=PchipInterpolator(s.T,A,axis=0); s.D=s.P.derivative(); s.seed=seed
    def __call__(s,t):
        v=s.P(min(max(t,s.T[0]),s.T[-1]))
        if t<s.T[0]: v=v+s.D(s.T[0])*(t-s.T[0])       # kør baglæns ud af filmens første indstilling
        if t>s.T[-1]: v=v+s.D(s.T[-1])*(t-s.T[-1])
        p=Vector(v[:3]); g=Vector(v[3:6]); d=(g-p).length; w=.0042*d*min(1,v[6]/40); j=lambda k,sp: mnoise.noise(Vector((t*sp,k*7.7+s.seed,1.3)))
        p=p+Vector((j(0,.55),j(1,.5),j(2,.6)))*w*1.5; g=g+Vector((j(3,.6),j(4,.55),j(5,.6)))*w; q=(g-p).to_track_quat('-Z','Y')@Euler((0,0,R(v[7])+R(.25)*j(6,.4))).to_quaternion(); return p,q,float(v[6]),math.exp(v[8]),float(v[9]),float(v[10])
def dyk(E):
    A,B=Kam(KA,5),Kam(KB(E),0)
    def cam(t):
        e=E_(t); a=A(t)
        if e<=0: return a
        b=B(t-T); va,vb=a[0]-E,b[0]-E; ra,rb=va.length,vb.length; r=math.exp(mix(math.log(ra),math.log(rb),e)); p=E+va.normalized().lerp(vb.normalized(),e).normalized()*r; q0=lambda x:(E-x).to_track_quat('-Z','Y'); oa=q0(a[0]).inverted()@a[1]; ob=q0(b[0]).inverted()@b[1]
        if oa.dot(ob)<0: ob.negate()
        return p,q0(p)@oa.slerp(ob,e),math.exp(mix(math.log(a[2]),math.log(b[2]),e)),math.exp(mix(math.log(a[3]),math.log(b[3]),e)),r*mix(a[4]/ra,b[4]/rb,e),mix(a[5],b[5],e)
    return cam
def saet_kamera(ctx,F):
    cam=dyk(ctx.E); o=ctx.cam.o; c=o.data; X=[]; last=None
    for f in F:
        p,q,l,fs,fo,sh=cam(f/FPS)
        if last is not None and q.dot(last)<0: q.negate()
        last=q.copy(); X.append([*p,*q,l,fs,fo,sh])
    X=np.array(X); fr=[f+1 for f in F]
    for i in range(3): fc_write(o,'location',i,fr,X[:,i])
    for i in range(4): fc_write(o,'rotation_quaternion',i,fr,X[:,3+i])
    for i,k in enumerate(('lens','dof.aperture_fstop','dof.focus_distance','shift_y')): fc_write(c,k,0,fr,X[:,7+i])
# ---------- tårer, øjenlåg og lys spoler tilbage til t=0 ----------
def taare_t(t): return t if t<T-.87 else keys(t,[(T-.87,4.70),(T-.57,3.60),(T-.17,2.60),(T-.09,2.05),(60,2.05)])
REC={}
_tear=film.tear
def tear2(ctx,*a,**k):
    n=len(ctx.fx); r=_tear(ctx,*a,**k); g=ctx.fx[n]; ctx.fx[n]=lambda t: g(taare_t(REC.get('t',t))); return r
_A=film.A_giant
def A2(ctx):
    n=len(ctx.fx); _A(ctx); g=ctx.giant; lids=ctx.fx[n]
    def l2(t):
        t=REC.get('t',t); lids(t)
        if t>T-.87:
            u=ss(lin(t,T-.57,T-.15)); k=mix(.42,.95,u)
            for l in g.H.lidobjs: l.rotation_euler[0]=R(-62)*(1-k)+R(8)*k
            for e in g.H.eyes: e.rotation_euler=(R(4)*(1-u),0,0)
    ctx.fx[n]=l2
_L=film.lights
def L2(ctx):
    n=len(ctx.fx); _L(ctx); g=ctx.fx[n]; w=[x for x in ctx.sc.world.node_tree.nodes if x.type=='BACKGROUND']
    def H(): return [(x.data,'energy') for x in (ctx.L['key'],ctx.L['fill'],ctx.L['rim'],ctx.L['gf'],ctx.L['sun'],ctx.facelight)]+[(x.inputs[1],'default_value') for x in w]
    def f(t):
        if REC.get('start'): return g(0.)
        g(t); e=E_(t)
        if e>0:
            a=[getattr(o,k) for o,k in H()]; g(0.); b=[getattr(o,k) for o,k in H()]; g(t)
            for (o,k),x,y in zip(H(),a,b): setattr(o,k,mix(x,y,e))
    ctx.fx[n]=f
film.tear=tear2; film.A_giant=finale.A_giant=A2; film.lights=finale.lights=L2
def scene(verden):
    if verden=='start':
        REC['start']=True; ctx=film.scene_block(0,.1); fx=list(ctx.fx)
        def alle(t):
            REC['t']=t
            for g in fx: g(0.)
        ctx.fx=[alle]
    else: ctx=finale.scene_final(47.95,55.65)
    for q in [x for x in bpy.data.objects if x.name.startswith('car') and x.type=='EMPTY' and x.parent is None]:     # parkeret bil i billedkanten ligner en fejl
        for o in figs.collect(q): o.hide_render=True
    saet_kamera(ctx,range(1296,1336)); return ctx
if __name__=='__main__':
    verden,a,b,ud=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; st=int(sys.argv[5]) if len(sys.argv)>5 else 1; w,h,spp=[int(x) for x in (sys.argv[6] if len(sys.argv)>6 else '720x1280x5').split('x')]; q=time.time(); ctx=scene(verden); sc=ctx.sc; print('BUILD',round(time.time()-q,1),'øje',tuple(round(x,3) for x in ctx.E),flush=True)
    if verden=='final' and a<=1307:
        sc.render.resolution_x=720; sc.render.resolution_y=1280; sc.render.resolution_percentage=100; o=sc.camera; F=[];MM=[];PP=[]
        for f in range(1298,1334): sc.frame_set(f+1); dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); F.append(f); MM.append(np.array(e.matrix_world)); PP.append(np.array(e.calc_matrix_camera(dg,x=720,y=1280)))
        np.savez('fr/cam_loop.npz',f=np.array(F),M=np.array(MM),P=np.array(PP)); print('kamera gemt',flush=True)
    render(ctx,range(a,b,st) if st>0 else range(a,b,st),ud,w=w,h=h,spp=spp,depth=False); print('FÆRDIG',verden,a,b,flush=True)
