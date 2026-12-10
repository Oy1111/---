# Lyd til STILE PRO (75 BPM, 5 skud a 6 slag + 3,8 s outro). Kun numpy. Genbruger lydbyggeklodser fra beat3.py.
import numpy as np, wave, importlib.util, sys
SR=44100; BPM=75; B=60/BPM; E8=B/2; SHOT=6*B; NS=5; TOTAL=NS*SHOT+3.8
n=int(TOTAL*SR); out=np.zeros(n); r=np.random.default_rng(21)
def add(sig,t,g=1.0):
    i=int(t*SR)
    if i>=n: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
T=lambda d: np.arange(int(d*SR))/SR
def sm(x,k): return np.convolve(x,np.ones(k)/k,'same')
def nz(d,k=1): x=r.standard_normal(int(d*SR)); return sm(x,k) if k>1 else x
def hp(x): return np.diff(np.concatenate([[0],x]))
def kick(): t=T(.45); return np.tanh(1.6*np.sin(2*np.pi*np.cumsum(42+110*np.exp(-t*28))/SR))*np.exp(-t*5.5)
def snare(): t=T(.28); return (hp(nz(.28))*.55+np.sin(2*np.pi*190*t)*.5)*np.exp(-t*16)
def hat(d=.045,g=.15): t=T(d); return hp(hp(nz(d)))*np.exp(-t*110)*g
def b808(f,d): t=T(d); return np.tanh(2.2*np.sin(2*np.pi*f*t))*np.minimum(1,t*60)*np.exp(-t*.9)*.4
def pad(fs,d,g=.05): t=T(d); s=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.3*t))+.25*np.sin(2*np.pi*f*2.01*t) for f in fs); return s*np.minimum(1,t/.5)*np.minimum(1,np.maximum(0,(d-t))/.5)*g
def pluck(f,d=.4): t=T(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*8)*.13
def thud(f=48,d=.5,g=1): t=T(d); return np.sin(2*np.pi*(f+60*np.exp(-t*22))*t)*np.exp(-t*8)*g
def slap(): t=T(.09); return hp(nz(.09,2))*np.exp(-t*60)*.9
def flick(): t=T(.05); return hp(nz(.05))*np.exp(-t*120)*.5
def whoosh(d=.26): t=T(d); return sm(nz(d),12)*np.sin(np.pi*t/d)**2*1.4
def rip(d=.3): t=T(d); return nz(d,2)*(.5+.5*np.sign(np.sin(2*np.pi*55*t)))*np.sin(np.pi*t/d)*.35
def heart(): return thud(55,.25,.9)
def ignite(): t=T(.9); return sm(nz(.9),6)*np.minimum(1,t*8)*np.exp(-t*2.5)*.9
CH={0:[[220,261.6,329.6],[174.6,220,261.6]],1:[[220,261.6,329.6],[174.6,220,261.6]],2:[[261.6,329.6,392],[196,246.9,293.7]],3:[[196,233.1,293.7],[155.6,196,233.1]],4:[[164.8,196,246.9],[146.8,174.6,220]]}
for si in range(NS):
    t0=si*SHOT
    for k in range(12):
        t=t0+k*E8; s8=k%8
        if si==4 and k<2: continue
        if s8 in (0,3,5): add(kick(),t,.85)
        if s8 in (2,6): add(snare(),t,.75)
        add(hat(),t,1 if k%2==0 else .7)
        if si==3: add(hat(.03,.08),t+E8/2)
    for h in range(2):
        ch=CH[si][h]; add(pad(ch,3*B,.05),t0+h*3*B); add(b808(ch[0]/4,3*B*.95),t0+h*3*B,.9)
    if si==2:
        for k in range(12): add(pluck([523.3,659.3,784,659.3][k%4]),t0+k*E8)
    if si<NS: add(whoosh(),t0+SHOT-.16,.9); add(thud(44,.45,.8),t0+SHOT+.12)
# A1: vinduer tændes (klik) + bygning lander
add(thud(60,.35,.8),.2); add(slap(),.6)
for k in range(16): add(flick(),.9+k*.16,.6)
# A2: skår + hjerteslag
for i in range(11): add(flick(),SHOT+2.05+i*.067,.8)
for b in range(6): add(heart(),SHOT+2.2+b*E8,.6)
# B: vind
add(nz(SHOT,40)*.08,2*SHOT)
# C: regn
add(hp(nz(SHOT))*.05,3*SHOT)
# D: antænding + knitren
add(ignite(),4*SHOT+.1); cr=np.zeros(int(SHOT*SR)); idx=r.integers(0,len(cr),700); cr[idx]=r.standard_normal(700)*.5; add(sm(cr,3),4*SHOT,.6)
# nøgleord
for t in [1.05,SHOT+2.0,2*SHOT+1.55,2*SHOT+3.6,4*SHOT+.8,4*SHOT+2.5]: add(thud(46,.5,1.0),t); add(slap(),t)
O=NS*SHOT; add(pad([220,261.6,329.6,440],3.8,.07),O); add(kick(),O+.12,.9)
for t in [.2,.45,.7,.95]: add(slap(),O+t); add(thud(60,.25,.6),O+t)
out/=np.max(np.abs(out))*1.12
st=np.stack([out,np.roll(out,90)*.96],1)
w=wave.open('beat4.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close(); print('ok',TOTAL)
