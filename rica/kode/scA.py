"""Scene 1-5: inde i piñataen, enken, adressen, doeren, Tango, WhatsApp, fart paa, de fire steder."""
from film import *
def lystid(t):
    """dag -> solnedgang -> nat"""
    t=t%TOT; g=sm(17.,24.5,t); n=sm(34.,41.,t); return (1-g,g*(1-n),n)
AZ0=90.
def rum(t,az,ti=8.,fov=52.,rul=0.,ryk=(),slor_=1.6,ly=None,bunke=(),maengde=1.,ek=1.,ph=0.):
    """gaarden med lidt levende kamera. ryk = [(tid, styrke)] stoed fra slagene -> (billede, kamera, lys)"""
    s=sum(q[1]*math.exp(-(t-q[0])*7.5)*math.sin((t-q[0])*46) for q in ryk if 0<=t-q[0]<.7); s2=sum(q[1]*math.exp(-(t-q[0])*7.5)*math.cos((t-q[0])*39) for q in ryk if 0<=t-q[0]<.7); k=Kamera(az+.55*vifte(t,1+ph,.35)+s*.35,ti+.45*vifte(t,3+ph,.3)+s2*.5,fov,rul+.25*vifte(t,5+ph,.3)+s*.30); ly=ly or lystid(t); L=lys_paa(k,ly); I=gaard(k,ly,slor_,ek); jord(I,k,t,ly,maengde,bunke); k.ryk=(s*7.,s2*8.); return I,k,L
def ryst(I,k,z=1.): 
    dx,dy=k.ryk; return I if abs(dx)+abs(dy)<.6 else affin(I,1.012,dx*z,dy*z)
# ---------- 1: inde i piñataen
@mem(2)
def _indre():
    """papmaché indefra: avisstrimler og pap i moerke, og gloedende sprækker"""
    r=np.random.default_rng(6)
    def g(c):
        c.clear(skia.Color(122,92,58))
        for i in range(210):
            x,y=r.uniform(-60,W+60),r.uniform(-60,H+60); w,h=r.uniform(160,380),r.uniform(80,150); c.save(); c.translate(x,y); c.rotate(r.uniform(-80,80)); f=r.uniform(.62,.90); av=r.random()<.62; col=(f,f*.96,f*.86) if av else (f*.80,f*.62,f*.42); c.drawRect(skia.Rect.MakeXYWH(-w/2+5,-h/2+7,w,h),pn((0,0,0),.30,0,6)); c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),pn(col))
            if av:
                for j in range(int(h/13)):
                    yy=-h/2+11+j*13
                    for q in range(int(w/92)): c.drawRect(skia.Rect.MakeXYWH(-w/2+9+q*92,yy,80*(r.uniform(.6,1) if j%5==4 else 1),5.5),pn((.18,.17,.16),.62))
            c.restore()
    a=til_lin(lav(W,H,g,SK)[...,:3]); n=stoej(512,21,6,4); n=cv2.resize(n,(BH,BH))[:BH,:BW] if BW<=BH else n; return a*(.55+.9*n[...,None])
@mem(1)
def _spraekker():
    """tynde, gloedende sprækker i papmacheen, hvor solen siver ind"""
    r=np.random.default_rng(12); P=[]
    def gren(c,x,y,a,n,b):
        p=skia.Path(); p.moveTo(x,y)
        for i in range(n):
            a+=r.normal(0,.55); l=r.uniform(16,44); x+=math.cos(a)*l; y+=math.sin(a)*l; p.lineTo(x,y)
            if r.random()<.16 and b>1.6: gren(c,x,y,a+r.choice([-1,1])*r.uniform(.6,1.1),int(n*.5),b*.62)
        q=pn((1,1,1)); q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(b); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,q)
    m=lav(W,H,lambda c:[gren(c,*z) for z in ((40,1560,-.5,16,4.2),(1050,1240,2.6,13,3.4),(1010,240,1.9,12,3.),(90,820,.9,10,2.8),(620,1840,-1.9,11,3.6))],SK)[...,3]; return m+hslor(m,7*SK)*.9+hslor(m,40*SK)*.9
def _ordhul(tekst,x,y,fs,rot,skrift=STEN):
    def g(c): c.save(); c.translate(x,y); c.rotate(rot); skriv(c,tekst,0,fs*.36,skrift,fs,pn((1,1,1)),0,4); c.restore()
    return lav(W,H,g,SK)[...,3]
@mem(8)
def _hul(i): return (np.dstack([_ordhul('HUN',372,344,205,-5),_ordhul('ER',742,312,205,-5)]),_ordhul('SKØR',560,620,330,5),_ordhul('SKØR',500,960,400,-6),_ordhul('SKØR',545,1330,470,4))[i]
def _straaler(M,x=W/2,y=H*.46,n=22,l=.62):
    """lysstraaler ind gennem hullerne, mod os"""
    q=4; m=cv2.resize(M,(BW//q,BH//q),interpolation=cv2.INTER_AREA); o=np.zeros_like(m)
    for i in range(n): z=1+l*(i/n)**1.2; c=np.float32([[z,0,(1-z)*x*SK/q],[0,z,(1-z)*y*SK/q]]); o+=cv2.warpAffine(m,c,(m.shape[1],m.shape[0]))*(1-i/n)**1.3
    o=cv2.GaussianBlur(o/n,(0,0),1.6); return cv2.resize(o,(BW,BH),interpolation=cv2.INTER_LINEAR)
@scene(0.,zoomind,.36,m=.97,x=540,y=826,z=11.)
def s1(t):
    T=[o('skoer',i) for i in range(5)]; t=t if t<20 else t-TOT; I=_indre(); M=np.zeros((BH,BW),f32); lys=.052+.13*math.exp(-max(0.,t)*3.6); ry=0.; rz=0.
    for i,(k,tk) in enumerate(((0,T[0]),(1,T[2]),(2,T[3]),(3,T[4]))):
        if t>=tk-.01:
            m=_hul(k)
            if k==0: m=m[...,0]+m[...,1]*sm(0,.04,t-T[1]+.012)
            M=np.maximum(M,m*sm(0,.04,t-tk+.012)); lys+=(.022,.05,.07,.10)[k]; u=t-tk
            if k and u<.6: ry+=(20,30,46)[k-1]*math.exp(-u*9)*math.sin(u*52+.4); rz+=.035*k*math.exp(-u*8)
    X,Y=_xy(); v=np.clip(1.15-np.hypot((X-540)/760,(Y-900)/1180)**2*.75,.10,1)[...,None]; gl=hslor(M,34*SK)[...,None]; I=I*(lys*v+gl*np.array([.62,.50,.33],f32)*1.5); S=_straaler(M)[...,None]; spr=_spraekker(); I=I+spr[...,None]*np.array([1.9,1.35,.72],f32)*(.55+.30*math.sin(t*3.1)+.5*sum(math.exp(-(t-q)*6) for q in T[2:] if t>q)); n=stoej(512,41,5,3); d=n[(Y*.32+t*40).astype(int)%512,(X*.32-t*26).astype(int)%512][...,None]; kant=np.clip(slor(M,3.2*SK)*(1-M)*3,0,1)[...,None]; I=I*(1-.6*kant)+kant*np.array([.55,.34,.14],f32)*.5
    I=I*(1-M[...,None])+np.array([2.6,2.35,1.85],f32)*M[...,None]; I=I+S*np.array([1.25,1.02,.66],f32)*(.35+1.1*d)*1.5
    r=np.random.default_rng(3)
    for i,tk in enumerate(T[2:5]):                                               # papirstoev efter hvert slag
        if 0<t-tk<1.2: knald(I,t,tk,(560,500,545)[i],(620,960,1330)[i],110,.75,seed=40+i,ns=0,farver=['#b98a55','#e9dfc6','#8d6a40','#ff2f8e','#ffc91f'],lys=dict(sc=(.9,.8,.6),am=(.12,.10,.08)),mod=1.5)
    return affin(I,1.02+rz,ry*.6,ry,ry*.05)
@functools.lru_cache(1)
def _xy(): return tuple(q.astype(f32) for q in np.meshgrid((np.arange(BW)+.5)/SK,(np.arange(BH)+.5)/SK))
# ---------- 2: ligesom Griselda Blanco = den sorte enke
@mem(1)
def _s2(): return Raekke([('helt',o('grisel',0)),('ligesom',o('grisel',1))],150,('roed','tyrk'),fs=150,seed=2),Raekke([('Griselda',o('grisel',2))],362,('sort',),fs=205,seed=5),Raekke([('Blanco',o('grisel',3))],1404,('roed',),fs=190,seed=4,bred=820),Haeng(edderkop(),540,1000,.80,L=1250,vug=.05,th=.1,slag=[(1.02,.9)])
@scene(1.06,spraeng,.46,m=.20,x=545,y=1180,n=26)
def s2(t):
    a,b,c,h=_s2(); I,k,L=rum(t,AZ0-3+3*ud3((t-1)/1.6),7,ryk=[(o('grisel',2),.5),(o('grisel',3),.7)]); d=(1-ud3((t-1.0)/.5))*-520; h.tegn(I,t,L,dy=d+18*slagpuls(t)); a.tegn(I,t,L,sving=.10*daemp(t-1.1,1.6,3)); b.tegn(I,t,L,sving=.12*daemp(t-1.1,1.4,3)); c.tegn(I,t,L); knald(I,t,.95,545,1180,360,1.1,seed=9,lys=L,ns=9,slik_='blandet'); return ryst(I,k)
# ---------- 3: giver mig adressen
@mem(1)
def _s3(): return Raekke([('Giver',o('adr',0)),('mig',o('adr',1))],170,('lilla','roed'),fs=210,seed=3),Raekke([('adressen',o('adr',2))],432,('groen',),fs=220,seed=8),Haeng(naal(),540,1010,1.0,L=1400,vug=.03,slag=[(3.02,.5)])
@scene(2.56,svirp,.22,m=.4,dx=1.)
def s3(t):
    a,b,h=_s3(); I,k,L=rum(t,135+4*(t-2.5),8,ryk=[(3.11,.9)]); u=t-2.72; y=-1100*(1-ud3(u/.38)) if u<.38 else 26*daemp(u-.38,3.2,6); h.tegn(I,t,L,dy=y); a.tegn(I,t,L); b.tegn(I,t,L); return ryst(I,k)
# ---------- 4: komme og banke paa
@mem(1)
def _s4(): return Raekke([('siger',o('kom',0)),('til',o('kom',1)),('mig',o('kom',2))],140,('pink','tyrk','lilla'),fs=140,seed=1),Raekke([('jeg',o('kom',3)),('skal',o('kom',4)),('komme',o('kom',5))],352,('groen','roed','blaa'),fs=150,seed=6),Raekke([('og',o('kom',6)),('banke',o('kom',7)),('på',o('kom',8))],1390,('lilla','pink','orange'),fs=170,seed=4),Haeng(doer(),540,972,.88,L=1500,vug=.012,th=-.10,slag=[(4.69,-.55,120,-40),(4.92,-.6,120,-40)],brud=5.30,om=(90,-60),kraft=1.05)
@scene(3.56,flagvask,.32,m=.4,farve='#0a9440',ret=1)
def s4(t):
    a,b,c,h=_s4(); I,k,L=rum(t,178+3*(t-3.5),8,ryk=[(4.69,.9),(4.92,1.),(5.30,1.6)]); h.tegn(I,t,L,dy=-700*(1-ud3((t-3.36)/.4))); [pind(I,t,q,650,930,1,lys=L,op=.12,ned=.15,sving=26,rek=6) for q in (4.69,4.92)]; pind(I,t,5.30,600,930,1,lys=L,op=.20); [slagglimt(I,t,q,640,920) for q in (4.69,4.92,5.30)]; knald(I,t,5.30,560,930,lys=L,seed=3); a.tegn(I,t,L); b.tegn(I,t,L); c.tegn(I,t,L); return ryst(I,k)
# ---------- 5: hun ringer til min Tango
@mem(1)
def _s5(): return Raekke([('Papi',o('papi',0)),('papi',o('papi',1))],150,('blaa','roed'),fs=220,seed=2),Raekke([('hun',o('papi',2)),('ringer',o('papi',3))],400,('groen','lilla'),fs=190,seed=7),Raekke([('til',o('papi',4)),('min',o('papi',5)),('Tango',o('papi',6)-.04)],1376,('tyrk','orange','pink'),fs=170,seed=5),Haeng(mobil(),540,1010,.80,L=1300,vug=.03,th=.18)
@scene(5.50,zoomind,.34,m=.45,x=560,y=900,z=4.)
def s5(t):
    a,b,c,h=_s5(); r=o('papi',3); ring=sum(math.exp(-max(0,t-q)*3.5) if t>=q else 0 for q in (r,r+.625,r-.625)); ring=min(1,ring); I,k,L=rum(t,222+3*(t-5.5),8,ryk=[(o('papi',6),.7)]); st=9*ring*math.sin(t*88); X,Y,_a,_d,_t=h.sted(t)
    for q in (r-.625,r,r+.3125,r+.625):                                          # ringeboelger af papir
        u=(t-q)/.55
        if 0<u<1:
            R=(290+330*ud3(u)); n=28; P=np.zeros((n,16),f32); g=np.arange(n)/n*2*pi+t*.6; P[:,0]=(X+np.cos(g)*R)*SK; P[:,1]=(Y+np.sin(g)*R*1.15)*SK; P[:,2]=-np.sin(g); P[:,3]=np.cos(g); P[:,5]=46*SK; P[:,6]=P[:,7]=15*(1-u)*SK+1; P[:,8:11]=FL[(np.arange(n))%6]*1.2; P[:,11]=1; P[:,12]=1; P[:,13]=.5; P[:,15]=1; B=np.dstack([I,np.ones((BH,BW),f32)]).astype(f32); _strim(B,P,_crepe(),3*SK,7*SK,.3); I=B[...,:3]
    h.tegn(I,t,L,dx=st,dy=st*.4,vind=1+3*ring); a.tegn(I,t,L); b.tegn(I,t,L); c.tegn(I,t,L); return ryst(I,k)
# ---------- 6: bombarderer min WhatsApp
BES=(('HVOR ER DU??',0),('hej',1),('er du vågen?',0),('SVAR!!',1),('???',0),('ring til mig',1),('hallo',0),('kom nu',1),('jeg ka se du er online',0),('Papi',1),('HALLO??',0),('hvor bliver du af',1),('ok',0),('♥♥♥',1))
@_c
def besked(i):
    s,g=BES[i]; w=bred(s,'inter-600',46)+76 if '♥' not in s else 230
    def f(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(14,10,w-28,84),30,30,pn((.86,.97,.79) if g else (1,1,1))); p=skia.Path(); x=w-16 if g else 16; d=1 if g else -1; p.moveTo(x-d*34,86); p.lineTo(x+d*8,100); p.lineTo(x-d*8,62); p.close(); c.drawPath(p,pn((.86,.97,.79) if g else (1,1,1)))
        if '♥' in s: [ikon(c,'red-heart',70+i_*46,54,42) for i_ in range(3)]
        else: skriv(c,s,w/2,68,'inter-600',46,pn((.07,.10,.10)),0)
    return Sprite(lav(w,108,f,1.4),w)
@mem(1)
def _s6(): return Raekke([('Bombarderer',o('whats',0))],160,('lilla',),fs=230,seed=2),Raekke([('min',o('whats',1)),('WhatsApp',o('whats',2))],1368,('roed','groen'),fs=170,seed=3),Haeng(whatsapp(),540,890,1.02,L=1300,vug=.02,th=.1,slag=[(7.80,.4,-150,40),(8.11,-.5,180,-60),(8.42,.6,0,80)],brud=8.74,om=(20,20))
@scene(7.57,svirp,.22,m=.45,dx=0.,dy=1.)
def s6(t):
    a,b,h=_s6(); hits=[7.80,8.11,8.42]; I,k,L=rum(t,266+3*(t-7.5),8,ryk=[(q,.8) for q in hits]+[(8.74,1.5)]); m=np.array(L['sc'])*.45+np.array(L['am'])*.7; h.tegn(I,t,L); r=np.random.default_rng(5); n=0
    for i in range(26):                                                           # beskederne flyver ind fra alle sider og rammer
        t0=7.66+i*.0405; s=besked(i%len(BES)); g=r.uniform(0,6.28); d=1150; rx,ry=540+r.uniform(-190,190),890+r.uniform(-210,210); u=(t-t0)/.30; q0=r.uniform(-.3,.3); kk=r.uniform(.62,.98)
        if u<0: continue
        if u<1: e=u*u; x,y=ln(rx+math.cos(g)*d,rx,e),ln(ry+math.sin(g)*d,ry,e); s.tegn(I,x,y,kk*ln(1.7,1.,u),q0*(1-u),1,1,1,m); continue
        n+=1; v=t-t0-.30; bo=eksp=0.
        x,y=rx,ry+0; tb=t-8.74
        if tb<0: s.skyg(I,x+8,y+12,kk,q0,.35,10); s.tegn(I,x,y,kk*(1+.12*math.exp(-v*14)),q0,1,1,1,m)
        else: x+=(rx-540)*tb*4.2; y+=(ry-890)*tb*3.4-420*tb+1500*tb*tb; s.tegn(I,x,y,kk*(1+tb),q0+tb*r.uniform(-7,7),math.cos(tb*r.uniform(3,9)),1,1,m)
    knald(I,t,8.74,560,910,lys=L,seed=8); a.tegn(I,t,L); b.tegn(I,t,L)
    tal=int(round(3+996*eio(kl((t-7.66)/1.0)))); sp=_tal(min(999,tal)); q=1+.10*slagpuls(t,.05,.25); sp.skyg(I,836,612+8,q*.9,0,.4,12); sp.tegn(I,836,612,q*.9,0,1,1,1,(1.1,)*3) if t<8.76 else None; return ryst(I,k)
@functools.lru_cache(40)
def _tal(n):
    s=str(n); w=max(120,bred(s,'inter-900',72)+64); return Sprite(lav(w+8,124,lambda c:(c.drawRoundRect(skia.Rect.MakeXYWH(4,4,w,116),58,58,pn('#ff2b2f')),skriv(c,s,w/2+4,88,'inter-900',72,pn((1,1,1)),0)),1.3),w+8)
@_c
def _hjul():
    """hjulet og stjernen paa koeleren, klippet ud af den tegnede Mercedes"""
    import bil as b; im=lav(1100,470,lambda c:b.tegn(c,'papir',550,440,1060,visning='side',gulv=False,sloer=1,lak='#d8106f'),2.); o_=[]
    for cx,cy,r in ((187,369,70),(80,250,17)):
        q=im[int((cy-r)*2):int((cy+r)*2),int((cx-r)*2):int((cx+r)*2)].copy(); n=q.shape[0]; X,Y=np.meshgrid(np.arange(n)+.5-n/2,np.arange(n)+.5-n/2); q[...,3]*=np.clip(n/2-1-np.hypot(X,Y),0,1); o_.append(Sprite(np.ascontiguousarray(q.astype(f32)),2*r))
    return o_
def plys(L): return np.array(L['sc'],f32)*.45+np.array(L['am'],f32)*.75
# ---------- 7: der skal fart paa
@mem(1)
def _s7(): return Raekke([('siger',o('fart',0)),('til',o('fart',1)),('mig',o('fart',2))],150,('groen','lilla','roed'),fs=150,seed=1),Raekke([('der',o('fart',3)),('skal',o('fart',4))],366,('blaa','pink'),fs=170,seed=5),Raekke([('fart',o('fart',5)),('på',o('fart',6))],1330,('roed','blaa'),fs=240,seed=9)
@scene(8.86,slag,.34,side=-1)
def s7(t):
    a,b,c=_s7(); u=t-8.8; v=ln(26,300,ind2(kl((t-9.2)/.5))); az=300-(26*(min(t,9.2)-8.8)+(0 if t<9.2 else 26*(t-9.2)+(300-26)*min(t-9.2,.5)**3/(3*.25)+(0 if t<9.7 else 274*(t-9.7)))); k=Kamera(az,7+.5*vifte(t,3),56,-2.2*sm(9.2,9.7,t)); ly=lystid(t); L=lys_paa(k,ly); I=gaard(k,ly,1.2); jord(I,k,t,ly); I=rblur(I,(v-20)*.62,0) if v>40 else I; x=ln(-560,520,ud3((t-8.86)/.62))+(0 if t<9.7 else 0)+26*math.sin(t*5.1); x+=1500*ind3(kl((t-10.18)/.34)); y=952+13*math.sin(t*23)+8*math.sin(t*37); B=lag(); snor(B,-60,690+math.sin(t*20)*4,W+60,664,8.); 
    for q in (-250,250): snor(B,x+q,684,x+q,y-110,5.)
    f=bil(); tegn(B,f,x,y,.93,th=math.pi*0+.14*math.sin(t*3),rul=.02*math.sin(t*9),t=t*2.2,lys=L,vind=3.2,inerti=.55,kig=None); over(I,rblur(B,v*.06,0) if v>120 else B); hj,st=_hjul(); g_=.14*math.sin(t*3); r_=.02*math.sin(t*9); w_=-(9*(t-8.8)+ (0 if t<9.2 else 30*(t-9.2)))
    for q in (187,803): X_,Y_=(q-550)*.93*math.cos(g_)+math.sin(g_)*62,(369-235)*.93; hj.tegn(I,x+X_*math.cos(r_)-Y_*math.sin(r_),y+X_*math.sin(r_)+Y_*math.cos(r_),.98,w_,math.cos(g_),1,1,plys(L)*1.2)
    X_,Y_=(80-550)*.93*math.cos(g_)+math.sin(g_)*30,(240-235)*.93; st.tegn(I,x+X_,y+X_*math.sin(r_)+Y_-6,1.25,r_,1,1,1,plys(L)*1.4)
    r=np.random.default_rng(2)
    for i in range(int(26*sm(9.15,9.7,t))):                                       # fartstriber af serpentiner
        q=(t*r.uniform(2.6,5)+r.random())%1; yy=r.uniform(420,1650); xx=ln(W+700,-900,q); P=np.zeros((1,16),f32); P[0]=[xx*SK,yy*SK,1,0,.02,r.uniform(260,620)*SK,9*SK,3*SK,*(FL[i%6]*1.4),1,1,.4,0,1]; Z=np.dstack([I,np.ones((BH,BW),f32)]).astype(f32); _strim(Z,P,_crepe(),0.,0.,0.); I=Z[...,:3]
    a.tegn(I,t,L,vind=1+2*sm(9.2,9.7,t),sving=.16*sm(9.2,9.7,t)); b.tegn(I,t,L,vind=1+2*sm(9.2,9.7,t),sving=.20*sm(9.2,9.7,t)); c.tegn(I,t,L,vind=1+2*sm(9.2,9.7,t),sving=.24*sm(9.2,9.7,t)); return I
# ---------- 8: Bogotá, Mexico, Fiji, Parikia
FLAGF=dict(colombia='lilla',mexico='groen',fiji='tyrk',greece='blaa')
class Landeflag(Flag):
    """et landeflag af papir med stedets navn skaaret ud forneden"""
    def __init__(s,land,navn,bund,b=500,h=520,seed=1):
        fs=104
        while bred(navn,STEN,fs,2.)>b-60: fs-=2
        Flag.__init__(s,'',bund,fs,hoej=h,b=b,m=30,moe=seed,seed=seed); im=lav(b,h,lambda c:(c.clipRect(skia.Rect.MakeXYWH(30,24,b-60,h-212),True),ikon(c,'flag-'+land,b/2,24+(h-212)/2,(b-60)*1.02 if (h-212)/(b-60)<.70 else (h-212)/.66,'twemoji')),SK)[:s.a.shape[0],:s.a.shape[1]]; s.billed=til_lin(im[...,:3]); s.bal=im[...,3]; p,tw=sti(navn,STEN,fs,2.); q=lav(b,h,lambda c:(c.translate((b-tw)/2,h-84),c.drawPath(p,pn())),SK)[...,3][:s.a.shape[0],:s.a.shape[1]]; s.cov=q; s.idx=np.zeros(s.a.shape,np.uint8); s.n=len(navn); k=cv2.GaussianBlur(q,(0,0),1.1*SK+.3); s.rids=np.clip(4*k*(1-k),0,1)**2.2; s.s_=np.ascontiguousarray(np.dstack([s.L,s.a,s.cov,s.rids]).astype(f32)); s.tekst=navn; ys,xs=np.nonzero(q>.4); s.sprite=[]
        for i,z in enumerate(navn):
            x=(b-tw)/2+bred(navn[:i],STEN,fs,0)+2*i; w=bred(z,STEN,fs); x0,x1=int(x*SK),int((x+w)*SK)+1; s.idx[:,x0:x1]=i; M=q[ys.min():ys.max()+1,x0:x1]
            s.sprite.append((np.dstack([np.zeros(M.shape+(3,),f32),M]).astype(f32),x+w/2,(ys.min()+ys.max())/2/SK))
    def vis(s,I,x,y,t,tid,lys,rul=0.,vind=1.,sk=1.):
        s.tegn(I,x,y,t,tid,lys,rul=rul,vind=vind,sk=sk); h,w=s.bal.shape; w_,h_=int((s.b*sk+90)*SK),int((s.h*sk+80)*SK); ox,oy=int(round((x-w_/SK/2)*SK)),int(round((y-20)*SK)); X=((np.arange(w_,dtype=f32)+.5)/SK-w_/SK/2)[None]; Y=((np.arange(h_,dtype=f32)+.5)/SK-20)[:,None]; co,si=math.cos(rul),math.sin(rul); U=X*co+Y*si; V=-X*si+Y*co; hh=s.h*sk; v=np.clip(V/hh,0,1.1); fs=s.seed*1.31; A=11*vind*sk; sv=A*v**1.35*(.62*math.sin(t*2.3+fs)+.38*np.sin(t*3.9+fs*2+U/hh*2.6)); lf=.10*vind*(1+math.sin(t*1.7+fs*3))*.5; U=(U-sv)/sk+s.b/2; Vv=V/sk*(1+lf*v*.55); uu=np.broadcast_to(U*SK-.5,(h_,w_)).astype(f32); vv=np.broadcast_to(Vv*SK-.5,(h_,w_)).astype(f32)
        C=cv2.remap(np.dstack([s.billed*s.bal[...,None],s.bal]).astype(f32),uu,vv,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); l=1+(.24*min(1.4,vind)*np.sin(U/s.b*7.5+v*2.2-t*3.1+fs)*v**.7+.13*np.sin(v*5.2-t*2.4+fs)); bag=lys.get('bag',0); K=(np.array(lys['am'],f32)*.95+np.array(lys['sc'],f32)*(.52+.3*bag)); C[...,:3]=C[...,:3]/np.maximum(C[...,3:],1e-3)*l[...,None]*K; C[...,3]*=.985; over(I,C,ox,oy); return I
@mem(1)
def _s8(): return [Landeflag('colombia','BOGOTÁ','#6a1fd0',seed=1),Landeflag('mexico','MEXICO','#d8106f',seed=2),Landeflag('fiji','FIJI','#1348dc',seed=3),Landeflag('greece','PARIKIA','#0a9440',seed=4)]
@scene(10.44,zoomud,.34,m=.4,z=2.2)
def s8(t):
    F=_s8(); T=[o('steder',i) for i in range(4)]; I,k,L=rum(t,330+2.5*(t-10.4),62-5*ud3((t-10.4)/2),60,ryk=[(q,.35) for q in T],slor_=1.3); m=np.array(L['sc'])*.5+np.array(L['am'])*.7; ly=[(290,196),(790,232),(286,800),(794,838)]; snoren(I,-60,170,W+60,214,30,5.,.9); snoren(I,-60,772,W+60,820,30,5.,.9)
    for i,(f,(x,y),q) in enumerate(zip(F,ly,T)):
        u=(t-q+.20)/.30; dy=-(900 if i<2 else 1500)*(1-ud3(u)) if u<1 else 0.; s_=.16*daemp(t-q-.08,1.9,3.2)*(1 if i%2 else -1); f.vis(I,x,y+dy,t,q+.02,L,rul=s_,vind=1.2) if u>0 else None
    p=(t-10.7)/1.75
    if 0<p<1:                                                                    # flyet flyver fra flag til flag
        x,y=ln(1450,-420,p),760-150*math.sin(p*pi)+26*math.sin(t*4); B=lag(); g=.06*math.sin(t*2.2)-.05; tegn(B,fly(),x,y,.62,th=.12,rul=g,t=t,lys=L,vind=2.,inerti=.5); s=_saslogo(); c_,s_=math.cos(g),math.sin(g); s.tegn(B,x+(-60*c_+72*s_*0)*.62,y+(62)*.62-6,.62,g,1,1,1,m); skygge(I,B[...,3],30,60,20,.3); over(I,B)
        for i in range(9): q=x+300+i*46; P=np.zeros((1,16),f32); P[0]=[q*SK,(y+18+10*math.sin(q*.03+t*6))*SK,1,0,0,30*SK,8*SK,8*SK,1.4,1.4,1.4,1,1,.4,1,1]; Z=np.dstack([I,np.ones((BH,BW),f32)]).astype(f32); _strim(Z,P,_crepe(),0.,0.,0.); I=Z[...,:3]
    return ryst(I,k)
@_c
def _saslogo(): return Sprite(lav(330,130,lambda c:(c.drawRoundRect(skia.Rect.MakeXYWH(2,2,326,126),18,18,pn('#ffffff')),logo(c,'sas',165,65,270,skygge=None,farve='#1a2fa0')),1.4),330)
__all__=[n for n in dir() if not n.startswith('__')]
