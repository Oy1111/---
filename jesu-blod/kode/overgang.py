"""overgangene: hver af dem bruges kun én gang, og de er alle lavet af noget fra scenen selv"""
import sC
from linje import font as skrift
from sC import *
def lag(f,t): s=ny();f(s.getCanvas(),t);return s.makeImageSnapshot()
SL_=skia.SamplingOptions(skia.FilterMode.kLinear)
def bill(c,im,z=1.,x=W/2,y=H/2,dx=0.,dy=0.,rot=0.,klip=None):
    """et faerdigt billede, zoomet z om (x,y) og flyttet (dx,dy)"""
    c.save();c.clipPath(klip,doAntiAlias=True) if klip is not None else None;c.translate(x+dx,y+dy);c.rotate(rot);c.scale(z,z);c.translate(-x,-y);c.drawImage(im,0,0,SL_);c.restore()
def kant(c,p,w=9,ud_=9): c.drawPath(p,mal(B,2*(w+ud_)));c.drawPath(p,mal(V,2*w))
def io(u,p=3): return .5*(2*u)**p if u<.5 else 1-.5*(2-2*u)**p
# 1. rummet -> computeren: skaermen vokser ud af rummet
def ov_skaerm(c,A,B_,u,t):
    k=io(u,2.4);bill(c,A,1+1.1*k,560,1000);x,y=mix(566,540,k),mix(1040,960,k);w,h=mix(44,580,k),mix(28,1010,k);P=ka(x-w,y-h,x+w,y+h,20*(1-k)+2);kant(c,P,9);bill(c,B_,mix(.16,1,k),540,960,x-540,y-960,-9*(1-k),P)
# 2. computeren -> doebefonten: flammerne aeder billedet
def _tunger(Y,h,t,s,b=150):
    X=np.arange(-30,W+31,9.);r=rng(s);p=(X/b+.35*np.sin(t*7+s)+.10*np.sin(X*.013+t*9))%1;n=np.floor(X/b+.35*np.sin(t*7+s)+.10*np.sin(X*.013+t*9)).astype(int);a=np.array([.55+.45*math.sin(i*2.7+s+t*5) for i in n]);return X,Y-h*np.abs(a)*(1-np.abs(2*p-1))**1.5
def ov_flammer(c,A,B_,u,t):
    c.drawImage(A,0,0);X,y1=_tunger(mix(H+260,-500,ud(lin(u,0,.62),1.4)),620,t,1,190);_,y2=_tunger(mix(H+500,-700,ind(lin(u,.34,1.),1.25)),460,t,5,230);y2=np.maximum(y2,y1+40);P=poly(np.r_[np.stack([X,y1],1),[(W+30,H+60),(-30,H+60)]]);kant(c,P,13);c.drawPath(P,mal(V));c.save();c.clipPath(P,doAntiAlias=True)
    for i,x in enumerate((90,300,520,740,960)): flamme(c,x,mix(H+500,-500,ind(lin(u,.24,.96),1.2))+(i%2)*150,900,320,t,i+20,True,True)
    c.restore();Q=poly(np.r_[np.stack([X,y2],1),[(W+30,H+60),(-30,H+60)]]);kant(c,Q,0,8);bill(c,B_,klip=Q)
# 3. doebefonten -> glasset: vi dykker ned i vandringen
def ov_dyk(c,A,B_,u,t):
    k=io(u,2.);c.drawImage(A,0,0);r=1240*k;P=kr(540,960,r,r*mix(.5,1,k));kant(c,P,20);bill(c,B_,mix(1.5,1,k),klip=P)
    for q in(.86,.70): c.drawPath(kr(540,960,r*q,r*q*mix(.5,1,k)),mal(V,14*(1-k)+.5)) if k<.96 else None
# 4. glasset -> ligemand: det roede skrumper ned i hans glas
def ov_draabe(c,A,B_,u,t):
    c.drawImage(B_,0,0);k=ud(u,1.9);z=mix(1,.055,k);x,y=mix(540,232,k),mix(1372,1690,k);P=kr(x,y,484*z);kant(c,P,3) if u<.97 else None;bill(c,A,z,540,1372,x-540,y-1372,-70*k,P)
# 5. ligemand -> svaer: skaalen flaekker billedet midt over
def ov_flaek(c,A,B_,u,t):
    c.drawImage(B_,0,0);Y=np.arange(-40,H+41,24.);X=540+16*np.sin(Y*.021)+10*np.sin(Y*.063);k=ind(u,1.8)
    for sg in(-1,1): P=poly(np.r_[np.stack([X,Y],1),[(540+sg*640,H+40),(540+sg*640,-40)]]);c.save();c.translate(540+sg*(20*min(1,u*6)+660*k),H);c.rotate(sg*9*k);c.translate(-540,-H);kant(c,P,10);bill(c,A,klip=P);c.restore()
# 6. svaer -> pillen: ind gennem munden
def ov_mund(c,A,B_,u,t):
    m=hp(748,1022,62);x,y=540+(640+(m[0]-PIV[0])*.8-540)*1.05,960+(1330+(m[1]-PIV[1])*.8-1040)*1.05;bill(c,A,math.exp(3.6*ind(lin(u,0,.72),1.5)),x,y,(540-x)*gl(u,0,.7),(960-y)*gl(u,0,.7))
    k=lin(u,.52,1.)
    if k>0: P=K([(540+math.cos(a)*1300*k*(1+.05*math.sin(5*a+t*9)),960+math.sin(a)*1300*k*(1+.05*math.sin(4*a-t*8))) for a in np.linspace(0,6.283,26,endpoint=False)]);kant(c,P,10);bill(c,B_,mix(.72,1,ud(k)),klip=P)
# 7. pillen -> halsen: en kaempe pille ruller hen over skaermen
def ov_rul(c,A,B_,u,t):
    x=mix(-560,1660,u*.6+.4*gl(u));c.drawImage(A,0,0);bill(c,B_,klip=ka(-60,-60,x,H+60));pille(c,x,960,7.6,90+13*math.sin(u*8-1),'')
# 10. forstod -> proptraekkeren: hokus pokus, en roegsky
_q=rng(9);SKY=[(x*216-20+_q.uniform(-50,50),y*230+_q.uniform(-50,50),_q.uniform(215,290)) for x in range(6) for y in range(9)]
def ov_puf(c,A,B_,u,t):
    c.drawImage(A if u<.5 else B_,0,0);L=[]
    for x,y,r in SKY:
        d=math.hypot(x-540,y-1150)/1250;k=ud(lin(u,d*.24,d*.24+.24),2.2) if u<.5 else 1-ind(lin(u,.52+d*.20,.52+d*.20+.28),1.7)
        if k>.01: L.append((540+(x-540)*(.35+.65*k) if u<.5 else x+(x-540)*.16*(1-k),1150+(y-1150)*(.35+.65*k) if u<.5 else y-120*(1-k),r*k))
    for x,y,r in L: c.drawPath(kr(x,y,r+9),mal(B))
    for x,y,r in L: c.drawPath(kr(x,y,r),mal(V))
    for i,(x,y,r) in enumerate(L):
        if i%2==0 and r>60: penst(c,[(x+math.cos(a)*r*.62,y+math.sin(a)*r*.62) for a in np.linspace(.2+i,2.5+i,9)],11,B,.4,.4)
    for i in range(14):
        a=i*.449+.2;d=220+950*ud(u,1.6)*(.7+.3*((i*7)%5)/4);s=(1-u)*62*(.6+.5*((i*3)%4)/3);x,y=540+math.cos(a)*d*.8,1150+math.sin(a)*d;P=K([(x,y-s,1),(x+s*.16,y-s*.16,1),(x+s*.7,y,1),(x+s*.16,y+s*.16,1),(x,y+s,1),(x-s*.16,y+s*.16,1),(x-s*.7,y,1),(x-s*.16,y-s*.16,1)]);flade(c,P,R,B,6)
# 11. proptraekkeren -> raekken: proppen flyver op i kameraet
def ov_prop(c,A,B_,u,t):
    c.drawImage(A if u<.42 else B_,0,0);x0,y0,s0,r0=sC.propbane(t);k=ind(lin(u,0,.42),1.5);f=ind(lin(u,.42,1.),1.7);prop(c,mix(x0,540,k),mix(y0,960,k)+3000*f,mix(s0,28,k),mix(r0,362,min(1,k*1.4))-7*f)
# 12. raekken -> titlen: ind paa etiketten
def ov_etiket(c,A,B_,u,t):
    k=io(u,2.2);z=mix(1,4.6,k);bill(c,A,z,540,1132,0,mix(0,-172,k));w,h=mix(130,590,k),mix(122,1040,k);y=mix(1132,960,k);P=ka(540-w,y-h,540+w,y+h,3);kant(c,P,2,7) if k>.05 else None;bill(c,B_,mix(.235,1,k),540,mix(1330,960,k),0,y-mix(1330,960,k),0,P) if k>.05 else None
# 13. titlen -> vinduet: etiketten rives over
_r2=rng(31);RIV=np.array([(mix(640,430,i/48)+_r2.uniform(-40,40),mix(-60,H+60,i/48)) for i in range(49)])
def ov_riv(c,A,B_,u,t):
    c.drawImage(B_,0,0)
    for sg in(-1,1):
        P=poly(np.r_[RIV,[(540+sg*760,H+60),(540+sg*760,-60)]]);e=poly(RIV,False);k=ind(u,1.7);c.save();c.translate(540+sg*(14*min(1,u*7)+880*k),H+300*k);c.rotate(sg*(2.4*min(1,u*5)+24*k));c.translate(-540,-H);c.drawPath(P,mal(B,30));bill(c,A,klip=P);c.save();c.clipPath(P,doAntiAlias=True);c.drawPath(e,mal(B,78));c.drawPath(e,mal(V,60));c.restore();c.restore()
# 14. vinduet -> vrangen: glorien vokser og falder ned over os
def ov_glorie(c,A,B_,u,t):
    k=ind(u,1.7);c.drawImage(A,0,0);x,y=mix(606,540,k),mix(1080,960,k);P=kr(x,y,mix(176,1420,k),mix(47,1420,k));kant(c,P,mix(7,40,k),mix(6,14,k));bill(c,B_,klip=P);c.drawPath(P,mal(V,mix(12,50,k)))
# 15. vrangen -> scenen: taeppet traekkes for
def ov_taeppe(c,A,B_,u,t):
    c.drawImage(A,0,0);k=1-ud(u,2.2)
    for sg in(-1,1): d=sg*620*k;bill(c,B_,1,dx=d,klip=ka(-60,-60,545+d,H+60) if sg<0 else ka(535+d,-60,W+60,H+60))
# 16. scenen -> sangen: publikum rejser sig
FL=K([(-30,-640,1),(30,-640,1),(31,-606,1),(26,-600,1),(27,-455),(58,-398),(91,-330),(93,-200),(93,60,1),(-93,60,1),(-93,-200),(-91,-330),(-58,-398),(-27,-455),(-26,-600,1),(-31,-606,1)])
def ov_flasker(c,A,B_,u,t):
    c.drawImage(A,0,0);P=[]
    for i in range(6):
        e=lin(u,(i*5%6)*.035,.82+(i*5%6)*.035);y=mix(H+1130,-60,io(e,1.7));M=skia.Matrix();M.setScale(1.62,1.62);M.postRotate(5*math.sin(i*2+t*8));M.postTranslate(-20+i*224,y);G=skia.Path();FL.transform(M,G);P+=[G,ka(-20+i*224-140,y,-20+i*224+140,H+90)]
    for p in P: c.drawPath(p,mal(B,54))
    for p in P: c.drawPath(p,mal(V,34))
    for p in P: bill(c,B_,klip=p)
# 17. sangen -> roserne: fem nodelinjer traekker billedet vaek
def ov_noder(c,A,B_,u,t):
    c.drawImage(A,0,0);h=H/5
    for i in range(5):
        x=mix(W+260,-300,io(lin(u,i*.08,.68+i*.08),1.8));P=ka(x,i*h,W+80,(i+1)*h+1);bill(c,B_,klip=P)
    for i in range(6):
        x=min(mix(W+260,-300,io(lin(u,j*.08,.68+j*.08),1.8)) for j in(max(i-1,0),min(i,4)));q=1-gl(u,.80,1.)
        if x<W and 0<i<5: linje(c,[(x,i*h),(W+60,i*h)],26*q+.1,V);linje(c,[(x,i*h),(W+60,i*h)],14*q+.1,R)
    for i in range(5): x=mix(W+260,-300,io(lin(u,i*.08,.68+i*.08),1.8));linje(c,[(x,i*h),(x,(i+1)*h)],14,V);glas(c,x,(i+.5)*h+165,1.0,.62,t+i,10*math.sin(t*9+i))
# 18. roserne -> foedderne: kameraet falder ned med dem
def ov_fald(c,A,B_,u,t):
    k=io(u,2.6);bill(c,A,dy=-H*k);bill(c,B_,dy=H*(1-k));r=rng(5);linje(c,[(-20,H*(1-k)),(W+20,H*(1-k))],10)
    for i in range(9): rose(c,60+i*122+r.uniform(-30,30),mix(H+300+r.uniform(0,700),-900+r.uniform(-300,500),k),r.uniform(1.1,1.9),r.uniform(0,360)+260*u)
# 19. foedderne -> kisten: en rose lige i kameraet
def ov_rose(c,A,B_,u,t):
    c.drawImage(A if u<.46 else B_,0,0);k=ind(lin(u,0,.46),1.9);f=ind(lin(u,.46,1.),1.6);rose(c,mix(560,540,k)+300*f,mix(1700,960,k)-3300*f,mix(1.,20,k),mix(-84,150,min(1,u*1.4)),k<.3)
# 20. kisten -> taelleren: messingpladen vender sig og bliver til skiltet
def ov_plade(c,A,B_,u,t):
    c.drawImage(A,0,0);k=io(lin(u,.22,1.),2.2);f=lin(u,0,.42);px,py=540,960+(1272+96-1030)*1.05
    if f<.5: c.save();c.translate(px,py);c.scale(1.05,max(.03,math.cos(f*math.pi)));flade(c,ka(-168,-62,168,66,8),V,B,7);skr(c,'HAN PRØVEDE',0,-4,56,B,'londrina-solid-900');skr(c,'BARE',0,48,54,B,'londrina-solid-900');c.restore()
    else:
        s=mix(.385,1,k);sy=max(.03,-math.cos(f*math.pi));cx,cy=540,896;x,y=mix(px,cx,k),mix(py,cy,k);x0,y0,x1,y1=mix(100,-40,k),mix(690,-40,k),mix(980,W+40,k),mix(1100,H+40,k);c.save();c.translate(x,y);c.scale(s,s*sy);c.translate(-cx,-cy);P=ka(x0,y0,x1,y1,26);kant(c,P,16,14);bill(c,B_,klip=P);c.restore()
# 21. taelleren -> planten: kameraet foelger glasset
def ov_pisk(c,A,B_,u,t):
    k=io(u,2.6);bill(c,A,dx=-W*k);bill(c,B_,dx=W*(1-k));r=rng(int(t*30));v=math.sin(u*math.pi);linje(c,[(W*(1-k),-20),(W*(1-k),H+20)],12)
    for i in range(int(34*v)): y=r.uniform(0,H);x=r.uniform(-200,W);penst(c,[(x,y),(x+r.uniform(260,760)*v,y+r.uniform(-4,4))],r.uniform(6,18)*v,(V,B,V,R)[i%4],.5,.2,3)
# 22. planten -> tavlen: planten vokser vildt af vinen og daekker det hele
def blad(c,L,b,rot):
    """stort blad med stilken i (0,0), pegende opad"""
    P=K([(0,0,1),(-b*.34,-L*.22),(-b*.5,-L*.50),(-b*.30,-L*.80),(0,-L,1),(b*.32,-L*.78),(b*.5,-L*.48),(b*.33,-L*.20)]);flade(c,P,R,B,12);penst(c,[(0,-10),(b*.03,-L*.5),(0,-L*.93)],16,B,.1,.6)
    for i in range(6): y=-L*(.16+i*.13);w=b*.40*math.sin(math.pi*(.25+i*.12));[penst(c,[(0,y),(sg*w*.55,y-L*.05),(sg*w,y-L*.10)],9,B,.05,.6) for sg in(-1,1)]
_r3=rng(77);BL=[(x,y,_r3.uniform(1000,1350),_r3.uniform(520,680),a+_r3.uniform(-9,9),d) for x,y,a,d in[(60,1700,14,.0),(980,1760,-16,.05),(520,1830,3,.10),(-80,1100,62,.12),(1160,1180,-64,.16),(250,1500,-28,.20),(820,1560,30,.22),(-60,620,96,.24),(1140,560,-98,.28),(540,1220,-6,.30),(180,760,40,.33),(900,820,-38,.35),(540,2150,0,.12)]]
def ov_blade(c,A,B_,u,t):
    c.drawImage(A if u<.5 else B_,0,0)
    for i,(x,y,L,b,a,d) in enumerate(BL):
        k=fj(lin(u,d*.8,d*.8+.26)*.34,7,9) if u<.5 else 1.;f=ind(lin(u,.52+(.35-d)*.4,.86+(.35-d)*.4),1.8)
        if k>.02: c.save();c.translate(x,y+2700*f);c.rotate(a+4*math.sin(t*9+i)+(50 if i%2 else -50)*f);c.scale(k*1.18,k*1.18);blad(c,L,b,0);c.restore()
# 23. tavlen -> hjernen: hele billedet vendes som kortene paa tavlen
def ov_kort(c,A,B_,u,t):
    n,m=4,7;w,h=W/n,H/m
    for i in range(n):
        for j in range(m):
            d=(i+j)/(n+m-2)*.52;k=lin(u,d,d+.48);x,y=(i+.5)*w,(j+.5)*h;s=max(.02,abs(math.cos(k*math.pi)));P=ka(i*w,j*h,(i+1)*w,(j+1)*h,2 if k in(0,1) else 14);c.save();c.translate(x,y);c.scale(s,1);c.translate(-x,-y);bill(c,A if k<.5 else B_,klip=P);c.save();c.clipPath(P);(c.drawPath(P,mal(B,30)),c.drawPath(P,mal(V,14))) if 0<k<1 else None;c.restore();c.restore()
# 24. hjernen -> rummet: alt skrues rundt og foldes ud igen
def ov_skru(c,A,B_,u,t):
    X=lambda i:i.toarray(colorType=skia.kRGBA_8888_ColorType);c.drawImage(som(snoning(X(A),t,1.5*ind(u*2,1.5)) if u<.5 else snoning(X(B_),t,2.7*(1-ud((u-.5)*2,1.7)))),0,0)
OV={'laptop':(.14,.14,ov_skaerm),'font':(.28,.26,ov_flammer),'kop':(.12,.18,ov_dyk),'lige':(.0,.38,ov_draabe),'svaer':(.02,.28,ov_flaek),'pille':(.26,.14,ov_mund),'ned':(.22,.24,ov_rul),'prop':(.22,.28,ov_puf),'raekke':(.16,.26,ov_prop),'titel':(.18,.08,ov_etiket),'gud':(.03,.36,ov_riv),'vrang':(.10,.24,ov_glorie),'scene':(.28,.0,ov_taeppe),'syng':(.20,.30,ov_flasker),'rose':(.20,.30,ov_noder),'fod':(.14,.22,ov_fald),'kiste':(.18,.26,ov_rose),'dage':(.22,.22,ov_plade),'plante':(.13,.19,ov_pisk),'tavle':(.28,.28,ov_blade),'skrue':(.26,.32,ov_kort),'rum2':(.10,.34,ov_skru)}
# ---------------------------------------------------------------- note og vandmaerke
def _flade(w,h): s=skia.Surface(w,h);s.getCanvas().clear(0);return s
def _rgba(s): a=s.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);return a
def _note():
    o='POV: du sagde kun ét glas';f=skrift('inter-700',42);w=int(f.measureText(o))+76;s=_flade(w,88);k=s.getCanvas();k.drawPath(ka(0,0,w,88,30),skia.Paint(AntiAlias=True,Color=skia.Color(8,8,10)));k.drawString(o,38,59,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255)));return _rgba(s)
def _vm():
    f=skrift('inter-700',27);o='RAPFRADK';ls=8;w=sum(f.measureText(q)+ls for q in o)-ls;s=_flade(int(w)+30,56);k=s.getCanvas();x=15
    for q in o: k.drawString(q,x,38,f,skia.Paint(AntiAlias=True,Color=skia.Color(118,134,164)));x+=f.measureText(q)+ls
    return _rgba(s)
_nv={}
def paa(o,n,x,y,al=1.,s=1.):
    if n not in _nv: _nv[n]={'note':_note,'vm':_vm}[n]()
    a=_nv[n]
    if s!=1.: a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    h,w=a.shape[:2];x0,y0=int(round(x-w/2)),int(round(y-h/2));k=np.clip(a[...,3:]/255*al,0,1);R_=o[y0:y0+h,x0:x0+w];R_[...]=R_*(1-k)+a[...,:3]*k
def note_maerke(o,t):
    paa(o,'vm',540,1004,.62)
    if .10<t<4.05: paa(o,'note',540,738,gl(t,.10,.18)*(1-gl(t,3.93,4.05)),max(.05,fj(t-.08,8,13)*(1-.4*gl(t,3.93,4.05))))
    return o
