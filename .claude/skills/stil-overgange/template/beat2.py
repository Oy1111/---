# Beat + lydeffekter til STIL-KIT II (100 BPM, 5 segmenter a 10 slag + 4,5 s outro). Kun numpy.
import numpy as np, wave, sys
SR=44100; BPM=100; B=60/BPM; SEG=10*B; TOTAL=5*SEG+4.5
n=int(TOTAL*SR); out=np.zeros(n); r=np.random.default_rng(5)
def add(sig,t,g=1.0):
    i=int(t*SR)
    if i>=n: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
T=lambda d: np.arange(int(d*SR))/SR
def smooth(x,k): return np.convolve(x,np.ones(k)/k,'same')
def kick(): t=T(.35); return np.sin(2*np.pi*np.cumsum(45+90*np.exp(-t*30))/SR)*np.exp(-t*7)
def clap(): t=T(.22); x=np.diff(np.concatenate([[0],r.standard_normal(len(t))])); return x*np.exp(-t*22)*.45
def hat(d=.05): t=T(d); x=np.diff(np.concatenate([[0],r.standard_normal(len(t))])); return x*np.exp(-t*90)*.16
def pluck(f,d=.35): t=T(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.18
def bass(f,d): t=T(d); return np.tanh(2*np.sin(2*np.pi*f*t))*np.minimum(1,t*40)*np.exp(-t*1.2)*.3
def pad(fs,d,g=.045): t=T(d); s=sum(np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2.003*t) for f in fs); return s*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4)*g
def noise(d,k=1): x=r.standard_normal(int(d*SR)); return smooth(x,k) if k>1 else x
def whoosh(d=.6): t=T(d); return noise(d,30)*np.sin(np.pi*t/d)**2*.5
def thud(f=40,d=.5,g=1.2): t=T(d); return np.sin(2*np.pi*(f+45*np.exp(-t*20))*t)*np.exp(-t*7)*g
def blip(f): t=T(.12); return np.sin(2*np.pi*(f+f*np.exp(-t*40))*t)*np.exp(-t*30)*.35
def strike(): t=T(.25); return noise(.25,3)*np.exp(-t*12)*np.minimum(1,t*200)*.6
def shatter(): t=T(.6); x=np.diff(np.concatenate([[0],noise(.6)]))*np.exp(-t*7); return x*(1+.5*np.sin(2*np.pi*37*t))*.5
def rip(d=.45): t=T(d); return noise(d,2)*(.5+.5*np.sign(np.sin(2*np.pi*55*t)))*np.sin(np.pi*t/d)*.4
def riser(d): t=T(d); x=np.diff(np.concatenate([[0],noise(d)])); return x*(t/d)**2*.5
def boom(): return thud(32,1.2,1.6)+np.concatenate([noise(.3,4)*np.exp(-T(.3)*14)*.5,np.zeros(int(.9*SR))])[:int(1.2*SR)]
# akkorder pr. segment (A lys dur, B/C mol, D mørk, E boom-bap, outro dur)
CH={0:[[261.6,329.6,392],[220,261.6,329.6]],1:[[220,261.6,329.6],[174.6,220,261.6]],2:[[196,233.1,293.7],[155.6,196,233.1]],3:[[164.8,196,246.9],[146.8,174.6,220]],4:[[220,261.6,329.6],[196,246.9,293.7]]}
for sgi in range(5):
    t0=sgi*SEG
    for b in range(10):
        t=t0+b*B
        if sgi==1 and b<2: continue           # tændstikken får stilhed
        half = sgi==1                        # grøn ild: halvtempo-trommer
        if not half or b%2==0: add(kick(),t,.9)
        if (b%2==1 and not half) or (half and b%4==2): add(clap(),t)
        add(hat(),t+B/2)
        if sgi==2: add(hat(.03),t+B/4,.7); add(hat(.03),t+3*B/4,.7)
        if b%4==0 and not (sgi==1 and b==0):
            ch=CH[sgi][(b//4)%2]; add(bass(ch[0]/2,B*4),t); add(pad(ch,B*4),t)
        if sgi==0:
            for q in range(2): add(pluck([523.3,659.3,784,880,784,659.3][(b*2+q)%6]),t+q*B/2)
    if sgi<4: add(whoosh(),t0+SEG-.5,.55)
# A: lygteblink
for k in range(4): add(blip(1800),B*2.6+k*.12,.4)
# B: tændstik strøges, knitren, ild-whoosh
add(strike(),SEG+.28,1.0); add(whoosh(.8),SEG+.3,.5)
cr=np.zeros(int(SEG*SR)); idx=r.integers(0,len(cr),900); cr[idx]=r.standard_normal(900)*.6; add(smooth(cr,3),SEG,.6)
for tb in (7.5,8.2,8.9): add(whoosh(.4),SEG+tb*B,.6)
# C: regn, riser, punch
add(noise(4*B*1.0,6)*.06,2*SEG); add(riser(1.0),2*SEG+9.2*B-1.0,.9); add(boom(),2*SEG+9.2*B,1.0)
# D: fodtrin-stempler, bygning, pop, splint, hjerte, papir-rift
for i in range(7): add(thud(70,.25,.8),3*SEG+.1*B+i*.42*B)
add(thud(50,.5,1.0),3*SEG+3.1*B)
for i in range(5): add(blip(600+i*80),3*SEG+4.2*B+i*.22*B)
add(shatter(),3*SEG+7*B,1.0); add(boom(),3*SEG+8.4*B,.8); add(rip(),3*SEG+9.3*B,1.0)
# E: motor ind, barberblad-swish
t=T(.9); add(np.sign(np.sin(2*np.pi*(55+20*t)*t))*np.exp(-t*2)*.12,4*SEG)
add(whoosh(.5),4*SEG+9.3*B,.8); add(thud(60,.3,.7),4*SEG+9.2*B)
# outro
add(pad([261.6,329.6,392,523.3],4.4,.06),5*SEG); add(kick(),5*SEG,.8); add(clap(),5*SEG+.6)
out=out/np.max(np.abs(out))*.88
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('ok',TOTAL)
