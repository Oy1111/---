# Lyd til PIKTOGRAM NOIR (90 BPM, 28 s). Kun numpy. SFX ligger præcis på morph-/landings-tiderne i piktogram-noir.html.
import numpy as np, wave
SR=44100; BPM=90; B=60/BPM; E8=B/2; TOTAL=42*B
n=int(TOTAL*SR); out=np.zeros(n); r=np.random.default_rng(55)
def add(sig,t,g=1.0):
    i=int(t*SR)
    if i>=n or i<0: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
T=lambda d: np.arange(int(d*SR))/SR
def sm(x,k): return np.convolve(x,np.ones(k)/k,'same')
def nz(d,k=1): x=r.standard_normal(int(d*SR)); return sm(x,k) if k>1 else x
def hp(x): return np.diff(np.concatenate([[0],x]))
def kick(): t=T(.45); return np.tanh(1.6*np.sin(2*np.pi*np.cumsum(40+105*np.exp(-t*28))/SR))*np.exp(-t*5.5)
def snare(): t=T(.3); return (hp(nz(.3))*.55+np.sin(2*np.pi*180*t)*.45)*np.exp(-t*14)
def rim(): t=T(.06); return np.sin(2*np.pi*1700*t)*np.exp(-t*90)*.35
def hat(d=.045,g=.13): t=T(d); return hp(hp(nz(d)))*np.exp(-t*110)*g
def b808(f,d): t=T(d); return np.tanh(2.4*np.sin(2*np.pi*f*t))*np.minimum(1,t*60)*np.exp(-t*.8)*.42
def pad(fs,d,g=.045): t=T(d); s=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.25*t))+.2*np.sin(2*np.pi*f*2.01*t) for f in fs); return s*np.minimum(1,t/.6)*np.minimum(1,np.maximum(0,(d-t))/.6)*g
def pluck(f,d=.5): t=T(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*7)*.12
def thud(f=48,d=.5,g=1): t=T(d); return np.sin(2*np.pi*(f+60*np.exp(-t*22))*t)*np.exp(-t*8)*g
def slap(): t=T(.09); return hp(nz(.09,2))*np.exp(-t*60)*.9
def step(): t=T(.12); return (sm(nz(.12),5)*np.exp(-t*45)*.5+np.sin(2*np.pi*70*t)*np.exp(-t*30)*.4)
def whoosh(d=.3,up=False): t=T(d); e=np.sin(np.pi*t/d)**2; return sm(nz(d),10 if up else 14)*e*1.3
def sweep(f0,f1,d,g=.25): t=T(d); f=f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**.5*g
def engine(d,f0=38,f1=70): t=T(d); f=f0+(f1-f0)*np.minimum(1,t/(d*.6)); ph=2*np.pi*np.cumsum(f)/SR; return (np.sign(np.sin(ph))*.5+np.sin(2*ph)*.3)*sm(np.ones(len(t)),2000)*.12*np.minimum(1,t*6)
def hiss(d): t=T(d); return hp(nz(d))*np.sin(np.pi*t/d)**1.5*.12
def flap(): t=T(.22); return nz(.22,3)*(.5+.5*np.sign(np.sin(2*np.pi*38*t)))*np.exp(-t*9)*.5
# --- musik: Am-F-Dm-E (noir), kick/snare/hat, 808
CH=[[220,261.6,329.6],[174.6,220,261.6],[146.8,174.6,220],[164.8,207.7,246.9]]
bars=int(TOTAL/(4*B))+1
for bar in range(bars):
    t0=bar*4*B; ch=CH[bar%4]
    if t0>=36*B: break
    add(pad(ch,4*B),t0); add(b808(ch[0]/4,4*B*.9),t0,.95)
    for k in range(8):
        t=t0+k*E8
        if bar==0 and k<4: continue
        if k in (0,3,5): add(kick(),t,.85)
        if k in (2,6): add(snare(),t,.7)
        add(hat(),t,1 if k%2==0 else .65)
        if k in (1,7): add(rim(),t+E8/2,.6)
    for k,f in enumerate([440,523.3,659.3,523.3]): add(pluck(f*(1 if bar%2==0 else .89)),t0+k*B+E8,.8)
# --- skridt i lyset (A) og outroen
for k in range(9): add(step(),.3+k*.42,.7)
for k in range(8): add(step(),36*B+.4+k*.42,.5)
# --- A->B: lyset bliver til forlygte, motor
add(whoosh(.7),3.1,.8); add(engine(4.1),3.25,1.0); add(thud(46,.4,.7),6*B)
add(thud(52,.45,.9),5.25); add(slap(),5.25,.6)             # København lander
add(sweep(1400,320,.85,.18),6.9)                             # månen falder
for t,g in [(7.75,1.0),(8.1,.55),(8.35,.3)]: add(thud(70,.3,g),t); add(slap(),t,g*.6)   # bold hopper
add(thud(60,.3,.5),9.1); add(slap(),9.95,1.0); add(thud(80,.25,.9),9.95)                 # spark
add(sweep(200,1200,.62,.12),10.0); add(whoosh(.6,True),10.0,.9); add(thud(40,.6,1.0),10.62)
add(whoosh(.35),10.65,.9); add(thud(48,.45,.9),11.05)                                     # lyset glider ind, manden lander
add(hiss(1.6),12.35,1.0)                                                                   # manden bliver til røg
add(whoosh(.45),14.35,.9); add(flap(),14.7,1.0); add(thud(50,.5,1.0),14.98)               # kortet folder ud
add(whoosh(.3),27*B-.15,.8); add(thud(46,.45,.9),27*B+.35)
add(thud(44,.4,.8),31*B+.15); add(thud(50,.5,1.1),31*B+B+.15); add(sweep(300,1900,.75,.12),21.45)
add(nz(1.4,30)*np.sin(np.pi*T(1.4)/1.4)*.35,22.55)                                        # fart-sus
add(whoosh(.3),36*B-.15,.8)
# --- nøgleord (slam)
for t in [1.85,6*B+.35,5.6,7.45,9.7,11.55,13.75,15.35,27*B+.6,31*B+.08,23.2]: add(thud(46,.5,.95),t); add(slap(),t,.7)
O=36*B; add(pad([220,261.6,329.6,440],TOTAL-O,.06),O); add(kick(),O+.1,.9)
for t in [.55,.8,1.05]: add(slap(),O+t); add(thud(60,.25,.6),O+t)
out/=np.max(np.abs(out))*1.12
st=np.stack([out,np.roll(out,90)*.96],1)
w=wave.open('beat5.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close(); print('ok',TOTAL)
