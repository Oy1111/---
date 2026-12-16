# Lyd til RAPPER-FOTO (90 BPM, 13,33 s). Kun numpy. Skriver beat8.wav.
#  R1 grime-zine: halvtempo-beat, glidende sub, triol-hats, papir-pops på labels,
#     stof-sus + strik der strammer når huen trækkes NED (1,15-2,15 s), stof-flap når den rulles OP (3,95-4,9 s), råb-slag
#  overgang: luft-sus op + lyslæk-swell
#  R2 musikvideo: varm pad, fjern by-summen, blødere trommer, omvendt bækken ind i "LIVE" + dybt slag
#  outro: tilt-sus ned ad muren, plakat-klask (klister-papir mod mursten) pr. label, slut-klokke
import numpy as np, wave, sys
SR=44100; BPM=90; B=60/BPM; TOTAL=20*B; T2=10*B; TO=16*B
n=int(TOTAL*SR); out=np.zeros(n); r=np.random.default_rng(88)
def add(sig,t,g=1.0):
    i=int(t*SR)
    if i>=n or i<0: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
T=lambda d: np.arange(int(d*SR))/SR
def sm(x,k): return np.convolve(x,np.ones(k)/k,'same')
def nz(d,k=1): x=r.standard_normal(int(d*SR)); return sm(x,k) if k>1 else x
def hp(x): return np.diff(np.concatenate([[0],x]))
def kick(g=1): t=T(.45); return np.tanh(1.5*np.sin(2*np.pi*np.cumsum(42+100*np.exp(-t*26))/SR))*np.exp(-t*6)*g
def snare(g=1): t=T(.32); return (hp(nz(.32,2))*.6+np.sin(2*np.pi*190*t)*.4)*np.exp(-t*12)*g
def hat(d=.04,g=.11): t=T(d); return hp(hp(nz(d)))*np.exp(-t*120)*g
def sub(f0,f1,d,g=.5): t=T(d); f=f0+(f1-f0)*np.minimum(1,t/.12); return np.tanh(1.8*np.sin(2*np.pi*np.cumsum(f)/SR))*np.minimum(1,t*60)*np.exp(-t*.9)*g
def pop(f=900): t=T(.12); return np.sin(2*np.pi*(f+f*1.2*np.exp(-t*40))*t)*np.exp(-t*30)*.5
def rip(d=.18): t=T(d); return hp(nz(d))*(.5+.5*(r.random(len(t))<.35))*np.exp(-t*14)*.8
def thud(f=48,d=.5,g=1): t=T(d); return np.sin(2*np.pi*(f+60*np.exp(-t*22))*t)*np.exp(-t*8)*g
def slap(): t=T(.09); return hp(nz(.09,2))*np.exp(-t*60)*.9
def whoosh(d=.3,k=12): t=T(d); e=np.sin(np.pi*t/d)**2; return sm(nz(d),k)*e*1.3
def chime(f): t=T(1.4); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*2.6)*.18
def swish(d,up=True,g=.5):   # stof der glider over huden: båndbegrænset sus der åbner/lukker
    t=T(d); x=nz(d); a=sm(x,22); b=sm(x,5); k=(t/d) if up else 1-(t/d); s=a*(1-k)+(b-a)*k*.8
    return s*np.sin(np.pi*t/d)**1.2*g*3
def knitcreak(d,g=.12):      # strik der strammer: små hak-friktioner
    t=T(d); s=np.zeros(len(t))
    for c in np.sort(r.random(int(d*55)))*d:
        i=int(c*SR); m=min(len(s)-i,int(.012*SR)); tt=np.arange(m)/SR; s[i:i+m]+=np.sin(2*np.pi*(380+r.random()*260)*tt)*np.exp(-tt*420)
    return s*np.sin(np.pi*t/d)*g
def flap(): t=T(.16); return sm(nz(.16),6)*np.exp(-t*28)*1.4
def pad(fs,d,g=.05):
    t=T(d); s=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.3*t)*.4)+.3*np.sin(2*np.pi*f*2.003*t) for f in fs); return s*np.minimum(1,t/.8)*np.minimum(1,(d-t)/.6)*g
def revcym(d=.7): t=T(d); return hp(hp(nz(d)))*(t/d)**2.4*.35
def boom(): t=T(1.6); return (np.sin(2*np.pi*(36+50*np.exp(-t*9))*t)*np.exp(-t*2.2)+sm(nz(1.6),40)*np.exp(-t*5)*.6)*.95

# ---- R1 grime ----
for b in range(10):
    t0=b*B
    if b%2==0: add(kick(.95),t0); add(sub(55 if b%4==0 else 49,41,B*1.6,.42),t0)
    else: add(snare(.9),t0)
    for i in range(3): add(hat(.03,.08 if i else .12),t0+i*B/3)
    if b in (3,7): add(kick(.6),t0+B*.75)
for t0 in (.2,.5,2.0,2.3,4.1,4.4,5.3): add(pop(700+r.random()*500),t0,.8); add(rip(.12),t0,.5)
add(pop(1200),.05,.4)
add(swish(1.0,True,.55),1.15); add(knitcreak(1.0,.16),1.15); add(thud(70,.35,.7),2.12); add(flap(),2.12,.5)
add(swish(.95,False,.55),3.95); add(knitcreak(.9,.12),3.95); add(flap(),4.3,.6); add(flap(),4.6,.5); add(flap(),4.85,.4)
add(thud(52,.6,.9),4.9); add(rip(.25),4.9,.7)
# ---- overgang ----
add(whoosh(.9,16),TO*0+T2-.5,.8); add(revcym(.55),T2-.5)
# ---- R2 musikvideo ----
add(pad([110,164.8,220,277.2],4.3,.045),T2-.2)
city=sm(nz(4.5),60)*.25; add(city,T2-.1)
for b in range(6):
    t0=T2+b*B
    add(kick(.55) if b%2==0 else snare(.45),t0)
    add(hat(.03,.06),t0+B/2)
add(pop(900),T2+.25,.45); add(pop(1100),T2+.5,.45)
add(revcym(.8),T2+.95-.8); add(boom(),T2+.95,1.0)
# ---- tilt + outro ----
add(whoosh(1.0,10),TO-.55,.7)
for t0 in (.25,.5,.75,.95,1.1,1.2,1.35,1.45,1.6,1.9): add(slap(),TO+t0,.9); add(thud(95,.18,.35),TO+t0)
add(chime(880),TO+1.9); add(chime(1320),TO+2.05,.7)
add(pad([110,138.6,164.8],TOTAL-TO,.035),TO)
# master
fade=np.ones(n); m=int(.35*SR); fade[-m:]=np.linspace(1,0,m); out*=fade
out=np.tanh(out*1.1)/np.tanh(1.1); out/=np.max(np.abs(out))+1e-9; out*=.89
pcm=(out*32767).astype(np.int16); st=np.stack([pcm,pcm],1)
dst=sys.argv[1] if len(sys.argv)>1 else 'beat8.wav'
with wave.open(dst,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print('skrev',dst,round(TOTAL,2),'s')
