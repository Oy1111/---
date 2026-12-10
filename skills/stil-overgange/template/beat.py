import numpy as np, wave, sys
SR=44100; BPM=105; B=60/BPM; SEG=8*B; TOTAL=5*SEG+4.4
n=int(TOTAL*SR); out=np.zeros(n); r=np.random.default_rng(3)
def add(sig,t,g=1.0):
    i=int(t*SR); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
def kick():
    t=np.arange(int(.35*SR))/SR; f=45+80*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*7)
def clap():
    t=np.arange(int(.22*SR))/SR; x=r.standard_normal(len(t)); x=np.diff(np.concatenate([[0],x]))
    return x*np.exp(-t*22)*.5
def hat():
    t=np.arange(int(.05*SR))/SR; x=r.standard_normal(len(t)); x=np.diff(np.concatenate([[0],x]))
    return x*np.exp(-t*90)*.18
def bass(f,d):
    t=np.arange(int(d*SR))/SR; return np.tanh(2*np.sin(2*np.pi*f*t))*np.minimum(1,t*40)*np.exp(-t*1.5)*.32
def pad(fs,d):
    t=np.arange(int(d*SR))/SR; s=sum(np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2.003*t) for f in fs)
    env=np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4); return s*env*.045
def whoosh(d=.6):
    t=np.arange(int(d*SR))/SR; x=r.standard_normal(len(t)); 
    k=np.ones(30)/30; x=np.convolve(x,k,'same'); return x*np.sin(np.pi*t/d)**2*.5
def thud():
    t=np.arange(int(.5*SR))/SR; return np.sin(2*np.pi*(38+40*np.exp(-t*20))*t)*np.exp(-t*6)*1.2
chords=[[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7],[164.8,207.7,246.9]]
roots=[55,43.65,49,41.2]
nb=int(5*SEG/B)
for b in range(nb):
    t=b*B; add(kick(),t,.9)
    if b%2==1: add(clap(),t)
    add(hat(),t+B/2); add(hat(),t,.6)
    if b%4==0:
        k=(b//4)%4; add(bass(roots[k]*2,B*4),t); add(pad(chords[k],B*4),t)
for s in range(1,5): add(whoosh(),s*SEG-.5,.6)
add(thud(),SEG-0.75+0.2,1.0)  # stomp impact
# outro pad
add(pad([220,261.6,329.6,440],4.2),5*SEG,1.4)
out=out/np.max(np.abs(out))*.85
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('ok',TOTAL)
