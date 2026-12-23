# Lyd til STIL-NYE (90 BPM, 38,7 s). Kun numpy. Tre dele med hver sin lyd + SFX på hver hændelse i stil-nye.html.
#  A dugget glas: mørke keys, brusebad-sus, fingeren der knirker på glasset, dråber, papir der klasker, knytnæver
#  B grime-zine: hård halvtempo-beat med glidende sub-bas, triol-hats, pladeridse, metal-knirk, tape, xerox-glitch
#  C bag muren: hoppende beat, jetoner der klirrer, filmklap, mursten, sedler, skilte
import numpy as np, wave
SR=44100; BPM=90; B=60/BPM; E8=B/2; TOTAL=58*B
TB,TC,TO=18*B,36*B,51*B
n=int(TOTAL*SR); out=np.zeros(n); r=np.random.default_rng(77)
def add(sig,t,g=1.0):
    i=int(t*SR)
    if i>=n or i<0: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
T=lambda d: np.arange(int(d*SR))/SR
def sm(x,k): return np.convolve(x,np.ones(k)/k,'same')
def nz(d,k=1): x=r.standard_normal(int(d*SR)); return sm(x,k) if k>1 else x
def hp(x): return np.diff(np.concatenate([[0],x]))
def kick(g=1): t=T(.45); return np.tanh(1.5*np.sin(2*np.pi*np.cumsum(42+100*np.exp(-t*26))/SR))*np.exp(-t*6)*g
def snare(): t=T(.32); return (hp(nz(.32,2))*.6+np.sin(2*np.pi*190*t)*.4)*np.exp(-t*12)
def clap(): t=T(.25); e=np.exp(-t*18)+.6*np.exp(-np.maximum(0,t-.012)*30)*(t>.012)+.5*np.exp(-np.maximum(0,t-.024)*30)*(t>.024); return hp(nz(.25,2))*e*.7
def hat(d=.04,g=.11): t=T(d); return hp(hp(nz(d)))*np.exp(-t*120)*g
def sub(f0,f1,d,g=.5): t=T(d); f=f0+(f1-f0)*np.minimum(1,t/.12); return np.tanh(1.8*np.sin(2*np.pi*np.cumsum(f)/SR))*np.minimum(1,t*60)*np.exp(-t*.9)*g
def keys(fs,d,g=.05): t=T(d); s=sum(np.sin(2*np.pi*f*t)*(1+.15*np.sin(2*np.pi*5*t))+.25*np.sin(2*np.pi*2*f*t) for f in fs); return s*np.exp(-t*.7)*np.minimum(1,t*30)*g
def thud(f=48,d=.5,g=1): t=T(d); return np.sin(2*np.pi*(f+60*np.exp(-t*22))*t)*np.exp(-t*8)*g
def slap(): t=T(.09); return hp(nz(.09,2))*np.exp(-t*60)*.9
def pop(f=900): t=T(.12); return np.sin(2*np.pi*(f+f*1.2*np.exp(-t*40))*t)*np.exp(-t*30)*.5
def click(): t=T(.03); return hp(nz(.03))*np.exp(-t*300)*1.2
def whoosh(d=.3,up=False): t=T(d); e=np.sin(np.pi*t/d)**2; return sm(nz(d),10 if up else 14)*e*1.3
def squeak(d=.3,f0=1700,f1=2600,g=.09):   # finger på vådt glas: hakkende friktion
    t=T(d); f=f0+(f1-f0)*t/d+180*np.sin(2*np.pi*9*t); ph=2*np.pi*np.cumsum(f)/SR; stick=(np.sin(2*np.pi*31*t)>-.3)
    return (np.sin(ph)+.4*np.sin(2*ph)+.2*np.sign(np.sin(3*ph)))*stick*np.sin(np.pi*t/d)**.6*g
def drip(f=1400): t=T(.16); return np.sin(2*np.pi*(f*(1+.8*np.exp(-t*60)))*t)*np.exp(-t*28)*.35
def rip(d=.18): t=T(d); return hp(nz(d))*(.5+.5*(r.random(len(t))<.35))*np.exp(-t*14)*.8
def clang(): t=T(1.1); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in [(311,3),(587,4),(933,5),(1401,7),(2213,9)])*.12
def scratch(d=.35): t=T(d); f=600+500*np.sin(2*np.pi*t/d*2); return sm(nz(d),3)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.cumsum(f)/SR))*.9
def glitchn(d=.08): x=nz(d); x=np.round(x*3)/3; return x*np.sin(2*np.pi*np.arange(len(x))/SR*90)*.5
def ping(f): t=T(.22); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*24)*.18
def clack(): t=T(.12); return (hp(nz(.12))*.7+np.sin(2*np.pi*1900*t)*.5)*np.exp(-t*45)
def flutter(d=.25): t=T(d); return nz(d,4)*(.5+.5*np.sign(np.sin(2*np.pi*26*t)))*np.exp(-t*6)*.22
def chime(f): t=T(1.2); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*3)*.18

# ---------- A: dugget glas (0 - TB) ----------
CHA=[[110,164.8,196,261.6],[98,146.8,174.6,233.1],[87.3,130.8,174.6,220],[82.4,123.5,164.8,207.7]]
add(sm(nz(TB),30)*.10,0)                                                   # brusebad-sus bag glasset
for bar in range(int(TB/(4*B))+1):
    t0=bar*4*B; ch=CHA[bar%4]
    if t0>=TB: break
    add(keys(ch,4*B,.06),t0); add(sub(ch[0]/2,ch[0]/2,3*B,.35),t0)
    for k in range(8):
        t=t0+k*E8
        if t>=TB-.4: break
        if bar>=1 and k in (0,5): add(kick(.7),t)
        if bar>=1 and k==4: add(snare(),t,.35)
        if bar>=1: add(hat(.03,.06),t+E8*.1*(k%2))
AT=[('SKRIVER',.3),('DIT NAVN',.95),('SER DIG',3.15),('BAG GLASSET',4.55),('REGNINGER',5.7),('PÅ RUDEN',6.3),('KNOKLER',8.55),('FOR',9.2),('DIG',9.45),('LOYAL',10.55)]
for w,t in AT:
    d=len(w)*.06
    for k in range(max(1,len(w.replace(' ',''))//2)): add(squeak(min(.22,d/2),1500+k*90,2300+k*120),t+k*d/max(1,len(w)//2),.9)
for i,t in enumerate([1.5,1.9,2.3,3.8,4.2,5.0,6.4,7.0,7.9,9.0,9.9,10.4,11.0]): add(drip(1200+(i*137)%700),t,.8)
add(squeak(.34,900,1500,.16),1.45)                                          # håndfladen tørrer et bånd
for i in range(11): add(squeak(.16,1100+i*60,1700,.08),3.2+i*.12)          # øjne-spalterne
add(squeak(.4,800,1300,.14),7.25)
add(slap(),6.62,1.0); add(thud(70,.3,.5),6.62); add(slap(),7.1,.7); add(slap(),7.28,.7)
add(whoosh(.5),8.4,.5); add(sm(nz(1.0),6)*np.linspace(0,1,int(SR))*.25,8.45)  # døren bag glasset glider
add(whoosh(.35,True),10.8,.7); add(thud(46,.6,1.3),11.15); add(slap(),11.15,.9); add(chime(659),11.2,.5)
add(whoosh(.7,True),11.4,1.0)                                               # duggen bliver hvid

# ---------- B: grime-zine (TB - TC) ----------
for bar in range(int((TC-TB)/(4*B))+1):
    t0=TB+bar*4*B
    if t0>=TC-.1: break
    roots=[(55,49),(49,46.2),(41.2,43.65),(46.2,55)][bar%4]
    add(sub(roots[0],roots[0],1.6*B,.55),t0); add(sub(roots[0],roots[1],1.4*B,.5),t0+2.5*B)
    add(kick(1.0),t0); add(kick(.8),t0+2.75*B)
    add(clap(),t0+2*B,.9)
    for k in range(12):                                                        # triol-hats
        t=t0+k*B/3
        if t<TC-.1: add(hat(.03,.09 if k%3==0 else .05),t)
    add(keys([220,261.6,311.1],.25,.05),t0+B*1.5); add(keys([207.7,246.9,311.1],.25,.05),t0+B*3.5)
add(scratch(.35),TB+.05,.9); add(scratch(.25),TB+2.0,.6)
for b in [[.15,.5,.75,1.6,1.95],[3.45,3.7,4.0],[6.1,6.45],[8.1,8.3,8.6],[10.2,10.5,10.85]]:
    for t in b: add(rip(.12),TB+t,.5); add(pop(500),TB+t,.3)
add(clang(),TB+4.0,1.2); add(thud(40,.6,1.3),TB+4.0)
for i in range(6): add(sm(nz(.2),3)*np.sin(np.pi*T(.2)/.2)*.15,TB+4.1+i*.1)  # tremmerne bøjes
add(rip(.5),TB+6.25,.8)
for i in range(3): add(thud(38,.3,.9),TB+6.0+i*B)                          # højttaleren pumper
add(click(),TB+8.05,1.4); add(squeak(.35,600,900,.14),TB+9.0)
add(rip(.4),TB+10.0,1.1); add(thud(44,.5,1.0),TB+10.2)
for t in [3.33,6.0,8.0,10.0]: add(glitchn(.08),TB+t-.02,1.0)
add(glitchn(.2),TC-.2,1.2); add(glitchn(.1),TB+11.55,.8)

# ---------- C: bag muren (TC - TOTAL) ----------
CHC=[[146.8,185,220,277.2],[164.8,207.7,246.9,311.1],[130.8,164.8,196,246.9],[123.5,155.6,185,233.1]]
for bar in range(int((TOTAL-TC)/(4*B))+1):
    t0=TC+bar*4*B; ch=CHC[bar%4]
    if t0>=TOTAL: break
    add(keys(ch,4*B,.05),t0); add(sub(ch[0]/2,ch[0]/2,1.5*B,.45),t0); add(sub(ch[0]/2,ch[0]/2*1.12,B,.4),t0+2.5*B)
    for k in range(8):
        t=t0+k*E8+(E8*.1 if k%2 else 0)
        if t>=TOTAL-.2: break
        if k in (0,3,5): add(kick(.85),t)
        if k in (2,6): add(snare(),t,.6)
        add(hat(),t,1 if k%2==0 else .55)
for i in range(12): add(ping(2600+(i*397)%1800),TC+.35+i*.09+.42,.9); add(ping(3800),TC+.35+i*.09+.44,.4)
add(whoosh(.3,True),TC+3.3,.6); add(clack(),TC+4.0,1.4); add(clack(),TC+4.67,1.2)
add(whoosh(.35),TC+6.55,.9)
for i in range(6): add(thud(60,.3,.8),TC+7.05+i*.16+.2); add(slap(),TC+7.05+i*.16+.2,.6)
add(whoosh(.35,True),TC+8.2,.6)
for i in range(7): add(flutter(),TC+8.6+i*.1,.9)
for t in [.75,3.85,6.55,9.05]: add(thud(46,.5,.9),TC+t); add(slap(),TC+t,.5)
add(whoosh(.5),TO,.6)
for i in range(3): add(pop(700+i*150),TO+.75+i*.25,.7); add(thud(60,.25,.6),TO+.75+i*.25)
add(chime(1046),TO+1.5,.6)
out/=np.max(np.abs(out))*1.12
st=np.stack([out,np.roll(out,90)*.96],1)
w=wave.open('beat7.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close(); print('ok',TOTAL)
