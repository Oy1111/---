# Lyd til LYRIK SHOWCASE (90 BPM, 30 s). Kun numpy. Lo-fi boom bap med SFX lagt på hver hændelse i lyrik-showcase.html.
import numpy as np, wave
SR=44100; BPM=90; B=60/BPM; E8=B/2; TOTAL=51*B
T2,T3,T4,T5,T6,T7,TO=12*B,18*B,22*B,29*B,35*B,40*B,45*B
n=int(TOTAL*SR); out=np.zeros(n); r=np.random.default_rng(66)
def add(sig,t,g=1.0):
    i=int(t*SR)
    if i>=n or i<0: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
T=lambda d: np.arange(int(d*SR))/SR
def sm(x,k): return np.convolve(x,np.ones(k)/k,'same')
def nz(d,k=1): x=r.standard_normal(int(d*SR)); return sm(x,k) if k>1 else x
def hp(x): return np.diff(np.concatenate([[0],x]))
def kick(): t=T(.45); return np.tanh(1.5*np.sin(2*np.pi*np.cumsum(42+100*np.exp(-t*26))/SR))*np.exp(-t*6)
def snare(): t=T(.32); return (hp(nz(.32,2))*.6+np.sin(2*np.pi*190*t)*.4)*np.exp(-t*12)
def hat(d=.04,g=.11): t=T(d); return hp(hp(nz(d)))*np.exp(-t*120)*g
def bass(f,d): t=T(d); return np.tanh(2*np.sin(2*np.pi*f*t))*np.minimum(1,t*80)*np.exp(-t*1.1)*.38
def keys(fs,d,g=.05): t=T(d); s=sum(np.sin(2*np.pi*f*t)*(1+.15*np.sin(2*np.pi*5*t))+.25*np.sin(2*np.pi*2*f*t) for f in fs); return s*np.exp(-t*.7)*np.minimum(1,t*30)*g
def crackle(d): x=np.zeros(int(d*SR)); idx=r.integers(0,len(x),int(d*40)); x[idx]=r.standard_normal(len(idx)); return sm(x,3)*.5+nz(d,40)*.03
def thud(f=48,d=.5,g=1): t=T(d); return np.sin(2*np.pi*(f+60*np.exp(-t*22))*t)*np.exp(-t*8)*g
def slap(): t=T(.09); return hp(nz(.09,2))*np.exp(-t*60)*.9
def pop(f=900): t=T(.12); return np.sin(2*np.pi*(f+f*1.2*np.exp(-t*40))*t)*np.exp(-t*30)*.5
def click(): t=T(.03); return hp(nz(.03))*np.exp(-t*300)*1.2
def whoosh(d=.3,up=False): t=T(d); e=np.sin(np.pi*t/d)**2; return sm(nz(d),10 if up else 14)*e*1.3
def sweep(f0,f1,d,g=.25): t=T(d); f=f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**.5*g
def slide(d=.6): t=T(d); return sm(hp(nz(d)),2)*(.6+.4*np.sin(2*np.pi*31*t))*np.sin(np.pi*t/d)*.25   # metal-skodde
def creak(d=.5,f0=90,f1=60): t=T(d); f=f0+(f1-f0)*t/d+6*np.sin(2*np.pi*7*t); ph=2*np.pi*np.cumsum(f)/SR; return (2*((ph/(2*np.pi))%1)-1)*np.sin(np.pi*t/d)*.12
def chime(f): t=T(1.2); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*3)*.18
def whir(d): t=T(d); return (np.sign(np.sin(2*np.pi*24*t))*.5+.5)*sm(nz(d),6)*.08+np.sin(2*np.pi*55*t)*.03
def squelch(): t=T(.5); return sm(nz(.5),25)*np.exp(-t*5)*(1+np.sin(2*np.pi*14*t))*1.4
def flutter(d=.25): t=T(d); return nz(d,4)*(.5+.5*np.sign(np.sin(2*np.pi*26*t)))*np.exp(-t*6)*.22
# --- musik: Dm9 - G13 - Cmaj9 - Am9 (nostalgisk lo-fi)
CH=[[146.8,174.6,220,261.6,329.6],[196,246.9,329.6,349.2],[130.8,164.8,196,246.9,293.7],[110,130.8,164.8,196,246.9]]
add(crackle(TOTAL),0,1.0)
for bar in range(int(TOTAL/(4*B))+1):
    t0=bar*4*B; ch=CH[bar%4]
    if t0>=TO: break
    add(keys(ch,4*B),t0); add(keys(ch,2*B,.03),t0+2.5*B); add(bass(ch[0]/2,1.6*B),t0,.9); add(bass(ch[0]/2,B),t0+2.5*B,.7)
    if t0>=T3 and t0<T4-.1: continue                       # dørene: kun keys
    for k in range(8):
        t=t0+k*E8+(E8*.12 if k%2 else 0)                   # swing
        if bar==0 and k<4: continue
        if k in (0,5): add(kick(),t,.85)
        if k in (2,6): add(snare(),t,.65)
        add(hat(),t,1 if k%2==0 else .6)
# --- 1 diskette -> sol -> 3D-København (pop-up) -> hjerte
add(thud(55,.4,.9),.3); add(slap(),.3,.7); add(slide(.6),.6,1); add(click(),1.2,.8)
add(chime(880),1.3); add(sweep(220,880,.9,.12),1.95); add(whoosh(.7,True),2.05,.8); add(chime(1318),2.8,.7)
def splash(): t=T(.6); return sm(nz(.6),6)*np.exp(-t*7)*.9+np.sin(2*np.pi*(90+200*np.exp(-t*30))*t)*np.exp(-t*12)*.5
def gull(): t=T(.35); f=1500+500*np.sin(np.pi*t/.35); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.35)**2*(1+.5*np.sin(2*np.pi*28*t))*.05
add(sm(nz(5.4),60)*np.minimum(1,T(5.4)/.6)*np.minimum(1,(5.4-T(5.4))/.4)*.5,2.1)                 # vand og havn
for i in range(14): add(slap(),2.3+i*.095,.35); add(thud(90+i*4,.12,.15),2.3+i*.095)   # husene folder sig op
for t in (2.62,3.1,3.52): add(thud(50,.35,.6),t)
for i in range(8): add(splash(),3.54+i*.1,.55)                                            # bådene lander
for i in range(6): add(pop(500+i*60),3.9+i*.08,.25)                                       # lygterne
add(chime(1568),4.7,.35)
for t in (4.8,5.6,6.5): add(gull(),t)
add(whoosh(.6,True),7.2,1.0); add(sweep(200,1600,.5,.12),7.25); add(whoosh(.4),7.62,.9)
# --- 2 hjerte/rapper
add(pop(600),T2+.85,.5); add(whoosh(1.0),T2+1.3,.6); add(whoosh(.5,True),T2+2.9,.8)
add(creak(.5),T2+3.12,1.2); add(thud(46,.45,.9),T2+3.2); add(sweep(150,1200,.6,.15),T2+3.4)
# --- 3 dørene
for i in range(6): add(creak(.45,100+i*8,70),T3+.15+i*.42,.9)
add(sweep(300,2400,.6,.12),T3+2.0); add(whoosh(.4,True),T3+2.25,.9)
# --- 4 YouTube
add(pop(700),T4+.3,.7); add(click(),T4+.6,1.2)
for t in (1.76,2.16,2.56): add(pop(1100),T4+t,.8); add(thud(70,.2,.4),T4+t)
add(click(),T4+2.95,1.2); add(chime(1046),T4+3.0,.5)
# --- 5 projektor
add(whir(T6-T5),T5,1.0)
for t in (2*B,4*B): add(click(),T5+t,1.4); add(thud(60,.25,.6),T5+t)
# --- 6 Capri-Sun
add(whoosh(.3),T6,.7); add(thud(44,.6,1.3),T6+.32); add(slap(),T6+.32,.9)
add(whoosh(.3,True),T6+1.45,.8); add(squelch(),T6+2.3,1.0)
for i in range(5): add(pop(1300+i*170),T6+2.42+i*.06,.35)
# --- 7 sedler
for i in range(10): add(flutter(),T7+.1+i*.11,.8)
for i in range(7): add(thud(52,.35,.8),T7+1.24+i*.17); add(slap(),T7+1.24+i*.17,.5)
add(thud(44,.5,1.0),T7+2.55); add(slap(),T7+2.55,.8)
# --- pushes og nøgleord
for t in (T5,T6,T7,TO): add(whoosh(.3),t-.15,.8)
for t in [.5,2.25,3.25,4.75,6.85,T2+.95,T2+2.3,T2+3.4,T3+.45,T5+.8,T5+2.8,T6+.4,T6+2.5,T7+.45]: add(thud(46,.5,.9),t); add(slap(),t,.6)
add(keys([261.6,329.6,392,493.9,587.3],TOTAL-TO,.06),TO); add(kick(),TO+.1,.9)
for t in [.55,.8,1.05]: add(slap(),TO+t); add(thud(60,.25,.6),TO+t)
out/=np.max(np.abs(out))*1.12
st=np.stack([out,np.roll(out,90)*.96],1)
w=wave.open('beat6.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close(); print('ok',TOTAL)
