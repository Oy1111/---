VL=sc.view_layers[0]
PI=math.pi
# t, kamera, mål, brændvidde, rul(°), blænde
K=[
(0.0,(.050,.095,1.63),(0,.450,1.385),40,-3,4),
(1.3,(.044,.105,1.625),(0,.450,1.388),40.5,-2,4),
(2.55,(.014,.190,1.588),(.006,.452,1.400),39,-1,5.6),
(3.35,(.012,.198,1.584),(.008,.452,1.398),40,0,5.6),
(4.35,(.034,.215,1.545),(.020,.440,1.372),40,2,5.6),
(5.15,(.036,.213,1.543),(.021,.440,1.372),41,2,5.6),
(6.75,(.012,.188,1.586),(.004,.452,1.392),40,1,5.6),
(8.0,(.016,.150,1.602),(.004,.452,1.378),41,1,4),
(9.1,(.42,-.25,1.76),(.05,1.4,1.42),42,-1,2.8),
(10.3,(.56,-1.55,1.80),(.28,9,1.55),44,0,2.4),
(12.6,(.56,-1.75,1.80),(.28,10,1.55),52,0,2.4),
(14.1,(.55,-1.85,1.80),(.28,10,1.55),52,0,2.4),
(15.5,(.52,-1.0,1.86),(.20,12,1.70),25,0,4),
(16.3,(.2,-2.2,3.6),(0,13,5.6),25,0,5.6),
(17.55,(0,-3.4,7.6),(0,18,6.6),25,0,8),
(18.75,(.2,.2,9.3),(0,22,7.2),23,2,8),
(19.5,(1.6,4.2,8.9),(-7,15.5,9.2),25,-3,8),
(20.0,(.5,3.6,8.2),(-.6,24,7.2),23,0,8),
(20.45,(.4,4.4,7.6),(.2,24,6.8),23,1,8),
(21.0,(2.1,7.0,4.0),(.25,9.6,2.2),28,4,4),
(21.65,(.85,9.25,1.78),(.02,7.2,1.70),36,0,2.4),
(22.35,(.25,9.75,1.76),(-1.2,8.0,1.74),36,0,2.8),
(22.85,(-.9,9.75,1.76),(-6.7,9.55,1.86),36,0,2.8),
(23.75,(-1.6,9.75,1.76),(-6.7,9.65,1.84),37,0,2.8),
(24.85,(-2.7,14.2,1.72),(-6.7,14.7,1.72),36,0,2.8),
(25.45,(-4.55,14.95,1.72),(-6.7,15.0,1.72),36,1,2.8),
(25.95,(-4.35,15.0,1.70),(-6.6,15.4,1.55),35,-8,3.5),
(26.45,(-2.6,15.3,1.25),(-2.0,18.2,.25),30,-58,4),
(26.75,(-.75,15.6,.20),(-.1,20.5,1.0),28,-18,4),
(27.15,(-.55,15.9,.24),(.75,21.4,2.7),30,3,4),
(28.2,(-.05,17.2,1.2),(.88,21.5,3.75),33,0,4),
(29.4,(.62,18.35,2.7),(.9,21.5,3.85),34,0,4),
(30.1,(.80,18.7,3.05),(.9,21.5,3.80),35,0,4),
(30.42,(.82,18.8,3.1),(.9,21.5,3.75),35,0,4),
(31.0,(.25,20.6,3.1),(.3,27,2.1),24,180,5.6),
(31.65,(-.05,23.3,2.2),(0,29.5,1.2),28,360,4),
(32.2,(0,25.35,1.30),(0,29.5,1.18),35,360,2.8),
(33.2,(0,25.55,1.28),(0,29.5,1.16),36,360,2.8),
(33.75,(0,25.9,.62),(0,28.7,-.30),34,360,2.8),
(34.25,(.05,26.2,.55),(0,28.6,-.42),34,360,2.8),
(34.75,(1.25,28.7,1.15),(.35,32.6,.8),32,360,2.8),
(35.4,(.40,31.0,1.38),(0,33.45,.80),35,360,4),
(36.35,(.30,31.2,1.32),(0,33.5,.80),35,360,4),
(37.35,(.1,33.0,1.7),(0,40.5,9.5),26,360,5.6),
(37.95,(.15,34.3,1.8),(0,41.5,8.0),26,360,5.6),
(38.95,(.30,36.35,1.62),(0,39.6,.92),35,360,2.8),
(39.75,(.22,36.75,1.55),(0,39.75,.98),36,360,2.8),
(40.75,(.10,38.45,1.38),(0,40.05,1.20),42,360,2.2),
(41.05,(.10,38.6,1.40),(0,40.05,1.20),42,360,2.2),
(41.48,(1.0,41.0,2.4),(.1,43.9,.2),30,360,4),
(41.86,(.06,43.50,2.95),(0,44.45,0),32,360,5.6),
(42.6,(.02,43.65,2.85),(0,44.50,0),32,360,5.6),
(43.15,(0,45.4,1.35),(0,51,1.30),36,360,2.8),
(44.2,(0,46.0,1.32),(0,51.2,1.32),38,360,2.8),
(45.2,(0,45.2,1.75),(0,52.5,2.6),28,360,4),
(46.1,(0,45.6,1.85),(0,53,2.7),27,360,4),
(47.4,(.05,50.2,1.65),(0,56.5,1.3),30,360,2.8),
(48.3,(.10,54.0,2.15),(0,57.9,.70),32,360,2.8),
(49.25,(.0,54.9,2.25),(0,58.0,.72),35,360,2.8),
(49.45,(0,61.9,1.70),(0,68,2.25),27,360,4),
(50.75,(0,63.6,1.72),(0,69,2.25),28,360,4),
(51.2,(.05,69.0,1.85),(0,77,1.75),29,360,2.8),
(51.75,(.40,75.2,1.72),(.28,84,1.50),35,360,2.4),
(52.45,(.42,76.7,1.76),(.36,88,1.48),40,360,2.4),
(52.95,(.44,79.0,1.84),(.30,86,1.40),38,360,2.4),
(53.30,(.36,79.95,1.80),(.02,80.75,1.36),36,359,2.8),
(53.62,(.14,80.07,1.67),(0,80.450,1.385),38,358,4),
(54.0,(.056,80.09,1.632),(0,80.450,1.385),39.5,357,4),
(54.5,(.050,80.095,1.63),(0,80.450,1.385),40,357,4),
(54.8,(.050,80.095,1.63),(0,80.450,1.385),40,357,4)]
TOTAL=54.5;YE=80.0;SH=[0.]
_t=np.array([k[0] for k in K]);_P=PC(_t,np.array([k[1] for k in K]));_T=PC(_t,np.array([k[2] for k in K]));_L=PC(_t,np.log([k[3] for k in K]));_R=PC(_t,[k[4] for k in K]);_A=PC(_t,[k[5] for k in K])
def camset(t):
    tt=t-TOTAL if t>52 else t;p=V(_P(t));g=V(_T(t));h=.12 if t<9 else .35 if t<52 else lerp(.35,.12,lin(t,53,53.8));p.y-=SH[0];g.y-=SH[0]
    hx=lambda a,b:math.sin(tt*a+b)+.5*math.sin(tt*a*2.3+b*2)
    p=p+V((hx(.9,0),hx(.7,2),hx(1.1,4)))*.012*h;g=g+V((hx(.8,1),0,hx(1.3,3)))*.02*h
    CAM.location=p;d=(g-p);CAM.rotation_quaternion=Q(d.normalized(),math.radians(float(_R(t))))@d.to_track_quat('-Z','Y')
    cam.lens=math.exp(float(_L(t)));cam.dof.focus_distance=max(.2,d.length if t<9 or t>15.4 else lerp(d.length,16.,eio(lin(t,10.4,11.4)))) ;cam.dof.aperture_fstop=float(_A(t))
    if 21.0<t<22.2: cam.dof.focus_distance=(V(HE.rig.location)+V((0,0,1.7))-p).length
    if 33.3<t<34.5: cam.dof.focus_distance=4.4
    if 34.55<t<37: cam.dof.focus_distance=(V((0,33.5,.4))-p).length
    if t>51.4: cam.dof.focus_distance=lerp(lerp(3.2,9.5,eio(lin(t,51.9,52.5))),d.length,eio(lin(t,52.9,53.35)))
def ik(c,sd,tgt,pole):
    """to-leds-IK i figurens rum -> retninger for overarm/underarm"""
    s=c.joint(sd+'Arm');l1=(c.head0[sd+'ForeArm']-c.head0[sd+'Arm']).length;l2=(c.head0[sd+'Hand']-c.head0[sd+'ForeArm']).length
    d=V(tgt)-s;D=min(d.length,(l1+l2)*.999);n=d.normalized();a=(l1*l1-l2*l2+D*D)/(2*D);h=math.sqrt(max(0,l1*l1-a*a));p=V(pole);p=(p-n*p.dot(n)).normalized();e=s+n*a+p*h
    return tuple(e-s),tuple(s+n*D-e)
flick=lambda t,s=0:.82+.12*math.sin(t*23+s)+.10*math.sin(t*37.3+s*2.1)+.08*math.sin(t*11.1+s*.7)
def hits(t,ts,dec=.25): return max([math.exp(-(t-x)/dec) for x in ts if t>=x] or [0])
BEAT=.801496
def setJ(t):
    rv=float(np.interp(t,[3.95,4.05,4.50,4.82,5.10],[.52,.60,.76,.86,1.]));gl=lin(t,3.95,4.05)*(1-.80*eio(lin(t,5.2,6.4)))*(1-lin(t,7.6,8.2));PH['J']=rv;PH['K']=float(gl);PH.update_tag()
def holdpose(t,k,Y):
    """helten holder polaroiden. t er tid i forhold til billede 0 (negativ i slutningen)"""
    br=.004*math.sin(t*1.7);rt=dict(Head=(lerp(.42,-.03,k),0,.02*math.sin(t*.6)),Neck=(lerp(.16,0,k),0,0),Spine2=(br*3,0,0));a=stand();HE.pose(a,rt)
    c0=V((0,.450,1.335));c1=V((-.20,.30,.98));pc=c0.lerp(c1,k)+V((0,0,.004*math.sin(t*1.3)))
    PH.location=pc+V((0,Y,0));PH.rotation_euler=(lerp(-.70,-1.15,k)+.02*math.sin(t*.9),lerp(0,.15,k),lerp(-.03,.35,k)+.02*math.sin(t*.7))
    R=PH.rotation_euler.to_matrix();tw=hold(HE,a,R,pc,lambda w:V((-w.x,-w.y,w.z)),k,None,dict(tw=-.8,wy=.045,wz=-.157))
    if 'RightHand' in tw: tw['RightHand']*=1-k
    return a,rt,(0,.25*k),tw
def state(t):
    en0=lin(t,49.5,49.62)*(1-lin(t,50.8,51.2))
    f=int(t*30+.001);camset(t);C=CAM.location;VD=V(_T(t))-C;VD.normalize()
    # --- figurer ---
    HE.show(True)
    br=.004*math.sin(t*1.7)
    PH.hide_render=not(t<10.2 or t>52.5)
    if t<15.3:
        HE.place(0,0,0,PI);a,rt,cu,tw=holdpose(t,eio(lin(t,8.3,9.7)),0);HE.pose(a,rt,curl=cu,twist=tw);setI(PH,eio(lin(t,6.65,8.1)));setJ(t)
    elif t<27:
        y=7.2*eio(lin(t,15.3,21.9))*1. if False else np.interp(t,[15.3,16.2,21.2,21.8],[0,.7,6.9,7.2]);amp=min(1,lin(t,15.3,15.9))*(1-eio(lin(t,21.1,21.8)))
        HE.place(0,y,0,PI if False else lerp(PI,PI*1.0,0));a,r,bob=walk(y/1.46,amp);s_=stand()
        for q in s_: a[q]=tuple(V(s_[q]).normalized().lerp(V(a.get(q,s_[q])).normalized(),amp))
        if amp<.02:
            for q in ('LeftFoot','RightFoot'): a.pop(q,None)
        up=eio(lin(t,20.7,21.6))*(1-eio(lin(t,22.0,22.5)));tw=eio(lin(t,22.05,22.55));open_=up
        for sd,sg in (('Left',1),('Right',-1)):
            for q,v in ((sd+'Arm',(sg*.42,-.16,-1)),(sd+'ForeArm',(sg*.35,-.75,-.55)),(sd+'Hand',(sg*.3,-.9,-.05))): a[q]=tuple(V(a[q]).normalized().lerp(V(v).normalized(),open_*.75))
        jolt=.10*hits(t,[21.67],.12)
        HE.pose(a,dict(Head=(lerp(0,-.50,up)+jolt,0,.95*tw),Neck=(-.16*up,0,.35*tw),Spine=(jolt,0,.03),Spine2=(-.08*up,0,.12*tw)),hips=(0,0,bob*amp),curl=(.3,.3))
        if t>23.6: HE.show(False)
    elif t<35.0:
        HE.place(0,29.5,0,0);a=stand(arm=.15);HE.pose(a,dict(Head=(.03-.10*eio(lin(t,32.3,32.8)),0,.02*math.sin(t)),Spine2=(br*4,0,0)),curl=(.4,.4))
    elif t<41.8:
        HE.place(0,40.16,-.60,0)
        v_=eio(lin(t,39.7,40.8));a=dict(LeftArm=(.62,-.38,-.50),RightArm=(-.62,-.38,-.50),LeftForeArm=(.10,-.95,.10),RightForeArm=(-.10,-.95,.10),LeftHand=(.05,-.9,-.35),RightHand=(-.05,-.9,-.35),LeftUpLeg=(.10,-1,.30),RightUpLeg=(-.10,-1,.30),LeftLeg=(0,-.8,-.7),RightLeg=(0,-.8,-.7))
        HE.pose(a,dict(Spine=(-.22,0,0),Spine1=(-.05,0,0),Neck=(lerp(-.05,.10,v_),0,0),Head=(lerp(-.30,.20,v_),0,.04*math.sin(t*.8)*(1-v_)),),curl=(lerp(.35,1.25,v_),lerp(.35,1.25,v_)))
        if t<36.4: HE.show(False)
    elif t<50.6: HE.show(False)
    else:
        q_=t-50.6;v0=1.05;T1=1.55;T2=2.75;dst=v0*T1+v0*(T2-T1)/2;y0=YE-dst
        y=y0+(v0*q_ if q_<T1 else v0*T1+v0*(q_-T1)-v0*(q_-T1)**2/(2*(T2-T1)) if q_<T2 else dst)
        k2=eio(lin(t,52.45,53.15));am=.92*(1-lin(t,52.5,53.3));HE.place(-.10*(1-k2),y-SH[0],0,PI);w_,r,bob=walk(y/1.40,am);s_=stand()
        for q in s_: w_[q]=tuple(V(s_[q]).normalized().lerp(V(w_.get(q,s_[q])).normalized(),am/.92))
        if am<.05: w_.pop('LeftFoot',None);w_.pop('RightFoot',None)
        if k2>0:
            a,rt,cu,tw=holdpose(t-TOTAL,0,y-SH[0]);b_=dict(w_)
            for q in a: b_[q]=tuple(V(w_[q]).normalized().lerp(V(a[q]).normalized(),k2)) if q in w_ else a[q]
            HE.pose(b_,dict(rt,Head=(lerp(.10,.42,k2),0,.02*math.sin((t-TOTAL)*.6)),Neck=(.16*k2,0,0),Spine=(r['Spine'][0]*(1-k2),0,r['Spine'][2]*(1-k2)*am)),hips=(0,0,bob*am/.92),curl=(.45*(1-k2),.45*(1-k2)),twist={q:v*k2 for q,v in tw.items()})
            PH.hide_render=t<52.95
        else: HE.pose(w_,dict(r,Head=(.10,0,0)),hips=(0,0,bob*am/.92),curl=(.45,.45))
        setI(PH,1-eio(lin(t,53.45,54.25)));setJ(0)
    if t<15.3 or t>16: pass
    # vennen + hans lygte
    if t<16.2 or t>49.9:
        VE.show(True)
        if t<16.2:
            fy=11.5+66*eio(lin(t,14.25,15.65));on=lin(t,11.20,11.26)*(0 if 11.31<t<11.37 else 1)*(1-lin(t,15.85,16.05));wv=eio(lin(t,12.1,12.5))*(1-eio(lin(t,13.7,14.2)));px,lx=.42,-.55
        else: fy=91.;on=1.;wv=eio(lin(t,51.75,52.15));px,lx=.62,1.45
        VE.place(px,fy,0,0 if t<16.2 else .05);a=stand();q=math.sin(t*9)*.35
        for n_,v in (('LeftArm',(.75,-.1,.35)),('LeftForeArm',(.15+q,-.1,1.)),('LeftHand',(.05+q*1.5,-.1,1.))): a[n_]=tuple(V(a[n_]).normalized().lerp(V(v).normalized(),wv))
        VE.pose(a,dict(Spine2=(br,0,0)),curl=(lerp(.35,.03,wv),.35));FE.location=(lx,fy+.75,0);FB.location=(lx,fy+.75,3.40);FL_.location=(lx+.1,fy-2.3,2.75);aim(FL_,(px,fy+.1,.9));setI(FN[0],on*(60*(1+6*lin(t,14.4,15.4)) if t<16.2 else 70));lset(FL_,on*(1300*(1+3*lin(t,14.4,15.4)) if t<16.2 else 1300));show(FN,True);FB.hide_render=True
        if on<=0: VE.show(False)
    else: VE.show(False);lset(FL_,0);FB.hide_render=True;show(FN,False)
    # --- lygter og vinduer ---
    dim=1.0
    show(CLK,t>15.8)
    for i,(x,y,l,b) in enumerate(LAMPS):
        e=1.
        if t<17: e=1-lin(t,14.5+max(0,y)*.0135,14.56+max(0,y)*.0135)
        elif t<26.6: e=0
        elif t<36.4: e=lin(t,26.7+abs(y-18)*.012,26.75+abs(y-18)*.012)*(1 if t<30.4 or t>31.95 else (.25+.75*(math.sin(t*70+i)>.0)))
        elif t<42.5: e=.12
        elif t<49.3: e=.25*(1-lin(t,48.7,48.95))
        else: e=(0 if 78<y<97 else .15+.75*lin(t,51.0,51.8))*(1-lin(t,52.9,53.4))+lin(t,52.9,53.4)
        near=abs(y-C.y)<34 and (y-C.y)>-14;lset(l,300*e if near else 0);setI(b[0],34*e)
    VL['vinduer']=float(np.interp(t,[0,14.4,15.5,17.6,26.6,27.2,30.4,31.95,36.6,37.6,41.2,43,44,48.7,48.95,49.4,49.6,51.4,54.0],[1,1,.12,.10,.10,.8,.8,.8,.3,.35,.15,.25,.12,.10,0,0,.5,.45,1]));VL['ring']=float(.30*hits(t,[33.38],.30)+.02);sk=float(np.interp(t,[0,14.5,15.6,17.5,18.6,20.1,26.5,27,36.4,37.8,39.5,41,42.8,44.4,45.4,48.7,48.95,49.5,49.65,51,52,53.8],[.26,.30,.34,.30,.35,.9,.7,.34,.26,.95,.6,.35,.30,.30,.62,.4,0,0,.55,.35,.28,.26]));SKYS.inputs[1].default_value=sk
    ti=lin(t,15.62,15.70)*(0 if 15.76<t<15.83 or 15.93<t<15.97 else 1)*(1+2.5*hits(t,[17.66],.12))*(1-lin(t,17.70,18.02));show(TI[:2],15.6<t<17.92);show(TI[2:],15.55<t)
    setI(TI[0],9*ti);setI(TI[1],6*ti*lin(t,16.1,16.15));lset(TIL,900*ti)
    for k,o in SG.items(): fl=1 if not(30.4<t<32) else (.1+1.3*(math.sin(t*61+len(k))>-.2));setI(o,(0 if 15.0<t<(18.6 if k=='neonlys' else 17.0) or 48.7<t<49.5 else .5 if t>36.4 and k!='frisor' else 1.)*fl*5.5)
    # --- ild ---
    for m,k,off in FM: m.node_tree.nodes[m['tex']].image=FIR[k][(f+off)%80]
    for F in FIRE:
        a=lin(t,F['t0'],F['t0']+.22)*(1-lin(t,F['t1'],F['t1']+1.2));o=F['o']
        if a<=0 or t>36.5 or (V(F['p'])-C).dot(VD)<-6:
            if not o.hide_render:o.hide_render=True
            if F['l']:lset(F['l'],0)
            continue
        o.hide_render=False;p=F['p'];d=C-V(p);o.rotation_euler=(0,0,math.atan2(d.x,-d.y));g=eo(a);o.scale=(F['w']*(.4+.6*g),1,F['h']*(.15+.85*g));bo=1+1.3*hits(t,[F['t0']],.22);setI(o,F['I']*bo*(.55 if t>26.6 else 1))
        if F['l']: lset(F['l'],F['e']*a*flick(t,F['ph'])*bo*(.45 if t>26.6 else 1))
    # nøgle/kantlys på helten
    if t<8.6: PL.location=(.30,.02,1.95);aim(PL,(0,.45,1.33));lset(PL,5.5)
    elif t>52.9: yy=YE-SH[0];PL.location=(.30,yy+.02,1.95);aim(PL,(0,yy+.45,1.33));lset(PL,5.5*lin(t,52.9,53.5))
    else: lset(PL,0)
    if 20.5<t<23.6: KEY.location=(1.3,9.0,2.3);aim(KEY,(0,7.2,1.6));KEY.data.color=(1,.62,.35);lset(KEY,75*flick(t));RIM.location=(-1.0,5.4,2.6);aim(RIM,(0,7.2,1.6));RIM.data.color=(1,.5,.25);lset(RIM,110*flick(t,3))
    elif 8.6<=t<20: KEY.location=(-1.6,1.8,2.7);aim(KEY,(0,0,1.6));KEY.data.color=(1,.88,.8);lset(KEY,16*(1-lin(t,14.6,15.4))+.02);RIM.location=(1.8,2.2,2.9);aim(RIM,(0,0,1.5));lset(RIM,32*(1-.55*lin(t,14.6,15.4)))
    elif 31<t<35: KEY.location=(-1.9,27.0,2.6);aim(KEY,(0,29.5,1.4));KEY.data.color=(1,.92,.88);lset(KEY,85 if t<33.1 else 85+170*lin(t,33.1,33.6));RIM.location=(1.6,31.6,3.0);aim(RIM,(0,29.5,1.4));RIM.data.color=(1,.7,.7);lset(RIM,120)
    elif 50.9<t: KEY.location=(-1.5,HE.rig.location.y-2.6,2.6);aim(KEY,(-.1,HE.rig.location.y,1.4));KEY.data.color=(1,.45,.7);lset(KEY,60*(1-.6*lin(t,51.6,53))*(1-lin(t,53.0,53.6)));RIM.location=(1.4,HE.rig.location.y+2.5,2.8);aim(RIM,(-.1,HE.rig.location.y,1.3));RIM.data.color=(1,.88,.75);lset(RIM,420*(1-lin(t,52.9,53.5)))
    else: lset(KEY,0);lset(RIM,0)
    # rammer brænder
    for p,i,n in FR:
        t0=22.43+(.0 if i in(0,3) else .35 if i in(1,4) else .82);setI(p,1.35*lin(t,t0+.12,t0+2.6)**.9)
    if 22.45<t<26.3: KEY.location=(-3.2,max(9.6,C.y-.6),2.9);aim(KEY,(-6.7,max(9.6,C.y),1.7));lset(KEY,(120 if t<23.5 else lerp(120,45,lin(t,23.5,24.2)))*flick(t))
    if 49.4<t<51.2: KEY.location=(C.x-1.2,C.y+.3,3.2);aim(KEY,(0,67.5,1.2));KEY.data.color=(1,.35,.75);lset(KEY,420*en0*(.6+.4*hits((t-49.61)%BEAT,[0],.25)))
    # lommelygte
    if 23.3<t<26.5:
        ty=float(np.interp(t,[23.3,23.75,24.15,24.5,24.72,24.95,25.6],[9.6,11.2,12.5,13.4,15.9,15.0,15.0]));tz=float(np.interp(t,[23.3,23.75,24.15,24.5,24.72,24.95,25.6],[1.5,2.1,1.35,2.2,1.4,1.72,1.72]))
        TORCH.location=(C.x+.35,C.y-.55,1.5);aim(TORCH,(-6.7,ty,tz));TORCH.data.spot_size=lerp(.40,.62,lin(t,24.9,25.4)) if t<25.5 else .62;lset(TORCH,1150*(1-lin(t,26.1,26.5))*(1 if t>25.3 else 1+.0))
    else: lset(TORCH,0)
    # ur
    q=float(np.interp(t,[27.27,27.45,28.09,28.25,28.87,29.12],[0,.25,.25,.5,.5,1.]));q=0 if t<27.27 else q
    n_=max(1e-4,q);co=np.zeros((NW+2,3),np.float32);an=np.linspace(0,2*PI*n_,NW+1);co[1:,0]=.405*np.sin(an);co[1:,2]=.405*np.cos(an);WD.vertices.foreach_set('co',co.ravel());WD.update();WO.hide_render=q<=0
    sp=max(0,t-29.70);an=2*PI*q if t<29.7 else 2*PI*(1+sp**2*3.6);MH.rotation_euler=(0,an,0);HH.rotation_euler=(0,.6+an/12,0);setI(UR,1.35*(1 if t>26.75 else .02));setI(WO,1.0+1.5*hits(t,[27.29,28.11,28.89,29.75],.2));lset(UL,30 if 26.7<t<32 else 0)
    # lysspor
    for o,p,v in TR:
        a=lin(t,31.75,32.1)*(1-lin(t,34.5,35.0));o.hide_render=a<=0
        if a>0: o.location=(0,((t-31)*46*v+p*78)%78-34+8,0);setI(o,16*a)
    for l in TRL: lset(l,130*lin(t,31.8,32.1)*(1-lin(t,34.4,34.9))*flick(t*1.7,l.location.x))
    # stol
    s_on=34.45<t<37.6;show(CHN,s_on);vis=t>35.98 and not(36.05<t<36.10)
    for o in CHN: o.visible_camera=vis;o.visible_glossy=True
    lset(CHL,7500*lin(t,34.42,34.50)*(1-lin(t,36.9,37.4)))
    # kar
    on=36.6<t<42.0;show(TUB,on);ve=eio(lin(t,40.0,40.83));lset(GL,(900*lin(t,37.7,37.95)*(1+1.2*hits(t,[37.83],.25)))*(1-ve*.75) if on else 0);lset(GL2,14*(1-ve*.3) if on else 0);lset(GK,110*(1+1.8*ve) if on else 0);lset(GB,150 if on else 0)
    for l in (GL,GL2,GK,GB): l.data.color=(1,lerp(.72,.16,ve),lerp(.32,.10,ve))
    hp=HE.joint('Head');HM=Q((0,0,1),HE.rig.rotation_euler.z).to_matrix()
    for i,e in enumerate(HEYE):
        e.hide_render=not(40.6<t<41.7)
        if not e.hide_render: sg=1 if i else -1;o_=HE.D['Head']@V((sg*.0325-.002,-.1225,.0985));e.location=V(HE.rig.location)+HM@(hp+o_);setI(e,4*lin(t,40.7,40.86))
    # had
    HAD.hide_render=not(41.0<t<43.6);setI(HAD,float(np.interp(t,[41.15,41.42,41.62,41.80,42.03,42.32],[0,.16,.32,.47,.49,1.12])));lset(HL,90*lin(t,41.2,42.3)*(1-lin(t,43.2,44)) if t<44 else 0)
    # fjender + skov
    fo=42.2<t<48.35
    for i,(c,x,y) in enumerate(FOE):
        c.show(fo)
        if fo:
            w_=lin(t,46.15+i*.05,46.75+i*.05);yy=y+max(0,t-46.45-i*.05)*1.55;tn=eio(w_);sd_=(-1,-1,1,-1,1)[i];xx=x*(1+.3*lin(t,46.4,48))+sd_*2.6*eio(lin(t,46.9,48.2));c.place(xx,yy,0,PI*tn*(1 if i%2 else -1)-sd_*.55*eio(lin(t,46.8,47.2)))
            if w_>.3: a,r,bob=walk(yy/1.45+i*.23,1.)
            else: a=stand(arm=.17);a.update(LeftForeArm=(.05,-.35,-1),RightForeArm=(-.05,-.35,-1));r={};bob=0
            c.pose(a,dict(r,Head=(.12-.12*lin(t,43.7,43.85),0,.05*math.sin(t*.9+i))),hips=(0,0,bob),curl=(1.0,1.0))
    for c,sg,o in EYES:
        o.hide_render=not(fo and t<46.7)
        if not o.hide_render: o.location=V(c.rig.location)+Q((0,0,1),c.rig.rotation_euler.z)@(c.joint('Head')+c.D['Head']@V((sg*.0325-.002,-.1215,.0975)));setI(o,(34 if t>43.82 else 0)*(1-lin(t,46.2,46.5)))
    tr=44.2<t<49.45
    for e,o,s_,t0 in TREE:
        k=lin(t,t0,t0+1.35);o.hide_render=not(tr and k>0)
        if k>0: g=1-(1-k)**3;g*=1+.06*math.sin(k*9)*(1-k);e.scale=(s_*.62*max(.05,g**1.4),s_*.62*max(.05,g**1.4),s_*.80*max(.03,g))
    dk=1-lin(t,48.72,48.95)
    lset(SKL,(6500 if t<44.6 else lerp(6500,11000,lin(t,44.6,45.6)))*dk if fo or tr else 0);lset(SKF,(170 if t<44.5 else lerp(170,2200,lin(t,44.6,45.6)))*dk if fo or tr else 0);lset(SKR,3200*lin(t,46.8,47.6)*dk if tr else 0);show(BN,46.0<t<49.45)
    # fest
    pa=t>49.3
    show([DB],pa);en=lin(t,49.5,49.62)*(1-lin(t,51.0,51.6))
    for i,(c,x,y,ph) in enumerate(CROWD):
        c.show(pa)
        if pa:
            b=(t/BEAT*2+ph*.25)%1;j=abs(math.sin(PI*b));arm=.18*math.sin(t*7.8+ph*6);c.place(x+(.35*math.copysign(1,x)*lin(t,50.8,51.5) if abs(x)<.9 else 0),y,0,ph*5.5+math.sin(t*1.2+ph*9)*.4)
            a=stand();up=1 if i%3!=1 else 0
            for sd,sg in (('Left',1),('Right',-1)):
                kn=.30*(1-j);a[sd+'UpLeg']=(sg*.10,-kn,-1);a[sd+'Leg']=(sg*.04,kn*1.1,-1)
                if up or sd=='Left': a[sd+'Arm']=(sg*.38+arm,-.25,.85);a[sd+'ForeArm']=(sg*.05+arm*1.4,-.20,1);a[sd+'Hand']=(arm*2,-.1,1)
                else: a[sd+'ForeArm']=(-sg*.3,-.9,.2);a[sd+'Hand']=(-sg*.3,-.8,.4)
            c.pose(a,dict(Head=(.16*j-.12,0,.2*math.sin(t*3+ph*7)),Spine=(.05*j,0,.10*math.sin(t*3.9+ph*5))),hips=(.04*math.sin(t*3.9+ph*5),0,-.055*(1-j)),curl=(.5,.5))
    lset(dn,5200*en if pa else 0);DISKO_MAP.inputs['Rotation'].default_value=(0,0,t*.9);DB.rotation_euler=(0,0,t*.9);setI(DB,t*9)
    for i,l in enumerate(DL):
        aim(l,(1.8*math.sin(t*2.1+i*1.7),68.5+1.5*math.cos(t*1.7+i),.8));lset(l,9500*en*(.55+.45*hits((t-49.61)%BEAT,[0],.25)) if pa else 0)
# ---------- render ----------
RS=float(os.environ.get('RES','1'))
def setup(spp,w=int(W_*RS),h=int(H_*RS)):
    r=sc.render;r.engine='CYCLES';r.resolution_x=w;r.resolution_y=h;r.resolution_percentage=100;c=sc.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.06;c.adaptive_min_samples=4;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    try:c.denoising_quality='BALANCED'
    except Exception:pass
    c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=1;c.transparent_max_bounces=10;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4;c.sample_clamp_direct=0;c.use_light_tree=True;c.blur_glossy=.5
    r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','4'));sc.view_settings.view_transform='Raw' if False else 'Standard';VL.use_pass_z=True
    s=r.image_settings
    try:s.media_type='MULTI_LAYER_IMAGE'
    except Exception:pass
    s.file_format='OPEN_EXR_MULTILAYER';s.color_depth='16';s.exr_codec='DWAA'
HARD=((8.2,9.4),(14.9,16.2),(20.4,22.5),(25.4,27.1),(30.3,32.0),(34.2,35.0),(36.4,37.0),(38.2,38.8),(41.0,42.1),(42.5,43.1),(49.3,52.0),(52.9,53.7))
def framelist():
    ev=list(range(0,1635,2))+[1634];od=[i for i in range(1,1635,2) if any(x<=i/30<=y for x,y in HARD)]
    L=[i for i in ev if i%16==0]+[i for i in ev if i%16==8]+[i for i in ev if i%8==4]+[i for i in ev if i%4==2]+od;return list(dict.fromkeys(L))
def go(ts,out,spp=8):
    setup(spp);os.makedirs(out,exist_ok=True)
    for t in ts:
        fn=f'{out}/{int(round(t*30)):05d}.exr'
        if os.path.exists(fn): continue
        a=time.time();state(t);b=time.time();sc.render.filepath=fn[:-4]+'_tmp.exr';bpy.ops.render.render(write_still=True);os.replace(fn[:-4]+'_tmp.exr',fn);print('T',round(t,2),'state',round(b-a,2),'render',round(time.time()-b,2),flush=True)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='s': go([float(x) for x in sys.argv[3:]],sys.argv[2],int(os.environ.get('SPP','8')))
    if m=='pre':
        SH[0]=YE;setup(int(os.environ.get('SPP','8')));os.makedirs(sys.argv[2],exist_ok=True)
        for i in range(1625,1635): state(i/30);sc.render.filepath=f'{sys.argv[2]}/{i:05d}.exr';bpy.ops.render.render(write_still=True);print('T',i,flush=True)
    if m=='f': k,n=map(int,sys.argv[3:5]);go([i/30 for i in framelist()[k::n]],sys.argv[2],int(os.environ.get('SPP','5')))
    if m=='r': a,b,st=map(int,sys.argv[3:6]);go([i/30 for i in range(a,b,st)],sys.argv[2],int(os.environ.get('SPP','8')))
if __name__=='__main__' and sys.argv[1]=='cam':
    o=[]
    for i in range(0,1652*2):
        t=i/60;camset(t);R=CAM.rotation_quaternion.to_matrix();o.append([*CAM.location,*[R[a][b] for a in range(3) for b in range(3)],cam.lens,cam.dof.focus_distance,cam.dof.aperture_fstop])
    np.save(S+'w/cam.npy',np.array(o,np.float64));print('cam',len(o))
