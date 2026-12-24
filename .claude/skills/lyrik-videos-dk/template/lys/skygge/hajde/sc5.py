from sc4 import *
# ------------------------------------------------ ting oven paa teksten (revne, plaster, krone): samme lys som muren
# ============================================================ 17 JEG HAR SET NOGEN PIGER: haenderne laver en filmramme, og pigerne glider forbi paa slaget
RAM=p((5,0,2,2),KN,KN,KN,(84,-2,0,-8,-12))
SKIFT=(38.89,39.484,40.078,40.672)
FORBI=(('hun2','braid01'),('hun3','bob02'),('hun2','afro01'))
def s17(t):
    S,A=vaeg('white_stucco',1.6,dx=.55,dy=.75);x,y=gitter();ab=ud(d_(t,38.46,38.80));vk=blod(d_(t,40.50,40.84));b=5*slag(t,SLAG,9);x0,x1,y0,y1=150-vk*560,930+vk*560,1075-vk*1200,1592+vk*700
    qx=np.maximum(x0-x,x-x1);qy=np.maximum(y0-y,y-y1);d=np.maximum(qx,qy);V=blod_np(.5-d/46);p_=sum(blod(d_(t,q-.11,q+.13)) for q in SKIFT);P_=np.ones((H,W),f32)
    for i,(hv,haar) in enumerate(FORBI):
        X=540+(i+1-p_)*980
        if -420<X<1500: q,T=hoved(hv,haar,X,1330+7*math.sin(5.3*t+i)-b,392,90,-2+2*math.sin(2.6*t+i),ned=3.);P_=np.minimum(P_,flade_skygge(q,T,3.2))
    u=(1-ab)*620+vk*760;st=720;Hs=skygge([han(RAM,-62-u,938-b,st,0,0,91),hun(RAM,1146+u,1722+b,st*1.04,0,0,-89)],s0=3.2,s1=14.)
    V=np.maximum(V,.38+.62*vk)*(.20+.80*P_)*Hs;return lyset(S,A,V,GYLDEN,op=1.08)
# ============================================================ 18 EN KVINDE SOM DIG: hun er der alene. Solen bliver lyseroed, og hans haand moeder hendes kind
LOEFT=p((2,8,16,10),KN,KN,KN,(34,34,30,34,40))
def s18(t):
    S,A=vaeg('white_stucco',1.6,dx=.3);kv=O('kvinde',5);di=O('kvinde',7);aa=ud(d_(t,40.62,41.05));V=np.clip(vindue_(560,1000,1000,1700,2,2,.03,-12.,.18,9.),0,1)*palme(t,((1150,200,900,160,-40,2),(-80,1700,900,-40,36,9)),18)
    x,y=gitter();
    if aa<1: r=mix(300,1900,aa);V=V*blod_np((r-np.hypot(x-540,y-1220))/90+.5)
    ind_=ud(d_(t,40.60,41.24));X=520+720*(1-ind_);st=640;kn=-2-7*bølge(t,di-.10,di+.16)+1.4*math.sin(1.6*t);q,T=hoved('hun','ponytail01',X,1112,st,90,kn,ned=3.);q=haar_vind(q,X,st,t);V=V*flade_skygge(q,T,3.4)
    kh=ud(d_(t,O('kvinde',3)-.10,di+.02))
    if kh>0: v_=520*(1-kh);V=V*skygge([han(LOEFT,1150+v_*.6,1948+v_,620,0,0,-41+1.2*math.sin(2*t))],s0=3.,s1=14.)
    return lyset(S,A,V,bl(GYLDEN,SOLNED,bølge(t,O('kvinde',1),kv+.1)))
# ============================================================ 19 LOYAL / MINE FEJL: knytnaeverne moedes. Muren revner gennem ordet, og hun saetter et plaster paa
_g19={}
def s19(t):
    S,A=vaeg('white_stucco',1.6,dx=.05,dy=.35);lo=O('fejl',2);fe=O('fejl',7);V=np.clip(vindue_(560,980,1040,1840,2,2,.03,9.,-.14,9.),0,1)*palme(t+30,((-70,1700,950,-34,-30,41),(1150,260,820,150,-32,43)),18);b=4*slag(t,SLAG,8)
    g=nogle(t,[(43.12,700.),(lo-.16,150.),(lo,0.),(lo+.10,16.),(lo+.24,3.),(44.48,3.),(44.98,760.)]);ry=9*math.sin(34*(t-lo))*math.exp(-7*(t-lo)) if t>lo else 0
    if g<740: V=V*skygge([han(NAEVE,170-g,1236+ry+b,600,0,0,90,True),hun(NAEVE,928+g,1250-ry+b,620,0,0,-90)],s0=3.,s1=13.)
    pl=fe+.40;k=nogle(t,[(fe+.02,1.),(pl,0.)]);_g19.update(pl=pl)
    if t>fe-.02:
        gr=p((2,18,24,14),(-2,20,24,14),(-3,70,80,50),(-5,80,86,55),(26,56,30,34,40));st=600;q=np.radians(-34);tx,ty=np.sin(q),-np.cos(q);z=760*k**1.4+nogle(t,[(pl,0.),(pl+.16,0.),(pl+.46,560.)]);tr=0;px,py=PLX+22,PLY+18;V=V*skygge([hun(ved(gr,led=(4,4)),px-tx*(st*.86+z),py-ty*(st*.86+z),st,0,0,-34)],s0=3.,s1=15.)
    _g19['V']=V;return lyset(S,A,V,bl(GYLDEN,SOLNED,.35))
PLY=1235;PLX=float(np.interp(1235,range(H),revne_x()))
def tekst19(L,ls,t):
    tekst(L,ls,t);fe=O('fejl',7);k=ud(d_(t,fe-.03,fe+.24))
    if k<=0: return L
    x,y=gitter();xc=revne_x()[:,None];pl=fe+.40;lukket=blod(d_(t,pl,pl+.16));fr=mix(-100,2150,k);bred=(17.*(1-.62*lukket))*np.clip((fr-y[:,:1])/260,0,1)*(1+.25*np.sin(y[:,:1]/170.));d=x-xc;hoej=(d>=bred)
    mx=np.where(hoej,x-bred,x)-.5;my=np.where(hoej,y-.7*bred,y)-.5;L2=cv2.remap(L,mx.astype(f32),my.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);gab=np.clip(d+.5,0,1)*np.clip(bred-d+.5,0,1);L2*=(1-gab*(.93-.30*np.clip(d/np.maximum(bred,1),0,1)))[...,None];kant=np.exp(-((d-bred-1.5)/1.6)**2)*np.clip(bred/6,0,1);L2*=(1+.55*kant)[...,None];L2*=(1-.42*np.exp(-np.clip(-d,0,None)/5.)*(d<0)*np.clip(bred/8,0,1))[...,None]
    def g(c):
        for y0,q in smaa_revner():
            z=np.clip((fr-y0-60)/330,0,1);n=int(z*(len(q)-1))
            if n<1: continue
            for i in range(n): c.drawLine(*q[i],*q[i+1],skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,StrokeWidth=5.2*(1-i/len(q))+1.2,StrokeCap=skia.Paint.kRound_Cap))
    m=gobo(g,.9,1);L2*=(1-.80*m)[...,None];m2=np.roll(m,(2,2),(0,1));L2*=(1+.35*np.clip(m2-m,0,1))[...,None]
    # puds, der drysser
    r=np.random.default_rng(3);u=t-fe
    for i in range(30):
        t0=.02+.20*r.random();y0=r.uniform(120,1500);x0=float(revne_x()[int(y0)])+r.normal(6,8);vx=r.normal(14,55);s=min(9.,r.gamma(2.,1.7)+1.2);w=u-t0;v=r.uniform(0,6.3);dv=r.normal(0,7);n=int(r.integers(3,6));f=r.uniform(.55,1.,n)
        if w>0:
            X,Y=x0+vx*w,y0+900*w*w+60*w
            if Y<H-12:
                a_=v+dv*w+np.arange(n)*6.283/n;P_=np.stack([X+s*f*np.cos(a_),Y+s*f*np.sin(a_)*.8],1);lk=L2[int(min(Y+8,H-1)),int(min(max(X+6,0),W-1))];cv2.fillPoly(L2,[np.round((P_+[6,8])*16).astype(np.int32)],tuple(float(z)*.5 for z in lk),cv2.LINE_AA,4);cv2.fillPoly(L2,[np.round(P_*16).astype(np.int32)],(.80,.66,.56),cv2.LINE_AA,4)
    L[:]=L2;kp=d_(t,fe+.12,pl)
    if kp>0: F,a=plaster();sk=1+.35*(1-blod(kp));F,a=drejet(F,a,-20+16*(1-kp),sk);q=_g19['V'];over(L,q,bl(GYLDEN,SOLNED,.35),F,a*min(1,kp*4),PLX+6+420*(1-ud(kp)),PLY+470*(1-ud(kp)),mix(70,3.5,blod(kp)))
    return L
# ============================================================ 20 MIN DRONNING OG MIG: en rigtig guldkrone lander paa hendes skygge, og de to moedes pande mod pande
_g20={}
def s20(t):
    S,A=vaeg('white_stucco',1.6,dx=.62,dy=.2);dr=O('dron',5);mi=O('dron',7);V=np.clip(vindue_(540,1010,1060,1780,2,2,.026,-7.,.12,9.),0,1)*palme(t+8,((-80,260,980,24,44,51),(1160,1660,880,-148,-32,53),(1150,120,760,150,-36,55)),17)
    st=412;km=blod(d_(t,mi-.36,mi+.02));xh=mix(590,826,km);tr=5*math.sin(24*(t-dr))*math.exp(-7*(t-dr)) if t>dr else 0;nk=-3+4*km+1.2*math.sin(1.7*t);y0=1300+1200*(1-ud(d_(t,45.86,46.24)))+tr;q,T=hoved('hun','ponytail01',xh,y0,st,-90,nk,ned=3.6);z=q.copy();z[:,0]=2*xh-z[:,0];z=haar_vind(z,xh,st,t,.8);z[:,0]=2*xh-z[:,0];V=V*flade_skygge(z,T,3.2)
    if km>0: xm=mix(-420,214,km);q2,T2=hoved('ham','short02',xm,1268-4*math.sin(2*t),438,90,3*km,ned=3.6);V=V*flade_skygge(q2,T2,3.2)
    _g20.update(V=V,x=xh,y=y0,nik=nk,st=st);return lyset(S,A,V,SOLNED,eks=1.02)
def tekst20(L,ls,t):
    tekst(L,ls,t);dr=O('dron',5);k=d_(t,dr-.30,dr+.01)
    if k<=0: return L
    g=_g20;st=g['st'];F,a=krone_(330);ko=ind(k);X=g['x']+.02*st;Y=g['y']-.625*st-560*(1-ko)-(16*abs(math.sin(14*(t-dr)))*math.exp(-9*(t-dr)) if t>dr else 0);F,a=drejet(F*1.15,a,7+20*(1-ko)+g['nik']*.6);return over(L,g['V']*0+.92,SOLNED,F,a*min(1,k*5),X,Y,mix(70,9,ko),moerk=.7)
