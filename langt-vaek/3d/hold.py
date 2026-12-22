# hænder om polaroiden: bruges af action.py. Alt i figurens rum; foto-rum: x højre, z op, +y = bagside
FI=('Index','Middle','Ring','Pinky')
def hold(HE,a,R,pc,W2C,k=0,off=None,P={}):
    """R=foto-rotation (verden), pc=foto-centrum (verden), W2C: verdens-vektor -> figurrum. k: højre hånd slipper"""
    tw={}
    for sd,sg in (('Left',-1),('Right',1)):
        if sd=='Right' and k>=1: continue
        w_=pc+R@V((sg*P.get('wx',.125),P.get('wy',.045),P.get('wz',-.150)))
        u,fo=ik(HE,sd,W2C(w_),(-sg*P.get('px',.75),.25,-1.))
        hd=W2C(R@V((-sg*P.get('hx',.38),P.get('hy',-.05),1.)))
        b=dict(a);t_={sd+'Arm':u,sd+'ForeArm':fo,sd+'Hand':hd}
        for q,(dx,dy) in zip(FI,((.10,.02),(.30,.02),(.50,.02),(.72,.02))):
            for j,m in ((1,0),(2,.10),(3,.2)): t_[f'{sd}Hand{q}{j}']=W2C(R@V((-sg*(dx+m),dy-.02*j,1.)))
        for j,(x,y,z) in P.get('th',((1,(.35,-.8,.7)),(2,(.85,-.42,.6)),(3,(.95,.05,.45)))): t_[f'{sd}HandThumb{j}']=W2C(R@V((-sg*x,y,z)))
        for q,v in t_.items(): a[q]=v if (sd=='Left' or q not in a) else tuple(V(v).normalized().lerp(V(a[q]).normalized(),k))
        tw[sd+'Hand']=sg*P.get('tw',1.2)
    return tw
