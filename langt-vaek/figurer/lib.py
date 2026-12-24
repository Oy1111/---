import bpy,math,numpy as np,os
from mathutils import Vector as V,Quaternion as Q,Matrix as M,Euler
import os
S=(os.environ.get('ARBEJDE') or os.path.dirname(os.path.abspath(__file__)))+'/';GLB=os.environ.get('FIGURGLB') or next((p for p in (S+'bl/out',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../.claude/skills/3d-lyric-stil/figurer')) if os.path.isdir(p)),S+'bl/out')   # kroppene fra mk.py; de fire faerdige (dreng1, dreng2, hero, ven) ligger i 3D-skillet
def V3(x,y,z): return V((x,y,z))
def lerp(a,b,k): return a+(b-a)*k
def lin(t,a,b): return 0. if t<=a else 1. if t>=b else (t-a)/(b-a)
def eio(k): return k*k*(3-2*k)
def eo(k): return 1-(1-k)**3
class Char:
    """MakeHuman-figur med mixamo-rig. Poser gives som retninger i figurens eget rum: +x=dens venstre, -y=frem, +z=op"""
    def __init__(s,key,coll=None,name=None):
        b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=GLB+f'/{key}.glb');n=[o for o in bpy.data.objects if o not in b]
        s.rig=[o for o in n if o.type=='ARMATURE'][0];s.mesh=[o for o in n if o.type=='MESH' and o.parent==s.rig];
        for o in n:
            if o.type=='MESH' and o not in s.mesh: bpy.data.objects.remove(o,do_unlink=True)
        s.pb=s.rig.pose.bones;s.pre='mixamorig:'
        if s.pre+'Hips' not in s.pb: s.pre=[b.name for b in s.pb if b.name.endswith('Hips')][0][:-4]
        for b in s.pb: b.rotation_mode='QUATERNION'
        s.R0={b.name[len(s.pre):]:b.bone.matrix_local.to_quaternion() for b in s.pb};s.head0={b.name[len(s.pre):]:b.bone.head_local.copy() for b in s.pb}
        s.names=[b.name[len(s.pre):] for b in s.pb]
        s.par={b.name[len(s.pre):]:(b.parent.name[len(s.pre):] if b.parent else None) for b in s.pb}
        # glTF-import: knoglens Y-akse peger mod barnet
        s.dir0={}
        for n_ in s.names:
            ch=[c for c in s.names if s.par[c]==n_];r=s.R0[n_]@V((0,1,0))
            pick={'Hips':'Spine','Spine2':'Neck','LeftHand':'LeftHandMiddle1','RightHand':'RightHandMiddle1'}.get(n_) or (ch[0] if len(ch)==1 else None)
            if pick in s.names: r=(s.head0[pick]-s.head0[n_]).normalized()
            s.dir0[n_]=r
        s.rig.rotation_mode='XYZ'
    def pose(s,aim={},rot={},hips=(0,0,0),hipq=None,curl=(.35,.35),twist={}):
        D={}
        for b in s.names:   # forælder før barn (rækkefølge fra rig)
            p=s.par[b];Qp=D.get(p,Q()) if p else Q()
            q=Qp.copy()
            if b=='Hips' and hipq: q=hipq@q
            if b in rot: q=(Qp@Euler(rot[b],'XYZ').to_quaternion()@Qp.inverted())@Qp
            if b in aim:
                d=V(aim[b]).normalized();c=Qp@s.dir0[b];q=c.rotation_difference(d)@Qp
                if b in twist: q=Q(d,twist[b])@q
            for sd,cu in (('Left',curl[0]),('Right',curl[1])):
                if b.startswith(sd+'Hand') and b!=sd+'Hand' and 'Thumb' not in b:
                    # bøj om knoglens lokale tværakse
                    ax=(s.R0[b]@V((1,0,0)));q=Qp@Q(ax,cu)
                elif b.startswith(sd+'HandThumb'): q=Qp@Q(s.R0[b]@V((1,0,0)),cu*.35)
            D[b]=q
            R0=s.R0[b];B=(R0.inverted()@(Qp.inverted()@q)@R0);s.pb[s.pre+b].rotation_quaternion=B
        s.D=D
        s.pb[s.pre+'Hips'].location=s.R0['Hips'].inverted()@V(hips)
    def place(s,x,y,z=0,yaw=0): s.rig.location=(x,y,z);s.rig.rotation_euler=(0,0,yaw)
    def joint(s,b):
        """ledets position i figurens rum (FK)"""
        p=s.par[b]
        if p is None: return s.head0[b]+V((0,0,0))
        return s.joint(p)+s.D[p]@(s.head0[b]-s.head0[p])
    def show(s,on,cam=True):
        for m in s.mesh: m.hide_render=not on;m.visible_camera=cam
def stand(br=0,arm=.13,lean=0):
    return dict(LeftArm=(arm,-.04+lean,-1),RightArm=(-arm,-.04+lean,-1),LeftForeArm=(arm*.55,-.22,-1),RightForeArm=(-arm*.55,-.22,-1),LeftHand=(arm*.3,-.2,-1),RightHand=(-arm*.3,-.2,-1),
      LeftUpLeg=(.075,-.02,-1),RightUpLeg=(-.075,.02,-1),LeftLeg=(.05,.05,-1),RightLeg=(-.05,.05,-1))
def walk(ph,amp=1.):
    """gangcyklus. ph i skridt-par (0..1)"""
    A={}
    for sd,sg,o in (('Left',1,0),('Right',-1,.5)):
        a=2*math.pi*(ph+o);th=(.40*math.cos(a)+.04)*amp                     # lår frem/tilbage
        kn=(.12+.95*max(0,math.sin(a+math.pi+.35))**2*(1 if math.sin(a+math.pi+.35)>0 else 0)+.10*math.cos(a)**2)*amp
        A[sd+'UpLeg']=(sg*.055,-math.sin(th),-math.cos(th));l=th-kn;A[sd+'Leg']=(sg*.03,-math.sin(l),-math.cos(l))
        f=l*.55+(.20*max(0,math.cos(a)))*amp;A[sd+'Foot']=(sg*.12,-math.cos(f)*1.,-.55+math.sin(f)*1.1)
        ar=-.42*math.cos(a)*amp;A[sd+'Arm']=(sg*.14,-math.sin(ar),-math.cos(ar));e=ar+.32+.22*max(0,-math.cos(a));A[sd+'ForeArm']=(sg*.05,-math.sin(e),-math.cos(e));A[sd+'Hand']=(sg*.02,-math.sin(e+.1),-math.cos(e+.1))
    bob=-.025*math.cos(4*math.pi*ph)*amp-.02
    R=dict(Spine=(-.05,.0,.07*math.sin(2*math.pi*ph)),Spine1=(0,0,-.07*math.sin(2*math.pi*ph)))
    return A,R,bob
def noise_img(): pass
