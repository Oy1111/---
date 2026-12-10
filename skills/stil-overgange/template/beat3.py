# Beat + lyd til PIKTOGRAM PRO (75 BPM, 4 skud a 6 slag + 4,2 s outro). Kun numpy. Mørk boom-bap/trap i a-mol.
import numpy as np, wave
SR=44100; BPM=75; B=60/BPM; E8=B/2; SHOT=6*B; TOTAL=4*SHOT+4.2
n=int(TOTAL*SR); out=np.zeros((n,)); r=np.random.default_rng(11)
def add(sig,t,g=1.0):
    i=int(t*SR)
    if i>=n or i+len(sig)<0: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
T=lambda d: np.arange(int(d*SR))/SR
def sm(x,k): return np.convolve(x,np.ones(k)/k,'same')
def nz(d,k=1): x=r.standard_normal(int(d*SR)); return sm(x,k) if k>1 else x
def hp(x): return np.diff(np.concatenate([[0],x]))
def kick(): t=T(.45); return np.tanh(1.6*np.sin(2*np.pi*np.cumsum(42+110*np.exp(-t*28))/SR))*np.exp(-t*5.5)
def snare(): t=T(.28); return (hp(nz(.28))*.55+np.sin(2*np.pi*190*t)*.5)*np.exp(-t*16)
def hat(d=.045,g=.15): t=T(d); return hp(hp(nz(d)))*np.exp(-t*110)*g
def b808(f,d): t=T(d); return np.tanh(2.2*np.sin(2*np.pi*f*t))*np.minimum(1,t*60)*np.exp(-t*.9)*.42
def pad(fs,d,g=.05): t=T(d); s=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.3*t))+.25*np.sin(2*np.pi*f*2.01*t) for f in fs); return s*np.minimum(1,t/.5)*np.minimum(1,np.maximum(0,(d-t))/.5)*g
def keys(f,d=.6): t=T(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*3*t))*np.exp(-t*4)*.12
def thud(f=48,d=.5,g=1): t=T(d); return np.sin(2*np.pi*(f+60*np.exp(-t*22))*t)*np.exp(-t*8)*g
def slap(): t=T(.09); return hp(nz(.09,2))*np.exp(-t*60)*.9           # papir-slag (ordet lander)
def flick(): t=T(.05); return hp(nz(.05))*np.exp(-t*120)*.5           # figur popper op
def whoosh(d=.26): t=T(d); return sm(nz(d),12)*np.sin(np.pi*t/d)**2*1.4
def tick(): t=T(.03); return hp(hp(nz(.03)))*np.exp(-t*200)*.6+np.sin(2*np.pi*3200*t)*np.exp(-t*160)*.15
def bell(f=880): t=T(1.4); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)+.3*np.sin(2*np.pi*f*5.4*t))*np.exp(-t*3)*.16
def engine(d): t=T(d); f=38+16*np.minimum(1,t/d*1.2); return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*sm(nz(d),40)*0+np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*.16*np.minimum(1,t*3)
def squeal(): t=T(.3); return np.sin(2*np.pi*(2100+300*np.sin(2*np.pi*23*t))*t)*np.exp(-t*9)*.05
BASS=[55,43.65,49,41.2]; CH=[[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7],[164.8,207.7,246.9]]
mute=[(3*SHOT-SHOT+3.7*1+SHOT*0, 0)]
STILLE=2*SHOT+3.7
for bar in range(int(4*SHOT/(4*B))+1):
    t0=bar*4*B
    for s8 in range(8):
        t=t0+s8*E8
        if t>=4*SHOT: break
        if STILLE<=t<STILLE+.8: continue          # stilhed efter "STILLE"
        if t<.6: continue                          # bilen kører ind i stilhed
        if s8 in (0,3,5): add(kick(),t,.85)
        if s8 in (2,6): add(snare(),t,.8)
        add(hat(),t,1 if s8%2==0 else .7)
        if bar%2==1 and s8==7: add(hat(.03,.1),t+E8/2); add(hat(.03,.1),t+E8*.75)
    ci=bar%4
    if t0<4*SHOT: add(b808(BASS[ci],4*B*.95),t0+(.6 if bar==0 else 0),.9); add(pad(CH[ci],4*B),t0)
    for k,f in enumerate([CH[ci][2]*2,CH[ci][1]*2,CH[ci][0]*2]):
        if t0+k*B*1.33<4*SHOT: add(keys(f),t0+k*B*1.33+B*.5)
# skud 1: bil ind + bremse + figurer
add(engine(1.3),0); add(squeal(),1.05); add(thud(40,.4,.6),1.15)
for i in range(6): add(flick(),1.3+i*.08)
# overgange (push): whoosh lige før + tung landing
for i in range(1,5): add(whoosh(),i*SHOT-.16,.9); add(thud(44,.45,.9),i*SHOT+.12)
# skud 2
add(flick(),SHOT+.25); add(flick(),SHOT+.35)
# skud 3: fodtrin på 2'ere
for k in range(12): add(thud(90,.12,.35),2*SHOT+.2+k*.4)
# skud 4: ur
for k in range(5): add(tick(),3*SHOT+k*.5)
for k in range(34): add(tick(),3*SHOT+2.4+k/15,.7)
add(bell(),3*SHOT+3.6)
# nøgleord: tung landing + papir-slag
for t in [2.0,3.4,SHOT+2.4,2*SHOT+1.7,2*SHOT+3.7,3*SHOT+1.3,3*SHOT+3.6]: add(thud(46,.5,1.0),t); add(slap(),t)
# outro
O=4*SHOT; add(pad([220,261.6,329.6,440],4.2,.07),O); add(kick(),O+.12,.9)
for t in [.25,.55,.8,1.05]: add(slap(),O+t); add(thud(60,.25,.6),O+t)
out/=np.max(np.abs(out))*1.12
st=np.stack([out,np.roll(out,90)*.96],1)
w=wave.open('beat3.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
print('ok',TOTAL)
